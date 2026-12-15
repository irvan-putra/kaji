# Freehand: a harness that leaves the decisions to the model

Markdown copy of <https://vanipy.com/kaji/freehand/> . Built with AI assistance (Instinct and others). Not everything has been reviewed by Irvan.

Kaji / Research · 15 Dec 2026

Microsoft published Freehand in December 2026: an open-source agent harness, under the MIT licence, with a paper behind it. The claim is narrow and testable. Every preset a harness bakes in is a decision taken before the model has seen the task: the prompt says how to approach the work, the tool set says how to act, a fixed time limit says how long a command may run, and a compaction rule says what to forget. For weaker models those presets carry the work. For the strongest models, the authors argue, they get in the way. Freehand keeps a shell, a conversation file the model may edit, and a meter it sees after every turn, and reports that this scores higher and costs less than the harnesses the model makers ship with their own models. This note sets out what it is, how it is built, what it costs to run, who it suits, who it does not, and where it is weaker than what it is being measured against. **Checked 15 Dec 2026.**

**Proven vs not.** Read for this note: the project page, the whole README, the paper in its HTML form, the documentation for security, usage, configuration, gateways, benchmarks and continuous integration, the system prompt file itself, and the repository at the commit of 13 December 2026. The results below are the authors' own numbers; nothing here is a run of mine, and Freehand was not installed or used. The GitHub, PyPI and Claude Code pages were read on 15 December 2026 for the counts and for the permission features compared below, and those counts are a snapshot of that day. Everything that could not be checked is under Unverified.

## What it is, in plain words

An **agent harness** is the program around a model. It sends the conversation to the model, runs the actions the model asks for, appends the results, and decides when the work is over. The model supplies the thinking; the harness supplies everything the thinking happens inside.

Freehand is that program, and the side the model sees is unusually small:

- **A prompt of about 200 words.** Seven lines. It describes the runtime and nothing else: one loop, one tool, where the conversation file is, what the line after each turn reports. No workflow, no coding conventions, no reminders during the run.
- **One tool, a shell.** The model runs commands, sets each command's own time limit, and writes whatever scripts the task needs. There is no separate file-reading tool, file-editing tool, search tool or browser tool to pick between.
- **A conversation file the model may edit.** The history sits in the session directory as `transcript.json`, in the model provider's own message format. The model can shorten it, drop stale command output, or write results to disk and prune them from the conversation. Because the format is the provider's own, it can also encode a screenshot into the file and see it on the next turn, which is how it gets vision without a vision tool.
- **A meter.** After every turn, one line: turn number, context size, tokens used so far with the share that came from cache, cost, elapsed time. It reports; it does not advise.

Set against a mainstream harness, the four decisions look like this.

| Decision                   | A typical harness                                           | Freehand                                                       |
| -------------------------- | ----------------------------------------------------------- | -------------------------------------------------------------- |
| How to approach the task   | rules, workflows and reminders in a long system prompt      | a descriptive prompt, with no rules                            |
| What tools to use          | dozens of pre-designed tools                                | one shell, from which the model writes what the task needs     |
| How long a command may run | fixed time limits and poll intervals                        | the model sets each command's limit and can leave jobs running |
| What stays in the context  | automatic compaction at a fixed share of the context window | the model prunes its own history when it decides to            |

Two qualifiers. Automatic compaction still exists as an option, off by default, with a last-resort summary that fires only when the conversation would no longer fit the model's context window; the implementation is adapted from another minimal agent called pi. And the human-facing side is not small at all: a terminal interface, a browser interface served on the local machine, a desktop app in beta, and an adapter that lets a code editor drive the same agent. The smallness is a decision about the model's side, not about the product.

## The problem it claims to solve

A harness that ships a workflow is making three choices on the model's behalf before the task starts. What to do first. How to act. What to remember.

