# Uniform estimates for the spectral remainder

The model, ordering of primes, and first two localized conjugate pairs are
fixed in the [reflected-branch comparison](S_LOCAL_REFLECTED_BRANCH.md).
Write $L=\log X$, $A_X=X^{1/4}/L$, $a=3/5$, and
$c_0=|1-(3/4-i\gamma_0)|^{-1}\approx0.07073669$. The finite zero
count is an Arb certificate. The Euler-product and contour estimates
are analytic. The divergence corollary states its zero-exclusion
hypothesis separately.

## The whole vertical line

For $\sigma>0$, the triangle inequality gives
$|p_X(\sigma+it)|\le\prod_{p\le X}(1+p^{-\sigma})$.
The numbers $\log p$ for $p\le X$ are linearly independent
over $\mathbb Q$, by clearing denominators, exponentiating, and using
unique prime factorization. The continuous Kronecker flow
$t\mapsto(t\log p\bmod 2\pi)_{p\le X}$ is therefore dense in the
finite torus. Taking its coordinates arbitrarily close to $\pi$ gives
the reverse bound on the supremum. Thus
$$
\sup_{t\in\mathbb R}|p_X(\sigma+it)|=\prod_{p\le X}(1+p^{-\sigma}).
$$
At $\sigma=3/4$ the logarithm of the right side is
$\sum_{p\le X}p^{-3/4}+O(1)=(4+o(1))A_X$, by partial summation
with the prime number theorem. This identity has no height restriction.
[Kronecker approximation](https://doi.org/10.1016/j.indag.2016.02.002) ·
[Prime number theorem](https://dlmf.nist.gov/27.2.E3)

## Euler logarithm on moving height intervals

Use the logarithm defined by the convergent power series of each
factor $1-p^{-s}$. On any fixed $a\le\sigma=\Re s\le b<1$,
$$
\log p_X(s)=-\sum_{p\le X}p^{-s}+O(1)
$$
uniformly in the imaginary part, since $2a>1$.

For the classical moving window let $Y=X^\theta$ with fixed
$0<\theta<1$. The primes up to $Y$ cost
$O(Y^{1-\sigma}/\log Y)$. With
$\pi(u)=\operatorname{Li}(u)+O(u e^{-c\sqrt{\log u}})$, partial
summation on $(Y,X]$ gives the main integral
$\int_Y^X u^{-s}\,du/\log u$. The boundary and integral
errors together are
$O_b((1+|s|)X^{1-\sigma}e^{-c\sqrt{\theta L}})$.
For $|\Im s|\le H_X=\exp(d\sqrt L)$, take $0<d<c\sqrt\theta$.
The error is then $o(X^{1-\sigma}/L)$ uniformly. Integration by
parts gives the upper endpoint $X^{1-s}/((1-s)L)$ and an error
$O_b(X^{1-\sigma}/(|1-s|L^2)+Y^{1-\sigma}/(|1-s|\log Y))$.
Here $|1-s|\ge1-b$. This proves the moving-height estimate
$$
\log p_X(s)=-\frac{X^{1-s}}{(1-s)L}
             +o(X^{1-\sigma}/L).
$$
In particular the error is $o(A_X)$ on $3/4\le\sigma\le b$.
[Quantitative prime number theorem](https://encyclopediaofmath.org/wiki/De_la_Vall%C3%A9e-Poussin_theorem)

### Extension to polynomial height

The estimate in fact holds uniformly for $|\Im s|\le X^\kappa$ for
each fixed $0<\kappa<1$. This uses the truncated von Mangoldt
formula and the Vinogradov–Korobov zero-free region. Take
$\kappa<\theta<1$ and a truncation height $U\asymp X^2$ in its
usual admissible range. For $Y\le u\le X$, the explicit
formula is
$$
\psi(u)=u-\sum_{|\Im\rho|<U}\frac{u^\rho}{\rho}
    +O(uL^2/U+L).
$$
The constant and the trivial-zero term are included in the error.
Using $\psi$ in place of its half-weighted endpoint version costs
$O(\log u)$. Integrate against $w(u)=u^{-s}/\log u$ on $(Y,X]$.
Partial summation of the error costs
$O_b((1+|s|)L^{C}(X^{1-\sigma}/U+Y^{-\sigma}))$
for a fixed $C$. The exponents $\kappa<\theta<1$ make this
$o(X^{1-\sigma}/L)$, uniformly for $\sigma\in[a,b]$. Removing
prime powers of exponent at least two costs $O(1)$ since
$2a>1$. The main integral is the same as above.

A zero $\rho=\beta+i\gamma$ contributes
$\int_{\theta L}^L e^{(\rho-s)v}\,dv/v$. For $|\gamma-\Im s|\le1$
use the absolute value. Otherwise integrate once in the
oscillation $e^{i(\gamma-\Im s)v}$. The endpoint terms and the
variation of $e^{(\beta-\sigma)v}/v$ are at most a constant
times $\max(X^{\beta-\sigma},Y^{\beta-\sigma})$. In both
cases the bound is
$$
\frac{O_b(\max(X^{\beta-\sigma},Y^{\beta-\sigma}))}
     {1+|\gamma-\Im s|}.
$$
Every zero in the sum has $\beta\le
1-c_1 L^{-2/3}(\log L)^{-1/3}$ for all large $X$. This follows
from the zero-free region at heights up to $U$ and the strict
separation from $\Re s=1$ for the finitely many bounded-height
zeros. When $\beta<\sigma$ the numerator is at most one.
Otherwise it is at most
$X^{1-\sigma}\exp(-c_1 L^{1/3}(\log L)^{-1/3})$.
The number of zeros per unit height interval is $O(\log(2+U))$,
counted with multiplicity. The sum of the denominators' reciprocals
is $O(\log^2(2+U))$, by grouping around $\Im s$ into unit intervals.
The resulting zero sum is $o(X^{1-\sigma}/L)$ uniformly.
[Truncated von Mangoldt formula](https://wiki.math.ntnu.no/_media/ma3001/2014v/analytisktallteori/vonmangoldt.pdf) ·
[Vinogradov–Korobov region](https://arxiv.org/abs/1910.08205) ·
[Zero count per unit interval](https://arxiv.org/abs/2107.06506)

On $\sigma\ge3/4$ this proves
$|p_X(s)|\le\exp((1/T+o(1))A_X)$ throughout
$T\le|\Im s|\le X^\kappa$, for fixed $T>0$ and $\sigma\le b$.
It also gives $\exp(o(A_X))$ throughout
$H_X\le|\Im s|\le X^\kappa$.
The logarithmic scale further left is $X^{1-\sigma}/L$.

## The actual low contour

The [zero count](s-local-zeta-window.json) uses an
argument-principle winding of $(s-1)\zeta(s)$ on the rectangle
$[-1,2]\times[-20,20]$. The pole at one is removable with value
one. On each accepted interval the image lies in one open
coordinate half-plane. Consequently the change of argument
equals the principal argument of the endpoint quotient.
Arb encloses the total winding in $(3/2,5/2)$. There are two
zeros counted with multiplicity, and the already certified
simple pair $\rho_0,\bar\rho_0$ lies in the rectangle.
This excludes every other zero in the low window, including
off-line candidates there.
[Meromorphic continuation and pole](https://dlmf.nist.gov/25.2)

For the actual remainder, it is convenient to smooth each local
time term at zero. Let $\vartheta(x)$ be the fixed smooth
transition $\operatorname{smoothTransition}(x-1)$. Multiply each
$B_{s_j}(x)$ by $\vartheta(x)$ and extend it by zero to negative
$x$. This changes the positive tail by a function supported
in $[0,2]$. For all $X>e^2$ its contribution to the counting
integral changes by $O(\beta_{E_X})$, since
$R_{E_X}(u)=-\beta_{E_X}u$ on $1\le u\le e^2$.
Its transform changes by an entire function. Let $\Xi(s)$ be
$\Psi_g(s)$ minus the two resulting conjugate-pair transforms.
On the original line the actual error after subtracting the two
localized counting terms is the integral of
$(p_X(s)\zeta(s)-1)\Xi(s)$, up to $O(\beta_{E_X})$.
The equality follows from the original counting identity and
Fourier inversion, with the compact time correction just estimated.

Take $b>3/4$ sufficiently close to $3/4$. In the low rectangle
$a\le\Re s\le b$, $|\Im s|\le20$, the only reflected
candidate points are $s_0,\bar s_0$. They are simple, and the
entire local logarithmic coefficients are removed in $\Xi$.
Choose $b-3/4$ smaller than the first cutoffs' unit-plateau
widths in the local disks. This puts the entire pieces of those
cuts inside the rectangle in the region where the Cauchy
subtraction matches the logarithmic coefficient. The second
pair's transforms are holomorphic in this rectangle. The
denominator zeros lie at $\rho_0,\bar\rho_0$ and are removable
on the original strip, and the pole at one is outside the
rectangle. Continuing the projected ODE on the slit rectangle
and removing the two local cuts yields a holomorphic $\Xi$
on a neighborhood of the low rectangle, with the branch
chosen by the original line.

For each large $X$, take $h_X\in[19,20]$ with $h_X L\in2\pi\mathbb Z$.
Uniformly for $\sigma\in[a,b]$ the fixed-height Euler estimate gives
$$
\Re\log p_X(\sigma\pm i h_X)
=-\frac{1-\sigma}{(1-\sigma)^2+h_X^2}\frac{X^{1-\sigma}}{L}
 +o(X^{1-\sigma}/L).
$$
The coefficient is bounded away from zero in modulus, so
the horizontal factors tend uniformly to zero. Deform the
segment of the actual remainder from $a$ to $b$ at these heights.
The horizontal integrals are $O(1)$, including the $-1$ term.
On the right edge $b>3/4$, the triangle bound on the Euler product
gives $\exp(O(X^{1-b}/L))=\exp(o(A_X))$. Thus the contribution
from $|\Im s|\le h_X$ to the original remainder integral is
$\exp(o(A_X))$. This uses a finite deformation of the actual
operator amplitude.

## Large heights of the actual contour

On each closed interior substrip,
$|M_k(s-1/2)|\le C\exp(-c\sqrt{|\Im s|})$. Here is the
derivative bound underlying the estimate. For the
$e^{-1/x}$ smooth glue and its compositions with the fixed
polynomial test, take a complex disk of radius proportional to
the positive value of the argument. On that disk
$\Re(1/z)$ for the composed argument is bounded below by a
constant divided by the positive value at the center.
Cauchy's estimate and optimization of $x^{-n}e^{-c/x}$ give
$CA^n(n!)^2$ derivative bounds. The sum in the transition's
denominator is bounded away from zero on the compact transition
range. Products preserve these derivative bounds by Leibniz's
rule. Reciprocals do so by differentiating the product with the
inverse and using a larger geometric constant in the resulting
induction. These estimates apply to $h$, $h''-h/4$, and
$e^{(\sigma-1/2)x}k(x)$ uniformly for $\sigma$ in a compact
interval. Integrating by parts $n$ times in the Fourier integral
and choosing $n\asymp\sqrt{|\Im s|}$ proves the estimate.

On the original closed substrip the projected mask input is
uniformly bounded in $H$, and its Mellin evaluation is also
uniformly bounded there. Thus the actual $\Phi_{Q_g}$ inherits
the estimate from $M_k$. The existing circle bound on
$1/\zeta$, together with removability in the original strip,
gives the same type of decay for $\Psi_g$, after absorbing the
polynomial factor. The smoothed local transforms also have
this decay. More precisely, for each $s_r=s_j+r$ the transform
of the smoothed exponential is
$$
\frac{1}{s_r-s}\int_1^2\vartheta'(x)e^{(s-s_r)x}\,dx .
$$
This follows by integration by parts on the initial strip and
continues off the cut. The integral has the same Gevrey estimate,
uniformly in the compact $r$ interval, and the denominator is
uniformly bounded away from zero at large heights.

The exact original-line remainder therefore obeys an absolute
bound above $X^{4/5}$. On $a=3/5$ the Euler supremum is
$\exp(O(X^{2/5}/L))$. The decay
$\exp(-c\sqrt{|\Im s|})$ dominates it for $|\Im s|>X^{4/5}$.
Polynomial factors from $\zeta$ and from integrating this
tail can be absorbed in the exponential. The discarded
contribution is $O(\exp(-c'X^{2/5}))$ for some $c'>0$.

### Horizontals for a moving rectangle

The projected ODE also gives a bound on a horizontal path across
$[a,b]$ when the height stays away from the ordinates of all
zeta zeros. To see its uniformity, choose an even band-limited
Schwartz function $\varphi$ with full integral one. Translate
it to each of the radii $\pm R$, and subtract the two translates
to $\pm2R$. Correct the value at zero by subtracting the
appropriate multiple of a fixed even band-limited Schwartz
function of integral zero and value one at zero.
The result $f_R$ is polar free and in the same level. All fixed
Schwartz seminorms of $f_R$ are at most polynomial in $R$.

For $w$ in a fixed closed substrip of $0<\Re w<1$, direct
Mellin integration gives
$$
M_{\bar f_R}(w)=R^{w-1}-(2R)^{w-1}
 +O((1+|\Im w|)R^{\Re w-2}+R^{-2}).
$$
Indeed, on each radius interval centered on $R$ or $2R$ with
half-width half the center radius, the derivative of $r^{w-1}$
bounds its difference from its central value. The Schwartz tails,
negative-radius translates on the positive axis, and the origin
correction give the final arbitrarily fast power error.
The main term is bounded below by a constant times
$R^{\Re w-1}$ because $2^{\Re w-1}$ is bounded away from one.
Choose $R=C(1+|\Im w|)$ with sufficiently large fixed $C$.

Use this probe in the continued numerator for the ODE
at $w=5/4-s$. In its shift integral the upper shift has fixed
support, while the estimate at negative shifts follows from a
fixed finite collection of Schwartz seminorms of $f_R$.
For example, on the positive radius tail,
$\sum_{j\ge1}|f_R(je^t)|$ is bounded by one such seminorm
times $\sum_{j\ge1}(je^t)^{-N}$. The probe stays supported in
the fixed lower log half-line bound. Cauchy–Schwarz on the
negative shifts then gives the same rapidly decaying shift bound
as for a fixed probe, with a constant polynomial in $R$.
Dividing by its Mellin value shows that the continued numerator
is $O((1+|\Im s|)^C\|G\|_H)$ uniformly on $[a,b]$.
The entire compact-interval correction has a uniform bound on
this real strip as well.
[Projected Mellin differential equation](S_LOCAL_STEP_III_FIXED_CUTOFF.md#narrower-level-orthogonality-and-the-projected-mellin-transform)

In each interval of heights of length one at large height $U$,
the unit zero count gives a height $u$ at distance at least
$c/\log U$ from every zero ordinate, with sufficiently small
fixed $c>0$. Apply the existing [local reciprocal-zeta
bound](S_LOCAL_STEP_III_FIXED_CUTOFF.md#removing-zeta-zeros-from-the-global-amplitude)
to $s$ and $5/4-s$ on that horizontal path. It gives
$\exp(O(\log U\log\log U))$. The ODE solution from the left edge
uses uniformly bounded initial evaluations and the just-bounded
forcing on a path of bounded length. Therefore the actual
continued Mellin evaluation has bound
$\exp(O(\log U\log\log U))\|G\|_H$ there. The nuclear
column identity, continued on the path, multiplies the bounded
mask input by $M_k$. Division by $\zeta$, and subtraction of
the smoothed local transforms, preserve
$O(\exp(-c'\sqrt{U}))$ on these horizontal paths.

Choose good heights $u_X\in[X^{4/5},X^{4/5}+1]$ and their
negatives. The horizontal integrals using the branches reached
from the original line have the same negligible bound as the far
vertical tail. The Euler supremum across $[a,b]$ is still
$\exp(O(X^{2/5}/L))$.

## Finite contour representation and the remaining bound

Choose a fixed $b$ as above that avoids the real parts of
the reflected and denominator zeros. Such a $b$ exists since
the excluded set is countable. At each height $u_X$ there are
only finitely many candidate singularities in the rectangle.
The projected numerator solves the continued row ODE on paths
avoiding reflected zeros. Cut horizontally from each reflected
candidate to the right edge, merging cuts at coincident
ordinates if needed. On the resulting simply connected domain
the ODE carries the original row and its normally convergent
nuclear sum. Division by $\zeta$ introduces separate candidate
poles at its zeros outside the original strip. Include the
horizontal cuts of the smoothed local transforms, extending
them to the right edge where needed. The good upper and lower
heights avoid all these cuts. The boundary values there are
the branches reached directly from the original strip.

Write $I_{\mathrm{rest},X}$ for the actual counting remainder
after subtracting both pairs. Cauchy's theorem with disks
retained at singularities gives
$$
I_{\mathrm{rest},X}
 = \frac{1}{2\pi i}\!
   \int_{\text{right-edge, cut and disk boundaries}}
     (p_X(s)\zeta(s)-1)\,\Xi(s)\,ds
   +O\bigl(\beta_{E_X}+\exp(-c'X^{2/5})\bigr).
$$
The boundary orientation is induced by the cut rectangle.
For each $X$ the right edge is split at the cuts. Cut and
disk integrals are understood as a joint limit of the boundary
of neighborhoods of the cuts and of the retained disks,
with the disks held at positive radius. Each fixed rectangle
has finitely many such pieces. The error uses the two horizontal
bounds, the original-line tail, and the compact time correction.

For a reflected zero of order $m$, integrating a forcing
principal part through $Y''+Y=F$ yields a logarithmic analytic
coefficient and may also yield a single-valued pole for $m\ge3$.
The latter is invisible to monodromy. Division by $\zeta$ can
increase a pole order or turn a logarithmic coefficient into a
meromorphic one. Pure poles use residue terms. A cut meeting
one of these singularities retains its disk integral until the
jump is proved integrable or the combined boundary is controlled.
In particular the finite contour representation supplies no
uniform total variation bound on the bank and disk integrals.

On the part of the moving representation in $\Re s\ge3/4$
with $|\Im s|\ge19$, the uniform polynomial-height Euler
bound supplies an upper rate at most $1/19<c_0$. In applying
it at $u_X\le X^{4/5}+1$, take, for example, $\kappa=9/10$.
A sufficient additional bound on this portion is total
variation $\exp(o(A_X))$ for $(1+|\zeta(s)|)|\Xi(s)||ds|$
on a legitimate choice of retained boundaries. Pieces left
of $3/4$ need their own signed estimate. The original quotient
is already regular for $a\le\Re s<5/8$. Thus the additional
leftward reflected candidates correspond to zeta zeros in
$1/2<\Re\rho\le5/8$. The new denominator candidates in that
part of the deformation lie in $5/8\le\Re s<3/4$. These
ranges describe possible points, with removability to be checked
in the actual amplitude. The finite low window and the far
original-line tail already satisfy the required strict gap.
The next estimates bound this sum on height intervals without
new leftward candidates.

## Stopping short of the reflected line

Fix $\delta=1/10$ and set $\sigma_X=3/4-\delta/L$ for
sufficiently large $X$. In the strip $\sigma_X\le\Re s\le b$
and the height range $19\le|\Im s|\le u_X$, the polynomial-height
estimate uses $X^{1-\Re s}/L\le e^\delta A_X$. Its uniform error
is $o(A_X)$ there. Hence
$$
|p_X(s)|\le \exp((r_\delta+o(1))A_X),\qquad
r_\delta=\frac{e^\delta}{19}\approx0.05816689<c_0 .
$$
For the strict comparison, $e^{1/10}\le10/9$ by its power
series, so $r_\delta\le10/171<1/15<c_0$ by the certified
ordinate bracket.

Take the lower positive height $h_X$ in $[19,19.5]$ with
$h_X L\in2\pi\mathbb Z$, and keep $u_X\in[X^{4/5},X^{4/5}+1]$
as above. Divide $[h_X,u_X]$ into $O(X^{4/5})$ intervals of
bounded length. Choose the interior dividing heights from
disjoint unit intervals, each at distance at least $c/L$ from
all zeta zero ordinates. The unit zero count bounds the
number of excluded intervals of radius $c/L$ in each unit
interval by $O(L)$. A sufficiently small constant $c>0$
leaves a point in each interval. Using the middle half of each
unit interval also keeps the partition separated. Use the
reflected partition on the negative half. The low count makes
$h_X$ a good height with a fixed margin. The choice of $u_X$
already gives the required margin at the upper end.
[Unit-interval zero count](https://arxiv.org/abs/2107.06506)

Call an interval regular if its closed range of heights contains
no candidate in $5/8\le\Re s<3/4$. The candidate points are
$5/4-\rho$ for a zeta zero $\rho$ in the forcing term, and
the zeros of the quotient denominator $\zeta(s)$. All other
intervals are exceptional. This classification allows every
possible leftward singularity and every multiplicity.

### Uniform amplitude on a regular interval

Fix a regular interval $[t_j,t_{j+1}]$ of either sign and
consider its rectangle from $a$ to $\sigma_X$. For
$G\in V_4\ominus V_{1/4}$ the forcing
$$
F_G(s)=(1+\partial_s^2)Y_G(s)
      =\frac{\mathcal H_G(s)}{\zeta(5/4-s)}-E_G(s)
$$
is holomorphic on a neighborhood of the rectangle. Inside the
original strip the first expression already gives removability.
Beyond that strip the rectangle has no new reflected candidates.
The same argument gives holomorphy of $\Psi_g$ there after the
row solution is continued, using the previously established
removability at denominator zeros in the original strip.
The subtracted local transforms are holomorphic to the left of
$3/4$.

On the left edge the original Mellin evaluation and its
first two derivatives give $|F_G(s)|\ll\|G\|_H$. The two
horizontal edges have the prescribed ordinate separation.
On the right edge all candidate points at heights within the
interval have horizontal separation at least $\delta/L$
for large $X$. Those left of $5/8$ have a fixed margin,
and those at or to the right of $3/4$ are at least
$\delta/L$ away. A candidate outside the interval has
ordinate separation at least $c/L$ by the good boundary heights.
These facts apply both to the reflected forcing denominator
and to $\zeta(s)$ itself. The polynomial bound on
$\mathcal H_G$, the bounded compact correction $E_G$, and the
local reciprocal-zeta estimate give
$|F_G(s)|\le\exp(O(L\log L))\|G\|_H$ on the boundary.
For bounded heights the corresponding reciprocal bound follows
by factoring the finitely many local zeros on a fixed compact set.

The maximum-modulus principle applies directly to the holomorphic
forcing on the solid rectangle. Solving the ODE from the original
left edge along horizontal segments of bounded length gives
$|Y_G(s)|\le\exp(O(L\log L))\|G\|_H$ throughout it. Uniqueness
of that continuation fixes the branch on both good horizontal
edges. The continued column identity and the uniformly bounded
projected mask input give the same estimate for $\Phi_{Q_g}$.
On the right edge division by $\zeta(s)$ has the just-proved
separation. The explicit smoothed local transforms are bounded
there by $O(L)$ because the horizontal distance to each cut is
at least $\delta/L$. On the good horizontal portions from
$\sigma_X$ to $b$ the bounds follow from the direct continuation
along those heights and the ordinate separation from the cuts.
Thus $(1+|\zeta(s)|)|\Xi(s)|\le \exp(O(L\log L))$ on
all three pieces, uniformly across the regular intervals.
[Maximum-modulus principle](https://dlmf.nist.gov/1.10.v)

### Sum of the regular boundary contributions

Use $f_X(s)=(p_X(s)\zeta(s)-1)\Xi(s)$. Write $V_j(d)$ for its
upward integral at real part $d$ over $[t_j,t_{j+1}]$, and
$H_t(d,e)$ for its left-to-right integral at height $t$ from
$d$ to $e$, both with factor $1/(2\pi i)$. On a good
horizontal use the continuation directly from $a$. For each
interval, including the exceptional ones, define
$$
K_{j,X}=V_j(a)-H_{t_j}(a,b)+H_{t_{j+1}}(a,b).
$$
In the finite cut contour this is the signed sum of the right
edge and all cut and disk boundaries in that interval. The
definition also makes sense directly from the original line and
good horizontals. It keeps any shared boundary portion to the
left of $\sigma_X$ in the cancellation when cells are combined.

For a regular interval Cauchy's theorem on the smaller solid
rectangle gives
$$
K_{j,X}=V_j(\sigma_X)-H_{t_j}(\sigma_X,b)
                      +H_{t_{j+1}}(\sigma_X,b).
$$
All pieces on the right satisfy the uniform Euler and amplitude
bounds. Their lengths are bounded. Since $L\log L=o(A_X)$
and the logarithm of the number of intervals is $O(L)$,
$$
\sum_{j\ {\rm regular}}|K_{j,X}|
\le \exp((r_\delta+o(1))A_X).
$$
The estimate concerns the combined boundary of each interval.
It uses no absolute estimates for the individual cuts to the right.

On summing all $K_{j,X}$ the shared horizontal terms telescope
with identical branches and opposite orientations. At the outer
edges $\pm u_X$ the remaining horizontal terms are exponentially
small. At the inner edges $\pm h_X$ they are $O(1)$ by the
phase-aligned low-window estimate, which also bounds the low
vertical contribution by $\exp(o(A_X))$. Including the far
original-line tails and the compact time correction gives the
actual remainder identity with a controlled error
$$
I_{\mathrm{rest},X}=\sum_{j\ {\rm exceptional}}K_{j,X}
                    +O\bigl(\exp((r_\delta+o(1))A_X)\bigr).
$$
The identity holds for the fixed projection and the specified
prime-size ordering. Exceptional intervals still include their
horizontal terms at the interfaces. The Euler envelope for
$\Re s\ge\sigma_X$ supplies no estimate for those leftward terms.

## Conditional divergence and the exceptional sum

Suppose $\zeta(\rho)\ne0$ for all $\rho$ with
$1/2<\Re\rho<3/4$. Then no exceptional interval occurs. Indeed,
the reflected candidates in $5/8\le\Re s<3/4$ would require
$1/2<\Re\rho\le5/8$, and denominator candidates in the same
region would require $5/8\le\Re\rho<3/4$. Thus the remainder
is exponentially smaller than the first conjugate pair on its
aligned subsequence. The second localized pair is also smaller
by the previously proved finite rate separation. The exact
counting identity yields, with $X_n$ the first pair's aligned
subsequence and $I_{0,E}$ its single-branch contribution,
$$
T_{E_{X_n}}-T_D=(1+o(1))\,2\operatorname{Re}I_{0,E_{X_n}}
 \longrightarrow+\infty .
$$
Consequently convergence $T_{E_X}\to T_D$ for this fixed
comparison would imply the existence of a zeta zero with
$1/2<\Re\rho<3/4$. No zero in that strip has been established
by this argument.

Without the zero-exclusion hypothesis, convergence would require
the more precise cancellation
$$
\frac{\sum_{j\ {\rm exceptional}}K_{j,X_n}}
     {2\operatorname{Re}I_{0,E_{X_n}}}\ \longrightarrow\ -1
$$
along the first pair's aligned subsequence $X_n$. In the
quotient formulation this estimate includes removability,
ordinary denominator poles, and genuinely reflected singularities
in the exceptional intervals. A bound on the signed sum of
order $\exp((c_0-\epsilon)A_{X_n})$ for a fixed $\epsilon>0$
would suffice for divergence on that subsequence. The
unconditional Euler limit and the separate equalities
$T_D=T_g$ and $T_D=T_l(q)$ remain open.

## Reduce the moving integral to the numerator

Let $S(s)$ be the sum of the two smoothed conjugate-pair transforms,
so $\Xi=\Psi_g-S$, and put
$$
\mathcal P(s)=\zeta(s)\Xi(s)=\Phi_{Q_g}(s)-\zeta(s)S(s).
$$
On the original line both terms in the following split are
absolutely integrable for each fixed $X$:
$$
I_{\mathrm{rest},X}
 =\frac{1}{2\pi i}\int_{(a)}p_X(s)\mathcal P(s)\,ds
  -\frac{1}{2\pi i}\int_{(a)}\Xi(s)\,ds
  +O(\beta_{E_X}).
$$
The error is the existing compact time correction. The integral
of $-\Xi$ stays on $(a)$. It equals $-T_D$, since inversion at
time zero gives $\int_{(a)}S(s)\,ds/(2\pi i)=0$, and
$\int_{(a)}\Psi_g(s)\,ds/(2\pi i)=T_D$.
[Scalar trace formulas](S_LOCAL_STEP_III_FIXED_CUTOFF.md#scalar-mellin-representation-of-the-projected-traces)

Continue $\mathcal P$ through the displayed numerator identity.
In the strip from $a$ to $b<1$ a zero of $\zeta(s)$ alone
introduces no singularity. The pole at one is outside the strip.
The reflected forcing points remain candidates, together with the
explicit cuts of $S$, which start on $\Re s=3/4$. If a quotient
denominator zero coincides with a reflected point, the singularity
of $\Phi_{Q_g}$ there still has to be analyzed. The new reduction
removes the division by $\zeta(s)$ from the moving integral.

Use the same good heights and fixed $\sigma_X$ as
[above](#stopping-short-of-the-reflected-line), but call an
interval exceptional only if it contains a reflected candidate
with $5/8\le\Re s<3/4$. The forcing bound on the solid regular
rectangle is unchanged. It bounds the continued
$\Phi_{Q_g}$ there, and $\zeta S$ has the same boundary bound,
using the separation from the explicit cuts and polynomial
growth of $\zeta$ on the real strip. Thus
$|\mathcal P(s)|\le\exp(O(L\log L))$ on the stopped vertical
edge and its two good connections to $b$. No reciprocal
bound for $\zeta(s)$ on the stopped line enters this estimate.
The reciprocal at $5/4-s$ still enters the forcing estimate.

Define $K^{\mathcal P}_{j,X}$ by the same oriented formula for
$K_{j,X}$, now with integrand $p_X\mathcal P$, and retain the
same continuation from $a$ on each good horizontal. The
regular sum has rate $r_\delta=e^{1/10}/19$ as before.
The low region uses the previous holomorphic continuation of
$\Xi$ and multiplication by $\zeta$ in the fixed low rectangle.
The far tail and outer horizontals use the previous Gevrey
bounds on $\Phi_{Q_g}$ and $S$. Telescoping the horizontal
terms leaves the same inner and outer endpoints. Hence
$$
I_{\mathrm{rest},X}
=-T_D+\sum_{j\ {\rm reflected\ exceptional}}K^{\mathcal P}_{j,X}
  +O\bigl(\exp((r_\delta+o(1))A_X)\bigr).
$$
In particular, **if there are no zeta zeros with
$1/2<\Re\rho\le5/8$**, the exceptional sum is empty. The
first aligned subsequence therefore again satisfies
$T_{E_{X_n}}-T_D\to+\infty$. Conversely convergence of the
fixed comparison would require a zeta zero in this narrower
half-open strip. The endpoint $5/8$ comes from the first
possible reflected singularity at the boundary of the
original Mellin domain. Zero exclusion in this strip remains
a hypothesis of the corollary.

## Forcing poles at the Mellin boundary

Set $s_\epsilon=5/8-\epsilon+i\tau$ with $0<\epsilon<1/8$.
For $G\in V_4\ominus V_{1/4}$ the support lies in
$[-\log4,\infty)$, and
$F_G(s)=\int(1+t^2)G(t)e^{(s-1/2)t}\,dt$ on the original
strip. Cauchy–Schwarz for $W(t)=e^{|t|/4}(1+t^2)$ gives
$$
|F_G(s_\epsilon)|^2
\le \|G\|_H^2
 \left(C+\int_0^\infty(1+t^2)e^{-2\epsilon t}\,dt\right)
=\|G\|_H^2
 \left(C+\frac{1}{2\epsilon}+\frac{1}{4\epsilon^3}\right).
$$
Here $C$ bounds the part on $[-\log4,0]$ uniformly in
$\epsilon$ and $\tau$. Hence $F_G(s_\epsilon)$ is
$O(\epsilon^{-3/2})\|G\|_H$. If its meromorphic continuation
had a pole of order $m\ge2$ at $s_b=5/8+i\tau$, the leading
Laurent term would give a nonzero limit for
$\epsilon^m F_G(s_\epsilon)$, contradicting the bound.
The pole order is at most one for every $G$, whatever the
multiplicity of the reflected zeta zero.
[Euler's gamma integral](https://dlmf.nist.gov/5.2.E1)

If the forcing is holomorphic, the row solution is holomorphic
at $s_b$. Otherwise let $A_b(G)=\operatorname{Res}_{s=s_b}F_G(s)$.
Subtracting
$A_b(G)\sin(s-s_b)\log(-(s-s_b))$ leaves a holomorphic
forcing and hence a holomorphic row remainder. In particular
there is no single-valued row pole at this boundary. This
statement concerns $Y_G$ and the numerator continuation.
It does not require regularity after division by $\zeta(s)$.
If the reflected zeta zero has multiplicity $m$, the numerator
$\mathcal H_G$ vanishes at $s_b$ to at least order $m-1$.
[Local ODE solution](S_LOCAL_STEP_III_FIXED_CUTOFF.md#monodromy-at-a-reflected-zeta-zero)

The same nuclear column identity gives the logarithmic coefficient
of $\mathcal P$ at $s_b$ as
$$
\sin(s-s_b)M_k(s-1/2)
A_b\bigl(Q_g[m(t)e^{(1/2-s)t}]\bigr).
$$
Here $A_b$ is continuous by the Cauchy integral of the forcing
on a small fixed circle. The subtracted transforms are holomorphic
near $s_b$. A forcing pole has $\tau\ne0$, since the alternating
series shows $\zeta$ has no real zero in $(0,1)$. If this
coefficient is nonzero as a germ, a
localized logarithmic cut at $s_b$ has its own aligned
exponential rate $|1-s_b|^{-1}$, on the larger scale
$X^{3/8}/L$. To see this, take a compactly supported cut density
$j(r)$ equal to the negative logarithmic coefficient near zero.
The fixed-height endpoint proof applies to
$\int j(r)p_X(s_b+r)\,dr$ with $A_X$ replaced by $X^{3/8}/L$.
This integral is the Euler action of the localized Cauchy
transform up to a bounded term. Expand the finite Euler
product as a sum over squarefree divisors and invert the
smoothed time term. The smoothing changes only values at
$\log d\le2$, a fixed finite set. Thus a surviving boundary
branch cannot be assigned the $X^{1/4}/L$ scale by its
pole-order restriction alone. The argument gives a rate for a
local contribution, with no claim that such a branch exists or
that its contribution cancels on the first aligned subsequence.

## Retain only singularities of the actual numerator

The same method can also handle removable reflected candidates
outside the original strip. For this refinement choose a common
stopped line with real part $\widehat\sigma_X$ in
$$
[3/4-1/(5L),\ 3/4-1/(10L)].
$$
At heights up to $u_X+1$ there are $O(X^{4/5}L)$ reflected
candidates counted with multiplicity. Exclude an interval of
radius $d/(X^{4/5}L^2)$ about each of their real parts, with
$d>0$ small enough that the excluded length is less than
$1/(10L)$. The chosen line is then separated from all reflected
points up to this height, and more distant ordinates have a
fixed vertical gap. This construction uses a zero count and
allows arbitrarily close candidates.
[Zero count](https://arxiv.org/abs/2107.06506)

Call an interval exceptional for this refinement if the germ
of the actual $\mathcal P$ from the original line fails to
extend holomorphically to a neighborhood of its closed stopped
rectangle.
The only candidates there are reflected points in
$5/8\le\Re s<3/4$ at which some forcing has a genuine pole.
Removability for every $F_G$ is sufficient for regularity.
Regularity can also follow from cancellation in the continued
scalar numerator.

The boundary estimate works even in that second case.
Continue $Y_G$ from the original left edge along the good
bottom horizontal to $\widehat\sigma_X$, then up the stopped
right edge to the height of evaluation. Each path has bounded
length and avoids the reflected points. Along the right edge
the reciprocal-zeta estimate with separation $d/(X^{4/5}L^2)$
costs at most $\exp(O(L^2))$. Along the bottom edge the good
height gives the earlier bound. Variation of constants on this
path controls $Y_G$ by $\exp(O(L^2))\|G\|_H$, since the
sine and cosine kernels are bounded on each such path. The
continued column identity gives the same bound for the scalar
numerator on the right edge. In a regular rectangle this value
agrees with the holomorphic extension from the original line
by uniqueness. The good horizontal connections to $b$ still
use the direct continuation from $a$. Thus the aggregate
Cauchy estimate applies in every regular rectangle, with
amplitude cost $\exp(O(L^2))=\exp(o(A_X))$. The Euler rate
increases only to
$$
\widehat r=\frac{e^{1/5}}{19}
\le\frac5{76}<\frac1{15}<c_0.
$$
Using the same $K^{\mathcal P}_{j,X}$ definition, the actual
remainder is therefore the signed sum over these exceptional
intervals, plus $-T_D$ and an error of rate $\widehat r$.
The definition of $K^{\mathcal P}_{j,X}$ includes the boundary
corrections at their interfaces.

Consequently convergence would require an actual obstruction
to holomorphic continuation at a reflected point in
$5/8\le\Re s<3/4$. On the first aligned subsequence it would
require the ratio of this signed exceptional sum to
$2\operatorname{Re}I_{0,E_{X_n}}$ to tend to $-1$.
Controlling the combined signed contribution is the remaining
obligation. The three unconditional trace questions remain open.

The [leftmost singularity argument](S_LOCAL_LEFTMOST_SINGULARITY.md)
uses a different reference pair when the actual strip boundary
has a singularity. It also gives an upper rate on the infimum
scale when the boundary has no singular point.

## Replay the zero count

~~~powershell
uv run --no-project --python 3.14 --with python-flint==0.9.0 python tools/s_local_zeta_window.py
~~~
