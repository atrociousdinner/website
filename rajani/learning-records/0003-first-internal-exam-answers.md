# First internal exam answers and the missing traversal diagram

The two first internal exam question pages cover utility-based agents, episodic versus
sequential environments, the Wason card task, propositional translation, and BFS/DFS
traversal. Lesson 17 holds the full answers, and the matching topic lessons now carry the
same exam answers.

The Markdown question files did not preserve readable labels below the tree root `A`.
Lesson 17 first used an illustrative tree and kept the missing labels as a blocker.

## Tree labels confirmed

The user later supplied the missing children. `E` has `J` and `K`. `F` has `L` and `M`.
`G` has `N` and `O`. Lesson 17 now shows the full exam tree with exact sequences:

- BFS to `M`: `A, B, C, D, E, F, G, H, I, J, K, L, M`
- DFS to `N`: `A, B, D, H, I, E, J, K, C, F, L, M, G, N`

Lesson 05, the index, the cheat sheet, and the notes use the same tree and sequences.
