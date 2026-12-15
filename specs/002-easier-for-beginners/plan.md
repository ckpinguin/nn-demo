# Implementation Plan: Easier for Beginners

**Branch**: `main` (the setup script reports `002-easier-for-beginners`; no such git branch exists) |
**Date**: 2026-12-15 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `/specs/002-easier-for-beginners/spec.md`

**Note**: This template is filled in by the `/speckit-plan` command; its definition describes the execution workflow.

## Summary

This plan makes the project easier for beginners in two places: the README and the text of both courses. No numbers,
plots or controls change.

- **README (US1, US3, US5)**: rewritten in the learner's order. It covers what you need, opening a terminal, numbered
  setup steps each with "You should see", starting course 1, using a course, and coming back later. Nine symptom-first
  Troubleshooting entries follow, then a clearly labelled part for people who change the courses. Commands are given
  for macOS and Linux and for Windows (PowerShell, marked "not yet tested"). The README says which systems were
  actually tested.
- **Courses (US2, US4)**: a plain-language pass over all 69 pages, against one set of rules
  ([contracts/page-style.md](contracts/page-style.md)) and one term list shared by both courses. Course 2's code
  pages get explanations for non-programmers. Course 2's nudge size is renamed from $h$ to $t$, because $h$ also
  means the hidden answers.
- **One small code change**: `tutorkit.py` gains **hover symbols**, explanations for letters such as $w$ or $h_1$
  that appear in the hover popup but not in the list at the bottom of the page. Every symbol can then be explained
  without crowding the text panels. The boundary rule for glossary patterns is relaxed so code notation like `.T` can
  be explained.
- **Review aid**: a wording report script in the spec folder measures sentence length, unexplained symbols and free
  panel space per page. The baseline is 18 and 15 sentences over 20 words, and 5.8% free space on the tightest page.

The reasoning for each decision is in [research.md](research.md).

## Technical Context

**Language/Version**: Python 3.14 (this machine: 3.14.4) and 3.15.2, as verified in feature 001. The pinned packages
accept 3.12 or newer; whether the README may say so is checked in quickstart §8.

**Primary Dependencies**: numpy 2.5.3, matplotlib 3.11.2, scikit-learn 1.9.1, pinned in `requirements.txt`. No new
dependencies. `uv` and `docker` are used for verification only, not by the project.

**Storage**: Files only: `README.md`, the two course modules, `tutorkit.py`, comments in `tinynet.py`, and the 69
preview PNGs in `pages/`.

**Testing**: The existing `python -m unittest` check: every page opens and fits, slopes, data, code labels and export.
It gains one test for the glossary change. Wording is checked with the review script and by reading. The README is
checked by following it on a fresh copy and in a fresh Ubuntu container, and with people (quickstart §10).

**Target Platform**: Desktop macOS, Linux and Windows for learners. Verification on Linux (Ubuntu 26.04.1); macOS
and Windows are labelled "not yet tested" unless run there.

**Project Type**: Desktop teaching application (two matplotlib window courses) plus a standalone script and its
README.

**Performance Goals**: None new. The automated check stays at about half a minute, and pages open as fast as today.

**Constraints**:

- Only words change on the pages: numbers, plots, sliders, buttons and page order stay (FR-020). No pages are added,
  removed or split.
- Every page must still fit its text panel without smaller text. Free space today: median 31% (course 1) and 36%
  (course 2); tightest course 1 step 38 (5.8%), course 1 step 36 (12.7%), course 2 step 1 (12.8%).
- The code shown in course 2 (`Net.forward`, `Net.backprop`, `deep_slopes`) does not change. Its comments may be
  reworded if the code-label test still passes.
- The macOS and Linux setup commands stay as today. Windows commands are new.
- `nn.py` is out of scope, apart from how the README describes it.

**Scale/Scope**: The README is 91 lines today and will grow to an estimated 250–300 with three systems and nine
Troubleshooting entries. There are 69 pages with about 7,250 words, plus plot texts and 21 glossary entries. Roughly
20 to 30 hover symbols are added (the wording report gives the exact list), plus about 6 code-notation entries.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

