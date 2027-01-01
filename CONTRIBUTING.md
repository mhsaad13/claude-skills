# Contributing

**A skill gave you a bad result?** That is the most useful thing you can send. Open an issue with the prompt you typed, what you got and what you expected. Remove private details first.

**Changing one of my three skills**
1. Edit the files in `plugins/saad-skills/skills/<name>/`.
2. Run the prompt from [evals](evals/README.md) for that skill, with your version and with the current one.
3. Run `python3 scripts/validate.py`.
4. Open a pull request that shows both results. A rule that doesn't change the result shouldn't go in.

**The copied skills** in `plugins/community-skills` stay identical to their originals, so send changes to their authors. To move to a newer version, change the commit in `.claude-plugin/marketplace.json` and run `python3 scripts/sync_community.py`.

**Suggesting a skill for the pack**
Open an issue with the link. It needs a public repository, a stated license, and a reason it is better than what is already there. "I use it for..." beats a feature list.
