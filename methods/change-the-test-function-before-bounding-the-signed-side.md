# Change the test function before bounding the signed side

**Use when:** An exact identity is available for a family of test functions, and the signed terms of the current test are hard to control. Instead of estimating the old weighted sum, ask whether a new admissible weight can prove the same conclusion more cheaply. This is not integration by parts: it redesigns the certificate rather than preserving the old weighted sum.

## Steps

1. State the exact formula with its admissibility, convergence, and normalization. For a centered analytic-rank bound, require $h(0)=1$ and, under GRH for the **target** $L$-function, $h(t)\ge0$ on the real zero ordinates. Each central zero contributes one, counting multiplicity. For an unconditional application, justify the signs at all relevant complex zero arguments, or bound the off-line contribution; real positivity alone is insufficient.
2. Suppress certified troublesome modes with an admissible test. If an ordinate is only enclosed, bound the residual over its whole enclosure rather than claiming exact vanishing. Do not identify an auxiliary determinant root with a zero of the target $L$-function without a theorem.
3. Compute the new right-hand side, not the old one with terms removed. Compact Fourier support limits the prime powers, but a wider support can sharply increase the work. Include the conductor and gamma terms, prime powers at bad primes, and rigorous error. Compare against the unmodified test before doing a larger computation.

## Exact control

With Fourier convention $\widehat h(\xi)=\int_{\mathbb R} h(t)e^{-2\pi it\xi}\,dt$, set
$$s(t)=\left(\frac{\sin(\pi t/2)}{\pi t/2}\right)^4,\qquad h(t)=s(t)\cos^2(\pi t),$$
with continuous values at zero. Both are even, nonnegative for real $t$, and equal to one at zero. The baseline $s$ has values $64/\pi^4$ and $64/(81\pi^4)$ at $1/2$ and $3/2$; $h$ vanishes at both and their negatives. The Fourier support of $s$ lies in $[-1,1]$ by four convolutions supported in $[-1/4,1/4]$. Since $\cos^2(\pi t)=(1+\cos(2\pi t))/2$, the new transform has shifts $0,\pm1$, with support in $[-2,2]$. A zero weight therefore comes at a real cost: in a normalization in which prime powers appear at $\xi=\log(p^k)/(2\pi)$, the cutoff grows from $e^{2\pi}$ to $e^{4\pi}$. For $|t-1/2|\le\delta$, the new weight is at most $\pi^2\delta^2$ on the real axis. For a same-budget control, use $b(t)=(\sin(\pi t)/(\pi t))^4$ with $b(0)=1$ and Fourier cutoff $2$. Then $b(1/2)=16/\pi^4$ and $b(3/2)=16/(81\pi^4)$, while $b(1)=0$ and $h(1)=16/\pi^4$. Redesigning the weight suppresses some modes and can amplify others even with the same cutoff. This toy says nothing about the actual zeros or net bound of a particular curve.

## Sources and scope

[Bober, §2](https://arxiv.org/pdf/1112.1503) uses a normalized band-limited squared sinc test for conditional elliptic analytic rank bounds. [Booker, §3](https://arxiv.org/pdf/math/0507502) uses families of even band-limited tests in explicit-formula computations. The toy is a worked illustration, not a novelty claim.

**BSD use: fixed-curve diagnostic only unless stronger inputs are proved.** Under GRH for an even-sign elliptic $L$-function, a certified right-hand side strictly below four forces analytic rank at most two. To get equality, verify a separate analytic lower bound; arithmetic rank two alone is not that bound. All copies of a central zero get unit weight: it is impossible to turn down just two extra copies while retaining the first two. This does not produce an extra Selmer class, does not bound the currently parked signed Gaussian sum in the BSD project, does not prove that its auxiliary modes are the desired zeros, and does not give uniform margins over unbounded conductors. Use for a fixed-curve comparison or a distinct explicitly conditional project, not as evidence that the current prize gap has been narrowed. Stop if a smaller complete bound cannot beat the baseline or if the sign assumptions do not hold at the intended scope.
