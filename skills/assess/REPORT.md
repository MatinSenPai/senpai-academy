# Explain a result and decide what to revisit

## Read the results

Check the [assessment state](../../SPEC.md#scheduling) first. While a check is due, active or awaiting judgment, keep progress views and exports neutral. Preserve any completed verdict for later discussion. Use authorized evidence only. Honor hidden grades in every view, including legends, raw totals and comparisons.

After evaluation start with a short summary of what the response demonstrated, a gap or uncertainty and one next action. Label the review and limits. Offer detail on request. For a question review, connect the criterion to the observed choice, its effect and the evidence needed next.

> Q2 required an exact deadline. “Soon” signals urgency but gives the reader no cutoff. In a fresh message, name a deadline two readers would interpret the same way.

## Compare evidence

Choose the view that answers the learner's question. Use the [attempt timeline](EVIDENCE.md#trace-the-evidence) for history and the evidence behind each claim.

| Request | What to return |
| --- | --- |
| Trend or comparison | Group the same skill and criterion by comparable task difficulty, format, time and aids. Show sample sizes and observed change where permitted. With hidden grades describe the change in words. Separate prompted work, unfinished tasks and changed conditions. Name small samples and gaps. If nothing matches, explain why and offer a comparable probe. |
| Skill heatmap | Give a text key and one label per skill with a short basis. For example, **independent** reading with reasons, **assisted** writing after a prompt, **unknown** listening without audio. Distinguish an observed miss from unknown. Add any open blocker and relevant session. Color alone is insufficient. |
| Confidence | Pair the learner's own predictions with observed outcomes on the same decisions. Show repeated overestimates or underestimates with examples. If predictions are absent, leave confidence unknown. Test a mismatch with a contrasting fresh case. Keep grades unchanged. |

For example, one successful independent summary in three followed by two in three suggests improvement on that criterion. Two additional coached summaries belong in a separate group. Sparse observations cannot establish what caused the change.

With permission, `python3 tools/academy.py --heatmap COURSE` in the [inspector](../../tools/README.md) summarizes recorded skills. Use the agreed goal to identify any unobserved skill separately. Neither a missing row nor a blank response establishes failure.

## Plan one change

Choose the highest-impact fix supported by evidence and feasible in the available time. Give one action, its observable success criterion and when to check it independently. For a five-minute problem with graph scales, ask the learner to choose a scale that fits the full range and keeps nearby readings distinguishable. Use different data for the next unassisted check. Seek approval for changes to the course plan.

## Periodic reports and exports

- For a weekly or monthly report, confirm the requested period if ambiguous. Use only dated, authorized observations in that window. Disclose missing coverage. Summarize the change, outstanding gap and next priority. A one-off report ends there. Recurrence needs an explicit schedule, supported host and permission.
- For an export, establish audience and fields. Preview in chat. Strip identifiers, paths, private links, raw work, teacher hypotheses and hidden grades unless individually appropriate and authorized. Preserve evidence limits. Keep hidden grades out of totals, labels and metadata. Obtain separate approval for writing a file and for sending or publishing the exact content to a destination. A preview grants neither.

## Reassess the gap

1. **Check the original decision.** If the learner appeals or the teacher suspects a defect, [verify and propagate the correction](../correction/SKILL.md) before relying on the result. Never require a new attempt to repair a teacher mistake.
2. **Isolate the missed criterion.** Preserve valid unaffected results. Identify a plausible cause and offer one focused [practice task](../practice/SKILL.md). If a poster has adequate contrast but an unreadable label, vary the label size at the intended viewing distance. Check whether a reader can identify it. Mark the assistance delivered.
3. **Check readiness.** Ask for the key decision and reason without the model. Repeating a worked answer leaves independence uncertain. Offer another focused practice step if needed. Let the learner choose whether to try now, defer or continue practicing. Readiness advice grants no pass.
4. **Agree on a fresh retake.** Target only unresolved criteria unless the goal requires integrated performance. Use a [validated variant](DESIGN.md#build-and-check-items) with equivalent demands, time and tools. Agree on any changes and label limits to comparison. Assign a new attempt ID. Protect it through evaluation under the [same assessment rules](SKILL.md#steps).
5. **Explain recovery.** Show the earlier observation, assisted repair and fresh outcome, citing the decision that changed. Identify what is now supported and what remains open. Resolve an open error only with relevant independent evidence. Keep earlier attempts in history and base the current judgment on [all valid evidence](EVIDENCE.md#resolve-conflicts).
