#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TARGET="${1:-}"
DRY_RUN="${2:-}"

usage() {
  cat <<'EOF'
Usage:
  ./scripts/install.sh codex [--dry-run]    # Install all skills to ~/.codex/skills/
  ./scripts/install.sh gemini [--dry-run]   # Install codex-delegate to ~/.gemini/config/skills/
  ./scripts/install.sh agents [--dry-run]   # Install all skills to ~/.agents/skills/
  ./scripts/install.sh all [--dry-run]      # Install to both codex and gemini
EOF
}

copy_skill() {
  local src="$1"
  local dest_root="$2"
  local name
  name="$(basename "$src")"
  local dest="$dest_root/$name"
  if [[ "$DRY_RUN" == "--dry-run" ]]; then
    echo "[dry-run] $src -> $dest"
    return
  fi
  mkdir -p "$dest_root"
  rm -rf "$dest"
  cp -R "$src" "$dest"
  echo "Installed: $name -> $dest"
}

install_all_to() {
  local dest_root="$1"
  for group in dev-ops writing video; do
    for skill_dir in "$ROOT/skills/$group"/*; do
      [[ -d "$skill_dir" ]] || continue
      copy_skill "$skill_dir" "$dest_root"
    done
  done
}

case "$TARGET" in
  codex)
    install_all_to "$HOME/.codex/skills"
    ;;
  gemini)
    copy_skill "$ROOT/skills/dev-ops/codex-delegate" "$HOME/.gemini/config/skills"
    ;;
  agents)
    install_all_to "$HOME/.agents/skills"
    ;;
  all)
    install_all_to "$HOME/.codex/skills"
    copy_skill "$ROOT/skills/dev-ops/codex-delegate" "$HOME/.gemini/config/skills"
    ;;
  *)
    usage
    exit 1
    ;;
esac
