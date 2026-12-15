# Walkthroughs: Easier for Beginners

Records of people following the README and the courses (research.md R13, quickstart.md §10). One block per session,
with the fields of data-model.md, Walkthrough record.

| Field | Meaning |
| --- | --- |
| date, reader | date, and the reader's background (terminal? Python? neural networks? programming?) |
| what | README setup, coming back later, course 1, or course 2 |
| system | operating system and Python version |
| times | minutes to course 1 (SC-001); minutes to reopen (SC-002) |
| unclear sentences | course, step, sentence, for each sentence not understood after reading it twice (SC-006) |
| summary | whether each point of the summary page was explained in their own words (SC-007) |
| follow-up | what was reworded as a result |

## Sessions

### 2026-12-15 — dry run of the README by the implementing agent (T015)

| Field | Record |
| --- | --- |
| date, reader | 2026-12-15, the implementing agent, following the text literally. Not a beginner: this is a dry run, not SC-001. |
| what | README sections 3–6 on a fresh copy of the working tree (`git ls-files -co`, without `.venv`) |
| system | Ubuntu 26.04.1, Python 3.14.4 |
| times | not measured (not a beginner) |
| unclear sentences | none found by the agent; see follow-up |
| summary | — |
| follow-up | see below |

- Section 3: `ls` lists `README.md` and `nn_tutor.py`, as the README says.
- Step 1: `python3 --version` printed `Python 3.14.4`.
- Step 2: `python3 -m venv .venv` printed nothing and created `.venv`.
- Step 3: after `source .venv/bin/activate`, the prompt starts with `(.venv)` and `python` is the environment's.
- Step 4: **not run**. It needs the internet, which this session does not have. Feature 001 (T031) ran the same
  command successfully with Python 3.15.
- Step 5 without step 4: `ModuleNotFoundError: No module named 'numpy'`, which is Troubleshooting entry T3, cause 2.
- Step 5 with the project's installed environment: the course starts and creates its window (TkAgg). In this
  automation sandbox the window closes again after about 3 seconds; a plain `plt.show()` does the same. Seeing the
  window stay open is left for the walkthrough with a person (T045).
- Fixes made to the README during the dry run: step 5 now mentions the first-start message "Matplotlib is building
  the font cache".

## Still open (2026-12-15)

These sessions need people or machines the implementing agent did not have (tasks.md T045–T048):

- T045: the README with a reader who has never used a terminal (SC-001, SC-002), including seeing the course window
  stay open.
- T046: course 1 with a reader new to neural networks (SC-006, SC-007).
- T047: course 2 with a reader who finished course 1 and has never programmed.
- T048: README sections 3 to 6 on a Mac and on Windows. Until then, both stay "not yet tested" in `README.md` and in
  contracts/troubleshooting.md.
