# Break a summary with one common completion

**Use when:** A proposed solver saves only a compressed summary of each partial problem, or a proposed invariant appears to capture all the information needed later.

## The move

1. State the interface precisely: a partial input `P`, its summary `s(P)`, admissible continuations `C`, and the exact output required for `P+C`. Include every piece of state actually available to the algorithm.
2. Find two partial inputs with `s(P) = s(Q)`. Use the **same** admissible completion `C` on both. If the required outputs differ, no exact rule using only that summary and the completion can work.
3. Minimize the example, then repair the summary or abandon it. If a family of `M` partial inputs is pairwise distinguishable by admissible common completions, a deterministic exact fixed-width summary using `b` bits must satisfy `2^b ≥ M`, so `b ≥ ceil(log₂ M)`. The distinguishing completion may depend on the pair. Include all metadata or side information available to the decoder in the interface; this argument alone says nothing about randomized summaries.

## Worked control

Two boundary bits (x,y) allow either the even assignments ({00,11}) or the odd assignments ({01,10}). Both partial problems have two solutions and identical single-bit counts. The common completion (x=0,y=0) leaves one solution for the even case and zero for the odd case. Keeping `x XOR y` repairs this example; the example does not prove one extra bit repairs every case.

## Apply to P vs NP

Take the next summary actually proposed for the [projected-SAT solver](https://github.com/christopher-kiser/P_VS_-NP_Research/blob/main/research/137-subexponential-in-five-neighbor-count.md). Enumerate small admissible pieces by their full state keys and look for two pieces with the same key that differ on a single boundary assignment. Try pinning that assignment with a legal completion. Preserve the exact clause-width and degree conditions in the combined instances; if pins are illegal, the example only tests an abstraction. Compare first with the solved hidden-graph family in the project README. This is a falsifier for a particular summary model, not a lower bound on all SAT algorithms or evidence that P differs from NP.

**Source and lineage:** The distinguishing-continuation idea is classical, as in [Nerode, Linear Automaton Transformations](https://doi.org/10.1090/S0002-9939-1958-0135681-9). This entry transfers the idea to partial constraints; it claims neither a new theorem nor a new SAT counterexample.
