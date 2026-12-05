# Join partial solutions on their shared parities

When two groups of Boolean constraints meet, keep exactly the parity values they can both observe. This gives an exact decision algorithm and, by self-reduction, a way to recover a witness. The running time depends on how many independent values cross the worst cut in a supplied tree. The method applies to 3-SAT, and more generally to clauses that are disjunctions of affine equations over the binary field.

## A hand check

Suppose the left side allows either value of a shared bit $s$, and the right side allows only $s=1$. Both sides can be joined at $1$. If the left allows only $0$ and the right allows only $1$, there is no solution. A local assignment can be discarded as soon as another local assignment yields the same shared values. When two sides have disjoint variables, the shared space has dimension zero. One feasibility bit per side suffices, even when the sides have many different numbers of solutions.

## The exact table

Represent each literal as an equation $a\cdot x=b$, with $a$ a binary coefficient vector. For a clause subset $S$, let $U_S$ be the span of its coefficient vectors and define $B_S=U_S\cap U_{\bar S}$. On a binary tree whose leaves are clauses, let $w$ be the largest $\dim B_S$ on any cut.

The table for $S$ marks each linear functional on $B_S$ that extends to a functional on $U_S$ satisfying the clauses in $S$. Evaluating row vectors against a Boolean assignment gives precisely such functionals. Given feasible functionals on two spaces, a joint extension exists exactly when the functionals agree on the intersection. Define the joint value on a sum of vectors by adding their two values. Agreement makes this well-defined. A functional on any subspace extends to the ambient space by completing a basis.

At a leaf, a literal whose normal is outside the boundary can be made true for every boundary choice. If every normal lies on the boundary, check the literal values directly. At the root, the boundary has dimension zero. Its one entry is the answer. These operations handle constant and signed literals and an empty clause.

## Optimizing a join

Write $U,V,W$ for the spans of the two children and the rest of the formula. Their boundary spaces are $A=U\cap(V+W)$, $B=V\cap(U+W)$ and $C=W\cap(U+V)$. Each lies in the sum of the other two. For example, $a=v+w$ in $A$ implies $v\in B$ and $w\in C$. All three pairwise sums are the same space.

Gaussian elimination yields the following coordinates. The letters in the table denote groups of independent bits, and $+$ means bitwise XOR.

| Left boundary | Right boundary | Parent boundary |
|---|---|---|
| $d,i,j,u$ | $d,i,k,v$ | $d,j,k,u+v$ |

To construct them, split off the common space $D=A\cap B\cap C$. Modulo $D$, the three pairwise intersections are in direct sum. A relation among their three components would put its first component in all three spaces. Quotient by this direct sum. The images of each pair now intersect only at zero, and each pair spans the quotient. Thus the third space is the graph of an isomorphism between the other two. Lift a basis of that graph in the form $a_\ell+b_\ell$, choosing $a_\ell$ on the left and $b_\ell$ on the right. The evaluations on these lifted vectors give $u+v$. Fixed literal signs stay inside the tables.

For Boolean input tables $f,g$, form the integer table

$$
H(d,j,k,s)=\sum_i \sum_{u+v=s}f(d,i,j,u)\,g(d,i,k,v).
$$

A parent state is feasible exactly when its entry is positive. The Walsh–Hadamard transform turns the inner XOR convolution into pointwise multiplication. For each $d$ and each Walsh frequency, the sum over $i$ is then a rectangular matrix product with row index $j$ and column index $k$. Invert the transform exactly and retain one bit per parent state.

Let $d_0,h$ be the common and diagonal dimensions, and let $p\le q\le r$ be the sorted dimensions of $i,j,k$. The boundary caps give $d_0+h+q+r\le w$. Tiling the rectangular product by squares of side $2^p$ takes $2^{q+r-2p}$ square products. If square multiplication takes exponent $\tau\ge 2$, the join costs a polynomial factor times

$$
2^{d_0+h+q+r+(\tau-2)p}\ \le\ 2^{\tau w/2}.
$$

This includes reading and transforming the three tables. Ordinary multiplication gives $O^*(2^{3w/2})$. Strassen gives $O^*(2^{(\log_2 7)w/2})$. For every fixed $\epsilon>0$, using the $9/4$ matrix exponent gives $O^*(2^{(9/8+\epsilon)w})$. The star suppresses factors polynomial in the explicit input length. These are algorithmic bounds on a supplied tree. For bit costs, fix the accuracy in the exponent first and use a fixed bilinear block recursion over a number field. Linear combinations before and after a scalar product have $O(\log N)$ recursion levels for matrix size $N$. With Boolean tables, integer Walsh transforms, and fixed algebraic constants, coefficient bit lengths are polynomial in the input. Direct integer Strassen needs no extension field.

To recover a witness, try retaining just one literal of a clause and use the decision procedure to test feasibility. At least one choice succeeds on a satisfiable input. Repeat for the remaining clauses, then solve the selected equations by elimination. Shrinking each clause can only shrink the spans on both sides of every tree cut. Witness recovery therefore preserves the width bound and adds a polynomial factor.

## Count-preserving rewrites require all the clauses

Consider $t$ positive clauses on disjoint triples. Each triple admits seven assignments, so the formula has exactly $7^t$ satisfying assignments. Suppose a rewrite uses one system of binary parity equations on any number of variables, including helpers, together with $k$ ordinary clauses of width at most three. Count all satisfying assignments to the rewritten variables, including all choices of the helpers.

If the parity system is consistent, its solutions form an affine space. Map that space to the truth values of every literal occurrence in the $k$ clauses. This affine map has a kernel of some dimension $d$ on the direction space, and each attainable tuple of truth values has exactly $2^d$ preimages. At most seven truth patterns satisfy any one clause, so at most $7^k$ joint patterns are both attainable and accepted. Thus the number of solutions is $2^dq$ for an integer $0\le q\le 7^k$. Inconsistent parity equations have zero solutions.

