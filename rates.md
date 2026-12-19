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
