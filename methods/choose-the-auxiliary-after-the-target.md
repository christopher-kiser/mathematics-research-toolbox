# Choose the auxiliary parameter after fixing the target

**Use when:** A transformation exposes the signal you want but also adds terms that could cancel it. You have a family of transformations and only need one clean choice for each fixed target.

## How to use it

1. Fix the hypothetical counterexample and the whole region where an unwanted term could interfere. Include any region needed by the argument that will detect the signal, not just the point in question.
2. Define a parameter as bad if **any** unwanted term can interfere there. Find a single admissible parameter outside the union of the bad sets. One good choice for each nuisance separately does not give a common choice.
3. Check that the chosen transformation preserves the target contribution and that no remaining terms can cancel it. Only then apply the bound or detection argument with this parameter held fixed.
4. Write the quantifiers explicitly. If you have “for each fixed parameter, for all sufficiently large scales,” you may select the parameter and then take the scale large. You cannot silently let the parameter vary with the scale.

## Worked example

Fix a cutoff of 20. Choose an integer $d$ from 1 through 100 that exceeds 20 and is neither a square nor a cube. At most $20+10+4=34$ choices are excluded, even counting overlaps twice. For instance, 21 satisfies all three tests. If instead the two bad sets were the odd and the even choices, each would be avoidable alone but their union would cover everything. The calculation illustrates joint avoidance, not the analytic part of the proof.

## In the shortened Alpöge–Claude argument

Fix a hypothetical zero $\rho$ with real part greater than $1/2$. Choose $\beta$ between $1/2$ and its real part and set the height to $|\operatorname{Im}\rho|$. The proof needs one prime $d$ in the required residue class for which **every** relevant quadratic twist is zero-free in the fixed box. It rules out all candidates being bad: the bad-prime count has power exponent strictly below one, which would make the sum of $(\log p)/p$ over those primes converge, whereas the sum over the admissible class diverges. The chosen box also covers the relevant real interval for the positivity argument. The surviving untwisted zero orders enter with the same sign in the numerator of the residue formula. The eventual one-sided estimate is then used for that fixed $d$; a uniform threshold across all primes $d$ is not required.

This is an explanation of the choice and why it defeats cancellation, not an independent derivation of the zero-density estimate or a complete proof of RH.

## Failure tests

- You can find a good parameter for each contaminating term, but no common good parameter.
- Selecting the parameter also removes or changes the target signal.
- The bad-set bound does not cover the needed region, admissibility condition or union.
- The large-scale estimate is only pointwise in the parameter, but the proposed use changes that parameter with the scale.

Sources: [Rubinstein's outline, §§3–4](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf), [one-sided criterion](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/Criterion.lean#L32-L85), and [common good-prime selection](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/QuadraticTwist.lean#L750-L796).
