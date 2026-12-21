"""AIGER primitives adapted from the CSE 216 planted-instance generator."""
class AIG:
    """Binary AND gates with AIGER literals. Constants are 0 and 1."""

    # basic initialization details
    def __init__(self, inputs=(), latches=()):
        self.maximum = 0
        self.inputs = {name: self.new_lit() for name in inputs}
        self.latches = {name: self.new_lit() for name, _ in latches}
        self.initial = {self.latches[name]: reset for name, reset in latches}
        self.next = {}
        self.gates = {}
        self.bad = 0
        self.details = {}

    # adding new literal requires some updates
    def new_lit(self):
        self.maximum += 1
        return 2 * self.maximum

    # reusable and gate implementation
    def and_(self, left, right):
        if left == 0 or right == 0 or left == (right ^ 1):
            return 0
        if left == 1 or left == right:
            return right
        if right == 1:
            return left
        result = self.new_lit()
        self.gates[result] = (left, right)
        return result

    # quantifier
    def all(self, literals):
        layer = list(literals)
        if not layer:
            return 1
        while len(layer) > 1:
            paired = [
                self.and_(layer[i], layer[i + 1])
                for i in range(0, len(layer) - 1, 2)
            ]
            layer = paired + layer[len(layer) - len(layer) % 2 :]
        return layer[0]

    # quantifier
    def any(self, literals):
        return self.all(lit ^ 1 for lit in literals) ^ 1

    # quantifier
    def xor(self, left, right):
        return self.any((self.and_(left, right ^ 1), self.and_(left ^ 1, right)))

    # Gates are stored as differences between monotonically allocated literals.
    def write_binary(self, path):
        """Serialize one output with explicit latch resets."""
        def delta(value):
            while value >= 128:
                out.write(bytes(((value & 127) | 128,)))
                value >>= 7
            out.write(bytes((value,)))

        with path.open("wb") as out:
            out.write(
                f"aig {self.maximum} {len(self.inputs)} {len(self.latches)} 1 {len(self.gates)}\n"
                .encode("ascii")
            )
            for lit in self.latches.values():
                out.write(f"{self.next[lit]} {self.initial[lit]}\n".encode("ascii"))
            out.write(f"{self.bad}\n".encode("ascii"))
            for result, pins in self.gates.items():
                high, low = sorted(pins, reverse=True)
                delta(result - high)
                delta(high - low)
            for i, label in enumerate(self.inputs):
                out.write(f"i{i} {label}\n".encode("ascii"))
            for i, label in enumerate(self.latches):
                out.write(f"l{i} {label}\n".encode("ascii"))
            out.write(b"o0 bad\nc\nGrowing sequential BMC model\n")

# A one-hot clock selects the depth-specific condition in occupancy PHP.
class GrowingAIG(AIG):
    def __init__(self, limit, inputs, latches):
        self.limit = limit
        steps = [f"step_{j}" for j in range(1, limit + 1)]
        # add step latches to be built in
        super().__init__(
            inputs=[*inputs, "check_enable"],
            latches=[*((name, int(i == 0)) for i, name in enumerate(steps)),
                     ("done", 0), ("ok", 1), *latches],
        )
        self.steps = [self.latches[name] for name in steps]
        self.done = self.latches["done"]
        self.ok = self.latches["ok"]
        for step, previous in zip(self.steps, [0, *self.steps[:-1]]):
            self.next[step] = previous
        self.next[self.done] = self.any((self.done, self.steps[-1]))

    # build output requiring inputs and depth-specific condition
    def set_query(self, conditions):
        selectors = (
            self.and_(self.done if k == self.limit else self.steps[k], condition)
            for k, condition in sorted(conditions.items())
        )
        self.bad = self.all((self.inputs["check_enable"], self.ok, self.any(selectors)))


# A close signal freezes the first test. An independent enable masks earlier hits.
def closing_model(inputs, state):
    model = AIG(
        [*inputs, "close", "check_enable"],
        [("started", 0), ("closed", 0), ("hit", 0), *state],
    )
    started, closed = (model.latches[name] for name in ("started", "closed"))
    close = model.inputs["close"]
    model.next[started] = 1
    model.next[closed] = model.any((closed, close))
    model.bad = model.and_(model.inputs["check_enable"], model.latches["hit"])
    return model

# complete wrapper from above by checking close on the first closing transition, basically bad property at end
def close_check(model, condition):
    closed = model.latches["closed"]
    model.next[model.latches["hit"]] = model.all((
        model.inputs["close"], closed ^ 1, model.latches["started"], condition,
    ))

# general function for the grid and path construction
# both have the same number of vertices for specified unrolling depth
def dimacs(literal):
    return (-1 if literal & 1 else 1) * (literal // 2)
