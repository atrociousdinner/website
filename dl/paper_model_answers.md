# Deep Learning Paper — Model Answers

**Paper:** `qpaper.png`

**Marks:** Q1 5, Q2 5, Q3 5, Q4 10. Total 25 marks.

These answers use the two supplied decks. Q2 and the momentum part of Q4 add standard
definitions because the decks do not cover them.

---

## Question 1 — Overfitting, underfitting, and capacity (5 marks)

**Answer.**

**Generalisation** is the ability of a model to perform well on unseen data. **Capacity** is
the ability of a model to fit a wide variety of functions.

**Underfitting** occurs when the model is too simple for the data. The training error stays
too high and the model fails to capture the main pattern. It has high bias. The fixes are
more capacity or more features, longer training, or less regularisation.

**Overfitting** occurs when the model fits the training data too closely. The training error
is low but the gap between training and test error is large. It has high variance. The fixes
are more data, regularisation, dropout, and early stopping.

Model capacity moves the model between these states. Low capacity gives underfitting.
Increasing capacity lowers bias and usually lowers training error. Too much capacity raises
variance and can cause overfitting. The right capacity is chosen with validation error, not
test error. More complexity usually lowers bias and raises variance.

A good answer uses the training-error and train-test-gap symptoms, at least two fixes for
each state, and states the bias-variance link.

---

## Question 2 — SVD and PCA (5 marks)

**Answer.**

**Singular Value Decomposition (SVD).** Every real `m × n` matrix `A` can be written as

```text
A = U Σ Vᵀ
```

`U` is `m × m` and orthogonal. `V` is `n × n` and orthogonal. `Σ` is `m × n` and diagonal,
with non-negative singular values `σ1 ≥ σ2 ≥ ... ≥ 0`. The columns of `U` are left singular
vectors. The columns of `V` are right singular vectors. The best rank-`k` approximation of
`A` keeps the first `k` singular values:

```text
A_k = U_k Σ_k V_kᵀ
```

**Principal Component Analysis (PCA).** PCA is an unsupervised linear method for
dimensionality reduction. Center the data by subtracting the mean. PCA finds new orthogonal
directions called principal components. The first component points in the direction of
maximum variance. Each later component captures the largest remaining variance and is
orthogonal to the earlier ones. Projecting the data onto the first `k` components gives a
lower-dimensional representation that keeps as much variance as possible.

**Relation.** PCA can be computed with the SVD of the centered data matrix `X`. If
`X = U Σ Vᵀ`, the columns of `V` are the principal directions. The squared singular values
are proportional to the captured variance. The projection scores are `U Σ` or `X V`. In
short, SVD is a general matrix factorization. PCA is a statistical use of that factorization
on centered data to maximize variance and reduce dimensions.

**Primary applications.**

- SVD in deep learning: low-rank approximation and compression. For example, factorize a
  large weight matrix or embedding table into smaller matrices to reduce parameters.
- PCA in data processing: dimensionality reduction and visualization. For example, reduce
  many features to two components so that the data can be plotted and exploratory noise can
  be reduced.

Other accepted examples: SVD for recommender systems or conditioning, and PCA for
denoising, feature decorrelation, or preprocessing before a classifier.

---

## Question 3 — Numerical multilayer perceptron (5 marks)

**Given.** Inputs `x1 = 0.5`, `x2 = 0.1`. Hidden weights `w11 = 0.2`, `w12 = -0.3`,
`w21 = 0.4`, `w22 = 0.1`. Output weights `v1 = 0.5`, `v2 = -0.2`. All biases are zero. Every
neuron uses `σ(z) = 1 / (1 + e^(-z))`.

**Notation.** The paper defines `w_ij` as the weight from input unit `i` to hidden neuron
`j`. Hidden neuron 1 uses the weights from both inputs to hidden unit 1: `w11` for input 1
and `w21` for input 2. Hidden neuron 2 uses `w12` and `w22`.

**Step 1 — Hidden neuron 1.**

```text
z_h1 = w11 x1 + w21 x2
     = 0.2(0.5) + 0.4(0.1)
     = 0.10 + 0.04
     = 0.14

a_h1 = σ(0.14)
     = 1 / (1 + e^(-0.14))
     = 0.5349
```

**Step 2 — Hidden neuron 2.**

