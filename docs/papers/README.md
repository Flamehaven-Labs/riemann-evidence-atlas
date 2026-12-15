# Atlas research papers

These preprints report independent research from **Flamehaven Lab**.
[Paper changelog and version DOIs](CHANGELOG.md)

## Paper 01 — Cutoff dependence

**Cutoff Dependence in an Unfolded S-Local Trace Model** · Yun Kwansub ·
manuscript 1.2.1, 9 December 2026 · release v0.4.1,
with reference evidence from Atlas v0.4.0.
[PDF](s-local-cutoffs/s-local-cutoffs.pdf) ·
[LaTeX](s-local-cutoffs/s-local-cutoffs.tex) ·
[Reproduction and publishing guide](s-local-cutoffs/README.md) ·
[SHA-256](s-local-cutoffs/SHA256SUMS) · [Zenodo](https://zenodo.org/records/24997096)

The central result is a strict difference between two cutoff schedules in
the same unfolded Fourier model. The balanced limit lies in
\((7.877108,7.942102)\), the quadratic limit is zero, and the one-sided limit is
\(-\log 2/(4\sqrt 2)\). The paper derives the Fourier model, supplies the
error estimates, and explains the scope of the related Lean application.
Use the example to test a joint-limit argument that allows the two cutoffs
to grow at different rates. Its transfer to the weighted quotient trace
remains an open question.

## Paper 02 — Lean proof reuse

**When a Lean Theorem Becomes a Dependency** · Yun Kwansub · preprint 1.0.1.
The paper follows an imported fixed-cutoff kernel theorem through a checked
operator equality and contrasts that application with a rational exterior-zero
theorem checked under a supplied hypothesis. The direct composition with the
compact Alpöge proof remains open. Use the case study to inspect the Lean
adapter or design an evaluation that distinguishes theorem discovery,
hypothesis matching and actual compiler acceptance.
[Preprint, source and reproduction guide](https://zenodo.org/records/25015261) ·
[Checked adapter](../evidence/AtlasRealProjectedKernel.lean) ·
[Open composition](../masullo/RH_PROOF_COMPOSITION_REPLAY.md)

## Paper 03 — Mathematical Note 01

**When does a cutoff limit cease to be uniform?** · Kwansub Yun · v1.0 · 14 December 2026.
The note bounds the worst error over moving exponent sets and shows why refining a single Fourier pair cannot settle the sign with the remaining intervals.

[PDF](../mathematical-notes/cutoff-paths/cutoff-uniformity.pdf) ·
[TeX](../mathematical-notes/cutoff-paths/cutoff-uniformity.tex) ·
[Proof guide](../mathematical-notes/cutoff-paths/proof-guide.md) ·
[Checksums](../mathematical-notes/cutoff-paths/SHA256SUMS) ·
[Cutoff Lab](https://flamehaven-labs.github.io/riemann-evidence-atlas/lab.html) · [Zenodo](https://doi.org/10.5281/zenodo.25203585)

## Choose a route

| Task | Start here |
| --- | --- |
| Read the mathematical result | [Manuscript](s-local-cutoffs/s-local-cutoffs.pdf), then the [balanced cutoff proof record](../masullo/S_LOCAL_EQUAL_RATIO.md) |
| Run the quantitative calculation | [Reference 306-kernel output](../masullo/s-local-equal-ratio-enclosure.json), [refined 598-kernel output](../masullo/s-local-equal-ratio-refined-enclosure.json), and [replay commands](s-local-cutoffs/README.md#replay-the-mathematics-and-inspect-the-proofs) |
| Inspect the formal statements and imported theorem | [Test-function proof](../../tests/lean/E2AGeometricTraceTest.lean), [cutoff implications](../../tests/lean/E2ASLocalCutoffSchedule.lean), and [kernel application](../evidence/AtlasRealProjectedKernel.lean) |
| Trace the research into a usable computation | Read Sections 6 and 7 of the [manuscript](s-local-cutoffs/s-local-cutoffs.pdf) for the implemented checks and the proposed cutoff-sensitivity experiment. |

## Further research and collaboration

The reflected Mellin branches provide material for a later analytic paper after a dedicated
review of the projection and contour arguments, the inputs to the interval
certificates, and the related literature. That paper can present a bounded
singularity result even if the full signed Euler limit remains open.

A follow-up evaluation can test whether source-bound Lean reuse or the cutoff
diagnostic helps on a specified second task, using a named baseline, controls
and measured outcomes. We welcome replications, mathematical objections and
collaboration on these questions. [Open a research discussion](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/issues/new)
The research guide and application plan in Navier–Stokes Research Workbench
inform this organization. [NSRW research guide](https://github.com/flamehaven01/NavierStokes-Research-Workbench/blob/6119a2208e1992c1ecea5c9862eac712d604e77f/docs/NSRW_RESEARCH_GUIDE.md) ·
[NSRW paper series](https://github.com/flamehaven01/NavierStokes-Research-Workbench/tree/6119a2208e1992c1ecea5c9862eac712d604e77f/research-papers) ·
[Application plan](https://github.com/flamehaven01/NavierStokes-Research-Workbench/tree/6119a2208e1992c1ecea5c9862eac712d604e77f/docs/Flamehaven-Applied-Scientific-Computing)
