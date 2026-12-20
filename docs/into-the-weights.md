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

Reasoning: right direction, wrong mechanism. In 2022 the reasoning came from the prompt (Wei et al.). By late 2024 it was trained in, with o1 learning to think in a long internal chain of thought through reinforcement learning, and R1 reaching the same behaviour from correctness rewards. But the looped transformer did not carry it in: mainstream reasoning models still think by writing tokens, while Universal Transformers and the 2025 recurrent-depth work unroll depth instead of tokens. Real, and a different door.

Swarm agents: his doubt is right and can be stated more strongly. Mixtral's router picks two of eight experts per token and combines their outputs; the experts never see each other's work, share no notes, and do not disagree. What mixture of experts absorbed is specialisation under a learned gate, not collaboration. Collaboration itself is still outside the model, in the orchestration Anthropic describes for parallel subagents.

Prediction, labelled as ours and as a prediction: context management and self-checking move into the weights; the store, the measurement, the credential and the approval stay outside; spawning a subagent becomes a tool call while the harness stays. Written down so it can be checked in two years, with the condition that would make his pattern a description of 2022 to 2025 rather than a law.

## Shape

Essay page, in the same shell as `site/ads-and-chatbots/index.html`: his note in English, his Indonesian original under it, then the checking and prediction sections marked as ours, then sources. The AI footer stays on the page and names the translation specifically. No table, no figures.
