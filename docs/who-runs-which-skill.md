# SDLC: who runs which skill (b.v38)

- **Managing Intelligence:** starts one Main Agent per skill, and does the git work for Bugs, Tweaks and Skills tickets itself, or starts configure-worktree or teardown-worktree for them. It runs no skill itself except in the Skills flow, where it follows skills-planner and may hand its edits to a Main Agent.
- **Main Agent skills that launch no Child Agents:** project-setup, write-idea, write-tweak, write-bug, write-skills, write-skill-file, skill-review, define-bug, research, rcca, model-writer (for during-build checks), configure-worktree, teardown-worktree, release, and skills-planner's edits when the Managing Intelligence hands them over.
- **Main Agent skills that launch Child Agents:** one diagram each below.

## write-prd

```mermaid
flowchart LR
  M["write-prd<br/>(Main Agent)"]
  M --> C0["req-review"]
```

## write-srd

```mermaid
flowchart LR
  M["write-srd<br/>(Main Agent)"]
  M --> C0["model-writer"]
  M --> C1["model-review"]
  M --> C2["research"]
  M --> C3["req-review"]
```

## write-plan

```mermaid
flowchart LR
  M["write-plan<br/>(Main Agent)"]
  M --> C0["product-manager"]
```

## write-epic

```mermaid
flowchart LR
  M["write-epic<br/>(Main Agent)"]
  M --> C0["code-writer-planner"]
  M --> C1["test-writer-planner"]
  M --> C2["doc-writer-planner"]
  M --> C3["product-manager"]
```

## develop-epic

```mermaid
flowchart LR
  M["develop-epic<br/>(Main Agent)"]
  M --> C0["code-writer"]
  M --> C1["test-writer"]
  M --> C2["doc-writer"]
  M --> C3["code-review"]
  M --> C4["test-review"]
  M --> C5["doc-review"]
  M --> C6["product-manager"]
```

## fix-bug

```mermaid
flowchart LR
  M["fix-bug<br/>(Main Agent)"]
  M --> C0["code-writer"]
  M --> C1["test-writer"]
  M --> C2["doc-writer"]
  M --> C3["code-review"]
  M --> C4["test-review"]
  M --> C5["doc-review"]
```

## build-tweak

```mermaid
flowchart LR
  M["build-tweak<br/>(Main Agent)"]
  M --> C0["code-writer"]
  M --> C1["code-review"]
```

## idea-review

```mermaid
flowchart LR
  M["idea-review<br/>(Main Agent)"]
  M --> C0["code-review"]
  M --> C1["test-review"]
  M --> C2["doc-review"]
  M --> C3["product-manager"]
```

Each diagram shows the Child Agents a skill may launch; `workflow/workflow-agents.md`'s Steps sized to the work says which may be skipped.
