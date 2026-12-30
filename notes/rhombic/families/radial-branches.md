# Compact central parts and finitely many outer radial excursions

[Weak rhombic Big Peg](../README.md) · Geometric families · Research draft

This note removes the central angular-order hypothesis
in the [finite polar petal proof](finite-petals.md),
called MP. In particular one bounded polar trunk may
divide into **any fixed number** of interleaved petals
of unrestricted height. Section 7 states the geometric
result and other allowed central parts. Sections 1–6
give a limit theorem independent of polar monotonicity
in the central part.

Use the same references C, FG and B as MP, the same notion
of a class, and the conventions of C §7, particularly
B V and FG §§4–8. A bare reference to FG is to Part III.
Only MP II §3 and III §§4–5 are needed for the open and
closed limit arguments.

## Open passages

Assume a sequence of Jordan curves with $M\to0$. We work
with an open passage made of genuine pieces and a finite
number of joins, each a short artificial interval shrinking
to a single point at any fixed stage. Fix compact limits
$K_R$ of the passages, for all sufficiently large regular
$R$. Make the following assumptions.

1. Each $K_R$ is locally connected with finitely many simple
   circuits, and is a finite union of compact genuine passage
   limits. The artificial joins are at radius $R$ in the
   limit.
2. The $K_R$ are nested, and from some regular $R_0$
   each larger clipping adds trees only beyond the
   preceding clipping circle, so every simple circuit
   is in $K_{R_0}$. Their union $K_*$ outside that
   circle is in finitely many disjoint tails, closed
   relative to that exterior. Each tail has one position
   on every regular circle there. The exceptional radii
   form a countable set.

Call a *support end* a line ray, or a tail of a branch
of a nonlinear rectangular hyperbola, contained in $K_*$.
Its direction is the limiting ray direction, with the
orientation outwards. There are finitely many support
ends up to coincident terminal parts: two different ones
meet all sufficiently large regular circles at distinct
positions, so cannot be in the same tail.

Consider the following two configurations of directions,
allowing rotations and reflections.

* Three directions at $0,\pi/4,\pi/2$.
* Two antipodal pairs whose unoriented lines make
  angle $\pi/4$ or $\pi/2$.

**Open-passage proposition.** If neither configuration
occurs among the support ends, each $K_R$ is a dendrite.

No bound is needed on the multiplicity of the genuine
approximations or on the diameters of the ambient Jordan
curves. The direction restrictions will be removed for
the closed walks of §6 by using several open passages.

The main difficulty is that a finite seam may be necessary
in the lift of C §7a, while the upper joins need their own
avoidance at the same time. In §2 we classify the motions
to high positions. In §3 we give the signs and exclude a
potential conflict on four parallel lines by two horizontal
completions. In §§4–5 we reconcile the signs at infinity
with the cutoff, isolating the straight tracks on which
the usual mixed prescriptions can be dropped.

## 1. Data on supports and classes

Suppose there is a circuit. Increase $R$ as needed. At
each fixed $R$ use the open-passage construction of C §9h,
as in MP II §3. We get the compact unicyclic lift $H$, a
simple projected circuit $Q$ in the fixed central disk, one
seam $V$ with no tree at it, and the length test of C §7a.
We also use the symbol $V$ for its projection. By C §§7b–c
we have the generic-scalar conclusion on connected zero
components, with no fixed-cut exception. Traversals and its
other prerequisites for a finite union of genuine passages
are verified just as in MP II §3. Artificial intervals
shrinking to a single position do not affect this input.

Use the compact quotient $Y$ of placements with both
half-lengths at least $\delta>0$. The notation for the four
positions in positive order is $A,B,P,C$, with opposite
pairs $AP,BC$. A class fixes the center $m$ and the directed
frame, and allows a product of intervals of half-lengths,
following the straight tracks in $H$. Let $\mathcal C$ be
the classes having a cyclic representative on $Q$.

In each geometry $g$ of B V the anchor on the four assigned
supports is unique in any class admitting one. Write $Y_g$
for this compact subset of the quotient. Anchor positions
vary continuously there, and on any connected subset each
slot stays on a single track of its support. Here and below
singleton tracks are allowed when discussing arbitrary
classes. A *principal representative* in $Y_g$ means the
anchor or a standard shift from it. Such a shift has an
axial pair on two distinct lines of a zero conic. One
anchor slot is at their intersection and the motion line
is the other assigned axis. Only this pair moves.

Write $Y_g^*$ for the union of components of $Y_g$ containing
a **principal** cyclic representative. It is compact since
the property of admitting such a representative is closed.
A nontrivial connected zero component meeting $\mathcal C$
in the conclusion of C §7c lies in one such $Y_g^*$ and
uses only principal representatives.

We take $R$ off the countable exceptional set in MP III §4.
This is possible on a countable exhaustion of $K_*$
before choosing $H$. More precisely, if any slot of an
anchor is at radius $R$, all length motions from that
anchor are standard. A nonstandard motion would use one
of countably many lines carrying intervals, fixing the
two moving positions at the anchor by finite intersection
and then the remaining two up to finitely many choices.
If the moving line coincides with an assigned axis the
opposite position must be at the intersection of the
assigned lines, which is a standard shift.

We use the following extraction repeatedly. A sequence
of tracks from bounded positions to positions of
unbounded norm has a subsequence on one fixed support
giving a support end. Indeed each contains a fixed
positive diameter subinterval inside one compact part,
so its support is on a finite list by C §7b. On an
individual support use the order of the line or branch.

Write $\mathcal L$ for the finite set of lines carrying
two opposite support ends. No two make angle $\pi/4$
or $\pi/2$. At points sufficiently far out on a line
$L\in\mathcal L$, no nontrivial track of another support
can pass through such a point, even as its end. In fact
an initial subinterval of that track must stay on the
same tail by disjointness and relative closedness.
All high regular positions on that tail are on $L$.
An interval of any other support would therefore give
infinitely many intersections with $L$.

