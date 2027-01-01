# WorkDesk-MD

### AI agents come and go. Your work should stay with you.

WorkDesk-MD is a very simple way to keep what you do with AI: your progress, your decisions, and what you learn. It is **one folder of plain text files** that any capable AI agent can read and continue.

There is nothing to install. Give one document to your agent, and it sets everything up. The rules are carried out by the model, not by software, so **use the most capable model you have**.

**[See the one-page introduction](https://ai-workroot.github.io/workdesk-md/)**

[The problem](#the-problem) · [See it work](#see-it-work) · [Get started](#get-started) · [Background](#background) · [Architecture](ARCHITECTURE.md) · [FAQ](#faq)

---

## The problem

AI agents have become very good at doing work. But when a session ends, most of what surrounded that work is lost. You explain it all again tomorrow, solve the same problem twice, and leave your history behind when you change tools.

WorkDesk-MD keeps it in your own files:

| What gets lost | Where it is kept |
|---|---|
| What we were trying to do | Each project states its goal |
| Where we stopped, and what comes next | A short handoff, updated as work moves on |
| What we decided, and **why** | Decisions, saved with their options and reasons |
| What we learned | Notes that any project can find |
| What was achieved, and when | A log of important decisions and results, by month |
| What is no longer true | Reversed decisions and outdated files are marked |

The aim is that any capable agent can continue your work without you explaining it again, and without reading everything that came before.

In daily use, there are three things to say, in your own words and your own language:

| Say | What happens |
|---|---|
| **"Create a project for ..."** | You get a new folder that already follows your rules |
| **"Wrap up"** | The agent saves where things stand, what was decided, and what was learned |
| **"Continue"** | Any agent, on any day, picks up from there |

## See it work

You are planning a team offsite with one agent:

> The lake house is fully booked in May, so that's out. The city loft is free and has the projector we need. Let's go with the loft. Catering is still open. **Wrap up.**

The agent updates a short handoff file:

```markdown
## Plan the team offsite (20 people, May 2027)
- Where things stand: venue chosen, city loft, 2200 USD (see decisions.md). No booking recorded yet. 1800 USD of the 4000 USD budget is left.
- Next: book the loft, then arrange catering.
- Didn't work: lake house (1500 USD), fully booked in May.
- For me to decide: exact date in May, catering.
```

The next day, you open **a different agent** in the same folder:

> **Continue where we left off.**

> **team-offsite** — Shared rules, ME.md, project rules, and handoff reviewed.
>
> - **Venue:** City loft selected, $2,200, not yet booked.
> - **Remaining budget:** $1,800 for catering and other expenses.
> - **Next step:** Confirm availability and book the loft.
>
> I've prepared a booking inquiry. Nothing has been sent.
>
> Which May 2027 date would you prefer, and do you have the loft's booking link or contact details?

Later, while working on **something else**, you ask:

> **Why did we pick the city loft for the offsite?**

> Because it was available in May 2027 and had the projector we needed. The cheaper lake house was fully booked.
>
> Source: `team-offsite/decisions.md`

The second agent never saw the first conversation. Everything it needed was in the files.

<sub>From real tests with made-up data. Pi did the first step and Codex did the other two. Shortened slightly.</sub>

## Get started

You need two things:

- **An AI agent that can read and write files on your computer**, such as Codex, Pi, or WorkBuddy.
- **A strong model behind it.** Weaker models are more likely to skip steps, and the records become unreliable without you noticing. The [test results](tests/RESULTS.md) name the models we used.

**1. Download this repository** into the folder where you want to keep your work. Choose **Code > Download ZIP** and unzip it, or run:

```bash
git clone https://github.com/ai-workroot/workdesk-md.git
```

**2. Start your agent in that same folder**, not inside the downloaded one, and say:

> Follow workdesk-md/SETUP.md to set up my personal workdesk in ./my-work

(The ZIP version is usually named `workdesk-md-main`, so change the path to match.)

**3. Tell it about yourself**, as much or as little as you like. The agent does the rest.

**4. Open an agent in `my-work`** and say *"Create a project for ..."* Then open an agent in the new project folder and start working. Small things don't need a project. Put them in `projects/daily`, which is there from the start.

> [!TIP]
> Download the file instead of sending your agent a link. Some agents summarize web pages, and the rules need to be copied word for word.

## How it works

Your workdesk is a folder with shared rules, a page about you, and one subfolder per project. Each project keeps its own goal, handoff, decisions, notes, and files. The complete setup is 14 small text files, and you can open, read, and change every one of them.

It works for anything that lasts longer than one chat: managing a team, studying, research, writing, consulting, or planning something at home.

The thinking behind the design, and what each file is for, is in [ARCHITECTURE.md](ARCHITECTURE.md). The complete rules are in [SETUP.md](SETUP.md).

## Background

WorkDesk-MD is a simplified redesign of [AI Workroot](https://github.com/ai-workroot/ai-workroot), which I built in the first half of 2026.

**The question behind both is the same.** You may work with many agents, models, and tools over the years. Where should your goals, progress, decisions, and knowledge live? My answer hasn't changed: with you. Agents are replaceable. The continuity of your work is not.

**AI Workroot answered with software**: a command-line tool, a local database, search, and a protocol for agents. Much of that exists to enforce good record-keeping instead of trusting the model with it. It works, but it is a lot to install and learn.

**Then the models got better.** They now follow longer instructions, judge what is worth keeping, and find the right file from a short summary. Much of what needed strict enforcement can be done by a strong model with clear rules. So I went back to the original problems, kept the principles, and removed the machinery.

| | WorkDesk-MD | AI Workroot |
|---|---|---|
| **What it is** | Text files and rules | Installed software |
| **Relies on** | A strong model following the rules | Software enforcing them |
| **Best for** | Everyday personal work | People with engineering skills who need stricter control or have larger collections |
| **Status** | Actively maintained | Not actively maintained. The code stays open for anyone who wants to use it or take it over |

**For everyday personal work, start with WorkDesk-MD.** With a strong model, I expect it to be enough for most people.

## FAQ

**Which agents does it work with?**
Pi, Codex, and WorkBuddy are tested. Versions, models, and pass rates are in the [test results](tests/RESULTS.md). Files for Claude Code are included but not tested. Others should work if they read `AGENTS.md` in the folder they start in.

**Claude Code asks about external imports. What should I choose?**
Allow them. They are your own shared rules and `ME.md`, which sit in the workdesk root, outside the project folder. If you decline, Claude Code stops loading them automatically and doesn't ask again. In that case, say: "Read AGENTS.md in this folder and follow it."

**Do agents always follow the rules?**
No. Rules are instructions, not guarantees. Saying "wrap up" catches most gaps. We test the rules with real agents and publish how often they pass, failures included. The tests cover 13 common situations, not everything.

**How do I know the agent has read my rules?**
Its first reply in a project begins with the project name and the files it has read. If that line is missing, say: "Read AGENTS.md in this folder and follow it."

**My agent already has memory. Why do I need this?**
Built-in memory is convenient, but it usually stays inside that one tool. These files are yours. You can read them, correct them, and use them with any agent.

**How do I upgrade?**
Download the new version next to your workdesk and say: "Follow workdesk-md/SETUP.md to upgrade my workdesk in ./my-work". Your own notes, decisions, and outputs are not changed.

**How do I use it on two computers, or keep a history?**
Use Git with a **private** repository. Pull before you start and push when you finish.

**Is my data private?**
The files stay in your folder unless you sync them. Your agent may still send what it reads to its model provider. Don't store passwords, keys, or customers' personal data. For company work, use a place your company allows.

**What is it not for?**
It doesn't replace a software project's repository, and it isn't a shared team wiki. It also hasn't been tested with very large collections.

## Contributing

The best way to help is to try it and **tell us what broke**: which agent and model you used, what you typed, what you expected, and what happened. Please remove private information first.

New rules are welcome when they fix a problem someone actually had. Staying simple is the point. If you change a rule, see [tests](tests/README.md) for how to check it.

If WorkDesk-MD saves you from explaining everything to an agent one more time, a star helps other people find it.

## License

[MIT](LICENSE)
