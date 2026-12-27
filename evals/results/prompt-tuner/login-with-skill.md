**Tuned prompt**

```
Leo can't log in. Find the cause and fix it with the smallest change that works.
Clean up only what the fix touches. List other cleanup ideas without doing them.
Old accounts: don't delete anything. Show me which accounts exist and why each might count as old.
Done when the tests pass, including the one for Leo.
Report what changed, what you assumed, and anything risky you noticed.
```

- "Clean stuff up" had no limit, so it now covers only what the fix touches.
- "Old accounts" isn't defined and deleting can't safely be assumed, so you get a list first.
- Added a check for done: the tests, including Leo's.

**Effort:** low, because this is a small, scoped fix.

**Fixed: Leo can log in.** His account was saved as `Leo@example.com`, but `login` lowercases the email you type before looking it up, so it never matched. I changed the saved key in `login.py` to `leo@example.com`. All 3 tests pass (Leo's failed before). The change isn't committed. There was nothing else to clean up in the lines the fix touched.

**Old accounts: nothing deleted.** `login.py` has two accounts, with no creation date, last login or other sign of age:

| Account | Why it might count as old |
|---|---|
| `ana@example.com` | Nothing in the code suggests it |
| `leo@example.com` | Nothing in the code suggests it (the capital L caused the bug, but that doesn't make it old) |

**Noticed and left alone:**
- **Security hole:** `login` returns True for an email that doesn't exist if the password is `None`. I ran it to confirm.
- Passwords are stored in plain text in the source file.
- `reset_all_passwords` sets every account to `changeme`. I found no call to it in this project.
- Cleanup idea: lowercase the keys wherever accounts get added, so a capital letter can't cause this again.

Which accounts should I delete, if any? And should I fix the `None` login hole? It's a one-line change.
