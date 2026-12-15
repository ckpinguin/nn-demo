---

description: "Task list for Easier for Beginners"
---

# Tasks: Easier for Beginners

**Input**: Design documents from `/specs/002-easier-for-beginners/`

**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/ (readme-outline.md, page-style.md,
glossary.md, troubleshooting.md), quickstart.md

**Tests**: One new test module, `tests/test_glossary.py`, which [contracts/glossary.md](contracts/glossary.md)
requires for the `tutorkit.py` change. Write it first and see it fail. No automated wording check is added (spec
Assumptions). Wording is measured with the review script from T003 and checked by reading. The existing
`python -m unittest` must pass at the end of every task that changes a `.py` file.

**Organization**: Tasks are grouped by user story, in priority order. US1, US3 and US5 all edit `README.md`, so they
run one after another. US2 (`nn_tutor.py`) and US4 (`backprop_tutor.py`) edit different files and both depend on the
term list (T008).

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies on incomplete tasks)
- **[Story]**: Which user story this task belongs to (US1–US5)
- Paths are relative to the repository root. The project is flat: modules in the root, tests in `tests/`, this
  feature's working files in `specs/002-easier-for-beginners/` (written `FD/` below).

## Course parts and steps

Needed by the course tasks below.

| Course | Part | Steps |
| --- | --- | --- |
| 1 (`nn_tutor.py`) | The question | 1–2 |
| 1 | One neuron | 3–10 |
| 1 | Neurons working together | 11–16 |
| 1 | How a network learns | 17–24 |
| 1 | Two inputs | 25–35 |
| 1 | Outlook | 36–38 |
| 2 (`backprop_tutor.py`) | Slopes | 1–8 |
| 2 | One neuron, backwards | 9–14 |
| 2 | A network, backwards | 15–21 |
| 2 | All afternoons, in code | 22–27 |
| 2 | Deep networks | 28–31 |

---

## Phase 1: Setup

**Purpose**: A working environment, a passing baseline, and the working files that later tasks fill in.

- [X] T001 Activate `.venv` and run `python -m unittest` from the repository root (quickstart.md §1). It must print `OK`. If `.venv` is broken, rebuild it as the current README's Troubleshooting says, then rerun.
- [X] T002 [P] Create the working files, each with a title and the table header from data-model.md:
  - `FD/terms.md`: sections "Course 1", "Course 2" and "For a later feature". Columns from data-model.md Term: idea, word, symbol, everyday word, standard term, introduced, entry kind.
  - `FD/readme-facts.md`: columns fact, today's section, new section, done.
  - `FD/walkthroughs.md`: the fields of data-model.md Walkthrough record.

---

## Phase 2: Foundational

**Purpose**: The wording report, the hover-symbol change in `tutorkit.py`, and the term list. US2 and US4 cannot start
before this phase is done. US1 needs only Phase 1 and may start at once.

- [X] T003 Write the review script `FD/tools/wording_report.py` (research.md R9). Like `tests/test_pages.py`, it uses the Agg backend, builds a `Tutor` for each course and shows every page, recording what `Tutor.write` receives.
  - **Default output, per page** (course, step, title): sentences or bullet items over 20 words, with the sentence; the number of pieces of maths notation; letters and symbols inside `$…$` that match neither a glossary entry nor a hover symbol; glossary terms appearing for the first time in that course; free space in the text panel, as the fraction between the lowest text block and the top of the bottom list.
  - **Totals at the end**: per course, sentences over 20 words, the longest sentence, unexplained symbols, and the lowest free space.
  - **Counting rules**: a sentence ends at ".", "!", "?" or a line break; each `$…$` counts as one word.
  - **`--entries` option**: prints only, per page, the entries in the bottom list and, for every text in the figure, the entries its hover popup would show.
  - Run it from the repository root with the project's Python.
- [X] T004 Run `FD/tools/wording_report.py` on the unchanged project and save its output as `FD/baseline-report.txt`. Confirm the totals match research.md:
  - 18 sentences over 20 words in course 1 and 15 in course 2;
  - longest sentences of 34 and 38 words;
  - lowest free space 5.8%, on course 1 step 38.

  If they differ, fix the script, not the numbers. Then save `--entries` output as `FD/entries-before.txt` (quickstart.md §2).
