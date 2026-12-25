# COMP 472: Model Answers for the Photographed Paper

**Source:** `rajani/Chapter 1_ Introduction.pdf`, `rajani/Chapter 2_ Problem Solving.pdf`, and `rajani/qpaper.png`

**Paper:** Kathmandu University, Department of Computer Science and Engineering, COMP 472, Full Marks 20, Time 60 minutes, Attempt All Questions

**Full chapter study plan:** See `STUDY_PLAN.md` and `index.html`. This file holds the four full model answers and supports the final timed-paper pass.

## 1. Exam Pattern Analysis

| Question | Marks | Topic | Source in Rajani folder |
|---|---:|---|---|
| 1 | 1 + 6 = 7 | Define agent. Explain the kinds of agent program. | Chapter 1, pages 49-91 |
| 2 | 1 + 6 = 7 | Define a search problem. Compare DFS and BFS with an example. | Chapter 2, pages 4-78 |
| 3 | 3 | State and prove the optimality theorem for A* with an admissible heuristic. | Not in the supplied chapters |
| 4 | 3 | Explain entailment, validity, satisfiability, and model checking. | Not in the supplied chapters |

**Pattern:**

- The paper has four compulsory questions.
- Questions 1 and 2 are long questions. Each has a 1-mark definition and a 6-mark explanation or comparison. Both come from the two Rajani chapters.
- Questions 3 and 4 are short theory questions. Question 3 asks for a theorem and a proof. Question 4 asks for definitions and an algorithm.
- Chapter 2 lists A* in its contents and names it as a special case of best-first search. The PDF has no A* section, no definition of admissibility, and no proof. The PDF stops after alpha-beta pruning.
- Chapter 1 has no propositional logic, entailment, validity, satisfiability, or model-checking material.
- The highest-yield Chapter 1 block is the intelligent agents section, pages 49-91. The highest-yield Chapter 2 block is search formulation and search strategies, pages 4-85. Treat pages 86-142 as medium priority.

**Suggested exam time:** Q1 18 minutes, Q2 20 minutes, Q3 10 minutes, Q4 10 minutes, review 2 minutes.

## 2. How to use this file

Use `STUDY_PLAN.md` for the full day. It covers both Rajani chapters, the paper questions,
and the two missing topics. Use this file as the answer key after the timed paper and as a
last recall check.

- **During the timed paper:** answer Q1 in 18 minutes, Q2 in 20 minutes, Q3 in 10 minutes,
  and Q4 in 10 minutes. Keep 2 minutes for review.
- **After the timed paper:** compare each answer with Section 3 of this file. Mark every
  missing definition, example, or proof step.
- **Before the exam:** use `reference/cheatsheet.html` and Section 4 of this file.

## 3. Model Answers

### Question 1: Define agent. Explain the kinds of agent program. [1 + 6 = 7]

**Definition (1 mark):**

An **agent** is anything that perceives its environment through **sensors** and acts on that environment through **actuators**.

A **percept** is the content that sensors perceive. A **percept sequence** is the complete history of all percepts received by the agent. The **agent function** maps a percept sequence to an action. The **agent program** implements the agent function on an **agent architecture**, which includes the computing device, sensors, and actuators.

A **rational agent** chooses the action that maximizes expected performance, based on the percept sequence and prior knowledge.

**Kinds of agent program (6 marks):**

**1. Simple reflex agent**

- It acts only on the current percept. It ignores percept history.
- It uses condition-action rules, such as "if the current square is dirty, then suck."
- It works when the environment is fully observable.
- It can loop forever in a partially observable environment. Randomizing its actions can reduce this problem.
- Example: a vacuum cleaner agent that sucks when the current square is dirty and moves otherwise.

**2. Model-based reflex agent**

- It keeps an internal state that records percept history.
- It uses a **transition model** for how the world changes and knowledge of how the agent's actions affect the world.
- This model lets it handle partial observability.
- Example: a robot that tracks its position after its wheels slip.

**3. Goal-based agent**

- It keeps a model of the world and a goal state.
- It searches or plans for an action sequence that reaches the goal.
- It is more flexible than a reflex agent, but it is less efficient.
- Example: a navigation agent that plans a route to a destination.

**4. Utility-based agent**

- It uses a utility function to measure how desirable each state is.
- It chooses the action that maximizes expected utility.
- It handles conflicting goals, trade-offs, and uncertainty.
- Example: a taxi agent trades off speed, safety, and fuel cost.

**5. Learning agent**

- It improves its performance through experience.
- It has four components:
  - **Learning element:** makes improvements.
  - **Performance element:** selects external actions.
  - **Critic:** gives feedback against a performance standard.
  - **Problem generator:** suggests exploratory actions.
