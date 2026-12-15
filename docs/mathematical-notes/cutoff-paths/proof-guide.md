# When does a cutoff limit cease to be uniform?

Yun Kwansub · Flamehaven Lab · Version 1.0 · 14 December 2026

[Version 1.0 PDF](cutoff-uniformity.pdf) · [TeX](cutoff-uniformity.tex) · [Archived Lean source](evidence/E2ASLocalCutoffSchedule.lean) · [Software tag](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/tree/v0.5.0)

## Version 1.0

The final two reports assessed the five-page R1c. This patch clarifies the integral on page 4 and the printed references on page 5. The publication version retains the reviewed mathematical text.

## Check the supplied evidence offline

Run `python check_records.py` from the extracted folder with standard Python 3.10 or newer. It checks [the manifest](SHA256SUMS), the recorded Lean and Mathlib versions, the two receipt objects, the five axiom lists and the saved CI excerpt. The bundled manifest checks internal consistency. For an independent reference use the software tag below.

- [Windows](evidence/s-local-cutoff-schedule-windows-replay.json) and [Colab Linux](evidence/s-local-cutoff-schedule-colab-replay.json), 26 November 2026. The successful Colab run followed an import correction. See [the archived note](evidence/S_LOCAL_BAND_LIMITS.md) for the retry history. Relative links in this unmodified upstream document assume the repository layout.
- [Compiler pin](evidence/lean-toolchain) and [Mathlib lock](evidence/lake-manifest.json). Lean 4.33.1, commit `819816b2e0a3bf405af45ae5c7af2491d8f5bee6`. Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`.
- [CI log excerpt](evidence/ci-excerpt.txt) from step 10 of [the Lean job](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/actions/runs/49217694096/job/151411859311), 14 December 2026. The run used `4484a47fc98580f4b478e23e1ff2d3d0c70976d2` (v0.5.0). Retrieve the line with `gh run view 49217694096 --repo Flamehaven-Labs/riemann-evidence-atlas --job 151411859311 --log | grep 's-local-cutoff-schedule: 5 declarations matched'` while logs remain available.
- [Balanced enclosure](evidence/balanced.json) and [spectral comparison](evidence/spectral.json). These record the numerical work. They do not follow from the Lean declarations.
- Reference [3] concerns the origin of the unfolding. The consulted manuscript has SHA-256 `e039d3f6cf0a4b14f03c7edb85097752dd65c0a2fe543c76fe992be234f97bf5`. It is linked in the PDF, not bundled here.
- The included Lean source and project files retain the [Atlas license](evidence/LICENSE). No Lean binary, installed Mathlib cache or full CI archive is included.

## Read one proof term

Open [E2ASLocalCutoffSchedule.lean](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/blob/v0.5.0/tests/lean/E2ASLocalCutoffSchedule.lean).
The input `d` can take values in any normed additive commutative group.
For the paper it takes real values. The four terms in the definition

```lean
d P - d R - d R⁻¹ + d P⁻¹
```

correspond to the four products in the inclusion–exclusion identity on page 1. In `band_limit_finite_ratio`, read the last expression from left to right.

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

Read Figure 1 as a plot of the log ratio. Its three paths intersect at log L = 2. As L grows, the solid path gives Q → 0, the dotted path gives Q → F(1/2), and the dashed path gives Q → F(0). Only F(0) has a certified value here. No inference about F(1/2) follows from that interval alone.

Try to choose a single threshold beyond which |Q| < 1 for every p in (1, 1 + δ). The dashed path has p = 1 + 1/(log L)², so it eventually satisfies this restriction while Q tends to a number above seven. The exponent is allowed to depend on L in a test of uniformity.

On page 3 check the sign of the Fourier block at phases (π/2, 0) and (0, π/2). The calculation uses the real part of the pair before the minus sign in D_I. On page 4 try replacing the pair interval with any single value inside it. The unchanged local allowance still includes the centered contribution. A joint estimate would require another argument.

The uniform estimate, moving-exponent limits, necessary-correction bound and centered projection inequality in this note have analytic proofs. The five schedule declarations check the limit operations under stated inputs. [Paper 01](https://doi.org/10.5281/zenodo.24997096) supplies the integral and estimates. Arb supplies the interval. [Paper 02](https://doi.org/10.5281/zenodo.25015261) discusses why matching the hypotheses matters.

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

Rebuild the note from this folder with `tectonic cutoff-uniformity.tex`. From the extracted folder run `uv run --no-project --with pymupdf python check_draft.py /path/to/atlas` against a v0.5.0 checkout with local tags. Run the offline checks before rebuilding. PDF metadata may change the digest.

## Follow the sign from the pair to the comparison

The phases in the real block are θ = 9πx/2 and φ = 9πy/2. The kernel acts against dy on the weighted space. Its diagonal gives h_A = Tr(A)/2. On page 4, Y consists of every difference x − t with x in X and t in the support interval. In endpoints it is [−log 8 − 1/4, log 2 + 1/4]. No erosion of X is intended.

Writing Q₀ = I/2 + (2Q₀ − I)/2 gives Re Tr((T − A)Q₀) = −h_A + R_* since Tr(T) = 0. Thus D_I = h_A − z − Tr(TK_q) − R_*. The interval conclusion depends on keeping the other allowances fixed.

## Follow the endpoint allowance

In $J_b(r)=I_{1-b}(r)$, substitute $x=e^{-t}-1$ and reverse the integration limits. Then $f(x)\,|dx|=k(t)e^{-t/2}\,dt$ and the Fourier phase has argument $2\pi s(e^{-t}-b)$. Absolute integrability permits the exchange of integrals. Integrating the even log weight against the cosine by parts gives $K_r(y)=\operatorname{Si}(2\pi r y)/(\pi y)$ for $y\ne0$, where $\operatorname{Si}(z)=\int_0^z\sin(v)/v\,dv$. The boundary term at zero vanishes because $s\log(r/s)\to0$. At $y=0$ the kernel equals the mass $2r$. The [six integration panels](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/blob/v0.5.0/tools/s_local_equal_ratio.py#L78-L131) cover the trimmed plateau and the two transitions, with two panels per region.

The weight log⁺(2ʲ/|s|) integrates to twice 2ʲ by scaling and the integral of −log u over (0,1). The phase has modulus one. On the support of k we have exp(−t/2) ≤ 1 and |k| ≤ 41000. This gives 82000 times 2ʲ per unit length removed. The checker reconstructs the 598 coefficients, their radius-weighted absolute sum 327/2 and both omission allowances. For the final bounds compare [the rounding implementation](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/blob/v0.5.0/tools/s_local_equal_ratio.py#L54-L61) with [the call site](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/blob/v0.5.0/tools/s_local_equal_ratio.py#L177-L187).

## Review history

R1 adds the critical scale, a third path, the shell definition and the fixed-allowance sign test. The version label remains provisional. The earlier papers retain their own versions.

R1b added the abstract and Appendix B. R1c incorporates both review rounds, clarifies the operator and error constants, and credits the prior certificate. Those reports concern R1. R1c.1 records the subsequent review of R1c and keeps the same numerical enclosures.
