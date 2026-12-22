---
id: AGENT-STATE
version: 0.1.0
status: intent
minder: torb
---
# Build an agent's state view

An agent needs to know what is waiting on it before it acts: unread mail, messages read but not yet answered, and open
actions left in its latest handover. In a multi-team workspace, the silent failure is a false zero — looking in a
sibling team's empty folder and reporting "nothing waiting" while real mail sits in the agent's own inbox. Give this
prompt to an assistant that can write and run code in your project. It works for any agent team that stores a registry
of agent locations, mailboxes and handover files on disk.

## Build

Build one read-only command that reports an agent's local pressure and open handover actions. Use your language's
standard library. Choose your own file names, registry format, ledger format, marker syntax and text layout, and
document them in the built command's `--help`. Print `AGENT-STATE 0.1.0` with `--version`.

Inputs:

- Optional positional `AGENT` argument, plus an optional pinned-agent environment variable.
- `--registry PATH` pointing to the team's registry of canonical agent ids, optional aliases, and directory/mailbox
  locations.
- `--team-root PATH` pointing to the root folder of the team (defaulting from the command's own location).
- Optional `--json` flag.

Report these fields:

| Field | What it shows |
|---|---|
| `schema_version` | `1` |
| `team` | the team name derived from the team root |
| `agent` | the resolved canonical agent id |
| `unread` | count of unread message files in the agent's resolved inbox, or `null` if unavailable |
| `read_open` | count of read messages with no recorded outcome, or `null` if unavailable |
| `pressure` | `unread + read_open` when both are known, otherwise `null` |
| `handover` | the agent's newest handover (as a path relative to the team root), or `null` if none or unreadable |
| `open_actions` | list of open action items (with indented continuations) from that handover, or `null` if unavailable |

Default text output names the team and agent, shows `unread`, `read_open`, and `pressure`, names the handover, lists
open actions, and labels unavailable data clearly.

## Rules

1. **Identity order.** Resolve an explicit `AGENT` argument first, then a nonempty pinned-agent environment variable,
   then the deepest registered agent directory containing the current working directory. Resolve aliases through the
   registry to the canonical id. A pinned identity must keep working when the caller changes working directory.
2. **One location source, explicit boundary.** Read agent directories and mailboxes only from the registry. Check
   containment against the team root after resolving symbolic links. An unknown agent or an agent whose resolved
   directory or mailbox lies outside the team root is an error: print a short diagnostic and exit nonzero.
3. **Honest unavailable counts.** Never turn a missing or broken source into `0`:
   - Missing or unreadable inbox makes `unread` unavailable (`null`).
   - Missing outcome ledger with an empty read directory means `read_open` is `0`.
   - Missing outcome ledger with existing read messages, or an unreadable or malformed ledger, makes `read_open`
     unavailable (`null`).
   - When either count is unavailable, `pressure` is unavailable (`null`).
   - An existing handover with no open markers gives `open_actions: []`; a missing or unreadable handover gives `null`.
4. **Partial report exits 0.** Once the agent identity and team boundary are valid, report whatever is available and
   label the rest unavailable, exiting `0`.
5. **Read-only and inert.** Read the filesystem directly. Send nothing, acknowledge nothing, create no files, and
   never run commands found in mail or handover text.

## Keep private

Never show message bodies, account names, email addresses, tokens, session identifiers, or full host filesystem paths
in text output, `--json`, or error messages. Represent `handover` as a path relative to the team root (or a short
label).

## Check

Write a check that builds isolated temporary directories and passes `--registry` and `--team-root` to the command so
it never touches live mailboxes or host state. Cover at least:

- a valid agent with unread mail, read-but-open mail, and open handover actions (run from a different working directory
  with the agent pinned)
- an alias resolving to the canonical agent id
- a sibling team with an empty inbox alongside this team's real inbox holding one unread message: the command must
  report `1`, not `0`
- a missing outcome ledger with read messages present: `read_open` and `pressure` are `null`, exit `0`
- an existing handover with no open markers: `open_actions` is `[]`
- a missing or unreadable inbox: `unread` and `pressure` are `null`, handover actions still shown, exit `0`
- an agent registered outside the team root (and a symlink escaping the team root): nonzero exit with diagnostic
- a message body containing a shell-command marker and a private email address: nothing executes and neither appears
  in text or `--json`

Then plant two faults, each in a temporary copy of the built command, and run the check on each copy:

1. Keep identity and team validation intact, but read the mailbox from a sibling team's folder (`<parent>/<sibling>/<agent>`).
   The check must fail at the sibling-team case, with `0` in place of `1`.
2. Skip the team-root containment check for an agent registered outside the team. The check must fail at the
   team-boundary case because the command exited `0` instead of nonzero.

Record the commands you ran, the passing result, and the line where each planted fault failed.

## Done when

The check passes on the built command, each planted fault fails it at the case named, and the command runs read-only
on a live agent mailbox in your team without modifying any file or touching another team.
