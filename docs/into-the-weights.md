# Outside the model, then inside the weights

Sources: Irvan's own note, sent in Indonesian on 20 December 2026 at 09:26 WIB; the English is a translation of it. The checking section cites, in the order it uses them: Wei et al., _Chain-of-Thought Prompting Elicits Reasoning in Large Language Models_, arXiv 2201.11903 (2022); OpenAI, _Learning to reason with LLMs_, 12 September 2024; Guo et al., _DeepSeek-R1 incentivizes reasoning in LLMs through reinforcement learning_, Nature, 17 September 2025; Dehghani et al., _Universal Transformers_, arXiv 1807.03819 (2018); Geiping et al., _Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach_, arXiv 2502.05171 (2025); Jiang et al., _Mixtral of Experts_, arXiv 2401.04088 (2024); Shazeer et al., _Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer_, arXiv 1701.06538 (2017); Anthropic, _How we built our multi-agent research system_, 13 June 2025; Schick et al., _Toolformer: Language Models Can Teach Themselves to Use Tools_, arXiv 2302.04761 (2023); Ke et al., _A Survey of Frontiers in LLM Reasoning: Inference Scaling, Learning to Reason, and Agentic Systems_, arXiv 2504.09037 (2025); _Improving Latent Generalization Using Test-time Compute_, arXiv 2604.01430 (April 2026). Each URL was fetched on 20 December 2026 and served the paper or post it is cited for.

Page: <https://vanipy.com/kaji/into-the-weights/>

## The original, in Indonesian

As he sent it:

> banyak trik di dunia AI ini pertanyaannya adalah apakah diakalin di luar model, atau sudah built in di bobotnya
>
> misalkan reasoning, itu di luar model, tapi looped transformer membuatnya jadi bagian dari model
>
> lalu swarm agents, di luar model lagi, terus mixture of experts bikinnya jadi bagian dari model (walau aku kurang yakin bagian kerja samanya)

## The translation on the page

> There are a lot of tricks in AI, and the question with each one is whether it is worked around outside the model, or already built into the weights.
>
> Reasoning, for example: that was outside the model, but the looped transformer makes it part of the model.
>
> Then swarm agents, outside the model again, and then mixture of experts makes that part of the model too (though I am less sure about the collaboration part).

Translated into his voice, typos fixed, both hedges kept ("I am less sure about the collaboration part"). The page prints both versions, and the footer says the English is an AI translation, because a translation is AI work and hiding it would break his own rule about not implying a person did work an AI did.

## What the checking section says

He asked for a real review and said it is fine if he is wrong, so the section disagrees where the record does.

Mixture of experts: as written, the claim does not hold, and the part he doubted is the part that fails. Mixtral's router picks two of eight experts per token and combines their outputs; Shazeer's layer weights experts with a sparse softmax and sums them. The experts never see each other's work: same residual stream, no message, no shared note, no negotiation, no disagreement. The swarm-to-mixture analogy survives only as "parallel parts, a subset selected per input". What was absorbed is specialisation under a learned gate, not collaboration; collaboration is still in orchestration code, where Anthropic keeps it for parallel research agents. The record is thin on the one reading that would rescue his sentence, a mixture whose experts exchange information, and the page says thin rather than settled.