`.specify/memory/constitution.md` is still the unfilled template, so it sets no gates. Run `/speckit-constitution` to
add principles. In their place, this plan keeps the conventions feature 001 established:

| Convention (from feature 001) | This plan | Status |
| --- | --- | --- |
| No new dependencies | None added; `uv` and `docker` only for verification | Pass |
| The automated check passes before every commit | Run after every part of the course pass (quickstart §1) | Pass |
| The code course 2 shows stays as it is | Code unchanged; comments only, with the code-label test passing | Pass |
| Window code single-threaded | Hover symbols reuse the existing hover handler | Pass |
| README claims only what was verified | FR-011, research R2 and R5 | Pass |

**Post-design re-check (after Phase 1)**: unchanged, all pass. The one interface change, hover symbols in
[contracts/glossary.md](contracts/glossary.md), is optional for course modules and leaves existing pages unchanged.
Quickstart §2 confirms this before the course pass starts.

## Project Structure

### Documentation (this feature)

```text
specs/002-easier-for-beginners/
├── spec.md
├── plan.md               # this file
├── research.md           # Phase 0
├── data-model.md         # Phase 1: terms, page text, entries, troubleshooting, walkthroughs
├── quickstart.md         # Phase 1: validation scenarios
├── contracts/
│   ├── readme-outline.md   # README sections, order and required content
│   ├── page-style.md       # plain-language rules for every page
│   ├── glossary.md         # glossary entries and the new hover symbols in tutorkit
│   └── troubleshooting.md  # the nine Troubleshooting entries, verified or not
├── checklists/requirements.md
├── tasks.md              # Phase 2 (/speckit-tasks), not created here
│   # created during implementation:
├── terms.md              # the term list, and the "for a later feature" list
├── readme-facts.md       # carry-over list from today's README
├── walkthroughs.md       # records of the walkthroughs with people
└── tools/wording_report.py   # review aid (research R9), not part of the automated check
```

### Source Code (repository root)

```text
README.md            # rewritten per contracts/readme-outline.md and contracts/troubleshooting.md
nn_tutor.py          # course 1: page texts, plot words, slider labels, GLOSSARY, new SYMBOLS
backprop_tutor.py    # course 2: the same, the h → t rename, code-page explanations, code-notation entries
tutorkit.py          # hover symbols and the relaxed pattern boundary (contracts/glossary.md)
tinynet.py           # comments only, if at all
tests/test_glossary.py   # new: the boundary rule and hover symbols
pages/*.png          # all 69 previews exported again
```

**Structure Decision**: The existing flat layout stays. Course text lives in the course modules, as today. The
review script and the working lists live in the spec folder, because they serve this feature's review and are not
part of the project the learners run.

## Order of Work

Each step ends with the automated check passing, and can be committed on its own.

1. **Groundwork**: the wording report (with `--entries`), then `tutorkit.py` hover symbols and boundary change, with
   `tests/test_glossary.py`. Quickstart §2 must show no difference.
2. **Term list** (`terms.md`): every idea, word, symbol and first page, for both courses (research R7). It includes
   the h → t decision.
3. **README getting started (US1)**: `readme-facts.md` first, then README sections 1 to 7. Verify with quickstart §6
   and §8.
4. **Course 1 pass (US2)**, part by part (6 parts). Add `SYMBOLS`. Re-export course 1 previews.
5. **Troubleshooting (US3)**: README section 8. Verify with quickstart §5 and §7.
6. **Course 2 pass (US4)**, part by part (5 parts), including code pages and code-notation entries. Re-export
   course 2 previews.
7. **README structure (US5)**: section 9, carry-over ticked (quickstart §9), and the final "no programming"
   statement once both courses meet it.
8. **Walkthroughs** with people (quickstart §10), with follow-up rewording. Then macOS and Windows if machines are
   available (quickstart §11).

US1 and US5 both edit the README. Doing section 9 last keeps each README change reviewable on its own.

## Complexity Tracking

No constitution violations to justify. One design choice adds code to a mostly wording-only feature: hover symbols
in `tutorkit.py`, about 20 lines plus a test. The simpler alternatives fail the spec. Listing letters as ordinary
entries overflows the tightest pages (FR-021), and leaving them without hover explanations fails FR-013. See research
R8.
