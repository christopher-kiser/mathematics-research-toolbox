"""Enumerate, count, or find models of a signed Boolean 3-CNF.

Variables are numbered 1 through n. Each clause is a sequence of signed
integers, for example (1, -2, 3). A model is a nonnegative integer with bit
j-1 set exactly when variable j is true. The standard library is sufficient.

The self-checks compare complete and incomplete signed formulas
against exhaustive search. Run it with python3 prefix_sat.py.
"""

from itertools import combinations, product
from math import comb
from random import Random


def live_bound(variable_count, missing_triples):
    """Upper bound on live prefixes with this many variables and missing scopes.

    For every constrained triple, at least one local bit pattern is forbidden.
    A shattered set of size >= 3 can contain only missing triples. The
    Kruskal-Katona shadow bound then bounds the number of such shattered sets.
    """
    if variable_count < 0 or not 0 <= missing_triples <= comb(variable_count, 3):
        raise ValueError("invalid count of variables or missing triples")
    low, high = 2, max(2, variable_count)
    while low < high:
        middle = (low + high) // 2
        if comb(middle, 3) >= missing_triples:
            high = middle
        else:
            low = middle + 1
    extra = (1 << low) - 1 - low - comb(low, 2)
    return 1 + variable_count + comb(variable_count, 2) + extra


class PrefixSolver:
    """Test each clause as soon as its last variable is assigned."""

    def __init__(self, variable_count, clauses, order=None):
        if type(variable_count) is not int or variable_count < 0:
            raise ValueError("variable_count must be a nonnegative integer")
        self.variable_count = variable_count
        self.order = tuple(range(1, variable_count + 1) if order is None else order)
        if (any(type(var) is not int for var in self.order)
                or sorted(self.order) != list(range(1, variable_count + 1))):
            raise ValueError("order must be a permutation of 1 through variable_count")
        positions = {var: index for index, var in enumerate(self.order)}
        self.buckets = [[] for _ in self.order]
        self.has_empty_clause = False
        triple_scopes = set()
        for clause in clauses:
            values = tuple(clause)
            if any(type(lit) is not int or not 1 <= abs(lit) <= variable_count
                   for lit in values):
                raise ValueError("invalid literal")
            literals = set(values)
            if any(-lit in literals for lit in literals):
                continue
            if len(literals) > 3:
                raise ValueError("expected at most three different literals")
            if not literals:
                self.has_empty_clause = True
                continue
            if len(literals) == 3:
                triple_scopes.add(tuple(sorted(abs(lit) for lit in literals)))
            last = max(literals, key=lambda lit: positions[abs(lit)])
            earlier = literals - {last}
            earlier_mask = sum(1 << (abs(lit) - 1) for lit in earlier)
            forbidden = sum(1 << (abs(lit) - 1) for lit in earlier if lit < 0)
            required_value = int(last > 0)
            self.buckets[positions[abs(last)]].append(
                (earlier_mask, forbidden, required_value)
            )
        self.missing_triples = comb(variable_count, 3) - len(triple_scopes)

    def models(self, stats=None):
        """Yield each satisfying assignment once, including unused variable bits.

        Optional stats contains live_prefixes, counting all visited prefixes
        at each depth. Consume the generator fully for exhaustive statistics.
        """
        live = [0] * (self.variable_count + 1)
        if stats is not None:
            stats["live_prefixes"] = live
        if self.has_empty_clause:
            return
        pending = [(0, 0)]
        while pending:
            level, assignment = pending.pop()
            live[level] += 1
            if level == self.variable_count:
                yield assignment
                continue
            allowed = 3  # Bit zero permits false and bit one permits true.
            for earlier_mask, forbidden, required_value in self.buckets[level]:
                if assignment & earlier_mask == forbidden:
                    allowed &= 1 << required_value
                    if allowed == 0:
                        break
            if allowed & 2:
                var_bit = 1 << (self.order[level] - 1)
                pending.append((level + 1, assignment | var_bit))
            if allowed & 1:
                pending.append((level + 1, assignment))

    def witness(self):
        """Return one model, or None if the formula is unsatisfiable."""
        return next(self.models(), None)

    def count(self):
        """Count all models, including those differing only in unused variables."""
        return sum(1 for _ in self.models())


def brute_models(n, clauses):
    def satisfies(assignment, literal):
        return bool(assignment & (1 << (abs(literal) - 1))) == (literal > 0)
    return {a for a in range(1 << n)
            if all(any(satisfies(a, lit) for lit in clause) for clause in clauses)}


def signed_clause(triple, forbidden):
    return tuple(-var if forbidden & (1 << index) else var
                 for index, var in enumerate(triple))


def coverage_pair():
    """On the same 56 scopes, build the notebook's 37-model and zero-model pair."""
    triples = list(combinations(range(1, 9), 3))
    remaining = list(range(256))
    negative = []
    for triple in triples:
        def pattern(a):
            return sum(((a >> (v - 1)) & 1) << j for j, v in enumerate(triple))
        buckets = [[] for _ in range(8)]
        for assignment in remaining:
            buckets[pattern(assignment)].append(assignment)
        forbidden = max(range(8), key=lambda i: len(buckets[i]))
        negative.append(signed_clause(triple, forbidden))
        remaining = [a for i, group in enumerate(buckets) if i != forbidden for a in group]
    return triples, negative


def check_instance(n, clauses, order=None):
    solver = PrefixSolver(n, clauses, order)
    stats = {}
    actual = list(solver.models(stats))
    expected = brute_models(n, clauses)
    assert len(actual) == len(expected) and set(actual) == expected
    assert all(c <= live_bound(depth, min(solver.missing_triples, comb(depth, 3)))
               for depth, c in enumerate(stats["live_prefixes"]))
    witness = solver.witness()
    assert (witness is None and not expected) or witness in expected
    assert solver.count() == len(expected)
    return stats["live_prefixes"]


def run_checks():
    scopes = list(combinations(range(1, 5), 3))
    for signs in product(range(8), repeat=len(scopes)):
        clauses = [signed_clause(scope, forbidden) for scope, forbidden in zip(scopes, signs)]
        check_instance(4, clauses)
    print("All 4,096 complete four-variable single-clause-per-triple signings passed.")

    random = Random(731592)
    for _ in range(240):
        n = random.randrange(9)
        clauses = []
        for _ in range(random.randrange(18)):
            width = random.randrange(1, 4) if n else 0
            clauses.append(tuple(random.choice((-1, 1)) * random.randrange(1, n + 1)
                                 for _ in range(width)))
        order = list(range(1, n + 1))
        random.shuffle(order)
        check_instance(n, clauses, order)
    for n, clauses in [(0, []), (0, [()]), (4, [(1, -1), (-3, -3), (2,)])]:
        check_instance(n, clauses)
    print("240 incomplete or repeated-literal instances and three edge cases passed.")

    positive, negative = coverage_pair()
    for clauses, expected in ((positive, 37), (negative, 0)):
        profile = check_instance(8, clauses)
        assert profile[-1] == expected
        print(f"Same 56 scopes: {expected} models, prefix profile {profile}.")

    for n in range(3, 10):
        for r in range(2, n + 1):
            clauses = [s for s in combinations(range(1, n + 1), 3) if max(s) > r]
            result = check_instance(n, clauses)
            assert result[-1] == live_bound(n, comb(r, 3))
    print("All 35 positive extremal instances attained the stated table-size bound.")


if __name__ == "__main__":
    run_checks()
