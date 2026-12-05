# Move a sign test to an integrated tail

**Use when:** A weighted integral is the quantity you need, but the natural integrand changes sign. Before trying to prove a false sign claim, see whether integrations by parts give a weaker sufficient condition.

## Where we used it

In [BSD-L006](https://github.com/christopher-kiser/birch-swinnerton-dyer-research/blob/main/lemmas/BSD-L006-integrated-cancellation-budget.md) and [BSD-005](https://github.com/christopher-kiser/birch-swinnerton-dyer-research/blob/main/proofs/BSD-005-cm-226-analytic-rank.md), the modular kernel and its first tail did not keep the desired sign on the whole domain for the single CM curve E₂₂₆. In logarithmic coordinates the twice-integrated tail provided a positive certificate for the relevant second derivative. The project records rigorous interval checks and a separate infinite-tail estimate. This is one curve, not a uniform rank-two result or an externally reviewed novelty claim. **Do not target universal twice-integrated-tail positivity in Zywina's family:** [BSD-C004](https://github.com/christopher-kiser/birch-swinnerton-dyer-research/blob/main/counterexamples/BSD-C004-family-integrated-tail-obstruction.md) reports negative values at one point on an infinite admissible subfamily. The finite certificate was rerun; passage to actual curves uses the separate local-sign argument in BSD-L008. This rules out a universal pointwise shortcut, not the full signed integral test, nonvanishing of the second derivative, or BSD.

## The move

1. Derive the identity for the actual target with all boundary terms, weights, and integrability conditions. In a model on [0,∞), set A(t) = ∫ₜ∞ f(s) ds and B(t) = ∫ₜ∞ A(s) ds. With sufficient absolute integrability, e.g. ∫₀∞ (1+s²)|f(s)| ds finite, Fubini gives ∫₀∞ t²f(t) dt = 2∫₀∞ B(t) dt.
2. Keep a case where the original sign test is known to fail. Test the smallest number of integrations useful for the target. Use certified enclosures over whole intervals, not sample points, and separately bound the infinite tail.
3. If B changes sign too, a weighted positive-minus-negative budget can still suffice. If the identity or a provable strict margin fails, archive the failure. Do not integrate again without verifying the resulting weight and boundary terms.

## Worked control

Let B(t) = exp(−t)((t−2)² + 1/4), A = −B′ and f = B″. The decay makes these the required tails. B is positive everywhere but A(3) = −(3/4)exp(−3), and f(4) = −(7/4)exp(−4). The weighted integral is nevertheless 2∫ B = 9/2, using ∫ exp(−t) dt = 1, ∫ t exp(−t) dt = 1 and ∫ t² exp(−t) dt = 2, all from 0 to ∞.

## Where it transfers, and where to stop

Useful for weighted transform derivatives or moment estimates, including future analytic projects. Do not assume sign improvement at every order or for any family. The new move is an exact identity for one weighted integral; the existing toolbox entry about positivity and real-axis poles concerns a different obstruction.
