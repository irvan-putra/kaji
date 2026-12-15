# Six engineering rules, short and long

Markdown copy of <https://vanipy.com/kaji/engineering-rules/> . Built with AI assistance (Instinct and others). Not everything has been reviewed by Irvan.

Kaji / Research · 15 Dec 2026

The starting point was a discussion among engineers about the rules they hold code to, whatever language it is written in. One person offered six of them, one sentence each. Another put those six through a general-purpose AI model and got a longer version back: the same six, each with a Rust example and a little more edge. Both lists are set out below in substance rather than word for word, with the names removed, and then compared: the concrete failure each rule prevents, where the longer version is stricter than the short one and where it only supplies examples, the two places the versions genuinely disagree, which rules a reviewer can check, and the tension that matters most in the work going on the day this was written, which is testing against a coverage number. **Checked 15 Dec 2026.**

**Proven vs not.** Both lists are reproduced in substance from a chat, not quoted, so nothing here can be used to check what the original wording was, and no source was given for either list. What each rule prevents, and which of them a reviewer can check, is our reading rather than a measured result. Four outside pages were read for the terms, the coverage argument and the meaning of a property test; they are linked under Sources. Everything that could not be checked is under Unverified.

## What was in the discussion

Two lists were pasted in, and they are the same six rules:

- **The short list.** Abstractions come from the problem rather than from what the language makes easy. Invariants are stated without reference to whatever enforces them. Ownership of a resource matches how long that resource really lives. Failure conditions are part of the architecture, not an afterthought. Documentation keeps the reasoning someone needs to change the code correctly. Verification aims at what the system must be true of, not at what the implementation did.
- **The longer list.** The same six ideas, each expanded: model types and interfaces on the domain, prefer plain code to clever generics, deep hierarchies or macros, and do not abstract before there are two or three real cases. State the critical invariants at module boundaries with a check or a short note, never rely on an unspoken assumption. Tie the lifetime of a connection, an open file, a lock or a background task to a clear owner, and do not wrap everything in shared mutable state just to get around ownership friction: fix the data flow instead. Design timeouts, disconnects, half-finished work and malformed input up front, and never swallow an error silently. Comment only why, never what. Test observable behaviour, invariants, edge cases and recovery, not internals and not how many times a stand-in was called.

Neither list came with a source, and the discussion did not say where the six came from. The paste also said plainly where the second one came from: the first list went into an AI model, and the longer list is what came back.

Our reading: that second step is worth taking seriously, because it shows both what a model does well and what it does quietly. Turning six sentences into six checklists is the good part; the longer list is genuinely more useful than the short one. Dropping a distinction that was the whole point of one sentence is the quiet part, and it happens in the rule about invariants. That is the next thing to look at, after the words.

## The words, so the rules can be read

Six of the words below are doing real work in these rules, and they get used loosely in ordinary conversation, so here is what each one means in this note.

- **An abstraction** is a simplification you build so the rest of the code can talk about a thing without knowing how it works inside.
- **An invariant** is a condition that must always be true of the system, not only right after the line you are reading: an account never goes below zero, an order's lines always add up to its total.
- **Ownership** of a resource, meaning a connection, an open file, a lock or a background task, is knowing which part of the program is responsible for it and when it gets released.
- **A first-class concern** is one the shape of the code has a place for, rather than something every caller has to remember on their own.
- **A property** is a statement that must hold for every input, not just for the examples someone wrote down.
- **A mock** is a stand-in for a real dependency that records how it was called, so a test can assert on those calls instead of on the result.
- **Coverage** is the share of the code a test suite has executed at least once. **Branch coverage** counts the decision paths taken rather than the lines run, so an `if` with only its true side ever taken is a branch left uncovered.

## The six rules, side by side

The left column is the short list in plain words. The right column is what the longer list adds to that same rule, which is sometimes a stricter demand and sometimes only an illustration.

| Rule | The short version                                                                                                  | What the longer version adds                                                                                                                                                                                                                              |
| ---- | ------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1    | Name and shape things after the problem you are solving, not after what the language makes easy.                   | Prefer plain code to clever generics, deep class trees or macros, and do not build the abstraction until two or three real cases exist. Adds a threshold and a default.                                                                                   |
| 2    | Write the invariant as a fact about the system, not as a description of the code that keeps it.                    | Put the critical ones at module boundaries, as a check, a validation or a short note, and never rely on an unspoken assumption. Changes the claim rather than sharpening it.                                                                              |
| 3    | Whoever owns a resource should be the thing whose life matches it, and it should be released when that thing ends. | Names the escape hatch: do not wrap everything in shared mutable state to get around ownership friction, fix the data flow instead. Stricter, and it gives the anti-pattern a name.                                                                       |
| 4    | The ways things fail belong in the shape of the design, not bolted on at the edges.                                | Names four classes to design for (timeouts, disconnects, half-finished work, malformed input) and three forms to refuse (the call that aborts on a missing value, the empty catch, the ignored error). Stricter, and turns an adjective into a checklist. |
| 5    | The writing has to carry the reasoning someone needs to change the code correctly.                                 | Comments explain why and never what, and the why is a non-obvious decision, trade-off, invariant or workaround. Narrower: it is about comments, not about documentation.                                                                                  |
| 6    | Tests check what must be true of the system, not what the implementation happened to do.                           | Names the two anti-patterns (asserting on internals, counting how often a stand-in was called) and adds edge cases and recovery. Stricter, and the most immediately actionable of the six.                                                                |

