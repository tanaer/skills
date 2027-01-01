#!/usr/bin/env python3
"""调用 OpenAI 兼容的图片接口出一张图。只用标准库，不自动重试（每次请求都计费）。

环境变量：IMAGE_API_BASE_URL、IMAGE_API_KEY（必需），IMAGE_API_MODEL（默认 gpt-image-2.6-flare）
退出码：0 成功，1 接口失败，3 缺配置
"""
import argparse, base64, json, mimetypes, os, sys, urllib.error, urllib.request


def fail(message, code=1):
    print(f"[gen_image] {message}", file=sys.stderr)
    sys.exit(code)


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--prompt-file", required=True)
    a.add_argument("--out", required=True)
    a.add_argument("--size", default="1024x1536")
    a.add_argument("--ref", action="append", default=[], help="参考图，可重复；改走 /images/edits")
    a = a.parse_args()

    base = os.environ.get("IMAGE_API_BASE_URL", "").strip().rstrip("/")
    key = os.environ.get("IMAGE_API_KEY", "").strip()
    missing = [n for n, v in (("IMAGE_API_BASE_URL", base), ("IMAGE_API_KEY", key)) if not v]
    if missing:
        fail("缺少环境变量：" + "、".join(missing), 3)
    if not base.endswith("/v1"):
        base += "/v1"

    with open(a.prompt_file, encoding="utf-8") as f:
        prompt = f.read().strip()
    body = {"model": os.environ.get("IMAGE_API_MODEL") or "gpt-image-2.6-flare",
            "prompt": prompt, "size": a.size, "n": 1}
    path = "/images/generations"
    if a.ref:
        # flare 的 edits 只认 JSON + data URL，multipart 会 404；generations 会忽略 image
        path = "/images/edits"
        body["image"] = []
        for ref in a.ref:
            with open(ref, "rb") as f:
                data = base64.b64encode(f.read()).decode()
            body["image"].append(f"data:{mimetypes.guess_type(ref)[0] or 'image/png'};base64,{data}")

    request = urllib.request.Request(base + path, data=json.dumps(body).encode(), method="POST", headers={
        "Authorization": f"Bearer {key}", "Content-Type": "application/json", "User-Agent": "gen-image/1.0"})
    try:
        with urllib.request.urlopen(request, timeout=300) as r:
            item = json.load(r)["data"][0]
        if item.get("b64_json"):
            image = base64.b64decode(item["b64_json"])
        else:
            download = urllib.request.Request(item["url"], headers={"User-Agent": "gen-image/1.0"})
            with urllib.request.urlopen(download, timeout=120) as r:
                image = r.read()
    except urllib.error.HTTPError as e:
        fail(f"HTTP {e.code}: {e.read()[:400].decode(errors='replace').replace(key, '***')}")
    except (urllib.error.URLError, TimeoutError) as e:
        fail(f"网络错误：{e}（请求可能已计费，重跑前先告诉用户）")
    except (KeyError, IndexError, TypeError, ValueError) as e:
        fail(f"返回里没有图片：{type(e).__name__}")

    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out, "wb") as f:
        f.write(image)
    print(os.path.abspath(a.out))


if __name__ == "__main__":
    main()
