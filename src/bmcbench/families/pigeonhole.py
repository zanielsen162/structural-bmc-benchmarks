"""Physical occupancy with a depth-dependent upper limit on usable holes."""
from ..core.aig import GrowingAIG


def occupancy_php(capacity, hole_deficit=1):
    """At frame K, check whether K pigeons fit into K - hole_deficit holes."""
    if capacity < 2 or hole_deficit not in (0, 1):
        raise ValueError("Use capacity >= 2 and hole deficit 0 or 1.")

    # initialization
    holes = capacity - hole_deficit
    selectors = [f"x_{h}" for h in range(1, holes + 1)]
    occupied_names = [f"occupied_{h}" for h in range(1, holes + 1)]
    model = GrowingAIG(capacity, selectors, [(name, 0) for name in occupied_names])
    occupied = [model.latches[name] for name in occupied_names]
    active = model.done ^ 1

    # the input bus is reused every frame. A valid choice contains one set bit
    # and selects a hole whose occupied latch is still false.
    seen = 0
    violations = []
    for name, occupied_lit in zip(selectors, occupied, strict=True):
        chosen = model.inputs[name]
        violations.extend((model.and_(chosen, seen), model.and_(chosen, occupied_lit)))
        seen = model.any((seen, chosen))
        model.next[occupied_lit] = model.any((occupied_lit, model.and_(active, chosen)))

    valid_step = model.and_(seen, model.any(violations) ^ 1)
    model.next[model.ok] = model.and_(model.ok, model.any((model.done, valid_step)))

    # defer the hole limit to the queried frame so later queries can allow
    # holes selected by earlier pigeons, share the occupied suffixes.
    suffix = [0] * (holes + 1)
    for i in range(holes - 1, -1, -1):
        suffix[i] = model.any((occupied[i], suffix[i + 1]))
    model.set_query({k: suffix[k - hole_deficit] ^ 1 for k in range(2, capacity + 1)})
    return model


def build(capacity, capped, control, cap):
    # Only the original SAT control adds a physical hole.
    m = occupancy_php(capacity, int(capped or not control))
    if capped:
        # Preserve the full suffix circuit and selector order. Only the
        # selector pins change, including polarity for the control.
        at = {step: k for k, step in enumerate(m.steps) if k >= 2}
        selectors = {at[a]: (gate, b) for gate, (a, b) in m.gates.items() if a in at}
        if len(selectors) != capacity - 2:
            raise ValueError("Unexpected selector pattern")
        for k, (gate, _) in selectors.items():
            test = selectors[min(k, cap + 1)][1]
            m.gates[gate] = (m.steps[k], test ^ int(control))
    return m
