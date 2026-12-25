# The zero Big Peg bound: a 19-sided construction

**Theorem.** For every $\eta>0$ there is a simple 19-sided polygon containing a disk of radius $2/5$ whose largest inscribed square has side less than $\eta$. In particular,

$$\inf_P\frac{M(P)}{\operatorname{inrad}(P)}=0,$$

where $M(P)$ is the largest side length of a square with all four vertices on the boundary of $P$.

The proof uses a singular limiting graph and a first-order resolution. A parallel-chord argument exploits the separation of the turning points of two boundary profiles; local corner fans exclude the remaining limiting squares. The argument is coordinate-geometric and does not require a computer.

## 1. Construction and geometry

Choose parameters $A,r$ with

$$A>2,\qquad \frac{592}{433}<r<2,\qquad A<\frac{2r}{2-r}.\tag{1}$$

Here $r$ is a subdivision coordinate, not an inradius. Write

$$\lambda=\frac2r,\qquad \theta=1-\frac2A,\qquad S=\frac{100}{37}.$$

Thus $1<\lambda< (9+S)/8=433/296$, $0<\theta<1$, and $\lambda-1<1-\theta$. For the simplest example take $A=4$, $r=8/5$.

Join the points $p_i(t)=A_i+tB_i$ cyclically in the following order, for sufficiently small $t>0$.

| $i$ | $A_i$ | $B_i$ |
|---:|---|---|
| 0 | $(9/10,0)$ | $(0,-2)$ |
| 1 | $(0,0)$ | $(8,-2)$ |
| 2 | $(0,0)$ | $(6,-1)$ |
| 3 | $(0,1)$ | $(4,1)$ |
| 4 | $(-A,1)$ | $(0,-1)$ |
| 5 | $(-2,0)$ | $(0,1)$ |
| 6 | $(-r,0)$ | $(0,2)$ |
| 7 | $(0,0)$ | $(0,0)$ |
| 8 | $(-1,0)$ | $(3,0)$ |
| 9 | $(-13/10,-7/10)$ | $(4,0)$ |
| 10 | $(-3/8,-13/8)$ | $(0,0)$ |
| 11 | $(0,-1)$ | $(1,-4)$ |
| 12 | $(0,0)$ | $(4,-5)$ |
| 13 | $(0,-1)$ | $(3,0)$ |
| 14 | $(3/20,-8/5)$ | $(0,0)$ |
| 15 | $(3/50,-15/4)$ | $(0,0)$ |
| 16 | $(1,-11/5)$ | $(0,0)$ |
| 17 | $(1,-1)$ | $(6,-4)$ |
| 18 | $(6/5,-4/5)$ | $(0,0)$ |
| 20 | $(1,0)$ | $(5,-2)$ |

The labels retain those of the earlier construction; label 19 is omitted. Vertex 0 merely subdivides the straight edge from vertex 20 to vertex 1. Removing it leaves the 19-sided polygon $P_t$.

In fact, the upper-left edge may be replaced by any piecewise-linear wall

$$x=-F(y),\quad 0\le y\le1,\qquad F(0)=2,\quad F(1)=A,$$

with $F$ nondecreasing and $F(y)>2$ for $y>0$. Give each wall vertex velocity $(0,1-2y)$. The proof below applies unchanged; the straight wall gives the stated vertex count.

### Limiting profiles

Let $G$ be the union of the limiting segments. Its axial segments are $[-2,1]\times\{0\}$ and $\{0\}\times[-1,1]$. Above the axis is the wall just described, together with the horizontal edge at height 1. Below the axis use depth $z=-y$.

The left lobe, of depth $L=13/8$, has profiles $x=-f(z),-g(z)$:

$$f(z)=\min(1+mz,2-z),\qquad g(z)=n\max(z-1,0),\qquad m=3/7,\quad n=3/5.$$

In particular, $g\le3/8\le f$, $p+z\le2$ for every left-lobe point $(-p,-z)$, and both profiles are 1-Lipschitz.

The right lobe has depth $Z=15/4$ and piecewise-linear profiles $x=\ell(z),R(z)$ specified by their nodes:

| $z$ | $\ell(z)$ | $z$ | $R(z)$ |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 1 |
| 1 | 0 | $4/5$ | $6/5$ |
| $8/5$ | $3/20$ | 1 | 1 |
| $15/4$ | $3/50$ | $11/5$ | 1 |
| | | $15/4$ | $3/50$ |

