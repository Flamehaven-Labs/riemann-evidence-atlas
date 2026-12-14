# Masullo Step III at fixed cutoffs

Reviewed on 2026-12-04. The operator order agrees on the common core before
the Atlas output projection. At the real place, the spatial cutoff can send
an admissible input outside the weighted Paley-Wiener level. The literal
real-place orbit sum of the displayed Step II kernel gives the ambient
trace for either spatial mask. Its two orbit terms cannot be identified
term by term with the nonnegative indentation lift cited in Step III.
For the two-place compact-log control, the literal orbit sum also gives
the ambient trace. At the real place the displayed upper-only action also
fails to land in the polar-free theta image used in the trace factorization,
even on an input from the manuscript's own fixed Paley–Wiener core.
The compact-log control has a nuclear factorization through that theta
image. Before spatial multiplication the fixed test preserves the local
level, and the global geometric projection acts as the identity on the
relevant input. At a fixed real compact-log cutoff, the centered-source
transfer converges in trace norm. The actual global finite head
converges in a core basis, while the separate global row norms can
diverge. The signed global-to-local trace comparison remains open.

## Fixed comparison

Use the pinned 2026-11-20 manuscript, $F=\mathbb Q$, the trivial angular type,
Sobolev order two, and $\alpha=1/8$. Use the same test from the geometric
comparison in both $S=\{\infty\}$ and $S=\{\infty,2\}$, with
$k=h''-h/4$ and $\varphi(g)=k(\log |g|)$. It vanishes at the norm-one
classes and has two vanishing polar Mellin moments. Set the spatial upper
endpoint, frequency upper endpoint, and Atlas level to
$\lambda=\lambda'=Y=4$. This selects a single finite comparison, independent
of an asymptotic schedule. [Test and normalization](GEOMETRIC_TRACE_COMPARISON.md)

