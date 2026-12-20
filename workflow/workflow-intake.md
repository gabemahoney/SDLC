# SDLC workflow: intakes and Resolvers

## Intakes and Resolvers

Your intakes live in `~/.sdlc/intakes/` and your Resolvers in `~/.sdlc/resolvers/`. `install.sh` never writes there, so they survive SDLC upgrades. Shipped files live in `~/.sdlc/install/intakes/` and `~/.sdlc/install/resolvers/` and are replaced on installation.

Set `setting:new_idea_intake` and `setting:new_bug_intake` to the chosen file's absolute path, so each intake can use a shipped or user file. `setting:new_skills_intake` does the same for Skills tickets and is optional: unset, write-skills uses `~/.sdlc/install/intakes/interview.md`, so existing Projects need no new setup. `setting:resolvers` is optional: add one `<kind>: <absolute path>` line for each custom or overridden Source Reference kind, so Projects can use their own instructions while keeping shipped Resolvers. For example:

```text
## resolvers
support: /home/you/.sdlc/resolvers/support.md
```

Use the mapped file when the kind has an entry; otherwise use `~/.sdlc/install/resolvers/<kind>.md`, including when `setting:resolvers` is unset, so existing Projects can read shipped source kinds without new settings. Stop if neither a mapping nor a shipped Resolver exists, because the source has no reading instructions. Check the selected file and its prerequisites before using it, because access depends on the source.

`setting:intake_required` is optional. At `yes`, write-idea, write-tweak, write-bug and write-skills file a new ticket only from input its intake takes, and return any other input, a chat message included, to the Managing Intelligence to open the intake's source first, such as a GitHub issue it opens itself, and rerun with its link, because the Project wants every ticket to start from that source. Unset or `no`, they also take plain text and chat messages, so existing Projects keep working.

Where plain text is taken, a chat message, such as on Slack, needs no Resolver: the Managing Intelligence gives write-idea, write-tweak, write-bug or write-skills its words, and they record its channel and timestamp or link as its Source Reference and paraphrase what it asks on the ticket, as `~/.sdlc/install/workflow.md`'s Tickets carry the information says, leaving out any proposal as its Proposals says. A chat Source Reference is a citation only: later skills skip it when reading Source References and take the requirement from the ticket, because Agents can't read chat.
