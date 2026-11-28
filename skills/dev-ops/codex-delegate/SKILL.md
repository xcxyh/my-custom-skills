---
name: codex-delegate
description: >-
  把确定性任务或用户主动要求委派的任务交给本机 Codex CLI（codex exec）非交互执行。
  适用于：目标和范围明确的编码、重构、批量改写、补单测、按规范生成代码、修 lint/bug，以及用户明确指定交给 Codex 处理的任务。
  不适用于：需求尚不明确、需要和用户来回探讨确认的任务。
---

# Codex Delegate

## 何时委派
满足以下任一条件即可委派：
1. **用户主动要求**交给 Codex 执行；
2. **确定性任务**：目标、涉及文件范围和预期结果能清晰描述（如明确的功能实现、批量改写、补单测、格式/lint 修复、按清单重构等）。

仅当需求本身模糊、需要和用户多轮澄清决策时，先与用户确认再决定是否委派。

## 调用方式
单独作为一条命令运行 [run-codex.sh](./scripts/run-codex.sh)（不要和其它命令用 `&&` 串联，方便按前缀放行）：

    bash $HOME/.gemini/config/skills/codex-delegate/scripts/run-codex.sh <工作目录> "<任务描述>"

- 任务描述尽量写清楚：目标文件、具体改动、注意事项/禁止改动范围，以及（如有）验收命令。
- Codex 需要读取 `~/.codex/config.toml` 并联网访问模型 API，在 Antigravity 沙箱内必然失败（`Operation not permitted`），直接用 `BypassSandbox: true` 运行这一条命令；Codex 自身仍以 `workspace-write` 沙箱限制写入范围。
- 执行可能需要数分钟，用较短的 WaitMsBeforeAsync 让它转后台，等待完成通知，不要轮询。

## 校验
1. 读取脚本输出中的 `LAST_MESSAGE_FILE`，确认 Codex 的结论；
2. 在工作目录运行 `git diff --stat` 和 `git diff`（非 git 目录则直接检查目标文件），审查改动是否符合预期；
3. 如有验收命令则运行校验；失败时最多再委派一次并附上失败输出，仍失败则自己接手。
