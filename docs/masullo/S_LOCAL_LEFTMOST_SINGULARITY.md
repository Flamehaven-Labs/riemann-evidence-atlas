# Leftmost singularities of the projected numerator

Use the same fixed global PW projection and prime-size ordering.
On the original line $a=3/5$, the exact dependent integral is
$$
D_X=T_{E_X}-T_D
=\frac1{2\pi i}\int_{(a)}p_X(s)\Phi_{Q_g}(s)\,ds-T_D.
$$
The fixed term stays on the original contour. This time the
singular terms are selected from $\Phi_{Q_g}$ itself. The
[numerator reduction](S_LOCAL_SPECTRAL_REMAINDER.md#reduce-the-moving-integral-to-the-numerator)
and the same high-height estimates apply. No division by
$\zeta(s)$ is used in the moving integral.

Define $\sigma_*$ as the supremum of the $b$ for which the
original scalar germ extends single-valuedly to the entire
strip $a<\Re s<b$. Extensions agree by the identity theorem.
The original strip gives $\sigma_*\ge5/8$. The nonremovable
certified branch at $3/4-i\gamma_0$ gives $\sigma_*\le3/4$.
A boundary point will mean a point on $\Re s=\sigma_*$ where
the germ in the strip has no holomorphic extension across the
point. The statements below use this actual scalar germ and
make no assumption on RH or GRH.
[Certified branch](S_LOCAL_REFLECTED_BRANCH.md#exact-logarithmic-coefficient)

## Local principal part and logarithm

At a reflected candidate $s_j$ write $w=s-s_j$. For each
$G\in V_4\ominus V_{1/4}$, the forcing $F_G=Y_G''+Y_G$ has a
finite principal part $\sum_{k=1}^m r_{-k}(G)w^{-k}$, with
$m$ bounded by the multiplicity of the reflected zeta zero.
The coefficients are continuous linear functionals of $G$
by Cauchy's formula on a fixed surrounding circle.

On the slit disk use variation of constants with kernel
$\sin(w-u)$. For the term $u^{-k}$, expand the kernel in $u$
through degree $k-1$. Its analytic remainder is divisible by
$u^k$. The integrated terms of degree $\ell<k-1$ are
holomorphic multiples of $w^{\ell-k+1}/(\ell-k+1)$ plus
terms holomorphic at zero. The term of degree $k-1$ gives
$(-1)^{k-1}\sin^{(k-1)}(w)\log(-w)/(k-1)!$.
The potential pole of order $k-1$ from the constant kernel
term loses one order because its coefficient is $\sin w$.
The homogeneous terms and the integral of the holomorphic
forcing are holomorphic on the disk. Thus
$$
Y_G(s)=U_G(s)+\sum_{k=1}^{\max(m-2,0)}
                  \frac{a_{k,G}}{(s_j-s)^k}
                 +L_G(s)\log(-(s-s_j)).
$$
Here the log is chosen from the left, and its coefficient is
the existing residue of $\sin(s-v)F_G(v)$ as a function of
$v$ at $s_j$. The branch of the row solution used in $U_G$
is fixed by a path from the original strip to a point left of
$s_j$.

The coefficients and holomorphic pieces are uniformly bounded
by constants times $\|G\|_H$ on a smaller disk. For the
holomorphic forcing use the Cauchy bound on the surrounding
circle after subtraction of its principal part. Initial data
at a fixed point on the left of the disk have the same bound
by the compact-path ODE estimates. The integral formula then
bounds the analytic remainders on the smaller disk.
The nuclear $D_n$ decay and the bounds on $G_n=Q_g u_n$
allow the row expansions to be summed normally after
subtracting their singular terms. Multiplying by $D_n(s)$
requires expanding it through degree $k-1$ at each pole
term of order $k$. The holomorphic Taylor remainders are
uniformly controlled by Cauchy's formula on an intermediate
disk, so they also sum normally. The actual scalar form is
$$
\Phi_{Q_g}(s)
=U_j(s)+\sum_{k=1}^{K_j}\frac{a_{j,k}}{(s_j-s)^k}
        +L_j(s)\log(-(s-s_j)).
$$
Its singularity is removable exactly when all scalar principal
coefficients and the whole germ $L_j$ vanish. On the boundary
$\Re s_j=5/8$ the established forcing restriction implies
that $K_j=0$. The classification allows mixed poles and
logarithms for the other boundary points.
[Local Mellin equation](S_LOCAL_STEP_III_FIXED_CUTOFF.md#monodromy-at-a-reflected-zeta-zero) ·
[Laurent series](https://dlmf.nist.gov/1.10.iii)

## Exact actions of the localized terms

For a pole term use the positive-time function
$$
a_{j,k}\frac{x^{k-1}}{(k-1)!}e^{-(s_j-1/2)x},\qquad x\ge0 .
$$
For the logarithm take a smooth real cutoff $\chi_j$ equal
to one near zero and supported in $[0,b_j)$, with
$b_j<1-\Re s_j$ small enough for the local germ. Put
$j_j(r)=-\chi_j(r)L_j(s_j+r)$ and use
$\int_0^{b_j} j_j(r)e^{-(s_j+r-1/2)x}\,dr$.
The associated Cauchy transform has logarithmic coefficient
$L_j$ in the part of the disk where $\chi_j=1$.
Subtracting $L_j(s)$ from $L_j(s_j+r)$ in the numerator
shows this for the full analytic coefficient.

Multiply each positive-time function by the same Gevrey
transition $\vartheta$ used in the spectral remainder and
extend by zero below time zero. The removed time piece has
compact support in $[0,2]$ and its transform is entire.
Thus the full germs are preserved. On the original line
the smoothed transforms are absolutely integrable and have
Gevrey decay. Away from their cuts and poles they have the
continued formula
$$
\frac{1}{s_j+r-s}\int_1^2\vartheta'(x)e^{(s-s_j-r)x}\,dx
$$
for the exponential term, with $r$ integrated against the
cut density. For the pole term use $r=0$ and its
$(k-1)$-st derivative in $s$, multiplied by
$a_{j,k}/(k-1)!$. These formulas give the same decay at
large good heights across any fixed real strip here.

The Euler action of each smoothed term is the integral on
$(a)$ of its transform against $p_X(s)\,ds/(2\pi i)$.
Expand the finite Euler product as the sum over squarefree
divisors $d$ with coefficient $\mu(d)d^{-s}$. Inversion
gives the positive-time function evaluated at $\log d$
with factor $\mu(d)d^{-1/2}$. Only the finitely many $d\le e^2$
can change when the smoothing is applied. Consequently the
pole and logarithmic actions respectively are
$$
\frac{a_{j,k}(-1)^{k-1}}{(k-1)!}\,p_X^{(k-1)}(s_j)+O(1),
\qquad
\int_0^{b_j}j_j(r)p_X(s_j+r)\,dr+O(1).
$$
The smoothing errors are eventually constant in prime-size
order. In particular the leading coefficients of these
actions are read from the actual numerator.

## Rate of a single conjugate pair

Take $s_j=\sigma-i\gamma$ with $5/8\le\sigma\le3/4$ and
$\gamma>0$, and put $A_{\sigma,X}=X^{1-\sigma}/\log X$.
The reflected candidates in this range have nonzero height
since $\zeta$ has no real zero in $(0,1)$. The real kernel
and projection give conjugate germs at the opposite heights.
Write $H_X=\log p_X$ with the power series branch and
$d_X=-H_X'(s_j)$. For every fixed $n\ge0$, partial
summation of the prime sum with weight
$(-\log p)^n p^{-s_j-r}$ gives
$$
H_X^{(n)}(s_j+r)
=-(-\log X)^n\frac{X^{1-s_j-r}}{(1-s_j-r)\log X}
 +o\bigl(A_{\sigma,X}(\log X)^n e^{-r\log X}\bigr)
$$
uniformly on the fixed cut interval. The higher prime powers,
including their first $n$ derivatives, are summable there
because $2\sigma>1$. For the prime term use the prime number
theorem and partial summation, then integrate by parts the
main density $u^{-s_j-r}(-\log u)^n/\log u$. The endpoint has
the displayed size, with the next main-density term smaller
by $O(1/\log X)$ uniformly in $r$.
[Prime number theorem](https://dlmf.nist.gov/27.2.E3)

At $r=0$, $|d_X|\asymp A_{\sigma,X}\log X$. Each term in
the $n$-th derivative of $e^{H_X}$ other than
$e^{H_X}(H_X')^n$ contains at most $n-1$ factors of the
derivatives of $H_X$, with total derivative index $n$.
Its ratio in magnitude to the leading term is $O(A_{\sigma,X}^{-1})$.
This proves the relative derivative asymptotic for every fixed
$n$, with $n=0$ the identity. The highest pole $K_j\ge1$,
when present, contributes
$$
\frac{a_{j,K_j}}{(K_j-1)!}\,e^{H_X(s_j)}d_X^{K_j-1}(1+o(1))
$$
up to the bounded smoothing error.

For a nonzero logarithm write $L_j(s_j+r)=\ell r^q+O(r^{q+1})$
with $q\ge0$. In fixed small phase windows
$\gamma\log X=(2n+1)\pi+\arg(1-s_j)+\theta$ about $\theta=0$,
the first two derivative estimates put $d_X$ in a fixed right
half-plane sector and give the decay along the cut used in
the original [endpoint proof](S_LOCAL_REFLECTED_BRANCH.md#signed-contribution-in-prime-size-order).
After substituting $y=A_{\sigma,X}r\log X$, the endpoint
integral tends to the Laplace integral with parameter
$d_X/(A_{\sigma,X}\log X)$ in that sector. Its contribution
is $-\ell q!\,e^{H_X(s_j)}d_X^{-q-1}(1+o(1))$ up to $O(1)$.
For a mixed singularity the highest pole dominates this term
and every lower pole by powers of $A_{\sigma,X}\log X$.
[Laplace endpoint expansion](https://dlmf.nist.gov/2.3.ii)

In both cases the one-sided complex action on phase windows is
$C e^{H_X(s_j)}d_X^\nu(1+o(1))+O(1)$ for a nonzero fixed
$C$ and integer $\nu$. Across a window of fixed sufficiently
small width the imaginary part of $H_X(s_j)$ grows from large
negative to large positive values, by the prime asymptotic.
At a prime cutoff the jumps in it are $O(X^{-\sigma})$.
The bounded argument of $d_X$ in its right sector has jumps
$O(X^{-\sigma}\log X/|d_X|)=o(1)$. Hence the phase of
$C e^{H_X(s_j)}d_X^\nu$ comes arbitrarily close to zero modulo
$2\pi$ in late windows. Using successively narrower fixed
widths and a diagonal selection of late windows gives
$\Re H_X(s_j)/A_{\sigma,X}\to |1-s_j|^{-1}$ while the phase
approaches zero. Since $\log|d_X|=o(A_{\sigma,X})$, the positive
real conjugate-pair action has exact rate
$$
c_j=|1-s_j|^{-1}
$$
on that subsequence. On all $X$ the pair has the absolute upper
envelope $\exp((c_j+o(1))A_{\sigma,X})$. For the cut use the
uniform prime estimate and the decreasing envelope
$e^{-r\log X}/|1-s_j-r|$. For the poles use the derivative
bounds above. The factor from any fixed polynomial in the
derivatives is subexponential on this scale.

## Dominance when a boundary singularity exists

If the strip boundary contains a nonremovable point, choose
one $s_*=\sigma_*-i\gamma_*$ with the smallest positive
$\gamma_*$ among their absolute heights. This exists because
the reflected candidate set is finite on compact rectangles
and has no real candidate in this range. The only companion
at the same absolute height on that boundary is the conjugate.
Let $A_{*,X}=X^{1-\sigma_*}/\log X$ and $c_*=|1-s_*|^{-1}$.

Choose $T$ sufficiently large that $T>\gamma_*$ and
$e^{1/5}/T<c_*$. A small fixed interval of heights above
$T$ avoids the finitely many reflected ordinates nearby.
Choose its endpoint for the low deformation to be
$h_X$ in that interval with $h_X\log X\in2\pi\mathbb Z$.
The low window contains a fixed finite set of boundary
singularities. Subtract their entire localized principal
parts and log germs as above. A fixed rectangle from $a$ to
$b>\sigma_*$ in this height window can be chosen with $b<1$.
Take $b-\sigma_*$ smaller than the distance to the next
rightward candidate in the compact window, the local disk
radii, and the cutoff plateaus of the finitely many subtracted
logs. The left germ and the now-removable boundary disks
give the holomorphic remainder on this rectangle. The
removable candidates already inside the strip are included
by that germ. The low segment at $b$ has Euler factor at
most $\exp(O(X^{1-b}/\log X))=\exp(o(A_{*,X}))$.
The fixed-height phase alignment makes the low horizontals
bounded as in the [low contour](S_LOCAL_SPECTRAL_REMAINDER.md#the-actual-low-contour).

At greater heights stop at a real part in
$[\sigma_*-1/(5\log X),\sigma_*-1/(10\log X)]$
separated from reflected candidates by
$d/(X^{4/5}(\log X)^2)$. The same exclusion-length
argument applies in this translated real interval.
For large $X$ the stopped line stays to the right of $a$.
Use good-height intervals of bounded height up to the good
outer height $u_X\in[X^{4/5},X^{4/5}+1]$. On each stopped
vertical segment the path along its good lower horizontal
and then its right edge gives the earlier
$\exp(O((\log X)^2))$ bound. The remainder is single-valued
there by the strip assumption, and the finitely many subtracted
transforms are bounded on these pieces by a power of $\log X$,
since the separation from their poles and cuts is at least
$1/(10\log X)$. Thus Cauchy's theorem shifts the full high
region to the stopped line. Internal horizontals cancel
exactly on the common branch. The polynomial-height prime
bound gives rate at most $e^{1/5}/T+o(1)$ on the stopped
pieces. The logarithm of the total length is $O(\log X)$.
The outer horizontals and original-line tails remain negligible
by the Gevrey estimates, also for the localized transforms.
[Boundary ODE estimate](S_LOCAL_SPECTRAL_REMAINDER.md#retain-only-singularities-of-the-actual-numerator)

Every other localized pair in the low window has a strictly
smaller rate $|1-s_j|^{-1}$ on the same scale. The finite
sum of those actions, the high stopped integral, the low
remainder, and the constant $-T_D$ are all negligible
relative to the selected pair on its positive aligned
subsequence. Consequently, **when the actual left boundary
has a nonremovable point**, the fixed comparison satisfies
$$
\limsup_{X\to\infty}\frac{\log(1+|D_X|)}{A_{*,X}}=c_*,
\qquad
D_{X_n}\longrightarrow+\infty
$$
on a subsequence with positive logarithmic rate $c_*$.
In particular this includes the case of finitely many actual
singularities to the left of the certified pairs.

### Using the external Riemann hypothesis

The attained case can be selected if the zeta function has no zeros in
$1/2<\Re w<13/20$. The externally verified Riemann hypothesis supplies
this input. For $3/5<\Re s<3/4$, the reflected argument $w=5/4-s$ lies in
that zero-free strip. The forcing in the
[projected Mellin equation](S_LOCAL_STEP_III_FIXED_CUTOFF.md#monodromy-at-a-reflected-zeta-zero)
is holomorphic on the strip in $s$. Solve the equation from the original
germ on this simply connected strip. The compact-path bounds on the
solutions and the rapid compact-set decay of the column coefficients
give normal convergence of the continued scalar series there. This uses
the numerator $\Phi_{Q_g}$ in the displayed formula for $D_X$.

The resulting extension gives $\sigma_*\ge3/4$. The already certified
nonremovable branch at $3/4-i\gamma_0$ gives $\sigma_*=3/4$ and attains
that boundary. The attained-case estimate then gives positive
subsequence divergence of the fixed scalar difference $D_X$ in
prime-size order, with
$$
\limsup_{X\to\infty}
\frac{\log(1+|D_X|)}{X^{1/4}/\log X}=|1-s_*|^{-1}.
$$
Here $s_*$ is the boundary singularity selected above. The conclusion
uses the external theorem as an analytic input. The Atlas contour
argument has no Lean composition recorded for this step. The separate
identifications of the dual trace with the global and local operators
are still required. [External RH verification](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)

### Omitting 2 with the fixed real-place numerator

For $X\ge2$ take $E_X^{(2)}=\{p\le X:p\ne2\}$ and keep $Q_g$, $C$,
and the numerator of the real-place calculation fixed. The exact
finite trace integral on $(3/5)$ is
$$
T_{E_X^{(2)}}=\frac{1}{2\pi i}\int_{(3/5)}
 p_X(s)\,(1-2^{-s})^{-1}\Phi_{Q_g}(s)\,ds.
$$
The multiplier $h_2(s)=(1-2^{-s})^{-1}$ is holomorphic and nonzero
for $\Re s>0$, with $|h_2|\le(1-2^{-3/5})^{-1}$ on the entire
deformation region. It commutes with conjugation and preserves the
singular set, the highest pole order, and the vanishing order of each
logarithmic coefficient. In particular the attained boundary and
the selected smallest absolute ordinate are unchanged under RH.

Use $h_2\Phi_{Q_g}$ in the local pole and logarithm subtractions.
On the vertical tails and the original and deformed horizontals,
the numerator estimates are preserved by boundedness of $h_2$.
The replacement localized transforms retain the same Gevrey
bounds, since their coefficients on the low window have the same
local analytic form and use the same time smoothing. The Euler
estimates are unchanged because the contour argument still uses
$p_X$. Consequently the same dominance proof gives, under the
same RH input,
$$
\limsup_{X\to\infty}
\frac{\log(1+|T_{E_X^{(2)}}|)}{X^{1/4}/\log X}
=|1-s_*|^{-1},\qquad T_{E_{X_n'}^{(2)}}\longrightarrow+\infty .
$$
The phase alignment is chosen again with the leading coefficient
multiplied by $h_2(s_*)$. Subtracting any fixed finite scalar gives the
same conclusions. This concerns the real-place numerator with the
arithmetic factor modified. The
[two-place diagonal comparison](S_LOCAL_STEP_III_FIXED_CUTOFF.md#transporting-the-two-place-cutoffs-and-diagonal)
has its own projection and cutoff terms.

## When no boundary point is singular

Suppose instead that every point on the line $\Re s=\sigma_*$
admits a local holomorphic extension of the strip germ. On
each fixed low window the extensions give a finite rectangle
past that line, with width allowed to depend on the window.
Indeed the boundary segment is compact. A finite cover by
extension disks patches to the left strip by uniqueness,
and covers a whole neighborhood of the segment. In the
previous proof there are then no local terms to subtract.
The low integral is $\exp(o(A_{*,X}))$. For every fixed
arbitrarily large $T$, the high stopped integral is bounded
by $\exp((e^{1/5}/T+o(1))A_{*,X})$ as above. Taking $X\to\infty$
for fixed $T$, then letting $T\to\infty$, proves
$$
\lim_{X\to\infty}\frac{\log(1+|D_X|)}{A_{*,X}}=0
$$
in this case. This controls the full signed comparison on
the infimum scale and leaves its convergence behavior open.

If the infimum is approached only at unbounded heights, a
fixed selected singularity with real part $\sigma>\sigma_*$
has scale $A_{\sigma,X}=X^{-(\sigma-\sigma_*)}A_{*,X}$.
The high estimate for any fixed $T$ does not give a rate
bound on that smaller scale. Even a moving height that
reduces the prime main term would need to control the prime
error on the smaller scale, as well as the local coefficients
and interactions of moving singularities. The argument does
not select a case for the actual Atlas model. The unconditional
limit $T_E\to T_D$ and both dual-trace identities remain open.
