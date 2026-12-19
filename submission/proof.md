# Euler observations far from the vorticity

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal contributions / 19 December 2026 / Proposed question and partial results

In the unit disk $D$ consider unforced incompressible 2D Euler with no normal velocity at the wall. With initial scalar curl $f$ the velocity is $\nabla^\perp\Delta_D^{-1}\omega$ for the Dirichlet inverse, $\nabla^\perp=(-\partial_2,\partial_1)$. Let $X$ be the bounded-vorticity flow and set
$$
 P_n(f;x)=\frac{\partial_t^n X(0,x)}{n!},\quad X(0,x)=x,\qquad
 L_n=1+\lceil\log_2 n\rceil\qquad(n\ge1).
$$
Take real continuous $f$ on the closed disk with
$$
 \begin{gathered}
 \operatorname{supp}f\subseteq\{|y|\le1/4\},\qquad \int_D f=0,\\
 \|f\|_*=\|f\|_\infty+\sup_{y\ne z}
       (1+\log(2/|y-z|))|f(y)-f(z)|\le1 .
 \end{gathered}
$$
Use Euclidean distances and natural logarithms unless marked. Fix the closed observation annulus
$$
                         E=\{1/2\le |x|\le 3/4\}.
$$
**Question.** Is there a single such $f$ with
$$
          \liminf_{n\to\infty}\ \min_{x\in E}
             |P_n(f;x)|^{1/n}/L_n>0\ ?                       \tag{1}
$$
The order comes before the minimizing label. There is to be one constant and one threshold for the entire two-dimensional annulus.

# What we can prove

Write $R_n(x)=|P_n(f;x)|^{1/n}/L_n$. We give a partial result for (1).

**Theorem.** Fix any nonempty compact $K\subset E$ of upper box dimension less than two. There is one admissible $f$ such that
$$
 \begin{aligned}
 &\liminf_{n\to\infty}\ \min_{x\in E}
                    \max(R_n(x),R_{n+1}(x))>0,\\
 &\dim_{\rm H}\{x\in E:\liminf_{n\to\infty}R_n(x)=0\}\le0,\\
 &\liminf_{n\to\infty}\ \min_{x\in K}R_n(x)>0 .
 \end{aligned}                                                  \tag{2}
$$
All labels in $E$ consequently have zero time Taylor radius at zero. The initial curl can be supported in an arbitrarily small prescribed disk about the origin.

The first assertion allows one missed order. The second gives a point-dependent lower constant and starting order except on a set of dimension zero. The third includes any specified finite set of observing circles, but not a full annulus. None gives (1).

### How a signal gets out

