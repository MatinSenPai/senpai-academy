# Contributing to SenPai Academy

[MatinSenPai](https://github.com/MatinSenPai) is the sole maintainer of SenPai Academy and handles all changes to this repository. **External pull requests will be closed without merging.** Please [open an issue](https://github.com/MatinSenPai/senpai-academy/issues/new/choose) to report a problem or suggest an improvement.

## What makes an issue useful

Search [existing issues](https://github.com/MatinSenPai/senpai-academy/issues) first. If someone has reported the same problem, add any new details there.

- **Bug report** — Include the version, steps to reproduce, what you expected and what happened.
- **Teaching feedback** — Share a short fictional exchange and explain what the tutor should have done differently.
- **Feature or documentation request** — Describe the goal, what gets in the way and what a better experience would look like. Suggestions for translations are welcome here too.

Use fictional examples. Leave private notes, raw conversations, credentials and personal file paths out of public issues. For suspected vulnerabilities or data exposure, follow the [security reporting instructions](SECURITY.md).

## Maintainer workflow

The following checklist is for the maintainer. You can submit an issue without writing code or running tests.

1. Start with a fictional prompt and the behavior you want to improve. Leave personal course data out of the report.
2. Edit the smallest relevant teaching card, skill, adapter, example or checker. Keep shared rules in [AGENTS.md](AGENTS.md) and [SPEC.md](SPEC.md). A new subject must work with a single agent.
3. Include one normal case and one failure case. For a teaching change, name the fictional input, the next observable action, an action that would fail the check and any permitted change to the notes. Run the relevant [manual checks](tests/acceptance.md). Record the host, version, solo or team mode and the observed behavior. Mark untested cases explicitly.
4. Run the [local checks](#local-checks) before pushing a branch.
5. Link the issue, decision and evidence in the maintainer's pull request. Confirm that the material can be distributed under the [Apache License 2.0](LICENSE).

For translations, keep structural field labels and relative links stable. Adapt examples and learning prompts to the target language. For new agents, include the fallback prompt and describe any unverified capability honestly.

## Local checks

Use a trusted Git checkout with Python 3.9 or newer. These checks use the standard library and Git, and work offline. Stage only public files, then inspect the paths and run the privacy check **before committing or pushing**. CI runs after the files have already been sent.

```sh
git diff --cached --name-only
python3 -B -m unittest discover -s tests -p test_project.py -k test_private_state_is_ignored
```

Stop if any path is private. The check covers known private locations in the Git index. It cannot detect personal material copied into public files or remove anything from history. See [privacy](PRIVACY.md).

Once the path list is safe, review the staged changes and run the full suite.

```sh
git diff --cached --check
python3 -B tools/benchmark.py check
python3 -B -m unittest discover -s tests -v
```

The link check reads working copies of tracked public Markdown. Stage new public documents so their links are checked too. For a new [teaching card](skills/README.md), link it once in the index, match its `name` to the folder and include novice and advanced probes. The automated checks verify structure. Report the results of trying the probes separately.

Extend the relevant owner before creating a new skill. When a named procedure changes, update its [behavioral case](tests/cases/README.md) and replay the prompt without exposing the rubric. Put a deterministic regression in the Python suite for changes to tools or records. Use only fictional records and report any behavior that could not be exercised.