## 2. What can reach the upper circle

Inside $Y_g^*$ mark the classes having a principal
representative with a slot at radius $R$. Call this
compact set $J_g$. All assertions about sufficiently
large $R$ here are uniform over the chosen lifts,
geometries, positive cutoffs and components. We give the
subsequence arguments justifying the uniformity.

First, any class having both a cyclic representative
and a representative of norm at least $R/3$ produces,
for arbitrarily large $R$, two opposite straight ends
on a common line. Here norm is maximum radius among
the four positions. Indeed the center stays bounded,
so both positions of one pair move out on their common
line from the central disk. These lines are on a fixed
finite list by the extraction of §1. Thus, for large
$R$, this possibility requires a line $L\in\mathcal L$,
and only one of the pairs can move that far, since
perpendicular lines in $\mathcal L$ are excluded.

Consider now a component $Z$ of $Y_g^*$ meeting $J_g$,
and choose an anchor at a principal cyclic class in it.
A parallel geometry will be treated in §3. In every
conic geometry, including a fan, we claim that one of
the following two alternatives holds throughout $Z$
at its occurrences in $J_g$.

* **Axial.** The anchors at those occurrences are
  attachments along one $L\in\mathcal L$, meaning
  the two positions of an axial pair are on $L$, one
  at the intersection of its assigned axes. In the
  direction from the intersection toward the other
  slot, that other slot's straight track contains the
  terminal interval on $L$ over radii $[R/4,R/2]$.
  The slot at the intersection has a straight track
  on $L$ containing the corresponding interval at the
  opposite end.
* **Nonlinear.** One fixed pair on a nonlinear conic
  goes out, on distinct branches, while the other pair
  stays bounded. The anchors themselves reach radius
  $R$ and there is no standard shift there. In a mixed
  geometry the sector has $p_0<0$ in the coordinates of
  (6) of FG §5, with the axial slots $(2a,0),(0,2b)$
  and $a>|b|$ after orienting the axes.

Use the mixed sectors as separate geometries. By
uniform boundedness in this statement we mean a common
bound independent of $Z,R$ for large $R$.

### 2a. Bounded starting anchors

Suppose along a sequence the starting anchors stay
bounded. At any $J_g$ occurrence where the anchor
is also bounded, a standard motion from there to
the far circle gives the axial alternative directly
by the extraction of §1.

Otherwise take unbounded anchors at these occurrences,
passing to subsequences so each slot stays bounded or
diverges. If at least three anchor slots diverge, their assigned
supports can be taken fixed by the extraction of §1,
so the geometry can be fixed. Three supports determine
it up to finitely many choices by B V §4. A conic
geometry, including a fan, is impossible in this case.
Indeed in the usual coordinates for
$2xy=q$ on $AP$, $x^2-y^2=p$ on $BC$ we have
$$
 m=r(\cos\theta,-\sin\theta),\qquad
 h^2=r^2+q/\sin(2\theta),\qquad
 k^2=r^2-p/\cos(2\theta)
$$
for the $AP$ direction $(\cos\theta,\sin\theta)$.
Here $m$ is relative to the conic origin, $r$ may be
signed and a zero numerator means a zero quotient.
These formulas follow by substituting both opposite
pairs, using the two assigned axes for a zero conic.
Three divergent slots require $|r|\to\infty$ after
subsequencing. Take $r>0$, reversing both pairs
if needed. Unless the limiting angle is a multiple
of $\pi/4$, both $h,k\sim r$ and all four slots have
nonzero leading terms. With $c=\cos\theta,s=\sin\theta$
the first pair, divided by $r$, is asymptotic to
$(2c,0),(0,-2s)$ and the other pair to
$(c-s,c-s),(c+s,-c-s)$. These include the first
excluded configuration of directions. At a multiple
of $\pi/4$, relabel and rotate to take
$\theta\to0$ modulo $\pi$. Then $k\sim r$ and
$B,C$ escape on the two diagonals, while at least
one of $A,P$ escapes horizontally on the side
between them. This gives the same contradiction.

With just two diverging slots they must be opposite.
Indeed if adjacent, the opposite side would be bounded,
forcing all positions bounded. Hence their center stays
bounded. The escaping slots cannot use two different
assigned axes, which would have to be fixed by §1.
Thus the escaping pair must be nonlinear. Its
tracks lie on opposite branches
of one fixed hyperbola and go out its opposite ends along
one asymptote. In the mixed case the bounded pair uses the
two axes in its own frame. It cannot be at an attachment:
in (6) of FG §5, at $b=0$ the squared nonlinear half-length
is $a^2-p_0$, bounded because the nonlinear support is
fixed and the center is bounded. In fact the sector in
that formula has $p_0<0$, since otherwise the nonlinear
half-length is at most the axial one.

This proves the nonlinear alternative.

### 2b. Unbounded starting anchors

These anchors are standard shifts away from bounded
cyclic positions, with both moving positions going to
infinity along one $L\in\mathcal L$ by §1. Their
stationary pair stays bounded. A fan is impossible
since its anchor is a square. In the mixed geometry
the intersection of the axes is one of these
escaping anchor positions. That position cannot
vary on its assigned perpendicular axis by the last
observation of §1. The two nonlinear positions,
bounded at the start, cannot diverge on the component:
such a motion would fix their nonlinear support,
fixing its center which is just the escaping intersection.
Every anchor in the component is therefore an
attachment on $L$, with bounded center.

From the bounded cyclic positions to the pair reaching
radius $R$ the same two straight tracks on $L$ are
used. Indeed the stationary slot at the intersection
is fixed, and the other axial slot moves along its
assigned line between the two anchors. The order from
the intersection toward that slot is preserved by the
positive cutoff. Thus we obtain the terminal intervals
of the axial alternative.

### 2c. Consistency within a component