## What each rule is protecting you from

A rule with no failure behind it is decoration. Here is the failure each of the six is aimed at, in the order the lists give them, and whether the longer version adds teeth to it.

### 1. Domain-first abstraction: the rewrite, and the code nobody can read

The shape chosen because the language likes it, a base class per variation or a generic layer with exactly one implementation, survives until the second real requirement arrives, and then the code gets rewritten around the domain anyway. The smaller version of the same failure is the layer built for one case: parameters nobody sets, hooks nobody uses, and every later reader decoding what it was for. The expensive version is social rather than technical, since the person who owns the problem can no longer read their own system. The longer list adds teeth by giving the failure a boundary: two or three cases is something a reviewer can count.

### 2. Stated invariants: the state that was supposed to be impossible

If the condition lives only in the author's head, a later refactor deletes the check that kept it, and the corruption turns up months later with no error message anywhere near the cause. Stating the condition separately from its check is what lets the check move without losing the fact. This is the rule where the two versions part company, and it gets its own section below.

### 3. Ownership: the resource that outlives its owner

The connection handed back to a pool that has already closed, the background job that writes to a socket the request closed, the file held by a scope that ended, the lock taken by code that no longer exists. The symptoms look unrelated to the cause: a pool that empties under load, a shutdown that hangs, a crash in a file nobody touched. The longer list earns its place here by naming the escape hatch, because shared mutable state is how ownership gets lost: once any part of the program can take the lock, no part of it owns the data, and nothing knows when it is safe to release.

### 4. Failure as a path: the crash at three in the morning, and the quiet lie

The unchecked missing value aborts a request that could have answered. The empty catch turns a failure into a success with no data, which is worse than the crash because nothing pages anyone. The call with no timeout holds a lock until something else gives up. The longer list is most valuable on this rule, because "a first-class concern" is a phrase nobody can disagree with, while "every call that can fail has a timeout and a written decision" is a thing a reviewer can look for.

### 5. Documentation: the fix that gets reverted, and the argument that restarts

Someone deletes the odd retry, the odd pause, the double write, because it looks like sloppiness, and the reason was never written down, so the bug comes back. The other half is the decision re-argued every six months by people who were not in the room. This is the rule where the longer version gives least, because a comment style prevents noise rather than a defect, and the short version asks for something bigger that a comment cannot carry.

### 6. Verification: the green suite that means nothing

Two failures, and they pull in opposite directions. The suite that passes while the system is broken, because it asserts on the calls a stand-in recorded rather than on what came out. And the suite that breaks two hundred tests when a behaviour-preserving refactor renames something inside, which is how teams learn to stop refactoring. Both are the same mistake seen from two sides: the tests are aimed at the implementation, so they are wrong when it changes and right when it is broken.

## Where the longer version is stricter, and where it only gives examples

Read carefully, the longer list is not a second set of rules. It is the same six with one rule changed, one rule narrowed, four rules made stricter, and a set of examples sprinkled through all of them.

- **Stricter, on four rules.** Rule 1 gains a threshold, two or three real cases before the abstraction exists. Rule 3 gains a named anti-pattern. Rule 4 gains four failure classes to design for and three forms to refuse. Rule 6 gains two anti-patterns and two categories of test that the short version leaves out, edge cases and recovery.
- **Changed, on one rule.** Rule 2 in the short list is about stating an invariant without reference to its enforcement. Rule 2 in the longer list is about where the check goes. Those are different claims, not different wording.
- **Narrowed, on one rule.** Rule 5 in the short list is about documentation, which is a body of writing that has to be sufficient for someone to change the code. Rule 5 in the longer list is about comments, which is a habit inside the code. The narrower rule is easier to follow and does not do the same job.
- **Only examples.** Generics and macros are examples of an abstraction shaped by the language, not a separate rule. The lock around shared data is an example of ownership that stopped matching a lifetime. The aborting call, the empty catch and the ignored error are three examples of failure treated as an afterthought. Useful examples, and the reason the longer list is easier to act on, but the rule under them is unchanged.

