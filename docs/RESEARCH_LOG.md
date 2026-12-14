# Riemann Evidence Atlas Research Log

[Archived software v0.5.0](https://doi.org/10.5281/zenodo.25177238) · [Companion note 1.0](mathematical-notes/cutoff-paths/proof-guide.md)

The post-release note proves a uniform profile estimate and shows why the limit fails to be uniform near equal growth. It uses the archived inputs and ships separately from the software ZIP. The weighted trace limit remains open.

This log records the order of the investigation, the scope of each result, and the obligations left at that point. The [roadmap](ROADMAP.md) gives current priorities.

## Research Sequence

1. **Connect the Landau calculation to a proof.** Local Lean connects the integral at $k=1$, decay rate $r=2$, and excluded window $[1/2,2]$ to the saved 256-bit interval. It uses the same close threshold. [Declarations and replay](LANDAU_SECOND_CASE.md#lean-proof-of-the-real-integral)
2. **Read the mathematics of a Lean declaration.** Locate the cosine zero theorem in `Formalism.VW.rh_of_right`. Distinguish the real-part condition on the cosine factor from the condition for applying the right-half-plane nonvanishing hypothesis. Local Lean checks the boundary example $s=2$. [Cosine factor analysis](RH_REFLECTION_COS.md)
3. **Compare a prime-2 local term in both sources.** Use the manuscript's principal-value definition and unit Haar measure to compute $-a\log 2$ for a local character of conductor exponent $a$. The manuscript's vanishing condition on norm-one classes makes the unit contribution zero. A full comparison with the Euler factor must match the test function, non-unit shells, and Mellin normalization. [Unit-shell analysis](masullo/P2_UNIT_SHELL.md)
4. **Check Masullo's biorthogonal norm bound.** Identify the common constant introduced after (10.3.1.18) and its role in Schatten convergence and lifts. Lean formalizes the gap-dependent lower bound and the positive separation a uniform bound would force. The results replayed on Windows and Colab. [Manuscript comparison and Lean results](masullo/BIORTHOGONAL_GAP.md)
5. **Verify the matrix for two nearby zeros.** Compute the matrix for two unit eigenvectors with inner product $e^{-\delta}$. Lean shows that its off-diagonal entry tends to zero under a multiplier difference bounded by $K\delta$ and diverges when the difference stays at 1. Proof and axiom records match on Windows and Colab. [Two-zero model and replay](masullo/TWO_ZERO_BLOCK.md)
6. **Check the change in decay order at fixed positive width.** Lean proves that the second moment is finite and positive and that the cosine integral's decrement is quadratic in the gap. The off-diagonal limit for a differentiable multiplier and the two counterexamples replayed on Windows and Colab. [Positive strip width](masullo/POSITIVE_STRIP_GRAM.md)
7. **Identify the second basis vector as two modes coalesce.** At fixed positive width, the divided difference converges to $ixv_t$ and the second Gram vector converges to $ixv_t/\sqrt{M_2}$ in weighted $L^2$. The multiplier derivative determines the Jordan term of the local matrix. Seven Lean declarations replayed on Windows and Colab. [Mode confluence and Jordan structure](masullo/MODE_CONFLUENCE.md)
8. **Compare the local model with the manuscript's Mellin action.** Lean verifies translation integral formulas for the base and derivative modes, differentiation of the multiplier, the weighted $L^2$ limit of the mode sequence, and bounds on individual translations. The formulas match the cited interior multiplicity condition and logarithmic moment coefficient. [Mellin multiplier and derivative modes](masullo/MELLIN_TRANSLATION.md)
9. **Apply the model to the idelic quotient's radial component.** Compare the manuscript's reciprocal weight and sign. Lean verifies the quotient norm, dual action, binomial translation of zero modes, and orthogonal compression. The density statement is an input to the analytic invariance argument for the fixed trivial character. [Idelic quotient and zero modes](masullo/ADELIC_QUOTIENT.md)
10. **Estimate the resolvent column sum.** Lean verifies summability of squared column norms using generator energy, the Laplace diagonal coefficient, and dyadic counts. The radial application uses the generator and basis construction. The idelic quotient application also requires the manuscript's density input. [Resolvent and Hilbert–Schmidt estimate](masullo/RESOLVENT_HILBERT_SCHMIDT.md)
11. **Derive the trace of a fixed-character radial model.** Pinned Lean on Windows and Colab verifies kernel differentiation, two-resolvent factorization, the rank-one expansion, and the absolutely summable Mellin diagonal. Standard operator theory gives the trace identity and trace norm convergence of orthogonal compressions. [Fixed-character trace](masullo/FIXED_CHARACTER_TRACE.md)
12. **Sum trace norms over all characters in the radial model.** Fourier decay on the compact Lie quotient and the Hecke zero count give trace norm summability. Three Lean theorems on coefficient cancellation and summability passed on Windows and Colab. The idelic quotient application retains the density input. [All-character trace](masullo/GLOBAL_CHARACTER_TRACE.md)
13. **Compare with the geometric trace.** Seven declarations for the fixed rational-field test replayed on Windows and Colab. The unfolded S-local Fourier integral gives the prime-2 contribution with a one-sided cutoff error bound. In the symmetric two-sided calculation, the quadratic schedule has limit zero and validated quadrature gives a positive limit for the balanced schedule. The difference persists for the specified smoothing of the bands. The weighted quotient kernel and diagonal trace formula remain open. [Geometric trace comparison](masullo/GEOMETRIC_TRACE_COMPARISON.md) · [Two-sided cutoff limits](masullo/S_LOCAL_BAND_LIMITS.md) · [Negative result register](masullo/NEGATIVE_RESULT_REGISTER.md)

14. **Construct the weighted S-local compression.** At fixed cutoffs in the trivial angular type the descended smooth frequency gate is bounded and the weighted compression has an integrable trace density. The next comparison concerns the two simultaneous-cutoff limits and the manuscript's Step III diagonal. [Weighted S-local quotient](masullo/S_LOCAL_WEIGHTED_QUOTIENT.md)
15. **Separate the lower frequency and polar terms.** One origin condition survives weighted closure. Its rank-one contribution tends to zero on the quadratic schedule, and the low frequency gate has zero limiting polar contribution on both schedules. The balanced upper polar scalar, the unpolarized moving-window limits, and the Step III comparison remain open. [Trace split and moving-window estimates](masullo/S_LOCAL_TRACE_SPLIT.md)
16. **Measure basis and quadrature sensitivity of the lower trace.** At $L=4$ the order of the two finite schedule values reverses between 64 and 128 cells across three integration settings. The added modes contribute mainly in the outer spatial strip of the quadratic window. The exact Galerkin compressions converge at fixed cutoffs. An error enclosure at the tested basis sizes and a uniform estimate as the window grows remain open. [Lower trace diagnostic](masullo/S_LOCAL_LOW_GALERKIN.md)
17. **Bound the full projection using exterior frequencies.** Explicit orthogonal test vectors give certified upper bounds on four constant outgoing row norms at $L=4$. A joint trial residual separates the missing basis from the outside-space error. The remaining nuclear rows and the trace error bound are open. [Projection bounds](masullo/S_LOCAL_PROJECTION_BOUNDS.md)
18. **Enclose the weighted Gram matrices for the exterior trials.** Arb integration, positive semidefinite tail bounds, and interval solves improve all four outgoing projection estimates. The gain brackets show that tighter integration alone has little room to improve the two outer-row bounds for these packet spans. The joint primal and dual residual and full trace error remain open. [Weighted Gram bounds](masullo/S_LOCAL_DUAL_GRAM.md)
19. **Bound the missing 128-cell components of four outgoing rows.** Fixed dyadic trial coefficients and scalar Arb integrals give four lower bounds on the finite projection. Combined with the weighted Gram results, they bound the four omitted-basis squared norms. The two-place outer row still has a substantial dyadic tail allowance. The other rows, Fourier tail, and trace ordering remain open. [Primal projection bounds](masullo/S_LOCAL_PRIMAL_RESIDUAL.md)
20. **Bound the first Fourier term of the trace approximation error.** The flat low-gate projection bounds the four constant incoming vectors. An in-band trial gives a positive finite-projection lower bound for each. The sum of the four constant rank-one error bounds is below 0.4503 for the period-two expansion. The nonconstant terms, Fourier tail, and trace ordering remain open. [Constant incoming rows](masullo/S_LOCAL_CONSTANT_TERM.md)
21. **Check the first conjugate Fourier pair against the error budget.** The coefficient magnitude is between 2.02129 and 2.02253. Certified incoming and outgoing residual bounds give a norm-product sum of at most 65.23790, above the remaining budget of 0.7551450173. The Arb report is byte-identical on Windows and Colab. On both hosts, Lean checks the signed polarization, nested projection lower bound, and exact budget arithmetic. The signed mixed-projection values and full trace ordering remain open. [First Fourier pair](masullo/S_LOCAL_FIRST_HARMONIC.md)
22. **Test the exterior-zero implication using the archived Dirichlet theorem.** Colab Lean checks that open-strip membership and zero transfer into Alpöge's Dirichlet statement imply an empty exterior index and a zero sum. The upstream source gives a strict-strip argument for the completed divisor. This first bridge takes the completed-Hecke-to-Dirichlet zero transfer as an assumption. The next entry uses the upstream implementation of that transfer. The weighted quotient and joint trace limit have their own analytic obligations. [Dirichlet exterior-zero bridge](masullo/RH_EXTERIOR_ZERO_BRIDGE.md)
23. **Apply the verified rational exterior-zero theorem to the archived premise.** The fixed Masullo source compiled under Lean 4.36.0 and its axiom audit passed. The archived GRH premise matched definitionally in both toolchains, and the 4.36.0 conditional application replayed with the original test-function and strip-width assumptions. Direct use of Alpöge's proof remains AMBER at the shared-environment import closure. [Composition and reproducibility record](masullo/RH_PROOF_COMPOSITION_REPLAY.md)

## December 4, 2026 Step III Fixed-Cutoff Comparison

For the fixed rational test, the printed operator order matches the Atlas
core action before output projection. An even band-limited input at the
real place shows that the spatially cut output can leave the weighted
Paley-Wiener level. The comparison now hinges on whether the orbit diagonal
in (12.4.1.11) implements the weighted compression through the source's
nuclear factorization or requires a correction.

The literal real-place orbit sum of the displayed Step II kernel equals the
weighted ambient trace for the two fixed spatial masks. The complementary
operator is nonzero. Its scalar trace, the correspondence with the source's
nuclear reduction, and the two-place orbit-sum identity remain open.
[Real-place trace and complementary block](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#the-real-place-orbital-diagonal)

The real-place orbit terms of the displayed Step II kernel have opposite
signs near zero with the upper-only mask. This excludes a term-by-term
identification with the nonnegative indentation lift of the same quotient
diagonal. At two places, explicit unit-shell averaging and the
factorization of the radial frequency gate prove that the literal orbit
sum equals the ambient trace for the compact-log control. Both are
analytic results. The summed nuclear transfer, scalar correction, and
two-place upper-only case remain open.
[Lift and two-place comparison](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#the-lift-required-by-the-nuclear-trace-reduction)

The real-place theta image in the p. 515 factorization consists of
functions flat at the origin in the radius chart. An input at the
fixed Paley-Wiener level gives an output with nonzero second derivative
under the literal upper-only action, excluding that direct factorization.
Lean 4.33.1 replayed the exact rational factor and the conditional range
implication. The analytic argument supplies the nonzero derivative and
the source-space identification.
[Range obstruction and Lean scope](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#an-output-outside-the-stated-factorization-space)

The pinned PDF confirms the witness against the original support and
origin conditions on p. 355. Pages 457 and 489 describe a global
condensation with two projection legs. Pages 515–517 give the local
upper-only product. Section 12.3 does not specify a map between them.
A Fourier nuclear expansion through the real-place polar-free theta
space works for the compact-log control. The same expansion through
even Schwartz functions gives both upper-only trace series, with the
Atlas projection acting in the input functionals. These additions are
analytic and leave the source quotient identification open.
[Operator trace and factorization](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#where-the-source-specifies-the-truncation)

The public Masullo formalization has a merged Lean theorem for the
real-place obstruction with a nonnegative test and a separate
theorem for the kernel of a fixed-level compression. The Atlas check
specializes the obstruction to the signed test with two vanishing
Mellin moments. The projected-kernel theorem supplies a candidate
for reuse when the comparison identifies the compression. This pass
replayed the two existing local Lean declarations and ran the Python
baseline with 51 passing tests and ten matching numerical cases.
[Formalization correspondence](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#related-results-in-the-masullo-formalization)

The compact-proof Colab preflight found 12.67 GB of RAM. The audit page
and upstream repository yielded no verified import cache. A source
import scan reached 794 local compact modules from the entry point.
Atlas did not start the full source build on that runtime.
[Replay scope](masullo/RH_PROOF_COMPOSITION_REPLAY.md#next-composition-with-the-compact-proof)

The fixed signed test preserves the real-place and two-place levels
before spatial cutoff. The Mellin moments restore the origin
conditions after the frequency gate, and positive log support lowers
the bandwidth. On the global side convolution preserves the closed
theta space containing the Paley–Wiener input, so the geometric
projection can be dropped. With the respective input projections
retained, trace cyclicity permits the left compression by that same
input projection. The real-place Atlas model meets the analytic
hypotheses of the public projected-kernel theorem.
[Level preservation and trace reduction](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#level-preservation-before-the-spatial-cutoff)

The real-place degeneration in §11.3 removes Euler factors from
the rational theta sum. It converges locally uniformly. Its
uncut weighted Hilbert norms diverge on a fixed-level witness
because all finite stages vanish at a continuous zeta-zero Mellin
functional while the local limit has nonzero value there. A compact-log
mask restores convergence on individual test vectors. The trace
transfer after cutoff remains open. These are analytic results.
[Euler-factor degeneration](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#where-the-euler-factor-degeneration-converges)

For the fixed real compact-log mask, a common nuclear expansion
gives the global and local pairings with their actual right
projections. The separate smooth frequency-gate error is
$O(\sqrt{\varepsilon})$ in trace norm for transition width
$\varepsilon$ at fixed cutoffs. The safe
inverse-zeta contour transports each smooth annular row as a bounded
functional, with summable norms. For centered source columns, an
annular observation reduces prime removal to finitely many integers
and one explicit polar term. This gives termwise convergence,
uniform tails and a trace-norm error of order
$\prod_{p\in E}(1-1/p)$ with the local input projection retained.
The actual global input projection is still present in the true
row pairing. In an orthonormal basis built from genuine global PW
core vectors, each finite head of the pre-cutoff Euler family
converges to the diagonal of the trace-class dual-row operator.
A block of primes at a moving radius forces each nonzero compact
global row's norm to grow at least as
$X^{1/2-\alpha}/(1+\log X)^2$ along suitable finite prime supersets.
Hence the unpaired row norm cannot furnish a uniform tail estimate
on all inputs. This leaves the actual paired diagonal tail open.
A critical-line Mellin representative gives a fixed rank-one test
on which output-only Euler removal from that global
projection and the local operator differ. The unobserved signed
trace identity remains open.
[Projected trace transfer](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#projected-trace-transfer-at-a-fixed-compact-cutoff)

Mellin inversion now expresses the two signed projected pairings and
the pre-cutoff Euler trace using scalar amplitudes with the actual
input projections. A fixed-contour prime-block argument makes the
absolute integral unbounded along a nested exhaustive schedule if
the global amplitude is nonzero. For the identity input projection,
the same test has nonzero amplitude but an exactly constant signed
trace once 2 is included. Global amplitude nonvanishing, signed
Euler convergence, and the two trace comparisons remain open.
[Scalar Mellin representation and control](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#scalar-mellin-representation-of-the-projected-traces)

The global weighted closure preserves Mellin vanishing to the full
multiplicity of each zeta zero in the open weight strip. Dividing
the amplitude by zeta gives a holomorphic quotient with rapid decay
on interior strips. Moving to a vertical line and applying partial
summation gives a signed integral against the compensated count
of integers with no prime factor in the finite cutoff set. The
contribution up to the smaller of half the least omitted prime and
the inverse cutoff density tends to zero. The moving tail and
both comparisons of the dual trace remain open. These are analytic
results.
[Zero cancellation and counting formula](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#removing-zeta-zeros-from-the-global-amplitude)

The positive-ray projected-kernel application was attempted with
pinned Lean 4.36.0, Mathlib, and the archived Masullo CI module
tree. The direct and reduced-import attempts stopped reading
compiled dependencies before elaborating the application. A
monitored Windows retry timed out after 240 seconds with no Lean
output and a peak of 4.26 GiB of process private memory. This run
records memory pressure without establishing a memory leak.
Colab rebuilt 37 upstream modules with one broad import removed
and the upstream projected-kernel proof body unchanged. It reached
an Atlas type mismatch at `hilbertTrace`. An explicit equality
of the nuclear-operator subtypes resolved the mismatch. The patched
application exited 0, and both declarations reported `propext`,
`Classical.choice`, and `Quot.sound`. The full upstream import
and native replay of the patch are still open.
[Candidate source and execution record](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#projected-kernel-at-the-real-place)

## December 5, 2026 Projected Fourier Profiles

Poisson summation and finite Möbius inversion recover the additive
Fourier profiles of the actual weighted global PW columns. The
fixed polar moment removes the constant subtraction in the inverse
source, and Fourier inversion makes constant origin terms cancel
in the positive-tail formula. Frequencies above $e^{-(1-\varepsilon)x}$
contribute arbitrary exponential decay as $x\to+\infty$. This leaves
the behavior of the recovered profiles near zero. A conditional
finite-power expansion identifies all exponential coefficients and
the limiting signed error $-\sum_j a_j$. Positive translations also
show that the full closed level contains profiles unbounded near
zero, so an origin bound for the specific compact columns needs more
than range membership. The actual origin expansion
and the three trace comparisons remain open. The proof uses the
fixed real-place comparison and no RH assumption.
[Recovered profiles and conditional coefficients](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#recovering-the-low-frequencies-of-the-actual-global-columns)

The compact generator columns are orthogonal after projection
to a common narrower global PW level. Their shifted core probe
pairings give a meromorphic continuation of the differential
expression $(1+\partial_s^2)\mathcal M G$ with candidate poles
at reflected zeta zeros. The actual trace quotient continues
along the real axis through $s=1$, where it vanishes. This
excludes the real exponentials in the specified finite expansion
with integrable remainder. The Dini sufficient condition and the
conditional single-column coefficient formula are explicit, but
the actual origin estimate and any full vertical contour shift
remain open. [Projected continuation and origin estimates](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#narrower-level-orthogonality-and-the-projected-mellin-transform)

At a simple reflected zero the Mellin ODE gives the full sine
times logarithm coefficient. The nuclear column identity reduces
its monodromy to one projected mask input. An explicit supported
probe represents the residue functional, and Fourier uniqueness
makes cancellation equivalent to zero overlap of its actual
global projection with the fixed mask. Simple reflected points
inside the original Mellin domain already have zero residue.
For the other points the overlap remains open. A variation-of-constants
formula handles the monodromy for higher multiplicities, with
single-valued poles requiring a separate check.
[Monodromy and mask overlap](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#monodromy-at-a-reflected-zeta-zero)

One-sided smoothing of the recovered Fourier profile, truncation
away from zero, and a polar integral correction prove the exact
support characterization of smaller global PW levels. At the fixed
mask endpoint the simple-zero monodromy vanishes exactly when the
probe energy in $V_4\ominus V_{1/4}$ is zero. Normalized probes
differ by a vector of the smaller level, so the normalized energy
is probe independent. Its value outside the original Mellin domain
remains open. These are analytic results.
[Exact support and projection energy](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#exact-support-of-the-closed-global-pw-levels)

Hardy endpoint signs and a nonvanishing zeta derivative certify
one simple critical-line zero near ordinate 14.134725. A truncated
Mellin evaluation bounds the narrow distance from below. The
wide distance is bounded above using fixed rational tent profiles
with controlled smooth approximation. Arb verifies a normalized
energy lower bound above 1.24 on 15,225 panels and above 1.41
on 40,602 panels at higher precision and a larger cutoff. This
certifies nonzero logarithmic monodromy for the actual fixed-mask
global PW comparison at the reflected point. It leaves the signed
Euler limit and the two dual-trace comparisons open.
[Projection energy proof and replay](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#a-certified-positive-projection-energy)

## December 6, 2026 Reflected Logarithmic Branch

The certified monodromy excludes weighted absolute integrability
for both $B_g$ and $F_g$ at exponents above $1/4$, including the
summed Dini approach. Arb checks the zeta and fixed Mellin factors
at the reflected point. A second primal trial and a Mellin
annihilator give an upper bound below $-0.041$ on the real part
of the raw projected pairing. The logarithmic coefficient
therefore has a simple zero. The separate 160-bit projection-energy
receipt preserves the lower bound above $1.41$.

The exact local Cauchy transform gives the conjugate pair's
oscillatory terms at scale $e^{-x/4}x^{-2}$. Their signed counting
contribution is unbounded along a subsequence in prime-size order.
The remaining tail's contribution to $T_E\to T_D$ and the two
dual-trace identities are open. The conditional Lean application
and Compact GRH statuses are unchanged.
[Proof and replay](masullo/S_LOCAL_REFLECTED_BRANCH.md)

Shrinking phase windows give the first pair's exact positive
subsequence rate $|1-s_0|^{-1}$ on the scale $X^{1/4}/\log X$.
A finite collection of higher branches on the same line, or
branches strictly to its right in the strip, cannot match it.
The counting identity gives conditional full divergence if the
actual remainder is integrable with a weight exponent above $1/4$.
A distinct simple zero near ordinate 21.022039 has normalized
projection energy above 0.75 in the same model. Its surviving
branch excludes that weighted hypothesis after subtracting the
first pair, and its localized contribution has a strictly
smaller rate. Signed cancellation in the remaining actual
tail is open.
[Rate and actual remainder](masullo/S_LOCAL_REFLECTED_BRANCH.md#exact-exponential-rate-and-separation)

Kronecker approximation gives the exact whole-line Euler-product
supremum, with rate 4 on the same scale. The quantitative prime
number theorem gives a smaller uniform envelope through a
subexponential height. The truncated von Mangoldt formula and the
Vinogradov–Korobov region extend it to $|\Im s|\le X^\kappa$ for
every fixed $\kappa<1$. Arb winding counts exactly two zeta
zeros in $[-1,2]\times[-20,20]$. This closes the low finite
deformation for the actual remainder. Gevrey decay controls the
far original-line tail and the good horizontal connections of a
moving rectangle. Its actual right-edge and singular pieces have
a finite contour representation. Their combined estimate, including
possible contributions left of $\Re s=3/4$, is open.
[Proof and zero-count replay](masullo/S_LOCAL_SPECTRAL_REMAINDER.md)

Stopping at $3/4-1/(10\log X)$ controls the combined contribution
of the height intervals with no new leftward candidates. The
maximum-modulus bound on the whole forcing rectangle handles
removable points in the original Mellin strip. Oriented horizontal
integrals telescope and leave an exact signed exceptional sum
plus an error of rate $\exp(1/10)/19<c_0$. Under zero exclusion
in $1/2<\Re\rho<3/4$, the exceptional sum is empty and the
fixed Atlas trace error diverges along the aligned subsequence.
The actual exceptional sum and all three unconditional trace
obligations remain open. [Proof](masullo/S_LOCAL_SPECTRAL_REMAINDER.md#stopping-short-of-the-reflected-line)

Splitting off the fixed dual term leaves an Euler-weighted
numerator integral. The conditional exclusion range shrinks to
$1/2<\Re\rho\le5/8$. A weighted Cauchy–Schwarz estimate
bounds the order of any forcing pole on the original boundary
$\Re s=5/8$ by one. Moving the stop line slightly within the
available rate gap avoids near hits at removable candidates.
Solving the row equation along good boundaries lets the exact
remainder reduce to intervals where the actual scalar numerator
fails to extend, together with the fixed dual term and a
smaller-rate error. The signed sum over those intervals remains
open.
[Numerator reduction](masullo/S_LOCAL_SPECTRAL_REMAINDER.md#reduce-the-moving-integral-to-the-numerator) ·
[Refined exceptional sum](masullo/S_LOCAL_SPECTRAL_REMAINDER.md#retain-only-singularities-of-the-actual-numerator)

## December 9, 2026 Publication Checkpoint and Boundary Selection

Atlas v0.4.1, Paper 01 v1.2.1 and Paper 02 v1.0.1 have separate public
records. The Paper 02 revision describes the same two archived Lean
applications. [Publication checklist](ROADMAP.md#phase-1-publication-checkpoint)

The external Riemann hypothesis supplies a zero-free strip for the
reflected Mellin forcing. Normal convergence extends the actual scalar
numerator to $\Re s<3/4$ within the continuation range. The certified
branch on $\Re s=3/4$ then attains the boundary. The existing contour
estimate gives a positively divergent subsequence for the fixed
prime-ordered scalar difference under this input. The next comparison
is to identify the global and local dual-trace relations separately.
[Argument and scope](masullo/S_LOCAL_LEFTMOST_SINGULARITY.md#using-the-external-riemann-hypothesis)

## December 11, 2026 Two-Place Cutoffs and Diagonal

For $S=\{\infty,2\}$ the insertion of finite ball factors becomes
the odd-dilation sum on source profiles. Its centered form transports
the spatial mask and the reflected Fourier mask with two explicit
commutators. A fixed core input shows the combined observed defect
does not vanish after the finite Euler exhaustion. At the compact
cutoff the projected operator factors through the manuscript's small
theta image and its quotient diagonal has an indentation lift. The
literal orbit integral differs from the projected trace by the
complementary block. With the local masks retained, the centered
finite-prime comparison has an exact rank-one correction. The
printed upper-only action fails the small-space range condition on
a two-place PW core input. The global smoothed diagonal still
requires the actual lifted rows and their signed comparison.
[Proof](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#transporting-the-two-place-cutoffs-and-diagonal)

Omitting 2 in the prime product preserves the RH-based growth rate
and positive subsequence divergence with the fixed real-place
numerator and a newly selected phase alignment.
[Proof](masullo/S_LOCAL_LEFTMOST_SINGULARITY.md#omitting-2-with-the-fixed-real-place-numerator)

## December 13, 2026 Global Rows and the Two-Place Lift

The uncondensed global kernel invoked on p. 520 uses the full
geometric projection on its input row. The compact spatially
localized lift has absolute trace pairings. A centered two-place
insertion belongs to the range of the full projection by repairing
the two origin conditions in the weighted closure. Odd Poisson
summation gives an explicit transported row. The two mask
commutators' intermediate pairings cancel, leaving a signed
difference with the projection still on the masked input. A Mellin
evaluation at an interior zeta zero detects that the reflected mask
can send a centered source profile outside the full geometric range.

For the positive rational norm section with finite unit coordinates,
the smoothed global lift has only the identity orbit term.
Restricting the input at any finite collection of outside places
leaves its compact diagonal unchanged. Localizing the projected row
before applying the odd-mesh formula gives continuous extensions of
both signed terms. The fixed trace series compares $G u_n$ with
$K_q R u_n$ and has a summable tail. Substituting the same columns
into the commutator pairings introduces an extra convolution.
Identification with the limiting comparison remains open.
The exact-rational two-place check now has a reproducible
2,240-case receipt, and CI is configured to compile the four active
Lean modules and compare their axiom reports. Windows replay through
the CI driver timed out before completing the selected modules.
Python 3.10.22 and 3.14.10 each passed all 52 regression tests.
[Derivation and replay](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#the-global-diagonal-on-p-520)

## December 13, 2026 Direct Ambient Comparison

The unfiltered compact kernel has zero diagonal. The direct difference
therefore uses the negative masked spectral trace and the negative
local orbit integral. The latter admits a flat-space positive
contraction estimate. A 106-bit Arb replay gives a coarse interval
of $[-22966,22966]$ at the fixed two-place cutoff. A period-four
expansion bounds the absolute tail beyond index 1024 by 759. The
finite Hermitian reduction still needs certified global Gram data.
The sign and passage to the manuscript's limiting path remain open.
[Proof and replay](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#direct-comparison-and-a-first-enclosure)

## December 14, 2026 Spectral trial and local orbit

The pre-release calculation conjugated the coefficient in the real block.
For c = i, phases π/2 and 0, the kernel must give −2. The replay now
checks both orders and regenerates all three enclosures.

The first certified critical-line zero and its conjugate bound the
spectral contribution of modes ±9 between 1.896243 and 2.943187.
The two real directions reduce the width for this pair by 70.74%.
With the other estimates held fixed, the full width decreases by
0.0165%. The local orbit estimate and sharper column norms account
for most of the improvement over the original symmetric bound.
The fixed direct interval still includes zero.
[Derivation and receipts](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#a-spectral-trial-at-the-ninth-harmonic)

## December 7, 2026 Leftmost Scalar Singularity

The reflected Mellin ODE gives a normally convergent scalar
decomposition into a holomorphic part, a finite principal part,
and a holomorphic logarithmic coefficient. The finite divisor
sum turns a localized pole into an Euler-product derivative.
At an attained left boundary the pair of smallest absolute
height forces positive subsequence divergence, with logarithmic
rate $|1-s_*|^{-1}$ on $X^{1-\Re s_*}/\log X$. The proof
subtracts the finite low-window germs and stops the high contour
short of that boundary. If the boundary is locally regular at
every height, the logarithmic rate is zero on the infimum
scale. The actual case and all three unconditional trace
questions remain open.
[Proof](masullo/S_LOCAL_LEFTMOST_SINGULARITY.md)

## December 3, 2026 Proof Source Decision

The compact edition at `72fead102f663d5c7a407964a13dc0cf9d977207` became the
preferred source for new RH and Dirichlet-GRH proof reuse. Comparison of the
fixed sources found that its Dirichlet nonvanishing statement matches the
premise of Masullo's rational exterior-zero theorem, including the exceptional
point. Shared-environment proof composition remains open. The original
development remains the reference for tracing the original arguments and
dependencies. [Research principles](RESEARCH_PRINCIPLES.md#preferred-lean-source-for-proof-reuse) ·
[Next composition](masullo/RH_PROOF_COMPOSITION_REPLAY.md#next-composition-with-the-compact-proof)

## November 24, 2026 Colab Replay

On 2026-11-24, Colab Linux replayed four second Landau theorems and four RH reflection cosine theorems with Lean 4.33.1 and Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`. Axiom records matched Windows. Python 3.13.18 passed 51 regression tests, and five prime-2 unit-shell inputs at eight truncation depths matched the Windows results.

The run bundled files selected from the working tree based on `5cea957` with comparison logs. The input ZIP SHA-256 is `686a2f54843f2b9f9fd33e9d72dd1f9ac387f3a928ca7adc5ef7ebe8cda54537`. [Original Landau receipt](landau-second-case-colab-replay.json) · [Colab replay procedure](LEAN_MATCH_AND_COLAB.md)
