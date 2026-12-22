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

{{can-do}}

## Skills from the community

{{skills}}

## Your data

- The package runs nothing on your computer. It is configuration and two text files.
{{data}}

## Try it

- "Load my innernet project context."
- "What did we decide about pricing? Check innernet."
- "Where did I leave off?"
- "Wrap up and save my progress."

## Links

{{links}}
