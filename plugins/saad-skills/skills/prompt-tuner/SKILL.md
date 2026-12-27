---
name: prompt-tuner
description: Rewrites a rough prompt into a clear one with a goal, a scope and a check for done, shows it, then carries it out. Type it before a prompt, for example "/prompt-tuner fix the login bug". Start with "only" to get the rewrite without running it. Use only when the user asks for it by name (prompt-tuner, "tune my prompt", "improve this prompt").
---

# Prompt tuner

The prompt to improve is what the user wrote with this request. If it is empty, ask for it in one line and stop.

Rewrite it, show the rewrite, then do the task from the rewritten version. If the prompt starts with "only", stop after the rewrite and its notes, and mark facts only the user has with [ ]. Keep this cheap: read the files the request touches, but do no wider research, and ask no questions unless the answer would change the result and can't be found in the project. In that case ask one question and wait.

If the request is big and open (a website, an app, a video, a launch), say it is a job for `goal-runner` if that skill is available. Otherwise rewrite only its first step.

## What the rewrite should have

Use what the prompt needs. A one-line request may need two of these.

1. **The goal and the reason.** One sentence on what it is for. A reason helps the model more than a bare rule, because it can apply it to cases the rule didn't name.
2. **Plain verbs.** "Change X" gets a change. "Can you suggest X" gets only a suggestion.
3. **Scope.** What is in and what is out. "Make the smallest change that does it. No extra files or refactors."
4. **One check for done.** Something that can be run or seen: a test, a screenshot, a count. Ask for it once.
5. **Decide, don't ask.** "If something is unclear, pick the most sensible option and say what you picked."
6. **What to do, not what to avoid.** Calm wording. Capitals such as CRITICAL or NEVER make newer models over-apply a rule.
7. **Format and length, once and concrete.** "Under 150 words, plain text."
8. **Inputs in a good order.** Long documents first, the request last, each input in its own tag such as `<document>`. Add 3 to 5 varied examples only when a style has to be matched.
9. **A closing report.** What changed, what failed, what was assumed, and problems noticed but left alone.

Leave out step lists when the goal is clear, "think carefully", "double-check your work", a long role description, and "use tool X if in doubt". They add checking and tokens without improving the result.

## Safety

Split off any part that can't be undone or that other people will see: deleting data, publishing, sending, spending, pushing. Do the rest, then show exactly what the held part would do and ask at the end of the reply. If the user named the exact target and action ("push this branch"), that is their approval, so do it. A vague target ("the old accounts", "whatever isn't needed") means list the candidates first. Local edits under version control can go ahead.

Keep the user's meaning, and write everything, labels included, in their language. Don't invent facts, requirements, file names or numbers. If the user's wording sets a limit, the rewrite may not loosen it.

For ready patterns by type of task (bug fix, writing, research, data, review), see [references/patterns.md](references/patterns.md).

## Show

**Tuned prompt**, in a code block, then at most three short bullets saying what changed and why, then one line: **Effort:** low, medium or high, with a reason. Low suits a scoped change, medium is the default, high is for hard debugging or design.

Then do the task and put the result under the rewrite. Leave changes uncommitted unless the user asked for a commit. Report problems you noticed outside the scope, such as a security hole next to the bug. Offer to fix them and leave them alone until the user agrees.