The paper measures the cost of those choices in tokens and turns, not only in quality. Its comparison figures a static prefix of roughly 5,200 to 15,100 tokens carried on every single turn by the harnesses it compares against, where Freehand carries about 350. It points at a fixed 30 second time limit in a minimal rival harness that interrupts 60 percent of one benchmark's tasks, and at the polling that follows: 334 check-the-log steps where an agent that set its own limit waited 24 minutes once and then looked. It counts 38 to 199 reminders injected into a run by another harness, and a dedicated file-reading tool that loads a whole 78-page filing into the conversation where a shell could have converted it to text on disk and grepped it.

The sharpest case in the paper is not about cost. It is a benign structural-biology task, ranking ten protein-docking poses, which one mainstream harness refuses on the first turn in every run. Swapping only that harness's system prompt into Freehand, with no biosecurity clause anywhere in it, reproduces the refusal in ten runs out of ten; Freehand's own prompt passes ten out of ten. A long prompt written to make an agent careful can also make it refuse work it should do.

The hypothesis underneath is one sentence: for a frontier model, the decisions a harness fixes in advance cost more than they save. The authors are careful about the word frontier. The same presets that hurt a strong model are, by their account, what carries a weak one, and their own results show the order reversing on smaller models.

## How it is built

Freehand is a Python package published on the Python Package Index as `freehand-ai` (the plain name was taken), with the command, the import package and the harness all called `freehand`. It runs on macOS and Linux, needs Python 3.10 or newer, and the desktop build needs Node 22.12. Native Windows is listed as coming soon; the terminal and browser interfaces run under Windows Subsystem for Linux.

- **The runtime is deliberately portable.** The part that runs inside a task container, the loop and the provider adapters, is standard-library Python that still runs on Python 3.9, about 5,300 lines. The whole package is about 22,000 lines of Python, with 162 Python test files, 12 JavaScript test files for the desktop app, and continuous integration that runs the non-browser tests on Linux and macOS across two Python versions, browser tests in Chrome, and a separate job that imports the runtime on Python 3.9.
- **One loop, no framework.** The loop sends the conversation, executes the shell call the model asks for, appends the result and the meter line, and ends when the model replies without calling the tool. The paper calls this the same observe-reason-act loop every agent runs, with the decisions moved.
- **Providers are adapters.** OpenAI through the Responses interface is the default; Anthropic through its Messages interface; then GitHub Copilot as an experiment, Amazon Bedrock, Azure and Microsoft Foundry, Google Vertex AI, any OpenAI-compatible interface, and a gateway such as LiteLLM that serves several providers behind one key. Switching provider mid-session converts the conversation file to the other format and tells the model, leaving out earlier reasoning because it only verifies for the model that wrote it.
- **The host keeps the boundaries.** Per session there is a maximum number of loop turns, a maximum cost in dollars, a cap on how much command output enters the conversation, a set of writable roots, and a retry budget. A hook can see each command before it runs and refuse it, and the environment passed to commands can be filtered so that variables matching key, secret or token patterns are left out.
- **Interfaces.** A terminal interface with sessions, resume, per-turn undo from file snapshots, a diff view, forks, an HTML export and a usage report that sits next to the local logs of two rival tools. A browser interface bound to the local machine and reachable only with a token it prints. A desktop app that shares sessions with the terminal. An adapter for the Agent Client Protocol, which is a way for an editor to drive an external agent, and a client for the Model Context Protocol, which is a way to attach outside tools as servers.
- **What a repository may give it.** An `AGENTS.md` file of project instructions and skills in the Agent Skills format, a directory with a `SKILL.md` describing one job. Both load only in a folder the user has marked as trusted, and a repository cannot change the harness settings: no project-level configuration file can redirect requests, add a hook or add a tool server.

## What it costs to run

The harness itself is free. The MIT licence covers the code, and there is no paid tier, no account of its own, and no telemetry: the only network traffic is the model service you configure, any tool servers you add, a model catalogue refresh you ask for, a favicon lookup when the browser or desktop interface renders a public link, and an update check from installed desktop releases.

