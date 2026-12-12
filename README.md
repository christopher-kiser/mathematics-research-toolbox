# Mathematics Research Toolbox

A personal collection of reusable ways to work on major mathematical problems across fields. Organized by **method**, not by conjecture. Riemann is the first worked example, not the scope of the toolbox.

## Methods

- [Count the interior, label the exterior](methods/count-the-interior-label-the-exterior.md): Replace open-ended tracking with uniform labels, an independently verified total, and an explicit boundary check.

- [Measure the same object two ways](methods/measure-the-same-object-two-ways.md): Encode a hard estimate in a mathematical object, bound the object independently, and check whether the gain survives normalization and losses.
- [Exchange two steps and track the defect](methods/exchange-two-steps-and-track-the-defect.md): Compare whole constructions by changing their order one certified square at a time, with an exact correction at each swap.
- [Pull the test back through the kernel](methods/pull-the-test-back-through-the-kernel.md): Evaluate a needed pairing on the input side, with its measure, precision and normalization intact.
- [Budget each repetition](methods/budget-each-repetition.md): Track marginal gain and accumulating cost before choosing how far to repeat a construction.
- [Choose the auxiliary parameter after fixing the target](methods/choose-the-auxiliary-after-the-target.md): Find one choice that jointly avoids interference, then apply the bound with that choice fixed.
- [Change the local witness, not the global object](methods/change-the-local-witness-not-the-global-object.md): Let the witness vary by place, but account for the exact correction back to one object before applying a global identity. [Price the missing directions](methods/change-the-local-witness-not-the-global-object.md#price-the-missing-directions-before-completing-a-basis) when the identity requires a full basis.
- [Use pairwise overlap to find new directions](methods/use-pairwise-overlap-to-find-new-directions.md): Bound redundancy across candidate blocks, then select blocks that add provable rank.
- [Price congruence constraints by their elementary divisors](methods/price-congruences-by-elementary-divisors.md): Count the effective prime-power restrictions, not the displayed equations. [Price shared repairs jointly](methods/price-congruences-by-elementary-divisors.md#choose-shared-repairs-before-pricing-them) when one restriction can kill several couplings. [Benchmark a bilinear repair](methods/price-congruences-by-elementary-divisors.md#benchmark-a-bilinear-repair-against-its-unrestricted-minimum) to separate inherent index cost from restrictions on the allowed repairs. [Test whether several pairings admit one repair](methods/price-congruences-by-elementary-divisors.md#test-whether-several-pairings-admit-one-repair) before treating scalar bounds as sharp.
- [Use positivity to make a hidden pole detectable](methods/use-positivity-to-detect-a-pole.md): Convert a one-sided bound into a nonnegative transform and check the real-axis pole signs.

- [Break a summary with one common completion](methods/break-a-summary-with-a-common-completion.md): Find two states that look identical to the proposed algorithm but require different answers when given the same continuation.
- [Project onto the one missing direction](methods/project-onto-the-missing-direction.md): Use an exact scalar test to distinguish a genuinely new contribution from a recombination of known ones.
- [Prove both bounds on the same family](methods/prove-both-bounds-on-the-same-family.md): Turn evidence about individual examples into a family-wide proof obligation with explicit hypotheses and margins.

- [Fit the certificate to its exact kernel](methods/fit-the-certificate-to-its-exact-kernel.md): Use a numerical solution to discover the equalities, then construct and check an exact certificate on that smaller space.
- [Cancel local defects before using singular weights](methods/cancel-local-defects-before-weighting.md): Identify finitely many local terms that make a weighted error estimate fail, then correct or track them exactly.
- [Move a sign test to an integrated tail](methods/move-sign-tests-to-an-integrated-tail.md): Preserve the weighted target exactly while replacing a failed pointwise sign condition with a weaker one.
- [Combine an index bound with prime exclusions](methods/combine-an-index-bound-with-prime-exclusions.md): Certify generation by bounding a lattice index and ruling out its remaining prime divisors.
- [Certify every touched constraint before eliminating a solved component](methods/certify-every-touched-constraint.md): Recover a tractable hidden subproblem, prove its assignment satisfies every original constraint it touches (an autarky), and solve only the untouched residual; distinguishes known autarky theory from the P-versus-NP repository's unreviewed hidden-graph decoder.

- [Test residual symmetry before enumerating lattices](methods/test-residual-symmetry-before-enumerating-lattices.md): Reduce the actual symmetry action modulo a prime to decide whether changing the lattice can repair an embedding obstruction.
- [Change the test function before bounding the signed side](methods/change-the-test-function-before-bounding-the-signed-side.md): Re-derive an explicit-formula certificate with different zero weights, pricing the increased prime cutoff and keeping conditional rank bounds separate from a uniform proof.

- [Embed the target in an admissible host](methods/embed-the-target-in-an-admissible-host.md): Enlarge the setting to meet the proof's hypotheses, then check the exact implication back to the original target.

- [Isolate a failed proof check](methods/isolate-a-failed-proof-check.md): Change one test variable, freeze what was proved, and challenge the evidence handoff before rerunning.

[Audit and reproduction notes](audits/2026-12-05-toolbox-audit.md)

## How to use this toolbox

**Start here for AI-assisted research:** Read and apply [the research standard in `AGENTS.md`](AGENTS.md) before choosing or continuing a branch. If you use the toolbox from a chat or another repo, load that file explicitly alongside the relevant method. Name the live proof obligation, what the next action can prove, and what would make you stop.

Before picking an approach, scan the methods for a mechanism that fits the precise obstacle. Treat a method from another project as a diagnostic until the target's hypotheses and a proof of the transfer are in hand. Start with a small case you can calculate and explain. Record what the case shows, what still needs proof at scale, and the fastest serious test that could rule the approach out.

Add a method when it gives a reusable move. Give each entry a trigger, a workflow, proof obligations, a worked example, failure modes, and source links. Keep conjectures, toy examples, and verified results distinct.

### Admission standard for future methods

Keep a method only if it adds a distinct move, has a traceable primary source with a demonstrated result (or a reproducible result from our own work), and has a small exact control. Record what it assumes, when to stop, what it does not prove, and a plausible future use. Label preprints, unpublished project results, and hypothetical transfers separately. Do not add techniques on reputation, sample counts, or speculation alone.

## Research projects

- [P versus NP research](https://github.com/christopher-kiser/P_VS_-NP_Research) contains the current signed 3-SAT proofs, solvers, exhaustive checks and executed notebook. The [initial research snapshot](projects/p-vs-np-research/README.md) is also available here.
- [Hodge conjecture research](https://github.com/christopher-kiser/hodge-conjecture-research): K3 correspondences and a single missing direction in the working family.
- [Birch and Swinnerton-Dyer research](https://github.com/christopher-kiser/birch-swinnerton-dyer-research): separate arithmetic and analytic rank certificates and a family-wide nonvanishing target.