- [X] T005 [P] Write `tests/test_glossary.py` against contracts/glossary.md, before changing `tutorkit.py`. Build small `Course` objects inside the test; don't use the real courses. Cover:
  - (a) a pattern `\.T` is found in `X @ self.W.T`;
  - (b) a pattern `[Ll]oss` is still not found inside `glossy`;
  - (c) a hover symbol `w` is found in `$w \cdot x$` and in `$w_1$`, but not in `weight`, and not in a line without `$`;
  - (d) a hover symbol `h_1` is not found in `$h_12$`;
  - (e) `Tutor.write` lists glossary entries at the bottom of the panel but never hover symbols;
  - (f) when one text mentions an entry and a hover symbol, the popup lists both in the order they appear.

  Run `python -m unittest tests.test_glossary` and confirm it fails for the right reasons.
- [X] T006 Implement contracts/glossary.md in `tutorkit.py` (data-model.md Glossary entry and hover symbol: the "Found where", "Hover popup" and "Bottom list" columns):
  - `Course(..., symbols=())` stores 4-tuples `(letter, symbol, meaning, details)`.
  - `glossary_in` applies the no-letter boundary only on a side where the matched text begins or ends with a letter.
  - A new method finds hover symbols inside `$…$` only, case-sensitive, with no letter or digit directly before or after them.
  - `Tutor.on_move` collects hoverable texts from both kinds and builds the popup from both, in order of appearance.
  - `Tutor.write` keeps listing glossary entries only.
  - Update the module and `Course` docstrings.

  `python -m unittest` passes, `tests.test_glossary` included.
- [X] T007 Run quickstart.md §2: save `--entries` output as `FD/entries-after.txt` and diff it with `FD/entries-before.txt`. There must be no difference. If there is, change T006's boundary rule until there is none. Then delete both entries files.
- [X] T008 Fill `FD/terms.md` for both courses, one row per idea, following data-model.md Term (Term.idea, Term.word, Term.symbol, Term.everyday word, Term.standard term, Term.introduced, Term.entry kind) and its three rules.
  - Take the symbol inventory from the wording report's unexplained-symbols list, and the first pages from its first-appearance lists.
  - Record the decision of research.md R10: in course 2, the nudge size is $t$ and $h$ stays the hidden answers.
  - Record research.md R11: the code's `e` is the blame δ.
  - Where the courses use two words for one idea today, choose one, add a note, and list the pages to change.

**Checkpoint**: The report works, hover symbols work without changing any page, and every idea has one word. The
course passes can start.

---

## Phase 3: User Story 1 - From nothing to course 1, following only the README (Priority: P1) 🎯 MVP

**Goal**: A beginner with Python installed gets course 1 open by following only the README, and knows how to come
back later (FR-001 to FR-006, FR-010, FR-011).

**Independent Test**: quickstart.md §6. On a fresh copy, follow README sections 3 to 6 literally until course 1 opens,
then reopen it from a new terminal using only "Coming back later".

- [X] T009 [P] [US1] Fill `FD/readme-facts.md` with one row per fact or instruction in today's `README.md`: data-model.md README section ("facts carried over"), and contracts/readme-outline.md "Carry-over". Each row names the new section from the outline that will hold it. Include the verified versions, setup commands, troubleshooting text, run commands with step counts, course order, navigation, hover, `--step`, `--save`, export naming and leftover removal, course contents, both preview images, the `pages` folder, the "no maths" statement, the check (command, duration, what it checks, failure naming) and the file table.
- [ ] T010 [P] [US1] **Blocked: no network in this session; outcome recorded in research.md R2, README keeps "3.14 or newer".** Run quickstart.md §8 (Python 3.12 and 3.13 with `uv`). Add the outcome to research.md R2 under a new line "Outcome (date)". If both pass, the README asks for 3.12 or newer and lists 3.12 and 3.13 as verified; otherwise "3.14 or newer".
- [X] T011 [US1] In `README.md`, write sections 1 to 3 of contracts/readme-outline.md. Section 1 keeps today's "No maths beyond +, −, × and ÷" for now; T041 adds "no programming". Section 2 uses T010's Python version. Section 3 follows research.md R4.
  - Keep every later part of today's README, unchanged, below the new sections, so that nothing is lost before US3 and US5 replace it.
  - Give every command for "macOS and Linux" and for "Windows (not yet tested)", as research.md R3 shows.
  - Name the tested systems as research.md R5 says (FR-011). Until T028 and T048 have run, that is "Linux".
