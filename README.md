# WorkDesk-MD

### Your AI agent forgets. Your files don't.

WorkDesk-MD is a personal workspace for everything you do with AI agents. Your progress, decisions, and knowledge live in one folder of plain Markdown, so **any agent can pick up where the last one stopped**.

No app. No database. No plugin. Give one document to your agent and it sets everything up.

**[Get started](#get-started)** · [See it work](#see-it-work) · [What it solves](#what-it-solves) · [How it works](#how-it-works) · [FAQ](#faq)

---

## See it work

You are planning a team offsite with one agent. You tell it:

> The lake house is fully booked in May, so that's out. The city loft is free and has the projector we need. Let's go with the loft. Catering is still open. **Wrap up.**

The agent updates a short file called `HANDOFF.md`:

```markdown
## Venue
- Where things stand: City loft chosen (2200 USD, has a projector). See decisions.md. No booking has been recorded yet.
- Next: Book the loft.
- Didn't work: Lake house (1500 USD) is fully booked in May 2027.

## Catering
- Where things stand: Open, nothing chosen.
- Next: Put together two options with costs for 20 people.
- Watch out: 1800 USD is left after the venue (90 USD per person), and it must cover catering and everything else.
```

The next day you open **a different agent** in the same folder and type one word:

> **Continue**

> The city loft was chosen for $2,200, leaving $1,800 of the $4,000 budget. Two tasks remain open:
> 1. **Venue**: Choose a date in May 2027 and book the loft.
> 2. **Catering**: Prepare two options with costs for 20 people, within the remaining $90 per person.
>
> Which should we tackle first?

Later, while working on **something else entirely**, you ask:

> **Why did we pick the city loft for the offsite?**

> Because it was available in May 2027 and had the projector we needed. The cheaper lake house was fully booked.
>
> Source: `team-offsite/decisions.md`

The second agent never saw the first conversation. Everything it needed was in the files.

<sub>From a real test with made-up data. Pi did the first step and Codex did the other two. Shortened slightly.</sub>

## What it solves

If you work with AI agents every day, you will know most of these:

| The problem | What WorkDesk-MD does |
|---|---|
| **"Where were we?"** Every new session starts from zero. | Each project has a handoff: where things stand, what comes next, and what didn't work. |
| **"I've told you this before."** You repeat the same instructions in every folder. | Shared rules and your preferences are written once and apply to every project. |
| **"I know I solved this already."** Useful answers are buried in old chats. | Conclusions are saved with short summaries, so any project can find them. |
| **"Why did we decide that?"** The plan survived, but the reasoning didn't. | Decisions are saved with the options and reasons. Reversed ones stay on record. |
| **"I'd have to start over."** Your history is stuck inside one tool. | It's all plain files. Use a different agent for each project, or switch halfway through. |
| **"This project is different."** One set of instructions doesn't suit everything. | Each project can have its own rules on top of the shared ones. |
| **"Where did I put that?"** Small tasks leave files everywhere. | One-off work goes in `daily`, and a weekly review helps you tidy it up. |

The result is that your work adds up. The knowledge you build this month is there next month, whichever agent you use by then.

## Get started

You need an AI agent that can read and write files on your computer. Git is optional, but recommended for history and sync.

**1. Download this repository** into the folder where your workdesk should live. Choose **Code > Download ZIP** and unzip it, or run:

```bash
git clone https://github.com/ai-workroot/workdesk-md.git
```

**2. Start your agent in that same folder**, not inside the downloaded one, and say:

> Follow workdesk-md/SETUP.md to set up my personal workdesk in ./my-work

(The ZIP version is usually named `workdesk-md-main`, so change the path to match.)

**3. Answer a few questions** about your role and how you like to work. The agent creates 13 small files and checks them.

**4. Start your first project.** Open an agent in `my-work` and say:

> Create a project for planning our team offsite

Then open an agent in the new project folder and get to work. When you stop, say **"Wrap up"**. When you come back, say **"Continue"**.

That's all you need to remember. You can use your own words, in your own language.

> [!TIP]
> Download the file instead of sending your agent a link. Some agents summarize web pages, and the rules need to be copied word for word.

## How it works

**Keep the memory in files, not in the agent.** Everything follows from that.

```text
my-work/
├── AGENTS.md          Shared rules for every project
├── ME.md              Who you are and how you like to work
├── INDEX.md           One summary per project
└── projects/
    ├── daily/         One-off tasks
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

**Rules come in layers.** Agents that support `AGENTS.md` load the shared rules and the project's own rules together. A project only says what is special about it:

| Project | Its own rules might say |
|---|---|
| Learning Python | Let me try first. Give hints only when I'm stuck. |
| Choosing a vendor | Always compare at least three options, with costs. |
| Writing a newsletter | Friendly tone, under 600 words. |

**Finding things works by meaning.** The agent reads the one-line summaries, picks the right file, and opens it. Ask about "a spreadsheet full of question marks" and it can find your note on CSV encoding. No embeddings or vector database needed.

**You stay in charge.** The agent keeps the records. It asks before deleting files or pushing to a remote repository, and you decide what becomes a project.

The complete rules are in [SETUP.md](SETUP.md). They are short enough to read in one sitting, and you can change any of them.

## How it compares

| | Good for | What you may still miss |
|---|---|---|
| **An agent's built-in memory** | Remembering preferences with no effort | It usually stays inside that one tool |
| **An `AGENTS.md` in each folder** | Giving instructions | Progress, past decisions, and anything learned in other folders |
| **A notes app** | Collecting and reading notes | Picking up unfinished work with an agent |
| **RAG or a vector database** | Searching very large collections | Something simple to set up and look after |
| **WorkDesk-MD** | Continuing work and building knowledge across projects and agents | Strict enforcement and very large collections |

You can combine them. For example, the workdesk is an ordinary folder of Markdown, so you can also open it in a notes app such as Obsidian.

### What about AI Workroot?

I also made [AI Workroot](https://github.com/ai-workroot/ai-workroot), a fuller system built on the same belief: your work should belong to you, not to any one agent. It adds a command-line tool, a local database, ranked search, and built-in controls for what is remembered or forgotten.

It can do more, but there is more to install and learn. I made WorkDesk-MD because a folder and a good set of rules are enough for a lot of everyday work. **Start here.** Look at AI Workroot if you outgrow it.

## Who it's for

Anyone who works with AI agents regularly and wants the results to last: managers, product people, researchers, writers, consultants, students, developers.

It is not meant for managing a codebase, which should keep its own repository and workflow. It is also not a shared team wiki. Each person has their own workdesk.

## FAQ

**Which agents does it work with?**

| Agent | Status |
|---|---|
| Pi | Setup and everyday use tested with 1.12.0, in English and Chinese |
| Codex | Setup and continuing earlier work tested with 0.172.0, in non-interactive mode. It may ask for permission to commit from a project folder |
| Claude Code | Files for it are included, but it has not been tested yet |
| Others | Should work if they read `AGENTS.md` from parent folders. If not, ask the agent to read the root `AGENTS.md` first |

**Do agents always follow the rules?**
No. Rules are instructions, not guarantees, and an agent will sometimes skip a step. That is why handoffs are updated during the work, and why "wrap up" and the weekly review check for gaps.

**What if I forget to wrap up?**
The handoff may be slightly out of date. The next agent is told to compare it with the files, tell you what differs, and correct it.

**Can I bring in work I already have?**
Yes. Create a project, copy in the files you still need, and ask the agent to sort and index them. You don't have to move everything.

**How do I use it on two computers?**
Put your workdesk in a **private** Git repository. Pull before you start and push when you finish.

**Is my data private?**
The files stay in your folder unless you sync them. Your agent may still send what it reads to its model provider, as it does with any other file. Don't store passwords, keys, or customers' personal data. For company work, use a place your company allows.

**Will it slow down as it grows?**
It has not been tested at large scale. Indexes with hundreds of entries will probably need to be split by topic or year.

**How do I upgrade?**
Download the new version and say: *"Follow workdesk-md/SETUP.md to upgrade my workdesk in ./my-work."* It replaces the shared rules and templates, asks about anything you changed in them, and leaves your own content alone.

## Tested, not just written

Agents were run through realistic situations, and the rules were changed when something broke:

| What went wrong | What changed |
|---|---|
| After moving to another computer, a script needed for the next step was missing | Work in progress is now synced |
| A reversed decision replaced the original | Both are kept, with the reason |
| A draft appeared in the chat but was never saved | Anything the agent produces is saved as a file |

## Contributing

**Tell us what broke.** Say which agent you used, what you typed, what you expected, and what happened. Please remove private information first. Results from agents that haven't been tested yet are especially useful.

New rules are welcome when they fix a problem someone actually had. The workdesk should stay small.

If WorkDesk-MD saves you from explaining yourself to an agent one more time, a star helps other people find it.

## License

[MIT](LICENSE)
