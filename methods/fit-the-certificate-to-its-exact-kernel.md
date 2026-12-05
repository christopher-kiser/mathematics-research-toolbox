# Fit the certificate to its exact kernel

**Use when:** An inequality admits a positive-semidefinite (PSD) or sum-of-squares certificate, and a numerical solver finds a nearly sharp answer with near-zero eigenvalues.

## What working researchers did

In [Optimality and uniqueness of the D₄ root system](https://arxiv.org/abs/2404.18794), David de Laat, Nando Leijenhorst and Willem de Muinck Keizer use an exact semidefinite bound for the four-dimensional kissing configuration. Their workflow reconstructs exact kernel vectors from numerical information, then solves the exact constraints and verifies feasibility. They also supply [certificate data](https://doi.org/10.4121/74ce1c25-6fca-4680-8a36-e9c18e7e9594.v1). This is an example of obtaining a theorem from a numerical search, not from trusting the solver tolerance.

## The move

1. Derive the certificate format from the original inequality first. List the identities, the PSD requirements, and the objective value that suffices.
2. Use the approximate solution to guess which directions are killed exactly. Prefer independent reasons such as equality cases or symmetry. Numerical singular vectors are clues, not evidence.
3. Impose the guessed kernel as exact linear constraints. Solve the remaining constraints over the appropriate exact field. Recheck the coefficient identities and objective, and prove every block PSD, for example with exact Gram factors or an exact nullspace and certified positive definiteness on a complement.
4. Save the certificate separately from the search code. An independent checker should reject a broken identity or a negative direction without reproducing the solver run.

## Worked control

Take a symmetric 2×2 matrix with first row (1, 1/2) and inferred kernel vector (1, −2). Imposing that kernel gives lower-right entry 1/4 exactly. The quadratic form is (x + y/2)², so it is PSD, and the vector is indeed killed. Rounding the lower-right entry to 249/1000 instead yields −1/250 on (1, −2), even though the entries look almost identical.

## Where it transfers, and where to stop

Useful for a finite inequality certificate in analysis, geometry, or a proof search on a restricted model. Start with one small inequality whose certificate is known and check that a deliberately bad rounding is rejected. Before using it on a Millennium problem, prove why that particular finite certificate implies the infinite or unrestricted assertion. Do not assume that an exact optimum is rational, that a guessed kernel is correct, or that failure at one relaxation proves impossibility. This differs from projecting onto a missing direction: the kernel is a constraint on an exact certificate, not a score for candidates.
