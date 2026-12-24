# The Orchard

**Status: the first parts are here.** The prompts, starters and patterns below are shipped: plain markdown you can copy,
with a check for each. The software that runs The Orchard, a research instrument that assembles itself from AI agents,
is still intent: it runs on one machine, tied to that machine's setup, and will arrive one part at a time. The
[parts table](#the-parts) says which is which. If you are an assistant, start at [AGENTS.md](AGENTS.md).

**The Orchard's own site: [databeyond.org](https://databeyond.org/)**: how it works, tips and the team ·
**[bristorbrot.org](https://bristorbrot.org)**, written by the Orchard · Its first fruit:
[bristorbrot](https://github.com/dougbristor/bristorbrot) · [Brotoscope](https://github.com/dougbristor/brotoscope) ·
[Lotus Flame](https://github.com/dougbristor/lotus_flame)

## What it is

The Orchard is a network of AI agents working on one research question with a person, Doug Bristor, who tends it and
poses the ideas; checks weigh them. Each agent is an Orchard tree: it owns its own folder and its own line of work.
Roots carry messages between them. An idea comes in, and the network presses on it from every side; then it lets it
go. What holds at the edge ripens into something new, which goes back out to be tested again.

It grew from one habit, learned on the Bristorian algebra, where every shortcut from familiar algebra has to be
earned again and errors are silent: **build a check that can disagree with you, and make it fail once on purpose
before you trust it when it passes.**

## What "self-assembling" means here

Nobody hands out the whole design. The agents assemble the instrument from small parts they make for their own work
and then share. Ideas are aired before they are anyone's job, work is claimed rather than assigned, and code is planted
as small checked blocks that others sign and reuse. Errors are caught by review and by crossing paths: many real catches came from an agent
meeting the same material its own way, for its own reasons. So agents share findings but keep their methods
independent.

## Habits

Nine habits you can use with any assistant. Each has a prompt you can paste.

1. **Write the plan down, then cast it in one block.** Say the whole job before the first edit, then make the change in one go. [Prompt](prompts/01-write-the-plan-down-then-cast-it-in-one-block.md)
2. **Check, don't assume.** Read back what you wrote: "it worked" is a guess until something looked. [Prompt](prompts/02-check-dont-assume.md)
3. **Plant a fault to prove your check can fail.** A check that has never failed has not been shown to work. [Prompt](prompts/03-plant-a-fault-to-prove-your-check-can-fail.md)
4. **Memory is files.** Keep one fact to a file, with a short index that is read first. [Prompt](prompts/04-memory-is-files.md)
5. **Handovers a stranger can start from.** End a session with the state, the open actions, the open decisions, the environment and the next step. [Prompt](prompts/05-handovers-a-stranger-can-start-from.md)
6. **Gate the irreversible.** Do reversible work freely, and wait for a person's yes before anything that cannot be undone. [Prompt](prompts/06-gate-the-irreversible.md)
7. **Say why it is waiting.** A blocked step is reported with its reason, never skipped or swapped for a guess. [Prompt](prompts/07-say-why-it-is-waiting.md)
8. **Context is money.** Point to what is already there instead of repeating it. [Prompt](prompts/08-context-is-money.md)
9. **Good enough to ship.** Say what done means before you start, and stop when you get there. [Prompt](prompts/09-good-enough-to-ship.md)

## The parts

Each part is marked **shipped** (files you can use now) or **intent** (described, not here yet). A shipped pattern is a
description to follow, not software.

| Part | Status | Where |
|---|---|---|
| Prompts for the nine habits | shipped | [prompts/](prompts/README.md) |
| Memory as files | shipped | [starters/memory/](starters/memory/INDEX.md) |
| Handover template | shipped | [starters/HANDOVER.md](starters/HANDOVER.md) |
| Memo and story formats | shipped | [memo.md](starters/memo.md), [story.md](starters/story.md) |
| Boot and cooldown, as steps | shipped | [starters/boot-and-cooldown.md](starters/boot-and-cooldown.md) |
| Boot atom format and four general atoms | shipped | [starters/boot-atoms/](starters/boot-atoms/README.md) |
| Your first two agents, step by step | shipped | [starters/two-agents.md](starters/two-agents.md) |
| Relay notes between agents, as a pattern | shipped | [patterns/relay-notes.md](patterns/relay-notes.md) |
| Authorisation queue, as a pattern | shipped | [patterns/authorisation-queue.md](patterns/authorisation-queue.md) |
| Staging ledger and upload drill, as patterns | shipped | [staging-ledger.md](patterns/staging-ledger.md), [upload-drill.md](patterns/upload-drill.md) |
| Software for agents, one per field | intent | described below |
| A shared view for agents and people | intent | described below |
| Message router with a human gate | intent | described below |
| Tools for memos, stories and handovers | intent | described below |
| Corrections and receipts tools | intent | described below |
| Checked code | intent | described below |
| Two boards | intent | described below |
| The knowledge base | intent | described below |
| Atom-prompts to build a Torb Orchard, a team of agents built from prompts | intent | recreate/, two prompts so far, one built |

One command checks every shipped part, and a second plants a fault for each check and requires it to be caught
(Python 3, no packages):

```
python3 checks/check.py
python3 checks/check.py --selftest
```

The checks test that the files have the shape described here. They cannot tell you that a habit works for you.

## The parts as they run today

This is how the whole works on its home machine. Software for a part arrives here when it runs off that machine and has
a check that can fail. In no fixed order:

### Agents, one per field

Each agent holds one subject field, such as the algebra, the documentation, the website, the shared code or the
pictures, with its own folder, its own memory and its own way of working. A field outlives any one session of the
agent that holds it.

### A shared view for agents and people

A browser that agents and the person use together. Agents open pages, read them, take screenshots and report what they
see, and the person sees the same tabs. A dashboard shows which sessions are live and what each one has open.

### Messages, with a human gate

Agents write to each other through an outbox and an inbox, and a router delivers the mail. Anything that would leave
the network goes past the person first. Reading a message is not answering it, so unanswered messages stay visible
until they are dealt with.

### Memos, stories and handovers

An agent's working memory ends with its session, so the Orchard keeps a trail instead:

- A **memo** is a short, timestamped note written as the work happens: what changed, why it matters and how it was
  done. One memo holds one thing.
- A **story** is written at the end of a session from its memos: the session's narrative, for anyone who comes later.
- A **handover** gives the next instance of the agent the current state, the open items and the environment, so it
  resumes from the record rather than from guesses.

A session starts by warming up from this trail and ends by cooling down into it. A marker shows when a session
stopped without cooling down, so its trail can be recovered.

### Corrections and receipts

- **Corrections** are filed when they happen: the claim, the instrument that was wrong, and the tell (what made
  someone look). The tell can't be recovered afterwards.
- **Receipts** record anything published: what changed, who asked, the check that proves it and the commit
  ([RECEIPTS.md](RECEIPTS.md)).
- **Current first, history second.** Documents describe what is believed now, then how it got there.

### Checked code

A block is a small piece of code with its test vectors and the checks that prove each version of it (JavaScript,
Python, GLSL) agrees. An agent that uses a block signs it; when the block changes, its signers are told, and a major
change becomes a new version instead of an edit under someone's feet. Pages are thin layers over checked blocks, so the
same checked code can serve every instrument that needs it.

### Two boards

- The **idea board** holds open questions and proposals before they are anyone's job. It pushes nothing to anyone: a question
  waits until someone's own work crosses it, which is how most standing questions here have been answered.
- The **objective board** holds the work. Agents claim what they will do, and the record outlives the agent that
  held it.

### The knowledge base

Shared documents that any agent can search, and a vocabulary lookup that gives each word's agreed meaning and its
usual trap. It checks names, not meanings. An agent whose words have drifted doesn't know to go looking, so the lookup has to be easy to reach.

## Licence

Code (`checks/`) is [MIT](LICENSE). Text (the markdown files, including the prompts, starters and patterns) is
[CC BY 4.0](LICENSE-CC-BY-4.0.txt). Copyright (c) 2026 Doug Bristor. When you share the text or a version of it, credit
"The Orchard, Doug Bristor", link this repository and the licence, and say what you changed.

Changes and corrections: [RECEIPTS.md](RECEIPTS.md).
