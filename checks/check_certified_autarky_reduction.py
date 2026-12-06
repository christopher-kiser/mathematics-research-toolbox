"""Independent finite controls for the certified-autarky toolbox method.

Source: christopher-kiser/P_VS_-NP_Research, commit 64a50fea513fd5bcd244a93a4551775640eaea93
This script deliberately does NOT import the source repository. Its residual
SAT oracle is exhaustive; the original 1,675-row raw encoder and projection
lifting are NOT reproduced by this script. No claim of a general SAT solver.

Run: python3 checks/check_certified_autarky_reduction.py
"""
from collections import Counter, defaultdict
from itertools import product
from random import Random


def satisfies(rows, true_vars):
    return true_vars is not None and all(
        any((abs(lit) in true_vars) == (lit > 0) for lit in row) for row in rows
    )


def exhaustive_model(rows):
    variables = sorted({abs(lit) for row in rows for lit in row})
    for mask in range(1 << len(variables)):
        truth = {v for j, v in enumerate(variables) if (mask >> j) & 1}
        if satisfies(rows, truth):
            return truth
    return None


def prism(length, signed=False):
    vertices = [[] for _ in range(2 * length)]
    edges = [(base+i, base+(i+1) % length)
             for base in (0, length) for i in range(length)]
    edges.extend((i, i+length) for i in range(length))
    for v, (u, w) in enumerate(edges, 1):
        vertices[u].append(v)
        vertices[w].append(v)
    rows = []
    for i, triple in enumerate(vertices):
        if signed:
            triple = [-x if j == i % 3 else x for j, x in enumerate(triple)]
        rows += [tuple(triple), tuple(-x for x in triple)]
    return rows


def paired_source(sat):
    """The exact 15-variable / 20-clause controls from the cited commit."""
    enforcer = [(-1,-4,-8), (-2,-6,-8), (-1,-6,8), (-4,-7,8), (-3,-5,7),
                (-2,5,6), (-3,4,-7), (3,-5,6), (2,5,7), (2,3,4)]
    opposite = [tuple(-x if abs(x) == 1 else x + (7 if x > 0 else -7) for x in row)
                for row in enforcer]
    rows = enforcer + opposite
    if sat:
        for i in (0, 10):
            rows[i] = tuple(-x if abs(x) == 1 else x for x in rows[i])
    return rows


def euler_nae_color(triples):
    """Build a signed read-twice NAE witness via dummy edges and an Euler tour.

    Each triple has three distinct variables; each variable appears in at most
    two triples. Return true variables; all mentioned variables are assigned.
    """
    triples = list(dict.fromkeys(tuple(t) for t in triples))
    degree = Counter(abs(lit) for t in triples for lit in t)
    assert all(len(t) == 3 and len({abs(x) for x in t}) == 3 for t in triples)
    assert max(degree.values(), default=0) <= 2
    hub = len(triples)
    adj = [[] for _ in range(hub + 1)]
    ends = defaultdict(list)
    for i, triple in enumerate(triples):
        for lit in triple:
            ends[abs(lit)].append(i)
    for v, endpoints in ends.items():
        a = endpoints[0]
        b = endpoints[-1] if len(endpoints) == 2 else hub
        adj[a].append((v,b)); adj[b].append((v,a))
    for i in range(hub):
        e = -(i+1)
        adj[i].append((e,hub)); adj[hub].append((e,i))
    used = set()
    stack = [(hub,0)]
    closed = []
    while stack:
        u = stack[-1][0]
        if not adj[u]:
            closed.append(stack.pop())
        else:
            edge, to = adj[u].pop()
            if edge not in used:
                used.add(edge)
                stack.append((to,edge))
    route = list(reversed(closed))
    assert len(used) == len(ends)+hub and route[0][0] == route[-1][0] == hub
    truths = set()
    for j in range(1, len(route)-1):
        at, inbound = route[j]
        outbound = route[j+1][1]
        if at != hub and inbound > 0 and outbound > 0:
            a, b = (inbound in truths), None
            triple = triples[at]
            # The two incident signed literal values must differ.
            literal_a = a ^ (-inbound in triple)
            literal_b = not literal_a
            b = literal_b ^ (-outbound in triple)
            if b:
                truths.add(outbound)
    assert all(len({((abs(lit) in truths) == (lit > 0)) for lit in t}) == 2
               for t in triples)
    return truths


