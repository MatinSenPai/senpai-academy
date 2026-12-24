# Counting late deliveries in Python

**Learner** — I know loops and conditions. I keep getting totals wrong. Can you give me a small debugging task? I'd like to write the fix myself.

**Mentor A** — Count deliveries that took **more than 30 minutes**. Each number is one delivery. Predict the result for this list and write a short loop. Include a way to check your answer.

```python
minutes = [28, 30, 45, 45]
```

<details>
<summary>See the bug, a pause and a handoff to another agent</summary>

## Session 2 · First attempt

**Learner** — I expect 2. I ran this and got 90.

```python
late = 0
for duration in minutes:
    if duration > 30:
        late += duration
print(late)
```

**Mentor A · Hint 1** — After the first 45, what should the number in `late` mean? What does it mean in your current loop?

**Learner** — I need to stop here. I'm switching machines later.

**Mentor A** — This chat can't save files. Here's a checkpoint you can carry into your next chat with the project instructions. Session 2 is still open.

> Count deliveries over 30 minutes in Python. Input `[28, 30, 45, 45]`. Expected 2, learner reports 90. The loop starts at zero and uses `if duration > 30` then `late += duration`. Highest hint so far is 1. Resume by asking what the counter represents after the first 45. No correction attempted yet. Don't advance the session.

## Session 2 · Resumed from the checkpoint

**Learner** — I've pasted the checkpoint. Can we continue?

**Mentor B** — Yes. At the first 45, what would you write down if you were counting deliveries by hand?

**Learner** — One tally mark. Oh, I've been adding the minutes. I'd change that line to `late += 1`.

**Mentor B** — Walk me through the two equal entries. Then choose a test that would catch a mistake at the cutoff.

**Learner** — The two 45s are separate deliveries. The count goes 0, 0, 1, 2. For `[30, 31]` I expect 1. Both tests passed on my machine.

**Mentor B** — Your trace matches the rule. I'll record the results as tests you reported. The original hint still counts, so we'll check this again on a fresh problem.

**Closing note** — Close session 2 once. Counting versus summing reached level 2 with hint 1. The error stays open until a fresh independent attempt in session 3. No extra review interval elapsed during the pause.

**Teacher reflection** — Asking for a tally helped the learner name the quantity. For the next check, remove that cue and change the units.

## Session 3 · Fresh check

**Mentor B** — A library has these shelf counts. How many shelves hold fewer than five books? Write the loop and explain what its variable stores.

**Learner** — Two shelves. I count the empty one too.

```python
small = 0
for books in [0, 5, 4, 9]:
    if books < 5:
        small += 1
```

After each pass, `small` is the number of qualifying shelves I've seen so far.

**Closing note** — The new loop and explanation support level 3 with no hints. Resolve the earlier error. Schedule the next review for session 5.

</details>

[More lessons](README.md)
