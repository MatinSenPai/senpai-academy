# Your course and your data

The public project contains instructions, templates, fictional examples and an optional local checker. It has no hosted account system or telemetry. **Your agent is a separate service.** Text and files it reads may be sent to a provider, retained in conversation history or synced by your device. Check the host's data settings before sharing private work.

## Choose a storage mode

- **Chat only.** Say “Don't write course notes. Give me a brief handoff when we stop.” Your host may still retain the conversation.
- **Local notes.** After permission, the Mentor keeps a goal, attempts, hint levels, evidence, teaching notes and review queue outside the checkout in `~/Academy/Courses/<id>/` or a custom folder. Existing local courses can stay in place. Other users or agents with access to that folder can read them. The files are ordinary text, without encryption supplied by this project.
- **Peer review.** Agree to the recipient and scope first. Pass the smallest example that supports the review. Leave personal history and earlier grades out of a blind review.

## Before publishing anything

Use a private working copy for study. This repository ignores the root `Academy/`, legacy `.academy/`, Obsidian settings and trash folders for ordinary Git staging. Ignoring does not untrack files already in history, protect manually created archives, stop forced staging or cover copies you make elsewhere. Keep artifacts in the chosen private workspace. Preview the exact fields before transferring anything to another course. Export and publication need distinct permission. Check the staged file list before committing. Never post a real dossier, raw logs, secrets or screenshots containing private information to an issue.

To move a course, privately copy its course folder after pausing. Bring the entire Academy folder to preserve all courses and their index. To correct it, inspect the relevant entry, keep only the evidence needed and update subsequent review dates. To remove local records, first confirm the exact course and whether a backup is wanted. Copies in backups, older conversations or other services have separate retention controls.

The examples in this project are fictional. For a public contribution, recreate the behavior with a small invented case. Avoid including even anonymized details that could identify a learner.

**Obsidian.** Home exposes course titles, lesson counts and due counts to anyone with access to that vault. Vault-wide indexing also reads those course records. Keep different learners in separate vaults. External folders, backups and sync providers have their own controls. Never study in the tracked example folder.

## Software updates

An optional [weekly reminder](UPDATES.md) uses one date outside the project. Enabling it does not authorize network requests. Checking a release contacts GitHub only on request. The optional update helper never reads a course or sends a learner identifier. Downloading a starter requires separate permission and goes to a new folder. Declining a check, reminder or update leaves study available.
