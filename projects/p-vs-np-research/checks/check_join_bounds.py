"""Independent small-case verification of an affine boundary join, over GF(2)."""
from fractions import Fraction
from itertools import product
import random


def basis(vectors):
    pivots = {}
    for v in vectors:
        while v.bit_length() in pivots:
            v ^= pivots[v.bit_length()]
        if v:
            pivots[v.bit_length()] = v
    return tuple(pivots[k] for k in sorted(pivots))


def span(b):
    values = [0]
    for v in b:
        values.extend(x ^ v for x in values[:])
    return values


def space_sum(*spaces):
    return basis(v for space in spaces for v in space)


def meet(*spaces):
    return basis(sorted(set.intersection(*(set(span(space)) for space in spaces))))


def complement(space, fixed):
    current = list(fixed)
    delta = []
    for v in space:
        if len(basis(current + [v])) > len(current):
            current.append(v)
            delta.append(v)
    return tuple(delta)


def coordinates(b):
    return {v: k for k, v in enumerate(span(b))}


def restrictions(b, sub):
    coords = coordinates(b)
    mask = [coords[v] for v in sub]
    return [sum(((sig & v).bit_count() % 2) << k for k, v in enumerate(mask))
            for sig in range(1 << len(b))]


def change_table(table, old, new):
    assert len(old) == len(new)
    return [table[i] for i in restrictions(new, old)]


def direct_join(a, b, c, table_a, table_b):
    e = space_sum(a, b)
    at, bt, ct = [restrictions(e, sub) for sub in (a, b, c)]
    result = [0] * (1 << len(c))
    for ia, ib, ic in zip(at, bt, ct):
        result[ic] += table_a[ia] * table_b[ib]
    return result


def decompose(a, b, c):
    e = space_sum(a, b)
    assert set(span(e)) == set(span(space_sum(a, c))) == set(span(space_sum(b, c)))
    d = meet(a, b, c)
    x, y, z = [complement(meet(*pair), d) for pair in ((a, b), (a, c), (b, c))]
    rc = d + y + z
    hc = complement(c, rc)
    alist, bset = span(a), set(span(b))
    ha = tuple(next(u for u in alist if (u ^ v) in bset) for v in hc)
    hb = tuple(u ^ v for u, v in zip(ha, hc))
    ca, cb, cc = d+x+y+ha, d+x+z+hb, d+y+z+hc
    for normal, original in ((ca, a), (cb, b), (cc, c)):
        assert len(normal) == len(basis(normal)) == len(original)
        assert set(span(normal)) == set(span(original))
    return ca, cb, cc, tuple(map(len, (d, x, y, z, hc)))


def walsh(values):
    result = list(values)
    width = 1
    while width < len(result):
        for lo in range(0, len(result), 2*width):
            for i in range(lo, lo+width):
                left, right = result[i], result[i+width]
                result[i], result[i+width] = left+right, left-right
        width *= 2
    return result


def spectral_join(a, b, c, table_a, table_b):
    ca, cb, cc, dims = decompose(a, b, c)
    na, nb = change_table(table_a, a, ca), change_table(table_b, b, cb)
    nd, nx, ny, nz, nh = [1 << k for k in dims]
    output = [0] * (nd*ny*nz*nh)
    for d in range(nd):
        freq_a = {(x, y): walsh([na[d+nd*(x+nx*(y+ny*h))] for h in range(nh)])
                  for x, y in product(range(nx), range(ny))}
        freq_b = {(x, z): walsh([nb[d+nd*(x+nx*(z+nz*h))] for h in range(nh)])
                  for x, z in product(range(nx), range(nz))}
        for y, z in product(range(ny), range(nz)):
            transformed = [sum(freq_a[x, y][j] * freq_b[x, z][j]
                               for x in range(nx)) for j in range(nh)]
            for h, value in enumerate(walsh(transformed)):
                assert value % nh == 0
                output[d+nd*(y+ny*(z+nz*h))] = value // nh
    return change_table(output, cc, c)


def aggregate(source, boundary, values):
    remap = restrictions(source, boundary)
    table = [0] * (1 << len(boundary))
    for idx, item in zip(remap, values):
        table[idx] += item
    return table


def boundaries(u, v, w):
    return meet(u, space_sum(v, w)), meet(v, space_sum(u, w)), meet(w, space_sum(u, v))


