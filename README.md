# WorkDesk-MD

### Start a new AI session without explaining everything again

WorkDesk-MD is a folder on your computer. Your AI agent keeps progress, decisions, and the reasons there, and reads them before it starts.

- **Tasks continue.** Tomorrow, pick up where you left off, with a clear next step.
- **Decisions can be traced.** Weeks later, see what you chose, why, and whether it still stands.
- **Lessons carry over.** In your next project, use what you learned in this one.

It works the same way whether you stay with one agent or move between several.

There is no app to install. Give one file to your agent, and it sets everything up. You need an agent that can work with files on your computer, and **the most capable model you have**. Weaker models are more likely to skip steps, and you may not notice.

**[See it work](#see-it-work) · [Get started](#get-started)** · [How it works](#how-it-works) · [Tests and limits](#tests-and-limits) · [FAQ](#faq) · [Background](#background) · [One-page introduction](https://ai-workroot.github.io/workdesk-md/)

## Why it matters

When a session ends, the result is usually saved. The reasons, the rules you set, and what's still open often stay in a closed chat. Without a record, the same questions keep coming back:

| You say | Without it | With it |
|---|---|---|
| **Two weeks later**<br>"Why is it only one page?" | "I can see the page, but not the reason. Maybe to save time?"<br>**You get a guess.** | "Nobody read the long one, so you cut it on January 4."<br>`decisions.md` |
| **A month later**<br>"Put the full background section back." | "Done. It's four pages now."<br>**The old problem is back, and nobody noticed.** | "That goes against your one-page decision. Do you want to change it, or should I link to the background instead?"<br>`decisions.md` |
| **In another project**<br>"Write an update for the client." | "Here it is, four pages."<br>**You learn the same lesson twice.** | "Nobody read your last long update, so I kept this one to a page."<br>`team-update/decisions.md` |
| **In another AI tool**<br>"Continue with the draft." | "Which draft?"<br>**What the old tool knew stays in the old tool.** | "Draft 2, one page. I'll add the missing numbers."<br>`HANDOFF.md` |

WorkDesk-MD is for any work that takes more than one session: managing a team, studying, research, writing, consulting, or planning something at home.

## See it work

On Monday, you cut a draft to one page because nobody read the long one. Before you leave, you say:

> I'll get the numbers tomorrow. From now on, I read every draft before it goes out. **Wrap up.**

By then, your agent has written down what the next session needs:

| File | What it says |
|---|---|
| `HANDOFF.md` | Now: draft 2, one page. Next: add the missing numbers |
| `decisions.md` | One page, not the full version, because nobody read the long one |
| `AGENTS.md` | Always: I read it before it goes out |

On Tuesday, you start a new session in the same folder:

> **Continue with the draft.**

> Draft 2 is one page now, because nobody read the long one. The numbers are still missing, so I'll add those next. You'll read it before it goes out.

Without the folder, you would be the one explaining all of that.

<sub>The examples here and above are illustrations. Some agents have their own memory, so what yours recalls may differ. For how real agents did, see the [test results](tests/RESULTS.md).</sub>

## Get started

Use an agent that can open a folder on your computer and change the files in it, such as Codex, Pi, or WorkBuddy. A chat where you can only upload files isn't enough.

### 1. Set up your workdesk

Open [SETUP.md](SETUP.md) on GitHub, choose **Download raw file**, and save it in a new, empty folder. Start your agent in that folder and say:

```text
Follow ./SETUP.md to set up my personal workdesk in ./my-work
```

Tell it about yourself, as much or as little as you like. The agent does the rest. If your computer has Git, it also starts a version history, which stays on your computer. Say "skip Git" if you don't want it.

### 2. Check that it remembers

Start your agent in `my-work/projects/daily`, the place for small tasks. Tell it something you decided, why, and what's still open. Then say:

```text
Wrap up
```

Start a **new session in the same folder** and ask:

```text
Continue. What did we decide, why, and what's still open?
```

If it tells you all three, it works. Its first reply should also list the files it has read. If it doesn't, say: "Read AGENTS.md in this folder and follow it."

### 3. Start your own project

Start your agent in `my-work` and say **"Create a project for ..."** Then start a new session inside the project folder and work there.

Say **"Wrap up"** before you leave and **"Continue"** when you come back. Your own words, in your own language, work too.

## How it works

Setup creates **14 small text files**: shared rules, a page about you, and starting files for your projects. You can open, read, and change every one of them.

When you start in a project, the agent reads your rules and where things stand. It saves as it works, and "wrap up" asks it to go over the records. One-off questions are left out, so the record stays useful. To reuse something everywhere, say **"Use this in all my projects."**

| What you want to know | Where it is kept |
|---|---|
| Where did we stop, and what comes next? | `HANDOFF.md` |
| What did we decide, and why? | `decisions.md`. Reversed decisions are marked, not erased |
| What did we learn? | `notes/` |
| What did we use, and what did we make? | `materials/` and `outputs/` |
| Where have I done this before? | `INDEX.md`, with a summary of each saved file |
| What did I get done last month? | `log/` |

[The thinking behind the design](ARCHITECTURE.md) · [The complete rules](SETUP.md)

## Tests and limits

**The rules are instructions, not guarantees.** Agents sometimes miss a step. We tested Pi, Codex, and WorkBuddy on macOS in up to [14 common situations](tests/README.md) and [publish the results, failures included](tests/RESULTS.md). In one, the handoff said a report hadn't been started. The agent found the finished report and corrected the handoff.

**It also holds up in a large project.** With 2,000 index entries and 800 decisions in one project, two free models passed all 39 tasks we gave them, without loading the long files whole. Use the most capable model you have.

Windows, Claude Code, long sessions, and workdesks with many projects are not tested. WorkDesk-MD doesn't replace a software project's repository, and it isn't a shared team wiki.

## FAQ

**My agent already has memory. What does this add?**
Keep using it. WorkDesk-MD adds a clear record for each project: what is still open, what was decided and why, and the files behind it. You can check it, correct it, and take it to another tool.

**Is my data private?**
The files stay on your computer unless you sync them. Your agent can read across projects and may send what it reads to its model provider. Keep out passwords, keys, and customers' personal data. For company work, use storage and models your company allows.

**Claude Code asks about external imports. What should I choose?**
Check the list. If it shows only `AGENTS.md` and `ME.md` from your own workdesk, allow them. If you decline, Claude Code won't ask again, but you can still tell it to read `AGENTS.md`.

**How do I use it on two computers?**
Use Git with a **private** repository. Pull before you start and push when you finish. [Some files aren't synced.](SETUP.md#3-sync-and-moving-to-another-computer)

**How do I upgrade?**
Save the latest [SETUP.md](SETUP.md) next to `my-work`, start your agent there, and say: "Follow ./SETUP.md to upgrade my workdesk in ./my-work". Your own notes, decisions, and outputs are not changed.

## Background

WorkDesk-MD is a simplified redesign of [AI Workroot](https://github.com/ai-workroot/ai-workroot), which I built in the first half of 2026.

**The question behind both is the same.** When you do more and more of your work with AI, where should your goals, progress, decisions, and knowledge live? My answer hasn't changed: with you, in a form that lasts.

**AI Workroot answered with software**: a command-line tool, a database, and a protocol to enforce good record-keeping. It works, but it is a lot to install and learn.

**Then the models got better.** They now follow longer instructions, judge what is worth keeping, and find the right file from a short summary. So I kept the principles and removed the machinery. What's left is a folder you can open, understand, and change.

AI Workroot is no longer actively maintained, but anyone is welcome to use the code or take it over.

## Contributing

Try it on a real task, then come back a few days later. **What did you still have to explain?** Tell us which agent and model you used and what went wrong. Please remove private information first.

If WorkDesk-MD saves you from explaining things again, a star helps other people find it.

## License

[MIT](LICENSE)
