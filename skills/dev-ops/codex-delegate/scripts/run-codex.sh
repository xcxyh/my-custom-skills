#!/usr/bin/env bash
# 用法: run-codex.sh <工作目录> "<任务描述>"
set -euo pipefail
if [ "$#" -lt 2 ]; then
  echo "usage: $0 <dir> <prompt...>" >&2
  exit 2
fi
DIR="$1"; shift
PROMPT="$*"
OUT="$(mktemp -t codex-last).md"
codex exec \
  -C "$DIR" \
  -s workspace-write \
  --ephemeral \
  --skip-git-repo-check \
  -o "$OUT" \
  "$PROMPT" >&2
echo "LAST_MESSAGE_FILE=$OUT"
echo "----- codex last message -----"
cat "$OUT"
