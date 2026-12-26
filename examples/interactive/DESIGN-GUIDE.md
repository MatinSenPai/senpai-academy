# Interactive example design guide

Interactive examples share an educational contract. Their visual language should change with the subject.

## Keep these parts consistent

Every example should provide:

- a prediction before the important transition
- code or a rule that stays synchronized with the visible state
- a reversible Back or Reset path
- a Play control only when motion adds meaning
- a Stop control that cancels motion
- a text state for learners who prefer reading
- reduced-motion behavior
- fictional, local data with no learner-code execution or network call

## Vary these parts on purpose

Choose a different answer for each new example:

| Decision | Ownership trace | Request journey |
| --- | --- | --- |
| Subject | Rust ownership | Web request path |
| Layout | Two-panel stack and heap | Metro-style route map |
| Palette | Dark red, cyan and amber | Paper, cobalt, coral and lime |
| Motion metaphor | A token changes owner | A packet travels through checkpoints |
| Teaching surface | Runtime cards | Route notes and station annotations |
| Interaction | Choose name or other | Choose cache or fresh lookup |
| Tone | Systems trace | Editorial field guide |

Avoid copying the nearest example's palette, card structure, motion metaphor and button language together. Keep the teaching contract while changing the scene.

## Before adding an example

1. Name the concept the learner should predict.
2. Pick a visual metaphor that belongs to the concept.
3. Pick a palette that does not duplicate the nearest example.
4. Decide what moves and why that movement teaches.
5. Write the text-only explanation before polishing the animation.
6. Run the offline quality gate and check a narrow viewport.

A visual effect is useful when it answers a learner's question. It is decoration when it moves without changing the explanation.
