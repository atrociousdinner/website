# Propositional Logic Puzzles: Practice Set with Answers

Try each question before reading its solution. Puzzle wording is paraphrased.

**Notation:** ¬ not, ∧ and, ∨ or, → implies, ↔ if and only if, ⊕ exactly one of two

---

## Q1. Your door puzzle: CNF and resolution

Red door: "Freedom is behind this door." Blue door: "Freedom is not behind this door." Green door: "Freedom is not behind the blue door." Exactly one door leads to freedom. At least one statement is true and at least one is false.

**Task:** Convert the knowledge base to CNF and prove `g` by resolution.

### Answer

**Sentences**

- R1: exactly one door leads to freedom
- R2: at least one statement is true, r ∨ ¬b
- R3: at least one statement is false, ¬r ∨ b
- KB = R1 ∧ R2 ∧ R3

**Truth table** (rows where KB is true are in bold)

| r | b | g | r∧¬b∧¬g | ¬r∧b∧¬g | ¬r∧¬b∧g | R1 | R2 | R3 | KB | KB → g | KB ∧ ¬(g) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| T | T | T | F | F | F | F | T | T | F | T | F |
| T | T | F | F | F | F | F | T | T | F | T | F |
| T | F | T | F | F | F | F | T | F | F | T | F |
| T | F | F | T | F | F | T | T | F | F | T | F |
| F | T | T | F | F | F | F | F | T | F | T | F |
| F | T | F | F | T | F | T | F | T | F | T | F |
| **F** | **F** | **T** | **F** | **F** | **T** | **T** | **T** | **T** | **T** | **T** | **F** |
| F | F | F | F | F | F | F | T | T | F | T | F |

**CNF and resolution**

| Rule | CNF clauses |
|---|---|
| At least one door | (r ∨ b ∨ g) |
| At most one door | (¬r ∨ ¬b), (¬r ∨ ¬g), (¬b ∨ ¬g) |
| At least one statement true | (r ∨ ¬b) |
| At least one statement false | (¬r ∨ b) |

Add the negated goal ¬g.

1. (r ∨ b ∨ g) with ¬g gives (r ∨ b)
2. (r ∨ b) with (¬r ∨ b) gives b
3. b with (r ∨ ¬b) gives r
4. r with (¬r ∨ ¬b) gives ¬b
5. ¬b with b gives the empty clause □

So KB ⊨ g: **the green door leads to freedom.**

---

## Q2. Three statues

A key is in the mouth of exactly one statue: wolf, bear or lizard. Each statue has two inscriptions:

- Wolf: "I do not have the key." / "The bear has it."
- Bear: "The wolf does not have it." / "The lizard has it."
- Lizard: "I do not have it." / "The wolf has it."

One statue has two true inscriptions, one has two false, and one has one of each. Where is the key?

### Answer

**Sentences**

- R1: exactly one statue has the key
- R2: exactly one statue has two true inscriptions
- R3: exactly one statue has two false inscriptions
- KB = R1 ∧ R2 ∧ R3

**Truth table** (rows where KB is true are in bold)

| w | b | l | R1 | R2 | R3 | KB | KB → l | KB ∧ ¬(l) |
|---|---|---|---|---|---|---|---|---|
| T | T | T | F | F | F | F | T | F |
| T | T | F | F | T | T | F | T | F |
| T | F | T | F | F | T | F | T | F |
| T | F | F | T | T | F | F | T | F |
| F | T | T | F | F | T | F | T | F |
| F | T | F | T | T | F | F | T | F |
| **F** | **F** | **T** | **T** | **T** | **T** | **T** | **T** | **F** |
| F | F | F | F | F | F | F | T | F |

**CNF and resolution**

Let w, b, l mean the key is with the wolf, bear or lizard.

**Encoding.** With exactly one key, a statue has two true inscriptions when: wolf = b, bear = l, lizard = w. It has two false ones when: wolf = w, bear = w, lizard = l.

