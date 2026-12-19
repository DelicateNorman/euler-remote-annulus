# Input estimates on the disk

We use the following results **with their written proofs** from [our all-order paper, pp. 3–4, 14–20](https://github.com/DelicateNorman/euler-every-order/blob/2c5261018e19a2938a0ff54c327031ea18e2f0c5/proof.pdf). They do not require the lower construction of that paper.

- For continuous curls the jets exist, are the limits in the uniform norm of jets of smooth uniform approximants, and are homogeneous polynomials of degree $n$ on finite-dimensional spans. At smooth data they may be computed by formal expansion of the smooth evolution.
- For each fixed norm bound $B$, if $\|f\|_*,\|g\|_*\le B$, then
$$
 \begin{aligned}
 \|P_n(f)\|_\infty&\le(C_B L_n)^n,\\
 \|P_n(f)-P_n(g)\|_\infty&\le (C_B L_n)^n\|f-g\|_8 .
 \end{aligned}                                                  \tag{3}
$$
Here and below the supremum in a jet estimate is over labels. Indeed the modulus in that proof is $\Omega(r)=1/(1+\log(2/r))$ and the sums $1+\sum_{j=1}^n\Omega(e^{-j})$ are comparable to $L_n$. Normalization of area in the norm is immaterial.

We will also apply (3) to derivatives in the data. For example for directions of norm at most one, the same right sides with a larger $C_B$ hold for first and second parameter derivatives, with the **same directions** on both sides in the difference estimate. Interpolate in each parameter on $[-1,1]$: the sum of the absolute monomial coefficients of the cardinal polynomials at $n+1$ equally spaced nodes is at most $(2e)^n$ in total. The numerators cost $2^n$ each and denominator $j$ has modulus $(2/n)^n j!(n-j)!$. Only a bounded number of parameters is needed at a time.
