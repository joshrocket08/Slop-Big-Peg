# A counterexample to macroscopic contact isotropy

## Abstract

In each dimension $n\ge3$ we construct smooth domains diffeomorphic to a ball, containing the closed unit ball, on which the radii of all sufficiently isotropic families of antipodal boundary contacts tend uniformly to zero. The tolerance is fixed and the contacts may carry arbitrary probability weights. The construction uses a rotating section of a tube. Its displacement and its deformation give a fourth-order compatibility condition with a strict sign. Only two transverse coordinates enter the calculation. A slow change of scale then permits the tube to be closed at arbitrarily small cost in radius.

## 1. The assertion

For a bounded domain $\Omega\subset\mathbb{R}^n$, let $U_\Omega(c,R)$ be the set of unit vectors $e$ for which $c+Re$ and $c-Re$ both belong to $\partial\Omega$. Write

$$
D_\Omega(c,R)=
 \inf\big\{\lVert nA-I_n\rVert _{\mathrm{op}}:
     A\in\operatorname{conv}\{ee^{\mathsf T}:e\in U_\Omega(c,R)\}\big\},
$$

with value $+\infty$ for the empty set. We use the Euclidean operator norm. The conjecture asks whether, for every fixed $n$ and $0<\tau<1$, a radius with $D_\Omega(c,R)\le\tau$ can always be found above a fixed positive multiple of the inradius.

### Theorem 1.1

Let $n\ge3$. Set

$$
M=10^{40}n,\qquad s=M^{-2000},\qquad \tau_n=s^6 . \tag{1.1}
$$

For every $0<\varepsilon<1$ there is a bounded $C^\infty$ domain $\Omega_\varepsilon\subset\mathbb{R}^n$ containing the closed unit ball, with closure diffeomorphic to the closed $n$-ball, such that

$$
D_{\Omega_\varepsilon}(c,R)\le\tau_n
               \quad\Longrightarrow\quad R<\varepsilon .
$$

In particular the conjecture is false already in dimension three. The construction gives no conclusion in dimension two. The exponents in (1.1) serve only to make all parameter choices explicit.

Write $m=n-1$ and use coordinates in $\mathbb{R}^m\times\mathbb{R}$. A half-chord $w=(u,t)$ has length $R$, and we orient it so that $t\ge0$. Angular brackets denote a probability average over the half-chords. The moment condition is

$$
\left\|\langle ww^{\mathsf T}\rangle -\frac{R^2}{n}I_n\right\|_{\mathrm{op}}
              \le s^6\frac{R^2}{n}. \tag{1.2}
$$

The inequality $D_\Omega(c,R)\le s^6$ holds if and only if one can choose contacts and weights satisfying (1.2). Indeed the contact set is compact. The moment hull is compact as well, since an affine dependence removes a point from any convex combination of more than $1+n(n+1)/2$ matrices. To do so, add a multiple of the dependence to the weights until one reaches zero. The resulting hull is the image of a finite power of the contact set times a compact simplex. Changing the sign of an individual chord preserves its contribution.

### Outline

On the round cylinder of transverse radius $\sqrt m$, exact isotropy forces the center onto the axis. In fact, if $p$ is its transverse coordinate, then $p\cdot u=0$ for every chord, whereas $\langle uu^{\mathsf T}\rangle$ is positive definite. It follows that $|u|^2=m$, and taking traces gives $R^2=n$ and $t=1$. Thus the two ends of each chord sample sections separated by two units of height.

We displace the section along a helix of amplitude $O(s)$ and deform it by polynomials of orders $s^2,s^3,s^4$. The difference of the two endpoint equations initially contains an unknown translation of the center. At order two we leave a trace-free quadratic in that difference. It has zero mean under isotropy, but it determines how the translation enters at order four. After the cubic and quartic corrections, the remaining polynomial is

$$
F(q)=1-2h\omega q+\left(\frac18-\frac{h\omega}{2}\right)q^2,
 \qquad q=u_1^2+u_2^2,\qquad
 \omega=\frac{\pi}{3},\quad h=\cot\omega=\frac1{\sqrt3}. \tag{1.3}
$$

