"""Profiles computed from clauses, with occurrences kept distinct throughout."""
from collections import Counter, defaultdict
from itertools import combinations
from statistics import pstdev


def packing(edges):
    """Disjoint-edge packing lower bound; its union hits every remaining edge."""
    covered = set()
    size = 0
    for edge in edges:
        if covered.isdisjoint(edge):
            covered.update(edge)
            size += 1
    return [size, len(covered)]


def profile(clauses):
    """No truth-preserving simplification is silently performed here."""
    degrees = Counter()
    signed = Counter()
    occurs = defaultdict(list)
    sets = []
    merges = resolvable = merging_pairs = 0
    horn, binary = [], []
    short = True
    arity = Counter()
    for idx,c in enumerate(clauses):
        vs = set(map(abs,c))
        degrees.update(vs)
        count = len(c)
        arity[count] += 1
        if count != len(vs) or count > 12:
            short = False
        if short:
            horn.extend(combinations(sorted(v for v in c if v>0),2))
            binary.extend(combinations(sorted(vs),3))
        # One earlier occurrence can be encountered on more than one pivot.
        partners = set()
        for lit in c:
            partners.update(occurs[-lit])
        row = set(c)
        signed.update(row)
        resolvable += len(partners)
        for j in partners:
            shared = len(sets[j] & row)
            merges += shared
            merging_pairs += int(shared > 0)
        for lit in row:
            occurs[lit].append(idx)
        sets.append(row)
    n, m = len(degrees), len(clauses)
    mean = sum(degrees.values()) / n if n else None
    return dict(n=n,m=m,literals=sum(map(len,clauses)),max_arity=max(arity,default=0),
                lengths=dict(arity),density=m/n if n else None,
                max_degree=max(degrees.values(), default=None),
                max_over_mean=max(degrees.values())/mean if n else None,
                degree_cv=pstdev(degrees.values())/mean if n else None,
                degree_histogram=dict(Counter(degrees.values())),
                polarity_counts=[sum(v for l,v in signed.items() if l>0),
                                 sum(v for l,v in signed.items() if l<0)],
                M=merges,R=resolvable,merging_pairs=merging_pairs,
                mergeability=merges/m**2 if m else None,
                resolvability=resolvable/m**2 if m else None,
                horn_bounds=packing(horn) if short else None,
                binary_bounds=packing(binary) if short else None,
                bounds_missing=None if short else "non-simple clause or arity > 12")
