# Paper scope and missing slide topics

The photographed Deep Learning paper has four compulsory questions worth 25 marks total.
Q1 asks for overfitting, underfitting, and the effect of model capacity. Q2 asks for SVD,
PCA, and their relation. Q3 is a numerical forward pass through a two-hidden-unit sigmoid
network. Q4 asks for the chain rule in backpropagation and for gradient descent, learning
rate, and momentum.

The supplied Chapter 1 deck covers probability, linear algebra, common functions, gradient
descent, capacity, overfitting, and bias-variance. Chapter 2 covers perceptrons, XOR,
feed-forward networks, activation functions, forward and backward passes, and
backpropagation.

Two paper topics are weak or absent in the decks:

- SVD is absent. PCA appears only as a named unsupervised method on slide 30. Lesson 06
  adds standard definitions, the relation between PCA and SVD, and one application for each.
- Momentum is absent. The decks cover gradient descent and the learning rate, and mention
  local minima and saddle points. Lesson 13 adds the momentum update and its purpose.

The paper defines `w_ij` as the weight from input unit `i` to hidden neuron `j`. This makes
hidden neuron 1 use `w11` and `w21`. Hidden neuron 2 uses `w12` and `w22`. Applying the rule
gives `z1 = 0.14`, `z2 = -0.14`, `a1 = 0.5349`, `a2 = 0.4651`, `z_out = 0.1744`, and
`y = 0.5435`.

If a reader instead treats `w_ij` as hidden `i` from input `j`, the hidden values swap. That
reading gives `y = 0.5370`. The paper states the index order explicitly, so Lesson 12 uses
`0.5435` and shows the index order in the working.

The decks contain several slides marked “Added (not fully in handout)”. These cover linear
perceptrons, architecture design, cross-entropy loss, leaky ReLU, and other differentiation
methods. They remain in scope because the deck includes them.
