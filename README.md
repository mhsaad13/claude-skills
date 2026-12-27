# Claude skills

[![validate](https://github.com/mhsaad13/claude-skills/actions/workflows/validate.yml/badge.svg)](https://github.com/mhsaad13/claude-skills/actions/workflows/validate.yml) [![MIT license](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

Four Claude skills I made and use: slides that don't look AI-made, rough prompts turned into clear ones, big goals taken to a checked result, and months of work turned into an honest LinkedIn post. Plus [23 skills by other people](PACK.md) that I rely on, credited and installed from their own repositories.

![The same five-slide talk made twice. On the left, without the skill, plain navy and white slides. On the right, with the skill, the slides are an exercise book, a bedside table with a phone, and a note pinned to a fridge.](assets/slides-before-after.png)

## Install

**Claude Code**

```
/plugin marketplace add mhsaad13/claude-skills
/plugin install saad-skills@mhsaad13
```

**Cursor, Codex and other agents**, with the [skills CLI](https://github.com/vercel-labs/skills)

```
npx skills add mhsaad13/claude-skills
```

**claude.ai**: download a zip from the [latest release](https://github.com/mhsaad13/claude-skills/releases/latest), then add it from **Plugins > Add > Upload plugin** (in older layouts, **Customize > Skills**). Code execution has to be on in your settings. [Anthropic's guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude) has the current steps.

## The four skills

### human-slide-design

Takes a design idea from the subject's own world and lets it decide the layout, the charts and the type. A talk on sleep becomes an exercise book and a bedside table. Comes with a script that checks the finished deck for missing titles, tiny text and shapes off the slide.

> Make a 5 slide deck from notes.md for the parents' evening. It shouldn't look AI-made. You decide the style.

Works best for talks. If colleagues must edit every title later, say so, because titles are drawn into the pictures by default.

### prompt-tuner

Type it before a rough prompt. It shows you a better version, then does the work. Deleting, publishing and sending are held back when the target is vague.

> /prompt-tuner the total in report.py crashes on data.csv fix it and also get rid of the old rows we dont need

becomes

```
report.py crashes when it totals data.csv. Fix the cause with the smallest change, so the total runs on the file as it is.
Then remove the rows we no longer need from data.csv: the ones with status "old", which is what purge() in report.py filters out.
Done when `python3 report.py data.csv` prints a total and no "old" rows remain.
No refactors or new files. Leave the changes uncommitted.
Report the rows removed, how the total changed, anything you assumed and problems you left alone.
```

Start with `only` to get the rewrite without running it.

### goal-runner

For a goal too big for one prompt. It researches what a good result looks like, asks only what changes the outcome, writes down what "done" means before building, then checks the result against that.

> Run this goal: a one-page site for my maths tutoring in Lisbon. You decide.

It is slower and uses more tokens than just asking. Skip it for small jobs.

### storytime

Turns the notes from an internship, a fellowship or a long project into a plain LinkedIn post. It leaves out private details, points out numbers that disagree, and won't invent a lesson you didn't learn.

> Storytime: write my LinkedIn post about the fellowship from notes.md.

In Claude Code, the full command is `/saad-skills:prompt-tuner`, and the same for the others.

## Do they work?

I ran each one against the same task without it. The slides are clearly better. The other three help less, because Claude already does part of it well. The [tests page](evals/README.md) has the inputs, both results and what I didn't test.

## Skills by other people

Websites, animation, video, writing, code and research, each pinned to the exact version I installed:

```
/plugin install impeccable@mhsaad13
```

[See all 23, with authors, licenses and warnings](PACK.md).

## Feedback

If a skill gives you a bad result, [open an issue](https://github.com/mhsaad13/claude-skills/issues/new/choose) with the prompt you used. That is how they get better. See [CONTRIBUTING](CONTRIBUTING.md) if you want to change one.

If one saves you time, a star helps other people find it.

Made by [Saad Mahdaoui](https://github.com/mhsaad13) with Claude. [MIT license](LICENSE) for the four skills. The skills in the pack keep their authors' licenses.
