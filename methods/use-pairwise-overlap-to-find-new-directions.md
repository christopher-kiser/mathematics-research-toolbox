# Use pairwise overlap to find new directions

**Use when:** You have many candidate blocks of vectors and need a small selection that spans most of a space. Individual block ranks do not tell you how much new dimension they add.

## The move

1. For equal-rank subspaces \(V_i\), let \(P_i\) be their orthogonal projectors and set \(A=\sum_{i=1}^m P_i\). The first moment is \(\operatorname{tr}A=mr\), with \(r=\dim V_i\). The second moment \(\operatorname{tr}(A^2)=\sum_{i,j}\operatorname{tr}(P_iP_j)\) counts squared overlaps, including the diagonal. Off-diagonal terms detect whether apparent choices are redundant.
2. Given the span \(W\) already selected, with \(w=\dim W\), let \(Q\) project onto \(W^\perp\). The total projected energy is \(\sum_i\operatorname{tr}(QP_i)=mr-\operatorname{tr}(P_WA)\). Hilbert–Schmidt Cauchy–Schwarz gives \(\operatorname{tr}(P_WA)\le\sqrt{w\operatorname{tr}(A^2)}\). So some block contributes energy at least \(r-\sqrt{w\operatorname{tr}(A^2)}/m\).
3. Translate energy to rank before claiming progress: \(\operatorname{tr}(QP_i)=\|QP_i\|_{\mathrm{HS}}^2\le\operatorname{rank}(QP_i)\), because each singular value is at most one. That rank equals \(\dim(W+V_i)-\dim W\). Add the block and repeat while the bound guarantees progress.
4. If the moment is close to its minimum \((mr)^2/D\) in ambient dimension \(D\), track the remaining dimension rather than just counting selections. In the exact case \(A=(mr/D)I\), a block adds at least \(r(D-w)/D\) dimensions, by the average energy formula. For a near-minimal moment, state the error and stop at a codimension where the lower bound still works.

## Hand check

In \(\mathbb R^2\), take the two coordinate lines and the two diagonal lines. Twice their projectors are respectively \(\bigl(\begin{smallmatrix}2&0\\0&0\end{smallmatrix}\bigr)\), \(\bigl(\begin{smallmatrix}0&0\\0&2\end{smallmatrix}\bigr)\), \(\bigl(\begin{smallmatrix}1&1\\1&1\end{smallmatrix}\bigr)\), and \(\bigl(\begin{smallmatrix}1&-1\\-1&1\end{smallmatrix}\bigr)\). Their sum after dividing by two is \(2I\), with second moment 8. Starting with the horizontal line, the four energies outside it are \(0,1,1/2,1/2\). The average is \(1/2\), and a vertical or diagonal block completes the span. Replace all four lines with copies of the horizontal line: the trace stays 4 but the second moment rises to 16 and no block adds a direction. These exact values were also checked using the integer doubled matrices.

## Where it appears in the shortened RH argument

[Rubinstein's outline, §13, Theorem 13.1 and (13.2)–(13.3)](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf#page=39) bounds overlaps of translates of a scaled Poincaré map. A separate comparison bounds target dimension in terms of the same degree–mass factor that appears in the overlap bound; combining the estimates eliminates that factor. The proof selects translates greedily, then accounts for the dimension lost by restricting each selected source space to ramified forms. The result controls both the number of input dimensions bought and the codimension still missing, which matters when completing the basis in §14.

The pinned Lean sources expose the [one-good-translate step](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/SecondMoment/SpanningTheorem.lean#L266-L365) and [Theorem B, enough_forms](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L443-L454). The argument above is a stand-alone projector model, not a replay of the Lean proof or a derivation of its analytical estimates or constants.

## Failure tests

- A candidate count or large total rank does not control redundancy.
- For general maps instead of projectors, projected energy can come from one large singular value. Bound the operator norm before converting energy to new rank.
- Check normalization and the quality of the second moment at the desired final codimension. Proving that one block helps at the start is not enough.
- Charge every rank lost when restricting, discarding, or replacing chosen blocks. Do not apply a full-space estimate to a smaller allowable family for free.
