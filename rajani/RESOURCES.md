# COMP 472 Resources

## Knowledge

- [Book: *Artificial Intelligence: A Modern Approach* — Russell and Norvig](https://aima.cs.berkeley.edu/)
  The standard reference for the whole course. Use for: intelligent agents (§2), problem
  solving and search (§3), local search (§4), adversarial search (§5), and propositional logic
  and model checking (§7). The supplied Rajani slides follow this book closely.
- [Berkeley CS 188: Artificial Intelligence](https://inst.eecs.berkeley.edu/~cs188/)
  Free lecture notes, slides, and visual explanations for search, agents, MDPs, and logic.
  Use for: a second explanation of BFS, DFS, A*, minimax, and propositional entailment.
- [MIT OpenCourseWare 6.034: Artificial Intelligence](https://ocw.mit.edu/courses/6-034-artificial-intelligence-fall-2010/)
  Full lecture videos and notes. Use for: search intuition, game trees, and logic basics.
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

- The slide questions inside `lessons/0001` to `0009`. Each lesson includes worked answers.
- The self-marking quizzes in each lesson. Try the question before reading the feedback.
- `one_day_study_plan.md` for full model answers to the photographed paper.
- `reference/cheatsheet.html` for closed-book recall practice.
- AIMA exercises for Chapter 3 search and Chapter 7 propositional logic.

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
- Neither chapter covers propositional logic. Lesson 09 supplies the missing material for
  Question 4.
- Chapter 2 ends at alpha-beta pruning. There is no separate conclusion slide.
- The supplied chapters do not cover first-order logic resolution, probabilistic reasoning,
  or machine learning. These topics are outside this one-day paper scope.
