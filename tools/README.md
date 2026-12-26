# Optional record inspector

For software versions, reminders and side-by-side installation, see the [update helper](../UPDATES.md#optional-helper-in-the-full-repository).

Use the [effectiveness report](TRANSFER.md) for private first-attempt counts or an offline 16-course teaching experiment.

For a private check before feedback or a 96-case benchmark, see [scientific review](QUALITY.md). No model, network or installation is required to validate a supplied result.

For authorized writes in one 0.4 course, see the [optional state engine](STATE.md). The inspector itself stays read-only.

With Python 3.9 or later, from the repository root, try the [fictional class](../tests/fixtures/course/PROFILE.md) first.

```sh
python3 tools/academy.py tests/fixtures/course
```

Expected output

```text
Session 4 (paused) | assessment due now
Review details withheld. Resume unfinished work first, otherwise offer the challenge.
```

For a vault course, run `python3 tools/academy.py ~/Academy/Courses/japanese` from the same directory. With no arguments it reads `.academy/`. Pass a folder explicitly to check a different private copy. A nonzero exit indicates missing or inconsistent structure. Keep terminal output private.

The inspector reads the checkpoint header and replays completed session files in order. It never writes a file or sends a request. Field names, punctuation, and numbers follow [the record format](../SPEC.md#records). Keep field values on one line. Put free-form notes after a separate `## Reflection` heading. The inspector does not judge the truth of evidence, assess teaching, reconcile free text or authorize file access. Review a dossier before sharing it with an agent. Never execute scripts from an untrusted course folder.

## Progress and readiness

Try these read-only commands on the public examples. For personal progress, substitute the course folder with the learner's permission.

```sh
python3 tools/academy.py --progress tests/fixtures/vault/Courses/feedback
python3 tools/academy.py --next tests/fixtures/vault/Courses/feedback
python3 tools/academy.py --mermaid examples/obsidian/Courses/design
python3 tools/academy.py --doctor tests/fixtures/course
```

- **Next** suggests a single next move. Unfinished work comes first. In 0.4, “consider now” asks the Mentor whether an assessment would add evidence. An outstanding test is a separate decision. Completed courses suppress review suggestions. A learner who opts into maintenance uses the same queue on return. The helper has no background tasks. To defer offers, use [Review holds](../SPEC.md#scheduling) in a 0.4 checkpoint. A free-text request in Next has no scheduling effect. For a held skill the tool preserves the original review date. During an unresolved check it hides clues even after graduation.
- **Progress** counts checklist items under `## Milestones` in PROFILE, shows the next action and cites the latest observed lesson, aid, evidence and review for each skill. It never converts the checklist into a grade.
- **Mermaid** prints a fenced flowchart in plan order. Copy it into a private Markdown note that supports Mermaid. The full checklist is the text equivalent. Only simple label characters survive and long labels are shortened. The output is a snapshot. If there are no steps, add a real milestone first.
- **Doctor** applies the same structural checks, then reports incomplete 0.3 or 0.4 pause fields, pending work marked ready, missing reflections and missing lesson-to-overview link markup in vault courses. Legacy pauses and legacy missing lesson structure get warnings. A record error exits with status 1. Warnings alone exit with 0. A 0.4 pause at evaluation (`Mode: evaluated`) or in later practice (`AfterExam: yes`) needs one `- Verdict: ...` line in Pending evidence. When upgrading an earlier draft, verify the original judgment and label it before resuming. Doctor checks its presence. It cannot verify the truth of a claim, infer the contents of a missing attempt, or check every Markdown destination. For index freshness run the separate vault check.

On a due or active assessment the summary and diagram omit instructional detail. Complete or explicitly defer the assessment in the conversation. The generated view stays neutral while the check is due. Original records remain readable. The fixture above has three older lessons without Reflection and a free-text pause, so expect four doctor warnings.

For a new 0.4 pause, put `- Open: 2` under Unfinished task when `After` is 1. The doctor flag checks that the two numbers differ by exactly one and that the closed count matches the lesson files. Older pauses can omit Open. If a number conflicts, verify the last closed lesson and the actual unfinished task before correcting the checkpoint. Reopening or repeating a close adds no lesson.

If a paused 0.4 practice checkpoint retains a `- Verdict:` but lacks `- AfterExam: yes`, verify the original assessment and subsequent practice before resuming. The doctor flags this mismatch and leaves the record untouched. Restore the marker only if the practice followed a completed evaluation.

For a check converted to practice, remove both markers after verifying the sequence and retain the outstanding check. The doctor rejects standalone `none`, `pending`, `n/a` and dash placeholders in place of a decision. A completed evaluation may still have a negative result. Preserve the actual finding when no criteria were met.

If completed sessions have passed the next decision point, `--doctor` warns that a later consideration is missing. This checks the recorded count only. Verify whether the decision happened. For active study, consider the need now if it was missed and use the actual count. Never backdate a decision, start a test or reactivate a course to remove a warning.

To verify changes to the protocol, use the standard library from the repository root.

```sh
python3 -m unittest discover -s tests -v
```

## Vault indexes

See the [vault guide](../OBSIDIAN.md). From the repository root, `python3 tools/vault.py new japanese Japanese` creates an empty 0.4 course in `~/Academy`. If the checkout already has an Academy folder, the tool requires an explicit destination. To keep using that vault, pass `--vault Academy` before each subcommand. Confirm the destination and permission to index the entire vault first. Use `refresh` after saving new records, or `check` to detect stale pages without changing anything. To validate the fictional vault, run `python3 tools/vault.py --vault examples/obsidian check`.

## Evidence history and heatmap

```sh
python3 -B tools/academy.py --history tests/fixtures/vault/Courses/feedback
python3 -B tools/academy.py --heatmap tests/fixtures/vault/Courses/feedback
```

History lists each recorded skill block in order with the assessment or practice phase, evidence level, highest aid and observation. Earlier revisions summarized only in Reflection require the original authorized note. The heatmap uses one row per stable skill and one column per session. A cell such as `I/A` preserves an independent evaluation and subsequent assisted practice. A missing observation (`?`) differs from no entry (`-`). Neither changes a demonstrated result. Both views withhold details during an outstanding or uncertain assessment. Keep reports private and honor grading preferences.

## Preview a card collection

```sh
python3 -B tools/cards.py incoming.jsonl --against current.jsonl
```

Use only approved [Academy Native](../skills/review/cards.md#plain-text-interchange) paths. Omit `--against` to check one collection. The preview validates the eight formats, required text fields, optional source and unique keys. It counts identical repeats. Conflicting IDs, identical fronts under another ID, invalid input or an ambiguous current collection require review and exit with status 1. No card is installed, overwritten or printed. A structurally valid line still needs the Mentor to verify its answer, source, course mapping, privacy and possible semantic duplicates.

## Test a teaching decision

Use the [capability benchmark](../tests/cases/README.md) to check coverage, prepare plain learner prompts or count reviewer decisions. The default `check` runs offline and makes no model calls.

Use `context --group teach` to prepare a fixed tutor brief for that collection, `lessons` to export the [multi-turn scenarios](../tests/lessons/README.md), and `score --reviews a.jsonl --peer b.jsonl` to compare independent reviews of the same capability replies. None of these commands send data or require a key.

## Check a generated interactive explanation

Run the offline quality gate before showing a coded experience.

```sh
python3 tools/interactive_quality.py examples/interactive/ownership.html
```

It checks local resources, no dynamic execution or network calls, reversible controls, text state, reduced motion, learner prediction, a before/after snapshot, multiple trace states, visible code-to-state updates and JavaScript syntax. It cannot prove browser layout, animation timing, contrast at every zoom level or teaching quality. Keep those checks separate and disclose when they were not observed.

## Build the Markdown starter

Run `python3 tools/build_starter.py /path/to/academy-starter.zip` from the full checkout. The command accepts a new file only, packages an explicit set of teaching files and validates the result with the installer's checks. For an unpublished preview add `--link-tag v0.5.0` to keep optional external links on the last published release. Build again without that override for publication. Test the extracted folder as a new workspace.

### Learning trials

Maintainers can run [fresh return scenarios and isolated practice trials](../docs/TESTING.md#fresh-chats-and-delayed-evidence) with `benchmark.py return` and [study.py](study.py). Both work offline. For learner records, [state status](STATE.md#next-turn) suggests the next action. The [effectiveness report](TRANSFER.md#reading-the-intervals) shows comparable observation intervals separately.
