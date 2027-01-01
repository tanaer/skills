# 来源与原始 prompt

- 推文：[@wolfyxbt，2026-10-08](https://x.com/wolfyxbt/status/2108139133403312467)
- 推文里给出的 skill：[wolfyxbt/groking](https://github.com/wolfyxbt/groking)（MIT，Copyright (c) 2026 wolfyxbt）。本 skill 改编了它的提问方式和结果处理规则，把检索从 Grok CLI 换成 Glasser，并新增了信息图。

## 推文配图里的 prompt

![原推配图](../assets/source-example.jpg)

用户输入：

> 帮我调研一下这个项目：https://x.com/Arguspad

Agent 拆成的三个并发问题：

1. `@Arguspad 这个 X 账号的简介（bio）、注册时间、粉丝数、置顶推文内容，以及它是做什么项目的`
2. `@Arguspad 最近 30 天的推文，按时间倒序，最多 15 条，保留原文和链接`
3. `过去 60 天 X 上关于 Arguspad（Argus Pad / $ARGUS）互动最高的 10 条推文，包括其他账号对它的评价、质疑或合作公告`

## groking 的问题写法

| 场景 | 问题写法 |
|---|---|
| 单条推文 | `这条推文说了什么：https://x.com/<user>/status/<id>` |
| 整个 thread | `这条推文所在的 thread（作者自己接的全部推文）按顺序列出：https://x.com/<user>/status/<id>` |
| 推文及其反应 | `https://x.com/<user>/status/<id> 说了什么，以及回复区互动最高的 3 条回复` |
| 账号动态 | `@<handle> 过去 7 天的推文，按时间倒序，最多 5 条` |
| 话题讨论 | `过去 24 小时关于"<关键词>"互动最高的 5 条推文` |
