"""Exact satisfiability of conjunctions of disjunctions of affine Boolean equations.

solve(clauses, tree=None) returns a Boolean. A literal (mask, rhs) asks whether
the parity of (mask & assignment) equals rhs. A clause is a sequence of literals.
A decomposition tree is a clause index or a pair of subtrees. The default tree
splits consecutive clauses in half. Rows and assignments are nonnegative integers.
Run this file directly to execute reproducible comparisons with exhaustive search.

The join uses the integer Walsh transform and rectangular multiplication tiled
into square blocks. Large blocks use exact Strassen multiplication. Its width
exponent is log2(7)/2; faster theoretical multiplication can lower the bound.
"""
from dataclasses import dataclass
from itertools import combinations
from random import Random


class Echelon:
    """Binary elimination with a tag recording the same row operations."""
    def __init__(self):
        self.pivots = {}

    def reduce(self, row, tag=0):
        while row:
            pivot = row.bit_length() - 1
            if pivot not in self.pivots:
                break
            other, coefficient = self.pivots[pivot]
            row ^= other
            tag ^= coefficient
        return row, tag

    def insert(self, row, tag=0):
        row, tag = self.reduce(row, tag)
        if row:
            self.pivots[row.bit_length() - 1] = row, tag
        return row, tag


def extend(basis, candidates):
    table = Echelon()
    for row in basis:
        table.insert(row)
    added = []
    for row in candidates:
        if table.insert(row)[0]:
            added.append(row)
    return added


def combine(rows, mask):
    result = 0
    while mask:
        bit = mask & -mask
        result ^= rows[bit.bit_length() - 1]
        mask ^= bit
    return result


def coordinate_table(rows):
    table = Echelon()
    for i, row in enumerate(rows):
        table.insert(row, 1 << i)
    return table


def intersection(first, second):
    """Return a basis for the intersection of the two given spans."""
    table = Echelon()
    for row in first:
        table.insert(row)
    second = extend([], second)
    shared = []
    for i, row in enumerate(second):
        remainder, coefficients = table.insert(row, 1 << i)
        if not remainder:
            shared.append(combine(second, coefficients))
    return shared


def evaluation_map(old_basis, new_basis):
    """Map an evaluation index in the new basis to its old-basis index."""
    if len(old_basis) != len(new_basis):
        raise ValueError("basis dimensions differ")
    table = coordinate_table(new_basis)
    masks = []
    for row in old_basis:
        remainder, coefficients = table.reduce(row)
        if remainder:
            raise ValueError("incompatible boundary bases")
        masks.append(coefficients)
    return [sum((((values & row).bit_count() & 1) << j)
                for j, row in enumerate(masks))
            for values in range(1 << len(new_basis))]


def walsh(values):
    """Unnormalized Walsh-Hadamard transform over the integers."""
    result = list(values)
    stride = 1
    while stride < len(result):
        for start in range(0, len(result), 2 * stride):
            for j in range(start, start + stride):
                x, y = result[j], result[j + stride]
                result[j], result[j + stride] = x + y, x - y
        stride *= 2
    return result


def naive_multiply(left, right):
    columns = list(zip(*right))
    return [[sum(x * y for x, y in zip(row, column)) for column in columns]
            for row in left]


def add_matrices(left, right, sign=1):
    return [[x + sign * y for x, y in zip(row, other)]
            for row, other in zip(left, right)]


def block(matrix, i, j, size):
    return [row[j:j+size] for row in matrix[i:i+size]]


def strassen(left, right, cutoff):
    """Product of two square power-of-two matrices with exact integer entries."""
    n = len(left)
    if n <= cutoff:
        return naive_multiply(left, right)
    h = n // 2
    a, b = block(left, 0, 0, h), block(left, 0, h, h)
    c, d = block(left, h, 0, h), block(left, h, h, h)
    e, f = block(right, 0, 0, h), block(right, 0, h, h)
    g, j = block(right, h, 0, h), block(right, h, h, h)
    p1 = strassen(add_matrices(a, d), add_matrices(e, j), cutoff)
    p2 = strassen(add_matrices(c, d), e, cutoff)
    p3 = strassen(a, add_matrices(f, j, -1), cutoff)
    p4 = strassen(d, add_matrices(g, e, -1), cutoff)
    p5 = strassen(add_matrices(a, b), j, cutoff)
    p6 = strassen(add_matrices(c, a, -1), add_matrices(e, f), cutoff)
    p7 = strassen(add_matrices(b, d, -1), add_matrices(g, j), cutoff)
    c11 = add_matrices(add_matrices(add_matrices(p1, p4), p5, -1), p7)
    c12 = add_matrices(p3, p5)
    c21 = add_matrices(p2, p4)
    c22 = add_matrices(add_matrices(add_matrices(p1, p2, -1), p3), p6)
    return ([x + y for x, y in zip(c11, c12)] +
            [x + y for x, y in zip(c21, c22)])