The contact equations will require $\langle F(q)\rangle$ to be small. But $\langle q\rangle$ is close to two and $h\omega>1/2$. In dimension three $q$ itself is close to two and $F(2)=3/2-2\pi/\sqrt3$. In higher dimensions the negative coefficient of $q^2$ suffices.

## 2. The rotating section

Let $\mathcal{R}_\theta$ rotate the first two coordinates through $\theta$, fixing the rest, and put $a=e_1/\sin\omega$. For polynomials $g,j,k$ in those two coordinates, set

$$
f_s(X)=s^2g(X)+s^3j(X)+s^4 k(X), \tag{2.1}
$$

$$
\mathcal{F}_s(X,z)=|\mathcal{R}_{-\omega z}X-sa|^2-m
                 -f_s(\mathcal{R}_{-\omega z}X-sa). \tag{2.2}
$$

We use the part of $\mathcal{F}_s=0$ near the round cylinder. The transformation $(X,z)\mapsto(\mathcal{R}_{\omega b_0}X,z+b_0)$ preserves this equation and lets us place the center at height zero. We first give the three polynomials. The endpoint equations in Section 3 explain the choice. The appendix lists their coefficients for direct use.

For a polynomial $P$ write

$$
\mathcal{C}_t P(u)=\frac{P(\mathcal{R}_{-\omega t}u)+P(\mathcal{R}_{\omega t}u)}2,\qquad
 \mathcal{D}_t P(u)=\frac{P(\mathcal{R}_{-\omega t}u)-P(\mathcal{R}_{\omega t}u)}2 .
$$

Omission of the subscript means $t=1$. With $x=u_1,y=u_2$, put $\mathcal{L}=\omega(y\partial_x-x\partial_y)$. Thus $\partial_t\mathcal{C}_t P=\mathcal{L}\mathcal{D}_t P$ and $\partial_t\mathcal{D}_t P=\mathcal{L}\mathcal{C}_t P$. We also use the circular average

$$
[P](u)=\frac1{2\pi}\int_0^{2\pi}P(\mathcal{R}_\theta u)\,\mathrm{d}\theta .
$$

We use this average only to choose the section. The probability average $\langle \cdot\rangle$ in (1.2) need have no rotational symmetry.

The half-sum and half-difference of the two displacements before multiplication by $s$ are

$$
b_t=\frac{\cos(\omega t)}{\sin\omega}e_1,\qquad
 d_t=\frac{\sin(\omega t)}{\sin\omega}e_2.
$$

Denote their values and derivatives at one by

$$
\begin{array}{llll}
 b=h e_1,&L=b'_1=-\omega e_1,&K=b''_1=-\omega^2 b,&Z=b'''_1=-\omega^2 L,\\
 d=e_2,&J=d'_1=h\omega e_2,&H=d''_1=-\omega^2d.&
 \end{array} \tag{2.3}
$$

Here the subscript $1$ on a derivative denotes evaluation at $t=1$.

### The quadratic term

Set $\ell=x^2-y^2$ and

$$
g=\frac{2xy-\omega\ell}{\sin(2\omega)},\qquad
 B=\mathcal{C} g=-h(2xy-\omega\ell),\qquad G=\mathcal{D} g=-2\omega xy-\ell . \tag{2.4}
$$

Both $B$ and $\ell$ have trace zero. Define

$$
\begin{aligned}
r&=\frac{n}{m}(1-2h\omega),\qquad T=-u\cdot d=-y,\\
 U&=\tfrac12\big(r+1-2T u\cdot J-B-T^2\big),\\
 P_2&=-TL,\qquad P_3=-UL-\tfrac12T^2 K.
\end{aligned} \tag{2.5}
$$

### The cubic term

Choose the odd polynomial $j$ of degree at most three by

$$
\mathcal{C} j=2u\cdot P_3-2d\cdot P_2-T\mathcal{L} B+\nabla G\cdot d . \tag{2.6}
$$

This is explicit. On the angular frequencies $1,3$ the operator $\mathcal{C}$ multiplies by $\cos\omega=1/2$ and $\cos(3\omega)=-1$, respectively. Next put

