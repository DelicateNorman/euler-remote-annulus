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
