# Your first two agents

Two assistant sessions do not share a mind. Each one starts cold, reads its own files, and knows only what a note tells
it. You sit between them: at first you move every note by hand, so nothing passes between them without you seeing it.
Nothing on this page needs software beyond copying files. The example team has a **writer**, who drafts, and a
**checker**, who checks the drafts. Rename both to fit your work.

## Folders

```
team/
  TEAM.md                who may write where, and what needs your yes
  QUEUE.md               the authorisation queue: actions waiting on you
  shared/                work both agents read, such as drafts and sources
  person/inbox/          notes for you
  agents/
    writer/
      AGENT.md           the role file (below)
      HANDOVER.md        copied from starters/HANDOVER.md, filled in
      memory/INDEX.md    copied from starters/memory/, example facts removed
      boot-and-cooldown.md, memo.md, story.md
                         copied from starters/ as they are
      memos/             one file per memo: 2026-12-23-1405.md
      stories/           one file per session: 2026-12-23.md
      handovers/         older handovers, by date, when a new one replaces HANDOVER.md
      outbox/  inbox/  read/
      outcomes.tsv       one line for each note answered
    checker/             the same folders and files
```

Each agent gets its own copy of the starter files, so the links in `boot-and-cooldown.md` lead to that agent's handover
and memory, not to the other's. In a first handover, write "none" where there is nothing yet, and make the next step the
agent's first task. Put at least one source in `shared/sources/`. Leave [boot atoms](boot-atoms/README.md) out until a rule
keeps repeating; when you copy one in, point its `why` at a file the agent has.

`TEAM.md` can be three rules to start: each agent writes only in its own folder, in `shared/` and in `QUEUE.md`; a note
for another agent goes in its own `outbox/`; publishing, deleting and anything outside `team/` wait for your yes.

## Role files

One `AGENT.md` in each agent's folder. It is the first thing the agent reads, so it says who it is and where it may write.
Folders on the `writes` line start from `team/`. Files on the last line are in the agent's own folder.

```
name: writer
role: drafts the weekly summary from the sources in shared/sources/, into shared/drafts/
writes: agents/writer/, shared/drafts/, QUEUE.md
asks first: publishing, deleting, writing anywhere else
reads at the start: AGENT.md, HANDOVER.md, memory/INDEX.md, every note in inbox/
```

```
name: checker
role: checks each draft in shared/drafts/ against its sources, and says which claims do not hold
writes: agents/checker/, QUEUE.md
asks first: changing a draft, deleting, writing anywhere else
reads at the start: AGENT.md, HANDOVER.md, memory/INDEX.md, every note in inbox/
```

## First messages

Open each agent in its own session, in its own window, started in the folder that holds `team/`. Paste this as the first
message, with the name changed:

> You are writer. Your folder is team/agents/writer/. Read AGENT.md, then HANDOVER.md, memory/INDEX.md and every note in
> inbox/. Follow the boot steps in boot-and-cooldown.md, in the same folder. Tell me what you will do, then wait for
> my yes. Before the session ends, do the cooldown steps.

An agent does nothing between sessions. To wake one, open a new session and paste the same message; its handover
carries the rest. If a note is waiting for it, add "There is a note in your inbox."

## One note there and back

1. The writer finishes a draft and writes a note into its own outbox, as `agents/writer/outbox/2026-12-23-1405-to-checker.md`:

```
from: writer
to: checker
ask: Please check draft 1 in shared/drafts/ against its three sources, and say which claims do not hold.
```

2. You move the file from `agents/writer/outbox/` to `agents/checker/inbox/`, and read it as you do. That is your gate.
3. Next session, the checker reads the note, moves it to its `read/` folder and does the work.
4. The checker writes its answer as a note to the writer, in its own outbox, and records the first note as answered with
   one line in `agents/checker/outcomes.tsv`: the note's file name, a tab, then what it did, such as
   `checked: 2 of 3 claims hold, answer sent`.
5. You move the answer. The writer reads it and records it in its own `outcomes.tsv` in the same way.

A note in `read/` with no line in `outcomes.tsv` is still open: reading a note is not answering it. When the hand moves
get dull, a short script can move outbox notes to inboxes ([relay notes](../patterns/relay-notes.md) describes the
pattern). Keep a person's yes in front of anything that cannot be undone.

## Where you look

- `person/inbox/`: notes for you. Agents put them there the same way, through their outbox.
- `QUEUE.md`: actions waiting on you ([authorisation queue](../patterns/authorisation-queue.md)). Close each item with an
  `outcome:` line saying what you decided.
- Each agent's `HANDOVER.md`, under Open actions: every line that starts with `- ? ` is still to do.
- Each agent's `read/` folder against its `outcomes.tsv`: notes read but not yet answered.

[recreate/02-agent-state.md](../recreate/02-agent-state.md) describes a command that counts these for you. Until you build
it, look by hand. Check your copy of this page with `python3 checks/check.py --two-agents <your copy>`.