CNF:
- Exactly one key: (w ∨ b ∨ l), (¬w ∨ ¬b), (¬w ∨ ¬l), (¬b ∨ ¬l)
- At least one statue is all false: (w ∨ l)
- At most one statue is all false: ¬w (wolf and bear cannot both be), (¬w ∨ ¬l)

**Prove l:** add ¬l.

1. ¬l with (w ∨ l) gives w
2. w with ¬w gives □

**The lizard has the key.**

---

## Q3. Who ate the salt?

Exactly one of the Caterpillar (c), Bill the Lizard (b) and the Cheshire Cat (k) ate the salt.

- Caterpillar: "Bill ate it."
- Bill: "That is true."
- Cat: "I never ate it."

At least one told the truth and at least one lied. Who did it?

### Answer

**Sentences**

- R1: exactly one culprit
- R2: at least one statement is true, b ∨ ¬k
- R3: at least one statement is false, ¬b ∨ k
- KB = R1 ∧ R2 ∧ R3

**Truth table** (rows where KB is true are in bold)

| c | b | k | R1 | R2 | R3 | KB | KB → c | KB ∧ ¬(c) |
|---|---|---|---|---|---|---|---|---|
| T | T | T | F | T | T | F | T | F |
| T | T | F | F | T | F | F | T | F |
| T | F | T | F | F | T | F | T | F |
| **T** | **F** | **F** | **T** | **T** | **T** | **T** | **T** | **F** |
| F | T | T | F | T | T | F | T | F |
| F | T | F | T | T | F | F | T | F |
| F | F | T | T | F | T | F | T | F |
| F | F | F | F | T | T | F | T | F |

**CNF and resolution**

CNF:
- Exactly one culprit: (c ∨ b ∨ k), (¬c ∨ ¬b), (¬c ∨ ¬k), (¬b ∨ ¬k)
- At least one statement true: (b ∨ ¬k)
- At least one statement false: (¬b ∨ k)

**Prove c:** add ¬c.

1. ¬c with (c ∨ b ∨ k) gives (b ∨ k)
2. (b ∨ k) with (¬b ∨ k) gives k
3. k with (b ∨ ¬k) gives b
4. b with (¬b ∨ ¬k) gives ¬k
5. ¬k with k gives □

**The Caterpillar ate the salt.** The other two are innocent by the "exactly one" clauses.

---

## Q4. The unicorn

If the unicorn is mythical, it is immortal. If it is not mythical, it is a mortal mammal. If it is immortal or a mammal, it is horned. If it is horned, it is magical.

Can you prove it is (a) mythical, (b) horned, (c) magical?

### Answer

**Sentences**

- R1: y → i
- R2: ¬y → (¬i ∧ m)
- R3: (i ∨ m) → h
- R4: h → g
- KB = R1 ∧ R2 ∧ R3 ∧ R4

**Truth table** (rows where KB is true are in bold)

