# Full transcript: "how always-on bots work" (video by @sarahfim)

Source: video in [this X post](https://x.com/sarahfim/status/2124910095133745643) by Sarah
(@sarahfim), posted 2026-11-23, 7:16 long. The words are the author's. Published here in full at the
request of this repo's owner; the video and its copyright stay with the author.

**Automatic transcript, not reviewed against the video.** Generated 2026-11-24 from the audio by
speech-to-text, with no timestamps or speaker checks. Terms that are probably misheard, unverified:
"OpenClaude" (likely OpenClaw, from the post's mention list), "Po" (possibly another assistant),
"Glenn" (the post lists @try_glen), "Photon Spectrum" and "Link" (the post lists @PhotonHQ and
@thelinqapp). Product claims in it are the speaker's, not checked. Summary and caveats:
[always-on-bot-patterns.md](always-on-bot-patterns.md).

---

Today, I'm going to be talking about how the state-of-the-art always-on bots really work under the
hood. My name is Sarah. I lead product engineering at Composio. I dug into the open source and the
closed source agents to pull out the pieces that you can steal. Now, the core of every bot is,
unsurprisingly, an LLM. Now, if you take the output and you prepend it to your next prompt, that is
how we get to chat. And everything we put into the model, this is what we call context. How do we
turn this chat into an agent? Well, instead of responding right away, we feed the output right back
into the model so it can decide whether or not it wants to keep going. When it wants to stop, it
will output a special stop token that we can detect and end the loop. But how do we actually get
this loop to take action? Well, it's actually a bit of a hack. Because the bot can't actually send
an email, in its output, it will tell us, okay, here's the function I want to call, here's the
arguments I want to call it with. We'll parse the output, execute the tool on the agent's behalf,
and feed the result right back into the model. The LLM can decide, do I want to call a tool, do I
want to output some text, or do I want to end my turn? And so now our chatbot has turned into an
agent. And the context plus the tools is typically what we call the harness. So when people are
comparing harnesses, they're comparing different systems for managing context and giving tools to
the model. Now, before I talk about how this turns into an always-on bot, let's start with the
tools. How can I actually make this agent do useful things for me? The first and maybe the most
obvious approach is to give your agent a terminal. What's nice about this is through the terminal it
can do almost anything that you can do on your computer. Either the machine runs on your user's
computer or you can spin up a sandbox or a virtual machine. At Composio, for our internal agents, we
use E2B and exe.dev. Now, the next option, you give the agent access to a browser. This is where you
would use a tool like Browserbase or Browserless to spin up a headless browser for the agent to use.
Or you can give the agent access to your own browser through something like the Chrome DevTools MCP.
So with the browser, it has to boot, load the page, process the page, click, and keep iterating
until it can finally press the button to make a request. Whereas through MCP or CLI, you hit the API
directly and you make the request right away. So if there's an API for the action you're trying to
take, I would highly recommend giving your agent access to that. And if you look at how other
popular bots are handling tools, most of them are using all three in combination. But it is easier
said than done. There are two primary ways to authenticate with most APIs. The first is using an API
key. Another option is setting up an OAuth flow. It's a nicer user experience, but to set it up, you
usually have to create a developer app. And for some apps, you even have to pay or get the app
approved before external users can access it. So in general, what I would recommend is using
Composio. Right out of the box, it gives your agent over 1,700 different apps it can connect to.
Composio manages the authentication. They've already gone through the effort of setting up all these
developer applications. They manage the tokens. They even handle the API keys so your users don't
have to paste it into the chat. And if you're building your own agent, the free tier covers over
100,000 tool calls every month. But you're probably thinking right now, if there's over 1,700
different apps and tens of thousands of tools, how is that all fitting into my context window?
Composio provides an interface. So first, the agent will use the search tool to find the tool that
it wants to use. Then it uses the execute tool to actually go and execute that action. Okay, the
next thing I want to talk about is how you actually talk to your agent. I'm going to call these
channels. Something I didn't realize when I built my own bot is just how easy it is to set up
iMessage, and I low-key regret not doing it. There's Photon Spectrum and Link, and they're SDKs that
manage all of the complexity of iMessage for you. Or you can vibe code your own UI. And if I was
starting today, I would definitely not build it from scratch. There's so much that goes into
building a really good chat experience, so I would start with Copilot Kit. And if you look at all
the other bots, most of them give you different channels to talk to the same agent. And what's
interesting is we now have popular agents that don't have a web interface at all, like Po and
Instinct. And the way in which you interact with the agent over text message or email or an app on
your phone really makes it feel like its own entity. But a bigger part of that is memory. Now,
memory is one of the most secretive parts. For closed source, it's hard to figure out exactly how
they're approaching it, but it is usually a combination of two things. It usually comes with some
context that is included automatically with every turn and a set of tools that the agent can use
when it wants to go and explore more information. Beyond that, memory comes down to three layers.
The first is where it is stored. So it can be a file system or a database. The second is how the
agent searches for it. So this could be keyword matching or semantic search, which is vector search.
And the third layer is things on top, things like dreaming or graphs. And a managed memory service
is usually all of that wrapped up as a service. I've really been enjoying using Glenn in my Claude
code. It will give my agent the context it needs from coworkers agent sessions. As an example, let's
dive into how OpenClaude approaches memory. So it has a soul.md which describes its personality, an
identity.md which focuses more on concrete properties about the agent like its name, a user.md about
your preferences, and a memory.md which is long-term facts that the agent writes itself. And the
contents of all four of these files are loaded automatically into the context at the start of each
session. Then there are daily notes. These are raw logs of what happened throughout the day, and
they're not loaded automatically. So your agent actually has to use the terminal to search through
them. Then every night at 3:00 a.m., OpenClaude dreams. It goes back through your daily notes and it
decides what it wants to add to that memory.md file. And last but not least, the most important
piece as to what turns an agent into an always-on bot is its ability to be proactive. So instead of
only reacting to your input, it can also react to events without you having to prompt it. This is
what OpenClaude did when it first came out. It basically had a cron job that woke up the agent every
30 minutes or so. And the other option is instead of having your agent wake up on a schedule, it can
wake up when certain events happen. So if you want your agent to respond to support tickets, you can
use a product like Composio Triggers to wake up the agent automatically whenever a ticket comes in.
And if you look at the most popular bots, a lot of them give you the ability to schedule things
yourself and react to specific events, but by default, almost all of them wake up automatically with
some regular cadence. Now, I want to talk about permissions because if you're building a bot for
other people to use, it's a really important consideration. What I said earlier, what is nice about
giving your agent access to your terminal or your browser is it can do almost anything you can do.
But that means if you're logged into Google and you can delete your Google account, then your agent
can too. And so one way to mitigate this is to give your agent its own computer or its own browser
and log into the accounts that you don't care about. But a lot of the things that we want our agents
to help us with, like managing our emails and Slack messages, do require agents to interact with
services that are important and sensitive. And so this is where APIs really come in handy because
typically they let you define scopes. For example, a particular OAuth connection could let my agent
read my emails, but it can't delete my emails. But not every app has nicely defined scopes. And so
another option to be more granular is to use Composio as a layer in between. So even if your
connection is technically allowed to delete your emails, Composio can block that tool. And this is
what makes a bot. I hope there's pieces in here you want to steal and build your own bot. I'll be
answering questions in the comments below. Go build a bot.
