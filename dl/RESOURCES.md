# Deep Learning Resources

## Knowledge

- [Goodfellow, Bengio, and Courville — *Deep Learning*](https://www.deeplearningbook.org/)
  The standard textbook for this course. Use for: linear algebra (Part I), probability and
  information theory (Part I), machine learning basics (Part II), feed-forward networks and
  backpropagation (Part II), and optimization (Part II). The decks follow this book's
  sequence.
- [Dive into Deep Learning](https://d2l.ai/)
  Free interactive book with runnable examples. Use for: matrix multiplication, softmax,
  multilayer perceptrons, backpropagation, and gradient descent.
- [Michael Nielsen — *Neural Networks and Deep Learning*](http://neuralnetworksanddeeplearning.com/)
  Clear chapters on the perceptron, sigmoid units, XOR, and backpropagation. Use for:
  Lessons 07, 08, and 11.
- [3Blue1Brown — Neural Networks series](https://www.3blue1brown.com/topics/neural-networks)
  Visual explanations of neurons, gradient descent, and backpropagation. Use for: Lesson 10
  and Lesson 11 intuition.
- [Stanford CS231n — Optimization notes](https://cs231n.github.io/optimization-1/)
  Gradient descent, learning rate, momentum, and update rules. Use for: Lesson 04 and
  Lesson 13.
- [scikit-learn — PCA user guide](https://scikit-learn.org/stable/modules/decomposition.html#pca)
  PCA, singular values, projection, and explained variance. Use for: Lesson 06.
- [scikit-learn — Truncated SVD](https://scikit-learn.org/stable/modules/decomposition.html#truncated-svd)
  Low-rank approximation on sparse data. Use for: Lesson 06.
- [Wikipedia — Singular value decomposition](https://en.wikipedia.org/wiki/Singular_value_decomposition)
  Definition, shapes, rank-k approximation, and applications. Use for: Lesson 06.
- [Wikipedia — Principal component analysis](https://en.wikipedia.org/wiki/Principal_component_analysis)
  Centering, variance maximization, covariance eigenproblem, and relation to SVD. Use for:
  Lesson 06.
- [Wikipedia — Stochastic gradient descent](https://en.wikipedia.org/wiki/Stochastic_gradient_descent)
  Batch, stochastic, and mini-batch updates, learning rate, and momentum. Use for: Lesson 04
  and Lesson 13.
- [Wikipedia — Backpropagation](https://en.wikipedia.org/wiki/Backpropagation)
  Chain rule derivation and computation graph view. Use for: Lesson 11.
- [Khan Academy — Conditional probability](https://www.khanacademy.org/math/statistics-probability/probability-library/conditional-probability-independence)
  Joint, marginal, and conditional probability with tables. Use for: Lesson 03.

## Practice

- The practice questions inside `lessons/0001` to `0014`. Each lesson includes worked answers.
- The self-marking quizzes in each lesson. Try the question before reading the feedback.
- `paper_model_answers.md` for full model answers to all four paper questions.
- `reference/cheatsheet.html` for closed-book recall practice.
- Recompute every slide example from scratch. The numbers are the fastest check of whether a
  formula is clear.

## Wisdom (Communities)

- [Cross Validated](https://stats.stackexchange.com/)
  Good for checking statistical and probability questions. Search before posting.
- [AI Stack Exchange](https://ai.stackexchange.com/)
  Useful for conceptual questions about neural networks, backpropagation, and optimization.
- [PyTorch forums](https://discuss.pytorch.org/) and [TensorFlow forum](https://discuss.tensorflow.org/)
  Useful when implementing a network and checking tensor shapes or gradients.
- In person: the instructor's office hours. Ask which slide examples are examinable if the
  scope is unclear.

## Gaps

- SVD and PCA appear only as names in the decks. Lesson 06 supplies definitions, the relation
  between them, and applications from standard references.
- Momentum is absent from the decks. Lesson 13 supplies the momentum update and its purpose
  from standard references.
- Paper Q3 uses the notation `w_ij` for the weight from input unit `i` to hidden neuron `j`.
  The worked answer follows the stated convention. A transposed reading changes the result.
- The decks give formulas mainly as images. Lessons 01 to 11 restate every needed formula
  in text.
- No official marking scheme is available. The model answers use standard definitions and
  the given mark allocations.
