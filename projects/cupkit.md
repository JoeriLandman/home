# cupkit

Tournament and event administration for sports associations: a ground-up rebuild of an app that
has run a 400+ participant annual event since 2022. Next.js, Postgres on Neon with Drizzle,
hosted on Vercel.

- Local path: `~/vue-projects/poulekit` (the folder keeps the project's old name)
- Clone: `git clone git@github.com:JoeriLandman/cupkit.git`
- Route: the factory. The use case of a job goes into the repo itself, in `docs/use-cases/`, in
  the job's pull request.
- Merge: the factory merges when `verify`, `integration`, `container` and `end-to-end` are green
  on the head commit. The CI runners run on the owner's Mac: a job that stalls and then shows "The
  operation was canceled" means the Mac slept, not a code failure.

## Read first

The repo's own docs are the source of truth.

- Any work: `CLAUDE.md` in the repo root, then the docs it lists: `docs/decisions.md`,
  `docs/domain-model.md`, `docs/feature-inventory.md`, `docs/kit.md`, `docs/use-cases/`.
- A change the committee or a team could notice: the What's new rule in `CLAUDE.md`.
- A change to what the manual's pictures show: `pnpm pictures`, as `CLAUDE.md` says.
