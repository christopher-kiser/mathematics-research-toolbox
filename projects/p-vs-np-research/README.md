# P versus NP research

This project studies deterministic algorithms for 3-SAT and the conditions under which they recover a satisfying assignment in polynomial time. The unrestricted question remains open. [Clay Mathematics Institute](https://www.claymath.org/millennium/p-vs-np/)

## Results

1. **Shared parities across a cut.** On a supplied tree of logarithmic boundary width, the affine solver decides the formula and recovers a witness in polynomial time. The note proves the width bound and gives a family for which every tree is wide. It also records the exact lower bounds for two attempted compressions. [Proof](research/01-affine-sat.md) · [Solver](src/affine_sat_solver.py) · [Executed notebook](notebooks/affine_sat_research.ipynb)
2. **Complete and incomplete triple scopes.** The signed prefix solver handles every signing of the earlier wide family. The published complete-case argument extends to a worst-case bound in the number of missing triples. [Proof and attribution](research/02-signed-prefixes.md) · [Enumeration, counting and witness search](src/prefix_sat.py)
3. **Find a dense subset and solve the rest as 2-SAT.** The solver searches for variables meeting every ternary clause, with a bounded number of holes inside that set. It certifies the structural condition itself, tests internally feasible assignments, and recovers a full witness. When the structure is absent it can continue with unrestricted exact search. [Derivation, tests and limits](research/02-signed-prefixes.md) · [Solver](src/hybrid_sat.py)

## Reproduce

Python 3.10 or later is sufficient. Run from this snapshot's root (`projects/p-vs-np-research/` within the toolbox).

```sh
python3 src/affine_sat_solver.py
python3 checks/check_join_bounds.py
python3 src/prefix_sat.py
python3 src/hybrid_sat.py
```

For a signed ordinary clause, a positive integer means a variable and a negative integer its negation. This example solves a formula from this snapshot's root.

```sh
PYTHONPATH=src python3 -c 'from hybrid_sat import solve_signed; print(solve_signed(2, [(1, 2), (-1, 2), (1, -2)]))'
```

The output is the bitmask `3`, which sets both variables true. `None` means unsatisfiable. The affine solver uses a separate input format for disjunctions of parity equations, described in its module and notebook. Runtime claims are proved for the stated input families. The scripts test correctness on finite instances and make no benchmark claim.
