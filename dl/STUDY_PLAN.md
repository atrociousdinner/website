# Deep Learning — One-Day Study Plan

**Course:** Deep Learning

**Paper:** Four compulsory questions, 25 marks

**Sources:** `chapter1_math_ml_basics_slides-1.pdf` (31 slides),
`chapter2_neural_network_slides-2.pdf` (34 slides), and `qpaper.png`

**Companion files:** `index.html` is the landing page. `lessons/` holds the fourteen
lessons. `reference/cheatsheet.html` is the quick revision sheet.
`paper_model_answers.md` holds full model answers for the paper.

## 1. What the paper tells us

| Question | Marks | What it asks | Main lesson |
|---|---:|---|---|
| 1 | 5 | Explain overfitting and underfitting. Explain how model capacity influences both states. | 05, 13 |
| 2 | 5 | Define SVD and PCA. Explain their relation and one primary application for each. | 06, 13 |
| 3 | 5 | Compute the output of a two-input, two-hidden-unit, one-output sigmoid network. Show every intermediate value. | 09, 12 |
| 4(a) | 5 | Explain the chain rule in backpropagation and why it is essential for deep networks. | 11, 13 |
| 4(b) | 5 | Explain gradient descent, the learning rate, and momentum. | 04, 10, 13 |

Question 1 comes from Chapter 1 slides 25 to 28. Question 2 is mostly outside the decks:
PCA appears only as a name on slide 30. Question 3 uses the forward pass in Chapter 2. Question
4(a) uses Chapter 2 slides 28 to 34. Question 4(b) uses Chapter 1 slides 21 to 24 and Chapter
2 slides 26 to 27, with momentum added as a supplement.

## 2. Full slide map

### Chapter 1 — Applied Math and Machine Learning Basics

| Slides | Topic | Priority | Lesson |
|---|---|---|---|
| 1–7 | Why linear algebra, scalars, vectors, matrices, tensors, matrix operations, matrix multiplication, sentence matrix | High | 01 |
| 8–14 | Probability, random variables, PMF, PDF, softmax, Bernoulli, Binomial, Poisson | High | 02 |
| 15–17 | Joint, marginal, conditional probability, word/POS counts, fruit or company table | High | 03 |
| 18–24 | Sigmoid, softplus, logit, derivative identities, gradient descent, update derivation, batch/SGD/mini-batch | High | 04 |
| 25–31 | Capacity, overfitting, underfitting, hyperparameters, validation, bias and variance, supervised and unsupervised learning | High | 05 |
| Not in deck | SVD, PCA definitions and relation | High for Q2 | 06 |

### Chapter 2 — The Neural Network

| Slides | Topic | Priority | Lesson |
|---|---|---|---|
| 1–11 | AI, ML, DL, history, neuron, perceptron, bias, AND gate, OR gate | High | 07 |
| 12–20 | Linear perceptrons, concert example, perceptron learning, AND training epochs, XOR, hidden layer solution | High | 08 |
| 21–25 | Feed-forward networks, parameter count, activation functions, architecture design | High | 09 |
| 26–31 | Gradient-based learning, forward pass, backward pass, target 0.95 example, target 0 example | High | 10 |
| 32–34 | Backpropagation chain rule, two hidden units, other differentiation methods | High | 11 |

### Paper lesson map

| Lesson | Focus | Paper link |
|---|---|---|
| 12 | Numerical MLP forward pass | Q3, 5 marks |
| 13 | Written model answers for Q1, Q2, and Q4 | Q1, Q2, Q4, 20 marks |
| 14 | Mixed practice and final recall | All questions |

## 3. One-day schedule

Each pass lasts about 90 minutes. Take a real break between passes. A pass is complete when
you can write its checkpoint from memory, not when you reach the last page.

| Time | Pass | Study | Checkpoint |
|---|---|---|---|
| 08:00–08:30 | Diagnostic | Read the paper. Write short answer skeletons for Q1–Q4 from memory. | List your gaps on one page |
| 08:30–10:00 | 1 — Q3 numerical and networks | Lessons 07, 08, 09, 12 | Trace a perceptron, run a sigmoid forward pass, count parameters |
| 10:00–10:15 | Break | Rest. | |
| 10:15–11:45 | 2 — Chapter 1 math and Q2 | Lessons 01, 02, 03, 06 | Matrix product, softmax, conditional probability, SVD/PCA relation |
| 11:45–12:30 | Lunch | Rest. | |
| 12:30–14:00 | 3 — Optimisation and Q4 | Lessons 04, 10, 11, 13 | Chain rule, update rule, learning rate, momentum, one backward pass |
| 14:00–14:15 | Break | Rest. | |
| 14:15–15:45 | 4 — Generalisation and mixed practice | Lessons 05 and 14. Reread the Q1 answer. | Overfitting/underfitting table and capacity answer |
| 15:45–16:00 | Break | Rest. | |
| 16:00–17:15 | Timed paper | Answer Q1–Q4 closed book from `qpaper.png`. | Full answer script |
| 17:15–17:45 | Mark and recall | Compare with `paper_model_answers.md`. Rewrite weak answers once. | Corrected script and one-page recall sheet |

### If the day starts late

Use the same order and shorten each pass. Keep these tasks:

1. Draw and compute a sigmoid forward pass for Q3.
2. Write the four definitions for Q1 and Q2.
3. Write the chain rule answer and the gradient descent answer for Q4.
4. Do one timed attempt at the paper.

Skip history dates, the fruit/company table, and extra differentiation methods on the first
pass. Return to them after all four paper questions are secure.

## 4. Pass checkpoints

Write each checkpoint on blank paper before opening any notes.

### Pass 1 — Networks and the numerical question

- Define scalar, vector, matrix, and tensor with one example of each.
- Compute `z = Σ w_i x_i + b` for a perceptron and apply the threshold rule.
- Write the sigmoid formula and compute `σ(z)` for a small `z`.
- Draw a 2–2–1 network and name the weights and biases.
- Explain why one line cannot solve XOR and how a hidden layer solves it.
- Count the parameters in a 3–4–4–1 network: 41.
- Run the paper Q3 forward pass and state `h1`, `h2`, and `y`.

### Pass 2 — Applied math and Q2

- Compute a matrix product and a transpose.
- Compute softmax from three scores.
- Apply the binomial and Poisson formulas.
- Read joint, marginal, and conditional probabilities from a table.
- State the SVD formula `A = UΣVᵀ` and the shapes of the factors.
- Define PCA as variance-maximizing projection and relate it to SVD of centered data.
- Give one primary application for SVD and one for PCA.

### Pass 3 — Optimisation and Q4

- Write the general gradient descent step.
- Derive the single-example squared-error update.
- Compute one forward and backward pass for a sigmoid unit.
- Explain the chain rule and why backpropagation reuses intermediate results.
- Explain learning rate too large and too small.
- Write the momentum update and its benefit.
- List batch, SGD, and mini-batch trade-offs.

### Pass 4 — Generalisation and final recall

- Define generalisation and capacity.
- Compare underfitting and overfitting: cause, symptom, fixes.
- Explain the bias-variance trade-off and the validation split.
- List the supervised and unsupervised examples from the deck.
- Answer all four paper questions without notes.

## 5. Priority rules

1. Q3 is guaranteed arithmetic practice. Learn the forward pass first.
2. Q1, Q2, and Q4 are short theory answers. Each needs a clear definition, one explanation,
   and one example or application.
3. Q2 is not fully in the decks. Lesson 06 is required for full marks.
4. Momentum is not in the decks. Learn the update rule and two benefits.
5. History dates and differentiation-method details are low priority for this paper.