```text
z_h2 = w12 x1 + w22 x2
     = -0.3(0.5) + 0.1(0.1)
     = -0.15 + 0.01
     = -0.14

a_h2 = σ(-0.14)
     = 1 / (1 + e^(0.14))
     = 0.4651
```

**Step 3 — Output neuron pre-activation.**

```text
z_out = v1 a_h1 + v2 a_h2
      = 0.5(0.5349) + (-0.2)(0.4651)
      = 0.26745 - 0.09302
      = 0.1744
```

**Step 4 — Final output.**

```text
y = σ(z_out)
  = σ(0.1744)
  = 1 / (1 + e^(-0.1744))
  = 0.5435
```

**Final answer:** `z_h1 = 0.14`, `a_h1 = 0.5349`, `z_h2 = -0.14`, `a_h2 = 0.4651`,
`z_out = 0.1744`, and `y ≈ 0.5435`.

**Mark allocation guide:** hidden pre-activations 1 mark, hidden activations 1 mark,
output pre-activation 1 mark, output activation 1 mark, correct notation and final answer
1 mark.

---

## Question 4(a) — The chain rule in backpropagation (5 marks)

**Answer.**

Backpropagation computes the gradient of the loss with respect to every weight. It applies
the **chain rule** from the loss backward through the network. It also reuses intermediate
results from the forward pass.

For a composition, the chain rule states:

```text
If y = g(z) and z = f(x), then dy/dx = (dy/dz)(dz/dx).
```

For a sigmoid neuron with pre-activation `z = wx + b`, output `ŷ = σ(z)`, and loss `L`:

```text
dL/dw = (dL/dŷ)(dŷ/dz)(dz/dw)
```

Each factor is a local derivative. The first factor is the loss sensitivity. The second is
the activation derivative `σ(z)(1 - σ(z))`. The third is the input `x`. In a deep network,
the chain continues through every layer. When several paths reach the same weight, the chain
rule adds their contributions. The two-hidden-unit formula in the deck shows this sum of
paths.

**Why it is essential for deep networks.** A deep network is a long composition of
functions. The loss depends on early weights through many intermediate layers. The chain
rule breaks that long dependence into local derivatives. Each layer can pass an error signal
backward to the layer before it. Backpropagation computes all parameter gradients in one
backward sweep, with cost comparable to one forward pass. Without the chain rule and this
reuse, computing gradients separately for millions of parameters would be far too slow.
Deep networks could not be trained efficiently with gradient descent.

---

## Question 4(b) — Gradient descent, learning rate, and momentum (5 marks)

**Answer.**

**Gradient descent.** We want to minimize a loss function `J(θ)` over the parameters `θ`.
Start by initializing the parameters randomly. Repeat these steps:

1. Predict the output with the current parameters.
2. Compute the loss `J(θ)`.
3. Compute the gradient `∇J(θ)`.
4. Update the parameters in the direction opposite the gradient:
   `θ := θ - α ∇J(θ)`.
5. Stop when the gradient is near zero, after a fixed number of iterations, or when
   validation loss stops falling.

The gradient points toward the steepest increase of the loss. A step against it lowers the
loss. Batch gradient descent uses all examples per update. Stochastic gradient descent uses
one random example. Mini-batch descent uses a small batch such as 32 or 64 examples. Batch
descent is smooth but slow. SGD is fast and noisy. Mini-batch is the usual balance and fits
GPU hardware.

**Learning rate `α`.** The learning rate is the step size. A suitable rate makes steady
progress. If it is too small, training is slow and may stall. If it is too large, each step
overshoots the minimum and the loss can oscillate or diverge. With a suitable learning rate,
batch descent reaches the global minimum of a convex cost. Non-convex losses can still have
local minima and saddle points.

**Momentum.** Momentum adds a running average of past gradients. One common form is:

```text
v_t = β v_(t-1) + α ∇J(θ_(t-1))
θ_t = θ_(t-1) - v_t
```

Here `β` is the momentum coefficient, often around 0.9. Momentum smooths noisy updates. It
dampens back-and-forth oscillation in steep valleys and speeds progress along a consistent
direction. It also helps the optimizer move through flat regions and past shallow local
minima or saddle points. It does not guarantee the global minimum, but it improves
convergence speed and stability on many deep networks.