def multiply(left, right, cutoff=16):
    """Tile a binary-interface rectangular product by its smallest side."""
    rows, inner, cols = len(left), len(right), len(right[0])
    side = min(rows, inner, cols)
    if cutoff < 1:
        raise ValueError("Strassen cutoff must be positive")
    if side <= cutoff or any(v % side for v in (rows, inner, cols)) or side & (side - 1):
        return naive_multiply(left, right)
    if rows == inner == cols:
        return strassen(left, right, cutoff)
    result = [[0] * cols for _ in range(rows)]
    for i in range(0, rows, side):
        for k in range(0, inner, side):
            left_block = block(left, i, k, side)
            for j in range(0, cols, side):
                product = strassen(left_block, block(right, k, j, side), cutoff)
                for di, row in enumerate(product):
                    for dj, value in enumerate(row):
                        result[i+di][j+dj] += value
    return result


def normal_form(left, right, parent):
    ab_all = intersection(left, right)
    common = intersection(ab_all, parent)
    ab = extend(common, ab_all)
    ac = extend(common, intersection(left, parent))
    bc = extend(common, intersection(right, parent))
    pair_span = common + ab + ac + bc
    diagonal_c = extend(pair_span, parent)
    left_right = coordinate_table(left + right)
    diagonal_a, diagonal_b = [], []
    for c in diagonal_c:
        remainder, coefficients = left_right.reduce(c)
        if remainder:
            raise ValueError("parent boundary does not lie in the sum of child boundaries")
        a = combine(left, coefficients & ((1 << len(left)) - 1))
        diagonal_a.append(a)
        diagonal_b.append(a ^ c)
    left_map = evaluation_map(left, common + ab + ac + diagonal_a)
    right_map = evaluation_map(right, common + ab + bc + diagonal_b)
    parent_map = evaluation_map(parent, common + ac + bc + diagonal_c)
    dimensions = tuple(map(len, [common, ab, ac, bc, diagonal_c]))
    return dimensions, left_map, right_map, parent_map


def join(left_basis, right_basis, parent_basis, left, right, stats):
    dimensions, left_map, right_map, parent_map = normal_form(
        left_basis, right_basis, parent_basis)
    nt, ni, nj, nk, nh = [1 << dim for dim in dimensions]
    if stats is not None:
        stats["joins"] += 1
        stats["max_diagonal"] = max(stats["max_diagonal"], dimensions[-1])
    output = [False] * len(parent_map)
    for t in range(nt):
        # The innermost indices here are Walsh frequencies on the diagonal part.
        left_freq = [[walsh([left[left_map[t + nt * (i + ni * (j + nj * u))]]
                             for u in range(nh)])
                      for i in range(ni)] for j in range(nj)]
        right_freq = [[walsh([right[right_map[t + nt * (i + ni * (k + nk * v))]]
                              for v in range(nh)])
                       for k in range(nk)] for i in range(ni)]
        products = []
        for freq in range(nh):
            first = [[cell[freq] for cell in row] for row in left_freq]
            second = [[cell[freq] for cell in row] for row in right_freq]
            products.append(multiply(first, second))
        for j in range(nj):
            for k in range(nk):
                numerators = walsh([product[j][k] for product in products])
                for s, numerator in enumerate(numerators):
                    # Each inverse-transform entry is numerator / nh.
                    if numerator < 0 or numerator % nh:
                        raise ArithmeticError("invalid inverse Walsh result")
                    idx = t + nt * (j + nj * (k + nk * s))
                    output[parent_map[idx]] = numerator > 0
    return output


@dataclass
class Node:
    span: list
    index: object = None
    left: object = None
    right: object = None


def balanced(indices):
    if len(indices) == 1:
        return indices[0]
    mid = len(indices) // 2
    return balanced(indices[:mid]), balanced(indices[mid:])


