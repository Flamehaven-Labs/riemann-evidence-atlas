# Riemann Evidence Atlas v0.5.0

[Archived software v0.5.0](https://doi.org/10.5281/zenodo.25177238) · [Companion note 1.0](mathematical-notes/cutoff-paths/proof-guide.md)

The post-release note proves a uniform profile estimate and shows why the limit fails to be uniform near equal growth. It uses the archived inputs and ships separately from the software ZIP. The weighted trace limit remains open.

Can a positive Fourier contribution settle the sign of a trace difference?
At fixed cutoffs, the two trial directions from a conjugate zero pair give
[1.896243, 2.943187] for modes ±9. They reduce the width for this pair
by about 70.74% and the full width by only 0.0165%. The direct comparison
still spans [−7680.708830, 7666.469805]. Its sign, the compressed comparison
and the joint cutoff limit remain open.

[Read the derivation](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/blob/v0.5.0/docs/masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#a-spectral-trial-at-the-ninth-harmonic)

## Reproduce the comparison

Run from the unpacked archive or tagged checkout in a shell with byte-preserving redirection.

~~~sh
python -E -S tools/s_local_odd_dilations.py > odd.json
uv run --no-project --python 3.14 --with python-flint==0.9.0 python tools/s_local_direct_trace.py > direct.json
uv run --no-project --python 3.14 --with python-flint==0.9.0 python tools/s_local_spectral_trial.py > trial.json
git diff --no-index docs/masullo/s-local-odd-dilations-replay.json odd.json
git diff --no-index docs/masullo/s-local-direct-trace.json direct.json
git diff --no-index docs/masullo/s-local-spectral-trial.json trial.json
~~~

Each comparison should exit with code zero. The trial checks the sign of the
imaginary coefficient at opposite phase orders. Trial endpoints are integers
scaled by one million.

Lean CI adds 17 declarations covering the test function, cutoff schedules,
quotient core and trace split. The numerical enclosures use Arb. The Lean
schedule theorems take analytic estimates as hypotheses.

The [cutoff preprint](https://doi.org/10.5281/zenodo.24997096) and
[proof reuse study](https://doi.org/10.5281/zenodo.25015261) retain their
own versions. Flamehaven Lab welcomes independent checks of the remaining
global-mode bounds.
