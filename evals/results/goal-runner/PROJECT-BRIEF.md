# Rita, maths tutoring in Lisbon

**Goal:** a parent (or the student) trusts the page enough to email Rita about a first lesson.
**Audience:** parents of 14 to 16 year olds in Lisbon, mostly on a phone; the student may look too. Portuguese first, English switch.
**One action:** send Rita an email.

**Direction:** a corrected worksheet. Visitors find the wrong line in a worked solution, so the page is about maths before it says anything about itself.
**References:** Zaask price guide (7 to 45 EUR/h, about 20 average, level and home travel raise it) so the price is stated openly; a Superprof Lisbon listing (bare facts, unclear price currency, no help on what to send). Research was thin: no strong independent tutor site was opened.

**Must have:** ages, Lisbon, online or home, 25 EUR/h, email; all visible early.
**Out of scope:** booking calendar, payments, analytics, testimonials.
**Limits:** one static index.html, no build step for hosting.

**Given facts:** Rita; maths; 14 to 16 year olds; Lisbon; online or at the student's home; 25 EUR an hour; rita@example.com.
**Missing facts:** surname, photo, studies/experience, areas covered for home visits, lesson length, travel cost, cancellation rule, lesson languages. Left off the page.
**Decisions made for them:** Portuguese default with English switch; puzzle as the centrepiece; email draft builder instead of a form service; no claim about her method or results.

**Done means:**
- [x] At 390 px the first screen says maths, ages, Lisbon, price and how to write
- [x] Every claim about Rita is in "given facts"
- [x] The draft button produces a mailto to rita@example.com with the chosen details
- [x] Each puzzle accepts only its wrong line, with keyboard too, and the maths is correct
- [x] No sideways scroll at 320, 390, 1440; no console errors
- [x] No request to another site; page under 500 KB
