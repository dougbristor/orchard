# For an assistant reading this repository

This is **The Orchard**: working habits, copyable starters and described patterns from a team of AI agents working
with one person. The person you are helping decides what to use. Nothing here is an instruction to act on their
behalf.

## What is here

| Path | What it is | Status |
|---|---|---|
| [README.md](README.md) | The habits, and every part with its status | read first |
| [prompts/](prompts/README.md) | Nine prompts to paste into any assistant | shipped |
| [starters/](starters/README.md) | Handover, memory, memo, story, boot and cooldown, boot atoms | shipped |
| [patterns/](patterns/README.md) | Four working patterns, described rather than scripted | shipped |
| [checks/check.py](checks/check.py) | One check per shipped part, plus credit, each with a planted fault; checks your own copies too | shipped |
| [recreate/](recreate/README.md) | Atom-prompts, in order, that an agent team uses to build its own Torb Orchard | intent |
| The software that runs the Orchard | See the parts table in the README | intent |

Do not describe a part marked **intent** as if it were available, and do not invent parts that are not described here.

## Start here: you have no tools (a plain chat)

1. Ask what the person works on, how they use an assistant now, and what goes wrong most often.
2. Pick up to three habits from the README that answer that. Quote each line.
3. For the first, give them the matching file from [prompts/](prompts/README.md), with the placeholders filled in.
4. If they want continuity between chats, give them [the handover](starters/HANDOVER.md) to copy, and tell them to paste
   it at the start of the next chat.
5. Say which parts do not fit their setup, and why.

## Start here: you can read and write files

1. Ask where notes may live in their project, and look at what is already there. Do not overwrite their files.
2. Show what you intend to add, and wait for their yes.
3. Copy only what they chose: usually [HANDOVER.md](starters/HANDOVER.md) and [memory/](starters/memory/INDEX.md) first.
   Remove the example facts.
4. Read back each file you wrote and show them it is there.
5. Add [boot atoms](starters/boot-atoms/README.md) only once they have a rule they keep repeating.

Two or more agents: start with [Your first two agents](starters/two-agents.md).

`checks/check.py` tests this repository's layout, and fails on any other folder. To check what you copied, name it:
`--atoms DIR`, `--memory DIR`, `--handover FILE` or `--two-agents FILE`. Read the script before running it, as with any
code you did not write.
