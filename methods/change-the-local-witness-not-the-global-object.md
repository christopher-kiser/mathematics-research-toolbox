# Change the local witness, not the global object

**Use when:** Different primes, embeddings, or boundary tests make different representations easy to analyze, but your final identity or inequality applies to one object.

## How to use it

1. Fix the global object and prove it is nonzero. If the argument starts with partial data, specify the completion and what it costs before comparing representations.
2. At each place, choose a convenient witness. Write an exact bridge back to the fixed object, for example $D=A_pR_p$. The witnesses do not need to agree across places. The value recovered from them must be the same $D$.
3. Bound the witness and its correction in the local measurement. For valuations, that means $v_p(D)=v_p(A_p)+v_p(R_p)$, with denominator contributions carrying their actual signs. Track any normalization and bound the sum of the losses. Include the exceptional places and justify the bound outside the listed support.
4. Apply the global identity to the recovered object, not to the family of witnesses. Compare that result with the independent bound on the very same object.

## Worked example: a rational product formula

Fix $D=12$. At 2 use $D=8(3/2)$, yielding $v_2(D)=3-1=2$. At 3 use $D=9(4/3)$, yielding $v_3(D)=2-1=1$. The factorization $12=2^2\cdot3$ also verifies that all other valuations are zero. The product formula recovers $|D|=2^2\cdot3^1=12$. Dropping the corrections would patch together valuations from 8 and 9 and give 72, which is not the fixed $D$. This example is arithmetic bookkeeping, not an example of theta lifting.

## In the shortened Alpöge–Claude argument

[Rubinstein’s outline, §14, especially steps (1), (2), and (6)](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf) completes the independent forms to one basis and keeps the Gram determinant of the untwisted lifts of that basis fixed. A twist can depend on the prime-adic embedding. On the completed basis the common basis determinant cancels from the untwisted-to-twisted ratio. The exact identity uses three factors: the scaled twisted Gram determinant, the inverse scaling for the added vectors, and the whole-space volume ratio. The local bounds apply to these factors; the product-formula step applies after their product has been identified with the same untwisted determinant at every embedding.

The pinned Lean theorem [`covolume_add_index_nonneg`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/TwistedLattice.lean#L408-L469) shows the change from a varying family to a constant one. In its integrality step the same chosen twist must work at the embedding and its conjugate; the index cost carries a factor of two. The compact argument inspected here does not independently rederive the denominator and volume bounds used to choose the twists or replay the full Lean proof.

## Failure tests

- The bridge holds on the full space but fails on the uncompleted subspace.
- A comparison denominator can vanish, or a prime outside the advertised support carries an uncharged denominator.
- Local bounds are individually finite but do not combine into the required global budget.
- Changing the witness silently changes the basis, target, or normalization in the global identity.

**Distinction:** [Measuring the same object two ways](measure-the-same-object-two-ways.md) tells you to find independent estimates. This method tells you when the local representations inside one estimate may vary. Unlike [choosing one auxiliary parameter after fixing the target](choose-the-auxiliary-after-the-target.md), it does not require one common witness, only an exact bridge to one common object.
