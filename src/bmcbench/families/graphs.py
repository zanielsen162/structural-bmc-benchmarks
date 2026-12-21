"""Row-wise path and grid encodings with three-bit parity labels."""
from ..core.aig import closing_model, close_check


def encoded(b, grid, sat_control=False):
    """Compare three-bit labels by folding the XORs across each edge."""
    p = 3

    names = [[f"x{j}_{a}" for a in range(p)] for j in range(b)]
    first_names = [f"first{a}" for a in range(p)]
    last_names = [[f"z{j}_{a}" for a in range(p)] for j in (range(b) if grid else (b-1,))]
    states = [(name, 0) for name in first_names] + [("valid", 1)]
    states.extend((name, 0) for row in last_names for name in row)
    model = closing_model([name for row in names for name in row], states)
    x = [[model.inputs[v] for v in row] for row in names]
    z = [[model.latches[v] for v in row] for row in last_names]
    first = [model.latches[v] for v in first_names]
    started, valid = model.latches["started"], model.latches["valid"]
    for f, u in zip(first, x[0]):
        model.next[f] = model.any((model.and_(started, f), model.and_(started ^ 1, u)))
    for row, new in zip(z, x if grid else x[-1:]):
        model.next.update(zip(row, new))

    def difference(left, right):
        pieces = [model.xor(a, b) for a, b in zip(left, right)]
        out = pieces[0]
        for piece in pieces[1:]:
            out = model.xor(out, piece)
        return out
    horizontal = 1
    for left, right in zip(x, x[1:]):
        horizontal = model.and_(horizontal, difference(left, right) ^ 1)
        if not grid:
            # A rotation preserves parity. This extra comparison matches the
            # AND budget spent on vertical edges by Grid.
            horizontal = model.and_(horizontal, difference(left, right[1:]+right[:1]) ^ 1)
    pairs = zip(z, x) if grid else [(z[0], x[0])]
    bridge = model.all(difference(a, b) ^ 1 for a,b in pairs)
    passes = model.and_(horizontal, model.any((started ^ 1, bridge)))
    model.next[valid] = model.and_(valid, model.any((model.inputs["close"], passes)))
    closing = difference(first, z[-1]) ^ int(sat_control)
    close_check(model, model.and_(valid, closing))
    return model
