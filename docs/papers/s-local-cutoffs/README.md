# Reproduce and archive the cutoff manuscript

| Item | Recorded version |
| --- | --- |
| Manuscript | 1.2.1, 9 December 2026 |
| Software and preserved evidence | [Atlas v0.4.0](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/releases/tag/v0.4.0), commit `3ed13c12b6839944ec586683364cff18be0a9d5b` |
| Fixed-test and cutoff Lean replays | Windows and Colab Linux, Lean 4.33.1, Mathlib `0df444a360eaa60ab8c11dca51a86af692955474` |
| External kernel application | Colab Linux, Lean 4.36.0, reduced import tree. [Receipt](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/blob/v0.4.0/docs/evidence/projected-kernel-colab-fixed.json) |
| Refined 598-kernel calculation | [Pinned driver and inputs](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/tree/e4a2e953fb8ef2b73d5600893c107e91597888c5) |

## Build the standalone LaTeX source

Use Tectonic with an available TeX resource bundle. From the repository root:

```sh
tectonic docs/papers/s-local-cutoffs/s-local-cutoffs.tex
```

The build uses standard LaTeX packages and an inline bibliography. The
delivered [PDF](s-local-cutoffs.pdf) and [LaTeX file](s-local-cutoffs.tex)
have separate entries in [SHA256SUMS](SHA256SUMS). A typesetting replay
can change PDF metadata and its digest. Record the digest of the PDF
distributed with each manuscript version.

## Replay the mathematics and inspect the proofs

Run the computation from an Atlas v0.4.0 checkout. Choose a report filename
that does not already exist.

```sh
uv run --no-project --python 3.14 --with python-flint==0.9.0 python tools/s_local_equal_ratio.py --report balanced-replay.json
git diff --no-index docs/masullo/s-local-equal-ratio-enclosure.json balanced-replay.json
```

The 9 December manuscript replay regenerated SHA-256
`731c9a53e3892cb559c5032c54e26751114617a9196773b4112725a9be455f6d`.
The computation checks the source bytes and strict enclosure inequalities.
The analytic estimates justify its two omitted-region error allowances.

For the refined calculation, use the separately pinned checkout above.

```sh
uv run --no-project --python 3.14 --with python-flint==0.9.0 python tools/s_local_equal_ratio.py --refined --report refined-replay.json
git diff --no-index docs/masullo/s-local-equal-ratio-refined-enclosure.json refined-replay.json
```

The 598-kernel calculation encloses the balanced limit in
\((7.877108,7.942102)\) with width \(0.064994\). Two Windows runs
took 30.38 and 31.19 seconds and agreed byte for byte with SHA-256
`6a9f6e9f1b3495a3d83fabde5611a82d46c881b0c4be1c157a57214d1eca0a26`.
Version 1.2 includes this certificate and retains the original
306-kernel result. The [Linux CI replay](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/actions/runs/48120783586)
matched both saved JSON files. The recorded quadrature times were
7.696 seconds for the reference and 16.138 seconds for the refinement.
Version 1.2.1 spells out the derivative bound behind the tail allowance
and the change of variables used in the stationary-region estimate.

Version 1.1 defines the smooth cutoff average, spells out continuity and
integration by parts, corrects the Abel boundary argument, and extends the
domain statement to equality almost everywhere under the same mask
hypothesis. It also states the cancellation between upper and lower
frequency terms and identifies the contribution of the upstream fixed
kernel theorem.

The [follow-up review](FOLLOW_UP_REVIEW.md) records the error budget and
the validation of both configurations.

For the Atlas Lean modules, restore the pinned Mathlib inputs and run the
commands in the fixed-test and cutoff replay sections. Inspect the named
declarations together with their recorded axioms. The imported positive-ray
kernel application has a distinct Lean 4.36.0 replay and dependency tree.
The manuscript preparation replay of the two Atlas modules stopped in the
local Windows Mathlib cache while reading `AffineEquiv.olean` and
`Constructions.olean`, respectively. The paper cites the earlier successful
Windows and Colab receipts for those declarations.
[Fixed test](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/blob/v0.4.0/docs/masullo/GEOMETRIC_TRACE_COMPARISON.md#replay) ·
[Cutoff implications](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/blob/v0.4.0/docs/masullo/S_LOCAL_BAND_LIMITS.md#lean-replay) ·
[External kernel application](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/blob/v0.4.0/docs/masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#projected-kernel-at-the-real-place)

## Zenodo publication and revisions

Prepare two related deposits. The manuscript deposit contains the PDF,
standalone LaTeX, this guide, and the checksum file. The software deposit
archives the exact public tag and its selected replay evidence. Review the
creator metadata and manuscript license before depositing. Link the
records after Zenodo assigns their identifiers. Cite the specific version
DOI for reproducibility and the concept DOI for the whole series.
[Zenodo version guide](https://help.zenodo.org/docs/deposit/manage-versions/) ·
[Organizing related records](https://support.zenodo.org/help/en-gb/1-upload-deposit/68-should-i-upload-data-and-software-in-one-or-two-records)

For a revised manuscript, record the manuscript edition and the evidence
tag separately. Update the theorem or verification section where the
evidence changed, rerun the relevant checks, rebuild the PDF, and generate
new checksums. Publish the revision as a new Zenodo record version.
Preserve the previous release files and the proof and execution inputs they
cite.
