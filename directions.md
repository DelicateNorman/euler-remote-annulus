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
