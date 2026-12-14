# When does a cutoff limit cease to be uniform?

Yun Kwansub · Flamehaven Lab · Companion note 1.0 · 14 December 2026

[Read the proof](note.pdf) · [Open the offline explorer](index.html) · [TeX](note.tex) · [Software DOI](https://doi.org/10.5281/zenodo.25177238)

## Read one proof term

Open [E2ASLocalCutoffSchedule.lean](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/blob/v0.5.0/tests/lean/E2ASLocalCutoffSchedule.lean).
The download bundle also includes the unchanged Lean file. The input `d` can take values in any normed additive commutative group.
For the paper it takes real values. The four terms in the definition

```lean
d P - d R - d R⁻¹ + d P⁻¹
```

correspond to the four corners of the table on page 1. In `band_limit_finite_ratio`, read the last expression from left to right.

```lean
(((hp.sub hr).sub hrInv).add hpInv)
```

| Term | What must already be known | Limit |
| --- | --- | --- |
| hp | P tends to infinity and d tends to C there | C |
| hr | R tends to q and d is continuous at q | d(q) |
| hrInv | q is positive and d is continuous at its reciprocal | d(1/q) |
| hpInv | 1/P approaches zero from above and d tends to zero there | 0 |

Lean combines the limits and removes the final zero. The strict positivity of q is where the reciprocal step gets its nonzero denominator.
For q = 1 both subtractions survive. For a diverging ratio, `band_limit_diverging_ratio` instead pairs two equal limits with opposite signs.
For a ratio tending to zero use `band_difference_inv_ratio` first.
The other two public lemmas derive the small limit from a square-root bound and specialize the cancellation to the quadratic schedule.

## Try to break the argument

Choose the quadratic path in the explorer. Increase log L and watch R grow. Switch to the moving path at the same L. The first cutoff still exceeds the second, yet R now decreases toward one. A proof that uses a single threshold for all fixed exponents above one would apply to this choice at every sufficiently large L. Page 2 proves the contradiction.

The uniform estimate, moving-exponent corollary and finite-rank projection inequality in this note are analytic proofs. The five schedule declarations check the limit operations under stated inputs. [Paper 01](https://doi.org/10.5281/zenodo.24997096) supplies the integral and estimates. Arb supplies the interval. [Paper 02](https://doi.org/10.5281/zenodo.25015261) discusses why matching the hypotheses matters.

## Reproduce the evidence

Use the v0.5.0 repository root with the pinned Lean 4.33.1 and built Mathlib project in formal/landau. The [release CI](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/actions/runs/49217694096) shows the cache preparation. In Bash run

```sh
python -E -S tools/verify_model_proofs.py --only s-local-cutoff-schedule --lean "$(elan which lean)" --mathlib-project formal/landau --output-dir outputs/note-proof
uv run --no-project --python 3.14 --with python-flint==0.9.0 python tools/s_local_equal_ratio.py --refined --report refined-replay.json
git diff --no-index docs/masullo/s-local-equal-ratio-refined-enclosure.json refined-replay.json
uv run --no-project --python 3.14 --with python-flint==0.9.0 python tools/s_local_spectral_trial.py > trial.json
git diff --no-index docs/masullo/s-local-spectral-trial.json trial.json
```

Expect five matched declarations and exit status zero from each comparison. Inspect the rational endpoints of the balanced limit and the last trial direction's best and direct intervals. The trial uses integer millionths. The fixed comparison has a separate operator and does not establish the limit of the weighted quotient trace.

To rebuild the PDF run `tectonic note.tex` in the note directory. The supplied hashes identify distributed bytes. Typesetting can change PDF metadata.

## Version history

1.0 introduces the moving exponent, the conditional correction bound and a worked projection example. The earlier papers retain their own versions.
