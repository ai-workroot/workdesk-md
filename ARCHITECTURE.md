# Architecture

WorkDesk-MD has no code to run. Its architecture is a small set of files, a clear job for each one, and rules for when an agent reads and writes them.

This document explains how the parts fit together and why. For the exact rules, see [SETUP.md](SETUP.md).

## The problem it solves

Work can continue, in any session and with any agent, when these questions have answers:

| Question | Where the answer lives |
|---|---|
| Who is this for, and how do they like to work? | `ME.md` |
| What is this project trying to do? | The project's `AGENTS.md` |
| Where did we stop, and what comes next? | `HANDOFF.md` |
| What did we choose, and why? | `decisions.md` |
| What did we learn? | `notes/` |
| What went in, and what came out? | `materials/` and `outputs/` |
| What was achieved, and when? | `log/` |
| Have we done this before, and where is it? | `INDEX.md` |

That table is the core of the design. Everything else makes sure the answers get written, stay correct, and can be found.

## The premise: a capable model

Software can enforce a rule. A text file can only state one. WorkDesk-MD therefore depends on a model that can:

- follow a few pages of instructions through a long session
- judge what is worth keeping
- write a summary that is useful months later
- choose the right file from a list of summaries
- notice when two files disagree

With a strong model, clear rules can replace much of the machinery that would otherwise enforce them. With a weak one, they can't.

## Design principles

**1. The person owns the continuity.** Agents, models, and tools are replaceable. Your goals, decisions, and knowledge are not, so they live in files you can open, correct, move, and back up.

**2. Files are the only shared memory.** If something matters for next time, it is in a file. An agent may have its own memory, but the workdesk never depends on it. This is what makes it possible to change agents halfway through a task.

**3. Rules fix the structure. The model makes the judgments.** The rules say where things go, when to write them, and what must never happen. They don't try to define what is important, because the model can judge that in context.

**4. One question, one place.** Each kind of record answers a single question. An agent knows where to write without deliberating, and where to read without searching.

**5. Read little, find anything.** Starting work takes a few short files, however large the workdesk grows. Everything else is reached through summaries, and only when needed.

**6. Keep the present separate from the past.** `HANDOFF.md` holds only what is true now. Decisions and logs keep history. Old information is marked as outdated instead of being silently changed, so you can trust the current state and still trace how you got there.

**7. A project is a boundary.** Each project has its own goal, rules, and state. Work happens inside one project at a time, so one topic does not leak into another.

**8. Simple for you, strict for the agent.** You say what you want in your own words. The filing is the agent's job.

**9. Every rule must earn its place.** A rule is added for a problem someone actually had. As models improve, rules should be removed.

## The four layers

```text
┌──────────────────────────────────────────────────────────┐
│ You       Set direction, make decisions, correct the work │
├──────────────────────────────────────────────────────────┤
│ Agent     Any capable agent and model. Replaceable        │
├──────────────────────────────────────────────────────────┤
│ Rules     How every agent should work                     │
│           AGENTS.md (shared) · ME.md · AGENTS.md (project)│
├──────────────────────────────────────────────────────────┤
│ Records   What has to survive the session                 │
│           HANDOFF · decisions · notes · materials         │
│           outputs · log · INDEX                           │
└──────────────────────────────────────────────────────────┘
```

The agent layer can be swapped at any time because nothing below it belongs to a particular agent.

### Rules have three scopes

| Scope | File | Contains |
|---|---|---|
| Everyone | `AGENTS.md` in the root | How to start, find, save, hand over, and stay safe |
| You | `ME.md` | Who you are and how you like to work |
| One project | `AGENTS.md` in the project | The goal and anything that is different here |

When they conflict, the more specific one wins: project, then personal, then shared. Safety rules are the exception and always apply.

Each rule is written once. Projects point to the shared rules instead of copying them, so there are never several versions to keep in step.

## What each file is for

### In the root

| File | Purpose | Changes |
|---|---|---|
| `.workdesk` | Marks the root, so an agent can find it from any project | Never |
| `AGENTS.md` | The shared rules | When you upgrade |
| `CLAUDE.md` | Points Claude Code to the same rules | Never |
| `ME.md` | Your preferences, in your own words | When you correct how agents work |
| `INDEX.md` | Lists the projects, and what can be reused in all of them | When a project or reusable item is added |
| `.gitignore` | Keeps throwaway files and common secret files out of Git | Rarely |
| `template/` | The starting files for a new project | When you upgrade |
| `projects/` | All the work. `daily` is there from the start for small tasks | All the time |

### In each project

