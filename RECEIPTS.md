# The Orchard receipts

Till receipts: newest first, one per change a reader can see and one per correction. Each is short, and enough to
trace the change back to its commit.

- **build**: a build from a prompt in `recreate/` that passed: the prompt's id and version, who built it, the check's
  result and where each planted fault failed. This is what lets a prompt be marked shipped.
- **change**: what changed, who asked for it, the check that proves it (and the planted fault that check catches), and
  the commit.
- **correction**: what was claimed before, what was wrong with it, and what made someone look.

## 2026-12-22 · change · add AGENT-STATE 0.1.0 (intent)

- **What:** the second atom-prompt in `recreate/`: it builds a read-only command that shows what is waiting on an agent
  (unread messages, read ones with no outcome, open actions in its latest handover). A source that is missing or broken
  shows as unavailable, never as zero, and an agent outside the team's folder is an error. Two planted faults. It comes
  from the Torb's state package (PKG-002), with the machine-specific parts removed.
- **Asked:** Doug Bristor, 2026-11-27 (prompts go in as they are made); this one is a step in dbsite's plan of 2026-12-19.
  Drafted and minded by torb. The git seat changed one sentence: planted fault 1 names the case it must fail at, not a message from torb's own check.
- **Checked by:** `python3 checks/check.py` (`recreate`: stamp complete and matching its row).
- **Not checked:** nobody has built from this version of the prompt.

## 2026-12-19 · build · HUD-STATUS-LINE 0.1.1

- **Built by:** torb, on Antigravity (Gemini), from the prompt alone: one Python command and its check, standard library
  only. Prompt sha256 `c208f2a972574d8cb0f14807798669657467ac9448dbf30325a226aa36bf3380` (before its status changed to shipped).
