# Reflected arms and the last angular turn

[Weak rhombic Big Peg](../README.md) · Matched excursions · Research draft · [† Supplementary references](#supplementary-references)

[Separated ranges](#separation) · [Ordered descents](#descents) · [Excluding the turn](#turn)

The [sector analysis](sectors.md) ends with reflection of the two short arms. The last two arguments here address that reflected case. The first part preserves the original section numbers used in those arguments. Each part has its own equation numbers.

<a id="separation" name="separation"></a>

## O. Oscillating arms with separated angular ranges

This uses the compact **locally connected** setting of
X[†](#ref-exact-directions), in particular the walk of W and the
positive-family theorem G. We use the one local length assertion
of double length[†](#ref-double-length) with
angular bands[†](#ref-angular-bands). The corner argument
is adapted from oscillating disjoint[†](#ref-oscillating-disjoint).
No global length is assumed.

**Proposition.** Let $z,-z$ be matched excursions based at zero,
using the closed first quadrant for $z$. Suppose that the initial
and reversed terminal arms have disjoint limiting angle intervals,
and at least one interval has positive length. Then the two
intervals are congruent by reflection in a ray strictly between
them. In fact the physical germs of the arms are reflections of
one another in this ray. Its full line carries a straight trace
of $K$.

Here equality of physical germs means equality as sets in a
neighborhood of zero after reflection. We use the two excursions
with common times after monotone reparametrization and possible
reversal. The statement concerns a putative collapse.

The proof uses just **one regular visit**. By choosing the sign of
the displacement it gives a contact with the odd side. The other
contact uses a maximum on the two actual normalized long passages.
It is protected even when the long stages are kept fixed before
choosing tiny pins. We keep these stages fixed locally away from
the axes, so a limiting network moving the short slots to zero
can only have radial long marks there. The argument also allows
the original angular spread of the two excursions to be exactly
a right angle.

### 1. Choosing one visit and the sign

Call the higher limiting interval $[a,A]$ and the lower one
$[b,B]$, so $b\le B<a\le A$. For this section $A,B$ refer
only to the angles. Use $p_\theta=(\cos\theta,\sin\theta)$.
Write $W(\gamma,\delta;\theta)$ for the sum direction at
equal positive projections of two short positions with angles
$\gamma,\delta$ onto $p_\theta$. For $\theta$ interior,
$$
 \arg W(\gamma,\delta;\theta)
   = \theta+\arctan
   \frac{\tan(\gamma-\theta)+\tan(\delta-\theta)}2 .
$$
This is increasing in both input angles. For all but finitely
many interior $\theta$,
$$
               W(a,B;\theta)\ne W(A,b;\theta).
$$
Indeed equality requires
$\tan(A-\theta)-\tan(a-\theta) =\tan(B-\theta)-\tan(b-\theta)$.
After clearing denominators this is trigonometric polynomial
equality. It is not an identity since the nontrivial intervals
give distinct poles. With only one oscillating interval the
inequality is strict directly.

Choose a position $V$ of $z$ with direction $p_\theta$ interior
and satisfying this inequality, such that

* $V,-V$ are unique visits on their respective excursions.
  Both have a strong two-sided tangent line in $K$, with the
  same direction $T$, not parallel to $V$. The excursion crosses
  from one tangent half-line to the other there.
* Both positions miss all the gates and all intersections of
  distinct listed supports, including negatives in that list.
  At either position on a listed line we can require local
  purity of the corresponding straight interval, or absence
  of any incident straight germ.

Here strong means all secants from the specified position in $K$
make angles tending to zero with the line, modulo $\pi$.

To justify the choice, take a compact angular band strictly
inside the nontrivial limiting range of an oscillating arm,
avoiding the finite exceptions and both quadrant edges. Use
a slightly larger closed band still inside. By angular bands
and double length, all positions at sufficiently small scale
in the band, except on countably many lines, admit neighborhoods
with $\mathcal H^1(K)$ finite. Use this for both signs of the
positions. Repeated positions in the band are countable by
angular bands. Take a compact passage on the oscillating arm,
off zero, at these scales, in the band with angular image
containing a nontrivial interval.

On the exceptional lines the positions in $K$ not interior to
a line interval, together with the nonpure interior positions,
give a meagre set of angles. Indeed on each closed line section
the boundary in the line is closed nowhere dense. On a nonradial
line the angle is a local coordinate. On a radial line only
one angle occurs here. Inside the line intervals use C Theorem 5,
and apply the same argument to the negatives. Thus there is
an angle interior to the passage's range such that *every* hit
in that compact passage, at either sign, has a finite length
neighborhood. By a finite cover the same is true on a smaller
open angular interval. We may use another compact crossing there.
We now have strong tangents at almost every angular value, since
the angle map is Lipschitz on the compact region. Tangents
parallel to the position cost a null set of angles as well,
by the Lipschitz tours in double length and the nullity of
critical values in one dimension. Omit all the countable
exceptions in the two bullets, also omitting any endpoints of
straight intervals on the listed lines or interior failures of
purity. Choose a crossing of the resulting angle. Uniqueness
makes it a crossing with the two opposite tangent half-lines.

There is one arm and a specified extreme of its interval such
that pinning that arm sufficiently close in angle to the extreme
makes the sum direction at equal projections uniformly on one
side of $T$, for all positions of the other short arm and all
projection directions near $p_\theta$. Use an oscillating arm
as the pinned arm. Indeed, with two oscillating arms choose
one of the two displayed $W$ directions not parallel to $T$.
At $W(a,B;\theta)$ one can force a direction no larger by
pinning at $a$, or no smaller by pinning at $B$, up to arbitrarily
small errors. At $W(A,b;\theta)$ use $b$ or $A$ respectively.
With a singleton range the other arm alone can specify either
displayed direction to arbitrary accuracy. Angles stay within
one quadrant, so determinant separation follows with a fixed
margin.

Near $V$ the two small sectors on opposite sides of the strong
tangent and bounded away from it have different winding parities
about the closed path $z$. Indeed use a small transverse segment
through $V$ and a time window about the unique visit. The two
halves of the passage approach along the opposite tangent
half-lines. The crossing count is one modulo two, by the end
signs. Thus for a choice $\sigma\in\{1,-1\}$, the signed sums
$\sigma D$ specified in the preceding paragraph enter the odd
side from $V$ at all sufficiently small positive lengths.

Choose a linear functional $H$ for the exterior contact. If
$\sigma=1$ take $H(X)=X_1+X_2$. If $\sigma=-1$, fix
$$
                        (A+B)/2<\gamma_*<A
$$
and take $H(X)=\det(p_{\gamma_*},X)$. Its maximum on $z$
is strictly positive in both cases. For positions $Y$ close
to that maximum set and any nearby $Z$, the signed sum
$\sigma D$ strictly increases $H$ at equal projections on
$Z+Y$, with a margin per unit length. In the second case
the direction of $Y$ is strictly above $\gamma_*$. The
unsigned sum direction is below the short bisector, which
is bounded strictly below $\gamma_*$. This follows from
the tangent formula and persists for nearby directions on
the simultaneous roots used below. In particular $V$ does
not belong to the maximum set. A small displacement there
strictly increasing $H$ would have exterior parity.

### 2. The two long passages

Use the same compact interval of times on both normalized
excursions $z$ and $-(-z)$. It contains $V$ and the maximum
set in its interior. More precisely choose these cuts as near
zero along the ends of the excursion as needed for the following.
The subintervals between $V$ and any position sufficiently near
the maximum set stay away from zero and strictly higher in
$X_1+X_2$ than both cuts and the closing chord. Near $V$ the
winding parities of this closure still agree with those of $z$.
Choose all trimming ends on free patches, using separate
nearby cuts on the two copies if needed.

We require the following approximations of these two long
passages. They may be taken arbitrarily accurate at the start.

1. Near each visit at $V$ the stage is fixed, and we use the
   exact visit $V$ in the polygon limit, on both normalized
   copies. A fixed ball about $V$ in either normalized slot has
   no eligible gate for that slot.
2. For a sequence indexed by $j\to\infty$ the negative parts
   of the coordinates on both normalized passages tend
   uniformly to zero. We can make them arbitrarily small after
   choosing the pins at each $j$.
3. On any compact sector strictly between the axes, the long
   gates eligible on the corresponding normalized positions
   use a single finite list for all sufficiently large $j$.

Here and below the approximations are made on the actual Jordan
polygons, taking that limit first at each fixed choice of stages.
The requirements on errors may be imposed with slack.

Here is an explicit construction. Exhaust the open time set where
both coordinates are positive by increasing finite unions of closed
intervals, each union interior to the next relative to that open
set. Use cuts on free patches at the inner endpoints, as in
P[†](#ref-straight-pairing) §1. The first union includes a
neighborhood of the chosen visit to $V$. On each successive
difference keep a fixed sufficiently late stage, so accurate
that both coordinates remain strictly positive, with uniform
margin on each fixed such difference. Require also errors tending
to zero in the later differences. At step $j$ after the first
$j$ differences use a still later stage on the remaining closed
intervals, with errors as small as desired. This gives 2 and 3.
All splices are those of P §1, at actual positions common to
the later and ancestor circuits, without introducing joins. The
choices can be made simultaneously on the two copies. Use the
exact lift at $V$ of X §3 inside the first union. The other time
portions are uniformly separated from $V$ by uniqueness, and
the first union has only finitely many gates, all missing the
visit. This proves 1.

At step $j$ use the side with the **larger maximum of $H$** as
the normalized passage $Y$, trimming it from $V$ to one such
maximum. The other full normalized passage is $Z$. One can take
the maxima on the actual paths and pass to subsequences for the
choices, times and positions. Then on these actual paths
$$
                 H(Y(1))\ge H(Z(s))\quad\text{for all }s .
                                                        \tag{1}
$$
Write $Y(0)=V$ in the first limit. Use the two short arms on
the copy of sign prescribed as follows. If the physical long
slots are $\epsilon Z,-\epsilon Y$ with $\epsilon=\pm1$, take
the short positions from the copy of sign $\epsilon\sigma$.
Both copies are available as passages with the same normalized
positions. The short stage $m$ can be taken arbitrarily late
after all the choices above. The sign choice thus does not
require changing the two long approximations.


### 3. Pins and degree

Now use $B=B(b),C=C(c)$ for the normalized short positions,
out from zero, with $C$ on the oscillating arm selected in §1.
The equations are
$$
       Z-Y=\sigma(B+C),\qquad (Z+Y)\cdot(B-C)=0 .             \tag{2}
$$
Write $u=\operatorname{dir}(Z+Y)$, $h=|Z+Y|/2$, $k=|B-C|/2$.
We may assume $h$ bounded below, $k<h/2$ and the two short
angular ranges separated off zero, throughout the tests in
the limits with exact short positions. The long variables
are $r,s$ on $Y,Z$ in that order.

We take
$$
                       0\le b\le b_*,\qquad
                       0<c_1\le c\le c_0 .
$$
First fix the local long stages of §2, in particular the ball
in 1 there. Then take $b_*$ sufficiently small, then a small
auxiliary displacement size $\delta>0$, then $c_0$ sufficiently
small. Finally take a sequence $c_1\downarrow0$ for the
specified pin of §1. This is the sequence indexed by $j$.
For each choice use §2 with its final refinement sufficiently
accurate, and then $m$ sufficiently large after all these
choices. Impose all the gate rules on the finite unions of the
stage lists. We give the pin exclusions needed in §4 now.

* If $V$ is on a listed line avoid the countable family of
  listed lines parallel to that line, including negatives.
* If $V$ is on a listed nonlinear rectangular hyperbola centered
  at zero, avoid all listed levels of its complementary pencil,
  including the two zero lines. A listed level here means the
  level containing a traced interval.

These are alternatives by the choice of $V$. Use arbitrarily
short angular turns in the selected cap on the oscillating
arm, between two occurrences of a threshold angle with
a strict excursion towards the chosen extreme between them.
One can require a fixed angular tolerance sufficiently small
for §1, and use the same small tolerance throughout. On such
a turn the relevant linear functional or centered harmonic
quadratic cannot be constant. Indeed a line not through zero
or a nonzero level branch of a centered rectangular hyperbola
meets a ray at most once, and a passage on it cannot repeat
a position by W and S. A union of lines through zero is also
impossible since the turn avoids zero. Thus we can avoid the
countably many forbidden values. We may work with the union
of both sign choices for all the exclusions.

On simultaneous roots the $s$ faces are clear by the separation
from the cuts, and the face $r=1$ is clear by (1) and the strict
increase of $H$. At the corner $r=0,c=c_1$ the first slot used
there is exactly $V$ in normalized coordinates. The displacement
from it to $Z$ makes a fixed positive angle modulo $\pi$ with
the tangent line of $K$ by §1. This is impossible by the strong
tangent, since $Z$ belongs to the corresponding normalized copy
of $K$.

Here are details covering the scalar signs, including possible
axis positions. Replace the vector displacement in (2) by
$$
        \sigma\big((1-\lambda)(B+C)+\lambda\delta v(r)\big)
                    \quad(0\le\lambda\le1),                 \tag{3}
$$
where $v$ is a unit path in the open quadrant. Choose $v(0)$ so
the signed displacement enters the same odd side with strict
tangent margin, for instance one of the separated sum directions
in §1 for the pin and another arm angle in the limiting range.
Choose $v(1)$ with $H(\sigma v(1))>0$. Use a fixed positive
lower bound $\nu$ on both coordinates throughout. The corner
and end arguments just given persist on simultaneous roots.
Indeed the scalar equation is unchanged, and the two allowed
displacement directions at the respective end stay in the
indicated open half-plane with uniform angular margin. The
vector displacement is uniformly small throughout.

On vector roots and with both long positions in the quadrant,
$$
    (Z+Y)\cdot X\ \ge\ (1-\lambda)|X|^2+
                      \lambda\delta\nu |X|\qquad (X=B,C).
                                                        \tag{4}
$$
For $\sigma=1$ use $Z+Y=2Y+(Z-Y)$, for $\sigma=-1$ use
$2Z+(Y-Z)$. With the approximation in §2 the right side loses
at most $o(1)|X|$, with coefficient as small as desired after
$c_1$ is fixed, in the exact short limit. Use this at $b=0$,
since $C$ has a fixed positive minimum norm for this choice.
The scalar is negative there. At $b=b_*$ it is positive, using
the lower bound for $B$ and taking the $C$ arm small enough
after the earlier choices. In particular for the original
equations both short positions are nonzero at all roots in
the short limit, for each fixed test. These strict clearances
persist on the actual paths at sufficiently late stages. In the
disk and end tests the tangent and angular estimates need
only be checked in the indicated limits.

Use the affine coordinate $w$ increasing from $c_1$ to $c_0$.
Prescribe minus at $w=0$, and plus at $w=1$ and $r=0$, on
boundary roots. These are disjoint prescriptions since
$r=0,w=0$ is clear. Any fourth test with these signs has
odd degree with (2). Indeed interpolate the test on the boundary
to $w-r$, then use (3) with this fourth test. All the boundary
exclusions used at the two relevant corners and on the $b,s$
faces persist. Replace the scalar by an increasing linear test
in $b$ using its two end signs. Eliminate the linear tests.
Close $Z$ by its short chord, which stays clear of the displaced
$Y$ by §2. The resulting two-dimensional degree is the
difference of the winding parities about the two displaced
ends. At $r=1$ the maximum comparison puts the displaced point
strictly outside. At $r=0$ the parity is odd by §1. The latter
computation can be made at the actual approximations despite
taking $\delta$ after the first long stage. Indeed near $V$ all
the long $Z$ positions in the polygon limit are in a narrow
double cone around $T$. The crossing between the two sides is
odd by the end signs in a time neighborhood, and there are no
other visits in a smaller disk. More explicitly fix a small
radius on the signed displacement ray at which the odd parity
is obtained on $z$ and retained on all sufficiently accurate
approximations by ordinary uniform convergence. Take the initial
stages that accurate. The entire radial interval between
$\delta$ and this radius misses the limiting $Z$ positions by
the strong tangent, so the smaller displacement has that parity
too.

Consequently for each test and all sufficiently late $m$ there
is a compact connected family of limiting roots with records,
at the fixed stages, from $c=c_1$ either to $c=c_0$ or to $r=0$.
Otherwise use clopen separation and extend the two signs to
give a fourth test with no simultaneous zero, as in X §3.
All these families have a positive cutoff by the disjoint
angular ranges and (4). We pass to subsequences of their
limits as $m\to\infty$, keeping the short times and all plane
positions. In arguing at a fixed $j$ the stages on the long
slots are fixed before this limit.


### 4. A connection to the regular end is impossible

We give the details because the local support requirement differs
from a global length bound. Use a small fixed closed ball in long
pair space about $Y=Z=V$ with no eligible long gates, as arranged
in §2. Restrict a putative family reaching $r=0$ to the component
through that member in the ball. Either it meets the pin $c=c_1$
or, by boundary bumping, it reaches the boundary of the ball.
At $r=0$ both long positions are indeed interior by the choices
of the short arms. In the ball $u$ has strict positive projections
onto all unit short directions, so with $S=|B|+|C|$,
$$
                    |B|\asymp |C|\asymp S .
$$
This holds also on the approximating families for sufficiently late
$m$ at each fixed test, since the short-limit positions stay away
from zero there. If $T$ is perpendicular to $V$ there is no
$r=0$ member at all. Indeed $D=B+C$ has projection on $V$
bounded below per unit length whereas $Z-V$ is arbitrarily close
in direction to $T$ modulo $\pi$. We now have $T$ transverse to
both $V$ and $JV$.

#### When there are mirrors

Use G and the refinement in X §2 in this ball. With only short
gates there are the following possibilities besides a single
principal assignment and constant plane positions.

1. Moving short-axis mirrors with one common perpendicular
   line for the short pair, together with their mixed parts.
   The mixed parts have the short slots on perpendicular lines,
   one this common line. Intervals varying just the long length
   at fixed short positions do not alter the short constraints.
2. Intervals varying just the long length with fixed short
   positions, by themselves or attached to a single principal
   part with the long slots on perpendicular lines.

To recall the refinement, a short-axis mirror has its line
through the short gate and the fixed short-axis symbol of X §2
records the line itself. All aligned principal connections to it
in the absence of long gates have zero short level. An interval
moving just the long length with a short gate has no two-gate
node, since two short gates reflected in its listed long line
are excluded by genericity. Its principal attachment, if present
at a zero slot on the moving axis, has zero long level and the
short positions remain on that same nonlinear level along this
interval. Intervals of pure long motion at a short tangent part
already use its short axis. These are precisely the two cases
of the no-mark proof in X §2, using also G §§5–6 for the
connections in plane tuples. In the second case with an
attachment both axes of the long pair are aligned with the
common direction and its perpendicular. In either case use
$e'$ for the common direction, with the orientation of $u$.

We claim throughout such a component
$$
 |Y-V|+|Z-V|\le M S,\qquad
           \operatorname{dist}(D,\mathbb R T)=o(S) .        \tag{5}
$$
Here $M$ is fixed and the last relative error can be made as
small as desired by decreasing the size of the short arms.
The common direction is the actual direction at some member
and is close to $V/|V|$ by the size of the ball.

In case 1, $B\cdot e'=C\cdot e'$ on every mirror using the
common short line, equal to its fixed abscissa. At least one
of the two positions is on that line also in each attached
mixed part. The abscissa is therefore comparable with $S$
throughout. On an attached mixed part the long positions,
with their actual opposite signs, are on a hyperbola with
quadratic form $(X\cdot e')^2-(X\cdot Je')^2$ in centered
coordinates. Its center is within $O(S)$ of zero by the
attachment. Thus all chords near either signed $V$ have
directions arbitrarily close to $Je'$ modulo $\pi$, by
subtracting the quadratic equations. At the $r=0$ member
$Y=V$, so comparing to an attachment of its principal
part if needed, $Y=V$ still at that attachment by strong
tangency and the chord estimate. It follows that
$e'=V/|V|+O(S)$, using comparability throughout. At all
mirrors the transverse coordinates of $Y,Z$ in this frame
are $O(S)$ by the sum and difference equations. Since
$T$ is transverse to the radial direction, both positions
are within $O(S)$ of $V$. This extends along attached
parts by the chord direction and transversality of $T$
to $Je'$. Indeed displacements from $V$ in one narrow cone
about $T$ and from an $O(S)$ neighborhood of $V$ in a
narrow cone about $Je'$ can agree only within $O(S)$
of $V$. This proves the first estimate.

In case 2 at $r=0$ we have $Y=V$. Any motion of that
position along a mirror interval is along $e'$, and its
motion on the single principal part is on a line in
direction $e'$ or $Je'$. By the two transversality
conditions it stays equal to $V$ along the interval
to attachment if necessary, then throughout the principal
part and all further such intervals. With just one
interval use its own direction. Thus $|Z-V|\le S$.
A constant projection has the same conclusion. In all
these cases strong tangency now proves the second estimate
in (5).

These estimates exclude both the ball boundary and the pin,
by smallness of the arms and the uniform margin of §1.

#### When there is one principal assignment

Take an $m$ limit of the components in the ball. If $Y$
is constant there, it is $V$ and the same two exclusions
apply. Otherwise the moving projection fixes its support on
a subsequence by W §5, or directly by the local purity
argument of P §2. It is the unique listed support through
the signed contact, so is independent of the small choices.

If it is a line, the two signed long positions are locally
on the corresponding lines by the choice in §1. Indeed the
moving interval gives a germ there, and freeness implies
a traversal by the excursion. Its matched copy gives a
germ at the opposite position too. Take the ball inside
these neighborhoods. Then $D$ is parallel to $T$ in the
limit throughout the ball, excluding the pin. A mixed
assignment with long positions on perpendicular lines
cannot reach the ball boundary since their variations
are bounded by the variation of their sum in actual
signs. A parallel assignment has no attachment and
persists throughout the full family by G.

If the support is nonlinear it contains both signed long
positions. Since one is the specified contact and the
other arbitrarily close to its negative, it must contain
both signs of that contact for all sufficiently small arms.
Thus it is centered at zero by the intersection exclusions.
The complementary short level cannot attach to a mirror,
since that would require a short slot exactly zero, which
is excluded throughout this test for sufficiently late $m$
by (4). Again the assignment persists throughout the full
family. In these persistence statements the nonconstant
component in the ball fixes the assignment on the actual
fixed stages of a subsequence, using G's agreement at
nodes. For the parallel case a nonconstant principal
piece is genuinely in that geometry. In the nonlinear
case even a mixed assignment on the centered support
would require the forbidden zero short position for any
attachment.

In either persistent case pass to an $m$ limit of the
full families. The $C$ position must move or else its
time is fixed by absence of pauses, giving the excluded
corner $r=0,c=c_1$. Thus its own support is fixed after
a subsequence. It puts the selected pin on one of the
excluded lines parallel to $T$ or on a listed level of
the complementary pencil, impossible by §3. This proves
the assertion on the regular end.


### 5. Moving to zero

There remain connected families joining $c=c_0$ to $c=c_1$.
Take $j\to\infty$ and at each step $m$ sufficiently large
after the final long refinement. Take all short errors tending
to zero. In any limit the long positions are in the closed
quadrant by §2, although the long arcs need not agree
exactly with $z$. Thus (4) with $\lambda=0$ holds in the limit.
At $c=c_0$ both short positions stay bounded away from zero,
and at $c=c_1$ both tend to zero. Write $S=|B|+|C|$ as above.

An unmarked crossing between such limits is impossible.
Here a mark means a long gate with both actual long slots on
its listed line, as in X §2. Indeed the unmarked description
of that section puts the short arcs on single supports or on
a tree consisting of a bounded trunk with perpendicular
segments. In the limit each nonconstant short projection
approaching zero and a positive distance is traversed on
a whole initial parameter interval. In the line and tree
cases it begins on a straight ray. For the tree use the
unique simple connection and no repeated interval as in X.
On a nonlinear conic it has a limiting tangent ray, since
a moving limiting projection fixes the support by W §5.
All these alternatives are impossible on the oscillating
$C$ arm. This argument works just as well for a single
principal assignment without the unmarked hypothesis.

Thus we can take the families in the network case, with
a converging sequence of common directions $e_j\to e$.
A mark always has actual direction $u=e_j$ by G and
P §2, with the convention $u=\operatorname{dir}(Z+Y)$.
The limiting direction is interior to the quadrant. Indeed
it occurs as an actual direction in the family, so belongs
to the quadrant in the limit. If it is an edge, then at
any limiting tuple of this direction both normalized long
positions are on that edge. The short positions must both
be on it since their sum is parallel to the edge and they
are in the quadrant. Equal projections and angular separation
then force both short positions zero. For any fixed small
$\rho>0$, the members with $S\ge\rho$ therefore have no
marks for all late $j$. Take connected crossings from the
first pin $c_0$ to $S=\rho$ in this range by boundary
bumping and let $\rho$ decrease slowly. This gives the
excluded unmarked crossing.

By property 3 of §2 only a fixed finite list of long gates
can be used at marks for all sufficiently small $S$, at
late $j$. Indeed the directions of both normalized long
positions are then close to $e$, since they are away from
zero, close to each other and their sum has direction $e_j$
there. Each gate is on at most one listed line. Take $t>0$
so small that at $S\le t$ only lines through zero on this
finite list can carry a mark, since the midpoint is within
$S/2$ of zero. Also take $t$ smaller than the first-pin
lower bound on $S$. In the region $S\le t$ take a connected
part from the $c_1$ witness up to $S=t$ by boundary bumping.
We can assume that there are marks in these parts, since
otherwise the unmarked argument applies. All such marks are
on one fixed radial line $L$ with direction $e$, after
subsequences. Indeed their directions are $e_j$ in each
family and the list is finite.

There are marked witnesses in these parts with $S\to0$
and other marked witnesses with $S$ bounded below, after
subsequences. Otherwise use connected crossings from the
small end to a fixed positive $S$ below the lowest marked
level, or from just above the highest marked level to $t$
if that highest level tends to zero. These would give an
unmarked crossing. Thus the two short times at the first
marked witnesses tend to zero and at the second they stay
bounded below, by (4), compactness and the absence of
another zero.

### 6. The reflected arms

We verify that the whole sufficiently short $B$ arc is in
the reflection of the $C$ arc in $L$, and conversely. This
uses the unmarked bridge calculation of P §2. The only
comparison needed there is for limits of unmarked subfamilies
in these same networks. For clarity both stage limits here
have exact short passages, with no further splices on those
passages.

Take a limit of the compact sets of marked members of the
last connected parts in §5, keeping plane positions and
short times. At every such limit $C=R_L B$. Suppose a
small positive $B$ time $b'$ between the two limiting
marked witness times above has its position missing the
reflection of the full compact $C$ arm. Then the limiting
marks split into two disjoint nonempty compact classes
by the sides of $b'$. Take connected unmarked crossings
between shrinking closed neighborhoods of the two classes
on the approximating continua, letting the neighborhoods
shrink sufficiently slowly. Indeed at each fixed tolerance
all marks are in their interiors for sufficiently late
stages, and the crossing exists by clopen separation on
the complement of the interiors. A limiting bridge has
marked end tuples from the two classes, and its projected
$B$ times contain $b'$.

By X §2 and the aligned descriptions in P §2 either the short
pair is fixed, or both end pairs are on the vertical trunk
perpendicular to $L$ in a tree or a perpendicular assignment,
or they are on one nonlinear short level of a mixed
assignment. In the trunk cases the simple intervals of
the two slots between the marked ends are reflections in
$L$, because the reflection preserves the trunk. In the
nonlinear case the short support is fixed by any nontrivial
movement. It is invariant under reflection in $L$. In fact
the long pair is on perpendicular lines with one parallel
to $L$, and at the marked ends its actual direction is
parallel to $L$, so the frame center has the transverse
coordinate of $L$. The short hyperbola has this line as
an axis of symmetry, as in P §2. The intervals on the
branches between the marked ends are again reflections.

In every case the whole $B$ passage between these particular
times follows the simple interval between the indicated
positions. These are passages on the walk, injective on a
single support or tree as in X §2. A fixed position could
not span different times. Thus $B(b')$ has a reflected
position in the $C$ projection, a contradiction. Reversing
the roles proves the other inclusion.

Since positions sufficiently near zero on either compact
arm can occur only near its initial time, the two inclusions
give equality of physical germs after reflection. A radial
line $L$ of long marks carries a genuine straight trace by
the gate rules. Taking limiting directions now gives the
claimed congruence. In particular the two intervals must
both have positive length and the reflecting direction is
strictly between them.

<a id="descents" name="descents"></a>

## D. Ordered descents on a reflected pair of arms

Continue [separated ranges](#separation), abbreviated O.
Use its compact locally connected setting and conventions, in particular
the walk of W and the positive-family theorem G. Whenever W §5
is used for stabilization of a support of positive limiting
diameter, the local purity proof of P[†](#ref-straight-pairing)
§2 is also available, including at fixed long stages. Indeed
a nontrivial connected limit of supported projections contains
a free graph interval by C Theorems 5–6. In a sufficiently small
neighborhood of an inner point the approximating projections
all contain the same smaller interval by connectedness and
confinement to this graph, fixing their support. We also use

* angular bands[†](#ref-angular-bands), abbreviated AB,
* uniform sectors[†](#ref-uniform-sectors), abbreviated US,
* thin crossings[†](#ref-thin-crossings), abbreviated T.

Let $z,-z$ be the matched excursions, and use the conclusion of O.
Take the horizontal direction along the reflection axis, $y$ positive
toward the upper arm, and write the initial and reversed terminal
arms from zero as $B(b),C(c)$, after any reversal needed. The limiting
angle intervals are
$$
                  [\alpha,\beta],\qquad[-\beta,-\alpha],
             \qquad 0\le\alpha<\beta\le\pi/4 .              \tag{1}
$$
The two physical germs agree as sets after reflection. We do not
assume agreement of their parametrizations, even up to order.
When $\alpha=0$ assume that on sufficiently short punctured
arms the upper and lower angles are strictly positive and strictly
negative respectively. In this case O itself applies with this
minor modification. At each fixed pair of positive pin times the
pinned arm between them stays strictly on its own side, so the
positive cutoff in O §3 still holds by compactness. At the edge
test of O §5 the intervals have no common quadrant edge. Everything
else in O §§1–6 uses the same choices, with
$W(0,0;\theta)$ horizontal and $W(\beta,-\beta;\theta)$ strictly
below horizontal at an interior upper contact.

All of $z$ is in a closed quadrant $Q$ containing these intervals.
Use $p_\theta=(\cos\theta,\sin\theta)$ and write $\theta$ also for
the angle of a position.

**Proposition.** We can name one of the arms upper so that for
each fixed $\eta>0$, some $\rho>0$ and sufficiently short initial upper arm,
$$
          s<t,\quad \theta(B(s))\ge\theta(B(t))+\eta
                      \quad\Longrightarrow\quad
                           |B(s)|\le(1-\rho)|B(t)| .               \tag{2}
$$

We will also need the following strengthening in the case
$\alpha=0$. For each fixed $c>0$, on a sufficiently short arm,
$$
         s<t,\quad |B(s)|\ge c|B(t)|
              \quad\Longrightarrow\quad
                      \theta(B(s))\le M_c\theta(B(t)).     \tag{2a}
$$

The proof has three steps. A comparison with two pins on the
opposite arm controls a scalar coordinate at regular crossings,
apart from at most one radial direction. A genuine slit chart
removes the possible downward crossings on that ray when comparing
a higher angle with a later lower one. Finally a separate argument
controls a possible angular edge, where the regular-crossing
information from AB would otherwise apply only on compact angular
subintervals.

### 1. Regular crossings

Use
$$
           U=x^k y,\qquad \tan^2\alpha<k<\tan^2\beta ,
$$
on the upper arm. On the lower arm use the same convention after
reflection, when studying it as the upper arm. In polar coordinates
$U=r^{k+1}F(\theta)$ with $F(\theta)=\cos^k\theta\sin\theta$
strictly increasing on a neighborhood of $[\alpha,\beta]$ and
positive at the small nonzero positions used.
The tangent field of $U$ is $(x,-ky)$, oriented to the right. Its
directions belong to the interior of $Q$ for angles of either upper
arm sufficiently close to its limiting range.

We use the following regular visits, in a sufficiently small initial
upper arm and strictly inside $Q$.

1. Both normalized long copies use the visit uniquely, and at
   either sign its position is off the gates and off intersections
   of distinct listed supports, including negatives. Require the
   line purity or absence of germs of O §1. At a radial tangent
   exclude also tangencies of listed nonlinear supports with rays
   from zero, countably many positions.
2. At both signs use the strong tangent or the alternative of US §1
   where the stage supports avoid a whole closed double cone
   containing $Q$ and $-Q$ in its interior, as seen from the
   position. When a strong tangent is present require it transverse
   to the tangent field of $U$.
3. The two sides of the visit have strict opposite $U$ signs relative
   to the contact value, throughout sufficiently small one-sided
   intervals. In the strong tangent case this gives opposite tangent
   half-lines. Give the visit sign $+$ for increase, $-$ for decrease,
   in the time going out from zero.

If either stage-support alternative in 2 uses the avoided cone, we
may use its consequence for the actual excursion at both signs.
All its secants from the position stay away from $Q,-Q$. A strong
tangent in the other copy must then have that same separation.
We call a regular visit radial when the tangent is radial, and
nonradial otherwise.

By AB and US §1 these conditions hold at **every** hit of almost
every $U$ level in compact angular bands strictly inside the angular
range of $z$, within the punctured disk there. To check the change
from a linear height to $U$, work on compact sets off zero. The
Lipschitz tours in double length[†](#ref-double-length) and the
one-dimensional area formula omit the levels of positions where
the strong tangent is tangent to $U$. On each of the exceptional
lines use density points and the same formula on the line. Omit
also the levels of the null position exceptions and the countable
local extreme values. At every remaining hit the secant exclusion
or transversality gives isolation in that level near the visit,
hence the two strict signs. Use the argument for both copies.

Fix $k$ with the following additional choice. In every open
subinterval of $(\alpha,\beta)$ we have arbitrarily early
nonradial regular visits with **strong tangents** and with angles
in that subinterval, on each arm in its own upper convention.
Indeed use countably many choices in the proof of O §1 in
arbitrarily early compact angular crossings, before imposing
transversality to $U$. At each chosen position at most one $k$
is forbidden. Crossing with the two opposite tangent half-lines
then gives the required sign.

### 2. The comparison of signs

We claim that on a sufficiently short upper arm there is one common
sign for all regular visits, with a possible exception at radial
visits on **one ray**. This claim holds for either naming of the
arms. We detail the argument to account for radial tangents and
a quadrant edge anywhere on the long interval.

#### Two visits including a nonradial one

Use two regular visits with opposite signs, one nonradial. Suppose
their positions are not together on one listed line or centered
listed rectangular hyperbola. At either end, with projection
direction $p_\theta$ along that position, the two extreme
equal-projection sums of O §1 satisfy
$$
    \arg W(\beta,-\beta;\theta)<
        \arg(\cos\theta,-k\sin\theta)<
                 \arg W(\alpha,-\alpha;\theta).
$$
Indeed the slopes of the outer two are $-\tan^2\zeta\tan\theta$
with $\zeta=\beta,\alpha$ respectively. By monotonicity in the
short angles, pinning **the lower arm** near $-\beta$ forces the
sum direction below the middle field, and pinning it near $-\alpha$
forces it above. These statements have strict slack throughout a
sufficiently small neighborhood of the given end and for all
sufficiently short arms. Here the angle of the long end is strictly
positive and both projections at that end have strict margins.
Thus one pin choice preserves the determinant sign against the
oriented tangent, with slack for all possible sums. This sign
is opposite to the sign of the crossing, using
$\det(T,(x,-ky))=-x^{1-k}\nabla U\cdot T$.
In the avoided-cone case all sums work. The two one-sided
secants are in the two opposite sectors complementary to the
avoided double cone, by their strict $U$ signs, so the same
oriented sign is obtained by straightening in these sectors.
At a radial end always use
the pin near $-\beta$.

Take $Y$ between the two visits, $Z$ the matching passage extended
a little at both ends, both normalized. Use physical signs $-Y,Z$
and the equations of O §3 with $\sigma=1$. Fix the local long stages
as in O §2, with the two exact end visits on $Y$. Use O §2's
refinements near the axes after choosing the pins. Keep the entire
long interval sufficiently close to the upper arm that all
directions of $Z+Y$ at roots have angles bounded strictly above
zero. Choose $b_*$ sufficiently small, then the larger $C$ pin
time $c_0$, then $c_1\downarrow0$, and use the short stages $m$
arbitrarily late at each step. For a nonradial end impose the
listed pin exclusions of O §3 at its assigned pin. If one end is
radial assign it $c_1$. Either end can be used first in the $Y$
parametrization, reversing the determinant signs together if needed.

For completeness use $r$ increasing along $Y$ from the end assigned
$c_1$ to that assigned $c_0$, and $w$ increasing from $c_1$ to
$c_0$. Give the fourth test signs
$$
           +\quad(r=0\text{ or }w=1),\qquad
           -\quad(r=1\text{ or }w=0).
$$
The conflicting corners are clear by the determinant choices and
strong tangents or avoided cones at the exact visits. Interpolate
the test to $w-r$, use the displacement homotopy of O §3 with
an open-quadrant vector field between the two selected directions,
and eliminate the scalar and fourth tests. The $b,s$ clearances
are those of O §3. For the extended $Z$ ends use uniqueness and
the two strict opposite secant cones, as in US §2. The remaining
two-dimensional count is
[B](../compact/branching.md) VI §9, odd by
the opposite signs. In using this count one first keeps the degree
at a small fixed reference displacement by uniform approximation
of the repeated passage. The degree continues to any smaller
displacement by boundary clearance, using the exact end visits and
the secant exclusions on the limiting stages. This is as in US §2,
now with the vector field allowed to vary as in B.

Consequently a positive connected family at the fixed stages joins
two faces of opposite sign, including all component records. A
connection from a nonradial end to its assigned pin is excluded
exactly by O §4. In the avoided-cone case there is no end contact
at all. The same local argument excludes a connection between
the two $r$ ends, since the only assignments that can exit the
nonradial end ball are persistent parallel or centered nonlinear
assignments. These would put both end visits on that same listed
support. The two balls may be made disjoint. A pin-to-pin connection
along a sequence $c_1\downarrow0$ is excluded by O §§5–6. Indeed
its radial long line would have direction strictly above the
horizontal whereas the unique reflecting direction for the two
limiting intervals is horizontal. All uses of O take $m\to\infty$
first at each test, and use arbitrarily accurate final long
refinements after the pins where needed.

This already proves coherence on nonradial visits. If both signs
occur arbitrarily early there, one could take two such visits not
on a common support. Otherwise fixing one visit of each sign forces
all such visits of either sign onto the one common support by
condition 1, impossible by the choice of $k$ and the angular
variation arbitrarily close to zero. In particular no single
line or centered nonlinear level can contain the selected contacts
near zero.

#### A radial visit

Use a wrong-sign radial visit $V$ and a nonradial one of the
common sign not on the same support, on the small arm just chosen.
The only remaining connection is from $r=0$ at $V$ to its assigned
pin $c_1$. For any small prescribed closed direction window about
$V/|V|$, interior to $Q$, we claim this connection must use a
network whose common direction belongs to the window. As usual it
suffices to establish the claim for sufficiently late short stages.

Take a small fixed closed ball about $(Y,Z)=(V,V)$ avoiding both
long gate lists, with all actual directions in the interior of
the chosen window. Use the component in this ball through the end
contact. It reaches the pin or the ball boundary. If the claim
fails this component is principal or constant in plane positions,
by G and S §4 off a common direction. Pass to the $m$ limit at the
fixed test. If $Y$ is constant, then $Y=V$ and $Z-V=B+C$ is in an
arbitrarily narrow radial cone modulo sign, excluding both exits.
Otherwise its movement fixes its listed support, necessarily a
line through zero by tangency and the exclusions at the radial
visit. Both normalized slots are locally on this same line by
purity and matching, taking the ball accordingly. This excludes
the pin. To reach the boundary **both** must move in the limit
since their difference is uniformly small. The principal assignment
cannot put these two movements on one and the same line. A
parallel assignment uses distinct lines for opposite slots, and
a perpendicular assignment uses perpendicular ones. This proves
the claim.

If wrong-sign radial visits occur at two distinct angles, choose
disjoint sufficiently small windows about them, with no pair of
directions perpendicular across the windows. Carry out the two
comparisons above with a common $c_1$ near $-\beta$, taking the
admissible cap small enough for both and fixing the two larger pins
first. Before choosing the short arms make the long stages locally
fixed in slightly enlarged windows as in O §2. For all sufficiently
short arms, any long mark in either of the networks is on a
line through zero. In fact its direction is the common direction,
the individual normalized slots are close to it, and the eligible
long lists there are finite. This gives the assertion by the
midpoint bound as in O §5.

No mark is possible on a sufficiently small common angular cap
of $C$ near $-\beta$. At such a mark the common angle would be
the mean of the two short angles, arbitrarily close to zero or
smaller, whereas our windows stay strictly positive. The same
holds at the fixed stages for sufficiently late $m$, by compactness
at each test. Further an $r=0$ contact in either comparison needs
$C$ outside this cap by radial tangency. Thus for one sufficiently
late common $c_1$ both families cross a common nondegenerate time
interval $[c_1,c_2]$ inside the cap, using a smaller cap for the
pin itself. Take $c_2$ before the first exit and before the two
larger pins. Take connected crossings over this interval confined
to it, with no marks, and pass to $m$ limits.

The aligned bridge description of P[†](#ref-straight-pairing) §2
applies to each such crossing, taking limits also of the common
directions. The same nonconstant $C$ passage is on either a
rectangular hyperbola with symmetry axes in the given direction
and its perpendicular, or at most three segments parallel or
perpendicular to the direction. The symmetry assertion in the
mixed case follows because the long slots use perpendicular
lines in these directions. These two descriptions for disjoint
windows with no perpendicular coincidences cannot share a
nontrivial passage. This proves the claim of at most one wrong
radial direction.

### 3. A chart on either side of a prescribed ray

Here is a one-chart version of US §2. Write $q=p_\psi$ and take
a component of
$$
                         g(z)=-Jq\cdot z>0
$$
with all its interior positions making acute angles with $q$.
Suppose it contains a visit $V$ with strong tangents transverse
to $q$, using opposite tangent half-lines before and after the
visit, unique on the two copies and off the gate lists. Then in
both open slit sectors about $q$
$$
            0<|m|<r_0,\qquad 0<\pm(\arg m-\psi)<\delta_0
$$
there is a genuine long chart for one sign of the midpoint, that
is, with target either $m$ or $-m$. The sign can be taken the
same for both sectors. Orient the long directions toward $q$.
All are strictly below $q$, and their products with $q$ have a
strict positive lower bound. These bounds and the positive lower
bound for chord length are uniform, as is availability on compact
subsets in the convention of US. A single subsequence suffices.

Indeed close the component by the chord on the line of $q$. Use
one sign $\sigma$ so that a displacement $\sigma q$ at $V$ enters
the odd side. For the exterior end maximize
$$
                       H=g+\sigma\epsilon q\cdot X
$$
for small fixed $\epsilon>0$. The maximum is strictly above the
closing chord values. The time intervals from $V$ to any visit
sufficiently near the maximum stay in a compact part of the open
component, hence both angular margins hold there. Use long passages
trimmed near the two ends of the component and close the full one
by a chord at small $g$. Take sufficiently late fixed stages on
the two copies with exact lifts at $V$. Adjust all joins as in
US §2 for the axis $q$, before taking maxima. These adjustments
are away from the visits at $V$ and may be arbitrarily small.
Take the side of larger actual maximum as $Y$, from the contact
at $V$ to that maximum, and the other full passage as $Z$, as in
O §2. Use a subsequence for all choices. Then
$$
                          Z-Y=2\sigma m
$$
has odd degree. This follows by the two winding parities, using
strong tangency at $V$ to retain the odd parity all the way
down to zero displacement with zero omitted, as in O §3. The
exterior parity follows from strict increase of $H$ for shifts
in the chosen directions. The sign of the physical midpoint also
depends on which copy was used as $Z$. The adjustable joins miss
these roots by US §2 after decreasing $r_0,\delta_0$. Thus this
is a genuine chart on each sector, splitting into genuine pieces
as there if desired.

We give the uses of this construction.

* For any $\psi$ in $[\alpha,\beta]$ not the upper quadrant
  edge there is such a chart. Use a component containing an
  initial portion of the lower arm. Positivity against $q$
  throughout its interior is automatic.
* If both $\pm\beta$ are global extreme angles of $z$, we can
  name an upper arm for which such a chart exists at $\psi=\beta$,
  even in a right angle. If $\beta<\pi/4$ there is no issue.
  For $\beta=\pi/4$, if one of the extreme angles is hit
  arbitrarily close to an end, name its arm upper and use a
  small component between such hits containing an interior
  angular crossing of that arm. Otherwise, if either is hit in
  the interior of the full excursion, name the extreme first
  encountered from one end the upper extreme. Use the component
  from that end until the hit. It avoids the perpendicular
  direction in its interior. If neither is hit use the entire
  component. Naming the extreme upper includes reflecting the
  entire configuration and interchanging the two arm names as
  needed. The end providing the long passage may be either of
  the two arms.

Here is justification of the transverse crossing required in
these applications. In each case we may use arbitrary small-scale
angular sweeps on one arm in an open angular interval strictly
inside its limiting range. In the case of accumulating hits we
can take the component after the choice of that sweep. In the
upper convention for that arm choose an interval where $q$ is
neither radial nor parallel to the tangent field of $U$, with
the relative signs fixed. This excludes at most finitely many
angles, also if $q$ is reflected in changing convention. At
almost every angular level in such a sweep the relevant crossings
can be taken with strong tangents not radial, on both copies,
as in O §1 on a smaller angular interval with finite-length
neighborhoods. We may use a rising and falling sweep over one
such smaller interval, by the same finite-cover argument for the
two compact passages simultaneously. If all such tangents are
parallel to $q$, increasing and decreasing crossings give opposite
regular signs for $U$, by the choice of the interval. This
contradicts §2 on that arm. Thus a strong transverse crossing
exists. For accumulating extreme hits it suffices to use one
sweep of each sense on the arm, even in different components,
then the component containing the selected visit.

### 4. Removing the radial exception

Consider a sufficiently short upper arm on which the regular
crossing information applies at almost every $U$ level, at
every hit, except possibly on the ray $\theta=\beta$ when it is
a global maximum angle. We will also apply the argument on a
closed angular band strictly below $\beta$, without this last
exception. Orient time so that the common sign of §2 is positive,
reversing if necessary. Thus $U$ is nondecreasing on each
interval off the exceptional rays. Otherwise an intermediate
level with all its crossings regular would have to cross
downwards. There is at most one exceptional ray from §2, and
we can assume its angle belongs to $[\alpha,\beta]$ by shortening
the upper arm. At each exceptional ray assume the availability
of the chart of §3. Keep the whole arm inside the necessary small
disk.

We prove
$$
           s<t,\quad\theta(s)>\theta(t)
                    \quad\Longrightarrow\quad U(s)\le U(t).
                                                            \tag{3}
$$
For a closed angular band this is asserted when the whole passage
between the two times stays in the band.

#### A local property of an inward traversal

Let $[a,d]$ be a maximal inward radial traversal on an exceptional
ray of angle $\psi$, away from zero, on which $U$ strictly decreases.
Consider a time neighborhood containing no other exceptional
direction. We claim that immediately before $a$ the angle is
strictly **below** $\psi$, and immediately after $d$ it is strictly
**above** $\psi$, whenever the time side in question is available.
Use maximality relative to the time interval in which we work.

First there is an open off-ray interval immediately before $a$.
Otherwise there are arbitrarily close preceding times on the ray.
All such values have $U\ge U(a)$, by S for the interior of the
inward traversal. If some are strictly larger, $K$ contains an
interval on this ray immediately outside the starting position.
Indeed from a nearby such time to $a$, every intermediate level
is attained on the ray, by first downward passage and
nondecrease on each off-ray component. By C Theorem 5 a short
punctured interval immediately outside is pure. Thus the close
preceding hits strictly outside cannot accumulate at $a$ unless
the radial traversal extends. More explicitly the preimage of
that pure punctured interval is open, and near $a$ its components
cannot end except at the starting position. A component with
both ends there would give a return on a line. If all sufficiently
close preceding hits have $U=U(a)$, any intervening off-ray
excursion has constant $U$ by nondecrease. A nontrivial return
on that level graph is impossible, and so is a pause. This proves
the assertion. The proof after $d$ uses the same argument with
values strictly smaller.

On the preceding interval $U\le U(a)$. Suppose the angle were
above $\psi$. Use coordinates $X=x'q+y'Jq$, $q=p_\psi$,
and let $R=|z(a)|$. Then $y'>0$ and $x'<R$ sufficiently near
$a$, by strict increase of $F$. Against *every* direction of
the chart in §3 the displacement $X-Rq$ is strictly negative.
Choose $X$ this close to the start. A short genuine straight
trace from $Rq$ inward, available by C Theorem 5, has its other
end strictly below $X$ in all those projections. Its existence
and length are fixed before choosing $X$. All midpoints of
$X$ with this trace are in the open slit sector near the ray,
using the appropriate overall sign. Thus the genuine bracketing
test of T §2 gives a positive rhombus, impossible. For the
opposite sign one uses the matched copy of the traversal,
also admitting a short genuine straight trace. After $d$, if
the angle were below $\psi$, then $U\ge U(d)$ gives $x'>|z(d)|$
near $d$. For this last inequality one may also use
$\nabla U\cdot Jq>0$ near the end. Bracketing against the trace
outward from $z(d)$ gives the same contradiction.

#### From traversals to (3)

Here is the level detail when the exceptional rays were obtained
without a global length bound. Except for a null set of levels,
a downward passage of a level must occur on an actual inward
radial traversal on one of the exceptional rays. Indeed localize
in rational time intervals meeting at most one exceptional ray.
For any two times in such an interval with decreasing $U$ all
intermediate levels occur on that ray, by nondecrease off it.
These intervals of ray values are in $K$. Omit the finitely
many failures of interior purity for each such interval with
rational ends, and the countable local extreme values. Any
downward crossing, for example the first hit from strictly above,
is now in a pure radial interval by using nearby rational times
with strict signs. An immediate crossing on a line must be a
traversal, by absence of pauses and repeated subarcs. This
argument also applies if the passage ends in the chosen band,
using only its time interval.

If $\beta$ is an exceptional global maximum, no such traversal
on it can make an interior downward crossing: the exit angle
would have to be higher. For this assertion use the whole
short arm, keeping the times under comparison strictly interior
to it. An inward traversal ending at a terminal time of the
arm can be avoided by further shortening the arm past its start,
since the angular range oscillates arbitrarily near zero. The
same applies with time reversed. Thus locally throughout the
shortened arm $U$ is nondecreasing off at most the one exceptional
ray from §2.

Suppose (3) fails. Take an intermediate level $h$ as above.
It crosses downward on the remaining exceptional ray, say at
angle $\psi$. This happens just once by S, so before that hit
$U\ge h$ back to $s$ and after it $U\le h$ up to $t$.
Take the maximal inward traversal $[a,d]$ through the hit
relative to $[s,t]$. If $\theta(s)>\psi$, then $s<a$ and
immediately before $a$ the angle is below $\psi$. Take the last
preceding time $c$ on this ray. On $(c,a)$ the angle stays below,
so $U$ is nondecreasing there. It increases strictly between the
two ends, since a constant $U$ on a returning passage is impossible.
Thus $h\le U(c)<U(a)$, repeating an interior position of the
traversal. Otherwise $\theta(t)<\psi$, and we use the next hit
of $\psi$ after $d$, since immediately after $d$ the angle is
above. The resulting value lies strictly above $U(d)$ and at
most $h$, again impossible by S. This proves (3).

### 5. Filling the outer angles

If one of $\beta,-\beta$ belongs to the interior of the angular
range of all of $z$, name that one upper. Then §1 applies on a
full neighborhood of $[\alpha,\beta]$ for small enough positions.
Use (3). The orientation there must be the one from zero, since
otherwise a fixed upper position would have $U$ no larger than
the values at arbitrarily early positions of lower angle. This
is impossible since $U$ tends to zero at the start. Now (2)
follows immediately, since the fixed angle gap gives a uniform
strict ratio for the values of $F$.

It remains that $\pm\beta$ are the global extremes. Make the
choice of upper arm in §3 for the chart at $\beta$. Write on the
upper arm
$$
                  g=r\sin(\beta-\theta),\qquad
                  h=r\sin(\beta+\theta).
$$
Here $g\ge0$, and $h$ is $g$ on the reflected position.

#### Two strict peaks

Suppose $g$ is not nondecreasing on any initial upper arm and
its counterpart $g$ on the lower arm, still measured from the
**upper** ray, is not nondecreasing on any initial lower arm.
One can then take a compact passage on each arm from a positive
level of $g$ back to that level, strictly above it inside. Use
the start at zero and a subsequent drop. Choose the passages
close enough to zero to be in the two disjoint angular ranges
enlarged slightly, say upper angles $>\alpha/2$ and lower
angles $<-\alpha/2$. When $\alpha=0$ use the strict inequalities
and compactness of the selected passages for a fixed separation.

Apply AB §§1–3 to these two passages with shift direction near
$p_\beta$. Here are the details of this application. On each
passage close by its straight chord of constant $g$. Use AB §1
with transverse coordinate $g$ minus that level. There is a
disk of odd parity at a strictly positive adjusted height by a
free arc inside the passage. First contact along the shift from
its center, and the maximizing contact for
$g-\epsilon p_\beta\cdot X$, give opposite parities after the
small backwards shift, uniformly for directions close to
$p_\beta$. The midpoint tests thus have positive lower bounds
on long length. Their direction ranges are separated from each
other by the two chosen angular ranges. For each fixed target
of angle strictly below $\beta$ and sufficiently close to it
these directions are strictly inside $Q$, using that the shift
itself is interior as in AB §1. Both directions can be below
the shift angle. This makes no difference to AB §§2–3 and
§§5–6, or US §1: the two separated direction windows inside
$Q$ are all that is needed. In particular at an exceptional
midline one of the windows avoids both a prescribed line
direction and its perpendicular. The tests work at either
sign of the target by interchanging the two copies.

Consequently the regular level information of §1 applies up
to the outer ray, with only that ray omitted. Use the ordinary
AB result on the remaining compact band away from the edge.
Again (3) and the forced orientation give (2).

#### One monotone height

If $g$ on the lower arm is nondecreasing near zero, that
passage is a simple arc. A return would be along one straight
level, impossible. The upper arm reflected into it follows the
same order on a sufficiently short interval, by equality of
physical germs, continuity and no repeated subarc. Thus $h$
is nondecreasing on the upper arm. This gives (2) directly
because $\sin(\beta+\theta)$ is strictly increasing on the
range in question with a strict ratio for a fixed angle gap,
including when $2\beta=\pi/2$.

Suppose instead that $g$ on the upper arm is nondecreasing.
The regular sign on this arm must be positive. Take any
angular rise through an interior band. On a compact crossing
between its two bounding angles the radius at the second
angle must exceed the one at the first, by monotonicity of
$g$. More precisely at a regular nonradial increasing crossing
in that band $U$ crosses upward, since $r=g/\sin(\beta-\theta)$
and $F$ is increasing. Such crossings with strong tangents
exist as in §3, choosing angles with nonzero angular derivative
in the arclength parametrization. The two one-sided strict
angular signs give the assertion about $U$ directly.

Fix $\eta>0$ for (2), and let $\gamma=\beta-\epsilon$ with
$\epsilon>0$ small compared with $\eta$. On a sufficiently
short upper arm we have (3) for all passages staying below
or at $\gamma$, by the compact-band form. At any angle
strictly below $\beta$ repeated hits have nondecreasing $U$
by monotonicity of $g$. Hence (3) holds also for a net
decrease of angle starting at or below $\gamma$, by taking
the last hit of the starting angle before the end.

The fixed gap and (3) already give the strict ratio for starting
angles no greater than $\gamma$. For the other starting angles,
suppose $r(s)>(1-\rho)r(t)$, with $\theta(s)>\gamma$ and
$\theta(t)\le\beta-\eta$. Let $d$ be the last hit of
$\gamma$ before $t$. Then $U(d)\le U(t)$. By the strict
increase of $F$, for all sufficiently small $\epsilon$
we have
$$
                r(d)\le (1-2\lambda) r(t)
                        \le (1-\lambda)r(s)
$$
for a fixed $\lambda>0$ depending on $\eta$, taking $\rho$ small compared with $\lambda$.
Throughout the entire prefix up to $d$,
$$
                  0\le g\le r(d)\sin\epsilon.
$$
Use the coordinates $x'=p_\beta\cdot z$ and transverse
coordinate $g$. Before and after time $s$ there are two
disjoint crossings of a slab of $x'$ values strictly between
$(1-\lambda)r(s)$ and $r(s)\cos\epsilon$, of width comparable
with $\lambda r(s)$, using the initial zero. Both stay
in the indicated thin strip. This contradicts T using the
genuine chart at $\beta$ from §3. To apply T literally,
choose a width $R$ which is a sufficiently small fixed
fraction of $\lambda r(s)$ and translate the abscissa so the
slab is $[R,2R]$. The slightly enlarged rectangle is in
the open slit sector for the chart after decreasing the
strip parameter of T, and the width-to-height condition is
met for all sufficiently small $\epsilon$. Use the matched
negative passages if that is the available sign. This proves
(2) in the final case.

#### Further consequences

The common sign of §2 is positive on the upper arm in all cases.
In the cases of (3) on the whole tail and the case of monotone
$g$ this was already proved. For monotone $h$ use an increasing
angular crossing as for $g$ and observe that
$$
             U=h^{1+k}\,\frac{F(\theta)}
                                     {\sin^{1+k}(\beta+\theta)}
$$
increases strictly in angle at fixed $h$ in the small arm.
Indeed $(\log F)'/(1+k)=\cot(\theta+\arctan(k\tan\theta))$
is greater than $\cot(\beta+\theta)$ there.
Thus for either monotone height we can use (3) up to any fixed
$\gamma<\beta$, and take the last hit of the starting angle
to compare whenever the starting angle is no greater than
$\gamma$. Repeated hits of this angle have nondecreasing $U$
by monotonicity of the given height.

Suppose $\alpha=0$. Whenever (3) applies, (2a) is immediate
by $F(\theta)\asymp\theta$. In either monotone case, if (2a)
fails along arms shrinking to zero, then along a subsequence
$\theta(t)\to0$ and $\theta(s)>\gamma$ for a fixed
$0<\gamma<\beta$. Use the last hit $d$ of $\gamma$ before
$t$, so that $U(d)\le U(t)$ and $r(d)=o(r(t))=o(r(s))$.
For monotone $h$ this is impossible by $h(s)\le h(d)$ and
$h\asymp r$. For monotone $g$, the entire prefix to $d$
has $0\le g\le r(d)=o(r(s))$. It gives two thin crossings
on opposite sides of $s$, again impossible by T.
This proves (2a).

<a id="turn" name="turn"></a>

## The final turn. No separated oscillation on a matched pair

Use [O](#separation) and [D](#descents), with
their conventions, in the compact locally connected case. We use the
support stabilization observation at the start of D also at fixed
long stages.

**Theorem.** Two disjoint limiting angular intervals of the matched
excursions $z,-z$ cannot include an oscillating interval. The same
exclusion applies to intervals $[0,\beta],[-\beta,0]$ in their
bisector frame when both short arms stay strictly on their own
sides of the axis off zero.

By O and the observation at the start of D it remains to exclude a
pair of reflected physical germs with
$$
            [\alpha,\beta],\quad[-\beta,-\alpha],
               \qquad 0\le\alpha<\beta\le\pi/4 .
$$
Name the arms as in D and keep the reflection axis horizontal.
Thus $B$ is upper and $C$ lower, going out from zero on the two
ends. We use (2) and (2a) of D only for $B$.

The main step is a local positive family over each small angular
turn of $C$ toward $-\alpha$. Its long directions are strictly
upper. We cut $B$ at a position reflected from this turn. The
order in D excludes every long mark, even when the turn angle
tends to zero. A perpendicular corner in the short projection
would require substantial motion of the long direction. A smooth
angular turn instead forces a quantitative arc on a rectangular
hyperbola, and we can perform the test with a genuine short slot
on this arc.

### 1. The long test

Use the positive upper part of $z$ from zero to the first return
to $y=0$, closed by its horizontal chord. Choose an arbitrarily
early strong regular crossing $V$ on $B$ as in D, with
$$
                 \theta=\arg V>(\beta-\alpha)/2
$$
strictly inside $(\alpha,\beta)$, increasing in angle with nonzero
angular derivative in local arclength. Require the exclusions of
O §1. For the crossing choose an interior compact angular sweep
with finite-length neighborhoods as in O §1. We can require
a positive crossing of $U=x^k y$ or a tangent to its level, with
$k$ as in D. Indeed at a transverse contact the regular sign
must be positive by D §§2,5. At a tangency all the inequalities
needed below are still strict.

For $u$ near $p_\theta$ and $C$ close in angle to $-\alpha$,
under $u\cdot(B-C)=0$ the sums $B+C$ lie strictly below the
angle of the contact and strictly above the direction of the
tangent field $(x,-ky)$ there, with uniform margins. This
follows by monotonicity of $W$ from O §1. The lower bound uses
$W(\alpha,-\alpha;\theta)$, with slope
$-\tan^2\alpha\tan\theta$. The upper bound uses
$W(\beta,-\alpha;\theta)$, strictly below the short angle
bisector $(\beta-\alpha)/2$ since $\theta$ is above it.
Consequently all these sums lie strictly to the same side of
the oriented tangent at $V$. In fact the increasing angular
crossing puts that tangent strictly counterclockwise of
$p_\theta$ by less than $\pi$, and the nonnegative derivative
of $U$ bounds it by the opposite of its rightward level tangent.

We claim that **adding** these sums enters the odd side of
the closure at $V$. Otherwise subtracting enters that side.
Use O §§2–6 with $\sigma=-1$, the lower pin near $-\alpha$ and
$$
            H(X)=\det(p_\gamma,X),\qquad
                        (\beta-\alpha)/2<\gamma<\beta.
$$
Its maximum is positive and at the exterior end the negative
sum increases $H$ as in O §1. For clarity, near a maximizing
position the unsigned sum points below $\gamma$ for *all*
admissible short positions, using the upper bound on both
angles and the fact that the long direction is above $\gamma$.
One can trim the positive upper part near its two ends and
close by the new chord, since the time interval between $V$
and the maximizing set has a strict positive lower bound on
$y$. This gives the end and chord clearances of O §2. The
pin-to-regular-end connection is impossible by O §4, while a
pin-to-pin connection going to zero would force the horizontal
reflecting direction by O §§5–6. All long directions are
bounded strictly above it. The pin choices in O §3 are available
on arbitrarily early angular turns of the lower arm. This
proves the claim.

Now use the plus sign and take $H=U$ itself. Its maximum is
positive, its values at both ends zero. At a vector and scalar
root
$$
             Z-Y=B+C,\qquad (Z+Y)\cdot(B-C)=0              \tag{1}
$$
with $Y$ near the maximizing set, $C$ near $-\alpha$ in angle
and both short arms small enough, the displacement $B+C$
increases $H$ strictly, by a fixed margin per unit length.
Indeed put $u=\operatorname{dir}(Z+Y)$, with angle $\theta'$.
The lower bound from $W(\alpha,-\alpha;\theta')$ again lies
strictly above the level tangent. Use compactness of the
maximum set in $x,y>0$ and the mean value theorem. The upper
bound on the sum angle is at most $\beta+o(1)$. The contact
$V$ is not a maximum, since adding the sums there enters the
odd side.

Fix sufficiently accurate long stages on the two copies.
As in O §2 take the larger actual maximum side as $Y$, from
the exact contact to that maximum, and $Z$ the full trimmed
other passage. Use subsequences for the choices. If the physical
signs are $\epsilon Z,-\epsilon Y$, use $\epsilon B,\epsilon C$
for the two short positions. The $Z$ ends and closing chord
are clear as above. For every sufficiently small displacement
at the relevant vector roots,
$$
       0<\tau\le\arg u\le \pi/2-\beta+\delta,\qquad
                            |Z+Y|\ge d_0>0.                 \tag{2}
$$
Here $\delta>0$ may be taken small compared with $\beta-\alpha$,
and $\tau$ fixed small. In particular both unit short directions
have a strict positive product with $u$, when $C$ stays in the
selected small angular cap at $-\alpha$. No refinement of the
long stages at a quadrant edge is needed in this test.

### 2. A family with no long marks

Let $C_0=C(c_*)$ be any sufficiently early lower position in
a small fixed cap at $-\alpha$. Put
$$
        R=|C_0|,\qquad D_0=-(C_0)_y>0,\qquad
                      B_0=((C_0)_x,D_0).
$$
There is a time $b_*$ on $B$ with $B(b_*)=B_0$ by O. It tends
to zero with $c_*$, since the relevant compact arm vanishes
only at zero. Use
$$
        0\le b\le b_*,\qquad
                |C(c)-C_0|\le \varepsilon D_0              \tag{3}
$$
on any compact $c$ interval satisfying the indicated inequality.
Use a fixed sufficiently small $\varepsilon>0$ independent of
$C_0$. Require the cap and $\varepsilon$ sufficiently small
that all the angular inequalities of §1 persist.

For every fixed $C$ in this window the tests (1) have odd
degree in the two long parameters and $b$ on the actual
approximations at sufficiently late short stages. At the
regular end and exterior end use §1. At the two $b$ ends
the scalar signs on vector roots are strictly negative and
positive respectively. At $b=b_*$ this uses
$u\cdot(B_0-C_0)=2D_0 u_y$ and (2). For the degree calculation
interpolate the displacement to a sufficiently small vector
field in the open quadrant, with the same end margins as in
O §3. The exterior end uses a direction strictly increasing
$U$ there, for example the horizontal. The scalar signs just
proved persist under the displacement interpolation, since
(2) persists for uniformly small displacements. Replace the
scalar by an affine parameter test, and use the winding
difference with the larger maximum, as in O §3. The exact
contact and the sector at $V$ give the odd parity all the
way down to the small displacement. All strict clearances
may be checked first in the limits with exact short positions
at this fixed $C_0$.

Take sufficiently late short stages $m$ for both short slots.
There is therefore a positive compact connected family with
records crossing between the two $c$ ends at the fixed stages,
by the continuation argument of O §3. Positivity here uses
that $C$ stays in the lower half-plane in (3), and the upper
and lower positions cannot coincide. We take $m\to\infty$
at each fixed test and keep times and positions in the further
limits. The same test works if the $C$ slot is replaced by
a genuine passage whose limiting support is in the window
and whose ends are prescribed distinct positions there.

There are **no long marks** at sufficiently late short stages.
Indeed by finiteness of the long gate list any such mark for
small enough arms must be radial. At a limiting mark as $m$
increases, $|B|=|C|$ and
$$
                   \arg B=2\arg u-\arg C
                         \ge \arg B_0+\tau.
$$
By (2) of D this gives $|B|\le(1-\rho)R$ with a fixed $\rho>0$,
since $b\le b_*$. This is impossible by (3) with $\varepsilon<\rho$.

We will need uniform bounds at these roots. We have
$$
      |B|\asymp |C|\asymp R,\qquad |B-C|\asymp D_0,\qquad
                     |B-C_0|=O(D_0).                        \tag{4}
$$
The first comparison follows from (2) and equal projections.
When $\alpha>0$ the others are immediate. In the case $\alpha=0$
use (2a) of D, giving $0\le\arg B\le M\arg B_0$ by the first
comparison. Thus both short ordinates are $O(D_0)$ and the
abscissa difference is $O(D_0)$ by equal projections and (2).
The negative $C$ ordinate has magnitude at least
$(1-\varepsilon)D_0$. This proves (4). In particular all
the estimates hold with slack at late $m$ at each fixed test,
including any variant with a genuine $C$ slot as above.

### 3. The support of an angular turn

Use the unmarked description of X[†](#ref-exact-directions) §2.
In each window (3) the $C$ passage must lie on one line, on
one branch of a nonlinear rectangular hyperbola, or in a tree
with a main line and perpendicular segments. In the tree the
actual passage follows its simple connection, of at most three
segments. Any nonlinear support is fixed in the short-stage
limit by W §5. Thus on a **whole connected time interval**
in the chosen small angular cap we have the following alternatives.

* The entire passage is on one nonlinear support and injective.
* It is locally polygonal, with finitely many segments on compact
  subintervals, meeting perpendicularly at any genuine changes of
  direction modulo $\pi$.

Indeed overlapping windows agree on a nontrivial passage. Thus
any nonlinear support continues unchanged. In a polygonal
window an actual turn between two segments requires the tree
alternative, since a principal assignment uses just one line
per slot.

Take a sequence of closed angular excursions on $C$, tending
to time zero, from the fixed angle $-\alpha-\gamma$ back to it
strictly above that angle inside. Take $\gamma>0$ small within
the cap and maxima tending to $-\alpha$. These exist by the
limiting interval. Take $C_0$ at such a maximum, using a boundary
of the maximizing interval in case of a plateau. Keep the notation
$R,D_0$ of §2 along this sequence. On both sides of the chosen
visit stop at the first distance $\varepsilon D_0$ from $C_0$,
reducing $\varepsilon$ so the stops are before the ends of
the excursion. Use this as the window in (3). Throughout its
projected $C$ passage,
$$
              \det(q,C-C_0)\le0,\qquad q=C_0/R.              \tag{5}
$$

#### Motion on mixed assignments

We record a consequence of (2)–(4), used at arbitrarily late
short stages in these shrinking windows. On any connected
portion on **one mixed assignment**, the variation of $u$
is $o(1)$ along the sequence. If the long positions are on
perpendicular lines, the variations of both positions are
bounded by the variation of their physical sum, hence $O(D_0)$.
If the short positions are on perpendicular lines, their
intersection, the frame center, is within $O(D_0)$ of $C_0$.
A fixed positive variation of $u$ would require a fixed positive
variation of at least one long position by (2). Its nonlinear
support must then be fixed on a subsequence by W §5. The
center, tending to zero, would be exactly zero, impossible
since $B,C$ have angular separation strictly below $\pi/2$,
with slack by $\alpha+\beta<\pi/2$. All statements use the
physical signs, or equivalently the entire configuration
multiplied by the common sign.

It follows that on any network with common direction $e$,
$$
                            |u-e|=o(1)                      \tag{6}
$$
uniformly. The common direction occurs, and otherwise a
connected part off that direction, crossing a fixed angular
band by boundary bumping, is principal on one aligned mixed
assignment by G and S §4. Fans are excluded by the length
bounds. This contradicts the preceding paragraph.

#### Polygonal turns are impossible

In the polygonal alternative the chosen $C_0$ can be taken at
an actual vertex, since a straight interval with an interior
angular maximum is radial, and a plateau has an end in the
open excursion. At this window a tree is necessary, hence
networks at arbitrarily late short stages. Take a limit of
their common directions at each fixed test and denote it too
by $e$. The main line is perpendicular to $e$. Every segment
off it is parallel to $e$ and at least one short position
is on the main line whenever the other is off it. This is
the aligned tree description in P[†](#ref-straight-pairing)
§2, or follows from the zero short level at attachments to
that line in X §2. Thus by (4), (6) and equal projections
the distance of $C$ to that line is $o(D_0)$, uniformly
along the sequence. Indeed whenever $B$ is on the line it
is bounded by $|(C-B)\cdot e|$.

A simple connection in the tree turning at $C_0$ has a side
going out on a perpendicular segment from that point all the
way to one of the two window ends. Its length is
$\varepsilon D_0$, a contradiction. This argument may be
used after taking the short-stage limit at every step, since
(6) is uniform by the contrary-sequence argument.

### 4. A nonlinear turn has curvature at the scale $D_0$

It remains that $C$ lies on one irreducible rectangular
hyperbola through the whole angular excursion. Use the
window of §3. At sufficiently late short stages along a
subsequence the family is a single principal assignment or
has all short positions on the nonlinear support of a single
mixed assignment. Indeed otherwise X §2 would put the limiting
short passage on a line or a tree. In the nonlinear mixed
case any additional mirror intervals move only the long length
and leave the short positions unchanged. In either case the
short support stabilizes at that of $C$, by W §5, including
for the $B$ position. Denote its equation by
$$
              (X-o)\cdot M(X-o)=\lambda\ne0
$$
with $M$ symmetric orthogonal of trace zero. Coordinates use
the common sign convention of (1).

At the angular maximum the smooth tangent is radial, so
$$
                 M(C_0-o)=\nu Jq,\qquad \nu\ne0.             \tag{7}
$$
Take a tuple over that time in the short-stage limit. Then
$B-C_0=2l Ju$ with $l>0$, $l\asymp D_0$, by the ordinate
signs. Subtracting the two quadratic equations gives
$$
           \nu(q\cdot u)=l\, u\cdot M u .
$$
Here $q\cdot u$ has a strict positive lower bound by (2).
Consequently $|o-C_0|=O(D_0)$. In particular a mixed
assignment using perpendicular long lines through this
center is impossible. The long opposite positions have
positive limiting distance from zero and sum tending to zero.
A mixed assignment with mirrors likewise needs such a long
pair on its principal part. Hence the families use one
principal assignment with **both supports nonlinear**.

The variation of $u$ over each such family tends to zero
as the windows shrink. Otherwise a long projection of
diameter bounded below fixes its nonlinear support along a
subsequence, again by W §5. The center $o\to0$ would be
exactly zero. A centered nonlinear level has no radial
tangency, contradicting (7). We can thus use
$u\to u_0$ uniformly after subsequences, also in the
short-stage limits.

Set
$$
          L=q\cdot Mq,\qquad A=q\cdot M Jq .
$$
The relation $\lambda=-\nu^2 L$ gives $L\ne0$. We claim
the two quantitative bounds
$$
                    |\nu|\gtrsim D_0,\qquad |L|\gtrsim1.     \tag{8}
$$

If $\nu=o(D_0)$, take limits of $M,q$, denoted by
$M_0,q_0$. Then $u_0\cdot M_0u_0=0$. At **every** tuple
over the window we have
$$
               M(C-o)\cdot Ju=l\,u\cdot M u,\qquad
                        2l=|B-C|=O(D_0).
$$
Thus all limits of $(C-C_0)/D_0$ belong to the line
perpendicular to $M_0 Ju_0$, hence parallel to $Ju_0$.
By (5) and $q_0\cdot u_0>0$ the two scaled window ends, both
at distance $\varepsilon$, have the same limit. This is
impossible. Along one branch of a rectangular hyperbola
both asymptotic coordinates are monotone, so length is at
most $\sqrt2$ times the chord. The passage is injective and
its length is at least $2\varepsilon D_0$.

Suppose next that $L\to0$. Then $|A|\to1$. The angle
$\phi$ from $q$ to $u$ at the vertex stays in a compact
subinterval of $(0,\pi/2)$ by (2). Since
$$
              u\cdot Mu=L\cos(2\phi)+A\sin(2\phi),
$$
we have $A\nu>0$ for late windows. Write
$X=C_0+s q+w Jq$ on the hyperbola. Its equation is
$$
                  Ls^2+2(As+\nu)w-Lw^2=0.                  \tag{9}
$$
The branch issuing along $s\ge0$ from $C_0$ is a graph
for all $s\ge0$, and
$$
           |w|=\frac{|L|s^2}
              {|As+\nu|+\sqrt{(As+\nu)^2+L^2s^2}}
                       \le 2|L|s.
$$
Thus all that half of the branch makes angle $o(1)$ with
$q$ as seen from zero. By the continuation over the whole
angular excursion in §3, one side of the visit must follow
this half until the fixed threshold $-\alpha-\gamma$.
This is impossible. This proves (8).

### 5. Using the resulting arc

In coordinates $(s/D_0,w/D_0)$, (9) gives a smooth graph
through zero on a fixed small interval $[-a,a]$, with
first derivative zero there at zero, and second derivative
strictly negative and bounded away from zero throughout,
after reducing $a$. Indeed the second derivative at zero is
$-LD_0/\nu$, bounded away from zero by (8) and the upper
bound for $|\nu|/D_0$, with negative sign by (5).
Use compactness of the coefficients and the implicit function
theorem. We may take $a$ so small that this whole graph is
in the window and traversed there. Its tangent is as close
as desired to $q$ modulo sign.

#### Case $\alpha=0$

Then $q$ tends to the horizontal and $D_0/R\to0$.
The two intervals of scaled abscissas $[a/2,a]$ and
$[-a,-a/2]$ give opposite nonzero derivative signs for
$x^k(-y)$ on the lower arm. This follows from the strict
curvature, since $y/x\to0$ uniformly there. They also
give nonradial tangents. Almost every position on these
arcs gives a regular strong crossing at both signs by AB
and D §1. Indeed this angular neighborhood of zero is
interior to the angular range of all of $z$, and a nonlinear
conic meets the exceptional lines in only countably many
points. Thus we contradict D §2 for the lower arm as upper.
This disposes of the touching case.

#### Case $\alpha>0$

Now $D_0/R\to\sin\alpha>0$. The interval of scaled
abscissas $[a/2,a]$ sweeps an angular interval of length
bounded below, strictly on the lower side of the vertex
angle, with a fixed separation from it. This follows by
strict curvature in the scaled graph and the bounded
positive values of $R/D_0$. Explicitly the angle relative
to $q$ is $\arctan(w/(R+s))$, with strictly negative
derivative in scaled abscissa bounded away from zero there
for small $a$. After a subsequence we may use a common
open interval of angles strictly inside $(-\beta,-\alpha)$.

Use US[†](#ref-uniform-sectors) §2 with a fixed interior
angle of this interval. Choose a smaller fixed angular
interval on one strict side of its central ray inside one
of its open sectors. Do this after requiring sufficient
accuracy for the two directions as in the quantitative
estimate of double length[†](#ref-double-length) §4.
The resulting subarc still has length bounded below by
a positive constant times $D_0$ and lies in the open chart
sector for all sufficiently late windows. Use US also with
the two signs interchanged if needed. Choose $a$ small
enough from the start that the entire tangential window
about $q$ has products bounded away from zero with all
the long directions of (2), and with all directions in
the original closed quadrant. The latter is possible
since $-\alpha$ is strictly interior to it. The former
will be used in §6.

We claim that the open subarc is **locally pure in $K$**
at the required physical sign. Here are details. At each
of its points $p$ the two chart windows are sufficiently
narrow and separated to give a dendrite neighborhood by
double length §4. Restrict to a sufficiently small closed
ball there, using the component containing a relative
neighborhood of $p$. For either chart direction the two
departures along the arc have opposite strict projections,
with margins larger than the window errors. The one-sided
genuine traces through $p$ needed for these departures
are available by S §2, inside the ball. There cannot be
a third branch. Indeed such a branch gives a genuine
trace in the ball containing $p$ and a point on the branch.
Take positions on that branch tending to $p$ and genuine
first exits from the ball starting there. If none contains
$p$ in the limit at each such starting position, take a
further limit. It contains $p$ and reaches the sphere
in the closure of that component of the dendrite minus
$p$, whose only added point is $p$. This proves the
assertion about the trace. The displacement into the
branch has a strict projection against at least one
of the two windows, with suitable sign, by independence
and the window widths. It conflicts with the departure
along the arc of the same sign, by double length §1.

Apply the argument to all interior points of the arc in
a common small dendrite neighborhood. Off-arc positions
cannot approach an interior point. Otherwise their unique
connecting arcs to the given arc attach at nearby interior
points, by local connectedness of the dendrite, giving
third branches. This proves local purity.

A compact inner subarc of length $\gtrsim D_0$ therefore
gives a genuine passage in the window spanning distance
$\gtrsim D_0$. For example take positions tending to its
middle and stop at first exit from a neighborhood meeting
$K$ only on the open subarc and having boundary on that
arc at its two chosen ends. This is possible by compact
purity on a slightly longer interval. One of the two ends
is reached in the limit on a subsequence. The secants
of this genuine passage in the limit stay in the chosen
tangential window.

### 6. Removing the last gate

Repeat the test of §2 at each late window with this genuine
passage for $C$. It may backtrack, but its limiting positions
are all on the selected arc and its two limiting ends have
separation $\gtrsim D_0$. The degree and all the clearances
remain valid. The other stages are the same fixed long
stages and an arbitrarily late short stage for $B$.

Again the resulting family must be on the nonlinear short
support of §4 and its complementary long level. Indeed the
$C$ slot is genuine on a pure nonlinear conic and spans
a nontrivial arc. The unmarked alternatives of X §2 force
this same support already at fixed stages. The tree
alternative cannot contain that arc, since the simple
connection in the tree between its endpoints consists of
at most three segments. The center being $O(R)$, perpendicular
long lines and the corresponding mixed assignments are
impossible as before. Thus the long level is nonlinear.

For sufficiently late windows no long slot can use a gate.
There are only finitely many eligible long gates and each
belongs to at most one listed nonlinear support. An infinite
subsequence using one would fix the center, which tends to
zero but is never zero by (7). Consequently only $B$ can
use a gate. At each fixed stage it must be constant throughout
the connected family by finiteness.

Take two end tuples of that family, with $C$ positions
$C_1,C_2$ and directions $u_1,u_2$. By (4), (2) and the
chosen tangent window,
$$
        |(u_1-u_2)\cdot (B-C_2)|
                  = |u_1\cdot(C_1-C_2)|\gtrsim D_0,
                       \qquad |B-C_2|=O(D_0).
$$
Thus the direction varies by a fixed positive amount.
As in §4 a moving long projection fixes the nonlinear
support after a subsequence, so its center is exactly zero.
This is the final contradiction.

## Supplementary references

A dagger marks a citation to a separate working note omitted from this collection. The titles below identify the arguments cited in the text.

- <a id="ref-exact-directions"></a>Exact directions at positive scale
- <a id="ref-double-length"></a>Two charts give local finite length
- <a id="ref-angular-bands"></a>Two charts from matched excursions
- <a id="ref-oscillating-disjoint"></a>Oscillating arms with disjoint short paths
- <a id="ref-straight-pairing"></a>Pairing across a straight traversal
- <a id="ref-uniform-sectors"></a>Uniform angular sectors and selection of long contacts
- <a id="ref-thin-crossings"></a>A single chart excludes a thin radial return
