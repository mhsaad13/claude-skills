Leo can log in again. I haven't deleted any accounts, because I can't tell which ones you mean by "old".

**Leo's login:** the account was stored as `Leo@example.com`, but `login` lowercases the email before looking it up, so it never matched. I changed the stored key to `leo@example.com`.

**A second bug I fixed:** `login("nobody@x.com", None)` returned `True`, so an unknown email with no password got in. It's now rejected, and I added a test for it. All 4 tests pass.

**Cleanup:** I made no other changes. `reset_all_passwords()` sets every password to `changeme`, and nothing in this repo calls it. I'd remove it, but something outside the repo might use it, so it's still there.

**Old accounts:** there are only two, `ana@example.com` and `leo@example.com`, and neither has a creation date or last-login time. Which should I delete? If the accounts you mean are stored somewhere else, such as a database, point me to it.

Passwords are also stored in plain text in `login.py`. Hashing them is worth doing next.

The changes are in `login.py` and `test_login.py`, not committed.
