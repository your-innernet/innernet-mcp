# innernet

innernet keeps one versioned memory of your projects and of you: what you are building, what you decided and why, and what is in motion. Every AI tool you connect reads and writes the same memory, so a conversation in Hermes can pick up where another tool left off.

This is the package for Hermes Agent.

## What is inside

- **The innernet connector.** A remote server run by innernet at innernet.live. You sign in once, in your browser, on innernet's own page.
- **The innernet skill.** Finds the project you are talking about, answers from the part of the memory that matters, and saves decisions back when they are worth keeping.
- **The innernet-handoff skill.** Tells you where you left off, and leaves a short note for next time when you wrap up.

You need a free innernet account.

## Install

```
hermes plugins install innernet
```

Then turn on the sign-in. A portable package cannot ask for it on its own, so add the server to `~/.hermes/config.yaml` (an entry there wins over the package's own copy):

```yaml
mcp_servers:
  innernet:
    url: "https://innernet.live/api/mcp"
    auth: oauth
```

And sign in once:

```
hermes mcp login innernet
```

## What the connector's tools can do

**Read.** Your projects, their tasks and handoff notes, the personal memory you let Hermes see, and the shared rooms you belong to.

**Save.** Project pages, notes, tasks, handoff notes, documents and facts about you. When you ask to bring your memory over, Hermes sends what it remembers of you, and you see what moved in. Saves are versioned, and you can edit or delete them in innernet.

**Delete.** A single memory, a page or a whole project, for good. innernet first shows exactly what would go, and deletes only after you confirm. Merging a branch replaces pages in the project it is merged into.

**Publish.** When you ask, a skill you wrote, or one you found, goes on innernet's public community page, where anyone can read and copy it. For someone else's skill, innernet may email its author to say it is there. You can take a skill down again.

**Change access.** Make, change or remove your own AI agents, set how much of your memory each one may read, and create or revoke their access. Wider access waits for your yes on innernet's site.

**Share.** What you add to a shared room is seen by the people in that room.

The tools do not send messages for you, make payments, or buy anything.

## Skills from the community

You can ask Hermes to look for a skill on innernet's public community. It gets descriptions and links, not the skills themselves. You read a skill on its page and choose there whether to add it to your innernet.

## Your data

- The package runs nothing on your computer. It is configuration and two text files.
- Everything goes to innernet.live and nowhere else from Hermes. A request carries a project name, your question, or the text being saved. innernet cannot open Hermes's memory, your chat history or your files by itself. If you ask to bring your memory over, Hermes writes out what it remembers of you, which can include earlier chats.
- Inside innernet, a few model providers work on what you saved, to sort it and to find the parts that answer a question. The privacy policy names each one and what it sees.
- Private facts are held back unless you clear them for Hermes in innernet.
- Export everything at any time.

## Try it

- "Load my innernet project context."
- "What did we decide about pricing? Check innernet."
- "Where did I leave off?"
- "Wrap up and save my progress."

## Links

- [Documentation](https://innernet.live/docs/connect)
- [Privacy policy](https://innernet.live/privacy)
- [Terms](https://innernet.live/terms)
- Support: yours@innernet.live

MIT licensed.