def certified_reduction(rows, budget):
    """Independent recreation of the projected certificate criterion.

    A return of None can mean UNSAT or decline (budget exceeded).
    For acceptance, check touched == recipients and the final input directly.
    """
    rows = tuple(dict.fromkeys(frozenset(row) for row in rows
                               if not any(-x in row for x in row)))
    uses = defaultdict(set)
    for i, row in enumerate(rows):
        for lit in row:
            uses[lit].add(i)
    recipients = defaultdict(set)
    for i, row in enumerate(rows):
        for j in range(i):
            opposed = tuple(sorted((x for x in row if -x in rows[j]), key=abs))
            if len(opposed) == 3:
                t = opposed if opposed[0] > 0 else tuple(-x for x in opposed)
                recipients[t].update((i,j))
    incidence = defaultdict(set)
    for t in recipients:
        for lit in t:
            incidence[abs(lit)].add(t)
    visited = set()
    truths = set()
    fixed = set()
    removed = set()
    accepted = rejected = 0
    for start in incidence:
        if start in visited:
            continue
        visited.add(start)
        stack = [start]
        component = set()
        while stack:
            v = stack.pop()
            for t in incidence[v]:
                if t not in component:
                    component.add(t)
                    for lit in t:
                        w = abs(lit)
                        if w not in visited:
                            visited.add(w); stack.append(w)
        U = {abs(lit) for t in component for lit in t}
        touched = {i for v in U for lit in (v,-v) for i in uses[lit]}
        certified = {i for t in component for i in recipients[t]}
        if touched != certified or any(sum(abs(lit) == v for t in component for lit in t)>2
                                        for v in U):
            rejected += 1
            continue
        assignment = euler_nae_color(sorted(component))
        # Exact independently checked autarky certificate.
        assert all(any(abs(lit) in U and ((abs(lit) in assignment) == (lit > 0))
                       for lit in rows[i]) for i in touched)
        assert U.isdisjoint(fixed)
        fixed.update(U); truths.update(assignment); removed.update(touched)
        accepted += 1
    rest = [row for i,row in enumerate(rows) if i not in removed]
    assert all(not {abs(lit) for lit in r} & fixed for r in rest)
    if len({abs(x) for r in rest for x in r}) > budget:
        return None, accepted, rejected, 'budget decline'
    solution = exhaustive_model(rest)
    if solution is None:
        return None, accepted, rejected, 'UNSAT residual'
    truths.update(solution)
    assert satisfies(rows, truths)
    return truths, accepted, rejected, 'model'


def scramble(rows, rng):
    variables = sorted({abs(x) for row in rows for x in row})
    names = [2*v+11 for v in variables]
    rng.shuffle(names)
    rename = {v: rng.choice((-1,1))*name for v,name in zip(variables,names)}
    changed = [rng.sample([rename[abs(x)] if x > 0 else -rename[-x] for x in row],
                          len(row)) for row in rows]
    rng.shuffle(changed)
    return changed


def check_beyond_sat():
    # A non-Boolean CSP of forbidden tuples over domain {0,1,2}.
    # (x!=0 or y!=1) and (x!=0 or z!=2) and (w!=1).
    D = range(3)
    assert all((2 != 0 or y != 1) and (2 != 0 or z != 2)
               for y,z in product(D, repeat=2))
    assert all((2 != 0 or y != 1) and (2 != 0 or z != 2) and (0 != 1)
               for y,z in product(D,repeat=2))
    # x=0 is not a certificate for the first forbidden tuple.
    assert not all(0 != 0 or y != 1 for y in D)
    # Bounded binary-integer FEASIBILITY, not optimization.
    assert all(1+y>=1 and 1+z>=1 for y,z in product((0,1),repeat=2))
    assert any(u+v>=1 for u,v in product((0,1),repeat=2))
    assert not all(1+y<=1 for y in (0,1))
    # Weighted objective NOT preserved by the feasibility autarky x=1.
    opts=[(10*x+y+z,x,y,z) for x,y,z in product((0,1),repeat=3)
          if x+y>=1 and x+z>=1]
    assert min(row[0] for row in opts)==2
    assert min(row[0] for row in opts if row[1]==1)==10


