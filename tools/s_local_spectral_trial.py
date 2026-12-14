"""Certify the resonant Fourier pair and a direct two-place orbit bound."""

from hashlib import sha256
import json
from pathlib import Path
import sys

from flint import acb, arb, arb_mat, ctx, __version__
from s_local_direct_trace import kernel_bounds, transition_bounds
from s_local_projection_energy import HARDY_BRACKET, zero_enclosure


def interval(value, digits=6):
    scale = 10**digits
    lower = int((value.lower()*scale).floor().unique_fmpz())
    upper = int((value.upper()*scale).ceil().unique_fmpz())
    return [lower, upper]


def integrate(function, start, end):
    value = acb.integral(lambda t, _: function(t), start, end,
                         abs_tol=arb(2)**-60, rel_tol=arb(2)**-60)
    if not value.is_finite():
        raise ArithmeticError("quadrature failed")
    return value


def transition(y):
    def point(x):
        if x <= 0:
            return arb(0)
        if x >= 1:
            return arb(1)
        return 1/(1+(1/x - 1/(1-x)).exp())
    return point(y.lower()).union(point(y.upper()))


def gram_data(gamma, omega):
    seam = arb(4).log()
    lower = -seam - arb(2).log() - arb(1)/4
    upper = seam - arb(2).log() + arb(1)/4

    def reciprocal(t):
        return (-t/4).exp()/(1+t*t)

    def transform(freq):
        return (integrate(lambda t: reciprocal(t)*(acb(0, freq)*t).exp(), 0, upper)
                + integrate(lambda t: reciprocal(t)*(-acb(0, freq)*t).exp(), 0, -lower))

    def full(freq):
        tail = 8*arb(-16).exp()/4097
        return 2*integrate(lambda t: reciprocal(t)*(freq*t).cos(), 0, 64).real + arb(0, tail)

    diagonal, cross = full(0), full(2*gamma)
    if not diagonal > abs(cross):
        raise ArithmeticError("trial Gram positivity unresolved")
    # Columns m cos, m sin, 1_Y cos/W, 1_Y sin/W, cos(gamma t)/W, sin(gamma t)/W.
    matrix = arb_mat(6, 6)
    matrix[4, 4], matrix[5, 5] = (diagonal+cross)/2, (diagonal-cross)/2
    base, twice = transform(0).real, transform(2*omega)
    matrix[2, 2], matrix[3, 3] = (base+twice.real)/2, (base-twice.real)/2
    matrix[2, 3] = twice.imag/2
    plus, minus = transform(gamma+omega), transform(gamma-omega)
    matrix[2, 4], matrix[3, 5] = (minus.real+plus.real)/2, (minus.real-plus.real)/2
    matrix[2, 5], matrix[3, 4] = (plus.imag+minus.imag)/2, (plus.imag-minus.imag)/2
    plateau = (arb(15)/4).log()
    weighted = lambda t: (t/4).exp()*(1+t*t)
    matrix[0, 0] = 2*integrate(lambda t: weighted(t)*(omega*t).cos()**2, 0, plateau).real
    matrix[1, 1] = 2*integrate(lambda t: weighted(t)*(omega*t).sin()**2, 0, plateau).real
    # X intersects Y only up to upper, inside the positive plateau.
    oscillation = ((2*omega*plateau).sin()+(2*omega*upper).sin())/(4*omega)
    matrix[0, 2] = (plateau+upper)/2 + oscillation
    matrix[1, 3] = (plateau+upper)/2 - oscillation
    matrix[0, 3] = matrix[1, 2] = ((2*omega*plateau).cos()-(2*omega*upper).cos())/(4*omega)
    near = ((gamma-omega)*plateau).sin()/(gamma-omega)
    far = ((gamma+omega)*plateau).sin()/(gamma+omega)
    matrix[0, 4], matrix[1, 5] = near+far, near-far
    step = (seam-plateau)/1024
    for i in range(1024):
        t = plateau + step*arb(i+0.5, 0.5)
        mask = transition(4*(4-t.exp()))
        for j, trig in enumerate((arb.cos, arb.sin)):
            factor = trig(omega*t)
            matrix[j, j] += 2*step*weighted(t)*(mask*factor)**2
            matrix[j, j+2] += step*mask*factor**2
            matrix[j, j+4] += 2*step*mask*factor*trig(gamma*t)
        matrix[0, 3] -= step*mask*(omega*t).cos()*(omega*t).sin()
        matrix[1, 2] = matrix[0, 3]
    for i in range(6):
        for j in range(i):
            matrix[i, j] = matrix[j, i]
    return matrix, diagonal, cross


