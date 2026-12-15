# Quickstart: validating "Easier for Beginners"

How to show that the feature works, scenario by scenario. Run everything from the repository root unless a step says
otherwise. `$TMPDIR` is any empty scratch folder.

**Prerequisites**: the project's `.venv` set up as in the README; `uv` for other Python versions; `docker` for the
fresh-machine scenario. Both are installed on the maintainer's Linux machine.

## 1. The automated check still passes (FR-021, SC-010)

```sh
source .venv/bin/activate
python -m unittest
```

**Expected**: `OK`, in about half a minute, with every page of both courses opened. This includes the new test for
the glossary change ([contracts/glossary.md](contracts/glossary.md)). Run it after every part of the course pass.

## 2. The glossary change alone changes nothing visible

Before changing `tutorkit.py`, save the wording report's per-page entry lists, then compare after:

```sh
python specs/002-easier-for-beginners/tools/wording_report.py --entries > "$TMPDIR/entries-before.txt"
# ... change tutorkit.py, wording untouched ...
python specs/002-easier-for-beginners/tools/wording_report.py --entries > "$TMPDIR/entries-after.txt"
diff "$TMPDIR/entries-before.txt" "$TMPDIR/entries-after.txt"
```

**Expected**: no difference. Every page lists the same entries at the bottom and in its hover popups.

## 3. Wording rules met (FR-013 to FR-015, SC-008, SC-009)

```sh
python specs/002-easier-for-beginners/tools/wording_report.py
```

**Expected totals**:

- 0 sentences or bullet items over 20 words. The baseline is 18 in course 1 and 15 in course 2.
- 0 symbols without an explanation.
- No page with negative free space.

The rules the report cannot measure (formula sentences, explain on first use, code lines explained) are checked by
reading each part against [contracts/page-style.md](contracts/page-style.md).

## 4. Previews made again (FR-022)

```sh
python nn_tutor.py --save pages
python backprop_tutor.py --save pages
git status --short pages | awk '{print $1}' | sort | uniq -c
```

**Expected**: only `M` (modified) entries, 69 at most, and no `A`, `D` or `??`. The page count is unchanged.

## 5. The README on a fresh Linux machine (US1, US3; T2 and T8)

In a container that has Python but neither the venv package nor window support:

```sh
git clone . "$TMPDIR/nn-demo-fresh"
docker run -it --rm -v "$TMPDIR/nn-demo-fresh":/home/learner/nn-demo ubuntu:26.04 bash
# inside: apt-get update && apt-get install -y python3 ; then follow README sections 2-4 literally
```

**Expected**:

- Setup step 1 shows the Python version.
- Step 2 fails with the ensurepip message. T2's fix leads on to a working step 2.
- Skipping step 3 and going to step 4 gives `externally-managed-environment` (T8). Its fix works.
- Step 4 ends with `Successfully installed`.
- Step 5 ends at once without a window, because the container has no screen. This is T5's "no screen" case, and its
  `--save` fix produces the 38 images.
- `python -m unittest` passes.

## 6. The README on the desktop, from a fresh copy (US1, SC-001 dry run)

```sh
git clone . "$TMPDIR/nn-demo-check"
```

Open a new terminal as the README says (file manager → "Open in Terminal"), then follow sections 3 to 6 literally,
typing only what the README shows.

**Expected**: course 1 opens on "The question". After closing the terminal, the "Coming back later" routine opens it
again without installing anything.

## 7. Troubleshooting entries reproduce (US2, SC-003)

In the fresh copy from §6:

| Entry | How to reproduce | Expected |
| --- | --- | --- |
| T3 | open a new terminal, don't activate, `python3 nn_tutor.py` | `No module named …`; activating fixes it |
| T4 | in a throwaway copy: `ln -sf /nonexistent/python3 .venv/bin/python3`, then start a course | a "no such file" message; rebuilding fixes it |
| T5 | `MPLBACKEND=agg python nn_tutor.py` and `env -u DISPLAY -u WAYLAND_DISPLAY python nn_tutor.py` | the warning, and a silent exit; the entry describes both |
| T7 | `uv venv --seed -p 3.11 "$TMPDIR/old"` then `"$TMPDIR/old/bin/pip" install -r requirements.txt` | `No matching distribution found`; the entry's steps lead to a working setup |
| T8 | `python3 -m pip install -r requirements.txt` without activating | `externally-managed-environment` |
| T9 | with the environment active, `cd ..`, then `python nn_tutor.py` and `pip install -r requirements.txt` | `No such file or directory` for each |

T1 is reproduced in the container from §5 before installing Python. T6 needs Windows.

## 8. Lower Python versions (research R2)

```sh
for v in 3.12 3.13; do
  uv venv --seed -p "$v" "$TMPDIR/py$v"
  "$TMPDIR/py$v/bin/pip" install -r requirements.txt
  "$TMPDIR/py$v/bin/python" -m unittest && "$TMPDIR/py$v/bin/python" nn.py
done
```

**Expected**: if both pass, the README asks for "3.12 or newer" and lists them as verified. Otherwise it keeps "3.14
or newer".

## 9. README carry-over and structure (FR-023, FR-024, SC-011, SC-012)

- Every row of `specs/002-easier-for-beginners/readme-facts.md` is ticked with the section that now holds it.
- Reading only the headings, the learner part ends before the heading for people who change the courses.

## 10. Walkthroughs with people (SC-001, SC-002, SC-006, SC-007)

Recorded in `specs/002-easier-for-beginners/walkthroughs.md` ([data-model.md](data-model.md), walkthrough record):

- **README**: a reader who has never used a terminal reaches course 1 within 15 minutes, without help. Another day,
  they reopen it within 1 minute.
- **Course 1, then course 2**: at most 1 sentence per part marked unclear after reading it twice, and every point of
  the summary page explained in their own words.

## 11. macOS and Windows, when a machine is available (FR-011)

Follow the README sections 3 to 6 on the machine. If everything works as written, remove "not yet tested" for that
system and name it in "Tested on". For Windows, also reproduce T6.
