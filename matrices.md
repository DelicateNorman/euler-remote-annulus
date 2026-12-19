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
