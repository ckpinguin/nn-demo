# README carry-over: Easier for Beginners

Every fact and instruction in the README as it was before this feature (commit 8f67d48), and the section of the new
README that holds it (FR-024, SC-011). See data-model.md, README section. Section numbers are those of
contracts/readme-outline.md.

| # | Fact | Today's section | New section | Done |
| --- | --- | --- | --- | --- |
| 1 | Two interactive step-by-step courses for beginners: how a neural network works and how it learns | intro | 1 | ✓ |
| 2 | Plus a short scikit-learn script (`nn.py`) | intro | 1, 7 | ✓ |
| 3 | The example: office staff vote at 3 pm whether temperature and humidity feel comfortable | intro | 1 | ✓ |
| 4 | Setup commands: `python3 -m venv .venv`, `source .venv/bin/activate`, `pip install -r requirements.txt` | Setup | 4 | ✓ |
| 5 | Verified with Python 3.14 and 3.15.2 and the versions pinned in `requirements.txt` | Setup | 2 | ✓ |
| 6 | After an upgrade of Python itself (for example with Homebrew), `.venv` can point to a Python that no longer exists | Troubleshooting | 8 (T4) | ✓ |
| 7 | Symptoms: "bad interpreter", "no such file or directory", "command not found: python", or `No module named 'matplotlib'` (or `'numpy'`) although installed | Troubleshooting | 8 (T4, T3) | ✓ |
| 8 | Fix: `deactivate` (only if the environment is active), `rm -rf .venv`, repeat the setup commands | Troubleshooting | 8 (T4) | ✓ |
| 9 | `python nn.py`: the whole thing in about 100 lines with scikit-learn, prints results and shows a map | Run | 7 | ✓ |
| 10 | `python nn_tutor.py`: course 1, neural networks, step by step, 38 steps | Run | 4 (step 5), 7 | ✓ |
| 11 | `python backprop_tutor.py`: course 2, backpropagation, step by step, 31 steps | Run | 7 | ✓ |
| 12 | Take the courses in this order | Run | 7 | ✓ |
| 13 | Back / Next buttons or the arrow keys; play with the sliders and buttons | Run | 5 | ✓ |
| 14 | Hover over symbols in the text for an explanation | Run | 5 | ✓ |
| 15 | `--step 20` opens a course at step 20 | Run | 7 | ✓ |
| 16 | `--save pages` exports every step as a PNG into the folder `pages` | Run | 9 | ✓ |
| 17 | Export file names carry the course name (`nn_tutor_step_01.png`, `backprop_tutor_step_01.png`), so both courses can share one folder | Run | 9 | ✓ |
| 18 | Leftover pages of the same course with higher step numbers are removed; other files stay | Run | 9 | ✓ |
| 19 | What course 1 covers: one neuron (weight, bias, sigmoid), hidden neurons working together, loss, slopes and gradient descent, learning rate and random starts, two inputs, overfitting, the test on unseen data, ReLU and deeper networks | What the courses cover | 7 | ✓ |
| 20 | Preview image: course 1, step 29, the output neuron combines four hidden neurons | What the courses cover | 1 | ✓ |
| 21 | What course 2 covers: slopes and the chain rule, one neuron backwards, a small network backwards with real numbers, all examples at once with matrices and the actual numpy code, gradient checks, vanishing slopes in deep networks | What the courses cover | 7 | ✓ |
| 22 | Preview image: course 2, step 25, the backward pass in code | What the courses cover | 7 | ✓ |
| 23 | Every step of both courses is in the folder `pages` | What the courses cover | 7 | ✓ |
| 24 | No maths beyond +, −, × and ÷ is assumed | What the courses cover | 1 (extended with "and no programming", FR-017) | ✓ |
| 25 | After changing a course, the shared code or `nn.py`, run `python -m unittest` from the project folder; `-v` shows every test | Check | 9 | ✓ |
| 26 | The check opens no window and takes about half a minute | Check | 9 (now "about a minute": 51 s to 88 s measured on 2026-12-15) | ✓ |
| 27 | It opens every page of both courses and fails if a page raises an error or its text does not fit | Check | 9 | ✓ |
| 28 | It checks that `nn.py` and the courses use the same afternoons, that backpropagation gives the same slopes as nudging every knob, and that the notes beside course 2's code listings still find their lines | Check | 9 | ✓ |
| 29 | A failing page is named by course, step number and title | Check | 9 | ✓ |
| 30 | Files: `nn.py`, standalone demo with scikit-learn's `MLPClassifier` | Files | 9 | ✓ |
| 31 | Files: `nn_tutor.py`, course 1; `backprop_tutor.py`, course 2 | Files | 9 | ✓ |
| 32 | Files: `tinynet.py`, the data and a tiny neural network in plain numpy, used by both courses | Files | 9 | ✓ |
| 33 | Files: `office.py`, data as the courses show it, colours and plot helpers | Files | 9 | ✓ |
| 34 | Files: `tutorkit.py`, the course window: pages, text panel, sliders, buttons, glossary popups | Files | 9 | ✓ |
| 35 | Files: `tests/`, the automated check; `pages/`, every step of both courses as a PNG, made with `--save pages` | Files | 9 | ✓ |