Put $U=8/5$, $W=11/5$. The inner slopes are $0,\alpha,-\nu$, and the outer slopes $\beta,-1,0,-\rho$, where

$$\alpha=\beta=\tfrac14,\qquad \nu=\tfrac9{215},\qquad \rho=\tfrac{94}{155}.$$

Thus $\beta<m<1/2<n$. We will use these immediate profile bounds (decimals are exact):

$$\begin{gathered}
0\le\ell(z)\le.15,\quad \ell(z)\le\alpha(z-1)_+,\quad R\ge1\ \text{on }[0,W],\\
R\le1.2,\quad R(z)\le1+\beta z,\quad
R(z)\le1\quad(z\ge1),\\
R(z)<1+z\quad(z>0),\quad R(z)<z\quad(z>1),\\
R(z)+z\le2\quad(0\le z\le1),\qquad R(z)+z=2\iff .8\le z\le1,\\
R(z)>1\quad(0<z<1).
\end{gathered}\tag{2}$$

The equivalence in the fourth line is restricted to $0\le z\le1$. In particular, the outer right profile is vertical from depth 1 to $W$, and nonincreasing thereafter.

### Simplicity and disk containment

Only the overlapping slits and their junctions need checking: nonincident segments disjoint in the limit stay disjoint. The two leftward horizontal branches from the stationary vertex 7 lie respectively above and on the horizontal axis; the outgoing edge from vertex 8 goes below them. The upper wall moves by $(x,y)\mapsto(x,(1-2t)y+t)$; it stays in $x\le-2$, and meets the top and slit only at their intended endpoints (their respective heights are at least $1-t$ and their abscissae at least $-2$).

The lower slit branches join $(4t,-5t)$ to $(t,-1-4t)$ and $(3t,-1)$. At height $-1$ the first has abscissa $t+O(t^2)<3t$, so the branches are ordered throughout their common height range. The outgoing left edge lies below $-1-4t$, with $x\le t$; the outgoing right edge stays to the right of the left branch, since its abscissa increases with depth at rate approaching $1/4$, whereas the left branch has slope of order $t$.

At the central junction the left slit lies in $x\le0$, the lower slit in $x\ge t,\ y\le-5t$, and the remaining branches in $x\ge4t,\ y\ge-2t$. The last three pieces, through $(8t,-2t)$ and $(6t,-t)$ to $(4t,1+t)$, have successively disjoint interior horizontal projections. These separations prove simplicity for small $t>0$.

The limiting right lobe contains $(0,1)\times(-1,0)$. Its center $O=(1/2,-1/2)$ has distance $1/2$ from $G$, and the limiting walk has winding number one about $O$. Uniform convergence preserves this winding number and eventually keeps the boundary at distance greater than $2/5$. Thus $P_t$ encloses the required fixed disk.

## 2. A wall-replacement lemma

**Lemma.** No nondegenerate square on $G$ uses a vertex with $x<-2$. Hence the entire square set is independent of the choice of the monotone upper wall and its width $A$.

*Proof.* On or below the horizontal axis, the confinement $-x-y\le2$ for $x\le0$ excludes such a vertex. For an axis-parallel square using $x<-2$, one of its two left vertices must lie on the open wall at height $0<y<1$. The horizontal side there has length $F(y)>2$: the opposite side cannot be above it (the graph ends at height 1), nor below it (its left vertex violates confinement).

For a tilted square write its top, left, right and bottom corners as

$$T=(x,y),\quad L_s=(x-a,y-b),\quad R_s=(x+b,y-a),\quad B=(x+b-a,y-a-b),\quad a,b>0.\tag{3}$$

If $T$ or $R_s$ is on the open wall, the next lower-left corner ($L_s$ or $B$) is farther left at a lower height, impossible by monotonicity and confinement. Any vertex with $x<-2$ forces the leftmost corner $L_s$ onto the open wall, so $-x+a=F(y-b)>2$ and $b<y\le1$. If $a<y$, then $R_s$ lies above the axis and, by the preceding observation, must be on the vertical axis. Hence $x=-b$ and $F(y-b)=a+b<2$, a contradiction. If $a\ge y$, the bottom corner is below the axis with negative abscissa and satisfies $-B_x-B_y=F(y-b)+a-y>2$. This also contradicts confinement. $\square$