$$
\begin{aligned}
V={}&-Uu\cdot J-\tfrac12 T^2u\cdot H+T d\cdot J
 -\tfrac12 T\mathcal{L} G+\tfrac12\nabla B\cdot d-\tfrac12\mathcal{D} j-TU ,
 \\
 P_4={}&-VL-TU K-\tfrac16 T^3 Z .
\end{aligned} \tag{2.7}
$$

### The quartic term

Define the even polynomial

$$
\begin{aligned}
\mathcal{W}={}&2u\cdot P_4-2d\cdot P_3-2T J\cdot P_2
           -U\mathcal{L} B-\tfrac12 T^2\mathcal{L}^2G \\
 &+T\nabla(\mathcal{L} B)\cdot d+T\nabla G\cdot J-G(d)-\nabla B\cdot P_2
             \\
 &-T\mathcal{L}\mathcal{D} j+\nabla(\mathcal{C} j)\cdot d .
\end{aligned} \tag{2.8}
$$

Take $k$ of degree at most four with

$$
\mathcal{D} k=\mathcal{W}+U\ell-[\mathcal{W}+U\ell],\qquad [k]=0 . \tag{2.9}
$$

On angular frequency $a_0=2,4$ the operator $\mathcal{D}$ sends $\cos(a_0\theta)$ to $\sin(a_0\omega)\sin(a_0\theta)$ and $\sin(a_0\theta)$ to $-\sin(a_0\omega)\cos(a_0\theta)$. The sines have absolute value $\sqrt3/2$. This determines $k$ uniquely among even polynomials, preserving each homogeneous degree.

### Lemma 2.1

As polynomials in $u$, one has $[\mathcal{W}+U\ell]=F(x^2+y^2)$ with $F$ as in (1.3).

### Proof

The terms containing $\mathcal{D} j$ in the average cancel since $\mathcal{L} T=-u\cdot L$ and

$$
[(u\cdot L)\mathcal{D} j-T\mathcal{L}\mathcal{D} j]=-[\mathcal{L}(T\mathcal{D} j)]=0 .
$$

Thus it suffices to use (2.6) directly. For clarity, the following table gives the individual averages. Write $q=x^2+y^2$.

$$
\begin{array}{l|l}
\text{Summand}&\text{Circular average}\\ \hline
 2u\cdot P_4-T\mathcal{L}\mathcal{D} j &-h\omega q+(-2\omega^2/3+h\omega/4)q^2\\
 -2d\cdot P_3-2T J\cdot P_2 &0\\
 -U\mathcal{L} B &(\omega^2/6-h\omega/4)q^2\\
 -T^2\mathcal{L}^2G/2 &\omega^2q^2/2\\
 T\nabla(\mathcal{L} B)\cdot d & 2h\omega q\\
 T\nabla G\cdot J &-h\omega q\\
 -G(d)&-1\\
 -\nabla B\cdot P_2 &-h\omega q\\
 \nabla(\mathcal{C} j)\cdot d &2-h\omega q\\
 U\ell &(1/8-h\omega/2)q^2
\end{array}
$$

For example, $U=(r+1+(2h\omega-1)y^2+2hxy-h\omega\ell)/2$. Using $[y^2\ell]=-q^2/4$ and $[\ell^2]=q^2/2$ gives the last row. For the first row one may drop the term $-\mathcal{D} j/2$ from $V$ by the cancellation above. The part of the resulting $2u\cdot P_4$ even in both $x$ and $y$ is

$$
-2h\omega x^2+
          (2h\omega-16\omega^2/3)x^2y^2 .
$$

All entries follow by expansion with $[x^2]=[y^2]=q/2$, $[x^4]=[y^4]=3q^2/8$, $[x^2y^2]=q^2/8$ and zero average for each monomial odd in either variable. Adding the rows proves the claim. $\square$

### The role of the trace-free term