Our reading: the longer list is the more useful document, and it is also the more dangerous one to inherit, because it looks complete. A rule you can break on purpose is a rule someone can check, which is why the additions matter. But the list lost the distinction in rule 2 on its way through the model, and a reader who only ever sees the longer version will never know it was there.

## Two places the versions disagree

### The invariant, stated independently or enforced at the boundary

The short version asks for a statement that does not lean on the code that keeps it. The longer version asks for a check at the boundary. Both are good advice, and they are not the same advice. Independence is about not letting the enforcement define the fact: if the only place the rule is written is inside the assertion that enforces it, then the rule now lives in the mechanism, and moving or removing the mechanism takes the rule with it. Placement is about where a reader and a running system meet the check. The longer version is easier to act on, and it drops the distinction that made the short sentence interesting.

Our reading: it takes both sentences, and one sentence of your own. Write the fact where no mechanism is named, in words a person outside the code would recognise, such as "a refund never exceeds what was paid". Put the check where the data enters the system. Have the check name the sentence it is defending. Neither list gives you that third step, and without it the two rules are half a rule each.

### Documentation, or comments

The short version asks for a body of writing that keeps the reasoning alive. The longer version forbids a kind of comment. You can follow the prohibition exactly and still leave no record of why the system is shaped the way it is; you can keep a good design note and still have comments that narrate every line. And the prohibition is too strong as written: a comment on why a constant has that value, or why a sequence that looks reorderable must not be reordered, is a "what" that carries the "why". The version that survives is narrower than the short rule and looser than the long one: no narration, provenance and reasons allowed, and the design record treated as a separate obligation that no comment style can satisfy.

## What a reviewer can actually check

The six rules are not equally enforceable, and the ones that cannot be enforced are not the ones people expect. This table is our reading of what a reviewer can do in a pull request, with the part that still escapes.

| Rule                        | Checkable?                             | What the reviewer does                                                                                                                                                                        | What escapes                                                                                                                                                                 |
| --------------------------- | -------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1. Domain-first abstraction | Partly                                 | Count implementations of each abstraction and call sites of each parameter. One implementation and a parameter nobody sets are both visible in the diff.                                      | Whether the boundary is in the right place, and whether the names are the words the people with the problem actually use.                                                    |
| 2. Stated invariants        | Yes, if you try to break it on purpose | Find the check, change the invariant deliberately, and see whether something fails. If nothing fails, the rule was never enforced, whatever the comment says.                                 | Invariants nobody wrote down at all. That is an absence, and an absence is invisible in a diff.                                                                              |
| 3. Lifecycle ownership      | Mostly                                 | Look for the close in the same owner as the open, for background tasks cancelled when their owner ends, and for globals and shared locks taken as a way around the problem.                   | Whether the owner's lifetime is the right one, which is a judgment about the system rather than about the file.                                                              |
| 4. Failure as a path        | Yes                                    | Search for the aborting call, the empty catch and the ignored error. Check every outbound call has a timeout, and every failure has a decision written next to it.                            | The failure class nobody thought of. Four named classes are not the whole set.                                                                                               |
| 5. Documentation            | Only in appearance                     | Notice that a comment exists beside an odd line.                                                                                                                                              | Whether the reasoning is enough. Sufficiency is discovered by the next person who changes the code, which is too late to review. This is the weakest of the six in a review. |
| 6. Verification             | Yes, with a trick                      | Rename something internal and run the suite: if tests break, they were testing internals. Count the stand-ins that assert on calls. Ask of each test what would have to break for it to fail. | A property nobody stated, which no test can miss because nothing asked for it.                                                                                               |

The pattern in that table is worth saying plainly: the rules that are easy to check are the ones about mechanism, and the rules that decide whether the design is right are the ones that need a conversation. A review that only enforces the checkable half will produce code with timeouts everywhere and the wrong boundaries.

## The tension that matters here: a coverage number against property tests

Rule 6 says verification should aim at what the system must be true of. A coverage number measures something else: which lines and which decision paths the tests executed. That is a statement about implementation activity, which is the thing rule 6 says not to aim at. So the two pull in opposite directions, and it is worth being exact about how, because the pull is not imaginary and the answer is not to ignore the number.

- **Reaching an uncovered path usually means reaching inside.** A branch that no test has taken needs a state no test has built, and the quickest way to build it is to set a value directly or replace an internal object with a stand-in. That is the coupling rule 6 forbids, and the test will break the next time the internals move even though the behaviour did not change.
- **The number rises with no assertion at all.** Call the code, check nothing, and the line is covered. A 2012 note on test coverage names this at its most absurd, calling it assertion-free testing, and adds that high coverage numbers are too easy to reach with low quality testing.
- **Two suites are not comparable.** One test built on a property can exercise dozens of decision paths at once, while a careful suite of examples can sit at a lower percentage and check more. A gate that compares one number across a codebase assumes every test behind it is the same kind of test, and they are not.

