# innernet-mcp tooling

release tooling for the innernet plugin, kept off `main` so the plugin folder holds
only what the claude directory accepts (markdown, text, json, yaml, images).

- `check.py` — the package contract. ci runs it on every push to `main`:
  `python3 .tools/check.py --root=.` (pass `--offline` to skip the live tool list).
- `publish-registry.sh` — publishes `server.json` to the official MCP registry.
  run it from a `main` checkout: `bash path/to/publish-registry.sh .`
- `check-claude.py` — the contract of the `claude` branch, the one Anthropic's directory
  reads: six files, plain words, no commands, no other host's files. run it from a
  `claude` checkout before every push there: `python3 path/to/check-claude.py --root=.`
  the skills, manifest and connector on that branch are the same files as on `main`.