def solve(clauses, tree=None, *, stats=None):
    """Decide the input exactly. An optional dictionary receives width statistics."""
    clauses = [list(clause) for clause in clauses]
    if any(not isinstance(mask, int) or mask < 0 or rhs not in (0, 1)
           for clause in clauses for mask, rhs in clause):
        raise ValueError("literals need a nonnegative integer mask and a bit")
    if stats is not None:
        stats.update(joins=0, max_width=0, max_diagonal=0)
    if not clauses:
        if tree is not None:
            raise ValueError("the empty formula has no tree")
        return True
    if tree is None:
        tree = balanced(list(range(len(clauses))))
    seen = set()

    def build(t):
        if isinstance(t, int):
            if t < 0 or t >= len(clauses) or t in seen:
                raise ValueError("invalid or repeated clause index")
            seen.add(t)
            return Node(extend([], (row for row, _ in clauses[t])), index=t)
        l, r = t
        left, right = build(l), build(r)
        return Node(left.span + extend(left.span, right.span), left=left, right=right)

    def evaluate(node, outside):
        boundary = intersection(node.span, outside)
        if stats is not None:
            stats["max_width"] = max(stats["max_width"], len(boundary))
        if node.index is not None:
            table = coordinate_table(boundary)
            literals = []
            for row, rhs in clauses[node.index]:
                remainder, coeff = table.reduce(row)
                if remainder:
                    # Either value of this literal's normal extends every signature.
                    return boundary, [True] * (1 << len(boundary))
                literals.append((coeff, rhs))
            values = [any(((mask & s).bit_count() & 1) == rhs
                          for mask, rhs in literals)
                      for s in range(1 << len(boundary))]
            return boundary, values
        outside_left = outside + extend(outside, node.right.span)
        outside_right = outside + extend(outside, node.left.span)
        lb, left = evaluate(node.left, outside_left)
        rb, right = evaluate(node.right, outside_right)
        return boundary, join(lb, rb, boundary, left, right, stats)

    root = build(tree)
    if len(seen) != len(clauses):
        raise ValueError("the tree must contain every clause")
    return evaluate(root, [])[1][0]


def find_witness(clauses, tree=None):
    """Return a satisfying integer assignment, or None for an unsatisfiable formula."""
    working = [list(clause) for clause in clauses]
    if not solve(working, tree):
        return None
    # Each replacement only shrinks spans. The given tree remains usable.
    for i, clause in enumerate(working):
        for literal in clause:
            working[i] = [literal]
            if solve(working, tree):
                break
        else:
            raise AssertionError("a feasible formula lost every literal option")
    equations = Echelon()
    for [(row, rhs)] in working:
        residual, bit = equations.insert(row, rhs)
        if not residual and bit:
            raise AssertionError("inconsistent witness equations")
    value = 0
    for pivot in sorted(equations.pivots):
        row, rhs = equations.pivots[pivot]
        if ((row & value).bit_count() & 1) != rhs:
            value |= 1 << pivot
    return value


def brute(clauses, dimension):
    return any(all(any(((x & row).bit_count() & 1) == rhs for row, rhs in clause)
                   for clause in clauses) for x in range(1 << dimension))


def check_same_support():
    """Use the same tree and 56 variable triples in a positive and a negative instance."""
    widths = []
    for cover_remaining, expected_count in [(False, 37), (True, 0)]:
        clauses = []
        surviving = list(range(256))
        for triple in combinations(range(8), 3):
            patterns = {
                x: sum(((x >> bit) & 1) << j for j, bit in enumerate(triple))
                for x in surviving
            }
            forbidden = 0
            if cover_remaining:
                counts = [0] * 8
                for pattern in patterns.values():
                    counts[pattern] += 1
                forbidden = max(range(8), key=counts.__getitem__)
            surviving = [x for x, pattern in patterns.items() if pattern != forbidden]
            clauses.append([(1 << bit, 1 ^ ((forbidden >> j) & 1))
                            for j, bit in enumerate(triple)])
        assert len(surviving) == expected_count
        stats = {}
        assert solve(clauses, stats=stats) == bool(surviving)
        witness = find_witness(clauses)
        assert (witness in surviving) if surviving else (witness is None)
        widths.append(stats["max_width"])
    assert widths == [8, 8]
    return widths[0]


