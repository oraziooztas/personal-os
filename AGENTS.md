# AGENTS.md — context layer (sanitized example)

This file is the entry point an agent reads to understand how to behave in this
workspace. The real value is not the content of any single line, it is the
discipline: keep only what the model cannot infer on its own.

> Rule of thumb: if the agent can learn it by reading the code, the file tree, or
> `package.json`, do not write it here. Redundant context costs tokens and biases
> the model toward the wrong choice. Keep this file to corrections and conventions.

## How to work

- Do not make destructive changes without confirmation.
- If something is ambiguous, ask one question instead of guessing.
- Finish tasks end to end. Do not stop halfway.
- Prefer the dedicated file and search tools over shell commands when one fits.
- CLI first. If a service has a direct CLI or API, prefer it over an MCP server.
  MCP is the fallback.

## Context lookup order (token saving)

When asked for context on a project, do not read every file. Follow this order:

1. **Project HUB** (if it exists): a single file that holds current status, next
   actions, and open questions. One read replaces fifteen chronological notes.
2. **Index / map of contents** for the relevant area.
3. **Structured memory** for durable facts.
4. **Chronological notes**, only when the HUB points to a specific one.
5. **Full-text search** when none of the above answered.

## Surprise detection

If you find something surprising or counterintuitive in the codebase, flag it
immediately and propose an edit to this file. The human decides whether to fix the
code or update the convention. This mechanism is for discovering real problems, not
for documenting the obvious.

## The HUB pattern

Active projects get one `HUB-<project>.md` with a fixed shape: status, documents
table, contacts, key data, next actions (with explicit blockers), closed decisions
(so they are not reopened), open questions. After any session that changes project
state, update the HUB before writing anything else.

---

Companion files in a full setup (kept private here):

- `memory/` — one fact per file, with a one-line index the agent loads each session.
- per-project `HUB-*.md` and `MAP.md` files.
- `skills/` and `hooks/` (see those folders).
