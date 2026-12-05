# Signed 3-SAT on complete triples and beyond

The first notebook measured how many independent parity values cross a cut. Its widest example uses one ordinary clause on each triple of variables. Here **every signing of that family has a deterministic polynomial-time solution**. The signs tell us which partial assignments to discard. We give the published complete-case argument, derive an extension allowing missing triples, then use a dense subset and a 2-SAT solver to handle instances with many variables outside that subset.

The input is a conjunction of ordinary signed clauses of width at most three, with an explicit list of $n$ variables. Remove tautologies and repeated literals. A *scope* is the unordered set of variables in a clause. A triple is *present* if some remaining three-variable clause has that scope. Several clauses on one triple are allowed. A model is a Boolean assignment satisfying every clause. Throughout, $L$ is the input length including the variables, and $O^*$ suppresses factors polynomial in $L$.

## Which prefixes survive?

Fix a variable order. At position $i$, keep precisely the assignments on the first $i$ variables that satisfy all clauses wholly inside that prefix. Start with the empty assignment, try both values of the next variable, and check newly completed clauses. Every full model survives exactly once. An empty final table certifies unsatisfiability. The implementation streams this search depth first and can stop at the first model.

A set of variables is *shattered* by a family of assignments if every bit pattern on it occurs. A present triple forbids at least one pattern, so no shattered set contains that triple. On a complete instance the largest shattered set has size at most two. The Sauer–Shelah bound gives at most $1+i+\binom{i}{2}$ surviving assignments at level $i$. All-positive clauses attain this because a prefix can contain at most two zero bits. Anand, Lee, Mazzali and Sharma give this complete Boolean CSP algorithm in Theorem 1.2 and §5. [Primary paper](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.APPROX/RANDOM.2025.5) · [Sauer](https://doi.org/10.1016/0097-3165(72)90019-2)

## Missing triples

Write $M$ for the total number of missing triples and let $r$ be the least integer at least two with $\binom r3\ge M$. At each prefix, the surviving family has at most as many members as it has shattered sets. One proof proceeds by induction, stripping one coordinate. The union of the two slices gives shattered sets without that coordinate, and each set shattered by their intersection also yields a shattered set with the coordinate added. The identity $|A|+|B|=|A\cup B|+|A\cap B|$ closes the induction.

For a shattered set of size $j\ge3$, every one of its triples belongs to the missing family. The three-element shadow of the family of such $j$-sets therefore has size at most $M$. Kruskal–Katona bounds their number by $\binom rj$ for $3\le j\le r$. Sizes larger than $r$ are impossible. Thus the prefix has at most
$$
1+i+\binom i2+\sum_{j=3}^{r}\binom rj
$$
live assignments. We obtain $O^*(2^{O(M^{1/3})})$ time to enumerate, count or find a model, including polynomial time for $M=O(\log^3 L)$. No candidate ordering is required. For the extremal case $M=\binom r3$, omit all triples inside an $r$-variable block and sign the other triples positively. The legal sets of zero bits are exactly those of size at most two or contained inside the omitted block; the final bound is attained. This tightness concerns enumeration. A decision solver can stop after one witness. [Shadow theorem and clique-count formulation](https://people.maths.ox.ac.uk/keevash/papers/kk-journal.pdf)

## Deciding with a dense subset and a binary residual

Suppose $B$ meets every ternary scope, and at most $q$ triples wholly in $B$ are missing there. Enumerate only assignments on $B$ satisfying its internal clauses. For each candidate, substitute it in all the other clauses. Each surviving clause then has at most two literals and can be decided by the implication-graph algorithm for 2-SAT. A successful outside witness combines with the candidate to give a full witness. If every candidate fails, the original formula is unsatisfiable. The bound with $B$ supplied is $O^*(2^{O((q+1)^{1/3})})$, even when the formula has exponentially many complete models. This is a strong backdoor to 2-SAT with a specific bound on the number of internal candidates. [Linear-time 2-SAT](https://doi.org/10.1016/0020-0190(79)90002-4)

**Finding the subset.** A budget $q\ge0$ suffices as input. Process variables in order, maintaining a feasible partition of the current prefix into a core and an exterior. The exterior contains no present triple. Set $r$ to the largest integer at most $n$ with $\binom r3\le q$ (use $r=2$ as a harmless upper bound for $n<2$).

When adding one variable, provisionally place it outside. If a valid target partition exists for the longer prefix, at most $r$ old core vertices lie in its exterior. Their triples were internal to the old core but must all be missing in the target exterior. The same argument with old and target exchanged bounds the number of old exterior vertices moving inward by $r$. Including the new vertex, a target partition lies within $2r+1$ membership flips.

Search to that depth without flipping a vertex twice along a path. If a present triple is wholly outside, branch on its three vertices, moving one inward. If more than $q$ triples are missing inside, select $q+1$ of them and branch on their incident vertices, moving one outward. A feasible target must make one of the proposed choices in either case. Following target-consistent choices reaches it or another feasible partition. A failure at a prefix rules out every full feasible partition, since the property is inherited by restriction. At most $3(q+1)$ branches are needed per step. Scanning for violations costs polynomial time. The overall deterministic discovery and SAT bound on qualifying formulas is
$$
2^{O((q+1)^{1/3}\log(q+2))}\operatorname{poly}(L).
$$
In particular, discovery is included in polynomial time for $q=O((\log L/\log\log L)^3)$ at sufficiently large $L$. For $q=0$ the structural problem is recognition of split 3-uniform hypergraphs, a previously studied problem. We have not established publication priority for the positive-budget bound. A failed structural search means this shortcut is inapplicable. The unrestricted fallback still returns the correct decision. [Timár, Split Hypergraphs](https://doi.org/10.1137/060675812)

## Why high density alone does not settle P versus NP

For any fixed $\varepsilon>0$, even formulas missing at most $N^\varepsilon$ triple scopes on $N$ variables retain the difficulty of unrestricted 3-SAT. Start with an arbitrary 3-CNF on $t$ variables. Pad to $N=\lceil \max(2,t)^{\max(1,\lceil 3/\varepsilon\rceil)}\rceil$. Keep the original clauses and add one positive clause on each triple containing a padding variable. Any old model extends by setting every padding variable true, and restricting any new model recovers an old model. All missing triples lie in the original variables, so their number is at most $\binom t3\le N^\varepsilon$. The output size is polynomial in the original input length for fixed $\varepsilon$. Thus a polynomial-time guarantee for that broader class would prove $P=NP$. The proof permits multiple clauses on the same original scope.

There is also no universal small-core guarantee. On $t$ disjoint ternary clauses a hitting core needs at least $t$ variables and contains at most $t$ present triples, leaving at least $\binom t3-t$ holes. The earlier width method handles this particular family at width zero. Both measurements can grow on the same formula. Take a simple cubic edge-expander, make one variable per edge and put one clause at each vertex on its three incident edges. A hitting set covers at most two vertices per selected edge. Any hitting core therefore has linearly many variables and cubically many missing triples. A balanced cut in any clause tree also crosses linearly many independent edge variables. In fact every signing of this sparse family is satisfiable. More generally, suppose every clause uses exactly three distinct variables and every variable occurs in at most three clauses. Any set of $s$ clauses has $3s$ incidences with its variables. Since each neighboring variable contributes at most three incidences, at least $s$ distinct variables occur. Hall's theorem therefore matches each clause to a different variable. Assign each matched variable to satisfy its clause, and fill in the remaining values arbitrarily. A bipartite matching algorithm constructs the witness in polynomial time. This is Tovey's bounded-occurrence result. His paper also shows NP-completeness when the maximum rises to four, giving a precise boundary for this guarantee. [Tovey, A simplified NP-complete satisfiability problem](https://doi.org/10.1016/0166-218X(84)90081-7)

## Reproduction

Run the two scripts from the P versus NP snapshot root with Python 3.10 or later. They require only the standard library.

~~~sh
python3 src/prefix_sat.py
python3 src/hybrid_sat.py
~~~

The prefix solver compares every one of the 4,096 single-clause-per-triple signings on four variables with brute force, together with incomplete formulas and extremal cases. On the earlier pair with the same 56 scopes, the positive formula has 37 models and the other has none. On all 4,960 positive triples of 32 variables, it enumerates exactly 529 models and visits 6,017 live prefixes across all depths.

The core-discovery code checks 3,178 budget decisions against exhaustive partition search, including every labelled 3-uniform support through five variables. The hybrid checks include all 256 subsets of the eight unary and binary clauses tested on two variables and 540 random signed fixtures. In a 45-variable example the five-variable core has only 16 internally feasible assignments. Each has $2^{21}-1$ exterior completions, totaling 33,554,416 models. A negative control with extra binary clauses has zero. The tests verify witnesses and decisions. The asymptotic bounds come from the arguments above.

The open step is to control the cost when the available decompositions are wide and every hitting core has many holes, while exploiting clause signs and avoiding enumeration of all witnesses. Neither a large proof-of-method test count nor a high percentage of occupied triples supplies that guarantee.
