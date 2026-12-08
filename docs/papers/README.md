# Atlas research papers

## Current manuscript

**Cutoff Dependence in an Unfolded S-Local Trace Model** · Yun Kwansub ·
manuscript 1.2.1, 9 December 2026 · release v0.4.1,
with reference evidence from Atlas v0.4.0.
[PDF](s-local-cutoffs/s-local-cutoffs.pdf) ·
[LaTeX](s-local-cutoffs/s-local-cutoffs.tex) ·
[Reproduction and publishing guide](s-local-cutoffs/README.md) ·
[SHA-256](s-local-cutoffs/SHA256SUMS)

The central result is a strict difference between two cutoff schedules in
the same unfolded Fourier model. The balanced limit lies in
\((7.877108,7.942102)\), the quadratic limit is zero, and the one-sided limit is
\(-\log 2/(4\sqrt 2)\). The paper derives the Fourier model, supplies the
error estimates, and explains the scope of the related Lean application.

## Choose a route

| Task | Start here |
| --- | --- |
| Read the mathematical result | [Manuscript](s-local-cutoffs/s-local-cutoffs.pdf), then the [balanced cutoff proof record](../masullo/S_LOCAL_EQUAL_RATIO.md) |
| Run the quantitative calculation | [Reference 306-kernel output](../masullo/s-local-equal-ratio-enclosure.json), [refined 598-kernel output](../masullo/s-local-equal-ratio-refined-enclosure.json), and [replay commands](s-local-cutoffs/README.md#replay-the-mathematics-and-inspect-the-proofs) |
| Inspect the formal statements and imported theorem | [Test-function proof](../../tests/lean/E2AGeometricTraceTest.lean), [cutoff implications](../../tests/lean/E2ASLocalCutoffSchedule.lean), and [kernel application](../evidence/AtlasRealProjectedKernel.lean) |
| Trace the research into a usable computation | Read Sections 6 and 7 of the [manuscript](s-local-cutoffs/s-local-cutoffs.pdf) for the implemented checks and the proposed cutoff-sensitivity experiment. |

## Scope for further papers

One mathematical note has enough evidence for this edition. The reflected
Mellin branches provide material for a later analytic paper after a dedicated
review of the projection and contour arguments, the inputs to the interval
certificates, and the related literature. That paper can present a bounded
singularity result even if the full signed Euler limit remains open.

A separate methods paper becomes worthwhile if an evaluation tests whether
source-bound Lean reuse or the cutoff diagnostic helps on a specified second
task. Use a named baseline, controls, and measured outcomes. The present
manuscript records the observed proof application and proposes that experiment.
The research guide and application plan in Navier–Stokes Research Workbench
inform this organization. [NSRW research guide](https://github.com/flamehaven01/NavierStokes-Research-Workbench/blob/6119a2208e1992c1ecea5c9862eac712d604e77f/docs/NSRW_RESEARCH_GUIDE.md) ·
[NSRW paper series](https://github.com/flamehaven01/NavierStokes-Research-Workbench/tree/6119a2208e1992c1ecea5c9862eac712d604e77f/research-papers) ·
[Application plan](https://github.com/flamehaven01/NavierStokes-Research-Workbench/tree/6119a2208e1992c1ecea5c9862eac712d604e77f/docs/Flamehaven-Applied-Scientific-Computing)
