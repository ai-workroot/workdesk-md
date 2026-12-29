# WorkDesk-MD

### AI agents come and go. Your work should stay with you.

WorkDesk-MD is a very simple way to keep what you do with AI: your progress, your decisions, and what you learn. It is **one folder of plain text files** that any AI agent can read and continue.

There is nothing to install. Give one document to your agent, and it sets everything up.

**[The problem](#the-problem)** · [The simple answer](#the-simple-answer) · [See it work](#see-it-work) · [Get started](#get-started) · [FAQ](#faq)

---

## The problem

AI agents have become very good at doing work. They write, research, plan, analyze, and code.

But most of that work disappears when the session ends.

The document may still be there. What gets lost is everything around it:

- What were we trying to do?
- Where did we stop, and what comes next?
- What did we decide, and **why**?
- What did we already try that didn't work?
- What did we learn that would help next time?

So you explain it all again tomorrow. You solve the same problem twice. You find an old plan and can't remember the reasons behind it. And if you change to another AI tool, you leave your history behind.

**The more you use AI, the more this costs you.** A year of working with agents should leave you with a year of knowledge, not hundreds of forgotten chats.

That knowledge shouldn't belong to one agent, one model, or one company. It should belong to you.

## The simple answer

**Keep the memory in your own files, not in the agent.**

That is the whole idea. WorkDesk-MD is a folder, a few text files, and a set of rules that tell any agent how to keep good records for you.

In daily use, there are three things to say:

| Say | What happens |
|---|---|
| **"Create a project for ..."** | You get a new folder that already follows your rules |
| **"Wrap up"** | The agent saves where things stand, what was decided, and what was learned |
| **"Continue"** | Any agent, on any day, picks up from there |

You can say them in your own words and your own language.

**What you don't need:** an app, an account, a database, a plugin, a command-line tool, or any code. The complete setup is 13 small text files. You can open, read, and change every one of them.

## See it work

You are planning a team offsite with one agent:

> The lake house is fully booked in May, so that's out. The city loft is free and has the projector we need. Let's go with the loft. Catering is still open. **Wrap up.**

The agent updates a short handoff file:

```markdown
## Venue
- Where things stand: City loft chosen (2200 USD, has a projector). See decisions.md. No booking has been recorded yet.
- Next: Book the loft.
- Didn't work: Lake house (1500 USD) is fully booked in May 2027.

## Catering
- Where things stand: Open, nothing chosen.
- Next: Put together two options with costs for 20 people.
```

The next day, you open **a different agent** in the same folder:

> **Continue**

> The city loft was chosen for $2,200, leaving $1,800 of the $4,000 budget. Two tasks remain open:
> 1. **Venue**: Choose a date in May 2027 and book the loft.
> 2. **Catering**: Prepare two options with costs for 20 people, within the remaining $90 per person.
>
> Which should we tackle first?

Later, while working on **something else**, you ask:

> **Why did we pick the city loft for the offsite?**

> Because it was available in May 2027 and had the projector we needed. The cheaper lake house was fully booked.
>
> Source: `team-offsite/decisions.md`

The second agent never saw the first conversation. Everything it needed was in the files.

<sub>From a real test with made-up data. Pi did the first step and Codex did the other two. Shortened slightly.</sub>

## Get started

You need an AI agent that can read and write files on your computer, such as Codex, Claude Code, or Pi. ([What has been tested](#faq))

**1. Download this repository** into the folder where you want to keep your work. Choose **Code > Download ZIP** and unzip it, or run:

```bash
git clone https://github.com/ai-workroot/workdesk-md.git
```

**2. Start your agent in that same folder**, not inside the downloaded one, and say:

> Follow workdesk-md/SETUP.md to set up my personal workdesk in ./my-work

(The ZIP version is usually named `workdesk-md-main`, so change the path to match.)

**3. Answer a few questions** about you and how you like to work. The agent does the rest.

**4. Open an agent in `my-work`** and say *"Create a project for ..."* Then open an agent in the new project folder and start working.

> [!TIP]
> Download the file instead of sending your agent a link. Some agents summarize web pages, and the rules need to be copied word for word.

## Useful for any kind of work

If you use AI for something that lasts longer than one chat, a workdesk can help:

| If you are | Your workdesk can keep |
|---|---|
| **A manager** | Plans, decisions, and the reasons behind them |
| **A student** | What you have learned, where you got stuck, and what to practice next |
| **A researcher** | Sources, findings, and ideas you have already ruled out |
| **A writer** | Drafts, style rules, and feedback |
| **A consultant** | Separate context and rules for each client |
| **A developer** | Technical choices and investigations that don't belong in the code |
| **Planning something at home** | Options, prices, and what everyone agreed on |

Small things don't need a project. Put them in `daily`, which is there from the start, and say *"Weekly review"* now and then to tidy up.

## How it works

```text
my-work/
├── AGENTS.md          Rules shared by every project
├── ME.md              Who you are and how you like to work
├── INDEX.md           One summary per project
└── projects/
    ├── daily/         Small, one-off tasks
    └── team-offsite/
        ├── AGENTS.md      Rules for this project only
        ├── HANDOFF.md     Where things stand and what comes next
        ├── INDEX.md       One summary per saved item
        ├── decisions.md   What was decided and why
        ├── notes/         What you learned
        ├── materials/     Source material
        ├── outputs/       Finished work
        └── workspace/     Work in progress
```

This is a simplified view. A new project starts with four files, and the rest appear when needed.

- **Any agent can continue.** Use a different one for each project, or switch halfway through. The state is in the files.
- **Every project can be different.** Shared rules are written once. Each project adds its own, such as *"Let me try first, and give hints only when I'm stuck."*
- **Your knowledge can be found again.** Each saved item has a short summary. The agent reads the summaries, picks the right file, and opens it. No vector database needed.
- **You stay in charge.** The agent asks before deleting files or pushing to a remote repository. You decide what is worth keeping.

The complete rules are in [SETUP.md](SETUP.md).

## Why it is this simple

I first tried to solve this problem with [AI Workroot](https://github.com/ai-workroot/ai-workroot). It is a fuller system with a command-line tool, a local database, search, and a protocol for agents. I still believe in the idea behind it: people should own the continuity of their work with AI.

But it was a lot to install and learn. When I looked at what I needed on an ordinary day, it came down to a few things: continue yesterday's work, find what I learned, remember why I decided something, and change agents freely.

A folder and a clear set of rules can do that. So I made WorkDesk-MD.

| | WorkDesk-MD | AI Workroot |
|---|---|---|
| **What it is** | Text files and rules | Installed software |
| **To begin** | Give one document to your agent | Install it and register a folder |
| **Continue work, keep decisions, find knowledge** | Yes | Yes |
| **Best for** | Everyday work, for almost anyone | Larger collections, or stricter control over what is shown, kept, and forgotten |
| **The trade-off** | Depends on the agent following the rules | More to install and learn |

**Start with WorkDesk-MD.** It works on its own, and for many people it will be enough.

## FAQ

**Which agents does it work with?**

| Agent | Status |
|---|---|
| Pi | Setup and everyday use tested with 1.12.0, in English and Chinese |
| Codex | Setup and continuing earlier work tested with 0.172.0, in non-interactive mode. It may ask for permission to commit from a project folder |
| Claude Code | Files for it are included, but it has not been tested yet |
| Others | Should work if they read `AGENTS.md` from parent folders. If not, ask the agent to read the root `AGENTS.md` first |

**Do I need to be technical?**
You need to be able to open a folder and start an agent in it. You don't need to write code or know Markdown. Git is optional.

**My agent already has memory. Why do I need this?**
Built-in memory is convenient, but it usually stays inside that one tool. These files are yours. You can read them, correct them, and use them with any agent.

**Do agents always follow the rules?**
No. Rules are instructions, not guarantees, and an agent will sometimes skip a step. Saying "wrap up" and doing a weekly review catch most gaps.

**What if I forget to wrap up?**
The handoff may be out of date. The next agent is told to compare it with the files, tell you what differs, and correct it.

**Can I bring in work I already have?**
Yes. Create a project, copy in the files you still need, and ask the agent to sort and index them.

**How do I use it on two computers, or keep a history?**
Use Git with a **private** repository. Pull before you start and push when you finish.

**Is my data private?**
The files stay in your folder unless you sync them. Your agent may still send what it reads to its model provider, as it does with any other file. Don't store passwords, keys, or customers' personal data. For company work, use a place your company allows.

**What is it not for?**
It doesn't replace a software project's repository and workflow, and it isn't a shared team wiki. It also hasn't been tested with very large collections.

**How do I upgrade?**
Download the new version and say: *"Follow workdesk-md/SETUP.md to upgrade my workdesk in ./my-work."* Your own content is left alone.

## Contributing

The best way to help is to try it and **tell us what broke**: which agent you used, what you typed, what you expected, and what happened. Please remove private information first.

New rules are welcome when they fix a problem someone actually had. Staying simple is the point.

If WorkDesk-MD saves you from explaining everything to an agent one more time, a star helps other people find it.

## License

[MIT](LICENSE)
