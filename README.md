# WorkDesk-MD

**One folder where your AI agents remember your work.**

WorkDesk-MD is a simple way to organize everything you do with AI agents. It is a set of folders and Markdown files, plus rules that tell your agent how to use them. There is nothing to install. You give one document to your agent, and it builds the workdesk for you.

It works with agents that can read and write files, such as Pi, Codex, and Claude Code. See [what has been tested](#what-has-been-tested).

## Why I made this

Most of my day is now spent working with AI agents: thinking through plans, making decisions, researching, learning. I used to create a new folder for each thing, write some rules for the agent, and get going.

That worked until there were a lot of folders. Then the same problems kept coming back:

- **I kept repeating myself.** Every new folder needed the same instructions again. When I copied them, the copies slowly drifted apart.
- **Every morning started from zero.** A new session didn't know what I had finished yesterday, or what I had already ruled out.
- **I couldn't find my own work.** Good conclusions were scattered across folders, and an agent in one folder had no idea what was in the others.
- **I lost the reasons.** Months later I still had the plan, but not why I had chosen it.

I didn't want another app or a database to look after. I wanted to open a folder, start any agent, and carry on.

## The idea

**Keep the memory in files, not in the agent.** Chat histories stay inside one tool. Files can be read by any agent, on any computer, for years.

Everything else follows from that:

| Principle | What it means in practice |
|---|---|
| One folder for everything | Each piece of work is a subfolder. What you learn stays where you learned it. |
| Write shared rules once | Every project picks them up automatically. A project only adds what is special about it. |
| Save the state, not the chat | A short handoff file says where things stand and what comes next. |
| Find things by meaning | Every saved item has a short summary. The agent reads the summaries, picks the right file, and opens it. No vector database needed. |
| Keep the reasons | Decisions are saved with the options considered and why. Reversed decisions stay on record. |
| You stay in charge | The agent keeps the records. You decide what becomes a project, what gets deleted, and what gets pushed. |

## Get started

You need Git and an AI agent that can read and write files.

**1. Download this repository** into the folder where you want your workdesk to live:

```bash
git clone https://github.com/ai-workroot/workdesk-md.git
```

**2. Start your agent in that same folder** (not inside `workdesk-md`) and say:

> Follow workdesk-md/SETUP.md to set up my personal workdesk in ./my-work

**3. Answer a few questions** about your role and how you like to work. The agent creates the files, checks them, and tells you where to begin.

Your workdesk is separate from this repository, so you can delete the download afterwards.

> Download the file instead of giving your agent a link to it. Some agents summarize web pages, and the rules need to be copied word for word.

## A day with it

**Start something new.** In `my-work`, say *"Create a project for learning Python."* Then open an agent in the new project folder.

**Work as usual.** You fix a problem with garbled text in a spreadsheet. The agent saves what you learned, with a summary.

**Stop.** Say *"Wrap up."* The agent updates the handoff, lists what it saved, and commits.

**Come back tomorrow, even with a different agent.** Say *"Continue."* It tells you where you were and what comes next.

**Months later, in another project,** ask *"This file opens as question marks. Have I seen this before?"* The agent finds your old note and tells you where it is.

For small things that don't need a project, use `projects/daily`. Once a week, say *"Weekly review"* to see what got done, what is stuck, and what needs tidying up.

You can say all of this in your own words and your own language. [SETUP.md](SETUP.md) has the full list.

## Who it is for

Anyone who regularly works with AI agents: managers, product people, researchers, writers, students, developers. If you can open a folder and start an agent, you can use it.

It was a personal system first. To make it work for other people, I split it in two:

- **The framework** is the shared rules and templates. It is the same for everyone and can be upgraded.
- **Your part** is your profile, projects, and notes. It belongs to you, and upgrades leave it alone.

It is **not** meant to replace the repository and workflow of a software project, and it is not a shared team wiki. Each person has their own workdesk.

## What has been tested

The rules came from trying them, not just writing them down. I ran agents through realistic situations with made-up data, and fixed what broke. For example:

| What went wrong | What changed |
|---|---|
| After moving to another computer, the script needed for the next step was missing | Work in progress is now synced. Only `tmp/` is left out |
| A reversed decision replaced the original | Both are kept, with the reason for the change |
| A draft was given in the chat but never saved | Anything the agent produces is saved as a file |

| Agent | Status |
|---|---|
| Pi | Setup and everyday use tested with 1.12.0, in English and Chinese |
| Codex | Setup and continuing earlier work tested with 0.172.0, in non-interactive mode. Its sandbox may ask before committing from a project folder |
| Claude Code | Not tested yet. The files for it are included. Reports are welcome |

## Good to know

- **Rules are not guarantees.** Agents sometimes skip a step. Saying "wrap up" and doing the weekly review keep things in order.
- **Keep your workdesk private.** If you sync it, use a private repository. For company work, use a place your company allows.
- **Never store passwords, keys, or customers' personal data in it.** The rules tell the agent not to, but check for yourself.

## Upgrading

Download the new version and tell your agent:

> Follow workdesk-md/SETUP.md to upgrade my workdesk in ./my-work

It replaces the shared rules and templates, asks about anything you changed in them, and leaves your own content alone.

## Contributing

Tell us what broke. The most useful report says which agent you used, what you said, what you expected, and what happened. Please remove private information first.

Suggestions for new rules are welcome too, but the workdesk should stay small. A rule should fix a problem someone actually had.

## License

[MIT](LICENSE)
