# Weak Rhombic Big Peg for connected circular sections

[Weak rhombic Big Peg](../README.md) · Geometric families · Research draft

**Theorem.** There is an absolute $c>0$ with the following
property. Let a Jordan domain $\Omega$ contain $B(D,\rho)$.
Suppose every circle about some point $O$ has connected
or empty intersection with $\Omega$. Then $\partial\Omega$
inscribes a rhombus of area at least $c\rho^2$. There is
no restriction on the location of $O$ or on the diameter.
Only the four vertices are required to lie on the boundary.
The constant is existential.

For example the two ends of each arc of a circular section
can turn through arbitrarily many revolutions with radius.
The center used for the sections may even be outside the domain.
The [companion argument](star-shaped.md) covers all
star-shaped Jordan domains by a different test.

We prove also a local version in which both ends of
the domain may have arbitrary geometry.
Set $t(Z)=|Z-O|$ and $C_r=\{Z:t(Z)=r\}$.

**Annular version.** There are absolute $c,\delta>0$.
Suppose $0<\alpha<\beta$ lie strictly between the least and
greatest boundary radii, with precisely two boundary positions
on each of $C_\alpha,C_\beta$. Assume the following.

* For $\alpha\le r\le\beta$ the section $\Omega\cap C_r$
  is a nonempty proper arc.
* The open band $\Omega\cap\{\alpha<t<\beta\}$ contains
  a disk of radius $\rho$.
* The two boundary positions at $\alpha$ are at distance
  at most $\delta\rho$. The arc $\Omega\cap C_\beta$ has
  length at most $\delta\rho$.

Then $\partial\Omega$ inscribes a rhombus of area at least
$c\rho^2$. No section hypothesis is required outside this
band. The same conclusion holds for a strip bounded by
parallel lines under the corresponding hypotheses, with
connected nonempty sections parallel to the lines,
precisely two boundary positions on each end line and
section lengths at both ends at most $\delta\rho$.

## Proof guide

