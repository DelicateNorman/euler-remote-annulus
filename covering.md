# How small is the exceptional set?

The first bound in (16) can also be used on $E$, at a price. Use the full $\delta$-net of p. 21. At stage $k$ keep each net point for which $|Z_n|\le2r$ for some $N_k\le n<P$, and place a closed ball of radius $\delta$ around it. The expected number retained is at most
$$
                 C P e^{(4+2b_0)J}.
$$
The cancellation of the $H$ terms here is exact. Fix an integer $j\ge1$, and choose $H=H_j$ so large that $(H+2)/j>5+2b_0$. The expected sum of the $1/j$ powers of the diameters of the retained balls over all late stages is finite. The sum is therefore finite almost surely. The limsup of those balls has zero $1/j$-dimensional Hausdorff measure by taking the covers consisting of all balls past a growing stage index.

If a point has $\liminf R_n(x)=0$ after normalization, then for this fixed $H$ it must fail the single-order threshold at infinitely many stages, by p. 21. Hence it is in that limsup. Intersect the probability-one events for all $j$ and for p. 21. Any realization there gives the three assertions simultaneously.

### The missing step

For uniform control on the whole annulus using just one order, the number of net points grows like $e^{2HJ}$ up to factors independent of $H$, while the estimate from the two real directions decays like $e^{-2HJ}$. Increasing $H$ therefore ceases to help. A zero of an individual vector jet that moves with $n$ would already defeat (1) if this happened infinitely often. Even an empty exceptional set of fixed labels would not suffice by itself.