| y | i | m | h | g | R1 | R2 | R3 | R4 | KB | KB → h | KB ∧ ¬(h) | KB → g | KB ∧ ¬(g) | KB → y | KB ∧ ¬(y) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **T** | **T** | **T** | **T** | **T** | **T** | **T** | **T** | **T** | **T** | **T** | **F** | **T** | **F** | **T** | **F** |
| T | T | T | T | F | T | T | T | F | F | T | F | T | F | T | F |
| T | T | T | F | T | T | T | F | T | F | T | F | T | F | T | F |
| T | T | T | F | F | T | T | F | T | F | T | F | T | F | T | F |
| **T** | **T** | **F** | **T** | **T** | **T** | **T** | **T** | **T** | **T** | **T** | **F** | **T** | **F** | **T** | **F** |
| T | T | F | T | F | T | T | T | F | F | T | F | T | F | T | F |
| T | T | F | F | T | T | T | F | T | F | T | F | T | F | T | F |
| T | T | F | F | F | T | T | F | T | F | T | F | T | F | T | F |
| T | F | T | T | T | F | T | T | T | F | T | F | T | F | T | F |
| T | F | T | T | F | F | T | T | F | F | T | F | T | F | T | F |
| T | F | T | F | T | F | T | F | T | F | T | F | T | F | T | F |
| T | F | T | F | F | F | T | F | T | F | T | F | T | F | T | F |
| T | F | F | T | T | F | T | T | T | F | T | F | T | F | T | F |
| T | F | F | T | F | F | T | T | F | F | T | F | T | F | T | F |
| T | F | F | F | T | F | T | T | T | F | T | F | T | F | T | F |
| T | F | F | F | F | F | T | T | T | F | T | F | T | F | T | F |
| F | T | T | T | T | T | F | T | T | F | T | F | T | F | T | F |
| F | T | T | T | F | T | F | T | F | F | T | F | T | F | T | F |
| F | T | T | F | T | T | F | F | T | F | T | F | T | F | T | F |
| F | T | T | F | F | T | F | F | T | F | T | F | T | F | T | F |
| F | T | F | T | T | T | F | T | T | F | T | F | T | F | T | F |
| F | T | F | T | F | T | F | T | F | F | T | F | T | F | T | F |
| F | T | F | F | T | T | F | F | T | F | T | F | T | F | T | F |
| F | T | F | F | F | T | F | F | T | F | T | F | T | F | T | F |
| **F** | **F** | **T** | **T** | **T** | **T** | **T** | **T** | **T** | **T** | **T** | **F** | **T** | **F** | **F** | **T** |
| F | F | T | T | F | T | T | T | F | F | T | F | T | F | T | F |
| F | F | T | F | T | T | T | F | T | F | T | F | T | F | T | F |
| F | F | T | F | F | T | T | F | T | F | T | F | T | F | T | F |
| F | F | F | T | T | T | F | T | T | F | T | F | T | F | T | F |
| F | F | F | T | F | T | F | T | F | F | T | F | T | F | T | F |
| F | F | F | F | T | T | F | T | T | F | T | F | T | F | T | F |
| F | F | F | F | F | T | F | T | T | F | T | F | T | F | T | F |

**CNF and resolution**

Let y = mythical, i = immortal, m = mammal, h = horned, g = magical.

CNF: (¬y ∨ i), (y ∨ ¬i), (y ∨ m), (¬i ∨ h), (¬m ∨ h), (¬h ∨ g)

The clause (y ∨ ¬i) comes from "not mythical → mortal".

**Horned:** add ¬h.

1. ¬h with (¬i ∨ h) gives ¬i
2. ¬h with (¬m ∨ h) gives ¬m
3. ¬i with (¬y ∨ i) gives ¬y
4. ¬m with (y ∨ m) gives y
5. y with ¬y gives □

**Magical:** add ¬g. It resolves with (¬h ∨ g) to give ¬h, and the horned proof above then gives □.

**Mythical:** cannot be proved or disproved. There are models of the KB with y true and with y false.

---

## Q5. Lady or tiger

Each of two rooms holds either a lady or a tiger.

- Sign 1: "This room has a lady and the other has a tiger."
- Sign 2: "One room has a lady and one has a tiger."

Exactly one sign is true. Where is a lady?

### Answer

**Sentences**

- R1: at least one sign is true
- R2: at least one sign is false
- KB = R1 ∧ R2

**Truth table** (rows where KB is true are in bold)

| p | q | S1 | S2 | R1 | R2 | KB | KB → q | KB ∧ ¬(q) | KB → ¬p | KB ∧ ¬(¬p) |
|---|---|---|---|---|---|---|---|---|---|---|
| T | T | F | F | F | T | F | T | F | T | F |
| T | F | T | T | T | F | F | T | F | T | F |
| **F** | **T** | **F** | **T** | **T** | **T** | **T** | **T** | **F** | **T** | **F** |
| F | F | F | F | F | T | F | T | F | T | F |

**CNF and resolution**

Let p, q mean there is a lady in room 1, room 2. S1 = p ∧ ¬q and S2 = p ⊕ q.

