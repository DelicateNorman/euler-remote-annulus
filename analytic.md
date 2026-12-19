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