In particular the active upper geometry is just the unit-height rectangle over $[-2,0]$, with its two horizontal sides and its right vertical side (not its left side).

## 3. Classification on the limiting graph

There are only seven types of nondegenerate square on $G$:

$$\begin{aligned}
U(s)&=((s,0),(s+1,0),(s+1,1),(s,1)),&&-2\le s\le-1,\\
D(s)&=((-s,0),(0,-s),(s,0),(0,s)),&&0<s\le1,\\
Q(u)&=\left(\left(\tfrac{c-u-2}{2},\tfrac{-2-c+u}{2}\right),(c,-2),
\left(\tfrac{c+u+2}{2},\tfrac{c+u-2}{2}\right),(0,u)\right),&&-c\le u\le.4-c,
\end{aligned}\tag{4}$$

where $c=\ell(2)=573/4300$, and the four isolated squares

$$\begin{gathered}
((-2,0),(-1,-1),(0,0),(-1,1)),\\
((-1,-1),(0,-1),(0,0),(-1,0)),\qquad ((0,-1),(1,-1),(1,0),(0,0)),\\
((-1/2,-3/2),(1,-3/2),(1,0),(-1/2,0)).
\end{gathered}$$

The listed squares lie on the specified profiles. For exhaustiveness, use the wall lemma and (3). Below the axis a negative abscissa has magnitude $f$ or $g$, a positive one equals $\ell$ or $R$; an axis point can be treated as a zero inner profile. Write $D_*=d+a+b$ for the bottom depth when $T$ is at depth $d$.

### 3.1. Axis-parallel squares

An upper row at positive height must be on $y=1$. If its side $s<1$, the lower row has only the vertical axis available; if $s>1$, the lower-left width is at most $1+m(s-1)<s$. Thus $s=1$, giving $U$.

For an upper row on the horizontal axis, at depths $0<s<1$ the three abscissae $-f(s),0,R(s)$ are separated by at least 1. At depth 1 they are $-1,0,1$, yielding the two isolated unit squares. At $s>1$, a row in one lobe has width less than $s$; a mixed row requires $s\le L$. If its positive endpoint is on $\ell$, its width is at most $2-s+\alpha(s-1)<s$. Otherwise its positive endpoint is on $R=1$. The width $1+g(s)<s$, while $1+f(s)=3-s=s$ only for $s=3/2$. This gives the fourth isolated square.

For an upper row at depth $d>0$, a negative left endpoint $-p$ must recur at depth $d+s$. The inner profile is strictly increasing once positive; recurrence is possible only on $f$, with $d<.7$ and $p\ge1$. Confinement $p+d+s\le2$ excludes a positive right endpoint. At depth $d$ the other endpoint is on the axis, so $s=p\ge1$, but $f(d+s)<1$. A left endpoint on the axis requires $d+s\le1$, whereas the right endpoint has abscissa $R(d)\ge1>s$. Rows wholly on the right are covered by §3.5.

### 3.2. Tilted squares with top above the axis

**Top on $y=1$.** Write $T=(-p,1)$, $p\ge0$. By the wall lemma, $b\ge1$. If $a<1$, the right corner lies on the axis, so $p=b$. For $b>1$, the left magnitude $b+a>1+m(b-1)$; for $b=1$, the bottom $(-a,-a)$ is unavailable. Hence $a\ge1$, and confinement at the left corner gives $p+a+b\le3$.

If $a=b=1$, the bottom forces $p=0$ or 1, giving the terminal axial and left diamonds. If $b=1<a$, the right corner requires $a=2,p=0$, whose bottom is unavailable. If $a=1<b$, the right corner requires $p\ge b-1$ but $p+1\le1+m(b-1)$. For $a,b>1$ the left and right profiles give

$$p+a-1\le m(b-1),\qquad b-1\le p+\beta(a-1),$$

contradicting $m<1$ and $m\beta<1$.

**Top on the upper vertical axis.** Take $T=(0,y)$, $0<y<1$. There are no positive abscissae above the axis, and the wall lemma excludes the upper-left wall. Hence $a,b\ge y$; confinement at the left corner gives $a+b-y\le2$. If $a=y<b$, then $b\le1$ but the left magnitude $y<1$ is unavailable at depth $b-y<1$. If $b=y<a$, the right corner requires $a-y>1$, and the negative bottom violates $2a-y\le2$. Equality therefore gives $a=b=y$, the axial diamonds.

