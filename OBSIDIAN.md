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

> Read AGENTS.md and OBSIDIAN.md. I'm learning Japanese for a trip. After I approve the Blueprint, ask before creating `~/Academy/Courses/japanese`. Then ask separately whether I want linked study notes and whether Obsidian is already installed or should be proposed for installation. Keep any language project in a separate folder. Ask for my attempt before explaining the answer.

In Obsidian, open the newly created **Academy** folder as your vault and open **Home**. Keep the agent at the repository root so it can still read the teaching instructions. Start other subjects with “Add French as a separate course, keep my Japanese records intact.” Switch with “Resume Rust, including the hints I already used.” Over time the vault might look like this.

```text
Academy/
  Home.md
  Courses/
    japanese/
      Overview.md
      PROFILE.md
      NEXT.md
      materials/
        interactive/       # optional approved demos, separate from records
      sessions/
        0001.md
        0002.md
    french/
    design/
    rust/
```

The Mentor asks for Academy storage after Blueprint approval. It then asks separately whether to maintain linked study notes and whether Obsidian is already installed or should be proposed for installation. It writes notes and installs nothing without explicit approval. Obsidian displays the same Markdown files. There is no separate sync service, timer or background AI process. Opening a note does not start a class. A lesson appears after an agreed close. A pause only changes the checkpoint and index status. Academy records and coding-project files remain separate.

Interactive demonstrations are optional course materials. They are never created from a chat-only request or treated as evidence. Save or evolve one only after separate permission, keep versions append-only and review the [interactive artifact contract](SPEC.md#records) before linking it from an overview. Running, publishing or deleting a demo remains a separate choice.

## Indexes

Choose one method per vault. Make sure only one writer updates the indexes at a time.

**Markdown only.** The Mentor maintains a short Home table with a course link, completed count, reviews due and link to the current checkpoint. In each Overview, link back to Home and list the profile, checkpoint, lessons newest first, due skills, open errors and next challenge. Reuse the [example structure](examples/obsidian/Home.md) without the generated footer or fictional data. Use ordinary relative links, e.g. `[Japanese](Courses/japanese/Overview.md)` from Home and `[Lesson 1](sessions/0001.md)` from Overview. Include a link back after each lesson's Reflection heading. Keep stable filenames and link to specific lessons across courses only at the learner's request. Update only the selected course and its Home row. Show completed plan steps separately from independent skill evidence. Choose a neutral course ID because it stays visible in links. While an assessment is active or due, use the ID instead of the display title, keep lesson links generic and hide prior grades, errors and other clues. Before the first lesson, verify the round trip through the checkpoint instead. When a lesson exists also follow its link back.

**Optional generated indexes.** With Python 3.9+ you can ask the Mentor to use the commands below for your vault, subject to your host's permissions. No package installation is necessary. Start in an empty study folder or a vault that already uses generated indexes.

```sh
python3 tools/vault.py new japanese "日本語"
python3 tools/vault.py new design "Design"
python3 tools/vault.py new rust "Rust"
python3 tools/vault.py new french "Français"
```

From the checkout these commands create empty 0.4 records under `~/Academy`. From another working directory the fallback is its local `Academy` folder. If an Academy folder already exists in the checkout, the tool asks for an explicit destination. Choose the same explicit `--vault PATH` for every operation when using a custom folder or an existing in-repository vault. No records are moved automatically. Fill in each profile with your Mentor. Keep the first heading as the course title. Write one action and success condition per checklist row under `## Milestones` in PROFILE. For example:

```md
## Milestones

- [x] Locate an object and explain the particle (session 2).
- [ ] Describe an action without a sentence frame.
- [ ] Confirm a new meeting point in two messages.
```

Mark a step complete only after checking its criterion. Edit the **profile** to revise the plan. On refresh the 0.4 overview shows the checklist, count, an expandable Mermaid roadmap for two or more steps, and the latest lesson behind each skill. The checklist stays readable without diagram support. The graph follows list order, so put prerequisites first. During a due or active assessment the overview offers a neutral starting point. The underlying personal notes remain accessible. Keep any answer key out of the active prompt.

The `Course status` in PROFILE controls follow-up. At completion keep the history and set `completed`. Change it to `maintenance` only with consent. The course then suggests one review when opened. To stop, restore `completed`. Status changes need no extra lesson. Keep paused practice on file without prompting a graduate to resume it. For a vacation or a skipped review use [Review holds](SPEC.md#scheduling) in NEXT. Counts reflect eligible reviews. Run an authorized refresh after a dated hold expires to update saved index pages. Follow [the protocol](SPEC.md#scheduling) for outstanding work.

After the Mentor writes a lesson or checkpoint, update and verify the two kinds of index.

```sh
python3 tools/vault.py refresh
python3 tools/vault.py check
```

The helper reads local teaching records across the vault. Get permission for this scope first. With permission for only one course, use that course’s inspector or manually maintain just the permitted view. It uses no network. It will refuse to replace edited pages or hand-maintained indexes. Store personal annotations in separate notes, outside the reserved sessions folders. To recover, preserve your custom page under a new name, then refresh. If a record is incomplete, fix the unfinished save before refreshing. Never duplicate a session just to rebuild an index.

To use another dedicated folder, pass `--vault PATH` before the command. Only the default `Academy/` folder at the project root is covered by this project's vault ignore rule. Avoid putting private notes elsewhere in a public checkout.

## Already using version 0.1?

You can continue in the original `.academy/` folder. For a visible copy, first pause the old course, back it up and run the following from the project root with your own course ID and title.

```sh
python3 tools/vault.py import-legacy spanish "Español"
python3 tools/vault.py check
```

The importer validates a staged copy and builds its overview before publishing the course folder. If publication succeeded but Home failed, run refresh after addressing the index issue. Do not retry the import under a different name. The old course and new vault must be separate. Writes under an `examples` directory are refused. Moving the last course out allows an existing generated Home to refresh to an empty list.

The importer copies the profile, checkpoint and numbered lessons. It prepends the chosen display title to the copied profile. The original stays untouched. Move any additional personal attachments privately and check their links. Verify the last attempt and highest hint in the new course. Resume in only one copy. Older lessons can lack return links. Use the [doctor](tools/README.md#progress-and-readiness) for warnings and the [upgrade procedure](SPEC.md#8-compatibility-and-evolution) only if you choose to adopt the new format. Without Python, copy those same records manually to a new course directory and ask the Mentor to maintain its indexes in Markdown.

[Storage and privacy](PRIVACY.md) · [Record format](SPEC.md#records) · [Obsidian vault help](https://help.obsidian.md/Getting+started/Create+a+vault) · [Markdown links](https://help.obsidian.md/links)
