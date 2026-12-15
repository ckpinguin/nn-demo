# Contract: glossary entries and hover symbols (`tutorkit.Course`)

This changes the interface between a course module and `tutorkit.py`, as contracts/tutorkit-api.md of feature 001
describes it. Everything not mentioned here stays as it is.

## Glossary entries (unchanged format)

```text
GLOSSARY = [(pattern, symbol, meaning, formula, details), ...]
Course(title, GLOSSARY, SLIDERS, __doc__, name=...)
```

- **pattern**: a regular expression. It is found in any text in the window: the text panel, plot texts, tick labels
  and each line of a code listing.
- On every page whose text panel mentions the pattern, the entry is listed at the bottom of the panel:
  "**symbol** meaning".
- Hovering over any text that mentions it shows symbol, meaning, formula and details in the popup.

**Change — boundaries**: Today a match must not have a letter right before or after it. From now on that applies
only on a side where the matched text itself begins or ends with a letter. This lets code notation such as `.T` be
found in `self.W.T`. Before the course pass starts, the implementation confirms that this change alone leaves the
bottom list and the hover entries unchanged on all 69 pages.

Confirmed on 2026-12-15 (T007): the bottom lists of all 69 pages are unchanged. The one hover difference is a fix:
"∂" is now also found in "∂L/∂w" (course 2, steps 13 and 14), which the old rule missed because a letter follows it.

## Hover symbols (new)

```text
SYMBOLS = [(letter, symbol, meaning, details), ...]
Course(title, GLOSSARY, SLIDERS, __doc__, name=..., symbols=SYMBOLS)
```

- **letter**: the exact text of the symbol as it is written inside maths, for example `w`, `h_1` or `\delta`. Upper
  and lower case are distinguished.
- It is found only inside maths notation (between `$` signs), with no letter or backslash directly before it and no
  letter or digit directly after it. `w` is found in `$w \cdot x$`, `$w_1$` and `$2w$`, but not in "weight" or in a
  code line. `h_1` is found in `$h_1$`, but not in `$h_12$`. `t` is not found in `$\to$`. (Refined during
  implementation: a digit before a letter, as in `$2w$`, means "2 times w", so it must not hide the letter.)
- A letter inside a longer symbol found at the same place does not count on its own: `$\hat{y} = 1$` explains ŷ
  only, not y. (Added during implementation, T016: course 1 has both y and ŷ.)
- A hover symbol is not shown when a glossary entry with the same symbol is already in the popup: "the loss $L$"
  explains the loss once. (Added during implementation, T016.)
- Hovering shows "**symbol** meaning" and the details, in the same popup and style as glossary entries. When one text
  mentions both kinds, the popup lists them in the order they appear.
- Hover symbols are never listed at the bottom of the text panel.
- `symbols` is optional and defaults to none, so a course without it behaves as today.

## Guarantees

- A page without hover symbols lays out exactly as today.
- The automated check (`python -m unittest`) keeps passing, and a new test covers the boundary change and the hover
  symbol rules above: found in maths, not outside it, never in the bottom list.
- The same test file draws the popup of every glossary entry and hover symbol of both courses, because popups appear
  only when the mouse moves and the page check never draws them. A typo in a symbol's maths fails this test instead
  of crashing the window on hover.
- Hover popups work in the window only. Exports (`--save`) look the same with or without hover symbols.
