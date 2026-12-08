# Self-Improvement Memory: did Google figure out recursive learning? The paper, read

Markdown copy of https://vanipy.com/kaji/self-improvement-memory/ . Built with AI assistance
(Instinct and others). Not everything has been reviewed by Irvan.

Kaji / Research · 2 Dec 2026

The question, from a member of the buildclub.ai Jakarta chat: speaking of Gemini, their latest paper
says they already know how to do recursive learning, right? With "self improvement memory" as the
hint. Short answer: the paper is real and the words "recursive self-improvement" and
"self-improvement memory" are really in its title, but it does not claim a model that improves
itself. It claims something narrower and still interesting: a memory system that lets an automatic
improvement loop keep working after the benchmark or the model underneath it changes, with modest
measured gains.

**Proven vs not.** This is a desk review. Nothing was installed or run, and no number was repeated.
Everything comes from the paper (arXiv 2611.18856, HTML version, read on 2 Dec 2026). All scores and
statistics are the authors' own. The chat question is paraphrased, not quoted, and the person who
asked it is not named here. Our own reasoning is marked as ours. Open items are under "Unverified".

## What the paper is

- **The name.** "Self-Improvement Memory Enables Continual Recursive Self-Improvement", arXiv
  2611.18856, November 2026. Authors are from Google Cloud AI, Google DeepMind and The Pennsylvania
  State University; the first author's work was done during a Google internship.
- **Not a Gemini product announcement.** It is a research preprint about a method, tested on
  benchmarks. Nothing in it says the method ships in Gemini or any product. The Gemini models appear
  inside the experiments as test subjects (one of them does the proposing and scoring), not as a
  released feature.
- **The one-line pitch.** When an AI agent's "harness" (the prompts, tools and control flow wrapped
  around a model) is improved automatically, the improvement history explains why each change was
  made. Keep that history in a structured memory, and the next round of improvement, on a new
  benchmark or a new model, goes better than starting from the harness alone.

## What "recursive self-improvement" means in this paper

- **The thing being improved is the harness, not the model.** An LLM agent is a policy model plus a
  harness that manages its context, tools and execution. Recursive self-improvement (RSI) here is a
  loop: an LLM "proposer" suggests edits to the harness, the edited harness runs benchmark tasks, a
  "selector" keeps or rejects each edit, and this repeats for a fixed number of rounds.
- **The model's weights never change.** Every experiment keeps the policy model frozen. Nothing in
  the paper trains, fine-tunes or otherwise rewrites the model itself. This is the single biggest
  gap between the title and the science-fiction reading of "recursive self-improvement".
- **So "recursive" means: the system improves the thing it runs inside.** The agent's own
  scaffolding gets edited by LLMs, round after round, using execution feedback. Impressive
  engineering, but a much smaller claim than a model redesigning its own intelligence.

## The problem it solves: improvement forgets

- **Harness optimization usually happens in one fixed setting:** one model, one benchmark. When
  either changes, the team has to decide which parts of the evolved harness to keep, but the harness
  alone does not say why each edit was made or how it tested.
- **The paper's own examples of this going wrong.** A harness evolved for Claude Opus 5.5 scores
  68.41 when first run with Gemini 3.8 Flash, below Gemini's unevolved seed harness at 73.89. A
  text-classification harness starts its new benchmark at 72.92, below the seed's 75.72. An evolved
  harness can be worse than nothing when the setting changes.
- **The new setting they define.** "Continual Recursive Self-Improvement" (CRSI): keep the
  optimization loop running across a benchmark change (cross-dataset) or a model change
  (cross-model), as long as the harness still runs. The question is whether the _experience_ from
  the first round of optimization should come along too.

## What Self-Improvement Memory (SIM) is

- **Memory for the optimizer, not for the agent.** SIM is not the agent remembering facts about its
  tasks. It is a record kept for the proposer and selector, about the improvement process itself.
