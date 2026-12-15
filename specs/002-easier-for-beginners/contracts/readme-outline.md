# Contract: README outline

The README is the learner's interface to the project. This contract fixes its sections, their order, and what each
one must contain. Wording is free within [page-style.md](page-style.md) rules 1–3 (short sentences, one word per
idea, explain on first use).

Markers: **[L]** learner section, **[M]** maintainer section. Every [L] section comes before every [M] section
(FR-023).

## 1. Neural Network Demo [L]

- Two or three sentences: two step-by-step courses that show how a neural network works and learns, built around an
  office voting on comfort at 3 pm.
- Who it is for, and what you need to know: no maths beyond +, −, × and ÷, and no programming (FR-017).
- One preview image (today's course 1 step 29).

## 2. What you need [L]

- **Python 3.14 or newer**, or 3.12 or newer if research R2 confirms it. How to check: the version command from step
  1 of section 4. Where to get it: https://www.python.org/downloads/. Then the sentence "Verified with Python … and the
  versions pinned in `requirements.txt`", with "pinned" explained in plain words ("the exact package versions listed
  in requirements.txt").
- **A terminal**: one sentence on what it is (a window where you type commands and the computer answers in text),
  and its name on each system: Terminal on macOS and Linux, PowerShell on Windows.
- **The project folder**: download it as a ZIP from the repository page and unpack it, or copy it with
  `git clone <url>` if you use git.
- **Tested on**: which systems the commands were run on (FR-011). Example: "Tested on Linux. The macOS and Windows
  commands have not been tested yet; if one does not work, see Troubleshooting."

## 3. Open a terminal in the project folder [L]

Per system, as in research R4. It ends with the check: list the folder (`ls`, Windows `dir`), and you should see
`README.md` and `nn_tutor.py`.

## 4. Set up (once) [L]

Numbered steps. Each has: what to do; one plain sentence on what it is for; the command block(s) from research R3;
**"You should see:"** with the expected result (FR-003).

1. **Check Python.** You should see `Python 3.14.…` or newer.
2. **Create the environment.** "An environment is a private folder, `.venv`, holding the packages for this project
   only, so they don't mix with anything else on your computer." You should see no message, and a new folder
   `.venv`.
3. **Activate it.** "From now on, this terminal uses the environment." You should see `(.venv)` at the start of the
   line. Also say: needed again in every new terminal window (FR-004).
4. **Install the packages.** "Packages are code other people wrote that the courses use: numpy for numbers,
   matplotlib for the window and plots, scikit-learn for one comparison. requirements.txt lists them." You should
   see, after a minute or two, a last line starting with `Successfully installed`.
5. **Start course 1.** You should see a window with the first page, "The question" (FR-005).

Between steps 2 and 3, one sentence on the `python3` (Windows `py`) → `python` rule (research R3).

## 5. Using a course [L]

From today's README: Back / Next buttons or the arrow keys, sliders and buttons ("nothing can break"), hover over
symbols for an explanation, close the window to stop.

## 6. Coming back later [L]

Three steps: open a terminal in the project folder (section 3), activate (section 4, step 3), start a course. Say
that installing is not needed again.

## 7. The courses [L]

- Order: course 1, then course 2. The commands `python nn_tutor.py` and `python backprop_tutor.py`, with the step
  counts (38, 31).
- What each covers (today's "What the courses cover", reworded per [page-style.md](page-style.md)). Course 2's
  preview image (today's step 25).
- `--step 20` to open at a given step.
- All pages as images in the folder `pages`, for looking at without running anything.
- After the courses: `python nn.py`, the whole thing in about 100 lines with the scikit-learn library, for readers who
  want to see it in plain code.

## 8. Troubleshooting [L]

The entries from [troubleshooting.md](troubleshooting.md), in that order, each with a heading that names the symptom.
A one-line note at the top: "Find what you see below. Messages are quoted exactly, so you can search this page for
words from yours."

## 9. For people who change the courses [M]

The heading names the audience, for example "For people who change the courses".

- **Export**: `--save pages`, file naming, removal of leftover pages (today's text).
- **Check**: `python -m unittest`, what it checks, how long it takes (today's text).
- **Files**: today's table.

## Carry-over

Every fact and instruction in today's README appears in one of the sections above. The item-by-item list is
`readme-facts.md` ([data-model.md](../data-model.md), README section). The only fact that changes is the "no maths"
statement, which section 1 extends with "and no programming" (FR-024).
