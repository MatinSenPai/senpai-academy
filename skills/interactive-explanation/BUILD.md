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

## Model a change

State the initial quantities, units, rule for one step and what the model leaves out. Give the learner control of one input. Hold the rest fixed, ask for a prediction and reveal the new state only after the learner acts. Use the same rule for a text simulation.

For example, a fictional queue starts with three people. Each minute two people arrive together, then up to four are served. Let the learner change arrivals per minute. Show the previous count, arrivals, people served and count remaining. This ignores random arrivals and individual service times. Ask what changed and why. Later change the order of events in a fresh task without the display.

Check against an independent calculation. With the original settings the first two minutes end with one and zero waiting. Another minute leaves zero, with only two served. Undo must restore minute two with three served even though both queues are empty. Reset should restore the initial settings. If any result disagrees, withhold the faulty version, correct it and recheck. For a version already seen, [correct affected conclusions](../correction/SKILL.md).

## Delivery and consent

- If the host can display a private, ephemeral interactive view, use that only within the approved scope. In plain chat offer self-contained inline code the learner can open themselves or a text walkthrough. If they cannot run code, use numbered text states. Say what can actually be displayed.
- An offer should name the proposed medium and its scope. If saving is useful, explicitly include the new file and location in the question or ask separately. Ordinary course-note consent does not authorize an HTML file. Never publish or upload it. An approved new file belongs under the chosen private course's `materials/`, outside `sessions/`. Keep structured notes in Markdown. Do not overwrite an existing file or add code to a learner's project.
- Use one self-contained HTML document with local CSS, SVG or Canvas and a small script. No external resources, installs, telemetry, browser storage, pasted submissions, requests for credentials or network calls. Use invented data. Keep inputs as data, never evaluate strings. No code execution on the learner's device by default.
- If the approved format becomes unavailable, disclose the limitation. Offer an equivalent text explanation or get permission for a different format. Never infer a new permission from a failure or a stored note.

## Design and verify

1. Decide on a single invariant. On a number line, current position equals the starting integer plus the signed number of steps already taken. Use new values that do not solve the learner's current challenge. For a different subject, replace the model, view, text, controls and fresh question accordingly.
2. Keep the starting state paused. Invite one prediction **before** showing the change. Use a short movement to indicate cause and effect. Include labeled keyboard controls, back, next, reset, a text state and reduced motion. Show one transition at a time. Never require audio, dragging or color perception.
3. Check the starting state, a middle step, the boundary, undo and reset against hand-calculated expectations. Check the text view when motion is disabled. Review newly authored code before any authorized preview. Distinguish inspection from actual execution and be candid about untested controls.
4. Ask for the learner's observation, wait, then remove the display and try a fresh case. Record help by what was revealed. An animated example giving a conceptual cue is hint 2. A scaffold supplying the steps can be hint 4. Showing the target solution needs a separate explicit request and is hint 6.
