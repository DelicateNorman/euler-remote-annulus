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
