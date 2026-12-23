# Changelog

## Unreleased

- Correct the [cross-repository specification](docs/CROSS_REPO_WORKFLOW_AND_VERIFICATION_SPEC.md). The Eguchi–Hanson Pontryagin integral is \(-3\), not \(-2\), and it is not required to be even.

## v0.5.1 — 2026-12-15

[Zenodo software archive](https://doi.org/10.5281/zenodo.25222850) · Git commit `aa771ab`

- Connect the [research site](https://flamehaven-labs.github.io/riemann-evidence-atlas/) to the repository. Index all three papers and include the deposited verification package for Paper 03.

- Link [Atlas v0.5.0](https://doi.org/10.5281/zenodo.25177575) and the separate [Mathematical Note v1.0](https://doi.org/10.5281/zenodo.25203585). Add the PDF, offline reader and illustrated walkthrough to the repository. The tagged software archive is unchanged.

## [v0.5.0](docs/RELEASE_V0.5.0.md) — 2026-12-14

- Separate the literal fixed trace from the compressed trace. Add exact odd-dilation arithmetic and two interval replays.
- Correct the imaginary sign in the pre-release ninth-harmonic block and check both phase orders. The full interval contains zero.
- Extend Lean CI to the geometric test, cutoff schedules, quotient core and trace split. Preserve the published paper versions.

## v0.4.1 — 2026-12-09

- Publish Paper 01, manuscript 1.2.1, with standalone LaTeX, PDF,
  reproduction instructions, and artifact checksums.
- Add the 598-kernel certificate for the balanced limit
  \((7.877108,7.942102)\). Preserve the 306-kernel reference at its
  original source revision and replay both certificates in Linux CI.
- Check the manuscript's source, PDF, and guide against their recorded
  SHA-256 hashes in CI.

See the [v0.4.1 release notes](docs/RELEASE_V0.4.1.md).

## v0.4.0 — 2026-12-08

- Publish the fixed-cutoff Step III analysis, the exact support criterion for
  nested Paley–Wiener spaces, and two certified reflected branches of the
  projected Mellin numerator.
- Record the range and lift obstructions as NR-03 and NR-04. State the
  attained-boundary and nonattained-boundary results separately, with the
  actual signed Euler limit and both trace identifications still open.
- Archive the reduced upstream projected-kernel Lean 4.36.0 Colab receipt
  and the source of the compact exterior-zero composition candidate.
  The direct compact GRH composition remains AMBER.
- Replay the new interval certificates and the rational factorization
  obstruction in CI. Keep fresh Lean runs and archived Colab runs identifiable
  by their toolchain, inputs, and execution environment.
- Add the documentation index, research principles, and MICA maintenance
  guide. Mark older audits and plans as dated records.

See the [v0.4.0 release notes](docs/RELEASE_V0.4.0.md).

## v0.3.1 — 2026-11-28

- Group the numerical baselines, source indexes, and historical NSRW MB-06
  receipts under `docs/evidence/`. Preserve recorded file bytes and document
  the upstream origin of the NSRW input and adapted code.
- Group the source utilities under `tools/` and the original numerical
  notebook under `colab/`. Update replay commands for the new locations.
- Preserve the pinned Masullo manuscript entry when rebuilding the intake
  source catalog.
- Archive the English research note *After the Proof* with three figures as
  [Markdown](docs/writing/after-the-proof/README.md) and
  [PDF](docs/writing/after-the-proof/after-the-proof.pdf). The note describes
  the v0.3.0 research checkpoint.

## v0.3.0 — 2026-11-28

- Publish the research case study, roadmap, and evidence for the transfer of NSRW
  verification code and the use of QSOT-style evidence labels.
- Record schedule dependence for the unfolded two-sided integral, the
  Schwartz–Bruhat domain obstruction, and the fixed-cutoff weighted quotient trace.
- Publish the Lean 4.36.0 Colab conditional application of the pinned Masullo
  exterior-zero theorem, its axiom output, and the original Alpöge import blockers.
  Keep the direct composition and geometric trace comparison open.

- Translate the research documentation and roadmap into English and update their internal links.

- Add a second source-anchored Landau tail case using the existing interval evaluator, with exact replay, an alternating-series cross-check, endpoint mutation rejection and precision exhaustion/refinement tests.
- Prove that the second real tail integral lies within the saved 256-bit rational interval and meets the fixed near-threshold cap. Preserve its Windows and Colab Lean receipts.
- Verify the reflection cosine lemma, the failure of the uniform biorthogonal bound under close-pair hypotheses, and the multiplier limits for two modes at zero and positive strip width.
- Add a research-model job that executes the Colab notebook's numerical cells and a Lean replay of 28 additional declarations against saved evidence. Upload logs, input hashes and receipts for the checked commit.

- Verify weighted $L^2$ coalescence of two modes and the derivative-dependent Jordan block. Preserve matching Windows and Colab proof evidence.

- Verify the Mellin multiplier derivative, the translation integral on two local modes and their weighted-limit compatibility. Preserve matching Windows and Colab evidence.

- Verify quotient descent, annihilator pullback, orthogonal compression, and polynomial-exponential translation. Match the manuscript's radial dual weight and replay the exponential-mode resolvent coefficient on Windows and Colab.

- Derive the resolvent energy estimate from a differentiated orbit bound, identify a Laplace diagonal, and prove square-summability of resolvent columns from a dyadic count.
- Replay kernel differentiation, the squared-resolvent factorization, and absolute convergence of the fixed-character Mellin diagonal in pinned Lean on Windows and Colab. Document the trace-class and compression consequences.
- Derive trace-norm summability over character blocks in the conditional radial model using Fourier decay and a uniform Hecke zero count. Replay the Haar cancellation and summability lemmas with pinned Lean on Windows and Colab.

## v0.2.0 — 2026-11-24

- Track Lean declaration kinds, TYPE and VALUE references, and separate proof-only and definition-mediated Choice paths. Resolve four more direct references against pinned Mathlib.
- Recover hash-pinned archive members from local tar fragments with USTAR, PAX and GNU names. The compiled `VwinOfRow` artifact remains open.
- Replay ten numerical cases and four exact prime-2 character comparisons, including the modulus–conductor split. The trace-formula correspondence remains open.
- Certify the fixed Landau tail integral in Lean 4.33.1 with pinned Mathlib. The real integral is enclosed by the 128-bit rational endpoints and satisfies `1/300 < J ≤ 1/200`.
- Preserve the Windows and Colab Linux Lean receipts. The verifier compares their proof evidence across hosts and distinguishes unavailable inputs, failed checks and receipt drift.
- Run a four-job Python matrix and a separate Linux Lean and Mathlib job in GitHub Actions. Pin the Node 24 actions and preserve the source commit, dependency pins, logs and receipt hashes as a workflow artifact.

## v0.2.0-rc.1 — 2026-11-23

- Adopt **Riemann Evidence Atlas** as the repository title and pin Lean 4.33.1.
- Preserve the `v0.1.0` numerical baseline and the `riemann_evidence` import name.
- Record the partial RH proof-value trace, Lean frontier classification and exact numerical reference reports.
- Add a portable replay and a separately pinned original-input replay, plus the exact prime-two arithmetic pilot.
- Record Inspector decisions and open P1–P3 gates. Original RH kernel replay, full dependency closure and the analytic correspondence remain open.

## v0.1.0 — 2026-11-23

- Initialize an independent repository for source tracing and bounded numerical replay.
- Include the exact exponential enclosure and evidence runner used by the ten-case pilot.
- Add a standalone notebook, deterministic report verification, and regression checks
  against the historical Colab results.
- Index all fifteen locally extracted Lean files against the original 14-part archive.
- Link the research design, current execution evidence, and source provenance from the README.
