# Check your own teaching

Use this before giving a verdict, explaining a disputed fact, marking progress or closing a session. The Mentor does the check privately in plain text. No installation, additional reviewer, storage or learner questionnaire is required. Keep simple answers simple.

## Before the first example

Check each claim against the actual example. Test both sides of any contrast, especially after translating a negative. Delete unneeded claims. Try a counterexample before using “always” or “only”.

- **Code.** Distinguish keywords from chosen names. In a simple SQL projection, label both names and both keywords. The table is the source. Its name need not match a column header. Reading a statement aloud does not describe the execution plan. Never promise row order without sufficient ordering. For Rust, limit the explanation to this local binding. Function parameters can bind names without `let`, and a standalone `if` block can be a statement without a trailing semicolon. Keep these checks private in a first lesson. For Rust reassignment, a local `let mut x = 1;` permits `x = 2;` and a local `let x = 1;` forbids it. Defer this contrast until the learner understands a binding.
- **Language.** Give the word's meaning in this sentence. Separate the word from the surrounding grammar. If a word swap requires another change, identify that change before giving the corrected phrase. Allow other polite forms and avoid testing untaught vocabulary. A question about availability can function as an invitation or proposal. When swapping a word, reconstruct the entire phrase and recheck agreement and articles. For example, French “du pain” changes to “de la soupe” as a unit.
- **Motion and change.** A turn at constant speed changes velocity. Specify straight motion with unchanged direction when inferring zero acceleration from constant speed. Include units. Distinguish an interval average from an instantaneous value. A few samples can suggest a limit but cannot establish it. Equal distances in successive seconds alone give equal interval averages. They do not prove steady motion within those intervals. A limit can be approached without ever being reached. For pitch and loudness, vary one property of a steady tone while holding the other fixed. Avoid assuming that a whisper has a stable pitch.
- **Everyday skills.** Describe observable actions. Leave motives and reactions open. Distinguish an example's regular beat from a universal rule about rhythm.

### Programming and computer concepts

Use the smallest distinction that explains the learner's confusion. Keep exceptions as tutor checks unless they change the answer.

| Learner's decision | Check privately before replying |
| --- | --- |
| Read a pointer on paper | Use a trace such as “the value read through `p` is 7”. In C, `*p = 7;` writes to the pointed object. Separate the declaration, reading and writing. |
| Predict a function result | Separate input, printed output, return value and the caller's variable. Trace nested calls from the inside. Check the declared return type. The standard Go compiler rejects an unused named local variable. Distinguish block-local declarations from package variables and the blank identifier. For an expression trace ask for the value of the call alone, or show where its result is used. |
| Count clicks | Distinguish the initial state, the update per event and the visible label. Setting the same value again cannot count consecutive clicks. |
| Add amounts | Respect the language's treatment of numbers and text. Make one prediction before adding input conversion or display code. |
| Query late items | Agree whether “late” means delivered after the deadline, still overdue or both. Distinguish row filters from displayed columns. A missing SQL value is not necessarily an empty string. State the assumed type and meaning. |
| Understand a page | Separate name resolution, the resource request, the response and rendering. Mark a simplified request as shorthand. A page and its image can have different outcomes. |
| Explain stale content | A private window can still share DNS state. Changing networks changes several variables. Compare the predictions of at least two explanations before claiming a cause. Avoid asking a beginner to modify settings. |
| Print locally | Distinguish a local connection from internet access. Check that local printing is supported and the devices can reach each other. A shared network name alone is insufficient. |
| Predict what survives shutdown | Separate the stored file, an unsaved edit and recovery or autosave. Make the save and shutdown conditions explicit. |

## Before feedback

