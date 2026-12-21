"""Row-wise path and grid encodings with scalar or three-bit labels."""
from ..core.aig import closing_model, close_check


def growing_graph(width, *, grid, sat_control):
    # A path carries only the last vertex across a row boundary.
    names = [f"x_{j}" for j in range(width)]
    previous_names = [f"previous_{j}" for j in (range(width) if grid else [width - 1])]
    model = closing_model(names, [("first", 0), ("valid", 1),
                                  *((name, 0) for name in previous_names)])
    choices = [model.inputs[name] for name in names]
    previous = [model.latches[name] for name in previous_names]
    started, first, valid = (model.latches[name] for name in ("started", "first", "valid"))
    model.next[first] = model.any((model.and_(started, first), model.and_(started ^ 1, choices[0])))
    for latch, value in zip(previous, choices if grid else choices[-1:], strict=True):
        model.next[latch] = value

    # prefix conjunctions give a fixed-width decomposition for a path frame
    horizontal = 1
    for left, right in zip(choices[:-1], choices[1:], strict=True):
        horizontal = model.and_(horizontal, model.xor(left, right) ^ 1)
    pairs = zip(previous, choices, strict=True) if grid else [(previous[0], choices[0])]
    bridge = model.all(model.xor(old, new) ^ 1 for old, new in pairs)
    passes = model.and_(horizontal, model.any((started ^ 1, bridge)))
    model.next[valid] = model.and_(valid, model.any((model.inputs["close"], passes)))
    closing = model.xor(first, previous[-1]) ^ int(sat_control)
    close_check(model, model.and_(valid, closing))
    return model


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