One geometry allows at most one of its axes to belong
to $\mathcal L$: different axes of its zero conics
differ by $\pi/4$ or $\pi/2$. If the nonlinear
alternative could occur along a sequence in a mixed
geometry having an axis in $\mathcal L$,
the mixed nonlinear support would supply two opposite
ends at angle $\pi/4$ to the line of that axis, by
the extraction in §2a. This is excluded. If two
different pairs could go out on nonlinear anchors
in one component, the two conics would likewise
supply two opposite pairs differing by $\pi/4$.
Here one takes the two occurrences simultaneously
in §2a: all the diverging slots can be followed from
the **same** bounded starting anchor, fixing their
supports along a subsequence. The unbounded-start
case already gives only the axial alternative.

These arguments prove the uniform classification.
For example in checking the bounds one may first
take any sequence $R\to\infty$, then choose the
starting anchors bounded or tending to infinity,
and similarly take the anchors at the tested
occurrences and all their slots bounded or tending
to infinity. Every sequence has a subsequence with
the asserted types and with the bounded slots
uniformly bounded there. In the nonlinear case
the pair containing a slot at radius $R$ determines
which pair escapes. The bounded slots are therefore
uniformly bounded for large $R$, since otherwise one
could make their maximum diverge. The distinct-branch
property persists everywhere on $Z$ by the fixed
tracks.

## 3. Prescriptions

Use B V on one fixed sufficiently large $R$, with
its stages of cutoffs $\delta_j$ and finite lists
of geometries. In addition to the usual seam and
small cyclic prescriptions include the following
compact signed cyclic classes. If a class meets
$\mathcal C$ and reaches norm at least $R/3$, it
uses a line $L\in\mathcal L$ of §2. Assign positive sign for
$AP$ moving out if $V\in L$, negative otherwise.
Use the opposite sign for $BC$ moving out. This is
continuous by compactness, the finitely many line
and moving-pair possibilities being disjoint. It agrees with the
default on classes meeting the seam, since there
the seam slot belongs to the pair on $L$ exactly
when $V\in L$. It misses the exceptional and small
cyclic prescriptions after taking the local
neighborhoods there sufficiently small, by uniform
shrinking of classes as in C §7d. Denote the combined
compact signed sets by $U_+,U_-$.

Write $S_g$ for the usual seam sets of B V §2,
$D_g$ for the cutoff sets of §3. No change to $S_g$
is needed. We will add $J_g$ and, in the axial
case of §2, a little more. We need that no component
of the resulting compact sets meets both $U_+$ and
$U_-$. We can check this inside single components of
$Y_g$. In particular a component outside $Y_g^*$
does not require any restriction for the upper circle.

First we dispose of the exceptional clopen seam
prescriptions $N$ of B V §1. A component of $S_g$
meeting $N$ misses $D_g$ as in B V §3. It also misses
the extra sets used here. This includes the enlarged axial sets defined below.
We explain why.

For each fixed $R$, let $\mathcal H$ be the finite
list of horizontal levels, in the seam coordinates of
B V, with a track starting in the unit disk about $V$
and reaching distance at least three from $V$. Finiteness
follows from C §7b. Choose the exceptional seam neighborhood
so small that at its classes **all** positions of every
representative are within this unit disk and at heights
closer to zero than any nonzero member of $\mathcal H$.
This is allowed by uniform shrinking at $V$.

By B V §2 only the case (4) there with a straight horizontal
germ $R'$ needs checking. Here $A=V$ is fixed at the anchor,
$B=(r,0)$ on the initial germ in the cyclic representative,
and $P=(x+r,y)$ is fixed at the anchor with $y>0$ and
$0<x+r\le 2r$. In the parallel case the $P$ track cannot
reach the high circle. In fact no anchor position on the
component on a nonzero level can reach it by choice of
$\mathcal H$. Since each opposite pair has distinct
levels, both slots of a diagonal cannot diverge. For this
last exclusion at the fixed $R$, if two adjacent slots are
within distance three of $V$, every slot is within distance
nine, by equal sides. We have taken $R$ larger than the
central radius plus ten.

In a conic assignment the support of $P$ is the vertical
line through $(x+r,0)$. The $P$ track cannot reach
$(x+r,0)$, by B V §3: local injectivity would put that
lift at the interior point of the horizontal germ and give
a vertical path on $Q$ to it. Since $A=V$ differs from that
axis intersection, no standard shift to the seam on this
pair is possible on this component. Thus $A=V$ throughout
the component and the axial pair cannot shift.

To control the other pair recall B V §2. If the anchor
differs from the cyclic position $B$ in that slot, it
is in a tree attached at $B$, and its assigned support
does not contain the return segment to $B$. If they
agree, the assigned support at $B$ has no horizontal
interval: it is a diagonal line of a fan or a nonlinear
branch. In both cases every connected motion of that
anchored slot remains in the trees at $B$, including
their root. This also holds up to and along a standard
shift on $BC$ in the fan case, since neither diagonal
can continue on $Q$ at $B$. These trees can be required
to have diameter below one by shrinking the exceptional
neighborhood further: they form a null family, and $B$
is on the punctured straight germ. Thus the mixed
possibility of §2 cannot reach its large nonlinear
positions, and in the axial case no long shift on $BC$ can arise.
Here in the nonlinear case one can take the large nonlinear positions
above the entire central radius plus ten, by the uniform
argument there. This verifies the exceptional exclusion.

If there is no usable germ at $V$, use the first-hit
signs of B V §1. There are then no sets $S_g$, and
these signs differ from default only in an arbitrarily
small neighborhood of total collision. This suffices
for their agreement with the large cyclic signs.

We next verify that on a parallel geometry no component
of
$$
                       K_g=S_g\cup J_g
$$
meets both $U_+$ and $U_-$. There are no standard
shifts here. Also $J_g$ misses $\mathcal C$ by the
choice of $R$: any anchor there with a cyclic
representative would have to be cyclic itself.
The argument uses two horizontal completions at
an interval of $Q$.

### 3a. Two off-axis positions

