"""python3 test_gen_image.py —— 用本地假服务器验证，不花钱。"""
import base64, json, os, pathlib, subprocess, sys, tempfile, threading, unittest
from http.server import BaseHTTPRequestHandler, HTTPServer

SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gen_image.py")
PNG = b"\x89PNG\r\n\x1a\nfake"
KEY = "sk-secret-test"


class Fake(BaseHTTPRequestHandler):
    seen, mode = [], "b64"

    def log_message(self, *a): pass

    def reply(self, code, body):
        self.send_response(code); self.end_headers(); self.wfile.write(body)

    def do_GET(self):
        Fake.seen.append((self.path, dict(self.headers), None)); self.reply(200, PNG)

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        Fake.seen.append((self.path, dict(self.headers), body))
        if Fake.mode == "err":
            return self.reply(429, b'{"error":{"message":"quota exceeded"}}')
        item = {"b64_json": base64.b64encode(PNG).decode()} if Fake.mode == "b64" else \
            {"url": f"http://127.0.0.1:{self.server.server_port}/img.png"}
        self.reply(200, json.dumps({"data": [item]}).encode())


class T(unittest.TestCase):
    def setUp(self):
        Fake.seen, Fake.mode = [], "b64"
        self.srv = HTTPServer(("127.0.0.1", 0), Fake)
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()
        self.dir = tempfile.mkdtemp(); self.out = os.path.join(self.dir, "a", "o.png")
        self.prompt = os.path.join(self.dir, "p.txt"); pathlib.Path(self.prompt).write_text("一张图", encoding="utf-8")

    def tearDown(self):
        self.srv.shutdown(); self.srv.server_close()

    def run_it(self, *args, base="/v1", **env):
        e = {"PATH": os.environ["PATH"], "HOME": self.dir, "IMAGE_API_KEY": KEY,
             "IMAGE_API_BASE_URL": f"http://127.0.0.1:{self.srv.server_port}{base}", **env}
        p = subprocess.run([sys.executable, SCRIPT, "--prompt-file", self.prompt, "--out", self.out, *args],
                           env=e, capture_output=True, text=True, timeout=20)
        self.assertNotIn(KEY, p.stdout + p.stderr)
        return p

    def test_generation(self):
        p = self.run_it(); self.assertEqual(p.returncode, 0, p.stderr)
        path, headers, body = Fake.seen[0]
        self.assertEqual(path, "/v1/images/generations")
        self.assertEqual(headers["Authorization"], "Bearer " + KEY)
        self.assertEqual((body["model"], body["prompt"]), ("gpt-image-2.6-flare", "一张图"))
        self.assertEqual(pathlib.Path(self.out).read_bytes(), PNG)

    def test_base_without_v1(self):
        self.assertEqual(self.run_it(base="/").returncode, 0)
        self.assertEqual(Fake.seen[0][0], "/v1/images/generations")

    def test_url_response_does_not_leak_key(self):
        Fake.mode = "url"; self.assertEqual(self.run_it().returncode, 0)
        self.assertNotIn("Authorization", Fake.seen[1][1])
        self.assertEqual(pathlib.Path(self.out).read_bytes(), PNG)

    def test_reference_uses_json_edits(self):
        ref = os.path.join(self.dir, "r.png"); pathlib.Path(ref).write_bytes(PNG)
        self.assertEqual(self.run_it("--ref", ref).returncode, 0)
        path, _, body = Fake.seen[0]
        self.assertEqual(path, "/v1/images/edits")
        self.assertTrue(body["image"][0].startswith("data:image/png;base64,"))

    def test_http_error_once(self):
        Fake.mode = "err"; p = self.run_it()
        self.assertEqual(p.returncode, 1); self.assertIn("quota exceeded", p.stderr)
        self.assertEqual(len(Fake.seen), 1)

    def test_missing_config(self):
        p = self.run_it(IMAGE_API_KEY=""); self.assertEqual(p.returncode, 3)
        self.assertIn("IMAGE_API_KEY", p.stderr); self.assertEqual(Fake.seen, [])


if __name__ == "__main__":
    unittest.main()
