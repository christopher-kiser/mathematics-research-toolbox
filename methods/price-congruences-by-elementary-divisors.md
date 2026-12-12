# Price congruence constraints by their elementary divisors

**Use when:** A proof regains a divisibility estimate by restricting allowed vectors or changing differentiation directions. The count of displayed conditions is not necessarily the cost. Dependence among conditions and the powers of the prime already present both matter.

## Exact model

For an integer matrix A on a free lattice of rank n, let L consist of the vectors v for which Av vanishes modulo p^k. The index [Z^n:L] is the size of the image modulo p^k, by the first isomorphism theorem. Put A in Smith normal form by unimodular operations. A nonzero diagonal entry d with valuation e = v_p(d) contributes a factor p^max(k−e,0) to the index; a zero diagonal entry contributes one. Indeed, in that coordinate, the input is restricted to multiples of p^max(k−e,0). The product counts the independent restrictions, and its p-adic logarithm is the sum of their exponents. Equivalently the index is the absolute determinant of a basis of L in the original lattice.

## Small check

At p=5 require x, 2x, and 5y all to be divisible by 25. The second row adds nothing, and the third is already divisible by 5. The effective restrictions are x=0 mod 25 and y=0 mod 5. There are 5 surviving pairs out of 625 modulo 25 (direct enumeration agrees), so the index is 125, not 5^6. At modulus 5 the index is just 5. The rank modulo 5 alone would miss the third row when moving to modulus 25.

**Proof obligations:** Establish the precise lattice and modulus. Show that row operations preserve the system, or encode different moduli in the map itself. Bound the elementary divisor profile or the actual image size uniformly if an exact decomposition is impractical. Then prove the restriction achieves the required repair and include its index in the same estimate as the gain. If several repairs must coexist, bound the actual combined cost rather than assuming locally optimal changes are compatible.


## Choose shared repairs before pricing them

**Trigger:** Each unwanted term can be killed by restricting either of two blocks, but several terms touch the same block. Pricing each pair separately can miss a cheaper simultaneous choice.

**Workflow:** Identify the actual couplings and a repair on each end. Check that a block repair really kills *every* coupling you plan to charge to it without losing the target or changing the threshold. Where a single fixed repair at a vertex covers every incident edge and block costs are independent, the choice is a weighted vertex-cover problem: select a set of blocks meeting every edge and minimize its total cost. For differing congruence depths or different projections within a block, first group only identical or provably subsumed repairs; price all selected restrictions together by their joint image or elementary divisors. Compare the net saving with the original estimate.

**Exact toy control:** Work mod 5 with two terms, (xy) and (xz). In the model the only repairs are to set an entire coordinate to zero mod 5, at weighted costs (c_x=3,c_y=c_z=2). These weights are stipulated charges (e.g. for repeated uses), not indices in a single copy of ℤ³. The individual minima pick (y) for (xy) and (z) for (xz), costing 4 together. Instead set (x=0) once, costing 3. In this coordinate-repair menu any solution not restricting (x) must restrict both (y) and (z): (x=y=1,z=0) and (x=z=1,y=0) witness the two failures. Exhaustively checking the eight restriction sets against all 125 residue triples gives minimum feasible cost 3. If the two couplings used independent left coordinates at cost 3 each, this shared repair would disappear.

**Source and limit:** [Rubinstein, §12, (12.12)–(12.14)](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf) prices killing a paired term at either end; the resulting positive part is a *pair* estimate. The outline explicitly leaves simultaneous repairs, rank shifts, and local corrections to the local estimate. The cover model above is an adaptation for a simpler menu, not a claim that the RH proof uses vertex cover or that the individual minima can always be added. A future use is pricing several congruence repairs that overlap in a lattice calculation. Stop if no fixed block repair serves all its assigned terms or if the joint index, rank, or normalization losses erase the gain.

## Benchmark a bilinear repair against its unrestricted minimum

**Use when:** You can restrict either side of a coupling, and want to tell whether a costly repair is inherent or only reflects the allowed changes.

Let $X,Y$ be finite abelian groups and $B:X\times Y\to\mathbb Q/\mathbb Z$ one biadditive form. Write $A(x)=B(x,-)$, $K=\ker A$, and $\operatorname{Ann}(V)$ for the characters of $Y$ that vanish on $V$. For subgroups $U\le X,V\le Y$ with $B(U,V)=0$, the exact overhead is

$
\frac{[X:U][Y:V]}{|\operatorname{im}A|}
=[K:K\cap U]\,[\operatorname{Ann}(V):A(U)].
$

Indeed, $[X:U]=[A(X):A(U)]\,[K:K\cap U]$ by counting fibers; $[Y:V]=|\operatorname{Ann}(V)|$ by finite abelian duality, and $A(U)\subseteq\operatorname{Ann}(V)$. Thus the minimum product is $|\operatorname{im}A|$, attained by $U=K,V=Y$. Equality holds exactly when $K\subseteq U$ and $A(U)=\operatorname{Ann}(V)$. Over $\mathbb Z/p^k\mathbb Z$, compute the image size by the Smith rule above.