For comparison, replace $2xy$ in the numerator of $g$ by $2\gamma xy$, and replace the residual $\ell$ in $G$ and in (2.9) by $\gamma\ell$, leaving $-\omega\ell$ in $g$ unchanged. Then the circular average in Lemma 2.1 becomes $\gamma F(q)$. Indeed $U,P_3,j$ are affine in $\gamma$, so the average is of degree at most two in $\gamma$. Under $(x,y,\gamma)\mapsto(x,-y,-\gamma)$, the polynomials $B,U,\mathcal{C} j$ are invariant, while $T,G,V$ change sign. Substitution in (2.8) shows that $\mathcal{W}+U\gamma\ell$ changes sign. Thus the average is odd in $\gamma$, proving the assertion. In particular, canceling the quadratic term completely would lose the fourth-order mean on which the argument depends.

## 3. The local exclusion

The following formulation allows small errors in the boundary equations. The factor $R$ in the second error is important for very short chords.

### Proposition 3.1

Suppose $|p|\le 5\sqrt n$, $0<R\le5\sqrt n$, and $w=(u,t)$ are half-chords of length $R$ satisfying (1.2), with $t\ge0$. Put

$$
\mathcal{A}=\frac{\mathcal{F}_s(p+u,t)+\mathcal{F}_s(p-u,-t)}2,\qquad
 \mathcal{B}=\frac{\mathcal{F}_s(p+u,t)-\mathcal{F}_s(p-u,-t)}2 .
$$

It is impossible that all the half-chords satisfy

$$
|\mathcal{A}|\le s^6,\qquad |\mathcal{B}|\le s^6 R . \tag{3.1}
$$

In the proof, $O_i(s^a)$ denotes a scalar, vector or matrix of norm at most $M^i s^a$, with $M$ as in (1.1). The large margins in these indices allow us to track the remainders without optimizing them.

### Size bounds

All the scalar and vector polynomials of Section 2, including $\mathcal{W}$ and $k$, have sum of absolute coefficients less than $M$. Here and below a vector polynomial can be bounded by summing over its components. To see the bound, the coefficient norm is submultiplicative, a derivative costs at most $4$ and $\mathcal{L}$ costs at most $8$ in these degrees. A rotation costs at most $4$, by expanding each monomial. Projecting to either nonzero angular frequency of a fixed parity costs at most $8$, by integrating rotations against twice a cosine. The inverse of $\mathcal{C}$ on the odd polynomials and the inverse of $\mathcal{D}$ on the even polynomials of zero circular mean each cost at most $100$ by the same integral formulas with cosines or sines. In order, (2.4)–(2.9) then give bounds $10^3$ for $g,B,G,U,P_2,P_3$, $10^8$ for $j$, $10^{11}$ for $V,P_4$, $10^{16}$ for $\mathcal{W}$ and $10^{20}$ for $k$. In particular, on $|X|\le M$ the polynomials $g,j,k$ and their first two derivatives are bounded by $M^8$. Directly from (2.2), uniformly in real $z$,

$$
\|\mathcal{F}_s(X,z)-(|X|^2-m)\|_{C^1(|X|\le M,\,z\in\mathbb{R})}
                    \le M^{10}s , \tag{3.2}
$$

where the derivatives include the height derivative.

### Determination of the center and the radius

Assume (3.1). By integrating the error in (3.2) over each chord we get $|2p\cdot u|\le 2M^{10}sR$. On the other hand, for any $\xi\in\mathbb{R}^m$,

$$
\langle (\xi\cdot u)^2\rangle \ \ge\ (1-s^6)\frac{R^2}{n}|\xi|^2 . \tag{3.3}
$$

Taking $\xi=p$ gives $|p|\le M^{12}s$. The sum equation now gives $|u|^2=m+O_{15}(s)$. The transverse trace in (1.2) and $t^2=R^2-|u|^2$ yield

$$
R^2=n+O_{17}(s),\qquad t=1+O_{19}(s). \tag{3.4}
$$

In particular, even arbitrarily short chords are covered by the argument.

Put

$$
Y=u-sd_t,\qquad P=p-sb_t,\qquad
     f_+=f_s(\mathcal{R}_{-\omega t}(Y+P)),\quad
     f_-=f_s(\mathcal{R}_{\omega t}(-Y+P)).
$$

The vectors from the two displaced axes to the endpoints, in fixed coordinates, are $Y+P$ and $-Y+P$. The exact equations are therefore

