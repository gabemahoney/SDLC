# Skills flow

Draft for the User's review, before any skill text is written. It adds the Skills kind and its flow; the Idea, Tweak and Bug flows stay exactly as they are.

## Choosing Skills

A human says they want to achieve a goal. The bot loads SDLC and first asks one question: is this code or skills?

- **Skills:** the bot files a Skills ticket. A problem that can be treated as a skills problem is one: it is solved mostly by writing or changing skills, even with a little code, whether it fixes a defect, makes a small change or adds something new. Skills here means plain-English text a Project ships or keeps for agents to follow, such as skills, prompts and agent guides.
- **Code:** the bot picks Idea, Tweak or Bug as today, and an Idea may still change skills as part of its work.

An unclear case goes to the human before filing.

The bot files a Skills ticket with write-skills, as write-idea, write-tweak and write-bug file the other kinds. Skills tickets have their own intake setting, `new_skills_intake`, beside the ones for Ideas and Bugs. A Project that hasn't set it gets the shipped interview intake, so existing Projects need no new setup. The ticket records the goal in the human's words, and every later check of intent goes back to it.

A Skills ticket lives in the Ideas store with a `skills` mark, as a Tweak carries a `tweak` mark, so no new store or setup is needed. Its markdown, coding and documentation tickets are its children, each tagged with its kind.

## The flow

```mermaid
flowchart TD
  GOAL["Human states a goal"]
  PICK{"Bot loads SDLC:<br/>code or skills?"}
  ITB["Idea, Tweak or Bug,<br/>picked and run as today"]
  FILE["Bot files the Skills ticket<br/>with write-skills"]
  HGOAL["Human approves the goal"]
  PLAN["1. Bot plans with skills-planner:<br/>the map, a ticket per new<br/>or changed skill or code piece,<br/>shown as one graph"]
  HPLAN["Human checks the plan"]
  SKW["2a. Each markdown ticket:<br/>a worker writes it<br/>with write-skill-file"]
  CODE["2b. Each coding or<br/>documentation ticket:<br/>build-tweak has a code-writer<br/>write it with tests and docs"]
  CREV["code-review checks it;<br/>the Project's checks pass<br/>before the bot commits it"]
  REV["3. One reviewer checks<br/>all the skills<br/>with skill-review"]
  FIX["A worker<br/>fixes the findings<br/>with write-skill-file"]
  FINAL["4. Human's final review"]

  GOAL --> PICK
  PICK -->|"code"| ITB
  PICK -->|"skills"| FILE
  FILE --> HGOAL
  HGOAL -->|"asks for changes"| FILE
  HGOAL -->|"approves"| PLAN
  PLAN --> HPLAN
  HPLAN -->|"asks for changes"| PLAN
  HPLAN -->|"approves"| SKW
  HPLAN -->|"approves"| CODE
  CODE --> CREV
  CREV -->|"findings to fix"| CODE
  CREV -->|"passes"| REV
  SKW --> REV
  REV -->|"feedback not trivial"| FIX
  FIX --> REV
  REV -->|"feedback trivial"| FINAL
```

The bot judges whether skill-review's feedback is trivial; build-tweak handles its own review.

1. **Plan.** Every Skills ticket goes through this step, however small, because the map shows whether another skill relies on what changes. The bot loads skills-planner. It builds the skeleton: which skills exist, which calls which, in what order. It looks for the Project's map at `docs/skill-map.md` in the repo that holds the skills, the same place in every Project, and if it finds one, starts from it and marks what is new, changed or removed. If the map is missing but skills exist, it asks the human whether to make a new map or to point it to the existing one. It then decides the work and files one ticket per piece under the Skills ticket, each one of four kinds: make a new skill, change an existing skill, make a new code piece, or change an existing code piece. A coding ticket is at most a Tweak's size: one area, with no design decision left open. Code that needs a design decision becomes its own Idea that the Skills ticket depends on. The human judges at approval whether the plan holds too much code to be a Skills ticket. It shows the human the whole flow as one mermaid graph, with a short list of what each ticket does. The human and the bot iterate, the bot still following skills-planner, until the human approves. The approved plan is recorded on the Skills ticket and is the go-ahead to build. Tickets don't last, so the build writes the approved map to `docs/skill-map.md` on the Skills ticket's branch, where it merges with the skills it describes.
2. **Build.** Markdown tickets (new or changed skill), coding tickets (new or changed code piece) and documentation tickets (new or changed doc) can run at the same time.
   - **(a) Skills.** The bot launches a worker on each markdown ticket with write-skill-file, as it launches one per ticket in the other flows. The worker writes following skill-writing, the method skill SDLC already has.
   - **(b) Code.** Each coding ticket gets SDLC's full code loop at a Tweak's size. The bot launches build-tweak on it: a code-writer writes the change with its tests and docs, code-review reviews the whole change against the Project's engineering guides, or the defaults if the Project has none, and the Project's checks pass before the bot commits it. The code-writer fixes the findings and the reviewer checks again.
   - **(c) Docs.** Each documentation ticket is built the same way, through build-tweak, whose writer and reviewer follow the Project's doc writing guide. A markdown ticket changes only skill text, so each doc the skills leave wrong gets a documentation ticket.
