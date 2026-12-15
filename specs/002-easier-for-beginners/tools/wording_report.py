"""Wording report for the two courses: a review aid for feature 002, not part of the automated check.

Run it from the project folder with the project's Python:

    python specs/002-easier-for-beginners/tools/wording_report.py                  # every page, then totals
    python specs/002-easier-for-beginners/tools/wording_report.py --course nn_tutor --steps 3-10
    python specs/002-easier-for-beginners/tools/wording_report.py --entries        # explanations only, for diffs
    python specs/002-easier-for-beginners/tools/wording_report.py --inventory      # every maths symbol, first page

Per page it shows the sentences longer than 20 words, the pieces of maths in the text panel, the maths symbols that
have no explanation (neither a glossary entry nor a hover symbol), the glossary terms the course mentions for the first
time, and the free space left in the text panel.

Counting rules (research.md R9): a sentence ends at ".", "!", "?" or a line break; words are separated by spaces, so
a bullet "•" counts as one; a piece of maths $...$ counts as one word. Headings, formulas and boxes count too.
"""
import argparse
import importlib
import re
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")                    # before tutorkit imports pyplot

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import matplotlib.pyplot as plt          # noqa: E402
from matplotlib.text import Text         # noqa: E402

import tutorkit                          # noqa: E402
from tutorkit import Tutor               # noqa: E402

COURSES = ("nn_tutor", "backprop_tutor")
LIMIT = 20                               # words per sentence (FR-015)
MATH = re.compile(r"\$[^$]*\$")

# Mathtext commands that only format, or are signs from +, −, × and ÷: they need no explanation.
FORMAT = {"mathrm", "mathbf", "mathit", "mathsf", "mathtt", "text", "frac", "dfrac", "tfrac", "left", "right",
          "quad", "qquad", "displaystyle", "limits", "operatorname", "rm", "bf", "it", "boldsymbol", "mathdefault"}
BASIC = {"times", "div", "pm", "minus", "dots", "ldots", "cdots"}
WORDS_IN = re.compile(r"\\(?:mathrm|text|operatorname|mathit|mathsf)\{[^}]*\}")   # words, not symbols

# The matching rules come from tutorkit, so that the report and the window agree. Before tutorkit had them
# (feature 002, T006), the rule was: no letter right before or after a glossary match, and no hover symbols.
glossary_regex = getattr(tutorkit, "glossary_regex",
                         lambda pattern: re.compile(rf"(?<![A-Za-z])(?:{pattern})(?![A-Za-z])"))
symbol_regex = getattr(tutorkit, "symbol_regex", None)


def sentences(blocks):
    text = MATH.sub("X", "\n".join(blocks))
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n", text) if s.strip()]


def tokens(segment):
    """The symbols in one piece of maths: (position, symbol), commands like \\sigma and runs of letters."""
    blanked = WORDS_IN.sub(lambda m: " " * len(m.group()), segment)
    found = [(m.start(), m.group()) for m in re.finditer(r"\\[A-Za-z]+", blanked)
             if m.group()[1:] not in FORMAT | BASIC]
    found += [(m.start(), m.group()) for m in re.finditer(r"(?<![\\A-Za-z])[A-Za-z]+", blanked)]
    return sorted(found)


def unexplained(course, text):
    """The maths symbols in a text that neither a glossary entry nor a hover symbol explains."""
    missing = []
    for math in MATH.finditer(text):
        segment = math.group()
        covered = [m.span() for pattern, *_ in course.glossary for m in glossary_regex(pattern).finditer(segment)]
        if symbol_regex is not None:
            covered += [m.span() for letter, *_ in getattr(course, "symbols", ())
                        for m in symbol_regex(letter).finditer(segment)]
        missing += [token for start, token in tokens(segment)
                    if not any(lo <= start < hi for lo, hi in covered)]
    return missing


def explained(course, text):
    """The symbols of the explanations a text's hover popup shows, in tutorkit's order."""
    if hasattr(course, "explained_in"):
        return [entry[0] for entry in course.explained_in(text)]
    return [symbol for _, symbol, *_ in course.glossary_in(text)]


def free_space(tutor):
    """The part of the text panel between its lowest text block and the list of explanations at the bottom."""
    renderer = tutor.fig.canvas.get_renderer()
    frame = tutor.panel.get_window_extent(renderer)
    body = [t for t in tutor.panel.texts if t.get_va() == "top"]
    notes = [t for t in tutor.panel.texts if t.get_va() == "bottom"]
    if not body:
        return None
    lowest = min(t.get_window_extent(renderer).y0 for t in body)
    floor = max((t.get_window_extent(renderer).y1 for t in notes), default=frame.y0)
    return (lowest - floor) / frame.height


