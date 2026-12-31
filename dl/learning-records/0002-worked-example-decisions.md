# Worked-example decisions and exact values

Every worked example in the lessons keeps the deck's numbers and rounding. This record lists
the non-obvious cases so later revisions do not drift.

- Matrix multiplication has two examples in the deck. The first uses a `2 × 3` matrix and a
  `3 × 2` matrix with entries `7,8`, `9,10`, `11,12`, giving `[[58,64],[139,154]]`. The second
  uses `[[1,2,3],[4,5,6]]` and `[[10,11],[20,21],[30,31]]`, giving `[[140,146],[320,335]]`.
  Lesson 01 shows both and labels the second matrix clearly.
- Softmax scores `bad = 3`, `good = 2`, `rotten = 1` give exponentials `20.086`, `7.389`,
  and `2.718`. The sum is `30.193`. Probabilities are `66.5%`, `24.5%`, and `9.0%`.
- The binomial example with `n = 5`, `k = 3`, `p = 0.5` gives `10 × 0.125 × 0.25 = 0.3125`.
  The grammar model uses `p = 0.55`, `n = 10`, and its mode is `k = 6` at about `24%`.
- The Poisson shop example uses `λ = 3`, `k = 2` and gives `0.2240`. The grammar error
  example uses `λ = 2`, `k = 0` and gives `0.135`.
- The conditional table gives `P(apple) = 0.65` and
  `P(are | apples) = 0.25 / 0.35 = 0.714`. The numerator and denominator come from the
  `apples` row.
- The sigmoid value at `x = 2.5` is `0.924` after rounding. The softplus value is `2.579`.
  The threshold rule flags the token because `0.924 > 0.5`.
- The target-0.95 backward example starts at `w = 0.5`, `b = 1`, `η = 0.1`. The gradient for
  both weights is `-0.019751`. The new values are `w = 0.501975`, `b = 1.001975`. The new
  output is `0.81816` and the new loss is `0.008690`.
- The target-0 example starts at `w = 0.5`, `b = 0`, `η = 0.1`. Iteration 1 gives
  `ŷ = 0.6225`, `L = 0.1937`, gradient `0.1463`, `w = 0.4854`, `b = -0.0146`. Iteration 2
  gives `ŷ = 0.6156`, `L = 0.1895`, gradient `0.1457`, `w = 0.4708`, `b = -0.0292`.
- The paper Q3 answer follows the paper's index convention `w_ij = input i to hidden j`.
  Hidden neuron 1 uses `w11` and `w21`. The lessons work with four-decimal intermediate
  activations: `a_h1 = 0.5349`, `a_h2 = 0.4651`, `z_out = 0.1744`, and `y = 0.5435`.
  Lesson 12 states the convention before computing.
