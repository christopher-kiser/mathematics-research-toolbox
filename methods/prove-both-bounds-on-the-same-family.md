# Prove both bounds on the same family

**Use when:** Two routes appear to pin down an unknown, but one proves a lower bound on one class and the other proves an upper bound on a different class, or only on tested cases.

## The move

1. Write an explicit membership predicate for the chosen family. Record the domain, exceptional parameters, assumptions, and exact conclusion of each theorem. Two infinite families need not share even one element.
2. On that **same** family, specify the missing bound with its quantifiers. If proving a signed quantity (M(t)>0) by approximation, split it as a certified main lower bound minus a certified error upper bound. Track a natural positive scale, including dependence on the family parameter. The difference must be strictly positive at every parameter claimed; it need not be bounded away from zero unscaled.
3. Test the likely worst regime first, including the points where the normalization or tail estimate is weakest. Fix the hypothesis and stress cases before the run. If the proposed bound fails, save the smallest failure and repair the lemma, not the dataset.

## Worked control

The bounds `main(n) = 1/n` and `error(n) = 1/n^2` give a positive margin at every integer `n ≥ 2`. The raw margin tends to zero, but its value divided by (1/n) is at least (1/2). Requiring a uniform positive raw gap would reject a valid argument. Checking the first few values alone would not prove either gap.

## Apply to BSD

Use the explicit family in [Zywina, Theorem 1.2](https://arxiv.org/pdf/2502.01957): take positive (m,n) such that (m,m+16n^2,m+25n^2) are all primes congruent to 11 modulo 24. The theorem gives arithmetic rank two; the paper computes root number +1 on this family. A first reproducible valid input is `(m,n) = (659,12)`, with primes 659, 2963, 4259, all congruent to 11 modulo 24; the model is `y^2 = x^3 - 14815*x^2 + 50477668*x`. Exact integer checks verify primality, congruences, and that `(2963, 213336)` and `(5184, 53424)` lie on the model; arithmetic rank two uses the theorem, not the substitutions. Correction: the former illustrative pair (11,6) was inadmissible because 911 is 23 modulo 24. The [exact membership check](../checks/zywina-family-membership.js) now tests every prime and residue, and includes the old pair as a required failure.

Now port just the analytic certificate structure from [BSD-005](https://github.com/christopher-kiser/birch-swinnerton-dyer-research/blob/main/proofs/BSD-005-cm-226-analytic-rank.md). Do not transplant constants or assume a tail sign for the new curves. The practical next test is whether a rigorous bound certifies `L''(E,1) != 0` on the new input using its own conductor, coefficients and tail bound; then seek a proof of a strictly positive normalized margin uniformly in the admissible parameters. Root number +1 controls parity, not nonvanishing. [Naccarato's conditional twist result](https://arxiv.org/abs/2611.21447) allows analytic rank 2 or 4 under GRH, and does not supply that missing bound for Zywina's family.

**Status:** Corrected family membership and point substitutions checked with integers. No analytic certificate computed for this particular example, no uniform nonvanishing or all-prime Sha result claimed.

## Step 07: stress-test the family, not just individual examples

[BSD-L008](https://github.com/christopher-kiser/birch-swinnerton-dyer-research/blob/main/lemmas/BSD-L008-prescribed-local-signs.md) uses CRT and the dense-subset polynomial progression theorem of Tao–Ziegler to prescribe finite good-prime signs relative to a fixed curve on an infinite subfamily of Zywina's exact-rank-two curves. Choose all local conditions before invoking the existence theorem. [BSD-C004](https://github.com/christopher-kiser/birch-swinnerton-dyer-research/blob/main/counterexamples/BSD-C004-family-integrated-tail-obstruction.md) fixes a 5000-coefficient prefix, then bounds every unspecified coefficient's contribution with an explicit infinite remainder. The exact executed certificate proves a negative twice-integrated tail on infinitely many actual rank-two curves. This falsifies a proposed sufficient pointwise positivity condition, not the BSD conjecture. The small example above is not claimed to be part of that prescribed subfamily.

**Reusable move:** when a local-to-global existence theorem allows finitely many local choices, choose an adversarial finite pattern, certify the target with a bound uniform over all admissible completions, and only then realize the pattern in the genuine family. Record which existence theorem and quantifiers are needed; a merely formal coefficient pattern is not a counterexample in the original domain. No novelty claim; external review pending.

## Step 08: track mass on a shrinking domain before passing to a limit

[BSD-L009](https://github.com/christopher-kiser/birch-swinnerton-dyer-research/blob/main/lemmas/BSD-L009-shrinking-core-defect.md) is a worked control of a uniformity failure on genuine curves. Match successively longer coefficient prefixes to the positive level-24 eta product while the arithmetic rank stays two and the conductor is chosen arbitrarily large. For cutoff K and delta=4 log(K)/K, the entire exterior L1 error is at most 2/(K^3 log K), yet the exact central-value identity forces the signed integral on [c,delta] to converge to the negative of the fixed positive reference L-value. The shrinking interval is not negligible. With the stated conductor growth choice, even the normalized logarithmically weighted exterior budget grows as C log(1/delta)+O(1); its compensating core is still uncontrolled.

**Reusable move:** combine a conserved exact total with a controlled exterior limit to quantify the signed mass that must accumulate in the omitted region. A shrinking domain does not by itself justify dropping its integral. Before changing limits or differentiating, prove uniform integrability for the actual weighted integrand, or explicitly account for the defect and its moving scale. Distinguish a signed defect on a specified test-function class from weak convergence of finite signed measures. Use this as a falsifier of an attempted uniform estimate, not as evidence for the underlying conjecture. The worked result uses cited existing arithmetic theorems and an independent elementary tail argument; external review and novelty checks pending.
