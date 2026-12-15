# Term list: Easier for Beginners

One row per idea the courses teach: the one word and the one symbol used for it everywhere (FR-016). Fields from
data-model.md, Term. "Entry kind" says how the window explains it on hover (contracts/glossary.md): **glossary**
(found in any text, also listed under the page text), **hover** (a hover symbol, maths only), **text** (explained in
the text where introduced, no entry needed because it is an everyday word).

Built on 2026-12-15 from the wording report's symbol inventory and a read-through of every page
(`baseline-report.txt`).

## Course 1 (`nn_tutor.py`)

| Idea | Word | Symbol | Everyday word | Standard term | Introduced | Entry kind |
| --- | --- | --- | --- | --- | --- | --- |
| one example in the data | afternoon | — | afternoon | no (other texts: example, data point) | step 1 | text |
| what the staff said | vote, the real vote | $y$ (1 comfortable, 0 not) | vote | no (label) | step 1 (plot), step 6 (text) | hover |
| the neuron's yes/no guess | the neuron's vote | $\hat{y}$ | guess | no | step 6 | hover |
| a recipe from input to answer | model | — | recipe | yes | step 2 | text |
| a number inside the model we can change | knob | — | knob | yes, "parameter" (mentioned once, step 14) | step 2 | text |
| fitting the knobs to examples | training | — | — | yes | step 2 | text |
| afternoons kept aside for the check | test afternoons | — | exam | yes, "test data" | step 2 | text |
| temperature turned into a small number | input | $x$ (course 1, part 5: $x_1$, $x_2$) | — | yes | step 3 | hover |
| how strongly an input counts | weight | $w$ ($w_1$, $w_2$ …) | knob 1 | yes | step 4 | hover |
| multiplication sign of the formulas | times | $\cdot$ | × | — | step 4 | hover |
| weighted input plus bias | score | $z$ | — | no (other texts: weighted sum) | step 4 | hover |
| the number added to the score | bias | $b$ ($b_1$, $b_2$ …) | knob 2 | yes | step 5 | hover |
| "0 or more" | at least | $\geq$ | — | — | step 6 | hover |
| the hard yes/no step | hard switch | — | switch | yes, "step function" (not used) | step 6 | text |
| the function that bends a score | switch | — | switch | yes, "activation function" (step 16) | step 6 / 16 | text |
| the S-shaped soft switch | sigmoid | $\sigma$ | soft switch | yes | step 7 | glossary |
| what the sigmoid does: into 0 … 1 | squash | — | squash | — | step 7 (was "bends", T019) | text |
| what any switch does to the score | bend | — | bend | — | step 16 | text |
| Euler's number in the sigmoid | e | $e$ | — | yes | step 7 | glossary |
| the network's answer | chance (of comfortable) | $p$ | chance | yes, "probability" (mentioned once, step 7) | step 7 | hover |
| what a neuron outputs | answer | — | answer | yes, "output" | step 9 | text |
| answer of a hidden neuron | hidden answer | $h$ ($h_1$, $h_2$ …) | answer | yes, "hidden unit activation" (not used) | step 12 | hover |
| roughly equal | about | $\approx$ | — | — | step 13 | hover |
| weights of the output neuron | output weight | $v$ ($v_1$, $v_2$ …) | knob | yes | step 13 | hover |
| bias of the output neuron | output bias | $c$ | knob | yes | step 13 | hover |
| neurons in a row | layer (input, hidden, output) | — | — | yes | step 14 | text |
| computing from input to output | forward pass | — | — | yes | step 15 | text |
| chance given to what really happened | — | $q$ ($q_i$) | — | no | step 17 | hover |
| how wrong one answer is | penalty | $-\ln q$ | penalty | yes, "log-loss of one example" (mentioned step 18) | step 17 | text |
| natural logarithm | ln | $\ln$ | — | yes | step 17 | glossary |
| average penalty | loss | $L$ | — | yes | step 18 | glossary (word), hover (letter) |
| number of afternoons | — | $n$ | — | — | step 18 | hover |
| counts through the afternoons | — | $i$ | — | — | step 18 | hover |
| add up for every afternoon | sum | $\sum$ | — | yes | step 18 | glossary |
| change of the loss per nudge | slope | — | steepness | yes, "derivative" (mentioned once, step 20) | step 20 | text |
| a tiny change of a knob | nudge | — | nudge | no | step 20 | text |
| "becomes" in an update rule | becomes | $\leftarrow$ | — | — | step 20 | hover |
| step size | learning rate | $\eta$ | step size | yes | step 20 | glossary |
| all slopes together | gradient | — | — | yes | step 21 | glossary |
| knobs move against their slopes, repeat | gradient descent | — | walking downhill | yes | step 21 | text (+ glossary "gradient") |
| starting knobs drawn by chance | random start | — | — | yes, "random initialization" (not used) | step 21 / 23 | text |
| finding all slopes in one backward pass | backpropagation | — | — | yes | step 24 | text |
| who is responsible for the loss | blame | — | blame | no (course 2 makes it exact) | step 24 | text |
| powers of ten on a log axis | ten to the power | $10^{2}$ (tick labels) | — | — | step 24 | text (sentence under the plot) |
| humidity meter | hygrometer → humidity meter | — | — | — | step 25 | text |
| one side of a hidden neuron's line | wall, alarm | — | wall, alarm | no | step 27 | text |
| share of right answers | accuracy | — | — | yes | step 32 | glossary |
| learning the examples by heart | overfitting | — | — | yes | step 34 | glossary |
| the bigger of two numbers | max | $\max$ | — | — | step 36 | hover |
| the hinge switch | ReLU | — | hinge | yes | step 36 | glossary |
| many hidden layers | deep learning | — | — | yes | step 37 | text |

