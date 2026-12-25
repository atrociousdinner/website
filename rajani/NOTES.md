# Notes

## The user

- Preparing for COMP 472 at Kathmandu University. The paper is one hour and 20 marks.
- Wants to cover the supplied Rajani chapters, not only the four photographed questions.
- Wants plain-language explanations, worked examples, and printable revision material.
- Uses the `compiler/` workspace as the reference for lesson structure and study-plan style.

## Preferences

- **Plain words first, jargon second.** Define a term before using it.
- **Show the working.** Marks sit in definitions, comparisons, and proof steps.
- **Print matters.** The cheat sheet and lessons must survive a black-and-white printer.
- **Attempt before reading the answer.** Every lesson has practice and a recall box.

## Teaching decisions

- The lessons follow the paper first, then the rest of the chapters. Questions 1 and 2 carry
  14 of the 20 marks and map directly to Chapters 1 and 2.
- Chapter 1 is split into foundations, agents and environments, and agent programs. The
  foundations section is low priority for this paper. The agent program section is high
  priority because Question 1 asks for it directly.
- Chapter 2 is split into search problem formulation, uninformed search, informed search and
  A*, local search, and adversarial search. BFS/DFS carry the long Question 2. A* carries the
  short Question 3.
- Two topics are not in the supplied PDFs. Lesson 06 adds the A* definition, admissibility,
  and optimality proof. Lesson 09 adds entailment, validity, satisfiability, and model
  checking. These answers use Russell and Norvig as the standard reference.
- The PDF for Chapter 1 lists five agent programs. Treat all five as examinable.
- The PDF for Chapter 2 lists A* in its contents and names it once under best-first search.
  It contains no A* section. This is a source gap, not a reason to skip Question 3.
- The plan covers the full chapters but assigns lower priority to history, foundations,
  detailed local-search examples, and alpha-beta drills.

## What exists

| Path | What it is |
| --- | --- |
| `STUDY_PLAN.md` | Full-day plan, chapter map, checkpoints, and priority rules. |
| `index.html` | Landing page with paper map, study plan, and lesson links. |
| `one_day_study_plan.md` | Full model answers for the four questions in the photographed paper. |
| `lessons/0001-ai-foundations.html` | Four definitions of AI, Turing test, history, foundations. |
| `lessons/0002-agents-and-environments.html` | Agents, percepts, rationality, PEAS, environment properties. |
| `lessons/0003-agent-programs.html` | Five agent programs. Question 1 answer. |
| `lessons/0004-search-problems.html` | Problem-solving agents and six search-problem components. |
| `lessons/0005-uninformed-search.html` | BFS, UCS, DFS, DLS, IDS, and BFS/DFS comparison. Question 2. |
| `lessons/0006-informed-and-a-star.html` | Best-first, greedy, A*, admissibility, optimality proof. Question 3. |
| `lessons/0007-local-search.html` | Hill climbing, simulated annealing, beam search, genetic algorithms. |
| `lessons/0008-adversarial-search.html` | Zero-sum games, minimax, alpha-beta pruning. |
| `lessons/0009-logic-and-model-checking.html` | Entailment, validity, satisfiability, model checking. Question 4. |
| `reference/cheatsheet.html` | Printable one-page-per-topic revision sheet. |
| `assets/course.css` | Shared light, dark, and print styling. |
| `assets/quiz.js` | Instant-feedback multiple-choice quiz widget. |
| `learning-records/0001-paper-template-and-chapter-gaps.md` | Why the plan adds two gap lessons. |

Each lesson has a plain explanation, worked examples, exam traps, slide-style questions,
practice quizzes, and a final recall box.

## Deferred

- First-order logic resolution and unification.
- Deep minimax/alpha-beta exercises beyond the worked example.
- Detailed coverage of every foundation field and every AI application.
- Coding search algorithms. This one-day pass is paper-focused.