Let $U=(u,t)$ and $W=(v,t)$, $t>0$, $v-u>t$, be positions
of a compact clipping. Suppose the line $y=0$ is present
on a sufficiently long interval. For either sign put
$$
                \lambda=\sqrt{(v-u)^2-t^2},\qquad
             H=(u\pm\lambda,0),\qquad H'=(v\pm\lambda,0).
$$
At least one of $H,H'$ must be outside the interval
or among a finite list of its exceptional positions
whenever one of $U,W$ admits arbitrarily localized
genuine crossings in height.

Here and below we need this crossing condition only
at generic heights on fixed simple arcs. We recall the
justifications. On every straight compact interval of
the clipping there is a finite cover by genuine straight
traces. The clipping is a finite union of compact
genuine passage limits and its intersection with each
line interval, restricted to any one of those limits,
has finitely many components. Indeed, for subcontinua of
a locally connected finite-circuit continuum this follows
from C §7a: each off-core point of a subcontinuum meeting
the core brings its full route to the root, and a
subcontinuum in one attached tree has connected
intersection with any other subtree there. On a finite
graph two subcontinua meet in finitely many components.
Use C Theorem 5 on the resulting intervals in each
genuine limit, using compact tubes as in MP II §2.
Thus except at finitely many positions use first
crossings of short subintervals in genuine straight
traversals.

For a compact clipping the localized crossings in
height on a given simple arc are available at every
position at all but countably many heights. Indeed
split the arc into finitely many subarcs in genuine
passage limits by the same finite-intersection
argument. Discard endpoint and local extremum heights
(countably many by rational intervals), and use
C Appendix A7 on arbitrarily small subarcs containing
the given position. This supplies genuine crossings
in arbitrarily small neighborhoods.

The displayed completion now follows exactly as in
[the straight traversal proof](../compact/straight-traversals.md)
§1. Keep the other off-axis position fixed. On the
two horizontal intervals and a crossing close to
the specified height use the midpoint equations and
equality of the two side lengths. In the model the
height equation is the crossing, the horizontal
midpoint equation gives the common translation and
the remaining derivative in that translation has
absolute value $2\lambda$. One may freeze the moving
off-axis position at its model value in the last
two equations during the degree computation, first
choosing the horizontal windows small and then using
an actual height crossing in a much smaller neighborhood.
The height equation uses the true crossing throughout.
Thus if both horizontal targets are interior to
genuine intervals, a positive genuine rhombus results,
impossible. The same test works with $y=d$ replacing
the axis and $t$ replaced by $d-t$ for $0<t<d$.

### 3b. A local contradiction at the lower line

We need only bounded portions of the indicated straight
lines. Put the seam $V$ at $(0,0)$ and write $d>0$.
Suppose a simple circuit contains the interval on
the lower line from $u_0\le-d$ to $v_0\ge d$, and
its complementary open arc lies strictly above that
line. Suppose the clipping also contains

* the lower line $y=0$ throughout an interval covering,
  with slack, $[2u_0-v_0,\,2v_0-u_0]$,
* the upper line $y=d$ throughout an interval from
  $d/2$ to $2v_0-u_0$ with slack, or the reflected
  hypothesis extending left.

Then we have a contradiction. Reflect to use the
rightward alternative. At generic small positive
heights $t$ take points $(u,t),(v,t)$ on the two
parts of the complementary arc at their first visit
to that height, starting at its two ends. We have
$(u,v)\to(u_0,v_0)$ by simplicity and the strict
upper condition. Write $D=v-u,\ D_0=v_0-u_0$ and
$\lambda=\sqrt{D^2-t^2}$. By §3a both signs on the
lower line have a stationary target on a subsequence
$t\downarrow0$, since the exceptional list is finite.
The limits give exactly
$$
 \begin{split}
   u+\lambda=v_0\quad&\text{or}\quad v+\lambda=2v_0-u_0,\\
   u-\lambda=2u_0-v_0\quad&\text{or}\quad v-\lambda=u_0 .
 \end{split}                                                 \tag{1}
$$

In each of the four choices $u-u_0$ and $v-v_0$ are
$O(t^2)$. For clarity put $e=D-\lambda=t^2/(D+\lambda)$,
$\xi=u-u_0$, $\eta=v-v_0$. The two alternatives in
the first row are $\eta=e$ or $2\eta-\xi=e$,
and in the second $\ 2\xi-\eta=-e$ or $\xi=-e$.
Every pair determines the two changes with size $O(e)$.

Now use the **positive translation** on the upper line.
Its length is
$$
 \sqrt{D^2-(d-t)^2}
   =\sqrt{D_0^2-d^2}+\frac{d}{\sqrt{D_0^2-d^2}}\,t+O(t^2).
$$
The first target at zero is
$v_0-d^2/(D_0+\sqrt{D_0^2-d^2})>d/2$, and the other
is at most $2v_0-u_0$. Both targets have strictly
positive first variation, so neither can remain in a
finite exceptional list along the subsequence. This
contradicts §3a.

### 3c. A projection property of the chosen lift

Suppose a straight track in $H$ contains the seam $V$
in its interior, with intervals of $Q$ on either side.
Then the projection of $Q$ meets the projected interval
only on its actual portion of the track. The latter
is connected since any simple path in $H$ between
positions of $Q$ stays on $Q$. We give the check
excluding another lift.

Let $U$ be the end on the track of the shared portion,
and $Z'$ farther out on that same side of the track
projecting to a position $Z$ on $Q$. As the projection
of $Q$ is injective, $Z$ is off the shared portion.
The path in the chosen covering tree $T$ of C §§7a,9h
between these distinct lifts consists of the straight
part $Z'U$ and the arc of $Q$ from $U$ to $Z$ avoiding
the seam in its interior. Both positions with the same
projection are on the lifted finite core. The length
of the straight part in the successive chord metrics
has upper limit at most the plane chord length $|U-Z|$.
But the omitted arc of $Q$ through the seam has lower
limit of length at least $|U-V|+|V-Z|>|U-Z|$, since
$U$ separates $V$ from the projection of $Z'$ on the
line. Thus for sufficiently fine partitions the pair
$Z',Z$ is shorter than the selected pair over $V$,
contrary to the minimization in C §7a. This proves
the projection property.

