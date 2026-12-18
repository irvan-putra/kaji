# A coding agent that keeps analyzing: one complaint, four failures

Markdown copy of <https://vanipy.com/kaji/agent-overthinking/> . Built with AI assistance (Instinct and others). Not everything has been reviewed by Irvan.

Kaji / Research · 18 Dec 2026

A developer group chat on 18 December 2026 started with one question: does anyone change their `AGENT.md` or add a plugin so their coding agent stops analyzing so often? The clarification that followed was overthinking, it keeps circling analyzing. A second member said their MiniMax 3.1 does the same, put it down to the model being Chinese, and suggested a plugin called lazydev that they had not tried. The member who asked offered the two things he does: give up and switch to another AI, or split the issue into smaller pieces. **Checked 18 Dec 2026.**

Four proposals, one symptom. This note separates the symptom into the failures that actually recur in the research and in the tools' own documentation, then lists the levers in the order worth trying, with what has evidence behind it and what does not. The discussion is translated from Indonesian and no names are used.

**Proven vs not.** Read for this note on 18 December 2026: [agents.md](https://agents.md/), the Google Antigravity documentation on rules, prompting and hooks, the Claude Code best-practices, CLI reference and memory pages, the Codex configuration reference, MiniMax's M3.1 Flash announcement and model card, six papers (arXiv 2605.05980, 2610.31895, 2607.01641, 2610.19376, 2602.11988, 2601.20404), one GitHub issue about plan-and-compact loops, and the pages behind the three different things called lazydev. Nothing was run: no agent session was timed, no loop was reproduced. Every number below is the number its source reports.

## What the thread asked

Four proposals came out of that exchange, and they point at different causes:

- **Change the instruction file.** Edit `AGENT.md` so the agent analyzes less.
- **Add a plugin.** One member had heard of lazydev and had not tried it.
- **Change the model.** The same member read the circling as a property of Chinese models. Another said he sometimes gives up and uses a different AI.
- **Change the task.** Split the issue into smaller pieces.

Nobody named the tool, they wrote "AG", so the settings below are listed per tool instead of guessed at. The useful part is that the four proposals are not competing answers to one question. They treat four different failures.

## One complaint, four failures

The word overthinking is doing a lot of work in that thread. The published work on long agent runs separates at least four failures, and two of them have nothing to do with how much the model thinks.

| What you see                                                | What the research calls it                                                             | What moves it                                                                        |
| ----------------------------------------------------------- | -------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------ |
| Long stretches of reasoning that reuse what it already read | Overthinking, in TACT's terms: reasoning over information it already has               | The effort setting, a check to pass, a smaller task                                  |
| Tool calls that ignore what the last call returned          | Overacting, in the same paper: acting without taking in the evidence it just collected | The same two, plus a rule that reads the last output before the next call            |
| Plan, compact the context, plan again, never edit a file    | A structural loop after compaction                                                     | Treat the plan as decided, keep sessions shorter, resume from the next concrete edit |
| The same tool call, the same result, again and again        | A loop: a call that adds no new information                                            | Less context compression, shorter runs, a different model                            |
| Keeps trying when the environment makes the task impossible | The evidence-action gap: it has the evidence and does not act on it                    | An escalation tool it can call, or a monitor that stops it                           |

What each source actually measured, in its own terms:

- **Overthinking and overacting (TACT, arXiv 2605.05980).** The authors label trajectory steps as overthinking, overacting or calibrated, and find the three separate along two directions in the model's hidden state with an AUC of about 0.9. Pulling drifted steps back toward the calibrated region lifted resolve rate by 5.8 points on Qwen3.5-27B and 4.8 on Gemma-4-26B-A4B-it, and cut steps-to-resolve by up to 26%. That is a training-and-inference intervention, not something you can install in an editor today. Its value here is the split: two failures, two different shapes.
- **Loops (DeLoop, arXiv 2610.19376).** Re-issuing a call that returns the same observation is defined as a loop, and the paper reports that loops appear natively in Qwen, Llama and Gemini agents and become far more common once the agent's history is compressed to fit its context window. On Qwen3-8B under compression, the share of tasks containing loops fell from 57.3% to 6.1% after training against its own loops.
- **Not stopping when blocked (arXiv 2610.31895).** Across 19,371 trajectories and eight frontier models, nearly every run that needed outside help had already collected the evidence that it needed help, and a third still burned the whole budget. Giving the agent an escalation tool cut budget exhaustion from 34.0% to 6.7%.
- **Re-planning after compaction (github/copilot-cli issue #3152).** One report: 217 plan, compact, re-plan cycles and no file edits. The reporter's own diagnosis is that the compaction summary, which says what was planned, reads back to the agent as a fresh prompt to plan against. It was closed as a duplicate of a fixed issue, so treat it as an example of the shape, not as a current bug report.
- **Framework loops (IAL-SCAN, arXiv 2607.01641).** A static analysis over 6,549 agent repositories found 68 confirmed cases in 47 projects where a feedback path could repeat without an effective bound, at 91.9% precision. Those loops live in the agent code, not in the model's mood.

Two things recur across all five: a run long enough that the context gets compressed, and a task that never says what done looks like. The first is where loops multiply. The second is why an agent keeps planning: planning is the only work it can do that cannot be checked and cannot fail.

## The levers, cheapest first

### 1. Cap the run: effort, turns, plan mode

Every tool in this thread has a setting for how hard the model thinks and a setting for how long it may keep going. Both are cheaper to change than anything written in a rules file.

| Tool        | Setting                                                                                                                                                  | What the docs say it does                                                                                                                                                                                           |
| ----------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Claude Code | `/effort` at low, medium, high, xhigh or max; `--max-turns`; `--max-budget-usd`; `--permission-mode plan`                                                | Current models default to medium. On max: "On ordinary tasks it tends to overthink, so the answer costs more and may be no better than high would have given you." The turn and budget caps are print mode only.    |
| Codex       | `model_reasoning_effort` (low, medium, high, xhigh, max or ultra, depending on the model); `plan_mode_reasoning_effort`; `model_verbosity`               | Plan mode has its own override, and when it is unset plan mode uses its built-in preset default. So the planning phase can be turned down without touching the rest of the run.                                     |
| Antigravity | A `Stop` hook that returns `continue` or allows the stop; the `continuationActive` flag in the hook payload; `MAX_INVOCATIONS` in the termination reason | A hook can keep the loop running or let it end, and the payload tells the hook when the turn is already a continuation, so the hook itself does not loop forever. The harness also stops on its own invocation cap. |

This costs seconds and does not fix a task with no done signal. It just stops the cheapest failure, which is spending turns on deliberation the task did not ask for.

### 2. Give it something that returns pass or fail

The Claude Code documentation puts the cause plainly: "Claude stops when the work looks done. If it has nothing to run that tells it whether the work actually is done, looks done is all it has to go on." An agent with no check can only keep reading, and reading looks like progress.

There are four strengths of the same fix, weakest to strongest:

1. Say it in the prompt: run the tests and keep going until they pass. The model decides when it is satisfied.
2. Set it as a goal (`/goal` in Claude Code): a separate model checks the condition after every turn.
3. Enforce it as a `Stop` hook: the script runs when the agent tries to end its turn and exit code 2 sends it back to work with the failure output as the reason.
4. Put a reviewer on the diff that has not seen the conversation, so the same agent is not grading its own reasoning.

Whatever the level, ask for the command and its output. A summary of a test run is not the test run, and the difference is where most false done claims live.

### 3. Split the issue until the check is obvious

This is the answer one member of the thread gave, and the evidence is on its side. A smaller task means fewer turns before something can be verified, so there is less trajectory for drift to accumulate in. It also means less context, and context compression is where DeLoop found loops become far more common. The test for whether a split was small enough is not line count, it is whether you can name the command that proves the piece is done.

The same logic is why subagents help with search but not with judgment: a wide exploration can run in its own context and come back with a summary, which keeps the main conversation from filling up with files it will never reference again. Handing the same task to a subagent does not make the answer better, as the Claude docs note, because a fresh agent that has not seen your reasoning is a different thing from a delegated one.

### 4. Make the instruction file short and specific

Two 2026 studies measured repository instruction files and appear to disagree. They measured different files.

| Study                                         | What it measured                                                                                                                                        | Result                                                                                                                                                                                                                           |
| --------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| ETH Zurich and LogicStar.ai, arXiv 2602.11988 | 438 tasks on SWE-bench Lite and a set of issues from repositories that already have developer-committed context files, across several models and agents | Context files did not generally improve task success and raised inference cost by over 20% on average. Instructions in the files were followed well; repository overviews, the part model providers recommend, were not helpful. |
| Lulla et al., arXiv 2601.20404                | 10 repositories, 124 pull requests, each run with and without an `AGENTS.md`                                                                            | Median wall-clock runtime 28.64% lower and output tokens 16.58% lower, with comparable task completion.                                                                                                                          |

Read together: a short file of things the agent cannot find for itself pays for itself, and a long file of things it could have read does not. The Claude docs now list as retired advice: describing your architecture and file layout in `CLAUDE.md`, because the agent reads the repo itself; adding IMPORTANT or capitals, because it makes the agent over-apply the rule; and telling it to think hard or not be lazy, because effort is the control for that and the phrase mostly causes over-work. The same page's line to keep: "If it's a rule that can't bend, turn it into a hook or a deny rule."

Antigravity adds a concrete budget: rules are loaded into a 20,000-token budget, and a rule can be demoted once the budget is exceeded. It also splits rules by trigger (always on, glob, model decision, manual), so a rule that only matters for some files does not have to sit in the prompt for every turn.

Which file gets read is not the same in each tool:

- `AGENTS.md`: Codex, Antigravity, Copilot, Cursor, Jules, Gemini CLI, Zed, Warp, Aider and others, per [agents.md](https://agents.md/).
- `CLAUDE.md`: Claude Code. Since v2.1.277 it also reads `AGENTS.md` directly, but only when there is no `CLAUDE.md` or `CLAUDE.local.md` in the working directory or above it, unless the project-instructions setting says to read both. A repository with both files can end up with the wrong one loaded.
- `GEMINI.md` and `.agents/rules/*.md`: also Antigravity, with a required frontmatter trigger for the rules directory. A file with malformed frontmatter there is silently discarded.

### 5. The plugin question

There are at least three unrelated things called lazydev, and none of them is a documented cure for an agent that circles.

- **A Neovim plugin** (`folke/lazydev.nvim`) that configures the Lua language server. Unrelated to agents.
- **A Cursor agent loop** (`GoranErhartic/lazy-dev`, and the LazyDev CLI it describes): it turns a feature idea into a PRD through questions, then implements it story by story with local agents, quality gates and one commit per story. That is lever 3 in a wrapper: smaller pieces, each with a gate. It does not make the model think less, it gives it less to think about at a time. One star on GitHub when checked.
- **An npm package** (`lazydev-agent`) that measures JavaScript refactors and installs a LazyDev skill for Antigravity. 37 weekly downloads when checked, published in November 2026.

If someone in the group installs one of these and it helps, the useful question is which of the four failures it removed. A plugin that only changes the prompt text is doing what an instruction file does, with the same enforcement, which is none.

### 6. Switching model

The model in the thread is real and recent: MiniMax M3.1 Flash, announced on 19 October 2026, an open-weight mixture-of-experts model built for coding, agentic work, computer use and security, with a 1M-token context window, and MiniMax's own claim of nearly 3x faster inference and 70% lower cost than the previous generation. A 1M-token window is also a long time to keep a run going before anything forces a compaction.

The explanation offered in the thread, that Chinese models circle, is not supported by the one paper that looked at where loops come from: DeLoop reports them natively in Qwen, Llama and Gemini agents, which is two Chinese families and two American ones, and finds the bigger factor is whether the history was compressed. What does vary between models is the default thinking budget, how eagerly a model reaches for a tool, and how much context the host compresses before it acts. Hosting varies too: the same open-weight model served by different providers can run at different quantization and sampling settings, and whether that changes looping is not something any source here measured.

Switching still works as a practical move, and one member of the thread does it. It works because it changes several things at once, model, harness, effort default and compression policy, which is also why nobody can say afterwards which change helped.

## If you only change three things

1. **Put a leash on the run.** Effort one notch down from the default, a turn or budget cap where the tool has one, and plan mode for the first pass so the plan gets approved before edits start.
2. **Give it a check to pass, and ask for the command and its output.** Tests, a linter, a build exit code, a screenshot against the mock. If there is nothing to run, that is the thing to fix first.
3. **Split the issue until you can name that check.** Not until it looks small, until you can say what proves it done.

The instruction file comes fourth, and it should be short: the real test command, the flags, the local quirks, and nothing the agent could read for itself.

## Unverified, and open

- Whether raising effort ever reduces circling on a genuinely hard task. The Claude docs say max tends to overthink on ordinary tasks and recommend it for hard ones, and no source here measured turns-to-done against effort on the same task.
- Antigravity's default invocation cap. The payload names `MAX_INVOCATIONS` as a termination reason; the default number is not stated on the pages read.
- Whether a particular hosted quantization of an open-weight model loops more. Plausible, unmeasured.
- Whether a plugin that re-prompts on a repeated action is better than the harness's own Stop hook. No measurement found.

## Sources

- [agents.md](https://agents.md/): the AGENTS.md format and the tools that read it.
- Google Antigravity: [Rules](https://antigravity.google/docs/rules/), [Prompting and instructions](https://antigravity.google/docs/learn/prompting/), [Hooks](https://antigravity.google/docs/hooks/).
- Claude Code: [Best practices](https://code.claude.com/docs/en/best-practices), [CLI reference](https://code.claude.com/docs/en/cli-reference), [Memory and AGENTS.md](https://code.claude.com/docs/en/memory).
- Codex: [Configuration reference](https://learn.chatgpt.com/docs/config-file/config-reference).
- MiniMax: [M3.1 Flash announcement](https://www.minimax.io/blog/minimax-m31f).
- Papers: TACT, [arXiv 2605.05980](https://arxiv.org/abs/2605.05980); the evidence-action gap, [arXiv 2610.31895](https://arxiv.org/abs/2610.31895); infinite agentic loops, [arXiv 2607.01641](https://arxiv.org/abs/2607.01641); DeLoop, [arXiv 2610.19376](https://arxiv.org/abs/2610.19376); AGENTS.md evaluation, [arXiv 2602.11988](https://arxiv.org/abs/2602.11988); AGENTS.md efficiency, [arXiv 2601.20404](https://arxiv.org/abs/2601.20404).
- [github/copilot-cli issue #3152](https://github.com/github/copilot-cli/issues/3152): a plan, compact, re-plan loop report.
- lazydev candidates: [folke/lazydev.nvim](https://github.com/folke/lazydev.nvim), [GoranErhartic/lazy-dev](https://github.com/GoranErhartic/lazy-dev), [lazydev-agent on npm](https://www.npmjs.com/package/lazydev-agent), [lazydev.ai](https://lazydev.ai/).
