# Feature Specification: Easier for Beginners

**Feature Branch**: `main` (no feature branch created; spec directory `specs/002-easier-for-beginners`)

**Created**: 2026-12-15

**Status**: Implemented (2026-12-15); still open, tasks.md: the walkthroughs with readers (T045–T047), the Mac
and Windows runs (T048), Python 3.12 and 3.13 (T010), the fresh `ubuntu:26.04` run (T028) and part of the
troubleshooting checks (T027). T024 and T038 read the pages as rendered pictures, not yet in a live window.

**Input**: User description: "Make this easier to understand for beginners, it is a bit hard." (given while the
README's Setup and Troubleshooting part was selected)

## Clarifications

### Session 2026-12-15

- Q: How far does "easier for beginners" go: the README only, or also the course pages? → A: The README plus a
  plain-language pass over both courses, all 69 pages.
- Q: Which operating systems do the setup instructions cover? → A: macOS, Linux and Windows. The Windows
  instructions are marked as not yet verified until someone runs them on Windows.

## User Scenarios & Testing *(mandatory)*

A beginner meets the project in two places: first the README, then the two courses.

**The README** explains the setup for someone who already knows the terminal. Before the first course window opens,
a beginner has to:

- know what a terminal is, open one, and move it to the project folder. The README says none of this.
- type three commands with no word on what each does or what should appear when it worked.
- work out that one of them, the activation command, must be repeated in every new terminal window. The README never
  says so, and forgetting it is the usual cause of "No module named 'numpy'" the next day.
- follow commands written only for macOS and Linux.
- read a Troubleshooting note that starts from the cause ("the environment in `.venv` can point to a Python that no
  longer exists") instead of from what the beginner sees. It uses words like "environment", "interpreter",
  "Homebrew" and "deactivate" without explaining them, and covers one problem out of several common ones.
- pick their way past material meant for people who change the code: export details, the automated check and the
  file table sit between the learner instructions.

The setup itself works: it was verified on Python 3.14 and 3.15.2 in feature 001. The problem is the explanation.

**The courses** are already written in short sentences. Course 1 has 38 pages and about 4,150 words, course 2 has 31
pages and about 3,100 words, and a sentence averages about 10 words in both. Measured on 2026-12-15, counting a piece
of maths notation as one word, 18 sentences in course 1 and 15 in course 2 are longer than 20 words. The longest has
34 words in course 1 and 38 in course 2. The difficulty lies elsewhere:

- Some pages are dense with symbols and formulas. Course 1, step 13 ("A third neuron combines the answers") has 21
  pieces of maths notation in 94 words. Course 2, steps 2 to 4 and 17 have 10 to 14 each.
- Course 2 uses notation beyond +, −, × and ÷: ∂, δ, σ, ln, e to the power, Σ and tables of numbers (matrices).
- Course 2, part 4 shows real program code and explains it with programming terms (numpy, `@`, `.T`, `np.outer`).
  The README promises "no maths beyond +, −, × and ÷" and says nothing about programming.

### User Story 1 - From nothing to course 1, following only the README (Priority: P1)

A beginner who has Python installed but has never used a terminal opens the README on the repository page. They learn
what they need before starting, then follow numbered steps written for their operating system. Each step says what to
do, what it is for in one plain sentence, and what they should see when it worked. The last step opens course 1. The
README also tells them the short routine for coming back on another day.

**Why this priority**: The courses only help a beginner once course 1 opens. Today the first hurdle is the README, not
the neural network, and someone who fails at setup never reaches the part written for them.

**Independent Test**: Give the README to someone who has not used a terminal before, on a computer with a supported
Python version installed. Watch them follow it, without help, until course 1 is open. Then have them close everything
and open course 1 again from a new terminal.

**Acceptance Scenarios**:

1. **Given** a computer with a supported Python version and the project folder, **When** a beginner follows the
   README from the top, **Then** they reach an open course 1 window without needing any other source.
2. **Given** any setup step, **When** the beginner has done it, **Then** the README tells them what they should see
   if it worked, so they notice a failure at the step where it happens.
3. **Given** the beginner set everything up yesterday and opens a new terminal today, **When** they follow the
   README's "coming back later" routine, **Then** course 1 opens without repeating the installation.
4. **Given** a beginner who does not know whether Python is installed, or which version they have, **When** they
   read what they need before starting, **Then** they can check it and learn where to get a supported version.
5. **Given** a beginner on Windows, **When** they follow the README, **Then** every step where Windows differs shows
   the Windows version, and the README tells them it has not been verified on Windows yet.

---

### User Story 2 - Course 1 in plain language (Priority: P2)

A beginner who has never met a neural network takes course 1 from the first page to the summary. Every symbol and
special word is explained in plain words where it first appears. Every formula comes with a sentence that says what
it computes. No page asks them to understand two new things in one sentence. At the end they can explain the summary
page in their own words.

**Why this priority**: Every learner takes course 1, and course 2 builds on its words and ideas. Making course 1 easier
helps every reader, and it fixes the words course 2 will use.

**Independent Test**: A reader new to neural networks takes course 1 and marks every sentence they cannot follow after
reading it twice. Afterwards they explain each point of the summary page in their own words.

**Acceptance Scenarios**:

1. **Given** any page of course 1, **When** a symbol or special word appears for the first time in the course,
   **Then** the page explains it in plain words, and hovering over it shows the explanation again.
2. **Given** any formula in course 1, **When** the reader looks at it, **Then** a sentence on the same page says in
   words what it computes.
3. **Given** a page that today shows many pieces of maths notation at once, such as step 13, **When** the reader goes
   through it, **Then** the text leads them through the notation one piece at a time.
4. **Given** the reworded course, **When** the reader uses the sliders and buttons, **Then** every page behaves as
   before and shows the same numbers and plots.

---

### User Story 3 - Something went wrong: find the symptom, follow the fix (Priority: P3)

A beginner sees an error message, or nothing happens. They look in the Troubleshooting part, find the entry that
starts with what they see, read the cause in one or two plain sentences, and follow numbered steps to fix it.

**Why this priority**: Most beginners who get stuck do so at setup. Today's Troubleshooting covers one cause and
explains it in terms the beginner has not learned. A symptom-first list turns a dead end into a two-minute fix. It is
P3 because a beginner whose setup works never needs it.

**Independent Test**: Reproduce each problem from FR-008 on a test computer. For each one, start from the symptom
alone, use only the README, and check that it leads to a working course 1.

**Acceptance Scenarios**:

1. **Given** an error message on screen, **When** the beginner searches the README for its words, **Then** they find
   an entry headed by that message, quoted as it appears.
2. **Given** a symptom without a message, such as a course command that returns without opening a window, **When**
   the beginner scans the Troubleshooting headings, **Then** one of them describes what they see in plain words.
3. **Given** any Troubleshooting entry, **When** the beginner follows its fix, **Then** they end with a working
   course 1, or with a clear next step if the fix depends on their computer.

---

### User Story 4 - Course 2 in plain language, code pages included (Priority: P4)

A beginner who finished course 1 takes course 2. The new notation (∂, δ, Σ and tables of numbers) is introduced one
piece at a time, in words first. On the code pages they follow every line, even if they have never written a
program, because every line and every piece of programming notation is explained in plain words.

**Why this priority**: Course 2 is the harder course, and its code pages assume programming knowledge the README does
not mention. It comes after course 1 because only readers who finished course 1 reach it, and it should use the words
course 1 settles on.

**Independent Test**: A reader who has finished course 1 and has never programmed takes course 2, marks every
sentence they cannot follow after reading it twice, and afterwards explains the five rules on the summary page in
their own words.

**Acceptance Scenarios**:

1. **Given** any page of course 2, **When** a symbol or special word appears for the first time, **Then** the page
   explains it in plain words, and hovering over it shows the explanation again.
2. **Given** a code page, **When** a reader who has never programmed reads it, **Then** every line shown is explained
   in words, and so is every piece of programming notation, such as `@` or `.T`.
3. **Given** the code pages, **When** they are compared with the code the courses run, **Then** the listings still show
   that code, unchanged apart from reworded comments, and every label still sits beside the line it describes.
4. **Given** a word that course 1 uses for an idea, **When** course 2 talks about the same idea, **Then** it uses the
   same word.

---

### User Story 5 - Learner material first, maintainer material clearly separate (Priority: P5)

A beginner reads the README top to bottom. Everything up to the end of "how to use the courses" is for them, written
in the same plain style as the courses. Material for people who change the courses comes after it, under a heading
that says who it is for, and the beginner knows they can stop reading there.

**Why this priority**: Mixing the two makes the README look harder than it is. A beginner meets "export", "PNG",
"unittest" and a table of source files before they have seen a single page. This is P5 because it changes order and
labels, not what a beginner can do.

**Independent Test**: Read the README top to bottom and mark where the learner material ends. Check that every
section after that mark is for maintainers, every section before it is for learners, and a heading says so.

**Acceptance Scenarios**:

1. **Given** the README, **When** a beginner reads it from the top, **Then** they meet what the project is, what they
   need, setup, how to start and use the courses, and troubleshooting before any maintainer material.
2. **Given** the maintainer material (export, automated check, file list), **When** a reader reaches it, **Then** a
   heading tells them it is for people who change the courses.
3. **Given** today's README, **When** the new README is compared with it, **Then** every instruction and fact in the
   old one is still present, possibly reworded or moved.

---

### Edge Cases

- The installed Python is older than the verified versions. The README says which versions were verified and what
  to do if the installed one is older.
- The beginner downloaded the project as a ZIP file instead of copying it with version control. Both ways of getting
  the project folder lead to the same first step.
- The beginner closes the terminal and comes back later. Starting a course then fails until the activation step is
  repeated (User Story 1, scenario 3).
- `python` is not found but `python3` is, or the other way round, depending on the operating system and on whether
  the environment is active. On Windows a third name, `py`, may be the one that works. The README must not leave the
  beginner guessing which name to type at each step.
- On Windows, the activation command can be refused because the computer does not allow running scripts. This is a
  common first-time Windows problem and needs a Troubleshooting entry.
- A beginner pastes a whole command block at once, comments included. Every block still works when pasted this way.
- No window appears because the computer's Python cannot open windows. The course command then ends without a clear
  error. This needs a Troubleshooting entry, because the beginner sees nothing to search for.
- A beginner who already knows Python skims the README. The numbered steps and the commands stand out, so they do not
  have to read the explanations.
- A clearer explanation is longer and no longer fits the page's text panel. The extra detail then moves to the hover
  explanation, or other text on the page gets shorter. Text is never made smaller to fit.
- A course page is reworded but still too hard. Splitting it into two pages is out of scope (see Assumptions). The
  page goes on a list of pages for a later feature, with what makes it hard.
- A standard term such as "gradient descent" sounds harder than an everyday word. It stays, explained, because
  learners meet it in every other text on neural networks.

## Requirements *(mandatory)*

### Functional Requirements

#### Getting started (User Story 1)

- **FR-001**: Before the first command, the README MUST list what the reader needs: a supported Python version, a
  terminal, and the project folder. It MUST say how to check the installed Python version, where to get a supported
  one, and how to get the project folder, both by download and by copying it with version control.
- **FR-002**: The README MUST tell the reader how to open a terminal in the project folder, or how to move an open
  terminal there, on every operating system it covers.
- **FR-003**: Setup MUST be a numbered list of steps. Each step MUST give one action, say in one plain sentence what
  it is for, and describe what the reader sees when it worked.
- **FR-004**: The README MUST say that the activation step has to be repeated in every new terminal window, and MUST
  give a short "coming back later" routine: go to the project folder, activate, start a course.
- **FR-005**: The last setup step MUST start course 1 and say what appears: a window showing the first page, "The
  question".
- **FR-006**: Every technical word a reader meets before course 1 opens MUST either be avoided or be explained in a
  few plain words where it first appears. This covers at least: terminal, command, project folder, environment,
  activate, install, package and requirements file.

#### Troubleshooting (User Story 3)

- **FR-007**: Each Troubleshooting entry MUST start with the symptom: the exact message where there is one, otherwise
  what the reader sees. It MUST then give the cause in at most two plain sentences, then the fix as numbered steps.
  Where one symptom has several causes, the entry MUST list the most likely cause first and say how to tell the
  causes apart.
- **FR-008**: Troubleshooting MUST cover at least these problems:
  1. the Python command is not found;
  2. creating the environment fails;
  3. "No module named …" when starting a program, because the environment is not active in this terminal;
  4. the environment stopped working after Python itself was upgraded (today's entry, rewritten). This can also
     show as "No module named …", so entries 3 and 4 MUST point to each other;
  5. a course command ends without opening a window;
  6. on Windows, the activation command is refused because running scripts is not allowed.
- **FR-009**: Commands that only clean up, such as leaving an active environment before deleting it, MUST say in
  plain words when they are needed instead of relying on a code comment.

#### Operating systems (User Stories 1 and 3)

- **FR-010**: The setup steps, the "coming back later" routine and the Troubleshooting entries MUST cover macOS, Linux
  and Windows. Where the commands differ, the README MUST show each system's version and make clear which is which.
- **FR-011**: Every command in the README MUST have been run as written on at least one operating system before the
  change is complete. The README MUST say on which operating systems its commands were run, and MUST mark the
  instructions for any other operating system, Windows included, as not yet verified.

#### Both courses (User Stories 2 and 4)

- **FR-012**: Every page of both courses MUST get a plain-language pass. It covers the text panel, the page title,
  the titles, labels and notes in the plots, the slider labels and the hover explanations.
- **FR-013**: Every symbol and special word MUST be explained in plain words on the page where it first appears in
  its course. Wherever it appears in that course, hovering over it MUST show its explanation.
- **FR-014**: Every formula MUST come with a sentence on the same page that says in words what it computes.
- **FR-015**: Every sentence and every bullet item in the text panels MUST be at most 20 words long, counting a piece
  of maths notation as one word.
- **FR-016**: Each idea MUST have one word, used for it everywhere in both courses and the README. Standard terms that
  learners meet in other texts on neural networks (neuron, weight, bias, sigmoid, loss, gradient descent, learning
  rate, overfitting, backpropagation, chain rule, ReLU) MUST be kept and explained, not replaced. The courses'
  everyday words (knob, switch, penalty, blame) stay as well.
- **FR-017**: After the pass, both courses MUST assume no maths beyond +, −, × and ÷ and no programming knowledge,
  and the README MUST say so. Any other operation, such as ln or e to the power, MUST be shown as a curve, a table or
  a worked number, so the reader never has to compute it by hand.
- **FR-018**: Course 2's code listings MUST keep showing the code the courses run. The code itself MUST NOT change;
  only its comments may be reworded. Every line shown MUST be explained in plain words, and every piece of
  programming notation on those pages MUST be explained for a reader who has never programmed.
- **FR-019**: Every number, formula and claim on a page MUST stay correct. Rewording MUST NOT change what a page
  teaches.
- **FR-020**: Only words change. The number, order and topics of the pages, the numbers and plots they show, and the
  sliders and buttons and what they do MUST stay as they are.
- **FR-021**: Every page MUST still open without an error, and its text MUST still fit its panel. The existing
  automated check covers both.
- **FR-022**: The preview images of all 69 pages MUST be made again after the pass, so that they show the new wording.

#### README structure (User Story 5)

- **FR-023**: Material for people who change the courses (export options and file naming, the automated check, the
  file list) MUST come after all learner material, under a heading that names its audience.
- **FR-024**: Every instruction and fact in today's README MUST still be present in the new one, reworded or moved
  if needed. This includes the verified versions, course order, navigation, the `--step` and `--save` options, export
  naming, the automated check and the preview images. The only exception is the "no maths" statement, which FR-017
  updates.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: In a walkthrough, at least one reader who has not used a terminal before opens course 1 within 15
  minutes, using only the README, without help. Time to download Python and the project does not count.
- **SC-002**: The same reader, in a new terminal on another occasion, opens course 1 again within 1 minute using the
  "coming back later" routine.
- **SC-003**: Each problem from FR-008 is reproduced on a test computer. On the operating systems marked as verified,
  following the README alone solves it: the reader finds the entry by its symptom and ends with a working course 1.
- **SC-004**: A read-through finds 0 unexplained technical words between the top of the README and the step that
  opens course 1.
- **SC-005**: 100% of setup steps state what the reader sees when the step worked.
- **SC-006**: In a walkthrough of each course, a reader new to its topic marks at most 1 sentence per part that they
  cannot follow after reading it twice. Course 1 has 6 parts and course 2 has 5.
- **SC-007**: After each course, the walkthrough reader explains every point of its summary page in their own words.
- **SC-008**: 0 sentences in either course are longer than 20 words, counting maths notation as one word. Today 18 in
  course 1 and 15 in course 2 are longer, and the longest have 34 and 38 words.
- **SC-009**: A page-by-page review finds that 100% of symbols and special words are explained where they first
  appear, and 100% of formulas have a sentence in words.
- **SC-010**: The automated check passes for all 69 pages after the pass. No page has been added or removed, and the
  slope checks and code-label checks still pass.
- **SC-011**: 100% of the instructions and facts in today's README are present in the new one, checked item by item.
- **SC-012**: A reader can say where the learner material ends and the maintainer material starts, from the headings
  alone.

## Assumptions

- "This" first meant the README's Setup and Troubleshooting part, which the user had selected. The whole README and
  both courses are in scope (Clarifications).
- The beginner is new to neural networks and may be new to the terminal, to Python and to programming. They can
  install an application and use a web browser.
- Installing Python itself is not explained step by step. The README links to the official download page and names
  the supported versions. A full installation guide for each operating system is out of scope.
- The README stays the single entry point and stays readable on the repository page without running anything.
- The README and the courses stay in English.
- The setup itself (the commands, the pinned versions, the environment folder) does not change. Only how it is
  explained changes.
- The walkthroughs and the verification run on Linux, the maintainer's system. macOS and Windows instructions are
  marked as not yet verified unless someone runs them there (FR-011).
- The course pass changes words only. Adding, removing, splitting or reordering pages, and changing plots or
  controls, are out of scope. A page that stays too hard after rewording goes on a list for a later feature.
- One walkthrough reader per course and one for the README are enough. The same person may do all three, as long as
  they start as a beginner in each.
- The shared network code that course 2 shows does not change (FR-018). Rewording its comments changes the listings
  too, so the code-label check must still pass afterwards.
- The automated check from feature 001 does not cover the README or the wording. This feature adds no new automated
  check: the wording criteria are checked by review and walkthrough.
- The verified versions stay as today (Python 3.14 and 3.15.2), unless the walkthrough is done on another version,
  in which case that version is added.