### 3d. Applying the test to parallel signs

Assume the claim fails along $R\to\infty$ and choose
one offending component at each stage. Its occurrence
in $J_g$ puts the component in $Y_g^*$, since otherwise
only the ordinary seam sets of B V occur. In particular
there is a cyclic **anchor** in the same component of
$Y_g$. All slots in the offending component can be
joined to bounded positions by their respective
assigned straight tracks.

The seam labels required for opposite signs must
belong to different pairs. Indeed exceptional seam
components cannot touch $J_g$, and at the other
occurrences the default sign applies. Since opposite
assigned levels are distinct, there are just two
possible seam labels, adjacent. Each occurs both at
a class with a cyclic representative and at a class
in $S_g\cap J_g$. To see the latter, the two sets of
seam labels are disjoint compact sets and the union
with $J_g$ has a component touching both.

Rotate, reflect and relabel as needed to put $V=0$,
the seam labels $A,B$ and the other two slots at
height $d>0$. The anchors have the form
$$
 A=(x,0),\quad B=(x+s,0),\quad
 C=(x+t,d),\quad P=(x+s+t,d),\qquad
                       s=\sqrt{t^2+d^2}.
$$
At the high occurrences each anchored side tends to
infinity since one position is $V$ and another at
radius $R$. From a bounded cyclic anchor the assigned
levels have bounded separation $d$, so $|t|\to\infty$.
Thus at the high $A=V$ occurrence $B$ goes arbitrarily
far to the right, and at the high $B=V$ occurrence
$A$ goes arbitrarily far to the left. The two
horizontal tracks meet at the **same lift** $V$
and therefore give one straight track in $H$ to
arbitrarily large distances in both directions,
as $R$ increases.

The supports of the two levels can be taken fixed
along a subsequence by the extraction of §1:
some upper as well as lower slot must travel far
on its track. In particular $d$ is fixed positive.
There is also an upper interval reaching far to
the right from below $d/2$, or one reaching far to
the left from above $-d/2$. Indeed if $t\to+\infty$
at the high $A=V$ occurrence, $C$ there goes to
positive infinity, whereas at $B=V$ it is strictly
negative. If $t\to-\infty$ at the high $B=V$
occurrence, $P$ there goes to negative infinity,
whereas at $A=V$ it is strictly positive. In the
remaining case $P$ at the high $A=V$ occurrence
has abscissa $s+t\to0$, and $P$ at the high $B=V$
occurrence goes to positive infinity. Each assertion
uses connectedness along the indicated track.

Since there is no branch based at the seam, its
two circuit germs are the two horizontal germs.
At the class in $S_g$ with $A=V$ and a cyclic
representative the $AP$ pair cannot move: its line
is oblique to the horizontal. In particular $P$
is on $Q$ at height $d$. The anchor position $B$
on the long horizontal track is itself on $Q$.
Otherwise the only way from there to $Q$ starts
along the horizontal track toward $V$, whereas
the motion of $B$ to its cyclic position is along
$BC$, not horizontal. Thus $Q$ contains the
horizontal interval from $V$ to $B$, of length
at least $d$. At the other cyclic class with
$B=V$ we get the opposite interval from $A$ to
$V$, again of length at least $d$.

The circuit is in the fixed central disk. Consequently
its entire intersection with the horizontal axis
is the one interval by §3c, and its complement lies
strictly above since it reaches height $d$.
Both line segments required in §3b are available
for all sufficiently large $R$. The contradiction
there proves the claim.

## 4. Combining the upper, seam and cutoff sets on conics

### 4a. Geometries with no assigned axis in $\mathcal L$

Use the compact sets
$$
                     K_g=S_g\cup D_g\cup J_g .
$$
Here all occurrences of $J_g$ are in the nonlinear
alternative of §2 and $J_g$ has no cyclic class by
the choice of $R$. In the mixed case there is no
$D_g$ in an affected sector, and in every intersection
with $S_g$ the seam slot must be on the bounded axial
pair. Indeed there is no shift there by §2. For
a fan there are no such occurrences.

Consider a two-nonlinear geometry on a component $Z$
meeting $J_g$, say with $AP$ the escaping pair. In
$J_g\cap S_g$ the seam label is on $BC$. The prescription
$h=\delta$ is empty here for sufficiently small cutoff on
each fixed listed geometry, since $AP$ uses distinct
branches. Give the $k=\delta$ prescription negative sign
if $B,C$ are on one branch and that branch contains $V$.
Use the usual sign otherwise, with the sign convention
positive for a seam on $AP$. This refinement agrees with
the default at $S_g$. Indeed if $V$ lies on the indicated
branch, $AP$ cannot have a slot at $V$ in a sequence
with $k\to0$ and a positive limiting $h$. The center
would lie on that branch and the $AP$ line would be
its normal there. A normal of a rectangular hyperbola
meets the same branch only once, as is seen by
substituting the direction $(x,-y)$ at $(x,y)$ on
$x^2-y^2=p$. If $h$ also tends to zero the two distinct
branches of $AP$ preclude this. For stages with
$k=\delta$ and $h\ge r_j$ it is enough, as usual, to
take $\delta$ small after the stage. The signs in this
paragraph are needed only to check agreement within
one component; no global continuity of these choices
is needed. They give the negative sign at intersections
of $D_g$ with $J_g$ whenever there is any intersection
$S_g\cap J_g$ on this $Z$: that intersection requires
a slot of $BC$ at $V$, and the $BC$ tracks stay on
their two fixed branches, the same branch for a small
cutoff. Thus there is no conflict.

In each case no component of $K_g$ meets both prescribed
cyclic signs. Indeed the default signs on $S_g$ and
the cutoff signs agree on intersections as in B V §3,
and we can use one consistent sign on $J_g\cap Z$.
The exception in §3 stays a separate component by
clopen separation from the other compact sets, as in
B V §3. As usual $D_g$ misses $\mathcal C$ at sufficiently
small cutoff on each listed geometry.

