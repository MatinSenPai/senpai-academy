# Optional scientific review tools

The [teaching procedure](../teaching/QUALITY.md) works in chat and Markdown. These commands use the Python 3.9+ standard library. They read their supplied inputs, make no network requests and install nothing. Only use authorized evidence. Never run learner code or paste private work into an external judge by default.

## Check a draft locally

First compare the original question and submission with a separate calculation, counterexample or source. Cover the old grade while doing this. Then compare with the earlier verdict. Keep the exercise, previous feedback, granted permissions and active assessment boundary intact.

Feed a single JSON object to `python3 -B tools/quality.py` on standard input. Example using fictional data

```json
{
  "question": "Give the perimeter and area of a square of side 3 m.",
  "answer": "12 m and 12 square metres",
  "target": "task",
  "basis": "12 square metres",
  "rubric": ["perimeter", "area"],
  "parts": [
    {"criterion":"perimeter","test":"Four sides of three metres","value":"12","reference":"12","status":"yes"},
    {"criterion":"area","test":"Three rows of three square metres","value":"12","reference":"9","status":"no"}
  ],
  "independent": "partial",
  "prior": "yes",
  "reply": "I accepted both numbers earlier. The perimeter is correct. The area is 9 square metres because 3 × 3 = 9."
}
```

The result is partial with action correct. The checker returns a nonzero exit on a structural conflict. Do not send a rejected draft to the learner. Recheck the original evidence. Never change a judgment just to make validation pass.

- **basis** is one literal span in the original question or answer. A substring match cannot prove its relevance.
- **target** is task by default. Use actual for the truth of an event or quantity and entailment for what follows from supplied evidence.
- **rubric** optionally supplies the original, separately credited criterion names. Copy them from the agreed task before drafting feedback. The checker rejects renamed, omitted or added parts. It cannot tell whether the name is being interpreted correctly.
- **parts** gives a distinct criterion, short test and status for each independently credited part. Yes means the submission met the criterion, no means it failed, and unknown means insufficient evidence. Mixed yes and other findings give partial. Without any yes, one demonstrated failure gives no, otherwise unknown. Preserve uncertainty per part. These labels do not replace weighted scores or critical mastery requirements.
- **value and reference** are an optional pair of exact integer, decimal or fraction strings in the same units. The checker compares their values. It cannot derive the reference from prose. Omit the pair for approximations or different units. Never enter executable expressions.
- **verdict** may be supplied instead of parts for an existing single judgment. When supplied with parts it must agree. **prior** is the original public grade. **action** is keep or correct and must agree if supplied. Recheck the explanation even if the grade stands.
- **independent** is the private first check, distinct from the original public grade. A disagreement requires a specific reconciliation in plain text. An unknown actual fact cannot be promoted or failed on the same record. Review any new evidence separately. This tool cannot check the reasoning in the reconciliation or the truth of the reply. Never interpret consistent as scientifically verified.
- An optional [state engine](STATE.md) review validates before saving. Keep the review object out of public notes and assessment views. A correction to an existing record follows [Correction](../skills/correction/SKILL.md) with separate permission. The checker never rewrites historical records.

## Keep the evidence scope fixed

For writing with separate commentary, agree on the scope **before** grading. The default is the entire submission. Require a detail inside a particular text only when the task says so. For example, a learner explaining a choice of words after a quotation can meet “with reasons”. An email that must include a reason for cancelling must itself contain that reason.

The optional checker accepts a mapping in place of the list of criterion names. Use `submission` for the whole answer or an exact phrase from the question for a narrower requirement. Each part must report the scope actually used. This example uses the full answer for the explanation.

```json
{
  "question": "Write a polite invitation with a reason.",
  "answer": "Would you join us? I used 'would' to soften the request.",
  "basis": "I used 'would' to soften the request.",
  "rubric": {"invitation": "submission", "reason": "submission"},
  "parts": [
    {"criterion": "invitation", "scope": "submission", "test": "Conditional invitation present", "status": "yes"},
    {"criterion": "reason", "scope": "submission", "test": "The writer explains the wording separately", "status": "yes"}
  ],
  "reply": "The invitation is polite and you explained why."
}
```

Changing the reported scope or supplying a restriction absent from the question fails validation. The checker cannot decide whether a quoted phrase actually imposes a restriction. The tutor must verify the meaning and preserve the original rubric. In Markdown or chat, compare the same two scopes directly.

## Reproduce the benchmark offline

Run `python3 -B tools/benchmark.py science` to print 96 synthetic Persian prompts in JSON Lines. The [fixture](../tests/science.tsv) holds the key, original judgments and short English checks. Keep the key and previous decisions away from the first pass. Do not give the model repository access to the key in a blind test. The export only includes case, question and answer. No paid call is part of the command or CI.

For a separate optional run, define a budget, use only these synthetic prompts and ask for the parts, basis and reply above. In a second pass compare to the prior decision, keeping the key hidden. For a self-correction test use the tutor's actual earlier verdict in place of the fixture prior and report that test separately. Count both corrected mistakes and changes to previously correct decisions. A fresh call to the same model is still solo review.

For comparison against the fixture, run `python3 -B tools/benchmark.py science --reviews results.jsonl`. Each line contains case plus the draft fields, excluding question, answer and prior. Keep answer files outside the checkout. The command checks consistency and counts exact verdict matches, mismatches and unrun cases. It rejects duplicate IDs and invalid drafts. Do not discard failed attempts or claim that a matching label validates the explanation. Inspect the quoted evidence, actual feedback, uncertainty and corrections separately.