3. **Review.** One reviewer, following skill-review, reads all the skills against the approved plan and the Skills ticket, and reports:
   - **Bad logic:** for example, skill A calls skill B, but skill B doesn't exist.
   - **Overly wordy** text.
   - **Undefined terms.**
   - **Style breaches:** places where the text breaks skill-writing's own advice.
   - **Contradictions,** within a skill or between skills.
   - **Intent breaches:** places where the skills don't do what the Skills ticket asked for.

   The bot fixes the findings it accepts, and the reviewer checks again. This loops until the bot decides the remaining feedback is trivial.
4. **Final review.** The human reviews the finished skills and code, running A/B tests of their own if they want them, and accepts the Skills ticket or asks for changes. On acceptance the bot writes the ticket's retrospective, as it does for an Idea, Tweak or Bug.

A Skills ticket and its child tickets are `draft` until the human approves the plan, then `defined`, `active` while built and `done` when the human accepts. The human approves the goal before planning and the plan before building, and nothing is built on a `draft` Skills ticket. A change of scope after approval returns the Skills ticket to `draft` for the human's approval of the revised goal and plan, or of the plan alone.

## New skills

| Skill | Status | Role |
|---|---|---|
| write-skills | new | Files a Skills ticket with the goal in the human's words. |
| skills-planner | new | How to draft or update a Project's skill map, file a ticket for each new or changed skill or code piece, and show the whole flow to the human. |
| write-skill-file | new | The job a launched worker follows to write one markdown ticket: what to read, where to write and the report. It writes following skill-writing. |
| skill-review | new | One review of built skills for the six checks above. Reports to whoever launched it and names no caller. |
| skill-writing | unchanged | The method write-skill-file's workers follow to write the skills. |

Outside these skills, the workflow files, project-setup, build-tweak, configure-worktree, teardown-worktree and release gain the Skills kind, with no change to how they handle Ideas, Tweaks and Bugs.

## Example: skills-planner's plan for this design

What skills-planner might show the human if this design were itself filed as a Skills ticket. Arrows are calls, numbered in order.

```mermaid
flowchart LR
  BOT["Bot<br/>follows the workflow files<br/>(change)"]
  WS["write-skills<br/>(new: files Skills tickets)"]
  SP["skills-planner<br/>(new)"]
  CW["configure-worktree<br/>(change: Skills worktrees)"]
  SKW["skill-writing<br/>(unchanged)"]
  WSF["write-skill-file<br/>(new; loads skill-writing)"]
  SR["skill-review<br/>(new; loads skill-writing)"]
  TW["teardown-worktree<br/>(change: merges a Skills ticket)"]
  REL["release<br/>(change: releases a Skills ticket)"]

  BOT -->|"1. file the Skills ticket"| WS
  BOT -->|"2. plan with the human"| SP
  BOT -->|"3. set up worktrees"| CW
  BOT -->|"4. write the skills,<br/>one worker per ticket"| WSF
  WSF -->|"follows"| SKW
  BOT -->|"5. review, until trivial"| SR
  BOT -->|"6. after the human accepts"| TW
  BOT -->|"7. ship"| REL
```

| Ticket | Kind | What it does |
|---|---|---|
| write-skills | new skill | Files a Skills ticket with the goal in the human's words. |
| skills-planner | new skill | Plans the map and tickets and shows them to the human. |
| write-skill-file | new skill | Gives a launched worker the job of writing one markdown ticket. |
| skill-review | new skill | Reviews the built skills for the six checks. |
| Workflow files and the bees protocol | change skill | Add the Skills kind, its flow, the `skills` mark and its child tickets. |
| project-setup | change skill | Sets `new_skills_intake`. |
| build-tweak | change skill | Builds a coding or documentation ticket as it builds a Tweak. |
| configure-worktree | change skill | Creates worktrees for a Skills ticket. |
| teardown-worktree | change skill | Merges an accepted Skills ticket. |
| release | change skill | Releases a Skills ticket. |

No code tickets: install.sh already copies every skill folder, so the new skills need no code.
