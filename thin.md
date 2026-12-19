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
