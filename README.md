# Personal Skills

给 Codex、Cursor 等 AI 助手用的个人技能库。可以单独安装，点技能名查看适用场景和使用条件。

## 按任务选 Skill

| 我想做什么 | Skill | 能得到什么 |
| --- | --- | --- |
| 查阅或更新个人 Wiki | [`agent-wiki`](./skills/agent-wiki/README.md) | 找回当初做决定的依据，知道有了新证据后哪些结论需要改。 |
| 换个会话接着做 | [`local-context-maintenance`](./skills/local-context-maintenance/README.md) | 找到当前版本、已经验证的结果和下一步要做的事。 |
| 策划、剪辑或审看 Vlog | [`vlog-editing`](./skills/vlog-editing/README.md) | 从经历中找选题，把素材剪成短片，或定位到具体几秒再改。 |
| 复盘 AI 使用情况 | [`ai-usage-report`](./skills/ai-usage-report/README.md) | 把多个助手的记录整理成周报或月报，也能单独分析哪里经常返工。 |
| 设计、实现或重构业务代码 | [`engineering-design`](./skills/engineering-design/README.md) | 从入口读懂业务流程，让共用规则、接口含义和失败后果清楚可查。 |
| 读懂陌生的技术或代码库 | [`deep-topic-learning`](./skills/deep-topic-learning/README.md) | 跟着一次真实调用理解运行机制，用实验和源码核对自己的理解。 |
| 审查第三方技能或脚本 | [`auditing-skills`](./skills/auditing-skills/README.md) | 核实来源和版本差异，找出运行前需要处理的风险。 |
| 评估或首次发布开源组件 | [`open-source-component-launch`](./skills/open-source-component-launch/README.md) | 判断现成方案是否够用，决定自研后再验证原型和首发产物。 |
| 用 OpenClaw 维护思源笔记 | [`siyuan-openclaw-kb-maintenance`](./skills/siyuan-openclaw-kb-maintenance/README.md) | 核对笔记实际改了什么，中断后知道哪些已完成、哪些还需处理。 |

## 快速安装

用 [Skills CLI](https://github.com/vercel-labs/skills) 直接从 GitHub 安装，无需手动克隆仓库。以全局安装 `agent-wiki` 为例，安装后可跨项目使用。

```bash
npx skills add 0RAJA/personal-skills --skill agent-wiki -g
```

把 `agent-wiki` 换成上表中的名称即可安装其他 Skill。只在当前项目使用时，去掉 `-g`。若只想查看可用技能，运行 `npx skills add 0RAJA/personal-skills --list`。

## 配置与维护

需要连接个人知识库时，按对应 Skill 的说明配置目标和访问方式。安装 `agent-wiki` 不会自动连接你的笔记。

新增或维护 Skill 请参阅[仓库维护须知](./AGENTS.md)和[个人 Skill 配置规范](./SKILL_CONFIG.md)。

## 许可证

MIT
