# Riemann Evidence Atlas

<!-- MICA:INVOKE manifest="mica.yaml" -->

[![CI](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/actions/workflows/checks.yml/badge.svg?branch=main)](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/actions/workflows/checks.yml)
[![Release](https://img.shields.io/github/v/release/Flamehaven-Labs/riemann-evidence-atlas)](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/releases/latest)
[![Python 3.10 or later](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](pyproject.toml)
[![Pinned Lean 4.33.1](https://img.shields.io/badge/Lean-4.33.1-536AC3)](lean-toolchain)
[![MIT license](https://img.shields.io/badge/License-MIT-yellow)](LICENSE)
[![Software DOI, all versions](https://zenodo.org/badge/DOI/10.5281/zenodo.24997195.svg)](https://doi.org/10.5281/zenodo.24997195)

**How can every fixed exponent above one give a limit of zero, yet a moving exponent give a limit above seven?**

In one unfolded Fourier integral, the answer depends on how fast two cutoffs grow relative to each other. Explore the paths, follow the argument into Lean, or check the numerical certificate yourself. Flamehaven Lab publishes the assumptions and open questions alongside the results.

**[Run Cutoff Lab](https://flamehaven-labs.github.io/riemann-evidence-atlas/lab.html)** · **[Download Atlas from Zenodo](https://doi.org/10.5281/zenodo.24997195)** · [Research site](https://flamehaven-labs.github.io/riemann-evidence-atlas/) · [v0.5.1](docs/RELEASE_V0.5.1.md) · [Cite v0.5.1](https://doi.org/10.5281/zenodo.25222850)

[![Atlas — compare two cutoff paths from the same starting point](docs/atlas-site.png)](https://flamehaven-labs.github.io/riemann-evidence-atlas/)

## Choose a starting point

| Question | Publication | Try it |
| --- | --- | --- |
| Can two cutoff schedules give different limits? | [01 · Cutoff dependence](https://doi.org/10.5281/zenodo.24997096) | [Replay the certificate](#reproduce-the-cutoff-result) |
| Which assumptions travel with a Lean theorem? | [02 · Proof reuse](https://doi.org/10.5281/zenodo.25015261) | [Inspect the adapter](docs/evidence/AtlasRealProjectedKernel.lean) |
| When does a single threshold work for every exponent? | [03 · Uniformity](https://doi.org/10.5281/zenodo.25203585) | [Change the exponent range](https://flamehaven-labs.github.io/riemann-evidence-atlas/lab.html#uniform) |

**Working offline?** [Download the standalone reader](https://zenodo.org/records/25203585/files/cutoff-lab.html?download=1) and open it in a browser. It includes the five-page note and a Python notebook. For the source code and verification scripts, download the software ZIP under Files on [Zenodo](https://doi.org/10.5281/zenodo.24997195).

[Quick start](#quick-start) · [Paper sources](docs/papers/README.md) · [Software changelog](CHANGELOG.md) · [Paper changelog](docs/papers/CHANGELOG.md) · [Open questions](#work-with-us)

## One integral, two cutoff limits

What happens when two cutoffs in the same Fourier integral go to infinity
at different rates? For the test function in the paper, the quadratic
schedule has limit **zero**. The balanced schedule has a limit strictly
between **7.877108 and 7.942102**. Controlling the omitted series and endpoint
regions tightened the reported enclosure by about **161×** at the same
106-bit working precision. The result concerns the unfolded Fourier model.
Transfer to the weighted quotient trace remains open.

![The quadratic limit is exactly zero. The balanced limit is certified in the refined interval 7.877108 to 7.942102. The original enclosure was 2.68 to 13.14.](docs/papers/figures/cutoff-limits-certified.png)

If your argument relies on a joint limit, the example gives you a concrete test. Identify the cutoff schedule your proof actually uses and ask whether its error bound is uniform in the ratio of the cutoffs. Paper 01 shows where the two schedules separate and how to certify that separation. [Paper 01 on Zenodo](https://zenodo.org/records/24997096) · [PDF](docs/papers/s-local-cutoffs/s-local-cutoffs.pdf) · [Refined certificate](docs/masullo/s-local-equal-ratio-refined-enclosure.json)

### Try a moving exponent

Set the gap δ to 0.12 and the clock *s* = log *L* to 4. The moving exponent *p* = 1 + 1/*s*² is now 1.0625. It lies inside the interval (1, 1.12). Advance the clock. The exponent stays inside, but the log ratio (*p* − 1)*s* tends to zero. The limit along this path exceeds 7.877108.

[![Cutoff Lab at s = 4. Switch ranges to exclude the moving exponent.](docs/mathematical-notes/cutoff-paths/images/uniformity.png)](https://flamehaven-labs.github.io/riemann-evidence-atlas/lab.html#uniform)

Switch to *p* ≥ 1 + δ. A single threshold now works for every exponent in that range. The panel checks membership in the range. It does not compute the integral at finite *L*. [Read the uniform bound on page 1](docs/mathematical-notes/cutoff-paths/cutoff-uniformity.pdf#page=1).

### Follow one term into Lean

What changes in the proof when the cutoff ratio grows without bound? Select **−d(1/R)** in [Cutoff Lab](https://flamehaven-labs.github.io/riemann-evidence-atlas/lab.html#lean) and switch between the two limits. The highlighted step changes from continuity at a positive point to a one-sided limit at zero. Both arguments fit on one screen.

[![The selected reciprocal term uses continuity at 1/q on Lean line 48. The last line subtracts the result.](docs/mathematical-notes/cutoff-paths/images/lean.png)](https://flamehaven-labs.github.io/riemann-evidence-atlas/lab.html#lean)

[Offline reader and experiments](docs/mathematical-notes/cutoff-paths/README.md) · [Compare the two Lean proofs](tests/lean/E2ASLocalCutoffSchedule.lean#L38-L65)

Lean combines the assumed endpoint estimates. The analytic estimates and Arb interval calculations have separate evidence. [Inspect the proof guide](docs/mathematical-notes/cutoff-paths/proof-guide.md).

### Can one Fourier pair settle the sign?

In a separate fixed-cutoff trace comparison, two trial directions reduced the interval width for modes ±9 by **70.74%**. The full interval narrowed by **0.0165%**. Even an exact value for that pair within its enclosure would leave both signs possible with the current independent bounds.

[Explore the projection](https://flamehaven-labs.github.io/riemann-evidence-atlas/lab.html#trace) · [Derivation](docs/masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#a-spectral-trial-at-the-ninth-harmonic) · [Certificate](docs/masullo/s-local-spectral-trial.json) · [Software v0.5.0](https://doi.org/10.5281/zenodo.25177575)

## When a Lean theorem becomes a dependency

We needed a trace formula for a weighted compression at a fixed cutoff. An upstream Lean theorem supplied it under explicit analytic assumptions. The proof still had to identify two representations of the operator and transport the trace across that equality. The paper shows the adapter and the Colab receipt. A second application compiled with Dirichlet nonvanishing supplied as a hypothesis. Feeding the actual compact Alpöge proof into that application remains open. [Paper 02 on Zenodo](https://zenodo.org/records/25015261) · [Checked adapter](docs/evidence/AtlasRealProjectedKernel.lean) · [Conditional composition](docs/masullo/RH_PROOF_COMPOSITION_REPLAY.md)

For mathematicians using Lean, this is a worked example of comparing assumptions, proving the type correspondence and preserving the application. For AI researchers, the two cases give a small evaluation task with observable outcomes. Can a system find a suitable theorem, identify an unmet premise or an unavailable import, and produce an application that Lean accepts? The paper proposes controls. It reports the two proof applications and their execution records. [Paper 02 on Zenodo](https://zenodo.org/records/25015261)

<details>
<summary>How the Riemann hypothesis and trace formulas enter this project</summary>

Levent Alpöge developed a proof of the Riemann hypothesis with Claude. The Lean FRO and the Mathlib Initiative checked that the formal theorem stated the intended result and that independent checkers accepted the proof. A reader now faces a different question. Which idea does the work, which hypothesis makes it work, and can that step help with another problem? The size of a formal development can make those questions hard to answer even when the proof is available to check. [Alpöge’s account](https://alpo.ge/remark.pdf) · [Joint verification statement](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)

**Riemann Evidence Atlas** is an independent research project from **Flamehaven Lab**. We read selected steps in Alpöge’s formal proof alongside Masullo’s separate trace-formula approach to Hecke GRH. The comparison gives us places to ask testable questions about hypotheses, cutoffs and proof reuse. We publish the exact statements, source revisions, commands and outcomes so you can examine a step or try it on a problem of your own. [Research principles](docs/RESEARCH_PRINCIPLES.md) · [After the Proof](docs/writing/after-the-proof/README.md)

</details>

## Work with us

We welcome independent reproductions, corrections and joint work. Three questions are ready for a focused contribution.

- **Trace formulas and analysis.** Can you give a uniform bound for the projected trace comparison, or isolate a specific hypothesis that fails as the cutoffs grow? Begin with the fixed-cutoff operator and its open trace obligations. [Research checklist](docs/ROADMAP.md#next-research-question)
- **Lean and theorem reuse.** Can you supply the compact nonvanishing theorem in a common build, or isolate the first import or type boundary with a smaller reproducible case? [Composition record and candidate](docs/masullo/RH_PROOF_COMPOSITION_REPLAY.md)
- **Scientific computing and AI evaluation.** Can you reproduce the cutoff certificate in a clean environment, or test theorem retrieval and proof adaptation against the paper’s proposed controls? [Numerical replay](#reproduce-the-cutoff-result) · [Case study and controls](https://zenodo.org/records/25015261)

Open a GitHub issue with the statement, source revision, or reproduction output you want to discuss. A counterexample or a well-localized failure is useful research evidence. [Discuss or collaborate](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/issues/new)

## Reproduce the cutoff result

Run this from a checkout of tag `v0.4.1` with `uv`. Use a new output filename.

~~~sh
uv run --no-project --python 3.14 --with python-flint==0.9.0 python tools/s_local_equal_ratio.py --refined --report refined-replay.json
git diff --no-index -- docs/masullo/s-local-equal-ratio-refined-enclosure.json refined-replay.json
~~~

An empty diff means the certificate matches the release copy byte for byte. GitHub Actions reproduced both the 598-kernel refinement and the original 306-kernel calculation. The guide pins the inputs for each run. [Reproduction guide](docs/papers/s-local-cutoffs/README.md) · [Software v0.4.1 on Zenodo](https://zenodo.org/records/24997196) · [CI evidence](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/actions/runs/48129169285)

## Quick start

From a checkout, run the standalone numerical baseline with Python 3.10 or later. It uses the standard library and exercises 52 regression tests, the ten stored numerical cases, and the original notebook's code cells.

~~~sh
python -E -S tools/verify_baseline.py
~~~

The expected final status for the portable checks is `P0_PORTABLE_BASELINE_PASS`.

[![Open research model replay in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Flamehaven-Labs/riemann-evidence-atlas/blob/main/colab/Research_Model_Replay.ipynb)

For the research notebook, supply a full commit SHA and enable `RUN_LEAN` to replay the Lean models. The GitHub workflow runs the numerical notebook cells on its runner. Actual Colab runs have their own execution records. [Replay instructions](docs/LEAN_MATCH_AND_COLAB.md) · [Original ten-case notebook](colab/RH_Window.ipynb)

<details>
<summary>Run a numerical case directly</summary>

The default command emits the ten fixed test cases.

~~~sh
python window_kernel.py
~~~

To test whether the tail integral outside $[1,3]$ is at most $1/200$, save this input as `case.json`.

~~~json
{"component":"outside_window","k":3,"rate":"3","a":"1","b":"3","cap":"1/200","precision_bits":128}
~~~

~~~sh
python window_kernel.py --window case.json
~~~

| Exit code | Meaning |
| --- | --- |
| 0 | The upper endpoint meets the cap. |
| 1 | The lower endpoint exceeds the cap, or the input was rejected. |
| 2 | The interval still straddles the cap. |
| 3 | Another execution outcome occurred. |

The supported domain is $0\le k\le64$, $0\le a<b$, $s>0$, and $sb\le16$. Precision budgets are 128, 256, and 512 fractional bits. The `--ratio` surface also accepts `lambda`, `cap`, and `precision_bits` for a fixed MB-06 regression case. [Numerical baseline](docs/evidence/baseline/window-results-v2.json) · [NSRW provenance](docs/evidence/nsrw/README.md)

</details>

## From source to replay

```mermaid
flowchart TD
    A["Pinned paper or Lean declaration"] --> B["Record the claim and its assumptions"]
    B --> C["Numerical replay"]
    B --> D["Lean proof inspection"]
    C --> E["Check exact bounds and negative controls"]
    D --> F["Compare theorem types and inspect proof references"]
    F --> G["Compile the scoped declaration and check axioms"]
    E --> H["Save inputs, results, and replay commands"]
    G --> H
    H --> I["Record the conclusion and open obligations"]
```

Atlas adapts two MIT-licensed arithmetic and reporting modules from Navier–Stokes Research Workbench. The [NSRW evidence directory](docs/evidence/nsrw/README.md) identifies the upstream inputs and historical cross-checks. [Code attribution and license](NOTICE.md) · [Verification method](docs/CROSS_REPO_WORKFLOW_AND_VERIFICATION_SPEC.md)

## Mathematical findings and proof work

| Topic | What Atlas found or checked | Evidence |
| --- | --- | --- |
| Landau tail integrals | Lean proves the exact value and rational enclosure for two fixed cases. The second case’s close threshold is undecided at 128 bits, certified at 256 bits, and covered by the real-integral proof. | [First case](docs/P3_LANDAU_TAIL.md) · [Second case](docs/LANDAU_SECOND_CASE.md) |
| An assumption in the RH reflection step | For $\operatorname{Re}s<2$, the cosine factor vanishes exactly at $0,-2,-4,\ldots$. It is nonzero on $0<\operatorname{Re}s<2$ and vanishes at $s=2$. The full reflection step uses $\operatorname{Re}s<1/2$ to apply right-half-plane nonvanishing. | [Cosine factor analysis](docs/RH_REFLECTION_COS.md) |
| Coalescing modes in a weighted space | At fixed positive strip width, the two-mode limit retains a term proportional to the derivative of the Mellin multiplier. The limiting local matrix has a nontrivial Jordan block when that derivative is nonzero. | [Positive-width limit](docs/masullo/POSITIVE_STRIP_GRAM.md) · [Mode confluence](docs/masullo/MODE_CONFLUENCE.md) |
| Cutoff dependence and loss of regularity | In NR-01, the unfolded two-sided model adds a lower-frequency cutoff absent from the printed Step II mask. The quadratic schedule has limit $0$ and the refined balanced enclosure is $(7.877108,7.942102)$. NR-02 gives a separate example of a product-norm frequency cutoff leaving Schwartz–Bruhat space. | [Negative results](docs/masullo/NEGATIVE_RESULT_REGISTER.md) · [Refined certificate](docs/masullo/s-local-equal-ratio-refined-enclosure.json) |
| Weighted quotient trace | At fixed real-place cutoffs the orbit sum of the displayed Step II kernel equals the ambient trace. Its difference from the weighted compression trace is a scalar correction whose value is open. | [Fixed-cutoff comparison](docs/masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md) |
| Reflected Mellin singularities | Two reflected zeros give nonzero logarithmic branches for the fixed projected numerator. The location of the leftmost singularity and the hypotheses needed to infer signed divergence remain open. | [Branch certificates](docs/masullo/S_LOCAL_REFLECTED_BRANCH.md) · [Leftmost boundary analysis](docs/masullo/S_LOCAL_LEFTMOST_SINGULARITY.md) |
| Rational exterior-zero theorem | Atlas matched the archived Dirichlet nonvanishing premise and compiled its conditional application to the upstream theorem in Colab. The compact edition is the selected proof source for the open direct composition. | [Lean declaration](docs/evidence/rational-exterior/ConditionalApplication.lean) · [Replay and next composition](docs/masullo/RH_PROOF_COMPOSITION_REPLAY.md) |

The Lean CI job replays the baseline, 45 model declarations, and two
factorization-obstruction declarations with Lean 4.33.1. The research-model job
replays the interval certificates and numerical notebook cells. Archived Lean
4.36.0 Colab runs cover the conditional rational exterior-zero application and
the reduced projected-kernel import. [CI workflow](.github/workflows/checks.yml) ·
[Mathlib lock](formal/landau/lake-manifest.json) ·
[Exterior-zero replay](docs/evidence/rational-exterior/) ·
[Projected-kernel receipt](docs/evidence/projected-kernel-colab-fixed.json)

<details>
<summary>Earlier results, research connections and maintenance</summary>

**v0.4.0 research checkpoint.** For the fixed real-place Step III model,
Atlas establishes an exact support criterion for the projected space and
certifies two reflected logarithmic branches of its Mellin numerator.
The signed Euler limit and the two trace identifications remain open.
[Release notes](docs/RELEASE_V0.4.0.md) · [Current proof obligations](docs/ROADMAP.md#next-research-question)

## MICA and research maintenance

**Atlas MICA package v1.0.0** uses contract `mica_spec 0.2.9`. The manifest
selects the archive and playbook for each session. The maintenance guide
defines the standing audit, the next proof obligations, and the evidence
required to update their status. [Manifest](mica.yaml) ·
[Maintenance guide](docs/MAINTENANCE.md)

## Connection to Navier–Stokes research

Atlas already uses NSRW’s exact rational arithmetic and verification methods. The shared mathematical question is how to preserve domain, normalization, and limit assumptions when moving from a source expression to a certified bound. The Landau work connects a tail enclosure to an exact real integral. [Existing code and MB-06 evidence](docs/evidence/nsrw/README.md)

After the fixed-cutoff checkpoint, the first candidate for transfer is to connect the saved MB-06 enclosure to an inequality for NSRW’s real-valued Lean definition. The existing shifted-interval case supplies a negative control for the numeric check. [Proposed NSRW comparison](docs/ROADMAP.md#longer-term-connections)

</details>

## Repository guide

| Location | Start here |
| --- | --- |
| [`riemann_evidence/`](riemann_evidence/) and [`tools/`](tools/) | Python modules, replay commands, and source indexing utilities. |
| [`formal/`](formal/) and [`tests/lean/`](tests/lean/) | Pinned Lean project and formal statements. |
| [`colab/`](colab/) and [`docs/evidence/baseline/`](docs/evidence/baseline/) | Replay notebooks and preserved numerical baselines. |
| [`docs/evidence/source-index/`](docs/evidence/source-index/) | Source inventory, archive pins, static proof trace, and PDF index. |
| [`docs/evidence/nsrw/`](docs/evidence/nsrw/README.md) | NSRW MB-06 cross-check records, input provenance, and negative control. |
| [`docs/masullo/`](docs/masullo/) | Trace formulas, weighted-space models, and the rational exterior-zero study. |

<details>
<summary>Original sources and proof-dependency replay</summary>

Start with the [source inventory](docs/evidence/source-index/sources.json), [Lean archive manifest](docs/evidence/source-index/lean-archive-manifest.json), and [extraction manifest](lean-extract-manifest.json). Put the original fragments at the specified `sources/lean-parts/` paths. Then run:

~~~sh
python tools/verify_lean_archive.py
python tools/trace_lean.py
~~~

The [proof-dependency pilot](docs/PROOF_DEPENDENCY_PILOT.md) records direct type and proof-term references from compiled objects. The [static trace](docs/evidence/source-index/rh-proof-trace.json) records source imports. Full transitive closure and Atlas’s kernel replay of the complete original proof remain open.

The optional `pypdfium2` package supports `python tools/index_sources.py`. The four intake PDFs have a [page index](docs/evidence/source-index/pdf-pages.jsonl). The source catalog also preserves the separately pinned Masullo manuscript.

The archived notebook and Landau receipt pin `window_kernel.py`, `landau_second_case.py`, and `lean-extract-manifest.json` at their existing root paths or hashes. The [original receipt](docs/standalone-replay.json) records the historical paths, which are available in the [v0.3.0 tree](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/tree/v0.3.0).

</details>

[Research roadmap](docs/ROADMAP.md) · [v0.3.0 research release notes](docs/RELEASE_V0.3.0.md) · [Engineering research report](docs/ENGINEERING_RESEARCH_REPORT.md) · [Related writing](docs/RESEARCH_CASE_STUDY.md#related-reading)