What costs money is the model, and there are two ways to pay for it.

- **A ChatGPT plan.** `freehand login` signs in with a ChatGPT Plus or Pro plan, and requests count against that plan rather than being billed per token. This is the cheapest route for a single person who already subscribes, and it hides the per-task cost from you.
- **An API key.** OpenAI, Anthropic, Bedrock, Azure, Vertex or an OpenAI-compatible provider, billed per token at that provider's prices. Anthropic is the awkward case: Claude subscriptions cannot be used, so Claude models need an API key even if you pay for the consumer product.

The paper's per-task costs, at list prices and averaged over rounds, run from 19 cents on the cheapest setting to 8.76 dollars on the most expensive. The five-benchmark mean for the two main models is 3.41 dollars a task against 6.48 for the first-party harnesses. These are benchmark tasks, which are long: an average of about half an hour of agent time each. Ordinary use is far cheaper per request, but a long unattended run can spend real money, which is why the session carries a cost cap.

Hardware is whatever runs a terminal and a browser. The model does not run on your machine unless you point Freehand at a local server through the OpenAI-compatible route. Sessions are kept as plain text under the user's home directory and contain everything the model saw, including any secret a command printed, so the disk footprint and the privacy question are the same question.

## What the authors' numbers say

Five benchmarks, three model families, eleven model-and-benchmark settings, 191 evaluation rounds, each harness pinned to its latest default version and run in the same containers with the official verifiers. The benchmarks are Terminal-Bench 4 and Terminal-Bench Science (command-line work in a container), Agents' Last Exam (research and engineering tasks), OSWorld 2.1 (driving a desktop), and AutomationBench (enterprise workflows).

| Measure                          | Freehand | First-party harnesses (Codex, Claude Code, Gemini CLI) |
| -------------------------------- | -------- | ------------------------------------------------------ |
| Mean score over ten settings     | 63.2%    | 58.4%                                                  |
| Mean cost per task               | $3.41    | $6.48                                                  |
| Mean normalised time per task    | 31.7 min | 33.0 min                                               |
| Settings where it scored highest | 11 of 11 | none                                                   |
| Settings where it cost least     | 11 of 11 | none                                                   |

A few settings, to show the spread: on OSWorld 2.1 with GPT-6-astra it reports 76.2 percent at 4.51 dollars against 68.3 percent at 15.33 for Codex; on Agents' Last Exam with Claude Opus 5.5, 66.5 percent at 1.20 dollars against 62.2 percent at 2.29; on AutomationBench with Claude Opus 5.5, 54.4 percent at 19 cents against 47.9 percent at 27 cents. It also beat the third-party harnesses it was run against (OpenCode, Pi, DeepSeek Harness) on both score and cost in every setting, and a bash-only baseline that still fixes a workflow and a 30 second limit.

Three controlled ablations inside the same loop are the most useful part, because they separate the three decisions:

- **Remove the self-managed context, keep everything else.** Accuracy does not move (67.7 against 67.5 percent on one benchmark, 56.8 against 57.1 on another), and cost rises 18 percent and 5 percent. So most of the saving comes from the prompt and the tools, and self-managed memory pays on long tasks rather than on accuracy.
- **Put the rival's prompt and tools back inside Freehand's loop.** Accuracy falls 3.8 points on one benchmark and 2.5 on the other while cost rises 67 and 52 percent. The presets are the expensive part, not the loop.
- **Compare against a bash-only rival with a six-step checklist and a fixed 30 second limit.** It trails by 3.5 points at 30 percent higher cost, with nearly double the run-to-run variation. A shell alone is not the idea; a shell with the decisions handed over is.

Then the reversal, which the authors report rather than explain away. On the same benchmark, three smaller models did better with their own makers' harnesses: Codex ahead by 5.7 points on GPT-6 Sol, Claude Code by 6.7 on Claude Sonnet 5.5, DeepSeek Harness by 5.1 on DeepSeek V4.1 Flash. The same DeepSeek Harness that helps its own small model trails Freehand by 5.8 points on average when it is pointed at the frontier models. The harness is not better or worse in itself; the pairing is.

