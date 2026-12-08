"""Certify a second reflected branch in the same fixed global PW model."""

from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path

from flint import __version__, acb, acb_series, arb, ctx

from s_local_projection_energy import (
    MOLLIFIER_RADIUS,
    WIDTH,
    TentProfile,
    ball,
    power_log_tail,
    upper_core_norm,
)


HARDY_BRACKET = ("21.02203963877155499262847959389",
                 "21.02203963877155499262847959390")

# The approximation used a weighted least-squares fit with a unit Mellin
# moment. The rows below are fixed exact tent coefficients.
PROBE = (
    (651, 1952), (-1253, 3302), (-100, -1993), (-752, -631), (858, -1417), (675, -128),
    (-1219, -3666), (-1260, 2407), (1623, -1358), (408, -2436), (-1291, -1792), (517, -245),
    (-1879, -491), (-1948, -814), (355, -538), (1716, -735), (2005, -1082), (879, -3027),
    (-2613, -4329), (-3282, 2093), (-1850, -488), (-167, -2105), (1382, -687), (-949, 2725),
    (-1413, 1053), (-296, -1936), (3314, -4398), (5200, -5352), (4257, -6213), (-713, -3096),
    (-1756, 2764), (-566, 2355), (-2399, 1195), (-2902, 1387), (-2764, -178), (-3435, -1953),
    (-2497, -1720), (-1329, -2615), (-231, -3994), (543, -4437), (107, -3562), (775, -2458),
    (706, -2641), (-276, -3817), (-1102, -4527), (141, -3741), (1398, -2794), (483, -2050),
    (-741, -1120), (-1965, -353), (-3429, 248), (-5208, 710), (-5580, 1693), (-5240, 1375),
    (-4805, 1102), (-4125, 2776), (-2775, 5814), (-624, 8383), (2272, 10337), (5662, 11687),
    (9381, 12646), (13476, 13731), (19862, 13582),
)
PRIMAL = (
    (-795, -1108), (525, 3256), (-2631, -1922), (5026, 485), (-6172, -832), (4611, 2892),
    (232, -5349), (-2449, 3618), (2738, 1565), (-2219, -3213), (-1453, 338), (3482, 1687),
    (2050, -579), (-2531, -2051), (-1926, 817), (-787, 2456), (693, 39), (1599, -1538),
    (1279, -402), (-524, -536), (-570, -260), (-897, 240), (10, 558), (667, 377),
    (278, 776), (-371, -156), (-383, -204), (-248, -619), (-72, -317), (-28, -98),
    (-265, -69), (307, -138), (735, 73), (544, 283), (226, 210), (44, 102),
    (12, -106), (-277, -224), (-467, -164), (-650, -306), (-401, -102), (-294, 69),
    (-151, 432), (55, 306), (269, 263), (544, 299), (485, 82), (383, -195),
    (169, -231), (-24, -258), (-111, -272), (-174, -379), (-194, -274), (-155, -159),
    (-121, 11), (-55, 72), (-26, 199), (-31, 359), (-40, 246), (-9, 187),
    (64, 185), (81, 104), (144, 53),
)


def hardy(t):
    theta = acb(arb(1) / 4, t / 2).lgamma().imag - t * arb.pi().log() / 2
    return (acb(0, theta).exp() * acb(arb(1) / 2, t).zeta()).real


