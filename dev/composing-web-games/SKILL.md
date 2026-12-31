---
name: composing-web-games
description: Use when building, prototyping or upgrading a browser game (2D or 3D, Three.js, H5, 小游戏), before writing physics, camera, VFX, terrain, sound, touch-control or multiplayer code by hand, or when an existing web game looks cheap, feels stiff or has too large a bundle. 触发词：做游戏、网页游戏、浏览器游戏、vibe coding 游戏、碰撞、粒子特效、地图生成、虚拟摇杆、联机、单文件 HTML 游戏。
---

# composing-web-games：先组合成熟库，再写玩法

把代码量花在玩法和手感上。碰撞、后期、镜头、摇杆、音效、联机这些通用部分已有成熟开源库。

## 动手前先交一张选型表

每个子系统一行，四列都要填：

| 子系统 | 用什么（包名） | 自写的理由 | 许可证 |
|---|---|---|---|

“自写的理由”只在不用库时填写，要具体到这个游戏，例如“浮力要和自定义海浪函数对齐，Rapier 不提供”。一个子系统可以拆开：Rapier 管碰撞，浮力自写后作为外力施加。

## 选型

先定引擎，只选一个：

| 游戏 | 引擎 |
|---|---|
| 3D，想自由组合下面的库 | `three` |
| 3D，要自带物理接口、GUI、编辑器工具 | `@babylonjs/core` 或 `playcanvas` |
| 2D 像素、横版 | `littlejsengine`（自带碰撞、粒子、ZzFX 音效） |

再按需要加：

| 需要 | 包 | 注意 |
|---|---|---|
| 碰撞、刚体 | `@dimforge/rapier3d-compat` / `rapier2d-compat` | 用 `-compat` 版，WASM 已内嵌；先 `await RAPIER.init()` |
| 泛光、景深、调色 | `postprocessing` | 仅 three；对 three 版本有上限 |
| 跟随、平滑镜头 | `camera-controls` | 仅 three；先 `CameraControls.install({ THREE })` |
| 爆炸、闪电、魔法 | `github:00vchannel/00GameDevs-VFX-Library` | 不在 npm，整包要求 three >=0.186；和地形库同用时只复制单个特效文件，命令见参考清单 |
| 树木 | `@dgreenheck/ez-tree` | 无作用域的 `ez-tree` 是无关的 Angular 包 |
| 地形 | `procedural-terrains` | 仅 three，且锁定 `three@~0.185.1` |
| 真实场景扫描 | `@sparkjsdev/spark` | 仅 three；需要高斯泼溅素材 |
| 音效 | `zzfx` | 首次点击或触摸后才能发声 |
| 界面动效 | `animejs` | 命名导入：`import { animate } from 'animejs'`，旧教程的 `anime()` 已失效 |
| 手机摇杆 | `nipplejs` | |
| 无服务器联机 | `trystero` | 牵线靠公共中继，严格 NAT 下需要 TURN |
| 单文件交付 | `vite-plugin-singlefile` | 见下文体积 |

没有列出的，先搜 npm 和 GitHub 再决定自写。只能参考、不能直接安装的项目见 [references/libraries.md](references/libraries.md)，里面还有全部仓库链接、许可证和版本。

## 许可证

- **LYGIA（着色器库）商用只有 30 天试用**，之后需付费授权。可能商用的项目不要用，也不要复制它的片段。
- 其余均为 MIT、Apache-2.0 或 Zlib，可以商用，但要随成品保留声明。
- 安装后以 `node_modules/<包>/LICENSE` 为准。

## 单文件体积

各库单独打包后的大致大小（未压缩，依赖 three 的库未计入 three 本身；多个 VFX 特效按相加估算）：

| 大小 | 库 |
|---|---|
| 约 4 MB | `rapier3d-compat` 4.2、`ez-tree` 3.9（内嵌贴图） |
| 2.8 MB | `@sparkjsdev/spark`，场景素材另算 |
| 0.4–0.6 MB | `three`、`littlejsengine`、`procedural-terrains`、每个 VFX 特效 |
| 0.15 MB | `trystero` |
| 50 KB 以内 | `postprocessing`、`camera-controls`、`animejs`、`nipplejs`、`zzfx` |

用户给了体积上限且会超出时，先砍最大的：碰撞改自写，树改自制低模。用户没给上限就保留库，并在方案里报出预计大小。

单文件在电脑上双击即可打开；手机聊天软件和 iPhone 文件预览常不运行脚本，发给手机用户时改用静态托管链接。

## 交付前

用浏览器打开**打包后的文件**（单文件就用 `file://`）试玩一局：无报错、除联机中继和 STUN/TURN 外没有外部请求、截图看画面、看帧率、触屏尺寸再跑一次。真机没测过就如实说明。

## 常见错误

| 错误 | 改法 |
|---|---|
| 因为“自己写更可控”而手搓摇杆、镜头、后期 | 这几项体积小、接口简单，直接用库 |
| 把清单里的库全装上 | 只装选型表里出现的 |
| 装了最新 three，随后 `npm ERESOLVE` | 先查各库的 `npm view <包> peerDependencies`，按最窄的范围锁定 three；用 `procedural-terrains` 就是 `three@~0.185.1` |