- **Organized by problem.** Edits are grouped under the recurring harness problem they address
  (their example: "premature completion"). Each entry stores every attempt against that problem: the
  change and its rationale, the outcome predicted before testing, the outcome observed after
  testing, and the context (domain, benchmark, model, round). Failed and rejected-looking results
  stay in the record.
- **Read in full, every round.** The proposer gets the whole SIM in its system prompt and the
  selector reads the same record; no retrieval, no truncation. New attempts are appended to the
  problem they cite, or open a new entry.
- **What it is compared against.** Starting target optimization from the same evolved harness with
  no memory (Harness Transfer), with only the list of diagnosed problems (Problem-Only Memory), or
  with the full record (Full SIM); plus a Cold Start from the seed harness. Same tasks, models,
  round counts and candidate budgets for all.

## The authors' own numbers

All from the paper, not repeated by us. Four domains: coding (Terminal-Bench 2.1 to Terminal-Bench
4), text classification (3 source datasets to 8 target datasets), agentic workspace tasks (Harvey
LAB to JobBench/GDPval/APEX-Agents), and engineering design (EngDesign to Frontier-Eng). Each run is
10 rounds, 5 candidate edits proposed per round.

| Experiment                 | Setup                                                                                                                                                    | Result, per the paper                                                                                                                                                                                                        |
| -------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Cross-dataset continuation | Same model (Gemini 3.8 Flash), benchmark changes; six settings across the four domains                                                                   | Full SIM finishes highest in all six, 2.43 to 4.35 points above harness-only continuation, 0.20 to 6.06 above problem-only memory                                                                                            |
| Cross-model continuation   | Harness evolved with Claude Opus 5.5, then optimization continues with Gemini 3.8 Flash on the same benchmark                                            | The Opus harness starts below Gemini's seed in every domain. Full SIM finishes highest in all four, 3.60 to 11.33 points above harness-only. Biggest case: workspace tasks, 68.41 start, 84.75 with SIM versus 73.42 without |
| Ten paired coding runs     | Ten independently evolved coding harnesses, each continued twice with matched budgets, once with SIM and once without                                    | SIM wins 9 of 10 pairs. Mean final score 21.70 with SIM versus 19.33 without, from a shared 18.36 start. Mean advantage 2.36 points, p=0.003                                                                                 |
| Across Gemini generations  | Carry harness plus SIM from Gemini 2.5 Flash through 3.5 Flash, 3.8 Flash and 4 Argon on Terminal-Bench 2.1, versus re-optimizing from scratch each time | Continuation wins on 3.5 Flash (76.8 vs 73.3) and 3.8 Flash (90.5 vs 88.9), but loses on the newest, 4 Argon (94.8 vs 95.6)                                                                                                  |
| One harness, three models  | Build a single classification harness to serve Grok 4.20, Claude Opus 5.5 and Gemini 3.8 Flash at once                                                   | A "unified synthesis" using feedback from all three models matches separately evolved per-model harnesses (75.24 vs 75.20 held-out) and beats the shared seed (73.28)                                                        |

The ten paired coding runs, Table 3 of the paper (held-out Terminal-Bench 4 score after 10 target
rounds; delta is SIM minus no SIM):

| Run  | Start | No SIM | SIM   | Delta |
| ---- | ----- | ------ | ----- | ----- |
| 1    | 18.18 | 20.61  | 22.42 | +1.81 |
| 2    | 16.97 | 17.58  | 19.39 | +1.81 |
| 3    | 17.58 | 20.00  | 20.61 | +0.61 |
| 4    | 18.18 | 18.18  | 23.64 | +5.46 |
| 5    | 17.58 | 18.79  | 20.61 | +1.82 |
| 6    | 19.39 | 20.00  | 23.64 | +3.64 |
| 7    | 18.79 | 20.00  | 21.82 | +1.82 |
| 8    | 18.18 | 20.00  | 19.39 | -0.61 |
| 9    | 19.39 | 18.18  | 23.03 | +4.85 |
| 10   | 19.39 | 20.00  | 22.42 | +2.42 |
| Mean | 18.36 | 19.33  | 21.70 | +2.36 |

