# Scope

This repo holds how the owner's private projects are done. Agents judge every proposed change
against this page.

## What belongs here

- The owner's private working preferences ([profile.md](profile.md)).
- One pointer page per private repository ([projects/](projects/)).
- The private factory overlay: repo profiles, routing cases and gaps, learned rules that hold only
  for private work.
- The archive of finished private factory jobs, and dated, cited history across private projects.
- Skills that only private work uses.

## What stays out

- Anything from the employer: work repositories, the work factory's process files, company
  knowledge, colleagues, customers. The factory process is read from the work clone, never copied.
- Runtime state: job folders, worktrees, board state, logs. They live under
  `~/vue-projects/.factory/` and `~/vue-projects/.factory-worktrees/`.
- Secrets and personal data of anyone, in any file.
- Rules for one project: they belong in that project's own docs.

Material an agent needs but that must stay out of git goes in `local/`, which git ignores.

## The bar for a change

A change goes in when it names something that happened in a real session or job, and fits the
lists above. An improvement that has not met a real case waits until one appears.
