# Uniform near-regular peg collapse — working notes

**Scope.** I get the conjectured uniform conclusion for every integer $n\ge 3$. In fact §11 gives $\delta_n=c/n^2$ with an absolute $c>0$. The planar case remains unresolved here. The calculations below are my working proof, including the estimates needed to keep the angular tolerance fixed. Sections 3 and 6 contain the two strict inequalities on which the construction depends.

## 1. Claim and idea

Fix $n\ge3$. I claim that there is a $\delta_n\in(0,1/n)$ such that, for each $\varepsilon>0$, some smooth bounded open $K\subset\mathbb R^n$ contains a closed unit ball, has closure diffeomorphic to a closed ball, and satisfies

$$
 c\pm Ru_i\in\partial K,\quad |u_i|=1,\quad
 |u_i\cdot u_j|\le\delta_n\quad (i\ne j)
 \quad\Longrightarrow\quad R<\varepsilon.
$$

The order of the choices matters. I first construct two unbounded sheets in three dimensions on which a *relative* second moment bound is impossible at any positive scale. Their separation tends to zero at both ends. After fixing the moment tolerance I truncate, smooth and lift. Only those last operations depend on $\varepsilon$.

Use $\langle f\rangle=n^{-1}\sum_{i=1}^n f_i$ for the average over the half-chords. The three-dimensional configuration to exclude is

$$
 o\pm w_i\text{ on the boundary},\qquad
 |w_i|\le R,\quad R>0,\quad
 \left\|\frac{n}{R^2}\langle w_iw_i^{\mathsf T}\rangle-I_3\right\|\le e. \tag{1}
$$

The norm is the operator norm. This relaxation permits shorter chords. We keep the entire $3\times3$ moment matrix. In particular the third diagonal entry will control the error from an unknown signed empirical moment.

The geometry first forces each chord to run from one sheet to the other. In units of the local half-width its normal component approaches $1$. Its angular component $t$ is then constrained by a common scalar equation. We arrange that this equation puts every $t$ near $+1$ or $-1$, even for very large $n$. After that, a second-order compatibility condition for the moments rules out the configuration.

## 2. The cone

Use cylindrical coordinates $(r,\theta,z)$ and write

$$
 R_0=\eta z>0,\quad T=K_0\eta^2 R_0,\quad \tau=\log T,\quad
 \Lambda=K_0h(T)/T,\quad D=\sqrt{1+\eta^2}.
$$

Here $K_0$ will be a large fixed integer. The final small parameter is $\eta$. Take a smooth positive half-width $h(T)\le3$, equal to $3T$ for $T\le1/2$, to $3$ near $1$, and to $3/T$ for $T\ge2$. Smooth convex interpolations on the intervening intervals suffice. Put $G=(\log h)_\tau$. It and its derivatives are bounded, $G=-1$ for $T\ge2$, and

$$
 \frac{h}{R_0}=\eta^2\Lambda,\qquad 0<\Lambda\le C K_0.
$$

Split the angle into equally spaced sectors, each with midpoint $\theta_j$. In a sector use the variables

$$
 x=\frac{R_0}{h}(\theta-\theta_j),\qquad
 y=\frac{1}{K_0\eta^2}\int_1^T\frac{dt}{h(t)},\qquad
 u_0=(1-G)(\theta-\theta_j),\quad
 \mathcal D=\partial_y+u_0\partial_x .
$$

The sheets are

$$
 R_0-r=\frac{h^2}{R_0}\mathcal F
 \ \pm\left(Dh+\frac{h^2}{R_0}(\mathcal H+\eta^2\mathcal Z)\right). \tag{2}
$$

Treat $x,y,\theta,\tau$ as independent profile variables. All profiles and their derivatives through order three under $\partial_x,\partial_y,\Lambda\partial_\theta,\partial_\tau$ will be bounded. Constants may depend on the data fixed before $\eta$. In strips of angular width at least $c_0\min(1,\Lambda)$ around the sector boundaries only a common slow profile remains. We require $\mathcal H$ to be two-periodic in $x$. The region between the sheets lies in $|R_0-r|\le4h$ for small $\eta$.

### Localization

For endpoints anywhere in this region satisfying the length and moment bounds of (1) with $e\le\eta^3$, I get

$$
 R\le C h,\qquad r_o=R_0+O(h), \tag{3}
$$

where the unmarked variables refer to the center. If the endpoints are on the sheets themselves, also $R\ge c h$. All constants are independent of the height.

Indeed the center radius and each horizontal half-chord length are bounded by the average of the two horizontal endpoint radii, at most $(1+C\eta^2)R_0$. The horizontal trace in (1) gives $R\le C R_0$. Thus the endpoint values of $R_0$ are $R_0(1+O(\eta))$, so their widths are comparable to $h$. Subtracting squared horizontal radii gives

$$
 4r_o w_r=4R_0\eta w_z+O(R_0h)
$$

in the radial frame at the center, with any radial direction if the center lies on the axis. Multiply by $w_z$ and average. The mixed term is $O(eR^2)$ before multiplication by $4r_o$, and $\langle w_z^2\rangle\ge(1-e)R^2/n$. Absorption gives $R\le Ch/\eta$. Now $r_o/R_0=1+O(\eta)$ by proximity to either endpoint. The same identity yields $|w_r|\le C(\eta R+h)$, and the radial diagonal gives (3).

In a physical neighborhood of radius $Ch$ around this center, each right side of (2) has gradient $O(\eta^2)$. The fast angular phase costs $O(1/h)$ per unit physical length, the axial phases cost $O(\eta/h)$, and slow angular derivatives cost $O(1/(\Lambda R_0))=O(\eta^2/h)$. Also $h_z=\eta G h/R_0$. Thus if $R/h$ is sufficiently small each pair must have equal sheet labels by separation. Subtracting along the chord yields $|w_r-\eta w_z|\le C(\eta^2+R/R_0)R$, contradicting the normal diagonal of (1) for small $\eta$. This proves the lower bound.

## 3. The common chord equation

In the frame at the center put

