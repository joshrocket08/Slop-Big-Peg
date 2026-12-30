# Weak rhombic big peg via isolated arcs and exceptional fixed vertices

[Weak rhombic Big Peg](../README.md) · Compact limits · Research draft

Let $\Gamma_i$ be Jordan curves enclosing a fixed open disk
and converging in Hausdorff distance to a compact set $K$.
An ordered rhombus $A,B,P,C$ has opposite pairs $A,P$ and $B,C$.
Call $a\in K$ **good** if every compact connected family of
such rhombi in $K$ with $A=a$ and strictly positive oriented area
is a singleton. Equivalently one can fix any one slot and use
either orientation. Write $M$ for the supremum of the areas of
rhombi with vertices on the curve, in arbitrary order.

**Theorem 1.** Each of the following hypotheses implies
$$
                       \liminf_i M(\Gamma_i)>0 .
$$

1. The set of positions in $K$ that are not good is totally
   disconnected. It need not be closed.
2. $K$ has no straight interval and does not contain a
   two-parameter family on four free open arcs of complementary
   rectangular hyperbolas. In particular it suffices that $K$
   contain no straight interval and no rectangular hyperbola arc.

An arc is **free** if near each interior position the only
points of $K$ are on the arc. The family in 2 has opposite
pairs on
$$
         2xy=q\quad(A,P),\qquad x^2-y^2=p\quad(B,C)
$$
in one translated orthonormal frame with $pq\ne0$.
The midpoint runs over an open disk with both opposite
pairs given by local inverses of their midpoint maps.
There is no length hypothesis and no bound on the number
of branches, complementary components or repeated visits
of the original curves. In 1 one may allow an arbitrary
countable union of compact totally disconnected exceptional
sets, even dense in $K$.

**Theorem 2.** In any compact Hausdorff limit of a collapse
$M(\Gamma_i)\to0$, every nonstraight Hausdorff limit of
passages along the curves contains a free Lipschitz graph arc.
Here and in the local arguments a passage is a contiguous
subpath. The corresponding limiting images are called
**traces**. In particular a nonstraight limit cannot consist
entirely of branching points or accumulations of other strands.

No enclosed disk is required for Theorem 2. Part V also gives a
consequence for arbitrary compact connected sets, including
unbounded local limits. Every nonempty relatively open part
of such a nontrivial limiting set contains a Lipschitz graph arc.

## Guide to the proofs

We use four ingredients from the other notes.

* The separated subarc and empty interior theorems of
  [the limits note](limits.md).