- It can operate in initially unknown environments.
- Example: a game-playing agent that improves with practice.

```mermaid
flowchart TD
    A[Agent program] --> B[Simple reflex<br/>current percept + condition-action rules]
    A --> C[Model-based reflex<br/>internal state + world model]
    C --> D[Goal-based<br/>goal + search or planning]
    D --> E[Utility-based<br/>utility function + trade-offs]
    A -.-> F[Learning agent<br/>improves with experience]
```

*Figure 1. Agent programs in Chapter 1. Goal-based agents extend model-based agents. Utility-based agents add a utility function. A learning agent can improve any of these designs.*

### Question 2: Define a search problem. Compare DFS and BFS with a suitable example. [1 + 6 = 7]

**Definition (1 mark):**

A **search problem** is a formal description of a problem. An agent solves the problem by searching for a sequence of actions from an initial state to a goal state.

A search problem has these components:

1. **State space:** the set of all possible states.
2. **Initial state:** the state where the agent starts.
3. **Goal states and goal test:** the test that decides whether a state is a goal.
4. **Actions:** the set of actions available in a state.
5. **Transition model:** the result of applying an action in a state.
6. **Action cost function:** the numeric cost of applying an action.

For example, in the Romania road problem, states are cities. The initial state is Arad, and the goal is Bucharest. Actions are drives between cities. The transition model gives the destination city. The action cost is the distance between cities.

**Comparison (6 marks):**

| Basis | Breadth-First Search (BFS) | Depth-First Search (DFS) |
|---|---|---|
| Expansion order | Expands the shallowest node first | Expands the deepest node first |
| Frontier | FIFO queue | LIFO stack |
| Completeness | Complete if branching is finite | Complete for finite trees. Not complete for cyclic or infinite state spaces |
| Optimality | Optimal when every step cost is equal. Not optimal in general | Not optimal. It returns the first solution it finds |
| Time complexity | O(b^d) | O(b^m) |
| Space complexity | O(b^d) | O(bm) |
| Main strength | Finds the shortest solution in steps | Uses much less memory |
| Main weakness | Stores every node at a level | Can follow a long or infinite path |

Here, **b** is the branching factor, **d** is the depth of the shallowest goal, and **m** is the maximum path length.

**Example:**

Use this search tree with unit edge costs:

```mermaid
flowchart TD
    S((S)) --> A((A))
    S --> B((B))
    A --> C((C))
    A --> D((D))
    C --> G1[G1<br/>goal at depth 3]
    B --> E[E<br/>goal at depth 2]
    B --> F((F))
    classDef goal fill:#d4edda,stroke:#155724
    class G1,E goal
```

*Figure 2. Search tree example for BFS and DFS. Both G1 and E are goal nodes, but E is shallower than G1.*

- **BFS:** Visits S, A, B, C, D, E. It finds S-B-E with cost 2. This is the optimal solution.
- **DFS:** Visits S, A, C, G1. It returns S-A-C-G1 with cost 3 before it examines B. This solution is not optimal.

For this tree, b = 2, d = 2, and m = 3. BFS uses O(2^2) time and space. DFS uses O(2^3) time and O(2 × 3) space. The example shows the main trade-off. BFS finds the shallowest goal and costs more memory. DFS uses less memory and can return a deeper, more expensive solution.

### Question 3: State and prove that A* search with an admissible heuristic always finds an optimal solution. [3]

> This answer is not in the supplied Rajani chapters. It uses the standard A* formulation from Russell and Norvig, Artificial Intelligence: A Modern Approach, Chapter 3.

**Definitions:**

Let **g(n)** be the cost of the path from the initial state to node n. Let **h(n)** be the heuristic estimate of the cheapest cost from n to a goal. Let **h\*(n)** be the true cheapest cost from n to a goal.

A heuristic is **admissible** when:

```text
0 ≤ h(n) ≤ h*(n) for every node n
```

A* evaluates each node with:

```text
f(n) = g(n) + h(n)
```

A* expands the frontier node with the smallest f(n) value.

**Theorem:**

If a solution exists and h is admissible, A* search with a goal test on expansion finds a solution with optimal cost.

**Proof:**

Let **C\*** be the cost of an optimal solution. Assume A* selects a goal node **G2** for expansion, and suppose its path cost is **g(G2) > C\***.

Let **G1** be an optimal goal node with path cost **C\***. Before A* selects G2, at least one node **n** on the optimal path to G1 is still in the frontier. The root is on that path at the start. Each expansion along the optimal path adds the next node on that path to the frontier. Since A* selects G2 before G1, some optimal-path node must remain unexpanded.

