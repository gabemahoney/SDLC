# SDLC workflow: Protocol File sections

## Ticket system operations

`protocol:ticket.md` defines these named sections, so project-setup can check the ticket system covers what the skills rely on:

- `protocol:ticket.md ## Prerequisites`: the ticket system and how to reach the stores.
- `protocol:ticket.md ## Create or check stores`: the four stores, their child tiers and statuses, including shared Research.
- `protocol:ticket.md ## SDLC records in bees`: how to keep the records that have no direct equivalent in the ticket system: updating one body section, Dependencies, Associations, Source References, attached files, citing a ticket's file, Thinking Level tags, marking a Tweak, marking a Skills ticket and its child tickets, marking a Skills ticket's goal and plan approvals and a Bug's `xhigh` approval, deleting a ticket and its links, keeping Research from automatic archival, and changing bees records kept in a repo.

Plain operations (create, read, find and update tickets, set status) use the ticket system directly.

## Launcher operations

`protocol:launcher.md` defines these named sections so project-setup can check every operation the skills rely on:

- `protocol:launcher.md ## Main Agents and Child Agents`: what each class is and how a Main Agent and its Child Agents communicate: how the Main Agent sends work and follow-ups, and how a Child Agent reports its result and asks a question, so both sides know how to reach the other.
- `protocol:launcher.md ## Reporting to your Main Agent`: how a Child Agent hands back its result.
- `protocol:launcher.md ## Launching a Main Agent`: start the skill assigned by the Managing Intelligence.
- `protocol:launcher.md ## Launching a Child Agent`: start its assigned skill and keep it a child of its Main Agent.
- `protocol:launcher.md ## Resuming a Child Agent`: continue that Child Agent's recorded session.
- `protocol:launcher.md ## Knowing when a Child Agent's state changes`: how the Main Agent learns that a Child Agent has finished, asked a question or stopped, so it never waits on a Child Agent that is already done.
- `protocol:launcher.md ## Stopping a Child Agent`: stop it and verify that it has exited.
- `protocol:launcher.md ## Reading a Child Agent's context`: read or estimate that Child Agent's context fraction.

Each section must give usable instructions, because a heading alone cannot support the agent lifecycle. The file also describes watching both classes and stopping a Main Agent.
