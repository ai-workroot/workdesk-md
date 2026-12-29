# WorkDesk-MD

**Use any AI agent. Keep everything you learn.**

WorkDesk-MD gives your work with AI agents one permanent home: a folder of plain Markdown files that any agent can read, continue, and add to.

- **Pick up where you left off**, even in a new session or with a different agent.
- **Build up your own knowledge** as you work, and find it again from any project.
- **Give every project its own rules**, without rewriting the common ones.
- **Nothing to install.** Give your agent one document and it builds the workdesk for you.

[Get started](#get-started) · [See it work](#see-it-work) · [How it works](#how-it-works) · [Setup guide](SETUP.md)

## The problem

AI agents are good at doing work. They are not good at keeping it.

If you use them every day, you have probably run into this:

- **You keep repeating yourself.** Each new folder needs the same instructions again. Copy them around and the copies drift apart.
- **Each session starts from zero.** The agent doesn't know what you finished yesterday or what you already ruled out.
- **What you learned gets lost.** Useful conclusions are scattered across chats and folders, and an agent in one project can't see the others.
- **You are tied to one tool.** Its memory stays inside it. Switch agents and you start over.

WorkDesk-MD fixes this with a simple idea: **keep the memory in your files, not in the agent.**

## Get started

You need an AI agent that can read and write files on your computer. Git is optional, but recommended for history and sync.

**1. Download this repository** into the folder where your workdesk should live. Use the **Code > Download ZIP** button, or:

```bash
git clone https://github.com/ai-workroot/workdesk-md.git
```

**2. Start your agent in that same folder**, not inside the downloaded one, and say:

> Follow workdesk-md/SETUP.md to set up my personal workdesk in ./my-work

If you used the ZIP, the folder is probably called `workdesk-md-main`.

**3. Answer a few questions** about your role and how you like to work. The agent creates the files, checks them, and tells you how to begin.

Your workdesk is separate from this repository. You can delete the download afterwards.

> Please download the file rather than giving your agent a link. Some agents summarize web pages, and the rules must be copied word for word.

## See it work

The quickest way to understand it is to switch agents halfway through a task.

1. In `my-work`, say **"Create a project for planning a team offsite."**
2. Open an agent in the new project folder. Work on the plan for a while, then say **"Wrap up."**
3. Open a *different* agent in the same folder and say **"Continue."**

The second agent tells you where things stand and what comes next. It never saw the first conversation. It read the handoff file.

Later, from any other project, you can ask **"Why did we choose that venue?"** The agent finds the saved decision, gives you the reasons, and shows you the file.

You can say these things in your own words and in your own language.

## What you can do with it

### Build up knowledge that is yours

As you work, the agent saves verified conclusions, decisions, source material, and finished work. Each saved item gets a short summary in an index. When you ask a question, the agent reads the summaries, picks the right file, and opens it. You don't have to remember file names, and you don't need a vector database.

It is all plain text in your own folder. You can read it, edit it, and take it anywhere.

### Use the right agent for each job

Use one agent for research and another for writing. Switch when a better one comes out, or when you hit a usage limit. The project's state is in the files, so the next agent can carry on.

### Give each project its own way of working

Common rules are written once and apply everywhere. Each project adds only what is special about it. For example:

| Project | Its own rules might say |
|---|---|
| Learning Python | Let me try first. Give hints only when I'm stuck. |
| Choosing a vendor | Always compare at least three options. State the cost of each. |
| Writing a newsletter | Friendly tone, under 600 words. Never publish without asking me. |

### Remember why, not just what

Decisions are saved with the options you considered and your reasons. If you change your mind, the old decision stays on record along with what changed.

### Handle small things without a project

One-off tasks go in `daily`, which is there from the start. Once a week, say **"Weekly review"** to see what got done, what is stuck, and which small things may deserve their own project. You decide. The agent only suggests.

## How it works

```text
my-work/
├── AGENTS.md         Shared rules for every project
├── ME.md             Who you are and how you like to work
├── INDEX.md          One summary per project
├── template/         Starting files for new projects
└── projects/
    ├── daily/        One-off tasks
    └── <project>/
        ├── AGENTS.md     Rules for this project only
        ├── HANDOFF.md    Where things stand and what comes next
        ├── INDEX.md      One summary per saved item
        ├── decisions.md  What was decided and why
        ├── notes/        What you learned
        ├── materials/    Source material
        ├── outputs/      Finished work
        └── workspace/    Work in progress
```

This is a simplified view. New projects start with only a few files, and the rest appear when they are needed.

There are two kinds of files, and they are kept apart:

- **The framework**: shared rules and templates. They are the same for everyone and can be upgraded.
- **Your content**: your profile, projects, and knowledge. Upgrades leave it alone.

That separation is what turned a personal habit into something anyone can use.

## Who it is for

Anyone who works with AI agents regularly and wants the results to add up: managers, product people, researchers, writers, students, consultants, developers.

It may not be for you if:

- **You only use AI in a browser chat.** The agent needs access to files on your computer.
- **You want to manage a codebase.** Keep code in its own repository with its own workflow. Use the workdesk for the thinking around it.
- **You need a shared team wiki.** This is a personal workdesk. Everyone has their own.

## WorkDesk-MD and AI Workroot

I also created [AI Workroot](https://github.com/ai-workroot/ai-workroot), a fuller system built on the same belief: your work should belong to you, not to any one agent. It has a command-line tool, a local database, and a protocol for agents. That makes it more capable, but there is also more to install and learn.

For a lot of everyday work, a folder and a good set of rules are enough. WorkDesk-MD is that lighter option. It works on its own and does not need AI Workroot.

| | WorkDesk-MD | AI Workroot |
|---|---|---|
| What it is | Markdown files and rules | Installed software with a command-line tool |
| Getting started | Give one document to your agent | Install it, then register a folder |
| Continuing work, handoffs, decisions | Yes, in files you can read | Yes, as structured records |
| Finding earlier work | The agent reads summaries | Indexed search with ranking |
| Choosing what the agent sees | The agent decides, guided by rules | Software assembles it within a size limit |
| Forgetting and redacting old information | By hand | Built-in lifecycle |
| Reliability | Depends on the agent following the rules | More is handled by software |

**Start with WorkDesk-MD.** Consider AI Workroot if you outgrow it: when the indexes get too large to read, or you need stricter control over what is kept, shown, or forgotten.

## What has been tested

The rules came from trying them, not just writing them down. Agents were run through realistic situations with made-up data, and the rules were changed when something broke. For example:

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
| Others | Should work if they read `AGENTS.md` from parent folders. If not, ask the agent to read the root `AGENTS.md` first |

## Good to know

- **Rules are not guarantees.** Agents sometimes skip a step. Saying "wrap up" and doing the weekly review keep things in order.
- **It has not been tested at large scale.** Very long indexes will probably need to be split by topic or year.
- **Your files are local, but your agent may not be.** Whatever the agent reads may be sent to its model provider, as with any other use of that agent.
- **Keep your workdesk private.** If you sync it, use a private repository. For company work, use a place your company allows.
- **Never store passwords, keys, or customers' personal data in it.** The rules tell the agent not to, but check for yourself.

## Upgrading

Download the new version and tell your agent:

> Follow workdesk-md/SETUP.md to upgrade my workdesk in ./my-work

It replaces the shared rules and templates, asks about anything you changed in them, and leaves your own content alone.

## Contributing

Tell us what broke. The most useful report says which agent you used, what you said, what you expected, and what happened. Please remove private information first.

Ideas for new rules are welcome too, but the workdesk should stay small. A rule should fix a problem someone actually had.

## License

[MIT](LICENSE)
