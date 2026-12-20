# home

> **AI-drafted.** An agent drafted this page from the agreed proposal of 2026-12-20. This is the
> repo's first content, so there is no source commit. No person has reviewed it yet.

This repo is the home of the owner's private projects. It works the way `integrations-home` works
for the integrations team (a router file, a scope, one pointer page per repository, the factory,
dated history), but for private work only, so work and private stay apart.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/pictures/home-dark.svg">
  <img alt="Two separate areas. Work, under ~/git, holds integrations-home with the factory process and skills, the work board on port 8765 with its state in ~/git/.factory, and the work repos with the work token. Private, under ~/vue-projects, holds this home repo with the profile, project pages and private overlay, a private board on its own port with its state in ~/vue-projects/.factory, and the private repos with the personal token. One arrow: home reads the factory process from integrations-home." src="docs/pictures/home-light.svg">
</picture>

The only link between the two areas is that private factory jobs follow the factory process from
the work clone. Nothing private goes to the work side, and nothing from the work side is copied
here.

## What is in it

The repo fills in step by step. The status column says what exists today.

| Path | What | Status |
|---|---|---|
| `AGENTS.md` | the router: one pointer per file an agent needs, read first by every agent | here |
| `CLAUDE.md` | one line that sends Claude Code to `AGENTS.md` | here |
| `SCOPE.md` | what belongs here and what stays out | here |
| `profile.md` | the owner's private working preferences | here |
| `projects/` | one pointer page per private repository: what it is, where it lives, what to read first | here |
| `scripts/check.py` | the repo checks: no em dash, links resolve, no secrets or home folder paths | here |
| `.github/workflows/check.yml` | runs `scripts/check.py` on every pull request and push to `main` | here |
| `factory/` | the private overlay: `profiles.yaml`, `routing.md`, `rules/` | after the factory change |
| `archive/jobs/` | finished private factory jobs | after the factory change |
| `skills/` | skills only private work uses, linked by `scripts/link-skills.sh` | when a real one exists |
| `wiki/` | dated, cited history across private projects | when a real case appears |

The factory change (the private overlay read from here, private job state under
`~/vue-projects/.factory/`, a second board on its own port) is agreed with Codex first, as every
factory change is.

## Set up

1. Clone the repo to `~/vue-projects/home`.
2. Keep private repositories under `~/vue-projects/`, never under `~/git/`. Under
   `~/vue-projects/`, `gh` uses the personal token.

## Change something

1. Read [SCOPE.md](SCOPE.md).
2. Run `python3 scripts/check.py`.
3. Open a pull request. The checks run in CI.
