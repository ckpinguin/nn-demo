# Neural Network Demo

Two step-by-step courses that show how a neural network works and how it learns. You move sliders, click buttons
and watch it happen.

The example throughout: an office where the staff vote at 3 pm whether the temperature and humidity feel
comfortable. A small network learns to predict their vote.

The courses are for beginners. No maths beyond +, −, × and ÷ and no programming knowledge are needed.

![Step 29 of course 1: the output neuron combines four hidden neurons](pages/nn_tutor_step_29.png)

There is also `nn.py`, a short program that does the same with ready-made code. See
[The courses](#the-courses).

## What you need

- **Python 3.14 or newer.** Python is the programming language the courses are written in. You don't need to know
  it. Setup step 1 below shows which version you have. Get Python from <https://www.python.org/downloads/>. On Linux,
  install it with your system's software manager instead.
- **A terminal.** A terminal is a window where you type commands, and the computer answers in text. A command is one
  line you type and then send with the Return key (Enter on Windows). On macOS and Linux the program is called
  Terminal, on Windows PowerShell.
- **The project folder.** That is the folder with this README and the courses in it. Download it as a ZIP file from
  the project's web page and unpack it. If you use git, you can copy it with `git clone` instead.

Verified with Python 3.14 and 3.15.2, together with the package versions in `requirements.txt`. Setup step 4 explains
what packages are.

**Tested on Linux.** The macOS and Windows commands below have not been tested yet. If one of them does not work, see
[Troubleshooting](#troubleshooting).

## Open a terminal in the project folder

Every command below must run inside the project folder. Open the terminal like this:

- **macOS:** open Terminal (press Cmd+Space, type `Terminal`, press Return). Type `cd` and a space. The command `cd`
  means "change to this folder". Drag the project folder from the Finder into the window, then press Return.
- **Linux:** in the file manager, open the project folder. Right-click an empty spot and choose "Open in Terminal". If
  there is no such entry, open a terminal and type `cd` and a space. Drag the folder into it, then press Return.
- **Windows:** in File Explorer, open the project folder. Click the address bar at the top, type `powershell` and
  press Enter.

Check that you are in the right place. This command lists what is in the folder:

**macOS and Linux:**

```sh
ls
```

**Windows (not yet tested):**

```powershell
dir
```

You should see `README.md` and `nn_tutor.py` in the list. If not, see
["No such file or directory"](#no-such-file-or-directory-for-requirementstxt-or-a-course-file) in Troubleshooting.

## Set up (once)

Type each command, press Return (Enter on Windows), and compare with "You should see".

### 1. Check Python

This shows which version of Python you have.

**macOS and Linux:**

```sh
python3 --version
```

**Windows (not yet tested):**

```powershell
py --version
```

You should see: `Python 3.14.4`, or another version that is 3.14 or newer. If you see an error instead, see
[Python is not found](#python-is-not-found). If the version is older, install a newer one as described there.

### 2. Create the environment

An environment is a private folder, `.venv`, for the extra code this project needs. That code then can't mix with
anything else on your computer.

**macOS and Linux:**

```sh
python3 -m venv .venv
```

**Windows (not yet tested):**

```powershell
py -m venv .venv
```

You should see: no message. After a few seconds you can type the next command. If you see an error, see
[Creating the environment fails](#creating-the-environment-fails).

Up to here, Python is called `python3` (Windows: `py`). From the next step on, it is `python` on every system.

### 3. Activate the environment

Activating means: from now on, this terminal uses the environment.

**macOS and Linux:**

```sh
source .venv/bin/activate
```

**Windows (not yet tested):**

```powershell
.venv\Scripts\Activate.ps1
```

You should see: `(.venv)` at the start of the line. If Windows refuses, see
[Windows: "running scripts is disabled on this system"](#windows-running-scripts-is-disabled-on-this-system).

Activation lasts only as long as this terminal window. In every new terminal window, activate again, as
[Coming back later](#coming-back-later) shows.

### 4. Install the packages

Packages are code that other people wrote and the courses use. There are three: numpy for numbers, matplotlib for the
window and the plots, and scikit-learn for a comparison. The requirements file, `requirements.txt`, lists them with
their exact versions. `pip` is Python's installer, and `-r` tells it to read that file. This step needs the internet.

**All systems:**

```sh
pip install -r requirements.txt
```

You should see: many lines, and after a minute or two a last line that starts with `Successfully installed`. If it
ends with an error instead, look for the error's words under [Troubleshooting](#troubleshooting).

### 5. Start course 1

**All systems:**

```sh
python nn_tutor.py
```

You should see: a window with the first page, "1. The question". The very first start can take half a minute and
print "Matplotlib is building the font cache". That is normal. If you see `No module named` instead, see
["No module named" when starting a course](#no-module-named-when-starting-a-course). If no window opens, see
[The course ends at once and no window opens](#the-course-ends-at-once-and-no-window-opens).

## Using a course

- Click **Next →** and **← Back**, or press the → and ← keys.
- The bar between the two buttons shows the parts of the course. Click it to jump.
- Play with the sliders and buttons on the pages: nothing can break.
- Hover over a symbol with the mouse to see what it means.
- Close the window to stop. The terminal is then ready for the next command.

## Coming back later

You don't need to install anything again. In a new terminal:

1. Open the terminal in the project folder, as [above](#open-a-terminal-in-the-project-folder).
2. Activate the environment. You should see `(.venv)` at the start of the line.

   **macOS and Linux:**

   ```sh
   source .venv/bin/activate
   ```

   **Windows (not yet tested):**

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

3. Start a course, for example `python nn_tutor.py`.

To go on where you stopped, add `--step` and the step number: `python nn_tutor.py --step 20`.

## The courses

Take them in this order:

| Command | Course | Steps |
| --- | --- | --- |
| `python nn_tutor.py` | Course 1: neural networks, step by step | 38 |
| `python backprop_tutor.py` | Course 2: backpropagation, step by step | 31 |

**Course 1** shows how a neural network works and learns:

- one neuron: weight, bias and the sigmoid;
- hidden neurons working together;
- the loss, slopes and gradient descent;
- the learning rate and random starts;
- two inputs, overfitting, and the test on afternoons kept aside;
- ReLU and deeper networks.

**Course 2** shows how a network finds its slopes, called backpropagation:

- slopes and the chain rule;
- one neuron backwards, then a small network backwards with real numbers;
- all afternoons at once, with tables of numbers (matrices);
- the actual code, line by line;
- gradient checks, and why slopes fade in deep networks.

![Step 25 of course 2: the backward pass in code](pages/backprop_tutor_step_25.png)

Both courses open at any step with `--step`, for example `python backprop_tutor.py --step 12`.

Every step of both courses is also in the folder `pages`, as a picture. You can look at them without running
anything.

**After the courses:** `python nn.py` does the whole thing again in about 100 lines of code. It uses scikit-learn, a
ready-made collection of code for machine learning. It prints its results and shows a map. It is for readers who
want to see it as plain code.

## Troubleshooting

Find what you see below. Messages are quoted exactly, so you can search this page for words from yours.

### Python is not found

After [setup step 1](#1-check-python) you see one of these instead of a version:

- **Linux:** `python3: command not found`
- **macOS (not yet tested):** `zsh: command not found: python3`, or a window offering the "command line developer
  tools"
- **Windows (not yet tested):** `The term 'py' is not recognized`, or `Python was not found`

Python is not installed, or the terminal was opened before Python was installed.

1. Install Python 3.14 or newer:
   - **macOS and Windows (not yet tested):** from <https://www.python.org/downloads/>.
   - **Debian and Ubuntu (not yet tested):** `sudo apt install python3`. `sudo` runs a command as administrator, so it
     asks for your password.
   - **Fedora (not yet tested):** `sudo dnf install python3`.
2. Close the terminal and open a new one in the project folder.
3. Repeat [setup step 1](#1-check-python).

On macOS, don't install the command line developer tools just for this. The Python they bring may be too old.

On Linux, `Command 'python' not found` means you typed `python` too early. Before setup step 3, the command is
`python3`.

### Creating the environment fails

**Not yet tested.** After [setup step 2](#2-create-the-environment), Debian or Ubuntu says:

```text
The virtual environment was not created successfully because ensurepip is not available.
```

Some Linux systems come with Python but without the part that creates environments.

1. Install that part with the command the message shows, for example `sudo apt install python3.14-venv`.
2. Delete the half-made environment with `rm -rf .venv`. This command deletes the folder `.venv` and everything in it.
3. Repeat [setup step 2](#2-create-the-environment).

### "No module named" when starting a course

You start a course and see:

```text
ModuleNotFoundError: No module named 'numpy'
```

The name at the end can also be `matplotlib` or `sklearn`. Python can't find the packages from setup step 4. Look at
the start of the line where you type, and pick the first case that fits:

1. **The line does not start with `(.venv)`.** The environment is not active in this terminal. This happens in every
   new terminal window. [Activate it](#3-activate-the-environment), then start the course again.
2. **The line starts with `(.venv)`, but setup step 4 never finished.** [Install the packages](#4-install-the-packages)
   now, then start the course again.
3. **The line starts with `(.venv)`, and setup step 4 worked before.** See
   [Everything worked before, now nothing starts](#everything-worked-before-now-nothing-starts).

### Everything worked before, now nothing starts

After an upgrade of Python itself, for example with Homebrew or a system update, you see one of these:

- `bad interpreter: No such file or directory`
- `no such file or directory` or `command not found: python`
- `No module named 'matplotlib'` (or `'numpy'`, `'sklearn'`), although the packages were installed. See also
  ["No module named" when starting a course](#no-module-named-when-starting-a-course).

The environment in `.venv` still points to the old Python, which no longer exists. Build the environment again:

1. If the line starts with `(.venv)`, type `deactivate` first. It switches the environment off, so its folder can be
   deleted. If the line does not start with `(.venv)`, skip this step.
2. Delete the folder `.venv`:
   - **macOS and Linux:** `rm -rf .venv`
   - **Windows (not yet tested):** `Remove-Item -Recurse -Force .venv`, or delete the folder `.venv` in File Explorer.
3. Repeat [setup steps 2 to 4](#2-create-the-environment).

### The course ends at once and no window opens

You start a course, no window opens, and the terminal is ready for the next command at once. Sometimes it also shows:

```text
UserWarning: FigureCanvasAgg is non-interactive, and thus cannot be shown
```

This Python can't open windows, because a part called Tk is missing. Or the computer has no screen, for example a
remote server.

1. Install Tk:
   - **Debian and Ubuntu (not yet tested):** `sudo apt install python3-tk`
   - **Fedora (not yet tested):** `sudo dnf install python3-tkinter`
   - **macOS with Python from Homebrew (not yet tested):** `brew install python-tk@3.14`, with your Python version in
     the name.
   - **macOS and Windows with Python from python.org (not yet tested):** Tk is included. Run the Python installer
     again and make sure "tcl/tk" is selected.
2. Start the course again. The environment does not need to be built again.

Without a screen, save every page as a picture instead: `python nn_tutor.py --save pages`. The pictures then are in
the folder `pages`.

### Windows: "running scripts is disabled on this system"

**Not yet tested.** After [setup step 3](#3-activate-the-environment), PowerShell says:

```text
.venv\Scripts\Activate.ps1 cannot be loaded because running scripts is disabled on this system.
```

Activating runs a script, a small file of commands. By default, Windows does not let PowerShell run scripts.

1. Run this command. It lets your own user account run scripts made on this computer, as the Python documentation
   recommends:

   ```powershell
   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
   ```

2. Activate again.

If you don't want to change this setting, open Command Prompt instead of PowerShell. Activate there with
`.venv\Scripts\activate.bat`.

### Installing fails: "No matching distribution found"

[Setup step 4](#4-install-the-packages) ends with:

```text
ERROR: No matching distribution found for numpy==2.5.3
```

The line before it starts with `ERROR: Could not find a version that satisfies the requirement`. Your Python is too
old for the packages this project uses.

1. Install Python 3.14 or newer, as in step 1 of [Python is not found](#python-is-not-found).
2. Delete the environment, as in steps 1 and 2 of
   [Everything worked before, now nothing starts](#everything-worked-before-now-nothing-starts).
3. Repeat [setup steps 1 to 4](#1-check-python). Step 1 must now show the new version.

### Installing fails: "externally-managed-environment", or pip is not found

[Setup step 4](#4-install-the-packages) ends with `error: externally-managed-environment`, or with
`Command 'pip' not found` or `pip: command not found`.

The environment is not active. So the install went to your system's own Python, which refuses it or has no `pip`.

1. [Activate the environment](#3-activate-the-environment).
2. Check that the line starts with `(.venv)`.
3. Repeat [setup step 4](#4-install-the-packages).

Some web pages suggest the option `--break-system-packages`. Don't use it: it can damage programs your system needs.

### "No such file or directory" for requirements.txt or a course file

You see one of these:

```text
ERROR: Could not open requirements file: [Errno 2] No such file or directory: 'requirements.txt'
```

```text
python: can't open file '…/nn_tutor.py': [Errno 2] No such file or directory
```

The terminal is not in the project folder. After unpacking a ZIP file, the project is often one folder deeper than
expected, for example `nn-demo-main/nn-demo-main`.

1. Open the terminal in the project folder again, as in
   [Open a terminal in the project folder](#open-a-terminal-in-the-project-folder).
2. List the folder there and check that you see `README.md`.

### Something else

On a company computer, the network or antivirus software can block the downloads of setup step 4. Then ask whoever
looks after the computer.

## For people who change the courses

This part is for people who change the courses or their code. You don't need it to take a course.

### Export the pages as pictures

```sh
python nn_tutor.py --save pages          # every step of course 1 as a PNG picture in the folder pages
python backprop_tutor.py --save pages    # the same for course 2
```

The files are named after the course: `nn_tutor_step_01.png`, `nn_tutor_step_02.png`, … and
`backprop_tutor_step_01.png`, …. So both courses can share one folder. If an earlier, longer version of a course left
pages with higher step numbers, the export removes them. Other files in the folder stay.

### Check your changes

After changing a course, the shared code or `nn.py`, run the automated check from the project folder:

```sh
python -m unittest           # add -v to see every test
```

It opens no window and takes about a minute. It opens every page of both courses. It fails if a page raises an
error or its text does not fit. It also checks that:

- `nn.py` and the courses use the same afternoons,
- backpropagation gives the same slopes as nudging every knob,
- the notes beside the code listings of course 2 still find their lines,
- every hover explanation can be drawn.

A failing page is named by course, step number and title.

### Files

| File | Contents |
| --- | --- |
| `nn.py` | Standalone demo with scikit-learn's `MLPClassifier` |
| `nn_tutor.py` | Course 1 |
| `backprop_tutor.py` | Course 2 |
| `tinynet.py` | The data and a tiny neural network in plain numpy, used by both courses |
| `office.py` | Data as the courses show it, colours and plot helpers |
| `tutorkit.py` | The course window: pages, text panel, sliders, buttons, hover explanations |
| `tests/` | The automated check, see above. `tests/test_glossary.py` checks the hover explanations |
| `pages/` | Every step of both courses as a PNG picture, made with `--save pages` |
