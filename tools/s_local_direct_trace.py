"""Bound the fixed two-place trace by period-four Fourier expansion in log radius."""

from hashlib import sha256
import json
from pathlib import Path
import sys

from flint import arb, ctx, __version__


def transition_bounds(y):
    """Absolute bounds for four transition derivatives on a ball."""
    v = 1 - y
    ratio = (-1 / y + 1 / v).exp()
    p = ratio / (1 + ratio)
    variance = ratio / (1 + ratio)**2
    first = 1 / y**2 + 1 / v**2
    second = -2 / y**3 + 2 / v**3
    third = 6 / y**4 + 6 / v**4
    fourth = -24 / y**5 + 24 / v**5
    return (
        abs(variance * first).upper(),
        abs(variance * ((1 - 2*p) * first**2 + second)).upper(),
        abs(variance * ((1 - 6*variance) * first**3
                        + 3*(1 - 2*p)*first*second + third)).upper(),
        abs(variance * ((1 - 2*p)*(1 - 12*variance)*first**4
                        + 6*(1 - 6*variance)*first**2*second
                        + (1 - 2*p)*(3*second**2 + 4*first*third) + fourth)).upper(),
    )


def kernel_bounds():
    # Reflect the upper half of the transition by p(1-y) = 1-p(y).
    # For 0 < y <= 1/128 the exponential bound in the proof gives 1 for each.
    denominator = 8192
    square = arb(1) / 32  # plateau length < 1/2, squared kernel = 1/16
    derivative_square = arb(0)
    second_square = arb(0)
    for index in range(denominator // 2):
        y = arb(2*index + 1, 1) / (2*denominator)
        if index < denominator // 128:
            bounds = (arb(1),) * 4
        else:
            bounds = transition_bounds(y)
        first, second, third, fourth = bounds
        for u in (y, 1 - y):
            speed = (128 * (2 - u)).sqrt()
            length = 2 / (denominator * speed.lower())
            value = second * speed.upper()**2 + 64 * first + arb(1)/4
            derivative = (third * speed.upper()**3 + 192 * second * speed.upper()
                          + first * speed.upper()/4)
            square += length * value**2
            derivative_square += length * derivative**2
            curvature = (fourth * speed.upper()**4 + 384 * third * speed.upper()**2
                         + 3 * 64**2 * second + value / 4)
            second_square += length * curvature**2
    return tuple(x.sqrt().upper() for x in (square, derivative_square, second_square))


def ceiling(value):
    return int(value.upper().ceil().unique_fmpz())


def certify():
    ctx.prec = 106
    source = Path(__file__).resolve().parents[1] / "tests/lean/E2AGeometricTraceTest.lean"
    digest = sha256(source.read_bytes()).hexdigest()
    if digest != "a3ec4fc5e93c99937315a55144822c477f4a4d7f2d35869b7d2ccb07cdb086c0":
        raise ValueError("fixed test changed")
    kernel, derivative, curvature = kernel_bounds()
    width = arb(4).log()
    flat = (2*width * (2*width + arb(1)/2)).sqrt()
    weighted = flat * (width/8).exp() * (1 + width**2).sqrt()
    # Parseval on a period of length four. Both signs are counted.
    def tail(count):
        first = derivative / arb.pi() * (arb(2)/count).sqrt()
        second = 2*curvature / arb.pi()**2 * (arb(2)/(3*count**3)).sqrt()
        return min(first.upper(), second.upper())

    def bound(count):
        return kernel * arb(2*count + 1).sqrt()/2 + tail(count)

    count = min(range(1, 1025), key=lambda n: float(bound(n)))
    total = bound(count)
    radius = ceiling((weighted + flat) * total / 2)
    return {
        "g1_sha256": digest,
        "python_flint": __version__,
        "precision_bits": ctx.prec,
        "kernel_l2_upper": ceiling(kernel),
        "kernel_derivative_l2_upper": ceiling(derivative),
        "kernel_second_derivative_l2_upper": ceiling(curvature),
        "head_max_abs_index": count,
        "fourier_l1_upper": ceiling(total),
        "local_absolute_upper": ceiling(flat * total / 2),
        "global_absolute_upper": ceiling(weighted * total / 2),
        "direct_difference_interval": [-radius, radius],
        "absolute_tail_for_direct_series": {
            str(n): ceiling((weighted + flat) * tail(n)) for n in (64, 256, 1024)
        },
        "sign": "UNRESOLVED",
    }


if __name__ == "__main__":
    sys.stdout.buffer.write((json.dumps(certify(), indent=2, sort_keys=True) + "\n").encode())

