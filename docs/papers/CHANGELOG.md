# Atlas paper changelog

Manuscripts and software have independent version numbers. Each public paper
revision records the changed claims or exposition, the evidence that was rerun,
and the software or source revision needed to reproduce it.
For a revised manuscript or accompanying file, publish a new version in its
existing Zenodo series and link the version DOI here. A description-only edit
is recorded as a metadata update. [Software changelog](../../CHANGELOG.md) ·
[Zenodo version guide](https://help.zenodo.org/docs/deposit/manage-versions/)

## When does a cutoff limit cease to be uniform? · 1.0 · 2026-12-14

[Preprint and companion files](https://doi.org/10.5281/zenodo.25203585) · [Illustrated guide](../mathematical-notes/cutoff-paths/README.md) · [Software v0.5.0](https://doi.org/10.5281/zenodo.25177575)

The note extends Paper 01 with a uniformity criterion and illustrates the limits of a single Fourier pair in the fixed trace comparison. The release checks covered the PDF, saved Lean receipts, notebook arithmetic and offline browser interactions. The checks used archived Lean and Arb results. The weighted trace comparison remains open.

## Paper 01 — Cutoff Dependence in an Unfolded S-Local Trace Model

[All Zenodo versions](https://doi.org/10.5281/zenodo.24997095)

### 1.2.1 — 2026-12-09

- Clarified the derivative bound used for the tail allowance and the
  change of variables in the stationary-region estimate.
- Distributed the LaTeX, PDF, guide and checksums. Atlas v0.4.1 replays both
  the preserved 306-kernel reference and the 598-kernel refinement. The
  certified balanced interval is \((7.877108,7.942102)\).
- Added the version history to the public deposit description as a metadata
  update. The deposited manuscript and its certificate still match the
  release artifacts.

[Version DOI](https://doi.org/10.5281/zenodo.24997096) ·
[Atlas v0.4.1](https://doi.org/10.5281/zenodo.24997196) ·
[Replay guide and archive hashes](s-local-cutoffs/README.md)

### 1.2 — pre-deposit manuscript

- Added the separate 598-kernel enclosure at 106-bit working precision and
  preserved the original 306-kernel reference. The earlier development
  editions have repository evidence and review notes.

[Edition 1.2 source](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/blob/b42093a649ec5fd35b57c5023e0728a185d2508f/docs/papers/s-local-cutoffs/s-local-cutoffs.tex) ·
[Follow-up review](s-local-cutoffs/FOLLOW_UP_REVIEW.md)

## Paper 02 — When a Lean Theorem Becomes a Dependency

[All Zenodo versions](https://doi.org/10.5281/zenodo.24997189)

### 1.0.1 — 2026-12-09

- Clarified which hypotheses the two Lean applications use and why the
  trace requires equality of operators bundled with nuclearity witnesses.
- Updated the standalone reproduction guide and deposited a rebuilt PDF,
  LaTeX source and checksums. Both cases use the archived Atlas v0.4.0
  executions. The direct Compact GRH composition remains open.

[Version DOI](https://doi.org/10.5281/zenodo.25015261) ·
[Previous edition](https://doi.org/10.5281/zenodo.24997190)

### 1.0 — 2026-12-09

- First public preprint. Documents a checked fixed-cutoff kernel
  application and a conditional exterior-zero application. The direct
  composition with the compact Alpöge proof remains open.
- Extends the earlier review draft with direct links to the statement
  audit, conditional wrapper, independent composition candidate and saved
  replay. The proof claims use the archived Lean 4.36.0 execution evidence
  from Atlas v0.4.0.
- Added the version history to the public deposit description as a metadata
  update. The preprint files retain their deposited checksums.

[Version DOI, preprint and reproduction guide](https://doi.org/10.5281/zenodo.24997190) ·
[Archived proof evidence](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/releases/tag/v0.4.0)
