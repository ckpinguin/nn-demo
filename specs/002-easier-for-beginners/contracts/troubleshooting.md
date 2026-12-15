# Contract: Troubleshooting entries

The README's Troubleshooting section holds these entries, in this order (FR-007, FR-008). The ids are for this plan
only and do not appear in the README. Each entry in the README has:

- a heading that names the symptom;
- the exact message, quoted, if there is one;
- the cause in at most two plain sentences;
- the fix as numbered steps, with commands per system where they differ;
- "See also" links where another entry shows the same symptom.

**Verified** says where the message and the fix were reproduced. "Here" means this Linux machine (Ubuntu 26.04.1,
Python 3.14.4, bash 5.3) on 2026-12-15, in a fresh clone with the network unavailable (T027). "Container" means the
fresh Ubuntu container from [quickstart.md](../quickstart.md), not run yet (T028: no `ubuntu:26.04` image and no
network here). Entries or commands that nobody has reproduced are marked "not yet tested" in the README (FR-011).

Not run here, so not verified by anyone yet: every `sudo apt`, `dnf` and `brew` command; setup step 4 inside a fix
(needs the network); `rm -rf .venv` (the session was not allowed to run it; the command is carried over unchanged from
the old README).

| Id | FR-008 | Heading (the symptom) | Systems | Verified |
| --- | --- | --- | --- | --- |
| T1 | 1 | Python is not found | all | Linux message here (`PATH` without Python). Install commands: not yet. macOS, Windows: not yet |
| T2 | 2 | Creating the environment fails | Linux | message read from Python 3.14's Debian venv module here; not reproduced (python3-venv is installed). Fix: not yet |
| T3 | 3 | "No module named …" when starting a course | all | here: cause 1 and its fix; cause 2's message (its fix needs the network) |
| T4 | 4 | Everything worked before, now nothing starts (after a Python upgrade) | all | here, simulated: both messages, `deactivate`, setup steps 2 and 3. Not run: `rm -rf .venv`, step 4 |
| T5 | 5 | The course ends at once and no window opens | all | here: both symptoms and the `--save` fix. Tk install commands: not yet |
| T6 | 6 | Windows: "running scripts is disabled on this system" | Windows | not yet |
| T7 | — | Installing fails: "No matching distribution found" | all | message here (`pip install --no-index`). The cause needs a Python older than 3.12 and the network: not yet |
| T8 | — | Installing fails: "externally-managed-environment", or `pip` is not found | Linux, macOS with Homebrew | here: the message, for `pip` and `python3 -m pip`. `pip: command not found` not reproducible (pip is installed) |
| T9 | — | "No such file or directory" for `requirements.txt` or a course file | all | here: both messages and the fix |

## T1. Python is not found

- **Messages**:
  - Linux: `Command 'python3' not found` or `python3: command not found`.
  - macOS: `zsh: command not found: python3`, or a window offering to install the "command line developer tools".
  - Windows: `The term 'py' is not recognized as the name of a cmdlet, function, script file, or operable program`,
    or "Python was not found; run without arguments to install from the Microsoft Store …".
- **Cause**: Python is not installed, or the terminal was opened before installing it.
- **Fix**:
  1. Install Python 3.14 or newer: from python.org on macOS and Windows; on Linux with the system's package
     manager (Debian/Ubuntu `sudo apt install python3`, Fedora `sudo dnf install python3`).
  2. Close the terminal and open a new one in the project folder.
  3. Repeat setup step 1.
- **Also say**: on macOS, don't install the command line developer tools just for this. The Python they bring may be
  too old (T7).
- **Special case**: `Command 'python' not found` before activation on Linux. Before activation the name is
  `python3`; see the rule after setup step 2.

## T2. Creating the environment fails

- **Message** (Debian/Ubuntu): `The virtual environment was not created successfully because ensurepip is not
  available.  On Debian/Ubuntu systems, you need to install the python3-venv package …`, followed by the command
  `apt install python3.14-venv` with the Python version in it. (Corrected in T027 from the text in
  `/usr/lib/python3.14/venv/__init__.py`: "not created successfully", not "not successfully created".)
- **Cause**: Some Linux systems ship Python without the part that creates environments.
- **Fix**:
  1. Run the install command the message shows, for example `sudo apt install python3-venv`.
  2. Delete the half-made `.venv` folder: `rm -rf .venv`.
  3. Repeat setup step 2.

## T3. "No module named …" when starting a course

