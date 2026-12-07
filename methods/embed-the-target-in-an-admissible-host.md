# Embed the target in an admissible host

**Use when:** A method works on objects with extra structure or admissibility conditions, but the target lacks them. Enlarge the host so the actual target is still represented. Write the exact relation back to the target and prove only the direction you need.

1. Fix the target and the desired conclusion before choosing the host. Prove that the host satisfies *every* input premise of the available result, not just the obvious one.
2. Find an exact identity relating the original and enlarged objects on the actual domain. For nonvanishing, a finite factorization $H(z)=T(z)A(z)$ suffices in the direction $H(z)\ne0\Rightarrow T(z)\ne0$ where both factors have finite values; you do not have to prove $A$ nonzero for this implication. Prove the factor is also nonzero if you need equivalence or preservation of orders. A pole is not a finite value; establish any continuation and handle exceptional points separately.
3. State which losses depend on the host. An argument for each fixed enlarged host is not a bound uniform in an increasing host parameter. If an enlargement only gives density, a model or a different object, verify the map back before counting it as a proof.

## Exact control

Take the nonprincipal character modulo $4$, with $\chi_4(1)=1$ and $\chi_4(3)=-1$ on odd residues and zero on even inputs. Inducing it modulo $12$ also sets the multiples of $3$ to zero. In absolute convergence the induced series deletes one local factor, so
$$L(s,\chi_{12})=(1+3^{-s})L(s,\chi_4).$$
The identity extends by analytic continuation. The factor is nonzero for $\operatorname{Re}s>0$, since $|3^{-s}|<1$. At $s=i\pi/\log 3$ it vanishes, so it is wrong to transfer equality of vanishing orders on an unrestricted domain. At the series coefficient $n=3$ the original value is $-1$, the induced value is zero, and multiplication by $1+3^{-s}$ gives $-1+1=0$. This is a small test of the identity and its limits, not a proof of an L-function zero-free region.

## Worked source

[Rubinstein's outline, §15 and Theorem 15.1](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf#page=41) describes inducing the original Dirichlet character of modulus $q$ to level $Q'=18480q$. The analytic criterion uses primes in the class $Q'/2-1$ mod $Q'$; the enlarged level is a multiple of the required base level, the chosen class is coprime to it, and the primes dividing the enlarged level split in the auxiliary quadratic field as required by the construction. The [pinned Lean theorem](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L237-L267) handles $s=1$ separately, applies the one-sided criterion at the induced level, then uses the level-change identity and only the implication from a nonzero product to a nonzero original factor. This is inspection of the transfer step, not a fresh replay of the full proof.

**Stop rule and transfer boundary:** In a new setting, require a checked recovery map or identity at the original target. For example, a SAT padding reduction needs exact satisfiability equivalence and a polynomial host size; in an analytic estimate one must account for removed local factors and any parameter cost. Do not mistake the ability to choose a common auxiliary conductor for *each finite set* of primes for a single cross-prime scalar or a uniform nonvanishing proof. This method supplies neither of those conclusions. Unlike choosing a witness to avoid local obstructions, this move changes the ambient object and proves what the change preserves.