Otherwise put $v=b-y>0$, $w=a-y>0$, $D_*=a+b-y$. The right corner cannot be on $\ell$, which would imply $w>1,b\le.15$ and a negative bottom violating $2a-y\le2$. Thus $b=R(w)\ge1$. The left cannot be on $g$, since $a=n(v-1)\le n\beta(a-y)-ny<a$; hence $a=f(v)$.

If $a>b$, the negative bottom on $g$ would give $a-b\ge n(1-y)$, but $a-b\le1-b+m(b-y)\le m(1-y)$. On $f$ it would give $a=1+y/2$, $b\le.625+y/2$: impossible for $y\le.4$ since $b\ge1$, and for $y>.4$ since $R(1-y/2)>1.125$. Nor can $a=b$ yield an axis point, because $D_*>1$.

Here $1<D_*\le2$ and $b-a\le1+\beta w-a<1-y$. Since $R(D_*)\ge1$, the positive bottom has $b-a=\ell(D_*)$. On the rising part of $f$, $a=1+mv$ implies $w=v-\ell(D_*)$ and $b-1=mv+\ell(D_*)>\beta w$. Therefore $a=2-v$, so $D_*=2$, $b-a=c$ and $R(w)=2-w$, i.e. $.8\le w\le1$. These are precisely $Q(y)$.

### 3.3. Tilted squares with top on an axis at nonpositive height

**Negative horizontal axis.** Let $T=(-p,0)$, $0\le p\le2$, $D_*=a+b\le2-p$.

If the bottom is nonpositive, its magnitude is $f(D_*)$ or $g(D_*)$. In the first case the left magnitude forces $f(b)=f(D_*)+b=p+a$, and Lipschitzness gives $a\ge b$. If the right is nonpositive it cannot have magnitude $f(a)$, since $f(D_*)-f(a)\le mb<a$; hence $f(D_*)=a+g(a)$. Now $f(b)=a+b+g(a)\le1+mb$ gives $a\le1$, so $g(a)=0$, $D_*>1$, $2a+b=2$ and $f(b)=1+b/2>1+mb$. If the right is positive, then $D_*>1$, $f(b)=2-a=p+a$ forces $a\le1$, and its abscissa $a-f(D_*)$ is strictly between 0 and 1, unavailable at depth $a$.

In the second case (bottom on $g$), a nonpositive right corner must be on $g(a)$, giving $g(D_*)=a+g(a)\le.375$. Thus $a<1$, $g(a)=0$, $D_*=1+a/n$, $p=b$ and $b=D_*-a>1$, but the left magnitude $D_*$ exceeds $f(b)<1$. A positive right corner has abscissa $a-g(D_*)$: for $a\le1$ this is unavailable (equality with 1 would require $a=1,D_*\le1$), while for $a>1$ it lies between $.625$ and $b<1$, hence between the right profiles. This includes a bottom on the axis.

If the bottom is positive, the right cannot be on $\ell(a)$ (that would give $a>1,b-p\le.15<a$). Thus $b=p+R(a)\ge1+p$, $a\le1-2p$ and $R(a)-a<1$, so $R(a)-a=\ell(D_*)$. The left cannot be on $g$, since that would imply $a+(1-n)p=n(R(a)-1)\le n\beta a<a$. Hence $p+a=2-b$, giving $D_*=2-p$. Since $R(a)-a\le.15$, $a\ge.85$, so $R(a)=2-a$ and also $D_*=2+p$. Therefore $p=0$ and the square is $Q(0)$.

**Positive horizontal axis.** Let $T=(q,0)$, $0<q\le1$. If $a\le q$, then $q=a+\ell(b)$, $q+b=R(a)$. A bottom on $\ell$ requires $b=\ell(D_*)-\ell(b)$, impossible by $\ell\le.15$ if $b>1$, or by $\ell(D_*)\le\alpha b$ if $b\le1$. A bottom on $R$ would have abscissa $R(a)-a<1$ at depth $D_*=R(a)-\ell(b)\le1.2$.

If $a>q$, the right cannot be on $\ell(a)$: then $a>1,q+b\le.15$, the left magnitude is $f(b)>1$, and the bottom violates $2f(b)+q\le2$. Thus $q+b=R(a)$. For a nonpositive bottom, $a>1$ (equality gives an unavailable axis point), so $q+b=R(a)\le1$ and $b<1$. Thus $a-q=f(b)>1$, contrary to bottom confinement $2f(b)+q\le2$.

