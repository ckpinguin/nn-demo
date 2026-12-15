# Data Model: Easier for Beginners

**Feature**: [spec.md](spec.md) | **Plan**: [plan.md](plan.md)

This feature stores no user data. The "entities" are the pieces of text the work produces and checks, and the rules
each one must follow.

## Term

One idea taught by the courses, with the one word and symbol used for it everywhere (FR-016). The term list is written
before any page is reworded and kept in `specs/002-easier-for-beginners/terms.md`.

| Field | Meaning | Example |
| --- | --- | --- |
| idea | what it is, in plain words | how strongly an input counts |
| word | the one word used in text, plots and README | weight |
| symbol | its letter or sign in maths, if any | $w$ |
| everyday word | the course's everyday name, if any | knob (for weights and biases together) |
| standard term | yes if learners meet it in other texts and it must stay (FR-016) | yes |
| introduced | course and step where it is first explained | course 1, step 4 |
| entry kind | glossary entry, hover symbol, or none ([contracts/glossary.md](contracts/glossary.md)) | hover symbol |

**Rules**:

- No two terms share a word or a symbol within a course. The nudge size in course 2 becomes $t$ (research R10).
- Every symbol that appears in a course's maths has a term with entry kind "glossary entry" or "hover symbol".
- A term used in course 2 but introduced in course 1 is introduced again briefly, in words, on its first course 2
  page, because a learner may start course 2 on another day.

## Page text

What one page shows in words. It is part of a page in a course, identified by course, step number and title.

| Field | Meaning |
| --- | --- |
| title | the step title in the progress bar and window |
| panel blocks | the headings, paragraphs, formulas and boxes in the text panel |
| plot words | plot titles, axis labels, notes and legends inside the plots |
| slider labels | the labels of the page's sliders |

**Rules** (all from [contracts/page-style.md](contracts/page-style.md)):

- Every sentence and bullet item in the panel has at most 20 words, counting a piece of maths as one word (FR-015).
- Every formula has a sentence in words on the same page (FR-014).
- A term is explained in words on the page that introduces it (FR-013).
- The text fits the panel: the automated check reports no layout problem (FR-021).
- Numbers, plots, controls and the page order are unchanged (FR-020).

## Glossary entry and hover symbol

The explanations behind the hover popup and the list at the bottom of the text panel. Formats in
[contracts/glossary.md](contracts/glossary.md).

| Kind | Found where | Hover popup | Bottom list |
| --- | --- | --- | --- |
| glossary entry (today's kind) | in any text in the window: text panel, plots, code listings | yes | yes, on every page whose text panel mentions it |
| hover symbol (new) | only inside maths notation, exact letter case | yes | no |

## Troubleshooting entry

One problem a beginner can meet during setup or when starting a course. The full catalogue is in
[contracts/troubleshooting.md](contracts/troubleshooting.md).

| Field | Meaning |
| --- | --- |
| id | T1 to T9, for cross-references in this plan only, not shown in the README |
| heading | the symptom in plain words, or the exact message |
| message | the exact text the beginner sees, if there is one, quoted |
| systems | which operating systems it applies to |
| verified | whether the symptom and the fix were reproduced, and where |
| cause | at most two plain sentences (FR-007) |
| fix | numbered steps, per system where they differ |
| see also | other entries with the same symptom (FR-008: T3 and T4 point to each other) |

## README section

| Field | Meaning |
| --- | --- |
| heading | as in [contracts/readme-outline.md](contracts/readme-outline.md) |
| audience | learner or maintainer. Every learner section comes before every maintainer section (FR-023). |
| facts carried over | the facts from today's README it now holds (FR-024, SC-011) |

The carry-over list is a table in `specs/002-easier-for-beginners/readme-facts.md`. It has one row per fact or
instruction in today's README and says which new section holds it. It is written before the README is rewritten and
ticked off afterwards.

## Walkthrough record

One session with a test reader, kept in `specs/002-easier-for-beginners/walkthroughs.md` (research R13).

| Field | Meaning |
| --- | --- |
| date, reader | date, and the reader's background (terminal? Python? neural networks? programming?) |
| what | README setup, coming back later, course 1, or course 2 |
| system | operating system and Python version |
| times | minutes to course 1 (SC-001); minutes to reopen (SC-002) |
| unclear sentences | course, step, sentence, for each sentence not understood after reading it twice (SC-006) |
| summary | whether each point of the summary page was explained in their own words (SC-007) |
| follow-up | what was reworded as a result |
