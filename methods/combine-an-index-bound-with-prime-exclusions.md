# Combine an index bound with prime exclusions

**Use when:** You have independent points (or independent integral vectors), but do not know whether they generate every integral class in their rational span. Do not confuse independence with generation.

## The move

1. In rank two, let $L$ be the candidate lattice and $M$ its saturation in the ambient free lattice. Write $I=[M:L]$. Bound the determinant $D$ of the candidate Gram matrix from above and the squared length of **every** nonzero vector of $M$ from below by $B>0$, in one normalization.
2. The Gram determinant of $M$ is $D/I^2$ when $D$ is exact. The rank-two Hermite bound gives $I^2\le 4D/(3B^2)$, also valid with a certified upper bound for $D$. In a reduced basis, one way to see the constant is that the second vector is at least as long as the first, and its projection onto the first has absolute length at most half the first vector's length. Therefore the squared area is at least three quarters of the first vector's length to the fourth power.
3. Independently rule out the primes that could divide $I$. For instance, if the two candidate classes are independent modulo $2M$, the change-of-basis determinant is odd. Then **$4D<27B^2$** proves $I=1$. Without the parity proof the corresponding sufficient test is $4D<12B^2$. More generally, bound $I$ strictly below the smallest prime you have *not* ruled out; no nontrivial index remains.

This is established methodology, not a novelty claim: [Siksek, *Infinite Descent on Elliptic Curves*, Theorem 3.1 and §5](https://samirsiksek.github.io/siksek.github.io/papers/infart2.pdf).

## Exact controls

Start with $L=5\mathbb{Z}^2$ with the ordinary squared Euclidean norm, so $D=625$. Consider two possible ambient lattices. Both have the same valid lower bound $B=10$; the index bound is $I^2\le25/3$, too weak by itself to exclude 2.

- In $M=L$, the two generators give independent classes modulo $2M$. The odd-index test certifies generation.
- In $M=L+\mathbb{Z}(5/2,5/2)$, the squared minimum is $25/2$ and the index is **2**, not 1. The generator sum is twice the new vector in $M$; the mod-2 test catches the failure. These lattices show why the same Gram determinant and the same lower bound are not enough by themselves.

## BSD use and its limits

[BSD-L037](https://github.com/christopher-kiser/birch-swinnerton-dyer-research/blob/219968c4e27074c6ab23164e2e4f815ee3c82e63/lemmas/BSD-L037-full-mordell-weil-basis.md) gives $\sqrt D=h(u)+O(1)$ and $B=(\log d)/8-O(1)$ for its fixed twist family, in its stated canonical-height convention. **If** odd index is established on the same subfamily, the resulting sufficient asymptotic slope in $\log d>c h(u)+O(1)$ is $c=16/(3\sqrt{3})$, about 3.079, instead of 4 from the centered-parallelogram test. This is a conditional improvement to a sufficient arithmetic bound, not an improvement to the existing slope-six bulk result, and the unspecified constants cannot certify a finite input.

A local control shows what a check for odd index looks like. On $d y^2=x(x-1)(x-4)$, take $d=42875105=5\cdot241\cdot13\cdot17\cdot7\cdot23$ and
$P_1=(241/20,1/200)$, $P_2=(964/1125,8/84375)$. Direct substitution checks both points. On the standard twist $X=dx, Y=d^2y$, use the two square classes of $X$ and $X-d$ from ordinary full rational 2-descent ([Achenjang–Woo, preprint, §11](https://arxiv.org/pdf/2611.16062)). Record their valuation parities at 241 and 13. The independent order-two generators at roots 0 and $d$ give `01|01` and `10|10`, using the derivative value when the corresponding factor vanishes. For $P_1$ and $P_2$ the vectors are `01|10` and `01|11`; their four signatures, including torsion, give 16 distinct XOR combinations. Thus no nonzero binary combination of the points can be twice a rational point modulo torsion. There is no higher 2-power torsion here: the signatures are injective on rational 2-torsion, and every double has zero signature. Odd torsion contributes zero. The control verifies the mod-2 step, not a height cutoff or rank upper bound for this particular curve.

**Stop conditions:** Do not transfer the local check from the control to a whole family. In a family application verify the selected primes and valuation-one, distinct-root and denominator-unit conditions for the actual specialization (see [Achenjang–Woo, preprint, Lemma 13.3](https://arxiv.org/pdf/2611.16062) for factor roles), or check the classes directly. If no prime exclusions are proved, keep every index the numerical bound allows. Without a separate rank upper bound, a certificate proves saturation only in the two-dimensional span, not generation of the entire free group. No such certificate proves complex nonvanishing or BSD.

**Transfer beyond elliptic curves:** Use it for sublattice saturation only when the ambient norm and reduction maps are explicit. A modular obstruction and a magnitude bound must constrain the same integer.