If the rewrite preserves the count $7^t$, oddness forces $d=0$. Now $7^t=q\le 7^k$ gives $k\ge t$. The original formula attains equality. The conclusion uses only the total number of solutions, so it applies even when the rewrite uses entirely different coordinates.

## Preserving which assignments extend

For $t$ positive clauses on disjoint triples, decision width is zero with any clause tree. There is a sharper reason a witness-preserving rewrite into parity equations plus ordinary clauses fares differently. Let $H$ be the affine space defined by any proposed rewrite's parity equations, including all auxiliary variables. The projection of $H$ onto the original $3t$ coordinates is surjective because the original solution set spans the whole affine space. Indeed each triple can take all seven nonzero values, which affinely span three dimensions, and triples are independent.

In the direction space of $H$, take the kernel of all the rewritten clause-literal values. For $k$ clauses of width at most three, this kernel has codimension at most $3k$. Its projection therefore has dimension at least $3t-3k$. Every projected direction is a translation preserving the original satisfying set, provided the rewrite preserves exactly which original assignments have extensions. The original satisfying set has only the zero translation. For any nonzero direction choose an affected triple and set its old value to that direction's nonzero block. The translated triple becomes zero. Hence $k\ge t$. Keeping the original formula attains equality. Forgetting which assignments survive makes it possible to answer the very same instances with a one-entry table.

## Where width stops helping

Put one positive three-literal clause on each triple of $n$ variables. Every binary clause tree with at least two leaves has an edge cut with at least one third of its leaves on either side. With ordinary literals, boundary rank counts the variables appearing on both sides. A variable exclusive to one side and a second variable exclusive to the other could appear together in a triple, which would be impossible to place on either side. Thus one side's variables all lie on the boundary. For boundary size $b$ this gives $\binom b3\ge \binom n3/3$, forcing $b=\Omega(n)$. Assigning all ones solves the instance immediately.

Even the signs can decide the answer at the same width. For $n\ge8$, on a fixed eight variables choose the forbidden pattern of each of their 56 triples to eliminate at least an eighth of the assignments still possible. Averaging over the eight patterns guarantees this choice. Since $256(7/8)^{56}<1$, no assignment survives. Fill the signs on other triples arbitrarily. The resulting negative instance and the positive one have exactly the same boundary spaces. A stronger general SAT algorithm would have to exploit clause values, alternative representations, or another feature when raw width grows. Finding the best tree alone cannot resolve this example.

## Reproduction and literature

The implementation uses exact integer Strassen multiplication with ordinary products for small blocks. Its worst-case exponent on a supplied tree is $(\log_2 7)/2\approx 1.404$ times $w$. Its default tree bisects the supplied clause order. It reports the actual width on request. The $9/8+\epsilon$ exponent above uses a different, theoretical multiplier.

For example, the clause `[(1, 1), (6, 0)]` says that either the first bit is one or the next two bits have even parity. Pass a list of clauses to `solve` for the decision, or to `find_witness` for an assignment encoded as an integer. The latter returns `None` for an unsatisfiable formula. [Reference solver](../src/affine_sat_solver.py)

From the P versus NP snapshot root, run the following commands with Python 3.10 or later.

```sh
python3 src/affine_sat_solver.py
python3 checks/check_join_bounds.py
```

The built-in checks compare 690 small formulas with exhaustive search, exercise six chains up to 61 variables and verify an eight-variable pair with 37 and zero solutions on the same tree of width eight. The independent checker also exhausts all 1,090 admissible ordered interface triples in ambient dimension three on 16,301 pairs of basis input tables. The finite tests check semantics and implementation. The dimension argument supplies the asymptotic bound. The notebook preserves the original experiment. [Independent checker](../checks/check_join_bounds.py) · [Executed notebook](../notebooks/affine_sat_research.ipynb)

- Jeong, Kim and Oum define exactly this cut width for subspace arrangements and give a fixed-parameter algorithm to construct a decomposition. Computing a tree has its own cost. [Finding Branch-Decompositions of Matroids, Hypergraphs, and More](https://arxiv.org/abs/1711.01381)
- Kashyap studies minimal tree realizations of linear codes. Forney gives the Fourier duality behind local constraints on factor graphs. [Kashyap](https://arxiv.org/abs/0711.1383) · [Forney](https://arxiv.org/abs/0911.5508)
- Dorn uses matrix multiplication to accelerate joins in graph branch decompositions. Bravyi, Fattal and Gottesman give a related three-party normal form for stabilizer states. [Dorn](https://doi.org/10.1007/11841036_27) · [Bravyi, Fattal and Gottesman](https://arxiv.org/abs/quant-ph/0504208)
- Austrin, Kaski and Kubjas derive a related branchwidth exponent via tensor networks for counting graph homomorphisms. [Tensor Network Complexity of Multilinear Maps](https://www.theoryofcomputing.org/articles/v018a016/)
- Shpilka gives an explicit matrix multiplication construction approaching exponent $9/4$. Its base size depends on the target slack in the exponent. [ECCC TR26-281](https://eccc.weizmann.ac.il/report/2026/281/)
- A different structural parameter is the maximum, over subsets of clauses, of the clause count minus the rank of their literal normals. Codex and Wang give a randomized $O^*(2^k)$ algorithm in this deficiency $k$. Szeider gives a deterministic bound for ordinary CNF. [Codex and Wang](https://airaxiv.com/papers/pdf/2611.0031/?v=1) · [Szeider](https://eccc.weizmann.ac.il/report/2003/002/)
