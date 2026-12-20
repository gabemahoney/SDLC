# Skill flow

Draft for the User's review, before any skill text is written. It adds the Skill kind and its flow; the Idea, Tweak and Bug flows stay exactly as they are.

## Choosing a Skill

A human says they want to achieve a goal. The bot loads SDLC and picks Idea, Tweak, Bug or Skill. It picks Skill if the problem can likely be solved mostly with skills, even with a little code. Anything else is an Idea, Tweak or Bug as today, and an Idea may still change skills as part of its work. An unclear case goes to the human before filing.

The bot files a Skill ticket that records the goal in the human's words. Every later check of intent goes back to it.

## The flow

```mermaid
flowchart TD
  GOAL["Human states a goal"]:::other
  PICK{"Bot loads SDLC:<br/>Idea, Tweak, Bug or Skill?"}:::other
  ITB["Idea, Tweak or Bug flow,<br/>as today"]:::other
  MAP["1. Bot drafts the skill map,<br/>following skill-map"]:::newSkill
  HMAP["Human checks the map"]:::other
  BUILD["2. Bot builds the skills,<br/>following skill-writing,<br/>itself or across workers"]:::unchanged
  REV["3. One reviewer checks the build,<br/>following skill-review"]:::newSkill
  TRIV{"Bot: is the<br/>feedback trivial?"}:::other
  FIX["Bot fixes the findings,<br/>following skill-writing"]:::unchanged
  FINAL["4. Human's final review"]:::other

  GOAL --> PICK
  PICK -->|"Idea, Tweak or Bug"| ITB
  PICK -->|"Skill"| MAP
  MAP --> HMAP
  HMAP -->|"asks for changes"| MAP
  HMAP -->|"approves"| BUILD
  BUILD --> REV
  REV --> TRIV
  TRIV -->|"no"| FIX
  FIX --> REV
  TRIV -->|"yes"| FINAL

  classDef newSkill fill:#d9f2d9,stroke:#2e7d32,stroke-width:2px,color:#000
  classDef unchanged fill:#ffffff,stroke:#555555,color:#000
  classDef other fill:#eeeeee,stroke:#888888,color:#000
```

Green: follows a new skill. White: follows an existing skill. Grey: a decision or a human step.

1. **Map.** The bot loads skill-map, which tells it how to build the skeleton: which skills exist, which calls which, in what order. If the Project already has a map, the bot starts from it and marks what is new, changed or removed. skill-map also tells the bot how to show the map to the human, as a mermaid graph with a short list of what each skill does. The human and the bot iterate, the bot still following skill-map, until the human approves. The approved map becomes the Project's map and is the go-ahead to build.
2. **Build.** The bot writes the skills following skill-writing, the method skill Apiary already has. It writes them itself or spreads them across workers, whichever suits the size of the change. For a small code part, such as a script a skill runs, it can launch one code-writer; that code gets a Tweak's checks.
3. **Review.** One reviewer, following skill-review, reads the whole build against the approved map and the Skill ticket, and reports:
   - **Bad logic:** for example, skill A calls skill B, but skill B doesn't exist.
   - **Overly wordy** text.
   - **Undefined terms.**
   - **Style breaches:** places where the text breaks skill-writing's own advice.
   - **Contradictions,** within a skill or between skills.
   - **Intent breaches:** places where the skills don't do what the Skill ticket asked for.

   The bot fixes the findings it accepts, and the reviewer checks again. This loops until the bot decides the remaining feedback is trivial.
4. **Final review.** The human reviews the finished skills and accepts the Skill or asks for changes.

## New and changed skills

| Skill | Status | Role |
|---|---|---|
| skill-map | new | How to draft a Project's skill map, mark changes to an existing one, and show it to the human. |
| skill-review | new | One review of built skills for the six checks above. Reports to whoever launched it and names no caller. |
| skill-writing | unchanged | The method the bot and its workers follow to write the skills. |
| code-writer | changed | Gains a Skill's small code part, taken as it takes a Tweak. Its Idea, Tweak and Bug work stays as it is. |

Outside these skills, the workflow files, write-idea, configure-worktree and release gain the Skill kind, with no change to how they handle Ideas, Tweaks and Bugs.

## Open questions

1. **Where Skills live.** Recommendation: in the Ideas store with a `skill` mark, as Tweaks carry a `tweak` mark, so no new store, statuses or setup are needed.
2. **A Skill that leaves the map unchanged,** such as rewording inside one skill. Recommendation: the bot still loads skill-map and shows the existing map with nothing marked, so the human confirms the scope in one step.
3. **How much code.** Recommendation: up to a Tweak's size (one area, no design decision), recorded on the Skill ticket. Bigger code becomes its own Tweak or Idea that the Skill depends on.
4. **Trial runs.** An earlier draft had a fresh Agent run the changed skills on test scenarios before the human's final review. This flow drops them. Recommendation: leave them out for now and add them back if final reviews keep finding skills that don't work when run.