def run_checks():
    rng = Random(20261204)
    random_checks = 0
    for dimension in range(0, 8):
        for _ in range(55):
            clauses = [[(rng.randrange(1 << dimension), rng.randrange(2))
                        for _ in range(rng.randrange(4))]
                       for _ in range(rng.randrange(14))]
            order = list(range(len(clauses)))
            rng.shuffle(order)
            tree = balanced(order) if order else None
            assert solve(clauses, tree) == brute(clauses, dimension)
            random_checks += 1
    # An independent local test uses random coordinate changes and arbitrary
    # feasible child tables, without relying on SAT formulas to realize the tables.
    join_checks = 0
    for _ in range(150):
        t, i, j, k, h = (rng.randrange(2) for _ in range(5))
        full_dim = t + i + j + k + 2*h
        rows = [1 << b for b in range(full_dim)]
        if len(rows) > 1:
            for _ in range(4*len(rows)):
                a, b = rng.sample(range(len(rows)), 2)
                rows[a] ^= rows[b]
        iterator = iter(rows)
        group = lambda d: [next(iterator) for _ in range(d)]
        common, ab, ac, bc, da, db = map(group, (t, i, j, k, h, h))
        dc = [a ^ b for a, b in zip(da, db)]
        lhs, rhs, par = common+ab+ac+da, common+ab+bc+db, common+ac+bc+dc
        for basis in (lhs, rhs, par):
            if len(basis) > 1:
                for _ in range(3*len(basis)):
                    a,b=rng.sample(range(len(basis)),2)
                    basis[a] ^= basis[b]
            rng.shuffle(basis)
        f = [rng.randrange(2) for _ in range(1 << len(lhs))]
        g = [rng.randrange(2) for _ in range(1 << len(rhs))]
        actual = join(lhs, rhs, par, f, g, None)
        expected = [False] * (1 << len(par))
        def evaluate(basis, x):
            return sum((((row & x).bit_count() & 1) << idx)
                       for idx, row in enumerate(basis))
        for x in range(1 << full_dim):
            if f[evaluate(lhs, x)] and g[evaluate(rhs, x)]:
                expected[evaluate(par, x)] = True
        assert actual == expected
        join_checks += 1
    dense_checks, satisfiable_dense = 0, 0
    for dimension in range(3, 8):
        for _ in range(50):
            # Every clause uses three distinct, linearly independent nonzero
            # normals. Random sign/density and planted cases exercise both answers.
            clauses = []
            target = rng.randrange(1 << dimension)
            planted = rng.randrange(2)
            for _ in range(rng.randrange(2*dimension, 7*dimension)):
                normals = []
                while len(normals) < 3:
                    candidate = rng.randrange(1, 1 << dimension)
                    if extend(normals, [candidate]):
                        normals.append(candidate)
                rhs = [rng.randrange(2) for _ in normals]
                if planted and all(((target & row).bit_count() & 1) != b
                                   for row, b in zip(normals, rhs)):
                    rhs[rng.randrange(3)] ^= 1
                clauses.append(list(zip(normals, rhs)))
            expected = brute(clauses, dimension)
            assert solve(clauses) == expected
            if dense_checks % 20 == 0:
                value = find_witness(clauses)
                assert (value is not None) == expected
                if value is not None:
                    assert all(any(((value & row).bit_count() & 1) == b
                                   for row, b in clause) for clause in clauses)
            dense_checks += 1
            satisfiable_dense += expected
    # Local blocks have four non-affine allowed triples, none permitting a
    # transition 0 -> 1 of the chain state. The global change of basis hides
    # the state and auxiliary bits in dense parities of the actual inputs.
    chain_checks = 0
    for blocks in (3, 15, 30):
        rows = [1 << i for i in range(2*blocks + 1)]
        for _ in range(8*len(rows)):
            x, y = rng.sample(range(len(rows)), 2)
            rows[x] ^= rows[y]
        for initial in (0, 1):
            clauses = [[(rows[0], initial)]]
            subtrees = [0]
            for j in range(blocks):
                local = [rows[j], rows[j+1], rows[blocks+1+j]]
                start = len(clauses)
                # Bits of p, least significant first, are input, output, auxiliary.
                for p in (2, 5, 6, 7):
                    clauses.append([(row, 1 ^ ((p >> i) & 1))
                                    for i, row in enumerate(local)])
                subtrees.append(balanced(list(range(start, start+4))))
            subtrees.append(len(clauses))
            clauses.append([(rows[blocks], 1)])
            tree = balanced(subtrees)
            stats = {}
            assert solve(clauses, tree, stats=stats) == bool(initial)
            chain_checks += 1
    multiplication_checks = 0
    for a, b, c in ((2, 2, 2), (4, 4, 4), (8, 8, 8), (4, 8, 16),
                    (16, 4, 8), (8, 16, 4), (32, 32, 32)):
        for scale in (1, 10**18):
            left = [[rng.randint(-15, 15)*scale for _ in range(b)] for _ in range(a)]
            right = [[rng.randint(-15, 15)*scale for _ in range(c)] for _ in range(b)]
            expected = naive_multiply(left, right)
            assert multiply(left, right, cutoff=1 if a < 32 else 16) == expected
            multiplication_checks += 1
    print(f"{multiplication_checks} signed Strassen products matched ordinary multiplication.")
    print(f"{random_checks} random formulas and {join_checks} independent joins matched exhaustive search.")
    print(f"{dense_checks} dense width-three formulas matched exhaustive search "
          f"({satisfiable_dense} SAT, {dense_checks-satisfiable_dense} UNSAT).")
    print(f"{chain_checks} dense-coordinate chain tests passed, up to 61 variables.")


if __name__ == "__main__":
    run_checks()
    width = check_same_support()
    print(f"Same 56 triples, same tree of width {width}: 37 solutions and 0 verified.")
