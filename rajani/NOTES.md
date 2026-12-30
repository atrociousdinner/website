# Notes

## The user

- Preparing for COMP 472 at Kathmandu University. The paper is one hour and 20 marks.
- Wants to cover the supplied Rajani chapters, not only the four photographed questions.
- Wants plain-language explanations, worked examples, and printable revision material.
- Uses the `compiler/` workspace as the reference for lesson structure and study-plan style.
- Added Chapter 3 (Knowledge and Reasoning). Current scope is slides 1–57, ending at
  “First-Order Logic”. Fill the slides that say “See class notes” with our own notes.
- Wants page numbers cited as sources only, not as content attribution such as
  “Ch3 Pg x says that”.
- Added two first internal exam question pages as Markdown. Answer the questions in the
  lessons. The user supplied the missing traversal labels: `E` has `J,K`, `F` has `L,M`,
  and `G` has `N,O`.
- Wants the workspace hosted on the same website under `/rajani`.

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
- Chapter 3 is split into logical agents and the Wumpus world, logic and entailment,
  propositional logic and model checking, theorem proving and inference rules, resolution
  and chaining, exercises, and first-order logic. The scope stops at slide 57, so
  unification and first-order resolution stay out.
- Slide 50 points to class notes for resolution, CNF, Horn clauses, and chaining. Lesson 14
  fills those notes. Slide 56 points to class notes for exercises. Lesson 15 supplies an
  exam-style exercise set with worked answers. Slide 57 points to class notes for
  first-order logic. Lesson 16 supplies the introduction.
- The slides cite pages only as sources. Lesson bodies avoid phrases such as “the slide
  says”. Source ranges sit in the lesson eyebrow.
- Slide 37 has a typo: it says “¬P1,2 means there is a pit in [1,2]”. Lesson 12 gives the
  correct meaning: no pit in [1,2].
- The first internal exam has two question pages. Page 1 has Q9–Q12 and page 2 has Q1–Q4.
  The Wason card task appears on both pages. Lesson 17 gives full answers, and lessons 02,
  03, 05, and 12 repeat the matching exam answers.
- The first internal exam tree labels are confirmed. `A` has `B,C`. `B` has `D,E`.
  `C` has `F,G`. `D` has `H,I`. `E` has `J,K`. `F` has `L,M`. `G` has `N,O`. Lesson 17
  gives the exact BFS to M and DFS to N sequences.
- The supplied `propositional_logic_practice(1).md` becomes Lesson 18. Keep the eight
  puzzles with worked truth-table and resolution answers. Clarify H's self-reference in the
  inner sanctum puzzle and compact the two large truth tables into case analyses and models.
- Lesson 07 includes the full 8-queens genetic algorithm worked example from the chapter:
  representation, fitness, selection, crossover, and mutation. It embeds the chapter figure
  as `assets/ga-8-queens.png`.
- Lesson 08 gives a deeper worked minimax tree with nodes A, B, C, and D and actions
  a1, a2, and a3. It includes a step-by-step evaluation, a 4-mark model answer, and a
  practice question on why MAX chooses a1 over the 14 leaf under D.

## What exists

| Path | What it is |
| --- | --- |
| `STUDY_PLAN.md` | Full-day plan, chapter map, checkpoints, and priority rules. |
| `index.html` | Landing page with paper map, study plan, and lesson links. |
| `one_day_study_plan.md` | Full model answers for the four questions in the photographed paper. |
| `lessons/0001.html` | Four definitions of AI, Turing test, history, foundations. |
| `lessons/0002.html` | Agents, percepts, rationality, PEAS, environment properties. |
| `lessons/0003.html` | Five agent programs. Question 1 answer. |
| `lessons/0004.html` | Problem-solving agents and six search-problem components. |
| `lessons/0005.html` | BFS, UCS, DFS, DLS, IDS, and BFS/DFS comparison. Question 2. |
| `lessons/0006.html` | Best-first, greedy, A*, admissibility, optimality proof. Question 3. |
| `lessons/0007.html` | Hill climbing, simulated annealing, beam search, genetic algorithms. |
| `lessons/0008.html` | Zero-sum games, minimax, alpha-beta pruning. |
| `lessons/0009.html` | Entailment, validity, satisfiability, model checking. Question 4. |
| `lessons/0010.html` | Logical agents, Wumpus world PEAS, exploration trace, knowledge representation. |
| `lessons/0011.html` | Logic, models, entailment, Wumpus 8-model table, soundness, completeness. |
| `lessons/0012.html` | Propositional syntax, connectives, truth table, Wumpus sentences, model checking. |
| `lessons/0013.html` | Equivalence, validity, satisfiability, deduction theorem, refutation, inference rules. |
| `lessons/0014.html` | CNF, resolution, Horn clauses, forward and backward chaining, AND-OR graph. Filled class notes. |
| `lessons/0015.html` | Exam-style exercise set for Chapter 3 with worked answers. Filled class notes. |
| `lessons/0016.html` | Terms, predicates, quantifiers, and translation patterns. Filled class notes. |
| `lessons/0017.html` | Worked answers for both first internal exam question pages. |
| `lessons/0018.html` | Eight propositional logic puzzles with truth-table, CNF, and resolution answers. |
| `reference/cheatsheet.html` | Printable one-page-per-topic revision sheet. |
| `assets/course.css` | Shared light, dark, and print styling. |
| `assets/quiz.js` | Instant-feedback multiple-choice quiz widget. |
| `learning-records/0001-paper-template-and-chapter-gaps.md` | Why the plan adds two gap lessons. |
| `learning-records/0002-chapter-3-logic-scope.md` | Chapter 3 scope, class-notes rule, and citation style. |
| `learning-records/0003-first-internal-exam-answers.md` | Exam question coverage and the confirmed traversal tree. |
| `learning-records/0004-propositional-practice-set.md` | How the supplied propositional practice set became Lesson 18. |

Each lesson has a plain explanation, worked examples, exam traps, slide-style questions,
practice quizzes, and a final recall box.

## Deferred

- Chapter 3 slides 58–100: first-order terms, interpretations, unification, generalized
  modus ponens, and first-order resolution.
- Deep minimax/alpha-beta exercises beyond the worked example.
- Detailed coverage of every foundation field and every AI application.
- Coding search algorithms. This one-day pass is paper-focused.

## Hosting

- The study workspace is copied to
  `/home/atrocity101/Desktop/repos/redemption_perhaps/my_website/rajani` and pushed to the
  website repository (`upstream master`, `https://github.com/atrociousdinner/website.git`).
- The last hosting step copies updated files, commits, and pushes. Keep the website copy in
  sync after edits.
- The website root holds `_headers` and `_redirects`. `_headers` stops stale `/rajani/` HTML
  from lingering in caches. `_redirects` sends the old descriptive lesson slugs to the
  numbered lesson URLs.
