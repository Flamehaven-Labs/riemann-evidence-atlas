# When does a cutoff limit cease to be uniform?

**Cutoff Lab · Flamehaven Lab · [Version 1.0 · PDF](cutoff-uniformity.pdf)**

[Cite this note](https://doi.org/10.5281/zenodo.25203585) · [Download the offline reader](https://zenodo.org/records/25203585/files/cutoff-lab.html?download=1) · [Verification archive](https://zenodo.org/records/25203585/files/verification.zip?download=1) · [Atlas v0.5.0](https://doi.org/10.5281/zenodo.25177575)

The note is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The code retains the [MIT license](../../../LICENSE).

Two paths can pass through the same pair of cutoffs and still have different limits. Start at the crossing. Choose **Fixed exponent**, then try the closing gap. Advance the same clock in each case. Which quantity separates the paths?

**[Open the reader file](index.html)**. On GitHub, use **Download raw file** and open the saved HTML in a browser. The experiments, five-page note and Python notebook work offline. Use **Inspect and reuse** to save the PDF or notebook. Only the external references need a connection.

## Which assumption changes?

For cutoffs $a,b>0$, write $P=ab$ and $R=a/b$. The unfolded calculation reduces to

$$Q=d(P)-d(R)-d(1/R)+d(1/P).$$

Select the third term. If $R$ tends to $q>0$, continuity at $1/q$ gives the limit of $d(1/R)$. When $R$ tends to infinity, the proof instead uses the right-hand limit at zero. The subtraction happens in the final line in each case.

[![The finite-ratio proof highlights hrInv on line 48 and its use on line 50.](images/lean.png)](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/blob/v0.5.0/tests/lean/E2ASLocalCutoffSchedule.lean#L38-L50)

Compare [line 48](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/blob/v0.5.0/tests/lean/E2ASLocalCutoffSchedule.lean#L48) with [line 63](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/blob/v0.5.0/tests/lean/E2ASLocalCutoffSchedule.lean#L63). Lean combines the stated hypotheses. The endpoint estimates and the uniformity argument require their own analytic proofs. The reader displays the pinned source without running Lean.

## Why does one half appear?

Choose **Show reflection** and move the line from 45° to 135°. The gold point is the midpoint between the horizontal unit vector and its reflection. Its height runs from $+1/2$ to $-1/2$. The two-dimensional example explains the factor in the projection bound on page 3.

![The reflected vector points upward at 45 degrees. The projection reaches height one half.](images/projection.png)

## What changes the sign?

Rotate both vectors by 30°. Their phase difference stays fixed. Exchange the angles and the sign flips. The [Python sign check](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/blob/v0.5.0/tools/s_local_spectral_trial.py#L215-L217) uses the test input $c_9=i$. The values below belong to that test. The [archived spectral trial](../../masullo/s-local-spectral-trial.json) uses the actual coefficient and leaves the sign of the full trace difference open.

[![At a phase difference of 90 degrees, the test gives minus two and the reversed convention gives plus two.](images/phase.png)](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/blob/v0.5.0/tools/s_local_spectral_trial.py#L215-L217)

## Check the calculation

The [306-kernel certificate](../../masullo/s-local-equal-ratio-enclosure.json) omits the number of quadrature calls. The [original loop](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/blob/v0.4.0/tools/s_local_equal_ratio.py#L70-L119) gives 306 × 6 = 1,836. The [598-kernel certificate](../../masullo/s-local-equal-ratio-refined-enclosure.json) records 3,588 calls. Both use 106-bit working precision.

The notebook checks identities and saved arithmetic. For a fresh interval calculation, follow the [Paper 01 replay guide](../../papers/s-local-cutoffs/README.md). The certified limits concern the unfolded Fourier integral. Their transfer to the weighted quotient trace remains open.

## Check the deposited source

[TeX](cutoff-uniformity.tex) · [Proof guide](proof-guide.md) · [Manifest](SHA256SUMS)

From the repository root with tag v0.5.0 available, run

```sh
python docs/mathematical-notes/cutoff-paths/check_records.py
uv run --no-project --with pymupdf python docs/mathematical-notes/cutoff-paths/check_draft.py .
```

The second command passes the repository root explicitly to the archived checker. Both checks inspect saved evidence. They do not rerun Lean or interval quadrature.