$$
\mathcal{A}=|u|^2-m-2s u\cdot d_t+s^2|d_t|^2+|P|^2-\tfrac12(f_++f_-), \tag{3.5}
$$

$$
\mathcal{B}=2Y\cdot P-\tfrac12(f_+-f_-). \tag{3.6}
$$

Since $Y-u=O_1(s)$, $P=O_{13}(s)$ and $b_t-b=O_{20}(s)$, (3.6) gives $u\cdot(p-sb)=O_{23}(s^2)$. By (3.3) we can write

$$
p=sb+s^2v,\qquad |v|\le M^{25},\qquad P=O_{26}(s^2). \tag{3.7}
$$

The first approximation to (3.5) is $|u|^2=m+2s u\cdot d+O_{25}(s^2)$. From $\langle tu\rangle =O_2(s^6)$ and (3.4), we get $\langle u\rangle =O_{21}(s)$. Averaging first and then subtracting $|u|^2$ from $R^2$ gives

$$
R^2=n+O_{28}(s^2),\qquad t=1+sT+O_{40}(s^2).
$$

Here the term $(t-1)^2$ is bounded using (3.4). Applying the mixed moment once more,

$$
\langle u\rangle =-s\langle Tu\rangle +O_{43}(s^2)=s d+O_{44}(s^2), \tag{3.8}
$$

since $T=-u\cdot d$. Now $d_t=d+sTJ+O_{43}(s^2)$, and the half-sum of $f_+,f_-$ is $s^2B(u)+O_{35}(s^3)$ by parity and (3.4). Consequently

$$
|u|^2=m+2s u\cdot d+s^2(2T u\cdot J-1+B(u))+O_{55}(s^3).
$$

The trace of $B$ is zero and $\langle T u\cdot J\rangle =-h\omega+O_{30}(s^2)$. Taking the mean, using (3.8) and the transverse trace, gives

$$
R^2=n+s^2r+s^3\lambda,\qquad |\lambda|\le M^{60}. \tag{3.9}
$$

The quantities $v,\lambda$ are common to all the chords.

### The two expansions

We claim that the sum and difference equations give

$$
t=1+sT+s^2 U+s^3(V+\lambda/2)+O_{492}(s^4), \tag{3.10}
$$

$$
\begin{aligned}
\mathcal{B}={}&s^2(2u\cdot v+\ell)-2s^3d\cdot v\\
     &+s^4\big(F(q)-U\ell-\lambda u\cdot L-2T J\cdot v
                       -\nabla B\cdot v\big)+O_{620}(s^5).
\end{aligned} \tag{3.11}
$$

We give the coefficient calculation first and justify the remainder bounds immediately afterwards. The variable $u$ is held fixed. In (3.5) replace the first $|u|^2$ by $R^2-t^2$ and use (3.9). Let $t_*$ denote the polynomial part of (3.10). At $t=t_*$ the first terms of $Y$ and $P$ are

$$
\begin{aligned}
Y&=u-sd-s^2T J+\cdots,\\
 P&=s^2(v+P_2)+s^3P_3+s^4(P_4-\lambda L/2)+\cdots .
\end{aligned}
$$

These follow by differentiating $b_t,d_t$ at one as in (2.3). In the half-sum of the section polynomials the terms of orders two and three are

$$
s^2 B+s^3\big(T\mathcal{L} G-\nabla B\cdot d+\mathcal{D} j\big).
$$

Hence the coefficients of orders one, two and three of the modified sum equation are respectively

$$
\begin{aligned}
&-2T-2u\cdot d,\\
 &r-2U-T^2-2T u\cdot J+1-B,\\
 &-2V-2TU-2U u\cdot J-T^2u\cdot H+2T d\cdot J
                 -T\mathcal{L} G+\nabla B\cdot d-\mathcal{D} j.
\end{aligned}
$$

All three vanish by (2.5) and (2.7).

For the difference it is useful to display the coefficients of $(f_+-f_-)/2$ separately. Through the fourth order they are

