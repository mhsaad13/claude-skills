---
name: human-slide-design
description: Designs PowerPoint decks that look like a person designed them for that subject, not the default AI layout. Takes a concept from the subject's own world (an inspection tag, a ledger, a tide table) and lets it decide the layout, charts and type. Use when the user wants slides, a deck or a presentation that shouldn't look AI-made, generic or templated, or asks to redesign a boring deck. Not for quick plain slides or for editing text in a corporate template.
---

# Human slide design

The goal is a design that a designer would plausibly have chosen for this subject. Skip the first idea that comes to mind: it is usually the most probable one, and that is what looks AI-made.

## 0. Pick the mode

- **From an existing deck:** keep all content, speaker notes, sources and hidden slides. Only the design changes.
- **From notes or a text file:** write short slide text first, one message per slide, using only the facts given. Keep titles the user wrote, and list any line you added in the report.
- **The user wants to choose:** do steps 2 and 3.
- **The user says "you decide":** do step 2 for yourself, pick one direction, skip the previews, and name the concept in the report.

If a figure is unclear (no currency, a percentage of what?) or two parts of the content disagree, keep the wording and flag it in the report. An audience will ask. If the content says the figures are illustrative or samples, say so on every slide that shows them.

## 1. Leave out the AI defaults

Unless the user asks for one:
- white minimal deck with one accent colour, or a dark theme with glowing accents
- rounded cards, stat tiles, icon-in-circle grids, numbered badges, chips, progress rails
- a small label above every title, flat cream backgrounds, gradients
- the same layout on every slide
- ornament that means nothing. If it doesn't carry meaning for the subject, replace it with something that does, or with nothing.
- text in a language or script the user did not ask for

## 2. Find four or five unlikely directions

Each direction is something from the subject's world, and it has to dictate the layout, not only the colours. Test it with one question: if you swapped the topic for another, would the design still fit? If yes, drop it.

For each, write one line on how the content maps to it: what the chart becomes, what the key number becomes, what pays off on the last slide. Example, for a talk on water leaks: envelope for the cover, water bill for the losses, inspection tag with three ticks for the criteria, tear-off slip with Approve and Defer for the decision.

[references/concepts.md](references/concepts.md) has starting points by field, with the mapping for each. Use it to get unstuck, not as a menu.

## 3. Preview before building

When the user wants to choose, render three slides per direction (cover, one data slide, conclusion) with real content and send them as one PDF. Build the full deck only for the chosen one.

## 4. Build rules

- **What is live and what is art.** Body text, key figures, labels and table text go in real text boxes, so the user can fix a number the evening before. Texture, paper, stamps, handwriting and hand-drawn marks are pictures.
- **Titles need the concept's own typeface**, or every deck ends up in Arial. Draw them into the art in the display font, and put the same words in the slide's title placeholder at the same spot with transparent text (python-pptx has no call for it: add `<a:alpha val="0"/>` inside the run's `<a:srgbClr>`), so search, outline view and screen readers still find them. If the user says the titles must stay editable, use live text and make up the character with size, colour and placement.
- **Tilted objects.** Give each live text box the same rotation, turned around the object's centre, or draw the text into the art and copy it to the notes.
- **Making the art.** Render it with Pillow and numpy (inks multiplied on textured paper) and place it as a full-slide picture behind the text. Give every picture alt text.
- **Charts** are drawn in the concept's language (hatched, stamped, tallied) with the numbers as live text, formatted for the deck's language. Scale from zero and check each bar against its figure.
- **Type carries the concept.** Choose the display font for the object: a condensed grotesque for a notice, a typewriter face for a file, a hand for notes. Fetch it from `https://raw.githubusercontent.com/google/fonts/main/ofl/<name>/`. Fonts the audience may not have go into the art only. Live text uses Georgia, Arial or Courier New, whichever sits best beside the display font. A preview on a machine without them shows close substitutes, so leave 5% spare width.
- **Size:** 18 pt or more for body text, 12 pt or more for footers and axis labels.
- **Vary the layout.** The concept is the constant. Each slide should be a different object or view from the same world, and at least one should break the grid (a tilt, a crop, a full-bleed object). One flat paper texture behind five identical grids is a theme, not a concept.
- **No animations**, unless asked.

## 5. Check

Run the checker (the path is relative to this skill's folder), then look at the slides yourself:

```bash
python3 scripts/check_deck.py deck.pptx --render out/
```

It reports missing titles and alt text, text below 12 pt, shapes off the slide and slides with no live text, and renders each slide to PNG when LibreOffice and pdftoppm are installed. It needs `python-pptx`.

Open every rendered image and look for overlaps, cut-off text, text touching an edge, marks that miss their target (a circle that cuts through its number), accents hitting the line above in tight capitals, and hairlines that vanish. Fix, then render again. If you can't render, say so in the report.

## 6. Report

Short: the concept, what each slide became, what can't be edited (drawn titles, and bars that won't move when a number changes), figures to confirm, and one honest trade-off (for example, more character, less formal). Write it in the user's language.
