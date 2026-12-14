# Personal Agent Skills

我在日常开发中使用的 10 个 Agent 技能，适用于 macOS、Linux、Windows 11 和 WSL2。每个技能以独立的 `SKILL.md` 保存，适合按任务选用。安装器只依赖 Python 3 标准库。

## 快速安装

在运行 Agent 的环境里克隆仓库。使用 WSL2 开发时，在对应的 Linux 发行版和用户下执行。

```bash
git clone git@github.com:striveman1379/personal-agent-skills.git
cd personal-agent-skills
python3 install.py --dry-run --eli5
python3 install.py --eli5
```

`--dry-run` 可先核对目标路径。默认安装 9 个开发技能，添加 `--eli5` 可安装全部 10 个。脚本不会修改同名技能，除非显式指定 `--update`。

Windows 原生用户可以在 PowerShell 中进入仓库，改用 `py -3 .\install.py --eli5`。桌面端的 Agent 环境和终端可以独立设置，切换后请重启应用。参考 [Windows 桌面端说明](https://learn.chatgpt.com/docs/app/windows)。

| 使用环境 | 安装命令 | 目标目录 |
| --- | --- | --- |
| Codex、OpenCode、GitHub Copilot 等 | `python3 install.py --eli5` | `~/.agents/skills/` |
| Claude Code | `python3 install.py --target claude --eli5` | `~/.claude/skills/` |

共享模式保留 `agents/openai.yaml` 界面配置。若同名技能已在 `$CODEX_HOME/skills`（默认 `~/.codex/skills`）中且共享目录尚无该技能，脚本复用旧位置以避免重复。Claude 模式只复制本套技能所用的 `SKILL.md`。

安装后在 Codex CLI 中输入 `/skills` 或 `$`，检查是否能找到 `handoff`。可尝试「使用 $handoff，仅在对话中整理当前工作进度，不创建文件」。Claude Code 的调用示例为 `/handoff`。

## 按任务选技能

| 场景 | 技能 | 用法 |
| --- | --- | --- |
| 日常修改 | [focused-coding](skills/focused-coding/SKILL.md) | 控制改动范围，沿用项目风格并验证 |
| 排查故障 | [diagnosing-bugs](skills/diagnosing-bugs/SKILL.md) | 复现症状、定位根因并按需修复 |
| 审查变更 | [code-review](skills/code-review/SKILL.md) | 检查回归、需求和规范 |
| 设计讨论 | [grill-me](skills/grill-me/SKILL.md) | 追问影响决策的关键问题 |
| 记录决策 | [grill-with-docs](skills/grill-with-docs/SKILL.md) | 讨论时维护术语和架构决策 |
| 需求整理 | [to-spec](skills/to-spec/SKILL.md) | 记录已确认的业务行为与验收条件 |
| 任务拆分 | [to-tickets](skills/to-tickets/SKILL.md) | 划分可验证的任务并标记依赖 |
| 架构评估 | [improve-codebase-architecture](skills/improve-codebase-architecture/SKILL.md) | 基于调用路径评估改进价值 |
| 会话交接 | [handoff](skills/handoff/SKILL.md) | 保存任务进度或在新会话中接续 |
| 通俗解释 | [eli5](skills/eli5/SKILL.md) | 根据听众调整解释深度 |

## 可选的项目约定

[AGENTS.md 模板](templates/AGENTS.md) 保留个人开发习惯、查找本地文档和测试的提醒，以及日期放在末尾的文档命名规则。给其他项目使用前请先检查目录约定。仅需安装技能时不用传 `--project`。

```bash
python3 install.py --project "$HOME/projects/my-project" --dry-run
python3 install.py --project "$HOME/projects/my-project"
```

请替换为已存在的项目根目录。该选项额外补充 `AGENTS.md`，技能仍在用户目录。Claude 模式还会补充引用它的 [CLAUDE.md](templates/CLAUDE.md)。若已有同名文件，请自行对照合并，`--update` 也不会覆盖项目规则。

## 在多台电脑间同步

优先在本仓库的 `skills/` 内编辑，运行测试后提交并推送。安装的是副本，直接改用户目录的文件不会自动同步回仓库。在其他电脑上进入本仓库后执行以下命令。

```bash
git pull --ff-only
python3 install.py --eli5 --update --dry-run
python3 install.py --eli5 --update
```

Claude Code 更新时加上 `--target claude`。更新会先将被替换文件的旧内容备份到 `~/.personal-agent-skills/backups/` 下的独立目录，终端会打印具体路径。脚本不删除其他文件，不会自动移除已经从仓库中删除的技能。若要还原某个文件，请对照备份将它复制回对应位置。

## 验证

```bash
python3 -m unittest discover -s tests -v
```

测试使用临时用户和项目目录，覆盖安装预览、重复安装、跨工具安装、旧目录兼容、备份与项目规则保护。

## 参考

中文开发工作流借鉴了 [Matt Pocock 的 Skills](https://github.com/mattpocock/skills)，针对个人开发习惯做了调整。文件组织参考 [Agent Skills 规范](https://agentskills.io/specification)。各工具的发现规则见 [Codex](https://learn.chatgpt.com/docs/build-skills)、[Claude Code](https://code.claude.com/docs/en/skills)、[OpenCode](https://opencode.ai/docs/skills/) 和 [GitHub Copilot](https://docs.github.com/en/copilot/concepts/customizations/agent-skills)。
