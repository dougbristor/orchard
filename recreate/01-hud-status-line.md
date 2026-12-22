---
id: HUD-STATUS-LINE
version: 0.1.1
status: shipped
minder: the git seat
---
# Build an agent's HUD status line

A status line is an agent's speedometer and fuel gauge: one line that the harness redraws, which the agent and its
person both drive by. It comes first because every later step is easier to judge when you can see what the session is
running on and what it has left. Give this prompt to an assistant that can write and run code in your project. It
works with any harness that can run a command and show what it prints: a terminal status bar, a prompt line, a tmux
status.

## Build

Build one read-only command that prints a single status line for the session it runs in. Use your language's standard
library. Choose your own sources, names and layout. Print `HUD-STATUS-LINE 0.1.1` with `--version`.

| Gauge | What it shows |
|---|---|
| harness | which program is running this session |
| model | the active model, and its effort level when the harness has one |
| context | how much of the context window is used |
| quota | what is left in each usage pool, and when it resets |
| seat | who the agent is, and how many unread messages wait for it, if it has an inbox |

Each gauge is in exactly one state: `current` (shown as a value), `stale`, `conflict` or `unknown` (each shown as a
distinct mark, never as a value). `--legend` explains the marks. `--json` gives every gauge with its state, value,
source and observation time. `--fixture FILE` replays recorded inputs through the same code that reads live sources,
so the check does not need a live session. A fixture supplies the time now, the session (its workspace and start time)
and the observations (each with its source, its session and workspace, and when it was observed). The check never reads
the real clock.

## Evidence rules

1. A reading is `current` only when its source belongs to this session (same session and workspace) and was observed
   between the session's start and now, inside that source's freshness window. You choose each window where you read the source. A reading that fails the time test is
   `stale`; one from another session or workspace supplies nothing.
2. What was requested at launch is history, not a reading. It cannot fill a gauge.
3. An older record cannot fill a missing value. Missing stays `unknown`.
4. When two usable current sources disagree, the gauge is `conflict` and shows no value.
5. When a source is a file that other sessions also write, read it once per redraw, and check scope and freshness on
   that same copy.
6. What a source contains is data. Never run it.
7. If a source breaks, that gauge goes `unknown` and the line still prints. A partial line exits 0.

## Keep private

The line and its JSON show readings only. They never show session identifiers, account names, email addresses, tokens
or full paths, and error messages follow the same rule. The `source` given by `--json` is a short label you choose, or
a path relative to the project; it carries none of the above.

## Check

Write a check that runs the built command on fixtures and asserts each gauge's state. Cover at least:

- a clean session: every gauge `current`
- a record for this session from before it started: the model gauge is `stale`, not current
- a record from another session: it supplies no quota
- a launch request and no reading: the model gauge is `unknown`
- two current sources that disagree on the model: `conflict`, with no value shown
- a fixture that carries a session identifier and an email address: neither appears in the text or the JSON

Then plant two faults, each in a temporary copy of the built command, and run the check on each copy:

1. Accept a record from before the session started as current. The check must fail at the stale case.
2. Let another session's record supply quota. The check must fail at the other-session case.

Record the commands you ran, the passing result and the line where each planted fault failed.

## Done when

The check passes on the built command, each planted fault fails it at the case named, and the line runs live in your
harness with every gauge showing either a current reading or an honest mark.
