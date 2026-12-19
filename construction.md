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