- **Message**: `ModuleNotFoundError: No module named 'numpy'`. The name can also be `matplotlib` or `sklearn`.
  (Seen in T027: without activation this machine says `sklearn`, because its system Python has numpy and matplotlib.
  With an empty environment active it says `numpy`.)
- **Causes**, the most likely first (FR-007):
  1. The environment is not active in this terminal. Tell-tale: the line does not start with `(.venv)`. This happens
     in every new terminal window. Fix: activate (setup step 3), then start the course again.
  2. The line starts with `(.venv)`, but setup step 4 was never finished. Fix: run setup step 4.
  3. The line starts with `(.venv)` and step 4 was done before: see T4.

## T4. Everything worked before, now nothing starts

- **Messages**: `bad interpreter: No such file or directory`, `no such file or directory`, `command not found:
  python`, or T3's message although the packages were installed (today's README, kept). Seen in T027 with bash 5.3:
  `pip` says `…/.venv/bin/python3: bad interpreter: No such file or directory`. `python` skips the broken link and
  runs the system's Python, which then says `No module named 'sklearn'`.
- **Cause**: Python itself was upgraded, for example by a system update. The environment still points to the old
  Python, which is gone.
- **Fix**: rebuild the environment.
  1. If the line starts with `(.venv)`, type `deactivate` first. It switches the environment off, so its folder can
     be deleted.
  2. Delete the folder: macOS and Linux `rm -rf .venv`. Windows: `Remove-Item -Recurse -Force .venv`, or delete
     `.venv` in File Explorer.
  3. Repeat setup steps 2 to 4.
- **See also**: T3.

## T5. The course ends at once and no window opens

- **Message**: often none. Sometimes `UserWarning: FigureCanvasAgg is non-interactive, and thus cannot be shown`.
- **Cause**: This Python cannot open windows. The part it needs, called Tk, is missing. Or the computer has no screen,
  for example a remote server.
- **Fix**:
  - Debian/Ubuntu: `sudo apt install python3-tk`. Fedora: `sudo dnf install python3-tkinter`.
  - macOS with Python from Homebrew: `brew install python-tk@3.14`, with your Python version in the name.
  - macOS and Windows with Python from python.org: Tk is included. Run the installer again and make sure "tcl/tk" is
    selected.
  - No screen: use `--save` to get every page as an image instead (see "For people who change the courses").
  - Then start the course again. The environment does not need rebuilding.

## T6. Windows: "running scripts is disabled on this system"

- **Message**: `…\.venv\Scripts\Activate.ps1 cannot be loaded because running scripts is disabled on this system.`
- **Cause**: By default, Windows does not let PowerShell run scripts, and activation is a script.
- **Fix**:
  1. Run `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`, as the Python documentation
     recommends. It lets your own user account run scripts made on this computer.
  2. Activate again.
- **Without changing the setting**: open Command Prompt instead of PowerShell and activate with
  `.venv\Scripts\activate.bat`.

## T7. Installing fails: "No matching distribution found"

- **Message**: `ERROR: No matching distribution found for numpy==2.5.3`. It usually comes after a line starting
  with `ERROR: Could not find a version that satisfies the requirement`.
- **Cause**: The Python version is too old for the packages this project uses.
- **Fix**:
  1. Install a supported Python (T1, step 1).
  2. Delete `.venv` (T4, steps 1 and 2).
  3. Repeat setup steps 1 to 4. Step 1 must now show the new version.

## T8. Installing fails: "externally-managed-environment", or `pip` is not found

- **Messages**: `error: externally-managed-environment`, or `Command 'pip' not found` (`pip: command not found`).
- **Cause**: The environment is not active, so the install went to the system's own Python, which refuses it or has
  no `pip`.
- **Fix**: activate (setup step 3), check that the line starts with `(.venv)`, then repeat setup step 4.
- **Also say**: don't use the `--break-system-packages` option some web pages suggest. It can damage programs your
  system needs.

## T9. "No such file or directory" for requirements.txt or a course file

- **Messages**: `ERROR: Could not open requirements file: [Errno 2] No such file or directory: 'requirements.txt'`,
  or `can't open file '…/nn_tutor.py': [Errno 2] No such file or directory`.
- **Cause**: The terminal is not in the project folder. After downloading a ZIP, the project is often one folder
  deeper than expected, for example `nn-demo-main/nn-demo-main`.
- **Fix**: open the terminal in the project folder again (section "Open a terminal in the project folder"), and check
  that listing the folder shows `README.md`.

## Not covered

Problems with a company network, a proxy or antivirus software blocking downloads. The README says to ask whoever looks
after the computer.
