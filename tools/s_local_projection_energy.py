"""Certify a strictly positive global PW projection energy at one zeta zero."""

import argparse
from bisect import bisect_right
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path

from flint import __version__
from flint import acb, acb_series, arb, ctx


# Integer coefficients of successive tents minus the first tent. Trial vectors
# were selected by float least squares, then frozen on this exact grid.
DENOMINATOR = 4096
WIDTH = Fraction(4, 67)
MOLLIFIER_RADIUS = arb(2) ** -32
HARDY_BRACKET = ("14.13472514173469379045725198356",
                 "14.13472514173469379045725198357")
PROBE = (
    (-897, 212), (-163, -1867), (810, -36), (501, -976),
    (463, 1207), (-911, -440), (670, 413), (332, -2586),
    (2219, 1840), (-2008, 6716), (-5827, -4596), (2784, -8838),
    (7380, 3562), (1219, 7145), (-3923, 2544), (1247, -1562),
    (3457, 3183), (5592, 7718), (1569, 13652), (863, 8401),
    (-646, -645), (8046, 4504), (15022, 13151), (15870, 23902),
    (2659, 27298), (-2061, 26956), (67, 21218), (342, 19453),
    (-392, 17758), (2391, 24374), (2956, 10526), (2349, 4136),
    (4749, 9554), (5862, 12922), (7986, 14026), (8318, 6181),
    (16672, 10565), (9350, 9975), (2216, 7219), (8623, 523),
    (6122, 6680), (2370, -3918), (2338, -13399), (6021, -15448),
    (3981, -27967), (16446, -17903), (26624, -868), (15290, -4158),
    (10405, -3021), (4591, -1313), (648, -2479), (-2551, -3301),
    (-6580, 1099), (-12950, -6264), (-18694, -15389), (-19581, -12237),
    (-23355, -15559), (-24407, -15518), (-24432, -17587), (-23084, -18342),
    (-25481, -19176), (-19910, -27121), (-19436, -66830),
)
PRIMAL = (
    (6159, -3839), (-10176, -7801), (3407, 9730), (2562, -9154),
    (-7552, 2727), (5300, 5470), (2687, -3552), (-3942, -4777),
    (-2367, 1783), (1173, 5037), (2120, 1081), (2185, -1879),
    (-586, -3318), (-1816, -2362), (-1516, 324), (-1916, 3460),
    (-50, 2334), (2218, 1131), (2915, -529), (1199, -949),
    (-354, -1081), (-1693, -1599), (-1233, -1373), (-1024, -226),
    (-657, 660), (142, 925), (558, 1068), (538, 1594),
    (293, 961), (195, 431), (452, -145), (300, -410),
    (452, -874), (266, -887), (289, -624), (-42, -405),
    (-344, -250), (-632, -193), (-494, 80), (-708, 435),
    (-422, 336), (-204, 305), (54, 247), (122, 235),
    (218, 279), (343, 320), (492, 245), (357, 288),
    (240, 178), (178, 59), (234, -113), (214, -297),
    (40, -399), (-98, -356), (-72, -287), (-139, -234),
    (-178, -245), (-206, -282), (-149, -201), (-133, -114),
    (-170, -27), (-138, -16), (-134, -3),
)


def ball(rational):
    return arb(rational.numerator) / rational.denominator


def zero_enclosure():
    lo, hi = map(arb, HARDY_BRACKET)

    def hardy(t):
        theta = acb(arb(1) / 4, t / 2).lgamma().imag - t * arb.pi().log() / 2
        return (acb(0, theta).exp() * acb(arb(1) / 2, t).zeta()).real

    left, right = hardy(lo), hardy(hi)
    gamma = lo.union(hi)
    rho = acb(arb(1) / 2, gamma)
    derivative = acb_series([rho, 1], prec=2).zeta()[1]
    if not (left < 0 < right and abs(derivative) > 0):
        raise ArithmeticError("Could not certify a simple critical-line zero")
    return gamma, derivative, left, right


