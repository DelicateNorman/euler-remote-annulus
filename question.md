# Euler observations far from the vorticity

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal contributions / 19 December 2026 / Proposed question and partial results

In the unit disk $D$ consider unforced incompressible 2D Euler with no normal velocity at the wall. With initial scalar curl $f$ the velocity is $\nabla^\perp\Delta_D^{-1}\omega$ for the Dirichlet inverse, $\nabla^\perp=(-\partial_2,\partial_1)$. Let $X$ be the bounded-vorticity flow and set
$$
 P_n(f;x)=\frac{\partial_t^n X(0,x)}{n!},\quad X(0,x)=x,\qquad
 L_n=1+\lceil\log_2 n\rceil\qquad(n\ge1).
$$
Take real continuous $f$ on the closed disk with
$$
 \begin{gathered}
 \operatorname{supp}f\subseteq\{|y|\le1/4\},\qquad \int_D f=0,\\
 \|f\|_*=\|f\|_\infty+\sup_{y\ne z}
       (1+\log(2/|y-z|))|f(y)-f(z)|\le1 .
 \end{gathered}
$$
Use Euclidean distances and natural logarithms unless marked. Fix the closed observation annulus
$$
                         E=\{1/2\le |x|\le 3/4\}.
$$
**Question.** Is there a single such $f$ with
$$
          \liminf_{n\to\infty}\ \min_{x\in E}
             |P_n(f;x)|^{1/n}/L_n>0\ ?                       \tag{1}
$$
The order comes before the minimizing label. There is to be one constant and one threshold for the entire two-dimensional annulus.
