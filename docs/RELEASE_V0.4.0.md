# Riemann Evidence Atlas v0.4.0

This release publishes the fixed-cutoff Step III comparison and the interval
certificates for two reflected branches of its projected Mellin numerator.
The comparison uses a fixed real-place model and a fixed test function.

## Mathematical results

- At fixed cutoffs the orbit sum of the displayed Step II kernel computes the
  ambient trace. The weighted quotient compression introduces a correction.
  NR-03 gives a spatial truncation that leaves the weighted Paley–Wiener
  level. NR-04 identifies a weighted absolute-integrability obstruction.
  [Fixed-cutoff comparison](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md) ·
  [Negative results](masullo/NEGATIVE_RESULT_REGISTER.md)
- The exact support criterion identifies narrower Paley–Wiener levels inside
  the completed weighted space. The projection-energy certificates give
  nonzero logarithmic contributions at two reflected zeta zeros. The
  denominator-free contour reduction works with the actual projected
  numerator. [Reflected branches](masullo/S_LOCAL_REFLECTED_BRANCH.md) ·
  [Contour reduction](masullo/S_LOCAL_SPECTRAL_REMAINDER.md)
- If the maximal continuation strip has an attained boundary singularity,
  the analysis yields a positive logarithmic rate and positive subsequence
  divergence. In the nonattained case the rate on the infimum scale is zero.
  Which case holds in the fixed model remains unresolved.
  [Boundary alternatives and hypotheses](masullo/S_LOCAL_LEFTMOST_SINGULARITY.md)

## Lean and numerical replay

- Lean 4.33.1 CI replays the pinned baseline and 28 model declarations. It
  also checks two factorization-obstruction declarations and their axiom output.
  [Workflow](../.github/workflows/checks.yml) ·
  [Factorization source](../tests/lean/E2ASLocalFactorizationObstruction.lean)
- The research-model job runs numerical notebook cells on GitHub Actions and
  recomputes six interval certificates with `python-flint==0.9.0`.
  The portable runner exercises 52 regressions and the ten baseline cases.
  [Portable runner](../tools/verify_baseline.py) ·
  [Interval replay commands](masullo/S_LOCAL_REFLECTED_BRANCH.md)
- Archived Lean 4.36.0 Colab runs cover a conditional exterior-zero application
  and a reduced upstream projected-kernel import. The latter checks the
  positive-ray compression theorem with its stated inputs. Its receipt gives
  the toolchain, source and lock hashes, compiler status, and both axiom lists.
  [Exterior-zero evidence](evidence/rational-exterior/) ·
  [Projected-kernel receipt](evidence/projected-kernel-colab-fixed.json)

## Open obligations

The unconditional signed Euler limit $T_E\to T_D$, the identification
$T_D=T_g$, and the identification $T_D=T_l(q)$ remain open independently.
The compact GRH composition candidate remains AMBER pending a shared-environment
build. [Research checklist](ROADMAP.md#next-research-question) ·
[Compact composition status](masullo/RH_PROOF_COMPOSITION_REPLAY.md)