## Who it suits

- Someone on macOS or Linux who already pays for a frontier model, either through a ChatGPT plan or an API key, and wants the agent in a terminal next to their own tools.
- Someone who will run it on code and folders they trust, or who is willing to put it in a container, because that is the security model: no sandbox, no approval prompt.
- Someone who wants to read and change the harness. The model-facing surface is a 200-word prompt file, one tool, and a small runtime, and the repository is MIT.
- Long, scriptable jobs: the model can wait 24 minutes inside one call instead of polling, and it can write the tool it needs instead of asking for one that does not exist.
- Anyone who wants the cost and the context in front of them while the agent works, rather than after the bill.

## Who it does not suit

- Anyone on a smaller or local model. The authors' own numbers put it behind the first-party harnesses there, by 5 to 7 points, and the design depends on the model making good decisions unaided.
- Anyone who needs an approval step before commands run, or a sandbox by default. Freehand has neither: commands run with your permissions and nothing asks first.
- Native Windows users, for now.
- Anyone whose work is mostly writing and reviewing inside a graphical application. It is a coding agent first, and the benchmarks that show the biggest margins are still command-line and desktop-automation tasks.
- A team that needs central policy, an audit trail beyond plain-text session files, or an administrator who can switch features off.

## Where it is weaker than the alternatives

- **Guardrails.** This is the real gap, and it is the project's own stated position rather than an oversight. Commands run as the user, with the user's files, network, keys and environment, and nothing asks first. The answer offered is a container recipe. Claude Code, by contrast, documents permission modes (a manual mode that starts read-only and asks before each action, an automatic mode where a separate classifier screens actions, and allow and deny rules you set yourself) and a sandboxed shell with filesystem and network isolation. If your reason for using an agent is that it cannot do damage by accident, Freehand is the wrong tool today.
- **Maturity.** Version 0.1.5, published 9 December 2026, described by its own README as alpha. 439 open issues on 15 December. The desktop installers are unsigned previews, so macOS needs a quarantine attribute cleared by hand before the app opens.
- **The billing route.** A Claude subscription cannot be used, and a ChatGPT plan is the only subscription route. Everyone else pays per token.
- **The single tool cuts both ways.** Every task becomes writing a script. For a model that does that well, it is the point. For one that does not, the harness offers nothing to fall back on, and the failure looks like a bad plan rather than a missing tool.
- **A context the model edits can lose things.** Pruning is a judgement made by the model mid-task, with no undo beyond the session snapshots of files in the working directory. A wrong edit to the conversation is not covered by that undo, and a hostile file or web page that steers the model now has one more lever: the model's own memory.
- **The evidence is the authors'.** Every number above comes from the paper and the project page. I found no independent replication, and the comparisons depend on each rival harness's defaults at the time of the run. The paper does include a same-machine, same-endpoint rerun of five harnesses to control for hardware and API speed, which is more than most such comparisons bother with, but it is still the authors checking their own work.

## What to take from it without installing it

Three ideas travel further than the tool.

**A meter is cheap and it changes behaviour.** One line per turn, reporting context size, tokens, cost and time, is a small amount of text and it lets the model decide when to tidy up. Most agents tell the user this and not the model. Reporting to both is nearly free.

**The line between decisions and boundaries.** The paper is explicit that the host should keep permissions, sandboxing and total budgets, and hand back only the strategy, the execution choices and the memory. That is a clean way to argue about any agent design, including small ones: the question is not how much control to give the model, but which controls are boundaries and which are opinions.

**Presets are a bet on the model's weakness.** A workflow, a tool set or a compaction threshold encodes a belief about what the model cannot do. That belief has a date on it. The useful habit is to write down which preset is covering for which weakness, so it can be retired when the weakness goes, instead of being inherited forever.