For a positive bottom, $a<1$, $D_*\le2-q$ and $x_B=R(a)-a=\ell(D_*)<1$. The left cannot be on $g$, since $b>1$ would give $x_B=b-n(b-1)\ge1$. Thus $f(b)=a-q=b-x_B<b$, forcing $b>1$ and $x_B=2b-2$. Then $a+R(a)=2a+x_B\le2$ implies $a\le2-b=f(b)$, contrary to $a=q+f(b)$.

**Lower vertical axis.** Let $T=(0,-d)$, $0<d\le1$, $D_*\le2$. If the right lies on $\ell$, then $d+a>1$, $b\le\alpha a<a$. The negative bottom cannot be deeper on $g$ with smaller magnitude; if the left is on the falling part of $f$, then $D_*=2>L$, and on the rising part $a>1$ violates bottom confinement $d+2a\le2$.

Thus $b=R(d+a)\ge1$. The bottom is positive (otherwise $a\ge b$ implies $D_*>2$). If the left is on $g$, then $a=n(d+b-1)\le.375$, $d+a\le1$, and

$$b-1\le\beta((1+1/n)a-(b-1))$$

implies $b-a<1$, since $\beta(1+1/n)/(1+\beta)<1$. But $b-a\ge.625$ cannot equal $\ell(D_*)$. Hence the left is on $f$: $a=2-d-b$, $D_*=2$, $R(d+a)=2-d-a$, and $.8\le d+a\le1$. Since $d+b\le L$, the bottom magnitude $2b+d-2\le b+L-2<1$ equals $c$. These are precisely $Q(-d)$.

### 3.4. Tilted squares with top off the axes below them

**Top on the left.** Write $T=(-p,-d)$, $p,d>0$, $p+D_*\le2$. If $p=f(d)$, the left is also on $f$, with $d<.7$, $p>1$, $a\le mb<b<1$. Both other corners are negative; since the more horizontal sides cannot lie on one 1-Lipschitz profile, the right and bottom corners lie on $g$. Then $b=p-g(d+a)\ge.625$, $D_*\le L$ gives $d+a\le1$ and $b=p>1$, a contradiction.

If $p=g(d)>0$, then $d>1$, $a\ge nb$. The right must be positive (the left profiles there are greater than $p$), and belongs to $\ell$ since $b<1,D_*<2$. A positive bottom also on $\ell$ gives $a\le\nu b<nb$. If the bottom is nonpositive and the left is on $f$, then $D_*=2-p>L$. If the left is on $g$, $a=nb$; a bottom on $g$ would require $a-b=n(a+b)$, while one on $f$ requires $2a=(1+n)(L-d)$, giving $D_*=d+(1+n)^2(L-d)/(2n)>L$. No axis point exists at this depth.

**Top on the right, left corner negative.** Write $T=(q,-d)$, $a>q$, $D_*\le2+q$, $d+b\le L$. If $q=\ell(d)>0$, then $1<d<L$, $q\le.15$, $b<.625$. The right lies on $\ell$ (its abscissa is less than 1 and depth less than $W$), giving $b\le\alpha a$; a positive bottom on $\ell$ gives $a\le\nu b$. For a nonpositive bottom, a left corner on $g$ contradicts its increase with depth, while one on $f$ forces $D_*=2+q>L$.

If $q=R(d)$, then $q\ge1$ and $a>q$. The right corner has abscissa $q+b>1$ at depth $d+a>1$, impossible since $R\le1$ there.

### 3.5. The turning-point gap: squares on the right profiles

If $a=b>0$, the left and right corners at equal depth belong to distinct profiles. The top and bottom cannot share the strictly 1-Lipschitz inner profile with either, so the outer profile would need chords of slopes $+1$ and $-1$, impossible since its maximum slope is $1/4$.

Otherwise the more horizontal sides run from the inner to the outer profile when read rightwards: their horizontal displacement exceeds their depth displacement, so 1-Lipschitzness forbids either side from lying on a single profile or running from outer to inner. The other sides are parallel profile chords of common depth span $s>0$ and slope $k$ with $|k|<1$. Write $u$ for the inner chord's shallow depth. Perpendicularity gives the outer chord's shallow depth $v=u-ks$ and