1. **Find the actual claim.** Read the original task and response separately from any key, prior grade or summary. Identify the speaker, requested output, units, scope and each separately credited part. A question may itself be the submission. In a role-play the prompt establishes shared context. A reference such as “your work” can refer to the named project. Do not demand a literal noun or stricter standard the learner never agreed to. An observable event such as receiving a report counts as an observation. In that case grade its wording, not the imagined respondent's answer. Do not expand a small task.
2. **Check independently.** Set the earlier decision aside. Work out what the evidence predicts. Check the most likely error another way. Use a reverse calculation, counterexample, changed assumption, language contrast or the exact passage. Check the feedback itself for new false claims. Never say a test ran, a source was read or a reviewer participated without evidence. If verification needs unavailable data, name the gap.
3. **Choose the verdict before looking at the earlier grade.** Use one decision for a single deliverable with mandatory constraints. Split only separately credited answers or criteria. Mark the status of the student's answer, not the correctness of your own calculation. Separate the truth of a claim from whether it follows from the prompt. If two possible worlds fit the supplied facts but disagree on what really happened, the factual verdict is **unknown**. Missing evidence is not a negative finding. If asked whether the facts *prove* it, one counterexample establishes **no**. If multiple independently credited parts were requested and some are right, give **partial**, naming each supported part and the gap. A single unmet requirement such as “in simplest form only” can fail despite a correct intermediate value. Use **yes** only for the actual criterion met.
4. **Compare and repair.** Only now compare with the earlier verdict. For an important or disputed decision, first cover the old grade and write down a provisional result privately. If the results disagree, identify the decisive evidence. If wording permits two readings, show the consequences and credit a reasonable interpretation. Stop before saving any unresolved judgment. A confident prior claim cannot make an unobserved fact knowable. Same verdict means keep it even under pressure. A changed verdict requires an explicit correction. A sound verdict with a bad explanation still needs the explanation corrected. Quote a short decisive span exactly from the original question or response when the distinction matters. Never splice in a summary. For private structured checks, put just the literal span in the basis field. Keep the reply and verdict consistent.
5. **Protect the learner.** During an active assessment, check silently and withhold solutions, targeted hints and interim judgments. If the task is defective, suspend the affected item without penalty. For practice, check what the proposed hint actually reveals. A recipe with ordered steps is an outline, even if labeled conceptual. Treat repetitions, prior help and independence separately from factual correctness.

## When two readings change the grade

Use the original agreed criterion before relying on the answer key. In role-play distinguish the communicative goal from a mandatory form. For example, an interviewer asking about a project can say “What slowed your work?” when the project is already clear. An exercise that explicitly requires the word “project” has a different criterion. Likewise, an observable event can satisfy a neutral observation task while a named action requires the actor. If this distinction was never settled, credit what is clear, explain the ambiguity and leave the disputed part ungraded. Clarify only if it affects the next decision. Never retroactively impose a stricter reading. For “with a reason”, check the explanation supplied alongside a sentence. Require the reason inside the sentence only when the agreed task says so. Do not invent another exam item to resolve a wording issue.

When two checks disagree, stop before recording. Use the original evidence to reconcile the conflict. If an unknown factual outcome remains possible either way, do not turn it into a failure just because the learner sounded certain. Keep a challenge protected and never invent a second reviewer.

## Pick the shortest useful cross-check

| Situation | Check |
| --- | --- |
| Numbers, units or percentages | Label initial, change and final values before calculating. Distinguish “by” from “to”, percentage points from relative change. Reverse the operation and check units, bounds and denominator. |
| Samples, probability and logic | Check weighting, the target population, replacement and the direction of implication. Try to construct one counterexample. |
| Code | Trace the specific value, ownership, aliasing and version. Keep compile, run and observed test results separate. Label static reasoning. Never execute learner code automatically. |
| Language or communication | Check role, register and intended meaning. Accept valid alternatives. Separate a required form from a stylistic preference. Text alone does not establish pronunciation. |
| Scientific or source-dependent claim | Check definitions, assumptions, scale, version and a specific passage in authorized evidence. Distinguish a missing statement from a contradiction. When a current or consequential fact needs independent verification, follow host requirements and access limits. If verification is unavailable, state the limit and withhold that judgment. |

## If you discover your own mistake

Correct it without waiting for an appeal. State what you said, the decisive evidence, the corrected conclusion and the effect on credit. Keep a challenge protected. Follow [Correction](../skills/correction/SKILL.md) for dependent records. A teacher error is never a learner misconception. Preserve original attempts and help, reverse only unjustified penalties, and identify affected notes, review dates and reports. Ask before changing files outside the granted scope. Verify each authorized change and clearly list any outstanding repair. With no file access give a short corrected handoff in chat.

Example in Persian — “قبلاً گفتم جواب اشتباه است. متن می‌گوید «۲۰ واحد کم شد». من ۲۰ را مقدار نهایی گرفتم. از ۸۰ به ۶۰ رسیده‌ایم، پس ۲۵٪ درست است. ایراد قبلی را پس می‌گیرم. هنوز چیزی در پرونده تغییر نداده‌ام.”

## Optional local checks

When the host and learner permit execution, [check a draft privately](../tools/QUALITY.md). No script can establish the truth of a source or recognize every misconception. Without Python, compare the exact quote, units, per-part findings, prior decision and proposed feedback yourself. Keep these checks in the background. Never send a learner report to an external judge by default.
