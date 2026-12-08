"""Enclose the zeta and fixed G1 multiplier factors at the reflected zero."""

from hashlib import sha256
import json
from pathlib import Path

from flint import __version__, acb, arb, ctx

from s_local_projection_energy import HARDY_BRACKET, zero_enclosure


def transition_point(x):
    if x <= 0:
        return arb(0)
    if x >= 1:
        return arb(1)
    return 1 / (1 + (1 / x - 1 / (1 - x)).exp())


def main():
    ctx.prec = 160
    panels = 4096
    gamma, _, _, _ = zero_enclosure()
    s = acb(arb(3) / 4, -gamma)
    zeta = s.zeta()
    if not abs(zeta) > arb("0.179"):
        raise ArithmeticError("Reflected zeta value does not meet the certified bound")

    # Translate the test support by -log(2). Enclose the integrand on
    # each whole real panel, using monotonicity at the transition endpoints.
    z = s - arb(1) / 2
    centered = acb(0)
    for i in range(panels):
        t = (arb(i) / (2 * panels) - arb(1) / 4).union(
            arb(i + 1) / (2 * panels) - arb(1) / 4
        )
        arg = 2 - 32 * t**2
        transition = transition_point(arg.lower()).union(transition_point(arg.upper()))
        centered += transition * (z * t).exp() / (2 * panels)
    multiplier = s * (s - 1) * (z * arb(2).log()).exp() * centered
    multiplier_abs = abs(s * (s - 1)) * (z.real * arb(2).log()).exp() * abs(centered)
    if not multiplier_abs > arb("3.25"):
        raise ArithmeticError("Fixed Mellin multiplier does not meet the certified bound")

    source = Path(__file__)
    print(json.dumps({
        "source_sha256": sha256(source.read_bytes()).hexdigest(),
        "zero_reproducer_sha256": sha256(
            source.with_name("s_local_projection_energy.py").read_bytes()
        ).hexdigest(),
        "python_flint_version": __version__,
        "precision_bits": ctx.prec,
        "panels": panels,
        "hardy_bracket": list(HARDY_BRACKET),
        "reflected_zeta": str(zeta),
        "reflected_zeta_abs_lower": str(abs(zeta).lower()),
        "mellin_multiplier": str(multiplier),
        "mellin_multiplier_abs_lower": str(multiplier_abs.lower()),
    }, indent=2))


if __name__ == "__main__":
    main()
