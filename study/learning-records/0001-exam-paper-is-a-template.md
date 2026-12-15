# The paper is a template, not a sample

The past paper asks four questions, and two of them repeat with the same numbers: the same
five-state DFA table and the same regular expression `(a+b)*(aa+bb)abb`. That changes what to
teach. The useful unit here is the *procedure* — partition refinement, and the five steps of
the direct method — not the surrounding theory. It also means an exact rehearsal of the two
worked answers is worth more than a broad tour of the lexical-analysis deck.

Implication for the next session: start from the automata procedures, not from slide 1. If the
user later says the paper varied, this record is superseded and the balance shifts back to
concepts.

## Evidence

Two of the 20 marks are pure definition recall (equivalent states, DFA tuple). The other 18 are
procedures with a fixed output shape. Verified both automata answers by script before teaching:
the minimised DFA has 4 states, and the direct-method DFA has 9 states and is already minimal.