CNF:
- At least one sign true (S1 ∨ S2): (p ∨ q), (¬p ∨ ¬q)
- At most one sign true (¬S1 ∨ ¬S2): (¬p ∨ q)

**Prove q:** add ¬q.

1. ¬q with (p ∨ q) gives p
2. p with (¬p ∨ q) gives q
3. q with ¬q gives □

**Prove ¬p:** add p.

1. p with (¬p ∨ q) gives q
2. q with (¬p ∨ ¬q) gives ¬p
3. ¬p with p gives □

**Room 1 has a tiger, room 2 has the lady.**

---

## Q6. Knights and knaves

Knights always tell the truth and knaves always lie. A says, "B and I are both knaves." What are A and B?

### Answer

**Sentences**

- R1: a ↔ (¬a ∧ ¬b)
- KB = R1

**Truth table** (rows where KB is true are in bold)

| a | b | ¬a∧¬b | R1 | KB | KB → b | KB ∧ ¬(b) | KB → ¬a | KB ∧ ¬(¬a) |
|---|---|---|---|---|---|---|---|---|
| T | T | F | F | F | T | F | T | F |
| T | F | F | F | F | T | F | T | F |
| **F** | **T** | **F** | **T** | **T** | **T** | **F** | **T** | **F** |
| F | F | T | F | F | T | F | T | F |

**CNF and resolution**

Let a, b mean A, B is a knight. The KB is a ↔ (¬a ∧ ¬b).

CNF: ¬a, (¬a ∨ ¬b), (a ∨ b)

¬a is already a clause, so A is a knave.

**Prove b:** add ¬b.

1. ¬b with (a ∨ b) gives a
2. a with ¬a gives □

**A is a knave and B is a knight.**

---

## Q7. The inner sanctum (harder)

There are four doors X, Y, Z, W, and at least one is good. Eight people, each a knight or a knave, say:

- A: X is good.
- B: Y or Z is good.
- C: A and B are both knights.
- D: X and Y are both good.
- E: X and Z are both good.
- F: D or E is a knight.
- G: If C is a knight, so is F.
- H: If G and I are knights, so is A.

Which door should you choose?

### Answer

The knights' values A to G follow from the doors, so only X, Y, Z, W need their own truth values (16 rows instead of 4096). H is a knight in every consistent case.

**Sentences**

- R1: at least one door is good
- R2: H's statement can be consistent, G → A
- KB = R1 ∧ R2

**Truth table** (rows where KB is true are in bold)

| X | Y | Z | W | A | B | C | D | E | F | G | R1 | R2 | KB | KB → X | KB ∧ ¬(X) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **T** | **T** | **T** | **T** | **T** | **T** | **T** | **T** | **T** | **T** | **T** | **T** | **T** | **T** | **T** | **F** |
| **T** | **T** | **T** | **F** | **T** | **T** | **T** | **T** | **T** | **T** | **T** | **T** | **T** | **T** | **T** | **F** |
| **T** | **T** | **F** | **T** | **T** | **T** | **T** | **T** | **F** | **T** | **T** | **T** | **T** | **T** | **T** | **F** |
| **T** | **T** | **F** | **F** | **T** | **T** | **T** | **T** | **F** | **T** | **T** | **T** | **T** | **T** | **T** | **F** |
| **T** | **F** | **T** | **T** | **T** | **T** | **T** | **F** | **T** | **T** | **T** | **T** | **T** | **T** | **T** | **F** |
| **T** | **F** | **T** | **F** | **T** | **T** | **T** | **F** | **T** | **T** | **T** | **T** | **T** | **T** | **T** | **F** |
| **T** | **F** | **F** | **T** | **T** | **F** | **F** | **F** | **F** | **F** | **T** | **T** | **T** | **T** | **T** | **F** |
| **T** | **F** | **F** | **F** | **T** | **F** | **F** | **F** | **F** | **F** | **T** | **T** | **T** | **T** | **T** | **F** |
| F | T | T | T | F | T | F | F | F | F | T | T | F | F | T | F |
| F | T | T | F | F | T | F | F | F | F | T | T | F | F | T | F |
| F | T | F | T | F | T | F | F | F | F | T | T | F | F | T | F |
| F | T | F | F | F | T | F | F | F | F | T | T | F | F | T | F |
| F | F | T | T | F | T | F | F | F | F | T | T | F | F | T | F |
| F | F | T | F | F | T | F | F | F | F | T | T | F | F | T | F |
| F | F | F | T | F | F | F | F | F | F | T | T | F | F | T | F |
| F | F | F | F | F | F | F | F | F | F | T | F | F | F | T | F |

