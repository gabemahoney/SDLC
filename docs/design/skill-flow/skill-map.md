# Skill flow: skill map

Draft for the User's review, before any skill text is written. It shows the new top-level skill, skill-writing-skill, and the skills it calls, in call order, with loops. The design only adds the Skill kind and its flow; the Idea, Tweak and Bug flows stay exactly as they are.

## Choosing a Skill

When asked to do something new, a bot first picks Idea, Tweak, Bug or Skill. It files a Skill if the problem can be solved primarily by writing, changing, adding, removing or rewiring skills, even with a little code. Anything else is an Idea, Tweak or Bug as today, and an Idea may still change or rewire skills as part of its work. An unclear case goes to the User before filing.

## What a Skill is

A Skill is a ticket for new or changed text that Agents follow. Its body says what Agents should do differently and why, which skills, prompts or guides change, and its acceptance scenarios: situations an Agent meets and what it should then do. The User approves it once before work starts, as for a Tweak. A Skill has no PRD or SRD. When the Project has no skill map yet, or the Skill changes it, skill-writing-skill first writes a map like this one for the User to approve.

## A Skill's code part

An Idea's work is mostly code and may include some wording, which a writer following the skill-writing method does. A Skill mirrors that. Its work is mostly wording, done by skill-writer, and skill-writing-skill can launch one code-writer, reviewed by code-review, for a small code part, such as a script the skill runs or a test that loads its text. The code part gets a Tweak's checks: the tests the test guide asks for, the commit check and a full unit run before commit. If it needs a design decision or grows past one area, the flow stops, because that code is its own Tweak or Idea.

## Called skills stay caller-agnostic

skill-writer and skill-review never name or list the skill that calls them, and the changes to code-writer and code-review add no caller names. Each takes its ticket and reports to whoever launched it, because a called skill never needs its caller and naming one makes Agents try to load it. So the graphs show calls only from caller to callee, and each loop is the caller calling again.

## Skill map

The skill map is kept with the Project. The Skill flow starts with the map check: if there is no map yet (a brand new Project) or the Skill adds, removes or rewires skills, the Managing Intelligence starts a map Run, then a build Run; otherwise it starts the build Run straight away. Each Run has its own graph.

Green: new. Yellow, dashed border: changed. White: unchanged. Grey: not a skill. Solid arrows are launches, numbered in call order. A box's title says which calls skill-writing-skill repeats, so every loop belongs to the caller. Dotted arrows mean "loads as its method".

### Map Run

Only in two cases:

- **No map yet:** the map shows the new top-level skill and everything it calls, in order.
- **The Skill changes the map:** the map shows the Project's skill tree as it is today, with the added, removed and rewired parts marked new, changed or unchanged, as this map does.

```mermaid
flowchart TD
  MI["Managing Intelligence"]:::other
  SS["skill-writing-skill<br/>map Run"]:::newSkill
  subgraph LOOPM ["skill-writing-skill repeats M3 and M4 until fixed"]
    SW["skill-writer"]:::newSkill
    SR["skill-review"]:::newSkill
  end
  SKW["skill-writing<br/>method skill"]:::unchanged
  BR["skill-writing-skill<br/>build Run"]:::newSkill

  MI -->|"no map yet, or the Skill<br/>adds, removes or rewires skills"| SS
  MI -->|"map unchanged"| BR
  SS -->|"M1. draft map<br/>M3. fix map"| SW
  SS -->|"M2. review map<br/>M4. re-check fixes"| SR
  SW -.->|"loads"| SKW
  SR -.->|"loads"| SKW

  classDef newSkill fill:#d9f2d9,stroke:#2e7d32,stroke-width:2px,color:#000
  classDef unchanged fill:#ffffff,stroke:#555555,color:#000
  classDef other fill:#eeeeee,stroke:#888888,color:#000
  style LOOPM fill:#f3f5fb,stroke:#7f8bb3,color:#000
```

- **M1.** skill-writer drafts the map: the skills the Skill adds or changes, which calls which, in what order, with loops.
- **M2.** skill-review reviews the map against the Skill and the Project's existing skills.
- **M3–M4.** skill-writer fixes accepted findings and the same skill-review re-checks, until none remain.
- **Then** skill-writing-skill attaches the map to the Skill and hands off. The User approves it before the build Run.

### Build Run

After the User approves the Skill, and its map if a map Run drew one.

