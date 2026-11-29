# Measure the same object two ways

**Use when:** A direct attack on a sum, cancellation bound, or extremal quantity has stalled, and an exact identity or structural constraint might encode it in an object you can control by another method.

## How to use it

1. **Name the target.** Write the exact bound, sign, parameter range, and uniformity you need.
2. **Find an encoding.** Prove that the target leaves a measurable trace in an object, such as a valuation, a coefficient, or a determinant. An analogy alone is not an encoding.
3. **Find a second measurement.** Bound that same object independently using size, geometry, or analysis. Write both estimates next to each other and put them in the same normalization.
4. **Count the losses.** Check nonvanishing before dividing. Track denominators, constants, discarded dimensions, and errors as the scale grows. If the construction repeats, bound both what each repetition buys and what the entire chain costs.
5. **Try to break it.** Work out a small case, then change one assumption or parameter. State the first missing lemma before generalizing.

## What must be proved

An exact link to the target, two compatible bounds on the same nonzero object, and a net gain that survives uniformly in the regime required. A toy case can show how the mechanism works; it cannot establish the uniform estimate.

## Worked example: inert primes and the lemniscate sine

In the toy calculation in [Rubinstein’s outline, §§6–7 and Appendix A.1](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf), inert-prime divisibility constrains certain lemniscate-sine derivatives. The function’s complex geometry, including its poles and period, gives a second way to estimate size. If a derivative is $A_n$, the squared Gaussian norm of its degree-$n$ Taylor term is $A_n^2/n!$, not $A_n^2$. The factorial changes the valuation accounting, so divisibility by itself does not give the desired bound.

The full formal RH argument uses a different, richer object: iterated theta lifts and a Gram determinant. The upper and lower bounds share a main term; controlling the rank, denominators, and accumulated errors lets that main term cancel. This example illustrates the method. It is not a proof of RH or a claim about the exact historical route to the discovery.

## Failure modes

- The two estimates apply to different objects or to different normalizations.
- The encoded quantity is only correlated with the target, rather than tied to it by a theorem.
- A zero determinant makes the comparison vacuous.
- Local savings do not add up to a uniform global bound.
- The error, denominator, or completion cost can match or exceed the gain.
