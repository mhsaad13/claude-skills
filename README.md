# Claude skills

[![validate](https://github.com/mhsaad13/claude-skills/actions/workflows/validate.yml/badge.svg)](https://github.com/mhsaad13/claude-skills/actions/workflows/validate.yml) [![MIT license](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

Claude skills I use, in one place. Five are mine: slides that don't look AI-made, rough prompts turned into clear ones, big goals taken to a checked result, short videos people finish, and 3D explainers. Eighteen more are [by other people](#skills-by-other-people), for design, video, finding skills and working in big projects, each with its author and license.

![The same five-slide talk made twice. On the left, without the skill, plain navy and white slides. On the right, with the skill, the slides are an exercise book, a bedside table with a phone, and a note pinned to a fridge.](assets/slides-before-after.png)

## Install

**Claude Code**

```
/plugin marketplace add mhsaad13/claude-skills
/plugin install saad-skills@mhsaad13
/plugin install community-skills@mhsaad13
```

The first is mine, the second is the eighteen by other people. Take either or both.

**Cursor, Codex and other agents**, with the [skills CLI](https://github.com/vercel-labs/skills)

```
npx skills add mhsaad13/claude-skills
```

It lists all twenty-three and lets you pick.

**claude.ai**: download the zip of the skill you want from the [latest release](https://github.com/mhsaad13/claude-skills/releases/latest), then add it from **Plugins > Add > Upload plugin** (in older layouts, **Customize > Skills**). Code execution has to be on in your settings. [Anthropic's guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude) has the current steps.

## My five skills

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

### short-form-video

Plans, scripts or critiques a Reel, TikTok or Short: the question in the first two seconds, what keeps people watching, and a payoff that answers it. The method comes from a teardown of 90 reels by the creator Robert McKeaveney, rewritten in my notes, and it marks which parts are only his opinion.

> Write a 30 second reel script about my pottery studio. I want people to send it to a friend.

### explainer-3d-video

Takes one idea from a lesson to a short 3D video: checks the facts first, writes the script and shots, then stops at a short sample for your yes. You need your own AI video tool, such as Google Flow, for the pictures.

> Make a 60 second 3D explainer from this lesson on how the heart pumps blood. Start with a sample.

In Claude Code, the full command is `/saad-skills:prompt-tuner`, and the same for the others.

## Do they work?

I ran the first three against the same task without them. The slides are clearly better. The other two help less, because Claude already does part of it well. The two video skills have not had that comparison. The [tests page](evals/README.md) has the inputs, both results and what I didn't test.

## Skills by other people

I use these and did not write them. Eighteen are included here, unchanged, with their authors' licenses:

| Skill | What it does | Author | License |
|---|---|---|---|
| [find-skills](plugins/community-skills/skills/find-skills) | Finds the skill you need and helps you install it. | [Vercel](https://github.com/vercel-labs/skills) | MIT |
| [graphify](plugins/community-skills/skills/graphify) | Turns a project into a map that Claude can search, instead of reading every file again. Installs a Python package the first time. | [Safi Shamsi and the Graphify contributors](https://github.com/safishamsi/graphify) | Apache-2.0 |
| [awwwards](plugins/community-skills/skills/awwwards) | Builds a complete, art-directed website from one line. | [juliobsz](https://github.com/juliobsz/skills) | MIT |
| [jury](plugins/community-skills/skills/jury) | Scores a live website and gives a ranked fix list. | [juliobsz](https://github.com/juliobsz/skills) | MIT |
| [ui-ux-pro-max](plugins/community-skills/skills/ui-ux-pro-max) | Searchable styles, palettes, font pairings and UX rules. | [nextlevelbuilder](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | MIT |
| [unslop](plugins/community-skills/skills/unslop) | Gives a generic screen its own character. | [heydamir](https://github.com/heydamir/unslop) | CC-BY-4.0 |
| [make-interfaces-feel-better](plugins/community-skills/skills/make-interfaces-feel-better) | Small details that make an interface feel right. | [Jakub Krehel](https://github.com/jakubkrehel/make-interfaces-feel-better) | MIT |
| [emil-design-eng](plugins/community-skills/skills/emil-design-eng) | Interface motion and polish. | [Emil Kowalski](https://github.com/emilkowalski/skill) | MIT |
| [apple-design](plugins/community-skills/skills/apple-design) | Apple's approach to interface design and motion, for the web. | [Emil Kowalski](https://github.com/emilkowalski/skill) | MIT |
| [improve-animations](plugins/community-skills/skills/improve-animations) | Reviews and fixes motion you already have. | [Emil Kowalski](https://github.com/emilkowalski/skill) | MIT |
| [antialgorithm](plugins/community-skills/skills/antialgorithm) | Stops the safe, average pick in names, ideas, layouts and copy. | [mankidev](https://github.com/mankidev/antialgorithm) | MIT |
| [ffmpeg-skill](plugins/community-skills/skills/ffmpeg-skill) | Cuts, captions, reframes and levels video and audio on your computer. Downloads its program with npx the first time. | [kajisho5](https://github.com/kajisho5/ffmpeg-skill) | MIT |
| [watch](plugins/community-skills/skills/watch) | Watches a video and answers questions about it. With a Gemini key set, it uploads the video to Google. | [Bradley Bonanno](https://github.com/bradautomates/claude-video) | MIT |
| [hyperframes](plugins/community-skills/skills/hyperframes) | Makes and edits videos from HTML. Uses the next two. | [HeyGen](https://github.com/heygen-com/hyperframes) | Apache-2.0 |
| [hyperframes-cli](plugins/community-skills/skills/hyperframes-cli) | The commands to check, preview and render a HyperFrames video. | [HeyGen](https://github.com/heygen-com/hyperframes) | Apache-2.0 |
| [hyperframes-registry](plugins/community-skills/skills/hyperframes-registry) | Ready-made transitions, titles, captions and charts for HyperFrames. | [HeyGen](https://github.com/heygen-com/hyperframes) | Apache-2.0 |
| [cinematic-film](plugins/community-skills/skills/cinematic-film) | Narrated films built from code: one camera over photos, maps and cards. | [exploraX](https://github.com/Moh4696/cinematic-skill) | MIT |
| [cartoon-shorts-kit](plugins/community-skills/skills/cartoon-shorts-kit) | Vertical cartoon shorts with 2D characters in a 3D world. Renders with Remotion, which larger companies must pay for. | [WinkLore, built from a skill by Mr omi](https://github.com/WinkLore/cartoon-shorts-kit) | MIT |

```
/plugin install community-skills@mhsaad13
```

There are 29 packs in total, for websites, animation, video, writing, code and research. [See them all, with authors, licenses and warnings](PACK.md).

## Feedback

If a skill gives you a bad result, [open an issue](https://github.com/mhsaad13/claude-skills/issues/new/choose) with the prompt you used. That is how they get better. See [CONTRIBUTING](CONTRIBUTING.md) if you want to change one.

If one saves you time, a star helps other people find it.

Made by [Saad Mahdaoui](https://github.com/mhsaad13) with Claude. [MIT license](LICENSE) for my five skills. The others keep their authors' licenses.