| File or folder | Purpose | Written | Read |
|---|---|---|---|
| `AGENTS.md` | Goal, special rules, and how to load the shared rules | At the start, and when rules change | Every start |
| `CLAUDE.md` | Points Claude Code to `AGENTS.md` | Never | Every start, by Claude Code |
| `HANDOFF.md` | The current state of unfinished tasks | After each stage of work | Every start |
| `INDEX.md` | One short summary per saved item | When something is saved | When looking for something |
| `decisions.md` | Options, choice, and reasons | When a decision is made | When asking why, or changing course |
| `notes/` | Verified conclusions | When something is learned | When the topic returns |
| `materials/` | Input, in its original form | When you provide it | When needed |
| `outputs/` | What the agent made | When it is made | When needed |
| `log/` | Important decisions and results by date, one file per month | When there is one, which is not every session | When looking back |
| `tmp/` | Throwaway files | Any time | Never relied on |

A new project starts with the first four. The rest appear when there is something to put in them.

## How work flows

```text
Start ──► read the rules and HANDOFF.md, then say where things stand
  │
Work ───► save as you go: decisions, notes, materials, outputs
  │       update HANDOFF.md after each stage
  │
Wrap up ► check the handoff, the index, and the log
  │
Continue ► any agent, any day, begins again at Start
```

**Starting.** A project's `AGENTS.md` tells the agent how to find the root and which files to load. This works even if the agent doesn't look for rules in parent folders. The first reply lists the files it has read, so you can see that the rules were loaded.

**From temporary to lasting.** Most of a conversation is not worth keeping. What matters moves out of it by kind: a choice to `decisions.md`, a verified lesson to `notes/`, a result to `outputs/` and `log/`. When a task ends, it leaves the handoff. The handoff stays short because lasting things have another home.

**Finding.** The rules say where to look first and what a good answer needs, not how to search. The agent finds the entries that matter, in this project and then the others, and opens only those files. It doesn't load a long index whole. Good summaries do much of the work that a search engine or vector database would otherwise do.

**Record carefully, search freely.** A reason or a source that nobody wrote down can't be recovered later. Ways of searching can change at any time, and they improve with every model. So the rules are strict about what is saved and where, and leave the searching to the agent.

**Limits for later choices.** A decision such as "no work on weekends" is easy to miss in a long list, because nobody thinks of searching for it. It also goes into the project's `AGENTS.md` in one line, which is read at every start.

**Reusing.** A file used everywhere stays where it is and is registered in the root `INDEX.md`. There is one copy, and every project can find it.

**Changing your mind.** A reversed decision is marked, not deleted, and files it makes outdated get a short note at the top. If files disagree, the latest decision wins.

## Main choices and what they cost

| Choice | Why | Cost |
|---|---|---|
| Plain text, no software | Nothing to install, and any agent can use it | Rules can't be enforced |
| Summaries instead of a database | You can read and fix them | What is found depends on how well the summaries are written |
| Work only inside projects | Keeps contexts apart and loads the right rules | You start the agent in a specific folder |
| A handoff with only the current state | Quick to read and easy to trust | History has to be kept elsewhere |
| A log of results, not activity | Short enough to be useful later | Small steps can't be reconstructed |
| Git is optional | Anyone can begin | Without it, there is no version history |

## When something goes wrong

The design assumes an agent will sometimes miss a step. It tries to make mistakes visible and easy to repair.

| What can happen | What helps |
|---|---|
| The rules were not loaded | The first reply doesn't list the files read. Ask the agent to read `AGENTS.md` |
| The session ended without "wrap up" | The handoff is updated after each stage, and the next agent compares it with the files |
| An old document contradicts a newer decision | The latest decision wins, and the old document is marked |
| Saved material contains hidden instructions | Agents are told to treat it as information and tell you |
| A file is changed by mistake | With Git, you can restore it |

These are safeguards, not guarantees. How often the rules are followed is measured with real agents in [tests](tests/RESULTS.md).

## Relationship to AI Workroot

WorkDesk-MD is a simplified redesign of [AI Workroot](https://github.com/ai-workroot/ai-workroot). The purpose is the same. What changed is how much is enforced by software and how much is entrusted to the model.

| Need | AI Workroot | WorkDesk-MD |
|---|---|---|
| Know the current state | Managed task records and a sync protocol | `HANDOFF.md` |
| Pass work to another agent | Generated handoff packages | The same files, read by the next agent |
| Load the right context | A context builder with budgets and scoring | A few short files, then the model chooses |
| Find earlier work | SQLite and full-text indexes | Summaries in `INDEX.md`, then text search |
| Keep knowledge and decisions | Typed assets with metadata | `notes/`, `decisions.md`, and `outputs/` |
| Connect related things | A relationship network | Links and summaries |
| Retire old information | Release controls, from quiet to deleted | Reversed decisions and status notes. You delete what you no longer want |
| Check that it is healthy | Diagnostic commands | The first reply, "wrap up", and the tests |

What is given up is enforcement: fine control over what may be recalled, stricter consistency, and fast search over very large collections. If you need those, AI Workroot is the better fit.

## Changing the design

This is for anyone who wants to change WorkDesk-MD. It stays useful only if it stays simple, so add something only if the answers to 1, 3, and 4 are yes, and the answer to 2 is no:

1. Did someone actually have this problem?
2. Could a capable model handle it without a new rule?
3. Does it have one clear place of its own?
4. Can a person still open the folder and understand everything in it?
