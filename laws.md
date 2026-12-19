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
