# Compact weak rhombic Big Peg · successive reductions

[Weak rhombic Big Peg](../README.md) · Mirror axes · Partial results · [† Supplementary references](#supplementary-references)

The one-axis result is at the end of this part. The next part studies what happens when the axis changes. [Continue to Steps §3](several-axes.md).

> **Research draft · The bounded-axis case remains open.**
>
> The [one-axis result](#the-one-axis-result) is proved below.
> Its section faces are part of the prescribed data in the
> next step. The axis count is taken before the second limit.
>
> The compact goal is a bound $M(\Gamma)\ge c_D r^2$ for every
> Jordan curve enclosing a disk of radius $r$ and having diameter
> at most $Dr$, with $c_D>0$ depending only on $D$. Here $M$ is the
> supremum of the areas of inscribed rhombi, in any vertex order.

## Proof roadmap

Each step keeps the preceding cases. A case is closed only when
the sign or degree argument applies to the entire class, including
limits of the allowed configurations.

1. Exclude a sign change on a single principal assignment.
2. Treat a single mirror axis with all its attached assignments,
   including a compatible choice of signs across all these links.
3. [Allow a fixed finite bound on the number of axes](several-axes.md#3-a-bounded-number-of-axes), with
   arbitrary changes of axis and repeated returns.
4. Remove that bound, completing the locally connected case.
5. Pass to general compact limits whose quotient walk has only
   axial exceptional visits, by expanding those visits.
6. Allow oscillatory visits on a simple quotient walk, including
   multiple approaches and simultaneous collinear contacts.
7. Allow a nonsimple quotient walk with finitely many oscillatory
   visits.
8. Allow arbitrary accumulation of such visits and conclude the
   compact theorem.

After the compact result, the remaining goal is a positive
constant independent of the diameter. The sections below are
proofs and reductions toward the first three steps.

Use [C](../compact/compact.md) with its Appendix W,
[G](../compact/straight-traversals.md#appendix-g-generic-cuts-in-a-compact-limit)
and [N](../compact/continuation.md). For now use the ordinary
walk $f$ of a locally connected compact collapse enclosing a fixed
disk. In particular $f$ is a uniform two-stage limit of Jordan
circuits, has no pauses, and every open time interval contains an
interval of unique visits on a free graph arc.

In cyclic order $A,B,P,C$ retain the initial time and the four
successive nonnegative gaps of sum one. The opposite pairs are $A,P$
and $B,C$. Impose midpoint and perpendicularity, with $\mathcal D$
the closed set of degeneracies where a diagonal vanishes. A **link**
is a connected second limit in positions and cyclic data of compact
connected first-limit families of positive placements, keeping N §2
records at the first limit. The positive lower bound may depend on
the stage. All second-limit positions are read on $f$.

## 1. One principal assignment

**Proposition.** Suppose each first-limit family lies on a single
principal assignment of G, allowed to change with the stage.
If the link $H$ contains a positive placement then $H\cap\mathcal D$
lies in one component of $\mathcal D$ when nonempty. In fact this
intersection has at most one point except possibly in the mixed
case. There its members can be joined inside $\mathcal D$ with each
slot still using its own projected time interval.

This is the locally connected version of the
finite-length argument[†](#ref-pure-links). No length bound,
multiplicity bound or exclusion of three rays is needed.

### Fixing supports and times

Assume $H$ contains a degeneration as well, so there is plane
motion. Pass to a fixed type. For every moving slot the support
is fixed after extraction by N §2, using W §5 on the contiguous
slot projection at the first limit. At least three slots move.
Two fixed adjacent positions would confine a moving slot to a
circle meeting its stabilized support in finitely many points.
Two fixed opposite positions would place the other two on one line,
impossible on nonlinear supports or on their two stabilized
distinct lines. One moving slot alone is impossible by midpoint.

Thus the entire assignment stabilizes. For parallels the last
height is determined by midpoint. A nonlinear conic specifies the
frame up to finitely many choices and a moving slot on the other
pair specifies its level. For a fan a pair of moving opposite
slots specifies the two axes and their intersection.

Each time projection is a point or a proper closed interval on
the circle since a line or conic branch cannot carry the whole
walk of winding one. On it $f$ is injective by N §2. Choose real
lifts there. The differences between the recorded gaps and the
lifted successive time differences are continuous integers on $H$,
hence fixed. Even at equal times the gaps are therefore determined
by the four positions.

On a single branch, if opposite slots coincide with the other
diagonal nonzero, their times differ by cyclic order. Their time
intervals are disjoint, since otherwise the union would still be
injective on that branch. Their images can therefore meet at just
this one position, by the unique free visits. This also covers a
constant slot.

### The four types

**Parallels.** After stabilization each opposite pair uses distinct
parallel lines, so neither diagonal can vanish.

**Two nonlinear levels.** Apply the one-degeneration argument of
[B VII §3](../compact/branching.md).
A nontotal coincidence $A=P=m$ is unique in position by the
branch observation. A total collision as well would put $m$ on
the other hyperbola although it is the midpoint of a nontrivial
chord on it. A coincidence of the other type would force transverse
traversals of the two conics at their branch intersection as in B.
The traversals have disjoint small time neighborhoods and cannot
be approximated uniformly by Jordan circuits. With only the first
type possible, $B,C$ are the two intersections of their conic
with the line through $m$ perpendicular to its quadratic gradient
there. The order is fixed since that diagonal never vanishes and
the gradient at the varying center never vanishes (the center is
a midpoint on one fixed branch of the first conic). If there are
only total collisions, the fixed branches intersect at most once.
Use the time and gap observation in either case.

**Mixed.** Rotate the labels so $A,P$ use the perpendicular axes
through $o$, and $B,C$ use the nonlinear level centered at $o$.
A total collision is impossible. If $B=C$ occurs, their common
position is unique by the branch observation. Its coordinates
determine $A,P$ by midpoint. The other type $A=P$ would require
$A=P=o$ and $B,C$ antipodal on opposite branches, impossible
as their branches are fixed and meet.

If only $A=P$ occurs, those two positions and times are fixed
at all degeneracies. Between two of them follow the intervening
branch arc for $B$ and its point reflection in $o$ for $C$.
Both arcs are in the respective projections by connectedness.
The inverse times are monotone along the arcs. Retain the gap
integers chosen above. Each gap depends affinely on just one of
the two varying times, so stays between its endpoint values.
Their sum remains one. This gives the promised connection inside
$\mathcal D$, which need not be inside $H$.

**Fan.** With $o$ as origin use $A=(2a,0)$ and $P=(0,2b)$.
The other two positions on the two diagonal lines are
$(a+b,a+b)$ and $(a-b,b-a)$ in some order by midpoint.
Both half-diagonals equal $\sqrt{a^2+b^2}$. Every degeneration
therefore has all four slots at $o$. Their times and gaps are
unique within $H$ even if $o$ has several visits on $f$.

### Consequence for signs

By [Matching](../matching/matching.md) and the sign construction
of C §2, $\mathcal D$ admits continuous alternating signs agreeing
with the full gaps. Fix **any** such choice. If connected families
on single assignments could meet shrinking neighborhoods of both
signs at arbitrarily late stages, a second limit would meet both.
It cannot lie entirely in $\mathcal D$ by connectedness, and cannot
leave it by the proposition. Odd-shift invariant positive components
at fixed stages are excluded by N §1. Hence N §1 and the cyclic
degree argument of C §2 force a link between opposite signs from
the network alternatives of G. This does not exclude a family
which leaves a principal assignment along an attached length
interval, even if it returns to the assignment later.

## 2. One mirror

### Straight arms at a center

The following reductions use collapse, without assuming that a
mirror has been chosen. A ray means a nondegenerate initial segment
at zero. Take two rays of $K$ with unit directions $e,v$ making
angle $0<\theta<\pi$.

**Sector restriction.** Sufficiently near zero, $K$ misses their
open sector if $\theta<\pi/2$. For $\theta\ge\pi/2$ only the
bisector is possible there. For $\theta\le\pi/2$ the image of $f$
near zero lies in the closed cone generated by $-e,-v$ apart from
finitely many rays. If there are three or more rays in $K$ at
zero, then $f$ near zero is a finite straight star.

To see the first assertion, take an interior pin at angle $\phi$
from $e$. At its height $h>0$ above the $e$ line choose the
point of the $v$ ray. Their abscissas in units of $h$ are
$k=\cot\phi$ and $l=\cot\theta$. If
$$
                    k-l>1,\qquad l+\sqrt{(k-l)^2-1}>0 ,
$$
shift both abscissas by the positive square root to put the other
two vertices on the $e$ ray. All three variable contacts lie on
short punctured genuine rays. The equal height test at $v$ is
transverse and the remaining equation in the common shift has
nonzero derivative, giving the forbidden degree as in S §1.
Uniform smallness follows since all coordinates are bounded by
a constant times the pin radius at fixed $\theta$.

For $\theta<\pi/2$ take the nearer bounding ray as $e$. Then
$k-l\ge1/\sin\theta>1$. For $\theta\ge\pi/2$ and
$\phi<\theta/2$ one has $k>0$ and $k^2-2kl>1$ by
$\cot(2\phi)>\cot\theta$. This proves the first assertion.

For the second assertion the right angle is
the right angle lemma[†](#ref-right-angle). Suppose
$c=e\cdot v>0$ and consider $A=xe-sv$ with $x,s>0$.
Here $x<2cs$ is impossible even in $K$. In the preceding
construction now use $v$ as base and $xe$ as the other contact.
The shift along $v$ is $\sqrt{s^2-x^2(1-c^2)}>|s-cx|$.

Suppose $x>2cs$ occurs arbitrarily near zero on $f$. By
compactness in time there is a short path from zero to such a
position, contained in the small test neighborhood. Start at
the last zero. All intermediate positions stay in $x,s>0$:
the boundary $x=0,\ s>0$ cannot be approached by the inequality
just proved, and $s=0,\ x>0$ belongs to a locally pure ray.
If equality $x=2cs$ separates a portion of the path, it too is
a ray when present all the way to zero. More directly choose a
point on this path at the first attainment of a small $s>0$.
If its $x$ equals $2cs$ at every sufficiently small such level
then this ray is in $K$, so by local purity all sufficiently
short paths starting there stay on it until leaving a fixed
disk. Hence for a path chosen sufficiently small we may arrange
$x>2cs$ at this first attainment.

Fix this pin and let $B=ue-tv$ run from zero to the first $u=x$.
Then $t<s$. The midpoint outputs are
$$
               P=(s-t)v,\qquad C=(x-u)e.
$$
The remaining scalar $-(P-A)\cdot(C-B)$ is
$$
      x^2-2xu-2st+t^2+2c\big(u(2s-t)-x(s-t)\big).
$$
It starts at $x(x-2cs)>0$ and ends at
$-x(x-2cs)-t(2s-t)<0$. Trim just before the latter end so
both rays have positive margin. Both diagonals are nonzero at
roots, since $x>0$ and $B=C$ would require $t=0$ away from
the start. As in the right angle lemma, vary the pin on a
short genuine passage, using genuine traversals on the two
rays. Odd degree through this passage gives a connected
positive first-limit family. Only $B$ can carry a gate, hence
it is fixed. A mirror with $B,C$ fixed would put $A$ on the
$v$ line, impossible. A mirror with $B,C$ on the $e$ line
would require $t=0$ and $x=2cs$. On a principal assignment
all three nongate slots move. Their two adjacent lines
therefore force a fan with $\theta=\pi/4$ and $A$ on the
perpendicular to $v$ through zero. This gives $s=cx$ and
again $x=2cs$. All exclusions have slack for the short
varying pin. Interchange the rays for the other adjacent
sector. This proves the cone statement.

Finally take three rays. An antipodal pair gives a finite star
by [J §1](../compact/junctions.md). If the three directions
lie in an open semicircle, the middle bisects the extremes by
the first assertion. Apply the cone statement to each consecutive
pair. The two allowed opposite cones intersect in just one ray.
Otherwise the three open sectors have angles less than $\pi$
and the first assertion applies to each. In all cases the image
of $f$ sufficiently near zero is confined to finitely many rays.
Shorten once more to retain just those used down to zero, using
compactness in time. On this star a return would repeat a ray
interval, so visits at zero pair the used rays. In particular
their number is even.

### An integer test at one center

Fix any position $m$ of $f$ with at least two visits. Translate it
to zero. Use $\mathcal D_0$ for the degeneracies centered here.
Put $E=f^{-1}(0)$ and call the closures of the complementary time
intervals excursions. The following sign test allows reflections in
arbitrarily many lines through zero.

First give an integer weight $w(I)$ to each excursion $I$, zero
except on finitely many excursions, with total $W\ne0$. Require
$$
                      w(I)+\sigma w(J)=0                     \tag{1}
$$
whenever the two passages on $I,J$ are matched by a line reflection
through zero, with $\sigma=1$ for a matching preserving time order
and $\sigma=-1$ for a reversing one.

**Existence of weights.** For the moment use real weights. For a
small $r>0$ integrate the winding of each excursion over $|z|>r$.
Only finitely many excursions can reach this radius by uniform
continuity. These integrals are well defined, even when the walk
has infinite length. Its image has area zero by
[uniform porosity](../compact/limits.md).
For a winding bound approximate by the simple stage circuits
from W. On the corresponding time interval the ends are in the
disk of radius $r/3$. Close inside that disk. Each portion
outside this disk reaching radius $r$ closes by a chord to a
simple circuit, contributing at most one in absolute value.
Their number is bounded independently of the late approximation
by uniform convergence. We can use polygonal circuits so there
are finitely many other portions, which contribute nothing.
Replacing portions by chords leaves a loop in the disk.
Passing to the limit proves the bound off the image.

The weights satisfy (1) since a line reflection reverses winding.
Their sum is positive: at each point of integration off the image
the windings sum to that of $f$, by contracting the rest inside
the radius-$r$ disk. This winding is nonnegative and equals one
on a fixed disk away from zero for small $r$. The finitely many
variables satisfy rational homogeneous equations, even if the same
equation occurs many times. Approximate in their solution space by
a rational vector of positive total and clear denominators.

**An extension on point-reflected pairs.** Use
$$
 \Sigma=\{(s,t):f(s)=-f(t),\ \text{both closed complementary
 time arcs between them meet }E\},
$$
including every pair in $E^2$. This is compact. Every pair in a
degeneracy at zero belongs to it. Each component of $\Sigma$
meets $E^2$ at most once. To see this let $C$ be a component
meeting $E^2$. Every component of $C\setminus E^2$ has closure
meeting $E^2$ by boundary bumping. Its closure lies in a product
of two distinct closed excursions. In this product every
nondegenerate continuum of matched pairs is the graph of a
monotone homeomorphism between its projections by C §2. Thus
two different contacts in $E^2$ would match both entire
excursions by point reflection, excluded by Matching.

Retract each such component to its attaching pair, fixing
$C\cap E^2$. This is continuous. For a sequence of components
whose closures have diameters tending to zero it is immediate.
Otherwise pass to a Hausdorff limit of the closures with diameter
bounded below. Both excursion intervals can be taken fixed:
a shrinking projection forces the other to shrink by the relation
and absence of pauses. In this fixed product the limit is a
continuum with just one attaching pair, which must also be the
attachment of any component it meets off $E^2$, by applying the
same argument to their union with the closure of that component.
The image of the retraction is connected and lies in $E^2$,
which is totally disconnected. This proves the claim.

On real lifts of $E$ let $H$ count the weights passed in positive
time, putting each weight at one interior point of its excursion.
Then $H$ is continuous there and $H(t+1)=H(t)+W$. On lifts of
$\Sigma$ there is a continuous symmetric integer function $L$ with
$$
 L(s+i,t+j)=L(s,t)+(i+j)W,\qquad
 L(s,t)=H(s)+H(t)\quad ((s,t)\bmod1\in E^2).                \tag{2}
$$
Indeed each component misses a time in each projection, since
$E$ has at least two points. Cut the two time circles there.
In these charts the required integer on $E^2$ is constant near
the component, or the component misses $E^2$ altogether. Take a
clopen neighborhood retaining these properties, by compact
component separation. A finite clopen refinement gives $L$ using
the chosen lifts and extending by the translation rule. To impose
symmetry one may take the smaller of the two exchanged values.

**Signs.** Lift the times to $a\le b\le p\le c\le a+1$ using
the gaps. Put $U=L(a,p)$ and $V=L(b,c)$. The pair $(U,V)$
is well defined modulo simultaneous addition of $2W$.
Cyclic shift sends it to
$$
                         (V,U+W).
$$
The integer $2(U-V)+W$ reverses sign. At full gaps numbered
$1,2,3,4$ its respective values are $-W,W,-W,W$.
Use its sign, normalized to the prescribed full gaps, when nonzero.
At zero use $U+V\bmod 4W$, which increases by $W$ on cyclic
shift, and alternate on each of the four-element orbits. This
gives continuous alternating signs on $\mathcal D_0$.

These signs have the following additional invariance. Allow a pair
of opposite slots at zero to travel together between visits to zero
along two time intervals related by a monotone homeomorphism and
a line reflection through zero. The other pair may simultaneously
move continuously as a pair in $\Sigma$, retaining the prescribed
lifts of all four slots. The endpoint signs agree. Indeed the
increments in the two copies of $H$ sum to zero by (1), counting
the whole matched excursions regardless of time orientation. The
other value of $L$ is constant along the lifted path. This
argument uses no length bound and no bound on the number of
visits in the matched intervals.

### Centered mirror continua

Here is a precise application. We consider continua of cyclic data
whose positions on $f$ have the following form in some orthonormal
frame, after a cyclic permutation:
$$
 A=(-X,Y),\quad P=(X,Y),\quad B=(0,Y-k),\quad C=(0,Y+k),
                       \qquad X,k\ge0.                       \tag{3}
$$
There is at least one positive member. Require **all degeneracies**
of the continuum to have the same center $m=0$. The frame may
change from one continuum to another. This is a condition on the
interpolated continuum, not yet a consequence of the gate
classification.

**Reduction to pairs.** Each of the four time projections is a
proper closed interval or a point. For the two reflected slots this
uses the two open sides at a positive member. Choose lifts there,
with constant integer corrections giving the recorded gaps.
In particular a single-visit $m$ allows at most one degeneration.
We assume below that there are at least two visits.

On the two vertical time projections $f$ is injective. On the
reflected projections the connected correspondence is a monotone
homeomorphism or both slots are constant, by C §2 with a line
reflection in place of point reflection.

* Between any two $X=0$ states the reflected slots travel between
  visits to zero in matched intervals. The supported slots can
  be interpolated by varying $k$ linearly on their vertical
  projections, keeping their sum zero. This path belongs to
  $\Sigma$ since its interior stays in the two different
  excursions of any nontotal end. Thus the integer test gives
  identical signs.

* If there is a $k=0$ state, both vertical tracks contain zero.
  They cannot extend onto the same ray. Otherwise the two time
  intervals meet by uniqueness inside straight traversals, and
  their union is a single injective traversal. At any positive
  member one reflected slot would have to lie between the two
  supported slots on that traversal, which is impossible.
  Thus at every member $2Y$ belongs to the union of the two
  tracks. All $k=0$ states have the same two supported times.
  To compare one of them with another degeneration, again take
  the matched reflected intervals. For the vertical slots either
  retain those times or use the preceding interpolation to $k=0$.
  On the matched intervals the positions have equal norm and
  their sum is on a vertical segment of $f$ from zero. Nonzero
  paired positions lie in different excursions. Indeed any
  piece between successive zero hits uses whole excursions in
  opposite open half-planes. A piece reaching a nonzero end
  uses the two distinct excursions at that degeneration.

Consequently the integer test still works if (2) holds on the
following enlarged compact set $\Sigma^*$. Keep the same time-arc
condition and allow, in addition to point reflection, any reflection
across a line through zero on which $f$ traverses a segment from
zero to the sum of the two positions. Only genuine nonzero sums
need be added. Such lines are finite in number by C §9a.
Take closed maximal ray lengths of the walk here. In particular
when there are **no straight rays on $f$ at the center**, (2)
already suffices, simultaneously for all mirror directions.

**One ray.** Suppose the walk has just one ray at the center,
of direction $e$. Choose a mark $q$ inside a short pure part of
it with $-q$ absent from the walk. Such choices exist arbitrarily
near zero since otherwise the walk would traverse the opposite
ray by purity and compactness. Use the parity of the gap
containing its unique time. No degeneration can use it. In a
comparison with a $k=0$ state the mirror line contains the ray,
so no matched reflected slot can cross the mark: an axis contact
there would be a degeneration away from zero. In a comparison
between $X=0$ states a matched excursion containing the mark
would give a second ray by reflection, since it contains the
entire germ back to zero. Thus the sign works for all (3).

**Two nonopposite rays.** Suppose the walk has exactly two rays
$e,v$ at zero with angle $\theta<\pi$. We claim that every
component of $\Sigma^*$ meeting $E^2$ is a singleton. This gives
(2) there by the same clopen construction.

First, in a small punctured neighborhood of zero there are no
extra pairs in $\Sigma^*$ beyond point reflection. For
$\theta>\pi/2$, two distinct points reflected in the $e$ line
with sum a positive multiple of $e$ would put one of them in
the open sector between the rays. Only the bisector is possible,
and the walk has no third ray. The same holds for $v$.
In using an isolated possible direction here, infinitely many
hits approaching zero force a ray: take short time paths from
zero confined to the neighborhood and use the angular separation
from all other permitted directions. Coincidence on a ray is
impossible by the time-arc condition and uniqueness.

For $\theta\le\pi/2$, by the sector restriction the walk locally
uses only the two given rays and the opposite cone. The other
possible rays outside that cone are isolated directions and hence
absent after shortening. Two points in the opposite cone cannot
sum to a positive multiple of $e$ or $v$. A point on one given
ray reflected in the other with positive sum would give one of
the excluded isolated directions (or coincide on the mirror).

It remains to exclude a point-reflected pair of short passages
starting at zero. If one meets a given short ray, it follows it
all the way back by local purity, forcing an opposite ray.
Otherwise for $\theta\le\pi/2$ both would lie in the opposite
cone, impossible. For $\theta>\pi/2$ the open positive cone is
absent after shortening, so the two passages must lie in the two
open adjacent sectors. But the pin test above applies unchanged
to a whole initial passage in $x,s>0$ when $c<0$. Here $x>2cs$
is automatic and the possible fan angle $3\pi/4$ would again
require $s=cx$. This excludes the last possibility.

Indeed if a component of $\Sigma^*$ joins $E^2$ to any other
pair, take a subcontinuum reaching from $E^2$ to a small
positive radius, confined below it. Boundary bumping off $E^2$
now gives a nonconstant match by point reflection starting
at zero, by the product-of-excursions argument above. This
proves the claim.

### The supported pair at a finite star

We can exclude countably many positions on each listed line from
the gate choices in W. The centers of stars with at least three
rays are countable, being intersections of listed lines. On a
listed line through any of these centers exclude each gate for
which the perpendicular through the midpoint of the gate and
center carries a segment in $K$.

Suppose the walk locally uses $2n$ straight rays with $n=2$ or $3$,
each traversed once, paired at the $n$ visits to zero. We explain
how to apply (3) to the aligned mirror continuum of
[the attachment argument](attachments.md) §3
for G alternative 3. Here we still require all its degeneracies
to have center zero, and consider only those degeneracies in
the aligned continuum. We retain the individual time projection
bounds in that construction. We do not assume there are finitely
many other stars or repeated positions on the walk.

**A short supported slot.** Suppose the aligned continuum contains
a state with $k=0$, so that $B,C$ have two distinct visits to
zero there. If the vertical track of $C$ extends up from zero,
that visit has the upward germ. Suppose $K$ itself is locally a
finite star, with each of its vertical rays used by $f$. Unless the visit of $B$ uses the
downward ray, the aligned degeneracies in the continuum are
identical. Interchanges and sign changes are allowed.

At the first limit $C$ traverses a short inner interval of
the upward track at all sufficiently late stages. Indeed follow
its projected times through that interval with slack at both
ends, using uniform convergence and local purity. Thus the
axis at the first limit is this very line: it tends in direction
to vertical, and the perpendicular segments in N §5 cannot
supply this interval since their nontrivial supports are countable.
The $B$ projection in the limiting link is injective in the
vertical line with horizontal segments attached. If its time at
zero uses neither vertical ray, the only vertical position on
it is zero. Otherwise the path between two vertical positions
would contain a vertical interval from zero by the tree property,
and by injectivity it would follow that interval. Consequently
all the first-limit aligned $B$ positions approach this visit.

In fact at every sufficiently late fixed stage **all the aligned
$B$ positions are zero**. To see this, a short window around a
visit with a used ray has first-limit support containing the
whole short ray down to zero. Fix an inner point and a point
on the other incident ray. The support between them at each
sufficiently late stage connects the corresponding neighborhoods
inside a small ball. Purity forces passage through the entire
short ray by connectedness. At a different visit, a first-limit
position anywhere on that punctured ray similarly forces a
shared free subarc. This contradicts W §4 on the two disjoint
windows, even if that subarc would shrink to zero in the second
limit. The argument uses only purity of the punctured ray, with
a point off it on the other side in time.

At a fixed such stage consider the compact set of the exact
direction tuples. The values
$$
                           Q=X^2-Y^2
$$
on this set form a connected set. In fact on a bridge between
marks the assignment has vertical origin $(0,t)$. At each
aligned witness one supported slot is the origin. If $t=0$,
$Q$ is the fixed level of the reflected pair. Otherwise $C$
is the origin at both ends, $Y=t/2$ and $X$ is again determined
by the level. This applies also to limiting bridges at the fixed
stage by the interpolation proof of N §3. Thus a separation of
the values would contradict N §1.

But $B=0$ is not a gate. A gate at a reflected slot determines
$Q$. At a gate $C=(0,2Y)$ the horizontal at $Y$ carries no
interval in $K$, by imposing this countable exclusion for gates
on listed lines and all enumerated centers. The possible $Q$
values at this gate are compact nowhere dense, since $X>0$.
There are finitely many gates. Hence $Q$ is constant and remains
constant on the interpolated continuum in the second limit
by the same bridge identities. More explicitly in the bridge
principle of N §3 use the extra closed conditions $B=0$ and
$X^2-Y^2=Q$. At any interpolation changing $C$ the origin is
zero and $B$ stays fixed. The other interpolations are constant.

Since $B=0$, a degeneration with $k=0$ has $Y=0$ and gives
$Q\ge0$, whereas one with $X=0$ can then only be total.
All degenerate positions are fixed. Their times are fixed too,
by injectivity of the supported projections and of the
reflected projections on their hyperbola branches or lines.
The gap offsets finish the proof.

**A graph of total collisions.** There are only $n$ excursions
at zero. If two degeneracies of (3) have $X=0<k$, the times
of $A,P$ cannot change between them. In fact $B,C$ stay, at
the two ends, in the same respective excursions by their vertical
tracks. Vary their ordinates by the antipodal interpolation.
The two intervening arcs from $B$ to $C$ and back thus contain
the same lists of zero visits at both ends. If one of $A,P$
changes its zero visit the other changes too by the monotone
correspondence and the no-pause property. This needs at least
four visits. Thus these degeneracies are joined inside
$\mathcal D_0$ by the vertical interpolation.

For a comparison involving $k=0$ keep $b,c$ at their two
fixed visits. An $X=0<k$ end first reduces to a total collision
by the same interpolation down to zero at fixed $a,p$. Weak
cyclic order holds up to that end by distinctness until then.
Between the resulting states the matched $A,P$ intervals can
be taken in the two complementary arcs between $b,c$. Indeed
the end times are there on the same lifts, and we interpolate
the times monotonically. Allow point reflection at all times,
and for any possible mirror allow line reflection with the sum
on the union of the two straight tracks from those visits,
as above. Use **only the mirrors possible with those fixed visits**
here. We can enlarge any allowed ray to its maximal traversal.

This gives a finite graph on the cyclic total collisions.
For each fixed pair of distinct opposite visits, cut the
complementary arcs at the visits to zero and take each product
of closed excursions. Join two corners if they lie in a common
component of the allowed relation in that product. It suffices
to give alternating signs on the total collisions constant on
these edges and satisfying the full gaps. Indeed on each product
extend by clopen separation, since its prescribed sets of corners
miss common components. These extensions can be made equivariant:
the fixed slot pair and its two different visits distinguish
the charts from their nontrivial cyclic shifts. Charts of the
same type overlap only in total collisions, by equality of
the two radii. Restriction to the actual degeneracies gives
the desired signs, including continuity at totals by finite
pasting. A total not lying in such a chart has no constraint
from it.

**Four rays with no opposite pair.** In this case there is no
edge. To check the hypotheses, the four directions cannot lie
in an open semicircle by the sector restriction, and no gap
is $\pi$. Thus $K$ is locally a finite star by applying that
restriction between each two consecutive directions. Of the
four sums of consecutive gaps exactly two are less than $\pi$
and they are consecutive, since opposite sums add to $2\pi$.
The gaps are therefore $g,g,g,2\pi-3g$ in cyclic order with
$\pi/3<g<\pi/2$. Any extra ray of $K$ would bisect the last gap.
The three-ray restriction then requires all five gaps to agree:
a half of the last gap plus $g$ is less than $\pi$. Thus there
are no perpendiculars or opposite rays even in $K$. The short
supported slot result forbids every mirror motion at $k=0$.
For point reflection alone there is no edge by Matching.

**An unused direction in a regular hexagon.** The short supported
slot result also holds if $K$ is locally a regular six-ray star
and one of the two vertical directions is unused. In fact every
visit to zero on $f$ uses adjacent rays, and the first-limit stage
passage of this visit has no nonzero positions on other rays,
in a sufficiently small fixed window. This is precisely the last
two arguments of S Appendix R. For clarity, use a fixed outer
scale as there. Between the two small nonzero ends of the visit
a sufficiently late stage supplies a finite chain of genuine
passages joined at nonzero gates. Consecutive nonzero labels
on any one passage are equal or neighboring rays by (R).
Two different edges of this chain meeting a common ray would
give two adjacent turns, impossible by S. A limiting nonzero
position on an additional ray inside a passage gives the same
conclusion, by inserting this position among the labels.
Thus the whole chain stays on the two rays. At a visit missing
both vertical directions the short supported slot proof now
works with $B=0$, which is not a gate.

**Four rays with two on one side of a line.** If the walk has
both rays of a line and two off-line rays in the same open
half-plane, J §1 puts the four directions at
$0,60,120,180$ degrees. Any extra directions in $K$ are among
$240,300$. At least one of the mirror lines $60,120$ is forbidden
for motions with $k=0$. If an opposite direction is missing in
$K$, apply the short supported slot result to that line. If both
are present apply the regular hexagon argument. The line
$0,180$ contributes no extra pair of rays near zero. With just
one possible line among $60,120$, at most two edges of ray
directions are possible near zero: the opposite pair $0,180$
and one of $0,120$ or $60,180$. In particular one ray cannot be
matched at all.

Use the parity of the gap containing a mark on the latter ray
sufficiently near zero. It cannot be used in the charts by the
local star of the walk and equality of the radii. It is also
unavailable in $\mathcal D_0$.

### Six rays

If six rays are used, they are equally spaced and are all of
$K$ near zero. Indeed an antipodal pair gives this by J §1.
Without an antipodal pair a pair of successive gaps with sum
greater than $\pi$ leaves four gaps totaling less than $\pi$,
impossible by the sector restriction. If every successive
sum is smaller than $\pi$, all gaps are equal.

Label the rays $0,\ldots,5$ cyclically, with the visits
$U=(0,1), V=(2,3), W=(4,5)$ in this time order and the
outgoing rays $1,3,5$. This follows from the adjacent-turn
argument and noncrossing, reversing the angular convention
as needed. More explicitly the outside portions of the walk
pair the six ray ends without crossings. Cut the stage Jordan
curves at a small circle using a short reserve on each ray.
The three passages outside the circle stay outside after
trimming at the last and first boundary hits, by uniform
convergence and absence of other visits near zero. Their
pairing is noncrossing also in this exterior disk on the sphere.
It cannot contain one of the local pairs since the two pairings
make a single circuit. Nor can it contain a diameter, since
the remaining two pairs would then include a local pair.
Thus the excursion pairs are $1,2$ and $3,4$ and $5,0$.

For the two fixed visits $U,V$, only the mirror $0,3$ can act,
by the short supported slot result. In the graph above one
moving slot uses $I=[U,V]$, the other one of the excursions
$J$ on the complementary arc. Near the corners the paired rays
can only be
$$
           1,4\quad\text{or}\quad2,5 \quad
           \text{by point reflection},\qquad
           1,5\quad\text{or}\quad2,4\quad
           \text{by the mirror}.
$$
Thus any nontrivial edge here moves the first slot from $U$ to
$V$ while the second starts and ends at $W$. On the total
collisions it replaces a duplicate $U$ by a duplicate $V$ among
the three distinct visits. The same description holds cyclically.

If one of the three replacements is impossible, sign the totals
by the parity of the gap containing a mark in the corresponding
excursion. For every other edge this mark stays in the same gap:
the moving slot passes a different excursion and the other
slot returns to the same visit, on the specified lifts. Thus
suppose all three replacements can be made.

**A product crossing.** Use coordinates with the $0,3$ axis
vertical and the bisector of $1,2$ the positive horizontal.
In $I\times J$ there is then a compact connected set joining
$(U,W)$ to $(V,W)$, using
$$
                (x,y),\quad (-x,v),\qquad |y|=|v|.
$$
When $y=v\ne0$ the vertical segment to $2y$ is traversed on
$f$. The second coordinate uses the same end of $J$ in both
corners. Let $L_j$ be the maximal initial traversal length on
ray $j$ from zero.

At the first corner a match must continue along the two
initial rays up to their full lengths, which therefore agree.
Here are details to exclude an earlier exit. Near the corner
the relation in the product is just the diagonal in the two
radial parameters. Continue up to the lesser of the two
lengths. If one ray continued farther, near this end its time
would still be in an open straight interval. Hence the other
slot would have to stay on its ray as well by the folded
relation and nonzero coordinates. A return along its straight
germ would repeat an interval, and more generally nearby returns
to that same ray could be separated from the initial interval
unless the ray continued. Indeed the closed set of times on
that ray, if it does not contain any further interval from
the end, has complementary times arbitrarily close to the end.
Cut at one of them and at a slightly later radius on the other
ray to separate the corner in the product. More explicitly,
take a rectangle of initial times, extending on the
longer ray to a radius strictly past the shorter length, and on
the shorter ray just past its end to such a complementary time,
keeping its maximum radius below the longer cutoff. Neither
outer side has a match. This contradicts connectedness.

Doing this at both ends gives $L_1=L_2=L_j$ where $j$ is the
ray of $J$ at $W$, either $4$ or $5$. The other two
replacements give the same conclusion cyclically. Thus within
each excursion both lengths agree and each excursion has the
length of at least one other. All six lengths are one number $L$.

We claim every point of $I$ satisfies $|y|\le L/2$.
Otherwise use any open component of $|y|>L/2$ on $I$.
Throughout that region the only possible relation is point
reflection, and $|y|$ agrees on both slots. The component must
be traversed with a unique partner component on $J$, in a fixed
order. This is impossible since the first slot crosses it and
the second has zero net travel. For precision, give this
component weight one, and its whole point-reflected match on
$J$, if present, weight minus the order sign. Two different
matches would repeat an arc. On the closed pairs of times with
$|y|\le L/2$ count the total weight passed in the two time
intervals from their left ends. This extends to a continuous
integer function on the relation. In each product of closed
excursions above the threshold a component connecting different
corners must match both full intervals by C §2, so use clopen
separation. Against shrinking intervals the matched part of
a weighted interval stays arbitrarily close to its ends since
the excess over threshold agrees, so use the corresponding
constant end counts. Only finitely many products involving
a weight remain. This is the same extension as in
[the vertical argument](vertical-center.md) §1.
The two corner counts differ by one, a contradiction.

Apply this bound cyclically on the three excursions. On $I$
some nonzero point lies on the horizontal by the opposite
ordinate signs of rays $1,2$. Its partner on $J$ is its
negative. The angle to the horizontal line of the comparison
for $J$ is $60$ degrees. Hence the common radius $R$ satisfies
$$
                         R\le L/\sqrt3 .
$$
But this gives a point on a bisector between consecutive rays
of the star, excluded as follows.

**Bisector clearance.** Let $K$ contain the six rays to length
$L$. Use the sector test above on a putative bisector point of
positive radius $R\le L/\sqrt3$, and throughout a small open
neighborhood of that point. Take either bounding ray as base.
Write the pin as $(u,\sqrt3 v)$, with the other bounding contact
$(v,\sqrt3 v)$. The two shifts on the base line are
$$
              \pm d,\qquad d=\sqrt{(u-v)^2-3v^2}>0.
$$
Both signs may be used because we have the full base line to
radius $L$ on both sides. At the bisector $u=3v$, $d=v$,
and the largest of all contact radii is $2R/\sqrt3<L$.

By C Theorem 5 only finitely many positions on the three
inner straight intervals are exceptions to genuine traversal.
Include zero among them. Unless $v$ has one of finitely many
values, one of $u+d,v+d$ and one of $u-d,v-d$ must be
exceptional abscissas, since otherwise the three genuine
contacts and the pin give the forbidden degree. Each such
pair determines only finitely many $(u,v)$. For two contacts
from the same variable this follows directly from the quadratic
for $d$. In the mixed case $u+v=s$ is fixed and either $u+d$
or $u-d$ is fixed at $a$. Substitution gives
$$
                  (a-s+v)^2=s^2-4sv+v^2 ,
$$
not an identity since $s>0$. Thus locally the pins of $K$
all lie on finitely many parallels to the base or at finitely
many points. Using the other bounding ray leaves only finitely
many points in that neighborhood, impossible by connectedness.
This rules out the three replacements together and proves the
sign assertion for six rays.

### Four rays with just one antipodal pair

It remains in this case to deal with the two other rays on
opposite sides of the line. Write the antipodal directions as
$0,\pi$. By J §1, after choosing the sign of the axis, the
other two directions are $\theta,-\theta$ where
$\pi/4\le\theta<\pi/2$. The lower bound also follows by
applying the sector restriction to the two oblique rays.
The two excursion intervals each have one axial and one
oblique germ. Indeed the local turns and the two outside
passages give complementary noncrossing pairings of the four
rays as in the six-ray argument.

We use [the vertical argument](vertical-center.md),
denoted by V in the citations below. There S means point
reflection and V as a type of match means reflection across
the vertical. We record a straight-pin version of its comparison.

**Oblique pin.** In the coordinates of V §3 suppose the vertical
has at least its positive germ in $K$ and $K$ has a ray
$C=(u,\lambda u)$ with $u>0$ and $0<\lambda<\infty$. Put
$p=\lambda+\sqrt{1+\lambda^2}$ and $n=-1/p$. On an S passage
with $x>0$, $0\le y<px$, the function $h$ of V §5 is monotone.
Here and in the comparison of V §7 one may use the oblique ray
for the small pins, provided both vertical germs are available
if the required vertical ordinates can have either sign.

Indeed, on a compact inner S test the slope of $AP$ at limiting
roots as the pin shrinks stays strictly between $n$ and $p$.
This follows from equality of $x,Q$ there and the common weak
sign of the heights. The same holds for the extra tests near
the largest change of type in V §7: when either position is
close to the horizontal at positive abscissa both absolute
heights are small, and the slope is close to zero. The
clearances for the vertical position are exactly those of
V §§5,7. In particular it is positive in the S test. For
each small fixed pin an odd degree would persist over a
short interval of pins. Use genuine crossings in both short
slots and apply N and G to a spanning family. An assignment
with a gate at either long slot cannot carry the oblique pair
of moving short slots, neither parallel nor perpendicular.
In detail a nonconstant one-gate principal piece moves the
three nongate slots. With both long positions gated there
are only finitely many possibilities for the short positions
by midpoint. On a mirror with $B,C$ supported, fixing either
long position also fixes its opposite and hence $B,C$.
For a mirror carrying $A,P$, a moving $C$ interval would
require reflection of the vertical onto the pin line, so
the mirror slope $z$ satisfies $(z^2-1)/(2z)=\lambda$.
These are precisely the two excluded slopes. There are
finitely many axes in G, so the short pin cannot vary.
Equivalently one can use the one-gate classification of
G §5 on each gate fiber and the finite incidence argument
of G §6. This gives the even degree used in V §§4–5,
proving the monotonicity and the stated variant.

**Up to $60$ degrees.** Suppose $\theta\le\pi/3$ and a component
joins different corners in the graph construction. One excursion
is crossed. Read it from its axial germ. At this corner the
matching is forced by point reflection: a reflection carrying
direction zero to another available direction with sum pointing
along a used ray would need a ray at $2\theta$ or $-2\theta$.
From direction $\pi$ the only possible extra match is at
$\theta=\pi/3$, but its sum would point along the unused
half of an oblique line. Thus the second slot also starts
on the opposite axial germ. If necessary negate the paired
positions on this S part, or use the other slot, so that the
passage studied starts in direction zero.

Stop the first excursion at the first angle
$\delta=\pm\theta/2$ from its axial germ. It must reach this
boundary by its other end. Until then S cannot change to any
allowed line reflection. Their agreement away from zero would
require a perpendicular to one of the three available lines
at angular distance at least $\pi/2-\theta\ge\theta/2$.
For a connected-set formulation, cut the product at any
earlier positive time on the first excursion. The component
of the starting corner in this strip reaches the time cut
by boundary bumping. S is relatively open as well as closed
on it, including at the zero end since the other excursion
has just one axial germ and the corner is forced.
The matched intervals therefore follow by C §2.

Reflect angles if necessary to take the reached angle
$+\theta/2$. Use the ray at $\theta$ as the positive vertical,
with positive abscissas toward direction zero, and the ray at
zero angle as the oblique pin. The angle of the S passage from
this vertical stays between $\theta/2$ and $3\theta/2$, strictly
until the last end. Thus $x>0,\ y\ge0$ and $y/x<p$ with
$\lambda=\cot\theta$ and $p=\cot(\theta/2)$. But $h$ tends to
zero both at the initial origin and at the bisector at the
last end, while positive in between. This contradicts
monotonicity.

**Above $60$ degrees.** Here there are no other rays even in
$K$, by J §1. By the short supported slot result only the
axial line can give nontrivial transitions. Apply V §§1–2 in
the product of the two excursions, taking the axial line as
vertical. Each excursion has a vertical germ, so its crossing
forces the S passage between axes and the ordered pairing of
the full excursions exactly as there. At the vertical germs
the time orientations agree, since the four incoming and
outgoing rays alternate. Thus the pairing preserves order
on the two intervals in the original walk, and the winding
comparison there uses the winding of $f$ itself.

After the S normalization in V §2, one may negate both
coordinates to make the two oblique rays point upward:
this retains positive heights at right-hand S positions.
Use their positive-abscissa ray as pin, with
$\lambda=\cot\theta$. V §§5–7 now give the contradiction.
The only change is the oblique pin test just proved.
In particular no estimate of the regularity of the walk
at zero from V §4 is required. This completes the case
with one antipodal pair.

### A cross with terminal conic arcs

Suppose the four rays used on the walk are the two coordinate
axes. The following argument allows both mirror lines and **all
terminal arcs of the supported collision type** in
[the attachment argument](attachments.md) §3.
It uses [V, Appendix P](vertical-center.md) up through
its ordinary-level lemma, with a change of boundary test. We
do not need an ordered matching of the two excursions.

Use the product of the two closed excursions at zero. Each has
one horizontal and one vertical germ. Indeed the four germs must
be paired without crossing at the two visits, and also outside a
small disk, by approximation by Jordan circuits. These pairings
differ since there is one circuit. Write S for point reflection.
Allow S and the two line reflections with the segment condition
in $\Sigma^*$. Put $Q=x^2-y^2$. Also allow the following pairs,
with reflections in the axes, exchange of slots and interchange
of coordinates permitted:
$$
    (\sqrt{q+Y^2},Y),\quad(-\sqrt{q+h^2},h),
    \qquad -h\le Y\le h,\quad h>0,\quad q>0.                \tag{4}
$$
Require that the first time belong to a traversal of the entire
indicated conic arc, and that the positive vertical germ be
traversed up to $2h$. Take the closure of these pairs in the
product. All rules preserve $Q$.

**Claim.** No component connects different corners. In particular
this gives the signs on the graph of total collisions.

First note some details on closure. The walk is locally just
the four rays at zero. Thus the vertex $(\sqrt q,0)$ of any
arc in (4) stays a fixed distance away from zero: for smaller
positive $q$ it would be an interior straight position with
unique visit, impossible. If $h$ goes to zero, (4) adds
only S in the limit. Otherwise a limiting traversal gives the
same rule by compactness, using injectivity on the branch.
The compactness for ordinary reflections is as in V. Near any
corner there is only S, since points on the four short rays in
different excursions cannot be paired by any other rule except
when it agrees with S.

Suppose a component connects corners. It must cross both
excursions. In fact the germ in one coordinate at a corner
determines the opposite germ in the other. A corner with
incompatible germs is isolated. The two maximal horizontal
lengths must agree, say at $a$, and the vertical ones likewise
at $b$. For example follow the two horizontal germs from the
corner to their shorter tip. At each inner time the only match
is the opposite time there. A coincident position is excluded
by uniqueness, and a horizontal position in (4) would need a
conic traversal through it. If one tip is shorter, the opposite
position there still has a time neighborhood on the horizontal.
Hence in a neighborhood of the terminal pair the match would
still have to be along the horizontal. Indeed for (4) with
coordinates exchanged the common $Q$ would be negative, and
for positive $Q$ the only horizontal position on a nontrivial
cap is a through vertex. Thus the initial matching up to the
shorter tip is relatively open and closed, impossible.

**Ordinary levels.** In either order of the axes, at all
positive $q$ off a countable set, for any two walk positions
write
$$
 A=(x,Y),\quad P=(-u,v),\quad x,u>0,\qquad s=x-u,\quad d=Y+v.
$$
Then
$$
       Q(A)=Q(P)=q,\quad |s|<a,\quad |d|<b
                 \quad\Longrightarrow\quad |Y|=|v| .       \tag{5}
$$
This is V, P2. Its assumption $a\ge b$ is used there only to
infer $|s|<a$ from $|s|<|d|<b$. Here we impose both bounds.
We use its gate choices throughout and also omit local extremal
values and all levels containing intervals in $K$. In particular
the ends of a time excursion strictly above an ordinary level
are approached by lower values from outside.

**Two boundary tests.** Take two time passages $A,P$ as in
(5), on both of which $Q$ equals the same ordinary $q>0$ at
the ends and is strictly larger in the interior. In either of
the following cases an even number of the four endpoint pairs
have $s>0,\ d>0$, provided in the second case that the
four end heights also have magnitude at most $b/2$.

* Throughout the second passage $v\le\eta$, where
  $0<\eta<\min(a,b)/8$.
* Throughout the passages $|Y|,|v|\le b/2+\delta$, with
  $\delta$ sufficiently small depending just on $a,b$ and
  a positive lower bound for $q$.

The aim of the second test is to allow a large ratio $b/a$.
At common levels,
$$
                       s=d\,\frac{Y-v}{x+u}.                 \tag{6}
$$
In the first case put $F=\max(s/a,d/b)$ in the positive
quadrant. At a common level with $s,d\ge0$ and $F\ge1/2$
we have $d\ge\min(a,b)/2$ and $Y-v=d-2v>0$ with slack.
Hence $s,d$ are bounded away from zero. In the second case
put $F=s/a$. For $s\ge a/2$ we have $|d|>s$ and $|d|<b$
with uniform upper slack. Indeed at $\delta=0$ equality
$|d|=b$ requires $Y=v$ and $s=0$. Use compactness, with
the upper bound on $Q$ given by the walk. In the positive
quadrant again $s,d$ are bounded away from zero. In both
cases, with a sufficiently small $\epsilon>0$, use on the
whole plane
$$
                 \psi=\max(0,\min(s/\epsilon,d/\epsilon,F)).
$$
On common levels these truncations leave $F$ unchanged
wherever $F\ge1/2$ in the positive quadrant. At corners
in this quadrant (5) gives $\psi\ge1$,
since in the second case $d=b$ would give $s=0$.
At all other corners $\psi=0$.

The test
$$
                 (\psi-3/4,\ Q(A)-Q(P))
$$
has degree modulo two equal to the indicated count. The
second coordinate has alternating strict signs along the open
edges. We show this degree is even, extending V, P3.

Use $B=(s,0)$ and $C=(0,d)$ on the two positive arms,
extending each past its tip for a short time to an off-axis
end. Use $s,d$ as parameters, increasing beyond the respective
arm lengths on these extensions. In the second test one may
stop $C$ exactly at the tip. On roots with $F\ge1/2$ and
parameters in the first quadrant the lower bounds for $s,d$
and the upper bound for $d$ in the second test persist, by
compactness as the extensions shrink. The $AP$ angle stays
strictly between $0$ and $\pi/4$ with slack. On the original
axes, midpoint eliminates $s,d$, leaving equality of levels.
Thus the degree with fourth test $F-3/4$ on the part $F\ge1/2$
is exactly the rectangle degree. This uses the truncation
observation, and at $F=3/4$ all short parameters are strictly
inside their axes. At a long-slot face on the axes, (5) forces
$F\ge1$ whenever $F\ge1/2$. Beyond either tip $F\ge1$
as well.

Odd degree would therefore give by N a positive link from
$F=1/2$ to a long-slot face or an extended end. The argument
of V, P3 excludes a network exactly as there. Inside
$1/2<F<3/4$ both short slots are on their actual axes.
At a direction separated from the limiting network direction
a small component up to the boundary of a neighborhood
in these two coordinates would require motion on an aligned
assignment, impossible by stabilization of a moving axial
support and the strict angle range. Thus the direction in
this band is constant, say $\theta$, and $s=d\tan\theta$.
Since $F$ is homogeneous, the pair traverses a nontrivial
interval of this line. On a small inner band both short
positions are locally pure. At late fixed stages both slots
are then exactly axial. At the network direction the centers
on their prescribed line meet the finite list of axes only
finitely often by transversality. Off that direction the
short slots are constant on each connected piece, as in V,
P3. This precludes a connected crossing of that band.

On a single principal assignment a varying short parameter
in an inner band fixes its support line by N §2. In the
parallel case the other short slot is fixed in the band,
and the last paragraph of V, P3 excludes motion, interchanging
the two axes if necessary. In the mixed or fan case the
perpendicular line through the other short position fixes
the origin at zero. Both short positions stay on their
axes. Thus neither extended end is attainable, and a
long-slot face gives a fixed ordinary $Q$ throughout the
assignment, although at least one long slot moves. This
contradicts the exclusion of level intervals. This proves
both tests.

**Maximal passages.** Put $M=\max_f Q\ge a^2$. Fix any
component $T$ of the level $M$ in time. It is an interval
(possibly a point) on which $y$ is injective, by the conic
branch. For ordinary $q\uparrow M$ take the closed excursion
above $q$ containing $T$. These intervals shrink to $T$.
Take $q>a^2/4$. Any permitted pair with $Q\ge q$ has opposite
abscissa signs: a horizontal mirror would require a horizontal
arm of length at least $2\sqrt q$. At an end value $q$,
only S and vertical reflection are possible since (4) uses a
level interval.

The two ends of our excursion above $q$ are matched in a
single product with the closure of some excursion above $q$
in the other time coordinate. More precisely, some component
of the relation in such a product touches both end faces of
the first interval. This is the counting rule of V §1.
To see it directly, prescribe different values before and
after our interval in the first excursion at zero. On each
product over it the two values would extend by clopen
separation if no component touched both faces. For shrinking
second intervals the first coordinate can be only near its
two ends by equality of levels, so use the respective values
there, giving a continuous extension on the entire relation.
This contradicts a component crossing the first excursion
at zero. If the two end heights have different magnitudes,
the matched times on the other excursion above $q$ must be
its **different** ends, since the magnitudes agree in each
match. In that case its maximum is also $M$, by the crossing.

We show that if $T$ lies weakly on one side of $y=0$,
then the end magnitudes agree for every sufficiently close
ordinary $q$. Otherwise take a sequence and orient axes so
the chosen passage is on the right and its higher-magnitude
end has $Y_2>0$, writing $|Y_1|<Y_2$. Pass to subsequences
for all signs, matches and endpoint limits. The other
passages have interval limit on $Q=M$, hence on it the
limiting heights are between their end heights. We have
$Y\ge-\eta$ on the chosen passages for large indices:
the limiting higher-magnitude end is positive unless the
whole limit is at height zero.

If the higher end uses S, then $v_2=-Y_2$ and
$v_1=\pm Y_1$. Apply the first boundary test after a half
turn and interchange of the two passages. This counts
$s<0,\ d<0$ in the original coordinates. Just the corner
$(Y_1,v_2)$ has both signs, since
$x=\sqrt{q+Y^2}$ and $u=\sqrt{q+v^2}$ at the ends.
If the higher end uses vertical reflection, then
$Y_2=v_2\le b/2$. The four endpoints are within the height
bound of the second test. Both entire intervals meet its
slightly enlarged bound for large indices by the observation
on limiting heights. Only $(Y_2,v_1)$ has $s>0,\ d>0$.
Both alternatives are impossible.

It follows that any nontrivial $T$ crosses height zero
strictly, by injectivity and passage to the limiting end
magnitudes. No singleton $T$ at a nonzero height can occur
either. In a small time neighborhood of such a maximum all
positions at the same ordinary level have identical heights.
Indeed they have partners on the opposite side, since the
two excursions are both crossed. A partner by S gives
(5) against any of the nearby positions. If both partners
are by vertical reflection, the two heights are at most
$b/2$ in magnitude, so again (5) applies unless already
equal. In both comparisons the horizontal displacement is
small.

Here is the connectedness detail used with this uniqueness.
On any subinterval in the neighborhood the image of a level
in coordinates $(Q,|y|)$ is connected. Over a gap in its time
set the two end values of $|y|$ agree: take ordinary levels
approaching from inside the gap and use first and last hits.
Thus one may fill the gaps constantly. Two disjoint time
intervals covering a common range of levels have a common
continuum in these coordinates. Their compact images have
a common point over every level of the range by ordinary
levels and compactness, and the intersections of fibers are
intervals. The intersection over the compact range is therefore
connected. For heights of fixed sign and fixed abscissa sign
this gives a common continuum of actual positions, impossible
by N §2. Apply this to the two sides of the proposed singleton
maximum.

**Point-reflected passages through the axes.** We have shown
that all maximal intervals pass through $(\pm\sqrt M,0)$.
If any is nontrivial, so is one on the opposite side. Indeed
the ordinary end positions approaching a nonzero end height
have matches of the same absolute height. Taking limits gives
a maximal contact of nonzero height on the other side. We
then have two opposite conic passages through the axis.

Otherwise all positions with levels sufficiently close to
$M$ have uniformly small height. At each ordinary level
there the absolute height is unique by (5), comparing with
positions on the opposite side. Both sides occur since the
matching component crosses both excursions. On either side
there cannot be three disjoint time intervals covering a
common nontrivial range of such levels. Otherwise the
intersection in $(Q,|y|)$ of their three images contains a
common continuum by the same connected-fiber proof. Every
point in it lifts to an actual position common to at least
two of the intervals. This is impossible: the common images
of any two disjoint intervals are compact totally disconnected
by N §2, and folding preserves this property by splitting
into the two closed signs. We use here the finite closed
union property for zero-dimensional compact metric spaces.

Thus at each abscissa sign there is one maximum and the
approach and departure are monotone in $Q$ close to it.
Indeed two distinct singleton maxima supply four intervals,
and a reversal on either side supplies at least three.
In each of the four monotone passages a constant-level
interval is traversed simply in $y$. On ordinary levels the
two passages on the same side have opposite height signs
whenever the height is nonzero, initially on a dense set of
levels. Otherwise there would be a common interval of levels
with identical nonzero heights, giving the forbidden common
continuum. More explicitly, on every small range of levels
either there are two opposite signs at some ordinary level,
or the positions coincide at all ordinary levels, including
height zero. In the latter case the connected-fiber proof
works in $(Q,y)$ using monotonicity of $Q$.

The order of these two contacts cannot reverse between
ordinary levels having strict separation. In the chart
$(Q,y)$ the two disjoint time intervals would cross the
strip between these levels in opposite vertical order,
persistently under uniform approximation. One can widen the
time intervals slightly at their ends and take crossings
of the strip on approximating Jordan circuits. All end
contacts stay near their unique limiting contacts there
since the levels are ordinary. Planar separation gives the
contradiction. The strict separations persist on nearby
ordinary levels, so we can use a common dense set for both
abscissa signs. Consequently the upper passage on the right
and the lower on the left correspond by point reflection,
and likewise the other two. This correspondence extends
over every level: the end heights of a constant-level
interval are given by the two one-sided limits, and the
interval is traversed simply. The two full passages thus
correspond through their horizontal contacts. They attain
both strict signs of height in any neighborhood of those
contacts.

Apply this conclusion also with the axes exchanged to get
opposite passages through the vertical at the maximum of
$-Q$. By Matching I both passages, at their respective
horizontal and vertical contacts, lie locally on lines
or centered rectangular hyperbolas. Since $Q$ has a local
extremum there, the tangent to the first is vertical and
that to the second horizontal. This is impossible. At
nearby perpendicular positions the tangents must be parallel,
by the four-contact test of V §2. Indeed both passages now
vary strictly in angle near the contacts by transversality
to the radii. Use dense common angular choices with all four
contacts in genuine free interiors. Independent tangents
would eliminate midpoint, and moving one opposite pair in
opposite directions changes perpendicularity strictly.
This proves the claim.

### Returning to the single axis

Use $A,P$ on the horizontal as in
[the attachment argument](attachments.md), called
O below, rotating and cyclically shifting (3) as needed.

**Reduction at a supported collision.** In G alternative 3 with
one axis, O §§1–3 give a continuum of aligned mirrors containing
the limiting exact-direction marks. We may ignore any end already
joined inside $\mathcal D$ to an end we keep. If the continuum
has no positive member there is just one component of $\mathcal D$
to consider. Indeed any positive off-mark piece with a degenerate
mark has its ends related by Step 1. Otherwise adjoin to the
continuum the aligned extensions of O §3 for the ends being
compared. Call the nonzero terminal conic arcs there caps.
The possible degeneracies now are aligned degeneracies or the
ends of caps, with the supported $AP$ end of a cap adjusted by
the point-reflection homotopy of O §3 if needed.

Suppose among them there is an $AP$ collision. The projected
time intervals of $A,P$ are disjoint. If they met, their union
would be injective on the horizontal line with its perpendicular
segments attached. At any aligned positive member the time
arc there joining the supported positions would have to run
on the horizontal, though it contains one of the two reflected
positions. Thus $A,P$ meet at one position $m$ and one pair of
distinct visits by O §1. It lies on the axis, both for aligned
collisions and for the origin of a cap. A nonzero $BC$ cap is
impossible by O §§3–4. At any aligned $BC$ collision with
$A\ne P$, the midpoint is repeated and is strictly between the
two axial positions. The two traversals from $m$ cover the
intervening segment, so unless this midpoint is $m$ itself it
is interior to a straight traversal, impossible. Thus all
remaining ends are centered at $m$.

Without an $AP$ cap this is the centered case above. If a
nontrivial cap is needed then, at two different visits to $m$,
the walk uses two perpendicular rays. These are the support
from $0$ to $2d$ and a perpendicular germ of the other supported
slot, using O §3 in coordinates based at $m$. Only three cases
of the ray list can have such a pair: two perpendicular rays
alone, the perpendicular cross, and four rays with one antipodal
pair and $\theta=\pi/4$.

In the first two cases add (4) at $m$, with the axes in
the required order, to the relation used in the centered
case. Indeed, translate $m$ to zero and keep the two times
of $A,P$ there fixed. At an aligned $BC$ end first interpolate
the supported positions to $m$ as above. Each cap is exactly
an arc (4) on the remaining two slots. On the intervening
aligned continuum the two reflected time projections are
matched monotonically and the segment to the sum is supplied
by the two horizontal tracks from $m$. These paired times
remain in the two complementary closed arcs. To see this
at a cap, its moving position never meets zero, so it stays
in the same excursion as at the collision. Then use the
monotone correspondence between the aligned ends on lifts,
as in the graph construction. The gap offsets agree: use
one lift on each of the disjoint supported intervals and
keep the other two times between them, in the two different
gaps. Equivalently one can transport lifts from a positive
member along each terminal extension, since the integer
offsets are fixed on each piece.

For the perpendicular cross the claim just proved applies.
For the two rays alone, the cone statement shows that no
cap vertex can approach zero. In coordinates (4), if the
other ray points right, the vertex would be interior to it.
If it points left, then near zero the right-hand conic arc
would have positive-height points outside the two rays and
their opposite cone. Thus the enlargement is compact and
makes no change near $E^2$. The singleton-component argument
for two nonopposite rays still applies, as does (2).

For the four rays with $\theta=\pi/4$ the two perpendicular
rays must be the oblique ones. The horizontal support of
the cap, in O coordinates, has no opposite ray even in
$K$, by J §1. The short supported slot argument applies
also when the $AP$ collision is on the cap rather than in
the aligned continuum. Indeed the first slot traverses the
horizontal from zero to $2d$ in its whole projection, and
the other has the visit at zero in the aligned positive
mark of the attached piece. Its time projection on the
comb thus has no axial position other than zero. The fixed
stage argument gives this same conclusion for all aligned
marks and gives constancy of $y^2-x^2$ on the reflected
positions. The constant is strictly positive by the cap.
Every terminal extension stays on that level, by its value
at the attachment and the fixed slot at zero. Thus there
is no $BC$ end or aligned $AP$ end. On the two conic branches
all remaining $AP$ ends are joined inside $\mathcal D$.
Indeed the two abscissas are opposite. Interpolate one
linearly and the other by its negative, using the injective
time projections on the branches of the union of the aligned
continuum and the terminal arcs. This completes the reduction.

### Patching signs between centers

The following local-to-global observation applies to arbitrary
classes of links, not just those with one mirror. Let
$\mathcal H$ be a closed collection of compact connected sets
in cyclic data, with the Hausdorff topology. For $H\in\mathcal H$
let $D(H)$ be the union of the components of $\mathcal D$ meeting
$H$. Suppose:

1. Whenever $H$ meets more than one component of $\mathcal D$,
   there is a center $m$ such that **each** component it meets
   contains a point centered at $m$.
2. For each $m$ there are continuous alternating signs on
   $\mathcal D_m$, with the prescribed full-gap signs, constant
   on $\mathcal D_m\cap D(H)$ for each $H$.

Then there are continuous alternating signs on $\mathcal D$,
with the prescribed full-gap signs, constant on each
$\mathcal D\cap H$. One can impose the second condition just
at the common centers in 1, together with ordinary continuity
and the full-gap signs everywhere else.

Indeed let $F$ be the image of the closed set of times outside
the open unique visits on free graph arcs of W. This is compact
totally disconnected: any nontrivial continuum in it would
contain such a free arc by C Theorems 5–6, contradicting
uniqueness and local traversal there. The center map on
$\mathcal D$ takes values in $F$ except at full gaps.
Any component missing the full gaps thus has fixed center.
In a fiber $\mathcal D_m$, a component containing a full
gap at time $t$ consists of just that gap. Indeed each of
its two opposite pairs projects into the component of
$(t,t)$ in $\Sigma$, which meets $E^2$ only at $(t,t)$
by the integer test (trivially if $E$ is a singleton).
At least one pair must be in $E^2$. When its times coincide
at $t$, cyclic order forces a time of the other pair to equal
$t$ too, hence both positions of the other pair are $m$.
All four times thus equal $t$ and the four choices of a
full gap are discrete.

No component of $\mathcal D$ containing a full gap has
any other points except full gaps. Otherwise boundary
bumping a component off the closed full-gap set would
give a nontrivial continuum in a single fiber through a
full gap. Thus the only components that can change center
are the separate circles of prescribed full gaps. At a
different center reached from a common center as in 1,
both components in any extra comparison in 2 must be
such circles. Their signs agree by comparison at the
common center.

The relation on $\mathcal D$ of lying together in some $D(H)$
is closed by compactness, taking Hausdorff limits of the
witnesses and of the connecting components. Fix $m\in F$.
Thicken the two closed sign sets in $\mathcal D_m$ to disjoint
open neighborhoods exchanged by cyclic shift, avoiding wrong
full-gap signs. They cover all nearby fibers by compactness.
After further shrinking the neighborhood of $m$ no comparison
at a single center there can cross the signs. Otherwise a limit
would violate 2 at $m$ (use thickenings with disjoint closures).
Patch these choices over a finite clopen refinement on $F$,
and append the prescribed full-gap signs by closed pasting.
The resulting signs are constant on each component, hence by
1 and the single-center comparisons are constant on each
$\mathcal D\cap H$, as desired.

In particular this argument does not require a bound on the
number of repeated centers, a continuous choice of their rays,
or uniform estimates on the signs constructed separately at
each one. The class of links from a fixed restriction on the
**first-limit** families is closed by diagonal selection, by
N §1. The common-center hypothesis must still be checked for
the resulting links.

### A surviving visit inside a bridge

We give a way to use the order of the nested cuts **at a fixed
stage**. It is useful for extrema of reflected passages, where
an error of the size of the mesh would lose the conclusion.
The first-limit records of EP III §§2–3 can be augmented as follows
from the start. All connectedness requirements of G and the
degree arguments remain valid, since we retain the old records
and add continuous coordinates on the actual parameter spaces.

Work on the subsequence of stages of W §6. Use a diagonal of
original indices with a last available stage $n(i)\to\infty$,
with all estimates at earlier fixed stages retained. More
explicitly, for each successive finite list of stages take
indices sufficiently late on the subsequence for the last
stage, fixing the incidences of the finitely many older joins,
the stage approximation estimates and the limiting supports of
the pieces at each of these stages. Make the sum of the lengths
of all the joins introduced up to the last stage tend to zero.
We can also require that each join parameter length at the
last stage be $o(1)$, by W §6. Use this single sequence for all
the fixed-stage first limits. All the stage contours at the
last stage converge uniformly to $f$.

From a stage $j$ record the plane positions $Z^k$ at the images
of the given parameter in every later fixed stage $k$, including
the original $Z^j$ at stage $j$. Record also the time $\pi$ of
its image at the last stage, in the parametrizations of W §6.
Here we use the monotone contractions of W §2. They can be taken
as continuous circle maps on the actual contours, mapping a
deleted interval monotonically onto its replacing join. For
each finite construction the new gate misses earlier joins,
so if a whole earlier join is lost it is taken to the new join.
Outside the deleted intervals we retain the original points.
Thus at fixed stages all plane ambiguities on joins vanish,
and all descendants of a given contracted interval have the
same limiting last time.

We use four facts about these records.

1. $Z^k$ tends uniformly to $f(\pi)$ as $k$ tends to infinity,
   and the stage $k$ time tends uniformly to $\pi$. Indeed fix a
   finite net of times of unique visits with small complementary
   gaps. Lift them from the last contour to stage $k$. Each
   chosen time has a lift with the same plane position up to
   the sum of the join errors, by using an endpoint at any new
   join. Uniform approximation and uniqueness force these lift
   times close to the given times, first for large $k$, then for
   sufficiently late original indices. Use monotonicity between
   the lifts. In particular we may keep $\pi$ for any or all
   slots in computing the usual second limit.
2. If $Z^k\ne Z^j$, then $Z^k$ is a gate introduced between
   the two stages. For each $k$ there are only finitely many
   possible $\pi$ of these records: each surviving join has
   just one last time in the limit, using the ultrafilter.
   Thus in any compact set of stage $j$ records, a limit of
   records with $\pi$ strictly approaching $t$ from one side
   has $Z^j=f(t)$, by 1.
3. If a gate in 2 lies in the image of $f$, its $\pi$ must be
   its unique time there. Indeed $f$ traverses the free patch
   through the gate. The last contours must cross the transverse
   segment there. For every fixed such segment we may require
   all later joins to miss it when taking the diagonal: their
   finitely many limiting centers at each stage are different
   points of $K$. All original hits are inside the shrinking
   gate. After the cut the only possible crossing is the
   retained mark or join. Thus it must persist, with last time
   as stated.

4. Let $E$ be the slot position projection at stage $j$ of
   a compact connected set of first-limit records having more
   than one $\pi$ in this slot. Then $Z^k$ of each member
   belongs to $E$ for every $k\ge j$. Indeed take a companion
   with different $\pi$. In an arbitrary open neighborhood
   of $E$ realize the two records to any desired accuracy on a
   single contiguous stage $j$ subpath in that neighborhood,
   by EP III §2. Their projections at stage $k$ must be
   distinct as parameters up to the contractions: no interval
   contracted to a join can contain both since last times stay
   separated. Thus if an end is erased, a boundary of its
   contracted interval is on this subpath and has plane position
   within vanishing errors of the replacement. This also holds
   for nested deletions, by tracing the two ends of the last
   replacing join back to the stage $j$ contour. Take limits
   and shrink the neighborhood. In particular $E$ contains
   $f$ of the entire $\pi$ projection, by 1.

These observations apply to a Hausdorff limit of projections
of continua of records at a fixed $j$, retaining positions,
$\pi$ and all the $Z^k$ (countably many coordinates). For 4
use two approximating members with separated $\pi$. Also,
its position set is approximable by contiguous subpaths of
$C_{j,i}$ on sets of original indices in the ultrafilter:
apply EP III §3 with the desired accuracy to a sufficiently
close approximating continuum. In particular finitely many
such approximations may be used simultaneously.

**An extreme of a surviving reflection.** Take the vertical
form of a single axis, with reflected slots $A,P$ and axial
slots $B,C$. Suppose there is a passage of aligned reflections
as in (3) between two distinct axial contacts of the reflected
pair. We allow it to be a part of the longer matching. Assume
its reflected slot times are between the times of two limiting
exact-direction marks, or the two chosen witnesses of aligned
reflected collisions at the ends. More precisely we use the
closed hull in reflected-slot time of the marks and any such
witnesses, cutting the time circle inside a free open part
of one of the vertical traversals, as described
below. Include only witnesses on the original link. We require
positive width inside this passage.

Suppose the aligned $B,C$ time projections are contained in
two **nontrivial** maximal vertical traversals of $f$, with
respective height intervals $I=[a,b]$, $J=[c,d]$, $b<c$.
Assume the limiting marks are on these traversals as well,
and some axial position varies. Write
$$
                     l=(a+c)/2,\qquad h=(b+d)/2 .
$$
At an **interior** time of the reflection where $Y=l$, at
every sufficiently late fixed stage there is an exact mark
with $B_y<a$ or $C_y<c$. The analogous assertion holds at
$h$ with the upper ends. Thus the first-stage families must
actually pass beyond at least one of the two ends.

We specify the gate choices. The potential endpoints of
maximal traversals on any listed line form a countable
list known in advance. They are endpoints of maximal
segments of $K$ or interior positions without local purity,
by nonrepetition on the walk. Use C Theorem 5 and countably
many subintervals of the listed lines. Avoid these points
and, on each of the resulting countably many extreme rows
$Y=l,h$, avoid gates unless in an open free interval of
that row. These exclusions preserve dense choices by taking
interiors or avoiding the boundaries of the closed row
conditions.

For all sufficiently late stages the axis is exactly this
vertical, by the pure inner interval argument in the short
supported slot proof above. If the varying axial slot
occurs only on the aligned interpolation, the same reasoning
works: the full projection in the comb contains the
intervening path and the limiting times cover this inner
interval. Cut the $\pi$ circle for $A$ in a short open
time interval mapping to a locally pure vertical interval
of $f$, away from the specified collision times. No exact
positive mark has $\pi$ there, after shortening and for
late stages, by 1 and strict positive width. No bridge
on one attached assignment can span that interval in
$\pi$ either. By 4 it would put a vertical interval on
the $A$ support, a branch
$$
                   x^2-(y-e)^2=p                              \tag{7}
$$
or the limiting diagonal lines, since the attached origin
is $(0,e)$. In particular it cannot bypass a cut in $A$
time by going around the other way.

Take $A$ on the right. Choose the minimum contact at time
$t$ so that neither $(X,l)$ nor $(-X,l)$ there is a gate
at any stage. This is possible: if either is a gate then
that passage locally follows the horizontal, and so does
its mate. Choose in that interval away from the countable
gates and their reflections. Write $z=f(t)=(X,l)$.
Assume at arbitrarily late individual stages all exact
marks have $B_y\ge a,\ C_y\ge c$. At any such mark with
$A=z$ these would both be equalities. There would be no
gate, impossible. Fix one sufficiently late stage of this
kind.

Divide the exact marks, with any specified extra witnesses
approaching the two end collisions, by $\pi<t$ versus
$\pi\ge t$ for the $A$ slot. There are members on both
sides since $t$ is strictly inside the limiting hull.
The two parts are compact by 2: approach from strictly
below would give $A=z$, and the finitely many extra
witnesses have times separated from $t$. By N §1 we
obtain a bridge meeting both parts, taking continua off
the marks and the extra witnesses and taking a Hausdorff
limit as above. On these continua there is one attached
assignment by G §6. We may take convergent origins and
levels since the perpendicular through the origin carries
a slot in a fixed compact region. A constant position
projection in the limit is impossible by 4 and absence
of pauses. The $A$ projection $E$ lies on (7).

By 4 the bridge includes the incoming $f$ germ at $t$
on (7). It cannot include the outgoing germ as well.
Near $z$ the support is a graph in $y$, and an interior
minimum on this graph would repeat an interval. Thus
the second witness has $\pi=t$ and is an exact mark. Its
position is different from $z$. Its $Z^k$ for large $k$
therefore lie in $E$, tend to $z$, and are gates by 1, 2
and 4. They cannot approach on the incoming germ, by 3:
a gate there would have last time strictly before $t$.
Nor can they equal $z$. Thus $E$ goes **through** $z$
to heights strictly below $l$. In particular this is a
through passage on a stage contour in the sense of the
simultaneous approximations following 4.

Use now $\pi\le t$ versus $\pi>t$ at the same fixed stage.
We obtain a second such passage, this time on the support
of the outgoing germ. The two supports differ near $z$,
since both surviving germs lie above $l$. They are transverse
there: their derivatives $dx/dy=(l-e)/X$ differ, since
equal origins would also give equal levels by $z$.

This is impossible on the simple stage contours. Indeed
take short intervals of the two supports across $z$, in a
small topological rectangle straightening both supports.
Simultaneous approximations give two crossings between
opposite pairs of sides. They may be trimmed in this
rectangle, since the two sides of each local interval are
separated by it on the entire branch or diagonal cross,
a tree. Equivalently take a smaller central interval with
reserve to both ends and use last and first hits in the
approximating thin tubes. The two time intervals on the
simple contour must be disjoint: none of the four trimmed
ends is near the other support inside the rectangle.
The crossings contradict planar separation. This proves
the assertion for $l$ and height reversal proves it for
$h$.

### Simultaneous changes at half height

Use [the two-passage argument](passages.md), called
R here, with two nontrivial vertical traversals
$I=[a,b]$, $J=[c,d]$, the reflected passages from $O=(0,0)$ to
$U=(0,1)$, and two distinct visits to each of these ends.
Put
$$
 l=(a+c)/2,\quad p=(a+d)/2,\quad q=(b+c)/2,\quad h=(b+d)/2 .
$$

**Proposition.** Suppose $l<Y<h$ on the open passage. The case
$$
                         p=q=H:=1/2
$$
is impossible. Weak height bounds suffice if the monotonicity
assertions of R §1 for $S,T$ hold across all the contacts with
$l,h$ in the open passage. There is no bound on the number of
changes of width at $H$.

Here $b=1-c\le0,\ a=1-d,\ d\ge c+1\ge2$. Call the portions
before the first $H$, from first to last $H$, and after the
last $H$ initial, middle and terminal, including their ends.
R §§1–2 give
$$
 Y+X>0\text{ off }O,\qquad Y-X<1\text{ off }U,\qquad
                  Y-X<H<Y+X\text{ on the middle}.             \tag{8}
$$
On a closed excursion in the middle below $H$, width is a
strict parameter. In order of increasing width both $J_a,J_c$
are nondecreasing, where $J_e=X^2-(Y-e)^2$. On the initial
piece $J_c$ is nondecreasing. We have the following choices.

* If $J_a$ is nondecreasing use width as parameter. The final
  width on this piece is at least $\sqrt{d-3/4}>1$, by
  comparison with $J_a(O)$.
* Otherwise $J_a$ is nonincreasing there, giving strictly
  increasing height by subtraction and absence of pauses.

The statements reverse at the upper end by reversing time
and replacing $Y$ by $1-Y$. On a lower piece with width
parameter, wherever $Y+X<1$, the graph of height has local
Lipschitz constant strictly less than one. Indeed
$X<c-Y\le Y-a$ and R §2 applies. The portion with $Y+X<1$
is an interval, and $Y+X$ increases strictly on it: local
strict increase on this open set precludes a second entrance
from above. Width as a function of $Y+X$ thus has local
secant slopes strictly above $1/2$. In the upper case use
$Y-X>0$ and the reversed order.

Both end pieces cannot have the width parameter just described.
Indeed at width $1$ the lower height is at least $1-\sqrt2$
by $J_c\ge J_c(O)$, and the upper is at most $\sqrt2$.
Their difference is less than two. At zero width it is one,
so at a common positive width the difference is twice this
width. The two contacts have $0<Y_{\rm low}+X=Y_{\rm up}-X<1$.
This contradicts the square theorem of R §4 on the two
graphs of absolute slope strictly less than one.

**The two marks.** We apply R §§8–10. We give the changes
because both upper and lower ends can now occur at the marks.
In the four slots and conventions of R write
$$
 A=(-r,Y_A),\quad B=(s,Y_B),\quad P=(w,Y_P),\quad C=(-k,Y_C).
$$
At $45^\circ$ the equations are
$$
 \begin{split}
 \nu&=Y_A+r=Y_P-w,\qquad \mu=Y_B+s=Y_C-k,\\
  w-r&=s-k=\mu-\nu,\quad Y_P=\mu+r,\quad Y_C=\nu+s .
 \end{split}                                                   \tag{9}
$$
In particular $\mu,\nu\in[0,1]$ by (8), with
$$
 \begin{array}{c|cccc}
     &\nu=0&\mu=1&\mu=0&\nu=1\\ \hline
     & A=O & C=U & B=O & P=U .
 \end{array}                                                   \tag{10}
$$
Each entry works in both directions.

In R §8 both preliminary inner records miss $45^\circ$ by
the local lower-end argument of
the single-anchor test[†](#ref-one-anchor-lens) §1 with
$J_c$, also using its reversal at the other end. We need a
replacement for the opposite-corner check there. If it
failed, use the same stabilized connection, say starting at
$A=O,P=U$, with the two other heights $H$, and reaching
alignment at $45^\circ$.

* If $AP$ is the aligned pair, one of the two lines has slope
  $1$ and that slot stays fixed by (8). By reversal take this
  to be $A$. The frame origin is $(H,H)$, so the complementary
  level is zero by the heights at the corner. This is a fan.
  At alignment $P$ must be the origin $(H,H)$, whereas a square
  with $A=O$ in (9) has $k=0,\ \mu=1$.
* If $BC$ is aligned, $AP$ cannot be a nonzero level
  $(x-x_*)(y-y_*)=\text{constant}$ passing through both
  $O,U$. Thus we again have a fan, with one end slot on the
  vertical and fixed. Taking it to be $A$ gives $P=(1,1)$
  at alignment by (9) and equality of the two diagonal lengths.
  But $P$ has moved horizontally from $U$ and $C$ has moved on
  a diagonal to $U$. In their common passage parameter these
  are two incompatible terminal germs.

This proves the corner check. The two lower marks together
and the two upper marks together are excluded as in R. Thus
the boundary quotient and the two-collar count of R §§8–9
apply up to the use of its (6) at the very end of §9. Keep
both choices there. At a marked extension the slot is stationary
on its connection to the exact direction by the same through
support test: the possible moving supports are lines or nonzero
levels of the product of translated coordinates, which have
no vertical tangent. We obtain one exact-direction continuum
$Q$ containing

* a left witness, $A=O$ or $C=U$, and
* a right witness, $B=O$ or $P=U$.

We have the approximation of R §10 up to its (9) and the
construction following it. Namely, $Q$ is the limit of continua
$Q_n$ with $B,C$ on their actual passages, (9) exact, and
$(\mu,\nu)$ on countably many coordinate lines for each $n$.
The coarse positions tend uniformly to the values at their
retained times. Only $B,C$ need to be exact at this intermediate
step. We restrict to subcontinua **before** the last limit.

**Size at a mark.** Put $L=\sqrt{3}/2$. If the initial piece
uses height as parameter, a left mark $A=O$ has
$$
                     s\ge\mu\ge L .
$$
Indeed by (9) we have $Y_B=-k\le0$, so $B$ must be in a low
excursion of the middle, since it cannot be $O$. There
$J_c(B)\ge-(c-H)^2$, which gives
$$
                  \mu^2-2(c-\mu)k\ge c-1/4 .
$$
The bound follows since $\mu\le1$. By the same calculation if
$B=O$ we have $r\ge\nu\ge L$. For the terminal piece with
height parameter, reversal gives
$$
             C=U\ \Longrightarrow\ s=1-\nu\ge L,\qquad
             P=U\ \Longrightarrow\ k\ge1-\mu\ge L .             \tag{11}
$$
In the first case $P$ is in a high excursion in the middle,
in the second $C$ is. The reversal exchanges $A,P$ and
$B,C$, using a half turn of the plane about $(0,H)$ and
reversing the passage parameters. It replaces $\mu,\nu$ by
$1-\mu,1-\nu$, respectively.

**One width parameter at an end.** By reversal take the
initial piece with width parameter, the terminal with height.
At the right mark $\mu\le1-L<H$ by (10)–(11). Thus $B$
is initial there by (8). It stays initial throughout $Q$
because it cannot pass the first $H$ with its width greater
than one. The intervening $B$ times stay in a compact
subinterval strictly before that divider, also in all late
$Q_n$.

Consider a subcontinuum of $Q_n$ with $0<\mu<1$. Then
$s=s(\mu)$ is strictly increasing with local secant slopes
above $1/2$. The $C$ time determines both coordinates by
$$
                  \mu=Y_C-k,\qquad \nu=Y_C-s(\mu).
$$
If $C$ varies it must stay on the terminal piece. Otherwise
a nontrivial subinterval has a height graph in width with
absolute slope strictly below one. Indeed for a portion with
$Y_C<H$ use $k<Y_C<H$, hence $Y_C+k<1$, and for a portion
above $H$ in the middle use the upper graph bound. If only
height $H$ occurs on the subinterval, use that row. In
each case as $k$ increases, $\mu$ strictly decreases and
$\nu$ strictly increases, since
$\Delta\nu>(\Delta Y_C+\Delta k)/2$ there. This contradicts
the countable lines. On the terminal piece
$$
                         Y_C=\nu+s(\mu)
$$
is a strict parameter, so $\nu,\mu$ are both nondecreasing in
that parameter by the countable-line observation of N §7.

In particular the right mark must have $\mu=0$. Otherwise
it has $P=U$ and $C$ strictly inside a high excursion.
At the approximating points in $Q_n$ take the components
in a small closed neighborhood in the variables $C$ time
and $\mu$, keeping $0<\mu<1$ and $C$ inside the excursion.
They must reach its boundary since the left mark is outside
(it has $\nu=0$ or $\mu=1$, and here $\nu$ is a continuous
function of these two variables). This contradicts the
preceding exclusion.

If $Q$ has a member with $\mu=1$, span from $\delta$ to
$1-\delta$ in $\mu$ within this closed band in late $Q_n$.
Take limits and let $\delta$ decrease to zero. On the spanning
parts $C$ varies and is terminal. The lower ends therefore
give $\nu\ge H$ in the limit, since $s\to0$. The upper ends
give $\nu\le1-L$ by (11), contradicting the order just proved.
If there is no such member the left mark has $A=O$ and
$0<\mu<1$. From its approximants take components on
$\mu\ge\delta$ reaching equality. They have $\mu<1$ for
large $n$ by compactness. The same argument gives $\nu\ge H$
at the left mark, again impossible.

**Two height parameters.** Now the left mark has $\mu\ge L$
and the right mark $\mu\le1-L$. We claim the right mark
has $B=O$ and $C$ terminal. Its $C$ height is at least $L$:
for $P=U$ use $Y_C=1+s$, and for $B=O$ use $Y_C=\nu\ge L$.
It suffices to exclude a high excursion $E$ of the middle
there because $P=U$ would require just such an excursion.

Suppose this is the case and include the two ends of $E$.
On $E$ we have $\mu=Y_C-k<H$ by (8), with uniform slack.
Thus $B$ must be initial on this restriction, also at late
intermediate stages since $B,C$ are exact. In $Q_n$ take
the component through an approximant of the right mark with
$C$ in $E$. It reaches an end of $E$ since $C$ at the left
mark has $\mu\ge L$. At an end $Y_C=H$ so $\nu\le H$.
Such ends in the limit must have $\mu>0$ since $\mu=0$
requires $\nu\ge L$.

On any connected part here with $\mu>0$, $k=k(\mu)$ strictly
decreases. Now use the lower height
$$
                           Y_B=\nu-k(\mu).
$$
Both $\nu$ and $\mu$ are nondecreasing in this parameter by
N §7. If the minima of $\mu$ on the components tend to zero,
restrict from the chosen ends of $E$ to a small positive
threshold in $\mu$, by boundary bumping. Taking limits and
then decreasing the threshold to zero gives $\nu\ge L$ at
these ends, impossible. The remaining possibility has $\mu$
bounded positively below on a subsequence. At the right
mark we must then have $P=U$, thus $k\ge L,\ \nu=1$.
At the reached end $k\le H$, so $\mu$ has strictly increased
and $\nu$ cannot have decreased. This too is impossible.
This proves the claim. Reversal gives $C=U$ and $B$ initial
at the left mark.

We finish with a variation estimate in the two fine slots.
The two marks now have
$$
 \begin{array}{c|ccc}
        & \mu &Y_B& Y_C\\ \hline
   \text{right}&0&0&\ge L\\
   \text{left}&1&\le 1-L&1 .
 \end{array}
$$
In $Q_n$ take approximating members. Span the two $C$ times
by a subcontinuum confined between them, so all these $C$
times are terminal. At its lower end $\mu\to0$, hence also
the $B$ time tends to zero by compactness and (10). If the
$B$ time reaches the $B$ time of the original left approximant,
stop at that time by boundary bumping. Otherwise every $B$
time is earlier and the upper $C$ end remains available.
Thus the resulting continuum has $\mu$ range tending to $[0,1]$,
with all $B$ times initial and all $C$ times terminal, and
$$
             \operatorname{osc}Y_B+\operatorname{osc}Y_C
                            \le 2(1-L)+o(1).
$$

But on this continuum
$$
             \operatorname{osc}\mu\le
             \operatorname{osc}Y_B+\operatorname{osc}Y_C .
$$
Indeed make the first-visit choices of the single-anchor
test §3 in $B$ time, from a minimum of $\mu$ to a maximum.
Thus $Y_B$ is monotone in the selected values of $\mu$.
Outside countably many values select the first available
fixed $\nu$ line in an enumeration. On each such Borel piece
the corresponding $Y_C=\mu+\nu-Y_B$ is determined. Its
value determines $\mu$ across all pieces since $Y_C$ fixes
$C$ on the terminal chart. Integrate
$1\le|\dot Y_B|+|1-\dot Y_B|$ in $\mu$. The first integral
is at most the lower oscillation by monotonicity, and the
second is at most the upper oscillation by the one-dimensional
area formula on the pieces, exactly as in that test. This
proves the inequality, contradicting $2(1-L)<1$. The
proposition follows.

### Passing the end of a vertical traversal

Here is an extension of the reversal test. At one end of the
range there may be a straight crossing only on an earlier
contour, and that crossing can have horizontal detours.

Use M[†](#ref-mirror-turn),
the broken vertical test[†](#ref-broken-vertical), called
V in this argument, and
the conic exclusion[†](#ref-conic-reversal). Take actual
reflected passages $(\pm X,Y)$ of $f$ between distinct repeated
ends on the axis, with $X>0$ inside. Locally denote the two
nontrivial maximal vertical traversals by $[b,b_1],[e,e_1]$.
On an open subinterval suppose
$$
       2Y-e\in [b,b_1),\qquad l=(b+e)/2,\qquad Y\ge l,
       \qquad Y-e\ \text{of one strict sign},                 \tag{12}
$$
where $e\ne b$. Assume the local variation hypothesis of V
away from finitely many heights, as supplied by the two
active anchors in R §1. Thus $F=J_e=X^2-(Y-e)^2$ is monotone
on each component of $Y>l$ by V and the two exclusions
following it.

Suppose a **fixed** cut stage has a contiguous passage
crossing $(0,b)$ from strictly below to strictly above in
the following sense. Its limiting image lies in the union
of the vertical and the horizontal through $(0,b)$, and
its ends are on the vertical on opposite sides. There is
no gate at $(0,b)$. If a horizontal detour occurs, assume
also that $J_b$ is monotone locally about each interior
contact $Y=l$.

**Proposition.** Then $F$ is monotone on the whole
subinterval in (12).

In the application we get this crossing when the axial
slot runs below $b$ in an exact mark at a sufficiently
late stage and also reaches an interior height above $b$.
Its full projection is on the vertical with teeth, by O §1.
The vertical now extends through $b$ in $K$. Nearby no teeth
at other heights are possible by C Theorem 5. Trim between
a low and a high level, using the contiguous passage property
of N §2. If a horizontal tooth occurs at $b$, J §1 gives
a cross or a subset of one. Thus the maximal traversal on
$f$ at $b$ has horizontal departure and O §15 supplies the
extra monotonicity. If there is no horizontal detour the
fixed crossing can be taken genuine, after shortening
below the distances to the finitely many gates.

#### Selecting the interval

Suppose $F$ is not monotone. We may exclude a horizontal
departure at $e$ by O §15. Choose a peak of $\epsilon F$
over two lower end values, with $\epsilon=\pm1$. Its maximum
is reached on $Y=l$, by monotonicity on the intervening gaps.

There is a maximum component containing a contact $Y=l$,
with monotonicity up to it on each side and strictly lower
values immediately outside it. In the absence of horizontal
detours this follows by local monotonicity at the contacts
by M and monotonicity on the gaps. In the other case put
$\sigma=\operatorname{sgn}(l-e)$. Near each contact
$$
                   \sigma(J_b-F)=2|b-e|(Y-l).
$$
Orient locally so $\sigma J_b$ is nondecreasing. At the
contacts the signed $F$ agrees with this function, whose
values strictly increase between distinct contacts. Indeed
a constant $J_b$ between them would force a repetition on
one branch. On a gap between contacts $\sigma F$ therefore
increases weakly. Up to a contact from its left all signed
values are strictly smaller than at the contact, by the
displayed comparison and the branch argument. Thus a local
extremum at a contact is a peak of the signed $F$, with
no contact immediately to the right. Also $\sigma F$ is
nondecreasing locally on the left, including on a gap
ending at a first contact. The assertion follows again
by monotonicity on the gaps.

A constant interval of $F$ cannot contain a contact in its
interior since $Y$ is injective on its branch. Orient so
the maximum component starts at a contact $t$ with $Y=l$.
If nontrivial, write it as $[t,t']$. Then $Y$ strictly
increases to $Y(t')>l$ on this plateau. By M §1 we may
take a strict turn of $\epsilon F$ with two equal endpoint
levels and unequal widths as close to the maximum component
as desired. In the plateau case the unequal widths also
follow from the distinct limiting heights. Use the endpoint
regularity of V §1 whenever choosing the exterior ends.
Treat $l$ as an exceptional height in that argument.
On this fixed row the positions not locally horizontal are
nowhere dense, and so are their $F$ values in our compact
range of positive widths. At any remaining endpoint on the
row the passage is locally horizontal. We choose the turn
level nonzero and off all plateau levels.

#### The pin degrees

Use
$$
 A=(X(s),Y(s)),\quad P=(-X(r),Y(r)),\quad
 D=(u,e+v),\quad C=(w,z).
$$
The pin $D$ follows the actual continuation at $e$. When $C$
is vertical the equations are
$$
 z=Y(s)+Y(r)-e-v,\quad X(s)-X(r)=u,\quad
                 J_{e+v}(s)=J_{e+v}(r).                       \tag{13}
$$
On the square of a strict turn the degree for a sufficiently
small off-axis pin is odd after elimination as in V §2, with
an enlarged vertical range if needed.

For $v>0$ we also use a square cutting **inside** a plateau.
For $\epsilon=+1$ start inside the plateau and end at a
regular exterior value just past $t'$. For $\epsilon=-1$
start at a regular exterior value just before $t$ and end
inside the plateau. Choose the exterior endpoint with its
$\epsilon F$ value strictly smaller than all other values
on the interval. At the plateau cut the function
$\epsilon J_{e+v}$ increases strictly inward on the plateau,
since up to a constant its change is $2\epsilon vY$. At
the exterior end it is strictly greater nearby than at the
end, by V (1). Thus there is no boundary root for all
sufficiently small $u,v$ with $u\ne0$, $v>0$. Indeed at
$u=v=0$ a solution with an end time requires both times
at that end, by uniqueness of the end position on the
interval. Then use the strict inequalities.

The degree for this square is again odd. For fixed $v>0$
write $R=(X,\epsilon J_{e+v})$. On the triangle $s\le r$
take $R(s)-R(r)$ from zero at the first diagonal corner
around the two outside edges to zero at the other. Its
second coordinate near the two ends has opposite strict
signs and it misses zero between them. The sum modulo two
of its windings about $(\pm u,0)$ for small $|u|>0$ is
one. Indeed the middle compact part misses a small disk.
Inside the disk the end pieces can be straightened to
the origin in their respective half-planes, giving a
single crossing of the segment between the targets. The
opposite triangle supplies the second winding. Now vary
$u,v$ using the boundary clearance already proved.

#### A turn tested close to the contact

First suppose the maximum component is a point, or is
a plateau with $\epsilon=-1$. Use the strict turn in
the first case and the plateau cut in the second. We can
make the entire square as close as desired to $t$. We
will show the continuation of $D$ near $e$ has no $v>0$.
By S any such position has $u\ne0$, after shortening the
window.

Use for $C$ the fixed-stage passage in the hypotheses.
Choose the square so small that for all small pins every
midpoint output is closer to $(0,b)$ than any of the
finitely many gates of that stage. In particular $C$ is
never an eligible gate. The end heights of the passage
bracket all required outputs with slack. At pins with
$v>0$, $u\ne0$ project this passage to the vertical by
horizontal interpolation. There is no new boundary root.
An extra root must have $z=b$ on a horizontal detour, so
$$
                   Y(s)+Y(r)=2l+v .
$$
If a square end is involved as $u,v\to0$, both heights
tend to $l$. The widths must agree in the limit by
perpendicularity. Thus both times tend to the same end,
by the choice of ends. That end must be locally horizontal,
contradicting $v>0$. This verifies clearance for each
such pin and on sufficiently small compact pin windows.
Interpolation to a linear vertical traversal now proves
odd degree by (13). All homotopies here are on actual
paths, using compactness and the stated strict boundary
conditions in the limit. Take W in the other slots.

We record the exact consequence for the path of $D$.
On any sufficiently small closed pin interval around
such a time, N §§1–2 give connected families spanning
the interval. In the second limit the pin path there
lies on one horizontal or vertical line, or on the
reflection of the cross at $(0,b)$ in a line making a
small angle $\theta$ with the horizontal.

Here are details of G for this assertion. At the first
limit a nontrivial principal motion moves $C$, since it
is ungated. This follows on the one-gate parts by G §5
and for any moving part by the totally disconnected
two-gate sets of G §6. Thus in one assignment we have
axis-parallel lines or the zero pair $C,D$ on perpendicular
coordinate lines, giving the first alternatives for $D$.
In a network a moving attached assignment also requires
$C,D$ to be the aligned zero pair. Indeed $CD$ is close
to vertical, so no line at $45$ degrees to an aligned
direction could carry the motion of $C$, and no nonlinear
level can do so. At an attachment with $C$ on the vertical
and $D$ on the horizontal, $D$ must be on the axis,
impossible. With $C$ horizontal and $D$ vertical, $C$
is at $(u,b)$ at attachment. A vertical mirror germ of
$C$ is required there, impossible since $u\ne0$. Here we
use the moving germ at the origin of G §5 and the same
condition for the attachment incidences in G §6c. As
in M §3 this also excludes limiting incidences, since
$u$ stays off zero with slack.

Thus in the network case we have a common diagonal
direction throughout. At an $AP$ gate the line of $AP$
has finitely many choices. At a $D$ gate the direction
of $DC$ determines $C$ up to finitely many choices on
the cross: the direction is near vertical and the gate
is off the vertical. Thus these tuples too give only
finitely many $AP$ lines. By connectedness the line is
fixed. It reflects $C$ to $D$, proving the assertion
after passage to the limit. The reflected direction angle
$\theta$ can be taken as small as desired by shrinking
the square and pin windows in advance, since $X(t)>0$.

Consider a component of $v>0$ in this small departure
window. The two perpendicular directions agree on overlaps
by absence of pauses. Locally the path is injective on
the indicated cross or line. At any bend the pin must be
the reflection of $(0,b)$, and $\theta$ is determined by
the common directions, since $2\theta$ specifies the
directions modulo $\pi/2$ and $|\theta|$ is small. Thus
all bends are on the line through $(0,b)$ perpendicular
to the reflecting line. When $\theta=0$ a bend has $u=0$
and is excluded. Otherwise that line is transverse to both
directions. There is at most one bend: bends are locally
isolated, and two successive ones cannot be joined along
either direction.

At a bend the actual limiting $C$ equals $(0,b)$.
Consequently for constants independent of the component
$$
 (|e-b|/2)|\theta|\le |u|,\qquad
 |u|=\frac{|Y(s)-Y(r)|\,|b-e-v|}{X(s)+X(r)}\le L v .
$$
The second inequality uses $Y(s)+Y(r)=2l+v$ and both
heights at least $l$. The nearly horizontal leg has slope
of absolute value at most $3|\theta|$. Hence it cannot
reach $v=0$ in our window, taken sufficiently small.
A straight component cannot return to that row either.
So positive times arbitrarily close to the start require
one initial straight germ, possibly with a later bend.
As $D\to(0,e)$ along the germ all possible limiting
$CD$ are vertical. For $C$ horizontal the height sum
forces both heights to equal $l$ in the limit, so $AP$
is horizontal too. Thus $\theta$ tends to zero, a
contradiction to a fixed slanted germ. A vertical initial
germ contradicts maximality, and a horizontal one cannot
enter $v>0$. This proves the assertion.

#### A turn tested at the far end of a plateau

For a plateau with $\epsilon=+1$, take the square starting
at the interior cut. It lies wholly above $l$, including
the portion after $t'$ by taking that portion short. Thus
we can use the **actual** vertical traversal for $C$, with
strict clearance at both ends, even if it has breaks. Choose
the cut so $K$ is locally just the given branch at both
reflected positions there and just the vertical at the
corresponding $C$ output. The two pure choices on the
plateau are open dense by C Theorem 6 and the choice on
the vertical excludes at most finitely many positions.

Suppose $v>0$ arbitrarily early on the departure. Use
the pin path of V §2 from a little before the visit to
any sufficiently early such terminal time. At the terminal
time $u\ne0$. Give positive sign to this last face and
negative to all other boundary roots. The degree above
and N §§1–2 give a link between them using W in all slots.

We show that this forces a network with limiting direction
of $CD$ vertical. At an initial face or a regular exterior
corner use V §3 without change. For the remaining boundary
roots one of $s,r$ is at the plateau cut and the other is
in its small pure neighborhood. Indeed at zero pin the
two times must both be at the cut. These two positions now
satisfy $F(s)=F(r)$, so $u=0$ or $v=0$ by (13).

On a limiting principal connection with motion from this
witness at least one of $A,P$ moves on its plateau branch,
and at least three slots move by N §2. In the nonlinear case
this fixes the frame and the complementary pair $C,D$
is on its coordinate axes through $(0,e)$. In the line
case the two plateau lines have opposite slopes $\pm1$.
If both move they force the same axes. If just one moves,
$C$ moves vertically, so the only possibility is a fan
again having $C,D$ on coordinate lines. Since $C$ moves
vertically in this last case $D$ moves horizontally.

Thus no one assignment can reach the terminal pin. A
horizontal pin interval starting at $v>0$ on the vertical
would use part of the vertical traversal itself, since that
vertical position has a unique visit. A vertical interval
cannot leave the axis, and a horizontal at $v=0$ cannot
reach the prescribed pin. Also any **attached** assignment
with such motion has common direction vertical for $CD$:
the zero pair is $C,D$ or, in a fan, the other choice
would require a diagonal direction at $45$ degrees. We
keep $CD$ strictly closer to vertical by taking the pin
window small. This proves the direction claim by N §3
unless the negative witness itself is an exact-direction
limit with $u\ne0$, $v=0$.

In this last case suppose the limiting direction is slanted.
Work in a small position neighborhood of this witness on
the indicated pure supports, keeping $u$ off zero. At
the **first** limits $C$ there is exactly vertical and
both reflected positions lie on the plateau supports,
so $v=0$. At exact direction, with $CD$ parallel to
$(q,1)$, $0<|q|<1$, the center is
$$
                 (u/2,e-u/(2q)).
$$
Both diagonal projections vary injectively with $u$.
Thus at each stage only finitely many $u$ occur at exact
direction by G. These give only finitely many tuples,
since the $AP$ line meets the two supports in finitely
many points. Off exact direction no moving attached
assignment is possible by the same supports argument:
at a fixed stage one of its one-gate parts would move
in three slots. A connected set in this neighborhood
therefore has constant plane tuple. Indeed use boundary
bumping off the finite set of exact plane tuples, then
connectedness. This contradicts the connection out of the
neighborhood to the terminal face. This proves the claim.

The terminal pin is off alignment. V §4 now applies to
the attached assignment back to alignment. The horizontal
alternative again cannot start at $v>0$ on the axis.
The other alternative is excluded by the conic exclusion,
since its fixed $C$ is interior to the vertical traversal.
Here one can apply that exclusion at the aligned visit:
the connecting pin interval follows the specified conic
from the vertical, which it meets just once in this small
window. The hypotheses about continuation of the horizontal
ray follow from the repeated ends of the reflected passages,
as in that exclusion §1. We have proved $v\le0$ initially
in all cases.

#### Completing the test on a closed range

Finally, suppose the pin departure has $v\le0$ locally.
This part needs no earlier crossing. Take the full strict
turn, using (13) with $C$ on its actual vertical traversal.
For all small terminal pins off the axis, the output $z$
lies strictly above $b$ at every solution. Equality would
require $v=0$ and both heights $l$, hence $u=0$. Thus the
degree of V §2 applies by excision from an enlarged interval.

Run the same continuation as in V from a short positive
way inside the vertical at $e$. The extra negative boundary
roots have $z=b$. They all have $u=0$, by the preceding
calculation and the initial vertical. If the negative
witness here has $v>0$ use the initial-face argument of
V §3. At $v=0$ an assignment from it cannot take $D$
off the axis unless $C$ moves. Indeed with $C$ fixed at
$b$ all roots stay on the axis. If $C$ moves vertically
and $D$ leaves the axis, $D$ moves horizontally from
$(0,e)$, giving a horizontal departure or a return to
this same position before the horizontal motion. In the
latter case the pin interval would repeat on one line,
impossible. A horizontal departure is excluded already
by O §15. This proves as in V §3 that the limiting
network direction for $CD$ is vertical.

At the positive terminal witness $C$ is strictly above $b$.
The conic alternative of V §4 therefore again has its fixed
$C$ interior, and is impossible. Thus every sufficiently
early off-axis terminal pin has a horizontal interval back
to the axis. As in V §4 there is an initial horizontal germ.
This final contradiction proves the proposition. Height
reversal gives the corresponding upper-end result.

### The two changing axial positions

In this section the ordinary aligned passage goes between
distinct repeated positions on the axis and both axial
slots have **nonconstant** projections on the aligned
interpolation. Use the hypotheses on the two terminal
witnesses and the interior reflected times from the section
on a surviving visit. In particular both reflected-slot
intervals being studied are spanned by limiting marks or
the chosen witnesses on the original links, not just by
formally continued points on terminal arcs.

We use the notation of (12) with an interior contact at
$Y=l$. The other upper and lower endpoints of the two
vertical traversals are understood. This section concerns
a choice of stages and records for the global sign test.
It is sufficient to make the choice once, simultaneously
for all possible links.

**Strict extremum assertion.** At an interior contact
$Y=l$, neither $F=J_e$ nor $G=J_b$ can have a strict local
maximum or minimum. In particular the possibility of a
corner at which one of the two controls reverses strictly
is excluded even if the two supporting intervals have
their end positions at different visits and one passage
doubles back arbitrarily often.

#### Recording connected root sets

We use [the displacement test](vertical-center.md),
Appendix T, including its requirement on actual connected
families. This can be guaranteed in N §2. In addition to
the slot records, on the compact sets of actual roots in
each closed region of the plane tuples record indicators
of arbitrary clopen parts, weighted by distance from the
complement of the region. As in EP III §2 use all choices
along the indices. Extend each weighted indicator by zero
to the rest of the roots and by Tietze to the actual
domains. Include translates under cyclic action. Over
fixed plane tuples each additional coordinate still has
at most two values on roots.

Each connected compact set of first-limit root records
therefore has plane projection approximable by connected
compact sets of actual roots. To see this take a thin
closed neighborhood of the projection with interior
containing it. Require a finite list of closed balls to be
met, with interiors covering a fine net. If no component
meets them all, partition the roots in the neighborhood
into clopen parts each missing one of the balls. This is
possible by the component theorem and finite subcovers.
Index these parts by the missed ball, merging parts as
necessary. The weighted indicators would force a single
part on the limiting connected set and that part misses
a required interior. This contradiction proves the claim.
The same reasoning covers limits of these projections by
diagonal choice. We also use the slot records of EP III §2
with open restrictions in position **and** in the time
coordinates. Their weights may use those coordinates too.
Thus if we keep a time interval avoiding a cut in the
circle, the intervening part of a slot passage is the one
in the specified order.

#### The schedules of cuts

We give details to distinguish resolutions chosen **before**
the final cuts from those imposed on the resulting links.
First complete the nested W construction, obtaining $f$
and the surviving times $\pi$ as above. These circuits will
supply our starting contours. The final test contours need
not themselves be nested. The choices below are made on
finite lists, increasing to the indicated countable lists.

A requested ray at a visit to $z$ means the straight
continuation past $z$ of a maximal straight traversal of
$f$ at that visit when $K$ contains such a continuation.
Use a short pure punctured interval on each ray. We recall
the elementary localization in
[Appendix U](vertical-center.md). If the ray is
used anywhere by $f$, a small window at another visit
cannot contain even a shrinking positive part of this ray
on sufficiently late starting contours. More generally,
all approaches along an unused ray on such contours have
at most one limiting visit at any given sequence of stages.

Indeed the passages about two different such visits
each contain a nontrivial initial interval on that ray,
by entrance along its pure tube, and their common interval
contradicts W §4 with fixed slack on both complementary
arcs. No comparison with the mesh is needed for the
length of the common interval. Pass to a subsequence
deciding presence and the limiting visit for each unused
ray. Call it active if it occurs and is requested at that
visit. Call the visit active if at least one such ray is
active there. There are at most two requests per visit
and all the requests form a countable list. At a center
with more than two rays, J §1 gives a finite star.
A visit there uses two rays, and no ray is used twice.
Thus at such centers there are only finitely many visits
and the arms determine the visits.

The other list consists of possible strict extrema on
the two reflected pieces, recorded separately. The axes
and possible endpoint rows and anchors are countable
as in the surviving visit argument. For each such choice
the strict local extrema in time of each relevant function
are countable by rational time intervals. Include the
corresponding pairs of visits and small closed parameter
intervals about them with the strict comparison on either
side. For non-strict contacts, include also a countable
dense choice of times on each row $Y=l,h$, avoiding
gates of the original W construction and their reflected
positions. This is possible by the row exclusions in the
surviving visit argument. Include the corresponding times
of any reflected germ. There is at most one mate of a
given two-sided germ on that axis, since otherwise two
disjoint intervals would have a common subarc. Protect
unchanged windows for these times when inactive. At
these extra times there is no finer resolution requirement
for extrema.

We can use different starting stages in small cells
about a finite list of these times. Use permanent gates
to bound the cells. They are available densely on $f$,
by arranging the W choices densely on the listed free
graph patches. A gate on a traversed patch persists by
fact 3 of the surviving visit argument. Once the finitely
many bounding gates persist, all further deletions are
within the cells. Applying the deletions up to the
chosen stage separately in each cell still gives a
Jordan circuit of winding one: the inserted joins are
from the original nested sequence, in disjoint cells,
and each deletion has the same winding contribution.

All the surviving position and time estimates hold by
restricting to these cells. The no-common-arc conclusion
holds by lifting to the earliest of their stages. The same
lifting argument preserves the cleanup conclusion on the
diameter of any subsequent deletion at an extra generic
gate. In particular different cell schedules do not
produce extra owners of the short rays.

For each finite list separate the inactive critical visits
from the active ones by cells, separating the inactive
critical visits individually. Take successively finer
stages for the inactive cells in any total order, then
the cells with active visits. The minimum stage tends
to infinity. The windows of time about listed visits
used below can be taken of radius at most $1/j$ at
test $j$. Before fixing the stages, make these windows
small enough that their slightly larger versions are
inside the cells. Require the following protections.

* At a listed strict extremum a position sufficiently
  close to the extremal position, in the larger interval
  of strict comparison, can occur only in the chosen
  time window. Indeed $f$ misses the position on the
  closed complement of the window in that interval.
  The positive clearance is protected by taking the
  starting stages sufficiently late. There is no issue
  here with another visit to the same position outside
  that interval.
* The finitely many final ray cuts described below take
  place inside the cells of their active visits. At
  inactive visits on our finite list they leave a whole
  chosen window unchanged. They can be kept disjoint
  from all other listed positions distinct from their
  centers by taking the initial mesh small. To arrange
  this use localization on the selected subsequence
  and W §4. The two surviving contacts at a new cut are
  pre-cut contacts, and all omitted time lies between
  them on the short side. Indeed a deleted interval of
  arbitrarily small diameter has last-time length tending
  to zero by the uniform estimates and absence of pauses.
* The following extra resolution is used for each pair of
  strict extrema with one of the two visits earlier in
  the ordering of cells. Write $Z$ for the extremal
  position of the earlier visit in folded coordinates
  $(|x|,y)$, and choose the sign so $Q=\pm F$ has a
  strict maximum there. On the compact earlier position
  projection over the closed time window consider
  $Q\ge Q(Z)$. If it contains a continuum on which $G$
  varies, reserve a subcontinuum still with this property
  and a positive distance from $Z$. This can be done by
  spanning two levels disjoint from $G(Z)$.
  Take the later stage so fine that none of this reserved
  continuum can have its reflection in the later cell's
  support over the interval of strict comparison. This
  uses just compactness and the strict maximum on $f$.
  We only need the smaller interval inside that cell:
  after the finite cells are fixed, take the earlier
  window so small and the minimum stage so late that
  points in the rest of the later comparison interval
  miss the whole earlier position window after reflection.
  This is again possible by strictness. The final ray
  cuts add no new plane positions in the first limit.

Thus each of the timing choices has only finitely many
positive margins to protect. Make one final cut on each
listed active ray, as in U §2. The radius is in
$(\delta,(1+1/j)\delta)$, except that at visits using
two perpendicular straight germs use
$(\delta/j,(1+1/j)\delta/j)$ instead. We can take
$\delta$ arbitrarily small **after** fixing all starting
contours and the estimates above. In particular take it
smaller than half the positive reaches on the finite
list, and smaller than the distances to all old gates
different from the respective vertices. On a pure ray
the transverse cut leaves no longer reach, by the pure
tube and the fact that the outer portion of the interval
is missed. The cut removes the part from first to last
hit in a short visit window, retaining the complementary
circuit by winding. The statements for the original
indices use the usual subsequences or the common
ultrafilter. The positions of new joins in the first
limit are the selected gate points. If two rays at the
same visit are selected, a cut can be lost to the other.
At least one new gate survives at that visit.

Require also that a surviving new gate radius not equal
the final positive reach on a requested ray at a different
listed center. Here we compare reaches in the respective
visit windows. If both tips are gates, simply avoid equal
radii. For the extra condition, a single cut at a visit
leaves that gate as tip. If there are two requests and
only one gate survives, the retained set is what would
have been obtained by that surviving cut alone. For if
the second removes the first, it has hits on both sides
of the first deletion, so its extreme hits are unchanged.
If it is missed after the first cut, we already have just
the first. With just one cut the reach left on the other
ray is a nondecreasing function of the chosen radius:
the first and last contacts are nested by the pure tube.
This holds for each original index on the ranges of
contacts under consideration and hence for the limiting
reaches. One may first use rational radii and squeeze at
continuity points. Avoid the at most countably many jumps
and the closed completed graph of this monotone function
in the two independent radius coordinates. The latter
has empty interior. Thus all these restrictions preserve
the residual choices of G. In measuring the reaches one
may use the whole short pure portion at the visit. Any
contact of interest on these unused rays occurs there,
by localization, and the outer end is avoided.

Use the old times on retained parts and interpolate the
omitted time along each new join. The time length lost
is $o(1)$ as $j\to\infty$, uniformly in the first-limit
sense just used. The resulting parametrized circuits
converge to $f$. We may include these order coordinates
in the records as with the original times. At an unaffected
window the nested conclusions 1–4 for $\pi$ still apply
locally, by taking the component records on that cell as
well. No use will be made of a nested contraction across
a final cut.

#### Remaining margins for the final cuts

Here is a precise order for choosing the small margins,
all **before** $\delta$. At the two positions $Z,Z'$ of a
listed strict extremum let $P$ stand for either inactive
one. Use its chosen time window. In this window if the
starting support ever goes strictly below $l$, require
$\delta$ less than $1/j$ times the maximum such deficit.
The test applies also with height reversed.

Pick a position radius $\rho>0$ at $Z,Z'$ below all
clearances used to confine visits to their time windows.
Take it small enough that the balls of radii $5\rho$
about these two positions and about the two axial ends
miss the old gates. None of the four points is a gate,
by the exclusions above and the strict extremum. Indeed
a reflected position at such an extremum cannot lie in
a free open part of the level row. Also exclude from
these balls the new cuts about other centers, and take
$5\rho$ below the lengths of the relevant short pure
punctured verticals where these are used. We may shrink
$\rho$ further at any fixed starting stage.

Choose two times $s_-<t<s_+$ in the window for the inactive
slot, so close to the extremal time $t$ that every starting
record with $\pi$ in this bracket **except at $t$** has
position within $\rho/4$ of $Z$. This is possible by
fact 2. Use endpoints with no extra positions, avoiding
the countable list of exceptional times from that fact.
In this paragraph use $Z$ for the folded position on
either side and $Q=\epsilon F$ with $\epsilon=\pm1$ at
the strict peak. Take a later fixed nested stage $k$
so large that all descendant positions $Z^k$ at $\pi=t$
are within $\rho/4$ of $Z$, with $Q$ strictly above both
endpoint values with slack. Positions changed by $k$ are
on a finite gate list missing $Z$. Let $\alpha>0$ be
smaller than $\rho/4$ and than the positive distances of
those gates to the corresponding extremal position.

Finally take $\delta$ so small that for $0<r\le 2\delta$
the comparison with those two endpoints persists for
$Q_r=\epsilon J_{e-r}$, including at $Z$. We also impose
the following compactness condition when
$\epsilon=\operatorname{sgn}(l-e)$.
If the earlier window in the two-cell comparison has no
continuum with $Q\ge Q(Z)$ and varying $G$, it has no
continuum containing $Z$, reaching distance $\alpha$ from it,
with
$$
                      Y\ge l,\qquad Q_r\ge Q_r(Z) .            \tag{14}
$$
Otherwise take a Hausdorff limit for $r\downarrow0$ with
the starting contours fixed. By
$\epsilon(G-F)=2|b-e|(Y-l)$ the resulting continuum must
vary in $G$: equality to $G(Z)$ throughout would require
$Y=l$ and constant $X$. This proves availability of the
last condition. In particular a distinct order of the two
cells and a very small choice of the final radius are
compatible requirements.

#### Cutting a reflected slot at a prescribed position

We use a bridge observation for **any** interior reflected
time $t$ with $Y=l$, also without a strict extremum. As
before both time orders are allowed. On a cut in a reflected
slot approaching that visit in time and position, there
are two possibilities at the fixed stage, for all sufficiently
late stages.

1. The cut position occurs at an exact-direction mark,
   with the opposite reflected position there too.
2. There is a bridge on an attached assignment spanning
   the cut. Its reflected positions lie on a level of
   $F$ or $G$ and the cut occurs on this bridge. In the
   first case the axial slot at $e$ has a horizontal tooth,
   in the second the slot at $b$ has one. In either case
   the other axial slot is on the vertical.

We give details about the meaning and uniformity of this
observation. Keep the angle direction fixed by the pure
inner axial interval, and cut the time circle as in the
earlier bridge proof. Choose an actual slot parameter on
each of the test contours with limiting position the
prescribed one, between the spanning witnesses.

All records from the local slot path can be used to
select such cuts. Indeed the relevant finite coordinates
are positions and order parameters, and one can choose
representatives to converging accuracy along the
ultrafilter. If no exact mark in the local order window
has this position, split the marks and additional
witnesses according to their sides of the cut. This
split is compact by the slot component indicators of EP:
choose an open position and order restriction missing
the cut but containing the marked data in the punctured
circle. On each actual parameter domain use the unions
of components on the two sides. The same argument works
if the position occurs at a mark elsewhere but not in
a neighborhood of the cut time. As earlier, a neighborhood
of the external cut of the circle is avoided. N §1 gives
a bridge off these marks between the two parts. By taking
compact limits at this fixed stage, retain its plane
tuples and orders, including the selected cut. Indeed
a connected passage between the two sides has to include
that position and order in its slot projection by EP.
It cannot go around the other way, by (7) and the
inner vertical interval. If needed use the actual slot
split first outside an arbitrarily small neighborhood
of the cut data, then shrink that neighborhood.

The assignment has bounded origin and level. If this is
done at successively later stages, at least one limiting
end of the bridge has slot time $t$. Otherwise its slot
projection puts a whole $f$ neighborhood of the turn on
a single limiting support (7). This is impossible since
near the contact this is a graph in height and the
passage cannot repeat an interval. The extra terminal
witnesses are separated from this time, so the end at
$t$ is a limiting mark. At such a mark the two axial
ordinates must be the respective lower ends, and the
two reflected times are the matched ones, by the
monotone correspondence on the aligned continuum. The
origin therefore approaches one of the two lower ends.
At the fixed stage the off-direction assignment actually
uses a horizontal interval from its origin, since it
meets alignment and does not stay aligned. The axial
projection on the comb also supplies the vertical
interval back to an inner height of its traversal.

C Theorem 5 makes the possible feet isolated here.
For feet beyond the end, even one such extension gives
a fixed interval extending past the end in $K$, to
which the same theorem applies. Thus the foot is the
end itself. This proves the observation. The assertions
with exact marks retain the matched limiting times
because we use marks at the cut, or with the same
position and in a shrinking time neighborhood. One may
always localize the cut decision this way.

Except for countably many levels the second possibility
is unavailable. Indeed at a nongate reflected position
on a moving assignment the support is listed, by G §6.
Equivalently, take the connected parts about an
off-direction tuple missing exact direction in the
fixed-stage data. A nonconstant plane part uses a
single assigned level, and a one-gate motion on it
moves at least one of the two reflected positions.
This lists the level, including zero. A point missed
by the exact marks has such a part by boundary bumping.
This argument only lists supports at the fixed stage.

In particular a new gate tip on a requested ray at
the reflected visit can be carried by a bridge only
if that ray itself lies on a diagonal through the
corresponding axial end. Indeed the tip is in a pure
straight interval of $K$ and the bridge contains a
nontrivial part of the ray on the way to the tip.
To see the latter directly, on a crossing with no
local exact mark at the tip, compactness separates the
marks there from the tip. The contour can enter the
short ray only through smaller radii. Thus its
intervening projection contains an interval ending
at the tip. No limiting issue arises since this
argument is at a fixed stage.

#### Rays at the reflected visits

Suppose there is a surviving new gate on a requested
ray at either of the two reflected visits. Its ray must
lie on a diagonal through one of the two axial ends,
and the corresponding tooth must be available. In fact
otherwise every shorter radius has an exact mark apart
from a countable set, by the cut observation. This puts
the whole reflected ray up to that radius in the opposite
slot by closure. The opposite visit uses the reflected
straight germ on $f$. The extra ray there cannot be used
by $f$, by W §4 applied to the two visit windows. Thus
it too is a request, with at least the same reach. If
its reach were greater, apply the same argument in
reverse to the excess, using that the original slot
misses the outer part past its gate. Equality is excluded
by the choices of radii. Here and below the entire
short reach at each visit is between the spanning
witnesses at late stages, by localization. This justifies
using the comparison on every shorter positive interval,
however small. The same reasoning applies on a diagonal
if the indicated tooth is absent.

Write $L=|e-b|/2$. The diagonal possibility requires
$X(t)=L$. For a **strict extremum of $F$** it can only
be the diagonal through $(0,b)$, since the opposite
germ on $f$ would otherwise give a constant interval
of $F$. The two germs at a reflected visit using this
diagonal cannot be perpendicular: in that case the other is the
diagonal through $(0,e)$, excluded for the same reason.
Consequently every surviving new tip at these visits
has radius greater than $\delta$ and height below $l$
by more than $\delta/\sqrt2$.

Consider the two slots near this contact. When a bridge
uses the tooth at $b$, write $C=(w,b)$ on the tooth and
$D=(0,z_D)$ for the other axial position. Put $A$ on
the right at the contact and $P$ on the left. The
identity
$$
              (Y_A-Y_P)(z_D-b)=w(X_A-X_P)                  \tag{15}
$$
uses **signed** abscissas here.
 The sign of $z_D-b$
is fixed with slack by disjointness of the maximal
vertical tracks, and $X_A-X_P>0$ by orientation and
perpendicularity. Thus with a tooth of one sign there
is a definite higher slot. If both horizontal rays are
in $K$, the star theorem at $b$ applies and the visit
uses a horizontal germ by maximality. Use its sign.
Then at every relevant bridge the opposite sign has
$|w|\le (1+1/j)\delta/j$: the opposite ray is either
used elsewhere and unavailable here, absent from the
starting window, or has the smaller final cut. In
using this fact the axial visit is fixed by its
traversal. For a point on its tooth away from the foot,
follow the slot projection to the foot in the comb.
Its limiting occurrence belongs to the same injective
interval by O §1. In particular a shrinking excursion
on the wrong ray can only belong to the specified visit.
Thus in every case the designated higher slot, say $P$
after reflection, satisfies $Y_P\ge Y_A-O(\delta/j)$.
If there is no tooth we may use either choice.

All axial positions on the vertical near the lower ends
have height at least the respective end minus
$(1+1/j)\delta$. Indeed a position below an end would
use a requested ray there and its time tends to that
visit, by the same comb argument. The upper bound on
the overrun follows from the final cut. If **one** of
the axial slots has no overrun on the vertical, every
exact mark satisfies
$$
                     Y\ge l-(1+1/j)\delta/2.                \tag{16}
$$
On a bridge using the tooth at $b$, the higher slot
itself satisfies (16) up to $O(\delta/j)$ by (15),
without any assumption on overruns.

#### Exclusion of a strict extremum

Suppose $F$ has a strict extremum at the contact.
The slot at $b$ cannot overrun on the vertical, since
then the preceding reversal proposition supplies
monotonicity of $F$. Hence (16) holds. The higher
reflected visit is inactive. Indeed if active its
surviving new gate tip could occur neither at an
exact mark by (16) nor on its only possible bridge by
(15), since $1/\sqrt2>1/2$. This contradiction also
covers the case of two active reflected visits.

Now the proof with the two cuts at $t$ in the surviving
visit argument applies in the unchanged higher window.
All that is needed there of the contractions for the
higher slot is local: the bridge reaches $t$ from one
side, and for a changed position with $\pi=t$ its later
images approach the same visit through this window.
For clarity, one can apply fact 4 on a short part near
$t$: a companion with separated last time ensures
that every sufficiently late replacement of the
changed position is represented in the slot projection.
The other way around the circle is excluded by the
vertical interval as before. Thus the two-cut argument
forces the slot at $e$ to overrun. In particular $J_b$
is monotone near the contact by the preceding reversal
proposition. Put
$$
          \epsilon=\operatorname{sgn}(l-e),\qquad Q=\epsilon F.
$$
Then $Q$ has a strict **maximum**, by the comparison
in the selection of the interval. Also no horizontal
tooth at $e$ is available: the overrun gives the
vertical through $e$ in $K$, so a tooth would force
horizontal departure on $f$, excluded by O §15.

Apply the cut observation at every starting position
of the unchanged higher window about $t$. At all
sufficiently late stages these positions have
$Y\ge l-O(\delta)$ by (15)–(16). The choice of $\delta$
after the window therefore gives **$Y\ge l$ on this
whole window**.

For the pair of strictly extremal visits take the
earlier of their two cells, which is also inactive.
Its reserved continuum in $Q\ge Q(Z)$ cannot exist.
Otherwise cut this earlier slot on the continuum.
Except for countably many $G$ levels the cuts must
be exact, since the only tooth is at $b$. But their
reflections miss the later support by the choice of
resolution. The localization in this application is
worth spelling out. Every exact mark with one slot
approaching the chosen visit has the other approaching
the matched visit by the monotone correspondence.
Thus it is in the fixed interval of strict comparison
used in making the choice. If the conclusion failed
at arbitrarily late stages, take such marks along a
subsequence, a contradiction. The same sequential
argument makes the cut observation uniform over the
shrinking window. We can therefore use the exclusion
in (14).

In the first-limit family take a subcontinuum spanning
$[s_-,s_+]$ in the higher slot, with times restricted
to that bracket. This is possible since the family
spans the visit between its specified witnesses and
cannot use the alternative arc around the circle.
Indeed apply N §1 between shrinking neighborhoods of
the two time values of the spanning witnesses. This
gives a crossing of one of the two closed arcs between
them, by connectedness away from those neighborhoods. A crossing in the complementary direction
would contain a subcontinuum spanning the free
vertical interval, impossible by (7) since this
part misses the marks.

In this subcontinuum take a further continuum from the
left face to the right face or to the first exit at
distance $\rho$ from the contact, confined to this
closed position ball in the higher slot. More precisely
use the component of a left-face point in the ball if
the subcontinuum is not already inside. Any exit lies
over $\pi=t$ by the choice of the bracket. Its position
projection $E$ contains the incoming $f$ interval up to
the contact, by fact 4, including in the exit case.

We show this further continuum stays in a single
exact-direction family with $D$ at a gate below $e$.
In fact any such mode there is relatively open and
closed. At $D=(0,e-r)$ a gate below $e$, one has
$0<r\le(1+1/j)\delta$. At exact direction
$$
             C=(0,2Y-e+r),\qquad b<2Y-e+r<b+5\rho .
$$
Thus $C$ is in a pure vertical portion, not at a gate.
Neither reflected slot can be gated. Old gates are
excluded by the position radii. The only possible
new reflected gate in the two local visits is below $l$
by the preceding ray argument. Other visits at the same
physical points are excluded by the localization of the
exact marks and of the new cuts in their cells. Hence nearby records must still use that
particular gate at $D$, and verticality of $C$ forces
exact direction. This proves the open and closed
claim.

If there is no such mode, no exact mark here can have
higher position $Z$. At that position a gate would
have to lie below $e$, by the no-overrun condition at
$b$, the midpoint and the exclusions near all four
positions. Use the cut $\pi<t$ versus $\pi\ge t$ on
this continuum, including the endpoints at the two
faces, or the right endpoint at the exit if one was
used. If the exit is used, its $\pi$ equals $t$ and
its position differs from $Z$.
The two parts of the marks with these endpoints are
compact by fact 2. A bridge as in the surviving visit
argument puts both germs on one support or requires
a point strictly below $l$ in the higher slot. Both
are impossible. This proves the claim.

The fixed $D$ gate is on the open pure overrun, so
there is a genuine vertical crossing there. Apply T2
to the further continuum, with the connected root
records above. Every level of $Q_r$ on $E$ is connected.
It is actually a singleton whenever nonempty: a
nontrivial level would give a listed conic or diagonal
line interval with center or intercept at $e-r$.
Exclude these countably many ordinates in making the
final generic gate choices. In particular $E$ is an
interval in the coordinate $Q_r$.

If both faces are reached, $E$ contains both walk
intervals by fact 4. The $Q_r$ value at the contact
exceeds both end values, forcing a repeated subarc,
impossible. In the exit case take the exiting record.
Its stage $k$ position from the margin choice differs
from the exit and is a gate distinct from $Z$, at
distance at least $\alpha$ from $Z$. It is in $E$ by
fact 4. Its $Q_r$ value exceeds the incoming endpoint
value. It cannot be on the incoming arc, since its
last time is $t$ and a gate there has its actual
unique last time, strictly earlier. Thus its $Q_r$
value exceeds even $Q_r(Z)$ by injectivity on $E$.
The subinterval of $E$ from $Z$ to that position
satisfies (14). Its folded positions occur also on
the earlier slot, by exact reflection and the margin
confining near positions to the time windows.
This contradicts (14) and proves the strict extremum
assertion. $\square$

#### Consequence for the two piecewise quadratics

Return to R §1 notation $I=[a,b]\le0$, $J=[c,d]\ge1$,
$$
 l=(a+c)/2,\quad h=(b+d)/2,\quad
 p=(a+d)/2,\quad q=(b+c)/2,\qquad
 S=\max(J_a,J_d),\quad T=\min(J_c,J_b).
$$
Assume both axial positions vary on the aligned interpolation
as above.

**Proposition.** $S$ is monotone on each component avoiding
$p$, with no exception for $Y=l,h$. On a component avoiding
$q$, $T$ has no peak over two lower values. If not monotone
there, it has a nontrivial minimum interval, with one end
at $l$ or $h$. At $l$ this is an interval on $J_c$ constant,
at $h$ one on $J_b$ constant. In particular, for $p\ne q$
the no-peak assertion for $S$ in R §1 holds as stated for
closed height ranges. Taking $p\le1/2$ by height reversal
then gives $Y<1$ off the ends, so only $l$ can be at issue.

To prove this, consider the lower range only. If an axial
overrun occurs along a subsequence, one control is monotone
across the entire range about $l$ by the earlier crossing
proposition. If neither occurs, take the dense list of
protected contacts there. At each such contact both visits
must be active by the surviving visit argument. Every new
gate tip there must be on a diagonal through one of the
two ends, by the cut and reach arguments above. Thus
$X=(c-a)/2$. In fact **both** diagonal germs occur on
the reflected passage there. If there were just one,
all tips at the two visits would require the tooth at the
same axial end. The two germs at a visit would not be
perpendicular, since otherwise the other diagonal would
also occur. A tip in the higher slot for this tooth would
therefore violate (15), since its height is below $l$ by
more than $\delta/\sqrt2$.

The selected contacts are finite inside the passage:
they use straight germs at the same position, and
intervals on a ray cannot be repeated. They are dense
among the contacts, so this accounts for every contact.
On the two local diagonals the lower quadratic is
zero on one side, strictly negative on the other. The
upper is zero on the latter side and strictly positive
on the former. Thus both are locally monotone, with
the only possible maximum of the lower or minimum of
the upper extending on the corresponding plateau.

Suppose now one of the quadratics is not monotone on
an indicated component. Return to (12), with $F$ that
quadratic. Choose an extremum over two exterior values.
It is attained on a contact, by monotonicity on the
intervening gaps. At the contact either the opposite
control is monotone, or the two diagonal descriptions
apply. Hence the selection argument above gives an
extremal component starting or ending at a contact, of
maximum type for $J_a$ and minimum type for $J_c$.
By the strict extremum assertion this component must
be a plateau. When the quadratic is $J_a$ this is
excluded by the far-end test with $\epsilon=+1$ and
the completion on a closed range. Neither test uses
an earlier crossing. This proves the lower assertion,
and reversing the height proves the upper one.

A continuous function without a peak over two lower
values decreases weakly to its minimum interval and
increases weakly thereafter whenever it takes values
on both sides of a valley. This gives the assertion
for $T$. The argument for $S$ in R §1 when $p\ne q$
needs only that the maximum of a peak of $T$ be
attained at $q$, so it applies without change.

**Corollary.** In this two-varying-slot setting, all
$q<p\le1/2$ are excluded, allowing arbitrary contacts
with the extreme rows. Indeed in this case the argument
of R §2 uses $T$ only on the side $Y>q$, where the
only potential further obstruction would be $h$.
But $h\ge1$ and $Y<1$ at interior times. The remaining
uses are of $S$ and of the strict strip theorem, with
the same endpoint inequalities as in R.

### Discarding a passage of zero degree

A link through a positive placement can sometimes be cut in two
even if there are actual connected sets running through that
placement. This matters at a constant minimum of the second
quadratic. We describe the operation first, since it changes the
choice of links used in the cyclic argument.

At a fixed finite stage keep the records of N §2 and the added
records above. Denote the midpoint and orthogonality equations
by $E=0$. Use finitely many tests, including their cyclic
translates, with distinct limiting cyclic plane tuples at this
stage. Use all cyclic orders actually present. The following
hypotheses are in the first limit at this fixed stage.

* A test consists of products of four closed parameter intervals
  on the actual contour, in the four different time windows
  of a positive tuple. The intervals within a slot can be
  chosen as a finite disjoint collection at each actual index.
  Their number need not be bounded. Use the whole gate joining
  segment in one slot $D$, and genuine passages in the other
  three. The gate ends are genuine. The parameter boxes of
  distinct tests are disjoint in the part used below.
* There is a continuous local scalar $\psi$. For some $\nu>0$
  the part $E=0,\ |\psi|\le\nu$ misses the lateral boundaries
  of the products at all late indices. This includes the two
  ends of the gate, where clearance by nonexistence of actual
  roots suffices. All these roots have both lengths bounded below.
  The degree of $(E,\psi)$ modulo two in each product is zero.
* At each of the two faces $\psi=\pm\nu$ all the limiting roots
  give a **single plane tuple per face**, distinct for the two
  faces. Take the faces of all tests distinct. In a neighborhood
  of the face in the first-limit records, $D$ must be on its
  one gate, its opposite $C$ is on that same gate line, and
  no other gate can occur. This last condition refers to
  eligibility, with the order windows retained. All the time
  coordinates on one face have oscillation tending to zero in
  the second limit.

In the applications the prescribed products and the two faces
are isolated in the root sets as closed pieces with no
additional lateral boundaries. If needed record membership in
the products, on $E=0$ in a slightly larger open slab, by
weighted clopen indicators as above. Equivalently use slightly
smaller $\nu$ after checking the boundary exclusions.

**Rule.** Use only roots exterior to the open slabs in these
products. Allow a finite chain of positive continua in the
first-limit records of these exterior roots, joining consecutive
continua at possibly different members of the **same face**.
The positive lower bound is required only for the one chain at
the one stage. Use second limits of such chains, including chains
of one member, as the new links. Then the implication from
alternating signs to a link meeting both signs is unchanged.

To see this, require equal signs on each exterior face. Given
such signs on the recorded exterior roots, transfer them to the
actual exterior roots as in N §2, with the prescriptions on the
faces protected. In detail, if the two face signs of a test
differ, use $\pm\psi/\nu$ on the intervening roots, and
otherwise use their common sign. Paste on the closed parts of
the actual compact root set. Extend as a real test, imposing
cyclic antisymmetry on the translated boxes and by averaging
the extension. Any zeros are inside boxes of the first kind.
One representative per orbit contributes degree zero. Indeed
on a box we can use the prescribed scalar itself, by homotopy
on the boundary roots and excision. The number of products is
finite on each actual contour. The small placements on this
contour still have the full-gap prescription, since the boxes
are bounded away from zero size at the fixed stage. This
contradicts the odd cyclic degree of [the network proof,
III §4](../compact/networks.md).

Here are the details of the sign separation. Work outside
the open neighborhoods of the two sign sets as in C §2.
Use those prescribed signs also where a face meets a closed
prescribed neighborhood. In the compact component space glue
the closed sets of components incident to each face, retaining
as prescriptions any signs from inside the neighborhoods by
such incidence. A conflict within a face alone is impossible
for sufficiently late stages at fixed disjoint neighborhoods,
by the time and position bounds. There are finitely many
faces. The resulting space is compact Hausdorff and
zero-dimensional: the identified classes are finitely many
disjoint compact sets, and one can take clopen neighborhoods
of them disjoint from each other before refining on their
complement. Two different prescriptions in one class give
exactly a chain as above, including a possible last jump to
a prescribed member of a face. Such jumps can use singletons.
Outside the neighborhoods all lengths are bounded below at
late stages, and the finitely many faces are positive as well.

Every chain using a face, unless constant in plane tuples, has
the description of a network of G, with the line and directed
direction at each used face among its symbols. For clarity,
take first a component meeting a face. Near a face a nonconstant
motion is a mirror on the specified line, since the only gate
is tangent there. If the whole component moves, there is such
a motion, by taking a component out to a small position sphere.
With the records including the product restrictions one can
first take a closed neighborhood in the indicated windows:
at a limit of the same face tuple inside the slab the product
cannot change. Alternatively, the tangent one-gate component
through the face either reaches a two-gate node or is the whole
component, as in G §6b. Near this tuple the opposite position
is on a pure portion of the gate line. If the opposite moves
along the line this is the tangent symbol of G §6b. If it
stays fixed, the other pair moves on a perpendicular length
interval. Any node reached while this is the only motion still
has the original tangent gate. If the tangent part is only
this length interval it admits no transverse assignment at
the original gate, by G §5, since the perpendicular of the
moving pair is then at a fixed projection and the moving
line is listed. In the case with no nodes at all simply use
the indicated line for a lone length interval. These facts
give the asserted symbol and direction. Consecutive components
share this symbol. A constant plane component cannot change
the face tuple. Hence all the axis graphs join as claimed,
and an odd-shift invariant class is impossible as in N §1.
This proves the needed clopen separation on the quotient,
with the cyclic convention of N.

The second limits are compact as a class by diagonal choice
and are connected, since each jump in the retained data has
size tending uniformly to zero. Shrink the prescribed
neighborhoods as before. This proves the rule.

In using a chain, one can take disjoint copies of its continua
and join consecutive face records by an interval, with plane
tuple constant and the time data interpolated over the short
intervals. These intervals are entirely at the common
direction. Thus a continuum off that direction still belongs
to **one original member**. All bridge and interpolation
arguments of N §3 and O §§1–3 apply unchanged. In particular
the first-limit position projection in a supported slot of
a single-axis chain is still connected on the straight line
with its perpendicular segments. At the second limit the
times and orders are the usual ones, since the interpolations
have vanishing size. We will specify separately below how we
use the fixed-stage passage arguments where a contiguous
subpath, as opposed to a connected projection, is required.

#### A tooth at the other end

Suppose now there is a valley of $T$ on a component avoiding
$q$, with a nontrivial minimum interval having one end at $l$.
Use (12) with $e=c,\ b=a$ in the notation of R, so that $e>b$.
We use $b$ for this latter **local** anchor until the end of
the argument. Write $F=J_e,\ G=J_b$. Orient the reflected
paths so the contact $Z=(r,l)$, $r>0$, is at the **last**
time $t$ of the plateau. Then $F$ is nondecreasing through
$t$ and strictly exceeds its plateau value immediately after
$t$. Also $G$ is nondecreasing nearby. Indeed it is monotone
there by the result for $S$, and $G$ increases on approaching
$t$ along the plateau. Both controls are in force on a small
height band about $l$, on the component in question.

In particular the folded path is an injective graph
$(x,l+V(x))$ in increasing $x$ near $Z$, with $V\ge0$,
$V(r)=0$, and $V$ strictly decreasing on the left.
To see this, add the changes of $F,G$. Their sum is
the change of $2(x^2-V^2)$, and their difference is
$2(e-b)$ times the change of $V$. Equivalently interpolate
their increments using the mean height between the two
anchors. This gives strictly increasing $x$ by absence of
pauses, and a Lipschitz bound on $V$ since the mean height is
strictly between the anchors. Include the entire initial
horizontal interval to the right, if present, and a little
more. It has to end, since $x$ increases along it and the
passage ends at width zero. Neither control switches during
this enlargement.

**Claim.** There can be no contiguous passage on a fixed stage
from the upper vertical at $b$ to a horizontal tooth at $b$,
confined to that cross, with no gate at $b$. This holds also
for an original genuine passage.

Indeed take the plateau cut in the pin degree (13) for
$\epsilon=-1$, with a small modification. Take the end on
the right **past** any initial horizontal interval, with
$V>0$, $F$ strictly exceeding all preceding values in the
square, and regular as in V (1). This is possible arbitrarily
soon after the horizontal interval. On any initial part after
that interval there is an open subinterval of $V>0$ on
which $F$ varies. Otherwise, on each component of $V>0$ it
is constant, forcing $V$ to decrease from zero as $x$
increases. Choose a positive derivative point of the
Lipschitz nondecreasing $F$ there, giving the required
comparison from the end. The other end lies just inside
the plateau. This square has both end heights above $l$
and the entire height excess as small as desired. It still
has odd degree for every sufficiently small off-axis
$D=(u,e+v)$ with $v>0$, by the same argument with the two
triangles.

Trim the given passage at $b$ so the vertical end is
strictly above every output and the other end has fixed
nonzero horizontal displacement $w_0$ from $b$. Use
short pieces below the distances to the gates. Write
$C=(w,b+z)$. Move the horizontal end down to
$(w_0,b-\eta)$ and then across to $(0,b-\eta)$ for
fixed small $\eta>0$. At pins tending to zero a root
on the added portions would require $z=0$ by height
sum, both heights $l$, then $w=0$ by perpendicularity.
Thus there is no end root for sufficiently small pins.
There is no square boundary root with $z\le0$ by
the strictly positive height excesses at its ends.
Deform the path to a vertical traversal, first removing
horizontal deviations below and on the row and then
straightening on the vertical. The same checks and
(13) give clearance. These are homotopies on the actual
paths using limiting clearance.

The argument starting at “We record the exact consequence”
in the test close to the contact applies. It needs only
a genuine $C$ confined in the limit to the cross, a uniform
positive lower bound for $X$, and arbitrarily small height
excesses. In particular the bound at a bend follows again
from the height sum, and the angle still tends to zero
on an initial straight germ. Thus there is no $v>0$
arbitrarily early. The completion on a closed range rules
out the valley. This proves the claim. The earlier crossing
test itself rules out a genuine vertical through passage
at $b$.

#### Obtaining two genuine graph passages

Enlarge the list in the schedules of cuts by the ordered
pairs of plateau contacts in question. These are countable:
a nontrivial constant interval of a specified quadratic
contains a rational parameter, and we use its maximal
interval with a choice of one end. Include both reflected
germs, small time intervals on which the two folded graphs
agree and are injective, and the two specified axial
visits. Each latter visit comes from a maximal straight
traversal. Avoid the listed positions as old gates, as
before.

For each pair of inactive reflected visits on this list
take a compact graph patch about the contact. Choose
small time windows in the two cells as in the strict
extremum test, with room on each side. If any folded
starting position over the earlier window misses the
patch, reserve one such position. It has positive
distance from the patch. Take the later stage so fine
that this position is missed over the matching time
neighborhood. Use the clearance on the rest of the
neighborhood as in the strict extremum test. Choose
a smaller window on the later side whose positions
have reflections too close to the contact to occur
outside the earlier window in the fixed comparison
interval. This is possible by injectivity on the patch
and the uniform estimates at the starting stages.
The restrictions are finite and can be imposed in
the given order of the cells.

Here is the application to an ordinary link spanning the
contact. The tooth claim rules out use of a tooth at $b$
by an attached assignment returning to alignment there.
Otherwise the projection from an inner vertical position
to the tooth supplies the prohibited passage. In a short
neighborhood in the comb no other tooth is possible above
$b$ by C Theorem 5, or below it if extended. Trim at last
and first hits using N §2. The $C$ slot cannot overrun
$b$ either, by the crossing test.

The $D$ slot must overrun $e$. Otherwise the only possible
tooth is at $e$. It cannot have both signs in $K$, since
J §1 and maximality would give a horizontal departure on
$f$ at $e$, already excluded by O §15. Hence by (15)
with the roles exchanged one higher slot has height
**at least** $l$ on every such bridge, as it does at
the exact marks. No surviving new tip is possible at
this higher visit: by the ray argument it would be
strictly below $l$. This visit is therefore inactive.
The two-cut argument now forces an overrun after all.

Thus $K$ has the vertical through $e$. There is no tooth
there at all by J §1 and O §15. Neither reflected visit
can have a new tip, by the ray argument. They are both
inactive. Now **every cut** in either shrinking time
window is exact, since neither tooth is available.
Consequently the reserved off-graph position could not
have existed in the earlier window. Indeed its exact
reflection must occur over the matching time neighborhood
by the cut observation. The later smaller window must
itself lie on the graph, by applying the same observation
in reverse.

All these assertions are at sufficiently late fixed stages.
They apply to the whole indicated slot windows on the
actual contours in the first limit, not just the projections
of the given root sets. We have used that the cuts of a
slot passage between the witnesses may be prescribed at
any of its positions, and the final cuts leave the windows
unchanged.

Every record in either window with $\pi$ the specified
contact time now has the actual contact position in the
first limit. Otherwise its sufficiently late descendants
are gates approaching that position on the graph. They
stay in the same window as positions of the starting
contour by fact 4, applied to the whole interval with
room on either side. By fact 3 they must have their
own last times on the graph, impossible. By compactness
and fact 2 arbitrarily small brackets in last time can
therefore be used as true passages through each contact.
Their limiting images stay in the graph, they have ends
on opposite sides, and there is no gate on them.

#### The cut in the cyclic degree

We apply [Appendix X](vertical-center.md) with
height reversed. For clarity, its lower anchor $a$ is our
upper $e$, its upper anchor $d$ is our lower $b$, and its
$g$ is our $F$. Its inward ray is available on the given
nonconstant traversal. The far end of the plateau and a
little more lie strictly above $l$ and below the switch
height of $T$, with the endpoint regularity used in the
earlier pin tests. There is no genuine vertical through
passage at $b$. The two true sides of the new gate
$$
              D=(0,e-\delta_D)
$$
meet the conditions of X1. To justify using this
gate, any exact mark with reflected position $Z$ has
to use a gate below $e$. Indeed $C$ has no overrun,
the two reflected visits are unchanged and ungated
there, and in a sufficiently small neighborhood of
the four listed visits only a new gate is possible.
The conclusion at exactly $Z$ uses the midpoint:
if the two axial heights differ from the endpoints,
a gate below $e$ or above $b$ is needed. An old gate
on the inner ray at $b$ cannot serve, since the
possible change is at most the final overrun bound,
chosen smaller than all such distances. Thus the
overrun gate must have survived, by the exact cut
at $Z$.

The pure ray has no greater retained reach. Take
the outer ball of X1 before choosing the final radii,
missing the old gates and the other listed centers.
Use first exit from this ball on either side. A
second new gate at this visit before exit is also
impossible. It would be on the continuation opposite
a straight sloping departure. That departure must
rise, since otherwise the completion on a closed
range excludes the valley. A genuine passage from
the overrun gate to the opposite, descending sloping
ray is forbidden by the first assertion of X2,
which uses neither retained-side hypothesis.
At different visits to this same center use the
chosen separating windows, with an intervening
position outside the ball.

For each finite list of candidate contacts, do the following
whenever these hypotheses and the genuine graph windows
just described are available. It is enough to use one
test per cyclic orbit with the given four visits, position
tuple and chosen gate. Use a fixed choice of which reflected
slot to call $P$. Choose the brackets and boxes after the
actual radii are set.

* Use the whole join for $D$. At $C$ use all the true
  passages of X4 near the specified visit, in its box about
  $(0,b)$, that approach $(0,b+\delta_D)$. More precisely
  keep those meeting a small closed neighborhood of the
  latter point with the uniform endpoint exclusions of X4.
  Use the asymmetric version there if the opposite
  continuation at $b$ was cut too. Choose the box with
  room inside a small visit interval. Its time boundaries
  can be chosen outside the box, since the axial visit
  has a vertical arm and a nonconstant continuation.
* Use a short closed interval in the last time of $P$
  about its specified time, denoted again by $t$. At the
  two ends take last times with only the true positions.
  Use all intervening actual parameters. Thus the two
  end values of
  $$
                \psi=J_{e-\delta_D}(P)-J_{e-\delta_D}(Z)
                                                               \tag{17}
  $$
  have strict opposite signs. Indeed $J_{e-\delta_D}$
  differs by a constant from a strict convex combination
  of $F,G$ and is strictly increasing in our graph order.
* For $A$ take all true passages through a smaller position
  neighborhood of the reflected contact, confined to a
  slightly larger one within the guaranteed graph window.
  Here and in $C$ one uses components of the preimage of
  the open larger neighborhood, closed off at their ends.
  The radii can be taken with strict margins between the
  two neighborhoods. The $A$ time boundaries are away
  from the larger neighborhood. On polygons choose regular
  radii or rectangles so the closed passages used at a
  given index are finite and disjoint.

Use the order of choices of X4–5. Choose the inward
depth of the $C$ box first. Choose both reflected
neighborhoods so small that the midpoint outputs at
the gate are in a neighborhood of $(0,b+\delta_D)$
where $K$ is purely vertical, with the height excesses
as small as required in X4. The ends in $A,P$ have
fixed positive separations from $Z$. Then choose
the two prefixes of the retained sides of $D$ and
**last** the outward depth and width of the $C$
box. Only actual limiting roots need to be inside
its width, since there the output is exactly on the
vertical. Each product then has degree zero for
$(E,\psi)$ by X4–5. The proof there allows
backtracking in the three true slots.

In the first limit the two folded reflected positions
coincide at every root in the product. Thus $\psi=0$
requires precisely the specified contact and all lateral
boundaries are clear. This holds uniformly for the finite
collections at the original indices by the same subsequence
argument as X4–5. At an end of the gate we use nonexistence
of actual roots with all four vertices genuine. Use the
slab rule with $\nu$ sufficiently small. On each face
(17) specifies a unique folded point, and then the entire
plane tuple. Its mode is open in the root records there:
the three true positions are separated from eligible gates
in their windows, the $D$ gate is fixed and the $C$
position is locally on the vertical. Choose $\nu$
successively, avoiding equalities with any already chosen
face tuple by strict monotonicity. The products can be
confined to windows of
diameter tending to zero in the stage times and positions.
Use the separations of the finite list in choosing windows
and radii. Distinct choices with the same four visits,
the same ordered position tuple and the same gate require
only one bracket. At a given axial overrun the gate line
and the coordinates are fixed. The reflected germs and
the other axial visit are specified by those data.

We spell out two details concerning the ordering of choices.

1. The graph windows are a condition on the starting
   contours, independent of a root family. Protect the
   larger earlier window and the smaller later one in
   the finite schedule. Use these windows as the check
   for the true graph condition, and the listed pure
   rays and plateau data for the other checks above.
   Thus all tests are decided **before** taking the
   sign obstruction on the exterior roots. We do not
   need to know which connections the test will cut.
2. For any fixed candidate, protect comparison intervals
   for its four visits. On a reflected comparison interval
   the contact occurs just once, so by the earlier window
   choices all starting positions sufficiently near the
   contact lie in the indicated graph window. This
   clearance can be chosen separately at each fixed stage.
   For $C$ choose a shrinking window in the schedule.
   On the traversal side protect the positive distance of
   the rest of the local traversal to $b$. On the departure
   side choose the bounding time with $f$ off the vertical,
   by maximality. Protect this strict separation at the
   starting stage. A supported projection containing an
   interior vertical interval cannot reach the box near
   $b$ in the indicated visit from outside this window:
   on the first side use the protected distance, and on
   the other it would have to cover the bounding time
   on the comb. Near $b$ this would require a tooth at
   $b$ itself, already excluded. As before, the fixed
   limiting visit is specified by the time interval on
   the comb, not merely the position. This proves the
   needed localization even for returns on the departure.

#### Checking the exterior links

Take a chain from the slab rule. When it has one axis,
the preceding arguments with the schedules still apply,
with the following details about the face jumps.

* All jumps are exact marks. They use the given common
  direction and, in a one-axis chain, the given axis.
  The slot windows of the finite list can be kept
  disjoint for distinct listed times, individually in
  each slot, before fixing the starting stages. Use a
  smaller inner window for the positions and times of
  each face at a listed visit. This is possible by the
  separations above. For an active visit use its
  incidence windows and the localizations of its new
  gates. A sufficiently short inner window can always
  be taken inside the outer one. Choose protected cuts
  and witnesses between distinct such windows. Thus
  interpolating the short jumps cannot skip one of
  the bounding times in the preceding paragraph. One
  can equally use cuts of the circle inside the cells
  and use the unaltered last-time coordinates on
  unaffected windows.
* In a supported projection any crossing from a
  nontrivial vertical to a tooth starts in an original
  piece. The foot of that tooth is not a gate in the
  applications at $e,b$. Face positions on the supported
  vertical are in pure punctured intervals. A crossing
  to the other side of an axial end also contains a
  passage in an original piece across that end.
  Indeed at a fixed stage there are finitely many
  jumps and their positions miss the end. Use the
  subcontinuum between nearby opposite levels avoiding
  them. For a tooth one may use the last part from
  the vertical to a point of the tooth, again in a
  single piece by taking the vertical level sufficiently
  close to the foot. To see this even for a piece
  entering the foot from an excursion use the simple
  path in the finite union of the connected comb
  projections. Subdivide this path at the finitely
  many connecting positions. A subpath through the
  foot lies on a single projection, since connecting
  positions elsewhere have positive distance from the
  foot. Use the contiguous passage property within
  this member, trimming the approximations as above.
* For a cut in a reflected visit on the finite list,
  any jump wholly outside that visit is harmless.
  No connecting part off the marks uses a jump. The
  ordinary cut observation therefore applies verbatim
  in a protected window with no jumps. A chain
  spanning that window has a connected part in an
  original member spanning it, unless it uses a face
  within it. To verify this, cut the circle as in the
  surviving visit proof, or use the alternative
  crossing of the fixed inner vertical there. A jump
  cannot span that fixed open interval as the mesh
  shrinks. Nor can a whole chain round the other way:
  none of the exact marks is inside that pure vertical
  interval at late stages, and the crossing off the
  marks is on one attached support.

There is no ambiguity from a different test at the same
reflected time. In detail, the mirror line in such a chain
is already fixed by an inner vertical, exactly, at all late
stages. For a protected contact a jump meeting the protected
visit window must have been selected at that visit itself by
the finite separations. A nonhorizontal germ on either side
there determines at most one plateau anchor, by subtracting
the two quadratics. This leaves at most two choices, with
the other anchor then fixed by the row. In a sequence of
such jumps tending to the contact, the two axial positions
must be the given ends by the height sum. The matched
reflected visit is fixed by the germ. The axial visits
are specified as well: for a given end and direction
there cannot be two traversals on $f$ using its same
initial ray. The opposite extreme of the height range
cannot have this local folded germ, which has a strict
change of height on the plateau. Thus a jump here is
from the very test under discussion. In particular, in
the strict extremum proof there is no such jump: at a
tested contact both controls are locally monotone.
In the proof with neither overrun a jump would itself
give an overrun. This verifies the uses of the earlier
contact results for the chains, including the genuine
connected sets needed for T2.

Now suppose an exterior link still admits the proposed
valley. Its test was on the list at all late stages.
If a jump occurs in the protected window it is from
that test, so the test was made. Otherwise the
ordinary cut and graph argument applies in both
reflected windows. It proves that the fixed-stage
conditions for making the test held in this case also.
In particular the earlier-window argument is not
using an assumed sign change through a discarded slab
to decide whether to discard it.

Take a connected crossing in the $P$ slot of its
chosen bracket between the two end times, confined
to this bracket. For a face jump in the bracket use a
formal interval at the fixed plane tuple as above.
Its two $P$ times are strictly inside the bracket, by
(17) and the end clearances. The only such jumps here
are from this test, so the crossing has actual end
records with the specified end positions.

This whole crossing has the exact mode at the selected
$D$ gate. Indeed the mode is relatively open and closed
as in the strict extremum proof: $Y\ge l$ on the graph,
$C$ is in the pure punctured vertical above $b$ and no
other gate is eligible there. This remains true on an
inserted interval of a face. If a jump occurs, it already
has that mode. Without a jump, the argument cutting at
$t$ in the strict extremum proof applies directly.
A limiting exact mark at $Z$ must use the selected gate.
The only other possibility is a bridge through the cut
without this mark, excluded by the graph window and the
two-cut argument. More directly, a connected set spanning
the bracket in one original member includes $Z$ in its
$P$ projection. A bridge spanning its position cut requires
one of the two excluded teeth.

But (17) has opposite signs at the two ends, and the
position data are continuous through all inserted
intervals. In this mode every root in the crossing
with $\psi=0$ is inside the removed slab, by the
window localizations. An inserted interval has
$\psi=\nu$ or $\psi=-\nu$. This contradiction removes
the valley.

**Conclusion for the two varying slots.** In the cyclic
obstruction, for these exterior links, $S$ is monotone
off its switch and $T$ is monotone off its switch, each
on every connected interval in question, with both
extreme heights allowed. The proof for an upper contact
uses height reversal. This assertion about $T$ uses
the zero degree argument. It does not assert the
nonexistence of arbitrary connected sets through a
minimum plateau on the unmodified roots.

### An axial visit that stays fixed

Return to an ordinary reflected passage between two different
axial positions, with distinct visits at each end, as in R.
We study an aligned interpolation with one axial slot $D$
fixed. Use the same assumptions on the hull of the marks
and on the terminal witnesses as in the two-varying-slot
argument. We need control of the **whole** set of marks
in the application here. In particular the specified axial
slot is stationary throughout that interpolation, not
merely on a single subarc of it.

Write $O=(0,0)$ and $U=(0,1)$ for the two ends,
$(\pm X,Y)$ for the reflected positions and
$$
      D=(0,e),\qquad C\ \text{on}\ [b_0,b],\qquad
      l=(b_0+e)/2\le Y\le h=(b+e)/2,\qquad
      F=J_e=X^2-(Y-e)^2 .                                    \tag{18}
$$
Enlarge $C$ to its maximal vertical traversal. It covers
$-e$ and $2-e$ and can have neither $0$ nor $1$ in its
interior by S. Hence either $b\le0$ and $e\ge2$, or
$b_0\ge1$ and $e\le-1$. Throughout, $Y-e$ has one strict
sign. We will use the single-anchor theorem of R
(the proof[†](#ref-one-anchor-lens)): monotonicity
of $F$ on this entire passage is impossible.

There is a simple reduction if the specified visit is
interior to a vertical traversal. Enlarge both traversals
to maximal intervals. Both extreme rows of their sum
are now missed, so R §1 gives the two monotonicities
directly. One other situation reduces to the same test
with extreme rows allowed. Suppose the visit starts a
vertical traversal, say $[e,e_1]$ with $e_1>e$, and at
arbitrarily late fixed stages the full projection
of $D$ has an axial position strictly above $e$. On those
stages use the two-varying-slot argument at the lower row $l$. There
is no upper contact for the enlarged range.

Here are the details of this last use. It is $C$ that
supplies the vertical interval of fixed positive size
for the direction and for cutting the time circle.
The actual maximal traversals supply both controls of
R §1 off the extreme. In the cut observation, the
vertical segment from a $D$ tooth or negative overrun
back to an inner height need only exist at each fixed
stage. A tooth above $e$ tending to it is excluded by
purity on the given ray. Below $e$, any one extension
in $K$ gives the same conclusion by C Theorem 5. Thus
the foot is exactly $e$, and when there is an overrun
there is a fixed-stage crossing. The length on the inner
side need not survive the second limit: the comparison
at a crossing first fixes this stage, then uses arbitrarily
small squares. For a crossing needed at the far end of
a plateau, the far test instead uses the actual traversal
on $f$. The tip, displacement and zero degree tests use
only the upper bound on the overrun and the specified
rays on $f$ and in $K$. In particular when it is $D$
that has a tooth or overrun its limiting axial visit is
already specified. For face jumps use the crossing and
separation checks above. This proves the reduction to
the two controls. Reverse heights for the other direction
of the traversal.

We consider the remaining case. The visit at $D$ has
positions of $f$ off the axis arbitrarily close on at
least one time side. It has no horizontal germ by O §15
and the single-anchor theorem. If it has a vertical germ
in one direction, assume henceforth that no projected axial
heights at late stages are strictly in that direction
from $e$.

#### A pure vertical position near the visit

Use the pure initial positions of
[Appendix Y](vertical-center.md). In applying that
proof the stages for $D$ can be the original starting
contours, including the lifts of first-limit positions
retained by the final cuts. In fact every position on a
new join lifts in position to either of its ends. The
starting time tends to the specified visit by the
vanishing diameters in time. Only the original W stages
are needed for the auxiliary pin tests.

Here and below we use one further generic restriction.
On each listed vertical line let $L_0$ consist of the
relative boundary of its intersection with $K$, together
with the interior points there at which $K$ is not
locally just that vertical. It is closed nowhere dense
by C Theorem 5. Exclude gates on that line at heights
in $L_0$ and at heights $2y-z$ with $z\in L_0$ and the row at $y$ carrying a
nontrivial horizontal interval in $K$. There are only
countably many such rows. As with the earlier gate
exclusions this leaves residual choices, since on a
vertical free patch height is an interval coordinate.
A free patch on a different line or a graph uses the
restriction on this vertical only where it lies on it.

At every sufficiently late stage the full projection
for $D$ includes a pure vertical position different
from $(0,e)$ between the extreme exact heights, inclusively.
Indeed if the heights differ, the intervening interval
occurs in the full projection on the comb. Take a pure
position on it, or the singleton itself if pure.
Its time tends to the prescribed visit by O §1, since the limiting projection
is injective there. The remaining alternative is just
one exact height $z$ in $L_0$. Here $e$ itself belongs
to $L_0$ by the off-axis departure.

In this last alternative $D$ cannot be a gate. The
argument of the short supported slot applies with
$J_z$ in place of $Q$. On bridges with origin at $z$
the level is constant. Otherwise $C$ is at the origin
at both aligned ends and $Y$ and $X$ are fixed. The
values on all exact marks are connected, also allowing
jumps at a common plane tuple. At a gate of a reflected
slot the value is fixed. A gate at $C$ specifies a row
carrying no horizontal interval by the new exclusion, so
gives a compact nowhere dense set of values. Thus $J_z$
is constant. On taking limits $F$ is constant on all
limiting marks. The same applies at any additional aligned
end attached on one assignment: if $C$ changes between
the two aligned states the origin must be $D$, otherwise
their heights and levels agree. Use the closed condition
of this common value in the interpolation, as in the short
supported slot proof. This contradicts the two different
end values of $F$ if the alternative persists.

Thus Y gives monotonicity of $F$ on every component
of $l<Y<h$. We next give the comparisons needed at
$Y=h$. Their versions at $l$ follow by reversing height.

#### Two tests on the departure

Write $D=(u,e+v)$ on the chosen departure. We record
two variants of the pin degree that need no bounded
variation. A comparison at the upper row always uses
$Y\le h$. The vertical output with zero pin is
$2Y-e\le b$.

**Far end.** Suppose an extremum of $\epsilon F$ over
two lower values is attained on a nontrivial plateau
starting on the row and ending at an interior height.
Assume monotonicity near its far end, with strictly
lower values immediately beyond. Then sufficiently
early on the departure there are no off-axis positions
with $\epsilon v<0$.

Indeed take the square from a pure plateau cut to a
short way past the far end, in the interior height range.
The first endpoint has strictly increasing
$\epsilon J_{e+v}$ inward on the plateau, since $Y$
decreases and $\epsilon v<0$. At the other endpoint
use Y1, minimizing $\epsilon(F-2\epsilon\eta Y)$
on a short exterior interval, $\eta>0$ small, with
the pure-output or horizontal choice of X2. For
$0<-\epsilon v<\eta$ there is the strict inward
comparison at this end also. The degree is odd by
the two triangles. Run the pin from the pure initial
positions above. The initial face and exterior end
are exactly Y1–2. At the plateau cut use X3. In
particular $u=0$ or $v=0$ there, so any horizontal
motion to the terminal pin must itself start on the
axis. Vertical motion to that pin on one assignment
is impossible since it requires vertical motion of
a reflected slot on its plateau. For a slanted
exact direction use the finite-line argument at the
pure cut in X3, counting also a gate of $D$ as in Y2.
This leaves only the horizontal interval back to the
axis in Y3. These verifications work with either sign
of $Y-e$, by reflection in height (the sign for $v$
in Y1–2 is chosen accordingly).

For precision, if every sufficiently early off-axis
time with a specified strict sign of $v$ has such a
horizontal interval back to the axis on $f$, none
of these times can occur arbitrarily early. On its
component off the axis the ordinate is constant up to
the time in question, and then remains so by continuity
and the same conclusion at every nearby time. There
can be no return to the axis on that component by
nonrepetition. A component of this kind therefore runs
to the end of the small window. It cannot start at the
original visit with that strict sign.

**Near end of a maximum plateau of $F$.** Suppose a
maximum plateau for $F$ starts at $h$, with monotonicity
on approach and strictly lower values immediately
before. Then sufficiently early on the departure there
are no off-axis positions with $v>0$.

Cut the square inside the plateau near the contact and
at an exterior time on approach. Use the strict inward
comparison for $J_{e+v}$ from that cut for $v>0$.
For the exterior end one may minimize $F+2\eta Y$ on
a short interval of strict overall inward increase,
as in Y1. At both ends there is strict inward comparison
for $0<v<\eta$. The folded passage on this square is
injective by monotonicity of $F$ and the branch argument.
The two-triangle degree applies on the vertical, since
the output $Y(s)+Y(r)-e-v$ is strictly below $b$ and
in its pure punctured interval. Use compact pin intervals
with $u\ne0,\ v>0$, and a genuine traversal of the
required vertical range for each. Thus M §3 gives local
straightness, with horizontal, vertical or reflected
vertical direction. In the last case the slope in $u$
over $v$ has absolute value at most $L|u|$, with a
uniform constant, since $C$ is vertical and separated
from $D$ in height. A slanted line of this kind cannot
reach the axis. A straight interval in $u\ne0,\ v>0$
cannot have both ends on the union of the axis and the
row $v=0$: a return to the same line is impossible, a
horizontal cannot reach that row, and a vertical cannot
reach the axis. Nor can it start at the original visit.
This proves the assertion.

Consequently a maximum plateau of $F$ over lower
exterior values, with monotone germs at both ends,
is impossible. It must touch an extreme row, by
monotonicity in the open height range. A contact
is an endpoint of the plateau since $Y$ is injective
on it. If both ends are contacts use the near test
at the two different rows. Otherwise the near and
far tests together apply. Only a horizontal departure
would remain, already excluded.

#### Short turns at a crossing with no second control

Suppose there is a fixed-stage crossing at $b$ as in
the proposition about (12), reversing height. We do
**not** assume the second control in that proposition.
Trim the crossing about $b$ below every gate distance,
so the passage is genuine with limiting image on the
cross, vertical ends strictly bracketing $b$. Work on
a small closed time interval about a contact with
$Y=h$, so close that the height outputs fit this crossing,
and with width bounded below.

**Claim.** There is no peak of $F$ over two lower values
in this interval. There is also no strict local minimum.

First suppose some two open gaps of the row $Y=h$
have opposite strict changes of $F$. Here a gap can be
cut short by an endpoint of the interval. On each gap
$F$ is monotone. We can take one time inside each gap
with a strict inward comparison for $\epsilon F$,
where $\epsilon$ makes both inequalities increasing
toward the intervening part of the interval. We can
also arrange that the two selected positions are each
unique on the whole interval.

To see the last detail take compact subintervals of
variation inside the two gaps. Only finitely many other
gaps can reach their heights by uniform continuity.
The intersection of two disjoint closed gap pieces in
position has nowhere dense $F$ values. Otherwise take
an open interval of common values. At levels other than
plateau values the two folded positions must agree.
They agree in the limits from each side too. On a
plateau both traversals fill the same arc between these
limits by injectivity on the branch. Thus there is a
common nontrivial arc on disjoint time intervals, which
is impossible. In applying this observation trim the
other gaps to compact subintervals containing all possible
coincidences, away from the row. Avoid the resulting
finite list of closed nowhere dense sets and the countable
plateau levels. This gives the desired choices and leaves
open intervals of levels for small adjustments.

For $v=0$ use these two times as square ends. For either
strict sign of $v$ use the adjustment of Y1 to give
the strict inward comparisons for $\epsilon J_{e+v}$,
retaining uniqueness of the end positions. The ends
need not have equal $F$ values. This still gives odd
degree on each of the three pin ranges with $u\ne0$
small. Indeed at zero pin a boundary equality on the
vertical requires both times at the same end. The
inward inequalities give boundary clearance, and
the two-triangle proof uses just these comparisons
and the absence of other coincidences with the ends.
For a horizontal detour of $C$, projection to the vertical
creates no boundary problem since both square ends
are strictly below $h$ and the sum on the detour is
$2h+v$. Each pin, including a pin with $v=0$, therefore
has a whole neighborhood of odd degree for the chosen
square.

Now apply the argument of the test close to the contact
after (13), on the entire open set $u\ne0$. The pin
path locally lies on one line or on a reflected cross.
There is at most one bend on each component. The
nearly vertical leg at a bend cannot reach the axis:
the bend has $|u|\ge c|\theta|$ and that leg has
absolute slope in $u$ over $v$ at most $3|\theta|$.
A straight component also cannot return to the axis.
Thus arbitrarily early off-axis times force an initial
straight germ. At the starting visit the possible
directions of $CD$ all tend to vertical, since on a
horizontal detour both reflected heights must tend
to $h$. An oblique germ is impossible as before.
This contradiction proves that all nonconstant changes
on the gaps must have the same orientation.

Consider now a turn in the interval, with an interior
maximum of $\epsilon F$ over two strictly lower values.
Orient so that $\epsilon F$ is nonincreasing on the
gaps, and trim to equal end levels with strict inequality
between them. Every increase across a level interval
must attain **every** intermediate value on the row
$Y=h$. Indeed the first upward hit cannot be inside a
gap. Two increases on disjoint time intervals over a
common open interval of levels would therefore repeat
a horizontal interval, impossible. It follows that
$\epsilon F$ is nondecreasing up to its maximum interval
and nonincreasing afterwards. A decrease before a
maximum would require two such increases, one from
the first end and one after the decrease. An increase
after the maximum similarly repeats a rise.

The increasing arm up to the first maximum is a
horizontal interval. Its folded path is injective by
monotonicity. Its image contains the entire horizontal
interval up to the maximum by the preceding observation
and closure, hence follows this interval between its
ends on it. If necessary start the arm at an inner
horizontal value. For $\epsilon=1$ a nontrivial
maximum interval is already excluded by the plateau
tests. It remains to exclude a point extremum for
either sign.

Write the extremal position as $(r,h)$. On the descending
arm for the signed function, immediately after the turn,
we have $Y<h$, since returning to the row would repeat
a point interior to the horizontal traversal, contrary
to S. Put
$$
              x_H(s)=\sqrt{F(s)+(h-e)^2}.
$$
These horizontal widths are in the interior of the
preceding interval, tending to $r$. Take a short part
so all such widths on both copies are in pure punctured
horizontal intervals. Then $|X(s)-x_H(s)|$ is strictly
positive, tending to zero.

There can now be no sufficiently small nonzero pin
$(u,e)\in K$. Indeed assign one slot to this descending
arm, and the other to the opposite horizontal, choosing
left and right so the difference $X(s)-x_H(s)$ has
the required sign for $u$. Take $C$ on the pure vertical
at $Y(s)+h-e$. The horizontal output after midpoint has
width $X(s)\pm u$. The residual after elimination is,
up to sign,
$$
                       x_H(s)^2-(X(s)\pm u)^2 .
$$
It has both strict signs. Trim between strict witnesses
so that both outputs stay inside the two pure intervals
with slack. For example take a compact passage between
a smaller and a larger value of $|X-x_H|$ than $|u|$.
All roots on it have the indicated clearance, so one
can trim across a sufficiently thin closed band about
$|u|$.

Apply the argument of the right-angle test[†](#ref-right-angle)
§1. Vary the pin over a short genuine passage with
distinct limiting ends inside the resulting neighborhood
of odd degree. Use W on the descending arm and genuine
traversals at the two outputs. Only the descending slot
can be a gate, so it is fixed on a first-limit component
spanning the pin interval. A mirror with the horizontal
slot stationary would put the pin on the vertical line
of $C$, impossible. If that slot moves in a tangent mirror
the two reflected slots have to be on its horizontal
line, impossible since the descending slot lies strictly
below it. A principal motion cannot have the two adjacent
moving outputs on perpendicular lines, by G §5. This
proves the exclusion of the pin.

To finish, take a short strict turn about the point
extremum with one end in the open horizontal and the
other on the descending arm below $h$. Use M §1 or
simply equal inner levels off the plateau values on
the two monotone arms. The end positions are distinct
and unique, and the off-row end can again be adjusted
by Y1 for either sign of $v$. At the horizontal end
a boundary root on a detour of $C$ would require both
times near that end as the pins shrink: both heights
tend to $h$, and the widths agree in the limit by
perpendicularity. There both heights are exactly $h$,
impossible for $v\ne0$. Thus the odd degree still
applies. There are no off-axis pins with $v=0$ near
the departure by the preceding test. We obtain the
same contradiction on all of $u\ne0$ as in the case
of opposite gap changes. This proves the claim.

#### A change of order at a bend

We give a further exclusion which applies also with
just a passage from the vertical to a horizontal tooth.
Suppose $e<b$, and $F$ has a minimum plateau with its
first end at $Y=h$ and its last end at an interior height.
Assume $F$ is nonincreasing on the incoming part up to
this plateau, then nondecreasing after it, with strict
inequality off the plateau. A fixed-stage crossing at
$b$, or a fixed-stage passage as in the tooth claim
above, is impossible. For the tooth version we assume
the incoming part extends past any initial horizontal
interval at the contact. This holds when using a whole
valley between $O$ and $U$.

Use the near square from (13) with height reversed
and $v<0$, cutting just inside the plateau. Take the
incoming end of the square at $Y<h$, going beyond
any horizontal interval ending at the contact. All
height deficits can be as small as desired, and $X$
is bounded away from zero on this square. To see the
strict comparison, read the incoming interval backwards
from the contact up to a point with $Y<h$. Maximize
$F-2\eta Y$ there with $\eta>0$ small. Its value at
that point exceeds all values on the row up to then
by monotonicity of $F$. Hence the maximizing end is
off the row. Toward the contact $J_{e+v}$ is strictly
smaller than at this end for $-\eta<v<0$, by convex
combination and injectivity. At the plateau cut it is
also strictly smaller inward. This is the odd square
degree after reversing the sign of the scalar. In the
tooth case use the added portions in the tooth claim,
reversing height. Both ends are off the row, so those
boundary checks apply without any second control.

On $u\ne0,\ v<0$ the straight or bent description
after (13) holds. On any component with a bend one
leg is nearly vertical and cannot reach the axis in
the small window. The other leg is nearly horizontal
and cannot reach the row $v=0$, by the estimates at
the bend. A single straight piece cannot have ends
on the two different lines either. Indeed on a slanted
piece the small nonzero angle of reflection is fixed.
For a nearly vertical piece $C$ must be on the vertical,
so the direction tends to vertical on approach to
$u=0$. For a nearly horizontal piece $C$ must be on
the horizontal, so the angle tends to zero on approach
to $v=0$ by the height sum. The alternatives parallel
to the axes are immediate.

It remains to check a bent piece running from the
axis to the row. This time take a compact pin interval
from very near the axial end of the nearly horizontal
leg to just **past** the bend. On the resulting
connected family the line of $AP$ is fixed. Indeed
a slanted leg excludes the principal alternative of
the local test, and the same test works over this
whole closed pin interval with slack. Its conclusions
hold in the second limit, with a connected set of the
two reflected times and pin positions above this
interval. The line reflects $C$ to $D$. Its slope
$m$ is nonzero and small, and the bend corresponds
to $C=(0,b)$. On the nearly horizontal leg $C=(w,b)$.
With the convention of (13) one has
$$
\begin{split}
 Y(s)-Y(r)&=m(X(s)+X(r)),\\
 u-w&=m(b-e-v),\\
 F(s)-F(r)&=2(X(s)+X(r))(w-vm).
\end{split}                                                    \tag{19}
$$
These follow from slope, perpendicularity and midpoint.
At the bend $w-vm=-vm$ has the sign of $m$. Close to
the axial end it equals $u-m(b-e)$ and has the opposite
sign. Here $m$ is fixed by the slanted directions,
independently of how close to the axis we start.
But the first identity, valid also on the short part
past the bend, prevents the two times from agreeing.
Their order is fixed by connectedness. Since $F$ is
monotone on this square the last identity is impossible.

There are therefore no completed components of
$u\ne0,\ v<0$ in the small window. None can start at
the original visit, since all the angles tend to zero
there and an axis-parallel initial germ cannot enter
this open set. The far-end test excludes $u\ne0,\ v>0$.
This would force the horizontal departure, a contradiction.

In particular the crossing and tooth claims used for
minimum plateaus require neither an actual vertical
traversal at the stationary anchor nor a second
monotonicity estimate.

#### Why an unresolved extremum requires a vertical ray

We collect the alternatives at $h$.

* If the $C$ projection goes above $b$ on the axis at
  a sufficiently late fixed stage we have the crossing
  just used. It suffices that this occur arbitrarily
  late. The projection contains a fixed interior interval
  by (18). Use the original-piece check for face jumps
  and trim as in (12).
* Suppose there is no such overrun and at arbitrarily
  late stages every vertical height
  in the full $D$ projection is at most $e$.
  Then the only possible contacts at $h$ have **both**
  diagonal germs, and
  $$
              X=|b-e|/2,\qquad F=0 .
  $$
  Consequently $F$ is locally monotone there, with a
  constant interval on one side. These are the same
  conclusions as in the earlier proof with neither
  overrun.
* In the remaining situation we have arbitrarily close
  pure vertical positions $(0,e+v_j)$ with $v_j>0$,
  by the pure position argument and the interval
  property of the full projection. Take the pure
  positions strictly above $e$ and tending to it,
  since the exact heights tend to $e$. The assertion includes the possibility that
  the whole fixed-stage projection is separated from
  $(0,e)$ for every $j$.

Here are details of the second alternative and the
schedules. The extra possible contact rows in (18) are
countable once $f$ is known. On each listed axis $h$
is a local extremal value on $f$, counted by rational
time intervals, and $b$ is an endpoint of a maximal
straight traversal. Thus one can include their dense
contact lists in the schedules. For W itself, before
knowing $f$, exclude gates on rows with $2h-b\in L_0$
unless locally horizontal. This is again a countable
list of closed nowhere dense conditions after taking
out the interiors on the free graph patches. Indeed
for each possible $b$ an interval mapping into these
rows has constant height. The possible $b$ used here
are from the earlier countable list in $K$.

Use the two cuts at a protected visit as in the surviving
visit argument. There can be no mark at its position:
the axial heights would have to be exactly $b,e$ and
no gate is available. The conclusion that both reflected
visits must be active uses only the inner vertical of $C$
and the two conic supports in that argument. A jump at
this visit would itself give an overrun. To check this,
the possible test anchors at the given visit are finite
by the one-sided plateau germs. The axial heights at the
contact give the two specified heights in the limit, so
the corresponding overrun at the fixed stage would be
strictly above one of them. The other extreme cannot use
the contact germ, which changes height on the plateau.

For the tip argument there is one small modification.
A horizontal tooth of $D$ at a late fixed stage need
not have foot exactly at $e$. Nevertheless a tip carried
on a bridge must be on a diagonal through the actual
foot. The foot tends to $e$ if it is in this slot, by
the bridge observation. Since the tip is on a fixed
ray, that diagonal intersects the axis at one fixed
point, necessarily $(0,e)$. The same argument applies
to the use of any part of a ray in the unequal-reach
argument. For the countable level exclusion there are
only countably many possible tooth heights, since each
carries a horizontal segment. For $C$ the foot is $b$
as before.

If just one diagonal germ is used, the only available
tooth carrying a new gate tip is therefore the same at
the two visits. A tooth at $e$ cannot have both signs
available. Indeed if both horizontal rays occur in
$K$, there must also be a vertical interval at $e$
for this tooth to occur in the projection together
with the pure vertical position shown above. J §1
then forces the visit on $f$ to use a horizontal germ,
since it has off-axis positions arbitrarily close.
For a tooth at $b$ use the same sign or short opposite
ray as in (15). There is consequently a designated
lower reflected slot, up to $O(\delta/j)$, on these
bridges. Its new gate tip is above $h$ by more than
$\delta/\sqrt2$, since the two germs cannot be
perpendicular. This contradicts (15) with heights
reversed, as both axial heights are at most their
specified ends. Here the bounds are on the full
vertical projections in the two combs, so they apply
also within a bridge. Thus both diagonal germs must be present.
There are only finitely many such visits at these
positions by nonrepetition, so the dense contacts
account for all of them.

Now consider the third alternative. Suppose there
are arbitrarily short intervals about a contact on
which $F$ is not monotone. Then the pure positions
above $e$ actually belong, for all sufficiently large
$j$, to an **upper vertical ray in $K$ from $e$**.

Indeed choose a single short strict turn by M §1 in
a window so close to $h$ that, for every sufficiently
small $v>0$, the entire vertical output range is in
the pure punctured interval below $b$. M §3 works at
every small pin with $u\ne0,\ v>0$, using the perturbed
turn and its strict width margin. By Appendix V, in
the open half of the pin neighborhood $v>0$ every
genuine trace locally off the axis is collinear in the
sense there. Besides the horizontal and vertical, the
only direction is a reflected vertical with absolute
slope in $u$ over $v$ bounded by $L|u|$. Take a
genuine trace starting at $(0,e+v_j)$ and staying in
a compact subset of this positive half before ending
off-axis. Its terminal segment to the axis given by V
must be horizontal, since a slanted line of the stated
kind cannot reach the axis. Apply this to every prefix.

Follow the original curves from these positions to
first exit from a fixed small rectangle $|u|\le\rho$,
$0\le v\le\rho$, first stopping at a positive height
$\tau<v_j$ in place of zero. Take limits and let
$\tau$ decrease to zero. Every intermediate height
between the initial and terminal heights is on the
axis in $K$, by the preceding horizontal segment
property. For exit at a side there is also a horizontal
segment of length $\rho$ to the axis at that height.
There are only finitely many such heights by V.
Consequently the vertical intervals go either down to
zero or up to a fixed positive height along a subsequence,
giving the asserted ray by closure.

Finally, in the case $e<b$ with a minimum plateau at
$h$ and an interior far end as in (19), the very same
ray conclusion holds by the disconnected starting
levels argument of X3. This does not require a short
strict turn near the contact.

Thus, for the one-control test in (18), the remaining
local questions have the following specific form.

1. To exclude peaks, it suffices to exclude arbitrarily
   short peaks near an extreme row in the third alternative
   with the specified ray. Indeed local absence of peaks
   forces any maximum over two lower values to have a
   nontrivial interval with monotone germs on both sides.
   At a maximizing time, in a small interval without peaks
   the function decreases to a minimum interval and then
   increases, with one part possibly empty. Thus a point
   maximum component is impossible, and the two ends of
   a maximum component have the asserted germs. Such
   plateaus have been excluded above.
2. In the absence of peaks, $F$ decreases weakly and then
   increases weakly. Reflect height and interchange the
   ends if necessary so $e\le-1$. Then $F\le F(O)<0$,
   so $Y>0$ in the open passage. Any failure of monotonicity
   is a minimum interval between two higher values, touching
   $h$. This includes the possibility of a single point.
   Only the third alternative with the specified ray
   remains, by the crossing and diagonal tests. In the
   plateau case the far end is interior, and the tooth
   of $C$ is excluded by (19).

These statements concern the exterior links, with the same
convention on the original witnesses as before.

**Conclusion for a stationary slot.** Both remaining cases
are excluded in [Appendix Z](vertical-center.md#appendix-z-the-upper-contact-with-one-stationary-anchor).
Use Z1–3 at either extreme for item 1, then Z4–5 for item 2.
The additional tests are chosen together with the two-control
tests, by Z6. Therefore either the enlargement giving the
two controls applies, or $F$ is monotone on the entire
passage, contrary to the single-anchor theorem.

### Two caps with the same vertex on the axis

Use the caps with **reflected** slots colliding (the
$BC$ caps of O §3). Use the axis vertical, so a cap has
a conic
$$
       (x,z+\sigma\sqrt{r^2+x^2}),\qquad
              r>0,\quad \sigma=\pm1 .
$$
Its vertex is the point on the axis, its origin $(0,z)$.
Write $m=(t,s)$ for the collision on this conic, $t\ne0$.
The two supported positions at that collision are
$(2t,z)$ and $(0,2s-z)$. At the end of the aligned
interpolation, called the seam here, they are $(0,z)$
and $(0,2s-z)$, and the reflected positions are $(t,s)$,
$(-t,s)$. The visit at $(-t,s)$ continues on the conic
through the vertex to one visit at $m$. The other visit
at $m$ belongs to the opposite reflected slot. This
is O §3 with the interpolation included to width $|t|$.

**Proposition.** Suppose two such caps have the same
vertex on the axis. Suppose the aligned reflected
passage between their seams has positive width, allowing
the two seams to coincide in parameter. Then the two
degeneracies are identical.

Here the aligned passage, including its extensions to
the seams, has the single-axis hypotheses of O §§1–3.
There are no extra changes of visit on this passage.

* Each through conic at its vertex has a **genuine**
  crossing there. Indeed at a late fixed stage the
  assignment for that cap is stabilized, as in O §20.
  Its contiguous projection covers both sides of the
  vertex on the conic. Exclude these vertices from
  all gates since there are only countably many listed
  conics. Trim between nearby levels short of all gate
  distances, using N §2. These genuine intervals need
  only be of some positive length on the common
  original indices.
* In the time slot which traverses the cap through
  the vertex, that traversal and the intervening
  reflected passage are unbroken on $f$ at the seam,
  if the latter is nontrivial. Indeed going back
  into the cap from the seam on this passage would
  put the reflected mate on the other half of the
  cap, in a new visit ending at $m$. This would repeat
  a subarc. Use the monotone correspondence of the
  reflected times, as for (3), and $t\ne0$.
* The two supported time projections are disjoint.
  Otherwise O §1 would give an injective arc on their
  union in the comb, including the vertical between
  the two axial positions of a seam. This would give
  a ray at its vertex, forbidden by O §10. The
  projected axial intervals of the supported slots
  have a strict gap containing this vertex by the
  same argument. Each is connected on the axis, and
  to reach the vertex from a seam position requires
  an axial interval. In particular the time of a
  through vertex belongs to the one of the two
  complementary time arcs specified by its reflected
  slot. Use a tuple at that projected time and weak
  cyclic order. A time outside the two closed supported
  intervals belongs to the same complementary arc for
  every choice of one time in each of them.

If the two conics coincide, their through times at the
vertex coincide, since otherwise an interval is repeated.
Thus it is the same slot that goes through the vertex
for both caps. Their signed $t$'s have the same sign.
If their widths differ, the aligned passage in that slot
between the two seam positions follows the intervening
conic. Indeed it is the subarc of the longer through
traversal. Going the other way around the time circle
would pass to the wrong half-plane on the rest of that
traversal. The opposite reflected passage now repeats
the interval on the other side, starting at a different
visit at the smaller width. This is impossible. With
equal widths, one reflected time is identical at the
two seams, so the other is also, by the correspondence.
The continuation on the cap is the same. The supported
times agree by injectivity in the comb. The gaps agree
by distinctness of the times at this nontotal collision.

#### Two genuine tangent conics

Translate the common vertex to zero. Two different
conics opening on the same side are impossible by C,
Appendix T3. Points on the more curved one just off
zero are shallow interior pins for the other, with
three genuine contacts of odd degree there.

Suppose the conics open on opposite sides, with heights
$T(x)=a x^2+O(x^4)$ and $Q(x)=-b x^2+O(x^4)$, $a,b>0$.
If $a\ne b$, use abscissas
$$
       -u,\quad uv \qquad\text{and}\qquad
       un-u^3 k,\quad un+u^3 k,\qquad n=(v-1)/2 ,
$$
for the long and short opposite pairs respectively,
using $T,Q$ in this order on both. Midpoint in abscissa
is automatic. For $u>0$ small, after division by $u^2$
and $u^4$ in height midpoint and perpendicularity, the
limiting equations are
$$
       a-bv^2-(a-b)n^2=0,\qquad
       2(1+v)k+(a+bv^2)(a+b)n^2=0 .
$$
The first is a quadratic with positive constant term
and negative leading coefficient, and is nonzero at
$1$. Thus its positive root is simple, $n\ne0$, and
the second determines $k$ simply. The divided equations
extend analytically at $u=0$. Fixing the first contact,
we have odd degree in the other three, with the short
diagonal nonzero by the leading height difference.
All three contacts are genuine, impossible.

We are left with the two conics
$$
             T(x)=\sqrt{r^2+x^2}-r,\qquad Q=-T .             \tag{20}
$$
We establish a local comparison that uses their common
tangent.

#### A consequence of two tangent arcs for antipodal positions

Write $Z=(x,y)$ and $W=(q,w)$, both close to any
$(x_*,y_*)$ with $x_*>0$. Use opposite pairs $Z,-W$
and $(a,T(a)),(p,-T(p))$. The two equations
$$
        a+p=x-q,\qquad
        p-a=(T(a)+T(p))\frac{y+w}{x+q}
$$
uniquely determine small $a,p$ with invertible derivative
in these variables, by the implicit function theorem.
Height midpoint reduces to
$$
 E(Z,W)= y-w + (x-q)\frac{y+w}{x+q}
          \frac{T(a)+T(p)}{2r+T(a)+T(p)}=0 .                 \tag{21}
$$
The identity follows by rationalizing $T(a)-T(p)$.
Interchanging the arguments sends $(a,p)$ to $(-p,-a)$,
so $E$ is antisymmetric. The coefficient of $y+w$
can be taken smaller than $1/2$ in absolute value.

Here is a sign rule in this small box. For $Z\in K$,
$y\ne0$, if $-W$ runs on a passage of $f$ and $E(Z,W)$
takes both strict signs, then $W=Z$ somewhere on that
passage. Equally one may fix $-W$ with $w\ne0$ and
vary $Z$.

Indeed if the positions never agree, all roots in the
implicit chart have both lengths bounded below.
Coincidence of the two small conic slots would require
$a=p=0$, hence $x=q$, $y=w$. The opposite strict signs
give odd degree after elimination, taking a small tube
about the implicit solutions with slack. Use genuine
traversals at the two conics. Backtracking does not
alter the calculation, by straightening them in their
graph coordinates with the cleared boundaries. One
can use fixed small graph intervals about zero, since
the implicit equations are unique there and have
slack at their ends. Vary the pin on a short genuine
passage with distinct limiting ends, preserving all the
exclusions. For the remaining slot use the ordinary
stages of Appendix W. On the required connected
first-limit family only this last slot can gate, so
it is fixed. A principal part would move the two small
opposite slots on distinct nonlinear conics, impossible.
A mirror with fixed pin would require the small pair
to move on one line. In a moving tangent mirror the
gate and pin lie on the line reflecting one conic
interval to the other. That line must be the horizontal
through zero since the conics have different centers
reflected in that line. This contradicts the pin height.
These alternatives exhaust G §5.

We need one detail about signs when $y_*>0$. On the
product of any two time intervals in the box with
$Z,-W$ on $f$ and **disjoint images after the change
of sign**, $E$ has just one weak sign, and is not
identically zero on any open product of subintervals.
To check nonvanishing, with $Z$ fixed solve $E=0$
for $w$ analytically. The resulting function of $q$
is
$$
                    w=y+c(Z)(x-q)^3+O((x-q)^4),
                         \qquad c(Z)>0 .
$$
Indeed $a,p=(x-q)/2+O((x-q)^2)$ in (21). Its derivative
vanishes only at $q=x$ in a sufficiently small common
chart, by the analytic expansion with strictly positive
coefficient. If a product were zero, each abscissa
projection would contain an interval by uniqueness
in the ordinate and absence of pauses. Two different
$x$'s would give the same analytic function of $q$
on an interval, impossible by the different stationary
points. For the weak sign, if there were a positive
and a negative value, take open products of each sign
about them. On crossing the first interval of one
product with the second interval of the other, the
sign rule in both variables would then force an open
zero product. This proves the assertion. It also
propagates the sign across overlapping open products
of disjoint positions.

#### Propagation from the middle row

Return to the true passage between the two seams. Its
endpoint heights have opposite strict signs. Its two
axial intervals, using the projected ranges, are
$$
                        I=[i,-r],\qquad J=[r,j] .
$$
In fact both origins are endpoints because of the
horizontal motions in the comb. The companions are
strictly above $r$ and below $-r$ respectively.
Consequently, by $2Y\in I+J$,
$$
   2Y+r\in J\quad(Y\ge0),\qquad
   2Y-r\in I\quad(Y\le0).
$$
Thus
$$
                        H=X^2-(r+|Y|)^2
$$
is monotone on any subinterval with one weak height sign,
by the closed horizontal test O §15. On such an interval
the folded position $(X,|Y|)$ is injective. Indeed two
equal positions would give a constant intervening $H$
and a repetition on its branch.

Call a time meeting both closures of the strict signs
a crossing. There are only finitely many crossings.
Otherwise near an accumulation point take two disjoint
closed intervals with both strict signs on each, lying in
a common small chart (21) about the row. Use the left
copy of the passage for $-W$ on both intervals. For
every position $Z$ on the right copy sufficiently near
the accumulation point with small positive height,
the strict witnesses on each interval give both signs
of (21). This follows at $y=0$ from the bound on the
coefficient of $y+w$ and persists by continuity.
Therefore $-Z$ occurs on both intervals. Taking a
nonconstant short passage of such $Z$ contradicts
the absence of common arcs.

On every closed interval missing the crossings, $H$
is monotone. The strict height sets have disjoint
closures there. Therefore there are finitely many
alternations and successive intervals with one weak
sign can be taken to overlap in nontrivial horizontal
intervals of height zero. On them $H$ varies strictly,
so the monotonicities agree. Extend to the ends
of the crossing-free intervals by continuity. Both
seam values equal $-r^2$, and every height-zero value
is strictly greater. Thus some crossing attains the
global maximum of $H$.

There are opposite weak signs on the two sides
sufficiently near this crossing. Otherwise arbitrarily
close on one side there are both signs, which again
gives two disjoint intervals in one chart as above.
Use the two initial intervals of these weak signs,
going outward in both directions up to the seam or
the end of the respective sign interval. $H$ is
nonincreasing on each. Use the notation $Z=(x,y)$ for
the upper arm and $W=(q,w)$ for the lower arm after
point reflection, both with nonnegative ordinates.
Choose the copies so that $Z,-W$ are on $f$ and
$x,q>0$. They start at the same folded position.
Each is injective. We show they have a common initial
arc and it continues to a seam.

First, every sufficiently early position $Z$ with
$y>0$ occurs on the other folded arm. Use (21) on
that arm between its start and a fixed early positive
$w$. There are opposite signs for every sufficiently
small $y>0$. The same holds with the roles interchanged.
On either arm $y$ (respectively $w$) increases strictly
near the start. For example if an earlier positive
ordinate on the first arm is at least a later positive
one, its abscissa is also at least the later one by
the order of $H$. One inequality is strict. Thus (21)
evaluated at the earlier position against the later
one is strictly positive. But at the start against
the same later position it is negative. Use the
matched negative of that later position as pin. Its
occurrence on the first arm up to the earlier position
would violate injectivity. A return to zero is excluded
by taking a positive intermediate value on approach,
and positive heights occur arbitrarily early. This
proves the initial assertion, including the common
initial arc.

Follow the maximal common initial arc in its order,
including its endpoint by compactness and injectivity.
In each sufficiently small box at positive height we
have
$$
                E(\text{later},\text{earlier})\ge0 .         \tag{22}
$$
Indeed the open triangle of ordered pairs is covered
by open products of disjoint intervals as above, so
it has one weak sign, agreeing on overlaps with the
initial order. This argument propagates on the arc up
to any first return to zero. The same comparison of
abscissas using $H$ now shows strict increase of height
on the whole common arc. In particular there is no
return to zero, and its last point $V$ has strictly
positive height.

Suppose both arms continue beyond $V$. Work in a
small box there. A position of one arm beyond $V$
cannot occur on the common part by injectivity.
Thus (22) still holds comparing either continuation
with the preceding common arc. For example keep the
second variable on a short interval strictly before
$V$ and let the first vary from a slightly later time
through $V$ and beyond. The images are disjoint and
the sign is specified by their initial comparison.
In particular $E(Z,V),E(W,V)\ge0$ on the continuations.

If $E(Z_1,V)>0$ for some nearby later position, then
$E(Z_1,W)>0$ for all sufficiently early $W$ after $V$.
For a dense set of these $W$ there is an earlier
$Z$ on the common arc with $E(Z,W)<0$, by (22) and
the exclusion of an open zero product. By the sign rule
these $W$ occur on the first arm up to $Z_1$. The same
holds throughout this short continuation by closure.
On injective arcs from $V$ this extends the common
initial arc, impossible. The argument is symmetric. Otherwise
both continue on the one analytic graph $E(\cdot,V)=0$.
It has horizontal tangent and hence strictly increasing
$H$ in its abscissa near $V$, since the abscissa there
is positive. Both arms must use the same side by the
nonincrease of $H$, another contradiction.

The common arc therefore reaches the end of one
arm. Strict height increase forces that end to be a
seam. Reverse height and reflect left and right if
necessary so the first arm runs through the seam
on $f$ onto the conic toward its vertex. This choice
is possible by the unbroken copy at the seam. Both
conics are even and both copies are available on the
intervening passage, so we can use (21) in these
coordinates. On a sufficiently short final part of
the common arc, all positions other than $V$ have
$H>-r^2$. Indeed equality would give a final interval
on this conic leading to the seam with increasing
height and width. This would repeat the conic interval
just after the seam.

Take a fixed point $Z_0$ just past $V$ on that conic.
Then $E(Z_0,V)<0$ since both width and height have
strictly decreased. For a pair of common points $W$
and then $Z$ sufficiently near $V$ we have
$E(Z_0,W)<0$ and $E(Z,W)>0$, by (22) and the absence
of an open zero product. Pin $-W$ and run from $Z$
through the seam to $Z_0$. There is no occurrence of
$W$ on this passage, by injectivity before the seam
and the different $H$ value afterwards. This violates
the sign rule and proves the proposition.

### A terminal collision at both ends of the supporting tracks

We work with [the two passages](passages.md),
R below, §§36–38, in the case $h=1$. Use the terminal
coordinates of R §37. In particular the common endpoint
$U$ is zero, $u$ increases **downwards**, and the two
vertical tracks start at
$$
                 (0,B),\quad (0,-B),\qquad B>0
$$
and go in the direction of **increasing** $u$ on both
tracks. They are maximal at the indicated visits. In the
formula for $L_z$ and in the wedge we have
$$
 L_z(x,u)=u+\frac{x^2-u^2}{2z},\qquad
                       |x|<s(u),\quad u>0 .
$$
The two terminal arms $(\pm s(u),u)$ start at zero,
$s>0$ off zero, $s^2$ is Lipschitz and both $L_{\pm B}$
are nondecreasing along them in $u$. By R §36 and the
winding comparison in R §37 there is a third passage $X$
on $f$ from zero to a point of the open wedge staying in
its closure, missing zero after its start, on a time
interval disjoint from the terminal arms. Such a passage
can be used in an arbitrarily small neighborhood.

**Claim.** The component in $\mathcal D$ of the collision
at $U$ with these two axial visits and these designated
visits is a singleton. More generally the above local
conditions suffice to rule out two passages on $f$ from
the indicated axial visits matched by point reflection
about $U$.

Indeed in a nonconstant component the collapsed times are
fixed until any total collision, and a nontrivial initial
match follows by C §2. One can restrict to a sufficiently
small closed neighborhood by boundary bumping. If there
is a match, neither of the axial positions can initially
move into its track: the other one would extend its own
track straight past its end, or repeat a straight arc.
Thus near the start a matched pair cannot meet the axis
except at its starting positions. Every other such hit
would be in the interior of one of the two tracks,
contrary to S. We can start at a last return to the
starting positions and use a short pair of subpassages
$$
                       Z=(w,B+\rho),\qquad -Z ,
                     \qquad w>0
$$
away from the new start, reflecting if necessary. No
injectivity of these passages is assumed.

#### A test with one genuine vertical

Use one of these long positions $D=(a,z)$, with $z$
near $j=B$ or $-B$, and the genuine vertical $T$ on a
short punctured interval where $T_u>-j$. Such genuine
passages are available on every compact inner range by
C Theorem 5. Use W in the other three positions $D,X,Y$,
where $X=(x,u)$ and $Y=(\sigma q,v)$ on a terminal arm,
$q=s(v)$. The equations are
$$
 \begin{split}
     a&=x+\sigma q,\qquad T_u=u+v-z,\\
     L_z(X)&=L_z(Y),\qquad
      (v-u)(u+v-2z)=q^2-x^2 .                                 \tag{23}
 \end{split}
$$
The last two equations are equivalent. We only use boxes
where, on the compact root sets in question, $a\ne0$,
$\sigma q\ne x$, and both short positions are very
near zero. All placements have area bounded below and
one orientation in each test.

Here and below an odd degree in the three other slots
on a closed pin interval gives a link spanning it as in
N §§1–2. For either choice of pin, the following list
applies to each nonconstant link.

* On a single principal assignment at the first limit the
  genuine $T$ must move by G §5. Hence there are vertical
  parallels or $D$ is on a horizontal at a fixed height
  $z_*$ with $X,Y$ on the same level of $L_{z_*}$.
  The latter level is nonlinear by the separation from
  the long positions. It is the nonzero level of
  $x^2-(u-z_*)^2$.
* In a network there are no moving attached assignments.
  Indeed they would again have to move $T$ vertically,
  making the common direction a multiple of $45^\circ$,
  whereas $DT$ has a small **nonzero** tilt from vertical.
  Equivalently use G §§5–6 on the one-gate parts.
  Write the direction of $DT$ as $(\theta,1)$. The line
  of $XY$ is fixed. A gate in $X,Y$ gives just finitely
  many such lines at the fixed stage. A gate in $D$
  likewise fixes $T$, by its vertical constraint and the
  tilt, so again gives finitely many lines. Use
  connectedness. As a result $D$ itself lies on a single
  line of slope $(1-\theta^2)/(2\theta)$ in $(a,z)$
  coordinates, since
  $$
                  2z+(\theta-1/\theta)a
  $$
  is constant by the fixed midpoint projection.

These conclusions pass to the second limit, with
$\theta$ bounded away from zero on a fixed compact
test. In particular on a time interval of pins in $D$
with the same strict bracketing, the entire pin path is
on one straight line. On an interval of pins in $X$ it
is on a vertical, a nonlinear conic as above or a line of
small nonzero slope
$$
                      -\theta=\frac{a}{u+v-2z}.               \tag{24}
$$
Each possibility holds on a whole open interval where
the test holds locally, by overlaps and finite intersection,
using absence of pauses. In the slant case a single test
over a compact pin interval gives $Y$ on that same line.


#### Test the long position first

We claim $\rho\le0$ initially. On the open set $\rho>0$
near the start, both choices of $D$ have $|z|>B$.
Consequently $L_z(Y)$ is strictly increasing in $v$,
being a strict convex combination of $v$ and $L_j(Y)$.

For fixed $D$ put $\sigma=\operatorname{sgn}a$. Use
$T$ by vertical elimination, and the last equation of
(23) modulo horizontal midpoint. Thus
$$
       (v-z)^2=(u-z)^2+a(a-2x).
$$
This determines $v$ uniquely near $u$, with derivative
of the equation in $v$ bounded away from zero. Use the
remaining scalar
$$
                     s(v)+\sigma x-|a|.                       \tag{25}
$$

If $X$ has a contact at positive height with one of
the terminal arms, start at this contact and use a short
interval to an interior point, with $x$ of one strict
sign. Such interior points are dense by nonrepetition.
Use the choice of $D$ for which $\sigma x<0$. At the
contact, $|a|-\sigma x>s(u)$, so the computed $v$ is
less than $u$ for $z>0$ and greater for $z<0$. Since
$L_z(|a|-\sigma x,v)=L_z(X)$, the strict increase on
the terminal arm gives a strictly negative sign in
(25) for either choice. At the interior point the
sign is positive for all sufficiently small departures
by the strict wedge inequality. The entire interval
is bounded away from zero in height, so we have the
required open vertical available at $T$, and $v$ is
interior as well.

If $X$ has no such contact, use $D=-Z$, starting
$X$ at zero. At the start $v>0$ and the same strict
increase gives $s(v)<|a|$. At the interior end we
again have the positive sign. In fact $v>0$ throughout:
$L_z(X)>0$ at an interior point, as $z<-B$ and
$|x|<s(u)$. Thus the equation $L_z(|a|-\sigma x,v) =L_z(X)$ requires $v>0$. Also $T_u>-j$ throughout.

In both cases these are odd degree tests by triangular
elimination with strict end margins on compact pin
intervals. At a root $a=2x$ would give a contact with
$x$ of sign $\sigma$, excluded. The orientation in the
second test can be restricted to $\sigma x<|a|/2$:
at any intermediate equality we have $v=u$ and (25)
strictly positive. Restrict to the initial part ending
at the first such equality if needed, or homotope the
last scalar keeping its positive sign on this boundary.
The orientation and all strict comparisons persist on
small compact neighborhoods of each pin. Hence every
connected interval of $\rho>0$ sufficiently near the
start lies on one straight line in $Z$. It cannot have
both ends on $\rho=0$, by injectivity. Nor can it start
at $w=\rho=0$. A vertical or horizontal is impossible,
and on a slant the slope would tend to infinity by
$\theta=a/(2z-u-v)$. This proves the claim.


#### Test the interior position next

Use $D=Z$ from its starting point to a fixed positive
width, with $B-\epsilon\le z\le B$ by the preceding
part. Thus $T_u=u+v-z>-B$ whenever $u>0$, $v\ge0$,
and the other end of its range has slack by smallness.
The $B$ comparison of R §37 now works **throughout**
a sufficiently small open wedge. Here is the precise
form used also in restricted comparisons. Take $v$ on
a closed interval containing $u$ in its interior, with
$L_z(Y)-L_z(X)$ strictly negative and positive at its
respective ends, for the whole range of $z$. Restrict
to $q>|x|$. At $q=|x|$ this difference has the sign
of $v-u$, strictly since $X$ is in the open wedge.
Hence one can deform the difference to $v-u$ and use
horizontal bracketing in $D$ followed by vertical
bracketing in $T$. The initial and final widths of
$D$ must bracket $q+\sigma x$ at the relevant roots
throughout this homotopy, where $a=\sigma |a|$. Use
$\sigma=1$ here and take the $v$ interval from zero
to a fixed sufficiently small positive height. Its
widths are smaller than half the final width of $D$,
and the signs follow from $z>0$ for $X$ near enough
to zero. The compact inner pin intervals allow strict
margins throughout.

On each gap in the open wedge, $X$ now follows a single
one of the three supports above. A gap starting at zero
is impossible, even if its other end is interior. The
conic $L_{z_*}=0$ with $z_*>0$ misses the open wedge.
A slant would have slope tending to zero by (23)–(24),
since $v\le u$ and $s(0)=0$. On the vertical through
zero use the comparison on compact subintervals reaching
from a height tending to zero to a fixed inner height.
The parallel alternative requires $q$ constant on each
such link. At the approaching end $q\to0$ since $v\le u$,
whereas at the fixed pin $L_z(X)$ is bounded below by
a positive constant, which precludes $q\to0$ on the
terminal arm.

Consider a gap with two contacts. It is enough to rule
out different endpoint heights $u_1<u_2$, by the last
paragraph of R §37: the closed set of all contact heights
has empty interior by nonrepetition, whereas if each
gap had equal end heights the contact heights would
cover the interval from zero to any contact. Write the
endpoints as $(x_i,u_i)$, so $|x_i|=s(u_i)>0$.
We use the comparison with $v\in[u_1,u_2]$.

* On a vertical we have $x=x_1=x_2$. The two strict
  end signs hold for every interior pin by strict
  increase of $L_z$ on the vertical. Again $q$ must
  be constant on links spanning compact inner intervals.
  At the lower end $v\le u$ forces $v\to u_1$, hence
  $q\to|x|$, impossible at a fixed interior pin by
  (23) and the strict wedge inequality.
* If the support is a slant or conic, **any** such
  comparison on an open inner portion is impossible.
  Indeed $Y$ must lie on that same support. At a given
  $v$ this fixes its absolute width to be that of $X$
  there, contrary to the wedge inequality. To apply this
  observation to a conic one can take just a portion of
  the $X$ arc between its two end heights, which still
  has a position at every intervening height. At the
  two ends the strict signs on the comparison exclude
  roots.

For the conic the center satisfies $z_*<B$. Equality
would make $L_B$ constant on the terminal graph between
the two contact heights by monotonicity, again violating
the strict wedge inequality. At intermediate heights
its absolute width decreases strictly as $u$ increases.
In particular the portion between the two heights stays
on one side, up to choosing a subarc spanning them. In
fact the whole gap does so. A crossing of the axis on
the conic would give a second position with width
$|x_2|$ at $u_2$ inside the gap, impossible.

If $x<0$ on this conic, choose $D=Z$ on a short enough
departure that $z>z_*$ throughout. Then
$$
       L_z(X)=(1-z_*/z)u+(z_*/z)L_{z_*}(X)
$$
is strictly increasing in $u$. This gives the two end
signs. Take $u$ sufficiently close to $u_1$ from above.
On all roots with $q>|x|$ during the homotopy to $v-u$,
we have $u_1\le v\le u$ by the signs for $v>u$. Thus
$q+x\to0$, giving horizontal bracketing even on this
short departure. This is the forbidden comparison.


For a slant write the slope as $-\beta$ with $\beta>0$
by (24). Thus $x$ decreases with increasing $u$. If
$x_2<0$, use the original departure at $B$. We have
$x_1\le B\beta$, directly if $x_1\le0$ and otherwise
by $q>|x|$ in (24) at pins approaching that end.
Consequently
$$
 \frac{L_z(X_2)-L_z(X_1)}{u_2-u_1}
       =1-\frac{u_1+u_2}{2z}-\frac{x_1+x_2}{2z\beta}
                   \ \ge\ 1/3
$$
for sufficiently small neighborhoods. Also $L_z(X)$
increases strictly near $u_2$ since $x<0$ there.
Hence at inner pins near $u_2$ we have both strict
end signs, giving the impossible comparison.

In all remaining cases $x>0$ with $x$ decreasing in
$u$. Take $D=-Z$ and $\sigma=-1$ on a departure so
short that $z+B<u_1$ and the genuine vertical at $B$
has slack for $u,v\in[u_1,u_2]$. Now $z<0$ makes
$L_z(X)$ strictly increasing in $u$. On the relevant
roots of the homotopy, $u\le v\le u_2$ this time.
For $u$ sufficiently close to $u_2$ from below we
therefore have $q-x$ smaller than the final width
of this departure. This gives the last forbidden
comparison and proves the claim.

### A ray across a pair of reflected graph germs

Here is a separate local observation. Suppose the two
passages $(\pm s(b),b)$ start at zero on $f$, where
$s$ is continuous, $s(0)=0$ and $s(b)>0$ for $b>0$.
If $K$ contains **either horizontal ray** at zero then
$$
                        s(b)=b/\sqrt3
$$
throughout some initial interval. In particular there
can be no horizontal ray in the terminal situation of
the previous section. Indeed the open wedge between
these two straight rays of angle $\pi/3$ is excluded
by the sector restriction.

Reflect to use a positive horizontal ray and write
$\kappa=1/\sqrt3$. First $s(b)\le\kappa b$ for small
$b$. Otherwise take the two positions at that height
and their common positive shift to height zero by
$\sqrt{4s(b)^2-b^2}$ in abscissa. This puts both outputs
strictly on the punctured ray. Use a short interval
of heights as pins on the first passage. There is odd
degree in the other three slots: match height on the
second, solve the horizontal difference on the ray and
use the nonzero derivative twice the shift in the last
test, as in S §1. Take W for both graph positions and
genuine passages for the ray positions. In a fixed-stage
connected family the heights of the two graph positions
agree and have finite range since one must gate, an
impossibility across the pin interval.

Call a height admissible if
$$
           \max_{0\le a\le b/2}s(a)<s(b)<\kappa b .
$$
Pin $B=(-s(b),b)$ and use the other three slots
$$
              A=(-s(a),a),\quad P=(s(p),p),\quad C=(c,0).
$$
For $0\le a\le b/2$ the midpoint gives
$$
                p=b-a,\qquad c=s(b)+s(p)-s(a)>0 .
$$
The equation $|A-C|^2-|A-B|^2=0$ becomes
$$
          (s(b)+s(p))^2+a^2-(s(b)-s(a))^2-p^2=0 .
$$
It has strict negative and positive signs at $0,b/2$
respectively. This gives odd degree with uniform slack
on any compact interval of admissible pins. One can
trim the $a$ ends slightly, and bracket the two midpoint
outputs with slack before using the last test. All
positions are separated at roots, with $p>a$. Take $C$
genuine and the other three slots in W.

Suppose the pin interval has different end widths.
A principal assignment cannot span it, since the genuine
$C$ must move horizontally and $B$ would be vertical
or horizontal. In a network the direction of $BC$ is
$(\theta,-1)$ with $0<\theta\le3\kappa$ in the limit,
by $\theta b=2s(b)+s(p)-s(a)$, with strict clearance
from the coordinate axes. There are no moving attached
assignments. Such a part would have to move $C$
horizontally. Its common direction is oblique, so its
aligned zero pair would have to be $A,P$, with the
frame origin at the intersection of the horizontal
of $C$ and the vertical through $B$. But neither
$A$ nor $P$ can be at height zero at an attachment.
The strict exclusions work at late fixed stages.

In this common direction the projection of the center
onto $(\theta,-1)$ is constant at each fixed stage.
A gate in $A,P$ fixes that projection. A gate in $B$
also fixes $C$ by intersection with the horizontal.
Use finiteness and connectedness. Thus in the limit
$$
                 (\theta^2-1)b-2\theta s(b)
$$
is constant throughout the pin interval. In particular
$s$ is affine there with slope at most
$(3\kappa-1/(3\kappa))/2=\kappa$.

At any first attainment of a width strictly below the
upper bound, take a short interval around the attainment
of admissible pins with different end widths. This gives
a strictly positive slope. The affine formula persists
on its entire component of admissible heights, since
one can span from the original pins to any other pin
there, choosing ends of different widths. To the right
of the record this component must extend to the end
of the fixed small neighborhood. Strict increase keeps
the record inequality, and the slope bound keeps the
strict upper bound.

If such records occur arbitrarily early, $s(b)=kb$
initially, $0<k<\kappa$. Then at the roots
$p-a=\theta kb$ and $\theta b=2kb+k(p-a)$ give
$\theta=2k/(1-k^2)$. But the affine formula forces
$k=(\theta^2-1)/(2\theta)$, giving $k=1/\sqrt3$.
Thus all sufficiently small first attainments have
equality in the upper bound. They give the entire
initial straight interval as claimed.

### Changing the signs at the end with two diagonal rays

Here is a way to use the preceding reductions which
**does not require excluding the geometry** of the
last ordinary passage. State the precise hypotheses to
separate the sign question from the analysis of the caps.

Consider a closed family of links as in the patching
argument above. Allow the one-component cases, the
centered cases treated there (including supported
collisions and their caps), and the following ordinary
case. After joining each actual end within its component
of $\mathcal D$ to an aligned end, there is an interpolated
continuum (3) with no supported collision. Thus $X=0$
at its ends, $k>0$ throughout. The reflected projections
are matched by a monotone homeomorphism. The two axial
projections are on straight traversals, allowing singletons
when there is only one center.

Use the following hypothesis on any gap between successive
zeros of $X$ in this match whose two end centers are
different. Require the two axial traversals to be
nontrivial and maximal after enlargement, and after
choosing coordinates, scale and ordering of the centers
require
$$
 \begin{gathered}
    O=(0,0),\qquad U=(0,1),\qquad
    I=[a,b],\quad J=[c,d],\\
    p=(a+d)/2\le q=(b+c)/2<0,\qquad
                     b+d=2,\qquad c\ge1 .                    \tag{26}
 \end{gathered}
$$
The designating germs at $O$ are the two downward
diagonals $(\pm r,-r)$. The terminology "long" refers
to the noncollapsed pair in a nontotal degeneracy.
Neither the normalizations nor labels are fixed between
links. We will not need the stronger conclusion of the
terminal collision claim about the component at $U$.

**Proposition.** Such a family admits continuous
alternating signs, with the full-gap prescriptions,
constant on all the required comparisons.

#### The possible pairs at each center

For a gap satisfying (26), keep the two maximal
traversals as **intervals of time**. At $O$ the
whole component of the long pair in $\Sigma$ is the
closed interval
$$
                   (0,-t),(0,t),\qquad -b\le t\le d,          \tag{27}
$$
using the specified times, or its exchange. Indeed the
interval is available, with both intervening time arcs
meeting the center by the two collapsed visits. No
long position passes through the center during this
interpolation. Since $a<-d$ and $c<-b$, at each point
of the interval at least one long time is **interior**
to its straight traversal. A matched subarc leaving
(27) is therefore impossible. Near an end it would
have to continue a straight traversal through its
maximal endpoint. More formally take the component
in the product of the two closed excursions containing
these times. It is a monotone graph by C §2, so cannot
extend (27) in either direction. The interval stays
away from the boundary of that product, so boundary
bumping excludes an extension in all of $\Sigma$.
This proves the assertion also in $\mathcal D$ with
the two collapsed times fixed. A component containing
an indicated state cannot meet a total collision.

At $U$ the aligned long times are the two upper
endpoints. For a fixed ordinary
interpolation with multiple centers, these descriptions
cover all its aligned degeneracies. To see this, the
centers at the zero times form a compact totally
disconnected set, as in the patching argument. The
centers at endpoints of gaps with different centers
are dense in this set. Indeed if a proper nonempty
clopen part is missed, its preimage and that of its
complement separate the compact zero set, and some
gap has ends in the two parts. For the fixed maximal
traversals the possible $U$ are just the two extreme
sum heights, according to height orientation. The
other endpoint centers at a fixed positive distance
or more from them are finite. Each uses a complementary
time interval off the axis with image diameter at
least that distance, and there are only finitely many
by uniform continuity. Thus the set of these endpoint
centers is already closed. At any other aligned end at
one of these same centers the long times are again on
the same two tracks. In particular no adjusted end
is a full gap. By the full-gap observation in the
patching argument each actual end retains the center
of its adjusted end, including at $U$.


#### Comparisons to impose before the changes

First require all the same-center comparisons on
$\mathcal D_m\cap D(H)$ as defined in the patching
argument. We can use the closed relation there even
for this larger family. In particular, in the ordinary
case, two ends at the same center give exactly the
comparison between $X=0$ states in the centered argument.
The long times interpolate in $\Sigma$ at this center.
The two other slots move on matched intervals between
visits. The comparison uses only the two ends, even if
there are other zeros between them. Indeed on division
at the intermediate returns to this center, the matched
excursions stay in the two opposite closed half-planes.
They are strictly off the axis except at the center
when there is no other zero center in the interval.
We address this qualification below. The one-ray mark
argument is unchanged, and on a finite star change
of both collapsed visits would require four visits, as
in the graph of total collisions.

In fact, in a multiple-center ordinary interpolation
every end at $O$ has just **one possible partner at
another center by a single gap**. First, for fixed $I,J$
and center $O$ in (26), the direction from $O$ to $U$
is fixed. The two switch heights, ordered or not, lie
strictly below $O$ and could not both be on the required
side after reversal. The two downward rays at $O$ have
unique visits on their punctured intervals. Thus they
specify two unique time sides and determine the entire
passages up to first return to the axis. They determine
both visits at $U$ and their correspondence to the
visits at $O$. If starting from a given cyclic tuple
there is no further choice of labels: the two supported
times stay on their respective traversals, and each
collapsed slot follows its specified side. All determined
data at either end are unique up to the cyclic shifts
and the interval (27).


In any one interpolation all different-center gaps
have the same $U$. In fact the two ends of each such
gap are either both strictly above the higher switch
or both strictly below the lower switch. All zero centers
are accounted for by their endpoints, and if the two
classes were both represented some gap would have to
go between them. Every other center $O$ is isolated
among the zero centers since their only possible
accumulation is at $U$. There can be at most one
different-center gap incident to each $O$ in this
interpolation. Two gaps would repeat the straight
departure rays on distinct time intervals. The matched
time projections are proper intervals in the two
separate sides, cut for example at an inner supported
time at which the vertical is traversed. Consequently
the zeros at any $O$ form an initial or final part of
the ordered zero set. There are at most two different-
center gaps in all, and between any two zeros having
the same center all intervening zeros have that center.
This proves the strict half-plane qualification above,
including for the weight argument of V §9.

One may and will choose the interpolation of O §3
with **every degenerate mark or added end in $D(H)$**,
including any zeros in the interpolated continuum.
Indeed take the closure of the limiting exact marks
and the interpolations on the bridges in that proof.
A component contains all the marks by N §1. Along each
interpolation the two lengths increase or decrease
together and their squares differ by a constant.
If a length tends to zero at a sequence of points
on these paths, the distance in both lengths to the
smaller endpoint tends to zero. So do the position
distances throughout the parts of the paths back to
those endpoints, directly by the aligned formulas.
On $f$ their time diameters must tend to zero too,
by absence of pauses on every interval. This includes
the lifted gaps by continuity along these short
intervals. Thus the limiting degeneration is a
limiting mark. The terminal extensions of O §3 add
only ends already related to an actual end within
$\mathcal D$, or a nonzero cap. In the ordinary case
there is no such cap.

We can now apply the compact same-center patching
construction, using just the equality-of-centers
part of the closed comparison relation. This gives
signs $s_0$ satisfying all same-center requirements.
The comparisons at other centers via full gaps work
as before for the centered cases. In a multiple-center
ordinary case all the components retain their centers,
and the preceding argument shows that their same-center
requirements are precisely among those we have covered.


#### Isolating a change

It suffices to check $s_0$ across each different-center
gap. The comparisons at the ends of the gaps and the
same-center comparisons cover the whole interpolation.
Call a gap bad if its two signs differ. In the original
metric all bad gaps have their center distances bounded
below. Indeed otherwise take a limiting link and limiting
ends (in $D(H)$ by the preceding choice). The two limits
give a same-center comparison with opposite signs.
For each positive lower bound there are just finitely
many possible gaps, counting the maximal tracks but
ignoring cyclic shifts and the choice inside (27).
Each of $I,J$ has length greater than twice the center
distance by (26), hence only finitely many maximal
traversals are possible by uniform continuity and
disjoint time interiors. On each axis use the same
finiteness for the intervals off the axis.

Fix a bad gap and its center $O$. In $\mathcal D_O$
take the compact set of all degeneracies with long
times in (27), retaining **all possible collapsed
times** and the cyclic copies. We will reverse $s_0$
on this set. Three points ensure that this reversal
can be localized.

1. No end of another different-center gap lies in
   this set, except for the same comparison up to
   the choices already ignored. At least one long
   time is interior to a maximal straight traversal,
   and the line is determined by the long pair.
   A nontrivial traversal at the other time on this
   same line is unique, even at a turn: a reversal
   would repeat a segment. Thus any such gap uses
   exactly $I,J$. It cannot have this center as the
   joint extremity since one time is interior. The
   departure uniqueness above proves the assertion.
2. Nor can ends of other such gaps **accumulate**
   here. By finiteness they would have center distances
   tending to zero. Both long times are then approaching
   endpoints of their own maximal straight traversals.
   In fact at $U$ this is exact and at $O$ their two
   lengths along the traversals from the upper ends
   are at most twice the center distance by (27).
   Convergence in positions over those small segments
   gives vanishing time differences by absence of
   pauses. But near an interior time of the fixed
   traversal any nontrivial straight traversal has
   that very same maximal extension.
3. At the fixed center $O$ all the same-center
   comparisons near the indicated long pair can
   be handled by a clopen neighborhood in $\Sigma$.
   Here are the details. By the right angle lemma
   applied to the two downward diagonals, all other
   rays of $f$ at $O$ are in the opposite closed
   quadrant or on the downward bisector. In particular
   no horizontal ray is available, and every pair of
   perpendicular rays lies on the two diagonal lines.

   In a comparison of ordinary aligned reflected
   collisions the long pair stays in one component
   of $\Sigma$. To leave such a component by a
   comparison in the centered case requires one of
   the following events, allowing motion inside
   $\mathcal D$ before that event. If the reflected
   collision is compared to a supported one, its
   long times can be interpolated to $E^2$ inside
   $\Sigma$. If the collision in question is supported,
   a nonconstant aligned comparison requires a
   straight ray of $f$ perpendicular to the long pair:
   the support line goes through the center, and the
   reflected slots at the collision are opposite
   across it. With no axial motion the continuum has
   only degenerate positions and is already accounted
   for. In the cap case also include the adjusted
   terminal long pairs of (4). These possibilities
   cover both comparisons with an aligned end and
   comparisons between two caps, by the supported
   collision reduction.

   The interval (27) is a component disjoint from
   $E^2$. In a neighborhood of it in $\Sigma$ every
   long pair is still vertical, since at least one
   of its times is interior to the fixed vertical
   traversal. Thus a perpendicular ray is impossible.
   A cap pair of (4) there would have to make angle
   $\pi/4$ with the two perpendicular lines, contrary
   to $\sqrt{q+h^2}>h$ in the notation of (4).

Take a clopen neighborhood of (27) and its exchange
in $\Sigma$, symmetric and missing the closed exceptions
in 3, by compact component separation. It may be taken
arbitrarily small. Reverse signs in the fiber when the
long times are in this neighborhood. The change is
clopen in the fiber, is invariant under cyclic shift
and misses all total collisions. By 3 it preserves the
same-center comparisons. More explicitly it is constant
on components in the fiber; a component meeting the
change cannot reach any total collision. Of the adjusted
ends that it can meet, all comparisons only interpolate
the long pair within its component of $\Sigma$, since
the other types were avoided.

Perform this for the finite list of bad gaps. For
distinct entries at the same center the corresponding
compact sets are disjoint by the uniqueness in 1,
so choose the clopen neighborhoods disjoint. By 1–2
the changed sets in the fibers can be taken inside
open sets avoiding all other gap comparisons. Thicken
the **change indicators** by the same-center patching
argument: separate the two clopen parts at each of
these finitely many centers by open neighborhoods
with disjoint closures, retaining cyclic symmetry
and the prescribed open restrictions on the change.
The closed relation prevents a same-center comparison
from crossing the parts over a sufficiently small
neighborhood of the center. Take mutually disjoint
clopen neighborhoods in the totally disconnected set
$F$, and use no change elsewhere. This keeps the
indicator zero on components meeting full gaps,
including at different centers. Every bad comparison
has been reversed at just its $O$ end. All other
different-center gaps retain both signs, and all
same-center comparisons remain satisfied. This proves
the proposition.

### Applying the ordinary passage reduction

Here and below take exterior links with the schedule and
additional tests above. Work with a single directed axis
in the network alternative of G. Use O's convention $A,P$
supported on the axis and $B,C$ reflected in it, rotating
to the vertical convention of R whenever we study a
passage. The reduction at a supported collision already
handles any $AP$ end. Suppose there is none. We may
assume we are comparing degeneracies in distinct components.
O §§1–3 supply an aligned interpolation and terminal
pieces as above.

For the moment suppose there is no nonzero reflected
cap. In this case the reduction gives **all** the
hypotheses of the sign-change proposition (26).

* Every degeneration to be compared can be joined in
  $\mathcal D$ to an aligned one. These are limiting marks
  or the aligned witnesses themselves. Indeed the extension
  in O §3 on a mixed piece with terminal ordinate zero
  reaches the original witness, and a fan ending with
  vanishing lengths would already be a supported collision.
  Any degenerate bridge with a degenerate mark needs just
  that mark for the comparison. Keep the interpolations
  with the short-end convention following (27). The
  reflected slots of the resulting continuum are matched
  on time intervals as in (3), and any axis contact has
  strictly positive supported length.
* Take an open interval of this match between consecutive
  contacts at different centers, normalizing them to
  $O,U$. At both centers the visits are distinct by cyclic
  order. At least one of the supported time projections
  varies since their heights have sum $2Y$. They lie on
  opposite sides of the open segment $OU$. To see this,
  at either end the supported positions lie on opposite
  sides of the center. Neither center can be interior to
  either vertical traversal by S. Taking any maximal
  vertical extensions preserves this separation. The
  supported positions occur on the respective complementary
  time arcs: the four slots are cyclic, the interiors
  of the designated reflected intervals are off the axis
  and the supported positions at each end differ from the
  center. A maximal extension cannot pass through a
  designated end. These facts give the complementary
  positions needed in R.
* Times inside this gap are in the hull required for
  the cut arguments, even if not every zero of width
  is an originally specified witness. Indeed the marks
  and the added terminal witnesses span the reflected
  projections. Use the inner pure vertical cut supplied
  by the varying slot. The interpolations on the conics
  or diagonals cannot pass around this cut, and use
  only the closed time interval between their witnesses.
  Cutting first at an interior point of the matched gap
  therefore tests the full family with the original
  witnesses available on both sides. This argument uses
  the full aligned projections to decide whether one of
  the slots is stationary. It does not require a choice
  of supports varying on each shorter subinterval of
  the match.

Apply the two varying slots argument, or the stationary
slot conclusion of (18). In the latter case the only
surviving alternative again gives two nontrivial
traversals. Thus $S,T$ of R §1 are monotone on every
component avoiding their respective switches, even with
$l,h$ attained. Reverse heights if necessary to arrange
$p\le1/2$.

We detail the use of R because its initial statement uses
open height bounds. Those bounds supply the monotonicities
in R §1. Once these are given on the closed range all
further uses here are valid. The no-peak comparison for
$p\ne q$ uses just $T-S$ as a function of height. In the
secant estimates one still has $a<l$ and $h<d$ and on
the low and high ranges respectively $q<c$ and $q>b$.
The strict inequalities at contacts inside the passage
come from $X>0$.

1. R §2 excludes $q<p$ and $q\ge1$ when $p<q$.
   R §§7–11 exclude $0\le p=q<1/2$, and the simultaneous
   half-height argument above excludes $p=q=1/2$.
   R §§12–13 exclude $p<q$ with $0<q<1$. In these
   arguments the tests on the reflected pieces use the
   two orders and the strict width, including the square
   tests at inner and outer records. No extra vertical
   crossing at an extreme is involved.
2. R §14 excludes $p<q=0$. For $p\le q<0$ the terminal
   graph and the initial orders follow from the same
   comparisons and the half-height test. The vertical
   position $-b$ used in the actual departure arguments
   is strictly inside $J$, since $b+c<0$ and $b+d\ge2$.
   Thus R §§15–35 apply and force the two downward
   diagonals at $O$.
3. If $h>1$ then $2-b$ and $2-d$ are interior to $J$
   and $I$ respectively, by $q,p<0$ and $b+d>2$.
   R §36 requires additional visits at the terminal
   wedge and R §§37–43 exclude them. This leaves
   $h=1$, exactly (26).

Consequently for any closed family of exterior links
requiring no nonzero reflected caps after the supported
collision reduction, the sign argument covers the
ordinary passages together with the centered cases.
This conclusion is relative to a closed family. Simply
deleting the links with caps from a larger collection
need not leave a closed comparison relation.

### Both sides of the conic at the split

We now address a nonzero reflected cap followed by an
aligned passage to a contact on the axis. Assume no
supported collision and use the notation of O §20,
rotating and reflecting as needed:
$$
 \begin{gathered}
 L(x)=\sqrt{r^2+x^2},\quad T(x)=(x,L(x)),\\
 m=T(t),\quad m'=T(-t),\quad s=L(t),\quad t>0,\\
 H(x,y)=x^2-y^2+r^2 .
 \end{gathered}                                               \tag{28}
$$
The cap collision is at the repeated position $m$.
The other two slots there are $(2t,0)$ and $(0,2s)$.
At the seam the reflected positions are $m,m'$.
Write $Q=(X,Y),\bar Q=(-X,Y)$ for the paired passage
starting at the seam, up to its first axis contact,
with $X>0$ until then. The visit at $m'$ is unbroken,
coming on $T$ from the vertex. At $m$ the end of
that conic and the start of $Q$ are two different
visits. Call the one that starts $Q$ the $B$ visit.

**Claim.** In $K$ both sides of $T$ are present at
$m$. The incoming side $x<t$ has genuine crossings at
every sufficiently close punctured position. The
other side $x>t$ is supplied in the window of the
$B$ visit. Either $f$ traverses that side there or
a **genuine** passage from $m$ along that side is
available at a fixed stage, with an end of strictly
larger width.

There is no inference that the two visits at the
split concatenate on the original curves.

#### Preparations at a fixed stage

Use O §§20–22, with their residual choices. Also
exclude $T(-x)$ as a gate for $x>0$ where $T(x)\in K$
is not interior to a free patch of $T$. This is a
closed nowhere dense exclusion locally on each
candidate conic away from its vertex, as for the
vertical height exclusions in O §20. Indeed a
nonempty interval in the bad abscissas would give
a free subarc by C Theorem 4. The conic lists are
countable and the choices apply to the extra cuts
as well.

Use the off-mark attachment from O §3. Write $k_0$
for the aligned width at its mark, $k_0\ge t$. The
support is fixed on all sufficiently late stages
after extraction. Write $k_j$ for the corresponding
actual marked width in the first limit at such a
stage. We have
$$
 B=T(k_j),\quad C=T(-k_j),\qquad
       (0,0),\ (0,2L(k_j)) .
$$
The $C$ projection through the vertex and the
horizontal projection give genuine crossings on
$T$ for $-t<x<t$ and on the horizontal for
$0<x<2t$, as in O §§22,29. Each prescribed compact
inner range is covered at a sufficiently late
fixed stage. At any nongate trim in the contiguous
passages of N §2 between bracketing levels nearer
than the gate distances. A gate there has a free
open interval and hence a genuine traversal. The
same reasoning applies to the $B$ projection on any
interval of $T$ extending beyond $t$ in that
projection.

If the $B$ projection of this attachment in the
second limit contains any positive length of $T$,
it must use the larger-width side at the $B$ visit,
since the other side already occurs at the incoming
visit. This includes $k_0>t$. This possibility must
be allowed **even for $k_0=t$**, since the width on the
attachment could go beyond its marked value. There
is nothing further to prove then, or if $Q$ follows
$T$ initially. In this last case the initial motion
must also go toward larger widths.

Suppose henceforth that $k_0=t$, that $B$ on the
attachment limits to the one position $m$, and that
$Q$ does not start on $T$. Then $k_j>t$ at every
sufficiently late stage under consideration by
O §20. Recall that $k_j<t$ would use the incoming
conic in the wrong time window, and $k_j=t$ would
leave no gate. There is a genuine traversal through
$m'$ on $T$. There is also a **genuine vertical
traversal through $(0,2s)$**. Indeed at the mark
the upper supported position is strictly higher.
When $C$ reaches the vertex, the other conic
ordinate tends to $s$ and the upper output tends
to $s+r<2s$. These are positions on the same
assignment with upper slot on the vertical.
The nongate trimming argument now applies to
$2s$ at this fixed stage. The amount of clearance
above $2s$ need not be uniform in $j$. Fix one
such traversal for auxiliary tests before passing
to later stages.

On a short initial interval of $Q$ the function
$H$ is nondecreasing, strictly positive off the
initial point. In fact $H\ge0$ by O §21 at $m'$.
The two genuine straight passages give monotonicity
by the reversal test[†](#ref-mirror-turn) §§1–2,
using a width oscillation less than $2t$ and the
vertical interval just fixed. This requires no
bounded variation or differentiability. A zero
interval at the start would be an initial
continuation on $T$.

#### The case of nonfree contacts beyond the seam

First suppose $K$ has nonpure positions of $T(-x)$
at widths $x>t$ arbitrarily close to $t$. Then
on the initial outgoing passage we have
$$
              X<t,\qquad 0<H(Q)=O((X-t)^2).                 \tag{29}
$$
Indeed apply O (23) in tangent coordinates at $m'$,
with the positive tangent direction toward larger
widths. Tangential projection has nonzero derivative
in width along $T$, and the quadratic error bound
transfers to these coordinates.

In a small fixed neighborhood of $m$, the values
$$
 \{H(v,z):(v,z)\in K,\ v\ge t,\ H(v,z)>0\}
                                                                 \tag{30}
$$
form a countable set.
To see this take the same level on $Q$, avoiding
the countably many plateau levels. The parameter
is unique. Use $(v,z)$ as pin, the position
$(-X,Y)$, and the horizontal and vertical contacts
$$
                       (v-X,0),\qquad (0,z+Y).
$$
The first output is strictly interior to the
horizontal by (29), the second is interior to the
genuine vertical just fixed. At these roots both
diagonals have positive length. Eliminate the two
straight coordinates by midpoint. The other test
is exactly equality of $H$ levels.

Omit also the countably many values of $H$ at
the gates in W. There is now a genuine crossing
of the level arbitrarily close to the indicated
position of $\bar Q$: take a short interval with
strict opposite signs at its ends, then a sufficiently
late fixed stage. No one of the finitely many joins
can cross this level since their limiting positions
miss it. One of the genuine pieces has strictly
opposite signs at its limiting ends, after choosing
the outer ends at strict signs as well. The odd
three-variable degree contradicts collapse. This
is the shorter, genuine-crossing version of O (44).

We recall a detail about how far the marks range.
Unless a second limiting exact mark differs in
reflected positions from the first, the aligned
interpolation of the marks has just the two
reflected positions $m,m'$. Indeed N §3 interpolates
between the indicated widths and heights. The times
would also be fixed by connectedness and no pauses.
Thus to reach the ordinary end the outgoing movement
would have to consist of a terminal extension from
O §3 at the other end. Since we have no supported
collision and seek a contact on the axis, this is
a mixed extension to width zero with the reflected
slots on another conic with vertex on the same
axis. But at positive width the value and derivative
of $z+\sigma\sqrt{R^2+x^2}$ determine $z,\sigma,R$.
Condition (29) forces this conic to be $T$, which
is excluded. Hence a second mark outside a fixed
small neighborhood in reflected positions is
available in this case.

At a sufficiently late **fixed** stage $j$ take
the interpolation of N §3 in plane tuples from
the actual marks. This also works with the finite
chains from the slab rule, since their common plane
tuples are marks. Retain the individual slot bounds.
The aligned $B,C$ positions are $(x,y),(-x,y)$,
both in $K$. For $x$ near $t$ and $y$ near $s$
we have $H(x,y)\ge0$ by the genuine crossing at
$m'$. For $x\ge t$ this leaves only countably
many levels by (30).

Choose a fixed small rectangle
$$
           t\le x\le t+\eta,\qquad |y-s|\le \rho
$$
in the indicated region, with $T$ strictly clear
of the horizontal edges. Start at $T(k_j)$.
Stop the continuum on reaching a side, by boundary
bumping. The level stays zero until then, by
countability. It cannot reach $x=t+\eta$ in this
way for arbitrarily late stages. Otherwise there
is a fixed conic interval past $m'$ in the $C$
projection of the paired passage at the second
limit. We give the time justification below.
Consequently at every sufficiently late fixed
stage the interpolation supplies the **entire**
arc $T([t,k_j])$ in the $B$ projection, not
merely intervals accumulating at $m$.

Here and in the upgrade below we can keep the two
reflected times in a fixed-stage interpolation to
within $o(1)$ as $j\to\infty$, with **no** error
in the plane interpolation. Indeed on each bridge
of N §1 the times in one slot above any one plane
position differ by $o(1)$ uniformly. Otherwise
take a second limit of such bridges. Their connected
time projection would traverse a single limiting
support with a repeated position, contrary to N §2.
This argument includes Hausdorff limits of bridges
at one fixed stage. The supports here are branches
or the corresponding limiting diagonal cross, with
bounded origins by the two perpendicular slots.
Over each point of the plane interpolation take
all times on its bridge for the individual plane
positions and fill each such set by its short
interval hull. These choices have closed graph
by compactness, and the product of the two time
fibers is connected. Thus over a connected plane
arc the resulting compact set is connected and
contains the marked data at its ends. Take the
closure of the union of all these sets and the
marks. N §1 gives a component containing the
marks. For chains fill also the short time
intervals at the common plane tuples, as allowed
by the face rule. All filled times still give
the indicated positions on $f$ in the second
limit, by uniform continuity.

It follows that a continuum reaching the upper
width side from $T(k_j)$ on $T$ for arbitrarily
late stages would give in the second limit an
actual $C$ interval on $T$ from the specified
visit at $m'$ toward larger widths. One side of
that visit goes toward smaller widths, the other
does not start on $T$. This proves the exclusion.
Furthermore, on the connected part which does
reach $x=t$ the reflected times stay in shrinking
windows of the two prescribed visits. Otherwise
a limiting time interval of positive length would
map to one position.

#### From the interpolated interval to a genuine passage

It is important here that the extra conic interval
may shrink to zero with the stage. We give the
argument at a fixed sufficiently late stage, retaining
the actual continua before any interpolation.

First observe that there are only finitely many
possible feet $(0,z)$ of teeth on the two supported
projections at this stage. The axial portions are
intervals, with the point case allowed. Every foot
interior to one of these intervals is nonpure on
it, and C Theorem 5 applies. There are only the
endpoints left. At an aligned attachment with foot
$(0,z)$, one supported slot is the foot and the
other is $(0,2y-z)$. The foot cannot gate, by
the origin exclusions. This applies even for a
singleton axial interval: an actual moving
unaligned part uses a listed origin by G.

There are thus finitely many candidate widths near
$t$ of aligned attachments with $H=0$ and $z\ne0$.
Include all widths given by the finite gate and
foot lists. A gate at a reflected slot specifies
the width and one at the remaining supported slot
specifies $y$, hence the width. Choose $\epsilon$
positive and less than $k_j-t$ so as to miss all
these widths in $t<x\le t+\epsilon$. Exclude also
the widths at jumps in the chain, of which there
are only finitely many at this fixed stage. Require
$T([t,t+\epsilon])$ free of stage gates, since $m$
is not a gate.

Consider first actual marks on $H=0$ with $x>t$
approaching $t$ at this stage. Fix one with
$x<t+\epsilon$ and for $0<\delta<x-t$ use the
closed strip
$$
          t+\delta\le B_x\le t+\epsilon,\qquad
          |H(B)|\le \nu,\qquad B_y>0 .
$$
Take $\nu>0$ sufficiently small, with the positive
branch separated from zero. At all marks in this
strip, attachments with $z\ne0$ are impossible
for $\nu$ small enough, depending on $\delta$.
Indeed otherwise take a limit with one of the
finitely many feet fixed and one of the finitely
many gate conditions fixed, violating the width
exclusion.

In the original continuum through this mark take
its component in the strip. It reaches the boundary
by boundary bumping. In a chain the jump exclusions
allow this within one member. The values of $H(B)$
on the component are countable. This is (30) at
marks, including zero separately. Any other member
can be joined to a mark by a limiting part on one
attachment: take components outside shrinking
neighborhoods of the marks and retain the limiting
positions. This part moves since the starting angle
is off alignment. By G §6 it uses one foot, fixed
on a subsequence from the finite list, hence the
foot is zero. Consequently the level $H(B)$ is the
same as at its mark. This proves countability,
hence constancy. So we have an actual contiguous
$B$ projection on $T$ from the specified width
to one of $t+\delta,t+\epsilon$.

Let $\delta$ decrease to zero with the mark fixed.
If a subsequence goes to the lower side we get the
required passage down to $t$. Otherwise take marks
approaching $t$ and use the passages to the upper
side. These limits are at a single stage, with
$\epsilon$ fixed. By N §2 we can take contiguous
approximations, trim on the abscissa, and pass to
the limit to get a genuine passage since the whole
indicated interval misses the finitely many gates.

For clarity, here is why there is no problem if
the interpolated positions approaching $t$ are
not actual marks. Take them with the times given
by the stopped interpolation. Each is either a
mark or lies on one of the interpolating arcs,
allowing limits at this stage. A limiting arc
of zero length gives an actual mark by closure.
In the interior of a nonconstant arc the nearby
portion with $x>t$ must stay on $T$ by (30),
since its two reflected positions are in $K$.
It follows that the entire interpolation is on
that conic by the quadratic formula in N §3.
The original bridge therefore has its whole
$B$ projection on $T$. This holds also for a
limiting bridge by taking the corresponding
limits of the assignment parameters. That
projection covers the interpolated interval
in width. Unless the interval reaches $t$, its
lower end gives an actual mark on $H=0$ of width
still closer to $t$. Thus either the preceding
argument applies or one of the bridges already
gives the required passage.

All these passages can be taken inside windows
of the $B$ visit tending to zero in stage time.
Indeed use the interpolated positions with their
filled times above. If the lower end mark replaces
an interior point with width tending to $t$, the
two widths differ by at most $k_j-t$ and the time
difference is $o(1)$, by the same injectivity on
a limiting bridge. The portions trimmed to the
short conic interval also have time diameter
$o(1)$ by uniform convergence and absence of pauses.
To check this last statement one can first trim
the bridge in the records to widths in the short
interval, between the prescribed levels. If the
end at such a level changes, the two times over
that position differ by $o(1)$ as above. On using
the contiguous approximations retain the time
windows as in the cut observation above.
This proves the claim in the nonpure case.

#### When the left continuation is pure

If the punctured left interval $T(-x)$ for
$t<x\le t+\eta$ is pure, the last argument in
O §22 under “The two conic intervals” applies
directly, without (24). We spell out the exit
justification. Call a mark good when its $C$
position belongs to this open conic interval
with $t+\delta<x<t+\eta$ for some fixed
$0<\delta<k_j-t$. Any moving part leaving
alignment from such a mark has $B,C$ on $T$,
since on the pure patch the $C$ position in
a moving one-gate part either moves on $T$
or is a generic conic gate there. Restrict
first to positive distance from all other
marks, then let that distance decrease to
zero. As in O §22, up to the first other
mark both projections are on $T$. The upper
exit is excluded by the actual $C$ time at
$m'$ as before.

If all marks were good, this argument would put
both reflected projections of the whole family
on $T$. Indeed each unmarked member has a
connection to a mark along an attachment in
the limiting sense just used. For a finite
chain the jumps are at identical marks in
plane positions. This situation cannot persist
for arbitrarily late stages since it would
give $Q$ on $T$ at its start: the original
reflected time projections span the seam
and the axis contact. Equivalently, the
aligned extensions between their witnesses
use just arcs of the same conic. Therefore at
all sufficiently late stages there is another
mark for every such $\delta$. Let $\delta$
decrease to zero at one stage. We obtain a
$B$ passage on $T$ down to $t$. If the passage
uses a chain, trim at the end to widths strictly
below the finitely many jump widths greater
than $t$, so one original member suffices.
The same trimming at stage gates and the
same time localization as before prove the
claim. $\square$

### Keeping the diagonal comparison across finitely many cuts

This comparison also avoids a difficulty with a negative
divider in R §14. There $F_{c_0}\ge0$ up to the divider
gives $Y+X>0$ on the initial part except at zero. The
conclusion after the divider while the height is still
negative would require a separate argument. We only need
$Y+X>q$ and allow the negative-height lower mark on the
terminal part.

Use R §§17–19. Here are the precise requirements on
the degree construction. Put
$$
  s=X(b),\quad t=-Y(b),\quad y=Y_C,\quad X_C=g(y),
  \quad u(b)=s-t,\quad H_1(y)=y-g(y).
$$
Here $b$ is the time of the lower right slot $B$,
and $C$ lies in a compact inner interval of the
strictly increasing terminal height graph. In
particular $g$ is Lipschitz there. At the diagonal
direction the equations in these variables are
$$
       \mu=u(b)=H_1(y),\qquad \nu=y-s=g(y)-t .                 \tag{31}
$$
On a closed interval of lower times assume the
bounds of R (20), with slack on the strict
inequalities. Use $p\le q<0$ with the two
monotonicities of R §1 on the components avoiding
their switches. It suffices that there be a finite
subdivision for these hypotheses, using in the
common-switch case the initial, middle and terminal
descriptions of R §18. A separate initial analytic
arc with no diagonal interval is harmless.

Use the corrections $\Lambda(b),\Gamma(y)$ of R §18
with **all** intervals of constancy of $u,H_1$
of positive length, on fixed enlarged projection
intervals throughout. Thus $\Lambda$ counts the
signed change of $s$ on the lower intervals and
$\Gamma$ the increase of $y$ on the upper ones. Put
$$
     s_*=s-\Lambda,\quad t_*=t-\Lambda,\quad
     y_*=y-\Gamma,\quad g_*=g-\Gamma,\quad W=y_*-s_* .
$$
These functions are continuous. R §18 gives finite
total variation of the corrections and a countable
cover of $(s,\Lambda)$ by compact Lipschitz images of
subsets of the real line. The estimates there apply
to all such intervals.

**Claim.** Take compact connected sets of tuples
tending to a continuum satisfying (31). Suppose
each set is a finite union of the following pieces:

* compact connected sets obeying (31), each
  with $\mu$ in a countable set or $\nu$ in
  a finite set as in R (21), allowing the lists
  to depend on the piece;
* compact sets on which $(\mu,\nu)$ approaches a
  **fixed finite list** of pairs, with errors
  tending uniformly to zero.

Then $W$ is constant on the limit continuum.
The finite list in the second item can change in
a subsequent limit. This form permits the conic
cuts of R §47. The additional face components have
fixed center, and the small connecting segments
need not satisfy any exact equations.

#### Proof

On each piece of the first kind $W$ is constant
by R §18. Add the levels of all the chosen intervals
to its countable list for $\mu$, and note that the
choice of a larger domain adds only constants to
the cumulative corrections on the projection intervals.

For the second kind we show that on the exact limit
at any **one** fixed pair $(\mu,\nu)$ the possible
$W$ values form a nowhere dense set. On the compact
part where both variables are outside the open
intervals counted in the corrections this follows
from the null range argument of R §18. Namely
$y=s+\nu$, so in the indicated Lipschitz
parametrizations $\Lambda$ and $\Gamma(y)$ are
Lipschitz and separately have null image on this
part. Their difference has null image there as
well, by differentiation and the area formula.
Use $W=\nu+\Lambda-\Gamma$.

For the other parts we need two simple level
observations.

1. On $H_1^{-1}(\mu)$ the range of $y_*$
   has empty interior. Indeed $y_*$ is nondecreasing,
   and $H_1$ is constant on its fibers, by integration
   of the Lipschitz function on any interval on
   which the counted intervals have full length.
   If the image contained an interval of positive
   length, $H_1$ would be constant between preimages
   of two different inner values. That very interval
   was counted in $\Gamma$.
2. On $u^{-1}(\mu)$ the range of $s_*$
   has empty interior. At the two switch heights,
   $s$ is specified by $\mu$ and the height. For
   $p<q$ split at the minimum of $S$ as in R §1.
   On each piece $\Lambda$ is Lipschitz in $S$
   so this fixes $\Lambda$ too. At $p=q$ use
   constancy of $\Lambda$ on the middle and
   monotonicity of $S$ on the end pieces.
   On the separate analytic arc the correction
   is constant and the assertion immediate.

   Away from the switches take countably many
   compact inner intervals, avoiding zero width.
   On a small such interval take as parameter
   the sum of the two active quadratics with
   signs making both nondecreasing. It is strict,
   and $(s,u)$ is Lipschitz in it. The signed
   gradients in these coordinates are independent
   since the anchors are distinct and $s>0$.
   Pick a constant covector in their open positive
   cone with first coefficient nonzero, and
   rescale it to $(\epsilon,\lambda)$ with
   $\epsilon=\pm1$. After shrinking the interval
   it remains in that cone with both coefficients
   bounded below in the signed gradient basis.
   Therefore $w=\epsilon s+\lambda u$ has
   derivative bounded positively below almost
   everywhere in the chosen parameter.

   Now $w_*=\epsilon s_*+\lambda u$ subtracts
   exactly the increments of $w$ on the counted
   intervals. It is nondecreasing, and constancy
   on any interval requires the counted intervals
   to have full measure there. Thus $u$ is then
   constant by absolute continuity. On a level
   of $u$ the ranges of $w_*$ and $s_*$ agree
   up to sign and translation. Apply the proof
   of 1 to $w_*$ and $u$. Each compact piece
   gives a nowhere dense set. Countable union and
   the Baire theorem give the assertion.

Inside a counted open lower interval $s_*$
is constant, so observation 1 applies to the
difference. Inside a counted upper interval use
2 instead. This adds only countably many compact
nowhere dense sets to the null range. The whole
range at the fixed pair is compact, proving the
assertion.

If $W$ were nonconstant on the limit, take a
closed interval of positive length strictly inside
its range missing these finitely many compact
exceptional ranges. At all sufficiently late
indices the connected sets still cover the
interval, and no piece of the second kind can
meet it by compactness. Finitely many constant
values cannot cover it. This proves the claim.

#### The required straight interval

In particular take the two lower marks of R §17
with the stated clearance, either directly or by
letting the lower cuts tend to zero after applying
the claim at fixed cuts. The two $B,C$ records are
$$
 \begin{array}{c|cccc}
     & s & y & \mu & \nu\\ \hline
  A=O&M+K&M+K&M&0\\
  B=O&0&L&0&L
 \end{array}
        \qquad K,M,L>0 .
$$
In the iterated version take a limit continuum
including both marks first to select the enlarged
projection intervals. The strict bounds for this
continuum persist there by compactness and
continuity, so the **same** corrections can be
used at all sufficiently late cuts. The
constancy therefore passes to the final limit.

Subtracting the values of $W$ at these records gives
$$
 \Lambda(b_{A=O})-\Lambda(0)
      = L+\Gamma(M+K)-\Gamma(L)
      \ \ge\ \min(L,M+K)>0 .
$$
This recovers R (23) even with the subdivisions.
In particular if $F_e=X^2-Y^2+2eY$ is nondecreasing
up to the last $q$, $e\ge1$, there is a contradiction.
On a counted diagonal there its increments are
$2(\mu-e)$ times those of $s$, with $\mu<1$,
so $s$ cannot increase. On the terminal part
increasing height also precludes this. This argument
uses no sign of $\mu$ other than the upper bound.

The same contradiction applies when $p=q<0$
and the first hit of $q$ is on the initial
analytic conic from the cap tip. There is no
straight diagonal there. Between first and last
hits the two active quadratics on every complete
excursion are monotone in the same direction, by
their end comparison. Their anchors straddle
$\mu$ by R (20), so the two increments on a
diagonal would have opposite signs. The terminal
part is unchanged. $\square$

### Two adjacent contacts on a rectangular hyperbola

We give a test which avoids having to classify the
possible continuations of a circle at a split in the
conic. In particular it is independent of the sign of
the curvature in height coordinates. Use real plane
coordinates relative to the center of the conic,
$$
  T(x)=(x,\sqrt{r^2+x^2}),\qquad r>0 .
$$
The letters $A,B,P,C$ in this test run in geometric
rhombus order. We do not impose this order on their
times.

#### The residual has no open rectangle of zeros

Suppose $A,B$ are on $T$ and put
$$
 P-C=(u,v)=B-A,\qquad u>0,\qquad D=u^2-v^2>0 .
$$
The last strict inequality holds automatically for
two distinct contacts on $T$. Midpoint and the conic
give the unique contacts
$$
     A+B=\lambda(v,u),\qquad
     \lambda=\sqrt{1+4r^2/D}.
$$
Indeed the sum and difference are orthogonal for
the form $x^2-y^2$. The sum has positive ordinate.
This elimination is regular, since the tangent
slopes at $A,B$ differ. The residual is
$$
 {\cal R}(P,C)=|P+C-\lambda(v,u)|^2-4(u^2+v^2).               \tag{32}
$$
Its zero means $|A-C|=|B-A|$. One must separately
require positive area.

**Algebraic claim.** There are no two infinite
plane sets with $u>0,\ D>0$ on their product and
(32) zero throughout it. In particular this holds
on a product of two open time intervals of the walk.

Here is a proof including the algebraic degeneracies.
In coordinates $x+y,x-y$ write $P=(w,z), C=(W,Z)$.
Thus $D=(w-W)(z-Z)$ and twice (32) is
$$
 \begin{aligned}
 G_\lambda={}&(w+W-\lambda(w-W))^2+(z+Z+\lambda(z-Z))^2\\
             &\hspace{7mm}-4\big((w-W)^2+(z-Z)^2\big).
 \end{aligned}
$$
Use the polynomial $G=D^2G_\lambda G_{-\lambda}$
after substituting $\lambda^2=1+4r^2/D$. It is
symmetric between the two points and under simultaneous
exchange of their two coordinates. For each fixed second
point it is nonzero as a polynomial in the first two
coordinates, as seen by taking $w=z$ large.

We record an observation about complex zeros. If
$w\to\infty$ in modulus, $z=o(w)$, and either
$z\to\zeta\ne Z$ or $|z|\to\infty$, then $G=0$
at a fixed $(W,Z)$ gives
$$
                 0=W+\frac{r^2}{z-Z}-\frac{z^2}{2w}+o(1).    \tag{33}
$$
Indeed $D$ tends to infinity in modulus. The root of
$\lambda^2=1+4r^2/D$ tending to $+1$ has
$G_\lambda/w^2\to-4$. Use the other root
$-1-2r^2/D+O(D^{-2})$ and divide $G_\lambda$ by
$8w$. The first square comes from
$2w+2r^2/(z-Z)+O(|w|/|D|^2)$, and the second is
bounded. This proves (33).


If infinitely many $C$ have one coordinate fixed,
say $Z=\zeta$, then $G=0$ on the whole complex
line for every $P$. Taking $W$ to infinity in
(33), with the points exchanged, gives
$w(z-\zeta)=r^2$ for every $P$, since $z\ne\zeta$.
Thus for each of these $C$, $G=0$ on that whole
rational conic in $P$, by substitution and clearing
denominators. Take $z$ to infinity there with
$w\to0$. For every $W\ne0$ in the infinite list
we get $ZW=r^2$ by (33) with the coordinates
exchanged, impossible.

Otherwise take one fixed $C$ and an irreducible
complex factor of its polynomial vanishing on
infinitely many of the given $P$. Every other
$C$ gives a polynomial divisible by this factor,
since two coprime plane polynomials have only
finitely many common zeros. Equivalently, eliminate
one coordinate by the resultant and treat vertical
line factors separately. The common complex curve
has an unbounded sequence of points, since it
either is a vertical line or projects onto all
but finitely many values of one coordinate.
Exchange coordinates and take subsequences to
have $|w|\to\infty,\ z/w\to\alpha$ finite. If
$\alpha\ne0$, the two choices of $\lambda$ give
limits $-4,-4\alpha^2$ for $G_\lambda/w^2$, both
nonzero. Thus $z=o(w)$. The possibility
$|z|\to\infty$ in (33) would make all $W$ equal.
Consequently take $z\to\zeta$ finite. We get
$$
                        W(Z-\zeta)=r^2
$$
for every $C$ except the finitely many with $Z=\zeta$.

Again $G=0$ on this entire rational conic in
the second point for every original $P$. Taking
$Z$ and $W$ separately to infinity gives
$zw=r^2$ and $w(z-\zeta)=r^2$ respectively,
for a real $P$ with $w\ne0,\ z\ne\zeta$.
Such a $P$ exists by the line argument with
roles reversed. Hence $\zeta=0$. We may now
substitute $C=-P$ into the polynomial identity.
Then $D=4r^2,\ \lambda^2=2$, and neither factor
vanishes since $w^2+z^2>0$. This proves the
claim. $\square$


#### When is a change of sign possible?

Return to a cap with $m=T(t),\ m'=T(-t)$.
Use the genuine through passage at $m'$ and both
punctured directions near $m$ from (28), allowing
the increasing-width side on the walk alone.
Use $t/s\le1/\sqrt3$ where $s=L(t)$, as in
[AA2](vertical-center.md). For clarity,
if the inequality fails, take $x<t$ with
$x/L(x)$ just above $1/\sqrt3$. Translating
$T(-x),T(x)$ to the tooth at height zero uses
the horizontal shift $\sqrt{4x^2-L(x)^2}$.
Both outputs are interior to the tooth. With one
conic contact pinned this is a transverse test
on the other conic and the two tooth passages,
impossible by genuine degree.

Suppose $(X(q),Y(q))$ and $(-X(q),Y(q))$
are two ordinary reflected passages on open
intervals of the walk. Use the first for $P$,
the second for $C$, with independent times.
Consider a pair of times whose contacts are
$$
   P=(t+v,s+\epsilon h),\qquad C=(-t+v,s+\epsilon h),
   \qquad h=\sqrt{4t^2-v^2},\quad |v|<t,\quad
                    \epsilon=\pm1,                            \tag{34}
$$
with positive ordinate. Here $v$ is a displacement. These are precisely
the local zeros of (32) with $A=m', B=m$.
Both upper contacts are off $T$ since
$h>|v|$ and $|L'|<1$.

On a small open time rectangle about this pair
the residual has one weak sign locally except
possibly at the simultaneous positions (34).
This includes a zero at which **one** of the
lower contacts is at its split width. Indeed at
every zero the two contacts are near $m',m$,
both lengths are bounded below, and the two
diagonal lines are transverse to $T$ at the
respective lower contacts. For the latter, at
(34) their absolute slopes are
$h/(2t+v),h/(2t-v)$, both strictly greater
than $1/\sqrt3$.

At any nonsimultaneous zero choose the orientation
by reflection and exchange so that the contact on
the right is away from the split. Reflection of
the upper positions is available on the given
walk intervals. The lower contact on the left
now has a genuine crossing in all cases. On the
right use a genuine crossing or a time interval
on the walk, shortening the parameter rectangle
to keep strict clearance at both lower ends.
The genuine option on the right can use one
crossing about the specified punctured position.
The ordinate positivity, both off-conic exclusions
and transversality persist on these windows.

There cannot be a nonconstant link within these
ordinary test windows. With both lower positions
genuine this is R §46. In the remaining case
use a genuine conic window also on the left and
W on the right. If both lower contacts are fixed
in the second limit, changing angle would give
a motion on a principal assignment with two
fixed slots, impossible by N §§2–3. At fixed
angle the two diagonal lines and hence all
positions are fixed.

If a lower contact moves, apply O §4 to obtain
a smaller connected part still moving this slot
with fixed perpendicular bisector of it and its
opposite. The proof there applies equally to
a genuine conic slot, by the same localization
in a free patch. The other lower contact belongs
to this line and to $T$, so is fixed. Label
this contact $B$ and the moving one $A$, exchanging
names for the calculation if needed. The whole
analytic family on a short interval has the form
in orthonormal coordinates on the bisector,
$$
             B=0,\qquad A=(x,y),\quad P=(x,-y),
                  \quad C=(2x,0),\qquad A\in T .                \tag{35}
$$
The coordinate origin in (35) is the stationary
point, not the center of $T$. All three indicated
arcs move, since the projection of a conic
interval is nonconstant.

Reflect the entire family if needed so that
the stationary lower contact has a **genuine
through passage** on the left. This is legitimate
even if the fixed contact originally lay on the
walk-only part of the right conic. The reflected
moving lower contacts belong to $K$ on a whole
interval by the two sides at the split. Both
reflected upper intervals belong to $K$ as well.
Among the three moving analytic arcs choose
simultaneous free inner positions with nonzero
velocities. This is possible on a dense open
set by C Theorem 4 on the arcs, after avoiding
critical points. There are genuine passages
through these positions by first exit.

With $P$ pinned the differential in $A,B,C$
is invertible at an ordinary such parameter.
Indeed at a kernel vector we have
$dA=dB+dC$, $dC$ horizontal, and differentiation
of $(P-A)\cdot(B-C)=0$ gives
$$
                       x\,dx-y\,dy=0 .
$$
On the conic of $A$ this can annihilate its
tangent only at isolated positions. An interval
on $x^2-y^2=\text{constant}$ in this frame
would give the original conic center at $B$.
Thus $dA=0$, and the transversality at $B$
to the horizontal gives $dB=dC=0$. This is
the forbidden genuine three-variable degree.
It proves the no-motion assertion.


If both strict signs occurred in the shortened
rectangle, one could keep one of the two upper
variables fixed and obtain both signs in the other.
Indeed take two open subrectangles of strict opposite
signs and use the algebraic claim at a cross product
of their projections. With this pin fixed, bracket
the other variable by the two signs. The two midpoint
equations have the unique regular solution above.
Throughout the rectangle the lower contacts stay
in the chosen windows with slack. Thus the three
equations have odd degree, by eliminating midpoint
and using the opposite signs. With genuine conic
traversals straighten their parameters on the graph
between bracketing ends. All margins persist for a
short interval of pins. By N §§1–2 a link spanning
that interval is necessary, contradicting the
no-motion assertion. This proves the local weak
sign rule.

#### Continuing a square at the split

Here is a useful consequence. Suppose the upper
passages are two copies of a width graph $V$ for
$0\le x\le x_*$, $x_*>t$, with $V(0)=U$,
$V(x)>0$ in the interior. Assume
$$
            V(t)=s+2\epsilon t,\qquad
               |V(x)-U|=o(x)\quad(x\downarrow0),
$$
and that the secant slopes of $V$ have absolute
value strictly below one on a neighborhood of $t$.
Assume $V(x_*)$ is not attained in $[0,x_*)$.
Then these data are impossible.

On the diagonal of equal upper widths $x$, the
residual is
$$
                    4\big((V(x)-L(x))^2-4x^2\big).
$$
Thus it changes strictly through zero at $x=t$,
by the two strict slope bounds. Write $w,k$ for
the independent upper widths. The simultaneous
zeros (34) are confined to $w+k=2t$. In a small
open square about $(t,t)$ each component off
the actual simultaneous zeros has one weak sign.
Indeed the two choices of local weak sign define
disjoint open sets there since no open set can
have both choices. The two half squares must have
opposite signs by the diagonal test. If any point
of the intervening line were missing from the
simultaneous zeros the two halves would be
connected through it. We have therefore proved
$$
     V(t+v)=V(t-v)=s+\epsilon\sqrt{4t^2-v^2}                  \tag{36}
$$
initially.

The same identity continues until $v=t$ or
$v=x_*-t$, whichever comes first. At any earlier
putative last value the same local sign argument
applies. The signs of the two halves are still
opposite there, by overlapping open rectangles
along the compact segment of simultaneous roots,
using absence of open zeros in every overlap.
Hence that rectangle again has simultaneous
zeros on the entire intervening line. At
$v=x_*-t\le t$ the two widths would give an
earlier attainment of the end height. If $v=t$
first, (36) gives a one-sided derivative at zero
of absolute value $1/\sqrt3$, also impossible.
$\square$

In particular no slope bound was needed on the
departing upper charts at the end of a circular
interval. We used the genuine passage at the
unbroken copy of the split, without joining the
two different visits on the other copy.

### A conic continued on the walk alone

Consider a single cap followed by an ordinary end.
We explain the use of R §§45–48 and 55–62 when
the continued conic beyond $t$ is given on the
walk itself, with no assumption of genuine
through traces on its right side there. This
includes an original alignment of width exactly
$t$ followed by an initial conic interval on
the match. In this paragraph suppose $U\ne r$,
and the physical heights are positive. Take a
sufficiently short continuation.

The left side has the required genuine passages
from the vertex up to some width $k>t$. In
fact by O §51 there is a fixed stage with
$k_j>t$ and its $C$ projection on the cap.
This only needs the exclusion of a gate at
$m'$ when $m$ is nonfree, in addition to the
other exclusions in O §20. Trim there and
use the free patches at gates as before.

The gap
$$
                    U\notin(r,2L(k)-r)                        \tag{37}
$$
still holds, reducing $k$ if needed. Indeed
the three positions computed for a pin at $U$
in R §45 are regular in their parameters. The
vertex contact and the left contact are genuine.
On the right any free position also has a genuine
through trace. Thus locally on the walk near $U$
the computed right contact stays in the nonfree
part of the conic, a totally disconnected set
by C Theorem 4. On a short **two-sided** interval
at each visit to $U$ that coordinate is therefore
fixed, the same for all the visits. The regular
arc in the proof of (46) of R now gives exactly
the same contradiction. In particular this
excludes the equality $U=2s-r$.

Use a generic common conic cut $u$ of R §46
of width strictly between $t$ and $k$ with
both copies in free patches. In the three
ordinary cells any required exact window about
a marked conic position is available, as are the
exact windows through the vertex. On the interfaces
where both adjacent positions belong to the conic
end of the domain, the position at the cut is
in a free patch and the other position can be
taken on the unbroken copy with genuine passages.
Indeed use exactly the orientations of R §§46,59:
the slot on the side of the split is at the cut
or outside the conic part, and the unbroken one
can run through the split width. Thus the
finiteness arguments on the internal faces and
the exclusion near the walls adjacent to the
fourth cell are unchanged.


In the fourth cell, where both adjacent positions
are on the conic, neither of their opposites can
be on it. Use R §47: otherwise the remaining
two positions are on the axis by the product
identity. They must be at the two tips, which
would require $2L(x)=r+U$ with $x<k$, impossible
by (37). Thus the two opposite positions are
away from the whole conic portion under
discussion, with slack. One can choose either
orientation for their actual intervals.

When both conic widths are close to $t$ the
argument (34)–(35) excludes any nonconstant
link in an available cell. The transversality
check there is uniform by compactness. In fact
even a limiting endpoint $|v|=t$ causes no
problem here. For $\epsilon=+1$ the diagonal
slopes have opposite signs to the respective
conic tangent slopes. For $\epsilon=-1$ tangency
would require $s=\sqrt3t$, making the ordinate
zero, impossible. The angle calculation is in
physical coordinates also for the terminal cap,
with the opposite pairs exchanged in their
naming. Shorten the continued interval before
choosing $u$ to ensure this assertion whenever
both widths are at least $t$.

For precision, subdivide additionally at one
fixed generic free width just below $t$ on
both legs, so that pairs nearer to $t$ on
both legs are in that same neighborhood. If
one position is on the earlier portion, place
the other on the unbroken copy whenever it
might reach or pass the split. Both are then
genuine, using chains with generic joins as
in R §46. The new cuts have zero-dimensional
root sets by the same extraction on a marked
conic face in the fourth cell. The remaining
subdivision to separate simultaneous changes
uses the same cuts as in R §46, chosen after
this one. All these choices are compatible
with retaining the prescribed signs on the
outer and turn faces. In particular in the
fourth cell we have used the actual ordinary
intervals whenever we invoke (35), applying
the genuine three-slot test there only on the
resulting analytic arcs. This proves the
extension.

### The side of the split when the ordinary end is below the vertex

Here is a reduction which avoids estimating the total
motion on the descending diagonals. Use physical
coordinates throughout, as in (28), with
$$
  I=[a,b],\quad J=[c,d],\quad a<b<r<c<d,\qquad
  0\in\{a,b\},\quad c\le2s\le d .
$$
Use the maximal traversals of the two supported slots.
Write
$$
 \begin{gathered}
   l=(a+c)/2,\quad h=(b+d)/2,\qquad
   p=(a+d)/2,\quad q=(b+c)/2,\\
   S=\max(J_a,J_d),\qquad R_*=\min(J_b,J_c).
 \end{gathered}
$$
Take a nonzero cap with an ordinary end, with $Q$
following $T$ on a positive interval past the split
and $l\le Y\le h$ on $Q$. As before $X>0$ up to the
first ordinary end at $U$. Assume the two component
monotonicities of R §1 on $Q$, including the extreme
rows. Assume also
$$
                      U<r,\qquad U<\min(p,q),\quad p\ne q .     \tag{38}
$$

**Claim.** If there are positions of the walk strictly
exterior to $T$ arbitrarily near $m$, then $U=l$.
Moreover the long pair at $U$ is a singleton component
in $\Sigma$ and there is no ray perpendicular to its
line at $U$. Here exterior means $H>0$ near $m$.
There is no sign requirement on $H$ farther along $Q$.
In particular intermediate returns to the conic at
widths less than $t$ are allowed.

#### Two ends and a one-sided neighborhood

First $Y>0$ everywhere, by R (45) and $b\ge0$.
Near $U$ the two controls are $J_a,J_c$. By R §1,
$S$ has no peak. If $p\ge s$, then
$$
         S(m)=-r^2+2as-a^2<-(U-a)^2=S(U)
$$
since $a\le0$. If $p<s$, the function $S=J_d$
increases strictly on the initial conic after $m$,
since along this conic it equals $-r^2+2dY-d^2$.
Hence in both cases $S$ is nondecreasing near $U$.
There $Y>U$ except at the end, by $X>0$. Thus $J_c$
is nonincreasing near $U$ by its end comparison.
So $Y$ decreases strictly, by subtraction and no
pauses. The two graphs $(\pm X(Y),Y)$ have the
orders of R §37 in the coordinates with $u=Y-U$,
$$
              B=c-U>0,\qquad D=a-U<0 .
$$

There is no return to $m$ on $Q$. If $p\le s$,
the initial increase of $S=J_d$ already proves it.
Otherwise at any proposed return and throughout
the intervening interval
$$
                        S\le S(m)=J_a(m).
$$
Locally near the return $H\ge0$ by O §21 at the
unbroken **left** copy. At any such time with
$Y\le s$ one has
$$
                J_a-J_a(m)=H+2a(Y-s)\ge0.
$$
Thus $H=0$. If $a=0$ this works also for $Y>s$.
For $a<0$ we have $b=0$ and $q=c/2\le s$.
Near a return where $q<s$ use monotonicity of
$H=J_b+r^2$ there and $H\ge0$ on both sides.
This would give an interval of $T$ at the return,
repeating an interval already used on the left.
For $q=s$ consider any final excursion above $s$
ending at the return. At its start $H\le0$ by the
bound on $S$, and at its end $H=0$. Thus it ends
with an interval of $H=0$ by monotonicity. More
generally every complete excursion above $s$
between the two visits has $H\le0$ throughout, by
its end values. Hence $H=0$ throughout a short
left neighborhood of the return in time, again
impossible. This proves the assertion.

Close the circuit on $Q,\bar Q,T([-t,t])$.
It consists of two actual intervals of $f$ joined
at $m$ and $U$. Near $m$ it consists just of the
two halves of $T$, and near $U$ just of the two
terminal graphs. Its odd side at $U$ is the open
wedge between them by the parity on the vertical
axis, which is odd precisely between $U$ and $r$.
At $m$ the odd side is the **exterior** of $T$.
For this last assertion one must allow contacts
elsewhere along the conic. By the genuine passages
at $T(-x)$ for $0\le x\le t$ and O §21, a whole
one-sided neighborhood
$$
           0\le x\le t,\qquad L(x)<y<L(x)+\eta
$$
misses $Q$ for some $\eta>0$: apply the exclusion
on the left and use reflection and compactness.
This neighborhood misses the circuit and runs to
the upper vertical ray of even winding. A crossing
at $m$ changes parity. We have used no simplicity
of the full circuit.


#### A forced entrance at the ordinary end

On the other time side of each designated visit
to $m$, go up to the prescribed long position on
its complementary arc, either $(2t,0)$ or $(0,2s)$.
These two arcs of approach have disjoint interiors.
In fact the long times separate the two visits by
cyclic order, and they are outside the two designated
intervals by the axis avoidance and positive heights.
The assertion works also when the two approaches end
at the same prescribed time. Both prescribed positions
have even winding, by the strict positive height of
the circuit and by the upper vertical ray.

Use the **last** visit to $m$ before the stop on
each approach. By [Appendix AB1](vertical-center.md),
if exterior positions occur arbitrarily near $m$ then
at least one of these two time sides has exterior
positions arbitrarily near its start. Here both
punctured halves of the conic are actually on $f$.
On the corresponding complementary time interval,
off-circuit positions retain their parity until a
hit of $U$, by the approximating circuit argument
of R §22 or AB2. Indeed on compact inner intervals
missing the two joins the simple approximants miss
both closing segments and both designated arcs.
The off-circuit positions are dense by unique free
visits. Since the starting parity is odd and the
stop has even parity, there is a first hit of $U$
from within the closed wedge, with open wedge
positions arbitrarily close to that hit.

If $U>l$, both $2U-a$ and $2U-c$ are interior
to the respective opposite traversals, by (38).
The genuine short departures at $a,c$ are available
by maximality and W §7 as in O §49. At $a=0$ one
may simply use the horizontal. Thus O §46 excludes
even this one further entrance. If $U=l$, both
tracks point to increasing $u$ and $B=-D$. The
terminal collision and perpendicular ray arguments
above apply verbatim. In particular no match of the
long times can move from this pair, independently
of the choice of collapsed times. The pair is
interior to the product of its open excursions.
Consequently it is a singleton component already
in $\Sigma$, by C §2 and boundary bumping.
This proves the claim. $\square$

The same proof works for equal switches if the
terminal graph orders and no return to $m$ are
available by other means. For example if $p=q>s$,
any return to $m$ would be on an open interval
$Y<p$ with $a=0$ or $b=0$. In the latter case
$q=c/2\le s$, so necessarily $a=0$. Thus $S=J_0$
is monotone there and the genuine left copy excludes
the return, as before. The terminal orders then
suffice. The alternative with **no** exterior
positions is a local question at the split,
treated separately in Appendix AB.

### A degree calculation at a joint endpoint

Here we use only two monotone functions on the terminal
graph. The result is a cut of degree zero across the
**whole interval of possible long pairs** at a positive
height. It is independent of the gates and does not ask
for any purity of the reflected points. We give first
the local degree calculation and distinguish it from
the use of the cut in a global sign test.

Take coordinates at the terminal center so the maximal
supported tracks both go upwards from their ends at
$-B,B$ with $B>0$. Use the actual times of these
ends. Suppose the two short positions on the walk
are on terminal graphs
$$
               (g(u),u),\quad(-g(v),v),\qquad
             g(0)=0,\quad g(u)>0\quad(0<u\le u_*) .
$$
The parameters $u,v$ increase strictly away from
the terminal time. Write $G=g^2$, and assume
$$
       L_{\pm B}(u)=u+(G(u)-u^2)/(\pm2B)
$$
are nondecreasing. Thus $G$ is Lipschitz. Assume
$L_{-B}$ is not constant on any initial interval.
This is automatic for $L_B$ by positivity. Assume
on the time side of each long visit opposite to
its track there are points arbitrarily close
with abscissas of one **common** strict sign. We do
not require one-sidedness throughout those time
sides. Reflect so the indicated sign is positive.
All four times are different and have their
specified cyclic order.

Write the long positions
$$
                     D=(d,-B+z),\qquad P=(w,B+h).
$$
Let $E=0$ mean the two midpoint equations and the
last equation in
$$
 \begin{split}
       d+w&=g(u)-g(v),\qquad z+h=u+v,\\
       (u-v)(2B+h-z)&=(d-w)(g(u)+g(v)).
 \end{split}                                                   \tag{39}
$$
These are the rhombus equations in the four slots.
Use exactly the same plane equations on perturbed
paths, with actual horizontal coordinates in place of
$g(u),-g(v)$.

**Proposition.** There are arbitrarily small product
boxes of the four times, and a continuous function
$\sigma$ of the lower long ordinate, such that with
$$
                         \psi=u-\sigma(z)
$$
the following hold.

1. All roots of $(E,\psi)$ are in the interior,
   positive in area, with $d=w=0$, $u=v=\sigma(z)$.
   With arbitrarily short extensions of the two long
   time intervals on their departing sides, the
   possible limiting records, as these extensions
   shrink, are precisely the designated times
   continued along the two graphs and tracks with
   $0\le z\le 2\sigma(z)$, $h=2\sigma(z)-z$.
2. The degree of $(E,\psi)$ on the whole box
   is zero, also on sufficiently close uniform
   approximations, in particular on the actual
   contours of the two-stage construction.
3. At the end $z=0$, the value $L_{-B}(u)$
   is taken only once on the local graph. At
   $h=0$ the same holds for $L_B(u)$.

**Proof.** Choose an arbitrarily small positive
$\epsilon$, well inside all four given intervals,
and let
$$
  0<u_-<\epsilon,\quad 0<u_+<\epsilon
$$
be points of positive derivative of $L_{-B},L_B$
respectively. These exist by absolute continuity.
They have the uniqueness in 3. Take $\delta>0$
less than one quarter of both. Choose $\sigma$
constant $u_-$ for $z\le\delta$, constant $u_+$
for $z\ge2\delta$ and linear between. Its values
are between $4\delta$ and $\epsilon$.
In particular $0\le z\le2\sigma(z)$ simply gives
the interval $[0,2u_+]$.


Use $[0,3\epsilon]$ on each graph and $[0,5\epsilon]$
in each of $z,h$ on the verticals. Adjoin short time
intervals on the opposite sides at the latter two
ends, finishing at $d>0,w>0$ respectively. Choose
them sufficiently short, depending on the selected
heights. At a root with $\psi=0$ the ordinate $v$
is close to $u$ by (39), since $d,w$ are uniformly
small, so neither short slot is at an end. Neither
long slot can be at its far vertical end by the
ordinate sum. At most one long slot can be on
a departing portion since the sum exceeds $7\delta$.
In that case $u$ equals $u_-$ for a departure in
$D$ and $u_+$ for a departure in $P$.

In the first case $w=0$. A root with $d\ne0$
would require $u\ne v$ and
$$
          \frac{G(u)-G(v)}{u-v}=2B+u+v-2z .
$$
For $u=u_-$ near $v$ the left side is strictly
**less** than the right, with slack by the positive
derivative there and small $|z|$. In the other
case $d=0$ and $w\ne0$ would require
$$
          \frac{G(u)-G(v)}{u-v}=-2B+u+v-2h ,
$$
with the left side strictly **greater** since
$u=u_+$ and $|h|$ is small. Hence every root
is aligned. This also excludes the remaining
lateral faces. There can be additional hits of
the vertical on the short departing time intervals.
They give only the indicated end records when
those intervals tend to zero. Conversely the
whole indicated interval is present on the
unperturbed graphs and tracks.

For the degree, deform **both** functions $d,w$
through their straight homotopies to one small
positive constant $\rho$, keeping all ordinates
fixed. The clearance on the graph faces and far
vertical faces persists. On the departing face of
$D$, before the end of the homotopy, $d>w\ge0$
at a possible root, since the other slot must
be on its vertical portion. Thus the required
first right side is now multiplied by
$(d+w)/(d-w)\ge1$, still impossible. On the
departing face of $P$ the second right side is
negative and is multiplied by $(d+w)/(w-d)\ge1$.
Finally $d=w=\rho$ forces $u=v$ and $2\rho=0$.
Thus the degree is zero. The homotopy has boundary
clearance on each fixed box, and uniform perturbation
gives the same conclusion there. $\square$

For example, in (38) suppose $a<0$, $U=l$ and
$$
                        q<s<p .
$$
If exterior walk positions approach $m$, the two
departures at $a,c$ have the same sign. Indeed
both are strict anchors of O §22:
$2s-a\in(c,d)$ and $2s-c\in(a,0)$. The latter
strict inequality uses $a=2U-c$. Both
$(a-s)/a$ and $(c-s)/c$ are positive. For $c>s$
use R (45). A positive departure, allowing a
nearby starting height, would therefore exclude
the exterior positions, as in the first argument
of AB2. The two departures are negative, and
the same test excludes **all** interior approaches
at $m$. In particular both complementary paths in
the proof of (38) must reach $U$ from the wedge
and at least one must leave on the other side.
The terminal graph is not initially on
$L_{-B}=0$: otherwise these two extra approaches
and the exterior departure contradict AB1 on
the hyperbola with vertex $U$,
$g(u)^2=u^2+2Bu$. Hence all the hypotheses of
(39) apply.

This proposition alone concerns degree in the box.
It does not identify the sign of each positive
link meeting a face, nor does it exclude a path
of zeros across the box.

#### Cutting a comparison with a nonzero cap

We explain a way of using (39) without having to sign
the whole component of the long pair at the split.
Here are precise sufficient conditions. The one-axis
hypothesis throughout refers to the chains **before**
this additional cut. Permute cyclically and reflect as
in (28). For the comparison to be cut suppose:

* The cap is followed by a match up to the first
  contact $U$. It follows $T$ on a positive interval
  after the split. Its maximal axial tracks at the
  indicated times are disjoint with a strict gap
  containing $U$ in its interior. Both are nontrivial
  and $U$ is their joint lower end in the sense of
  (39). Take $I=[a,0]$ with $a<0$ and $J=[c,d]$
  with $c\le 2s<d$. This allows $2s=c$, in which
  case the initial conic after the split forces
  the upper slot strictly above $c$.
* The hypotheses of (39) hold at $U$. Use the
  two indicated graph sides and the four ordered
  times. The two signs to be assigned to the cut
  are the signs at the cap collision and at the
  indicated aligned degeneration at $U$.

Use O §51 to specify the data of the cap and O §55
for the punctured conic sides. Use a finite list of
such comparisons, including their cyclic translates.
Repetitions of one comparison use just one test.

**Cut rule.** In the cyclic obstruction, take continuous
alternating signs on $\mathcal D$ with the full-gap
prescriptions. In the single-axis test one can omit the
listed comparisons of the sign at a nonzero cap with
the sign at the first axis contact. More precisely, use
the usual reductions on the links, including the
adjustments within $\mathcal D$ and the aligned
interpolations with the short-end convention of (27).
Assume the sign comparisons hold for the following:

1. The cases without any nonzero reflected cap.
2. Two cap ends with only strictly positive aligned
   widths between them.
3. The aligned degeneracies in an interpolation with
   caps, and the comparison of each cap with its first
   aligned degeneration except for the listed gaps.

Then no obstruction remains from a single axis or a
single assignment. These hypotheses can be imposed on
the original class of links. In particular we do not
assume a sign extension to positive rhombi or to
arbitrary subintervals of a cap passage.

**Uniqueness on the matched interval.** At an interior
time of the positive match from the split to $U$, the
two times determine the whole match in both directions
for as long as it continues, by uniqueness of free
visits and the correspondence of C §2. A reversal
in just one projection would repeat an arc. Toward
$U$ it therefore meets its first zero at the given
times if continued that far. Toward the split it
cannot extend beyond $m,m'$: on the unbroken side
it would continue on the incoming conic, requiring
the other side to repeat a piece of that conic.

There cannot be a seam of another cap at an interior
time. On one of the two time sides at the unbroken
slot it would use a piece of the incoming conic. Its
mirror is already used in the same incoming interval
on the way to the other visit at the split. This
would repeat an arc on the opposite matched slot.
At the given split a cap with the same unbroken slot
uses the same conic, since it has to use the same
incoming interval. Nor can the split be at $m'$
instead. The original conic has a genuine crossing
through $m'$, by O §20. Both punctured sides of a
competing conic with split there are present by O §55.
A distinct conic with axis the same line would cross
the first transversely, impossible by O §21. Indeed
at abscissa $-t\ne0$ the slope determines the axial
origin, hence the level. The identical conic would
repeat the incoming arc at $m$. These arguments use
the incoming traversal of a cap even if the original
aligned mark had width exactly the split width.
O §51 now gives the same four times at the collision,
since the upper slot has an upward interval or a
nontrivial traversal on that visit. For the latter
point, a traversal reaching $2s$ from below on this
slot and the original aligned heights strictly above
$2s$ at a late fixed stage supply the upward interval
in $K$, as in O §51.

Consequently the four terminal times with the two
specified graph sides and the ordered long positions
determine the comparison. In particular the small
products for the finite list can be taken disjoint
on the roots near their cuts. If the terminal times
coincide, their positions give the same vertical
line, and the same two graph sides give the same
match. Different time sides are separated by using
the compact inner graph bands about the cut.

**Prescribing the faces.** Fix the small positive
heights of (39) first, then very short departing
pieces. Near a cut at least one long position
is interior to its straight traversal, in a pure
vertical interval by C Theorem 5. Shrink the heights
at the outset for this purpose. Use the products in
the actual parametrizations converging to $f$. The
first-limit position and time records over late
stages have the same uniform clearance from the
lateral boundaries. The slabs of (17) can be kept
separate from these cuts. Otherwise take limits of
their contacts in the four slots. The pure interior
time cannot be a maximal axial end. Neither can it
be a reflected plateau time: one side there would
be on a nonlinear level or a diagonal line with
respect to the other diagonal of this tuple. Neither
can run along that open vertical interval. This
argument holds also for a sequence of such contacts,
since the times are in a fixed open interval on
the vertical and the directions tend to those of
the tuple. Use the vanishing diameters of the
products for (17) around their listed contacts.

Remove the open slabs $|\psi|<\nu$ in the new
products, with $\nu$ tending to zero. Prescribe
on $\psi=\nu$ the cap sign, and on $\psi=-\nu$
the sign at $U$. Use cyclic copies with the
alternating prescription. In contrast to (17),
**no jumps** between different members of one new
face are needed. Retain the side as part of the
limit record: one can multiply $\operatorname{sgn}\psi$
by a continuous cutoff equal to one near the cut
roots and zero away from a slightly larger open
neighborhood in the product. On exterior roots
this is continuous. In the limit only a zero of
$\psi$ in the product has a choice of the two labels.
All gaps, times and positions are retained.

Apply the proof of the slab rule, quotienting
only on the old faces. The new faces have prescribed
signs as in N §1. Opposite prescriptions are disjoint
in the enlarged compact data, and all the new faces
are bounded away from degeneration. If signs exist
on the exterior roots, fill each new slab by its
constant sign or the corresponding multiple of
$\psi/\nu$, according as its prescriptions agree or
differ. Its contribution is zero by (39). In the
opposite case a limit of chains must join two
opposite prescriptions. On forgetting the labels
it is one of the original links. An old jump has
vanishing oscillation also in the new coordinates,
by separation of the cuts. A constant plane tuple
in the limit cannot move in the added coordinates,
since the fibers at fixed positions are totally
disconnected.


**The cut cannot lie on a moving principal part.**
Take any limiting cut tuple, including a possible
extra vertical hit in a departing prefix in (39).
We claim no limit of single assignments with
nonconstant plane data can contain it. By N §2
at least three supports stabilize, and they
determine the entire assignment. A slot on a pure
inner vertical at the tuple must be assigned to
that line. Indeed a motion in the limiting slot
does so by its time interval. If motion in that
slot shrinks but is nonconstant at a late stage,
its connected projection lies on the pure line,
with the same conclusion. A slot constant even
at those stages must be gated there, by the finite
gate cover and the three moving slots on any
nonconstant one-gate principal piece. More
explicitly, with two slots fixed the remaining
positions have only finitely many choices on the
stabilized principal supports. Thus a second
gate in another slot at every member would make
the family constant. Exclude gates on the pure
interval at intersections with other possible
supports, as usual. There are countably many,
since the three moving supports determine the
last one as in §1.

Parallel lines are impossible, since the long
positions are on the same vertical at the tuple.
Thus the other long slot would have to be assigned
a horizontal through its position. This excludes
two pure inner long times. If the lower slot is
instead in its departure or at its end, the
reflected positions have to run on a level of
$J_{-B+z}$. But $u=u_-$ and
$$
             (G(u)-u^2)' + 2(-B+z)<0
$$
there by the choice in (39) and the shortness of
the prefix. Neither of the graph time intervals
can move on that level, even to one side. The
upper case uses $u=u_+$ and
$(G(u)-u^2)' + 2(B+h)>0$. This proves the claim.

In a network it follows that a limiting cut tuple
of a nonconstant link is a limiting exact mark.
Indeed use the last observation of N §3. A
constant bridge to a mark preserves all the data,
including the side. Moreover no nonconstant
interpolation of N §3 or O §3, including the
added terminal intervals, can contain a cut
tuple: these run in the very same stabilized
principal supports of their bridge. The preceding
proof applies to any such interpolated point,
since each time remains in its individual
projection on those supports.

It follows that the marked interpolation can
be made **with the sides retained**. For precision,
take the closure of the marks and all the paths
used for bridges with the side read by continuity
away from the cut. A nonconstant bridge has ends
off the cut. A constant one has just one lifted
point. This compact set satisfies the bridge
condition of N §1 in the enlarged data. Its
component containing the marks gives the assertion.
In particular two sides of the same cut root
are not identified in forming the closure. The
short-end observation following (27) is unchanged,
since all new products are bounded away from zero
area on the cuts. Any endpoint extension used for
a comparison lifts as well.

**Reading the signs.** Use a link meeting a new
face, or one whose interpolation is to run from
a listed cap to its first zero. For a face the
limiting direction is fixed by the positive tuple.
There are just two possible axes in a single-axis
network, the two diagonal lines of that tuple.
The following localization is useful in both cases.

On the vertical through the two long positions
in (39), every interval in the indicated long
time slot starting at a cut root is confined to
its designated maximal traversal or to the short
departing prefix. Indeed the prefix ends off the
line, and if an interval inside it continued onto
the traversal this would contradict maximality.
In the latter case its heights relative to the
corresponding end have arbitrarily small absolute
value, say less than $\delta/4$. Thus the long
slots cannot meet. When they remain on this
vertical and the short slots stay on their local
graphs, the sum $z+h=2u$ keeps both long times
inside their product windows for $0\le u\le 2\epsilon$. In fact neither relative height is
less than $-\delta/4$, and each is less than
$5\epsilon$. Whenever $u$ is in the cut band,
at least one time is interior on its pure vertical.

If the mirror line is horizontal, the two graph
slots, then supported, have constant times on the
whole aligned continuum, since each such time is
isolated on its horizontal level. Its remaining
two slots vary on the vertical. At this fixed $u$
they can reach neither a degeneration nor any
nonconstant attached terminal interval at a mark.
For the latter, the two vertical positions, now
reflected, would have to be on the equal conic
level of the attachment. A moving one at a pure
time cannot run on such a level. More explicitly,
a nonconstant bridge or terminal piece through
a mark of this length interval would have its
pure vertical slot on a vertical support by the
principal argument above. In a network on the
horizontal that slot is reflected, so its assigned
support is a nonlinear conic or a diagonal, both
impossible. Thus the comparison here is just on
a length interval. It cannot go around $\psi=0$.
This also covers a lone length interval of G.

Otherwise the mirror line is vertical. The
two supported slots stay separated on their
traversals or prefixes. Use the matched reflected
time projections on $f$, with the order of the
right one oriented from $U$ toward the split.
In the graph portion $0<u\le 2\epsilon$ the
matching is exactly the one in (39), by equality
of reflected positions and uniqueness of the local
ordinate on each graph. This also holds if the
match has reduced to one point. The lifted side
is positive on the part $u\ge 2\epsilon$ at the
outer graph boundary, and negative for all
sufficiently small $u>0$. It separates the two
parts in the lifted aligned continuum. Formally
use the side of $\psi$ on this closed graph
band, using the label at equality, and continue
it by the appropriate constant in either time
direction outside the band. The localization
prevents exit by a long time boundary, and a
time projection lies on a proper interval with
the matched order. Thus this gives a continuous
two-valued function on that continuum.

An interpolation spanning the whole listed
comparison is consequently impossible. In this
application the localization also follows directly
from the two given end times and their maximal
traversals. If the continuum meets a face on the
positive side, it cannot reach the zero at $U$.
Its only possible degeneration via a cap is
exactly the specified one by uniqueness on the
matched interval. If a long time is confined to
a spurious prefix, it cannot even reach the
seam along the full interval. The lower height
must reach zero and the upper height must exceed
$2s$ at a fixed point just beyond the split, since
the conic rises there and the lower height is at
most zero. A second cut in this positive match
must be the same test: the graph sides determine
the whole continuation to the first zero and
the split as proved above, and any second terminal
prescription on that match has the same long
times by the joint lower end condition. For this
last assertion one may take the prefixes after
separating the finite list of different long
end visits. A spurious time confined to such a
prefix cannot reach a different listed end.

On the negative side the first zero, if reached,
has the specified graph visits and long times
arbitrarily close to the given ones, by the same
height sum at $u=0$. Its sign is therefore the
one prescribed on this face by continuity on
$\mathcal D$, taking the prefixes short enough.
Any continuation beyond that zero compares
through it. Until that zero there is no different
seam and no different cut on this match. Apply
the argument separately at each incident face.
Between zeros and at uncut ends use 1–3. If no
new face is met, the sole exception in 3 has
already been excluded by separation on the full
listed gap. This proves the cut rule. $\square$

### A repeated contact at the vertex of the cap

Here we exclude $U=r$ without monotonicity hypotheses
or length bounds on the supported intervals. The
argument is local.

**Proposition.** Suppose a nonlinear rectangular
hyperbola has a genuine crossing through its vertex
and $f$ also traverses the conic through the vertex.
Two other visits of $f$ cannot give a pair of
departures on opposite open sides of its normal
line, matched by reflection in that line.

Translate the vertex to zero and write
$$
             T(x)=(x,F(x)),\qquad F(x)=\sqrt{r^2+x^2}-r .
$$
By O §21 all sufficiently near positions of $K$
are on or below this graph. Neither additional
departure can hit the graph again in a short
punctured interval. A hit at another abscissa
would supply the intervening conic arc by that
same section, repeating an arc on the walk.
Write the departures as
$$
                   (\pm x,F(x)-D),\qquad x,D>0 .
$$
Neither $x$ nor the depth $D$ need be monotone.

#### Two translations to the genuine graph

Take a pin $X=(x,F(x)-D)$ with $D>0$ and a
variable position $Y=(v,F(v)-H)$ along an interval
of $f$, with $d=x-v>0$. Use the common translation
to $T(x+w),T(v+w)$ of length $|X-Y|$. The two
equations after horizontal elimination are
$$
 \begin{split}
   w^2+(D+F(x+w)-F(x))^2
      &=d^2+(F(x)-F(v)-D+H)^2,\\
   R&=D-H+F(x+w)-F(x)-F(v+w)+F(v)=0 .
 \end{split}                                                  \tag{40}
$$
For $D/d,H/d$ small and in a small neighborhood,
each sign gives a unique simple solution of the
first equation in $d/2<|w|<2d$, continuously
depending on the data. At the two ends the
leading terms give strict signs and the
derivative has sign $w$. Moreover
$$
      |R-D+H|\le C d^2,\qquad
      \operatorname{sgn}(R-D+H)=\operatorname{sgn}w ,
$$
by strict convexity and bounded second derivative.

On a compact interval as above with $H>0$
except possibly at the initial end $Y=0$, $R$
cannot have opposite strict signs at the two
ends, using either choice of $w$. Indeed these
signs give odd degree in the other three slots
after the two simple eliminations. The genuine
graph goes through the vertex, so a conic contact
at zero inside the calculation is allowed.
As in O §21, trim the genuine arcs with slack
about the compact ranges and use the indicated
branch of the length equation by excision.
Every root is positive: the initial end is clear
and the two off-graph points cannot coincide
with the two on-graph points. Take a short
genuine pin passage with distinct ends near $X$,
retaining all margins. In a connected first-limit
family spanning the pin only $Y$ could gate.
A principal motion cannot move the opposite of
$X$ on $T$ with $X$ off it. A mirror with the
gate fixed cannot move two adjacent conic slots:
its other supported position would be on a line
as well as the conic, and with the supported pair
fixed the remaining conic position would again
be on a line. These are the one-gate alternatives
of G as in O §21.

#### A tangential sequence forces the reflected graph

Suppose along a sequence on the right arm approaching
zero that $D=o(x)$. We claim that then, on both
entire sufficiently short arms,
$$
                            D=2F(x).                         \tag{41}
$$
First $D\le Mx^2$ there for a fixed sufficiently
large $M>C$. To see this fix a pin of the sequence
and start $Y$ at zero on the left arm. Write $v=-u$.
If $H$ first reaches $D+M(x+u)^2$, use the positive
shift in (40) up to that first hit. Indeed $d\ge x$,
so both ratios are small up to the hit, and $R$
goes from positive to negative. Thus there is no
hit, and passing the pins to zero proves the bound
for every point of the left arm. Use symmetry.

Next take any sufficiently small right pin and run
on the left from zero to its reflected position.
Now the negative shift in (40) is available
throughout since $d=x+u$. At the final point
$R<0$. Its initial sign is exactly the sign of
$D-2F(x)$. In fact $D=2F(x)$ gives $w=-x$ and
$R=0$ there by evenness. With $x$ fixed the
derivative of this initial residual in $D$ is
$1+O(x^2)$ on $0\le D\le Mx^2$, since the
first equation gives $\partial_D w=O(x)$.
This proves $D\le2F(x)$ everywhere.

For a **strict** pin $D<2F(x)$, use $Y$ on the
same arm from zero to the first hit of abscissa
$(1-\alpha)x$, $0<\alpha<1/2$. Throughout this
part $0\le v\le(1-\alpha)x$. Provided both
depths divided by $\alpha x$ stay small, at that
hit one has
$$
                       D\le H+C\alpha^2 x^2 .                \tag{42}
$$
Indeed take the negative shift, starting with
negative $R$. A violation of (42) gives a positive
terminal residual.

Fix $\alpha$ small. For all sufficiently small $x$
the ratios are small by the quadratic bound. Thus
at every strict pin
$$
                 D\le2F((1-\alpha)x)+C\alpha^2x^2
                          \le 2F(x)-c_\alpha x^2
$$
with $c_\alpha>0$ by the expansion of $F$. The
strict and equality cases are separated. On a
short connected punctured arm either (41) holds
identically or the whole arm is strict.

In the latter case let $N>0$ be the supremum of
$D/x^2$ there, shortening the entire time interval
as needed. We have $N\le M$. Choose $\alpha=\eta N$
with $\eta>0$ fixed so small that $\eta M<1/2$
and $C\eta<1$. Both ratios in every test in
(42) are at most $x/\eta$, uniformly small by
the initial choice of neighborhood. The first
hit can always be taken on the way to the pin.
Dividing by $x^2$ and taking the supremum gives
$$
          N\le N(1-\alpha)^2+C\alpha^2<N ,
$$
a contradiction. This proves (41). The same
strict-pin argument alone rules out a horizontal
ray of $f$ at zero, since on it $D=F(x)$.


#### No third graph between or outside the two

Assume (41). Then both punctured sides of the
graph $-F$ are actual intervals of $f$, by
reflection and no pauses or repeated arcs.
We show that every nearby walk position of
nonzero ordinate belongs to one of the two
conics.

Reflect either coordinate if needed to write a
contrary position as $X=(x,y)$ with $x\ge0$, $y>0$,
$y\ne F(x)$. Use the opposite slot $A=(q,-F(q))$
and the other pair
$$
             B=(v+t,F(v+t)),\qquad C=(v-t,-F(v-t)),
                 \qquad v=(x+q)/2 .
$$
Choose negative $q$ in
$[-C_1\sqrt y,-c_1\sqrt y]$ with the constants
fixed large and small so $F(q)$ at the two ends
is respectively greater than $2y$ and less than
$y/2$. The equations are
$$
 \begin{split}
  2t(x-q)+(y+F(q))(F(v+t)+F(v-t))&=0,\\
                    y-F(q)&=F(v+t)-F(v-t).
 \end{split}                                                  \tag{43}
$$
Writing $d=x+\sqrt y$, the first has a unique
simple small solution $|t|\le C_2 y v^2/d$,
since $x-q$ is comparable to $d$ and the remaining
derivative is $O(yd)$ for $|t|\le d$. Use a fixed
sufficiently large multiple of $yd$ as bracket.
The right side of the second is $O(yd^2)$, giving
opposite strict signs at the two ends. At a root
$v\ne0$, since $v=0$ would give $t=0$ and $y=F(x)$.
Thus all three conic contacts are off zero, $B,C$
differ and the rhombus is positive.

This is the three-slot test of
Conic traversal §2[†](#ref-conic-traversal). In
detail, keep a compact neighborhood of the root
set with all these strict margins and odd degree
by (43), excising to one sign of $v$ with odd
degree. Thus each conic slot runs on one actual
interval. For pins on a short time interval near
$X$ the same degree forces a connected second
limit spanning the pin. If $A$ moves, the other
pair would have to lie on a line with varying
sum by §1 of that test, impossible on two conics.
With $A$ fixed, both $B,C$ must move by midpoint
and the circle condition for two fixed adjacent
positions. The same test gives one line through
$A$ reflecting one conic onto the other. That
line must be the horizontal through zero by the
centers, impossible at $q\ne0$. This proves the
assertion without any crossing hypothesis at
zero for $-F$.

On the unused side of either extra visit take a
short time component off zero starting at zero.
In this neighborhood it must lie on a single
punctured side of either conic or of the
horizontal. The former would repeat an interval
and the latter was excluded by (42). Thus the
tangential case is impossible.


#### The two arms in a transverse sector

In the remaining case write the exterior ordinate
as positive. The arms $(\pm x,h)$ have $h>0$
and $0<x/h\le M_1$ for a fixed $M_1$. Denote the
lower limit of $x/h$ by $\gamma$. If $\gamma>0$,
O §35 gives $x/h\to1/\sqrt3$ by the separated
slope ranges. This is impossible with a genuine
crossing through zero. Indeed pin the right point
and translate it and a variable left point to
the conic together, as in (50) there. On scaling
by the pin height the model left height is one
and the two horizontal shifts are
$\pm\sqrt{4/3-1}$. Each test is simple by the
height and length equations, with strict end
margins on a left height crossing. Both target
contacts can be used including zero. The same
two genuine adjacent conic slots as in (40)
exclude the resulting odd degree.

For $\gamma=0$ use the inner-position test of O §35
with the following choices, allowing the visit
to the conic vertex. Write
$$
   X=(x,h),\qquad A=(u,s),\qquad B=(v,t),
       \qquad Y=(q,-F(q)).
$$
Pin $X$ on the right, take $A$ on the left
up to a fixed small outer position $(u_*,\tau)$
with $|u_*|/\tau$ as small as desired. Use the
right arm again for $B$ up to its first height
three times the maximum height of this $A$
prefix. This is a small window by taking the
outer position sufficiently early. Take
$h\ll\tau$ with $x/h<1/2$. After $q=x+u-v$,
use
$$
  K_1=t-s-h-F(q),\qquad
  K_2=|B-X|^2-|B-A|^2 .
$$
The first has opposite signs at the $B$ ends
since $|q|\le M_1(h+s+t)$. On its zeros one
has $t=h+s+O((h+s)^2)$ by the same bound.
At $A=0$ this gives
$$
            K_2/h^2=(x/h)^2-2(x/h)(v/t)-1+o(1)<0.
$$
At the outer $A$ end put $a=u_*/\tau,\ b=v/t$.
Then
$$
                K_2/\tau^2=1+2ab-a^2+o(1)>0
$$
by the choice of $a$, uniformly for $0\le b\le M_1$.
This gives odd degree. Neither $A$ nor $B$ is
zero at any root, $X,A$ are on different sides
and $B,Y$ have different heights. There is no
need to exclude $Y=0$ here.

As in O §§26,35 a short pin interval lies on a
single line of $XA$. Indeed the genuine $Y$
and its opposite off the conic exclude all
principal motion. At a late fixed stage the
diagonal direction is therefore fixed. A gate
at $X$ or $A$ specifies the line. A gate at
$B$ gives finitely many choices for $Y$ by
intersecting a line with the conic, thus also
for the bisector of $BY$. This gives the line
assertion by connectedness and passage to the
limit. This line misses zero since $X,A$ have
opposite abscissa signs and positive heights.

Thus each sufficiently early open time component
of $x/h<1/2$ lies on one line missing zero.
The ratio is strictly monotone there by no
repetition. Such a component cannot start at
the vertex or have both ends at ratio $1/2$.
This contradicts $\gamma=0$ and proves the
proposition. $\square$

In a nonzero cap the vertex has its genuine
crossing and the actual through traversal
by O §§3,20. If the first axis contact after
the split were this vertex again, the two
terminal visits would be distinct by cyclic
order and positive supported length. Neither
could be the through visit since the other
terminal arm would repeat part of the incoming
conic by reflection. The proposition applies
to the two final intervals in reverse. Hence
**the first axis contact is different from
the conic vertex**, also for an immediate
departure or a stationary supported slot.

### The turn when a seam point is the lower end

Extend the application of the cut rule to
$$
      I=[a,0],\quad J=[2s,d],\quad a<0,\quad
      U=l<r,\qquad q=s<p,                                  \tag{44}
$$
still with the continuation past the split and
the two orders. Suppose exterior walk positions
approach $m$. The strict anchor $a$ and AB2
exclude all interior approaches at $m$ and
force negative off-axis displacements on the
departure at $a$. We claim that the departure
at $c=2s$ cannot have positive displacements
arbitrarily early either.

Use the two strict exterior time sides at $m$,
available by AB5 since the two conic halves
already use their specified sides. There are
at least four sides in all, counting endpoints
of complementary intervals of the visit set.
On either one take pins $X=(x,y)$ on $f$ from
$m$ with $H>0$ thereafter. The opposite
$V=(-v,L(v))$ near $m'$ is genuine. Use

* $D=(u,z)$ going from $(0,-\rho)$ up to zero,
  then along the horizontal to $(\rho,0)$,
* $P=(w,h)$ from $(0,h_*)$ along an arbitrarily
  short departure portion with $w>0$ after the
  start, ending at a fixed strictly positive
  displacement.

In the second choice take the last zero before
a positive position as close to the visit over
$c$ as necessary. Have $h_*\le c$ by S on the
upper interval. Fix $\rho$ small first, then
take the second window as close to $(0,c)$ as
needed, then shorten the pin window. These are
independent actual walk intervals.

Use O (46). Since $zu=0$, the equations reduce to
$$
 \begin{split}
       v&=x-u-w,\\
       0&=z+h-y-L(v),\\
       0&=h w-(h-z)H(X)/(2(x+v)).
 \end{split}                                                  \tag{45}
$$
The first elimination has slack. In the second
equation the residual has opposite strict signs
on the two $D$ ends, since at $X=m$, $P=(0,c)$
the values are $-\rho$ and $s-L(t-\rho)>0$.
The third has opposite strict signs at the two
$P$ ends at every strict pin. Thus there is odd
degree. Both diagonals stay bounded away from
zero. At the starting pin $m$ the only root has
$w=0,\ h=h_*,\ z=0$ and
$$
                  u=u_*=t-L^{-1}(h_*-s)
$$
on the positive half of the conic. Indeed the
vertical choice requires $z=c-h_*\ge0$.


On any compact inner pin interval N §§1–2 force
a spanning link with the line of $DP$ constant.
Indeed $V$ is genuine on the conic with opposite
off it, so G gives no principal motion and a fixed
direction. Gates at $D,P$ then specify finitely
many lines. A gate at $X$ specifies $V$ up to
finite choices and therefore the same for the
bisector. This is the fixed-line argument of
O §26. Letting the inner end of the pin interval
tend to zero fixes the limiting line as the one
through $(u_*,0),(0,h_*)$ by the starting root.

Thus each of the two strict pin arms is on the
reflection of the genuine conic in this **same**
line. If $h_*=c$ it is the original conic, already
impossible. Otherwise write $v_*=t-u_*>0$ and
$t=r\sinh A,\ v_*=r\sinh B$, so $0<B<A$. The
tilt from the vertical is
$$
       \arctan(u_*/h_*)=
                  \arctan\tanh((A-B)/2).
$$
The reflected tangent at $m$ makes angle
$2\arctan\tanh((A-B)/2)+\arctan\tanh B$
from the horizontal, strictly greater than
$\arctan\tanh A$ by strict concavity of
$\arctan\tanh x$ for $x>0$. Thus the reflected
conic is transverse there. Both strict exterior
arms would have to use the same half, repeating
an arc. This proves the claim.

In (44) maximality at $c$ therefore supplies
negative displacements arbitrarily early.
The rest of the check for (39), including AB1
if a terminal plateau is proposed, is the same
as for $q<s<p$. In particular the case $q=s<p$
does not require that the upper position of the
seam be interior to a traversal.

### A stationary upper position and a section inside the cap

There is a different degree-zero section for a
stationary upper visit. It is **away** from the
mirror direction. This allows the upper visit to
range over a totally disconnected compact set of
times.

In physical coordinates suppose $I=[a,0]$ with
$a<0$ and $2s$ the fixed upper position throughout
the alignment. Assume the specified upper visit
lies on no nontrivial vertical traversal. In
particular the upper slot is stationary on the
attached piece too, since that slot projects onto
the vertical there. Suppose there are at least
two strict exterior sides from $m$ on the walk.
These are available, for example, when there is
no approach from the interior by AB5. No orders
of the quadratics at the ordinary end are needed.

The assertion about signs is as in the cut rule
after (39). Under these conditions the comparison
from this cap to the first ordinary end can be
omitted. As in O §§51–54, for finitely many
choices of conic and split we can use this rule
on a compact collection of upper visits, with a
continuous choice of the signs at the two ends.
For a varying upper visit use the same naming
of the four slots.

**The sign of the departures.** At every specified
upper visit $P_*=(0,2s)$ on **either** time side
there are negative displacements arbitrarily
early. In fact (45) applies to any departure
with positive displacement. There the extra
possibility $h_*>2s$ only gives the starting
root $u=0,\ z=2s-h_*<0$. The line is then
vertical, giving the same contradiction as for
$h_*=2s$. Thus there is no sufficiently early
positive displacement, and a time side cannot
stay vertical by hypothesis.

The varying lower position gives $Y\le s$ on
the match. In particular the departure from the
conic is immediate and the original alignment
has width $t$. The upper position at the first
ordinary end is still $P_*$ and the lower
height is $2U-2s$. This specifies the lower
time by the tooth from $D_*=(2t,0)$ back to
zero and the vertical from zero. These
observations agree with O §51.

**The section.** In the attached principal piece
the slot $C$ traverses the conic from $m$ to
$m'$ through its vertex. At every such position
$T(u)$ its opposite $B$ is the positive conic
point $T(v)$ with
$$
                       L(v)+L(u)=2s .
$$
Indeed the branch of the hyperbola is fixed and
$v$ cannot vanish. Use the individual projections
on this assignment, with the inverses of §1.
Thus $f$ on the $B$ interval traverses the conic
at least from $t$ up to $L^{-1}(2s-r)>t$.

Choose $0<\xi<t$ and
$\beta=L^{-1}(2s-L(\xi))>t$. Then
$\xi+\beta<2t$ by strict concavity of $L^{-1}$.
At the section
$$
          C=T(\xi),\qquad B=T(\beta),\qquad
          D=(\xi+\beta,0),\qquad P=P_*                       \tag{46}
$$
the first three slots are interior to actual
conic and horizontal passages. Use short time
windows inside these passages with $v>t>u>0$,
and a short time window at $P$ ending on both
sides at strictly negative abscissas. If
$P=(w,h)$ and $D=(d,0)$, the equations on $f$
with the fourth scalar $\psi=u-\xi$ are
$$
  d=v+u-w,\qquad h=L(v)+L(u),\qquad
                   2w(v-u)=0,\qquad u=\xi .                 \tag{47}
$$
The third is perpendicularity after midpoint.

Take the $P$ window last. The degree of this
system is zero, with all lateral boundaries
clear. For example deform just $w$ to a small
negative constant. Every root throughout has
$w=0$, the first three time coordinates in
their interiors by (47), and the two $P$ ends
excluded. At the end there are no roots.
This works unchanged on all sufficiently
close approximations, using the original
midpoint, perpendicularity and abscissa
equations. Positivity has a uniform margin.

For a compact family of the specified times
choose a finite disjoint collection of such
$P$ intervals containing them in their
interiors, as small as desired. Indeed intervals
with the required end signs form a neighborhood
basis there. One may first partition the times
into finitely many clopen parts in disjoint small
windows and bracket each part. Use constant
prescribed signs in each, separately for the
two faces and using the corresponding signs of
the nearby degeneracies. The source sign is for
$\psi>0$, the ordinary sign for $\psi<0$.
For a fixed incoming conic and split the $B,C,D$
windows are common by absence of repeated arcs.
Distinct choices of the incoming data can be
kept separate: a common short $C$ window inside
the incoming arc determines the conic, and the
through vertex, side of the split and O §51 then
specify the rest. Choose $\xi$ separately on
the two possible sides to avoid even a coincidence
of the unordered pairs in (46).


**Passage through an attachment.** Retain the side
labels and use prescribed faces exactly as after
(39). We may take the three inner positions in
(46) pure, by the free arc property and
$-1<d\beta/d\xi<0$. The products stay separate
from (17): neither of the two upper conic times
can be a maximal straight end, and if the other
pair were supported, the interior horizontal
time could not be an end in the required oblique
direction. This also excludes accumulation from
those tests. The products for (39) may be taken
nearer to degeneration than all the finitely
many products here.

Any limit of single assignments moving in
plane tuples and containing a section root
is precisely the mixed assignment of this cap.
Indeed at least three slots move, so one of
$B,C$ moves on the indicated conic near its
section time. It fixes the opposite support.
The nonzero horizontal position at $D$ fixes
the complementary zero level, with its two
lines allocated by the positions. This argument
works also at any extra vertical hit within
the small $P$ window. The two conic projections
on this assignment are on the positive branch.
Its **only** possible alignment with a network
is on the vertical at $D=0$, since $P$ has
positive height by midpoint throughout.

A limiting mark of a moving single-axis link
cannot itself be a section root. To see this,
on a small full time neighborhood the first
three equations in (47) still hold. At a fixed
direction on a fixed axis the plane tuple is
isolated there. If the axis carries $D,P$,
their lines intersect the prescribed oblique
axis just once, and the direction and midpoint
give finitely many conic choices. If it carries
$B,C$, it meets their conic in finitely many
points and this fixes $D,P$ too. The fiber above
fixed positions is totally disconnected. Hence
the aligned continuum through such a mark
would be a singleton by boundary bumping. A
nonconstant part off the marks would then have
to attach at that same tuple by N §3, contrary
to the assignment just proved. This also rules
out a nonconstant inserted aligned interval
through a section root. Thus the marked
interpolation is available without crossing
any of these sections.

On a single assignment through a section root,
the time of $P$ stays in its chosen interval:
it stays on the vertical and cannot pass an
off-axis end time. The time of $C$ runs
injectively on the conic through $T(\xi)$.
Every time it has that abscissa the entire
tuple is in the section product, since $h$
is uniformly close to $2s$, and the $B,D$
coordinates follow by (47) with their injective
time intervals. Here the positive choice for
$v$ persists since $L(v)>r$ whenever
$u=\xi$, and the $B$ interval cannot pass
inward through $T(t)$. Indeed such a passage
would repeat the incoming conic arc on the
other visit. Thus the lifted sign of $u-\xi$
on the entire connected part is constant.
At equality use the retained label.


At a degeneration of this part the two conic
positions agree precisely at $m$, with their
given times. Indeed the $C$ traversal cannot
continue beyond that point onto the $B$ arc
either. The $D$ time is specified by the
horizontal and the $P$ time is at $P_*$ in
the chosen interval. Its sign is the prescribed
positive-side value by continuity. At a
network attachment one has $u=-v$. The $C$
interval cannot continue in this direction
beyond $m'$ since the departure there is
immediate, whereas $v\ge t$. Hence $u=-t$
and the attachment is exactly the seam, on
the negative side, with the prescribed times
except possibly for the choice of the $P$ time
in its small window.

This proves the comparison on single assignments.
For network links use the same assignment
argument on the bridges from a new face to
the marks. Only the negative side can reach a
mark. Conversely any bridge from the specified
degeneration to alignment would have to cross
the section. On such a bridge the $P$ time
is stationary by the singleton hypothesis,
so at $u=\xi$ it uses (46) itself. This
crossing is impossible on the lifted records.

Finally, at an attachment from the negative
face, the $B,C$ times at the mark can move on
the alignment only along the given match to
the first zero: in the other direction the
unbroken $C$ interval would immediately force
repetition of an arc on $B$. There is no
different seam before that zero by the
uniqueness argument after (39). This argument
uses the genuine through trace at $m'$ and
the two punctured sides at a competing split,
also when the departure is immediate. A
second section of type (46) on this same
positive match has the same seam. The upper
time stays inside its window on a vertical
through the attachment. Hence at the first
zero both long times are as close as desired
to the specified ones, the lower by the
ordinate sum and the unique inverse along
the lower traversal. The long positions stay
strictly separated since the lower traversal
has heights at most zero. Thus the prescription
agrees with the sign there by continuity.

For several upper times all uses of continuity
here are uniform by compactness, the fixed
other three times and distinctness of the
four times at each end. It suffices to choose
the windows in neighborhoods where these
two sign tests hold also for nearby records
of the indicated types. This proves the rule
by the same exterior sign argument as for
(39). In particular the section does not need
a locally unique upper time over $P_*$. $\square$

#### A downward interval at the stationary visit

In the same setting allow a downward vertical
traversal on $f$ at $P_*$ but no upward interval
in $K$. Keep $I=[a,0]$ and assume as above the
two strict exterior sides at $m$. By O §51 the
upper projection is stationary on both the
alignment and the mixed piece. Thus $Y\le s$
on the match, and we have the same actual
$B$ interval on $T$ above $t$. There is at
most one upper time with a downward traversal
by S. Here are the changes which allow this
time in the compact family for (46).

Use just one section near this time. Take
$\xi<t$ sufficiently close to $t$. The slot
$P$ now goes down the vertical a little past
the ordinate $s+L(\xi)$ on one side. On the
other take a short interval with $w\le0$ and
terminal $w<0$, by (45). The whole interval
can be made as short as desired. For $B$ take
its conic traversal from a little past $\beta$
down to $m$ and then a short way out onto
$Q$, with $H(B)\ge0$ by O §21 on the left,
ending with strict inequality. Every zero of
$H$ in this last part is at $m$ by O §21,
nonrepetition and immediate departure. Make
this short part so small that the abscissa
$v$ is still greater than $\xi$. Use the same
windows at $C,D$, enlarging the latter to
contain the whole compact inner interval
$$
                 [t+\xi,\beta+\xi]\subset(0,2t).
$$
One may take it pure since the interval
approaches $2t$ from below. As before take
the off-axis prefix at $P$ last. More precisely
choose $\eta>0$ with $\xi+\beta+\eta<2t$,
keeping the enlarged interval to this abscissa
pure and cutting the conic strictly past
$\beta+\eta$. Require $h<L(\xi)+L(\beta+\eta)$
on the prefix. Thus any extra hit with $w=0$
and $h>2s$ can use a width above $\beta$, but
still strictly inside both enlarged windows.

At midpoint the last plane equation now reads
$$
                      2w(v-u)=H(B).
$$
Thus every root still has $w=0$, $B\in T$.
All faces are clear including the new vertical
end of $P$, since $h\ge s+L(\xi)$ at the section.
The homotopy to negative $w$ still works. The
limit section roots now allow $t\le v\le\beta$
and the extra hits of $w=0$ on the short
departure. The arguments excluding (17) use
the pure $D$ time and the pure $C$ time, so
are unchanged. On a time neighborhood of each
section root the same sign computation puts
all roots on the four assigned supports, in
particular $B$ on $T$. Thus the mark isolation
argument is unchanged. In the single-assignment
argument one may also use the pure conic slot
$C$ even if it stays fixed, by the same generic
intersection exclusion as for a pure vertical
in (39). The full projection of $P$ on this
assignment cannot leave below the chosen
vertical end at the section itself. For a
time interval extending past that end along
the vertical, (47) brings it back inside the
window at every return to $u=\xi$ by
injectivity on the traversal.


A $B$ time in the extra part at another hit
of $m$ cannot move on this conic in such an
assignment. Any nonconstant interval would
repeat a piece of one of the two specified
conic halves. Thus $v=t$ there. A degeneration
on the positive side has the same sign as the
one in (46), shrinking the time window by
continuity. On the negative side, at an
attachment from this extra time no nontrivial
aligned match can start. On the $C$ side going
back into the conic would repeat its other half,
and in the direction of the ordinary end it
would repeat an initial interval of $Q$. A new
nonzero cap using this same mark with the
changed time is impossible by O §51, or the
uniqueness of the two punctured halves at the
split used for (39). For clarity, in the case
of a stationary aligned tuple here, a cap
attached to that tuple in its original width
can have a shorter split width only by using
a nontrivial reflected initial extension. Such
a match was just excluded.

At a true attachment $P$ has height $2s$
and the time is still in the chosen window.
Allow now a change of its height on the aligned
piece to the first zero. If it uses a different
nearby time over $2s$, no vertical motion is
possible by S and absence of an upward interval
in $K$. At the indicated time the upper
height can only decrease, and then the lower
height at the zero is at least $2U-2s$. The
lower time is still on the same traversal
from zero, which reaches $2U-2s$ by the
original comparison. Interpolate to that height
while restoring the upper position to $2s$.
This stays in $\mathcal D$ since the two
verticals are strictly separated about $U$,
and the two designated times at $U$ do not
change. Hence the same ordinary sign applies.

Take all the windows for this exceptional time
first, sufficiently short for continuity as
above. Other specified upper times inside its
window with no traversal still have the section
at $v=\beta$ on their attached piece. Bracket
the rest of the compact family outside this
neighborhood as before, using the same $\xi$
and disjoint $P$ intervals. This proves the
extension.

#### An upper traversal ending at the seam

The preceding construction has the following useful
extension. Assume
$$
    I=[a,0],\qquad a<0,\qquad J=[c,2s],\qquad c<2s.            \tag{48}
$$
Here and below the intervals are maximal on the walk
at the specified times. Assume no strict interior
walk positions approach $m$. We may again omit
the comparison. Neither the presence of a vertical
in $K$ above $2s$ nor motion of the upper slot
**along** the attachment is an obstruction.

Indeed $Y\le s$ on the match, so departure is
immediate. AB5 gives the two exterior sides at
$m$ required in (45). In detail there are at
least four initial sides counting the components
off the visit set. A side reaching a punctured
conic contact contains the intervening arc, and
there are at most two choices of side with such
contacts arbitrarily early, by nonrepetition.
Choose the other two, which are strictly exterior
up to their next hit of $m$ in a small neighborhood.
So again we can use the negative off-axis departure
and the downward interval at $P_*$.

We spell out the changes in the previous proof.
At $u=\xi$ use **all** the allowed $v$ with
$t\le v\le\beta$ over the traversal, with
the same extra margin $\eta$ on the off-axis
prefix as in the downward version.
The $B$ visit might now have no conic traversal
on the walk at all. If it has an initial interval
on the conic take $\xi$ sufficiently close to $t$
that this interval goes strictly past $\beta$.
Otherwise on the side away from $Q$ take an end
with $H>0$ arbitrarily near the visit. Take such
an end on $Q$ in either case. Both of the short
windows off the initial conic can be taken with
$v>\xi$. Throughout the $B$ window one has
$$
       H\ge0,\qquad H=0\ \Longrightarrow\ v\ge t .
$$
Indeed reaching $v<t$ on the conic would repeat
the incoming arc by AB5. In the wide part with
$v>\beta$ along the conic, as before take the
departure window at $P$ short enough for strict
clearance at the far end. Hence the same identity
$2w(v-u)=H(B)$, the same clearance, deformation,
mark isolation and disjointness checks apply.
The degree is zero.

For a single assignment containing a section
root, the $B$ interval can neither pass through
a cut end with $H>0$ nor pass below $t$ on the
conic. In the case with a cut on the conic it
can extend past that cut, but then injectivity
on that support brings it back inside the window
at every return to $u=\xi$. Indeed, the projection
at $P$ stays on the same vertical interval up to
the possible extra hits on its short departure,
in the sense that it cannot pass through the
strictly off-axis end. Its upper bound there
can be made arbitrarily close to $2s$. At the
section its lower bound is $s+L(\xi)$ by $v\ge t$.
As before this puts it back in the $P$ window,
and similarly for $D$. The $C$ interval cannot
pass outside $[-t,t]$ in signed width. At $-t$
this is immediate departure. At $t$ use W §4
with the other visit's conic interval in (28)
as in O §51, even if that interval is given
only in the fixed-stage windows.

Consequently a degeneration still requires
$u=v=t$ and a mark on the given mirror still
requires $u=-t,\ v=t$. This proves the same
sign test on each single assignment. Conversely,
at a passage in the attachment from the given
degeneration to alignment, a root with $u=\xi$
is in this section. In fact on this passage
$P$ can move down, $B$ stays on the conic
with $v\ge t$, and $L(v)+L(\xi)\le 2s$ at
every such root. Thus it is the whole section
that is needed here.

For both downward versions the following details
also handle a mark with an extra $B$ time. A
nonconstant match cannot start there, by the two
directions on the unbroken copy as above. If the
alignment is stationary in the reflected positions,
one must also check an attachment to the same
tuple with no intervening match. A different
split width requires a nontrivial match by O §3.
At equal width, the only possible origins for a
nonzero cap are the two axial positions. The
other origin gives the conic $2s-L(x)$, transverse
to $T$ at $m'$. This is impossible by O §21,
since the incoming arc and O §20 give contacts
on both sides on the competing conic, even in
the case where $m'$ is the split on that conic.
On $T$ itself a split at $m'$ would require the
incoming conic on the $B$ visit, which is already
used on the other visit at $m$. For a split at
$m$ with the indicated incoming time a passage to
the collision is again cut at $u=\xi$. For an
extra time over $m$ there cannot even be motion
from it along $T$ by AB5 and W §4. The same
reasoning applies to a second negative section
prescription with these reflected times. At a
mark with these times the axial positions cannot
move on their own to another cap. Indeed the
lower position is at zero, an upper end, while
the upper position cannot increase. In the case
of an extra upper time this last observation uses
the following check.

When $K$ has an upward interval at $P_*$ the
fixed-stage window for the original cap owns
a positive interval upwards, in the sense of
the proof of O §51. No separate time can traverse
a vertical upward from $P_*$ by W §4. The specified
time does not use it either, by (48). Likewise
no different time can use the downward interval.
Thus a different nearby upper time over $P_*$
is stationary on the alignment. Even if reached
on a bridge from a section root, a mark necessarily
has $P=P_*$, since $u=-t,\ v=t$ by the support
bounds. At the first ordinary end a stationary
upper choice forces the lower height $2U-2s$.
If this pair exists, interpolate to the actual
pair of the original comparison on the two
specified vertical traversals after replacing
the extra time by the specified upper time
at $P_*$. The replacement preserves signs
by continuity. The interpolation stays in
$\mathcal D$ as before. With the specified
upper time, just interpolate between the long
pairs at $U$, irrespective of whether the lower
height $2U-2s$ is available. This proves the
extension. $\square$

### The two orders for an attachment to a single axis

Here is the reduction to the same pair of quadratics
used in the ordinary problem. Use (28) for a comparison
to the first contact $U$ on the axis. Suppose there
are no strict interior walk positions approaching
$m$. The other possibility will use the sign
argument of Appendix AB.

Use the lower and upper slots $D,P$, going through
heights $0,2s$ respectively at the seam, on the
**entire** aligned interpolation. Enlarge their
intervals through these times to maximal vertical
traversals $I=[a,b]$, $J=[c,d]$, allowing points.
By O §§1,3,10 and S,
$$
  0\in\{a,b\},\quad b<r<c,\quad c\le 2s\le d .
$$
Indeed the lower slot has the horizontal interval
to $(2t,0)$ on the adjoining time side. The
traversals on the axis cannot touch $r$. They give
$2Y\in I+J$ on $Q$. We use the passage starting
at $F=(0,r)$ on the conic to $m,m'$, then following
the match $Q,\bar Q$ to $U$. Call this the formal
passage, with the two times at $m$ retained on the
corresponding sides. By R §45, (37) and the vertex
argument (40)–(43),
$$
              U<r\qquad\text{or}\qquad U>2s-r .
$$
For (37) in the immediate case use the punctured
genuine intervals of O §55. At least one supporting
position varies, as otherwise $U=s$. If the lower
one varies, (45) of R gives $Y\ge(b+r)/2>0$ on the
whole passage. If it stays at zero then $Y\ge c/2$
on $Q$. With two nontrivial tracks we also have
$Y\le(c+r)/2<c$ everywhere, in particular $c>s$.
There is no vertical ray at $U$ on $f$. In fact the
crossing of height $(r+U)/2$ is on the match, so
the argument for (45) of R applied to such a ray
would exclude nearby heights on one side of that
crossing.

**Reduction.** Either the comparison can be omitted
by (46)–(48), or both tracks are nontrivial and,
with physical heights and the notation of (38),
$$
 \begin{array}{ll}
   S   &\text{is monotone on each component avoiding }p,\\
   R_* &\text{is monotone on each component avoiding }q
 \end{array}                                                   \tag{49}
$$
on the **whole formal passage**. The sum condition
on the two tracks is required only on the match.

If the lower position stays at zero on the alignment,
apply O §15 using the horizontal at zero and the
upper traversal. This gives $J_0$ monotone on $Q$,
hence on the whole passage, impossible by R §§48,52–54.
Here and below R §48 includes the refinement at (37).

Suppose then the lower position varies. If $b=0$
and $d=2s$, use (46) for $c=d$ and (48) for $c<d$.
These rules apply also if the upper position stays
fixed. In the case $c=d$ the needed exterior sides
again follow from AB5 as in (48). If $b=0$ and
$d>2s$ there is an upward traversal at $P_*$,
and an actual upper height $2L(k_j)>2s$ by O §51.

When both positions vary, the argument giving the
two controls, including the tests (17), now gives
(49) on $Q$. Likewise use the enlargement after (18)
when the upper position stays fixed and its visit is
interior to a vertical traversal, or a nontrivial
traversal there goes in a direction used by the full
projection at arbitrarily late stages. This includes
the upward case just noted.

Here are the details justifying these applications
and the one-control version below.

* In these arguments one tests **interior** times
  of $Q$. The witnesses in the cut observation are
  available on both sides of every such time. Toward
  the split use the original mark and the actual cap
  collision, in the slot order. For the part added
  from width $k_0$ back to $t$ this uses the two
  actual projections on that assignment. In particular
  the $C$ time at the collision is on the other side
  of the vertex from $m'$. The conic through the
  vertex cannot pass around the cut in a pure inner
  interval of the varying axial slot. At the other
  end use the marks or terminal witnesses spanning
  the zero as in the ordinary passage argument.
  Thus even a contact inside a formally interpolated
  part has the required order bounds. There are no
  prescriptions of a through time at the split.
* The continuation restriction in the reversal
  tests on $Q$ holds in both directions. Through
  the ordinary end use S, since the visit is
  repeated. Toward the seam a horizontal would have
  to continue at $m$, a repeated position, or at
  $m'$ on the incoming conic, whose tangent is not
  horizontal. See also O §33. In all these tests
  the secant inequalities use $b<Y<c$ on the match,
  or just the strict sign of $Y-e$ for the one
  fixed anchor $e$.
* At the stationary upper time the pure starting
  positions needed in Appendix Y are automatic.
  The projection contains $2L(k_j)>2s$, tending to
  $2s$ by stationarity, since the extended alignment
  includes height $2s$ itself. Use the vertical
  interval of the comb and a pure position if it
  varies, and the same singleton exclusion as after
  (18) otherwise. In that exclusion it suffices that
  $J_{2s}$ have different values at the seam and
  at $U$, checked below in the only application.
  For the schedules and jumps the local hypotheses
  are precisely those for (17) and Appendix Z.
  Each comparison over two lower values in the
  interior is made in a compact inner time interval,
  with the support overrun tests made on the full
  original family.

The remaining stationary case has $a=0$, $b>0$,
and $P=(0,2s)$ throughout the alignment. Then
$s\le Y\le s+b/2$ on $Q$, so $U>2s-r$ and
$U<2s$. For $G=J_{2s}$ we have
$$
    G(m)=-r^2<-(2s-U)^2=G(U),\qquad
    G-G(m)=H+4s(Y-s).
$$
If a horizontal germ is available at the upper
visit use O §15. Otherwise use just the exclusion
of peaks of (18), with Z1–3 and their height
reversals. Hence $G$ has no peak on $Q$. It is
strictly above its starting value arbitrarily
early, by O §21 at $m'$ and absence of pauses.
Therefore $G$ is nondecreasing, including on the
initial conic where it strictly increases. This is
impossible by R §74. This completes the proof on $Q$.

To extend (49), for each anchor $g$ the identity
on the conic is
$$
                 J_g=-r^2+2gY-g^2 .
$$
A positive continuation on $Q$ suffices, by agreement
on an overlapping interval. At a switch itself
there is no extension required across it. For
immediate departure O §33 rules out any expression
$2s=g+g'$ with a nonzero endpoint on one track
and an interior position on the other. Consequently:

* If $b=0$ we have already taken $d>2s$. Then
  $a+d=2s$, since otherwise $g=a$ or $g=d$
  applies. Thus $p=s$ and the other control if
  needed is $J_0$, constant on the conic.
* If $a=0$ and $c<2s$, then $b+c=2s$ by the same
  test with $g=b,c$. Here $q=s$ and again the other
  control if needed is $J_0$.
* If $a=0$ and $c=2s$, both switches lie above
  $s$, and $Y\ge s$ on $Q$. The two controls
  near the split are $J_0$ and $J_{2s}$. The
  latter gains arbitrarily early by the same
  calculation as for $G$, so its order extends.

This proves (49). $\square$

### The sector of two reflected circular arcs

This observation removes a possible circular
obstruction in the order argument. It also gives
a local restriction independent of the attachments.

Suppose $f$ has the two arcs
$$
   R(w)=(w,V(w)),\quad L(w)=(-w,V(w)),\qquad
   V(w)=\sqrt{4-(w-1)^2}-\sqrt3,\qquad 0\le w\le\eta .
$$
Then sufficiently near zero there are **no**
positions of $K$ with $y>V(|x|)$ and $x\ne0$.
If there is no vertical ray on $f$ at zero,
the walk misses the whole open region there.
In particular this applies even if the two
circles are traversed at separate visits.

**Three contacts.** Take $X=(x,y)$ in this
region with $x>0$. Work on an initial interval
where $0<m_0\le V'\le\kappa<1$ and $V''<0$.
Seek a solution
$$
  X+R(q)=L(z)+R(p),\qquad
                  |X-L(z)|=|X-R(p)| .                       \tag{50}
$$
At fixed $q\ge0$ small, set $p=x+q+z$.
Solve $V(z)+V(p)=y+V(q)$ strictly for $z>0$.
This works since $V(x+q)-V(q)\le V(x)<y$.
One has $z\le y/m_0$ and
$$
           z'=\frac{V'(q)-V'(p)}{V'(z)+V'(p)}
                         =O(x+z).
$$
The last residual after squaring is
$$
 E=(x+z)^2+(V(p)-V(q))^2
         -(q+z)^2-(V(z)-V(q))^2 .
$$
It is strictly positive at $q=0$ and negative
at $q=4(x+y/m_0)$, keeping all parameters small
by shortening the neighborhood. At a zero
$q+z$ and $x+z$ are comparable by the slope
bounds. There
$$
 E'=-2(q+z)+2(V(z)-V(q))V'(q)+O((x+z)^2)<0 .
$$
Thus the three positions use interior times,
with an invertible test. The area is positive.
Coincidence $X=R(q)$ is excluded by $y>V(x)$,
and $L(z),R(p)$ are distinct.

**Why circular contacts suffice.** Move $X$
a short distance on a genuine passage. Use
three small time windows on $f$ at the indicated
contacts, with strict boundary clearance.
Odd degree gives a link spanning the displacement
of $X$ by N §§1–2. At least one circular slot
moves by midpoint. Use the moving-slot argument
of O §4, in its especially simple circle version.
Localize the varying coordinate inside a free
subarc and take smaller crossing continua at the
fixed stages. A circle carries no open interval
of any principal support. Exclude gates on a
circle arc at intersections with listed lines
and rectangular hyperbolas. This is a countable
additional exclusion, since every circular interval
has a free subarc and the lists of moving supports
are countable. Hence there is no nonconstant
principal motion in the localized family, whether
this slot moves on such a part or gates there.
The common direction and the gates give a single
perpendicular bisector for the pair of the moving
circular slot. Indeed either this line is one of
the finitely many axes of the network, or the
circular position is one of finitely many points
on the other axes and cannot gate there. The
axes in the latter argument are straight
gate lines of G §6b or carry a moving straight
interval. A gate at the opposite slot fixes
the bisector, and a gate at either other slot
lies on the bisector, fixing it by direction.
Connectedness and passage to limits give the
assertion, retaining a nonconstant interval
on the circle.

For a moving $R(q)$ the other two circular
positions would both be on this line and
hence fixed. But the sum of $R(q)$ and its
reflection in the line varies on a circle
interval. For a moving $L(z)$ or $R(p)$ the
line would have to reflect one circle to the
other, so it is vertical through zero. It
cannot carry $R(q)$. This proves the exclusion.
If the walk visits the remaining part $x=0$
of the region arbitrarily near zero, use
compactness in time to obtain a short interval
from zero reaching it. Its part inside the
region supplies a vertical ray. $\square$

### Applying the orders on the entire formal passage

Use (49). In this section $a,b,c,d,r,s,U$ retain
their physical meanings. Denote the **physical**
switches by
$$
                    P_*=(a+d)/2,\qquad Q_*=(b+c)/2 .
$$
Use $x=X/\delta$, $\delta=|U-r|$. Initially take
$y=(Y-r)/(U-r)$, with $F$ first, so the passage
goes from $(0,0)$ to $(0,1)$. We will also allow
reversal of both height and time, with $F$ last.
Call the transformed track ends in increasing order
$A<B<C<D$, and write
$$
                 p=(A+D)/2,\qquad q=(B+C)/2 .                 \tag{51}
$$
These are the transforms of $P_*,Q_*$, respectively,
even after reversal. Write $J_e=x^2-(y-e)^2$ in
each such frame, and use $S,R_*$ for the two
controls in (49) with the new anchors. There is
no dependence of (49) on the time orientation.

With $F$ first,
$$
           B<0,\qquad C\ge2,\qquad D>2,\qquad B+D\ge2 .
$$
These follow from R (45) and the height sum at
the ordinary end. The whole conic part lies below
half height. With $U<r$ the whole passage also has
$(A+C)/2\le y$, since the physical track sum reaches
$2s$ at the seam. With $U>r$ and $(A+C)/2>0$, only
the initial conic could be below this last bound,
and there are no negative heights at all.

Take $p\le1/2$. This costs no cases. For $U<r$
and $p>1/2$ the initial $J_A$ increases strictly
on the conic, so increases weakly through a rise
across half height, impossible by R §57. For
$U>r$ and $p>1/2$ use the reversal, now with
$F$ last. Then
$$
 (A,B,C,D)=(U-d,U-c,U-b,U-a)/\delta,\quad
 B\le-1,\quad C>1,\quad D>2,\quad (A+C)/2\le0 .
$$
Indeed $2U-r\le c\le2s<r+U$ implies $U<2r$.
In every frame $B<y<C$ throughout, even on the
added conic, by R (45). Near the cap the actual
time order on the unbroken copy can be used for
the crossing and nonrepetition tests. The
half-height test of R §57 works in all frames
because its crossings are on the match, and
there is no vertical ray at $U$.

Here are the general exclusions we use.

1. No $J_e$ is monotone on the whole passage
   for a continued conic, by R §48 and (37).
   For immediate departure use R §§52–54
   for the physical anchor zero and R §74
   for a nondecreasing quadratic in the frame
   $U>r$, $F$ first, with anchor at least one.
   These cover every single-anchor use below.
   More explicitly, if $q$ is missed the active
   quadratic in $R_*$ has one monotonicity.
   For $q<0$ it is $J_B$, necessarily nonincreasing.
   With $F$ first the corresponding physical
   anchor is $c$ for $U<r$ and $b$ for $U>r$,
   so the conic alone contradicts this unless
   $b=0$ in the latter case. With $F$ last this
   is exactly the increasing test at physical
   $c$ in forward order. For $q\ge1$ with
   $y<1$ before the last time it is $J_C$,
   necessarily nondecreasing. With $F$ first
   and $U>r$ apply R §74. With $F$ last it
   decreases on the conic unless $b=0$.
   With $U<r$ and $b>0$, $Q_*\le U<s$ puts
   $2s-b$ strictly inside the upper traversal
   (use $b+c<2s$), so O §33 requires continuation.
   With $b=0$ just use the zero anchor. The
   same tests cover $q=0$ with no later zero
   height, using $J_B$ on the positive part.

2. For $p\ne q$ the no-peak and endpoint
   comparisons for $S$ give $y<1$ away from
   the terminal time just as in R §1. R §2
   excludes $q<p$. Indeed when $p\le0$ the
   order contradiction needs only (49), and
   for $p>0$ the remaining alternative is
   the strict strip. This is impossible on
   the initial conic if $U<r$, and otherwise
   by R §§46,73. There is a monotone anchor
   in a neighborhood of the ordinary end
   since at most one switch is there.
3. With the conditions of R §§7,12 or 14 for
   the angular test we use R §§55–56 for
   $U<r$, R §73 for $U>r$ with $F$ first,
   and R §§59–62 with $F$ last. Include
   R §§63–64 and (37) throughout. Thus one
   may apply the orders and integrals on the
   original passage, allowing the exceptions
   in R §56. In particular this does not
   assert that a formal continuation across
   the two visits at $m$ is available on the
   stage curves.

#### Nonnegative last switch

For $p<q$, $0<q<1$, the proof of R §2 gives
$J_C$ nondecreasing until the last $q$,
$J_D$ nondecreasing locally above $q$, and
strict terminal height order with $J_B$
nonincreasing there. This gives precisely
the hypotheses in R §§12–13,57. In particular
$y+x>0$ off the first time, so both versions
of the angular test apply in their respective
frames. The proof uses $C\ge1$, $D\ge2$ and
$q\le C/2$, all available. Thus R §§12–13
give a contradiction.

For $p<q=0$ use R §14. Up to the last $q$
the same $J_C$ is nondecreasing. If $S$ is
nondecreasing this follows by interpolation
on each high excursion. Otherwise use the
first return to zero after an initial fall
below zero, as there. On the terminal piece
$J_B$ is nonincreasing and the half-height
test forces $J_D$ nondecreasing, giving
strict terminal height order. Thus use the
same angular tests and the last sweep of
R §14.

For $0\le p=q<1/2$ use R §7 to obtain its
middle cone, the bound $y\le1/2$ in the middle,
the strict terminal height order, and the
nonrepetition of interior terminal positions.
These use (49), the half-height test in either
direction and the unbroken copy. For $p>0$
one has $J_C$ nondecreasing on the initial
piece by endpoint comparison. For $p=0$
with $F$ last, the same lower record choice
as in R §8 works in §59. At any diagonal
angle root both upper times are terminal,
so keep the preliminary lower record earlier
than that terminal interval. Moreover
$J_C\ge J_C(0,0)$ near zero by the complete
excursion bounds on either side of height
zero. This is all that is needed in the
simultaneous-split check of §59. There is
no assumption of a first nonzero excursion.
We have $y+x>0$ off the initial time and
$J_B$ nonincreasing near the terminal end.
Apply the angular tests and R §§10–11.
In that argument the low branch containing
the lower nonzero mark uses $y\ge(A+C)/2$.
The sole frame above where this could fail
has no negative heights and already contradicts
the mark. When the initial piece has opposite
quadratic orders, its heights increase, so the
mark is on a middle excursion as required.
This proves the exclusion below half height.

At $p=q=1/2$ apply R §§76–77. With $F$
first, $C\ge2$ and $D\ge C+1$ by $B+D\ge2$.
For $U>r$ one has $b>0$, $a=0$, $c\le2r$
and $2s-c\in(0,b)$, forcing continuation
by O §33. For $U<r$ one has $b=0$ and the
strict increase of $J_A$ on the conic. Thus
these are exactly the assumptions there,
including for a square at the split itself.
In particular the simultaneous change is
covered without assuming the middle stays
between the two end heights.

#### A negative last switch with the cap first

It remains to consider $p\le q<0$. There is a
first and last visit to $q$ by the single-anchor
exclusion. R §§14,17 give the initial and terminal
orders as in R §58, including
$$
 y+x>q,\qquad y<1\text{ off the end},\qquad
 y-x<0\text{ up to the last }q\text{ off the start}.
$$
Indeed $J_B$ increases weakly to the first hit,
and decreases weakly after the last hit. On the
latter interval $J_D$ increases weakly, for
otherwise use the half-height test in reversal.
This gives the strict terminal height graph.
On a complete high excursion use the same test
in one of the two orders as in R §7, and use
the low-excursion bound in R §17.

If $F$ is first and $U>r$, R §75 now applies.
If $U<r$, R §§55–58,63–64 and the corrected
comparison (31) give R (23). The argument
needs $B\le-C\le-1$, $D\ge2$, and the actual
terminal graph on a compact inner height range.
All hold. Hence a segment with $y+x$ constant
and $x$ increasing must occur. If $p=q$ this
must be before the first $q$. If $p<q$ it must
be above $p$ where $S$ decreases, by R §19.
In particular in the latter case a strict
gain of $S$ on the conic already suffices to
exclude such a segment, since $S$ has no peak.

Return to physical heights. Here
$P_*\ge Q_*>r>U$. Work under the assumption
in (49) that there are no interior walk
approaches to $m$, so in particular there
are exterior ones.

* If $P_*\le s$ and the switches are equal,
  the first hit is on the conic. If unequal
  with $P_*<s$, the portion above $P_*$ in
  physical height on that conic has $S=J_d$
  strictly increasing. When $Q_*<P_*=s$,
  the same holds for a continued conic just
  beyond the split. In the immediate case
  $S>S(m)$ arbitrarily early on $Q$.
  Indeed near $m'$ one has $H\ge0$ by O §21.
  For $Y>s$ use $H+2d(Y-s)$ and for $Y\le s$
  use $H+2a(Y-s)$. A whole initial interval
  of equality would follow the conic. Hence
  $S$ is nondecreasing from the split on,
  since otherwise a peak would occur. This
  exhausts these cases.
* Take $P_*>s$ and $a=0$. Then $c<2s$ by
  $2U\ge c$. Immediate departure requires
  $Q_*=s$ by O §33, in which case $S=J_0$
  near the split and the same initial strict
  gain suffices. For continuation and unequal
  switches use Appendix AB2, since $U< Q_*$,
  $b<U$ and the interior is excluded. With
  equal switches use its same winding and end
  test as follows. There is no return to $m$
  by the last paragraph of (38). The odd
  side near $m$ is exterior by the one-sided
  neighborhood there. The terminal orders
  were just proved. Both approaches to $U$
  in AB2 are therefore available, and the
  two terminal tests there apply unchanged.
  Only these local conclusions were needed
  from the no-peak assertion.
* Finally take $P_*>s$ and $b=0$. Then
  $Q_*\le s$ and the strict anchor $a$ forces
  continuation by O §33. Now (38) applies,
  giving $U=(a+c)/2$ and the two terminal
  graph orders of (39). In fact **both**
  complementary approaches there reach $U$
  from the odd side since the interior at
  $m$ is excluded. Off-circuit positions of
  even parity also approach $U$, by the same
  argument using the last hit before the stop.
  Thus $L_{-B}$ of (39) has no initial plateau.
  Otherwise the terminal graph would be a
  rectangular hyperbola through its vertex,
  the odd side would be its graph interior,
  and AB1 would be contradicted as at the end
  of AB2. Both off-axis departures have
  negative sign. For $a$ and, if $Q_*<s$, for
  $c$, use the strict-anchor pin calculation
  (26) of O §22 as in AB2, with
  $(g-s)/g>0$ for each. When $Q_*=s$ use
  (44)–(45) at $c$. Thus these are exactly
  comparisons which can be omitted by (39).

#### A negative last switch with the cap last

Here $U>r$ and $P_*\ge Q_*>U$. In particular
$a=0$, $b>0$ since $c\le2s<2U$. We have
$$
  d\ge b+c>2U,\qquad
  C<-B<D,\qquad D=U/(U-r).
$$
Use the same orders up to and after the last
$q$ as above. They hold for either order
of the visits. In this frame the cap, including
the split, is on the terminal height graph.
The monotonicity of $J_D$ there gives a
**continuation through the split**. Indeed
the physical $H$ is a positive multiple of
$J_D+(D-1)^2$. It is zero on the conic
and nonnegative locally on the match by
O §21 at $m'$. Thus it vanishes on the match
for a nontrivial interval at the split.

We spell out how to use R §§65–72 when $c$
can be **less** than $2s$. First, in the
setting of Appendix AB3 one needs only that
the designated graphs at the ordinary end
start at strictly decreasing height and that
the walk misses the open sector below the two
graphs there, in the reversed frame. Indeed
$J_D$ is nonincreasing initially when it has
a strict initial drop, so $y<0$ up to the
first $q$ by comparison with the value at zero.
We will have this drop in both applications.
The no-return proof of AB3 on all further
high excursions and the terminal part uses
only the two controls. Near the ordinary end
the parity on the open sector is even, and
elsewhere off the graphs it is odd. This
follows from the single transverse axis
crossing at $F$ and absence of any other
portion of the circuit near the ordinary end.
Thus the same complementary approaches in AB3
force visits on the strict interior side at
$m$, impossible here.

In R §65 the preliminary lower records work
by the initial $J_B,J_D$ orders, and the upper
ones use the conic. Suppose arbitrarily small
lower cuts had components of the simultaneous
locus reaching both lower faces. By the first
paragraph of the proof of R §66, in physical
units rescaled to $t=1$, the two actual
ordinary intervals from the axis must follow
$$
       U=s+\sqrt3,\qquad
       ( \pm x,\ s+\sqrt{4-(x-1)^2} )
$$
for all sufficiently small $x\ge0$. Indeed
on each component they traverse the circular
graph from the width of the lower cut to two
minus that width. Take a limit with the cut
tending to the ordinary end. No hypothesis on
$c$ enters this step. In the reversed frame
these graphs have the strict initial height
and $J_D$ drop. By (50) and absence of a
vertical ray the open sector below them is
missing. The preceding application of AB3
excludes this possibility.

Consequently R §65 supplies its sign extension
and both marks. The strict bounds of R (20)
hold by the cone and the terminal order.
Use (31) and R §19 again. For equal switches
the required descending diagonal is in the
initial piece, forcing $J_D$ nonincreasing
there. For unequal switches $S$ has to drop
above $p$ and has no peak, giving the same
initial conclusion. Since $J_B$ is nondecreasing
initially, height decreases strictly there.
The strict drop of $J_D$ on a downward diagonal
is the one needed below, once this diagonal
is known at the visit itself.

Thus all hypotheses in R §69 are available.
To be precise, in R §§67–72 use $B=(U-c)/(U-r)$.
Its negative is strictly inside the other
traversal, supplying the needed departure by
maximality and the interior evaluation also
used at the start of R §36. These arguments
use $D=U/(U-r)$ for the conic and $-B<D$
for that interior evaluation. The illustrative
choice $c=2s$ in R §69 is not otherwise needed.
In particular the single end link used at the
first actual visit is available by R §§67–68,
and the second actual visit uses the turn
comparison of R §§69–71 before applying
R §72. The two designated germs are therefore
the downward diagonals, with the sector below
them empty. They give the strict initial drop
and the sector hypothesis of AB3, again a
contradiction.

This completes the two-control reduction of
a cap incident to an ordinary end. In the
absence of interior approaches at $m$, every
comparison surviving these tests can be omitted
by one of the degree rules (39), (46)–(48).

### The one-axis result

Use the choices and signs of N §1, with the old
exterior construction at (17). Count axes **at the
fixed stage**, including the union of the symbols
for a chain through old faces. In particular the
class with at most one axis includes G alternatives
1 and 2. We do not identify distinct axes which
coalesce only in the second limit.

**Proposition.** For a locally connected compact
collapse there is a simultaneous choice of continuous
alternating signs on $\mathcal D$, with the full-gap
prescriptions, and finitely many additional
degree-zero sections, such that no exterior link
from at most one axis meets both prescriptions.
The new sections are of types (39) and (46), with
(48) included. A prescription here may be on a
face of a new section. In particular the cyclic
degree obstruction forces families with at least
two axes. This is a degree assertion. It need
not give constant signs along positive families
before excision.

**The closed family before the new sections.**
Work with the class of *all* second limits of
positive first-limit chains with the stated bound.
It is compact by the slab rule and diagonal choice.
Use $D(H)$ as in the patching argument, so
replacing ends inside their components is allowed.
First impose only the same-center comparisons
on these entire sets. We give the checks on this
restriction since deleting links with attachments
before passing to the closure could invalidate
the patching.

Single assignments and O §2 require only constancy
on components. Use the reduction at a supported
collision and the centered arguments for every
comparison there. To specify the references for
the ray list, for two opposite rays use the main
proposition and §9 of [V](vertical-center.md).
For two oblique lines use Appendix O of V in the
graph of total collisions, and for the perpendicular
cross use (4). All other ray lists and the
perpendicular pairs needed for supported caps
were handled above. Full-gap circles are treated
as in the patching argument.

In the remaining cases use the aligned continuum
of O §3 with the short-end choice after (27).
Its supported length is strictly positive.
Adjoining the nonzero reflected caps in this
description adds a positive seam at either end
of the matched projections when required.

* Any ordinary gap between different zero centers
  still has (26) after normalization. The ordinary
  passage argument above uses only the witnesses
  on both sides, the order and the axial intervals.
  The projection spanning a gap end can now be from
  the collision of a cap through its mark. Use the
  same order check as in (49). No such gap needs
  a change of reflected visit in its interior.
  In particular the zero set in the ordered match
  has the same description as in the proof of (27).
  The part between any two zero times with the
  same center has just this center at all zeros.
  Its sign comparison is therefore one of the
  centered comparisons. All these zero states
  are in $D(H)$ by the short-end choice, since
  the attached intervals to the nonzero seams
  have no zeros.
* Each nonzero reflected cap has center off the
  axis. Two caps compared with no intervening
  zero have identical degeneracies by the
  same-vertex proposition and O §§13,15–18.
  If there is an intervening zero, compare each
  cap to its first zero, allowing at this stage
  a discrepancy. Two caps at the same center
  in this link still give identical data by
  AA2 and O §60, item 3. Indeed the conic and
  frame agree, both long times agree by the
  comb property, and the short times are given
  by the incoming interval and the unique
  matching at its unbroken end. There is no
  same-center comparison from such a cap to
  an aligned degeneration in this link. None of
  these nontotal ends can change center by
  motion in its component of $\mathcal D$.

Thus the closed relation of same-center comparisons
has the fiber signs already constructed. Thicken
and patch them on the compact totally disconnected
set of possible nonfull centers as above. Apply the
finite changes (27) next. Only the ordinary gaps
are considered when checking isolation from other
gaps there. At the same center in the presence
of nonzero reflected caps, the only extra comparisons
are identities inside one component, by the second
item. Hence the changes preserve all the required
same-center comparisons. They give signs agreeing
on all ordinary passages.

**Finitely many remaining discrepancies.** For
a fixed cap and split use O §51, writing $U$ for
the first zero center. At $U$ all possible pairs
of supported times on the two given traversals
with sum $2U$ give the same sign by straight
interpolation in $\mathcal D$, since $b<U<c$.
This latter inequality holds even for a singleton
by O §59. The comparison is determined up to
cyclic labeling and possibly the upper time at
$2s$. If there are several choices of the latter
time, the upper projection stays fixed and the
lower time at the ordinary end is fixed. Thus
the sign prescriptions at both ends extend
continuously over the closure of those choices
as in O §53. The four times at each end are
distinct, including in this closure.

Only finitely many geometric choices $(T,m)$
can have a discrepancy. Indeed O §§54,60 give
vanishing time diameters of the incoming cap
and the two reflected passages along any
sequence of distinct choices. At the first
zero take long ordinates by moving $0,2s$
in the same weak direction to sum to $2U$.
They can be taken in the actual projected
intervals. The corresponding changes on the
axis are at most $2|s-U|$, and the tooth has
length $2t$, all tending to zero. Thus the
long time changes also tend to zero by absence
of pauses. For the gaps use lifts in the two
comb tracks, on the incoming conic and in the
matched intervals. The lifts from the positive
mark to the seam use the same support arcs
as the attached piece. In particular any part
back to width $t$ traversed twice cancels in
the lifted difference. Hence the two cyclic
records approach each other, which precludes
opposite signs by compactness.

When strict interior walk positions approach
the split, make the changes of Appendix AB4,
AB6 or AB7, with O §§59–60. These cases exhaust
that possibility by the punctured genuine conic
arcs of O §55 and the three possible interior
germs of T3. The exceptional ratio of AB7
is excluded by O §59. In AB6 include the
specified isolated short visit in the test for
changing the sign, as there. In every case the
change is clopen on $\mathcal D$. O §60 checks
that it preserves the comparisons already imposed
and cannot change a target at another comparison,
including a first zero from a cap. These are
finite independent changes.

For the remaining discrepancies the hypotheses
of (49) and its alternatives hold. Thus (39),
(46) and (48) suffice. For each geometric choice
use the compact clopen discrepancy set of upper
times, taking the downward window first if
needed. In particular a time with a downward
traversal in a limit of the chosen times can
be included as in (48). If the upward interval
in $K$ is absent all these times use the same
fixed upper height on the attachment and the
same true $B$ interval in (46).

**After the sections.** Take the finite products
and their cyclic copies with the separations
specified after (39) and (46). Keep the side
labels at these sections, with no new jumps.
Every link of the lifted data projects into the
old class for the same bound on axes, since
forgetting the labels leaves a chain of the old
kind. The comparisons proved on bridges and
interpolations in the two section arguments
therefore apply to these links. For clarity,
a (46) face can reach a moving mirror only
through the indicated mixed piece, on its
ordinary side. Its only possible axis is the
vertical through the split's origin, by the
allocation of the zero pair. On the positive
match from that attachment no other cap or
different section can intervene before the
first zero. In particular it cannot be the
positive portion at a (39) cut, since that
would prescribe a continued split in the
same matching. A stationary alignment
at the (46) seam cannot meet (39) either. It
has no pure straight interior slot there.
In the other direction a (39) cut is off
every moving principal piece. On one principal
assignment through (46) the conic, the split
side and the horizontal are fixed. The $B$
interval cannot cross below $t$, so a second
such section on it uses the same split by
O §51. Use a common $\xi$ on that side.
Distinct upper windows cannot be reached at
this level on the same vertical interval,
since their off-axis ends block it and the
downward end lies below $s+L(\xi)$.

Consequently every incident face compares to
the prescribed end or is confined to its own
side with the same prescription. On going past
a zero the remaining comparisons are exactly
the ordinary ones and the comparisons to first
zeros already treated. The lifted separation
in each product prevents crossing a discarded
comparison, even by an interpolation through
a section root. This proves the assertion on
links. Applying the cyclic slab rule with the
new prescriptions proves the proposition.
$\square$

## Supplementary references

A dagger marks a citation to a separate working note omitted from this collection. The titles below identify the arguments cited in the text.

- <a id="ref-pure-links"></a>Pure principal links and degenerations
- <a id="ref-right-angle"></a>An empty quadrant beside a right angle
- <a id="ref-one-anchor-lens"></a>A monotone quadratic on a reflected passage
- <a id="ref-mirror-turn"></a>A constraint on reversals along reflected passages
- <a id="ref-broken-vertical"></a>A reversal with a broken vertical traversal
- <a id="ref-conic-reversal"></a>A vertical and a horizontal slot cannot launch the exceptional conic
- <a id="ref-conic-traversal"></a>A traversal of a nonlinear conic and a second analytic arm
