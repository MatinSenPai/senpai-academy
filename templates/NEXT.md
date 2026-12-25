# Course checkpoint

- After: 0
- State: ready
- Next: [one action for session 1]

## Protocol

- Format: 0.4
- Cadence: 4
- Considered: 0
- Check: none

## Review queue

[List each skill with its ID, current rating, last observation, review interval, due session and open error. Include items not reviewed today and the next decision about whether a test is useful. A deferred test remains Check: due until completed or explicitly cancelled. Keep solutions and instructional clues out of the active challenge view.]

## Teaching notes

[For each active role, carry forward an observation, a tentative interpretation, the next change to try and a way to test it. Include a short takeaway useful to other roles.]

## Pause instructions

[Remove this entire section when using the template. For an agreed deferral, add a separate ## Review holds section with one line per hold, e.g. - return: * for vacation or - YYYY-MM-DD: skill-id for the first eligible local date. Preserve existing dates and review history. See SPEC.md for details. For a pause, change State, set Next to the pending decision and copy the following sections out of the fence. Put them before the review queue. On pausing at Mode evaluated, keep one - Verdict: actual decision line under Pending evidence. If practice follows the evaluation, use Mode practice, add - AfterExam: yes to Unfinished task and preserve that same verdict. Replace the example with the actual evaluation. Never infer a missing verdict. Remove those sections once the session closes.]

```md
## Unfinished task

- Open: [number of completed sessions plus one, in ASCII digits]
- Mode: [practice, assessment or evaluated]
- Aids: [permitted aids and what was used, including any visual aid]
- Task: [current attempt ID and exact pending prompt]
- Criterion: [observable check]
- Hint: [highest help for this attempt, 0 to 6]
- Move: [last response or no attempt yet, evaluation status and any pending offer or last visible step]

## Pending evidence

[One short entry per earlier attempt in this open session. Include attempt ID, stable skill, task, criterion, response or missing evidence, allowed and used aids, highest hint, outcome, assessment stage and any verdict. Keep the review dates unchanged.]
```
