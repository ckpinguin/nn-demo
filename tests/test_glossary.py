"""Where the window finds glossary entries and hover symbols, and where it explains them.

Glossary entries are found in any text and listed under the text panel of every page that mentions them.
Hover symbols are letters and signs of the maths: found only between $ signs, and explained only in the popup.
"""
import importlib
import unittest

import matplotlib.pyplot as plt

from tutorkit import Course, Tutor

GLOSSARY = [    # (pattern, symbol, meaning, formula, details)
    (r"\.T", r"\.T", "turns a table on its side", "", ""),
    (r"[Ll]oss", "L", "loss, the average penalty", "", ""),
    (r"\\sigma|σ", r"\sigma", "sigmoid, squashes a score", "", ""),
]
SYMBOLS = [     # (letter, symbol, meaning, details)
    ("w", "w", "weight of a neuron", "introduced in step 4"),
    ("h_1", "h_1", "answer of hidden neuron 1", "introduced in step 12"),
    ("t", "t", "a tiny nudge", "introduced in step 2"),
    ("y", "y", "the real vote", ""),
    (r"\hat{y}", r"\hat{y}", "the guessed vote", ""),
    ("L", "L", "the loss", ""),
]


def course_with(text):
    course = Course("Test course", GLOSSARY, {}, "", name="test_course", symbols=SYMBOLS)
    course.part("the only part")
    course.step("the only page")(lambda t: t.write(text))
    return course


def symbols_in(text):
    return [symbol for symbol, *_ in course_with("").explained_in(text)]


class GlossaryEntries(unittest.TestCase):
    def test_code_notation_right_after_a_letter(self):
        self.assertEqual([e[1] for e in course_with("").glossary_in("H = X @ self.W.T + self.b")], [r"\.T"])

    def test_no_letter_right_before_a_word(self):
        self.assertEqual(course_with("").glossary_in("a glossy page"), [])
        self.assertEqual([e[1] for e in course_with("").glossary_in("the Loss falls")], ["L"])


class HoverSymbols(unittest.TestCase):
    def test_found_in_maths(self):
        self.assertEqual(symbols_in(r"$w \cdot x$"), ["w"])
        self.assertEqual(symbols_in(r"$w_1 = 2$"), ["w"])
        self.assertEqual(symbols_in(r"$2w$"), ["w"])
        self.assertEqual(symbols_in(r"the score $z = w \cdot x$ grows"), ["w"])

    def test_not_outside_maths(self):
        self.assertEqual(symbols_in("weight"), [])
        self.assertEqual(symbols_in("w = 1"), [])
        self.assertEqual(symbols_in("the $x$ axis, and w"), [])

    def test_not_part_of_a_longer_symbol(self):
        self.assertEqual(symbols_in(r"$h_12$"), [])
        self.assertEqual(symbols_in(r"$h_1$"), ["h_1"])
        self.assertEqual(symbols_in(r"$a \to b$"), [])
        self.assertEqual(symbols_in(r"$t$"), ["t"])

    def test_letter_inside_a_longer_symbol_does_not_count(self):
        self.assertEqual(symbols_in(r"$\hat{y} = 1$"), [r"\hat{y}"])
        self.assertEqual(symbols_in(r"$\hat{y} = y$"), [r"\hat{y}", "y"])
        self.assertEqual(symbols_in(r"$y$ and $\hat{y}$"), ["y", r"\hat{y}"])

    def test_both_kinds_in_order_of_appearance(self):
        self.assertEqual(symbols_in(r"$h_1$ goes through σ"), ["h_1", r"\sigma"])
        self.assertEqual(symbols_in(r"σ of $w$"), [r"\sigma", "w"])

    def test_not_repeated_when_a_glossary_entry_has_the_same_symbol(self):
        explained = course_with("").explained_in(r"the loss $L$")
        self.assertEqual([meaning for _, meaning, *_ in explained], ["loss, the average penalty"])
        self.assertEqual(symbols_in(r"the average $L$"), ["L"])

    def test_course_without_hover_symbols(self):
        course = Course("Plain course", GLOSSARY, {}, "", name="plain")
        self.assertEqual([s for s, *_ in course.explained_in(r"σ of $w$")], [r"\sigma"])


class EveryPopupRenders(unittest.TestCase):
    """Popups appear only when the mouse moves, so no page check draws them. A maths typo would crash the window."""

    def check_course(self, module_name):
        course = importlib.import_module(module_name).course
        tutor = Tutor(course)
        self.addCleanup(plt.close, tutor.fig)
        tutor.show(0)
        entries = [entry[1:] for entry in course.glossary]          # (symbol, meaning, formula, details)
        entries += [(symbol, meaning, "", details) for _, symbol, meaning, details in course.symbols]
        for entry in entries:
            with self.subTest(course=module_name, symbol=entry[0]):
                tutor.popup.set(text=tutor.popup_text([entry]), visible=True)
                tutor.fig.canvas.draw()

    def test_nn_tutor(self):
        self.check_course("nn_tutor")

    def test_backprop_tutor(self):
        self.check_course("backprop_tutor")


class BottomList(unittest.TestCase):
    def test_lists_glossary_entries_but_never_hover_symbols(self):
        tutor = Tutor(course_with(r"The loss of $w$ and $h_1$, squashed by σ."))
        self.addCleanup(plt.close, tutor.fig)
        tutor.show(0)
        listed = "\n".join(t.get_text() for t in tutor.panel.texts if t.get_va() == "bottom")
        self.assertIn("loss, the average penalty", listed)
        self.assertIn("sigmoid, squashes a score", listed)
        self.assertNotIn("weight of a neuron", listed)
        self.assertNotIn("answer of hidden neuron 1", listed)


if __name__ == "__main__":
    unittest.main()
