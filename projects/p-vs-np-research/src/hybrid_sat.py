"""Decide signed 3-CNF using a supplied set of variables and a 2-SAT solver.

Variables are numbered 1 through n. Negative integers denote negated literals.
hybrid_witness returns a model as an integer bitmask, or None for UNSAT.
Every three-variable clause must either meet the supplied set or be subsumed
by a shorter input clause. The set may be empty or contain every variable.
"""

from itertools import combinations, product
from math import comb
from random import Random

from prefix_sat import PrefixSolver


def _postorder(graph):
    """Iterative DFS finishing order, including isolated vertices."""
    seen = set()
    order = []
    for root in range(len(graph)):
        if root in seen:
            continue
        seen.add(root)
        stack = [(root, 0)]
        while stack:
            vertex, offset = stack[-1]
            if offset == len(graph[vertex]):
                order.append(vertex)
                stack.pop()
                continue
            nxt = graph[vertex][offset]
            stack[-1] = (vertex, offset + 1)
            if nxt not in seen:
                seen.add(nxt)
                stack.append((nxt, 0))
    return order


def _two_sat(variable_count, clauses):
    """Solve binary clauses on consecutive, local variables, including units."""
    graph = [[] for _ in range(2 * variable_count)]
    reverse = [[] for _ in graph]
    for clause in clauses:
        if not clause:
            return None
        first = clause[0]
        last = clause[-1]
        a = 2 * (abs(first) - 1) + int(first < 0)
        b = 2 * (abs(last) - 1) + int(last < 0)
        for source, target in ((a ^ 1, b), (b ^ 1, a)):
            graph[source].append(target)
            reverse[target].append(source)
    component = [-1] * len(graph)
    for label, root in enumerate(reversed(_postorder(graph))):
        if component[root] >= 0:
            continue
        component[root] = label
        stack = [root]
        while stack:
            for neighbor in reverse[stack.pop()]:
                if component[neighbor] < 0:
                    component[neighbor] = label
                    stack.append(neighbor)
    model = 0
    for i in range(variable_count):
        positive, negative = component[2 * i : 2 * i + 2]
        if positive == negative:
            return None
        if positive > negative:
            model |= 1 << i
    return model


def _local_literal(literal, numbering):
    local = numbering[abs(literal)]
    return local if literal > 0 else -local


def _expand(local_model, variables):
    return sum(1 << (var - 1) for i, var in enumerate(variables)
               if local_model & (1 << i))


def _true(model, literal):
    return bool(model & (1 << (abs(literal) - 1))) == (literal > 0)


def _normalize(variable_count, clauses):
    if type(variable_count) is not int or variable_count < 0:
        raise ValueError("variable_count must be a nonnegative integer")
    normalized = set()
    for clause in clauses:
        values = tuple(clause)
        if any(type(lit) is not int or not 1 <= abs(lit) <= variable_count for lit in values):
            raise ValueError("invalid literal")
        unique = set(values)
        if any(-lit in unique for lit in unique):
            continue
        if len(unique) > 3:
            raise ValueError("expected a clause of width at most three")
        normalized.add(tuple(sorted(unique)))
    return normalized


def find_near_split_core(variable_count, clauses, missing_budget=0):
    """Find B meeting every ternary scope with at most missing_budget holes inside.

    Returns a tuple of 1-based variables, possibly empty. None means that the
    specified structural budget is impossible. SAT may still have either answer.
    Unlike hybrid_witness's permissive supplied-core check, here all normalized
    ternary scopes count, even when a shorter input clause subsumes them.
    """
    normalized = _normalize(variable_count, clauses)
    if type(missing_budget) is not int or missing_budget < 0:
        raise ValueError("missing_budget must be a nonnegative integer")
    edges = {tuple(sorted(map(abs, clause))) for clause in normalized if len(clause) == 3}
    r = 2
    while r < variable_count and comb(r + 1, 3) <= missing_budget:
        r += 1
    # A valid solution on the newly extended prefix differs from the old one
    # on at most r old core members, r old exterior members, and the new vertex.
    max_flips = 2 * r + 1
    old = frozenset()
    prefix_edges = []
    by_last = [[] for _ in range(variable_count + 1)]
    for edge in sorted(edges):
        by_last[edge[-1]].append(edge)
    for last in range(1, variable_count + 1):
        prefix_edges.extend(by_last[last])
        pending = [(old, frozenset())]
        while pending:
            core, moved = pending.pop()
            uncovered = next((e for e in prefix_edges if core.isdisjoint(e)), None)
            if uncovered is not None:
                candidates = uncovered
            else:
                missing = 0
                incident = set()
                for triple in combinations(sorted(core), 3):
                    if triple not in edges:
                        missing += 1
                        incident.update(triple)
                        if missing > missing_budget:
                            break
                if missing <= missing_budget:
                    old = core
                    break
                candidates = sorted(incident)
            if len(moved) < max_flips:
                for v in reversed(candidates):
                    if v not in moved:
                        pending.append((core ^ {v}, moved | {v}))
        else:
            return None
    return tuple(sorted(old))


