<p align="center"><img src=".claude-plugin/icon.png" alt="innernet" width="96" height="96"></p>

# innernet

the memory your AI tools share. innernet keeps one versioned memory for every
project you work on and for you — what you're building, what you decided and
why, what's in motion — and every tool you connect (Claude, ChatGPT, Codex,
Cursor, any MCP client) reads and writes that same memory. open a project in
Claude and the conversation picks up where your other tools left off.

this plugin brings that memory into your AI tool: the innernet connector plus two
skills that tell the assistant when and how to use it.

## what's inside

- **innernet connector** — the remote MCP server at `https://innernet.live/api/mcp`.
  you sign in once through innernet's own OAuth page in your browser.
- **innernet skill** — find the project you're talking about, load it, answer
  from the part of the memory that matters, save decisions back, keep the
  project's task list current, read the rooms you share with other people, move
  your memory in from this assistant or export all of it, and remember durable
  things about you that you choose to share.
- **innernet-handoff skill** — "where did I leave off?", and a short handoff note when
  you wrap up, so the next tool continues.

## use it

one repo, every host. the same connector and the same two skills, packaged for each:

**claude.ai · cowork** — customize → plugins → add, then connect innernet from
the plugin's connectors tab and sign in.

**claude code**

```
/plugin marketplace add your-innernet/innernet-mcp
/plugin install innernet@innernet
```

**codex**

```
codex plugin marketplace add your-innernet/innernet-mcp
codex plugin add innernet@innernet
```

**cursor** — install innernet from the cursor marketplace, or add this repo as a plugin.

**grok bot** — grok bot installs plugins from the cursor marketplace, so the same
listing is one press there. without it, ask your bot: *add the custom MCP server
innernet at https://innernet.live/api/mcp*, press connect on the card it shows,
and sign in.

**grok · perplexity · le chat** — add a custom connector (grok.com/connectors,
perplexity's plugins, le chat's connectors) and paste `https://innernet.live/api/mcp`.

**hermes agent** — `hermes plugins install innernet` (the hermes plugin catalog),
then add the server to `~/.hermes/config.yaml` with `auth: oauth` and run
`hermes mcp login innernet`. the hermes package lives on the
[`hermes` branch](https://github.com/your-innernet/innernet-mcp/tree/hermes/hermes).

**openclaw**

```
openclaw mcp set innernet '{"url":"https://innernet.live/api/mcp","transport":"streamable-http","auth":"oauth"}'
openclaw mcp login innernet
```

**gemini cli**

```
gemini extensions install https://github.com/your-innernet/innernet-mcp
```

**any other MCP client** — add the remote server `https://innernet.live/api/mcp`.
it is listed in the official MCP registry as `live.innernet/innernet`.

every app, with the shortest way into each: https://innernet.live/docs/everywhere

you need a free account at [innernet.live](https://innernet.live). never paste
an api key into a chat — the sign-in handles it.

try:

- "load my innernet project context"
- "what did we decide about pricing? check innernet"
- "where did I leave off?"
- "hand off — save my progress"

## what its tools can do

- **read** your projects, tasks, handoff notes, the personal memory you let a tool see, and the rooms you belong to.
- **save** pages, notes, tasks, documents and facts about you. saves are versioned.
- **delete** a memory, a page or a whole project, for good, after showing what would go and only on your yes.
- **publish**, when you ask, a skill to innernet's public community page. for someone else's skill, innernet may
  email its author. you can take it down again.
- **change access**: make, change or remove your own agents, set what each may read, make or revoke their keys.
- **share**: what you add to a shared room is seen by its members.

it does not send messages for you, make payments or buy anything. a community skill is something you read on its
page and add yourself; an assistant gets its description and link, never its text.

## one source, one branch per platform

`main` is the source: the version, the skills, the connector and every manifest. each platform reads a branch of
its own, built from `main` and never edited by hand, so a change for one directory cannot break another.

| branch | read by | what differs |
|---|---|---|
| `main` | Codex, Cursor and Gemini installs straight from this repo; the MCP registry (`server.json`) | everything, for every host |
| `claude` | Claude's directory | six files, plain words, no commands, no images |
| `chatgpt` | the package uploaded to the ChatGPT directory | the listing's own package name, no screenshots |
| `cursor` | Cursor marketplace · Grok Bot | the Cursor manifest only |
| `gemini` | Gemini CLI extensions | the Gemini manifest only |
| `hermes` | the Hermes plugin catalog, pinned to one commit | the package sits in `hermes/` |
| `muse` | nobody installs it: Meta's Muse reviews the live server | the connector entry and its words |

every platform signs in to the same live server, `https://innernet.live/api/mcp`, so the tools are the same everywhere.

## data

- the plugin runs nothing on your machine: no scripts, hooks, or local servers.
  it is two markdown skills and one connector entry.
- the only destination is innernet.live. Claude sends the connector what a
  tool call carries — a project name, your question, or the text you ask it to
  save — and innernet returns what your memory holds. innernet cannot open
  Claude's memory, your chat history or your files by itself. when you ask to bring
  your memory over, Claude writes out what it remembers of you, which can include
  earlier chats, and you see what moved in.
- inside innernet, a few model providers do work on what you saved: Anthropic writes and
  folds, DeepInfra makes the embeddings retrieval uses, and TypeSafe's decision model,
  reached through OpenRouter with zero data retention, picks which saved sections answer an
  ask and sorts captures. the privacy policy names each one and what it sees.
- saves are written to your innernet account, versioned, and visible on your
  dashboard; you can edit or delete any of it there. personal memory is gated
  by disclosure levels you set, and private facts are never returned to an AI.
- tools that change data ask before running, and the skills tell Claude to say
  what it saved.

privacy policy — https://innernet.live/privacy · terms — https://innernet.live/terms

## releasing

1. raise `version` in all four manifests on `main` (claude, codex, cursor, gemini) in one pull request.
2. from a clone, with the `tools` branch checked out beside it: `python3 tools/platforms.py release --push`.
   it builds all six branches, checks each against its platform's rules, and adds one commit to each.
3. each directory then has its own last step: Claude picks the branch up by itself, ChatGPT takes a package made
   from `chatgpt`, Hermes takes a pull request that moves its pinned commit, the registry takes `publish-registry.sh`.

what differs per platform lives on the `tools` branch: `platforms.py`, `platforms/<name>.md`, and
`platforms/shared/` for the words said to everyone. ci builds all six on every change to `main`, and once a day
checks that no branch has fallen behind.

## support

docs — https://innernet.live/docs/connect · email — yours@innernet.live

MIT licensed.
