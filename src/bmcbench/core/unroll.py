"""Reproduce simpleCAR be608d0 clause order for the supported machine schemas."""


def unroll(model, depth):
    """Construct the clause sequence entirely from the AIG, before reading CNF."""
    if type(depth) is not int or depth < 0:
        raise ValueError("depth must be a nonnegative integer")
    true, false = model.maximum + 1, model.maximum + 2

    def local(wire):
        if wire < 2:
            return true if wire else false
        return -(wire // 2) if wire & 1 else wire // 2

    # AigerModel.cpp:73–105. Prime values can be signed gates or constants.
    updates = {local(v): local(model.next[v]) for v in model.latches.values()}
    resets = [(local(v) if model.initial[v] else -local(v),)
              for v in model.latches.values()]
    output = local(model.bad)

    # AigerModel.cpp:106–238. Output first, then next functions in latch order.
    # AIGER stores the larger *unsigned AIG literal* first. Preorder DFS emits
    # each visited gate once, even for shared cones and inverted edges.
    stack = [model.bad, *(model.next[v] for v in model.latches.values())][::-1]
    order, pins, template = [], {}, []
    while stack:
        wire = stack.pop() & ~1
        g = local(wire)
        if wire not in model.gates or g in pins:
            continue
        low, high = sorted(model.gates[wire])
        stack.extend((low, high))
        x, y = local(high), local(low)
        pins[g] = [x, y]
        order.append(g)
        template.extend(((g, -x, -y), (-g, x), (-g, y)))
    # PHP has unused suffix gates. simpleCAR reserves their local numbers
    # in frame zero and allocates only reachable gates in all later frames.
    unused = sorted({local(w) for w in model.gates} - set(order))
    template.extend(((true,), (-false,)))

    # AigerModel.cpp:311–327. GetPrimeK does not allocate fresh later latch
    # IDs. Every other ID is allocated on first use in the traversal above.
    def signed(mapping, lit):
        return mapping[lit] if lit > 0 else -mapping[-lit]

    frames, maps, ranges = [], [], []
    allocated = false
    offset = 0
    for t in range(depth + 1):
        if t:
            variables = {v: signed(maps[-1], nxt) for v, nxt in updates.items()}
        else:
            variables = {i: i for i in range(1, false + 1)}

        def at(lit):
            nonlocal allocated
            if abs(lit) not in variables:
                allocated += 1
                variables[abs(lit)] = allocated
            return signed(variables, lit)

        # BMC.cpp:58–137. Include terminal transition logic, then just the
        # signed property unit. There is no state or reset block for K+1.
        frame = [] if t else list(resets)
        first_gate = offset + len(frame) + 1
        frame.extend(tuple(at(lit) for lit in clause) for clause in template)
        frame.append((at(output) * (1 if t == depth else -1),))
        if len(variables) != false - (len(unused) if t else 0):
            raise ValueError(f"Unexpected unused input in frame {t}")
        end = offset + len(frame)
        ranges.append({"t": t, "first": offset + 1, "first_and": first_gate,
                       "true": end - 2, "false": end - 1, "query": end})
        maps.append(variables)
        frames.append(frame)
        offset = end

    table = {
        "K": depth, "unused": unused,
        "variables": "At t, maps[t][positive local ID] is a signed native literal.",
        "inputs": {name: local(v) for name, v in model.inputs.items()},
        "latches": {name: local(v) for name, v in model.latches.items()},
        "reset_units": [r[0] for r in resets],
        "next": updates, "bad": output, "true": true, "false": false,
        "pins": pins, "gate_order": order,
        "clauses": ("1-based global clause numbers excluding comments and header. "
                    "Resets precede first_and only at t=0. For gate_order[j]=g "
                    "with pins[g]=[x,y], first_and+3*j starts (g,-x,-y), "
                    "(-g,x), (-g,y). Apply maps[t] with signs. Then true, "
                    "-false and the last unit (-bad before K, bad at K)."),
        "ranges": ranges, "maps": maps,
    }
    return frames, maps, table, allocated


def dimacs(frames, variables):
    """Keep native frame comments and their trailing spaces for hash comparison."""
    yield f"p cnf {variables} {sum(map(len, frames))}\n"
    for t, frame in enumerate(frames):
        for clause in frame:
            yield " ".join(map(str, clause)) + " 0\n"
        if t + 1 < len(frames):
            yield f"c iter {t} \n"
