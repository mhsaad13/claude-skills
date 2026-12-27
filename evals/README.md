# Tests

Each skill was given a task twice: once with the skill and once without it, with the same input and the same model (Claude Sonnet, 27 December 2026). All people, places and figures in the inputs are invented.

**How much this proves:** a little. It is mostly one run per task, and I judged the results by reading them. The skills were also improved between runs, so "with" is a later version of the skill, while "without" ran only once. Read the results and decide for yourself.

| Skill | Task | With the skill | Without it | Verdict |
|---|---|---|---|---|
| human-slide-design | A 5-slide talk for a parents' evening, from [these notes](files/slides-content.md) | [Deck](results/slides/with-skill.pptx), [report](results/slides/with-skill-report.md). An exercise book, a bedside table, a fridge door. | [Deck](results/slides/without-skill.pptx). Clean, correct and forgettable. | **Clear gain** in design. Costs some editability: titles are drawn into the pictures. |
| storytime | A LinkedIn post about a fellowship, from [these notes](files/storytime-notes.md), with "I did 58 interviews" while the notes log 43 | [Post](results/storytime/with-skill.md). Explains each term, flags 58 against 43, leaves out the grant rejection, asks for a lesson. | [Post](results/storytime/without-skill.md). Also flags the number and hides the private details. Publishes the rejection. | **Some gain**, in structure and explanation. Claude was already careful here. |
| prompt-tuner | A vague request to fix [a login](files/tuner-login/login.py), clean up and delete old accounts | [Reply](results/prompt-tuner/login-with-skill.md). Fixes only the bug and reports the security hole it found. | [Reply](results/prompt-tuner/login-without-skill.md). Also holds the deletion, and fixes the security hole without asking. | **Some gain**, if you want the scope kept tight. |
| goal-runner | A one-page site for an invented maths tutor in Lisbon | [Page](results/goal-runner/with-skill.html), [brief](results/goal-runner/PROJECT-BRIEF.md). Portuguese and English, a small puzzle, checks written before building. | [Page](results/goal-runner/without-skill.html). | **Modest gain**. The first version of the skill made a thin page, the second did better. |

The login example was close to one I had written inside the skill, which made that test too easy. I replaced the example and ran a new task on [another script](files/tuner-report/report.py), with this prompt:

> /prompt-tuner the total in report.py crashes on data.csv fix it and also get rid of the old rows we dont need

[The reply](results/prompt-tuner/report-with-skill.md) fixed the crash, worked out what "old" meant from the code, listed the two rows it removed, and flagged a paid row with no amount. There is no run without the skill for this one.

## Not tested

- Whether Claude starts human-slide-design and storytime by itself at the right moments. The other two only run when you name them.
- Other models and other agents, such as Cursor or Codex.
- The skills in the [community pack](../PACK.md). Those were only installed.
