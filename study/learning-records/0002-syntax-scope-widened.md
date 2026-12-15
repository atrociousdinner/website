# The syllabus is wider than the paper

Mid-session the user said Syntax Analysis is examinable "upto L1 parser", and that the whole
day is available. That invalidated the earlier decision to stop at deck 2. The lesson set grew
from four to eight, and the landing page now separates what the paper shows from what the
instructor added.

The teaching order inside Part B is a chain, not a menu: repair the grammar (06), measure it
(07), then tabulate it (08). FIRST and FOLLOW are meaningless before left recursion is gone,
because a left-recursive grammar has no LL(1) table at all. The ambiguity figure in lesson 05
exists to make that dependency visible, not to decorate.

Assumption to check: "L1" almost certainly means LL(1). If the user meant LR(1), lessons 07
and 08 still hold, but lesson 08 needs a companion on shift-reduce parsing.

## Evidence

The user's answers: "Whole day of preparation", "Upto L1 parser". Deck 3 covers up to LR(1);
the instructor's limit is LL(1). Every table and trace in lessons 07 and 08 was checked with
a Python implementation of FIRST/FOLLOW and the stack machine, not copied from the slides.
