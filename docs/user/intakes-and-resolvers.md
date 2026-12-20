# Intakes and resolvers

An **intake** tells write-idea, write-tweak, write-bug or write-skills how to turn your input into a ticket. A **resolver** tells write-prd or define-bug how to read the ticket's original source, called a Source Reference. The intake skills also accept plain text describing the work or defect, unless you set `intake_required: yes`; then a new ticket needs input the intake takes, so with the GitHub intake you open an issue first. A fix, design or implementation you suggest, even in answer to a skill's question, stays off the ticket unless you state it as a requirement, so it doesn't steer planners or fixers; the Managing Intelligence keeps it, and write-prd, write-srd, fix-bug, build-tweak and research compare their own work with it before any adopts it. Outcomes and constraints you set, a Tweak's behaviour you confirm as required, and your decisions in answer to the skills' questions go on the ticket.

## Choose files

Set `new_idea_intake` and `new_bug_intake` independently to the chosen file's absolute path in either [settings file](settings.md). `new_skills_intake` is optional and does the same for Skills tickets; unset, they use the shipped interview intake. The shipped choices are:

| File under `~/.sdlc/` | Use |
| --- | --- |
| `install/intakes/interview.md` | Takes any input, including nothing, and asks questions until the work is clear. |
| `install/resolvers/github.md` | Takes a GitHub issue URL as an intake; also resolves GitHub Source References. |
| `install/resolvers/file.md` | Resolves a file Source Reference by reading it, finding a ticket's file through the ticket protocol. It has no intake instructions. |

`resolvers` is optional: add or override a source kind with a `<kind>: <absolute path>` line under `## resolvers`. GitHub URLs use `github`; file paths use `file`. A kind without a mapping uses `~/.sdlc/install/resolvers/<kind>.md`, even when the setting is unset. If neither a mapping nor a shipped resolver exists, the Run stops. The selected file and its prerequisites must be available. Where plain text is accepted, a chat message, such as on Slack, needs no resolver: give write-idea, write-tweak, write-bug or write-skills its words, and the ticket states what it asks in plain paraphrase, citing the message's channel and timestamp or link, without pasting the message or any suggestion in it.

## Example: GitHub Issues

Install the GitHub CLI and give it access to the repository whose issues you want to read. Put this in your Project settings, replacing `/home/you` with your home folder:

```text
new_idea_intake: /home/you/.sdlc/install/resolvers/github.md
new_bug_intake: /home/you/.sdlc/install/resolvers/github.md
```

Run project-setup to check the files and prerequisites, then give write-idea, write-tweak, write-bug or write-skills an issue URL. The intake records the issue's facts and URL on the ticket, leaving out any fix or design it proposes. write-prd or define-bug, once it has recorded its own draft or findings, later reads it through the `github` resolver; downstream skills use the ticket's established requirements.

## Write your own

Your intakes live in `~/.sdlc/intakes/` and your resolvers in `~/.sdlc/resolvers/`. Installing or upgrading SDLC never writes there, so your files stay as you left them, just like [Project Templates](../project-templates.md). The shipped files under `~/.sdlc/install/` are replaced on installation.

Create the user folder and write a Markdown file, or copy a shipped file there to customize it. An intake describes its accepted input and how to prepare the ticket. A resolver describes how to identify and read its source kind. Include prerequisites such as a CLI, login or file access so setup can check them. A file serving both roles needs both sets of instructions.

Set the intake path or resolver mapping to your file's absolute path. A resolver named `support.md` needs an explicit `support` entry; its filename alone does not register it. A Project `resolvers` block replaces the home mapping, so include every custom or overridden kind you want to keep; unmapped kinds still use shipped resolvers.
