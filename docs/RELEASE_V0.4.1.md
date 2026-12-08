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
[Workflow](../.github/workflows/checks.yml)

The signed Euler limit and both trace identifications remain open.
The recorded positive-ray Lean application is conditional, and the
direct Compact GRH composition remains AMBER. [Research roadmap](ROADMAP.md#next-research-question)