Let $\sigma$ be the smooth transition used for the test, zero at and below
zero and one at and above one. For positive radius $r$ set
$q(r)=\sigma(4(4-r))$. The corresponding even multiplier on the real line
is identically one near zero, with upper threshold 4 and plateau through
$15/4$. For the spatial mask track both $m_+(r)=q(r)$, a smoothing of the
printed upper cutoff, and the compact-log control
$m_c(r)=q(r)q(1/r)$. The latter is symmetric under inversion and supported
in $[1/4,4]$. The existing Atlas trace-density proof applies to $m_c$.
The [real-place argument](#the-real-place-orbital-diagonal) below covers both
masks. Compare the same selected mask in both places when using either one.

## Source-to-operator comparison

The locally preserved PDF has SHA-256
`e039d3f6cf0a4b14f03c7edb85097752dd65c0a2fe543c76fe992be234f97bf5`.
The source check used pp. 427, 488–489, 507–508, 514–519, and the trace
transfer lemma on p. 695. [Pinned manuscript](https://math216.wordpress.com/wp-content/uploads/2026/11/the-music-of-the-primes.pdf#page=514)

| Item | Manuscript | Atlas and comparison |
| --- | --- | --- |
| Space | Definition 11.2.1.3, pp. 488–489, defines the weighted invariant level and puts the global orthogonal projector on the right in its condensation. Page 515 then reduces the S-local trace through a half-twisted theta image. | $V_{S,Y}$ is the weighted closure of the rational trivial-angular core, and $P_{S,Y}$ is its orthogonal projection. The core description fixes the input of the comparison. Identifying the global projector with the action used in the S-local diagonal requires a trace transfer. |
| Frequency gate and operator order | Step II, pp. 516–517, applies the upper Fourier multiplier $\mathcal F_S^{-1}M_{\rho_{\lambda',-}}\mathcal F_S$, then $A_{\widetilde\varphi}$, then the spatial multiplier $P_{\rho,\lambda}$. | The upper gate descends as $K_q$ on the core. The half-twisted radial convolution has kernel $k(t-u)$. This gives $B_S=M_m A_kK_q$ as the ambient action on core inputs. Atlas uses $P_{S,Y}B_SP_{S,Y}$ for its trace. On inputs in $V_{S,Y}$ the right projection acts as the identity. The output projection requires a separate trace argument. |
| Haar factors | The normalized quotient diagonal divides by $\mu_{S,1}(J^1_{F,S})$. The additive integral uses $\nu_S$ and (12.4.1.17) gives $d\mu_S=c_S\lvert x\rvert_S^{-1}d\nu_S$, with $c_\infty=1$ and $c_{\infty,2}=2$. | Atlas uses angular mass one and carries the $2^{-j}$ additive shell volumes in the dyadic Fourier fold. Any transfer of the printed diagonal must keep the additive-to-multiplicative constants and the norm-one mass normalization explicit. |
| Diagonal | Step III, (12.4.1.11)–(12.4.1.12), passes from the smoothed kernel to orbit diagonals and uses Parseval. Proposition 12.2.2.2 applies a quotient lift and sums orbital values assuming a regular, integrable quotient diagonal. | The Atlas density comes from a trace-norm summable rank-one expansion with both projection legs. To identify the two integrals, construct the lifted kernel from that projected density or prove an equivalent nuclear trace factorization. |
| Cutoff changes | Step II states smooth upper gates. The set in (12.4.1.22) is written with sharp upper inequalities. Footnote 2 on p. 514 proposes an independent lower **spatial** endpoint. | Keep smooth masks and their sharp substitutes distinct at finite cutoffs. Adding a lower frequency hole gives the model used in NR-01 and changes the stated Step II frequency gate. Its schedule-dependent limit has that model's scope. |

The trace transfer lemma cited on p. 515 (Lemma C.3.2.2, p. 695) requires
a nuclear factorization through a continuous injection. Proposition
12.2.2.2 gives the orbital integral of a regular quotient diagonal with
its prescribed lift. Applying either result here requires identifying
its input with the actual weighted compression. In particular,
nuclearity of the Atlas compression and the displayed kernel of Step II
do not themselves identify the input to (12.4.1.11).
[Atlas core and trace construction](S_LOCAL_WEIGHTED_QUOTIENT.md) ·
[Scope of NR-01](NEGATIVE_RESULT_REGISTER.md)

## The spatial mask can leave the level

Consider $S=\{\infty\}$, where the dyadic fold is absent and
$V_{\infty,Y}$ is the weighted closure of the cosine transforms of smooth
even profiles supported in $[-Y,Y]$ with value zero at zero and integral
zero. Write $f(r)$ for the corresponding positive-radius function before
the half twist. The weight in this chart is
$W(\log r)=e^{2\alpha|\log r|}(1+\log^2 r)\ge 1$. Thus a limit in the
weighted norm is also a limit in $L^2(dr)$. By even extension and Plancherel,
every member of the weighted level has real Fourier support in $[-Y,Y]$.

Choose any nonzero even smooth $h_0$ supported in $(-2,-1)\cup(1,2)$.
Take $f=C(h_0'')$ with $C$ the even Fourier transform. Then $h_0''(0)=0$
and $\int h_0''=0$, so $f$ is a nonzero core input. The selected frequency
gate satisfies $q=1$ on its Fourier support, so $K_q f=f$ in the radius
chart.

In the logarithmic chart set $F(t)=e^{t/2}f(e^t)$. The map from
$L^2(dr)$ to unweighted $L^2(dt)$ given by this half twist is unitary.
Since $k$ is compactly supported and nonzero, its Fourier transform is a
nonzero entire function with a real zero set of measure zero. Hence
convolution by $k$ is injective on $L^2(dt)$ and $k*F$ is nonzero. The
corresponding function in the radius chart is
$$
g(r)=\int_{\mathbb R} k(v)e^{-v/2} f(e^{-v}r)\,dv.
$$
The even extension of $f$ is entire because its Fourier transform has
compact support. On compact subsets of the complex plane, the integral
defining $g$ is locally uniformly convergent as $v$ ranges over the
compact support of $k$. Thus $g$ is also even and entire. Since
$f(0)=0$, evenness gives $f(r)=O(r^2)$ at zero and the integral gives
$g(r)=O(r^2)$ there. Multiplication by either mask therefore leaves a
function in the weighted ambient space for $\alpha=1/8$.

For either spatial mask, $m(r)g(r)$ is nonzero because $m$ has an open
plateau and $g$ is nonzero analytic. Its even extension has bounded
spatial support. If it belonged to $V_{\infty,Y}$, its compact Fourier
support and the $L^2$ bound would give an entire representative by
Fourier inversion. That representative would vanish on a real open
interval outside the spatial cutoff, which would force it to vanish
everywhere. Therefore
$$
(I-P_{\infty,Y})B_\infty P_{\infty,Y}\ne 0
$$
in the common chart. This establishes a mismatch between the literal
spatially cut action on the level and the Atlas compression, already at
the real place and with the same upper frequency gate. It leaves open
whether the manuscript's nuclear trace reduction accounts for the
projection and yields the same scalar diagonal integral.

## The real-place orbital diagonal

At $S=\{\infty\}$ use additive Lebesgue measure and the positive-real
fundamental domain for $\mathbb R^\times/\{\pm1\}$. Its norm-one group is
trivial, with normalized mass one. Choose the lift in (12.4.1.4) to be
$k(\log a)$ on $a>0$ and zero on $a<0$. Write $q_e$ for the even extension
of the fixed gate $q$, and $\kappa=\mathcal F^{-1}q_e$ with the self-dual
Lebesgue normalization. Then $\kappa$ is even and Schwartz. Use either
$m=m_+$ or $m=m_c$ from the fixed comparison.

With $a=e^v$ and $da/a=dv$, the real-place Step II kernel displayed on
p. 517 has the form
$$
J_0(x,y)=m(|x|)\int_{\mathbb R}k(v)e^{-v/2}
                          \kappa(e^{-v}x-y)\,dv .
$$
The factor $e^{-v/2}$ is the half twist in (12.4.1.9).
For an even input, integration on the two real half-lines gives the
positive-radius kernel
$$
J(r,s)=J_0(r,s)+J_0(r,-s),\qquad r,s>0,
$$
with respect to $ds$. Its operator on $H=L^2((0,\infty),w(r)dr)$,
$w(r)=W(\log r)$, is the ambient action $B_\infty=M_mA_kK_q$ in the
radius chart. The literal sum of (12.4.1.11) using the displayed Step II
kernel is $\int_0^\infty J(r,r)\,dr$. The two summands correspond to
$\xi=1$ and $\xi=-1$ with counting measure. The displayed kernel is
continuous at both orbit points for every $r>0$, so local averaging of
this kernel recovers those same point values. This calculation uses the
literal Step II kernel. Substituting a different kernel from a nuclear
factorization changes what is being compared.

To justify the trace in the weighted space, enlarge the spatial upper
endpoint to a period half-length $R>4$. Extend $J(r,s)$ evenly in $r$
to the real line, then periodically from $[-R,R]$. It is smooth in $r$
and zero near the period endpoints. For each derivative through order
two in $r$, its absolute value is bounded by $C_N(1+s)^{-N}$ for every
$N$. This follows from the bounded range of $e^{-v}r$ on the support of
$m$ and $k$ and the Schwartz estimates for $\kappa$. The Fourier
coefficients $d_n(s)$ of its periodic expansion therefore satisfy
$$
 |d_n(s)|\le C_N'(1+|n|)^{-2}(1+s)^{-N}.
$$
After conjugation to unweighted $L^2(dr)$ by multiplication by $\sqrt w$,
the kernel is $\sqrt{w(r)/w(s)}J(r,s)$. Its expansion has the output
factors $\mathbf1_{(0,R)}(r)\sqrt{w(r)}e^{i\pi nr/R}$ and the input
factors $\overline{d_n(s)}/\sqrt{w(s)}$. The squared norm of each output
factor is $\int_0^R w(r)\,dr<\infty$ because $2\alpha<1$. The input
norms are $O((1+|n|)^{-2})$ because $w\ge1$. Thus the expansion is
summable in trace norm, including for the upper-only spatial mask.
Cauchy–Schwarz also gives an absolutely summable series of integrals
on the diagonal. The two weight factors cancel there, giving
$$
\boxed{\operatorname{Tr}_H(B_\infty)
       =\int_0^\infty [J_0(r,r)+J_0(r,-r)]\,dr.}
$$
This identifies the literal Step II orbit integral at fixed real-place
cutoffs. In particular, the right side is independent of $\alpha$ over
the range where the trace argument applies.

## The real-place complementary block

Let $P=P_{\infty,Y}$ and $Q=I-P$. Cyclicity for the trace-class
$B_\infty$ gives $\operatorname{Tr}(B_\infty P)
=\operatorname{Tr}(PB_\infty P)$. Taking the two diagonal blocks of
$B_\infty$ shows that the literal orbit integral minus the Atlas trace
is exactly $\operatorname{Tr}(QB_\infty Q)$.

The complementary block is a nonzero operator for the fixed test and
either spatial mask. To see this, choose an even Schwartz function
$\psi$ whose real Fourier transform is smooth, nonnegative, nonzero,
and supported strictly within the plateau of $q_e$. Then $K_q\psi=\psi$
in flat $L^2(dr)$ and $\psi(0)>0$. Put $u=\psi/w$ on $(0,\infty)$.
It is in $H$ because $w\ge1$. Since $K_q$ is self-adjoint in the flat
space and bounded in $H$, for $f\in H$ one has
$$
\langle K_q f,u\rangle_H
=\langle K_q f,\psi\rangle_{L^2(dr)}
=\langle f,\psi\rangle_{L^2(dr)}
=\langle f,u\rangle_H.
$$
At zero, $u(r)\sim \psi(0)r^{2\alpha}/(1+\log^2 r)$. Its continuous
extension vanishes there and is not Lipschitz when $0<2\alpha<1$.
Every element of $V_{\infty,Y}$ admits an entire representative by
the Fourier-support argument above. Since $u$ is continuous on the
positive half-line, such a representative would agree there pointwise
and give a finite derivative at zero. It follows that $u\notin V_{\infty,Y}$.
For $f=Qu$ this gives $\langle K_qf,u\rangle_H=\|Qu\|_H^2>0$ and
hence $K_qf\ne0$.

The Fourier support of $K_qf$ is compact in the flat space. Apply the
same injectivity and analyticity argument for $A_k$ as in the previous
section, now to $K_qf$. The analytic output is nonzero, and multiplication
by $m$ leaves a nonzero compactly supported function. Its Fourier
support cannot also be compact. Thus $B_\infty f\notin V_{\infty,Y}$
and $QB_\infty Q\ne0$. This proves the block is present at the operator
level. Its scalar trace may still vanish.

## The domain of the nuclear factorization

Page 515 names the proposed smaller space as
$E_1=E=|\cdot|^{1/2}H^{0,\mathrm{cont}}(\Gamma_S,\mathcal S_{00}(\mathbb A_{\mathbb Q,S}))$.
The surrounding factorization claim is made for the operator
$A=R_\rho A(\varphi)$ on the weighted theta space
$E_2=W^{s,2}_{1/2}H^{0,\mathrm{cont}}(\Gamma_S,\mathcal S_0(\mathbb A_{\mathbb Q,S}))$.
Lemma C.3.2.2 would use the continuous injection $T:E_1\to E_2$ and a
nuclear $A_0:E_2\to E_1$ with $A=T A_0$. Here $T$ is the proposed
inclusion of the theta image, and on its range $A_0$ would be the
corestriction $T^{-1}A$. Inclusion of the image in $T(E_1)$ and
nuclearity in the smaller topology are separate requirements. The
orthogonal projector of Definition 11.2.1.3, p. 489, is a map onto a
weighted Hilbert closure. It does not occur as a map in the statement
of Lemma C.3.2.2. [Source, pp. 489, 515 and 695](https://math216.wordpress.com/wp-content/uploads/2026/11/the-music-of-the-primes.pdf#page=515)

At the real place, Theorem 5.3.2.1 and Definition 5.3.4.1 require
$\mathcal S_{00}(\mathbb R)$ to be flat at the origin, meaning all
derivatives vanish there. The theta map amounts to taking the even
part, up to normalization. Removing the half twist therefore sends
$E_1$ into even Schwartz functions flat at zero. The inherited
Schwartz topology maps continuously into $H=L^2(w(r)dr)$, by the
Schwartz bounds at infinity and the local integrability of $w$ at
zero. The fixed weighted Paley-Wiener level $V=V_{\infty,Y}$ consists
of restrictions of entire even functions. A function analytic at
zero with all its derivatives zero there is identically zero. Thus
$E_1$ and $V$ intersect only at zero in this common chart.
[Source, pp. 243, 259 and 263–264](https://math216.wordpress.com/wp-content/uploads/2026/11/the-music-of-the-primes.pdf#page=243)

## An output outside the stated factorization space

Take the previous real-place witness $f=C(h_0'')$ with $h_0$ even,
nonnegative, smooth and nonzero, with compact support in
$(-2,-1)\cup(1,2)$. This input belongs to the manuscript's core as well.
For $F=\mathbb Q$ and $S'=S=\{\infty\}$, the transition in (7.3.2.13)
is the identity. The additive preimage $f/2$ satisfies
$(f/2)(0)=0$, $\widehat{f/2}(0)=0$, and has Fourier support in
$[-2,2]\subset[-4,4]$. These are the conditions in (7.3.2.12)–(7.3.2.15).
Summation over the two $S$-units gives $\Phi_{\mathbb Q,S}(f/2)(r)=f(r)$.
Multiplying by $r^{1/2}$ gives an element of the source's weighted
invariant level in (11.2.1.6) at $a=1/2$. The same radius function belongs
to the Atlas level $V$ with its additional strip weight. Identifying
the two completed Hilbert spaces or their orthogonal projections would
require a separate argument. [Manuscript, pp. 355 and 488](https://math216.wordpress.com/wp-content/uploads/2026/11/the-music-of-the-primes.pdf#page=355)

The upper frequency gate satisfies $K_q f=f$. With the Fourier
convention used above,
$$
f''(0)=-4\pi^2\int \xi^2 h_0''(\xi)\,d\xi
      =-8\pi^2\int h_0(\xi)\,d\xi\ne0.
$$
For $g=A_kK_q f$ in the radius chart, differentiating the dilation
formula twice gives
$$
g''(0)=f''(0)\int k(v)e^{-5v/2}\,dv
      =6 f''(0)M_h(-5/2)\ne0.
$$
The last factor is positive since $h$ is nonnegative and nonzero.
For the upper-only spatial mask $m_+$, $m_+=1$ near zero. Thus
$(B_\infty f)''(0)=g''(0)\ne0$, so the output fails the origin
condition of $E_1$. The same witness works for $B_\infty P$ because
$Pf=f$.

It follows that identifying $A$ with the displayed upper-only local
action $B_\infty$, or with $B_\infty P$ on a space containing its
fixed level, cannot give the asserted factorization through the stated
theta-image inclusion. This obstruction concerns the range of the
displayed operator. The compact-log mask vanishes near zero, so the
same witness gives no range obstruction for it. A different map for
$R_\rho$, or a summed identity using a different lift, requires a
separate identification and proof.
[Scope of the displayed kernel](#the-lift-required-by-the-nuclear-trace-reduction)

## Where the source specifies the truncation

| Location | Map specified |
| --- | --- |
| Def. 9.3.3.1, p. 427, and Def. 10.4.1.3, p. 457 | The global geometric truncation applies the orthogonal projection $P_a^{\mathrm{geom}}$ and then multiplies by a cutoff $M_\rho$ supported away from zero. |
| (11.2.1.8)–(11.2.1.10), p. 489 | The condensed global operator is $M_\rho P_a^{\mathrm{geom}} A(\varphi)Q^{\mathrm{PW}}_{S,\Lambda_1,a}$. The Paley–Wiener projection acts on the input. |
| §12.3 and footnote 2, p. 514 | The global-to-local section contains a heading and a placeholder. The footnote proposes an upper spatial cutoff and a separate lower spatial endpoint. |
| pp. 515–517 | Page 515 states the quotient factorization through the polar-free theta image. Step II gives the additive lift $R_\rho A_{\widetilde\varphi}=P_{\rho,\lambda}A_{\widetilde\varphi}\widehat P_{\rho,\lambda'}$ with upper-only spatial and frequency multipliers. |

The displayed local product contains no copy of the global geometric
projection. The witness above tests the source-domain input against that
explicit local product. To identify the actual quotient trace, one needs
a map that transports the global condensation to a local quotient
operator and specifies the fate of $P_a^{\mathrm{geom}}$ and
$Q^{\mathrm{PW}}_{S,\Lambda_1,a}$. Page 520 refers back to §12.3 for this
comparison. The pinned text does not supply the map there.
[Manuscript, pp. 427, 457, 489 and 514–520](https://math216.wordpress.com/wp-content/uploads/2026/11/the-music-of-the-primes.pdf#page=514)

## Nuclear factorization with a compact spatial mask

At the real place the smooth compact-log mask $m_c$ permits a nuclear
factorization through the polar-free space in the radius chart. For the
upper-only mask $m_+$, the same construction works through the larger
space of even Schwartz functions. Write $E_m$ for the respective
space with its inherited Schwartz topology, and $T_m:E_m\to H$ for
restriction to the positive half-line. This inclusion is continuous
since $w$ is integrable at zero and has at most polynomial growth
at infinity.

Use the even Fourier expansion in the output variable from the
[real-place kernel calculation](#the-real-place-orbital-diagonal).
On $[0,R]$ for $R>4$, write
$J(r,s)=\sum_{n\ge0}d_n(s)\cos(\pi nr/R)$, absorbing the Fourier
normalization in $d_n$. For each $N$, differentiation of the kernel
gives $|d_n(s)|\le C_N(1+n)^{-N}(1+s)^{-N}$. Choose an even smooth
cutoff $\chi$ supported in $(-R,R)$, equal to one on the output
support of $J$. For $m_c$ choose $\chi$ zero near zero as well. Set
$$
u_n(r)=\chi(r)\cos(\pi nr/R),\qquad
\ell_n(f)=\int_0^\infty d_n(s)f(s)\,ds .
$$
The norm $\delta_n=\|\ell_n\|_{H^*}$ decreases faster than any power
of $n$. Each Schwartz seminorm of $u_n$ grows at most polynomially.
Hence $\sqrt{\delta_n}u_n$ is bounded in $E_m$,
$\ell_n/\delta_n$ is bounded in $H^*$ when $\delta_n>0$, and
$\sum_n\sqrt{\delta_n}<\infty$. Omitting the zero terms, this is a
nuclear representation of $A_m:H\to E_m$, given by
$A_m f=\sum_n\ell_n(f)u_n$. It satisfies $T_m A_m=B_m$ for
$B_m=M_m A_k K_q$.

For the orthogonal projection $P=P_{\infty,Y}$, the trace of the
Atlas compression can therefore be transferred using $A_mP$ and
$T_m$. The common nuclear series gives
$$
\operatorname{Tr}_H(P B_m P)
 =\operatorname{Tr}_H(B_m P)
 =\sum_n\ell_n(P T_m u_n),
\qquad
\operatorname{Tr}_H(B_m)=\sum_n\ell_n(T_m u_n).
$$
Both series converge absolutely. This identifies the exact place
where the input projection enters the transferred trace. For $m_c$
the output factors are flat at zero and the transfer uses the stated
polar-free space. For $m_+$ the transfer uses even Schwartz factors
with no flatness requirement. Evaluating the scalar contribution
requires bounding the difference of these two series.

## Level preservation before the spatial cutoff

Write $D=A_kK_q$, $P=P_{S,Y}$, and $\mathcal F$ for the even Fourier
transform. This section concerns the fixed rational, trivial-angular test
with $S=\{\infty\}$ or $S=\{\infty,2\}$. In the radius chart
$U_vf(r)=e^{-v/2}f(e^{-v}r)$ and $A_k=\int k(v)U_v\,dv$.
The dilations commute with the dyadic fold $T$ from the
[weighted quotient construction](S_LOCAL_WEIGHTED_QUOTIENT.md#the-trivial-angular-core).
For the real place alone use $T=I$.

Write a core input as $T\mathcal F^{-1}h$, with $h$ supported in $[-Y,Y]$
and $h(0)=\int h=0$. The frequency gate sends its unfolded profile to
$h_q=T^{-1}M_qTh$. At the real place $h_q=qh$. At two places,
$$
h_q(r)=q(r)h(r)+(q(r)-q(2r))\sum_{j\ge1}h(2^j r).
$$
The second term is zero near the origin, where $q$ is constant, and the
sum has uniformly finitely many terms on its remaining support. Thus
$h_q$ is smooth and even, supported in $[-Y,Y]$, and $h_q(0)=0$. Its
integral can change. After convolution the unfolded frequency profile is
$$
h_D(\xi)=\int k(v)e^{v/2}h_q(e^v\xi)\,dv,\qquad
h_D(0)=M_k(1/2)h_q(0),\qquad
\int h_D=M_k(-1/2)\int h_q .
$$
Both Mellin values vanish for the fixed test. Moreover,
$\operatorname{supp}k\subset[a,b]\subset(0,\infty)$ gives
$\operatorname{supp}h_D\subset[-e^{-a}Y,e^{-a}Y]$.
Thus $D$ maps the core into itself. The weighted bounds for $K_q$ and the
compactly supported dilation average extend this to the closed level,
so $DP=PDP$. The spatial multiplication that follows $D$ can still
leave the level. [Fixed test and moments](GEOMETRIC_TRACE_COMPARISON.md)

## Trace reduction with the two projections

On the global side let $G=P_a^{\mathrm{geom}}$ and $Q_g=Q^{\mathrm{PW}}$.
Definition 11.2.1.3 puts the range of $Q_g$ inside the closed global
theta submodule, and §10.4 states that this submodule is invariant
under $A(\varphi)$. Therefore $G A(\varphi)Q_g=A(\varphi)Q_g$.
For the trace-class condensation, cyclicity removes the need to
transport $G$ separately:
$$
\operatorname{Tr}\!\left(M_\rho G A(\varphi)Q_g\right)
 =\operatorname{Tr}\!\left(Q_g M_\rho A(\varphi)Q_g\right).
$$
[Manuscript, pp. 456 and 488–489](https://math216.wordpress.com/wp-content/uploads/2026/11/the-music-of-the-primes.pdf#page=456)

For any proposed local action $MRDP$, if both $MRDP$ and $MDP$ are trace
class, cyclicity gives
$$
\operatorname{Tr}(MRDP)-\operatorname{Tr}(PMDP)
 =\operatorname{Tr}\!\left(PM(R-I)DP\right).
$$
This vanishes whenever $R$ fixes the level, by $DP=PDP$. In particular,
$\operatorname{Tr}(MDP)=\operatorname{Tr}(PMDP)$ for the real-place
masks and for the two-place compact-log mask, using their local
trace-class bounds. The real-place witness above gives $MDP\ne PMDP$
for both real-place masks. The all-input orbit trace instead compares
$MD$ with $PMDP$ and leaves the complementary block described above.

If $R$ is defined as the orthogonal projection on the full local theta
closure in the Atlas radius norm, then $R=I$ for these two choices of $S$.
For a smooth compactly supported $u$ on the positive ray, correct its
integral by subtracting $(\int u)b_L$, where
$b_L(r)=L^{-1}\eta(r/L)$, $\eta\in C_c^\infty(1,2)$, and $\int\eta=1$.
The squared weighted norm of $b_L$ is
$O(L^{2\alpha-1}(1+\log^2 L))$. The corrected functions extend evenly as
Schwartz functions with both origin conditions. At two places tensor
with $\mathbf 1_{\mathbb Z_2^\times}$, which retains just one dyadic
dilate on the positive norm section. This proves density in $H$.
The global and local projections act on their respective spaces.

## Where the Euler-factor degeneration converges

At $S=\{\infty\}$ the tensor in (11.3.1.1) with finite factors
$\mathbf 1_{\mathbb Z_p}$ sends an even real input (with the two signs
absorbed in its normalization) to $Jf(r)=\sum_{n\ge1}f(nr)$ in the
untwisted radius chart. For a finite set $E$ of primes, §11.3.1's
replacement $\mathbf 1_{\mathbb Z_p}\mapsto\mathbf 1_{\mathbb Z_p^\times}$
keeps exactly the integers with no prime divisor in $E$. Denoting the
result by $J_Ef$, for increasing exhaustive $E$,
$$
J_E f(r)=\sum_{(n,\prod_{p\in E}p)=1}f(nr)\longrightarrow f(r),
$$
locally uniformly for $r>0$ by Schwartz decay. This identifies the
source operation on the test functions. [Manuscript, pp. 491–494](https://math216.wordpress.com/wp-content/uploads/2026/11/the-music-of-the-primes.pdf#page=491)

The uncut sequence can be unbounded in the Hilbert norm. Fix a
critical-line zeta zero $s_0$ and write
$L_{s_0}(u)=\int_0^\infty u(r)r^{s_0-1}\,dr$.
It is continuous on $H$ by Cauchy–Schwarz, since
$\int_0^\infty dr/(r w(r))<\infty$. For a real PW core input,
Poisson summation and $f(0)=\widehat f(0)=0$ give rapid decay of
$Jf$ at zero and infinity. The same holds for $J_E f$, a finite
linear combination of dilates of $Jf$. Mellin integration on
$\Re s>1$, followed by analytic continuation to $s_0$, gives
$$
L_{s_0}(J_E f)
 =\zeta(s_0)\prod_{p\in E}(1-p^{-s_0})L_{s_0}(f)=0 .
$$
[Hardy and Littlewood, critical-line zeros](https://personal.math.ubc.ca/~gerg/teaching/592-Fall2018/papers/1916.Hardy.pdf)

For any $Y>0$ choose a core $f$ with $L_{s_0}(f)\ne0$ as follows.
A smooth even test supported away from zero with integral zero
can have nonzero $L_{s_0}$ because $r^{s_0-1}$ is nonconstant.
Smooth frequency truncations approach this test in the Schwartz
topology and retain zero Fourier value at zero. Correct their
physical value at zero by subtracting a multiple of one fixed
even band-limited Schwartz function with value one at zero and
zero integral. A sufficiently large truncation retains the nonzero
Mellin value. A dilation places its Fourier support in $[-Y,Y]$,
multiplying the Mellin value by a nonzero constant.

For this $f$, any bounded subsequence of $J_E f$ in $H$ would have
a weakly convergent subsequence. Its weak limit would equal $f$
by local uniform convergence and testing against compactly
supported smooth functions away from zero. Continuity of $L_{s_0}$
would then give $L_{s_0}(f)=0$. Hence $\|J_E f\|_H\to\infty$.
In contrast, for each fixed compact-log multiplier $M$,
$MJ_E f\to Mf$ in $H$ by local uniform convergence. The latter
estimate concerns individual vectors. A trace transfer from §11.3
to §12.4 would require an estimate for the summed diagonal or
trace-class operators with the cutoff already applied.
[Global-to-local comparison, Issue #7353](https://github.com/mccorvie/riemann-masullo/issues/7353)

### What the printed restriction determines

On the rational real-place core with the finite ball factors, the
restriction in (11.3.1.1) and pp. 492–493 has Mellin multiplier $p_E(s)$.
Represent $J_E f$ and $Jf$ in the log chart by multiplication by
$e^{t/2}$ after putting $r=e^t$. The restriction is then $L_E$, with
coefficient $\mu(d)/\sqrt d$ for each dilation by $d$ in its expansion.
Inserting it on the output of $Q_g$ before spatial multiplication,
and commuting it with the uncut convolution $A_k$, gives precisely
$CL_EQ_g$ on that core and by bounded extension for each finite $E$.

Equation (11.3.1.4), p. 494, uses successive differences of stratum
indicators on the **ideles** and calls for lifts from the successive
Paley–Wiener subquotients. Multiplication by a stratum indicator on a
global idele class requires a lift: for nonempty $E$, a representative
with unit components in $E$ and its rational multiple by $q\in E$
have the same class and different indicator values. Section 12.3,
p. 514, does not specify the lift or place the restriction between
$Q_g$ and the spatial cutoff. The local action in (12.4.1.8)–(12.4.1.10)
also has a Fourier gate. The proof on p. 520 compares integrated,
smoothed diagonals. The core restriction identity leaves that operator
and trace identification open.

The support of the fixed test contains norm $2$, so the requirement
$|K|\subset(1/T,T)$ and $T<N(\mathfrak p_v)$ outside $S$ on p. 520
forces $2\in S$. The minimal admissible choice over $\mathbb Q$ is
$S=\{\infty,2\}$. The outside-$S$ arithmetic product therefore
excludes the factor $1-2^{-s}$ that appears in the real-place prime
prefix for $X\ge2$. Changing this one factor leaves the two-place
kernel, its Fourier gate and the Haar normalization to be accounted for.
[Manuscript, pp. 492–494](https://math216.wordpress.com/wp-content/uploads/2026/11/the-music-of-the-primes.pdf#page=492) ·
[Local cutoff, pp. 514–517](https://math216.wordpress.com/wp-content/uploads/2026/11/the-music-of-the-primes.pdf#page=514) ·
[Global comparison, p. 520](https://math216.wordpress.com/wp-content/uploads/2026/11/the-music-of-the-primes.pdf#page=520) ·
[Fixed test and its prime term](GEOMETRIC_TRACE_COMPARISON.md#a-test-with-two-vanishing-moments-and-a-nonzero-prime-term)

## Projected kernel at the real place

On $V_{\infty,Y}$, flat Fourier inversion and $w\ge 1$ give continuous
evaluation in operator norm with a uniform bound $C_Y$ by
Cauchy–Schwarz on the fixed band. The Riesz representatives are the
evaluation vectors $e_r$. The two chosen masks are nonnegative.
With $c=\sqrt m$, we have $c$ continuous and
$\int |c|^2 w\,dr<\infty$ even for the fixed upper-only real mask.
The level operator $D|_V$ is bounded by level preservation. These are
the analytic inputs of the public `sLocalTrace_projectedCutoffKernel`
for this Atlas model. Taking the trace of the resulting rank-one
integral, with the inner product linear in the second variable, gives
$$
\operatorname{Tr}_H(PMDP)
 =\int_0^\infty m(r)\langle e_r,D e_r\rangle_H\,w(r)\,dr .
$$
The diagonal is absolutely integrable since its integrand is bounded
in absolute value by $m(r) C_Y^2\|D|_V\|w(r)$. This is an analytic
specialization. The [Lean application candidate](../evidence/AtlasRealProjectedKernel.lean)
states the target on the positive ray and takes the evaluation bounds
and level invariance as inputs. Its first line imports the upstream
kernel theorem. [Upstream kernel theorem](https://github.com/mccorvie/riemann-masullo/pull/7498)

The Windows 4.36.0 attempt used compiler commit
`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, Mathlib
`fc4f59e577feb1a4956671bc04ac18aaaf8cd842`, and lock SHA-256
`cd7d2b7afecd00b17f4465bb2b939ac29d21f7a276556e10e94984e8a827941e`.
The target source matches the merged theorem's file and the archived
CI seed at `b7fecde`. After cache restoration, the direct import
stopped reading `Interval.olean.private`. A reduced-import replay
of the upstream source stopped reading `Cycle.olean.private`.
The final direct retry exited 1 while reading
`Barrelled.olean.server` with `Invalid argument`. The diagnostics
occur before the application elaborates.

The December 4 monitored Windows retry used the same archived imports
and `lean.exe -j 1`. It hit the 240-second limit with empty stdout
and stderr. In 78 samples, Lean peaked at 4.26 GiB of private memory
and 194 MiB of resident working set. Windows reported as little as
449 MiB of free physical memory and 1.59 GiB of free virtual memory.
Lean used 14.2 seconds of CPU by the last sample. The memory pressure
and timeout are observed. The run does not establish a memory leak
or a result for the candidate proof.

The Windows sample record is
`outputs/rh-proof-value/proof-composition/atlas-projected-kernel-memory-20261204-201030.json`
with SHA-256
`b6979cdafcd011026323bdccd12693190aab9238ce07f77f6b2fb4c57831a49e`.

The Windows retry used source SHA-256
`9ec7a38e25543019f81357bb36de3e99b77d1b54b4ec4a0e348943d9d6c3a469`.
The final native log has SHA-256
`625b7bd89940dcafaa7abbc50b4f09a9a6c12631b0bb73bdfcb1a4fe1c672f09`.
Both native and reduced-import logs are in the existing
`outputs/rh-proof-value/proof-composition/` evidence directory.

Colab Linux rebuilt 37 pinned upstream modules using the project's
Lake options and the same Lean and Mathlib commits as Windows. The
replay omitted only the `public import RiemannMasullo.Ch12_TraceGeometric.Sec4`
line from `Sec4_Isolated.lean`. It kept the upstream theorem statement
and proof body unchanged. Running `lean -j 1 AtlasRealProjectedKernel.lean`
against that tree reached the Atlas proof and exposed a type mismatch
in rewriting the nuclear operator packaged for `hilbertTrace`.
An explicit `Subtype.ext` equality transports the upstream trace
along the equality of the two underlying operators.

The corrected application exited 0 on Colab. Both
`RiemannMasullo.Isolated.sLocalTrace_projectedCutoffKernel` and
`Atlas.realProjectedCutoffKernel` report the axioms `propext`,
`Classical.choice`, and `Quot.sound`. The corrected Atlas source
SHA-256 is `f6bd1649631612e557d7f6051bebe20bfb02a1fe5d6880ef94fbc171bd3882bc`.
The [archived Colab receipt](../evidence/projected-kernel-colab-fixed.json)
matches the runtime SHA-256
`33030993f424d8829ba91dc338b0f6a42bcac73d972ea78dc5652c08942e3e8e`.
This verifies the conditional positive-ray compression theorem
against the reduced import tree. The full upstream import replay,
native Windows replay of the corrected source, and global-to-local
trace transfer remain open.
The receipt's RSS field is Python's RUSAGE_CHILDREN high-water mark
across completed child processes. The 6.12-second wall time measures
the final Lean invocation.
[Colab replay notebook](https://colab.research.google.com/drive/18rCY_2FrYEFlEbPlSJ8kw2CjR51PfHCP#scrollTo=QD8JFVG2M7u-)

## Projected trace transfer at a fixed compact cutoff

Work at the real place in the normalized rational trivial angular
chart with $H=L^2(W(t)dt)$ and the fixed compact-log mask $M$.
Write $C=M A_k$, $Q_g$ for the manuscript's global PW projection,
and $P$ for the local weighted PW projection at the fixed bandwidth.
The two traces to compare in this chart are
$T_g=\operatorname{Tr}(C Q_g)$ and
$T_l(q)=\operatorname{Tr}(C K_qP)$.
The global geometric projection and the local left compression have
already been accounted for by the [trace reduction](#trace-reduction-with-the-two-projections).

Periodize the smooth kernel $m(t)k(t-s)$ in its output variable on a
larger interval and multiply the output Fourier modes by a fixed
smooth compactly supported taper equal to one on $\operatorname{supp}m$.
This gives $C=\sum_n u_n\otimes\ell_n$, where all $u_n$ have a common
compact log support, $\sup_n\|u_n\|_H<\infty$, and $\ell_n(F)=\int
d_n(s)F(s)\,ds$. The functions $d_n$ have a common compact support
and their smooth seminorms are $O_N((1+|n|)^{-N})$ for every $N$, by
integration by parts in the periodic coordinate. In particular each
of the following three series converges absolutely:
$$
\begin{aligned}
T_g&=\sum_n\ell_n(Q_g u_n),&
T_l(q)&=\sum_n\ell_n(K_q P u_n),\\
T_l(\mathrm{sharp})-T_l(q)&=\sum_n\ell_n((I-K_q)P u_n).
\end{aligned}
$$
The matching sharp frequency gate fixes the local level. Thus
$\sum_n\ell_n((Q_g-P)u_n)$ is the difference with that gate, and the
last displayed series is the separate smooth-gate correction. If the
upper mask lies in $[0,1]$ and differs from the sharp mask only in
frequency strips of total length $2\varepsilon$ within the band, the
correction is $O(\sqrt{\varepsilon})$ even in trace norm at fixed
$M,k,Y$. Indeed each log row is a flat additive pairing against a
smooth annular function $g_n$, with $\|\widehat g_n\|_\infty$ rapidly
decreasing in $|n|$ by its $L^1$ bound. Apply Cauchy–Schwarz on the
transition strips to the flat Fourier transform of $PF$, whose
$L^2$ norm is bounded by a constant times $\|F\|_H$ since $w\ge1$.
Summing the bounds for $\|u_n\|_H\|\ell_n(I-K_q)P\|$ gives the rate.

### Transport as a functional

Let $J$ denote rational theta periodization in the half-density log
chart and $J^\circ$ its centered version on smooth annular sources.
For a log source $F$ put $f(r)=r^{-1/2}F(\log r)$ and
$\nu(F)=\int_0^\infty f(r)\,dr$. Thus
$J^\circ F(t)=e^{t/2}\sum_{j\ge1} f(je^t)-\nu(F)e^{-t/2}$.
For each row $\ell_n$, use the inverse-zeta contour from the public
dual-row calculation. In the shifted Mellin variable its functional is
$$
\Lambda_n(G)=\frac{1}{2\pi i}\int_\Gamma
   \frac{\mathcal M G(s)}{\zeta(s)}
   \left(\int_{\mathbb R} d_n(v)e^{(1/2-s)v}\,dv\right)ds .
$$
Here $\mathcal M G(s)=\int G(t)e^{(s-1/2)t}dt$.
The safe contour lies strictly inside the weight strip and has a
polynomial reciprocal-zeta bound and bounded length per unit height.
The norms of the Mellin evaluations are uniformly bounded there.
Integration by parts in $v$ gives rapid vertical decay with constants
$O_N((1+|n|)^{-N})$ in each fixed derivative bound of $d_n$.
Consequently $\|\Lambda_n\|_{H^*}=O_N((1+|n|)^{-N})$.
On a polar-free theta source $JF$, cancellation of $\zeta$ and
Mellin inversion give $\Lambda_n(JF)=\ell_n(F)$. The annular
centering also satisfies $\Lambda_n(J^\circ F)=\ell_n(F)$.
For this extension, subtract from the radius source a normalized
integral bump dilated to infinity, as in the public construction.
The centered bump tends to zero in $H$ by the translation bound
$O((1+|v|)e^{-(1/2-\alpha)v})$, and its source misses the support
of each fixed $d_n$ eventually. The cutoff row must be transported
as a functional. The true global row in $T_g$ is still $\ell_n Q_g$.
[Public dual-row construction](https://github.com/mccorvie/riemann-masullo/issues/7353#issuecomment-7240174535)

### Uniform tails after recovering compact columns

For a finite prime set $E$, define
$L_E=\prod_{p\in E}(I-p^{-1/2}\tau_{-\log p})$, with
$\tau_v F(t)=F(t-v)$, and $\beta_E=\prod_{p\in E}(1-p^{-1})$.
Let $\chi$ be a compact-log observer equal to one on the common support
of the $u_n$. If $a>0$ is the lower radius of its support and $b$ bounds
the upper radii of the $u_n$, the cutoff $\chi L_E J^\circ u_n$ only
uses integers $j\le b/a$ in the sieved sum, plus the explicit centered
term. For all $E$ the resulting $H$ norms are bounded uniformly in
$n,E$ because the sum has a fixed finite number of bounded terms.
Once $E$ contains each prime at most $b/a$, the only surviving integer
is one and
$$
\chi L_E J^\circ u_n
=u_n-\beta_E\nu(u_n)\chi e^{-t/2}.
$$
In particular, for the family with local input projection retained,
$$
\begin{aligned}
a_{E,n}^{\rm cent}
 &=\ell_n(K_qP\,\chi L_E J^\circ u_n),\\
a_n&=\ell_n(K_qP u_n),\\
\sum_{|n|>N}|a_{E,n}^{\rm cent}|
 &\le C_q\sum_{|n|>N}\|\ell_n\|_{H^*}.
\end{aligned}
$$
Each term tends to $a_n$, and the displayed tail tends to zero
uniformly. In fact the entire operator
$\chi L_E J^\circ C K_qP$ differs from $C K_qP$, after the
finite-prime threshold, by the rank-one operator
$-\beta_E(\chi e^{-t/2})\otimes(\nu C K_qP)$.
The functional $\nu C$ is bounded by compact support. The series
defining $J^\circ C$ is nuclear since centered periodization on the
common annulus is bounded by a constant times the $C^1$ norm of the
source, which grows at most polynomially for $u_n$. This bound follows
from the Riemann sum error after subtracting the mean at zero and the
explicit $1/r$ tail at infinity. Thus the convergence also holds in
trace norm, at rate $O(\beta_E)$. The inverse products are bounded
below by arbitrarily long harmonic sums as $E$ exhausts the primes,
so $\beta_E\to0$.

### First obstruction for the global input projection

The preceding uniform estimate is for the centered source columns.
For removal after the compact spatial cutoff, write $a$ for the lower
radius of the support of the observer $\chi$ and $b$ for the upper
radius of the support of $M$. Expanding the finite product gives
$$
\chi L_E C Q_g
=\sum_{\substack{d\le b/a\\d\mid\prod_{p\in E}p}}
\frac{\mu(d)}{\sqrt d}\,\chi\tau_{-\log d} C Q_g.
$$
This operator is stationary once $E$ contains all primes up to $b/a$.
Its constant value retains the small squarefree dilates.

For the fixed compact mask $m_c$ and $\chi=1$ on its support, the
stationary operator differs from $CQ_g$. At $r=3/2$ its difference
from $CQ_g$ on a core input $G$ has just the term
$-2^{-1/2}(CQ_gG)(\log 3)$, since $dr>4$ for $d\ge3$. Take $G$
to be the half-density theta profile of an even Schwartz $f$.
Construct its Fourier profile $b(u)$ for $u>0$ by starting with
$k(\log(3u))$ and subtracting its integral times a mass-one smooth
bump supported in $(1/8,1/4)$. Extend evenly. The resulting $b$
vanishes at zero, has zero integral, and is supported inside the
level $Y=4$. On the support of $k(v)$, $e^v/3$ lies in
$[2e^{-1/4}/3,2e^{1/4}/3]$, and $je^v/3$ is strictly above that
interval for $j\ge2$, since $e^{1/2}<2$. Poisson summation and the
two origin conditions give
$$
(A_kG)(\log 3)
=\int k(v)(3e^{-v})^{-1/2}\sum_{j\ge1} b(je^v/3)\,dv
=\int (3e^{-v})^{-1/2} k(v)^2\,dv>0.
$$
Here $Q_gG=G$ and $m_c(3)>0$. Continuity gives the difference
on an open interval, hence also in the Hilbert space.

Removal before the spatial cutoff gives $C L_E Q_g$,
since $L_E$ commutes with $A_k$. Its trace terms are
$a_{E,n}^{g}=\ell_n(L_E Q_g u_n)$.
The exact difference of these two trace-class operators is
$C L_E Q_g-\chi L_E C Q_g=\chi[M,L_E]A_kQ_g$,
where $[M,L_E]=ML_E-L_EM$ and $\chi M=M$. In particular the
[RH-based subsequence divergence](S_LOCAL_LEFTMOST_SINGULARITY.md#using-the-external-riemann-hypothesis)
of the pre-cutoff trace also holds for the trace of this commutator:
the post-cutoff trace is eventually constant. This rules out moving
the Euler removal across the spatial cutoff with a vanishing trace
error in the fixed real-place model.

The row convergence follows on genuine global source inputs $JF$
before projection by local uniform convergence on the row annulus.
There is a trace-class candidate for their limit,
$B_{\rm dual}=\sum_n u_n\otimes(\Lambda_n Q_g)$.
On every genuine global PW core vector $JF$, it acts as $CF$ by
the dual row identity.

This gives finite-head convergence for the pre-cutoff Euler family in
a basis of global core vectors. In the rational trivial angular type,
each global core vector is $JF$ for an even Schwartz source. Finite
unit-invariant tensors are linear combinations of ball tensors, whose
rational theta profiles are periodizations of real dilates. The
adelic origin and integral constraints give the real source's two
polar conditions. Choose an orthonormal basis $(e_j)$ of
$\operatorname{ran}Q_g$ by Gram–Schmidt on a countable dense set of
these core vectors, so each $e_j=JF_j$. For every fixed $j$ the global
diagonal obeys
$$
\langle e_j,C L_E Q_g e_j\rangle_H
\longrightarrow \langle e_j,B_{\rm dual}e_j\rangle_H .
$$
Indeed the input radius stays in a compact annulus when sampled by $C$.
On that annulus the surviving terms with $n>1$ start at the least prime
omitted from $E$. The Schwartz bounds for the fixed $F_j$ make their sum
tend uniformly to zero. Thus every fixed finite sum of these actual
global diagonal terms converges. Its limit involves the global basis.
Equality with the local projected trace needs the signed projected
pairing comparison below.

The stronger estimate $\sup_E\|\ell_n L_E Q_g\|<\infty$ fails
even for a single nonzero compact smooth row. Fix such a row $\ell$,
a finite prime set $E_0$, and a nonzero polar-free global PW core
vector $h=JF$. The function $g=L_{E_0}h$ decays faster than any
exponential on both log ends by Poisson summation. It is nonzero
since each $I-p^{-1/2}\tau_{-\log p}$ is invertible on flat log
$L^2$ by its Neumann series. The correlation $\ell(\tau_\theta g)$
is nonzero for some $\theta$, since the Fourier transform of the
nonzero compact row is entire and nonzero almost everywhere.
By continuity choose a phase and $\delta>0$ so its phased real part
is at least $c>0$ throughout $[\theta-\delta,\theta]$.

Take $E=E_0\cup\{p:X<p\le e^\delta X\}$ for $X$ large, and
$x_X=\tau_{\log X+\theta}h$. Positive log translations preserve
the fixed PW core by shrinking the source's Fourier support, so
$Q_g x_X=x_X$. The weighted translation bound gives
$\|x_X\|_H\ll X^\alpha(1+\log X)$.
In the expansion of $\ell(L_E x_X)$ over the new primes, the
single-prime terms have a common minus sign. Their phased sum
has magnitude at least $c\sum_{X<p\le e^\delta X}p^{-1/2}
\gg \sqrt X/\log X$ by the prime number theorem. The term with
no new primes is $O_M(X^{-M})$. A product $d$ of $j\ge2$ new
primes contributes at most $C_M X^M d^{-M-1/2}$ by the opposite
tail of $g$. With $N_X\le e^\delta X$ new primes, the sum of
their absolute contributions is bounded by
$$
C_M X^M\sum_{j\ge2}\binom{N_X}{j}X^{-j(M+1/2)}
=O_M(X^{1-M}),
$$
using the exponential bound on the binomial tail. Therefore for
every prescribed $E_0$ these supersets have
$\|\ell L_E Q_g\|\gg X^{1/2-\alpha}/(1+\log X)^2$.
One can choose a nested exhaustive sequence with unbounded row
norms by adjoining the next small prime to $E_0$ before each
new block. Uniform boundedness then gives a fixed vector of the
completed global level on which the row values are unbounded
along that sequence. This leaves open the tail for the specific
diagonal pairings or their signed sum.
[Prime number theorem](https://dlmf.nist.gov/27.2)

At the fixed cutoffs the absolute series can be grouped without
any transport hypothesis as
$$
\begin{aligned}
T_g-T_l(q)
={}&\sum_n(\ell_n-\Lambda_n)(Q_g u_n)\\
 &+\sum_n\bigl[\Lambda_n(Q_g u_n)-\ell_n(Pu_n)\bigr]\\
 &+\sum_n\ell_n((I-K_q)P u_n).
\end{aligned}
$$
The first sum compares the global and dual rows. The second compares
the projected pairings. The last sum is the smooth-gate correction.

There is a direct obstruction to proving transfer by weak operator
convergence in this common chart. Take the Riesz representative $v$
of the critical-line Mellin evaluation used in the preceding witness.
Every member of the global PW range vanishes under this evaluation,
so $Q_g v=0$. The local core contains a test with nonzero evaluation
there, so $Pv\ne0$. The smooth upper gate is positive in the interior
of its fixed band and is injective on that band. The convolution
$A_k$ is injective in flat logarithmic $L^2$ because the nonzero
entire Fourier multiplier has a measure-zero real zero set.
Consequently $D Pv\ne0$, and level preservation makes its additive
representative analytic. The spatial mask is nonzero on an open
interval, so $D Pv$ gives $y=C K_qP v\ne0$. The fixed rank-one
observation $v\otimes y^*$ then gives zero trace against every
operator with right factor $Q_g$, including $C L_E Q_g$, and gives
$\|y\|_H^2$ against $C K_qP$. This tests a particular matrix element.
The unobserved scalar trace could still agree through cancellation.

### Scalar Mellin representation of the projected traces

Use the same compact-log mask, test and projections in the normalized
real-place chart. For $R=Q_g$ or $R=P$ put
$$
\begin{gathered}
D_n(s)=\int_{\mathbb R}d_n(v)e^{(1/2-s)v}\,dv,\qquad
\Phi_R(s)=\sum_n D_n(s)\mathcal M(Ru_n)(s),\\
p_E(s)=\prod_{p\in E}(1-p^{-s}),\qquad
M_k(z)=\int_{\mathbb R}k(v)e^{zv}\,dv.
\end{gathered}
$$
On each closed interior substrip the Mellin evaluations are uniformly
bounded and the $D_n$ decay rapidly in both $|n|$ and
$|\operatorname{Im}s|$. This gives local uniform convergence, holomorphy
and rapid vertical decay of $\Phi_R$. The amplitude can also be
written without the nuclear index:
$$
\Phi_R(s)=M_k(s-\tfrac12)
 \mathcal M\!\left(R\big[m(\cdot)e^{(1/2-s)(\cdot)}\big]\right)(s).
$$
Indeed, evaluate the expansion of $C$ on $e^{(1/2-s)t}$ multiplied
by a compact smooth function equal to one on the common row support.
The cutoff leaves every row unchanged. Direct convolution gives
$\sum_n D_n(s)u_n=M_k(s-\tfrac12)m(\cdot)e^{(1/2-s)(\cdot)}$.
For the fixed test, the Mellin factor is $s(s-1)M_h(s-1/2)$.

Pairing Mellin inversion of $d_n$ with $F\in H$ gives
$\ell_n(F)=(2\pi i)^{-1}\int_\Gamma D_n(s)\mathcal MF(s)\,ds$.
First invert on the line $\operatorname{Re}s=1/2$. Holomorphy and
rapid row decay make the horizontal end terms vanish when moving
to the safe contour. Translation by $-\log p$ multiplies
$\mathcal MF(s)$ by $p^{-(s-1/2)}$, so each factor of $L_E$
gives exactly $1-p^{-s}$. For fixed $E$ this product is bounded
on the contour by a constant depending on $E$. Summability over
$n$ and the polynomial reciprocal-zeta bound then give
$$
\begin{aligned}
\operatorname{Tr}(CL_EQ_g)
  &=\frac1{2\pi i}\int_\Gamma p_E(s)\Phi_{Q_g}(s)\,ds,\\
\operatorname{Tr}(B_{\rm dual})
  &=\frac1{2\pi i}\int_\Gamma \zeta(s)^{-1}\Phi_{Q_g}(s)\,ds,\\
T_g-T_l(q)
  &=\frac1{2\pi i}\int_\Gamma\big(\Phi_{Q_g}(s)-\Phi_P(s)\big)\,ds
     +\operatorname{Tr}\big(C(I-K_q)P\big).
\end{aligned}
$$
In the preceding three-term split the first two integrands are
$(1-\zeta^{-1})\Phi_{Q_g}$ and $\zeta^{-1}\Phi_{Q_g}-\Phi_P$.
Both actual input projections are retained.
[Public dual-row construction](https://github.com/mccorvie/riemann-masullo/issues/7353#issuecomment-7240174535)

#### Obstruction to absolute domination of the scalar integral

Suppose $\Phi_{Q_g}$ is not identically zero. On the interior of a
vertical segment of $\Gamma$, choose $s_*=\sigma+i t_*$ with
$t_*\ne0$ and $\Phi_{Q_g}(s_*)\ne0$. Here $0<\sigma<1$.
Given any finite $E_0$, take arbitrarily large $X$ with
$t_*\log X\equiv\pi\pmod{2\pi}$ and adjoin all primes in
$(X,e^\delta X]$ for fixed sufficiently small $\delta>0$.
On the subsegment $|t-t_*|\le c/\log X$ with fixed small $c>0$,
each new prime satisfies $\cos(t\log p)\le-1/2$. Taking the real part
gives $|1-p^{-(\sigma+it)}|\ge1+\tfrac12p^{-\sigma}$. The old
factors have a fixed positive lower bound, and the prime number
theorem yields
$\sum_{X<p\le e^\delta X}p^{-\sigma}\gg_\delta X^{1-\sigma}/\log X$.
[Prime number theorem](https://dlmf.nist.gov/27.2.E3)

The amplitude is bounded away from zero on the shrinking subsegment.
The integral of $|p_E\Phi_{Q_g}|$ there is bounded below by a positive
constant depending on $E_0$ times
$$
\frac{1}{\log X}\exp\!\left(c_1\frac{X^{1-\sigma}}{\log X}\right),
\qquad c_1>0 .
$$
Subtracting the fixed integrable term $\zeta^{-1}\Phi_{Q_g}$ preserves
unboundedness of the absolute integrals. Adjoining the next small
prime before choosing each new block produces a nested exhaustive
schedule with these unbounded absolute integrals. Thus, for a nonzero
amplitude, uniform absolute domination can fail even after summing
the nuclear rows. Nonvanishing for the fixed test remains open.
The estimate concerns absolute integrals on the chosen contour.
The complex integral can still converge through cancellation.

The identity projection gives an exact control with the same $m$ and
$k$. In that case $\Phi_I(s)=M_k(s-1/2)\int m\not\equiv0$ by Fourier
uniqueness. For each positive integer $d$, taking the diagonal in the
same absolutely summable expansion gives
$\operatorname{Tr}(C\tau_{-\log d})=k(\log d)\int m$.
In fact the shifted row kernel is $m(t)k(t-v+\log d)$, so that the
sign of the log shift on its diagonal is positive. Since the test is
supported in $(0,\log3)$ and $k(\log2)=-1/4$, expanding the finite
product gives
$$
\operatorname{Tr}(C L_E)
=\left(\int_{\mathbb R}m(t)\,dt\right)
 \sum_{d\mid\prod_{p\in E}p}\frac{\mu(d)}{\sqrt d}k(\log d)
=\frac{\mathbf 1_{\{2\in E\}}}{4\sqrt2}\int_{\mathbb R}m(t)\,dt .
$$
Here $\mu$ is the Möbius function. The absolute contour integrals are
unbounded along the indicated schedules, while the signed traces are
eventually constant. This control uses the identity input projection.
[Fixed test and support](GEOMETRIC_TRACE_COMPARISON.md)

The remaining Euler comparison is the signed integral of
$(p_E-\zeta^{-1})\Phi_{Q_g}$. Its convergence would give the dual
trace limit. Identifying that limit with the original global and local
traces requires the two pairing comparisons above.

### Removing zeta zeros from the global amplitude

Write $\Omega_\alpha=\{s:|\operatorname{Re}s-1/2|<\alpha\}$, with
$\alpha=1/8$ for the fixed test. If $\rho\in\Omega_\alpha$ is a
zeta zero of multiplicity $m_\rho$, then
$$
(\mathcal M G)^{(j)}(\rho)=0
\qquad(G\in\operatorname{ran}Q_g,\quad 0\le j<m_\rho).
$$
On each polar-free global core vector this follows from
$\mathcal M(JF)=\zeta\,\mathcal M F$, with $\mathcal M F$
holomorphic near $\rho$. The functional
$G\mapsto\int t^jG(t)e^{(\rho-1/2)t}\,dt$ has norm at most
$$
\left(\int_{\mathbb R}
 \frac{|t|^{2j}e^{2(\operatorname{Re}\rho-1/2)t}}{W(t)}\,dt\right)^{1/2},
$$
which is finite because $\rho$ lies in the open strip. Differentiation
under the integral is justified by the same estimate on a slightly
wider closed substrip. The core is dense in the range, so the
vanishing passes to the closure at every indicated order.

Each $D_n\mathcal M(Q_g u_n)$ has a zero of order at least $m_\rho$.
Local uniform convergence of the series for $\Phi_{Q_g}$ gives
local uniform convergence of its derivatives by Cauchy's formula.
Thus $\Phi_{Q_g}^{(j)}(\rho)=0$ for $j<m_\rho$, and
$\Psi_g=\Phi_{Q_g}/\zeta$ extends holomorphically across every
zero in $\Omega_\alpha$. This argument uses the global core and
the open weight strip without a hypothesis on zero locations.

The extension has rapid vertical decay uniformly on each closed
interior substrip. Fix one such substrip and a small $r>0$ so
that a $2r$ enlargement remains in $\Omega_\alpha$. For a point
$s_0$ in the smaller substrip of large height, take $n$ to be the
nearest integer to its imaginary part. The local Jensen, Blaschke
and Harnack estimate in the public contour construction gives
$$
\log|\zeta(s)|^{-1}\le C\log(2+|n|)
 +\sum_{\rho\in Z_n}\log^+\frac{6}{|s-\rho|},
 \qquad |Z_n|=O(\log(2+|n|)),
$$
in the disc of radius $2.2$ about $2+in$, with zeros counted
with multiplicity in $Z_n$. Decrease $r$ if needed so that
$|s-s_0|\le 2r$ lies in that disc. Averaging over
$a\in[r,2r]$ bounds the contribution of each zero to
$\log^+(6/|a-|\rho-s_0||)$ in mean by a constant depending on $r$.
Choose $a$ with the sum at most $O_r(\log(2+|n|))$.
The reverse triangle inequality then gives a polynomial bound
on $1/|\zeta|$ everywhere on $|s-s_0|=a$. Multiply by the rapid
decay bound for $\Phi_{Q_g}$ on the enlarged substrip and apply
the maximum modulus principle to the holomorphic quotient.
Compactness covers the bounded heights.
[Local reciprocal-zeta estimate](https://github.com/mccorvie/riemann-masullo/issues/7353#issuecomment-7240174535)

Consequently for **each fixed** finite $E$ the signed integral
can be moved to any vertical line inside $\Omega_\alpha$:
$$
 T_E-T_D
 =\frac1{2\pi i}\int_{\operatorname{Re}s=\sigma}
     [p_E(s)\zeta(s)-1]\Psi_g(s)\,ds,
 \qquad |\sigma-\tfrac12|<\alpha.
$$
Here $T_E=\operatorname{Tr}(CL_E Q_g)$ and
$T_D=\operatorname{Tr}(B_{\rm dual})$. The rapid decay of the
quotient and the polynomial growth of zeta in the substrip
make the horizontal end integrals vanish. The finite Euler
factor is bounded there with a bound that can depend on $E$.
This deformation establishes neither a bound uniform in $E$
nor an extension across the weight strip's edge.

### Shifted traces and a weighted count of integers

For real $x$ put $A_g(x)=\operatorname{Tr}(C\tau_{-x}Q_g)$.
Expansion of the finite product gives the exact Möbius sum
$$
T_E=\sum_{d\mid\prod_{p\in E}p}
   \frac{\mu(d)}{\sqrt d}\,A_g(\log d).
$$
The Mellin amplitude of $A_g(x)$ on a vertical line is
$e^{-(s-1/2)x}\Phi_{Q_g}(s)$. There is also a direct bound
at the weight exponent. In a row, write
$\ell_n(\tau_{-x}G)=\int d_n(v-x)G(v)\,dv$. For $v-x$ in the
fixed row support, $W(v)^{-1/2}\ll e^{-\alpha|x|}/(1+|x|)$.
Differentiating $j$ times replaces $d_n$ by $(-1)^jd_n^{(j)}$.
Cauchy–Schwarz and the fast row decay justify summation and
differentiation, and give
$$
 |A_g^{(j)}(x)|\ll_j \frac{e^{-\alpha|x|}}{1+|x|}.
$$
For $\alpha=1/8$ this bounds a Möbius term by a constant times
$d^{-5/8}/(1+\log d)$. This bound alone gives no summable
majorant over the integers.

The holomorphic quotient gives a second exact expression for the
signed error. Let
$$
B_g(x)=\frac1{2\pi i}\int_{(\sigma)} e^{-(s-1/2)x}\Psi_g(s)\,ds,
\qquad F_g(x)=\tfrac12 B_g(x)-B_g'(x),
$$
where $(\sigma)$ denotes the upward line in $\Omega_\alpha$.
Contour deformation makes the definition independent of $\sigma$.
For $0<\eta<\alpha$, use the lines $1/2+\eta$ for $x\ge0$ and
$1/2-\eta$ for $x\le0$. Rapid vertical decay on these lines
yields $|B_g^{(j)}(x)|\ll_{j,\eta}e^{-\eta|x|}$.

Define $N_E(u)$ as the count of positive integers at most $u$
with no prime factor in $E$. Inclusion and exclusion gives
$N_E(u)=\sum_{d\mid\prod_{p\in E}p}\mu(d)\lfloor u/d\rfloor$.
In particular $N_E(u)-\beta_Eu$ is bounded at infinity for
each finite $E$, with $\beta_E=\prod_{p\in E}(1-p^{-1})$.
Partial summation first on $\operatorname{Re}s>1$ gives
$p_E(s)\zeta(s)=s\int_1^\infty N_E(u)u^{-s-1}\,du$.
Subtract $\beta_E u$ there and continue the resulting expression
to $0<\operatorname{Re}s<1$. The integral of $-\beta_Eu$
from $0$ to $1$ supplies $\beta_E/(s-1)$. Subtracting 1
then gives
$$
p_E(s)\zeta(s)-1
=s\int_0^\infty R_E(u)u^{-s-1}\,du,\qquad
R_E(u)=N_E(u)-\mathbf1_{\{u\ge1\}}-\beta_Eu .
$$
At zero $R_E(u)=-\beta_Eu$, and at infinity $R_E$ is bounded
for fixed $E$. These bounds and rapid decay of $s\Psi_g(s)$
justify Fubini on an interior line. Since $s$ in Mellin inversion
acts as $\tfrac12-\partial_x$, the resulting identity is
$$
\boxed{\quad T_E-T_D=
 \int_0^\infty R_E(u)\,u^{-3/2}F_g(\log u)\,du .\quad}
$$
Equivalently, with a common cutoff $U$ the error is the limit of
$$
\sum_{\substack{2\le n\le U\\ p\mid n\Rightarrow p\notin E}}
\frac{B_g(\log n)}{\sqrt n}
-\beta_E\int_0^U u^{-1/2} B_g(\log u)\,du .
$$
Indeed, $u^{-3/2}F_g(\log u)$ is the negative derivative of
$u^{-1/2}B_g(\log u)$. Integration by parts against $R_E$
gives the compensated sum. The boundary terms vanish by the
fixed-$E$ bounds for $R_E$ and the decay of $B_g$.

Let $r_E$ be the smallest prime omitted from $E$, and take
$U_E=\min(r_E/2,\beta_E^{-1})$. For cofinal $E$, $U_E$ tends
to infinity. Eventually $U_E\ge1$, and below this cutoff
the only counted integer is 1, so $R_E(u)=-\beta_Eu$.
For each $0<\eta<\alpha$, the contribution from $(0,U_E)$
to the integral is bounded by
$O_\eta(\beta_E U_E^{1/2-\eta})
=O_\eta(\beta_E^{1/2+\eta})$, hence tends to zero.
The signed integral over $(U_E,\infty)$ is the remaining
convergence test. The argument applies both to inclusion in
prime-size order and to a cofinal family of finite prime sets.
Control of that moving tail can depend on the chosen schedule.
The equalities comparing $T_D$ with $T_g$ and $T_l(q)$ remain
separate.

### Recovering the low frequencies of the actual global columns

Work with $G\in\operatorname{ran}Q_g$ in the same rational real-place
comparison. On the polar-free core $G(t)=e^{t/2}\sum_{j\ge1} f(je^t)$,
with $f$ even Schwartz, $f(0)=\widehat f(0)=0$ and
$\operatorname{supp}\widehat f\subset[-Y,Y]$. In the real-place
tensor this is the real Fourier bound of the invariant level. The
same bound follows if a representative is expanded using finite
unit-invariant ball tensors in Fourier variables. A factor
$\prod_p\mathbf1_{p^{j_p}\mathbb Z_p}$ gives the rational lattice
$a^{-1}\mathbb Z$ on the source side, where
$a=\prod_p p^{j_p}$. Its real Fourier coefficient is supported
in $[-aY,aY]$ by the product-norm bound. More explicitly, each ball
coefficient is a difference of shell values with exponents at most
$j_p$, so their real supports obey the same bound. Taking the local
inverse transforms and summing the rational lattice replaces the
real source $f_0(r)$ by $a^{-1}f_0(r/a)$, with Fourier support
in $[-Y,Y]$. The two origin conditions for the summed source
come from the adelic origin conditions. Use the usual $2\pi$
normalization for the additive Fourier transform.
[Invariant level, pp. 355 and 488–489](https://math216.wordpress.com/wp-content/uploads/2026/11/the-music-of-the-primes.pdf#page=488)

For core vectors, even Poisson summation with the two origin
terms zero gives
$$
u^{-1/2}G(-\log u)=\sum_{j\ge1}\widehat f(ju).
$$
In particular $G$ vanishes on $t<-\log Y$. This support condition
persists in the weighted closure. Möbius inversion of the finite
sum recovers $\widehat f$ on $u>0$:
$$
b_G(u)=\sum_{j\le Y/u}\frac{\mu(j)}{\sqrt{ju}}\,
                       G(-\log(ju)).
$$
Here and below values of $G$ and $b_G$ are taken almost everywhere.
For any $\lambda>0$, substitution $v=ju$ and Cauchy–Schwarz give
$$
\begin{aligned}
\int_0^Y u^\lambda |b_G(u)|\,du
 &\le\left(\sum_{j\ge1}j^{-1-\lambda}\right)
       \int_0^Y v^{\lambda-1/2}|G(-\log v)|\,dv\\
 &\ll_{\lambda,Y}\|G\|_H.
\end{aligned}
$$
This makes $b_G$ the limit of the core Fourier profiles in
$L^1((0,Y),u^\lambda du)$. It also gives the continuous extension
of the corresponding real source on compact radius intervals by
$$
f_G(r)=2\int_0^Y\big[\cos(2\pi r u)-1\big]b_G(u)\,du .
$$
The subtraction uses $f(0)=0$ on the core and makes the extension
valid with the $\lambda=2$ bound.
[Poisson summation](https://dlmf.nist.gov/1.8.E14)

Let $G_n=Q_g u_n$, put $g_n(r)=r^{-1/2}d_n(\log r)$ for $r>0$,
and write $\mathcal C g_n(z)=\int_0^\infty g_n(r)\cos(2\pi z r)\,dr$.
Use the output Fourier coefficients of $m(t)k(t-v)$ for $d_n$,
as in the nuclear expansion. Their common annular support and
rapid seminorm decay carry over to $g_n$. Each
$\mathcal C g_n(0)=D_n(0)=0$ because the zero polar moment
$M_k(-1/2)$ makes every output Fourier coefficient vanish after
integrating against $e^{v/2}$. Fourier inversion of the smooth
even extension of $g_n$ also gives
$$
\int_0^\infty\mathcal C g_n(z)\,dz=\tfrac14g_n(0)=0 .
$$
These are two distinct cancellations, one at transform frequency
zero and one for the integral of the transformed row.

For each fixed real $x$, the inverse Mellin row in $B_g$ is
$\Lambda_n(\tau_{-x}G_n)$. On the core, translation commutes with
theta and the dual row recovers the source, so this equals
$e^{x/2}\int g_n(r) f_{G_n}(e^x r)\,dr$. The row is continuous
on the weighted space after the fixed translation. The compact
radius formula for $f_G$ passes the second expression to the
same limit along core approximants. Put $R=e^x$. Using the
first row cancellation to remove the constant in $\cos-1$
gives the genuine projected formula
$$
\boxed{
B_g(x)=2R^{1/2}\sum_n\int_0^Y
           \mathcal C g_n(Ru)\,b_{G_n}(u)\,du .
}
$$
Likewise $F_g(x)$ has the same expression with
$\mathcal C g_n(z)$ replaced by $-z(\mathcal C g_n)'(z)$.
These formulas preserve $Q_g$ in every recovered profile.
For fixed $R$ the kernels vanish to second order at $u=0$,
including after any fixed number of $R\partial_R$ derivatives.
The weighted bound with $\lambda=2$ and the rapid decay of
the row seminorms justify the integrals, the series and
differentiation on compact $R$ intervals.

For $0<\varepsilon<1$, the part with $u\ge R^{-1+\varepsilon}$
in either formula is $O_{\varepsilon,A}(R^{-A})$ for every $A$.
Indeed, there $Ru\ge R^\varepsilon$. Bound the kernel divided
by $u^2$ by Schwartz decay, then apply the uniform weighted
bound on $b_{G_n}$ and sum the row estimates. The same proof
applies to the integrand for any fixed $x$ derivative.
Thus the positive tail is determined, up to errors of arbitrary
power decay in $R$, by the recovered profiles at frequencies
$u<R^{-1+\varepsilon}$.

The row integral cancellation gives a sufficient condition
directly on these profiles. Suppose
$|b_{G_n}(u)-c_n|\le K u^\gamma$ on a common $(0,u_0)$,
with $\gamma>0$ and $K$ and the $|c_n|$ bounded uniformly in $n$.
For the constant part, extend the integral in $Ru$ to infinity
and use $\int_0^\infty \mathcal Cg_n=0$; the extension error has
arbitrary power decay. The kernel $-z(\mathcal Cg_n)'(z)$ has
the same zero integral by integration by parts. The remainders,
after changing variables to $z=Ru$, give
$|B_g(x)|+|F_g(x)|=O(e^{-(1/2+\gamma)x})$ as $x\to+\infty$.
This suffices for $T_E\to T_D$ by the counting formula and
$|R_E(u)|\le u$. The weighted recovery estimate alone gives
no such origin regularity. Establishing a bound on the genuine
profiles, or determining the cancellations of their singular
parts in the row sum, remains open.

Boundedness at frequency zero cannot follow uniformly from
membership in the global level. Take a nonzero core vector $G$
and a smooth $w_0$ of compact support in $(0,Y)$ such that
$\int w_0(u)b_G(u)\,du\ne0$. For integer $j\ge1$, the functionals
$G'\mapsto\int w_0(u)b_{G'}(e^{-j}u)\,du$ are continuous on the
closed level by the weighted recovery estimate. Positive log
translation preserves the core and satisfies
$b_{\tau_jG}(u)=e^{j/2}b_G(e^ju)$. Since
$\|\tau_jG\|_H\ll (1+j)e^{\alpha j}\|G\|_H$, the norms of these
functionals grow at least as $e^{(1/2-\alpha)j}/(1+j)$.
Uniform boundedness gives a vector of the completed level with
unbounded averages along these shrinking frequency intervals.
It cannot have an essentially bounded profile near zero.
This tests the whole closed level. The fixed compact columns
$Q_gu_n$ may have stronger origin regularity.

More generally, if the profiles have a uniform expansion on
$(0,u_0)$ of the form
$$
b_{G_n}(u)=c_n+\sum_j c_{n,j}u^{\delta_j-1/2}+O(u^\gamma),
\qquad \alpha<\delta_j<1/2,\quad \gamma>0 ,
$$
with bounded coefficients and a finite index set for $j$, then
the coefficient of $e^{-\delta_j x}$ in $B_g$ is
$$
a_j=2\sum_n c_{n,j}\int_0^\infty
             z^{\delta_j-1/2}\mathcal Cg_n(z)\,dz .
$$
This follows by the same change of variables and the rapid
decay of the rows above $u_0$. The remainder and its $x$
derivative are $O(e^{-(1/2+\gamma)x})$, using the differentiated
kernel for the derivative. This conditional formula also
allows cancellation within each exponent before the different
exponents are combined.

The support condition also extends the Mellin numerator to
$\operatorname{Re}s<1/2+\alpha$, since its defining integral
has a finite lower endpoint. The derivatives of the Mellin
evaluations remain bounded locally there. In $0<\operatorname{Re}s<
1/2+\alpha$, the core division argument continues to cancel
zeta zeros with their multiplicities after closure. Thus
$\Psi_g$ extends holomorphically to this larger strip on the
left. This leaves the right-hand boundary relevant to the
positive tail unchanged.

### Conditional limits for several tail terms

Suppose the positive tail has a finite decomposition
$B_g(x)=\sum_j a_j e^{-\delta_j x}+R_0(x)$ for $x\ge0$,
where $\alpha<\delta_j<1/2$ and
$$
\int_0^\infty e^{x/2}
  \big|\tfrac12R_0(x)-R_0'(x)\big|\,dx<\infty .
$$
On $u\ge1$ the $j$th term contributes
$a_j \sigma_j\int_1^\infty R_E(u)u^{-\sigma_j-1}\,du$,
where $\sigma_j=1/2+\delta_j$. By the counting identity this
equals
$$
a_j[p_E(\sigma_j)\zeta(\sigma_j)-1]
 +a_j\frac{\sigma_j}{1-\sigma_j}\beta_E .
$$
The part $u<1$ for the original $B_g$ is $O(\beta_E)$.
For the exponential terms $0<p_E(\sigma_j)\le\beta_E\to0$.
The remainder tends to zero by dominated convergence using
$|R_E(u)|\le u$ and $R_E(u)\to0$ for fixed $u$. Hence the
conditional limit is $-\sum_j a_j$ on any cofinal prime
schedule. A smooth auxiliary profile with
$B(x)=e^{-x/4}-e^{-3x/8}$ for $x\ge0$ has zero limiting
error though its leading coefficient is one. This calculation
does not furnish a decomposition of the actual $B_g$.

A separate sufficient route would be continuation of $\Psi_g$
to the right of $1$ with controlled horizontal integrals and
residue sums. If the shift to an upward line $(b)$ with $b>1$
is justified, the old integral equals the integral on $(b)$
minus the sum of residues of $[p_E(s)\zeta(s)-1]\Psi_g(s)$
between the lines. If $\Psi_g$ is integrable on $(b)$, the
new integral tends to zero by the absolutely convergent Euler
product. In particular, a pole of zeta at $1$ contributes
$\beta_E\Psi_g(1)$ when $\Psi_g$ is regular there. Real simple
poles from the displayed exponential terms have residue
$-a_j$ in $\Psi_g$. Their signed contributions agree with the
counting formula in the limit. Other poles require the full
residue calculation. No rightward continuation or pole
inventory for the actual amplitude is used in these results.
[Euler product on the right of 1](https://dlmf.nist.gov/25.2.E11)

### Narrower-level orthogonality and the projected Mellin transform

Write $V_Y=\operatorname{ran}Q_g$. In the logarithmic chart, the
source for $\tau_a G$ on the core is $e^{-a/2}f(e^{-a}r)$.
Its Fourier profile is $e^{a/2}\widehat f(e^a u)$. Both polar
conditions are preserved, and the inverse dilation gives equality
of the corresponding cores. The bounded weighted translations
and their inverses pass this equality to the closures:
$\tau_a V_Y=V_{Ye^{-a}}$.

Choose $T$ above the common log support of the $u_n$ and choose
$0<Y'<Y$ with $-\log Y'>T$. The Poisson support condition for
$V_{Y'}$ gives $u_n\perp V_{Y'}$. Since $V_{Y'}\subset V_Y$,
orthogonal projection gives $G_n=Q_gu_n\in V_Y\ominus V_{Y'}$.
This also holds for $Q_g[m(t)e^{(1/2-s)t}]$ if $T$ covers the
mask support. For $G\in V_Y$ the finite divisor identity gives
$G(-\log u)=\sqrt u\,\mathscr S b_G(u)$ almost everywhere, with
$\mathscr S b_G(u)=\sum_{j\le Y/u}b_G(ju)$. This follows by
substituting the recovery formula and collecting the coefficients
$\sum_{d\mid j}\mu(d)$. Consequently the orthogonality of $G_n$
to $H_0\in V_{Y'}$ reads
$$
\int_0^{Y'} \overline{\mathscr S b_{H_0}(u)}
        \mathscr S b_{G_n}(u)W(-\log u)\,du=0.
$$
The pairing converges by the Hilbert norms. The assertion uses the
summed profiles, with finite sums at each $u>0$.

The orthogonality has a further consequence for continuation.
For $G\in V_Y\ominus V_{Y'}$ and a polar-free core probe
$H_0=Jf\in V_Y$ set
$$
q_{H_0,G}(a)=\langle \tau_a H_0,G\rangle_H.
$$
For $a\ge a_0=\log(Y/Y')$ this is zero. At the other end, use
$G(t)=0$ for $t<-\log Y$ and the rapid decay of $H_0(t-a)$
as $t-a\to+\infty$. Cauchy–Schwarz with $W(t)$ gives
$|q_{H_0,G}(a)|\ll_{H_0,N}\|G\|_H e^{Na}$ as $a\to-\infty$
for every $N>0$. Indeed, the logarithmic probe decays at any
rate larger than $N+\alpha$, and its weighted norm restricted
to $t\ge-\log Y$ has the indicated bound. Therefore
$$
L_{H_0,G}(z)=\int_{\mathbb R}q_{H_0,G}(a)e^{za}\,da
$$
is entire, with bounds proportional to $\|G\|_H$ on compact
sets. For $\operatorname{Re}z<-\alpha$, absolute Fubini gives
$$
L_{H_0,G}(z)
=\mathcal L(WG)(z)\,\zeta(\tfrac12-z)M_{\bar f}(\tfrac12-z),
\qquad
\mathcal L(WG)(z)=\int W(t)G(t)e^{zt}\,dt .
$$
Here $M_{\bar f}(w)=\int_0^\infty\overline{f(r)}r^{w-1}\,dr$.
It suffices to use the factorization in the overlap
$-1/2<\operatorname{Re}z<-\alpha$. The direct Laplace factorization
uses $t-a$ as the probe variable, which fixes the sign of $z$.

For every $w$ with $0<\operatorname{Re}w<1$ there is a probe with
$M_{\bar f}(w)\ne0$. Take an even smooth annular test of zero
integral which pairs nontrivially with the nonconstant function
$r^{w-1}$. Smooth frequency cutoffs approach it in the Schwartz
topology and preserve its integral. Correct the value at zero
with a fixed band-limited Schwartz function of zero integral
and value one at zero. Its coefficient tends to zero, so the
Mellin value remains nonzero for a sufficiently large cutoff.
A dilation puts its Fourier support inside $[-Y,Y]$ and
multiplies this Mellin value by a nonzero factor.

Divide $L_{H_0,G}(z)$ locally by such a nonzero probe factor
$M_{\bar f}(\tfrac12-z)$. The local quotients agree by the
identity theorem applied to the cross products for two probes.
They give a holomorphic continuation of
$\zeta(\tfrac12-z)\mathcal L(WG)(z)$ to
$-1/2<\operatorname{Re}z<1/2$. Bounds on compact sets remain
proportional to $\|G\|_H$ by a finite choice of probes.

For the actual weight $W(t)=e^{2\alpha|t|}(1+t^2)$, take
$z=s-1/2-2\alpha$. On $t\ge0$ the transform in this variable
is exactly $(1+\partial_s^2)\mathcal M G(s)$ restricted to that
half-line. Their difference on $t<0$ is a transform over the
compact interval $[-\log Y,0]$ and is entire. Thus
$(1+\partial_s^2)\mathcal M G(s)$ extends meromorphically to
$2\alpha<\operatorname{Re}s<1+2\alpha$. The only candidate
poles there are at $s=1+2\alpha-\rho$, where $\rho$ is a zeta
zero. This is a continuation of the differential expression.
Solving the differential equation along paths away from those
points gives analytic continuation of $\mathcal M G$, without
requiring that its singularities be meromorphic.

In particular the differential expression is holomorphic on
neighborhoods of the real interval $(2\alpha,1+2\alpha)$.
For real $0<w<1$ the alternating zeta formula has a positive
numerator and a nonzero denominator, so there are no real
reflected zeros there. Solve $y''+y=f$ on small simply connected
neighborhoods along this interval from initial values inside
the original strip. The continued values of $\mathcal M G$
on compact subsets of these neighborhoods are bounded linearly
in $\|G\|_H$, by the integral solution with kernel $\sin(s-v)$.
The rapid nuclear row bounds for $D_n(s)$ and the uniform norms
of $G_n$ therefore continue $\Phi_{Q_g}=\sum_n D_n\mathcal M G_n$
along the same real interval. Division by zeta gives a regular
continuation of $\Psi_g$ along the positive real axis from
the original strip up to $1+2\alpha$. At $s=1$ the reciprocal
zeta has a zero, so $\Psi_g(1)=0$ on this continuation.
[Alternating zeta formula and the pole at 1](https://dlmf.nist.gov/25.2.E3)

This rules out poles at real $5/8<s<1$ for the fixed model.
In particular, suppose the actual $B_g$ has the finite real
exponential decomposition and weighted remainder in the
[conditional calculation](#conditional-limits-for-several-tail-terms).
For the remainder, write $F_0=\tfrac12R_0-R_0'$.
Integrating the derivative of $e^{-x/2}R_0(x)$ from $x$ to
infinity gives
$R_0(x)=e^{x/2}\int_x^\infty e^{-v/2}F_0(v)\,dv=O(e^{-x/2})$.
The boundary at infinity is zero since $B_g$ and the explicit
exponentials decay. The positive-half Mellin transform of
$R_0$ is therefore holomorphic for $\operatorname{Re}s<1$.
The negative-half transform of $B_g$ is holomorphic to the
right of $1/2-\eta$ for every $0<\eta<\alpha$ by its known
decay. Mellin inversion on the original strip identifies the
sum of these transforms and the terms $a_j/(\sigma_j-s)$
with $\Psi_g$. At each distinct real $\sigma_j\in(5/8,1)$
its coefficient must be zero, by the regular continuation
just proved. Even the weaker asymptotic
$B_g(x)=a e^{-\delta x}+o(e^{-\delta x})$ with
$\sigma_0=\tfrac12+\delta\in(5/8,1)$ would imply
$(\sigma_0-s)\Psi_g(s)\to a$ as real $s\uparrow\sigma_0$.
This follows by integrating the positive-half asymptotic
against $e^{(s-1/2)x}$ and bounding the error on a sufficiently
late tail by an arbitrarily small multiple of the exponential.
Regularity at $\sigma_0$ therefore forces $a=0$ here as well.
Complex singularities and other forms of tail remain possible.
The real-axis continuation does not justify a shift of the
full vertical contour.

### Monodromy at a reflected zeta zero

Keep $N=V_Y\ominus V_{Y'}$ with the same common narrower level.
Let $\rho$ be a simple zeta zero with $0<\operatorname{Re}\rho<1$,
and put $s_0=1+2\alpha-\rho$ and $z_0=\tfrac12-\rho$.
Write the continued differential expression as
$$
Y_G''(s)+Y_G(s)=F_G(s)
  =\frac{\mathcal H_G(s)}{\zeta(1+2\alpha-s)}-E_G(s),
\qquad Y_G=\mathcal M G ,
$$
where $E_G$ is entire and $\mathcal H_G$ is the glued holomorphic
numerator from the core probes above. The residue functional is
$$
A_\rho(G)=\operatorname{Res}_{s=s_0}F_G(s)
=-\frac{\mathcal H_G(s_0)}{\zeta'(\rho)}.
$$
The minus sign comes from the reflection $1+2\alpha-s$. The
probe bounds on compact sets make $A_\rho$ a continuous complex
linear functional on $N$. In particular it is identically zero
if $\operatorname{Re}s_0<1/2+\alpha$, since then the differential
expression is already holomorphic there.

On a slit neighborhood of $s_0$, the singular part of $Y_G$ is
$A_\rho(G)\sin(s-s_0)\log(s-s_0)$. In fact, for $x=s-s_0$,
$$
(1+\partial_x^2)(\sin x\log x)
 =2\cos x/x-\sin x/x^2=1/x+\text{a holomorphic function}.
$$
Subtract this solution and solve the holomorphic inhomogeneous
equation on the whole disk. Their difference is homogeneous on
the slit domain and a linear combination of entire sine and
cosine solutions. A positive loop about $s_0$ therefore adds
$2\pi i A_\rho(G)\sin(s-s_0)$.

The nuclear series continues along any fixed path in the
continuation strip away from the reflected zeros. Along a
compact path, the ODE solution is bounded linearly in $\|G\|_H$
using the core probe estimates on a finite cover and the initial
Mellin evaluation bounds. The row coefficients $D_n$ decay
rapidly in $n$ on compact sets. Termwise continuation and the
existing entire output-column identity give
$$
\boxed{
\Delta_\rho\Phi_{Q_g}(s)
=2\pi i\sin(s-s_0)M_k(s-\tfrac12)
  A_\rho\!\left(Q_g[m(t)e^{(1/2-s)t}]\right).
}
$$
The scalar inside the last factor is entire in $s$ since the
vector input has compact support. The other two factors are
nonzero as analytic functions. Thus the full logarithmic
coefficient vanishes exactly when this scalar is identically
zero. A zero only at $s=s_0$ can increase its vanishing order
without making the logarithm removable.

For a zero of arbitrary finite multiplicity, variation of
constants gives instead
$$
\Delta_\rho Y_G(s)
 =2\pi i\,\operatorname{Res}_{v=s_0}
               \big[\sin(s-v)F_G(v)\big].
$$
Indeed the inhomogeneous solution integrates $\sin(s-v)F_G(v)$
from its initial point to $s$. The change after a positive loop
is the closed integral of this kernel. If $r_{-j}(G)$ are the
principal Laurent coefficients of $F_G$ at $s_0$, the residue is
$\sum_{j\ge1}(-1)^{j-1}r_{-j}(G)\sin^{(j-1)}(s-s_0)/(j-1)!$.
These finitely many coefficients are continuous on $N$ by Cauchy
integrals. Each sum $\sum_n D_n(s)r_{-j}(Q_gu_n)$ reduces by
linearity to the same single mask input times $M_k(s-\tfrac12)$.
Local monodromy does not detect any single-valued pole from a
higher principal part. For a simple reflected pole, zero
monodromy does make the summed $\Phi_{Q_g}$ holomorphic there.
After subtracting the explicit logarithmic term for each row,
the analytic remainders have uniform bounds in $\|G\|_H$ on a
small circle and hence on its disk by the maximum modulus
principle. The rapid decay of $D_n$ then gives normal convergence
of the remainders on the disk.
If $\zeta(s_0)=0$, regularity of $\Psi_g$ still requires
$\Phi_{Q_g}$ to vanish there to the multiplicity of that zero.
[Residue theorem](https://dlmf.nist.gov/1.10.E8)

#### A support criterion for the actual mask

Choose one core probe $H_0=Jf$ with $M_{\bar f}(\rho)\ne0$.
Put $t_0=-\log Y$, $a_0=\log(Y/Y')$, and define the explicit
vector
$$
v_\rho(t)=\mathbf1_{\{t\ge t_0\}}\,
 e^{\overline{z_0}t}\int_{t-a_0}^\infty
                      e^{-\overline{z_0}y}H_0(y)\,dy .
$$
Changing variables in the shifted probe integral gives
$L_{H_0,G}(z_0)=\langle v_\rho,G\rangle_H$ for $G\in N$.
Only shifts $a<a_0$ contribute. The support and decay estimates
on the probe justify the integral in $H$ after restriction to
$t\ge t_0$. More precisely $v_\rho$ vanishes for
$t<t_0+a_0=-\log Y'$. For such $t$ the integral is either
removed by the indicator or contains the entire support of
$H_0$. In the latter case it is
$\mathcal M H_0(\bar\rho)=0$ by the core Mellin factorization.
The probe decay also makes $v_\rho$ rapidly decreasing to the
right in the logarithmic coordinate.

Let $Q_{Y'}$ be the orthogonal projection onto $V_{Y'}$ and set
$$
w_\rho=(Q_g-Q_{Y'})v_\rho,\qquad
\gamma_\rho=-1/\big(\zeta'(\rho)M_{\bar f}(\rho)\big).
$$
Since the levels are nested, $Q_g-Q_{Y'}$ is the orthogonal
projection onto $N$. Thus $A_\rho(G)=\gamma_\rho\langle w_\rho,G\rangle_H$.
Self-adjointness of $Q_g$ expresses the scalar in the monodromy
as a transform in the actual spatial mask:
$$
A_\rho\!\left(Q_g[m(t)e^{(1/2-s)t}]\right)
 =\gamma_\rho\int_{\mathbb R}
   m(t)W(t)\overline{w_\rho(t)}\,e^{(1/2-s)t}\,dt .
$$
The integrand before the exponential is compactly supported
and in $L^1\cap L^2$. Fourier uniqueness on $s=1/2+i\xi$ gives
the exact equivalence
$$
\Delta_\rho\Phi_{Q_g}\equiv0
\quad\Longleftrightarrow\quad m\,w_\rho=0\text{ a.e.}
\quad\Longleftrightarrow\quad m\,Q_gv_\rho=0\text{ a.e.}
$$
The last equivalence uses the support bound for $Q_{Y'}v_\rho$
outside the mask. In the unnormalized Fourier convention the
integral over $\xi$ of the squared scalar is
$2\pi|\gamma_\rho|^2\|m W w_\rho\|_{L^2(dt)}^2$.
For the fixed compact-log mask this tests the restriction of
$Q_gv_\rho$ to $(-\log4,\log4)$, where the mask is positive.
The unprojected vector is supported to its right. It is the
action of the actual orthogonal projection across this support
boundary that must be estimated. The established support
condition for $V_Y$ alone does not decide this overlap.
For a reflected point outside the original Mellin domain, no
conclusion on this overlap or on global vertical estimates
follows from the local calculation.
[Fourier Parseval formula](https://dlmf.nist.gov/1.14.E8)

### Exact support of the closed global PW levels

In the rational real-place model, for every $0<Y'<Y$,
$$
\boxed{V_{Y'}=V_Y\cap
   \{G\in H:G=0\text{ a.e. on }t<-\log Y'\}.}
$$
The inclusion from the smaller level is the Poisson support
condition and the nesting of the cores. For the converse let
$G$ belong to the right-hand side. Its recovered profile
$b_G$ vanishes for $u>Y'$ because in the finite recovery sum
each argument $-\log(ju)$ then lies below $-\log Y'$.

Fix a nonnegative $C^\infty$ probability density
$\eta_\varepsilon$ supported in $(\varepsilon,2\varepsilon)$
and use $S_\varepsilon G=\int\eta_\varepsilon(a)\tau_aG\,da$.
The translations are strongly continuous on $H$ by density
of compactly supported smooth functions and their local
uniform weighted norm bound. Thus $S_\varepsilon G\to G$ in $H$.
Let $G_n$ be polar-free core vectors of $V_Y$ tending to $G$.
The smoothed $S_\varepsilon G_n$ are still core vectors of
$V_Y$, since the corresponding smooth profiles
$$
b_{n,\varepsilon}(u)=
\int\eta_\varepsilon(a)e^{a/2}b_{G_n}(e^a u)\,da
$$
are even, compactly supported, zero at the origin, and have
zero integral. The same formula holds in weighted $L^1$ for
the profile $b_\varepsilon$ of $S_\varepsilon G$ by boundedness
of $S_\varepsilon$ in $H$ and of profile recovery. In particular
$b_\varepsilon$ is supported in $[0,Y'e^{-\varepsilon}]$.

For fixed $\varepsilon$ and $d>0$ the change $v=e^a u$
shows that for $d\le u\le Y$ the smoothing is the integral
operator with kernel
$$
(uv)^{-1/2}\eta_\varepsilon(\log(v/u)),\qquad d\le v\le Y .
$$
The kernel and its first $u$ derivative are uniformly bounded
on this rectangle. The original profiles converge in
$L^1([d,Y])$ by the weighted recovery estimate. Consequently
$b_{n,\varepsilon}\to b_\varepsilon$ in $C^1([d,Y])$. This
uses $\varepsilon$ fixed and requires no uniform bound as the
smoothing width tends to zero.

Choose $Y'e^{-\varepsilon}<d<d'<Y'$ and a smooth even cutoff
$\chi$ equal to one on $[0,d]$ and zero on $[d',\infty)$ on
the positive axis. Set $q_n=(1-\chi)b_{n,\varepsilon}$ and
choose an even smooth bump $\omega$ supported away from zero
whose positive support lies in $(0,d')$, with
$\int_0^\infty\omega=1$. The removed part
$q_n$ tends to zero in $C^1$ on its fixed support $[d,Y]$.
Replace the original profile by
$$
\widetilde b_n=\chi b_{n,\varepsilon}
                  +\big(\int_0^\infty q_n\big)\omega .
$$
It is supported strictly inside the smaller band, has value
zero at the origin and retains zero integral. Its inverse
Fourier transform is therefore an admissible core source.
The error profile $h_n=b_{n,\varepsilon}-\widetilde b_n$
has zero integral and its total variation tends to zero.
Comparing $h_n(ju)$ with its integral mean on
$[(j-1)u,ju]$ gives
$|\sum_{j\ge1}h_n(ju)|\le\operatorname{Var}(h_n)$ for $u>0$.
The Poisson formula and $t=-\log u$ then give
$$
\|Jf_{h_n}\|_H^2
=\int_0^Y\big|\sum_{j\ge1}h_n(ju)\big|^2 W(-\log u)\,du
\le\operatorname{Var}(h_n)^2\int_0^Y W(-\log u)\,du .
$$
The last integral is finite because $2\alpha<1$. Thus the
smaller core approximates $S_\varepsilon G$ in $H$. First
let $n\to\infty$ at fixed $\varepsilon$, and then let
$\varepsilon\to0$ using closedness of $V_{Y'}$.
[Poisson summation in the adopted normalization](https://dlmf.nist.gov/1.8.E14)

#### The mask endpoint and the projection energy

In the fixed model $Y=4$ and $m>0$ exactly on
$(-\log4,\log4)$. Let $Y_*=1/4$ and $N_*=V_4\ominus V_{Y_*}$.
All inputs $Q_g[m(t)e^{(1/2-s)t}]$ lie in $N_*$ by
orthogonality of their unprojected inputs to the narrower
level. The residue functional is defined on $N_*$ using
$a_*=\log(4/Y_*)$ in the shifted probe construction. If the
nuclear expansion used a smaller auxiliary band to cover its
taper, the two residue functionals agree on $N_*$ by
uniqueness of the continued differential expression.

Take the explicit simple-zero probe $v_\rho$ with $a_*$ in
place of $a_0$. Its unprojected support lies in
$[\log4,\infty)$. Since $Q_gv_\rho$ already vanishes below
$-\log4$, the exact support theorem gives
$$
mQ_gv_\rho=0
\quad\Longleftrightarrow\quad Q_gv_\rho\in V_{Y_*}
\quad\Longleftrightarrow\quad (Q_g-Q_{Y_*})v_\rho=0 .
$$
Thus the full logarithmic monodromy at a simple reflected
zero vanishes exactly when the nonnegative energy
$$
\mathcal E_\rho=\|Q_gv_\rho\|_H^2-\|Q_{Y_*}v_\rho\|_H^2
               =\|(Q_g-Q_{Y_*})v_\rho\|_H^2
$$
is zero. The equalities hold in the actual infinite-dimensional
spaces and use the exact mask endpoint.

The normalized energy is independent of the core probe.
With the inner product linear in its second argument, the
canonical residue representative on $N_*$ is
$\overline{\gamma_\rho}(Q_g-Q_{Y_*})v_\rho$ and has norm
squared $|\gamma_\rho|^2\mathcal E_\rho$. Uniqueness of the
residue functional proves this independence. There is also
an unprojected version. For two probes normalized by
$M_f(\bar\rho)=1$, their difference has source $f$ with
$M_f(\bar\rho)=0$. Put
$$
f_*(r)=r^{-\bar\rho}\int_r^\infty f(y)y^{\bar\rho-1}dy
     =-\int_0^1 f(ar)a^{\bar\rho-1}da .
$$
The second expression gives the smooth even extension at zero
with value zero and frequency support in $[-Y,Y]$ by
dilation. This support statement also follows by pairing the
integral with Schwartz test functions whose Fourier supports
are outside the band. The first expression gives Schwartz
decay with derivatives at infinity. Integrating
$rf_*'(r)+\bar\rho f_*(r)=-f(r)$ shows that $f_*$ has
zero integral since $\bar\rho\ne1$. Inserting the core theta
sum into the probe integral gives the difference of the two
vectors as $e^{\overline{z_0}a_*}\tau_{a_*}Jf_*\in V_{Y_*}$.
The interchange is absolutely convergent at each fixed
positive radius by the Schwartz decay on the integrated ray.

Reflected points inside the original Mellin domain have zero
energy because their residue is already zero. For points
outside that domain, the following variational calculation
decides strict positivity at one simple critical-line zero.

### A certified positive projection energy

Let $\rho=1/2+i\gamma$, where $\gamma$ is the zero ordinate
in the decimal bracket
$(14.13472514173469379045725198356,\,
14.13472514173469379045725198357)$. The reproducer bounds
the real Hardy function on the two endpoints with opposite
signs using the gamma factor and the functional equation.
It also bounds $\zeta'$ away from zero on the critical-line
box containing the bracket, so the zero obtained is simple.
This check does not use RH or a zero table. The reflected
point is $s_0=3/4-i\gamma$.
[Zeta functional equation and critical-line formula](https://dlmf.nist.gov/25.10.ii)

For a polar-free smooth wide-band source $f$ with
$M_f(\bar\rho)\ne0$, the probe defined at the mask endpoint
satisfies
$$
\mathcal M v_\rho(s)
  = e^{(s-\bar\rho)a_*}
        \frac{\zeta(s)M_f(s)}{s-\bar\rho},
\qquad
\mathcal M v_\rho(\bar\rho)=\zeta'(\bar\rho)M_f(\bar\rho).
$$
To obtain this identity, differentiate the probe to get
$v_\rho'-(\tfrac12-\bar\rho)v_\rho
=-e^{(\frac12-\bar\rho)a_*}\tau_{a_*}Jf$.
Weighted Mellin integration by parts gives the formula.
For the critical-line zero let
$$
d_\rho(t)
=\mathbf1_{[\log4,\infty)}(t)e^{(\rho-1/2)t}/W(t).
$$
Its pairing with each vector of $V_{1/4}$ is Mellin evaluation
at $\bar\rho$, which vanishes by the core factorization and
continuity in $H$. The probe is supported on the same
half-line, so $\langle d_\rho,v_\rho\rangle_H
=\zeta'(\bar\rho)M_f(\bar\rho)$. Hence the following holds for
any smooth polar-free wide-band core vector $g\in V_4$:
$$
\begin{aligned}
\mathcal E_{\rho,\mathrm{raw}}
 &=\operatorname{dist}_H(v_\rho,V_{1/4})^2
   -\operatorname{dist}_H(v_\rho,V_4)^2\\
 &\ge
\frac{|\zeta'(\bar\rho)M_f(\bar\rho)|^2}
     {\displaystyle\int_{\log4}^\infty
                         e^{-t/4}(1+t^2)^{-1}dt}
       -\|v_\rho-g\|_H^2 .
\end{aligned}
$$
For the normalized probe $M_f(\bar\rho)=1$, divide the raw
energy and its bound by the squared modulus of the raw
moment. Other critical-line zeros could give further dual
constraints. The single annihilator suffices here.

The reproducer fixes the source and primal Fourier profiles
as rational linear combinations of tents at spacing $4/67$.
Coefficients were selected by ordinary least squares and then
frozen as exact integer pairs over 4096. Differences of tents
of equal width give zero integral, and the support is strictly
inside the positive band and away from zero. Convolve the even
profiles with any even nonnegative smooth probability bump
of radius $2^{-32}$ to obtain actual smooth polar-free cores.
The certificate includes the error from that smoothing for
both vectors and for the normalizing Mellin moment.

For a raw tent profile $b=\sum_j \lambda_j(\nu_j-u)_+$ on
the positive axis, the Poisson profile at radius $r$ is
$r^{-3/2}P_b(r)$, where
$$
P_b(r)=\tfrac12\sum_j\lambda_j
                   \{\nu_j r\}(1-\{\nu_j r\}).
$$
Indeed one can sum each ramp over $n/r$ using triangular
numbers. The polynomial terms cancel by the moments of the
slope jumps. Those moments also make $P_b$ piecewise affine
between rational breakpoints, periodic, and of zero mean.
The raw probe uses the integral of
$P_b(q)q^{-5/2-i\gamma}$ with $q=r/16$. It is evaluated from
the finite lower endpoint using the zero full Mellin moment
of the raw theta column. This full moment vanishes by
approximating the raw profile with the smooth profiles and
using the variation bound in the support theorem. Powers
give the exact antiderivative on each affine panel.

On the finite radius range the code integrates the squared
affine interpolant of the complex residual. On each panel of
length $\ell$, the residual differs from that interpolant by
at most $\ell^2/8$ times a bound for its second derivative.
The code derives this bound by differentiating the two
explicit vectors and bounds the weight separately on each
panel. For the tails, the bounds on the periodic numerator
and its periodic primitive give respectively $O(r^{-3/2})$
for the primal and $O(r^{-5/2})$ for the probe, the latter by
one integration by parts. For smoothing, the $L^1$ difference
of the profiles is at most the smoothing radius times the
profile variation, and the variation of the difference is at
most that radius times the variation of its derivative.
These estimates bound the moment and the weighted norm
errors. All arithmetic for the strict comparison is outward
rounded with Arb.

At 128 bits with radius cutoff 192, the squared distance to
$V_{1/4}$ is greater than $3.9682$ for the unnormalized probe
and the squared distance to $V_4$ is less than $1.9853$.
The resulting normalized certificate is
$$
\boxed{\mathcal E_\rho>1.24\quad\text{for }M_f(\bar\rho)=1.}
$$
A second run at 160 bits with cutoff 256 and two subdivisions
per affine panel also certifies positivity and gives
$\mathcal E_\rho>1.41$. Therefore the actual global
Mellin amplitude retains logarithmic monodromy at this
simple reflected zero. This is a local singularity result.
The signed Euler limit, the two dual-trace comparisons,
and the remaining singularities are independent obligations.
[Reproducer](../../tools/s_local_projection_energy.py) ·
[128-bit certificate](s-local-projection-energy.json) ·
[160-bit certificate](s-local-projection-energy-160.json)

~~~powershell
uv run --no-project --python 3.14 --with python-flint==0.9.0 python tools/s_local_projection_energy.py
uv run --no-project --python 3.14 --with python-flint==0.9.0 python tools/s_local_projection_energy.py --precision 160 --cutoff 256 --subdivisions 2 --report docs/masullo/s-local-projection-energy-160.json
~~~

### Dini remainder and conditional single-column coefficients

Put $K_n(z)=-z(\mathcal Cg_n)'(z)$, so $\int_0^\infty K_n=0$.
An origin estimate weaker than a Hölder bound suffices.
For constants $c_n$, it is enough to have
$$
\sum_n \|K_n\|_{L^1(0,\infty)}
      \int_0^Y\frac{|b_{G_n}(u)-c_n|}{u}\,du<\infty ,
\qquad
\sum_n |c_n|\int_Y^\infty |K_n(z)|\log(z/Y)\,dz<\infty.
$$
In the formula for $F_g$, set $R=e^x$. For the remainder,
Tonelli and $\int_1^\infty |K_n(Ru)|dR\le\|K_n\|_1/u$
bound $\int_0^\infty e^{x/2}|F_g(x)|dx$ by the first sum
times two. The constant term replaces
$\int_0^{RY}K_n$ by $-\int_{RY}^\infty K_n$. Integrating its
absolute bound against $dR/R$ gives the second sum times two.
This is sufficient for the signed counting error to vanish.
For the actual fixed rows the reflected monodromy rules out this
summed Dini route. [Weighted integrability obstruction](S_LOCAL_REFLECTED_BRANCH.md#weighted-integrability-fails-beyond-the-reflected-line)
The estimates have not been established for the actual columns.

For the finite common origin expansion of the recovered profiles,
write $s_j=\tfrac12+\delta_j$ and suppose the coefficients and
the positive-power remainder are bounded uniformly in the row
index, on a common origin interval. Combining coincident exponents
as needed, the earlier coefficient formula becomes
$$
a_j=\kappa(s_j)\sum_n D_n(s_j)c_{n,j},\qquad
\kappa(s)=2(2\pi)^{-s}\Gamma(s)\cos(\pi s/2).
$$
Indeed, first insert $e^{-\varepsilon z}$ in
$\int_0^\infty z^{s_j-1}\mathcal C g_n(z)\,dz$. The Gamma
Laplace integral gives the average of
$\Gamma(s_j)(\varepsilon\pm2\pi i r)^{-s_j}$, and the
annular support bounds these powers uniformly there. The limit
on the cosine side uses rapid decay of the transformed row.
The remaining integral $\int_0^\infty r^{-s_j}g_n(r)\,dr$
is precisely $D_n(s_j)$.

For each $s_j$, the identity for the nuclear output sum gives
$$
\sum_n D_n(s_j)G_n
    = M_k(\delta_j)\,Q_g[m(t)e^{-\delta_j t}].
$$
The sum converges in $H$. Weighted continuity of profile recovery,
absolute summability of $D_n(s_j)$, and the common uniform origin
expansion identify the recovered coefficient on the right.
If $c_j^*$ denotes the coefficient of $u^{s_j-1}$ in the profile
of the single projected input, then
$a_j=\kappa(s_j)M_k(\delta_j)c_j^*$. Both scalar factors are
nonzero for the specified real exponents and the fixed G1 test.
Under this real-power expansion the continuation above forces
$a_j=0$ and hence $c_j^*=0$. The origin expansion, the Dini
estimate, and the contributions from possible complex singularities
remain separate open problems.
[Laplace integral for the Gamma function](https://dlmf.nist.gov/5.9.E1)

## Related results in the Masullo formalization

The public analysis of Issue #7354 already gives a real-place source-core
witness for a nonnegative dilation test and a compact-annulus nuclear
factorization using the cosine Taylor series on the Paley–Wiener level.
The merged Lean declaration
`Printed.sLocalTrace_realPWFactorsThroughFlat_false` refutes the stated
universal factorization with a nonnegative test. The Atlas calculation
checks its own fixed, signed test $k=h''-h/4$ with both polar Mellin
moments zero. It uses a Fourier expansion of the already smoothed
kernel, with the Atlas strip weight, to exhibit the transfer with or
without the Atlas input projection. [Issue #7354](https://github.com/mccorvie/riemann-masullo/issues/7354) ·
[Merged Lean source at 5411ab35](https://github.com/mccorvie/riemann-masullo/blob/5411ab35e772a57f69d42ed4eb3ea4d901e44f46/RiemannMasullo/Ch12_TraceGeometric/Sec4_RealPWFactorization_Printed.lean)

The merged theorem `sLocalTrace_projectedCutoffKernel` is a candidate
for formal reuse once the operator is identified. Its inputs include
uniformly bounded continuous evaluation vectors and their
almost-everywhere reproducing property, a cutoff that is the square
of a continuous $L^2$ function, and a bounded operator on the level.
It produces a continuous kernel, an integrable diagonal, and equality
of the diagonal integral with both the level and ambient compression
traces. The global-to-local identification and the comparison with
orbital integrals require separate arguments. The published compressed
local trace calculation in Issue #2469 uses a different test and weight.
The external Lean declarations were checked at the source level here.
[Merged Lean source at c7c8bf4c](https://github.com/mccorvie/riemann-masullo/blob/c7c8bf4c420e5236a4bcabd2586f0f570f047301/RiemannMasullo/Ch12_TraceGeometric/Sec4_Isolated.lean) ·
[Local trace comparison discussion](https://github.com/mccorvie/riemann-masullo/issues/2469)

## The lift required by the nuclear trace reduction

On p. 515 the manuscript invokes Lemma C.3.2.2 to transfer a trace to
the half-twisted theta image. The lemma requires a continuous injection
$T:E_1\to E_2$ and a nuclear map $A_0:E_2\to E_1$ with
$A=T A_0$. Its conclusion is equality with the trace of $A_0T$.
This statement does not insert a Hilbert-space orthogonal projector.
Page 515 next invokes Proposition 12.2.2.2. In (12.2.2.2) its lift of a
quotient diagonal is the product of that diagonal with the nonnegative
indentation factor $u_0^\Delta$. At the real place the two points
$(r,r)$ and $(r,-r)$ have the same quotient diagonal value. If the
two lifted values are nonzero and real, they must have the same sign.

For the upper-only mask this necessary condition fails for the
displayed Step II kernel, and the failure occurs at positive radii
arbitrarily close to zero. Put
$
I_j=\int_{\mathbb R} k(v)e^{-(2j+1)v/2}\,dv .
$
Here $I_0=0$ and, writing $M_h(z)=\int h(v)e^{zv}\,dv$,
$I_1=2M_h(-3/2)>0$ and $I_2=6M_h(-5/2)>0$. The support of
$h$ gives $M_h(-5/2)\le(e^{1/4}/2)M_h(-3/2)$.
The geometric-series bound on the exponential gives
$e^{1/4}<4/3$, so $I_2<2I_1$.
The even Fourier kernel satisfies
$\kappa''(0)=-4\pi^2\int \xi^2 q_e(\xi)\,d\xi<0$.
The plateau of the upper-only mask and the Taylor expansion of
$\kappa$ yield
$
J_0(r,r)=\tfrac12\kappa''(0)r^2(I_2-2I_1)+O(r^4),\qquad
J_0(r,-r)=\tfrac12\kappa''(0)r^2(I_2+2I_1)+O(r^4).
$
Thus the first value is positive and the second negative for all
sufficiently small $r>0$. Multiplying either orbit term by a positive
measure-conversion or half-twist factor preserves the contradiction.
This rules out the term-by-term substitution of the displayed kernel
for the indentation lift of a common quotient diagonal. An identity
after summing the orbits could still hold. For example, the literal
real-place sum is already the ambient trace as proved above. To transfer
the trace of the projected operator, one still needs the relevant nuclear
factorization and an equality for its summed diagonal. [Pinned manuscript, pp. 508, 515, 517 and 695](https://math216.wordpress.com/wp-content/uploads/2026/11/the-music-of-the-primes.pdf#page=508)

## Two-place orbit sum with a compact spatial window

Use $S=\{\infty,2\}$ and the compact-log mask $m_c$. The
fundamental domain is $r>0,\ x_2\in U=\mathbb Z_2^\times$, and the
orbits use $\xi=\pm2^n$. Use the lift $k(\log a)$ on $a>0$
and the indicator of $U$ on the finite coordinate as in the
[sharp-cutoff calculation](S_LOCAL_SHARP_CUTOFF.md#quotient-coordinates-and-the-test-lift).
Additive Haar gives $U$ mass $1/2$, and the multiplicative
unit Haar has mass one. In this normalization the norm-one quotient
has mass one.

Let $u_j$ be the multiplicative unit average of the additive
character at a frequency of norm $2^j$. Using
$\mathbf1_U=\mathbf1_{\mathbb Z_2}-\mathbf1_{2\mathbb Z_2}$
and additive Fourier inversion gives
$
u_j=1\ (j\le0),\qquad u_1=-1,\qquad u_j=0\ (j\ge2).
$
On the additive frequency shell of norm $2^j$, the real inverse
Fourier multiplier is $2^{-j}\kappa(2^{-j}x)$. The unit average of
the lift contributes $u_j$. Multiplication of the second unit
argument by $2^n$ contributes $u_{j-n}$ after shell integration.
The remaining constant is $2^{-j}2^{j-1}\operatorname{vol}(U)=1/4$.
In the off-diagonal positive-radius calculation integrate the second
unit argument. On the orbit diagonal the first unit argument is
integrated instead. The shell integral is constant on units, so both
give this same constant. Summing the two real signs and putting
$l=j-n$ gives the following kernel with respect to $ds$:
$
L(r,s)=\frac{m_c(r)}4\sum_{j,l\le1}u_j u_l
\int k(v)e^{-v/2}
\big[
\kappa(e^{-v}2^{-j}r-2^{-l}s)
+\kappa(e^{-v}2^{-j}r+2^{-l}s)
\big]\,dv.
$

The series of integrals of absolute values in this formula converges
locally uniformly for $r,s>0$. On compact positive intervals the ratio
of $r$ and $s$ is bounded above and below, as is $e^{-v}$
on the support of $k$. For pairs with $|j-l|$ larger than a fixed
constant the larger real argument then dominates even in the minus
term. Schwartz decay makes these pairs summable by grouping according
to $\min(j,l)$. For the remaining pairs there are only finitely many
allowed offsets. The change of variable $z=e^{-v}2^{-j}r$ bounds the
integral by $C 2^j/r$ using $\|\kappa\|_1$, which sums as
$j\to-\infty$. This also justifies summing the orbits and
integrating the orbit diagonal over the support of $m_c$.

To identify the operator, write $Df(r)=\sum_{j\le1}u_j f(2^{-j}r)$,
$Bf(r)=f(2r)$, and $T=(I-B)^{-1}$. Then $D=T-B^{-1}$.
Use $D^*$ for the flat $L^2(dr)$ adjoint, $C$ for the even
Fourier transform, and $R_q=C^{-1}M_qC$. The even kernel of $R_q$
on the positive half-line is
$\kappa(r-s)+\kappa(r+s)$. The identity
$C^{-1} B C=B^*=B^{-1}/2$ gives
$
T C^{-1}T^{-1}C=T(I-B^*)=\tfrac12 D,
\qquad
K_q=T C^{-1}T^{-1}M_q T C T^{-1}=\tfrac14 D R_q D^* .
$
Both dilation series defining $D$ and $D^*$ converge in operator
norm on the weighted space by the dilation estimates in the
[weighted quotient construction](S_LOCAL_WEIGHTED_QUOTIENT.md#descending-a-smooth-frequency-gate).
For finite sums the factors in the kernel follow by changes of variables
on the two radius legs. The adjoint Jacobian cancels the input change of
variables. Since $A_k$ commutes with dilations, the series for $L$
identifies the kernel of $B_S=M_{m_c}A_kK_q$ on compactly supported
inputs. Operator norm convergence and local uniform convergence establish
the same kernel when extending to the weighted space.

For completeness, the integrated diagonal gives the trace here. The
existing compact-log result makes $B_S$ trace class in the weighted
ambient space. Restrict both radius legs to $[\epsilon,R]$ with $R$
beyond the spatial support. After conjugation by $\sqrt w$, the
restricted kernel is continuous; its trace is the integral of its
diagonal. Indeed, orthogonal projections onto interval-constant functions
give Riemann averages of that diagonal, and the compressions converge in
trace norm by finite-rank approximation. Letting $\epsilon\downarrow0$
preserves the trace by the same approximation, because the output already
vanishes outside $[1/4,4]$. The weight factors cancel pointwise on
the diagonal. Therefore,
$
\operatorname{Tr}(B_S)=\int_0^\infty L(r,r)\,dr
$
is the literal two-place orbit sum for the compact-log control. With
$P=P_{S,Y}$, the difference from the Atlas trace is
$\operatorname{Tr}((I-P)B_S(I-P))$ by trace cyclicity. This result
establishes the ambient comparison with fixed cutoffs and compact spatial
support away from zero.

For the upper-only mask, the same shell estimates also give an
integrable literal diagonal. For $0<r\le1$ and $r=s$, the bounded-offset
pairs sum to $O(1+|\log r|)$ by summing $\min(1,2^j/r)$ over $j\le1$.
For large offsets group by $b=-\min(j,l)$. There are $O(1+b)$ pairs
at each $b\ge0$, with each bounded by $C\min(1,(r2^b)^{-2})$.
Splitting at $b=\lceil\log_2(1/r)\rceil$ gives
$O((1+|\log r|)^2)$, which is integrable in $dr$.
The literal upper-only orbit integral therefore equals the limit of
the traces with both radius legs restricted to $[\epsilon,R]$.
For each $\epsilon>0$ this is the compact-window argument, with the
restricted spatial mask. This limiting diagonal calculation leaves
trace-class convergence of the unrestricted upper-only operator open.

## Transporting the two-place cutoffs and diagonal

Fix $S=\{\infty,2\}$, the trivial angular type, $Y=4$, and the smooth
masks and test above. There are two source operations at issue.
The insertion of finite ball factors in (2.1.4.5) acts on test
functions. Proposition 12.2.2.2, (12.2.2.2)–(12.2.2.7), lifts an
already specified quotient kernel using an indentation and integrates
its orbit diagonal. Equations (12.4.1.8)–(12.4.1.12) supply the additive
cutoff kernel and its orbit sum. Section 12.3 does not specify a lift
of the projected global kernel that identifies these operations.
[Manuscript, pp. 72, 508 and 514–517](https://math216.wordpress.com/wp-content/uploads/2026/11/the-music-of-the-primes.pdf#page=508)

### Insertion and the two mask errors

Use the positive-radius $dr$ chart with normalized angular Haar as
above. Ball factors outside $S$ restrict rational summation to
$\mathbb Z[1/2]\setminus\{0\}$. Its nonzero elements decompose uniquely
as $n\xi$, with $n$ a positive odd integer and $\xi\in\{\pm2^j\}$.
Absorbing the real signs into the local theta profile $f$ gives
$J_o f(r)=\sum_{n\ {\rm odd}} f(nr)$, independently of the local tensor
presentation. Write $\nu(f)=\int_0^\infty f(r)\,dr$ and
$J_o^\circ f=J_o f-\nu(f)/(2r)$. The factor $1/2$ is the spacing
of the odd integers; the angular Haar normalization is unchanged.
For an outside-$S$ prime set $E$ the restriction replaces the sum by
the terms coprime to $\prod_{p\in E}p$ and the subtracted term by
$\beta_E\nu(f)/(2r)$, where $\beta_E=\prod_{p\in E}(1-p^{-1})$.
Equivalently this is $L_E J_o^\circ$ with $L_E=\prod_{p\in E}(I-D_p)$
and $D_pf(r)=f(pr)$ in radius coordinates.

On the profiles $Ta$ for $a$ even Schwartz, let
$\mathcal F_S=T C_{\mathbb R}T^{-1}$ with $C_{\mathbb R}$ the even real
Fourier transform, and let $I f(r)=r^{-1}f(1/r)$. Then
$J_o^\circ\mathcal F_S=I J_o^\circ$. Indeed $J_o T$ sums over all positive
integers and $\nu(Ta)=2\nu(a)$. The real Poisson formula for $a$ sends
$\sum_{n\ge1}a(nr)-\nu(a)/r$ to the corresponding centered sum for
$C_{\mathbb R}a$ by $I$, including both origin terms. This calculation
also covers a change of additive mean by a mask. Multiplication by
either smooth mask preserves $T$ of the even Schwartz space, by the
finite-shell formula for $T^{-1}M_qT$ above, applied to the relevant
mask. The centered insertion commutes with $A_k$ by a change of
variables in $\nu$ and the dilation sum.

For a mask $b$ define $S_b=J_o^\circ M_b-M_bJ_o^\circ$. On these profiles,
$$
S_b f(r)=\sum_{n\ {\rm odd}}[b(nr)-b(r)]f(nr)
             -\frac{\nu(bf)-b(r)\nu(f)}{2r}.
$$
Write $\check q(r)=q(1/r)$ and $B_S=M A_kK_q$ with $M=M_m$. The
inversion identity and $K_q=\mathcal F_S^{-1}M_q\mathcal F_S$ give
$$
J_o^\circ K_q-M_{\check q}J_o^\circ=I S_q\mathcal F_S,\qquad
J_o^\circ B_S-M A_kM_{\check q}J_o^\circ
 =S_m A_kK_q+M A_k I S_q\mathcal F_S.
$$
These are identities on source profiles. They require no bounded
extension of $J_o^\circ$ to the full weighted Hilbert space. The two
terms locate the spatial and Fourier errors before any diagonal
integration. With finite Euler restriction on the output the
right-hand side is multiplied by $L_E$; comparing instead with
$M A_kM_{\check q}L_EJ_o^\circ$ further adds
$[L_E,M] A_kM_{\check q}J_o^\circ+
 M A_k[L_E,M_{\check q}]J_o^\circ$. This follows by commuting $L_E$
through $A_k$ and keeping its order relative to both masks.

Both source mask errors occur for these cutoffs. Take a smooth
even profile $g$ with zero positive-ray integral and positive-ray
support a proper compact subset of $(15/4,4)$, with $g$ nonzero
near $39/10$. It is the profile of $g\otimes\mathbf1_U$ using the
even real extension in this tensor. For $5/4<r<4/3$ only the odd
integer $3$ can hit this support. For $b=q$ or $b=m_c$, $b(r)=1$
and $b(3r)=q(3r)<1$. Thus
$S_b g(r)=(q(3r)-1)g(3r)-\nu(bg)/(2r)$.
If this vanished on the whole interval, a point outside the support
would force $\nu(bg)=0$, contradicting the nonzero first term near
$r=13/10$. Taking $f=\mathcal F_S g$ makes this a Fourier-gate witness
on the fixed PW core: the source Fourier tensor $g\otimes\mathbf1_U$
has product-norm support below $4$ and satisfies both origin
conditions. Separate nonzero operator errors leave their signed
integrated sum to be determined. The source-profile calculation is
the rational two-place case of the transport equations discussed
in the upstream candidate.
[Semilocal cutoff transport, PR #7882](https://github.com/mccorvie/riemann-masullo/pull/7882)

### The quotient diagonal and the finite-prime correction

For the compact-log mask $m_c$, write $B_S=C_mK_q$ with
$C_m=M_{m_c}A_k$. The compact-log Fourier expansion gives smooth
columns $u_n$ on one compact annulus and functionals $\ell_n$ on
$H=L^2(w(r)dr)$. The column seminorms grow polynomially and
$\|\ell_n\|_{H^*}$ decays faster than every power. Each $u_n$ lifts
to the even radial function $u_n(|x|)\mathbf1_U(z)$, extended by
zero at the real origin. This has fixed finite-place support away
from zero and is flat along the real origin, as required by
$\mathcal S_{00}$ in Remark 7.2.1.3. The resulting nuclear series
with rows $\ell_nK_qP$ factors $B_SP$ through the inclusion of the
stated small theta image into $H$, as required by Lemma C.3.2.2.
The same construction with rows $\ell_nK_q$ factors $B_S$.
[Manuscript, pp. 335, 515 and 695](https://math216.wordpress.com/wp-content/uploads/2026/11/the-music-of-the-primes.pdf#page=335)

For the projected trace, the row Riesz vectors for $\ell_nK_qP$
lie in $\operatorname{ran}P$. They have continuous representatives
on compact positive intervals. In fact an unfolded band-limited profile
$v$ equals its convolution with a Schwartz function whose Fourier
transform is one on the band. Weighted Cauchy–Schwarz against that
convolution gives $|v(x)|\ll_Y\|v\|_H(1+|x|)^{-\alpha}$, since
$w(y)^{-1}\ll (1+|y|)^{-2\alpha}$ on the even line. The dyadic fold
$Tv$ thus converges locally uniformly on the positive ray, with an
evaluation bound there controlled by $\|Tv\|_H$, by boundedness of
$T^{-1}$. The rapid row bounds give a continuous, locally normally
convergent kernel for $B_SP$. Its diagonal is integrable by the
nuclear series. In the normalized quotient Haar chart $dr/r$ the
kernel has the extra factor $\sqrt{rs}$ relative to its $ds$ kernel
in the $dr$ chart, so the two diagonal integrals agree. Proposition
12.2.2.2 therefore lifts this specified projected trace by its
indentation. Meanwhile the literal Step II orbit sum above
integrates to $\operatorname{Tr} B_S$. With $P^\perp=I_H-P$ the exact
correction from the literal integral to the projected trace is
$-\operatorname{Tr}(P^\perp B_S P^\perp)$. The indentation identity
here uses the quotient kernel of $B_SP$ and does not identify the
printed Step II orbit terms with that lift.

There is also a finite-prime trace identity with the local masks and
input projection retained. Let $\chi$ be a compactly supported
observer equal to one on the column annulus $[a,b]$ of $C_m$, with
support of lower endpoint $a_\chi>0$. On compact columns only
$n\le b/a_\chi$ can contribute to $\chi L_E J_o^\circ$. Once $E$
contains every odd prime up to this bound, only $n=1$ survives.
Consequently, for $R=P$ or $R=I_H$,
$$
\begin{aligned}
\chi L_E J_o^\circ B_S R
 &=B_SR-\frac{\beta_E}{2}(\chi/r)\otimes(\nu B_SR),\\
\operatorname{Tr}(\chi L_E J_o^\circ B_SR)
 &=\operatorname{Tr}(B_SR)
   -\frac{\beta_E}{2}\nu\!\left(B_S R(\chi/r)\right).
\end{aligned}
$$
Here the insertion is applied to the compact output columns; the
exact identity extends in trace norm, with error $O(\beta_E)$.
The divergence of the odd harmonic series implies $\beta_E\to0$
under exhaustion. Thus the choice $R=I_H$ reaches the literal
orbit integral and $R=P$ reaches the compressed diagonal. This
gives a trace comparison for a specified placement of the insertion
and both masks.

For comparison, put $B_g^{\rm rad}=C_m M_{\check q}$ in this same
radius chart. For each smooth PW core input $f$, the other order
$B_g^{\rm rad}L_EJ_o^\circ f$ tends in $H$ to $B_g^{\rm rad}f$.
Indeed the convolution uses a fixed input annulus and the odd
sieve converges uniformly there by rapid decay at infinity.
The centered term is $O(\beta_E)$ on that annulus. Hence the
combined observed transport defect tends on this core to
$C_m(K_q-M_{\check q})f$. It is nonzero even after combining
the two mask errors. Use the core $f$ with $K_q f=f$ constructed
below, and let $a_k>0$ be the lower endpoint of $\operatorname{supp}k$.
On $1/4<r<e^{a_k}/4$ all arguments $e^{-v}r$ of the convolution
are below $1/4$, where $\check q=0$. Thus $B_g^{\rm rad}f=0$ there.
The function $A_k f$ is real analytic and its second derivative
at zero is nonzero by the calculation below. Because $m_c>0$ on
this interval, $B_S f$ is nonzero on some subinterval.

For the two fixed limiting operators with the common input
projection $P$, the signed scalar difference is
$\operatorname{Tr}(C_m(K_q-M_{\check q})P)$. The core limit alone
does not give trace convergence of the other ordered family.
The global rows and a normalized lift are given below. The signed
trace of the two fixed local operators and their identification with
the manuscript's additive-cutoff comparison require separate arguments.

For the printed upper-only mask $m_+$, there is a range obstruction
to the same $\mathcal S_{00}$ factorization. A unit-averaged
$\mathcal S_{00}$ tensor has finitely many dyadic shells away from
zero and each real coefficient is flat at zero. Its local theta
profile is therefore a finite sum of flat real dilates. Take a
nonzero even smooth $h_0\ge0$ supported in $1<|\xi|<3/2$, and put
$b=h_0''$, $f=C_{\mathbb R}b$. The unfolded Fourier profile of $f$
in the local core is $b-\tfrac12 b(\cdot/2)$ since
$T^{-1}f=f-f(2\cdot)$. It satisfies both origin conditions, and its
folded support is below $3$. Thus $Pf=f$ and $K_qf=f$. Yet
$$
(M_{m_+}A_kK_qf)''(0)=6 M_h(-5/2) f''(0)\ne0
$$
by the real-place derivative calculation and the plateau of $m_+$.
This output cannot lie in the proposed theta image; in particular the
inclusion in the factorization on p. 515 fails for the literal
upper-only action on this core. The integrable restricted-window
diagonal proved above remains available for that mask.

## The global diagonal on p. 520

Let \(G=P^{\mathrm{geom}}_{1/2}\) on the global trivial angular component
and write \(I-G=P^{\mathrm{spec}}_{1/2}\). The range of \(G\) is the
weighted closure of the global theta image of test functions satisfying
both origin conditions. Page 520 invokes the full geometric quotient
kernel of Definition 10.4.3.7. Equation (10.4.3.48) identifies its
weighted kernel after multiplying the output by a smooth spatial cutoff
\(\rho\) with that of \(M_\rho A_k G\). The finite Paley–Wiener
condenser \(Q_g\) is a separate right factor, with \(GQ_g=Q_g\).
Definition 10.4.3.7 uses Sobolev order \(s\ge3\). The compactly
localized row calculation below applies directly also at Atlas's
order \(s=2\). In both cases \(0<\alpha<1/2\).
[Manuscript, pp. 456, 473, 489 and 520](https://math216.wordpress.com/wp-content/uploads/2026/11/the-music-of-the-primes.pdf#page=473)

Use the half-twisted radius chart \(H_s=L^2(w_s(r)\,dr)\) with
normalized angular mass one and
\[
w_s(r)=\max(r^{2\alpha},r^{-2\alpha})(1+\log^2 r)^{s/2},\qquad
a_k(r,z)=\frac{k(\log(r/z))}{\sqrt{rz}}.
\]
The latter is the \(dz\)-kernel of \(A_k\) in this chart. With the
inner product linear in its first argument, put
\(b_r(z)=\overline{a_k(r,z)}/w_s(z)\). The actual compactly localized
global projected row on radius inputs is
\[
(M_\rho A_kGf)(r)=\rho(r)\langle f,Gb_r\rangle_{H_s}.
\]
In the quotient Haar chart \(dz/z\) the kernel is
\(\sqrt{rz}\,\rho(r)w_s(z)\overline{(Gb_r)(z)}\), with \(Gb_r\)
interpreted in the weighted Hilbert space. For the kernel with a
right Paley–Wiener condenser the corresponding row is \(Q_g b_r\).

The compact-log expansion of \(C_\rho=M_\rho A_k\) gives an
operator-norm summable nuclear series
\(C_\rho f=\sum_n u_n\ell_n(f)\),
\(\ell_n(f)=\int d_n(z)f(z)\,dz\), with smooth columns and rows
supported on compact annuli. The column seminorms grow at most
polynomially in \(n\), and the row seminorms decay faster than every
power. Consequently the projected rows in the series are
\[
\ell_n^G=\ell_n G,\qquad
\operatorname{Tr}(C_\rho G)=\sum_n\ell_n(G u_n).
\]
This is also the compactly localized smoothed quotient diagonal.
On a compact annulus the transformed row
\(w_s\,\overline{G(\overline{d_n}/w_s)}\) is locally \(L^2\)
with rapid decay in \(n\) in that norm. Applying a quotient approximate
identity in the two kernel variables is uniformly bounded in these
local \(L^2\) norms. The column smoothing converges uniformly on the
compact output window and the row smoothing converges in local
\(L^2\). For pointwise diagonal regularity, choose multiplicative
intervals shrinking in the radius coordinate and compact open
neighborhoods shrinking in the angular factor. In the trivial
angular component the averages reduce to one-dimensional averages.
The localized \(L^2\) maximal inequality applied to the rows and
the uniform column bounds give an integrable sum of diagonal
majorants on the compact window. Lebesgue differentiation for each
row then gives the smoothed diagonal almost everywhere with
integral equal to the displayed trace.
If the spatial cutoff is applied after smoothing,
the same argument uses a slightly larger compact window for the
columns and then multiplies by \(\rho\). The factor \(\sqrt{rz}\)
on the diagonal changes \(dr/r\) to \(dr\).

### Transport of the projected row on centered inputs

For \(h=Ta\) with \(a\) even Schwartz, write \(J=J_o^\circ\).
The centered odd insertion has the full global centered theta image
\[
Jh(r)=\sum_{n\ge1} a(nr)-\frac{\nu(a)}r,\qquad GJh=Jh.
\]
For the second identity, the centered sum for any even Schwartz \(a\)
is bounded near zero by Poisson summation and is \(O(r^{-1})\) at
infinity, hence lies in \(H_s\). Choose even smooth compactly supported
\(b,c\) with \(b(0)=1\), \(c\) supported away from the origin and
\(\nu(c)=1\). Subtract \(a(0)b(\cdot/\varepsilon)\) and correct the
remaining integral by a multiple of \(R^{-1}c(\cdot/R)\).
The coefficient of the second correction stays bounded as
\(\varepsilon\downarrow0\). The two centered image norms tend to zero,
by the weighted dilation estimate, with bounds
\(O(\varepsilon^{1/2-\alpha}(1+|\log\varepsilon|)^{s/2})\) and
\(O(R^{-1/2+\alpha}(1+\log R)^{s/2})\), respectively. These bounds
follow by substituting \(r=\varepsilon x\) and \(r=Rx\) in the
norms and using submultiplicativity of the exponential weight and
the corresponding product bound for the logarithmic factor. The
repaired real test function tensored with the full product of finite
unit balls satisfies both global origin conditions. Closedness of
\(\operatorname{ran}G\) gives the assertion.

Changing variables \(z=nr\) in the odd sum gives the transported
functional on the local radius profiles:
\[
\ell_n^G(Jh)=\Lambda_n(h),\qquad
\Lambda_n(h)=\int_0^\infty
\left[\sum_{j>0\ \mathrm{odd}}\frac{d_n(z/j)}j
-\frac12\int_0^\infty d_n(r)\,\frac{dr}{r}\right]h(z)\,dz.
\]
The sum under the integral is finite for each \(z\).
The change of variables is absolutely integrable: the source profile
\(h=Ta\) is \(O(1+|\log z|)\) at zero and rapidly decreasing
at infinity, and each \(d_n\) has compact annular support.
The bracket is constant below that annulus. At infinity it is
rapidly decreasing by applying Poisson summation to the odd mesh
of the even extension of \(x\mapsto d_n(1/x)/x\), which is smooth
and compactly supported away from zero. In the convention
\(\widehat F(\tau)=\int_{\mathbb R}F(x)e^{-2\pi i x\tau}\,dx\),
put \(F_n(x)=d_n(1/|x|)/|x|\) for \(x\ne0\) and \(F_n(0)=0\).
The bracket equals
\(\tfrac14\sum_{\ell\ne0}(-1)^\ell\widehat F_n(\ell z/2)\).
Here \(\tfrac14\widehat F_n(0)=\tfrac12\int_0^\infty d_n(r)\,dr/r\).
For \(z\ge1\), Fourier decay with any integer power \(N>1\)
bounds the series by \(C_{N,n}z^{-N}\), with \(C_{N,n}\) rapidly
decreasing in \(n\). Together with the constant formula near zero
and the finite sum on the intermediate interval, this gives rapid
decay of \(\|\Lambda_n\|_{H_s^*}\) in \(n\).

In particular, retaining the two masks and testing their transport
against the actual global row gives the signed pairings
\[
\begin{aligned}
\ell_n^G(S_m A_k K_q h)
 &=\Lambda_n(M_m A_k K_qh)-\ell_n^G(M_m J A_k K_q h),\\
\ell_n^G(M_m A_k I S_q\mathcal F_Sh)
 &=\ell_n^G(M_m A_k J K_q h)
   -\ell_n^G(M_m A_k M_{\check q}J h).
\end{aligned}
\]
The middle two terms cancel because the centered insertion commutes
with \(A_k\). Thus the remaining row difference is
\[
\Lambda_n(B_Sh)-\ell_n^G(M_m A_kM_{\check q}Jh).
\]
This identity on the source core keeps \(G\) on the masked global
input. In fact the reflected mask alone can leave the range of the
full \(G\) on this core. To see this, take an interior zeta zero
\(\rho_0\ne1\) of the strip, for example the certified critical-line
zero used above. The continuous functional
\[
L_{\rho_0}(f)=\int_0^\infty f(r)r^{\rho_0-1}\,dr
\]
is the zeroth Mellin evaluation from the manuscript's description
of the spectral dual, and annihilates \(\operatorname{ran}G\).
Continuity in radius coordinates follows by Cauchy–Schwarz and
\(|\Re\rho_0-1/2|<\alpha\).
[Manuscript, p. 472, equation (10.4.3.39)](https://math216.wordpress.com/wp-content/uploads/2026/11/the-music-of-the-primes.pdf#page=472)

Choose an even smooth \(a\) with positive-ray support in
\((4/15,1/2)\), integral \(\nu(a)=0\), and \(L_{\rho_0}(a)\ne0\).
The difference of two unit-integral bumps about points with distinct
values of \(r^{\rho_0-1}\) has these properties when their supports
are small enough. For \(h=Ta\) the centered full insertion is
\(\sum_{j\ge1}a(jr)\). On the support of \(\check q\), \(r>1/4\),
so \(a(jr)=0\) for \(j\ge2\). The mask is one on the support of \(a\).
It follows that \(M_{\check q}Jh=a\), and therefore
\[
G M_{\check q}Jh\ne M_{\check q}GJh .
\]
This witness is for the centered source core. It does not fix the
source columns of the manuscript's additive-cutoff trace or
determine the signed diagonal correction.

### Continuous extension of the signed row

Fix the compact mask $m=m_c$ and use the same order $s$ for both
radius spaces. Write $C=C_m$, $B_S=CK_q$ and $B_g^{\rm rad}=CM_{\check q}$.
Let $d_n^G=w_s\overline{G(\overline{d_n}/w_s)}$. Define
$$
\widetilde d_n(z)=\check q(z)\int d_n^G(r)m(r)a_k(r,z)\,dr .
$$
If the output support is in $[a,b]$ and $\operatorname{supp} k\subset[A,B]$,
the new row is supported in $[ae^{-B},be^{-A}]$. For every integer
$j\ge0$, weighted Cauchy–Schwarz and orthogonal contractivity give
$$
\|\partial_z^j\widetilde d_n\|_\infty
\le \|\ell_n\|_{H_s^*}\sup_z
\|m(\cdot)\partial_z^j[\check q(z)a_k(\cdot,z)]\|_{H_s}.
$$
The supremum is finite by smoothness on the fixed compact rectangle.
The same bound for the next derivative justifies differentiation
under the row integral. This proves rapid decay in every seminorm
without differentiating the projected density.

Write $\Lambda_d$ for the centered odd-mesh functional above with
density $d$. Fubini on the compact rectangle against $Jh$ on the core
and the odd-mesh formula yield
$$
\ell_n^G(B_g^{\rm rad}Jh)=\Lambda_{\widetilde d_n}(h),\qquad
\Delta_n=\Lambda_{d_n} B_S-\Lambda_{\widetilde d_n}.
$$
For rows on a fixed annulus, the odd-mesh estimate at infinity with
two integrations by parts and the finite sum on bounded intervals
give $\|\Lambda_d\|_{H_s^*}\le C_{\rm ann}\|d\|_{C^2}$.
Indeed the density is bounded for $z\le1$ and is $O(z^{-2})$
for $z\ge1$, and $w_s\ge1$. Thus
$\|\Delta_n\|_{H_s^*}\le C_N(1+n)^{-N}$ for every $N$.
The extension is unique since $T$ is boundedly invertible and
the even Schwartz restrictions are dense. This argument uses
boundedness of the localized rows only.

### Which columns enter the fixed trace?

Identify the two trivial angular radius charts by their common
$dr$ coordinate with angular mass one. The quotient half twist is
$f(r)\mapsto\sqrt r f(r)$ into measure $w_s(r)\,dr/r$.
On the local side the additive unit mass $1/2$ and the shell
normalization give $K_q=D R_qD^*/4$ as derived above. Step II puts
this gate on the **input**. In the common expansion of $C$ the output
columns are $u_n$ in both charts. The corresponding inputs to
$\ell_n$ in the trace are $G u_n$ globally, $K_q u_n$ for the literal
local orbit integral, and $K_q P u_n$ for the local compression.
With $R=I_H$ or $P$, cyclicity gives at this fixed compact cutoff
$$
D_R=\operatorname{Tr}(CG)-\operatorname{Tr}(CK_qR)
=\sum_{n\ge0}\ell_n((G-K_qR)u_n).
$$
In particular $D_P-D_{I_H}=\operatorname{Tr}(P^\perp B_S P^\perp)$.
For $\|u_n\|\le U(1+n)^a$ and $\|\ell_n\|\le L_N(1+n)^{-N}$,
the absolute tail after $M$ is bounded for $N>a+1$ by
$$
\frac{U L_N(1+\|K_q\|)}{N-a-1}(1+M)^{1+a-N}.
$$
This follows by integral comparison. The cutoff cosine columns
allow $a=0$. The constants and projected entries require enclosures
before a numerical sign can be assigned.

There is a specific obstacle to using the commutator calculation for
this difference. Substituting $h_n=u_n$ into $\Delta_n$ pairs
$\ell_n G$ with $(JB_S-B_g^{\rm rad}J)u_n$. Summing inserts the
outer $C$ from the rows and columns in addition to the convolution
already in each $B$. Even if $J$ were bounded, cyclicity would give
$\operatorname{Tr}(CG(JB_S-B_g^{\rm rad}J))$, whereas $D_R$ contains
only one $C$ per term. The two series require a separate identity.
The common radius chart permits subtraction of the two compact
traces. It supplies no intertwiner identifying the additive cutoff
with the global stratum restriction or the limiting diagonal on p. 520.

### Direct comparison and a first enclosure

Prioritize the literal compact orbit diagonal, $R=I_H$. Its kernel
before the frequency gate has diagonal $m_c(r)k(0)/r=0$. The smooth
compact kernel of $C$ has a normally convergent nuclear expansion
on the input and output annuli, so integrating this diagonal gives
$\operatorname{Tr}C=0$. With $Q=I_H-G$ this gives exactly
$$
D_I=-\operatorname{Tr}(CQ)-\operatorname{Tr}(CK_q).
$$
Each term retains the spatial mask. No identification of the
commutator sum is needed. Even in two dimensions, taking
$G=J=I$, $C=\operatorname{diag}(1,-1)$ and
$K_q=M_{\check q}=\operatorname{diag}(1,0)$ gives $D_I=-1$
and zero commutator. This excludes a proof by cyclicity alone.

For the local term we can use flat $L^2(dr)$. Indeed $B^*B=BB^*=I/2$
for $Bf(r)=f(2r)$. The identity $D=(2B-I)[B(I-B)]^{-1}$
implies $D^*D=DD^*=4I$ by multiplication. Thus $K_q=D R_q D^*/4$
is a positive contraction in the flat norm since $0\le q\le1$.
The flat and weighted local traces agree term by term in the
expansion of $C$ since each column lies in both spaces and the gate
agrees there. The global $Q$ stays in the weighted space. Both traces
are real by conjugation invariance of the radial test, theta range
and real even multiplier.

Here is a computable alternative to the cosine tail. In log coordinates
$x=\log r$, $y=\log z$ after the half twist, put $b=\log4$,
$X=[-b,b]$, $Y=X-[\log2-1/4,\log2+1/4]$ (interval difference).
The kernel is $m_c(e^x)k(x-y)$ on $X\times Y$ and zero outside.
Periodize $k$ with period four. No other translate contributes on
$X-Y$ since $2b+1/2<4$. Put
$c_j=\frac14\int k(t)e^{-i\pi jt/2}\,dt$ for $j\in\mathbb Z$.
Each separated exponential term without its coefficient has trace
norm at most $F=\sqrt{2b(2b+1/2)}$ in the flat space and at most
$W=F e^{b/8}\sqrt{1+b^2}$ in the weighted space at order two and
$\alpha=1/8$. This uses $\sup_X\sqrt{w_s(e^x)}$ on the output and
$w_s^{-1}\le1$ on the input.

For $M\ge1$, Parseval and Cauchy–Schwarz give
$$
\sum_{|j|>M}|c_j|\le t_M=
\min_{p=1,2}\frac{\|k^{(p)}\|_2}{2}
\left(\frac{2}{\pi}\right)^p
\sqrt{\frac{2M^{1-2p}}{2p-1}},\qquad
\sum_j|c_j|\le H_M=\frac{\sqrt{2M+1}}{2}\|k\|_2+t_M.
$$
The direct series has absolute tail at most $(W+F)t_M$.
For the whole series subtract half the identity from each positive
contraction, using the zero trace of $C$ in both spaces. This yields
$|D_I|\le(W+F)H_M/2$. Centering a finite head separately would
require retaining its trace.

The [Arb replay](../../tools/s_local_direct_trace.py) bounds the
three derivative norms by integrating upper rectangles in
$u=2-32(t-\log2)^2$ on both transition arcs. The speed is
$\sqrt{128(2-u)}$. The plateau contributes at most $1/32$ to
$\|k\|_2^2$. For $y=\min(u,1-u)\le1/128$, put $v=1/y$.
The log odds $L=-1/y+1/(1-y)$ have derivatives bounded by
$2j!v^{j+1}$ for $1\le j\le4$. The logistic derivatives through
order four at $L$ have magnitude at most $2e^{2-v}$, by their
explicit polynomials in the logistic value. The chain rule therefore
bounds each transition derivative through order four by
$1000v^8e^{2-v}<1$ for $v\ge128$. On the other cells the script
evaluates the derivative formulas by ball arithmetic. The search
over head sizes only selects an index for the proven bound.

At 106 bits the bounds for $\|k\|_2,\|k'\|_2,\|k''\|_2$ are
412, 57068 and 16444798. Using the unrounded balls at $M=168$
gives $|\operatorname{Tr}(CK_q)|\le7573$,
$|\operatorname{Tr}(CQ)|\le15393$ and $|D_I|\le22966$.
The uncentered absolute tail for $M=1024$ is at most 759.
This coarse estimate uses no trial-space information and leaves the
sign open. [Saved result](s-local-direct-trace.json)

~~~sh
uv run --no-project --with python-flint==0.9.0 python tools/s_local_direct_trace.py
~~~

### Signed finite head with trial spaces

For a finite head $A$ of $C$, choose certified finite spans
$E\subseteq\operatorname{ran}Q$ and $F_0\subseteq\ker Q$.
Mellin Riesz vectors at proven interior zeros and repaired geometric
theta inputs supply candidates. With $U=I-P_E-P_{F_0}$,
$Q_0=Q-P_E$ is a projection dominated by $U$. Write
$Z=U(A+A^*)U/2$. Then
$$
-\operatorname{Tr}Z_-\le
\Re\operatorname{Tr}(AQ)-\Re\operatorname{Tr}(AP_E)
=\operatorname{Tr}(ZQ_0)\le\operatorname{Tr}Z_+.
$$
Both inequalities follow from positivity on the two spectral parts.
They are sharp over unrestricted choices of the unknown projection
on $U H_s$, by taking the respective spectral projections of $Z$.

For $A=XY^*$ with finite column maps (coefficients absorbed in $X$),
put $V=[X,Y]$, $L=\tfrac12\left(\begin{smallmatrix}0&I\\I&0\end{smallmatrix}\right)$.
For a basis map $B_0$ of $E\oplus F_0$, the projected Gram matrix is
$$
H=V^*V-V^*B_0(B_0^*B_0)^{-1}B_0^*V.
$$
By polar decomposition the nonzero spectrum of $Z$ equals that of
$H^{1/2}LH^{1/2}$, including multiplicities. This works even when
$H$ is singular. A verified Gram solve and eigenvalue enclosures
would bound both endpoints. Existing local packet Gram entries use
different trial spaces. The first missing numerical inputs are
certified global cross pairings and the spectral and geometric Gram
blocks. The interval above uses the full norm bound only.

### A spectral trial at the ninth harmonic

The [106-bit replay](../../tools/s_local_spectral_trial.py) uses the
[saved input and output intervals](s-local-spectral-trial.json).
Divide integer interval endpoints by one million. The previous
$[-22966,22966]$ enclosure remains the reference.

In log coordinates put $W(t)=e^{|t|/4}(1+t^2)$. The replay checks
opposite Hardy signs and nonvanishing of the zeta derivative in
the existing bracket near $\gamma=14.13472514$. The two Riesz
vectors $e^{\pm i\gamma t}/W(t)$ belong to the spectral complement
by interior Mellin annihilation. This uses only the selected zero
and conjugation. Their Gram diagonal is in $[2.153101,2.153102]$
and the cross term in $[0.000630,0.000631]$. Indeed the entries are
$2\int_0^\infty \cos(\delta t)e^{-t/4}/(1+t^2)\,dt$ with
$\delta=0,2\gamma$. At 64 add a symmetric tail of radius
$8e^{-16}/4097$. The real cosine and sine directions divided by
$W$ are orthogonal with positive squared norms given by half the
sum and half the difference. Both directions use the same zero pair.

Choose $\omega=9\pi/2$, the closest period-four frequency to
$\gamma$. In the real Gram matrix the first two columns are cosine
and sine at $\omega$ multiplied by $m_c(e^t)$, the next two are
cosine and sine multiplied by $\mathbf1_Y/W$, and the last two are
the trial directions. The mixed integration interval $X\cap Y$
ends at $\log 2+1/4$. The replay integrates the smooth bulk with
Arb and elementary primitives, bounding both mask transitions by
interval rectangles using monotonicity. For $c_9=a+ib$ it integrates
the even bump about $\log 2$ and uses the multiplier
$-(\omega^2+1/4)/4$ with phase $e^{-i\omega\log 2}$.
Multiplying the first column pair on the right by
$2\left(\begin{smallmatrix}a&b\\ -b&a\end{smallmatrix}\right)$
gives the output map $X_9$. With the next pair $Y_9$ the real
operator $A=X_9Y_9^*$ contains precisely the two modes $\pm9$.

For zero, one or two trial directions, subtract their orthogonal
Gram contributions to obtain $H$ above. Write $p=\operatorname{Tr}(AP_E)$.
The plain product estimate has center $p$ and radius
$\sum_i\|UX_{9,i}\|\|UY_{9,i}\|$. Centering at
$p+\operatorname{tr}(LH)/2$ halves this radius because
$\|2Q_0-U\|\le1$. At that same center balanced polarization gives
radius $\|UX_9\|_{HS}\|UY_9\|_{HS}/2$ by reciprocal rescaling of
the two maps. This radius always dominates the centered row radius
by Cauchy–Schwarz. The moment radius is
$\sqrt{4\operatorname{tr}(LHLH)}/2$ since the rank is at most four.
The best bound uses the smallest upper radius. The trace of this
finite pair is retained throughout.

| Known directions | Plain product | Balanced polarization | Moment | Best centered pair |
|---|---|---|---|---|
| None | [-3.550832, 3.550832] | [-0.516989, 3.061014] | [-0.872804, 3.416828] | [-0.516978, 3.061002] |
| Cosine | [-1.067393, 3.418599] | [0.713352, 3.006276] | [0.326116, 3.393512] | [0.728809, 2.990819] |
| Cosine and sine | [1.259626, 3.331183] | [1.896179, 2.943250] | [1.883227, 2.956202] | [1.896243, 2.943187] |

### Direct orbit estimate and full interval

Use the two-place orbit kernel above, $a=-j,b=-l\ge-1$, and
$x=e^{-v}$. The spatial integral of each signed kernel is
$F(d)=\int m_c(r)\kappa(dr)\,dr$ with $d=2^a x\pm2^b$.
Represent the two spatial edges and the even frequency gate by
averages of sharp cutoffs using the monotone transition. Then $F$
is the average of
$$
\frac{\operatorname{Si}(2\pi |d|B)-\operatorname{Si}(2\pi |d|A)}
{\pi |d|},\qquad
15/16\le A\le16/15,\quad225/16\le B\le16.
$$
Here $A,B$ are the products of the frequency edge with the two
spatial endpoints. Their dependence is allowed. The absolute bound
is $\min(30,1/|d|,0.4/d^2)$ by support, the alternating lobes
$0\le\operatorname{Si}(t)\le\pi$ for $t\ge0$, and the integrated
tail bound $|\operatorname{Si}(t)-\pi/2|\le2/t$. Differentiating
the sharp expression gives $|F'|\le3/d^2$. Differentiating under
the Fourier integral also gives $|F'|\le 2\pi\int_{-4}^4|\xi|d\xi
\int_{1/4}^4 r\,dr<1700$. For $0<|d|\le2$ the code evaluates
the endpoint products at their midpoints with derivative bounds
$\min(2\pi|d|,1/A_{\min})$ for the lower sine integral and the
corresponding upper-edge bound, then includes variation in $d$.
Intervals touching zero use the support bound.

Keep both signs on $-1\le a,b\le3$ and the minus terms $a=b+1$
for $4\le a\le9$. Include the unit signs and factor $1/4$.
Integrate in the transition coordinate of the direct replay with
2048 cells per arc, retaining the sign of $k$ in the interior.
At either end the derivative bounds above give $|h''|\le320$.
On the plateau $\int |k(v)|e^{-v/2}dv<1/10$. The finite enclosure
includes this contribution symmetrically.

For $n=\max(a,b)\ge4$ outside the exceptional minus terms,
$|d|\ge2^n/8$ since $e^{-1/4}/2\le x\le e^{1/4}/2$.
There are at most $4n+6$ terms per level. Thus the omitted
nonstationary absolute sum is at most
$$
\frac{0.4\cdot64}{4}\|ke^{-v/2}\|_1
\sum_{n\ge4}(4n+6)4^{-n}\le63.398236.
$$
For the remaining minus terms Minkowski and Plancherel give
$\|F\|_2\le\sqrt8\int_{1/4}^4r^{-1/2}dr=\sqrt{72}$.
Changing variables from $v$ to $x$ sends
$k(v)e^{-v/2}dv$ to a density of norm $\|k\|_2$ in $dx$.
The remaining bound is $\|k\|_2\sqrt{72}\sum_{n\ge10}2^{-n/2}/4
\le93.166113$. The resulting local trace lies in
$[-244.488285,256.431905]$.

For the remaining global modes use $M=168$, replace the Parseval
head by $\sqrt{(2M-1)(\|k\|_2^2/4-2|c_9|^2)}$ and retain the
second-derivative tail. The unscaled complex column norm product
is the square root of the product of the first and second diagonal
block traces of the original real Gram matrix. Center the remainder
at $-\operatorname{Tr}(A)/2$ because $\operatorname{Tr} C=0$.
This yields the following outward bounds on $D_I$ with identical
local data and identical bounds on all other modes.

| Known directions | Direct interval |
|---|---|
| None | [-7680.826646, 7668.883026] |
| Cosine | [-7680.756466, 7667.637242] |
| Cosine and sine | [-7680.708830, 7666.469805] |

The trial information reduces the pair width by 70.74% and the
full width by only 0.0165%. The residual global modes dominate.
The positive pair alone gives no sign for the full difference.

~~~sh
uv run --no-project --with python-flint==0.9.0 python tools/s_local_spectral_trial.py
~~~

### An exact cancellation on the normalized idele lift

On the rational idele group take
\(D=\mathbb R_{>0}\times\prod_p\mathbb Z_p^\times\).
Every rational idele class has a unique representative in \(D\):
the finite valuations determine a rational multiplier up to sign,
and the positive real coordinate fixes that sign. The indicator
\(u_0=\mathbf1_D\) is locally constant with
\(\sum_{\eta\in\mathbb Q^\times}u_0(\eta x)=1\). Its support is
proper over the quotient because the quotient map restricts to
a homeomorphism on \(D\). Use the lift of the
convolution test supported on \(D\) obtained by pulling \(\varphi\)
back to \(D\) and extending it by zero. This is a smooth compact
lift of the test in the trivial angular component.

For \(x\in D\) and \(\xi\in\mathbb Q^\times\), the orbit factor of
the diagonal indentation on \(k^{\mathrm{spec}}\) is
\[
\sum_{\eta\in\mathbb Q^\times}u_0(\eta x)u_0(\eta \xi x)
=\mathbf1_{\{\xi=1\}} .
\]
The lifted convolution on the same orbit vanishes for \(\xi\ne1\)
since \(\xi^{-1}\notin D\). Its \(\xi=1\) term is
\(\varphi(1)=k(0)=0\) for the fixed test. Hence every nonidentity
orbit diagonal vanishes for this lift. For each finite set \(E\)
of primes outside \(S\), the input restriction
\(\alpha_E(y)=\prod_{p\in E}\mathbf1_{\mathbb Z_p^\times}(y_p)\)
is one on the surviving identity term. The indentation and these
restrictions are locally constant, so they have the same factors on
the smoothed orbit diagonal by Proposition 12.2.2.2. The compact
spatial cutoff acts on the output leg in both versions. The orbit
integral of this normalized lifted kernel is therefore independent of
\(E\), already before a cutoff limit in \(E\).
[Manuscript, pp. 24, 495, 508 and 520](https://math216.wordpress.com/wp-content/uploads/2026/11/the-music-of-the-primes.pdf#page=24)

This proves cancellation of the outside-\(S\) input stratum
restriction for the stated lift. Independence of the full orbit mass
from the uncut lift does not by itself give independence of each
piece for another indentation or test lift. In particular, the
calculation does not identify the additive Fourier gate on
pp. 515–517 with a restriction on this global kernel. The
outside-\(S\) Euler restriction on centered theta profiles and the
input stratum on the normalized lifted diagonal are different
operations. The fixed real-place numerator with prime 2 removed is
unbounded along a subsequence under the stated RH input. It therefore
cannot represent this normalized finite-stratum global diagonal up to
\(o(1)\) as the excluded-prime set exhausts the outside places.

The upstream cutoff-transport PRs
[#7878](https://github.com/mccorvie/riemann-masullo/pull/7878) and
[#7882](https://github.com/mccorvie/riemann-masullo/pull/7882)
closed without merge. The
[closing comment on #7882](https://github.com/mccorvie/riemann-masullo/pull/7882#issuecomment-7263829144)
points to
[#7862](https://github.com/mccorvie/riemann-masullo/pull/7862),
inspected at head `6fb86f283cc362140eb67333edf80c1e26d91aaf`.
Two related candidates are the rational norm-section shell
cancellation in
[#7922](https://github.com/mccorvie/riemann-masullo/pull/7922)
at `2353d95eda4bca2557129644d9b200bb135b7609` and the
isolated p. 520 result in
[#7934](https://github.com/mccorvie/riemann-masullo/pull/7934)
at `f0b3f7efa83f61367f9b0a966f036862ab28cb7d`.
The latter uses an enlarged saturated set of places, order at least
three, and a specified cutoff path. An application to the fixed
two-place additive-cutoff pairing has yet to be justified. The
candidate pins record source inspection.

At the [later #7862 revision](https://github.com/mrshu/riemann-masullo/blob/c2d780a102293a9a02d4d71d513aca42ad655e8b/RiemannMasullo/Ch12_TraceGeometric/Sec5_Isolated.lean)
the Abel calculation concerns the weighting of the inverse theta
factor. In [the pinned #7934 source](https://github.com/thierryaaron/riemann-masullo/blob/f0b3f7efa83f61367f9b0a966f036862ab28cb7d/RiemannMasullo/Ch12_TraceGeometric/Sec3_Page520_Isolated.lean),
`traceFormula_exteriorZeros_iff_page520_actual` quantifies over all
admissible tests and widths and allows an existential choice of datum.
For a fixed test and width, `exists_page520Datum_comparisonStep_iff`
also assumes `hedge`, excluding zeros on both strip edges for every
specified character. Neither statement directly evaluates $D_R$.

## First remaining obligation

The centered-source transfer at a fixed compact cutoff now has
termwise convergence, a uniform nuclear tail, and a trace-norm rate.
For the actual comparison the two projected pairings and the smooth
gate correction are identified in the [signed trace difference](#first-obstruction-for-the-global-input-projection).
The finite head of the pre-cutoff Euler family's global diagonal
converges in a core basis. Uniform bounds on the separate localized
rows fail on a nested exhaustive sequence. The remaining estimate
must use the actual paired diagonal tail or the signed scalar sum.
A fixed rank-one observation also rules out direct weak operator
convergence while the global right projection is kept.
The [scalar Mellin representation](#scalar-mellin-representation-of-the-projected-traces)
gives an exact expression for the signed integral. For a nonzero
amplitude, the prime-block estimate excludes an integrable majorant
uniform over cofinal finite prime sets on the fixed contour.
The [holomorphic quotient](#removing-zeta-zeros-from-the-global-amplitude)
removes the zeta-zero singularities with their full multiplicities.
The [weighted counting identity](#shifted-traces-and-a-weighted-count-of-integers)
then leaves a signed tail over $u>U_E$ after an explicit vanishing
contribution below $U_E$.
The [recovered Fourier profiles](#recovering-the-low-frequencies-of-the-actual-global-columns)
show that this tail depends on the actual projected columns near
additive frequency zero. A constant term cancels in the row formula.
The [narrower-level orthogonality](#narrower-level-orthogonality-and-the-projected-mellin-transform)
excludes real exponential terms in the specified finite decomposition.
For simple reflected zeros, the
[exact support theorem](#exact-support-of-the-closed-global-pw-levels)
reduces vanishing of the entire logarithmic coefficient to the
energy of the probe in $V_4\ominus V_{1/4}$. The
[positive energy certificate](#a-certified-positive-projection-energy)
shows that the first tested simple reflected point retains
logarithmic monodromy. The [localized logarithmic branch](S_LOCAL_REFLECTED_BRANCH.md)
has first-order coefficient, and its signed contribution together
with its conjugate is unbounded along a subsequence in prime-size
order, with logarithmic rate $|1-s_0|^{-1}$ on the scale
$X^{1/4}/\log X$. A distinct actual reflected branch in the
remainder has a strictly smaller rate but prevents the stronger
weighted integrability needed for a conditional divergence argument.
To prove convergence, the tail after both pairs must cancel the
first pair's contribution. The
[numerator deformation](S_LOCAL_SPECTRAL_REMAINDER.md#retain-only-singularities-of-the-actual-numerator)
makes the required cancellation a signed sum over intervals where
a reflected point obstructs holomorphic continuation of the actual
numerator. This exceptional sum remains open.

At two places the literal orbit sum equals the ambient trace for the
compact-log control. The local projected kernel has its own indentation
lift and its exact correction to that ambient trace. The two mask
errors have a nonzero combined core limit under outside-$S$ exhaustion.
The actual global projected rows now have an explicit transport on
centered source profiles. Outside-\(S\) input strata leave the
normalized global diagonal unchanged for the lift above. The fixed
trace columns give $D_R$. The remaining comparison needs a proof
relating the compact traces to the manuscript's limiting diagonal,
including the choice of local projection. Upper-only trace-norm convergence and the
joint cutoff limit are separate obligations.
[Global diagonal and projected rows](#the-global-diagonal-on-p-520)

An exact real-place reduction keeps the fixed test and can be used to
study the correction without changing the Galerkin basis. In the radius
chart let $U_v f(r)=e^{-v/2}f(e^{-v}r)$ and
$G_m(v)=\operatorname{Tr}(Q M_m U_v K_q Q)$. The real-place Fourier
expansion remains trace-norm summable with two derivatives in $v$ on
compact $v$-intervals. In that expansion all such derivatives hit the
smooth factor $e^{-v/2}\kappa(e^{-v}r\pm s)$, with $r$ in bounded
spatial support. The required mixed derivatives in $r$ still have
Schwartz bounds in $s$. Consequently $G_m$ is $C^2$ and the trace
interchanges with the integral against the compactly supported $k$.
Integrating by parts twice gives
$$
\operatorname{Tr}(QB_\infty Q)=
\int h(v)\left[G_m''(v)-\tfrac14G_m(v)\right],dv .
$$
The remaining scalar estimate is therefore a signed bound on this
weighted integral. The factorization specifies where the two vanishing
Mellin moments enter the test and leaves the complementary trace to be
estimated.

## Checks for this comparison

At the earlier phase checkpoint the local Python baseline passed 51
regression tests and matched all ten saved numerical cases. The MICA
package check closed its contract at that checkpoint. The current
Windows replays with Python 3.10.22 and 3.14.10 each passed 52 tests,
matched all ten saved numerical cases, and produced the same bytes
for the two-place insertion receipt.
Four pairs of Windows and Colab receipts, covering 17 existing Lean
declarations, match after normalizing the host banner. Each pair binds
the current proof source and Mathlib lock. The balanced unfolded
enclosure also matched its pinned hash.

The subsequent two-place comparison checked 165 shell and orbit
index pairs with the exact character integrator in
[`s_local_dyadic_shell_check.py`](../../tools/s_local_dyadic_shell_check.py).
These finite checks cover the signed unit average and the factor $1/4$.
The exact-rational insertion replay covers 320 dyadic-fold, 1,600
finite-sieve and 320 observed-column cases. Run it from the repository
root and compare its stdout byte for byte with the saved receipt.
[Replay script](../../tools/s_local_odd_dilations.py) ·
[Receipt](s-local-odd-dilations-replay.json)

```sh
python -E -S tools/s_local_odd_dilations.py > odd-dilations.json
git diff --no-index docs/masullo/s-local-odd-dilations-replay.json odd-dilations.json
```

The CI model verifier now includes the four active geometric-test,
cutoff-schedule, quotient-core and trace-split modules and checks their
axiom reports against the saved Windows and Colab receipts.
The projected-row, summability and lifted-diagonal arguments above
are analytic.

The [Lean certificate](../../tests/lean/E2ASLocalFactorizationObstruction.lean)
replayed on Windows with Lean 4.33.1 at commit
`819816b2e0a3bf405af45ae5c7af2491d8f5bee6` (exit 0, empty stderr).
It checks the rational multiplier at the second derivative and the
logical range obstruction given a nonzero output derivative and a
vanishing range hypothesis. The first declaration reports
`propext`, `Classical.choice`, and `Quot.sound`. The second reports
no axioms. The Fourier differentiation and source-space identification
are analytic. The source SHA-256 is
`59e0baaf51a8dcfe0e0f4e7bd298cf12bd9b429af4accca28341d9b14ca07f4d`.
Replay from the repository root with the pinned binary:

```sh
lean -j 1 tests/lean/E2ASLocalFactorizationObstruction.lean
```

The December 11 Windows TraceSplit replay recovered after cache
repair and matched the corresponding Colab run. The Colab replay also
covered the geometric test, cutoff schedule and quotient core.
[TraceSplit replay](S_LOCAL_TRACE_SPLIT.md#lean-declarations)

On December 13, all 17 archived axiom lines for these four
modules matched across Windows and Colab, and both sets of saved
receipts matched the current sources and Mathlib lock. The new
Windows attempt through the CI driver timed out during its baseline
Landau compilation after 240 seconds. A separate one-thread replay
of the four modules timed out at the geometric test after 240 seconds.
The fresh workflow replay remains unverified. These Lean 4.33.1
timeouts are separate from the full upstream Lean 4.36.0 replay
recorded in the [projected-kernel section](#projected-kernel-at-the-real-place).
