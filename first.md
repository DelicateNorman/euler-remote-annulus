# Two disjoint tests

For distinct inner labels $a,b$ the variation of $Q_b$ due to $a$ is
$$
 W_{b|a}'=D_q U(Y,Q_b)W_{b|a}+D_YU(Y,Q_b)B_a+K(Q_b,Q_a).
                                                               \tag{6}
$$
Also use the equation with $a,b$ interchanged. The mixed outer displacement $V_{a,b}$ solves
$$
 \begin{aligned}
 V_{a,b}'={}& D\Phi(Y)V_{a,b}
             +D^2\Phi(Y)[B_a,B_b]\\
       &+D_Y\mathcal K(Y,Q_a)B_b+D_Y\mathcal K(Y,Q_b)B_a\\
       &+D_q\mathcal K(Y,Q_a)W_{a|b}+D_q\mathcal K(Y,Q_b)W_{b|a}.
 \end{aligned}                                                    \tag{7}
$$
All terms are evaluated at background time $t$. Primes denote time derivatives.

For smooth tests $h_1,h_2$ on disjoint compact inner supports, the outer jet derivatives at $x\in E$ are
$$
 \begin{aligned}
 DP_n(F;x)[h_1]&=\int[t^n]B_a(x)\,h_1(a)\,da,\\
 D^2P_n(F;x)[h_1,h_2]
  &=\iint[t^n]V_{a,b}(x)\,h_1(a)h_2(b)\,da\,db .
 \end{aligned}                                                    \tag{8}
$$
There is no factor two on the right: we extract the coefficient of the product of two distinct parameters. This is a formula for the active variation, including transport of the background. The next page justifies it without needing any estimates for the nonlinear self-interaction of a concentrated test.
