#!/usr/bin/env bash
# Install SDLC skills for Main Agents and Child Agents.
# Shared files include the workflow, templates and Agent, Ticket System and Launcher protocols.
set -euo pipefail

usage() {
  cat <<'EOF'
Usage: ./install.sh [--agent <names>] [--repo <path>] [--dry-run]

  --agent    Comma-separated names: claude, codex, cursor, droid, or all (default).
             Example: --agent claude,cursor. Repeated names install once.
  --repo     Install into one repository instead of your user-level folders.
  --dry-run  Print every action; write nothing.

Claude Code:  skills/<name>/ -> ~/.claude/skills/<name>/
              (--repo: <repo>/.claude/skills)
Codex CLI:    skills/<name>/ -> ~/.agents/skills/<name>/
              (--repo: <repo>/.agents/skills)
Droid:        the Codex CLI copy, which Droid Child Agents are told to read
Cursor:       skills/<name>/ -> ~/.cursor/skills/<name>/
              (--repo: <repo>/.cursor/skills)
Shared:       workflow/*.md -> ~/.sdlc/install/ (removes installed workflow.md and
              workflow-*.md files this release doesn't ship)
              templates/, intakes/, resolvers/ -> ~/.sdlc/install/ (also with --repo)
              doc-templates/ -> ~/.sdlc/install/doc-templates/ (also with --repo)
              protocols/    -> ~/.sdlc/install/protocols/ (includes launcher-*.md)
              dot-sdlc/*-default-fallback.md -> ~/.sdlc/ (also with --repo)
Never written: ~/.sdlc/templates/ (your Project Templates)
               ~/.sdlc/intakes/ and ~/.sdlc/resolvers/ (your intakes and resolvers)
EOF
}

SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
AGENT=all
REPO=""
DRY=0

need_value() {
  if [ "$2" -lt 2 ]; then
    echo "install.sh: $1 needs a value" >&2
    exit 2
  fi
}

while [ $# -gt 0 ]; do
  case "$1" in
    --agent) need_value "$1" $#; AGENT="$2"; shift 2 ;;
    --agent=*) AGENT="${1#*=}"; shift ;;
    --repo) need_value "$1" $#; REPO="$2"; shift 2 ;;
    --repo=*) REPO="${1#*=}"; shift ;;
    --dry-run) DRY=1; shift ;;
    -h|--help) usage; exit 0 ;;
    *) echo "install.sh: unknown argument: $1" >&2; usage >&2; exit 2 ;;
  esac
done

INSTALL_CLAUDE=0
INSTALL_CODEX=0
INSTALL_CURSOR=0
AGENTS="$AGENT,"
while [ -n "$AGENTS" ]; do
  name="${AGENTS%%,*}"
  AGENTS="${AGENTS#*,}"
  case "$name" in
    claude) INSTALL_CLAUDE=1 ;;
    codex) INSTALL_CODEX=1 ;;
    cursor) INSTALL_CURSOR=1 ;;
    droid) INSTALL_CODEX=1 ;;
    all) INSTALL_CLAUDE=1; INSTALL_CODEX=1; INSTALL_CURSOR=1 ;;
    *) echo "install.sh: invalid --agent name '$name'; use comma-separated claude, codex, cursor, droid or all" >&2; exit 2 ;;
  esac
done

if [ -n "$REPO" ]; then
  if [ ! -d "$REPO" ]; then
    echo "install.sh: --repo $REPO is not a directory" >&2
    exit 2
  fi
  REPO="$(cd "$REPO" && pwd)"
fi

# Print each action; run it unless --dry-run.
run() {
  echo "+ $*"
  if [ "$DRY" -eq 0 ]; then
    "$@"
  fi
}

# Copy every skills/<name>/ into $1/<name>/, overwriting files in place.
install_skills() {
  local dest="$1" dir name
  run mkdir -p "$dest"
  for dir in "$SRC"/skills/*/; do
    name="$(basename "$dir")"
    run mkdir -p "$dest/$name"
    run cp -R "$dir." "$dest/$name/"
  done
  # SDLC renamed these skills to code-writer and code-writer-planner; remove copies left by earlier installs.
  run rm -rf "$dest/engineer" "$dest/engineer-planner"
}

install_claude() {
  local base="${REPO:-$HOME}/.claude"
  echo "== Claude Code: $base"
  install_skills "$base/skills"
}

install_codex() {
  local skills
  if [ -n "$REPO" ]; then
    skills="$REPO/.agents/skills"
  else
    skills="$HOME/.agents/skills"
  fi
  echo "== Codex CLI and Droid: $skills"
  install_skills "$skills"
}

install_cursor() {
  local base="${REPO:-$HOME}/.cursor"
  echo "== Cursor: $base"
  install_skills "$base/skills"
}

# Main Agents and Child Agents share these instructions and selected protocols.
run mkdir -p "$HOME/.sdlc/install"
# Remove installed workflow.md and workflow-*.md files this release doesn't ship, so no Agent reads stale rules; name new workflow files to match.
for installed in "$HOME"/.sdlc/install/workflow.md "$HOME"/.sdlc/install/workflow-*.md; do
  if [ -f "$installed" ] && [ ! -f "$SRC/workflow/$(basename "$installed")" ]; then
    run rm -f "$installed"
  fi
done
run cp "$SRC"/workflow/*.md "$HOME/.sdlc/install/"
for shared in templates intakes resolvers; do
  run mkdir -p "$HOME/.sdlc/install/$shared"
  run cp -R "$SRC/$shared/." "$HOME/.sdlc/install/$shared/"
done
# SDLC no longer ships this Project Template; remove copies left by earlier installs.
run rm -f "$HOME/.sdlc/install/templates/public-github-project.md"

run mkdir -p "$HOME/.sdlc/install/doc-templates"
run cp -R "$SRC/doc-templates/." "$HOME/.sdlc/install/doc-templates/"
run mkdir -p "$HOME/.sdlc/install/protocols"
run cp -R "$SRC/protocols/." "$HOME/.sdlc/install/protocols/"
run mkdir -p "$HOME/.sdlc"
run cp "$SRC"/dot-sdlc/*-default-fallback.md "$HOME/.sdlc/"

# Install skills last, so a new skill never runs against old shared files.
if [ "$INSTALL_CLAUDE" -eq 1 ]; then install_claude; fi
if [ "$INSTALL_CODEX" -eq 1 ]; then install_codex; fi
if [ "$INSTALL_CURSOR" -eq 1 ]; then install_cursor; fi

if [ "$DRY" -eq 1 ]; then
  echo "Dry run: nothing was written."
else
  echo "Done."
fi
