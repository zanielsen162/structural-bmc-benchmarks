"""Evaluate the stated raw main-case bounds, separately from measured values."""
from fractions import Fraction


def prediction(spec):
    name, k = spec["family"], spec["depth"]
    t = k + 1
    options = spec["options"]
    if options["control"]:
        return None

    def interval(parameter, claim, lo=None, hi=None):
        return dict(parameter=parameter, claim=claim, lower=lo, upper=hi)

    def exact(parameter, claim, value):
        return interval(parameter, claim, value, value)

    if name in ("held", "fresh"):
        return exact("strong_up", "C18", 7 if name == "held" else 7*(k-1))
    if name in ("balanced", "concentrated"):
        return exact("sequential_clauses", "C19",
                     128*k if name == "balanced" else 2**(k+6)+64*(k-1))
    if name in ("path", "parity-path"):
        return interval("primal_tw", "C6" if name == "path" else "C8",
                        hi=7 if name == "path" else 13)
    if name in ("grid", "parity-grid"):
        b = options["width"]
        if name == "grid":
            return interval("primal_tw", "C7", lo=min(k+1, b))
        return interval("primal_tw", "C24", lo=3*min(k,b)-1)
    if name == "rings":
        return interval("resolution_width", "C20", hi=5)
    if name == "cylinder":
        return interval("resolution_width", "C20", (k+1)//2, 9*max(2,(k+1)//2))
    if name in ("original", "capped"):
        if options["capacity"] != t or options.get("cap", 5) != 5:
            return None
        return dict(parameter="resolution_length", claim="C23",
                    growth="linear" if name == "capped" else "exponential")
    if name == "shared":
        return interval("strong_2cnf", "C31", hi=(22*k+23)*t+1)
    if name == "distributed":
        return exact("strong_2cnf", "C31", (32*k+23)*t+1)
    if name in ("aligned", "opposed"):
        return exact("strong_horn", "C32", ((96 if name=="aligned" else 128)*k+45)*t+1)
    if name in ("modular", "expanding"):
        # Use rational strings to preserve the strict inequality at any depth.
        if name == "modular":
            return dict(parameter="max_Q", claim="C35", strict_lower=str(1-Fraction(11,64*t)))
        return interval("max_Q", "C35", hi=str(1-Fraction(4,15*t)))
    if name == "frame-strip":
        return interval("max_frame_incidence_pw", "C36", 6, 12)
    if name == "frame-grid":
        return interval("max_frame_incidence_pw", "C37", 4*k-2, 4*k+4)
    raise ValueError(name)