$$s=R(v)-\ell(u).\tag{6}$$

If $0<v<1$ and $k\ge0$, then $u=v+ks$. When $u\le1$, (6) gives $s=R(v)>1$; otherwise $v+s>u>1$. In both cases $R(v+s)\le1<R(v)$, contrary to $k\ge0$. If $k<0$, the inner chord must start above zero abscissa, hence $u>1$ and $v>1$. We may therefore assume $u,v\ge1$ and $-\nu\le k\le0$ (the outer profile is nonincreasing at those depths).

The key observation is that the shallow and deep endpoints of a chord with this slope are constrained by the turning depths $U,W$. Averaging the two slopes of the inner profile, and the two slopes of the outer profile, gives

$$u\ge U-\frac{\nu+k}{\alpha+\nu}s,\qquad v+s\le W-\frac{k}{\rho}s.$$

These inequalities include chords lying entirely on an extremal-slope segment. Using $v=u-ks$ yields the **turning-point gap inequality**

$$W-U\ge\left(1-k-\frac{\nu+k}{\alpha+\nu}+\frac{k}{\rho}\right)s
\ge\frac{\alpha}{\alpha+\nu}s.$$

The last inequality follows from $k\le0$ and $1/\rho<1+1/(\alpha+\nu)$. The outer chord starts no deeper than $W$, so (6) gives $s\ge 1-.15=.85$. But

$$W-U=\frac35<\frac{215}{251}\frac{17}{20},$$

which contradicts the gap inequality.

This completes the limiting classification.

## 4. The corner-fan principle

For each limiting corner $q$, a noncollapsed incident segment contributes the velocity interpolated at $q$, plus its tangent ray (or full line if $q$ is interior). A collapsed segment contributes the interval between its endpoint velocities. The union is the *corner fan* $\mathcal F(q)$.

**Lemma.** A counterclockwise limiting square $q_0,q_1,q_2,q_3$ cannot be approached by squares of $P_t$ if its fans contain no quartet satisfying the square equations

$$w_0=(u,v),\quad w_1=(x,y),\quad w_2=(x-y+v,y+x-u),\quad w_3=(u-y+v,v+x-u).\tag{5}$$

The quartet may be degenerate. To prove this, suppose squares converge to the given limit. Pass to a subsequence with fixed supporting edges. The displacements divided by $t$ satisfy (5), since the square equations are linear. Each is within $o(1)$ of its fan, by linear interpolation along its moving edge. This remains true for unbounded scaled displacements.

Apply the linear map measuring the defects of (5) to the fan product. Its image is closed: it is a finite union of compact polytopes plus finitely generated cones. Each finitely generated cone is closed: using a linear dependence to eliminate one positive coefficient at a time reduces every nonnegative combination to independent generators. There are finitely many independent subsets, each generating a closed cone. Adding a compact polytope preserves closedness. The image therefore contains zero, as the exact displacement defects vanish and the fan errors tend to zero. This proves the lemma.

## 5. Elimination of the three sliding families

For each identity below, the indicated residual is its value on the interpolated velocities. Tangent contributions vanish except where explicitly discussed.

**Upper squares $U(s)$.** Use $y_0-y_1+y_2-y_3=0$. The top edge contributes $2/A=1-\theta$. On the upper horizontal slit the velocity is $-\lambda x$, on the lower slit zero; to the left of $-r$ it rises from 1 to 2. For $-2\le s\le-r$, the right lower velocity is at most $\lambda$ and the left at least 1; for $-r\le s<-1$ the right velocity is no larger than the left. Thus the residual is at least $1-\theta-(\lambda-1)>0$. At $s=-2$ the extra rays at the lower corners point respectively up and down, increasing the residual. Only $U(-1)$ requires further analysis.

**Axial diamonds $D(s)$.** Use $y_0+x_1-y_2-x_3=0$. The vertical velocity on the left slit is $\lambda s$ or 0, on the right slit $-2$; the horizontal velocity on the lower slit is $4-3s$ or $4-s$, and on the upper segment $6-2s$. The four residuals are

$$ (\lambda-1)s,\quad(\lambda+1)s,\quad -s,\quad s.$$

All are nonzero for $0<s<1$. Only $D(1)$ remains.

