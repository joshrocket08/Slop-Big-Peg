# Oscillating directions of matched excursions

[Weak rhombic Big Peg](../README.md) · Matched excursions · Research draft

Read the [reflected case](reflected-turns.md#descents) after Part VII.

Use the hypotheses and conventions of
[Matching](matching.md), denoted by M. The results used
from M are only Parts I–IX. Thus $z,-z$ are passages on the
limiting walk $f$, up to monotone reparametrization in either
direction, from zero back to zero and off zero inside. By M I–VII
we can use a closed first quadrant $Q$ containing $z$, and $K$
has no straight segment issuing from zero into $Q$. Write $B,C$
for the initial and reversed terminal arms directed from zero.

**Sector theorem.** Neither arm can have a nondegenerate interval
of limiting angles at zero.

The proof uses two independent midpoint tests to obtain regular
visits in the interior of the angular range. A degree with two
short pins then compares the angular intervals. We first separate
their interiors, allowing repeated positions on either arm.
Separated intervals force reflection of the actual arms. On such a
pair the comparison orders the radial sizes across an angular drop,
and a final test at a turn contradicts that order.

We use [C](../compact/compact.md), [S](../compact/straight-traversals.md)
and [T](../compact/continuation.md) as in M, with W in C and G in S.
For the parity computation we use the near-diagonal count in
[B, Part VI §9](../compact/branching.md). Lowercase $p_\theta$ is
the unit vector of angle $\theta$, and $J$ denotes positive right
angle rotation.

## I. Finding regular contacts

### 1. Moving the joins

A genuine chart at $m$ is a pair of genuine passages with odd
degree in the midpoint equation $X+Y=2M$ for $M$ near $m$.
Use the convention of S §2 and T §6, allowing restrictions in
position with boundary clearance, and requiring positive lower
bounds on chord length and a closed window of directions for the
chord. Such charts may be taken on subsequences by the common
trace convention.

We record two elementary consequences of freeness. Except at
countably many centers $a$, every nontrivial component of
$K\cap(2a-K)$ is a straight interval. Off a countable union of
lines the intersection is totally disconnected.

Indeed by [C, Appendix A9](../compact/compact.md#translates)
only finitely many centers carry a fixed compact nonstraight
arc into $K$ by point reflection. Use a countable list of
free graph patches and their inner rational intervals as in G.
By C Theorems 5–6 any remaining nontrivial component must contain
a straight interval. The center is on a midline of two parallel
listed supports, including possible coincidence. Except at countably
many further centers every point on a common straight interval is
locally pure on its line in **at least one** copy. Indeed both
exceptions together specify the center, by C Theorem 5 and
countability of maximal intervals and their endpoints. Thus a
maximal common straight interval is relatively open as well as
closed in the intersection, proving both assertions.

In particular the possible centers of our matched excursions
before translation are countable independently of the gates, since
a return on a line is impossible. We use this also for countable
exclusions involving supports reflected about these centers.

Consider a long midpoint test on the two copies with clear ends.
At a sufficiently late fixed stage its interior joins can be
adjusted in arbitrarily small free graph intervals. Trim each
adjacent genuine passage to a transverse hit close to the old
join and insert a genuine traversal between the two new positions,
using a shrinking join at each. The new positions can be chosen
independently on open subintervals, arbitrarily close to the old
one. Indeed from either side choose a transverse coordinate
reached before leaving the graph neighborhood, passing to a
subsequence. The old gate lies inside a genuine graph traversal
by W §1. Trim on it between the two coordinates, choosing distinct
hits even on the same side. Consecutive joins have distinct
limiting positions and a truncated end piece shrinking to a
join may be omitted by end clearance.

We use this operation only for genuine charts, hence need no
generic gate hypothesis on the new joins. If $K\cap(2m-K)$ is
totally disconnected, choose each new position $g$ with
$2m-g\notin K$. Then all midpoint roots near $m$ are genuine.
Split the rectangle at the joins and use additivity to retain
an odd genuine pair. Its directional window can be made arbitrarily
narrow since the true pieces have arbitrarily small diameter
at late stages by W and chord length has a positive lower bound.

### 2. Two tests for each shift direction

Fix $\psi$ strictly inside the angular range of the whole excursion
and put $w=p_\psi$, $n=Jw$. Take a component of $n\cdot z>0$,
closing its path by a chord on $\mathbb R w$. By a unique free
visit there is a disk of odd winding parity in the strict half-plane.
For all $2m=\rho w'$ with $w'$ near $w$ and $\rho>0$ small,
go from the disk center along $w'$ to the first contact $V$ with
the loop. Its $n$ coordinate is bounded below uniformly since
travel is bounded. The position $V-\rho w'$ has odd parity.
At a maximum $W_0$ of $(n-\epsilon w)\cdot z$ on the loop,
for small fixed $\epsilon>0$, the $n$ coordinate is also bounded
below and $W_0-\rho w'$ is exterior.

Use the subpassage $Z_1$ between chosen visits to $V,W_0$ and
the whole component passage $Z_2$. Then
$$
                        Z_1-Z_2=2m                              \tag{1}
$$
has odd degree since the translated first passage misses the
closing chord and has ends of opposite parity. Its heights have
a uniform positive lower bound by compactness of possible end
times in the open component. At roots $Z_1+Z_2$ has length bounded
below and direction above $\psi$ with uniform slack. It is also
strictly inside $Q$ for fixed $m$ by positivity of both coordinates
of $m$. Use $Z_1,-Z_2$ as the two slots, and repeat with $-n$
for the opposite angular separation. Swap copies for targets $-m$.
A finite cover gives the two tests throughout a sufficiently small
punctured disk on any compact interior angular band. By §1 off a
countable union of lines both tests give genuine charts of arbitrarily
small windows with uniform angular separation modulo $\pi$. For
the latter, if the two limiting windows approach opposite boundary
rays their separation modulo $\pi$ approaches $\pi/2$.

We will also apply this construction to two compact passages
each returning to one level of $n\cdot z$ and strictly above
that level inside. The same argument with height measured from
the chord gives the two tests if the passages lie in angular
bands separated from each other. Both can lie on the same side
of the shift angle. All that matters is separation of the two
chord directions and a positive lower bound on both lengths.

### 3. Dense regular levels suffice

Use any region of §2 with its two tests, on both signs. Call a
position good locally if $K$ near it is contained in a dendrite
of finite length. Off the countable union of lines of §1 every
position of $K$ there is good locally by T §6. We also have this
property at every pure interior position of a line interval.
Use the property on both copies at a position of $z$.

On a compact part of the region, a dense set of levels of each
of the following coordinates has **all** its hits on $z$ regular,
in the sense specified below,
$$
   \text{linear height},\qquad \arg Z,\qquad
        U=x^\kappa y\quad(x>0,\ \kappa>0)
$$
in any indicated orthonormal coordinates at zero. More precisely
this holds at almost every level in an open dense set. To see this
take the closed exceptional set where either copy is not good
locally. On each listed exceptional line, the positions lacking
local purity have nowhere dense closure on the line by C Theorem 5
and closedness of the line section. The chosen coordinate has
nowhere dense image there, by splitting into countably many compact
intervals of strict monotonicity and single critical values, or
constancy. Thus the compact image of the exceptional set is nowhere
dense by Baire.

In the good open region there are only countably many repeated
positions. Cover in a dendrite neighborhood by countably many
compact time intervals mapped into it. Each is injective by the
free visit property, and two disjoint ones can intersect in at
most one position by uniqueness of arcs and absence of retracing.
Use a countable basis and the same argument on the opposite copy.
On compact portions in these neighborhoods use arclength.
A partition sum is bounded by the length of the image by adding
the measures of the subarcs, which intersect only in endpoints.
At length-almost every position there are strong tangents on
both copies by T §6. This means **all** secants in $K$ from
that position tend to the tangent line modulo sign. The two
lines agree by the matching.

We take as regular hits unique visits in both copies with strong
tangents and nonzero derivative of the indicated coordinate in
arclength. We may require differentiability with unit velocity,
opposite tangent half-lines on the two time sides and arbitrary
countable exclusions of positions. Indeed use the one-dimensional
area formula on the countable compact arclength intervals to
omit images of null sets and of derivative zero. Cover all good
visits by interiors, using both signs. The nonzero derivative
gives the strict crossing. In particular every strict sweep of
the coordinate contains such a crossing in the required sense.
For a finite list of sweeps with a common open range, one can
use a common nonempty open subrange on which almost every level
works simultaneously.

We always exclude the gates of both signs, intersections of
distinct listed supports including negatives, and endpoints and
nonpure positions of maximal straight intervals. Thus at a
regular position with a straight germ either sign is locally pure
on the relevant line when that germ occurs there.

### 4. Uniform charts on either side of a ray

Suppose there is an excursion from angle $\psi$ back to it strictly
above it in between, off zero and sufficiently small for §2 near
both ends. In coordinates $x=w\cdot Z,y=n\cdot Z$ as there take
two opposite regular crossings of one small positive height near
these ends using §3. Between the crossings, including the two
ends, the angles are above $\psi$ with fixed slack.

Take $Z_1$ between the chosen times and $Z_2$ slightly extended
at both ends. Then (1) has odd degree for every sufficiently
small nonzero shift in a cone about $w$. This is the near-diagonal
count of B VI §9. The determinant signs of the two velocities
with the shift differ. Choose the extensions so the two $Z_2$
end faces are clear even at zero shift, by uniqueness and the
opposite one-sided secant cones at each crossing. The $Z_1$ end
faces are clear for all the indicated shifts by transversality.
Only these end cones and signs are used in the count, since one
can straighten the ends in the convex cones and approximate the
rest by a general position polygon. The same argument works between
opposite regular height crossings inside any prescribed compact
angular band, with the chord directions at roots in an arbitrarily
small enlargement of that band.

Use a sufficiently late fixed stage with exact first-limit
positions at both $Z_1$ ends by M VIII §1. The degree persists
at one small reference shift by uniform approximation. The end
cones for the other copy are valid for $K$ itself, so boundary
clearance persists on every compact subset of the punctured cone
at late actual indices. Continue the degree there from the reference
shift. Adjust the internal joins as in §1, away from the contacts,
keeping the change arbitrarily small. At each new join $g$ arrange
one of the following,
$$
 -g\notin K,\qquad
 K\text{ locally a free graph at }-g\text{ with tangent transverse to }w,
 \qquad K\text{ locally a line there parallel to }w .
$$
Indeed otherwise the whole reflected choice arc is in $K$.
On a free subarc use a differentiability point with transverse
tangent, or the arc is parallel to $w$ by absolute continuity.
Now $2m-g\notin K$ for all
$$
              0<|m|<r,\qquad 0<|\arg m-\psi|<\delta             \tag{2}
$$
with $r,\delta$ sufficiently small. Only the last choice needs
omission of the central ray. Split into genuine pieces and retain
an odd pair on each side by additivity at a reference target and
continuation. Uniformity means on every compact subset at all late
actual indices along the chosen subsequence. The window width of
directions can be prescribed arbitrarily small by the initial stage
choice, with a possible reduction of $r,\delta$ but the same positive
lower bounds on chord length and angular separation from $\psi$.

The construction below $\psi$ is identical, and signs of targets
can be reversed by interchanging the copies. When both excursions
exist, as for any $\psi$ interior to a limiting angular interval,
we have two independent charts throughout each sector (2).
More generally the same holds with any two separated windows
obtained in this construction. Choose their accuracy small for
T §6. Thus in a fixed such sector, for every ball $B(a,R)$
contained in it,
$$
                  \mathcal H^1(K\cap B(a,R/2))\le C R .         \tag{3}
$$
Shrink the radius of the sector below the uniform chord bounds
and use a bounded covering inside the given ball if necessary.
The local finite-length dendrite conclusion holds throughout,
also on the opposite copy.

### 5. Choosing two signs at once

At a bisector $\psi$ we will use
$$
                      U=x^\kappa y,\qquad 0<\kappa\le1 .
$$
In the situation of (3) choose a sufficiently small excursion
above $\psi$ with ends on it and away from zero. Orient time
inwards from either end. For all small $\epsilon>0$ work in
$\psi+\epsilon<\theta<\psi+2\epsilon$ up to the first hit of
the upper level from that end. The diameter $H_\epsilon$ up to
this stop tends to zero. The portion in the band has length
$O(H_\epsilon+\epsilon)$. Indeed the end radius is positive.
Use a rectangle of radial width $O(H_\epsilon+\epsilon)$ and
transverse width $O(\epsilon)$, covering the band portion by
$O(1+H_\epsilon/\epsilon)$ half balls in (3) of radii comparable
to $\epsilon$, since its distance from the slit is bounded below
by a positive multiple of $\epsilon$. The image bound also
bounds arclength over all components, by the countable repetition
property of §3.

Almost every angle in the band has a regular increasing crossing,
using first hits and the area formula. Write $U=s^{1+\kappa}F(\theta)$
with $s=|Z|$, $F(\psi)=0$, $F'(\psi)>0$. Wherever $\theta'>0$
but $U'\le0$ we have $\theta'\le C'\epsilon |s'|$. Thus the
measure of angles lost to this exception is
$O(\epsilon(H_\epsilon+\epsilon))=o(\epsilon)$. We obtain regular
crossings with both derivatives positive at both ends, even at
a common angular level avoiding any countable exceptions. The
two positions are distinct by uniqueness. They cannot lie on
one common listed line or centered rectangular hyperbola, since
a nonradial line or a centered branch meets a given ray at most
once, and listed radial angles can be omitted. Reflect for the
lower side.

## II. The two-pin comparison

We give the comparison in a form allowing arbitrary coincidences
of the two short arms. There will be two versions of the boundary
test, one with both long contacts regular, and one using a maximum
for the second contact.

### 1. Directions and pin choices

Write $I_B,I_C$ for the closed intervals of limiting angles of
the two arms. Restrict to sufficiently short arms so that all
angles are in any prescribed neighborhoods of these intervals.
Use long variables $t,s$ and short variables $b,c$ on the
corresponding passages. The two long positions normalized
to the same copy are $X(t),X'(s)$. The equations for the test are
$$
 X-X'=\sigma D,\qquad u\cdot(B-C)=0,\qquad
 D=B+C,\qquad u=\operatorname{dir}(X+X'),\quad \sigma=\pm1 .       \tag{4}
$$
Up to common sign the actual slots are $X,-X',\sigma B,\sigma C$.
Both copies are available for the short pair. The long and short
half-lengths are $h=|X+X'|/2,\ k=|B-C|/2$. We keep $h$
bounded below and $k<h/2$ at all vector roots by taking the long
passages on compact subintervals off zero and using the small
size of the right side. Equivalently use $X+X'$ instead of $u$
in the scalar test when extending to the whole box.

At $u=p_\theta$ in the open quadrant the direction of $D$ for
two nonzero short positions with angles $\gamma,\delta$ and
equal projections is that of
$$
 W(\gamma,\delta;\theta)=
 \frac{p_\gamma}{p_\theta\cdot p_\gamma}
       +\frac{p_\delta}{p_\theta\cdot p_\delta},\qquad
 \arg W=\theta+\arctan
       \frac{\tan(\gamma-\theta)+\tan(\delta-\theta)}2 .           \tag{5}
$$
It is increasing in both short angles. Thus at an interior long
end with oriented tangent $\tau$ a strict sign of
$\det(\tau,W)$ at **opposite extremes** of $I_B,I_C$ is forced
with slack by pinning one short arm sufficiently close to its
indicated extreme. Indeed varying the first short angle from
that extreme can move the sum direction only one way, and varying
the second only the other way. Choose the side preserving the
sign, using that the possible directions span at most a quadrant.
This holds uniformly for $u$ near the end direction. If only
one arm oscillates, pin that arm to control both directions.

In particular let $\alpha=\max I_B>\beta=\min I_C$, set
$\phi=(\alpha+\beta)/2$, and use the frame of $p_\phi$ for
$(x,y)$. Then
$$
       \kappa=\tan^2((\alpha-\beta)/2),\qquad U=x^\kappa y,
       \qquad W(\alpha,\beta;\theta)\parallel (x,-\kappa y)        \tag{6}
$$
at a contact with angle $\theta$. This follows by adding the
fractions. The determinant sign forced in (5) is opposite
to the sign of the $U$ derivative, since
$\det(\tau,(x,-\kappa y))=-x^{1-\kappa}\nabla U\cdot\tau$.

Each pin associated to a regular end $V$ will be at a sufficiently
small positive parameter on an oscillating arm. The following
exclusions are available.

* If $V$ belongs to a listed line, avoid on the short arm
  all parallel listed lines, also their negatives.
* If $V$ belongs to a listed nonlinear rectangular hyperbola
  centered at zero, avoid the listed levels of its complementary
  pencil in G, including the two zero lines.
* In all cases omit any countable set of positions, in particular
  intersections of distinct listed supports.

Take listed supports in both signs, so at most one of the
first two exclusions is needed. Use an angular turn near the
selected extreme, a nonconstant passage with ends on one ray
and strictly on the extreme side inside. It exists arbitrarily
early. The linear or homogeneous quadratic coordinate of the
exclusion varies on this turn. Otherwise a nonradial line or
centered nonlinear level would give a repeated position since
it meets the ray at most once. A radial line or two radial
lines cannot carry the turn off zero either. Thus one may
delete countably many values by continuity.

### 2. A square of short parameters

Use $t,w,v\in[0,1]$ and $s$ on an extended passage interval.
An end pin $P_i$ for $i=0,1$ fixes one of $b,c$ at $w=i$ and
leaves the other free in $[0,b_*]$ or $[0,c_*]$ respectively.
Each $P_i$ is assigned to $t=i$. In the ordinary two-end test
take $X$ between two regular visits, in either order, and $X'$
the matching passage extended a little at both ends. Use
opposite strict forced signs at the two ends in this orientation.
Take sufficiently late long stages $n$, using exact first-limit
positions $X(i)=V_i$ as in M VIII §1. Near either end the two
unit short directions have positive projection margins on $u$
at vector roots, since $V_i$ is interior. Choose outer endpoints
of the short arms after the long stages, and choose the pins
sufficiently small after the endpoints. On the short passages
let stages $m\to\infty$ after all these choices, as in M VIII.
All clearances for a fixed test, including on compact homotopies,
are verified on limits with exact shorts and first-limit long
slots. They therefore hold on all sufficiently late circuits.

Join pins on the same arm by linear interpolation of the pinned
parameter, keeping the other full. Between a $B$ pin $b_0$ and
a $C$ pin $c_1$ use the segment
$$
              (1-w)b/b_0+w c/c_1=1
$$
in the parameter rectangle, reversing or rescaling $w$ on a
subinterval as needed. Parametrize each segment affinely by $v$
in increasing $b$, decreasing $c$ order, allowing constancy of
one coordinate. This is continuous including the ends.

We shall use the concatenation
$$
                       P_0,\quad Q_0,\quad Q_1,\quad P_1,         \tag{7}
$$
where $Q_i$ pins the same arm as $P_i$. Write $w_*$ for the
joint at $Q_0$. The auxiliary pins may also be omitted in
comparisons having strict scalar signs on both $v$ faces.
The parameters $b,c$ never vanish together. A $v$ face has
one zero short parameter or an outer endpoint opposite a very
small parameter. Indeed the segment always has $b\le b_0$ or
$c\le c_1$.

In the version with (7) all long directions at vector roots
will stay in
$$
               \phi+4\eta\le\arg u\le\pi/2+\epsilon_0,\qquad
          \eta>0,\quad 0<\epsilon_0<\phi .                       \tag{8}
$$
The long interval is strictly above $\phi$ on $z$, so we can
choose $\eta$ small, then $\epsilon_0$ arbitrarily small, and
ensure this by approximation. Take the two outer endpoints and
the $Q_i$ in angular windows with positive projection margins
throughout (8). We use this version when neither arm has a
singleton horizontal angle, so such windows are available
arbitrarily early, choosing $\epsilon_0$ after the windows.
Take all pins so small that the case of an outer endpoint on
a $v$ face is excluded by the scalar equation. At $w=w_*$ and
also for arbitrary $w$ in fixed small $t$ neighborhoods of
the regular ends, the scalar on vector roots is strictly
negative at $v=0$ and positive at $v=1$ by the margins.

### 3. The obstruction

At boundary roots of (4) prescribe
$$
 \begin{array}{ll}
  + & t=0\ \text{or}\ w=1,\\
  - & t=1\ \text{or}\ w=0,\\
  \operatorname{sgn}(w-w_*) & v=0,1\quad\text{if needed}.
 \end{array}                                                     \tag{9}
$$
The $s$ faces are clear by uniqueness and the two opposite secant
cones, taking the extensions as in I §4. The two corners
$t=w=i$ are clear by the forced determinant signs. Indeed $X=V_i$
and the nearby $X'$ is in the normalized copy of $K$ with its
strong tangent at $V_i$. Thus the prescribed sets are disjoint.

**Comparison lemma.** In this two-end test the degree modulo two
of (4) with any fourth test having the prescribed signs is one.
Consequently, if one gives compatible continuous signs also on
all degeneracies $B=C$, some link meets opposite prescriptions.

Choose a continuous $\lambda(t)$ from $0$ to $1$, strictly
interior in between and equal to $w_*$ outside the two end
neighborhoods. With strict scalar signs everywhere on the
$v$ faces simply use $\lambda(t)=t$. Interpolate the fourth
test to $w-\lambda(t)$, which has the required signs at all
boundary roots. With $w=\lambda(t)$ deform the vector right side
in (4) to
$$
            \sigma\big((1-l)D+l\mu N(t)\big),\qquad 0\le l\le1,
                                                                    \tag{10}
$$
where $\mu>0$ is small and $N$ is a unit path in the open
quadrant having the two prescribed strict determinant signs.
The angles and projection margins used above hold for this
uniformly small displacement too. At the two relevant corners
the two terms inside the parentheses are on the same strict
determinant side, with uniform relative slack. On the $v$ faces
with $w=\lambda(t)$ the scalar end signs persist. Now replace
the scalar by $2v-1$ and eliminate both scalar tests.

The remaining degree for $X-X'=\sigma\mu N(t)$ is odd by
B VI §9. As in I §4 first keep the degree at a small reference
$\mu$ by uniform approximation, then decrease it if needed
using boundary clearance. The exact first-limit visits at
$t=0,1$ and the strong tangents suffice throughout that decrease.
This proves the count. The last assertion is T §1, using the
component records of T §2 and the signs on the limiting roots,
as in M VIII §1. The parameters $w,v$ are retained even if
different pairs of them give the same $b,c$.

## III. Localization at a regular end

### 1. Marks and vanishing short positions

Use the terminology of M VIII. A link is a compact connected
limit as $m\to\infty$ of positive families at the fixed stages
in a given test. There need only be a positive cutoff separately
for each approximating family. We retain positions, ordinary
parameters and the variables of the box. A mark is a long gate
with both long slots on its listed line. Call a link **free**
if obtained from families without marks. Call it **marked** if
obtained with nonempty mark sets, retaining their compact limit.
These are two closed families by diagonal choice, with no need
for them to be disjoint. A bridge to a mark can always be taken
free. Indeed for a member not already limiting marked, use the
component through its approximation outside a shrinking open
neighborhood of the marks. It reaches the boundary, giving the
assertion by T §1.

At fixed long stages there are just finitely many long gate
lines. Take the outer arms sufficiently small after this choice.
Any mark then uses a radial line, since its line contains the
midpoint, which is arbitrarily close to zero. In the link the
mark reflects the short positions in that line. In particular
both are nonzero since the two parameters cannot vanish together.

For (7)–(8), a free link containing a member with one short
parameter zero keeps that parameter zero. Indeed variation
would give an initial interval of an arm. By M VIII §2 and
exclusion of straight rays, it would have to be an interval
on a nonlinear hyperbola through zero. This requires a singleton
limiting angle and fixes one support since any two such intervals
overlap. Both short positions, even a fixed one, are then on
this support by stabilization. In a sufficiently small disk its
directions in $Q$ off zero are close to that singleton direction
by smoothness and the unique side of the tangent ray in $Q$.
They have strict positive projection margins against (8), which
excludes a zero short parameter by (4). Thus variation is
impossible.

It follows by a bridge that a marked link cannot contain a zero
short parameter. A link touching a $v$ face in (7) stays at a
zero parameter and misses $w=w_*$ by the projection margins.
Its prescriptions agree, and it misses both long end faces
and all coincidences. Every link through a long end, mark or
coincidence has both short norms bounded below in each fixed
test, also on sufficiently late approximants. This suffices for
all uses of such bounds below. In other applications of this
part we ensure strict positivity on all roots directly.

### 2. Local alternatives

Consider either regular end $V$ with nonradial tangent line
$\mathbb R\tau$ and its assigned pin, excluding the supports
in II §1. The result is also valid in any comparison with only
one such end and the same corner clearance. Require the two
short positions nonzero on links from the end and the exact
$X=V$ there. In a fixed small neighborhood of the normalized
long pair $(V,V)$ let both long positions avoid their gates.
Keep this neighborhood fixed when shortening the arms.

**End lemma.** No link connects this face to its assigned pin
face. Any link from it is free of marks, and has one of the
following forms, as the arms shrink.

1. Both long positions tend uniformly to $V$, and $D$ tends in
   direction modulo sign to $\mathbb R\tau$.
2. Both normalized long positions stay on the two fixed maximal
   intervals through $V$ on a nonradial listed line, one in
   each normalized copy.
3. Both stay on one listed nonlinear rectangular hyperbola
   centered at zero through $V$.

The statement about marks uses the finite long list and radial
marks. For varying stages away from the ball we use just the
corner exclusion and the three alternatives. When a straight
germ is present at $V$ the first alternative is included in
the second for small enough arms, by purity and matching.

**Proof.** Restrict the positive families to the component
through the indicated contact in a closed long-pair ball as
above. A component leaving the ball gives a restricted one
reaching its boundary. Write $v_0=V/|V|$, $r=|B|+|C|$.
Throughout this ball
$$
               |B|\asymp |C|\asymp r\asymp |D|
$$
by the equal projections and positive margins on the short
unit directions. These statements hold with slack also at late
approximating stages, using the positive minimum at each test.
If $\tau\perp V$ there is no such contact, since $|D\cdot v_0|$
has a positive lower bound per unit length whereas $V-X'$
approaches the tangent in direction. Thus $\tau$ is transverse
to both $v_0$ and $Jv_0$.

We first prove that in the network cases on the restricted
components
$$
       |X-V|+|X'-V|=O(r),\qquad
       \operatorname{dist}(D,\mathbb R\tau)=o(r) .              \tag{11}
$$
Use G and T §5. With no long gates, either the mirrors have
a common short axis perpendicular to their direction $e$,
or just the long length varies on the mirror intervals,
possibly attached to one assignment with perpendicular long
lines. The common direction $e$ is close to $v_0$, since it
occurs at some member in the ball. The fan is excluded by $h>2k$,
as both zero levels give $h=k$.

In the short-axis case the short projections on $e$ at the
mirrors are the same fixed number up to the overall sign, and
on each mixed part one is still this number. Thus $r$ is
comparable throughout. In the $e,Je$ frame the actual long pair
on an attached part uses a hyperbola
$$
        ((W-o)\cdot e)^2-((W-o)\cdot Je)^2=h_a^2-k_a^2,          \tag{12}
$$
where $o$ is the short position at the frame origin at attachment
and $h_a,k_a$ are the half-lengths there. This follows by
substitution at attachment. In particular $o=O(r)$, and
subtracting two equations shows that chords near either signed
$V$ have directions close to $Je$ modulo sign. If the specified
end is on this part, its $X=V$ stays equal to $V$ at attachment
by strong tangency and transversality to $Je$. These statements
are in the first limit, where the prescribed visit is exact.
On the mirror there $e=v_0+O(r)$. The transverse coordinates
of $X,X'$ on every mirror are $O(r)$ by (4), since $u=e$.
Strong tangency and transversality to $v_0$ imply the first
estimate of (11) there. It extends to the attached parts by
the chord estimate. Indeed a point in a narrow cone of line
$\mathbb R\tau$ from $V$, and in a narrow cone of line
$\mathbb R Je$ from distance $O(r)$ of $V$, is itself within
$O(r)$ of $V$.

In the long-length case $X$ moves on lines in direction $e$
on the intervals, and on one line in direction $e$ or $Je$
on the principal part. Starting from $V$, strong tangency
forces $X=V$ first up to an attachment if necessary, then on
the principal part, then on the remaining intervals. Hence
$|X'-V|\le r$. This covers an interval alone and the constant
case as well. In both cases the second estimate of (11) now
follows by strong tangency as the short arms shrink. These
estimates exclude both reaching the ball boundary and reaching
the pin, by II §1.

For a single principal assignment pass to the $m$ limit of the
restricted components at this test. If $X$ is constant the same
argument applies. Otherwise its movement fixes one support by
T §2, the only listed one through $V$ by generic choice, so
this support is independent even of the small test. If a line,
the germ gives local purity and hence traversal on the walk,
so the other normalized long copy too is locally on this line.
Take the ball inside these neighborhoods. Thus $D$ is parallel
to its direction and the pin is excluded there. With perpendicular
long lines, both variations are bounded by that of the midpoint,
so there is no exit. The only possible escape is the parallel
assignment, which has no attachments and persists on the whole
family by G.

If nonlinear, the long support contains both signs of $V$ for
all sufficiently small tests. Indeed one slot gives $V$ in
normalization and its opposite approaches $-V$ in actual
relative signs. By the intersection exclusions this fixed
support must be centered at zero. Any attachment would require
a short slot at zero, excluded on the families by the positive
minimum at this test. Thus this assignment too persists on the
whole family.

In using persistence we have a nonconstant projection in the
restricted limit. The corresponding assignment is already
forced at sufficiently late fixed stages by the common support
and G's agreement at nodes. For the two persistent cases take
the $m$ limit on the full families. A mark there is impossible
since the long gate on its radial line avoids the persistent
support, including its negative. If this limit reaches the
assigned pin some short slot must move. Otherwise the short
pair at the end already gives the forbidden determinant sign
against the actual displacement by the corner clearance, since
its positions agree with a pin pair. On parallels the moving
slot fixes its line. The opposite line in the limit is its
negative, by the normal midpoint equation and the long positions
at the end. In the nonlinear long case, a moving short slot
fixes its complementary level, or the level is zero. Both
cases contradict the exclusions of II §1, even if it is the
other short slot which moves. This proves the lemma.

Here and below a conclusion for sufficiently small arms follows
by excluding all sequences of failures, with the limit in $m$
taken at each fixed test before further shrinking. The same
local results apply to a single boundary or coincidence contact,
with no positive link required, by $X=V$ and strong tangency.

## IV. Coincidence classes

For this part take $\sigma=1$, $X\in K,\ X'\in-K$ in (4),
and keep the long stages fixed. Use (7)–(8). Shortening the
outer arms always means shortening **both**. We study how far
the sign at a coincidence can propagate through other coincidences,
including propagation through arbitrarily many free links.

### 1. A connected enlargement

Let $\mathscr D$ be the compact projection of the degenerate
limiting roots onto
$$
       (b,c,X),\qquad B(b)=C(c)=Y,\qquad X'=X-2Y .
$$
Forget the sheet of the square in taking this projection.
Each free link meets $\mathscr D$ over just one pair of short
times if at all by M VIII §2. The set of pairs and its individual
time projections are totally disconnected by M VIII §1.

Call a clopen subset of $\mathscr D$ admissible if membership is
constant on the coincidences of each free link. Classes are sets
inseparable by such subsets. Their relation is closed, and each
has a single pair $(b,c)$ by clopen separation. Regard a class
as its set of long pairs $(X,X')$. **Enlarge it to a continuum
$E$** by adding the long-pair projections of all free links
whose coincidences are in the class and give a disconnected
set of long pairs, then taking closure.

Indeed if $E$ splits into two disjoint nonempty compact sets,
the split induces one of the class respecting all free links.
Each added connected image meets the class, and a connected
coincidence set cannot split either. The relation of belonging
to the coincidences of one free link is closed by compactness.
Thus near the class take disjoint neighborhoods of its two
parts without any pair in that relation across the neighborhoods.
Within their union take a clopen admissible neighborhood of the
class, intersecting finitely many admissible clopens by compactness
of the complement. Splitting it by the two neighborhoods gives
an admissible separation, impossible.

There are only two kinds of additions.

* **Conic.** Both long positions in actual signs are on a single
  listed nonlinear rectangular hyperbola centered at $Y$.
* **Tree.** The approximating families use a single short mirror
  axis, with attached parts as in (12). Its limiting line $L_0$
  passes through $Y$. At $Y$ there is a straight germ parallel or
  perpendicular to $L_0$. In particular the number of possible
  $L_0$ at this class is bounded absolutely by C §9a.

To verify the list, at least one short position moves in an
addition, or the whole link would be coincident. Both long
positions move because there are two distinct coincident pairs.
For a single principal assignment on parallels the three moving
supports stabilize by M IV §4. Their normal offsets fix the fourth
already before taking the limit by the midpoint equation.
The two short lines must be distinct, excluding coincidence.
On perpendicular long lines the midpoint determines the long
pair, allowing only one pair. The same holds with intervals
changing only the long length attached to that assignment.
Indeed a coincidence in a limiting interval contains that entire
interval to attachment in its coincidence set. Take limits of
the intervals including their attachments. The attaching long
pair at coincidence is unique by the limiting perpendicular lines.
This gives a connected set of coincident pairs. An interval alone
keeps both short positions fixed.

Suppose instead the long support is nonlinear and fixes the
frame. With perpendicular short lines we get the first addition
since the frame origin is $Y$. With both levels nonlinear the
short level is fixed by short movement. At coincidence $u$ is
normal to it, by factoring the quadratic chord identity before
taking limits. In the assigned frame about $o$, with long level
$2xy=q\ne0$ and short level $x^2-y^2=p\ne0$, averaging the long
equations gives
$$
        q=2(Y-o)_x(Y-o)_y+2h^2u_xu_y .
$$
The product $u_xu_y$ cannot vanish since the normal is parallel
to $((Y-o)_x,-(Y-o)_y)$. Hence $h$ and the long pair are unique,
with the direction sign fixed by (8). In the remaining network
case one short position always lies on the main line, giving
$Y\in L_0$. The moving short projection gives the claimed germ
by M VIII §2. This proves the list.

### 2. What happens near a pure straight interval

We give the local argument for a tree link, including one
with only a single coincidence provided its long pair moves.
Write $e$ for the directed normal to $L_0$ in the sense of $u$
on the mirrors. **Uniformly on such links as the tests shrink,
$X$ has direction approaching $e$.** On the mirrors this follows
from (4). Off them use (12) and the connected part up to
attachment from G. Each such long projection has diameter
tending uniformly to zero. Otherwise one support stabilizes
by M IV §4, whereas its center is a short position tending
to zero but nonzero at every sufficiently late stage of each
test by III §1. These arguments apply at the approximating
stages and then to the links.

Here is a second fact, local at a fixed test. Suppose one
normalized long slot is in an open set where its copy of $K$
is confined to a line. Suppose in addition either that the
other slot is similarly confined or that the first slot is
unavailable as a gate in this open set. Then on this part of
the moving long-pair image of a tree link we have exactly
$$
                X'=-R_{L_0}(X) ,                              \tag{13}
$$
where $R$ is line reflection.

Indeed restrict about any such pair by taking on the approximants
the component inside a small closed neighborhood through the
approaching member. Take it small enough to miss some other
long pair of the link, so the component reaches its boundary.
On the restricted components the only possible nonconstant
motion of the long pair is mirror motion. On a connected
principal piece of (12) the confined slot is constant since
a line meets its support finitely. If both are confined they
are both constant. Otherwise fixing also any one of the finitely
many gates in the other three slots gives only finitely many
plane tuples. For fixed adjacent slots the next lies on a circle,
and for fixed opposite slots the remaining pair lies on a
perpendicular bisector with fixed midpoint, on two distinct
perpendicular lines. This proves constancy there too. Thus any
attached part has the long pair of its attachment, and a single
principal part could not reach the boundary. Here we apply G
also to restrictions. An off-direction principal piece retains
its assignment from the network by G §6. At the common direction
the short-axis relation holds directly. Passing to the limit
gives (13), without any path lifting on a link.

In such an open set a conic addition cannot enter, since a
nontrivial connected projection on the conic cannot meet an
open set confined to a line. It follows that **locally in $E$**
we need consider just the coincidence relation $X'=X-2Y$ and
the finitely many relations (13). This passes to closure at
each fixed test. For an individual tree link the relation (13)
alone suffices.

### 3. Shifted intervals

Let $L$ be a fixed line with unit direction $d$, and take
nontrivial maximal closed intervals $J_1$ in $K\cap L$ and $J_2$
in $(-K)\cap L$. For small nonzero $v$ consider
$$
       F_v=\{(X,X')\in J_1\times J_2:X-X'=2vd\}.                \tag{14}
$$
If $Y=vd$, a class meeting $F_v$ lies entirely in $F_v$, for all
sufficiently small tests. We need also an individual link version.
If $L$ is radial and a tree link with long movement meets $F_v$
with $L_0$ perpendicular to $L$ at $vd$, the whole long-pair
image lies in $F_v$ whether or not $Y=vd$ was assumed.

To prove these assertions, at each point of $F_v$ one slot is
locally pure on its line, since the two finite sets of exceptions
in C Theorem 5, counting endpoints, cannot occur simultaneously
for small nonzero shifts. If the other is exceptional, the pure
slot is away from the finite list of long gates for such shifts,
since it differs from a fixed exceptional position by $2vd$ up
to sign. Thus §2 applies on a neighborhood of each pair.

First suppose $L$ radial. At any member of $F_v$ satisfying
(13) the normal $e$ is parallel to $d$ since $X+X'$ is, and
$L_0$ passes through $vd$. For a class with $Y=vd$ use the
finiteness of (13) at this test to retain only relations
satisfied at the given pair in a small neighborhood. Both
coincidence and (13) now put both slots on $L$ with precisely
the indicated shift, since one is confined there. This holds
also for the individual link in the assertion. We only need
neighborhoods of the compact intersection with $F_v$, where
$X+X'$ stays away from zero. A connected exit from this
intersection is impossible. Otherwise the component through
a point of the intersection in a smaller closed neighborhood
would reach the boundary. Each of its projected intervals
would have to stay in its own maximal interval, a contradiction.

Now suppose $L$ nonradial and $Y=vd$. A member of $F_v$ in
the closure of the tree additions satisfies one of the finite
relations (13). Fix that relation on a sequence approaching
the member. The diameters of the long-pair projections cannot
tend to zero. Otherwise entire additions would eventually be
in this neighborhood with (13) throughout, in which there
is at most one coincidence pair. Indeed at coincidence $X$
lies on the line $Y+\mathbb R e$, and $e$ is not parallel to
$d$ since $X+X'$ at the member of $F_v$ is not. Intersect
using the confined slot.

Thus connected portions in the neighborhood reach out a
positive distance in a limit from that member and obey (13).
If one slot is exceptional at $W$, this gives a straight germ
at $W$ on the reflected line of the other slot. Its direction
is impossible for all sufficiently small nonzero shifts.
At fixed $W$, $e$ is along $W\pm vd$, varying strictly with
$v$ since $L$ is nonradial. The reflected direction therefore
varies strictly, whereas there are only finitely many germs
at each of finitely many $W$, by C §9a.

If both slots are pure, motion in (13) requires reflection
to preserve the direction of $L$. This leaves $e\perp d$.
Writing $V$ for the foot on $L$ from zero, we then have
$$
        X=V+vd,\quad X'=V-vd,\quad L_0=\mathbb R d .
$$
If this occurs for arbitrarily small tests, take a subsequence
with $v$ of fixed sign. The two intervals contain the respective
punctured sides from $V$ for small distances, with local purity
throughout by C Theorem 5. For a tree addition approaching
this pair with the indicated $L_0$, the relation near the pair
has the form
$$
                 X=V+sd,\qquad X'=V-sd,\qquad D=2sd .
$$
It persists on the whole addition. Indeed $|s|$ stays bounded
away from zero in the fixed test by the quadrant and III §1,
and is uniformly small by the outer arms. These restrictions
keep the indicated relation compactly inside the punctured
sides, where it is relatively open on the connected image by
(13). But it allows just $s=v$ at coincidence. This again
contradicts two distinct coincidence pairs in the addition.

We have proved that in a neighborhood in $E$ of the intersection
with $F_v$ only the coincidence relation remains in the nonradial
case. The connected-exit argument for the radial case applies
unchanged. This proves the assertions for shifted intervals.

### 4. Large classes

**Size lemma.** If classes have diameter bounded below as the
tests shrink, then on a subsequence they all lie on fixed
intervals as in (14), with $Y$ parallel to that line.

Take $Y_j\to0$ distinct with directions tending to $d_0$. In
a Hausdorff limit the enlargements $E_j$ of §1 give a nontrivial
continuum on the diagonal, since $X-X'$ is uniformly small.
Identify this limit with a continuum in $K\cap(-K)$ off zero.
All tree additions approach a fixed finite union of radial
lines, by the germ bound in §1 and the uniform direction
estimate of §2, passing to limits of the finite lists.

If the limit is contained in this union it contains a radial
segment. Otherwise take a nontrivial compact connected part off
the union. There is a Lipschitz graph interval free simultaneously
in $K$ and in $-K$, by C Theorems 5–6 applied twice and restriction.
All late $X$ projections of $E_j$ contain a common nontrivial
subinterval after passing to a subsequence. Indeed in a small
free graph neighborhood of an inner point use a component through
a nearby point reaching the boundary, keeping some other limit
point outside the neighborhood. Take one side on a subsequence.

Off a countable set in the common subinterval, each position
$X$ belongs to the actual classes for all sufficiently large $j$.
It is away from the tree additions for large $j$. Even after
closure a point outside the actual class projection can then
only belong to a listed conic centered at $Y_j$. Indeed the
connected additions approaching it meet the class and so have
diameter bounded below at this $j$, fixing such a support.
Supports for different $Y_j$ intersect finitely. This proves
the assertion, so $X-2Y_j\in-K$ for all large $j$ at each
such position. By freeness the tangent at each differentiability
point there is parallel to $d_0$. Integration gives a straight
segment parallel to $d_0$.

Choose a position inside the resulting segment, radial or
parallel to $d_0$, where both copies are locally pure. On a
nonradial line also avoid its perpendicular foot. Fix the
respective maximal intervals. For all late $j$ a class pair
or a pair in an addition has both slots in these pure intervals,
since $X-X'$ is uniformly small. A conic addition cannot enter.
On a tree addition (13) holds locally and both slots must be
able to move along the line, since the connected image reaches
other pairs. Thus in the nonradial case it would have to use
the perpendicular normal $e$ and the two positions would be
symmetric about the foot, excluded by the neighborhood.
On a radial line $e$ is parallel to the line and $L_0$ is
perpendicular at $vd$, with $2vd=X-X'=D\ne0$. The individual
link assertion of §3 puts the entire addition on the shifted
intervals, so at coincidence $Y_j=vd$. In all cases the class
itself now meets a shifted interval pair and $Y_j$ is parallel
to that line. Apply §3 to the class. This proves the size lemma.

### 5. Classes reached from a regular end

Use a test with two regular ends $V_i$ as in III §2, off every
common listed line or common listed centered nonlinear support.
Call a class reached from a face if it contains a direct
coincidence there or one on a free link meeting the face.

**Separation lemma.** For sufficiently small tests the classes
reached from the two long faces are disjoint. Neither collection
meets the coincidences of any marked link.

At a coincidence reached from a long face use III §2.
There are three possibilities as the tests shrink.

1. $V_i$ is on a straight germ. By purity and §3 the class
   is on the two fixed shifted intervals on its nonradial
   line. $Y$ is exactly parallel to this line.
2. Without a straight germ, the coincidence long positions
   tend to $V_i$ and $Y$ tends in direction to its tangent
   modulo sign. The class shrinks by §4, since otherwise
   $V_i$ belongs to a fixed straight interval.
3. Both positions at the coincidence lie on a fixed listed
   nonlinear rectangular hyperbola centered at zero through
   $V_i$. At any limiting position of the two, $Y$ tends
   in direction to the tangent there. The class shrinks by
   §4 since the two distinct positions with difference
   tending to zero cannot also lie on one fixed line.

The two collections cannot intersect. Two shifted descriptions
would use the same line, since a coincidence gives two distinct
positions on it. With just one shifted description the other
would put its end on that line in the limit or use a fixed
nonlinear support meeting the line in only finitely many points.
Otherwise both long positions from either end tend to the same
$V$ in a shrinking class. Two localized ends would coincide,
and one localized and one nonlinear would give a support
through both. Two nonlinear supports have the same tangent
at $V$, since $Y$ is the same. A centered rectangular hyperbola
is determined by a nonzero position and tangent there. Indeed
evaluation of a traceless symmetric matrix on $V$ is a linear
isomorphism onto the plane and the normal prescribes that
value up to scalar. Thus all cases contradict the end choices.

It remains to prove the assertion about marks. Suppose from
one of these classes at a coincidence $(X_*,X'_*)$ a marked
link is available. Use a sequence of shrinking tests and take
subsequences so that
$$
       X_*,X'_*\to V,\qquad Y/|Y|\to d_0,\qquad
                         d_0\nparallel V .                    \tag{15}
$$
This follows in all three cases above, including the shifted
intervals. The position $V$ misses every eligible radial long
gate up to sign. In the first and third cases this uses the
intersection exclusions on gates in I §1, in the second the
regular end choice. Thus the coincidence is not a limiting
mark, and a free bridge to such a mark has long movement
bounded below, as the finite long list is fixed. The limiting
marked long positions at each test are on a fixed radial line
$L$ after taking a subsequence.

A bridge on a single principal assignment is impossible.
Both long supports stabilize by the movement. Their normalized
copies must coincide since $X-X'$ tends to zero on the entire
moving continuum, ruling out perpendicular lines. The marked
gate forces its support to equal $L$, ruling out nonlinear
supports and then opposite parallel lines, which must be
distinct. For a tree bridge the limiting long motion lies on
$L$ by §2 and (13) at the marked direction. More explicitly
all long directions approach one $e$ by (12), hence the
direction of $L$ since the bridge reaches a limiting mark.
It gives a nontrivial segment covered by both copies in
the limit. As in §4 choose a pure position in both, and use
the individual link assertion of §3 there. This gives $Y$
on $L$ and $V$ on $L$, contrary to (15).

The remaining bridges use mirror intervals varying just the
long length. On an interval alone the short pair is fixed,
hence coincident throughout. The midpoint $Y$ at the limiting
mark would be radial along $L$, and $V$ on that line too,
impossible. Otherwise the intervals are attached to one
mixed assignment with perpendicular long lines through an
origin $o$. On it the long variation is bounded by a constant
times the short disk radius by the midpoint equation. So
one attached interval has length bounded below in the long
positions. At attachment one long slot equals $o$ and the
other lies on the axis of the intervals. The same slot is
at $o$ at all attachments, since it is the one assigned the
perpendicular.

The axis stabilizes already on the approximating stages by
the length bound. The long positions converge uniformly in
distance to this line by the small variation on the mixed
assignment. Thus the line contains opposite positions and
the limiting long gate up to sign, so equals $L$. In particular
$V\in L$. These stabilizations use first a subsequence at
each fixed test, then a subsequence of tests, with just
finitely many possible intervals of the indicated minimum
length.

If $L$ is vertical the short positions at the limiting mark
must coincide on it, since reflection preserves both in the
closed quadrant. By M VIII §2 this is the same short pair
as at the coincidence, contrary to (15). Otherwise $L$ has
direction strictly inside the quadrant by (8). Use
$l=V/|V|,\ n_l=Jl$. By (15) the coincidence is off $L$ in
its midpoint for late tests, so is supplied by the mixed
assignment. The perpendicular long slot sweeps a segment from
$o$ of positive length at each such test. Since $o$ belongs
also to a straight interval of the axis of length bounded
below from the mirror attachment, there are only finitely
many choices for $o$ by C Theorem 5. Fix it as above. It
must be $V$ if the perpendicular slot is $X$, and $-V$ in
the other case.

In the first case the coincidence satisfies
$$
       X_*=V+2(Y\cdot n_l)n_l,\qquad
       X'_*=V-2(Y\cdot l)l .                                  \tag{16}
$$
For the second interchange the two positions and negate the
displacements. Both positions are locally pure on their
indicated lines for late tests. For the perpendicular one
use the swept segments, choosing one side on a subsequence,
and (15). For the other the long mirror motion starts in
normalized coordinates at $V-2x l$ in the first case, with
$x>0$ the midpoint projection at attachment tending to zero.
This is positive by the strict projection margin on the
quadrant, also on sufficiently late approximants at each
test. The motion of length bounded below gives a fixed punctured
segment on that side of $V$. Indeed either a late interval
includes it, or the union and closure of the intervals do.
Now $Y\cdot l>0$ and C Theorem 5 gives purity there too.
The other case uses the opposite side.

At (16) the class is a singleton. In the enlarged continuum
near this member, the coincidence condition on two transverse
lines isolates the pair, and conic additions are impossible.
A tree addition would obey (13) locally and reflect the two
directions into one another. But at such pairs its normal
is $u$, arbitrarily close to $l$, so this too is impossible.
Hence the pair is isolated in the continuum. This contradicts
each of the three possibilities at the start. A fixed nonradial
line or a fixed nonlinear support cannot contain infinitely
many different radial members of (16) tending to $V$. In
the localized case there is no straight germ at $V$. This
proves the separation lemma.

## V. Separating the angular intervals

**Overlap theorem.** Suppose at least one limiting interval is
nontrivial. Then the intervals are disjoint, or meet at a
common endpoint and have equal positive lengths.

### 1. Naming the arms

Suppose the intervals meet and this conclusion fails. With
two oscillating arms name the longer one $B$ and reflect the
quadrant if needed to put the highest endpoint on $B$. Use
either arm in a tie with the same convention. Thus
$$
 \alpha=\max I_B\ge\max I_C,\qquad \beta=\min I_C .
$$
If there is a singleton, reflect to make it nonhorizontal.
When it is the highest endpoint name it $B$, otherwise name
the nontrivial interval $B$. We still have these relations.
In all cases $\alpha>\beta$ and the bisector
$\phi=(\alpha+\beta)/2$ is interior to a limiting interval.
Indeed otherwise $\max I_C\le\phi\le\min I_B$, so the intervals
could only touch there, with equal lengths.

On that arm choose a small angular excursion above $\phi$
with two regular contacts near the ends by I §§4–5 and (6).
The rest of this proof only needs these contacts on a
positive excursion, including the support exclusions and
the two derivative signs. Take
the positive comparison $\sigma=1$ with the two ends, keeping
the intervening angles strictly above $\phi$. At either end
both the angular derivative and the $U$ derivative are positive
going into the test. The ends meet the exclusions of IV §5.
Use (7)–(9) with $\epsilon_0<\eta$, decreasing $\eta$ in
advance so that every oscillating interval has length above
$10\eta$. Take long stages sufficiently late, then take both
outer arms sufficiently small. Each of their angles is within
$\eta$ of its limiting interval.

### 2. Which side of a pin to use

For each end make the choice in II §1 between the high $B$
pin and the low $C$ pin so that **all classes reached from
the end have their coincidence $Y$ strictly across $\phi$
from the pin**, with fixed angular slack. Here and below
this means for sufficiently late long stages and then
sufficiently small outer arms.

Write $\theta$ for the angle of the end, $\omega$ for the
angle of (6), so $\omega<\phi<\theta$. If the tangent line
has a representative of angle $\gamma$ in the quadrant,
the two derivative signs give either $\gamma<\omega$ or
$\gamma>\theta$, by taking determinants with the position
and with (6). In the first case pin $B$ high, forcing sums
at least as high as $\omega$ up to small errors. In the
second pin $C$ low, forcing sums at most as high as $\omega$.
This proves the assertion for localized or shifted classes
in IV §5. If the line misses the quadrant in both directions
these classes are impossible and either pin forces the sign.

For the centered hyperbola alternative write its tangent angle
modulo $\pi$ as $a-\theta$, $0\le a<\pi$. This follows from
its traceless symmetric matrix. Use $C$ low when $a>2\theta$,
$B$ high when $a<2\theta$, agreeing with the preceding choices
when a representative exists. Equality would give a radial
tangent. At a limiting coincidence position $V$ on this
support we can use $\arg V\ge\theta-o(1)$ as the long stages
increase. Indeed otherwise take a sequence of increasing
long stages with shrinking tests after each choice. The
whole intervening parameter interval from the end to the
coincidence on the original $z$ lies on the support in
the limit by III §2 and uniform approximation. Its angle
strictly increases going in, by the angular derivative,
injectivity and absence of radial tangents. A zero parameter
interval gives the same angle. The angle cannot cross $a/2$.
Thus for $a>2\theta$ we have $a-\arg V>\arg V$ in the
limit, giving a coincidence direction above $\phi$ if
available in the quadrant. For $a<2\theta$ we have
$a-\arg V\le a-\theta<\omega$ in the limit. A negative
representative cannot reenter the quadrant modulo $\pi$,
since $a-\arg V>-\pi/2$. Equality would require $a=0$
and a vertical radial tangent. This proves the assertion
also with a quadrant edge on the long passage.

If the indicated arm is a singleton the class is impossible
since $Y$ lies also on that arm. Use the other arm as the
physical pin as in II §1.

We can now arrange **one side in parameter at each pin**
on which no free link from that pin reaches a class prescribed
by its corresponding end. Test first any pin with the exclusions
in II §1. If there were continuations on both sides to such
classes, their paths on the pinned arm would go from the pin
to positions $Y_1,Y_2$ strictly across $\phi$. The two
continuations may come from different links or tests with
the given long stages and bound on the outer arms. By M VIII §2
the initial supports agree at the pin by the intersection
exclusion there.

If nonlinear, both paths lie on the same injectively traversed
branch. At a coincidence the normal there is along $u$ by
factoring the short quadratic chord equation before taking
limits. This also holds for the short pair kept fixed on
an attached interval varying only the long length. The two
end normals have representatives in (8), an interval of
length less than $\pi/2$. The same holds on the whole arc,
since normals along a branch of a rectangular hyperbola turn
monotonically by less than $\pi/2$, as seen on $xy=$ constant.
Thus $Z\mapsto\det(p_\phi,Z)$ is strictly monotone on the
arc, since the chosen normals have positive projection on
$p_\phi$. This is impossible with both ends across from
the pin.

For a straight start the path to a coincidence has at most
two segments. Indeed if there is a bend on the tree the
coincidence is on the main line. The first segment is parallel
to the long mirror direction, the last perpendicular to it.
No last direction of a bent path can be a first direction
of another bent path, by (8). On opposite sides of the pin
the travel on the common first line starts in opposite senses
by absence of retracing. On one side the angle runs farther
toward the extreme, or is constant. Thus this side must bend,
by monotonicity of angle on one straight segment.

Place a new pin on the second segment, still in the extreme
window but strictly less extreme than the bend. Choose its
parameter side toward the bend. The centered quadratic is
nonconstant along this nonradial line. For the parallel
exclusion, the line to avoid is parallel to $Y_i$ by the
shifted description and the second segment is not, since
its angle changes up to $Y_i$. Thus the exclusions can
still be imposed. Any continuation on the chosen side
would have to start on this very line and bend, which we
just excluded. The pin can be taken arbitrarily early even
after the change, since a bounded number of segments from
arbitrarily early times cannot reach any fixed positive
time on an oscillating arm.

### 3. Low visits

Call a visit low if its angle is below $\beta+\eta$.
At every limiting mark **both angles** are at least
$\beta+7\eta$. Indeed they sum to twice the radial mark
angle, at least $2\phi+8\eta$, and neither exceeds
$\alpha+\eta$. When $C$ is a singleton there are no marks.

On either oscillating arm **no low visit separates any two
limiting marks or coincidences of one marked link**. We prove
this for $C$ when it oscillates. The proof for $B$ is
identical. It suffices to show that a free bridge between
marks, or from a coincidence to a mark, contains no low visit
in the $c$ interval between the indicated ends. Indeed if
marks were separated take the bridge by T §1 splitting the
marks at the low parameter. Each coincidence can be connected
to a mark as in III §1.

In an ambient network $u=e$ at the limiting marks. Use M VIII §2
on the bridges. In the tree case the two short slots at each
marked end lie on the main line. Between marked ends the
$C$ passage follows this line. From a mark with short positions
$V,W$ to a coincidence $Y$, the two simple short paths in the
tree meet only at $Y$ or would repeat an arc. Thus $Y$ is on
the segment $VW$, including the constant-slot case. For a
nonlinear short support both positions are on the same level
of a mixed assignment. Its normals modulo sign at all the
visited positions are in (8) up to an error tending to zero
with the arm sizes by M VIII §2, using the attachment if only
the long length changes. Consequently the coordinate
$$
                         Z\longmapsto\det(p_{\beta+2\eta},Z)
$$
is strictly monotone on the traversed branch arc. Indeed
$0<\beta+2\eta<\pi/2$ and $\epsilon_0<\eta$ give positive
projection of these normals, consistently oriented. From
a mark to a coincidence the two short arcs again have
disjoint interiors by no retracing, so together they are
the branch arc between the two marked short positions.
The same coordinate is positive at both ends, as it is
on each of the straight segments above. These arguments
also cover a fixed short pair.

For families in a single principal assignment we can argue
on the entire link. Any short movement with a coincidence
or two distinct marked values gives a positive member in
the limit, since the coincidence times are totally disconnected.
Use T §2. If the long support were nonlinear it would be
listed and contain the indicated long gate on its listed
line, excluded by genericity. On parallels the $C$ passage
is straight, and a coincidence cannot have both slots
moving on distinct parallels. With perpendicular long
lines use the same mixed nonlinear argument as before.
This proves the low-visit assertion in every case.

In particular no link spans twenty low visits alternating
with angles above $\beta+3\eta$. On a free link each short
passage uses at most three straight segments or a single
branch. There are at most two angular tangencies on a
nonlinear branch, by intersecting with the polar line of
zero. On a marked link the interval of marked parameters
contains no low visits. Ten successive low visits would
therefore lie strictly to one side, where a connected
crossing of their interval is free by T §1. This is
again impossible.

With both arms oscillating the same alternation bound
holds on $B$ with $\beta$ replaced by $\min I_B$, even
when this is larger. Indeed at a mark
$$
     \arg B\ \ge\ \alpha+\beta-\max I_C+7\eta
                   \ \ge\ \min I_B+7\eta
$$
by our length convention. Only the barrier **between two
marks** is needed for the bound. On the bridge between
them use the $B$ path alone, with endpoints satisfying
this estimate. We do not assert this stronger barrier
from a coincidence to a mark.

### 4. Completing the comparison

Choose the auxiliary pins $Q_i$ of (7) on the selected
parameter side of $P_i$, with at least twenty angular
alternations in between. Both pins of each pair can be
taken arbitrarily early. If $Q_i$ is to be farther out,
first set aside a window for it and the alternations,
then take $P_i$ sufficiently early. A free link from
$w=i$ cannot reach its auxiliary joint by the alternation
bound. Thus the actual pin side followed on that link is
the one selected in §2.

Use $c$ for the following separation if $C$ oscillates,
otherwise $b$. In the latter case there are no marks and
both pins are on $B$, so we use alternations in $I_B$.
Choose the first pin pair, taking the high $B$ pin first
when the two pins use different arms, regardless of $w$
order. On its pin face the separating parameter is bounded
below by a positive constant. Indeed it is fixed there
or we have the high $B$ pin with a strict projection
margin throughout (8).

Choose a low visit in the separating parameter below
that bound with fifty alternations in between. Use a
value off the corresponding projection of $\mathscr D$,
by IV §1. This choice can precede the second pin by
avoiding the projection of all equal short positions
on the outer compact arms. Cut $\mathscr D$ at this
value into two clopen blocks. Every link respects the
blocks at its coincidences, by the single-pair property
or §3, and a link from the first pin can reach only
the upper block.

Now take the second pin pair sufficiently early. A link
from that pin has the parameter of its pinned arm uniformly
tending to zero as this choice tends to zero, by the
alternation bound on that arm. Thus it cannot join the
first pin if the same arm was used. With different arms
this also follows since the second pin is on $C$.
At any coincidence on such a link both parameters tend
to zero, by equality of positions and absence of further
zeros on either arm. Hence these links can reach only
the lower block.

Give each block the sign of its pin face provisionally.
Inside the blocks take disjoint admissible clopen
neighborhoods of the classes reached from the two long
ends. Keep them disjoint from the coincidences of marked
links and from classes reached from an oppositely signed
pin. This is possible by IV §5 and §2 here. The class
relation is closed, and the sets to separate are compact
by closedness of the two families of links. Thus finitely
many admissible clopens suffice. Override the provisional
sign in each neighborhood with the sign of the corresponding
long face.

Now every link respects the signs on coincidences and
boundary roots. This follows by admissibility on free
links, by §3 on marked links, and by III §1 on links
touching the $v$ faces. No link itself joins opposite
boundary signs. For the two long faces use III §2 with
the two excluded common supports, and for a long face and
its assigned pin use the same lemma. The pin-to-pin and
extra-face assertions were proved above. Pull the signs
back to all sheets of the coincidence set. This contradicts
the comparison lemma II §3, proving the overlap theorem.

## VI. The common boundary angle

We show that in the touching case
$$
         I_B=[\phi,\alpha],\quad I_C=[\beta,\phi],
         \qquad 2\phi=\alpha+\beta,\quad\beta<\phi<\alpha
$$
the actual arms sufficiently near zero are **strictly**
above and below $\phi$, respectively. Thus they have no
common position off zero there. We first prove a strip
estimate also used later.

### 1. A thin strip

In any translated orthonormal frame suppose a genuine chart
is available throughout
$$
          0.9R<x<2.1R,\qquad 0<y<3\delta R .
$$
Its directions have horizontal projection at least $c>0$
and its chord lengths exceed $20\delta R/c$. Use
$0<\delta<c/10^6$. Then two disjoint compact time intervals
of $f$ cannot both cross
$$
                   R\le x\le 2R,\qquad 0\le y\le\delta R          \tag{17}
$$
between its vertical faces, remaining in the strip. Either
sense of either crossing is allowed. The chart is required
on compact subrectangles with the stated bounds. In particular
the bottom edge need not belong to its domain.

Indeed use the full first crossing for a short slot $B$
and a subcrossing of $1.3R\le x\le1.7R$ for a second slot
$C$. Test with the genuine chart slots $A,P$ by
$$
      (A+P)/2=m(B,C),\qquad (P-A)\cdot(B-C)=0 .
$$
Take increasingly late stages for the short slots. Define
$m$ by replacing the ordinate of $(B+C)/2$ by its maximum
with a small positive number tending to zero. The targets are
now in compact subrectangles at each step and simultaneous
roots satisfy
$$
                     |x_B-x_C|\le |y_B-y_C|/c .                 \tag{18}
$$
Thus at each fixed $C$ there is odd degree by replacing the
scalar by a linear test in the first crossing parameter with
the same strict end signs. On $|B-C|\ge\rho$ for any fixed
$\rho>0$, at all sufficiently late steps no replacement
occurs on roots. Indeed (18) forces a positive lower bound
on the difference of ordinates, each at least $-o(1)$.
Thus T §1 applies to the two $C$ faces as in M VIII §1,
with the degeneracies labeled by short time pairs. We use
links of positive families on which no replacement occurs.
Outside fixed neighborhoods of the degeneracies these
conditions hold by compactness, and the family of links
is closed by diagonal choice.

There are no long gates. Thus each link meets at most
one coincident time pair by M VIII §2. A link joins the
two $C$ faces or links from them meet the same time pair,
allowing direct contacts. In particular some link has
$C$ abscissa span at least $0.2R$. By (18) both slots
move and at any tuple $|B-C|\le3\delta R/c$.

The two short projections cannot lie on a common nonlinear
hyperbola. On opposite branches both slots would be within
$3\delta R/c$ of the center by the opposite quadrants of
the asymptotes. On one branch the two projected intervals
intersect in at most a point. Thus for two tuples at the
abscissa extremes of $C$, one of the arcs from the paired
$B$ to $C$ contains the intervening $C$ arc. But its length
is at most $\sqrt2$ times its chord by monotonicity of both
asymptotic coordinates.

Consequently the $C$ projection contains a straight segment
of length at least $R/15$ by the three-segment bound. Its
horizontal span is at least $R/20$, so it contains a genuine
straight trace of span at least $R/(20\cdot156)$ by C
Theorem 5. Choose a point $B'$ on the first crossing outside
this trace in the middle third of its abscissa range, possible
by no retracing. If the trace lies on the bottom, $B'$ is
strictly above. Otherwise trim slightly to keep the trace
strictly above, retaining abscissa margins at least
$R/(100\cdot156)$ on either side of $B'$. Use a genuine
passage on the trace between the bracketing ends and actual
points tending to $B'$ for the remaining slot. Their midpoints
are compactly inside the chart, both diagonals are protected,
and the scalar has strict opposite end signs by the margins.
The odd degree now gives a genuine positive rhombus,
impossible. This proves the strip estimate.

### 2. One chart near the common ray

Suppose $B$ visits the ray at $\phi$ arbitrarily early.
The other case follows by reflection. Put $w=p_\phi$ and
use the $x,y$ frame of (6). There are arbitrarily small
complete excursions in $y>0$ with ends on the ray off zero.
Since $\phi$ is interior to the angular range of the whole
$z$, use I §§2–4 to get an upper chart in
$$
             0<|m|<r,\qquad 0<\arg m-\phi<\delta_0 .
$$
Its directions are separated above $w$ and have projection
on $w$ at least $c>0$. The long length has a fixed positive
lower bound. We can take the window as narrow as needed.

If in arbitrarily small such sectors there are time intervals
on which $y$ fails to be monotone, use one with angular width
less than half that separation. Pick two opposite regular
height crossings on this interval by I §3. By I §4 we get
a second chart on a smaller sector, with direction in the
smaller angular band up to arbitrarily small errors. These
statements hold with both signs. Thus (3) and I §5 supply
the two regular contacts needed in V on a still smaller
excursion above $\phi$. Parts II–V now give the same
contradiction. Indeed the two arms have equal lengths in
angle, so every estimate in V §§2–4 applies.

We may therefore assume $y$ monotone on every time interval
inside a sufficiently small positive sector. Take a small
excursion above $\phi$ and use a short interval from each
end, going into the excursion. Then $y$ is nondecreasing
there with zero initial value and positive inside. These
passages are injective since any return would be horizontal.

### 3. Almost horizontal motion

Call a regular visit suitable if $\theta'>0$ and $U'>0$ in
this inward orientation, writing $\theta$ for the angle.
Take $M$ sufficiently large depending on $c$, and work with
$x/y>M$. On any open interval here without suitable visits
we claim that $x$ is strictly monotone with
$$
                       |\Delta x|\ge M\Delta y                  \tag{19}
$$
for all ordered times. Indeed at every regular visit for
arclength we have
$$
                   |x'|\ge(x/y)y'
$$
by differentiating $\theta$ and $U$ and using $0<\kappa\le1$.
Here we use regularity of the visit and the countable exclusions
of I §3, without requiring either particular derivative nonzero.
If $y'=0$ use unit speed.

First work locally off the countably many exceptional lines
of I §3 for both signs, omitting also the countably many times
of W §7. There is a short time interval in one genuine trace
lying in a small chart ball and in a dendrite neighborhood.
Use I §3 and arclength, so almost all visits are regular.
From any interior position $p$ the two sides of the simple
arc are in different components of the dendrite minus $p$.
They cannot both give displacements strictly positive against
the entire chart window, nor both strictly negative. Indeed
trim genuine passages from near $p$ to the two chosen positions,
each after its last visit to a small closed ball about $p$.
The limiting trimmed traces are compact in different components,
so stay apart. In their product compare the pair consisting
of the far end of the first and near end of the second with the
opposite pair, using any joining path in their parameter rectangle.
Their differences have strict opposite signs against the window,
contradicting the degree test of T §6.

Thus at a regular time with $x'>0$ all later positions satisfy
$\Delta x\ge-2\Delta y/c$ from it, since a slightly earlier
one gives a strict negative displacement. The same inequality
holds for increments from earlier positions to that time.
For $x'<0$ use the reversed inequality with positive bound.
In particular between any regular times of opposite signs
we have $|\Delta x|\le 2\Delta y/c$. These signs cannot
both occur. If an open interval has only one sign at regular
times, integration gives strict monotonicity with (19) on
it. A maximal such interval cannot end inside the passage
by the opposite-sign estimate approaching that end. If both
signs are dense the opposite-sign estimate holds everywhere,
again contradicting the derivative bound and unit speed.
This proves the claim locally.

Let $F$ consist of the times on the open interval in question
where the local conclusion fails. It is relatively closed
and has no isolated point. Indeed at an isolated point the
two adjacent monotone intervals either combine or turn back
in $x$. In the second case take two disjoint crossings in
the common range of abscissas at distances from $R$ to $2R$
from the turning abscissa. Together their total height is at
most $4R/M$ by (19) up to the turn. Use §1 in a translated
rectangle enclosing them, first taking $M>4/\delta$ and
then $R$ sufficiently small to keep the enlarged rectangle
inside the chart and meet its length bound. This is impossible.

If $F$ is nonempty, by Baire a nonempty relatively open piece
of it lies on a single line in the image, since the remaining
exceptional times are countable. This piece cannot contain
an interval by the derivative inequality on a straight
passage, regular almost everywhere by purity. Between two
nearby times on this piece each complementary gap has endpoints
on the line and satisfies (19) with strict monotonicity up
to the ends. If the line is horizontal the entire intervening
passage is horizontal by monotonicity of $y$. Otherwise $y$
orders its distinct points strictly, and one gap forces (19)
on the line and the same sense of $x$ on all gaps. Insert
gap endpoints to obtain strict monotonicity with (19) on
the whole intervening interval. Using two times of the piece
with a third between gives a contradiction. Thus $F$ is
empty and (19) follows.

### 4. Contacts at both ends

There must be suitable visits arbitrarily near the zero-height
end. Otherwise, if the end abscissa is $x_0>0$, apply (19)
between first visits to heights $h$ and $2h$ with
$M=x_0/(5h)$ for small $h>0$. The abscissas are at least
$x_0/2$ there, giving $|\Delta x|\ge x_0/5$, contrary to
continuity.

Choose such visits at both ends off common listed lines and
common centered hyperbolas. Otherwise by the intersection
exclusions every suitable visit near either end would use
the same one of these supports. Its closure contains both
ends, necessarily at the same point since a radial line is
excluded by the angular derivative and all the other supports
meet the ray at most once. It is transverse to the ray there,
so $|\Delta x|\le L|\Delta y|$ locally on the support. Choose
$M>L$. A gap off the support between suitable visits is
impossible by (19) up to its ends. Thus both passages follow
the same support upward from the same point, contradicting
no retracing. This proves the selection.

With these contacts apply V §§2–4 exactly as in §2 above.
The contradiction proves the strict separation.

## VII. Forcing reflection of the short germs

We now have strictly separated short arms. In angular coordinates
of $Q$, write the higher and lower limiting intervals as
$$
                 [a,A],\quad[b,d],\qquad b\le d\le a\le A .
$$
At least one interval is nontrivial. If $d=a$, the actual arms
are strictly on opposite sides by Part VI.

**Reflection theorem.** The two intervals are reflections in
a ray strictly inside $Q$. The physical arms agree as sets
after this reflection in a neighborhood of zero. The reflecting
line is a listed line in $K$.

### 1. One regular contact

For all but finitely many interior angles $\theta$,
$$
                 \arg W(a,d;\theta)\ne\arg W(A,b;\theta).
$$
Indeed equality in (5) requires
$\tan(A-\theta)-\tan(a-\theta) =\tan(d-\theta)-\tan(b-\theta)$.
After clearing denominators this trigonometric identity fails
by the distinct extreme poles in the nontrivial case, and
with one singleton the inequality is immediate.

Use I §3 on an angular sweep strictly inside a nontrivial
limiting interval to obtain a regular visit $V$ avoiding
these exceptions, with nonradial tangent. Choose one of
the two sum directions transverse to this tangent. As in
II §1 pin an oscillating arm near its indicated extreme
to force that determinant sign with slack. Name that arm
$C$ for this comparison.

Near $V$ the two sides of the strong tangent, staying
angularly away from it, have opposite winding parities
about $z$. Indeed the unique visit crosses between
opposite tangent half-lines, giving odd intersection
with a short transverse segment by end signs. Thus for
one sign $\varepsilon$, sufficiently small displacements
$\varepsilon D$ as prescribed enter the odd side from $V$.
We will use (4) with $\sigma=-\varepsilon$.

Choose the following linear functional $H$ in the original
quadrant coordinates. For $\varepsilon=1$ take the sum of
the two coordinates. For $\varepsilon=-1$ take
$$
      H(Z)=\det(p_\gamma,Z),\qquad (A+d)/2<\gamma<A .
$$
Its maximum on $z$ is positive, and near the maximum set
$H(\varepsilon D)$ is bounded below per unit length of
$D$ at equal projections, for $u$ close to the radial
direction there. For the second choice the radial angle
is strictly above $\gamma$. At such angles the sum direction
is at most the short bisector, strictly below $\gamma$,
since equal projections make the lower vector at least
as long. This persists at an edge by taking limits after
normalizing the sum. If the lower unit projection vanishes
only that vector contributes in the normalized limit.
In particular $V$ cannot be in the maximum set, since the
signed displacements there lead outside.

### 2. Long stages and the edge estimate

Use compact long passages on the two copies, with cuts on
free patches near enough to zero that both cuts and the
closing chord have coordinate sum strictly below that of
the whole interval from $V$ to any near-maximum visit.
Closing either passage this way retains the parities near $V$.

Choose long stages with the following properties, for tests
indexed by $j\to\infty$.

* Both normalized long passages have the exact visit $V$
  in the first limit, with a fixed ball about $V$ free of
  eligible gates on either passage.
* On any compact angular band in the open quadrant there
  is just one finite list of eligible long gates for all
  late tests.
* The negative parts of both coordinates on the normalized
  passages are as small as desired after each choice of pins.

Indeed exhaust the open set of times with both coordinates
positive by increasing finite unions of compact intervals
each interior to the next relative to that set. Use endpoints
on free patches and include an interval about the chosen
visit in the first union. On successive differences keep
fixed stages by the splicing rule M VIII §1. Use exact
visits at $V$ on the first. Keep both coordinates positive
with slack on each difference and take approximation
errors tending to zero on later differences. After the
first $j$ differences use as accurate a final refinement
as needed on the remaining intervals. All stages may
be taken sufficiently accurate at the outset. Uniqueness
at $V$ and its omission from the first finite list give
the first assertion.

Here is a useful consequence also for a test with two regular
ends. Take $0\le b'\le b_*$ as the time on $B$ and
$c_1\le c'\le c_0$ on $C$, with $0<c_1<c_0$ and $c_1$
decreasing to zero. In (10) let $\nu>0$ be a lower bound
for both components of $N$. On vector roots
$$
  (X+X')\cdot Z\ \ge\
       \big((1-l)|Z|+l\mu\nu-o(1)\big)|Z|,\qquad Z=B,C .         \tag{20}
$$
Use $X+X'=2X'+(X-X')$ for positive $\sigma$, or
$2X+(X'-X)$ for negative $\sigma$, with the coordinate
errors made arbitrarily small after choosing $c_1$.
Take $b_*$ small after the initial long choices, then
$\mu>0$ small, then $c_0$ sufficiently small. The scalar
in (4) is strictly positive at $b_*$ by (20) for $B$
and smallness of $C$. It is strictly negative at zero by
(20) for $C$, since each fixed $[c_1,c_0]$ has a positive
minimum norm. Thus both positions are nonzero on the
roots at each test. By the strict separation of actual
directions there is no coincidence. Only fixed-test
positivity is required as the short stages tend to infinity.

### 3. One regular end and one maximum

At each test trim the normalized long passage with the larger
actual maximum of $H$ from the chosen visit at $V$ to such
a maximum, in the required time orientation. Use this as
$X(t)$, $0\le t\le1$, and the other full passage as $X'(s)$.
We can pass to subsequences of all choices. Both short copies
are available to implement $\sigma$ independently of that
choice. Take $w$ affine increasing from $c_1$ to $c_0$ and
$v$ affine increasing from zero to $b_*$. Use the prescribed
pin near the extreme at $c_1$ with all exclusions of II §1.

Prescribe plus at $t=0$ and $w=1$, minus at $w=0$.
The corner $t=w=0$ is clear as in II §3. At $t=1$ the
maximum inequality
$$
                         H(X(1))\ge H(X'(s))
$$
excludes roots by §1. The $s$ ends are clear by the cuts.
Use the fourth test $w-t$ and (10), with $N(0)$ giving
the selected odd side under the displacement $\varepsilon N(0)$
and $H(\varepsilon N(1))>0$. The open quadrant choices
are possible by the strict signs. All boundary exclusions
persist as in II §3, using (20).

After elimination of the scalar and fourth tests the
two-dimensional degree is the difference of winding
parities on closing $X'$ by its short chord, which stays
clear throughout. It is odd by the two displaced end tests.
For the parity near $V$ first take a small reference distance
on the chosen displacement ray where the parity is retained
on all sufficiently accurate approximations. The limiting
normalized $X'$ positions miss the whole interval on that
ray down to the test distance by strong tangency. Thus we
obtain the same parity on the actual approximations even
for that smaller distance.

There must be a positive family from $w=0$ to one of the
two positive prescriptions at sufficiently late fixed
short stages, by T §1 and absence of coincidences. A link
to $t=0$ is excluded by III §2. So we get families joining
the two pin faces at arbitrarily late short stages for
each test.

### 4. What a connection between pins forces

The following conclusion holds for any such connections
with the long stages and estimate of §2. Take $j\to\infty$,
choosing short stages sufficiently late at each test. In
any limit the normalized long positions are in $Q$ and (20)
holds with $l=0$ and zero error. Thus at $c_1$ both short
positions tend to zero, and at $c_0$ both stay away from
zero. Write $r=|B|+|C|$. In the limit any positive $r$
requires both short times positive.

No sequence of unmarked families can span from $r\to0$
to $r$ bounded below, by M VIII §2 and the exclusion of
initial straight rays. The same holds for a single principal
assignment. We thus have networks with common directions
$e_j\to e$ after extraction. Their marks have $u=e_j$
and $e$ is interior to $Q$. Indeed if $e$ were an edge,
both normalized long positions at any limiting mark would
be on that edge. The short sum is then parallel to the
edge, and equal projections in the quadrant force the
two short positions to coincide. Thus $r=0$ there, so
on $r\ge\rho$ for any fixed $\rho>0$ no mark occurs for
late $j$. Connected crossings from the $c_0$ face to
$r=\rho$ there, with $\rho$ decreasing slowly, would
give the excluded unmarked limit.

At marks with $r$ sufficiently small both normalized long
positions are in a fixed compact angular band about $e$
inside the quadrant. Use §2 to retain a fixed finite list
of long lines. Take $t_0>0$ small enough that for $r\le t_0$
all such marks use lines through zero by the midpoint bound.
Keep $t_0$ below the lower bound at $c_0$ and take connected
parts from the $c_1$ witness up to $r=t_0$ in this range.
They must still have marks. All their marks therefore use
one fixed radial line $L$ after subsequences, since each
direction is $e_j$ and the list is finite.

There are marked witnesses with $r\to0$ and other marked
witnesses with $r$ bounded below. Otherwise take an unmarked
crossing below the lowest marked level, or from just above
the highest marked level to $t_0$ if that highest level
tends to zero. These give the same impossibility. Thus
the limiting marked times on each arm include zero and
a strictly positive time.

At every limiting mark $C=R_L B$. This extends as a
set inclusion to the whole $B$ passage between limiting
marked times. Indeed if at an intervening time its position
were missing the reflection of the compact $C$ arm, split
the limiting marks by the sides of that time and use T §1
to obtain an unmarked bridge. At the ends of the bridge
$u=e$. By M VIII §§2–3 the two short positions in each
pair are on the main perpendicular, or their common
nonlinear support has $L$ as symmetry axis. In either
case the short intervals joining the corresponding
positions are reflections. These intervals are the
actual passages between the indicated times, by
injectivity on the tree or branch. A fixed short
projection could not span different times. This is
a contradiction. Interchanging the arms gives the
other inclusion.

On each compact arm only the initial time gives zero.
Thus the two physical germs agree after reflection in
$L$, which carries a listed interval by the gate choice.
The two limiting intervals are reflections as well,
proving the reflection theorem. We record also that
**every limiting mark direction in this construction
must be the reflecting direction for the two intervals**.
It is unique since it bisects their angular midpoints.

## From reflection to the sector theorem

Part VII leaves two reflected germs. The [ordered descent and final turn arguments](reflected-turns.md#descents) treat that remaining case, including a common boundary angle. They retain the notation of the earlier separated-ranges argument.
