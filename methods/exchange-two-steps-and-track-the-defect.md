# Exchange two steps and track the defect

**Use when:** Two orders of building the same object have compatible start and end data, but a direct comparison is hard. Try to move between orders by swapping adjacent unlike steps, proving a local identity for each swap.

## The move

1. Specify the objects at every intermediate position and the expressions that are actually comparable. A square might compare only restricted operators, or sums over matched inputs, rather than all maps on the nominal spaces.
2. Prove the exchange on those data: one order gives the other times a specified scalar. If the scalar is zero or the relevant output can vanish, do not divide. Record nonvanishing as its own obligation.
3. Give a path of legal swaps. For monotone paths in a full rectangle with $r$ horizontal and $s$ vertical steps, changing the two extreme orders takes $rs$ adjacent swaps: each swaps one previously inverted pair. Missing or inadmissible squares can invalidate that route.
4. Multiply the oriented corrections or add their valuations, retaining their signs. If you need a ratio at two parameter values, show the unknown normalizations are identical and nonzero before cancelling. Bound the resulting correction with the same precision as the original target, or stop.

## Exact toy control

On a two-by-two grid, the rightward edge weights on the bottom, middle and top are $(2,3)$, $(5,7)$ and $(11,13)$. The upward weights from bottom to middle, ordered left to right, are $(17,19,23)$; from middle to top they are $(29,31,37)$. The correction for right-then-up divided by up-then-right in each square is $38/85$, $69/133$, $155/319$ and $259/403$ (read bottom to top, left to right within each row).

Their product is $5106/70499$: interior edges cancel, leaving the ratio $(2\cdot3\cdot23\cdot37)/(17\cdot29\cdot11\cdot13)$ of the two outside paths. Exact integer cross-multiplication checks it. The paths are not equal. Setting even one defect to 1 without proof breaks the comparison. This is commutative scalar bookkeeping, not a theta-lift model or a theorem that arbitrary operator diagrams commute.

## Where it is used

[Rubinstein, §8 and §14(3), equations (8.26)–(8.27) and (14.2)](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf) describes comparing the full-chain Gram determinant ratio to auxiliary one-step ratios using $m^2$ square exchanges. The auxiliary lifts are not the successive maps of the original chain: the argument is not determinant multiplicativity for rectangular maps. The pinned Lean statement [`one_square_identity_of_isEdgeFamily`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/OneSquare.lean#L947-L1018) compares compositions after summation over matched data under character, rank and signature hypotheses. Its exchange factor has the form $\kappa/c$, where $c\ne0$ and its squared norm has an explicit formula; nonvanishing of $\kappa$ is not furnished by that square lemma. The [pinned guide](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/GUIDE.md#L60-L63) identifies the first-to-last path transport. This is source inspection, not an independent replay or a new RH result.

**Transfer test:** In a future two-order construction, first draw one square and find its exact defect on the actual domain, for example for two verified reductions of a certificate. If the endpoints, map restrictions or discarded data differ, or the total defect can swamp the desired gain, do not scale the grid. Unlike [budgeting repetition](budget-each-repetition.md), this method constructs the comparison and identifies its factors before you price them.