**Exact control:** Modulo 25, take $B(x,y)=(x_1+x_2)(y_1+y_2)+5x_2y_2$. Its integer matrix has determinant 5 and a unit entry, so the Smith entries are 1 and 5, giving minimum index product 125. A repair that uses both sides sets $x_1+x_2=0\pmod{25}$ and $y_2=0\pmod 5$, with indices 25 and 5. Both terms then vanish. A menu that can only set whole original coordinates to zero mod 25 instead costs at least 625: with any free coordinate on each side, the corresponding matrix entry is nonzero, so one side must be entirely zero. Exact enumeration checked 125 adjoint outputs, all 3,125 pairs for the mixed repair, and all 16 coordinate-only subgroup pairs.

**Transfer check and stop rule:** This is an exact benchmark only for a single total form, arbitrary subgroup restrictions, and index-product cost. For a repair on a lattice, verify the finite quotient and lift the chosen restrictions, preserving the target, rank requirements, and normalization. If separate terms must vanish or mixing is forbidden, the result can still bound the index from below, but need not be attained. If the price is weighted rather than an index, prove a comparison before using the benchmark. A gap between admissible and unrestricted index costs is a reason to examine the allowed repairs, not to relax the hypotheses silently.

**Source and scope:** [Rubinstein, §12, (12.12)–(12.14)](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf) motivates comparing where to pay for removing a coupling. The benchmark above is a separate deduction using [finite abelian character duality](https://abel.math.harvard.edu/~elkies/M250.04/p4.pdf#page=1). It is not claimed to model the Frobenius-twisted simultaneous constraints in the RH argument or to prove an estimate for another project.

## Test whether several pairings admit one repair

**Trigger:** Several pairings must vanish separately. Checking the cheapest repair for each pairing, or even for every scalar combination, does not give the cheapest repair that works for all of them.

**Exact test:** For a fixed left subgroup $U$, let $W_U$ be the subgroup of the character group of $Y$ generated by the images $A_i(U)$ of all the adjoints. The largest compatible right subgroup is the common annihilator of $W_U$. Its index is $|W_U|$ by finite duality, so the best total index at that $U$ is $[X:U]|W_U|$. Searching over permitted left subgroups gives the unrestricted minimum only when the right annihilator is itself allowed. Otherwise that value is a lower bound at the chosen $U$. Before accepting a scalar bound as sharp, give one permitted pair of subgroups attaining it and verify every original pairing on that pair.

**Negative control:** Let $X=Y=\mathbb F_2^3$. The three pairings take the coordinates of $x\wedge y$. Each nonzero scalar combination is a nonzero alternating form on three coordinates and has rank 2 (a nonzero off-diagonal entry gives a nonsingular two-by-two minor; the three-by-three determinant is zero). By the one-pairing benchmark, every such combination has cost 4. But all three vanish together exactly when every $x\in U$ and $y\in V$ is linearly dependent. If both subspaces are nonzero, each must be the same line and the index product is 16. Taking $U=0,V=Y$ gives the true minimum 8. Exact enumeration agrees: 16 subspaces per side, 256 pairs, and seven nonzero scalar combinations each with cost 4.

**Scope and stop rule:** [Rubinstein, §12, following (12.14)](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf) distinguishes pricing one pairing from choosing the repairs simultaneously. The example here is a finite diagnostic, not an identification of the actual twisted couplings or their costs. Stop treating scalar bounds as sufficient if the simultaneous test fails; seek an actual compatible repair or an independent joint bound. If only a total sum must vanish, don't impose separate vanishings without proving they are needed.

## Worked source in the shortened RH argument

[Rubinstein’s outline, §12, around (12.12)–(12.14)](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf) explains how a group sharing a single coupling direction can be made divisible by p at a determinant cost of one power of p: clear the dependent components modulo p first, then scale the pivot row. It separately describes the repair at marked exceptional primes using Hecke operators with small elementary divisors. The pinned Lean declaration [IsMarked.isOntoUpToColength_scaledHeckeOperator](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkOperator.lean#L340-L368) states a quantitative bound on the image deficit modulo a prime power. The toy Smith-normal-form argument illustrates how to price a restriction; it does not prove the Hecke estimate, simultaneous repairs, or the full RH result. Source statements were inspected, not independently replayed here.

**Failure tests:** A zero determinant is not a cheap repair. Reduction modulo p can conceal conditions that appear at higher precision. A bound on the total determinant need not bound how much image survives at a particular modulus without further information. Unlike a budget for repeated steps, this method prices a single linear constraint system before its cost is aggregated.