There is one place where the two agree, and it is the useful part. A path that no run can reach is code that cannot happen. The honest fixes are to delete it or to prove it cannot happen; writing a test that fabricates a way into it is a test that asserts the impossible is possible, and it will outlive the reason it existed. A branch that can only be reached by an input the system refuses is not a gap in the tests.

What survives, in our reading: the number is a map of the code no test has touched, and its value is in the questions it asks about particular lines rather than in the score. Read the uncovered line, ask what must be true there, and assert that. If the answer is nothing, the line is dead and should go. If the answer is something, build the state through the same entrance a real caller uses, and then assert the property rather than the path.

The same 2012 note is also the honest counterweight to a high score. It says its author would be suspicious of anything like 100%, because it would smell of tests written to make the number happy rather than to think about the behaviour. A line quoted on that page draws a related distinction, between expecting a high level of coverage and being required to hit a figure. Someone driving their own number up with tests that each assert a sentence is in the first position. A merge gate that refuses anything below a number is in the second, and that is where the suspicion belongs.

## What to keep

If only two of the six can be enforced, enforce rule 4 and rule 6. They are the two a reviewer can act on without judgment, and their failures are the expensive ones: a wrong answer delivered confidently, and a green suite that means nothing.

Keep the short version's rule 2 together with the longer version's placement rule, and add the sentence that names the invariant without naming a mechanism. Alone, each version is half a rule, and the pair is the only form of it that survives a refactor and can still be checked.

Treat rule 5 as a habit rather than a gate. It prevents noise, it is the cheapest rule to follow, and it is the least consequential to break. The obligation that actually protects the next person is the design record, which no comment style replaces.

Read rule 1's threshold as a rule about mechanism, not about vocabulary. Name things from the domain on the first day, because a type called after a real thing is cheap and it is not the abstraction the threshold is about. Wait for the third case before building a layer, an interface or an extension point.

And the assumption all six rules share without ever saying it: the person reading this code in a year knows less about it than the person writing it now. Every one of the six is a way of paying that debt early, while the person who can still pay it is in the room.

## Unverified

- **The discussion itself.** Two blocks of text were pasted; the argument around them, who said what, and whether anyone disagreed at the time were not seen. Only the two lists are described here.
- **Where the longer list came from.** The paste says one person put the first list into an AI model and this is what came back. Which model, what else was in the prompt, and whether the result was edited afterwards are not known. Reading the longer list as a model's expansion is what the paste supports, not something checked.
- **The original wording of either list.** Both are reproduced in substance and in plain words, so a reader cannot recover the original sentences from this page, and no quotation here should be treated as one.
- **The Rust-specific claims.** That a lock around shared data is the usual way around ownership friction, and that the aborting call appears in production code, are the pasted text's claims. The Rust book chapter linked below explains the two kinds of error; it says nothing about how often either is misused.
- **Any published origin for the six rules.** No source was named for either list and none was searched for. A match would not make the rules more true, but it would explain where they came from.
- **The failures in "what each rule protects you from".** Those are our reading from experience, not measurements. No defect data was collected, and no incident was cited.
- **The coverage argument.** It is reasoning from rule 6 plus one practitioner's 2012 note. No study of coverage against escaped defects was read, and the numbers people quote for that relationship are not used here.
- **The property-testing article.** It is cited for what the term means and where it comes from, not for a claim about outcomes.

## Sources

The two lists themselves have no source, and the engineers in the discussion stay unnamed. These are the published pages read for the terms and for the coverage section, all on 15 Dec 2026, with their authors named.

- Martin Fowler, [Test Coverage](https://martinfowler.com/bliki/TestCoverage.html), martinfowler.com, 17 April 2012. Read for what coverage is useful for, the assertion-free test problem, the suspicion of 100%, and the difference between expecting coverage and being required to hit a figure.
- David R. MacIver, [What is Property Based Testing?](https://hypothesis.works/articles/what-is-property-based-testing/), hypothesis.works, 14 May 2016. Read for the meaning of a property and for the point that a property test is not defined by a particular tool.
- Steve Klabnik, Carol Nichols and Chris Krycho, with contributions from the Rust community, The Rust Programming Language, [Error Handling](https://doc.rust-lang.org/book/ch09-00-error-handling.html). Read for the two kinds of error the longer list refers to, the recoverable one carried in a return value and the unrecoverable one that stops the program.
- Ben Coe and the c8 contributors, [c8](https://github.com/bcoe/c8), a coverage tool that reports statements, branches, functions and lines, read for the shape of the four numbers a project like this one reports.
