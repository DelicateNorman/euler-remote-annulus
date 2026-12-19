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
