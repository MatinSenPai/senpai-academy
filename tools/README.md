# Optional record inspector

With Python 3.9 or later, from the repository root, try the [fictional class](../tests/fixtures/course/PROFILE.md) first.

```sh
python3 tools/academy.py tests/fixtures/course
```

Expected output

```text
Session 4 (paused) | assessment due now
Agreement | level 2 | hint 2 | review 4 (open error)
Price questions | level 3 | hint 0 | review 4 (due)
```

For a vault course, run `python3 tools/academy.py Academy/Courses/japanese` from the same directory. With no arguments it reads `.academy/`. Pass a folder explicitly to check a different private copy. A nonzero exit indicates missing or inconsistent structure. Keep terminal output private.

The inspector reads the checkpoint header and replays completed session files in order. It never writes a file or sends a request. Field names, punctuation, and numbers follow [the record format](../SPEC.md#records). Keep field values on one line. Put free-form notes after a separate `## Reflection` heading. The inspector does not judge the truth of evidence, assess teaching, reconcile free text or authorize file access. Review a dossier before sharing it with an agent. Never execute scripts from an untrusted course folder.

To verify changes to the protocol, use the standard library from the repository root.

```sh
python3 -m unittest discover -s tests -v
```

## Vault indexes

See the [vault guide](../OBSIDIAN.md). From the repository root, `python3 tools/vault.py new japanese Japanese` creates a private course. Use `refresh` after saving new records, or `check` to detect stale pages without changing anything. To validate the fictional vault, run `python3 tools/vault.py --vault examples/obsidian check`.