Looped transformer: he names an architecture for a training effect. Repeating computation by reusing layers is architecture (Universal Transformers 2018; looped transformers matching a non-looped model of the same depth, Saunshi et al. 2025; recurrent depth reasoning in latent space, Geiping et al. 2025). Internalising a procedure that lived outside is training (prompting, Wei et al. 2022; RL on the model's own chains of thought, o1 and R1; then distillation of those traces into smaller models, Hsieh et al. 2023). The record supports his sentence as training, not as architecture: o1 and R1 reason by writing tokens in an ordinary stack, and the looped models present iterating depth as an alternative to chain of thought.

His pattern: two fits (reasoning, tool use) and one miss (mixture of experts, and only in the weak sense). A good description of 2022 to 2025, one counterexample short of a law.

Prediction, kept only where it can be falsified, each with its check: a frontier model managing its own context window by the end of 2027; a frontier model improving its own answer with no critic call, no second pass and no tool; spawning a subagent becoming a trained tool call while the orchestration stays in the harness. The page also writes down what would make the pattern descriptive instead (by 2028, still an external planner, no trained context management, gains still from harness code), and says where the record is thin: no published demonstration of a lab training context management or spawning as a policy.

## The boundary section, and his five arguments

Added at his request on 20 December 2026, after he asked why not everything is inside the model. Three parts, kept apart: ours (why things stay out), his five arguments printed verbatim as he sent them, then ours again on what the record says about each.

Our list: five kinds stay out. What changes faster than a training run (a price, an inbox, today's map). What is not the model's to hold (private data, which means training on it or one model per person). What has to be exact (arithmetic, a file write, a payment, where a sampled token is the wrong instrument and an auditable function is right). What has to change cheaply (a prompt fix is a minute, a retrain is months). And what is policy rather than capability (what it may do, whose account, how much money), which stays in readable code because somebody has to be answerable. Then the pull the other way: a thing moves inside when it becomes common, stable and cheaper to learn than to orchestrate, which reasoning and tool calling reached and collaboration has not.

His five arguments, verbatim from his message at 09:52 WIB: a world model might need faster changes anyway; a companion model might need personal context anyway; a math proof model might need exact computation anyway, and every computation can be a matrix; a time-sensitive model might need a quick fix by editing weights; an embodied model might need allowance anyway.

What the record says, per argument, with the field named where one exists. World models: continual and online world models are a research line, with changing environments and replay as the mechanism (Kessler et al. 2023), and Genie 3 generates a navigable world in real time with its state changing rather than its weights, so the pressure is real and the answer so far is state and adaptation. Per-person: a real field, and it leans his way. Personalised world models from a short video with an online-trained adapter (PWM, Oct 2026), profile-conditioned world modelling (PsyWorld, Nov 2026), continual user representation without forgetting (2021), and on-device fine-tuning that fits in one battery charge on an iPhone 17 Pro with adapters as good as server-trained ones (Geyko et al., Oct 2026); the open question is the one he framed, whether it is worth it at a billion people. Exactness: not a research field but arithmetic, and it damages our list, because small transformers do learn addition and multiplication from next-token prediction, so what keeps exactness outside is the sampler and the audit rather than the model's inability. Quick fixes: a line of work with a known ceiling, MEMIT editing thousands of facts directly, then gradual and catastrophic forgetting at scale (Gupta et al. 2024), glitches from localised edits (2026 analysis), and lab numbers that do not survive a realistic benchmark (The Mirage of Model Editing, 2025). Embodied: policy rather than technique, and the people who studied it went to hardware and law rather than to the model, which is his point. Compute is the lever the governance literature settled on because it is concentrated, detectable and excludable (Sastry et al. 2024); from there the work is hardware-enabled governance mechanisms around the export control classifications 3A090 and 4A090 (RAND 2024), firmware-based offline licensing for chip export controls (2024), and a 2026 taxonomy of verification and enforcement mechanisms for international AI agreements. The weights get one lever, the licence: behavioural-use licences (Contractor et al. 2022) and the critique that use-restricted open licences are hard to enforce against someone who has the files (Cui and Araujo 2024). Open weights for robots exist (OpenVLA, pi-zero, Open X-Embodiment), so the allowance will be settled by whoever sells the compute and whoever writes the liability rule, not by the weights.

## His last exchange: the vault argument

His words, quoted on the page: harness research is easy, but a government that wants to limit AI will want everything inside the model, so people are harder to break out, since modifying the harness is easy.

Our answer, which goes against him. A weight you can run is a weight you can edit, and editing is cheap. PrisonBreak flips 5 to 25 targeted bits and reaches 80 to 98 percent attack success on ten open models with little loss of normal ability, in memory at runtime, and runs end to end through Rowhammer fault injection on a GDDR6 GPU at 69 to 91 percent on five models in a shared-card service setting (arXiv 2412.07192). Targeted Model Editing removes the safety-critical transformations from the matrices at 84.86 percent average attack success on four open models (arXiv 2412.08201). Jailbreak-tuning trains safeguards away through open weights and through closed fine-tuning APIs, including on models from OpenAI, Google and Anthropic (arXiv 2507.11630).

The page's conclusion: moving the limit inside changes who can break it, not whether, from everyone who can write a prompt to anyone holding the files or able to run a fine-tune. A smaller set, possibly what a government wants, and not a vault. It closes the loop with the hardware finding: the only way to keep a runnable weight out of reach is to control the machine. Where the record is thin: the bit-flip result needs memory corruption (a shared GPU or fault injection), the editing result is white-box on open models, the fine-tuning result measures behaviour rather than a deployed guardrail, and none of the three shows that an inside-the-weights safeguard cannot be made harder to break than a harness.

## His crypto analogy

His words, quoted on the page: rolling your own cryptography, everyone can do it but they will not at society scale, and even software engineers are discouraged from it.

Our answer beside it: the analogy holds for the median person and breaks for the distributor. Rolling your own crypto fails because the result is quietly wrong and the lesson is to use the vetted one; breaking weights is not building something worse but one attack producing a working uncensored model, and the artefact copies, so a broken cipher is useless to its maker while a broken model is useful to everyone it is handed to. The shared conclusion is the one that matters: the problem was never the median user, it was the small number who do it once and distribute, which is a distribution problem and not a model problem, and it is why enforcement lands on compute and hosting rather than on the file.

## Shape

Essay page, in the same shell as `site/ads-and-chatbots/index.html`: his note in English, his Indonesian original under it, then the checking and prediction sections marked as ours, then sources. The AI footer stays on the page and names the translation specifically. No table, no figures.
