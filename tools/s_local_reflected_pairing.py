"""Certify the real part of the actual projected mask pairing at the reflected zero."""

from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path

from flint import __version__, acb, arb, ctx

from s_local_projection_energy import (
    MOLLIFIER_RADIUS,
    PRIMAL,
    PROBE,
    TentProfile,
    ball,
    power_log_tail,
    zero_enclosure,
)
from s_local_reflected_factors import transition_point


# Fit the mask vector minus the single Mellin annihilator and freeze
# the trial on the exact tent grid used by the projection-energy proof.
MASK_TRIAL = (
    (225, -172), (1420, -145), (-738, -2629), (-872, 2280), (1517, 92), (-799, -1680),
    (-422, 547), (1082, 957), (-340, -649), (-884, -919), (160, 259), (598, -42),
    (322, -210), (-365, -36), (-247, -95), (630, -918), (-109, -1247), (-1600, -1073),
    (-1862, 38), (-194, 983), (696, 1046), (1272, 839), (1239, 307), (1419, -625),
    (1269, -1473), (207, -2102), (-833, -2292), (-1584, -1929), (-1706, -1154), (-1606, -362),
    (-1058, 80), (-971, 530), (-612, 1074), (-218, 1211), (190, 1195), (522, 1077),
    (1121, 780), (1599, 442), (1549, -200), (1412, -762), (1067, -1130), (739, -1486),
    (185, -1655), (-429, -1712), (-897, -1515), (-1159, -1213), (-1479, -862), (-1705, -471),
    (-1785, 20), (-1717, 552), (-1492, 1022), (-1339, 1402), (-905, 1729), (-405, 1971),
    (151, 2000), (634, 1925), (1003, 1712), (1395, 1504), (1637, 1142), (1786, 733),
    (1763, 324), (1428, 0), (609, -35),
)


def hull(left, right):
    return acb(left.real.union(right.real), left.imag.union(right.imag))


def mask_at(x):
    arg = 4 * (4 - x)
    return transition_point(arg.lower()).union(transition_point(arg.upper()))


def core_integrals(probe, primal, trial, gamma, cutoff, subdivisions, dual_scale):
    endpoints = sorted(
        {Fraction(1, 4), Fraction(1), Fraction(4), Fraction(cutoff)}
        | {x for p in (primal, trial) for x in p.radius_knots(Fraction(1), cutoff)
           if x >= Fraction(1, 4)}
        | {x for x in probe.radius_knots(Fraction(16), cutoff) if x >= 4}
    )
    igamma = acb(0, gamma)
    exponents = [-arb(1) / 2 - igamma, -arb(3) / 2 - igamma]
    integral = acb(0)
    pairing = residual_squared = mask_squared = arb(0)
    panels = 0
    for start, stop in zip(endpoints, endpoints[1:]):
        midpoint = (start + stop) / 2
        slope_g, shift_g = primal.panel(midpoint)
        slope_b, shift_b = trial.panel(midpoint)
        if start >= 4:
            slope_p, shift_p = probe.panel(midpoint / 16)
            primitives = [(a * ball(start / 16).log()).exp() for a in exponents]
        width = (stop - start) / subdivisions
        for j in range(subdivisions):
            left, right = ball(start + j * width), ball(start + (j + 1) * width)
            radius = left.union(right)
            t = radius.log()
            phase = (igamma * t).exp()
            weight = (abs(t) / 4).exp() * (1 + t**2)
            measure = weight * ball(width) / radius
            power = radius**(-arb(3) / 2)
            g = hull(slope_g * left + shift_g, slope_g * right + shift_g) * power
            b = hull(slope_b * left + shift_b, slope_b * right + shift_b) * power
            if start >= 4:
                p = hull(slope_p * left / 16 + shift_p, slope_p * right / 16 + shift_p)
                # Enclose the change in the accumulated probe primitive on
                # the whole panel, then update its endpoint exactly.
                error = (64 * abs(p) * left**(-arb(5) / 2) * ball(width)).upper()
                box = arb(0, error)
                v = phase * (integral + acb(box, box))
                next_primitives = [(a * (right / 16).log()).exp() for a in exponents]
                integral -= sum(
                    (c * (new - old) / a for c, new, old, a in
                     zip((slope_p, shift_p), next_primitives, primitives, exponents)),
                    acb(0),
                )
                primitives = next_primitives
                h = acb(0)
            else:
                v = acb(0)
                h = mask_at(radius) * mask_at(1 / radius) * (-t / 4).exp() * phase
            d = dual_scale * phase / weight
            pairing += (g.conjugate() * h + (v - g).conjugate() * b).real * measure
            residual_squared += abs(h - b - d)**2 * measure
            mask_squared += abs(h)**2 * measure
            panels += 1
    return pairing, residual_squared, mask_squared, panels