def hybrid_witness(variable_count, clauses, backdoor, *, stats=None):
    """Return one satisfying bitmask or None. Invalid input raises ValueError.

    The order of backdoor controls the enumeration order. stats, if provided,
    receives the core size, missing triple count, attempted core models, and
    number of calls to the binary solver (including an outside-only precheck).
    """
    normalized = _normalize(variable_count, clauses)
    core = tuple(backdoor)
    if any(type(var) is not int or not 1 <= var <= variable_count for var in core):
        raise ValueError("invalid backdoor variable")
    if len(set(core)) != len(core):
        raise ValueError("backdoor contains duplicate variables")

    core_vars = set(core)
    outside = tuple(i for i in range(1, variable_count + 1) if i not in core_vars)
    core_ids = {var: i + 1 for i, var in enumerate(core)}
    outside_ids = {var: i + 1 for i, var in enumerate(outside)}
    internal, external, mixed = [], [], []
    for clause in sorted(normalized):
        left = tuple(_local_literal(lit, core_ids) for lit in clause if abs(lit) in core_vars)
        right = tuple(_local_literal(lit, outside_ids) for lit in clause if abs(lit) not in core_vars)
        if not right:
            internal.append(left)
        elif not left:
            if len(right) == 3:
                if any(subset in normalized for k in range(3) for subset in combinations(clause, k)):
                    continue
                raise ValueError(f"backdoor misses ternary clause {clause}")
            external.append(right)
        else:
            mixed.append((left, right))

    core_solver = PrefixSolver(len(core), internal)
    if stats is not None:
        stats.update(core_size=len(core), missing_core_triples=core_solver.missing_triples,
                     attempted_core_models=0, two_sat_calls=0)
    if core_solver.has_empty_clause:
        return None
    base_model = 0
    if external:
        if stats is not None:
            stats["two_sat_calls"] += 1
        base_model = _two_sat(len(outside), external)
        if base_model is None:
            return None
    for part in core_solver.models():
        if stats is not None:
            stats["attempted_core_models"] += 1
        remaining = [right for left, right in mixed if not any(_true(part, lit) for lit in left)]
        tail = base_model
        if any(not any(_true(base_model, lit) for lit in row) for row in remaining):
            if stats is not None:
                stats["two_sat_calls"] += 1
            tail = _two_sat(len(outside), external + remaining)
        if tail is not None:
            return _expand(part, core) | _expand(tail, outside)
    return None


def solve_signed(variable_count, clauses, *, missing_budget=0, stats=None):
    """Return a satisfying bitmask, or None if the signed 3-CNF is unsatisfiable.

    The budget is the maximum number of missing triples accepted in the
    structural search. When the whole formula meets that budget, enumerate
    its feasible prefixes directly. Otherwise try a near-split core and solve
    its exterior by 2-SAT. If there is no such core, use exact unrestricted
    prefix search, which can take exponential time.

    When provided, stats is reset for this call. Its method and core_status
    distinguish exhausting the structural search from deciding unsatisfiability.
    """
    if stats is not None:
        stats.clear()
    if type(missing_budget) is not int or missing_budget < 0:
        raise ValueError("missing_budget must be a nonnegative integer")
    formula = _normalize(variable_count, clauses)
    prefix = PrefixSolver(variable_count, formula)
    if stats is not None:
        stats.update(missing_budget=missing_budget, missing_global_triples=prefix.missing_triples)
    if prefix.missing_triples <= missing_budget:
        if stats is not None:
            stats.update(method="dense_prefix", core_status="not_searched")
        return next(prefix.models(stats), None)

    core = find_near_split_core(variable_count, formula, missing_budget)
    if core is not None:
        if stats is not None:
            stats.update(method="core_2sat", core_status="found", core=core)
        return hybrid_witness(variable_count, formula, core, stats=stats)

    if stats is not None:
        stats.update(method="unrestricted_prefix", core_status="absent_at_budget")
    return next(prefix.models(stats), None)


def _brute(n, clauses):
    return {a for a in range(1 << n) if all(any(_true(a, l) for l in c) for c in clauses)}


def _check_core_discovery():
    rng = Random(120454)
    cases = 0
    for n in range(10):
        triples = list(combinations(range(1, n + 1), 3))
        samples = 1 << len(triples) if n <= 5 else 100
        masks = range(samples) if n <= 5 else (rng.getrandbits(len(triples)) for _ in range(samples))
        for mask in masks:
            edges = {t for i, t in enumerate(triples) if mask & (1 << i)}
            def holes(core):
                core = set(core)
                if any(core.isdisjoint(t) for t in edges):
                    return None
                return sum(t not in edges for t in combinations(sorted(core), 3))
            optimum = min(h for a in range(1 << n)
                          if (h := holes(i + 1 for i in range(n) if a & (1 << i))) is not None)
            for q in sorted({0, max(0, optimum - 1), optimum, optimum + 1}):
                actual = find_near_split_core(n, edges, q)
                assert (actual is not None) == (q >= optimum)
                if actual is not None:
                    assert holes(actual) <= q
                cases += 1
    print(f"{cases} automatic core-detection decisions agreed with exhaustive partition search.")


