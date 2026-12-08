# Cutoff manuscript review and replay

9 December 2026 · Manuscript 1.2.1 · Reference evidence checkpoint Atlas v0.4.0.

## Manuscript recheck

- The smooth cutoff is an average against a smooth probability density.
  The proof gives the support, plateau at one, and uniform estimates
  for interchanging the summation and averaging.
- The one-sided estimate states the continuity domain and justifies
  integration by parts using the weak derivative. The Abel boundary is
  at large radius. Its weighted contribution is \(O(2^{m/2})\) as the
  original shell index \(m\) tends to minus infinity.
- The upper and removed lower frequency terms explain the quadratic
  cancellation. The Schwartz--Bruhat obstruction holds for almost-everywhere
  representatives by continuity and full support of Haar measure. The
  Lean section states the scope of the algebraic checks and credits the
  upstream fixed-kernel theorem.
- An exact rational check used the original dyadic ball differences
  with the finite Abel boundary term to recover the driver's coefficient
  dictionary. The reference case gave 306 nonzero coefficients.
  A fresh Windows quadrature replay matched the tagged JSON byte for
  byte with SHA-256
  [recorded in the reproduction guide](README.md#replay-the-mathematics-and-inspect-the-proofs).
  The local run took approximately 15 seconds, including comparison.

## CI replay

The paper replay runs after the existing six interval
certificates in the Ubuntu [research-models job](../../../.github/workflows/checks.yml).
The job already installs the pinned `python-flint==0.9.0` and publishes
the model evidence. The job checks out the original driver and test from
the exact v0.4.0 commit and executes the refined driver from the validation
commit. Each driver writes JSON with `--report`, while CI captures timing
and diagnostics in a separate log. Both generated reports matched the
saved certificates byte for byte. [Linux CI run](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/actions/runs/48120783586)

The saved JSON includes a SHA-256 of the driver itself. Future changes
to the driver therefore change the receipt identity even when the
mathematics agrees. If the driver is later parameterized, replay the
old receipt with its v0.4.0 inputs and give any new configuration its
own source-bound receipt.

## Error budget for the tighter enclosure

Use the existing rational proof of the shell and negative-unit tails,
then address the integration omissions. The driver retains \(n\ge-N\)
and \(j<K\). For coefficients \(c_{b,j}\) after collection, the existing
endpoint argument bounds the omitted integral by

\[
E_{\mathrm{end}}
=82000(8\varepsilon+2^{-96})\sum_{b,j}|c_{b,j}|\,2^j.
\]

This bound applies if the inward endpoint-rounding check succeeds with
the chosen trim \(\varepsilon\). It follows from \(|k|\le41000\),
\(|K_r|\le2r\), and the retained real intervals. The analytic allowances
enlarge the width for \(C-2d(1)\) by \(4(E_{\mathrm{tail}}+E_{\mathrm{end}})\)
before finite quadrature and outward ball rounding. The table evaluates
only those rational allowances. Decimal entries are shown for comparison.

| \(K,N\) | Trim \(\varepsilon\) | Kernels | Tail allowance | Endpoint allowance | Width added by analytic allowances |
| --- | --- | ---: | ---: | ---: | ---: |
| \(10,8\) | \(2^{-32}\) | 306 | 2.599277 | 0.013212 | 10.449955 |
| \(14,12\) | \(2^{-32}\) | 598 | 0.012939 | 0.024972 | 0.151647 |
| \(14,12\) | \(2^{-36}\) | 598 | 0.012939 | 0.001561 | 0.058000 |
| \(15,13\) | \(2^{-36}\) | 686 | 0.003450 | 0.001780 | 0.020921 |

The selected setting \(K=14,N=12,\varepsilon=2^{-36}\) passed all
3,588 subintegrals and the endpoint rounding test. The final
enclosure including finite quadrature and both allowances is
\((7.877108,7.942102)\), with width \(0.064994\). The two other
refinement settings in the table were evaluated for their analytic
allowances only. [Refined receipt](../../masullo/s-local-equal-ratio-refined-enclosure.json)

## Review decision

The independent review accepted manuscript 1.1 and the proposed
implementation. Manuscript 1.2 adds the refined certificate.
Two Windows executions matched each other. Ubuntu CI matched both
the reference and refined JSONs.
