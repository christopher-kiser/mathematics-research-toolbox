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

## Price the missing directions before completing a basis

**Trigger:** A comparison holds for whole-space volume, but the family with useful bounds spans only a subspace. A small codimension alone does not make completion cheap.

Write $G(V)$ for the Gram determinant of a list $V$. Complete the given independent vectors $Y$ to a basis $B=(Y,Z)$ of the domain by adding $q$ vectors. For an injective complex linear map $T$, in orthonormal domain coordinates, $G(TB)=|\det B|^2\det(T^*T)$. Comparing two maps on the **same full basis** cancels the basis factor. On $Y$ alone the ratio only compares the restrictions to its span.

To recover a bound from the original list, let $P$ project orthogonally onto the span of $TY$. Gram elimination gives $G(TB)=G(TY)G((I-P)TZ)\le G(TY)\prod_j\|Tz_j\|^2$. If every added squared norm is at most $e^L$, completion costs at most $qL$ in the logarithmic upper bound. Prove the estimate in every required embedding. Projection may improve a real or complex bound without preserving integrality. Charge clearing denominators separately: scaling all $q$ added vectors by $\gamma\ne0$ contributes $|\gamma|^{2q}$ to the Gram determinant, and the inverse factor must be accounted for when undoing the scaling.

**Exact control.** In $\mathbb R^2$, compare $T=\operatorname{diag}(2,1)$ to $I$ on $Y=(e_2)$. The ratio is $1$. Append $z=3e_1+4e_2$. The full Gram matrices for $I$ and $T$ have diagonals $(1,25)$ and $(1,52)$, with off-diagonal entry $4$ in both. Their determinants are $9$ and $36$; the whole-space ratio is $4$. On the $T$ side the bound is $36\le52$, and projecting away $4e_2$ recovers the exact factor $36$. Replacing $3$ by $0$ breaks the basis condition and gives zero determinants.

**Source and limits.** [Rubinstein §§8 and 14(1)–(2)](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf#page=40) explains why the nearly spanning short family must be completed. The pinned [Lean theorem and proof](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/TwistedLattice.lean#L467-L509) separates $q(b_{\rm short}+b_{\rm denom})$ from the original index cost $2\delta$ and the whole-space volume budget $b_{\rm volume}$. The exact control illustrates the linear algebra; it does not prove the source's arithmetic existence or height estimates.

**Stop:** If no complement satisfies both budgets, or the cost consumes the margin, the whole-space identity cannot yield the desired bound by this route. When comparing operators on a nearly spanned cohomology space, use this to locate the unpaid cost, not to infer that a linear complement is an algebraic cycle.

## Failure tests

- The bridge holds on the full space but fails on the uncompleted subspace.
- A comparison denominator can vanish, or a prime outside the advertised support carries an uncharged denominator.
- Local bounds are individually finite but do not combine into the required global budget.
- Changing the witness silently changes the basis, target, or normalization in the global identity.

**Distinction:** [Measuring the same object two ways](measure-the-same-object-two-ways.md) tells you to find independent estimates. This method tells you when the local representations inside one estimate may vary. Unlike [choosing one auxiliary parameter after fixing the target](choose-the-auxiliary-after-the-target.md), it does not require one common witness, only an exact bridge to one common object.