$$
\begin{aligned}
s^2:\quad &G,\\
 s^3:\quad &T\mathcal{L} B-\nabla G\cdot d+\mathcal{C} j,\\
 s^4:\quad &U\mathcal{L} B+\tfrac12 T^2\mathcal{L}^2 G
              -T\nabla(\mathcal{L} B)\cdot d-T\nabla G\cdot J+G(d)\\
           &+\nabla B\cdot(v+P_2)+T\mathcal{L}\mathcal{D} j-\nabla(\mathcal{C} j)\cdot d+\mathcal{D} k .
\end{aligned}
$$

For instance the quadratic part of this half-difference divided by $s^2$ is exactly $\mathcal{D}_tg(Y)+\nabla(\mathcal{C}_tg)(Y)\cdot P+\mathcal{D}_tg(P)$. Oddness of $j$ accounts for $\mathcal{C} j$ in the next coefficient. Subtracting from $2Y\cdot P$ now gives at order two $2u\cdot v+2u\cdot P_2-G=2u\cdot v+\ell$. At order three the terms independent of $v$ cancel by (2.6). At order four the terms independent of $v,\lambda$ give $\mathcal{W}-\mathcal{D} k=F(q)-U\ell$ by (2.9) and Lemma 2.1. This proves the claimed coefficient identities.

### Remainders

For completeness, replace $s$ temporarily by a complex variable $\sigma$ in $t_*$, $p$, $R^2$ and the preceding two expressions for the modified sum and the difference. Squared lengths in these expressions are continued as bilinear dot products. On $|\sigma|\le M^{-120}$ one has $|t_*-1|\le 1/10$ and $|p|\le1$, by the polynomial bounds above and (3.7), (3.9). The rotations have norm less than $3$. The modified sum and difference are analytic and bounded by $M^5$ there, using $|u|\le5\sqrt n$. Cauchy's coefficient estimate gives $M^{5+120i}$ at order $i$. Summing the geometric tails from orders four and five gives errors at most $M^{490}s^4$ and $M^{610}s^5$, respectively.

For real $t$ between $t_*$ and the actual $t$, the derivative of the modified sum is $-2t+O_{12}(s)$ by (3.5), so its absolute value exceeds one. At the actual $t$ the modified sum equals $\mathcal{A}$. This gives (3.10) by (3.1). The derivative of the difference is $O_{12}(s)$ by (3.6), which gives (3.11) with the stated error.

### Eliminating the unknown translation

The leading part of (3.11) and (3.1) imply, for each individual chord,

$$
2u\cdot v+\ell=O_{30}(s). \tag{3.12}
$$

On the other hand the average of $s^2(\ell+2t u\cdot v)$ is $O_{32}(s^8)$ by (1.2). Subtract this expression from (3.11) before averaging. Using (3.10), we obtain

$$
\begin{aligned}
\mathcal{B}-s^2(\ell+2t u\cdot v)
  ={}&-2s^3(d+T u)\cdot v\\
     &+s^4\big(F(q)-U(\ell+2u\cdot v)-\lambda u\cdot L
         -2T J\cdot v-\nabla B\cdot v\big)+O_{630}(s^5).
\end{aligned} \tag{3.13}
$$

The cubic coefficient has small mean since

$$
\langle d+T u\rangle =(I_m-\langle uu^{\mathsf T}\rangle )d=O_{30}(s^2).
$$

In the quartic coefficient the term with $U$ is small pointwise by (3.12). The three terms following it are linear in $u$, so (3.8) controls their means even though $v$ and $\lambda$ are unknown. Taking the average in (3.13) and dividing by $s^4$ yields

$$
|\langle F(q)\rangle |\le M^{650}s . \tag{3.14}
$$

But $\langle q\rangle =2+O_{30}(s^2)>3/2$. Both nonconstant coefficients of $F$ are negative, and $2h\omega>1$. Thus $\langle F(q)\rangle < -1/2$, contrary to (3.14). This proves Proposition 3.1.  $\square$

## 4. A bounded smooth ball

We complete the construction explicitly. In $\mathbb{R}^m$ let

$$
S_s=\{X: |X|<2\sqrt m,\quad |X|^2<m+f_s(X)\}.
$$

