# bees Ticket System Protocol File

## Prerequisites

Tickets live in bees, and you know how to use it. bees only shows a hive to commands run inside that hive's scope, so run them from the Project Folder or a folder under it. Shared Research has its own scope, set when it was created.

## Create or check stores

Each store is a hive scoped to the Project Folder. Find Research by `setting:research_location`, because a shared hive may have another name. Give each hive these child tiers, because SDLC skills expect them:

- **Ideas:** Doc.
- **Plans:** Epic, then Task, then Subtask.
- **Bugs:** none.
- **Research:** Report.

Every hive's statuses are `draft`, `defined`, `active` and `done`, and Bugs also have `invalid`, because the skills move tickets through exactly these.

## SDLC records in bees

Keep every ticket title you write to a few words, like an email subject line, with details in the body, so ticket lists stay readable.

When a skill says to:

- **Update a ticket section:** change it with `edit-ticket-body`, or add to the body's last section with `append-ticket-body`, because both leave the rest of the body alone. `update-ticket --body` replaces the whole body, so use it only to rewrite the whole ticket, keeping every other section. Keep one writer per ticket at a time, so no update is lost.
- **Add a Dependency:** use bees dependencies. Both tickets must be the same tier.
- **Add an Association:** bees has no field for it, so record the related ticket's ID, and its hive path for shared Research, under `## Associations` on both tickets.
- **Add a Source Reference:** record the intake URL or absolute file path under `## Source References`, citing a ticket's file as below, because skills read it from there.
- **Attach a file:** bees has no attachments, so copy files into an `artifacts/` folder beside the ticket's own file and link them under `## Artifacts`, cited as below. Don't name folders or files after ticket IDs, because bees can mistake them for tickets.
- **Cite a ticket's file:** write the ticket's ID and the file's path inside that ticket's folder, such as `b.vur: artifacts/probe.sh`, never an absolute path, because bees moves an archived ticket's folder into its hive's `cemetery/`. When a cited path is missing, look the ticket up by ID; bees' archive hints give its new hive and file path.
- **Set a Thinking Level:** use a `thinking_level:<label>` tag, replacing any old one.
- **Mark a Tweak:** use a `tweak` tag.
- **Mark a Skills ticket:** use a `skills` tag. File each child ticket under it in the Doc tier, tagged with its kind: `new-skill` or `change-skill` for a markdown ticket, `new-code` or `change-code` for a coding ticket, `new-doc` or `change-doc` for a documentation ticket.
- **Mark a Skills ticket's goal or plan approval, or a Bug's `xhigh` approval:** use an `approved:goal`, `approved:plan` or `approved:xhigh` tag.
- **Delete a ticket:** first remove other tickets' Dependency and Association links to it and its children.
- **Retain Research:** keep the Research hive out of automatic archiving, so accepted Reports and artifacts stay readable.
- **Change bees records kept in a repo:** `list-hives` may not list a hive in your checkout at that folder, such as another Project's test hive in your worktree, or may list only the main checkout's copy, where bees would write instead. Then write a temporary bees config such as `{"scopes": {"/**": {"hives": {"<normalized_name from the hive's .hive/identity.json>": {"path": "<the hive's absolute folder in your checkout>"}}}}}` in a new folder of your own under the temporary folder your sandbox lets you write, run the bees CLI with `--config <that file>`, then delete that folder, because editing ticket files directly skips bees' checks, the shared bees config isn't yours to change, and the bees MCP takes no config file. The `/**` scope lets the command run from any folder. Creating a child ticket also writes its parent's file, so count that file among the files you change.

Skills often need a ticket's children (`{stages: [[parent=<id>]], report: [title, ticket_status]}`) and its prerequisites (`{stages: [[id=<id>], [up_dependencies]]}`).
