# Research: Easier for Beginners

**Feature**: [spec.md](spec.md) | **Plan**: [plan.md](plan.md) | **Date**: 2026-12-15

Measurements were taken on 2026-12-15 on Ubuntu 26.04.1 with the project's `.venv` (Python 3.14.4, numpy 2.5.3,
matplotlib 3.11.2, scikit-learn 1.9.1), by collecting what every page passes to the text panel.

## R1. README outline

**Decision**: One README, in this order:

1. What this is, who it is for, what you need to know (no maths beyond +, −, × and ÷, no programming), one preview.
2. What you need: Python, a terminal, the project folder.
3. Open a terminal in the project folder.
4. Set up, once: numbered steps.
5. Start course 1, and how to use the window.
6. Coming back later.
7. The courses: order, contents, previews, `--step`, and `nn.py` as an optional extra after the courses.
8. Troubleshooting.
9. For people who change the courses: export (`--save`), the automated check, the file list.

The full outline, with headings and what each section must contain, is in
[contracts/readme-outline.md](contracts/readme-outline.md).

**Rationale**: It follows the order a beginner needs things in (FR-001 to FR-006, FR-023). `--step` stays with the
learner material because "open at step 20" helps a learner come back to where they stopped. `--save` is for making
handouts and previews, so it moves to the maintainer part.

**Alternatives considered**:

- A separate beginner guide next to the README. Rejected: the spec keeps the README as the single entry point, and two
  documents drift apart.
- One full section per operating system. Rejected: it repeats every explanation three times. Steps are shared, and
  only the command blocks differ (R3).

## R2. Python versions

**Decision**: The README asks for "Python 3.14 or newer" and keeps "verified with Python 3.14 and 3.15.2". During
implementation, run all three programs and the automated check under Python 3.12 and 3.13 (installed with `uv`). If
everything passes, the requirement becomes "3.12 or newer" and those versions are added to the verified list.

**Rationale**: The pinned packages accept 3.12 or newer (numpy 2.5.3 and scipy 1.18.1 declare `>=3.12`, matplotlib and
scikit-learn `>=3.11`). Only 3.14 and 3.15.2 have been run, and FR-011 forbids claiming what was not run. A lower
minimum helps beginners whose system already has 3.12 or 3.13: they don't need a second Python.

**Alternatives considered**: "3.12 or newer" straight away. Rejected: it would claim more than was verified.

**Outcome (2026-12-15, T010)**: not run. Python 3.13.18 (via `uv`) and a `python:3.12-slim` image are on this machine,
but the pinned packages are not in any local cache, and this session has no network access to download them. The
README therefore asks for "Python 3.14 or newer". Quickstart §8 is still open; run it on a machine with network
access to widen the requirement.

## R3. Commands per operating system

**Decision**: Each setup step has one shared explanation and up to two command blocks, labelled
**macOS and Linux** and **Windows (not yet tested)**:

| Step | macOS and Linux | Windows (PowerShell) |
| --- | --- | --- |
| Check Python | `python3 --version` | `py --version` |
| Create the environment | `python3 -m venv .venv` | `py -m venv .venv` |
| Activate it | `source .venv/bin/activate` | `.venv\Scripts\Activate.ps1` |
| Install the packages | `pip install -r requirements.txt` | `pip install -r requirements.txt` |
| Start course 1 | `python nn_tutor.py` | `python nn_tutor.py` |

Rule for the beginner, said once in plain words: before activation, type `python3` (Windows: `py`). After activation,
type `python` on every system.

The macOS and Linux commands stay exactly as today. Windows uses PowerShell, the default terminal in Windows 10 and
11.

**Rationale**:

- On Debian and Ubuntu, `python` does not exist outside an environment. On Windows, `python` can open the Microsoft
  Store instead of running Python. `py` is installed by the python.org installer and by the Python install manager,
  so it is the safest name to use on Windows before activation.
- After activation, `python` exists on all three systems.
- PowerShell is what Windows opens from File Explorer (R4).

**Alternatives considered**:

- `python -m pip install` everywhere. Rejected: it changes today's verified command for no gain once the environment
  is active.
