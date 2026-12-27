# 本地上下文维护

换了会话或接手人，仍能从项目原有的专题入口找到当前进展，核对哪一版做过哪些验证，知道下一步该做什么。

[![本地上下文维护能力图。三个专题共用一份验收记录，查询和导出已在 v2 验证，登录只在 v1 验过。接手后补验 v2 登录，保留已交付的 v1。](assets/context-map.svg)](assets/context-map.svg)

适合长期跟进、跨专题联调和阶段交付。它引导 Agent 在原处更新进展、链接证据，保留已交付的版本，方便日后回查或恢复。

说“把这个专题导出成一张知识图谱”，就能看到主要章节和文章之间的引用。下图中，两条徒步路线都用到了同一份雨天装备清单。

[![周末徒步手册知识图谱。实线表示文内标题层级，虚线箭头表示文档引用。湖畔栈道和山脊步道都引用了雨天装备。](assets/topic-graph.svg)](assets/topic-graph.svg)

导出的 SVG 可以放大查看，PNG 方便转发。图只在请求时生成，不随原文自动更新。

可单独使用，也可沿用 [planning-with-files](https://github.com/OthmanAdi/planning-with-files/blob/master/skills/planning-with-files/SKILL.md) 等规划工具的记录，避免重复维护进度。是否自动加载取决于客户端。

[技能定义](SKILL.md) · [回归用例与脱敏材料](evals/multi-turn.md)