def page_texts(tutor):
    """Every text in the window that a reader can hover over, without the popup and the explanation list."""
    notes = {id(t) for t in tutor.panel.texts if t.get_va() == "bottom"}
    return [t.get_text() for t in tutor.fig.findobj(Text)
            if t is not tutor.popup and id(t) not in notes and t.get_text()]


def parse_steps(spec, n):
    if not spec:
        return range(1, n + 1)
    lo, _, hi = spec.partition("-")
    return range(int(lo), int(hi or lo) + 1)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--course", choices=COURSES, help="only this course")
    parser.add_argument("--steps", help="only these steps, like 3-10 (with --course)")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--entries", action="store_true", help="print only the explanations of every page")
    mode.add_argument("--inventory", action="store_true", help="print every maths symbol and the first page with it")
    args = parser.parse_args()

    recorded = []
    original_write = Tutor.write

    def recording_write(self, *blocks):
        recorded.extend(str(b) for b in blocks)
        return original_write(self, *blocks)

    Tutor.write = recording_write
    totals = {}
    for name in ([args.course] if args.course else COURSES):
        course = importlib.import_module(name).course
        tutor = Tutor(course)
        seen_terms, first_page = set(), {}
        total = totals[name] = dict(long=0, longest=(0, ""), unexplained=0, lowest=(1.0, 0), problems=0)
        for step in parse_steps(args.steps if args.course else None, len(course.steps)):
            recorded.clear()
            tutor.show(step - 1)
            tutor.fig.canvas.draw()
            title = course.steps[step - 1].title
            texts = page_texts(tutor)

            if args.entries:
                bottom = [symbol for _, symbol, *_ in course.glossary_in("\n".join(recorded))]
                print(f"{name} {step:2d} bottom: {', '.join(bottom)}")
                for text in texts:
                    if found := explained(course, text):
                        print(f"{name} {step:2d} hover {text[:50]!r}: {', '.join(found)}")
                continue

            if args.inventory:
                for text in texts:
                    for math in MATH.finditer(text):
                        for _, token in tokens(math.group()):
                            first_page.setdefault(token, (step, math.group()[:60]))
                continue

            long = [(len(s.split()), s) for s in sentences(recorded) if len(s.split()) > LIMIT]
            missing = sorted({token for text in texts for token in unexplained(course, text)})
            terms = [symbol for _, symbol, *_ in course.glossary_in("\n".join(recorded)) if symbol not in seen_terms]
            seen_terms.update(terms)
            space = free_space(tutor)
            maths = len(MATH.findall("\n".join(recorded)))

            print(f"{name} {step:2d}  {title}")
            print(f"    free {space:.3f} | maths {maths} | long {len(long)}" if space is not None
                  else f"    no text panel | maths {maths} | long {len(long)}")
            for words, sentence in long:
                print(f"    long ({words} words): {sentence}")
            if missing:
                print(f"    unexplained: {', '.join(missing)}")
            if terms:
                print(f"    new terms: {', '.join(terms)}")
            for problem in tutor.layout_problems:
                print(f"    LAYOUT: {problem}")

            total["long"] += len(long)
            total["longest"] = max([total["longest"]] + long, key=lambda w: w[0])
            total["unexplained"] += len(missing)
            total["problems"] += len(tutor.layout_problems)
            if space is not None and space < total["lowest"][0]:
                total["lowest"] = (space, step)

        if args.inventory:
            print(f"{name}: {len(first_page)} symbols")
            for token, (step, where) in sorted(first_page.items(), key=lambda item: (item[1][0], item[0])):
                print(f"    step {step:2d}  {token:<10} in {where}")
        plt.close(tutor.fig)

    if not (args.entries or args.inventory):
        print()
        for name, total in totals.items():
            words, sentence = total["longest"]
            print(f"{name}: {total['long']} sentences over {LIMIT} words (longest {words}: {sentence[:70]!r}), "
                  f"{total['unexplained']} unexplained symbols, lowest free space {total['lowest'][0]:.3f} "
                  f"(step {total['lowest'][1]}), {total['problems']} layout problems")


if __name__ == "__main__":
    main()