- Windows Command Prompt (`.venv\Scripts\activate.bat`). It is kept only as a fallback in the Troubleshooting entry
  for blocked scripts ([contracts/troubleshooting.md](contracts/troubleshooting.md), T6).

## R4. Opening a terminal in the project folder

**Decision**:

- **macOS**: open Terminal (Spotlight: type "Terminal"), type `cd` and a space, drag the project folder into the
  window, press Return.
- **Linux**: in the file manager, right-click inside the project folder and choose "Open in Terminal". Otherwise use
  `cd` followed by the folder path, as on macOS.
- **Windows**: in File Explorer, open the project folder, click the address bar, type `powershell`, press Enter.

Each step ends with a check: the folder name appears in the terminal prompt, and the "list the folder" command shows
`README.md` (macOS and Linux: `ls`, Windows: `dir`).

**Rationale**: Dragging the folder and typing into the address bar work on every recent version of these systems,
with no setting to enable. The listing check lets a beginner confirm they are in the right place before anything can
go wrong (FR-003).

**Alternatives considered**: macOS "New Terminal at Folder" and the Windows 11 "Open in Terminal" menu entry.
Rejected as the main way: they depend on the system version or a setting. They may be mentioned as shortcuts.

## R5. Which systems count as verified

**Decision**: Linux is verified on this machine, plus a fresh Ubuntu container that has Python but neither the venv
package nor window support. This also reproduces Troubleshooting entries T2 and T5. macOS counts as verified only if
someone runs the steps on a Mac before release; otherwise it is labelled "not yet tested" like Windows. The README says
in one sentence, near the top of the setup, which systems were tested.

**Rationale**: FR-011. Feature 001's plan says the project was developed on macOS, but this machine runs Linux, and
there is no record of the current README being run on a Mac.

## R6. Troubleshooting entries

**Decision**: Nine entries. Their exact symptoms, causes, fixes and verification status are in
[contracts/troubleshooting.md](contracts/troubleshooting.md). Messages were reproduced here where possible:

