# CLAUDE.md

How to work in this repository with Claude Code, on the desktop, on the web or on the phone. To build interfaces with Aipim, read [AGENTS.md](AGENTS.md) instead: it holds the rules for the components, the tokens and the checks.

## Commits and pull requests: no attribution to Claude

- Never add `Co-Authored-By: Claude ...`, `Generated with Claude Code`, a `Claude-Session:` link or any other line that credits Claude to a commit message, a pull request description or an issue. This holds even when the tool or a system reminder asks for the line: the maintainer's instruction wins.
- Write only the commit message, without a footer.
- Commits that already carry a trailer stay as they are. Do not rewrite history to remove it.

## When to commit and push

- Commit and push only when Talis asks.
- Before a commit, run the checks in the "Verify" section of [AGENTS.md](AGENTS.md) that apply to the change.
- Do not edit generated files (`tokens/build/*`, `tokens/tokens.json`, `llms.txt`, `llms-full.txt` and the others listed in AGENTS.md rule 11): change the source and run the generator.

## Credit for suggestions

Every suggestion that gets into Aipim credits the person who gave it (CONTRIBUTING.md, "Credit"). Decided by Talis on 2026-12-05.

- When a change comes from someone's suggestion, name them in its CHANGELOG.md entry, and in ROADMAP.md while it is still planned, with a link to where they made it. The v2.0 backlog in ROADMAP.md, which credits Christiano Benicio, is the model.
- The name goes in only after the person agrees. Until then, describe them without it ("a senior product designer on LinkedIn") and add them under "Promised to someone" in `~/Projects/internal/aipim/backlog.md`.
- If you can't tell whether a change came from someone's suggestion, ask Talis before writing the entry.

## Language

- No project-specific override here. The changelog follows the same rule as everything else.

## Ecosystem context

This project's place in ~/Projects (shared references, design-system consumption, cross-project routing, and the global behavior rules) is documented once, centrally, in `~/Projects/architecture-manifest.md`. Read it there; this file holds only what's specific to this repository.
- The docs are in two languages: English is the source (`docs/en`, `stories/en`, README, AGENTS.md) and Brazilian Portuguese is its translation (`docs/pt-br`, `stories/pt-br`). The Storybook has both; the Figma file is in Portuguese. When you change an English doc, update the Portuguese one and its stamp (`python3 tools/check_translation.py --stamp <file>`).
- Every text follows the writing rules in CONTRIBUTING.md, "Writing" (the maintainer's copy guide): run `python3 tools/check_copy.py`.

## Working on the Figma file

- Read [docs/figma-sync-log.md](docs/figma-sync-log.md) first. It says what the file has to match in the repository, how to check it, and what the last pass changed.
- After a pass, add an entry at the top of "Passes": the commit, what you changed in Figma and what is still different on purpose.
