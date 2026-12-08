# A reflected logarithmic branch in the signed Euler trace

Use the fixed real-place model, compact-log mask, and actual global
projection from [Step III](S_LOCAL_STEP_III_FIXED_CUTOFF.md). Write
$\rho=1/2+i\gamma$ for the certified simple zero near ordinate
$14.134725$, and $s_0=3/4-i\gamma$. No RH or GRH assumption is used.

## Weighted integrability fails beyond the reflected line

For $x\ge0$ the existing decay of $B_g$ eliminates the integration
constant in $F_g=B_g/2-B_g'$. Therefore
$$
B_g(x)=e^{x/2}\int_x^\infty e^{-u/2}F_g(u)\,du.
$$
For $\eta>-1/2$, Tonelli gives
$$
\int_0^\infty e^{\eta x}|B_g(x)|\,dx
\le \frac{1}{\eta+1/2}\int_0^\infty e^{\eta u}|F_g(u)|\,du.
$$
If the left integral were finite for $\eta>1/4$, the negative-half
decay already proved would make the bilateral transform
$\int_{\mathbb R}B_g(x)e^{(s-1/2)x}\,dx$ holomorphic on an open strip
through $s_0$. On interior compact substrips the exponential slack
also dominates the integrands for its derivatives. By Fourier
inversion on the original strip, this transform is $\Psi_g$.
Multiplication by $\zeta(s)$ would extend the original germ of
$\Phi_{Q_g}$ holomorphically across $s_0$, contradicting its certified
nonzero monodromy. One may continue inside the enlarged strip along a
path from the original strip to a punctured neighborhood of $s_0$,
avoiding the isolated reflected zeros and the pole at 1.

