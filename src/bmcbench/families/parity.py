"""Word reuse, parity group sizes and cycle connectivity."""
from ..core.aig import AIG


def fold(m, data):
    acc = data[0]
    for x in data[1:]:
        acc = m.xor(acc, x)
    return acc


def perm(data):
    """Zero-based even indices, followed by odd indices."""
    return data[::2] + data[1::2]


def words(d, refresh, control=False):
    """Only the polarity of the select signal changes between the two machines."""
    xs = [f"x{i}" for i in range(d)]
    zs = [f"z{i}" for i in range(d)]
    m = AIG(xs + ["enable"], [("started", 0), ("alarm", 0)] + [(z, 0) for z in zs])
    s, alarm = m.latches["started"], m.latches["alarm"]
    m.next[s] = 1
    pick = s ^ int(not refresh)
    u = []
    for x, z in zip(xs, zs):
        r = m.latches[z]
        m.next[r] = m.any((m.and_(pick, m.inputs[x]), m.and_(pick ^ 1, r)))
        u.append(m.next[r])
    diff = m.xor(fold(m, u), fold(m, perm(u)))
    m.next[alarm] = m.any((alarm, diff ^ int(control)))
    m.bad = m.and_(alarm, m.inputs["enable"])
    return m


def groups(sizes, control=False):
    """Constrain the new word and recheck the previous word in a different order."""
    d = sum(sizes)
    xs = [f"x{i}" for i in range(d)]
    zs = [f"z{i}" for i in range(d)]
    m = AIG(xs + ["enable"], [("valid", 1)] + [(z, 0) for z in zs])
    v = m.latches["valid"]
    data = [m.inputs[x] for x in xs]
    prev = [m.latches[z] for z in zs]
    m.next.update(zip(prev, data))
    a, b = [], []
    j = 0
    for size in sizes:
        a.append(fold(m, data[j:j+size]) ^ 1)
        b.append(fold(m, perm(prev[j:j+size])) ^ 1)
        j += size
    m.next[v] = m.and_(v, m.all(a))
    m.bad = m.and_(m.inputs["enable"], m.and_(v, m.all(b) ^ int(not control)))
    return m


def cylinder(b, span, control=False):
    """span columns per horizontal cycle. Edge order is left, up, right, down."""
    if span < 3 or b % span:
        raise ValueError("cycles of length >=3 must tile each row")
    xs = [f"x{i}" for i in range(b)]
    ys = [f"y{i}" for i in range(b)]
    zs = [f"z{i}" for i in range(b)]
    m = AIG(xs + ys + ["enable"], [("valid", 1)] + [(z, 0) for z in zs])
    v = m.latches["valid"]
    x = [m.inputs[s] for s in xs]
    y = [m.inputs[s] for s in ys]
    z = [m.latches[s] for s in zs]
    m.next.update(zip(z, y))
    even = []
    for i in range(b):
        prev = i-1 if i % span else i+span-1
        even.append(fold(m, [x[prev], z[i], x[i], y[i]]) ^ 1)
    m.next[v] = m.and_(v, m.all(even))
    endpoint = m.all([z[0] ^ int(control), *[j ^ 1 for j in z[1:]]])
    m.bad = m.and_(m.inputs["enable"], m.and_(v, endpoint))
    return m