def trace(matrix):
    return sum(matrix[i, i] for i in range(matrix.nrows()))


def pair_change(coefficient):
    # [cos x, sin x] times the first block times [cos y, sin y]^T
    # represents 2 Re(c exp(i(x-y))).
    a, b = coefficient.real, coefficient.imag
    return arb_mat([[2*a, 2*b, 0, 0], [-2*b, 2*a, 0, 0],
                    [0, 0, 1, 0], [0, 0, 0, 1]])


def compare(gram, coefficient, directions):
    change = pair_change(coefficient)
    def compressed(count):
        def entry(i, j):
            return gram[i, j] - sum(gram[i, k]*gram[k, j]/gram[k, k] for k in range(4, 4+count))
        raw = arb_mat([[entry(i, j) for j in range(4)] for i in range(4)])
        return change.transpose()*raw*change

    original = compressed(0)
    residual = compressed(directions)
    # Block swap divided by two gives LH. The rank bound is four.
    product = arb_mat([[residual[(i+2)%4, j]/2 for j in range(4)] for i in range(4)])
    first, second = trace(product), trace(product*product)
    known = sum(original[i, i+2] - residual[i, i+2] for i in range(2))
    center = known + first/2
    norm = sum((residual[i, i]*residual[i+2, i+2]).sqrt() for i in range(2))
    polarization = ((residual[0, 0]+residual[1, 1])*(residual[2, 2]+residual[3, 3])).sqrt()/2
    moment = second.sqrt()
    row_centered = norm/2
    best = min(row_centered.upper(), polarization.upper(), moment.upper())
    return {
        "known_trace": interval(known), "moment_1": interval(first), "moment_2": interval(second),
        "norm_product": interval(known + arb(0, norm)),
        "centered_row": interval(center + arb(0, row_centered)),
        "balanced_polarization": interval(center + arb(0, polarization)),
        "moment": interval(center + arb(0, moment)),
        "best": interval(center + arb(0, best)),
    }, center + arb(0, best)


def coefficient_nine(omega):
    plateau = 1/arb(32).sqrt()
    integral = (omega*plateau).sin()/omega
    step = (arb(1)/4-plateau)/2048
    for i in range(2048):
        t = plateau + step*arb(i+0.5, 0.5)
        integral += step*transition(2-32*t**2)*(omega*t).cos()
    return -(omega**2+arb(1)/4)*integral*acb(0, -omega*arb(2).log()).exp()/2


def orbit_factor(delta):
    # Average sharp masks over the admissible spatial and frequency edges.
    distance = abs(delta).lower()
    if distance <= 0:
        return arb(0, 30)
    cap = min(arb(30), (1/distance).upper(), (arb("0.4")/distance**2).upper())
    if distance > 2:
        return arb(0, cap)
    midpoint = abs(delta.mid())
    pi = arb.pi()
    # Upper product in [225/16,16], lower product in [15/16,16/15].
    products = [(arb(225)/16, arb(16)), (arb(15)/16, arb(16)/15)]
    value = arb(0)
    for sign, (lo, hi) in zip((1, -1), products):
        center = (lo+hi)/2
        angle = 2*pi*midpoint
        error = (hi-lo)/2 * min(angle.upper(), (1/lo).upper())
        value += sign*((angle*center).si()+arb(0, error))
    value /= pi*midpoint
    # Differentiate the sine integral quotient in delta.
    slope = min(arb(1700), (3/distance**2).upper())
    value += arb(0, delta.rad()*slope)
    return value.intersection(arb(0, cap))


