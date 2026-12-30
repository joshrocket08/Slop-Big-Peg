# Switches and repeated returns between mirror axes

[Weak rhombic Big Peg](../README.md) · Mirror axes · Partial results · [† Supplementary references](#supplementary-references)

[O §§1–60](attachments.md) introduce the notation. The section numbers continue from the single-axis analysis. Sections 61–78 study finite chains and §§95–126 develop the section and propagation tests.

## 61. Cutting a bounded network at actual switches

In §§61–64 we return to the setting at the start of
[Steps](one-axis.md). Use a sequence of positive
first-limit continua, or finite chains with the old jumps
at (17), and two distinguished members of each, called the
ends. They can be the two prescription witnesses, including
faces of the later sections. We retain any exterior
restrictions on the chosen continua. Count axes at each
first stage, with the symbols of G §6 and the union
convention of Steps at (17). Assume a fixed finite bound.
The number of gates, members of the finite chain and
returns to a given axis need not be bounded.

We give a necessary condition for a comparison of the ends.
It will be a **finite chain of one-axis comparisons**
allowing one further identification at each center, defined
in §62. The identification is deliberately an enlargement.
It does not assert reachability of every pair so identified,
and does not assume the cyclic gaps are unchanged by it.
In particular this reduction is not a sign assignment.

### Purity

Call a switch the simultaneous tangent occurrence with a gate
in each opposite pair in G §6. After passing to a subsequence
the directed diagonal on all mirrors converges. Take
orthonormal coordinates at each stage with this direction
horizontal, and with a fixed orientation convention. Write
$H$ for horizontal lines, carrying $A,P$, and $V$ for vertical
lines, carrying $B,C$. At a switch on $H,V$ the center is
$O=H\cap V$, and both half-lengths are determined by the
two gates. In particular there are only finitely many switch
**plane tuples** at the fixed stage, even with the old jumps.
The symbols of a constant member in such a chain are taken
from its adjoining faces. A chain of constant plane tuple
needs no reduction.

Require that at every switch all four positions be interior
to open straight intervals locally pure in $K$, and interior
to genuine straight traversals. To do this at a gate $g$ on
a listed line $H$, for each listed perpendicular $V$ consider
$2(H\cap V)-g$. On $H$ the points of $K$ not interior to a
locally pure and genuinely traversed interval form a closed
nowhere dense subset by C Theorem 5. Exclude its reflected
preimage on the open line interval of choices. Use the same
rule on $V$. On a general gate arc one can take open pieces
on the line and the open complement, omitting their common
boundary. These countably many residual choices are allowed
by W §1. This proves the requirement for the two gates and
their two partners. If such a point belongs to $f$, its
visit is interior to a straight traversal by local purity
and N §2. This last assertion need not apply to a **limit**
of switch positions.

Use disjoint copies of the continua of a chain, joined by
the interpolating intervals of Steps at (17). Denote the
result by $X_j$ at stage $j$. All retained data are
continuous, the plane tuple on a joining interval is
constant, and its diameter in the retained data tends to
zero uniformly. Mark every member over a switch plane
tuple, keeping all its time and order choices. Mark the
two ends separately. Pass to convergent lists of axes
and Hausdorff limits of the projected marks, with the two
ends converging individually. Write $T$ for the limiting
switch marks and $w_1,w_2$ for the limiting ends. If no
switches occur, G and the face rule give at most one axis.
Otherwise the centers of $T$ belong to a finite grid
$\mathcal O$ of limiting intersections. Parallel lines in
the lists may coalesce here. Use this grid in the limiting
frame.

### A bridge to a switch is aligned there

At each fixed stage choose a radius $\eta_j<1/j$ about
each switch plane tuple, as small as necessary. In this
ball the four positions stay on their respective straight
lines, the center is exactly the indicated $O$, and the
direction is exactly the stage direction. Use midpoint
and the positivity at this stage. No other switch plane
tuple is there. This uses the original axes at this stage.
Also avoid every different plane tuple of a joining interval.

Take subcontinua of $X_j$ missing all switch marks, with
each end of the subcontinuum within $\eta_j/2$ in retained
data of a mark or a distinguished end. Here and below
decrease the radii so that this implies the asserted
plane closeness. The two limiting contacts are called a
bridge comparison. We take all subsequences. The resulting
relation on the limiting marks with the two ends adjoined
is closed by diagonal choice. Include identity comparisons
between coincident projected data, also for a distinguished
end coinciding with a switch.

Every such comparison with different limiting contacts
is a one-axis link, allowing a single assignment if there
is no switch contact. To see this, the intersection of
the subcontinuum with each member of the finite chain is
connected when nonempty. Retract the earlier and later
members to the corresponding attaching points, which lie
in the subcontinuum whenever it meets both sides. Trim
partial joining intervals at the ends, a vanishing change.
G applied anew gives at most one symbol per moving member,
since two symbols require a simultaneous switch. The
argument at (17) gives the same axis and direction across
any intervening faces. In using G one can take the full
symbol convention at a two-gate node even if a single
gate covers a whole member. Indeed in G §6b, when double
intersections are present, the clopen argument for every
component to meet such an intersection still applies.

At a switch contact there is actual mirror motion in the
indicated neighborhood, unless the projection is constant.
Indeed take a connected part up to a small positive
plane-tuple distance by boundary bumping. It is in the
neighborhood, and no joining interval intervenes. The
positions on the two lines there can change only the
two lengths. A gate is required, so, shrinking the ball
at the fixed stage, the only choices are the indicated
two gate positions. The two choices cannot occur together
off the marked plane tuple. Thus one length is fixed
and the other moves. This motion cannot be on a principal
assignment, since the two moving slots would both need
the same straight line. It has the stage direction and
its axis is one of the two lines through this center.
Consequently the same axis works at both contacts if both
are switches. A constant plane projection on a subsequence
would give a connected limit with that fixed plane tuple,
hence one choice of times and gaps by N §2. Thus it can
be ignored for different limiting contacts.

In particular every switch end of the comparison is a
limit of **exact direction marks** of this one-axis link.
Use §3 and N §3 between two such ends, also in case the
area tends to zero. We get an aligned continuum between
them with the same orientation, allowed to have zero
lengths. The supported pair stays on its axis and the
remaining pair is reflected in that axis. We make no
assertion about retaining other root restrictions on the
interpolations. For a distinguished end off the marks one
keeps the actual one-axis link, with the assignment
analysis of §§1–3 as needed.

Finally no clopen partition of the disjoint union of
$T$ and the two distinguished ends can separate any of
them if it respects all bridge comparisons. Indeed the
two projected compact colors would be disjoint by the
identity comparisons. Split the actual marks accordingly
at all sufficiently late stages, by disjoint neighborhoods
of these compact sets. Apply N §1, part 1, using much
smaller closed neighborhoods of the **actual** two sets of
marks at that stage, with radii less than $\eta_j/2$. The
spanning subcontinuum misses all marks. It gives a bridge
comparison between colors. This order of choices matters
when a pure interval is very short.

## 62. What survives arbitrarily many returns

For a horizontal limiting grid line $H$, write $\sigma_H$
for its reflection. Take the compact relation of times
$$
                f(v)=\sigma_H f(u)
$$
with $f(u)$ in the closed half-plane appropriate to $B$.
Use also the vertical version on $V$, with $u,v$ the
times of $A,P$. Write $R_H,R_V$ for **components** of
these respective relations. A component may be a point.
The space of components in each case is compact Hausdorff
and zero-dimensional, by clopen separation. The same
holds for the components of $f^{-1}(H)$ or $f^{-1}(V)$,
called line intervals, again allowing singletons.

Here are two properties of the reflection components.

1. Distinct components have time projections with disjoint
   interiors, in either slot. For a common time interval
   of positive length, reflect its image. This is a
   nontrivial continuum of $K$ covered by the other slot
   of both components. It contains a free graph subarc by
   C Theorems 5–6. At an interior point with a unique
   visit by W §6, choose one preimage in the common
   interval before reflection. This pair of times would
   belong to both components. In particular there are
   only finitely many components with plane projection
   of diameter at least any fixed $\delta>0$, by uniform
   continuity of $f$.
2. Suppose the $A,P$ times of a switch over $O=H\cap V$
   are in line intervals $I,J$ for $H$. This specifies
   **one** $R_V$, independently of the half-length at
   the switch. In fact on $I,J$ the walk is injective
   by N §2. Two values of the half-length can be
   interpolated linearly, lifting in those intervals.
   Conversely, if one projection of this $R_V$ is
   wholly in its indicated line interval, so is the
   other, by reflection and connectedness. Both
   assertions have the interchanged form.

At a switch we now retain only
$$
                      (O,R_H,R_V).                           \tag{88}
$$
Thus all marks of $T$ with these data are identified.
This is a continuous quotient onto a compact
zero-dimensional space, a subset of a finite disjoint
union of products. Keep the two distinguished ends as
separate isolated vertices. The edges are the images of
all bridge comparisons of §61, a closed symmetric
relation. Loops may be ignored.

By §61 a bridge along $H$ between switches preserves
$R_H$. It also preserves the two horizontal line
intervals for $A,P$ at its ends, using the projections
of the aligned continuum. Hence on returning to the
same center it preserves $R_V$ too by property 2. The
interchanged statement applies along $V$. Thus **every
nonloop between switches joins two different centers**,
on either one row or one column of the finite grid.
No assumption that a link returning to the same center
is geographically short has been used.

## 63. Finiteness of the required chain

**Proposition.** In this graph the two distinguished ends
are connected by a finite chain. Indeed all vertices are
in a single chain class and the lengths of simple paths
are bounded, for this limiting grid and walk.

Take $\delta>0$ no larger than the minimum separation
of distinct grid points, arbitrary for a singleton grid.
Call a reflection component or line interval large if
its plane projection has diameter at least $\delta$.
There are only finitely many on any one of the finitely
many grid lines, by §62 and uniform continuity.

A horizontal edge between distinct centers preserves a
**large** $R_H$, since both reflected positions have
abscissa equal to the center abscissa. At least one of
the two preserved horizontal intervals $I,J$ is also
large by midpoint. For each large $I$ only finitely many
$R_V$ have their first projection meeting $I$ and also
leaving it. Indeed such a closed connected projection
contains a nonconstant one-sided subinterval outside
$I$ starting at one of its ends. Use disjointness of
interiors in §62. Similarly for a large $J$ in the
other slot.

Set aside the following finite list of vertices.

* The two distinguished ends.
* Any vertex with both $R_H$ and $R_V$ large.
* For a large $R_H$, the vertices using one of
  the finitely many $R_V$ just found by crossing an
  end of a large horizontal interval. Include the
  interchanged list too.

At any remaining vertex incident to a horizontal edge
between distinct centers there is no vertical edge to
a distinct center. Moreover, $I,J$ are **determined**
by the vertex. At the large interval used by this
edge the corresponding projection of $R_V$ cannot
leave the interval, so both projections stay on their
respective intervals by §62. This applies to every
representative of the vertex.

Thus in any run of a simple path outside the finite
list, starting with a horizontal edge, the label
$$
                       (H,R_H,I,J)                           \tag{89}
$$
persists. Repetition of a center gives the very same
vertex by property 2 in §62. The vertical case is
identical. The number of vertices in any such run is
therefore bounded by $|\mathcal O|$. This gives a
uniform finite bound for simple paths in the graph,
including paths through the finite list.

The chain relation is now closed, by compactness and
this bound. Its compact Hausdorff quotient is connected,
since any clopen separation would contradict §61.
Suppose it is nontrivial. By boundary bumping it
contains a nontrivial continuum away from the finitely
many classes containing a vertex on the list. On this
continuum the horizontal and vertical incidences are
disjoint closed sets, using the closed relations of
edges between distinct centers, separated by the fixed
grid spacing. Every class with neither incidence is
a singleton. If there is a point with neither incidence,
take a nontrivial subcontinuum off both closed sets
again by boundary bumping. Its inverse image maps
homeomorphically to it, impossible in the zero-dimensional
vertex space.

Thus by connectedness all classes in this continuum
have, say, horizontal incidence. Every representative
vertex of each class has horizontal incidence too,
since it is linked to such an edge by a run as above.
The label (89) is continuous there. Indeed on the
compact preimage of the continuum in $T$ all its entries
are continuous component projections, and they are
constant on fibers by the run argument. The label
takes values in a zero-dimensional space and each
fiber has at most $|\mathcal O|$ classes, by property 2
again. This is impossible on a nontrivial continuum.
The proposition follows.

The proof also allows the individual pairs of grid
lines used at first-stage switches to be recorded
until the limit. In (88) the grid point is the
**limiting position**, not the index of the pair.
This is how excursions between coalescing lines,
including chains of unbounded length consisting
only of such excursions, are covered.

## 64. Reading a change of axis at a contact

Here are more precise restrictions on the comparisons
in §§61–63. They refer to the **actual representatives**
at each end. In particular a statement about two contacts
in the same line intervals cannot simply be applied to
different representatives of (88) without checking this.

### The two departure heights and the end exceptions

Each $R_H$ in §62 is a point or the graph of a
homeomorphism of two proper time intervals. Indeed the
two projections are connected, and neither can be the
whole circle. Otherwise $f$ would be in one closed
half-plane and would also contain its reflection, forcing
it onto the line. On intervals use the monotone matching
argument in C §2. For example, in any open subinterval
of the first projection take an open free graph subarc
with unique visits, then a unique visit in the other
projection over its reflection. Such a visit is available
by relative openness in the common reflected image and
density of the free visits. This gives dense singleton
fibers, and likewise in reverse, as needed there. The
same proof works for a nontrivial subcontinuum.

Put $O=(x_0,y_0)$, with $B$ the lower of the two
vertical positions. At a switch let $I=[a,b]$ and
$J=[c,d]$ be the ordinate images of their maximal
vertical line intervals in time, allowing overlap or a
singleton. On the graph $R_H$ the component of the
contact set $x=x_0$ containing this pair of times is
exactly the interval
$$
              k\ge0,\quad y_0-k\in I,\quad y_0+k\in J .
                                                               \tag{90}
$$
Indeed a connected set on this line cannot leave
the indicated time intervals, and every pair of widths
in (90) interpolates in them. This also holds at zero
width for the two independent time coordinates.

In a horizontal comparison whose center abscissa
changes, take the graph interval between the marked
times in the reflected slots. At the end of (90)
toward the change of abscissa, positions off the
vertical approach **in both slots at once**. Both
times are therefore ends of their maximal vertical
intervals. This conclusion needs no first excursion
of positive size. By maximality of the interval in
the graph there are off-line points arbitrarily close.

If (90) has positive length this forces opposite
endpoint roles at departure, so that
$$
                  y_0=(a+d)/2\quad\text{or}\quad(b+c)/2 .
$$
Indeed one ordinate can decrease and the other increase,
or the reverse. If the departure is positive and (90)
is just one width, both intervals nontrivial, the only
further possibilities are
$$
                  y_0=(a+c)/2\quad\text{or}\quad(b+d)/2 .
$$
These are simultaneous lower or upper ends. With a
singleton its two roles agree. These assertions do not
use strict order between $I,J$. At a given end of a
nontrivial interval (90), the outgoing matched graph
on that side is unique if present, by the graph property.
A nontrivial interval on only one side of the reflection
pair also specifies at most one continuation through a
chosen endpoint on its outward side.

### Stabilization at the first stage

Suppose a horizontal bridge carries two exact-direction
witnesses whose centers differ by a fixed positive amount
in the limit. Its horizontal axis is **exactly** the limiting
one at all late stages. At least one horizontal slot moves
a fixed positive distance. The connected position projection
between these marks on its line is in $K$, by the fixed-stage
interpolation of N §3 including the convention at (17).
Use the finiteness of large line intervals in N §2.
The same argument puts the actual positions in a fixed
maximal straight interval of $K$ for each supported slot
moving a positive distance between any of the marks.
When the bridge was cut near a switch, join its end
position to the corresponding switch position inside
the pure interval used for $\eta_j$. This does not change
the conclusion.

In particular consider a fixed-stage switch, with both
horizontal positions in specified fixed maximal line
intervals $D_A,D_P$ of $K$ on $H$. Suppose a vertical
bridge from this switch admits any nonzero change of
center ordinate at the fixed stage. For this assertion
it suffices that the bridge end be in the indicated pure
switch neighborhood. Then its vertical line belongs to
a **finite list independent of the stage**.

Indeed use the fixed-stage aligned continuum in N §3,
adding the short straight changes of length to the
switch inside its pure intervals if necessary. On the
vertical axis of abscissa $x$ the reflected positions have
equal ordinate and their abscissas sum to $2x$. On the
fiber of the initial ordinate the component through
the switch stays on $D_A,D_P$. At some member of this
component, points at other ordinates accumulate.
Otherwise the component would miss the relative
boundary of the fiber, contrary to boundary bumping.
Both abscissas there are defects of local purity or
ends of $D_A,D_P$, since off-line positions approach
both simultaneously. Each interval has just finitely
many such positions by C Theorem 5. Thus the abscissa
of the vertical line is in the finite list of half-sums.
This works even when the change of ordinate tends to
zero with the stage. If it does not change at all,
the aligned horizontal positions stay on the same
$D_A,D_P$.

The same argument applies to a connected succession
of fixed-stage aligned comparisons through common
switch plane tuples up to the first actual change
of row. Before it all horizontal positions are in
those same two intervals, including any during a
vertical comparison at constant ordinate. Equivalently
one can use a connected aligned set over the finite
union of axes. If there are points off the initial
row, use the boundary of the component on that row
as above. A converging sequence off it must approach
along one of the finitely many verticals at that stage.
Thus a sequence of such exit verticals converging to
the same column is eventually on that exact column.
This is a constraint on the original aligned comparisons.
It is not asserted across the enlarged identification (88).

### What an exact lower tie costs

Suppose the actual switches are on the two exact lines
and tend to a positive simultaneous lower end, with
the vertical positions in fixed maximal intervals of
$K$ containing their indicated visits. This last
hypothesis holds, for example, for both moving vertical
slots as above. The limiting ordinates $a,c$ are
nonpure points of $K$, by the reflected departure.
Thus neither is the corresponding actual switch
ordinate. At every late stage the two ordinates are
$a+\epsilon,c-\epsilon$ with $\epsilon\ne0$.
At least one position is in a genuine axial extension
of $K$ below its own lower end, unused on that side
of its indicated traversal of $f$. Here the extension
is an interval because we kept the same components
of $K$ on the line. Use C Theorem 5 on its punctured
initial portion. The upper tie has the reversed form.

If the corresponding vertical supported projection of
a bridge spans from a fixed interior portion of its
traversal to this extension, and there is no horizontal
ray of $K$ at the end, there is also a genuine vertical
crossing through that end. Indeed for each fixed late
stage the supported projection is on the vertical with
perpendicular teeth. Each tooth supplies its segment
in $K$ back to the vertical by §1, so there are finitely
many feet on the intervening line interval by C Theorem 5,
and none at the end in question. Use the passage across
the end in one original piece as in Steps, “Checking the
exterior links”. There are finitely many jumps and none at
the nonpure end in that supported slot. A small subinterval
spanning the end avoids all feet and jumps. The contiguous
passage property of N §2 then supplies the crossing.
At this fixed stage one can avoid all gate positions in
taking the smaller subinterval, since the end itself is
not a gate. This is a crossing of some positive size,
with no uniform size claim in the stage.

These arguments separate the ordinary two heights from
the simultaneous-end and stationary-slot questions.
In particular the pure gate choice alone does not justify
dropping the last two possibilities in the second limit.

## 65. Lifting (88) to actual representatives

We can substantially sharpen the finite chain of §63.
The additional identifications in this version must
be realized by **connected sets of geometric placements
on the walk**, retaining the cyclic gaps even at total
collisions. Every inter-center edge and both terminal
comparisons still have their original bridge witnesses.
The construction only uses the finite bound to obtain
the finite grid of switch centers.

Fix $c=(O,R_H,R_V)$ of (88). Use the following compact
space $M(c)$ of aligned tuples on $f$, with both
half-lengths allowed to be zero. Use the same fixed
directions, orientation and weak cyclic order as in §61.
It is the union of two parts.

* In the horizontal part $A,P$ lie on $H$, and the times
  of $B,C$ belong as a pair to $R_H$. Require the
  horizontal line intervals of the two supported times
  to be the same as those of some pair in $R_V$ lying
  on $H$.
* Use the interchanged condition for the vertical part.

In particular the center need not stay at $O$. The
**intersection** of the two parts consists precisely
of tuples centered at $O$ with both time pairs in the
indicated reflection components. Indeed at such a tuple
the two pairs supply their own witnesses. This space is
compact also with $c$ retained as a variable, by the
closed component relations and compactness of the
witness choices. Use the connected components with
$c$ fixed. These are just the components of the whole
space with $c$ retained, since the $c$ space is
zero-dimensional.

**Lifted chain proposition.** In §63 use, as vertex
for a switch, its component of $M(c)$ with $c$ retained,
instead of simply $c$. Then the graph still has the
conclusion of §63.

In other words one can go from one end to the other
using a finite list of bridge comparisons and connections
inside individual $M(c)$ components. All intervening
switches on the list are real members of $T$. The
connections inside components are geometric, and need
not themselves be limits of first-stage chains. Their
internal structure is a separate question.

### Finitely many components used at each fixed $c$

The refined vertex space is still compact Hausdorff
and zero-dimensional. Use the images of the same bridge
comparisons. Every bridge between switches with the
same center becomes a loop. Indeed their $c$ agree
by §62, and the aligned continuum of §61 lies in
the appropriate part of $M(c)$. The supported line
intervals are fixed on that continuum. Its reflected
time pairs belong to the indicated component by
connectedness.

For each fixed $c$ only finitely many refined vertices
at $c$ are incident to edges between different centers.
For a horizontal edge use $I,J$ as in §63, with one
of them large. For any specified large $I$ only finitely
many $J$ can occur. Indeed $R_V$ is a point or the
interval graph of §64, and the intersection of its
first time interval with $I$ has at most two components
on the circle. On each of them the other time stays
in a single $J$, by reflection and connectedness. Use
the same argument with the roles interchanged when $J$
is large.

Fix $I,J$. The aligned continuum in §61 from the
switch at $c$ to the switch at the other center lies
in the horizontal part of $M(c)$, by the same witness
argument as before. Its $B$ time projects onto an
interval of length bounded below, since the abscissa
changes by at least $\delta$. At any one $B$ time
in this graph the $C$ time is fixed. Now the choices
of the horizontal half-length $h$ in $I,J$ are given
by two interval conditions and $h\ge0$. The times
lift continuously and uniquely. For $h>0$ adjacent
positions stay distinct, even if $B=C$ in plane
positions. Thus cyclic order either holds throughout,
with unique gaps, or fails throughout this positive
interval. At $h=0$ there are at most four gap choices,
since the times are fixed. Thus at most five distinct
components can use this fixed $B$ time and $I,J$.
There are only finitely many of the indicated projected
intervals of length bounded below from distinct
components. For example, choose a finite time mesh
meeting each such interval. This proves the finiteness
claim in both directions.

### Returning to a center

In the finite exception list of §63 retain just the
refined vertices at those $c$ incident to edges between
different centers, plus the two distinguished ends.
This is still a finite list. Consider a run of horizontal
edges outside it, so (89) persists by §63. At every
intervening vertex $R_V$ lies wholly on the two
indicated horizontal intervals $I,J$ as a pair.
Consequently even the **vertical** part of $M(c)$
there is in its horizontal part. Indeed it has both
$A,P$ on $H$, hence center $O$. Its vertical line
intervals for $B,C$ admit a witness in $R_H$, so
linear interpolation at that center puts the actual
pair of times in $R_H$ by §62. In the horizontal part
the two line intervals are also necessarily $I,J$.

Thus the aligned continua of the run and the compact
connected components used at its intermediate vertices
are all horizontal, with the same $R_H,I,J$. If a
center repeats, this entire intervening connected set
lies in $M(c)$ of the first occurrence, since the
witness for $I,J$ there continues to apply. Hence the
repeated vertex is the **same refined vertex**. This
proves the bound for simple paths, also for vertical
runs.

Apply the compact quotient argument of §63. Over the
label (89) there are still only finitely many classes
in the continuum considered there. For any one center
the label specifies $c$ as before, and we have proved
finiteness of its refined vertices with the specified
incidence. This gives the same contradiction and
proves the proposition.

### Protected sets

One may impose a common closed restriction on the
geometric aligned tuples throughout this proposition
provided the aligned continua retained in §61 satisfy
it, and in the finite-mesh argument the allowed
positive $h$ choices still have uniformly boundedly
many components. Use the analogous condition for a
vertical edge. In particular it suffices to have the
fiber bound only at center coordinates separated from
the finite grid, by selecting an inner interval on the
way to a different center. Removing finitely many open
slices over subintervals of a reflected graph, independent
of the supported length, costs nothing on that axis.
The two directions must use compatible restrictions at
their common placements. This formulation requires
checking the restriction on the interpolations themselves,
not only on the marks of an exterior link.

## 66. The two parameters at one center

Fix $c=(O,R_H,R_V)$ in §65. Take $O=0$ and write the
matched pairs in the two interval graphs of §64 as
$$
       A,P=(\mp h(t),u(t)),\qquad
       B,C=(v(s),\mp k(s)).
$$
Allow either graph to be a point. Collapse every interval
component of $u=0$ in the first parameter interval and
every interval component of $v=0$ in the second. Write
$X,Y$ for the respective images of these contact sets.
They are compact zero-dimensional subsets of compact
ordered intervals. One explicit coordinate on the first
quotient interval is the length of the open set $u\ne0$
up to the given parameter, and likewise in the second.
After collapse $u,v$ are still continuous.

A component $x\in X$ specifies both horizontal line
intervals for $A,P$, and these intervals determine $x$
uniquely by (90) with the roles exchanged. Use the corresponding convention on $Y$.
A member of the horizontal part of $M(c)$ maps to the
pair consisting of this $x$ from its witness and the
collapsed $s$ coordinate. Use the interchanged map
on the vertical part. These maps are continuous by
compactness of the witness relation and uniqueness
after collapse, and they agree on the intersection.
We have therefore mapped $M(c)$ into
$$
         (X\times\text{second interval})\ \cup\
         (\text{first interval}\times Y).                    \tag{91}
$$
The inverse image of $X\times Y$ consists precisely
of the central tuples. Indeed a horizontal member with
$v=0$ already has its $A,P$ pair in $R_V$ by linear
interpolation from its witness.

**Finite cutsets.** Every subcontinuum of the image
in (91) is locally connected. In particular any two
different images in one component can be joined by an
arc of that image. To see this, take any level in a
complementary interval of $Y$. At that level $v\ne0$,
so a horizontal slot has moved at least $|v|$ along its
line from the central witness. Only finitely many
horizontal line intervals can do this. Each specifies
at most two possible $x$ by the interval graph
observation of §65. Thus the section is finite. Use
the interchanged observation at any level off $X$.
These levels are dense in each nontrivial quotient
interval. It follows that there are arbitrarily small
open rectangles with finite relative boundary.

For clarity, in a continuum the component of a point
in such a closed rectangle with the point in its
interior is a neighborhood of the point. If the
rectangle misses part of the continuum, every component
in the rectangle meets its boundary by boundary
bumping. Thus there are only finitely many components
and the indicated one is relatively open in the closed
rectangle. This gives local connectedness, and arcwise
connectedness follows by the usual theorem for compact
locally connected metric continua. The proof works also
after further closed restrictions on $M(c)$.

### Restriction to positive sizes

For §§67–68 fix $\lambda>0$ and require $h,k\ge\lambda$
for the actual half-lengths, including all witnesses
in the construction of $M(c)$. Use one component of
each parameter graph restricted by its own half-length
bound. Thus each graph is again an interval graph and
its witness contacts are defined after this restriction.
Use $X,Y$ for the new sets.

This version applies to any compact connected part of
$M(c)$ with the lower bound and containing a central
tuple, without having assumed the witness bound.
Indeed split that connected part by the closed horizontal
and vertical parts. Each component of either meets
their intersection. Otherwise clopen separation within
the closed part would disconnect the whole. On a
horizontal component the line intervals do not change,
so an intersection member supplies an admissible
central witness throughout. Its reflection component
with the bound is uniquely determined by the line
intervals, by linear interpolation between any two possible
values of the supported half-length.
The other clipped reflection component is supplied by
the reflected time pair itself. These labels are continuous
by compactness and agree on the intersection, so both
are constant on the connected part.

At a central pair of labels $x,y$ with one admissible
cyclic tuple, all choices of their two half-lengths
are connected by linear interpolation with unique
inverse times. Indeed the two width ranges are closed
intervals. Positions stay distinct, so cyclic order
persists and the gaps are unique. The same reasoning
works on each of the horizontal or vertical comparisons
below. In this positive version there is no further
identification of gap choices.

## 67. When a finite chain lifts inside one component

Use the positive version of §66. At $x\in X$ take
the full abscissa intervals of the two horizontal
line intervals on $f$. Vary $A,P$ on them subject
only to $P_x-A_x\ge2\lambda$. Write the possible
center abscissas as
$$
                         [-a_-(x),a_+(x)] .
$$
This is an interval containing zero, by convexity
and the witness. Use $[-b_-(y),b_+(y)]$ for the
center ordinates allowed by the vertical slots at
$y\in Y$. We call these numbers capacities. A coordinate
is active if one of its capacities is positive. At
a central tuple call the pair active if at least
one coordinate is active.

The capacities have the following properties.

1. For any positive threshold only finitely many
   coordinates have a capacity above that threshold.
   Use the proof of the finite cutset observation.
2. Except possibly at the at most two $x$ meeting
   the endpoints of the first graph, $a_-=a_+$.
   Indeed an interior contact interval on the graph
   ends with departures from the horizontal approaching
   on both slots simultaneously. The two maximal
   horizontal intervals in time must end there on
   their respective sides. At the other end the same
   holds. Thus the line intervals are exactly paired
   by reflection along this contact interval. In the
   singleton case neither slot can have a horizontal
   time interval. The condition on the length preserves
   symmetry of the possible center displacements.
   Use the interchanged statement for $y$.
3. At a simultaneous lower or upper end with both
   line intervals nontrivial and both extending in
   the same longitudinal direction, the corresponding
   coordinate is isolated among the active coordinates.
   In fact nearby different central widths would put
   one of the two positions in the open part of its
   used straight time interval, impossible by S and
   the fact that the graph continues off that line
   on the indicated side. More explicitly the
   preimage of either of the two time intervals in
   the graph is relatively a union of at most two
   closed intervals, each consisting entirely of
   contacts. No other contact component approaching
   the given one can meet those intervals. Equal
   widths alone cannot give active interior components
   by property 2.

**Finite geometric chain theorem.** Suppose every
coordinate with just one positive capacity is isolated
among the active coordinates of its own graph. Then
any two active central tuples in one connected component
of the positive version of $M(c)$ can be joined by a
finite chain of geometric horizontal or vertical
comparisons, with their full orders retained and at
the same positive lower bounds. In particular one may
allow arbitrary simultaneous lower and upper ends
as in property 3. The possible extra hypothesis
concerns a one-sided displacement with no corresponding
positive line interval on the partner slot.

### The comparison graph

On the full set $X\times Y$ allow the following moves,
at first ignoring cyclic order. At fixed $x$ go from
$y$ to $y'$ if
$$
        -a_-(x)\le v(s)\le a_+(x)
                \quad\text{throughout }[y,y'] .                \tag{92}
$$
Read $s$ in the collapsed coordinate and use unoriented
intervals. At fixed $y$ use the interchanged rule with
$u(t)$ on $[x,x']$.

A finite chain from an actual switch lifts to geometric
comparisons on $f$. For (92) run through the original
uncompressed reflected time interval. At each $v$
choose the largest allowed horizontal half-length.
If the leftmost allowed abscissa of $A$ is $l$ and
the rightmost of $P$ is $r$, this length is
$\min(v-l,r-v)$, a continuous choice, since feasibility
is already known. Lift by the line intervals and
interpolate centrally to prescribed widths at the
ends. The whole comparison keeps its cyclic order by
§66. It belongs to the horizontal part of the same
space by the two witnesses. Conversely, two central
tuples in a connected subset of the horizontal part
satisfy (92), since its line intervals are fixed and
its reflected projection is connected.

It suffices to separate by an invariant clopen any
two active pairs that cannot be joined by finitely
many moves. Indeed its two colors pull back to the
central tuples. They are constant on the intersection
of each horizontal component with the central tuples
by (92), and likewise for vertical components. By
clopen separation in the component spaces the colors
extend to both closed parts. They paste continuously,
so tuples in one connected component cannot have
different colors.

### Symmetric capacities

First take $a_-=a_+=a$ and $b_-=b_+=b$ everywhere.
Put
$$
       d_Y(y,y')=\max_{[y,y']}|v|,\qquad
       d_X(x,x')=\max_{[x,x']}|u|.
$$
These are compatible ultrametrics. Distinct contacts
have a complementary gap between them after collapse,
the strong triangle inequality follows by taking the
union of two intervals, and continuity follows from
continuity on the collapsed intervals and compactness.
The moves are thus horizontal at $x$ up to radius
$a(x)$, and vertical at $y$ up to radius $b(y)$.

Let $D$ be a class under finite chains of moves. Write
$\alpha,\beta$ for the maxima of $a,b$ on its two
projections. They are attained by property 1, also if
zero. Suppose both are positive, attained at $x_*,y_*$
respectively. Let $U$ be the closed $d_X$ ball of
radius $\beta$ about $x_*$, and $W$ the closed $d_Y$
ball of radius $\alpha$ about $y_*$. Then
$$
        (\{x_*\}\times W)\ \cup\ (U\times\{y_*\})
                      \ \subset\ D\ \subset\ U\times W .
                                                               \tag{93}
$$
The outer inclusion follows by the strong triangle
inequality on finite chains, and the inner one by the
two individual moves at the maximizing coordinates.

The rectangle $U\times W$ is clopen and invariant.
Indeed $a\le\alpha$ on all of $U$ by the inner
inclusion, and similarly for $b$ on $W$. Two such
classes not separated by either rectangle are equal.
Their rectangles coincide since the class projections
are the full coordinate balls in (93), and the two
inner crosses intersect.

If $\alpha>0$ and $\beta=0$, the class is
$\{x_*\}\times W$ with $b=0$ on $W$. Take arbitrarily
small clopen neighborhoods $U$ of $x_*$ on which
$a\le\alpha$, possible by property 1. The rectangles
$U\times W$ are invariant. This separates the class
from any point outside it. Use the interchanged argument
if only $\beta>0$. This proves the required clopen
separation for active pairs in the symmetric case.

## 68. The asymmetric ends of the two graphs

Continue the proof of §67. Use first the symmetric
moves for
$$
                  a=\min(a_-,a_+),\qquad b=\min(b_-,b_+).
$$
Let $q$ map $X\times Y$ to its quotient $Q$ by all
clopen colors invariant under these moves. Explicitly
take the image in the product of the two-point spaces
of all such colors. It is compact Hausdorff and
zero-dimensional. By §67 two points with $a+b>0$
have the same image exactly when they are joined by
a finite symmetric chain. This need not have been
proved on the set $a=b=0$.

Consider a one-sided $e\in X$, so $a(e)=0$ and the
larger capacity is positive. By hypothesis choose
a clopen neighborhood $U_e$ meeting no other active
coordinate of $X$. These neighborhoods can be disjoint
for different $e$. Let $L_e$ be the image of
$\{e\}\times Y$ in $Q$. Similarly for a one-sided
$d\in Y$ use a neighborhood $W_d$ and the image
$L'_d$ of $X\times\{d\}$.

* For each $e$, except at finitely many $y$, a fiber
  of $q$ through $(e,y)$ stays in $U_e\times\{y\}$.
  Indeed an exit from $U_e$ has a fixed positive
  $d_X$ distance cost. Only finitely many $y$ have
  $b(y)$ that large. Away from this finite list take
  arbitrarily small clopen neighborhoods $W$ missing
  it. Then $U_e\times W$ is invariant, since $a=0$
  throughout $U_e$. Use the reversed statement at $d$.
* The finitely many sets $L_e,L'_d$ have pairwise
  finite intersections. This is immediate for two
  different $e$ by the preceding property. For $e,d$
  use it in both directions. Apart from the two
  finite exception lists an intersection must use
  $(e,d)$ itself.

* No new identification of **active** points was
  introduced by $q$ beyond finite chains. Indeed the
  only new case is a point with $a=b=0$ on one
  of these exceptional rows or columns, say $(e,y)$.
  It is off the finite exit list, so another active
  representative must have the same $y$ in $U_e$.
  If $y$ itself has no positive capacity, only $e$
  is active there. If $y$ is one-sided too, $(e,y)$
  is a singleton fiber since arbitrarily small
  clopen rectangles inside $U_e\times W_y$ have all
  symmetric capacities zero.

On the copy of $Y$ at $e$ impose now the full
horizontal moves (92). These alone form a closed
equivalence relation with zero-dimensional quotient.
Indeed a violation between two labels occurs on a
complementary gap of $Y$ by continuity and $v=0$
on $Y$. Cutting inside that gap separates the two
classes by an invariant clopen. Passing instead to
$L_e$ only adds finitely many identifications, from
the finite exception list. The resulting quotient
remains compact Hausdorff and zero-dimensional.
Here we use that identifying finitely many compact
sets in a compact zero-dimensional Hausdorff space
has this property. Merge intersecting sets first
and take disjoint clopen neighborhoods of the
resulting finitely many classes. This observation
also applies to $L'_d$.

On the finite union of these compact subsets of $Q$
one can therefore impose all these identifications
by finite chains and still have a zero-dimensional
compact Hausdorff quotient. Indeed take the disjoint
union of their quotients and impose the finitely
many remaining point identifications at the intersections.
Off the union leave every point alone. Distinct points
of the resulting quotient are still clopen separable,
by extending its clopens on the compact union to $Q$
or by taking clopen neighborhoods off the union.

There remain at most finitely many unequal but
strictly positive pairs of capacities. Each such
coordinate contributes only finitely many further
compact identifications, since its symmetric radius
was already positive and balls of that radius form
a finite clopen partition of the other coordinate.
Apply the same finite identification argument.

All added identifications used active points. By the
third observation above every identification among
active points in the resulting quotient lifts to
a finite chain of the full moves. Its clopens give
the required separation, proving §67.

The proof allows the removal of whole crossings of
specified complementary gaps of $X$ or $Y$ from
(92), provided the preserved horizontal and vertical
comparisons in the application respect these removals.
For finitely many such gaps give them a symmetric
cost larger than every available capacity, taking
the maximum with the old ultrametric on every interval
that spans one of them. This remains a compatible
ultrametric since each cut is clopen. The argument
for one-sided moves uses the additional cuts directly.

The finite-chain assertion does not cover a limiting
endpoint with **both** capacities zero, or a one-sided
coordinate with active coordinates accumulating on
it. The finite cutsets of §66 are independent of
these exceptions.

## 69. A test at two opposite ends

This and the next two sections concern the two reflection
graphs themselves. No actual link through the corner is
assumed. They apply to independent time intervals on the
ordinary walk; the four intervals need not occur in the
prescribed cyclic order.

Use the two pairs
$$
              (\pm h,u(h)),\qquad (v(k),\pm k)
$$
with $u,v$ Lipschitz, up to their endpoints. Suppose
$$
 \begin{aligned}
 &0<L<a,\quad u(h)=0\quad(a-L\le h\le a),\qquad
   u(h)>0\quad(a<h\le a+\eta),\\
 &0<d<b,\quad v(d)=v(b)=0,\qquad
   0<v(k)\le L/2\quad (d<k<b).
 \end{aligned}                                               \tag{94}
$$
Thus the second motion can be supported by the first
straight pair, even allowing use of its full center range.
For $h$ near $a$ on the right put
$$
                 F(h)=h^2-(u(h)+b)^2 .
$$

**Opposite-end test.** It is impossible for $F$ to be
nondecreasing there.

The interval $[a-L,a]$ need only be traversed in full
at the **negative** position, with the stated extension
of $u$ on that side. The positive position must have
the same off-axis graph for $h\ge a$ and some horizontal
interval ending at $a$ on its other time side. The
assumptions as written suffice in the application.
The two coordinate reflections and exchange of axes
give the other conventions.

### A section with one position extended on the straight side

Suppose $F$ nondecreasing. Write
$$
            G(k)=k^2-(v(k)-a)^2,\qquad
            G_p(k)=k^2-(v(k)-p)^2 .
$$
Since $G$ is Lipschitz and $G(d)<G(b)$, there are
points in $(d,b)$ with positive derivative. Let $k_*$
be their supremum. We shall choose a point $k_0$
of positive derivative as close below $k_*$ as needed.

Such choices are possible. If $k_*<b$, absolute
continuity makes $G$ nonincreasing on $[k_*,b]$,
so $k_*$ cannot itself have positive derivative.

At each point of $0<v<L/2$ the function $G$ is locally
monotone. Use the broken vertical theorem[†](#ref-broken-vertical)
with the axes exchanged. Its reflected graph is
$(\pm k,v(k))$, with positive width and bounded
variation of the other coordinate. At the anchor
$(a,0)$ the departure changes both coordinates, so
it does not have the perpendicular germ of alternative
1 there. Alternative 2 would require two perpendicular
rays on a graph of $v$ over $k$, including a segment
of constant $k$, impossible. The receiving abscissa
$2v-a$ is interior to the indicated negative horizontal
traversal. The numerical bound also gives $v-a<0$
throughout. This application does not require a genuine
crossing at $2v-a$.

Use
$$
 A=(-h,u(h)),\quad P=(p,u(p)),\quad
 B=(v(r),-r),\quad C=(v(s),s)
$$
with $a<p\le a+\epsilon$ the pin, and put $v_1=v(r)$,
$v_2=v(s)$, $u_1=u(h)$, $u_2=u(p)$. The three equations
are
$$
 \begin{split}
     p-h-v_1-v_2&=0,\\
     s-r-u_1-u_2&=0,\\
     D=(h+p)(v_2-v_1)+(r+s)(u_2-u_1)&=0 .
 \end{split}                                                  \tag{95}
$$
Take $s\in[k_0,b]$ and $r\in[k_0-\rho,b]$ with
$k_0-\rho>d$. Use $a-L\le h\le a+2\epsilon$.
Choose $\epsilon$ last, sufficiently small that
$F$ has the asserted order and $u_1+u_2<\rho$.

The first two residuals have opposite strict signs on
the two $h$ and the two $r$ faces respectively. At
a midpoint root with $s=b$,
$$
       D=-(p^2-h^2)+(2b-u_1-u_2)(u_2-u_1)<0.
$$
Indeed $v_1>0$, so $h<p$. Use $F(p)\ge F(h)$,
extending $F$ to the straight side by $h^2-b^2$,
if $u_2>u_1$. The other case is immediate.

At a midpoint root with $s=k_0$ we have $h<a$
since $v_2>0$ is fixed. Thus $r=s-u_2$ and
$$
                  D=G_p(s)-G_p(r)>0 .                        \tag{96}
$$
This follows by positive differentiation of $G$ at
$k_0$ and the uniform Lipschitz bound on
$(G_p-G)/(p-a)$ in $k$. In fact (96) without the
strict sign holds at all midpoint roots with $h\le a$.

This is degree one modulo two in $h,r,s$. One can
first homotope the last residual to an affine function
of $s$ with these two signs, then use the strict
signs on the other faces. We have positive clearance
for the two lengths. For every closed pin interval
inside $a<p\le a+\epsilon$ the boundary assertions
are uniform. By N §§1–2 with W in all four positions
there are connected limits on the walk between the
two pin faces. Use $p$ as fourth test and first keep
the pin away from $a$. Let the nearer end decrease
to $a$, by diagonal selection on the stages. This
gives a link in the closed box with
$a\le p\le a+\epsilon$ meeting both extreme values,
with the lower endpoint $a$ now included. Every
member there has
$$
         r=s=k,\qquad h=a-2v(k),\qquad k_0\le k\le b
                                                               \tag{97}
$$
by (95). In particular all such members have the
same horizontal direction.

## 70. Single assignments in the opposite-end test

We rule out any limit on single assignments spanning
from $p=a$ to any strictly larger value in the box.
The choice of $k_0$ will work for all of them.
By N §2 the assignment stabilizes on a subsequence.
The $P$ position moves with both coordinates varying
on every interval starting at $a$.

We first record a useful observation. If the two
$k$ intervals of $B,C$ in such a limit overlap in a
nontrivial interval, then the assignment is impossible.
Indeed in the parallel case reflection in the horizontal
forces their common line direction horizontal or vertical.
The coordinate $k$ varies, and vertical parallels cannot
carry $P$. In the conic and fan cases write the
assigned quadratic on $B,C$ as $Q$. A nonlinear level
containing the two reflected arcs must be invariant
under the reflection, by finite intersection of different
conics. Thus the center is on the horizontal and
$Q$ has diagonal quadratic part in these coordinates.
For perpendicular lines exchanged by the reflection
the same conclusion holds, as they must have slopes
$1,-1$. The complementary level on $A,P$ is then
given by $(x-x_*)y$ for some $x_*$. Its value is
zero by the position of $P$ at $p=a$. This cannot
carry $P$ at all nearby $p>a$.

If $h$ varies and ever lies below $a$, its support
must be horizontal by the interval property. The
opposite slot $P$ would use either a horizontal line,
or a perpendicular vertical one, impossible. If all
$h\ge a$ then (97) requires $k=b$ there. At $p>a$
we have $r<s<b$ by the strict $s=b$ exclusion.
The two $k$ intervals overlap as just excluded.
Thus only constant $h<a$ remains. In this case
$r,s$ must both move by N §2.

Only finitely many values of this constant are
possible, independently of $k_0$. Otherwise use
C Theorem 5. At a locally pure interior point of
the negative horizontal the assigned support of
$A$ must be horizontal too. Indeed at sufficiently
late stages the full projection of $A$ stays in
this pure interval. If the assigned support is
not horizontal, $A$ stays fixed at that stage by
finite intersection. It cannot be the gate on a
moving principal part, since a gate on the indicated
line belongs to no other listed support. With $A$
fixed each of the other finitely many gates gives
only finitely many tuples on the assignment, by
the two-fixed-position argument of N §2. This
cannot give a nonconstant connected family. Equivalently
one may use a moving one-gate part of the family as
in G §§5–6. The line case at the zero of two
assigned perpendicular lines is covered by the
same gate exclusions. This proves finiteness.
The value $h=a-L$ itself is impossible by (95)
at $p>a$.

### The two sides of a possible common $k$

Now fix a candidate constant $h$ in $(a-L,a)$.
There is just one $k$ at (97) in this limit.
Otherwise the two $k$ intervals overlap nontrivially.
Thus
$$
  v_0=v(k)=(a-h)/2,\qquad
  r\le k\le s
$$
on the limit, since $r<s$ at $p>a$ and overlap is
excluded. Each interval extends a positive amount
on its own side. On these sides $v$ has one-sided
derivatives $n_-,n_+$ at $k$ by the stabilized
supports and the Lipschitz bound. Likewise
$m=u'_+(a)$ exists, finite, by the $P$ support.
In particular $m$ is fixed by the original graph,
independent of $k_0$ or the assignment whenever
this case occurs.

Take $p\downarrow a$ on this limit and write
$\delta=p-a$. By (95)–(96),
$$
 \begin{split}
       s-r&=u(p)=O(\delta),\\
       v_1+v_2&=2v_0+\delta,\\
       G(s)-G(r)&=2\delta(v_1-v_2)=O(\delta^2).
 \end{split}                                                   \tag{98}
$$
The monotonicity already proved holds near $k$,
since $0<v_0<L/2$. It cannot be nonincrease.
Otherwise $v$ strictly decreases there, by
$G=k^2-(a-v)^2$ and $a-v>0$, contradicting (98).
Hence $v_1\ge v_2$, and in particular
$v_1-v_0\ge\delta/2$. Thus $k-r$ is bounded below
by a positive constant times $\delta$.

The left derivative of $G$ at $k$ vanishes by
monotonicity and (98), so
$$
                  n_-=-k/(a-v_0)\ne0 .
$$
The same value for $n_+$ is impossible. It is
excluded for parallel supports by reflection of
the two nonzero slopes. Otherwise use coordinates
$(z,y)=(x-v_0,y)$ and write the quadratic on
$B,C$ as
$$
             Q=\alpha(z^2-y^2)+2\beta zy+cz+e y
$$
up to a constant. Equality at $(0,\pm k)$ gives
$e=0$. Equal nonzero slopes $n_-,n_+=n$ would
give
$$
        (c\pm2\beta k)n=2\alpha k ,
$$
so $\beta=0$. This again gives the impossible
complementary zero level on $A,P$.

Consequently $s-k=o(\delta)$. Indeed on a subsequence
where it were bounded below by a positive multiple
of $\delta$ the right derivative of $G$ would vanish
as well. Equation (98) now gives $v_1-v_0\sim\delta$
and $k-r\sim m\delta$, with $m>0$. Thus
$$
                         m=(a-v_0)/k .
$$
For each of the finitely many $h$ this leaves only one
possible $k$. In choosing $k_0$ close below $k_*$
exclude all these finitely many candidates strictly
below $k_*$. No candidate at or above $k_*$ works.
Indeed $G$ is nonincreasing on $[k_*,b]$, already
excluded except possibly at $k=k_*$. There local
nondecrease would force a constant interval on the
right, again giving the excluded value of $n_+$.
This completes the single-assignment exclusion.

## 71. The direction in the opposite-end test

It remains to consider a network. Pass to a limit of
its exact-direction marks. These include a mark at
$p=a$ and one with $p>a$. Otherwise use N §1 on
closed pin bands avoiding the limiting marks.
For example, if all limiting marks are at $p=a$,
take a connected part with $a+\xi\le p\le a+\epsilon$ spanning those values, at sufficiently
late stages for each fixed $\xi>0$. It misses the
exact marks and lies on a single assignment by
N §3. Letting $\xi$ decrease diagonally gives the
excluded assignment of §70. If no mark is at $a$
use the pin band up to some fixed value below all
the marks, letting the nearer pin tend to $a$.

By (97) the limiting common direction is horizontal.
Apply N §3. In the resulting connected continuum the
four positions still lie on the indicated individual
graphs in the indicated intervals. It contains both
pin values just found. At every member with $p>a$
we have
$$
                   u(h)=u(p)>0,\qquad a<h<p .
$$
Indeed equality $h=p$ by midpoint would require
$v_1=v_2=0$, hence $r=s=b$, impossible at this
positive height. But for a small positive level of
$u$ the continuum has to reach the first abscissa
$p$ attaining that level, starting from $a$.
No smaller $h\ge a$ can give the same value.
This proves the opposite-end test.

## 72. An entire turn with both displacements available

We give a useful version of §§69–71 that needs no check
of the two derivatives at the switch. Use (94), with
the positive graph $u$ now one **whole** gap
$$
       u(a)=u(a')=0,\qquad 0<u(h)\le M/2
                         \quad (a<h<a')
$$
and with the vertical pair continued on its straight
interval $[b,b+M]$. Here $a'>a$ and $M>0$.
All intervals including their continuations are on
the indicated visits of $f$. The assumptions are
inconsistent. In particular these two gaps cannot
be used consecutively, one on each axis, in their
respective available center ranges.

By §69 it suffices to verify the order of $F$ on
a right neighborhood of $a$. Whenever $0<u<M/2$,
$F$ is locally monotone by the broken vertical theorem
as in §69. The reflected graph over $h$ is Lipschitz,
the departure at $-b$ changes both coordinates, and
the receiving ordinate $b+2u$ is interior. If $u$
never reaches $M/2$ this gives monotonicity on the
gap, with the required order by the two end values.
Here one uses the theorem on the entire interval,
including to rule out a turn across a constant stretch.

Suppose therefore that $u(g)=M/2$ for the first
time at $g$, and $F$ fails the assertion at $a$.
Then $F$ is nonincreasing from $a$ to $g$,
with $F(g)<F(a)$. Its minimum there is attained
on $[t,g]$ for some $t>a$, possibly $t=g$.
The variable $u$ is strictly increasing up to $g$
by the formula for $F$. At all $h>g$ in the gap
we have $F(h)>F(g)$ since $u(h)\le M/2$.

Take $h_-<t,\ h_+>g$ as close as desired with
$F'(h_-)<0<F'(h_+)$, by absolute continuity.
Fix a small padding of this interval still in the
open gap. In (95) pin $r<b$ very close to $b$,
use $h\in[h_-,h_+]$, $p$ in the padded interval,
and $s\in[b,b+M]$ on the vertical. Midpoint gives
$$
          p=h+v(r),\qquad s=r+u(h)+u(p).
$$
Both outputs are interior with slack for each such
$r$. In particular $s<b+M$ even at the maximum of
$u$. At these outputs
$$
       D=F_r(h)-F_r(p),\qquad F_r(h)=h^2-(u(h)+r)^2 .
$$
It has opposite strict signs on the two $h$ faces
by the derivatives there, since $v(r)>0$ and the
difference $F_r-F$ has Lipschitz constant tending
to zero. Thus again the degree is odd after the
two eliminations, with separation for both lengths.
As in §§69,71 we obtain a limit from $r=b$ to
some $r<b$, and it suffices to exclude a connection
on one principal assignment from $r=b$ to any
lower value. Indeed at $r=b$ all tuples have
horizontal alignment, whereas at $r<b$ no tuple
has horizontal alignment since $v(r)>0$ and $C$
stays vertical with abscissa zero.

On such an assignment the position $B$ moves
with both coordinates varying. Thus $s$ is constant,
since movement of $C$ along a vertical would force
a parallel or perpendicular line for $B$.
The same purity argument as in §70 shows that $s$
can have only finitely many values. At $r=b$,
$$
             p=h,\qquad s=b+2u(h).
$$
Since $s<b+M$ somewhere, the second equality can
only hold at a width in $[t,g)$, if $h_-,h_+$ were
chosen sufficiently close. Indeed on the left
$u$ increases strictly up to $u(t)$, so finitely
many smaller eligible heights are avoided. On
the right $u$ stays arbitrarily close to $M/2$.
In particular $t<g$.

Both $h,p$ must move by N §2. Their projection
intervals cannot overlap nontrivially by the first
observation in §70, interchanging axes and using
$B$ as the position departing at $r=b$. They
therefore straddle their common value there, with
$p$ the larger since $p=h+v(r)$.
In particular $P$ uses an open part of the plateau
$[t,g]$. Its supporting arc is on
$$
                    x^2-(y+b)^2=F(g).
$$
When $F(g)\ne0$ this forces the complementary
level on $B,C$ to be one of $x(y+b)$, impossible
since $B$ starts at $(0,-b)$ and moves in both
coordinates. When $F(g)=0$ the $P$ support is a
line of slope one through $(0,-b)$. A parallel
assignment would give $u(h)$ slope minus one
on the interval of $A$, impossible by strict
increase up to $g$. In a perpendicular assignment
the complementary level has form
$(x-x_*)(y-y_*)$. Equal values at $(0,-b),(0,s)$
force $x_*=0$, and the center is on the $P$
line, giving $y_*=-b$. This again excludes $B$.
This proves the asserted incompatibility.

## 73. A shallow graph and a short gap

Here is an independent local comparison. It does not
require either pair to have straight parts or any of
the four low positions to satisfy a through condition.
Use (95) on two reflected graphs
$$
   (\pm h,u(h)),\quad a\le h\le A,\qquad
       (v(k),\pm k),\quad d\le k\le b
$$
with Lipschitz constants $U,V$, respectively, on $f$.
Put $\Delta=b-d>0$, with $a,d>0$. Assume
$$
 \begin{gathered}
 u(a)=0,\quad u(A)=\Delta/2,\quad
                 0<u(h)<\Delta/2\quad (a<h<A),\\
 v(d)=v(b)=0,\qquad v(k)>0\quad (d<k<b),\\
               U<a/b,\qquad UV<1 .                             \tag{99}
 \end{gathered}
$$
These conditions are incompatible.

Use $\ell=s-r$ as fourth variable,
$\Delta/2<\ell<\Delta$. On $d\le r\le b-\ell$,
the first equation in (95) implies
$$
  0<p-h=v(r)+v(s)\le V(\Delta-\ell),\qquad
         |u(p)-u(h)|<\Delta-\ell .
$$
Thus $u(h)+u(p)-\ell$ is negative when either
width is $a$, and positive when either width is $A$.
At $r=d$ we have $D>0$ on the first equation
alone, by $h+p\ge2a>2bU$ and $v(r)=0$.
At $s=b$ likewise $D<0$.

This is odd degree in $h,p,r$ for every such $\ell$.
First replace $D$ by an affine function of $r$ with
the indicated signs. While retaining the first
equation the sum residual can be replaced by
$h+p-a-A$, by the strict boundary inequalities.
In fact $p-h\le V(\Delta-\ell)<A-a$ since
$U(A-a)\ge\Delta/2$. The first equation can now
be interpolated to $p-h=0$.

Use N §§1–2 as before, obtaining a link from a
fixed such $\ell$ to $\Delta$. At $\Delta$ the only
tuple is
$$
                 h=p=A,\qquad r=d,\qquad s=b.
$$
A limit on one principal assignment cannot leave
this tuple. Both $h,p$ must move to smaller values
by the two face inequalities, so the projection
intervals overlap nontrivially. The reflection
argument in §70 applies. To check the zero level
here, each of $B,C$ is initially on $x=0$, so
the complementary level on them is zero. As soon
as $\ell<\Delta$ at least one of $r,s$ is in
$(d,b)$ and varies from an endpoint, impossible
on $x(y-y_*)=0$. The parallel case would use
a horizontal or vertical line through one of
these endpoints, equally impossible.

A network must have exact marks tending to the
terminal tuple and to a different one, by the pin
band argument of §71. N §3 therefore gives a
horizontal aligned continuum containing both,
still on the two pairs of graphs. The condition
on $\ell$ need not persist in the interpolation.
Here $h\le p$ with $u(h)=u(p)$. Near the terminal
tuple, $h=p$ forces $r=d,s=b$ and then $h=p=A$.
Thus a nonconstant continuum there leaving the
terminal tuple has a point with $h<p$. Take a
very small positive first record of
$\Delta/2-u(h)$ from $A$ downwards. No larger
$p$ can give that same value, a contradiction.
For this local use one can first take a component
leaving a small neighborhood by boundary bumping.
This proves the assertion.

The test remains valid when $U<a/b$ is replaced
by the secant inequality
$$
      |u(p)-u(h)|\le\frac{p+h}{2b}|p-h|
                 \qquad(a\le h,p\le A).                         \tag{100}
$$
Indeed $r+s<2b$ on the two faces in question.

## 74. Consequence for infinite sets of active coordinates

Return to §67. Call a nontrivial paired straight
interval **interior** if both its ends are strictly
inside its reflection graph in time. This means
that both slots have positions off the line arbitrarily
close to each end on the continuing side. For the
next argument it suffices to have this condition on
$f$ itself, even if a larger graph is needed.

Suppose each of the graphs has infinitely many active
coordinates. Discard their endpoint exceptions,
so each now gives a nontrivial interior paired interval.
All but finitely many are in any chosen neighborhood
of the set of accumulation points in the graph.
Their opposite width intervals have disjoint interiors
by S, and their lengths tend to zero. Take any
limiting widths $h_0,k_0$ of these active coordinates,
one in each graph. They are positive in the present
application. Then **every** interior paired horizontal
width interval $[p,P]$ has $p<h_0$, and likewise
every interior paired vertical interval $[r,R]$
has $r<k_0$. In particular each limiting width is
unique, the contacts can accumulate only from below
in width, and there are only finitely many active
coordinates below each fixed smaller width.

### Whole gaps near the accumulation points

Take a fixed interior vertical pair $[r,R]$.
Consider whole gaps between any two sufficiently
nearby distinct horizontal contacts tending in the
graph to a contact of width $h_0$. Here a whole gap
has nonzero displacement in its interior, with
zero displacement at its two ends. By reflection
write the displacement as $u>0$. Use M at $-r,R$.
The two targets $r+2u,-R+2u$ are in the required
open vertical intervals, and even in the corresponding
pure punctured intervals, by shrinking the windows
first using C Theorem 5. In case of a horizontal
germ in M take the whole width range short enough.

The two monotone quadratics $J_{-r},J_R$ have
identical increments between the end contacts.
This common increment cannot vanish: both functions
would be constant, fixing $u$ by subtraction.
Orient each gap with increasing end width. For
two times in this order interpolate the anchors
to the mean of their two $u$ values, which is
strictly between $-r$ and $R$. This gives
nondecrease of $h^2$, with equality forcing
constancy of both original quadratics between
the times, impossible. The gap is therefore a
graph with strictly increasing $h$. Directly,
for any $h<p$ in it,
$$
    -\frac{h+p}{2R-u(h)-u(p)}
        \le\frac{u(p)-u(h)}{p-h}
        \le\frac{h+p}{2r+u(h)+u(p)} .                           \tag{101}
$$
Thus $U\le\max h/r$ on sufficiently small gaps.

These conclusions hold also for a negative gap,
by reflection exchanging the two vertical slots.
The symmetric argument with $[p,P]$ fixed gives
$V\le\max k/p$ near $k_0$. There are arbitrarily
small whole gaps near each of our accumulation
points: take any two distinct paired intervals
sufficiently near it and use a complementary
gap in between.

### Applying §73

Suppose $r>k_0$ for one fixed vertical pair.
Choose $[p,P]$ sufficiently near $h_0$,
so $rp>h_0 k_0$. Then a sufficiently small
horizontal gap near $h_0$ has $U<a/b$ and
$UV<1$ for every sufficiently small vertical
gap near $k_0$, where $a$ is the lower horizontal
end width and $b$ the higher vertical one.
Fix that horizontal gap first. The vertical gap
may be taken so short that the horizontal
displacement reaches half its width change.
Truncate at first attainment. This is (99),
a contradiction. The same argument excludes
$p>h_0$ on any interior horizontal pair.

Suppose now $r=k_0$. S excludes contacts of width
strictly between $k_0$ and $R$ near the indicated
accumulation point. Thus the small vertical gaps
there all have $b\le k_0$. Take a sufficiently
small whole horizontal gap with lower width
$a<h_0$. Such gaps exist because the nontrivial
paired intervals approaching $h_0$ must be below
it in width, discarding at most the ones having
$h_0$ as an endpoint. From an end of such an
interval toward a nearby distinct one there are
off-line positions arbitrarily close in time, hence
gaps with at least one end below $h_0$.
On a fixed initial part of this gap take the
widths all below a fixed $p<h_0$ belonging to
a later paired interval $[p,P]$. This gives
$UV<1$ against every sufficiently small vertical
gap near $k_0$. Also (101) gives (100), since
$2R-u(h)-u(p')>2r$ on the gap for any two
widths $h,p'$ there. Again truncate at first
attainment and apply §73. This proves $r<k_0$.
The interchanged assertion follows in the same
way, proving the claimed restriction.

The same argument gives **isolation of contacts**.
In these two graphs every contact component of width
strictly below the corresponding limit is isolated
in the contact set after collapse. For clarity this
applies at any end of a component with this strict
inequality there. If horizontal contacts accumulated
at a width $a<h_0$, there would be arbitrarily
short whole gaps near that width. Take a fixed
horizontal paired interval of lower width $p>a$
and a vertical one of lower width $r$ sufficiently
near $k_0$ that $pr>ak_0$. Use now a fixed small
vertical gap near $k_0$ as the first motion in §73,
and the arbitrarily small horizontal gaps near $a$
as the second. The strict inequalities in (99)
hold by (101). This proves isolation.

In particular the two departing sides of every
interior paired interval below the limiting width
are immediately off the line. In a sequence of
distinct such intervals tending to any one contact
the adjacent whole gaps, on both sides, shrink to
that contact in the parameter graph. Indeed the
intervals are isolated, distinct gaps are disjoint,
and any gap can be adjacent to at most two intervals.
Here and below discard the at most two intervals
bounding an outside gap that does not return.
Thus both departures may be read as the Lipschitz
graphs of §74 on all sufficiently late intervals.

## 75. Using the upper vertical anchor at exact capacity

Here are the two forms of the argument of §72.
On a horizontal gap
$$
   0<c<h<a,\qquad u(c)=u(a)=0,\qquad
   0<u(h)\le M/2
$$
with $u$ Lipschitz, assume the paired verticals
of widths $[r,R]$, $0<r<R=r+M$. Write
$J_e(h)=h^2-(u(h)-e)^2$.
Call a departure at a paired endpoint **normal**
if it goes to widths outside the paired interval,
a **fold** if it goes back over that interval.
For these uses the departing portion is a Lipschitz
graph in the width, with displacement nonzero
immediately. A horizontal or vertical reflection
can make it positive.

* If the departure at $r$ is normal, $J_{-r}$
  is nondecreasing near $c$. This is exactly
  the pin proof in §72. It used no horizontal
  straight continuation, and no second contact
  of the pin with its axis.
* If the departure at $R$ is normal, $J_R$
  is nondecreasing near $a$.

To check the second assertion, failure is possible
only at exact capacity, by the broken vertical
theorem on the whole gap otherwise. Let $g$ be
the last point with $u(g)=M/2$. The same theorem
gives nonincrease on $[g,a]$, with maximum there
on $[g,t]$ for $t<a$ and $u$ strictly decreasing
throughout $[g,a]$. Every $h<g$ has
$J_R(h)<J_R(g)$. Take $h_-<g$ and $h_+>t$
arbitrarily close with derivatives respectively
positive and negative. Pin $s>R$ in (95) on the
normal departure, using the vertical at $B$.
Midpoint and the residual become
$$
       p=h+v(s),\qquad r'=s-u(h)-u(p),\qquad
                      D=J_s(p)-J_s(h),
$$
where $B=(0,-r')$. Now $r<r'<R$ for $s>R$
sufficiently near $R$ on the compact inner
bracket and padding. As in §72 the degree is odd
and the direction at the limiting pin forbids
a network unless an assignment leaves that face.

On such an assignment $r'$ must be constant at
one of finitely many heights. Thus the common
width at $s=R$ must be in $(g,t]$ by taking
$h_\pm$ sufficiently close, since
$r'=R-2u(h)>r$ there. Again the projections
straddle their common width with $h$ on the
lower side. Hence $A$ uses an open part of
the plateau of $J_R$. For a nonlinear support
this forces the level $x(y-R)=0$ on $B,C$,
impossible. At zero level the $A$ support is
the line $y=x+R$. Parallel supports would
give $u(p)$ slope one, impossible by strict
decrease. For perpendicular supports equality
of the complementary values on $B,C$ when
$s=R$ forces center abscissa zero, hence center
$(0,R)$ on the $A$ line. This again forces the
same impossible zero level.

## 76. Test at an inner end

Use a normal departure at the inner horizontal
width $a>0$, hence
$$
  u(h)=0\quad(a\le h\le a+L),\qquad
      u(h)>0\quad(a-\eta\le h<a),
$$
with $L,\eta>0$ and $a>\eta$. Take any vertical
gap with $0<d<b$ and
$$
     v(d)=v(b)=0,\qquad 0<v(k)\le L/2
                                  \quad(d<k<b).
$$
Use Lipschitz graphs throughout. These are the
paired passages of the walk as above. Then for
**no** $T>d$ is $J_T$ nondecreasing near $a$
on the left.

Suppose it is. By the first part of §75,
interchanging axes and using the normal departure
at $a$, the function
$$
                 G_a(k)=k^2-(v(k)+a)^2
$$
is nondecreasing immediately to the right of $d$.
Consequently $G_p$ is strictly increasing there
for $0<p<a$. For an increase of $v$ use
$G_p-G_a=2(a-p)v+\text{constant}$. Otherwise
use the formula for $G_p$ directly.

Change the horizontal slots in (95) to
$A=(h,u(h)),\ P=(-p,u(p))$ and pin
$a-\epsilon\le p<a$. The equations are now
$$
 \begin{split}
       h-p-v_1-v_2&=0,\\
       s-r-u_1-u_2&=0,\\
       D=(h+p)(v_1-v_2)+(r+s)(u_2-u_1)&=0 .
 \end{split}                                                  \tag{102}
$$

Take $d\le r\le d+\delta$, $d\le s\le d+2\delta$ in the indicated interval of increase,
with $2\delta<b-d$. Use $a-2\epsilon\le h\le a+L$.
Take $\delta$ so small that all values
$a+2v(k)$ on this interval except the value at
$d$ are strictly inside the pure horizontal
interval immediately after $a$. Choose $\epsilon$
last, with $u_1+u_2<\min(\delta,T-d)$.
There are strict opposite signs of the first
two residuals on the $h$ and $s$ faces
respectively. At midpoint solutions with $r=d$,
$$
             D=-(h^2-p^2)+(2d+u_1+u_2)(u_2-u_1)<0 .
$$
In fact $h>p$ since $v_2>0$. If $u_2>u_1$ use
$$
            h^2-p^2\ \ge\ (2T-u_1-u_2)(u_2-u_1)
$$
by the asserted order, continuing $J_T$ onto
the horizontal. At $r=d+\delta$ we have
$h>a$, by the fixed positive $v_1$, and
$D=G_p(s)-G_p(r)>0$. These give odd degree
for every pin by (102).

At the limiting pin $p=a$ the tuples have
$r=s,\ h=a+2v(r)$, so are horizontally aligned.
On a single assignment leaving that face
$P$ moves in both coordinates. Hence $h>a$
there is impossible, by purity and the argument
of §70. At $h=a$ we necessarily have $r=s=d$.
Both vertical widths then move to larger values
by the $r=d$ exclusion, and the overlap argument
of §70 applies again. Finally in the horizontal
interpolation of N §3 every $p<a$ requires
$p<h<a$ with $u(p)=u(h)>0$, impossible at a
first positive record from $a$ downward. This
proves the assertion.

## 77. Which sides can be used at small switches?

Continue with two infinite sets of active coordinates
and the strict positive bounds of §67. Unless explicitly
qualified, statements for all **late** paired intervals
mean after discarding finitely many of those intervals.
The calculations here concern the full geometric moves
of (92); no density of marks on a move is needed.

**Outer ends.** On both graphs all late outer
departures are normal. To see this take one fixed
late horizontal inner end $a$, so its adjacent gap
is a Lipschitz graph as above. We claim this end
gives a strict reverse sign in (52) against all
sufficiently late vertical outer ends $R$. Explicitly,
on the departure,
$$
                    h^2-a^2-u^2+2R|u|>0
$$
arbitrarily close to $a$. This is immediate at a fold.
Otherwise take a tiny vertical gap touching a paired
flat below $k_0$, so its low width $d$ satisfies
$d<k_0$. Take it small enough to be supported
by the horizontal flat starting at $a$. Use a
fixed vertical paired interval with upper width
$T>d$, $T<k_0$. M gives monotonicity of $J_T$
near $a$ after taking the sign of $u$ positive,
as the target is on the pure punctured interval
at the opposite end and the horizontal departure
is on just one side. By §76 this cannot be
nondecrease. Thus $J_T(h)>J_T(a)$ arbitrarily
near $a$ on the left. Increasing $T$ to $R$
only improves the strict sign.

Now a vertical outer fold automatically has
$k^2-R^2-v^2-2a|v|<0$, giving both forbidden
strict reversals in (53) of [Steps](several-axes.md).
This proves the assertion, also with the axes exchanged.

**Inner departure on a move.** Suppose $x,y$
are late ordinary paired intervals. By ordinary
here we mean interior intervals with both gaps
as in §74. If there is a nonconstant move of
each kind at $(x,y)$, neither can depart through
a **normal inner** end. It suffices that the
two adjacent gaps used can each be covered by
the other flat's capacity.

Indeed take a normal inner horizontal end $a$
with continuation $[a,a+L]$, and write $[r,R]$
for the vertical pair. For late ordinary paired
intervals the two capacities are $L/2,(R-r)/2$
respectively. Here the positive length cutoff
does not shrink them: the intervals themselves
are above the cutoff, and the maximum displacements
use the two end widths. All hypotheses are
unchanged by taking both displacements positive.
If the vertical motion leaves at $R$, necessarily
normally, apply §72 with roles reversed.
If at $r$, the low width $d$ of the vertical
gap is at most $r$, even at a fold.
By the second part of §75, using the **other**
vertical end $R$, $J_R$ is nondecreasing near
$a$. This contradicts §76 with $T=R>d$.

### One-sided coordinates

Call $e\in X$ one-sided if exactly one capacity
there is positive. Assume $e$ is approached by
distinct active coordinates. Then $e$ is an endpoint
of its graph. Its witness has width $h_0$.
One slot is stationary on its line interval, and
the other has just a ray to larger width from
this end. Indeed there are paired widths below
$h_0$ approaching this visit. An extension on
either side to smaller widths would violate S.
Two outward extensions would give both capacities
positive since $h_0>\lambda$. Thus after reflection
the moving slot is $P$ at $+h_0$ and $e$ allows
positive displacements. By S all contact widths
sufficiently near $e$ are $\le h_0$.

Here is a useful alternative:
* either all inner departures of late paired
  intervals near $e$ are normal,
* or all late vertical inner departures are
  normal.

Indeed if arbitrarily small horizontal gaps
near $e$ have high width $b<h_0$, repeat the
outer-end proof at a fixed late vertical **outer**
end. Its departure is normal, and this time
use §69 with such a horizontal gap and M at
a negative anchor $-T$, $b<T<h_0$, from
a later paired horizontal interval. Nondecrease
of $J_{-T}$ would imply nondecrease of $J_{-b}$
as the coefficient of the positive anchor
width only matters when the displacement increases.
More explicitly, writing the vertical graph as
$k,v(k)$ with $v\ge0$, use $J_{-T}$ when $v$
increases, and use
$J_{-b}=k^2-(v+b)^2$ itself when $v$ decreases.
This gives the forbidden order. Hence there is
a strict outer reverse sign against all horizontal
inner ends sufficiently near $e$. This excludes
horizontal inner folds there by (53).

The other possibility gives infinitely many
distinct gaps ending exactly at $h_0$ from below:
use the adjacent gaps at the outer ends of the
paired intervals approaching $e$. This precludes
a vertical inner fold. Here are the details,
which also explain why repeated visits at the
exact limiting width cannot simply be discarded.

Suppose there is such a fold at width $r$.
Choose two sufficiently small horizontal gaps
ending at $h_0$ from the same side of the axis,
say with positive displacements $u_1,u_2$.
They give different graphs on every common
terminal interval by S §1. On a common interval
choose $h_*<h_0$ with $u_2(h_*)>u_1(h_*)$,
interchanging the two graphs if needed. Pin
$B=(w,-k)$ on the fold, $k>r$ very close,
taking $w>0$ by reflection. Use
$A=(-h,u_1(h)),P=(p,u_2(p))$. Use a genuine
vertical for $C$. The outputs and remaining
equation are
$$
       p=h+w,\qquad C_y=k+u_1(h)+u_2(p),\qquad
       p^2-(u_2(p)+k)^2-h^2+(u_1(h)+k)^2=0 .
$$
Use $h_*\le h\le h_0$ and take $p$ from
just below $h_*$ to $h_0$. All ordinate
outputs are strictly in the pure punctured
interval after $r$, even at zero displacement,
since $k>r$ and the two gaps were chosen small.
At $h=h_*$ the residual under $p=h+w$ is
strictly negative for all close pins. At $p=h_0$
it is strictly positive. These are the two
ends of the interval cut out by $p=h+w$.
Thus the degree at each such pin is odd by
linear elimination, with a compact interior
vertical interval chosen for that pin. This is
impossible by the moving-pin proof of M §3.
Indeed its conclusion after the degree test
only uses $A,P,B$ off the axis, $C$ genuine
on it, W in the other slots and separation of
the lengths. Each small open pin interval
must be straight, with the line vertical or
horizontal or tending to vertical as the pins
approach the initial point. A single straight
germ by overlap cannot have these properties
and vary in both coordinates. This proves
the alternative.

### The forbidden sign near $e$

Every gap adjacent to a sufficiently late vertical
paired interval has displacement **negative**.
In particular at $e$ no horizontal move changing
$y$ can leave such a $y$ on either side.

For suppose $v>0$ on one such gap of lower
width $d<k_0$. We can assume the gap is sufficiently
small to have
$$
                  k^2-(v+h_0)^2
$$
nondecreasing on it: use M at the stationary
slot $-h_0$, receiving the other slot on the
pure outward ray at $+h_0$. The anchor has a
departure, in particular at times arbitrarily
close through the paired gaps. As throughout,
the two end values give the order.
Fix a vertical paired interval of lower width
$r>d$. Choose a very small horizontal gap
from a normal outer end near $e$. Its high
width is at most $h_0$, and $h^2-(u+r)^2$
is nondecreasing by M, taking $u>0$ by choice
of signs. Reflecting in the horizontal interchanges
the two vertical positions but preserves $v>0$.

Now use the **first** inequality of (62) in
Steps, interchanging the roles of the graphs.
The wide excursion is the fixed vertical gap
with initial width $d$, the short excursion this
last horizontal gap. The two anchors there
are $a=r,b=h_0$. Only a prefix of the wide
excursion is needed: in the proof from the
first-record test to the first inequality in
(62), the times of the wide excursion are in
a neighborhood of the first attainment of
half the short width change. The hypothesis
on the through support is used only at the
**lower width of the short gap**, here an end
with a preceding straight interval. Specifically
the calculation around (63) uses the two
orders and $b$ at least the high width of the
short gap. The no-exit and marked-slot tests
then use only this same neighborhood and that
one through condition. No estimate at the far
end of the wide excursion is used until the
second inequality in (62). Therefore the first
attainment requires vertical width at least
$r$. But taking the short gap sufficiently
small places it arbitrarily close to $d<r$.
This proves the forbidden sign.

All statements for a one-sided $e$ have the
interchanged versions on the other graph.

## 78. Finite chains without isolation

In §67 we can drop the isolation hypothesis for
the following endpoints. Exclude only the listed
cases and their versions with $X,Y$ interchanged.

* Both coordinates have zero capacity in both
  directions, as before.
* $x=e$ is one-sided and accumulated by active
  coordinates of $X$. The coordinate $y$ has
  zero capacities and is accumulated by active
  coordinates of $Y$ **on both sides** in the graph.

Every two remaining active central tuples in one
connected component of the positive version of
$M(c)$ are connected by a finite chain of geometric
comparisons.

The second exclusion concerns only an endpoint
at which no actual center motion is possible.
In fact on both sides arbitrarily close to $y$
there are gaps of the forbidden sign of §77.
Thus no passage along $H$ can leave this endpoint.
The two vertical slots are singletons on their
vertical lines, allowing no change of center
along $V$. Nor can the lengths change at fixed
center, by the one-sided description at $e$
and the singleton at $y$. These assertions also
exclude the start of any such aligned comparison
down to zero by working first at positive sizes.
In a comparison with attachments, neither of
the two vertical-slot visits has a line or conic
germ on **either** side. Indeed the active intervals
on both sides give distinct straight traversals
there separated by departures, by the interval
graph property of §64. Thus no limit on one
assignment can depart from this positive tuple
either, by N §2. In particular there is no direct
attachment of a principal end there.

### Invariant rectangles at a one-sided endpoint

Use $a,b$ now for the minimum capacities and $q$
for the compact zero-dimensional quotient from
§68. Suppose $e$ is one-sided, accumulated by
active coordinates. If $b(y_0)=0$, the fiber
of $q$ at $(e,y_0)$ is a singleton, **except
possibly** at the second exclusion just listed.

If the active $Y$ coordinates do not approach
$y_0$, take a small ball about $y_0$ with
$b=0$ throughout. Take a still smaller ball
about $e$ with horizontal capacities $a$ below
the radius of the first. These give arbitrarily
small invariant rectangles as required.

Otherwise both graphs have infinitely many active
coordinates. Use one of the graphs with all nearby
late inner departures normal, as supplied by §77.
It can be chosen so the nearby active coordinates
approach on just one side: this is automatic on
$X$, and holds on $Y$ outside the second exclusion.
Name this graph the first graph, interchanging
the names in this calculation if necessary.
Write $x_0,y_0$ for the two chosen centers with
$a(x_0)=b(y_0)=0$. For the closed ultrametric balls
put
$$
    A(r)=\max_{d_X(x,x_0)\le r}a(x),\qquad
    B(s)=\max_{d_Y(y,y_0)\le s}b(y).
$$
Both tend to zero at zero by property 1 of §67.
Choose $r>0$ small. Put $s=A(r)$, $r'=B(s)$.
These are positive since active interior intervals
approach both coordinates. If $r'\le r$ use radii
$r,s$ for an invariant rectangle. If $r'>r$ then
$A(r')=A(r)$, so radii $r',s$ suffice.

To prove the equality, if the value grew, take
maximizers $x_1,x_2$ for $A(r),A(r')$ and $y$
for $B(s)$. All three are late ordinary intervals.
At each $(x_i,y)$ there is a horizontal move to
$y_0$ and vertical moves to both $x_0$ and the
other $x$ maximizer. But $x_1,x_2$ are distinct
and on the same side of $x_0$. Thus at one of
them these vertical moves leave in both directions
in the graph, including its normal inner end.
This contradicts §77.

This proves the singleton assertion. If the
vertical coordinate is itself one-sided, it is
an endpoint, so is not among the exceptions.
Combined with §68 for isolated one-sided coordinates,
we obtain the following. On the allowed endpoints
of the theorem two representatives with equal
$q$ image can be joined by a finite chain of
symmetric moves. Indeed §67 already gives this
when both have positive minimum capacity in at
least one coordinate. An allowed active point with
both minima zero has singleton fiber by the
rectangle proofs, using arbitrarily small such
rectangles within $U_e\times Y$ in §68 in the
isolated case. A point of the second exclusion
does not occur in a **nontrivial** additional
move on either axis by §77. Thus for the theorem
it suffices to show that imposing all the additional
moves by finite chains on $Q$ still gives a compact
Hausdorff zero-dimensional quotient.

### The only possible accumulation of row identifications

On each of the finitely many one-sided rows
$\{e\}\times Y$ impose the full horizontal
equivalence (92), and likewise on the columns.
On one row these classes are order convex, with
compact zero-dimensional quotient as in §68.
The nontrivial classes are a null family: their
disjoint interval hulls have lengths tending
to zero in the ordered quotient interval of §66.
Their images in $Q$ are also a null family.
Here we may use metrics, since all the underlying
compact spaces are metrizable and the quotients
considered have closed equivalence relations.

Set aside finitely many nontrivial classes on
each row as follows, also on columns. We describe
the compact set $F_e\subset Y$ obtained by taking
the closure of the union of the classes **not**
set aside, considering only nontrivial classes.

1. If $e$ is isolated among active coordinates,
   set aside classes touching the finite exception
   list of §68. On the complement of this list
   $q$ restricted to the row is injective. Its
   fibers meet no other one-sided row or column
   except possibly at the finitely many row-column
   intersections. Indeed they stay in
   $U_e\times\{y\}$, and at a one-sided $y$
   the fiber is a singleton by the rectangle
   argument. Set aside the classes through these
   intersections too. Include all the indicated
   exceptional $q$ values in a finite list $D$.
2. If $e$ is accumulated, only finitely many $y$
   with $b(y)>0$ can be used by nontrivial
   additional moves there, by §77 if there are
   infinitely many active $Y$ coordinates.
   Set aside their classes and again the ones
   through row-column intersections. Include
   these exceptional values and the images
   of the at most two graph endpoints of $Y$
   that are contacts in $D$. Every other
   point of $F_e$ has $b=0$, since the late
   active coordinates are isolated contacts
   by §74. More explicitly one may include
   in $D$ the finitely many active coordinates
   outside that isolation assertion.

For a row of type 2 the only possible remaining
failures of injectivity on $F_e$ are at the
accumulation set $Z_e$ of active $Y$ coordinates.
Its widths are all $k_0$. We need only consider
$Z_e$ when the second alternative of §77 was
needed for the rectangles: in particular there
is an inner fold in $X$. In that case include
$q(\{e\}\times Z_e)$ in a compact set $D_*$,
also doing this for the corresponding columns.
In all other cases there is no need to include
such a set, since the rectangles applied at all
$b=0$.

At most finitely many of the allowed nontrivial
row classes can meet this particular $Z_e$ in
two or more points. To see this, a sequence of
distinct classes with two such points would give
arbitrarily short intervals between distinct
contacts with both end widths $k_0$ and $v\ge0$
throughout. We use the allowed sign convention
at $e$. Use a fixed inner horizontal fold from
width $p$, with a pure punctured interval outwards
from $p$ as in §77. Then the proof of M gives
monotonicity of $k^2-(v+p)^2$ on each sufficiently
small such interval, **including** all its
zero displacements. Indeed in the pin test of
M §3 the anchor's absolute coordinate $p'$ is
slightly larger than $p$, by the fold, and the
opposite straight output
$p'+v_1+v_2$ is strictly interior for every pair
of parameters, with uniform slack for a fixed
pin. The entire uncompressed interval has
uniformly small displacement by continuity after
collapse. Thus M §1 and the two-triangle test
give the same contradiction to a turn; the
pin moves in both coordinates. Equal endpoint
values now force a constant quadratic, hence
travel on a single line or branch of a conic
with a repeated endpoint, impossible. Set aside
these finitely many further classes. The same
statements about $F_e$ hold if it is redefined
using the shorter list of retained classes.

### Passing to the quotient

Outside the compact zero-dimensional set $D\cup D_*$ of $Q$ the finitely many images of the
$F_e$ and their column counterparts are mutually
disjoint, each with unique preimages in its
indicated row or column. This follows from
items 1 and 2, using singleton fibers in the
accumulated case outside the listed exceptions.
Moreover the individual retained nontrivial
classes have pairwise disjoint images **on all
of $Q$**, and, after setting aside any that hit
$D$, each meets $D_*$ in at most one image point.
Indeed in item 1 use the whole-fiber restriction
to $U_e\times\{y\}$. In item 2 every member of
an actual retained class has singleton fiber,
even at a point of $Z_e$: two-sided accumulation
was excluded by the existence of a nontrivial
move. Thus it can belong to $D_*$ only by
its own $Z_e$ or by a listed row-column
intersection. These observations also show
that discarding classes hitting $D$ costs only
finitely many.

Identify all the retained image classes and
leave other points alone. This equivalence
relation is closed by the null-family property.
Its compact metrizable quotient is still
zero-dimensional. Here are details to account
for possible accumulating identifications.
The image of $D\cup D_*$ is homeomorphic to it.
Outside that image each row's compact support
$q(\{e\}\times F_e)$, after identification,
is locally zero-dimensional. In fact a compact
piece of its image disjoint from the exceptional
image is the quotient of its compact preimage
in $F_e$ by just the indicated row classes.
No other classes intervene. This quotient is
zero-dimensional by the clopen cuts of §68;
when a class has been omitted one can also
cut inside its interval hull between any two
different remaining points of that class,
in a gap of the zero-dimensional contact set.
Outside all the compact supports the quotient
is unchanged.

For clarity these statements cover the quotient
by countably many closed zero-dimensional sets,
by exhausting open subsets by compact sets.
A nontrivial component would, by Baire applied
on that continuum, contain a relatively open
nonempty part lying in a closed zero-dimensional
one. A small clopen in the latter intersection
inside that open part disconnects the component.
Thus there is no such component and compactness
gives clopen separation.

The remaining row and column classes give only
finitely many compact identifications, as do
the coordinates with unequal strictly positive
capacities by §68. These preserve clopen separation.
All identifications among allowed active points
lift by the rectangle argument and finite chains,
so the clopen extension in §67 proves the theorem.

The assertion is unchanged if finitely many
specified whole-gap crossings are forbidden as
at the end of §68. The invariant rectangle proof
uses only the resulting smaller balls, and the
geometric exclusions hold for the original,
larger family of moves.

## 79. A joint and a regular end at a switch

This part uses only short intervals of the ordinary
walk $f$. Use local coordinates as in AC of
[Vertical Center](vertical-center.md).
Here $A=(a,0), P=(-a,0)$, $B=(0,b),C=(0,-b)$
with $a,b>0$. Suppose the walk uses
**rightward** intervals at both $A,P$ and the
corresponding other sides admit the match
$$
                    (\pm(a+w),y).
$$
At $B,C$ suppose it uses vertical intervals of
widths $b+\sigma l$ for small $l>0$, where
$\sigma=\pm1$, and the other sides admit the match
$$
                      (x,\pm(b+d)).
$$
Positions with $y\ne0$ occur arbitrarily close to
the start, likewise $x>0$, and $x\ge0$ throughout
the short interval considered. This last condition
holds when horizontal support is in the indicated
two rightward intervals.

Use a regular far end on the vertical. More
precisely, the two vertical intervals admit all
widths between $b$ and $R=b+\sigma L>0$, with
$L>0$. At $\eta R$ one ends, with $\eta=\pm1$,
and the opposite ordinate $-\eta R$ is interior
to its traversal. Off-axis positions occur
arbitrarily near on the departing side at
$\eta R$. Assume a genuine horizontal through
traversal at $\alpha a$, $\alpha=\pm1$. This is
an extra assumption, as in §64. Assume the
departures at $-\alpha a$ and at $\eta R$ obey
(54) of [Steps](several-axes.md). Thus,
reflecting in the horizontal if necessary and
taking $\eta$ in the new coordinates, near the
start
$$
             y\ge0,\qquad \operatorname{sgn} v=-\alpha\eta
                    \quad\text{when }v\ne0
$$
on the respective departures, writing
$(v,\eta(R+z))$ for the far one.

Write the normalized active quadratics as
$$
 \begin{array}{ll}
 F_n=(a+w)^2-a^2-y^2-2\sigma b y,&
 F_f=(a+w)^2-a^2-y^2+2\eta R y,\\
 G_-=(b+d)^2-b^2-x^2-2ax,&
 G_+=(b+d)^2-b^2-x^2+2ax.
 \end{array}
$$
On an open interval with $y>0$, the first two
are monotone separately by M[†](#ref-mirror-turn),
after sufficiently shortening the initial windows.
In the horizontal-germ case of M take the
abscissa ranges small from the outset. In all cases
the opposite vertical positions, displaced upwards
by $2y$, are genuine on punctured intervals by
C Theorem 5. Likewise $G_-,G_+$ on $x>0$.

In fact $y>0$ immediately. At any sufficiently
early return to zero one has $w=0$, by S on
the rightward traversals. A component of $y>0$
with both ends at zero is impossible, since both
quadratics would vanish identically, determining
the position. Off-line positions are required
arbitrarily near the start.

We will refer to the following **nonzero section
condition**, keeping it as an explicit hypothesis.
Where both active quadratics vary monotonically,
require that (55) of Steps be nonzero. Equivalently
for $F_n,F_f$, with $\nu_n,\nu_f$ their orders
($+$ increasing, $-$ decreasing), require
$$
                        \nu_f=-\alpha\sigma\nu_n.              \tag{103}
$$
Indeed the respective signs of the active vertical
positions are $-\sigma,\eta$, and the departures
are to the right and in sign $-\alpha\eta$.
For $G_-,G_+$ the requirement is that the orders
agree, since both departures are upward. No order
is inferred from (55) for a constant quadratic.

**Conclusion for the vertical bridge.**
Under (103), on a sufficiently short initial
interval
$$
                       \alpha F_f\ge0,\qquad
           F_f\not\equiv0\ \Longrightarrow\ \sigma F_n\le0.
                                                               \tag{104}
$$
Here the implication is germwise, so its hypothesis
means nonconstant on every initial interval.
If $F_f\equiv0$, the formula for $F_n$ gives
$\sigma F_n\le0$ unless $\sigma=1,\eta=-1$.
If $F_n\equiv0$, (104) still gives
$\alpha F_f>0$ off the start. The proof occupies
§§80–81. No strict increase of the height or
regularity of the far departure is needed.

## 80. The pin at the horizontally supported departure

First,
$$
                    \alpha(aw+\eta R y)\ge-o(y).               \tag{105}
$$
Otherwise fix $0<\epsilon<R$ with
$\alpha(aw+\eta R y)<-\epsilon y$ arbitrarily
early. Pin $(\alpha(a+w),y)$ in this open set,
and vary the far departing point
$(v,\eta(R+z))$. The remaining two positions are
$$
      (-\alpha a+v-\alpha w,0),\qquad
      (0,y-\eta(R+z)).
$$
Perpendicularity requires
$$
 v(2\alpha(a+w)-v)+y(2\eta(R+z)-y)=0 .
$$
Use a short fixed far interval starting at $v=0$
and ending at a nonzero $v$ of sign $-\alpha\eta$.
The scalar has opposite strict end signs for
sufficiently early pins. At the roots
$$
    v/y=-\alpha\eta R/a+o(1)
$$
with the error uniformly small by taking the
two windows short, so $v-\alpha w>0$ at all
roots. Thus the horizontal output is on a
punctured genuine rightward interval. The vertical
one uses the interior of the walk traversal.

There is odd degree by the two linear eliminations
and the end signs, with excision to the genuine
interval as in M §2. Keep the small test and
its strict protections on a neighborhood of each
pin. All other positions are off the horizontal
with slack. By M §3 with exchanged coordinates
the pin is locally on a line, horizontal,
vertical or having direction uniformly near
horizontal. In the third case the line is the
reflection of the horizontal across the opposite
diagonal, so its direction tends to horizontal
as the pins tend to the start.

Each component in the open set thus follows
one line, by overlapping neighborhoods and
absence of pauses. It cannot have both ends
on the bounding line by injectivity there and
strict inequality in between. Hence there is
an initial straight germ. It is vertical, since
$y>0$ immediately and the oblique option cannot
persist as $y\to0$. Then $w=0$ and
$\alpha\eta<0$. But $\nu_n=-\sigma,\nu_f=\eta$
contradict (103). This proves (105).

Suppose now that $\alpha F_f<0$ arbitrarily
early and hence on a punctured initial interval.
The strict inequality gives the upper bound
complementary to (105), first $w=O(y)$ and then
$$
                        w/y\longrightarrow-\eta R/a .
$$
Consequently $F_n$ has the nonzero sign of
$-\eta R-\sigma b$. By (103) this sign is
$\sigma$. Thus $-\sigma\eta R>b$, which requires
$$
                  \sigma=1,\qquad\eta=-1,\qquad w/y\to R/a .
                                                               \tag{106}
$$
The next section rules out this case. Given
$\alpha F_f\ge0$, the remaining conclusions of
(104) are immediate from (103) and the difference
of the two quadratics.

## 81. The critical far tangent

Assume (106) with $\alpha F_f<0$. The far pin
$D=(v,-R-z)$ has $\alpha v\ge0$. At any
sufficiently early zero of $v$ one has $z\ge0$
by S, since the preceding vertical goes upward
from $-R$. We use the other vertical near $R$.

### A triangle with one preceding side

Write $X=a+w$, $Y=y$ on the matched passages.
Extend just the copy at $-\alpha a$ backwards
along its preceding horizontal by
$$
                  X_s=a+\alpha s,\quad Y_s=0
                      \qquad(-\delta\le s\le0).
$$
Use this copy at $s$ and the other at $t$.
With $u=\alpha v>0$, the fourth position and
residual equations are
$$
 \begin{split}
  &(0,R+z+Y_s+Y_t),\\
  &X_t-X_s-u=0,\qquad
       H_z(t)-H_z(s)=0,\\
  &H_z(j)=\alpha\big[X_j^2-a^2-Y_j^2-2(R+z)Y_j\big].
 \end{split}                                                    \tag{107}
$$
For example the last equation after the first
two eliminations says
$(X_t+X_s)u=(2R+2z+Y_t+Y_s)(Y_t-Y_s)$.
Thus $Y_t>Y_s$ on the roots.

For all sufficiently small pins with $u>0$
the degree in the other three variables is odd,
with a test region
$$
                       0\le t\le T,\quad -\delta\le s\le t
$$
and a vertical interval around $R$. Here is a choice of one fixed $T$ working on
all the pin intervals. Parametrize by
$F_n-\alpha F_f$, a strictly increasing function,
since both summands are nondecreasing and together
determine the position. Then $Y$ is Lipschitz,
as are both summands. Choose $T$ with positive
derivative of $-H_0$ in this coordinate, using
its nonconstancy. Thus $H_0(s)-H_0(T)$ for
$0\le s<T$ has a positive lower bound times
$T-s$, first near $T$ and then by compactness
on the rest. The strict inequality persists
for $H_z$ for all small $|z|$. Choose $\delta$
small so $H_0$ throughout the added edge is
greater than $H_0(T)/2$.

The second residual is strictly negative at
$t=T$ except the diagonal corner, and strictly
positive at $t=0$ except the diagonal corner.
On $s=t$ the first is negative. On $s=-\delta$
at zeros of the second, the first is positive:
$t$ stays bounded away from zero, and
$$
                   X_t^2-X_s^2=Y_t(2R+2z+Y_t)
$$
is bounded below by a fixed positive number.
This proves odd winding. Take all vertical
outputs in the prescribed interior with slack.
Each such test persists on a small pin interval
about its chosen pin. The remaining diagonals
have positive lower bounds.

### From the degree to an assignment

Consider the open components $u>0$. Those
starting at $u=0,z>0$ cannot accumulate at
the start. Indeed for $u,z>0$ the vertical
output is on the genuine punctured interval
above $R$. By M §3 the pin is locally on
a line. As $u\to0$ the reflected-line option
tends in direction to vertical, since $D$ and
the opposite position have abscissa difference
$v$. Hence from such a starting point the
pin must follow a horizontal, by overlap and
$u>0$. It cannot reach $z=0$ or return to
$u=0$ in the short pin window, by injectivity.
At most one such component exists there. Since
the actual initial value is $z=0$ and nonzero
$u$ occur arbitrarily early, we can therefore
use a positive component starting at $u=z=0$.
It is immaterial if it starts at a repeated
visit.

Take arbitrarily short inner pin intervals
in this component with one end tending to
this starting point, the other fixed strictly
inside. Apply N §§1–2 using W in **all** slots.
The fixed test from (107) supplies a positive
link spanning the pin times up to and including
the starting point by diagonal selection. The
angle of the diagonal through $D$, relative
to vertical, tends uniformly to zero as $u$
tends to zero, and stays strictly away from zero
on compact inner pin intervals. Thus there is a
limit of single assignments spanning an initial
pin interval of positive length. Indeed, if we
have networks, pass to a limit of their common
directions. If that limit is axial, restrict the
pin times to compact inner intervals exhausting
the desired interval. If it is not axial, do the
same on a sufficiently short initial interval.
In either case on each such compact interval
the direction misses the network direction
with uniform slack. Use N §1 to retain a
subcontinuum spanning that interval, hence
on one assignment, and take the diagonal limit.
N §2 gives stabilization of all supports.

If the vertical slot is moving, its support is
vertical. The same holds for a fixed slot at
any position other than $(0,R)$ by C Theorem 5
and the pure-position observation of Steps at
(39). Namely a shrinking motion must use the
pure line too, and if already fixed at the
first stage the gate choice there avoids
intersections with the competing supports
specified by the three moving ones. On such
an assignment $D$ must move horizontally,
since parallel verticals cannot carry its
changing abscissa. It would contain a horizontal
ray from $(0,-R)$ in the sign $\alpha$.

This ray itself is impossible. Pin
$(\alpha X_t,Y_t)$ at small $t>0$. Use the
remaining positions
$$
 (-\alpha X',0),\qquad
 (\alpha(X_t-X'),-R),\qquad(0,R+Y_t),\qquad
 X'=\sqrt{a^2+F_f(t)} .
$$
They are in genuine punctured intervals:
$\alpha(a-X')>0$, $X_t>X'$, and $Y_t>0$.
Two linear eliminations and the nonzero derivative
of $X'^2$ give a transversal, contrary to collapse.

### The fixed exceptional vertical position

It remains that the opposite of $D$ is fixed
at $(0,R)$. Then all three other positions move.
At the start $Y_s+Y_t=0$, so $t=0$, and the
first equation gives $s=0$ too. The moving
$t$ position starts along the tilted germ
$w/y\to R/a$. The $s$ position cannot use the
preceding horizontal on this assignment,
since its opposite would have to be horizontal
or vertical. Thus both reflected germs occur
on the assignment. They cannot be on parallel
lines. For a common quadratic level write the
equation in plane coordinates $(\xi,\lambda)$ as
$$
    U(\xi^2-\lambda^2)+2V\xi\lambda+
            L_1\xi+L_2\lambda+L_0=0 .
$$
The two starting positions give $L_1=0$,
and the two tangents give
$2UR\pm 2Va+L_2=0$. Therefore $V=0$,
$U\ne0$, and the level is exactly $F_f=0$.
This contradicts $\alpha F_f<0$ and completes
the proof of (104).

## 82. The two quadratics on the horizontal bridge

Retain the assumptions of §79, including the
nonzero section condition when applicable. Then
on the initial interval
$$
                     \sigma G_-\le0,\qquad\sigma G_+\le0       \tag{108}
$$
except possibly in the following case:
$$
 \begin{gathered}
   \alpha=\sigma=1,\qquad \eta=-1,\qquad
   F_f=G_-=0,\quad x>0\text{ immediately},\\
      (a+w)^2=a^2+2Ry+y^2,\qquad
      (b+d)^2=b^2+2ax+x^2.                                   \tag{109}
 \end{gathered}
$$
In (108), $\sigma d<0$ whenever $x>0$ near
the start. No restriction on returns to $x=0$
is assumed.

First at a return to $x=0$, $\sigma d\le0$
by S on the preceding vertical rays. Thus
both inequalities in (108) follow on every
component of $x>0$ bounded by two such contacts,
by M. Failure arbitrarily early requires
$x>0$ immediately.

Use the adjacent pin tests in AC1 of Vertical
Center. In the positive test take
$(a+w,y)$ and $(x,-b-d)$ as the two unsupplied
positions. In the negative test take $(-a-w,y)$
and $(x,b+d)$. The horizontal displacement
to the right on the other copy, the vertical
displacement upwards and the scalar residual
are respectively
$$
 \begin{array}{lll}
  t=x-w,& z'=y+d,& E_+=-(2a+2w-x)x+y(2b+2d+y),\\
  t=x+w,& z'=y-d,& E_-=-(2a+2w+x)x+y(2b+2d-y).
 \end{array}                                                   \tag{110}
$$
In a short fixed departure window on either
side, each residual has opposite strict end
signs when the other position is fixed at a
sufficiently early punctured time. All its roots
approach the starts as the pin tends there.
In the first row one cannot have both $t>0$
and $\sigma z'>0$ at all roots. In the second
the forbidden combination is $t>0$ and
$-\sigma z'>0$. This is exactly the odd degree
and gate exclusion of AC1, with the available
signs of the straight rays changed. When a
horizontal output has the genuine through
traversal, its sign restriction drops.

We first have
$$
              \sigma((b+d)^2-b^2-x^2)-2ax\le0.                \tag{111}
$$
Otherwise for $\sigma=1$ we have $d>0$ at
arbitrarily early pins. By the first row some
root has $w\ge x>0$. The
simultaneous turn test[†](#ref-simultaneous-turns)
with $h=a,k=b$ and the same $\sigma$ gives
(111), since we have the pin $(-a-w,y)$.
For $\sigma=-1$ the violation gives $d<0$,
and the second row gives $w\le-x<0$ at some
root. Now $(a+w,y)$ gives the pin of that
test. This proves (111).

If (108) still fails arbitrarily early, the two
monotonicities and the nonzero section condition
require equality in (111) throughout an initial
interval. Indeed if its left side becomes
strictly negative arbitrarily early then the
other quadratic varies in the opposite order.
For $\sigma=-1$ the equality is $G_+=0$, so
$d<0$ immediately. As above there are arbitrarily
early pins $w<0$. In the first row with these
pins one has $t>0$ and
$$
                    0=G_+=z'(2b+z')-2wx ,
$$
so $z'<0$ at every root, impossible.

For $\sigma=1$ equality means $G_-=0$, thus
$d>0$. In the first row pin at this $d$ and
vary the first position. The vertical output
has $z'>0$ throughout, so there cannot be a
genuine through at $P$, and $\alpha=1$. At
some root $w\ge x$ and
$$
       F_n=(w-x)(2a+w-x)+2dy>0 .
$$
This happens arbitrarily early. By (104) we
must have $\eta=-1$ and $F_f=0$ as germs,
precisely (109).

## 83. Tilted tails at a constant level

The section rule (55) admits an extension which
we specify for the nonzero section hypothesis.
Suppose $J_e$ is constant on an open interval
where $Y-e$ and $X$ are strictly nonzero.
The other active endpoint is different and both
active positions are on their fixed supporting
intervals, with strictly positive inner width
and strict gap as in (55). Then $Y$ is strictly
monotone and $X$ is too, by the level equation
and injectivity. For the tail appended at $e$
let $r$ denote its longitudinal displacement
from $e$. If the tail can end arbitrarily close
to its start with $r\ne0$ and the transverse
displacement of sign $d_e$, use the effective order
$$
                  \nu_e=\operatorname{sgn}(r)
                                \operatorname{ord}(Y) .        \tag{112}
$$
Here $\operatorname{ord}$ is $+1$ for increasing,
$-1$ for decreasing. As usual use each pair of
signs attainable arbitrarily close. We
only use strictly transverse cuts.

To see this, take $t_e$ interior and all choices
as in Steps, (55)–(56), parametrizing by $Y$
or $-Y$. The other active quadratic has strictly
nonzero derivative. At a root in the extension
of $e$ the corresponding difference in (56)
is now
$$
                         2r(Y(t_e)-Y(s)).
$$
When $r\ne0$ this forces $s=t_e$, hence the
transverse displacement vanishes, impossible on
the end face. When $r=0$ in the extension, the
first equation requires $X(t_e)-X(s)$ to be
small with the tail, so $s$ stays close to $t_e$.
Thus there is no boundary root and as the tails
shrink the limiting cut roots are exactly the
diagonal section of (55). Off-diagonal roots
on the individual cuts are possible.

Straighten the longitudinal displacement into
a short ramp from zero with the prescribed
end sign, keeping the transverse coordinate.
The same argument protects all boundaries.
Now replace both folded widths by
$X_\epsilon=\sqrt{X^2+2\epsilon Y}$ with
$\epsilon$ small of the sign of that ramp.
The same calculation applies with $r+\epsilon$
on that tail. At the other end keep the derivative
bound for the nonconstant quadratic. The roots
on the unextended axes are still diagonal.
Shrink the longitudinal ramps further if needed
before applying (55) with these two nonconstant
quadratics and the same orientations. This gives
(112).

### Consequences at the joint

Require nonzero degree for these sections too.
Then (109) is impossible. Indeed on the initial
horizontal passage $G_-=0$ with increasing $x$,
and the tail at $-a$ has longitudinal displacement
$-w<0$. Thus (112) gives negative order, whereas
$G_+$ increases. Both tails have positive transverse
displacement.

Consequently (108) always holds. If
$G_{\sigma}=0$ initially (where the subscript is
read as a sign), the tail at $\sigma a$ has
displacement $\sigma w$. Thus $w\le0$ on a short
initial interval by (112), since the other order
is $-\sigma$. If $F_n=0$ initially, $y$ increases,
and the displacement at $-\sigma b$ on the second
departure is $-\sigma d>0$ at positive $x$ by
(108). So here (112) gives positive order, forcing
$\sigma=-1$ by (104) and (103).

### When the far quadratic is constant

Assume $F_f=0$ initially. Then
$$
      \alpha\eta z\ge0
             \quad\text{near the start of the far tail}.      \tag{113}
$$
For if not, consider points with $v\ne0$ and
$\alpha\eta z<0$. Pin $(v,\eta(R+z))$, now
varying $(\alpha(a+w),y)$ on its departing arc.
As in §80 the scalar signs at its two ends are
opposite for sufficiently early pins, using
$-\alpha\eta v>0$ at the start and the strict
sign of $y$ at a fixed small positive end.
At every zero, the horizontal width $X'$
of the opposite position satisfies
$$
                    X'^2=a^2+2\eta zy,
$$
so its rightward displacement $\alpha(a-X')$
is strictly positive. This gives odd degree
with the genuine horizontal interval and W
elsewhere, as in §80. Hence the pin lies locally
on a line by M §3.

Each component with the two strict conditions
therefore follows one line. One with an end on
$v=0$ follows a horizontal, since $v\to0$ makes
the reflected-line option tend to horizontal.
Such a component cannot reach $z=0$ or return
to $v=0$. No component has both ends on $z=0$
either. Thus arbitrarily early violations at
$v\ne0$ would force a straight germ entering
the open quadrant, impossible by the same
direction restriction. Violations confined
to $v=0$ give intervals on the vertical between
repeated visits to the starting position, or
an initial vertical germ, both excluded.
This proves (113).

If the far tail is not horizontal on an initial
interval, there are arbitrarily early positions
with $v,z$ both nonzero. Otherwise its image
is in the two crossing lines there, so the
injective traversal would have to leave along
one of them, and it cannot be vertical. Now
(112) gives $\nu_f=\alpha$, whence
$\nu_n=-\sigma$. In particular
$$
 \sigma F_n>0\ \text{arbitrarily early}
 \ \Longrightarrow\
     \sigma=1,\quad\eta=-1,\quad F_f=0
         \ \text{and a horizontal far tail}.                  \tag{114}
$$

## 84. Elimination of the remaining abnormal order

Under the same nonzero section hypotheses,
$$
                \sigma F_n\le0                                \tag{115}
$$
always, including the horizontal far tail. Suppose
otherwise. By (114), $\sigma=1,\eta=-1$,
$F_f=0$ and $F_n=2(R-b)y$. The height $y$
is strictly increasing, and $w>0$, on a short
initial interval by the level equation.

Here is a restriction on every sufficiently early
component of $x>0$. Orient a part of this component
from either endpoint with $x=0$, limiting width
$Z_0=b+d_0$. At this endpoint $Z_0\le b$ by S.
Write $Z=b+d$. On this oriented part
$$
                       G_+=Z^2-(a-x)^2-(b^2-a^2)
$$
is monotone. We claim that it cannot drop. Apply
(70) of Steps with plane coordinates $(y,-x)$,
that is, rotate the plane by a quarter turn.
The first pair in (70) is the one with positive
displacement $x$ and width $Z$, the second has
displacement $y$ and width $a+w$. The second
control uses $a_*$ of (70) equal to $b\ge Z_0$,
so is nondecreasing by the order of $F_n$.
The preceding vertical required in (70) is the
given interval at $P$, now at ordinate $a$
and going to smaller ordinates. Therefore, if
$G_+$ drops overall it must first be constant
on a nontrivial interval.

On that constant interval $x$ increases from
zero by injectivity. Reverse the time on the
chosen portion, up to an interior cut of this
constant interval. In the same rotated coordinates,
the gain of $G_+$ in reverse leads to a plateau
on which height $-x$ increases. The anchor
$e=-a$ has the pin from $A$, at
$(y,-a-w)$ with $y,w>0$. The opposite output
$a-2x$ is interior. There is local Lipschitz
parametrization by the two monotone controls
on every compact inner subinterval since $x>0$.
This is precisely the exclusion at (67) of Steps.
It proves the claim.

A bounded component between two contacts with
$x=0$ is now impossible. A nonconstant $G_+$
would drop in one orientation, and a constant
one would give a return on a single level.
Consequently $x>0$ immediately. By (108)
and the claim, $G_+=0$ on a short initial interval.
But then §83 gives $w\le0$, a contradiction.
This proves (115).

## 85. Propagation away from a joint at the outer end

Suppose the vertical bridge connects two distinct
centers with regular vertical departures, using
the indicated maximal traversals as in Steps
at (73). Keep the §79 setup at the joint end
$O$ with $\sigma=-1$, so the vertical there
is outer. The other center has height $D>0$.
The two vertical time intervals have images
$$
          [-b,2D-R],\qquad [R,b],\qquad 0<D<R<b.
$$
On the matched passages $(\pm X,y)$ from the
joint, let
$$
    J_e=X^2-(y-e)^2,\qquad
    S=\max(J_b,J_{-b}),\qquad T=\min(J_R,J_{2D-R}).
$$
These are (73) in reversed direction and reflected
height. In particular the height is at most
$h=D+(b-R)/2<b$. Assume the orders in Steps at
(73), in particular no peak of $S$ over lower
values and monotonicity of $S$ on intervals
avoiding $y=0$. Use also the hypotheses of
§§79–84 at the joint.

**Conclusion.** $S$ is nondecreasing throughout
the passage from the joint, allowing any later
returns to height zero and any visits to the
two extreme heights. In particular
$$
 \big[X(D)^2-(R-D)^2\big]-(a^2-b^2)
             \ \ge\ (b-D)^2-(R-D)^2>0,                        \tag{116}
$$
where $X(D)$ uses the designated terminal time.
This supplies the strict order of (75) even
without a common horizontal extension of widths
at the outer end.

Indeed $S-S(O)=F_n$ near the start. By (115)
it is either positive arbitrarily early or zero
on an initial interval. In the first case the
no-peak property gives the assertion, so take
the second case. Then $y$ increases off the
start and $w=X-a<0$ by the level equation.

### A monotonicity through horizontal returns

In this case $G_+$ is nondecreasing on a short
initial interval of the other motion, **including**
all contacts with $x=0$. In fact the proof of
M §3 applies with reflected width $Z=b+d$ and
height $x\ge0$, using the tilted pin from $A$
at $(y,a+w)$ in these exchanged coordinates.
Even with $x=0$ the opposite output
$$
                   x(s)+x(t)-a-w>-a
$$
is strictly inside the punctured genuine interval
at $P$. For each fixed sufficiently small pin
there is slack on the entire selected turn.
These are the only genuine vertical outputs
required in the argument of M, and the anchor
is strictly above the tested heights. A turn
would give a straight germ of the pin, and the
oblique option is excluded as in M since both
$y$ and $-w$ are strictly positive. Thus $G_+$
is monotone, necessarily nondecreasing since
$G_+>0$ at every sufficiently early $x>0$ by
(108) and $G_+-G_-=4ax$. Consequently $d>0$
at every sufficiently early time off its start,
even when $x=0$.

### The end of the plateau

Up to the first return to zero height, or the
terminal time if none, $S$ is monotone. It
cannot be constant up to a return, since it
would repeat a point on that level. Suppose it
drops after an initial plateau. Near the end
of this plateau reverse time and reflect the
ordinate, taking height $-y$ and anchor $e=-b$.
Then $S$ increases into a constant interval
on which the new height increases. The pin
from the original $B$ is $(x,-b-d)$ with
$d>0$, and the opposite output satisfies
$$
                   R-2D\le b-2y<b .
$$
Use (67) of Steps, including the variations for
a closed lower end and for a pin with returns.
As in the discussion after (73), a Lipschitz
parameter on the portions of strict gain can
be chosen using the two active orders away
from the exceptional heights. If no gain occurs
off the exceptional heights, it occurs on a horizontal
interval: near each exceptional height the
other complementary gaps would otherwise be
constant levels with both ends at that height,
impossible by injectivity. This gives the
same choices of cuts. Thus the gain into this
plateau is impossible.

It follows that $S$ is nondecreasing up to the
first return or the end. If there is a return
there has been strict gain and no peak is possible,
so $S$ remains nondecreasing throughout. Since
$S$ at the terminal visit is $X(D)^2-(b-D)^2$,
this proves (116).

## 86. Out of the joint when the other motion is outer

We now consider the **horizontal** motion of
§79 with $\sigma=-1$, keeping all the same
local hypotheses. Use $Z=b+d$ for the reflected
width, $x\ge0$ for the center abscissa. Let
the two supporting horizontal traversals have
ranges
$$
            [-a,-a+2q],\qquad[a,a+2p],
               \qquad 0<q\le a,\quad p>0 .
$$
Write $J_e=Z^2-(x-e)^2$ and
$$
      S_H=\max(J_{-a},J_{a+2p}),\qquad
      T_H=\min(J_{-a+2q},J_a).
$$
In particular $S_H=T_H=b^2-a^2$ at the
starting time, and $0\le x\le p+q$.
The regular centers for these traversals are
the **outer** center $p$ of width $a+p$ and
the **inner** center $q$ of width $a-q$ when
positive. The upper joint center is $p+q$.
Here and in the next sections use positive
reflected widths and actual passages.

Assume $S_H$ is monotone on intervals avoiding
$p$, and use the interior orders of Steps near
(73), in particular monotonicity of $T_H$ on
intervals avoiding $q,0,p+q$. Include the
initial extreme $0$ in the order of $S_H$,
or require that order on the portion before
$p$ starting at the initial visit. These are
order hypotheses on the indicated match,
**not** on an artificial preceding extension.
We first show
$$
        S_H\text{ is nondecreasing up to the first }p,
        \quad\text{or to the end if }p\text{ is not reached}.
                                                               \tag{117}
$$

Indeed $S_H-S_H(0)=G_-\ge0$ initially by §83.
If there is no initial strict gain the only
failure allowed is an initial constant interval
followed by a drop before $p$. Suppose this
occurs. On the plateau we have
$$
         Z^2=b^2+2ax+x^2 .
$$
The abscissa increases strictly by injectivity.
Write $x_0\in(0,p)$ for its value at the end
of the plateau. On a short continuation after
it we still have $0<x<p$ and $Z>b$. By §83
and (115), on the other matched passage
$$
             w\le0,\qquad (a+w)^2\ge a^2-2by+y^2 .             \tag{118}
$$
We will contradict the drop by a turn test
which includes a short **preceding** pair of
verticals of smaller widths at $x=0$.
The reason for (118) is to keep a midpoint
output on the correct side even at this joint
support endpoint.

### The test at a closed end

Exchange coordinates, so the reflected pair
now has positions $(\pm Z,x)$, including the
preceding $x=0$ with $Z$ increasing to $b$.
Choose a level $\ell$ of $S_H$ a little below
$b^2-a^2$ and take a strict turn at this level,
one end on the preceding interval, the other
at the first attainment of $\ell$ after the
plateau. The widths at these ends differ,
the left one being less and the right one
greater than $b$. Make the choice with the
endpoint bounds of the
broken vertical test[†](#ref-broken-vertical)
§1, so the strict order relative to each endpoint
persists on a short inner side for nearby anchors.
At the first end this is immediate. At the second
use the two active orders away from $q$,
or the horizontal-traversal observation following
(73) for variation confined to that height.
Equivalently the bounded-variation condition
of the broken vertical test holds off this one
exceptional height on the short post-plateau
interval.

Write $u=y>0$ and $r=-w\ge0$ on the pin
from $P$. Use the full square in $s,t$ on
the turn and the positions
$$
 (+Z_t,x_t),\quad (-Z_s,x_s),\quad
 D=(u,-a+r),\quad B=(0,a+x_t+x_s-r).
$$
The two residuals are
$$
       Z_t-Z_s=u,\qquad
       S_H(t)-S_H(s)+2r(x_t-x_s)=0 .                           \tag{119}
$$
For every sufficiently early punctured pin,
they have odd degree on the square, as in the
broken vertical test §2. In fact at $r=0$ this
is the triangular winding for two distinct
endpoint widths. Interpolating $r$ back in
cannot give a boundary root: a limiting boundary
root as the pins shrink uses the same endpoint
twice, by strict interior inequality and the
different end widths. The endpoint bounds at
the perturbed anchor then force equal times
near that endpoint.

At every root $x_t>x_s$ since $Z_t>Z_s$ and
$x+a-r>0$. If $x_t+x_s\le r$, we would have
$$
 \begin{aligned}
    u(Z_t+Z_s)
      &=(x_t-x_s)(2a-2r+x_t+x_s)\\
      &\le r(2a-r)\le 2bu-u^2 ,
 \end{aligned}
$$
by (118). Hence $Z_t\le b$, impossible since
$x_t>0$ implies $Z_t>b$. Thus $B$ is strictly
inside the traversal $[a,a+2p]$, by $x<p$
on the fixed turn. The degree therefore holds
with that vertical as the third variable. The
two lengths are bounded below uniformly.

## 87. Closing the test of §86

First suppose the pin has no horizontal germ
in the exchanged coordinates. Use W in all
four slots. Equation (119) and the pin interval
give a limit on a single assignment, from the
initial pin to a positive pin, as in §81. Indeed
the angle of $BD$ with the vertical tends
uniformly to zero at the initial pin and is
nonzero throughout each compact inner interval.
All supports stabilize by N §2.

The pin changes both coordinates on every
initial interval. In particular on the assignment
it now follows a fixed line or conic germ with
a definite tangent. As in §81 the $B$ slot is
fixed at one of finitely many exceptional
ordinates. This time $B$ cannot be the lower
endpoint since it is strictly higher at each
positive pin. Both reflected slots must move.
The folded positions coincide initially and
have a common time $t_*$ there. Indeed they
are injective on the turn: the preceding part
has $x=0$, and on the remaining interval $S_H$
is nonincreasing, with injectivity on each level.
Write
$$
             x_*=x(t_*),\qquad Z_*=Z(t_*).
$$
Then $a+2x_*$ is the fixed ordinate, so $x_*>0$.

The two time projections cannot overlap
nontrivially. Otherwise reflection interchanges
the supports of the two moving slots. Parallel
lines would force an axis-parallel pin. In
the complementary case the lines would be
perpendicular with slopes $\pm1$, or the
nonlinear conic would have its center on the
vertical and principal axes parallel to the
coordinate axes. Either way the complementary
level through the two positions on the vertical
is the two axes through the center. It cannot
carry the pin changing both coordinates.

### Finitely many choices beyond the plateau

The common time separates the two moving
projections. Their positions at a positive pin
satisfy
$$
 \begin{split}
 x_t-x_s&=\big[Z_* /(a+x_*)+o(1)\big]u,\\
 x_t+x_s&=2x_*+r,\qquad
 S_H(t)-S_H(s)=-2r(x_t-x_s)
 \end{split}
$$
as $u\to0$. Positive pins approach the starting
witness since it is the only possible one with
$u=0$ on this assignment: the fixed $B$ value
fixes $x_*$, and both moving projections have
only the one common time.

As in Steps at (69),
$$
                     r/u\longrightarrow Z_* /(a+x_*) .        \tag{120}
$$
In detail, on both time sides near $t_*$,
$S_H$ is nonincreasing. Thus each individual
change from the common value is $O(ru)$. If
(120) fails, on a sequence both height changes
have magnitude at least a positive multiple of
$r+u$. Both assigned tangents must then be
those of the level of $J_{-a}$ at
$(\pm Z_*,x_*)$, by the estimate of the two
changes. The two derivatives of abscissa in
height are $\pm(a+x_*)/Z_*$. As in §81,
parallel lines are impossible and the common
quadratic must be that level itself, forcing
the pin onto an axis through $(0,-a)$, also
impossible.

The pin tangent is independent of the chosen
turn, since it is from the very same pin germ.
Thus (120) leaves only finitely many values
of $Z_*$ and hence only finitely many times.
Choosing the end of the turn sufficiently
close to the plateau leaves only times in
the plateau, possibly its last time.

### The parallel exception

If the time is interior to the plateau both
moving slots use the level of $J_{-a}$. The
complementary level again excludes the pin.
At the final time of the plateau at least one
moving slot still uses this level. If nonlinear
it fixes the entire assignment and gives the
same contradiction. If a line, its slope is
$+1$ in the positive folded copy. The assigned
perpendicular partner would again put the pin
on an axis of the complementary level.
On parallel lines observe that
$x_t-x_s>0$ and $x_t+x_s=2x_*+r\ge2x_*$.
Thus $x_t>x_*$, so the $t$ slot cannot use
the preceding part of this plateau. The $s$
slot is therefore the one on that part.
Its abscissa is $-Z_s=-a-x_s$, forcing slope
$-1$ on $D$ too. But $u>0$ and $r\ge0$,
a contradiction.

### Horizontal pin germ

It remains that $r=0$ initially. Apply the
horizontal reversal test[†](#ref-horizontal-reversal)
to the strict turn of §86. We detail the small
change for the closed lower endpoint of the
vertical. At each fixed positive horizontal
pin, every root satisfies $x_t>x_s\ge0$, so
the opposite output $a+x_t+x_s$ is strictly
above the lower endpoint. Its upper bound
is strict throughout. In the bend test the
positive lower cutoff on the pin is fixed.
Hence the short extension of the horizontal
past its end keeps both bounds strict by
compactness.

In the corner test start the pin at a positive
cutoff tending to zero instead of at zero.
All the slice degrees and boundary signs at
each cutoff are unchanged. Use the same two
meshes of that test and then let the cutoff
tend to zero by diagonal selection. The limit
may include a position $B$ at the endpoint,
but the argument in §§2–3 of that test uses
only the supporting vertical on the pin band
and on the limiting assignment. In particular
on a fixed inner pin band the output retains
a strict lower margin. In the two-mesh
argument one may also take the positive
cutoffs tending to zero at the outer mesh
stage, using the same compactness on each
fixed band. The limiting lower witness still
has pin abscissa zero, as required to exclude
the horizontal supports. This gives the same
contradiction. It proves (117).

## 88. Strict propagation on that horizontal

Continue with the orders in §86. Suppose $p\ne q$.
Assume $S_H$ has no peak over two lower values,
including across the horizontal extreme contacts.
Then
$$
       S_H\text{ is nondecreasing on the whole motion}.        \tag{121}
$$
If it gains before the first $p$, use (117) and
the no-peak property. If it stays constant up
to the first $p$, then $x$ strictly increases
to $p$ on this level. Since $T_H-S_H$ takes
its strict maximum in height at $p$, $T_H$
increases strictly on arrival near that time.
It remains nondecreasing for a short continuation
there by $p\ne q$. Consequently $S_H$ gains
arbitrarily soon on such a continuation. Indeed
a return to the same width and height without
any gain in between would repeat a position
on a single level. This proves (121), including
the case of termination at the first $p$.

For any indicated positive departure at the
far end of the horizontal motion write $a_1$
for the departing horizontal width there and
$b_1$ for the final reflected width. By (121),
$$
                   b_1^2-a_1^2\ge b^2-a^2.                    \tag{122}
$$
Indeed at the inner center the left side is
$T_H>S_H$; at the outer center it is $S_H$;
at the upper joint it is both. Equality can
only occur at the **first** $p$ on the exact
plateau of (117). In particular equality cannot
hold if at that center the reflected pair admits
a common continuation along smaller widths and
we have the same orders on the continuation.
That continuation would strictly drop $S_H$.

If $p=q$, (117) alone gives (122) at every
indicated departure on first arrival at $p$.
No assertion across this double change of
anchor follows from this short argument.

## 89. A second analytic germ at the inner source

This is a local restriction for the other sign
$\sigma=1$. Use §§79–84 with a regular vertical
bridge to a higher regular center. Thus
$\eta=-1$, $R>b$. By (115)
$F_f=F_n-2(R-b)y<0$, so (104) gives
$\alpha=-1$. In particular $P$ has a genuine
horizontal through traversal and the far
departure at $-R$ has negative abscissas
arbitrarily near the start.

Consider a line or a smooth branch of a rectangular
hyperbola at $A=(a,0)$ whose upward germ is
on the matched passage. Write its equation as
$$
              x=a+g(u),\quad y=u,\qquad
              g(u)=-cu+d_2u^2+O(u^3),\qquad c\ne0 .
$$

**Restriction.** Suppose $K$ also contains one
germ at $A$ of the reflection of this support
in the horizontal. Then it is the upward one,
$|c|=1/\sqrt3$ and both germs are straight.
For $c=1/\sqrt3$ there is no such pair if
$b/a>1/\sqrt3$.

The downward exclusion applies in fact to
any line or analytic germ in $K$ pointing
obliquely down from $A$. Use a pin on this
germ, varying the far slot $(v,-R-z)$ from
its start to an early strictly negative $v$.
As in §80 the perpendicularity residual has
opposite strict signs at the ends for each
sufficiently early pin. Indeed its leading
terms are $2av-2Ry$ with $y<0$. The horizontal
output near $P$ uses the genuine through
traversal and the vertical near $R$ uses the
walk. The moving-pin argument of M §3
forces a straight pin interval on an axis
or with direction tending to horizontal,
inconsistent with the limiting tangent.

Here and below on an analytic germ merely
in $K$ one can use a dense open set of
positions with arbitrarily short genuine
traversals. Each subarc contains a free graph
arc of $K$ by C Theorem 6, so one can use
a neighborhood where the arc is just that
graph and genuine crossings there. In the
preceding paragraph use one such small
traversal with distinct limiting ends
and a strict angular margin.

### The two upward germs

Translate $A$ to zero. The two upward curves
have abscissas
$$
       f_-(u)=-cu+d_2u^2+O(u^3),\qquad
       f_+(u)= cu+d_2u^2+O(u^3).
$$
Interchange their names for this argument
so $c>0$. The positive horizontal ray is also
present. At height $u$ one can translate both
points down to that line with a common
right shift
$$
             \sqrt{(f_+(u)-f_-(u))^2-u^2}
$$
whenever the radical is positive and the
left output abscissa is positive. This occurs
if $c>1/\sqrt3$, or if $c=1/\sqrt3$ and
$d_2>0$, by expansion. It is impossible,
since holding one upper contact fixed the
equal height and then the common shift give
a simple solution with three genuine bracketing
variables. Choose a sufficiently small height
with the other upper contact on a genuine arc.

For the other inequality take adjacent
positions on $f_-$ at heights $t,t+u$ and
opposite them the horizontal position $p$
and the position on $f_+$ at $u$, respectively.
The two midpoint equations and equality of
side lengths reduce to
$$
 \begin{split}
   p&=f_+(u)-f_-(t+u)+f_-(t),\\
   0&=(f_-(t+u)-f_+(u))^2+t^2
                  -(f_-(t+u)-f_-(t))^2-u^2 .
 \end{split}
$$
For $0<c<1/\sqrt3$, divide the last equation
by $u^2$ and put $t=\rho u$. At $u=0$ this
gives
$$
              (1+c^2)\rho^2+4c^2\rho+3c^2-1=0 .
$$
There is a simple positive root. For
$c=1/\sqrt3$ the root zero is simple in
$\rho$, and expansion gives
$$
           t=-\frac{c\,d_2}{1-c^2}\,u^2+O(u^3),
$$
positive when $d_2<0$. In both cases $p\sim2cu$.
The three-variable test with the $f_+$ slot
fixed has odd degree. Choose $u$ with both
heights $t,t+u$ in genuine crossing arcs,
possible since both vary analytically and
strictly on a short punctured interval.
This is impossible. Hence $c=1/\sqrt3$
and $d_2=0$, which for a line or rectangular
hyperbola gives a line.

### Two parallel upper rays

Restore the original coordinates and assume
$c=1/\sqrt3$, $b>ac$. The putative extra
upward ray from $A$ and the actual departure
from $P$ provide
$$
              (a+cu,u),\quad(-a+cv,v),\qquad u,v>0.
$$
On the second matched passage write
$(x,\pm(b+d))$ as before. Pin at a position
$(x,b+d)$ with $x>0$ arbitrarily early, and
use the two rays just given and the preceding
vertical $(0,-b-t)$, $t>0$. The equations are
$$
 \begin{split}
       u+v&=x/c,\qquad t=x/c-d,\\
       u-v&=\frac{-2ax}{2b+2d+x/c+cx}.
 \end{split}                                                   \tag{123}
$$
By (108), $d<0$. Thus $t>0$, and $u,v>0$
by $b>ac$. The three eliminations are
nonsingular and all three traversals genuine.
This proves the restriction.

We record a related vertical case. If the
initial germ at $A$ is vertical, so also that
at $P$, then $K$ cannot have any points on
the upper right bisector arbitrarily near
$A$. Otherwise the right-angle sector
restriction and local connectedness give
that ray. Use $(a+u,u),(-a,v)$ and the
same lower vertical. Now $u=x$,
$t=x+v-d$, and
$$
               (2a+x)x=(v-x)(2b+2d+x+v).
$$
There is a simple solution with $v>x>0$ tending
to zero and $t>0$, again impossible.

## 90. An inner change of anchor with a strict cusp

Here is a local test inside a horizontal motion,
in a regime where both sides of the change of
anchor give actual graphs in the width. We
spell out the hypotheses because a return to
the same row or a vertical tail at the change
requires separate treatment.

Translate the change to zero. The two horizontal
ends are at $A=(r,0)$, $E=(-r,0)$ with $r>0$,
with preceding horizontal intervals to the
right and left respectively. The departures
on the walk go strictly upwards, with positions
$$
                 (r+w,u),\qquad (-r-w',v).
$$
Neither has an initial vertical germ. Initially
$w,w'$ can be functions of the two time
parameters; they are not assumed to be functions
of $u,v$. Two reflected passages of the walk
through $(0,\pm k)$, $k>0$, trace the two sides
$$
     (-L(s),\pm(k+s)),\qquad (R(s),\pm(k+s)),\qquad s\ge0,
$$
where $L,R$ are continuous strictly increasing
from zero. For $W=L,R$ assume
$$
       (k+s)^2-(r+W(s))^2
                    \quad\text{is nondecreasing}.              \tag{124}
$$
In the constant-germ case for $L$ require
$w<0$ initially, and for $R$ require $w'<0$
initially. These strict requirements concern
punctured intervals. Write $\lambda=k/r$.

**Cusp obstruction.** Suppose §89 applies at
$A$ and, in reversed horizontal coordinates,
at $E$, with the same upward direction. For
the last conclusion of §89 at $A$, it suffices
that the incident data there satisfy $b/a> 1/\sqrt3$ **if** $\lambda\ge 1/\sqrt3$.
Then this configuration is impossible.

For instance, at the first change $q$ of
§86 with $q<a$ take $r=a-q$, $k=Z(q)$.
The additional numerical condition holds
if $T_H(q)\le T_H(0)$, since
$k^2-r^2\le b^2-a^2$ and $0<r<a$.
In using this observation the two §89
assumptions are still needed.

### A pin test at either end

Pin the departure at $A$. Use $E$ on the
walk starting along its preceding leftward
horizontal and continuing into its upward
departure. With subscripts $B,C$ denoting
the abscissas of the upper and lower reflected
slots, vary $B$ on the left side, and $C$
over both sides through their common point.
Write $z$ for the signed parameter of $C$,
negative on the left. Eliminate its companion
height by
$$
          s_B=|z|+u+v,\qquad s_C=|z|,\qquad
          x_B=-L(s_B).
$$
In particular $x_C>x_B$. On the preceding
horizontal put $v=0,\ w'\ge0$. The remaining
equations are
$$
 \begin{split}
        M&=x_B+x_C-w+w'=0,\\
        D&=(2r+2w-x_B-x_C)(x_C-x_B)
                  -(u-v)(2k+s_B+s_C)=0 .                    \tag{125}
 \end{split}
$$
At sufficiently early pins these give odd
degree. Here are the choices for one fixed test
region. Choose a small left end $z=-\delta$.
If the control in (124) for $L$ is nonconstant
on each initial interval, take $\delta$ at
a point with positive derivative. Such choices
exist by local Lipschitz continuity, from
(124) and monotonicity of $L$. If constant
initially take $\delta$ inside that interval.

At $v=0,z=-\delta$, $D$ is strictly negative.
Indeed it is minus the increase of (124)
from $\delta$ to $\delta+u$ plus
$2w[L(\delta+u)-L(\delta)]$. Use the derivative
choice and $w\to0$, or in the constant case
$w<0$. At a short fixed positive $z$ we have
$D>0$ throughout, by the strict transverse
gap and small $u$. On the initial face of
the $E$ path take $w'$ large compared with
the small abscissa ranges at $v=0$, so $M>0$.
On its final face take a short fixed positive
$v$, so $D>0$. On the part of $z=-\delta$
after the horizontal $M<0$ by taking that
departure short compared with $L(\delta)$.
Thus, walking from the initial to final $E$
face on the left edge, one passes from $M>0$
to $M<0$ in $D<0$, and can reach $D>0$
only on the $M<0$ side. This gives odd winding.
The elimination in height uses a range of
$B$ from $s_B=0$ to a fixed slightly larger
value than required. There is slack at both
ends for each fixed positive pin window.

The angle of $BC$ relative to vertical is
nonzero at all roots and tends uniformly to
zero as the pin approaches its start. Indeed
$v<u$ by (125) on the departing part. All
pin limits have $u=v=0,x_B=x_C$. They could
a priori use $z<0$ and the preceding horizontal
at $E$. They still have vertical $BC$.

Use N as in §81. We obtain a limit on a
single assignment from the starting pin to
a positive pin. The $A$ projection traverses
an initial piece of its departure. The $E$
slot cannot move on its horizontal on this
assignment: the opposite would then use a
horizontal or vertical line. Consequently all
starting witnesses have $z=0$ and $E=(-r,0)$.
Indeed at a witness with $z<0$, $E$ is in the
interior of a horizontal. Take the preceding
extension at $E$ short enough that every such
position is locally pure. Then even a fixed
$E$ must use the horizontal by the pure-position
observation of §81. At a witness with $z=0$
the asserted position follows by midpoint.
The $B$ slot thus moves on the left germ
since $s_B\ge u>0$ at a positive pin.
The same argument with $A,E$ exchanged and
left-right reflection gives a second assignment
with $E$ as pin and $B$ moving on the right germ.

## 91. The two assignments at this cusp

A useful detail about §89 is that for $c>0$
it suffices to have **open arcs on the reflected
support arbitrarily near $A$**, not necessarily
an entire germ. The downward exclusion uses
only short genuine arcs. On the upper side
use any of these arcs for the pin on $f_+$.
The variables on $f_-$ in §89 come from the
actual full germ. Both calculations work
unchanged. Once $c=1/\sqrt3$ and the actual
germ is straight, the extra ray, if approached,
is present on a full initial interval. Indeed
by the sector restriction at $A$ the open
sector between the rightward ray and the actual
one contains only its bisector. Use local
connectedness to join a point of this bisector
to zero in the test window. Before reaching
zero the bisector cannot be left. For $c<0$
we shall need only $|c|\le1/\sqrt3$ under this
weaker premise. The horizontal shift of §89
gives it, taking the extra contacts as pins.

We use this detail for a stationary time at an
endpoint in a limiting principal assignment.
There are always open arcs of $K$ on that
slot's assigned support arbitrarily close to
the limiting position. Indeed if its projection
moves before the limit, use connectedness and
stabilization. If already constant at a fixed
stage, it must be gated, as in Steps following
(39). A gate on the stabilized support is
locally on it by the generic support choices.

### Possible moving slots

Call the two assignments of §90 the $A$ and
$E$ assignments according to their pins.
Each pivot travels on an initial part of its
actual upward departure, hence on an analytic
germ. Its abscissa as a function of height
has finite derivative there. Indeed for
parallel supports this follows from nonconstant
height. Otherwise the quadratic carrying the
two horizontal corners has no linear term in
abscissa since it goes through $(\pm r,0)$.
If the coefficient of squared abscissa is zero
it is a pair of axis-parallel lines, impossible
since a vertical pivot is excluded. Otherwise
the derivative in abscissa is nonzero at each
corner. Thus the upward motions can be written
$$
      (r-Pu+O(u^2),u),\qquad(-r+Qv+O(v^2),v).
$$
Here $P,Q$ are numbers, not position labels.

Using $\xi,\zeta$ for the plane coordinates,
write the complementary supports, when not
parallel, as
$$
  \begin{split}
    \xi^2-\zeta^2+2\theta\xi\zeta+2rm\zeta&=r^2,\\
    \theta(\xi^2-\zeta^2)-2\xi\zeta+2rm\xi&=-\theta k^2,
  \end{split}                                                   \tag{126}
$$
for the horizontal and vertical corner pairs
respectively. This is the common-center
quarter-turn convention for the gradients
in G. We have $\theta\ne0$, since the upper
slot moves in both coordinates. In particular
at $(0,k)$ the second support cannot contain
both the left and right motions: subtract its
value there and divide by positive height
increment. Both secant slopes in abscissa
over height are bounded by (124). Since
$\theta\ne0$, $rm-k$ cannot vanish and the
slope is unique and nonzero.

If the nonpin horizontal corner also moves,
it follows its upward departure since the
horizontal is excluded by §90. Both slopes
then satisfy $P=m+\theta,\ Q=m-\theta$.

In the $A$ assignment, if the lower slot $C$
moves, it follows the **right** branch. Indeed
if it followed the left, the two supports at
$B,C$ would be interchanged by reflection in
the horizontal. Parallel lines are impossible,
and (126) would require the mixed term to
vanish on a nonlinear conic or the reflected
lines to be perpendicular. In the line case
the two lines meet on the horizontal, so the
first level would be the two coordinate
directions through that intersection, also
impossible. Apply the same argument for the
other pin. When $C$ moves, the two vertical
corner supports therefore have slopes in
abscissa over height of the **same** weak
sign, both finite. Thus they cannot be
perpendicular. They are either parallel
or on one nonlinear conic.

### The lower position cannot stay fixed

Suppose $C$ is stationary on the $A$ assignment.
Then $E$ moves as well. If both assignments
use (126) they must use the very same first
support since both carry the $E$ germ. Even
for a line germ, the perpendicular line through
the other starting position fixes the pair.
But then the second support would carry both
upper motions, already excluded.

Suppose the $A$ assignment is parallel. Its
lines have negative slope in abscissa over
height, fixed by the movement at $B$. In
particular $Q<0$. The $E$ assignment cannot
be parallel since its upper movement has
positive slope. If its $C$ stays fixed it
would need two perpendicular lines at the
horizontal corners already moving on parallel
lines. If its $C$ moves, it uses part of
the reflection of the left straight branch.
This requires perpendicular lines at the
vertical corners, impossible as above.

The remaining possibility is (126) on the $A$
assignment and parallel lines on the $E$
assignment. On the latter $Q>0$, and $A$
cannot move since its line is already specified
as perpendicular in (126). Thus $C$ moves,
and the reflected left branch is also linear,
with $L(s)=Qs$. Both levels in (126) must be
line pairs. The center is
$$
 \left(-\frac{\theta mr}{1+\theta^2},
               \frac{mr}{1+\theta^2}\right).
$$
Their values there force $m^2=1+\theta^2$,
$PQ=1$ and $k=r$. Hence $0<Q\le1$ by (124),
$m=(Q+1/Q)/2\ge1$, and
$\theta=(1/Q-Q)/2\ge0$. But the tangent at
$(0,k)$ of the second support gives
$(1-m)Q=\theta$, requiring $\theta=0$,
a contradiction. This excludes a stationary
$C$ on either assignment.

### Reflection at the remaining stationary corners

Thus both upper and lower slots move on both
assignments. If either uses parallel lines,
so does the other, since the linear upper and
lower motions in one give reflected linear
motions in the other and perpendicularity
is impossible. Then $P=Q>0$ and
$L(s)=R(s)=Ps$. The nonpin horizontal corner
is stationary on each assignment, since its
actual germ slopes the other way. The assigned
support at $A$ on the $E$ assignment is the
horizontal reflection of the actual germ.
Hence §89 with its sparse variant gives
$P=1/\sqrt3$. But $P\le\lambda$ by (124),
so the last assertion of §89 applies and
gives a contradiction.

Otherwise the $B,C$ supports are nonlinear
and the two vertical assignments are reflected
in the horizontal, by the common germ after
reflection. Consequently the horizontal
assignments are also so reflected. In (126)
use $\theta,m$ for the $A$ assignment. Then
$$
                P=m+\theta,\qquad Q=\theta-m .
$$
The two slopes of the vertical corner motions
give
$$
         L'(0)=\frac{\theta k}{k-rm}>0,\qquad
         R'(0)=\frac{\theta k}{k+rm}>0 .
$$
The strict signs follow as at $(0,k)$ above,
and these derivatives are in the width
increment $s$. In particular $\theta>0$.

Neither nonpin horizontal corner can move.
It would travel on both assigned supports
there. A common nonlinear level is impossible
by reflection and $\theta\ne0$. A common line
germ would be horizontal or vertical, since
its reflection at that same corner is also
the assigned line there. Thus at both horizontal
positions the extra reflected support has
arbitrarily close arcs in $K$. At least one
of $P,Q$ is strictly positive. By §89 and its
sparse version that germ is straight of slope
in absolute value $1/\sqrt3$ in abscissa over
height. But then the first level of (126)
is a line pair, so $PQ=-1$ in the present
sign convention. The other slope has absolute
value $\sqrt3$, impossible by the sparse
restriction at the other corner. This proves
the cusp obstruction.

## 92. Allowing backtracking on one side

The conclusion of §§90–91 still holds when
$L$ is continuous, positive off zero, and
instead of strict increase satisfies
$$
       L(s+h)-L(s)\ge-\mu h
                  \quad(h>0),\qquad 0<\mu<\lambda.            \tag{127}
$$
All other hypotheses, including (124), stay
in force. For example the extra monotonicity
of $(k+s)^2-(R_0-L(s))^2$ with $R_0>r$
gives (127) after shortening.

Use the $E$ pin test first. It still gives an
assignment, since in that calculation the upper
slot is on the strictly increasing right side,
and on the new left side only positivity is
used. If its lower slot moves, that motion is
on the left by §91, which applies unchanged
to the slot alternatives within this assignment.
Thus $L$ on an initial interval is linear or
on the analytic graph of (126) with strictly
positive derivative. Here we use bounded slopes
from (124), (127), and the nonzero derivative
in abscissa of the second equation of (126)
at either vertical corner. Now §90 applies.

Suppose the lower slot stays fixed. The two
horizontal corners therefore already have the
prescribed analytic germs. We will obtain
the $A$ assignment as in §90, which suffices:
the rest of §91 uses no monotonicity of $L$
except the nonnegative limiting secant slope
from zero bounded by $\lambda$.

In (125), the only modification to the degree
proof is that $x_C-x_B$ can be negative on
the left. It is bounded below by $-\mu(u+v)$.
Consequently $D>0$ still holds at any fixed
sufficiently early terminal value of $v$, for
$u$ small, since $r\mu<k$. All roots satisfy
$v\le C u$ for some fixed constant $C$, by the
same estimate in (125) and the strict margin.
In particular their angle tends to zero at
the starting pin.

If $P<Q$, an axis-parallel root at a positive
pin has $v=u$ and
$$
               x_B=x_C=(Q-P)u/2+O(u^2)>0 ,
$$
impossible. This gives the assignment as before.
The parallel $E$ assignment has $P<0<Q$.
For (126), $P-Q=2\theta\ne0$, so only $P>Q$
remains. Here $\theta>0$, and the right upper
slope from (126) gives
$$
               0<\frac{\theta k}{rm-k}\le\lambda .
$$
Thus $m>\lambda$ and $P>Q\ge\lambda$.
On a sufficiently short pin interval the
$A$ germ is either nonlinear on (126) or a
line not parallel to an axis and not of slope
$\pm1$. In the line case this follows also
from $PQ=1$, since both horizontal corners
move on the $E$ assignment.

### The possible aligned middle

Use N §§1–3,5 with independent meshes, first
shrinking the two horizontal-corner meshes
together with the other two fixed. Use pin
windows with one end tending to zero at the
last limit. If the limiting network direction
is not axial, use inner intervals near the
initial pin avoiding that direction to get
one assignment as in §81.

Suppose the limiting direction is axial.
No such limiting attachment can move $A$.
Its lines make angles that are multiples
of $\pi/4$ with the axes. If $A$ moves on
a nonlinear support in this attachment, the
other pair is the aligned zero pair, so that
support has axis-parallel principal directions.
Neither possibility carries an interval of
the $A$ germ just described, since $\theta$
in (126) is nonzero. By N §3 take limits of
the exact-direction tuples. At each of the
two pin ends they have the corresponding pin
position: otherwise the connection back to
the limiting set on one attachment would move
the pin.

Fix a closed nontrivial band of intermediate
$u$ values strictly between these two limiting
ends. The interpolated continua of N §§3,5 at
the intermediate mesh limit must span this
band for sufficiently late outer meshes, by
compactness. On this band the two horizontal
slots are on their prescribed analytic upward
arcs. Indeed they are already on the walk in
the intermediate limit, and their small common
tilt implies $v>0$ by the lower bound on $u$.
For all sufficiently small tilts the chord
direction condition determines $v$ uniquely
and analytically in terms of $u$, by the
implicit function theorem. At zero tilt the
center derivatives in abscissa and ordinate
are $(Q-P)/2+O(u)$ and $1$. Both are bounded
away from zero after shortening. This persists
for small tilts even in coordinates rotated
with the chord. Thus the centers over this
band cannot lie on countably many lines
parallel to those coordinates. But the
two-mesh lemma, with pairs exchanged, gives
exactly that restriction on the interpolated
continua. This contradiction proves the
extension.

## 93. Flat sides of the cusp and vertical departures

We retain the conditions of §90 or §92, now
allowing vertical germs. We also allow $w\le0$
initially when the left control (124) is constant,
and likewise $w'\le0$ for the right one, in place
of the strict inequalities. Use the §89
assumptions at **both** sources, as before.
There is just one remaining type not excluded
by the present argument:
$$
 \begin{gathered}
    w=w'=0\quad\text{on initial intervals},\\
    L(s)=R(s)=\sqrt{r^2+2ks+s^2}-r
             \quad\text{on an initial interval}.              \tag{128}
 \end{gathered}
$$

### Longitudinal zeros at a flat side

If the left control in (124) is constant near
the start, $L(s)=\lambda s+O(s^2)$. Suppose
$w\le0$ there. In the cone
$$
                           -\lambda u/2<w<0
$$
use (125) with $E$ on its preceding horizontal
and $C$ from the cusp onto its right side
$0\le z\le\epsilon u$, for a small fixed
$\epsilon>0$. Thus $v=0$ and $s_B=z+u$.
Now $w'=w+L(z+u)-R(z)$ is strictly positive,
with margin, by (124). The residual $D$
at $z=0$ is $2wL(u)<0$. At $z=\epsilon u$
it is strictly positive: its leading terms
are $2r(L(z+u)+R(z))-2ku\ge2k\epsilon u+O(u^2)$.
The two length bounds hold and the $E$ contact
is in a punctured genuine horizontal.

By M §3 the pin in this cone is locally on a
vertical, a horizontal or a line uniformly
close to horizontal. Indeed the opposite pair
$B,C$ is uniformly near vertical in these tests.
Each component follows one line. It cannot
approach $w=0$ at its terminal end. On a
vertical $w$ stays fixed, and on the other
lines increasing $w$ would strictly increase
$(a+w)^2-(b+u)^2$ for small enough windows.
But this function is nonincreasing by (115)
and M at the original source. Thus either
$w<0$ immediately or there is a vertical germ,
since any return from $w<0$ into $w=0$ would
enter the cone first. The same applies to
the other side.

### One vertical germ

In the following observations call a side
*left* or *right* according to which upper
branch is used by a pin test. The pin on the
left test is $A$ and on the right test is $E$.
The §90 argument works for a vertical pin
when its control (124) is strictly increasing
on every short initial interval and the tested
branch is strictly increasing. Its principal
assignment may now begin at a point away from
the cusp, with the other horizontal slot on
its preceding interval. But the vertical
pin forces either four vertical lines, impossible
for a moving reflected slot, or the other
horizontal slot on a horizontal line. Thus
the two reflected slots use the level of the
corresponding active anchor. For example for
the $A$ pin the level is $Z^2-(x-r)^2$
in local coordinates. At least one moving
slot then traces part of the left side:
if the initial reflected contacts are away
from the cusp, both are on that side locally
and at least one moves. At the cusp the
upper one moves since $s_B\ge u$.
This is impossible on any window of strict
increase of that control.

Suppose first that $A$ is vertical and $E$ is
not. Use the $E$ test with increasing $R$.
Its lower slot must move, since motion of
$A$ on its horizontal or vertical would
require $E$ to move on an axis-parallel line.
By §91 the lower slot uses the left side,
so that both $L,R$ are analytic and strictly
increasing near zero. If the left control
varies, it increases strictly after shortening
and the preceding vertical test is impossible.
If it is constant, the two vertical positions
cannot belong to one nonlinear assignment.
Indeed the left side would impose the level
of $Z^2-(x-r)^2$, and this quantity strictly
increases on the right. Thus the two lines
are parallel and the left flat side requires
$k=r$ and slope of absolute value one.
At the fixed $A$ corner the assigned line has
positive slope one. The required extra arcs
in $K$ on that line are excluded by §89,
using its downward exclusion and the final
vertical observation.

The same proof applies with the roles reversed
when $L$ is strictly increasing. With only
(127) on $L$, and $E$ vertical, we verify
the nonvertical $A$ test below.

## 94. Vertical tails with backtracking

Suppose $E$ is vertical, $A$ is not, and
$L$ satisfies (127). Use (125) with the
boundary modification of §92. We justify a
single assignment from the starting pin even
though $x_C=x_B$ may occur in the left part
of the square.

Take the upward part at $E$ **genuine except
arbitrarily close to the corner**. Here are
the details of this usage. The vertical
departure agrees with a pure genuine ray on
a punctured initial interval. Take a generic
cut on this ray at height $\epsilon$, including
it in the residual choices with all other gates
at the given stage. Follow the walk approximation
up to this cut and continue using a genuine
crossing of the punctured ray. One can take
the endpoint of the former by cutting at the
transverse segment at $\epsilon$, since points
of the walk on this pure ray just below and
above $\epsilon$ have strict opposite signs.
Choose the stage sufficiently late for that
window. The actual new join shrinks to this
one cut. Trim the genuine continuation between
bracketing levels, allowing backtracking.
All the end signs used for degree are preserved,
or one may first interpolate on the genuine part
to a linear traversal with its same endpoint
limits. Let $\epsilon\to0$. In the second
limit keep the vertical coordinate on that
part. Every slot projection remains a contiguous
piece at a fixed stage and obeys N §2. In
particular a position of $E$ at positive
height bounded below in the limit uses the
exact vertical in the first limit and cannot
be a gate.

As before, if the limiting common angle of
the horizontal pair is nonzero, use small
inner pin intervals avoiding it. Suppose it
is zero. On a fixed closed inner interval
of the pin with $u\ge u_0>0$, any moving
mirror then has $v>u_0/2$ at late stages,
by the common angle. No principal part can
attach to such a mirror within this pin
window. Indeed the $E$ slot there is genuine
vertical and the other three slots are off
that line with slack, so the no-attachment
argument of M §3 applies on a neighborhood,
including the moving-germ requirement at
a limiting incidence. By G on the restricted
continuum it is therefore on one principal
assignment or has the common direction
throughout. In the latter case $E$ is genuine
throughout, and M §3 puts $A$ on the
reflection of the vertical across the other
diagonal, a vertical in the limit.

Take inner intervals with one end fixed
at $w\ne0$ and the other tending to zero.
On each such interval, for sufficiently late
choices of the latter end, the $A$ abscissa
varies. Use N §1 to retain continua spanning
these intervals before taking the limits.
Thus the common-direction alternative cannot
suffice. Diagonal selection gives a limit on
a single assignment from the starting pin,
as required. The §90 argument then applies
with the nonvertical pin and vertical other
corner: the other horizontal position cannot
move, the lower position moves on the opposite
side, and the two branches are analytic with
strictly increasing widths in absolute
displacement. This reduces to §93.

### Both tails vertical

If the left control (124) is nonconstant on
every initial interval, use the $A$ pin with
only $z\ge0$ in (125), with both $w,w'=0$
on the upward portions. At $z=0,v=0$ the
last residual is strictly negative, since
it is minus the gain of the left control
from zero to $u$. At $z=0,v>0$ we have
$M=-L(u+v)<0$. The other faces have the same
strict signs as in §90, so again the degree
is odd. Now $x_C>x_B$ and as $u$ tends to
zero all roots approach the cusp. Hence we
get a single assignment from that point.
The vertical $A$ pin and moving upper slot
force the two reflected positions onto the
level of the left control. This is impossible
by its strict gain from zero. Interchange
the sides. Both controls are therefore
constant on initial intervals, giving (128).

## 95. A simpler cut at any width extremum

The following observation supersedes the entire
cusp analysis of §§89–94 **whenever zero-degree
sections with the indicated limiting roots can
be removed**. It does not require analytic arcs,
slope bounds, intervals of strict monotonicity
on the two sides, or even a single extremal
parameter.

Use a positive match $(Y(t),\pm Z(t))$ on a
horizontal motion. The supporting horizontal
intervals use the notation of §86. The same
argument uses any two compact ordered
traversals. Suppose locally

* the folded position $(Y,Z)$ is injective,
* the inner supported half-length is strictly
  positive, with a nonempty interval of
  supported half-lengths,
* all supporting endpoints that can occur
  over this short window have departing
  tails in the same weak transverse sign,
  with strict signs available for the ends
  of arbitrarily short tails.

Include **both** endpoint choices at a change
of active endpoint. The interval of half-lengths
may even shrink to a point at a joint, provided
the signs required there are included. Keep
the interior positions of each supporting
interval on the horizontal itself.

**Cut.** If $Z$ is not strictly monotone on
the window, there is a transverse cut of
degree zero across an arbitrarily short
subwindow. At a strict extremum it has
precisely the full diagonal range of supported
half-lengths there as limiting roots. More
generally it may have this range at a compact
set of extremal times.

Indeed take a local minimum $m$ of $Z$ between
strictly larger end values, or a local maximum
between strictly smaller ones. Use a closed
extremal window $[l,h]$ with those inequalities,
choose an interior contact $\tau$ at $m$, and
put
$$
             g(t)=\operatorname{sgn}(t-\tau)\,|Z(t)-m|,
             \qquad \psi(s,t)=g(s)+g(t).                      \tag{129}
$$
This is continuous. For a plateau one may
instead take $g(t)=t-\tau$ within the plateau.
The two end values on the diagonal have opposite
strict signs. Wherever $\psi=0$ we have
$Z(s)=Z(t)$. Extend the supporting intervals
by the indicated short tails, finishing in
strict transverse signs. Endpoints which are
strictly inactive need not be extended. Use
the four equations from (55), now with (129)
as the last.

On this cut, the transverse midpoint residual
is just minus the sum of the two support
departures. At any root both must be zero.
The supported diagonal still has positive
length, so perpendicularity gives $Y(s)=Y(t)$.
Thus $s=t$ and $g(t)=0$. These roots are
interior in both reflected parameters and
also miss all support ends by the strict tail
signs or inactivity with slack. Consequently
the degree is zero: perturb the transverse
midpoint residual slightly in its weak sign
on the cut, leaving no roots. This calculation
persists under small uniform perturbations,
including the walk approximations for each
fixed choice of tails.

As the tails shrink, no extra limiting roots
are introduced. At each diagonal zero of $g$,
every allowed unextended support choice does
give a root. Thus the limiting section data
are exactly the full indicated diagonal ranges.
To take short windows in (129), use a plateau
if one is present. Otherwise one can take
arbitrarily short windows about an extremum
inside a larger window of strict end inequalities:
the level has empty interior, so strict witnesses
exist on both sides arbitrarily close.

For the injectivity assumption it suffices
that either active order is monotone on a
fixed support level on the window, meaning
$J_e$ monotone for a fixed $e$. A repeated
position would give a repetition on a single
conic branch or tree of lines. In particular
at the inner change of §90, when $p\ne q$
and $S_H$ is monotone there, this applies
without any of the slope or regularity
assumptions of §90. If one uses only a cut
with a **single** limiting time, an isolated
local extremum or a plateau still suffices.

## 96. Splicing the two ends of a section

We extend the signed section calculation
[Steps (55)](several-axes.md) to long
embedded subarcs. Neither order is required
away from the **two chosen times**. In
particular either anchor may switch, arbitrarily
often, between the chosen times.

Use the variables, tests and orientations of
(55) with $A=(-X(s),Y(s)), P=(X(t),Y(t))$,
$B=(d,b), C=(w,c)$, $X>0$. On a compact time
interval $W$ assume $(X,Y)$ is injective. Put
$$
 [i(y),o(y)]=\{k:y-k\in I,\ y+k\in J\}.
$$
Require $0<i<o$ throughout the ordinate range
of $W$. Choose two interior times $t_i,t_o$,
possibly equal, with exactly one active endpoint
$e_j$ of the two support intervals at the
respective bound $j(Y(t_j))$. Take the signs
$d_j,\zeta_j$ of (55), using the actual
departure at $e_j$. Assume at each chosen time

* $V=(X^2-Y^2,2Y)$ is differentiable and
  $J_{e_j}'=V_1'+e_j V_2'\ne0$, in some
  increasing local parameter. Use the sign
  of this derivative for $\nu_j$, or
* $J_{e_j}$ is constant on a neighborhood
  and the departing tail can end with both
  transverse and longitudinal displacements
  nonzero arbitrarily near the attachment.
  Use (112), with the two signs jointly
  attainable. Here $Y$ or $-Y$ is itself a
  valid parameter by injectivity.

When the times agree use one common local
parameter. In particular the hypotheses include
ordinary strict variation at differentiability
points of the two-order parametrization, and
tilted plateaus. At coincidence with a plateau
the other active function is affine with
nonzero derivative in the plateau parameter.

For $\bar Y=(Y(s)+Y(t))/2,\ k=(c-b)/2$ put
$$
 v=\frac{k-i(\bar Y)}{o(\bar Y)-i(\bar Y)},\qquad
 \psi=t-\theta(v),                                             \tag{130}
$$
with $\theta$ continuous between $t_i,t_o$,
constant $t_i$ near and below zero, constant
$t_o$ near and above one. Use (130) in place
of the last test of (55). Then the integer
degree on $W^2$ times the two supporting
intervals with sufficiently short tails is
$$
               \frac{\zeta_o\nu_od_o-\zeta_i\nu_i d_i}{2}.     \tag{131}
$$
The limiting section as tails shrink is
exactly
$$
 \begin{gathered}
   0\le v\le1,\qquad s=t=\theta(v),\\
   k=(1-v)i(Y(t))+v o(Y(t)),\qquad b=Y(t)-k,\quad c=Y(t)+k .
 \end{gathered}                                                 \tag{132}
$$
In particular it spans the full support strip
from one bound to the other. It separates the
portions of the strip at the two ends of $W$.
One can use (130) directly in time coordinates
on the approximating walks by the same uniform
perturbation principle as in (55).

### Clearance and straightening

Append tails only at the two selected ends.
Before extension, $E_2=0$ gives $v\in[0,1]$,
and $E_1=E_3=0$ gives $V(s)=V(t)$ by (56).
Thus all roots are (132). Each point of (132)
is an actual root on the original supports.
In particular an endpoint can occur only at
its selected time, the other support strictly
interior. The same localization to arbitrarily
small neighborhoods holds for all roots as
extensions shrink, by compactness. It holds
also under arbitrarily small uniform changes
to the data. In that neighborhood of a support
end $t$ is exactly $t_j$ by the constant
portions of $\theta$, and only one slot can
be on an extension.

On the end face at that slot let the final
longitudinal displacement be $r$. By (56)
we must have $J_{e_j+r}(s)=J_{e_j+r}(t_j)$.
In the derivative case this forces $s=t_j$
locally, uniformly for small $r$, by the
strict sign of the divided difference with
$t_j$ fixed. In the plateau case use
$2r(Y(t_j)-Y(s))=0$. Thus no end-face root
is possible by the strict transverse sign.
The two reflected time boundaries are protected
by the localization itself. This also proves
the assertion about the limiting roots, allowing
extra roots at fixed tail length.

One may first remove plateau degeneracies by
a small plane shear of $V$, adding to $V_1$
the function $2\epsilon Y$ locally at each
chosen plateau time with $\epsilon$ of the
sign of its end displacement $r$. Use disjoint
smooth plane cutoffs at distinct chosen images,
so this is an injective change for sufficiently
small coefficients, preserving $V_2$ and
positivity of $X$. The plateau equation now
has $r+\epsilon$ in place of $r$ including
during interpolation, with unchanged strict
sign. Other strict derivative signs persist.
The time localizations used here can be fixed
first, by taking tails and perturbations
small enough. After this change both derivative
tests apply. We can thus straighten all tails
to arbitrarily short outward longitudinal ramps
with transverse linear ramps to small nonzero
values of the specified signs. In doing this
one may shrink the old displacements first,
keeping each final longitudinal sign until
its magnitude is small compared with the
nonzero shear. This protects the plateau
face throughout. For ends not active at
either selected time one may extend their
ordinates too with zero transverse coordinate.
Use a common added length $\delta$ at all
four ends. There is no boundary loss if we
also change (130) to use the extended bounds
$i-\delta,o+\delta$, by the same localization.

### Chord calculation

Use the actual ordinates after straightening.
Change coordinates as in (55), further replacing
$k$ by $v$ using the extended bounds. The latter
is an increasing affine change for fixed $s,t$.
The substitutions $b+c=Y(s)+Y(t),\,t=\theta(v)$
now leave exactly $s\in W,\,v\in[0,1]$.
The full degree is minus the degree on this
rectangle of
$$
 T_{b,c}\big(V(t)-V(s)\big)+D,\qquad
 T_{b,c}(u)=(u_1+b u_2,u_1+c u_2),\qquad
 D=-2(X(t)+X(s))(w,d).
$$
Indeed the block eliminations and their
orientations are those in (55). Equivalently
use the two eliminated variables $E_2,\psi$
themselves, then restrict to their zero slice.
No differentiability of the changes of
coordinates is needed. The maps $T_{b,c}$ are
uniformly invertible as $\delta$ decreases.

On $s<t$ take a continuous real angle lift of
$$
                      R(s,t)=\frac{V(t)-V(s)}{t-s}
$$
by injectivity and simple connectivity.
Use the symmetric lift for $s>t$. On $t=t_j$
the limits of the lift as $s\to t_j$ from
the two sides agree. Indeed join
$(t_j-h,t_j)$ to $(t_j,t_j+h)$ in the upper
triangle by chords straddling $t_j$ of length
$h$ in the time parameter. All these quotients
tend uniformly to $V'(t_j)\ne0$, so their
lifts use one short angle interval. Use local
parameters as above, spliced increasingly into
the global parameter before making the section.

Choose a continuous nonzero vector $U(v)$
with $U(0)=V'(t_i), U(1)=V'(t_o)$, using those
specific real angles at its ends. Off the
diagonal interpolate lengths and lifted angles
from $R$ to $U$. Use the interpolated vector
**multiplied by $t-s$** and put that product
zero on the diagonal. This homotopy is
continuous everywhere, since the norm of the
product is bounded by
$$
                     |V(t)-V(s)|+|t-s|\max |U| .
$$
No diagonal limit of chord directions elsewhere
is used.

On the $s$ faces and away from $s=t_j$ on either
$v$ face the chord product stays bounded away
from zero uniformly for the homotopy, so the
ramps can be taken too small to give boundary
roots. Near $s=t_j$ on the corresponding $v$
face only the chosen endpoint is active. The
interpolated vector before multiplication by
$t-s$ retains strict sign $\nu_j$ under the
functional $u_1+(e_j+r)u_2$, by the short-angle
property and small $r$. That coordinate of
$T_{b,c}$ has zero displacement. At $s=t_j$
the other coordinate has strict displacement.
This proves clearance on the entire boundary.

Finally use the positive frame with columns
$-T_{b,c}U,-J T_{b,c}U$ as in (55), with $J$
positive quarter turn. The first component
is $s-t+O(|D|)$. The second, near $s=t_j$ on
the corresponding $v$ face, has sign
$-\zeta_j\nu_j d_j$ by the determinant with
$D$. Remove the $O(|D|)$ term, since on those
faces only this neighborhood can then have
first component zero, and the $s$ faces have
fixed strict first signs. The second component
can now be homotoped to the linear interpolation
of its two stated signs. The planar degree
and the minus sign from elimination give (131).
$\square$

## 97. A spliced section in the marked interpolation

In using §96 on the ordinary walk take four
disjoint closed time windows, with the supports
on their full traversals and the two reflected
windows inside a positive match. It suffices that
(132) stay in the prescribed cyclic order.
One can subdivide the product or use its cyclic
part provided all roots on the section are
included. In fact the four slots in (132) are
distinct, and (132) is connected, so they have
one cyclic order. There is a uniform positive
separation of their times as well as of their
positions. In particular the section roots are
bounded away from degeneracy. If the full
windows overlap, take a fixed small neighborhood
of (132) in the product where the order holds
and use excision. Strict end-face clearance is
still that of §96.

Use fixed sufficiently short tails in the
exterior-root construction of Steps after (39).
Remove a slab at a zero-degree section of §96,
retain the side in the projected data, and take
limits as there, including taking the slab
radius to zero. The whole strip in the two
specified support intervals and this match
will be called the base strip. Its intersection
with the cut is exactly (132), separated
from all lateral product boundaries even though
its projection can touch a support endpoint.
Use the sign of $\psi$ with a cutoff equal
to one near the cut as in Steps. No side
identification is made here.

The following observation is about the actual
limit and the extra paths in N §3. It permits
motion on principal parts through the cut,
but only in one direction.

**Alignment.** Suppose a varying limiting
principal piece has in each of its four time
projections the corresponding time of a member
of (132). The four times need not occur
simultaneously on the piece. Then the piece
has $B,C$ on the
specified vertical with **one of them fixed**.
Every positive member has $A,P$ reflected
across that vertical.

To prove the assertion use N §2 to stabilize
the whole assignment and to obtain at least
three moving slots. If the two supporting
times are interior to their vertical traversals,
one of them moves, hence is assigned the
vertical. A parallel assignment is impossible
since the two opposite supports would coincide.
The other vertical position must be on the
horizontal through it and cannot move on that
line by its interior time. Thus it is fixed.

Suppose $B$ is the active endpoint and $C$
interior. Write $b,c$ for the ordinates at the
section point. If $C$ moves it is assigned
the vertical. Then $B$ is assigned its
horizontal and the reflected slots are on
$J_b=$ constant. At least one of them moves,
so at a derivative choice we contradict
$J_b'\ne0$ even on a one-sided interval.
At a plateau choice $B$ cannot move on that
horizontal since it has arbitrarily close
nonzero longitudinal displacements on the
departure side, and is vertical on the other.
This again gives a fixed horizontal slot.

Suppose instead $C$ is fixed. Now both
reflected slots move. Their germs at the
section times have the two reflected tangent
lines, by the nonzero derivative of $V$
in §96. A parallel assignment is impossible.
Indeed those lines would be either horizontal
and coincident for $A,P$, or vertical and
then coincident for $B,C$. For a conic or
fan put the origin at the section center and
write the equation of the common traceless
quadratic of $A,P$ as
$$
       u(x^2-y^2)+2vxy+ry+\text{constant}=0 .
$$
The linear $x$ coefficient vanishes by the
two section positions $(\pm X,0)$. Thus
$$
        2uXX'+(r\pm 2vX)Y'=0
$$
at the chosen time. If $Y'=0$ then $u=0$,
so the level splits and both horizontal
tangents cannot use the distinct assigned
lines. If $Y'\ne0$ then $v=0$. The other
level is therefore a product level with axes
parallel to the coordinate axes. It contains
both $(0,b-Y),(0,c-Y)$ in these coordinates,
so it splits, assigning one of them a horizontal
and the other the vertical. The moving $B$
cannot have the horizontal by the preceding
derivative or plateau argument. Hence $C$
has the horizontal. Exchange the slots for
the other active endpoint.

With the fixed slot at the origin of the two
assigned axes, the other moves on its vertical
and the opposite positions lie on the common
quadratic $x^2-y^2=$ constant. The midpoint
and perpendicularity equations give reflection
whenever the vertical length is nonzero.
We do not claim this at extra parts of vertical
length zero.

### The through-comparison rule

Take one-axis comparisons on the specified
vertical with limiting exact-direction marks
in the two **distinct maximal vertical time
intervals** of $I,J$. Suppose the reflected
times are in the component containing the
given match. These conditions hold for all
marks as soon as one mark is there and one
uses the one-axis interpolation with times.
Include any old vanishing jumps with the
usual separation from the new products.
Consider the following two labels on the
limiting exterior marks.

* For $t$ in $W$ use the sign of (130),
  with the recorded side at equality.
* Before and after $W$ in the order of the
  reflection component use $-$ and $+$,
  respectively.

Here and below the match is read in the
component order of §64. Partial overlap of
the projection with $W$ simply restricts the
label. These are continuous two-valued data
on the lifted marks. In particular the choices
of (130) agree strictly with the outside
labels at the two time boundaries.

**No such comparison joins different labels.**
This holds also when zero lengths occur in
the second limit, with the marked interpolation
of §3. For if two labels occur, separate the
two compact sets of marked data by N §§1,3.
A bridge outside the exact direction set gives
a continuum on a single assignment in the
second limit, joining witnesses of different
labels. A constant tuple cannot do this by
total disconnectedness of the fibers, now
also retaining sides. The aligned interpolation
between the witnesses, if it misses (132),
has constant label by continuity. Consequently
its time projections include the four times
needed for the alignment assertion above.
Thus on the actual limiting bridge one
supporting slot is fixed, the other on its
vertical, and all positive members are
aligned.

Here are details allowing the use of the actual
bridge instead of forgetting its labels.
Write $k=(c-b)/2$ on this bridge. The moving
vertical slot has its time interval inside
the specified maximal interval by connectedness
and the projected section time. We have $k\ge0$
throughout. Equality in the interior of the
moving traversal is impossible by S, since
the fixed time is on a different vertical time
component. There are positive $k$ since the
moving slot projection includes the section
ordinate. On $k>0$ the reflected positions
have common ordinate $(b+c)/2$, and horizontal
half-length $h$ with $h^2-k^2$ constant. Its
orientation cannot switch on the bridge.
In the fan it is given by the two distinct
assigned lines and the order of $B,C$. For
$h^2-k^2>0$ each hyperbola branch already
fixes the sign. For $h^2-k^2<0$ the vertical
length cannot vanish at all, even at an
extra zero, since the two antipodes would
then lie on distinct branches and reaching
that level with $k>0$ requires the same
branch. A switch of horizontal order would
now carry both reflected slots through the
vertex, repeating a subarc in disjoint time
windows. Indeed at a zero of $h$ they have
distinct times by the other positive length,
and each time projection is injective on its
branch. Thus there can be only one choice
of orientation, the one in the interpolation.
For this last identification it suffices that
the two witnesses do not both have $h=0$,
since in that case the interpolated length
segment is constant and cannot meet (132).

Hence at each $k>0$ the plane tuple is unique.
The inverse times of N §2 are unique as well.
They depend continuously on $k$, so throughout
this part the reflected pair belongs to the
specified component, using the interpolated
segment through the cut. In particular at
every point of this part the rule for the
labels applies, with actual side data at
equality. This is a continuous rule including
at $h=0$, since the section is strictly positive.
If $k=0$ occurs, the same inverse times give
a unique limit of these aligned data as
$k\downarrow0$. Use the one resulting label
on **all** of the zero fiber. This extension
is continuous, and agrees with any aligned
interpolation witness there by the limiting
orientation and the same inverse times.
Thus the actual bridge is separated, a
contradiction.

The rule cuts any actual one-axis comparison
using these two maximal traversals and
crossing the selected time window. It
also works between contacts with intermediate
times by using the signed positions relative
to (130). This is a rule about actual
representatives. In particular one may not
then collapse all widths at a switch, ignoring
the two labels. Nor does the proof prescribe
values on spurious cut roots in the extensions
of the two traversals. For example a return to
the vertical in a short tail need not belong
to the same maximal vertical time interval.
Its further comparisons require a separate
argument if prescribing a common sign to
the entire exterior face.

## 98. Transport through long plateaus

Use §86 on a positive horizontal motion, now
with $0<q<a$. Write
$$
 P=-a,\quad E=-a+2q,\quad A=a,\quad D=a+2p,\qquad
 h=p+q .
$$
Thus $P<E<A<D$. The intervals are $[P,E]$
and $[A,D]$. They are full distinct maximal
traversals in time. Write $Z$ for the positive
reflected width, $x$ for the center coordinate,
$S=S_H,T=T_H$. We use the orders of Steps
at (73) in the interior $0<x<h$. In particular
$S$ is monotone off $p$ and $T$ off $q$.
Assume local injectivity of $(x,Z)$. For
$p\ne q$ it follows from one of the fixed
monotone orders near each time, provided at
extremes the fixed-anchor order there is
included as well. At $p=q$ one genuine through
traversal at either $P$ or $A$ suffices across
this value. Indeed apply M with anchor $D$
or $E$, respectively, on a short neighborhood.
The opposite output then stays strictly inside
the genuine traversal. The horizontal germ
exception of M only requires using a small
interval of widths. Injectivity for one
monotone fixed quadratic follows from
injectivity on a level in N §2.

Call an inner or outer choice **available**
at an interior time if it satisfies the
corresponding single-end conditions of §96,
including uniqueness of the active end.
Use every jointly attainable choice of
signs there. Here the sign $d$ at any
endpoint is the transverse sign, in the
same coordinates as $Z$. Set
$$
   \chi_o=\zeta_o\nu_o d_o,\qquad
   \chi_i=-\zeta_i\nu_i d_i,\qquad
   \zeta_P=\zeta_E=-1,\quad\zeta_A=\zeta_D=1.
                                                               \tag{133}
$$
Assume nonzero degree for the spliced sections
of §96 on embedded subarcs in $0<x<h$.
This means that any two available choices
of opposite roles on one such subarc have
the same sign in (133). When choices are
made by differentiation on a regular band,
use the same increasing parameter for the
two orders. Thus coincident choices are
compatible for the construction of §96.

**Claim.** On each open time interval with
$0<x<h$ on which each role occurs somewhere,
all signs (133) agree. In the application
it suffices to use the choices at ordinary
variation points and on open plateaus,
as detailed next.

### Finding choices on an open interval

Where both anchors are fixed, parametrize
by the sum of variations of the two active
quadratics. Their values determine $x,Z$
by Lipschitz formulas locally. Any strict
variation on a compact inner interval thus
supplies a differentiability point with
nonzero derivative, using the common
parameter. Also, when one role's anchor
is fixed and its order varies, such points
exist even if the other role changes anchor.
Indeed if no variation occurs on any open
interval off the other switch height,
the first order is constant on every such
excursion. An excursion with both ends at
that height is impossible, as it would
repeat a point on one level. Thus variation
must occur on an interval of fixed height,
where $Z$ itself up to sign is a parameter.
This is the variation observation at (73).

In particular, on an interval containing
no available inner choice, $T$ is constant
on each component off $x=q$. Wherever such
a plateau is present, its active anchor
has to leave along a pure transverse ray
if no choice is available. Otherwise the
departure would have both displacements
nonzero arbitrarily close. Indeed if it
stays on the union of two perpendicular
lines it is injective there, and the
outgoing side cannot continue on the old
line. All these facts have outer versions.

### Bridging a missing role

Take an open interval without inner choices.
Its entire closure inside the time domain
is embedded in $(x,Z)$. In fact no component
off $x=q$ can return to $q$, by the level
argument. The part at $q$, if present, is
one interval traversed injectively. On either
side lies at most one arc of
$$
       Z^2=\text{constant}+
               \max\{(x-E)^2,(x-A)^2\},
$$
using the active expression on that side.
The arc is injective including its ends.
Two such arcs on different sides of the
height cannot meet again. Two on the same
side are disjoint if the two joining widths
are different, and otherwise would repeat
a subarc of a single level, impossible.
This proves the assertion. The outer version
uses the minimum of $(x-P)^2,(x-D)^2$ at
the two sides of $p$.

Each compact subinterval of this closure
extends to a slightly larger embedded
interval whenever inside the time domain.
This follows by compactness and local
injectivity at its ends. For two outer
choices, if there is an inner choice
between them, compare signs locally across
the closures of all choice sets as follows.
Let $F_i,F_o$ denote the relative closed
supports of inner and outer choices.
On their intersection all nearby choices
have a common sign by §96 in an embedded
window. On any component of the complement
of $F_i$ all outer choices have the same
sign. Indeed approach a boundary of that
component in $F_i$, possible since $F_i$
is nonempty. By the extension just proved
one can put any two fixed outer choices in
one embedded window with an inner choice
arbitrarily near that boundary. The same
argument includes fixed outer choices at
either boundary. The roles can be exchanged.

For precision, if $F_i\cup F_o$ fills the
interval this gives a locally constant
single sign there: at common points use
the common sign and elsewhere use the
component rule. If a complementary interval
remains, both roles are missing there and
it lies at $x=p=q$. Its closure is an
embedded segment. At its two ends all
choices sufficiently close on either
side agree if both roles occur in that
neighborhood, by the extended embedded
window. If just one occurs the component
rule for the missing role gives agreement
again. Extremal complementary intervals
use only their one boundary. Filling them
in gives a locally constant sign throughout.
This proves the claim.

### Reading the orders

For example suppose $\chi=+$ and the
departures at $P,A$ are upward. With
$\delta_E,\delta_D$ signs attained arbitrarily
near the other departures, the weak orders
are
$$
 \begin{array}{c|cc}
          &\text{left of switch}&\text{right of switch}\\ \hline
      S   & - & \delta_D\\
      T   & - & \delta_E
 \end{array} .                                                  \tag{134}
$$
Here the switches are $p$ for $S$ and $q$
for $T$. A plus denotes nondecrease, a
minus nonincrease. This follows from (133)
and the variation observation. If both
signs are available at an end, the
corresponding order is constant. All
orders reverse for $\chi=-$.

## 99. Two tests with the outer endpoints

Use an outer supporting pair $P,D$ at a
center $p$, translating $p$ to zero. Thus
$P=(-R,0)$ and $D=(R,0)$ with $R=a+p$.
The horizontal traversal at $D$ runs to its
left. The other side at $P$ is
$(-R-w,y)$ with $y>0$ immediately.

### When the inner level crosses the outer center

Suppose $w=0$ on an initial interval. If the
matched passage contains an arc
$$
     (v,\pm Z_v),\qquad Z_v^2=Z_0^2+2Lv+v^2,\qquad
     |L|<R,\quad Z_0>0                                        \tag{135}
$$
on **both** sides of $v=0$, then the departure
at $D$ must have nonnegative ordinate near
the start. This applies to a constant inner
level crossing $p\ne q$: one has $L=p-A$
or $p-E$, respectively, with the strict
bound as stated.

Indeed pin $D=(R+z,u)$ for any sufficiently
early $u<0$. Use the genuine vertical at $P$,
with variable ordinate $y$, and the matched
arcs at $B=(v,Z_v),C=(z-v,-Z_{z-v})$.
After eliminating the two midpoint equations,
one remaining equation is
$$
          (R-L)(2v-z)+u(Z_v+Z_{z-v})=0 .
$$
It has one simple zero near zero, and there
$$
                 y=Z_v-Z_{z-v}-u
                         =-\frac{R+L}{R-L}u>0 .
$$
Thus for each fixed pin we have odd degree
in the other three slots, with the vertical
output in a genuine punctured interval. All
other slots stay strictly off this vertical.
By M §3 the pin is locally on a line. Each
component of $u<0$ follows one line and cannot
have both ends on the horizontal. So arbitrarily
early violations give an initial straight germ.
The oblique option tends to vertical in M,
since the line of the two reflected slots tends
to vertical as the pins approach the base.
The germ is therefore vertical.

Use now $z=0$. The root $v$ varies over an
interval by the equation, and the other
abscissa is $-v$. Choose $v$ for which both
matched positions are in genuine open subarcs
of their respective graphs. Such subarcs are
open dense by the free graph intervals of W
and C, using an inner portion of each. With
the same pin, the simple root gives odd degree
using three genuine passages, impossible.

### An increasing straight continuation at the double change

Suppose $p=q$ and write $r=a-p>0$. Suppose
a matched motion arrives from $x=p-t$, $t>0$,
with width $Z_t$ tending to $Z_0>0$. Here $t$
denotes displacement, without requiring it to
parametrize the arrival. Immediately afterwards
the pair extends at $x=p$ along a nontrivial
interval of **increasing** widths. Assume on
the approach
$$
                    Z_t^2\ge Z_0^2+2rt+t^2 .                  \tag{136}
$$
Assume further that if equality holds
throughout some final interval then $w\le0$
near the start at $P$. Then this configuration
is impossible.

In fact, if $w>0$ occurs arbitrarily early,
use the matched departure $(a+w,y)$ at $A$
in the original coordinates. Reflect the
horizontal coordinate about $p$. The motion
then has positive displacements $t$, and the
pin at $A$ has coordinates $(-r-w,y)$.
At the opposite abscissa $r$ there is a
rightward ray, from $E$. The vertical
continuation at the lower reflected point
goes to larger widths. Thus the
simultaneous turn test[†](#ref-simultaneous-turns)
with $\sigma=+$ gives the opposite of (136).
This contradicts the extra hypothesis.
Here as in the application the matched
departure at $A$ is assumed.

Consequently $w\le0$ for sufficiently early
pins $P=(-R-w,y)$. Use the lower reflected
arrival and the upper straight continuation.
The contacts after midpoint and the residual
are
$$
 \begin{gathered}
 B=(-t,-Z_t),\quad C=(0,Z_t+y),\quad D=(R+w-t,0),\\
          -t(2R+2w-t)+y(2Z_t+y)=0 .                            \tag{137}
 \end{gathered}
$$
On the arrival the residual is positive at
zero displacement, negative at a fixed very
short positive displacement for all sufficiently
early pins. All roots approach the contact,
and the two outputs are inside punctured
genuine rays by (136) and $w\le0$. Thus each
fixed pin has odd degree with slack in the
other three slots. Apply M §3 with genuine
horizontal $D$ to conclude that the pin is
locally on a line. It has an initial straight
germ since $y>0$ immediately. The oblique
option tends to horizontal, so the germ must
be vertical.

Now use genuine $P,C,D$ on a compact inner
interval of these pins and W for $B$. All
tests have strict boundary margins uniformly
by shortening that inner interval. Every
pin has a root in the first limit at each
sufficiently late fixed stage, by the same
degree. More explicitly one may choose a
genuine point for each pin and interpolate
the other two genuine rays by projection
as in M §2. The only eligible gate is $B$,
with finitely many choices of its position
at a fixed stage. But each such position
determines at most one $y>0$ by (137) with
$w=0$. This is impossible. $\square$

## 100. Weighted extrema

Use the hypotheses and proof of §95 but
take $J_e$ instead of $Z$, with any fixed
real $e$. Require common weak sign of
$$
                    (e-b)d,\qquad (c-e)w                     \tag{138}
$$
on active support departures, with strict
signs at their final times. Here we have
again used (55), viewing $x$ as height
after exchange of coordinates. Take $e$
different from each active endpoint.
At a root on (129) for this scalar we have
$\Delta J_e=0$, where $\Delta$ denotes
the value at $t$ minus that at $s$. On
$E_2=E_3=0$ this gives
$$
             E_1=-2\,\frac{(e-b)d+(c-e)w}{c-b} .
$$
Thus both contributions vanish, so $d=w=0$
using short tails, and again $s=t$. Perturb
$E_1$ in its weak sign to see that the
degree is zero. This proves the entire rule
of §95 with $J_e$ in place of $Z$.
In particular it still works when the
support gap closes at $0$ or $h$ while
the actual half-length is positive.

Assume these zero sections are unavailable,
as for §95. Then on any open interval where
the hypotheses hold locally, $J_e$ must be
strictly monotone. Indeed it is locally
strictly monotone, hence has one direction
of strict monotonicity throughout. This
holds up to the ends by continuity.

Here are two uses with the notation of §98.
Suppose the signs at $P,A$ are both upward.

* If the signs at $E,D$ are respectively
  downward and upward, every $e\in(P,E)$
  works on the full motion. Also every
  $e>D$ works where $x>p$, since only
  $A,E,D$ can be active there.
* If the signs at $E,D$ are respectively
  upward and downward, every $e<P$ works
  where $x>q$, since only $P,E,D$ can
  be active there.

### One oscillating departure

It suffices here and in §95 that all but
one of the indicated signs be weak throughout
a sufficiently short departure. For the
remaining one choose the strict sign at
the tail end only. Indeed choose this tail
last and so short that its entire transverse
range times its maximum absolute coefficient
in (138) is smaller than each of the strict
end contributions of the other tails.
Homotope its transverse coordinate to a
linear ramp of the chosen sign keeping
its final value and longitudinal coordinates.
On its own terminal face the contributions
cannot cancel by their coherent signs.
On any other terminal face they cannot
cancel by the strict magnitude margin,
and the two reflected time faces stay
clear by compactness from the unextended
test. This gives degree zero by the weak
sign proof. Use coefficient one throughout
for the width test of §95. At fixed tail
sizes there may now be extra cut roots,
but as the tails shrink the limiting
section data are the same.

In the first case no component of $x>p$
can have both ends at $p$. Indeed $x$
must be monotone there, as the limit of
$J_e/(2e)+e/2$ for $e\to+\infty$ using
a subsequence with one direction of
monotonicity. Similarly in the second
case no component of $x>q$ can return to
$q$. These tests include arbitrary visits
to $h$.

## 101. Propagation from a lower joint, incoming inner

Work in §79 with $\sigma=+$ and a regular
far end as in §85 with coordinates reversed
as necessary. More precisely take
$\eta=-1,\ R>b$, with the §79 hypotheses
and the nonzero section conditions of
§§79–84. The genuine through is at $P=-a$:
indeed $F_f=F_n-2(R-b)y<0$ by (115), and
(104) implies $\alpha=-1$. Take the §98
setup. Use these hypotheses:

1. The matched horizontal motion continues
   from $x=0$ to a regular center $p$ or
   $q$, or to the upper joint $h$. Include
   the straight change of reflected width
   into the next motion, if specified, at
   that center. Use positive reflected widths
   throughout. Assume the local injectivity
   and orders in §98, including the needed
   fixed orders at the two extremes. At a
   regular endpoint use the actual continued
   motion, so the two departing horizontal
   slots there have a common transverse sign
   as germs. At $h$ assume the
   departures at $E,D$ are matched as well,
   with common weak sign and strict positions
   arbitrarily early.
2. Use the nonzero spliced sections of §98.
   Assume also exclusion of the zero sections
   of §§95,100, including its one oscillating
   tail variation. These are explicit
   hypotheses about which sections are
   available to separate comparisons. No
   general surgery assertion is implicit.

Write $k_1$ for the departing horizontal
half-length at the terminal center. Thus
$k_1=a+p,\ a-q,\ a+p-q$ in the three cases.
Write $b_1$ for the terminal reflected width
before any continuation. Then
$$
                      b_1^2-k_1^2\le b^2-a^2 .                \tag{139}
$$
The inequality is strict for an outer
departure at $p$. Any immediate nonconstant
straight continuation at the terminal center
goes to **smaller** widths, so a regular
neighbor there must be outer.

At a regular departure at $p$ the sign at
$D$ is upward, since its other copy starts
from the very end $P$ of the initial maximal
traversal and therefore uses that same
upward germ. Similarly at $q$ the sign
at $E$ is upward, by $A$. This is an
assertion about the indicated times.

### Coherent departures

When the upward sign is available at both
$D,E$, use (138) for all $E<e<A$. All
four contributions have the same sign.
At most one departure needs the oscillating
variation. Every $J_e$ is strictly decreasing
on the whole interval. Indeed it is strictly
monotone, and near the start at $x>0$
one has by (108)
$$
 J_e-J_e(0)=G_++2(e-A)x<0 .
$$
Consequently $J_A,J_E$ are nonincreasing,
so $T=\min(J_A,J_E)$ is too. The initial
value $S=T=b^2-a^2$ and the terminal
bound $b_1^2-k_1^2\le T$ prove (139),
with strictness at $p$ since $S<T$ there.
A straight width gain is impossible by the
same strict tests.

For terminal $p$ this leaves a downward
departure at $E$, with $D$ upward. Apply
(138) with $P<e<E$ instead. Again $J_e$
strictly decreases throughout. Thus $J_P$
is nonincreasing and it has strict initial
loss since $G_-<0$ at early $x>0$.
At $p$ the terminal quantity is $J_P$.
This proves the assertion, even at $p=q$.

For terminal $q$ the remaining case has
$D$ downward, $E$ upward. By §100 no
excursion to $x>q$ can return, so $x\le q$
throughout. If $q<p$, the end $D$ is never
active, even on the straight continuation.
Use the coherent argument on the other
three ends. This leaves $q\ge p$ and the
upper joint with $D,E$ both downward.

## 102. Interior excursions and the double change in §101

Consider the remaining cases, namely

* terminal $q\ge p$ with $D$ downward,
  $E$ upward and $x\le q$, or
* terminal $h$ with $D,E$ both downward.

Use the signs of §95 on small windows near
$x=0$ and $x=h$. In the first case we never
use $h$. Thus $Z$ is locally strictly monotone
there, including right at contacts and on
any straight continuation. It decreases near
the start by (108). We prove that on every
component in $0<x<h$ entered in decreasing
width from either extreme the two functions
$S,T$ are nonincreasing, and near any exit
at an extreme the width is decreasing as well.

### With choices of both roles

The sign of §98 must be $+$. Otherwise in
a neighborhood of the entering extreme both
orders in (134) are nondecreasing, which
precludes decreasing width. Here and below,
near $0$ the two active anchors are $P,A$
on opposite sides of $x$, and near $h$ they
are $E,D$, also on opposite sides. Weak increase
of both orders forces strict width increase:
for two unequal center positions one of
the distances to the two anchors increases,
and equality at equal center positions would
repeat both orders. The reversed statement
is the same.

In the two cases at hand, (134) now gives
nonincrease for each order away from its
own switch. If $p\ne q$ this gives nonincrease
throughout. Near a switch the other order
is nonincreasing, hence so is the first
on the switch set itself since their
difference depends only on $x$. Paste with
the complementary intervals.

Suppose $p=q$. As above $Z$ strictly decreases
on any interval avoiding this height.
On the switch set itself $J_D$ is locally
monotone by M using the genuine through
traversal at $P$. In a neighborhood where
$J_D$ is nondecreasing there cannot be an
excursion off that height with both ends
there, since its terminal width would be
strictly smaller. Thus any gain across
the switch set requires a nontrivial
interval there of increasing width.
Indeed on each such neighborhood the
switch set is an interval, and on the
remaining neighborhoods its width is
nonincreasing.

Take the entire such straight interval
in the motion, starting at its first time.
Its order is strict by line injectivity.
It has an earlier side since the entry
was at an extreme. In a neighborhood of
the first time $J_D$ is nondecreasing,
so by the preceding observation there is
an immediate approach strictly off the
switch height. An approach from $x>p$
is impossible: there $S=J_D$ would be
constant and $T-S$ would gain strictly
to the switch value, contradicting the
order of $T$. On the approach from $x<p$
we have (136) by the order of $T=J_A$.
In case of equality on a final interval
the center abscissa strictly increases
on that level. If $w>0$ occurs arbitrarily
early at the initial joint, (112) at $A$
would now give $\nu_i=+$, contrary to
(133) with $\chi=+$. So §99 applies to
exclude precisely this gain. This proves
nonincrease through the double change as
well. In particular near an exiting extreme
the reflected width decreases.

### A missing role

There must be outer choices, since a
constant $S$ near the entering extreme
would give increasing width on departure.
Suppose there are no inner choices. Then
$T$ is constant on each component off $q$.
There $x$ varies strictly, and the
corresponding inner anchor has a transverse
straight departure, by §98.

The component of $0<x<h$ cannot return to
its entering extreme. For a return it
would have to meet $q$ and leave to the
same side. There is no excursion off $q$
returning there. Thus the approach and
departure are separated at most by a
straight interval at $q$. If $q\ne p$,
$S$ is monotone across this contact since
$S=T-(T-S)$ and by the assumed order away
from $p$. But on each punctured side $T$
is constant and $T-S$ has strictly nonzero
slope in $x$ near $q$, producing opposite
strict orders for $S$. If $q=p$ use $J_D$
instead, locally monotone by M. Near the
approach and departure its slope in $x$
is $2(D-A)$ or $2(D-E)$ since $T$ is
constant. These are strictly positive.
A nontrivial straight interval between
the two sides has strictly monotone $J_D$
and cannot change that direction locally.
This too is impossible.

If the component reaches both extremes,
the inner level on each side of $q$ is
constant. All four departures are vertical:
$A,E$ by the missing choices, $P,D$ by the
matches at the two joints. For $p\ne q$
the passage across $p$ is therefore exactly
(135), contradicting the downward departure
at $D$. The same exclusion applies from
$0$ to terminal $q>p$, since we need only
$P$ vertical and a downward departure at
$D$. This proof uses (135) in the geometric
order of its abscissas, regardless of the
time orientation of the motion.

For passage between the extremes when $p=q$
any interval of changing widths at $p$
is impossible by the second test of §99.
Use the test as stated for an increase in
the direction from $0$ to $h$. For a decrease
reverse the motion and use coordinates
$(h-x,-y)$ in the original plane. This
exchanges $P,D$ and $A,E$ and restores
the required signs, with the new $P$ vertical
as before. In both tests (136) is equality.
If there is no intervening straight interval,
the two inner levels have the same constant
and the widths at $p\pm t$ are equal, say
$Z_t$, for all small $t>0$. In coordinates
centered at $p$ use
$$
 (-R,u),\ (R,-u),\qquad
 (-t,-Z_t),\ (t,Z_t),\qquad u=Rt/Z_t ,
$$
with $R=a+p$. These are opposite pairs
of a rhombus. Hold the lower reflected
point and use the two verticals and the
upper graph. The first midpoint equation
fixes the upper abscissa and the other
two equations are independent in the
two vertical ordinates. Choose $t$ with
a genuine graph traversal at the upper
point, as for (135). This gives the
forbidden odd degree.

There remains the component from $0$ to
terminal $q=p$. Its approach from $x<q$
has constant $T$ up to the first attainment.
It cannot leave $q$ and return. The straight
interval at $q$, if present, must decrease
by §99 since $P$ is vertical. Before the
first attainment $S$ decreases since $T$
is constant and $T-S$ increases with $x$.
This is again the desired pair of orders.

### Pasting

Thus every excursion entered with decreasing
width has the asserted orders, continuing
with decreasing width at every extreme
contact at its end. To cover arbitrarily
many returns, on the closed set of extreme
times the local direction of width is
locally constant by §95. If an increasing
one occurred there would be a first one,
separated from the preceding decreasing
contacts. The intervening gap contradicts
the result just proved. On that closed
set both controls are locally nonincreasing
since the extreme is locally fixed there.
Pasting with the complementary intervals
gives nonincrease everywhere, by continuity.
For clarity this last argument is local:
on a neighborhood with one extreme value
and decreasing $Z$, compare the first and
last extreme times between any two times
and use the gap orders on the two sides.
The straight terminal extension, when
specified, is included in the comparison.
Thus (139) and the direction of the next
change follow as claimed. $\square$

## 103. The outer order at the double change

In the setting of §101 use instead the outer
hypotheses of §§85–88, with $\sigma=-$.
Thus we have a genuine overrun at $P$ or $A$,
$y>0$, (108), and the order up to first
attainment in (117). For $p\ne q$ take the
no-peak assumption of §88. Keep the other
passage and section hypotheses of §101,
including the matched germs at either
joint used. We claim
$$
                      b_1^2-k_1^2\ge b^2-a^2,                  \tag{140}
$$
strict at an inner center. A straight
continuation must go to **larger** widths.

For $p\ne q$ use (121) including any such
continuation: $S$ is nondecreasing, and the
desired terminal quantity is at least $S$,
strictly above it at an inner center.

Suppose $p=q$. If both $D,E$ admit upward
departures, the width increases strictly
by §95 and (108). At $p$ the first value
of $S$ is at least the initial value by
(117), so this also holds at any later
visit to $p$. At $h$ the horizontal
half-length is again $a$. This proves
all assertions in this case. For terminal
$p$ with $D$ upward, $E$ downward use every
$P<e<E$ in (138). Each $J_e$ increases
strictly by (108) since $e>P$. Hence $J_P$
is nondecreasing, which suffices as in
§101.

### Terminal inner with opposite unused end

Suppose the departure at $q$ is inner with
$D$ downward. Now $E$ is upward, and
$x\le p=q$ by §100. On intervals in $x<p$
the width is strictly monotone by §95,
with the order of increase at the start.
There every $J_e$, $P<e<A$, is strictly
monotone as well, and they have the same
order, since equality at two times for any
intermediate $e$ is excluded.

If the genuine overrun is at $A$, use M
at $E$ near $p$. Then $J_E$ is locally
monotone there, and constant on no open
interval. Indeed it is strictly monotone
off $p$ and on any interval at $p$.
Consequently $J_E$ is strictly monotone
throughout, and increases by (108).
On $x<p$ the same holds for all the
preceding $e$ and hence weakly at $e=A$.
On $x=p$ the order of $J_A$ agrees with
that of $J_E$. Thus $J_A$ is nondecreasing
by pasting. At $q=p$, $T=J_A=J_E$.
The increase is strict overall since
$G_+>0$ at early $x>0$ by (108).
The continuation must have increasing width.

If the genuine overrun is at $P$ use M at
$D$ near $p$. The width increases strictly
throughout. Indeed consider the last time
up to which it has increased strictly.
Unless terminal it must be at $p$, by
the strict local order off that height.
Near that time $J_D$ must be nondecreasing:
it has strictly gained to that time by
$x\le p<D$ and the prior width increase.
Thus all nearby later widths are strictly
larger, since $D-x\ge D-p$, with equality
of the position excluded by local injectivity.
The same comparison applies from every
nearby $p$ contact. On each intervening
gap the width has a strict order and must
therefore increase. This extends the order,
a contradiction. Strict increase suffices
at $q$, where the supported half-length
$a-q$ is smaller than $a$.

### A plateau test for the other sign

It remains to take terminal $h$ with
both departures at $E,D$ downward.
Use centered coordinates at $p$,
$R=a+p,\ r=a-p$. The departing pair there
from $E,D$ is written
$$
               (-r-z,-u),\qquad(R+z,-u)
$$
with $u\ge0$ and $u>0$ arbitrarily early.
The names of the two ends distinguish
this pair from the initial pair of §99.

Suppose the match has a straight interval
at $x=p$ reaching a width $Z_0>0$ from
**smaller** widths, in either time orientation.
Suppose that on the other side of this
contact with width $Z_0$ it is on the
right-hand level, for $t=x-p>0$ small,
$$
                  Z_t^2=Z_0^2-2Rt+t^2 .                       \tag{141}
$$
If the departing pair is vertical, this is
impossible. Indeed fix the lower right
position $(t,-Z_t)$ and use
$$
        (-r,-u),\qquad (r+t,0),\qquad (0,Z_t-u),
        \qquad u(2Z_t-u)=t(2r+t).
$$
The small positive solution puts the last
point on the interior of the given straight
interval. The three outputs are interior
to punctured genuine rays. Midpoint
eliminates the last two positions and the
remaining equation has nonzero derivative,
the desired contradiction. By reflecting
both coordinates we also exclude (141)
on the left with the vertical initial
pair from $P,A$.

We need a version when $z\le0$ near
the start but the pair is not yet known
vertical. If $z<0$ arbitrarily early then
$u>0$ at these times: the other possibility
would repeat a point interior to the
horizontal before $D$, contrary to S.
Use $(R+z,-u)$ as pin, with other positions
$$
       (-R+t-z,0),\qquad (t,Z_t),\qquad (0,-Z_t-u).
$$
The residual is
$$
        t(2R+2z-t)-u(2Z_t+u)=0 .
$$
It has a simple root at small positive $t$,
and there
$$
                (Z_t+u)^2=Z_0^2+2zt<Z_0^2 .
$$
Thus both straight outputs are strictly
interior in genuine rays. The degree and
M §3 at the genuine horizontal give local
straightness of the pin on each component
of $z<0$. Such a component cannot have
both ends on $z=0$. Arbitrarily early
violations therefore give a strictly oblique
initial germ, impossible since the oblique
option tends to horizontal. Thus $z=0$
initially and the first version applies.

## 104. Finishing the outer order

Take the last case of §103, terminal $h$
with downward departures there and $p=q$.
Use the extreme-time argument of §102 in
the direction of **increase**, starting with
(108). We give details of the open components
in $0<x<h$ entered with increasing width.

With both roles available, §98 gives
$\chi=-$ by the order near the entering
extreme, so $S,T$ are nondecreasing separately
off $p$. On such intervals the width increases
strictly. For an increase through the
switch set we need to exclude a nontrivial
interval of decreasing width at $p$.
Indeed use the local monotonicity of $J_L$
by M, with $L=E$ if the genuine overrun
is at $A$, $L=D$ if at $P$. In a neighborhood
where $J_L$ is nonincreasing there is no
excursion off $p$ returning there, by the
opposite strict order of width on that
excursion. In a neighborhood where $J_L$
is nondecreasing, this suffices already on
the switch set.

Such a decreasing interval, taken maximal,
thus has an immediate preceding approach
off $p$, as in §102. From $x<p$ the increase
of $S=J_P$ gives strict gain of $J_L$
to the switch since $L>P$, a contradiction.
From $x>p$ we have either $J_L=T$ for
$L=E$ or $J_L=S$ for $L=D$. Since it must
be nonincreasing locally, that order must
be constant on the approach. $T$ cannot
be constant since $T-S$ strictly gains
to the switch. Thus $S$ is constant, giving
(141). In these coordinates $x$ decreases
on the level as it approaches $p$. The
tilted test at $D$ requires $\nu_o=+$
because $\chi=-$ and the departure is
downward. This gives $z\le0$ near the
start. Indeed $z>0$ forces $u>0$, since
otherwise $E$ would enter its own preceding
horizontal, contrary to S. Such a tilt
would have $\nu_o=-$ by (112). Hence the
last test of §103 applies to (141) at the
larger width, excluding the decrease.
This proves the nondecreasing orders
throughout the component.

Inner choices must be present since a
constant $T$ departing either extreme
would give decreasing width. In the
absence of outer choices $S$ is constant
on each side off $p$, and the active outer
departure is vertical. Thus on any side
actually visited its paired departure
from the same joint is vertical too.
As in §102 there is no excursion off $p$
returning there. A return to the entering
extreme must meet $p$, since otherwise
the motion repeats a position on a level.
For either a return or a passage to the
opposite extreme, if there is an intervening
straight interval at $p$, apply the vertical
case of (141) on the side adjoining its
larger width. If there is no intervening
interval, a return to the entering extreme
repeats an arc, and a passage between
extremes has equal widths at $p\pm t$.
The four contacts at the end of §102,
using these equal widths, give the same
contradiction. Thus there is no missing
role in this case.

Pasting as in §102, now using the increasing
local width order at all extreme contacts,
proves the remaining assertion of §103.
$\square$

In particular for an incoming regular neighbor
and outgoing regular neighbor covered by
§§101–104, the latter has the opposite type
(inner or outer) from the former. The quantity
$L$ at the end of (75) moves weakly in the
same direction along the intervening motion.
These conclusions still require the stated
orders and the availability of the sections.
They do not identify an arbitrary face sign
with a sign assigned to a whole switch class.

## 105. Spurious roots of a spliced section

The next statements concern one section
of §96 and its cyclic copies. Use maximal
vertical traversals with separated ordinate
ranges $I<J$. Choose each tilted plateau
time $t_j$ in an open portion where both
matched conic arcs are free in $K$ with
unique visits and the other vertical
position is pure. This is possible by W
and C Theorem 5 since $Y$ varies strictly
on a plateau. Keep the short tails fixed
during the exterior-root construction
of Steps after (39).

At a cut root on $f$ with a slot in a
tail, say $B=(d,e+r)$, the other supporting
slot is strictly interior, $t=t_j$ for the
chosen bound, and $J_{e+r}(s)=J_{e+r}(t_j)$
by (56). These localizations hold uniformly
for sufficiently short tails as in §96.
There are two possibilities.

1. A **vertical return**, $s=t=t_j,d=0$,
   possibly $r=0$.
2. A **horizontal hit** on a tilted plateau,
   $r=0,d\ne0$. The reflected positions are
   on the indicated pure arcs and $s$ is
   determined by $X(s)=X(t_j)-d$.

Indeed at a derivative choice the first
case is required by the strict divided
difference with $t_j$ fixed. On a plateau
use $2r(Y(t_j)-Y(s))=0$ and strict change
of $X$. Exchange slots for the other tail.

Recall a consequence of purity on a ray in
$K$. Sufficiently near its vertex every
punctured position is locally pure by C
Theorem 5. Any visit there belongs to a
straight traversal on $f$ covering this
short open ray, by purity and injectivity.
These visits are unique by S. Thus if such
visits approach the vertex on a given
time side, that side starts along the ray.

In particular the horizontal time component
of a horizontal hit inside a tilted tail
is confined strictly inside the prefix and
is disjoint from the vertical. It cannot
continue across the tail end ($r\ne0$) or
onto the preceding vertical traversal. If
it reached the vertical, $K$ would contain
a horizontal ray from $(0,e)$, and the
preceding observation excludes the use of
that ray in arbitrarily short tilted tails.
The same choice of short tails excludes
a horizontal time germ at any return to
$(0,e)$ in that prefix.

### A horizontal hit on a single assignment

Suppose a varying limit on a single
assignment includes a horizontal hit in
its four time projections. The assignment
is the indicated complementary one.
Indeed at least two of the three pure
slots $A,P,C$ move by N §2. Any moving
nonlinear matched slot fixes the indicated
level, and the complementary level splits
by the given vertical position. If the
matched arcs are straight, two moving
diagonals fix the fan, and so do a moving
diagonal and a moving vertical since these
assigned lines meet at the level origin.
In all cases $B$ must be assigned the
horizontal because it is strictly off
the vertical at the given hit.

Consequently $C$ stays in its maximal
vertical traversal and $B$ in the horizontal
component of the short prefix. Throughout
we have
$$
                      0<|d|\ll |c-e| .
$$
So this assignment cannot attach to a
common direction. Its required alignment
is along one of the coordinate axes, also
allowing the two diagonals in the fan.
The direction of $BC$ is none of these.

No degeneration is possible for sufficiently
short tails. The vertical gap excludes
$B=C$, and a fan cannot have $A=P$ alone.
On a nonlinear level the two reflected
slots are in fixed maximal conic time
intervals containing the chosen pure pieces.
If these coincide, $A=P$ requires equal
times, impossible with $B,C$ distinct by
cyclic order. Otherwise any common position
on the same branch is unique by the absence
of overlapping arcs. Thus $d$ would have
one fixed value, twice that abscissa. We
have excluded zero and may avoid any fixed
nonzero value by shortening.

Neither can such an assignment join the
opposite sides of the same section. On
the full conic interval of the $t$ slot
use the side of $t_j$ in the chosen order.
At $t=t_j$ all the positions must be in
the section product for short enough tails.
Indeed $X_s=X(t_j)-d$ in signed coordinates
and
$$
        (Y(t_j)-Y_s)(c-e)=(X(t_j)+X_s)d
$$
by the equation of the common level and
midpoint. The other reflected position
is close to the indicated one and so is
its time by the unique visit. The $C$
time is close by vertical injectivity.
There $\psi=t-t_j$, so the recorded side
extends the two-valued rule continuously
on the exterior link. A distinct cyclic
copy of this cut cannot occur: in the
section windows the reflected abscissas
are bounded away from zero, and the other
vertical heights separated from the prefix
of $B$.

### A horizontal hit on a network

In a link with a bounded number of axes
a horizontal hit is isolated from motion.
In fact an attachment bringing the hit
to the limiting exact-direction marks is
impossible by the preceding argument.
If it is itself a mark the common direction
is strictly tilted, with the direction of
$AP$ close to horizontal. The marked
interpolation is locally constant there.

To see this, in a small neighborhood of the
hit the two pure arcs and the vertical are
fixed. Since $s\ne t$, (56) on these arcs
forces $B$ onto its horizontal, whether
or not in a principal family. For a fixed
direction the centers of these tuples lie
on a single oblique line from $(0,e)$,
with coordinates $(d/2,(c-e)/2)$ relative
to that point and $d/(c-e)$ fixed. This
line is parallel to neither diagonal, by
the strict smallness and nonvanishing of
that ratio. Hence there are finitely many
centers on the limiting axes, and the
four plane positions then have finitely
many choices by the fixed lines and levels.
In the split case use that the common
diagonal direction is away from the two
assigned diagonal lines. Total disconnectedness
over fixed positions excludes any exit by
the connected marked interpolation, by
boundary bumping. Nor can it leave by an
attached assignment, by the first part.
This proves the assertion, also taking
account of any old jumps with vanishing
oscillation in the retained data.

## 106. The extra vertical returns

Continue §105 at a vertical return of the
$B$ tail. This means $s=t=t_j$ and
$b=e+r$ on the vertical, at a time outside
its designated maximal interval. Its own
vertical time component $I'$ may be a point.
It lies strictly inside the tail. It cannot
reach the far end, which is off the line,
or connect along the vertical to the old
traversal by maximality. As tails shorten
all such intervals shrink to the end time.
Their ordinate ranges are on the exterior
side of $I$, allowing equality at $e$,
by S. We state two conclusions.

* In a one-axis comparison on the original
  vertical, the same separator holds at
  $t_j$, now on $I',J$. There is no passage
  from the earlier to the later side of
  **this time**.
* On the perpendicular axis the aligned
  center cannot move from this contact.
  As the tails shrink its limiting comparison
  can vary the horizontal length at that
  same center, but cannot acquire an extra
  terminal assignment moving a positive
  distance. This statement concerns the
  indicated comparison before any further
  changes of axis.

For the first assertion, along the reflected
time graph, whenever $t$ is close to $t_j$
the opposite vertical position is interior
and $v$ in (130) on $I',J$ stays in the
constant part of $\theta$ for this end.
Thus $\psi=t-t_j$ there. In particular
any aligned passage through $t_j$ uses
the exterior side record. No interpolation
can defeat this record. In detail, at any
such contact use §97. For the derivative
choice the derivative stays nonzero at
the shifted anchor $e+r$. Even on a tilted
plateau it is nonzero for $r\ne0$, since
it equals $2rY'$ in the plateau parameter.
If $r=0$ on that plateau, the horizontal
motion of $B$ is still impossible by the
ray observation of §105. This is all
that was used of its time sides in the
alignment proof. The other slot is strictly
interior as before. The proof of the
through-comparison rule now applies to
$t-t_j$ on these maximal components,
also when $I'$ is a point.

The same argument includes an additional
distinguished section witness brought
to the marks on a single assignment.
Any such varying piece is aligned by
§97, with the fixed slot at the origin
of the assigned axes. Both vertical
positions remain in $I',J$ since their
time projections on that assignment are
fixed or vertical. Thus the vertical length
never vanishes, and the orientation at
a mark is fixed even if the horizontal
length goes to zero. The reflected pair
cannot reverse order as shown in §97.
It therefore remains in its indicated
reflection component with its side.
If this piece is an attachment to a
mirror symbol, the aligned axis of that
attachment must be the vertical carrying
$B,C$: those slots use the split pair,
and even in the fan the other two lines
are diagonal.

For the second assertion, use the horizontal
axis through $Y(t_j)$. In the graph matching
the reflected $B,C$ positions the entire
vertical contact interval at this center
has $B$ confined to $I'$ and $C$ in a
short inner subinterval of $J$. It cannot
leave: both positions would have to depart
the vertical simultaneously, by §64.
Consequently the center is fixed and the
vertical length has vanishing oscillation
as the tails shrink.

Here is the terminal issue on this same
horizontal. At a mark with $b\ne e$ the
opposite vertical $C$ is pure for sufficiently
short tails. Indeed on a fixed short inner
interval about $2Y(t_j)-e$ the only possible
exception is that one height by C Theorem 5,
and $c=2Y(t_j)-b$. An attachment to this
horizontal axis has the reflected slots
$B,C$ on a nonlinear level or diagonals.
It cannot use this pure vertical slot,
by the pure-slot argument after (39) of
Steps, also when a projected motion shrinks.

At $b=e$, suppose a sequence of attachments
still moves a definite distance as the
tails shrink. Take a further limiting
assignment by N §2 and diagonal choice.
The $C$ slot cannot move in the limit,
since its time is interior to the vertical
and its assignment would again have to be
nonlinear or diagonal. Hence $B$ must move
a definite distance on its assigned support.
This is impossible at the indicated visits
to $(0,e)$. To see it, the times of those
visits belong to the open departing prefixes
and converge to the endpoint time, so
take them distinct. Their intervals of
motion have lengths bounded below by
uniform continuity on $f$, and are on
one support after extraction by N §2.
This last assertion also follows from
a common nontrivial time interval by
choosing one side of motion. For a split
level use the chosen diagonal. The union
of the intervals is then a time interval
in that support on which $f$ is injective.
This excludes the repeated position.
Thus no additional terminal motion of
positive size survives. A degeneration
reached on the horizontal length interval
itself is of course still allowed.

### Taking shorter tails after separation

In particular take comparisons from such
a spurious face for successively shorter
tails **after** taking the exterior limits
with the sides for each fixed choice.
On the vertical all their aligned marks
are on $I',J$ and in the same reflected
component as the original section.
A member issuing from one side stays on
that time side of $t_j$. This gives the
same weak order in the limit, with $B$
now fixed at the original endpoint.
Indeed the allowed times form a closed
half-interval of the matched graph,
including the cut time. The same holds
through the aligned interpolations by
keeping the reflected times between
the two witnesses. On the perpendicular
axis the preceding paragraph gives only
the fixed-center comparison with the same
limiting vertical times. Such a shrinking
vertical component is retained as an
endpoint restriction, not discarded as
a nonexistent time choice. None of this
requires uniqueness of a visit to the
endpoint itself.

These are one-axis conclusions on the
designated traversals, with their actual
representatives. A later identification
at a grid center must still respect the
two labels if the cut crosses that center.
In particular the rule is not to forget
the fixed-tail sides first and then apply
an unrestricted quotient at the center.

## 107. Extremum cuts on a through-comparison

Here is a version for (129), including
the weighted test of §100. Take the
same specified maximal vertical traversals
as in §105. Use a compact extremal window
where the folded image is embedded.
The end inequalities are those of §95,
or use the plateau convention there.
The
weight in §100 must differ from all
active endpoint ordinates on the window,
as in that test.

Use fixed short tails with the side record
as above. On a one-axis through-comparison
on the specified vertical with these two
traversals, label the limiting exact marks
by the sign of $t-\tau$ on the reflected
graph. At equality take the exterior side
of $\psi$ from (129). Within the extremal
window the matching parameters are $s=t$.
At other zeros of (129) this rule causes
no discontinuity, since both scalar terms
have the same weak sign in a neighborhood
and hence the exterior can approach on
only that side. More explicitly these scalar
terms depend only on the two time variables.
This remains true on the actual contour
when using precisely these functions of
time as last test. The roots on the
specified supports at $s=t=\tau$ are
interior to the product with the short
tails.

**Claim.** The two labels cannot be
joined. This includes a simultaneous
active-end choice and a collapse of the
support gap at $\tau$, provided the two
lengths there are positive.

To prove it take a bridge of N §§1,3
between opposite labels of exterior
marks. Its marked interpolation must
meet $t=\tau$. A varying bridge is on
one attached assignment with split pair
$B,C$ and vertical alignment. Indeed we
are using the one vertical axis, so this
is the attachment rule of G. Thus one
support slot has its horizontal through
the foot $(0,g)$ and the other its
vertical. Both matched slots are on a
common $J_g$ level, using their assigned
lines if split. This description applies
to the actual time projections and to
the interpolated times. The foot ordinate
$g$ is one of the two vertical positions
at $t=\tau$, so $Y(\tau)-g\ne0$.

First suppose the test is width, or a
weight $e\ne g$. On this level near the
cut both $X$ and $J_e$ (when used) are
strictly monotone functions of $Y$:
$$
          X^2=\text{constant}+(Y-g)^2,\qquad
          J_e-J_g=2(e-g)Y+g^2-e^2 .
$$
Each projected matched slot contains
its time at $\tau$ by the interpolation.
Any one-sided motion in either slot puts
the corresponding one-sided matched
interval on this same level, by reflection
even if the opposite slot does not move.
Motion on both sides together is impossible.
Indeed then the whole matched neighborhood
is on that level. The height is injective
there by embeddedness and $X>0$, so the
tested function cannot have an extremum
or be constant.

Consequently every motion in the two
matched slots near the tuple at $\tau$
is on the **same one time side**. This
forces the recorded side there. Indeed on
each moving germ the tested function is
strictly different from its extremal value
off the contact, so $\psi$ has the one
strict sign whenever at least one slot
moves from $\tau$. A point with the other
recorded sign is locally confined to both
matched times fixed. The other two plane
positions are then fixed as well by their
two perpendicular supports and midpoint.
By total disconnectedness over a fixed
tuple and boundary bumping, such a point
cannot occur in this nonconstant bridge.
This argument also handles two differently
labelled witnesses at $t=\tau$ itself.
If an interpolation witness is strictly
off $\tau$, its order determines the
required one side.

In the remaining case $e=g$ the slot at
the foot has an **interior** time on
its vertical traversal, by the restriction
on active endpoints. On the actual assigned
horizontal its entire time projection is
therefore fixed. The whole bridge is
aligned, with the other slot still in
its distinct traversal. Apply the
through-comparison argument of §97 to
$t-\tau$ on the match, with the side at
equality. In this case too the two labels
cannot be joined. $\square$

The identical proof applies on a spurious
vertical time component of §106 whenever
the section can meet only its indicated
prefix and the opposite support interval,
and the weight still differs from any
foot with a non-interior time. For example
one may keep both supports in their
respective short prefixes, or one in
its prefix and the other in its original
traversal. The separated height ranges,
time order of the match, and side of
$t-\tau$ are retained on taking shorter
tails afterwards. Off-diagonal roots
from two simultaneous departures of
opposing transverse contributions in
§100 are not covered by this last
statement.

## 108. Oscillation at an unused endpoint

We give a way to dispense with the one
oscillating tail variation of §100 in
the mixed motion results. We will require
the usual extreme order of Steps at (73)
at the upper extreme: in a neighborhood
of $h$, $S$ is monotone, and any valley
of $T$ below two higher values requires
a nontrivial interval of minimal value.
No condition on a subsequent far regular
anchor is needed.

The only case where that variation of
§100 was used is a terminal regular
departure at $p$ with oscillating unused
$E$, or at $q$ with oscillating unused
$D$. Oscillation means transverse
positions of both signs arbitrarily
near the start. The other endpoint at
the upper joint has an upward germ, as
in §101.

**Claim.** In either case the motion
cannot visit $h$.

Use coordinates with $h$ at the origin.
Let
$$
             E=(-r,0),\qquad D=(r,0),\qquad r>0
$$
for the positions there, with both
supporting rays going left. Near a
contact with the extreme, on either
side with displaced center $-t<0$,
the only possible arcs are
$$
 \begin{array}{lll}
  T \text{ constant}:& (-t,\pm U(t)),&
      U(t)^2=U_0^2-2rt+t^2,\\
  S \text{ constant}:& (-s,\pm V(s)),&
      V(s)^2=V_0^2+2rs+s^2 .
 \end{array}                                                   \tag{142}
$$
Indeed the active endpoints are $E,D$.
If both orders vary, the two robust
choices for the oscillating end give
opposite signs against the same other
choice, contrary to §96. The match is
embedded here by the fixed order of
$S$. Apply this to compact subintervals
of an excursion near the extreme.
Thus on such an excursion one order
is constant, and the displacement varies
strictly. In particular the contact set
near a visit is an interval, possibly a
point. On either side of an entire
component of this set we have one of
(142), since neither end of the motion
under consideration has height $h$.

Two $U$ arcs are impossible since $S$
gains strictly on reaching the contact
and loses strictly on leaving. Two $V$
arcs would give a valley for $T$ with
a single minimum time: $T$ drops and
rises strictly on these arcs, and changes
strictly on any intervening straight
interval. Consequently **both** arcs in
(142) occur, with $V_0\ge U_0$ by the
order of $S$. If strict, the vertical
intervals of widths $[U_0,V_0]$ are
present on the same passages.

At a constant level of the nonoscillating
end, that end must have a vertical
departure. Otherwise (112) gives one
choice against both robust choices of
the oscillating end. At the other level
(112) determines a quadrant restriction.
Denote a departure by longitudinal and
transverse displacements $(z,u)$ at its
own starting point. Then
$$
 \begin{array}{rl}
 E\text{ oscillating}:& zu\ge0
         \text{ near the start at }E,\quad D\text{ vertical up},\\
 D\text{ oscillating}:& zu\le0
         \text{ near the start at }D,\quad E\text{ vertical up}.
 \end{array}                                                   \tag{143}
$$
In fact along $U$ the order of $S$ is
the order of center abscissa, giving
$zu>0$ for a tilted choice at $E$.
Along $V$ the order of $T$ is opposite
to the abscissa order, giving $zu<0$
at $D$. This uses (133) and the upward
sign at the nonoscillating end.

### Pin tests used below

On a short pin interval use W in every
slot except one prescribed straight
output in a punctured genuine traversal.
All other positions stay off that line.
When an ordinary three-variable test of
odd degree persists with strict margins,
the argument of M §3 applies before
letting the stages tend to infinity.
The pin need not be opposite the genuine
slot. What we use is that a spanning
family is either on one principal assignment
moving the genuine slot, or has the line
of the other opposite pair fixed, with
the slot opposite the genuine one on
its reflected line. Here the other pair
means the pair **not containing** the
genuine slot. This is the same proof:
at a fixed stage the genuine slot is
never an eligible gate, and fixing the
gate and direction gives finitely many
choices of that line. On passage to the
second limit the principal case retains
the genuine line as assigned support
even if the motion on it shrinks. Indeed
the supports of the other moving slots
stabilize by N §2 and determine the same
assignment, or that slot itself moves.
No transversality assumption on the pin
is needed.

We detail two applications to (142),
keeping the displacements small enough
that neither oblique graph tangent is
close to a coordinate direction.

* Suppose one contact from each of $U,V$
  is used, at strictly positive displacement,
  one upper and one lower. Or use one such
  graph contact and the opposite contact
  strictly inside the vertical interval
  between the two widths. Suppose the
  horizontal output on the leftward ray
  is genuine, with the opposite end the
  pin. Then an odd test is impossible.
  Indeed a fixed line of the two remaining
  positions is nearly vertical. This
  precludes motion on either graph, and
  precludes vertical motion as well since
  the other abscissa is nonzero in the
  latter test. Two fixed positions and
  the horizontal output then fix the
  whole tuple, since their perpendicular
  bisector is nearly horizontal but
  not horizontal when the pin is off
  the output line. In the principal case
  at least one of the two positions moves.
  A moving vertical adjacent to a horizontal
  is impossible. A moving oblique graph
  fixes its quadratic level and that of
  its opposite, but the two levels meet
  only at abscissa zero if $V_0=U_0$,
  and a vertical position strictly between
  terminal widths belongs to neither.
  In the straight case the assignment
  is a fan: the moving diagonal and the
  horizontal meet at the indicated level
  origin. The same level requirement
  therefore applies to the opposite
  position.
* With the vertical at $D$ genuine, the
  pair on two $U$ arcs cannot give such
  an odd test either. A fixed line is
  excluded as above. A moving $U$ arc
  in a principal assignment requires
  the vertical through $E$, contrary to
  its location at $D$. When $U_0=r$ the
  two $U$ lines meet at $E$. If just one
  were moving, its intersection with
  the vertical at $D$ would give a fan
  whose other diagonal is parallel and
  distinct from the required other $U$
  line. This argument also excludes
  motion on the upper $U$ arc when the
  other slot is on the vertical of
  abscissa zero at or near the opposite
  terminal height $-U_0$, since the
  required other fan diagonal meets that
  vertical at $3r$, not $-r$.

## 109. Excluding (143)

We now use the actual corners and arcs
of (142). In each test the stipulated
solutions are on compact inner pieces
after fixing one sufficiently small pin,
except where an entire two-sided join
is used. A simple zero after two
midpoint eliminations gives the required
odd degree; at joins we check the two
signs. All tests have slack on shortening
the pin interval. The vertical or
horizontal straight output is taken in
a genuine punctured ray by C Theorem 5.

### Oscillation at $D$

Take a pin
$$
                    D=(r+l,-u),\qquad l,u>0
$$
arbitrarily small. Such pins are forced
by (143), since otherwise every sufficiently
early component of negative ordinate
would be vertical, impossible for both
signs by line injectivity.

If $V_0=U_0$, use the lower $V(s)$ and
upper $U(t)$ contacts and the horizontal
output $E=(-r-l-s-t,0)$. The equations
reduce to
$$
                (2r+l)t=ls,\qquad V(s)-U(t)=u .
$$
After substitution the second difference
increases strictly with nonzero derivative
from zero, giving a simple solution. This
is the first exclusion of §108. If $V_0>U_0$,
use the lower $V(s)$ contact and the upper
vertical at width $W$, with $E=(-r-l-s,0)$.
Then
$$
             W^2=V_0^2-2ls,\qquad V(s)-W=u .
$$
Again the difference increases strictly
from zero, and $W$ is strictly inside
the straight interval. This is excluded
in exactly the same test.

### Oscillation at $E$

Now take arbitrarily early pins
$$
                  E=(-r-l,-u),\qquad l,u>0
$$
as forced by (143). We will exclude
these too, or show $l$ locally constant
at **every** such pin. Local constancy
is already impossible: an open component
with $l$ constant cannot return to $l=0$,
or end at $u=0$ since that would repeat
an interior point of the old horizontal
traversal by S.

First suppose
$$
                  0<u<u_V(l)=\frac{2rl}{U_0+U(l)} .
$$
Use $D=(r,v)$ vertically and the upper
$U(t)$ and lower $U(s)$ contacts. The
solution is given by
$$
 t+s=l,\qquad u=\frac{2r(t-s)}{U(t)+U(s)},\qquad
                 v=\frac{l(t-s)}{U(t)+U(s)} .
$$
As $t$ increases from $l/2$ to $l$ with
the indicated $s$, the middle expression
increases from zero to $u_V$ with positive
derivative. This gives the impossible
second test of §108.

Suppose $V_0=U_0$. For larger $u$ take
$D=(r+l-s-t,0)$ on the horizontal, the
lower $V(s)$ and upper $U(t)$ contacts.
Now
$$
               (2r+l)s=lt,\qquad u=V(s)-U(t).
$$
The right hand difference has positive
derivative in $t$. At $s+t=l$ it is
strictly smaller than $u_V(l)$. Indeed
the difference of squares there is
$2rl+s^2-t^2<2rl$, and the sum of the
widths exceeds $U_0+U(l)$. Thus already
at $u=u_V(l)$ the solution has $s+t>l$,
as required for the horizontal output.
This gives the first exclusion of §108.

Suppose $V_0>U_0$. Use the upper $U(t)$
contact and the lower vertical with width
$W$. With $D=(r+l-t,0)$ horizontal the
equations become
$$
                 W^2=U_0^2+2lt,\qquad W-U(t)=u.
$$
The difference increases strictly with
positive derivative. Thus we get the
first exclusion of §108 whenever
$$
           u>u_H(l)=\sqrt{U_0^2+2l^2}-U(l).
$$
In fact $u_H(l)>u_V(l)$ for small $l>0$,
as follows from
$$
 u_H-u_V=\frac{2l^2}{\sqrt{U_0^2+2l^2}+U_0}
                    -\frac{l^2}{U_0+U(l)} .
$$

It remains to treat $u_V(l)\le u\le u_H(l)$.
Use the same two positions but $D=(r,v)$
vertical. Thus $t=l$, and
$$
       2u=W-U(l)+\frac{(2r+l)l}{W+U(l)},\qquad
       2v=U(l)-W+\frac{(2r+l)l}{W+U(l)} .
$$
As $W$ increases from $U_0$ to
$\sqrt{U_0^2+2l^2}$ the first expression
increases strictly with nonzero derivative
from $2u_V$ to $2u_H$; the second decreases
to zero. In the open range use the genuine
vertical at $D$. There cannot be any motion
of the upper $U$ contact in a family
spanning a pin interval, by the final
assertion of §108. Since $t=l$, this
forces $l$ locally constant.

At $u=u_V$ let the lower slot continue
from $U(s)$ to the vertical. Keep $D$
genuine, since $v>0$ at the join. After
the two midpoint equations the residual on
the $s$ side is
$$
              -4r(t-s)+2u(U(t)+U(s)),\qquad t=l-s .
$$
Its derivative in $s$ is positive. On
the vertical it is
$$
        -(2r+l)l+2u(U(l)+W)+U(l)^2-W^2 ,
$$
with negative derivative in $W$. These
give opposite strict signs away from the
join. For all neighboring pin times the
solutions still have $t=l$, since the
strict range $u<u_V(l)$ has been excluded.
Thus the same degree and exclusion of
motion of the upper $U$ position apply.

At $u=u_H$ instead use the corner of $D$
and take the vertical of the lower slot
genuine, since $W>U_0$. Put $D=(r-z,v)$,
where $z,v\ge0,\ zv=0$. Then $t=l+z$,
$W=U(t)+u-v$, and the residual is
$$
              -(2r+l-z)t+(u+v)(2U(t)+u-v).
$$
At the corner it is zero, with strictly
positive derivative into $v>0$ and
strictly negative derivative into $z>0$.
Again the degree is odd, and for neighboring
pin times $t=l$ by the exclusion of
$u>u_H(l)$. Use M §3 with the lower
vertical genuine, all other slots off
its line. The opposite upper position
cannot move: a principal assignment would
require an axis-parallel line, and the
other alternative the reflection of a
vertical across a nearly horizontal line.
Neither is its oblique arc. Thus $l$ is
locally constant at this last kind of pin
as well. This proves the claim of §108.
$\square$

## 110. Omitting the oscillating-tail variation

Assume in §§101–104 only the zero-section
exclusions **with coherent weak signs on
the tails** in §§95,100. Use the extra
extreme order of §108. Then the same
conclusions hold. Indeed suppose an unused
endpoint oscillates in a regular terminal
case. By §§108–109 we have $x<h$
throughout. We give the argument to avoid
using a section with opposing transverse
contributions in its interior.

As in §102, $Z$ has a strict local order
near $x=0$, using just the two upward
departures at $P,A$. Consider the components
of $x>0$ in turn. On each with choices
of both roles use §98. On such a component
an excursion to the far side of the switch
of the oscillating anchor cannot return
to that switch. In fact if both roles
are available, (133) using both signs
gives constancy of the corresponding
order there. Its level makes $x$ a strict
parameter, impossible for a return.

Take first $\sigma=+$, so width decreases
at entry from $x=0$. A component with
both roles has $\chi=+$, prescribing (134),
where each unknown sign may be read as $+$.
Thus width decreases again near any return
to $0$. Outer choices must be present by the
entry order. If inner choices are absent,
$T$ is constant off $q$ and a return to $0$
is impossible by the argument of §102 using
$S$ across $q$, or M at $D$ for $p=q$.
Consequently all the entries have decreasing
width, by compactness as in §102, and $S=T$
on the zero contacts is nonincreasing in
their time order. For the latter observation
when $p\ne q$, on every returning component
with both roles present, it cannot reach
beyond $\min(p,q)$. Indeed on the open
band between $p$ and $q$ the gap $T-S$
and (134) make $x$ nondecreasing, forbidding
downward traversal of that band. On the
lower side both orders are nonincreasing,
with the contact values at $\min(p,q)$
controlled by the other order there.
The double change is treated below.

For $p\ne q$ consider now the final component.

* With both roles and terminal $p$, we have
  $x\le p$. If $p<q$ use the intervening
  band just discussed, and if $p>q$ use
  constancy of $T$ on $x>q$ by oscillation
  at $E$. Thus $S$ is nonincreasing with
  strict initial loss. At $p$ itself $S$
  has the order of $T$, which for $p<q$
  is nonincreasing and for $p>q$ is constant
  in this case. This includes the terminal
  straight continuation, so if specified
  it must decrease.
* With both roles and terminal $q$, likewise
  $x\le q$. For $q<p$ use the intervening
  band, for $q>p$ use constancy of $S$ on
  $x>p$ by oscillation at $D$. Thus $T$
  is nonincreasing, including at $q$
  by the order of $S$.
* If inner choices are absent, $x$ goes
  strictly from $0$ until meeting $q$ or
  its terminal value, on $T$ constant.
  It cannot leave $q$ and return. Terminal
  $p>q$ is impossible since the constant
  inner level on $x>q$ would require a
  purely transverse departure at the
  oscillating $E$. Terminal $p<q$ gives
  strict loss of $S$ to the first $p$
  since $T-S$ strictly increases. There
  cannot be a later return to $p$ after
  reaching $q$ by the same argument
  excluding a reversal of $x$ at $q$ in
  §102. Any straight continuation at $p$
  gives inner choices. For terminal $q>p$
  the constant inner level crosses $p$
  with $A,P$ vertical, contradicting
  (135) and oscillation at $D$. For
  terminal $q<p$ we have constant $T$
  on approach, with $S$ strictly decreasing,
  so a straight continuation can only
  decrease by the fixed order of $S$.

These comparisons give (139). For
$\sigma=-$ with $p\ne q$ the proof via
§88 already uses no oscillating-tail
variation.

Finally let $p=q$ for either $\sigma$.
In a component entered at $0$ in the
initial width order, no excursion beyond
$p$ can return. With both roles use
constancy on the oscillating side; with
one missing role use that constant level
on $x>p$. All components here end at
$0$ or $p$. Thus $x\le p$.

For $\sigma=+$ and both roles, (134)
and the double-change proof of §102 apply
literally. The use of (136) has only the
two **initial** tilted choices, not the
unknown sign. If there are no inner choices
the sole possibility is first passage to
$p$ with $T$ constant, treated at the end
of §102 by (136) with $w=0$. With
$\sigma=-$ and both roles, $\chi=-$ forces
nondecrease of both orders on $x<p$.
M at $D$ or $E$ using the genuine overrun
excludes a decreasing straight segment
at $p$ as in §104: the only possible
approach is from $x<p$, where the tested
$J_L$ gains strictly to the contact.
If a role is missing it is the outer
one by the initial increase of width.
Then $S$ is constant up to the first
$p$, with $x$ strictly increasing.
This first contact cannot be followed
by a return to $x<p$. Indeed on either
side the same $J_L$ has the strict order
of $x$ since $L>P$, incompatible with
its local monotonicity across that
contact or a straight interval there.
Thus any continuation on the straight
must increase. These arguments also
propagate the direction at every return
to $0$ and give the same global orders
by pasting, as in §102. This proves
(139) and (140) with the claimed strictness.
$\square$

## 111. No extremum section at an extreme

The sections of §95 at the **simultaneous**
ends $0,h$ can be dispensed with under the
usual order assumptions, using only the
regular sections of §96. In particular there
is no need to assign signs to their extra
faces.

Near one such time assume $S$ is monotone
and that a valley of $T$ between strictly
higher values requires a nontrivial interval
of minimal value. Assume that the two active
ends there have one common available transverse
sign, and use the nonzero conditions of §96
on nearby intervals strictly off the extreme.
Then the reflected width is locally strictly
monotone. Here both supporting intervals are
nontrivial and separated as in §98. At an end
time this means a one-sided neighborhood of
strict order.

Use $0$ as the extreme, reversing the axial
coordinate at $h$. Thus close to it
$$
         S=Z^2-(a+x)^2,\quad T=S+4ax,\quad x\ge0.
$$
The reflected graph is embedded by the
order of $S$ and injectivity on one level.
Orient time with $S$ nonincreasing. On each
open time gap where $x>0$ in the neighborhood
the two controls are separately monotone.
If both vary they have the same order by
§96: use the common transverse sign and
the differentiability choices of §98.
Consequently $T$ is nonincreasing on every
gap with nonconstant $S$.

A gap with constant $S$ has strictly monotone
$x$. If it approaches zero then $T$ strictly
decreases. It cannot leave zero at an interior
time $\tau$. Indeed $T$ then increases strictly
from $\tau$, while
$$
           T(s)\ge S(s)\ge S(\tau)=T(\tau)
                      \quad (s<\tau)
$$
nearby, with equality impossible by
embeddedness. This gives a strict valley
without a minimum interval. Thus at an
interior contact with zero, $S,T$ are both
nonincreasing throughout a neighborhood.
For the pasting use $T=S$ on the zero set
and compare across gaps using their ends.
A gap cut short at either end of the test
neighborhood has its other end in the zero
set. For a one-sided contact at the very start
of the domain one additional case is possible:
a gap with constant $S$ leaving immediately.
Then $Z$ strictly increases near that end.
The opposite one-sided case needs no change.

Weak decrease of both controls implies
strict decrease of $Z$ here. Indeed in going
between two unequal abscissas one distance
to the active anchors strictly decreases,
and at equal abscissas use embeddedness.
This proves the claim. The same proof gives
a strict common order to every $J_e$ with
$-a<e<a$, by affine interpolation of the
two controls up to a constant.

At the starting joint of §§101 and 103 the
order of the width is therefore given by
(108), and the same signed width is locally
strict at every returning extreme with
coherent active ends. This removes the
appeal to §95 at those contacts, including
their use for pasting in §§102,104,110.
The valley condition is needed only where
a gap of constant $S$ can leave a contact
with $S$ nonincreasing.

## 112. Sparse reflected arcs at the first inner joint

We strengthen §91 for an **outward** analytic
germ. Use §§79,89 with $\sigma=+,\eta=-$,
$R>b$, as there. Suppose the departing matched
pair is
$$
                   (\pm(a+F(u)),u),\qquad
     F(0)=0,\quad F'(0)=c>0 ,
$$
on lines or smooth rectangular hyperbolas.
For a nonlinear germ suppose the support at
$A$ does not contain $P=(-a,0)$. This holds
for the first level of (126) at the inner
change, since the other intercept is $E$.
Then even **open arcs approaching $A$**
on the horizontal reflection of its assigned
support imply that both germs are straight
and $c=1/\sqrt3$.

Indeed the downward option is excluded by
§89, so use open arcs with positions
$(a+F(-u),u)$ for $u>0$. We have $ac\le b<R$
by (115). Also $c\le1/\sqrt3$ by the
same-height translation of §89, using one
sparse contact as pin.

### The far comparison

This test works for every pin $Q=(a+g,u)$,
$u>0$ small with $g/u$ sufficiently close
to $-c$. Use the positions
$$
   P_v=(-a-F(v),v),\qquad D=(x,-R-z),\qquad
   C=(0,R+z+u+v).
$$
Here $D$ goes on its fixed short departure
from $(0,-R)$ to a point with $x<0$,
and $C$ is on the given vertical interior.
Writing the midpoint and perpendicularity
equations after the ordinate elimination gives
$$
 \begin{split}
               x&=g-F(v),\\
 0&=(F(v)-g)(2a+g+F(v))+(u-v)(2R+u+v+2z).
 \end{split}                                                   \tag{144}
$$
The latter equation uses the first, a
triangular change. On $v=\epsilon u$ and
$v=M u$ it has opposite strict signs for
small $\epsilon>0$ and large fixed $M$.
In fact the leading expression divided by
$2u$ at $g=-cu$ and $z=0$ is
$ac(1+v/u)+R(1-v/u)$. The first equation
has opposite strict signs at the ends
of $D$, since $g-F(v)<0$. Shorten the
$D$ window for the second sign calculation,
then choose the upper bound on $u$.
The resulting degree is odd on each compact
inner pin range, uniformly for the indicated
cone after slightly narrowing it. We use
the fourth variable to span any short
genuine pin passage whose limiting image
is there, as in §108. The varying endpoints
$\epsilon u,M u$ merely rescale the $v$
interval. For backtracking in a straight
genuine traversal one can use fixed lower
and upper bounds below and above these
values for the whole compact pin range,
still small and positive. The same signs
hold at those bounds.

### A nonlinear germ

On one sparse open arc take a genuine pin
passage contained in that arc with distinct
limiting endpoints. Use W at the three other
positions. No limiting principal part can
move the pin: its nonlinear support would
also have to contain $P_v$, whereas a
neighborhood of $P$ misses this support.
This uses N §2 for the moving supports.
For the pin its genuine arc already fixes
the support.

Use two meshes as in §92, sending the stage
of $P_v$ to infinity first. A limiting
network must have its exact-direction
centers spanning the pin range in the
interpolated continua, since no single
limiting assignment can move the pin.
More explicitly, if an end of the spanning
family had a limiting pin value a positive
distance from the exact-direction set,
N §3 would give a limiting assignment
moving it back to that set. Fix an inner
pin interval. At the intermediate limit
for all sufficiently late outer meshes
the interpolated continua span this
interval, with $P_v$ already on the
indicated germ.

The common angle $\phi$ is uniformly small
by the sizes of the two positions. It
determines $v$ uniquely on this interval by
$$
          u-v=(2a+F(-u)+F(v))\tan\phi .
$$
Hence the center derivative in $u$ is
uniformly near $(-c,1)$, also in the
rotated frame. Neither component vanishes.
The resulting centers cannot lie on countably
many lines of the two directions, contrary
to N §5. Thus the nonlinear case is impossible.

### A straight germ

Use $P_v$ on its punctured genuine traversal,
now with $F(v)=cv$. Any genuine pin passage
in a compact subcone of (144) has limiting
image on **one line**. To verify this use the
degree with the pin parameter, all its
positions and those of $P_v$ nongated. A
varying principal part uses the prescribed
line of $P_v$. No such part can attach to
the common angle: its lines at attachment
must make multiples of $\pi/4$ with that
direction, whereas $(-c,1)$ avoids all
these directions for sufficiently small
tilts. This includes limiting attachments
by the moving-slot requirement of G, as
in M §3. Thus there is one assignment or
a fixed direction throughout. In the
former case the opposite pin support is
a line. In the latter case the line of
$C,D$ is fixed too, since a gate must be
in one of those two slots. The pin is
on the reflection of the line of $P_v$
in that line. This proves the assertion,
including after taking the stages to
infinity.

Take pure points on the sparse straight
arcs approaching $A$, possible by C
Theorem 5. Fix one such point. Follow
the genuine curves from positions tending
to it up to the first exit from a closed
truncated cone of the comparison, taking
the point interior, with height range
$[\delta,u_0]$ containing it. This is
possible since the curves leave the
comparison neighborhood. Every resulting
trace is on a single line by the preceding
paragraph. This is the sparse line itself,
since a short neighborhood of the starting
position in $K$ is pure on that line.
Consequently the whole segment between
the point and either height $\delta$ or
height $u_0$ on that line belongs to $K$.
Let $\delta$ decrease to zero, with $u_0$
fixed, and then take the pure points
approaching $A$. Closedness now gives
the entire initial ray. Apply §89 to
obtain $c=1/\sqrt3$. $\square$

## 113. An additional germ tangent to the vertical

Keep the inner joint setting of §112 and
assume local strict width decrease on the
other departure $(x,\pm(b+d))$ from the
joint, as in §111 and (108). Suppose
$F'(0)=0$ and the germ at $A$ is nonlinear
as in §112, with
$$
                F(-u)>F(u) \quad (u>0\text{ small}).
$$
Suppose also that the principal directions
of the support are not the coordinate
directions. Then the sparse reflected arcs
of §112 cannot occur. This covers (126)
with $P=m+\theta=0$, $\theta>0$ in the
slope notation. Indeed there
$$
           F(u)=\frac{u^2}{2r}-\frac{\theta u^3}{2r^2}
                         +O(u^4).
$$
There is no downward open arc arbitrarily
close, by the pin comparison at the start
of §89. That argument forces a short genuine
graph subarc of the pin into a line,
impossible here.

For the upward arc write $G=F(-u)$ and
pin at $(a+G,u)$. Write the other matched
passage at the joint as
$$
                   (x(t),\pm(b-t)),\qquad x(t)\ge0,
$$
extending to $t<0$ by $x(t)=0$ on the
given verticals. Use the other three positions
$$
 \begin{gathered}
      (-a-F(v),v),\qquad (x(t),-b+t),\\
           (x(t-u-v),b-t+u+v).
 \end{gathered}
$$
The last parameter is given by the ordinate
equation and can be eliminated with slack.
For $0\le v\le2u$ and $0\le t\le T$ put
$$
 \begin{split}
 H&=G-F(v)-x(t)-x(t-u-v),\\
 D&=(2a+G+F(v))(x(t-u-v)-x(t))\\
   &\hspace{25mm} +(u-v)(2b-2t+u+v).
 \end{split}                                                   \tag{145}
$$
Take $T$ short with $x(T)>0$, and $u$
sufficiently small. At $H=0$ both
abscissas are $O(u^2)$, so $D$ has
opposite strict signs on the two $v$
faces. Replace $D$ by $u-v$ by straight
homotopy. Indeed the $t=T$ face has
$H<0$, and the $t=0$ face has both
abscissas zero, so throughout this
homotopy a root on it would have $v=u$,
where $H>0$. The same two signs after
homotopy give odd degree. One may restrict
to $u/2<v<3u/2$ throughout, with the same
proof.

Again take a genuine pin passage in a
sparse open arc and use W in the other
three positions. The nonlinear support
excludes a principal assignment moving
the pin as in §112. On the exact-direction
continua of its two-mesh argument let
$\phi$ be the small tilt of the chord in
the first pair. As before $v$ is uniquely
determined and analytic in $u$. The center
has nonzero ordinate derivative in the
rotated frame. Its abscissa cannot be
constant on any open interval either.
Otherwise reflection in that constant
abscissa line carries one germ into the
other. But the other germ is the image
of the first by half-turn about the
original joint. Composing would preserve
the nonlinear conic, by analytic
continuation. Its orthogonal linear part
would be a reflection with axis making
angle $\phi$ with the horizontal. A
symmetry of this conic preserves its
principal directions individually,
impossible for sufficiently small $\phi$
by hypothesis. Thus the center graph
has a subinterval with both coordinates
strictly monotone, again contradicting
N §5. This proves the assertion.

## 114. A possible tilted piece without a second inner source

Consider §§90–92 with §89 available only
at $A$, including its numerical provision
and using the initial order of §111. No
prior vertical comparison at $E$ is
assumed. Keep the two upward germs and
the other conditions in §90 or §92.

Then only one of the outcomes analyzed
in §91 is still possible. In the slopes
of its final paragraphs, with coordinates
centered at the cusp,
$$
       P=-1/\sqrt3,\quad Q=\sqrt3,\quad
       m=-2/\sqrt3,\quad\theta=1/\sqrt3,\quad
                  k/r\ge\sqrt3.                               \tag{146}
$$
The two horizontal-corner departures are
straight. Neither of the two tilted
assignments in this alternative leads
to a degenerate tuple or a mirror
attachment on its own slot intervals
on $f$.

Indeed the lower position cannot stay
fixed on either assignment by §91, and
the parallel case uses only §89 at
$A$. For the remaining two assignments
use (126) and reflection, with the slopes
$$
 P=m+\theta,\quad Q=\theta-m,\quad
 L'(0)=\frac{\theta k}{k-rm},\qquad
 R'(0)=\frac{\theta k}{k+rm}.
$$
Both derivatives are strictly positive
and at most $\lambda=k/r$ by (124).
Thus $|m|+\theta\le\lambda$, $\theta>0$.
Since $A$ is stationary on the $E$
assignment we have sparse open arcs in
$K$ on its reflected support. For $P>0$
the argument of §91 gives $P=1/\sqrt3$,
impossible by §89 and $P\le\lambda$.
The case $P=0$ is excluded by §113,
since a line pair would have nonzero
product of the two slopes. Thus $P<0$.
By §112 we have $P=-1/\sqrt3$ and a
line pair. Consequently $PQ=-1$ and
the formulas yield (146).

### No exits on these assignments

The level intersection of the two assigned
lines at $A,E$ is $(r/2,-\sqrt3\,r/2)$
on the $A$ assignment. Put the origin
there and take the $u$ axis toward $A$,
the $v$ axis toward $E$. Use the reflected
frame on the other assignment. In both
frames the positions are $(r,0),(0,\sqrt3 r)$.
The two opposite conic positions have
$u$ coordinates
$$
              r/2\ \pm\ \sqrt3\, k/2,
$$
by midpoint and perpendicularity. They are
on different branches of
$$
                  u^2-v^2=(k^2-r^2)/2>0 .
$$
Their individual slot projections cannot
leave those branches. This excludes a
collision of those two slots. The $A$
slot cannot reach the level intersection:
on the first assignment its departure
goes out along $u\ge r$ and its other
time side is horizontal in the original
coordinates, off the assigned line.
On the other assignment that slot
has no initial motion on its line on
either side. This also excludes a collision
of the two line slots. An attachment
requires $A$ or $E$ to reach the level
intersection. If $E$ reaches it at
positive lengths, both conic slots have
equal $u$ coordinate, impossible. The
same argument excludes a limiting
attachment with a vanishing length
by the collision conclusions.

## 115. A regular section across a simultaneous tie

This section works on the **interior of
a straight continuation**, so it avoids a
possible nonaligned principal piece at its
corner. Use $q$ as origin. The horizontal
maximal intervals have ends
$$
 \begin{array}{ll}
       P=-r-2q,\qquad E=-r,&
       A=r,\qquad D=r+2p,\qquad p,q,r>0.
 \end{array}
$$
On the two other intervals there are the
opposite vertical traversals $(0,\pm Z)$
for the same open range of positive $Z$.
Assume the following.

* The two germs at $E,A$ leave immediately
  upwards. At every sufficiently small
  equal positive height the sum of their
  abscissas is strictly **positive**. Use
  all pairs at that height.
* $p<q$ and the germ at $D$ leaves
  immediately upwards, or $p=q$ and both
  germs at $P,D$ leave immediately upwards
  with strictly **negative** abscissa sum
  at equal small positive heights.

Then a section at a generic fixed $Z_0$
in the common open vertical interval has
degree zero. Its only roots on $f$ are
the full interval
$$
       (0,\pm Z_0),\qquad (\pm l,0),\qquad
                    r\le l\le r+2p.                           \tag{147}
$$
As usual take the indicated times. When
there is a cyclic constraint, the whole
interval has the order of any one member,
by positive lengths and distinct positions.
Horizontal reflection gives the reversed
case $p\ge q$, negative inner sum and
positive outer sum if tied. In particular
when $p=q$ and the two pairs $P,A$ and
$E,D$ are matched at their own centers,
**either strict sign** of the inner sum
works if it is uniform, since the outer
sum has the other sign.

For the calculation exchange coordinates
as in (55), using the straight width $Z$
as the folded parameter and zero as the
center ordinate. Take a small closed window
about $Z_0$ in the two straight intervals.
Use $t-Z_0$ as fourth test. Extend each
active horizontal endpoint by the
prescribed short tail. At any root the
two horizontal slots have equal height
by perpendicularity, and their abscissas
sum to zero by midpoint. If one is off
the horizontal, both are, and they must
be at the corresponding two inner or two
outer ends by smallness of the tails.
This is impossible. Hence the height
is zero, and both vertical widths equal
$Z_0$. Thus all roots are (147), and
the faces are clear.

Enlarge the **left** horizontal interval
slightly at both ends, translating the
tails with the ends. Interpolate on the
old interval by increasing affine maps
fixing its parameter endpoints as times.
The two strict incompatible signs at
positive heights only strengthen. For
$p<q$ the far left end stays strictly
inactive. Thus boundary clearance persists
throughout the change, with the same
straight-interval equation at height zero.
The left tails are now both inactive and
may be removed by excision. The unique
active ends are $A,D$, both on the right,
both with upward departure and with the
same derivative sign for the straight
width. Formula (131) gives zero. This
calculation uses a homotopy just of the
degree problem; no enlarged interval on
the original walk is required.

The same calculation before changing the
data, but **without** the fourth equation,
shows that in this open product the full
positive root space on $f$ is just the
rectangle obtained by varying $Z_0$ in
(147). In particular inside it there are
no extra tilted faces, even along the
edges in $l$. On retaining the exterior
side of $t-Z_0$ in Steps after (39), every
passage through this whole strip must
respect that side. Indeed in the strip
use the strict sign, extended at equality
by the recorded side. It is continuous
and two-valued. One may take a narrower
closed substrip whose only exits are its
two width ends. Its horizontal times,
including at the extremal values of $l$,
stay in the interior of their extended
products. No varying limiting principal
piece even has a member of (147) in its
time projections for the two vertical
slots at a pure $Z_0$. It would assign
the same line to both, by N §2 and the
pure-slot observation after (39), also
for a stationary slot. There are only
finitely many exceptional positions to
avoid. Thus no bridge on a single
assignment can bypass this local rule
by the interpolation of N §3. This is
a statement about the actual strip,
not a separation of any alternative route
outside the strip.

## 116. A vertical side of an inner minimum

Keep the positions of §115, with $p\le q$.
Assume the reflected width has a strict
minimum $k>0$, with the vertical side
$(0,\pm(k+s))$ for $s>0$ on one time
side, and on the other
$$
          (-L(s),\pm(k+s)),\qquad s>0,\quad L(0)=0,\quad
                  0<L(s)\le C s.                              \tag{148}
$$
No slope or monotonicity of $L$ is needed.
Consider a varying limit on **one assigned
family** with the four positions
$(\pm r,0),(0,\pm k)$ simultaneously on
it at the specified times. Suppose both
horizontal departures have nonnegative
heights locally. If $p<q$ take the germ
at $D$ immediately upward. If $p=q$
assume both pairs $P,A$ and $E,D$ are
matched at their own centers.

Then either there is a section as in §115,
or this assignment has an axis-parallel
split pair with one position at the
intersection of its lines at the specified
tuple. We use here the term axis-parallel
for lines in the current frame.

To prove it, first suppose both reflected
slots move. They cannot use two vertical
lines. If one uses a vertical, the
opposite cannot use a horizontal: on
(148) the width changes strictly. Otherwise
both use the same side (148), hence their
supports are reflected in the horizontal.
Parallel lines are impossible since the
moving arc is neither horizontal nor
vertical. On a nonlinear level the symmetry
forces its axes parallel to the coordinates,
with center on the horizontal. The other
level through the two horizontal positions
splits on that horizontal and its
perpendicular through one of the positions.
For perpendicular reflected lines, their
slopes are $\pm1$ and their intersection
is horizontal in position, giving the
same split on the other pair. These are
the designated alternatives.

Thus it suffices to take the lower position
fixed, the upper moving, since $s_B-s_C$
equals the sum of the two nonnegative
departure heights. The vertical case again
has the stipulated split since the opposite
position is on the vertical. So the upper
position uses (148). Both horizontal ends
move by N §2. A line assignment along
the horizontal would already give the
stipulated split, since two horizontal
parallel supports are impossible. Thus
they both use their upward sides, on
analytic germs
$$
              (a(u),u),\quad (e(v),v),\qquad
                a(0)=r,\quad e(0)=-r .
$$
The heights are strictly positive immediately
and give valid parameters. Indeed this is
clear on tilted parallels. On complementary
levels use (126), after dividing by the
coefficient of squared abscissa. If this
coefficient vanishes the horizontal
intercepts force the split on the horizontal
and a vertical. Otherwise the derivative
in abscissa at either end is nonzero.
Also $\theta\ne0$, since the other level
would otherwise split on the vertical
and a horizontal, precluding (148).

Thus $a(u)+e(u)$ has a nonzero derivative
at zero. This follows immediately on
parallels and from $-2\theta$ on (126).
If positive use §115. For $p=q$ the
matching gives the needed departure
signs on both pairs, so the negative
case is also covered. We exclude a
negative derivative directly next,
without the continuation at the other
two ends.

### Pinning against the vertical

Suppose $a(v)+e(v)<0$ immediately. Pin
$E=(e(v),v)$ at a small positive height.
Use the $A$ passage from a fixed short
preceding horizontal through the corner
into a short upward piece. Write its
positions as $(x,u)$, with $u=0$ on
the horizontal. The lower slot goes from
the vertical onto (148), with position
$$
       (z,-k-s),\qquad s\ge0,\qquad z=0
                       \text{ or } z=-L(s).
$$
Use the genuine upper vertical at height
$k+s+u+v$, given by ordinate midpoint
with slack. The remaining equations are
$$
 \begin{split}
            M&=x+e(v)-z=0,\\
            D&=-(x-e(v))z
                         +(u-v)(2k+2s+u+v)=0 .
 \end{split}
$$
These have odd degree on the indicated
two passages. At the initial $A$ end
$M>0$, and at its final end $D>0$. At
the final lower end $z<0$ is fixed and
$D>0$, for sufficiently small pins.
On the initial lower end $z=0$, the
sign of $D$ changes once, from negative
to positive. At this zero $M<0$. Thus
the boundary has odd winding. Moreover
$z<0$ at every root, since on the
vertical $D=0$ forces $u=v$. All the
other slots are therefore off the
genuine vertical with slack, uniformly
on a compact inner pin interval.

Use M §3 on the genuine upper output.
On a common-direction family the line
of the two horizontal-corner positions
is fixed, as there. It is arbitrarily
close to horizontal, so cannot carry
the $E$ pin arc. On one assignment the
upper slot has its genuine vertical
as support. Parallel verticals would require a
straight vertical $E$ pin. In the
parallel case above the tilt is nonzero.
In the complementary case even if
$e'(0)=0$, the pin is then nonlinear
by (126), since vertical and horizontal
assigned lines would be the excluded
split. These observations exclude a
straight vertical pin.

Thus the lower slot is assigned a
horizontal, so it stays fixed since
$z<0$ and $s$ varies strictly along
(148). Both horizontal-corner positions
therefore move. Their support is a
complementary level with coordinate
principal axes, or the two diagonal lines
of a fan. Such a support cannot carry
the $E$ arc of a nonlinear (126) since
$\theta\ne0$. In the split case of
(126) neither of the two perpendicular
lines can be a diagonal, again since
$\theta\ne0$. If the original assignment
was parallel and the $E$ line is a
diagonal, the moving $A$ position would
have to follow the perpendicular diagonal,
whereas its two sides are horizontal
and parallel to the $E$ line respectively.
All alternatives are excluded. $\square$

The assertion reflects to $p\ge q$ with
the oblique side going right. In the
conclusion allowing an axis-parallel
split pair we have not identified that
assignment with any prescribed sign on
a global graph.

## 117. What can escape an oblique inner minimum

Here we require only the first source of
§§89,111–113. Use the cusp of §90 with
(124), allowing (127) on either one side.
Assume $A$ leaves immediately upwards,
$E$ stays weakly above the horizontal
and has off-horizontal positions arbitrarily
early. At a constant left control assume
$w\le0$ near the start at $A$, and likewise
$w'\le0$ at $E$ for a constant right control.
These are precisely the weak inequalities
in §93. Require $b/a>1/\sqrt3$ if
$\lambda\ge1/\sqrt3$ as in §90.

Consider any varying limit on a single
assignment containing the specified tuple
on $f$. If there is a degeneration or a
mirror attachment anywhere on the same
assigned time intervals, the assignment
must have an axis-parallel split pair
with one assigned position at the
intersection of its lines at this tuple.

As usual this concerns the intervals of
the limit of that one assignment, including
a possible stationary position in the
limit. We do not require that the original
family was produced by a cusp pin test.

### The two moving corners

Parallel assignments have no degeneration
or attachment. Except for the stated split,
a complementary assignment must be (126)
with $\theta\ne0$. Indeed if the first
squared coefficient vanishes the horizontal
pair has the stipulated split. If $\theta=0$
the vertical pair has the analogous split.
On (126) any motion of either horizontal
corner is on its upward departure and
gives an analytic germ in height there,
since its derivative in abscissa is
nonzero at the start. Neither a vertical
nor a horizontal interval can be used.

The upper slot moves, since the lower
cannot descend further while the upper
stays fixed. Its abscissa has a unique,
finite, nonzero derivative in the width
increment at zero by (124) and (126).
If the lower slot moves too, it must use
the other side by §91. Their supports
are nonlinear: positive finite absolute
slopes with the same sign in plane
coordinates cannot be perpendicular.
In this case both sides of the cusp
are analytic, strictly increasing in the
absolute displacement, and neither control
can be constant on any initial interval,
since that would give a conic with
coordinate principal directions or a
straight line.

If both $A,E$ move, the conditions of
§90 or §92 now hold. In the case of
a flat control the weak inequality
becomes strict off the start by
analyticity and nonverticality. Use
§114; if backtracking is allowed on
the right instead of the left, use §92
after reflection for the existence of
the two assignments. Its proof up to
the production of both assignments,
including the stationary lower slot
arguments, does not use §89 on either
side. Keep the original labels in
applying §114.

The remaining possibility (146) cannot
even carry these two moving corners in
one (126). Their actual lines would
have to be perpendicular, whereas
their slopes in abscissa over height
are both positive. Thus this case is
excluded. If just one of $A,E$ moves
then both vertical slots move by N §2,
so we have the two analytic sides just
described.

### Positive components at the unused end

If only $A$ moves on the given assignment
we verify that $E$ nevertheless leaves
immediately upwards. This is the only
place where zeros of the unused departure
might interfere. On each component of
positive height close to the start take
the $E$ pin calculation of §90, interchanging
left and right. It works without a bound
on the ratio of the displacement of $E$
to its height. Indeed the right control
has positive derivative at a chosen
punctured height. All pins on this short
departure with positive height give the
same strict boundary signs. The other
departure, at $A$, is strictly upward.
Every root has a strictly tilted chord
and its angle tends uniformly to zero
as the pin height tends to zero: at a
root the $A$ height is smaller than
the $E$ height, by (125) in the exchanged
coordinates, and the horizontal length
is bounded below. The starting position
of the component is allowed to be
displaced along the horizontal.

For any fixed inner time in the component
there is a limiting single assignment
from the start of the component to
that time. To justify the span, start
at a positive pin arbitrarily close to
its initial zero. Make the two end angle
ranges disjoint and take the corresponding
link by N §1. A limiting common direction
would have nonzero angle since the pin
window is compact inside the positive
component. At least one end would
require a moving assignment to this
angle. But at least one moving vertical
slot must then run on one of the two
given nonlinear conics, including their
reflections. Their principal directions
are a fixed positive angle from the
coordinate directions modulo a quarter
turn. This precludes attachment for all
the small angles under consideration:
the only assigned nonlinear support
at attachment has axes in the common
frame. Shorten the original windows
for this margin. Hence use a single
assignment and let the starting pin
tend to the zero.

On this assignment a moving vertical
slot again fixes one of those conics.
The equation of the other pair, possibly
with a different level, is therefore the
first equation in (126) or its reflection,
with the same left hand side up to the
reflection. In particular its linear
abscissa coefficient is zero. At the
starting pin both horizontal positions
are on the horizontal, so their abscissas
sum to zero. The $A$ abscissa there is
at least $r$, from its preceding side.
The initial $E$ abscissa is at least
$-r$ by S on the preceding side at $E$.
Thus both are the exact original positions
and the level is the original level.
This also shows that the whole positive
component cannot return to zero. Indeed
exhausting it by inner times gives one
of these finitely many supports throughout
its closure, by extraction. In the short
window it is a single graph in height,
where a return would repeat an arc.
Since there are positive heights arbitrarily
near the start and no initial horizontal,
this proves the claim.

### Just one moving horizontal corner

Now both actual departures leave immediately
upwards. A vertical germ at the other end
is impossible by the vertical pin test of
§93: the branch has strictly increasing
control after shortening, by analyticity
and the nonconstant control. This part
of §93 needs no §89 at the vertical end.
Otherwise §114 applies, so we only need
to consider (146).

The original assignment is one of the
two in §114. Indeed a moving upper slot
fixes one of the two nonlinear supports
according to its chosen side, and the
specified horizontal positions fix
the remaining level. The no-exit
conclusion of §114 applies on the
whole original time intervals. This
proves the assertion. $\square$

## 118. A minimum followed by repeated visits to the same row

In the configuration of §117 suppose the
**left** side $L$ is strictly increasing,
and the **right** side $R$ satisfies
(124),(127) with $R(s)\ge0$, but now has
both zeros and strictly positive values
arbitrarily near zero. Then the same
conclusion about a single assignment
holds. We use $A$ as the end from the
original inner joint, with §89. This
asymmetric statement is useful at $p=q$.

Indeed a complementary assignment other
than the stipulated split again has (126)
with $\theta\ne0$. Neither moving slot
of the vertical pair can use the right
side: its analytic support in (126)
has a unique nonzero derivative in width
at the corresponding position, by (124).
The two cannot both use the left side,
as in §116. Thus on this assignment the
upper slot moves left and the lower is
fixed. The left side is analytic near zero
and
$$
     0<L'(0)=\frac{\theta\lambda}{\lambda-m}
                 \le\lambda,\qquad \lambda=k/r .
$$
The two horizontal germs are analytic
and immediately upward, and we set
$$
  a(u)=r-Pu+O(u^2),\qquad
  e(v)=-r+Qv+O(v^2),\quad
  P=m+\theta,\quad Q=m-\theta .
$$
Here $a,e$ are the abscissa functions
of §116. Each germ is nonlinear or is
a straight line neither axial nor
diagonal, since a line pair here has
$PQ=1$ and $\theta\ne0$.

### The common pin test

Pin $E$ at a small positive height $v$.
Use the $A$ passage as in §116. If the
lower position has excess width $s$,
let $z$ be its abscissa, either $R(s)$
or $-L(s)$, and let $X=R(s+u+v)$ be
the abscissa at the upper position.
After eliminating the upper height
the equations are
$$
 \begin{split}
     M&=x+e(v)-X-z,\\
     D&=(x-e(v))(X-z)+(u-v)(2k+2s+u+v).
 \end{split}                                                   \tag{148a}
$$
The first $A$ face has $M>0$ using
the preceding horizontal with sufficient
margin. The last face has $D>0$ at a
short fixed height $u>0$ by (127),
using $r\mu<k$ and taking $v$ small
afterwards. This also implies $u=O(v)$
at the roots on both sides, including
$u=0$ on the horizontal.

On the right choose a short end $s=\delta$
with $R(\delta)>0$ and positive derivative
of the control (124). We can take it
inside any sufficiently small positive
excursion with ends on $R=0$, since the
control strictly gains there overall
and is Lipschitz by (124),(127). On
this face $M<0$ on the departing part
of the $A$ path by taking the terminal
$u$ small. At the unique horizontal
root of $M$ the second equation has
strict negative sign. Indeed there
$x=X+z-e(v)$, and with $U$ the control
(124) on the right the value is
$$
  -\big[U(\delta+v)-U(\delta)\big]
             -2(e(v)+r)(R(\delta+v)-R(\delta)).
$$
All tests use short fixed intervals of
the upper side with slack for the ordinate
elimination on compact positive pin bands.

Whenever the other face of the lower
path has $M>0$ at all zeros of $D$,
the resulting degree is odd. To see
this use boundary winding starting on
the first $A$ face. Along $s=\delta$
one crosses into $M<0$ through $D<0$
and stays at $M<0$ up to $D>0$ on
the final $A$ face. On the other lower
face any crossing of $D=0$ has $M>0$.
Equivalently the boundary passes the
negative horizontal half-axis an odd
number of times in the degree sense.

Such a test yields a single assignment
from the pin start as in §92. Here are
the checks for using that argument.
The chord tilt tends uniformly to zero
by $u=O(v)$. If a network angle limits
to zero, no limiting attachment moves
$E$, since its support is tilted
nonlinear or a line neither axial nor
diagonal. Thus the limiting exact-angle
contacts must span the pin ends. On
any compact inner band of pin values
and small enough tilts the $A$ position
is on its analytic upward germ. With
the two corner meshes taken first as
in §92 the center derivatives at zero
tilt are $(Q-P)/2+O(v)$ and $1$. The
first is bounded away from zero after
shortening, since $P\ne Q$. This
contradicts N §5 as in §92. At a
nonzero limiting angle use smaller
pin windows near zero missing that
angle. This proves the single assignment
assertion.

At every starting witness on that
assignment $x=r$. Indeed $u=0$, and
at any strictly larger $x$ even a
stationary $A$ position must be assigned
its horizontal by purity. This contradicts
the $E$ germ. Thus the two vertical
abscissas are zero, since they are
equal by perpendicularity and sum to
zero. The two excess widths are equal
to a value $s_*$ with $R(s_*)=0$.

### The case $\theta<0$

Here $m>\lambda$ and $P\ge\lambda$ by
the left slope bound, so $Q>P\ge\lambda$.
Take one sufficiently short positive
excursion of $R$, from a zero $\xi$
to a later zero, so
$\lambda_\xi=(k+\xi)/r<Q$. Use the
lower path between $\xi$ and the interior
choice $\delta$ above, entirely on the
right. At $s=\xi$ we have $z=0$,
$X\ge0$. On the horizontal,
$X\le\lambda_\xi v+O(v^2)$ by (124), so
$M>0$. On the departure a zero of $D$
forces $u\le v$ and
$$
        M=(Q-\lambda_\xi)v+(\lambda_\xi-P)u
                                       +O(v^2)>0 .
$$
The pin test applies.

The starting witness has $s_*=\xi$.
At a positive pin the lower width is
strictly larger by the strict end signs,
and so is the upper width. Hence both
vertical slots move on the same right
arc out of this starting point. The
assigned supports are interchanged by
reflection in the horizontal. These
positions cannot be on parallel lines,
since both coordinates change. For
complementary levels this symmetry
requires the split of the horizontal
pair in the two coordinate directions,
by the same argument as in §116, now
using the two starting positions.
Neither can carry the $E$ germ.
This proves the contradiction.

### The case $\theta>0$

We first exclude $Q<-\lambda$. Use
only the punctured genuine horizontal
at $A$, eliminating $x=X+z-e(v)$.
Take the lower path from the right
end $\delta$ through the cusp onto
the left, ending at
$$
              L(s)=c_0v,\qquad \lambda<c_0<-Q.
$$
Here $s=O(v)$ at the last end. Everywhere
$x-r>0$: this is immediate on the right
and follows from $-Q>c_0$ on the left.
The two signs of $D$ after elimination
are negative at $\delta$ as above and
positive at the left end since
$X-z\ge c_0v$. Thus with a short fixed
window for each such test, §3 of M forces
the pin locally into a line, horizontal
or vertical or reflected in the line
of the other two positions. The last
direction tends to horizontal since their
abscissas differ by $O(v)$ at all roots.
This is impossible for the analytic pin
with finite nonzero derivative $Q$.

Thus $Q\ge-\lambda$. Since $\theta>0$,
$$
                       -\lambda<m<\lambda .
$$
Now take as other face in the common pin
test a fixed short end on the left.
There $D>0$ uniformly by $-z>0$.
We get the promised assignment. If parallel,
$E$ must be a line, so $PQ=1$ on the
initial (126). The $A$ slot must then be
stationary since its actual sides are
horizontal and perpendicular to the
$E$ line. This requires sparse arcs in
$K$ at $A$ on the line parallel to $E$,
by §91. The lower direction is excluded
by §89. The upper direction has
abscissa slope $Q$, opposite in sign
to $-P$ on the actual germ. The
same-height right shift of §89 puts
both contacts strictly inside the right
horizontal, since
$$
                (P+Q)^2-1>\max(P^2,Q^2)
$$
by $PQ=1$. This too is impossible.

Otherwise the two horizontal supports
are precisely those of (126), fixed by
the $E$ germ and the starting positions,
as in §91. In particular the center
and the two quadratic directions are
unchanged. At the upper and lower
vertical starting positions the two
abscissa derivatives in excess width
on their common level are respectively
$$
       \frac{\theta(k+s_*)}{rm-k-s_*}<0,\qquad
       \frac{\theta(k+s_*)}{rm+k+s_*}>0 .
$$
If $s_*=0$, the upper width is strictly
larger at a positive pin, whereas its
abscissa must be nonnegative, impossible.
Otherwise both slots are on the right
near the starting witness, so the upper
width can only decrease and the lower
only increase. This contradicts their
strict order at any positive pin near
that witness. Such a witness of approach
exists by taking positive pins tending
to zero on the assignment. This proves
the extension. $\square$

## 119. The outer positions at the double change

In §§117–118 suppose $p=q$ and use
$$
       P=(-R,0),\quad D=(R,0),\quad R=a+p,\qquad
       E=(-r,0),\quad A=(r,0),\quad r=a-p.
$$
Use $L$ for the left displacement and
$W$ for the right, to distinguish the
latter from the radius $R$. Assume $L$
strictly increasing and allow backtracking
as in §92 for $W$, or the repeated
visits of §118. Keep (124) with $r$ and
the other assumptions of §117. Require
also

* on the left, $(k+s)^2-(R+L(s))^2 \le k^2-R^2$,
* $P,A$ have their actual matched
  departures, $D$ stays weakly above
  the horizontal, and the actual
  departure pair at the far end is
  one of $P,D$ or $A,E$ or $E,D$, in
  each case a reflection match about
  its own perpendicular axis.

The first inequality is the order of
$J_D$ on approach, supplied for instance
by M through $P$ if the order is
nondecreasing into the double change.

At the **outer** tuple with opposite
positions $P,D$ the assertion of §117
still holds. Parallel assignments have
no exits, and we need only examine (126)
now with $R$ in place of $r$ and
$\theta\ne0$. Put $\lambda_o=k/R$.
Let $B$ denote the upper position and
$C$ the lower. Again $B$ moves and must
use one of the two sides. If $C$ moves,
it uses the opposite side. All slopes at
the two positions in width are finite
by the bounds on $L,W$ and nonzero
by (126).

### If both horizontal positions move

In that case write
$$
        x_D=R-Xu+O(u^2),\qquad
        x_P=-R+Yv+O(v^2),\qquad
               X=m+\theta,\quad Y=m-\theta .
$$
Both departures are analytic immediately
upwards and neither has a straight vertical
germ. If $P,D$ match then $X=Y$, impossible.
For either other match both inner germs
therefore also leave immediately upwards
and are analytic and nonvertical. With
a constant inner control their weak
displacement restriction in §117 is
strict off the start. In the variant with repeated
row visits no moving vertical position
can use the right side. We give the
extra check for that case below.

When $W>0$ immediately use §§90–92
and 114 at the **inner** pair. The
$A,E$ match is impossible, since (146)
has distinct slopes. The $E,D$ match
requires
$$
              Y=-1/\sqrt3,\quad X=\sqrt3,
              \qquad m=1/\sqrt3,\quad\theta=2/\sqrt3 .
$$
In general,
writing $s_B,s_C$ for the two width
increments, we have
$$
 \begin{split}
          &u,v\ge0,\qquad u+v=s_B-s_C\le s_B,\\
          &x_C-x_B=(\lambda_o+o(1))(u-v).
 \end{split}                                                   \tag{148b}
$$
If $B$ moves right then $x_C\le0$,
so $0<W'(0)=\theta k/(Rm-k)\le\lambda_o$,
impossible since $m<\theta$.

If $B$ moves left put $l=L'(0)$, so
$$
                l=\frac{\theta k}{k-Rm}
                           \ge\lambda_o>0 .
$$
For $\theta>0$ this is in fact strict.
Putting $x=-ls+ds^2+O(s^3)$ in the
equation at $B$ gives
$$
        2(k-Rm)d=\theta(l^2-1)+2l .
$$
At equality $k-Rm=R\theta$. The quadratic
coefficient of $(k+s)^2-(R+L(s))^2$
is then $1-l^2+2Rd=2l/\theta>0$,
impossible. But (148b) and $x_C\ge0$
exclude $l>\lambda_o$ as well. The
local contradiction at all sufficiently
nearby tuples with $s_B>0$ suffices:
$s_B=0$ gives the original tuple and
a point with constant local projection
cannot occur in the nonconstant continuum
by boundary bumping.

If there are repeated zeros of $W$ then
only the left branch can be used. Hence
$C$ is fixed and $l=\lambda_o$ by (148b).
The strictness just proved leaves only
$\theta<0$. Thus
$$
         X=m+\theta=\lambda_o,\qquad
         Y=m-\theta>\lambda_o.                                \tag{148c}
$$
We exclude (148c) in §§120–121. In those
sections assume, for the repeated-zero
case, that along the right side
$(k+s)^2-(R-W(s))^2$ is nondecreasing.
This gives (127) with $\mu$ arbitrarily
close to $\lambda_o$ from above.

### If one horizontal position stays fixed

Both vertical positions move. If $B$ moves
left and $C$ right, the slopes require
$\theta>0$ and $|m|<\lambda_o$, so the
strictness just proved is impossible.
Hence $B$ moves right and $C$ left,
$\theta<0$ and $|m|<\lambda_o$. Now
$D$ must be the fixed slot by (148b),
and
$$
       0<\frac{\theta k}{Rm-k}\le\lambda_o,
       \qquad
                 -\frac{\theta k}{Rm+k}\ge\lambda_o.
$$
The second displayed slope refers to the
left **displacement** at $C$, and the
inequality follows from the left order.
Consequently $m\le0$.

This assignment cannot have any exit.
The upper and lower conic positions can
only move away from their initial heights,
using the opposite sides. Indeed with
ordinate $y$ the quadratic equation in
abscissa in (126) has discriminant up
to a positive factor
$$
                  (y-Rm)^2+\theta^2(y^2-k^2),
$$
strictly positive for $|y|\ge k$.
They cannot turn in ordinate on either
assigned arc or traverse the other
side of the cusp on that support.
Likewise the $P$ position moves on
$$
     x=-\theta v-
       \sqrt{(1+\theta^2)v^2-2Rm v+R^2},\qquad v\ge0
$$
strictly in $x<0$. This follows from its
initial departure, the other time side
on the horizontal and $m\le0$.
The horizontal pair cannot collapse.
An alignment on a split of the horizontal
pair is impossible, since the origin
has ordinate $Rm/(1+\theta^2)<0$ in
case of a split. A split of the vertical
pair would require the two slopes in
plane coordinates to be perpendicular,
whereas they have the same strict sign.
This proves the claim for one fixed slot.

## 120. Repeated visits with $E,D$ matched in (148c)

Use the inner pin test (148a), replacing its
right displacement function by $W$ and
retaining $r$ there. Now the two analytic
germs at the inner corners have
$$
      a(u)=r-Yu+O(u^2),\qquad
      e(v)=-r+Xv+O(v^2),\qquad
                Y>X=k/R.
$$
Take the other lower face on the left
at fixed positive displacement, so that
$D>0$ in (148a). All the degree and
single-assignment arguments of that test
apply. In fact if the horizontal pair
of the outer assignment is straight,
then $XY=1$ and $0<X<1<Y$. Thus the $E$
pin is nonlinear tilted or neither
axial nor diagonal, and $X-Y\ne0$.

At a starting witness the two horizontal
positions are at $-r,r$. A nonlinear $E$
pin cannot be on this assignment: its
support has horizontal intercepts $-r$
and $2p+R$, by reflecting the support of
$D$ about the axis at $p$ in the translated
coordinates of §119. Thus $XY=1$.
A parallel assignment at the inner pair
would make $A$ stationary with sparse
arcs on the line of abscissa slope $X$
there. As at the end of §118 the lower
option violates §89, and the upper
contradicts the horizontal shift since
the actual slope is $-Y$ and $XY=1$.

The remaining assignment has an inner
perpendicular pair with coefficients
$$
       \theta_i=(Y-X)/2>0,\qquad m_i=(Y+X)/2 .
$$
At the common starting excess width
$s_*\ge0$ let $\lambda_*=(k+s_*)/r$.
If $s_*>0$ then locally both excess
widths use the right side and the lower
abscissa derivative is
$\theta_i\lambda_* /(m_i+\lambda_*)>0$.
Hence the lower excess cannot fall below
$s_*$. At zero this is automatic.
For approaching positive pins the upper
excess must therefore strictly exceed
$s_*$. Its abscissa is nonnegative and
at most $(\lambda_*+o(1))$ times the
increment in excess, by (124) starting
at $W(s_*)=0$. Inserting this bound
in (126) gives
$$
           0<\frac{\theta_i\lambda_*}{m_i-\lambda_*}
                                      \le\lambda_* .
$$
In particular the denominator cannot
vanish by the first-order equation.
But this requires $X\ge\lambda_*$,
impossible. This excludes (148c)
for the $E,D$ match.

## 121. Repeated visits with $A,E$ matched in (148c)

Now write $a(u)=r-G(u),e(v)=-r+G(v)$
with $G'(0)=Y>\lambda_o$. Use (127)
for $W$ with $\mu<\min(Y,k/r)$.
Write $\lambda_i=k/r$.

### When $Y>\lambda_i$

Use (148a) on a positive excursion of
$W$ from $\xi$ to a later zero as in
the case $\theta<0$ of §118, choosing
$\xi$ small enough that $(k+\xi)/r<Y$.
Use the lower side from $s=\xi$ to
the interior test value $\delta$,
keeping the upper width increment
$s+u+v$ in this same open excursion
by shortening the $A$ segment after
choosing $\delta$. On the face $s=\xi$
the test $M$ is positive along the
horizontal as before. At $D=0$ on
the departure we have $u<v$ strictly
since $W(s+u+v)>0$. Thus
$$
          M=(Y-(k+\xi)/r+o(1))(v-u)>0 .
$$
This gives the same degree. At any
root $u=v$ is impossible by the
midpoint abscissa, since the upper
abscissa is positive and the lower
nonnegative. Thus the tilt stays off
zero on each compact inner pin band
and tends to zero with the pin by the
bounds in §118. This supplies a
single assignment from zero by the
angle argument in §81, without using
unequal derivatives of the two germs.
The rest of the excursion argument
of §118 applies: both vertical slots
must move on the same right arc out
of $\xi$, impossible with this pin.

### When $Y\le\lambda_i$

At all sufficiently small $v_0>0$
we have
$$
             \mu<G'(v_0)<\frac{k+v_0}{r-G(v_0)}.               \tag{148d}
$$
In the only doubtful case $Y=\lambda_i$
one has
$$
           G''(0)=\frac{Y^2+2\theta Y-1}{R}
                  <\frac{1+Y^2}{r}
$$
by the level at $P$ and (148c).
The right side is the derivative of
the last quotient in (148d).

Choose a short positive excursion of
$W$ with **last** zero $\xi=2v_0$,
in the sense that $W>0$ immediately
to the left of $\xi$. Use pins at
$v<v_0$ close to $v_0$, and write
$\epsilon=\xi-2v$. Use (148a) with
the upper contact on the right,
the lower on the left and
$$
     v-N\epsilon\le u\le v,\qquad
     0\le s\le\xi-u-v,\qquad t=s+u+v.
$$
Here $N$ is fixed large. The upper
width increment $t$ is eliminated
by midpoint. For the original degree
problem one can first allow $t$
on both sides of $\xi$ with slack,
using these bounds on $u,s$.
All roots will have $t<\xi$.
After elimination
$$
 \begin{split}
        M&=G(v)-G(u)+L(s)-W(t),\\
        D&=(2r-G(u)-G(v))(W(t)+L(s))
                           +(u-v)(2k+s+t).
 \end{split}
$$
On the first $u$ face $M>0$ by (148d)
and $W(t)\le\mu(\xi-t)\le\mu(N+1)\epsilon$.
The face $t=\xi$ has $M>0$ too.
At $u=v$ we have $D>0$. At $s=0$
a zero of $D$ requires $u<v$ and
$$
                W(t)=\frac{2k+u+v}{2r-G(u)-G(v)}(v-u).
$$
Thus $M<0$ by (148d). In particular
$D<0$ at the $s=0$ corner of the
first $u$ face, by the same bound
on $W(t)$ as above. These signs give
odd boundary winding. The degree is
also valid using the original parameters:
the variable edges substitute continuous
bounds in the parameters of embedded
arcs. On compact pin bands substitute
these bounds as an increasing rescaling
and use strict clearance as usual.

The tilt stays strictly off zero since
$u<v$, and tends to zero as $v$ increases
to $v_0$. This again yields one assignment
from the limiting pin to an inner pin.
Both vertical projections move, since
$0<s$ and $t<\xi$ at the inner pins.
At the starting pin the horizontal
positions are $(\pm(r-G(v_0)),v_0)$.

If the $E$ germ is nonlinear, its support
again has horizontal intercepts $-r$ and
$2p+R$: this time take the composition of
the reflections carrying $P$ to $A$ and
then $A$ to $E$. For small $v_0$ it does
not contain the indicated $A$ position,
impossible. Otherwise $XY=1$ and
$X=k/R<1<Y$. The upper-left support
of the **original outer assignment** is
nonlinear. Indeed if it split we would
have a fan, requiring $k=R$. The moving
lower contact in the present test therefore
fixes its reflection in the horizontal.
The complementary level carrying $E$ must
be a line pair since $E$ moves along a
line. Its two line directions are those
of the original outer pair reflected in
the horizontal, with abscissa slopes
$X,-Y$ in height. Neither is $Y$, the
actual slope of the $E$ line. This gives
the last contradiction and proves the
outer claim in §119. $\square$

## 122. A maximum at the double change

Use §119's positions $P,E,A,D$, now with
the order of §103 for an incoming outer
motion. The four departures are weakly
upward, strictly so arbitrarily near.
Retain the match at $P,A$ and the
same list of alternatives for the other
match. Assume an actual penetration
from $x<p$ to $x>p$ in the original
coordinates, in an open component with
both roles and $\chi=-$ in (133). Use
the local M comparison through $P$ or
$A$ as in §98. We state the result in
coordinates translated to $p$.

**Claim.** There is a strict maximum
of the width at a visit to zero. At
any varying limit on one principal
assignment containing a tuple of this
section, either the assignment has no
exit to a degeneration or attachment
or it has an axis-parallel split pair
with one position at the intersection
at the section tuple.

### The two sides of the maximum

By (134) both controls increase weakly
on the left and decrease weakly on the
right. The width has the corresponding
strict orders on each open gap. If the
genuine overrun is at $A$, then $J_E$
is locally monotone near the center
change. On approach from the left
the outer order gives
$$
                 Z^2\le k^2-2Rt+t^2                            \tag{149}
$$
at displacement $-t$ from the visit
of width $k$. Thus $J_E$ gains strictly
up to each such visit. On leaving to
the right $J_E$ drops strictly, since
width decreases and the distance to $E$
increases. This precludes a penetration.
If instead the overrun is at $P$ use
the local monotonicity of $J_D$. It
gains strictly on approach from the
left as well, whereas on the right
it equals $S$. Thus it must be constant
on an initial interval to the right,
and
$$
          Z_t^2=k^2-2Rt+t^2,\qquad t>0 .                       \tag{150}
$$

Here is the justification with repeated
visits or straight portions. Use the
infimum of times strictly to the right,
starting from a left position. At this
time the locally monotone quantity has
to be nondecreasing. Indeed if it is
nonincreasing in a neighborhood there
can be no left gap reaching a visit
to zero inside it, by strict gain.
Then a preceding terminal interval
on zero itself must have decreasing
width. Take the whole such interval
back to its start. Local monotonicity
at that start conflicts with any
approach from the left, including
arbitrarily short gaps. Thus the
nondecreasing neighborhood exists.
In the $J_E$ test no open right gap
can start there. In the $J_D$ test
(150) precludes any right gap ending
there as well, so the penetration
is immediate at this time. Just before
it, the width strictly increases by
pasting from the order of $J_D$ on
the zero set and strict increase on
every left gap. Strictness follows
from injectivity on a level, also for
a vertical interval. This gives the
strict maximum. Write the preceding
positions as
$$
                    (-L(s),\pm(k-s)),\quad L(s)\ge0,
$$
allowing zeros. No positive lower
bound on the displacement is needed.

### The departure at $D$ is vertical

Write this departure $(R+w,u)$. On
(150) the tilted plateau test of (112)
requires $w\le0$ near the start. In
fact $w>0$ with $u>0$ would give positive
order in (112), contrary to $\chi=-$.
Positive $w$ only on the horizontal
would give intervals returning to the
same point or a continuation of the
maximal horizontal. At $w<0$ we have
$u>0$ by S.

For such a pin take
$$
       B=(-L(s),k-s),\quad C=(t,-Z_t),\quad
       P'=(-R+t-L(s)-w,0),
$$
where $Z_t=k-s-u$ determines the positive
$t$ by (150). The remaining equation
$J_{R+w}(B)=J_{R+w}(C)$ reads
$$
      -2ks+s^2-2RL(s)-L(s)^2
                       +2|w|\,(t+L(s))=0 .
$$
It has opposite strict signs at zero
and at a fixed short positive $s$ for
all sufficiently early pins. At a root
$s+L(s)=O(|w|t)$, so $P'$ is strictly
inside the punctured genuine horizontal.
The other two equations are the midpoint
eliminations, with strict slack on
short pin windows. By M §3 the pin
is locally on a line, horizontal or
vertical or with direction tending
to horizontal. As in §80 a component
of $w<0$ cannot have both ends on
$w=0$, and a germ with both strict
conditions is impossible. This proves
verticality.

### The assignments

All horizontal positions strictly between
the two terminal widths on this section
are interior to their horizontal traversals.
There a moving horizontal slot requires
either parallels, which have no exit, or
the indicated split. At a terminal width
consider a complementary assignment other
than such a split.

Neither vertical-pair slot can use the
right side (150): the nonlinear level
would give the coordinate split on the
horizontal, and in the line case the
other assigned perpendicular through
the opposite position meets it at
$(R,0)$ with exactly the same consequence.
Nor can both use the preceding side. If
the initial $L$ is zero on an interval,
both would use the same vertical, impossible.
Otherwise they would use reflected supports,
forcing the indicated split as before.
Hence both horizontal ends move.

At $P,D$ the vertical germ at $D$ forces
the indicated split of the horizontal
pair already. At $A,E$ there is a vertical
germ at one of them if the other match is
$P,D$ or $E,D$, by reflection and the
match at $P,A$. Otherwise $A,E$ match
each other. Unless on a coordinate split
both must use their analytic upward
germs from (126); reflection requires
equal inward slopes, so $\theta=0$,
giving the other split. This proves
the claim. $\square$

## 123. Opposite departures at the upper joint

Use the coherent sections of §§96–98 and
the orders of §108 near a visit to $h$,
with opposite weak transverse signs at
$E,D$ and each sign strict arbitrarily
early. Suppose $h$ is neither terminal
nor initial. Then there is a weighted
cut of §100 at $h$ with **one** limiting
tuple, no off-axis leakage by a tilted
assignment and no extra tail roots.
This is a local assertion at this
visit, even if other visits occur.

Translate $h$ to zero, writing $E=(-r,0)$
and $D=(r,0)$, with $r>0$ as in §108.
Use the whole contact interval in
time. Orient it locally with $S$
nondecreasing. On a nontrivial straight
contact the order is strict, so the
orientation is consistent at the two
ends. On an adjacent gap inside a
sufficiently small neighborhood either
one order is constant or $S,T$ have
opposite orders by §96 using the two
signs. In particular the abscissa
strictly varies, since $T-S$ is strictly
monotone in it and no interval has
both controls constant. A gap cannot
have both ends at the contact height.
This proves that there are immediate
gap sides to the contact interval.

On the departing gap $S$ must be
constant. Indeed $T$ is strictly above
its initial value there since $T>S$.
On approach $T$ is nonincreasing.
Hence $T$ is constant on a final
approach interval: otherwise there is
a valley at first contact with no
minimum interval, using also the strict
width order on any straight interval
there. Thus both arcs (142) occur, $U$
on arrival and $V$ on departure,
with $U_0\le V_0$ and any intervening
interval straight on the vertical.

The tilted test (112) gives the following
quadrants, independent of which sign
is positive. For longitudinal offsets
$z_E,z_D$ one has on the respective
off-horizontal positions
$$
                      z_E\le0,\qquad z_D\ge0 .
$$
Indeed on $U$ the outer order is that
of abscissa, hence the effective inner
order must be the opposite. On $V$ the
inner order is opposite to abscissa,
hence the effective outer order agrees
with abscissa. This is (133) with
$d_E=-d_D$.

The pin at $D$ in §109 immediately
excludes strictly positive $z_D$ off
the line: reflect the ordinate as needed
and use the horizontal output at $E$.
Thus the $D$ germ is vertical by
injectivity on two lines. The $E$ pin
test there now applies too, taking
$D$ vertical up and $E$ downward.
It gives the same exclusion of strictly
negative $z_E$. Again this gives
verticality. These applications do not
use oscillation, which in §109 served
only to produce strict pins.

Use any weight to the right of $D$.
The weighted order is strictly increasing
on the $U$ approach, since $J_E$ is
constant there, increasing also on
the intervening straight, then strictly
decreasing on $V$ by its constant
$J_D$. At this strict maximum the only
supported tuple has the two ends
$E,D$ and widths $V_0$ on the other
pair. The weak signs in §100 hold and
the actual tails are vertical, giving
no extra roots. A nonparallel varying
assignment through the tuple must
move one of the two supporting ends.
It then uses either its horizontal or
its vertical, so has the split aligned
with these coordinates at this very
tuple. This proves the assertion.

In particular for a comparison across
which such cuts are excluded, a matched
motion to a regular end with **opposite**
signs at $E,D$ cannot visit $h$. For
an oscillating unused end the geometric
exclusion in §§108–109 applies as before.

## 124. Reflecting the repeated-visit argument

The asymmetry in §118 can be removed.
One needs §89 there only to exclude a
parallel assignment of the second pin
test. Here is a replacement which uses
neither source.

In the last case of §118 suppose that
a parallel assignment is possible.
Then on the original assignment
$$
                  PQ=1,\qquad P>Q .
$$
If both are negative, the second pin
assignment would have the $A$ slot
stationary, since both its actual
directions differ from the $E$ line.
Hence both vertical positions move
on lines of abscissa slope $Q<0$ in
height. At the starting witness in
§118 they are both at abscissa zero.
If $s_*=0$, the upper abscissa would
be negative immediately, impossible.
If $s_*>0$, both abscissas are
nonnegative near that witness, so
the upper width can only decrease
and the lower only increase, again
impossible.

Suppose $P>Q>0$. Here $P>1$ and
$\lambda\ge P$, by the left slope
bound in §118 with $\theta>0$.
In particular the left side is
nonlinear: a split of its support
as well as that of $A,E$ would give
a fan with $\lambda=1$. Run the
pin test of §118 once more, now
using **only the left side** for
the lower contact between $s=0$
and a fixed short end. No starting
witness of positive excess width is
then possible.

For the boundary check, $M>0$ at the
initial horizontal end and $D>0$ on
the terminal departure face and on the
face of fixed positive $s$. At $s=0$
on the $A$ horizontal the zero of
$M$, if present, has
$$
                D=-[U(v)-U(0)]-2(e(v)+r)W_v<0,\qquad
                W_v=R(v),
$$
using (124), and $D<0$ at the corner
$x=r$ as well. Indeed there
$D=(2r-Qv+O(v^2))W_v-v(2k+v)$ and
$(2r+W_v)W_v\le v(2k+v)$.
At $s=0$ on the $A$ departure,
$D=0$ requires $0\le u\le v$ and
$$
                 M=(Q-\lambda)v+(\lambda-P)u
                                      +O(v^2)<0 .
$$
These signs give odd degree. Equivalently
there is an odd crossing of the negative
horizontal half-axis on the departing
part of this face, and no other such
crossing.

In (148a) the new choice is $z=-L(s)$.
Therefore $D=0$ gives $u\le v$ and the
tilt tends to zero with the pin. At a
positive pin $s>0$ by the end check,
so the tilt is nonzero. Thus there is a
single assignment from the pin start.
The lower excess tends to zero, since
the two abscissas there must agree,
one nonnegative and the other negative
for $s>0$. The lower slot moves on the
nonlinear left side, excluding parallels.
The complementary alternative is excluded
by §118 at $s_*=0$. This proves the
replacement. In particular the repeated
zero statement of §118 may be used after
interchanging left and right, whether or
not the original source comparison is
available at the new $A$.

## 125. Which strict minimum sections are needed

Here is the extraction in the case of
§101 with all four ends weakly upward,
each strict arbitrarily early. We assume
the orders in §§98,108,111 and the
nonzero conditions on **regular** spliced
sections, §96. The width at entry to an
open component $0<x<h$ starting at zero
is decreasing, in the cases where we
use this extraction. When both roles
occur, (134) has $\chi=+$. When a role
is missing it is the inner one since
a constant $S$ on initial departure
would give increasing width. Thus
$T$ is constant off $q$ in the missing
case. Its active end departs vertically
on every side used.

In the situation of §101 one first
obtains, without a further section,
the desired orders up to $q$ or to an
earlier terminal $p$. A penetration
to $x>q$, or a change to increasing
width on a straight continuation at
$q$, requires one of the following:

* the regular vertical section of §115;
* the strict minimum cut at $q$ of §95.

At the latter cut all varying single
assignments containing a tuple of this
section on the indicated times either
cannot reach a degeneration or attachment
or have the coordinate split there, in
the terminology of §117. Any application
of the second bullet has to respect this
actual split; it is not an instruction
to discard all pieces incident with a
face.

### Different change heights

Assume $p\ne q$. With both roles the
abscissa strictly increases on the
open band between $p,q$: $T-S$ has
strict slope in $x$ there and its
order follows from (134). Either
control is allowed to be constant,
but not both on an interval. With
the inner role missing, $x$ increases
strictly on the initial constant
inner level up to $q$ or termination.
With $T$ constant on each side a return
to $x<q$ after reaching $q$ is impossible
by the fixed order of $S$ as in §102.
With both roles it is enough to note that
one cannot return across any part of
the open band. In particular if $q<p$
there may still be arbitrarily many
contacts with $q$ from the left before
penetration. Up to termination or a
penetration the inner order is
nonincreasing, except possibly on $q$
itself. For $q<p$ use the nonincrease
of $S$ there. For $p<q$ it is the
first attainment of $q$ that requires
attention.

Suppose $p<q$ and the motion continues
from first attainment of $q$, or $q<p$
and it reaches $x>q$. In the latter
case take the infimum time of $x>q$.
Just before the indicated time the
width decreases strictly, just after
it increases strictly. Indeed away
from the open band both controls have
the same weak order on each of the
two outer regions, so this follows by
the distance comparison of §102.
On a closed set of visits to $q$ use
the order of $S$ and paste. On the
band itself $x$ increases and $T$ has
the sign in (134), again giving strict
width order. With a missing inner role
use its constant levels: $x$ cannot
reverse and return, and the same
orders of $S$ near $q$ follow from
the strict slope of $T-S$ there.

On the two sides of this minimum,
parametrize by excess width $s$, with
left and right displacements $L(s),W(s)$.
Both obey (124) by the order of $T$,
with $r=a-q$, and the band side is
strictly increasing in displacement.
On the other side the order of $S$
gives (127) with a constant arbitrarily
close from above to $k/o(q)$, strictly
below $k/r$. Here $o(q)$ is the outer
half-length and $k$ the minimum width.
Indeed the distance to the outer anchor
on that side is $o(q)$ minus the
displacement, so use the difference
of squares on any two nearby values.
If there is an initial straight interval
at $q$ on that side use §116. When its
strict outer departure is used, it
comes from the upper joint: termination
at $q$ itself pairs $E,A$, so unequal
initial inward derivatives are already
impossible. Otherwise use §117, or
§§118,124 if there are accumulating
zeros. The weak offset inequalities
in §117 follow from (112) on each
constant inner control: the displacement
along the level is strictly monotone,
and use (134) with the actual abscissa
order. Positive longitudinal displacement
in the forbidden direction confined to
the horizontal is excluded by maximality
or S. For a missing inner role its
used departure is vertical. The numerical
condition in §90 follows from the inner
order up to the minimum as there.

At the outer positions one end is
interior, so in a tilted complementary
assignment it would be stationary.
Both vertical slots must therefore
move. A straight continuation of one
side through the cusp precludes this
as in §116, and repeated zeros preclude
it by (126) and the same nonzero
derivatives as in §118. For two
oblique sides suppose $p<q$. We have
$J_D$ nondecreasing through the minimum,
so the left slope $l\ge k/o(q)$ as
in §119, with outer radius $o(q)$.
The right horizontal position moves,
forcing the upper position to the left,
the lower to the right by (148b).
The two slopes then imply $\theta>0$
in (126) for these outer positions.
The strictness computation of §119
gives $l>k/o(q)$, again impossible
by (148b). For $q<p$ reflect, using
the nonincrease of $J_P$. At all
intermediate widths both horizontal
times are interior, immediately giving
the coordinate split.

### A double change

Now $p=q$. On the left both controls
are nonincreasing, so is width, strictly.
Any increasing straight interval on the
change is excluded as in §102 by §99.
The genuine through at $P$ gives local
monotonicity of $J_D$ there. Thus before
a penetration to the right the same
argument as in §102 gives nonincrease
through all visits to the change. With
a missing inner role the approach to
first contact is on $T$ constant and
there is no left gap returning to the
change.

Take the infimum time of $x>p$ if it
occurs. On a right gap both $S=J_D$
and $T$ are nondecreasing. With a
missing inner role this holds for a
gap leaving $p$ by the level of $T$,
and no such gap can return. Thus $J_D$
is locally nondecreasing across this
time: each right gap has strict gain
from its starting value since both
width and the right displacement
initially increase relative to it.
Consequently a left gap returning
to the change in this neighborhood
is impossible by its strict width
loss. A preceding straight interval
on the change would increase and
has already been excluded. There
is therefore a final approach
strictly on the left. Approaching
with decreasing width and nondecreasing
$J_D$ forces the left displacement
strictly increasing in excess width.

On a following short interval with
$x\ge p$, both controls are nondecreasing
by pasting, as $T-S$ depends only on $x$.
Thus the width increases strictly and
the two sides have (124) by $T$, and
(127) on the right by $J_D$. Apply
§§117–121. At the outer pair these
sections require an actual terminal
match on $P,D$ or $A,E$ or $E,D$.
At a terminal $p=q$ with an unused
end we are in the case where that end
has a weak upward sign. The oscillating
case uses §110 instead.

### What the limiting tuples mean

In this statement, the **indicated
times** in a strict minimum cut are
those on the two specified supporting
intervals, with the minimum times
of the folded pair. With the weak
upward departures the degree of §95
uses no extra off-diagonal roots.
A tail may have a return on the
horizontal at fixed tail size. Its
time projects to the endpoint upon
shortening, as in §106. The assertion
on single assignments also applies
to a sequence from such faces with
tail lengths tending to zero and
assignment motion bounded below in
diameter, by N §2 and diagonal
selection. It does not identify the
face labels on other intervals by
physical position alone.

## 126. Consolidated section hypotheses for the mixed propagation

For the conclusions of §§101–104 one
can use the following restricted list
in place of all the zero-section
exclusions there. Keep the same orders,
including the extreme orders in §§108,111,
and the hypotheses at the original joint.
Exclude for passage across the comparison:

1. zero regular sections of §96 including
   the tilted choices there, and the
   regular section on the interior of a
   straight side in §115;
2. the one-tuple weighted section of §123;
3. the strict width section at an inner
   minimum of §125 or at a double maximum
   of §122.

The last two items have the additional
property about assigned pieces proved in
those sections. In particular the list
uses no section of an extremum with a
Cantor set of equal extremal values, and
none with opposite signed contributions
in the interior of its tails. We use
the same signed order on the continuations
specified in §§101 and 103.

To check sufficiency, the double-downward
case at $h$ uses §§102,104 with §111 in
place of §95 at both extremes. The
oscillating case is §110 with §111 at
zero. For an incoming outer with $p\ne q$
use §88 as before.

Suppose all four signs are upward. For
an incoming inner, use §125 on each
open component entered from zero with
decreasing width. No penetration through
$q$ is possible. Near any return to zero
width is still decreasing: this follows
from (134) and the two anchors near
zero, or a return is impossible when
the inner role is missing. In the
latter case use §102 for a reversal
at the change of anchor; at $p=q$
only the initial constant level and
the order on $x=p$ before penetration
are needed. Thus $h$ cannot be reached
and all entries are of the stipulated
kind by §111 and the pasting argument
of §102. On $x\le q$ the order of $T$
is nonincreasing throughout by the
same reasoning as in §125. At a terminal
$p$ use the strict gap $T-S$ there.
A width continuation must decrease,
since it would otherwise increase
$T$. These are exactly (139) and
the continuation claims.

For an incoming outer with all four
signs upward and $p=q$ use §122 in
every such component entered from
zero in increasing width. Indeed with
both roles $\chi=-$ and the stated
hypotheses there hold. If a role is
missing it must be outer. Then $S$
is constant on either side off $p$,
and in case of penetration the right
branch already has (150) and $D$
is vertical since the outer choice
is missing. The proof of §122 still
applies: neither side can return to
the change on its constant level, the
left and right width orders follow
from those levels, and the M comparisons
are unchanged. Thus $x\le p$ throughout.
At $p$ any decreasing straight interval
is impossible by M with $J_D$ or $J_E$
as in §122. Hence width increases
throughout by pasting the two orders,
with strictness at fixed height. Use
(117) at first attainment of $p$ and
the width order between visits to
that center. This proves (140) with
the required strictness.

### Opposite weak signs at $E,D$

Here $h$ is excluded by §123. Work
again on components entered from zero
in the initial width order. With both
roles present $\chi=\sigma$ in the
conventions of §§101,103. With a
missing role we have $T$ constant off
$q$ for $\sigma=+$ or $S$ constant
off $p$ for $\sigma=-$.

First take $\sigma=+$, terminal $p$
with $D$ upward. With both roles,
$T$ is nonincreasing off $q$, $S$
nondecreasing to the right of $p$.
Since $T-S$ decreases in abscissa there,
no component of $x>p$ can return to
$p$. For precision, away from $q$
abscissa must strictly increase.
If $q>p$, an excursion from $p$ and
back would still have to descend
through part of the open band $(p,q)$.
If the inner role is missing we use
the level of $T$ as before, and the
order of $S$ across $q\ne p$ to exclude
a reversal and return. Thus $x\le p$.
For $p\ne q$ the fixed order of $T$
near $p$ extends the nonincrease of
$S$ through the contact set, also
for a missing role. For $p=q$ use
the argument on the left in §125.
The initial loss of $S$ is strict
by (108), so (139) holds strictly.

For $\sigma=+$ with terminal $q$,
$E$ upward, $S$ is nonincreasing
off $p$, $T$ nondecreasing to the
right of $q$ with both roles present.
Thus $x>q$ cannot return: if $q<p$
it cannot descend through $(q,p)$,
and if $q\ge p$ it cannot enter from
below. When the inner role is missing
the constant level on the right gives
the same exclusion of a return.
Now for $q\ge p$ use §102 unchanged
with §111 at zero. For $q<p$ the width
decreases and $T$ is nonincreasing
up to $q$ by (134) or the constant
level. At contacts with $q$ use the
order of $S$ to get the same weak
order of $T$. This proves (139).

Finally for $\sigma=-$ we need only
$p=q$. Still $x\le p$. Indeed on
$x>p$ the two controls have opposite
orders by (134) with signs reversed,
or one is constant. Thus abscissa
strictly varies there and cannot
return. With both roles the width
increases on $x<p$ and a decreasing
interval at $p$ is excluded as in
§122. With outer choices absent use
the constant level and the same M
argument. This proves (140) as above.

Throughout these last cases the orders
near returning zero contacts are in
the initial width direction, so the
same compact pasting of §102 using
§111 applies. Each order used to
bound a terminal quantity is retained
on a straight continuation, whose
nonconstant width must vary strictly.
This supplies the continuation
assertions too. $\square$

## Supplementary references

A dagger marks a citation to a separate working note omitted from this collection. The titles below identify the arguments cited in the text.

- <a id="ref-broken-vertical"></a>A reversal with a broken vertical traversal
- <a id="ref-mirror-turn"></a>A constraint on reversals along reflected passages
- <a id="ref-simultaneous-turns"></a>A bound at two simultaneous turns
- <a id="ref-horizontal-reversal"></a>The reversal test with a horizontal departure
