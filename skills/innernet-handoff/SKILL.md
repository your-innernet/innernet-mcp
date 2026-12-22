---
name: innernet-handoff
description: Pick up where the last session left off, and leave the next one a note. Use when the user asks "where did I leave off" or wants to pick a project back up, and when they say "hand off", "wrap up", or "save my progress".
---

Every innernet project has a handoff channel: a short, living "where I left off"
note, distinct from the project's maintained status. It is written by whichever
tool worked last and read by whichever tool works next — so a session started here
continues one started in Codex, Claude, or Cursor.

## when they pick work back up

1. `innernet_list_projects` → the slug (or use the one the user names).
2. `innernet_handoff_read { project_slug }` and present it back to the user in chat, as
   "where you left off" — do not read it silently. Then continue from there.
3. If the note names open work, offer to pick it up.

## when they hand off or wrap up

1. `innernet_handoff_write { project_slug, document }` — rewrite the note with THIS session's
   working context: what shipped, what is next, gotchas. Keep the template header
   line; keep it short and scratch-like. Every write is kept in history, so nothing is lost.
2. If the session changed what the project IS — a decision, a direction, a shipped
   piece — save that with `innernet_save_context` as well (the present, with one
   dated `## history` line for what it superseded). The handoff is scratch; the map is memory.
3. If the user told you something lasting about themselves along the way (how they like
   to work, a preference, a standing instruction), that is not the project's: it goes to
   `innernet_self_capture`, so every tool they use has it.
4. Anything the user still owes themselves: `innernet_task_create`.

## carry it lightly

Reproduce the note in chat when reading it. When you write it, say so in one line.
If innernet asks for sign-in, the user does it in their browser, on innernet's own page.
Nothing secret belongs in the chat: never ask the user to paste a key there.
