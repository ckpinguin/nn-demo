# Contract: plain-language rules for course pages

Every page of both courses must meet these rules after the pass (FR-012 to FR-021). Rules 1–3 also apply to the
README. The wording report (research R9) measures rules 1, 4 and 7. The others are checked by reading.

## Reader

Someone who has finished school maths up to +, −, × and ÷, has never met a neural network, and has never programmed.
For course 2: the same person after finishing course 1, possibly on another day.

## Rules

1. **Short sentences.** Every sentence and bullet item in the text panel has at most 20 words, counting a piece of
   maths as one word (FR-015). A sentence ends at ".", "!", "?" or a line break.
2. **One word per idea.** Use the word from the term list (`terms.md`), in the text, the plots and the slider labels
   (FR-016). Standard terms stay and are explained: neuron, weight, bias, sigmoid, loss, gradient descent, learning
   rate, overfitting, backpropagation, chain rule, ReLU. The everyday words stay as well: knob, switch, penalty,
   blame.
3. **Explain on first use.** A symbol or special word is explained in plain words on the page where it first appears
   in its course, before or in the sentence that first uses it (FR-013). Course 2 briefly explains again, on its own
   first use, any term it takes over from course 1.
4. **Every symbol has an explanation on hover.** Each letter or sign in the maths has a glossary entry or a hover
   symbol ([glossary.md](glossary.md)). The wording report lists any that does not.
5. **Formulas come with words.** Each formula (a centred formula block, or an equation inside a sentence) has a
   sentence on the same page saying in words what it computes (FR-014). Example: after $z = w \cdot x + b$, "The score
   is the input times the weight, plus the bias."
6. **One new thing at a time.** A sentence introduces at most one new symbol or word. A worked example with many
   numbers walks through them in the order they are computed, one bullet per step.
7. **Never by hand.** Operations beyond +, −, × and ÷ (ln, e to the power, slopes, Σ) are shown as a curve, a table
   or a computed number, with a sentence saying the reader does not have to compute them (FR-017).
8. **Code for non-programmers** (course 2, steps 23–28). Every line shown is explained in words. Every piece of
   programming notation is explained where it first appears and has a glossary entry (FR-018, research R11). The text
   says once that the code calls the blame `e`.
9. **Same content.** Every number, formula and claim stays correct and means the same (FR-019). Plots, numbers,
   sliders, buttons and the page order do not change (FR-020). Only words change: the step title, the text panel,
   plot titles, axis labels, notes, legends, slider labels and glossary text.
10. **Fits the panel.** The text fits without making any text smaller (FR-021). If it does not fit, move detail into
    the hover explanation, or shorten other sentences on the page. Course 1's summary (step 38) has 5.8% free space,
    so on that page every added word has to be paid for by a removed one.

## Things to keep

- The courses' direct style: "you", short headings, the yellow summary box at the end of most pages.
- The office example and its numbers.
- Step titles that are already plain. A title changes only if it uses a word the reader has not met yet.

## Too hard after rewording

If a page still breaks rule 6, or does not fit under rule 10 after rewording, add it to the "for a later feature"
list in `terms.md`, with one line on what makes it hard. Do not split it or add a page (spec Assumptions).
