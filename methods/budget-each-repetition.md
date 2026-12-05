# Budget each repetition

**Use when:** Repeating a construction strengthens your signal, but later copies interact with earlier ones and may cost more.

## A hand-checkable example

Take $m$ copies. Each contributes five factors of 2 in the numerator. Each unordered pair of copies contributes two factors of 2 in the denominator. The resulting rational number is $2^{5m}/2^{2\binom{m}{2}}$. Count net powers of 2, not the raw numerator.

| Copies | Gross gain | Pairwise cost | Net exponent |
| ---: | ---: | ---: | ---: |
| 1 | 5 | 0 | 5 |
| 2 | 10 | 2 | 8 |
| 3 | 15 | 6 | 9 |
| 4 | 20 | 12 | 8 |
| 5 | 25 | 20 | 5 |
| 6 | 30 | 30 | 0 |
| 7 | 35 | 42 | -7 |

The $m$-th copy contributes 5 but creates $m-1$ new pairs, so it costs $2(m-1)$. The third copy still gains one net factor of 2. The fourth loses one. The net exponent is $5m-m(m-1)=9-(m-3)^2$, so three copies are optimal, not just the best among the rows shown.

## Transfer to an actual proof

1. Write down what one additional step earns and what new costs it creates.
2. Prove the costs over the **whole** chain, with constants or uniform bounds in the parameters that matter. Pairwise interactions are one reason the cost can grow as $m^2$.
3. Decide whether you are maximizing a net gain or choosing the largest repetition count allowed by a budget. These are different questions.
4. Substitute the proposed repetition count into every bound before claiming the gain.

In the [Alpöge–Claude RH outline, §§9–10 and 14](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf), repeating the theta lifts amplifies a prime-sum remainder by $m$. Several costs are quadratic in $m$. Comparing terms of size $m^2 b$ with a budget on the scale $xb$, before logarithmic factors and constants, explains why the proof uses $m$ on the scale of $\sqrt{x}$. Dividing by $m$ then yields the square-root scale in the bound. The proof needs actual admissible parameters and arithmetic bounds; the factors-of-two model gives neither and is not an RH argument.

**Failure test:** A negative next step is not enough to rule out a better later stopping point. Stop on that basis only if you prove that later net marginal gains cannot turn positive (as in the toy model), or bound the remaining cumulative gain directly. If the cost bound itself is only a guess, first test or prove it rather than optimizing against it.
