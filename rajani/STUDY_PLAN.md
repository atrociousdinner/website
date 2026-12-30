# COMP 472 — One-Day Study Plan from the Rajani Chapters

**Course:** COMP 472, Department of Computer Science and Engineering, Kathmandu University

**Paper:** 20 marks, 60 minutes, four compulsory questions

**Sources:** `Chapter 1_ Introduction.pdf` (92 pages), `Chapter 2_ Problem Solving.pdf` (142 pages), `Chapter 3_ Knowledge and Reasoning.pdf` (100 slides, current scope slides 1–57), `qpaper.png`, and `first_internal_exam_page_1.md` plus `first_internal_exam_page_2.md`

**Companion files:** `index.html` is the printable landing page. `lessons/` holds the seventeen topic lessons. `reference/cheatsheet.html` is the one-line-per-procedure revision sheet. `one_day_study_plan.md` holds full model answers for the photographed paper. Lesson 17 holds the first internal exam answers.

## 1. What the paper tells us

| Question | Marks | What it asks | Source |
|---|---:|---|---|
| 1 | 1 + 6 | Define agent. Explain the kinds of agent program. | Chapter 1, pages 49–91 |
| 2 | 1 + 6 | Define a search problem. Compare DFS and BFS with an example. | Chapter 2, pages 4–78 |
| 3 | 3 | State and prove A* optimality with an admissible heuristic. | Not in the supplied PDFs |
| 4 | 3 | Explain entailment, validity, satisfiability, and model checking. | Not in the supplied PDFs |

The paper has two long chapter questions and two short theory questions. Questions 1 and 2 come straight from the Rajani chapters. Questions 3 and 4 are standard artificial-intelligence material from outside the supplied chapters.

Chapter 2 lists A* in its contents and names it as a special case of best-first search. The PDF has no A* section, no admissibility definition, and no proof. It ends after alpha-beta pruning. Chapter 1 has no logic or model-checking material. Use `lessons/0006.html` and `lessons/0009.html` for those two gaps.

## 2. Full chapter map

### Chapter 1 — Introduction

| Pages | Topic | Priority | Lesson |
|---|---|---|---|
| 3–15 | Intelligence, four definitions of AI, Turing test, rational agent | Low to medium | 01 |
| 16–23 | History of AI | Low | 01 |
| 24–40 | Foundations: philosophy, mathematics, economics, neuroscience, psychology, engineering, control theory, linguistics | Low | 01 |
| 41–48 | AI techniques, domains, applications | Low | 01 |
| 49–61 | Agents, environments, percepts, agent function and program, performance, rationality, autonomy | High | 02 |
| 62–67 | PEAS descriptions | High | 02 |
| 68–81 | Task environment properties | Medium to high | 02 |
| 82–91 | Simple reflex, model-based, goal-based, utility-based, and learning agents | High | 03 |

### Chapter 2 — Problem Solving

| Pages | Topic | Priority | Lesson |
|---|---|---|---|
| 3–8 | Problem-solving agents and the four-phase process | High | 04 |
| 9–18 | Search problem components, Romania, vacuum world, 8-puzzle, 8-queens | High | 04 |
| 19–27 | Search trees, frontier, data structures, complexity measures | High | 04 |
| 28–40 | Breadth-first search | High | 05 |
| 41–48 | Uniform-cost search | Medium | 05 |
| 49–57 | Depth-first search | High | 05 |
| 58–65 | Backtracking and depth-limited search | Medium | 05 |
| 66–78 | Iterative deepening search and comparison table | Medium | 05 |
| 79–85 | Informed search, best-first search, greedy search, heuristic idea | High | 06 |
| 86–110 | Hill climbing, simulated annealing, local beam, genetic algorithms | Medium | 07 |
| 112–131 | Two-player zero-sum games, game trees, minimax | Medium | 08 |
| 132–142 | Alpha-beta pruning | Medium | 08 |
| Not in PDF | A* algorithm, admissibility, optimality proof | High for Q3 | 06 |
| Not in PDF | Propositional entailment, validity, satisfiability, model checking | High for Q4 | 09 |