**Oblique squares $Q(u)$.** Use $x_0+y_0+x_2-y_2-2x_3=0$. The two diagonal edges contribute

$$H(u)=S+\frac{80}{37}(c-u)+10-25(c+u).$$

Indeed, on the first diagonal the interpolation parameter is $\mu=(3/10-(c-u)/2)/(37/40)$, so its projected velocity is $4(1-\mu)=S+(80/37)(c-u)$. In particular,

$$H(0)=\frac{307363}{31820}\in(9,10),\qquad H'(u)=-\frac{1005}{37}.$$ For $u<0$ the remaining contribution is $-2(4+3u)$ or $-2(4+u)$, giving a positive residual (positive at zero, decreasing in $u$). For $u>0$ it is $-2(6-2u)$, giving a negative residual (negative at zero, decreasing in $u$). At the lower endpoint the extra right-corner ray increases $x_2-y_2$; at the upper endpoint it decreases it. At $u=0$ the central fan's left ray has horizontal displacement at most 0, its downward ray exactly 4, and its other branches at least 6. Since $9<H(0)<10$, none makes the residual zero. All oblique squares are excluded.

## 6. The five junction configurations

The same fan lemma handles the remaining four isolated squares and the two terminal squares. The following are the full fans, obtained by translating the incident limiting directions by the velocities in §1. All variables in this section are scaled displacement coordinates.

| Corner | Fan or defining relations |
|---|---|
| $J=(0,0)$ | Left ray $y=0,x\le0$; down ray $x=4,y\le-5$; right/up path $y=-2,x\ge8$, segment $(8,-2)$ to $(6,-1)$, and $x=6,y\ge-1$. On this path $x\ge6$, $x+y\ge5$, $x+2y\ge4$, $7x+9y\ge33$. |
| $K=(0,-1)$ | $k=1+(3/5)\min(l+4,0)$ or $k=3-(1/4)\min(l,0)$. |
| $C=(-1,0)$ | Line $v=\lambda$; ray $v=0,u\ge3$; ray $u=3+3v/7,\ v\le0$. |
| $N=(0,1)$ | $x\le4,y\le1$, one equality. |
| $P=(1,0)$ | $s=-2,p\le5$, or $p+s/4=9/2,\ s\le-2$. In particular $p+s\le3,2p+s\le8$. |
| $Q=(1,-1)$ | $q=10+r'$ for $r'\ge-4$, or $q=6$ for $r'\le-4$; hence $q\ge6$. |
| $A_*=(-2,0)$ | Right ray and upward-left ray from $(0,1)$; $v\ge1$ with equality for $u>0$. |
| $D_0=(-1,-1)$ | Line $u+v=S$ (interpolation at fraction $12/37$ along the diagonal). |
| $T_0=(-1,1)$ | Line $y=\theta$. |

### Upper terminal square $(C,J,N,T_0)$

Let $C=(u,v)$, $J=(x,y)$. By (5), $u=v+x-\theta$ and $N=(x-y+v,y-v+\theta)$. Its coordinate bounds give $x+\theta\le5$, excluding the right/up path of $J$.

On the left ray the first coordinate of $N$ is at most $\lambda<4$, so its second is 1: $v=\theta-1<0$, $u=x-1\le-1$, contrary to $u=3+3v/7>0$. On the down ray the first bound gives $v\le y\le-5$. But $u=v+4-\theta=3+3v/7$ implies $v=7(\theta-1)/4>-7/4$.

### Left diamond $(A_*,D_0,J,T_0)$

For $A_*=(u,v)$, $J=(x,y)$, (5) gives $u=S-y$, $v=S+2\theta-2y-x$. On the right/up path $x+2y\ge4$, so $v\le S+2\theta-4<1$. On the other two rays $u>0$ forces $v=1$, hence $x+2y=S+2\theta-1>0$, also impossible.

### Lower-left square $(D_0,K,J,C)$

Write $K=(k,l),J=(x,y),C=(c',d')$. By (5),

$$l=(y-x+S)/2,\quad c'=(S+x-y)/2,\quad d'=x+y-k.$$

On the right/up path $k\ge5-\lambda>3$, hence $k=3-l/4$ and $d'=(7x+9y+S)/8-3\ge(9+S)/8>\lambda$.

On the left ray $l>0$, so $k=1$ or 3 and $d'<0$. The slanted ray at $C$ gives $x/14=3-3k/7-S/2>0$, contrary to $x\le0$.