def example(b, g):
    """Dense ternary core of size b controls the signs of a bipartite exterior."""
    if b < 3 or g < 1:
        raise ValueError("requires at least three core variables and one exterior pair")
    core = tuple(range(1, b + 1))
    clauses = list(combinations(core, 3))
    for u, v in product(range(b + 1, b + g + 1), range(b + g + 1, b + 2 * g + 1)):
        clauses.extend([(-1, u, v), (1, -u, -v)])
    return b + 2 * g, clauses, core


def run_checks():
    binary_clauses = [(1,), (-1,), (2,), (-2,), (1, 2), (1, -2), (-1, 2), (-1, -2)]
    for subset in range(1 << len(binary_clauses)):
        clauses = [c for i, c in enumerate(binary_clauses) if subset & (1 << i)]
        allowed = _brute(2, clauses)
        witness = hybrid_witness(2, clauses, [])
        assert (witness in allowed) if allowed else (witness is None)

    rng = Random(619097)
    checks = 0
    for n in range(9):
        for _ in range(60):
            core = rng.sample(range(1, n + 1), rng.randrange(n + 1))
            clauses = []
            for _ in range(rng.randrange(21)):
                width = rng.randrange(1, min(n, 3) + 1) if n else 0
                vars_ = rng.sample(range(1, n + 1), width)
                if width == 3 and not set(core).intersection(vars_):
                    vars_.pop()
                clauses.append(tuple(var if rng.randrange(2) else -var for var in vars_))
            allowed = _brute(n, clauses)
            witness = hybrid_witness(n, clauses, core)
            assert (witness in allowed) if allowed else (witness is None)
            checks += 1
    assert hybrid_witness(4, [(1, -1, 2, 3), (2, 2), (2, 3, 4)], []) is not None
    assert hybrid_witness(0, [], []) == 0
    assert hybrid_witness(0, [()], []) is None
    for clauses, core in [([(1, 2, 3)], []), ([(0,)], []), ([], [4]), ([], [2, 2])]:
        try:
            hybrid_witness(3, clauses, core)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid input accepted")
    n, clauses, core = example(5, 3)
    count = (1 + 5 + 10) * (2 ** 4 - 1)
    assert len(_brute(n, clauses)) == count
    for g in (3, 20):
        n, clauses, core = example(5, g)
        result = hybrid_witness(n, clauses, core)
        assert result is not None and all(any(_true(result, lit) for lit in c) for c in clauses)
        outside_bit = len(core) + 1
        inconsistent = clauses + [(s, t) for s in (-1, 1) for t in (-outside_bit, outside_bit)]
        stats = {}
        assert hybrid_witness(n, inconsistent, core, stats=stats) is None
        assert stats["attempted_core_models"] == 16
    print(f"All 256 two-variable binary formulas and {checks} signed hybrid fixtures matched brute force.")
    print("Four invalid inputs rejected. Coupled positive and negative controls passed up to 45 variables.")


def _check_solver_dispatch():
    dense = [(1, 2, -3)]
    separated = [(1, 2, 3), (4, 5, 6), (7, 8, 9)]
    fixtures = [
        (0, [], 0, "dense_prefix"),
        (3, dense, 0, "dense_prefix"),
        (3, dense + [()], 0, "dense_prefix"),
        (4, [(1, -2), (3, 4)], 0, "core_2sat"),
        (9, separated, 1, "core_2sat"),
        (9, separated, 0, "unrestricted_prefix"),
        (9, separated + [(1,), (-1,)], 0, "unrestricted_prefix"),
    ]
    stats = {"old_result": 42}
    for n, formula, budget, method in fixtures:
        expected = _brute(n, formula)
        witness = solve_signed(n, (clause for clause in formula), missing_budget=budget, stats=stats)
        assert (witness in expected) if expected else (witness is None)
        assert stats["method"] == method and "old_result" not in stats
        if method == "core_2sat":
            assert stats["core_status"] == "found" and "live_prefixes" not in stats
        else:
            assert "core" not in stats
            assert stats["core_status"] == ("not_searched" if method == "dense_prefix"
                                           else "absent_at_budget")
    for invalid in (-1, True, 1.5):
        try:
            solve_signed(3, dense, missing_budget=invalid, stats=stats)
        except ValueError:
            assert not stats
        else:
            raise AssertionError("invalid budget accepted")
    print("Seven end-to-end dispatcher fixtures and three invalid budgets passed.")


if __name__ == "__main__":
    run_checks()
    _check_core_discovery()
    _check_solver_dispatch()
