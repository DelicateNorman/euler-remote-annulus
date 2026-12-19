# Background and probe regions

For now let $F$ be a smooth real curl supported in $R\le |b|\le1/4$, with
$$
 R=e^{-J},\quad \|F\|_\infty\le C_0,\quad
                   \|\nabla F\|_\infty\le C_0/R
$$
for large $J$. Write $u_0$ for its initial velocity and
$$
          \beta=\partial_{\bar z} u_0^+(0),\quad
          \partial_{\bar z}=(\partial_1+i\partial_2)/2.
$$
We will vary the data inside $|b|<R/32$. We need mixed coefficients for two disjoint smooth probe supports. They will be integrated against a kernel depending on **two** probe points.

Use a smooth cutoff $\chi$, supported in $R/2\le|b|\le7/8$, identically one on $R\le |b|\le 3/4$, with derivatives of order $j\le2$ bounded by $C_j R^{-j}$. Work with displacements $Y$ supported in the same closed shell, of small norm in $C^{1,1/2}(\mathbb R^2)$, and $Z(b)=b+Y(b)$. For real $Y$ this is a diffeomorphism. Introduce
$$
 \begin{aligned}
 \Phi(Y)(b)&=\chi(b)\int K(Z(b),Z(l))F(l)\,dl,\\
 \mathcal K(Y,q)(b)&=\chi(b)K(Z(b),q),\\
 U(Y,q)&=\int K(q,Z(l))F(l)\,dl.
 \end{aligned}
$$
The maps with $\chi$ are set to zero off its support. The modified equations need to agree with Euler only at labels of the background, the probes and the observers. The cutoff is in **label** space. No incompressibility property is needed for its arbitrary extension.
