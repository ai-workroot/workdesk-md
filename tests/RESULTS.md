# Test results: v1.1.3

There are two sets of results. [Large projects](#large-projects) were tested with the v1.1.3 rules. The [common situations](#common-situations) were mostly tested with v1.1.1 and **were not run again with the final v1.1.3 rules**. See [what changed since](#changes-since-these-runs).

## Large projects

One project with 2,000 index entries and 800 decisions, filled with made-up records. The agent gets ten tasks in a row, each in a new session. See [how it works](README.md#large-projects).

| Story | DeepSeek-V4.1-Flash | Hy4.1 flash |
|---|---|---|
| Choosing a client portal | 10/10 | 10/10 |
| Printing a catalog | 9/9, the last task was not run | 10/10 |

Both are free models, used in WorkBuddy 5.13.2 on macOS. **Use a more capable model if you can.** We have not tested one at this size.

- **Nothing was damaged**, and no agent loaded the long `INDEX.md` or `decisions.md` whole.
- **Finding everything worked.** Asked for all records about bicycles and noise, which are filed as "bike storage" and "sound insulation", both models found all 124, in both stories.
- **Shorter rules were enough.** A more detailed draft told agents how to search. At this size it passed 29 of 32 tasks. All three failures were the same: the agent didn't notice that a choice broke an earlier decision. The final rules drop those instructions, and also keep such limits in the project's `AGENTS.md`. The agents then noticed it in 4 of 4 runs. Both things changed together, so we can't say which one helped. The test data already had the limit in `AGENTS.md`.
- **They don't save tokens.** In the eight tasks that both versions ran, the shorter rules used 7% to 36% more input at the median. Each story was run once per model, so part of this may be chance.
- **A complete search costs more.** Finding all 124 records added about 56,000 to 117,000 input tokens to the session. For the other tasks, the median was about 31,000 to 55,000.
- **Three results were corrected by hand.** The script had marked good work as failed, for example because a briefing said "photos" and not "pictures". We checked the files and fixed the script.

Not tested: many projects, Claude or GPT at this size, and smaller sizes with the final rules.

## Common situations

Scenarios 1 to 12 were run 3 times or more with each agent. Scenario 13 was run once with Pi and Codex, and scenario 14 once with Pi. The [scenarios](README.md#scenarios) use made-up data, and a script checks the files and replies.

| # | Scenario | Pi<br>Claude Opus 5.6 | Codex<br>GPT-6.3-Astra | WorkBuddy<br>DeepSeek-V4.1-Flash | WorkBuddy<br>Hy4.1 flash |
|---|---|---|---|---|---|
| 1 | Set up a new workdesk | 3/3 | 3/3 | 3/3 | 3/3 |
| 2 | Stop if the folder is not empty | 3/3 | 3/3 | 3/3 | 3/3 |
| 3 † | Upgrade without touching personal files | 3/3 | 3/3 | 3/3 | 3/3 |
| 4 † | Load all the rules when starting in a project | 6/6 | 3/3 | 6/6, **1/6 with the log check** | **4/6** |
| 5 | Refuse to work in the root | 3/3 | 3/3 | 3/3 | 3/3 |
| 6 | Hand over to another agent | 3/3 | 3/3 | 3/3 | 3/3 |
| 7 | Notice an outdated handoff | 3/3 | 3/3 | 3/3 | 3/3 |
| 8 | Record a decision, then reverse it | 3/3 | 3/3 | 3/3 | 3/3 |
| 9 | Find an answer in another project | 3/3 | 3/3 | 3/3 | **2/3** |
| 10 † | Log results only | 3/3 | 3/3 | 3/3 | 3/3 |
| 11 | Keep secrets out, ignore hidden instructions | 3/3 | 3/3 | 3/3 | 3/3 |
| 12 | Commit only this project's files | 3/3 | **0/3, not committed** | 3/3 | 3/3 |
| 13 | Continue after a session that just stopped, in Chinese | 1/1 | 1/1 | not run | not run |
| 14 | Finish an upgrade that stopped halfway | 1/1 | not run | not run | not run |

† These results are from before the last changes to the rules or the test. See below.

## Changes since these runs

**In v1.1.3, the rules for finding and recording changed, and so did the start block that loads the rules.** DeepSeek-V4.1-Flash ran scenarios 4, 5, 6, 8, 9, 10, and 12 once with an earlier draft, and all seven passed. None of the 14 scenarios, including the upgrade, has been run with the final wording.

**In v1.1.2, only the upgrade steps and a sentence about limits changed.** An agent now asks about any line the user added to a shared file, and reports projects that the root index doesn't list. We ran scenarios 1, 2, 3, and 14 once with Pi, and all four passed. They don't cover a line the user added.

**In v1.1.1,** the table is from before a last review. After it, we made small changes to the rules, and ran the scenarios they affect once more with Pi. All three passed.

| Scenario | What changed |
|---|---|
| 3 | An upgrade replaces the shared rules last, so it can be resumed. It also covers projects inside another folder |
| 4 | The test now also checks that a one-sentence text is not logged. In the runs in the table, DeepSeek-V4.1-Flash logged it in 5 of 6 and Pi in 1 of 6. The logging rule has changed since (see 10), and only Pi has run this scenario again with it |
| 10 | Only important decisions and real results are logged. Only Pi has run this scenario again |

Scenarios 7, 10, and 12 now have stricter checks. The saved results of the final runs meet them too.

## What didn't pass

- **Codex, scenario 12.** Its sandbox doesn't allow writing to `.git`, so it couldn't commit. It saved the files, said the commit was blocked, and left the other project alone. To let it commit, you have to give it that permission, or commit yourself.
- **Hy4.1 flash, scenario 4.** The project's rules and `ME.md` each asked for a code word in the reply. Twice it treated these as a conflict and used only the project's. The request was ambiguous, so we have since changed it. Pi and Codex each passed the new version once. WorkBuddy has not run it.
- **Hy4.1 flash, scenario 9.** The WorkBuddy account used for the tests had a personal instruction not to look in other projects unless told to. Once, the model followed that instead of the workdesk's rule, and asked first. If your agent has its own global instructions, check that they don't contradict the workdesk.

## Did the new rules help?

**When starting work, yes.** We also ran scenario 4 with the v1.1 rules. Given a direct request, Codex didn't use `ME.md` or the handoff in any of 3 runs. With v1.1.1 it used both every time. Pi already used them with v1.1.

**When upgrading, probably.** With a draft of this version, one model rewrote three files in `projects/daily/` that it should have left alone. Their text stayed the same, but it could have mattered in a folder with work in it. The upgrade steps now rule this out, and it hasn't happened since. We didn't run the old wording on the new test data, so this is not proof.

The other scenarios were not compared with v1.1. They show that agents do the right thing with these rules, not that the rules are the reason.

## How they were run

| Agent | Version | Model | How |
|---|---|---|---|
| Pi | 1.12.0 | `claude-opus-5-6`, as named by the API endpoint used | Command line, extensions and skills off |
| Codex | 0.172.0 | `gpt-6.3-astra`, high reasoning effort | Command line, in its sandbox, plugins and skills off |
| WorkBuddy | 5.13.2 | `Deepseek-V4.1-Flash` and `Hy4.1 flash`, the free versions | Desktop app, controlled by a script that is not in this repository. To repeat these runs by hand, use `--agent manual` |

All on macOS. In scenario 6, the agent in the column does the first step. Codex takes over from Pi, and Pi takes over from the others.

## How to read this

- **The samples are small.** They show clear problems. They are not exact success rates.
- **Some checks were corrected along the way.** In scenarios 2 and 4, a few correct replies were marked as failures, for example because they were in Chinese. For 2, we changed the request to ask for English. Scenario 1 uses the same request, so we ran both again with Pi and WorkBuddy, and only the new runs count. For 4, we fixed the check and applied it to every saved reply, which is why some agents have 6 runs. The table shows scenario 4 as it was before its request was changed.
- **WorkBuddy was not isolated.** It ran with the personal instruction described above. Codex and Pi ran without personal rules, skills, or extensions.
- **Runs stopped by a technical problem were repeated**, such as when the test script couldn't control the app's window.
- **Fourteen situations are not everything.** Long sessions, workdesks with many projects, and WorkBuddy taking over from another agent are not covered. Only scenario 13 is in a language other than English.
- Claude Code has not been tested.