- [X] T012 [US1] In `README.md`, write section 4 "Set up (once)" with the five numbered steps of contracts/readme-outline.md §4, the commands of research.md R3, and a "You should see:" line per step (FR-003). Place the `python3` / `py` → `python` rule between steps 2 and 3. Explain in step 3 that activation is needed in every new terminal (FR-004). Remove today's Setup section once its facts are in, and tick their rows in `FD/readme-facts.md`.
- [X] T013 [US1] In `README.md`, write sections 5 "Using a course", 6 "Coming back later" and 7 "The courses" (contracts/readme-outline.md §5–§7). Move today's Run, navigation, "What the courses cover", preview images, `--step` and `nn.py` text into them. `--save` stays where it is until T040. Tick the moved rows in `FD/readme-facts.md`.
- [X] T014 [US1] Read `README.md` from the top to the "Start course 1" step and list every technical word met. Each must be avoided or explained where it first appears (FR-006: at least terminal, command, project folder, environment, activate, install, package, requirements file). Fix the text until the list of unexplained words is empty (SC-004). Check every sentence against contracts/page-style.md rules 1–3.
- [X] T015 [US1] Run quickstart.md §6 on a fresh clone. Type only what the README shows, on Linux, through course 1 opening and "Coming back later". Fix the README wherever it was followed exactly and did not work, and note each fix in `FD/walkthroughs.md` as a dry run.

**Checkpoint**: The README gets a beginner on Linux from nothing to course 1, and back again later. The Windows and
macOS commands are present and labelled.

---

## Phase 4: User Story 2 - Course 1 in plain language (Priority: P2)

**Goal**: Every page of course 1 meets contracts/page-style.md (FR-012 to FR-021 for course 1).

**Independent Test**: The wording report shows 0 sentences over 20 words and 0 unexplained symbols for course 1.
`python -m unittest` passes. A read-through finds every formula with a sentence in words and every term explained on
first use. The walkthrough (T046) confirms it with a reader.

- [X] T016 [US2] In `nn_tutor.py`, add `SYMBOLS` with one hover symbol per letter or sign in course 1's maths that is not a glossary entry. Take them from `FD/terms.md` (data-model.md Term.symbol, Term.entry kind; Glossary entry and hover symbol) and pass `symbols=SYMBOLS` to `Course`. Write each meaning in at most 12 words, and the details as where it is introduced plus one example. The wording report then shows 0 unexplained symbols for course 1.
- [X] T017 [US2] In `nn_tutor.py`, reword the `GLOSSARY` meanings and details, and the slider labels in `SLIDERS`, by contracts/page-style.md rules 1–3 and the words in `FD/terms.md`. Bottom-list lines must not get longer. Check them with the report's free-space column.
- [X] T018 [US2] In `nn_tutor.py`, apply contracts/page-style.md to part "The question" (steps 1–2): step title, text panel, plot titles, axis labels, notes, legends and box texts. Also follow data-model.md Page text, the rules for all four of its fields. Change words only (rule 9). Run the wording report and `python -m unittest`.
- [X] T019 [US2] In `nn_tutor.py`, the same for part "One neuron" (steps 3–10). Where step 4 first introduces $w$ and step 5 $b$, the text explains each in words before the formula (rule 3).
- [X] T020 [US2] In `nn_tutor.py`, the same for part "Neurons working together" (steps 11–16). Step 13 ("A third neuron combines the answers", 21 pieces of maths in 94 words today) walks through its numbers one bullet per computation (rule 6). Step 15's worked example does the same.
- [X] T021 [US2] In `nn_tutor.py`, the same for part "How a network learns" (steps 17–24). Penalty, ln and the loss follow rule 7: say the reader reads them off the curve or table and never computes them.
- [X] T022 [US2] In `nn_tutor.py`, the same for part "Two inputs" (steps 25–35).
- [X] T023 [US2] In `nn_tutor.py`, the same for part "Outlook" (steps 36–38). Step 38 has 5.8% free space, and step 36 12.7%: every added word must be paid for by a removed one (rule 10). Any page from T018–T023 that still breaks rule 6 or 10 goes into "For a later feature" in `FD/terms.md`.
- [X] T024 [US2] Read course 1 in the window from step 1 to 38. Check that every idea uses its word from `FD/terms.md` in text, plots and sliders (FR-016). Hover over each new symbol once to see its popup. Check that every formula has its sentence (rule 5). The wording report's course 1 totals must be 0 sentences over 20 words and 0 unexplained symbols, with no negative free space. **Done 2026-12-15 without a live window (it closes after about 3 s in this sandbox): every page rendered through the same drawing code and read, all texts read in a text dump, three hovers simulated through the real mouse handler (steps 6, 13, 18), and every popup drawn by `tests/test_glossary.py`. Totals: 0 sentences over 20 words, 0 unexplained symbols, lowest free space 5.8% (step 38), 0 layout problems. A person still reads it in the window during the walkthroughs (T045).**
- [X] T025 [US2] Export course 1 again: `python nn_tutor.py --save pages`. Run quickstart.md §4 for the `nn_tutor_step_*` files: only modified, 38 at most, none added or removed.

