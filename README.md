# skills

个人 Claude Code Skill 仓库，按类别存放。

## 目录结构

```
<类别>/<skill-name>/
├── SKILL.md          必需，入口
├── references/       可选，按需加载的详细文档
├── scripts/          可选，可执行脚本
└── assets/           可选，模板和素材
```

## 类别

| 目录 | 放什么 |
|---|---|
| `design/` | UI、视觉、交互、设计审查 |
| `dev/` | 编码、调试、测试、重构、工程规范 |
| `writing/` | 写作、改稿、文档、翻译 |
| `research/` | 搜索、抓取、资料整理、分析 |
| `ops/` | 部署、运维、服务器、监控 |
| `automation/` | 工作流、机器人、定时任务、第三方集成 |

类别目录在第一次用到时再创建。现有类别都不合适时才新增，并在上表补一行。一个 skill 只放进一个类别，跨类别时按它的主要用途归类。

## 规则

1. **命名**：目录名用小写短横线（`ui-deslop`），和 `SKILL.md` frontmatter 里的 `name` 完全一致，全仓库唯一。
2. **frontmatter**：必须有 `name` 和 `description`。`description` 写清楚做什么、什么时候触发，带上触发词。
3. **篇幅**：`SKILL.md` 控制在 500 行以内，只放每次都要用到的内容，其余拆进 `references/` 并在正文里链接。
4. **不放单独的 README**：说明都写在 `SKILL.md` 里，来源登记在下面的索引表。
5. **不提交密钥**：Token、密码、Cookie 一律从环境变量或本地配置读取，文档里只写变量名。
6. **来源署名**：改编自文章或他人作品的，在索引表"来源"一栏给出链接。
7. **登记**：新增、改名或删除 skill 时同步更新索引表。
8. **提交信息**：`add <name>`、`update <name>: 改了什么`、`remove <name>`，一次提交只动一个 skill。

## 安装

```bash
git clone git@github.com:tanaer/skills.git ~/skills

# 装单个 skill：软链到 Claude Code 的 skills 目录
ln -sfn ~/skills/design/ui-deslop ~/.claude/skills/ui-deslop
```

用软链而不是复制，`git pull` 之后直接生效。新会话里才会出现在可用列表中。

## 索引

| Skill | 类别 | 用途 | 来源 |
|---|---|---|---|
| [ui-deslop](design/ui-deslop/SKILL.md) | design | 去掉界面里的"AI 味"：约束文案、视觉、布局、交互稳定性和组件复用，改完在浏览器里验证；含参考网站与素材来源，先看截图再定方向；附动效参数表和配色脚本 | [@Jackmudr](https://x.com/Jackmudr/status/2135583785118994541)，原始规则出自 [@gwevans6](https://x.com/gwevans6/status/2135441238375489556)；参考网站清单来自一条推文（10 个设计网站，原链接未知）；开源仓库清单来自 [@SeTi553191](https://x.com/SeTi553191/status/2138551691159220443)；动效数值整理自 [emilkowalski/skills](https://github.com/emilkowalski/skills)（MIT） |
| [composing-web-games](dev/composing-web-games/SKILL.md) | dev | 做网页游戏前先选现成库：引擎、物理、特效、地形、音效、摇杆、联机，附版本冲突、许可证和体积 | [@JamesDa55049936](https://x.com/JamesDa55049936/status/2138417351460864376) |
| [x-research](research/x-research/SKILL.md) | research | 用 Glasser 检索 X 做账号、项目、话题调研，输出带链接的结论，并可用 gpt-image 出信息图 | [@wolfyxbt](https://x.com/wolfyxbt/status/2108139133403312467)，改编自 [wolfyxbt/groking](https://github.com/wolfyxbt/groking)（MIT） |
