# 库清单

许可证和版本核对于 2027-01-01。版本会变，安装前用 `npm view <包> version peerDependencies license` 复查。

## 可直接安装

| 库 | npm | 版本 | 许可证 | three 版本要求 |
|---|---|---|---|---|
| [Three.js](https://github.com/mrdoob/three.js) | `three` | 0.188.0 | MIT | |
| [Babylon.js](https://github.com/BabylonJS/Babylon.js) | `@babylonjs/core` | 9.40.0 | Apache-2.0 | |
| [PlayCanvas](https://github.com/playcanvas/engine) | `playcanvas` | 2.25.0 | MIT | |
| [LittleJS](https://github.com/KilledByAPixel/LittleJS) | `littlejsengine` | 1.31.11 | MIT | |
| [Rapier](https://github.com/dimforge/rapier) | `@dimforge/rapier3d-compat`、`@dimforge/rapier2d-compat` | 0.21.0 | Apache-2.0 | |
| [Postprocessing](https://github.com/pmndrs/postprocessing) | `postprocessing` | 6.39.7 | Zlib | >=0.168 <0.189 |
| [Camera Controls](https://github.com/yomotsu/camera-controls) | `camera-controls` | 3.1.2 | MIT | >=0.126.1 |
| [EZ-Tree](https://github.com/dgreenheck/ez-tree) | `@dgreenheck/ez-tree` | 1.1.0 | MIT | >=0.167 |
| [Procedural Terrains](https://github.com/ZyFou/ProceduralTerrains) | `procedural-terrains` | 2.1.0 | MIT | ~0.185.1 |
| [Spark](https://github.com/sparkjsdev/spark) | `@sparkjsdev/spark` | 2.5.0 | MIT | >=0.180 |
| [ZzFX](https://github.com/KilledByAPixel/ZzFX) | `zzfx` | 1.4.0 | MIT | |
| [Anime.js](https://github.com/juliangarnier/anime) | `animejs` | 5.1.0 | MIT | >=0.150 |
| [nipplejs](https://github.com/yoannmoinet/nipplejs) | `nipplejs` | 1.0.4 | MIT | |
| [Trystero](https://github.com/dmotz/trystero) | `trystero` | 0.27.1 | MIT | |
| [vite-plugin-singlefile](https://github.com/richardtallent/vite-plugin-singlefile) | `vite-plugin-singlefile` | 2.3.4 | MIT | |

## 从 GitHub 安装

[00GameDevs VFX](https://github.com/00vchannel/00GameDevs-VFX-Library)（MIT，Three.js 特效）：

```bash
npm i github:00vchannel/00GameDevs-VFX-Library      # 要求 three >=0.186
node node_modules/00gamedevs-vfx/cli/00gamedevs-vfx.mjs list --school fire
node node_modules/00gamedevs-vfx/cli/00gamedevs-vfx.mjs add fireball --dir ./src/vfx      # 只复制单个特效
```

每个特效返回 `{ group, update(dt), finished, dispose() }`：加入场景，每帧 `update`，结束后移除并 `dispose()`。部分特效带 `fx.render(renderer, scene, camera)`，用它代替 `renderer.render`；与 `postprocessing` 同用时要先验证画面。

和 `procedural-terrains`（three ~0.185.1）同用时，在另一个目录装好特效库，把单个文件复制进项目。`fireball` 在 three 0.185.1 下实测可运行，其他特效要逐个验证。

## 只作参考或移植

| 项目 | 说明 |
|---|---|
| [WaveFunctionCollapse](https://github.com/mxgmn/WaveFunctionCollapse) | 原版是 C#，不能在网页里直接用。找 JS 移植版（先查其许可证），或按算法自写。MIT |
| [WebGL Fluid Simulation](https://github.com/PavelDoGreat/WebGL-Fluid-Simulation) | 独立演示页，不是库，需移植着色器。适合烟雾、墨水，不适合海浪。MIT，2024 年后未更新 |
| [Q1K3](https://github.com/phoboslab/q1k3) | 极小体积 FPS 的源码范例。MIT |
| [LYGIA](https://github.com/patriciogonzalezvivo/lygia) | 着色器函数库。Prosperity 3.0：非商用免费，商用仅 30 天试用，之后需付费授权 |
