# 个人 AI 技能库

可复用的 AI Agent 技能集合，适用于 Codex、Cursor 等 AI 编码助手。

新增或维护技能时遵循[个人 Skill 配置规范](./SKILL_CONFIG.md)，统一管理个人默认值、工作区差异和配置迁移。

## 项目结构

```text
.
├── AGENTS.md                              # 仓库级 Agent 维护须知
├── SKILL_CONFIG.md                        # 个人 Skill 配置规范
└── skills/
    ├── ai-usage-report/                   # AI 使用周报与月报
    │   ├── SKILL.md
    │   ├── README.md
    │   ├── examples/
    │   │   └── weekly.md
    │   └── evals/
    │       └── cases.md
    ├── auditing-skills/                   # 安全审计技能
    │   ├── SKILL.md
    │   └── README.md
    ├── deep-topic-learning/               # 深度技术主题学习
    │   ├── SKILL.md
    │   ├── README.md
    │   └── references/
    │       └── artifact-templates.md
    ├── local-context-maintenance/         # 本地上下文维护
    │   ├── SKILL.md
    │   ├── README.md
    │   ├── references/
    │   │   ├── lifecycle.md
    │   │   ├── artifact-versions.md
    │   │   └── project-examples.md
    │   ├── evals/
    │   │   ├── evals.json
    │   │   ├── multi-turn.md
    │   │   ├── prepare.py
    │   │   └── files/
    │   ├── assets/
    │   │   └── maintenance-record.md
    │   └── agents/
    │       └── openai.yaml
    ├── open-source-component-launch/      # 开源组件从立项到首发
    │   ├── SKILL.md
    │   ├── README.md
    │   └── references/
    │       ├── existing-options.md
    │       └── python-pypi-release.md
    ├── siyuan-openclaw-kb-maintenance/    # 思源笔记知识库维护
    │   ├── SKILL.md
    │   └── README.md
    └── siyuan-wiki/                       # 思源认知 Wiki
        ├── SKILL.md
        ├── README.md
        ├── assets/
        │   └── config.example.json
        ├── references/
        │   ├── wiki.md
        │   ├── templates.md
        │   └── siyuan.md
        ├── scripts/
        │   └── resolve_config.py
        └── evals/
            ├── cases.md
            └── evolution.md
```

## 技能索引

### [AI 使用报告](./skills/ai-usage-report/README.md)

从多个 AI 编码助手的本地记录生成周报或月报，按项目追踪实际成果、返工和未完成事项。

- **核心能力**：跨客户端归并、会话去重、长程任务复盘和隐私保护
- **适用场景**：个人工作总结、工具使用分析、跨周期进展回顾

### [安全审计技能](./skills/auditing-skills/README.md)

核对当前使用的技能来自哪里、更新改变了什么，并在执行外部代码前识别风险。

- **核心能力**：安装来源与版本追踪、更新差异核对、敏感操作识别、沙箱验证引导
- **适用场景**：下载第三方技能后审查、运行未知脚本前评估

### [深度技术主题学习](./skills/deep-topic-learning/README.md)

面向复杂技术主题的结构化学习方法论，五段式循环工作流配合四层文档体系。

- **核心能力**：建地图 → 拆模块跑通 → 源码对齐 → 主动总结纠错 → 疑惑档案
- **适用场景**：系统性学习大型代码库、新框架、多层架构，沉淀学习笔记与教程

### [本地上下文维护](./skills/local-context-maintenance/README.md)

沿用已有目录与记录，随任务按用途分类材料，维护阅读入口、当前进展和重要版本，让使用者和 Agent 分清当前产物、关联材料和历史版本。

- **核心能力**：轻量阶段约束、入口可达、可核实的当前进展、版本保全与安全恢复，附接续、版本和独立证据的脱敏回归用例
- **适用场景**：持续事项跟进、讨论与证据沉淀、阶段产物保全、跨会话接续及既有材料整理

### [开源组件从立项到首发](./skills/open-source-component-launch/README.md)

从现成方案对比、原型验证、仓库和文档搭建，到首次发布的可复用工作流。

- **核心能力**：判断复用还是自研、验证关键行为、在合入前和发布前后检查实际交付产物
- **适用场景**：抽取内部组件、开发独立库或 CLI、审查首发准备情况

### [思源笔记知识库维护](./skills/siyuan-openclaw-kb-maintenance/README.md)

基于思源官方 CLI、MCP 或文档化 API 的知识库维护工作流，不维护独立命令行实现。

- **核心能力**：官方接口选择、操作前后状态验证、部分成功恢复、安全日志
- **适用场景**：本地或远程维护思源笔记，在明确授权下可靠修改知识库

### [思源认知 Wiki](./skills/siyuan-wiki/README.md)

支持跨工作区和 Agent 共用个人 Wiki，也可为项目单独指定 Wiki。把分散的笔记和实践经验整理成可持续修订的主题，保留判断依据和重新评估的条件。

- **核心能力**：筛选可复用经验、跨领域追溯证据、按条件修订判断、规划知识导航
- **适用场景**：技术选型复盘、排障经验复用、学习笔记整理和个人知识库体检

## 安装

```bash
git clone git@github.com:0RAJA/personal-skills.git
```

## 许可证

MIT