def main():
    ctx.prec = 160
    cutoff, subdivisions = 256, 4
    source = Path(__file__).resolve()
    energy_path = source.parents[1] / "docs/masullo/s-local-projection-energy-160.json"
    energy_bytes = energy_path.read_bytes()
    energy = json.loads(energy_bytes)
    energy_source = source.with_name("s_local_projection_energy.py")
    energy_source_sha256 = sha256(energy_source.read_bytes()).hexdigest()
    if energy["source_sha256"] != energy_source_sha256:
        raise ArithmeticError("Projection-energy source differs from its receipt")
    wide_upper = arb(energy["wide_distance_squared_upper"]).upper()
    gamma, _, _, _ = zero_enclosure()
    probe, primal, trial = TentProfile(PROBE), TentProfile(PRIMAL), TentProfile(MASK_TRIAL)
    dual_scale = arb(29) / 20
    center, residual_sq, h_sq, panels = core_integrals(
        probe, primal, trial, gamma, cutoff, subdivisions, dual_scale
    )

    radius = arb(cutoff)
    t = radius.log()
    primal_max, _ = primal.periodic_bounds()
    trial_max, _ = trial.periodic_bounds()
    _, probe_primitive_max = probe.periodic_bounds()
    power_tail = power_log_tail(radius, arb(11) / 4).sqrt()
    trial_tail = trial_max * power_tail
    vg_tail = primal_max * power_tail + (
        probe_primitive_max * (1 + abs(acb(arb(5) / 2, gamma)) / (arb(5) / 2))
        * 1024 * power_log_tail(radius, arb(19) / 4).sqrt()
    )
    dual_tail = dual_scale * (4 * (-t / 4).exp() / (1 + t**2)).sqrt()

    # Use the same even, polar-preserving mollification as in the energy proof.
    seam = arb(4).log()
    smooth_factor = MOLLIFIER_RADIUS * (
        power_log_tail(arb(1), arb(3) / 4) + 3 * arb(4)**(arb(1) / 4) * (1 + seam**2)
    ).sqrt()
    smooth_b = smooth_factor * trial.derivative_variation
    smooth_g = smooth_factor * primal.derivative_variation
    smooth_v = (
        MOLLIFIER_RADIUS * probe.derivative_variation * 8
        * power_log_tail(arb(4), arb(3) / 4).sqrt()
    )
    mask_norm = h_sq.upper().sqrt()
    residual = (residual_sq.upper() + (trial_tail + dual_tail)**2).sqrt()
    # ||d|| <= dual_scale * sqrt(pi) by discarding the exponential weight.
    b_raw_norm = mask_norm + dual_scale * arb.pi().sqrt() + residual
    center_error = (
        vg_tail * trial_tail + smooth_g * mask_norm
        + (smooth_v + smooth_g) * b_raw_norm + wide_upper.sqrt() * smooth_b
    )
    projection_error = wide_upper.sqrt() * (residual + smooth_b)
    upper = (center + center_error + projection_error).upper()
    if not upper < 0:
        raise ArithmeticError(
            f"Pairing sign unresolved: core={center}; center error={center_error}; "
            f"projection error={projection_error}; upper={upper}"
        )
    print(json.dumps({
        "source_sha256": sha256(source.read_bytes()).hexdigest(),
        "energy_source_sha256": energy_source_sha256,
        "transition_source_sha256": sha256(
            source.with_name("s_local_reflected_factors.py").read_bytes()
        ).hexdigest(),
        "energy_receipt_sha256": sha256(energy_bytes).hexdigest(),
        "python_flint_version": __version__,
        "precision_bits": ctx.prec,
        "cutoff": cutoff,
        "subdivisions": subdivisions,
        "panels": panels,
        "core_center": str(center),
        "center_error_upper": str(center_error.upper()),
        "mask_residual_norm_upper": str((residual + smooth_b).upper()),
        "projection_error_upper": str(projection_error.upper()),
        "raw_real_pairing_upper": str(upper),
        "logarithmic_order_with_nonzero_factors": 1,
    }, indent=2))


if __name__ == "__main__":
    main()