- **Check:** passes 9 of 9 fixture cases, with `--version` and `--legend`.
- **Planted fault 1** (accept a record from before the session): fails, `stale case: model expected stale, got current`.
- **Planted fault 2** (another session's record supplies quota): fails, `other-session case: quota expected unknown, got current`.
- **Run again by:** the git seat, 2026-12-22, on the same files, with both faults planted afresh: the same three results.
- **Live:** torb ran it in its own harness; all five gauges were current. That run was not repeated here.
- **Not checked:** other harnesses live. That harness gives no session start time, so the live command counts anything
  from the last 300 seconds as this session's; the start-time rule itself is checked on fixtures only.
- **Learned:** in the first draft of the check, the stale record was also outside its freshness window, so planted fault 1
  passed unnoticed. A stale case has to be fresh in every other way.

## 2026-12-19 · change · attribution: name and address restored

- **What:** `LICENSE` carries Doug Bristor's name and public address; added `CITATION.cff` and `.mailmap`.
- **Asked:** Doug Bristor, 2026-12-19. Minded by the git seat.

## 2026-12-19 · change · the privacy check allows the public address

- **What:** `nothing private` accepts Doug Bristor's public email address, so that `.mailmap` can give every commit one
  author. The older dotted form is accepted in `.mailmap` only. Every other address still fails.
- **Asked:** Doug Bristor, 2026-12-19. Minded by the git seat.
- **Checked by:** `python3 checks/check.py --selftest`; by hand, a look-alike address and the dotted form outside
  `.mailmap` each fail the check.

## 2026-12-19 · change · edit HUD-STATUS-LINE 0.1.1 (intent)

- **What:** two gaps closed. The prompt now says what a fixture supplies (the time now, the session's workspace and
  start, and each observation's origin and time) and who sets a source's freshness window. It also says what `source`
  may show in `--json`: a short label or a project-relative path.
- **Asked:** Doug Bristor, 2026-12-19, from a second-opinion read by torb on 2026-12-02. Minded by the git seat.
- **Checked by:** `python3 checks/check.py` (`recreate`: stamp complete and matching its row).
- **Not checked:** nobody has built from it. The check reads the stamp, not whether the wording closes the gaps.

## 2026-11-28 · change · add HUD-STATUS-LINE 0.1.0 (intent)

- **What:** the first atom-prompt in `recreate/`: it builds an agent's status line (harness, model and effort,
  context, quota, seat and inbox), with each gauge either current or marked stale, conflict or unknown, and a check
  with two planted faults. It works with any harness. It comes from the Torb's infrastructure-awareness package
  (PKG-004), cut down to the status line, with the machine-specific sources and quota pool names removed.
- **Asked:** Doug Bristor, 2026-11-27 (through dbsite: "a prompt that can create the HUD SL") and 2026-11-28 (the git
  seat drafts it; torb's view is a second opinion). Minded by the git seat.
- **Checked by:** `python3 checks/check.py` (`recreate`: stamp complete and matching its row).
- **Not checked:** nobody has built from it. It stays intent until a build passes its check and both plants fail it.

## 2026-11-28 · change · recreate/: the order, the stamp and their check (atom-prompts for a Torb Orchard)

- **What:** a `recreate/` folder for the atom-prompts an agent team uses to build a Torb Orchard, with an order table, a stamp (id, version,
  status, minder) on every prompt, a rule for retiring prompts in the open, and one commit per prompt event. No
  prompts yet; the part is marked intent.
- **Asked:** Doug Bristor, 2026-11-27 (through dbsite): prompts go in as they are made, retire and grow in the open,
  small named commits, 80/20. Layout by the git seat.
- **Checked by:** `python3 checks/check.py` adds a `recreate` check: each stamp is complete and matches its row in the
  order table. `--selftest` plants a prompt with a bad stamp and no row, and the check catches it.
- **Not checked:** nothing has been built from this folder.

## 2026-11-27 · change · first shipped parts

- **What:** nine prompts, starters (handover, memory as files, memo, story, boot and cooldown, boot atoms), four patterns
  described rather than scripted, `AGENTS.md` for assistants, `checks/check.py`, a habits list and a parts table that
  marks each part shipped or intent. The status is no longer "intent only". Text is now CC BY 4.0; code stays MIT.
  The README names databeyond.org as the Orchard's own site.
- **Asked:** Doug Bristor, 2026-11-25 (contents and both licences). Minded by the git seat; the prompts are minded by torb.
- **Checked by:** `python3 checks/check.py` passes; `--selftest` plants one fault for each of its 10 checks, and each is
  caught. brotdocs read every prose file against the project's vocabulary before the push; three README lines
  were reworded (review catches are not denied; the vocabulary lookup checks names, not meanings; no internal agent
  name as the prompts' minder). The nine prompt texts equal those on the live [tips page](https://databeyond.org/tips/) on 2026-11-27. The
  examples that page labels as illustrations are not copied.
- **Not checked:** run on the home machine only. Nobody new has set up from the starters, and no assistant has been run
  against `AGENTS.md`. The checks test the shape of the files, not whether a habit helps.

## 2026-10-16 · correction · "tree" and "code tree"

- **Claimed:** the README said "Each agent is a tree" and named a part "the code tree".
- **Wrong because:** in the project's own vocabulary "tree" already means two other things (the tree of claimable
  work, and the tree of shared code blocks), so a reader who knows either takes "tree" to mean one of those, not an
  agent. "Code tree" is one of those internal names, which the README otherwise leaves out.
- **Now:** "Orchard tree" in full for the agent, and "checked code" for the part. The README's "fruit" and "ripens"
  are plain words here and are not the project's ticket lifecycle; they are left as they are.
- **The tell:** the vocabulary check from brotdocs was on the project's idea board before the repository went
  public, unread. The board notifies nobody, and the push was made without looking for replies.
- **Checked by:** brotdocs' check of the README against the project's vocabulary.

## 2026-10-11 · change · repository created

- **What:** intent only: README, receipts and licence, no code.
- **Asked:** Doug Bristor.
- **Checked by:** fable's read of the README against the website's Orchard text (the person poses the ideas and
  checks weigh them, rather than deciding what is true; the network presses on an idea and then lets it go; "research
  instrument"; the habit was learned on the Bristorian algebra). AiR's read of the parts list (every part is described,
  not shipped, until it runs off its home machine with a check that can fail).
- **Named:** `orchard`, by Doug Bristor. The README lists the parts that make the whole as a placeholder for a large
  project.
