"""Four ways to vary the circuitry that supplies the first data bit."""
from ..core.aig import AIG
from .parity import fold, perm


def machine(pins, side, control):
    """Store a 12-bit word and remember whether all words had even parity."""
    xs = [f"x{i}" for i in range(1, 12)]
    zs = [f"z{i}" for i in range(12)]
    m = AIG([*pins, *xs, "enable"], [("valid", 1), *((z, 0) for z in zs)])
    data = [side(m)] + [m.inputs[x] for x in xs]
    prev = [m.latches[z] for z in zs]
    m.next.update(zip(prev, data))
    valid = m.latches["valid"]
    m.next[valid] = m.and_(valid, fold(m, data) ^ 1)
    parity = fold(m, perm(prev))
    m.bad = m.and_(m.inputs["enable"], m.and_(valid, parity ^ int(control)))
    return m


def sharing(n, shared, control):
    def side(m):
        y = [m.inputs[f"y{i}"] for i in range(n + 1)]
        terms = [m.and_(y[0 if shared else i], y[i+1]) ^ 1 for i in range(n)]
        # Keep this ordering for the matching argument on the reduction tree.
        return m.all(terms[::2] + terms[1::2])

    return machine([f"y{i}" for i in range(n + 1)], side, control)


def signs(n, aligned, control):
    def side(m):
        terms = []
        for i in range(n):
            u, v, c = (m.inputs[f"{label}{i}"] for label in "uvc")
            g = m.and_(u, v)
            # A single sign change preserves all unsigned clause supports.
            h = m.and_(u ^ int(not aligned), v ^ 1)
            p = m.and_(g, c)
            q = m.and_(h, c ^ 1)
            terms.append(m.and_(p ^ 1, q ^ 1))
        return m.all(terms)

    return machine([f"{a}{i}" for i in range(n) for a in "uvc"], side, control)


def blocks(k, modular, control):
    # Eight rows, each with 8 choices of second hub and 2K copies per choice.
    pins = [f"{c}{j}" for c in "uv" for j in range(8)]
    pins.extend(f"w{e}" for e in range(128*k))

    def side(m):
        rows = []
        for i in range(8):
            terms = []
            for j in range(8):
                for a in range(2*k):
                    e = (8*i + j)*2*k + a
                    t = m.and_(m.inputs[f"u{i}"], m.inputs[f"w{e}"])
                    terms.append(m.and_(t, m.inputs[f"v{i if modular else j}"]) ^ 1)
            rows.append(m.all(terms))
        return m.all(rows)

    return machine(pins, side, control)


def frames(k, strip, control):
    rows, cols = (4, k*k) if strip else (2*k, 2*k)

    def side(m):
        def vertex(i, j):
            return m.inputs[f"y{i % rows + rows * (j % cols)}"]

        # Column-major traversal and the linear fold are part of the layout proof.
        t = 1
        for j in range(cols):
            for i in range(rows):
                y = vertex(i, j)
                for z in (vertex(i+1, j), vertex(i, j+1)):
                    t = m.and_(t, m.and_(y, z) ^ 1)
        return t

    return machine([f"y{i}" for i in range(rows * cols)], side, control)
