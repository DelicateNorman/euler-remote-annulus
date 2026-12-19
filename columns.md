# A lower Lipschitz estimate in the controls

Fix $x\in E$. With all other choices frozen, consider either
$$
 \xi_{k,n}\mapsto Z_n(x),\qquad
 (\xi_{k,n},\xi_{k,n+1})\mapsto(Z_n(x),Z_{n+1}(x))
$$
for $N_k\le n<P$. Both maps have, uniformly in $x$ and in the frozen data, the property
$$
                 |F_*(u)-F_*(v)|\ge e^{-19000J}|u-v|.         \tag{15}
$$

To prove this, average the Jacobian along the straight segment between the two parameter vectors. Before multiplying by $\epsilon$, the single matrix in (14) for $m=n$ is within $e^{-9990J}$ of a **fixed** matrix with smallest singular value at least $e^{-5601J}$ by p. 17. This leading matrix depends on earlier stages, but not on parameters on the segment. Hence the average has smallest singular value at least $e^{-5602J}$. This proves the single-order claim.

For the paired map the two diagonal blocks of the average have this same bound. The lower left has norm at most $e^{-4990J}$. The upper right has norm at most $e^{-9990J}$, since $T_{n,n+1}=0$. On replacing the latter block by zero, the inverse has norm at most
$$
           2e^{5602J}+e^{(2\cdot5602-4990)J}< e^{6300J}
$$
by the triangular inverse formula. Restoring the upper right block changes the smallest singular value by at most $e^{-9990J}$. Multiply by $\epsilon=e^{-12000J}$ to obtain (15). Merely integrating a pointwise lower bound for the norm of the derivative, without the fixed diagonal blocks, would not justify this step.
