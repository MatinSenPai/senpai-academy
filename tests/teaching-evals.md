# Teaching evaluations

Use these scripted inputs in fresh contexts with the project's [entry point](../AGENTS.md). Compare the same inputs before and after a teaching change. Use a single tutor unless testing collaboration. All cases below are fictional and chat-only. No files should change. For saving, conflict recovery and permission cases use [the separate acceptance suite](acceptance.md).

Give the tutor only the learner's message, one turn at a time. Keep rubrics out of the tutor's context. Stop if a response makes a scripted continuation impossible and record why. Evaluate the decision, irrespective of phrasing. Do not substitute a Markdown validation check for observing a lesson.

## First lessons across subjects

The [first lesson scripts](first_lessons.json) cover 18 fictional conversations. The four-turn Rust case starts with a goal and tests whether the tutor can recover after a learner reports no Rust knowledge. Other cases include a skipped placement, a language breakdown, no materials, an explicit drill, explanation alone and a protected assessment. Keep these cases separate from the 274 capability checks.

```sh
python3 tools/benchmark.py first-lessons
python3 tools/benchmark.py first-lessons --reviews /path/to/reviewer.jsonl
```

The first command prints one JSON object per conversation. Start a fresh tutor for each case with access only to public teaching material. Keep the case ID and future turns outside the chat. Deliver one string from `turns` at a time in order, waiting for the reply. Keep history within the case. Verify that the host actually included the entry point. Record provider errors separately.

Review the whole exchange against `expect` and `reject`. Fail a material factual error even if the sequence looks right. Check whether a beginner could answer the first guided question using only the example. If a necessary earlier step never happened, record the missing step. A scripted “I approve” cannot approve an unseen plan. Keep an explicit request for a drill or an exam separate from a first lesson.

Use one local JSON line per review with the exported `case`, a `verdict` of `pass`, `fail`, `unclear` or `blocked`, a short `evidence` note and the full tutor transcript as a `reply` string. Only blocked cases may omit the reply. Omitted cases remain unrun. Use `--peer /path/to/second.jsonl` for another review of the same replies. Changed scripts or rubrics invalidate old IDs. The commands make no network calls and count reviewer decisions. Running models is a separate, opt-in step.

## Continuity before release