- **No window**: with window support missing, `python nn_tutor.py` prints
  `UserWarning: FigureCanvasAgg is non-interactive, and thus cannot be shown` and exits with status 0. With no screen
  at all, it exits silently. Both were reproduced. The entry is headed by the plain symptom ("The course ends at once
  and no window opens") and quotes the warning underneath, so it is found either way.
- **Too old a Python**: the pins need at least 3.11 or 3.12, so an older Python fails at the install step with
  "No matching distribution found". This is a common trap on macOS, where the Python offered by Apple's command line
  tools is older. It gets its own entry (T7), beyond FR-008's minimum.
- **pip outside an environment** on Debian and Ubuntu: `error: externally-managed-environment`. It shows up when the
  beginner skips activation and goes straight to installing, so it gets an entry too (T8).

**Rationale**: FR-007 and FR-008. Of the six required problems, all except the Windows one (T6) can be reproduced on
Linux.

**Alternatives considered**: making the course print a plain message itself when no window can open. It would help,
but it changes program behaviour, and the spec limits the setup part to explanation. Noted as a candidate for a later
feature.

## R7. How the course pass is done

**Decision**:

1. Before any page is reworded, build the **term list** ([data-model.md](data-model.md)): every idea, the one word
   for it, its symbol, and the page where each course introduces it. Both courses and the README then use it.
2. Course 1, part by part, then course 2, part by part. Each page is reworded against
   [contracts/page-style.md](contracts/page-style.md).
3. After each part: run the automated check and the wording report (R9), and read the part start to finish.

**Rationale**: Course 2 builds on course 1's words (FR-016), so the words are fixed first. Working part by part keeps
every commit with a passing check.

## R8. Explaining symbols on hover without crowding the page

**Finding**: Every glossary entry a page mentions adds one line to the list at the bottom of its text panel. The
letters that stand for the network's values (x, w, b, z, h, p, v, c, y, q, L …) appear on most pages, between 61 and
94 times each in the maths of the two courses. Listing them would add up to about 10 lines to most pages. Free space
today: median 31% of the panel in course 1 and 36% in course 2, but only 5.8% on course 1's summary (step 38), 12.7% on
course 1 step 36, and 12.8% on course 2 step 1.

**Decision**: Add a second kind of entry, the **hover symbol**. It is matched only inside maths notation and only with
the exact letter case, shown in the hover popup, and never listed at the bottom of the page. The bottom list keeps
today's entries (σ, ln, loss …). Letters are still explained in words where they first appear (FR-013). See
[contracts/glossary.md](contracts/glossary.md).

**Rationale**: FR-013 asks for hover everywhere, and FR-021 asks that every page still fits. Matching only inside maths
avoids false hits on ordinary words and on code. For example, `e` in course 2's code means the blame, not Euler's
number.

**Alternatives considered**:

- Make the letters ordinary entries. Rejected: it overflows the tight pages and buries the useful entries.
- Explain letters only in the text. Rejected: it fails FR-013's hover requirement.

## R9. A wording report, not a new check

**Decision**: A review script in the spec folder, `specs/002-easier-for-beginners/tools/wording_report.py`. It opens
every page without a window, like the automated check, and prints per page:

- sentences or bullet items longer than 20 words;
- the number of pieces of maths notation;
- letters and symbols in maths that have neither an entry nor a hover symbol;
- glossary terms appearing for the first time;
- free space in the text panel.

It ends with the totals that SC-008 and SC-009 need.

**Rationale**: The spec adds no automated wording check, but SC-008 and SC-009 need numbers, and the free space tells
the writer how much room a page has before rewording. The counting rules are those of the baseline: a sentence ends at
".", "!", "?" or a line break, and a piece of maths notation counts as one word.

**Alternatives considered**: a unit test that fails above 20 words. Rejected for this feature (spec Assumptions). It
could be added later to keep the wording from drifting back.

## R10. Course 2 uses h for two things

**Finding**: Part 1 of course 2 calls the nudge size $h$ (slider "nudge $h$", steps 2 to 8 and 14). Part 3 uses
$h_1$ and $h_2$ for the hidden answers, as course 1 does.

**Decision**: The nudge size becomes $t$ ("a tiny nudge $t$"). Neither course uses $t$ in its maths yet ($s$ is
taken by the sum in course 2's plus box), and "t for tiny" is easy to remember. The hidden answers keep $h$, matching course 1. The
nudging function in course 2's helpers is not shown to learners and keeps its parameter name.

**Rationale**: FR-016, one word and one symbol per idea. A beginner meeting $h$ again in part 3 would carry over the
wrong meaning.

## R11. Course 2's code pages

**Finding**: Steps 23 to 28 show real code or tables of numbers. They use programming notation that no page explains
to a non-programmer: `=` as "store under a name", `def` and `return`, `self.`, `@`, `.T`, `np.outer`, `.mean(axis=0)`,
`len`, and a `for` loop. The code calls the blame `e` while the text calls it δ.

**Decision**:

- Step 23 ("Many neurons: a table of weights") gets a short "how to read code" paragraph: a line computes the right
  side and stores it under the name on the left, and `np.` means "from numpy, the numbers library".
- Each other piece of notation is explained in the text where it first appears and gets a glossary entry, so that
  hovering over it in the code shows the explanation.
- The text says once that the code names the blame `e`.

Free space on these pages ranges from 26% (step 28) to 51% (step 27).

**Rationale**: FR-018 keeps the code unchanged, so the explanation has to sit around it. No page may be added
(FR-020), so the "how to read code" paragraph goes on the first page that shows tables in code form.

## R12. Previews and the automated check

**Decision**: Re-export both courses into `pages/` after each course's pass (FR-022). It takes about 30 s for all 69
pages. The README's two preview images (course 1 step 29, course 2 step 25) keep their file names, because no page is
added or removed.

## R13. Walkthroughs

**Decision**: The walkthroughs (SC-001, SC-002, SC-006, SC-007) are done by people, after implementation. The
maintainer records each one in `specs/002-easier-for-beginners/walkthroughs.md`: date, reader's background, system,
times, sentences marked unclear (course, step, sentence) and how the summary was explained. A sentence marked unclear
leads to rewording and a short re-read of that page. It does not require repeating the whole walkthrough.

**Rationale**: These success criteria can only be measured with a real beginner. Recording them keeps the result
checkable, as feature 001 did with its remaining by-eye check.
