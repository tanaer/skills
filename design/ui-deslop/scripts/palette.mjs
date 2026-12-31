// 由一个主色推导整套配色，并检查 WCAG 对比度。
// 用法：在装有 chroma-js 的目录运行  node <skill>/scripts/palette.mjs '#0B5D3B'
// 输出 CSS 变量；检查结果写到 stderr，有不合格项时退出码为 1。
import { createRequire } from 'node:module'
import { pathToFileURL } from 'node:url'
let chroma
try {
  const file = createRequire(process.cwd() + '/').resolve('chroma-js')
  const mod = await import(pathToFileURL(file))
  chroma = mod.default?.oklch ? mod.default : mod.default?.default ?? mod
} catch { console.error('当前目录没有 chroma-js，先运行：npm i chroma-js'); process.exit(2) }

const brand = process.argv[2]
if (!brand || !chroma.valid(brand)) { console.error("用法：node palette.mjs '#0B5D3B'"); process.exit(2) }

const STEPS = [50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 950]
const LIGHT = [.975, .95, .9, .83, .74, .64, .54, .45, .37, .29, .2] // OKLCH 明度，视觉上等距
const [, c0, h0] = chroma(brand).oklch()
const hue = Number.isNaN(h0) ? 0 : h0
// 超出 sRGB 时降低彩度，保持明度和色相不变
const fit = (l, c, h) => { while (c > 0 && chroma.oklch(l, c, h).clipped()) c -= .004; return chroma.oklch(l, Math.max(c, 0), h).hex() }
const ramp = (c, h) => Object.fromEntries(LIGHT.map((l, i) => [STEPS[i], fit(l, c * (l > .9 ? .35 : l > .8 ? .7 : 1), h)]))
const p = { brand: ramp(c0, hue), gray: ramp(Math.min(c0, .012), hue), success: ramp(.14, 150), warning: ramp(.14, 75), error: ramp(.19, 27) }
const ink = p.gray[950]
const on = bg => chroma.contrast('#fff', bg) >= 4.5 ? '#ffffff' : ink // 主按钮文字：白字不够就用深字

const theme = dark => ({
  bg: dark ? ink : '#ffffff', surface: p.gray[dark ? 900 : 50], text: p.gray[dark ? 100 : 900], 'text-muted': p.gray[dark ? 400 : 600],
  line: p.gray[dark ? 800 : 200], 'control-border': p.gray[500],
  primary: dark ? p.brand[400] : chroma(brand).hex(), 'on-primary': on(dark ? p.brand[400] : brand), link: p.brand[dark ? 400 : 700],
  ...Object.fromEntries(['success', 'warning', 'error'].flatMap(k => [[k, p[k][dark ? 400 : 700]], [`${k}-bg`, p[k][dark ? 950 : 50]]])),
})
const vars = o => Object.entries(o).map(([k, v]) => `  --${k}: ${v};`).join('\n')
const modes = { light: theme(false), dark: theme(true) }
console.log(`:root {\n${Object.entries(p).map(([k, r]) => vars(Object.fromEntries(Object.entries(r).map(([n, v]) => [`${k}-${n}`, v])))).join('\n')}\n\n${vars(modes.light)}\n}\n.dark {\n${vars(modes.dark)}\n}`)

let bad = 0
for (const [mode, t] of Object.entries(modes)) for (const [f, b, min] of [
  ['text', 'bg', 4.5], ['text', 'surface', 4.5], ['text-muted', 'bg', 4.5], ['text-muted', 'surface', 4.5], ['on-primary', 'primary', 4.5], ['link', 'bg', 4.5],
  ['control-border', 'bg', 3], ['success', 'success-bg', 4.5], ['warning', 'warning-bg', 4.5], ['error', 'error-bg', 4.5]]) {
  const r = chroma.contrast(t[f], t[b]); if (r < min) bad++
  console.error(`${r < min ? '不合格' : '合格'} ${mode} ${f} / ${b} ${r.toFixed(2)}（需 ${min}）`)
}
for (const [mode, t] of Object.entries(modes)) if (chroma.contrast(t.primary, t.bg) < 3) console.error(`提示 ${mode} 主色对背景不足 3:1，只作填充，不作文字、图标或边框`)
for (const [k, h] of [['success', 150], ['warning', 75], ['error', 27]]) {
  const d = Math.abs(((hue - h + 540) % 360) - 180)
  if (c0 > .04 && d < 25) console.error(`提示 主色与 ${k} 色相接近，状态要配文字或图标`)
}
process.exit(bad ? 1 : 0)
