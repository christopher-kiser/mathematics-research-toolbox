# Toolbox audit — 2026-12-05

**Baseline:** `17ef5557d9457f0fa8fad7818193ee841a018462`. Scope: all 13 method notes and their worked examples, the index, the Zywina membership checker, and the included P versus NP snapshot's documentation and runnable checks. Separate live research repositories were not edited.

## Corrections

- **Boundary summaries:** Repaired the corrupted bit-count formula. State explicitly that the lower bound is for an exact deterministic fixed-width interface counting all information the decoder sees. It does not transfer automatically to randomized or unrestricted solvers.
- **Repetition:** A single loss does not prove that every later stopping point loses. The toy example's marginal gains decrease, but a general application needs that property or a bound on later cumulative gains.
- **Laplace positivity:** Made the continuation domain and matching-to-the-transform requirements explicit. At genuine simple real poles the relevant residue sign must be strictly positive for the original transform, making the subtracted pole's residue negative.
- **Hodge trace:** Identified the rational trace and the equal multiplicities that make the scalar part disappear. This still tests only an action known to have the required form; it does not produce an algebraic correspondence.
- **BSD integrated tail:** Linked the actual-family negative control. A pointwise loss does not determine the signed integral or analytic rank. Neither the original inadmissible pair nor a successful small example supports extrapolation.
- **SAT snapshot:** Specified the binary-tree hypothesis and corrected reproduction paths relative to the toolbox layout. Linked two citations directly to their publisher/archive.

## Checks performed

- All 13 methods received a line-by-line review. Recomputed the small arithmetic controls (valuations, congruences, integer budgets, projector moments, half-plane transform examples, summary collision, trace, matrix kernel, weighted cancellation and family membership).
- Replayed `node checks/zywina-family-membership.js`: rejects (11,6), accepts (659,12), verifies both exact point substitutions. The arithmetic rank conclusion relies on Zywina's Theorem 1.2; this is not a test of analytic rank.
- Ran the four commands in the SAT snapshot README and the sample dispatcher command. All passed, including the 1,090 ordered subspace triples / 16,301 pairs and the 3,178 core decisions. Notebook saved outputs were inspected, not rerun.
- Reran BSD-C004's published-in-repo finite script: 5,000 coefficients, 540 bins, upper bound about −0.7118076666, exact comparison below −1/2 passed. The finite check does not certify the family argument by itself. See [the separate number-theoretic bridge](https://github.com/christopher-kiser/birch-swinnerton-dyer-research/blob/main/lemmas/BSD-L008-prescribed-local-signs.md).
- Checked all relative link targets and the linked GitHub resources at audit time. Consulted the cited source statements for the methods and key replay claims. The audit is not an independent reproduction of every cited theorem, a full Lean replay, or a novelty review.

## Reuse rule

When an example depends on a theorem's family, test every hypothesis in executable form where possible. Keep a known invalid example as a required failure. Use failed controls to retire a claim, not quietly change what a passing check means.

## Follow-up: BSD family membership behind the integrated-tail obstruction

The original audit reran the finite certificate. This follow-up checked the separate bridge in [BSD-L008](https://github.com/christopher-kiser/birch-swinnerton-dyer-research/blob/main/lemmas/BSD-L008-prescribed-local-signs.md) against [Tao–Ziegler, Theorem 1.3](https://arxiv.org/pdf/math/0610050#page=3) and [Zywina, Theorem 1.2 and §4](https://arxiv.org/pdf/2502.01957). Fix the finite prime set and its nonzero residue conditions first. CRT gives a reduced residue class modulo D; primes in that class above any fixed cutoff have positive relative density. The three integer polynomials 0, 16D²k², and 25D²k² vanish at zero. The theorem gives a positive shift k and hence n=Dk; all three family primes are in the class. Taking the cutoff arbitrarily high gives unbounded conductor through the three bad primes. This does not prescribe infinitely many signs on one curve.

At the chosen good primes, substituting x=mX yields the fixed cubic multiplied by m³, so the trace changes by the quadratic character of m. In the minimal models, the reduction at 2 is cuspidal (a₂=0); at 3 the node has tangent slopes squaring to the nonsquare m=2 mod 3 (a₃=−1). The local checks support the use of the finite coefficient prefix in [BSD-C004](https://github.com/christopher-kiser/birch-swinnerton-dyer-research/blob/main/counterexamples/BSD-C004-family-integrated-tail-obstruction.md). These checks use the cited rank theorem, not an independent replay of its full 2-descent or Tate algorithm. The signed global integral and analytic rank of this subfamily remain undetermined.

Exact finite controls at n=660: all three prime entries in each row were trial-division tested and reduced to 11 modulo 24. The traces are p+1 minus the direct count of points, including infinity, on y²=x(x²−5Px+4PQ).

| m | P=m+16n² | Q=m+25n² | #E(F₅) | #E(F₁₁) | (a₅,a₁₁) |
|---:|---:|---:|---:|---:|---:|
| 1523 | 6971123 | 10891523 | 4 | 16 | (2, -4) |
| 4139 | 6973739 | 10894139 | 8 | 16 | (-2, -4) |
| 5939 | 6975539 | 10895939 | 8 | 8 | (-2, 4) |
| 6203 | 6975803 | 10896203 | 4 | 8 | (2, 4) |

The four examples show local flexibility inside the genuine arithmetic-rank-two family. They do not by themselves establish arbitrary finite local freedom, or serve as verified witnesses for the full 5,000-coefficient condition.