## "They already know how to do recursive learning", checked against the paper

The chat question, paraphrased: Google's latest paper says they already know how to do recursive
learning / self-improvement memory. Broken into the claims someone might take away from the title:

| What someone might take away                                                 | What the paper actually says                                                                                                                                                                                                                         | Verdict                                  |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------- |
| Google has a paper on recursive self-improvement and self-improvement memory | Yes. Those are the title's own words, from Google Cloud AI and Google DeepMind authors (with Penn State)                                                                                                                                             | True                                     |
| The model improves itself                                                    | The loop improves the harness around the model. Policy weights are frozen in every experiment                                                                                                                                                        | Not what the paper says                  |
| They know how to keep an improvement loop going                              | With SIM, continued optimization after a benchmark or model change beats continuing from the harness alone, in all six cross-dataset and all four cross-model settings tested, and in 9 of 10 paired coding runs                                     | Fair, for this loop and these benchmarks |
| So recursive learning is solved                                              | Gains are a few points, not runaway growth. One of four generation-to-generation continuations got worse. Outside coding, each condition was run once. The paper's own limitations section says more repeated runs and longer chains are future work | Not claimed by the paper                 |
| Gemini now has self-improvement memory                                       | Nothing in the paper describes a shipped feature. Gemini models appear as experiment subjects                                                                                                                                                        | Not in the paper                         |

## Our reasoning (not from the paper)

- **Why the idea matters even at small effect sizes.** The expensive part of harness optimization is
  re-learning what was already tried. A record of "what was tried, why, and what happened" is
  exactly what a fresh optimization run lacks, and the case studies show the difference concretely:
  with SIM, the optimizer keeps an inherited completion check and revises it for the new benchmark;
  without it, the same run tightens the check, breaks it, repairs it twice, and credits the
  inherited mechanism to its own first round.
- **Why "recursive" still deserves care.** The loop's ceiling is the proposer and selector models,
  which are also frozen. Nothing here compounds intelligence; it compounds bookkeeping. The honest
  headline would be "a lab notebook makes auto-tuning transfer better".
- **The catch we would watch.** The workspace benchmark is scored by an LLM judge (Gemini 3.8
  Flash), the same model family that benefits most in the cross-model experiments. The paper flags
  judge bias itself. And every domain except coding rests on a single run per condition, so the
  cross-domain margins (up to 11.33 points) are much less certain than the 2.36-point coding
  average.

## Unverified

- Every number above. They are the authors' and nothing was run or reproduced.
- The appendices (benchmark details, SIM prompts, ablations, extra case studies) beyond what the
  main text quotes. Only the main text, tables and appendix A's related-work opening were read.
- Whether code or data for SIM is public. We did not find a linked repository in what we read.
- Whether any of this ships in a Google product. Nothing in the paper says so.
- Peer review status. The paper is an arXiv preprint; we did not look for a published version.
- How SIM behaves over many successive transitions. The longest chain tested is four Gemini
  generations, and its last link regressed.

## Sources

- https://arxiv.org/abs/2611.18856 - Self-Improvement Memory Enables Continual Recursive
  Self-Improvement, abstract page.
- https://arxiv.org/html/2611.18856v1 - the same paper in HTML: method (sections 3.1 to 3.3),
  experiments (4.1 to 4.4), Tables 1 to 3, conclusion, limitations, ethics statement.
- https://huggingface.co/papers/2611.18856 - the listing Irvan shared.
- The chat question: a message Irvan relayed from a buildclub.ai Jakarta group chat on 2 Dec 2026.
  Paraphrased, with no names.

Related Kaji notes: [NCM](https://vanipy.com/kaji/ncm/) (another buildclub.ai Jakarta question,
checked the same way) and [models](https://vanipy.com/kaji/models/).
