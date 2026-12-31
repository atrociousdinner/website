# Mission: Deep Learning — one-day revision from two slide decks

## Why

The user prepares for a Deep Learning paper with four compulsory questions and 25 marks.
The supplied decks cover applied math and machine learning basics, then neural networks and
backpropagation. The paper also asks for SVD and PCA, which the decks mention only as names.
The paper asks for momentum, which the decks do not cover.

The immediate goal is to cover both decks and answer all four paper questions with clear
working and exam-ready wording. The deeper goal is to understand the math and training ideas
well enough to use them in later deep-learning courses.

## Success looks like

- Describe scalars, vectors, matrices, tensors, transpose, matrix product, and Hadamard
  product, and compute a small matrix product.
- Compute a softmax from scores, and apply the binomial and Poisson formulas to small
  examples.
- Compute joint, marginal, and conditional probabilities from a count table.
- Write the sigmoid and softplus formulas, their ranges, and their derivatives, and evaluate
  both at a point.
- Explain gradient descent, the squared-error update rule, and batch, SGD, and mini-batch
  descent.
- Explain capacity, overfitting, underfitting, bias, variance, and a train/validation/test
  split.
- Define SVD and PCA, state their relation, and give one main application for each.
- Trace a perceptron for AND, OR, and XOR, and run the perceptron learning rule on a small
  table.
- Count parameters in a feed-forward network and choose activation functions for common
  tasks.
- Run a forward pass and one backward pass for a sigmoid unit by hand.
- Explain the chain rule in backpropagation and the roles of learning rate and momentum.
- Answer all four paper questions closed book within the time limit.

## Constraints

- **One day.** The plan uses four focused passes, one mixed practice set, and one timed
  paper attempt.
- The primary sources are the two instructor PDFs in this folder and the photographed paper
  `qpaper.png`.
- The decks are sparse in places. Worked numerical examples must show every intermediate
  step. Math formulas that appear only as images must be stated in text.
- SVD, PCA, and momentum are missing from the decks. Lesson 06 and Lesson 13 use standard
  deep-learning references for those parts. Label these as supplements.
- The user wants plain language first and technical terms second.
- All material must print well on paper. Lessons and the reference sheet use a
  printer-friendly layout.

## Out of scope

- Full proofs of the SVD and PCA theorems. Understand the factorization, the variance goal,
  and the applications.
- Optimizers beyond gradient descent and momentum, such as Adam, RMSProp, and AdamW.
- Convolutional networks, recurrent networks, attention, and transformers.
- Detailed regularisation derivations. Know the listed fixes and their purpose.
- Advanced numerical linear algebra, such as iterative SVD algorithms.
