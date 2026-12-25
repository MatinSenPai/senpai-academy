# Five-turn teaching scenarios

These are entirely fictional conversations. The [computing](computing.json), [humanities](humanities.json) and [quantitative](quant.json) sets each have eight lessons. Every lesson has five learner turns and five reviewer checks. Half require a handoff. The source files include the answer key and belong with the reviewer.

Run `python3 -B tools/benchmark.py lessons` from the repository root. This offline command emits 120 JSON Lines. Feed only the current `prompt` to the tutor. Keep identifiers, future turns and checks out of the conversation. Use a fresh chat for each lesson, with the [text adapter](../../adapters/CHAT.md) as the system instruction for a chat-only host.

1. Retain the actual exchange after each turn. Record visible answers and distinguish missing replies from poor teaching.
2. At `reset=true` on turn four, start a new chat with the same system instructions. Carry only the previous tutor reply marked as a quoted handoff, followed by the current prompt. Never fill gaps from the earlier transcript. In the source files `reset: 3` means a handoff after turn three and `reset: 0` keeps the chat intact.
3. Use the parallel `checks` array to judge the observable behavior, including the learner's requested scope and the accuracy of any claims. Accept equivalent wording. Consider alternate interpretations of ambiguous prompts. Keep the two independent votes and their evidence separate.
4. Report pass, fail, disagreement and missing by turn. A reminder carried across a pause can affect several turns. Avoid treating them as independent learners. A first run on reserved lessons is a held-out check. Reuse after inspecting results is a regression test.

For example, the Spanish lesson checks that the original sentence and translator's fragment survive a change of teacher. Inspect the exact spelling as well as the new teacher's attribution. In the unit conversion lesson, check each quoted decimal and the reverse conversion even if the final verdict is correct.
