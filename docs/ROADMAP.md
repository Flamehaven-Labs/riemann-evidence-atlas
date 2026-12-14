# Riemann Evidence Atlas Research Roadmap

[Archived software v0.5.0](https://doi.org/10.5281/zenodo.25177238) · [Companion note 1.0](mathematical-notes/cutoff-paths/proof-guide.md)

The post-release note proves a uniform profile estimate and shows why the limit fails to be uniform near equal growth. It uses the archived inputs and ships separately from the software ZIP. The weighted trace limit remains open.

[v0.5.0](RELEASE_V0.5.0.md) covers the fixed comparison. Sharper bounds on the remaining global modes are needed. Keep the compressed trace separate.

Reviewed on 2026-12-14. Start with [the checklist](#next-research-question).
The [v0.4.1 release notes](RELEASE_V0.4.1.md) link the cutoff manuscript
and replay evidence. The [v0.4.0 notes](RELEASE_V0.4.0.md) describe
the preceding research checkpoint.

## North Star

Understand which hypotheses and lemmas drive selected steps in Alpöge’s Lean
proof and Masullo’s trace-formula approach. Use that comparison to pose exact
mathematical questions and answer them with proofs, counterexamples, or certified
calculations. State each target before selecting a proof to reuse.
[Research principles](RESEARCH_PRINCIPLES.md) ·
[Alpöge proof audit](https://math.mit.edu/~drew/grh/) ·
[Masullo formalization and errata](https://github.com/mccorvie/riemann-masullo)

## Current Baseline

| Research checkpoint | Result |
| --- | --- |
| Fixed Landau tails | Lean proves the real integral identities and rational enclosures for two fixed cases. The second case resolves a close threshold at 256 bits. [First case](P3_LANDAU_TAIL.md) · [Second case](LANDAU_SECOND_CASE.md) |
| Radial spectral trace | A conditional trace construction includes the sum over characters in the radial model. Identifying it with the idelic quotient uses the manuscript's density input. [All-character trace](masullo/GLOBAL_CHARACTER_TRACE.md) |
| S-local trace analysis | NR-01 records schedule dependence for the unfolded two-sided Fourier model. NR-02 gives a Schwartz–Bruhat domain obstruction. The fixed-cutoff weighted quotient has an integrable trace density in the studied sector. Its joint limit remains open. [Negative results](masullo/NEGATIVE_RESULT_REGISTER.md) · [Weighted quotient](masullo/S_LOCAL_WEIGHTED_QUOTIENT.md) |
| Rational exterior zeros | The archived Dirichlet premise matched definitionally in Lean 4.33.1 and 4.36.0. The conditional application compiled in Colab on 4.36.0. The compact edition has been selected as the proof source for a new composition. Shared-environment composition remains open. [Proof replay](masullo/RH_PROOF_COMPOSITION_REPLAY.md) |

## Phase 1 publication checkpoint

- [x] Publish the Atlas software baseline at v0.4.1 and verify the release
  commit, source archive and evidence files. [Software DOI](https://doi.org/10.5281/zenodo.24997196) · [Release CI](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/actions/runs/48129169285)
- [x] Publish Paper 01 v1.2.1 and verify its manuscript files and pinned
  306- and 598-kernel certificates. [Paper 01 DOI](https://doi.org/10.5281/zenodo.24997096) · [Replay guide](papers/s-local-cutoffs/README.md)
- [x] Publish Paper 02 v1.0.1, verify its four deposited files, and preserve
  the archived checks for both Lean applications. [Paper 02 DOI](https://doi.org/10.5281/zenodo.25015261) · [Paper changelog](papers/CHANGELOG.md)

The public baseline is complete. The signed Euler limit, the two trace
identifications and the direct Compact GRH composition remain research
obligations below.

## Next Research Question

**Start with the first unchecked item in the primary comparison.** Each checked
item has scoped evidence. An unchecked item is open. When a check changes the
status, update the item here and put the proof, execution evidence, or first
blocker in the linked research note and dated log.

### Primary comparison at fixed cutoffs

- [x] Establish an integrable trace density for the Atlas weighted compression
  at fixed cutoffs for the rational, trivial-angular test. [Weighted quotient](masullo/S_LOCAL_WEIGHTED_QUOTIENT.md)
- [x] Compare the Step II operator and Step III diagonal to Atlas at a fixed
  cut. The order agrees before the Atlas output projection. The upper
  frequency gate printed in Step II allows frequencies down to zero.
  [Comparison table](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#source-to-operator-comparison)
- [x] Prove that the literal spatially cut action can leave the weighted
  Paley-Wiener level at the real place.
  [Operator obstruction](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#the-spatial-mask-can-leave-the-level)
- [x] Identify the literal Step II orbit sum at the real place with the
  ambient trace for both the upper-only and compact-log spatial masks.
  The difference from the Atlas trace is the trace of a nonzero
  complementary operator. [Real-place trace](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#the-real-place-orbital-diagonal)
- [x] Check the term-by-term use of Proposition 12.2.2.2 for the displayed
  real-place kernel. Its two orbit values have opposite signs near zero,
  which excludes the common quotient diagonal with a nonnegative lift.
  [Lift obstruction](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#the-lift-required-by-the-nuclear-trace-reduction)
- [x] Identify the real-place polar-free theta image in the source
  factorization. The literal upper-only action has an output with
  nonzero second derivative at zero and cannot factor through that
  inclusion. The input satisfies the manuscript's Paley–Wiener core
  conditions. [Source-domain witness](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#an-output-outside-the-stated-factorization-space)
- [x] Trace the printed truncations from the global condensation to the
  Step II local product. The global-to-local section is a placeholder
  in the pinned draft. [Source map](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#where-the-source-specifies-the-truncation)
- [x] Construct a nuclear factorization for the real-place compact-log
  mask through the polar-free theta image and locate the Atlas input
  projection in the resulting trace series. [Compact-mask factorization](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#nuclear-factorization-with-a-compact-spatial-mask)
- [x] Match the public Lean range obstruction and projected kernel to
  their hypotheses. [External declarations and scope](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#related-results-in-the-masullo-formalization)
- [x] Prove that the fixed test $D=A_kK_q$ preserves the real-place
  and two-place weighted levels before spatial multiplication.
  [Level preservation](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#level-preservation-before-the-spatial-cutoff)
- [x] Remove the left global geometric projection by theta-submodule
  invariance. Establish the conditional trace comparison with a local
  geometric projection that fixes the local level.
  [Trace reduction](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#trace-reduction-with-the-two-projections)
- [x] Identify the real-place Euler-factor degeneration on the source
  core and exhibit a fixed-level input with divergent uncut weighted norm.
  [Convergence and obstruction](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#where-the-euler-factor-degeneration-converges)
- [x] Check the analytic hypotheses of the public projected-kernel
  theorem for the fixed real-place Atlas operator.
  [Kernel and trace](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#projected-kernel-at-the-real-place)
- [x] Identify the actual rank-one pairings at the fixed compact cutoff
  and isolate the smooth frequency-gate correction.
- [x] Prove termwise convergence and a uniform nuclear tail for centered
  source columns with their local input projection.
  [Projected centered transfer](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#projected-trace-transfer-at-a-fixed-compact-cutoff)
- [x] Obtain finite-head convergence for the pre-cutoff Euler
  trace in a global PW core basis, with an explicit trace-class dual-row
  candidate for the limit.
- [x] Test uniform control of localized global rows. Their norms grow
  without bound on a nested exhaustive prime schedule.
- [x] Express the signed projected trace comparison as a scalar
  Mellin integral. Test absolute domination at the summed level.
  The prime-block obstruction holds for a nonzero amplitude, and the
  identity-projection control has an exactly constant eventual signed trace.
  [Scalar Mellin representation](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#scalar-mellin-representation-of-the-projected-traces)
- [x] Carry zeta zero multiplicities through the global weighted
  closure and obtain rapid decay of the quotient inside the Mellin strip.
  [Holomorphic quotient](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#removing-zeta-zeros-from-the-global-amplitude)
- [x] Derive the shifted-trace bound and the compensated counting
  identity for the signed Euler error. The part below the moving cutoff
  tends to zero on cofinal prime sets.
  [Counting identity](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#shifted-traces-and-a-weighted-count-of-integers)
- [x] Recover the additive Fourier profiles of the actual global
  columns and express the positive tail through their low frequencies.
  Constant origin terms cancel in the row formula. Boundedness near
  zero fails on the full global level.
  [Recovered Fourier profiles](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#recovering-the-low-frequencies-of-the-actual-global-columns)
- [x] Derive the conditional signed limit for a finite exponential
  tail with an integrable remainder. A two-term control has a nonzero
  leading coefficient and zero limiting error.
  [Tail coefficients](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#conditional-limits-for-several-tail-terms)
- [x] Prove narrower-level orthogonality of the projected compact
  columns and the weighted Poisson pairing. Use the orthogonality
  to continue the genuine quotient along the real axis and exclude
  real exponential terms in the specified finite decomposition.
  [Projected Mellin continuation](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#narrower-level-orthogonality-and-the-projected-mellin-transform)
- [x] Derive a Dini sufficient condition and the conditional
  single-column formula for each real-power coefficient.
  [Origin estimates](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#dini-remainder-and-conditional-single-column-coefficients)
- [x] Derive the reflected-zero monodromy formula and reduce
  simple-zero cancellation to the mask overlap of an explicit
  projected probe. Keep the higher-order principal part separate.
  [Monodromy and support criterion](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#monodromy-at-a-reflected-zeta-zero)
- [x] Characterize the smaller closed global PW level by exact
  support. Apply it at the mask endpoint and identify the canonical
  normalized projection energy for a simple reflected zero.
  [Support theorem and energy](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#exact-support-of-the-closed-global-pw-levels)
- [x] Certify strictly positive normalized energy at the simple
  critical-line zero near ordinate $14.134725$. A smooth primal
  witness and a truncated Mellin annihilator establish nonzero
  monodromy at its reflected point.
  [Projection energy certificate](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#a-certified-positive-projection-energy)
- [x] Exclude weighted absolute integrability of the actual $B_g$ and
  $F_g$ at exponents above $1/4$, including the summed Dini route.
  [Proof](masullo/S_LOCAL_REFLECTED_BRANCH.md#weighted-integrability-fails-beyond-the-reflected-line)
- [x] Verify nonvanishing of the zeta and Mellin factors and of the
  projected pairing at the certified point. The logarithmic coefficient
  has order one. [Local coefficient](masullo/S_LOCAL_REFLECTED_BRANCH.md#exact-logarithmic-coefficient)
- [x] Isolate the conjugate pair and show that its signed contribution
  is unbounded along a subsequence in prime-size order.
  [Arithmetic contribution](masullo/S_LOCAL_REFLECTED_BRANCH.md#signed-contribution-in-prime-size-order)
- [x] Prove the exact logarithmic growth rate of the first conjugate
  pair and separate finite higher or rightward contributions.
  [Rate comparison](masullo/S_LOCAL_REFLECTED_BRANCH.md#exact-exponential-rate-and-separation)
- [x] Derive conditional full divergence under a stronger weighted
  remainder bound. Certify a distinct branch near ordinate 21.022039
  that rules out that bound for the actual remainder.
  [Conditional divergence](masullo/S_LOCAL_REFLECTED_BRANCH.md#conditional-divergence-from-a-weighted-remainder-bound) ·
  [Actual remainder](masullo/S_LOCAL_REFLECTED_BRANCH.md#a-distinct-branch-in-the-actual-remainder)
- [x] Determine the exact whole-line Euler-product supremum and
  prove a uniform Euler-logarithm bound through polynomial height.
  [Euler-product estimates](masullo/S_LOCAL_SPECTRAL_REMAINDER.md#euler-logarithm-on-moving-height-intervals)
- [x] Certify the zeta zero count in $|\Im s|\le20$ and deform
  the low remainder segment. Bound the far original-line tail and
  the horizontal connections and derive the finite cut-contour
  representation. [Actual remainder contour](masullo/S_LOCAL_SPECTRAL_REMAINDER.md#the-actual-low-contour)
- [x] Stop the contour at $3/4-1/(10\log X)$ on intervals
  without new leftward candidates. Bound their combined boundary
  contributions at rate $\exp(1/10)/19<c_0$ and account for the
  shared horizontal terms.
  [Regular interval estimate](masullo/S_LOCAL_SPECTRAL_REMAINDER.md#sum-of-the-regular-boundary-contributions)
- [x] Derive divergence along the aligned subsequence under the
  exclusion of zeta zeros in $1/2<\Re\rho<3/4$.
  [Conditional theorem](masullo/S_LOCAL_SPECTRAL_REMAINDER.md#conditional-divergence-and-the-exceptional-sum)
- [x] Keep the fixed dual term on the original line and deform
  only the numerator integral. This gives conditional divergence
  under the narrower zero exclusion $1/2<\Re\rho\le5/8$.
  [Numerator reduction](masullo/S_LOCAL_SPECTRAL_REMAINDER.md#reduce-the-moving-integral-to-the-numerator)
- [x] Bound the forcing pole order by one at $\Re s=5/8$.
  [Boundary proof](masullo/S_LOCAL_SPECTRAL_REMAINDER.md#forcing-poles-at-the-mellin-boundary)
- [x] Choose a stopped line separated from reflected candidates
  and restrict the exceptional sum to intervals where the actual
  scalar numerator fails to extend, with an error rate below $c_0$.
  [Refined exceptional sum](masullo/S_LOCAL_SPECTRAL_REMAINDER.md#retain-only-singularities-of-the-actual-numerator)
- [x] Classify the actual local scalar singularities and derive
  the Euler actions of poles, logarithms, and mixed terms.
  [Local classification](masullo/S_LOCAL_LEFTMOST_SINGULARITY.md#local-principal-part-and-logarithm) ·
  [Exact actions](masullo/S_LOCAL_LEFTMOST_SINGULARITY.md#exact-actions-of-the-localized-terms)
- [x] If the actual strip boundary has a singularity, prove
  the exact exponential rate and positive subsequence divergence.
  If every boundary point extends locally, prove a zero
  logarithmic rate on the infimum scale.
  [Attained case](masullo/S_LOCAL_LEFTMOST_SINGULARITY.md#dominance-when-a-boundary-singularity-exists) ·
  [Nonattained case](masullo/S_LOCAL_LEFTMOST_SINGULARITY.md#when-no-boundary-point-is-singular)
- [x] Select the attained boundary for the fixed numerator using the
  externally verified RH theorem as an analytic input. This yields
  positive subsequence divergence for the fixed scalar comparison in
  prime-size order. [Boundary at \(3/4\)](masullo/S_LOCAL_LEFTMOST_SINGULARITY.md#using-the-external-riemann-hypothesis)
- [ ] Compare the dual trace separately with the original global
  trace and with the local projected trace including the smooth gate.
  Identify which comparison, if any, contains the fixed scalar
  difference above. The printed restriction gives the Atlas Euler
  multiplier on the rational real-place core. The finite operator
  placement is specified only for Atlas, and the fixed test on p. 520
  requires inclusion of the place at 2 in $S$.
  [Comparison with the printed restriction](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#what-the-printed-restriction-determines)
- [x] Omit 2 from the Euler product with the fixed real-place numerator.
  Under the same RH input the growth rate is unchanged, with a newly
  selected phase-aligned subsequence.
  [Real-place calculation](masullo/S_LOCAL_LEFTMOST_SINGULARITY.md#omitting-2-with-the-fixed-real-place-numerator)
- [x] Compile the conditional real-place projected-kernel application
  on Colab under the upstream lock with the reduced import tree,
  and check the axiom lists.
- [ ] Replay the application with the full upstream import tree.
  The Windows import path has read errors and a monitored timeout.
  [Candidate and replay boundary](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#projected-kernel-at-the-real-place)
- [ ] Determine the scalar correction for the fixed real-place test if
  the identified comparison requires it.
  [First remaining obligation](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#first-remaining-obligation)
- [x] Identify the two-place literal orbit sum with the ambient trace for
  the compact-log spatial mask. [Two-place kernel](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#two-place-orbit-sum-with-a-compact-spatial-window)
- [x] Compute the two-place insertion and both mask errors on the core.
  Construct the compact-cutoff projected quotient diagonal and the
  centered finite-prime trace correction. The printed upper-only
  action has a range obstruction to the stated small-space factorization.
  [Transport and diagonal](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#transporting-the-two-place-cutoffs-and-diagonal)
- [x] Identify the full global projected rows on p. 520 and their
  centered two-place transport. Derive the two signed row pairings and
  show that outside-place input strata leave the normalized lifted
  compact diagonal unchanged.
  [Global diagonal](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#the-global-diagonal-on-p-520)
- [x] Extend both signed row terms continuously and identify the compact
  trace columns for the literal and projected local operators. Bound
  the absolute tail of the fixed comparison in terms of row seminorms.
  [Fixed columns](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#which-columns-enter-the-fixed-trace)
- [x] Reduce the literal compact comparison to the masked spectral
  complement and ambient orbit trace. Bound its period-four tail
  and obtain a first symmetric enclosure containing zero.
  [Direct comparison](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#direct-comparison-and-a-first-enclosure)
- [x] Certify the first Mellin pair, cross Gram entries at modes ±9
  and a direct local orbit enclosure. [Trial](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#a-spectral-trial-at-the-ninth-harmonic)
- [ ] Bound the remaining global modes more sharply. The first pair
  reduces the full width by 0.0165%. Keep the compressed trace separate.
- [ ] Relate the fixed comparison to the actual limiting diagonal.
  The commutator sum requires its own identity if used for this purpose.
  [Remaining row difference](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#transport-of-the-projected-row-on-centered-inputs)
- [ ] Establish trace-norm convergence for the two-place upper-only
  mask. Its literal diagonal is integrable and agrees with the limit
  of compact-window traces.

For an argument independent of RH, the boundary choice and the signed
tail in the nonattained case remain open.
[Remaining estimate](masullo/S_LOCAL_LEFTMOST_SINGULARITY.md#when-no-boundary-point-is-singular)

### Parallel Lean composition for exterior zeros

- [x] Replay the conditional application of Masullo's rational exterior-zero
  theorem in Colab with Lean 4.36.0. This check takes the Dirichlet premise as
  input. [Conditional replay](masullo/RH_PROOF_COMPOSITION_REPLAY.md)
- [x] Select the pinned compact edition and compare the source propositions,
  including the exception `(χ ≠ 1 ∨ s ≠ 1)`. [Source and lock](RESEARCH_PRINCIPLES.md#preferred-lean-source-for-proof-reuse)
- [x] Write the rational exterior-zero `HasSum … 0` target independently.
  Retain the norm section and its right-inverse property, the Bruhat
  compact-support test, vanishing on norm-one classes, and positive width.
  [Lean candidate](evidence/rational-exterior/ComposeCompactExteriorZeros.lean)
- [ ] Replay the compact declaration under its own Lean 4.35.0 pin and
  test the smallest needed import path under Masullo's 4.36.0 lock. Record
  the first import or type mismatch if one occurs. The current Colab
  runtime has 12.67 GB RAM and no verified import cache was found.
  [Compact replay plan](masullo/RH_PROOF_COMPOSITION_REPLAY.md#next-composition-with-the-compact-proof)
- [ ] Apply the actual proof of `LFunction_ne_zero_of_half_lt_re` from
  `New.grh` to discharge the Dirichlet premise and compile the independent
  target under one shared lock. Save the exact declaration, axiom output,
  source hashes, and replay command.

### Follow-up after the fixed-cutoff comparison

- [ ] If Step III permits $(L^2,L)$, seek a signed limit or uniform error
  bound for the projected lower-frequency contribution. In the unfolded
  model the upper and lower-frequency terms both tend to
  $C=-\log 2/(4\sqrt2)$, so the full band tends to zero. The polar correction
  for the weighted compression tends to zero on this schedule. The projected
  lower-frequency limit is open. [Trace split](masullo/S_LOCAL_TRACE_SPLIT.md)
- [ ] Compare the applicable geometric cutoff limit with the spectral trace
  only after establishing the operator correspondence and the required
  limit estimates. Record any remaining edge-zero obligations separately.

The first Fourier-pair norm-product bound is 65.23790 against a provisional
budget of 0.7551450173. The signed error remains undetermined. Use this record
when evaluating a new estimate. [First Fourier-pair bounds](masullo/S_LOCAL_FIRST_HARMONIC.md)

## Replay at Phase Transitions

Pin mathematical inputs and record the toolchain, replay command, and observed outcome. Keep kernel acceptance, archived Colab replay, and the current GitHub CI result attached to the claims each check covers. Record an unavailable import separately from a failed proof check.

| Record | Scope |
| --- | --- |
| [November 24 Colab replay](RESEARCH_LOG.md#november-24-2026-colab-replay) · [CI `45417852314`](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/actions/runs/45417852314) | Historical evidence for the second Landau case and auxiliary results. |
| [v0.3.0 notes](RELEASE_V0.3.0.md) · [CI `46115618904`](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/actions/runs/46115618904) | Research checkpoint `3803d50` archived in *After the Proof*. The separate conditional application replay used Colab and Lean 4.36.0. |
| [v0.3.1 release](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/releases/tag/v0.3.1) · [CI `46149032628`](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/actions/runs/46149032628) | Repository and documentation checkpoint `78a054b`. All six jobs passed, including Lean 4.33.1 with pinned Mathlib. |

See the [research log](RESEARCH_LOG.md) for the sequence of results and their original replay records.

## Longer-Term Connections

Navier–Stokes Research Workbench supplied arithmetic and verification code already used in Atlas. After the fixed-cutoff checkpoint, one candidate for a controlled transfer is a Lean check tying the saved MB-06 ratio enclosure to NSRW’s exact `mbRepairRatio` definition. That check would address a fixed scalar inequality. [MB-06 provenance and negative control](evidence/nsrw/README.md)
