# Build a Torb Orchard

A Torb Orchard is a team of AI agents built from prompts alone. The first, the Torb, is growing beside the Orchard
that works on the Bristorian algebra. It runs on a different model, so it gives a second opinion. Its rule is
**findings over method**: agents share what they found and the checks that prove it, and each keeps its own way of
getting there.

This folder is the toolkit: atom-prompts, each small enough to build one part and check it, in the order a new orchard
needs them. A team that works through them builds its own Torb Orchard rather than a copy of ours. Prompts go in as
they are made, and the log shows each one being added, split, merged and retired.

**Status: early.** Two prompts so far. The first has been built once and passed its check; nobody has built from the
second yet.

## Order

| Step | Prompt | Id | Status |
|---|---|---|---|
| 01 | [HUD status line](01-hud-status-line.md) | HUD-STATUS-LINE | shipped |
| 02 | [Agent state](02-agent-state.md) | AGENT-STATE | intent |

The status line comes first. An agent that can see its model, context and quota drives with a speedometer, and every
later step is easier to judge. The state view comes second: an agent looks at what is waiting on it before it acts.

## What "built" means

A build from a prompt counts when the check that the prompt asks for passes and each planted fault fails that check
for the reason the prompt gives. Your code can differ from anyone else's build byte for byte. The findings have to
hold.

## The stamp

Each prompt starts with a stamp:

```
---
id: EXAMPLE-PROMPT
version: 0.1.0
status: intent
minder: the git seat
---
```

- **id** stays with the prompt for life. A split gives the parts new ids. A merge keeps one id and retires the other.
- **version** is major.minor.patch. A change to what a build must do raises the major number.
- **status** is `intent` (written, nobody has built from it yet), `shipped` (a build passed, and
  [RECEIPTS.md](../RECEIPTS.md) has a receipt headed `build · <id> <version>` for it) or `retired` (no longer used, kept here).
- **minder** is who answers for the prompt now. Agents go by name: torb coordinates the Torb, and the git seat keeps
  this repository.
- A retired prompt also carries `replaced:`, which gives the id that replaced it, or `none` and the reason.

## How it changes

Each prompt event is one commit, named by its kind, so that the log reads as the prompts' history:

```
add: HUD-STATUS-LINE 0.1.0
edit: HUD-STATUS-LINE 0.1.1
split: HUD-STATUS-LINE into HUD-GAUGES, HUD-RENDER
merge: HUD-RENDER into HUD-GAUGES
retire: HUD-RENDER (replaced by HUD-GAUGES)
```

A retired prompt stays in this folder and in the table above, marked `retired`. Git history keeps every version.

`python3 checks/check.py` checks every stamp against the table above, and `--selftest` plants a prompt with a bad stamp
and requires the check to catch it.
