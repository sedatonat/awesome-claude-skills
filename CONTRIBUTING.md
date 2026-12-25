# Contributing

Thank you for helping people find good skills.

## What belongs here

- It is useful with Claude (Claude Code or the Claude app).
- The link goes to the **original repo**, not to a fork, mirror or repackaged copy.
- The repo has a README that explains what it does and how to install it.
- It is not already listed.
- It has at least 1,000 GitHub stars. The few smaller entries are the maintainer's own picks.

## How to add a skill

1. Add an entry to the right category in `data/skills.json`. Copy an existing one as a model.
2. Write the description in your own words, in English and Turkish. If you only speak one, fill in that one in both places and say so in the pull request.
3. Take the install command from the project's own README.
4. Use `note` for anything people should know first: licence limits, paid API keys, unusual permissions.
5. Run `python3 scripts/build.py`. It rebuilds both README files, so do not edit them by hand.
6. Open a pull request.

You can also just open an issue with the link.
