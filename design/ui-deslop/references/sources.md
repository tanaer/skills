# 参考与素材来源

核对于 2027-01-01，价格和数量会变。标"可抓取"的站点提供 `https://<域名>/llms.txt`，先读它查目录和最新用法。

## 看方向（画廊）

| 需要 | 来源 | 用法 |
|---|---|---|
| 同行业真实落地页 | [landdding.com](https://landdding.com) | 分类页 `/c/<分类>`，如 `/c/ai`、`/c/saas`、`/c/finance`。HTML 里通常没有原站链接，按作品名搜索原站。可抓取 |
| 后台、工具界面 | 成熟产品的官网和文档截图，如 [Linear](https://linear.app)、[Langfuse](https://langfuse.com/docs/observability/overview) | 上面的画廊以营销页为主，后台不要从那里取版式 |
| 页脚 | [footer.design](https://www.footer.design) | 风格页 `/styles/<风格>`：`typographic`、`grid`、`cards`、`dark`、`bright`、`animated`；页面里有原站外链。可抓取 |
| 综合视觉、品牌、Logo | [inspora.design](https://www.inspora.design) | 会拦截自动访问（429）。请用户挑好发截图，不要绕过 |
| 整站版式 | [wonderlist.design](https://wonderlist.design) | 付费 Figma 模板，只看公开预览图的版式 |
| 展示型动态区块 | [motionin.design](https://motionin.design) | 付费，只看公开演示。仅用于营销页或作品集 |

画廊里的作品是别人的：取结构、比例、节奏，不复制图片、文案、插画和品牌元素。

## 拿组件（React）

| 需要 | 来源 | 安装 | 授权 |
|---|---|---|---|
| Agent 界面：工具调用、消息操作、思考状态（审批卡为付费项） | [affectui.com](https://www.affectui.com) | `npx shadcn@latest add https://www.affectui.com/r/<slug>.json`，如 `tool-call-card` | 免费项 MIT；目录里没标 `Free` 的是付费项，返回 401 |
| 数据看板：表格、侧栏、应用外壳 | [boardui.com](https://www.boardui.com) | `npx boardui@latest add <name> --yes`；目录 `/r/registry.json` | 免费源码 MIT；图表卡片和整页模板多为付费 |
| 单个交互组件、特殊图表 | [bencho.dev](https://bencho.dev) | 打开 `/blocks/<名称>` 复制源码，依赖 framer-motion | MIT |
| 着色器背景（流动渐变、液态金属） | [Paper Shaders](https://github.com/paper-design/shaders) | `npm i @paper-design/shaders-react` | Apache-2.0，免费，优先于下一行 |
| 更多着色器、纹理 | [horizonx.so](https://horizonx.so) | 免费项在 `/r`，其余需订阅 | 见站内 `/licenses/drops` |

- 项目的基础组件库（如 shadcn/ui）之外，最多再选一套作补充，并把颜色、圆角、字体换成项目自己的 tokens。项目已有 shadcn/ui 时，先查 shadcn 有没有。
- `npx boardui init` 会改全局样式和 `AGENTS.md`，已有项目里不要运行，只用 `add`。
- 付费项先告诉用户价格页，由用户决定，不要照着预览图仿制。

## 可另装的同类 skill

[Taste Skill](https://github.com/Leonxlnx/taste-skill)（MIT）用于从零做营销页和作品集。它和本 skill 职责重叠，同一任务只用一个；它还会注册一个 Stop hook，在每次回复结束时运行脚本。用户明确要求时才安装。

## 拿动效参数

通用数值见 [motion.md](motion.md)，具体组件的写法看这里。

[transitions.dev](https://transitions.dev)：51 个免费过渡，每个都有纯文本配方，含时长、曲线、CSS 和减少动态效果的处理。

```bash
curl -s https://transitions.dev/transitions/modal-open-close.md
```

常用名称：`modal-open-close`、`drawer-sheet`、`menu-dropdown`、`tooltip-open-close`、`toast-open-close`、`tabs-sliding`、`accordion`、`panel-reveal`、`skeleton-loader-and-reveal`、`button-loading`、`list-row-enter-and-exit`、`table-sort-reorder`、`streaming-text`。

弹窗配方示例：打开 250ms、关闭 150ms、缩放 0.96、`cubic-bezier(0.22, 1, 0.36, 1)`。