## Course 2 (`backprop_tutor.py`)

Course 2 reuses course 1's words and symbols for the same ideas. Rows below are new, or used differently.

| Idea | Word | Symbol | Everyday word | Standard term | Introduced | Entry kind |
| --- | --- | --- | --- | --- | --- | --- |
| course 1 words the course builds on | neuron, knob, loss, gradient descent | as course 1 | — | yes | step 1 (briefly again) | text / glossary |
| a curve to practise slopes on | — | $f$, $u$ ($f(u) = u^2$) | — | — | step 2 | hover |
| the size of a nudge | tiny nudge | $t$ (was $h$, research R10) | nudge | no (other texts: h, Δ) | step 2 | hover |
| square: a number times itself | squared | $u^2$ | — | — | step 2 | text |
| one simple calculation | box (plus box, times box, switch box, penalty box) | $+$, $\times$, $\sigma$, $-\ln$ | box | yes, "node of a computational graph" (not used) | steps 3–6 | text |
| inputs and result of a box | — | $a$, $s$ | — | — | step 3 | hover |
| "slope of … for …" | slope | $\partial$ | — | yes, "partial derivative" (mentioned once, step 3) | step 3 | glossary |
| slopes along a chain multiply | chain rule | — | gears | yes | step 7 | glossary |
| the score in a chain of boxes | score | $z$ (step 7, was $v$) | — | — | step 7 | hover |
| w times x, the value after the times box | — | $wx$ | — | — | step 8 | hover |
| line along which values travel | wire | — | wire | no | step 9 | text |
| slope of the loss for a neuron's score | blame | $\delta$ ($\delta_1$, $\delta_2$) | blame | yes, "error signal" (not used) | step 12 | glossary |
| weigh and add, in a diagram | Σ box | $\Sigma$ | — | — | step 1 (diagram), step 15 (text) | hover |
| table of numbers | table (matrix) | X, W, H, D in code | table | yes, "matrix" | step 23 | glossary (code notation) |
| the blame in the code | e | `e` (code) = $\delta$ | — | — | step 25 | text |
| backprop slopes compared with nudged ones | gradient check | — | — | yes | step 26 | text |
| computer shorthand for tiny numbers | — | `6.8e-12` | — | — | step 26 | text |
| slopes fade in deep sigmoid networks | vanishing gradients | — | fading blame | yes | step 29 | text |
| a ready-made collection of code | library | — | — | yes | step 31 | text |

## Decisions

- **h → t** (research R10): course 2 step 2 calls the nudge size $t$, "a tiny nudge". $h$ means only hidden answers.
- **v → z in course 2 step 7**: the chain "$v = 3u$, then $s = \sigma(v)$" uses $v$, which means the output weights
  from step 13 of course 1 on. The middle value is a score going into σ, so it becomes $z$.
- **e is δ** (research R11): course 2 says once, on step 25, that the code calls the blame `e`.
- **squash, bend, switch**: kept as three words because they are three ideas. "Squash" is what the sigmoid does (into
  0 … 1), "bend" is what any switch does, and "switch" is the everyday word for an activation function.
- **answer and chance**: "answer" is what any neuron outputs; $h$ is a hidden answer; $p$, the answer of the output
  neuron, is called "the chance" everywhere.
- **Standard names mentioned once** so that learners recognise them in other texts: parameter (step 14),
  probability (step 7), derivative (course 1 step 20), partial derivative (course 2 step 3). They are not used
  afterwards.

## Pages to change for consistency

| Course | Step | What |
| --- | --- | --- |
| 2 | 2 | nudge size $h$ → $t$ (text, slider, readout) |
| 2 | 7 | $v$ → $z$ (text, plot labels) |
| 1 | 23 | "to break the symmetry" → plain words |
| 1 | 24 | log-axis tick labels $10^{…}$: one sentence explaining powers of ten |
| 2 | 29, 30 | the same, for their log axes |
| 2 | 26, 28, 29 | e-notation numbers (`6.8e-12`, `2e-11`, `3.8e-06`): one sentence explaining it |
| 1 | 25 | "hygrometer" → "a humidity meter (hygrometer)" |

## For a later feature

Pages that are still too hard after rewording, with what makes them hard (contracts/page-style.md, "Too hard after
rewording").

| Course | Step | What makes it hard |
| --- | --- | --- |
| 1 | 18 | The loss formula brings three new symbols at once ($n$, $i$, $\sum$). The sentence after it explains them in words, and each has a hover explanation, but rule 6 asks for one at a time. Splitting the formula would need a second formula block, which the page has no room for (7.8% free). |
| 2 | 28 | The listing of `deep_slopes` brings about ten new pieces of programming notation at once (`zip`, `[:-1]`, `[-1]`, `[:, 0]`, `[:, None]`, `reversed`, `.insert`, `.sum`, `[k]`, `if`). The text explains every line in words, and each piece has a hover explanation, but rule 6 asks for one at a time. Naming each one in the text would need about twice the room the page has (15% free). |
