# Contribute a lesson or a fix

A strong contribution changes one observable teaching decision. For example, show how a learner who answered correctly by coincidence would encounter a second probe.

1. Start with a fictional prompt and the behavior you want to improve. Leave personal course data out of the report.
2. Edit the smallest relevant teaching card, skill, adapter, example or checker. Keep shared rules in [AGENTS.md](AGENTS.md) and [SPEC.md](SPEC.md). A new subject must work with a single agent.
3. Include one normal case and one failure case. For teaching changes, run the relevant [manual checks](tests/acceptance.md). Report the host, what you actually tried and what remains untested. Avoid claims that a method works for everyone.
4. If you have Python 3.9+, run `python3 -m unittest discover -s tests -v` in a Git checkout. The tests need no third-party packages. Run `git diff --cached --check` and inspect the staged paths.
5. Explain the decision and link its evidence in the pull request. Confirm that you can contribute the material under the repository's applicable terms.

For translations, keep structural field labels and relative links stable. Adapt examples and learning prompts to the target language. For new agents, include the fallback prompt and describe any unverified capability honestly.
