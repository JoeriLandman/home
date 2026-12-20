# home

The private home repo: how private projects are done. Read the file a line names when its
condition applies.

- Judge whether something belongs here: read [SCOPE.md](SCOPE.md).
- Present work to the owner or ask the owner a question: read [profile.md](profile.md).
- Work in a private repository that has a pointer page in [projects/](projects/) (such as
  [projects/cupkit.md](projects/cupkit.md)): read its page first.
- Run a factory job on a private repository: follow the factory process in the work clone
  (`~/git/integrations-home/factory/README.md`), with the private overlay this repo holds once
  [factory/](README.md#what-is-in-it) exists. Nothing of a private job goes to the work clone.
- Commit a change to this repo: run `python3 scripts/check.py` first. CI runs the same checks.
- Write any file: English, no em dash, as the owner's global instructions say.