* The two-chart theorem of [Continuation, §6](continuation.md#charts),
  which uses only degree and first exits.
* The odd cyclic degree of [the network proof](networks.md),
  Part III §4.
* The local rigidity and equivariant degree arguments of
  [the branching proof](branching.md), Part II,
  Part VI §7 and the appendix to Part VII. We apply rigidity
  only to four individual rectifiable arcs.

Theorem 2 uses Parts I–II for line barriers and finite
approximations of simple arcs, then Parts V–VII. It is
independent of Parts III–IV. Part V §8 integrates second
differences over the chord half-width. At an extremum of this
integral, uniqueness of a direction forces the extremal value
to be constant as the center moves. Two such extrema give
regularity of the graph, and a third gives a convex arc.
Part VI obtains free arcs unless straight traces intervene.
Part VII gives the same final three-level test for genuine
passages and for arbitrary connected sets with the stated
crossing properties.

For Theorem 1 use Theorem 2 to cut long passages at finitely
many free arcs. Part III explains which positions on these
arcs can be used, even when there are exceptional families
at many other positions. Part IV obtains two reflected
passages from a sign obstruction. Cutting them on the same
level gives a local comparison in which a nonzero translation
would send one compact set into itself.

Suppose for contradiction in Theorem 1 that after restriction
to a subsequence $M(\Gamma_i)\to0$. For Theorem 2 start
directly with such a collapse. In both cases use polygonal
approximations with uniform errors and increases of $M$ tending
to zero by compactness at each index. Retain a fixed slightly
smaller disk when one is assumed. We still write $\Gamma_i$
for the polygons. Take a Hausdorff limit of their compact
families of subpath images. Its members are traces realized
along this whole subsequence. The trace family is compact.
Limits of subpaths on further subsequences are also traces.
In Theorem 2 first restrict to the sequence defining the given
trace. A straight interval that is a trace supplies all its
closed subintervals as traces, by trimming the actual paths
and taking limits.

## I. Line barriers

### 1. Finitely many parallel lines at a fixed length

**Claim.** In a bounded limiting set, for every fixed $d>0$ only
finitely many different horizontal lines support horizontal traces
of length at least $d$. Even a sequence of heights tending extremely
fast to an isolated accumulation value is excluded.

**Local assertion.** Suppose the segment $[-1,1]\times\{t\}$ is a
trace for $t=0$ and for each of a sequence $t_i>0$ tending to zero.
For every $i$ with $t_i<10^{-4}$, a trace in $|x|\le1.3$ that meets
height $t_i$ must be contained in that height.

#### Producing one new horizontal segment

Say that $v$ is available to radius $a$ if $[-a,a]\times\{v\}$ is a
trace. Suppose actual paths in $|x|\le1.31$ pass from one end to the
other of an open interval $J$ of heights in the limit. The paths may
occur on a further subsequence. A point strictly inside $J$ is
strictly between their limiting extreme heights.

For $0.8\le a\le1$ let $u,v,p$ be available to radius $a$, with $u\ne v$. Put
$$
 q=u+v-p,\qquad D=\max(u,v,p)-\min(u,v,p).
$$
If $q\in J$ and $0<D<.01$, then $q$ is available to radius $s=a-5D$.

To see this choose $P$ on a true passage at $(a,p)+o(1)$. Vary $B,C$
on true passages along the two segments at heights $u,v$,
respectively. For $A$ on a true path crossing a small fixed interval
$[q-\epsilon,q+\epsilon]$, $\epsilon<D$, inside $[-1.31,s]$ in
abscissa, use the three tests
$$
 y_A+y_P=y_B+y_C,\qquad
 x_B+x_C=x_A+x_P,\qquad
 x_B-x_C=-\frac{(y_A-y_P)(y_B-y_C)}{x_A-x_P}.
$$
They have a common zero. Indeed the last two equations prescribe
$x_B,x_C$ to be the midpoint plus corrections of size at most
$.31D+o(1)$, since $|y_A-y_P|\le 3D+o(1)$. The midpoint is at most
$a-2.5D+o(1)$ and at least $(a-1.31)/2+o(1)$. Both targets stay
strictly inside $[-a,a]$. The three pairs of endpoint signs give a
zero by degree, and its area is bounded below since the two
diagonals have lengths at least $5D-o(1)$ and $|u-v|-o(1)$. This
contradiction excludes such a crossing. Reflection gives the same
exclusion in $[-s,1.31]$.

A portion of the original path crossing this interval of heights and
staying in it must therefore visit both sides of $[-s,s]$. Take
$\epsilon$ to zero slowly and trim at the two walls. This proves the
assertion.

#### Generating a mesh with controlled loss of width

Suppose the local assertion fails. For $t=t_i<10^{-4}$ the limiting
trace has a point at $t$ and a point strictly to one side. Thus for
some $\sigma=\pm1$ and some $0<\eta<10^{-4}$ the true approximating
paths cross in the above sense the open interval with endpoints $t$
and $t+\sigma\eta$. Take $\delta=t_j\to0$ with
$0<\delta<\min(t/10,\eta/10)$.

The heights $t,t+\sigma\delta,t+2\sigma\delta$ are all available to
radius $1-20t$. In fact in two successive applications of the
construction use $u=t$, then $u=t+\sigma\delta$, with
$(v,p)=(\delta,0)$ if $\sigma=1$ and $(v,p)=(0,\delta)$ otherwise.
Each loss is at most $10t$.

If the heights $t+\sigma k\delta$, $0\le k\le n$, are available to
radius $a$ for $n\ge2$, those with $n<k\le2n-1$ and $k\delta<\eta$
are available to radius $a-5n\delta$. Use indices $n,k-n,0$ for
$u,v,p$ respectively. The first two are different. Iterate with
$n=2,3,5,9,\ldots$ up to the first step reaching $\eta/2$. All
intermediate indices remain strictly below the endpoint. The sum of
the $n\delta$ before that last enlargement, including its starting
width in height, is less than $3\eta$ since $n$ grows by a factor at
least $3/2$. This leaves radius greater than $.9$ throughout.

As $\delta\to0$ these meshes become dense in a nontrivial interval.
The local Hausdorff limit of the curves contains the product of that
interval with $[-.9,.9]$, contrary to the empty interior theorem.
This proves the local assertion.

#### Extending

Suppose a bounded limit has infinitely many distinct horizontal
lines carrying traces of length at least $d$. By restricting to a
common interval and a convergent sequence of heights, take the
supremum $W>0$ of lengths of intervals offered on infinitely many
distinct lines. It is finite by boundedness. Normalize an interval
of length greater than $.99W$ to $[-1,1]$, translate its limiting
height to zero and reflect so a sequence of distinct heights
approaches zero from above. The limiting segment is available by
closure.

Start on a true crossing tending to $[-.95,.95]\times\{t_i\}$ for
any sufficiently large fixed $i$. Follow the curve until it first
hits a wall $x=\pm1.3$ or its height differs from $t_i$ by a small
fixed amount less than $t_i/2$. Such an event exists since zero is
available. A subsequential limit using the initial crossing too is a
trace in the local assertion. Hence the event is a wall hit and the
whole trace is horizontal. It has length at least $2.25$. For
infinitely many $i$ the same wall is reached, giving a common
interval of length at least $2.25$, contrary to the choice of $W$.
This proves the claim.

### 2. No passage to the opposite side

We say that a nontrivial horizontal interval is approached
from above if there are traces traversing its full extent
strictly above the axis with heights tending uniformly to zero.
We call the interval positive in this case, negative for
approach from below. We also use rotated coordinates.

Suppose that $[-1,1]\times\{0\}$ is approached by a sequence of
traces traversing $[-1,1]$, lying strictly above the horizontal
axis, with maximum heights tending to zero. In particular the
reference segment is itself a trace, by closure.

**Lemma.** For any $b<2$ no trace in $|x|\le b$ contains
both a point of the axis and a point of strictly negative height.
In particular there cannot be actual paths in this strip from
height tending to zero to a fixed negative level.

The last statement follows by trimming in the vertical coordinate
before taking a subsequential limit. We first prove the theorem.

Choose $0<d<1/4$ with $b+2d<2$. Suppose a trace $N$ in
$|x|\le b$ meets the axis and has minimum height $-h<0$.
Take a sufficiently low one of the positive traces and trim it
to $[-d,d]$ by trimming its realizing paths and taking a limit.
Call this trace $T$. Its heights are in
$$
               [u,v]\subset (0,\min(h,d/100)).
$$
Use the actual minimum and maximum of its heights for $u,v$.
We may assume that on each of the two extreme horizontal
subintervals of width $d/4$ a further trimmed passage is
nonhorizontal. Indeed §1 excludes
horizontal traces of width $d/4$ at all sufficiently small
strictly positive heights. Thus $u<v$.

#### A reflection identity

For every $u<t<v$ we claim
$$
             \{x:(x,t)\in T\}=\{x:(x,-t)\in N\}.            \tag{1}
$$
In fact take a fixed $A=(a,t)\in T$ and suppose $(a,-t)$
is missing from $N$. The actual paths realizing $N$ have a
passage across a sufficiently small fixed interval about $-t$
where $|x_P-a|$ is bounded below. Here $P$ is the varying point
on that passage. Work with an actual point tending to $A$.
For $C$ use a traversal tending to the reference segment and
for $B$ a traversal tending to another positive trace so low
that the following three equations have opposite face signs
in the three path parameters. The equations are
$$
 \begin{split}
 y_A+y_P &= y_B+y_C,\\
 x_B &=\tfrac12(x_A+x_P)-\tfrac12 R,\qquad
 x_C=\tfrac12(x_A+x_P)+\tfrac12 R,\\
 R&=\frac{(y_A-y_P)(y_B-y_C)}{x_A-x_P}.
 \end{split}                                                \tag{2}
$$
Indeed first make the height range of $B$ much smaller than
the height interval used for $P$. Its maximum can also be taken
small enough that $R$ is smaller than the horizontal slack,
since $|x_A+x_P|\le b+d+o(1)$ and the denominator is bounded
away from zero. The $C$ errors tend to zero. One can trim
both horizontal traversals to slightly shorter interior walls
to have strict opposite signs. This is a product degree of
three crossings. A zero gives a common midpoint and perpendicular
diagonals. Their lengths have fixed positive lower bounds, by
the denominator and the strictly positive minimum height on
the chosen compact trace for $B$. This contradicts collapse.

The reverse inclusion follows in exactly the same way with
$P$ fixed at height $-t$ and the $A$ passage crossing through
$t$ inside $T$. This proves (1). No monotonicity or differentiability
of any of the four passages is involved.

#### A one-sided maximum

There are points of $T$ at two distinct levels $u<t_1<t_2<v$
with abscissas differing by more than $d$. Indeed choose interior
levels on the two nonhorizontal extreme passages, taking the levels
distinct. Reflect the horizontal coordinate if necessary so that
the point at $t_2$ is farther right.

In fact every point of $T$ at $t_1$ is in the left extreme
window. Apply the reverse inclusion of (1) at that level with
the left extreme passage in place of $T$. It strictly crosses
$t_1$, so all points of $N$ at $-t_1$ reflect into the window.
Now apply (1) for the full $T$. Since $t_2-t_1<d/100$, the
chosen point at $t_2$ has larger $x-y$ than every point at
$t_1$.

On $T\cap\{t_1\le y\le t_2\}$ maximize $x-y$, obtaining
$A_0=(a,w)$ with $w>t_1$. By (1), every point
$(p,-t)$ of $N$ with $t_1\le t\le w$ satisfies
$$
                            a-p\ge w-t .                     \tag{3}
$$
Take another positive trace traversing $[-1,1]$ with minimum
and maximum heights $\alpha,\beta$, where
$0<\alpha\le\beta<(w-t_1)/4$. Use this trace for $B$, the
reference segment for $C$ and an actual point tending to $A_0$
for $A$. For $P$ use actual paths in the realization of $N$
trimmed to
$$
                       w-2\beta\le -y_P\le w-\alpha/2.
$$
In (2) replace $R$ by
$$
               R'=\frac{(y_A-y_P)(y_A+y_P-2y_C)}{x_A-x_P}.
$$
This does not change the common zeros. The denominator is now
at least $w+y_P-o(1)\ge\alpha/2-o(1)$ uniformly, by (3)
and compactness. Moreover $|R'|\le 2v+o(1)$, since the
second numerator factor is $w+y_P+o(1)$. The modification makes
the bound independent of the ratio $\beta/\alpha$. Both $A$
and $P$ have abscissas in $[-d,d]$ up to vanishing errors by
(1). Thus both horizontal targets are well inside the traversals.
The vertical equation has strict opposite signs at the chosen
$P$ ends. We obtain the same three-face degree contradiction with
both diagonals bounded below. This proves the theorem.

### 3. Missing levels on the approaching side

Under the same assumptions, no continuous path in $K$ can leave
a point of $(-3,3)\times\{0\}$ immediately into the upper half-plane.
To include paths in $K$ which need not be traces, we first record
a consequence of the lower horizontal trace alone.

Let $|x_0|<3$ and choose $a\in(-1,1)$ with $a\ne x_0$ and
$|2a-x_0|<1$. Choose disjoint small closed neighborhoods $I,J$
of $a,x_0$ such that these strict comparisons hold throughout.
If an actual passage with abscissas in $I$ strictly crosses
a fixed sufficiently small positive level $z$ in the limit,
then $K$ has no point in $J$ at that level.

Indeed hold $B$ at such a point, in the sense of an actual
point tending to it. Let $A$ vary on that passage through a
sufficiently small interval about $z$, using $C,P$ on the
horizontal trace. Prescribe
$$
 \begin{split}
 y_A+y_P&=y_B+y_C,\\
 x_P&=x_B+\operatorname{sgn}(a-x_0)
       \sqrt{(x_A-x_B)^2+(y_A-y_B)^2-(y_A-y_C)^2},\\
 x_C&=x_A+x_P-x_B .
 \end{split}                                                \tag{4}
$$
The radical is positive, and the last two targets are uniformly
close to $x_A,2x_A-x_B$ for small $z$ and small enough chosen
interval, with errors tending to zero as $z$ decreases. The
three crossing signs give a positive rhombus by midpoint and
side equality, with diagonal lengths bounded below for fixed
$z$. This is impossible.

Now each sufficiently low positive trace has, over a smaller
subinterval of $I$, a nonhorizontal trimmed passage by the
parallel rows assertion. Take any intermediate level. This
gives positive levels $z\to0$ missed by $K$ over $J$. A
continuous path starting at $(x_0,0)$ and immediately above
the line would have to cross all those levels inside $J$,
a contradiction.

### 4. Overlap and a one-sided neighborhood

A useful form of §2 allows an asymmetric strip. For an
approached reference interval $I$, use any closed horizontal
interval $J$ of length less than twice the length of $I$,
strictly interior to the concentric triple interval $3I$.
Then the conclusion of §2 holds on $J$. Indeed normalize
$I=[-1,1]$ and write $J=[l,r]$. The inequalities give
$$
                  (-2-l,2-r)\cap(-1,1)\ne\varnothing .
$$
Choose $x_*$ in this intersection. Take $T$ over a sufficiently
small interval centered at $x_*$ instead of at zero. Its
horizontal midpoints with any point over $J$ lie strictly
inside $I$, uniformly. All horizontal targets in the second
test stay close to $x_*$ by (1) and the smallness of $v$.
This proves the assertion, also with the two signs of height
reversed.

**No overlap.** A positive and a negative interval cannot
overlap in a nondegenerate interval.

Indeed if they can, fix $L>0$ such that the overlap can have
length at least $L$. Take the finite supremum of the sums of
the two interval lengths under this requirement. Choose a pair
within $L/10$ of this supremum. Reflect if necessary to have
the positive interval $I_+$ no longer than the negative one
$I_-$. Enlarge $I_+$ by $L/5$ at each end to obtain $J$.
It is strictly inside $3I_-$ and shorter than twice $I_-$.
Thus no trace over $J$ contains both a positive point and
an axis point.

For each fixed approaching positive trace on $I_+$ start
with an actual traversal realizing it, using arbitrarily
small errors at the ends. Continue on the curve until the
first wall of $J$ or a point approaching the axis is reached.
Such an event occurs by the horizontal reference trace for
$I_-$. More precisely, for each late index stop at the first
wall or the first visit to height at most a number tending
to zero and large enough to include one point near that
reference trace. On any subsequential limit, the axis event
is impossible by the preceding paragraph. We obtain a compact
trace reaching a wall and strictly above the axis. The
approximating initial traversal can be kept as part of this
trace.

As the initial positive traces tend to the axis, the extended
ones must do so uniformly. Otherwise a further limit would
contain both an axis point and a positive point. Infinitely
many have the same wall. Thus we can extend $I_+$ by $L/5$
on that side, keeping its overlap of length at least $L$ with
$I_-$. This contradicts the supremum. As usual, a compact
connected subpath limit spanning two abscissas supplies a
traversal of every slightly shorter interval by trimming its
actual paths. One may retain exact ends by compactness or
lose arbitrarily little of the enlargement.

**One-sided neighborhood.** Every point in the relative
interior of a positive interval has an open neighborhood in
which $K$ lies in the closed upper half-plane.

Otherwise take strictly negative points of $K$ approaching
such a point. Choose a small fixed closed interval $J$
about its abscissa inside the positive interval. For each
negative point sufficiently near, follow the actual curves
from nearby positions as before. By §2 the limiting traces
stay strictly negative and extend to a wall of $J$. As the
starting points approach the axis, the extended traces tend
uniformly to it by the same argument. Using a single wall
on a subsequence gives a negative interval overlapping the
positive interval, impossible.

### 5. Flat positions

Say that $x$ is flat if in some coordinates about it a rectangle
centered at $x$ misses $K$ at horizontal levels $u_j>0$ and $-v_j<0$
with both $u_j,v_j\to0$. It is enough for this definition that each
of the indicated full horizontal cross-sections miss $K$.

Every point of $K$ on the concentric open triple of an approached
interval is flat, using the direction of the interval. Put the
interval on the horizontal line. Suppose the approach is from above.
The missing positive levels on a small neighborhood of the point
are given in §3. For the other side suppose points
of strictly negative height tend to that axis point. Use a narrow
vertical strip there, with closure strictly
inside the triple interval in the horizontal coordinate, and with
width less than twice the length of the approached interval.

From each negative point sufficiently close to the indicated point
obtain a trace going to one of the strip walls, strictly negative.
Indeed start on the original curves and stop at first wall hit
or first approach to height zero, using thresholds tending to zero
and including a point near the approached interval. The axis
event is impossible in a limiting trace by §2 in the
asymmetric form of §4. As the negative points tend
to the indicated point these traces tend uniformly in height to
zero by the same observation. On a subsequence one fixed wall is
reached. This gives an interval approached from below, whose
open triple contains the given point. Apply the missing-level
argument with signs interchanged. If negative points do not
approach the indicated point, the negative levels are already
missing locally.

In particular any connected subset of $K$ containing a flat
point and confined to its indicated rectangle lies in the
horizontal line, by the intermediate value theorem. Also any
nontrivial compact connected subset through the point contains
a horizontal interval there, possibly one-sided. Use the component
containing the point in a small closed ball not containing the
whole subset. It reaches the sphere by the boundary bumping
property. To recall the argument, if the component missed the
sphere it would have a clopen neighborhood in the intersection
with the ball missing the sphere, hence clopen in the original
continuum.

We record two variations for later use.

* If positive points of $K$ approach a flat point in its flat
  coordinates, there are positive intervals with interior
  points arbitrarily close to that point. In a narrow strip
  inside the flat rectangle start from each sufficiently close
  positive point. Take a missing level above and another below
  its height, both positive and tending to zero as the points
  tend to the axis. The actual curves cannot cross those levels
  in the strip at late indices by compactness. Thus limiting
  traces reach a wall in the band between the levels. Use a
  subsequence reaching the same wall.
* Suppose $0\in K$ and there are positive intervals with
  interiors containing $a,2a$ respectively, for some $a>0$
  on the horizontal axis. Then $0$ is flat. In fact (4) in
  §3 with $x_0=0$ gives missing positive levels near zero.
  The horizontal passage for $P$ uses the first interval
  near $a$ and that for $C$ the second near $2a$. Also no
  trace in a narrow strip about zero can have both an axis
  point and a negative point. Otherwise take a fixed $A$ on
  a sufficiently low positive approach near $2a$, move $P$
  through the opposite height on that negative passage,
  and use (2) of §2 with $B,C$ near $a$, one on a still
  lower positive traversal and one on the axis. The abscissa
  denominator has a uniform margin, and both horizontal targets
  are strictly inside the first interval. This gives a
  forbidden rhombus. The same wall argument as above for the
  open triple gives missing negative levels near zero.

### 6. Countably many lines at a given scale

For any $d>0$ use the following family $\mathcal L_d$ of traces.

1. Take all Hausdorff limits of sequences of pairwise disjoint
   diameter-$d$ traces.
2. Take the closure of this family in the Hausdorff metric.

By the separated subarc theorem in the limits note, all members
are straight segments of length $d$.

Every closed nontrivial interval strictly interior to a member
in step 1 admits traversals approaching it strictly from one
side of its line. Here a traversal can itself be a trace.
For detail put the line horizontally and trim the approaching
traces between two fixed vertical walls interior to the segment,
leaving room beyond the desired interval. Use actual paths for
the trimming first and take subsequential limits. Trimmed
traces remain disjoint.

The planar order argument is useful since an approaching trace
could initially have points on both sides of the horizontal line.
Use a fixed rectangle with the trimmed passages missing its top
and bottom. At each finite stage the actual approximating passages
are pairwise disjoint for sufficiently late indices. They are
simple crossings between the two walls and have a total order
by planar separation. Pass diagonally so the order of every finite
list is fixed, then take an infinite strictly monotone subsequence.
For increasing order, every trimmed trace has nonpositive height
strictly between the walls. A point of positive height would give
an upward vertical ray missing a sufficiently late passage above
it in the order, impossible already on the approximating passages.
A point at zero height on a trimmed trace strictly between the
walls is impossible too. Near its abscissa the next trimmed
trace is strictly below zero by disjointness and compactness.
Use the same upward ray argument with that next trace. Thus a
further trimming gives the approach strictly from below. For
decreasing order the approach is strictly from above.

Thus members from step 1 on different lines are disjoint even
at their endpoints, by §5 using long enough strict interior
intervals for the open triple. These facts extend to step 2.
If the sequence from step 1 uses infinitely many different
lines, its limit already belongs to step 1 by disjointness.
Otherwise use one fixed line on a subsequence. Every strict
interior interval of its limit is then strictly interior to
a member from step 1. All points on the union $S_d$ of
$\mathcal L_d$ are flat.

**Only countably many lines support members of $\mathcal L_d$.**
Work with segments traversing a fixed vertical strip between
rational walls, with room on each side. These classes and their
coordinate interchanges cover the family. Choose one such
segment on each distinct line in the class. Their heights at
the middle abscissa are all distinct, and order them throughout
the strip. Were there uncountably many, one of these heights
would be approached by others from both sides. The heights
isolated on one given side form a countable set by inserting
rationals in the gaps. On either side, convergence of the middle
heights implies uniform convergence in the strip since the
affine height differences have one sign. Restricting the
segments to a strictly shorter common interval by trimming
gives two-sided approach, which was excluded by §4.

There cannot be an uncountable family of pairwise disjoint
traces of diameter at least $\chi>0$. Among them only finitely
many have Hausdorff distance at least $1/n$ from the collection
of straight segments, by the separated subarc theorem. Hence
all but countably many are straight and the same rational-strip
argument applies.

### 7. Flatness up to the ends

Suppose the interiors of intervals approached from one
side are dense along a straight interval of $K$. Every
point of that interval, endpoints included, is flat.
To see this at an arbitrary point, put it at zero and take
a one-sided segment $[0,L]$ of the interval along the
positive horizontal axis.

Let $U$ be the open dense set in $(0,L)$ of strict interior
points of such approaches. The direction of approach is
unambiguous by no overlap. If both signs occur in $(0,L/2)$,
choose one $a$ of each sign there with $2a\in U$, possible
by openness and density. The test (4) in §3 gives missing levels of the
indicated sign on a neighborhood of zero, using the
approach at $a$ and the straight passages at $a,2a$.
Both signs give flatness. If only one sign occurs, take
$a\in(0,L/4)$ with $a,2a\in U$ and use the last test of
§5 there. This proves the claim in all cases.

## II. Finite approximations and winding

### 1. Pieces and stars

For any $d>0$ and any closed region $E$ missing the union
$S_d$ in I §6, finitely many stars of small traces cover
$K\cap E$, provided $d<\operatorname{diam}K/2$. This also
works on one trace of diameter greater than $2d$ using a
restricted family, obtained by taking limits of families
of all subpassage images on a realizing sequence.

Take a maximal pairwise disjoint family of diameter-$d$
traces meeting $E$. It is finite, since an infinite
sequence would have a limit in the family of I §6 meeting
$E$. Call its members anchors. At each anchor form the union
of the anchor and all diameter-$d$ traces meeting $E$ and
that anchor. This star is compact by the closed intersection
conditions, of diameter at most $3d$, and connects its
points by chains of at most three traces. The stated
coverage follows by starting at positions of actual
paths approaching any prescribed point and continuing
to first subpassage diameter $d$.

### 2. Lists and winding

Given a center $X$ off $K$, call a trace $T$ permitted
if its convex hull misses $X$ and
$$
          X\notin [Z,2m-Z]\qquad(m,Z\in T).                  \tag{1}
$$
These conditions hold, in particular, when
$\operatorname{diam}T<\operatorname{dist}(X,T)$.

A list consists of permitted pieces with a specified position
of intersection for each join. For cyclic lists prescribe
also the last-to-first join. To compute winding about a center
connect consecutive specified positions by chords within the
piece hulls. At an intersection of two nonconsecutive
pieces, splitting there gives two shorter lists, each using
both of those pieces and the new join. Their windings add
to the original by routing each of the two portions via the
new point inside its hull.

### 3. Angular test in the absence of exceptional positions

Write $D$ for the set of positions that are not good.
First suppose all pieces on a cyclic list of nonzero winding
about $X$ miss $D$. More generally, allow any finite cyclic
list of traces disjoint from $D$, satisfying (1) for this
center and with every individual convex hull missing $X$.
In particular it suffices that
$$
                    \operatorname{diam}T<
                         \operatorname{dist}(X,T)
                                                               \tag{2}
$$
on each trace $T$ used. Shorten by the splittings of §2
until nonconsecutive pieces are disjoint, keeping nonzero
winding at each step.

Use specified joins $p_j$ between pieces $L_j,L_{j+1}$.
On a late polygon take subarcs of realizations of $L_j$
from a position approaching $p_{j-1}$ to one approaching
$p_j$, reversing where needed. Use straight joins shrinking
to $p_j$. The resulting closed polygonal walk has the
nonzero winding of the list by straightening within small
neighborhoods of the fixed convex hulls. Label each portion
and its following join by $j$.

Subdivide at intersections and the ends of overlaps to get
a walk on a finite plane graph. At any repeated vertex split
there and retain a subwalk with nonzero winding. This ends
with a Jordan circuit $C_i$, used in its positive orientation.
All its labels are in cyclic subsequence order from the
list, with reversal allowed. All artificial edges are parts
of the original joins. For any two opposite slots of a
cyclic placement on these circuits tending to the same
position $m$, pass to a subsequence fixing their labels.
By nonconsecutive disjointness the labels are the same or
consecutive. Thus one of the two intervening slots has one
of those labels. In particular its limiting position and
$m$ belong to a single permitted piece.

On four parameters in positive cyclic order on $C_i$,
starting with $A,B,P,C$, record their plane positions and
four phases
$$
            z_j=\exp(i\theta_j/2),\qquad z_1z_2z_3z_4=-1 ,
$$
where the $\theta_j$ are successive lifted angular
increments about $X$. Work on the compact product of four
large closed disks for positions with the indicated
phase space. The scalar
$$
                         s=-\Re(z_1z_3)
$$
negates under cyclic shift. For sufficiently small positive
cyclic rhombi on each fixed circuit it has the prescribed
sign of $\max(g_1,g_3)-\max(g_2,g_4)$ for the four parameter
gaps of sum one in the odd cyclic degree. Indeed by
injectivity one gap tends to one, with angular increment
tending to $2\pi$, and the others tend to zero with angular
increments tending to zero.

Take the compact set $H$ of all subsequential limits of the
positions and phases of positive cyclic rhombi on $C_i$.
At a degenerate limit one diagonal vanishes. We claim
$s\ne0$ there. After a cyclic shift say
$$
                       B=C=m,\qquad A+P=2m .
$$
Use complex coordinates with origin $X$, and write $u(Z)=Z/|Z|$.
$$
                 (z_1z_3)^2=\frac{u(m)^2}{u(A)u(P)} .
$$
For $s=0$ the ratio would be $-1$. Hence
$$
             \frac{AP}{m^2}=1-\left(\frac{P-m}{m}\right)^2
$$
would be real negative. This means precisely that $A,P$
lie on the line through $X,m$ with $X$ strictly between
them. But $m$ and one of $A,P$ lie in a single permitted
piece. This is excluded by (1).

We use the following extension step repeatedly. At fixed
stage, suppose continuous signs negating under cyclic shift
are prescribed on a closed subset of the compact limit
data, including all degenerate limits. Include the small
placement data with four equal positions, three phases $1$
and one phase $-1$, allowing arbitrary auxiliary records,
using the sign of $s$ there. Suppose every remaining limiting
placement has a slot at a member of a fixed finite set of good
positions. The data space may have extra continuous records
in each slot, provided that in the limiting placements at any
fixed plane tuple there are only finitely many possibilities
for all these records.

Take small disjoint closed neighborhoods of the two sign sets
exchanged by the shift, with signs prescribed on them. The
remaining compact set outside their interiors has totally
disconnected plane projection. Indeed it is a finite union
of compact totally disconnected sets by specifying one good
position in one slot, using goodness and the finite closed
union theorem for compact zero-dimensional metric spaces.
At fixed positions the phases have finitely many choices
since their squares are fixed. Thus the remaining compact
set is itself totally disconnected.

Take a finite clopen partition of it in an invariant metric
with diameters less than the separation of the prescribed
sets and less than the minimum displacement of a nonidentity
shift on that compact set. The latter is positive since all
positions are distinct. Refine by cyclic translates. No
part has a nontrivial stabilizer, so assign signs orbit by
orbit, matching prescriptions on any overlap and negating
under shift. This gives continuous signs on the whole compact
set. Extend to a real scalar on the ambient compact product
by Tietze and use alternating averaging to preserve negation.

In our present case every positive limit must use a good join
since fully genuine placements have areas tending to zero.
Use the sign of $s$ on all degenerate data. The extension
step provides a scalar nonzero on every limit. On each
circuit it has the required small-placement sign by inclusion
of the equal-position data. Yet by the odd cyclic degree it
must vanish at a positive cyclic rhombus on each circuit.
This contradiction proves the assertion of this section,
and in particular the theorem when $D$ is empty.

### 4. Approximating simple arcs

Every simple arc $J$ in $K$ is approximable uniformly in
parametrization by paths with finitely many shrinking joins.
Here there is no assertion of goodness at the joins.
At a nonflat point of $J$ a compact neighborhood in $K$
misses $S_d$ for any given small scale $d$. Use the finite
stars of §1 there. At a flat point a parameter neighborhood
on $J$ is confined to the indicated line by continuity.
Every point on a slightly shorter closed subarc has a
trace through it along that line of some fixed small
diameter, using a scale small enough to stay in the
rectangle of I §5. Take traces obtained by stopping at
first attainment of that diameter, using only traces
in the rectangle for this local star cover. A finite
maximal disjoint family exists by length on the line,
so the same star chains work. All scales can be taken
as small as desired.

Use a finite cover of the arc parameter and a fine
subdivision. Within each such local star cover the
corresponding subarc is connected, so its two endpoints
are joined by a finite chain of traces there. Realize
each trace by an actual path, taking the portion between
points approaching its prescribed ends, in either direction
as needed. Use straight joins shrinking to the specified
intersection points. At each fixed accuracy the number of
joins is finite and each tends to its specified position.
The uniform error in parametrization tends to zero as the
subdivision and the chosen scales become fine, taking the
index sufficiently late at every stage.

## III. Cuts on free arcs

### 1. Which fixed vertices can be used

We now prove Theorem 1 using Theorem 2, whose proof in
Parts V–VII uses only Parts I–II of this note.

Consider compact connected families of positive-area
rhombi in $K$ with one vertex fixed. Allow any compact
connected Hausdorff parameter space and continuous maps
to the four positions. Impose the following requirement.

* On each compact connected subset of the parameter
  space, the image of each slot is either a point or
  contains a nontrivial trace.

Call a position **admissible** if all such families with
that vertex fixed have constant plane positions. This
includes every good position. We may reorder or reflect
the rhombi, transporting the trace family as well.
The parameter space is included in the definition since
later it carries data about separate visits to a position.

In case 1 of Theorem 1 we use just the good positions.
The exceptional set $D$ is a countable union of compact
totally disconnected sets. Indeed in the compact space
of ordered placements with area at least $1/n$ consider
compact connected subsets of diameter at least $1/n$
with the designated vertex constant. This condition is
closed in the space of nonempty compact subsets, so
the common vertex ranges over a compact set. Take the
union over $n$. Conversely any countable union of compact
totally disconnected sets is zero-dimensional here by
the countable closed sum theorem for separable metric spaces
([Engelking, Theorems 1.5.3 and 1.7.7](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/engelking.pdf)).
Good positions are residual on every nontrivial simple
arc of $K$, by Baire.

In case 2 we use all admissible positions. We claim
these are residual on every free Lipschitz graph arc
in $K$. For this claim it suffices that there be no
straight **trace** and no family on four free arcs
as in the introduction. Nontrivial intervals are
understood throughout.

#### Four arcs

Every open subinterval of a free graph contains a
closed graph interval which is a trace. Indeed use
first exit from a small ball where $K$ consists of
that graph alone. Trimming in the graph coordinate
gives genuine traversals of all inner intervals.
Consequently we can use countably many compact free
Lipschitz graph intervals that are traces, with
interiors dense in the free Lipschitz arcs and
arbitrarily small intervals available. Use a countable
basis of $K$ and all rational subintervals in the
chosen graphs. The union of their interiors is open
in $K$.

Fix one of these intervals for $A$. Discard centers of
circles carrying a free open subarc of $K$. There
are only countably many such circles by second
countability and finite intersection of distinct
circles. Suppose a remaining $A$ is not admissible.
Take a family in the definition with nonconstant plane
positions. On every compact connected part with
nonconstant plane positions all three other slots
must vary. Indeed a constant $P$ confines $B,C$
to a fixed line, giving a straight trace. With $B$
constant the moving $C$ ranges over a circle about
$A$ and its image contains a nontrivial trace.
By Theorem 2 this circle contains a free open arc,
which was excluded. The same holds with $B,C$
interchanged.

We may restrict the family to arbitrarily small
relative open parts of its plane image, retaining
connectedness and nonconstant positions. At one
parameter over such a part take its component in
the inverse image of a small closed ball of plane
tuples. It reaches the sphere by boundary bumping
if the original image goes beyond it. Each moving
slot has a nontrivial trace in its image, hence a
free Lipschitz arc by Theorem 2. Restrict successively
so each of $P,B,C$ ranges within the interior of a
listed arc. Keep all four arcs disjoint and the
area above a fixed positive rational cutoff,
restricting the $A$ interval as well. The projection
to $P$ contains a nontrivial closed rational
subinterval in its arc coordinate.

For each of these countably many choices the condition
on $A$ that **every** $P$ on that last closed subinterval
admits a completion on the chosen arcs above the cutoff,
taken with weak inequality, is closed by compactness.
If these sets have empty interior in the $A$ interval,
they give the required meagerness. Otherwise we obtain
an open rectangle of $A,P$ pairs all having completions
on the chosen four compact arcs.

#### Why a rectangle gives the conics

Apply Part II of [the branching proof](branching.md)
to the finite union of the four arcs, connecting them
by segments if needed. Equivalently use the countable
chart proof of that part on the four arcs themselves.
In the open rectangle there is a positive product
measure of independent-tangent pairs. Otherwise by
Fubini the tangents of one arc would be parallel to a
fixed vector almost everywhere on an interval, giving
a straight interval by absolute continuity.

At almost every one of these pairs every completion
on the chosen arcs satisfies the support barrier in the
appendix to Part VII of the branching proof, with the
positions in each slot restricted to its corresponding
arc. To justify the hypotheses, on each line or conic
of positive intersection length with the assigned arcs
use almost every point of coincidence. The list is
countable by finite length and finite intersection of
distinct irreducible supports. The point is an interior
differentiability point of the arc with tangent along
the support. Thus all nearby secants from that point
in the arc approach the tangent, and there are genuine
traversals in the tangent coordinate by trimming.
The uniform-radius density property of the appendix,
§1 item 2, follows by differentiation on the support
as there. All these requirements apply to all four
slots for almost every independent-tangent pair by
the midpoint area formula. In the barrier proof one
only needs positions on the specified arcs. In
particular the passages from off-support positions
to an end of a window in that proof can be taken by
trimming traversals of the arcs. The strict side
clearances and the uniqueness at good longitudinal
positions there are thus unchanged. The barrier
uses genuine passages and needs no length bound
elsewhere in $K$.

Fix such a pair in the rectangle. Its possible
completions on the compact arcs above the cutoff
are nonempty and finite. Indeed the opposite tangents
at $B,C$ are independent, so the midpoint equation
isolates each solution by differentiability and a
local lower bound. For all $A,P$ in a smaller open
rectangle every completion belongs to one of the
finitely many barrier neighborhoods, by compactness.
Consequently all its contacts are on the corresponding
fixed supports.

To spell out why this gives open arcs, shrink these
neighborhoods first so the opposite midpoint maps on
the analytic supports are smoothly invertible there.
Use closed smaller neighborhoods of the completions,
still covering all nearby solutions. Their projections
to the $A,P$ rectangle are relatively closed and
cover it. One covers an open subrectangle by Baire.
Both input arcs there lie on the assigned supports.
Their midpoint map gives an open set of centers.
The inverse on the other two supports supplies the
two output arcs in $K$, ranging over open intervals
after further restriction. A zero level uses two
different lines for that pair, so gives a free straight
subarc and hence a straight trace. Nonzero levels
give exactly the forbidden family on four free arcs.
This proves the claim.

In either case write $G$ for the positions we use,
the good ones in case 1 and the admissible ones in
case 2. Every nontrivial trace contains a member
of $G$, by Theorem 2 and the assertions just proved.

#### Producing the winding list

Only countably many lines carry straight traces.
Those with free straight arcs are countable by
second countability. On each remaining line choose
one nontrivial straight trace. All its points are
flat by V §9. Thus these traces are pairwise disjoint
on different lines by I §5 and there are only
countably many by I §6. Choose $X$ in the enclosed
disk off all those lines and off $K$.

The family of traces failing the permitted-piece test
of II §2 is compact by continuity of convex hulls and
compactness of the choices in (1) there. Each is
nonstraight, so contains a free Lipschitz graph arc
by Theorem 2. For each such trace take a small tube
about a compact inner interval of that arc with its
two ends cut at abscissas of positions in $G$.
Require the graph points at the cuts to be the only
points of $K$ on those end segments, and the remaining
sides to miss $K$. The trace has points strictly
inside as well as strictly outside the tube.
These two open requirements give a neighborhood of
the trace. Finitely many such choices cover the
compact family. Use polygonal tubes, with cut
directions chosen transverse to all polygon edges
and avoiding vertices by varying the positions and
directions slightly. More explicitly one can rotate
the graph coordinates slightly, keeping a Lipschitz
graph, avoid countably many edge directions, and
then avoid the countably many vertex projections
when choosing the two residual positions.

Subdivide the actual polygons at all their hits
on the finitely many cuts. For all late indices
there is at least one such hit, since $K$ itself
fails the convex hull test by winding. Every limit
of a portion between successive hits is permitted.
Otherwise this limit would have points strictly
inside and strictly outside one of the tubes, forcing
a hit in the interior of the portion. Each hit
approaches its prescribed position in $G$. Take
distinct end positions for the finite cuts, as is
possible by small displacements with slack in the
finite open cover. Coincidences of hits are then
impossible for late indices.

There are only finitely many types of transitions,
specified by the ordered pair of end cuts. Discard
types occurring on only finitely many indices.
For each remaining type choose one limiting trace
with the indicated endpoints. On a late polygon
replace each transition by this fixed trace with
its specified joins. This gives a finite cyclic list
of winding one, orienting the polygons positively.
Indeed the convex hulls of all actual transitions
stay uniformly clear of $X$ by the limit property.
Straighten each transition to its chord and then
move the subdivision points to their prescribed
positions. These changes preserve winding and give
exactly the chords of the new list.

Shorten the list at contacts in $G$ of nonconsecutive
pieces as in II §2, retaining nonzero winding. The
compact union $D_*$ of the intersections of
nonconsecutive pieces now misses $G$. It contains
**no nontrivial trace**. In case 2 we need not
assume that it is totally disconnected.

### 2. Recording a single path

Consider polygonal paths $p_i:[0,1]\to B$ in a fixed large
closed disk. Their images tend into a compact set $K_l$
and they consist of genuine subarcs of the associated curves
and finitely many straight joins shrinking to fixed
positions. Here and below the number of joins is uniformly
bounded as $i\to\infty$. Reversing genuine subarcs is allowed.
We explain which auxiliary coordinates may be used when
taking limits of configurations.

Use a fixed free ultrafilter on the indices. For every open
$O\subset B$ and every choice, at each index, of a union
$U_i$ of components of $p_i^{-1}(O)$, use the continuous
coordinate
$$
             d(p_i(t),B\setminus O)\,1_{U_i}(t) .
$$
Use a constant weight one for $O=B$. Also use, for every
$X\in\mathbb R^2$ and $O$ with $X\notin\overline O$, a
continuous square root of
$$
                   u_X(Z)=(Z-X)/|Z-X|
$$
along the path on each component of $p_i^{-1}(O)$, multiplied
by the same distance weight and set to zero outside.
These can be chosen since the components are intervals.
Include all these coordinates and the plane position.
For subintervals of paths one can use the same construction
on the subinterval itself. For a circle use the first set
of coordinates alone, or use the full construction on
specified subintervals with fixed status where required.

The limit of any sequence of sets of such data is formed
in the compact product by intersecting the closures of
the unions over every member of the ultrafilter. Equivalently
every neighborhood of a limiting tuple is met for a set of
indices in the ultrafilter. The resulting set is compact
Hausdorff. At a fixed position there are at most two
possibilities per coordinate, so the auxiliary fibers are
totally disconnected. This permits exactly the usual
clopen-separation arguments. A real scalar extended by Tietze
on a product of these compact coordinate spaces is continuous
on the actual configurations at each index. Any strict
clearance on the limit gives clearance on the actual data
for a set of indices in the ultrafilter, by compactness.
Alternately any continuous scalar on the product is uniformly
approximable by functions of finitely many coordinates.

If a compact connected subset of the limiting slot data
has physical projection $E\subset O$ and two members are
specified, all neighborhoods of those members are met in
one component of $p_i^{-1}(O)$ for a set of indices in the
ultrafilter. Indeed select at each index precisely the
components meeting the first neighborhood. If the indicated
assertion fails, on a set of indices in the ultrafilter
none of the selected components meets the other neighborhood.
The indicated membership coordinate separates the two
members of the connected set, since its weight is positive
throughout. This proves the assertion. It works for any
finite list of neighborhoods at once by using intersections
of membership tests. In fact, the components selected by
meeting each individual neighborhood give membership at all
the specified members. Require all these membership coordinates
to be positive at one representative.

In particular if this connected set includes the limiting
data of **both ends** of the whole path, its physical projection
contains the entire limiting image. The coordinates for
components containing the initial endpoint are positive at
the initial limit and hence at the terminal one. Thus the
whole path remains in $O$ on a set of indices in the
ultrafilter, for every neighborhood $O$ of that projection.

For a single center $X$ off $K_l$, or finitely many such
centers, we can extract a portion joining neighborhoods of
the two specified members while matching their half-angle
data. Use $O$ with closure avoiding the centers. At the two
ends of this portion the ratio of the unweighted
square-root values gives the half-angle phase of its
directed passage. As the neighborhoods shrink we obtain
ordinary subsequences of portions with prescribed limiting
ends and these limiting phases. No compactness in a
parametrization is required.

### 3. Consequences for connected subsets

If a compact connected subset of the limiting path
records has physical projection $E$, then $E$ is a
finite union of traces of the corresponding copy of
$K$. Indeed in shrinking neighborhoods of $E$ take
increasingly dense finite samples of its positions
and require representatives of them all in one
component as in §2. The parameter interval between
the two extreme representatives has limiting image
exactly $E$. For a circle take the corresponding
subarc or the whole circle. At fixed accuracy the
requirements hold on a member of the ultrafilter.
Use accuracy tending to zero along the ultrafilter,
by successively intersecting these members and
taking at index $i$ the greatest eligible accuracy
index at most $i$. Pass to limits on the bounded
number of genuine portions separately. Each is a
trace by the fixed trace-family convention.

For paths on an interval we may start and finish at
any two prescribed representatives and still have
limiting image **all** of $E$. From the starting
representative go to the earliest sample, then
to the latest and back to the final representative,
including both in the sample. This uses at most
three directed portions of the path. Half-angle
increments between the two ends are retained since
all added backtracking cancels. One can prescribe
finitely many phase tolerances on the two ends at
the same time as the sample. This gives an actual
sequence of paths on the same indices. All limits
can still be taken along the original ultrafilter.

For any compact set of limiting placements with
these records in every slot, a compact connected
subset consisting of positive rhombi with one slot
fixed at a position of $G$ has constant plane
positions. We use the corresponding isometry of $G$
if working on a reflected path. Indeed all compact
connected subsets satisfy the requirement in §1 by
the preceding paragraphs. If the additional data
over each plane tuple have totally disconnected
fibers, such a subset is a singleton.

In particular a compact set of positive limiting
placements, each using one of finitely many prescribed
positions of $G$ in some slot, is totally disconnected
with these records. This uses the finite closed union
property, valid also in compact Hausdorff spaces.
Indeed a nontrivial compact connected subset would
have a nonempty relatively open part in one of the
closed sets, hence a nontrivial compact connected
subset there by boundary bumping. Compact Hausdorff
totally disconnected spaces have a clopen basis by
equality of components and quasicomponents.

### 4. Reflected directions in case 2

Suppose we have paths on $\Gamma_i$ and paths on
$-\Gamma_i$ with boundedly many shrinking joins and
the records of §2. Suppose a compact connected
subset of the limiting pairs of records has equal
physical positions in the two slots and common
projection $F$ missing zero. We show that $F$ is
contained in a closed quadrant at zero. The origin
for this statement can be chosen after a translation.

Work first in case 2 and suppose otherwise. The
angular range of $F$ contains an open interval of
directions and its quarter-turn. Each nonempty
relative open part of $F$ contains a Lipschitz
graph subarc free in both copies of $K$, with genuine
traversals on both copies. In fact $F$ is a finite
union of traces in each copy by §3. In the first
copy use first exit on one nontrivial trace inside
the indicated open part. Such a trace through some
point there exists by the finite union, connectedness
of $F$ and the fact that $F$ is nontrivial. Theorem 2
gives a free subarc since there is no straight trace.
Repeat in the second copy on the portion of $F$
interior to that arc. Take a smaller subarc traversed
in both copies using §1 first in one and then in
the other.

The direction image of each such arc is a nontrivial
interval, since otherwise the arc would be straight.
Thus the interiors of these direction images are
dense in the open intervals of directions just chosen.
The arcs can be restricted to have arbitrarily
small angular ranges, by applying the same argument
in open angular windows. Choose one arc in each
window whose interior ranges overlap after the
quarter-turn. On the second take two endpoints
straddling a quarter-turned direction from the
first, then on the first take a small interval near
that direction. The ends can be chosen in $G$ and
its reflected copy simultaneously by the residual
assertion in §1. We obtain two compact traversed
arcs $F_1,F_2$ with respective ends $V_{l,0},V_{l,1}$
such that
$$
          X\cdot V_{2,0},\quad X\cdot V_{2,1}
$$
have strict opposite signs throughout $X\in F_1$.
Take angular windows of width less than $\pi/8$.

For positions $Y,Z\in F_1$ and $B,C\in F_2$ impose
$$
            Y-Z-B+C=0,\qquad (Y+Z)\cdot(B+C)=0 .             \tag{1}
$$
These test the opposite pairs $Y,-Z$ and $B,-C$ in $K$.
Every root has uniformly positive area in absolute value,
by the narrow angular windows and their distance from zero.
Use the involution interchanging $Y,Z$ and $B,C$.
It negates the two vector coordinates and preserves the
last scalar.

Choose an affine function $\phi$ of plane position having
opposite strict signs at $V_{1,0},V_{1,1}$. Use the additional
invariant scalar $\phi(Y)+\phi(Z)$. Perturb it arbitrarily
little, still invariant, to avoid common zeros with (1)
when any slot is at one of its endpoints. Indeed
the set of such boundary roots on the compact arcs
is totally disconnected. With a fixed endpoint,
each nonconstant projection of a compact connected
subset contains a subarc, hence a trace by §1,
so admissibility applies. Use a finite invariant
clopen partition of the boundary roots, approximate
the scalar there by nonzero constants with the
symmetry and extend the small change by Tietze
and averaging. Retain the opposite strict signs at
the first-slot endpoints on the fixed locus.

On the product of the four ideal graph intervals the
degree of the four tests modulo two is odd by the
equivariant degree calculation of Part VI §7 of
the branching proof. Indeed on the fixed locus
$Y=Z,\ B=C$ the two remaining tests are $4Y\cdot B$
and a small perturbation of $2\phi(Y)$, with opposite
face signs. Use the same parametrization on both
copies of each arc.

The odd degree persists on the four genuine traversals.
Project to the corresponding arcs in graph coordinates,
clipping at the ends and correcting the endpoints
by vanishing errors. More explicitly the actual paths
can be interpolated to paths on the arcs using the
clipped coordinate, with endpoints tending to the
specified ends. On the arcs then interpolate those
interval coordinates to linear traversals. The paths
remain in vanishing neighborhoods of the arcs and
the ends close to their specified values throughout.
Boundary clearance gives homotopy invariance.
The resulting genuine rhombi have areas bounded
below by the angular margins, a contradiction.

### 5. Reflected directions in case 1

#### Comparing paths by their endpoint phases

Here is a simple mod-two degree observation. Take four paths
in four prescribed compact polygonal neighborhoods in the plane,
one path per slot, with specified endpoints. Suppose a continuous
map of the four positions to $\mathbb R^4$ is nonzero whenever
one position is at one of its endpoints and the others are
arbitrary in their neighborhoods. The degree modulo two in the
product of parameter intervals is unchanged by replacing any
one of the paths by another in the same neighborhood having
the same endpoints, provided the closed difference of the
two paths has even winding about one point of each bounded
complementary component of that neighborhood. Use compact
neighborhoods which are finite unions of grid squares.

For detail, we only need polygonal paths. Concatenate the
first path with the reverse of its replacement. By additivity
in that parameter the degree on the product using the closed
walk is the sum of the two original degrees. The closed walk
bounds a finite chain modulo two in the neighborhood. To see
this triangulate a large rectangle compatibly with the
subdivided walk and the grid squares. Use all triangles on
which the walk has odd winding in the interior. These
triangles are inside the prescribed neighborhood by the
winding assumption, and their mod-two boundary is the
walk. The sum of the degrees on the product of the boundary
edges with the three other paths is zero. Indeed one can
approximate the position map on each triangle times the
other parameter intervals by consistent piecewise linear
maps and use a common small generic target value. The
one-dimensional inverse image in each triangle product
has even boundary count. The other parameter faces give
nothing by the assumed clearance, and the common edges
cancel in pairs. This proves the observation.

#### An angular test for paired slots

Suppose we have paths on $\Gamma_i$ and paths on $-\Gamma_i$
with uniformly bounded numbers of shrinking joins at fixed good
positions, as in §2. Use the full component and phase
records of that section. Suppose a compact connected subset
of the limiting pairs of records has equal physical positions
in the two slots and common projection $F$ missing zero.
Then $F$ is contained in a closed quadrant at zero.

If not, its radial directions include an open interval of
directions and its quarter-turn. Take two compact connected
subsets of the paired data giving traversals of two small
closed angular windows there. Use windows with room on both
sides, chosen so that the quarter-turn of the first is
strictly inside the second. Such subsets exist by clopen separation of compact connected sets
between two levels as in IV §2, using a continuous lifted angle on the paired data when
its range lies in a proper circular arc. For full directional
range first take a connected crossing of the band
$-0.9\le Y_2/|Y|\le0.9$, with $Y$ the common position.
It lies in one of the two open semicircles and its
angular range is at least $2\arcsin(0.9)>\pi/2$.
Now use the proper-arc case on this connected subset.

Write $F_1,F_2$ for their common projections. Select two
members in each data set, with distinct projected positions
$V_{l,0},V_{l,1}\in F_l$ outside $D\cup(-D)$ and the second
pair close enough to the two angular ends to retain strict
opposite signs of $X\cdot V_{2,h}$ for all $X\in F_1$.
The choices are possible since $D\cup(-D)$ is a countable union of
compact totally disconnected sets. No relative open part
of a nontrivial continuum can lie in it, by Baire and
boundary bumping.

For positions $Y,Z\in F_1$ and $B,C\in F_2$ impose
$$
            Y-Z-B+C=0,\qquad (Y+Z)\cdot(B+C)=0 .             \tag{1}
$$
These test the opposite pairs $Y,-Z$ and $B,-C$ in $K$.
Every root has uniformly positive area in absolute value,
by the narrow angular windows and their distance from zero.
Use the involution interchanging $Y,Z$ and $B,C$.
It negates the two vector coordinates and preserves the
last scalar.

Choose an affine function $\phi$ of plane position having
opposite strict signs at $V_{1,0},V_{1,1}$. Use the additional
invariant scalar $\phi(Y)+\phi(Z)$. Perturb it arbitrarily
little, still invariant, to avoid common zeros with (1)
when any one of the four positions is at either of its
specified endpoints. Indeed those roots in the product of
the compact supports form a compact totally disconnected
set, by goodness at all the endpoints and their negatives
and the finite closed union theorem. Approximate the scalar
there by nonvanishing locally constant values on a finite
invariant clopen partition. Extend the small change by
Tietze and averaging, retaining the strict signs at both
first-slot endpoints on the fixed locus.

Choose small compact polygonal neighborhoods $N_1,N_2$
of $F_1,F_2$ as in the degree observation, retaining boundary clearance of
the four tests and the strict angular margins. For each
$l$, use §2 to obtain the two actual polygonal passages,
one on each reflected side, staying arbitrarily close to
$F_l$ as sets in the sense of inclusion in its small
neighborhoods. Select the occurrences corresponding
to the indicated endpoints. Correct the ends by tiny
straight joins to the two exact positions, which are
good in both copies. Require also the half-angle records
for one fixed point in each bounded complementary component
of $N_l$. Use the tests on a common open neighborhood with
closure in the interior of $N_l$. The ratios of the two
unweighted square roots at each center are fixed signs on
the connected paired data, since the physical positions
agree. Consequently the limiting directed phases between
the prescribed two ends are identical in both copies.
The added endpoint joins change them by factors tending
to one. Thus the closed difference of the two corrected
passages has even winding at each of the chosen centers
for sufficiently late indices. All four choices can be
made simultaneously by §2.

For these actual passages the degree of the four tests
on the parameter box must be zero for sufficiently late
indices. Indeed take all limiting plane tuples solving
the first three tests in the sense of limits of exact
roots. They have areas bounded below, hence use at least
one of finitely many shrinking good joins. Their compact
set is totally disconnected by goodness. The fourth test
on them can be changed to avoid zero while keeping its
sign wherever an endpoint occurs, by clopen separation
and extension to the ambient product. Thus the degree
on the actual boxes is unchanged through linear
interpolation for sufficiently late indices and becomes
zero.

On the other hand the degree observation, applied to the fourth test before
this last change, allows replacing each reflected passage
by the first passage of its pair. We now have the exact
involution on the two pairs of parameters. The equivariant
degree calculation of
[the branching argument](branching.md)
Part VI §7 gives the mod-two degree on the fixed locus.
This uses only the involution and boundary clearance.
There the two remaining tests have opposite face signs,
since they are $4Y\cdot B$ and a small perturbation of
$2\phi(Y)$. Thus this degree is odd, the contradiction
proving the claim.

## IV. The obstruction to a choice of signs

### 1. Finite lists and records

Use III §1 and its nonzero winding list with all specified
joins in $G$. Each trace $T$ in the list has convex hull
missing $X$ and satisfies
$$
                X\notin [Z,2m-Z]\qquad(m,Z\in T).             \tag{1}
$$
All intersections between nonconsecutive pieces are
contained in $D_*$, which misses $G$.

Use polygonal realizations with straight joins shrinking to
the specified positions. As in II §3 split to get positively
oriented Jordan circuits $C_i$ with winding one about $X$,
using the original order of labels or its reverse. Relabel the
original list in that cyclic order, before omissions. A label
consists of a genuine portion and an adjacent shrinking join,
either possibly absent. Each genuine subarc contributes at most
one contiguous portion, as a deletion strictly between two retained
points on it would have used a repeated vertex on that simple
subarc. All switches and all artificial segments
tend to a fixed finite set of positions in $G$. Indeed use
as graph vertices on the genuine polygon only endpoints of the
chosen original subarcs and their intersections or ends of
overlaps with the artificial segments. The splitting then only
switches labels at such positions. Take subsequences fixing
the surviving labels and limits of all switch positions.

Use limits along a fixed free ultrafilter as in III §2.
On all cyclic placements $A,B,P,C$ record the four positions
and the half-angle phases $z_1,\ldots,z_4$ about $X$ of the
four successive directed gaps, so $z_1z_2z_3z_4=-1$. Include
the following additional records.

1. Near $D_*$ record the label in each slot by multiplying
   its indicators by a function of the position equal to
   one near $D_*$ and zero outside a slightly larger
   neighborhood disjoint from all limiting switches.
2. For every ordered pair of distinct surviving labels $j,k$,
   take the interval of $C_i$ comprising labels $j$ through
   $k$ in order, and the complementary interval of labels
   $k$ through $j$, again including both end labels. Use
   the records of III §2 on these intervals for $P$ and
   $A$ respectively, whenever $B,C$ are near $D_*$ in
   labels $j,k$ respectively. Multiply the records by the
   product of the corresponding weighted indicators of
   $B,C$, using zero when the weight is zero. This is
   continuous since when the weight is positive the two
   slots lie on their indicated intervals. Also include
   the half-angle branch along each entire interval about
   $X$, with that same multiplier.
3. Include the cyclic shifts of these rules.

These are continuous on the actual configurations and have
totally disconnected joint fibers over fixed positions in
the limit. For the weights there are only finitely many
choices at fixed positions, and for each further record
at most two choices once the weights are fixed.

Also use the component membership records of III §2 for
each slot on the **whole circle**, without any weights
depending on the other slots. These records have totally
disconnected fibers too.

A compact subset consisting of positive limiting rhombi
is totally disconnected if each uses one of finitely many
joins in $G$, by III §3 with these circle records. The cyclic
action on this subset is free by distinct positions, so
after an invariant clopen refinement we can assign signs
negating under the shift and respecting previously prescribed
signs wherever needed. Explicitly, take small clopen sets
disjoint from their nontrivial translates and meeting at
most one of the closed prescribed sign sets. Use a finite
subcover and refine with all translates. Extend signs
on the closed data by Tietze, then take alternating averages.
The same argument works without the cyclic action.

Use this on the compact limit of actual positive cyclic
rhombi on the circuits. At four equal positions with three
phases $1$ and one $-1$ include all possible limiting
auxiliary records for the small-placement sign, or simply
include the whole product of their ranges. Put
$$
                             s=-\Re(z_1z_3).
$$
It is nonzero at all total collisions. We prescribe its
sign there, including on these added data. As in II §3,
a prescription with the same shift law on all limiting
degeneracies would suffice for a contradiction. Indeed
after extending the signs to disjoint closed neighborhoods,
the compact remainder consists of positive limits using
joins in $G$, so the preceding extension applies. The scalar
would have the required small-placement sign on every
fixed circuit and avoid zeros on all its positive cyclic
rhombi for a set of indices in the ultrafilter, contrary
to the odd cyclic degree.

### 2. An obstruction and a minimal connected set

Consider the actual limiting degeneracies with
$$
                       B=C=m,\qquad A+P=2m .
$$
If $B,C$ belong to the same label or consecutive original
labels, then one of $A,P$ belongs to a common piece with
$m$. Thus $s\ne0$ by (1) and the calculation in II §3.
The other case, distinct nonconsecutive labels, is clopen
among these degeneracies. Indeed it requires $m\in D_*$,
where labels are discretely recorded. Assign the angular
sign in the first case.

In the second case there must be a connected component
meeting two total collisions of opposite angular signs.
Otherwise the compact space in that case can be partitioned
into clopen sets realizing the prescribed signs at the
total collisions. Choose the partition first for $j<k$
in a fixed linear order of the labels of $B,C$ and extend
by double shift to $k<j$. The resulting assignment is
unchanged by double shift. For a collapsed pair $A,P$
use the negative of the shifted rule. The only overlap is
at total collisions, where the prescriptions agree. This
would give the signs excluded in §1.

On such a component the labels $j,k$ of $B,C$ are fixed
and $m$ is constant. Indeed its entire connected projection
lies in $D_*$, so by III §3 a nonconstant projection would
supply a nontrivial trace in $D_*$. Put the origin at $m$. A run is a maximal cyclic block of original
labels whose trace supports contain $0$. The two labels
$j,k$ are in distinct runs. Indeed if one of the two
intervening arcs consisted only of such labels, the
intervening slot on it would share a piece with $0$ and
$s$ would be nonzero throughout by (1).

One of $z_1,z_3$ takes opposite signs at the two total
collisions. After double shift suppose this is $z_3$.
For $P$ use the fixed cut-open interval from label $j$
through label $k$. Write $q(P)$ for the unweighted branch
of the square root of $u_X$ recorded along the whole
interval. At all the visits of $C$ to $0$ in label $k$
the corresponding branch value is the same. Indeed each
label is in a vanishing neighborhood of its convex hull
missing $X$, so has a single continuous determination of
argument there, and the choice of sign on that label is
constant in the ultralimit. Thus $z_3$ takes opposite
signs precisely when $q(P)$ takes opposite values at
the two indicated $P$ visits to $0$.

Within any one run along this interval the value of
$q(P)$ at $0$ is fixed. To compare two such visits,
compute the angular changes using the intervening label
hulls. In each hull the change can be routed through
$0$, and all contributions at successive switches
cancel. Because $j,k$ are in distinct runs each run
meets the interval in only one block. Thus the two
$P$ visits with opposite values are in distinct runs,
in particular in nonconsecutive original labels.

The separation fact we need is that if a connected
compact Hausdorff space has two nonempty open subsets
with disjoint closures then the complement of their
union contains a compact connected subset meeting both
boundaries. Otherwise a clopen separation there of the
two boundaries disconnects the original space.

Choose an inclusion-minimal compact connected subset
$\mathcal H$ of the component meeting both closed sets
$$
       P=0,\quad q(P)=\xi
           \qquad\hbox{and}\qquad
       P=0,\quad q(P)=-\xi ,
$$
where $\xi^2=u_X(0)$. Use the nested intersection property
and Zorn's lemma. Let $F$ denote its physical projection
on $P$, equivalently on $-A$. For small $t>0$ use
the ball $W_t=B(0,t)$. The portion $P\in W_t$ splits
by the two branches of $q(P)$ into two open sets with
disjoint closures. The separation fact gives a compact
connected $\mathcal H_t\subset\mathcal H$ in $P\notin W_t$
meeting both classes at $P\in\partial W_t$. Specify
one member at each end and write $F_t$ for the common
projection on $P,-A$.

As $t\downarrow0$ these $F_t$ converge to $F$ in Hausdorff
distance. Otherwise a sequence would miss an open ball
about some point of $F$. Its connected sets $\mathcal H_t$
have a compact connected ultralimit meeting both specified
closed classes at zero and still missing that ball in
projection. This contradicts minimality. Connectedness of
the ultralimit follows by separating any proposed two parts
by disjoint open neighborhoods. The approximating sets
would eventually lie in their union and meet both, in
the ultrafilter sense.

Each $F_t$ misses zero and hence lies in a closed
quadrant by III §4 or §5 applied to the records on
$\mathcal H_t$. Taking a limit of the quadrants puts
all of $F$ in one closed quadrant. Rotate to make it
the first one. The center $X$ has positive clearance
from $F$. Also $F$ is nontrivial, since on a connected
set at $P=0$ the branch $q$ could not take opposite
values.

### 3. Paths with prescribed support

Put $\ell(U)=U_1+U_2$ in the quadrant. From now on
repeat the cut construction above using $\ell(P)<t$
instead of $|P|<t$. The former condition on $F$ still
implies $|P|<t$. Use $\mathcal H_t,F_t$ for the new
connected sets, with the two distinguished members
at $\ell(P)=t$.

At any fixed small $t$ use III §3 on the slot $P$
to realize $F_t$ between its two distinguished visits.
Call the path $Z_i$. Its limiting image is $F_t$,
its two limiting ends are at $\ell=t$, and on the
whole path $\ell\ge t-o(1)$ in the ultrafilter sense.
Closing by the short chord between its ends gives
odd winding about $X$ for all sufficiently small $t$
and for indices in the ultrafilter at each such $t$.
Indeed the ratio of the two prescribed values of
$q(P)$ tends to $-1$ as $t\downarrow0$, by their
opposite branches. The chord stays near the origin
and contributes a half-angle phase tending to one.
The closed-loop phase is a sign, proving the assertion.
A fixed open disk about $X$ missing $F$ has this
same odd parity.

For any two prescribed positions of $F_t$ we can
also realize it in the reflected slot $-A$ between
visits to those positions. Call the second path $Y_i$.
Use III §3 with the isometry of reflection in the
origin. The endpoints can be chosen after the limiting
winding parities of $Z_i$ have been specified. In
particular the limiting image of $Y_i$ is again
**all** of $F_t$. This equality is useful in §7.
Both paths use bounded numbers of shrinking joins
at positions of $G$ in the original plane.

### 4. The short arms

In the first copy, the one corresponding to $P$,
realize $F$ between the two occurrences
of $P=0$ with opposite values of $q$ given by $\mathcal H$.
The two end pieces lie in distinct nonconsecutive original
labels. Choose a small fixed sphere inside the neighborhood
of the origin missing all label switches and shrinking
joins, with $F$ reaching outside. From either end up to
the first hit of that sphere, we obtain a nontrivial
trace through $0$ in $F$ and in the respective label.
Even with the backtracking of §3 the visited parameter
range within that label is an interval of a genuine
polygonal arc. Denote these two traces by $T_B,T_C$. Thus
$$
                          T_B\cap T_C\subset D_* .            \tag{2}
$$
The origin cannot be flat. Otherwise both traces contain
one-sided intervals there on the same line by I §5,
obtained as traces by first exit in the flat rectangle.
Since both lie in the closed quadrant the sides are
the same, putting a nontrivial trace in $D_*$.

For either arm trace $T$ we have the following property.
Given $\epsilon>0$, all sufficiently near $U\in T$
can be reached from $0$ by finite chains of traces in
$T\cap B(0,\epsilon)$ with internal joins in $G$.
To prove it take a small $d<\epsilon/4$ less than
$\operatorname{diam}T/4$. Use a compact restricted
family of subtraces of $T$. Every diameter-$d$
member meeting a sufficiently small closed ball
about zero contains a free Lipschitz graph arc.
Otherwise a sequence of exceptions would consist
of straight intervals by Theorem 2, converging
to a straight interval through zero. The limiting
interval has no free subarc either. Indeed inside
a free subarc all close traces would have to contain
a subinterval of it, by taking first exits as in
III §1. By V §9 the limiting interval would therefore be
flat at zero, which we just excluded.

Use the tubes of III §1 on this compact family.
Finitely many prescribed positions of $G$ suffice
so each member contains one of them. For a limiting
trace this follows also directly since its only
possible exits from a tube are through the two
specified graph positions. At each such position
form the union of the members containing it. These
finitely many compact sets of diameter at most $2d$
cover $T$ near zero by first exit. Discard those
not containing zero and shrink the neighborhood.
The two traces of one remaining union containing
the given point and zero respectively give the
claimed chain.

Use this property to make arms with arbitrarily
small inner portions and outer portions avoiding
zero. For $T_B$ start with a chain from $0$ to some
$U_1\in T_B\cap G$ different from zero, using $T_B$
itself. Given a chain from $0$ to $U_k$ with internal
joins in $G$, realize it by genuine paths with those
shrinking joins. On it take a last passage from radius
$\delta$ to $2\delta$, with the entire following
tail outside radius $\delta$. Take $2\delta<|U_k|$
small enough that the chain property applies up to
that distance with $\epsilon=2^{-k}$.
The passage in this band contains in the limit a
nontrivial trace, since the number of genuine pieces
is bounded. Choose $U_{k+1}\in G$ on it. The tail
from a visit approaching that point to $U_k$ gives
a chain $L_k$ avoiding zero by a positive distance.
Use the chain property to start the next step
from $0$ to $U_{k+1}$ inside $B(0,2^{-k})$.

Take all choices in the original ultrafilter. At any
step the actual pieces of the new short chain are
available on these indices since every chosen trace
is in the common trace family. The limiting supports
of $L_k$ lie in $T_B$ and tend uniformly to zero
as $k\to\infty$. Every fixed finite string of these
chains from larger to smaller indices is realized
with bounded numbers of shrinking joins in $G$.
Repeat on $T_C$. Define $\alpha$ as the maximum of
the limiting direction angles on $L_k$ in the first
chain as $k\to\infty$, and $\beta$ as the minimum in
the second. Use $p,q$ for the respective unit vectors.
The angles are in $[0,\pi/2]$. Their extrema are
approached by positions on arbitrarily late links,
available as pins. A pin means choosing an actual
parameter with that limiting position. No new join
is required there.

### 5. Contacts of opposite parity

We give the disk argument in detail. It uses the direction
field of [the branching argument](branching.md), Part VI §8,
but the contacts are on the limiting support of $Z_i$ and
the intervening path comes from the other copy.

For unit vectors $u,v$ in the closed quadrant and nonzero
$R$ there put
$$
              w(u,v;R)=
       \frac{u(R\cdot v)+v(R\cdot u)}
             {|u(R\cdot v)+v(R\cdot u)|}.
$$
At vanishing denominator $u,v$ are both the same direction
perpendicular to $R$, which we use as value. Continuity
holds there because the resulting direction always lies
between $u,v$. Its angle is nondecreasing in each angle.
For positive scalar products divide the numerator by
$(R\cdot u)(R\cdot v)$ and use monotonicity of the tangent
relative to the direction of $R$, then take limits.

Put $W(R)=w(p,q;R)$. Use positively oriented orthonormal
coordinates $(x,y)$ with first axis the bisector of $p,q$,
and $k=\tan^2((\alpha-\beta)/2)$. When $k>0$, $x$ is
positive in the punctured closed quadrant and $W$ is
the unit normalization of $(x,-ky)$. When $k=0$, $W$
is the constant first unit vector. Thus it is smooth
near the punctured closed quadrant with first integral
$$
                        U=x^k y\quad(k>0),\qquad U=y\quad(k=0).
$$

The fixed open disk of odd parity in §3 lies in the open
quadrant. Indeed the limiting support is in the closed
quadrant and one can join any exterior point to infinity
outside it. Choose a point of the disk with $U\ne0$.
The forward trajectory of $W$ from there becomes unbounded
since its original coordinates are nondecreasing with
unit speed in the quadrant. The backward trajectory
leaves the closed quadrant away from zero. For $k>0$
use $x^k y$ constant and nonzero, so in backward motion
$x$ decreases and $|y|$ increases, and a quadrant edge
is crossed before $x=0$. For $k=0$ use the parallel
straight trajectories. Continue a little past the edge
using the smooth field. We thus have a fixed compact
trajectory from just outside the quadrant to the odd point
and onward to the unbounded complementary region, avoiding
zero by a positive distance.

Choose $t$ so small that the short closing chord of
$Z_i$ stays well away from this trajectory, with the
odd winding assertion of §3 in force. Keep this $t$
fixed. Record the winding parities of the closed $Z_i$
off $F_t$ and the limiting chord in the ultrafilter.
They are locally constant there by straight-line
comparison. Each of the two sections of trajectory
meets $F_t$ by change of parity.

On each section slide disks in the direction **$-W$**.
Use centers $h(s)$ moving at unit speed and radii
$r(s)=r_0e^{-Cs}$ with $r_0$ sufficiently small and
$C$ greater than a derivative bound for $W$ on a
neighborhood. At the first touch $V$ on $F_t$,
the open disk still misses $F_t$ and has the
starting parity. The derivative of $|h(s)-V|-r(s)$
at that instant is nonpositive. Thus
$$
      N\cdot W(h(s))\le -Cr(s),\qquad N=(V-h(s))/r(s).
$$
Hence $N\cdot W(V)<0$. We obtain contacts $V_0,V_1$
with normals $N_0,N_1$ and different disk parities.
They are distinct since otherwise $V+\epsilon W(V)$
would be inside both disks for small $\epsilon>0$.
Use §3 to choose $Y_i$ with ends tending to these
contacts.

At either contact $V$ with normal $N$, one arm
admits arbitrarily small pins such that for all
positions of a sufficiently short other arm,
$$
   R\cdot(B-C)=0\quad\Longrightarrow\quad
       N\cdot(B+C)\le-\kappa(|B|+|C|),                       \tag{3}
$$
with fixed $\kappa>0$ and $R$ in a fixed
closed-quadrant neighborhood of $V$. At equal
projection the sum has direction $w(u,v;R)$
for the actual directions of the two positions,
including the case of both projections zero.
At $R=V$ fixing $u=p$ and varying $v$ over its
limiting directions gives directions weakly above
$W(V)$ in angle, while fixing $v=q$ and varying
$u$ gives directions weakly below. On at least
one of these closed ranges the scalar product
with $N$ is strictly negative throughout, by the
quadrant width and $N\cdot W(V)<0$. Choose pins
approaching the indicated extreme. Continuity
and compactness, with $|B+C|\ge(|B|+|C|)/\sqrt2$,
give (3).

### 6. The local box

Parametrize $Y_i,Z_i$ on $[0,1]$ with variables $r,s$.
Use two short arms $B_i(b),C_i(c)$ of §4, parametrized
in the outward order on $[0,1]$. The four positions on
the original side, except at shrinking joins, are
$-Y_i,Z_i,B_i,C_i$. Suppress the indices. The rhombus
tests are
$$
                H_1=Z-Y-B-C,\qquad H_2=(Y+Z)\cdot(B-C).
$$
Use also the deformation
$$
          H_1^\lambda
           =Z-Y-(1-\lambda)(B+C)-\lambda\epsilon n(r),
                  \qquad 0\le\lambda\le1,                    \tag{4}
$$
where $n$ is a continuous path of unit vectors in the open
quadrant with $N_h\cdot n(h)<0$ for $h=0,1$, and $\epsilon$
is sufficiently small and positive. Such a path exists
by $N_h\cdot W(V_h)<0$. The first diagonal $Y+Z$ stays
away from zero since $F_t$ avoids zero and both limiting
supports are in the quadrant.

Choose the outer link indices of the arms sufficiently
large, in particular for (3) and for the next corner
test. The outer end positions now have fixed positive
norm. Use (3) at $V_0,V_1$ to select one pin at each
end. The choices can be made arbitrarily far into the
tails of the respective arms after the outer links have
been fixed. They can be taken interior by retaining
further links on either side.

Convert the two arm variables into a square $w,v\in[0,1]$
as follows. If the pins are on different arms, name the
arms so that they are $b_0$ for $V_0$ and $c_1$ for
$V_1$. At $w$ use the segment
$$
                        (1-w)b/b_0+w c/c_1=1
$$
in the unit square of $b,c$, traversed linearly in $v$
from smallest $b$, largest $c$ to the other end. If
necessary choose the parametrizations to give the selected
pin parameters fixed interior values. When the two pins
are on the same arm call it $B$, take $b$ interpolated
linearly between their parameters as $w$ goes from zero
to one, and put $c=1-v$. In that case choose pins with
distinct limiting positions. In the different-arm case
choose the second pin so small relative to the first
that the two pinned **positions** cannot occur together
at a limiting root of $H_1,H_2$. Indeed at a limiting
vector root $(Y+Z)\cdot B\ge |B|^2$, whereas
$(Y+Z)\cdot C=O(|C|)$. In particular no root can
belong to both $w$ faces even when only limiting
positions are recorded.

Here are the boundary tests, always for limiting data.
All strict exclusions give the corresponding exclusions
at the actual indices in the ultrafilter.

* At $s=0,1$ the position $Z$ tends to level $\ell=t$.
  Thus (4) cannot vanish, since $\ell(Y)\ge t$ and
  the added displacement has strictly positive $\ell$.
* At $(r,w)=(0,0),(1,1)$, if both tests vanish use
  (3) with $R=(Y+Z)/2$, close to $Y=V_h$. The
  displacement $D'=(1-\lambda)(B+C)+\lambda\epsilon n(r)$
  is nonzero and $N_h\cdot D'\le -\kappa'|D'|$ with
  some fixed $\kappa'>0$. Thus $Z=V_h+D'$ is inside
  the indicated contact disk for sufficiently short
  arms and small $\epsilon$, contradicting $Z\in F_t$.
* At $v=1$, $H_2$ is strictly positive at zeros of
  (4), and at $v=0$ strictly negative there. To see
  the choices giving this, let $\nu>0$ be a lower
  bound on both components of $n$. At a limiting vector
  root,
  $$
       (Y+Z)\cdot B\ge
                (1-\lambda)|B|^2+\lambda\epsilon\nu |B|,
  $$
  and similarly for $C$. For different pinned arms,
  at $v=1$ either $b=1$ with $c\le c_1$ or $c=0$
  with $b\ge b_0$. In the former case the whole $C$
  tail is arbitrarily small relative to the displayed
  positive bound at the outer end of $B$, by selecting
  the pin far enough in the tail. In the latter case
  the $B$ portion from the pin out is now bounded
  away from zero by §4, independently of all further
  inward links. End the $C$ string inward so late that
  $C(0)$ is sufficiently small relative to this bound.
  At $v=0$ use the reverse choices with the arms
  exchanged. For pins on the same arm the portion
  between pins is arbitrarily small relative to the
  bound for $C(1)$ and, once selected, has a positive
  lower norm bound. Use this to choose $C(0)$ small
  enough for the other sign.

The choices use $\epsilon$ fixed before the pins.
At the fixed box both finite strings have a strictly
positive lower norm bound.

### 7. The two degrees

At one box take the compact limit of the roots of
$H_1,H_2$ with all four positions and the III §2 records
of $Y_i,Z_i,B_i,C_i$ on their full intervals. Also include the
limiting data from the individual faces. The subspaces
obtained from each face are closed. We do not add the
raw box variables to the data. Prescribe negative sign
on the limits from $w=0$ or $r=1$ and positive sign
on the limits from $w=1$ or $r=0$.

These prescriptions cannot meet in the recorded space.
Indeed the two $r$ ends have distinct positions. The
two $w$ faces cannot meet by the pin choices. A value
at an $r$ end meeting the opposite prescription at
a $w$ end would give precisely the excluded corner
positions, since the corner exclusion used only $Y=V_h$
and the indicated pinned position on one of the arms.

Degenerate limiting roots have $B=C$. By (2) this
common position is in $D_*$. On any connected component
it is constant, since by III §3 using the arm records
a nonconstant projection would put a nontrivial
trace in $D_*$. In particular a component cannot meet
both $w$ faces. If a component meets an $r$ face and
a $w$ face whose prescriptions are opposite, the same
fixed arm positions again violate the corner exclusion.

A degenerate component cannot meet both $r$ faces
either. Its projection to the records on $Y_i$
would be compact connected and contain the limiting
records of **both ends** of that path. By III §2 its
physical projection would contain the entire limiting
image $F_t$. But $Z=Y+2B$ on this component, with
fixed nonzero $B$ and $Z\in F_t$. This gives
$$
                        F_t+2B\subset F_t ,
$$
impossible for a nonempty compact set.

Fix a box with the preceding exclusions. Clopen
separation gives a continuous choice of signs on
the degenerate part extending the face prescriptions
there. Combine with the prescriptions on all the
closed face data. Outside small neighborhoods of
these signed sets the remaining limiting data have
positive area in absolute value. Every such limit
uses a shrinking join at one of finitely many
positions of $G$ in one of the four actual slots. Indeed
all other roots would be genuine rhombi of area
bounded below. The reflected slot is interpreted
as $-Y$ here. The extension argument of §1, allowing
either orientation and without a cyclic action, gives
a continuous scalar fourth test nonzero on all the
limiting data with the prescribed face signs. Thus
at the actual indices in the ultrafilter the mod-two
degree of the four tests in the box is zero.

Replace the fourth test linearly by $w-r$. At roots of
the first three tests on the boundary this respects the
prescribed strict signs, so the degree is unchanged.
Apply (4) through $\lambda=1$. Boundary clearance follows
from §6 since at $w=r$ the only $w$ or $r$ faces involved
are precisely the tested corners. Next replace $H_2$ by
$2v-1$ using its signs on the $v$ ends. Eliminating the
two linear equations leaves the planar degree of
$$
                       Z_i(s)-Y_i(r)-\epsilon n(r)
$$
on the unit square. Inside this last computation one may
close $Z_i$ by the short chord between its two ends.
Indeed the chord has $\ell=t+o(1)$ and
$\ell(Y_i+\epsilon n)$ stays strictly above $t$ with margin. The added rectangle
has no zeros and the boundary degrees add. Now the
two $s$ faces cancel and the two $r$ faces count the
windings of the closed $Z_i$ at the two perturbed
endpoint positions. They lie in the respective contact
disks, hence have different parities. The planar degree
is one modulo two for the actual indices in the
ultrafilter. This contradicts the first degree and
proves Theorem 1.

## V. Midpoint tests on arcs

For a compact collapse limit $K$ we continue to work without any
enclosed disk. A **test** at $M$ uses two simple arcs in $K$ giving
odd degree modulo two for
$$
                           A+P=2M                             \tag{2}
$$
on a parameter rectangle with boundary clearance. Require $|P-A|$
bounded below at all roots and the directions of $P-A$ there inside a
given open angular interval of width less than $\pi$, with strict
margin. These requirements persist for nearby centers. A **chart**
uses genuine polygonal portions for the two contacts with the same
properties on a fixed open ball of centers. For a chart the bounds
must be uniform along a subsequence. By shrinking open sets we can
use closed angular windows as in
[Continuation, §6](continuation.md#charts).

Our first conclusion is that every simple arc in $K$ has a continuous
graph in every open subarc, in suitable coordinates. The second,
proved with Part VI, is that every nontrivial trace contains
Lipschitz graph arcs in every relatively open part. For both we must
transfer tests to charts even on arcs not followed in one pass along
the curves.

Recall the empty interior theorem of
[the limits note](limits.md). By Parts I and II §4 a simple
arc in $K$ can be approximated in parametrization to any fixed
accuracy by a finite chain of genuine paths and straight joins
shrinking to fixed positions. This does not require goodness of the
joins. At a nonflat point use the stars of small traces from the
separated subarc theorem, and at a flat point use the straight line
there. Discard limiting singleton pieces, absorbing them into joins.
At each accuracy take a subsequence fixing all limiting supports and
ends. The same argument applies with any restricted family of genuine
passages for which we have the stated approximations.

### 1. A translation observation

We first recall a general fact about planar arcs.

Use a local topological disk straightening the arc into an interval,
with complementary sides called positive and negative. Such disks
exist by the planar Jordan arc theorem. If nonzero translates of
a fixed open arc segment by vectors $v_i\to0$ lie in the closure
of the positive side, a smaller subarc is a graph over a line.

In fact take a smaller straightening disk with compact closure
meeting the arc only inside the translated segment's original
parameter interval. Translation by $-v_i$ takes its negative
half into the negative side of the original disk for large $i$.
The translated half misses the arc and contains the translate of
a fixed interior point. Consequently translation by $v_i$ takes
positive points in a still smaller compact neighborhood to positive
points. They cannot hit the arc either by openness. Restrict to
a small Euclidean ball in this last neighborhood and pass to
$v_i/|v_i|\to v$. Iteration of the two inclusions and closure show
that closed positive-side points can move along $v$ and closed
negative-side points along $-v$ within this ball. Two arc points
on a line parallel to $v$ thus have the entire intervening segment
on the arc. Either there is a straight segment or the projection
normal to $v$ is injective on a smaller subarc, as desired.

Now let $S$ be a simple arc containing no graph subarc and $T$ a
nontrivial continuum containing zero. Then $S+T$ has interior even at
some points of $S$, that is,
$$
                     S\cap\operatorname{int}(S+T)
                              \ne\varnothing .                 \tag{1}
$$

Suppose otherwise. Use a small straightening disk about an interior point and
work on a smaller open subarc $S_0$ inside it. Retain a
sufficiently small nontrivial subcontinuum of $T$ through
zero so that $p-T$ lies inside the disk for all $p\in S_0$.
Use the component through zero in a small closed ball, which
meets its sphere by boundary bumping. For any $p\in S_0$,
$p-T$ must be on one closed side of $S$ within the disk.
Otherwise all nearby $q-T$ meet both strict sides, hence
meet $S$, giving interior at $p$. If any one such translate has
a strict witness on one side, all translates with $p$ in
a smaller open subarc are on that same closed side. If
there is no witness, either side works. Thus translations
of a fixed open subarc by a sequence of nonzero vectors
tending to zero all stay on a single closed side. The preceding lemma gives a graph subarc, a contradiction.

In particular a nontrivial translated and scaled copy of
any subarc of $S$ added to any nontrivial continuum cannot
lie in $K$. Also, if such a copy lies on the common boundary
of two disjoint open sets, its translates by $T$ cannot
all avoid one of those open sets, since at the original
points there can be no interior in their union of translates.

For a continuous graph $J$ the corresponding sum rule is simpler. If
$T$ is a nontrivial continuum and $2J-T$ has empty interior, $J$ has
a straight subinterval. Indeed translate $T$ so that it contains zero
and take a sufficiently small nontrivial subcontinuum through zero by
boundary bumping. Write $2J$ as the graph of $g$. Over an inner
interval of abscissas $x$ the values
$$
                      g(x+t_x)-t_y,\qquad t\in T ,
$$
form an interval. If two values differ this persists on an open
interval, giving interior. Otherwise $g(x+t_x)-g(x)=t_y$ for every
$t$ there. The first coordinates of $T$ cover a nontrivial interval
from zero since each determines the second. Thus small increments in
one direction are independent of the starting point. Continuity and
addition give linearity. In fact the small continuum used in the
argument is then contained in a parallel line. In particular when the
available $T$ are nonstraight initial supports we can work with
arbitrarily short such supports even if $J$ is straight.

### 2. The only obstruction at a join

Suppose a test works uniformly on a nonempty relatively open patch of
a compact set $R\subset K$ without isolated points. In this section
the two contacts need only be continuous paths admitting finite chain
approximations as above. One can also work directly on two chains
having the indicated degree, separation, boundaries and direction
margins throughout the patch. Work over a smaller patch with compact
closure retaining the strict margins, first approximating to high
enough fixed accuracy to keep them. Take limits on one subsequence
for the supports and ends of the genuine pieces. If one has equal
limiting ends and positive diameter, subdivide at a visit with a
different limit.

Assume for each nonempty relatively open part $J$ of this patch and
each nontrivial limiting initial support $T$ at an end of a piece
that $2J-T$ has interior. It suffices to use initial portions stopped
at a sequence of radii tending to zero. Then one of the following
holds.

* A chart occurs at a point of the patch in the prescribed direction
  range, on some subsequence.
* At a join $a$ two incident initial supports $T_1,T_2$ through $a$
  give **opposite colors** against one piece of the other path. On a
  smaller relatively open patch $J$ both $2J-T_j$ lie in one disk and
  each misses the other color. The overlap of the two sums is
  contained in the opposite limiting support $F$ and thus has empty
  interior.

We give the proof, including the precise meaning of the colors.

#### The colors of a single endpoint

Take any two genuine pieces from opposite chains. Denote the second limiting support by $F$. Fix one limiting end $a$ of the first path. Omit the finitely
many centers for which $2M-a$ is an end of the second path.
Locally near $2M-a$ choose a disk $D$ whose closure misses
the latter ends. Close the second paths in the complement
of $\overline D$ and take winding parity on $D\setminus F$.
On a subsequence the parities stabilize at every such test,
giving a locally constant bit $c$. Indeed use a countable
dense set and small closed disks missing $F$. Only differences
matter, so the choice of closures is immaterial. Take a
countable family of such disks covering the complement of
the two ends with this property, and do so for both path
roles. An intersection count modulo two with a path inside
$D$ going between points off $F$ is the difference of the
two endpoint bits. This is the usual intersection form of
winding parity, also valid after small generic perturbations.

For a sequence of radii tending to zero take, from the $a$
end, initial portions stopped at first exit of the ball of
that radius centered at $a$. Use small radii so this exists.
Pass to limits for the supports $T$ of all these portions.
Each is a nontrivial continuum containing $a$. Make the
same choices for all four ends.

Suppose no chart as in the first alternative exists on any
subsequence. At any center in the patch a whole reflected short
initial portion confined strictly to the disk cannot meet both bits
on its limiting support. Otherwise trim between two strict witnesses.
The resulting path gives odd intersection parity with the genuine
opposite piece and has uniform boundary clearance, since the
witnesses are away from $F$ and the disk misses the opposite ends.
This gives the excluded chart.

Choose a center $M$ in the patch with these properties.

* No two opposite ends sum to $2M$. Include joins and both outer
  ends.
* Every chosen initial support at each end has a limiting position
  whose reflection in $M$ misses the entire union of opposite
  supports.

This follows from Baire. Each failure in the second condition is
closed and nowhere dense by the sum assumption and empty interior of
$K$. Choose for each end against each opposite piece a disk around
the reflected end from the given countable family. At a common join
use the same disk and closure against a given opposite piece for both
incident pieces. Take the initial portions short enough that their
reflections are strictly inside the disks. Choose them disjoint in
parameter for the two ends of one piece. By the first condition no
two initial portions from opposite chains meet after reflection of
one of them. Keep all these margins at nearby centers.

#### Counting the intersections

Trim each initial portion at a visit approaching its chosen witness
in the second condition. Each product of trimmed pieces has boundary
clearance and therefore even degree for all late indices at $M$ and
nearby centers. Odd degree on a subsequence would give a chart.

Move the center to a sufficiently close fixed $M'$ at which all
original joins after reflection miss $K$. This is possible by empty
interior. Keep all witness colors. The total degree remains odd.
Restore the omitted portions against the whole opposite pieces. There
are no omitted-pair intersections or intersections at the shrinking
joins. At an outer end the contribution is zero by boundary
clearance, taking the initial portion sufficiently short. At an
internal join and against a fixed opposite piece the bit at $2M'-a$
occurs twice and cancels, so the contribution is the sum of the two
witness bits modulo two. These calculations hold with either path
role. Odd degree therefore supplies opposite witness bits at some
join.

Each strict witness persists throughout a relatively open
neighborhood $J$ of $M$ on the center set. The impossibility of both
bits on one reflected initial portion now gives the second
alternative.

### 3. Lifting over an arc containing no graph subarc

For centers on such an arc the sum condition follows from §1. The
second alternative in §2 is impossible. Indeed $2J-a$ lies on the
common boundary of the two colors. For each side of the join and
arbitrarily short initial supports on it, the sum condition gives
strict witnesses in every relatively open center subinterval, since
otherwise the sum is contained in $F$. The color must be the one
already assigned to that side. Taking the initial supports
arbitrarily small proves the common boundary assertion.

Apply (1) to a smaller arc in $2J-a$ and to $a-T_1$. At a point of
that arc the sum must have interior, although it misses one of the
two colors. This is impossible. Thus every test over the arc gives a
chart with center on the arc.

### 4. Charts in every direction

Suppose $S\subset K$ is a simple arc with no graph subarc.
In every nonempty open subarc and for every prescribed open
cone of directions we shall get a chart with center on that
subarc and direction in the cone. We can reverse the two
contacts, so it suffices to control the unoriented line.
All uses can be on successively further subsequences since
the fixed family of traces used in the approximation survives.

We give the three-pass argument for use here and in §8. Write $z,t$ for the coordinates
along a direction in the cone and its positive normal. Choose
the direction so that on every compact parameter interval
with rational ends the maximum and minimum of $t$ are unique.
Indeed the convex hull of each such arc has only countably
many nontrivial support segments.

Nowhere on the subarc can $t$ be monotone. Trim a rising
portion to start at its unique minimum and end at its unique
maximum by taking a first hit of the upper level and a last
previous hit of the lower. Choose an ordered pair $s_1<s_2$
on this portion maximizing the positive drop $t(s_1)-t(s_2)$.
Set $b=t(s_1)$ and $a=t(s_2)$. Both parameters are interior.
Take $s_0$ to be the last preceding visit to $a$ and $s_3$
the first subsequent visit to $b$. These visits exist by
the strict global extremes. The three consecutive subarcs
$A,M,P$ run strictly between the levels except at their ends.
For additional equalities at level $b$ before $s_2$ or
at level $a$ after $s_1$, maximality of the drop and the
rational-interval choice exclude repetitions. The two outer
arcs are disjoint crossings of the strip. Consequently their
ends have the same left-right order on both walls by plane
separation. Reflect $z$ if necessary to put $A$ first.

Shorten the middle arc slightly at both ends. On the product
of the three intervals consider
$$
              t_A=t_M=t_P,\qquad z_A+z_P=2z_M .
$$
The degree modulo two is odd. At the first end of the middle
arc the last difference is positive when the levels agree,
by compactness since at $s_1$ we would have $A=M$ and $P$
strictly farther right. At the second end it is negative.
Interpolate this difference to a function of the middle
parameter alone with the same strict end signs. The other
two equations have opposite face signs on the two outer
intervals. This proves the degree assertion.

Equivalently use (2) and $t_A=t_M$. Every root has
$P-A$ parallel to the chosen direction and nonzero. Near
a root use a straightening disk for the simple arc of $P$.
In small open parameter neighborhoods for the three slots,
$2M-A$ cannot meet both strict sides as $A$ varies at
fixed $M$ if there is no chart. Otherwise trimming $A$
between two such positions and using a longer crossing
of the disk on $P$ gives an odd degree in (2), persisting
over a small subarc of centers. Choose the neighborhoods
so the direction and separation requirements hold, and
use §3 to obtain the desired chart.

In the absence of a chart the same weak side is fixed
locally in $M$ as well. Indeed if there is a strict witness
it persists on a smaller interval. Otherwise a whole
nontrivial subarc reflects into the arc of $P$, and
arbitrarily small nonzero translations of that reflected
subarc each stay on a single closed side. Take a sequence
with common side and use the one-sided translate lemma
as in §1. This would give a graph subarc.

Thus each root has a local side prescription, with strict
witnesses in arbitrarily small neighborhoods. Use one
straightening homeomorphism about the arc of $P$ to
compare the prescriptions. The compact zero set splits
into two disjoint compact parts according to the side
since the strict witnesses give consistency. In the vector
equation (2) push $P$ to the opposite strict side in
straightened coordinates by a continuous small amount
positive at every old zero and supported in the respective
disjoint neighborhoods in the parameter product. There
can now be no zero where the shift is positive, and all
previous zeros were moved. The shift fixes the boundary.
This contradicts odd degree, proving existence of the chart.

### 5. Two directions suffice

A chart in directions within $.01$ in unit vector of $e$ has the
following consequence. If the limiting ends of a genuine passage in a
compact subball satisfy
$$
 \begin{split}
             e\cdot(X_--Y)&<-.01|X_--Y|,\\
             e\cdot(X_+-Y)&> .01|X_+-Y|
 \end{split}                                                  \tag{3}
$$
for $Y\in K$, the passage must approach $Y$. For an arbitrary closed
window replace these inequalities by strict bracketing for every
vector of the window. This and the following stronger form are proved
from the degree test alone in
[Continuation, §6](continuation.md#charts).

**Two charts.** At any point of overlap of two genuine charts on the
same subsequence with disjoint closed direction windows modulo $\pi$,
$K$ is locally covered by four Lipschitz graphs. In particular every
nontrivial continuum in the smaller ball contains a Lipschitz graph
arc free in $K$.

Apply §4 first in a small cone and then in a disjoint projective
cone, restricting to a subarc in the first chart ball. The overlap
contains a nontrivial subarc, contradicting absence of graph subarcs.
This proves that every open subarc of every simple arc contains a
continuous graph.

### 6. Graphs in traces

**Theorem.** Every nonempty relatively open part of every nontrivial
trace $R$ contains a Lipschitz graph arc. This applies to $K$ itself.

We prove the stronger patch theorem of Part VI below. Here we prepare
its local setup. Fix a realizing sequence for $R$ and a subsequence
with a fixed limiting compact family of its subpassages. Call these
**restricted traces**. In an open patch of $R$ with no nontrivial
straight restricted trace, smaller open sets will always have
closures inside this patch.

Such a patch and the restricted traces there are locally connected.
Indeed at each small scale the stars of Part II §1 cover a
neighborhood of every point since a separated limit would be a
straight restricted trace. Use stars for the corresponding restricted
family. Discard the finitely many stars not containing the point and
shrink the neighborhood. We get connected neighborhoods of
arbitrarily small diameter. First exit gives nontrivial restricted
traces in each small ball. Such traces are locally connected continua
and contain simple arcs by the Hahn–Mazurkiewicz theorem and loop
removal. The simple arcs have the finite-chain approximations used
above with just these passages, so §§1–5 supply continuous graphs in
every open part.

In particular the sum condition of §2 holds here. Indeed choose one
graph subarc in each open part. Against it use §1 with arbitrarily
short initial supports of the chains, each a nonstraight restricted
trace.

### 7. Lifting on graph patches

**Transfer lemma.** Suppose every nonempty open part of a center
patch in $R$ contains a continuous graph arc, but no open part lies
in a simple arc. Here and below open means relatively open. Assume
one of the following.

1. The graph arcs can always be chosen without straight subintervals.
2. All the initial supports in the chain approximation, including
  arbitrarily short ones, are nonstraight.

Then a test over the patch gives a genuine chart centered on the
patch in its prescribed range, on a subsequence. For two tests at one
point in disjoint closed windows modulo $\pi$, lift successively,
each time restricting to a patch in the preceding open ball. This is impossible by §5. Four
closed graphs would cover a neighborhood on the center set. One
would contain an open part.

Indeed the sum requirement of §2 follows from §1. If the second
alternative of §2 occurs, write $1,2$ for the two colors and $D$ for
the disk. Take a graph interval $J$ of centers in the smaller patch
of the alternative, without straight subintervals in case 1.

$$
                  2J-T_j\subset D,\qquad
                  2J-T_j\text{ misses bit }3-j .             \tag{4}
$$
There is a neighborhood of a nontrivial subarc of $2J-a$
in which the whole region strictly above this graph
misses one bit and the region strictly below misses
the other.

To see this use coordinates in which $2J-a$ is the graph of $g$.
Replace each $T_j$ by a sufficiently short nontrivial initial support
from the same end. These are subsets of the original supports by
taking first exits from concentric balls. On an inner open interval
of abscissas the range
$$
             \{ g(x-t_x)+t_y : t\in a-T_j\}
$$
for each restricted continuum is an interval containing
$g(x)$. On a dense open set of abscissas it also contains
some other value. Otherwise the increment argument of §1 forces both
a straight subinterval of $J$ and containment of the chosen initial
support in a line. Each contradicts the corresponding hypothesis.
Choose a common such abscissa for both supports. The ranges cannot
extend strictly to the same side, since then by continuity the sums
in (4) would overlap on an open set. Their overlap lies in $F$, which
has empty interior. Strict extensions on opposite sides give the two
strips by continuity.

Now use the original incident supports again. All their selected
witness colors persist in a neighborhood of the corresponding center
subarc. Choose a center of $R$ in this neighborhood off the graph. In
a smaller open patch about that center $2M-a$ lies in one of the
strict strips, say missing bit $j$. Take an initial support on side
$j$ so short that it reflects entirely inside the strip over a still
smaller patch. Some center of that patch reflects a point of this
short support off $F$ by the sum property. This gives bit $3-j$, but
its longer initial support already has a witness of bit $j$. Trimming
as in §2 gives the desired chart.

### 8. A dichotomy for arbitrary continuous graphs

This is a statement about functions alone. In any open graph interval
there is a subarc, written in suitable graph coordinates as $y=f(x)$,
on which one of the following occurs.

* It is affine or strictly convex, allowing reflection.
* There are two tests at the same graph center obtained by **changes
  of sign in the half-width**, with disjoint closed direction windows
  modulo $\pi$.

Use the notation
$$
 D(p,h)=f(p-h)+f(p+h)-2f(p),\qquad
 s(p,h)=\frac{f(p+h)-f(p-h)}{2h},\qquad h>0.
$$
Take $p\pm h$ interior throughout the test. Opposite strict signs of
$D(p,a),D(p,b)$ at $0<a<b$ give such a test at $(p,f(p))$. Use $A$
over $[p-b,p-a]$ and $P$ over a slightly enlarged $[p+a,p+b]$. The
horizontal equation leaves $D(p,h)=0$, with the two strict signs
giving the odd degree. The slopes at the roots are $s(p,h)$. Any
strict bounds on these slopes persist on a small center interval by
compactness.

Suppose neither alternative holds. Then in **every** open interval
there is a change from negative $D(p,a)$ to positive $D(p,b)$. Indeed
absence of positive values gives concavity and hence strict concavity
since there is no affine subarc. A positive witness with no upward
change forces nonnegative second differences for every smaller width
throughout a neighborhood, giving convexity. Likewise every interval
admits a downward change.

#### A slope bound from one crossing

Set $g=f-Lx$ for any real $L$. We claim that if $g$ has a strict
upward crossing, there is a test with all root slopes strictly above
$L$. More precisely, $g$ is strictly below $g(p)$ immediately to the
left of $p$ and strictly above immediately to the right. The test can
be found in any neighborhood of that crossing. If $g$ is
nondecreasing on any subinterval there, it is strictly increasing
there and any sign change inside it works.

Otherwise take a radius $r$ of the strict comparisons
at $p$. On the left there are decreasing pairs tending
to $p$. Take the first maximum on the interval from
$p-r$ up to the latter point of each pair. These
record points approach $p$, by strict comparison and
compactness. They have positive left increment for
all widths up to $r/2$, and strictly negative second
difference for sufficiently short widths. If this
weak negative sign fails up to $r/2$, we have the
desired test since the left increment stays positive.
On the right use decreasing pairs and last minima
from the earlier point of the pair to $p+r$. These
approach $p$ with positive right increment and imply
the reverse weak sign. Thus in the absence of a test
$D(p,h)=0$ for $0<h\le r/2$. At the right records
$p+\delta_i$ the positive sign now gives
$$
 g(p+h+\delta_i)-g(p+h-\delta_i)
               \ge 2(g(p+\delta_i)-g(p))>0
                 \quad(r/8\le h\le r/4).
$$
Iteration in steps $2\delta_i$ and continuity give
a nondecreasing interval, contrary to the case under
consideration.

#### When no Lipschitz graph occurs

Suppose no Lipschitz graph subarc in any coordinates is available. In
every interval ordinary secant slopes are unbounded above and below.
A one-sided bound confines oriented chords to a cone strictly
narrower than a half-plane, giving a Lipschitz graph after rotation.
Fix one test and work on a smaller open center interval on which its
slopes stay strictly between $-L$ and $L$, for some $L>0$. No test
within this interval can have all root slopes above $L$ or all below
$-L$, since that would give the second alternative. By the crossing
argument neither $g=f-Lx$ nor $-f-Lx$ has a strict upward crossing
here.

At an arithmetic triple $(p,h_0)$ where both increments
of $g$ are strictly positive, all nearby root slopes exceed $L$, so the sign of $D$ for
fixed first coordinate is weakly constant locally as
$h$ varies. If it has any strict witness at $p$ near
$h_0$, the sign holds on a neighborhood of the pair.
Otherwise $D(p,h)$ vanishes on an interval about $h_0$.
On a smaller interval,
$$
 D(p+\delta,h)=g(p+h+\delta)-g(p+h-\delta)
                    -2(g(p+\delta)-g(p)).
$$
The first difference takes both signs for each sufficiently
small nonzero $\delta$, or iteration would give monotonicity.
Thus $g(p+\delta)-g(p)$ is nonzero and $D$ has the weak
sign opposite to it. To conclude that the weak sign
does not change across $p$ we must still rule out a
strict downward crossing there.

In fact
$$
           |g(p+\delta)-g(p)|/|\delta|\longrightarrow\infty .
$$
Otherwise take a sequence on which these ratios are at
most $C$. The weak sign gives a one-sided bound by $C$
or $-C$ for all the secant slopes of $g$ between
$p+h-\delta$ and $p+h+\delta$ on that smaller interval,
choosing the direction of the inequality on a subsequence.
Iteration in steps of $2|\delta|$ and passage to the
limit give a one-sided bound for all secants on an
interior interval, a contradiction. Therefore a strict
downward crossing for $g$ here would give the excluded
upward crossing for $-f(x)-Lx=-g(x)-2Lx$.
This proves local one-sidedness at the triple, with
strict witnesses arbitrarily close.

Apply the three-pass argument of §4 in coordinates
$t=f(x)-sx$, ordered by $x$, where $s>L$ is chosen
with the unique-extrema property as there. The level
function is nowhere monotone. Every root of the
three equations has both increments of $g$ positive.
In the equivalent equations
$$
       x_A+x_P=2x_M,\quad
       f(x_A)+f(x_P)=2f(x_M),\quad t_A=t_M
$$
the second difference is locally of one weak sign
on the first equation, by what we just proved.
As in §4 use the two disjoint compact sign parts and
perturb the second equation strictly farther in the
indicated direction at every root. This contradicts
odd degree and settles this case.

#### When a Lipschitz graph does occur

Use Lipschitz coordinates on such a subarc. Here any secant of slope
strictly above $L$ gives a point of strictly positive derivative of
$g=f-Lx$ between the ends, by absolute continuity. It thus gives a
strict upward crossing and a test with all root slopes above $L$. The
reversed version follows by reflection.

Consequently, if all root slopes at one test lie strictly between $L$
and $U$, **every secant** sufficiently near its center has slope in
$[L,U]$. A violating secant in the interval of persistence would give
two tests separated modulo $\pi$. In particular at a half-width $h$
in the common closure of the two strict signs for fixed $p$ we have
$$
                        f'(p)=s(p,h).                         \tag{5}
$$
Indeed take arbitrarily short intervals of opposite end signs about
$h$, with correspondingly narrow slope bounds.

#### An integral over half-widths

Only countably many centers $p$ can have $D(p,\cdot)=0$ on any
nontrivial interval. This uses only continuity and absence of affine
subintervals. Group centers by a common rational inner interval of
widths. For a convergent sequence of distinct such centers compose
point reflections about two close successive graph centers. On a
fixed inner interval the graph then has constant increments for
nonzero shifts tending to zero. Their quotients by the shifts are
bounded by iterating across a fixed distance and using bounded
oscillation. Take a subsequential limit of the quotients and iterate
along every shorter displacement. This gives an affine interval by
continuity.

For an upward change take a small open interval $J$
of centers with the two strict signs at fixed $a,b$.
Set
$$
 \begin{split}
 F(p,h)&=\int_0^h D(p,t)\,dt
         =\int_{p-h}^{p+h} f(x)\,dx-2h f(p),\\
 c(p)&=\min_{a\le h\le b} F(p,h).
 \end{split}
$$
All minimizers are interior. The function $c$ is
Lipschitz by the uniform bound on the Lipschitz constants
in $p$. Except at countably many $p$, $D(p,\cdot)$ has
no interval of zeros by the preceding paragraph. At each such nonexceptional $p$ any
minimizer belongs to the common closure of the two
strict signs, since otherwise $F(p,\cdot)$ would be
monotone across the minimum and constant on one side.
At differentiability points of $c$ there, fixing one
minimizer $h$, we obtain by (5)
$$
       c'(p)=\partial_p F(p,h)
            =2h(s(p,h)-f'(p))=0.
$$
Indeed $c$ is bounded above by $F(\cdot,h)$ with
equality at $p$. Thus $c$ is constant on $J$.

We have proved the representation
$$
       f(p)=\min_{a\le h\le b}
             \frac{1}{2h}\left(\int_{p-h}^{p+h} f(x)\,dx-c\right)
                   \quad (p\in J).                            \tag{2}
$$
The first derivatives in $p$ on the right before
minimization are $s(p,h)$ and have a uniform Lipschitz
constant. Subtracting a single sufficiently large
positive multiple of $p^2$ makes all the functions
concave. Their infimum is concave too. For a downward
change the maximum gives the reverse conclusion.
Taking the latter change in $J$ we obtain a nontrivial
open interval $J_1$ where $f$ is both semiconcave and
semiconvex. Thus $f$ is $C^{1,1}$ there. Explicitly
the one-sided derivatives from the two concavity bounds
exist and must agree, and the two bounds also give
a Lipschitz bound for this derivative.

Now choose a fresh upward change entirely inside
$J_1$, with center interval $J_2$ and corresponding
representation (6). At some $p\in J_2$ the second
derivative exists and is strictly positive. Otherwise
the Lipschitz derivative is nonincreasing, giving
concavity. At any minimizing $h$, comparing second
derivatives of $f$ and the touching upper function
in (6) gives
$$
      0<f''(p)\le \frac{f'(p+h)-f'(p-h)}{2h}
                       =\frac{D_h(p,h)}{2h}.
$$
The implicit function theorem gives a $C^1$ function
$h=h(p)$ of roots in a neighborhood, all with
$D_h>0$. At all of them (5) applies. Thus
$f'(p)=s(p,h(p))$ is $C^1$ on this neighborhood,
so $f''$ remains positive on a smaller interval.
This is the excluded strictly convex subarc. This proves the dichotomy.

### 9. A simple arc which is itself traced

We give a further consequence useful for isolating parts
of $K$. An arc of $K$ will be called free on a subinterval
if near that subinterval there are no other points of $K$.
A genuine passage along a graph which brackets a position
as in (3) proves more than mere membership in $K$.
Every nearby point of $K$ must lie on the graph, by the
single-chart test. A sufficiently short passage on the
graph over a fixed interval suffices, with arbitrary
backtracking in the approximations.

**Proposition.** If a nontrivial simple arc is a trace,
then every open subarc of it either contains a straight
interval or contains a free Lipschitz graph subarc.

We record a general **traversal rule**. If a simple arc is itself a
trace, take a homeomorphic parameter of the arc and extend it
continuously to the plane. On the approximating passage the position
differs uniformly by $o(1)$ from the point at the corresponding
parameter. For each inner parameter interval one can trim at the two
end values to stay within it and span it, in either orientation after
reversal. Thus every such subarc is a trace. Moreover a test using
any finite list of these arcs can be transferred to genuine portions.
First replace each position by its point at the extended parameter,
then interpolate the resulting scalar parameter to an affine
traversal fixing the ends. On a product of intervals the faces are
preserved, so all strict degree margins persist, even with
backtracking. The chosen portions can overlap in the original
polygon.

In the prescribed open subarc take a graph by §5. If there is no
straight interval, use §8. In its second alternative both charts lift
by the traversal rule. Their overlap gives the required free
Lipschitz arc by §5. Thus only strict convexity remains.

#### A strictly convex traced arc

Rotate, reflect and restrict so $f$ is strictly convex
with Lipschitz constant less than $.01$ on the interval.
This is possible near a differentiability point by
monotonicity of the slopes.

Every sufficiently close point $X=(x,y)$ strictly above the graph
over a compact inner interval is excluded from $K$. Indeed let
$B=\gamma(t)=(t,f(t))$ on a short interval centered at $x$. The
midpoint of $X,B$ has a unique chord with left and right contacts on
the graph near $x$. For $w=(x+t)/2$ the function
$$
                        f(w-h)+f(w+h)
$$
increases strictly in $h>0$. At $h=|t-x|/2$ it is less than $y+f(t)$,
and at a fixed small half-width it is greater by strict convexity and
compactness, taking the $t$ interval short enough and then $y-f(x)$
small enough. Thus the contacts straddle $x$ strictly. On two fixed
graph intervals to the left and right of $x$ the midpoint equations
have odd degree with uniform clearance by horizontal elimination.

At the two $t$ ends $B-X$ has opposite strict signs against every
chord direction so obtained, by the small slope and small depth. Use
the argument of §5, interpolating the perpendicularity test to an
affine function of $t$ with those end signs. This gives odd degree on
the three intervals. The traversal rule transfers it to genuine
positions, with $X$ fixed in the limiting sense. Both diagonals are
bounded away from zero, contradicting collapse.

Suppose a position $X=(x,y)$ of $K$ is sufficiently close
strictly below the graph. There are two representations
$$
             X=2\gamma(t)-\gamma(v),\qquad v=2t-x ,
$$
one for $t<x$ and one for $t>x$. Indeed $2f(t)-f(2t-x)$
is strictly increasing before $x$ and strictly decreasing
after it by strict convexity. Both choices vary continuously
near $X$, with all parameters inside the original graph
interval, by taking the depth sufficiently small over a
compact inner interval.

Take a small nontrivial trace through $X$ in this region,
by first exit. At least one of the two functions $t$ must
vary on it. Otherwise the trace lies on two different
translates of the negative of the graph. These have
at most one intersection, by strict monotonicity of
increments at each fixed nonzero displacement. Choose an
interior value $t_*$ of the varying range. Use a genuine
portion of the approximating path to this trace between
visits with limiting values on opposite sides of $t_*$.
Reflection about $\gamma(t_*)$ then puts the ends strictly
on opposite sides of the graph near the corresponding $v$,
by the same strict monotonicity in $t$. The whole reflected
path stays over an interior interval there by the choice
of a small trace. Use the genuine traversal of the graph
there to get a chart by odd intersection degree. The
direction is nearly horizontal, since at roots it is the
direction of the chord between $t_*$ and $v$, and all
positions can be kept a fixed distance apart by restricting
near $X$. A short graph traversal about $t_*$ brackets
$\gamma(t_*)$ as in (3), giving a free subarc.

If no such $X$ occurs the graph is already free there.
This proves the proposition.

#### Straight portions

The same proposition in fact shows that **every nonstraight
simple arc trace contains a free Lipschitz graph subarc**.
Here is the endpoint argument.

Suppose a horizontal interval which is a trace has no
relatively open part where $K$ consists locally just of
that line. The interiors of approached intervals from
Part I are then dense in it. In fact inside every open
subinterval choose two disjoint closed windows in abscissa
as in Part I §3, with slack for its test (4). In at least
one window no trace confined to it contains both a point
of the line and a point strictly above. Otherwise that
test applies at sufficiently small common positive levels,
using the given horizontal trace and the two other traces.
Inside this window repeat the choice to exclude a passage
from the line to a strictly negative point as well.

Near a point strictly inside the last window there are
off-line positions tending to the line, from one side along
a subsequence. Start actual paths there in the limiting
sense and follow them to a window wall, possible since
the reference trace extends past both walls. The limiting
traces stay strictly on the given side by the two exclusions.
They tend uniformly to height zero as their starting
positions tend to the axis, again by these exclusions.
A common wall now gives an approached interval in the
prescribed open subinterval.

Consequently every point of the interval, including its
ends, is flat by the doubling proof in Part I §7, which
only needs density of the interiors of approaches on the
interval. Now on a simple arc trace any straight portion
has all its closed subintervals as traces by the subarc
parameter argument. If there is no free part, take a
maximal nontrivial straight portion. At an interior
parameter which is an end of the portion, flatness confines
the arc to the same line locally, so that it must continue
straight by injectivity. The portion must therefore be
the whole simple arc. This proves the stronger assertion.

### 10. Consequences for arbitrary compact connected sets

The condition of enclosing a disk is not needed anywhere
in Parts V–VI. The preliminary facts of Parts I and II
used here are the separated subarc theorem, the line
barriers, and the construction of small stars. None of
them needs winding about a protected disk. In particular
the following two consequences hold even for a sequence
of compact connected sets $E_i$, with $M(E_i)$ defined
using arbitrary positions in the sets.

**Lipschitz arcs in local limits.** Suppose
$M(E_i)\to0$ and $E_i$ converge locally to $E$.
Every nonempty relatively open part of $E$ contains
a nontrivial Lipschitz graph arc, provided $E$ has
more than one point.

Indeed start at a point of the specified open part
and use a small closed ball there missing some other
point of $E$. Take the components of the intersections
of $E_i$ with this ball containing positions tending
to the starting point. These reach the sphere by boundary
bumping. A Hausdorff limit on a subsequence is a
nontrivial compact connected subset of $E$ in the desired
patch. Approximate the components by Jordan polygons
with Hausdorff errors and increases of $M$ tending
to zero, as in the uniform holes corollary of
[the limits note](limits.md).
Apply the patch theorem of Part VI to the whole limiting trace.

**A scale estimate.** For every $\epsilon>0$ there
are $\eta,c>0$ with the following property. If a compact
connected $E$ has $M(E)\le c r^2$ and $p\in E$ with
some position of $E$ outside $B(p,r)$, there is a
straight interval $J\subset B(p,r)$ of length
$\ell\ge\eta r$ with
$$
                      \sup_{x\in J}d(x,E)<\epsilon\ell .
$$
Indeed otherwise scale the failing balls to the unit
ball and take $c,\eta\downarrow0$. Take a compact
Hausdorff limit of components in the closed half-radius
ball reaching its boundary from the center. By the
first result this limit contains a Lipschitz graph arc.
At an interior differentiability point of its graph
function the tangent line supplies an interval of fixed
positive length with errors less than $\epsilon\ell/2$
from points of the arc. The same interval contradicts
the failures at all sufficiently late indices.
This is a one-sided approximation. Other points of the
set can be far from that interval.

**An obstruction for self-similar limits.** In particular,
let a nonempty relatively open part of a local limit with
more than one point lie in a finite union of self-similar
sets without straight intervals, each satisfying the
open set condition. Then
$$
                           \liminf_i M(E_i)>0 .
$$
No hypothesis on exceptional positions is needed. This
also applies to Jordan curves escaping to infinity if the
convergence on bounded regions has such a patch.

For details a finite union of closed sets covering a
Lipschitz graph arc must cover a nontrivial subarc by
one of the sets, by Baire. We explain why a compact
self-similar set $F$ as above cannot contain such an arc.
Use finitely many contracting similarities of positive
ratios $r_j$, with $F$ equal to the union of its images,
and a nonempty open set carried inside itself with
pairwise disjoint images. At scale $\rho<1$ stop each
word of similarities at the first prefix whose product
of ratios is at most $\rho$. The stopped copies cover
$F$, with ratios between $\rho\min_j r_j$ and $\rho$.
Only boundedly many can meet a given disk of radius
$\rho$. Indeed the copies under those same words of
one fixed small ball in the open set are pairwise
disjoint by the prefix rule. They have radii bounded
below by a fixed multiple of $\rho$ and all lie in a
concentric disk of radius $O(\rho)$.

If there were a Lipschitz graph arc, blow up by
$\rho^{-1}$ about an interior differentiability point.
The copies meeting the unit disk in these coordinates
are similarities of $F$ with bounded translations and
ratios bounded above and away from zero. Pass to a
subsequence with fixed number and converging similarities.
The limiting copies cover a nontrivial tangent interval
by differentiability. One must contain a straight
subinterval by Baire, a contradiction.

## VI. Free graph arcs inside traces

**Theorem.** Let $R$ be a nontrivial trace. In every nonempty
relatively open part of $R$ there is either

* a nontrivial straight restricted trace, or
* a Lipschitz graph arc contained in $R$ which is free in $K$.

Here a restricted trace is the limit of subpassages of the
chosen passages realizing $R$, using any fixed subsequence
with convergence of the compact subpassage families. Free
means that in an open neighborhood of each interior point
there are no other positions of $K$. In particular every
relatively open part of a nontrivial compact collapse limit containing
no straight interval contains an arc open in the limit.

### 1. Unique test directions

Assume both alternatives fail on a patch with the conventions of V
§6. No nonempty open part lies on a simple arc. Otherwise first exit
gives a simple arc restricted trace there. It cannot be straight and
gives a free Lipschitz graph arc by V §9.

Two tests on simple arcs in the patch at one center in $R$ cannot
have disjoint closed direction windows modulo $\pi$. Indeed apply the
transfer lemma of V §7, case 2, with just the restricted passages.
Its hypotheses follow from V §6 and the preceding paragraph. We will
use this even for simple arcs which need not themselves be traces.

By V §§6 and 8 we therefore have a straight or strictly convex graph
subarc, allowing reflection. The rest of the proof uses the branches
near that subarc.

### 2. Branches near a straight interval

A straight interval in $R$ need not a priori be a
restricted trace. Put it on the horizontal axis. Every
inner point has off-axis positions of $R$ arbitrarily
near, since otherwise first exit would give a straight
restricted trace. By the two closed side conditions
one side has this property on a nontrivial open
interval. Say this side is the upper one. Small
simple arcs from the axis to this side occur arbitrarily
near each position of that interval, by local
connectedness. One can take small paths inside the
finite stars and retain the portion from a last axis
visit, removing loops.

Choose two such arcs in disjoint neighborhoods on the
two sides in abscissa of a middle position, leaving
room so reflection of any of their abscissas in any
nearby middle abscissa lands strictly within the
original interval. Choose a middle point $M$ of
$R$ at sufficiently small positive height $y$, with
$2y$ strictly spanned by each outer arc and not a
plateau height on either. Use a third arc in the
middle neighborhood and discard countably many
levels. On each outer arc take arbitrarily small
traversals through level $2y$. Indeed trim between
approaching levels and take a limit of the parameter
intervals, which must reduce to a singleton since
there is no plateau at that height. Each such traversal
paired with a horizontal interval gives a test at
$M$ by the two coordinate equations. Their directions
are arbitrarily close to the lines from $M$ to two
different outer positions of height $2y$, so they
contradict §1.

### 3. Branches near a strictly convex arc

Rotate, reflect and restrict to write the arc as
$y=f(x)$ strictly convex with Lipschitz constant
less than $.01$. Work near compact inner intervals
with room for all constructions below. At every graph
point there are arbitrarily close other positions
of $R$ off the graph. Otherwise first exit gives
a nonstraight simple arc restricted trace and hence
a free Lipschitz arc by V §9.

For a position $X=(x,y)$ sufficiently close below the graph use the
two representations
$$
                        X=2\gamma(t)-\gamma(2t-x)
$$
of V §9. Take a nontrivial simple arc of $R$ in a small ball about
$X$ below the graph. One of the two parameters $t$ varies, again as
in V §9. At every interior value $t$ of this range we have an
ordinary test centered at $\gamma(t)$. Use the same horizontal
elimination between two strict witnesses as there. All directions are
those of chords from $t$ to $2t-x$, consistently on one side and with
horizontal lengths bounded below over a smaller compact interval of
centers.

If below-graph positions approach every point throughout
some open interval, perform this construction close
enough to keep the resulting center range in that
interval. Then repeat arbitrarily close to an
interior point of the smaller range, keeping the
second range inside it. At a common $t$ the second
test uses graph chords of arbitrarily small horizontal
length, while the first lengths have the fixed lower
bound. Their slopes are strictly separated by strict
convexity, since each test uses endpoints consistently
on just one side of $t$, and the two compact abscissa
ranges are disjoint. This contradicts §1.

We can therefore work on an open interval with a
neighborhood having no below-graph positions of $R$.
Above-graph positions of $R$ approach every point
there. At each sufficiently close such point $M=(u,v)$,
$$
                    f(u-h)+f(u+h)=2v
$$
has one small positive solution $h$, varying
continuously. The graph provides a test at $M$ in
as narrow a range as desired about this chord direction.
This is strict increase in $h$ and horizontal elimination.

Take a small simple arc of these centers in $R$. At
least one of the two contact abscissas $u-h,u+h$
varies on it since they determine $M$. By reflection
in a vertical line suppose it is the left one.
The arc may be taken so small that the left contact
range stays strictly to the left of all center
abscissas. For $A$ near $\gamma(x_0)$, where $x_0$
is strictly interior to this left range, put
$$
                 \Phi(M,A)=2v-y_A-f(2u-x_A).
$$
Choose two centers with left abscissas strictly on
opposite sides of $x_0$. At $A=\gamma(x_0)$ they
give opposite strict signs by strict increase in $h$,
hence the same holds uniformly on a neighborhood of
that graph point.

Choose a nontrivial restricted trace $V$ in this
neighborhood strictly above the graph, by the approach
property and first exit. At some intervening center
$M$ on the arc there must be both strict signs of
$\Phi(M,\cdot)$ on $V$. Otherwise the two closed
conditions of a single weak sign must overlap
somewhere, putting all of $V$ on the graph reflected
in that center. This would be a nonstraight simple
arc trace, giving the excluded free Lipschitz arc.

Join opposite sign witnesses by a simple arc in $V$.
Pairing that arc with the graph on the right gives
a test at $M$ by horizontal elimination. At any root
write $x_A=u-k$ with $k>0$. Since $A$ is above the
graph, $f(u-k)+f(u+k)<2v$, so $k<h$. The slope
$$
                       (f(u+k)-v)/k
$$
is strictly increasing in $k>0$ by convexity and
$v>f(u)$. Thus the compact range of the new slopes
lies strictly below the original slope. We again
have two tests forbidden by §1. This finishes the
proof.

## VII. Leaving a straight interval

We prove Theorem 2 with a passage argument that will also apply to
arbitrary continua. Here the paths used to **locate** the four
positions may be entirely artificial. Only the final degree tests
need genuine passages.

Let $T\subset K$ be compact connected and take continuous paths with
images tending to $T$. Keep a Hausdorff limit of the compact families
of all their subpath images. Call the resulting sets **pieces**. They
include $T$, and subpassages of any realizing sequence have limiting
images among the pieces. Several successive limits can always be
taken diagonally, keeping the relevant ends. In particular the pieces
need not admit any given parametrization. A straight piece supplies
every closed subinterval as a piece by trimming.

Two choices to keep in mind are the following.

* For a genuine trace $T$ use its realizing passages. The pieces are
  the restricted traces in Part VI.
* For any continuum $T$, one can make the pieces **all** its nonempty
  subcontinua. At accuracy $\epsilon$ choose a finite $\epsilon$-net
  of this compact hyperspace. For each member make a polygonal path
  approximating it within $2\epsilon$, using finite chains of points
  with steps below $\epsilon$ to visit a finite $\epsilon$-net.
  Concatenate these paths by such chains in $T$, allowing
  repetitions, and send $\epsilon$ to zero. The required individual
  approximations occur among the subpaths. Every limiting subpath
  image is connected and contained in $T$.

A point is horizontally flat **relative to $T$** if the missing
horizontal levels of I §5 exist in $T$. Flatness in $K$ suffices. In
§1 we use only the following three assumptions in a chosen horizontal
direction.

1. There is a nontrivial horizontal piece, and each horizontal piece
  of positive length is flat in this direction relative to $T$,
  including at its ends.
2. Horizontal pieces of any fixed minimum positive length occur at
  only finitely many heights.
3. Each open subinterval of a nontrivial horizontal piece contains a
  nontrivial genuine straight trace.

We will state the additional assumptions for the final tests after
§1.

### 1. Two levels near a horizontal interval

**Localization lemma.** If $T$ is nonstraight, after translation and
possibly reversing height there is a genuine horizontal trace $I$ at
zero and there are two pieces $M,A$ with
$$
 \begin{gathered}
         y_M>0,\qquad M\text{ has nonconstant height},\\
         \min y_A<2y_M<\max y_A,\qquad
         2x_M-x_A\in\operatorname{int}I
                  \quad\text{for all positions in } M,A .       \tag{1}
 \end{gathered}
$$
Here a horizontal interval is identified with its abscissas. All
margins are uniform. This does not assume that a point on a given
level is the limit of genuine crossings there.

Take a longest horizontal piece extending a fixed horizontal
interval of assumption 1. Use compactness and put it at height
zero. Take a narrow closed rectangle about it with
slightly more room at both ends. Make it so small that
the full $T$ reaches outside, and every point of the axis
in the rectangle has the missing levels of flatness. Indeed
the missing levels at one point work on a whole relative
neighborhood in the axis. Continue a realization of the
chosen interval, including that realization, in one direction
up to first exit. One direction permits this since the
full path reaches outside. A limit cannot stay on the
axis since then it extends the interval across a wall.
Reflecting if needed, we obtain a passage in the
rectangle from height tending to zero to a fixed height
$b>0$.

**Low traversals.** The following observation applies to any
passage on one side of a level up from that level, assuming
all possible limiting positions at the level are flat with
that horizontal direction. Use $b_n\downarrow0$ strictly
below $b$. For $n>k$ take the last visit to $b_n$ before
reaching $b$, and stop at the first following visit to
$b_k$. Take limits along the realizing sequence for all
$n,k$, including endpoints, then take limits as $n\to\infty$
for each fixed $k$. The resulting pieces $S_k$
decrease in $k$, with end heights $0,b_k$ and all heights
in $[0,b_k]$. Their intersection is a horizontal interval
$[l,r]$, itself a piece and nontrivial since otherwise the missing levels
near that one point exclude $S_k$ for large $k$. Thus for
every small $\delta>0$ there are

* a passage $A^0$ from height zero to some $b'>0$
  in $l-\delta\le x\le r+\delta$, using $S_k$, and
* traversals $M^0$ of $[l+\delta,r-\delta]$ at strictly
  positive heights tending uniformly to zero, from the
  fixed-$n$ pieces before the last limit for large $k$
  and still larger $n$.

Choose a genuine horizontal interval $I$ strictly inside $[l,r]$.
Choose $\chi,\sigma$ with $\sigma>0$ and
$[\chi-10\sigma,\chi+10\sigma]$ inside the interior of $I$. Take
$0<\delta<\sigma/5$. Sufficiently low strictly positive levels
support no horizontal piece of length $\sigma/10$. Fix $M^0$ so low
that its heights and their doubles are among these levels, and the
doubles strictly between $0$ and $b'$. Take realizations
$A_i^0,M_i^0$ as in the first paragraph, traversing $M_i^0$ from left
to right. No common index on the original curves is needed for these
two locating paths.

For a position $m$ on $M_i^0$ put
$$
                f_m=y_{A_i^0}-2y_m,\qquad
                g_m=x_{A_i^0}-2x_m+\chi
$$
as functions on the parameter of $A_i^0$. For a sufficiently
small fixed $\eta>0$ the ends of $f_m$ are on opposite
sides of $[-2\eta,2\eta]$, negative first, and **every**
subinterval on which $|f_m|\le2\eta$ has horizontal width
less than $\sigma/5$, uniformly for all sufficiently late
indices. Otherwise send the tolerance to zero and take
a horizontal piece, contrary to the height choice.

Somewhere on each sufficiently late $M_i^0$ there is a
traversal between the two ends of $[-\eta/3,\eta/3]$
by $f_m$, inside this band, with $|g_m|\le2\sigma$
at some point. Otherwise consider the components of
$|f_m|<\eta$ having opposite endpoint signs. Each contains
a traversal of the narrower band and thus $g_m$ has a
strict constant sign on it by the width bound. Sum the
signed degrees at zero of $f_m$ over these components
with $g_m>0$.

This integer is locally constant in $m$. Indeed at fixed
$m$ use the finitely many components of $|f_m|<\eta/3$
containing zeros. At nearby $m'$ they contain all zeros
of $f_{m'}$ and their degrees are unchanged. Each such
component is inside a component of $|f_{m'}|<\eta$.
A smaller component of nonzero degree has $|g_m|>2\sigma$
throughout by the assumed absence of the desired traversal,
and thus determines the same sign on the entire larger
component for $g_{m'}$. Adding the smaller degrees according
to these signs therefore gives the index at both $m$ and
$m'$. A larger component of degree zero contributes
nothing, since any smaller nonzero degrees canceling in
it all have the same $g$-sign. But at the left end of
$M_i^0$ the function $g_m$ is positive throughout, giving
index one, and at the right end it is negative, giving
zero. This proves the assertion.

Take a limit of the chosen positions $m$ and traversals
and denote the latter by $A$. Thus $|x_A-2x_m+\chi|$
is at most $3\sigma$ throughout, with $A$ strictly
crossing $2y_m$. From the chosen position on $M_i^0$
take first exit on that same passage from the rectangle
of horizontal radius $\sigma/4$ and vertical radius
$\eta/12$ about it, in a direction that reaches outside.
The endpoints of $M_i^0$ allow this by their horizontal
span. A limit $M$ is nonhorizontal since a horizontal
exit would give length $\sigma/4$ at one of the excluded
heights. The margins just chosen give (1).

### 2. Chart directions on the lower passage

**Three-level lemma.** Under assumptions 1–3 and the following
further conditions, $T$ must itself be straight.

4. In every nonempty relatively open part of each nontrivial piece
  there is a nontrivial straight piece in some direction.
5. On every nontrivial straight piece the interiors of intervals
  approached strictly from one side by genuine passages are dense,
  and so are the interiors of genuine straight traces on it. No such
  piece contains a subinterval free in $K$.
6. Apart from countably many levels $h$, whenever a piece straddles
  $h$ strictly some position on it at height $h$ admits genuine
  crossings in arbitrarily small neighborhoods. Enlarge the
  exceptions to include heights of all nontrivial genuine horizontal
  traces by Part I §1.

Use genuine crossings in the limiting sense, with end heights
strictly bracketing $h$. They need not be on the realizing paths for
the piece.

Assume $T$ is nonstraight and use §1. Call $u$ regular if $2u$ is
outside the exceptions. At every $u$ regular in the height range of
$M$, we have the genuine crossings at some $(a,2u)\in A$.

A chart meeting the interior of a straight piece must allow its
normal direction. Otherwise take a genuine straight traversal in the
chart ball using condition 5. Its ends strictly bracket an interior
point for the whole window. By V §5 every sufficiently close position
of $K$ lies on the line, giving a free subinterval.

For each $m=(x,u)\in M$ at a regular height, the crossing at
$(a,2u)$ paired with the
horizontal traversal on $I$ near $2x-a$ gives a genuine
chart at $m$ with direction as close as desired to the
line of the vector $(a-x,u)$. This follows from the two
opposite face signs in the midpoint equations, with the
strict horizontal margins from (1) and $u>0$. The chart
also works with a different crossing as long as these
same strict margins hold. In particular, if $m$ is
interior to a straight piece $J\subset M$
of direction $(d_1,d_2)$, the bracketing observation gives
$$
                        (a-x)d_1+u d_2=0 .                   \tag{2}
$$

**No tilted intervals.** Suppose $J$ is not horizontal.
Use only heights in a small open interval strictly inside
its height range. The vertical case is excluded by (2),
so write $x=c+d u$ on $J$ with $d\ne0$. At every regular
$u$ the only possible abscissa of a crossing position is
$$
                         a=c+(d-1/d)u .
$$
Thus the line segment of these positions at heights
$2u$ belongs to $A$ by closedness. Denote its line by
$\ell$.

In the corresponding open horizontal band the support of
$A$ is confined to $\ell$. Indeed a piece contained in $A$ in
a compact part of this band off $\ell$ must be horizontal. Otherwise an intervening regular level gives
a small crossing there, contrary to (2). If $A$ has an
off-line position, start near it on the realizing passage
and stop at first approach within distance $\alpha$ of
$\ell$ or first exit from a smaller closed band about the
starting height, still in the open band. Use sufficiently
small fixed $\alpha>0$. This stopping event exists since
the passage reaches beyond the band. The limit must be
horizontal, so it reaches the distance-$\alpha$ boundary.
Sending $\alpha$ to zero gives a horizontal piece reaching $\ell$. That interval is flat even
at its end on $\ell$, impossible since the transverse
segment of $\ell$ belongs to $T$.

Consequently a nontrivial inner segment of $\ell$ is a
piece, by trimming inside this band. By assumption 5
it has an inner interval approached strictly from one
side. Take one such sufficiently close approach, a genuine
trace in $K$, spanning a fixed inner range of heights,
possible since $\ell$ is not horizontal. The approach
still has the strict margins for (1). Choose a level there with regular half-height. Trim the genuine
approach inside shrinking bands about that level. Since there is
no genuine horizontal trace there, the limit is a single position
with arbitrarily small genuine crossings, strictly off $\ell$,
contradicting (2) applied using this crossing and the
same $I,J$. This excludes every nonhorizontal straight
piece in $M$.

**Singleton regular fibers.** For every regular height
$u$ in the range of $M$, and any abscissa $a$ supplied
by a small crossing based in $A$ at $2u$, the only possible
position on $M$ at that height is $(a,u)$. Otherwise
the chart at $(x,u)$ with $x\ne a$ can be taken with
its closed directions all having horizontal components
of one strict sign. In the chart ball some open part
of $M$ contains a straight piece by
condition 4. It must be horizontal by the previous
paragraphs, violating the bracketing observation.

### 3. A horizontal level of the lower passage

Use condition 4 in the part of $M$ strictly between
its minimum and maximum heights. There is a nontrivial
horizontal piece there by §2. Call its
height $v>0$. The entire fiber $F=M\cap\{y=v\}$ is a
horizontal interval.

Indeed if it had a separation into two nonempty compact
parts, take disjoint open neighborhoods of the parts.
In a sufficiently small closed band about $v$ the
entire $M$ lies in their union. There is a compact
connected crossing of the band in $M$, by trimming a
realization. It is in one neighborhood. A point of
$F$ in the other neighborhood has a connected component
in the closed band reaching one of its boundaries by
boundary bumping. Thus some regular level meets both
neighborhoods in $M$, contrary to §2.

Every point of $F$ is flat in the horizontal direction.
To see this, use levels tending to $v$ from below and
above, regular on each side. Along a subsequence the
single positions on them tend to points $z_-,z_+\in F$.
At any $z\in F$ other than these at most two positions
use first exit from the band between the two levels,
starting at positions approaching $z$ on realizations
of $M$. Take limits first on these realizations, then
as the levels approach $v$. We get a nontrivial
horizontal piece through $z$ reaching $z_-$
or $z_+$. Thus the interiors of intervals approached
strictly from one side are dense on $F$ by condition 5. The
doubling argument of Part I §7 gives flatness everywhere
on $F$, endpoints included.

Use a passage from height tending to $v$ down to a
fixed smaller height on realizations of $M$. The low
traversal observation in §1, now applied in the coordinate
$v-y$, supplies a nontrivial horizontal piece
$J'\subset F$ approached from **below** by subtraversals
of $M$ on each strict interior subinterval. Here it is
essential to use the side below, which is why we use a
whole intermediate level and its two neighboring regular
fibers.

### 4. The three levels

Shrink $J'$ to a genuine horizontal trace inside it. Choose $s>0$ and
a nonempty open interval of choices of $b$ so that $[b-s,b+s]$ is
strictly inside this trace and $2b-x_A$ stays more than $3s$ from the
ends of $I$ for every position in $A$, by (1).

There are positions $B=(b,v-\delta)$ in $M$ with $b$ in this
interval, arbitrarily small $\delta>0$ and $2v-\delta$ outside the
exceptional levels. Indeed the approaches from below can be trimmed
to a fixed positive width inside the interval. By assumption 2 they
cannot be horizontal as their heights tend to $v$, so we can avoid
the countable exceptions. Choose one with $2v\delta<s^2/10$ and
$\delta<v/2$.

Now use condition 6 to take a genuine crossing at height $2v-\delta$
arbitrarily close to some $(a,2v-\delta)\in A$, with $|x_A-a|<s/5$
and $v<y_A<3v$.

Hold $B$ fixed in
the limiting sense. Vary $P$ on the horizontal traversal
of $I$, and $C$ on the horizontal traversal of $J'$
from $b$ to $b\pm s$. Choose the sign so
$(a-b)(b-x_C)\ge0$ at the second end. Use the three
tests
$$
 \begin{split}
        y_A+y_P &= y_B+y_C,\\
        x_P &= x_B+x_C-x_A,\\
        (2x_A-x_B-x_C)(x_B-x_C)
                       +(y_A-y_P)(y_B-y_C)&=0 .
 \end{split}
$$
These have opposite face signs. The first two are the
chosen strict crossings on $A,P$, respectively. In
the last the limiting expression on the two $C$ ends is
$$
                     (2x_A-b-x_C)(b-x_C)-y_A\delta .
$$
At $x_C=b$ it is strictly negative. At the other end
it is at least $s^2-2s^2/5-3v\delta>0$. Thus the actual
traversals on late common polygons give a root. The
last test is perpendicularity after horizontal midpoint
elimination. The two diagonals have lengths bounded
below since their limiting vertical spans are at
least $v$ and $\delta$ respectively. This contradicts
collapse and proves the lemma.

### Application to genuine traces

Suppose a nonstraight trace $T$ contains no free Lipschitz graph arc.
Use its restricted traces as pieces, choosing a horizontal straight
piece after rotation by Part VI. Assumptions 1–5 follow from Part VI
on each nontrivial piece, V §9 on the straight pieces, and I §1 for
the length thresholds. For 6 exclude the countable set of heights of
genuine horizontal traces. On a piece straddling any other level,
trim genuine crossings in bands shrinking to that level. Every
limiting crossing image on the level must be a singleton. This gives
the arbitrarily small crossings required. Thus the three-level lemma
proves Theorem 2.
