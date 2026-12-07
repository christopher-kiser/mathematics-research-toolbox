# Test residual symmetry before enumerating lattices

**Use when:** An obstruction to embedding a lattice might go away by choosing a different integral lattice in the same rational representation. Before enumerating lattices, ask whether the symmetries allow a different lattice at the obstructing prime.

## Exact move

Let $L$ be a full $\mathbb Z_p$-lattice stable under an actual group $G$ acting on a $\mathbb Q_p$-vector space. If $L/pL$ is irreducible over $\mathbb F_p$ as a $G$-module, every $G$-stable full lattice $M$ is $p^j L$ for some integer $j$. To see this, scale $M$ so it lies in $L$ but not in $pL$. Its image in $L/pL$ is a nonzero stable subspace, hence all of $L/pL$. Then $L/M=p(L/M)$; as a finite $p$-group it must be zero. Absolute irreducibility is not needed for this conclusion.

Now suppose the preserved pairing on $L$ is unimodular at $p$, and the proposed multiplier is $p^a$ times a unit with $a$ odd. On $p^j L$ the new Gram matrix is $p^{a+2j}$ times a unimodular matrix. If integral, $a+2j$ is positive, so its local discriminant group needs exactly $\operatorname{rank}(L)$ generators. A primitive nondegenerate sublattice of a unimodular lattice has the opposite discriminant pairing to its orthogonal complement; the complement can contribute at most as many generators as its rank. See [Nikulin, §1.6](https://www.mathnet.ru/eng/im1677). Thus if that rank is smaller, changing the stable lattice cannot fix this embedding obstruction.

## Positive and negative controls

- **Rigid.** At $p=3$, take the pairing $I_2$ and the rotation matrix with rows $(0,-1),(1,0)$. Its characteristic polynomial $X^2+1$ has no root over $\mathbb F_3$ (check $0,1,2$); it preserves $I_2$. After multiplying the pairing by $3$, every integral stable lattice has two discriminant generators at $3$. A primitive embedding with rank-one complement is impossible, regardless of which stable lattice is tried.
- **Repair possible locally.** Change to the hyperbolic pairing with $\langle e,f\rangle=1$, zero self-pairings, and the trivial symmetry group. After scaling the pairing by $3$, the lattice spanned by $e/3,f$ is stable and has the original unimodular Gram matrix. This is a local repair, not a general assertion that reducibility gives an integral or geometric solution. Test stability, isotropy and integrality on the actual enlargement.

## Source and stopping rule

The local lemma and controls above are exact. The [H035 project checkpoint](https://github.com/christopher-kiser/hodge-conjecture-research/commit/5ac64d71e7d11ee7a1c2f8207acdc640f68f06de) applies the idea to an actual proposed K3 pencil comparison at $p=7$, rank twelve versus complement rank ten. Its geometric and monodromy hypotheses are project arguments pending independent review, not prerequisites proved by this entry. Unlike elementary-divisor budgeting, this method tests whether symmetry allows *any change of lattice* before computing a discriminant.

**Reject** the proposed repair only when the actual residual action, unimodularity, odd valuation, required primitivity, and complement rank have all been established. If a candidate uses a smaller monodromy group after a base change, recheck irreducibility for that group. **Stop** if all you have is a rational isometry, a stable subspace without a verified repair, or a local repair with no global realization. No result here constructs the missing algebraic action or excludes other pencils.