### 4b. An assigned axis $L\in\mathcal L$

In a mixed geometry or fan take for $J_g'$ the following
compact set, in all of $Y_g$. Take attachments along $L$
for which in the increasing direction of the assigned
axis (from the intersection toward the other axial slot),
the latter slot's straight track contains the interval
on that end of $L$ over radii $[R/4,R/2]$, and the
slot at the intersection has a straight track along $L$
containing the corresponding interval at the other end.
Include the corresponding choices for every assignment of
labels. These are closed conditions by connected compact
limits of tracks. This contains $J_g$ by §2. On
these geometries only the axial alternative in §2 can occur.

Give $J_g'$ the same sign as for long motions in §3.
On $S_g$ this agrees with the default since the axial
pair lies on $L$ and the other positions lie off $L$.
An attachment in $J_g'$ with a cyclic representative
indeed permits that cyclic pair to move out on $L$
to norm at least $R/3$. The two tracks contain their
segments from the bounded cyclic positions out to the
opposite points at radius $R/2$, and the center stays
in the central disk. Thus this prescription agrees also
with $U_\pm$. No two labels of a **pair** are being
distinguished by the sign. A nontrivial shift of
either pair requires an anchor slot at the intersection,
so only one pair is designated at an individual anchor.
Throughout a geometry supporting a mark the line $L$
already determines that pair.

For fans $D_g$ is empty. In a mixed geometry take
one sector as in (6) of FG §5. If it occurs in our
marks, its horizontal axis is $L$. If $L$ is the other
axis there are no marks and no change is needed.
Use the following
change to $D_g$, only on the finite list at each stage.
In the two assigned supports for the axial pair, record
the components of their preimages in $H$ containing the
two anchor slots. In particular at the intersection of
the axes record the track of the **assigned** line,
not the line to which a shift moves the slot. Each
component space is a compact zero-dimensional metric
space, by the closed quotient by connected components
of a compact metric space, or directly by clopen
separation. The pair of records varies continuously on
$Y_g$ and is fixed on each connected subset.

Write $A=(2a,0)$ and $P=(0,2b)$, $a>|b|$, in the
assigned coordinates. Mark the following compact set
of record pairs:

* the $A$ track contains the positive terminal interval
  in the definition of $J_g'$;
* the $P$ track contains a lift of $(0,0)$ from which
  the horizontal track contains the negative terminal
  interval in that definition.

These are closed again by compact connected limits.
At an attachment the lift of $(0,0)$ on the $P$ track
is unique. Take clopen neighborhoods of the indicated
record set decreasing to it as the stages increase,
and omit $D_g$ in these neighborhoods. The resulting
$D_g'$ are compact and no connected subset of
$D_g'\cup S_g\cup J_g'$ meeting $J_g'$ can meet $D_g'$.
The other geometry pieces keep the old cutoff sets.
Consequently
$$
                      K_g=S_g\cup D_g'\cup J_g'
$$
has the required component consistency, using the
exceptional exclusion in §3 and the usual disjointness
of the cutoff sets from $\mathcal C$.

All the choices may be made on orbits of the label shifts.
As in B V §4 if the geometry has a two-step stabilizer,
saturate the choices under that shift. For the mixed
record choices take the union of the corresponding
clopen neighborhoods under the stabilizer.

## 5. Verification at the discarded cutoffs

Use the finite-list and overlap argument of B V §4 and
MP III §5 with the compact prescriptions just proved.
The closed set $\Sigma$ to avoid consists of the classes
with a slot at the seam or at radius $R$. Its intersection
with $\mathcal C$ is covered by $U_\pm$. As in that argument
the compact signs can be taken so that for a generic scalar
of C §7c no connected zero component in one listed $Y_g$
meeting $\mathcal C$ can reach $K_g$. Indeed the only inputs
to the finite-list step are the component consistency,
the inclusion $\mathcal C\cap K_g\subset U_+\cup U_-$
and long-track finiteness. The cutoff list is included
at every stage. Any connected zero component in the
quotient meeting $\mathcal C$ cannot reach $\Sigma$: a
singleton would meet $U_\pm$, and every other such
component would be on the finite list, with its occurrence
at $\Sigma$ contributing to $S_g$ or $J_g$ by §1.

We must check the cutoff conclusion of C §7e. If it
failed along the stages, use FG §7 unchanged until
a required cutoff prescription is omitted in §4b.
Thus we are in a **fixed** mixed geometry with
$p_0=z^2>0$ and $a>|b|$, $a>z$. Recall why we can take
it fixed. For $k=\delta_j$ a long nonlinear track from
the cyclic start fixes the geometry. For $h=\delta_j$
the length test and (6) in the argument of FG §7 force
a long nonlinear track before there is any need for
a cutoff prescription. All these arguments precede the
use of that prescription.

The record pair on the component must converge, on a
subsequence, to a marked record pair. Consider first an
omitted cutoff $k=\delta_j$. The two nonlinear slots of
a cyclic start reach a common projected position in
the limit on their fixed branch. The branch length
bound of FG §7 forces the limiting cyclic half-lengths
to satisfy $h_0<k_0$ by the length test. Indeed
otherwise the projected routes to a common position
give routes to a first common projection of total
length less than $2\sqrt2 k_0\le2L_0$, with $L_0$
the side. Thus the cyclic positions are shifted from
an attachment for all late stages, since the unshifted
inequality is $h>k$. The anchor has $b=0$ and axial
half-length $a=\sqrt{z^2+k^2}$. The $A$ track therefore
has length bounded below since the move from this
anchor to the cyclic position is bounded below.