Thus both weighted integrals diverge for every $\eta>1/4$. In
particular, the two sufficient estimates in the
[summed Dini argument](S_LOCAL_STEP_III_FIXED_CUTOFF.md#dini-remainder-and-conditional-single-column-coefficients)
cannot both hold for these actual rows. The established exponential
decay gives integrability for $\eta<1/8$. This argument leaves the
interval $[1/8,1/4]$ undecided.

## Exact logarithmic coefficient

Write $w=s-s_0$ and use the branch of $\log(-w)$ reached from the left
of $s_0$. Locally the continued quotient has the form
$$
\Psi_g(s)=U(s)+L(s)\log(-w),\qquad
L(s)=\frac{\sin(w)\,M_k(s-1/2)}{\zeta(s)}
 A_\rho\bigl(Q_g[m(t)e^{(1/2-s)t}]\bigr),
$$
with $U$ and $L$ holomorphic on a disk about $s_0$. This follows
from the [row ODE and normal convergence of the analytic remainders](S_LOCAL_STEP_III_FIXED_CUTOFF.md#monodromy-at-a-reflected-zeta-zero).
Arb over the entire Hardy bracket gives $|\zeta(s_0)|>0.179$
and $|M_k(s_0-1/2)|>3.25$. For the second bound use the exact
multiplier $s(s-1)M_h(s-1/2)$, shift the support by $-\log 2$,
and enclose the integrand on real intervals using monotonicity of the
smooth transition. [Factor receipt](s-local-reflected-factors.json)

Put $a(t)=m(t)e^{(-1/4+i\gamma)t}$ and let $v$ be the raw probe
from the energy certificate. The remaining factor at $s_0$ is
a nonzero scalar times $\langle v,Q_4a\rangle_H$. Indeed
$a\perp V_{1/4}$ and the reflected residue functional pairs with
$v$ on $V_4\ominus V_{1/4}$. The inner product is linear in its
second argument.

For the pairing certificate let $g$ be the certified wide-band
trial for $v$, let $b$ be a second wide-band trial for $a$, and put
$d=(29/20)\mathbf1_{[-\log4,\infty)}e^{i\gamma t}/W(t)$.
Mellin evaluation at $\bar\rho$ annihilates $V_4$, so $d\perp V_4$.
The exact identity
$$
\langle v,Q_4a\rangle_H
=\langle g,a\rangle_H+\langle v-g,b\rangle_H
 +\langle Q_4(v-g),a-b-d\rangle_H
$$
reduces the last term to the product of the certified wide-distance
bound on $\|v-g\|_H$ and a bound on $\|a-b-d\|_H$.
The first two pairings are integrated together. The rational tent
trials, their smoothing, and the moment conditions use the same
construction as the energy proof. For the core, the Arb panels
enclose the affine periodic numerators using their two endpoint
values. The primitive for $v$ is advanced exactly at the endpoints
and its variation bounds the interior. The tails use the periodic
numerator and primitive bounds, and the dual tail uses
$\int_T^\infty e^{-t/4}(1+t^2)^{-1}dt\le 4e^{-T/4}/(1+T^2)$.
The [pairing receipt](s-local-reflected-pairing.json) bounds the real
part of the raw pairing above by $-0.041$, including
the smoothing and projection errors. Hence $L$ has a **simple
zero** at $s_0$ and $L'(s_0)=M_k(s_0-1/2)A_\rho(Q_ga)/\zeta(s_0)\ne0$.
Normalization of $v$ preserves the nonvanishing.

## Isolating the local oscillatory contribution

Take $0<b_0<1/4$ sufficiently small for the analytic coefficient
on $s_0+[0,b_0]$. Let $\chi$ be a smooth real cutoff on $[0,b_0]$
equal to one near zero and zero near $b_0$. Set
$s_r=s_0+r$ and $j(r)=-\chi(r)L(s_r)$. Define, for $x\ge0$,
$$
B_{s_0}(x)=\int_0^{b_0} j(r)e^{-(s_r-1/2)x}\,dr .
$$
The transform of this localized contribution on $\Re s<\Re s_0$
is exactly $\int_0^{b_0} j(r)/(s_r-s)\,dr$. On a short
interval starting at zero where $\chi=1$, subtract $L(s)$ from
$L(s_r)$ in the numerator. The divided difference is holomorphic
in $s$ on a small disk. The constant-in-$r$ part integrates to
$L(s)\log(-(s-s_0))$ plus a holomorphic function. The remaining
interval contributes a holomorphic function there. The subtraction
of $B_{s_0}$ from the actual positive tail therefore removes its
entire logarithmic coefficient at $s_0$. This construction uses
an exact Cauchy transform and needs no infinite contour shift.

Write $L(s_0+r)=\ell r^q+O(r^{q+1})$ with $\ell\ne0$
and $q=1$ here. Taylor's bound on a fixed interval near zero,
the elementary integral of $r^qe^{-rx}$, and exponential decay
from the rest of the interval give
$$
B_{s_0}(x)=e^{-x/4+i\gamma x}
 \left(-\frac{\ell q!}{x^{q+1}}+O(x^{-q-2})\right).
$$
For $F_{s_0}=B_{s_0}/2-B_{s_0}'$ the same argument multiplies
the leading coefficient by $s_0$. The conjugate branch can be
chosen by conjugation because the mask, convolution, and PW
projection preserve real vectors. The two localized pieces add
to $2\operatorname{Re}B_{s_0}$ on the positive half-line. The
transform of the remaining positive tail is regular at both
points on these branches. Its global growth remains open.
[Laplace integral asymptotics](https://dlmf.nist.gov/2.3.ii)

## Signed contribution in prime-size order

For a finite set of primes $E$, use the existing compensated
counting error $R_E$. On the positive half-line the isolated
piece contributes exactly
$$
I_E=\int_1^\infty R_E(u)u^{-3/2}F_{s_0}(\log u)\,du
=\int_0^{b_0} j(r)
 \left[p_E(s_r)\zeta(s_r)-1+\beta_E\frac{s_r}{1-s_r}\right]\,dr .
$$
Absolute Fubini here is for fixed $E$, using bounded $R_E$ on
$[1,\infty)$ and the compact interval of exponents. The term
containing $\beta_E$ restores the portion from $(0,1)$ in the
Mellin formula for $R_E$.

Let $E_X=\{p:p\le X\}$, $A=X^{1/4}/\log X$, $L_X=\log X$,
and $H_X(r)=\sum_{p\le X}\log(1-p^{-s_r})$ with each
logarithm given by its power series. On $[0,b_0]$ the terms
of degree two and higher and their first two $r$ derivatives
are uniformly bounded, since $2\Re s_r\ge3/2$. Partial
summation with the prime number theorem gives, for $j_0=0,1,2$,
$$
H_X^{(j_0)}(r)=
 -(-L_X)^{j_0}\frac{X^{1-s_r}}{(1-s_r)L_X}
 +o\bigl(A L_X^{j_0}e^{-rL_X}\bigr)
$$
uniformly on that interval. To see the uniform error, use
$\pi(u)=\int_2^u dt/\log t+o(u/\log u)$ in partial summation.
Above a fixed large threshold the residual is bounded by any
prescribed multiple of $u/\log u$, and the weighted integral
is $O(X^{1-\Re s_r}L_X^{j_0-1})$ uniformly since
$\Re s_r\le3/4+b_0<1$. The main integral has the displayed
endpoint term by integration by parts, with a relative
$O(1/\log X)$ error. The fixed lower interval is negligible.
[Prime number theorem](https://dlmf.nist.gov/27.2.E3)

Choose arbitrarily large $X$ in phase windows
$$
\gamma\log X=(2n+1)\pi+\arg(1-s_0)+\theta,\qquad
|\theta|\le\theta_0
$$
for a fixed small $\theta_0>0$. Shrink $b_0$ if needed. Throughout
the windows the leading coefficient of $H_X(r)$ has positive
real part uniformly after division by $A e^{-rL_X}$. Thus
$\Re H_X(0)\gg A$, and $D_X=-H_X'(0)$ has positive real
part comparable to $A L_X$. Integrating the estimate on
$\Re H_X'$ gives
$$
\Re(H_X(r)-H_X(0))\le -cA(1-e^{-rL_X}).
$$
The part $r\ge 1/L_X$ is then exponentially small relative to
$e^{H_X(0)}$. On $r\le 1/L_X$, substitute $y=A L_X r$.
The Taylor remainder of $H_X$ on bounded $y$ intervals is
$O(y^2/A)$, and on the whole rescaled interval the normalized
integrand is dominated by a constant times $y^q e^{-c' y}$.
The variable rate $D_X/(A L_X)$ stays in a compact right
half-plane sector, so the comparison with its Laplace integral
is uniform. With $J_X=\int_0^{b_0}j(r)\zeta(s_r)e^{H_X(r)}dr$,
this proves
$$
J_X=-\ell\zeta(s_0)\,q!\,\frac{e^{H_X(0)}}{D_X^{q+1}}\,(1+o(1))
$$
uniformly in those windows. In particular, $|J_X|$ grows
without bound there. The $-1$ and $\beta_E$ terms in $I_E$
are bounded.

The real pair is also unbounded along a subsequence in prime-size
order. Across each phase window the endpoint values of
$\operatorname{Im}H_X(0)$ tend to $-\infty$ and $+\infty$,
respectively. Each jump of this imaginary part at a prime is
$O(X^{-3/4})$. The continuous choice of $\arg D_X$ in the
right half-plane stays bounded and its jumps are $o(1)$
because the jumps in $D_X$ are $O(X^{-3/4}\log X)$.
Consequently the phase of
$-\ell\zeta(s_0)e^{H_X(0)}/D_X^{q+1}$ lies arbitrarily close to
zero modulo $2\pi$ at some $X$ in each sufficiently large
window. The asymptotic then gives
$2\operatorname{Re}I_{E_X}\to+\infty$ along such a sequence.

For $x>0$ define the actual remainder by
$B_{\mathrm{rem}}=B_g-2\operatorname{Re}B_{s_0}$ and
$F_{\mathrm{rem}}=B_{\mathrm{rem}}/2-B_{\mathrm{rem}}'$.
The negative-half contribution of the actual tail is
$-\beta_E\int_{-\infty}^0 e^{x/2}F_g(x)\,dx=O(\beta_E)$.
Consequently the remaining estimate for $T_E\to T_D$ is
$$
\int_1^\infty R_E(u)u^{-3/2}F_{\mathrm{rem}}(\log u)\,du
   =-2\operatorname{Re}I_E+o(1)
$$
on the intended schedule. The pairing extracted from the actual
amplitude therefore forces cancellation of an unbounded subsequence
in prime-size order. Control of the remainder and any infinite sum
over other singularities is open. The three trace obligations remain
separate.

## Exact exponential rate and separation

Put $c_0=|1-s_0|^{-1}$. The prime estimate for $H_X(r)$ gives a
uniform upper envelope on $0\le r\le b_0$. For a fixed nonreal
$s$ with $3/4\le\Re s<1$ and $0<b<1-\Re s$, the function
$$
r\longmapsto\frac{e^{-r\log X}}{|1-s-r|}
$$
is decreasing on $[0,b]$ for sufficiently large $X$. Its logarithmic
derivative is $-\log X+\operatorname{Re}(1/(1-s-r))$ and the second
term is bounded on the compact interval. For the certified branch,
this bounds $|I_{E_X}|$ by $\exp((c_0+o(1))A_X)$, where
$A_X=X^{1/4}/\log X$. The integrable density and the bounded
compensation terms affect only the subexponential factor.

To attain this rate with positive sign, keep the fixed window
from the endpoint estimate. For each integer $j$ choose a narrower
angular half-width $\delta_j>0$, with $\delta_j\downarrow0$. At the
two endpoints of windows of this fixed width the leading imaginary
parts of $H_X(0)$ have opposite signs and tend to opposite
infinities as the window index grows. The same jump argument
applies to the phase of $-\ell\zeta(s_0)e^{H_X(0)}/D_X^{q+1}$.
Choose a sufficiently late window for each $j$, to the right of
all previous choices, and choose $X_j$ in it with the phase
within $1/j$ of zero modulo $2\pi$. This diagonal choice uses
only estimates for fixed widths. The endpoint asymptotic is
uniform in the original fixed window,
$\Re H_{X_j}(0)=(c_0+o(1))A_{X_j}$, and
$\log|D_{X_j}|=O(\log X_j)=o(A_{X_j})$. Thus
$$
2\operatorname{Re}I_{E_{X_j}}>0,\qquad
\lim_{j\to\infty}\frac{\log(2\operatorname{Re}I_{E_{X_j}})}{A_{X_j}}
=c_0 .
$$

For another localized contribution starting at a nonreal $s_k$
with $3/4\le\Re s_k<1$, take an integrable density on a compact
horizontal segment inside $\Re s<1$. The prime estimate applies
on this segment with scale $X^{1-\Re s_k}/\log X$ and upper
rate $|1-s_k|^{-1}$. The zeta factor and the compensation are
bounded there. If $\Re s_k=3/4$ and $|\Im s_k|>\gamma$, its
rate is strictly below $c_0$. If $3/4<\Re s_k<1$, its entire
scale is $o(A_X)$. A finite sum of such contributions, including
conjugates, is $o(2\operatorname{Re}I_{E_{X_j}})$. Leftward
singularities, an infinite sum of branches, and the full
vertical integral still require control.
[Prime number theorem](https://dlmf.nist.gov/27.2.E3)

## Conditional divergence from a weighted remainder bound

Let $\Pi_E=\prod_{p\in E}p$. Inclusion and exclusion gives
$$
R_E(u)=\sum_{d\mid\Pi_E}\mu(d)
 \left(\left\lfloor u/d\right\rfloor-u/d\right)-\mathbf1_{\{u\ge1\}} .
$$
For $0<\sigma<1$ and $u>0$, each floor error is at most
$\min(1,u/d)\le(u/d)^\sigma$ in modulus. It follows that
$$
|R_E(u)|\le 1+u^\sigma\prod_{p\in E}(1+p^{-\sigma}).
$$
Suppose $\int_0^\infty e^{\eta x}|F_{\mathrm{rem}}(x)|\,dx<\infty$
for some $\eta>1/4$. Choose $3/4<\sigma<1$ with
$\sigma-1/2\le\eta$. In the counting integral over $u\ge1$ the
substitution $u=e^x$ then gives
$$
|I_{\mathrm{rem},E}|
\le C_{\mathrm{rem}}
\left(1+\prod_{p\in E}(1+p^{-\sigma})\right),\qquad
C_{\mathrm{rem}}=\int_0^\infty e^{(\sigma-1/2)x}
 |F_{\mathrm{rem}}(x)|\,dx .
$$
In prime-size order the logarithm of the product is at most
$\sum_{p\le X}p^{-\sigma}=O(X^{1-\sigma}/\log X)=o(A_X)$.
Therefore the hypothesized remainder is bounded by
$\exp(o(A_X))$ in modulus. On the aligned subsequence,
the actual full error would satisfy
$T_{E_{X_j}}-T_D=(1+o(1))2\operatorname{Re}I_{E_{X_j}}$
and tend to $+\infty$. The implication uses the counting
formula for the actual fixed projection. Its integrability
hypothesis requires a separate test.

## A distinct branch in the actual remainder

Certify another simple critical-line zero
$\rho_1=1/2+i\gamma_1$ with
$$
21.02203963877155499262847959389
<\gamma_1<
21.02203963877155499262847959390.
$$
The Hardy function has opposite endpoint signs, $\zeta'$ excludes
zero throughout the enclosing box, and $|\zeta(3/4-i\gamma_1)|>0.245$.
These checks use the displayed bracket and make no assertion about
ordering or completeness of the zeta zeros.
[Hardy function](https://dlmf.nist.gov/25.10.E1)

With the same mask, weight, and levels, a new pair of rational
tent trials gives a raw narrow distance squared greater than
$5.1296$ and a raw wide distance squared less than $4.3751$.
The calculation uses the original affine-panel interpolant,
periodic primitive tail, and polar-preserving smoothing bounds.
At 160 bits the 81,192 panels and the normalization bounds
certify $\mathcal E_{\rho_1}>0.75$ for the normalized probe.
Consequently the exact support criterion gives nonzero logarithmic
monodromy at $s_1=3/4-i\gamma_1$. Since the reflected denominator
is nonzero, the quotient has a genuine logarithmic coefficient
there. Its finite vanishing order need not be determined for
this comparison.
[Remainder branch certificate](s-local-remainder-branch.json) ·
[Reproducer](../../tools/s_local_remainder_branch.py)

The Cauchy transforms of the first localized conjugate pair
are holomorphic near $s_1$, since their horizontal segments
are at heights $\pm\gamma$. Subtracting them leaves the
monodromy at $s_1$ in the actual remainder. Therefore the
positive transform of $B_{\mathrm{rem}}$ cannot be holomorphic
on a half-plane crossing $s_1$ and extending its original
transform. The negative-half transform of $B_g$ is already
regular near $s_1$. In particular, for every $\eta>1/4$,
$$
\int_0^\infty e^{\eta x}|B_{\mathrm{rem}}(x)|\,dx=\infty,\qquad
\int_0^\infty e^{\eta x}|F_{\mathrm{rem}}(x)|\,dx=\infty.
$$
For the second assertion use the same Tonelli estimate for the
remainder, which decays at infinity by the initial bound on $B_g$
and the decay of the localized pair. This proves that the
weighted remainder hypothesis above fails for the actual model,
independently of any trace convergence assumption.

The second branch can itself be localized by the Cauchy
construction. Its rate on its own aligned subsequence is
$c_1=|1-s_1|^{-1}\approx0.04757$, below
$c_0\approx0.07074$. The separation estimate makes its
conjugate pair negligible on the first aligned subsequence.
Hence the known additional branch defeats the weighted
remainder route while contributing too little to account for
the required cancellation by itself. The rest of the actual
remainder still needs a signed estimate.

Let $I_{\mathrm{rest},E}$ denote the counting integral after
subtracting both localized conjugate pairs on $x>0$. On the
first aligned subsequence, convergence of $T_E$ to $T_D$ would
require
$$
\frac{I_{\mathrm{rest},E_{X_j}}}
     {2\operatorname{Re}I_{E_{X_j}}}\longrightarrow-1.
$$
Any bound $|I_{\mathrm{rest},E_{X_j}}|\le\exp((c_0-\epsilon)A_{X_j})$
with a fixed $\epsilon>0$ would instead imply full divergence on
this subsequence. The weighted estimate applied to the tail
after both subtractions would suffice. Its validity, or a direct
estimate on the signed integral, is the open comparison.

The [spectral remainder estimate](S_LOCAL_SPECTRAL_REMAINDER.md)
controls the actual low window and the far original-line tail,
and reduces the Euler-dependent pieces to a signed sum over
intervals where a reflected point obstructs holomorphic continuation
of the actual numerator, up to a smaller exponential rate.
[Exceptional sum](S_LOCAL_SPECTRAL_REMAINDER.md#retain-only-singularities-of-the-actual-numerator)

## Replay

Use Python 3.14 and python-flint 0.9.0. Each command emits its
receipt to stdout. The energy command also writes the separate
160-bit receipt consumed by the pairing certificate.

~~~powershell
uv run --no-project --python 3.14 --with python-flint==0.9.0 python tools/s_local_projection_energy.py --precision 160 --cutoff 256 --subdivisions 2 --report docs/masullo/s-local-projection-energy-160.json
uv run --no-project --python 3.14 --with python-flint==0.9.0 python tools/s_local_reflected_factors.py
uv run --no-project --python 3.14 --with python-flint==0.9.0 python tools/s_local_reflected_pairing.py
uv run --no-project --python 3.14 --with python-flint==0.9.0 python tools/s_local_remainder_branch.py
~~~