Start with two short cuts as in [Chapter Q](../../rhombic-big-peg.md#ch-q).
A complication is a genuine rhombus with three contacts
on a short radial interval and a fourth at a very different
radius. The argument tracks their parity through four steps.

1. [The near tip](#part-1) uses changes of winding to remove one
   of the extra counts at the inner cut.
2. [The far tip](#part-2) gives a second comparison at the outer
   cut. Together they force the width of the band between the cuts
   to be small compared with its radius. This settles the case
   where the center stays a bounded distance from the disk.
3. [Angular excursions](#part-3) are measured on the remaining
   scale, where circles have a parabolic limit in rescaled
   coordinates. A degree argument excludes four possible
   boundary counts.
4. [The exterior arcs](#part-4) give two incompatible bounds
   for the difference of the squared-radius offsets at the cuts.

[Part V](#part-5) gives conditions allowing extra boundary
passages through the same band, and specifies where some of
the four vertices can be found. [Part VI](#part-6) shows
that in the linear case sections may be completely arbitrary
in a central strip occupying any fixed fraction less than one
of the disk projection. This also allows uncontrolled sections
beyond two short terminal crosscuts.

Section and equation numbers restart in each part.

## Reduction to two radial graphs

Suppose a bound fails, taking $\rho=1$ and both the
genuine area supremum and, in the annular version, the
terminal bounds tending to zero. By genuine we mean
that all four vertices are actual boundary positions.
Write $O=0$. We pass to subsequences as necessary.

At any intermediate radius the circle meets the interior
and the exterior, by connectedness and the existence of
boundary positions on both sides. Except at countably many
radii a connected section gives exactly two boundary
positions. In fact a boundary position outside the closure
of the section is a local extremum of radius. Otherwise
in a sufficiently small topological disk neighborhood with
connected intersection with $\Omega$ by Jordan–Schoenflies,
interior positions occur on both sides of this radius and
force a point of the section. The local extremum values
of a continuous function on a circle are countable by taking
maxima and minima on rational compact intervals in charts.

In the annular version each of the two arcs from a nearest
to a farthest boundary position traverses the band weakly
monotonically. Any reversal within it would repeat a whole
interval of levels, while the other arc also takes these
values. The two end circles have only two boundary positions
each, so there is one compact crossing on each arc, and the
remaining boundary consists of an inner arc of radii at most
$\alpha$ and an outer arc of radii at least $\beta$.

We may suppose the two crossings strictly increasing in
radius in the outward direction. Replace radius on each
crossing by a convex combination with a strictly increasing
affine function of its parameter with the same endpoints.
A small positive weight preserves the disjointness and gives
an embedded loop with the original end arcs. The strict
radial graphs may then be taken polygonal. For example first
interpolate angle linearly in radius in fine pieces, then
subdivide sufficiently finely into chords, which preserve
strict monotonicity since the smooth radial derivatives
are positive on each piece. The approximations are arbitrarily
close in parametrized positions. A slightly smaller disk
is retained by winding, and the new area suprema can still
be taken tending to zero. Indeed for each fixed curve,
if four approximating vertices give areas bounded below,
a convergent subsequence gives a genuine rhombus in the limit.

In the global theorem let $a_*,R_*$ be the boundary extremes.
The case $a_*=R_*$ is a circle. Otherwise both full arcs are
weakly monotone as above. When $a_*>0$ approximate by strict
arms with a single common tip at each extreme. Here are
details for the extreme arcs. Cut at nonexceptional radii
tending to the two extrema and approximate the retained
parts as above. Each omitted arc converges to an extreme
set, a proper embedded circular arc or a point, with the
cut endpoints tending to its ends. Take the lifted angular
interval between the cut tips that approximates this arc,
the short interval for a point. Join the cut tips through
the midpoint angle at the extreme radius, interpolating
linearly in angle and radius on each half. The interval
has length less than $2\pi$ so this gives two strict arms.
The same construction works just at the outer end for
$a_*=0$, leaving an arbitrarily small genuine inner arc.
These approximations may be taken uniformly close after
reparametrization, since on each nontrivial extreme set
the original argument is strictly monotone. Equivalently
one can check winding away from the original boundary by
confining each replacement to a small simply connected
neighborhood of the limiting extreme arc.

For positive traversal write the outward graph as $F$ and
the inward one as $G$, parametrizing both outwards. Use
continuous lifts
$$
      F(t)=t e^{if(t)},\qquad G(t)=t e^{ig(t)},\qquad
                        f<g<f+2\pi .
$$
The interior section goes in increasing angle from $F$ to
$G$. In the global approximation these lifts agree at the
outer common tip. At a positive nearest tip their difference
is zero for $O$ exterior and $2\pi$ for $O$ interior.
Indeed the upper part of the boundary above any intermediate
radius $r$ has change of argument $g(r)-f(r)$. To see this
close it by returning along the interior section at $r$.
The open section is a crosscut, so the upper and lower
arcs together with that crosscut bound the two pieces.
The upper piece lies above $r$ since the whole section
is used. Thus this loop has zero winding at $O$. This argument also
applies to the annular version with its arbitrary outer continuation. In the global
case the nearest tip assertion follows by total winding.

In the global approximation trim just inside each end at
levels $\alpha,\beta$, so the two lower positions are at
distance $o(1)$ and $\beta(g(\beta)-f(\beta))=o(1)$.
At $a_*=0$ use the small inner cut just described. If
$O$ is interior and $a_*\ge1/4$, choose the lower cut
also so that $g(\alpha)-f(\alpha)\to2\pi$. Otherwise a
disk of radius bounded below lies in the band. Indeed
for $O$ exterior the entire interior lies between the
extremes. When $a_*<1/4$ use a subdisk of radius $1/8$
centered half a unit farther from $O$ than $D$ along
its ray, using any ray if $D=O$. All choices of parameters
and approximation errors here are made for each fixed
index before taking limits.

Thus in either problem we have two strict polygonal graphs
over $[\alpha,\beta]$, with the inner and outer continuations
on their respective sides, satisfying
$$
       |F(\alpha)-G(\alpha)|=o(1),\qquad
                     \beta(g(\beta)-f(\beta))=o(1).
$$
After one more scaling, the supremum $M$ of genuine areas
tends to zero, the last two estimates still hold, and either

1. the inradius of the open band in $\Omega$ is one,
   attained by a disk centered at $D$, or
2. $\alpha=1$ and $g(\alpha)-f(\alpha)\to2\pi$.

In the first case we scaled by a largest disk radius in the
band and in the second by $\alpha$, both bounded below.
For convenience enlarge $M$ slightly to make it positive.

The strip assertion follows from the annular one. Use the
same reduction to two strict polygonal crossings, now in
the horizontal coordinate for vertical sections. Take a center $(-R,0)$ with
$R$ sufficiently large.
On compact sets $t-R$ tends in $C^1$ to the horizontal
coordinate, so the crossings are strictly monotone also
in radius. Cut just inside the two ends, first choosing
an arbitrarily small inward margin in the horizontal
coordinate and then $R$ large enough that the exterior
arcs miss the new band. The arc lengths at the cuts
approach the corresponding vertical lengths. A disk
of half the original radius persists. This proves the
assertion with adjusted absolute constants.

<a id="part-1" name="part-1"></a>

## I. Two cuts and the near tip

### 1. The two scans

**An angular test.** On levels $t/r=1+o(1)$ with
$M=o(r^2)$ a single graph has lifted angular range of
length at most $3\pi/2+o(1)$. If two such pieces have
a common limiting angle in real lifts, the same bound
holds for their combined range. Indeed rescale by $r$.
An angular interval strictly longer than $3\pi/2$ gives
four angles of a square strictly inside the available
angular intervals, avoiding their endpoints. In disjoint
small angular windows about these angles take true passages
crossing each window. Fix the first angle and solve the
two midpoint equations and the squared equal-side equation
at that vertex in the other three angles. The derivative
at the unit square is invertible. For example at
$1,i,-1,-i$ the columns for the midpoint equation are
$1,-i,-1$ and the remaining row is $(2,0,2)$.
The degree persists on the actual passages. Indeed
holding their angles and interpolating their radii to one
keeps the boundaries free in small fixed windows, and
each angular crossing has odd degree. This contradicts
$M=o(r^2)$. We will use this argument also for other
invertible angular tests.

For contacts in such a shell with physical separation
$o(r)$, the lift difference $g(v)-f(u)$ tends to zero
or $2\pi$ after extraction. These are the only possible
multiples of $2\pi$ by equal-level order and the single
graph bound. The combined range estimate applies after
shifting one graph by a full turn if necessary.

**Choice of a middle band.** There is a fixed small
$\eta>0$ such that for late indices no shell
$[r,(1+\eta)^3r]$, $r\ge1/4$, contains both a pair
with $|g(v)-f(u)|\le\eta$ and one with
$|g(v')-f(u')-2\pi|\le\eta$. Indeed otherwise take a
sequence with $\eta\downarrow0$, translate the lifts
together and pass to limits. The two limiting angular
ranges meet by the first pair and span at least $2\pi$
by the second pair. This violates the angular test.

Search in the full band for a pair with
$$
     \max(u,v)\le(1+\eta)\min(u,v),\qquad
                |g(v)-f(u)-2\pi|\le\eta .                     \tag{*}
$$
In case 1 restrict both radii to be at least $t(D)-3/4$.
In case 2 search the entire band, where the lower endpoints
qualify.

If such pairs exist let $z$ be the largest $\max(u,v)$
among them. Then $\beta>(1+\eta)z$ by the shell exclusion
and the top endpoint estimate. For all
$z<u,v<(1+\eta)z$ one has
$$
                 \eta<g(v)-f(u)<2\pi-\eta .
$$
Indeed the lower forbidden interval is excluded by the
same shell, the upper one by maximality, and the rectangle
of parameters is connected and contains equal-level pairs.
Divide lengths by $z\ge1/4$. There is now a fixed middle
band $[d-2p,d+2p]$ with $d=1+\eta/2$, $p=\eta/10$
on which every opposite pair is uniformly separated.
Choose $D$ at radius $d$ between the graphs. Throughout
the remaining argument $t(D)=d$ in the current units,
and we keep the notation for $M,\alpha,\beta$ after scaling.

If no such pair exists we are in case 1. Keep its units
and write $d=t(D)$, $p=1/2$. The opposite graphs have
uniformly positive cross-distance in
$[d-3/4,d+3/4]$. Otherwise a sequence of coalescing
pairs must have lift difference tending to zero since
$(*)$ is excluded. But the protected disk direction
lies strictly between the lifts with margins at least a
fixed positive constant times $1/d$ on this interval,
ruling out physical coalescence.

In either case there are no pairs $(*)$ above $d+p$,
and a whole fixed neighborhood of $[d-p,d+p]$
has uniformly positive cross-distance. Pass to a subsequence
where $d$ stays bounded or tends to infinity. In the latter
case we are in case 1 in its original units, with inradius
one in the open band.

**The cuts.** If $d$ stays bounded take $h\downarrow0$
slowly, with $M=o(h^2)$ and the terminal gaps $o(h)$.
If $d\to\infty$ take any sufficiently small fixed
$0<h<10^{-8}$. In both cases $h$ is much smaller than
$p$ and the middle cross-distance bound.

Grow the window $[d+p,u]$ outwards until the minimum
cross-distance on the two full graphs in the window
reaches $h$. Choose a minimizing pair of least sum of
radii. Do the same inwards from $d-p$, taking greatest
sum. Call the pairs $X_i,Y_i$ on $F,G$ respectively,
$i=L,R$ for near and far. Retain the arms between
their tips and add the straight caps $K_i=X_iY_i$.
Use $F,G$ also for the retained arms and $E_i$ for
each discarded exterior arc of the genuine boundary.

All retained cross-distances are at least $h$, with
equality only at the two tip pairs by the sum choices
and middle protection. Thus the caps miss all other
retained positions, giving a Jordan loop. Write
$$
          a=t(Y_L),\qquad b=t(Y_R),\qquad w=b-a .
$$
The same distance bound holds on the full scanned
window, including the pieces between the two tip
radii at each cut. In particular the smallest scanned
radius is at least $h/2$. We have
$$
        w\ge2p,\qquad w/h\ge10^8,\qquad b/h\to\infty .
$$

At the far cut the tips have lift difference tending
to zero, since $(*)$ is excluded there. Throughout any
shell $t/b=1+o(1)$ containing them, the combined lift range
therefore has length at most $3\pi/2+o(1)$ by the angular
test. If $a/h\to\infty$ the same assertion holds in a
shell about $a$, possibly shifting one lift by $2\pi$
**locally at this cut**. In these charts physical
coalescence relative to the radius implies closeness
of the lifted angles.

The capped loop winds once about $D$. The inner replacement
lies strictly below radius $d$. The outer replacement lies
above it, and $E_R$ has change of argument about $O$ equal
to the difference of the two tip lifts, by the upper
boundary comparison in the reduction. Thus it has the
same change as the straight cap. Their difference has
zero winding also about $D$.

### 2. Genuine placements and the odd count

Use positive cyclic rhombi on this loop modulo cyclic
relabelling. The regularized family has odd diagonal incidence
count at a generic point near $D$ by
[S §1](../../rhombic-big-peg.md#s-s-01) as applied in
[Q §3](../../rhombic-big-peg.md#s-q-03). As in
[Q §8](../../rhombic-big-peg.md#s-q-08)
there is a positive lower side bound at each fixed index.
Each point has a neighborhood with strictly monotone projection,
including at joins by the closest pair property. Four positions
in such a chart cannot give a cyclic parallelogram by the
midpoint equation. Use a cutoff below this bound. Throughout
we use compatible arbitrarily small perturbations on all the
parameter faces as in Q §8, retaining strict radial increase
on the individual arms. The later fillings can likewise be
perturbed on their interiors. For the nondegenerate counts
the four contacts are distinct, so their evaluations admit
independent variations, using the same variations on shared
faces. All errors can be taken arbitrarily small at each
index and witnesses on forced faces recovered by compactness.
Strict exclusions on compact sets can first be checked before
perturbation. We pass to subsequences throughout as needed.

For positive rhombi write $A,B,P,C$ in geometric order,
$U=B-A=P-C$, $V=C-A=P-B$ and $l=|U|=|V|$. We use
$$
\begin{aligned}
 t(A)^2+t(P)^2-t(B)^2-t(C)^2
      &=2U\cdot V=2l^2-|BC|^2=|AP|^2-2l^2,\\
 t(P)^2-t(A)^2&=2\lambda\det(B,C),\\
 t(B)^2-t(C)^2&=2\lambda^{-1}\det(A,P),
                  \qquad\lambda=|AP|/|BC|.
\end{aligned}                                                \tag{1}
$$
At a genuine placement two positions on each arm are impossible
since both diagonals would be mixed. For three on one arm the
first and last on that arm give a diagonal of length at most
$2M/h$. For four on one arm the first and third in radial
order are at distance at most $\sqrt{2M}$. Indeed write the
four in increasing radial order as $A,B,P,C$, using a
reflection for positive orientation. In coordinates about $O$
write
$$
 A=m-pe,\quad P=m+pe,\quad B=m-qJe,\quad C=m+qJe,
 \qquad m=xe+yJe
$$
for a unit vector $e$, positive half-lengths $p,q$ and positive
quarter-turn $J$. Radial order gives $x,y>0$ and
$|2px-2qy|<q^2-p^2$. Thus $p<q$ and $2pq\le M$.

We record also the local angular extremum in this frame.
When $x>p$,
$$
       \det(A,B)=-py-q(x-p)<0,\qquad
       \det(B,P)=q(x+p)-py>0,
$$
using $qx-py>(q^2-p^2)(x-p/2)/q$. Thus in a small angular
chart the intermediate position $B$ is below both neighbors.
In particular $x>p$ holds when the side is small compared
to the radius, since $y\le x+q/2$. Reflection reverses
the type of extremum.

Use the diagonal rule of Q §3 with an allowance for
four genuine contacts on one arm. A cap can have at most
two positions, necessarily consecutive. Two force side
at most $h$, exclude the other
cap, and leave the other two positions on one arm. Otherwise
the cap pair and the opposite side would be two minimizing
pairs in one wing. The farther cap contact in cap order from
that common arm cannot be the other arm's tip for the same
reason. Simultaneous visits to two tips are avoided by
compatible regularization.

Outside portions with adjacent contacts on different caps,
designate a diagonal by the following rules.

* For three genuine positions on one arm and one on the other
  use the lone position. For four on one arm use its first
  position in radial order.
* With one cap contact and both genuine arms present use its
  two neighbors. With just one arm present use the cap contact.
* With two on one cap use the farther contact specified above.
  With opposite contacts on different caps use the genuine pair.

The rules agree at transitions by order except when four
on one arm visit its far tip. There the one-cap rule uses
the last position in radial order, giving one switch.
Count these switches on $G$ by $m_G$. As in Q §3,
for a designated diagonal $AP$ in positive order the parity
$K_{AP}+K_{BC}$ of the arc windings about a generic point
near $D$ is independent of simultaneous reversal and changes
at each incidence or switch of designation. Here
$K_{XY}$ uses the positive parameter arc from $X$ to
$Y$ with the straight return, so $K_{XY}+K_{YX}=1$.

The upper adjacent placements have $A\in K_L,B\in K_R$
and $C,P$ on $G$ in
increasing radius. Let $n_{LF},n_{LG},n_{RF},n_{RG}$ be
the counts at $A=X_L,Y_L$ and $B=X_R,Y_R$ respectively,
modulo two. The outside designation is $AP$ at the first
and fourth faces and $BC$ at the other two. Using $AP$
through every adjacent portion, the upper contribution to
the switch count is therefore
$$
       S_G=n_{LF}+n_{RG}+m_G=n_{RF}+n_{LG}+m_G .
$$
The equality uses boundary parity on the upper adjacent
placements. The lower contribution is given by reflection.
By odd diagonal incidence one contribution is odd, say $S_G$.

Use $g_i$ for the genuine count
$$
        B=X_i,\qquad A,C,P\in G\quad\text{in increasing radius}.
$$
For $B$ on $K_R$ and $A,C,P$ in this order on $G$,
the three boundary counts are $g_R,m_G,n_{LG}$. Indeed
$P=Y_R$ would give $|A-X_R|\le |A-B|+|B-X_R|=h$,
contradicting uniqueness. The analogous test with $A$ on
$K_L$ gives $g_L+m_G+n_{RG}=0$. Here the count with all
four on $G$ through the near tip equals $m_G$ by considering
the entire four-on-$G$ family. Thus
$$
        n_{LG}=g_R+m_G,\qquad n_{RG}=g_L+m_G,\qquad
        1=S_G=n_{LF}+g_L=n_{RF}+g_R.                        \tag{2}
$$

### 3. The near-tip count

We prove $g_L=0$. Cyclically relabel this count as
$$
 A=X_L,\qquad C,P,B\in G\quad\text{in that order},\qquad
                   A,B,P,C\ \text{positively oriented}.
$$
In §§3–6 only, use $b=t(X_L)$ for the other **near**
radius, so $|a-b|\le h$.

Temporarily allow $A$ anywhere on the full scanned lower graph
from radius $a$ to $b$ if $a\le b$. Write $l$ for the side.
The mixed diagonal $AP$ has length at least $h$, so
$|BC|\le q=2M/h=o(h)$. We have $l\ge h$ and
$$
 t(A)^2-t(C)^2=t(B)^2-t(P)^2+2l^2-|BC|^2
                                      >2l^2-|BC|^2 .          \tag{3}
$$
In particular $g_L$ is empty if $b\le a$. Suppose
$\delta=b-a>0$. All three upper positions have radii in
$[a,b+q]$, so no exit is possible at the far end. If
$\delta\ge q$, transport $A$ from $X_L$ to radius $a$.
The terminal count is zero by (3). Thus for odd parity some
solution has $C=Y_L$. We exclude this face next.

### 4. The corner

Use axes with $C=(a,0)$, put $X=X_L$ and
$$
                 A-C=(x,y),\qquad B-C=(u,v).
$$
Then $x>0$ by (3), $t(B)\le a+q\le b$ and
$b^2-a^2>2h^2-q^2$, so $\delta> h^2/b$. The unsigned angle
$\eta$ between $C,X$ is acute. We first show, in the local
angle chart, that
$$
          -\pi/2<\arg A\le\arg X\le0,\qquad \arg B\ge0 .     \tag{4}
$$

If $a/h\to\infty$, the short-shell lift bound applies and
all displayed positions are in one small lifted chart, since
$l^2=O(ah)$ by (3). On the entire interval $[a,b]$ the
lower and upper ranges of lifted angles are ordered by the
same-angle test. Indeed their radial differences are at most
$h$, with strict inequality for interior levels. To identify
the order in this local chart use $\det(A,P)>0$ from
$t(B)>t(C)$, so the upper contact $P$ has larger angle
than $A$. Thus the lower range is
below $0$ and the upper above $\arg X$,
allowing equality at the ends. For $\arg A\le\arg X$ compare
distances to $C$ on the ray of $X$. The distance on $[a,b]$
is at most $h$ by convexity, with strict inequality at $a$
since the squared distance there is
$(a/b)(h^2-\delta^2)$. The distance cannot increase on
rotating toward $C$. For $\arg B\ge0$ instead compare
distances to $X$ on the ray of $C$. The value at $a$ is $h$
and the squared value at $b$ is
$(b/a)(h^2-\delta^2)<h^2$ by the offset inequality. Again
use convexity.

If $a/h$ stays bounded, scale by $h$ and take limits in this
paragraph. Now $a\ge 1/2$ by (3), $B=C$, $t(P)=a$,
$2ax=l^2$ and $y\le0$. For the last sign use
$\det(A,P)>0$ before passage to the limit since $t(B)>t(C)$.
In fact $y<0$. Otherwise $P=-C$, $2a=l\ge1$ and
$t(A)=3a\le a+1$, so $a=1/2$. The scanned lower point of
radius $a$ cannot have distance at least one from both
antipodes. Consequently $\alpha=\arg P\in(0,\pi)$.
The lift of the upper arc from $C$ to $P$ goes to
$\alpha$, since going to $\alpha-2\pi$ would cross the angle
of $A$, violating separation at an interior radius. Also
$\eta<\alpha$ by
$2a\sin(\eta/2)=\sqrt{(a/b)(1-\delta^2)}<1\le l$.
At finite indices the same crossing test therefore forces
$\arg X\le0$. On the scanned lower segment from $A$ to $X$
no angle strictly between $0$ and $\arg P$ can be crossed,
by comparison with this upper arc. If $\arg A>\arg X$
the distance comparison with $C$ above gives a contradiction,
since both angles are in $(-\pi/2,0]$. Finally $B$ has angle
near zero. It cannot cross below $\arg X$ after $P$ by the
same-angle test, and the distance comparison with $X$ gives
$\arg B\ge0$. Here the upper segment from $P$ to $B$ cannot
make a full turn past $\arg X$ in the other direction either,
since the whole upper arc from $C$ to $B$ is in a relative
$o(1)$ shell. This proves (4) also in this case.

Now $y\le0$, $v\ge0$ and $2xu+2yv=|BC|^2$, so $u>0$.
By (4) and $t(A)\le t(X)$ we have $A_x\le X_x$.
Since $x>0$ and $|A-C|\ge|X-C|$, also $A_y\le X_y$.
It follows that
$$
 |X-C|^2-|X-B|^2=2(X-A)\cdot(B-C)\ge0 .
$$
This contradicts uniqueness of the retained closest pair.
This finishes the case $\delta\ge q$.

### 5. A winding test for the small offset

Suppose $0<\delta<q$. If any genuine solution exists then
$a/h\to\infty$ by (3). Henceforth rename $X_L$ as $Z$,
write $T$ for the last of the three upper positions, and
$S$ for the first. The middle is necessarily $N=T+S-Z$.
Consider ordered pairs on the retained upper graph with
$$
 a\le p=t(S)<s=t(T)\le a+h/4,\quad
 |T-Z|=|S-Z|=l,\quad \det(T-Z,S-Z)>0 .                        \tag{5}
$$
For a genuine solution $T=B$, $S=C$, $N=P$ in the old
notation, and (5) holds. The small offset and (3) put all
these solutions at $s\le b+q$. For each pair (5) let $H$
be the mod-two winding about $N$ of the upper subarc between
$S,T$ closed by its chord. Its changes occur exactly at the
genuine solutions. The open chord cannot contain $N$ by
noncollinearity.

Work in axes with $Z=(b,0)$. Assuming odd $g_L$,
all upper positions in the band in the pair test are
strictly above the angle of $Z$ in the local lifts.
Indeed a genuine root has its middle upper contact above
$Z$ by the same determinant sign as in §4, with radius
at most $b+q$. A same-angle meeting with $Z$ in the band
would have distance less than $h$. Hence any of the upper
positions at distance at most $a/10$
from $Z$ lies in the upper half-plane, by the relative-shell
lift bound. The pair cannot become antipodal about $Z$,
since antipodality gives $l^2=O(ah)$ by averaging the two
squared radii. At $p=a$ the pair is impossible by closest
pair uniqueness. Near $S=T$ we have $H=0$ by uniform
continuity at each fixed index and $l\ge h$.

If $g_L$ is odd, an $H=1$ portion of the pair curve must
therefore run from a genuine solution to $s=a+h/4$,
allowing the endpoint values by closure. For wherever
$H=1$ or $N$ is a true contact, convexity gives
$c=t(N)\le s$. On such a portion $l<a/10$ throughout.
Indeed it starts with $l^2=O(a\delta+q^2)$ by (3),
and if $l\le a/10$ the horizontal components of $T-Z,S-Z$
have absolute values at most $0.4l$ by
$$
        2b(T-Z)_x=s^2-b^2-l^2,\qquad
        2b(S-Z)_x=p^2-b^2-l^2 .
$$
Thus the two vertical components exceed $0.9l$ and
$$
       0\ge c^2-s^2=p^2-b^2+2(T-Z)\cdot(S-Z)>p^2-b^2+l^2 .
$$
In particular $p<b$, $l^2\le 3a\delta$ and $c\ge s-2\delta$,
which proves the claim by continuity.

### 6. The second scan in the small band

In fact for every generic
$s\in[a+h/5,a+h/4]$ the number of $H=1$ pairs (5)
at that $s$ with $l\le a/10$ is odd. Apply boundary parity
on the same part of the pair curve, truncating at this $s$.
All the genuine roots lie below it, and the side cutoff
$a/10$ contributes nothing by §5.

Take one such pair at $s$ very near $a+h/4$ and follow the
vertical upward ray from $N$. Its height starts at
$N_y>1.8l$, above both ends of the chord. By $H=1$
the ray meets $G$ between $S,T$, necessarily at a radius
between $c\ge s-2\delta$ and $s$. Hence there is a generic
$s_0$ in $[a+h/5,a+h/4]$ for which $T_0=G(s_0)$ has
angle strictly higher than $Y_L$, in the small chart.
Indeed the abscissa of $N$ is $a+O(h)$ by §5 and
$(Y_L)_y\le h$.

Now fix this $T_0$ and vary $Z$ on the actual scanned lower
graph from $X_L$ back to radius $a$, writing $t=t(Z)$.
Use only $S$ on $G$ from $Y_L$ to $T_0$ with
$|T_0-Z|=|S-Z|=l\le a/10$, the same orientation, and the
winding $H$ of §5 with the moving $Z$. The relative-shell
lift bound and separation give the same signs in the
rotated coordinates based on $Z$. Indeed all angular
values on the upper piece are strictly higher than those
on the lower piece, by the same-angle test in a band of
width less than $h$. Thus at every pair contributing to
$H=1$, or on its closure,
$$
            p<t,\qquad l^2\le3a\delta .
$$
Here we use exactly the convexity estimate of §5 with $b$
replaced by $t$. Neither a side-cutoff event nor antipodality
is possible. A winding change at a true root is impossible
too, since $|T_0-S|\ge s_0-p\ge h/5-\delta$ contradicts
the short diagonal bound.

At $S=Y_L$ and $l\le a/10$ the angular differences of
$Y_L,T_0$ from $Z$ lie strictly between $0$ and $\pi$ in
that order. Hence
$$
       |T_0-Z|^2-|Y_L-Z|^2\ge(s_0-a)(s_0+a-2t)>0 .
$$
At the final $t=a$ the inequality $p<t$ is impossible.
This contradicts the odd initial count by continuation,
and proves $g_L=0$.

All uses of pair-curve parity may equivalently be made
with the mod-two degree of the scalar distance difference
on the part with odd winding. For the passage over true
contacts use generic transverse zeros. Substituting
$N=T+S-Z$ into the rhombus equations leaves the distance
equation and the two intersection coordinates of $N$ with
the intermediate arc. Their regularity gives exactly the
stated changes of winding on the distance curve. The
exclusions with strict inequalities persist under compatible
small perturbations at each fixed index. Closest-pair
exclusions at a tip are used only on compact sets off the
diagonal, since $H=0$ near the diagonal.

<a id="part-2" name="part-2"></a>

## II. The far tip and the width between the cuts

In this part **divide lengths by $h$**. Thus $a=t(Y_L)$,
$b=t(Y_R)$ denote the rescaled near and far radii, $b\to\infty$,
$w=b-a\ge10^8$, and
$$
              x=t(X_R)=b+\delta,\qquad -1\le\delta\le1 .
$$
The scanned opposite pieces have distance at least one.
Write $m=M/h^2\to0$ for the genuine area bound.
Use the relative-shell lift bound of Part I §1 throughout
the bands within five units of $b$.

Consider genuine rhombi
$$
 S,Z,T,N\ \text{positive},\qquad
 S,N,T\in G\ \text{in increasing radius},\qquad Z\in F .
                                                               \tag{1}
$$
Here $F$ is the retained lower arm. As in Part I we use
compatible regularization. We prove in §§1–4 that the total parity at
$Z=X_R$ of the genuine portions of (1) attached to the
face $T=Y_R$ is **even**. In particular in the genuine
three-on-one-arm transfer from $X_L$ to $X_R$ this latter
face contributes zero. A portion means a connected component
of the genuine one-manifold.

### 1. A band free of roots at the far tip

Write $s=t(S)$, $p=t(T)$, $c=t(N)$, $t=t(Z)$, and $l$ for
the side. The diagonal $ST$ has length at most $2m$ since
the other is mixed. Thus $s,c,p$ are within $2m$ of each
other. The squared-radius identities give
$$
        t^2-c^2=(p^2-c^2)+(s^2-c^2)+2l^2-|ST|^2 ,
           \qquad t^2-s^2=p^2-c^2+2l^2-|ST|^2>0 .           \tag{2}
$$

On a connected family in the last two units of $s$,
the $s$ sweep is $O(m)$. Indeed (2) gives $l=O(\sqrt b)$
there, and all four contacts are in a small common angular
chart. The ordinate $b\arg N$ exceeds both neighboring
ordinates by $(1-o(1))l$. To see the sign use
$\det(Z,N)>0$ from $p>s$ and
$N-Z=2(N-S)+(S-T)$. The radial component of $N-S$ at $S$
is $O(m+l^2/b)=o(l)$, since $l\ge1$. Minimize the upper
ordinate on the interval swept by $c$. If that interval has
length greater than $4m$, at this minimum one of the two
neighbors is still on it, a contradiction. The same bound
up to $4m$ more holds for $s$. This also prevents an attached
component from leaving this local band.

Components meeting $T=Y_R$ therefore have $s=b-O(m)$.
Assume their total parity at $Z=X_R$ is odd. Passing to a
subsequence we may assume $\delta$ converges with nonnegative
limit, by (2) at such an endpoint.

There is a fixed open interval $I\subset(1/5,1/4)$ such
that eventually no (1) at $Z=X_R$ has $b-s\in I$. Here
and below pass to subsequences as needed. In axes toward
$X_R$ use coordinates
$$
               u=t(\cdot)-b,\qquad y=\sqrt b\,\arg(\cdot).
$$
At a limit with $b-s=v\in[1/5,1/4]$, (2) gives
$l^2/b\to v+\lim\delta$. By the angle signs, the true upper
arc from $S$ through $N$ to $T$ crosses all compact height
intervals in
$$
                (\sqrt{v+\lim\delta},\,2\sqrt{v+\lim\delta})
$$
at $u\to-v$.

Two distinct sufficiently close such fibers are impossible.
Indeed for gap $\Delta>0$ take an inner contact at a common
interior height $y_0$, then three outer contacts at
$y_0-\sqrt\Delta,y_0,y_0+\sqrt\Delta$. In physical
coordinates with horizontal translation by $b$ and vertical
division by $\sqrt b$ the limiting chart is
$(u-y^2/2,y)$. The four contacts give a simple solution of
the two midpoint equations and the equal-side equation
divided by $b$ in squared form, varying the three outer
heights. The vertical midpoint equation and the side test
first give symmetric heights about $y_0$ and middle height
$y_0$, then the horizontal equation fixes the squared offset
to $\Delta$. The degree persists on angular crossings, as
in Part I §1. The area divided by $\sqrt b$ tends to a strictly
positive value. This is impossible. Taking Hausdorff limits
of the compact sets of available $v$ therefore gives the
stated interval $I$.

It follows that for every generic $v\in I$, the count at
$Z=X_R$ with $s\ge b-v$ is odd. Indeed within this last
quarter unit the other components meeting this face have
both endpoints there
and $s$ sweep $O(m)$, so contribute evenly away from the
edges of $I$. We shrink $I$ slightly to ensure this.

### 2. Winding in the band

For ordered $S,T$ on $G$ with $b-v\le s<p\le b$ take pairs
$$
 |S-Z|=|T-Z|=l\le b/10,\qquad
                    \det(Z-S,T-Z)>0.                         \tag{3}
$$
Set $N=S+T-Z$ and use the mod-two winding $H$ about $N$ of
the subarc from $S$ to $T$ closed by its chord. For now
$Z=X_R$. We will also allow $Z$ on the retained lower graph
from $X_R$ back to radius $s$ when $s=b-v$ is fixed.
In this latter comparison $s\le t\le x$.

At $H=1$ and at true roots one has
$$
                   \min(s,t)\le c\le p .                    \tag{4}
$$
The upper bound is convexity. If $c<\min(s,t)$ then $t>c$, so
$\det(S,T)>0$ by the diagonal equations. Thus $O$ and
$N$ are strictly on the same side of the chord line.
The segment from $O$ to $N$ misses the loop, whose winding
about $O$ is zero. Indeed the endpoints are in a small
angular chart in the real lifts by (3) and the shell bound.
This proves (4). On the fixed cut $s=b-v$ its lower bound
is $s$, since $v>1/5$ and $\lim\delta\ge0$.

The side cutoff has no contribution. In fact $l=O(\sqrt b)$
on this part. Otherwise along a subsequence
$l/\sqrt b\to\infty$ and both $S-Z$ and $T-Z$ have radial
components of absolute value at most $0.06l$ in axes at
$Z$, by (3) and the bounded radial differences. Thus their
dot product has absolute value at least $l^2/2$, contradicting
$$
           2(S-Z)\cdot(T-Z)=c^2-s^2-p^2+t^2=O(b).
$$
No antipodality about $Z$ occurs. If $t>b$ the midpoint
is impossible by convexity, and if $t\le b$ the scanned
upper and lower contacts under consideration all lie in
a band of width $1/4$. At these levels all upper angles
exceed all lower angles by the same-angle test, ruling
out antipodality in the small chart. Near $S=T$ we have
$H=0$ by compactness and $l\ge1$.

At fixed $Z=X_R$ the end $T=Y_R$ is impossible by the
closest-pair uniqueness. The winding changes precisely at
the true roots (1). By boundary parity for every generic
$v\in I$ the number of $H=1$ pairs (3) at $s=b-v$ is odd.

### 3. A high upper position

We can choose such a generic $v$ for which
$$
                         \arg S>\arg Y_R+0.6/b .                   \tag{5}
$$
To see this start at an interior value of $I$ and take
any contributing pair there. If $l\to\infty$, in the
frame toward $Z=X_R$ the two vectors $S-Z,T-Z$ are almost
vertical. Their dot product is at least $(x^2-p^2)/2$ by
(4). If $\delta$ has positive limit this forces both to
point up, since $\det(Z,N)>0$. If its limit is zero then
both point up by the same-angle test in a band of width
less than one. Either way (5) follows since $|Y_R-Z|=1$.

If $l$ is bounded, (4) and the dot product bound give
$p\ge x-O(1/b)$, so $\delta\to0$ and $p=b+o(1)$.
Also $c=s+o(1)$. The horizontal components of $S-Z,T-Z$
are absolutely at most $0.3$ and the vertical components
are positive, hence exceed $0.9l$. Therefore $N$ has
ordinate exceeding $1.8l$, and is above the chord in angle.
On the circle of radius $c$, follow increasing angle from
$N$ to a ray outside the lifted range of the subarc and
chord. This can be done without crossing the chord by the
$3\pi/2+o(1)$ bound. Since $H=1$ this path meets the upper
graph. Thus its position at radius $c$ has angle exceeding
that of $Y_R$ by at least $0.7/b$. Since $c=s+o(1)$ we can
take a nearby generic cut still in $I$, proving (5).

### 4. Moving the genuine lower point

Fix this $S$ and follow $Z$ back on $F$ to radius $s$.
Use the same $H$ on (3). The endpoint $T=Y_R$ is still
excluded. Indeed $\arg Z\le\arg Y_R$ by scanned separation
on the interval of length at most one on either side of
$b$. The small chart applies at a putative end.
Put $\eta=\arg Y_R-\arg Z\in[0,0.11]$. By (5),
$$
\begin{aligned}
 |S-Z|^2-|Y_R-Z|^2
 &\ge (s-b)(s+b-2t\cos\eta)
        +2ts\big(\cos\eta-\cos(\eta+0.6/b)\big)\\
 &\ge -1/16-0.3b\eta^2+0.3+0.9b\eta>0 .
\end{aligned}
$$

At the final $t=s$ no $H=1$ pair remains. By the
same-angle test both positions are above $Z$, and the two
vectors from $Z$ have horizontal components absolutely at
most $0.3l$ by the bounded radial differences and
$l=O(\sqrt b)$ with $l\ge1$. Thus their dot product is
positive, contradicting $c\le p$.

The number of winding changes along this comparison is
even. Indeed they are the intersections of the genuine
one-manifold (1) with this fixed $s$ cut, since every
such intersection has $t>s$ by (2), hence is included.
Every component through the cut is closed. It cannot reach
$X_R$ by the open gap $I$ and the $O(m)$ sweep. It cannot
reach $T=Y_R$ by the same sweep and short diagonal, nor
either near tip. Consequently each component contributes
an even number of intersections. This contradicts the
odd initial count and finishes the proof.

### 5. A common cut in three genuine families

Return to labels $A,B,P,C$ with $A,C,P$ in increasing
radius on $G$. We will use three genuine families, allowing
$B$ in turn on

1. the lower retained arm $F$,
2. the upper arm $G$ with $t(B)>t(P)$,
3. the true far continuation $E_R$ from $X_R$ to $Y_R$.

The first family is (1). We use a common cut
$s=t(A)=b-v$, now for $3<v<4$.

In each family the sweep of $s$ on a connected portion
in this band is $o(1)$. Indeed $|AP|\le2m$ in the
first family and $|AP|\le\sqrt{2m}$ in the second by
Part I §2. In the third, whenever $s\le b-3$ we have
$|BC|\ge1/4$. Otherwise $t(B)\ge b-1$ and
$t(P)>t(C)>b-5/4$ give opposite signs in
$$
         s^2+t(P)^2-t(B)^2-t(C)^2=2l^2-|BC|^2
$$
for late indices, since $l\ge t(B)-s\ge2$. Thus
$|AP|\le8m$ here.

Thus $t(C),t(P)$ are within $o(1)$ of $s$. When
$|AP|=o(l)$ the lifted angle of $C$ differs strictly
from both neighbors on the same side. In fact the angles
of $A,P$ differ by $o(l/b)$ by the shell bound, whereas
each distance to $C$ is $l$ and the radial differences
are $o(l)$. This applies to the first and third families
even for large $l$. In the second when $l\to0$ use the
exact extremum calculation of Part I §2 after reflection.
This covers every sequence. By continuity the strict
angular extremum has constant type on a connected portion.
The sweep estimate follows as in §1.

Choose a generic cut $s_*=b-v_*$ in a fixed open interval
of $v$ values free of roots at the two faces $B=X_R,Y_R$,
passing to a subsequence. Such an interval exists by
the angular test of §1. In detail, for a root with
$v\to v_0\in[3,4]$ at $B=X_R$ the upper graph crosses the
same limiting heights as there, between
$\sqrt{v_0+\lim\delta}$ and twice that value. At $B=Y_R$
the formula is the same with $\delta$ replaced by zero.
This follows from $|AP|=o(1)$ and (1) of Part I, including
the sign $\det(B,C)>0$. The two types separately have
only finitely many limiting levels in a common Hausdorff
limit, by the same test. Choose the cut away from
the edges of the free interval.

Every component meeting this cut is closed. The sweep
estimate prevents leaving the free interval and all
endpoints are excluded there. In particular the
intersection count at the cut is even in each family.

In the first family above the cut, $B=X_L$ is impossible
by (2). All components meeting $P=Y_R$ stay at the far
end, and the total there is even by §§1–4. Thus the count
at $B=X_R$ below the cut is $g_R$. In the second family
above the cut the only tip is $B=Y_R$, so the count
there below the cut is $m_G$. In the third family below
the cut, $P=Y_R$ is impossible by shortness of $AP$.
Consequently
$$
    \#\{A=Y_L,\ B\in E_R,\ C,P\in G\ \text{in increasing
                   radius}\}=g_R+m_G=n_{LG}.                 \tag{6}
$$
At a tip common to two families we have the same face
with the same regularization.

### 6. The far filling

Fill $E_R\cup K_R$ by a disk $D_R$ in parameter space,
keeping $t\ge b-2$. Indeed the loop has zero change
of real argument about $O$ by Part I §1. Fill in the
lifted $(t,\theta)$ coordinates.

Keep $A=X_L$ or $Y_L$, and take $B\in D_R$ and $C,P\in G$
in increasing radius. A zero $BC$ diagonal is impossible
by the same comparison as in §5, and a zero $AP$ diagonal
is excluded by separation or order. The face $C=Y_L$
gives a short side, impossible by the gap. At $A=X_L$
the genuine face $B\in E_R$ is empty since $AP$ is mixed
and $BC$ cannot be short. At $A=Y_L$ the genuine face is
counted in (6). The cap faces give $n_{LF}=1$ and $n_{LG}$
by Part I. Thus
$$
 \begin{aligned}
  \#\{A=X_L,\ B\in D_R,\ C\in G,\ P=Y_R\}&=1,\\
  \#\{A=Y_L,\ B\in D_R,\ C\in G,\ P=Y_R\}&=0 .               \tag{7}
 \end{aligned}
$$

At a witness to the first count, if $\det(A,P)<0$,
then $b-2\le t(B)<t(C)\le b$. Thus
$$
     |BC|^2-|AP|^2
       =2(t(B)^2+t(C)^2-t(A)^2-t(P)^2)>0
$$
since $w\ge10^8$. The diagonal formula of Part I gives
$\det(A,P)\ge-2b$. Consequently in either case
$$
                      \det(Y_L,Y_R)\ge-3b .                  \tag{8}
$$

### 7. The width estimate

Keep $B\in D_R$, $P=Y_R$, $C\in G$ and move $A$ along
the true near arc $E_L$ between the two choices in (7).
Since $AP$ spans the gap, the genuine face $B\in E_R$
would require a short $BC$, impossible as before. The
same comparison excludes a zero diagonal. The cap face
gives a short side, and $C=Y_R$ is a collision.
Therefore we obtain a witness at $C=Y_L$.

Write $U=P-C=B-A$, $V=C-A=P-B$ as in Part I. Here
$l=|Y_R-Y_L|\ge w$. Use axes in which $U=(l,0)$, so
$V_y>0$. We have $t(A)\le a+1$, $t(B)\ge b-2$. Hence
$$
          C\cdot V\ge l^2/2-2b,\quad
          P\cdot V\le l^2/2+2b,\quad V_x\le4b/l.
$$
By (8), $C_y\le3b/l$, and $2l C_x=b^2-a^2-l^2$.
If $C_x\le0$, then
$$
      C\cdot V\le-l C_x+3b=(l^2-(b^2-a^2))/2+3b,
$$
contradicting $w\ge10^8$. Thus $0<C_x\le bw/l$.
Now $C\cdot V\le4b^2w/l^2+3b$, giving
$$
           l^4\le8b^2w+10bl^2,\qquad l^2\le4b\sqrt w .
                                                               \tag{9}
$$
In particular $w^3\le16b^2$, so $w/b\to0$.
The estimates and limiting witnesses can be taken on
the original scans by compactness after regularization.

This already excludes the bounded $d$ case of Part I §1.
Indeed returning momentarily to its units gives
$w^3\le16hb^2$, whereas $w\ge2p$ and $b\le d+w$ with
$p>0$ fixed and $h\to0$. Thus for the remainder we are
in the case of a distant center, with an upper bound of
one for the inradius of the open band in the original
units and $h$ arbitrarily small but fixed. The whole
scanned window now lies in the relative shell about $b$,
so both original angular lifts together have range of
length at most $3\pi/2+o(1)$.

<a id="part-3" name="part-3"></a>

## III. Excursions in the radial band

### 1. Scaling and regular levels

Change units once more so the width $w$ of Part II is
one. Write $e=1/w$ for the cap length in these units.
With radii again denoted by $a,b$ we now have
$$
         b=a+1,\qquad a\to\infty,\qquad
         0<e\le10^{-8},\qquad M=o(e^2),
$$
where $M$ is the rescaled genuine area bound.
Pass to subsequences and put
$$
     \epsilon=\lim e,\qquad W=\lim(t(X_R)-a),\qquad
                    |W-1|\le\epsilon .
$$
Since before both changes of scale the width was $h/e$,
the inradius of the open band in these new units is at most $e/h$,
where $h$ is still fixed.

Use coordinates
$$
              u=t-a,\qquad y=\sqrt a\,(\arg-\arg X_R)
$$
in the common lifted chart. For bounded $u,y$, in axes
toward $X_R$ the physical coordinates satisfy
$$
       Z_x-a=u-y^2/2+o(1),\qquad Z_y/\sqrt a=y+o(1).           \tag{1}
$$
The convergence is smooth on compact sets. The height
of $Y_R$ tends to zero. By (8)–(9) of Part II both near
tips have a common limiting height $k$ after extraction,
with
$$
                k\le0,\qquad k^2\le4\sqrt\epsilon .
$$
Indeed in these units $|Y_R-Y_L|^2/b\le4\sqrt e$ and
$\det(Y_L,Y_R)\ge-3be$, and the shell bound gives
closeness in real lifts.

The angular test of Part II §1 in this chart excludes
two crossings of a common height interval at distinct
limiting radial coordinates with gap $\Delta$ if its
length is greater than $2\sqrt\Delta$. It applies also
after recentering the angular chart.
Pass to Hausdorff limits of the upper graph in
$(u,y)\in[0,1]\times[-\infty,\infty]$, allowing the small
endpoint errors. Fibers are intervals by continuity.
Outside a countable set they are singletons, possibly
infinite. Indeed any two fibers containing the same fixed
open height interval are separated by a fixed positive
radial gap by the angular test. Call the singleton levels
regular and write $g(u)$ for their values. All compactly
contained angular intervals in a fiber supply actual
crossings with radial width tending to zero.

### 2. Four genuine counts

For $B=X_R$ or $Y_R$ consider the two types
$$
\begin{array}{ll}
 \mathcal G: & A,C,P\in G\quad\text{in increasing radius},\\
 \mathcal E: & A\in E_L,\quad C,P\in G\quad\text{in increasing radius}.
\end{array}                                                   \tag{2}
$$
All are genuine. At $B=Y_R$ use $t(P)<b$. The $\mathcal G$
counts are $g_R$ and $m_G$. We show that all four parities
are zero.

At $\mathcal G$ roots the diagonal $AP$ is short, of
length at most $2M/e$ or $\sqrt{2M}$ for the four-on-one-arm
case. For $\mathcal E$ roots it is also short. Otherwise
$BC$ would be short, so $B,C,P$ are at the far end and
(1) of Part I is impossible. In this latter type $t(A)\le a$ because
any discarded point of radius greater than $a$ lies on the
fully scanned lower segment, separated from $P$.
Thus $t(A),t(C),t(P)$ are within $o(e)$ of one another,
and for $\mathcal E$ all are $a+o(e)$.

On a connected family of the first type with $B$ allowed
along $F$ or the upper graph past $P$, the sweep of $t(P)$
is $o(e)$. The extremum proof of Part II §5 applies over
this entire band. Indeed $|AP|=o(e)$ in either case.
For $B$ on $F$, $l\ge e$, and for four on $G$ we can
always use the exact extremum calculation since
$l=O(\sqrt a)$ by (1) of Part I.

Write $L=W$ for $B=X_R$ and $L=1$ for $B=Y_R$.
At limiting $u(P)=p<L$ the genuine roots of (2)
satisfy
$$
       l/\sqrt a\to\sqrt{L-p},\qquad
       y(A),y(P)\to\sqrt{L-p},\qquad
       y(C)\to2\sqrt{L-p}.                                  \tag{3}
$$
Indeed $t(A)<t(P)$ and $\det(B,C)>0$ by Part I (1).
The same identities and shortness of $AP$ give the
stated lengths and heights. No such interior $p$ is regular.

Suppose one count in (2) is odd. For **every** regular
$0<p<\min(1,L)$ the count with $u(P)\le p$ is odd for
late indices. For $\mathcal E$ this is immediate.
For $g_R$ follow the genuine components with $B$ allowed
on the lower arm. Include the full scanned segment down
to radius $a$ if $t(X_L)>a$. On the extended segment the
same short-diagonal and sweep bounds hold by scanned
separation. At the inner end no root is possible since
$t(B)>t(A)\ge a$ by (2) of Part II. At the other end
components ending twice at $X_R$ contribute evenly on
either side of the cut by the sweep and (3). Those
meeting $A=Y_L$ have $u(P)=o(e)$, and those meeting
$P=Y_R$ contribute evenly at $X_R$ by Part II §§1–4.
Indeed the latter components stay near the far tip, so
the extension does not affect them. For $m_G$ use the
four-on-$G$ family, with only $A=Y_L$ as other boundary.

In all cases odd parity forces a genuine witness with
$u(P)=o(e)$. Thus (3) at $p=0$ and the near-tip value
$k\le0$ give an initial upper crossing of every compact
height interval in $(0,\sqrt L)$ at $u=o(e)$.

### 3. A lower bound on the entire upper graph at regular levels

We claim
$$
             g(p)\ge\sqrt{L-p}
             \qquad(0<p<\min(1,L)\ \text{regular}).           \tag{4}
$$
We include a variant for later use. Allow the fixed true
point $B$ to have limiting coordinates $(L,z_B)$ with
$z_B$ bounded. Measure all angles in this paragraph from
$B$, and all scaled heights relative to $z_B$. Assume
that the near tip height in these new coordinates is less
than some
$$
                        0<\kappa<\sqrt{L-p}
$$
and that the count up to $p$ is odd, with (3) relative
to $B$. For $\mathcal E$ require also that the terminal
$X_L$ shares this same near tip height, as it does here.
The conclusion will be $g(p)\ge z_B+\sqrt{L-p}$.

For the appropriate type in (2) take pairs $A,P$ with
$u(P)\le p$, $|A-B|=|P-B|=l\ge\kappa\sqrt a$ and positive
orientation $\det(B-A,P-B)>0$. Put $C=A+P-B$ and write
$\theta$ for angles relative to $B$. On $G$ these are real
lifts. Put $r=t(A)$ in type $\mathcal G$, $r=a$ in type
$\mathcal E$. In type $\mathcal G$ impose also $l\le a/10$.
Count the portions of the distance curve on which
$$
 \begin{gathered}
   r<t(C)<t(P),\qquad 0<\theta_P<2\pi/3,\qquad
        \theta_P<\theta_C<5\pi/4,\\
                     \theta_{G(t(C))}>\theta_C .             \tag{5}
 \end{gathered}
$$
The angle of $C$ is taken in the indicated interval.
The boundary where the last test is equality consists
of exactly the genuine roots under consideration by (3).
We check that the only other possible boundary is
$u(P)=p$.

Indeed take limits at any putative boundary. If $l/a$
has positive limit, divide all positions by $a$, suppressing
limit notation. Then $B=1$ and $P,C$ are on the unit
circle. Since $P$ is equidistant from $B,C$, we have
$P=e^{i\theta}$, $C=e^{2i\theta}$ and
$A=(2\cos\theta-1)e^{i\theta}$, with $0<\theta\le\pi/2$
since $|A|\le1$. Here $C=B$ is excluded by the angle
inequalities. In type $\mathcal G$, or at an endpoint
of $E_L$, $|A|=1$ would force $\theta=\pi/2$.
This contradicts either $l/a\le1/10$ or the near-tip
angles. Thus in this case only an interior position of
$E_L$ is possible, with strict angle inequalities.
At $t(C)=a$ the upper angle is too small, and at
$t(C)=t(P)$ it is the angle of $P$, again too small.

If $l=o(a)$ then $\theta_P\sim l/a$ and
$\theta_C-\theta_P\sim l/a$ from the radial bounds on
$P,C$ and the mutual distances. Also $\theta_A\sim l/a$
in the local physical angle chart, and $t(A)\sim a$,
by $A=B+C-P$. Thus in type $\mathcal E$ we must have
$t(A)\le a$. The omitted scanned lower segment with
$t(A)>a$ has angle at most that of $Y_L$, by the
same-angle test, and when physically close in angle the
real lifts agree. The same comparison excludes either
near-tip endpoint of $E_L$ as well as $A=Y_L$ in type
$\mathcal G$.

At $t(C)=r$ the upper angle is strictly smaller than that
of $C$, by the near-tip height or the angle of $A$ in
type $\mathcal G$. At $t(C)=t(P)$ this again follows
from the angle of $P$. The lower side cutoff cannot occur
since $t(C)\ge t(A)$ gives
$$
  2l^2\ge2(A-B)\cdot(P-B)
            =t(C)^2-t(A)^2+t(B)^2-t(P)^2
            \ge 2a(L-p-o(1)).
$$
Finally the zero-orientation cases are $A=P$ or $B=C$,
excluded by the same tests. These arguments apply on
the closures of (5), including if equality holds in the
last test.

By parity there is a pair on $u(P)=p$ in (5). If its
height stays finite then $l=O(\sqrt a)$ and the last
inequality implies
$y(P)-z_B\ge\sqrt{L-p}-o(1)$. Otherwise the positive
lift already gives the result. This proves (4) and
the variant.

### 4. When the normalized cap lengths tend to zero

Suppose $\epsilon=0$. Then $W=L=1$ and $k=0$.
Take a compactified limit also for the lower graph.
At levels in $(0,1)$ regular for both graphs the values
coincide. Indeed otherwise an open rectangle of finite
heights lies between them for all late indices, by
compactness. This supplies a fixed positive disk in
the open band in these units. A fixed radial gap and angular gap of order
$1/\sqrt a$ suffice, since the physical angular lengths
are of order $\sqrt a$. This contradicts the upper bound
$e/h\to0$ on its inradius.

By (4) at common regular levels arbitrarily close to zero,
the lower graph must rise from height close to zero through
$[1/4,3/4]$ at $u=o(1)$. The upper rise already occurs at
$u=o(e)$ by §2. We compare the two.
On the lower rise take a crossing of the whole interval
$[1/4,3/4]$ staying in this height range. Its $u$ coordinates
are between $-e$ and $R=o(1)$, where $R\ge4e$ can be
increased as needed. Divide this radial range at $4e$
and then into dyadic bands $[D,2D]$ starting at $D=4e$.
For the first band $[-e,4e]$ put $D=e$. The sum of
$\sqrt D$ over all bands is $O(\sqrt R)=o(1)$. Each band
covers an interval in height by radial monotonicity.
Hence some band covers an interval of length
$\ell$ with $\ell/\sqrt D\to\infty$.

Divide that interval into disjoint height blocks of length
$10\sqrt D$. Both the lower passage in the selected band
and the initial upper passage cross every block. On both
passages choose disjoint ordered crossings by taking first
visits to the successive upper levels and the last preceding
visits to their lower levels. Since the sum of the radial
widths is $O(D)$, we obtain a block with
both widths $o(D)$. The radial coordinates differ by at
most $6D$ and at least $cD$ for an absolute $c>0$.
For the first band compare positions at equal angle by the
opposite-arm separation $e$, and for the others use
$D-2e\ge D/2$.

Divide lengths by $D$ and recenter angles at the block.
The new base radius is $a/D\to\infty$, the angular height
interval has length ten and the two limiting radial levels
differ by a number in $[c,6]$. The angular test of §1 applies since
$M/D^2\to0$. This contradiction proves the four vanishings
when $\epsilon=0$.

### 5. A degree test allowing exceptional fibers

Suppose now $\epsilon>0$. Put $H=\sqrt L$.
We have an initial rising crossing on $G$
of every compact height interval in $(0,H)$ at $u=o(1)$,
end height tending to zero at $1$, and (4). The following
test uses only regular levels of the upper graph.

Suppose a lower position has finite limiting coordinates
$(x,z)$. Take
$$
  \max(0,z)<y_0<y_1<H,\qquad
  D_i=y_i-z,\qquad q=x-D_0^2 .
$$
We obtain a contradiction if
$$
 \begin{gathered}
  D_1^2>x,\qquad 0<q<\min(1,L-y_0^2),\\
          g(u)>2y_0-z\quad(0<u\le 1-q,\ u\text{ regular}).
                                                               \tag{6}
 \end{gathered}
$$
We require these inequalities with a little slack, also
on increasing $1-q$ slightly. In particular the last one
follows from (4) if
$L-1+q>(2y_0-z)^2$.

Here is a choice avoiding exceptional coincidences. Take a
small compact connected set of limiting lower positions around
$(x,z)$ inside the strict conditions with positive diameter.
Such a set exists by taking a true subarc to a fixed small
distance and passing to a Hausdorff limit. We can shrink the
neighborhood to preserve all the strict margins. For all but
one value of $y_0$, $x-(y_0-z)^2$ is nonconstant on this
set, by comparing two different positions. Also for almost
every $y_0$ the closed set $T$ of radial levels at which
the upper limiting fiber contains $y_0$ has measure zero,
by Fubini and countably many exceptional levels. Thus we
can vary $y_0$ slightly and take a lower position in the set
so that $q$ is regular and
$$
           (T-q)\cap\big(\{0\}\cup
                 \{\text{exceptional levels}\}\big)=\varnothing .
                                                               \tag{7}
$$
Use actual lower positions $X$ tending to this choice.

Choose $A$ along an initial rising crossing of a slightly
enlarged range $[y_0-\eta,y_1+\eta]\subset(\max(0,z),H)$,
so $u(A)=o(1)$. Use $P$ along $G$ from
a small fixed regular $0<p_*<q$ with $g(p_*)>y_1$ to
the far end. Such a level exists by (4). For
$D_0\le D\le D_1$ impose the two equations
$$
      |A-X|/\sqrt a=D,\qquad |P-X|/\sqrt a=D,
$$
using only the part with $y(P)>z$. At solutions
$y(A),y(P)=z+D+o(1)$, by (1), bounded radial range and
the relative-shell lift bound. Thus neither distance test
has an endpoint zero on its own interval in this region,
and $y(P)=z$ gives none either. Set $Z=A+P-X$. At the
two-equation solutions (1) gives
$$
       y(Z)=z+2D+o(1),\qquad
       u(Z)=u(P)-x+D^2+o(1).
$$
Use as third test the minimum of
$$
    u(Z)-u(A),\qquad u(P)-u(Z),\qquad
 y\big(G(a+\operatorname{clamp}_{[u(A),u(P)]} u(Z))\big)-y(Z).
$$
It suffices to work on a compact neighborhood of the
two-equation solutions in their bounded charts. At a zero
of all three tests the radial endpoints cannot supply a
false contact since the height of $Z$ exceeds either
endpoint height by at least $D_0-o(1)$.

At $D=D_1$ the third test is negative by (6). At $D=D_0$
it has precisely the sign of $u(P)-q$, by (6)–(7) and
compactness. Its positive part has odd boundary degree for
the two distance equations. Indeed $A$ crosses the requested
height, and the positive crossings of $P$ in $q<u(P)\le 1$
have odd parity since $g(q)>y_0$ and the terminal height
is zero. Here the sign restriction is $y(P)>z$.
One can verify this one-variable parity by interpolating
the distance test to $y(P)-y_0$ at this face. At $u(P)=q$
both signs are positive, at the terminal end they are
negative if in the allowed region, and at every cut
$y(P)=z$ they are negative. In the case $z\ge0$ one may
equivalently count crossings of the positive branch by
extending its negative test value over $y(P)\le z$.

Consequently the three tests have odd degree. Equivalently,
a regularized compact distance curve has odd total boundary
on the positive side of the third test and must meet zero.
These arguments use strict margins at the relevant boundary
zeros and hence also apply without endpoint regularity.
The forced rhombi have diagonals $AP$ of length at least
$p_*/2$ and $XZ$ of length at least $D_0\sqrt a$, contrary
to collapse. This proves the test.

### 6. Applying the test

First handle a possible overhang of $G$ past the radius
of $B$, so $L=W<1$. On the scanned lower graph from
$X_R$ to radius $b$, all angles are at most that of $Y_R$
by the same-angle test. Their heights have limiting values
in
$$
                     [-8\epsilon/H,0].                             \tag{8}
$$
Indeed a lower value gives a limiting crossing
$x\in[W,1],\ z=-8\epsilon/H$. Use (6) with $y_0=H/8$ and
$y_1$ sufficiently close to $H$. Here
$D_1^2>x$, $x-W\le \epsilon<z^2-2y_0z$,
$0.9W<q<1$ and $W-1+q>(2y_0-z)^2$.
This proves (8).

Move the fixed point $B=X_R$ on this full scanned segment
to $B'=F(b)$, retaining the same type in (2).
The odd count up to every regular $p\in(0,1-\epsilon/16]$
persists at the end. Here are details of this transfer.
All genuine roots still have short $AP$, by separation
for $\mathcal G$ and Part I (1) for $\mathcal E$. The sweep
of $t(P)$ on genuine components is $o(1)$ as in §2 for
$\mathcal G$, and stays within $o(1)$ of $a$ for
$\mathcal E$. No near face is reached. Indeed near $a$,
(3) with the current lower point gives heights
at least $H-8\epsilon/H-o(1)$ for $A,P$ and still larger for
$C$. This excludes $A=Y_L,X_L$ and $C=Y_L$.
At the other end $P=Y_R$ implies $u(P)\to 1$.
There is no genuine root at $B'$ with $u(P)\to p$ by
regularity. At $X_R$ this is also true if $p<W$.

If $p>W$ every initial root has $u(P)\le W+o(1)$ by
(2) of Part II or localization for $\mathcal E$.
This proves persistence by component parity for $p\ne W$,
and we may simply add $W$ to the exceptional set.

The variant of §3 at $B'$ with $\kappa=\sqrt\epsilon/8$ now gives
$$
              g(p)\ge-8\epsilon/H+\sqrt{1-p}
         \quad(0<p\le 1-\epsilon/16\ \text{regular}).               \tag{9}
$$
Thus in the overhang case we have both (4) and (9).

In all cases the scanned lower position at $u=\epsilon/2$ has
limiting height at most $k\le0$ by comparison with $Y_L$.
One of the following limiting lower positions exists, by
following the graph to $X_R$ at $(W,0)$.
$$
 \begin{array}{ll}
      x=\epsilon/2,&-\sqrt\epsilon/8\le z\le0,\quad\text{or}\\
      \epsilon/2\le x\le W,&z=-\sqrt\epsilon/8 .
 \end{array}
$$
For $x\le L/2$ take $y_0$ sufficiently close to zero,
$y_1$ close to $H$. Then $q>0.45\epsilon$ and (6) holds
by (4) if $1\le L$ and (9) otherwise. For $x>L/2$
take $y_0=H/8$ and $y_1$ near $H$. Then $z=-\sqrt\epsilon/8$,
$x\le L+\epsilon$, $\epsilon<z^2-2y_0z$, $0.45L<q<\min(1,L-y_0^2)$,
$D_1^2>x$ and $L-1+q>(2y_0-z)^2$.
This contradicts §5 and proves all four vanishings in (2).

<a id="part-4" name="part-4"></a>

## IV. The exterior arcs

### 1. The near filling

Keep the units of Part III. We now have the four vanishings
of Part III (2), hence by (2) of Part I
$$
             n_{LF}=n_{RF}=1,\qquad n_{LG}=n_{RG}=0 .
$$
We may take $h\downarrow0$ sufficiently slowly, so
$e\to0$. More explicitly, for each successive small fixed
$h$ choose an index sufficiently late in the preceding
arguments, reflecting if needed, retaining these parities,
the bounds (8)–(9) of Part II in the new units and
$M=o(e^2)$. Then $a,b,d$ are asymptotic, $b-a=1$,
and $e\le h$.

The signed angle from $X_i$ to $Y_i$ is nonnegative and
$O(e/d)$. Indeed the shell bound gives a common local
chart. If the order were reversed, the graph extending
farther out in the scanned wing would take the angle
of the other tip between the two tip levels, contradicting
the distance minimum. Similarly on $E_L$ a position
above $Y_L$ in the local angle chart has radius below $a$,
and on $E_R$ one above $Y_R$ has radius above $b$.
Use the same-angle test on the omitted lower segment
between the tips.

Fill the near loop $E_L\cup K_L$ by radial contraction
to $O$, giving a parameter disk $D_L$ of radii at most
$a+e$. On this filling any position of radius greater
than $t(X_L)$ has angle at least that of $X_L$ in its
local chart, by the same-angle test on the omitted upper
segment and interpolation on the cap. Keep also the
far filling $D_R$ with radii at least $b-2e$. Choose it
by expanding each boundary point radially out to a common
larger radius, then contracting in the lifted angle at that
radius. This preserves the additional restriction that a
position of radius below $b$ in its local chart has angle
at most that of $Y_R$, again by the same-angle test and
cap interpolation.

For fixed $B=X_R$ or $Y_R$ extend $A$ across $D_L$ with
$C,P$ on $G$ in increasing radius. The two genuine boundary
counts in type $\mathcal E$ are even by Part III, and $P=Y_R$
gives a short side. The cap contributions are $n_{RF}$
and $n_{RG}$. Hence
$$
  \#\{ A\in D_L,\ B=X_R,\ C=Y_L,\ P\in G\}=1,\qquad
  \#\{ A\in D_L,\ B=Y_R,\ C=Y_L,\ P\in G\}=0 .               \tag{1}
$$
There is a detail here and in the continuation below.
At an interior filling a zero $AP$ diagonal could in
principle give an end of the positive-orientation test.
Each such contribution is even. At $A=P\in G$ the number
of preimages in the filling equals modulo two the winding
of $E_L\cup K_L$ there, which is zero. Indeed the retained
upper arm away from $Y_L$ misses this loop and connects
to $Y_R$ outside the near filling. The tip $P=Y_L$ itself
is impossible by the order and the nonzero side condition.
The substitution $A=P$ separates the remaining conditions
as $B+C=2P$. One may regularize the latter two scalar
conditions transversely and make the filling transverse
at these finitely many target positions, so the parity
is the stated product. Equivalently use degree for the
coupled map with equations $A-P=0,B+C-2P=0$. The same
observation applies with a far filling and the other
tip omitted. The other possible zero diagonal $B=C$
in (1) is excluded by separation at $X_R$ or by the
order at $Y_R$.

At a witness for the odd count (1) we have $t(P)>t(A)$.
Otherwise both radii would be at most $a+e$, and (1)
of Part I gives
$$
       |X_R-Y_L|^2\ge t(X_R)^2+a^2-2(a+e)^2 .
$$
The right side is asymptotic to $2a$ but the left side
is $o(a)$ by (9) of Part II. Therefore
$\det(X_R,Y_L)>0$. Combining with (8) of Part II, which
gives $\det(Y_L,Y_R)\ge-3be$ here, and using the tip
distances, all four directions lie in a chart of width
$O(e/d)$.

### 2. The squared-radius gap

At the odd witness take the horizontal direction toward
$B=X_R$. We have $B_y=0$, $0<C_y=O(e)$, $B_x-C_x\ge1-O(e)$
and $A_x\le a+e$. Since
$$
                A=(B+C+\lambda J(C-B))/2,\qquad
                         \lambda=|AP|/|BC|,
$$
we obtain $\lambda C_y\ge1-O(e)$ and $A_y\le-c_0/e$ for
an absolute $c_0>0$. Also $\lambda=O(d)$, so
$A_x\ge a-O(de+1)>a/2$. Thus the near filling property
gives $t(A)\le t(X_L)$. Indeed a larger radius would
put $A$ in the local chart, since $A_x/a\to1$, and its
angle is strictly below that of $X_L$.

Set $\Delta_i=t(Y_i)^2-t(X_i)^2$. Since
$t(P)\le t(Y_R)$, Part I (1) gives
$$
        \Delta_R-\Delta_L\ge2U\cdot V
         =\frac{|AP|^2-|BC|^2}{2}\ge c_1/e^2                 \tag{2}
$$
for some absolute $c_1>0$. In particular $1/d=O(e^3)$
since both offsets are $O(de)$.

### 3. The exterior comparison

Start with
$$
                A\in D_L,\ B\in E_R,\ C=Y_L,\ P\in G .
$$
The two $B$ tips have odd total by (1). The $A$ cap face
gives a short side. A zero $AP$ diagonal has even contribution
by §1, and $B=C$ is impossible by the gap.

The genuine face $A\in E_L$ has even count.
Use the all-genuine family $A\in E_L$, $B\in E_R$,
$C,P$ on $G$ in increasing radius. Neither diagonal can
collapse, by the orders on the original loop. At $P=Y_R$
or $A=X_L$ the diagonal $AP$ is long or mixed. Thus $BC$
would be short, putting $B,C,P$ at the far end and
contradicting Part I (1). At $A=Y_L$ the count is even
by Part II (6) since $n_{LG}=0$.
At the two $B$ tips the counts are even by type $\mathcal E$
of Part III (2). Consequently the remaining face $C=Y_L$ has even
count as required. This works whatever the radial span of
the discarded exterior arcs.

Thus $P=Y_R$ is odd, giving
$$
       \#\{A\in D_L,\ B\in E_R,\ C=Y_L,\ P=Y_R\}=1 .         \tag{3}
$$
In the next three comparisons $A,C$ are on the left
loop or filling, and $B,P$ on the right. Both diagonals
span a radial gap of at least $1-O(e)$. Thus all-genuine
placements are excluded by their area. Two positions on
a single cap, including its tips, would give a side too
short to reach the opposite loop or filling.

1. Keep $A\in D_L,C=Y_L$. Vary $B,P$ in that order on
   $E_R$ from $X_R$ to $Y_R$. The $A$ cap face gives
   a short side and its other face is excluded by the
   area bound. The order diagonal gives zero side. Thus
   (3) gives an odd count at $B=X_R$.
2. Keep $B=X_R,C=Y_L$. Use the product $A\in D_L$,
   $P\in D_R$. Both cap faces give short sides. The
   preceding odd count at $P\in E_R$ therefore gives
   an odd count at $A\in E_L$.
3. Keep $B=X_R,P\in D_R$. Vary $A,C$ in that order
   on $E_L$ from $X_L$ to $Y_L$. The $P$ cap face gives
   a short side and its other face is genuine with
   $B$ at a tip. Again the order diagonal gives zero
   side. Thus the odd count at $C=Y_L$ gives
   $$
       \#\{A=X_L,\ B=X_R,\ C\in E_L,\ P\in D_R\}=1 .         \tag{4}
   $$

This last witness is local by adjacency of $A,B$.
Its side is $1+O(e)$, so $t=x+O(1/d)$ at all four
positions in the coordinates of §2. The local
bounds $t(C)\le a+e$, $t(P)\ge b-2e$ give $V_x=O(e)$,
hence $V_y\ge1-O(e)$ by orientation. Both $C,P$ are
above the corresponding upper tips in angle. Thus
$t(C)<a$ by the same-angle test and $t(P)\ge b$ by
the far filling restriction in §1. By Part I (1)
$$
         \Delta_R\le t(P)^2-t(B)^2
            =t(C)^2-t(A)^2+2U\cdot V
            \le\Delta_L+O(1).
$$
This contradicts (2). The upper contribution cannot be
odd. Reflection gives the same conclusion for the lower
contribution, contradicting Part I §2 and proving the theorem.

<a id="part-5" name="part-5"></a>

## V. Other passages through the same band

One can allow further components of the sections, even on
both exterior arcs. We give three sufficient conditions.
Here a side on a set means that both its endpoints belong
to the set.

### 1. Hypotheses and conclusions

Use $t(Z)=|Z-O|$ or a linear coordinate of unit gradient.
Let two disjoint compact subarcs $F_0,G_0$ of the Jordan
boundary $\Gamma$ traverse $[\alpha,\beta]$ weakly
monotonically in $t$, with just their endpoints at the
terminal levels. For circles assume $\alpha>0$. Write
$E_-,E_+$ for the remaining arcs, joining the respective
ends of the two walls. Assume the following.

* The walls together with two terminal level arcs
  (segments in the linear version) bound an open Jordan
  strip in the domain, between the two levels. The open
  terminal arcs are interior crosscuts. The strip has
  nonempty connected sections between the walls and
  contains an open disk of radius $\rho$.
* The distance of the two lower tips and the length of
  the upper terminal arc are at most $\delta\rho$.

Set $S=F_0\cup G_0$, $L=\operatorname{diam}S$ and choose
$Z_0\in S$. The side conditions are
$$
       t\le\alpha\ \text{on }E_-,\qquad
       t\ge\beta\ \text{on }E_+ .
$$
When imposed in a ball these apply only to the points
of the respective arcs in that ball.

**A. One unrestricted continuation away from the walls.**
Choose either continuation $E_i$ and impose its side
condition everywhere. Put $T=S\cup E_i$ and
$L_i=\operatorname{diam}T$. Impose the other side condition
in $\overline B(Z_0,100L_i)$. Then for absolute $c,\delta>0$
there is an inscribed rhombus of area at least $c\rho^2$
with a side on $T$.

**B. A bound on motion along the walls.**
Impose both side conditions in $\overline B(Z_0,100L)$.
For a fixed $K$ suppose that on each individual wall
$$
             |t(X)-t(Y)|\le\rho\quad\Longrightarrow\quad
                            |X-Y|\le K\rho .
$$
Then for some $c(K),\delta(K)>0$ there is an inscribed
rhombus of area at least $c(K)\rho^2$ with a side on $S$.
In particular $L\le K\rho$ suffices. There is no
restriction on either continuation outside the ball.

**C. Separation of the two continuations.**
Impose both side conditions in $\overline B(Z_0,100L)$.
For a fixed $\kappa>0$ assume for $Z\in E_-, W\in E_+$
that
$$
 |Z-W|\big(\rho+\operatorname{dist}(Z,S)
                 +\operatorname{dist}(W,S)\big)\ge\kappa\rho^2 .
                                                               \tag{1}
$$
It suffices to require (1) when
$\operatorname{dist}(Z+W-Z_0,\Gamma)\le 2L$.
Then for some $c(\kappa),\delta(\kappa)>0$ there is an
inscribed rhombus of area at least $c(\kappa)\rho^2$
with a vertex on $S$.

For instance, a fixed positive separation in units of
$\rho$ suffices in C. Another example is any
$\Gamma\subset\overline B(Z_0,150L)$ with the stated
local side conditions. Indeed $\beta-\alpha\ge2\rho$
and $L\ge2\rho$. A pair with $|Z-W|<\rho$ must have
one position outside the $100L$ ball, so $Z+W-Z_0$
is at distance greater than $2L$ from $\Gamma$.
Thus $\kappa=1$ works.

### 2. Reduction and clipping

As in the reduction to Part I, argue by contradiction
with $\rho=1$, the terminal bounds and the supremum of
the indicated genuine areas tending to zero. Track the
closed wall and continuation arcs in parameter space.
The compactness argument for approximation applies also
to the indicated contact restrictions, since a limiting
rhombus of positive area preserves adjacency.

We first prove A with both side conditions everywhere.
We may then apply the annular proof with the restriction
to rhombi with a side on $T$. Here is the full accounting
of the uses of the genuine area bound.

* In Part I and Parts II–III the genuine comparisons
  use an adjacent pair on the original walls. In particular
  all scanned pieces count as wall positions. In Part II
  §§5–7 and Part III §2 the comparisons involving exterior
  arcs have $C,P$ on $G$. The angular and degree tests
  use wall positions.
* The same holds through Part IV §2 and in the first
  family and its all-genuine comparison in Part IV §3.
* In the remaining exterior tests all-genuine exclusions
  use $A,C\in E_L$ and $B,P\in E_R$, with the arcs after
  scanning. One of these two adjacent pairs belongs to $T$.

The annular proof starts directly with the two given
walls after strict approximation. Extra contacts of the
continuations at terminal levels cause no problem, or
one may trim just inside both ends. The strip reduction
by distant centers preserves the chosen side restriction
since the new walls and chosen continuation are subsets
of the old $T$.

For A in general, if the other continuation leaves its
prescribed side, keep its two initial pieces from its tips
to the first hits of $\partial B(Z_0,3L_i)$. These hits
exist and are distinct. Join them along this circle on
the prescribed side. Such an arc exists since a circle
intersected with a disk, a disk exterior or a half-plane
gives a connected set when nonempty. Its interior misses
all retained positions. The new curve is Jordan.

The strip stays inside by separation between the two
graphs. For circles, the continuation has a point at the
corresponding terminal radius at distance at least
$100L_i$ from $Z_0$, by continuity on entering the wrong
side. Consequently
$$
         100L_i\le t(Z_0)+\beta\le2t(Z_0)+L_i .
$$
Thus the new curve lies in a short angular chart missing
$O$. Its interior sections between the walls are the
short ones. This also describes the original chosen strip
by the short upper terminal arc and continuity. One can
first take strict graphs to make the comparison.

Apply the preceding result with both side conditions.
The side on $T$ has length at most $L_i$, so all four
positions lie within distance $L_i$ of $T$. Every point
of the new joining arc has distance at least $2L_i$
from $T$. Thus the rhombus is genuine, proving A.

For B and C it suffices to work with circles. Use the
strict polygonal approximations in the reduction to Part I,
retaining the tips. For a linear coordinate then take the
distant centers of that reduction and trim by arbitrarily
small amounts at the ends. Indeed on the required compact
sets the radius minus center distance converges in $C^1$
to the linear coordinate. Take the inward margins first,
then the center sufficiently far away. The two new terminal
section lengths approach the old ones. In either version
the strip retains a disk of radius $1-o(1)$ by winding.
The local side conditions keep the approximating crossings
disjoint from both continuations. We use the side conditions
only inside the $90L$ ball, and in C may use $\kappa/2$
and threshold $3L/2$ in place of $2L$ by compactness at
each index. In B subdivision into level increments at most
one gives on each original wall
$$
                  |X-Y|\le K(1+|t(X)-t(Y)|).                 \tag{2}
$$
This estimate allows vanishing errors in the approximations.

### 3. Local geometry and fillings

Take the normalization by a largest disk in the chosen
strip and use Part I. If both continuations stay on their
sides globally, the proof through Part IV §2 applies
directly in B and C. For C even the rest of Part IV then
applies. Indeed in the last exterior comparisons the
genuine faces have at least one tip, hence a wall contact.

Suppose now one continuation enters the wrong side.
The same argument as in §2 gives $t(Z_0)\ge44L$. Use
$L$ in current units throughout. Both walls are in a
short angular chart about $Z_0$ and the strip, by the
choice at the upper end, lies in $B(Z_0,2L)$. Thus
the search for $(*)$ in Part I §1 finds no pair.
With $D$ the center of the protected disk and $d=t(D)$,
use the scans with $p=1/2$. The capped loop winds once
about $D$ by its ordinary section at $d$ and the short
angular chart. Write $E_L,E_R$ for the discarded arcs,
including any discarded pieces of the original walls.
The two loops
$$
                    \Lambda_i=E_i\cup K_i,\qquad i=L,R
$$
are disjoint by the local side conditions and the gap
between the cuts. A loop may meet itself.

Each loop has winding zero about $D$. For the near
comparison take an interior crosscut along the chosen
circular section just beyond both near tips, still
below $d$. The Jordan loop closed by this crosscut
through the near continuation has $D$ in its exterior.
Indeed within the strip above the crosscut $D$ can
approach the opposite boundary portion. Replacing the
crosscut and the extra two wall pieces by $K_L$ leaves
the winding unchanged since the replacement lies below
$d$. Similarly use a section just below the far tips
and above $d$ for the outer comparison. There the
replacement lies above $d$ in the short angular chart,
again giving zero change.

Use mod-two fillings $D_L,D_R$ supported where the
corresponding loop has odd winding, together with its
boundary. We record the needed local restrictions. Write
$h$ for the cap length in current units. Use the chart
$$
         |t-a|<15L,\qquad |a(\arg-\arg X_L)|<15L
$$
containing $B(Z_0,10L)$ and lying in $B(Z_0,50L)$.
Here $\Lambda_L$ misses
$$
       \{t>a+h\}\ \cup\
             \{t>t(X_L),\ \arg<\arg X_L\},
$$
and $\Lambda_R$ misses
$$
       \{t<b-2h\}\ \cup\
             \{t<b,\ \arg>\arg Y_R\}.
$$
Indeed the coarse bounds follow immediately from the
scans and the local side conditions. For the angle
bounds use the same-angle test of Part IV §1. On the
full scanned segments between tip levels a crossing of
the opposite tip angle would occur at distance less
than $h$. The caps interpolate their endpoint angles.
Each excluded region within the chart is connected,
contains $D$ and contains the opposite tips. Hence its
winding is zero and the same restrictions hold for the
fillings. In particular the winding of either loop is
zero along the whole opposite loop, by connectedness.

In fact the two supports are disjoint. A point off both
loops with both windings odd would retain both parities
along a segment to the first hit of the union, up to
that hit. The winding of the other loop there would
still be odd. This contradicts the preceding observation.

For polygonal loops triangulate the bounded complementary
regions of odd winding, subdividing at crossings. The
sum of the triangles has the desired mod-two boundary.
Use the compatible regularizations of Part I, adding the
comparisons triangle by triangle, also for products of
fillings. Common faces cancel. Continuous exterior maps
can first be approximated by polygonal ones, in general
position away from the specified joins. At each fixed
index the supports stay arbitrarily close to the indicated
closed sets by stability of winding off the curves. The
strict exclusions persist and forced witnesses can be
taken in the original closed sets by compactness.

### 4. The local comparisons and conclusion of B

Whenever two adjacent positions are in
$\operatorname{conv}S$ all four lie in $B(Z_0,3L)$
by equality of sides. Thus all comparisons through
Part IV §2 are local. In Parts II–III the tests involving
exterior positions have $C,P$ on the upper wall or three
positions on the walls. In the distance test of Part III
§3 the known adjacent pair $P,B$ bounds $A$ as well
by equal distance. In Part IV §§1–2 the positions $C,P$
are on $G$. The zero-diagonal parity comparisons with a
filling also remain valid. The retained arm off its tip
misses the loop and connects to the opposite tip, hence
has winding zero there. By §2 every use of a small
genuine area bound so far has an adjacent pair on $S$.

This proves the width estimate, the four vanishings and
the tip alignment, including the odd witness of Part IV
(1). In particular the bounded $d$ case is impossible.
Use the diagonal choice in Part IV §1 so that in final
units $b-a=1$ and the cap length $e$ tends to zero.

In B estimate (2) still holds with $2K$ in these units.
Indeed the largest disk before normalization had radius
at least $1-o(1)$ and the subsequent division by the
width is by a factor at least one. At the odd witness
$B=X_R,\ C=Y_L,\ A\in D_L,\ P\in G$ take the horizontal
direction toward $B$ as in Part IV §2. We have
$B_x=b+O(e)$, $C_x=a+O(e)$ and $A_x\le a+e$. Hence
$$
         b\ge t(P)\ge P_x=B_x+C_x-A_x\ge b-O(e).
$$
By (2) we have $|P-Y_R|=O(K)$ and thus $|P-B|=O(K)$.
But Part IV §2 gives $|AP|\gtrsim 1/e$, impossible
by side equality. This proves B.

### 5. Separation and the conclusion of C

First exclude every genuine placement with
$A,C\in E_L$, $B,P\in E_R$ and at least one contact
at a tip. For this paragraph return to the original
units with $\rho=1$. The diagonal from the tip crosses
the local radial gap or has its other endpoint outside
the local ball. Thus the side $l$ has a fixed positive
lower bound, since the gap is at least $1-o(1)$ in these
units. By the restricted genuine area bound the
other diagonal must tend to zero. Its endpoints $Z,W$
cannot both be local because of the gap, so they are
on the original continuations $E_-,E_+$. They are each
at distance at most $l$ from $S$. Moreover $Z+W$ is the
sum of the tip and another genuine position, hence
$\operatorname{dist}(Z+W-Z_0,\Gamma)\le L$. By (1) and
the long diagonal bound $l$ the area is at least
$\kappa l/(4(1+2l))$, a contradiction.

Resume the final units. Start as in Part IV §3 with
$A\in D_L,B\in E_R,C=Y_L,P\in G$. This comparison
and its all-genuine auxiliary family are local by the
adjacent pair $C,P$. Thus we obtain the odd count (3)
of Part IV. Apply the three comparisons there. The two
fillings are disjoint, excluding zero diagonals. Two
positions on one cap force a short side, impossible by
the local gap. All genuine faces to be excluded have
a tip, so the argument in the preceding paragraph applies
even if the other positions are arbitrarily far away.

Thus (4) of Part IV again holds. This witness is local
by adjacency of $X_L,X_R$. The near arc and far filling
satisfy the restrictions of §3 here. The last squared-radius
comparison of Part IV therefore contradicts Part IV (2)
as before. This proves C.

<a id="part-6" name="part-6"></a>

## VI. Arbitrary central sections in the linear case

**Theorem.** Fix $0<s<1$. Suppose a Jordan domain
contains the disk $B(D,\rho)$. Suppose the vertical
sections of the domain are connected or empty on all lines
$$
                      |x-x(D)|>s\rho .
$$
Then the boundary inscribes a rhombus of area at least
$c(s)\rho^2$ for some $c(s)>0$. There is no restriction
on the sections in the remaining strip.

**Local version.** Either or both of the two section
hypotheses may stop at a short section. More precisely,
on a chosen side suppose at a line beyond the central
strip and strictly within the boundary projection that
there are exactly two boundary positions and the section
has length at most $\delta(s)\rho$. Require connected
sections from the edge of the central strip to this line
only. The same conclusion holds for sufficiently small
$\delta(s)>0$.

Thus one may prescribe any central strip strictly inside
the projection of the disk. In particular the walls can
perform arbitrary reversals there. We use the proof of
[Chapter Q](../../rhombic-big-peg.md#ch-q), with two extra
comparisons. A ray going beyond the rightmost point of
a retained arc removes the count with four contacts on
that arc through its tip. A closed exterior loop then
reduces the single-graph test to a short interval of
abscissas at the end.

### 1. Reduction

Normalize $D=0,\rho=1$. Suppose the result fails with
fixed $s$ and genuine area suprema $M$ tending to zero.
In the local version also let the prescribed end lengths
tend to zero.
Set
$$
          \eta=1-s,\qquad t=1-\eta/4,\qquad T=\eta/16 .
$$
By the disk, the short sections if used must be beyond
$\pm t$ for late indices. Choose regular vertical lines at abscissas $u_*,v_*$
just outside $\pm s$, within $\eta/20$ of those levels.
They meet the boundary exactly twice by the local
extremum argument of [Q §8](../../rhombic-big-peg.md#s-q-08).

Each exterior piece is a pair of weakly monotone graphs
up to its extreme, with a possible vertical extreme
segment, as in Q §8. In the local version use the same
argument up to the short terminal section. The remaining
exterior arc lies strictly beyond the terminal line
except at its ends, since there are only two boundary
positions on the line and a farther position exists. Indeed a reversal over any interval
of their levels would contradict the existence of just
two boundary positions on almost all those lines. The
two remaining arcs connect the respective lower positions
and the respective upper positions. They cannot join a
lower to an upper position in this strip since the
intervening horizontal diameter is in the disk. Use
$F_0,G_0$ for the two full walls, lower and upper, read
from left to right.

Take strict polygonal approximations in the exterior
ranges as in Q §8. For the central pieces use simple
polygonal approximations inside their strip, retaining
the two endpoints. For example follow each arc by
small polygonal steps within an arbitrarily small
neighborhood, keeping the open path strictly inside
the strip, and erase loops. The upper and lower
approximations stay disjoint. Approximate any extra
exterior arc beyond a short terminal section in the same
way in its half-plane. One-sided Hausdorff
approximation suffices to retain $M\to0$ by compactness.
The polygons enclose disks about zero of radii tending
to one from below. Indeed they avoid every fixed smaller
closed disk for sufficiently good approximations and
bracket the point $(x,0)$ on a regular line $x$ in
the protected range.

For each fixed sufficiently small $h>0$ depending only
on $\eta$, make the two scans of
[Q §2](../../rhombic-big-peg.md#s-q-02) starting at $x=\pm t$.
The two full walls are strictly monotone throughout
the scanned wings. The distance at the outer end of
each wing is zero or tends to zero at a short terminal
section, so both scans stop strictly inside. Opposite positions at distance
at most $h$ cannot have either abscissa in $[-t,t]$.
Indeed their abscissas would both be in the protected
disk projection with a fixed vertical separation,
by connectedness of the traversing upper and lower
pieces and the disk. We take $h<T/1000$ and small
enough for this separation.

Use the notation of Q, with $X_L,X_R$ the lower tips,
$Y_L,Y_R$ the upper ones and $K_i=X_iY_i$ the caps
of length $h$. Write $E_i$ for the exterior arcs and
$F,G$ for the retained walls. Set
$$
       a=Y_{L,x}\le-t,\qquad b=Y_{R,x}\ge t,\qquad
       w=b-a,\qquad d_i=Y_{i,x}-X_{i,x}.
$$
All the separation and height assertions of Q §2 hold.
The capped curve is Jordan. The disks $D_i$ bounded
by $E_i\cup K_i$ are disjoint and miss the retained
walls except at the corresponding tips. Indeed the
open caps are interior crosscuts by the distance
minimum on the full scanned wings. More explicitly,
between the tip abscissas the lower graph lies below
the cap and the upper one above it, since an extra
meeting would be closer than $h$ to the opposite tip.
We have on the respective disks
$$
 \begin{array}{ll}
 D_L:\ x\le a+h, & y>Y_{L,y}\ \Longrightarrow\ x\le a,\\
 D_R:\ x\ge b-h, & y>Y_{R,y}\ \Longrightarrow\ x\ge b .
 \end{array}                                                   \tag{1}
$$
These follow first on the boundaries from Q §2 and
then inside by horizontal rays. The implications have
strict conclusions on the genuine exterior arcs.
The reflected assertions hold at the lower tips.

### 2. A four-contact count on one arc

Use positive geometric labels $A,B,P,C$ and write
$$
       U=B-A=P-C,\qquad V=C-A=P-B,\qquad |U|=|V|>0,
                           \qquad\det(U,V)>0 .
$$
All counts are modulo two, with the compatible
regularizations of [Q §8](../../rhombic-big-peg.md#s-q-08).
The capped curve is a simple polygon and has a locally
strictly monotone projection near each of its positions.
Thus the same cutoff and compactness argument applies.
The subdivision points can be marked and strict exclusions
made before arbitrarily small perturbations at each index.

Consider $A,C,P$ in that order on $G$ and $B=Y_R$.
The count is even. Move $B$ along the horizontal ray
$$
                       B=Y_R+(\xi,0),\qquad \xi\ge0 .
$$
The key facts are that the only positions on $G$ at
its least and greatest abscissas are its endpoints
$Y_L,Y_R$, and $G$ is a strict graph near $Y_R$.

* At $A=Y_L$, the equality $B_x-A_x=P_x-C_x$ is
  impossible since $P_x-C_x\le b-a$, with equality
  only at the two endpoints, forcing $C=A$.
* At $P=Y_R$ we would have $|B-A|=|B-P|=\xi$
  with $A_x<b$, impossible.
* A zero diagonal is impossible at positive size
  by the order and by $B_x\ge b$. Neither can the
  side collapse. All contacts would then approach
  $Y_R$ and lie in the terminal graph with its
  continued horizontal ray. Then $A_x<C_x<P_x\le B_x$,
  contrary to $A_x+P_x=B_x+C_x$.

For sufficiently large $\xi$ there are no placements
at all. This proves the assertion by boundary parity.
One may truncate the ray first and take a side cutoff
below the positive lower bound just proved. The same
argument applies at either end and on either wall by
reflection.

### 3. The adjacent counts

Apply the odd incidence and designation argument of
[Part I §2](#part-1).
Read the single-arm order there from left to right in
parameter. That argument through the switch formula
uses only cross-separation, the cap distance minimum,
cyclic order and the winding of the capped loop.
In particular two genuine contacts on each wall are
excluded by the two mixed diagonals. Four on one wall
are allowed, with its first contact designating a
diagonal. The possible extra switches at the far tip
have even count by §2. Thus, reflecting vertically if
needed, the upper adjacent placements
$$
             A\in K_L,\ B\in K_R,\ C,P\in G
             \quad\text{in that order on }G
$$
satisfy the parity relations of Q §4,
$$
          n_{LF}+n_{RG}=1,\qquad
          n_{LF}+n_{LG}=n_{RF}+n_{RG}.                       \tag{2}
$$
Here the four counts prescribe respectively $A=X_L,Y_L$
and $B=X_R,Y_R$.

#### 3a. Restriction to the terminal graph

We show $n_{LG}=0$. Let $A_*$ be the point of $G$ at
$x=b-T$. Take $A,C,P$ in that order on $G$, with
$A$ from $Y_L$ through $A_*$, and let $B$ traverse
the **closed loop** $K_R\cup E_R$. Throughout
$B_x-A_x\ge T-h$. Neither diagonal can vanish, since
$A=P$ contradicts the order and $B=C$ could occur
only at $Y_R$, again excluded by order.

On the genuine part $B\in E_R$ one diagonal is short,
of length at most $\sqrt{2M}$. If $BC$ were short,
$C$ would be in the right strict graph at abscissa
at least $b-h-o(1)$. So would $P$, and then
$A_x=B_x+C_x-P_x\ge b-2h-o(1)$, impossible.
Thus $AP$ is
short. This rules out $P=Y_R$. At $A=Y_L$ or $A=A_*$
the shortness of $AP$ puts $P$ and then $C$ on the
same strict end graph as $A$, with abscissas within
$o(1)$ of $x(A)$. Thus $B=A+P-C$ cannot be on $E_R$.

On the cap, $P=Y_R$ would imply
$|A-X_R|\le |A-B|+|B-X_R|=h$ contrary to uniqueness.
Consequently the only boundary counts are $n_{LG}$
and the count with
$$
                    A=A_*,\qquad B\in K_R .                  \tag{3}
$$
They are equal. No restriction on the order of
abscissas in the central strip was needed.

#### 3b. The terminal sweep

All positions of $G$ from $A_*$ on are on the right
strict graph. Thus the single-graph return proof of
[Q §5](../../rhombic-big-peg.md#s-q-05) applies to (3).
We include the estimates for the shorter interval.

Take $A,C,P$ in that order on this final part of $G$.
Allow $B$ on $K_R$ or on the final portion of $F$ with
$x(B)\ge b-T/4$, joining the two choices at $X_R$.
Require $V_y\ge h/2$. On the genuine portion $BC$ is
mixed, so $|AP|\le 2M/h$. By order and $B=A+P-C$
all four abscissas are within $2M/h$ of one another.
There $C$ is higher than both $A,P$ by more than
$h/2$. Indeed at $x(B)$ the upper graph is above
$B$ and on this short interval its distance from
$B$ is at least $h$. Use $C=A+P-B$.

Throughout we have $0<V_x\le h$, by $P_x\le b$ on
the cap and by shortness of $AP$ otherwise. The
initial face $A=A_*$ is exactly (3), since a genuine
placement there is impossible and on the cap $V_y>h$
by $U_x\ge T-h$ and orientation. A path from the cap
cannot reach the extra cut $x(B)=b-T/4$. Any such
genuine subpath from $B=X_R$ has $C$ sweeping an
interval of length at least $T/5$. Minimize the upper
graph on that interval. At a minimizing $C$ at least
one of $A,P$ still belongs to the interval and is
strictly lower, impossible.

Thus the only alternative ends are $P=Y_R$ or
$V_y=h/2$. Indeed $B=Y_R$ would force $P_x>b$ and
the order collisions are excluded as in Q §5.
At either alternative end
$$
                x(A)\ge b-4h,\qquad A_y\le Y_{R,y}+4h .
$$
The height cutoff requires $B$ on the cap, giving
side at most $2h$. At $P=Y_R$ use the short genuine
diagonal or the short cap side.

On a path from (3) to such an end the $C$ abscissas
cover the interval from $b-T/2$ to this last $x(A)$.
At each abscissa $x$ of that interval there is an
$x'\in[x-h,x)$ with
$$
                        g(x)\ge g(x')+h/2 ,
$$
where $g$ is the right upper graph. Moreover on
$[b-T/2,b-T/2+2h]$ we have $g(x)\ge Y_{R,y}-h$.
Indeed $B$ must be on the cap there, and $U_x>T/3$
gives $V_y>|U_y|$, hence $C_y>B_y$.
Iterate from the last $x(A)$ back into this band.
Infinite iteration is impossible by boundedness on
the fixed graph. The resulting decrease is at least
$(T/2-6h)/2$, impossible by the two height bounds.
This proves $n_{LG}=0$. Horizontal reflection gives
$n_{RG}=0$ too.

It follows that $n_{LF}=n_{RF}=1$. Just as in Q §6
this implies
$$
                              d_L<d_R .                       \tag{4}
$$
Indeed at $A=X_L$ we have $d_L<V_x<\max(0,d_R)$
and at $B=X_R$ we have $\min(0,d_L)<V_x<d_R$.
The $G$ positions are interior by the separation and
short-side exclusions, and their abscissas lie strictly
between $a$ and $b$.

### 4. The exterior comparison

The last step of Part IV has
a direct horizontal form. For $B=X_R$ or $Y_R$ take
$A\in D_L$ and $C,P$ in that order on $G$. We can
also allow $B$ anywhere on $E_R$ in the estimates.
Throughout,
$$
               -h\le V_x\le h,\qquad U_x\ge w-2h ,
$$
by (1) and the range of $G$. Both diagonals are long,
so genuine faces are excluded. The $A$ cap counts at
the two fixed tips are $n_{RF}=1$ and $n_{RG}=0$,
respectively. The end $P=Y_R$ gives a short side
at either fixed tip. Thus the two counts at $C=Y_L$
have odd sum. Move $B$ over $E_R$ with $C=Y_L$ and
$P\in G$, retaining $A\in D_L$. The $A$ cap now gives
a short side. Thus
$$
            \#\{A\in D_L,\ B\in E_R,\ C=Y_L,\ P=Y_R\}=1 .
$$

Keep $A,C$ on the left disk or loop and $B,P$ on the
right. Both diagonals span the gap. Thus no all-genuine
placement occurs and no two contacts can be on one cap.
For the disk counts triangulate the two polygonal disks
and add the regularized tests over their triangles, or
products of triangles. Common faces cancel modulo two.

* Keep $A\in D_L,C=Y_L$ and vary $B,P$ in that order
  on $E_R$ from $X_R$ to $Y_R$. The $A$ boundary is
  excluded and an order collision is impossible.
  Thus $B=X_R$ has odd count.
* Keep $B=X_R,C=Y_L$ with $A\in D_L,P\in D_R$.
  Both cap faces give short sides. The odd count
  at $P\in E_R$ forces an odd count at $A\in E_L$.
* Keep $B=X_R,P\in D_R$ and vary $A,C$ in that order
  on $E_L$ from $X_L$ to $Y_L$. The $P$ boundary and
  the order collision are impossible. Thus $A=X_L$
  has odd count.

At this last witness $A=X_L,B=X_R,C\in E_L,P\in D_R$
we have $|V_x|\le2h$ by (1), so $V_y\ge w-4h$ by
orientation and side equality. Thus $C,P$ are above
the respective upper tips. By (1)
$$
                 d_R\le P_x-B_x=V_x=C_x-A_x<d_L .
$$
This contradicts (4) and proves the theorem.