**CNF and resolution**

For each speaker: (speaker is a knight) ↔ (what they said).

| Sentence | CNF clauses |
|---|---|
| At least one good door | (X ∨ Y ∨ Z ∨ W) |
| A ↔ X | (¬A ∨ X), (A ∨ ¬X) |
| B ↔ (Y ∨ Z) | (¬B ∨ Y ∨ Z), (B ∨ ¬Y), (B ∨ ¬Z) |
| C ↔ (A ∧ B) | (¬C ∨ A), (¬C ∨ B), (C ∨ ¬A ∨ ¬B) |
| D ↔ (X ∧ Y) | (¬D ∨ X), (¬D ∨ Y), (D ∨ ¬X ∨ ¬Y) |
| E ↔ (X ∧ Z) | (¬E ∨ X), (¬E ∨ Z), (E ∨ ¬X ∨ ¬Z) |
| F ↔ (D ∨ E) | (¬F ∨ D ∨ E), (F ∨ ¬D), (F ∨ ¬E) |
| G ↔ (C → F) | (¬G ∨ ¬C ∨ F), (G ∨ C), (G ∨ ¬F) |
| H ↔ ((G ∧ H) → A) | H, (¬H ∨ ¬G ∨ A) |

**Prove X:** add ¬X.

1. ¬X with (¬A ∨ X) gives ¬A
2. H with (¬H ∨ ¬G ∨ A) gives (¬G ∨ A)
3. (¬G ∨ A) with ¬A gives ¬G
4. ¬G with (G ∨ C) gives C
5. C with (¬C ∨ A) gives A
6. A with ¬A gives □

**Choose door X.** The clues do not settle whether Y, Z or W is good.

---

## Q8. Resolution drill

KB: P → Q, Q → R, P ∨ R. Prove R.

### Answer

**Sentences**

- R1: P → Q
- R2: Q → R
- R3: P ∨ R
- KB = R1 ∧ R2 ∧ R3

**Truth table** (rows where KB is true are in bold)

| P | Q | R | R1 | R2 | R3 | KB | KB → R | KB ∧ ¬(R) |
|---|---|---|---|---|---|---|---|---|
| **T** | **T** | **T** | **T** | **T** | **T** | **T** | **T** | **F** |
| T | T | F | T | F | T | F | T | F |
| T | F | T | F | T | T | F | T | F |
| T | F | F | F | T | T | F | T | F |
| **F** | **T** | **T** | **T** | **T** | **T** | **T** | **T** | **F** |
| F | T | F | T | F | F | F | T | F |
| **F** | **F** | **T** | **T** | **T** | **T** | **T** | **T** | **F** |
| F | F | F | T | T | F | F | T | F |

**CNF and resolution**

CNF: (¬P ∨ Q), (¬Q ∨ R), (P ∨ R). Add ¬R.

1. ¬R with (P ∨ R) gives P
2. P with (¬P ∨ Q) gives Q
3. Q with (¬Q ∨ R) gives R
4. R with ¬R gives □

**KB ⊨ R**

---

## Sources

- Q1 (original puzzle) and Q2: https://ondrik.github.io/presentations/iam/exercises01-PropositionalLogic.pdf
- Q3, Q4, Q7: https://weinman.cs.grinnell.edu/courses/CSC261/2020S/assignments/logic.pdf
- Q5, Q6: classic puzzle types in the style of Raymond Smullyan
- Q8: written for this set

Solutions were worked for this set.
