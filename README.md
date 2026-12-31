# Personal Agent Skills

我在日常开发中使用的 9 个 Agent 技能，适用于 macOS、Linux、Windows 11 和 WSL2。每个技能以独立的 `SKILL.md` 保存，适合按任务选用。安装器只依赖 Python 3 标准库。

## 快速安装

在运行 Agent 的环境里克隆仓库。使用 WSL2 开发时，在对应的 Linux 发行版和用户下执行。

```bash
git clone git@github.com:striveman1379/personal-agent-skills.git
cd personal-agent-skills
python3 install.py --dry-run
python3 install.py
```

`--dry-run` 可先核对目标路径。默认安装全部 9 个技能，只有显式指定 `--update` 才会更新同名技能。

Windows 原生用户可以在 PowerShell 中进入仓库，改用 `py -3 .\install.py`。桌面端的 Agent 环境和终端可以独立设置，切换后请重启应用。参考 [Windows 桌面端说明](https://learn.chatgpt.com/docs/app/windows)。

| 使用环境 | 安装命令 | 目标目录 |
| --- | --- | --- |
| Codex、OpenCode、GitHub Copilot 等 | `python3 install.py` | `~/.agents/skills/` |
| Claude Code | `python3 install.py --target claude` | `~/.claude/skills/` |

两种模式都安装 `SKILL.md` 和 `references/` 下的 Markdown 参考文件。共享模式还会安装 `agents/openai.yaml` 界面配置。若同名技能已在 `$CODEX_HOME/skills`（默认 `~/.codex/skills`）中且共享目录尚无该技能，共享模式会复用旧位置以避免重复。

安装后在 Codex CLI 中输入 `/skills` 或 `$`，检查是否能找到 `handoff`。可尝试「使用 $handoff，仅在对话中整理当前工作进度，不创建文件」。Claude Code 的调用示例为 `/handoff`。

## 按任务选技能

| 场景 | 技能 | 用法 |
| --- | --- | --- |
| 日常修改 | [focused-coding](skills/focused-coding/SKILL.md) | 控制改动范围，沿用项目风格并验证 |
| 排查故障 | [diagnosing-bugs](skills/diagnosing-bugs/SKILL.md) | 复现症状、定位根因并按需修复 |
| 测试与验收 | [test-design](skills/test-design/SKILL.md) | 设计用例、补充测试、分析覆盖并验证功能与回归范围 |
| 审查变更 | [code-review](skills/code-review/SKILL.md) | 检查回归、需求和规范 |
| 设计讨论 | [grill-me](skills/grill-me/SKILL.md) | 默认只讨论，明确要求时按[记录规则](skills/grill-me/references/documentation.md)维护术语和决策 |
| 需求整理 | [to-spec](skills/to-spec/SKILL.md) | 记录已确认的业务行为与验收条件 |
| 任务拆分 | [to-tickets](skills/to-tickets/SKILL.md) | 划分可验证的任务并标记依赖 |
| 架构评估 | [improve-codebase-architecture](skills/improve-codebase-architecture/SKILL.md) | 基于调用路径评估改进价值 |
| 会话交接 | [handoff](skills/handoff/SKILL.md) | 保存任务进度或在新会话中接续 |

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
python3 install.py --update --dry-run
python3 install.py --update
```

Claude Code 更新时加上 `--target claude`。更新会先将被替换文件的旧内容备份到 `~/.personal-agent-skills/backups/` 下的独立目录，终端会打印具体路径。若要还原某个文件，请对照备份将它复制回对应位置。

从旧版升级时，请从安装命令中去掉 `--eli5`。新版已移除 `eli5`，将 `grill-with-docs` 合并到 `grill-me`，并新增 `test-design`。安装器保留本地旧技能和已有的项目规则。需要同步清理时，先核对本地修改，再将两个旧技能目录移出安装位置，并对照模板更新项目的 `AGENTS.md`。

## 验证

```bash
python3 -m unittest discover -s tests -v
```

测试使用临时用户和项目目录，覆盖安装预览、重复安装、跨工具安装、旧目录兼容、备份与项目规则保护。

## 参考

中文开发工作流借鉴了 [Matt Pocock 的 Skills](https://github.com/mattpocock/skills)，针对个人开发习惯做了调整。文件组织参考 [Agent Skills 规范](https://agentskills.io/specification)。各工具的发现规则见 [Codex](https://learn.chatgpt.com/docs/build-skills)、[Claude Code](https://code.claude.com/docs/en/skills)、[OpenCode](https://opencode.ai/docs/skills/) 和 [GitHub Copilot](https://docs.github.com/en/copilot/concepts/customizations/agent-skills)。
