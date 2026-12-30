# COMP 472 Resources

## Knowledge

- [Book: *Artificial Intelligence: A Modern Approach* — Russell and Norvig](https://aima.cs.berkeley.edu/)
  The standard reference for the whole course. Use for: intelligent agents (§2), problem
  solving and search (§3), local search (§4), adversarial search (§5), propositional logic
  (§7), and first-order logic (§8). The supplied Rajani slides follow this book closely,
  including Chapter 3’s Wumpus world, model checking, resolution, and quantifier examples.
- [Berkeley CS 188: Artificial Intelligence](https://inst.eecs.berkeley.edu/~cs188/)
  Free lecture notes, slides, and visual explanations for search, agents, MDPs, and logic.
  Use for: a second explanation of BFS, DFS, A*, minimax, propositional inference, and
  first-order logic.
- [MIT OpenCourseWare 6.034: Artificial Intelligence](https://ocw.mit.edu/courses/6-034-artificial-intelligence-fall-2010/)
  Full lecture videos and notes. Use for: search intuition, game trees, and logic basics.
- [Wikipedia: Resolution (logic)](https://en.wikipedia.org/wiki/Resolution_(logic))
  Resolution rule, CNF, refutation proofs, and soundness. Use for: Lesson 14.
- [Wikipedia: Horn clause](https://en.wikipedia.org/wiki/Horn_clause)
  Definite clauses, goal clauses, and Horn satisfiability. Use for: Lesson 14.
- [Wikipedia: Forward chaining](https://en.wikipedia.org/wiki/Forward_chaining) and
  [Backward chaining](https://en.wikipedia.org/wiki/Backward_chaining)
  Short overviews of data-driven and goal-directed inference. Use for: Lesson 14.
- [Wikipedia: First-order logic](https://en.wikipedia.org/wiki/First-order_logic)
  Syntax, quantifiers, semantics, and quantifier negation laws. Use for: Lesson 16.
- [Wikipedia: A* search algorithm](https://en.wikipedia.org/wiki/A*_search_algorithm)
  Clear statement of f(n) = g(n) + h(n), admissibility, consistency, and the optimality proof.
  Use for: Question 3 and the graph-search caveat.
- [Wikipedia: Admissible heuristic](https://en.wikipedia.org/wiki/Admissible_heuristic)
  Short reference for admissibility and consistency. Use for: checking that h(goal) = 0.
- [Wikipedia: Minimax](https://en.wikipedia.org/wiki/Minimax)
  Clean definition of minimax value and the MAX/MIN alternation. Use for: Lesson 08.
- [Wikipedia: Alpha-beta pruning](https://en.wikipedia.org/wiki/Alpha%E2%80%93beta_pruning)
  Explains alpha, beta, cutoffs, and move ordering. Use for: pruning examples.
- [Wikipedia: Hill climbing](https://en.wikipedia.org/wiki/Hill_climbing)
  Overview of local maxima, plateaus, ridges, and random restarts. Use for: Lesson 07.
- [Wikipedia: Propositional calculus](https://en.wikipedia.org/wiki/Propositional_calculus)
  Definitions of model, validity, satisfiability, and entailment. Use for: Lesson 09.
- [Wikipedia: Model checking](https://en.wikipedia.org/wiki/Model_checking)
  Broad overview of model checking. Use for: the truth-table view of entailment.

## Practice

- The practice questions inside `lessons/0001` to `0018`. Each lesson includes worked answers.
- The self-marking quizzes in each lesson. Try the question before reading the feedback.
- `one_day_study_plan.md` for full model answers to the photographed paper.
- `reference/cheatsheet.html` for closed-book recall practice.
- Chapter 3 exercise set in `lessons/0015.html`.
- First internal exam answers in `lessons/0017.html`.
- Propositional logic puzzle practice in `lessons/0018.html`. The source set is
  `propositional_logic_practice(1).md`.
- AIMA exercises for Chapter 3 search, Chapter 7 propositional logic, and Chapter 8 first-order logic.

## Wisdom (Communities)

- [Computer Science Stack Exchange](https://cs.stackexchange.com/)
  Good for checking proofs and definitions. Search first. Most standard questions are already
  answered.
- [Artificial Intelligence Stack Exchange](https://ai.stackexchange.com/)
  Useful for conceptual questions about agents and search. Read-only is fine.
- In person: the instructor's office and the KU CS notice board. Ask which topics the paper
  will cover if the exact scope is unclear.

## Gaps

- No official marking scheme or model answers were available. The answers come from the
  slides and standard AI textbooks.
- Chapter 2 lists A* but does not teach it. Lesson 06 supplies the missing definition,
  theorem, and proof.
- Chapter 3 has class-notes placeholders for resolution and chaining, exercises, and
  first-order logic. Lessons 14, 15, and 16 fill those notes.
- Chapter 3 scope stops at slide 57. Slides 58–100 cover first-order terms,
  interpretations, unification, and first-order resolution.
- The two first internal exam Markdown files lost the lower labels of the BFS/DFS trees.
  Lesson 17 gives the traversal method and an illustrative tree. A clear photo or edge list
  is needed for the exact original sequences.
- Chapter 2 ends at alpha-beta pruning. There is no separate conclusion slide.
- The supplied chapters do not cover probabilistic reasoning or machine learning. These
  topics are outside the current scope.
