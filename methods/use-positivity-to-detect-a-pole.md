# Use positivity to make a hidden pole detectable

**Use when:** A hypothetical counterexample would produce a pole of a transform. You can bound the original remainder above, but a two-sided bound seems harder.

## The move

1. Suppose the real remainder \(f(t)\) eventually satisfies \(f(t)\le C e^{at}\). Form the nonnegative tail \(g(t)=C e^{at}-f(t)\) for \(t\ge T\). Choose T ≥ 0. Take both functions to be locally integrable and their Laplace transforms to converge far enough to the right. Omitting a finite interval adds an entire function.
2. Write \(H(s)\) for the transform of \(f\). In the original convergence region the transform of \(g\) is \(C/(s-a)-H(s)\), up to an entire term. For this version of the argument, require a single meromorphic continuation on the connected half-plane Re(s) > a that agrees with the transform on a right half-plane. A version restricted to a box needs a separate check that it contains every real point where the convergence boundary could lie and is connected to the initial equality region. Subtracting the envelope cannot erase a pole strictly to the right of \(a\).
3. By Landau's lemma, a finite convergence boundary for the nonnegative tail must have a singularity at its **real** boundary point. In particular, if the formula for \(H\) is regular on the real axis to the right of \(a\), the convergence boundary cannot lie there.
4. There is a useful stronger check: even if \(H\) has real poles, simple poles whose residues are strictly positive are harmless for this argument. The corresponding residue of the transform of \(g\) would be negative. Approaching that real pole from the right would make the transform negative, impossible inside its convergence region. This check does not cover arbitrary higher-order poles.
5. Once the convergence boundary is at most \(a\), the integral defines a holomorphic function on \(\operatorname{Re}s>a\). Its agreement with the continued formula rules out the hypothetical pole there, provided the target contribution was not canceled in that formula.

## Why the real axis controls the boundary

At a real point \(s_0\) inside the convergence region, the Taylor series of \(G(s_0-z)\) has coefficients \(\int_T^\infty t^n g(t)e^{-s_0t}\,dt/n!\), all nonnegative if \(T\ge0\). If the formula extended holomorphically across the real convergence boundary, take \(s_0\) close enough to that boundary that the Taylor disk extends strictly to its left. At a positive real \(z\) in that disk, monotone convergence identifies the finite Taylor sum limit with \(\int_T^\infty g(t)e^{-(s_0-z)t}\,dt\). This is convergence to the left of the boundary, a contradiction.

## Hand-checkable control

The signed function \(h(t)=e^t\cos t\) on \(t\ge0\) has transform \((s-1)/((s-1)^2+1)\) for \(\operatorname{Re}s>1\). It has poles at \(1\pm i\), but its continuation has no real pole. For the nonnegative version \(e^t(1+\cos t)\), the transform additionally has \(1/(s-1)\), a real pole of residue \(+1\). Direct integration of the constant and cosine terms gives those formulas (for the cosine term, take the average of \(1/(s-1-i)\) and \(1/(s-1+i)\)). At \(s=2\), the two transforms are \(1/2\) and \(3/2\). This is a counterexample to dropping the sign condition, not a model for the number-theoretic estimates.

## Source and limits

[Rubinstein's outline, Lemma 1.1 and Theorem 3.2](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf) applies this classical mechanism to a smoothed prime remainder. With \(y=e^t\), the Mellin weight \(y^{-s}\,dy\) shifts the Laplace argument by one. Subtracting the remainder from the upper envelope gives a nonnegative integrand. In the chosen twist's box the original transform's possible real poles have the favorable residue sign; the selected twist also leaves the target residue visible. See the pinned Lean declaration [New.LFunction_ne_zero_of_primeRemainder_le](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/Criterion.lean#L32-L85). This is the detection step, distinct from choosing the twist or proving the upper bound. The source statements were inspected; this entry is not an independent replay or proof of RH.

**Failure tests:** Check eventual positivity, the correct transform variable and pole sign, and the whole real interval where the convergence boundary could sit. An unavoidable positive-residue pole of the nonnegative transform there invalidates the exclusion. A pole that cancels in the transform is not evidence even if the rest of the argument works.