The optimal prefix reaches node n, so **g(n) = g\*(n)**. By admissibility:

```text
h(n) ≤ h*(n)
```

Therefore:

```text
f(n) = g(n) + h(n)
     = g*(n) + h(n)
     ≤ g*(n) + h*(n)
     = C*
```

For the goal node G2, admissibility gives **h(G2) = 0**, because the true remaining cost is zero. Therefore:

```text
f(G2) = g(G2) + h(G2)
      = g(G2)
      > C*
```

Thus **f(n) ≤ C\* < f(G2)**. A* always selects the frontier node with the smallest f value. It must select n, or another node with f ≤ C\*, before G2. This contradicts the selection of G2.

Therefore, the first goal node that A* selects for expansion has cost C\*. A* finds an optimal solution.

**Graph-search caveat:** The proof above uses tree search. With graph search, an admissible but inconsistent heuristic can cause A* to discard a better path to a revisited state. To keep optimality, use a consistent heuristic or reopen the state when a cheaper path exists.

### Question 4: Explain entailment, validity, and satisfiability. How does model checking test KB ⊨ α? [3]

> This answer is not in the supplied Rajani chapters. It uses standard propositional logic from Russell and Norvig, Chapter 7.

**Definitions and examples:**

A **model** is a truth assignment that gives a true or false value to every propositional symbol.

- **Logical entailment:** **KB ⊨ α** means that every model in which KB is true is also a model in which α is true. KB entails α when α follows from KB in every possible world.
  - Example: Let KB = {P → Q, P} and α = Q. The only model of KB has P = true and Q = true. Q is true in that model, so KB ⊨ Q.
  - Counterexample: Let KB = {P → Q} and α = Q. The assignment P = false, Q = false satisfies KB but falsifies Q. Therefore KB does not entail Q.

- **Validity:** A sentence is valid when it is true in every model. A valid sentence is a tautology.
  - Example: P ∨ ¬P is valid. (P ∧ Q) → P is valid.
  - Relation: α is valid if and only if ¬α is unsatisfiable.

- **Satisfiability:** A sentence is satisfiable when it is true in at least one model.
  - Example: P ∧ Q is satisfiable. Set P = true and Q = true.
  - P ∧ ¬P is unsatisfiable. No model makes it true.

**Key relation:**

```text
KB ⊨ α  if and only if  KB ∧ ¬α is unsatisfiable
```

**Model-checking algorithm:**

```mermaid
flowchart TD
    A[Collect symbols in KB and α] --> B[Enumerate all 2^n truth assignments]
    B --> C{More models?}
    C -->|Yes| D{Model satisfies KB?}
    D -->|No| C
    D -->|Yes| E{Model satisfies α?}
    E -->|No| F[Return false<br/>counterexample found]
    E -->|Yes| C
    C -->|No| G[Return true<br/>KB entails α]
```

*Figure 3. Propositional model-checking algorithm. The algorithm stops when it finds a counterexample.*

Model checking enumerates models and searches for a counterexample.

1. Collect all propositional symbols in KB and α.
2. Enumerate all 2^n truth assignments for n symbols.
3. For each model:
   - If the model satisfies KB and falsifies α, return **false**. This model is a counterexample.
4. If no counterexample exists, return **true**. KB entails α.

```text
function MODEL-CHECK-ENTAILS(KB, α):
    for each model m over symbols(KB, α):
        if m satisfies KB and m does not satisfy α:
            return false
    return true
```

**Worked example:** Let KB = {P → Q, P} and α = Q.

| P | Q | P → Q | P → Q ∧ P | Q |
|---|---|---|---|---|
| False | False | True | False | False |
| False | True | True | False | True |
| True | False | False | False | False |
| True | True | True | True | True |

Only one row satisfies KB. In that row, Q is true. No row satisfies KB and falsifies Q. Therefore KB ⊨ Q.

**Complexity:** Propositional model checking takes O(2^n) time for n symbols. A recursive truth-table search can use O(n) space. It is sound and complete because it examines every model.

## 4. Final One-Page Recall Sheet

Before the exam, write these items from memory:

- **Q1:** Agent definition, percept, percept sequence, agent function, agent program, rationality, and five agent programs with one example each.
- **Q2:** Six search-problem components, BFS/DFS table with seven rows, and the tree example with BFS and DFS traces.
- **Q3:** Definition of admissible heuristic, f(n) = g(n) + h(n), theorem, frontier-node argument, contradiction, and graph-search caveat.
- **Q4:** Definitions of entailment, validity, and satisfiability with one example each, KB ⊨ α iff KB ∧ ¬α is unsatisfiable, model-checking steps, and O(2^n) complexity.