On the down ray $c'>3$ forces $d'\ge0$. Unless $K$ uses its descending left branch, $k\ge1$ and $d'\le-2$; on that branch substituting $k=1+3(l+4)/5$ gives $d'=9/5+7y/10-3S/10<0$.

### Lower-right square $(K,Q,P,J)$

Use coordinates $(k,l),(q,r'),(p,s),(x,y)$. The identity $q-p-s+y=0$ gives $y\le-3$, hence $x=4,y\le-5$. The identity $-2k+l+3q-2p-s+x=0$ excludes all branches of $K$ except its descending right branch, since otherwise $-2k+l\ge-6$, $q\ge6$, $2p+s\le8$.

On that branch put $l=-d$, $y=-z$ ($d\ge0,z\ge5$), $k=3+d/4$. Equation (5) yields

$$q=3+5d/4-z,\quad r'=-1-3d/4,\quad p=4-z+d,\quad s=-1+d/4-z.$$

Since $q\ge6$, $d\ge32/5$ and $r'<-4$. Hence $q=6$, $z=5d/4-3$, so $s=2-d<-2$ and $p+s/4=15/2-d/2<9/2$, excluding both rays of $P$.

### Terminal axial diamond $(C,K,P,N)$

With corners $(u,v),(k,l),(p,s),(x,y)$, (5) gives

$$p=k-l+v,\quad s=l+k-u,\quad x=v+k-s,\quad y=s-l+v.$$

If $K$ uses its descending left branch ($l\le-4$, $k=1+3(l+4)/5$):

- On the slanted ray of $P$, substitute $k=1+3(l+4)/5$ into the square equations and $p+s/4=9/2$. Eliminating $v-l/5$ gives $3x+5y=19$, contradicting $x\le4$, $y\le1$.
- On the horizontal ray, $s=-2$ implies $v\le l+3\le-1$ and $x=v+k+2\le2$. Hence $y=1$, $v=l+3$, and $u=27/5+8l/5<3+3v/7$ for $l\le-4$.

On all other branches $k\ge1$. The high line $v=\lambda$ gives $x\ge\lambda+3>4$, so $v\le0$. If $y=1$, then $u=v+k-1$ and $p+s=k+1$: for $k=1$ the former violates $u\ge3+3v/7$, and for $k\ge3$ the latter violates $p+s\le3$.

Thus $x=4$, $s=v+k-4$. On the upward left branch ($k=1$), $s\le-3$ forces the slanted ray of $P$, giving $l=5v/4-17/4<-4$. On the right branch, $k\ge3$ and $s\le-2$ give $v\le-1$. The lower ray of $C$ gives $l=-1+10v/7<0$, hence $k=13/4-5v/14$. Now $v+k\le2$ gives $v\le-35/18$, and

$$p=17/4-11v/14>5,\qquad p+s/4=65/16-5v/8>9/2,$$

so neither ray of $P$ is possible.

### The mixed square of side $3/2$

In counterclockwise order its corners are $(-1/2,-3/2),(1,-3/2),P,(-1/2,0)$. The second corner is on the vertical segment from depth 1 to $W$, so its magnified horizontal displacement equals $6(W-3/2)/(W-1)=7/2$. The fourth corner has nonnegative vertical displacement. But the square identity $x_2+y_2=x_1+y_3$ would then force $p+s\ge7/2$, contrary to $p+s\le3$ on the fan at $P$. This completes the exclusions.

## 7. Conclusion

If $M(P_t)$ failed to tend to zero, there would be a sequence of squares of side bounded away from zero as $t\downarrow0$. Their bounded vertices have a convergent subsequence, with nondegenerate limiting square on $G$. Section 3 lists all such squares; §§5–6 and the fan lemma exclude every one. Consequently $M(P_t)\to0$. The fixed disk established in §1 proves the theorem. $\square$

The same proof establishes the full parameter region (1), with arbitrary monotone polygonal upper walls. In particular, the counterexamples are not tied to one set of upper-lobe coordinates. The turning-point gap argument depends only on the profile slopes, their minimum separation at the outer chord, and the turning depths, not on the full list of edges. The remaining mixed-lobe classification still uses the indicated profile inequalities. This is a hand-checkable coordinate-geometric argument, not an externally reviewed or strictly coordinate-free proof.
