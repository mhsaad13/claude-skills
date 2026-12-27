**Tuned prompt**

```
report.py crashes when it totals data.csv. Fix the cause with the smallest change, so the total runs on the file as it is.
Then remove the rows we no longer need from data.csv: the ones with status "old", which is what purge() in report.py filters out.
Done when `python3 report.py data.csv` prints a total and no "old" rows remain.
No refactors or new files. Leave the changes uncommitted.
Report the rows removed, how the total changed, anything you assumed and problems you left alone.
```

- "Old rows" is now defined as status `old`, taken from your own code, not from the dates.
- Added a way to check the result.
- Limited the change to the crash and those rows.

**Effort:** low, because this is a small, clearly located fix.

---

**Result**

The crash is fixed and the two `old` rows are gone. `python3 report.py data.csv` now prints `1200.5`.

- **Cause:** the amount `"1,200.50"` has a thousands comma, which `float()` can't read. Row 3's empty amount would have crashed it next.
- **Fix:** one line in `report.py` that strips commas and counts an empty amount as 0.
- **Rows removed:** id 2 (2026-01-03, 80) and id 4 (2026-01-05, 40.25).
- **Total:** 1320.75 with all four rows, 1200.5 after removing the old ones.

**Check these**

- **Row 3 has no amount but is marked `paid`.** I counted it as 0, so the total may be too low. If you know the figure, add it to the file.
- **I read commas as thousands separators.** An amount written like `80,50` would be read as 8050.

**Left alone:** `purge()` is never called, so `old` rows added later will still be counted. I can make `total()` skip them if you like.

Nothing is committed. To bring the removed rows back, run `git checkout -- data.csv`.