def main():
    ctx.prec = 160
    cutoff, subdivisions = 512, 2
    lo, hi = map(arb, HARDY_BRACKET)
    hardy_lo, hardy_hi = hardy(lo), hardy(hi)
    gamma = lo.union(hi)
    rho = acb(arb(1) / 2, gamma)
    derivative = acb_series([rho, 1], prec=2).zeta()[1]
    reflected_zeta = acb(arb(3) / 4, -gamma).zeta()
    if not (hardy_lo > 0 > hardy_hi and abs(derivative) > 0):
        raise ArithmeticError("Simple critical-line zero unresolved")
    if not abs(reflected_zeta) > arb("0.245"):
        raise ArithmeticError("Reflected zeta value does not meet the certified bound")

    probe, primal = TentProfile(PROBE), TentProfile(PRIMAL)
    moment, cosine_bound = probe.mellin_source(rho.conjugate())
    delta = MOLLIFIER_RADIUS
    if not delta < ball(WIDTH) / 2:
        raise ArithmeticError("Mollifier reaches the origin or band edge")
    moment_error = cosine_bound * delta * probe.variation / (ball(WIDTH) / 2).sqrt()
    moment_lower = abs(moment).lower() - moment_error.upper()
    if not moment_lower > 0:
        raise ArithmeticError("Probe normalization unresolved")
    seam, dual_cutoff = arb(4).log(), arb(128)
    dual_core = acb.integral(
        lambda t, _: (-t / 4).exp() / (1 + t * t), seam, dual_cutoff,
        abs_tol=arb(2) ** -90, rel_tol=arb(2) ** -90,
    ).real
    dual_upper = (dual_core + 4 * (-dual_cutoff / 4).exp() / (1 + dual_cutoff**2)).upper()
    narrow_lower = (abs(derivative).lower()**2 * moment_lower**2 / dual_upper).lower()

    core_upper, panels = upper_core_norm(probe, primal, gamma, Fraction(cutoff), subdivisions)
    primal_max, _ = primal.periodic_bounds()
    _, probe_primitive_max = probe.periodic_bounds()
    radius = arb(cutoff)
    tail = primal_max * power_log_tail(radius, arb(11) / 4).sqrt()
    tail += (
        probe_primitive_max * (1 + abs(acb(arb(5) / 2, gamma)) / (arb(5) / 2))
        * 1024 * power_log_tail(radius, arb(19) / 4).sqrt()
    )
    smoothing = delta * primal.derivative_variation * (
        power_log_tail(arb(1), arb(3) / 4) + 3 * arb(4)**(arb(1) / 4) * (1 + seam**2)
    ).sqrt()
    smoothing += delta * probe.derivative_variation * 8 * power_log_tail(arb(4), arb(3) / 4).sqrt()
    wide_upper = ((core_upper + tail**2).sqrt() + smoothing).upper()**2
    gap = narrow_lower - wide_upper
    energy_lower = (gap / (abs(moment) + moment_error)**2).lower()
    if not energy_lower > arb("0.75"):
        raise ArithmeticError(f"Strict energy bound unresolved: {energy_lower}")

    source = Path(__file__)
    print(json.dumps({
        "source_sha256": sha256(source.read_bytes()).hexdigest(),
        "projection_reproducer_sha256": sha256(
            source.with_name("s_local_projection_energy.py").read_bytes()
        ).hexdigest(),
        "python_flint_version": __version__,
        "precision_bits": ctx.prec,
        "cutoff": cutoff,
        "subdivisions": subdivisions,
        "panels": panels,
        "hardy_bracket": list(HARDY_BRACKET),
        "hardy_left": str(hardy_lo),
        "hardy_right": str(hardy_hi),
        "zeta_derivative": str(derivative),
        "reflected_zeta": str(reflected_zeta),
        "reflected_zeta_abs_lower": str(abs(reflected_zeta).lower()),
        "mollified_probe_mellin_abs_lower": str(moment_lower.lower()),
        "mollified_probe_mellin_abs_upper": str((abs(moment) + moment_error).upper()),
        "dual_norm_squared_upper": str(dual_upper),
        "narrow_distance_squared_lower": str(narrow_lower),
        "finite_residual_squared_upper": str(core_upper),
        "tail_residual_norm_upper": str(tail.upper()),
        "smoothing_residual_norm_upper": str(smoothing.upper()),
        "wide_distance_squared_upper": str(wide_upper.upper()),
        "normalized_projection_energy_lower": str(energy_lower),
    }, indent=2))


if __name__ == "__main__":
    main()