class TentProfile:
    def __init__(self, coefficients):
        tents = [(-sum(pair[0] for pair in coefficients),
                  -sum(pair[1] for pair in coefficients)), *coefficients]
        jumps = [[0, 0] for _ in range(len(tents) + 3)]
        for j, pair in enumerate(tents, start=1):
            for offset, factor in enumerate((1, -2, 1)):
                for component, value in enumerate(pair):
                    jumps[j + offset][component] += factor * value
        for component in range(2):
            for moment in range(3):
                if sum(j**moment * pair[component] for j, pair in enumerate(jumps)):
                    raise ArithmeticError("Tent jumps violate a polar condition")
        self.jumps = [
            (j, a, b) for j, (a, b) in enumerate(jumps) if a or b
        ]
        self.variation = 2 * sum((abs(acb(a, b)) for a, b in tents), arb(0)) / DENOMINATOR
        self.derivative_variation = (
            sum((abs(acb(a, b)) for _, a, b in self.jumps), arb(0))
            / (DENOMINATOR * ball(WIDTH))
        )
        self.breaks = sorted({
            Fraction(k, j) for j, _, _ in self.jumps for k in range(j + 1)
        })
        self.affines = [
            self._affine((lo + hi) / 2) for lo, hi in zip(self.breaks, self.breaks[1:])
        ]

    def _affine(self, phase):
        slope_re = slope_im = shift_re = shift_im = 0
        for j, a, b in self.jumps:
            n = (j * phase.numerator) // phase.denominator
            linear = (2 * n + 1) * j
            constant = -n * (n + 1)
            slope_re += a * linear
            slope_im += b * linear
            shift_re += a * constant
            shift_im += b * constant
        return acb(slope_re, slope_im), acb(shift_re, shift_im)

    def panel(self, radius):
        phase = WIDTH * radius
        period = phase.numerator // phase.denominator
        phase -= period
        linear, constant = self.affines[bisect_right(self.breaks, phase) - 1]
        slope = linear / (2 * DENOMINATOR)
        intercept = (constant - period * linear) / (2 * DENOMINATOR * ball(WIDTH))
        return slope, intercept

    def radius_knots(self, dilation, maximum):
        period = dilation / WIDTH
        for shift in range(int(maximum // period) + 1):
            for phase in self.breaks[:-1]:
                point = (shift + phase) * period
                if point < maximum:
                    yield point

    def periodic_bounds(self):
        """Bounds for the periodic numerator and a primitive anchored at zero."""
        maximum = primitive_maximum = arb(0)
        accumulated = acb(0)
        for a, b in zip(self.breaks, self.breaks[1:]):
            left, right = ball(a / WIDTH), ball(b / WIDTH)
            slope, intercept = self.panel((a + b) / (2 * WIDTH))
            p_left, p_right = slope * left + intercept, slope * right + intercept
            bound = max(abs(p_left).upper(), abs(p_right).upper())
            width = ball((b - a) / WIDTH)
            primitive_maximum = max(
                primitive_maximum, (abs(accumulated) + width * bound).upper()
            )
            accumulated += width * (p_left + p_right) / 2
            maximum = max(maximum, bound)
        if not accumulated.contains(0):
            raise ArithmeticError("Periodic numerator mean is inconsistent")
        return maximum, primitive_maximum

    def mellin_source(self, s):
        # The profile is sum_j jump_j (width*j-u)_+ . Direct Mellin
        # integration on Re(s)<1, followed by the cosine transform factor.
        profile = sum(
            (acb(a, b) * ((2 - s) * ball(WIDTH*j).log()).exp()
             for j, a, b in self.jumps),
            acb(0),
        ) / (DENOMINATOR * ball(WIDTH) * (1 - s) * (2 - s))
        factor = 2 * s.gamma() * (s / 2).cos_pi() * (-s * (2 * arb.pi()).log()).exp()
        return factor * profile, abs(factor)


def upper_core_norm(probe, primal, gamma, cutoff, subdivisions):
    """Integrate a squared affine interpolant and certify its error panelwise."""
    endpoints = sorted(set(
        [Fraction(1, 4), Fraction(1), Fraction(4), cutoff]
        + list(primal.radius_knots(Fraction(1), cutoff))
        + [q for q in probe.radius_knots(Fraction(16), cutoff) if q >= 4]
    ))
    endpoints = [x for x in endpoints if x >= Fraction(1, 4)]
    accumulated = acb(0)
    total = arb(0)
    num_panels = 0
    igamma = acb(0, gamma)
    exponents = [-arb(1) / 2 - igamma, -arb(3) / 2 - igamma]
    for start, finish in zip(endpoints, endpoints[1:]):
        ga, gb = primal.panel((start + finish) / 2)
        active = start >= 4
        if active:
            pa, pb = probe.panel((start + finish) / 32)
            qlog = ball(start / 16).log()
            primitives = [(a * qlog).exp() for a in exponents]
        for part in range(subdivisions):
            left = start + (finish - start) * part / subdivisions
            right = start + (finish - start) * (part + 1) / subdivisions
            l, r, width = ball(left), ball(right), ball(right - left)
            log_l, log_r = l.log(), r.log()
            pg_left, pg_right = ga*l+gb, ga*r+gb
            pg = max(abs(pg_left).upper(), abs(pg_right).upper())
            g_left, g_right = pg_left*l**(-arb(3)/2), pg_right*r**(-arb(3)/2)
            g_second = (arb(15)/4*pg/l + 3*abs(ga)) * l**(-arb(5)/2)
            if active:
                v_left = (igamma*log_l).exp() * accumulated
                qlog = (r/16).log()
                next_primitives = [(a*qlog).exp() for a in exponents]
                accumulated -= sum(
                    (c*(new-old)/a for c,new,old,a in
                     zip((pa,pb), next_primitives,primitives,exponents)), acb(0)
                )
                primitives = next_primitives
                v_right = (igamma*log_r).exp() * accumulated
                pp = max(abs(pa*l/16+pb).upper(), abs(pa*r/16+pb).upper())
                source = 64*pp*l**(-arb(5)/2)
                source_prime = 64*(abs(pa)/16 + arb(5)/2*pp/l)*l**(-arb(5)/2)
                v_second = abs(igamma*(igamma-1))*(abs(v_left)+width*source)/l**2
                v_second += abs(gamma)*source/l+source_prime
            else:
                v_left = v_right = acb(0)
                v_second = arb(0)
            e_left, e_right = v_left-g_left, v_right-g_right
            linear_sq = (
                abs(e_left)**2 + abs(e_right)**2 + (e_left.conjugate()*e_right).real
            ) / 3
            interpolant_error = width**2 * (g_second+v_second)/8
            weight = (
                l**(-arb(5)/4)*(1+log_l**2) if right <= 1
                else l**(-arb(3)/4)*(1+log_r**2)
            )
            total += weight*width*(linear_sq.upper().sqrt()+interpolant_error.upper())**2
            num_panels += 1
    return total.upper(), num_panels


def power_log_tail(radius, exponent):
    log = radius.log()
    return radius**(-exponent) * ((1+log**2)/exponent + 2*log/exponent**2 + 2/exponent**3)


def certify(cutoff, subdivisions):
    gamma, derivative, hardy_lo, hardy_hi = zero_enclosure()
    probe, primal = TentProfile(PROBE), TentProfile(PRIMAL)
    s = acb(arb(1)/2, -gamma)
    moment, cosine_bound = probe.mellin_source(s)
    # Convolve each even profile with a smooth nonnegative probability bump
    # of radius delta. It retains value zero at the origin and zero integral.
    delta = MOLLIFIER_RADIUS
    if not delta < ball(WIDTH)/2:
        raise ArithmeticError("Mollifier reaches the origin or band edge")
    moment_error = cosine_bound * delta * probe.variation / (ball(WIDTH)/2).sqrt()
    moment_lower = abs(moment).lower() - moment_error.upper()
    if not moment_lower > 0:
        raise ArithmeticError("Probe normalization may vanish")
    seam = arb(4).log()
    dual_cutoff = arb(128)
    dual_sq = acb.integral(
        lambda t, _: (-t/4).exp()/(1+t*t), seam, dual_cutoff,
        abs_tol=arb(2)**-90, rel_tol=arb(2)**-90,
    ).real
    dual_upper = (dual_sq + 4*(-dual_cutoff/4).exp()/(1+dual_cutoff**2)).upper()
    lower_distance = (abs(derivative).lower()**2*moment_lower**2/dual_upper).lower()

    core_upper, panels = upper_core_norm(probe, primal, gamma, Fraction(cutoff), subdivisions)
    primal_max, _ = primal.periodic_bounds()
    _, probe_primitive_max = probe.periodic_bounds()
    radius = arb(cutoff)
    primal_tail = primal_max * power_log_tail(radius, arb(11)/4).sqrt()
    probe_tail = (
        probe_primitive_max * (1+abs(acb(arb(5)/2,gamma))/(arb(5)/2)) * 1024
        * power_log_tail(radius, arb(19)/4).sqrt()
    )
    # Variation of a mollified profile minus the original is bounded by
    # delta times the variation of its piecewise-constant derivative.
    primal_smoothing = delta*primal.derivative_variation*(
        power_log_tail(arb(1), arb(3)/4) + 3*arb(4)**(arb(1)/4)*(1+seam**2)
    ).sqrt()
    probe_smoothing = delta*probe.derivative_variation*8*power_log_tail(arb(4), arb(3)/4).sqrt()
    upper_distance = (
        (core_upper+(primal_tail+probe_tail)**2).sqrt() + primal_smoothing + probe_smoothing
    ).upper()**2
    margin = lower_distance-upper_distance
    if not margin > 0:
        raise ArithmeticError(f"Strict certificate not established: L={lower_distance}; U={upper_distance}")
    return {
        "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "python_flint_version": __version__,
        "precision_bits": ctx.prec,
        "cutoff": cutoff,
        "subdivisions": subdivisions,
        "panels": panels,
        "mollifier_radius": "2^-32",
        "hardy_bracket": list(HARDY_BRACKET),
        "critical_line_ordinate": str(gamma),
        "hardy_left": str(hardy_lo),
        "hardy_right": str(hardy_hi),
        "zeta_derivative": str(derivative),
        "raw_probe_mellin_ball": str(moment),
        "mollified_probe_mellin_abs_lower": str(moment_lower.lower()),
        "dual_norm_squared_upper": str(dual_upper),
        "narrow_distance_squared_lower": str(lower_distance),
        "finite_residual_squared_upper": str(core_upper),
        "tail_residual_norm_upper": str((primal_tail+probe_tail).upper()),
        "smoothing_residual_norm_upper": str((primal_smoothing+probe_smoothing).upper()),
        "wide_distance_squared_upper": str(upper_distance.upper()),
        "raw_projection_energy_lower": str(margin.lower()),
        "normalized_projection_energy_lower": str(
            (margin/(abs(moment)+moment_error)**2).lower()
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--precision", type=int, default=128)
    parser.add_argument("--cutoff", type=int, default=192)
    parser.add_argument("--subdivisions", type=int, default=1)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    if args.precision < 120 or args.cutoff <= 4 or args.subdivisions < 1:
        parser.error("Require precision >= 120, cutoff > 4, and subdivisions >= 1")
    ctx.prec = args.precision
    report = json.dumps(certify(args.cutoff, args.subdivisions), indent=2)
    if args.report:
        args.report.write_text(report + "\n", encoding="utf-8", newline="\n")
    print(report)


if __name__ == "__main__":
    main()
