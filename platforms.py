"""one source, one branch per platform.

`main` of innernet-mcp is the source: the version, the skills, the connector, the manifests.
every platform reads a branch of its own, built from main by this script and never edited by
hand, so a change for one directory cannot break another. what differs per platform is here
(PLATFORMS) and in platforms/<name>.md; what is said to everyone is in platforms/shared/.

  python3 platforms.py build   [--source=origin/main] [--out=DIR] [name…]   build and check, touch no branch
  python3 platforms.py status  [--source=origin/main]                       is every branch on origin in step?
  python3 platforms.py release [--source=origin/main] [--push] [name…]      commit each branch; push with --push

run it inside a clone of innernet-mcp (or pass --repo=PATH). it adds commits on top of each
branch and never forces, so a commit a catalog has pinned stays reachable.
"""
import json, os, pathlib, re, subprocess, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
opts = dict(a[2:].split("=", 1) if "=" in a else (a[2:], "1") for a in sys.argv[1:] if a.startswith("--"))
words = [a for a in sys.argv[1:] if not a.startswith("--")]
REPO = pathlib.Path(opts.get("repo", ".")).resolve()
SOURCE = opts.get("source", "origin/main")
URL = "https://innernet.live/api/mcp"
SKILLS = ["skills/innernet/SKILL.md", "skills/innernet-handoff/SKILL.md"]
AGENTS = ["skills/innernet/agents/openai.yaml", "skills/innernet-handoff/agents/openai.yaml"]


def git(*args, data=None, env=None):
    return subprocess.run(["git", "-C", str(REPO), *args], input=data, env={**os.environ, **(env or {})},
                          check=True, capture_output=True).stdout


def src(path):
    return git("show", f"{SOURCE}:{path}")


def edit_json(raw, fn):
    d = json.loads(raw)
    fn(d)
    return (json.dumps(d, indent=2, ensure_ascii=False) + "\n").encode()


# ── what each platform needs changed ─────────────────────────────────────────

def chatgpt_manifest(raw):
    def fn(d):
        # the listing's own package name: another name reads as another plugin
        d["name"] = "app-6a9d801edf548191b5c343c572185c8f"
        # refused in an uploaded package; the listing keeps its own pictures
        d["interface"].pop("screenshots", None)
    return edit_json(raw, fn)


def hermes_files(version):
    author = {"name": "innernet", "email": "yours@innernet.live", "url": "https://innernet.live"}
    manifest = {
        "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json", "name": "innernet", "version": version,
        "description": "one memory for every AI tool. connects the hosted innernet memory over remote MCP with a one-time "
                       "browser sign-in: load a project's context, answer from what was decided before, save new decisions "
                       "back, and pick up where the last tool left off.",
        "author": author, "homepage": "https://innernet.live/docs/everywhere#hermes-agent",
        "repository": "https://github.com/your-innernet/innernet-mcp", "license": "MIT",
        "keywords": ["memory", "context", "projects", "handoff", "mcp"]}
    mcp = {"$schema": "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json",
           "mcpServers": {"innernet": {"type": "streamable-http", "url": URL}}}
    dump = lambda d: (json.dumps(d, indent=2, ensure_ascii=False) + "\n").encode()
    # the hermes catalog reads the hermes/ folder
    return {"hermes/plugin.json": dump(manifest), "hermes/mcp.json": dump(mcp),
            **{f"hermes/{s}": src(s) for s in SKILLS}}


PLATFORMS = {
    "claude": {"host": "Claude", "copy": [".claude-plugin/plugin.json", ".mcp.json", *SKILLS]},
    "chatgpt": {"host": "ChatGPT", "copy": [".codex-plugin/plugin.json", ".mcp.json", *SKILLS, *AGENTS,
                                            "assets/icon.png", "assets/logo.png"],
                "change": {".codex-plugin/plugin.json": chatgpt_manifest}},
    "cursor": {"host": "Cursor", "copy": [".cursor-plugin/plugin.json", ".mcp.json", *SKILLS, "assets/icon.png"]},
    "gemini": {"host": "Gemini", "copy": ["gemini-extension.json", "GEMINI.md", *SKILLS]},
    "hermes": {"host": "Hermes", "copy": [], "make": hermes_files, "readme_also": "hermes/README.md"},
    # a connector, not a package: the branch is the record of what was submitted
    "muse": {"host": "Muse", "copy": [".mcp.json"]},
}


def readme(name, host):
    text = (HERE / "platforms" / f"{name}.md").read_text()
    for part in (HERE / "platforms" / "shared").glob("*.md"):
        text = text.replace("{{" + part.stem + "}}", part.read_text().strip("\n"))
    text = text.replace("{{host}}", host)
    left = re.findall(r"\{\{[\w-]+\}\}", text)
    if left:
        raise SystemExit(f"{name}.md: nothing fills {left}")
    return text.encode()


