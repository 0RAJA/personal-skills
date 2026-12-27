# Personal Skills

给 Codex、Cursor 等 AI 助手用的个人技能库。按任务挑选需要的 Skill，点击名称查看详细说明。

## 快速安装

用 [Skills CLI](https://github.com/vercel-labs/skills) 直接从 GitHub 安装，无需手动克隆仓库。以全局安装 `agent-wiki` 为例，安装后可跨项目使用。

```bash
npx skills add 0RAJA/personal-skills --skill agent-wiki -g
```

把 `agent-wiki` 换成下表中的名称即可安装其他 Skill。只在当前项目使用时，去掉 `-g`。若只想查看可用技能，运行 `npx skills add 0RAJA/personal-skills --list`。

## 按任务选 Skill

| 我想做什么 | Skill | 能帮我解决什么问题 |
| --- | --- | --- |
| 积累个人知识 | [`agent-wiki`](./skills/agent-wiki/README.md) | 从笔记中找回决策依据和排障方法，用新证据修订判断，保留适用条件与待验证的问题。 |
| 接续长期项目 | [`local-context-maintenance`](./skills/local-context-maintenance/README.md) | 从已有进展查到各版本的验证依据和待办，换个会话也能接着做。[能力图](./skills/local-context-maintenance/assets/context-map.svg) |
| 剪 Vlog 或修改成片 | [`vlog-editing`](./skills/vlog-editing/README.md) | 从视频、照片和录音里挑镜头，配字幕、调声音，参考本地偏好剪片或局部修改。小红书视频默认检查手机裁切和界面遮挡。 |
| 复盘 AI 使用情况 | [`ai-usage-report`](./skills/ai-usage-report/README.md) | 从多个助手的本地记录生成周报或月报，区分用户请求与系统记录，按项目梳理成果和未完成事项，也可复盘反复纠正与工具障碍。 |
| 学透一个技术主题 | [`deep-topic-learning`](./skills/deep-topic-learning/README.md) | 拆解大型代码库或框架，用实验和源码验证理解，记录尚未解决的疑问。 |
| 审查第三方 Skill | [`auditing-skills`](./skills/auditing-skills/README.md) | 核对来源和版本差异，在运行外部脚本前识别敏感操作。 |
| 首次发布开源组件 | [`open-source-component-launch`](./skills/open-source-component-launch/README.md) | 比较现成方案与自研成本，验证原型，检查首次发布的产物。 |
| 用 OpenClaw 维护思源笔记 | [`siyuan-openclaw-kb-maintenance`](./skills/siyuan-openclaw-kb-maintenance/README.md) | 通过思源官方接口修改笔记，回读结果，处理部分成功或状态不明的操作。 |

## 配置与维护

需要连接个人知识库时，按对应 Skill 的说明配置目标和访问方式。安装 `agent-wiki` 不会自动连接你的笔记。

新增或维护 Skill 请参阅[仓库维护须知](./AGENTS.md)和[个人 Skill 配置规范](./SKILL_CONFIG.md)。

## 许可证

MIT
