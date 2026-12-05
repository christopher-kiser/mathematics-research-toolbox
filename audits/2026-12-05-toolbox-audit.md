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
