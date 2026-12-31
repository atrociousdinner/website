# Notes

## The user

- Preparing for a Deep Learning paper. The paper has four compulsory questions and 25 marks.
- Wants to cover both supplied decks, not only the photographed questions.
- Wants plain-language explanations, worked examples, and printable revision material.
- Uses the `rajani/` workspace as the model for lesson structure, index, and study-plan style.
- Wants the workspace hosted on the same website under `/dl`.

## Preferences

- **Plain words first, jargon second.** Define a term before using it.
- **Show the working.** Marks sit in intermediate values, formulas, and short explanations.
- **Print matters.** The cheat sheet and lessons must survive a black-and-white printer.
- **Attempt before reading the answer.** Every lesson has practice and a recall box.
- **Short sentences.** Use one idea per sentence and active voice.

## Teaching decisions

- Lessons 01 to 05 follow Chapter 1. Lesson 01 covers slides 1 to 7, Lesson 02 covers 8 to
  14, Lesson 03 covers 15 to 17, Lesson 04 covers 18 to 24, and Lesson 05 covers 25 to 31.
- Lesson 06 covers SVD and PCA for paper Q2. The decks name PCA on slide 30 but give no
  definition of SVD or PCA. This lesson is a standard-reference supplement.
- Lessons 07 to 11 follow Chapter 2. Lesson 07 covers slides 1 to 15, Lesson 08 covers the
  perceptron learning and XOR examples on slides 12 to 20, Lesson 09 covers slides 21 to 25,
  Lesson 10 covers slides 26 to 31, and Lesson 11 covers slides 32 to 34.
- Lesson 12 works paper Q3 in full. The paper defines `w_ij` as the weight from input unit
  `i` to hidden neuron `j`. Hidden neuron 1 therefore uses `w11` and `w21`, not `w11` and
  `w12`. The lesson uses that stated order.
- Lesson 13 is the exam answer hub for Q1, Q2, and Q4. It also adds momentum for Q4(b), which
  the decks do not cover.
- Lesson 14 is a mixed practice set and a final recall sheet for all four questions.
- Formulas are rewritten in text because some slide formulas are images. Every numerical
  slide example keeps its rounding so students can check the steps.
- Source labels appear only in lesson eyebrows. Lesson prose avoids phrases such as "the
  slide says".

## What exists

| Path | What it is |
| --- | --- |
| `STUDY_PLAN.md` | One-day plan, slide map, checkpoints, and priority rules. |
| `paper_model_answers.md` | Full model answers for all four questions on `qpaper.png`. |
| `index.html` | Landing page with paper map, lesson links, and study plan. |
| `lessons/0001.html` | Linear algebra: scalars, vectors, matrices, tensors, operations. |
| `lessons/0002.html` | Probability, softmax, binomial, and Poisson. |
| `lessons/0003.html` | Joint, marginal, and conditional probability with count tables. |
| `lessons/0004.html` | Sigmoid, softplus, logit, gradient descent, batch methods. |
| `lessons/0005.html` | Capacity, overfitting, underfitting, validation, bias-variance. |
| `lessons/0006.html` | SVD and PCA for paper Q2. |
| `lessons/0007.html` | AI, ML, DL, history, neuron, perceptron, AND/OR gates. |
| `lessons/0008.html` | Perceptron learning, XOR, and hidden layers. |
| `lessons/0009.html` | Feed-forward networks, parameters, activation functions. |
| `lessons/0010.html` | Gradient-based learning and worked forward/backward examples. |
| `lessons/0011.html` | Backpropagation and differentiation methods. |
| `lessons/0012.html` | Paper Q3: numerical MLP worked answer. |
| `lessons/0013.html` | Paper Q1, Q2, and Q4 model answers, including momentum. |
| `lessons/0014.html` | Mixed practice set and final recall. |
| `reference/cheatsheet.html` | One-page-per-topic revision sheet. |
| `learning-records/0001-paper-scope-and-gaps.md` | Paper scope, missing slide topics, and index convention. |
| `learning-records/0002-worked-example-decisions.md` | Exact formula and rounding decisions for worked examples. |

## Hosting

- The published copy sits at `../redemption_perhaps/my_website/dl/`.
- Sync with `rsync -a --delete` from `study/dl/` to that folder.
- Root `_headers` should add a no-cache rule for `/dl/*`.
