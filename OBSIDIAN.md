# Read your lessons in Obsidian

Open one folder and pick a course. Each subject has a plan, a checkpoint, completed lessons and its own review queue. The notes work in any Markdown editor. Obsidian adds navigation, search and backlinks. No community plugins are required.

## Try it before taking a lesson

1. Download the [project ZIP](https://github.com/MatinSenPai/senpai-academy/archive/refs/heads/main.zip) and extract it, or use a local checkout.
2. **Copy** `examples/obsidian` somewhere private outside the repository. Open that copy with **Open folder as vault** in Obsidian.
3. Open [Home](examples/obsidian/Home.md). Select [Japanese](examples/obsidian/Courses/japanese/Overview.md), then [lesson 01](examples/obsidian/Courses/japanese/sessions/0001.md). Read the example under Reflection and try the recall question before opening the tip.
4. Return to Home, then [resume Rust](examples/obsidian/Courses/rust/NEXT.md). That course paused during a prediction. Its session number is independent of Japanese.

The example contains fictional data. Keep it separate from your own vault. If you prefer, browse all of it on GitHub through the same links.

## Start a real course

From the repository root, open your agent. For OpenCode, launch `opencode` there and use `/models` to choose a model available to you. Free options and conditions may change. Check the [model list](https://opencode.ai/docs/zen/) for the current terms.

> Read AGENTS.md and OBSIDIAN.md. I'm learning Japanese for a trip. Start with one question at a station. Save this course under Academy/Courses/japanese and keep the vault indexes current. Ask for my attempt before explaining the answer.

In Obsidian, open the newly created **Academy** folder as your vault and open **Home**. Keep the agent at the repository root so it can still read the teaching instructions. Start other subjects with “Add French as a separate course, keep my Japanese records intact.” Switch with “Resume Rust, including the hints I already used.” Over time the vault might look like this.

```text
Academy/
  Home.md
  Courses/
    japanese/
      Overview.md
      PROFILE.md
      NEXT.md
      sessions/
        0001.md
        0002.md
    french/
    design/
    rust/
```

The Mentor writes notes when you consent to saving. Obsidian displays the same Markdown files. There is no separate sync service, timer or background AI process. Opening a note does not start a class. A lesson appears after an agreed close. A pause only changes the checkpoint and index status.

## Indexes

Choose one method per vault. Make sure only one writer updates the indexes at a time.

**Markdown only.** The Mentor maintains a short Home table with a course link, completed count, reviews due and link to the current checkpoint. In each Overview, link back to Home and list the profile, checkpoint, lessons newest first, due skills, open errors and next challenge. Reuse the [example structure](examples/obsidian/Home.md) without the generated footer or fictional data. Use ordinary relative links, e.g. `[Japanese](Courses/japanese/Overview.md)` from Home and `[Lesson 1](sessions/0001.md)` from Overview. Include a link back after each lesson's Reflection heading. Keep stable filenames and link to specific lessons across courses only at the learner's request. Update only the selected course and its Home row.

**Optional generated indexes.** With Python 3.9+ you can ask the Mentor to use the commands below for your vault, subject to your host's permissions. No package installation is necessary. Start in an empty study folder or a vault that already uses generated indexes.

```sh
python3 tools/vault.py new japanese "日本語"
python3 tools/vault.py new design "Design"
python3 tools/vault.py new rust "Rust"
python3 tools/vault.py new french "Français"
```

These commands create empty course records. Fill in each profile with your Mentor. Keep the first heading as the course title. After the Mentor writes a lesson or checkpoint, update and verify the two kinds of index.

```sh
python3 tools/vault.py refresh
python3 tools/vault.py check
```

The helper reads local teaching records across the vault. It uses no network. It will refuse to replace edited pages or hand-maintained indexes. Store personal annotations in separate notes, outside the reserved sessions folders. To recover, preserve your custom page under a new name, then refresh. If a record is incomplete, fix the unfinished save before refreshing. Never duplicate a session just to rebuild an index.

To use another dedicated folder, pass `--vault PATH` before the command. Only the default `Academy/` folder at the project root is covered by this project's vault ignore rule. Avoid putting private notes elsewhere in a public checkout.

## Already using version 0.1?

You can continue in the original `.academy/` folder. For a visible copy, first pause the old course, back it up and run the following from the project root with your own course ID and title.

```sh
python3 tools/vault.py import-legacy spanish "Español"
python3 tools/vault.py check
```

The importer copies the profile, checkpoint and numbered lessons. It prepends the chosen display title to the copied profile. The original stays untouched. Move any additional personal attachments privately and check their links. Verify the last attempt and highest hint in the new course. Resume in only one copy. Without Python, copy those same records manually to a new course directory and ask the Mentor to maintain its indexes in Markdown.

[Storage and privacy](PRIVACY.md) · [Record format](SPEC.md#records) · [Obsidian vault help](https://help.obsidian.md/Getting+started/Create+a+vault) · [Markdown links](https://help.obsidian.md/links)