Our [solution submitted for PC-90390](https://github.com/OpenRSI-Foundation/physics-commons/issues/3433) used a first variation at a particle deep inside a collection of strain shells. The observer here is far outside. A high angular mode alone has exponentially weak linear coupling to this observer. Instead use two probes close together. Their singular mutual velocities cancel in sum. The next spatial moment retains an extreme angular frequency. The disk image weakens this response but cannot cancel it in $E$.

# Input estimates on the disk

We use the following results **with their written proofs** from [our all-order paper, pp. 3–4, 14–20](https://github.com/DelicateNorman/euler-every-order/blob/2c5261018e19a2938a0ff54c327031ea18e2f0c5/proof.pdf). They do not require the lower construction of that paper.

- For continuous curls the jets exist, are the limits in the uniform norm of jets of smooth uniform approximants, and are homogeneous polynomials of degree $n$ on finite-dimensional spans. At smooth data they may be computed by formal expansion of the smooth evolution.
- For each fixed norm bound $B$, if $\|f\|_*,\|g\|_*\le B$, then
$$
 \begin{aligned}
 \|P_n(f)\|_\infty&\le(C_B L_n)^n,\\
 \|P_n(f)-P_n(g)\|_\infty&\le (C_B L_n)^n\|f-g\|_8 .
 \end{aligned}                                                  \tag{3}
$$
Here and below the supremum in a jet estimate is over labels. Indeed the modulus in that proof is $\Omega(r)=1/(1+\log(2/r))$ and the sums $1+\sum_{j=1}^n\Omega(e^{-j})$ are comparable to $L_n$. Normalization of area in the norm is immaterial.

We will also apply (3) to derivatives in the data. For example for directions of norm at most one, the same right sides with a larger $C_B$ hold for first and second parameter derivatives, with the **same directions** on both sides in the difference estimate. Interpolate in each parameter on $[-1,1]$: the sum of the absolute monomial coefficients of the cardinal polynomials at $n+1$ equally spaced nodes is at most $(2e)^n$ in total. The numerators cost $2^n$ each and denominator $j$ has modulus $(2/n)^n j!(n-j)!$. Only a bounded number of parameters is needed at a time.

# Lipschitz control in the annulus

For $f$ supported in the central quarter disk, under the same fixed norm bound,
$$
           \operatorname{Lip}_E(P_n(f))\le(C_B L_n)^n.          \tag{4}
$$
For vectors use $v^\pm=v_1\pm i v_2$. With ordinary area the velocity kernel has minus component
$$
 K^-(q,y)=\frac{-i}{2\pi}\left(
 \frac1{q^+-y^+}+\frac{y^-}{1-q^+ y^-}\right),                 \tag{5}
$$
from the Dirichlet Green function. Use the conjugate formula for plus, and both rational formulas under complex continuation. In kernels we use $K$ independently of the compact set on p. 2.

First take smooth curls, allowing support up to radius $1/3$. On the support replace the trajectories by their degree-$n$ Taylor polynomials $Z(t,y)$. On $|t|\le c_B/L_n$ these stay within an arbitrarily small fixed distance of their labels by (3), with $c_B$ sufficiently small. Solve
$$
             Q_t=\int K(Q,Z(t,y)) f(y)\,dy,\qquad Q(0)=x
$$
for complex $x$ near an annulus point. All kernel gaps stay bounded below on a fixed small complex neighborhood. The right side and its $Q$ derivative are bounded. Picard iteration gives a bounded holomorphic solution throughout this time disk, decreasing $c_B$ if necessary. By transport and area preservation this gives the correct jets through order $n$ for real labels. Cauchy estimates in both variables give (4) locally. For labels farther apart use (3).

Pass to continuous data by convolving the zero extension. Such approximants keep the modulus bound up to a fixed factor: across the wall use a point of zero value on the segment and monotonicity of the modulus. Use uniform convergence of the jets. This argument approximates only the finite jets and presumes no positive time radius for the actual trajectories.

# Background and probe regions

For now let $F$ be a smooth real curl supported in $R\le |b|\le1/4$, with
$$
 R=e^{-J},\quad \|F\|_\infty\le C_0,\quad
                   \|\nabla F\|_\infty\le C_0/R
$$
for large $J$. Write $u_0$ for its initial velocity and
$$
          \beta=\partial_{\bar z} u_0^+(0),\quad
          \partial_{\bar z}=(\partial_1+i\partial_2)/2.
$$
We will vary the data inside $|b|<R/32$. We need mixed coefficients for two disjoint smooth probe supports. They will be integrated against a kernel depending on **two** probe points.

Use a smooth cutoff $\chi$, supported in $R/2\le|b|\le7/8$, identically one on $R\le |b|\le 3/4$, with derivatives of order $j\le2$ bounded by $C_j R^{-j}$. Work with displacements $Y$ supported in the same closed shell, of small norm in $C^{1,1/2}(\mathbb R^2)$, and $Z(b)=b+Y(b)$. For real $Y$ this is a diffeomorphism. Introduce
$$
 \begin{aligned}
 \Phi(Y)(b)&=\chi(b)\int K(Z(b),Z(l))F(l)\,dl,\\
 \mathcal K(Y,q)(b)&=\chi(b)K(Z(b),q),\\
 U(Y,q)&=\int K(q,Z(l))F(l)\,dl.
 \end{aligned}
$$
The maps with $\chi$ are set to zero off its support. The modified equations need to agree with Euler only at labels of the background, the probes and the observers. The cutoff is in **label** space. No incompressibility property is needed for its arbitrary extension.

# A pulled-back Cauchy integral

We justify analytic dependence of $\Phi$ with norm at most $C R^{-3}$ on a fixed small complex ball of displacements. The wall term of (5) is regular, by a uniformly convergent expansion near the identity. For the direct term first take real $Y$. With $z=b^+$ put $w=Z^+$ and
$$
 G(b)=\frac1\pi\int\frac{F(l)}{w(b)-w(l)}\,dl .
$$
This is a Cauchy transform evaluated at $w$, of the pushed density $F/\det DZ$ in image coordinates. Hence the complex chain rule gives
$$
 G_{\bar z}=\frac{w_{\bar z}}{w_z}G_z+\frac F{w_z}.
$$
Indeed the coefficient of the image $\bar w$ derivative after elimination is $(|w_z|^2-|w_{\bar z}|^2)/w_z$. This cancels the density Jacobian.

Let $\mathcal C$ denote convolution with $1/(\pi z)$. For inputs supported in the unit disk it maps $C^{0,1/2}$ boundedly into $C^{1,1/2}$ on the plane. This also follows by writing it as a first derivative of the logarithmic potential and using interior Schauder estimates on a larger disk, then the separated kernel outside. It inverts $\partial_{\bar z}$ with decay at infinity. Therefore
$$
       G=\mathcal C\left((w_{\bar z}/w_z)G_z+F/w_z\right)
$$
by decay and uniqueness. The linear term is a contraction for small displacements, now allowing complex $Y$. Its Neumann series gives an analytic extension of norm at most $C\|F\|_{C^{0,1/2}}\le C/R$. Exchange plus and minus for the other component. Multiplication by $\chi$ costs at most $C/R^2$. All these estimates are independent of the number of components of the background support.

# Separated motion and point forcing

For $|q|<R/4$ the maps $U,\mathcal K$ are holomorphic and bounded by $C R^{-6}$ in their respective norms on a fixed small complex ball of $Y$. Indeed $Y$ vanishes near zero, so $|Y(b)|\le\epsilon |b|$ with $\epsilon$ small. Both direct gaps are at least $cR$ on the required supports, also for complex $q$ ($|q^\pm|\le\sqrt2 |q|$). Differentiating the kernel up to twice in its spatial argument costs at most $C R^{-3}$ including the kernel itself. This suffices for the $C^{1,1/2}$ composition bound before multiplication by $\chi$. Cauchy estimates on smaller balls charge $C/R$ per $q$ derivative, a constant per $Y$ derivative of fixed order.

On $|t|\le T=cR^{10}$ solve
$$
     Y'=\Phi(Y),\qquad Q_y'=U(Y,Q_y),\qquad Y(0)=0,\quad Q_y(0)=y
$$
for $|y|<R/8$. The bounds on pp. 6–7 give holomorphy by Picard iteration: displacements cost at most $C T R^{-6}$, and the contraction factor is at most $C T R^{-7}$. We can work on a slightly larger time disk also. In particular $D_y Q_y=I+O(R^3)$ on $|y|\le R/16$, by Cauchy.

For the first variation of the outer displacement per unit of added initial curl at $y$, use
$$
                 B_y'=D\Phi(Y)B_y+\mathcal K(Y,Q_y).
$$
All variations have zero initial value. This kernel is holomorphic including at $y=0$, with norm at most $C$. We use point notation to describe the kernels of derivatives on smooth data; no Euler solution with point vortices is invoked.

# Two disjoint tests

For distinct inner labels $a,b$ the variation of $Q_b$ due to $a$ is
$$
 W_{b|a}'=D_q U(Y,Q_b)W_{b|a}+D_YU(Y,Q_b)B_a+K(Q_b,Q_a).
                                                               \tag{6}
$$
Also use the equation with $a,b$ interchanged. The mixed outer displacement $V_{a,b}$ solves
$$
 \begin{aligned}
 V_{a,b}'={}& D\Phi(Y)V_{a,b}
             +D^2\Phi(Y)[B_a,B_b]\\
       &+D_Y\mathcal K(Y,Q_a)B_b+D_Y\mathcal K(Y,Q_b)B_a\\
       &+D_q\mathcal K(Y,Q_a)W_{a|b}+D_q\mathcal K(Y,Q_b)W_{b|a}.
 \end{aligned}                                                    \tag{7}
$$
All terms are evaluated at background time $t$. Primes denote time derivatives.

For smooth tests $h_1,h_2$ on disjoint compact inner supports, the outer jet derivatives at $x\in E$ are
$$
 \begin{aligned}
 DP_n(F;x)[h_1]&=\int[t^n]B_a(x)\,h_1(a)\,da,\\
 D^2P_n(F;x)[h_1,h_2]
  &=\iint[t^n]V_{a,b}(x)\,h_1(a)h_2(b)\,da\,db .
 \end{aligned}                                                    \tag{8}
$$
There is no factor two on the right: we extract the coefficient of the product of two distinct parameters. This is a formula for the active variation, including transport of the background. The next page justifies it without needing any estimates for the nonlinear self-interaction of a concentrated test.

# Why these are the jet kernels

For fixed smooth data $F+\lambda h_1+\mu h_2$, use the real Euler solution. Extend its displacements on the background and on $E$ by solving for each outer label the path equation with the true velocity multiplied by $\chi$ at that label. This agrees with the actual paths where $\chi=1$ and is stationary outside its support. Its jets have polynomial dependence on the parameters, by time differentiation of smooth Euler and of the path equation at time zero. The same is true for the true paths $q_y$ on the probes.

Area preservation of the true flow and transport give the following equation for that extended displacement $Y_*$:
$$
 Y_*'=\Phi(Y_*)+\int\mathcal K(Y_*,q_y)
                          (\lambda h_1+\mu h_2)(y)\,dy .
$$
Only true paths on the vorticity supports are used inside the integrals. At zero parameters the outer and inner jets therefore equal the background coefficients on p. 7. At first order the equation immediately gives the integrated $B$ kernel.

In the term multiplied by $\mu h_2$ we need the path on its support varied only in $\lambda$ at $\mu=0$. For $b$ in that support the equation at $\mu=0$ is
$$
 q_b'=U(Y_*,q_b)+\lambda\int K(q_b,q_a)h_1(a)\,da .
$$
The supports are disjoint; all mutual denominators have a positive gap for a small real time interval at fixed tests. Thus the needed variation gives precisely (6) integrated in $a$. Reverse the roles for the other term. Equating coefficients in the outer equation yields (7)–(8). These operations can all be done at finite Taylor order by polynomiality and the analytic maps already established. In particular no differentiation of a point vortex at itself or analyticity of the perturbed smooth data is required.

# Removing the pole of the mixed response

Set $a=0,\ b=r e$, where $e=e_\theta=(\cos\theta,\sin\theta)$ and $0<r<R/64$. Continue $r$ to a complex variable. Let
$$
                   W=rW_{b|a},\qquad S=W_{a|b}+W_{b|a}.
$$
On $|r|<R/64$ the quotients $(Q_b^\pm-Q_a^\pm)/r$ are holomorphic and within $1/2$ of $e^{\pm i\theta}$ by p. 7. Thus (6) for $W$ is regular there. In the equation for $S$ the two direct kernel singularities cancel **exactly** by antisymmetry. The singular variation terms combine as
$$
 A_a S+\frac{A_b-A_a}{r}W,\qquad
                 A_y=D_qU(Y,Q_y).
$$
The quotient extends by differentiation in the initial label. Likewise the last line of (7) becomes
$$
 D_q\mathcal K(Y,Q_a)S+
 \frac{D_q\mathcal K(Y,Q_b)-D_q\mathcal K(Y,Q_a)}r W .         \tag{9}
$$
Consequently $V_{0,re}$ is holomorphic including at $r=0$ with norm at most $C$ for $|t|\le T$. Indeed all coefficient norms and forcing terms in the successive linear equations for $W,S,V$ cost at most $C R^{-8}$ when previous unknowns are bounded, by pp. 6–7. Integrate over time $T=cR^{10}$.

We will first extrapolate the inner point to zero with the other point fixed. For real $b\ne0$, $|b|<R/64$, the same formulas before pole removal give holomorphy in $|a|<|b|/8$ with $\|V_{a,b}\|\le C/|b|$: the mutual gaps are at least $c|b|$ there.

# Extreme angular frequency

Write $Q=Q_0$, $M=D_y Q_y|_{y=0}$. At $r=0$,
$$
     W'=A_0 W+\mathcal D,\qquad
      \mathcal D^-=\frac{-i}{2\pi}\frac1{(M e)^+}.
$$
Indeed the regular terms of (6) vanish after multiplication by $r$. Write $(M e)^+=a_0(t)e^{i\theta}+b_0(t)e^{-i\theta}$, where $a_0(0)=1$, $b_0(0)=0$, $b_0'(0)=\beta$. The reciprocal expands in
$$
        (-b_0)^j a_0^{-j-1}e^{-i(2j+1)\theta},\qquad j\ge0 .
$$
Hence for $l\ge1$ the frequencies of $[t^l]W$ have modulus at most $2l-1$. The minus component has just the following term at the two extremes:
$$
           \frac{-i}{2\pi l}(-\beta)^{l-1} e^{-i(2l-1)\theta}.
$$
The plus component has its conjugate. Indeed $A_0 W$ at time order $l-1$ has strictly lower frequencies since $W(0)=0$.

In the equation for $S$ the regular forcing at $r=0$ has no angular dependence. The coefficient of $W$ is linear in $e$, and the coefficient of $S$ is independent of $e$. Thus $[t^l]S$ has frequencies at most $2(l-1)$ in modulus, by induction including $l=1$. In (7)–(9) only the quotient times $W$ can therefore reach modulus $2n-2$ at time order $n-1$. The term $D\Phi(Y)V$ transfers lower time orders without changing their frequencies. In particular $[t^n]V_{0,re}|_{r=0}$ has no frequencies beyond $2n-2$.

# Transfer to a remote observer

Take $n\ge2$, $l=2n-2$, $H=(-\beta)^{n-2}$ and $z=x^+$ for $x\in E$. At frequency modulus $l$, the contributing factor in (9) is its value at time zero, $D_y^2 K(x,0)[e,\,\cdot\,]$. The cutoff equals one. By (5) the minus component is
$$
       \frac{-i}\pi\big(z^{-3}e^+ W^+ + z e^- W^-\big).
$$
Use p. 11 at order $n-1$ and divide by $n$ for time integration. Thus at $r=0$ the extreme terms of $[t^n]V^-_{0,re}(x)$ are exactly
$$
 \frac{ z^{-3}\overline H e^{il\theta}-zH e^{-il\theta}}
      {2\pi^2 n(n-1)} .                                        \tag{10}
$$
This holds even with nonzero center velocity. It uses $M(0)=I$, not that $M(t)$ remains near the identity on the time scale of the desired coefficients.

Integrate against $u\cos(l\theta)+v\sin(l\theta)$ with measure $d\theta/(2\pi)$ and set $\xi=u+iv$. The minus component of the real vector obtained is
$$
        \frac{z^{-3}\overline H\,\xi-z H\,\bar\xi}
                  {4\pi^2 n(n-1)}.                             \tag{11}
$$
Its modulus is at least
$$
      \frac{(|z|^{-3}-|z|)|\beta|^{n-2}}{4\pi^2 n(n-1)}|\xi|.
$$
The bracket has positive minimum on $E$. Thus these two real directions control both components. On the wall the argument would lose one direction. A test at any frequency **above** $l$ gives zero at this collision limit.

# Packet scales

Fix an integer $P$ with $2\le P\le J$; later it will be the last order of a block. Use radii
$$
            r_c=e^{-20J},\qquad d=e^{-60J},\qquad
            b_*=e^{-120J}.
$$
Let $\psi$ be smooth, nonnegative of integral one and compactly supported in $(1,2)$. Denote by $\nu_\rho$ the probability density for $y=\rho s e_\theta$, with law $\psi(s)\,ds\,d\theta/(2\pi)$. Write $\nu_\rho^l[\xi]$ for its signed version multiplied by $u\cos l\theta+v\sin l\theta$.

For $u_j=1+j/P$ ($0\le j\le P$), let $w_j$ be the Lagrange weights evaluating at zero. Then $\sum w_j=1$ and
$$
         \sum |w_j|\le\sum_j\frac{(2P)^P}{j!(P-j)!}\le(4e)^P.
$$
Put
$$
     E_\rho=\sum_j w_j\nu_{\rho u_j},\qquad
     E_\rho^l[\xi]=\sum_j w_j\nu_{\rho u_j}^l[\xi].
$$
These integrate any polynomial of degree $\le P$ in the common radius by evaluation at radius zero **before** angular integration. This applies also to kernels with directional limits at zero.

The fixed and variable directions are
$$
 h_0=e^{-400J}(E_{b_*}-\nu_{r_c}),\qquad
 h_n[\xi]=e^{-200J} E_d^{2n-2}[\xi]\quad(2\le n\le P).
$$
All have zero integral; $h_0$ and each $h_n$ are disjointly supported. Different $h_n$ need not be disjoint. The outer correction at $r_c$ makes the mean zero without changing the collision signal to leading order.

# Extrapolation through the two scales

The densities $\nu_\rho^l[\xi]$ have $C^1$ norms at most $C(1+l)|\xi|\rho^{-3}$ for $\rho<1$, by the polar area formula. Thus for large $J$ the sum of the $C^1$ norms of $h_0$ and all $h_n[\xi_n]$ for $|\xi_n|\le2$ is at most $e^{-10J}$. Indeed the largest exponents before interpolation weights are $-400+360=-40$ and $-200+180=-20$ in units of $J$. The polynomial factors and $(4e)^P$ fit in the margin. This controls the modulus norm too.

For $2\le m,n\le P$ define $T_{m,n}(x)$ as the real map obtained by projecting the collision kernel at time order $m$ onto angular frequency $2n-2$ as on p. 12. Thus $T_{n,n}$ is (11), and $T_{m,n}=0$ if $m<n$. Uniformly on $E$ in real operator norm we claim
$$
 \begin{aligned}
 \|DP_m(F)[h_n]\|_\infty &\le e^{-10JP},\\
 \|D^2P_m(F)[h_0,h_n]-e^{-600J}T_{m,n}\|_\infty
                                   &\le e^{-10JP}.
 \end{aligned}                                           \tag{12}
$$
Only sufficiently large $J,P$ are needed. For clarity, the entire jets here are Taylor coefficients divided by the factorial, as on p. 1.

To see the first estimate use holomorphy of $B_y$ in the inner label with bound $C T^{-m}$ on its time coefficient, $T=cR^{10}$. Expand at zero in the common radial parameter of $E_d^{2n-2}$ through degree $P$. The constant vanishes against the angular mode. All other polynomial terms cancel by interpolation. We give quantitative remainder bounds for both estimates next.

# Remainders and the mean correction

For either estimate use Cauchy's inequality on a radius circle within the stated holomorphy disk. A Taylor tail after degree $P$ costs at most twice the supremum times the ratio of the evaluation radius to the circle radius raised to $P+1$, if this ratio is below $1/2$. All the evaluations use at most four times the indicated packet scale. The three needed ratios, up to fixed factors, are
$$
             d/R=e^{-59J},\qquad b_*/d=e^{-60J},\qquad
                         d/r_c=e^{-40J}.
$$

In the central part of the mixed derivative, first integrate $a$ against $E_{b_*}$ with real $d\le |b|\le4d$. On $|a|\le d/16$ the time coefficient of the kernel costs $C T^{-m}/d$ by p. 10. Thus up to a Taylor tail we get the value at $a=0$. Next extrapolate $b$ radially by the holomorphic extension of $V_{0,re}$, bounded by $C$ before time extraction. This gives exactly the collision projection in (12) plus another tail.

For the correction at $r_c$, fix $a$ in its support, and now extrapolate $b$ to zero. The time coefficient on $|b|\le r_c/16$ is bounded by $C T^{-m}/r_c$ by symmetry. Its constant term is independent of angle, so only the tail survives.

Even ignoring the small masses, each error in these arguments including that for $B$ is bounded by
$$
   C(4e)^{2P}\,T^{-m} e^{120J}
                            (C e^{-40J})^{P+1}.
$$
Since $m\le P$ and $T^{-1}=c^{-1}e^{10J}$, the sum is below $e^{-10JP}$ for large $P,J$. This also shows why the zero-integral correction cannot remove the leading interaction.

# A field at all scales

Set $\Lambda=2^{24}$. Choose a large even integer $\tau\ge\Lambda$. For $k=0,1,\ldots$ put
$$
       N_k=\Lambda^k,\qquad J_k=\tau N_k .
$$
Use $J=J_k$, $P=N_{k+1}$ and handle $N_k\le n\le P$ at stage $k$. The last order is also the first of the next stage. About zero put the main shells
$$
     \sum_{j=J/2}^{J}\frac{\phi(e^j s)\cos(2\theta)}
                                   {1+\log 2+j}
$$
in polar coordinates $(s,\theta)$, for fixed smooth nonnegative $\phi$ supported compactly in $(1,2)$ and nonzero. Add, starting at a sufficiently late stage,
$$
           \alpha h_0+\epsilon\sum_{n=N_k}^P h_n[\xi_{k,n}],
 \quad \alpha=e^{-5000J},\quad\epsilon=e^{-12000J},            \tag{13}
$$
where the two real coordinates of each $\xi_{k,n}$ lie in $[-1,1]$.

All generations are disjoint since $2e^{-J_{k+1}/2}<b_*$. Within one generation the main shells are disjoint by $2/e<1$ and separated from the combined packet. All supports are inside the central quarter disk, and can be made arbitrarily small in radius. Every term has zero integral.

There is a bound $B$ independent of $\tau$ and all choices on the modulus norm of the full field and partial sums. At scale $\rho=e^{-j}$ the shell sup and gradient cost $C\Omega(\rho)$ and $C\Omega(\rho)/\rho$ with $\Omega$ as on p. 3. Combine by $\Omega(\rho)\min(1,s/\rho)\le\Omega(s)$. Use p. 14 for a whole packet. Only two pieces can contribute to any difference. The series converges uniformly.

# The accumulating strain

Let $F$ at stage $k$ contain all main shells through this stage and the chosen packets at earlier stages only. It satisfies p. 5 with a common $C_0$: in particular $120J_{k-1}<J$, and old packets have the gradient bound on p. 14. The direct contribution to $\beta$ of the main shells of stage $i\le k$ is
$$
      -\frac i2\int_1^2\phi(s)\,\frac{ds}s
             \sum_{j=J_i/2}^{J_i}\frac1{1+\log2+j}.
$$
Indeed differentiating the conjugate of (5) gives angular factor $-i e^{2i\theta}/(2\pi s^2)$. Each sum is bounded below by a positive constant. The packets give no direct contribution: the radial terms and all harmonics above two integrate to zero. Start them only when $N_i\ge3$. The entire wall term is bounded by the uniform sup bound and (5).

Thus for all sufficiently late stages and all $N_k\le n\le P$,
$$
              |\beta|\ge c_0 L_n
$$
with $c_0>0$ independent of $\tau$, since $L_n\le1+24(k+1)$. From (11), after normalization by $L_n^n$, the map $T_{n,n}$ has smallest singular value at least $c_1^n$ for a fixed $0<c_1<1$. The factors $n(n-1)$ and $L_n^2$ cost at most a fixed exponential.

Fix $\tau$ large enough that $c_1^n\ge e^{-J}$ and all fixed exponential factors $C^m$ used below from (3)–(4), including fixed-order interpolation costs, are at most $e^J$ for $m\le P$. This is possible because $P=\Lambda J/\tau$. Use one fixed norm bound enlarged by a constant to accommodate variations. Then fix the starting stage.

# Sensitivities with all other choices frozen

Let $g$ be the full, as yet unnormalized field, and let
$$
           Z_m(x)=P_m(g;x)/L_m^m .
$$
At one stage keep $N_k\le m,n\le P$. Write $A_{mn}$ for the real two by two matrix $DP_m(g;x)[h_n]/L_m^m$. The derivative of $Z_m$ in $\xi_{k,n}$ is $\epsilon A_{mn}$. Uniformly on the parameter cube and $E$,
$$
  \left\| A_{mn}
    -\alpha e^{-600J}\frac{T_{m,n}(x)}{L_m^m}\right\|
                \le e^{-9990J},\qquad
                \|A_{mn}\|\le e^{-4990J}.                    \tag{14}
$$

Indeed all future generations lie in a disk of radius $2e^{-J_{k+1}/2}$. Their combined $L^8$ norm is at most $C e^{-\Lambda J/8}$ by area and the uniform sup bound. Use (3) for the derivative difference, costing a factor at most $e^J$ after normalization. This treats the future even if it is already fixed. Removing this stage's variable packet costs at most $C\epsilon e^J$ by p. 14 and (3).

Expand the remaining derivative at $F+\alpha h_0$ around $F$. Each scalar polynomial coefficient after normalization costs at most $e^J$ by p. 3 and the choice of $\tau$. The terms of degree at least two therefore cost at most $2\alpha^2 e^J$. The constant and linear terms are covered by (12); $P$ grows without bound. Their combined size is also bounded by $C e^{-10JP}+C\alpha e^J$. These estimates imply (14) for large stages.

This is a derivative estimate over the **whole** parameter cube. A fixed additive error bound for the jets would be inadequate for arbitrarily small thresholds.

# A lower Lipschitz estimate in the controls

Fix $x\in E$. With all other choices frozen, consider either
$$
 \xi_{k,n}\mapsto Z_n(x),\qquad
 (\xi_{k,n},\xi_{k,n+1})\mapsto(Z_n(x),Z_{n+1}(x))
$$
for $N_k\le n<P$. Both maps have, uniformly in $x$ and in the frozen data, the property
$$
                 |F_*(u)-F_*(v)|\ge e^{-19000J}|u-v|.         \tag{15}
$$

To prove this, average the Jacobian along the straight segment between the two parameter vectors. Before multiplying by $\epsilon$, the single matrix in (14) for $m=n$ is within $e^{-9990J}$ of a **fixed** matrix with smallest singular value at least $e^{-5601J}$ by p. 17. This leading matrix depends on earlier stages, but not on parameters on the segment. Hence the average has smallest singular value at least $e^{-5602J}$. This proves the single-order claim.

For the paired map the two diagonal blocks of the average have this same bound. The lower left has norm at most $e^{-4990J}$. The upper right has norm at most $e^{-9990J}$, since $T_{n,n+1}=0$. On replacing the latter block by zero, the inverse has norm at most
$$
           2e^{5602J}+e^{(2\cdot5602-4990)J}< e^{6300J}
$$
by the triangular inverse formula. Restoring the upper right block changes the smallest singular value by at most $e^{-9990J}$. Multiply by $\epsilon=e^{-12000J}$ to obtain (15). Merely integrating a pointwise lower bound for the norm of the derivative, without the fixed diagonal blocks, would not justify this step.

# Probability at a fixed point

Choose the real coordinates of all controls independently with uniform distribution on $[-1,1]$. For each fixed order the field is continuous in the product topology with values in the uniform norm, by uniform tail convergence. The jets are jointly continuous in the controls and the observation point by (3)–(4). All the finite net tests below are measurable.

Put $b_0=19000$. For any $x\in E$, $N_k\le n<P$, $r>0$ and all late stages,
$$
 \begin{aligned}
 \Pr\{|Z_n(x)|\le r\}&\le C e^{2 b_0J}r^2,\\
 \Pr\{\max(|Z_n(x)|,|Z_{n+1}(x)|)\le r\}
                           &\le C e^{4 b_0J}r^4 .
 \end{aligned}                                      \tag{16}
$$
Indeed freeze all but the two or four controls in (15). In that coordinate cube the bad set has diameter at most $2\sqrt2 e^{b_0J} r$ and thus lies in a box with each side at most this length. Use product measure and integrate over the frozen choices. No independence of final jet values has been assumed.

By (4) each $Z_m$ in the block is Lipschitz with constant at most $e^J$ on $E$. For any fixed $H>0$ use
$$
         r=e^{-HJ},\qquad \delta=e^{-(H+2)J}.
$$
If one of the two events on the left occurs anywhere on a set, it occurs with radius $2r$ at some point of any $\delta$-net in that set. The simultaneous constants here are essential: the minimizing particle is allowed to change at each order.

# Two orders, or fewer observers

Cover $E$ by a $\delta$-net with points in $E$ of cardinality at most $C\delta^{-2}$. By (16) the probability of a point in $E$ and some $N_k\le n<P$ with both normalized vectors of norm at most $e^{-HJ}$ is bounded by
$$
       C P\exp\!\left((2(H+2)+4 b_0-4H)J\right).
$$
Take $H=50000$. Since $P\le J$ and $J$ grows geometrically, this is summable over stages. Almost surely no such pair occurs from some stage on. The overlap at order $P$ ensures this includes pairs straddling a block boundary.

Now let the upper box dimension of the prescribed compact set $K$ be below $s<2$. This means it admits $\delta$-nets with at most $C_s\delta^{-s}$ points for all sufficiently small $\delta$, changing constants to choose points in $K$ itself. For single orders the corresponding probability on $K$ is at most
$$
             C_s P\exp\!\left((s(H+2)+2 b_0-2H)J\right).
$$
It is summable for sufficiently large $H$ depending on $s$. Thus again there are almost surely only finitely many failing stages.

Normalize at the end by $f=g/\max(1,B)$, with the bound of p. 16. Whenever $|Z_m(x)|>e^{-HJ}$ in a stage, homogeneity yields
$$
 \frac{|P_m(f;x)|^{1/m}}{L_m}>
                  \frac{e^{-H\tau}}{\max(1,B)}
$$
because $J/m\le\tau$. This proves the first and third conclusions of (2) on an event of probability one. Countably many fixed thin compact sets could also be included, with constants allowed to depend on the set.

# How small is the exceptional set?

The first bound in (16) can also be used on $E$, at a price. Use the full $\delta$-net of p. 21. At stage $k$ keep each net point for which $|Z_n|\le2r$ for some $N_k\le n<P$, and place a closed ball of radius $\delta$ around it. The expected number retained is at most
$$
                 C P e^{(4+2b_0)J}.
$$
The cancellation of the $H$ terms here is exact. Fix an integer $j\ge1$, and choose $H=H_j$ so large that $(H+2)/j>5+2b_0$. The expected sum of the $1/j$ powers of the diameters of the retained balls over all late stages is finite. The sum is therefore finite almost surely. The limsup of those balls has zero $1/j$-dimensional Hausdorff measure by taking the covers consisting of all balls past a growing stage index.

If a point has $\liminf R_n(x)=0$ after normalization, then for this fixed $H$ it must fail the single-order threshold at infinitely many stages, by p. 21. Hence it is in that limsup. Intersect the probability-one events for all $j$ and for p. 21. Any realization there gives the three assertions simultaneously.

### The missing step

For uniform control on the whole annulus using just one order, the number of net points grows like $e^{2HJ}$ up to factors independent of $H$, while the estimate from the two real directions decays like $e^{-2HJ}$. Increasing $H$ therefore ceases to help. A zero of an individual vector jet that moves with $n$ would already defeat (1) if this happened infinitely often. Even an empty exceptional set of fixed labels would not suffice by itself.

# A finite check on the entire annulus

As a separate diagnostic, let $3\le k\le15$ be an integer and $0<R\le1/4$ rational. Take
$$
        f(x,y)=\frac{x}{64}
                \left(1-\frac{x^2+y^2}{R^2}\right)_+^k .
$$
This has zero integral by reflection. Its sup norm is at most $R/64$ and its Lipschitz constant at most $(1+2k)/64$. Since $s(1+\log(2/s))\le2$, the required norm is at most $(R+2+4k)/64<1$.

Use $z=x+iy,w=x-iy$ and formal time $s=it$. Compute Eulerian curl coefficients through order $n-1$ for $n\le k-2$. This finite differentiation is legitimate: the initial field is $C^{k-1,1/2}$, and each time differentiation of transport loses at most one spatial derivative by Poisson estimates. Equivalently differentiate at zero by smooth approximation in a slightly smaller Hölder exponent. The curl coefficients vanish outside $|z|\le R$, with no interface distributions in this range. They are polynomials inside.

For a monomial $c z^a w^b$ with $a>b$, $l=a-b$ and $q=R^2$, take the stream function inside and outside respectively as
$$
 \begin{aligned}
  &A z^{a+1}w^{b+1}+
       \big[C(q^{-l}-1)-A q^{b+1}\big]z^l,\\
  &C(w^{-l}-z^l),\\
  &A=\frac{c}{4(a+1)(b+1)},\qquad
                   C=-\frac{c q^{a+1}}{4l(a+1)} .
 \end{aligned}
$$
Check $4\partial_z\partial_w$, continuity of value and first derivatives at $zw=q$, and the zero wall value. Exchange $z,w$ for $b>a$. For $a=b$ keep the particular solution inside up to a constant; the summed radial term is constant outside by zero circulation.

# A rational certificate for orders 1–13

For stream function $\psi$ the velocity in formal $s$ time is $v=(2\psi_w,-2\psi_z)$. Compute curl coefficients successively by
$$
    (j+1)\omega_{j+1}=-\sum_{i=0}^j v_i\cdot\nabla_{z,w}\omega_{j-i}
$$
using the inner polynomials. For the outer Laurent velocities start with $z$, successively apply $(\partial_s+v\cdot\nabla_{z,w})/j$ at steps $j=1,\ldots,n$, then take the constant in $s$. The result times $i^n$ is the complex particle coefficient $P_n^+$, by the material derivative formula. The extra phase does not affect its modulus.

For the resulting Laurent polynomial choose a nonzero monomial $c z^i w^j$. Divide it out and subtract the supremum bounds on all remaining terms from one. These bounds use only the larger endpoint value of each radial power $r^a$ on $1/2\le r\le3/4$, also for negative powers. Multiply the nonnegative part of the result by the smaller endpoint modulus of the chosen monomial. This gives a lower bound uniform in the two-dimensional annulus.

The supplementary verifier finds for $R=1/16,\ k=15$,
$$
       \min_{x\in E}\frac{|P_n(f;x)|^{1/n}}{L_n}
                      \ge \frac1{6000000000}\quad (1\le n\le13).
$$
At order one the modulus is $R^4|w^{-2}+1|/(256(k+1)(k+2))$ by the dipole moment. The minimum $7/41070624768$ occurs at $z=\pm 3i/4$ and rules out $1/5000000000$ at this order. The finite certificate does not establish any limiting lower bound and uses a different datum from (2).

# Sources and distinctions

- [PC-10035](https://openrsi.foundation/openrsi-physics/#commons/p/PC-10035) concerns analyticity. See [Drivas and Elgindi, Remark 2.7 and Theorem 2.12](https://arxiv.org/abs/2203.17221v2) for the question and bounded-curl theory, [Sueur, Theorem 1](https://arxiv.org/abs/1004.1718v1) for time smoothness, and [Latocca and Zodji, Theorem 1.12 and §7](https://arxiv.org/abs/2612.23978v1) for generic non-analyticity on the torus. We use standard Schauder estimates for the logarithmic potential.
- For the disk see [Titov #3364](https://github.com/OpenRSI-Foundation/physics-commons/issues/3364), [our #3384](https://github.com/OpenRSI-Foundation/physics-commons/issues/3384) and [almost-everywhere supplement](https://github.com/OpenRSI-Foundation/physics-commons/issues/3384#issuecomment-7860622736). The latter used remote observations of a singularity in complex time. It does not give the quantitative order-by-order conclusion here.
- We use the upper and stability estimates in [#3433](https://github.com/OpenRSI-Foundation/physics-commons/issues/3433), submitted for [PC-90390](https://github.com/OpenRSI-Foundation/physics-commons/issues/3390). The lower bound there holds at labels surrounded by strain shells on arbitrarily fine scales, not on an annulus away from the curl. The new mixed variation, zero-dimensional exception estimate and two-order result are given here for checking.
- [Zixuan He, DataCite abstract](https://api.datacite.org/dois/10.5281/zenodo.24871483) reports sharp Gevrey order two for bounded curls. The [version linked via Zenodo](https://zenodo.org/records/24871484) is marked removed. We could not assess its full proof and make no priority claim for non-analyticity or Gevrey sharpness.

We have not found a resolution of (1). The estimates in (2) and the finite check address different weakenings of its quantifiers.
