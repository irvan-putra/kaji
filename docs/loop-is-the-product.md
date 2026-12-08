# The Loop Is the Product — source note

Cleaned-up transcript of the YouTube talk "The Loop Is the Product" by Roland Gavrilescu,
Introspection (<https://www.youtube.com/watch?v=7taOQBfjDyE>, about 19 minutes, published 26 Sep
2026).

Source: a Gemini export of the YouTube auto-generated transcript, shared by Irvan on 5 Dec 2026. The
auto-transcript has no punctuation and mangles names and terms. Obvious speech-to-text errors are
fixed here per the corrections table on the
[Kaji page](https://vanipy.com/kaji/loop-is-the-product/); guessed fixes are marked (?). Filler
("um", "uh") is removed. Nothing is added; the order is the talk's order.

## Full transcript (cleaned)

Hello everyone, how's everyone doing? Are you guys ready for some more loops? Yeah, my name is
Roland. My co-founder and I were in this mythical place called xAI, working hard on agent infra, and
we realized there's something new that has to be done in a standalone way. So we left a few months
ago to really figure out: what's the next stage of how we should deploy these always-on,
long-running-horizon tasks? I'm happy to announce we have a few findings that we would like to
present to you. This talk is all about how you should productize these ideas in ways that can scale
with your customers. You've heard a lot about auto research. We think there's a blueprint for 2026
and beyond on how you should think about auto research, and it really comes down to three ideas.

Let's go through the first one: the loop is the product. We're all familiar with this. We started
with "everything goes down to RL chief" (?) for models and how you should train the model to become
better and better at reasoning. We then quickly moved to harnesses, and how the model is a commodity
and it's all about the harness. And now we're talking about loops and how you should build these
loops and not touch code anymore. But what does it really mean, and why is everyone saying that?

Do you guys remember Clawbot? That was the original name of what is now known as OpenClaw. And this
guy AJ built the first loop around Clawbot. What he did was find a way to talk to dealers and talk
to Reddit users to get bigger discounts on a car. He followed these four steps: go on Reddit, find
prices, find inventory, talk to the dealers, put dealers head-to-head and try to figure out how to
make them outbid each other, have a verifiable way to know when the price is right, and then lock
in, get the car. And it worked. Probably this was when all the Mac minis were selling off the
shelves, but this was the first real example of "loop is the product", and something that probably
should be a startup at this point. But we've seen how this became a recipe for everyone to build
loops.

Let's take a step back. Why are we here? We really think models have been trained with this loop in
mind, and it comes from this idea of OODA loops. It's a terminology coined back in the 1970s by the
US Air Force, and is the idea of these jet fighters: how to react in fast-paced environments. If you
think of models calling tools and taking observations, it's what we've been trained on, as humans
but also as agents now.

What happens when you put strong signals and verifiable work at the other end? You get these
workers, or Claude Code agents. What matters here is the quality of the signal determines the
success rate of the loop, and the quality of the verifier is able to calibrate if that success is
actually correct or not. But there's another loop here. What happens when you take that and feed it
back into the signal? This is what looping around is all about: how do you generate these artifacts
at the end of the first loop to then run a second loop on, and have a way to continuously improve?

This goes to my second point: system distillation is the moat. It's really the ability to understand
what went well and wrong in the first loop and know how to process that in the second one. So how do
we tune these AI systems? Each loop generates useful information around harnesses, profiles, evals,
models, resources, tools and the environment. What you really want is a way to keep this portable, a
way to version this and to evolve it over time.

If you think about data recipes in research, this is how RL started to work really well: you
understood the recipes and how to continuously change the recipe to combat some of the behaviors
that may happen around hallucinations, around reward hacking, and then you get to a stack which is
your final data recipe. We don't have that for harnesses; we don't have that for AI systems in the
general term. So we thought there's space for something like that, something that contains the evals
and contains the tweaks and the human judgment and all these things that are not predetermined at
the beginning but are defined as you learn more about your agent acting in the environment. We think
recipes can be applied to this, and we should use the same name.

An agent recipe is really something that enables you to create reproducible frontier AI systems.
It's something that allows you to have a moat that keeps getting better over time, which is not tied
to any platform or any provider. It's something that you control, lives in your company, and is
agnostic to the models and providers you use. And loops should focus on this: loops should be the
way you distill these systems into recipes. Failure patterns should become judges and evals;
repeated behavior should become skills and prompts; user frustration, extensions and memories to
your harness, and so on. We're all familiar with this, but we didn't have the right terminology of
how we should think about it and how we should define it, and we think recipes is a way to put
everything together into a git repo and treat it as your ongoing strategy for building these
self-improving systems.

We are Introspection, but you can think of "introspection" as the way you generate these recipes;
they're recipes for introspecting on your system. We wanted to build something that is portable and
provider-agnostic, so we built our approach to recipes on the Pi harness and on Harbor for evals. We
baked it into git repos, so everything could be versioned and agents could have a way to
continuously track how this changed and why. It's meant to be owned by you but managed by your
agents. This is how products should really be built going forward. It treats the owner almost like
the higher-taste personality in the room, but agents should try to calibrate themselves to the taste
of the maker. So we think recipes should be basically encoding the taste of the makers into how you
build these agents. And if I want to use someone else's recipe, I should be able to also bring that
taste. It's not just the harness, it's not just the model: it's how did you arrive at this
particular recipe and why. That's kind of what is behind reproducible products and services around
agents.

We have an early release of recipes called Pi recipes. It's very similar to what skills used to be
in 2025, but going a step forward. What do I need to have a frontier agent? Everything about how do
I codify taste into evals, how do I run evals, how do we have the loops to continuously improve
those evals over time, how do we process signals and know what are the right signals to use, what
are the right tools to work with certain models, how do I have different profiles of the harness to
work with different models, and everything in between. Have a look at what we've been building here.
It's still early, but hopefully it's useful enough for you guys to get going, and we feel this is
going to grow into something that really allows you to use the taste of different makers as recipes
for your agent.

Finally, the last point is valued work per watt, and why is this the score to really optimize for?
Think of how Cursor and Cognition went from building the best product, to then building the best
evals for the product, and finally building the best models based on the previous two artifacts. We
think this is the recipe for everything going forward. Code was the first domain where this was
successful. Everything beyond — customer support, legal research — everything is going to come down
to this idea: how much value am I getting per watt? How do I measure the value is the first step,
and how do I know I'm getting a good deal on that value is the second.

Maybe this makes it a bit more clear: we've all started from a base harness and a base set of evals,
and we went to the frontier, and you only go through that by running these systems in prod. There's
no way you know what frontier is before you start. The last step, which is what is requiring a lot
of research, is: once you've reached frontier, how do we make this economically viable? How do we
not spend more than we need for generating this amount of value? We think we have the building
blocks now to make this accessible and pretty efficient, in the sense of you've seen all these
fine-tuning APIs, all the infrastructure that has been abstracted away for you. We hope we can push
for the know-how: knowing how to codify taste into evals and how to validate that in experiments.

You've heard a lot about evals in experiments before, but you didn't really think of them as: what
are they? It's not just tests. It's really what is the taste of the creator that agents should be
able to reproduce and self-improve around. And no one has thought of how do I make this portable
enough, how do I make my taste as an artist or as a software developer something that anyone can
download in their brain and be able to be a one-to-one replica to me. This is kind of like what RL
is about now: how do we turn these taste-makers into environments and evals around them, so then we
can move them into the weights.

But there's more than that. You can think of the worker as the inner loop, and it generates all
these artifacts. But how you look at the artifacts and know what to change is the taste, and this is
what creates candidates of what you should change and how you should adapt based on that. And
experiments is how you self-calibrate that: okay, my taste is actually validated in production with
users, and we make sure that not only the maker is happy through the offline evals, but the end
users are happy as well and they agree with what we consider good.

Let's go through a practical example of how this works. Let's take a baseline agent, which could be
a talent-sourcing agent. This is a very classical case of everyone doing recruiting differently, and
it's very much about not what is good recruiting but who is leading that recruiting that considers
recruiting as good. In this case we're starting with something pretty simple: a bunch of tools — web
search, LinkedIn — a bunch of sub-agents that have been pre-popularized by harnesses like Codex and
Claude Code, and a system instruction which is "you're a recruiter".

First step is really: understand the signals. You can think of patterns as being a way to look at
the traces, extract some common behaviors or common user frustrations, and turn them into a cluster.
Let's say the agent is reaching out to a lot of big-tech employees. As a recruiter you don't really
want that; you want to find hidden gems. You don't want to try to hire John Carmack, but an agent
would think, oh, John Carmack is great, why would I not reach out to him? This is a behavior that
you'd never think of codifying, but you discover the agent tends to do that. Patterns is how you
discover these signals and inform what you should do next.

Calibration, judges and evals is how we used to think about how do we codify these behaviors into
something that can try to apply the same judgment across traces and across execution. Let's say we
build an agent that looks at a trajectory and identifies exactly that pattern: hey, did this agent
reach out to Google employees instead of trying to find hidden gems on GitHub? The calibration bit
and the eval generation bit is not that hard; it should be doable by agents to build. You just need
a human in the loop to say: hey, this is the approach we're taking, do you agree with this judgment?
Do you really agree that we should look more towards hidden gems rather than reach out to big-tech
employees? And that's about it. You don't need the human to actually build the evals; you need them
to calibrate the evals. And agents should be the ones that really take the taste of the maker and
put it into code. Once you have this, it's pretty easy to create recipe candidates, and this should
be the diffs that you really want to taste (?). You can have a pretty good offline eval set around
this.

But the test here is when you go to prod. Do the end users agree with your taste of not hitting up
big-tech employees? This is what you want: you build a product that really emphasizes your taste,
and then you make sure that your users appreciate and value that taste. A/B tests have been a way to
make sure that's the case; with a multi-armed bandit scenario, for example, you'd be able to do that
pretty well. Once you validate — okay, I have great taste and my users believe I have great taste as
well — the secret is you keep doing this over and over again, and you know how to continuously
codify your taste and what good is to you into an agent that can reproduce the same service or
product for other people, and they also agree you have great taste and you have great execution.

This is really the secret of building good loops: can someone iterate on my system in a way that...
a good example here is like Miranda from The Devil Wears Prada (?): what would Miranda do in certain
cases? You want to codify that thinking into agents that can do the same stuff at a higher level.

So the takeaways are this. The loop is the product: you try to automate yourself as a higher-level
judge, and you want to make sure your second-loop agents are able to apply the same judgment to the
agents you're trying to push to prod. Second bit: system distillation is the moat. How do you
continuously inject that taste into these workers, and how they continuously self-verify and work
together, is the biggest thing that you should focus on; and the faster you do it, the faster you
build a defensible approach to becoming a vertical AI company. And finally, valued work per watt is
how you should measure: am I making progress or not? First make sure that the work you're generating
is valuable; second, make sure the economics makes sense. The difference in price is basically what
would make people switch away from Claude Code to something you provide.

We've been thinking a lot about these ideas and we're building some very interesting products around
how to deploy this in production. We'd love to hear from you, would love to understand more about
how certain vertical SaaS companies are looking to go to prod, or how agent labs have been thinking
about this idea of creating these auto research labs around their own products. Get in touch. We're
gonna be around the block for chatting more about this. Thank you very much.
