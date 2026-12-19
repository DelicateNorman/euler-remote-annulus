# A finite check on the entire annulus

As a separate diagnostic, let $3\le k\le15$ be an integer and $0<R\le1/4$ rational. Take
$$
        f(x,y)=\frac{x}{64}
                \left(1-\frac{x^2+y^2}{R^2}\right)_+^k .
$$
This has zero integral by reflection. Its sup norm is at most $R/64$ and its Lipschitz constant at most $(1+2k)/64$. Since $s(1+\log(2/s))\le2$, the required norm is at most $(R+2+4k)/64<1$.

Use $z=x+iy,w=x-iy$ and formal time $s=it$. Compute Eulerian curl coefficients through order $n-1$ for $n\le k-2$. This finite differentiation is legitimate: the initial field is $C^{k-1,1/2}$, and each time differentiation of transport loses at most one spatial derivative by Poisson estimates. Equivalently differentiate at zero by smooth approximation in a slightly smaller Hölder exponent. The curl coefficients vanish outside $|z|\le R$, with no interface distributions in this range. They are polynomials inside.

For a monomial $c z^a w^b$ with $a>b$, $l=a-b$ and $q=R^2$, take the stream function inside and outside respectively as
$$
 \begin{aligned}
  &A z^{a+1}w^{b+1}+
       \big[C(q^{-l}-1)-A q^{b+1}\big]z^l,\\
  &C(w^{-l}-z^l),\\
  &A=\frac{c}{4(a+1)(b+1)},\qquad
                   C=-\frac{c q^{a+1}}{4l(a+1)} .
 \end{aligned}
$$
Check $4\partial_z\partial_w$, continuity of value and first derivatives at $zw=q$, and the zero wall value. Exchange $z,w$ for $b>a$. For $a=b$ keep the particular solution inside up to a constant; the summed radial term is constant outside by zero circulation.
