# 工程设计与实现

同一条业务规则，页面要解释为什么不可用，后台要跳过不可用的记录。两边各写一个条件，今天都能跑通。下次规则变了，维护者得记得改两处。

这个 Skill 帮 Agent 找出两边应该共用的判断，把展示和执行留在各自入口。写代码时，它也关注读者从函数签名能知道什么、哪里需要解释处理顺序，以及失败后哪些动作可以安全重做。

## 适合这样用

- “给已有的列表增加批量处理，保留页面行为，避免重复实现筛选规则。”
- “这段初始化逻辑已经能跑，但很难读。保持调用方式和行为，让我从入口看出哪些失败会中止发布。”
- “给导出任务加完成提醒。先做设计，说明报告已保存但提醒失败时会发生什么。”

零配置，可单独使用。沿用项目的语言习惯、框架和验证流程，不要求固定分层或额外评审。自动选用取决于客户端，也可点名 `$engineering-design`。

[技能入口](SKILL.md) · [职责与复用](references/structure.md) · [接口与注释](references/contracts.md) · [失败恢复与验证](references/recovery.md)

## 设计参考

- [ui-stream 的实现与测试](https://github.com/0RAJA/ui-stream/tree/cba93963c04d44b94d19a6363b20b9d579c41b09) 提供了读取进度、提交顺序和容量边界的实例。手册里的示例经过简化。
- [Matt Pocock 的 codebase-design](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/codebase-design/SKILL.md#L54-L65) 启发了判断抽象价值的问题。删掉这层，调用者得重新理解什么？
- [Addy Osmani 的 code-simplification](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/code-simplification/SKILL.md#L92-L168) 提醒我们在简化控制流时保留副作用和异常行为。

使用时无需安装或加载这些参考项目。
