# 工程设计与实现

同一条业务规则，页面要解释为什么不可用，后台要跳过不可用的记录。两边各写一个条件，今天都能跑通。下次规则变了，维护者得记得改两处。

这个 Skill 帮 Agent 找出两边应该共用的判断，把展示和执行留在各自入口。写代码时，它也关注读者从函数签名能知道什么、哪里需要解释处理顺序，以及失败后哪些动作可以安全重做。

## 适合这样用

- “给已有的列表增加批量处理，保留页面行为，避免重复实现筛选规则。”
- “这段初始化逻辑已经能跑，但很难读。保持调用方式和行为，让我从入口看出哪些失败会中止发布。”
- “给导出任务加完成提醒。先做设计，说明报告已保存但提醒失败时会发生什么。”

零配置，可单独使用。沿用项目的语言习惯、框架和验证流程，不要求固定分层或额外评审。自动选用取决于客户端，也可点名 `$engineering-design`。

[技能入口](SKILL.md) · [职责与复用](references/structure.md) · [接口与注释](references/contracts.md) · [失败恢复与验证](references/recovery.md)

## 遇到这些问题怎么判断

让调用者少记实现细节，同时保留做决定所需的信息。下面的做法可直接用于当前项目，无需联网、查阅示例仓库或加载其他技能。

| 遇到的取舍 | 判断方法 | 原文（可选） |
| --- | --- | --- |
| 要不要保留一层封装？ | 设想删掉它。若多个入口又得各自实现同一条规则，就保留。若它只转发参数且没有其他职责，就省掉。 | [Matt Pocock · codebase-design](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/codebase-design/SKILL.md#L54-L65) |
| 怎样简化分支？ | 保持副作用的执行条件和顺序。比如请求被拒绝时，原来跳过的扣款操作仍要跳过。 | [Addy Osmani · code-simplification](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/code-simplification/SKILL.md#L32-L42) |
| 返回值要表达什么？ | 保留调用者决定下一步所需的差异。比如空列表可能表示整页被过滤，也可能表示读完了，要另给读取进度。 | [ui-stream · 读取进度](https://github.com/0RAJA/ui-stream/blob/cba93963c04d44b94d19a6363b20b9d579c41b09/src/ui_stream/types.py#L94-L104) |
| 失败后从哪里重试？ | 分清每一步是否已生效。报告已保存但提醒失败时，只需按送达要求处理提醒。 | [ui-stream · 提交与通知](https://github.com/0RAJA/ui-stream/blob/cba93963c04d44b94d19a6363b20b9d579c41b09/src/ui_stream/runtime.py#L250-L264) |
| 边界该怎么测？ | 比较刚好达到限制和首次造成损失的情况。缓存刚满时数据仍完整，丢掉下一条时才标记截断。 | [ui-stream · 容量测试](https://github.com/0RAJA/ui-stream/blob/cba93963c04d44b94d19a6363b20b9d579c41b09/tests/test_runtime_boundaries.py#L80-L89) |
