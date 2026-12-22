# Guides

Guides tell SDLC how you want work done. Use project-setup to choose or write them, or to draft one approved change to named guides without a full setup. You can keep rules in a guide or point it at an existing document in your repository.

## The seven guides

| File | What it controls |
| --- | --- |
| `engineering-best-practices.md` | Engineering and code review rules. |
| `test-guide.md` | Test design, coverage and review, how many runs size a flaky test, and flake sweeps; formal-modelling practices. |
| `doc-writing-guide.md` | Documentation content, location and style, and which changelogs are edited directly. |
| `build-commands.md` | Compile, lint, unit and integration test commands for each code folder; optionally model checking. |
| `release-guide.md` | Release process, permissions and human approvals. |
| `bug-writing-guide.md` | Bug report format used by write-bug and define-bug. |
| `research-guide.md` | Sources, depth, evidence, Report shape, human involvement and work after acceptance. |

## Where guides go

Check code guides (engineering rules, tests and build commands) into the repository so every contributor gets them, whether they use SDLC or not. Keep settings, reused generic guides and pointers to repository guides on your host, in the Project Folder's `.sdlc/` or `~/.sdlc/`, so repositories stay free of SDLC setup.

SDLC reads a named guide from the main checkout's `.sdlc/`, then parent `.sdlc/` folders, then `~/.sdlc/`. Outside a repository, the walk starts at the current code folder. Work in a worktree still reads guides from the main checkout, so unfinished guide changes do not govern their own review.

Copies **combine cumulatively**; a nearer file does not replace an inherited one. You settle conflicts. With no user copy anywhere in the walk, SDLC uses `~/.sdlc/<name>-default-fallback.md`. For example, the fallback for `test-guide.md` is `test-guide-default-fallback.md`. One exception: when your own test guide says nothing about flake sweeps, SDLC still runs the fallback's sweep; say in your guide if you want a different one or none. Installed fallback files are replaced on upgrades; put your own rules in the user guide filename.

Put shared Project guidance in `<Project Folder>/.sdlc/`, code-folder-specific guidance in that folder's `.sdlc/`, and personal defaults in `~/.sdlc/`. Project-wide release and research guidance belongs in the Project Folder's `.sdlc/`, even without a code folder. A shared Research store still uses the requesting Project's research guide.

## Respected rules

Every agent follows your rules: every guide, the files guides point to, documented product design and your recorded directions, such as approved Idea or PRD text and Tweak behaviour you stated or confirmed. Documented product design is the design your Project's docs and SRDs describe. Only you change or waive one of these rules, so agents never decline a finding that work breaks one, however small, locked file or not. Agents follow your program manager's direction the same way: the behaviour it scoped for a Tweak you didn't ask for, which it may change too, because you handed it that scope. Within the scope of an Idea's approved PRD, though, the software design (what an SRD covers) that docs and SRDs describe, an earlier accepted Idea's included, is not one of these rules, apart from your directions it records; guides and the files they point to stay yours even where they set software design. The Managing Intelligence changes that design and has write-srd record the change on that Idea's SRD. A waiver of any of these counts only when a ticket the work belongs to records your approval, with its date, under `## Guide exceptions`, so later agents can check it. Put directions meant for later work into a guide or a file it points to, because agents read guides, not every ticket.

## Locked files

Agents never edit a file the `locked_files` setting lists, by default both settings files and every guide copy that holds rules itself, so no agent rewrites the rules its work is judged by. A pointer guide isn't locked; list a file a guide points to if you want it locked too. Agents report the change they need, with its text. An AI Managing Intelligence tells you why, then makes the edit itself once you approve; your host may enforce this with read-only sandboxes and a permission prompt only you answer. A branch that changes a locked file merges only with your recorded OK.

## Example: point to repository guidance

For a checkout named `shop` under your Project Folder, point `<Project Folder>/.sdlc/test-guide.md` at its testing guide:

```markdown
Read ../shop/docs/testing.md for this repository's testing rules.
```

Relative paths resolve from the pointer file's folder; absolute paths work too. Project Templates write absolute pointers for linked guides so the link works from each Project. In skill instructions, `guide:test-guide.md` means this whole lookup, and `guide:build-commands.md ## Unit tests` selects a named section.

## Build and release requirements

For each code folder, `build-commands.md` needs `## Compile`, `## Lint`, `## Unit tests` and `## Integration tests`, each with a runnable command or `none` and a reason, plus a blocking wait and a non-blocking status check for any Build Command, `## Model check` included, that runs outside the session. A shared guide identifies each folder's commands. Optional `## Fast checks` says how to test only what changed and names quick repo-wide guards, which agents run before reviews and commits instead of the full suites; each building skill says when the full suites run. `## Model check` names the modelling language, checker command and parse-only command when needed, and optionally the time cap for gating checker runs, a longer one for during-build runs and a symbolic checker for inductive checks; with your own test guide, copy in the default's whole section for that checker, or model-writer stops. The build fallback asks you to supply real commands.

Your release guide must say what agents may do without a human, which steps require whose approval, and the release process, including its checks. Cover pushing, tagging and publishing explicitly so agents know their permissions. Release commits its version and changelog updates on a release branch on top of the work it releases, so let your process create that branch and approve that commit. Release publishes exactly the commit your process approves, then merges it into your main branch, fast-forwarding only when main hasn't moved, so main's newer work never ships unapproved. If your docs say which versions of other tools a release works with, name the one doc that says it, your "works with" spot: before publishing, release updates it and stops on a stale version statement or a pairing stated elsewhere instead of pointing to it, so users never read an old pairing. Name any command that checks those statements, so release runs it instead of re-checking by hand, and let the spot point to where a paired tool publishes which versions it works with, because a restated version goes stale when that tool releases. The shipped fallback permits local commits and merges only and defines no release process; release stops until you supply one through project-setup. An AI acting as Managing Intelligence cannot give an approval reserved for a named human.

By default, for a changelog you keep by hand, each change adds one note file in `changelog.d/` beside it instead of editing the changelog, and release joins the notes into the changelog, so merging a release branch back never files unreleased changes under a shipped release. Before adopting this, move any unreleased entries into notes while no release branch is open.

If your release branches never merge back into a main branch that has moved, your doc-writing guide can choose direct edits for a changelog instead: each change edits the changelog, release files the unreleased entries under the version, and release merges back only by fast-forward, otherwise leaving main as it was for you to settle. Before switching, join any notes into the changelog while no release branch is open.

In either style, branch a fix that a still-open release branch must ship off that branch, and let it reach main only through the release's merge back, not its own merge, so main never gains the release's unpublished commits and a note is listed once.
