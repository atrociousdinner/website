# Mission: Compiler Design (COMP 409) — pass and then keep up

## Why

The user sits the **1st Internal Examination of COMP 409 Compiler Design** at Kathmandu
University in one day: 1 hour, 20 marks. The photographed paper has four questions, and
they repeat last year's paper almost exactly. On 15 December the user confirmed one change:
Syntax Analysis is examinable up to the LL(1) parser, so a fifth question is likely. The
immediate goal is a high score tomorrow. The deeper goal is to stop memorising and start
*seeing* the machine.

## Success looks like

- Reproduce the six phases of compilation with the `position = initial + rate * 60`
  example, from memory, in under 6 minutes.
- Minimise any small DFA by partition refinement, showing `P0`, `P1`, … and the final table.
- Convert a regular expression to a DFA by the direct method: syntax tree, `nullable`,
  `firstpos`, `lastpos`, `followpos`, DFA table.
- Explain in three sentences why a lexer buffers its input.
- Read a DFA and say in plain English what it "remembers".
- Remove left recursion, direct and indirect, and left-factor a grammar.
- Compute FIRST and FOLLOW with the production written beside each set.
- Build an LL(1) parsing table and run the stack machine on a short string.

## Constraints

- **One day.** The exam is on 16 December 2026. Study time is measured in hours, not weeks.
- Source material is the instructor's three decks plus one photographed past paper.
- The user is a **layman** and wants plain-language explanations, not textbook register.
- Everything must be printable: the final revision will happen on paper, away from a screen.

## Out of scope

- Bottom-up parsing: shift-reduce, handles, LR(0), SLR, LALR, canonical LR. The deck covers
  them, the instructor stopped at LL(1), so they are deferred to the final.
- Runtime environments, code generation for a real target, optimisation passes.
- Compiler construction projects.
