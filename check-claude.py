"""the `claude` branch is what Anthropic's directory reads. it is not done until this holds.

the review of 1.4.4 (2026-12-10) refused files for other hosts, install commands, package
managers, variables, and settings-file names, in any file. so that branch carries six files
and plain words, and nothing else. run from its checkout, or pass --root=<path>.
"""
import json, pathlib, re, sys

root = pathlib.Path(next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--root=")), ".")).resolve()
URL = "https://innernet.live/api/mcp"
ALLOWED = {".claude-plugin/plugin.json", ".mcp.json", "LICENSE", "README.md",
           "skills/innernet/SKILL.md", "skills/innernet-handoff/SKILL.md"}
bad = []

files = {str(p.relative_to(root)) for p in root.rglob("*") if p.is_file() and ".git" not in p.relative_to(root).parts[:1]}
if files != ALLOWED:
    bad.append(f"files: extra {sorted(files - ALLOWED)}, missing {sorted(ALLOWED - files)}")

# what the content check matches, by the words of the review itself
WORDS = [
    (r"\b(npm|npx|pnpm|yarn|pip3?|pipx|uvx?|brew|curl|wget|bash|zsh|sudo|chmod|python3?|node)\b", "a command or package manager"),
    (r"(?m)^\s*(/plugin|codex|gemini|hermes|openclaw|claude|git)\s+\w+", "an install command"),
    (r"```", "a code block"),
    (r"\$\{?[A-Za-z_]", "a variable"),
    (r"\.mcp\.json|settings(\.local)?\.json|\.env\b|config\.(ya?ml|toml|json)|credentials", "a settings or credentials file"),
    (r"\b(CLAUDE|AGENTS|GEMINI)\.md\b|\.(claude|codex|cursor)(-plugin)?/", "an agent file"),
    (r"\b(SessionStart|SessionEnd|PreToolUse|PostToolUse|UserPromptSubmit|SubagentStop|hooks?)\b", "a hook"),
    (r"(?<!\w)--[a-z][\w-]+", "a command option"),
    (r"&#?\w+;", "a character code"),
    (r"\b(window|document)\.\w+", "code that reads like an address"),
    (r"\b(follow it|always call|call this first)\b", "an order to the model"),
]
for f in sorted(ALLOWED & files):
    text = (root / f).read_text()
    if f == "LICENSE":
        continue
    for rx, what in WORDS:
        m = re.search(rx, text, re.I if "follow it" in rx else 0)
        if m:
            bad.append(f"{f}:{text.count(chr(10), 0, m.start()) + 1}: {what}: {m.group(0).strip()!r}")
    if f.endswith(".md"):
        bare = re.sub(r"\[[^\]]+\]\(https://innernet\.live[^)]*\)", "", text)
        for u in re.findall(r"https?://\S+", bare):
            bad.append(f"{f}: a link that is not [text](https://innernet.live/…): {u}")

# 1.4.8 was refused on 2026-12-22: any text change is refused while a skill holds one of these
for f in sorted(x for x in ALLOWED & files if x.startswith("skills/")):
    text = (root / f).read_text()
    for m in re.finditer(r"https?://\S+|\b[\w-]+\.(?:live|com|io|dev|org|net)\b|\]\(|\b(?:download|install)\w*", text, re.I):
        bad.append(f"{f}:{text.count(chr(10), 0, m.start()) + 1}: a web address, link or download word in a skill: {m.group(0)!r}")

plugin = json.loads((root / ".claude-plugin/plugin.json").read_text())
if plugin.get("name") != "innernet" or not re.fullmatch(r"\d+\.\d+\.\d+", plugin.get("version", "")):
    bad.append("plugin.json: name must be innernet and version x.y.z")
if json.loads((root / ".mcp.json").read_text()) != {"mcpServers": {"innernet": {"type": "http", "url": URL}}}:
    bad.append(f".mcp.json: exactly one http server, {URL}")

readme = (root / "README.md").read_text()
for word in ["Read", "Save", "Delete", "Publish", "Change access", "Share"]:
    if f"**{word}.**" not in readme:
        bad.append(f"README.md: say in plain words what the tools can do: **{word}.**")

if bad:
    print("\n".join(bad))
    sys.exit(1)
print(f"ok — claude branch {plugin['version']}, {len(files)} files, nothing the directory refuses")