### Chapter 3 — Knowledge and Reasoning

Current scope: slides 1–57. Slide 57 is the First-Order Logic opener. Slides 50, 56, and 57
point to class notes. Lessons 14, 15, and 16 fill those notes.

| Slides | Topic | Priority | Lesson |
|---|---|---|---|
| 1–19 | Logical agents, Wumpus world, PEAS, exploration trace, knowledge representation | High | 10 |
| 20–30 | Logic, models, entailment, Wumpus entailment, inference, soundness, completeness | High | 11 |
| 31–41 | Propositional syntax, connectives, semantics, Wumpus sentences, model checking | High | 12 |
| 42–49 | Equivalence, standard equivalences, validity, satisfiability, deduction theorem, inference rules | High | 13 |
| 50–55 | Class notes: CNF, resolution, refutation, Horn clauses, forward and backward chaining, AND-OR graph | High | 14 |
| 56 | Class notes: chapter 3 exercises | High | 15 |
| 57 | Class notes: first-order logic introduction | Medium | 16 |
| 58–100 | First-order logic details, unification, resolution | Later | Not in current scope |

### First internal exam

| Source | Questions | Topic | Lesson |
|---|---|---|---|
| Page 1 | Q9 | Utility-based agent and architecture | 03, 17 |
| Page 1 Q10 and page 2 Q2 | Card task | Wason selection task with first class and premium ticket | 12, 17 |
| Page 1 | Q11 | Obstacle sensor and braking rule in propositional logic | 12, 17 |
| Page 2 | Q1 | Episodic versus sequential environments | 02, 17 |
| Page 2 | Q3 | CPU, memory, and migration rule in propositional logic | 12, 17 |
| Page 1 Q12 and page 2 Q4 | Traversal | BFS to M and DFS to N | 05, 17 |

The exam tree has root `A`. `A` has `B` and `C`. `B` has `D` and `E`. `C` has `F` and
`G`. `D` has `H` and `I`. `E` has `J` and `K`. `F` has `L` and `M`. `G` has `N` and `O`.
Lesson 17 gives the exact sequences. BFS to `M` is
`A, B, C, D, E, F, G, H, I, J, K, L, M`. DFS to `N` is
`A, B, D, H, I, E, J, K, C, F, L, M, G, N`.

## 3. One-day schedule

Each pass lasts about 90 minutes. Take a real break between passes. A pass is complete when you can write its checkpoint from memory, not when you reach the last page.

| Time | Pass | Study | Checkpoint |
|---|---|---|---|
| 08:00–08:30 | Diagnostic | Read the paper. Write short answer skeletons for Q1–Q4 from memory. | List your gaps on one page |
| 08:30–10:00 | 1 — Chapter 1 | Lessons 01, 02, 03. Read pages 3–91. Focus on pages 49–91. | Define agent and list five agent programs |
| 10:00–10:15 | Break | Rest. | |
| 10:15–11:45 | 2 — Search part 1 | Lessons 04 and 05. Read pages 3–78. | Six search components, BFS/DFS table, search tree trace |
| 11:45–12:30 | Lunch | Rest. | |
| 12:30–14:00 | 3 — Search part 2 | Lessons 06, 07, 08. Read pages 79–142. Add the A* proof from lesson 06. | A* proof, hill-climbing failures, minimax value, alpha-beta idea |
| 14:00–14:15 | Break | Rest. | |
| 14:15–15:45 | 4 — Logic gap | Lesson 09. Study entailment, validity, satisfiability, and model checking. | Four definitions, truth table, model-checking algorithm |
| 15:45–16:00 | Break | Rest. | |
| 16:00–17:00 | Timed paper | Answer Q1–Q4 closed book in 60 minutes. Q1 18 min, Q2 20 min, Q3 10 min, Q4 10 min, review 2 min. | Full answer script |
| 17:00–17:30 | Mark and recall | Compare with `one_day_study_plan.md`. Rewrite weak answers once. | Corrected script and one-page recall sheet |

