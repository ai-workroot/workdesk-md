# WorkDesk-MD

### Your work with AI should add up.

You do more and more of your work with AI. But unfinished tasks, past decisions, and answers you worked hard for end up scattered, and new work rarely builds on them.

WorkDesk-MD gives your AI agent a clear way to keep it all together, in one folder on your computer. Your agent updates it as you work.

- **Tasks continue.** Tomorrow, pick up where you left off, with a clear next step.
- **Decisions can be traced.** Weeks later, see what you chose, why, and whether it still stands.
- **Knowledge builds up.** In your next project, reuse a fix, a checklist, or a draft, without remembering where you saved it.

It works the same way whether you stay with one agent or move between several.

There is no app to install. Give one file to your agent, and it sets everything up. You need an agent that can work with files on your computer, and **the most capable model you have**. Weaker models are more likely to skip steps, and you may not notice.

**[See it work](#see-it-work) · [Get started](#get-started)** · [How it works](#how-it-works) · [Tests and limits](#tests-and-limits) · [FAQ](#faq) · [Background](#background) · [One-page introduction](https://ai-workroot.github.io/workdesk-md/)

## Why it matters

A plan changes. A decision depends on an earlier one. Something you learned in March is useful again in June.

Your AI may remember parts of it, and the old chats may still be there. But which decision still stands? What was actually done, and what was only discussed? Where is the version you can reuse?

Without a clear record, you explain the background again, reopen settled questions, and solve the same problem twice.

WorkDesk-MD is for any work that takes more than one session: managing a team, studying, research, writing, consulting, or planning something at home.

## See it work

### Tasks continue

You're planning a team offsite for 20 people in May 2027, with a budget of $4,000. You tell your agent:

> The lake house (\$1,500) is fully booked in May, so that's out. The city loft (\$2,200) is available and has the projector we need. Let's go with the loft. Catering is still open. **Wrap up.**

The agent saves the decision and updates the *handoff*, a short note on where things stand:

- **Chosen:** city loft, $2,200. No booking on record.
- **Budget left:** $1,800 for catering and everything else.
- **Next:** pick a date, book the loft, then arrange catering.

The next day, you start a new session in the same folder:

> **Continue where we left off.**

> The $2,200 city loft was chosen, but there's no booking on record. I've prepared a booking inquiry. Nothing has been sent.
>
> Which May 2027 date would you prefer, and do you have the loft's booking link or contact details?

### Decisions can be traced

Later, while working on something else, you ask:

> **Why did we pick the city loft for the offsite?**

> Because it was available in May 2027 and had the projector we needed. The cheaper lake house was fully booked.
>
> Source: `team-offsite/decisions.md`

### Knowledge builds up

In a project about your garden, an old problem comes back:

> **Have I dealt with the router dropping connections before? What fixed it?**

> Yes, you have, in the `home-network` project:
>
> - **Cause:** the 5 GHz channel width was set to 160 MHz.
> - **Fix:** setting it to 80 MHz. Your note says it was then stable for two weeks.
>
> If it's dropping again, first check that the 5 GHz width is still 80 MHz, as a firmware update or reset may have changed it.
>
> Source: `home-network/notes/2026-11-14-router-drops.md`

None of these sessions saw the earlier conversations. Everything they needed was in the folder.

<sub>Real replies from separate tests with made-up data, shortened and lightly edited. Codex took over the offsite from Pi. Pi found the router fix.</sub>

## Get started

Use an agent that can open a folder on your computer and change the files in it, such as Codex, Pi, or WorkBuddy. A chat where you can only upload files isn't enough.

### 1. Set up your workdesk

Open [SETUP.md](SETUP.md) on GitHub, choose **Download raw file**, and save it in a new, empty folder. Start your agent in that folder and say:

```text
Follow ./SETUP.md to set up my personal workdesk in ./my-work
```

Tell it about yourself, as much or as little as you like. The agent does the rest. If your computer has Git, it also starts a version history, which stays on your computer. Say "skip Git" if you don't want it.

### 2. Try it with something small

Start your agent in `my-work/projects/daily`, the place for small tasks, and say:

```text
I chose the library for our workshop because it's near the station.
We still need a date. Wrap up.
```

Then start a **new session in the same folder** and ask:

```text
Continue. What did we decide, why, and what's still open?
```

It should know about the library, the reason, and the missing date. Its first reply should also list the files it has read. If it doesn't, say: "Read AGENTS.md in this folder and follow it."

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

If WorkDesk-MD helps your work add up, a star helps other people find it.

## License

[MIT](LICENSE)
