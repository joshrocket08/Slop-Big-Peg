# Comparisons on polar walls

[Weak rhombic Big Peg](../README.md) · Geometric families · Research draft

These lemmas are used in the [uniform petal theorem](petals.md).
The local comparisons apply to selected walls of a collapsing sequence,
even when the number of walls is unbounded. The last two sections
also treat passages going back and forth inside a narrow strip.

We use [CS, connected circular sections](circular-sections.md)
for the distance scans, [L, limits](../compact/limits.md)
for comparisons on two traversals and area-zero local limits,
[C, compact limits](../compact/compact.md) for the structure of compact
passages, and [FG, finite networks](../compact/networks.md) for the
scalar transfer used in C. All areas refer to inscribed rhombi in
arbitrary order.

* [T1](#t1) gives compactness, including values at jumps.
  [T2](#t2) is a two-cut lemma with a movable lower input.
* [T3](#t3) collapses the opening of each petal on every
  diverging scale. [T4](#t4) treats contacts between arbitrary walls
  and the topology after a petal pinches.
* [T5](#t5) propagates separation to all higher levels.
  [T6](#t6) proves straightness and fixes the signs up to a first
  distance cut.
* [T7](#t7) gives ordered and reciprocal bisector tests.
  [T8](#t8) resolves openings in physical units, including sequences
  of distinct petals.

## Conventions

Let $M$ be the supremal rhombus area on a Jordan curve.
Work along a sequence with $M\to0$, a **collapse**, in which
the curves enclose the open unit disk. The polar walls used here
are contiguous genuine passages $r\mapsto r e^{if(r)}$ with
continuous real angles. A petal has two walls $F,G$ on $[1,T]$
with $0<g-f<2\pi$ up to a common tip where $g=f$. The strict
finite lists used in the theorem are circularly ordered pairs on
every level, with terminated pairs deleted, and only the intervening
arcs of the unit circle between them. Several arguments use just
one petal. A **physical** assertion uses the initial units or
actual plane positions, as distinguished from rescalings or
comparisons in real lifts.

Lengths may be divided by any $d$ bounded below, scaling $M$ by
$d^{-2}$. At each fixed index one may make arbitrarily small
piecewise linear approximations of the lifts on a common mesh
including all tips. This preserves strict order. Uniform
approximations of individual simple passages by simple polygons
are also allowed for local results. The upper bound on $M$ can be
increased arbitrarily little by compactness at that index, since
a limiting positive-area rhombus has distinct vertices. Thus C
applies to a compact limit of one genuine passage, using the
boundary of a sufficiently thin tube around the approximating
polygonal arc. No protected disk is needed in the results on
traces used this way.

Write $t(Q)=|Q|$, and $J$ for positive quarter turn. Positive
rhombi $A,B,P,C$ satisfy the three equations
$$
 A+P=B+C,\qquad (P-A)\cdot(C-B)=0,
$$
with both diagonals nonzero and $\det(P-A,C-B)>0$.
Use Brouwer degree modulo two unless signed degree is specified.
Variables range over parameters, also for fillings and multiple
visits. All selections by strict inequalities use open sets
around the selected zeros. Perturbations at fixed index may
be arbitrarily small after checking compact boundary exclusions,
identical on shared faces, as in CS I §2. An odd degree across
an interval with no boundary exits gives a compact connected set
of zeros meeting both ends. Otherwise there is a relatively clopen
separation of the two end sets in the compact zero set, by equality
of components and quasicomponents, contrary to degree invariance
on the part containing one end.

All limits allow subsequences. A choice made *slowly* allows
arbitrarily late indices at each fixed stage before diagonalizing.
In particular errors and $M$ can then be prescribed relative to
any finite list of positive separations at that stage.

<a id="t1"></a>

## T1. Angular compactness

Use Hausdorff limits on compact annuli, keeping whole fibers
over a radius. On shells of vanishing relative thickness at
positive limiting radius the angular range of one wall has
length at most $3\pi/2+o(1)$. The same bound holds for any
connected union in consistent lifts of finitely many limiting
intervals there, including base arcs. Otherwise four directions
of a square lie strictly inside available intervals, avoiding
every endpoint. Trim true angular crossings about these
directions and apply CS I §1. In this and other transverse
tests each angular crossing has degree one, so an invertible
root persists on the product by interpolating the radii to
the ideal values in small fixed windows.

Lifts normalized at one level are therefore uniformly bounded
on compact subannuli by partition into short radial intervals.
Every fiber of the limiting closed graph is a compact interval
by continuity, and supplies angular crossings of its interior
subintervals. For two ordered walls $f<g<f+2\pi$, a physical
meeting in the limit can only use lift difference zero or
$2\pi$, by equal-level order and the shell bound. Both types
in one shell are impossible. Shift one wall locally by a turn
to obtain a common angular chart at any meeting.

**Three contacts on a circle.** In a circle of radius $s$,
the three open angular targets $\phi-\theta,\phi,\phi+\theta$
exclude a limiting genuine fourth position of radius $0<t<s$
at angle $\phi$ if
$$
                         2s\cos\theta=s+t .
$$
Indeed at $\phi=0$ the linearized midpoint equations on the
circle give $\dot b=\dot c$, $\dot p=2\cos\theta\,\dot b$.
Perpendicularity gives $s\dot p=(s-t)\dot b$, so
$2t\dot b=0$. The same test with $(s-t)$ in place of
$(s+t)$ and the fourth point at angle $\phi+\pi$ works
by replacing $t$ by $-t$.

**One-sided limits.** At every radius an individual wall
has a single incoming and a single outgoing angle where defined.
The incoming angle is an endpoint of its fiber. Indeed the
cluster set on either side is connected. On a compact interval
a closed graph of compact connected fibers is connected, by
projecting a proposed separation, and one can take nested
closures from one side. From below no interior angle of the
fiber is possible by the three-contact test as $t\uparrow s$.

Suppose the outgoing cluster at $s$ contains
$[-10\epsilon,10\epsilon]$ after rotation, $0<\epsilon<1/100$.
For arbitrarily small fixed $\eta$ and some $\delta>0$
there are actual crossings of $[-\epsilon,\epsilon]$
in $[s+\delta,s+\eta]$. Use two fixed levels above $s$
with limiting positions on opposite sides. On such a crossing
hold its first point $B$ fixed and move $P$ to the end,
putting $v=P-B$, $d=|v|$. From the last $d=\delta/2$
onward, $\delta/2\le d\le 3s\epsilon$ for small $\eta$.
Solve $C-A=v$ on the inner circle on the branch
$$
          (A+C)/2=-\sqrt{s^2-d^2/4}\,Jv/d .
$$
The sign of $|B-A|-d$ changes from strictly positive to
strictly negative, since at the end this is the nearby branch
as $\eta\downarrow0$. At zeros, $|B-A|=|P-C|=d$ puts
$A,C$ strictly inside the available angular interval.
Thus this test has odd degree in the two inner angles and the
parameter of $P$. The two circle equations for the chord have
a simple root on the selected branch and the scalar changes
sign. One can first use full circles and excise to the windows.
At fixed $\epsilon,\eta,\delta$ the boundary margins are uniform
by compactness, so one can substitute the actual inner crossings
in vanishing shells. Both diagonals have length at least
$\delta/2$ for late indices by radial separation, impossible.

It follows at once that on each compact band only finitely
many fibers have length exceeding any fixed positive threshold.
A level with singleton fibers for the indicated walls will be
called **regular**. Every individual wall image on a compact
interval is a dendrite. Small subintervals in a fiber, together
with sufficiently short incident radial bands on the sides
whose one-sided values are in their interiors, give connected
neighborhoods. A circuit of nonconstant radius would cross a
regular circle twice. Two such fibers on one circle have
connected intersection if they meet, since otherwise their union
covers the circle. The angular test also excludes a whole circle
covered by finitely many such intervals.

**Simultaneous limits.** Take a common subsequence for the
full local boundary limit $K$ and the compact family of pairs
of wall graphs, including starts and terminal radii in
$[1,\infty]$. This means Hausdorff convergence of the finite
lists as compact sets of closed graphs with the local topology,
identifying common shifts by full turns. One can metrize using
local uniform convergence of distance functions on an exhaustion,
and bound lifts on each compact interval as above.
A limiting pair is realized along the whole subsequence and
any finite list of distinct pairs by eventually distinct petals.
New selections belong to the same limiting family after extraction.
The same convention applies after division by $d\to\infty$,
away from zero and with local choices of lifts. Use simultaneous
regularity only for countable lists unless more is proved.
In particular a contact between limiting fibers imposes no
equal-radius requirement on the approximating visits.

<a id="t2"></a>

## T2. Two cuts and a movable input

Here is the part of CS that we use. Take two ordered walls
$F,G$ with a middle band $[d-p,d+p]$. In a neighborhood of
this band require all cross-distances larger than $h$, with
a buffer in radius larger than $h$ at either end. Require
$M=o(h^2)$ and $p/h\to\infty$. From $d+p$ grow an interval
outward until the minimum cross-distance is $h$, taking a
minimizing pair of least sum of radii. Do the same inward
from $d-p$ with greatest sum. In each direction one needs
a candidate of distance at most $h$. Write $X_i,Y_i$ for
the two joins on $F,G$ respectively, $i=L,R$ for the lower
and upper cuts. Put
$$
 a=|Y_L|,\qquad b=|Y_R|,\qquad w=b-a .
$$
Assume
$$
              g(b)-f(|X_R|)=o(1),\qquad w^3\gg hb^2,
                                                        \tag{1}
$$
where $\gg$ in this note means the ratio tends to infinity.

Retain the intervening walls and cap the joins by straight
segments. The discarded upper continuation $E_R$ is either
the genuine pair through a common tip or the two true upper
portions joined by an artificial circular arc in their lifted
sector. In the second case require that the added arc is
inaccessible to $B$ in a rhombus with $A$ at or below
$a+h$ or on a retained wall and $P,C$ on retained $G$
(or the reflected choice). It suffices to check this using
$B=A+P-C$ and the equalities of sides.
For example all radii far above $3(b+h)$ work.
Fill $E_R$ with the upper cap by a parameter disk $D_R$
at radii $\ge b-2h$. Use the lifted polar sector above both
joins, filling the initial strip by coning its boundary to one
join in lifted coordinates. The strip uses the sector on the
higher of the two radii. In the common shell chart all limits
of its angular coordinates lie in the union of the two angular
intervals there.

**Movable counts.** After reflection and exchange if needed,
at $P=Y_R$ the positive rhombus counts for $B\in D_R$ and
$C$ on retained $G$ are
$$
             n(X_L)=1,\qquad n(Y_L)=0,
             \qquad \det(Y_L,Y_R)\ge-3hb ,               \tag{2}
$$
where $n(A)$ fixes the remaining vertex. Each degree persists
as $A$ moves genuinely at radii $\le a+h$.

Indeed the two caps and retained walls form the Jordan loop
of CS I §1. Cross-distances are at least $h$ with equality
only at the two specified pairs on the retained pieces.
The full scanned intervals, including the unmatched parts
between the two join radii, also have separation $h$.
The loop winds positively about a point in the middle
sector. At the middle section the inward replacement is
below and the upper cap returns in the correct lift by (1).
Equivalently, count on a transverse circular arc from
the sector to the opposite side of $F$. After division by
$h$ these are the inputs to CS I §§2–6 and II §§1–6.
The small-area tests in I and in II §§1–4 use only the
scanned graphs. In II §§5–6 the only additional genuine
tests have $B\in E_R$ with $A,C,P$ as above.
Thus (7)–(8) of CS II give (2), also for the artificial
continuation under the stated exclusion.

During the motion $|AP|\ge w-h$ and
$|BC|\ge2|B|-|A+P|\ge w-5h$. This excludes degeneracies
and genuine upper boundary contacts. A cap contact for
$B$ gives a short side, and $C=Y_R$ a collision.
At $C=Y_L$ the corner estimate CS II §7, using only
$|A|\le a+h$ and (2), gives $w^3\le16 hb^2$, impossible.

**Terminal directions.** In units of $b$, rotate $Y_R$
to $1$. The terminal interval of retained $G$ lies in
the nonnegative angles, and that of retained $F$ in the
nonpositive angles. Indeed at a common retained radius a
strict negative limiting $G$ angle forces a negative $F$
angle there too. Trim both terminal crossings over a common
interior angular interval. These disjoint passages converge
to the same circular arc, so L Part 1, Consequences forces
a rhombus with adjacent pairs on the two walls. Its area
is at least $h^2/2$ in the scan units, impossible. Above
the $F$ join radius the longer $G$ cannot cross the $F$
join angle, since equality strictly between the cut radii
gives distance less than $h$ and the order holds at the
common radius. If $a/b\to1$, an analogous unshared segment
can occur below the lower $F$ join. The same check there
keeps $G$ above that join angle. The lower joins themselves
have one limiting angle in the common shell chart and it
cannot be negative by the two-traversal argument. Reflection
gives the other assertion.

**Small input.** Suppose $b$ tends to infinity in physical
units and the walls reach down to physical radius one.
Carry $A$ down to the base if necessary. As $|A|/b\to0$,
in the rotated units
$$
     P\to e^{i\psi}\quad\Longrightarrow\quad
     C\to e^{i(\psi+\pi/3)},\qquad
     B\to e^{i(\psi-\pi/3)}.                                \tag{3}
$$
Indeed $|B|\ge1-o(1)$, $|C|\le1+o(1)$ and the sides at
$A$ agree. At $\psi=0$ the first degree in (2) therefore
forces a positive terminal crossing of $G$ to $\pi/3$.
The lift is fixed by the shell bound. Move $P$ from $Y_R$
back along it to the first small positive target $\theta$.
The motion stays on the shell and in $[0,\theta]$ up to
vanishing errors. Neither count changes. The cap, $Y_R$
and all degeneracies are excluded by (3), $Y_L$ by (2),
and a genuine upper contact by area.

All these exclusions persist for $|A|/b\le\kappa$ with
$\kappa>0$ sufficiently small, including an outward motion
when $a/b\to0$. Indeed (3) holds uniformly as $\kappa\to0$,
and a genuine $B$ is still excluded for genuine $A$.
Choose an open interval of small $\theta$ with positive
margins so that $\theta+\pi/3$ misses the incoming angle
of $G$ at one and $\theta-\pi/3$ the outgoing angles of
both walls there, ignoring unavailable sides. Now fix
$\kappa$ small. At any limiting root $|C|=1$ by the incoming
limit, and likewise $|B|=1$ if $B$ is on the upper boundary.
The latter also holds throughout the filling if the outgoing
angles agree in real lifts, by interpolation between them.
If the true tip tends to the cut radius there is no higher
level to consider. Whenever both radii are one,
$\det(A,P)=0$ by the diagonal identity CS I (1).

<a id="t3"></a>

## T3. Collapse of the opening

For a single petal the following statements hold uniformly
over choices of the petal.

1. On any scale tending to infinity, at every regular interior
   level of the scaled radial range above zero the limiting lifts
   agree. No limiting physical contact at a diverging radius
   uses opposite lifts.
2. In the original units, if there is a physical contact of
   limiting fibers at any finite level and the tip tends to
   infinity, the lifts agree at all sufficiently high regular
   levels. Here the threshold may depend on the limiting petal.

In fact every scan of T2 on the two walls of one petal with
upper radius diverging forces **another protected band above**
the cut. Use the genuine filling. If the two outgoing limits in
the units and lifts of T2 agree or the scaled tip is one,
carry the odd count to $A=F(\kappa b)$ for small regular
$\kappa$ and shift $P$ as there. The last conclusion of T2
forces $\det(A,P)=0$ in the limit. Choose $\theta$ off
the two directions of the limiting $A$ line, impossible.
Thus the outgoing angles differ in real lifts. They cannot
differ by a turn, since the terminal angular intervals
containing them meet at zero. By one-sided convergence a
fixed relative interval strictly above $b$ has cross-distance
bounded below by a fixed positive fraction of $b$.

To rule this out, suppose at diverging $d_0$ the walls
exist over $[(1-\epsilon_0)d_0,(1+\epsilon_0)d_0]$ with
all cross-distances at least $\epsilon_0 d_0$ for fixed
$\epsilon_0>0$. Take $\epsilon\downarrow0$ slowly with
$\epsilon^3 d_0\to\infty$, and take the largest center
$d\ge d_0$ with the same protection for $\epsilon$.
Use T2 with $p=\epsilon d/2$ and $h=10$ in physical units.
There are candidates at the unit starts and at the true tip.
One preliminary change may be needed to make the upper
meeting real. As in CS I §1, for a fixed small $\eta>0$
no shell $[r,(1+\eta)^3r]$ here contains both a pair with
lift difference within $\eta$ of zero and one within $\eta$
of $2\pi$, by T1. If above $d+p$ there is a pair satisfying
$$
 \max(u,v)\le(1+\eta)\min(u,v),\qquad
                   |g(v)-f(u)-2\pi|\le\eta ,
$$
take the last such pair by largest radius $z$. The common
tip exceeds $(1+\eta)z$. On $(z,(1+\eta)z)$ all cross
differences lie in $(\eta,2\pi-\eta)$ by the shell exclusion,
maximality and continuity from equal-level pairs. This
already contradicts maximality of $d$.

The upper cut is therefore real, and $w\ge\epsilon d$,
$b\le d+w$ imply (1) of T2. The later protected band just
proved contradicts maximality again. At a separated regular
level one would have precisely the forbidden protection.
An opposite-lift meeting at a diverging level likewise forces
a protected band by the last-pair argument. This proves 1.

For 2, the levels of physical separation above the given
contact form an open set. At any sufficiently high finite
right endpoint of a component the meeting is real by 1
and a diagonal selection. Scan from a fixed protected band
in the component with $h\downarrow0$ slowly and $M=o(h^2)$.
The cuts approach its two endpoints by compact separation,
using the true tip for an unbounded component. Require (1)
of T2 by taking $h$ sufficiently small, first at each fixed
component. In the unbounded case $w/b\to1$ and the upper
meeting is real by 1. If separation persists arbitrarily
high, these scans give $b\to\infty$, contradicting 1 by
the later protected band. Opposite lifts at high regular
levels are already excluded.

<a id="t4"></a>

## T4. Contacts and pinches

A **lens** is an interval $(a,b)$ of disjoint physical
fibers with a meeting at both ends.

### High lenses between arbitrary walls

On any diverging scale two walls surviving past $5b$ in
the scaled units cannot meet at $b>0$ after separation at
a smaller positive regular level. Moreover in the original
limiting family there is a finite $L$ such that no lens
ends at $b>L$ if both limiting wall ranges extend beyond
$5b$.

For the first assertion take the component of separation
about the indicated level. Its lower end may be zero.
For the second suppose a sequence of lenses ends at
radii tending to infinity, and realize each on sufficiently
late indices. In both cases scan from a protected band in
the component, with order chosen so the upper meeting is
real. The threshold $h$ tends to zero slowly relative to
the upper radius. When the lower end is zero take $h$
much larger than one in physical units, using the unit
starts as candidates. Otherwise the scans approach both
prescribed ends. For varying lenses take the index late
enough separately for each, with $h b^2=o((b-a)^3)$,
$M=o(h^2)$ in physical units. Thus T2 applies even to
lenses with $a/b\to1$, joining artificially at four times
the upper radius.

In the normalized shell of T2, shift $P$ and transport
both counts to the same small fixed radius $\kappa$ on
their respective walls. In choosing $\theta$ require
additionally that $\theta+\pi/3$ avoid the endpoints of
the retained $G$ interval and $\theta-\pi/3$ the endpoints
of the upper continuation intervals in the shell. Fix
$\kappa$ small relative to all these margins.

Join the two inputs through the base, following genuine
walls down to the unit circle and using the intervening
boundary. Truncate any petal reaching beyond $\kappa$
at a radius in $[\kappa/2,3\kappa/4]$, replacing the
remainder by a segment of length $o(1)$. This is possible
uniformly by T3, since otherwise a sequence of individual
petals would contradict it at an interior regular level.
Each replacement thus limits to genuine positions of
strictly positive scaled radius. The connecting path need
not be simple.

In transporting the count the only new exit has $A$ on
a replacement and $B$ on a genuine upper portion. In the
limit $P,B,C$ are on the unit circle by T2, strictly
inside their angular intervals by the margins. Since
$A$ is collinear with $P$ and the center, the three-contact
test of T1 excludes this exit, including the antipodal case.
Constancy contradicts (2) of T2. This proves both assertions.

### One petal

A limiting petal is **pinched** at its first physical meeting,
which may be the unit level. From then on its two walls have
equal real lifts at every regular level. A petal with no
meeting is **unpinched**, necessarily of infinite range.
Only countably many members have any open range before
meeting. Each has a positive open base interval, and for
distinct members these intervals are disjoint by simultaneous
realization.

Here are details of the topology in the pinched case. First
restrict both walls to radii above a regular $r>1$. There
are only finitely many lenses on a compact range. Otherwise
take disjoint ones accumulating from one side at $s>1$.
All their positions, including both ends, approach one
point of radius $s$ by T1. Fix a small $\epsilon>0$ with
$s-\epsilon>1$ and choose one such lens inside the ball
of radius $\epsilon/100$ there. Apply T2 to this fixed
lens with $h$ slowly tending to zero and with the genuine
upper continuation. If necessary exchange the walls to
make the upper meeting real. In case this reverses the lift
used through the tip, instead use the artificial upper arc
at $s+\epsilon$, taking $\epsilon$ small within both ranges.
This arc is inaccessible since $|P-C|<\epsilon/20$ and
hence every side is small. At a finite tip limit $s$ the
meeting is necessarily real for all sufficiently close
lenses by the shell bound. Carry $A$ on its true wall to
$s-\epsilon$ in the odd count of T2. No root is possible
there by the same side bound.

Consequently on such compact ranges the wall images
intersect in finitely many components, by connectedness
of the fibers of the intersection (T1). Their union when
connected is locally connected with finitely many simple
circuits. Indeed in adding one dendrite to the other, each
excursion of a new circuit must use the unique joining arc
between two distinct components of the intersection, with
interior off the first dendrite. There are only finitely
many such arcs. If the tip stays finite, C §9h now makes
the whole upper passage a dendrite. If the tip goes to
infinity take a high regular level $R$ and join there by
a vanishing segment, using T3. The one-join argument below
makes this union a dendrite as well.

Two subcontinua of a dendrite have connected intersection
when nonempty, since each contains the unique arc between
any two of its points. Thus separation cannot recur after
a meeting strictly above one. If there is a meeting at one,
the entire intersection on the same compact range extended
to the base now has at most two components. Repeat the
dendrite argument including the base. This proves the
physical assertion. The meeting type is locally constant
by T1 and real at the finite tip or high regular levels
by T3, proving the lift assertion.

### One vanishing join at large radius

We justify the above application of C §9h. Beyond a fixed
$R_0$ there is one position on each regular circle, so all
circuits lie in $|z|\le R_0$. The initial construction of
C §9h on the upper passage uses approximation by walks
and the presence of a circuit. This works equally with the
vanishing join at $R$. In the lifted one-circuit space
of C §7, the projected circuit is in that fixed disk.
The free intervals and traversals required in C §§7b–c
are available. On each arc first take a subinterval lying
in a fixed selection of the two compact passage limits
and missing the other if applicable, using closedness.
Shorten successively by C Theorems 4 and 5 on the individual
passages, avoiding the finitely many end positions.
Traversals then follow by first exit, also in a chart of
local injectivity on the lift.

Use the scalar and seam test of C §§7c–e. We need only
exclude a connected component of scalar zeros from a cyclic
placement reaching the artificial join. A length class
fixes the center and directed diagonal frame, allowing
continuous changes of half-lengths on straight tracks.
A class having a representative in any fixed disk of
radius $D\ge R_0$ is bounded uniformly for large $R$.
Indeed an increase of a half-length past $4D$ would force
the two opposite straight tracks through the same regular
circle between $2D$ and $3D$ in distinct positions.

If the component reaches the join for $R\to\infty$, its
projection to length classes is nonconstant. By C §7c
the anchors travel on four fixed tracks of one geometry.
Their initial positions are uniformly bounded and their
final positions cannot all stay bounded, by the class
bound. At least two diverge by midpoint equality, after
extraction. Their connected tracks pass through the same
points of arbitrarily many intermediate regular circles.
The supports must coincide since distinct individual
supports intersect in at most four points. In parallel
geometry this permits at most an adjacent pair, impossible
by equality of sides with the other pair bounded. In the
two-conic geometry the only possible coincidence is an
opposite pair on a nonlinear hyperbola. This would give
a bounded midpoint. Both tracks use the same branch since
they pass through a common position on a fixed large
regular circle. If their terminal arcs leave that position
on opposite sides, a larger intermediate regular circle
has two distinct visits. On the same side, the nearer
terminal point in branch order lies between the common
point and the farther one. In asymptote coordinates both
coordinates are monotone. Along a coordinate where the
nearer point diverges the farther then diverges with the
same sign, impossible. Here one may center the coordinates
at the common bounded position, so the argument is uniform
over varying geometries.

This excludes the join from all components carrying cyclic
zeros for large $R$. In the clopen separation and transfer
of C §7e and FG Part III §8 one can exclude the join along
with the closing seam and cutoff. All retained contacts
are genuine, giving the required contradiction.

<a id="t5"></a>

## T5. Separation at all higher levels

Suppose two walls from distinct petals have disjoint limiting
fibers at every common finite level at or above one in units
$T\to\infty$, including any terminal levels. Assume a common
protected neighborhood of one. Then the two actual walls
above physical radius $T$ have minimum cross-distance
$\ge cT$ for some $c>0$.

### The forced upper arc

Suppose instead a pair is at distance $o(T)$. Both radii
must be much larger than $T$. Scan as in T2 with $h=o(T)$
tending to infinity and larger than this distance. Use the
unit starts as lower candidates, and the available ranges
of the two walls for the upper scan. The lower radii are
$O(T)$ and $b/T\to\infty$. Exchange names to make the upper
meeting real. There may be no room for an upper continuation.
Use only CS I §§2–6, which require none. They give
$n_{LF}=1$ after reflection and exchange if needed
(CS I (2) and $g_L=0$). This includes either behavior of
$a/h$. In units of $b$ the count is
$$
 \#\{A=X_L,\ B\in X_RY_R,\ C,P\in G
                       \text{ in increasing radius}\}=1 .    \tag{1}
$$
Rotate so the upper joins tend to $H=1$. Then $A\to0$,
$B\to1$, $|C|\to1$ by the side lengths and $|P|\to1$
by order. Hence $P\to e^{i60^\circ}$, $C\to e^{i120^\circ}$.
The terminal-direction argument of T2 uses only the
retained walls. Their two intervals are therefore
$$
  [-a_*,0],\quad[0,b_*],\qquad b_*\ge120^\circ,\qquad
                    a_*+b_*\le270^\circ .
$$
Call the incoming limits $f,g$ respectively, each an
endpoint by T1. No two retained subpassages can converge
to a common nonstraight Jordan arc by L Part 1 and their
separation $h$ in physical units.

For $0<r<1$ put
$$
 \cos\gamma_\pm(r)=(1\pm r)/2,\qquad
                      Z_\pm(r)=\pm r e^{i\gamma_\pm(r)} .
$$
By T1 every limiting genuine position $r e^{i\alpha}$
forbids three interior angles $\psi,\psi\pm\gamma$ on
the available arcs, avoiding the split zero, where
$(\psi,\gamma)=(\alpha,\gamma_+)$ or
$(\alpha+180^\circ,\gamma_-)$. In particular no such
position has angle $60^\circ$. Also if $a_*>0$, either
wall meeting $Z_+$ on this open radial range must follow
that branch throughout. Indeed near any branch point the
other two targets $\gamma_+,2\gamma_+$ are strictly
interior and the one at the split becomes available on
either side. Thus the branch is relatively open and closed
on the connected wall graph.

### Continuing the count when an incoming angle is zero

In these cases move $A$ up $F$ to any fixed regular level
strictly below one. While $A$ stays a definite distance
from $H$, $P=Y_R$, $C=P$ and vanishing sides are excluded.
The diagonal $AP$ is mixed, and $BC$ cannot vanish in
the limit, since then $P\to2H-A$ outside the disk.
So $B$ cannot reach a genuine endpoint.

If $g=0$, near the initial face $P,C$ are necessarily
on the limiting unit circle, away from the incoming zero,
and satisfy
$$
 P=e^{i\theta},\quad C=e^{2i\theta},\quad
       A=(2\cos\theta-1)e^{i\theta},\qquad
                         0<\theta<90^\circ .               \tag{2}
$$
This follows by $|P-B|=|P-C|$. Take a connected continuation
of roots from the odd face to the chosen level or a boundary
exit, by the clopen degree rule. In its limit (2) is both
open and closed. Nearby limiting $P,C$ must still be circular,
and either extreme of $\theta$ would force $|A|=1$.
In particular the remaining face $C=Y_L$ is excluded.
The continuing components project onto the full $A$ range,
so all limiting $F$ positions for $0<r<1$ lie on one of
$Z_\pm$, the same choice by connectedness. For $Z_+$,
order forces every $G$ angle near one at least $\gamma_+(r)$.
It cannot be greater by the three-contact test on
$(0,120^\circ)$, since $g=0$. This gives two traversals
of a common nonstraight arc. Hence
$$
              g=0 \quad\Longrightarrow\quad
                F=Z_-,\quad f=-90^\circ .                 \tag{3}
$$

For $f=0$, $g=b_*$, the possible exit $C=Y_L$ has
$C\to0$ and forces
$$
   A\to(1/2,-y),\qquad P\to(1/2,y),\qquad
                    0\le y<\sqrt3/2 .
$$
The angle barrier $60^\circ$ and the incoming angles put
$F$ in $(-300^\circ,60^\circ)$ and $G$ in
$(60^\circ,420^\circ)$ on the open range. Thus the actual
angles limit to $-\beta,360^\circ+\beta$ respectively.
If $\beta>0$, order at both radii forces both fibers to
cover $[-\beta,\beta]$ modulo a turn, impossible. If
$\beta=0$, set $\Delta=|P-A|\to0$ in the upper units.
At the actual roots CS I (1) gives
$$
   \big||P|^2-|A|^2\big|
      =2\Delta|\det(B,C)|/|B-C|=O(\Delta T/b).
$$
Also $\det(A,P)>0$ since the unit direction of $P-A$
tends upward. Thus the lifts differ by **more** than one
turn. Order at the smaller radius and continuity on the
longer wall supply a full-turn meeting to physical accuracy
$o(T)$ at radius $(1/2+o(1))b$.

In this last event restart the scans with the same middle
band, taking a new tolerance still $o(T)$ but larger than
this distance. This event cannot repeat four times. On
the fourth scan the original walls extend beyond five
times the new upper radius. By T4 the real upper meeting
at one then forces physical agreement at all smaller regular
radii. By closure at least one meeting type occurs at every
level, and one type holds throughout by T1. This excludes
the full-turn meeting at $1/2$. Thus it suffices to treat
a scan where no such exit occurs.

We can now carry (1) up to regular levels arbitrarily close
to one from below in the case $f=0$, $g=b_*$. At those
levels $A$ is close to $H$ and hence so are $P,C$.
Both are on the limiting circle by $g=b_*$, so (2) applies
with small positive $\theta$. Thus $F=Z_+$ at the indicated
regular levels. All arguments concerning very short
diagonals can be made on the original equations, with
regularizations arbitrarily small at each fixed index.

### A chord test for both remaining possibilities

Rotate the positive axis to angle $\phi$ on a genuine open
terminal arc. Use two independent parameters $U,V$ on the
paths specified below, in the unit disk up to vanishing
errors. Write
$$
 \begin{gathered}
 q=x_U-x_V,\quad l=y_V-y_U,\quad m=(U+V)/2,\\
 Z=(\sqrt{\max(0,1-l^2/4)},0),\qquad R=|m-Z|^2-l^2 .
 \end{gathered}
$$
Count $(q,R)=0$ on $l>0$ by counting $q=0,R<0$ at the
parameter edges, with generic tiny shifts if necessary.
At $l=0$ neither event is possible since the apex $(1,0)$
is avoided. At a limiting root $|m|\le |Z|$ so
$l\le 2|Z|$, giving $l\le\sqrt2$. Equality requires
$m=-Z$ and both positions on the circle. The vertical
chord $UV$ translates to the equal circle chord about $Z$,
making a positive-area rhombus. Indeed $m-Z$ cannot be
vertical by the width of the disk at $x=Z_x$.

An odd count is impossible if the requisite outer angles
$\pm\arcsin(l/2)$ lie strictly in the available arc with
a margin. Adjoin equations prescribing the difference
of two outer contacts to be $V-U$, and test the squared
distance between chord midpoints minus $|V-U|^2$.
The two angles on the branch about $Z$ are uniquely and
simply determined, recovering $R$ at $q=0$. Substitute true
angular crossings by T1. This yields genuine area bounded
below, provided possible artificial base replacements are
excluded as follows.

When the connection of T4 at small radius $\kappa$ is used,
choose $\phi$ so neither vertical pole is an incoming angle
or terminal interval endpoint on the paths. At a limiting
replacement root as $\kappa\downarrow0$ one position tends
to zero and the other to a vertical pole, by $q=R=0$.
Thus for sufficiently small fixed $\kappa$ the latter must
already be exactly on the unit circle in the limit and on
an open available arc, by the one-sided limits. The
replacement limits to a genuine position of positive radius,
so T1 excludes those three outer contacts. This proves the
exclusion uniformly.

**If $g=b_*$**, take $\phi=60^\circ$. Use the whole path
from $F$ down through the base connection and up $G$ for
each variable. Stop on $G$ at its first terminal
$120^\circ-\epsilon$ from below in radius, starting the
terminal search at a level tending slowly to one with
angle tending to $g$. Thus included terminal angles are
in $[120^\circ-\epsilon,b_*]$. If $f<0$ use the analogous
first terminal $-\epsilon'$ on $F$, with
$0<\epsilon'<-f$. If $f=0$ use instead a fixed regular
$Z_+(r)$ sufficiently close to one in radius. All these
endpoint choices can be made with distinct abscissas
$x_1,x_2$ near $1/2$, ordinates near $\mp\sqrt3/2$.
In the $Z_+$ choice $x_1>1/2$ since
$1-r=2(1-\cos\gamma_+(r))$. The axis at or beyond
$\min(x_1,x_2)$ is missed by the $60^\circ$ barrier
and terminal choices.

On $q=0$ with either endpoint fixed, $R<0$ on the opposite
side of the axis. Indeed in the extreme model at $x=1/2$
the horizontal and vertical contributions to $|m-Z|^2$
are at most $1/4$ and $3/16$, whereas $l^2\ge3/4$.
We claim $R>0$ on the same side. Write $x=\cos\theta$
for the endpoint abscissa, $s=\sin\theta$, $t\le s$ for
the magnitude of its ordinate and $u\le s$ for the other
magnitude. Then
$$
 R=1+x^2-2x\sqrt{1-(t-u)^2/4}-t^2-u^2+3tu .
$$
For $t$ close to $\sqrt3/2$ this strictly increases
with $u$ on $[0,s]$, and at $t=s$ its unique zero is
$$
                 u_*=x\tan(\theta/3).
$$
Indeed $s-u_*=2\sin(\theta/3)$ and direct substitution
gives zero. For $u\le u_*$ the expression decreases with
$t$ near $s$, since its derivative is
$x(t-u)/(2\sqrt{1-(t-u)^2/4})-2t+3u<0$.
Consequently a violation requires $u\le u_*$.

Put $\alpha=\arctan(u/x)$ and $r=x/\cos\alpha$.
Then $\alpha+\gamma_+(r)\le\theta$, with equality at
$\alpha=\theta/3$. Indeed
$r=\cos\theta/\cos(\theta/3)=2\cos(2\theta/3)-1$
there, and on the interval the derivative in radians is
$1-r\tan\alpha/(2\sin\gamma_+(r))>0$ for $\theta$
near $60^\circ$. For the upper endpoint and the $Z_+$
endpoint $\theta<60^\circ$, so all three targets of
T1 lie strictly between $0$ and $120^\circ$. For the
negative terminal endpoint, $\theta=60^\circ+\epsilon'$.
The three angles about $60^\circ-\alpha$ are then
at least $-\epsilon'$ and strictly below $120^\circ$
(the largest is at most $60^\circ+\gamma_+(x)$).
They are all available unless the smallest equals zero.
That equality puts the other wall position on $Z_+$,
already excluded by its isolation and the nonzero incoming
angles. This proves the claim.

Now only $U$ fixed at the lower endpoint or $V$ fixed
at the upper endpoint contributes for $l>0$. The first
counts $V$ crossing the upper half of $x=x_1$ with parity
one precisely if $x_2>x_1$, by entry into the upper-right
quadrant and the axis exclusion. The other counts $U$
crossing the lower half of $x=x_2$ with opposite parity.
All margins on the limiting sets are strict. Perturb
$\phi$ slightly to avoid vertical poles as required,
keeping the outer angles strictly on the available arc.
Take $\kappa$ sufficiently small. The odd count is impossible.

**If $g=0$**, use (3) and take $\phi=-45^\circ$. Run $U$
only on $F$ up from its lower join to the first terminal
$-90^\circ+\epsilon$ and $V$ on $G$ from its lower join to
just before terminal motion, with limiting angle zero.
The endpoint abscissas are distinct near $1/\sqrt2$.
Both vertical poles and the apex are missed on the terminal
shell and the equality $l=\sqrt2$ is impossible there,
so the open arc $(-90^\circ,0)$ suffices.

At $x$ near $1/\sqrt2$ the $F$ positions are close to
the lower endpoint as $\epsilon\to0$, since the angle of
$Z_-$ lies between $-120^\circ$ and $-90^\circ$. The $G$
positions there have positive ordinate. For
$0.65\le r<1$ the angle $-45^\circ$ is excluded by T1
on the negative arc. Hence $G$ has lift greater than
$-45^\circ$ and by order at most
$\arg Z_-(r)+360^\circ\le270^\circ$. A nonpositive
ordinate at $x\ge1/\sqrt2$ would require the extreme
$270^\circ$ at radius one, unavailable. Thus $R<0$
at the upper edges on $q=0$, since the extreme bounds
for $|m-Z|^2$ are $(1-1/\sqrt2)^2+1/8$ and $l^2\ge1/2$.
At a lower edge the limiting $R$ on $q=0$ is one minus
the squared radius of the other point, strictly positive
since both poles are absent. Again the upper-edge parities
are complementary by their distinct positive abscissas.
This last contradiction proves separation.

<a id="t6"></a>

## T6. A ray up to a first distance cut

On one petal take an outward scan from a bounded positive
level using $h\downarrow0$, $M=o(h^2)$, with cut escaping
to infinity. On every diverging scale at or below the cut,
the two retained walls converge to a single ray on compact
subannuli of their range, including both cut positions and
their entire terminal fibers. Directions may initially depend
on the scale and subsequence. The two local degrees defined
below are $d_-=0,d_+=1$ at every diverging level a fixed
relative distance below the cut, also after reflection and
exchange. These conclusions use no hypotheses on other
petals.

Work first in cut units. The walls are separated by $h$
in physical units, so there is no mixed rhombus with two
adjacent positions on each. By T3 they agree at regular
levels in $(0,1)$. At every interior radius the common
part is a singleton, since it contains the incoming value
and any nontrivial common interval contradicts L Part 1
as in T2. The common point $Y(t)$ is continuous by
closedness. Each remaining fiber consists of an excursion
from $Y(t)$, negative on $F$, positive on $G$, by order at
the actual radii and absence of any common subinterval.

### The two local degrees

About a regular radius choose a short compact interval $I$
and a still shorter inner interval $I'$ about that radius.
For true $B\in F,P\in G$ at levels of $I'$, count on $A\in F$
over $I$ the zeros
$$
 S=|A-B|^2-|P-B|^2=0,\qquad
       \arg Z>g(|Z|),\qquad Z=A+P-B .                      \tag{1}
$$
Write $d_-,d_+$ for the parts before and after $B$ in
increasing radius. At zeros of $S$ both $A,Z$ are arbitrarily
close to the common position and their radii interior to $I$
by shrinking $I'$ after $I$. Use a common angular chart.
A tie is a forbidden mixed rhombus. Thus both degrees
are constant on this product at each late index. The
same reasoning works on continuous motions with **positions**
$B,P$ sufficiently close to the indicated point, whenever
the chart extends over $I$.

**Their sum is odd.** It equals the degree of
$$
                 C-A=P-B,\qquad |A-B|<|P-B|
                                                        \tag{2}
$$
on $A\in F,C\in G$ over $I$. Indeed eliminate the radial
parameter of $C$ and count the sign in (1) at the boundary
of $S<0$. To compute it, first take a smaller interval in
$I'$ where the two wall limits consist of one common
straight interval. Such intervals occur in every open
part. The graph $Y$ is a Jordan arc there. Shorten to a
subarc free in each compact passage image in succession,
using C Theorems 4 and 5 and local connectedness from T1.
No other fiber portions can attach inside a free subarc.
By L Part 1 that subarc must be straight.

On a compact subinterval of this straight window let $x$
be projection along the line in order of increasing radius.
Adjoin to (2)
$$
 (1-u)x_B+u x_A=\lambda,\qquad
 (1-u)x_P+u x_C=\lambda,\qquad 0\le u\le1/2
$$
for an interior projection $\lambda$. In the limit
$x_B=x_P$, hence $B=P$ and the closed inequality makes all
positions equal. Thus no ends occur and at $u=0$ the
degree is $d_-+d_+$ by the two odd scalar crossings and
localization of (2). At $u=1/2$ exchange
$(A,C)\leftrightarrow(B,P)$. The fixed zeros are the pairs
of crossings at $\lambda$, of odd parity. At fixed index
perturb the paths arbitrarily little so these are transverse
crossings with nonparallel tangents in each pair. They are
then regular zeros by midpoint and difference parameters.
The remaining contribution is even. Indeed in the inequality
use $|(P-B+C-A)/2|$ on the right, unchanged at zeros.
Off small fixed-point neighborhoods take paired local
patches disjoint from their images and perturb equivariantly
on a finite cover of the remaining compact zero set. This
gives paired regular zeros by ordinary transversality.
All exclusions persist under sufficiently small perturbations.

**Opposite inputs.** Fix $P=G(y)$ at a regular level,
and $X=F(x)$ with $x<y$ separated in the limit. On the
triangle $x\le t_A\le t_B\le y$, count (1) on its
boundary. There are no diagonal roots and the $B=F(y)$
edge gives $d_-$ by localization. Thus $d_-$ counts
$$
       |X-B|=|P-B|,\qquad \arg(X+P-B)>g(|X+P-B|)             \tag{3}
$$
on $B$ between $x,y$. The unrestricted scalar count is
one by the opposite end signs. For $x>y$ use $d_+$.

Suppose a negative excursion of $F$ occurs in $I'$ at $r$.
Rotate to $Y(r)=r$. From a nearby regular $y>r$ take $X$
at the first crossing toward the excursion of a fixed
small interior angle $-\theta$. Its radius tends to $r$
for $y$ sufficiently close by local finiteness of excursions
of a fixed size. Letting the index tend to infinity first,
then $y\downarrow r$, any limiting $B$ in (3) lies on the
arc $[-\theta,0]$ at radius $r$. The bisector puts both
$B,X+P-B$ at $r e^{-i\theta/2}$. This is strictly below
the entire $G$ fiber, so $d_-=0$. Using $y<r$ gives
$d_+=0$, impossible. Reflect to treat $G$. Thus every
regular level has a regular neighborhood. On each component
of that open set the common graph is straight by L Part 1.

### Passing a single exceptional fiber

The remaining exceptional set is relatively closed and
countable, so if nonempty has an isolated member. Normalize
that one to radius one and $Y(1)=1$, and suppose $F$ has
a negative excursion. On a short fixed $I$ the limits lie
on the two neighboring straight lines through $1$ and
the two circular intervals at one, in one angular chart.
Use (1) with $B,P$ sufficiently close to $1$. At equal
regular input levels on either side the degrees agree
with the local ones by localization. The first-crossing
test (3) gives
$$
         d_+=0\text{ on the left},\qquad
         d_-=0\text{ on the right}.                         \tag{4}
$$
Indeed the tested portions stay close to $1$, since from
either side the first crossing keeps $F$ above the selected
small negative angle up to vanishing errors.

Both degrees pass unchanged across this fiber. Here is
the jump argument, which also works with just one neighboring
straight line. Choose small interior angles of the excursions
$B_0=e^{-i\theta}$, $P_0=e^{i\phi}$, taking $\phi=0$ if
there is no $G$ excursion. For generic such angles there
are no limiting $A\in F,C\in G$ with
$$
       C-A=P_0-B_0,\qquad |A-B_0|=|P_0-B_0|=l .            \tag{5}
$$
For $\phi=0$ and $C$ on a line one needs
$C=1+ld$, $A=B_0+ld$ for one of finitely many unit
directions $d$. Then $(B_0-1)/l+d$ is generically parallel
to none of the lines, and $2B_0\cdot d+l=0$ fails
generically since $l=2\sin(\theta/2)$. This covers the
singleton $G$ case. When both angles vary and both other
points lie on lines, parallel lines require a fixed direction
of $P_0-B_0$. For nonparallel lines the points are affine
functions of that vector, and the squared length equation
is a proper analytic condition by setting $\phi=0$.
If $A$ is circular it must be $P_0$ or
$e^{-i(2\theta+\phi)}$. The first is unavailable on $F$,
the second gives $C=(2\cos(\theta+\phi)-1)B_0$ off the
circle and generically off both lines by varying $\phi$.
Exchange to treat circular $C$.

Move $B,P$ from both sides to the first visits to the
chosen angles, taking $P$ at radius one in the singleton
case. This stays local by the same first-crossing check.
Change the $B$ visit and then the $P$ visit by interpolating
the nearly equal positions on short segments. Ties are
excluded by (5). For the $B$ change compare separately
the pieces before both visits and after both. Their inner
ends stay at $S<0$. The omitted intervening piece contributes
zero for either visit. Its limiting positions lie in the
same angular interval, so contract it to $B_0$ in lifted
shell coordinates. Equation (5) continues to exclude ties
and the endpoints never give roots. For the $P$ change
the $A$ domains are unchanged. This proves the claim,
contradicting (4) and oddness.

Thus the common graph is straight throughout, hence a ray
since it approaches zero. Both terminal joins converge to
its endpoint. Otherwise the two terminal intervals contain
the ray angle and the distinct common join angle, contradicting
the common-arc exclusion. The directions of any excursions
at this last shell follow from T2, including the unshared
overhang.

### The value at the first distance cut

Rotate the ray to the positive axis. Write $B_*,H$ for
the two upper joins and $\eta=|B_*-H|$ in cut units.
For $d_-$ allow $A$ from a fixed nearby earlier radius to
$B$, extending $G$ beyond $H$ by the ray $H+s e$,
$e=H/|H|$, $s\ge0$. At an added-ray tie $Z=H+s e$
and $l=|P-B|=|A-B|$ we have
$$
 \begin{aligned}
 0>|A|^2-|B|^2
 &= |Z|^2-|P|^2+2l^2-|B-Z|^2\\
 &\ge |H|^2-|P|^2+2l^2-|B-H|^2 ,
 \end{aligned}                                            \tag{6}
$$
using $B\cdot e>0$. In particular there is no such tie
at $B=B_*$ or $P=H$.

At $(B_*,H)$ the value is zero. Every $A$ at a scalar
root starts below the extended graph by order and the
overhang check. The segment from $A$ to $Z=A+H-B_*$
misses the true graph by separation $\eta$ and the absence
of ties at $Z$. At an added-ray crossing, in coordinates
along $e$, write $(a,c)=B_*-H$. We would have
$$
 A=H+t(B_*-H)+s e,\quad 0<t\le1,\quad
 s=(1-t)a+\sqrt{\eta^2-(1-t)^2c^2}\ge0 ,
$$
since the other root from $|A-B_*|=\eta$ is negative.
Then $A_x>(B_*)_x$ and $|A-H|\ge\eta$ imply
$|A|>|B_*|$, impossible.

Transport this zero to the regular pair at $1-\epsilon$
for sufficiently small fixed $\epsilon>0$. If there is
any excursion, assume by reflection one is on $F$.
Run the motion from the regular pair toward the end.

* Without a $G$ excursion move $P$ to $H$ first.
  For $P\to u\in[1-\epsilon,1]$ the lower bound (6)
  tends to $1-u^2+2(u-1+\epsilon)^2-\epsilon^2 \ge\epsilon^2$. Then move $B$ at $P=H$, jumping over
  any excursion by (5) with $\phi=0$. On this jump (6)
  stays strictly positive in the limit since $l$ stays
  positive, also when contracting the omitted piece.
* With both excursions choose generic interior angles
  as in (5) much smaller than $\epsilon$. Move $B$ to
  the first negative target with $P$ fixed. Then
  $|B-H|\le\epsilon$ in the limit so (6) excludes a tie.
  Move $P$ to its positive target, jump both visits as
  above, and move $B$ to $B_*$. In these steps $B$ limits
  to a small nonpositive angle on the unit circle, $P$
  to the ray below one or a small nonnegative angle on
  the circle, staying distinct. For $Z$ on the added ray
  we have $B\cdot(Z-P)\ge0$ in the limit, so
  $|A|^2-|B|^2=2B\cdot(Z-P)+l^2>0$, impossible even on
  the jump and contraction. Finally use (6) at $B=B_*$
  to move $P$ to $H$.

If $F$ has a terminal excursion, (3) from the regular pair
to the first small negative crossing gives $d_+=0$ as well.
For this triangle $A$ is after $B$, so check the added
ray separately. At a limiting tie $Z-P$ is horizontal
to the right of length at least $\epsilon$. If $B$ is
on the terminal shell then $|A|>1$. Otherwise
$1-\epsilon\le B\le1$ on the axis and $A=B+Z-P$
forces $B=1-\epsilon=P$, contradicting the side length.
Thus (3) applies, and as $\epsilon\downarrow0$ its strict
negative sign at the intermediate angular point also holds
for the extension. Oddness excludes the excursion.

This proves the stated values near the cut. The entire
interior argument applies also on smaller diverging scales,
using any compact subannuli inside the retained range.
At all equal-radius pairs between a tested diverging level
and a fixed relative distance below the cut we have
$|P-B|=o(|B|)$ and all positions at relatively near levels
converge to the same rescaled point. Failure along any
subsequence contradicts the ray result on that scale.
Thus the degrees continue in overlapping charts down to
the tested level, independent of the total angular turn.

<a id="t7"></a>

## T7. Bisector comparisons in a horizontal band

Here are the versions for individual walls and for passages
with arbitrarily many returns. Work in units $T\to\infty$
unless physical units are specified. The four slots live
in fixed windows with ordinates $o(1)$ and with slack at
all ends. For instance the windows may be on a ray in T6,
on its opposite, or on a whole horizontal passage. The
selection of horizontal visits in a window may itself be
by an ordinate restriction with no exits. A slot can be
a finite collection of such pieces, varying with the index.
Always include all its visits. Its crossing parity $n_i$ is
the degree of a specified abscissa in the interior, constant
as that target varies there.

For a left input $A$ and a right input $P$ near abscissas
$a<p$ separated by a fixed margin, write
$$
 n=(P-A)/|P-A|,\quad m=(A+P)/2,\quad S=A+P-B-C .
$$
Use middle contacts $B,C$ on $b,c$ near $(a+p)/2$,
physically separated by much more than $\sqrt M$. Define
$$
 E_{bc}(A,P)=\#\{(B-m)\cdot n=(C-m)\cdot n=0,\
                                      S\cdot Jn>0\}.         \tag{1}
$$
At roots the sign is that of $S_y$. A tie is a genuine
rhombus, impossible. A fixed input on an individual wall
can move freely in its band. On an **aggregate** use the
extra abscissa equation for the input. This also works
on an individual wall, where abscissa and signed radial
level agree up to vanishing errors and their degrees
are odd. Unrestricted degree is the product of the
crossing parities of the variable slots. All conclusions
are invariant under motions with these margins, by
the horizontal model $2x_B=2x_C=x_A+x_P$.
In particular, to exchange comparable labels one may
interpolate their scalar equations when after choosing
signs they are increasing affine functions of the same
free coordinate in this model, with a common root.
Use fixed slack boxes throughout. We will also use (1)
with a left input moving on a genuine path of arbitrarily
small scaled radius, in any direction, as long as the
midpoint stays in the horizontal band.

### Reciprocity, including even crossing counts

For this comparison assume a common horizontal window
about $x=t$ with radius greater than a fixed $L>0$.
Use lower portions $a,b$ and upper portions $p,c$ in
that window. In **physical units** all lower positions
have heights $\le h+\epsilon$, all upper positions heights
$\ge h-\epsilon$, and every lower-upper pair has distance
$\ge\rho$, with
$$
                     M=o(\rho^2),\qquad T\epsilon=o(\rho^2).
$$
Prescribe the two inputs at $t-L/2,t+L/2$ in the indicated
order, using scaled units again. Then
$$
              E_{bc}(a,p)+E_{ap}(c,b)=n_a n_b n_c n_p .
                                                               \tag{2}
$$

Indeed let $u=x_P-x_A$, $v=x_B-x_C$. Impose
$x_A+x_P=2t$, $u=L$ for the input labels. In (1)
keep $(B-C)\cdot(P-A)=0$ and interpolate the other
equation $S\cdot n=0$ to $S_x=0$, using $S_y>0$.
A sign tie still forces $S=0$. Now both abscissa sums
are $2t$ and
$$
        uv=(y_P-y_A)(y_C-y_B).
$$
Use the branch $u+v>0$ and change $u=L$ to $u-v=L$
by linear interpolation, then run $u-v$ from $L$ to
$-L$. All roots remain inside the window since the
product is $o(1)$, so $|u|,|v|\le L+o(1)$. There is
no exit at $u+v=0$. In physical units a nonpositive
product gives one height gap of magnitude at most
$2\epsilon$, and at that face both horizontal gaps
are $O(\sqrt{T\epsilon})=o(\rho)$. This contradicts
separation. A tie $S_y=0$ still gives forbidden area.
At the other end reverse the interpolation to $v=L$
and restore the bisectors with inputs $C,B$ and middles
$A,P$. The same selected sign now becomes the complement
since $S$ reverses. The unrestricted degree proves (2).

### Individual walls

Order walls from bottom to top at equal radii. Each input
in (1) is weakly increasing in this order and each middle
slot weakly decreasing, for individual walls crossing the
bands, with separation of each tested middle pair.
Only the wall being compared needs both its choices in the
same chart. Reflection in a vertical line with interchange
of the inputs preserves the convention. For an ordered
middle pair, restricting to $(C-B)\cdot Jn>0$ leaves the
answer unchanged.

Here and below the **side** of a passage at a point off it
is read by parity of a path up or down to the edge of the
chart, avoiding the passage ends. The upward parity is
one for a position below an individual wall, the downward
parity one above it. This follows by deforming to the radial
chart. The same definition works for a passage of odd
crossing parity, since the two parities are complementary
by closing outside the chart. At a root of the $B$ equation
one may first count in $C$ upward along the bisector to
$Z=A+P-B$. This gives precisely the indicator that $Z$ is
above $c$ in this sense.

For the right input comparison fix $A$, add the $P$ label
and change it to $|B-A|=D$ near $D=(p-a)/2$. Replace
$(B-C)\cdot n=0,\ S\cdot n=0$ by
$$
 (B-C)\cdot(B+C-2A)=0,\qquad S_x=0 .
$$
Interpolate the first normal from $n$ to
$(B+C-2A)/|P-A|$, the second to the horizontal.
A tie $S_y=0$ still forces $S=0$, reducing the first
normal back to $n$. The middle order cannot change since
the first normal has positive horizontal component.
In the horizontal model both equations continue to impose
the two bisectors. This gives the independent targets
$|B-A|=|C-A|=D$, with the indicator that $B+C-A$
is below the $P$ wall. Trim both middle paths on their
outward way at the first visit to a slightly larger
distance, keeping all initial roots by fixed slack.
Increase $D$ to that distance from below. Both contacts
converge to their unique trimmed ends, and the unrestricted
degree there is one. Thus **one** translated point tests
all $P$ choices. The two first hits are in the indicated
order, since disjoint paths from a common smaller radial
level inside the circle to first hits of its right branch
preserve order. Indeed use the quadrilateral between the
two arcs cut off by fixed height edges that the paths miss.
This proves monotonicity and the order restriction.
One can likewise trim at last visits to a slightly smaller
distance, approaching it from above. Reflect to compare
the left input.

For the middle comparison fix $B$ at its nominal middle
level and use $|A-B|=|P-B|=D$ with $A,P$ on their
specified branches, retaining the side test against $c$.
This is the same degree. In addition to the equal-distance
equation first replace the $P$ label by the $B$ label,
then the $A$ label by $D$, as allowed after (1).
Take first outward visits for $A,P$ at a slightly larger
distance as before. Then the one translated position
$A+P-B$ tests both choices of $c$, proving the claim.
This calculation is symmetric in $B,C$.

For a pair $F,G$ of T6 with $F$ lower, the values are
$$
            E_{FG}(F,G)=0,\qquad E_{FG}(G,F)=1.              \tag{3}
$$
Use (3) of T6 with the $F$ input on the left and right
respectively. The $G$ side test there is exactly the
$C$ crossing test above. It suffices to use a short fixed
positive interval about any regular level, then continue
the inputs with positive gap throughout the band.

**Approaching inputs at a fixed physical stage.** If
two centers of one input tend to the same position as
the original index increases, they cannot change the
answer simultaneously against two separated choices of
the opposite input wall. Require fixed positive physical
separation on the tested compact bands of those two
choices and also of the two middle walls. The centers
may be anywhere near the core for a remote horizontal
test, and have nonzero limiting radius.

Indeed use the two translated points for the same distance
from the centers. On each middle wall their first-visit
radii approach each other for generic distances, by
squeezing between visits for distances perturbed by the
center discrepancy. The visit radii are monotone functions
of distance so after extraction their limits have only
countably many discontinuities. This works also for last
visits. At a common limiting radius two distinct positions
could only be symmetric about the center's ray or its
opposite. If the ray is in the narrow middle sector use
last visits. Between the two visits a position on that
ray has strictly smaller distance, impossible after the
earlier last visit. For the opposite ray use first visits,
since the intervening distance is strictly larger. Choose
the type in advance by the half-plane of the center.
The two translated points therefore approach each other.
A segment between them cannot meet both separated input
walls, as required for a change at both.

### First hits on through passages

Let $X,Y$ be genuine passages confined to $y=o(1)$ in
scaled units, from near $-H$ to near $H$ in abscissa.
Take $H$ much larger than the fixed labels used below.
Assume every fixed negative abscissa band is visited
before every fixed positive one, and the separation
conditions of (2) throughout for $X$ below $Y$. Thus
on any nearly vertical line or branch of a circle with
bounded tilt their positions are strictly ordered.
Use $B\in X,C\in Y$, including every visit.

For opposite input abscissas an aggregate label on either
passage may be represented by a single first hit, going
from the central part towards that label. For example at
$a<0$ use the first $x=a$ going left from a central position
between the groups. Cut at the first $x=a-\delta$.
The tail contributes zero by moving its label to a small
positive value short of the other input, absent on that
tail. For generic $a$ as $\delta\downarrow0$ all retained
roots approach the first hit and have odd parity. Here
generic excludes the countably many values of local extrema
at the fixed index. This same convention applies to
distances below.

**Right center.** Hold $P$ near $p>0$. Take $a<p$,
$m=(p+a)/2>0$, $D=(p-a)/2$ generic. For $A$ use either
aggregate or, when $a<0$, a negative wall available
through $4p+4$. Let $B_0,C_0$ be the first hits of
distance $D$ from $P$ coming from the left ends on
$X,Y$ respectively. Then
$$
   E_{XY}(A,P)=
   \#\{ A:\ |A-C_0|=D,\quad y_A>y_{A_*}\},\qquad
                  A_*=B_0+C_0-P .                         \tag{4}
$$
Use the left circle branch near $a$. This is the side
indicator that $A_*$ is below the $A$ passage.

To prove this replace the $A$ target by $|P-C|=D$
using (1). On the bisectors the sign is equivalent to
$|P-B|>|P-C|$ by the order of $B,C$. Cut $X,Y$ at
the first distance $D-\delta$ from the left. Discard
the $C$ tail and then the $B$ tail with retained $C$.
Each contributes zero by increasing the distance target
to $p+1$. Neither cut end can contribute by the target
and inequality. At the end the midpoint abscissa tends
to $-1$, absent on either tail. The $A$ label stays near
$p-2D$ for the moving distance $D$, within its available
range.

Now let $\delta\downarrow0$. The $C$ roots approach
$C_0$ with odd parity and the $X$ cut tends to $B_0$.
At $|A-C_0|=D$ count all $B$ bisector crossings before
$B_0$. They are selected since their distance is greater
than $D$. An incidence at $B_0$ would give two different
points on the same circle and bisector, forcing a genuine
rhombus. Thus the strict end and sign exclusions persist
for small $\delta$ by compactness and one can compose
the scalar degrees. The crossing parity in $B$ is the
indicator
$$
        (B_0-C_0)\cdot(P-A)=(B_0-C_0)\cdot(A_*-A)>0 .
$$
Here $A_*,A$ lie on the same nearly vertical branch and
so do $B_0,C_0$, with $B_0$ lower. This proves (4).

It follows that opposite-input matrices with choices
$X,Y$ and any long individual walls between them in radial
order are nondecreasing in either input. Use (4) with
the middle point on the right to compare left choices
and reflect in a vertical line to compare right choices.
The fixed opposite input can be taken at a single first
hit as above. The indicator on $X$ is at most that on
$Y$, by tracing a vertical line through the point and
using strict order. Individual walls are compared by
the radial chart. At a position above such a wall a
path upward in the chart avoids $X$, while below the
wall a path downward avoids $Y$. These arguments do
not require a single crossing on either passage.

**Left center.** Fix an actual $A$ near abscissa
$a\ge0$ on either passage. Suppose its prefix coming
from the negative end stays in $x\le a+1$. Use an
individual genuine $P$ wall with positive labels up to
$a+22$, and take $8<D<10$ generic. Take $B_0,C_0$
at first distance $D$ from $A$ on the **right** branch,
on $X,Y$ coming from the central part toward the right.
Then with $P$ near $a+2D$,
$$
 E_{XY}(A,P)=
     \#\{ P:\ |P-B_0|=D,\quad y_P>y_{P_*}\},\qquad
                      P_*=B_0+C_0-A .                     \tag{5}
$$
In particular $P_*$ is compared to the actual wall in
its radial chart. Here we use $0\le a\le4$, $H>100$.

For detail cut both middle paths at first distance
$D+\delta$ on the right branch. First take $P$ near
$a+D$. The cuts are well to the right of the bisector.
Discarded tails contribute zero, separately as above.
Indeed move $A$ back along its prefix until $x=-40$.
The bisectors stay to the left of both cuts with slack,
and the final negative midpoint cannot occur on either
tail. Now change the $P$ target to $|A-B|=D/2$ and
increase it to $D$. The horizontal model has
$x_P=a+2|A-B|$. The sign is equivalent to
$|A-B|>|A-C|$, so neither cut can contribute.
As $\delta\downarrow0$ the retained $B$ roots approach
$B_0$ with odd parity. Every earlier $C$ incidence on
the right branch is selected and a final one at $C_0$
is forbidden. The parity indicator
$$
      (C_0-B_0)\cdot(P-A)=(C_0-B_0)\cdot(P-P_*)>0
$$
gives (5), as for (4).

### An integral for the first visits

Return to physical units. In (4) or (5) compare centers
$Z^-,Z^+$ with $d=y_{Z^+}-y_{Z^-}>0$,
$|x_{Z^+}-x_{Z^-}|\le\epsilon d$ and all heights
bounded by $\epsilon T$, $\epsilon\to0$. Write
$b^\pm(D)$ for the two first-hit heights on $X$,
and similarly $c^\pm$ on $Y$. Use physical distances
$D$ in a fixed interval $I$ of multiples of $T$ within
the permitted range with slack. Write $\sigma=-1$ for
(4), $+1$ for (5). For either $v=b,c$,
$$
        \frac{\sigma}{|I|}\int_I(v^+-v^-)\,dD
                                \le O(\epsilon^2)d .         \tag{6}
$$

Indeed use coordinates $(u,y)$ with $u=\sigma|Q-Z^-|$
on the chosen branch, increasing to the right. The other
coordinate $\Phi=\sigma|Q-Z^+|$ satisfies
$$
   |\Phi-u|\le C\epsilon d,\quad
   |\Phi_u-1|\le C\epsilon d/T,\quad
                       -\sigma\Phi_y>0 .
$$
The two horizontal radial cosines in absolute value differ
by $O(\epsilon d/T)$. For the last sign differentiate the
difference of squared distances at fixed $u$, using
$d+(x_{Z^+}-x_{Z^-})(x_Q)_y>0$.
For (4) the mapping $(u,y)\mapsto(\Phi,y)$ sends the
subgraph of $v^-$ into the subgraph of $v^+$, up to
edge strips of width $O(\epsilon d)$. Indeed if
$y<v^-(-u)$ then at the first hit of $u$ the new
coordinate is already greater than $\Phi(u,y)$. At
its earlier first hit of that value the old coordinate
is at most $u$, so the height must be at least $y$ by
the two monotonicities. The hits lie in the chart with
slack by horizontal localization. For (5) use the
epigraph by the reversed sign of $\Phi_y$. The first
heights are measurable since the first times are
monotone. Integrating in the rectangle by the Jacobian
bound proves (6).

We will use also this fixed-stage consequence. If $T$
is large and fixed, $d\to0$ and for one of $v=b,c$
the two integrals of height differ by $o(1)$, then
for every continuous function on the fixed rectangle
$$
      \int_I \big(k(D,v^+(D))-k(D,v^-(D))\big)\,dD\to0 .
                                                               \tag{7}
$$
The graph regions above have areas differing by $o(1)$,
so by inclusion up to edge strips, displacement tending
to zero and Jacobian tending to one, their integrals
of any continuous test function differ by $o(1)$. Apply
this to $\partial_y k$, then use uniform approximation.

<a id="t8"></a>

## T8. The physical lines of a petal

For each unpinched member of the original limiting family
there is a fixed positively oriented frame with origin
the disk center and constants $-1\le l\le u\le1$ such that
$$
      F\subset\{y\le l\},\qquad G\subset\{y\ge u\}.
$$
At infinity the whole lower wall approaches $x\ge0,y=l$
in distance and the upper wall approaches $x\ge0,y=u$.

There is also a uniform assertion for **distinct** open
members. If $R_j\to\infty$ are regular radii before their
respective first contacts, the physical angular lengths
of their openings at $R_j$ tend to zero.

### The two tests and averaging

In the first setting work on arbitrarily large compact
bands with both walls separated. In the second use compact
bands through $R_j$, still slightly before first contact.
Realize them at actual indices so late that all errors
can be taken arbitrarily small in physical units.
Scan from radius two with $h\downarrow0$ so small relative
to those separations that the cut lies beyond the tested
range and take $M=o(h^2)$. Thus T6 applies on every
diverging scale in that range, up to the last label even
if the cut and that label are asymptotic. For inputs
$s<t$ at positive fixed multiples of a large scale,
T7 (3) gives the signs
$$
             E_{FG}(F(s),G(t))=0,\qquad
             E_{FG}(G(s),F(t))=1 .                           \tag{1}
$$
Only the middle contacts must stay on an inner band, so
the right input can reach the last label. We may move
the left input down its wall to any bounded earlier
position by the horizontal approximation down to any small
fixed multiple, then by small norm.

Here are two averaging details. In a band of radii
comparable with $R$ use a frame following the ray, with
$y=\lambda+O(w)$, $|\lambda|+w=o(R)$, $w\ge1$.
Label by $s=\sqrt{r^2-\lambda^2}/R$ so that
$x=Rs+O((|\lambda|+w)w/R)=Rs+o(w)$. Write $f,g$
for the bounded heights $(y-\lambda)/w$, in that order.
On windows of label width $o(w/R)$ their oscillations
are $o(1)$ outside sets of measure tending to zero.
Otherwise partition $Rs$ into intervals of length $w$,
translate one with a positive bad proportion to the
origin along with the reference height, and rescale by
$w$. Bad labels supply vertical intervals of a fixed
length within horizontal error $o(1)$ by continuity.
By finite subdivision one fixed subinterval works for
a positive proportion. A Hausdorff limit of these
rescaled label sets has positive measure, so its product
with the subinterval gives positive area in a local
collapse limit, contrary to L Part 6, uniform holes.

For positive labels with fixed gap the bisector roots
have middle labels $(s+t)/2+o(w/R)$ uniformly, by the
same abscissa estimate and bisector slope. At good middle
labels a zero sign in (1) implies the two input heights
sum to at most the nominal middle sum plus $o(1)$,
and a one the reverse inequality, by unrestricted oddness.
If $g-f\to0$ in measure on an interval, (1) therefore gives
$$
       z(s)+z(t)-2z((s+t)/2)\to0,\qquad z=(f+g)/2,
$$
in $L^1$ on the square, first omitting a neighborhood
of the diagonal and then using boundedness. Along a
subsequence $z$ converges in measure to an affine function.
Indeed take uniformly convergent primitives by boundedness.
Averaging the relation in $t$ expresses $z(s)$ to $L^1$
error tending to zero by integrals with continuously
varying endpoints. The resulting continuous limit obeys
the midpoint identity everywhere. This argument may use
compact inner intervals and diagonal extraction.

### A bounded width

Let $W(R)$ minimize the maximum distance of the two
limiting walls on $[R,4R]$ to a line. Use dyadic progressions
with regular endpoint levels. In the second setting let the
last term be $R_j/4$ and start in a bounded range, varying
$R_j$ slightly if needed to make every endpoint regular.
This retains any proposed nonvanishing opening at the
original regular label to arbitrary absolute accuracy.

By T6, $W(R)=o(R)$ as $R$ diverges. If unbounded, take
records $w=W(R)\to\infty$ dominating all previous terms
of their progression. Orient the frame parallel to a
minimizing line $y=\lambda$, positive along the ray.
Then $\lambda=o(R)$ and $y=\lambda+O(w)$ throughout
$[R/16,4R]$. Indeed two neighboring minimizing lines
are within $O(w)$ on an overlap of length comparable to
$R$, so their angles differ by $O(w/R)$, and one needs
just four previous steps. Take the actual approximations
so the initial minimum is at least $w/2$.

Use in (1) the two unit starts with physical ordinates
$h_1,h_2$. At right label $1/4<t<4$ both nominal
middle labels are
$$
                \xi(t)=t/2-\lambda^2/(2R^2t)
$$
to error $o(w/R)$. This is the bisector abscissa at
height $\lambda$ divided by $R$, omitting the bounded
initial input and the high ordinate errors. They cost
$O(1+(|\lambda|+w)w/R)=o(w)$ in abscissa.
Since $\xi'\to1/2$, outside exceptional sets of
vanishing measure
$$
 \begin{aligned}
  (h_1-\lambda)/w+g(t)&\le (f+g)(\xi(t))+o(1),\\
  (h_2-\lambda)/w+f(t)&\ge (f+g)(\xi(t))-o(1).
 \end{aligned}
$$
Thus $g-f\to0$ in measure and both converge along
a subsequence to one affine function $z_0$ by the
preceding argument. For **any** right label $t$
corresponding to $[R,4R]$ choose $s\in[1/3,1/2]$
good for the approximations at $s,(s+t)/2$ and the
windows there. This is possible uniformly by the
vanishing exceptional measures. The two signs give
$g(t)\le z_0(t)+o(1)$, $f(t)\ge z_0(t)-o(1)$.
Thus both walls on the whole band are within $o(w)$
of $y=\lambda+wz_0(x/R)$, a contradiction.

Now $W$ is bounded. The offsets are bounded too. The
unit inputs with right labels near $3R$ in physical
radius give $h_1+\lambda\le2\lambda+O(1)$ and
$h_2+\lambda\ge2\lambda-O(1)$ by (1). Successive
angle errors are $O(1/R)$ on overlaps and sum toward
larger scales. In the first setting use the resulting
limiting frame and in the second the last minimizing
direction. All heights are bounded in physical units
on the tested ranges, uniformly by the sequence argument.
All orientations agree on neighboring diverging bands
by the ray assertion.

### Identifying the limits

Use the resulting frames, $w=1,\lambda=0$, so $f,g$
are now physical ordinates. For two bounded initial
inputs approaching $(a,h_1)$ on $F$ and $(b,h_2)$ on $G$
and $t$ on a compact inner interval $I$ of positive labels,
the bisector abscissas are $Rt/2+a/2+o(1)$ and
$Rt/2+b/2+o(1)$. Thus (1) gives in measure
$$
 \begin{aligned}
 h_1+g(t)&\le(f+g)(t/2+a/(2R))+o(1),\\
 h_2+f(t)&\ge(f+g)(t/2+b/(2R))-o(1).
 \end{aligned}
$$
Integrate. Translation changes the bounded integrals by
$O(1/R)$, so
$$
             \limsup |I|^{-1}\int_I(g-f)\le h_2-h_1 .
                                                               \tag{2}
$$

For the unpinched member set $l=\sup_F y$, $u=\inf_G y$
on the entire limiting graphs. Taking bounded inputs
successively approaching these extrema in (2) gives
$u\ge l$. Since $f\le l+o(1)$, $g\ge u-o(1)$, we get
$f\to l$, $g\to u$ in measure. For every right label
in $[1,2]$ take a good earlier $s\in[1/3,1/2]$ as above.
The signs give $g(t)\le u+o(1)$ and $f(t)\ge l-o(1)$
uniformly. This proves the full assertion on dyadic bands
by compact approximation. The unit starts give $l\ge-1$
and $u\le1$.

For distinct members take $R=R_j$ and use the starts as
inputs. Their limiting heights agree since the disjoint
base intervals have lengths tending to zero. Thus $g-f$
tends to zero in measure on compact inner intervals of
$(0,1)$ and the same affine argument applies there.
A good earlier $s$ now gives $g(1)-f(1)\to0$ even
at the last label, hence vanishing physical chord and
angular length. The lift difference is small by T3 on
inner levels and continuity in the ray chart through
the last label. This proves both assertions.
