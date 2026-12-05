# Project onto the one missing direction

**Use when:** Most of a target space is already accounted for and many proposed constructions may only reproduce the known part.

## The move

1. State the target space (V) and the known subspace (W). Choose a linear functional vanishing on (W) but not on the desired missing direction. When (W) has codimension one, its kernel can be exactly (W).
2. Run the functional on cheap exact examples and candidate outputs before investing in a larger construction. For a composition or group average, compute the functional after the complete operation, with signs and multiplicities.
3. A nonzero value certifies an output outside (W) **once** the output is proved to belong to (V) and is of the required type. A zero value on one output rejects that output only. To reject a recipe, prove every allowed output lands in the kernel.

## Worked control: the quadratic K3 target

On the rank-12 transcendental space in [Hodge-001](https://github.com/christopher-kiser/hodge-conjecture-research/blob/main/STATUS.md), the candidate Hodge action is (F=aI+bJ), where (J^2=7I). Here `Tr` is the rational linear trace on the rank-12 space. It has dimension six over the quadratic field, so the two conjugate eigenvalues of `J` occur with equal multiplicity and `Tr(J)=0`. Thus `Tr(JF)=84b` and `Tr(F)/12=a`. Example: (F=3I+2J) gives `Tr(JF)=168`, while (3I) gives zero. Adding any scalar does not affect the test. For a toy averaging failure, conjugate coefficient pairs `(a,b)` and `(a,−b)` sum to `(2a,0)`; checking the ingredients alone would miss the cancellation.

## Apply to Hodge

For the next actual genus-two-pencil candidate, write its induced action on (T) after all pushforwards, pullbacks, or averaging required by the construction. Compute the signed coefficient (b) exactly. If the geometry forces paired terms, prove that pairing and its multiplicities instead of assuming conjugate cancellation. If (b=0), change the construction rather than count more scalar examples. If `b ≠ 0`, audit the existence and algebraicity of the correspondence and its field of definition, then separately justify any transfer to another surface. [Buskin's theorem](https://arxiv.org/abs/1510.02852) applies to rational Hodge **isometries** between K3 surfaces, not to an arbitrary self-adjoint (J) with (J^2=7I).

**Status:** The elementary trace criterion is reusable, not a new Hodge case. The matrices are controls, not constructed algebraic cycles.