def run():
    # Source's two exceptional 15-variable controls: independent exhaustive SAT.
    outcomes = []
    for expected in (False, True):
        rows = paired_source(expected)
        counts = Counter(lit for row in rows for lit in row)
        assert len(rows) == 20 and len({abs(lit) for r in rows for lit in r}) == 15
        assert all(counts[v] == counts[-v] == 2 for v in range(1,16))
        truth = exhaustive_model(rows)
        assert (truth is not None) == expected
        outcomes.append((expected, None if truth is None else sorted(truth)))
    # Positive graph, signed read twice, and disconnected source components.
    src = prism(7, signed=True)
    second = [tuple(x+100 if x>0 else x-100 for x in row) for row in prism(5)]
    allrows = src + second
    model, accepted, rejected, result = certified_reduction(allrows, 0)
    assert model is not None and satisfies(allrows, model) and accepted == 2
    # Exact guarded and contradictory controls from the commit.
    guarded = [row + ((300,) if j%4<2 else ()) + ((-301,) if j%5==0 else ())
               for j,row in enumerate(allrows)]
    guarded += [(-300,), (301,), (302,-303), (-302,303)]
    for _ in range(6):
        g = scramble(guarded, Random(138+_))
        truth, a, _, result = certified_reduction(g, 4)
        assert satisfies(g,truth), result
    impossible = guarded + [(303,), (-302,)]
    truth, a, _, why = certified_reduction(impossible, 4)
    assert truth is None and why == 'UNSAT residual'
    # Spurious triple: three opposed private guards cannot all be NAE.
    guards = (400,401,402)
    deceptive = [allrows[0]+guards, *allrows[1:], tuple(-x for x in guards),
                 *((-x,) for x in guards)]
    truth, a, r, why = certified_reduction(deceptive, 3)
    assert satisfies(deceptive,truth), why
    assert all(v not in truth for v in guards)
    assert r >= 1, 'Spurious triple must fail touched/recipient closure'
    # Minimal negative demonstrating why touch closure is mandatory.
    unsat = [(1,2),(-1,),(-2,)]
    assert exhaustive_model(unsat) is None
    # False deletion of the second clause by x1=true would leave SAT residue.
    assert exhaustive_model([(-2,)]) is not None
    # All 512 CNFs on two variables, from exactly the source's clause universe.
    choices = [tuple(s*v for v,s in enumerate(signs,1) if s)
               for signs in product((-1,0,1),repeat=2)]
    for mask in range(1<<len(choices)):
        rows=[row for i,row in enumerate(choices) if (mask>>i)&1]
        expected=exhaustive_model(rows)
        result,*_ = certified_reduction(rows,2)
        assert (result is not None) == (expected is not None)
        if result is not None:
            assert satisfies(rows,result)
    # Same large source as the 1,675-row encoded control; only NAE witness and
    # encoded row count are checked here. No raw encoding/projection run.
    large = prism(160,signed=True)
    triples = large[::2]
    large_truth = euler_nae_color(triples)
    assert satisfies(large,large_truth)
    n, m = len({abs(x) for r in large for x in r}),len(large)
    assert (n,m,m+2*n+75)==(480,640,1675)
    assert 20+2*15+75==125
    check_beyond_sat()
    print('PASS: exact 15-variable source controls: UNSAT / SAT; witness for SAT:',outcomes[1][1])
    print('PASS: source has 20 clauses, 2 positive + 2 negative uses per variable')
    print('PASS: signed, disconnected, six scrambled guarded positives; inconsistent negative')
    print('PASS: false three-guard pair rejected; verified model and negative touch counterexample')
    print('PASS: all 512 two-variable CNFs match exhaustive truth tables')
    print('PASS: finite-domain CSP and 0-1 feasibility examples; optimization counterexample')
    print('PASS: signed 480-edge source witnesses; 1675 and 125 encoding ROW COUNTS only')
    print('NOT RUN: original raw 1675-clause encoder, its 12+80 projections/lifts, 125-clause raw solver')


if __name__=='__main__':
    run()
