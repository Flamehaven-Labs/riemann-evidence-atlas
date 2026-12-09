# Riemann Evidence Atlas v0.4.1

This release publishes *Cutoff Dependence in an Unfolded S-Local Trace
Model*, manuscript 1.2.1. In the fixed unfolded Fourier model the
quadratic cutoff schedule tends to zero. The refined certificate places
the balanced limit in \((7.877108,7.942102)\), an interval of width
\(0.064994\) including the finite quadrature, tail, and endpoint
allowances. [PDF](papers/s-local-cutoffs/s-local-cutoffs.pdf) ·
[LaTeX](papers/s-local-cutoffs/s-local-cutoffs.tex) ·
[Replay guide](papers/s-local-cutoffs/README.md)

CI replays the 306-kernel reference from the original v0.4.0 source and
the separate 598-kernel certificate using the refined driver. Each
generated JSON is compared with its own recorded bytes. CI also verifies
the manuscript checksums. [Reference certificate](masullo/s-local-equal-ratio-enclosure.json) ·
[Refined certificate](masullo/s-local-equal-ratio-refined-enclosure.json) ·
[Workflow](../.github/workflows/checks.yml) ·
[Six passing jobs for v0.4.1](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/actions/runs/48129169285)

## Archiving and citation

Three separate Zenodo records are available.

- **Paper 01, manuscript 1.2.1** gives the cutoff result and the analytic error bounds. [Zenodo preprint](https://zenodo.org/records/24997096)
- **Atlas software v0.4.1** archives the exact tagged source at `2a44d60bcc870130ee4fcc5bae4122da8780300c`. [Zenodo software](https://zenodo.org/records/24997196)
- **Paper 02, preprint 1.0** documents two cases of cross-repository Lean proof reuse using the archived evidence. It is a companion publication. [Zenodo preprint](https://zenodo.org/records/24997190)

[Manuscript bundle](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/releases/download/v0.4.1/paper-01-v1.2.1.zip) ·
[Tagged source](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/tree/v0.4.1) ·
[Numerical replay evidence](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/releases/download/v0.4.1/research-model-evidence.zip) ·
[Lean replay evidence](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/releases/download/v0.4.1/lean-replay-evidence.zip)

## Research scope

The signed Euler limit and both trace identifications remain open.
The recorded positive-ray Lean application is conditional, and the
direct Compact GRH composition remains AMBER. [Research roadmap](ROADMAP.md#next-research-question)
