"""Public family names and the parameter schedules used in the experiments."""
from .families import graphs, parity, pigeonhole, wiring

PAIRS = {
    "scalar": ("path", "grid"),
    "structure": ("parity-path", "parity-grid"),
    "backdoor": ("held", "fresh"),
    "summary": ("balanced", "concentrated"),
    "width": ("rings", "cylinder"),
    "pigeonhole": ("capped", "original"),
    "sharing": ("shared", "distributed"),
    "sign": ("aligned", "opposed"),
    "community": ("modular", "expanding"),
    "chunk": ("frame-strip", "frame-grid"),
}
PAIR_OF = {name: pair for pair, names in PAIRS.items() for name in names}


def build(name, depth, *, control=False, capacity=None, cap=None, width=None):
    """Return a circuit. Depth controls the schedule and the separate unrolling."""
    if type(depth) is not int or depth < 2:
        raise ValueError("Depth must be an integer >= 2")
    if name not in PAIR_OF or type(control) is not bool:
        raise ValueError("Unknown family or invalid polarity")
    pair = PAIR_OF[name]
    left = PAIRS[pair][0] == name
    if width is not None and pair not in ("scalar", "structure"):
        raise ValueError("Width applies only to scalar and parity graphs")
    if pair != "pigeonhole" and (capacity is not None or cap is not None):
        raise ValueError("Capacity and cap apply only to pigeonhole")
    if pair in ("scalar", "structure"):
        b = max(3, depth - 1) if width is None else width
        if type(b) is not int or b < 3:
            raise ValueError("Width must be an integer >= 3")
        fn = graphs.growing_graph if pair == "scalar" else graphs.encoded
        model = fn(b, grid=not left, sat_control=control)
        model.details.update(width=b)
        return model
    if pair == "pigeonhole":
        c = depth + 1 if capacity is None else capacity
        limit = 5 if cap is None else cap
        if type(c) is not int or c < depth or (left and c == depth):
            raise ValueError("Require K <= C for original and K < C for capped")
        if type(limit) is not int or limit < 1:
            raise ValueError("Cap must be a positive integer")
        model = pigeonhole.build(c, left, control, limit)
        model.details.update(capacity=c)
        if left:
            model.details.update(cap=limit)
        return model
    if pair == "backdoor":
        return parity.words(7, not left, control)
    if pair == "summary":
        sizes = [8]*depth if left else [depth+7] + [7]*(depth-1)
        return parity.groups(sizes, control)
    if pair == "width":
        b = 3 * max(2, (depth+1)//2)
        return parity.cylinder(b, 3 if left else b, control)
    if pair == "sharing":
        return wiring.sharing(32*depth, left, control)
    if pair == "sign":
        return wiring.signs(32*depth, left, control)
    if pair == "community":
        return wiring.blocks(depth, left, control)
    return wiring.frames(depth, left, control)