def files_for(name, version):
    p = PLATFORMS[name]
    out = {f: src(f) for f in [*p["copy"], "LICENSE"]}
    for f, fn in p.get("change", {}).items():
        out[f] = fn(out[f])
    if "make" in p:
        out.update(p["make"](version))
    out["README.md"] = readme(name, p["host"])
    if "readme_also" in p:
        out[p["readme_also"]] = out["README.md"]
    return out


# ── what must hold before a branch is written ────────────────────────────────

def problems(name, files, version):
    bad = []
    for f, raw in files.items():
        if f.endswith(".json"):
            d = json.loads(raw)
            if f.endswith("plugin.json") or f == "gemini-extension.json":
                if d.get("version") != version:
                    bad.append(f"{f}: version {d.get('version')}, main says {version}")
            for ref in [d.get("logo"), d.get("skills"), d.get("mcpServers"), d.get("contextFileName"),
                        *(d.get("interface", {}).get(k) for k in ["composerIcon", "logo"])]:
                if isinstance(ref, str):
                    r = ref.removeprefix("./")
                    if not any(x == r or x.startswith(r.rstrip("/") + "/") for x in files):
                        bad.append(f"{f}: points at {ref}, which this branch does not carry")
        if not f.endswith(".png") and re.search(rb"innernet_[0-9a-f]{8}|Bearer ", raw):
            bad.append(f"{f}: carries a credential")
    for f in files:
        if f.endswith("mcp.json") or f == "gemini-extension.json":
            e = json.loads(files[f])["mcpServers"]["innernet"]
            if (e.get("url") or e.get("httpUrl")) != URL or "command" in e:
                bad.append(f"{f}: innernet must be the one remote server, {URL}")
    if not any(f.endswith("mcp.json") or f == "gemini-extension.json" for f in files):
        bad.append("no connector entry")
    others = {"claude": ["Codex", "Gemini", "Hermes"], "chatgpt": ["Claude", "Gemini"], "muse": ["Claude", "Codex"],
              "cursor": ["Hermes", "Gemini"], "gemini": ["Hermes", "Codex"], "hermes": ["Codex", "Gemini"]}[name]
    for o in others:
        if o.encode() in files["README.md"]:
            bad.append(f"README.md: speaks of {o}")
    return bad


def tree(files):
    with tempfile.TemporaryDirectory() as t:
        env = {"GIT_INDEX_FILE": f"{t}/index"}
        for f in sorted(files):
            blob = git("hash-object", "-w", "--stdin", data=files[f]).decode().strip()
            git("update-index", "--add", "--cacheinfo", f"100644,{blob},{f}", env=env)
        return git("write-tree", env=env).decode().strip()


def tip(name):
    r = subprocess.run(["git", "-C", str(REPO), "rev-parse", "-q", "--verify", f"refs/remotes/origin/{name}"],
                       capture_output=True, text=True)
    return r.stdout.strip() or None


def main():
    if not words or words[0] not in ("build", "status", "release"):
        raise SystemExit(__doc__)
    names = words[1:] or list(PLATFORMS)
    version = json.loads(src(".claude-plugin/plugin.json"))["version"]
    source = git("rev-parse", "--short", SOURCE).decode().strip()
    ok, built = True, {}
    for n in names:
        files = files_for(n, version)
        bad = problems(n, files, version)
        with tempfile.TemporaryDirectory() as t:
            out = pathlib.Path(opts["out"]) / n if "out" in opts else pathlib.Path(t)
            for f, raw in files.items():
                (out / f).parent.mkdir(parents=True, exist_ok=True)
                (out / f).write_bytes(raw)
            if n == "claude":  # the strictest reader has a check of its own
                r = subprocess.run([sys.executable, str(HERE / "check-claude.py"), f"--root={out}"],
                                   capture_output=True, text=True)
                if r.returncode:
                    bad += r.stdout.strip().split("\n")
        built[n] = files
        if bad:
            ok = False
            print(f"✗ {n}\n  " + "\n  ".join(bad))
    if not ok:
        raise SystemExit(1)

    for n in names:
        t, at = tree(built[n]), tip(n)
        same = at and git("rev-parse", f"{at}^{{tree}}").decode().strip() == t
        if words[0] == "build":
            print(f"ok  {n:8} {version} · {len(built[n])} files")
        elif words[0] == "status":
            print(f"{'ok ' if same else '✗  '} {n:8} {'in step with main ' + source if same else 'behind main ' + source}")
            ok = ok and same
        elif same:
            print(f"ok  {n:8} already in step")
        else:
            parent = ["-p", at] if at else []
            c = git("commit-tree", t, *parent, "-m", f"{version} for {n}, built from main {source}").decode().strip()
            if "push" in opts:
                git("push", "origin", f"{c}:refs/heads/{n}")
            print(f"{'pushed' if 'push' in opts else 'made'}  {n:8} {c[:7]} {version} · {len(built[n])} files")
    if not ok:
        raise SystemExit("run: python3 platforms.py release --push")


main()
