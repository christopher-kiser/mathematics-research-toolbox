# Pull the test back through the kernel

**Use when:** You only need a specified pairing of the output, and computing the whole output is expensive or uses a representation that hides the relevant arithmetic.

1. Write the output as an actual kernel operator and name the test, its pairing and its measure. Write the common integrand or summand before exchanging the order. For integrals, justify the exchange on the actual domain (for example by absolute integrability); for a regularized quantity, prove a compatible regularized identity instead.
2. Evaluate the test against the kernel first. In the real finite case, if the input and output pairings have nonsingular Gram matrices $D_X$ and $D_Y$, the pulled-back test is $D_X^{-1}K^{\mathsf T}D_Yg$, not automatically $K^{\mathsf T}g$. For Hermitian pairings use the conjugate transpose with the matching convention. You can also keep the pulled-back functional as a covector without dividing by $D_X$.
3. Prove the nameable gain: the prepared test is cheaper to compute or reuse, or its coefficients admit bounds unavailable on the output side. Check all normalization factors and their valuations. Keep uniformity, exact divisibility and nonvanishing as separate claims.
4. Stop if the new test needs the whole original calculation to construct, loses the needed residue or precision, or only agrees on a subspace that omits an admissible input. This method moves an observation to the input side; it does not interchange two construction maps or produce a host containing the target.

## Exact control

Let $K$ have rows $(1,2)$ and $(3,4)$, with $D_X=\operatorname{diag}(1,2)$, $D_Y=\operatorname{diag}(1/2,1/3)$, $f=(2,1)$, and $g=(2,3)$. The forward output is $(4,10)$ and its weighted pairing against $g$ is $14$. The pulled-back test is $(4,3)$, giving the same $14$ by the input pairing. Using the plain transpose produces $54$ with that pairing. For $g=(1,0)$ the correct pulled-back test is $(1/2,1/2)$: a rational equality does not license integral reduction at 2. These are exact finite checks, not theta-function or asymptotic examples.

## Source and transfer

[Rubinstein's outline, §8 equation (8.14) and §11 equation (11.3)](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf#page=26) explains the seesaw step via the same theta kernel paired over two groups in different orders. Its iterated identity relates the indefinite lift of a ramified source form to a finite expression using definite lattices. The scalar is nonzero and independent of the source form and twist in that statement; the output can still be zero. Section 12 accounts for local losses from the final division separately. This entry uses the outline as a source for the proof move and does not certify the formal implementation or reprove the theta identity.

**Transfer test:** For a correspondence whose full matrix is not needed, pull back the single test that detects the desired component. First prove that the pairing matches on the allowed geometries, then check that the transformed functional is cheaper or directly constrainable. In a modular-symbol sum, pulling weights back is only useful if it accounts for the complete sum, not just a programmable set of coefficients. Neither transfer is supplied by the source identity.
