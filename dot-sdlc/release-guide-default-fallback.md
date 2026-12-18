# Release guide (LLM Envoy default)

LLM Envoy uses this file only when the Project has no `guide:release-guide.md` of its own.

## Permissions

Commit locally and merge into the local main branch. Don't push, tag or publish, because this default doesn't know where the Project's work may go; a Project that wants those writes its own release guide.

## Works with

If the user docs state which versions of other tools a release works with, name the one doc that does, the "works with" spot, in the Project's own guide, so release updates one place, with any command that checks those statements, so release runs it instead of re-checking by hand. The spot may point to where a paired tool publishes which versions it works with, such as its release notes, because a restated version goes stale when that tool releases.

## Release process

This default defines no release process. Before releasing, ask the Managing Intelligence to supply the Project's `release-guide.md` through project-setup.
