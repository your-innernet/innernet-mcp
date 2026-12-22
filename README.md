# innernet-mcp tooling

release tooling for the innernet plugin, kept off `main` so the plugin folder holds
only what the claude directory accepts (markdown, text, json, yaml, images).

- `check.py` — the package contract. ci runs it on every push to `main`:
  `python3 .tools/check.py --root=.` (pass `--offline` to skip the live tool list).
- `publish-registry.sh` — publishes `server.json` to the official MCP registry.
  run it from a `main` checkout: `bash path/to/publish-registry.sh .`
- `platforms.py` — builds one branch per platform from `main`: claude, chatgpt, cursor, gemini, hermes, muse.
  `build` checks them all and touches nothing, `status` says which are behind, `release --push` adds one commit
  to each. never edit a platform branch by hand: change `main`, or `platforms/<name>.md`, or `platforms/shared/`.
- `check-claude.py` — what the `claude` branch may hold, by the words of Anthropic's own review: six files, plain
  words, no commands. `platforms.py` runs it.
