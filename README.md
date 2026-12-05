# Mathematics Research Toolbox

A personal collection of reusable ways to work on major mathematical problems across fields. Organized by **method**, not by conjecture. Riemann is the first worked example, not the scope of the toolbox.

## Methods

- [Measure the same object two ways](methods/measure-the-same-object-two-ways.md): Encode a hard estimate in a mathematical object, bound the object independently, and check whether the gain survives normalization and losses.
- [Budget each repetition](methods/budget-each-repetition.md): Track marginal gain and accumulating cost before choosing how far to repeat a construction.
- [Choose the auxiliary parameter after fixing the target](methods/choose-the-auxiliary-after-the-target.md): Find one choice that jointly avoids interference, then apply the bound with that choice fixed.
- [Change the local witness, not the global object](methods/change-the-local-witness-not-the-global-object.md): Let the witness vary by place, but account for the exact correction back to one object before applying a global identity.
- [Use pairwise overlap to find new directions](methods/use-pairwise-overlap-to-find-new-directions.md): Bound redundancy across candidate blocks, then select blocks that add provable rank.
- [Price congruence constraints by their elementary divisors](methods/price-congruences-by-elementary-divisors.md): Count the effective prime-power restrictions, not the displayed equations.
- [Use positivity to make a hidden pole detectable](methods/use-positivity-to-detect-a-pole.md): Convert a one-sided bound into a nonnegative transform and check the real-axis pole signs.

## How to use this toolbox

Before picking an approach, scan the methods for a mechanism that fits the precise obstacle. Start with a small case you can calculate and explain. Record what the case shows, what still needs proof at scale, and the fastest serious test that could rule the approach out.

Add a method when it gives a reusable move. Give each entry a trigger, a workflow, proof obligations, a worked example, failure modes, and source links. Keep conjectures, toy examples, and verified results distinct.

## Research projects

- [P versus NP research](https://github.com/christopher-kiser/P_VS_-NP_Research) contains the current signed 3-SAT proofs, solvers, exhaustive checks and executed notebook. The [initial research snapshot](projects/p-vs-np-research/README.md) is also available here.
