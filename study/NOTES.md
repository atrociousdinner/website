# Notes

## The user

- Sitting COMP 409 (Compiler Design) 1st internal, Kathmandu University, 16 Dec 2026.
- Wants to be taught "as a layman". Plain words first, jargon second, never the other way round.
- Learning under time pressure. Every lesson must pay for itself in marks.

## Preferences

- **ASCII/plain notation.** Use `a+b` for union, as the slides and the paper do. Do not
  switch to `|` unless the task is code.
- **Show the working, not just the result.** The user is marked on the steps.
- **Print matters.** Reference documents must survive a black-and-white printer.

## Teaching decisions

- Lessons are ordered by slope, not by slide order: easiest marks first, hardest last.
  The user can stop at any point and still have banked something.
- The past paper is the guide, not the whole syllabus. It covers decks 1 and 2 only. On
  15 December the instructor confirmed Syntax Analysis up to LL(1), so lessons 05–08 cover
  CFGs, the two grammar repairs, FIRST/FOLLOW and the LL(1) table. LR parsing stays out.
- Verified all automata answers with a script before teaching them. The minimised DFA has
  4 states. The direct-method DFA for `(a+b)*(aa+b)abb` has 8 states and is already minimal.
- Added slide-sourced practice questions with worked answers to lessons 01 to 08. Added
  lessons 09 and 10 for Thompson's construction and subset construction from the lexical
  slides. The slide 63–64 grammar is not LL(1): its table has conflicts in `M[A, a]` and
  `M[A, b]`.

## What exists

| Path | What it is |
| --- | --- |
| `index.html` | Landing page: paper map, study plan, how to use a lesson. |
| `lessons/0001-phases-of-compilation.html` | Q1, six phases, worked example, 4 quizzes. |
| `lessons/0002-dfa-minimization.html` | Q2, definitions, `P0`–`P3`, 4 quizzes. |
| `lessons/0003-regex-to-dfa-direct.html` | Q3, definitions, warm-up, full exam answer, 4 quizzes. |
| `lessons/0004-input-buffering.html` | Q4, buffering, 3-mark answer, 4 quizzes. |
| `lessons/0005-grammars-and-parse-trees.html` | S5, CFG tuple, derivations, ambiguity, 4 quizzes. |
| `lessons/0006-left-recursion-and-factoring.html` | S6, indirect recursion algorithm, left factoring, 4 quizzes. |
| `lessons/0007-first-and-follow.html` | S7, FIRST/FOLLOW rules and two worked grammars, 4 quizzes. |
| `lessons/0008-ll1-parsing.html` | S8, table construction, stack trace, conflicts, 4 quizzes. |
| `lessons/0009-re-to-nfa.html` | Thompson's construction, slide examples and NFA designs, 4 quizzes. |
| `lessons/0010-nfa-to-dfa.html` | Subset construction, closure/move, slide examples, 4 quizzes. |
| `reference/cheatsheet.html` | Every procedure and every worked answer, prints on 6 pages. |
| `assets/course.css` | Shared styling, light and dark, print rules. |
| `assets/quiz.js` | Self-marking quiz widget. |
| `assets/figures.py` | Regenerates the three SVG diagrams into `assets/figures/`. |

Each lesson has an even spread of quiz answers (one at each position), a slide-question
section with worked solutions, and ends with a collapsed model answer for unaided recall.

## Deferred

- LR parsing (shift-reduce, SLR, LALR) — needed for the final, not this paper.
- A glossary exists in `reference/cheatsheet.html`. Add to it rather than inventing terms.
- No git commit yet. The whole workspace is new and uncommitted.