$$
 N=(-e_r+\eta e_z)/D,\qquad V=(\eta e_r+e_z)/D,\qquad
 w_i=h(u_i' N+t_i e_\theta+v_i V).
$$

Write $u$ for $u_i'$ in the calculations, suppressing the index. The three components are bounded by (3). The two values of the left side of (2) are $R_0-r_o\pm Dhu+O(h^2/R_0)$. Also $h_\pm=h+O(\eta h^2/R_0)$. The half-sum of the two sheet labels therefore differs from $(R_0-r_o)/(Dh)$ by $O(h/R_0)$ for every pair. It must be the same integer for all pairs. If it is $1$ or $-1$ then every $u=O(h/R_0)$, impossible by the lower bound on $R/h$ and (1). Orient the pairs so that the positive endpoint has positive sheet label. Addition and subtraction now give

$$
 A_0=\frac{R_0(R_0-r_o)}{h^2}=O(1),\qquad u=1+O(\eta^2).
$$

By (1) the three mean squares differ from $R^2/(nh^2)$ by $O(\eta^3)$, and the three mean products are $O(\eta^3)$. In particular the mean squares equal $1+O(\eta^2)$.

Use the operators

$$
 \mathsf m f=\tfrac12(f(x+1)+f(x-1)),\qquad
 \mathsf d f=\tfrac12(f(x+1)-f(x-1))
$$

and abbreviate $\phi=\mathsf m\mathcal F$, $d=\mathsf d\mathcal F$, $H=\mathcal H(x+1)=\mathcal H(x-1)$. The leading sum of the endpoint equations, in units of $h^2/R_0$, is

$$
 2A_0=\Psi(t)+O(\eta),\qquad
 \Psi(t)=t^2+\mathcal F(x+t)+\mathcal F(x-t)
               +\mathcal H(x+t)-\mathcal H(x-t). \tag{4}
$$

In particular $\Psi(\pm1)=1+2\phi$. We use two kinds of profiles. Both force $t=s+O(\eta)$ for some sign $s$ at each index.

**Small slopes.** If $\|\mathcal F_x\|_\infty+\|\mathcal H_x\|_\infty<1/4$ on the relevant fast variables, then

$$
 |\Psi(t)-1-2\phi-(t^2-1)|\le\tfrac12\big||t|-1\big|.
$$

The difference from the threshold has the sign of $|t|-1$ and dominates half its absolute value. Since the least and greatest $t_i^2$ straddle $1+O(\eta^2)$, (4) gives $2A_0=1+2\phi+O(\eta)$ and the assertion. More explicitly, the least magnitude is at most $1+C\eta^2$ and the greatest is at least $1-C\eta^2$. Uniform Lipschitz control near magnitude one gives the two respective bounds on $2A_0$.

**Periodic quadratic pieces.** In this case $\mathcal H$ is independent of $x,y$ and $\mathcal F=\alpha f(x+a y)$ with $0\le\alpha\le1$ slow. Use

$$
 \mu=\frac{42}{25},\qquad a=\frac{377}{500},\qquad
 L\ \text{near } \frac{177}{100},\quad \gamma=2-L .
$$

Take $f_0(z)=-\mu z^2/2$ on $[-L/2,L/2]$, extended periodically, and take $f$ to be its convolution with a nonnegative smooth kernel of mass one supported in $[-\rho,\rho]$, for small fixed $\rho>0$.

Here is the dimension-independent point. For this calculation let $z$ stand for the phase $x+ay$ and write $F(t)=t^2+\alpha(f(z+t)+f(z-t))$. It is even. Before smoothing, at differentiability points and $t>0$,

$$
 F'(t)=2(1-\alpha\mu)t+\alpha\mu L\,N_z(t),
$$

where $N_z(t)$ counts corners of $f_0$ in $(z-t,z+t)$. This follows from the slope jump $\mu L$ at each corner. For $t\ge1$ the count is at least $\lfloor2t/L\rfloor\ge t/L$ almost everywhere. Thus $F'(t)\ge(2-\mu)t$ there, also after smoothing.

For $0\le A<1$, the first corners to the left and right have distances $b,L-b$ for some $0\le b\le L$. Their contribution to $\int_A^1 N_z(t)\,dt$ is at least $\min(1-A,2-L)$. Indeed if either distance is at most $A$ we get $1-A$ from that corner. Otherwise the contributions sum to $(1-b)_++(1-L+b)_+\ge2-L$. Consequently

$$
 F(1)-F(A)\ \ge\
 (1-\alpha\mu)(1-A^2)+\alpha\mu L\min(1-A,\gamma). \tag{5}
$$

Every bound survives convolution in $z$. The right side is affine in $\alpha$. At zero it is at least $1-A$. At one, if $1-A\le\gamma$ it is at least $(2-\mu\gamma)(1-A)$. In the other case it is at least

$$
 1-\mu+\mu L\gamma=1-\mu(L-1)^2.
$$

At $L=177/100$ this is $491/125000>0$. These strict inequalities persist for nearby $L$. Hence the signed threshold separation is at least a fixed constant times $\big||t|-1\big|$ on both sides. The same extremal comparison in (4) gives $t=s+O(\eta)$ for every index. This removes any need to count exceptional roots as $n$ grows.

For either kind of profile the mixed normal-angular moment now gives $\langle s\rangle=O(\eta)$. This is an integer multiple of $1/n$, so it is zero for small $\eta$. For odd $n$ this alone finishes the exclusion on the sheets, even with all profiles zero.

## 4. Expansion to second order

Use $\Delta=t-s$. The coefficients at the center are

$$
\begin{aligned}
 q&=1+d_x,& b&=H_x,& p&=1+\phi_{xx},\\
 \xi&=G+\mathcal D H,& d_1&=\mathcal D d,& k&=\mathcal D\phi_x,\\
 Q&=\mathcal D^2\phi,&
 \mathcal B&=\Lambda(\phi_x+H_\theta)+\mathcal D d+\mathsf d\mathcal Z .
\end{aligned}
$$

Here $\mathcal D$ holds the slow variables fixed. In both cases $q-|b|\ge1/2$. For small slopes this follows directly. In the traveling case $b=0$ and $q=F'(1)/2$ is at least $1-\mu\gamma/2>1/2$ by the count of at least one corner for an interval of length two.

Set $\lambda=2A_0-1-2\phi-2\eta^2(\xi+\Lambda d_\theta)$. I get

$$
 u=1+\eta^2\Lambda(H+sd)+O(\eta^3), \tag{6}
$$

$$
\begin{aligned}
 \lambda={}&2(sq+b)\Delta+p\Delta^2+2\eta(\xi+s d_1)v
       +2\eta k v\Delta\\
       &+\eta^2(Qv^2+2s\mathcal B)+O(\eta^3).
\end{aligned} \tag{7}
$$

Details of the scaling are important when $\Lambda$ tends to zero. Put $z_1=(v+\eta u)/D$. The endpoint base radii are $R_{0,\pm}=R_0\pm\eta h z_1$. The actual horizontal radii are the lengths of the two-component vectors $(r_o\pm h(-u+\eta v)/D,\ \pm ht)$. Expansion gives

$$
 R_{0,\pm}-r_\pm
 =\pm Dhu+\frac{h^2}{R_0}
 \left(A_0-\frac{t^2}{2}\mp\frac{\eta^2\Lambda u t^2}{2}+O(\eta^3)\right).
$$

The last displayed signed terms cancel on addition. From the arctangent of the component ratio,

$$
 \theta_\pm-\theta=\pm\eta^2\Lambda t+\eta^4\Lambda^2tu+O(\eta^5\Lambda).
$$

We have $y_{R_0}=1/h$, $x_{R_0}=u_0/h$ at fixed angle and $\tau_\pm-\tau=O(\eta^3\Lambda)$. It follows that

$$
\begin{aligned}
 y_\pm&=y\pm(\eta v+\eta^2)+O(\eta^3),\\
 x_\pm&=x\pm t\pm u_0(\eta v+\eta^2)+\eta^2\Lambda t+O(\eta^3),\\
 \pm D h_\pm&=\pm Dh+\frac{h^2}{R_0}
                  (\eta Gv+\eta^2 G+O(\eta^3)).
\end{aligned}
$$

For example $x_{R_0R_0}=O(1/(h R_0))$, and the product of the change in $R_0/h$ with the angular shift costs $O(\eta^3\Lambda)$. The prefactor $h^2/R_0$ changes by a relative $O(\eta^3\Lambda)$. The scaled angular increment $(\theta_\pm-\theta)/\Lambda$ is $O(\eta^2)$. This explains why the errors are uniform even at the thinning end. If an endpoint crosses a sector boundary, the entire calculation takes place where the fast terms vanish, since the shifts are $O(\eta^2\Lambda)$ and $\Lambda$ is bounded above.

Dropping terms of order $\eta$ in the sum gives (4). Once $\Delta=O(\eta)$, Taylor expansion at $x\pm s$ gives, with remainders $O(\eta^3)$,

$$
\begin{aligned}
 \mathcal F_++\mathcal F_-={}&2\phi+2s d_x\Delta+\phi_{xx}\Delta^2
       +2\eta s v\mathcal D d+2\eta v\Delta\mathcal D\phi_x
       +\eta^2v^2\mathcal D^2\phi\\
       &+2\eta^2(s\mathcal D d+s\Lambda\phi_x+\Lambda d_\theta)
       +O(\eta^3),\\
 \mathcal H_+-\mathcal H_-={}&2b\Delta+2\eta v\mathcal D H
         +2\eta^2(\mathcal D H+s\Lambda H_\theta)+O(\eta^3).
\end{aligned}
$$

The $\mathcal Z$ contribution is $2s\eta^2\mathsf d\mathcal Z+O(\eta^3)$. Addition yields (7) and subtraction to the lower precision needed for $u$ gives (6).

## 5. How the full moment condition enters

Define

$$
 \ell=\frac{q d_1-b\xi}{q^2-b^2},\qquad
 \nu=\frac{q\xi-bd_1}{q^2-b^2},\qquad
 P=\Lambda(qd-bH)-\mathcal B .
$$

The remaining coefficients are

$$
\begin{aligned}
 E&=\nu k-(p+q)\ell\nu+\frac b2(\nu^2-\ell^2),\\
 J&=-\frac12\left(Q-2k\ell+p(\ell^2+\nu^2)+2q\nu^2\right).
\end{aligned}
$$

A necessary condition is

$$
 0=P+E+J\langle s v^2\rangle+O(\eta). \tag{8}
$$

Here is the elimination. Put $m_s=\ell+s\nu$. The linear part of (7) gives

$$
 \Delta=\frac{\lambda}{2(sq+b)}-\eta m_s v+O(\eta^2).
$$

The mixed moments with $v$ give $\langle v\rangle=O(\eta^2)$ and $\langle sv\rangle=O(\eta)$. Also $\langle s\Delta\rangle=O(\eta^2)$ by the angular diagonal. Since $\langle s\rangle=0$, the coefficient $\langle s/(sq+b)\rangle=q/(q^2-b^2)$ is bounded away from zero. Thus $\lambda=O(\eta^2)$. Substitution back gives

$$
 \Delta=-\eta m_s v+\eta^2
 \frac{\lambda/\eta^2-2s\mathcal B-(p m_s^2-2k m_s+Q)v^2}{2(sq+b)}
 +O(\eta^3),
 \qquad \langle sv\rangle=\eta\langle m_s v^2\rangle+O(\eta^2).
$$

Use $q\langle ut\rangle+(b/2)\langle t^2-u^2\rangle=O(\eta^3)$. The coefficient of $\Delta$ is $q+bs=s(sq+b)$, so the term containing $\lambda$ vanishes after averaging. The order-$\eta$ term is $-\eta\langle(d_1+s\xi)v\rangle$. Replacing $\langle sv\rangle$ as above, the constant part at second order is $P$ and the $v^2$ coefficient is

$$
 -\frac{s}{2}(p m_s^2-2k m_s+Q)+\frac b2m_s^2-\xi m_s
 = E+sJ ,
$$

using $\xi=b\ell+q\nu$. This proves (8) since $\langle v^2\rangle=1+O(\eta^2)$.

In particular $|\langle sv^2\rangle|\le1+O(\eta^2)$. It suffices to construct profiles with

$$
                       P+E-|J|\ge c_*>0 \tag{9}
$$

uniformly. The constants in (8) may be very large. The point is that they are fixed before choosing $\eta$, independently of any truncation.

## 6. Traveling profile when $T\ge2$

Use the quadratic pieces of §3. Let $S=S(\theta,\tau)$ be a slow function specified in §8 and set

$$
 \mathcal F=\alpha f(x+ay),\qquad \mathcal H=S/\Lambda .
$$

First set $u_0=0$ in the coefficients of (8). Use primes for derivatives in the traveling coordinate $z'=x+ay$. Then

$$
 b=0,\quad q=1+d',\quad p=1+\phi'',\quad
 \ell=a(q-1)/q,\quad \nu=-1/q,\quad k=a\phi'',\quad Q=a^2\phi'' .
$$

The sign of $\nu$ uses $G=-1$. Substituting into (8), for $\sigma=\pm1$ we get

$$
 T_\sigma=-2\sigma(E+\sigma J)
 =a^2-2\sigma a-\frac{2(a^2-1)}q+\frac{(a+\sigma)^2p}{q^2}. \tag{10}
$$

Equivalently $T_\sigma=m_\sigma^2+\phi''(m_\sigma-a)^2-2\sigma m_\sigma$. Thus $E-|J|=\min(-T_+,T_-)/2$. This is the quantity whose mean has to be strictly positive at full amplitude.

### Exact limiting mean at $\alpha=1$

Write $[\,\cdot\,]$ for a normalized integral over one period in $z'$. For the unsmoothed profile, the two points $z'+1,z'-1$ differ by $\gamma=2-L$ modulo $L$. Consequently $q$ takes the values

$$
 q_0=1-\mu\gamma/2,\qquad q_1=q_0+\mu L/2
$$

on lengths $L-\gamma$ and $\gamma$, respectively. Away from the jumps $p=1-\mu$. There the value of $E-|J|$ is

$$
 M(q)=a\left(1-\frac{1-\mu}{q^2}\right)
 -\frac12\left|a^2-\frac{2(a^2-1)}q+\frac{(1-\mu)(1+a^2)}{q^2}\right| .
$$

For a smoothing radius satisfying $2\rho<\min(\gamma,L-\gamma)$ the two transition intervals are disjoint. The distributional second derivative of $f_0$ is the constant $-\mu$ plus mass $\mu L$ at each corner. Equivalently this follows by integrating its piecewise linear first derivative. Thus $q$ varies monotonically from $q_0$ to $q_1$ on one transition and back on the other, and on each

$$
                      p-(1-\mu)=|q'|.
$$

The slope in $p$ of $-T_+/2$ is negative, whereas that of $T_-/2$ is nonnegative. Hence the minimum on a transition is

$$
 -\frac{(a+1)^2}{2q^2}|q'|+O(1)
$$

uniformly in $\rho$. Indeed after adding the indicated positive correction, the first branch is bounded and the second is bounded below. Integrating $|q'|/q^2$ gives $1/q_0-1/q_1$ on each interval. We obtain

$$
 \lim_{\rho\downarrow0}[E-|J|]
 =\frac{(L-\gamma)M(q_0)+\gamma M(q_1)-(a+1)^2(1/q_0-1/q_1)}{L}. \tag{11}
$$

For a rational check, take $L=177/100$, $\mu=42/25$, $a=377/500$. Then $q_0=2017/2500$, $q_1=2867/1250$, and the right side is

$$
 \frac{6947340332449334593}{986482075092569500000}> \frac{7}{1000}.
$$

This positive value and the sign in (5) are simultaneous. Choose $L$ arbitrarily close to $177/100$ with $2/L$ irrational, retaining both strict inequalities by continuity. Then fix $\rho$ sufficiently small for a positive smooth-profile mean. Neither choice depends on the size of the domain.

### Removing the oscillation

For actual $u_0$ one has

$$
 P=-S_\theta+P_0-\mathsf d\mathcal Z,\qquad
 P_0=\Lambda(qd-\phi_x)-\mathcal D d.
$$

Here $[P_0]=0$ for every $\alpha$, since $[d]=0$, $[d'd]=0$ and the other terms are derivatives of periodic functions. With $u_0=0$ replace $E-|J|$ by a smooth minorant $B_t(\alpha,z')=E-\sqrt{J^2+\zeta^2}$, where $\zeta>0$ is small enough that $[B_t(1,\cdot)]>0$. All parameters except $u_0$ are as in (10), with the actual amplitude $\alpha$.

Choose $\mathcal Z$ so that $\mathsf d\mathcal Z$ approximates $P_0+B_t-[B_t]$ uniformly to any prescribed tolerance, retaining the actual $u_0$ in $P_0$. To do so truncate the Fourier series in $z'$, then divide the nonzero modes $j$ by $i\sin(2\pi j/L)$. These numbers are nonzero by irrationality, and only finitely many are used. The Fourier tail is uniformly small by two integrations by parts, since for fixed $K_0$ all parameters lie in compact sets. Conjugate symmetry gives a real function. All coefficients are smooth in the slow parameters and vanish for $\alpha=0$. This construction is made after $K_0$ has been fixed.

The change from $u_0=0$ in $E,J$ is arbitrarily small for short sectors. This estimate is independent of $K_0$ since those terms contain no $\Lambda$ here. We have proved the lower bound

$$
 P+E-|J|\ \ge\ [B_t(\alpha,\cdot)]-S_\theta-\text{small error}. \tag{12}
$$

The small error can be made less than any fixed positive tolerance by the sector and Fourier choices just described.

## 7. A second profile where $0<T\le4$

Here $\Lambda$ lies between two fixed positive multiples of $K_0$. This permits a different correction, needed in particular where $G$ changes sign.

### Periodic data with a positive mean

Use variables $X,Y$ of period two. Choose nonzero smooth functions $\chi_1,\chi_2$ supported in disjoint small intervals of the $X$ circle, with equal squared integrals. Let

$$
 H_0(X,Y)=B(X)+\chi_1(X)\sin(\pi Y)+\chi_2(X)\cos(\pi Y).
$$

Choose $B'$ of mean zero, equal to $-1/16$ on neighborhoods of the supports and of sup norm below $1/10$. This is possible by making the intervals small and compensating smoothly off them. Scale the two bumps down equally so that $\|(H_0)_X\|_\infty<1/8$ and $-1/10<(H_0)_X<-1/40$ on the supports. Choose $F_0(X)$ periodic with $F_0''=-3$ on these supports, by prescribing a smooth mean-zero second derivative and taking periodic primitives twice.

For amplitude $m\in[0,1]$ and a speed $w>0$ evaluate the coefficients $E,J$ from §5 on the provisional data

$$
 q=1,\quad d_1=0,\quad b=m(H_0)_X,\quad
 \xi=G+wm(H_0)_Y,\quad p=1+m F_0'',\qquad k=Q=0. \tag{13}
$$

At $m=1$ on the two supports $p=-2$ and $\ell=-b\nu$, $\nu=\xi/(1-b^2)$. Directly,

$$
 E\pm J=-\tfrac b2(1\mp b)^2\nu^2 .
$$

Both values are at least a fixed positive multiple of $\xi^2$. The $X$ integral of $(H_0)_Y^2$ is a positive constant independent of $Y$, by the disjoint supports and equal norms. Using $(a_1+a_2)^2\ge a_2^2/2-a_1^2$ and bounded $G$, the contribution on the supports grows at least quadratically in $w$. Off them $(H_0)_Y=0$ and the loss is bounded independently of $w$. Fix a sufficiently large $w$.

Denote normalized integrals by $[\cdot]_X$ and $[\cdot]_x$ in the indicated variables. As before choose a smooth minorant $B_c(m,X,Y,G)=E-\sqrt{J^2+\zeta_c^2}$ of the value from (13), with $[B_c]_X>0$ uniformly at $m=1$. Choose a smooth function $L_c(m)\le [B_c]_X$ uniformly in $Y,G$, positive near one and constant near zero. This follows by compactness, interpolating from a sufficiently negative constant to a positive one inside the neighborhood of positivity.

### Realizing the data by actual sheets

Take an angular and height cutoff $\alpha=\alpha(\theta,\tau)\in[0,1]$ as in §8. Let $m_2(x)$ be two-periodic, zero in a neighborhood of $0\bmod 2$, one off a slightly larger neighborhood, and between zero and one. Set

$$
 m=\alpha m_2(x),\qquad \overline L_c(\alpha)=[L_c(m)]_x .
$$

Make the omitted intervals small enough that $\overline L_c(1)>0$. Use zero-mean periodic primitives defined by

$$
 U_x=L_c(m)-\overline L_c(\alpha),\qquad
 W_X=[B_c]_X-B_c.
$$

In the latter formula $m$ is fixed during integration in $X$. We have $U=0$ at $\alpha=0$ and $W=0$ at $m=0$, since the data at zero are independent of $X,Y$.

Let $\chi(\theta,\tau)$ be one on the support of $\alpha$ in this construction and vanish a little farther out. Set

$$
 D_0=\chi\sin(\pi x/2),\qquad N_*=K_0^2,\qquad
 X=N_*x,\qquad Y=N_* w y .
$$

In the formulas below evaluate $H_0,F_0,W$ at these fast arguments and $W$ also at $m,G$. Define

$$
\begin{aligned}
 H&=S/\Lambda+m H_0/N_*,\\
 \phi&=(D_0^2/2+U)/\Lambda +m F_0/N_*^2,\\
 d&=\frac{D_0}{\sqrt{\Lambda}}
       \left(1+\frac{2W}{N_* D_0^2}\right)^{1/2}.
\end{aligned} \tag{14}
$$

The quotient is zero near the zeros of $D_0$, because the support of $W$ lies where $\chi=1$ and the sine is bounded away from zero. The root is smooth and positive for large $K_0$. Both $\phi,H$ are two-periodic and $d(x+2)=-d(x)$. We can therefore realize all three functions exactly by

$$
 \mathcal F(x+1)=\phi(x)+d(x),\qquad
 \mathcal H(x+1)=H(x),\qquad
 \mathcal Z(x+1)=\Lambda d(x)-\mathcal D d(x).
$$

The last expression is also antiperiodic under $x\mapsto x+2$, so $\mathsf d\mathcal Z=\Lambda d-\mathcal D d$. It follows from the formula in §5 that

$$
 P=\Lambda\partial_x(d^2/2-\phi-H^2/2)-\Lambda H_\theta
   =W_X-U_x-S b-S_\theta+o(1) . \tag{15}
$$

Indeed $\Lambda d^2/2=D_0^2/2+W/N_*$, so its first term cancels the corresponding term of $\Lambda\phi$. Differentiating $W/N_*$ gives $W_X$ and an $O(1/N_*)$ term from $m_x$. The fast part of $\Lambda\phi$ costs $O(K_0/N_*)$. The cross term in $\Lambda H H_x$ is exactly $Sb$, and the remaining fast products and angular derivatives cost $O(K_0/N_*)$ for fixed angular cutoffs.

For $\nabla=(\partial_x,\partial_y)$ the same formulas give, uniformly,

$$
 \nabla H=m((H_0)_X,w(H_0)_Y)+o(1),\qquad
 \nabla^2\phi=
 \begin{pmatrix}mF_0''&0\\0&0\end{pmatrix}+o(1),\qquad
 \|d\|_{C^1_{x,y}}=O(K_0^{-1/2}).
$$

In the last bound a first derivative of the fast $W$ is offset by $1/N_*$. Also $\phi_x=O(1/K_0+1/N_*)$. Thus the small-slope assumption of §3 holds for large $K_0$. The actual $E,J$ agree with the data (13) up to $o(1)+O(|u_0|)$, with the coefficient of $|u_0|$ bounded independently of the eventual sector length as $K_0\to\infty$. These estimates hold for fixed cutoffs when taking $K_0$ large.

Using (15) and the equations for $W,U$ yields

$$
 P+E-|J|\ge\overline L_c(\alpha)-S_\theta
                   -C(|S|+|u_0|)-o(1). \tag{16}
$$

This also covers a region where $\chi$ is fading and $\alpha=0$. Prescribing $d^2$ in (14) redistributes the mean while the first derivatives of $d$ tend to zero.

## 8. Joining the profiles and choosing the parameters

Here is the detailed choice to get a strict lower bound on the whole unbounded cone. Inactive portions have only $\mathcal H=S/\Lambda$. They give $P+E-|J|=-S_\theta-3G^2/2$. Choose a smooth function $l:[0,1]\to[-C,\lambda_*]$ with $\lambda_*>0$, equal to $\lambda_*$ near one and to $-C$ near zero, satisfying

$$
 l(\alpha)\le\min\{\overline L_c(\alpha),[B_t(\alpha,\cdot)]\},
 \qquad -C\le -3\sup|G|^2/2 .
$$

As in §7 this is possible by simultaneous positivity at one and boundedness elsewhere. Enlarge $C$ to exceed $\lambda_*$. All these choices precede the angular partition.

Use $M_*$ equal sectors of length $d_*=2\pi/M_*$. Pick a small fraction $\beta>0$. In each fully active sector take the amplitude equal to one on the middle $1-2\beta$ fraction and smoothly reduce it to zero near the two ends, with a nonempty strip where even the larger cutoff $\chi$ vanishes. Use identical rescaled cutoffs in all sectors. More precisely, for $T\le2$ use §7 in every sector. In $2<T<4$ change one sector at a time from §7 to §6 on successive disjoint time intervals, using smooth cutoffs flat at their endpoints. In a sector first take the central amplitude down to zero, then $\chi$ down to zero, then raise the traveling amplitude from zero to one times the angular cutoff. Only one sector is changing at any time. The two active formulas never overlap. For clarity, the $\chi$ used here is the product of an angular cutoff equal to one on the support of the angular amplitude and a height cutoff equal to one until after the central amplitude has reached zero. Let $\alpha$ denote the amplitude of the active formula, zero when neither is present. Both use exactly the same angular amplitude on sectors that have completed or have yet to start the transition. Choose a brief interval of zero amplitude on either side of the change of formula so that the resulting profiles are smooth.

For $T\ge4$ all sectors use §6. Multiply the widths of the angular transition strips by a smooth factor $j(\Lambda)$ comparable to $\min(1,\Lambda)$, equal to $1$ for $\Lambda\ge1$, equal to $\Lambda$ for $\Lambda\le1/2$ and at most $1$. Here $K_0$ is taken large enough that $j=1$ on $T\le4$. This way the angular cost of turning off the fast wave tends to zero as $\Lambda\to0$.

Use the normalized angular mean $A(\tau)=(2\pi)^{-1}\int_0^{2\pi}l(\alpha(\theta,\tau))\,d\theta$. Then

$$
 A(\tau)\ge \lambda_*-(C+\lambda_*)(2\beta+1/M_*)\ge \lambda_*/2
$$

by choosing $\beta$ small and $M_*$ large. Starting at a sector boundary define

$$
 S(\theta,\tau)=\int_0^\theta \big(l(\alpha(\vartheta,\tau))-A(\tau)\big)\,d\vartheta .
$$

This is periodic. The sector integrals of $l(\alpha)$ are identical except possibly for one sector, so $|S|\le 6C d_*$ uniformly. To see this, the common sector mean differs from the global mean by at most $2C/M_*$. Sum the completed ordinary sectors, then allow $2Cd_*$ each for the exceptional sector and for a partial sector. Also $|u_0|\le(1+\sup|G|)d_*/2$.

When $\Lambda$ is small, $S=O(d_* j(\Lambda))$ by identical sectors and the support of $l(\alpha)-\lambda_*$. Pure $\tau$ derivatives of positive order obey this bound too, since the strip widths have bounded logarithmic derivatives and the differentiated nonconstant cutoffs are supported in these strips. The same reasoning works for any fixed finite order. For angular derivatives of order $k\ge1$ use $S_\theta=l(\alpha)-A$ and differentiate the rescaled cutoffs $k-1$ more times, at cost $O((d_* j)^{1-k})$. It follows that $S/\Lambda$ and all required derivatives under $\partial_\tau,\Lambda\partial_\theta$ stay bounded. The other slow coefficients of the traveling profiles satisfy the same scaled derivative bounds, by the cutoff widths, the finite Fourier formula, and bounded logarithmic derivatives of $\Lambda$. On $T\le4$ the estimates follow from fixed cutoffs and $\Lambda\asymp K_0$, including as $T\to0$. At the sector seams the fast profiles vanish in the prescribed strips. Thus (2) has the global uniformity used in §§2–4.

First make $M_*$ large enough that the errors involving $u_0,S$ in (12) and (16) are less than $\lambda_*/12$. Then fix $K_0$ sufficiently large for the $o(1)$ error and the slope condition of §7. Finally take the finite Fourier truncation to error below $\lambda_*/12$. The remaining estimates imply

$$
 P+E-|J|\ \ge\ l(\alpha)-S_\theta-\lambda_*/4
              = A(\tau)-\lambda_*/4\ge\lambda_*/4 .
$$

This proves (9). For each fixed $n$ choose $\eta>0$ sufficiently small that (8) and (9) contradict each other and that the preceding localization estimates hold. In particular the integrality step $\langle s\rangle=0$ is taken after fixing $n$. We may and do take $e=\eta^3<1/2$. No tuple satisfying (1) can lie on the two sheets at any height or positive scale.

## 9. From the unbounded sheets to a compact smooth three-ball

At fixed $\theta$, both horizontal radii in (2) have derivative $1+O(\eta^2)$ in $R_0$. Indeed $x_{R_0}=u_0/h$ and $y_{R_0}=1/h$, while $h_{R_0}=Gh/R_0$. The scaled derivatives established in §8 give the bound. Thus both radii are strictly increasing onto $(0,\infty)$, and the closed region is between two height graphs over the horizontal plane, meeting continuously at the origin. At $T=1$ there is a closed physical ball of radius two in its interior for small $\eta$. For instance center the ball at $r=R_0$ there. Throughout the ball $|R_0-r|\le2D$ by the Lipschitz bound and the two right sides of (2) are uniformly close to $\pm3$.

Now fix $\varepsilon>0$. Cut off at horizontal radius $B$ and include the origin. A configuration involving the origin would have $R\ge R_0/\eta$ from the axial displacement, contrary to the first localization bound $R\le C R_0$ (the endpoint radius bound holds at zero as well). If any endpoint is on the added vertical wall, the center has $R_0$ comparable to $B$, by (3) and $h/R_0=O(\eta^2)$. Then $R\le C h(T)$ tends uniformly to zero as $B\to\infty$. Choose $B$ so large that the radius-two ball is retained and all wall configurations have $R<\varepsilon$. Configurations involving neither added piece have already been excluded.

For a direct smoothing, write $m_0,b_0$ for the midpoint and half-difference of the heights over the closed horizontal disk. They are continuous and $b_0\ge0$. Approximate uniformly by smooth $m_j,b_j$ with $b_j>0$ by extending radially outside the disk, convolving, and adding a small positive constant to the latter. Map the closed unit three-ball by

$$
 (U,s)\longmapsto
 \left(BU,\ m_j(BU)+b_j(BU)\frac{s}{\sqrt{1-|U|^2+1/j}}\right).
$$

The inverse recovers $U$ first and is smooth. Every cluster point of the boundaries is on a height graph, at the origin or on the wall. The interior radius-two ball persists by uniform convergence on compact subsets of the open disk. A failure for arbitrarily large $j$ would yield by compactness a tuple with $R\ge\varepsilon$ on the truncated boundary. Indeed the endpoints remain bounded, and the trace in (1) bounds $R$ above. All the moment and length inequalities pass to the limit. Choose one such smooth closed three-ball $S_3$ excluding (1) for $R\ge\varepsilon$.

## 10. Lifting to dimension $n$

Set $\delta_n=e/(2n)$. If $U_*$ is the square matrix with columns the unit directions in the question, the off-diagonal bounds imply

$$
 \|U_*^{\mathsf T}U_*-I_n\|\le(n-1)\delta_n<e.
$$

This follows from the row sum bound on a symmetric matrix. The same holds for $U_*U_*^{\mathsf T}$ by equality of the eigenvalues, or by conjugating with the invertible $U_*$. Compression to the first three coordinates gives the moment bound (1) for the projected half-chords of length at most $R$. This already finishes $n=3$.

For $n>3$ translate $S_3$ so the radius-two ball is centered at zero. Let $F$ be a diffeomorphism of the closed unit three-ball onto $S_3$, and set $D_*=\max_{p\in S_3}|p|$. Choose $0<\omega<1$ with $\sqrt n\,\omega D_*<\varepsilon$. On the closed unit $n$-ball, with coordinates $(X,V)\in\mathbb R^3\times\mathbb R^{n-3}$, write $s=|V|^2$ and use

$$
 (X,V)\longmapsto \big(g(s)d_*(s)F(X/d_*(s)),\ L_* V\big).
$$

Here $d_*(s)=\sqrt{1-s}$ up to $1/2$, then is smoothly continued to $1$ by $3/4$, with $\sqrt{1-s}\le d_*\le1$. One can interpolate by a smooth convex combination of $\sqrt{1-s}$ and $1$. Choose $g(s)=(1-s)^{-1/2}$ up to $1/4$, $g=\omega$ from $1/2$ on, by a smooth convex combination. This is a diffeomorphism onto its image, recovering $V$ first. For $s\le1/2$ the slice is $\lambda(s)S_3$ with $0<\lambda(s)=g(s)\sqrt{1-s}\le1$, and the slice of the boundary is $\lambda(s)\partial S_3$. For $s\ge1/2$ the first component has norm at most $\omega D_*$. The central slices give an interior closed unit ball for large $L_*$.

If a forbidden configuration existed along $L_*\to\infty$, compression and the trace would give $3(1-e)R^2\le nD_*^2$. Pass to a converging subsequence of the first three coordinates of the endpoints, their radii $R\ge\varepsilon$, and the scaled last coordinates. All the scaled last coordinates have a common limit $V$ because the radii are bounded. If $|V|^2\ge1/2$, continuity and the trace with $\omega D_*$ give a contradiction to $R\ge\varepsilon$. Otherwise divide the limiting projected endpoints and radius by $\lambda(|V|^2)\le1$. This yields (1) on $\partial S_3$ with radius at least $\varepsilon$, again impossible. The interior of the image for sufficiently large $L_*$ is the required $K$.

As an example, in dimension four the leading angular signs consist of two plus and two minus signs. All the axial variance could in principle occur at the two plus signs. The use of $E-|J|$ in (9) explicitly allows this extreme case, as well as every intermediate division of the variance. The argument never requires the projected directions to be distinct.

## 11. A quantitative refinement in the dimension

There is a way to make the dependence on $n$ explicit up to one universal factor. I obtain

$$
                  \delta_n=\frac{c}{n^2}\qquad(n\ge3) \tag{17}
$$

for some absolute $c>0$. This section strengthens the fixed-$n$ argument. The profiles from §§6–8 are fixed once, including all cutoffs and the finite Fourier truncation. None of them uses the number of chords. We use those profiles also for odd $n$.

Put $0<\kappa<1$, $\eta=\kappa/\sqrt n$ and $e=\kappa\eta^2$. We need the exclusion for all $n\ge3$ once $\kappa$ is sufficiently small. Constants in this section are independent of $n,\kappa$. We redo the estimates which previously used $n$ as a fixed constant. The typical length and the maximum length must be kept separate. Write

$$
 W_0=R/\sqrt n,\qquad \langle |w|^2\rangle\le 3(1+e) W_0^2,\quad
 \max_i|w_i|\le\sqrt n\,W_0 .
$$

### Localization with absolute constants

The horizontal bound gives $W_0\le C R_0$ and $R_{0,\pm}/R_0=1+O(\kappa)$, so the endpoint widths are comparable uniformly. In the squared-radius difference from §2 the mixed moment is now bounded by $e W_0^2$ and $\langle |w_z|\rangle\le C W_0$. Thus

$$
 \eta(1-e)W_0^2\le C e W_0^2+C h W_0 ,
$$

giving $W_0\le Ch/\eta$. Choose an index with $|w_i|\le C W_0$ by the trace bound. Its distance to the center shows $r_o/R_0=1+O(\eta)$. Apply the inequality $|w_r|\le C(\eta |w_z|+h)$ from the same squared-radius difference in mean square to get $W_0\le C h$. Using the short chord again gives $r_o=R_0+O(h)$.

The whole neighborhood reached by the chords has radius at most $C\sqrt n\,h$. Its relative horizontal size is $O(\sqrt n\,\eta^2)=O(\kappa\eta)$, and $h$ stays comparable throughout it. Hence the gradient estimate of §2 holds there. If all pairs join equal labels, then

$$
 |w_r-\eta w_z|\le C(\eta^2+\sqrt n\,\eta^2)|w| .
$$

Averaging the squares contradicts (1) for small $\kappa$. For any pair the error in reading the half-sum of the two labels from the center is bounded by

$$
 C\frac{h}{R_0}\left(1+\frac{|w_i|^2}{h^2}
                             +\eta\frac{|w_i|}{h}\right)\le C'\kappa^2 .
$$

Here the three terms come respectively from the bounded profiles, the quadratic error in the horizontal radius, and the variation of $h$. Thus the half-sums are all the same integer and that integer must be zero. Using the pair with $|w_i|\le C W_0\le C^\prime h$ in this estimate gives $A_0=O(1)$. This step avoids the need for a dimension-independent lower bound on $R/h$.

To get a uniform bound on $t$, use the exact horizontal radius formula. Let $a_\pm=r_o\pm w_r$ and $r_\pm=\sqrt{a_\pm^2+h^2t^2}$. Then $a_\pm,r_\pm$ are comparable to $R_0$ and

$$
 R_{0,\pm}-r_\pm=\frac{h^2}{R_0}A_0\pm Dhu
                         -\frac{h^2t^2}{r_\pm+a_\pm}.
$$

The sum of the two right sides of (2) is $O(h^2/R_0)$ since $\eta |w_i|/h=O(\kappa)$ and the leading widths have opposite signs. Positivity of both denominators now gives $|t|\le C$. Subtraction gives $u=1+O(\eta^2)$. In particular the three mean squares are $1+O(\eta^2)$ as before, their pairwise differences and the mixed moments are $O(e)$, and $\max|v_i|\le C\sqrt n$.

### Averaging the remainders before using integrality

Set $b_i^*=1+|v_i|$. We have

$$
 \eta \max b_i^*\le C\kappa,\qquad
 \langle(b_i^*)^2\rangle\le C,\qquad
 \langle(b_i^*)^3\rangle\le C\sqrt n .
$$

In (4) the individual errors are $O(\eta b_i^*)$. The threshold estimates of §3 and boundedness of $t$ imply, with the quotient at $t=\pm1$ understood by continuation on the corresponding branch,

$$
 \Psi(t)-1-2\phi=D_i(t^2-1),\qquad 0<c_1\le D_i\le C_1 .
$$

The upper bound follows from the bounded first derivatives and comparison to the closer of $\pm1$. Divide (4) after subtracting $1+2\phi$ by $D_i$ and average. Since $\langle t^2-1\rangle=O(\eta^2)$, $\langle b_i^*\rangle=O(1)$ and $\langle D_i^{-1}\rangle\ge 1/C_1$, we get $2A_0-1-2\phi=O(\eta)$ and then

$$
 |\Delta_i|\le C\eta b_i^* .
$$

The expansions (6)–(7) now have individual remainders $O(\eta^3(b_i^*)^3)$. To check this, the first-order displacements in the fast Taylor variables about $x\pm s,y$ are $O(\eta b_i^*)$ and the displayed second-order displacements are $O(\eta^2)$. In the expansion of $x,y$ the second derivatives in $R_0$ contribute at most $C\eta^2(h/R_0)(b_i^*)^2$. The mixed change of $R_0/h$ and angle is $O(\eta^3 b_i^*)$. The slow $\tau$ and relative prefactor errors are $O(\eta^3\Lambda b_i^*)$. The quadratic remainder in the leading width, after division by $h^2/R_0$, is $O(\eta^2(h/R_0)(b_i^*)^2)$. In the horizontal radius formula both $u,t$ are bounded, and the omitted term from $\eta v$ in the denominator after scaling costs $O(\eta^3 b_i^*)$. These bounds and the bounded third derivatives give the stated remainders. In (6) one also retains the direct uniform bound $u-1=O(\eta^2)$.

At this point $O(\eta)$ for $\langle s\rangle$ would be inadequate. First use the linear equation

$$
 \Delta_i=\frac{\lambda}{2(sq+b)}-\eta m_s v_i
                      +O(\eta^2(b_i^*)^2).
$$

The mixed moments and the mean of $\Delta^2$ imply $\langle v\rangle=O(\eta^2)$, $\langle sv\rangle=O(\eta)$ and $\langle s\Delta\rangle=O(\eta^2)$. Multiplying by $s$ and averaging gives $\lambda=O(\eta^2)$ even without any cancellation of signs, since

$$
 \frac{s}{sq+b}=\frac{1}{q+sb}\ge c_2>0 .
$$

Now averaging the same linear equation without $s$ gives $\langle\Delta\rangle=O(\eta^2)$. The normal-angular mixed moment therefore gives $|\langle s\rangle|\le C\eta^2$. The integer $|\sum s_i|$ is at most $Cn\eta^2=C\kappa^2<1$. This proves the required exact balance.

Finally $\langle sv\rangle=\eta\langle m_s v^2\rangle+O(\eta^2\sqrt n)$ by the linear equation and the bound for the third absolute moment. Solving (7) to second order incurs $O(\eta^3(b_i^*)^3)$ per index, since $\Delta_i+\eta m_s v_i=O(\eta^2(b_i^*)^2)$. Substitution as in §5 gives a total averaged error before division by $\eta^2$ of at most $C(e+\eta^3\sqrt n)$. Thus (8) holds with error $O(\kappa)$, contradicting the fixed margin (9) for a sufficiently small absolute $\kappa$. This completes the uniform estimate.

For truncation and lifting one can again fix $n$. The origin is excluded by $R\le C\sqrt n R_0$ and $\eta\sqrt n=\kappa$, and the wall bound $R\le C\sqrt n h$ still tends to zero. No further change to $e$ is required. Taking $c=\kappa^3/2$ gives (17). No numerical lower bound on the absolute constant is asserted.

## 12. The remaining planar question

For $n=2$, put $d=|u_1\cdot u_2|$. The four points form a rectangle since the diagonals have equal lengths and bisect each other. The side lengths are $R|u_1+u_2|$ and $R|u_1-u_2|$, so their larger-to-smaller ratio is

$$
                  \sqrt{\frac{1+d}{1-d}} .
$$

Thus a fixed $\delta_2>0$ asks to make *all* rectangles in a fixed interval of shapes small. The compression argument needs a third direction. In fact a two-vector sum in three dimensions has rank at most two and cannot satisfy (1) with $e<1$. The proof above therefore says nothing decisive about the plane.

One useful check on candidate examples is the following. Suppose four boundary segments tend to four coordinate rays on a common nontrivial interval of positive radii. More precisely, fix $r>0$ in the interior of that interval and suppose the four segments admit affine parametrizations $p_{j,k}(t)$ on $[r-h_*,r+h_*]$ converging uniformly to $t e_j$, with $0<h_*<r$ and

$$
 e_0=(1,0),\quad e_1=(0,1),\quad e_2=(-1,0),\quad e_3=(0,-1).
$$

Then there are exact rectangles of circumradius tending to $r$ and $d$ tending to zero. Indeed fix $p_0=p_{0,k}(r)$ and let $p_1=p_{1,k}(t)$. Solve $p_0+p_2=p_1+p_3$ linearly for the parameters of $p_2,p_3$ on their supporting lines. At the limit the two unknowns are $r,t$, and the coefficient matrix is invertible. On the smaller interval $|t-r|\le h_*/2$ the solutions consequently lie on the segments for large $k$. The continuous function

$$
 |p_0-p_2|^2-|p_1-p_3|^2
$$

converges uniformly to $4(r^2-t^2)$, so it has a zero there, and every such zero tends to $r$. This proves the assertion using just linear algebra and the intermediate value theorem. For example one can take $r=1$ whenever the limiting radial segments cover $[1/2,3/2]$. The argument applies even if each individual curve has only tiny exact squares.

This leaves open whether a completely different sequence of smooth planar disks can do what is required. I do not have a proof or a counterexample in dimension two.