In the second case, an omitted cutoff $h=\delta_j$,
the end in question is itself shifted from an
attachment, and the move away from the axial anchor
length $a>z$ is again bounded below. In either case
an attachment occurs on the component, and the $A$
track is fixed on a subsequence by long-track
finiteness. The $P$ anchor at the attachment lies over
$(0,0)$, so its lift can also be fixed by finite fibers.
Both records are therefore fixed. They equal a marked
pair. This places the attachment itself in $J_g'$,
which has been excluded on the zero component. The
contradiction verifies the omitted cutoff step.

Choose a sufficiently late stage. The clopen isolation
and odd transfer of C §7e now apply unchanged, also
avoiding the positions at radius $R$. Hence the
transfer gives a positive genuine rhombus, impossible
under collapse. This proves the proposition.

## 6. Closed walks with any finite number of joins

Return to the all-pinched case of MP III §1. We no
longer require the angular order of corridors inside
the central disk. More precisely assume the following
data, with $m$ any fixed positive integer.

* The clipped walk has winding one about a fixed point
  outside the limit. It consists of $m$ genuine corridors
  joined by $m$ artificial intervals tending to points
  on each high regular clipping circle. Its $K_R$ are
  nested with finitely many simple circuits in a fixed
  central disk.
* The corridors are finite unions of genuine passage
  limits. Above the central disk each cut adds an
  outward and a returning portion with one common
  position at each regular radius and a tree over the
  radius from any earlier regular clipping. Different
  such tails are disjoint or agree at all high regular
  radii, with their total union above that earlier
  clipping also forming only attached trees. Every
  smaller fixed clipping can be retained on the other
  cuts when extending any selected ones. Use the same
  compactness and regular-level assumptions as in MP III.

* High positions are cyclically ordered by the order of
  cuts on the closed walk, possibly reversed, with ties.
  Use the disjoint tail condition of the open proposition
  after grouping coincident positions. Each cut contributes
  at most one such tail, though several cuts may contribute
  the same one.

**Closed-walk theorem.** These data are impossible under collapse.

### 6a. The directions on the high ends

Use the support ends of the nested closed clippings.
Three of their directions in an open semicircle must
have equal successive angular gaps. Indeed use the
three-ray test of Chapter X §1 as in MP III §4. This
applies also to a hyperbola tail. After scaling down
by an arbitrarily large fixed factor, the portions
in question are arbitrarily close in $C^1$ to compact
inner subintervals of the three rays. The transverse
solution persists with all contact coordinates varying
under a small change of dilation, by the implicit
function theorem. As in MP III §4 one can choose
the four positions inside the dense open sets of
genuine traversals on those supports in one fixed
larger clipping, which contradicts collapse.

If the directions have neither of the configurations
listed in the open proposition, that proposition
applied to the clipped walks as open passages gives
a dendrite. This is impossible, since a compact
dendrite admits no nonzero winding about an exterior
point, even for sufficiently close approximating
walks, by the small-arc argument of C §7a.

If the first configuration is present, rotate the
directions to include $0^\circ,45^\circ,90^\circ$.
The only possible additional direction is $225^\circ$.
Indeed four directions in an open semicircle are
impossible by the equal-gap condition on triples.
Directions between $90^\circ$ and $180^\circ$ or
between $270^\circ$ and $360^\circ$ therefore fail,
and from $180^\circ$ up to but excluding $225^\circ$
use the triple with $45^\circ,90^\circ$. The other
half follows by reflection. Designate the three
directions of the original configuration.

Otherwise suppose the second configuration occurs.
The two antipodal pairs are then all the directions.
For detail take any further direction between two
consecutive ones, at distances $u,v$ from them. Since
their total gap $a$ is less than $180^\circ$, equality
of gaps gives $u=v=a/2$. The triple starting one
direction earlier, then using the first endpoint
and the new direction, also lies in an open semicircle
and gives $180^\circ-a=a/2$. But the possible $a$
are $45^\circ,90^\circ,135^\circ$. Designate the four
directions of the two pairs.

In both cases omission of **any one** of the designated
directions leaves a set with neither excluded configuration.
This includes the case of the extra direction $225^\circ$.

### 6b. Two trees suffice

Associate to each high cut the direction of its tail
if that tail contains a support end. A tail contains
at most one such end because its regular positions
are singletons. A support end belongs to a single
tail on a sufficiently high range by disjointness
and relative closedness. The associated directions
are cyclically ordered, with ties, by the order
at every high regular level and passage to the limit.
We may thus group the cuts into three or four nonempty
consecutive blocks, each containing all occurrences
of exactly one designated direction. Distribute cuts
with no designation among their neighboring blocks.

At a large fixed regular clipping take any consecutive
chain of corridors whose internal joins omit a whole
block. Its limiting union is a dendrite. Indeed keep
the outer ends fixed and extend only the internal joins
to arbitrarily large regular $R$, as in MP III §2.
No support can be added at infinity except on the tails
of these extended joins. The open proposition therefore
applies to this passage. If there are no internal joins,
use C §9h directly.

Partition the cyclic sequence of blocks into two
consecutive nonempty parts, of sizes one and two
or two and two. Let $X,Y$ be the two chain unions
traversing these parts, **including** the corridors
at both breaks in both chains. Each is a dendrite by
the preceding paragraph. Their intersection has at
most two components.

Indeed take a point in the intersection outside the
two shared corridors, and take one occurrence in a
corridor of each part. Join those corridors by a
cyclic list crossing one break and omitting at least
one whole block. Such a list always exists. If one
of the two routes hits every block, all blocks except
possibly the ones containing the two chosen corridors
have their cuts wholly on that route, so the other
route omits at least one block. A corridor between
blocks need count as no containing block. Each route
crosses just one break. The chosen list gives a
dendrite, and its subchains on the two sides of the
break, including the break corridor in both, are
subcontinua of that dendrite. Thus their intersection
is connected, lies in $X\cap Y$ and contains both our
point and the break corridor. This proves the assertion.

The total union has at most one simple circuit by
MP II §2. Winding gives one, and the approximating
walks in this union are homotopic to the positive
traversal of its unique circuit. Use MP III §§4–5
without a finite seam. Only the high cuts require
avoidance and there is no use in those sections of
angular order inside the central disk. This proves
the closed-walk theorem.

