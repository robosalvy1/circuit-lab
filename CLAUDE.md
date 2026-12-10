@AGENTS.md

## Claude Code specifics

- The project `Stop` hook auto-commits and pushes after every turn (`.claude/settings.json` →
  `scripts/autosave.sh claude-agent`). You don't need to push manually, but do make a meaningful commit when you
  finish a logical unit of work.
- Git add/commit/push/pull and the repo scripts are pre-approved in project permissions. Force-push and changing
  repo visibility are denied.
- Subagents you spawn work in this same checkout, and the parent's Stop hook saves their work.
- For PDFs, use the Read tool with `pages` to see diagrams. Use `scripts/pdf-to-text.sh` only for search.
