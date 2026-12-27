# Patterns by task

Before and after, with the reason for each change. Copy the shape, not the words.

## Contents
- Bug fix
- Writing
- Research
- Data
- Review

## Bug fix

Before: `the export button is broken, fix it and tidy up, and remove the old exports`

```
The CSV export button does nothing. Find the cause and fix it with the smallest change that works.
Tidy only what the fix touches. List other ideas without doing them.
Old exports: don't delete anything. List the files with their dates and say which look unused.
Done when a click produces a CSV that opens, and the existing tests pass.
Report what changed, what you assumed, and anything risky you noticed.
```

Why: "tidy up" had no limit, and "old" was never defined for a step that can't be undone.

## Writing

Before: `write an email to the landlord about the heating, make it good`

```
Write an email to my landlord asking for the heating to be repaired this week.
The reason: it has been off since Monday and there is a baby in the flat.
Polite and firm, under 120 words, plain text, with one clear request and a date to reply by.
Leave a gap marked [ ] for anything I haven't told you.
```

Why: "good" can't be checked. A reader, a request and a length can.

## Research

Before: `is notion or obsidian better`

```
Compare Notion and Obsidian for one student taking lecture notes on a laptop and a phone, mostly offline.
Check current pricing and offline support on their own sites and link each claim.
Give a recommendation first, then up to five points that decide it. Say what you couldn't confirm.
```

Why: "better" needs a person and a use. Facts that change need a source.

## Data

Before: `clean this csv`

```
<data>orders.csv</data>
Prepare orders.csv for a monthly sales total. Save the result as orders_clean.csv and keep the original.
Fix date formats and exact duplicate rows. Don't fill in missing amounts: list those rows.
Done when you can show the row count before and after, and the reason for each removed row.
```

Why: silent guesses in data are worse than gaps.

## Review

Before: `look at my essay`

```
<document>…</document>
Review this essay for a first-year history course. Don't rewrite it.
Tell me the three changes that would raise the grade most, each with the sentence it applies to.
Then list factual claims that need a source.
```

Why: "look at" doesn't say whether to edit, judge or summarise.
