# 动效参数

数值整理自 [Emil Kowalski 的 skills](https://github.com/emilkowalski/skills)（MIT）。项目已有 motion tokens 时用项目的；具体组件的完整写法取 transitions.dev 配方，两边时长或曲线不一致时以配方为准，同一项目保持一套曲线。两个例外以本页为准：高频出现的保存 toast 用较短的时长；减少动态效果时保留淡入淡出。

```css
--ease-out: cubic-bezier(0.23, 1, 0.32, 1);      /* 进入、退出 */
--ease-in-out: cubic-bezier(0.77, 0, 0.175, 1);  /* 屏幕内移动、变形 */
--ease-drawer: cubic-bezier(0.32, 0.72, 0, 1);   /* 抽屉 */
```

| 元素 | 时长 | 起止状态 |
|---|---|---|
| 按钮按压 | 160ms `--ease-out` | `:active` 时 `scale(0.97)` |
| 悬停变色 | 150ms `ease` | 只变颜色 |
| Tooltip、小浮层 | 125–200ms | `scale(0.97)` + 透明；同一工具栏里第二个起立即显示 |
| 下拉、选择器 | 150–250ms | `scale(0.97)` + 透明，`transform-origin` 对准触发元素 |
| 弹窗、抽屉 | 200–500ms | 弹窗从中心缩放，抽屉从所在边滑入 |
| Toast | 400ms `ease`；频繁出现的保存提示 200–250ms | 从哪边进就从哪边出 |
| 一组元素首次入场 | 每项错开 30–80ms | 不阻塞操作 |
| 快捷键触发、每天上百次的操作 | 0 | 直接切换 |

退出比进入略快，例如进 250ms、出 200ms。

## 实现要点

- 写明过渡属性，如 `transition: transform 160ms var(--ease-out)`，不写 `transition: all`。优先 `transform` 和 `opacity`；手风琴高度例外。
- 会被快速重复触发的（toast、开关、菜单）用 transition，能从当前位置接着走；keyframes 会从头重播。
- 关闭后仍留在 DOM 里的元素加 `visibility: hidden` 并写进 transition，否则看不见却能点到、能 Tab 到。
- 带位移或缩放的悬停放进 `@media (hover: hover) and (pointer: fine)`，避免触屏误触发。
- `prefers-reduced-motion: reduce` 下去掉位移和缩放，保留淡入淡出。

## 用什么实现

从上往下，第一个够用的就停：

1. CSS transition / `@starting-style`
2. 需要弹簧、拖拽、退出或布局动画：[`motion`](https://github.com/motiondivision/motion)（MIT）。弹簧起点 `{ type: "spring", duration: 0.5, bounce: 0.2 }`，工具界面不用回弹
3. 营销页的滚动编排：GSAP。写之前看官方的 [gsap-skills](https://github.com/greensock/gsap-skills)；GSAP 本体免费可商用，但用的是自有许可，不是开源协议