## Unverified

- **Any of the results, independently.** No benchmark was run, no rival harness was installed, and no number in this note was reproduced. Everything in the results section is the authors' report, read on 15 December 2026.
- **The rival harnesses' internals.** The descriptions of Codex, Claude Code, Gemini CLI, OpenCode, Pi and DeepSeek Harness come from the paper and from the harnesses' own READMEs as the paper cites them. Only Claude Code's permission modes and sandbox were read directly, from its documentation, on 15 December 2026. Nothing was run to confirm how any of them behaves.
- **Whether the comparison is fair to each rival.** Each harness ran at its default configuration in the same container with the official verifier, per the paper. Whether a different set of defaults would close the gap is not something this note can answer, and the paper's own ablation (putting the rival's prompt and tools back) is evidence for the authors' reading rather than an independent test.
- **The per-task dollar figures as a guide to ordinary use.** They are benchmark tasks at list prices, averaged over rounds, and they depend on the price table at the time. A ChatGPT plan is billed differently, so a subscriber will not see these numbers.
- **The code's quality.** The repository was read, not run: no tests were executed, no session was started, and the desktop app was not built. The line counts and the test count are from the files as they stand at the commit of 13 December 2026.
- **The counts.** 11,916 stars, 942 forks and 439 open issues on GitHub, and 22,620 downloads in the previous week on the Python Package Index, all read on 15 December 2026. They move.
- **The claim that no independent replication exists.** It is the absence of a finding from a search on 15 December 2026, not proof that none exists.
- **Whether the model actually uses the meter well.** The paper reports context-editing rates that rise with task length, which is suggestive. Whether a model reads the cost line and acts on it, rather than ignoring it, was not measured here.

## Sources

All read on 15 December 2026.

- Freehand project page, <https://microsoft.github.io/FreeHand/>, for the abstract, the four decisions, the case studies and the results table.
- Zezi Zeng, Yuke Zhao, Muzhao Tian, Yifan Yang, Qi Dai, Bei Liu, Kai Qiu, Zhaoxin Luo, Ji Li, Rao Fu, Carlos Castro, Shengyu Fu, Bohan Zhuang, Jihua Zhu and Chong Luo, [Freehand: The Bitter Lesson Comes to Agent Harnesses](https://arxiv.org/abs/2612.02442), arXiv:2612.02442, version 2 of 9 December 2026. Read for the ablations, the lower-tier reversal and the qualitative case studies.
- [microsoft/FreeHand](https://github.com/microsoft/FreeHand), MIT licence, read at commit `a5e3ebe` of 13 December 2026: the README, `docs/security.md`, `docs/usage.md`, `docs/config.md`, `docs/gateway.md`, `docs/benchmarks.md`, `docs/ci.md` and `src/freehand/prompt.md`.
- [freehand-ai on the Python Package Index](https://pypi.org/project/freehand-ai/), for the published version, the dependencies and the download counts.
- [The FreeHand repository through the GitHub interface](https://api.github.com/repos/microsoft/FreeHand), for the star, fork, issue and push counts.
- Paul Sawers, ["Mainstream harnesses have grown heavy": Microsoft open-sourced a Bash-only agent that outscores Claude Code and Codex](https://thenewstack.io/microsoft-freehand-agent-harness/), The New Stack, 14 December 2026. Read for the independent summary of the claims and the note that the reversal on weaker models is a qualification rather than a footnote.
- Anthropic, [Security](https://docs.claude.com/en/docs/claude-code/security), Claude Code documentation. Read for the permission modes and the sandboxed shell used in the comparison above.
- Rich Sutton, [The Bitter Lesson](http://www.incompleteideas.net/IncIdeas/BitterLesson.html), 2019, cited by the paper as the source of its framing. Not read for this note beyond the summary the paper gives of it.
- [pi](https://github.com/badlogic/pi-mono), the minimal agent the README names as the source of the optional compaction implementation.
