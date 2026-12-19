# Audit of the proposal and supporting evidence

### The analytic result

The input from [PC-90390 #3433](https://github.com/OpenRSI-Foundation/physics-commons/issues/3433) is at fixed and growing orders on the disk; see the precise [estimates used](jets.md). Its lower bound cannot simply be read at an exterior point. In particular the first variation due to a high-frequency moment-cancelled probe is too small here.

- **Cutoff and Jacobian.** The outer variable is modified only at labels that are not needed for the background integral. The artificial flow need not preserve area. Pushing a label density forward by this auxiliary map gives a reciprocal Jacobian, cancelled in the pulled-back Cauchy equation by the coefficient of the conjugate derivative. The contraction is for a small displacement in a Hölder derivative norm. Area preservation is used separately for the actual Euler paths.
- **Which mixed derivative.** The variation of the trajectories in the first test support due to the second involves only the second source in addition to the varying background. In particular there is no estimate of the velocity of a point source at itself. Both placements of the variation in (7) are needed. Dropping one would leave a spurious pole.
- **Angular normalization.** [angular.py](submission/angular.py) checks the highest term independently in real Cartesian coordinates. It uses area-preserving products of shears for $M$, evolves $2\pi W$ by division with denominator $|Me|^2$ on the unit circle and includes the full observer-independent linear part $M'M^{-1}$. It tests the Hessian contraction with the moving vector $Me$ and integrates both cosine and sine by Cartesian moments. Both the extra factor of $1/n$ and the normalized angular factor $1/2$ enter. The scaling in the test is $2\pi^2$ times (11). Higher frequencies vanish. Nonzero-strain cases distinguish the opposite sign. The wall and zero-strain case is a control and does not supply a two-component bound.
- **Remainder check.** The worst ratio in the two radial extrapolations and the correction is a constant times $e^{-40J}$ with power $P+1$. Even $T^{-P}$ costs only an exponential of $10JP+O(P)$. Terms of order $O(J)$ outside this power are harmless as $P$ grows. The signed radial sums have unit total mass before subtracting the outer correction, and their large absolute weights were included in the gradient estimates.
- **Order and quantifiers.** The two-order inverse cost before scaling is at most $2e^{5602J}+e^{6214J}$ for the triangular part. The upper right entry is an error, not the full norm estimate on a generic off-diagonal entry. The fixed leading blocks survive integration over control segments with all past and future choices frozen. For $H=50000$ the log probability rate in the paired net estimate is $2(H+2)+76000-4H=-23996$. At single orders the cancellation of $H$ in the full net count is exact. Even positivity at each fixed label would not commute the minimum and liminf in (1).

### Finite certificate

[check.py](submission/check.py) takes one JSON document as in [sample.json](submission/sample.json). Exactly four keys are required. Use integers, not Booleans or decimals.

- **power**: $k$ from 3 to 15, defining the shape in [the matching calculation](pair.md).
- **radius**: two positive integers representing numerator and denominator of the support radius $R\le1/4$.
- **orders**: inclusive first and last order, from 1 through $k-2$.
- **ratio**: numerator and denominator of a positive rational $q$.

Success reports the range, radius, power, ratio and number of terms, and certifies $|P_n(f;x)|\ge(qL_n)^n$ throughout the annulus for that range. Failure is not evidence that the true minimum is smaller: the [Laurent bound](thin.md) is sufficient only. Use modest integer sizes. The example is unrelated to the infinite sequence of packets in the analytic theorem.

[controls.py](submission/controls.py) checks malformed parameters and excessive ratios. The threshold of the first order is independently available from the dipole moment. On the wall, each monomial reduces to a single Fourier mode. The reconstructed position $Z$ and its conjugate $W$ must give $ZW=1$ through the tested order. In formal time $s=it$ conjugation reverses the sign of $s$, a factor detected by the test.

[invariants.py](submission/invariants.py) additionally verifies the exterior area and vorticity identities at three exact points using derivatives of the final Laurent expressions, without the transport solver's step equations. Two are real labels on the horizontal axis, and one uses independent formal $z,w$. Area gives $Z_z W_w-Z_w W_z=1$. The pulled-back velocity one-form gives $dZ_s\wedge dW+dW_s\wedge dZ=0$ since the exterior curl is zero. A wrong time sign or a nonzero alteration of a degree-seven coefficient is detected. These evaluations are diagnostics, not the reason the annular bounds hold.

[Commands and output](check_output.txt) · [Log](log.md).
