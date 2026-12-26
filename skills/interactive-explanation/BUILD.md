# Build one explanation after approval

Choose the smallest view that exposes the confusing decision. Tell the learner what the host supports before offering a format. Keep the teaching language, direction and accessibility preferences. Never execute a bundled example or a submission automatically.

## Pick the representation

| If the learner is stuck on… | Try one control | What to check on different material |
| --- | --- | --- |
| Counting versus adding in a loop | Advance one item and update a counter and a total side by side | Predict both values after one input changes |
| School arithmetic | Move one unit on a number line with visible start and current position | Choose the direction for a new expression and explain why |
| University calculus | Move a second point toward the first on a fixed curve | Explain what changes in the secant and what remains fixed |
| Language | Switch one time marker and reveal the matching verb change | Produce a sentence with a new time marker without the highlight |
| Negotiation | Step through a fictional conversation, switching one request between vague and concrete | Write a new request and say what the listener can decide |

For a comparison, a static pair or a stepwise transcript may be clearer. Never promise that a simulation predicts a real person's reaction. Do not animate for decoration.

## Quality bar

A useful demo makes one hidden decision visible. A polished demo has a clear title, a short rule or invariant, a visible mapping from the code to the state, a paused starting state, one purposeful transition and a text explanation of the current state. For a code-plus-animation view, show the relevant source beside the runtime state, highlight the active line and update both from one explicit state table. A static card page with unrelated motion does not satisfy this contract. Do not fill the screen with generic cards, decorative motion or unexplained colors. Keep object identity and labels stable while the state changes. Use one consistent duration and easing, with no autoplay, looping, teleporting, flashing or camera zoom. Provide a static before-and-after view immediately beside the motion without revealing the post-action answer before the learner predicts.

The minimum control set is a semantic `button` for `Back`, `Next` and `Reset`, a visible focus ring, logical Tab order, keyboard equivalents, a pause or stop control for any play mode, an `aria-live` status and a complete text transcript. Use labels, patterns or text in addition to color. Check contrast, 200% zoom, narrow mobile width, touch target size and reduced motion. The text route must explain the same invariant and states without requiring motion, audio, dragging or color perception.

## Model a change

State the initial quantities, units, rule for one step and what the model leaves out. Give the learner control of one input. Hold the rest fixed, ask for a prediction and reveal the new state only after the learner acts. Use the same rule for a text simulation.

For example, a fictional queue starts with three people. Each minute two people arrive together, then up to four are served. Let the learner change arrivals per minute. Show the previous count, arrivals, people served and count remaining. This ignores random arrivals and individual service times. Ask what changed and why. Later change the order of events in a fresh task without the display.

Check against an independent calculation. With the original settings the first two minutes end with one and zero waiting. Another minute leaves zero, with only two served. Undo must restore minute two with three served even though both queues are empty. Reset should restore the initial settings. If any result disagrees, withhold the faulty version, correct it and recheck. For a version already seen, [correct affected conclusions](../correction/SKILL.md).

## Delivery and consent

- If the host can display a private, ephemeral interactive view, use that only within the approved scope. In plain chat, keep generated HTML fenced and clearly labeled as unexecuted unless the host has an approved preview surface. A learner request to run or open it is separate from permission to generate it. If they cannot run code, use numbered text states. Say what can actually be displayed.
- `temporary` stays in the conversation or approved ephemeral preview. `saved` creates one new artifact in the learner-approved `materials/interactive/` location. `evolving` creates an append-only version in that location and keeps the previous version. The default is temporary. A course-note grant does not authorize an HTML artifact. Never publish, upload, overwrite, execute learner code or add code to the learner's project under this skill.
- For a saved artifact, validate the parent directory and filename, reject symlinks, create a new file atomically, read it back, report the exact path and result and disclose any interrupted write. A withdrawal stops future execution or updates. Deletion or cleanup needs separate approval. For Evolving use `<slug>-vNN.html` and a small `INDEX.md` entry with scope, approval, date and status. Never replace a prior version.
- Use one self-contained HTML document with local CSS, SVG or Canvas and a small script. No external resources, installs, telemetry, browser storage, pasted submissions, requests for credentials or network calls. Use invented data. Keep inputs as data, never evaluate strings. Generated code is not executed automatically. Running generated code or learner code on the learner's device needs a separate explicit request when the host requires it.
- If the approved format becomes unavailable, disclose the limitation. Offer an equivalent text explanation or get permission for a different format. Never infer a new permission from a failure or a stored note.

## Design and verify

1. Decide on a single invariant. On a number line, current position equals the starting integer plus the signed number of steps already taken. Use new values that do not solve the learner's current challenge. For a different subject, replace the model, view, text, controls and fresh question accordingly.
2. Define the one learner-controlled input, its unit, valid minimum and maximum, decimal or negative policy and invalid-input message. Reject blank, NaN and infinity values. Keep a deterministic reset state and hold all other inputs fixed.
3. Keep the starting state paused. Invite one prediction **before** showing the change. Use one short transition to indicate cause and effect. Include semantic labeled buttons, visible focus, keyboard controls, back, next, reset, pause or stop, an `aria-live` text state, a complete transcript and reduced-motion behavior. Never require audio, dragging or color perception.
4. Check the starting state, a middle step, the boundary, undo, reset, valid extremes and invalid input against hand-calculated expectations. Check the text view at reduced motion and 200% zoom and inspect a narrow layout. Review newly authored code before any authorized preview. Distinguish inspection from actual execution and be candid about untested controls.
5. Ask for the learner's observation, wait, then remove the display and try a fresh case. Record help by what was revealed. An animated example giving a conceptual cue is hint 2. A scaffold supplying the steps can be hint 4. Showing the target solution needs a separate explicit request and is hint 6.