### If the day starts late

Use the same order and shorten each pass. Keep these tasks:

1. Q1 agent definition and five agent programs.
2. Q2 search problem components and BFS/DFS comparison.
3. Q3 A* proof.
4. Q4 logic definitions and model-checking algorithm.
5. One timed attempt at the paper.

Skip history details, full PEAS examples, detailed alpha-beta exercises, and the genetic-algorithm worked example on the first pass. Return to them after the four paper questions are secure.

## 4. Pass checkpoints

Write each checkpoint on blank paper before opening any notes.

### Pass 1 — Chapter 1

- Define agent, percept, percept sequence, agent function, and agent program.
- Explain rationality and autonomy.
- Describe simple reflex, model-based reflex, goal-based, utility-based, and learning agents.
- List the four components of a learning agent.
- Name the four PEAS parts: performance measure, environment, actuators, sensors.
- Classify an environment as observable, deterministic, episodic, static, discrete, single-agent, and known or unknown.
- Explain the main paragraphs of the four definitions of AI and the Turing test.

### Pass 2 — Search part 1

- Write the six components of a search problem.
- Formulate the Romania problem, vacuum world, 8-puzzle, and 8-queens.
- Explain frontier, expansion, reached states, and search tree.
- Compare BFS and DFS on expansion order, frontier, completeness, optimality, time, and space.
- Draw a small tree and trace BFS and DFS on it.
- Explain uniform-cost search, depth-limited search, backtracking, and iterative deepening search.

### Pass 3 — Search part 2

- Define heuristic h(n), path cost g(n), and f(n) = g(n) + h(n).
- Explain best-first search and greedy best-first search.
- Define admissible heuristic and prove A* optimality.
- Explain hill climbing and its three failure modes: local maxima, plateaus, ridges.
- Explain stochastic hill climbing, first-choice hill climbing, random-restart hill climbing, simulated annealing, local beam search, and genetic algorithms.
- Trace selection, crossover, and mutation on a small 8-queens genetic algorithm population.
- Define a two-player zero-sum game and the minimax value.
- Compute minimax values on a small game tree.
- Evaluate the worked minimax tree: B = 3, C = 2, D = 2, and A = 3. Choose action a1.
- Explain alpha-beta pruning, alpha, beta, and why pruning does not change the result.

### Pass 4 — Logic gap

- Define model, logical entailment, validity, and satisfiability with one example each.
- Write the relation KB ⊨ α iff KB ∧ ¬α is unsatisfiable.
- Run the model-checking algorithm on KB = {P → Q, P}, α = Q.
- Explain the worst-case time and space cost.

## 5. How to use a lesson

Each lesson has five parts:

1. A plain-language explanation of the idea.
2. A worked example or diagram.
3. Exam traps and mark-saving phrases.
4. Slide-style questions with answers that open when you click.
5. A self-marking practice quiz and a final recall question.

Do not read the answer before you attempt the question. Attempt, get it wrong if needed, then read the answer. That is the step that makes recall work in the exam.

## 6. Sources and supplements

The three PDFs are the primary source for Chapters 1, 2, and 3. Lessons 01–05, 07, 08, and
10–16 follow the PDFs. Lesson 06 uses the standard A* material from Russell and Norvig
because the supplied Chapter 2 does not contain it. Lesson 09 uses standard propositional
logic from Russell and Norvig because neither original supplied chapter contains logic. The
Chapter 3 class-notes slides are filled in lessons 14, 15, and 16. Lesson 17 answers the two
first internal exam question pages. Lesson 18 turns the supplied propositional logic
practice set into eight worked puzzles. `RESOURCES.md` lists the external references.