The radial boundary of $S_s$ has the form $\beta(\xi)\xi$ for $|\xi|=1$, with $|\beta-\sqrt m|<1/100$. Indeed $|f_s|+|\nabla f_s|<1/100$ on $|X|\le2\sqrt m$ by the coefficient bounds. The defining inequality holds inside the smaller radius $\sqrt m-1/100$, fails outside the larger radius $\sqrt m+1/100$, and the radial derivative of $|X|^2-f_s(X)$ is positive in between. This also proves smoothness of $\beta$.

Let $\psi$ be zero on $(-\infty,0]$, one on $[1,\infty)$, and on $(0,1)$ the integral from zero to its argument of $\exp(-1/(x(1-x)))$, divided by the integral from zero to one. Its derivative is bounded by $5$, as one sees by bounding the denominator from below on $[1/3,2/3]$. A diffeomorphism from the closed unit $m$-ball onto $\overline S_s$ is

$$
\Theta(X)=\left(\sqrt m+\psi(2|X|-1/2)
                   \big(\beta(X/|X|)-\sqrt m\big)\right)X ,
 \qquad \Theta(0)=0.
$$

This is linear near zero. Its radial derivative is strictly positive by the bounds on $\beta$ and $\psi'$.

For the axial variable $z$ choose the scale and phase

$$
\rho(z)=(1+s^{16}z^2)^{-1/2},\qquad
 \Phi(z)=\omega\int_0^z\frac{\,\mathrm{d} x}{\rho(x)},\qquad
 A_0=\frac{100 n}{s^8\varepsilon}. \tag{4.1}
$$

In particular $|\rho'|\le s^8$. Define

$$
\alpha(v_0)=\sqrt{1-v_0^2(1-\psi(4|v_0|-2))}.
$$

It equals $\sqrt{1-v_0^2}$ for $|v_0|\le1/2$, equals one for $|v_0|\ge3/4$, and lies between $\sqrt{1-v_0^2}$ and one throughout $[-1,1]$. On the closed unit $n$-ball in coordinates $(X,v_0)$ use the map

$$
(X,v_0)\ \longmapsto\
 \left(\rho(z)\mathcal{R}_{\Phi(z)}
             \left(sa+\Theta\left(\frac{X}{\alpha(v_0)}\right)\right),
       z\right),\qquad z=A_0v_0 . \tag{4.2}
$$

The image of the open ball is $\Omega_\varepsilon$. Recovering $v_0$ first gives a smooth inverse up to the boundary. Thus the map is a diffeomorphism of the closed ball onto its image. For $|z|\le A_0/2$ the section of the domain is exactly $\rho(z)\mathcal{R}_{\Phi(z)}(sa+S_s)$. In particular for $|z|\le1$ it contains the closed transverse unit ball since $m\ge2$, $\rho(z)>0.99$ and $s|a|<1/100$. This proves the inradius assertion. At every height the entire closed section is contained in $|X|\le2\sqrt m\,\rho(z)$.

### Localization

Suppose a family of contacts with center $(p_0,z_0)$ satisfies (1.2). Put $\rho_0=\rho(z_0)$. Both transverse endpoints of each chord have norm at most $2\sqrt m(\rho_0+s^8R)$. The same holds for the midpoint and transverse half-difference. Taking the transverse trace gives

$$
\sqrt{\frac{m(1-s^6)}{n}}R\le 2\sqrt m(\rho_0+s^8R).
$$

In particular

$$
R\le 3\sqrt n\,\rho_0,\qquad
             |p_0|\le 3\sqrt n\,\rho_0 . \tag{4.3}
$$

If even one endpoint has height $|z|\ge A_0/2$, then

$$
\rho_0\le \frac{2}{s^8 A_0}+s^8 R\le \frac{4}{s^8 A_0},
$$

by absorption using (4.3). Consequently $R\le12\sqrt n/(s^8 A_0)<\varepsilon$.

### The remaining chords

We may assume every endpoint has $|z|<A_0/2$. Translate the center height to zero, rotate the transverse frame by $-\Phi(z_0)$ and divide all coordinates by $\rho_0$. The new center is $(p,0)$, with $|p|\le3\sqrt n$, and the new radius $R'=R/\rho_0$ is at most $3\sqrt n$. The moment estimate is unchanged after rescaling its right side. In these coordinates define

