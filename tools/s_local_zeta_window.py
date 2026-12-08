"""Count the zeta zeros in the low contour window by interval winding."""

from hashlib import sha256
import json
from pathlib import Path

from flint import __version__, acb, arb, ctx


def pole_removed_zeta(s):
    return (s - 1) * s.zeta()


def edge_winding(start, stop, value_start, value_stop, depth=0):
    image = pole_removed_zeta(start.union(stop))
    # One signed coordinate places the whole image in an open half-plane.
    # The continuous change of argument is then the principal endpoint ratio.
    if image.real > 0 or image.real < 0 or image.imag > 0 or image.imag < 0:
        increment = (value_stop / value_start).arg()
        if abs(increment) < arb.pi():
            return increment, 1, depth
    if depth == 24:
        raise ArithmeticError(f"Boundary segment unresolved: {start}, {stop}")
    middle = (start + stop) / 2
    middle_value = pole_removed_zeta(middle)
    left, left_count, left_depth = edge_winding(
        start, middle, value_start, middle_value, depth + 1
    )
    right, right_count, right_depth = edge_winding(
        middle, stop, middle_value, value_stop, depth + 1
    )
    return left + right, left_count + right_count, max(left_depth, right_depth)


def main():
    ctx.prec = 128
    height = 20
    bounds = [-1, 2, -height, height]
    bottom_left, bottom_right = acb(-1, -height), acb(2, -height)
    top_right, top_left = acb(2, height), acb(-1, height)
    vertices = [bottom_left, bottom_right, top_right, top_left, bottom_left]
    values = [pole_removed_zeta(s) for s in vertices]
    total = arb(0)
    segments, depths = [], []
    for i in range(4):
        angle, count, depth = edge_winding(vertices[i], vertices[i + 1], values[i], values[i + 1])
        total += angle
        segments.append(count)
        depths.append(depth)
    winding = total / (2 * arb.pi())
    if not (arb(3) / 2 < winding < arb(5) / 2):
        raise ArithmeticError(f"Expected winding number two, obtained {winding}")
    print(json.dumps({
        "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "python_flint_version": __version__,
        "precision_bits": ctx.prec,
        "rectangle_re_min_re_max_im_min_im_max": bounds,
        "segments_counterclockwise_from_bottom": segments,
        "maximum_depth_by_edge": depths,
        "winding_enclosure": str(winding),
        "zeros_counted_with_multiplicity": 2,
    }, indent=2))


if __name__ == "__main__":
    main()
