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

**Source and limit:** [Rubinstein, §12, (12.12)–(12.14)](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf#page=38) prices killing a paired term at either end; the resulting positive part is a *pair* estimate. The outline explicitly leaves simultaneous repairs, rank shifts, and local corrections to the local estimate. The cover model above is an adaptation for a simpler menu, not a claim that the RH proof uses vertex cover or that the individual minima can always be added. A future use is pricing several congruence repairs that overlap in a lattice calculation. Stop if no fixed block repair serves all its assigned terms or if the joint index, rank, or normalization losses erase the gain.

## Worked source in the shortened RH argument

[Rubinstein’s outline, §12, around (12.12)–(12.14)](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf) explains how a group sharing a single coupling direction can be made divisible by p at a determinant cost of one power of p: clear the dependent components modulo p first, then scale the pivot row. It separately describes the repair at marked exceptional primes using Hecke operators with small elementary divisors. The pinned Lean declaration [IsMarked.isOntoUpToColength_scaledHeckeOperator](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkOperator.lean#L340-L368) states a quantitative bound on the image deficit modulo a prime power. The toy Smith-normal-form argument illustrates how to price a restriction; it does not prove the Hecke estimate, simultaneous repairs, or the full RH result. Source statements were inspected, not independently replayed here.

**Failure tests:** A zero determinant is not a cheap repair. Reduction modulo p can conceal conditions that appear at higher precision. A bound on the total determinant need not bound how much image survives at a particular modulus without further information. Unlike a budget for repeated steps, this method prices a single linear constraint system before its cost is aggregated.