$$
a_1(t)=\frac{\rho(z_0+\rho_0 t)}{\rho_0},\qquad
 \phi_1(t)=\Phi(z_0+\rho_0 t)-\Phi(z_0).
$$

The boundary equation at each endpoint is

$$
\widetilde{\mathcal{F}}(X,t)=|Z_1|^2-m-f_s(Z_1)=0,\qquad
 Z_1=a_1(t)^{-1}\mathcal{R}_{-\phi_1(t)}X-sa . \tag{4.4}
$$

For $|t|\le 5\sqrt n$, the estimates $|a_1'|\le s^8$, $a_1(0)=1$ and $\phi_1'=\omega/a_1$ imply

$$
\|a_1-1\|_{C^1}+\|\phi_1-\omega t\|_{C^1}\le M^3 s^8 .
$$

By (2.2), (4.4) and the derivative bounds on $f_s$, on $|X|\le 10\sqrt n$, $|t|\le 5\sqrt n$ this gives

$$
\|\widetilde{\mathcal{F}}-\mathcal{F}_s\|_{C^1}\le M^{25}s^8 < s^6.
$$

Indeed the two arguments of the squared norm and of $f_s$ differ in $C^1$ by at most $M^6s^8$, and the first two derivatives of the outer function are bounded by $M^9$ on the required ball. Thus the half-sum of the two $\mathcal{F}_s$ values has absolute value at most $s^6$. Applying the gradient bound to the segment joining the endpoints bounds their half-difference by $s^6 R'$. There is no requirement that the segment be in the domain. Proposition 3.1 now gives a contradiction. This proves Theorem 1.1.  $\square$

### The quantifiers

For example, take $n=3$, $\tau=\tau_3$ from (1.1) and $\varepsilon=1/j_0$ for integers $j_0\ge2$ in (4.1)–(4.2). Every contact family of defect at most $\tau_3$ satisfies

$$
\frac{R}{r_{\rm in}(\Omega_{1/j_0})}<\frac{1}{j_0}.
$$

No positive choice of $b(3,\tau_3)$ can satisfy the proposed conclusion. All three section polynomials and the tolerance stay fixed along the sequence.

## Appendix. Coefficients of the section

For direct evaluation of (4.2), take $\omega=\pi/3$, $r=\frac{n}{n-1}(1-2\omega/\sqrt3)$ and

$$
g=\frac{2}{\sqrt3}\big(2xy-\omega(x^2-y^2)\big).
$$

The coefficients of $12j$ and $36k$ are given below. Terms omitted from either column are zero. We abbreviate $\sqrt3$ by $b_*$ and use the basis element $x^2-y^2$ for the diagonal quadratic terms of $k$.

$$
\begin{array}{c|l}
\text{Monomial}&\text{Coefficient in }12j\\ \hline
 x & 24(r-1)\omega\\
 y &48\\
 x^3 &19b_*\omega^2-9\omega\\
 x^2y &-22 b_*\omega\\
 xy^2 &-17 b_*\omega^2+3\omega\\
 y^3 &2b_*\omega
\end{array}
$$

$$
\begin{array}{c|l}
\text{Basis element}&\text{Coefficient in }36k\\ \hline
 x^2-y^2 &(168-120r)\omega^2+12 b_*(r-1)\omega\\
 xy &(48r-432)\omega-24 b_*(r+1)\\
 x^4 &-98 b_*\omega^3+78\omega^2-5b_*\omega-6\\
 x^3y &248 b_*\omega^2-144\omega+24b_*\\
 x^2y^2 &216 b_*\omega^3-144\omega^2-6b_*\omega+36\\
 xy^3 &-72 b_*\omega^2+48\omega\\
 y^4 &26 b_*\omega^3-30\omega^2+7b_*\omega-6
\end{array}
$$

These tables can be obtained by substituting $(x/2\pm b_* y/2,y/2\mp b_* x/2)$ in the defining equations (2.6) and (2.9) and equating coefficients. For example, in degree four the zero-mean normalization is the vanishing of three times the sum of the pure fourth-power coefficients plus the coefficient of $x^2y^2$.