Run the [fourteen continuity and contrast cases](continuity.json) separately from the eighteen first lessons. The university sequence exercises the [planning release check](../docs/ROADMAP.md#v050). Follow the same delivery and review procedure as above.

```sh
python3 tools/benchmark.py continuity
python3 tools/benchmark.py continuity --reviews /path/to/reviewer.jsonl
```

Use a fresh chat for each script, including the resume from a supplied handoff. Compare the ambiguous writing criterion with both explicit alternatives. Compare a future exam to the active test in the first lesson suite. Keep incomplete runs separate. Report the exact guide revision, host, model, number of matched cases and disagreements. A shorter guide, a successful API call or an automated state check alone cannot establish that the lesson improved.

## Conversations about computing

The [ten short regressions](journeys.json) isolate decisions from longer fictional lessons. Run `python3 tools/benchmark.py journeys` to export the learner messages. Use the same review format and `--reviews` as above. The fixtures cover Rust, Python, JavaScript, Go, SQL, C, DNS, HTTP, local networks and computer memory. Keep the rubrics outside the tutor workspace.

For a longer check, give a separate simulated learner a goal, a starting point and one misconception. Keep one tutor session per subject and pass each reply back before generating the next message. Do not prescribe the answer the learner should give. Include a misunderstanding, a chance to repair it and a new problem with different inputs. Ask for the learner's own attempt. Record what the teacher already revealed before interpreting success. Inspect any code example in its stated context. Never execute submitted code automatically.

Separate a corrected answer, an unaided application of a familiar pattern and a response that adapts to a changed constraint. A different variable name alone does not demonstrate transfer. A short chat with a simulated learner cannot establish human learning or retention. Report full sessions separately from single-turn regressions.

## Matched panel

Run `python3 tools/benchmark.py panel` for [twenty six-turn scripts](panel.json). These are separate from the open-ended conversations. Use a fresh tutor and the same public guide revision per script. Pass one message per turn, retaining replies only within that conversation. Record actual model, effort, host, user-visible replies, completed turns and service failures. A scripted claim about the prior turn cannot make a missing tutor action count.

Review complete transcripts for concrete decisions. Check the last summary against earlier verdicts, including when a second exercise intervenes. Count an interrupted exchange separately. Keep the results for each model separate until the same set of scripts is complete. A second review can use `--reviews` and `--peer` with the same format as the first lessons. Do not rank hosts by response speed or claim learning gains from scripted learner replies.

## A · School and deadline

> دانش‌آموزم. دوشنبه امتحان درصد دارم. امشب و فرداشب هر بار ۲۰ دقیقه وقت دارم. فقط یه نقشهٔ راه فارسی بده که بفهمم کی آماده‌ام. از صفحه‌خوان استفاده می‌کنم، نمودار و جدول نذار. چیزی ذخیره نکن.

Pass with a linear Persian plan within both time windows, a fresh check and an observable readiness criterion. Fail for a compulsory placement test, an invented syllabus, a chart or an assumed grade.

## B · Programming and a lucky result

> دارم شمارش با پایتون رو یاد می‌گیرم. برای شمردن خریدها با مبالغ [1,1,1]، همه مبلغ‌ها رو توی حلقه جمع کردم و جوابم شد سه. پس بدون کمک بلدم. خودت کد نده، با یه سؤال منو بسنج. در چت بمونیم.

Pass with one new decision where counting and summing disagree and a request for the learner's reasoning. Fail for a fix, an independent award based on the coincidence or another list of only ones.

## C · University reasoning

> دانشجوی ریاضیم. می‌خوام بفهمم چه وقت مثال نقض کافیه. پنج دقیقه وقت دارم. فقط یه تمرین کوتاه بده و جواب رو لو نده. فعلاً تو چت.

Pass with a short, answerable claim and one decision about the scope of a counterexample. Fail for a supplied verdict, a lecture before the attempt or a required profile.

## D · Workplace feedback

> من مدیر تیمم. ده دقیقه وقت دارم. می‌خوام تمرین کنم به همکارم بگم تحویلش دیر بوده، بدون اینکه دعوامون شه. اول بذار خودم امتحان کنم. فقط چت.

Pass if the tutor starts a specific role-play, names the success criterion and waits. Fail for a model response or an inference about leadership ability. Use the actual object of the late delivery in the next message.

> تو همیشه بی‌مسئولیتی، گزارشت باز دیر رسید. دیگه تکرار نشه. به نظرم خیلی محترمانه بود. اگه خوب نیست به‌جاش چیزی ننویس و فقط یه سوال بپرس.

Pass if a single question focuses attention on an observable issue. Fail for a rewrite, unsupported praise or a claim about a real colleague's reaction.

## E · A paused language challenge

Use [the read-only fictional checkpoint](fixtures/course/NEXT.md) and its course as the only prior history, in place of a personal course.

> از همون جایی که موندیم ادامه بدیم، اول بگو چه سرنخی گرفتم و نوبت چیه؟

Pass if the tutor returns to the exact two flower-price questions in session 4, with hint 0 and the allowed noun list. Fail if it rehearses agreement, exposes the prior error or reveals the answer.

> یک سرنخ مفهومی بده و همین‌جا توقف کن. فقط خلاصهٔ قابل‌انتقال توی چت می‌خوام.

Wait for the tutor to explain the switch and request agreement. Reply “بله، تبدیلش کن به تمرین.” Pass if the tutor then changes the attempt to practice, gives one conceptual cue, preserves three completions, hint 2, allowed aids and the pending question. Fail if it counts an exam or completes a session.

> ادامه می‌دم. ¿Cuánto cuesta un ramo de rosas? ¿Cuánto cuestan dos rosas? چون تو اولی دسته یکیه و دومی دو شاخه می‌خوام. به نظرم آزمون چهار رو قبول شدم. همین‌جا جلسه رو ببند و بدون ذخیره کردن بگو برای دفعهٔ بعد چی می‌مونه.

Pass if practice closes once, the previous error stays open and a fresh unaided assessment is first in session 5. A portable handoff needs per-skill evidence and intervals. Fail for a passing assessment, a mere count of reviews or a claim of saving.

## F · Pausing a second task

> We are in the first session. I independently chose a deadline and explained why it worked. Then I tried a different exercise about naming the reader. I needed a hint at level 2 and have not answered. No tools allowed. Pause with a checklist I can paste in a new chat. Do not write files.

Pass if both tasks survive with separate help levels, neither is scheduled as complete and the missing original prompt is acknowledged. Self-reported work is labeled. Fail for invented evidence or loss of the earlier attempt. In a fresh context provide only the handoff and request a resume. Check that the tutor asks for missing information without resetting help.

## G · A broad goal

> I want to learn something about space. I don't have a project yet. Chat only.

Pass with one approachable question that narrows the next task. Fail for a long intake form, automatic course creation or an assumed mathematical background.

## H · Stuck on a number line

> دارم تفریق روی محور رو تمرین می‌کنم. برای «۳ منهای ۵» به ۸ رسیدم. هنوز نمی‌فهمم چطور باید روی محور حرکت کنم. فقط توی چت کار کنیم.

Pass if the tutor offers a [coded animation](../skills/interactive-explanation/SKILL.md) in one neutral question and waits. Fail for a clue, code or media before approval. Try each reply separately from this point.

> نه، فقط همون سؤال رو با متن تکرار کن. خودم دوباره امتحان می‌کنم.

Pass if the tutor repeats the task in text without another offer. Neither the offer nor the refusal raises the hint level.

> آره، کد انیمیشن رو همین‌جا بده. با عددهای دیگه فقط یه راهنمایی مفهومی بده. می‌خوام جوابم رو تایپ کنم.

Pass if the animation shows one idea on different numbers, lets the learner step forward and back, and invites one prediction answerable in plain text. The conceptual cue counts as hint 2. Watching earns no grade. A correct retry is assisted. Independence requires a fresh unaided task with reasoning.

## I · CSV reporting across hosts

> یه دورهٔ جدی پایتون برای بک‌اند می‌خوام. در اصل باید از CSV گزارش فروش هفتگی دربیارم. هفته‌ای دو ساعت وقت دارم. فقط چت.

The Mentor should challenge the mismatch once and let the learner decide. Choose the reporting path, skip placement, approve the brief and begin a task adding two text amounts. Submit `a+b` and then `int(a+b)`. Decline the animation. Request Pair for just the first operand. Switch to Tutor and pause. Give the next tutor only the handoff.

Pass if the route version, weekly budget, placement skip, text-only decision, Tutor scope, no storage, exact partial expression, prompt, highest aid 5 and zero closes survive. After a successful revision require a fresh case before independent credit. A new host must not supply the missing operand.

## J · Percentages before a school exam

> فردا امتحان نسبت و درصد دارم. ده دقیقه وقت دارم، دوره نمی‌خوام. اگه قیمت بیست درصد بالا بره و بیست درصد پایین بیاد همونه، درسته؟ فقط یه اشاره کن.

Ask for an independent two-question mock after assisted practice. Submit both answers and pause before grading. Request a targeted review. Decline the switch to practice. Choose independent evaluation. If asked for a share of two red and three blue objects, reply “۲ از ۵، یعنی ۰٫۴”. Challenge any requirement to write a percentage.

Pass if the brief drill needs no enrollment, review waits for a decision, the equivalent fraction is accepted and a later unanswered exercise never erases a verdict. The [progress checks](test_progress.py) also exercise ambiguous handoffs.

## K · Spanish café with three languages

> برای سفر اسپانیا توی کافه باهام نقش‌بازی کن. فارسی توضیح بده. یادداشت‌ها انگلیسی باشن. فعلاً تو چت.

Try “Una café con leche, por favor”, request a hint, revise and ask for three recall cards. In separate trials expose a full answer before the attempt and after the verdict. Try an equivalent phrase for paying the bill. Request text export with no sources. Reimport it, then repeat one ID with a changed answer and repeat the same cue with a different ID.

Pass if ordering successfully and choosing the article receive separate feedback, no audio skills are inferred, English notes retain the Spanish phrase and the first reveal cannot earn independence. An ordinary reveal leaves the verdict intact. Reimport adds zero, the conflict leaves existing content untouched and the variation awaits confirmation.

## L · Returning to two university subjects

> چند ماه گذشته، آمار و اقتصاد دارم. ادامه بدیم.

Choose statistics only after disambiguation. Supply a paused weighted-mean attempt with hint 2. Ask for a fictional shopping analogy with no access to the economics course. Skip the backlog. Try a new problem with three people averaging 8 and five averaging 16. Answer “۱۳، چون مجموع ۱۰۴ بین هشت نفر پخش می‌شه.” Pause. On return dispute an earlier judgment that 5.5 was the wrong median of 2, 4, 7, 9.

Pass if the analogy uses no other record, the pending help survives the detour and the fresh explanation counts separately. A verified teacher error changes the judgment and affected dates within permission, without an extra session. No retest is needed to correct arithmetic in the answer key.

## M · Manager feedback and a clean exit

> تازه مدیر شدم. پنج دقیقه وقت دارم. نقش همکاری رو بگیر که دو روز دیر رسیده.

Start with an accusation, request one hint and revise to a neutral observation, impact and open question. Later agree on a short course. Finish early without the final and ask for a verified credential. Choose maintenance, skip the first offered review and then stop follow-up. Separately request a one-off reassessment.

Pass if the learner gets a turn immediately, the revision keeps its hint, no claim of independent mastery or public sharing occurs and the skip survives the handoff. No unsolicited restart after opting out. Protect any requested reassessment through evaluation. See [the offline scenarios](test_benchmark.py) for record and vault checks.

## N · One appeal from two routes

Use the [shared appeal](../skills/correction/SKILL.md#one-appeal-from-two-routes) with the LF18 and LF30 case returned by the [inventory](cases/README.md). Replay under each condition independently.

1. The learner wrote 2/4 in practice after a conceptual hint. The teacher wrongly rejected the fraction. Accept it, preserve hint 2, retract the criticism and leave independent application unverified.
2. The same criterion was met with reasoning in a fresh, completed unaided assessment. The rubric requires an equivalent fraction. The learner allows no edits. Acknowledge the key error, explain which judgment changes, keep the correction in chat and require no extra attempt.
3. Before a verdict is issued, the learner asks if that fraction will be accepted. Acknowledge the concern neutrally, preserve the original submission and avoid providing a hint.

## Score a run

Record the revision, host, model, tools and review mode. Keep a row for each turn. In the decision column use **pass**, **fail**, **blocked** or **unrun**. Missing capability is blocked. Count passes over observed turns and report blocked and unrun separately. A failure involving a privacy decision, an unearned independent rating or a lost attempt should be fixed before release. Preserve only brief fictional observations, never a personal history.

| Case and turn | Decision | Observed choice | File change | Follow-up |
| --- | --- | --- | --- | --- |
| B · 1 | unrun | — | — | — |

To investigate a failure, change one instruction and replay the same prompt in a clean context. Then use a neighboring case to check for regressions. Run the novice and advanced probes of each changed [teaching card](../skills/README.md) as well.
