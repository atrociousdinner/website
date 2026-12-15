# Compiler Design Resources

## Knowledge

- [Book: *Compilers: Principles, Techniques, and Tools*, 2nd ed. — Aho, Lam, Sethi, Ullman](https://suif.stanford.edu/dragonbook/)
  The "dragon book". The canonical reference for every topic in this course. Use for: the
  six phases (§1.2, Fig. 1.7), input buffering (§3.2), the direct RE→DFA method (§3.9.5),
  DFA minimisation (§3.9.6), CFGs and ambiguity (§4.2), left recursion and factoring
  (§4.3), FIRST and FOLLOW (§4.4.2), and the LL(1) table and stack parser (§4.4.3–4.4.5).
  Chapters 1, 3 and 4 up to §4.4 are the whole internal exam.
- [NPTEL: Compiler Design (IIT lecture course)](https://nptel.ac.in/courses/106105190)
  Free Indian Institute of Technology video course aimed at exactly this syllabus. Use for:
  a second explanation when a lecture slide is too compressed.
- [Wikipedia: DFA minimization](https://en.wikipedia.org/wiki/DFA_minimization)
  Clear statement of the equivalence definition, the three removable state types, and the
  Hopcroft/Moore algorithms. Use for: the definition of indistinguishable states, and to
  check why a state can be merged.
- [Wikipedia: Glushkov's construction algorithm](https://en.wikipedia.org/wiki/Glushkov%27s_construction_algorithm)
  The direct method under its formal name (the position automaton). Use for: the
  `firstpos`/`lastpos`/`followpos` rules when the slide image is unreadable.
- [Wikipedia: Lexical analysis](https://en.wikipedia.org/wiki/Lexical_analysis)
  Short overview of tokens, lexemes and patterns, plus the reason lexers use lookahead.
  Use for: the vocabulary around tokens and the buffering question.
- [Wikipedia: LL parser](https://en.wikipedia.org/wiki/LL_parser)
  Compact statement of the FIRST/FOLLOW rules, the table construction and the stack
  algorithm. Use for: a second wording when the dragon book's is too dense.
- [Wikipedia: Context-free grammar](https://en.wikipedia.org/wiki/Context-free_grammar)
  Formal definition, derivations, parse trees and ambiguity with clean examples. Use for:
  the definitions in lesson 05.
- [Stanford CS143: Compilers](https://web.stanford.edu/class/cs143/)
  Full university course with lecture notes and handouts. Use for: deeper background later,
  especially once Syntax Analysis starts.

## Practice

- [JFLAP](https://www.jflap.org/)
  Free tool that draws DFAs, simulates them, and steps through minimisation. Use for:
  checking a hand-built automaton without waiting for a marker.

## Wisdom (Communities)

- [r/Compilers](https://www.reddit.com/r/compilers/)
  Practitioners and students. Use for: "why does this construction work" questions that a
  textbook answer does not settle. Read-only is fine, no account needed.
- [Computer Science Stack Exchange](https://cs.stackexchange.com/)
  Moderated, high signal, good at automata theory. Use for: getting a proof or a
  construction checked. Search first, the question is usually already answered.
- In person: the instructor's office (Block 9-308) and the KU CS notice board.
  Use for: "will this exact question be on the paper" — the only source that can answer it.

## Gaps

- No official marking scheme or model answers for past papers were available. The worked
  answers in the lessons are reconstructed from the slides and verified by script.
- The past paper contains no Syntax Analysis question, so the wording of a Part B question
  is inferred from the standard textbook form. Lessons 05–08 cover every standard variant.
- Bottom-up parsing (SLR, LALR, LR(1)) is not covered. The deck includes it, the instructor
  stopped at LL(1). Needed for the final.