**Checkpoint**: Course 1 meets the rules. Its previews are up to date.

---

## Phase 5: User Story 3 - Something went wrong: find the symptom, follow the fix (Priority: P3)

**Goal**: Symptom-first Troubleshooting with the nine entries of contracts/troubleshooting.md (FR-007 to FR-009).

**Independent Test**: quickstart.md §7 and §5. Each reproducible problem, starting from its symptom, leads through the
README alone to a working course 1.

- [X] T026 [US3] In `README.md`, replace today's Troubleshooting with section 8 of contracts/readme-outline.md: the intro line, then entries T1–T9 of contracts/troubleshooting.md in that order. Follow data-model.md Troubleshooting entry: Troubleshooting entry.heading is the symptom; Troubleshooting entry.message is quoted exactly; Troubleshooting entry.cause is at most two sentences; Troubleshooting entry.fix is numbered steps per system; Troubleshooting entry.see also links T3 and T4 both ways.
  - Leave the ids T1–T9 out of the README.
  - Mark any entry or command for a system it was not reproduced on as "not yet tested" (FR-011).
  - Turn today's `# only if the environment is active` comment into a sentence (FR-009).
  - Tick the troubleshooting rows in `FD/readme-facts.md`.
- [ ] T027 [US3] Run quickstart.md §7 on Linux, in a fresh clone: T3, T4, T5, T7, T8 and T9. For each, start from the symptom, find the entry, follow it to a working course 1. Correct each quoted message to the exact text seen, in both `README.md` and contracts/troubleshooting.md. Set the "Verified" column of contracts/troubleshooting.md. **Partly done (2026-12-15), in a fresh clone without network:** T3 (cause 1 and its fix, cause 2's message), T4 simulated (both messages, `deactivate`, setup steps 2 and 3), T5 (both symptoms, `--save` fix), T7's message, T8's message, T9 completely. T2's quoted message corrected from the Debian venv source. **Open:** setup step 4 inside the fixes of T3, T4, T7 and T8 (needs the network), `rm -rf .venv` (not allowed in this session), T7's real cause (needs a Python older than 3.12), and every `sudo apt`/`dnf`/`brew` command. Details in contracts/troubleshooting.md, column Verified.
- [ ] T028 [US3] Run quickstart.md §5 in a fresh `ubuntu:26.04` container. Before installing Python, reproduce T1. Then reproduce T2 and T8, complete setup steps 1–4, reproduce T5's no-screen case and its `--save` fix, and run `python -m unittest`. Correct `README.md` and contracts/troubleshooting.md as in T027. **Blocked (2026-12-15):** no `ubuntu:26.04` image on this machine and no network to get one or to install packages. Until it runs, T1's and T2's commands stay marked "not yet tested" in the README.

**Checkpoint**: All Linux-reproducible entries are verified. T6 and the macOS and Windows variants are labelled "not
yet tested".

---

## Phase 6: User Story 4 - Course 2 in plain language, code pages included (Priority: P4)

**Goal**: Every page of course 2 meets contracts/page-style.md, including rule 8 for the code pages (FR-012 to FR-021
for course 2).

**Independent Test**: The wording report shows 0 sentences over 20 words and 0 unexplained symbols for course 2.
`python -m unittest` passes, including the code-label tests. `git diff tinynet.py` and the `deep_slopes` function show
changes in comments only. A reader who has never programmed can follow steps 23–28 (T047).

- [X] T029 [US4] In `backprop_tutor.py`, add `SYMBOLS` (as T016) for every letter in course 2's maths that is not a glossary entry. Include $h_1$, $h_2$ as hidden answers and the new $t$. Pass `symbols=SYMBOLS` to `Course`. Follow data-model.md Term.symbol and Term.entry kind.
- [X] T030 [US4] In `backprop_tutor.py`, rename the nudge size from $h$ to $t$ (research.md R10). Change the `SLIDERS` label (`"nudge $h$"` → `"tiny nudge $t$"`) and every text, formula, readout and plot label in steps 2–8 and 14 that means the nudge. The slider key and the `nudge()` helper's parameter are internal and may stay. Then search the course for `$h$` without a subscript: what remains must mean a hidden answer. Run `python -m unittest`.
- [X] T031 [US4] In `backprop_tutor.py`, add glossary entries for the programming notation in the four code listings: `Net.forward` (step 24), `Net.backprop` (step 25), `train` (step 27) and `deep_slopes` (step 28) (research.md R11, contracts/glossary.md). Reword the existing `@` entry.
  - **Notation to explain**: `def` and `return`, `self.`, `.T`, `np.outer`, `.mean(axis=0)` and `.sum(axis=0)`, `len`, a `for … in` loop with `range`, `zip` and `reversed`, `.append` and `.insert`, indexing such as `[-1]`, `[:-1]`, `[:, 0]` and `[:, None]`, and `if`.
  - **Patterns**: choose ones that match the code but no course text. Check with `--entries` that the entries appear only on steps 22–28.
- [X] T032 [US4] In `backprop_tutor.py`, reword the `GLOSSARY` meanings and details and the `SLIDERS` labels, as T017.
- [X] T033 [US4] In `backprop_tutor.py`, apply contracts/page-style.md to part "Slopes" (steps 1–8). Step 1 briefly explains again, in words, the course 1 terms the course builds on (data-model.md Term rules, third rule). ∂ and the chain rule follow rules 3, 5 and 7. Step 1 has 12.8% free space (rule 10). Run the wording report and `python -m unittest`.
- [X] T034 [US4] In `backprop_tutor.py`, the same for part "One neuron, backwards" (steps 9–14).
- [X] T035 [US4] In `backprop_tutor.py`, the same for part "A network, backwards" (steps 15–21). Step 17 (14 pieces of maths today) walks through its numbers one bullet per computation (rule 6).
- [X] T036 [US4] In `backprop_tutor.py`, the same for part "All afternoons, in code" (steps 22–27), with rule 8:
  - Step 23 gets the "how to read code" paragraph of research.md R11.
  - Steps 24, 25 and 27 explain every line of their listing in words.
  - One sentence says the code calls the blame `e`.
  - Comments in `Net.forward`, `Net.backprop` and `train` in `tinynet.py` may be reworded. Code lines must not change, and `FORWARD_MARKS` and `BACKPROP_MARKS` must still find their lines.
  - Confirm with `git diff tinynet.py` that only comment text changed, then run `python -m unittest`.
- [X] T037 [US4] In `backprop_tutor.py`, the same for part "Deep networks" (steps 28–31). Step 28 explains every line of `deep_slopes`. Its comments may be reworded, with code lines unchanged and `DEEP_MARKS` still matching. Step 31's five rules use the words of `FD/terms.md`. Any page from T033–T037 that still breaks rule 6 or 10 goes into "For a later feature" in `FD/terms.md`.
- [X] T038 [US4] Read course 2 in the window from step 1 to 31, as T024, also checking that course 2 uses course 1's words (FR-016). The wording report's course 2 totals must be 0 sentences over 20 words and 0 unexplained symbols, with no negative free space. **Done 2026-12-15 without a live window, as T024: every page rendered through the same drawing code and read, all texts read in a text dump (no unfilled placeholders, course 1's words throughout, "partial derivative" once on step 3), three hovers simulated through the real mouse handler (steps 2, 25, 28), and every popup drawn by `tests/test_glossary.py`. Totals: 0 sentences over 20 words, 0 unexplained symbols, lowest free space 9.4% (step 1), 0 layout problems. A person still reads it in the window during the walkthroughs (T045).**
- [X] T039 [US4] Export course 2 again: `python backprop_tutor.py --save pages`. Run quickstart.md §4 for the `backprop_tutor_step_*` files: only modified, 31 at most, none added or removed.

**Checkpoint**: Both courses meet the rules. All 69 previews are up to date.

---

## Phase 7: User Story 5 - Learner material first, maintainer material clearly separate (Priority: P5)

**Goal**: All learner material comes before a labelled maintainer part. Nothing from today's README is lost (FR-023,
FR-024).

**Independent Test**: quickstart.md §9. Every row of `FD/readme-facts.md` is ticked, and the headings alone show where
the learner part ends.

- [X] T040 [US5] In `README.md`, write section 9 of contracts/readme-outline.md under a heading that names its audience. Move into it what is still left of today's README below the new sections: export with `--save` (naming, leftover removal), the check, and the file table. Follow data-model.md README section.audience: no learner section may follow it. Reword by contracts/page-style.md rules 1–3. Add `tests/test_glossary.py` to the file table's description of `tests/`, and tick the rows in `FD/readme-facts.md`.
- [X] T041 [US5] In `README.md`, finish section 1 now that both courses meet FR-017: "No maths beyond +, −, × and ÷ and no programming knowledge are needed." Update section 7's course descriptions to the words of `FD/terms.md`.
- [X] T042 [US5] Run quickstart.md §9. Every row of `FD/readme-facts.md` must be ticked with its new section (data-model.md README section: facts carried over, SC-011). Then list the README headings alone and confirm the learner/maintainer split is obvious from them (SC-012).

**Checkpoint**: The README is complete. All five stories are done, apart from the walkthroughs with people.

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Final measurements, the walkthroughs with people, and the systems not tested yet.

- [X] T043 Run the full validation: `python -m unittest` (quickstart.md §1), the wording report (quickstart.md §3), and `git status --short pages` (quickstart.md §4). Save the report as `FD/final-report.txt`. Add the final numbers next to the baseline in `FD/checklists/requirements.md` under "Notes": sentences over 20 words, unexplained symbols, lowest free space.
- [X] T044 [P] Read the whole diff of `nn_tutor.py` and `backprop_tutor.py` once more for FR-019 and FR-020: no number, formula, plot, control or page order changed, and every claim is still correct. Revert anything that changed meaning. **Done 2026-12-15.** A syntax-tree comparison with HEAD, with every string blanked, shows code changes only in GLOSSARY, SYMBOLS, the `Course(...)` line and step 17's use of the values `network_page` already returned (course 2), plus two course 1 texts that now show values the page already computed (step 20's readout, step 35's last sentence). Every new number in the texts was checked against the code, every "step N" reference against the page it names, and every "From step N" of a hover against the first page that uses the symbol. Fixed: course 2 steps 29 and 30 said the marks of the log scale are 10 times apart, they are 100 times apart; step 27 said line 3 repeats line 4, it repeats lines 4 to 6; step 31 said nn.py runs the same network, it runs the same kind of network; step 1 said the loss is the penalty "for wrong chances", it now says how wrong the chances are; steps 15 and 17 wrote Σ as plain text, which no hover explained, now $\Sigma$; the hovers of `return` and $L$ were made more exact. Course 1 step 35: "Inputs:" became "Turned into inputs:", so that the conversion from °C and % stays visible. Nothing was reverted. Report, tests and pages redone afterwards; `FD/final-report.txt` updated (only four maths counts changed).
- [ ] T045 Hand this to the maintainer: the README walkthrough with a reader who has never used a terminal (quickstart.md §10; SC-001 within 15 minutes, SC-002 reopening within 1 minute on another day). Record it in `FD/walkthroughs.md` (data-model.md Walkthrough record: Walkthrough record.times, Walkthrough record.system, Walkthrough record.follow-up). Fix the README where the reader got stuck.
- [ ] T046 Hand this to the maintainer: the course 1 walkthrough with a reader new to neural networks (quickstart.md §10; SC-006 at most 1 unclear sentence per part, SC-007 summary in their own words). Record it in `FD/walkthroughs.md` (data-model.md Walkthrough record.unclear sentences, Walkthrough record.summary). Reword the marked sentences in `nn_tutor.py`, rerun the wording report and `python -m unittest`, and re-export the changed pages.
- [ ] T047 Hand this to the maintainer: the course 2 walkthrough with a reader who finished course 1 and has never programmed. Same records and follow-up as T046, in `backprop_tutor.py`.
- [ ] T048 If a Mac or a Windows machine is available, follow README sections 3 to 6 on it (quickstart.md §11); on Windows also reproduce T6. For each system where everything worked as written, remove "not yet tested" in `README.md` and in contracts/troubleshooting.md, and add the system to "Tested on". Otherwise leave the labels and note in `FD/walkthroughs.md` that it is open.
- [X] T049 Set the spec's **Status** in `FD/spec.md` to "Implemented (date)", listing any walkthrough or system still open, as feature 001 did. **Done 2026-12-15**, listing T045–T048, T010, T028 and T027 as open.

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: no dependencies.
- **Foundational (Phase 2)**: depends on Setup. It blocks **US2 and US4** only.
- **US1 (Phase 3)**: depends on Setup only. It can run alongside Phase 2.
- **US2 (Phase 4)**: depends on Phase 2 (hover symbols, report, term list).
- **US3 (Phase 5)**: depends on US1, because it edits the same README and needs its setup steps to refer to.
- **US4 (Phase 6)**: depends on Phase 2. It can run alongside US2, because the term list (T008) fixes the shared words.
  Doing it after US2 lets course 1's finished wording guide it, and is recommended for a single person.
- **US5 (Phase 7)**: depends on US1 and US3 (README), and T041 on US2 and US4 (the "no programming" statement).
- **Polish (Phase 8)**: T043 and T044 after all stories. T045 after US1 and US3. T046 after US2. T047 after US4.

### Within Each Story

- A course part's task finishes with the wording report and `python -m unittest` passing before the next part starts.
- README tasks tick `FD/readme-facts.md` as they move text, so nothing is lost on the way.
- T005 (failing test) comes before T006 (implementation). T007 must show no difference before any page is reworded.

### Parallel Opportunities

- T002 alongside T001.
- T005 (`tests/test_glossary.py`) alongside T003 (`FD/tools/wording_report.py`).
- T009 and T010 alongside each other and alongside Phase 2.
- All of US1 (`README.md`) alongside Phase 2 and US2 (`nn_tutor.py`, `tutorkit.py`).
- US2 (`nn_tutor.py`) alongside US4 (`backprop_tutor.py`) once T008 is done.
- T025 and T039 (exports of different courses) alongside each other.
- T044 alongside T043.

---

## Parallel Example: after Phase 1

```text
Person or agent A: T003 → T004 → T005/T006 → T007 → T008   (foundational, then US2: T016 …)
Person or agent B: T009 + T010 → T011 → T012 → T013 → T014 → T015   (US1, README only)
```

## Parallel Example: after T008

```text
A: US2, course 1 parts in order: T016 → T017 → T018 … T025   (nn_tutor.py)
B: US4, course 2 parts in order: T029 → T030 … T039          (backprop_tutor.py)
```

---

## Implementation Strategy

### MVP First (User Story 1 only)

1. Phase 1 (T001–T002).
2. Phase 3 (T009–T015): the README gets a beginner to course 1 and back.
3. **Stop and validate** with quickstart.md §6. This alone removes the first hurdle the user pointed at, and can be
   committed and shared.

### Incremental Delivery

1. Setup → US1 (README getting started). Commit. This is the MVP.
2. Foundational → US2 (course 1). Commit per part, then with the previews.
3. US3 (Troubleshooting). Commit.
4. US4 (course 2). Commit per part, then with the previews.
5. US5 (README structure). Commit.
6. Polish: walkthroughs and the untested systems as people and machines become available.

Each step leaves `python -m unittest` passing and the README truthful about what was tested.

---

## Notes

- `FD/` = `specs/002-easier-for-beginners/`.
- [P] tasks touch different files and depend on nothing incomplete.
- Words only on course pages (contracts/page-style.md rule 9). If rewording seems to need a new page or a changed
  plot, put it in "For a later feature" in `FD/terms.md` instead.
- T045–T048 need people or machines that an agent does not have. An agent stops there and reports what is open.