def local_orbit(kernel):
    # Keep -1 <= a,b <= 3, with a=-j and b=-l in the shell expansion.
    terms = [(arb(2)**a, arb(2)**b, -1 if (a == -1) != (b == -1) else 1)
             for a in range(-1, 4) for b in range(-1, 4)]
    head = arb(0)
    mass = arb(0)
    panels = 2048
    for i in range(panels):
        y = arb(2*i+1, 1)/(2*panels)
        if i < panels//128 or i >= panels-panels//128:
            # For these endpoint cells the first two derivatives are <= 1.
            second = arb(0, 320)
        else:
            v = 1-y
            p = transition(y)
            first = 1/y**2 + 1/v**2
            second = p*(1-p)*(((1-2*p)*first**2-2/y**3+2/v**3)*128*(2-y)-64*first)
        k = second - transition(y)/4
        speed = (128*(2-y)).sqrt()
        for sign in (-1, 1):
            t = arb(2).log()+sign*speed/64
            x = (-t).exp()
            weight = k*x.sqrt()/(panels*speed)
            mass += abs(weight)
            total = arb(0)
            for left, right, factor in terms:
                total += factor*(orbit_factor(left*x-right)+orbit_factor(left*x+right))
            for n in range(4, 10):
                total += orbit_factor(2**n*(x-arb(1)/2))
            head += weight*total/4
    # The plateau has k = -1/4. Bound it by the same envelope.
    plateau_mass = arb(1)/10
    head += arb(0, plateau_mass*(len(terms)*60+6*30)/4)
    # For max(a,b)=n >=4 only a=b+1 can be stationary.
    # All other arguments have magnitude at least 2^n/8.
    tail_far = (mass.upper()+plateau_mass)*arb("0.4")*64/4 * (
        arb(4)**-4 * (arb(22)*4/3 + arb(16)/9))
    tail_near = kernel * arb(72).sqrt()/4 * arb(2)**-5 / (1-1/arb(2).sqrt())
    return head, tail_near, tail_far, head+arb(0, tail_far+tail_near)


def certify():
    ctx.prec = 106
    imaginary = pair_change(acb(0, 1))
    if imaginary[1, 0] != -2 or imaginary[0, 1] != 2:
        raise ArithmeticError("imaginary Fourier pair has reversed phase")
    gamma = zero_enclosure()[0]
    omega = 9*arb.pi()/2
    gram, diagonal, cross = gram_data(gamma, omega)
    coefficient = coefficient_nine(omega)
    kernel, derivative, curvature = kernel_bounds()
    head, near, far, local = local_orbit(kernel)
    root = Path(__file__).resolve().parents[1]
    pins = ["tests/lean/E2AGeometricTraceTest.lean", "tools/s_local_projection_energy.py",
            "tools/s_local_direct_trace.py", "tools/s_local_spectral_trial.py"]
    hashes = {path: sha256((root/path).read_bytes()).hexdigest() for path in pins}
    if hashes[pins[0]] != "a3ec4fc5e93c99937315a55144822c477f4a4d7f2d35869b7d2ccb07cdb086c0":
        raise ValueError("fixed test changed")
    # Remove just the two resonant coefficients from the baseline Parseval head.
    count = 168
    remaining = ((2*count-1)*(kernel**2/4 - 2*abs(coefficient)**2)).sqrt()
    remaining += 2*curvature/arb.pi()**2 * (arb(2)/(3*count**3)).sqrt()
    column_product = ((gram[0, 0]+gram[1, 1])*(gram[2, 2]+gram[3, 3])).sqrt()
    remainder = arb(0, column_product*remaining/2)
    directions = []
    for count_known in range(3):
        result, pair = compare(gram, coefficient, count_known)
        # Tr(C)=0 only for the full series. Restore the removed half-trace.
        half_trace = coefficient.real*(gram[0, 2]+gram[1, 3])
        spectral = pair - half_trace + remainder
        result["spectral"] = interval(spectral)
        result["direct"] = interval(-spectral-local)
        directions.append(result)
    data = {
        "inputs_sha256": hashes,
        "orbit_head": interval(head), "near_bound": interval(near),
        "far_bound": interval(far), "local": interval(local),
        "precision_bits": ctx.prec, "python_flint": __version__,
        "hardy_bracket": HARDY_BRACKET, "interval_scale": 10**6,
        "critical_pair_gram_diagonal": interval(diagonal), "critical_pair_gram_cross": interval(cross),
        "real_gram": [[interval(gram[i, j]) for j in range(6)] for i in range(6)],
        "c9": [interval(coefficient.real), interval(coefficient.imag)],
        "directions": directions,
    }
    return data


if __name__ == "__main__":
    sys.stdout.buffer.write((json.dumps(certify(), indent=2, sort_keys=True) + "\n").encode())