def random_basis(ambient, rng):
    return basis(rng.randrange(1 << ambient) for _ in range(rng.randrange(ambient+2)))


def primal_check(u, v, w, rng):
    a, b, c = boundaries(u, v, w)
    table_u, table_v, table_w = [[rng.randrange(2) for _ in range(1 << len(q))]
                                 for q in (u, v, w)]
    ta, tb, tc = [aggregate(q, r, values) for q, r, values in
                  [(u,a,table_u),(v,b,table_v),(w,c,table_w)]]
    joined = spectral_join(a, b, c, ta, tb)
    assert joined == direct_join(u, v, c, table_u, table_v)
    combined = sum(x*y for x, y in zip(joined, tc))
    whole = space_sum(u, v, w)
    ui, vi, wi = [restrictions(whole, q) for q in (u,v,w)]
    assert combined == sum(table_u[x]*table_v[y]*table_w[z] for x,y,z in zip(ui,vi,wi))


def canonical_case(d, x, y, z, h):
    dims = (d, x, y, z, h, h)
    generators = []
    used = 0
    for size in dims:
        generators.append(tuple(1 << i for i in range(used,used+size)))
        used += size
    D,X,Y,Z,P,Q = generators
    R = tuple(a^b for a,b in zip(P,Q))
    return D+X+Y+P, D+X+Z+Q, D+Y+Z+R


def signed_check(a, b, c, rng):
    ta = [rng.randint(-7, 7) for _ in range(1 << len(a))]
    tb = [rng.randint(-7, 7) for _ in range(1 << len(b))]
    assert spectral_join(a, b, c, ta, tb) == direct_join(a, b, c, ta, tb)


def exhaustive_tensor_check():
    # Every subspace of a three-dimensional space, all valid ordered local
    # triples, and every pair of basis tables. Bilinearity then covers all
    # input tables over the integers on these subspaces, including signed ones.
    spaces = {}
    for mask in range(1 << 7):
        gens = [i+1 for i in range(7) if mask >> i & 1]
        reduced = basis(gens)
        spaces[tuple(sorted(span(reduced)))] = reduced
    assert len(spaces) == 16
    triples = tensors = 0
    for a,b,c in product(spaces.values(), repeat=3):
        trip = (a,b,c)
        pair_sums = {frozenset(span(space_sum(trip[i],trip[(i+1)%3]))) for i in range(3)}
        if len(pair_sums) != 1:
            continue
        triples += 1
        for ia, ib in product(range(1 << len(a)), range(1 << len(b))):
            ta, tb = [0]*(1 << len(a)), [0]*(1 << len(b))
            ta[ia] = tb[ib] = 1
            assert spectral_join(a,b,c,ta,tb) == direct_join(a,b,c,ta,tb)
            tensors += 1
    return triples, tensors


def verify():
    rng = random.Random(712842)
    count = 0
    for ambient in range(9):
        for _ in range(80):
            u, v, w = [random_basis(ambient,rng) for _ in range(3)]
            a, b, c = boundaries(u, v, w)
            signed_check(a,b,c,rng)
            primal_check(u,v,w,rng)
            count += 1
    directed = 0
    for d,x,y,z,h in product(range(3), repeat=5):
        a,b,c = canonical_case(d,x,y,z,h)
        signed_check(a,b,c,rng)
        directed += 1
    for dims in ((0,0,0,0,5), (0,3,3,3,0), (5,0,0,0,0), (1,0,1,0,3)):
        signed_check(*canonical_case(*dims),rng)
        directed += 1
    combos = 0
    for d,x,y,z,h in product(range(7), repeat=5):
        w = d+h+max(x+y,y+z,x+z)
        for omega in (Fraction(2),Fraction(237,100),Fraction(281,100),Fraction(3)):
            exponent = d+h+x+y+z-(3-omega)*min(x,y,z)
            assert exponent <= omega*w/2
            combos += 1
    print(f"{count} random triples (ambient dimensions 0 through 8), each with signed weighted and full primal checks.")
    print(f"{directed} prescribed decompositions, including zero/full common, XOR and dense square cases.")
    print(f"{combos} exact rational exponent inequality checks. No speed benchmark or optimal-tree test.")
    triples, tensors = exhaustive_tensor_check()
    print(f"All {triples} admissible ordered triples of subspaces of GF(2)^3 tested on all {tensors} pairs of basis input tables.")


if __name__ == '__main__':
    verify()