```mermaid
flowchart TD
  MI["Managing Intelligence"]:::other
  SS["skill-writing-skill<br/>build Run"]:::newSkill
  subgraph LOOPB ["skill-writing-skill repeats 4 and 5 until fixed, and 4 to 6 after a failed trial"]
    CW["code-writer"]:::changed
    SW["skill-writer"]:::newSkill
    SR["skill-review"]:::newSkill
    CR["code-review"]:::changed
    TA["trial Agent<br/>runs the changed skill<br/>from the worktree"]:::other
  end
  SKW["skill-writing<br/>method skill"]:::unchanged

  MI -->|"after the User approves<br/>the Skill and any new map"| SS
  SS -->|"2b. code part, if any<br/>4. fix code"| CW
  SS -->|"1. approach<br/>2a. write text<br/>4. fix text"| SW
  SS -->|"3a. review wording<br/>5. re-check fixes"| SR
  SS -->|"3b. review code<br/>5. re-check fixes"| CR
  SS -->|"6. each safe<br/>acceptance scenario"| TA
  SW -.->|"loads"| SKW
  SR -.->|"loads"| SKW

  classDef newSkill fill:#d9f2d9,stroke:#2e7d32,stroke-width:2px,color:#000
  classDef changed fill:#fff4c2,stroke:#b38600,stroke-width:2px,stroke-dasharray:5 3,color:#000
  classDef unchanged fill:#ffffff,stroke:#555555,color:#000
  classDef other fill:#eeeeee,stroke:#888888,color:#000
  style LOOPB fill:#f3f5fb,stroke:#7f8bb3,color:#000
```

- **1.** skill-writer reports its approach: the files it will change, the rules they hold and every file that relies on them. skill-writing-skill records it, then takes any proposal, as the Proposals rule says.
- **2.** In parallel: (a) skill-writer writes the text, one per group of files when the change is large; (b) code-writer writes the code part and its tests, when there is one. skill-writing-skill then runs the commit check.
- **3.** In parallel: (a) skill-review reviews the whole wording change, walking each flow it takes part in end to end; (b) code-review reviews the code part.
- **4–5.** Fix rounds: skill-writing-skill sends accepted findings to the writer that owns the files, and the same reviewer re-checks the fixes, until none remain.
- **6.** A fresh trial Agent runs the changed skill from the worktree on each acceptance scenario that is safe to run there. A failure starts another fix round. skill-review's walk in step 3 covers scenarios that aren't safe to run, such as ones that push or release.
- **7.** skill-writing-skill runs a full unit run if code changed, commits, and hands the Skill back for acceptance.

### New and changed skills

| Skill | Status | Role here |
|---|---|---|
| skill-writing-skill | new | Top-level skill of the Skill flow: a map Run when there is no map or the Skill changes it, then the build Run. |
| skill-writer | new | Writes a skill map or Wording work for the ticket it is given, following skill-writing. |
| skill-review | new | Reviews a skill map or Wording work against skill-writing, walking each affected flow end to end. |
| code-writer | changed | Gains a Skill's code part, taken as it takes a Tweak. Its Idea, Tweak and Bug work stays as it is. |
| code-review | changed | Gains a Skill's code part, reviewed as it reviews a Tweak. Its Idea, Tweak and Bug work stays as it is. |
| skill-writing | unchanged | The method skill-writer and skill-review load. |

Outside this map, write-idea, configure-worktree, release and the workflow files gain the Skill kind, with no change to how they handle Ideas, Tweaks and Bugs. That comes with the skill text.

## Open questions

1. **Name.** The User named it skill-writing-skill, but skill-writing is already the method skill every wording writer loads, and the near-match may confuse Agents. Recommendation: build-skill, matching build-tweak.
2. **Where Skills live.** Recommendation: in the Ideas store with a `skill` mark, as Tweaks carry a `tweak` mark, so no new store, statuses or setup are needed.
3. **When a map is needed.** Recommendation: the Project keeps one skill map. A map Run happens only when there is no map yet or the Skill adds, removes or rewires skills; otherwise the Skill goes straight to the build Run. A Skill too big for one review splits into several Skills with Dependencies, so the flow needs no Plan or Epics.
4. **How much code, and where it is recorded.** The User said the Skill skill can spawn a code worker "for a few tickets". Recommendation: record the code part on the Skill itself, as a Tweak records its change, up to a Tweak's size (one area, no design decision). Bigger code becomes its own Tweak or Idea that the Skill depends on, so no new child tickets are needed.
5. **Trial runs.** Recommendation: run every acceptance scenario that is safe to run from the worktree, because tests can't show a skill works but running it can. skill-review walks the rest by reading.
