# Final PDF review · R1c.1

14 December 2026 · Flamehaven Lab

Both final reports concern the five-page R1c, PDF SHA-256 `f4c321b93c8519a6be15b7d65e6c03668655f8fcf7eb42664c6d393f6c732ca3`.

- **ACCEPT**. Page 4 connects the shell sum to the integral in t, gives the kernel at zero and identifies the interval for Tr(TK_q) before the remaining correction. The [guide](proof-guide.md) supplies the change of variables.
- **ACCEPT**. Page 5 includes the section defining the bump in [1] and identifies the replay files in print. The draft check now checks the identifiers for the CI run, source commit and Mathlib revision on that page.
- **REJECT**. The R1c source already requires r > 0 before using 1/r. The constants on page 1 and parentheses on page 3 also agree with the rendered original.

The analytical conclusions, numerical intervals and five Lean declarations are unchanged. The local checks compare archived evidence with Atlas v0.5.0. No fresh Lean or Arb run is claimed. This closes the PDF editing pass. Public release and interactive development remain separate decisions.