## 7. A central part with several radial turns

Here is one concrete consequence, allowing any finite
number $N$ of polar tips of unrestricted radii. Fix $C>1$. Require a
Jordan domain containing the open unit disk. Its
positive boundary is as follows.

* There is one pair of strictly ordered polar walls
  from radius one up to radius $b$, $1<b\le C$, with
  the complementary unit-circle arc as in an ordinary
  single petal.
* At level $b$ replace the upper arc between the walls
  by $N$ ordered polar petals based at that level,
  with arbitrary winding and with their remaining
  intervening gaps filled by circular arcs at $b$.
  The intervening gaps can also have zero length.
  The first and last outer walls start at the upper
  endpoints of the original pair. The angular and
  terminal conventions on each petal are those of
  MP after rescaling by $b$. There is no restriction
  on the tip radii or their ratios.

**Theorem.** There is a positive lower bound for $M$
depending just on $N,C$. In particular this permits
a trunk dividing into $N$ interleaved petals without
any angle, thickness or winding bounds. The same
conclusion holds with the following more general
central-part hypothesis, including other types of
bounded turns. Use the $N$ outer petals with genuine
bounded connectors inside radius $b$ in the prescribed
cyclic order. Require that along a proposed collapse
after taking compact limits the bounded pieces have
locally connected union with finitely many simple
circuits and that the intersection of that union with
the limiting circle of radius $b$ is a finite union
of points and arcs.

**Proof.** Suppose a collapse. Divide the coordinates
by $b$ so the outer petals begin at radius one.
The protected disk still has radius at least $1/C$.
Take the compact limiting data of MP.

First, the exclusion of an unpinched outer petal
uses MP IV–VIII unchanged, with the given bounded
connectors in place of the unit-circle gaps. For
clarity the inputs of TP B.I and D and the direction
of the local degrees in TP E §1 concern the individual
outer pairs alone. MP IV uses genuine continuity
through bounded connectors, and the same applies in
Parts VII and VIII. At all tests on a diverging scale
the central pieces are confined to a vanishing
neighborhood of zero. In MP V the lower replacement
follows the genuine bounded pieces and clips only the
indicated intervening outer petals. In MP VI the
central pieces limit to the single origin, and supply
the genuine connections below positive levels exactly
as there. In (8) of MP VIII the original two unit
positions of the marked outer petal are still genuine,
and the argument restricting the abscissa branches
uses the outer walls only. These are all the uses of
the shape of the connectors in those parts. The whole
orientation and angular order above radius one are
unchanged. Thus all outer petals are pinched.

For completeness check the compactness hypothesis in
the concrete example. Work momentarily in the original
units and take $b\to b_*$. If $b_*=1$ all the central
pieces limit to a finite union of arcs and points. For
$b_*>1$ truncate the two trunk walls at any regular
$t<b_*$, keeping their lower arc. Their individual
limits are dendrites as in MP II §2. Their intersection
has only finitely many components up to $t$: an
accumulation of lens intervals at a level above one
contradicts MP II §1 since there is still an upper
margin, and at one the genuine lower arc supplies the
connector in that section. The unit arc creates only
finitely many further intersections by the angular
test. The truncated union is therefore a dendrite
by MP II §2 and C §9h.

Take $t\uparrow b_*$ through regular values. The
closure of this increasing union is locally connected:
on each wall retain just its incoming limiting value
at $b_*$, and use MP II §2 and the one-sided limits.
Hence the closure is a dendrite by C Theorem 7.
One can apply this simultaneously to all these traces
by taking the compact tube approximations of the whole
trunk passage as in MP II; one side of each thin tube
follows all the finitely many prescribed subpassages
at any fixed stage, then use a diagonal sequence.
Adding the terminal angular intervals and the genuine
gap arcs on the $b_*$ circle creates at most finitely
many circuits. Indeed these additions form a finite
union of arcs meeting the previous tree only at its
at most two incoming values. This proves the stated
hypothesis for the central part.

Now MP I gives equality on each escaping petal at all
sufficiently high regular levels. On compact ranges
**outside** the base circle MP II §5 applies to the
outer petals. Its genuine lower connectors for
consecutive pairs use the given bounded portions
inside the base circle. The induction starts at one
as there: for pairs in a single petal MP II §4 uses
only the upper excursion, and between consecutive
petals the bounded connector is below each fixed
lens by the required margin. In the induction at an
upper terminal level the earlier truncated passage
may include central pieces. Its limit still has only
finitely many circuits: the central subpieces are
subcontinua of the locally connected finite-circuit
union, and every outer wall meets that union only
on the base circle. For the latter intersection
it suffices to use the whole central union, as
verified just below. Thus the argument of MP II §§2,5 and
C §9h applies.

To detail the finite-union point, we may always include
the **entire** central union in proving an upper bound
on the number of circuits of the truncated passage.
Its intersection with each outer wall has finitely many
components by the base-circle hypothesis. Adding outer
wall portions and their contacts then gives the bound
as in MP II §2. A compact connected subset of a locally
connected finite-circuit continuum is itself locally
connected: this follows at once from its finite graph
and the attached null family of dendrites in C §7a.
For example on meeting the finite graph a subcontinuum
contains the root paths from all its off-graph positions,
its projection to the graph is just its intersection
there, and a subcontinuum of a finite graph is a finite
graph or a point. Thus C §9h applies to the passage
itself. This argument does not require the base-circle
hypothesis separately on subpieces of a connector.

If there is no escaping petal, the resulting finite-circuit
compact limit contradicts C Theorem 3. Otherwise clip
the escaping ones at common high regular circles.
The winding is still one because each replaced petal
has the indicated real lift at the tip. The resulting
corridor data satisfy §6: the argument grouping high
positions and separating the tails in MP III §1 uses
only the fixed order above the base and the dendrite
property of the genuine corridors, already proved.
The closed-walk theorem finishes the proof.
