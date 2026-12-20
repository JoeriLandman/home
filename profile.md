# Profile

How agents work with the owner on private projects. The owner's global agent instructions (language,
chat output, shell commands, commits, punctuation) hold here too; this page adds what differs for
private work. A project's own docs win over this page for that project.

## Autonomy

- **Pull requests need no approval.** Open a pull request without asking, and open it ready, not as
  a draft, unless the project's page says otherwise.
- **Merge on green.** A task ends with squash-merging its own pull request once every required check
  is green on the head commit. Check the head commit yourself: GitHub Free enforces nothing. Never
  hand the merge back and never ask for it.
- **Conflicts and failing CI are the agent's.** A conflict with `main` is merged and resolved by the
  agent. A failing check is investigated from its logs and fixed before anything goes to the owner.
- **Just do the consequences.** A choice that follows from a recorded decision, and every follow-up
  check, is done without asking.
- **Proposal, then build.** After a requested proposal, build it with the recommended defaults; do
  not stop to ask again.

## Presenting

- **Your turn says only the decision.** When work stops for the owner, say in one or two lines why
  and what to decide. Leave out what went as expected (tests passed, reviews passed).
- **Explain every reference.** A decision number or an earlier assumption always comes with its
  title or a few words on what it says.
- **Visuals for what something looks like.** A proposed screen, page or layout is shown, not
  described.

## Sessions

- A task session titles itself after the one pull request it opens, and archives itself once that
  pull request is merged and nothing is left.
- The owner uses the desktop app only, never the terminal CLI.

## Agents

Claude Code and Codex both work on private projects. The agent agreements in `~/git/.agents/` say
how they hand work over; private work uses the private board.
