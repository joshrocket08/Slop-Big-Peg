# One vertical mirror at a center with two opposite rays

[Weak rhombic Big Peg](../README.md) · Mirror axes · Partial results · [† Supplementary references](#supplementary-references)

Use [the integer test](one-axis.md) on the walk of
[C, Appendix W](../compact/compact.md). Use
[S and G](../compact/straight-traversals.md),
[N](../compact/continuation.md) and
[Matching](../matching/matching.md).
Assume $0$ has at least two visits and the only rays at $0$ on
$f$ are the two vertical rays. Write $E=f^{-1}(0)$.

**Proposition.** The integer test works with $\Sigma$ enlarged
by the following pairs, retaining the requirement that both
complementary closed time arcs meet $E$:
$$
                (x,y),\quad(-x,y),\quad x\ne0,
$$
provided the whole vertical segment from $0$ to $(0,2y)$ is
traversed on one interval of $f$. In fact one can weight just
**one excursion containing a vertical germ**. The test also
permits whole mirror jumps on arbitrary axes as in the centered
mirror reduction, with the two matched excursions strictly on
opposite sides except at their zero ends.

The segment condition holds on a vertical mirror motion with two
on-axis slots starting at distinct zero visits. Indeed each moving
on-axis slot uses an injective traversal through zero or from zero
on its projected time interval. The two traversals cannot use
the same vertical germ by uniqueness on straight interiors, and the
sum of the two ordinates is $2y$. The enlarged relation is compact.
The only possible problem would be $x\to0$ at nonzero limiting $y$.
A limiting vertical traversal to $2y$ would then have $y$ in its
interior. Its visit is unique by S, so the walk is locally confined
to the vertical near that position, impossible.

The proof develops the folded comparison of
one mirror[†](#ref-one-mirror) without a length assumption.
Only one pair of excursions is used.

## 1. Marking a product of excursions

Write S for point reflection and V for reflection in the vertical.
In a closed excursion $I$ at zero mark the closed intervals of the
excursions off the union of the two axes. There is at least one:
a return on the cross alone repeats an interval. Two marks are
equivalent when their paths in $(|x|,|y|)$ agree up to monotone
reparametrization in either sense. There is at most one per
quadrant by the unique free visits of N §2. The orientation of a
match is unique for the same reason.

Consider the enlarged relation in $I\times J$ for two distinct
excursions. Its points over the axes have both positions on the axes.
A continuum matching one closed mark with another, off the axes
in the interiors, is a monotone graph between its projections by
the singleton-fiber argument of C §2 applied after the coordinate
reflections. In particular in the product of the two closed marks
a component can meet two different axis pairs only by matching the
whole marks. They must be on opposite sides of the vertical.
A mark with a nonzero vertical endpoint can only be matched by S,
by the definition at that endpoint.

Here is a precise counting rule. Give finitely many marks integer
weights. Count passed weights up to any axis time, putting a
weight in the interior of its mark. The sum of these counts on
the two excursions is constant on the axis pairs of every component
of the relation in $I\times J$, provided on each possible whole
match the weights sum to zero after multiplying the second by the
orientation of the match. Indeed, on the product of two closed
marks the count on the axis pairs extends to a continuous integer
function by compact component separation. These extensions fit
together. Use constant counts on unweighted marks. For a weighted
mark against a shrinking mark the matched portion stays arbitrarily
close to its two ends in time by the common distance to the axes.
Use the constant end counts in those disjoint neighborhoods. Only
finitely many products remain. This proves the rule, including
for weights chosen just on this product.

Thus excursion weights satisfying zero total increment between
any two corners of each product in one component suffice for
the integer test. One can extend the prescribed $H(s)+H(t)$
directly in each closed product by clopen separation there,
on the chosen real lifts. For products against shrinking
excursions use exactly the end-neighborhood argument above,
now by common distance to zero. There are only finitely many
weighted excursions. This constructs (2) of the integer test,
including its symmetry by taking the smaller value under exchange.
It remains to get a nonzero sum of excursion weights.

We use one consequence of the counting rule. Suppose a component
joins corners crossing a whole excursion in one projection.
If the marks involved have unique possible partners, then the
other excursion must be crossed too, and the two are matched in
order, possibly after reversing the second. Indeed weight one
mark and its possible partner with the required signs. A missing
partner or a wrong orientation is impossible. Apply this to
both projections. The order is forced since at each paired axis
time the sets of already crossed marks agree under the pairing.
Every axis time occurs by connectedness. The ordered matching
extends across the axes by S. For detail, the endpoints match by S
because S and V agree on the horizontal. Take the closure of
the order correspondence. Any time gap at a single argument
would run on the cross with equal end positions, impossible.
The remaining complementary intervals run simply on the cross
and are determined by their ends, so the correspondence extends
there as well. If one excursion has only marks with nonzero
vertical endpoints, the same argument applies: a mark of the
other has at most one possible partner in the first by the
forced S rule.

## 2. Reduction to paired passages

Fix an excursion $I$ containing a vertical germ. We claim no
component in a product with another excursion $J$ joins two
corners crossing $I$. Suppose otherwise. There is an off-vertical
interval with a nonzero vertical end, and every component off the
vertical in it has such an end, since otherwise the component
would be the entire excursion. If none reaches a nonzero horizontal
position, all its marks are forced S. Section 1 gives a whole S
match, contrary to Matching. Otherwise a mark runs between the two
nonzero axes. Its S partner is required, and $J$ must also be
crossed, by weighting this forced pair alone in the product.
Normalize the former mark to the first quadrant.

No fourth-quadrant mark has an S partner. Indeed the first-quadrant
passage crosses every perpendicular to it in angle, so the angular
comparison of Matching I puts this whole open mark on one line
or centered rectangular hyperbola, by overlap. A radial line would
require a return on a ray. The other supports stay away from zero
and can meet a given ray at most once on the branch. Hence this
would also be a passage between the two axes. A centered nonlinear
rectangular hyperbola cannot contain a bounded such passage, since
its open angular range on a branch has width $\pi/2$. Both passages
must therefore be straight by the same argument applied in reverse.
Their slopes have opposite signs. Choose perpendicular positions
on them with genuine straight interiors at both and their negatives
by C Theorem 5. These four contacts give a transverse rhombus:
midpoint uses the two independent directions, and translating the
first opposite pair oppositely on their lines changes the scalar
strictly since the first line is nonradial. This is impossible.

Each folded class now has at most three marks. Count just those
in $I,J$, giving each weight one modulo two in §1. Both
excursions are crossed, so every represented class has exactly
two such marks. They must be matchable with one mark in each
excursion, since otherwise either mark alone would suffice for
the contradiction. Section 1 gives an ordered matching. Orient
both excursions to start with the vertical germ of $I$ and its
opposite, reversing either as necessary. The other ends approach
zero in opposite open half-planes of the vertical, since the
punctured vertical germs have already been used by these starts.

From now on work **only on these two excursions**. On every
component $x>0$ we consequently have
$$
                 z=(x,y),\qquad w=(-x,v),\qquad |v|=|y|
$$
on the same parameter interval, with the left passage taken in
the matched order. At a strict S time, $y=-v>0$.
At a strict V time, $y=v\ne0$. At a nonzero vertical end S holds
on an initial part by continuity. Some component uses both types.
Indeed in an excursion with a vertical germ, every component off
the vertical has a nonzero vertical end. If it uses no V in any
component, it gives a forbidden S match. Exchange the two passages
on the component if needed.

### The two windings have one weak sign

Approximate by the uniformly converging Jordan circuits of W.
Truncate the two subarcs at a small circle about zero, taking
the last exit on the initial arm and the first entrance on the
terminal arm. Their intervening parts are outside the closed
disk. First choose the time neighborhoods of the ends, then
the radius below the positive minimum distance on the two
middle parts, then take sufficiently close approximations.
The four circle contacts have the order of the two opposite
vertical starts and two terminal contacts strictly on opposite
sides between them, by compactness at the fixed radius.
Closing each arc by its chord gives disjoint Jordan circuits.
Pass to radii decreasing to zero with the time neighborhoods
shrinking, so the circuits converge uniformly to the two
excursions, up to parametrization.

They cannot be nested along a subsequence. Suppose the one
approaching $J$ lies inside the one approaching $I$. Let $D$
be the union of the four coordinate reflections, including
the identity, of $f(I)$. It equals the same union for $f(J)$.
Every point on its exterior boundary lies on some reflected
$f(J)$, hence on the same reflection of $f(I)$. Indeed a disk
missing the latter would meet the corresponding inner circuits
but miss the outer circuits for late approximations. It would
also contain a fixed exterior point with a path to infinity
of positive clearance from $D$, impossible. The exterior
boundary contains a nontrivial continuum: for example take a
Hausdorff limit of the outer polygonal boundaries of the connected
unions of small grid squares meeting $D$. These connected
boundaries span the coordinate extremes and approach $D$ from
its exterior. But the four reflected common images are totally
disconnected by N §2. For the possible common endpoint zero,
any nontrivial continuum contains a nontrivial subcontinuum
away from zero by boundary bumping, where disjoint closed time
intervals suffice. This proves the contradiction.

Thus the approximating interiors are disjoint. Each closing
chord has the other chord on its exterior side. The ordered
endpoints just established put these exterior sides on the
same hand for the two directed chords, from terminal to initial.
The circuits have the same orientation. After extraction and
simultaneous reversal if necessary both excursion windings are
nonnegative off their respective images.

Use $\chi$ for their sum. In any open subset
of $x>0$ where all the right contacts and the reflected left
contacts use V or are horizontal, the sum
$\chi(z)+\chi(Vz)$ of the two windings is locally constant,
initially off the two images. To see this compare the oriented
pair of excursions with its reflection by subtraction. On a small disk the contributing
passages agree in pairs in the same order. One may cut out finitely
many paired intervals over a slightly larger disk whose preimages
cover the preimages of the small closed disk and whose ends miss
it. This follows by compactness in time, working strictly inside
the given open set and away from zero. Their argument changes
cancel, and on remaining intervals argument changes vary continuously
with the target in the small disk. This proves the assertion with
no integration along a rough curve. If the sum is zero it follows
by nonnegativity that there are no contacts there: every visited
open set contains an open arc of unique visits by N §2, and across
such an arc the winding jumps by one.

## 3. The pin test

Use $A=z(t),P=w(s),B=(0,l),C=(u,d)$, with $u>0$. Set
$Q=x^2-y^2=x^2-v^2$. The equations are
$$
 l=y(t)+v(s)-d,\qquad
 G=\left(x(t)-x(s)-u,\ Q(t)-Q(s)+2d(y(t)-v(s))\right)=0,
 \tag{3}
$$
and on roots
$$
                 (y(t)-v(s))(l-d)=u(x(t)+x(s)).              \tag{4}
$$
Take the two free parameters in a compact test domain. Suppose
the boundary is clear, $x(t),x(s)>0$ on roots and all resulting
$l$ lie with slack in the two short punctured genuine vertical
traversals at zero. If $C$ has no straight time neighborhood,
the degree of (3) must be even. The same holds for a separated
open part of the roots. The argument works equally on other
$A,P$ passages provided both avoid the vertical at roots and
the line $AP$ is nonvertical.

Indeed vary $C$ over a small compact nonstraight interval preserving
the clearances. Use $B$ independently on the genuine traversals
without gates, splitting by the sign of $l$. Bracket its ordinate
and eliminate it. Odd degree with the pin fixed gives, by N §§1–2,
connected positive first-limit families approaching both pin faces,
at arbitrarily late stages. In detail the limiting test degree
transfers by uniform closeness on the walk, using linear bracketing
on the genuine straight passage. Clopen separation of the two pin
faces on the compact first-limit roots would replace the pin
equation by a test nonzero throughout, retaining its boundary
signs. Every member therefore uses a gate in $A,P,C$, with none
required or counted at $B$.

On each such connected family the pin lies on one line. On a
principal part moving $C$, also $B$ moves: with fixed $B$ each
eligible gate fixes $C$ or confines it to the intersection of
its support with a fixed circle. Thus the vertical is the $B$
support and $C$ uses a line. In an attached principal part the
origin would lie on this vertical. An attachment must put $B$
there since the other three are off it. Then $BC$ is horizontal
and $AP$ vertical, impossible. On a mirror carrying $B,C$, $B$
is fixed at the intersection with the vertical and any eligible
gate fixes $C$. On a mirror carrying $A,P$, $C$ belongs to the
reflection of the vertical in this mirror. All such lines are
parallel in a network by G. Thus $C$ is confined to one line by
connectedness and finiteness, since principal attachments with
fixed $C$ do not enlarge its image. Passing to the second limit
contradicts the full nonstraight pin interval.

## 4. Passage order and pins

Suppose the square test takes the form
$$
         (x(t)-x(s)-u_n,\ H_n(t)-H_n(s)),\quad u_n\downarrow0,
 \tag{5}
$$
with $H_n\to H$ uniformly. Agreement of second signs, including
zeros, on first zeros suffices by interpolation. If every square
with boundary clearance must have even degree, any strict-side
excursion of $H$ at a level other than local extrema has equal
$x$ at its ends. Otherwise for $H_n$ take the corresponding
component about a fixed interior time. Its ends converge to the
chosen ends. On the ordered triangle with the larger-$x$ end
in the first slot at the off-diagonal corner, the boundary goes
from first coordinate $-u_n$ to a positive value and back through
opposite strict half-planes, with constant diagonal. The degree
is odd, and on the other triangle zero. For exceptional levels
take ordinary levels approaching from inside the excursion.
This last argument also covers excursion endpoints coinciding
with the ends of the test interval, by first using levels with
both crossings in the interior. Thus the image of every level
set on **any** subinterval is
connected in $(x,H)$. On the span of that level fill each
complementary interval by its common end position.

When these coordinates determine $(x,|y|)$ uniquely, nontrivial
level intervals in the folded image occur at most countably
often: on a subinterval each lifts to an actual arc by a finite
closed cover by the signed images, and each contains a relatively
open free arc by C Theorems 5–6. Thus on a stretch with $y$ of
one sign, $H$ is monotone. Otherwise two disjoint closed
subintervals cover a common nondegenerate range of levels. Their
images intersect on every level by density of singleton fibers
on the whole interval. The intersection has connected fibers
since each is an interval in $x$ on the level. Thus it contains
a nontrivial continuum, impossible by N §2.

For a strict V interval near zero take nonstraight pin centers
$(u,d)\to0$, $u>0$, with either sign of $d$. Such centers exist
if V times approach zero. Either use an initial V interval from
zero, where local straightness everywhere would give a ray, or
use shrinking whole V components. These have horizontal ends
(possibly zero), so cannot be straight. Distinct components
shrink by uniform continuity. On compact inner intervals with
fixed strict sign of $y$ the vertical clearance of §3 holds for
small pins. Equation (5) applies with $H_n=Q+2dy$. Hence $Q$ is
monotone there and on the full interval by continuity. On shrinking
V components this gives $Q>0$ in the interior, since a zero plateau
from zero gives a ray.

The same wedge $|y|<x$ holds on an initial V interval from zero.
Reflect ordinates to take $y>0$ there. If $Q$ is nonincreasing,
take $T$ small with $Q(T)<0$ since a zero plateau gives a ray.
For every small $u>0$ let $c$ be the last hit of $x=u$ before
$T$ and $d=y(c)$. Then $c\to0$. Take $t_1$ the first hit by
$Q+2dy$ of $Q(T)/2$, after $c$ for small $u$. In (3) use
$$
                 c\le t\le t_1,\qquad 0\le s\le t .
$$
On the first zero the faces $t=c$ or $s=0$ require the corner
$(c,0)$, with second test $u^2+d^2>0$. At $t=t_1$ first zeros
have negative second sign, and the diagonal misses the first
test. Interpolate the second test to a decreasing affine
function of $t$ to see odd degree. At roots $x(t)>u$, so
$Q(t)\le Q(c)$ implies $y(t)>d$ and $l>0$. Thus §3 forces
a straight neighborhood of $c$. This holds for every small
$u$. The passage crosses $x=u$ strictly there since $x>u$
just afterwards and the line is traversed injectively. The
last-hit time is therefore continuous in $u$, using compactness
on the rest up to $T$. This gives a straight germ by overlap,
impossible. This proves the wedge assertion.

Choose a sequence of nonstraight centers with $u>0,d\ge0$ and
$d/u\to\lambda\in[0,\infty]$. If V times approach zero take
a bounded ratio by the wedge assertion, using a half-turn
if necessary, which keeps the S convention. Otherwise near
zero all right positions are S or horizontal. Off-vertical
positions must approach zero since two visits cannot be supplied
by the two vertical germs alone. There is an off-vertical interval
with an end at zero: if distinct shrinking components supply the
positions then both their ends are zero by purity on short
punctured verticals. Use the right mate if necessary. This
interval has nonstraight centers approaching zero since there
is no third ray. Pass to a subsequence with either $d=0$
throughout or $d>0$ throughout.

## 5. A discrete first integral on S

For finite $\lambda$ put
$$
 p=\lambda+\sqrt{1+\lambda^2},\qquad n=-1/p,\qquad
 \sigma=-n/p,\quad
 h(x,Y)=\left((px-Y)(Y-nx)^\sigma/(p(-n)^\sigma)\right)^{2/(1+\sigma)}
$$
for $x>0$, $0\le Y<px$, and put $h=0$ above this sector and at
$x=0$. Then $h(x,0)=x^2$ and on its positive set
$$
                         dh=g(dQ+4\lambda Y\,dx),\qquad g>0
 \tag{6}
$$
with $g$ smooth up to $Y=0$, by differentiation with $Q=x^2-Y^2$.
In particular $h\ge Q$ by following $Q>0$ levels from the horizontal.
For $\lambda=\infty$ put $h=x^2$.

On any S stretch, allowing horizontal contacts, $h(x,y)$ is
monotone on each component of its positive set. Indeed (4) gives
$l>0$ at roots, and $l\to0$ uniformly since equal $x,Q$ in the
limit give equal nonnegative right heights. On the first zero
of (3) the second zero means $(x(t),y(t))=T(x(s),y(s))$ where
$$
             T(X,Y)=\big(X+u,\ d+\sqrt{(Y+d)^2+u(2X+u)}\big).
$$
The second sign is positive below the prescribed height, negative
above it. On compact subsets of $h>0$ there are continuous first
integrals $H_{u,d}$ invariant under this step, strictly decreasing
in positive height at fixed abscissa and converging uniformly to $h$.
Thus (5) and §4 apply for finite $\lambda$. For $\lambda=\infty$,
the limiting coordinates $(x,h)$ do not determine height. In the
strict-excursion argument instead use $(x,Q)$ for separation of the
two ends, as explained below.

Construct $H_{u,d}$ on the strip $0\le Y\le d+\sqrt{d^2+u(2x-u)}$
by linear interpolation from $x^2$ at the bottom to $(x-u)^2$
at the top. Above this strip pull back by the inverse of $T$.
The definitions agree at the join and the strict ordinate order
persists by induction. For $\lambda=\infty$ each backward step
decreases ordinate by at least $2d$, so the total abscissa
loss is $O(u/d)$. For finite $\lambda$ each step has
$|\Delta Y|=O(\sqrt u)$ and $\Delta Q=-2d(Y_{\rm old}+Y_{\rm new})$
in the forward direction. Integration of (6) along the straight
step gives
$$
             |\Delta h|=O(u^{3/2}+u|d/u-\lambda|).
$$
Indeed the variation of $Q$ on the step is $O(u)$ by its endpoint
difference and the squared step length. These estimates apply
uniformly on a slightly enlarged compact positive region. Backward
iteration stays there with respect to the lower bound for $h$,
using at most $O(1/u)$ steps and stopping first if half the
initial positive lower bound is lost. Thus it reaches the strip
with abscissa bounded below. The strip values differ from $h$
by $o(1)$ there. This proves the asserted convergence.

For $\lambda=\infty$, two points on one $H_{u,d}$ level with
abscissas differing by at most $u$ have heights differing by
$o(1)$ uniformly on such a compact set. Their strip ancestors
have abscissas between $\sqrt H$ and $\sqrt H+u$ at common
value $H$, so their step counts differ by at most two. Align
the counts first by these extra steps, still at heights $o(1)$.
On the rest $T$ has second-coordinate derivatives in $Y$ at
most one and in $X$ of order $O(\sqrt u)$. Through $O(1/u)$
steps the propagated error from the abscissa difference is
$O(\sqrt u)$. Consequently if a strict $x$ excursion has distinct
end heights, the corresponding $H_{u,d}$ excursion has end
abscissas differing by **more** than $u$. The triangle test in
§4 still gives odd degree. Apply its connected-level argument
using $Y$ as coordinate in an $x$ level to conclude monotonicity.

## 6. The largest change of type

On $x>0$ take $\mathcal U$ to be the union of components of
the complement of the closure of strict V times that contain a
strict S time. Let $M$ be the largest abscissa on its boundary
in the whole time circle. Positive abscissas there are horizontal.
Some component uses both types by §2, so $M>0$. Fix a boundary
time $t_*$ attaining it. By §5 on $\mathcal U$ one has
$h(x,y)\le M^2$, since the endpoints are horizontal or vertical.

Hence on the **entire** walk
$$
       Q\le M^2\quad (\lambda<\infty),\qquad |x|\le M
                        \quad(\lambda=\infty).
 \tag{7}
$$
Indeed in $x>0$ the strict upper region in either assertion is
connected to infinity, contains only V or horizontal contacts,
and §2 applies. No strict V interval can lie on the top level:
take an interior position with unique visits there and at its
mate, possible by intersecting the open dense free patches on
the two copies. Their neighborhoods use V alone, by compactness.
The winding sum would vanish there since the disk meets the
strict upper region.

## 7. Finite ratios

Use a small neighborhood of $t_*$ with $x>M/2$, $|y|<\epsilon$,
and if needed include an adjacent S stretch up to an inner point
with $h$ positive throughout. Section 3 applies on every square
of this interval. For two S slots use §5. If one slot is near
$t_*$, at roots both abscissas are at least $M/3$ and both
absolute heights at most $2\epsilon$ for sufficiently small pins
by equality of $x,Q$ in the limit. Then (4) gives
$|l-d|\ge Mu/(6\epsilon)>d$, and $|l|<5\epsilon$, giving
clearance on choosing $\epsilon$ small. In particular $Q$
is monotone on each strict V subinterval here, by (5) with
$H_n=Q+2dy$ as in §4.

At least one side of $t_*$ has an adjacent component of
$\mathcal U$ or whole components approaching it. In the
adjacent case $h$ drops below $M^2$ before leaving the positive
stretch. Otherwise it would stay on a graph level (one
nonnegative height for each abscissa), returning to the same
horizontal position, impossible. In the accumulating case
each small component has different horizontal end abscissas
by the same argument.

If $d=0$ throughout, (5) holds **on the whole test interval**
with $H=Q$. Both sides drop below $M^2$ by the preceding
paragraph and (7), since a side with only V and horizontal
contacts cannot stay on the top level. Restrict the first side
to a compact S stretch with a nondegenerate $Q$ range covered
on the other side too, away from $t_*$. This is possible also
for accumulating components by their different end abscissas.
Section 4 gives a nontrivial continuum in the common folded
image. Each such match with S coincides on the actual right
or actual left, since negative S on the right is excluded.
One of these two closed coincidences contains a nontrivial
continuum, contradicting N §2. Here one may use boundary
bumping in a relatively open subset of a continuum.

### Corner signs for $d>0$

We give the comparison in detail to allow singular variation.
At a point inside a strict S interval use the sign of variation
of $h$, on strict V use $Q$, and on a horizontal interval use
$x^2$. A singleton interior level on a monotone interval is a
valid witness of this sign, increasing or decreasing in the
chosen time orientation. For two such witnesses with their
folded positions unique on the intervening closed interval,
the signs must agree. This also holds with the following
additional witnesses on level intervals.

To verify the comparison use (3) on the intervening square.
At a singleton level move the endpoint slightly if needed:
use the last hit of the same level by the exact integral
$H_{u,d}$ on S, or $Q+2dy$ on V, before going into the
interval toward the opposite witness. Use a fixed small
neighborhood. The hits converge to the chosen endpoint by
uniform convergence and strict crossing. On the inward edges
the exact integral has the required strict relative sign.
Thus on the edge varying the first slot out of the corner
every first-coordinate zero of $G$ has second sign equal
to that inward sign. On the edge varying the second slot
it has the opposite sign.

The boundary winding is odd if the two time signs differ.
Indeed $G$ tends to the difference of $(x,Q)$ on the two
parameters. Outside the two diagonal corners opposite edge
images cancel in angular change since they tend to negatives
traversed backwards, nonzero by the uniqueness assumption.
At a corner travel in along the edge varying the second
slot and out along the one varying the first. For positive
inward sign the first edge avoids the upward imaginary ray,
the next avoids the downward one. They meet in the left
half-plane. The angular change between equally trimmed
ends tends to $-\pi$ by taking argument branches cut at
these rays and agreeing in the left half-plane. Indeed the
outgoing limiting vector avoids the downward ray: at equal
abscissa increasing the exact limiting scalar implies increasing
$Q$. For negative inward sign the change is $\pi$. Thus unlike
time signs give equal inward signs and odd degree, impossible.

On a strict V plateau $Q=\mathrm{const}$ take any inner
point. The height is strictly monotone on its hyperbola and
the exact scalar $Q+2dy$ supplies a strict sign. On an S
plateau write its positive height as $Y(X)$, $X=x$. It is
analytic, $Y'=X/Y+2\lambda$. At $X+u,X$ the second test is
$$
     4u\left((d/u-\lambda)\overline Y+
        \lambda\left(\overline Y-\int_0^1Y(X+ru)\,dr\right)\right)
$$
with $\overline Y$ the endpoint average. For $\lambda=0$ it
is strictly positive. Otherwise the parenthesized difference
after $\lambda$ equals $u^2Y''(X)/12+O(u^3)$. Pass to a limit
of $(d/u-\lambda)/u^2$ in the extended line. The expression
has one strict sign on a subpatch of every open patch for
all late pins, because $Y''/Y$ is nonconstant. Indeed it is
analytic and diverges at the horizontal end of the positive
level. This is a valid corner witness: only one of the two
inward edges can have a first zero, by strict monotonicity
of $X$. Its second sign supplies the indicated cut of the
argument, the limiting outgoing vector having nonzero first
coordinate. Thus a plateau witness also has a time sign,
possibly after extraction.

Consequently any nonconstant monotone part of a pure stretch
supplies a witness of its net sign on a jointly free patch.
Indeed take an open patch with unique right and left visits.
If the scalar varies there use a singleton level, avoiding the
countably many plateau values. Otherwise use the plateau witness
and compare to a singleton level elsewhere on the same stretch.
There is no duplication on this comparison: the singleton is
unique by its level and the patch position by freeness (within
a strict V component the sign is fixed). For a pure S stretch
including horizontal times take the patch inside a strict S or
an open horizontal interval. The singleton comparison across
horizontal hits in this stretch is valid by the exact S integral.
A free S witness has no folded duplicate at all. A V witness
can be chosen with at most one other folded occurrence, necessarily
V at the opposite ordinate. Indeed on the right free patch
either some subpatch misses its horizontal reflection on the
walk, or that reflection contains a whole arc of the walk and
one can shrink to unique visits there too by C and N §2.

### Choosing the two corners

On a side with adjacent $\mathcal U$ use its decrease of $h$
from $M^2$ to choose a witness pointing downwards away from
$t_*$. If whole components approach instead, their witnesses
all have the same time sign by comparison. They must point
downwards away from $t_*$. Otherwise between any two such
components every intervening strict V component has $Q$
nondecreasing outwards. If it decreased, its witness could
be compared to one of the two S witnesses avoiding its possible
single duplicate. Horizontal intervals also have the increasing
sign. Now use the continuous function equal to $h$ on S,
$Q$ on V and $x^2$ on horizontal times. It has to drop from
$M^2$ to one of the small components' lesser end values,
by (7) at horizontal ends. Use one with a further component
beyond it. Every intermediate level must first be reached
at a horizontal time since the open pieces rise weakly.
This supplies a horizontal interval in $K$. Away from its
finitely many exceptions C Theorem 5 forces a horizontal
neighborhood of such a first hit, contradicting the increasing
sign. Thus we have the desired sign arbitrarily close in
the accumulating case.

A remaining side uses only V and horizontal near $t_*$.
There $Q$ drops below $M^2$ by (7) and the exclusion of
top V intervals. Take a first lower level, excluding local
extremal values and the horizontal exceptions just described.
If no first hit is strictly V for any of these levels, use
the resulting horizontal interval and a descending open
part. Otherwise on the strict V component containing that
first hit, $Q$ decreases. Choose a witness in a further
decreasing part with all levels below the first hit, so
no folded duplicate occurs between it and $t_*$. Compare
to the S witness on the other side. An adjacent pure S
stretch has no duplicate of this V witness by its free
visits. In the accumulating case take the S witness closer
to $t_*$ than any possible duplicate. We have found two
incompatible signs in all cases.

## 8. Vertical pins

Let $\lambda=\infty$. On each strict S interval $x$ is
monotone by §5. Its vertical plateaux at interior abscissa
levels have **increasing** height as $x$ decreases. To see
this use the corner comparison of §7 inside this S interval.
A singleton level of $x$ is valid by the exact integral of
§5, since the limiting vector at each trimmed end then has
nonzero first coordinate. At an inner point of a vertical
plateau the corner edges have first coordinate $-u$ on
that plateau. The limiting outgoing vector is vertical,
with sign of the change of $Q$, i.e. opposite the change
of the positive height. The corner turn therefore has this
time sign by the same argument cuts. Compare the two corners
on the S interval, where neither folded value repeats by
monotonicity and injectivity on a vertical plateau.

Take the first hits of $X<M$ near $M$ on both sides of $t_*$.
Call a level ordinary if it is not a local extremal value of
$x$. At an ordinary level a first hit can be followed arbitrarily
soon by strictly smaller abscissas. Write $Y(X)$ for the maximum
absolute height on the walk at abscissa $X$. It is the same
at $-X$. If positive this maximum is realized by strict S.
Otherwise at a maximizing contact all visits there and at
the reflected contact would be V by the common absolute
height rule and absence of any S at the maximum. The winding
sum of §2 would vanish locally by comparison with positions
immediately farther out on that vertical, impossible.

We claim that arbitrarily close to $M$ some ordinary $X$
has one first hit strictly below $Y(X)$ in absolute height.
Suppose both always attain the maximum. There is an open
interval of levels with $Y\ge\delta>0$. Otherwise the closed
sets $Y\ge1/n$ are nowhere dense and a dense set of ordinary
levels have $Y=0$. This gives a whole horizontal interval by
closedness, with repeated visits on a dense set from the two
sides, contrary to C Theorem 5 and S.

On a smaller interval the top is supplied by one strict S
component. Only finitely many can attain height $\delta$
in a closed abscissa band away from zero: to leave the
component requires reaching a coordinate axis, so use uniform
continuity. Avoid endpoints of their abscissa ranges.
Two contenders cannot share positions over a whole interval
of levels. By monotonicity of $x$ they would have to agree
at the singleton levels and fill the same vertical intervals
between the one-sided limits at jumps, giving a common arc.
Thus shrink to avoid the finitely many closed sets of shared
positions. The order of the remaining contenders is constant
by compactness and connectedness of their vertical fibers.
This proves the assertion.

On this interval $Y$ has one-sided limits. At any jump at
$X_0$, as the abscissa decreases these limits are $y_1<y_2$
by the plateau sign. On **each** first-hit side take the
limiting times at ordinary levels approaching the jump
from the two directions. These are ordered by first hitting,
with absolute heights $y_1,y_2$ and all intervening abscissas
at least $X_0$. Each such passage has to fill the vertical
interval between those heights at $X_0$ in the folded image.
Indeed in the final component of absolute heights $>y_1$
the contacts with $x=X_0$ are relatively open as well as
closed by the upper bound tending to $y_1$ immediately to
the right. This proves the assertion. But the S plateau
already uses the right positive and left negative copies of
this interval. Each folded match agrees on at least one actual
side with this S plateau. Choose a height in its pure interior
on both copies. Uniqueness of visits forces both first-hit
sides to be the S plateau time, impossible. With no jumps
there is a common continuous piece of the top graph, giving
the same contradiction by choosing an interior point of
unique visits on both S copies. This proves the claim.

The lower first hit can be chosen with the entire passage
back to $t_*$ of arbitrarily small height. If both sides
leave $x=M$ arbitrarily soon both first hits approach $t_*$.
Otherwise there is an initial vertical interval on just one
side, since $t_*$ is approached by V and there is no top V
interval. Its far end has positive height by injectivity,
so the other side supplies the lower hit.

Use this small interval for the left mate $P=w(s)$, extending
a little past the hit to $x(s)<X$. All contacts at $X$ then
still have $|v(s)|<Y(X)$ with slack. For $A=z(t)$ follow
the highest S position at $X$ towards increasing abscissa
to a horizontal end of its component, using $X\le x(t)\le M$.
These passages need not be on the same excursion. Use
$$
   x(t)-x(s)-u,\qquad
   y(t)-d-\sqrt{(v(s)-d)^2+u(x(t)+x(s))}.
$$
The $s$ ends strictly bracket the first test. On its zeros
the $t$ ends strictly bracket the second by the height gap
and the horizontal end. Hence the degree is odd. This is
the part of (3) with $y(t)>d$, since the quadratic factors
there with its other factor nonzero and the boundary $y(t)=d$
is clear. At roots
$$
          d<l=v(s)+\sqrt{(v(s)-d)^2+u(x(t)+x(s))}
                      \le2|v(s)|+d+\sqrt{2Mu}.
$$
Thus §3 applies, giving the final contradiction and proving
the proposition.

## 9. Other whole jumps

The proof gives weight one on $I$ and zero elsewhere. Thus
every additional line-reflected jump of whole excursions which
does not use $I$ already has zero increment, in either orientation.
For a jump using $I$, suppose as in the centered mirror reduction
that the two matched whole excursions stay in opposite **open**
half-planes of their mirror except at zero. The germ of $I$
forces a second straight germ and cannot be on the mirror.
Only horizontal reflection remains. Its other two ends are
therefore nonstraight, near zero on the same strict side of
the vertical but on opposite strict sides of the horizontal.
After changing coordinate signs write these short arms, out
from zero, as $(x,y),(x,-y)$ with $x,y>0$. The same-side test
of S §1, using only the two punctured verticals, gives at
all but countably many abscissa levels
$$
                   y\le x/2\quad\text{or}\quad y=x/\sqrt3 .
$$
We claim $y\le x/2$ throughout a sufficiently short initial arm.
Each open component above $y=x/\sqrt3$ or strictly between the
two bounds is vertical by the countable exception and is
traversed monotonically. Hence no component above the ray can
occur near zero: it cannot have both ends on the ray, nor
approach zero. A component above $y=x/2$ arbitrarily near zero
must, after shortening, have both ends on this lower line since
there is no initial straight germ. Indeed if it starts at zero,
its intermediate vertical pieces can neither start at zero nor
have both ends on the upper ray, so there would be an initial
piece of the ray itself. With both ends on the lower line the
component must contain a vertical piece up to $(a,a/\sqrt3)$
and an adjacent interval along the upper ray on one side of
this position. Any further intermediate vertical piece must
reach the far end of the component, by the same nonreturn rule.

Such a junction at small $a>0$ is impossible. Use upper and
lower contacts $U=(x,y),Z=(w,-Y)$, a vertical $B=(0,l)$
and any sufficiently small lower pin $C=(u,v)$ with $u>0>v$.
Impose $U+C=Z+B$, giving $w=x+u$ and $l=y+v+Y$. The scalar
$(U-C)\cdot(Z-B)$ is
$$
                  x^2-u^2-(y-v)(y+v+2Y).
$$
At $y=x/\sqrt3,Y=w/\sqrt3$ this is
$-2xu/3-u^2+v^2+2vY<0$. If the ray interval runs to the left,
take $w=a$, $x=a-u$, and decrease $Y$ on the reflected vertical.
If it runs to the right take $x=a$, $w=a+u$, and decrease $y$
on the vertical. In either case the initial scalar tends to zero
with the pin and the derivative in the decreasing height is
bounded away from zero. Thus a transverse root occurs in the
three genuine straight interiors of C Theorem 5, using $a$
small before the pin. Midpoint eliminates the ray coordinate
and the ordinate of $B$. This gives the forbidden degree,
proving the claim.

Take $C=(u,d)$ at the first hit $T$ of a small height $d>0$ on
the upper arm. Use $A=(x,y),P=(w,-Y)$ independently up to $T$,
and $B=(0,l)$ with $l=y-Y-d$. The equations are
$$
          x+w-u,\qquad w^2-Y^2-x^2+y^2-2d(y+Y).
$$
On the initial $A$ face first zeros have second value at least
$u^2-3d^2>0$, and on the initial $P$ face it is negative. Both
far faces have nonnegative first coordinate, with equality only
at the two mixed corners. Thus the degree is odd: interpolate
the second test to a positive multiple of the difference of
the $P,A$ parameters, then use the diagonal. At roots $x,w>0$,
$l<0$ and $u(w-x)=(2d-y+Y)(y+Y)>0$, so $AP$ is nonvertical.
Section 3 forces a straight neighborhood of $T$. This holds
at every small height. On such a neighborhood $y$ increases
strictly by first hitting and injectivity on a line. The first-hit
times are therefore continuous by compactness before this
neighborhood. They fill an initial interval and give a straight
germ, impossible.

## Appendix P. Two perpendicular lines

Here and in the next reduction use a center with exactly the four
ray germs of two crossed lines on $f$. By J §1 the local image
is a finite straight star, hence after shortening consists of these
four germs. The walk must have just two visits by nonrepetition.
They pair adjacent rays since a crossing is impossible on uniform
Jordan approximations. The two exterior excursions also pair
adjacent rays, by the same noncrossing argument outside a small
circle, and use the other pairing since the walk is one circuit.

Give the two excursions weight one each. If their ordered
germs are $e,v$ and $-e,-v$, a whole line-reflected jump
between them can only reverse time: otherwise its reflection
would negate two independent vectors. Thus such a jump preserves
the required integer. We prove that the enlarged pair relation
for the two perpendicular mirrors cannot connect two different
corners in a product of these excursions.

### P1. The folded pair

Use coordinates where the two lines are the axes. In addition
to S, allow both axis reflections with the same vertical-segment
condition, rotated as needed. The compactness argument in the
opening applies. Suppose there is a component connecting corners,
crossing one excursion. Each excursion has a mark joining two
different axes, called a bridge. Indeed its initial and final
germs are on different axes, and in between it misses zero.
Every bridge can only be matched by S since either other
reflection would coincide at one nonzero endpoint. Thus §1
forces a bridge match and a crossing in both projections.
Normalize the first bridge to the first quadrant. The angular
comparison in §2 excludes opposite whole marks in II and IV.
The same count modulo two gives the ordered matching of the
two excursions in absolute coordinates. Between paired marks
the gaps on the axes use S as before. In particular the two
maximal initial horizontal lengths agree, as do the vertical
ones. Interchange axes and reverse order if needed to have
horizontal length $a$ and vertical length $b$ with $a\ge b>0$.

We will also need that the copies in II and IV cannot use
opposite subarcs of a level $Q=q>0$ approaching the horizontal.
Otherwise Matching I puts the first-quadrant bridge near its
vertical end on a line or centered conic, by overlap at the
perpendicular angles. Corresponding tangents must be parallel:
at perpendicular positions with genuine free interiors on the
four arcs the same transverse test as in §2 applies. Such
choices are dense on matching angle intervals by the free
patches and monotonicity of angle on the supports. For the
fourth-quadrant point $(x,y)$ the tangent is parallel to
$(y,x)$. At its perpendicular in I, a positive multiple of
$(-y,x)$, the product of coordinates must therefore have
zero derivative. It cannot be a positive constant up to the
vertical end.

Here are the level and boundary tests of
the earlier cross argument[†](#ref-cross-complete), with the
needed changes for arbitrary length.

### P2. Ordinary levels

Near a position $(r,0)$ with $0<|r|<a$ the set $K$ is
contained in the horizontal and $Q=r^2$. For $X=(x,y)$
off that axis and nearby take $r>0$ by reflection and put
$p=\sqrt{x^2-y^2}$. The positions
$$
                X,\quad(-p,0),\quad(x-p,0),\quad(0,y)
$$
in opposite pairs give a transverse test with $X$ fixed:
midpoint eliminates the last two coordinates and the remaining
scalar has derivative of magnitude $2p$. All three variable
positions are genuine when $p\ne r$, by C Theorem 5 near
$-r$ and on the punctured germs. The same local description
holds with axes exchanged. Any nonlinear support actually
needed in these descriptions contains an interval of $K$
by local connectedness, joining positions near to the central
one. Hence it is listed in G.

Require the W gates to avoid finite intersections of any two
different listed supports, also when one is reflected in
a listed line. In a parallel assignment whose three moving
lines are listed, the fourth line is determined by midpoint.
Exclude also its finite intersections with listed supports.
These are countable additional exclusions.

Outside countably many $q>0$ one has, for **all** walk positions
$$
 \begin{split}
 A=(x,Y),\quad P=(-u,v),\quad x,u>0,\quad
 Q(A)=Q(P)=q,\quad |Y+v|<b
       \quad\Longrightarrow\quad |Y|=|v| .                     \tag{P1}
 \end{split}
$$
Omit the levels carrying intervals of $K$ and local extremal
values on $f$. We can further require genuine $Q$ crossings
arbitrarily near each visit to such a level, by the rational
disk argument of C Appendix A7. Indeed in a small disk a walk
crossing gives a simple arc between strict sides and thus a
finite chain of traces by EP II §4. Preselect a chain for each
rational disk and pair of rational intermediate levels whenever
possible, excluding the finitely many joining values of each.
One trace must cross strictly.

If (P1) fails put $s=x-u$, $d=Y+v$. Then
$$
                  0<|s|=|d|\,|Y-v|/(x+u)<|d|<b .
$$
Use short genuine passages on both long slots bracketing
$q$, the first range much smaller than the second. Use
$B=(s,0), C=(0,d)$ on small intervals on the walk around
the prescribed positions, with slack on all midpoint roots.
All tests have positive clearance from degeneracy, with $AP$
neither axial nor diagonal and its line missing zero. After
midpoint the scalar is $Q(A)-Q(P)$ up to sign. Thus at
each fixed first parameter the degree is odd. By N §§1–2,
connected positive first-limit families reach both ends in
this parameter. At a sufficiently late fixed stage only
$B,C$ are eligible for gates, in the two neighborhoods just
described. The $Q(A)$ values span a nontrivial interval.

This is impossible already at the fixed stage. On a one-gate
component, say with gate $B$, a moving mirror with $B,C$
fixed would reflect the two short positions in a listed
$AP$ line. The local supports cannot be reflected to one
another. The line is neither diagonal nor through zero, so it
does not interchange the axes or preserve the common conic
center. The gate exclusions apply. A straight gate can only
have the horizontal as its line, with $C$ transverse.
By G §5 a principal motion requires the gate's own support
and a moving opposite slot. A nonlinear gate would put $C$
on the positive $Q$ level of $B$, impossible. For a horizontal
gate the moving $C$ cannot use another horizontal line by
the local description, so must be on the vertical. The frame
then has origin zero and $Q(A)$ is constant. The argument
at $C$ is identical.

To combine the gates, the set with gates at both $B,C$ has
totally disconnected $Q(A)$ image. For each of finitely many
choices $A$ is on the perpendicular bisector, which contains
no interval of $K$ by the same reflection exclusion. Here one
can also use G §6, which excludes a bisector carrying an
interval for two prescribed gates. On this line $Q$ is a
nonconstant quadratic and hence maps the compact nowhere
dense set to a nowhere dense set by splitting into monotone
parts. Each component of the complement of this two-gate set
lies on a single gate, as does its closure. If the two-gate
set is nonempty each closure meets it by boundary bumping.
Thus $Q(A)$ is constant on the entire connected family. This
proves (P1). Call the retained levels ordinary.

### P3. The boundary test

Use two independent compact parameter intervals with positions
$A=(x,Y),P=(-u,v)$ as above but without equality of levels.
Assume $x,u>0$, $Y\ge0$, $v\le\eta$ with $0<\eta<b/8$ and
both $Q$ values positive. All endpoints must have ordinary
levels, except that an endpoint of the first interval with
$Y=0$ is allowed. For $3b/4<d_0<b$ the test
$$
                   (Y+v-d_0,\ Q(A)-Q(P))                    \tag{P2}
$$
has even degree. Boundary clearance follows from (P1), since
at a root $Y>v$ and $Y>|v|$.

To prove this, vary $C=(c,d)$ on the positive vertical arm
from $3b/4<d_-<d_0$ to $b$, then a little beyond the tip
to $c\ne0$. Use $B=(s,0)$ on the horizontal traversal.
At roots
$$
  s=x-u-c,\qquad d=Y+v,\qquad Q(A)-Q(P)=2c(x+u),
       \qquad s=c+d\,\frac{Y-v}{x+u}.
$$
The fraction lies strictly between zero and one uniformly,
since $Y-v=d-2v$ and $Q(A),Q(P)>0$. Thus $0<s<a$ uniformly
for a sufficiently short extension and $AP$ has direction
in a closed inner subinterval of $(0,\pi/4)$. Bracket $s$
with slack. The degree with fourth test pinning $C$ at $d_0$
is that of (P2). By (P1) any root on a long-slot face must
use the tip or later. Hence odd degree gives via N a connected
second limit from $d_-$ to the tip or beyond, ending either
on a long-slot face or at the specified off-axis end.

A network cannot give this limit. Let $\theta_j$ be its exact
direction at each stage, tending to $\theta$ in the strict
angular window. In an inner band $d_-<d<d_0$, using the
vertical **parameter** before the tip, all limiting tuples
have direction $\theta$. Otherwise take the components from
an approaching tuple in a small closed neighborhood until
they reach its boundary, keeping the direction apart from
$\theta_j$. They lie on single aligned assignments by G.
Neither $B$ nor $C$ can have motion of limiting positive
diameter there: its moving support would stabilize by N §2
to the very axis used by that slot, impossible since the line
directions of those assignments are at multiples of $\pi/4$
from $\theta_j$. To justify the boundary choice when other
slots can vary, use a closed neighborhood in the $B,C$
coordinates alone, since they determine the direction.

Now $s=d\tan\theta$ on this inner band. Take a smaller band
where both positions are locally pure on their axes by C
Theorem 5. At the fixed stages choose connected crossings of
this smaller band (by compact component separation). Both slots
are now exactly on their axes. At the exact direction $\theta_j$
their centers lie on a finite union of lines parallel or
perpendicular to that direction by G. But the line of centers
given by $s=d\tan\theta_j$ makes angle $\pi/2-\theta_j$,
so only finitely many $d$ occur. Outside the exact direction
each component has fixed $B,C$ on one aligned assignment,
again by its line directions. Equivalently take the increasing
union of components staying a positive distance from the exact
direction and use boundary bumping to reach it. Thus $d$
cannot span a band, impossible.

On a single principal assignment the moving $C$ fixes the
vertical support by N §2. It cannot reach the off-axis end,
so a long-slot face of ordinary level must occur. In a mixed
or fan assignment the horizontal through $B$ fixes the origin
at zero, even if $B$ is stationary in the limit. Thus the
common $Q$ is fixed and some long slot moves on its level,
impossible at an ordinary value. In the parallel case $B$
is fixed in the limit, and both long slots move, since fixing
one would confine $C$ to a circle. Their vertical lines and
that of $C$ stabilize, so the fourth vertical is fixed even
before taking the second limit. Near $B$ its intersection with
$K$ is isolated by P2. It cannot supply a gate by the choices
there. At the fixed stage a gate on $A$ or $P$ fixes the
other to finitely many choices by a circle and its line. A
gate on $C$ confines $A$ to the bisector, transverse to its
line. This precludes motion and proves the boundary test.

### P4. The first return

Choose ordinary $0<N<a^2$. On the passage from the positive
horizontal germ to the first vertical hit, start at $(\sqrt N,0)$
and stop at the first subsequent hit $T$ of $Q=N$. Call this
interval $I_0$. In its interior $Q>N$. Write the paired positions
there and at its ends as $(u,w_R),(-u,w_L)$ with
$w=|w_R|=|w_L|$, $u>0$. Up to that first vertical hit every
mark meets the horizontal at an end. A match therefore uses
either S, with $(w_R,w_L)=(w,-w)$, or V, with $w_R=w_L$
and $w\le b/2$ by the segment condition. A return to the
horizontal at $T$ would repeat the starting position, forbidden
by S on the straight traversal. Against $(-\sqrt N,0)$,
(P1) gives $w(T)\ge b$. Thus $T$ lies in a strict S mark.
Let $J_0$ be the part from the preceding horizontal hit to
$T$, written $(x,Y)$ on the right. It lies in $I_0$,
with $Y\ge0$ and $Q>N$ before $T$.

On $J_0\times I_0$ the formal test
$$
                (Y-w-d_0,\ x^2-Y^2-u^2+w^2)
$$
has odd degree. On the initial $J_0$ face the first test is
negative. On the $I_0$ ends the second test is positive apart
from the two corners over $T$. On the final $J_0$ face it
is negative in the interior and the first test has strictly
opposite signs at its ends. Count crossings of the negative
vertical ray.

Separate by finitely many cuts on ordinary levels the two
closed subsets of $I_0$ given by $w_R=w_L\ge\eta$ and
$w_R=w_L\le-\eta$. Indeed there are only finitely many
alternations. In a gap between opposite types $Q$ cannot
be constant. Otherwise both copies would traverse the same
positive level in signed-back abscissas, with heights strictly
monotone by injectivity on a branch. They would cross zero
together and agree in height, supplying the forbidden short
opposite subarcs in II and IV of P1.

On a piece missing the first set take $v=w_L$ in (P2).
On one missing the second use $v=-w_R$, taking the opposite
copy of $J_0$ and negating all coordinates. The axes and
their tips are available with either sign. In either case
$v\le\eta$ and whenever $v\ne-w$ one has $v=w\le\eta$.
Replace $-w$ by $v$ by linear interpolation. A boundary
zero in this homotopy would have common ordinary level,
since $Y=0$ is impossible there. At $v=-w$ use (P1)
directly. Otherwise $0<d_0-2\eta\le Y-w\le d_0<b$,
again impossible by (P1) using the actual copy with
second height $-w$ and negating if necessary. Thus degrees
add over the cuts and P3 gives zero on each piece,
contradicting odd degree. This finishes the perpendicular
case.

## Appendix O. Two oblique lines

Use the four germs and the weights from the opening of Appendix P.
Suppose the acute angle between the lines is $\theta\in(0,\pi/2)$.
Allow S and the two line reflections V with the traversed-segment
condition of the opening of this note, in their respective frames.
We prove that no component of this relation between the two closed
excursions connects distinct corners. This finishes the pure mirror
test with four germs. As in P1 use generic W cuts and impose all
the indicated G choices.

### O1. The two initial passages

Suppose otherwise and choose a continuum $H$ in the product
irreducible between two distinct corners, by nested intersection.
Its only members with a zero position are corners. Near a corner
each position uses one of the straight germs. For all sufficiently
small nonzero positions only S can pair two such germs. Indeed
reflection in one line interchanges neither of its rays with a
different available ray, and takes the other two off both lines.
The two possible corners therefore use opposite initial rays and
opposite final rays. Both excursions are crossed. Orient their
parameters forwards from the first corner to the second.

A point with only one possible transformation in $H$ is called
pure. The only possible switches away from zero are between
S and one V, on the normal to that mirror through zero.
Every pure part continues as a graph, strictly monotone in both
parameters, to switches or designated corners. We give the
topological detail, also used below. In a closed neighborhood of
a pure point only one transformation is used. Each nonconstant
component there is a graph by the singleton-fiber argument in
§1, applied in the corresponding signed coordinates. Two disjoint
graph components have disjoint projection interiors on either
axis. Over an open overlap the second parameters would agree on
a dense set by unique free visits. Components entering a smaller
neighborhood reach the boundary by boundary bumping, so only
finitely many can do so, by the disjoint projections. Thus near
our point there is a single graph. A leaf other than a designated
end is impossible by irreducibility, since a relatively open
terminal piece could be removed. Extending the graph in either
direction gives the assertion, with endpoint limits by monotonicity.
Use the same argument at a designated corner where the whole
neighborhood uses S.

If there is no switch, Matching gives a contradiction. From each
corner we therefore have an S passage to the first switch. Its
initial straight traversal must depart from its ray before that
switch, since neither germ line is a normal. Its length agrees
with that on the opposite germ. In particular **no passage of
$f$ with its negative can cross either normal in angle**. Otherwise
Matching I at the corresponding initial departure puts the
departure locally on a line or centered hyperbola. The incoming
ray forces its own line, impossible.

### O2. The scalars

Use one mirror as the vertical, with the other on $y=\lambda x$,
$\lambda=\cot\theta>0$, choosing the coordinate signs accordingly.
In this frame put
$$
 Q=x^2-y^2,\qquad
 p=\lambda+\sqrt{1+\lambda^2},\qquad n=-1/p,\qquad
 \sigma=-n/p,
$$
$$
 h(x,y)=
 \left(\frac{|px-y|\,|y-nx|^\sigma}{p(-n)^\sigma}\right)^{2/(1+\sigma)} .
 \tag{O1}
$$
This is the same function in either choice of vertical. It is
a product of distances from the two angle bisectors, to the
powers $1+\cos\theta$ for the acute bisector and $1-\cos\theta$
for the other, normalized to be squared length on either normal.
Use $h$ on S and the corresponding $Q$ on either V. This gives
one continuous scalar $F$ on $H$, because at a switch on the
horizontal both equal $x^2$. It is positive on the punctured
initial germs, and zero at the corners. Write $M^2>0$ for its
maximum.

We prove that on every pure graph, $F$ is monotone on each
component of $F>0$. We will also need signs at a horizontal
contact attaining $M^2$. Here and in the proofs of monotonicity
we use the following version of (3).

Take $C=(u,d)$ on the oblique germ, with $d=\lambda u$,
and $B=(0,l)$ on a punctured vertical germ. We also allow
reflections of these coordinates, changing the slope as
appropriate. On a compact test domain with the requisite
clearances in §3, assume both short slots are genuine on their
indicated lines, and on roots the direction of $AP$ avoids the
two angle bisectors. Then the degree in §3 is even.

Indeed vary the pin a little on its genuine interval. If the
degree is odd we obtain a connected positive first-limit
family spanning the pin ends, with only $A,P$ eligible for
gates. On a one-gate component moving $C$, the other short
slot $B$ must move too: a fixed $B$ and the gate would put
$C$ on a circle. A principal part moving $C$ is impossible
since the two short lines are neither parallel nor perpendicular.
A mirror carrying $B,C$ fixes both by intersection, since both
are off zero. A mirror carrying $A,P$ could move $C$ only if
its line reflected the two short lines to each other, excluded
by the direction. These are all one-gate alternatives by G §5.
On the two-gate set the choices of $B,C$ are finite by midpoint.
Combining the one-gate components as in P2 gives the contradiction.
In particular the argument does not require a nonstraight pin.

### O3. Order on S

Every positive chamber of (O1) can be written, by choosing the
vertical and reversing both signs if necessary, as
$$
            x>0,\qquad nx<y<px .
$$
By O1 a pure S arc there stays on one weak side of $y=0$.
On the upper side §§4–5 apply as written, since (4) gives
$l>0$ and $l\to0$ uniformly at roots on compact test intervals.
The limiting $AP$ directions are those of the S graph, away
from the bisectors. Thus O2 applies.

For the lower side reflect the ordinate to $Y=-y$, put
$\mu=-\lambda$, and use $u>0,d=\mu u$. Now $0\le Y<p_\mu x$,
where $p_\mu=\mu+\sqrt{1+\mu^2}$, and the formula for $h$
is §5 with parameter $\mu$. At roots
$$
       l=d+\frac{u(x(t)+x(s))}{Y(t)+Y(s)}>0
$$
since $p_\mu<1/\lambda$. Still $l\to0$. On strict $Y>0$
the same discrete integral proof works. For clarity take the
bottom of its defining strip at $Y=\sqrt u$ instead of zero,
and the top at the second coordinate of
$T(x-u,\sqrt u)$, with the same interpolated values. On this
region the ordinate step is increasing as a function of its
input and strictly raises the ordinate, since
$2X+u+4\mu Y>0$. The backward estimates of §5 are unchanged:
the strip has height $O(\sqrt u)$, (6) holds with $\mu$,
and the positive lower bound on $h$ keeps the iterates away
from the bisector and from $x=0$. This proves monotonicity
on each open positive-height stretch.

We spell out how to join signs, using the corner calculation
of §7. On a strict stretch with nonconstant $h$ any open
subinterval contains a free witness of the net time sign.
Indeed a singleton-level witness is valid there. On a plateau
$Y=Y(X)$, now writing $\mu=\lambda$ or $-\lambda$, the
second test at $X+u,X$ is
$$
        4u\mu\left(\overline Y-\int_0^1Y(X+ru)\,dr\right).
$$
Its sign is $-\operatorname{sign}\mu$, since
$Y'=X/Y+2\mu$ and $Y''<0$ in the chamber. Also $Y'>0$.
Consequently this is the sign for increasing height on such
a plateau. Compare the plateau corner on a free subpatch
to a singleton level on the same stretch as in §7 to obtain
the net sign. On a horizontal interval use the sign of
$x^2$ directly in (3). All these witnesses can be compared
across horizontal contacts: distinct free positions are
unique also in the folded coordinates since the ordinate
has one weak sign. The two corner cuts in §7 require the
exact integral only locally at a strict endpoint.

If $h$ increases on any interval, some strict stretch or open
horizontal interval there increases. Otherwise the first
hits in an increase of every intermediate level, except
local extremal values, are horizontal. This gives a horizontal
interval in $K$ by closure, and C Theorem 5 forces an open
horizontal crossing at a first hit outside the finite exceptions.
Likewise for a decrease. Thus the sign comparison proves the
asserted monotonicity through all contacts.

### O4. Order on V

Use a strict V passage $(X,Y),(-X,Y)$ with $X,Y>0$ after
reflections and exchange, and $2Y\le b$ where $b$ is the
length of the positive vertical germ. In proving order here
take $D=(u,d)$ on the other line with **both coordinates
positive**, exchanging the two long slots and reflecting
the abscissa if necessary. The ordered test (3) then uses
$Q+2dY$ in both slots. We prove that $Q$ is monotone
on each positive component and that a plateau $Q=M^2$
cannot start at a switch and run into this strict passage.

Here is the argument at breaks of the vertical, adapting
the broken vertical comparison[†](#ref-broken-vertical)
without a variation hypothesis. On a compact inner interval
where $2Y<b$ and the vertical is locally genuine at all
outputs $2Y$, order follows by §§4 and O2. Indeed near the
diagonal in folded positions $l\to 2Y$ in (3), and the
limiting $AP$ direction is horizontal. Thus except at
finitely many heights local monotonicity holds by C Theorem 5.
Count the terminal height $b/2$ among the exceptions.

If there is a strict turn, choose a level $\ell>0$ with a
compact peak or valley, strict in the interior and with
different end abscissas. This follows from the connected-level
argument of §4, since otherwise every strict excursion would
have equal ends in $(X,Q)$. There is an open interval of
such levels by moving slightly into the turn. We can require
local monotonicity of $Q$ at both ends. Indeed for each of
the finitely many exceptional heights the positions where
$K$ is not locally just that horizontal line form a closed
nowhere dense subset of it by C Theorem 5. Their $Q$ values
in the compact range $X>0$ are nowhere dense. A remaining
visit at the exceptional height is locally horizontal.
Avoid also the countably many plateau values.

For a peak take small closed end intervals inside the turn
on which $Q$ is nondecreasing inwards, with inner values
strictly greater than $\ell$. Replace each endpoint by the
last inward minimizer of $Q+2\epsilon Y$ on that interval.
For small $\epsilon>0$ the cuts are close to the former
ends. On the inward part of each end interval $Q+2dY$
is **strictly greater than its new endpoint value** for
$0<d<\epsilon$, by convex combination. Both endpoint
positions remain unique in the truncated passage. In their
end intervals use the strict inequality, on the middle use
the original strict gap, and near the other end use the
abscissa separation. For a valley maximize instead.

On this truncated square (3) has odd degree for small positive
oblique pins. In fact the two inward signs just obtained are
the same, so the calculation of §7 applies. At a trimmed end
where the limiting $Q$ difference is zero one can use a trim
with nonzero abscissa difference, by uniqueness. Take $B$ on
the positive vertical traversal up to $b$, with the lower
end well below all outputs, since $Y$ stays strictly positive.
The upper face is clear for $d>0$ since $Y(t)+Y(s)-d<b$.
Take the pin along the walk from a little way on the vertical
immediately preceding its turn at zero, through zero to a
small such oblique pin, reversing the pin passage if necessary.
The incoming vertical can have either sign. On this vertical
part $u=0$ and (3) forces equality of the long positions
after reflection, since the heights stay strictly above $d$.

Adjoin a fourth test positive on the terminal pin face,
negative on the other boundary roots. This is the boundary
degree argument of the broken vertical comparison §2:
put the zero of an increasing pin test just before the end
in the oblique part. No boundary root on another face uses
an off-axis pin. Thus N §§1–2 give a connected second limit
from the positive face to a root with pin on the vertical,
including the possibility $B=(0,b)$ at the latter root.
All diagonal lengths have uniform positive lower bounds.

For completeness the assignment exclusions here are short.
A limiting connection on one principal assignment cannot
move the pin from the vertical to the oblique. Its motion
is on the oblique line, so the initial pin must be zero.
A moving $B$ would require the two short lines to be parallel
or perpendicular. With $B$ fixed, both long slots must
move by N §2. They start at equal reflected positions.
On a long-slot face they start at the same time by the
endpoint uniqueness. The other possibility is $B=(0,b)$,
which with a zero pin requires $Y(t)=Y(s)=b/2$ but need
not give the same time. In the latter case, however, no
off-axis pin allows $B=(0,b)$ at all. In the former case
the long supports carry reflected germs, by projection
from the common interval end. Parallel lines would have
horizontal or vertical direction, impossible. A nonlinear
short support cannot carry the oblique motion. If the
short pair is a zero level the other short line is through
$B$ and perpendicular to the oblique. For a nonlinear long
conic invariant under the reflection its center is on the
vertical, so the short origin is zero and the line to
$B$ is vertical, impossible. For perpendicular long lines
carrying reflected germs their intersection is again on
the vertical and the same argument applies.

In a network this exclusion gives the vertical as limiting
common direction of the short diagonal. Indeed at the
negative witness either that direction already holds, or
one goes to it on a single limiting aligned assignment by
boundary bumping away from the common direction and taking
limits as in N §3. Now start at the positive witness and
go back to alignment on such an assignment. If the short
slots are the aligned pair, the pin must travel on a
horizontal line. If the long slots are aligned, the moving
pin must be on an axis-aligned rectangular level
$(x-x_*)^2-(y-y_*)^2=\mathrm{const}$ centered at one of the
long positions at alignment. This last case could use a
straight pin only on a zero level, of slope $\pm1$. At
alignment the pin is zero and the center is on its line,
which would give $Q=0$ at one long position. This proves
the contradiction and the monotonicity.

Finally a V plateau at $M^2$ from a switch has increasing
height as one leaves the switch. It must be followed by a
drop on the same positive stretch, since a return to the
horizontal on the same branch would retrace it. Take the
first end inside this plateau and the other in the drop,
at a singleton level with local monotonicity. The first end
has strict positive inward sign for $Q+2dY$ and the second
can be cut by minimization as above for the same sign.
Both endpoint positions are unique by order and injectivity
on a level branch. The identical square argument excludes
this plateau.

### O5. Two complementary angular intervals

By O3–O4 a maximum $M^2$ occurs at a switch. Indeed from
any positive maximum in a pure graph one can follow one end
of its positive component with no decrease until a switch.
Choose the corresponding mirror as vertical and normalize the
positions to $(M,0),(-M,0)$.

We record a bound for the two straight germ lengths and the
geometry needed near this switch. From either initial corner
$h$ increases on the straight ray. It cannot pass a bisector
before its first switch by O3. Thus it reaches the unique
normal in the same chamber. Put $\beta=\pi/2-\theta$.
Changing both signs for either passage as needed, the two
initial S passages contain angular intervals
$$
      0<\alpha<\beta,\qquad
      \pi/2<\alpha+\pi/2<\pi/2+\beta .
$$
More explicitly, the first runs from the oblique direction
$\beta$ down to $0$, and the second from the vertical up to
$\pi/2+\beta$. Take the portion from the last hit of the
initial angle before the first hit of the normal. Its initial
radius is at least the length of its straight germ by order
of $h$. Both passages have their negatives on the walk.

Every inner angle on each portion has a strict perpendicular
crossing on the other. Thus by Matching I each portion lies
on one line or one centered rectangular hyperbola, by overlap.
It is nonradial and the angle is strictly monotone. Both
radii are smooth functions of angle up to the ends, since the
bounded nonzero endpoints on these supports are also transverse
to the radii. Their tangents are parallel at corresponding
angles. Indeed otherwise take a nearby such pair with all four
positions on free genuine patches, possible on an open dense
set of angles. The two tangent directions solve midpoint and
moving one opposite pair oppositely changes the scalar strictly
by nonradiality. This gives the forbidden transverse rhombus.

Write the radii $\rho(\alpha),R(\alpha)$ in the displayed
order. The tangent condition is
$$
                       \rho'R'+\rho R=0.
$$
Hence neither derivative vanishes, even at the ends.
Both radii increase toward their respective normals. To see
the sign at each normal use monotonicity of $h$ together with
(6), whose differential there is a positive multiple of the
radial differential. Thus $R'>0$, $\rho'<0$.

In particular each straight germ length $a$ satisfies
$$
                          a<2M\sin\theta .                  \tag{O2}
$$
For a straight angular portion its final radius is at least
its initial radius divided by $\cos\beta=\sin\theta$, by
projecting to the normal of its supporting line and using the
increasing radius. On a nonlinear portion $\beta<\pi/4$ since
the logarithmic radial derivative is a tangent of a doubled
angle, finite and of fixed strict sign. Here $a\le M$ suffices.
This proves (O2).

Take two small open disks at $(M,0),(-M,0)$ of the same
radius. For a position in them the other mirror is impossible
in $H$: the required traversed length tends to $2M\sin\theta$.
Thus only S and the vertical V occur, both interchanging the
disks. Shrink so $Q,h>0$ and $|y|$ is as small as needed
for (3). In particular for small $u>0,d=\lambda u$ every
comparison square there uses O2. At roots (4) gives
$|l-d|>d$ by taking the height bound small relative to
$M$ and $\lambda$. Also $|l|$ is small and $AP$ is nearly
horizontal. Both punctured verticals are genuine near zero.

### O6. Local ordering of the two times

Mark in either excursion the open intervals over these disks
off the horizontal. Every member of $H$ at an interior time
of a mark is on a pure graph matching that **whole** mark with
a mark of the other excursion. Indeed leaving the marked
region occurs simultaneously on a graph, and no switch inside
is possible. There are at most two such sheets over a given
mark. For each transformation two different matches would
violate unique free visits as in O1.

In fact there is just one. Cut at a short open parameter
strip internal to the mark. The compact left and right
parts of $H$ contain the opposite designated corners, and
at most two graph arcs run between the parts through the
strip. In each part take clopen partitions distinguishing
the components of all the arc ends and the designated
corner. In the resulting finite bipartite graph the two
corner vertices are connected, since $H$ is connected.
A simple path between opposite sides with at most two edges
has length one. Thus one graph arc already joins the actual
components containing the two corners. Its union with those
components is a continuum between the corners, so a second
sheet would contradict irreducibility.

Consequently singleton fibers of either projection are dense
among the times visiting the disks. On open horizontal
intervals this also follows directly. The reflected horizontal
positions are present on the other excursion, and by C
Theorem 5 all but finitely many have only horizontal
neighborhoods, with unique visits by nonrepetition.
All fibers at times in the disks are now singletons. Between
any two singleton fibers in one parameter the restriction
of $H$ is connected. Indeed any clopen separation there
extends to a separation of $H$ by attaching the portions
outside the two ends. Shrink such strips to the desired
fiber, which is totally disconnected by the absence of
pauses and the finite choice of reflected positions.

Thus locally about the maximal switch we have a monotone
homeomorphism of the two parameter intervals, and may use
a single time with the positions
$$
             (x,y),\quad(-x,v),\qquad |v|=|y|,\quad x>0 .
$$
Call the central time $t_*$. On either side immediately
strict use a short closed initial part of that component.
On a side with horizontal times arbitrarily near $t_*$
stop at such a time. In this small paired window call a
strict component with two horizontal ends an **ear**.
Each strict component together with its ends is simple in
folded coordinates $(x,|y|)$. Indeed its scalar $Q$ or
$h$ is monotone, and a plateau runs injectively on a
single graph in the corresponding quadrant. In particular
an ear has distinct horizontal ends.

### O7. A dual scalar near the horizontal

Use the second angular portion of O5 and its negative.
Call its support $W$, with direction $\pi/2+\alpha$ at
radius $R(\alpha)$. For small $\alpha>0$ consider positions
$Z$ at angle $\alpha$ in the positive disk. Define $L$ as
follows.

* If $W$ is a line with tangent $(-1,c)$, then
  $c=R'(0)/R(0)>0$. Use $L(Z)=cZ_x+Z_y$.
* Otherwise write $W$ as $D=x'^2-y'^2=d_0$ in rotated
  coordinates centered at zero. Choose the rotation with
  $d_0<0$ and write $L=2x'y'$. If the angular coordinate in
  this frame is $\alpha-\phi$, then
  $R'/R=\tan(2(\alpha-\phi))>0$, with the cosine positive.

In either case, writing $L=L(Q,\alpha)$ with $Q=x^2-y^2$
in the original frame, both partial derivatives are strictly
positive in a sufficiently small sector. This follows at
$\alpha=0$ from the formulas and $R'(0)>0$, since
$|Z|=\sqrt{Q/\cos(2\alpha)}$.

**Claim.** A small folded ear with monotone $Q$ cannot have
all its upper positions $Z=(x,|y|)$ and all their negatives
on the walk, even setwise. Here we require just one signed
copy, $Z$ or $-Z$, as an actual passage of the walk.

Take $Z$ itself as the passage, by simultaneous negation
if needed. In the open ear $\alpha>0$. We show that outside
countably many $L$ values the angle of every such position
belongs to a countable set. Exclude all local extremal
values of $L(f)$ and $L(-f)$ and the endpoint values in
the ear. We can thus take small intervals with strict
bracketing at a visit on either signed copy.

For a straight $W$, omit also the countable exceptional
levels for genuine $L$ crossings, as in P2. For every angle
except finitely many the two $W$ contacts at that angle and
its opposite are genuine straight interiors. At such an
angle use $A$ on a short genuine $L$ crossing near $Z$,
$P$ fixed at $-Z$, and $B,C$ on these two straight
passages. Midpoint along the line direction and the scalar
solve for the two line contacts with slack: the direction
of $A-P$ is transverse to the radius of $B$, so its dot
product with the line tangent is nonzero. The remaining
midpoint equation brackets $L(A)=L(-P)$. This is a genuine
positive root, proving the restriction in this case.

Suppose $W$ is nonlinear. Fix a retained visit $Z$ and
take a passage near $-Z$ with endpoints strictly bracketing
$L(Z)$ in $L(-P)$. Use a small closed interval of $A$
about the chosen visit on which $L(A)$ varies and stays
strictly bracketed. Use $B,C$ on the two $W$ portions near
the perpendicular to $Z$, with slack. For each fixed $A$
the degree in $P,B,C$ is odd. Here are the details of the
elimination. In the two $W$ variables, midpoint along the
common tangent at the central antipodes and perpendicularity
have independent columns, by nonradiality. Solve these two
tests locally, and set $r=A+P-B-C$, now in the fixed
normal direction. At these solutions $A-P$ is a nonzero
multiple of a quarter turn of $B-C$. Since $D(B)=D(C)$,
$$
          L(A)-L(P)=(A-P)^t
                   \begin{pmatrix}0&1\\1&0\end{pmatrix}r
$$
in the rotated frame. This is a nonzero multiple of the
remaining normal coordinate of $r$, since the gradient of
$L$ at $Z$ is parallel to the normal of $W$ there at the
perpendicular position. Hence the strict bracketing gives
the degree, with positive lower bounds on both lengths.

N §§1–2 give a connected positive second limit spanning the
**entire time interval** of $A$. It cannot come from single
principal assignments. At least one of $B,C$ would move
and stabilize its support to $W$ by N §2, forcing $L(A)$
constant. In a network every member in the limit has the
limiting common direction $e$ of $AP$. Otherwise, as in
N §4, take a small component reaching a fixed boundary
away from this direction. It would be on a single aligned
assignment. A moving $W$ slot again stabilizes $W$, now
forcing the complementary level zero, whereas $L(A)>0$.

In such a network $B,C$ must be fixed in the limit. We
include the details since these slots need not be genuine
at the original angle. If one moves they both do, as
$e\cdot B=e\cdot C$ and the projections on $e$ vary strictly
on the two small $W$ intervals. Work near a tuple with
both on free patches, available simultaneously by using
the common projection. Choose a small closed neighborhood
in these slots so $K$ there consists just of the two
$W$ arcs. At late stages take components reaching the
boundary in these slots. This gives motion already at the
fixed stage with $B,C$ exactly on $W$.

A nonconstant principal motion there that moves a $W$
slot in this network would again have complementary level
zero, excluded. To see this even on restricting to a single
gate, any part off the common direction uses an aligned
assignment. If the direction stays fixed, the gate fixes
its opposite up to a line, hence finitely on the two
nonlinear complementary levels. The other pair then has
only finitely many choices as well. On a mirror, motion in
$B,C$ would require
a fixed axis reflecting one of the $W$ patches to the
other, since the two slots cannot move along a line.
Such a reflection preserves the conic and its center,
and the two patches cannot be paired by a symmetry of the
conic. Indeed at the central antipodes that would require
an axis perpendicular to their radius, excluded by $R'>0$.
Shrink the patches to exclude the finitely many symmetries.
These arguments give constancy of $B,C$ on each one-gate
component. To combine gates use G §6: the two-gate tuple
set is compact totally disconnected. For the projection
to $B,C$ one can see directly that its image is totally
disconnected. Two opposite gates fix the remaining pair
up to a common line, which meets $W$ finitely if that pair
is $B,C$. Two adjacent gates put the other $W$ slot on
a circle, also finite. Thus the $B,C$ image on the two-gate
set is finite. Boundary bumping gives constancy on the
connected family, the required contradiction.

With $B,C$ fixed in the second limit the entire small $A$
interval lies on the perpendicular bisector of $BC$. This
line must be radial. Otherwise take an inner position of
the interval avoiding the finitely many critical points
of the nonconstant quadratic or linear $L$ on it. Its
negative segment is in $K$ by hypothesis. The angles vary
strictly on the line, so take the position with both $W$
contacts in genuine free patches and the two signed straight
contacts genuine by C Theorem 5. Pin the negative contact
and vary the other three. The same elimination gives a
genuine transverse rhombus. This proves radiality. There
are only countably many lines containing intervals of the
walk, giving the claimed countable restriction.

Finally orient the ear with $Q$ nondecreasing. Then $L$
cannot decrease: the first hits of uncountably many retained
levels in a decrease would include two at the same angle,
contrary to $L_Q>0$. Nor can the angle increase. First
hits of increasing angles have strictly increasing $L$
by both partial derivatives, so uncountably many remain
after the level exclusions. This contradicts the same
restriction. Both ends have angle zero, proving the claim.

### O8. Two incompatible witnesses

Use the small paired window of O6. No positive-side S ear
($y>0,v<0$) is possible. Indeed the second angular interval
of O5 crosses every interior perpendicular. Matching I puts
the whole open ear on one line or centered hyperbola. It
cannot return to the horizontal on such a branch.

Every ear has an open inner subarc with no folded duplicate
anywhere else in the window. Here is the verification. Same
signed copies on separated times cannot cover any open
subarc by N §2. On a compact inner subarc we need consider
only finitely many other components: they must reach a
height bounded below. We may thus discard any possible
duplicates with the same sign of $y$ **or** the same sign
of $v$ in testing whether the others cover that subarc.
Indeed each discarded closed coincidence set is nowhere
dense and the remaining finite cover is closed. Use this
on every compact inner subarc. For a V ear the remaining
duplicates would supply both upper positions and their
negatives setwise, one signed copy being the given right
or left passage. This contradicts O7. For a negative-side
S ear the remaining duplicates must be positive-side S.
The only possible source is a single immediate component
on the other side of $t_*$ by the cuts of O6. Its closure
has just one horizontal position, whereas the ear has two.
This proves the assertion, by shrinking to an open subarc
away from the closed duplicate sets.

Compare signs by §7 with $u>0,d=\lambda u$ and the genuine
test O2 valid throughout this window. On a strict V stretch
use $Q+2dy$ and its limit $Q$. On a strict S stretch use
the corresponding exact integral of O3. On horizontal
intervals use $x^2$. Any nonconstant monotone stretch gives
a free witness of its net sign in **any** inner open
subinterval. For S this was checked in O3. For V use a
singleton level or the strict variation of $Q+2dy$ on a
plateau, and compare within that stretch to a singleton
level elsewhere as in §7. Folded positions do not repeat
within a stretch. Only for the final comparison across
$t_*$ must we avoid duplicates elsewhere.

Each side gives a witness pointing **down** in time
directed out from $t_*$. In a side with horizontal times
arbitrarily near, the scalar $F$ drops below $M^2$ arbitrarily
near: every ear has different end values and an interval
on the horizontal cannot stay at $M^2$. A decrease occurs
on some ear or in a horizontal interval by the first-hit
argument at the end of O3, since $F=x^2$ on horizontal times.
Use the subarc just established to avoid duplicates on an
ear, or use uniqueness at an ordinary horizontal interior.

On an immediate strict side, order gives the downward sign
if the scalar varies. A V plateau from the maximum was
excluded in O4. An S plateau from the maximum has increasing
absolute height and therefore downward sign if $y>0$,
by O3. If $y<0$ its sign would be upward, impossible.
Indeed continue the strict S graph to the end of its
positive stretch or to a switch. It must drop somewhere
since a horizontal return on the same level would repeat
the position on a graph. The plateau sign contradicts this
drop by the comparison inside that strict stretch. Thus an
immediate strict side supplies a downward witness on any
inner subinterval sufficiently close to $t_*$.

If just one side is immediate, choose its witness first,
then the other closer to $t_*$ than any duplicate of that
position. If both sides are immediate, their two simple
folded arcs cannot have a common initial subarc. Otherwise
the two right copies would have opposite signs of $y$ by
nonrepetition, and the two left ones opposite signs of $v$.
Restricting to the common part and reversing the left
parameter if necessary gives an actual S passage crossing
the normal, contrary to O1. Hence each simple folded arc
has arbitrarily near open subarcs missing the other, by
injectivity and compactness. Take the witnesses there.

In all cases the two witnesses are unique in folded
coordinates on the intervening interval and have opposite
signs in a common time orientation. The corner comparison
of §7 gives odd degree, contrary to O2. This proves the
oblique assertion.

## Appendix T. Order at a fixed axial gate

This argument uses connected sets of **actual** placements before
the first limit. A connected set of limiting placements alone does
not suffice. Work on the usual sequence of original Jordan curves
and assume collapse. The order of vertices on the curves does not
matter.

### T1. A one-sided displacement

Let $P_i$ be simple compact arcs converging in image to a compact
set $E$. Use plane coordinates $(x,y)$, possibly given by a smooth
chart on the region in question. Suppose there are compact continua
of pairs $(t,w)$ projecting onto the full interval of parameters of
$P_i$, with
$$
 w\notin P_i,\qquad |w-P_i(t)|=o(1),\qquad
 w_x-x(P_i(t))>0,\qquad
 \frac{w_y-y(P_i(t))}{w_x-x(P_i(t))}=o(1) .                  \tag{T1}
$$
Both estimates are uniform. Then every horizontal fiber of $E$ is
connected. The direction may of course be reversed.

Suppose two positions at level $b$ are separated by a missing
position $(x_*,b)$. Fix $\delta>0$ so small that on all late
arcs the positions with $|y-b|\le4\delta$ lie strictly to the
left or right of a fixed open gap about $x_*$. Orient the arc
to pass from near the left position to near the right one.
Between them take a last left contact and next right contact
in $|y-b|\le\delta$, with no intervening contact in that band.
The open portion is entirely above or entirely below the band.
After a subsequence and reflecting and translating ordinates
we may take $b=0$, the portion above, and both ends at $\delta$.

Use $v=y+\eta x$ with $\eta>0$ small. In this portion cut again
between the last left contact and the next right one with
$v\le3\delta/2$. These two contacts are now at $v=3\delta/2$,
and the intervening positions are higher. Indeed all positions
with $v\le3\delta$ in the portion are in the original wider band
by boundedness. In the plane $(x,v)$ close this last cut arc by
a path on or below $v=3\delta/2$, using two short verticals
down and a horizontal between. Inside the gap at $v=2\delta$
its winding is odd. This follows by crossing the closing path
once from below and using the absence of contacts in the gap
up to that height. The same holds at all heights between
$3\delta/2$ and $5\delta/2$ there.

On the cut arc in $v\le3\delta$ maximize
$$
                         x-L(v-2\delta)^2
$$
on the left and on the right separately. Each side reaches
$2\delta$ by its end, so both maximizing heights are within
$\delta/4$ of $2\delta$ for a fixed large $L$ depending just
on the abscissa bound and $\delta$. Choose $\eta$ small after
$L$, before the cuts. At either maximizer (T1) strictly raises
this functional: the displacement has slope
$\eta+o(1)>0$ in the tilted chart. Thus the target from the
left maximizer lies to the right of every left contact at its
own height, and the target from the right maximizer to the
right of every right contact at its height. They are still
on their respective sides of the gap, after narrowing it a
little if needed. The first can be joined horizontally to
the gap and the second to infinity without hitting the closed
path. Hence their windings differ.

Restrict the given continuum to a subcontinuum projecting
exactly onto the last cut interval, by N §1. Its targets
miss the arc and lie strictly above the closing path, by
the **positive** slope in the tilted chart. The differing
windings are impossible. This proves the fiber assertion.
In particular the argument allows retracing in the limiting
set, and requires no displacement bound from below relative
to the errors on the arcs.

### T2. Translation of a genuine vertex

Suppose that at a fixed cut stage we have compact connected
sets of actual rhombi on the retained circuits, with the
following properties along a subsequence.

* Slots $A,P,C$ are genuine. Slot $D$, opposite $C$, is in
  a single shrinking gate tending to $(0,e)$. There is also
  a genuine vertical through passage at $(0,e)$ in the sense
  of C Theorem 5. It need only be available on the original
  curves.
* Every limiting tuple has $C$ on the vertical and the form
  $$
        A=(X,Y),\quad P=(-X,Y),\quad
        D=(0,e),\quad C=(0,2Y-e),
        \qquad X>0,\quad Y>e .                            \tag{T2}
  $$
  We may change the coordinate signs in advance. For example
  (T2) holds by midpoint and perpendicularity if $C$ is
  constrained to a locally pure part of the vertical above $D$
  and $A$ stays strictly on the right.

Write $E$ for a Hausdorff limit of the $P$ projections.
Then **each level of $J_e=x^2-(y-e)^2$ in $E$ is connected**.

In fact take a genuine crossing $D'$ on the original curve
through a small vertical interval bracketing $(0,e)$, staying
within vanishing error of that interval and with room between
its ends and the middle level. Use the test
$$
                      |A-D'|^2=|A-D|^2 .                    \tag{T3}
$$
The signs at the two ends are opposite with slack by (T2)
for a sufficiently short vertical interval. On every root
$D'=(0,e)+o(1)$ uniformly. There is no root with $D'_x=D_x$.
Indeed the other ordinate on the circle is too far away, and
$D'=D$ would already give a genuine positive rhombus. Thus over
the whole connected family the two sides of (T3) in abscissa
have separate degrees, with odd sum. Pass to a subsequence
fixing an odd side.

The $P$ projection is an interval on a simple arc, since it is
connected and stays on the left. Obtain a continuum of roots
on the chosen side covering this interval. Indeed otherwise
partition these compact roots into two clopen pieces separating
the preimages of the two $P$ ends. The degree on either piece
in $D'$ is locally constant over the connected parameter
family, by excision and compactness. It cannot be odd at one
end and zero at the other. For a singleton projection the
conclusion is immediate.

Now
$$
                        P'=P+D'-D
$$
misses the entire original curve. Otherwise $A,P',C,D'$ give
a genuine rhombus by (T3), still with a uniform positive area
bound. Write $\Delta=D'-D$. At the roots
$$
 2(A-D)\cdot\Delta=|\Delta|^2,\qquad
              \nabla J_e(P)=-2(A-D)+o(1).
$$
Consequently $|\Delta|=O(|\Delta_x|)$ by (T2) and
$J_e(P')-J_e(P)=o(|\Delta_x|)$ uniformly. Apply T1 in the
coordinates $(\pm x,J_e)$, taking the sign of the chosen
side. These coordinates are injective above the anchor.
This proves the assertion.

### T3. A surviving interval

The same conclusion holds for compact limits of projections
of the indicated connected actual families, with the same fixed
anchor and strict margins in (T2), by a diagonal choice. More
generally any compact connected subset of the corresponding
first-limit records can be used if one knows it is approached
in position projection by such genuine three-slot subfamilies.
Clopen component records for the **whole root set** can be
used to enforce this additional approximation, as distinct
from the individual slot records of N §2.

If such an $E$ contains the image of a closed interval of $f$,
then $J_e$ is monotone on that interval. In applications the
inclusion follows from the surviving-time projections in
[the fixed-stage argument](one-axis.md). Indeed, except
for countably many levels the fiber in $E$ is a singleton
when nonempty. A nontrivial fiber contains a line or nonlinear
conic interval of $K$, and these supports are listed. Hence
any strict excursion of $J_e$ on the walk interval has equal
end positions, by approaching the two ends from inside with
the same sequence of singleton levels. The connected-level
argument of §4 gives monotonicity. In particular if the
interval contains a height minimum $Y=l$, then an isolated
peak there of $J_a$ is impossible when $e\le a$ and both
neighboring values of $J_a$ are smaller. The difference
$J_e-J_a$ is nonincreasing as a function of height.

## Appendix U. Synchronized overrun cuts

We use the ordinary cuts of C, Appendix W, with **one cut per
selected physical ray** in the extra round below. There is no
change in the hypotheses of G. In particular we do not introduce
arbitrarily many joins at a common gate. The extra rounds are
part of the construction of $f$, chosen before $f$ is known.

Here and below a ray at $z$ is a positive straight initial segment
in $K$. At a visit $t$ to $z$ suppose that a one-sided germ of $f$
runs out on a ray $V$, that $R=-V$ is also present in $K$, and that
the other germ of this visit does not run on $R$. Directions of
rays are taken from $z$. Call $R$ a requested direction at this
visit. Thus the end of a maximal nontrivial straight traversal
requests its continuation if available in $K$. There are at most
two requests at a visit. Statements about positions of a fixed
stage use **first limits** in the original polygons as in W,
including the last-time record $\pi$ of
[Steps](one-axis.md#a-surviving-visit-inside-a-bridge).
A position on a requested ray always means a position of positive
distance along its short pure part. Shorten all ray intervals
below if necessary.

**Conclusion.** There are common numbers $\delta_j>0$ tending to
zero and $\epsilon_j\downarrow0$ at the selected stages $j$.
For each fixed finite list of visits as above the following
statements hold. They are simultaneous, including when the same
visit has two requests.

1. Suppose stage positions on a requested ray occur along some
   subsequence with $\pi\to t$ and positions tending to $z$.
   Their distances from $z$ are at most
   $(1+\epsilon_j)\delta_j$ for all sufficiently late stages
   in that subsequence.
2. On this subsequence there is a retained gate on **one of the
   requested rays at this same visit**, at distance in
   $(\delta_j,(1+\epsilon_j)\delta_j)$ from $z$, with $\pi\to t$.
   If just one direction is requested it is the specified one.
   In particular any stage passage spanning a fixed time
   neighborhood of $t$ in the $\pi$ order contains the gate
   position in its projection. The same is true for a compact
   connected set of first-limit records spanning that neighborhood,
   on the indicated side of a cut in the parameter circle.

The reach in 2 is in every fixed time neighborhood, not necessarily
in the fiber $\pi=t$. A later contraction can send a temporary
join to a nearby permanent gate with a slightly different time.
Item 1 applies in particular to all the requested overruns of
the fiber itself. We give also a version for an entire finite star
at the end.

### U1. The fixed list and macroscopic marks

All centers $z$ that can give a request are on a countable list
known before construction. Indeed the lines supporting intervals
of $K$ are listed by C Theorems 5–6 and EP. The maximal nontrivial
segments on one line form a countable family. Include their ends
and their interior points without local purity, using C Theorem 5
on a countable exhaustion. At a locally pure interior point a
straight traversal must continue through the point, since reversal
would repeat a free interval. At a center in question there is an
antipodal pair in $K$. Either this pair accounts for all rays or
[J §1](../compact/junctions.md) gives a finite straight
star in $K$ near $z$.

At each listed center take a fixed small positive length $\rho_z$
so that each ray present extends to $4\rho_z$ and is locally pure
except possibly at $z$ throughout this interval. When there is a
finite star take the whole ball of radius $4\rho_z$ in that
description. In the two-ray case there may be other, nonlinear
positions arbitrarily near $z$. Use local purity only on the
punctured rays. On each ray arrange once a W cut at a generic
position of radius in $(2\rho_z,3\rho_z)$, called its macroscopic
mark. A missed cut or a cut later erased need not be replaced.
Work with finite increasing lists, eventually including every
center and all of its rays, and with G and W §1 choices throughout.

On a fixed ray, if $f$ uses any point of radius in $(0,2\rho_z)$
then it traverses the ray from the vertex out past its mark. Indeed
locally it can only move along the line, injectively, and any
termination or reversal strictly inside the pure interval would
repeat an interval or give a pause. Thus the marked position has
a unique time. The last circuits must cross the transverse
segment. After its cut no old edge can acquire a new crossing,
and later shrinking joins at distinct centers miss the segment,
as in Steps, fact 3. Hence this mark persists. Conversely a
persistent mark belongs to $f$ by uniform convergence. Thus for
each fixed center the surviving macroscopic marks eventually
record exactly the rays used by $f$. For an unused ray, late
circuits miss a fixed closed middle portion, for instance radii
$[\rho_z,3\rho_z/2]$ in a thin tube. This follows from uniform
convergence and compactness, also for the circuits just before
a selected round, by W §§3–6.

In a finite star, for each visit to $z$ its two neighboring
surviving macroscopic marks in the cyclic order of the marks
**at this center** are on the two germs used by this visit.
Indeed a return before reaching a mark would repeat a ray
interval, and the local star permits no other exit. The two
marks must be distinct. This argument requires no prior naming
of the visits.

### U2. One additional finite round

At round $j$ fix the first $j$ centers, inserting any new
macroscopic marks before the next cleanup. Use W through a stage
$k_j$ so large that $2^{-k_j}$ is less than a hundredth of the
least distance between distinct centers in the round (omit this
requirement for one center), and much smaller than the protected
disk radius. Increase $k_j$ without bound. Perform the ordinary
cleanup of W §4. Take limits at this stage of all the supports
between the finitely many marks in cyclic order, retaining the
data also if no marks at a particular center survive. Call these
the pre-round circuits.

Here is the selection rule, using only pre-round data.

* Consider a ray whose own macroscopic mark is absent and whose
  opposite macroscopic mark survives. At a center with only two
  rays test the whole pre-round circuit for a position on this
  ray with radius in $(0,\rho_z)$. At a finite star with at least
  three rays, test instead the two closed arcs incident to the
  opposite mark in the cyclic order of surviving marks of this
  center. With only one surviving mark use the whole circle.
  A hit for this test means that the fixed-stage limiting support
  on the indicated arcs contains such a position.
* For every positive test keep one witnessing positive radius.
  Choose $\delta_j>0$ so small that $(1+\epsilon_j)\delta_j$
  is below every chosen radius, below all $\rho_z$ in the round,
  below $2^{-k_j}$ and below $1/j$. Here $0<\epsilon_j<1$ is
  prescribed, tending to zero. Attempt just one ordinary W cut
  on each ray with a positive test, in any order, at a generic
  radius in $(\delta_j,(1+\epsilon_j)\delta_j)$.
  Pass to subsequences as in W. This ends the round.

A hit in the test above supplies a pre-round contact at the
chosen smaller radius whenever the ray is unused by $f$ and the
stage is sufficiently late for this fixed center. Indeed the
pre-round circuit misses the outer middle portion of the ray.
The inner portion can only be reached across the smaller cut.
This follows by a tube in the pure punctured ray, whose sides and
outer end miss all the late polygons, using the connected passage
from the witnessed position to a point outside the tube. For
the whole circle use winding to get such a point. We will use
the assertion only for fixed centers.

No cut in the round can erase a contact on a selected small ray
interval at another center in the round, provided that contact
has radius below $2^{-k_j}$ there. Indeed every actual hit of a
new transverse segment is on an original pre-round edge, since
the finitely many earlier joins shrink to distinct points off
that segment. For any deletion in the round, consider the same
two hits in the pre-round circuit. Its retained side has diameter
bounded below by the protected disk, as is seen from the
winding-one circuit and the shrinking joins. Therefore the deleted
side in the **pre-round circle**, including any previously removed
parts between those two hits, has limiting diameter at most
$2^{-k_j}$ by termination in W §4. In applying termination one
can use strict inequalities with fixed slack. The desired
separation follows. The same argument protects the macroscopic
marks of a fixed center in these sufficiently late rounds.

The pre-round estimates hold as well for surviving time records.
In fact the final contraction of a round moves each position
by at most $2^{-k_j}+o_i(1)$, since one may use its last
replacement join and the diameter assertion just proved.
The contractions preserve the limiting last time. Thus the
pre-round positions are uniformly close to $f(\pi)$ in the
same two-stage sense as the post-round ones, by Steps, fact 1.
Every surviving join after the round was allowed in W, and
the no-common-free-subarc assertion of W §4 applies directly
to pre-round subpaths. It also applies to the post-round data
with a cutoff tending to zero, either by lifting the subpaths
before contraction or by the same termination argument on
available gates. In particular the rounds can be retained as
the selected stages in W §6. To see the termination assertion
directly, any still available new gate misses the earlier joins
and each of its hits lifts to an old hit. Each intervening
pre-round portion contains the retained positions up to the
join errors. Two large retained portions would thus contradict
pre-round termination. All conclusions of W use the usual
subsequences, including one common sequence for the nested
records in Steps.

### U3. Which visit owns a ray

We record a localization observation. Fix a ray at $z$. Suppose
along the selected stages, before the round, positive-radius
contacts on it tend to $z$ with $\pi\to t$. If another sequence
of such contacts on the same stages has $\pi\to t'\ne t$,
there is a contradiction. This is true with **no lower bound**
on either sequence of radii relative to the stage mesh.

Indeed choose disjoint small closed time neighborhoods of $t,t'$
with both intervening arcs nontrivial. Both visits are to $z$.
The two neighborhoods can have images contained in the ball of
radius $\rho_z/2$. In each choose a further point of the walk
away from $z$ and off the short open ray, in a neighborhood
slightly enlarged if necessary. Such a point exists: a visit
cannot have both sides in one pure open ray by nonrepetition.
The pre-round passages for these neighborhoods, obtained by
the monotone last-time maps with small slack at their ends,
therefore have limiting images each containing a positive
initial interval of the ray. To verify this for each fixed
stage, the passage from its positive-radius contact to the
off-ray point cannot go out through the outer end. It must
cross every strictly smaller positive radius in the pure tube.
The two initial intervals can be arbitrarily short but overlap
in a free interval. The two complementary paths have sizes
bounded below by absence of pauses on $f$ and convergence
to $f(\pi)$. This contradicts W §4 at those fixed stages.
The same proof works if the second contact sequence is
replaced by a germ of $f$ in the ray at $t'$: take one
fixed positive-radius point on the germ, and the off-ray
point on the other side of $t'$.

Consequently whenever a requested overrun is present along
the sequence of item 1, the ray is unused by $f$. If $f$
used it near $z$ there would be a visit along it, necessarily
different from $t$ by the definition of a request. A position
after the round on the positive ray lifts to such a position
before the round, since the only possible new join there
has its two ends there. In a finite star the lift is in the
pre-round interval between the two incident macroscopic
marks at $t$. This follows from the last-time order, since
the marks have separated limiting times on either side of
$t$. Hence the ray passes the selection rule of U2, using
the mark on its opposite. The two-ray case uses the whole
circle. Passages, their contact points, and their approximations
in these arguments may all be chosen on the common ultrafilter
of the first limit.

At the transverse gate of this selected ray take any pre-round
hit. All such hits have $\pi\to t$ by localization. If a
representative hit is lost at any step, follow its replacement
in the order of the cuts. If still present when its gate is
processed, it is on, or contracted to, that gate's mark.
Thus in all cases the final representative is a retained mark
in the round. It has the same last time, and is on a selected
ray at this same center by U2. After passage to a subsequence
fix that ray, say $R'$. It is unused by $f$, and its opposite
is used, by the macroscopic marks. In a finite star, one
pre-round witness of its selection was in an interval incident
to the opposite mark. The radius of this witness tends to zero,
since $f$ omits the punctured ray and the circuits converge.
The witness has $\pi\to t$: apply localization to it and an
original hit at the retained gate $R'$. Thus the opposite
mark of $R'$ is one of the two neighbors at $t$, so $R'$
too is requested at this very visit. In the two-ray case it
is the only possible selected direction. This proves the
reach in item 2, also in the presence of later contractions.
For the assertion about slot projections, use the preimages
of the two strict bounding times on the retained circuits.
The entire intervening passage in the indicated order contains
the gate. In the record formulation EP III §§2–3 place both
bounds on a single contiguous subpath in any neighborhood of
the slot projection. The cut in the parameter circle excludes
the other way around. Shrink the neighborhood to obtain
inclusion.

Finally no position farther out than the chosen gate survives
in the short pure tube of an unused selected ray. Otherwise
a visit beyond it must return across the gate, since the outer
middle portion is missed. After the single cut there is only
the one mark or join on the transverse segment. A whole circuit
on the outer side of it in the tube is impossible by the
protected winding. If there were no hit left when the cut
was attempted, the same tube argument already excludes any
such visit. This proves item 1.

### U4. Optional finite-star variant

If the desired conclusion at a particular finite-star center
concerns **all unused rays**, instead use every ray with absent
macroscopic mark and test on the entire pre-round circuit,
ignoring its opposite. The proofs of U2–U3 give the upper
bound on every such ray and, if any occurs near the visit,
a reach between the same two bounds in some unused direction
at that visit. This is an alternative to giving priority to
the requested directions. In a cross with two used neighboring
rays and two unused rays the two formulations agree.

These estimates concern extensions on the unused straight
arms. They do not assert a lower bound on every individual
arm, an exact-radius point in the single fiber $\pi=t$, or
a bound for arbitrary bent excursions. The use of the common
scale in a comparison is as follows. Suppose all the requests
at the reflected visit point downward with vertical projection
in modulus at least $\alpha>1/2$, and one is present in the
stage passage. If a second slot is at least as low at every
such contact and the other axial output stays at or above
$c$, midpoint requires an overrun of at least $2\alpha\delta_j$
below $a$ in the remaining slot when $a+c=2l$. Provided that
slot is on the corresponding straight extension at its own
visit, this contradicts item 1. The convergence of the times
in item 2 suffices: the projected passage covers a fixed
neighborhood before this comparison is made.

## Appendix V. An anchor supplied by the compact limit

Use the hypotheses of M[†](#ref-mirror-turn), except replace the
hypothesis on the departure from $(0,c)$ by
$$
 (0,c)\in \overline{K\setminus L},\qquad L=\{x=0\}.
$$
No visit to $(0,c)$ is needed on the walk. A genuine trace means
a Hausdorff limit of contiguous subpaths of the original Jordan
curves, passing to further indices as necessary.

**Claim.** $J_c$ is monotone on the specified interval unless
$K$ has a horizontal germ at $(0,c)$. Even with a germ it is
monotone on every subinterval whose width range is shorter than
a pure initial horizontal interval of the germ.

The last assertion is M §2, which uses no pin times. For the
first suppose there is a turn. Fix the separated ends and their
compact neighborhood as in M §1.

**Local consequence off the axis.** For every $q=(u,c+v)\in K$
sufficiently close to the anchor with $u\ne0$, there is a closed
disk about $q$ whose every nonconstant genuine trace is collinear.
The possible directions are horizontal, vertical, or within
$o(1)$ of the vertical as $q\to(0,c)$.

Indeed M §3 chooses a triangle with odd degree at this pin, and
one can use this same triangle on the whole disk with uniform
boundary clearance. Use W in the two reflected slots and genuine
passages in both the pin and the vertical slot. In the pin slot
take actual subpaths tending to the trace. At each late stage
take an actual connected component spanning the two pin faces
before the first limit. Such a component exists by the degree
and clopen separation, even if the two end positions converge to
the same point. Its projection covers the pin parameter interval,
so the limiting position projection is the full trace. The proof
in M §3 gives a horizontal, vertical or reflected vertical line
since the vertical slot is ungated. The reflected direction tends
to vertical uniformly by shrinking the disks as $q$ approaches
the anchor, as the nearly vertical diagonal has length bounded
below and horizontal displacement tending to zero.

**Passing between disks.** Only finitely many different lines
contain segments of $K$ of any given positive minimum length.
Otherwise take a limit segment and use C Theorem 5 at one pure
interior position. The other segments would have to be on that
same line. It follows that $K$ locally off the axis, within the
indicated neighborhood, lies on finitely many lines. Indeed take
genuine paths from approximations of any point in a smaller disk
to the boundary of the preceding disk, trimming on first exit.
They give segments of uniformly positive minimum length.

Any genuine trace in a compact subset of this off-axis neighborhood
is now on a single line. Cover the compact trace with a neighborhood
where $K$ is on finitely many lines. At their finitely many
intersections on the trace take small disjoint round disks inside
disks of local collinearity, avoiding all nonincident lines.
Outside the open disks the distinct lines are separated near the
trace. Label points of approximating paths outside by the unique
nearby line. Different labels require a subpath inside a closed
disk joining two different labels on its boundary. Its limit on
a subsequence contains points on two different lines away from
the intersection, and lies on the union of finitely many incident
lines. This contradicts local collinearity. To test any two
nonintersection positions on the trace the disks can avoid them.
Connectedness deals with any remaining intersection positions.

**A trace meeting the axis.** Choose a small closed ball about
the anchor inside the neighborhood, keeping room to enlarge it.
For any genuine trace $H$ there, $H\cap L$ is empty or an interval.
Otherwise choose two points on opposite sides of an axis gap and
a shorter closed gap between them. For small $\delta$ all points
of approximating paths with $|x|\le\delta$ miss the shorter gap
in ordinate, and both sides occur. Between consecutive opposite
sides take a subpath with $|x|\ge\delta$ and endpoints with
$|x|=\delta$. Its limiting trace is collinear by the preceding
paragraph and joins heights separated by the length of the
shorter gap. Its line is $x=\delta$ or $x=-\delta$, since its two
ends have the same sign of $x$. This contradicts finiteness of
long supports as $\delta\downarrow0$.

If a genuine trace starts off-axis and meets the axis, it also
contains an initial straight segment to a point of $H\cap L$,
obtained by stopping at the first $|x|=\delta$ and passing to
limits. The same assertion holds at the final end. If the
resulting segment meets $L$ at the anchor, it is horizontal.
In fact positions along the segment approaching the anchor
admit nonconstant genuine subtraces on that line in the local
disks by trimming the approximating paths producing the segment.
The direction constraint forces horizontal or vertical, and the
segment is off-axis.

Finally let $q_n\to(0,c)$ be off-axis and take genuine traces
from $q_n$ to the boundary of our fixed ball, inside it. If
infinitely many miss $L$, their supports have lengths bounded
below, so one line supplies a segment from the anchor, necessarily
horizontal by the same direction test. Otherwise take the initial
segments to the axis at $(0,y_n)$. If these have a subsequence
of lengths bounded below, the same finiteness argument and the
single axis intersection on a fixed support apply. Hence assume
$y_n\to c$. If the axis intervals shrink to zero on a subsequence,
the terminal segments from those intervals to the boundary have
lengths bounded below and again give a horizontal germ. In the
remaining case the axis intervals have lengths bounded below.
Pass to a subsequence extending a fixed positive distance on one
side of $c$. Their union and closure give a single vertical
interval containing all the remaining $y_n$. Every $y_n$ is
impure by the initial segment, so by C Theorem 5 eventually
$y_n=c$. This gives the required horizontal germ in the last
case too, proving the claim.

## Appendix X. Zero degree across a valley ending in a plateau

This is a local assertion for a pair of genuine passages through
a reflected contact. The overrun may be on a pure terminal leaf
of $K$. The proof does not require a continuation through its base
on the same line, a bound for the length of the leaf, or a
prescription pairing its original excursions.

### X1. Orientation and hypotheses

Reflect height if necessary. Write the axial positions as
$$
       (0,a),\quad (0,d),\qquad a<d,\qquad h=(a+d)/2 .
$$
$D$ is the slot at $a$ with an **upper** overrun, $C$ the slot
at $d$. Write
$$
 D=(u,a+v),\qquad C=(w,d+z),\qquad J_b=X^2-(Y-b)^2,\qquad g=J_a .
$$
The reflected positions on the ordinary walk are $(\pm X,Y)$,
with positive width near the times in question. Assume:

1. At $t$ the folded position is $Z=(r,h)$, $r>0$. Nearby
   $Y\le h$. On a plateau $[t,t']$ of positive length,
   $g=g(t)$ and $Y$ strictly decreases. Near the far end $t'$
   and a little past it, $2Y-a$ is interior to the vertical
   traversal at $C$, $Y>a$, and $g$ is nondecreasing, strictly
   above its plateau level afterwards.
2. $K$ contains the upper vertical ray at $(0,a)$ and no
   horizontal ray there. At $(0,d)$ it contains the lower
   vertical ray. There is no genuine vertical through passage
   at $(0,d)$.
3. For a fixed sufficiently small $\delta>0$ we have a gate
   approaching $(0,e)$ where $e=a+\delta$. Both retained sides
   at this gate are genuine until they leave a fixed small ball
   of radius $R>\delta$ about $(0,a)$. Neither has any limiting
   position $(0,a+v)$ with $\delta<v\le R$ on these portions.
   This holds for a final cut on the pure upper ray below the
   old gate distances. Either side may instead be stopped
   on first reaching any fixed strictly negative $v$ within
   the ball, before any further gate there. The proof in X4
   then uses a smaller negative displacement.
4. On the incoming side near $t$ the values of $J_e$ are
   strictly above $J_e(Z)$ away from $t$. This is a condition
   at the **fixed** gate. It holds for a through graph from T2
   on which the level is used just once, since the outgoing
   plateau immediately decreases $J_e$. It follows also if
   $g>g(t)$ and $J_d\ge J_d(Z)$ on the incoming side by taking
   a strict convex combination up to an additive constant.

At the gate stage take true $A,P$ subpaths with limiting
images on the indicated two-sided interval of the folded walk
near $t$, and all four ends separated from $Z$. True means
genuine on the original Jordan curves. Only inclusion of their
limiting positions is needed. Use the entire shrinking segment
at $D$, and whole true passages of $C$ over a small box about
$(0,d)$ described in X4. Use the equations
$$
          A+P=C+D,\qquad (A-P)\cdot(D-C)=0
$$
and the fourth scalar
$$
                         J_e(P)-J_e(Z).                     \tag{X1}
$$
For plane arguments use their actual abscissa, squared.
All boxes have a fixed positive lower bound on both diagonal
lengths at possible roots.

**Claim.** On this product the degree is zero modulo two at all
sufficiently late original indices. The same holds using the
fourth scalar on $A$, or with vanishing uniform errors in the
scalar. A pin-time formulation is given below.

All genuine traces in this argument use the same original
indices as W. Subsequences of these indices may be used with
the fixed-stage estimates retained. The first part of the
proof uses a separate test on the ordinary walk near $t'$.
Only X4–X5 use the particular genuine through graph near $t$.

### X2. A positive off-axis pin is impossible

In a sufficiently small ball about $(0,a)$ there is no genuine
trace starting at $(0,e)$ and containing a point $u\ne0$,
$v>0$. The ball can be fixed before $\delta$ is chosen.
Stop the approximating paths at such a point in the limit.
No time lift to $f$ is needed for this pin, and the intervening
part may have $v<0$.

Use the far end of the plateau test in [the steps](one-axis.md).
Take a square of reflected times from a pure interior cut
$\alpha$ near the far end of the plateau to an exterior time
$\beta$ just beyond $t'$. Both reflected patches at $\alpha$
are pure in $K$ and the opposite vertical is pure at $2Y(\alpha)-a$.
On the whole time interval $g$ is nondecreasing, so the folded
position is injective. Indeed a repetition would put the
intervening interval on a single branch, impossible by N §2.

Choose $\beta$ as follows. In a short exterior interval either
there is a horizontal interval of the walk or there is a smaller
interval on which $g$ varies and $K$ is purely vertical near
the opposite outputs $2Y-a$. Indeed there are only finitely
many exceptional output heights. If $g$ were constant on every
interval missing these heights, the countably many constant
values and the finitely many compact images in $g$ of the
exceptional rows would cover a nontrivial level interval.
Some exceptional row would give a level interval, hence a
horizontal segment on the folded passage. Its inverse is a
time interval by injectivity.

In the horizontal case choose $\beta$ in its interior. Otherwise
choose $[j,k]$ in the pure-output region with $g(j)<g(k)$.
Maximize $g+2\epsilon Y$ on $[j,k]$ for a sufficiently small
$\epsilon>0$, obtaining $\beta>j$. For $0<v<\epsilon$,
$J_{a+v}$ is strictly greater at $\beta$ than at each earlier
time of $[j,\beta]$. Use the strict convex combination of the
two functions up to a constant, with equality impossible by
injectivity. This choice needs no bounded variation.

Take the pin ball small after these choices. At solutions with
$C$ vertical the residual equations for $A=(X(s),Y(s))$,
$P=(-X(b),Y(b))$ after eliminating the ordinate of $C$ are
$$
 X(s)-X(b)=u,\qquad
             J_{a+v}(s)=J_{a+v}(b).                        \tag{X2}
$$
Keep the output on the vertical interior with slack in the
whole square. At the positive terminal pin the degree on the
square times the vertical slot is odd. This is the plateau cut
degree of the steps. For $v>0$ small, $J_{a+v}$ decreases
strictly into the square at $\alpha$ and has the strict inward
comparison at $\beta$ proved above. At zero pin the two times
must agree, giving boundary clearance outside the two corner
neighborhoods. For fixed $v>0$ map the two exterior edges of
the time triangle by the coordinate difference in $(X,J_{a+v})$.
The path starts and ends at zero in opposite open half-planes
near its ends. Its windings about $(\pm u,0)$ sum to one modulo
two for small $|u|>0$, by straightening the two end pieces
in those half-planes inside a small disk. The opposite triangle
exchanges the targets. The boundary clearance allows all small
nonzero $u$ throughout the small positive $v$ range.

Prescribe positive at the terminal pin face and negative at all
other boundary roots. Use W in $A,P,C$ only. Keep $C$ ungated on
a small vertical interval about $2Y(\alpha)-a$, and also
about $2Y(\beta)-a$ in the pure-output case. For this bracket
the heights by pairs of generic gates inside the pure intervals,
merging overlaps. Replace each corresponding $C$ portion by a
true vertical crossing with joins shrinking at its two gates.
The bracketing gates may be made permanent
in W on this actual vertical traversal. This separate slot
path need not be simple. It meets the finite-chain requirements
of G, and in the second limit we use only the vertical positions
and the strict clearance at the two ends of the whole vertical.
The true crossing can have backtracking.

For $D$ use the specified genuine path. The degree and N §§1–3
give a connection between the prescribed signs. The three
moving slots rule of N §2 is unchanged. In particular a
nontrivial limiting $D$ motion on single supports stabilizes
those supports. Only finitely many distinct lines or irreducible
conics carry continua in $K$ of any given positive minimum
diameter. Otherwise use an open free graph interval in a limit
continuum by C. The approaching continua must contain a subarc
from near a fixed interior point to one end of a smaller
interval in this graph, by connectedness and their diameter
bound. Some fixed subarc is used infinitely often, impossible.

### X3. Checking the signs in the pin test

We verify that the preceding connection is necessarily a
network with vertical limiting common direction for $CD$.
Use (X2) and choose the pin neighborhood so small that $CD$
is much closer to vertical than to either diagonal line.

At the initial pin face $D$ cannot move off the axis on
one assignment, since its position is pure vertical. At a
horizontal exterior corner the negative witness is on the
axis. Use the broken vertical test[†](#ref-broken-vertical)
§3. In this case no endpoint regularity is needed: $J_{a+v}$
is strictly varying on the horizontal germ and we can choose
the end off its zero level for all small $v$. Thus a single
assignment cannot reach the terminal pin from these witnesses.
An attachment back to the exact common direction stays on the
axis in both $C,D$, giving that common direction vertical.

At either remaining corner $C$ is vertical and ungated in
a neighborhood at late stages. A varying connected part on
a single assignment must move $C$ at that stage. Indeed a
fixed ungated slot would leave every one-gate part with
two fixed slots, impossible by the finite intersection
argument in N §2 and G. Consequently $D$ is on a vertical
or horizontal line, and if the part is an attachment its
common direction for $CD$ is vertical. For the latter assertion
use G: the vertical carrying $C$ must be an aligned coordinate
line or, in a fan, a diagonal line of that frame. The latter
is excluded by the angle margin. These arguments apply in
arbitrarily small position neighborhoods with the stated
slot and time restrictions. A connection moving out of such
a neighborhood gives a nonconstant local part by trimming.
Thus on single assignments the same support restriction
persists up to the other end.

At the initial plateau cut $\alpha$ one has $u=0$ or $v=0$
by (X2), since a corner witness has both times in the plateau.
A horizontal $D$ motion to the terminal pin would require a
positive $v$ already at the witness and so is impossible by
vertical purity there. A vertical $D$ motion would require
all four supports vertical. Neither reflected position can
then move locally on its plateau, contradicting the three
moving slots rule. For a slanted exact common direction through
the witness, all moving parts in a small neighborhood at
sufficiently late stages must have the exact common direction,
since no attached motion there is possible by the preceding
paragraph. This uses boundary bumping off the closed set of
exact-direction members if necessary. On such a connected
part the line of $AP$ is fixed, since only $A,P$ can be
gated and there are only finitely many gates. In the limit
the line meets the two plateau supports in finitely many
points since it is nearly horizontal. Then $A,P$ are constant
on the limiting connected part and the line of $CD$ through
their midpoint is fixed. The vertical constraint on $C$ makes
$C,D$ constant also. This contradicts connection out of a small
position neighborhood of the witness.

At the other corner $\beta$ with pure opposite output there
is a useful **order check**. On any off-axis solution,
$\operatorname{sgn}(Y(s)-Y(b))=\operatorname{sgn}u$, by (X2)
and the strict sign of $Y-a-v$. At the positive terminal pin
we therefore have
$$
                      \operatorname{sgn}(s-b)=-\operatorname{sgn}u .
$$
At an off-axis negative witness at the corner $\beta$ the
sign is instead $\operatorname{sgn}u$. Indeed $v>0$ is
excluded by the strict exterior comparison. For $v<0$ use
$g(s)-g(b)=-2v(Y(s)-Y(b))$ and monotonicity. For $v=0$
the two $g$ values are equal and $Y$ is larger at $\beta$
by the maximizing choice and injectivity. Thus a connection
from this witness to the terminal cannot have $u$ of fixed
nonzero sign throughout: equality of times requires $u=0$.

A horizontal $D$ motion on one assignment is again impossible
to the terminal, and a vertical one is excluded by this order
check or by starting on-axis. To rule out a slanted exact
direction, fix a short closed corner interval ending at
$\beta$ in the pure-output region. Throughout the product of
these two intervals a moving part of the network must again
be exact-direction with the line of $AP$ fixed, at sufficiently
late stages. If the whole connection stays there, $u$ has
one strict sign in the limit since $C$ is vertical and the
direction is slanted, impossible. Otherwise take the part
up to the boundary of this corner region. More explicitly use
a connected part confined to it, meeting the original witness
and reaching a time face at the inner end of the interval.
This can be done by trimming the first-limit connections.
Take the pin ball small after fixing the corner interval.
The times $s,b$ are then as close as desired at all solutions
by injectivity and (X2). Thus the time originally equal to
$\beta$ at the witness sweeps in the limit at least the final
half of the fixed corner interval, covering the other witness
time too. Its folded positions lie on a single nearly horizontal
line. On this line in the corner $J_{a+v}$ is strictly
monotone in $X$ for the witness's $v$, since $X$ has a
positive lower bound and the slope can be made arbitrarily
small. This contradicts (X2) at the slanted witness with
unequal widths. This finishes the direction check.

Now take the positive witness's attachment back to vertical
alignment as in §4 of the broken vertical test. $D$ cannot
move horizontally from the vertical at a positive $v$ by
purity. The other alternative gives $C$ fixed, and $A,P$
moving vertically and horizontally from one common folded
position $(x_*,Y_*)$. We can exclude this **locally** without
extending the $D$ motion on $f$. Set $H=Y_*-a-v_0>0$ for
the aligned pin $(0,a+v_0)$. After reflecting in the vertical
if necessary the motion is
$$
 A=(x_*,Y_*+\sigma),\qquad P=(-x_*+u,Y_*),\qquad
 D=(u,a+v_0+\sigma),\qquad
 2x_*u-u^2=2H\sigma-\sigma^2.
$$
The changes of $g$ on the two folded positions are
$$
 -2(Y_*-a)\sigma-\sigma^2,\qquad -2H\sigma+\sigma^2 .
$$
For small nonzero $\sigma$ both changes have the same strict
sign. Since $g$ is monotone and the common time unique, both
motions require the same time side on the folded walk. A
vertical and a horizontal interval on that same side are
impossible. This proves the assertion of X2.

**Disconnected starting levels.** Even if the upper ray at
$(0,a)$ is unknown, suppose there are arbitrarily close
points $(0,e)$ with $e>a$ at which $K$ is purely vertical.
The same test on any true trace starting there still gives
a horizontal segment in $K$ to the axis at the height of
every off-axis terminal position with $v>0$. Indeed only
the initial witness used purity at that particular height.
If a horizontal assignment from a corner reaches the positive
terminal at its own height, the corner is on-axis by the
strict comparison, and this already gives the segment.
In the network case omit the final purity exclusion of the
horizontal alternative. The positive conic contradiction
remains unchanged. The radius of the test ball is uniform over
these starts.

It follows that $K$ contains an upper vertical ray at $(0,a)$.
From each such starting point follow a genuine path in a
small fixed closed rectangle $|u|\le\rho$, $0\le v\le\rho$
inside the test ball until first exit, using approximations
and taking limits. Every intermediate positive level belongs
to $K$ on the axis by the preceding segment assertion applied
to the corresponding prefixes. Thus for each start we have
an axial interval to height $v=0$, to height $v=\rho$, or
to a positive level with a horizontal segment of length
$\rho$ in $K$. There are only finitely many such last levels
by the finiteness argument in V. Taking starts down to zero
gives the ray in all cases.

### X4. Moving the gate and grouping the $C$ passages

Choose $m>\delta$ so small that the lower $C$ window of
depth $m$ is inside its pure punctured interval and misses all
other gates of that slot. Take the genuine $A,P$ arcs so short
that every limiting distance
$$
                  p=h-Y_A,\qquad q=h-Y_P
$$
is nonnegative and less than $\min(\delta,m-\delta)/8$.
Require also that at the initial gate the entire limiting
midpoint output in $C$ is in a pure vertical neighborhood of
$(0,d-\delta)$. Write $p$ also for the height deficit of the
right slot after any interchange and reflection.

For any prescribed small $\eta>0$ both true sides of the
$D$ gate have prefixes with $|u|\le\eta$ reaching a common
level $v=-\gamma<0$ before leaving the fixed ball, for some
$\gamma>0$ independent of the original index. Indeed stop
each at the first hit of $|u|=\eta$, the boundary of the
ball, or a proposed small negative level. If the assertion
fails, take a limit of prefixes for levels tending to zero
from below. The resulting genuine trace has $v\ge0$ and can
contain no off-axis point with $v>0$ by X2. Nor can it contain
a nonzero horizontal position at $v=0$, since by connectedness
that would give a horizontal ray in $K$. A vertical trace
reaching the boundary contradicts the gate bound in X1. This
proves the assertion. On the selected prefixes up to the
first negative level $-\gamma$, every limiting point with
$v>0$ is vertical by X2, and $v\le\delta$ in the limit
throughout. A side that just goes straight down through $a$
in the limit presents no issue.

Use the two prefixes as moving ends of a straight segment.
They may move with their $v$ coordinates equal up to $o(1)$.
Indeed the two starting values are $\delta+o(1)$, their maxima
at most $\delta+o(1)$, and the final value $-\gamma$ is a
minimum on both. Clip and perturb uniformly by $o(1)$ to
piecewise linear functions with unique common maximum at the
start and minimum at the end and no common interior critical
value. The equality set on the parameter product gives a path
between the two corners, since these are the only degree-one
vertices in an otherwise degree-two finite graph. Thus all
limiting positions on the moving segments with $v>0$ have
$u=0$, and all positions have $|u|\le\eta$.

Only now choose the $C$ box
$$
                   |w|<\lambda,\qquad -m<z<m' .
$$
Take $m'<\gamma/2$, also smaller than the distance to any
other gate above $d$, and then $\lambda$ sufficiently small.
There is no comparison required between the two overrun gate
radii if both are present. Group occurrences at the initial
output by whole contiguous true passages in this box, ending
on its boundary. No relevant passage has an end on the upper
face. Otherwise by taking widths tending to zero one obtains
a genuine vertical crossing from below $d-\delta/2$ to above
$d$, contrary to X1. We need consider only passages that meet
a small fixed neighborhood of $(0,d-\delta)$ with $z<-\delta/2$.
Thus the remaining ends are on the lower face or the two
side faces. The condition of being true until leaving the
box is the only one needed about the grouped passages.

There is no requirement that the two ends be on the same side
of the vertical. At a side end with $w<0$ choose scalar (X1)
on the left slot $P$, and at a side end with $w>0$ choose
it on $A$. At a lower end either one works. Interpolate these
choices as a continuous function of the $C$ parameter, by a
convex combination supported for the transition in
$z<-\delta/2$. This is possible since the passage contains
an occurrence in that open region.

At the initial gate interpolate to this prescription from
(X1). Every limiting zero of the geometric equations has
$C$ on the vertical and $A,P$ folded to the same position,
by midpoint and orthogonality. Hence at a zero of any of the
scalar interpolations that position is $Z$ by X1, and the
$A,P,C$ ends are all excluded with slack. At either end of
the $D$ segment every slot is genuine, so collapse excludes
actual roots. The same proof allows vanishing uniform errors
in the original scalar.

### X5. Boundary checks and the terminal degree

Keep the resulting scalar while moving the segment in X4.
All checks except the genuine end test are in the limit,
so give the required clearances by compactness. In particular
$C$ cannot be on the lower face, since $z=-p-q-v$ and
$v\le\delta$. Where the scalar is mixed the output has
$z\le-\delta/2$ and hence $v>0$. Both $C$ and $D$ are
therefore vertical by purity and X4, so the two folded
positions agree and must equal $Z$. No boundary problem
arises at a mixed scalar.

Elsewhere by interchanging the slots and reflecting in the
vertical when necessary we may take the scalar on $P$, so
$P=(-r,h)$. The only possible side end of $C$ with this
prescription has $w<0$. Write $\Delta J_b$ for the difference
from the value at $Z$, evaluated on $A$. At a zero,
$$
 \begin{split}
 z&=-p-v,\\
 2(X_A+r)w&=\Delta g-2vp,\\
 2(X_A+r)u&=\Delta J_d-2zp .
 \end{split}                                                \tag{X3}
$$
These follow by adding and subtracting the midpoint and
perpendicularity identities.

* On the incoming side, $\Delta g-2vp\ge\Delta J_e>0$.
  Thus $C$ cannot be at its side end. At an incoming end
  of $A$ this positive margin also excludes a zero by taking
  $\lambda$ small enough.
* On the outgoing plateau with $p>0$, the last line reads
  $(X_A+r)u=-(d-a+z)p$. Thus $v>0$ is impossible, since it
  would have $u=0$. For $v\le0$ we get $w\ge0$. An outgoing
  end of $A$ is excluded by taking $\eta$ small in advance
  in X4, since $p$ there is separated from zero.
* At $Z$ we have $w=0$, and the through arcs have neither
  end there.

This excludes every $A,P,C$ end, with the reflected argument
when using the other scalar. At either moving end of the
segment every slot is genuine, so there are no actual roots
there, without any requirement of limiting separation.

At the terminal segment $v=-\gamma$ there can be no mixed
scalar. With the same convention on slots, (X3) gives
$$
                2(X_A+r)w=\Delta g+2\gamma p\ge 2\gamma p .
$$
Take $\lambda$ sufficiently small **after** $\gamma$.
This forces $p<\gamma/2$ and hence $z=\gamma-p>\gamma/2$,
outside the box. Therefore there are no terminal roots. All
choices made before $\lambda$ remain valid on this thinner
box. This proves the zero degree assertion.

For the pin-time formulation suppose the selected pin approaches
$Z$ and the folded paths on either side tend only to the respective
closed sides of the monotone level in (X1). One may use a scalar
changing sign at that time with the corresponding signs at the
ends. Interpolate it to (X1). On any sequence staying away from
the central position the two signs agree eventually, so the
initial boundary check in X4 applies unchanged.

### X6. An unused horizontal arm at the overrun

Here is a variant when the retained position at $a$ has no
horizontal germ on $f$, but $K$ may have one. **Local input.**
Allow the two sides from the new $D$ gate in X1 to have older
horizontal cuts on the row $v=0$. More precisely require the
following for any arbitrarily small $\eta_0>0$.

* In addition to the true pieces of each side we may use
  finitely many joins shrinking to generic points on the
  horizontal row with $0<|u|\le\eta_0$. The sides still start
  at the original gate ends, stay in the test neighborhood
  up to first exit from radius $R$, and have the same upper
  vertical bound. Their limiting horizontal reach on the
  row is at most $\eta_0$.
* The horizontal points are selected after the actual through
  arcs near $Z$ are available. These are auxiliary replacements
  for the motion of the gate ends in the degree homotopy only,
  not changes to the original test contours.

In particular this input is available for a pure unused
horizontal ray at the given visit when the test contours in
a fixed time window miss a fixed outer portion of that ray.
Take the window ends away from the short punctured horizontal
rays, the window inside a fixed small neighborhood in which
these rays have no other exit. On either side of the new
gate, at a generic point on the ray short of all old cuts,
replace the portion from first to last crossing of the thin
transverse strip by the joining segment. Here use the actual
gate segment across the pure ray at that point. Every retained
visit beyond this level on the pure ray required an entrance
and an exit through the gate, by purity and the missed outer
portion. Do this also for the other horizontal direction if
present. An auxiliary replacement can remove a previous one.
The resulting path need not be simple. Use a radius $R$
smaller than any old gate distance but greater than $\delta$,
and stop on first exit. The window ends can be fixed before
choosing $R$, with positive distance from the center. All
surviving joins in this part apart from the original gate
are the new horizontal ones. These choices use first limits
with the usual subsequences. The upper vertical bound is the
one on the retained visit window from the original gate cut.

The proof in X2–X3 still excludes off-axis positive $v$
on a limiting prefix of this modified pin. Use the finite
extra joins in G. The only change is that the line of $AP$
at a slanted exact direction can also be determined by a
$D$ gate. This fixes $C$ on the vertical and hence the
midpoint. Thus the same finiteness argument applies.
To obtain the prefixes in X4 with a prescribed $\eta$ take
$\eta_0<\min(\eta,R)/2$. A limiting prefix with $v\ge0$
and no positive off-axis point lies on the upper vertical
or on the horizontal part of reach at most $\eta_0$. It
can neither reach $|u|=\eta$ nor reach radius $R$. This
suffices for the negative level and the motion as in X4.

One extra boundary check is essential since the ends of our
moving segment can now themselves be artificial. In the
degree after initial interpolation use the selected scalars
of X4 shifted by a common small **positive** level $\tau$:
replace $J_e(Z)$ by $J_e(Z)+\tau$. The order is to choose
the auxiliary positions first, then $\lambda$ sufficiently
small, then $\tau>0$ sufficiently small. The initial shift
is a valid homotopy by the initial check with the original
genuine gate ends. The checks at the $A,P,C$ ends and the
terminal exclusion in X5 have strict margins at fixed
$\lambda$ when $\tau=0$, hence persist. Use a transition
strictly in $z<-\delta/2$ as before.

We claim that for all sufficiently small $\lambda>0$ and
then all sufficiently small $\tau>0$ no limiting root occurs
at any auxiliary join. Otherwise let both parameters decrease
to zero along counterexamples, taking one of the finitely many
join positions. There $v=0$ and $u$ is fixed nonzero. The
height equation precludes a mixed scalar. After reflection
and interchange assume the scalar is on $P$, whence $P$
tends to the folded position $Z$. Also $w\to0$. Thus (X3)
forces $A$ to a position on the outgoing plateau different
from $Z$, since $u\ne0$. Its height is strictly below $h$.
Therefore the limiting $C$ position on the vertical is
strictly below $d$ and purely vertical. For the proposed
first-limit roots for large members of this sequence one
already has $w=0$ exactly, with $A$ on the outgoing plateau.
Indeed the times on the incoming compact interval cannot
approach a different point of that plateau, since $g>g(t)$
there except at $t$. The geometric equations now require
$g(A)=g(P)$, impossible since $J_e(P)>J_e(Z)$ puts $P$
strictly on the incoming side. This proves the extra check
and the same zero degree under the stated local input.

## Appendix Y. An interior anchor from a shrinking axial overrun

Use the ordinary reflected passages from the two repeated ends
in the one-anchor theorem[†](#ref-one-anchor-lens).
Suppose $D=(0,a)$ is a visit on $f$ with off-axis positions
arbitrarily close on one specified time side, which has no
initial horizontal germ. Work on an open interval of the
reflected passages where $Y>a$ and $2Y-a$ is interior to
a vertical traversal of $f$ for $C$. Height reversal gives
the analogous statement for $Y<a$.

**Claim.** $J_a$ is monotone there if there are ordinary W
stages tending to infinity with first-limit **pure vertical** positions
$(0,a+\lambda_j)$, $\lambda_j\ne0$, at times converging to
the visit to $D$. Thus the initial vertical need not survive
on $f$, and no bounded variation hypothesis is required.
Use the W choices in N, so these stages may be combined
with arbitrarily late stages in the other slots. Here
$\lambda_j\to0$ by the W approximation. The pure positions
need not lie on a common interval. Purity is automatic for
a sequence of shrinking positive overruns along a fixed ray,
by C Theorem 5.
The claim concerns the interior height interval. The separate
degree in X handles a specified valley on its closure.

### Y1. Square and pin windows

Suppose there is a turn of $g=J_a$. Fix a sign
$\sigma\in\{-1,1\}$ for the terminal pin's vertical
displacement. Choose a strict turn of $\epsilon g$, with
$\epsilon=\pm1$, having a peak over equal end levels and
unequal end widths, by M §1. Work on a compact interval with
strict vertical output clearance. As in §1 of the broken
vertical test, the end levels may avoid zero, plateau levels,
and the nowhere dense $g$ values on the finitely many exceptional
output rows at positions not locally horizontal. This uses only
C Theorem 5. Indeed choose a level in the open interval given
by M §1, avoiding local extrema too. At either chosen end the
walk is horizontal, or $C$ is locally pure vertical so that
M gives local monotonicity of $g$. In both cases $\epsilon g$
is nondecreasing in the inward direction near the end.
The folded positions in each such small end interval are
injective, as in X2.

For a pure opposite output, adjust the end a little as follows.
On a short compact interval of strict overall inward increase
choose a minimizer of
$$
                     \epsilon(g+2\sigma\eta Y)
$$
for $\eta>0$ sufficiently small. It lies short of the inward
end. Then $\epsilon J_{a+v}$ has strict inward comparison
from this adjusted end whenever $0<\sigma v<\eta$, by convex
combination and injectivity. Keep horizontal ends locally
horizontal and off the zero level. These adjustments can be
made arbitrarily small while retaining that at zero pin a
solution with one time at an end must have both times at it.
Indeed the original end level has a strict gap on every compact
inner interval, the two end widths are separated, and in each
end interval we have injectivity. The two new end levels need
not be equal. Use a square on this adjusted interval and the
vertical slot as in X2. For every sufficiently close off-axis
pin with $\operatorname{sgn}v=\sigma$ the degree is odd by
the identical two-triangle proof with scalar $\epsilon J_{a+v}$.
The square is fixed for this sign.

Take **any** sufficiently early terminal time of the specified
departure with $u\ne0$ and $\operatorname{sgn}v=\sigma$.
For each sufficiently large $j$ use the pin on the ordinary
stage $j$ contour, starting at the stated axial position in
the first limit and ending at this terminal time. Take actual
parameter representatives of the initial position. The
convergence of starting times and W ensure the whole resulting
pin portion stays in the prescribed small ball, and all terminal
positions remain in the protected open pin set. Retain the
stage $j$ time on this interval as a coordinate. First use
arbitrarily late W stages in $A,P,C$ **with $j$ fixed**, keeping
$C$ ungated on compact pure patches around the designated end
outputs as in X2. This ensures both positive terminal degree
and an initial negative pin on a true pure vertical. Use N §§1–3
as in X2. No uniformity of the size of the initial pure interval
in $j$ is needed.

### Y2. Why the common direction must be vertical

The initial face and horizontal corners work as in X3. At a
pure-output corner consider a small closed end interval on
which $g$ is monotone and the $C$ position is vertical and
ungated in the comparison. Shorten the pin ball in advance
so that whenever one time is at that end, the other is in
the final quarter of this interval, measured from the end.
This follows from the uniqueness of the limiting end positions.

Let $\kappa=1$ for $g$ nondecreasing in time on the end
interval and $\kappa=-1$ for nonincreasing. At the terminal
pin if both times are in this interval then
$$
             \operatorname{sgn}(s-b)=-\kappa\sigma\operatorname{sgn}u .
$$
Indeed this is (X2) with $Y-a-v>0$. At an off-axis negative
corner witness the sign is $\kappa\sigma\operatorname{sgn}u$
instead. A witness with $\sigma v>0$ is excluded by the end
comparison. For $\sigma v<0$ use (X2) again. At $v=0$ the two
values of $g$ agree, and $\epsilon\sigma Y$ is strictly smaller
at the end by its minimizing choice and injectivity. This gives
the same sign since $\kappa=\epsilon$ on the left and
$\kappa=-\epsilon$ on the right.

On single principal assignments the ungated $C$ motion forces
$D$ vertical or horizontal as in X3. A horizontal assignment
to the terminal pin would have its same nonzero $v$ and so
must start on-axis. Then the two times agree at the corner.
The aligned zero pair would be $C,D$, with origin $(0,a+v)$.
Both reflected positions would stay on their original
$J_{a+v}$ level, impossible by the strict inward inequalities
since at least one must move. A vertical assignment has
fixed $u\ne0$. It cannot stay in the corner by the order check,
since equality of times requires $u=0$. Nor can it leave
the corner. At a solution with both times in this corner,
the two times are uniformly close by injectivity as the pin
window shrinks. On reaching an inner time face of the corner,
the time that started at the original end must therefore have
swept at least half the end interval, including the other
witness time. Both folded witness positions would be on that
one vertical line, contrary to $u\ne0$.

For a network the local attachment exclusion for a slanted
common direction is unchanged by the use of a stage $j$ pin.
In the slanted exact case, the line of $AP$ again has finitely
many choices at each first limit. In addition to gates at $A,P$
there may now be a $D$ gate, but this determines $C$ on its
vertical by the direction, and therefore determines the
$AP$ line. Thus on a connected part in the corner the line
is fixed, as in X3. If the connection stays in the corner
the order check excludes it. If it leaves, both folded
witness positions belong to a single nearly horizontal line
by the same time sweep as for the vertical assignment. The
function $J_{a+v}$ is strictly monotone in width on that line
at the witness, impossible. All the sweeps here use the
connected subpart up to the first inner face in the sense
of N §1, taking limits when necessary as in X3. We conclude
that in the limit with $j$ fixed the common direction for
$CD$ must be vertical.

### Y3. Passing to the actual departure

Use the attachment from the off-axis terminal witness
back to vertical alignment as in §4 of the broken vertical
test. Retain the stage $j$ pin time on that connected
attachment, including the terminal time. Let $j$ tend to
infinity. The terminal position converges to its prescribed
off-axis position on $f$, so that the projected pin motion
retains positive diameter. The stabilization and three
moving slots rule of N §2 still apply. In particular the
ordinary time interval of the pin between the terminal
time and a time on the axis lies entirely on the limiting
support. This follows either directly from the connected
projection of the retained times, or by taking the compact
limits of the projected stage intervals, using the W
approximation to $f$.

If $C,D$ are the aligned pair, $D$ moves horizontally.
Otherwise $A,P$ are the aligned pair with one vertical and one
horizontal motion from a common folded position. $C$ is fixed
in the interior of the vertical, and $D$ is on the conic
centered at the origin of the two aligned supports. This is
the exact configuration excluded by
the conic reversal test[†](#ref-conic-reversal).
Indeed the aligned pin time need not be the visit to $(0,a)$:
translate and reflect using the actual aligned positions.
The conic meets the axis only once in this small pin window,
as all pin heights stay on one side of the center height.
Thus on the pin time side into this motion there is a genuine
strict departure on $f$ on the prescribed branch. The horizontal
continuation and extra-ray conditions of that test follow
from the reflected passages with repeated ends as in its §1.

Consequently every sufficiently early off-axis terminal time
with $v\ne0$ has a horizontal interval on $f$ back to the
axis. We used one fixed pin neighborhood for each sign and
may now take their intersection. Each component of off-axis
times has constant ordinate: where $v\ne0$ it has the indicated
horizontal intervals back to the same first end of the component,
and continuity gives the assertion also when $v=0$ occurs.
There can be no completed such component in a short departure
window, since a return on a horizontal repeats a line interval.
Arbitrarily early off-axis times therefore force an initial
horizontal germ, contrary to assumption. This proves the claim.

## Appendix Z. The upper contact with one stationary anchor

Use (18) of [the steps](one-axis.md), including the
in-order subarcs between the witnesses and the common assignment
of matched reflected times. Our height convention is
$$
 D=(0,e),\qquad C\text{ on }[b_0,b],\qquad
 h=(b+e)/2,\qquad Y\le h,\qquad F=J_e,\quad G=J_b .
$$
The letter $D$ here denotes the stationary axial **visit**.
The reflected positions are $(\pm X,Y)$ with $X>0$ in the
open passage. We use $Z=(r,h)$ for a folded contact
at an interior time, so $r>0$, and
$L=|b-e|/2$. We assume the reductions of (18) up to the last
two local questions there. In particular $D$ has a departure
off the axis, no horizontal germ, and if it has a vertical
germ, the axial projection does not use its direction.
For the comparisons below $C$ has no upper overrun, $K$
contains a pure punctured upper ray from $(0,e)$, and the
full projection of $D$ reaches this ray at arbitrarily late
stages. Pass to such stages.

We prove the following assertions for the exterior links with
the finite tests specified below.

1. There cannot be arbitrarily short peaks of $F$ near an upper
   contact, with either order of $e,b$.
2. For $e<b$ and $F<0$ a strict minimum at $h$ is impossible.
   So is a minimum plateau starting at $h$, with monotone
   approaches, strict inequality outside it and the other end
   interior, as in the second question in the steps.

Height reversal gives the other row. The proof uses no rate of
approach of the axial marks to $e$.

### Z1. The extra requests

Keep the schedules, notation and generic exclusions of the steps.
Call the original requests primary. A supplementary request at a
stationary visit is for an **unused upper ray** at that visit,
with all the following conditions.

* The walk has no horizontal germ there and, in a sufficiently
  small time neighborhood, stays in the closed lower half-plane.
  A downward vertical germ would already give a primary request,
  so do not add a second request in that case.
* On the starting contours in a small visit window there are
  no approaches down another ray making a strictly acute angle
  with the requested ray. Here the approaches being excluded
  have positive radius tending to zero at that visit.

Use the station candidates in the steps, with height reversal also
allowed. These conditions refer to the coordinates for the particular
candidate. They can be imposed on the common starting subsequence.
Indeed the station positions are listed, the available rays at any
one position are finite by the sector restriction (among any four
in an open semicircle a middle direction violates it), and an unused
ray has at most one owner on the selected sequence. In particular this
rule does not require enumerating arbitrary preimages of a point.
Decide presence and limiting visits of all these rays first, as in U3.
Take the same subsequence for the starting cells.

These requests suffice. For arbitrarily short strict changes over
two exterior levels, the positive pin argument after (18), using
M §3 and V on $v>0$ for $D=(u,e+v)$, excludes every straight
ray at the station pointing obliquely upwards. Indeed genuine
interior intervals on such a ray would have to be vertical,
horizontal or of absolute slope in $u$ over $v$ at most $M|u|$,
impossible arbitrarily close to the vertex. It also excludes
off-axis positions of $f$ in $v>0$ near this visit. On a short
component of $u\ne0,\ v>0$ the same line assertion for $f$
follows from M §3. A slanted line cannot reach the axis, and
no straight component can join two boundary positions in the
small window, by the argument of the near-end test after (18).
An initial germ cannot enter this region either. On-axis positive
positions are unavailable on $f$ by the pure ray and U3.
This applies to strict minima and to arbitrarily short peaks,
including a succession of turns in smaller windows.

For the minimum plateau, the far-end test after (18) supplies
the half-plane restriction. For the second condition use X2–3
starting on the pure upper ray in the starting contour. At
each fixed stage there may be finitely many old joins in this
pin path. Just as in X6 these are allowed: at a slanted exact
direction each additional $D$ gate fixes $C$ on the vertical
and hence the line of the reflected pair, and the principal
argument and order check are unchanged. Use the given finite
stage in this slot, and the separate limiting pin test with
arbitrarily fine stages in the other slots. If both the
requested upward ray and an oblique upward ray are present
at this visit, take one positive-radius position of each in
the starting contour and the intervening passage. It lies
inside the fixed pin ball at sufficiently late stages by the
common owner and uniform approximation. This contradicts X2.
This check applies to a primary upper overrun there too.

There are still at most two active requests per visit. A supplementary
one excludes all other active primary requests there: the
opposite of a straight germ has strictly positive projection
on the requested ray and would violate the second condition.
If two supplementary directions occur they are at least a
right angle apart, and **there is no third ray in $K$**.
Otherwise the sector restriction gives a star on $f$. Its
two germs at the visit have negative dot products with
both requests since perpendicular germs are excluded. Thus
the germs have separation $\theta<90^\circ$, with both
requests in the opposite arc. The two intervening angles
from germs to requests exceed $90^\circ$, hence are each
at least $180^\circ-\theta$ by the sector restriction on
each triple. This leaves angle at most $\theta$ between
requests, impossible.

Use the ordinary radius range $(\delta,(1+1/j)\delta)$ on the
supplementary rays. Keep the smaller range in the steps only
for the primary requests at a visit with perpendicular germs.
Use the unequal-reach choice also against **unrequested**
reflected rays at the mate of each listed contact. There are
only finitely many for a finite list. This entails no change
to the choice: for one surviving cut the reach on any other
short unused ray at that visit is nondecreasing in its radius,
and for no cuts choose $\delta$ below all the positive reaches.
At a visit with two surviving cuts just compare with the
two caps themselves. Indeed when applying the ray argument
to a primary tip, its reflected ray, if present on the
other starting contour near the matched visit, is a primary
request by the matched germ on $f$ and U3. Thus the
argument for primary tips is unchanged. If both tips there
are primary, both would have to be diagonal. The two used
perpendicular germs and both their opposites then occur in
$K$, allowing no further ray by J §1. If both tips are
supplementary, no further ray is available either. This
justifies application to a supplementary tip even if its
reflected ray was not itself a request. When applying the
unequal-reach test one may list all the rays at each of the
finitely many protected positions in advance, including
any extra reflected directions needed for these comparisons.

### Z2. Which supplementary tips can occur at reflected contacts

We use the cut and ray arguments of the steps in all three
applications, including the older two-control tests and the
tests with neither overrun. Continue to put the row at the
**upper** extreme, reversing height if necessary.

First there are two simple improvements.

* When $F$ has arbitrarily short turns near the row, there
  is **no horizontal ray in $K$ at $(0,e)$**. Apply M §1
  on one of the turns with width range smaller than the
  length available on this ray. The end positions of the
  selected level interval have unequal widths and thus
  cannot both have height $h$. The output in $C$ is strictly
  below $b$, in the pure punctured vertical. M §2 works
  without change, with no need for a horizontal germ on
  the walk. One uses just a crossing of the selected level
  arbitrarily close to the first end, holding the second
  end fixed. In the two-control problem this argument applies
  also to $G$ at the opposite anchor. In (18) it applies
  to $G$ if $K$ contains a downward ray at $e$. An arbitrarily
  short turn means a strict change over two lower exterior
  levels of the function or its negative, not necessarily
  an isolated local extremum.
* If the $C$ projection uses a tooth at $b$, the argument
  about two open gaps of $Y=h$ in the short-turn proof
  following (18) still excludes opposite strict changes of
  $F$ on two gaps in a sufficiently small window. Indeed
  take the fixed-stage passage on the cross from the lower
  vertical to the tooth, trimmed below the gate distances.
  It exists by the same contiguous-passage argument as at
  (19). Add the vertical rise at its nonzero horizontal
  end and a horizontal return onto the axis above $b$,
  exactly as in the tooth proof before (17), reversing
  height. No small-pin root occurs on the added path:
  in the zero-pin limit both heights would be $h$, forcing
  zero horizontal displacement by perpendicularity. Nor
  is there a square-boundary root in removing the horizontal
  deviations, since **both ends of this square are off the
  row**. Thus the odd degree and the straight or bent
  description apply on all of $u\ne0$, including $v=0$,
  giving the same contradiction. This observation does not
  extend that added-path argument to a horizontal end of
  the square.

By Z1 and the cut observation, a surviving tip at a reflected
visit is on a diagonal through an axial end with the corresponding
tooth. The case of a tooth with varying foot tending to $e$ is
as in the second alternative after (18): on an interval of this
fixed straight ray the level determines the intercept, hence
the foot is $e$. In particular $r=L$. Use folded coordinates
$(r+\xi,h+\eta)$.

**No inward tips.** A primary tip necessarily points upward
because its opposite is a germ of $f$ with $\eta\le0$. A
supplementary tip pointing downward has direction $(s,-1)$,
$s=\pm1$, and requires
$$
                    s\xi\le\eta\le0
$$
on both time sides. Neither side can start by following
$s\xi=\eta$, the horizontal direction for that supplementary
request. Thus both $F$ and $G$ have turns arbitrarily close
to the contact. Indeed the two levels zero are the lines
$\xi=\eta$ and $\xi=-\eta$ locally, and the folded path
lies on the same side of each on both arms, with strict
inequalities arbitrarily close on each arm. The turns are
peaks for $s=1$ and valleys for $s=-1$.

This already contradicts the necessary tooth in the
two-control case and for an $F$ tooth in (18). For a $C$
tooth in (18) use the second improvement above. All variations
on the gaps must have the same orientation. The increasing-arm
argument after (18), applied to $sF$ on a short strict turn
containing our contact, now gives a horizontal germ to the
left if $s=1$ or right if $s=-1$. More explicitly, trim to
equal exterior levels and orient so that $sF$ does not
increase in the gaps. The first attainment of each rising
level is on the row. Two rises across the same open level
interval are impossible by nonrepetition, so the function
is unimodal. The arm up to the maximum is injective by
monotonicity and contains a horizontal interval ending at the
maximum, hence follows that interval. Even if there is a
plateau, its point on the row is unique by injectivity of
height on the level, namely the specified contact. Its initial
end is on the row and a plateau there would be a forbidden
horizontal germ relative to the request. The other arm must
leave the horizontal ray since it cannot repeat an interval.
But between that horizontal ray and $(s,-1)$ the angle is
$135^\circ$, and every off-row departure permitted by
$s\xi\le\eta\le0$ is within $45^\circ$ of the horizontal ray.
None is on the bisector. This contradicts the sector restriction.

**Two different outward directions.** If both upward diagonals
occur as tips at the two visits, possibly at the same one,
both must be primary. For if one is supplementary and the
other primary, the latter supplies a perpendicular germ on
the matched walk, forbidden for the former. If both are
supplementary then $\eta\le-|\xi|$. Again both functions have
arbitrarily short turns, since equality along either diagonal
on a germ is forbidden by the other request. In particular an
$F$ tooth is impossible. This leaves the two primary directions,
supplying both actual diagonal germs.

Consequently the arguments of the steps using (15) are
unchanged. If all tips point along a single diagonal they
use the same tooth and point outward with height excess
greater than $\delta/\sqrt2$, unless a primary uses two
perpendicular walking germs. In this exception both diagonal
germs are already present. It cannot occur at a strict
extremum of one of the quadratics. In the case of two
nontrivial traversals, if neither axial slot overruns,
the designated lower reflected visit rules out the
single-diagonal alternative. The same is true in the
corresponding case of (18), even without a surviving
vertical at the stationary visit. There are no changes
to the smaller scale for an opposite horizontal tooth:
that scale is used where a horizontal and a vertical germ
are already on the walk. The other common-radius estimates
of the steps concern primary requests, still with the same
upper bounds. At the contact of a two-control strict
extremum (15) again makes the designated lower visit
inactive, which is the condition used in the T2 argument.
At a two-control minimum plateau, apply the surviving-cut
argument of the steps once the tooth at the opposite end
has been excluded. Before either overrun the designated
lower slot there is at or below $h$ without any error,
since the single remaining tooth cannot have both signs.
Thus any outward tip in this slot is impossible at either
scale.

### Z3. The short peaks

The scalar used at an upper overrun gate is $J_{e+\rho}$,
$0<\rho\le(1+1/j)\delta$. Up to its additive constant it
is $F+2\rho Y$. All comparisons in T2 remain valid for
either sign of $Y-e$ by reversing height. Choose the generic
radii with the singleton-level exclusions of the steps.
Use the same connected-root indicators, applied to the
**exterior** roots after making the tests. In a protected
window with no face jump a connected part at an exact
overrun gate still has the approximation required in T2.
We discuss recognition of jumps in Z6.

**The local mode.** We give a common detail of the T2
argument used here and in Z4. Work on an inactive slot
$P$ with $Y_P\le h$ on its entire starting window.
As in the strict test of the steps take a continuum from
the incoming bracket end to the other end or to first
exit from the small position ball, confined to the
bracket and ball, with any exit over $\pi=t$. Assume
there is no new gate in the other reflected window at
height at most $h$. At an exact mark, writing $p=h-Y_P$,
we have
$$
  e-2p\le D_y\le e+(1+1/j)\delta,\qquad
  b-2p-(1+1/j)\delta\le C_y\le b .
$$
The ball radii exclude all old gates. At the axial
positions we need only exclude other **vertical** gates
in the local visits. A downward primary at $D$ would
need $f$ to use the upward ray. A supplementary downward
cut together with the upper one could occur only if $f$
were locally horizontal. At $C$ the inward vertical is
already used by $f$. Thus every such mark uses the new
upper gate at $D$. This mode is open and closed since
$C_y=2Y_P-e-\rho<b$ is in the pure punctured vertical,
and none of $A,P,C$ is eligible for a gate.

There must be such a mark. Otherwise the continuum lies
on one attached assignment, as in the argument for (7)
in the steps. Indeed it lies off the exact marks in one
original member, on one assignment of G §6. Its reflected
projection is locally a graph in height near $Z$ by (7).
It contains the incoming walk up to $Z$, by fact 4.
It cannot contain the outgoing interval too since both
are at or below $h$, forcing repetition on this graph.
In the exit case the sufficiently late descendants of
the exiting record lie on this graph by fact 4, approach
$Z$ from heights at most $h$ and are gates by facts 1–2.
They cannot equal $Z$, and any other such point sufficiently
nearby lies on the incoming interval and has its own
earlier last time by fact 3. This is impossible as well.

Suppose first the $C$ tooth is available on the projection
at arbitrarily late stages. As in Z2 the opposite changes on
two gaps are impossible. Trim one sufficiently short peak to
equal end levels. The unimodal argument then gives monotonicity
on either side of the full maximum interval. A nontrivial
maximum interval was excluded by the two plateau tests after
(18). The point maximum is strict, reached at $Y=h$.

By M §2 as used in Z2 no $D$ tooth is available. All tips
at the reflected visits must point upward on a diagonal
through $b$, and the designated lower visit in (15) is
inactive. Use this visit, called $P$, for the strict-extremum
proof in the steps. The argument giving $Y\le h$ on its
**entire starting window** is unchanged: every cut there is
exact or on the $C$ tooth. The upper bound is first
$h+O(\delta)$ by (15) and the upper reach of $D$, then
$h$ by the margin chosen before $\delta$. This argument uses
only a bound on the full axial projection above $e$.
Any new gate in the other reflected slot is strictly
above the row. The local mode and T2 apply.

For $e>b$ use exactly (14) with $Q=F$, height reversed.
Indeed on $Y\le h$ we have $G-F=2(b-e)(Y-h)\ge0$, and
a continuum in $F\ge F(Z)$ from $Z$ to a fixed positive
distance must vary in $G$. The off-mark levels of $G$ are
countable. This is precisely the reserve condition there.
For $e<b$ no downward axial interval in $K$ at $e$ is
possible, by M §2 on $G$: we have $G\le F$ and $G(Z)=F(Z)$
on this window and hence a strict peak of $G$. Thus every
$D$ on a $C$-tooth bridge has ordinate at least $e$,
since the full comb projection reaches above $e$.
In this case reserve **one** offending position in the
earlier window with
$$
                       Y\le h,\qquad F>F(Z)                  \tag{Z1}
$$
if any. It has no mate in the finer resolution on the
opposite comparison interval. Exact reflection is impossible
by the strict $F$ margin. On a $C$ tooth, a position with
$Y<h$ requires the mate at $Y'\ge2h-Y>h$, and one with
$Y=h$ requires the mate on $G=F>F(Z)$. Both are missed by
the finer resolution. The strict margins are for the
particular reserved point before choosing the later stage.
For this bridge use the same localization as for a mark:
the aligned end near the cut converges to the matched pair
of visits. A passage in the other slot from that end would
have to stay on the limiting level $G=G(Z)$, so cannot
leave the comparison interval since $G<G(Z)$ strictly
away from the contact there.

This is sufficient in the exit case of T2. The later gate
point over the extremal time given by that argument has
$J_{e+\rho}>J_{e+\rho}(Z)$, so it satisfies (Z1) because
$Y\le h$. It is represented on the earlier window by exact
reflection in this mode, contrary to the reservation. The
case of crossing both faces is excluded by the same strict
test as in the steps.

**No tooth, including repeated maxima.** Suppose now that
neither tooth is available. We give details since the
maximum need not be isolated, even in the contact row.
Take a sufficiently short peak over two lower end values.
Choose a maximum $Z$ reached on the row at a time $t$
with lower values arbitrarily close on one side, called
the incoming side. Such a choice exists by monotonicity
between contacts. Indeed a maximum off the row extends
on its gap to a row contact, and a constant interval
containing a contact has that contact at an end by
injectivity of height on a branch. Denote the maximum
value by $F_0$.

For the schedules take rational brackets containing the
peak with both end values strictly lower and list one
such $t$ for each, with its matched germ and folded
position. Include small fixed closed intervals about the
two visits with $F\le F_0$, choosing from countably
many possibilities. They may be disjoint and avoid a
fixed base time chosen outside the countable visit list.
Neither visit is an old gate: a free horizontal interval
would give strict variation through the maximum. Neither
can be active by the ray comparison, since no tooth is
available.

Order the inactive cells by circular order cut at the
base time. Take the active cells afterwards, as in the
steps. Refine the finite cells enough that for each such
pair **all** cells meeting a small fixed comparison
interval about the later visit follow the earlier
visit's cell. It suffices to take the comparison inside
its fixed larger interval and the cells short compared
with the separations in this finite list. Stages for
ordinary cells without a listed visit use their same
place in the order. In the shrinking protected window
of the earlier visit reserve a single starting position
with $F>F_0$ if any. Take all the later stages over
the opposite comparison so fine that its reflection
is missed. This uses just $F\le F_0$ on that comparison,
without uniqueness of the maximum.

No such reserved position can exist. Any sequence of
these cuts tends to the protected visit since its
window shrinks. Thus at all sufficiently late stages
the cut is exact by absence of both teeth. Its opposite
time tends to the matched visit by the monotone
correspondence, independently of any other visits at
the same physical point. This contradicts the later
resolution. The global order of the inactive cells
allows these requirements for all pairs on the finite
list simultaneously.

Take the slot in the earlier cell for the T2 bracket.
Every cut in its shrinking window is exact, so again
$Y\le h$ there by the pre-radius margin. Pick endpoints
$s_-<t<s_+$ as in the steps, with $F(s_-)<F_0$ and
$f(s_+)\ne Z$ in folded coordinates. The comparison
$J_{e+\rho}(Z)>J_{e+\rho}(s_\pm)$ holds for all sufficiently
small positive $\rho$, even if $F(s_+)=F_0$, by the
strict drop in height in that case. The descendant margin
over $t$ need only be chosen against $s_-$, which has
the strict $F$ difference. Use the same confined
continuum from the incoming end to the right end or to a
first exit over $\pi=t$. It contains $Z$ by fact 4.
The exact mark there must have $D$ at a new upper gate,
since the other three positions are ungated, $C\le b$
in height, and every axial overrun is smaller than the
old gate distances. Equivalently if the continuum had
no such mode, the cut through the contact would require
an attached bridge using one of the absent teeth.
T2 applies as before. If both faces are reached, the
strict comparison at both ends contradicts injectivity
of $J_{e+\rho}$ on the projection and nonrepetition on $f$.
At an exit the later gate position has value strictly
above the incoming end and is not on that incoming arc
by fact 3. It therefore has value above $J_{e+\rho}(Z)$
and $F>F_0$, impossible by the reservation. This finishes
the short-peak test.

### Z4. The valley and one true graph

Now $e<b$ and $F<0$. The strict minimum is the strict
test of the steps with $Q=-F$, reversing height.
Specifically, M §2 excludes the $D$ tooth, and $r<L$
forbids the diagonal tips. The designated lower slot for
the $C$ tooth satisfies $Y\le h$ over the starting
window. The inequalities for (14) are
$$
            -G+F\ge0,\qquad -J_{e+\rho}+J_{e+\rho}(Z)
                   =-F+F(Z)+2\rho(h-Y).
$$
The first is strict off the row. Reserve the varying-$G$
continuum in $F\le F(Z)$, use the countable level exclusion
and the strict comparison at both ends for small $\rho$.
The T2 proof applies without another control on $f$.

Consider the minimum plateau. Orient from the incoming
side toward the plateau and write $F_0=F(t)$ at its first
time $t$, $Y(t)=h$. Locally $F$ is nonincreasing, strictly
above $F_0$ to the left, equal to it on the right. The
folded walk on a small closed interval about $t$ is an
injective arc $\Gamma$. Indeed any repetition would require
a level interval and hence repetition on one conic branch.
There are no diagonal tips since $r<L$. The $C$ tooth
is impossible by (19). A $D$ tooth in the projection can
occur only at $e$, by purity on the upper ray and C Theorem 5
on any extension below $e$. Both signs cannot occur in $K$:
together with the upper ray this would force the coordinate
cross by J §1 and hence a horizontal germ on $f$, impossible.

Designate the lower slot on that tooth as $P$ or take
either slot if there is no such tooth. The lower slot
has $Y\le h$ on the bridges, since $C$ does not overrun.
This follows also from (15) with the two axial roles
interchanged. On exact marks use $Y\le h+O(\delta)$.
Consequently **every starting position** in the shrinking
$P$ window has $Y\le h$, by the cut observation and
choosing $\delta$ after the window.

Use the following weaker reserve in place of the full
off-graph reserve before (17). The pairs of visits are
listed from their plateau intervals exactly as there,
and both are inactive. If the earlier window has a
compact continuum off $\Gamma$ on which $F$ varies,
reserve one. Its distance to $\Gamma$ is positive.
Resolve the later window and comparison interval so
finely that its reflection misses this continuum.
Such a continuum therefore cannot occur: the only
off-mark possibility is a $D$-tooth bridge, on one of
countably many $F$ levels, while at every exact cut
the opposite slot is in the matched comparison interval.
The latter assertion uses the same uniform localization
at a shrinking window as in the steps. Choose a smaller
position radius about $Z$ so every exact mate in this
comparison lies in its protected window. This uses
injectivity of $\Gamma$ and the initial stages chosen
after the cells. We only use the reserve on the earlier
window. There is no assertion here excluding all
constant-level excursions from both copies of $\Gamma$.

Take a $P$ bracket and a small position ball as in the
strict test. The end $s_-$ is on the incoming part with
$F(s_-)>F_0$ and the end $s_+$ on the plateau with
$Y(s_+)<h$. Choose both ends with only their walk
positions. Except at $\pi=t$ every starting position
in the bracket is in the inner quarter of the ball.
Use the same choice of later fixed stage $k$ and gate
distance as in that test, comparing the descendant
positions over $t$ with the **incoming** end only.
Take the gate radii afterwards. Thus for
$H=J_{e+\rho}$ we have
$$
                        H(s_-)>H(Z)>H(s_+)
$$
at every possible gate radius. All the preceding
reservations and brackets can be imposed with the
simultaneous finite schedules.

First suppose that an original member of an exterior
chain spans this bracket, with no face jump in it.
Use a continuum from the left face to the right or
to first exit from the small position ball, with
slot position projection $E$ in folded coordinates.
Any exit is over $\pi=t$, and fact 4 puts the incoming
arc including $Z$ in $E$.

By the local mode argument in Z3 this continuum has
exact direction at a single upper $D$ gate. This is
where the choice of the lower slot matters. On an
$F$ bridge even a tiny excursion of the upper slot
above $h$ would not be excluded by the known bounds.

Apply T2 and its generic singleton conclusion. We
record the exit check in detail. A descendant gate
position over $t$ furnished by a first exit has
$H$ value below $H(s_-)$ and cannot be on the incoming
walk by fact 3. It therefore has $H<H(Z)$. The arc
in $E$ from $Z$ to that point lies also on the earlier
window, by exact reflection. It has $Y\le h$. On
this arc every point of $\Gamma$ other than $Z$ is
on the outgoing plateau, provided the comparison
patch is taken inside the monotone incoming $H$
interval just obtained, or the position radius excludes
the rest of that patch. The following order of choices
avoids needing that extra proviso. At the fixed
starting stage take the bracket first as above,
then make $\delta$ so small that
$H>H(Z)$ on the entire compact incoming part of
$\Gamma$ up to $s_-$. There $F>F_0$ with a fixed
margin. On the remaining incoming interval the
strict comparison follows from T2, since that
interval lies in $E$. Thus every point in the
intersection under discussion has $F=F_0$.

Every component of the part of this arc off $\Gamma$
has constant $F$, by the reserve and compact subarcs.
Taking the preceding contact with $\Gamma$ shows
that this constant is also $F_0$. But near $Z$ every
point of $F=F_0$ with $Y\le h$ is already on the outgoing
plateau. Choose the initial position radius inside this
one-sided range. The descendant gate would thus lie on
the walk with a different last time. This contradiction
excludes exit.

It follows that $H$ is injective on $E$ containing
both walk intervals. The full starting $P$ passage
between the two bracket endpoints has limiting positions
contained in $E$. Indeed any contiguous stage passage
representing the spanning continuum must contain that
intervening contour interval in the indicated order.
Use the component indicators with position and order
restrictions or approximate by connected sets of actual
roots, with the bracket endpoints carrying unique
positions. In particular all positions over $\pi=t$
are $Z$. Otherwise their later descendant gates in
$E$ would approach $Z$, and hence be on the inner walk
arc in $E$ by strict interiority in the coordinate $H$.
Fact 3 excludes this. By compactness, a sufficiently
small $P$ bracket now has all limiting positions on
$\Gamma$, has genuine paths and has opposite strict
$H-H(Z)$ signs at the ends. Again choose endpoints
with only the walk positions. On a neighborhood of
$Z$ along $\Gamma$ the scalar $H$ is injective and
decreases through the contact.

These are conditions on the starting contour and
the gate radius which can be checked before taking
the obstruction on the exterior roots. We have
proved they must hold if a chain spans the candidate
without a jump. In the next step we impose the test
when these conditions hold, without requiring an
analogous true graph condition on the whole opposite
window.

### Z5. Selecting the opposite passages

Use the same order of choices as for (17), reversing height
to the convention of X. Thus $a=e,\ d=b$ in X, and its
gate ordinate is our $e+\rho$. Use the indicated gate for
$D$ and the $C$ box and genuine passages of X4. They are
available here. A genuine vertical crossing at $b$ would be
the prohibited crossing after (19). The upper ray at $e$
has no reach beyond its gate. Any other cut at that same
visit before leaving the fixed ball either is on the
horizontal, or has strictly negative $v$ and we may
stop at a less negative common level before it. Indeed
the other upper direction was excluded in Z1. If the
overrun is primary the same exclusion of another upper
direction applies by X2–3. Other centers, visits and old
gates are separated as in the steps. A horizontal interval
in $K$ may be present but has no germ at this visit. It is
missed except for a shrinking initial reach on the starting
window by U3 or uniform approximation on a small window
where the pure punctured ray is not visited. In the latter
case keep the window ends away from the ray. Hence use
X6 on the retained sides when necessary, taking the
auxiliary joins inside all previous horizontal gate distances.
These auxiliary cuts can erase a horizontal join at this
same visit; they change only the end motion in the degree
test.

Fix a closed $P$ bracket as obtained at the end of Z4
and use the scalar
$$
                       \psi=H(P)-H(Z) .
$$
Use all actual parameters of this bracket. Its two last
time ends have unique positions on strictly opposite
sides in $\psi$. Choose the bracket and the local
$\Gamma$ arc so small that X4 applies. For the $A$ slot
choose an outer position ball of radius $R_A$ about the
reflected contact, **smaller than the distances of the
two folded $P$ ends to $Z$**. Take also a much smaller
inner ball. Use a protected time window for $A$ whose
time ends have positions outside the closed outer ball,
and outside which, in the fixed comparison interval, no
starting record can have position in that ball. This
is possible by the earlier starting schedule and
injectivity on the comparison patch. The outer ball
in the window is free of gates. Use as $A$ passages the
closures of components in the outer ball that meet the
inner one and whose entire folded images stay within a
small fixed tolerance $\kappa>0$ of the local graph
$\Gamma$. This selection is made on the **actual**
circuits. One may use polygons and regular radii,
as in the steps. There is no bound needed on their
finite number.

For sufficiently small $\kappa$ the degree in each
product is zero. Here are details of the tolerance
assertion. First make the X4–6 choices for exact
limiting positions on the compact graph, allowing all
possible $A$ ends on the outer sphere. These ends are
separated from $Z$, so the incoming and outgoing
compact margins are uniform. Take the local graph arc
and outer radius with the small height conditions of
X4 and the pure initial output condition. The prefix
width and any auxiliary horizontal joins are then
chosen as in X4 or X6, followed by the negative level,
the $C$ box and, in X6, its small scalar shift. At the
initial gate an exact root has $A$ folded to $P$,
whatever the tolerance, by purity of the $C$ output.
For every other limiting boundary and terminal
exclusion in X4–6 that uses the graph, the conditions
at the fixed choices are compact and disjoint from
the zero set. This includes the finitely many auxiliary
join positions after the scalar shift in X6. Thus they
hold for sufficiently small $\kappa$ as well, by
taking limits toward the graph. Boundary points where
all four vertices are genuine are instead excluded on
the actual contours for every tolerance. This proves
the assertion, uniformly over the selected passages.

Choose $\nu>0$ for the faces as in the steps. The
initial gate forces exact reflection on all limiting
roots in the product, so each value $\psi=\pm\nu$
on these faces specifies a single plane tuple as
before. Choose $\nu$ small enough that the entire
level strip on the local graph lies strictly in the
inner ball, and the faces are separated from both
bracket ends. Use the ordinary exterior-root rule.
For precision include in the fixed-stage records
the connected-root indicators for these **exterior
roots**, with position and order data, also in
closed neighborhoods. These give approximation by
connected sets of actual exterior roots in each
original member in the same way as before. One may
keep in addition the product indicators on the
slightly larger slab as in the steps.

We verify that the test suffices even though the
$A$ slot may have other excursions. Suppose a chain
spans the $P$ bracket. Insert formal intervals at
jumps as in the steps. The relevant jumps are from
this test, as explained in Z6. A traversal from one
end to the other confined to the bracket is in the
exact $D$ gate mode throughout. With a jump this
follows from clopenness since the jump itself has
this mode. Without one use Z4, or cut through $Z$
directly since the $P$ projection includes the
contact.

Consequently throughout this crossing the folded
$A$ position equals the $P$ position on $\Gamma$.
Between the two bracket ends, of opposite signs,
there must be a connected part in **one original
member** going between opposite signs. Its two
end records are either at the bracket ends or on
the corresponding faces. In detail, one can take
an irredundant chain of the original members with
jumps between them. Trim to the last and first
parts spanning the bracket, using N §1 to pass
between any two closed end sets. Each jump has
constant scalar $+\nu$ or $-\nu$. Alternatively
apply the component theorem inside the crossing to
separate the two sign sets of bracket ends and jump
ends: if no such connected part exists, assign one
common sign at each jump and extend over clopen
pieces of the finitely many original sets, a
contradiction. When a formal interval is used in
the crossing its endpoints are inside the bracket
by the face localization, and it can be included
in full. Use the records of these endpoints **on**
the selected products.

Approximate the resulting connected part by connected
actual exterior families, retaining the face
incidences, in particular membership in the selected
products near a face. To spell out this use of the
records, take a small closed neighborhood in position
and the protected order coordinates, with the indicated
part in its interior. Require a component of actual
exterior roots there meeting two small endpoint targets.
For a face target require also the product indicator,
which can be kept on a slightly larger slab, equal to
one. If no component meets both, a clopen partition
separates the two closed targets in the actual exterior
roots there. The weighted indicators of these partitions
would disconnect the part in the limit. Shrink the
neighborhoods and targets. Only finitely many coordinates
are needed at each accuracy.

Their $A$ parameters fill
intervals in the specified time window. All their
folded positions approach $\Gamma$. Every part
where $\psi$ is sufficiently near zero has $A$
strictly inside the inner ball, $P$ inside the
bracket and $C$ in a selected $C$ passage, with $D$
on its gate. The last two facts follow from the
pure output and the choice of the $C$ passages and
gate neighborhoods exactly as at (17). A zero
therefore has to avoid **all** selected $A$ passages.

This is impossible. To see it, order along the
actual $A$ interval from a representative at one
end sign to a representative at the other. Each
is either outside the outer ball or in a selected
$A$ passage at the corresponding face. At late
indices the scalar evaluated at the folded $A$
positions has opposite strict signs there and
differs uniformly from $\psi$ on the family by
$o(1)$. At a parameter where that scalar vanishes,
the position is in the inner ball. Its component
in the outer ball is either bounded on both sides
within this interval or contains one of those
representatives in a selected passage. In the first
case the whole component stays within $\kappa$ of
the graph, so is selected too. At this parameter
an actual root in the connected family therefore
lies in a selected product with $|\psi|<\nu$.
This contradicts use of exterior roots.

### Z6. Compatibility of the new tests

All timings for the tests are finite-list choices,
increasing to countable lists as in the steps.
The overrun heights available at a specified gate
are actual retained reaches. A tuple in the local
mode uses the one gate on the corresponding ray.
In particular a test requiring such a gate is made
only when it survives. The slots at $C$ and $D$
are localized by the comb and the matched orders
as in the steps, with the following clarification
for $D$. A fixed visit which is the owner of an
unused positive ray is unique by U3. Every final
gate on that ray tending to the center therefore
uses this visit. If the vertical interval in the
full projection reaches positive positions near
the stationary slot, their limiting visit is that
same one by the time projection on the comb in
O §1. There is no need for a lower bound on the
length retained there. The checks at $C$ use its
actual vertical traversal and the absence of a
tooth in the valley case, as for (17).

A jump in a protected reflected window has the
given common line, and can only involve the
specified visit. The anchor identification argument
after (17) still applies. On either side of this
visit there is at most one anchor giving a plateau,
by subtracting the quadratics on a nonhorizontal
germ. The row then determines the other anchor.
The two limiting axial positions of such a jump
have to be the specified ends by the height sum.
Only the lower anchor can supply the test at an
upper contact. For $e>b$ this would force an upper
overrun of the $C$ projection at the jump itself,
excluded here. Thus the only relevant candidate in
(18) has $e<b$ and tests $F$. In the two-control
strict test on the *opposite* scalar, the overrun
of the lower anchor likewise supplies its crossing
and monotonicity by the earlier proposition, so a
new test cannot invalidate that exclusion.
The reflected visits are specified
by the germs, the vertical traversal at the other
end by its used ray, and the overrun visit by the
owner just discussed. Thus it is the very same
test. In particular there is none at a strict
extremum of $F$, nor in a proof with neither
overrun. For the short-peak argument at a
possibly non-strict maximum in Z3 there can be
none either. The anchor of a possible test would
have to be $e<b$ and its $F$ would have strictly
higher values on one side of the contact, contrary
to the local maximum.

For each orbit use one choice of the bracket,
lower slot and products. It is immaterial if the
stationary and two-traversal descriptions give the
same test at such data: the plateau test uses only
the one lower anchor, its retained gate and the
opposite true interval. If there is no horizontal
tooth at the overrun the stronger two-graph conditions
of the steps can be used, or just Z4–5. With a
horizontal tooth use the lower slot in Z4–5.
The earlier tests and these choices retain the same
face-separation, finite-order and diameter checks
as after (17). If no test was made for the indicated
valley, there is no jump in its window, and Z4
shows the test conditions were available, a
contradiction. If a test was made, Z5 rules out
the crossing. This proves the two assertions.

## Appendix AA. Signs at a split rectangular hyperbola

Use C, N and G as in the [steps](one-axis.md).
Here O means [the one-axis argument](attachments.md).
This appendix concerns a center $m$ with the following data from O §§20–22:

* In coordinates before translating $m$ to zero, write
  $T(x)=(x,L(x))$, $L(x)=\sqrt{r^2+x^2}$, $m=(t,s)=T(t)$,
  $t>0$. There are **two punctured sides** of $T$ at $m$.
  The smaller-width side belongs to an interval on the walk
  and has genuine conic passages about every punctured point
  by O §§20–22. On the larger-width side we require either
  such genuine passages or a traversal on $f$ up to $m$.
  Thus the larger-width side need only be a walk traversal in
  the case of a positive continuation on $f$.
* For the uniqueness of the conic we use the full incoming
  arc $T([-t,t])$, its horizontal tooth $[0,2t]\times\{0\}$
  and the counterpart data of the competing cap. Each interior
  tooth position and the conic vertex have genuine crossings,
  as in O §§20,29. For the competing cap it suffices that the
  continuation on the other side of its collision supply
  intervals in $K$ arbitrarily close to it, as in O §20.

Here is the sign conclusion. On a nontotal state call the
noncollapsed opposite pair the long pair. The **canonical**
sign is positive for $AP$ long, negative for $BC$ long. One
can prescribe canonical signs on **any compact family of
nontotal states** at $m$, together with the usual full-gap
signs, with a possible exception described below. The signs
are continuous, alternating under cyclic shift and constant
on same-center comparisons in the steps. In particular a
uniform negative of the canonical choice can equally well
be prescribed on that compact family. We do not assert
arbitrary independent signs on connected or linked states.

The only possible exception has the walk locally on the four
germs of $T$ and its point reflection through $m$, with no
other germs. There is then **no pair of nontrivial walk
passages leaving $m$ matched by a line reflection through
$m$**. This center cannot be an ordinary target. A single
comparison there can be reversed, since we can change the
sign on the entire non-full fiber. The proof also gives a
simpler independent flip rule even without the conic,
in AA8.

### AA1. The conic and its two possible competitors

Use orthonormal tangent coordinates centered at $m$, with
the interior above the graph
$$
   y=F(x)=a x^2+b x^3+c x^4+e x^5+O(x^6),\qquad a>0.
$$
The letter $f$ continues to denote the walk. We have
$b\ne0$ since $m$ is not a vertex. The rectangular equation
is $y=a(x^2-y^2)+(b/a)xy$, so
$$
                c=b^2/a-a^3,\qquad e=b^3/a^2-3a^2 b.
$$
For a point $X$ on the interior side near zero take the
three contacts $Y,P,B$ of C, Appendix T3, with $X+B=Y+P$.
These are analytic functions of $X$ off the graph, by the
nonsingular derivative there. The middle contact $B$ has
$$
                 D(B)=D(X),\qquad D(z)=z_1 z_2,                 \tag{AA1}
$$
using the **original** coordinates in $D$. Indeed $P-Y$ is
perpendicular both to $X-B$ and to the gradient of
$z_1^2-z_2^2$ at $(X+B)/2$. In tangent coordinates
$D=D(m)$ is the other rectangular hyperbola, denoted by $N$.
It has tangent the normal of $T$ at $m$ and equation
$$
               x+2axy-(b/(2a))(x^2-y^2)=0 .
$$
The levels of $D$ are regular here and are transverse to $T$.

If one outer contact is $m$, the tested point is on
an analytic graph $L_*$ through $m$, with one half for
each choice of that contact. Indeed write the point as
$(u,F(v+u)-F(v))$, with
$$
       u^2+(F(v+u)-F(v))^2=v^2+F(v)^2,\qquad v\sim u .
$$
Dividing by $u^2$ gives an analytic solution for $v/u$.
Expansion gives $v=u+4a^2u^3+20ab u^4+O(u^5)$.
The graph coefficients of orders two through five are
$$
       3a,\quad 7b,\quad 15b^2/a-7a^3,\quad
                         31b^3/a^2-17a^2 b .
$$
This graph cannot be rectangular. The fourth-order identity
would require $b^2=15a^4$ and the fifth-order identity
$b^2=(1548/64)a^4$.

Suppose another rectangular hyperbola $T'$ giving a cap
at $m$ enters the strict interior of $T$ arbitrarily near $m$.
Use the analytic contact functions on a sufficiently short
open half of $T'$ on this side. They cannot all be nonconstant.
Otherwise choose an interval of $T'$ in $K$ there and avoid
their critical points. C, Appendix T1, applies: the derivative
in the three other parameters is invertible by T3, and along
the solution all four derivatives are nonzero. Thus a contact
is fixed and must be $m$ by the limit. This gives $N$ by
(AA1) or the impossible graph $L_*$. The reasoning uses only
arcs in $K$, including if $T'$ is available on the needed
side on just a sequence of intervals.

### AA2. Uniqueness of the conic

First $N$ is impossible as a second cap. For any cap
$t/s\le 1/\sqrt3$. Otherwise at a width $x<t$ with
$x/L(x)$ just above $1/\sqrt3$, shift the chord between
$T(-x),T(x)$ onto the horizontal tooth by
$(\sqrt{4x^2-L(x)^2},-L(x))$. Both outputs are interior,
and with one conic point fixed the height and common shift
have nonzero derivatives in their respective equations.
One may choose the other conic position in a genuine
crossing. The resulting positive degree is impossible.

Normalize $s=1$. For $N$, with vertex on the diagonal, the
corresponding ratio is $(1-t)/(1+t)$. So
$2-\sqrt3\le t\le1/\sqrt3$. Write
$$
     R=\sqrt{1-t^2},\qquad h=\sqrt t,\qquad
                          v=R-h,\quad u=2h-R .
$$
Here $0<v<1-t$ and $0<u<2t$. For the latter upper bound
use $2h-2t\le1/2<R$. Now
$$
            (u,0),\quad(-v,v),\quad(0,R),\quad(h,h)
$$
are a square, on the two teeth and at the two vertices.
Pin the last and vary the third on $T(x)$ near $x=0$.
Midpoint gives $v=L(x)-h$, $u=h-v-x$. The remaining
squared-length difference is $2xL(x)$, transverse.
All three varying slots are genuine, a contradiction.

It remains to check a tangent competitor
$y=G(x)=d x^2+g x^3+O(x^4)$ exterior to $T$. If $d=a$,
the cubics agree or the supports cross, so in this case
the conics already agree. For $-a<d<a$ take
$$
   X=(x,G(x)),\quad Y=(u,G(u)),\quad
     P=(x-w,F(x-w)),\quad A=(u-w,F(u-w)).
$$
Use the solution of $|X-P|=|X-Y|$ with
$w=x-u+O(x^3)$ near the ratios below. After horizontal
midpoint, the other equation for $X+A=Y+P$ is
$$
        F(x-w)-F(u-w)-G(x)+G(u)=0 .
$$
Its leading term is
$(a-d)(x^2-u^2)-2a(x-u)^2$. There is a simple root at
$u/x=\rho=(a+d)/(3a-d)$, with $0<\rho<1$.
Indeed divide the two equations by $x^2$ in the
coordinates $w/x,u/x$, obtaining analytic solutions.
The area is positive: $X,A$ differ in abscissa and
$Y,P$ are on different graphs away from zero.
All four parameters vary, even at $\rho=1/2$ since
$A\equiv m$ would place $P$ on the outer fixed leaf
for $G$, just ruled out. Use the incoming side of $G$
and T1. If $d<-a$, interchange graphs and reverse the
normal. Now $0<\rho<1/3$. The two parameters on the
competing conic have leading terms $\rho x,(2\rho-1)x$.
One lies on its full incoming side. Vary the scale so
the other lies inside one of the available intervals on
its other side. Again use T1.

If $d=-a$ the root has $\rho=0$. At $u=0$ one has $w=x$
exactly and the residual is $(b-g)x^3+O(x^4)$. For $g\ne b$
we obtain
$$
          u\sim(g-b)x^2/(4a),\qquad x-w\sim u.
$$
The same argument works, choosing $x$ on the full side
and adjusting $u$ into an available interval if needed.
For $g=b$ the competitor is exactly $-T$ (point reflection
about $m$). Its tooth goes from $(2t,2s)$ to $(0,2s)$
in original coordinates. Pin $2m-T(x)$ for $0<x<t$
and use $T(x)$ and the two tooth positions
$$
      (p,0),\qquad (2t-p,2s),\qquad
                    p=t+\frac{s(x+t)}{L(x)+s}\in(t,2t).
$$
The ordinate of the midpoint fixes the varying conic
parameter transversely. Abscissa and perpendicularity
then determine the other two parameters transversely.
Again this is impossible. This proves uniqueness of
the incoming conic, including its origin and frame.

### AA3. Interior contacts when a conic side uses W

On the interior side and away from $N,L_*$, the function
$D$ is locally constant on any passage of $f$ sufficiently
near zero. Indeed all three contacts of T3 are then
punctured. At any one pin use a small product box about
its contacts, with odd degree and positive lengths by
T3. Use genuine passages or W on the three slots and W
for the pin. If a punctured side is supplied by genuine
passages, use the contact window inside just one of them,
after shortening. At every nearby pin the limiting root
in these windows is unique.

Suppose $D$ varies on a short pin interval. By N §§1–2
take a connected second limit spanning it with the four
slots. In any single principal assignment limit $B$ cannot
move. Otherwise the motion on $T$ and N §2 fix the support
of $B$, placing the opposite $X$ on $T$ too. This applies
also on compact connected parts off the limiting marks of
a network and on limiting bridges, using the assignment
of G §6. Consequently the limiting marks of one fixed
direction must supply an interval of $D$ values. Here and
below we use the bridge principle of N §1: on bridges the
scalar in question is constant, so a missed intermediate
value on the marks would separate the whole family. A
component away from the marks attaches with this same
value. If all limiting off-mark pieces have constant
plane tuple, all limiting tuples are marks in this
argument, up to constant pieces. A mirror-only length
family already has a fixed direction.

This interval of $D$ values is impossible. Write
$X=B+\lambda e$ for the fixed direction $e$ at the
marks, in original coordinates. The direction is close
to the normal at $m$, so $e_1e_2\ne0$. By (AA1)
$$
        \lambda=-(B_1 e_2+B_2 e_1)/(e_1 e_2).
$$
Thus the marks provide an analytic family over a
nontrivial interval of $B$ on $T$. Its other two conic
contacts vary: if one were fixed they would both be fixed
by their chord direction, putting $B$ on a line by the
fixed midpoint. The pin varies by (AA1). T1 at an ordinary
parameter of this family is the desired contradiction.

Use coordinates $(\xi,y)$ where $\xi$ is the shifted and
rescaled $D$ having differential $\mathrm dx$ at $m$,
and $y$ is the tangent-frame ordinate. Write $T,L_*$
as graphs in $\xi$; the second lies strictly above the
first off zero. Above $L_*$ the walk follows one fixed
$\xi$ level on each connected interval. Indeed it is
locally constant where $\xi\ne0$, which suffices by
continuity. Such a portion with both ends on $L_*$
is impossible, since returning along this level repeats
an arc. In particular near zero on $f$ the only positions
above $L_*$ are on $N$. For precision, in a small open
coordinate box all components of the times above $L_*$
that come close to zero must reach the box boundary
in at least one direction. Only finitely many can do
so by uniform continuity. Thus a fixed nonzero level
would have to approach zero. This proves the assertion.
It applies as well with reversed normal when a second
graph $-T$ has both punctured sides on the walk.

### AA4. Two graph targets

Here is a motion test used below. Let the opposite pairs
be $X,A$ and $Y,P$. Use compact punctured windows of a
single such conic for $A,P$, with $X$ off that conic.
Suppose there is odd degree over $Y,A,P$ throughout an
open interval of pins on $f$, with positive lengths and
fixed orientation in the root windows. Each pin interval
can be shortened to a genuine free subarc by C. Choose
a free arc with unique visits and use first exit inside
a smaller patch. This works also when the pin is required
to lie on a given line or conic. Use W for $Y$ (or an
available genuine passage).

When both targets are genuine there is already a
contradiction. Only $Y$ can gate, hence it is fixed
at a fixed stage across the pin interval. There is no
principal motion since $A$ must move on the conic with
opposite $X$ off it. A length motion would move $A$ on
a line. A tangent part in G §5 would put $P$ on its gate
line, likewise impossible. If the two target ranges
use chains of genuine passages, use the generic joins
of AA6 throughout, including in AA5.

Here is the version when the targets can instead be walk
intervals. In the applications of this version, both
punctured sides are on $f$. Require $Y$ off the conic
or on a separated time interval which cannot repeat any
subarc of those two sides. The windows at $Y$ are in
their small neighborhood away from $m$. All the solutions
may first be excised into small windows; where several
products are needed the argument applies on one with
odd degree. More generally the two conic coordinates
can be restricted by open inequalities with all roots
away from their boundaries. To use W take independent
traversals with room at both ends in the conic parameters,
on one side at a time, with the restrictions imposed
on the resulting positions.

A nonconstant second limit on one principal assignment
is impossible. Moving $A$ forces $X$ onto its conic;
if $A$ stays fixed, $P$ moves and forces $Y$ to traverse
a repeated conic interval. A single stationary slot is
the most allowed in a nonconstant principal limit, by
N §2. On limiting off-mark pieces use the same argument.
Thus there is one fixed direction of $XA$ on the
spanning connected second limit.

There is no nonempty relatively open part of this plane
continuum with **both** $A,P$ in free conic patches.
Indeed, start in a ball with closure there and at late
fixed stages take connected parts from near its center
to its boundary with plane diameters bounded below.
Both targets must now be exactly on the conic. A
principal motion is impossible even at the fixed stage.
It would move $A$ with opposite off the conic, or move
$P$ forcing motion of $Y$ on the same support. In the
separate-window case this would give a common free
conic subarc forbidden by W §4. Here use compact inner
ranges avoiding $m$ for every possible conic location
of $Y$, including locations outside the target
window at $P$. The whole original conic interval
on the walk lifts at the fixed stage on the corresponding
separate time window, as in the steps, “A surviving
visit inside a bridge”. A gate on a free conic patch is
a generic nonlinear gate; any incidental intersection
with a different listed support can be excluded in the
residual choices. Its alternative in G §5 with no
principal motion is a length interval with opposite
pair fixed, precluded by the other conic target.
A gate at $Y$ alone was dealt with above. These
one-gate exclusions rule out a nonconstant part by
the finite closed gate cover, as in G.

The nonfree sets are closed nowhere dense on the two
target arcs by C. Hence on a nonempty relatively open
subset of the plane continuum one of the two slots
is forced into its nonfree set, by finite closed cover.
Use boundary bumping there to obtain a nontrivial
connected part on which this slot is constant.
If $X$ were constant on it, line intersections and
fixed direction would fix $A$, then $P$ and $Y$.
We have proved the alternatives

* $A$ constant, $X$ moves on a line of direction $XA$
  and $Y$ moves on the reflection of the conic in that
  line,
* $P$ constant, $Y$ moves on a line perpendicular to
  $XA$ and $X$ moves on the reflection of the conic in
  this second line.

Indeed the opposite pair not on the indicated line
is related by reflection in it. In either case the
moving images contain a line interval and a conic arc.
For a further pin comparison on one of these arcs we
can always use a smaller open time interval following
it. A free subarc exists by C and its interior has
unique visits in any such walk projection.

In particular if $Y$ traverses a line missing the target
at $P$, neither alternative is possible: the second
would have the line of $Y$ through $P$, and the first
would require a nonlinear arc on the line. If $Y$
traverses a line missing **both** targets this applies
to either allocation. The same conclusions hold when
the line and conic meet only outside the target windows.

### AA5. If the walk has a straight ray at $m$

Such a ray must be transverse and on the exterior side.
An interior straight ray is excluded by AA3 and the
nonlinear leaves (or directly by T3 with T1). A tangent
straight ray is impossible: translate a short chord of
the conic parallel to that tangent onto the proposed ray.
At height $h>0$ above its tangent the abscissas are
$\pm\sqrt{h/a}+O(h)$, so a shift of magnitude asymptotic
to $2\sqrt{h/a}$ puts both contacts strictly inside the
ray. Use the height and shift derivatives as in AA2.
For geometric arcs alone this is T1 as $h$ varies.

In this case the walk sufficiently near zero has no
strict exterior positions except on the given ray.
Here are details allowing the W version of the conic.
Use O §23 in tangent coordinates with exterior **positive**
ordinate and write the ray as $(k,1)$. The exclusion of
tangential exterior approaches there needs just the ray
as the transverse passage: at a purported shallow exterior
pin of depth $D=o(|x|)$ stop on the ray at conic depth
$2D+Mx^2$. Both target abscissas of the positive shift
test are on the same punctured side after reflecting as
needed. The ray misses the target and AA4 applies. Thus
the ratios of abscissa to exterior ordinate are bounded
at all approaching exterior positions of $f$.

For any limiting ratio $j$ the first displacement test
of O §23 now gives
$$
               |j-k|\le1
      \quad\text{or}\quad j=-k,\quad k^2=1/3 .
$$
Indeed shift the two same-height positions to the
conic in the tangent model; if the first inequality
fails the shifts are transverse, and unless the second
case holds one shift avoids zero on both outputs.
At each sufficiently small fixed scale the odd degree
persists. Use AA4 with the given ray.

We detail a small modification for the second test of
O §23. On any sufficiently small cone with closed ratio
range strictly inside
$$
               |j-k|<\sqrt{1+k^2},
$$
all walk positions **off** the ray must be locally
on lines parallel to the ray. For the pin $X$, project
along that ray to a position $T_*$ on the conic.
The projection is transverse and nonzero, since the
pin is off the line. Translate $X,T_*$ onto the ray
by the length $|X-T_*|$ as in O §23. Both outputs are
strictly positive and the shift derivative is nonzero.
These conclusions are uniform on compact ratio ranges
in the displayed interval for sufficiently small scales,
including ratios arbitrarily close to $k$: the
projection stays transverse, and at the limiting value
$k$ the two ray parameters are $1,2$ in height units.
For any fixed off-line pin the area is strictly positive.
Use W on a short window of pins and on the conic as
necessary, and genuine traversals at the two ray slots.
At each fixed stage the transverse coordinate common
to $X,T_*$ has finitely many values on the spanning
family, since one of these two slots must gate.
Thus that coordinate is constant, as asserted.

There cannot be off-ray limiting ratios strictly inside
this last interval. Indeed take a slightly larger open
ratio interval still with closure inside. A connected
time portion in it off the ray lies on one fixed parallel.
Along that line the ratio is strictly monotone and
tends toward $k$ with increasing height. Choose the
larger interval to contain $k$. Thus on one side the
portion must extend to the fixed outer boundary,
since it cannot hit the ray, return along the line,
or approach zero. Infinitely many such portions with
positions tending to zero contradict uniform continuity.
This leaves the two exceptional ratios in O §23.
For $k=0$, a proposed ratio $\pm1$ gives a whole
additional ray in a local tangent limit by sector
separation, contradicting the unequal three-ray test
there. One uses the two conic halves for the tangent
line, one given ray and the proposed direction on the
same side.

Finally suppose $k^2=1/3$ and the opposite exceptional
ratio occurs. A passage of $f$ in that sector brackets
all sufficiently small heights: take an open time
component off zero in the sector with one end tending
to zero. Such a component exists by compactness in
time, separation from the other sectors and continuity.
Write $k_0=1/\sqrt3$, $\ell=2k_0$ and use
$\sigma=\operatorname{sgn} k$. In the present frame
write the conic point of sign $\sigma$ at distance
$r_0$ from zero as
$$
 D_\sigma(r_0)=(\sigma r_0+O(r_0^3),-a r_0^2+O(r_0^3)).
$$
The two displacement identities of O §29 hold between
the two specified passages. For clarity, for a point
$X$ in either of them,
$$
       M_\nu(X)=X+D_{-\nu}(|X|)
$$
is on the other passage, where $\nu$ is the sign of
the first ratio. Translate $X$ and a position on the
other passage to the conic; in the scaled model the
two shifts have opposite horizontal parts of magnitude
$k_0$. Choose the root box in which the image of $X$
is zero in the model. If no root at
the fixed scale has that output zero, excise to
punctured windows and use AA4, since one of the
nonconic positions is on the given ray. The other
output is already on a strict punctured side. If
the pin is on the ray use the line argument for $X$
instead of $Y$ in AA4. At a zero output the equation
is precisely the displayed identity. This is the
same sign choice as in (37) of O.

But for $X=h(\sigma k_0,1)$ the composition
$M_{-\sigma}M_\sigma(X)$ is
$$
      (\sigma k_0h-\sigma a\ell h^2,\,
                   h-2a\ell^2h^2)+O(h^3),
$$
off the required ray since $2k_0\ell=4/3$. This proves
the assertion about exterior positions.

In particular the fiber has finitely many visits.
For details, each time side from zero either uses the
unique straight exterior ray or uses $T$, $L_*$ or
$N$ in the following sense. In a small box an interval
from zero missing zero thereafter and not on the ray
is above or on $T$. If $\xi$ changes, each intervening
level except countably many has a position on $T$ or
$L_*$ by AA3; open portions off those graphs with
$\xi\ne0$ give only countably many constant levels.
If $\xi$ does not change, the interval is on $N$.
Two disjoint such time portions cannot use a common
arc. Thus at most two can attain positive $\xi$ and
at most two negative $\xi$ from zero: otherwise on
a common interval of levels the three closed traces
would have to cover each ordinary level at a choice
of just two positions. A pair would have an interval
in common by Baire. Here take compact initial portions
and first choose a common interval of attained levels.
The same reasoning bounds the number of time components
of the complement of the zero set, by taking initial
portions. This proves finiteness. There are no nonzero
antipodal walk positions sufficiently near zero: apart
from the exterior ray all positions are on or above
$T$, and its opposite ray misses them by AA3 and the
nonlinear $N$.

No positive aligned comparison can approach a total
collision at this center. Indeed both supported positions
would move from zero on the one available ray, allowing
one to stay fixed. The reflected positions would have
strictly exterior midpoint and therefore one would be
on that same ray, forcing coincidence on reflection.
Here one can argue on the whole continuum: the supported
time intervals start at zero and, while short, lie on
the specified ray. Thus every sufficiently near member
has either zero support sum and both lengths zero or
the claimed impossibility. The argument applies also
to ordinary comparisons with a total end. A supported
cap needs two perpendicular rays. Finally a change of
the long label between nontotal aligned collisions
requires both supported tracks to reach zero from
opposite directions. This too is impossible. Hence one
can use the canonical signs on all nontotal states in
this case, and on totals the alternating full-gap
extension of the steps. The sets are separated because
there are no small antipodal pairs.

### AA6. Matched germs

A matched germ at $m$ consists of two time sides on
$f$ starting at $m$, on which small initial intervals
avoiding $m$ after the start are matched by point
reflection about $m$ and monotone change of parameter.
The two times need not be distinct. We claim that
each such pair starts on $T,-T$ or $N,-N$, using
the same point reflection to denote the minus sign.
For each choice of half-germ the times and sides are
unique. This will give a finite list.

There is one useful convention about AA4. When both
punctured sides are supplied by genuine crossings
about each point, compact target ranges may use
finite chains with generic conic joins as in O §22.
The first, no-motion, argument in AA4 still holds
even for an incidental hit by $Y$ on the conic.
Indeed a generic nonlinear gate at either target
requires the assignment support of that slot to
be this conic, so the opposite pair $X,A$ cannot
move on a principal part. The remaining length
interval is impossible with the other conic slot.
A gate at $Y$ was already treated. If both sides
are walk intervals one can instead use the full
W argument of AA4. In that case for a tested
germ not itself starting on either side of $T$,
one can keep its window separated in time from
these actual conic arcs on compact punctured ranges.
Indeed at a common starting time take the other
time side. The same convention applies to $-T$
if it too is traversed on both sides.

Except for the pair $N,-N$, write the matched
positions as $X=(x,y),-X$ with $x>0$ on short
initial intervals. Then $|y|\le Cx^2$ by AA3 applied
on both copies. More explicitly the only alternative
is that one position is above $L_*$ on $N$, a sector
separated from all these horizontal positions, hence
a whole initial arc if used. We first suppose that
the pair is not already a $T,-T$ germ.

#### The comparison at two fifths

There is no $X$ sufficiently early with **both**
positions strictly exterior to $T$. To prove this
take $Y=(u,v)$ along the same passage from zero
to its first $u=2x/5$. Compare with
$$
                P=(x-w,F(x-w)),\qquad
                A=(u-w,F(u-w)).
$$
Use the solution of $|X-P|=|X-Y|$ with
$w=x-u+O(x^3)$. This is a simple solution,
uniformly over $0\le u\le 2x/5$, since
$|v|\le C u^2$. The remaining residual is
$$
             F(x-w)-F(u-w)-y+v .
$$
At $u=0$ it is strictly negative since $w=x$
and $-X$ is exterior. Apply the same test on the
opposite copy, reversing the horizontal coordinate.
At the last $Y$ the sum of the two residuals is
$$
        2a\{u^2-(2u-x)^2\}+O(x^3)>0 .
$$
Thus on at least one copy there is odd degree.

The contact $A$ is punctured. Nor can $P$ be zero
at a root: then $w=x$,
$v=y+F(u-x)$ and $|X|=|T(u-x)|$ in local notation.
Thus
$$
               u(2x-u)=(F(u-x)-y)v ,
$$
so $u=O(x |v|)=O(x u^2)$, impossible for $u>0$,
and the initial end is excluded. Hence one can
excise to punctured contacts. The direction of $XA$
is uniformly close to horizontal. There is one more
check: $Y=P$ might be a degeneration. We address it
explicitly.

On a small open interval of pins retain one strict
sign test, with a fixed initial portion of the $Y$ arm
and $0\le u\le .45x$ throughout. A zero with $Y=P$
requires
$$
      Y=(u,F(u)),\qquad X=2Y-(2u-x,F(2u-x)).                   \tag{AA2}
$$
For a fixed $X$ the ordinate equation in (AA2)
has strictly positive derivative in $u$ on this range.
The possible $u$ varies continuously where defined.
If the set of available $u$ on the earlier arm at
contacts with the conic is nowhere dense, one of two
conclusions follows:

1. On a smaller open interval the degeneracy is
   absent. Excise to separated positive-area roots,
   retaining odd parity on one orientation. AA4
   then applies.
2. Every pin has the degeneracy, at a **fixed** $u>0$.
   Thus this pin interval lies on the point reflection
   of $T$ through $(u,F(u))$.

These are statements on time intervals. For (1) use
compactness of the root set at each fixed pin. Formula
(AA2) uses a fixed closed earlier window, so its
incidence set is closed locally.

The nowhere dense condition holds for a walk side
of $T$ used at $P$, since the tested germ was
separated from that side. We explain the only
qualification if the positive side is supplied by
genuine conic passages and does not itself occur
initially on the walk. In this case both punctured
sides have genuine crossings, and a matched pair
not starting on $T,-T$ cannot hit $T$ on that
positive side near $m$ at all. Indeed at a contact
$x>0$, $y=F(x)$, the **opposite** sign test is
strictly positive at its last end: the first residual
is negative even there since
$$
        F(x-w)-F(u-w)-F(x)+v
              \le a(2u^2-(2u-x)^2-x^2)+O(x^3)<0
$$
at $u=2x/5$, using $v\le F(u)$. In this genuine
case a short matched arm not starting on an interior
leaf is exterior or on the target throughout. In
fact at every strict interior pin the contacts in
T3 cannot all be punctured by the genuine degree.
The analytic interior leaves are disjoint from
the target and from each other off zero. An arm
starting on a leaf is treated below. Apply the
opposite test on any neighboring interval with
both sides strictly exterior. Its $P$ target uses
the negative side, already on the walk, so (AA2)
applies with nowhere dense contacts. Alternative
1 is impossible since the conic contacts are genuine.
Alternative 2 cannot reach the specified contact:
in this test $u\le .45x$ with the horizontal coordinate
reversed, and, writing $F$ for the graph function in this
reversed coordinate, (AA2) stays strictly above
$y=-F(-x)$ at the positive limiting $x$. Indeed
$$
             2F(u)-F(2u-x)+F(-x)>0
$$
by strict convexity and $0<u<x/2$. More precisely
a neighborhood of the contact has the opposite
strict sign test; every open component there off the
contact graph would be on one such reflected graph
with constant $u$, so cannot have a contact endpoint
in that neighborhood. Thus contacts with $T$ on
that side are relatively open as well as closed
along the germ, proving the qualification.

#### Applying the comparison

We rule out alternative 1 also when both target
sides are only walk intervals. First, there is no
near-vertical straight subarc on either of the matched
arms sufficiently near zero. A portion inside $T$
would contradict AA3 since a regular dual level and
the leaf are both nonlinear. A portion on $T$ or its
reflection is impossible. Thus take a smaller open
straight portion with both positions strictly exterior,
using the same reasoning on the opposite copy.
Apply the test just proved to this straight pin.
Alternative 2 is impossible, and neither motion of
AA4 would place the pin on such a line. In the first
motion a straight pin would be parallel to the
near-horizontal $XA$, and in the second it is nonlinear.

Next, there is no subarc on a reflection of $T$ in a
near-horizontal line on either arm. The same statement
allows a further point reflection about $m$. Here, as
above, the arcs meant are reflections of the little
target windows used by the test. They have near-horizontal
tangent and curvature magnitude close to $2a$.
They cannot contain an interval in the interior:
a fixed dual level is near vertical, and $L_*$
has curvature tending to $6a$. Nor can such a
reflection be a point reflection or translation of
$T$, since then its reflecting line would have the
direction of a symmetry axis of the rectangular
hyperbola. Neither such direction is horizontal in
this frame, as $m$ is not a vertex. Thus take a
strictly exterior subinterval on both copies and
apply the test to this pin. Alternative 2 again
fails. In AA4 the only possible motion with a
nonlinear pin would put an earlier part of the arm
on a near-vertical straight interval, already excluded.

Now AA4 itself is impossible in alternative 1 with
any pin interval: in the first motion there is a
near-horizontal reflecting line and in the second
there is a near-vertical straight interval. In these
arguments a geometric subarc of a tested trace
suffices, by the last observation in AA4. All strict
exterior pin intervals must therefore have alternative
2 locally at every point. In speaking of the two
possible tests, a horizontal coordinate reversal
restores the same original $T$, and exchanging the
matched positions applies a further point reflection.
The arcs of alternative 2 for the two tests thus have
opposite curvature signs in the original frame. They
cannot share an interval, so just one test occurs on
each connected strict exterior time component.
The parameter $u$ is constant there by (AA2) and
uniqueness of a center translating one nonlinear
conic arc onto another.

Such a component cannot approach the initial point,
since $0<u\le .45x$. It cannot end elsewhere inside
the small window either: the point of (AA2) lies
strictly below $F(x)$ by convexity, and strictly
above $-F(-x)$ by the inequality just proved.
This excludes every sufficiently early position
at which both members are strictly exterior.

One matched position is now always on or above $T$,
and which one it is cannot change near zero, since
$F(x)+F(-x)>0$. If the pair is not a dual germ, $\xi$
ranges through an interval on this side starting
at zero. Every intermediate level except countably
many occurs on $T$ or $L_*$ by AA3. The $T$ levels
are nowhere dense by absence of repeated arcs, or
the genuine-side qualification above. Hence the whole
leaf interval occurs by closure, and its point reflection
occurs too. This includes the possibility of a matched
germ starting on a leaf.

But such a pair of leaf intervals is impossible. For
positive small $x$ (reflect as necessary) take the two
slots of the short diagonal on $L_*,T$ at abscissas
$x+o(x)$ and the other two on $-L_*,T$ at abscissas
$x(1\mp r_0)+o(x)$. The leading vertical midpoint
equation in units of $ax^2$ is
$$
                 -3(1-r_0)^2+(1+r_0)^2=4,
$$
with simple root $r_0=3$. To see the precise degree
test, prescribe the mean abscissa $x$ in each pair,
use $x r_0$ as the long half-difference and $x^3 z$
as the short half-difference. Dividing perpendicularity
by $x^4$ gives a linear equation at zero in $z$ with
nonzero coefficient, and the displayed equation is
independent of $z$. The implicit functions therefore
give positive-area solutions, varying in every slot
with nonzero leading derivative. C, Appendix T1,
applies. This completes the proof of the germ claim.

### AA7. Activation at a total collision

Write $E=f^{-1}(m)$ and use the point-reflected set
$\Sigma$ in the steps. An **activation** of $AP$
at a total collision is a nontrivial departure in
$\mathcal D_m$ moving that pair while $B,C$ stay at
their two indicated times. Use the short initial
subarcs of a $\Sigma$ match here, in one product of
closed excursions. Define activation of $BC$ likewise.
The two short times must be distinct because the
long times are in different open excursions. The
sets of totals $F_{AP},F_{BC}$ admitting these
respective activations are compact. Indeed AA6 gives
only finitely many matched germs. For one such germ,
the complementary closed arcs of $E$ between the two
open excursions give all possible choices of short
visits. Use lifts as in the steps to retain the weak
order at their ends.

If both activations are possible at the same total,
two different matched germ pairs are needed. In fact
if the same two distinct times occur in both opposite
pairs they occur cyclically as $u,u,v,v$. Keeping
either pair fixed while the other moves requires
opposite time sides for the two motions at both visits.

An $N,-N$ germ pair precludes any $T,-T$ pair. Indeed
there would be a transverse exterior passage $-N$
and an exterior tangent arc $-T$. Use the tangential
exclusion of O §23 with pin on $-T$ and the short
passage on $-N$ in place of the transverse arm.
The two target abscissas are on punctured $T$.
AA4 rules out the degree even in the W version:
neither of the two nonconic positions can move on
a line. Here “nonconic” means off the tested conic.
Only one $N,-N$ pair at all is possible, since its
interior member must be on the interior half of $N$.
Thus simultaneous activation requires both $T,-T$
pairs, so all four punctured germs occur on the walk.

There are then no additional time sides at $m$.
For any proposed further interval from zero avoiding
zero subsequently, use AA3 for both $T,-T$. Neither
of the two normal germs is available, by the same
transverse exclusion, reversing the roles of the
conics if necessary. Hence $|y|\le Cx^2$. There
cannot be a position strictly between the two graphs.
Indeed apply the comparison at two fifths to that
interval, now using the two target graphs $T,-T$
for the two tests, with the *same* pin and earlier
passage. Turning the second test through $\pi$ gives
exactly the two computations in AA6. Contacts with
either target have nowhere dense abscissas by the
four existing walk germs. The line and reflected
arc exclusions work verbatim: inside either graph
use AA3 for that graph, and on a strictly intervening
subinterval use the two tests. Thus the interval
must lie on or inside one graph. As at the end of
AA6 the absence of repeated arcs forces an interval
of its outer leaf. This time use long slots on
$-T,L_*$ and short slots on $T,L_*$, after reversing
both coordinates if needed. The leading equation is
$$
                -(1-r_0)^2+3(1+r_0)^2=4,
$$
with simple root $\sqrt5-2$ strictly between zero and
one. It gives the same T1 contradiction. This argument
bounds all time components off $E$, by applying it
to any additional initial time side. Hence the four
germs describe the walk locally.

No reflection in a line through $m$ takes one of
these germs onto another. For equal supports such a
line would be a symmetry axis passing through the
nonvertex $m$. For the two different supports it
would have to exchange their centers and preserve
the unordered frame of the hyperbolas, or, composing
with the point reflection, give a symmetry line of
$T$ through $m$. Again this is impossible. This
proves that this exceptional center cannot be used
as an ordinary end of any reflected passage.

### AA8. Signs at a center with no straight ray

Assume now that there is no ray of the walk from $m$.
No positive same-center supported collision or supported
cap needs to be considered. By the reductions in the
steps, the same-center comparisons to impose here are
between ordinary reflected collisions, in addition to
constancy on components of $\mathcal D_m$. For each
ordinary comparison the long axial positions interpolate
in $\Sigma$ and both long times stay on their respective
excursions of $E$. Indeed their projected support
intervals cannot contain $m$. The short times move on
matched intervals related by one line reflection and
a monotone correspondence. These descriptions hold
for the comparison on the aligned interpolations, not
as restrictions on all formal line-reflected pairs.

Here first is a simpler flip rule, not using a conic
or any finiteness of active germs. Given a compact
collection of nonfull states, we can reverse the signs
on a clopen set containing them, without violating any
same-center requirements. This asserts invariance of
the change; the old signs need not be canonical.

Choose $\delta>0$ and mark one interior time of each
excursion of image diameter at least $\delta$, finitely
many by uniform continuity. Use at least two marks
when $E$ has at least two visits. Partition $E$ into
the clopen blocks between consecutive marks. As
$\delta$ tends to zero the partitions separate any
two visits by absence of pauses. In $\Sigma$ take the
compact set of $E^2$ pairs in the same block. Every
component containing such a pair has the following
property: between the two times of each of its members,
one can choose a complementary time arc containing
**no whole marked excursion**. This is open, including
at equal times when one takes the short arc. Indeed by
the component argument for (2) in the steps the component
meets $E^2$ just at its specified pair. Every member
off $E^2$ lies in a product of two open excursions
whose closures use those specified ends. The arc
between the specified ends with no marked excursion
can gain or lose at most two partial excursions. At
equal ends use the arc between the two adjacent open
excursions through that end.

Thus by compact component separation there is a
symmetric clopen subset $A_0$ of $\Sigma$ having
the displayed property, with its $E^2$ part exactly
the same-block pairs. Change signs whenever one
of the two pairs is outside $A_0$. This misses all
full gaps. It is invariant under an ordinary comparison.
If the long pair is outside $A_0$ this is immediate.
If inside, one short interval contains no whole marked
excursion, by the property and the separation of the
short intervals by the two long excursions. Its mate
therefore contains none either by equality of matched
diameters. Thus the two short times retain their
blocks. Choosing $\delta$ small and $A_0$ inside a
sufficiently small neighborhood of the same-block
components suffices for all nonfull totals and all
designated states having distinct collapsed visits,
with a uniform choice on a compact collection. More
explicitly, every nonfull state has at least one
collapsed pair at distinct times. For compactness
one can first take a fine partition for which at
least one such pair lies in different blocks at
every prescribed total, then choose $A_0$ and obtain
an open set of changed states around these totals.
On the remaining compact collection the collapsed
visits are separated uniformly. Refine the blocks
as needed, choosing the new set inside $A_0$ by the
same argument. This proves the simpler rule.

#### Prescribing the long label

Suppose instead that $F_{AP},F_{BC}$ are compact
and disjoint. We prove the stronger prescription
stated at the beginning of this appendix. Give
the total states continuous alternating signs,
prescribed at full gaps and equal to the canonical
sign of the active long pair on $F_{AP}\cup F_{BC}$.
These sets miss the full gaps and are exchanged
by cyclic shift. The extension follows by clopen
separation: the total space at $m$ is zero-dimensional
since $E$ is, and the cyclic action is free. Indeed
a fixed point of shift by two would have both
opposite times equal, hence all four equal by order,
but at a full gap the gap data are not fixed.

Take sufficiently fine blocks on $E$, as above, so
the signs on totals depend only on their four **lifted**
blocks. These are the block indices on real lifts
$a\le b\le p\le c\le a+1$ modulo simultaneous
integer shift. They retain which gap is large when
all four positions lie in a single circular block.
Arbitrarily fine such partitions separate all total
states, giving the assertion by compactness.

We need a small-motion fact. For all ordinary same-center
comparisons in question with long length sufficiently
small at either end, both short slots retain their
lifted blocks. Otherwise take a sequence with length
tending to zero there. The entire two projected support
intervals shrink to $m$, since they are straight
traversals with one end approaching $m$, and otherwise
give a ray by taking a limit on $f$. Thus the two
matched short motions have sum tending uniformly
to $2m$. If they do not shrink in time, take limits
on lifts of the two parameter intervals and of their
monotone correspondences. The limiting graph still
gives a monotone homeomorphism: a nontrivial vertical
or horizontal fiber would give a pause. It would
match two entire excursions by point reflection.
The excursions are distinct since they are on opposite
closed half-planes, and an excursion on the limiting
line would give a ray. This contradicts Matching.
Thus both lifted motions shrink, proving the fact.

Consider the closed chart where $B,C$ coincide at
$m$ and $A,P$ can be long, including total states.
Keep the two actual long time lifts $a,p$ and replace
$b,c$ by their lifted block indices, always modulo
simultaneous integer translation. Use the compact
image of the chart in this quotient. The desired total
signs descend on the image of totals. Through any
total image of sign different from the canonical
sign for this chart, the entire component in this
quotient is a singleton.

Indeed its projection into $\Sigma$ can meet $E^2$
only at one pair, also unique on the lifts in the
component. For this last observation, each component
misses some time in each of its projections, as in
the construction of (2); cut there and the integer
lift choices are discrete. The short lifted blocks
are constant in this chart of lifts. If the component
extends off the totals, boundary bumping gives a
connected part in a product of two open excursions
with that total image in its closure. The long positions
are a matched graph by C §2. At every interior point
the **same** two sets of short visits in the specified
blocks are available. They are the intersections
with $E$ in the two gaps between the open long
excursions, on the prescribed lifts. Choose one
representative from each. These visits give an actual
activation with the prescribed block labels, contrary
to the sign chosen there.

Choose a clopen neighborhood of the noncanonical
total images disjoint from the other total images
and confined to the small-length range above. Use
the compact component separation just proved and
make this range small enough to miss the given
compact nontotal prescriptions. Take this choice
invariant under shift by two by intersection with
its image. On this chart take the canonical sign
except for reversing it on the inverse image of
that neighborhood. Use cyclic shift and sign reversal
on the other chart. They agree on totals by construction,
so give continuous signs. At an ordinary comparison
in which a change occurs on one end, the short lifted
blocks are unchanged and the long time pair interpolates
in $\Sigma$ with those same short labels, giving a
connection in the quotient. For this interpolation
keep either pair of short representatives fixed:
the two long times remain in the same respective
excursions. Thus the change occurs at both ends.
This proves the prescription. To prescribe the opposite
signs simply exchange the choice of canonical signs
in the construction, keeping the full-gap rule.

For the exceptional configuration of AA7 the visits
are finite, and the entire nonfull fiber is clopen.
The simpler rule also suffices there. Together with
AA5 this proves the assertion in all the cases stated.

## Appendix AB. The ordinary end of a short cap

Use the notation of AA and of O §§20,42. In particular
an **interior** position for a strictly convex graph is
one strictly above it, in the tangent frame with that
choice of normal. This differs from being on the inside
of a circuit.

### AB1. At most one entrance from the graph interior

Let $Z$ be a point on a nonlinear rectangular hyperbola
$T$, with each punctured half traversed on the walk
up to $Z$; different visits are allowed. This includes
the vertex. Suppose there are exterior walk positions
arbitrarily close to $Z$. Then there do not exist **two**
disjoint extra time sides from $Z$, both staying in the
closed interior of $T$ near $Z$, with $Z$ itself avoided
after leaving. Extra means their punctured initial
intervals are disjoint in time from the two indicated
traversals, as well as from each other.

Use tangent coordinates of AA1 and denote the point by
zero. The argument of AA3 applies at a vertex too: if
$e_1e_2=0$ in that proof, a punctured contact $B$ would
have one original coordinate zero, impossible. Thus
each extra time side supplies an initial interval of
$N$ on the interior side, or an entire half of the
leaf $L_*$ near zero. Indeed in the coordinates $(\xi,y)$
of AA3, the zero level of $\xi$ gives $N$. If $\xi$ has
a nonzero value, each intervening level except countably
many occurs on $T$ or $L_*$. On a compact initial
interval the levels used on $T$ are closed nowhere
dense by no common arcs. The levels on the leaf are
closed too, giving the assertion. Use the vertex
interpretation $N=\{x=0\}$ for its local branch.
Since separate time intervals do not repeat an arc,
two extra sides therefore supply either both halves
of $L_*$, or one half and $N$. Write
$$
          T=(x,F(x)),\quad L_*=(x,H(x)),\qquad
          F(x)=a x^2+O(x^3),\quad H(x)=3a x^2+O(x^3).
$$

We give a degree obstruction for each exterior pin
$X=(v,F(v)-D)$ sufficiently near zero, with $D>0$.
In each case described below the three other slots
have an isolated simple root at punctured positions
on the available graphs, with positive area.
One opposite pair is on $T$ and $L_*$, or on $T$
and $N$. The other pair consists of $X$ and another
point on $T$ or $L_*$. These tests are impossible.
Indeed use W at the graph positions, varying the pin
a little on its walk interval. The graphs are genuinely
traversed on subintervals as needed for the degree,
or one can use W directly: in a short initial time
window giving a leaf or dual interval, velocities need
not be controlled. Every inner free graph position
is traversed on the corresponding time side. One may
also obtain whole graph subpassages in the leaf case
as explained below.

For the whole leaf passages, between two contacts
in a short time window, any open component off the
leaf must have $\xi$ constant. Otherwise there is a
compact subinterval off the leaf with $\xi$ nonconstant,
and all but countably many intervening levels occur
on $T$, giving a repeated arc by closure. A constant
level on a gap would give the same position at both
ends and require a return on an injectively traversed
graph. Thus there are no gaps. This proves that the
required time intervals exist.

In a spanning second limit, if the $T$ position of
the first pair moved, the moving-conic assertion of
O §4 would force an arc on the opposite slot to be
a reflection of $T$. But $L_*$ is not rectangular
by AA1, and the same is true at a vertex by the
fourth-order coefficient. Also $N$ cannot be such
a reflection: the only
use of $N$ below has a near-vertical tangent, while
the reflecting line would be near horizontal. Indeed
the other diagonal is near horizontal. Hence this
$T$ position is fixed. No nonconstant principal part
is possible, since at least three slots would move
and the other member of this pair would move on
$L_*$ or $N$ with opposite on $T$. In the $N$ case
it is either on a different nonlinear support, or on
the vertical line with a fixed punctured opposite on
$T$. For a stationary slot on a line parallel
to the vertical support in the parallel-lines
alternative one would also need the other moving
graph slot on a line, impossible. In a mixed or fan
case with $N$ a line the other graph slot would have
to be on a rectangular conic or on a line, whereas
it is on $L_*$. A network then has fixed diagonal
direction in the second limit, so the first pair
is fixed by finite intersection. For a vertical $N$
the line from the punctured $T$ position cannot
coincide with $N$. This fixes the second pair too,
since one of its members is on a nonlinear analytic
graph, a contradiction.

Here are the simple roots. Take the positive half
of $L_*$ as available by reflection. First use short
positions on $T,L_*$ with abscissas $w-\delta,w+\delta$
respectively and long positions at $X$ and on a
graph at $2w-v$. On a scale $\rho$ use $w=\rho p$,
$\delta=\rho^3 j$. After dividing the midpoint
height equation by $a\rho^2$ and perpendicularity by
$\rho^4$, the latter has a limiting linear equation
in $j$ with nonzero coefficient when $p\ne v/\rho$.
The limiting height equation is independent of $j$,
so its simple roots persist by the implicit function
theorem, uniformly on the compact scaled ranges below.

* If $v>0$ and $0<D\le av^2$, use $T$ for the
  second long point. Also use this choice if
  $v<0$ and $3av^2\le D\le 5av^2$. For $\rho=|v|$
  the leading equation is
  $$
       2-4w/v-D/(av^2)=0 .
  $$
  Its root has $p>0$ bounded away from zero. In the
  first case the second long abscissa could be small
  even in scaled coordinates, but is never zero.
  Indeed at $D=0$ it is exactly zero by the definition
  of $L_*$ in AA1 with the other outer contact at
  $T(v)$. The scaled abscissa has strictly negative
  derivative in $D/(av^2)$ on the whole range by
  uniform analytic convergence, as required.
* For $v\ge0,\ D\ge av^2$, or $v<0,\ D\ge5av^2$,
  use $L_*$ for the second long point, taking
  $\rho=\sqrt{D/a}$. Put $\beta=v/\rho$.
  The height equation at zero scale is
  $$
       \beta^2-1+3(2p-\beta)^2=4p^2,\qquad
       p=(3\beta+\sqrt{\beta^2+2})/4 .
  $$
  This simple root has $p>\max(0,\beta)$ with
  uniform margin.
* If both leaf halves occur, reflection already
  covers the remaining pins. Otherwise take
  $v<0,\ 0<D\le3av^2$ and use $N$ too. Write
  $N=(j(n),n)$ with $j(n)=O(n^2)$. For the short
  pair take $T(q)$ and $(j(n),n)$; the other long
  point is on $L_*$ at $q+j(n)-v$. Put
  $d=D/(av^2)$ and scale $n$ by $v^2$, $q$ by
  $v^3$. The midpoint ordinate and perpendicularity
  equations divided by $v^2$ and $v^4$ respectively
  give
  $$
        n/v^2=a(4-d)+o(1),\qquad
        2q/v^3=-a^2(2+d)(4-d)+o(1).
  $$
  This triangular limiting system is nonsingular
  and both coordinates stay nonzero. The long
  target has positive abscissa.

This proves AB1.

### AB2. A source that is isolated from small caps

Here is one application with the ordinary two-slot
monotonicities. In the notation of O §20 suppose
the cap is followed by a matched passage
$$
 Q=(X,Y),\qquad \bar Q=(-X,Y)
$$
from $m,m'$ to $(0,U)$ with no earlier zero of $X$.
Use maximal supports on the axis. Suppose
$$
 I=[0,b],\quad J=[c,d],\quad
 0<b<r<c,\quad c/2\le U<r<s\le d/2,\qquad b\le U.
$$
As always $2Y\in I+J$. Write
$$
 J_e=X^2-(Y-e)^2,\quad S=\max(J_0,J_d),\quad
 R=\min(J_c,J_b),\quad p=d/2,\quad q=(b+c)/2 .
$$
In this argument assume $U<q$, $p\ne q$ and that the ordinary
monotonicities hold, i.e. $S,R$ are monotone on the
components avoiding $p,q$ respectively, including
attained outer height bounds. Thus $S$ has no peak
above both ends on any interval by R §1 of the
[axis passage](passages.md).

Suppose the outgoing passage initially follows $T$
past $m,m'$ on the larger-width side. If $q\ne s$,
then $m$ is **not** a limit of split positions of
caps with $t_i\to0$. This concerns actual physical
widths, with no hypothesis on the heights or long
times of the other caps. More precisely there is no
exterior walk position tending to $m$. The same
conclusion holds with $q=s$ if the interior of the
graph is excluded on the walk sufficiently near $m$
whenever exterior positions approach it.

#### The two sides at the source

Suppose first $q\ne s$. Use the anchor $g=c$ for
$q>s$, $g=b$ for $q<s$. Then $0\ne g\ne s$,
and $2s-g$ is interior to the opposite traversal.
By maximality on the chosen visit there are arbitrarily
near departures off the axis at $g$. The departure
may be taken from a slightly different starting height
as in O §22, retaining all the strict inequalities.
A departure of a fixed sign rules out approaching
$m$ on one strict graph side, the choice depending
on this sign. In particular if exterior walk positions
approach, there are no interior walk positions
sufficiently near $m$.

For clarity, take $V=T(-u)$ in the genuine crossing
at $m'$, the off-axis departure starting at $(0,g')$,
and the other vertical near $2s-g'$. Equation (26) of
O §22 for a pin near $m$ requires one strict sign of
the departure abscissa for the exterior, the opposite
for the interior. When the required sign is available
the genuine-through version of the pin test there
gives local constancy of the tilt $\phi$ on walk
intervals on that strict side. It does not require
that the pin follow the outgoing passage. More
explicitly, the height of the departure stays in a
short interval missing $0,s$, so the ordinate
elimination has uniform slack. At the departure
start the required abscissa is strictly of the given
sign. At the fixed departure end it tends to zero
as the pin approaches $m$. Thus the residual has
both signs. The other vertical is used with its
single division at $2s-g'$ exactly as in O §22.
On the resulting strict side $\phi$ is nonzero
and tends to zero at $m$. A walk position approaching
$m$ gives a short time interval from $m$ up to that
position by compactness. On its last open part on
the strict side, $\phi$ cannot be constant nonzero,
since it starts on $T$. This proves the assertion.

Conversely exterior walk positions approaching $m$
are necessary if a sequence of small caps as stated
exists. Each supplies the incoming interval of its
own conic $T_i$ on $f$, shrinking to $m$ and containing
its vertex. On the closed interior side AA3 would
force $T_i$ to be $T$ or a level of the dual
quadratic $D$ on a nonempty open piece: take a
portion off $T,N,L_*$ if possible, and use the
local constancy there. The nonlinear leaf is not a
rectangular hyperbola. Equality of conics on such
a piece is equality of supports. But $m$ is a
nonvertex on $T$ and is also off the two vertex
lines $x=\pm y$ of the dual pencil in the original
frame. Neither type can have its vertex tending
to $m$. Thus it suffices to exclude exterior
approaches in the absence of interior ones.

#### The winding comparison

Take the closed circuit $C_0$ consisting of the
two reflected passages and $T([-t,t])$, with winding
numbers taken modulo two. We do not need simplicity.
Its two pieces on $f$ have disjoint time interiors
by the cyclic order: one goes along $Q$, the other
follows the conic and then $\bar Q$. There is no
additional contact with $T([-t,t])$. Indeed if $Q$
returned to this arc then $S=-r^2$ at that time
since $Y\le s\le p$. By the no-peak assertion
$J_0\le S\le-r^2$ throughout the prefix. Thus
the prefix lies on or above $T$. Near every
contact on this arc it lies on $T$, by the
exclusion of the interior at $m$ and the genuine
crossings on the smaller-width side. Use O §21
there. Since the initial interval already follows
$T$ toward larger widths, a return to $x=t$
would repeat an arc. In detail take the last
contact with $x=t$ leading to smaller widths, or
the proposed return to $m$ itself. A sufficiently
short preceding time interval is on $T$ and would
repeat a part of the arc already used on one of
the two designated passages. Reflection gives
the other assertion as well.

In particular near $m$ the circuit is exactly the
local graph of $T$, with the two available sides.
The odd side is below it. Indeed the axis meets
the circuit only at its vertex and the end $(0,U)$,
and crosses the conic once in descending from above
to between these points. Propagate the parity along
the clean arc to $m$. Every interior time interval
of another passage on $f$ has positions off $C_0$
by uniqueness on free subarcs, so these positions
are dense. For the complementary time arcs of the
two designated passages, their off-circuit positions
have constant parity on every interval missing
$m$ and $(0,U)$. This is the comparison of O §42:
close the two designated arcs in the approximants
by short segments at the two endpoints. A compact
inner interval on a complementary arc avoiding those
positions misses the segments by clearance and
the two arcs by simplicity. Its off-circuit positions
retain that same parity in the limit.

From each of the two designated visits at $m$ go
along the complementary side up to the corresponding
axial or tooth position at the split. Each such
path meets a prescribed position of parity zero,
namely $(2t,0)$ or $(0,2s)$. Indeed one lies below
the whole circuit, the other above the vertex on
the axis. The two portions used here are disjoint
in time except possibly for their final time:
even if one complementary arc has both $m$ ends,
use the two approaches to its one prescribed
position. Use the **last** visit to $m$ before
the prescribed position on each of the two
portions. Just after it the off-circuit positions
have parity one by the source-side conclusion.
Consequently each must reach $(0,U)$ from the
odd side, and at least one leaves that position
on the even side (use the last hit). These hits
are internal to the complementary passages.

#### The ordinary end

Since $S(0)=-r^2<S(1)=-U^2$ the no-peak assertion
gives a terminal neighborhood on which $J_0=S$
is nondecreasing, and $Y>U$ away from the end.
Indeed take the terminal neighborhood where
$S>S(0)$ and $Y<\min(p,q)$, using here $U<q$.
On this neighborhood $R=J_c$ is nonincreasing,
since $J_c>J_c(1)$ at all times before the end.
Thus $Y$ decreases strictly by subtraction and
absence of pauses. Shrink so the two terminal
arcs are the only portions of the circuit near
the end. They have the form $(\pm X(Y),Y)$.
The odd side is between the two graphs, by
the parity on the axis and the crossing on each
side at a fixed height.

If there is no terminal plateau of $J_0$, apply
the first argument of O §42. In detail at every
pin $V=(v,z)$ on the odd side near the end,
$$
 z>U,\qquad |v|<X(z),\qquad
                 -r^2<J_0(V)<J_0(Q(z))\le -U^2 .
$$
At the corresponding level on the terminal part,
$Y>z$ and $X(Y)>|v|$. As the pins approach the
end these positions approach the same end, so
$0<v+X(Y)<2t$ and $2U<z+Y<d$, strictly within
the two genuine intervals for the horizontal and
vertical outputs in (44) of O. This uses $2U\ge c$
and punctured purity, with the output neighborhoods
taken sufficiently small. The test of O §31 thus
gives only countably many possible levels on this
side. As in O §42, on an approach to the end
whose off-circuit positions are all on this side,
each open component off the circuit has constant
level. One ending at the end is impossible since
the level there is different. Between two boundary
contacts it must go from one graph to the other,
since on a single graph the intervening part at
a constant level would be repeated. On compact
inner intervals away from the end these open
components are locally finite by uniform continuity
and the separation of the graphs. Density then
forces constancy throughout the approach, a
contradiction.

If instead there is a terminal plateau, the terminal
graph is the nonlinear rectangular hyperbola
$y=\sqrt{U^2+x^2}$ with vertex $(0,U)$. Here
$U\ge c/2>0$. The odd side is precisely its graph
interior locally. The two approaches just proved,
and the departure on the other side, contradict
AB1. This completes the proof.

### AB3. Ordinary end above the cap

Use original coordinates $T(x)=(x,L(x))$,
$m=T(t)=(t,s)$, $m'=T(-t)$ and cap vertex
$F=T(0)=(0,r)$. Suppose
$$
     I=[0,b],\quad J=[c,d],\quad 0<b<r<s<U\le c,
       \qquad d\ge b+c>2U .
$$
Work with the matched passages of R §59, including the
added conic arc from $m'$ to $m$. Thus $X>0$ up to the
ordinary contact on the matched part, and $T$ continues
past the split on each copy. In particular the two
punctured conic intervals at $m$ occur on $f$. Assume
the ordinary monotonicities of R §1 on the formal
passage and the following ordinary-end conclusion of
R §36. In the reversed frame the designated sides at
$O$ are the downward diagonals, and the open sector
strictly below them contains no walk positions near
$O$. Then this case is impossible.

Use normalized coordinates
$$
   (x,y)=(X,U-Y_{\rm phys})/(U-r),\qquad
       O=(0,0),\qquad F=(0,1),
$$
reversing time to start at $O$. Here the first entry
of the numerator is physical width. Put
$$
       (a_0,b_0,c_0,d_0)
          =(U-d,U-c,U-b,U)/(U-r),\qquad
       p'=(a_0+d_0)/2\le q'=(b_0+c_0)/2<0 .
$$
The cap and its split have positive normalized heights.
On every open part with $y>q'$ the two monotone
functions are $J_{b_0}$ and $J_{d_0}$ in this frame.

**No return on the conic.** The value $q'$ must be
reached. Otherwise $J_{d_0}$, initially strictly
decreasing along the downward diagonal, would be
nonincreasing throughout, and the same argument for
$J_{b_0}$, initially strictly increasing since
$b_0<0$, contradicts its value at $F$. On the
initial portion before the first $q'$ we have
$y<0$ off $O$, by $J_{d_0}\le J_{d_0}(O)$.
Indeed starting with negative heights it cannot
cross height zero at positive width.

The terminal open interval above $q'$ after the
last hit has no repeated positions. Both functions
are monotone, so equal positions at two times would
give a pause by subtraction and $x>0$. This interval
includes the conic near the split and up to $F$.
In a complete intervening excursion above $q'$
neither copy can meet any of the designated conic
from the split to the vertex. To check at a positive
width use the **unbroken copy** on both time windows,
reflecting the positions between copies as needed.
At the tested position the terminal passage has a
whole through interval on $J_{d_0}=\mathrm{constant}$,
even at the width of the split. If the earlier
monotone $J_{d_0}$ takes this value on a nontrivial
interval up to the contact on either side, the
through arc is repeated. Otherwise its difference
from that level changes sign across the contact,
giving a stable crossing in a small coordinate box,
impossible for disjoint time intervals on W.
This is the local nonrepetition test of R §7.
The vertex itself cannot be reached earlier by
strict positivity of the width. This proves the
assertion without needing strict height order on
the entire terminal piece.

**The two approaches.** Close the circuit using
the two actual intervals on $f$: one goes from $O$
to $m$ directly, the other from $O$ to $m'$ and then
through $F$ to $m$. Thus the only joins on the
approximants are at $O$ and $m$. In particular a
change of winding parity on a complementary interval
cannot occur at $F$, even if an additional time
visits it.

The axis meets this circuit only at $O,F$, with the
arc across $F$ transverse to the axis. Between them
the winding is odd. Near $O$ the odd side is the
complement of the closed downward sector, so every
nearby off-circuit position on the walk is on the
odd side by the assumed sector exclusion. Near $m$
the odd side is exactly the graph interior of $T$,
as seen first near $F$ and then by propagation along
the clean arc just proved. This is the side above
$T$ in physical coordinates.

From each of the two designated times at $O$ go
along the complementary side up to the designated
supported position on that side. The two resulting
portions are disjoint in time except possibly at
their final time, as in AB2. Each reaches a position
of even parity: at the ordinary end the two supported
positions are on the axis, one strictly higher than
$U$ in physical coordinates, the other at most
$b<r$. Both are outside. Use the winding comparison
of AB2. The odd and even off-circuit times have
dense union on each portion, and their closures can
meet only at a join, necessarily $m$ by the sector
exclusion at $O$. In particular the first hit of
$m$ is approached on the odd side, in the sense
that every sufficiently near preceding off-circuit
position is odd. Indeed on any compact interval
before the first hit the two closures are disjoint.
There are also even off-circuit positions tending
to $m$ since the two closures must meet between the
start and the end.

These first hits therefore supply **two distinct
additional time sides** at $m$ in the closed graph
interior, each avoiding $m$ until its hit, and
there are exterior positions approaching $m$.
This contradicts AB1.

### AB4. Isolated sources without exterior positions

Return to the split $m$ of AA. Suppose no strict exterior
walk positions approach $m$. Then the walk near $m$ consists
exactly of the four half-germs $T_\pm,(L_*)_\pm$, each used
once. This conclusion does not require that the upper-width
half of $T$ originally be given on $f$, as long as both
punctured halves are present in $K$.

**First a strengthening of AB1.** $N$ and either half of
the leaf are **never** simultaneously available on the
interior side, even just as geometric arcs, when both
halves of $T$ are in $K$. For the positive leaf use
the last test of AB1 also at $d=0$, with $X=T(v)$
for $v<0$. It gives
$$
             n\sim4av^2,\qquad q\sim-4a^2 v^3,
             \qquad q+j(n)-v\sim-v .
$$
All four parameters vary analytically with nonzero
derivatives for small negative $v$. The degree is
simple by the same triangular calculation, so C,
Appendix T1 gives the contradiction directly. Reflect
for the negative leaf.

**Germs.** We first bound the number of initial time sides off
$f^{-1}(m)$, using short intervals in a small box.
Off $T,N,L_*$ $\xi$ is locally constant by AA3.
On a connected interval off $T\cup L_*$ the same follows
even including $N$, by continuity. To classify a time
side without assuming prior use of the graphs, fix one
sign of $\xi$ attained arbitrarily close to its start.
For every compact interval of intervening levels the two
closed images on $T,L_*$ together cover that interval,
since they cover all but countably many levels. In
particular this side contains a subinterval of $T$ or
$L_*$ on that sign. To count the sides it is enough to
observe that at most two distinct initial sides can attain
that sign. Three would force a common interval on one
support by the Baire argument of AA5. A side identically
at $\xi=0$ uses $N$, possible at most once.

There are therefore only finitely many visits, by first
counting the components off the closed set of visits.
At each end of each such component use disjoint short
time portions; absence of pauses then gives the claim.
There are at least four sides in total, since $m$ is
repeated. If $N$ is used initially, at least two
other sides attain the same sign of $\xi$. On a common
closed interval of levels between zero and a small
nonzero value attained by both, each ordinary level
must be represented both on $T$ and on the leaf.
For precision, the levels on $T$ common to the two
traces form a closed nowhere dense set by no common
arcs, and one may omit this set and countably many
exceptional levels. By closure the leaf occurs over
the whole interval. This contradicts the strengthening
of AB1. Thus exactly two sides reach each sign, with
no side reaching both. There is no interior visit to
$N$ in these short intervals: a component off the two
graphs at level zero would have to go back to $m$. The same argument shows that
both graphs on each sign occur in the two traces.

To see the assignment of these two graphs to the two
time sides, take a short window on their common sign.
An open component off $T\cup L_*$ has constant $\xi$,
and if both ends are in the window it joins the two
graphs. It cannot return on the same level graph by
absence of repeated arcs. A switch of which side uses
which graph at a nonzero level would require both
sides to traverse that same level, also impossible.
Here is a precise way to handle all switches. On every
compact inner range of levels, there are only finitely
many complete joining portions of the two time sides:
each has diameter bounded below by the separation of
the two graphs at those levels. Shrink the overall
range first to avoid the two terminal time edges of
the chosen portions. Along either side each join is
then isolated in time from other joins nearby and
has graph intervals on its two sides. On a range of
levels free of joins, whichever graph a passage uses
it must follow injectively to the edges of the range.
Both sides traverse that range, hence they use different
graphs throughout. Across a join level, at least one
of the two sides has no join at this level, since a
join would cover the whole intervening level arc.
That side must use the same graph on both sides of
the level, by taking a subpassage between the nearby
edges. Thus the assignment cannot switch, even as
levels decrease to zero. A join would now require
the same side to use the other graph, impossible.
This proves the four-germ assertion.

**Signs.** There is no line reflection through $m$
taking any of these germs to another. The curvature
magnitudes at $m$ distinguish the two supports.
A reflection interchanging the two halves of one
would use its normal at $m$, impossible since the
cubic coefficients in tangent coordinates are $b$
and $7b$, both nonzero. A symmetry preserving one
half alone would have to fix that nonlinear arc
pointwise by strict increase of radius. In particular
this center cannot receive a nontrivial ordinary
or cap passage, which would give a line-reflected
pair of departing germs. Ordinary same-center
comparisons, if any, are stationary in the short
visits and interpolate the long pair in $\Sigma$.
No supported comparison needs consideration since
there is no ray.

Every nearby position of the walk except $m$ has a
unique visit by the four-germ description and
compactness in time. Consequently no other center
of a nonfull state can approach $m$. Further there
is no nonzero point-reflected pair sufficiently
near $m$, so the nontotal fiber at $m$ is compact
and clopen even in the whole degeneracy set. It
can be changed without any thickening in the center.
For one given outgoing cap to an ordinary end,
all the possible source data at $m$ use this
one conic by AA2. The data of O §51 are unique
except possibly for the upper long time. Its
compact family of possible choices admits every
continuous sign prescription respecting cyclic
shift, by O §53: no long component can reach
$E^2$. There is no need for a sign comparison
at another center accumulating here. In this
statement the change is made subject to the same
conventions on comparisons and intervening
components of $\mathcal D$ as in AA8.

### AB5. A conic comparison across a missing crossing

Use the extra residual choices in O §55, so that **both**
punctured sides of the conic have genuine traversals locally.
The next assertion is valid also without any cap data.
In a small tangent neighborhood of zero, if each punctured
point of $T$ has a genuine crossing on the conic, the conclusion
of O §21 on exterior excursions holds **across zero itself**.
In particular zero need not have any genuine through crossing.

Here is the required estimate with the issue at zero made
explicit. Let $F$ be the tangent graph, $F(0)=F'(0)=0$,
$0<F''<M_0$, and $M>4M_0+1$. Shrink the window so that
$M|u-x|<1/100$ throughout and $\sup |F'|<1/100$, with the
reserve of domain of O §21. Use
$$
             X=(x,F(x)-D),\qquad x>0,\quad D>0
$$
as a pin in $K$ and let $Y=(u,F(u)-h)$ move on an
exterior portion of $f$ from a position on $T$ or on a
genuine passage with the same description. Suppose
$u\le v<x-20D$ up to a first hit at $v\ge0$. Then at
that hit
$$
                        h\le D+M(x-v)^2.                     \tag{AB1}
$$
In fact the corresponding estimate holds up to any time
with $u\le x-20D$ on the preceding interval, taking
$D<x/20$. One can trim to strict margins.

If it failed stop first at $h=D+M(x-u)^2$. Use
$A=T(u+w), B=T(x+w)$, the pair equation $X+A=Y+B$,
and $|B-X|=|Y-X|$, taking $w$ between $(x-u)/2$
and $2(x-u)$. As in O §21 the length equation is simple
with a unique root there and the remaining residual
$$
      D-h+F(x+w)-F(x)-F(u+w)+F(u)
$$
has opposite strict signs at the ends. At a solution
the area is positive by $D>0$ and $x+w>u$. The only
possible missing conic crossing is $A=0$. That would
give $u<0$, $Y=X-B$ and $|Y|=|B|$, hence
$$
     0=x^2-2x(x-u)+ y_X^2-2y_X F(x-u)<0,
$$
since $|y_X|<x/10$ and $0<F(x-u)\le(x-u)/100$.
Thus one can excise to compact punctured ranges before
using the conic crossings. Chains of genuine intervals
use the generic nonlinear joins in O §23 at (27).
The odd test is impossible as in O §21: $X$ is off the
conic, and the same length separation and residual signs
persist through a short genuine pin displacement at $X$.
The argument works for $Y$ with backtracking as well.

For a passage between two distinct contacts outside $T$
apart from its ends, orient the tangent and the passage
to have consecutive end abscissas $a_0<b_0$ with $b_0>0$.
Choose $\max(a_0,0)<z<b_0$ and put
$\delta=(b_0-z)/n$. At the first hit of $b_0-\delta$
from the $a_0$ end the depth is at most $M\delta^2$,
by pins tending to $T(b_0)$ from the exterior part.
Inductively the depth at the first hit of $b_0-j\delta$
is at most $jM\delta^2$, using the preceding hit as pin
in (AB1). Indeed $20nM\delta^2<\delta$. This contradicts
strict exteriority at the first hit of $z$, as $n\to\infty$.

For $f$, an excursion in the strict interior cannot join
two distinct contacts either: by T3 all its positions
are on $N,L_*$ and those graphs meet $T$ only at zero.
Thus the image of any small passage between contacts
contains the entire intervening conic interval, by
replacing each gap by its common end value as in O §21.
This includes contacts on different sides of zero.

In the split setting this last observation can also be
used with the specification of the time windows in O §51.
A small passage starting at $m$ and reaching a punctured
contact contains the whole intervening arc, so cannot
lie on a time side separate from the specified window
supplying that half of the conic. For a half originally
given only in the window lift, use W §4 as in O §51:
any such other passage would give a common free subarc
at a sufficiently late fixed stage.

### AB6. An interior leaf with exterior approaches

Use the split setting with O §55 as in AB5. If there
are exterior walk positions approaching $m$, and a
strict interior leaf half $L_*$ in the walk from $m$,
**all continuous changes at the source tuples of O §53
can again be made, independently of other centers**.
It suffices also that there are walk positions approaching
$m$ on this leaf. Indeed sufficiently close to zero
the strict interior positions are on the three
separated punctured germs $N,(L_*)_\pm$ by T3. In
a small angular neighborhood of any one punctured germ
it is the only possible walk trace in that strict interior
sector. A time component approaching zero supplies its
germ or must turn back on an injective arc. Uniform
continuity and compactness of the time circle give a
whole germ from any such approaching positions.

Reverse the tangent coordinate as needed so that the
available leaf is positive. The dual germ $N$ is absent
by AB4. Even a geometric interval on the other leaf
starting at zero would rule out all exterior approaches
by the two signs of AB1 when the leaf is on the walk.
The first two tests of AB1 on the positive leaf alone
exclude **every** exterior walk position near zero
with $x\ge0$, and give $|y|=O(x^2)$ at all remaining
exterior positions. These tests also work if the
upper-width conic interval is given just by the
punctured genuine passages: for each of the simple
roots use a single genuine crossing at each punctured
conic position, W on the leaf and the same argument
as AB1. Hence all walk positions near zero satisfy
$|y|\le Cx^2$, and those with $x>0$ are on the two
arcs $T,L_*$ exclusively.

#### A paired visit

The two positive arcs are precisely the two sides
of **one** visit $i$ of $m$. To see this, suppose a
small passage through zero goes from either positive
arc to negative abscissa. Use a fixed small positive
pin $X=(x,H(x))$ on the leaf. Write $(u,v)$ for
the position on that passage and use the other two
positions $T(p)$ and $T(x+p-u)$. For $u=v=0$ we
have a solution at $p=x+O(x^3)$ by the very definition
of the leaf. Use the equation
$$
   (x-u)^2+(H(x)-v)^2=(p-u)^2+(F(p)-v)^2
$$
to solve for $p$. Its derivative in $p$ is nonzero
and $p_u=O(x^2)$, $p_v=O(x)$ at this base point.
The ordinate equation is
$$
              v+F(x+p-u)-H(x)-F(p)=0 .
$$
At the base point its derivatives in $u,v$ after
elimination are $-4ax+O(x^2)$ and $1+O(x^2)$.
Since $v=O(u^2)$ on the walk, this gives opposite
strict signs on the two time ends sufficiently
close to zero, at fixed $x$. Both conic contacts
are punctured and both diagonals are separated.
This is the impossible odd test of AA4, using genuine
crossings for the conic at the two contacts and W
on the small passage. The degree persists through
a short displacement of the pin.

Now take the visit traversing the positive leaf.
There is no negative abscissa on a sufficiently
short portion on the other side. It must use the
positive conic arc, since the two arcs are separated
off zero, the leaf cannot repeat and there are no
pauses. For example, any component of nonzero
abscissas on this side would have to extend to
the chosen window edge, by injectivity on either
arc. This proves the assertion. The visit $i$ is
one of the two prescribed short times by O §51
and W §4. All nearby times except $i$ itself on
this window give positions with **unique** visits
on the entire walk. Indeed any other visit to one
of the punctured graph intervals would traverse an
overlapping open subarc.

#### Isolation of the prescription

A line reflection matching one time side of $i$
to another germ through $m$ would have to take the
tangent to itself, since all positions are in
the quadratic band. A match with another positive
germ is impossible by curvature or absence of
repeated arcs. A match with a negative one must
use reflection in the normal. For the conic half
this is excluded by O §56. For the leaf the reflection
lies strictly inside $T$ but on none of the allowed
leaves: the two cubics have opposite nonzero coefficients
in that coordinate. There is also no straight ray
of $f$ at $m$, by the band and AA5.

No point-reflected match at $m$ is possible **at all**.
By AA6 the only remaining possibility is the positive
conic half and its negative, since the other conic
half would need an exterior point of positive
abscissa. Here is a test excluding this last pair.
Use short positions on $T,-T$ at abscissas
$-x\pm x^3 z$ and long positions on $L_*,-T$ at
abscissas $x(r_0-1),-x(r_0+1)$, for $x>0$.
The leading ordinate equation after division by
$ax^2$ is
$$
                   3(r_0-1)^2-(1+r_0)^2=0 .
$$
It has a simple root at $r_0=2+\sqrt3$.
As in AA6 the perpendicularity equation after
division by $x^4$ has a nonzero linear coefficient
in $z$. Thus an analytic family of positive area
exists with all four parameters varying, impossible
by C, Appendix T1.

Consequently the attached value of O §53 is absent.
Choose the clopen set $G$ of long pairs in that
section realizing the prescribed continuous
change, with $G$ disjoint from $E^2$. Reverse
signs precisely at nontotal states of this center
where the long pair belongs to $G$ **and** the
short pair includes $i$. This defines a clopen
change on the whole degeneracy set, not just its
fiber. Indeed $i$ is isolated in $E$, and nearby
nontotal states must still have this center if
one short time is near $i$, by uniqueness of the
punctured visits. Here the two short times at a
nontotal state are necessarily distinct. Total
states are avoided by compactness and the long-pair
restriction.

The change is constant on components. Ordinary
same-center comparisons preserve $G$ by interpolation,
and cannot move a short time away from $i$ since this
would give a reflected match there. No incoming
ordinary end can involve this short time for the
same reason. There is no supported comparison
requiring a ray, and any outgoing cap data with
this center are precisely those of the prescribed
family by AA2 and O §51. This proves the asserted
independence.

### AB7. If the inward normal branch is present

Again take the split hypotheses with O §55. Suppose
a punctured inward interval of $N$ from $m$ is present
in $K$, not necessarily on the walk. Then locally the
walk uses a subset of just the following five analytic
half-germs, in tangent coordinates:
$$
                 T_\pm,\qquad N_+,\quad N_-,\quad -N_+ .
$$
Here $N_\pm$ means positive and negative ordinate
respectively, whereas the minus in front means point
reflection at zero. In particular the walk uses
exactly four halves once each and no other nonfull
center approaches $m$. Except possibly if
$t/s=\sqrt2-1$, there is no line-reflected match
of germs at $m$ and the source prescriptions of O §53
are independent of other centers.

**The strict exterior lies below the horizontal.**
We have $N=(j(n),n)$ with $j(n)=O(n^2)$ analytic.
By T3 every punctured interior position of $K$ near
zero is on $N$ or $L_*$. The inward interval of $N$
therefore has genuine traversals at every inner point,
by separation and first exit. No leaf half is on
the walk by AB4.

Suppose $X=(x,y)$ is an exterior pin with
$0\le y<F(x)$, reversing the first coordinate so
$x>0$. Use $Y=N(n)$, $P=T(x-w)$, $A=T(j(n)-w)$
and $X+A=Y+P$. Solve $|X-P|=|X-Y|$ for
$w=x+O(x^3)$, simple, on $0\le n\le4ax^2$.
The ordinate residual
$$
           y+F(j(n)-w)-n-F(x-w)
$$
is positive at zero and negative at the upper end.
The contact $A$ stays punctured. A root with $P=0$
would give $X+A=Y$ with $X-A$ perpendicular to $Y$,
so $X$ would lie on $T$. Indeed in original coordinates
$\nabla Q((m+Y)/2)$ is parallel to $Y-m$ since
$D(Y)=D(m)$, for $Q(z)=z_1^2-z_2^2$ and $D(z)=z_1z_2$.
Thus the difference of the quadratic on $X,A$ is
zero. This contradicts strict exteriority. Excise
to punctured crossings; the opposite pairs are
separated since $X$ is exterior and $Y$ interior.
All three slots are genuine, the required contradiction.

**An exact test at a depth.** On exterior positions use
$X=(x,-v)$, $Y=(u,-w)$, with $v>0$. Allow also $Y$
in the inward normal arc or at zero. For
$$
      X+N(n)=Y+T(q),\qquad
      q=x-u+j(n),\qquad n=v-w+F(q),
$$
the last two equations solve uniquely and smoothly
near zero with invertible derivative. Put
$$
         R(Y)=(X-N(n))\cdot(Y-T(q)),\qquad
         R(0)=|N(n_0)|^2-|X|^2
$$
where $n_0$ is the value at $Y=0$.
There is no exterior $X$ with $R(0)>0$.
Indeed $R(0)>0$ implies $|x|=O(v^2)$ by the equations.
For detail $n_0=v+O(x^2+v^4)$, and
$x^2<2vF(q_0)+F(q_0)^2+j(n_0)^2$ allows absorption.
Take $Y=N(h)$ from $h=0$ to $h=v$. Here $n\ge v+h$,
$q=O(v^2)$, and the final residual is
$-3v^2+O(v^3)<0$. At a zero $T(q)$ cannot be zero:
otherwise $n=v+h$, $x=j(h)-j(v+h)$ and
$|X|=|N(v+h)|$ would give
$$
          2vh+h^2=j(h)^2-2j(v+h)j(h)=O(h^2v^2),
$$
impossible. Excise, using the three genuine slots,
and positive lengths by the distinct supports.
This proves $R(0)\le0$.

Now take a short exterior interval of the walk
from zero. If $X$ is the first hit of depth $v>0$
on that interval, **$R(0)=0$**. Otherwise
$R(0)<0$. Vary $Y$ from zero to that first hit.
At the end $q=n=0$ and $R(X)=|X|^2>0$.
Trim at both ends, retaining strict signs and
$0<w<v$ on the closed interval. Hence $n>0$
throughout. At any zero with $q=0$ one would have
$n=v-w<v\le n_0$ and
$$
                |X|=|N(n)|\le |N(n_0)|<|X|,
$$
impossible. The area is positive by separation
of $X$ from the inward arc and of $Y$ from $T$.

This odd test is impossible also with W at $Y$.
Both nonlinear slots are on true punctured crossings,
indeed on pure arcs. On $T$ this follows because its
punctured ordinate is strictly positive and strict
exterior pins with nonnegative ordinate have already
been excluded throughout $K$. Thus a single genuine
passage across any compact punctured interval suffices.
Vary the pin a little through a short genuine passage,
retaining all margins. At fixed stage the only gate
is on $Y$. A principal motion there would require
motion on $T$ opposite a position off that conic.
The fixed-opposite-pair alternative needs a nonlinear
slot to move on a line. A tangent-gate part at $Y$
has its opposite on $T$ and hence cannot move that
opposite on the gate line; if fixed the $N$ contact
would move on a line instead. Thus G §5 permits no
spanning motion.

The identity $R(0)=0$ says exactly that the position
is on one of the two germs $N_-$ or $-N_+$.
If $q_0=0$, then $X=-N(v)$. Otherwise $X,N(n_0)$
are opposite with the other pair $0,T(q_0)$,
allowing a zero length for the first pair.
Consequently $D(X)=D(N(n_0))$ in the original
coordinates, by the same two quadratics as above
with roles interchanged: the gradient of $D$ at
the common midpoint is parallel to $T(q_0)-m$.
Thus $X$ is on $N_-$.

In particular every first hit on this arm has
$|x|=O(v^2)$. The same identity holds at **any**
position of depth $v$ on the arm with $|x|\le v/2$.
Use the passage to the first hit as $Y$ again.
Its last abscissa is $O(v^2)$, so now $n=O(v^2)$
and $q=x+O(v^2)$ at that end, giving
$R(Y)=v^2-x^2+O(v^3)>0$. The argument is unchanged.
By continuity the arm cannot leave this range:
it contains a first hit, and at $|x|=v/2$ the
identity already forces $|x|=O(v^2)$.

**Local structure.** Each initial side from $m$
avoiding $m$ thereafter must use one of the five
listed germs. Indeed punctured conic contacts are
pure, and the strict interior permits just $N_+$
since no leaf can start at zero. The strict exterior
was treated above. Each analytic half is used
at most once by absence of repeated arcs. Counting
components off the visit set as in AB4 bounds the
number of visits by two. There are two by the split
hypothesis, so exactly four distinct time sides.
Compactness in time now gives the asserted local
description of $f$.

In fact the two exterior germs are mutually exclusive.
Once a first-hit passage to every sufficiently small
depth is available, the argument for $|x|\le v/2$
works for **any pin in $K$** in that cone, using
the same walk passage to the first hit. Thus a
punctured $N_-$ germ, if present on $f$, is pure
throughout a short interval, just like $N_+$.
Use $N$ as base conic with these two genuine
punctured sides. Its inward normal branch is one
half of $T$, available in $K$. The test just proved
applies with these roles exchanged. It forbids
the walk half $-N_+$: relative to the base $N$
it is exterior, tangent at $m$, whereas a strict
exterior departure would have to be normal.
The first-hit test uses only the genuine punctured
crossings and the inward normal branch, not the
split hypothesis or the count of visits. Thus the
four walk germs are $T_\pm,N_+$ and exactly one of
$N_-,-N_+$.

No two of these germs match by a line reflection
through $m$, except possibly between conics of
the same scale. Within one support a reflection
would be a symmetry in a line through a nonvertex
of that rectangular hyperbola. Between $N,-N$ one
can compose with point reflection to reach the same
contradiction. Equality of scales for $T,N$ requires
$r^2=2st$, i.e. $t/s=\sqrt2-1$. Without this equality
all source prescriptions of O §53 can therefore
be made independently. Use the combination there
with AA8 if a long pair attaches. There is no ray
or incoming comparison and the entire nonfull fiber
is separated from those of other centers.

### AB8. A second crossing at a split with two exterior sides

Here is a local test for a further split near a given
punctured conic. It is also useful with a different
source of the first conic. Use a compact, locally
connected collapse and its walk $f$ as above.

* $X$ is a split with punctured genuine conic sides
  $S(q)$, $S(0)=X$, in the setting of O §55. Assume
  no strictly interior walk positions for $S$ approach
  $X$. In particular there are at least two disjoint
  initial time sides from $X$ in the strict exterior
  of $S$.
* $P(p)$ is a genuine nonlinear conic passage through
  $P_0=P(0)\ne X$. Write $Y_0=2X-P_0$ and $d=Y_0-P_0$.
  The position $Y_0$ is off the supporting conic of
  $P$. Assume
  $$
                      d\cdot P'(0)\ne0,\qquad
                      d\cdot S'(0)\ne0.                     \tag{AB2}
  $$
  All the conics here are rectangular hyperbolas.
* There are walk passages in arbitrarily small
  neighborhoods of $Y_0$ crossing from one strict
  side of $2X-P$ to the other.

**These hypotheses are incompatible.** For the first
item one can use AB5. On an initial side leaving $X$,
a contact with a punctured position forces the whole
conic arc from $X$ to that position. Hence at most
two initial sides can have arbitrarily early conic
contacts. Count initial sides as in AB4, taking short
portions off the visit set on both ends of its open
complementary intervals. A repeated position has at
least four such sides since there are no pauses.

Use $Z$ on a short exterior side starting at $X$, and
$Y$ on the indicated crossing near $Y_0$. For
$$
       Z+S(q)=Y+P(p),\qquad
                (Z-S(q))\cdot(Y-P(p))=0
$$
solve the component of midpoint in direction $P'(0)$
and perpendicularity for $p,q$. At $(Z,Y)=(X,Y_0)$
the derivative matrix is triangular and invertible
by (AB2). Write $R(Z,Y)$ for the remaining component
of $Z+S(q)-Y-P(p)$, using a unit normal to $P$.
At $Z=X$ one has $q=0$ identically and $R$ crosses
sign precisely at the reflected conic. Shorten all
windows so the eliminations are regular there.

#### A weak sign on rectangles

At a root with $q\ne0$ both diagonals are separated:
$Z$ is exterior to $S$, $Y$ off the conic of $P$.
On any open parameter rectangle missing
$$
                     E_*=\{R=0,\ q=0\}
$$
the function $R$ has at most one strict sign. First,
one cannot have both signs on a single row or column
in this rectangle. With one of $Z,Y$ held fixed use
the strict witnesses in the other variable. The two
eliminations give odd degree, with all zeros staying
on punctured $S$. Excise into genuine conic windows,
using generic joins if necessary. The degree persists
under a small pin displacement through a genuine
passage. Use W on the remaining variable. This is
the impossible test of AA4 with genuine conic targets,
whose proof allows two different supports when **both**
opposite positions are off their respective supports.
Indeed the sole walk gate cannot give a principal
motion with a conic contact moving opposite a position
off its conic. The length and tangent alternatives
also require a conic slot to move on a line. The
generic joins are handled as in AA6.

Second, no open subrectangle has $R=0$ throughout.
Otherwise fix $Z$ there. As $Y$ varies, $q$ must
vary: with $q$ fixed, the position $P$ lies on a
fixed line by the two equations, so has only finitely
many choices. Now take a short $Y$ interval supplying
an interval of $q$ values and a small $Z$ interval
retaining a common inner interval of them. One
can work inside free Lipschitz patches of $Z,Y$
by C and first exit, taking the $Y$ interval in
such a patch before selecting the common interval.
Thus we have an open rectangle of completable
opposite contacts $Z,S(q)$ on four Lipschitz arcs
with the two lengths bounded below. EP III §1,
“Why a rectangle gives the conics”, forces an
open subarc of $Z$ onto the nonlinear support of
its opposite $S$, impossible. To apply that
argument one may restrict $P,S$ to compact inner
intervals of the chosen supports. Their arcs
are genuine. The independent-tangent pairs have
positive product measure because the $S$ arc is
strictly curved. All contacts stay on separated arcs.

If opposite strict signs occurred in the rectangle,
take two open subrectangles with those signs. A cross
product of their projections must contain a point
with nonzero residual, giving both signs on a row
or column, impossible. The same weak-sign assertion
holds on any connected open region missing $E_*$,
by chaining open rectangles with open overlaps.

#### An entire trace on the earlier passage

Fix a sufficiently small crossing at $Y_0$. At the
two ends the signs are opposite for all sufficiently
short $Z$ arms. For each $Z\ne X$ on either arm at
least one root has $q=0$ by the row assertion.
Consequently every vector $Z-X$ is nearly perpendicular
to $d$. By the second condition of (AB2) this is
a transverse direction to $S$. As all the positions
are exterior, **one and the same** sign $w$ of
the unit perpendicular to $d$ is selected on both arms.
All angle errors can be made as small as needed at
the outset by shrinking the crossing window.

Let $n$ be the chosen unit normal to $P$ at $P_0$.
At $(X,Y_0)$ the derivative of $R$ in $Z$ applied
to $w$ is $n\cdot w\ne0$ by the first condition of
(AB2): the derivative of $q$ there in this direction
vanishes. Therefore on the $Y$ window, at every
$Y$ with $R(X,Y)=0$, the sign of $R(Z,Y)$ on
both short punctured arms is the same strict sign.
Indeed this follows by integration in $Z$ and
continuity of the derivative over the whole window.
Orient the $Y$ passage toward the end with opposite
sign and start it at the **last** zero of $R(X,Y)$
before this end. Write $[s_0,s_1]$ for this interval.
On the two $s$ faces the residual now has opposite
strict signs for all short punctured $Z$ times.

On one such arm use every time in $[u_0,u_1]$
from a small positive parameter to a fixed positive
one, measuring from the start at zero. In this
closed time rectangle the compact set $E_*$
has a connected subset meeting both $u$ faces.
Indeed it separates the two $s$ faces by the
weak-sign assertion (a path could also be pushed
slightly into the rectangle by clearance). Apply
the rectangle crossing principle. Let $u_0$ tend
to zero, taking a connected Hausdorff limit. At
$u=0$ the only available $s$ is $s_0$, while
at $u=u_1$ the $s$ coordinate is different by the
strict face sign. Thus the projection to the $Y$
time interval contains an initial nontrivial
interval from $s_0$. This holds on **each** $Z$ arm.

For every $Y$ on the common initial interval the
position $Z$ at $q=0$ is unique. In fact
$$
         |P(p)-X|^2=|Y-X|^2,\qquad Z=Y+P(p)-X ,
$$
and the left side is strictly monotone in $p$ by
(AB2). These positions vary continuously, starting
at $X$ and taking a different value for every
$s>s_0$ since $R(X,Y)$ is then nonzero. The two
disjoint arms therefore contain a common nontrivial
continuum, contrary to the free arc and unique
visit property of C. This proves the test.

### AB9. A parabolic divider of two tangential passages

We record a version of the doubling comparison of O §26
without any graph hypothesis. Work at zero with two
disjoint open time intervals of $f$ leaving zero and
having limiting direction the positive horizontal.
Suppose also that a smooth nonlinear rectangular
hyperbola $S$ through zero, transverse to the
horizontal, has genuine crossings about all sufficiently
close punctured positions on both sides. Then the two
passages **cannot be divided by a graph**
$$
                        y=cx^2+o(x^2),\qquad c\ne0.
$$
First require that the two punctured images be disjoint.
Here one entire punctured passage would have to be
on or above the graph and the other entirely on or
below it sufficiently early. The crossing at zero
on $S$ need not be genuine.

Reverse the vertical coordinate so $c>0$. Call the
upper passage $V$ and the lower $W$. Fix a small
constant $\epsilon>0$. On short portions, including
all points used below, both ordinates have absolute
value at most $\epsilon x$ and
$$
             y_V\ge .9 c x^2,\qquad y_W\le 1.1 c x^2 .
$$
We prove growth under doubling. Suppose a point
$X=(x,y)$ of $V$ with $x\le R/2.02$ satisfies
$y<C' x^2$, where $y_V\ge Cx^2$ up to abscissa $R$,
$C\ge .9c$ and
$$
                    C'=2.4C .
$$
Take $A$ on $W$ close to abscissa $x$, $B$ on $V$
close to $2x$, and $Y$ on $S$ close to zero. We use
$$
              X+A=B+Y,\qquad |A-Y|^2=|X-Y|^2.
$$
As in O §26 the count is odd on a sufficiently small
fixed scaled box. Indeed at scale $x$ with the limiting
straight rays the solution has $A=(1,0)$, $B=(2,0)$,
$Y=0$. Horizontal midpoint and the length equation
have independent derivatives in the two horizontal
positions, and $S$ is transverse. Use walk passages
of $A,B$ between bracketing abscissas, trimmed to
stay in their respective bands, then straighten with
strict margins. Use enough reserve to have
$$
         .98 x < A_x < 1.02 x,\qquad 1.98 x < B_x < 2.02 x
$$
at solutions. Any sufficiently small $R$ can be used,
taking the initial passages up to a fixed first hit
beyond $R$ and interpreting lower bounds up to a
given abscissa throughout these same passages.

There is no solution with $Y=0$, since then
$$
             y=B_y-A_y\ge (1.98^2 C-1.1(1.02)^2 c)x^2 > C'x^2 .
$$
For a pin with $X\notin W$ in these test windows
both diagonals are separated. Excising to punctured
ranges of $S$ and using W for the other slots gives
the fixed-line conclusion in O §26. In detail, the
odd count persists on a short closed pin interval.
Use genuine passages for $S$, with generic joins.
Its opposite $B$ is off $S$, so there is no principal
motion; its moving or generically gated conic slot
would require the opposite on that conic. In a fixed
direction the line of $XA$ is fixed. A gate there
fixes the line; a gate at $B$ fixes $Y$ up to finite
intersection with $S$ and hence fixes the line
up to finitely many choices. A generic conic gate
alone cannot move $B$. This gives one line on a
connected spanning family, as in O §26. Passing to
the limit, the whole pin interval lies on a line
arbitrarily close to vertical since $B-Y$ is nearly
horizontal. One may take the line direction to
have vertical component of magnitude at least $.9$
and horizontal component at most $.1$.

It follows that $y_V\ge C'x^2$ throughout for
$x\le R/2.2$. Indeed $CR\le\epsilon$ by the point at
$R$, so the new parabola still has small slope. Each
component below it with $0<x<R/2.02$ is an injective
interval on a single steep line, by the local conclusion
and no pauses or repeated arcs. It cannot approach zero
or have both ends on the new parabola. Thus one end
reaches the outer boundary. It cannot reach $x\le R/2.2$
since $|y|\le\epsilon x$ along such a steep line.
Iterate with $R$ divided by $2.2$ and $C$ multiplied
by $2.4$ at each step. This contradicts $CR\le\epsilon$.

Here is a useful variant allowing contact. Suppose the
divider is smooth with slope tending to zero, and near
each contact $P\ne0$ there are positions of $f$ tending
to $P$ in directions within five degrees of horizontal.
Then again the two passages cannot exist. Indeed take
the first strict low band $y<2.4(.9c)x^2$ at any such
contact, sufficiently near zero. On every open part
of $V$ off the image of $W$ in this band the fixed-line
argument still applies. A sufficiently small time
interval through the contact is in the strict band.
No component off the other image can have both ends
on that image in this window, since both ends would
be on the divider and this would be an injective steep
line segment. There is no interval of common image,
by the free arc property. Thus there are two distinct
steep upward rays on $V$ from this contact. They
preclude the stated near-horizontal approach by the
two-ray test in Steps, “Straight arms at a center”.
In its coordinates the near-horizontal direction
can be written $u e-v e'$ for the two unit directions
$e,e'$ interchanged if necessary, with $u,v>0$
and $u/v<2e\cdot e'$ by the small angular bounds.
This eliminates all such contacts, reducing to the
disjoint case.

### AB10. At the normal to the older conic

One can drop the first inequality of (AB2) when
the older contact $P_0$ is the strict convex foot
described next. Thus let $X=0$, put
$$
       P(a)=(a,h+F(a)),\qquad F(a)=\kappa a^2+O(a^3),
       \quad h>0,\quad 0<2h\kappa<1 .
$$
We write the expansion in these new coordinates, so
$Y_0=(0,-h)$. Retain the split and the two exterior
time sides, the crossings at $Y_0$ and the second
inequality in (AB2). These assumptions are again
incompatible.

Use $Z=(z,v)$ for an exterior position, $Y=(u,-h+\eta)$
on a crossing, and the two eliminations of AB8 with
the residual $R$ in the upward direction. Both the
eliminations and the weak-sign argument used there
required only $d\cdot S'(0)\ne0$. Thus for every
sufficiently early $Z$ some root has $q=0$, for
each sufficiently small fixed crossing. Consequently
both exterior sides have limiting direction horizontal,
with the same sign by exteriority and transversality
of $S$; take $z>0$. Retain sufficiently short time
intervals not visiting zero again. At $q=0$ one has
$$
   Z=Y+P(a),\qquad |P(a)|^2=|Y|^2,\qquad
                          |Z|^2=2Z\cdot P(a).                \tag{AB3}
$$
These equations are equivalent to the original three
equations at $q=0$. For each punctured $Z$ in the
two arms there is **at most one** such $Y$, since
$Z\cdot P'(a)>0$. But a given $Y$ can have two
positions $Z$, because of the minimum of $|P(a)|$
at the normal foot. This is the extra case to handle.

Here are the needed expansions. Write
$\mu=1/(2h)-\kappa>0$. For $v,\eta$ of order
two in $z,u$, the residual is
$$
        R=2v+\mu z^2-2\mu zu-\eta-\kappa u^2+O(3).
$$
Indeed, writing $S=(S_x,S_y)$, midpoint gives
$a=z+S_x-u$. Perpendicularity gives
$S_y=v+z(z-2u)/(2h)+O(3)$ and $S_x=O(2)$.
Thus $R=0$ is a graph $v=g_Y(z)$ with positive
derivative of $R$ in $v$. The graph at $Y_0$ is
$$
                  v=g_0(z)=-\tfrac12\mu z^2+O(z^3).
$$
The family of local graphs is analytic and distinct
for distinct $Y$. Indeed at the base the derivative
of $g_Y(0)$ in $\eta$ is $1/2$, its derivative in $u$
is zero, and the derivative of $g_Y'(0)$ in $u$ is
$\mu$. Hence the map to these two graph coefficients
is locally invertible.

#### Two branches must be used

On each short punctured arm $R(Z,Y_0)$ has a single
weak sign by AB8, since (AB3) at $Y_0$ allows only
$Z=0$. To use the weak-sign conclusion here, if needed
first choose a crossing interval containing $Y_0$.
Such intervals exist: a sufficiently small crossing
containing no $Y_0$ would still have to supply (AB3)
for arbitrarily early $Z$. Passing to a limit and
using the horizontal direction shows that $P(a)$
must be vertical and $Y=Y_0$, impossible.

If one arm lies on $g_0$ initially, or the signs
are opposite, the two arms are divided by $g_0$.
In the first case use AB9 also at any contacts,
since the arm on the graph supplies near-horizontal
directions. In the opposite strict-sign case there
is at most one contact sufficiently near zero. In
fact it must be on $g_0$, and at its position
$Z\ne0$ we must have $R(Z,Y)=0$ on a nontrivial
interval of the crossing through $Y_0$. To see this,
fix one time over $Y_0$ and use compact punctured
arm intervals from the proposed contact to a strict
witness on each arm. There are no (AB3) solutions
on their product with that one time, so also none
on their products with a sufficiently small common
time neighborhood. The two opposite weak signs now
hold there by AB8. But for two different contacts
the two zero curves in the $Y$ plane through $Y_0$
would have different tangents, impossible on a
shared nonconstant interval. Indeed along $Z=(z,g_0(z))$
the ratio $R_u/R_\eta$ there is analytic in $z$ with
derivative $2\mu$ at zero. Thus after shortening,
the opposite-sign case contradicts AB9 too.

The two arms therefore have the same weak sign
$\sigma$ at $Y_0$, with strict witnesses arbitrarily
near zero. Fix one short compact time interval
with the crossing of AB8. Pick an end with strict
sign $-\sigma$ at $Z=0$, and start the $Y$ passage
at the last time over $Y_0$ before that end. Denote
the interval by $[s_0,s_1]$. On $(s_0,s_1]$ the sign
at $Z=0$ is weakly $-\sigma$: any contrary strict
witness would give another crossing missing $Y_0$.
Choose short initial arms with strict witnesses
at their last times for $Y_0$, missing zero off
their starts. Keep the end sign at $s_1$ strict
for all these $Z$.

For each arm we obtain a connected limiting set
of (AB3) solutions spanning it in time, just as in
AB8. Indeed on compact punctured arm intervals ending
at the chosen strict witness the $s_0$ face misses
$E_*$ and has local weak sign $\sigma$ by the connected
region assertion of AB8. This suffices for the same
separation proof even without strict signs throughout
that face: the two faces have disjoint neighborhoods
of opposite weak signs missing $E_*$. On taking
the limit toward the initial time the only allowed
$Y$ there is $Y_0$, by the horizontal tangent and
(AB3), so the only initial time is $s_0$.
Consequently the projections onto the $Y$ time axis
contain a **common** initial interval $[s_0,s_*]$,
with $s_*>s_0$. At each $s>s_0$ there both arms
supply nonzero positions in (AB3). Conversely each
sufficiently early punctured arm position occurs
with some such time, since all these times tend to
$s_0$ at the start, by the same compactness argument.

There must be two distinct positive-abscissa choices
in (AB3) for an open dense set of these $Y$ times.
There are at most two choices, the two signs of $a$,
by strict convexity of $|P(a)|^2$ near zero.
A common position on an open time interval of
solutions from the two arms is impossible, by
no common arcs. More explicitly, on a closed
subinterval away from $s_0$ all the positions
in the two connected sets have abscissas bounded
away from zero. The two ordered roots for $a$
are continuous, allowing equality at $|Y|=h$.
The times when one specified root is used by both
connected sets form a closed nowhere dense set:
a shared interval would give a nonconstant common
continuum, since a fixed punctured $Z$ determines
$Y$. This proves the assertion. At these ordinary
times, for $a_-<0<a_+$, the two abscissas are
$z_-=u+a_->0$ and $z_+=u+a_+$. Hence $u>0$,
$|Y|^2<|P(-u)|^2$ by strict monotonicity on the
negative half, and $R(0,Y)=-\eta-F(-u)<0$.
In particular $\sigma$ is positive.

#### Order of the branches

The smaller abscissa $z_-$ always belongs to the
**same** arm at ordinary times sufficiently near
$s_0$, after discarding a nowhere dense obstruction
as below. This uses the order of the walk in the
simple approximating circuits of W. We give the
details since separation of the two arms as sets
is not assumed.

Take compact initial portions out to a fixed
first hit of $z=b>0$, with $b$ small, strictly
beyond the contacts (AB3) under consideration
on a shorter common $Y$ interval. One can instead
take this first hit inside the two already chosen
arms and shorten the common $Y$ interval further:
all the contacts tend to zero at $s_0$. In the
latter choice the chosen strict witnesses at
$Y_0$ can be kept farther along each arm. For all
$s$ close enough to $s_0$, the parts near the first
hits at $b$ have weak sign positive. Indeed choose
each $b$ hit strictly before the corresponding
witness and connect to it on a compact punctured
interval; on its product with a short $Y$ interval
there is no $E_*$. The weak sign follows from AB8.

Approximate the two arm intervals simultaneously
by disjoint simple arcs, trimming between a small
left level $z=\delta$ and a right level tending to
$b$, with only their ends on these levels. Let
$\delta$ tend to zero in the approximation.
We can take right levels tending to $b$ from
below, so these ends converge to the first hits
of $b$, and take left levels tending to zero slowly
enough that the left ends tend to the original
starts. More precisely use a first right hit and
the last preceding left hit. Every compact inner
part before the first right hit has an abscissa
margin at zero. W gives uniform approximation on
the two intervals, with the same circle order,
so the two simple arcs are disjoint. In a small
rectangle between the two levels, with horizontal
edges away from all the arcs, one is above the
other by Jordan separation. Fix their order by
a subsequence.

Use a dense set of $s$ with $s>s_0$ having the
following properties. Both choices of (AB3)
are present with $0<z_-<z_+<b$. Neither position
is on both arm images in the chosen windows, by
the same closed-set argument as before, now using
the full compact arm images. The graph $g_Y$
contains no open subarc in these images. For
this last condition only countably many different
$Y$ can fail: the graphs are analytic and distinct,
and each arc in $K$ contains an open free patch.
Exclude their closed nowhere dense time fibers
as well. This gives the required density by Baire.

For one of these times $s$ choose
$z_-<z'<z_+$ with $(z',g_Y(z'))$ on neither arm.
The graph passes above both arcs at the left edge
since $R(0,Y)<0$, and weakly below both at the
right edge in the limit. If necessary lower it by
a sufficiently small positive amount at the right
edge, away from $z'$ and the left edge. Use this
modified graph as a test path. Its point at $z'$
is below the simple approximant of the arm
using $z_-$ and above that of the arm using $z_+$.

Here is the crossing justification. On the arm
whose only possible $E_*$ at this $s$ is at $z_+$,
every subinterval confined to $z\le z'$ has only
one weak sign of $R$, by AB8. At each time on
$z=z'$ there is a uniform strict margin in absolute
value. Thus in the approximations the graph from
the left edge to $z'$ crosses this arm evenly:
the endpoints of each portion of the approximating
arm in this left strip have the same sign relative
to the graph. Otherwise pass to limits of its two
end times with opposite strict signs, impossible
on $z\le z'$. This includes the initial end at
the left edge. Intersections may be counted after
arbitrarily small general-position perturbations.
Equivalently use the mod-two intersection number
of the graph segment with the simple arc, computed
by the signs at entrance and exit in the strip.
Hence the point at $z'$ is above this arm. In
the right strip $z\ge z'$ the other arm, using
$z_-$, has the same even-crossing assertion. In
taking limits a possible weak sign at the far
right end is harmless: it is positive in a
relative neighborhood by the strict witness
argument above. The modification at the right
edge can be confined to this neighborhood since
the right endpoint is the first hit. Thus the
point is below that arm. This proves the order
assertion by the fixed order of the two simple
arcs.

For the lower arm, therefore, every sufficiently
early position has $a\ge0$ in (AB3), and for the
upper arm $a\le0$. To see the passage from the
dense set of times, the required choices on the
two respective arms are available at **every**
time in the common inner interval by continuity
of the two roots and compactness of the arm
images. Suppose a sufficiently early pin position
on either arm used a strict opposite branch.
Its partner $Y$ is unique by (AB3), and available
on the common interval. Thus the position also
occurs on the other arm. This would hold on a
whole open arm interval, since the value of $a$
depends continuously on the punctured pin by
$Z\cdot P'(a)>0$. That is impossible.

#### The circle

By (AB3)
$$
                   |Z|^2-2hv=2za+2vF(a).
$$
For $z>0$ the right side has the sign of $a$.
Thus the two arms have the parabolic divider
$$
                   v=h-\sqrt{h^2-z^2}.
$$
For disjoint images this contradicts AB9.
We check the contact argument there as well.
At a sufficiently small punctured common position
the parameter $a$ is zero. As proved in AB9, the
upper arm must have two steep upward straight
rays there, since every part of that arm in the
strict low band off the other image has the
fixed-line conclusion. For every nearby position
on either such ray, the other arm also supplies
the paired position
$$
                Z'=Z+P(a')-P(a),
                \quad |P(a')|=|P(a)|,\quad
                a'=-a+O(a^2)
$$
by availability of the other root on the common
interval. At the contact the differential of this
map is
$$
   \mathrm da=\mathrm dz+\frac{v-h}{z}\,\mathrm dv,
   \qquad
   \mathrm dZ'=\left(-\mathrm dz+
                    2\frac{h-v}{z}\,\mathrm dv,\ \mathrm dv\right).
$$
Thus a steep direction maps to a direction arbitrarily
close to horizontal at small contacts. This provides
exactly the approaching positions used to exclude
such contacts in AB9. After shortening, the disjoint
case applies and proves the claim.

### AB11. At the normal to the split conic

Here is the complementary singular case in AB8.
Retain the split $X$ with no strictly interior
walk approaches and suppose the chord is normal to
$S$, but not to the earlier conic $P$. Write
$$
 \begin{gathered}
        X=0,\quad S(q)=(q,F(q)),\quad
        F(q)=a q^2+b q^3+O(q^4),\quad a>0,\\
        P(p)=(p,h+G(p)),\quad G(0)=0,\quad
        G'(0)=k\ne0,\qquad Y=(u,-h+\eta).
 \end{gathered}
$$
Suppose $h\ne0$ and
$$
       \kappa=1+2ah>0,\qquad
       \kappa+(b/a)hk>0 .                                   \tag{AB4}
$$
In particular these inequalities hold uniformly for
short chords and bounded $a,b/a,k$. Then **on every
sufficiently small walk passage from $Y_0=(0,-h)$**
one has
$$
                      h(\eta+G(-u))\le0 .
$$
This excludes crossing the reflected conic at this
position, including either orientation of the
normal.

For an exterior pin $Z=(z,v)$ use $Z+S(q)=Y+P(p)$.
Now solve both midpoint equations, using $k\ne0$.
The residual is
$$
    H(Z,Y)=(z-q)(2u-z-q)
           +(v-F(q))(-2h+\eta-G(p)),\qquad p=z+q-u .
$$
AB8 applies to its weak sign on products missing
$H=q=0$, with the same argument as there. At
$Y=Y_0$ these exceptional solutions are absent
for every sufficiently small punctured $Z$.
Indeed (AB3) and $k\ne0$ give uniqueness of $p$
from $|P(p)|=|Y_0|$.

#### The initial sign

On each strict exterior time side the residual at
$Y_0$ has the weak sign of $h$ with strict witnesses
arbitrarily early. To see this write $D=F(z)-v>0$.
Since $q=-z+O(z^2+D)$, substitution gives
$$
         H(Z,Y_0)=2hD+O(|z|^3+|z|D+D^2).
$$
Failure on a whole initial side would require
$D=O(|z|^3)$ there. We recall why there is no
such shallow arm. Reverse the abscissa to take
$z>0$, and use just that arm with the two shifts
of O §56 at (77). For clarity let the earlier
point be $(u,l)$ with depth $D_u=F(u)-l$.
Stop the prefix from zero at the first
$u=z-\delta$, $\delta=2D$. Solve
$$
      w^2+(F(z-w)-v)^2=(z-u)^2+(l-v)^2
$$
on the positive and negative branches. Both are
simple by strict convexity and $\delta>D$.
The residual $v+F(u-w)-l-F(z-w)$ starts positive
on the positive branch and negative on the other,
since $D=o(z^2)$. At a root neither conic contact
can be zero after the start: $w=z$ is excluded by
$2zu-u^2+2vl-l^2>0$, and $w=u$ at a residual
zero gives $u=z/2+O(z^3)$ and
$D=D_u+2au(z-u)+O(z^3)$, impossible. The same
forbidden test as O §56 preserves the weak signs
up to the stop, using only one strict exterior arm.

Thus $|D-D_u|\le C\delta W$ there, with $W$ the
larger absolute shift, by the mixed difference of
$F$. Since $W\le\delta+|l-v|\le(1+Cz)\delta+C\delta W$,
the depth change is at most $C' D^2$. Repeat from
each earlier pin. The widths decrease by twice the
depths, whose sum is therefore finite. But each depth
is at least its predecessor times $1-C'D$, so they
remain bounded away from zero, impossible.
This proves the initial sign by the weak-sign rule.

#### A second zero curve

It follows that $H(0,Y)$ must have the same weak
sign throughout any sufficiently small time passage
from $Y_0$. Otherwise orient it toward a strict
contrary witness and take the last $Y_0$ before
that witness.

More explicitly, suppose there were arbitrarily small
such passages with a contrary strict witness. For
each, take the last $Y_0$ as just described. For
all sufficiently early punctured positions on each
arm there must be a root with $q=0$ somewhere on
the passage, by the weak-sign rule. At the $Y_0$
end a strict witness farther along the arm ensures
a neighborhood of the required weak sign even if
that particular pin gives equality there: there
is no exceptional solution on the intervening
compact punctured arm interval at $Y_0$. As the
passages shrink, perpendicularity at $q=0$
therefore forces both arms to have horizontal
limiting directions, possibly of different signs.

Now fix a single one of these small passages. As
in AB10, on compact punctured pin intervals
extending to strict witnesses at $Y_0$, one obtains
a connected separator of solutions $H=q=0$.
At the limiting initial pin the only possible
time on the passage is the selected last $Y_0$:
indeed $Y=-P(p)$ and horizontality of the limiting
pin direction gives $p=0$. The two connected sets
therefore cover a common nontrivial interval of
$Y$ times from this same end. But (AB3) determines
$Z$ uniquely from $Y$, since $|P(p)|$ has nonzero
derivative at zero. As in AB8 this would give a
common continuum on the two arms. This proves
the claimed weak sign of $H(0,Y)$.

At $Z=0$ the residual factors:
$$
            H(0,Y)=q\left(q-2u+
                     \frac{F(q)}q(2h-\eta+G(p))\right).
$$
The first factor has a simple zero at
$\eta=-G(-u)$, and the second a simple zero at
$\eta=\eta_*(u)$, where
$$
    \eta_*'(0)=k(1-2/\kappa),\qquad
    q_*(u)=2u/\kappa+O(u^2),\qquad p_*=q_*-u .
$$
Thus $H(0,Y)$ has the sign of
$(\eta+G(-u))(\eta-\eta_*(u))$.

There is no $Y\in K$ sufficiently close to $Y_0$
with $\eta>\eta_*(u)$. To see this use the dual
quadratic for $S$, namely
$$
           D_S(z,v)=z+2azv-\tfrac b{2a}(z^2-v^2).
$$
Choose $p$ solving $D_S(P(p))=D_S(Y)$, possible
uniquely near zero by the second condition in
(AB4). For the height of the midpoint
$(P(p)+Y)/2$ above the graph $S$, the derivative
in $\eta$ at $Y_0$ is
$$
             \frac{\kappa}{2(\kappa+(b/a)hk)}>0 .
$$
At $\eta=\eta_*(u)$ the midpoint lies on the
inside or on the graph, since it is the midpoint
of $0,S(q_*)$ and the dual equality holds there.
Thus for the proposed pin the midpoint is in
the strict interior. It is the midpoint of a
unique short chord of $S$, up to exchange of ends,
with independent end tangents, by strict convexity.
This chord is perpendicular to $P-Y$ by the dual
quadratic identity. Neither end can be zero, since
that would give the second zero curve just found.
With $Y$ held, midpoint solves regularly on the
two conic ends, and the remaining equation reduces,
up to a nonzero factor, to the dual equality
with nonzero derivative in $p$. The three genuine
slots give a contradiction.

#### Using both transition windows

If $h(\eta+G(-u))>0$ occurs arbitrarily near $Y_0$
on small passages from it, the weak sign and height
test imply $\eta=\eta_*(u)$ at every such pin.
The two zero curves meet only at zero in these
coordinates. Thus on taking the last boundary
before a strict witness there is an entire initial
interval of this analytic arc on the passage,
from $Y_0$. The choice of half is fixed by the
strict inequality and transversality of the two
zero curves.

On this half the exterior arms still have the
initial weak sign of $h$ at all sufficiently
short pins $Z$. Indeed an exceptional solution
with $q=0$ gives $Z=S(q_*(u))$ by uniqueness from
(AB3), impossible for $Z$ exterior. The weak-sign
rule therefore propagates the initial sign on
each short compact punctured arm interval, using
the analytic passage for $Y$. Moreover for a
dense set of choices of $u$ on this initial half
there are arbitrarily early strict witnesses
on each desired exterior side. Choose sequences
of such witnesses at $Y_0$. For each witness the
residual is analytic and not identically zero
in $u$, so avoid the countably many exceptional
values. Choose $u$ also in a genuine crossing
on this analytic arc by the free-arc property.

In contrast $H(S(z),Y)$, with this $Y$ fixed, has
a simple zero at $z=0$. The midpoint eliminations
give
$$
     \left.\frac{\mathrm dp}{\mathrm dz}\right|_{z=0}
         =\frac{F'(q_*)}{F'(q_*)-G'(p_*)}\ne0 .
$$
Near this zero $H$ is a nonzero smooth multiple
of $D_S(P(p))-D_S(Y)$ since the two $S$ positions
are distinct and on the conic. This proves
simplicity by (AB4). Thus on one punctured side
of $S$ the sign is strictly opposite to the
exterior witnesses.

Use the split window carrying that conic side.
It has exterior witnesses on $f$ arbitrarily near
the visit. Indeed both conic sides are carried in
separate windows by O §51, and AB5 and no repeated
arcs preclude contacts on the other side of this
visit. Count the free sides off the visit set in
the window if there are repeated visits. For
precision, one may choose **one fixed exterior
departure** with initial point $X$ at this visit,
or arbitrarily close to this visit in time, before
fixing $u$: use a sequence of such departures
inside each of the two windows tending to their
respective visits if needed. Apply the countable
avoidance above to all these choices. If there is
no exterior departure in a window, every sufficiently
short passage there uses the one available conic
half, impossible by no pauses and no repeated arcs.

With $Y$ as selected, take a small $Z$ window so
that $P,S(q)$ use genuine crossings strictly away
from zero and the lengths are separated throughout.
At a sufficiently late fixed stage the $Z$ passage
has the indicated exterior sign and also reaches
the punctured conic side with the other strict
sign. This last assertion holds even if the side
is supplied by W alone: use O §51 inside the chosen
small time window. The positive length reached on
that side need not be uniform in the stage. The
exterior strict witness has already been chosen
on the walk in the window, and all actual paths
between the two limiting positions can be confined
to the test neighborhood by the uniform W control.

This gives the impossible odd test at fixed stage,
by varying $Y$ a sufficiently small distance on
its genuine crossing after fixing the two strict
ends. Indeed for the actual $Z$ paths straighten
the other two slots in their genuine conic windows;
the regular midpoint elimination and the opposite
end signs give odd degree with no requirement
of monotonicity. Only $Z$ can gate. There is no
principal motion since $P$ is genuine with its
opposite $Y$ off that conic. The nonlinear $P$
and $S(q)$ slots exclude the length and tangent
motions as in AB7. This proves the assertion.

### AB12. Two shallow arms

Let $S(x)=(x,F(x))$ be a nonlinear rectangular
hyperbola in tangent coordinates with
$F(x)=a x^2+O(x^3)$, $a>0$, genuinely available
on both punctured sides. A crossing at zero is
not required. Two separate time portions of $f$
starting at zero cannot both satisfy
$$
                 x>0,\qquad 0<F(x)-y\le Mx^2                 \tag{AB5}
$$
thereafter, for any $M<2a$. The same holds
toward negative abscissas. There is no graph or
variation assumption.

**Forward estimate.** Fix $K_0>2$ so large that
$M K_0^2<2a(K_0-1)^2$. Fix a sufficiently short
arm of each type, up to a small positive abscissa,
with (AB5) throughout after its start. Let
$X=(x,F(x)-D)$ be on either arm, with $K_0x$ still
in this range and $x$ sufficiently small.
On each arm start at a last hit of $x+\delta$,
$\delta=2D$, before a first hit of $K_0 x$.
For at least one of these starting positions
the depth is at most
$$
                              D+C D^2                         \tag{AB6}
$$
for a uniform $C$.

Use $Y=(u,F(u)-E)$ on the two indicated portions,
where $\delta\le u-x\le(K_0-1)x$. For
$P=S(x-w)$ and $A=S(u-w)$, solve $|X-P|=|X-Y|$
using the positive root
$$
         w^2+(F(x-w)-y_X)^2=(u-x)^2+(y_Y-y_X)^2 .
$$
The residual at zero is strictly negative and
strict convexity gives a unique simple positive
root in a fixed multiple of the $K_0x$ window.
The ordinate equation for $X+A=Y+P$ is
$$
    Z=y_X+F(u-w)-y_Y-F(x-w)
           =E-D-(2a+O(x))(u-x)w .
$$
At the outer end $w\sim(K_0-1)x$, so $Z<0$.
At the starting end
$$
        w\le \delta+|y_Y-y_X|
                  \le (1+O(x))\delta+|E-D|.
$$
Thus $Z>0$ whenever (AB6) fails, by taking $C$
large enough.

This odd test must have a root with $x-w=0$.
Indeed a zero with $u-w=0$ would give
$|Y|=|S(x-u)|$, impossible since $u\le K_0x$
and $x>0$. With neither zero contact use the
two punctured genuine slots and W on the other
arm, allowing any short pin displacement as in
AB5 or O §56. Both lengths are separated since
both $X,Y$ are exterior. The same argument works
when both original positions use one arm.

Now $x-w=0$ requires
$$
            |S(u-x)|=|X|,\qquad Y=X+S(u-x).
$$
Thus there is just one possible $Y$, by strict
increase of radius on the positive half. If both
starting depths violated (AB6), both arms would
contain that same position. More importantly,
the strict signs in **both** tests persist on the
same short pin interval through $X$, retaining
the two $Y$ portions and clearance of $u-x>D$.
All the pins have the same conclusion. The map
$X\mapsto X+S(\lambda)$, $|S(\lambda)|=|X|$,
$\lambda>0$, has nonsingular derivative there,
since the added term has derivative tending to
projection onto the positive tangent line. This
gives a common nontrivial continuum on the two
disjoint time intervals, impossible by C.
This proves (AB6).

Start at an arbitrarily early pin and repeatedly
take a new pin by the estimate, allowing switches
between arms. Continue until the abscissa reaches
a fixed small $r$ with $K_0 r$ inside both windows.
The abscissa grows by $2D$, while each depth is
at most its predecessor times $1+C D$. Their
total growth factor is bounded by $\exp(Cr)$
for small $r$, by summing the increments including
the last. The process cannot stop short even in
the limit: an infinite sequence would have depths
tending to zero at abscissas bounded below by
the initial positive one, impossible by compactness
of the two arms. Letting the starting pin tend
to zero now gives depths tending to zero at
abscissas at least $r$, the same contradiction.

### AB13. A common normal on the inward side

Suppose in AB8 that both normals agree and in the
frame of AB11
$$
       h>0,\qquad G(p)=c p^2+O(p^3),\qquad 0<2ch<1 .
$$
We keep all split hypotheses, including absence of
strict interior walk approaches at $X=0$. Write
$R=\eta+G(-u)$, the signed height at the old reflected
conic, and $\kappa=1+2ah$ as before.

There is an analytic function $\eta_*(u)$ with
$$
      \eta_*(u)+G(-u)=\frac{4a(1+2ch)}{\kappa^2}u^2+O(u^3)
$$
such that every walk point with $R>0$ sufficiently
near $Y_0$ must have $\eta=\eta_*(u)$. Moreover if the
crossing in AB8 occurs, there are neighborhoods of
the **two specified short visits** of the split such
that their walk images meet only at $X$. Thus no
tiny comparisons centered elsewhere can approach
these two short visits simultaneously.

As before set $Z=(z,v)$ and solve
$$
       Z+S(q)=Y+P(p),\qquad p=z+q-u
$$
in the horizontal coordinate. Use the remaining equations
$$
 \begin{aligned}
 H&=(z-q)(2u-z-q)+(v-F(q))(-2h+\eta-G(p))=0,\\
 L&=v+F(q)-\eta-G(p)=0 .
 \end{aligned}
$$
At $Z=0$, $H$ is zero at $q=0$ and on a second
analytic branch $q_*(u,\eta)=2u/\kappa+o(u)$ as
$(u,\eta)\to0$, by the same factorization as AB11.
At $q=0$ one has $L=-R$. At $q_*$ the equation
$L=0$ gives $\eta=\eta_*(u)$ with the expansion
above, by the derivative $-1$ in $\eta$ at the
origin. The height comparison of AB11 using the
dual equality still applies with $k=0$:
$\eta>\eta_*(u)$ is impossible. It used just the
second zero branch and the inequalities (AB4).

#### Strictly between the two levels

Suppose a sequence of walk positions $Y$ has
$$
                   -G(-u)<\eta<\eta_*(u),
$$
approaching $Y_0$, with $u>0$ after a horizontal
reflection. Take a short exterior time side from
zero. At its initial point the strictly convex
function $q\mapsto H$ has two roots, with $L<0$
at the smaller one and $L>0$ at the larger.
Strict convexity here and along the whole test
holds in a small $q$ interval because $H_{qq}=2\kappa$
at the base position. Fix the interval with $H>0$
at both its ends and then make the other windows
sufficiently small, with slack in the horizontal
elimination.

Along every closed prefix with no simultaneous
solution at $q=0$, its last position must still
have a root of $H$ with $L\ge0$. Otherwise on the
time by $q$ rectangle the equations $(H,L)=0$
have odd degree. Indeed the degree modulo two
of $H$ in $q$ restricted to $L>0$ starts odd
and ends zero. The sides at the two $q$ ends
have $H>0$ throughout. Equivalently count
crossings of the ray $H=0,L>0$ on the rectangle
boundary. There is no boundary zero.

After the horizontal elimination this is the
impossible odd test on the two genuine conic slots
and the arm, as in AB8. Excise into punctured
conic ranges, then vary the pin near $Y$ to a
positive displacement on a genuine first-exit
passage. At the roots the arm position and
$S(q)$ are separated, as are $Y$ and $P$.
There is no simultaneous solution at the initial
end by the two strict inequalities.

Let $z_*=u/\kappa+O(u^2)$ be the positive abscissa
where $H$ at $Z=S(z_*)$ has a double zero at
$q=z_*$. It is the solution of
$$
        2(z_*-u)+F'(z_*)\big(2h-\eta+G(2z_*-u)\big)=0 .
$$
No simultaneous solution with $q=0$ can occur
while $z\le z_*$ on the arm. Indeed (AB3) gives
$|P(z-u)|=|Y|<|P(-u)|$, so $z>0$.
But at $q=0$, since $v<F(z)$, one has
$$
          H>z\big(2u-z-(2h-\eta+G(z-u))F(z)/z\big)>0
                  \quad (0<z\le z_*).
$$
The last bracket is $2u-\kappa z+O(u^2)$.
At $z=z_*$ strict exteriority makes the whole
strictly convex $H$ function strictly positive:
at $v=F(z_*)$ its minimum is zero, and $v$
has negative coefficient. This contradicts the
required root. The arm therefore never reaches
$z_*$ in the fixed sufficiently small window.

Let $u$ tend to zero along the proposed sequence,
keeping the same small exterior walk arm. It
follows that $z\le0$ throughout, and at $Y=Y_0$
every position still has a root of $H$ with
$L\ge0$. At this root
$$
 \begin{split}
       v &\ge -F(q)+G(z+q)\ge -F(q),\\
       0 &= q^2-z^2+(v-F(q))(-2h-G(z+q)).
 \end{split}
$$
Since $v<F(z)$ these imply $q=O(|z|)$ and
$|v|=O(z^2)$, so $z<0$ after the start.
For any limiting values $\lambda=v/z^2$ and
$\theta=q/z$ one has
$$
  \lambda\ge -a\theta^2,\qquad
        \kappa\theta^2=1+2h\lambda ,
      \qquad \lambda\ge -a/(1+4ah)>-a .
$$
Thus on **every** sufficiently short exterior
arm the depth is bounded by $M z^2$ with a fixed
$M<2a$. There are at least two such arms by AB8.
This contradicts AB12.

#### The analytic exception

Take any crossing at $Y_0$. On its $R>0$ part
near zero one must now have $\eta=\eta_*(u)$.
Taking the last boundary before a strict witness
gives an entire initial half of this analytic
graph from $Y_0$ on the walk, since its only
nearby zero of $R$ is at $u=0$.

Use a small nonzero $u$ on that half, chosen in
a genuine patch. The root at $q=q_*$ for $Z=0$
is simple for $H$ and punctured. Solve $H=0$
for this $q$ and write $\ell_u(Z)$ for the
remaining $L$. Then $\ell_u(0)=0$ and
$$
   \partial_z\ell_u(0)=-2a q_*+O(u^2),\qquad
   \partial_v\ell_u(0)
                 =\frac{1+6ah-2ch(1-2ah)}{\kappa}+O(u).
$$
For the second formula, $q_v=h/u+O(1)$ and
$F'(q_*)-G'(q_*-u)=(4a-2c(1-2ah))u/\kappa+O(u^2)$.
For the first, $q_z=-1+O(u)$ and $p_z=O(u)$.
In particular for $h$ sufficiently small relative
to the curvatures, two choices on the same half
have independent gradients. It suffices to assume
$2ch<1$. Choose their absolute values in a ratio
close to two at sufficiently small scales.

On the split conic itself the residual has one
strict sign for each of the two small punctured
halves, with opposite signs. The corresponding
walk windows must have these same **weak** signs.
The reason is the final fixed-stage argument of
AB11: otherwise take an opposite strict witness
in that time window, and use the designated
conic arc in its fixed-stage lift for the other
strict end. With $Y$ varying as pin, $S(q_*),P$
genuine at the two separated positions and W
at $Z$, the odd test is impossible. The same
conclusion holds at both selected values of $u$.
Thus common positions of the two short windows
are on both zero graphs, giving only $X=0$ by
independent gradients.

## Appendix AC. A switch at two joint lower ends

Use M[†](#ref-mirror-turn), [O](attachments.md)
and the notation of [Steps](one-axis.md).
This local statement uses only the walk $f$ of a compact
locally connected collapse and its pure intervals.

Assume $f$ has positions $A=(a,0),P=(-a,0),B=(0,b),C=(0,-b)$,
$a,b>0$, horizontal traversals **to the right** at both
$A,P$, and vertical traversals **upwards** at both $B,C$.
These are the two joint lower ties, with separate choices
of direction on the two axes.

Suppose there are matched departures on $f$ of the form
$$
       (\pm(a+w),y),\quad y>0,\qquad
       (x,\pm(b+d)),\quad x>0 .
$$
They need not be graphs or have any variation bound.

### AC1. The two possible orientations

After shortening, exactly one of the following holds:

* **Outward.** One has $w>0,\ d>0$ and
  $$
    (a+w)^2-(b+y)^2>a^2-b^2,\qquad
    (b+d)^2-(a+x)^2>b^2-a^2.                                \tag{AC1}
  $$
  Neither $P$ nor $C$ has a genuine straight traversal
  **through** its position on the indicated axis.
* **Inward.** One has $w<0,\ d<0$ and
  $$
         w\le(-b/a+o(1))y,\qquad d\le(-a/b+o(1))x .         \tag{AC2}
  $$
  Neither $A$ nor $B$ has a genuine straight traversal
  through its position on the indicated axis.

Use the following tests on adjacent positions.
Take $P=(-a-w,y)$ on its departure as pin and move
$B=(x,b+d)$ on the other departure. Take
$A=(a+t,0)$ and $C=(0,-b+z)$. Eliminating midpoint
and reversing the sign of perpendicularity gives
$$
  t=x+w,\qquad z=y-d,\qquad
  E_-=-(2a+2w+x)x+y(2b+2d-y).
$$
Pinning $A=(a+w,y)$ instead, moving $C=(x,-b-d)$
and using $P=(-a+t,0)$, $B=(0,b+z)$ gives
$$
  t=x-w,\qquad z=y+d,\qquad
  E_+=-(2a+2w-x)x+y(2b+2d+y).
$$
Interchanging axes gives the same tests with
$(a,w,y)$ and $(b,d,x)$ exchanged.

In either test a walk interval with opposite
strict end signs is impossible if both outputs
$t,z$ are strictly positive at every zero.
The positivity requirement for an output may be
dropped when that slot has a genuine passage
through its base on the indicated line.
We use the statement only in sufficiently small
windows for these straight passages, so that all
nonzero outputs required on one side are on pure
punctured genuine intervals. Both diagonals are
separated, as they are close to lengths $2a,2b$.

Here are details of the degree argument. Eliminate
the two straight variables first on artificial
straight intervals with slack, giving odd degree.
Excise down to compact inner ranges of the available
traversals, by the strict output conditions on the
zero set. Now use their genuine passages, allowing
backtracking as in M §2. The test has the same
odd degree with the given pin throughout a short
genuine pin displacement with distinct limiting ends.
One can use first exit about the pin and shrink the
displacement to keep all strict signs and margins.
Use W only on the varying departure, keeping
$x>0$ with slack. All limiting positions of that
slot are therefore off the vertical.

By N §§1–2 a connected positive first-limit family
would span the pin displacement. Its only gate can
be at the varying departure, hence that slot is
fixed by connectedness. A principal motion in G §5
would move all three remaining slots. Two adjacent
ones move on perpendicular lines, impossible on
the listed assignments. A moving mirror at this
gate cannot move its opposite on the gate line,
since that opposite would then move on the vertical
and the gate is off the vertical. With these two
positions fixed, a length motion would require
the horizontal varying output to move perpendicular
to their difference, also impossible since the
difference is not vertical. This exhausts G §5
and proves the test.

#### Deriving the dichotomy

By M, $(b+d)^2-(a+x)^2$ is monotone along a short
initial part of the second departure. Its anchor
is $P$, and $2x+a$ is inside the horizontal
traversal starting at $A$. Indeed M applies on
the whole open initial interval, away from its
starting time, shortening once for the horizontal
exception in the coordinates of M. Use continuity
at the start. The same applies to
$(a+w)^2-(b+y)^2$ on the first departure.

For a sufficiently early pin on the first departure,
test on the second from a last $x=by/(2a)$ before
a first $2by/a$, to that first hit. Both residuals
are positive at the first end and negative at the
second. Every zero has $x=(b/a+o(1))y$. The errors
tend to zero as the pin tends to the start, by
continuity and $x>0$ on the punctured departure.

If $w>0$ occurs arbitrarily early, use $E_-$.
Then $t>0$, so some zero must have $d\ge y$.
But at a zero
$$
 (b+d)^2-(a+x)^2-(b^2-a^2)
             =2b(d-y)+(d-y)^2+2wx .
$$
Thus the quantity on the second departure rises
above its starting value arbitrarily early.
This forces the strict second inequality of (AC1)
at every sufficiently early punctured point and
hence $d>0$ there. Interchanging axes gives the
first inequality and $w>0$. The same reasoning
starts with $d>0$.

Otherwise both displacements are nonpositive.
Then $E_-$ has $z>0$ throughout. At some zero
$x+w\le0$, proving strict negativity of $w$ and
the first inequality of (AC2). Interchange axes.
In this case if $A$ had a genuine horizontal
through traversal the same test would work with
no condition on $t$, impossible. The same holds
for $B$ by interchange. In (AC1) $E_+$ always
has $z>0$, excluding a genuine through traversal
at $P$, and likewise at $C$. This proves the
dichotomy.

### AC2. The peak test on the outgoing axis

Suppose the vertical support at $B$ or $C$ also
has a downward continuation in $K$. There is
**no horizontal ray** in $K$ at that point.
Otherwise J §1 makes $K$ a perpendicular star
locally. The departure on that slot must therefore
be horizontal, contradicting both alternatives
of AC1. The same holds on interchanging axes.

In particular in the setting of a single-axis
bridge approaching the switch in O §61, the
following criterion gives a genuine through
traversal. Suppose the axis is already the fixed
vertical at late stages. Assume the projection
of the supported slot crosses its base level,
reaching strictly on both sides at a fixed
sufficiently late stage. One reach may be a
vanishing overrun in the second limit.
Near the base this projection is on the vertical.
Indeed the supported projection is in the comb
of O §1, its teeth give real horizontal intervals
in $K$ to the line, and a vertical interval
has no impure points near an interior position
except that position itself, after shortening.
The base itself has no tooth by the preceding
paragraph.

At this fixed stage none of the old (17) jumps
in this slot is at the base: the aligned supported
jumps are strictly in pure intervals, whereas
the base is impure by the departure. A nonconstant
one-axis subchain using such a jump has its axis
specified there, by the slab rule. Take a small
positive crossing in a single original member,
avoiding these finitely many jumps as in Steps,
“Checking the exterior links”. The base cannot
be gated either. Shortening again past the finite
gate distances, N §2 gives a genuine vertical
traversal through this base.

Now suppose (AC1) holds. Write $[{-b},e]$ and
$[b,g]$ for maximal nontrivial vertical traversals
at $C$ and $B$, with $e<b$. On the reflected
passage $(\pm X,Y)$ leaving $A,P$, suppose the
two controls of R §1 hold:
$$
 S=\max(J_{-b},J_g),\quad T=\min(J_b,J_e),\qquad
 p=(g-b)/2,\quad q=(b+e)/2 .
$$
Thus $S,T$ are monotone on each component
avoiding heights $p,q$, respectively. Suppose
either $p\ne q$ **or** $B$ has a genuine
vertical through traversal. Then $S$ has no
strict peak above two end values.

Indeed the case $p\ne q$ is R §1. For $p=q$
the difference $J_e-S$ as a function of height
has its unique maximum at $p$, since its slopes
are $2(e+b)>0$ and $2(e-g)<0$. At any proposed
peak take a compact interval with maximum above
the two end values. That maximum of $S$ must be
attained at height $p$, by monotonicity on the
complementary components. Thus the maximum of
$J_e$ on the interval occurs only at height $p$.
But $J_e$ is locally monotone there by M with
the genuine vertical traversal through $B$
and maximality at $e$. Here $2p-e=b$ and
$p>e$. Thus each such maximum gives a nontrivial
interval of maxima, impossible since its positions
are constant and the walk has no pauses.

By (AC1), $S$ starts at $a^2-b^2$ and strictly
exceeds that value throughout a short punctured
initial interval. Hence this passage cannot
have a terminal contact at $X=0$ if $a\ge b$.
Nor can it go between two switches giving the
strict outward inequality at both ends, when
the corresponding expression at each end is $S$.

### AC3. A third arm at an inner terminal

This is a separate test. The origin and the slot labels
do not require the two joint lower ties of AC1.

Put $U=(t,0)$ with $t>0$ and take $a,b>0$. Assume
the following passages, allowing reversal of time.

* There is a departure on $f$ from $(-a,0)$ of the form
  $A=(-a+w,h)$ with $h>0$, $w>0$ thereafter.
  A genuine horizontal interval goes through $(2t+a,0)$.
* From $U$ there is a passage $R=(X,Z)$ on $f$ with
  $Z>0$ thereafter. Put
  $$
          F_c(X,Z)=Z^2-(X+c)^2+(t+c)^2 .
  $$
  Assume $F_a(R)$ is nondecreasing starting from zero.
* On a different time side or at another visit there is
  an arm $Q=(x,y)$ from $U$ on $f$ with $y>0$ thereafter,
  and $T(Q)=x^2-(y+b)^2$ is monotone. Use time intervals
  disjoint except possibly at $U$.

**Claim.** On a short initial interval of this arm $x\ge t$.

For example, in the notation of two mirrors meeting at a switch,
$U$ can be the right terminal of the horizontal mirror and
$R$ its upper arriving arm read backwards. It can also be
the reflection of a common arc through the horizontal.
The third arm on the same side is $Q$. The anchor $-a$ uses
a short inward departure here. Reflect vertically to use the
same test below the line.

#### An interval of pins

Fix the $A$ window first, with $w$ small compared with $a$
and with the horizontal length available on each side of
$(2t+a,0)$. Take a very short $R$ window in comparison, with
all $Z$ below half the terminal $h$. Then for every sufficiently
early pin $Q$ with $F_a(Q)>0$ take the two opposite pairs
$A,P$ and $R,Q$, with $P=(p,0)$ genuine. Midpoint gives
$$
               h=y+Z,\qquad p=x+X+a-w .
$$
Thus $p$ has slack. Perpendicularity is
$$
                    F_{a-w}(R)-F_{a-w}(Q)=0.                  \tag{AC3}
$$

The left side is negative at the start of $R$ on the
midpoint equations. Indeed
$F_{a-w}(Q)=F_a(Q)+2w(x-t)$ is positive for $x\ge t$,
and directly positive for $x<t$, using $x+a-w>0$.
At the fixed far end of $R$ the sign is positive when $Q$
is close enough to $U$. In fact $F_{a-w}(R)$ there is
strictly positive by the same argument, even if $F_a(R)=0$:
in this case $X>t$ and $w>0$. The strict margin persists
by compactness on using $h=y+Z$.

On any compact pin interval where $F_a(Q)>0$ and the
$Q$ positions miss the $R$ image, there is therefore odd
degree in $A,P,R$ for each pin, with uniform boundary
clearance and diagonals bounded away from zero. Use slack
for $p$ by interpolating to its affine traversal. Eliminate
it, interpolate (AC3) to a linear sign change in the $R$
parameter and use the bracketing ends for $h$.
The same proof works with any shorter range of $R$ on
which the same two strict end signs hold.

By N §§1–2, with $P$ genuine and the other three slots on W,
there is a connected first-limit family spanning the pin
interval at each fixed sufficiently late stage. We obtain
one of the following alternatives for the entire pin interval
in the second limit:

1. $Q$ follows a horizontal line and there are limiting
   solutions above both pin ends at the **same** value of $Z$.
2. $Q$ follows a line of small strictly positive slope
   $dx/dy$, or a conic $(x-e)^2-y^2=\text{constant}$ with
   $e$ near $-a$. The conic too has small strictly positive
   slope $dx/dy$ here.

To check this use G §§5–6 as in M §3. The genuine $P$
is on the horizontal and the height of $A$ has a positive
lower bound by $h=y+Z$. In a principal motion $P$ moves,
so there are either horizontal parallels, or $P,A$
use the perpendicular lines at $(e,0)$ with $e$ near $-a$,
giving the indicated level for $Q,R$. A fan in the latter
case would have the two remaining contacts on diagonals
through $(e,0)$, impossible in these windows. None of the
slots can be at $(e,0)$, so the mixed principal motion has
no mirror attachment. This uses separation in abscissa of
$P,R,Q$ from $e$ and the positive height of $A$, even
when $R$ can be at $U$. In a common diagonal direction the
line of $RQ$ is fixed. Indeed a gate there determines the
line and a gate at $A$ fixes $P$ by the direction and the
horizontal constraint, leaving finitely many lines at
the stage. Their slopes $dx/dy$ are given by
$h/(p+a-w)$ and are uniformly small and positive, bounded
away from zero on the compact pin interval. Passing to the
second limit gives the alternatives. In the parallel case
the support height of $R$ is fixed also when that contact
is stationary. The slope bounds in alternative 2 may all
be taken below $b/(4(t+1))$ by shortening first.

#### Horizontal intervals

Assume for contradiction that $x<t$ occurs arbitrarily
early. Then $T<T(U)$ at such times.
Consequently $T$ is nonincreasing. Both the $Q$ and $R$
intervals are injective. Indeed a return would give a
constant quadratic on the intervening interval by
monotonicity. Here each level is a graph, on which a
return is impossible by unique free visits and no pauses.

Take the components of $F_a(Q)>0$ with $Q$ off the
closed $R$ image, in a short open initial interval.
Each is entirely horizontal or entirely of the second
kind above: exhaust by overlapping compact intervals,
using nonconstancy and the distinct slope conditions.
A horizontal component has strictly decreasing $x$
since $T$ is nonincreasing. We show there are none
after shortening. We can ignore a component ending
at the chosen far time, if there is one, since it
cannot start at time zero.

Suppose such a component has ends $Q_1,Q_2$ with common
positive height $y_0$. Then
$0\le F_a(Q_1)<F_a(Q_2)$, so $Q_2$ is on $R$.
Either $Q_1$ is there too or $F_a(Q_1)=0$.
For the comparison now use just the portion of $R$
from $Q_1$ to $Q_2$ in the former case, or from
$U$ to $Q_2$ in the latter. These contacts are ordered
by $F_a$. The signs still work: at the contacts of
height $y_0$ use the strict order in abscissa, valid
for every $a-w$ in the window.

Exhaust the open horizontal interval by compact inner
intervals and pass to limits of the parallel solutions
at their ends. At both ends the limiting $R$ height
is a single number $Z_*$. At the first end
$F_a(R)\ge F_a(Q_1)$ by the chosen restriction.
At a solution
$$
                    F_a(R)-F_a(Q)=2w(x-X).
$$
Here $w>0$ even at the limit, by $h\ge y_0$.
Thus $X\le x$ at the first end, giving $Z_*\le y_0$
by (AC3). At the last end the inequalities reverse,
giving $Z_*\ge y_0$. Hence $Z_*=y_0$. At the same
parallel solutions choose any intermediate pin time,
fixed as the intervals exhaust. Its limiting solution
also has $Z=y_0$, so $X=x$ by (AC3). This is a
contact with $R$ in the open interval, impossible.

#### At contacts

At a common position $q=(x,y)$ of $Q,R$ with $y>0$
sufficiently near $U$, every limiting chord to other
common positions approaching $q$ has strictly positive
small slope $dx/dy$, again at most $b/(4(t+1))$.

Indeed there is a genuine midpoint chart near $q$
whose directions lie in a closed window of vectors
$(1,-\lambda)$ with $0<\lambda<b/(4(t+1))$, up to
scaling. For one slot take a genuine passage starting
at $(-a,0)$ in the limit, ending at some fixed
positive height and staying sufficiently close to
$(-a,0)$ throughout. This follows by the one-sided
ancestor construction of S §2: fix a sufficiently fine
stage of W and a short initial interval of the departure
avoiding all limiting images of its marks except
possibly at the start. Compact inner intervals lift
inside one genuine edge at that stage, and one can
exhaust up to the start. Use the genuine horizontal
through $2t+a$ for the other slot. The two midpoint tests
bracket with slack for centers close to $q$, first using
the height $2y$ and then the available horizontal length.
The directions have the claimed form since the height is
strictly positive and small and the abscissa difference
is bounded below.

Apply the two-visits argument of S §2. Injectivity gives
convergence of both times along common positions. If a
limiting chord were nonperpendicular to the entire
closed window, take a subsequence with the same strict
sign throughout it. Small genuine one-sided ancestor
traces on the two visits have no common free arc, by
W §4. A fixed sufficiently late common position and
$q$ on the first trace bracket a short open passage
about a much later common position on the second, in
every chart direction. The chart forces that passage
to belong to the first trace too, a contradiction.
This proves the chord assertion.

Now on every component of $x<t$ we have $F_a(Q)>0$.
Off the contacts the second alternative above shows
that $x$ strictly increases in time: on the graph in
$y$, $T$ strictly decreases with $y$. At a contact,
all sufficiently close **later contacts** have larger
$x$ by the chord estimate and the same comparison of
$T$. Thus $x$ cannot drop anywhere on the component.
On any proposed drop take a maximum before the lower
end value. Either there are contacts arbitrarily soon
on the right of this maximum or there is an open
interval without them immediately to its right.
Both contradict maximality, using the contact estimate
only if the maximum itself is a contact.
This contradicts $x=t$ at the left end, finishing AC3.

#### If $t=0$

The same conclusion holds if $t=0$ under the same
hypotheses, including the genuine through passage at
$+a$. For $T$ nonincreasing, on a component of $x<0$
even a horizontal interval forces $x$ increasing.
All other intervals and contacts work as before.
If $T$ is nondecreasing then $x=0$ at positive time
is impossible by $y>0$. A counterexample thus has
$x<0$ throughout the punctured interval. Horizontal
intervals force $x$ decreasing, so are excluded by
the same proof as above. The remaining pieces and
contacts now require $y$ decreasing, impossible since
it starts at zero.

### AC4. The quadratic bound

Under the hypotheses of AC3 with $T$ nonincreasing,
including $t=0$, the stronger conclusion is
$$
            F_a(Q)\le0,\qquad
            x\ge\sqrt{(t+a)^2+y^2}-a                       \tag{AC4}
$$
on a short initial interval. We give the details since
the same test applies when the separation $x-t$ has
quadratic size.

First, no horizontal component of the kind in AC3 is
possible even in $x\ge t$. Indeed strict decrease in $x$
on such a component follows from $x\ge0$ and the order of
$T$, so apply the identical endpoint proof.
On a component of $F_a(Q)>0$ both $x$ and $y$ are
therefore strictly increasing. Use the small positive
slopes off the contact set, and at contacts use the
same slopes for limiting chords with the contact in
question fixed. The last maximum argument of AC3
applies to either coordinate. Strictness follows
also by these slope bounds and no pauses, since
there is no interval of contacts.

#### No gain on a gap

Take a component off $R$ in $F_a(Q)>0$. Ignore again one
meeting the far time. None can start at $U$: that would
put $Q$ on a line of strictly positive $dx/dy$ through
$U$, giving $F_a<0$ near $U$, or on a level
$(x-e)^2-y^2=\mathrm{const}$ through $U$ with $e>-a$,
giving the same strict inequality. In this last case
the level is fixed on the component by overlap, with
$e=-a+w$ on any fixed compact subinterval, so $e>-a$
by the positive pin heights there.

On a linear component $F_a$ is strictly convex as a
function of $y$, since $dx/dy<1$ by shortening the
windows. On a conic component $F_a$ strictly decreases
by subtracting the equation of that level. In either
case no value exceeds the larger end value.

Nor can the final value exceed the initial one.
Suppose the end values are $f_1<f_2$, with end
positions $Q_1,Q_2$. Use the $R$ interval from $Q_1$
to $Q_2$, starting at $U$ instead if $Q_1$ is not
on $R$, in which case $f_1=0$. Take for pins the last
open subinterval with $F_a(Q)>f_1$, reaching $Q_2$.
We have $F_a(Q)<f_2$ throughout by the preceding
paragraph. The two strict signs (AC3) hold since
$x$ increases from the initial abscissa to the final
one, and $F_{a-w}=F_a+2w(x-t)$ there.

Use the degree on compact inner intervals exhausting
these pins. In this case $Q,R$ belong to the **same**
support, the line or level of alternative 2 in AC3.
The line is the common line of $QR$, and the conic
is the level of that pair on the single assignment.
This support is fixed by its arc of $Q$ on any one
compact inner interval. On each connected limiting
family the $R$ heights cover an interval. At the
two ends, passing to limits in the exhaustion,
these heights satisfy
$$
                 Z_1\le y_1',\qquad Z_2\ge y_2 ,
$$
where $y_1'$ denotes the initial height of the pin
interval used, possibly after discarding its earlier
part, and $y_2$ the height of $Q_2$. Indeed
$F_a(R)\in[f_1,f_2]$ and the pin values at the ends
are $f_1,f_2$, so use the endpoint comparison of AC3
with $w>0$. Since $y_1'<y_2$, the $R$ image contains
an interior pin point by the common graph over height.
This contradicts the choice of the component.

#### No gain on the contacts

At a contact $q=(x,y)$ in the positive region, outside
countably many heights $y$, the limiting slopes of AC3
in fact satisfy
$$
                         \frac{dx}{dy}>\frac y{x+a}.
$$
Use a genuine crossing of the level $2y$ on the $A$
departure, localized at an abscissa $-a+w>-a$.
Such crossings exist outside countably many levels
by S §1. This makes a genuine midpoint chart at $q$
with directions arbitrarily close to
$(1,-y/(x+a-w))$. The two-visits argument of AC3
gives the assertion. Thus at each such contact all
sufficiently close later contacts have smaller $F_a$,
since the height increases. In any one component of
the positive region the exceptions occur at only
countably many times by strict increase of height.

A positive component is now impossible. Its left end
has value zero, and some contact must have positive
value by the gap bound. On the compact set from the
left end to that contact consisting of contacts and
the left end, choose an intermediate value $c>0$
missing the exceptional values. Take the last point
of this compact set with value at most $c$. If there
is an immediate gap to the right, its end values
would increase, already excluded. Otherwise the
value is $c$ and later contacts approach, contrary
to the strict local comparison. This proves (AC4).

### AC5. A strict passage through half the opposite gap

Here we return to [Steps](several-axes.md), §3,
"The first reach of half the opposite gap", with exactly
the labels and signs of (57) and (59). In particular the
slots are
$$
 A=(-h_1,u_1),\quad P=(h_2,u_2),\quad
 B=(v_1,-k_1),\quad C=(v_2,k_2),
$$
with positive $h,k$, and $H=h_1+h_2,\ L=k_1+k_2$.
Use independent times $t_1,t_2,z_1,z_2$ in the same
parametrizations as there. Thus $k(0)=s$, $k(1)=S$,
$s<S$, $v(0)=v(1)=0$, and $v>0$ on $(0,1)$.
Assume the walk continues

* at $B$ before $z_1=0$, with $v_1>0$ on this previous
  open side, as on a reflected copy of the common arc,
* at $C$ after $z_2=1$, along the positive vertical
  direction, with $v_2=0$ and $k_2$ strictly increasing.

In the positive excursion near $z_1=0$ we have $k_1>s$
by (57). No monotonicity of the previous side at $B$
or of $v$ on either side is needed.

**Claim.** There is no $T$ interior to the first excursion
where $u(T)=m=(S-s)/2$ and $u$ is strictly increasing on
an open neighborhood of $T$. The value need not be a
first hit. The through-support hypotheses at the low
marks of (58) are not needed for this claim.

#### A pin with both sides available

Choose a short interval $[t_-,t_+]$ about $T$ where
$u$ strictly increases. By (57) so does $h$.
Take $t_1,t_2$ independently in the whole interval,
**without imposing order**. Use a much shorter closed
interval in $z_2$ about 1, including a strictly positive
extension on the vertical. Take $z_1$ in a still
shorter interval about zero. Both diagonals are
uniformly separated from zero on the product box.

The tests are
$$
 X=h_2-h_1-v_1-v_2,\qquad
 Y=k_2-k_1-u_1-u_2,\qquad
 E=H(v_1-v_2)-L(u_2-u_1).
$$
Throughout the box $X=0$ implies $t_2\ge t_1$,
with strict inequality if either $v$ value is positive.
In particular $E<0$ on $X=0$ at the lower $z_2$ face,
choosing the $z_1$ window so $v_1<v_2$ there.
At $z_2\ge1$ and $z_1\ne0$ we have $E>0$ on $X=0$,
since
$$
      Hv_1\ge(2b+u_1+u_2)(u_2-u_1)>L(u_2-u_1)
$$
by (57) with $b\ge S$ and $L$ close to $S+s<2S$.

The only roots with $z_1=0$ are
$$
      t_1=t_2,\qquad z_2\ge1,\qquad k_2=s+2u_1 .             \tag{AC5}
$$
Indeed $E=0$ forces $v_2=0$ on $X=0$. These are also
exactly the horizontal roots in the whole box, by
strict increase of $u$ and $h$. The upper $z_2$ face
can be reached only in (AC5).

No roots occur on a $t$ face. On $X=0$ the two times
are as close as desired by strict monotonicity, and
$k_2-k_1$ is close to $2m$. Hence $Y$ is positive
if one time is $t_-$ and negative if one is $t_+$.

On the positive $z_1$ face the three tests have odd
degree. First replace $Y$ by $T-t_1$; for the $t$ faces
use the same closeness of times. Then replace $E$ by
a linear sign change in $z_2$. The remaining $X$ changes
sign in $t_2$ with $t_1=T$. This proves the degree
assertion.

It follows that a link runs from the positive $z_1$
face to the negative $z_1$ face or the upper $z_2$
face. Indeed use W on all four slots and N §§1–2.
The corner incidences of the positive face with its
other faces are clear. If no connected set of
roots joined it to the remaining boundary, separate
the two groups of boundary roots by a clopen partition
of the roots. The contribution of the positive face
would be zero by the mod-two boundary count on an
isolating neighborhood. These arguments apply before
both limits by the strict signs.

#### Single assignments

No limiting part on one assignment can run from
any positive $z_1$ to any negative $z_1$.
The $B$ slot would traverse through its time zero
on its assigned support, and $C$ would also lie on
the assigned pair of supports. Use the stabilization
in N §2, or in Steps §1. At the crossing the positions
$B,C$ are distinct on the vertical by (AC5).
A through line at $B$ is impossible since $v_1>0$
on both punctured sides. On a nonlinear conic the
tangent at $B$ must be vertical by the same strict
inequality. Its tangent line cannot have the second
point $C$ of that conic. If a zero level uses a
cross and $B$ is at its origin, the $C$ position
forces the lines horizontal and vertical, neither
possible for the $B$ germ at $z_1>0$ by $v_1>0$
and $k_1>s$.

Nor can such a part run from positive $z_1$ to the
upper $z_2$ face. Its $C$ interval must include a
nontrivial vertical interval since $z_2<1$ at
positive $z_1$. This requires $B$ vertical or
horizontal on the assignment. Its interval contains
zero and a positive time, again impossible.

#### Networks

If the limiting common direction is not horizontal,
use a small fixed slab in $z_1$ about zero. It can be
chosen to miss the exact direction marks at all late
stages, by (AC5) and compactness. In the approaching
continua take a connected crossing from the positive
slab face to the negative one or to the upper $z_2$
face, staying in the slab. This uses the ordinary
closed crossing lemma, with any upper-face exits
already inside the slab by (AC5). Each crossing is
on one assignment by G, giving one of the two
contradictions just proved.

For limiting horizontal direction, all limiting
marks satisfy (AC5). By N §3 a positive $z_1$
witness must join such a mark by one attached
assignment. Its zero pair uses a horizontal and
a vertical line. It cannot be $B,C$ by the
$B$ germ on the positive side. If it is $A,P$,
neither position can move, since $h,u$ are both
strictly increasing on their intervals. Thus
$AP$ stays horizontal, impossible at the
positive witness. This proves the claim.

### AC6. Direct entry without separate monotonicity

Use the frame of R §§81–84, tip $U$ at zero with positive
abscissas pointing inward. Assume $f$ has a negative
horizontal interval $L$ continuing at zero into
$D^-=(p,-h)$, also its reflection $D^+=(p,h)$ from zero
and a further arm $Q=(w,H)$ from zero. Use distinct time
sides. All four coordinates $p,h,w,H$ are positive after
the start. Suppose for $r,S>0$
$$
        G=h^2+4rp-p^2,\qquad J=2rp-p^2+2Sh+h^2
$$
are nondecreasing on $D^+$. Every projection
$x_\lambda=p+\lambda h$ with $0<\lambda<S/r$ increases
strictly there after shortening. Indeed the two controls
have half-differences
$$
 (2r-\bar p)\Delta p+\bar h\Delta h,\quad
 (r-\bar p)\Delta p+(S+\bar h)\Delta h
$$
with bars denoting midpoints. These cannot both vanish on
a nontrivial interval by no pauses.

**Upper-side claim.** $Q$ cannot stay strictly above this
graph on a punctured initial interval. Above means at a
larger height for the same $x_\lambda$.

**Lower-side claim.** Assume further $(2r-p,-h)$ is a
passage on $f$ and $[-2r,0]$ is in $K$ on the horizontal.
Then $Q$ cannot go below the graph arbitrarily soon, even
with contacts. Thus it must meet $D^+$ arbitrarily near
the tip under these extra assumptions.

#### The lower side

Use opposite pairs $A,P$ and $B,Q$ with
$$
 A=(2r-p_a,-h_a),\quad P=(c,0),\quad B=(p,-h).
$$
Midpoint gives $c=p+w-2r+p_a$. Take a short $A$ interval
from its start and then $B$ in a still shorter interval
from its start, with all heights smaller in absolute value
than the final $h_a$. A genuine horizontal traversal for
$P$ gives slack for all pins $Q$ in any compact inner
interval sufficiently close to the start. Indeed
$p+w+p_a>0$, and we shorten first into the pure punctured
interval just right of $-2r$. The remaining equations are
$$
 h=H+h_a,\qquad G(p,h)-G(w,H)=2p_a(p-w).               \tag{AC6}
$$

For a pin below the graph this has odd degree. On the
initial $A$ face at $h=H$ the second residual has sign
that of $p-w$, thus of $x_\lambda(p,h)-x_\lambda(Q)$.
At the cut of the face where these projections agree,
the first residual $h-H$ is strictly positive, and it
starts strictly negative. At final $A$ or initial $B$
the height residual is strictly negative. At final $B$
on its zeros the second residual is positive by taking
$Q$ small compared with that end and using
$4r-p-w-2p_a>0$. Count crossings of the negative second
residual axis, interpolating to strict crossings if needed.
There is no degeneracy by the abscissa separation of $AP$
and opposite signs of the two other heights.

At every root $h_a>0$,
$$
 p-w=-\frac{(h+H)h_a}{4r-p-w-2p_a}<0,\qquad
            x_\lambda(p,h)>x_\lambda(Q).
$$
Consequently when pins tend to any position on the
graph, $h_a$ tends to zero. Otherwise strict order would
give $G(p,h)\ge G(w,H)$ there, contradicting (AC6).

Exhaust any component below the graph by overlapping
compact inner intervals. Its left end lies on the graph,
possibly at zero. As in AC3 the pin test gives a link
with genuine $P$ on each such interval. The pin is
horizontal with $h$ fixed on the witnessing family, or
lies on a line with slope
$$
           dw/dH=h_a/(4r-p-w-2p_a)>0 ,
$$
or lies on a conic $(w-e)^2-H^2=\mathrm{constant}$,
$e=2r-p_a$. These are the parallel, common direction and
complementary alternatives. Thus the entire pin support
is fixed by overlap. In the first case $h_a=h-H$ too is
fixed on each witnessing family. Sending the interval
ends to the left end forces $h_a\to0$ at those witnesses,
hence a zero slope in the oblique case or $e=2r$ in
the conic case. Both are impossible at a fixed inner pin.
In the horizontal case take witnesses also at a fixed inner
pin to get $h_a=0$ there, again impossible.

#### Ordering the two folded slots on the upper test

Suppose $Q$ stays strictly above. As in R §84 set
$$
 A=D^+(a),\quad P=Q(t),\quad B=D^+(b),\quad
 C=\begin{cases}(c,0)&c\le0,\\D^-(c)&c\ge0.\end{cases}
$$
Use opposite pairs $AP,BC$ and require
$$
       0\le b\le b_0,\quad -l\le c\le b,\quad 0\le a\le a_0 .
$$
First choose the horizontal length $l$, then $b_0$
so small that all $p$ are smaller than $l$, then
$a_0$ very small compared with **both** coordinates
at $b_0$. Use positive pin times much smaller still.

The midpoint equations cannot escape at $b=b_0$,
using heights if $c\le0$ and abscissas otherwise,
nor at $c=-l$. At $b=c$ the heights would sum to
zero. If $b=0$ the horizontal sum is nonpositive.
The degree of midpoint in $b,c$ is odd by deforming
both coordinates to linear functions with the same
end values on $[0,b_0]$, keeping $A,P$ unchanged.
Indeed in the linear case there is a unique solution:
in the $D^\pm$ pieces use sum and difference, or
use height then abscissa for the negative ray.
The affine maps of the two triangles agree on the
seam and have the same nonzero determinant sign.

At midpoint
$$
                     |B|^2-|C|^2>0 .
$$
For $c\le0$ use the positive horizontal sum. Otherwise
$h_b>h_c$ and $b>c$, so the inequality follows from
the order of $G$ since
$p_b-p_c\ge-\bar h(h_b-h_c)/(2r-\bar p)$.

Thus $(P-A)\cdot(B-C)$ is positive at $a=0$ and negative
at $a=a_0$ by taking $P$ small, giving odd degree for
the three tests. At roots with $P=0$ necessarily $A=0$,
and then all four slots are at zero. Otherwise all
solutions have positive area.

Take $B,C$ on the fine mesh and $A,P$ on the coarse
one. As in R §§83–84 obtain a link from total collision
to positive pin time, working first on compact intervals
of positive times with a fixed upper end. No limiting
single assignment can make this connection since $A,P$
are both moving in the open first quadrant from zero,
with no common subarc. Indeed different parallels cannot
meet, perpendicular lines cannot both enter the open
quadrant and a regular branch has at most one such germ.
Hence by N §§2–3 the limiting exact marks include total
collision and a positive tuple. Use the aligned continuum
of N §3 in the individual projections. We retain the
folded order $b>c$ at every nonzero member. Even if order
is omitted in interpolation, equality forces zero by the
heights. Thus we can use the closure of the component of a
positive ordered mark off zero, reaching zero by boundary
bumping. The only degeneracy in this ordered set is zero.

#### Two last levels and the earlier record

Let $e=(\alpha,\beta)$ be the fixed direction of $B-C$.
Both entries are strictly positive: use a first attainment
of a small positive record by $p_b$ in the $B$ projection
from zero. Then $p_b>C_x$ and $h_b>C_y$. Write
$$
          \xi=\alpha x+\beta y,\qquad
          \eta=-\beta x+\alpha y.
$$
Use unsubscripted $\xi,\eta$ also for the center of
a tuple. In particular
$\xi_A=\xi_P=\xi,\ \eta_B=\eta_C=\eta$.
Work on a component off zero with zero in its closure.

We claim
$$
                     \eta_P>\eta_A,\qquad b>a .
$$
Each comparison has constant strict sign, since $A\ne P$
and $\xi_B>\xi_A$. To see the first, take arbitrarily
early $a$ that are last attainments of positive levels
of $\xi$ on the short $D^+$ interval. They exist since
$\xi$ is strictly positive thereafter. The parameter
occurs on the component and the corresponding $P$
approaches zero as $a\to0$, by compactness and
$\xi_P=\xi_A$. If $\eta_P<\eta_A$, take
$0<\lambda<\min(S/r,\beta/\alpha)$. The strict upper
side persists in this projection by continuity of
the graphs and absence of contacts. Now
$x_\lambda(P)>x_\lambda(A)$ and the point of $D^+$
at $x_\lambda(P)$ has $\xi<\xi_P$, contrary to the
last level. Similarly take $b$ at an arbitrarily early
last attainment of a positive $\xi_B$ level. Since
$\xi_A<\xi_B$, we have $a<b$.

It follows that $\eta_B>\eta_A$. If $\eta_B$ ever
became negative use its first negative record as a
function of the $B$ time from zero. This contradicts
$a<b$. In fact $\eta_B>0$ at every positive time,
since $\eta_A$ uses the earlier part of this same
graph. Thus $C=(-\eta/\beta,0)$ on $L$.

#### Recovering the graph order

The center is now determined by $b$. Its coordinates
lie on countably many coordinate lines. Here are the
limit details as in R §84. At all sufficiently late
intermediate limits the directions are already exact
by N §4 and diagonal selection. In such a limit use
N §5 with $BC$ fine. The exact marks have centers
on countably many coordinate lines. Between successive
marked $B$ times use N §3 as in N §7 to get one
coordinate line on each gap, at every time for which
the center is unique in the individual projections.

Indeed a gap uses a bridge on one assignment avoiding
the exact direction, joining the two sides of the gap.
The interpolation there moves the center on one
coordinate line. Each interior positive $b$ of our
initial interval occurs between the extreme marked times
at some late intermediate limit. There $B$ is already
on $f$ and $\eta_B>0$ uniquely specifies $C$ on the
negative ray. Take the countable union of these lists.

In terms of the center
$$
 p_b=2\alpha\xi+\frac{\alpha^2-\beta^2}{\beta}\eta,
       \qquad h_b=2\beta\xi+2\alpha\eta .
$$
Choose $\lambda>0$ small so the coefficient of $\eta$
in the strictly increasing $x_\lambda(B)$ is nonzero.
On a countable union of coordinate lines the two
summands of this linear form must be nondecreasing.
Indeed on a drop of one summand the first hits of
intermediate values would yield uncountably many pairs
strictly ordered in both coordinates. The coefficient
of $\eta$ must therefore be positive since $\eta$
starts at zero and becomes positive. By taking
$\lambda$ arbitrarily small this gives $\alpha\ge\beta$.
Thus $p$ is nondecreasing and $h$ strictly increasing on
an initial interval, allowing vertical pieces.

#### A last pin

Write $p=p(y)$ with $y=h$. Use $A=(p(k),k)$ with
$k<h_P=H$ since $\eta_P>\eta_A$ and $\xi_P=\xi_A$.
Also $w<p(k)\le p(H)$ and $B=(p(H+k),H+k)$, while $C$
is strictly on the negative ray. Thus the root is in
the open pin test of R §81. We recall why this is
impossible even with vertical pieces.

For each sufficiently small pin $P$ in this component
use the height of $B$ to bracket $H+k$, and
$0\le k\le H$. The residual
$$
      (p(k)-w)(2p(H+k)-p(k)-w)+k^2-H^2
$$
has opposite strict signs at the ends. At any zero
$0<k<H$ and $p(k)>w$. Indeed $p(H+k)\ge p(H)>w$.
The zero is unique, since where $p(k)>w$ the expression
strictly increases, by increasing $p(H+k)$ first and
$p(k)$ second. The corresponding $C$ is the strictly
negative output above, so use a genuine ray interval
with slack at all roots. Fix the end windows locally,
giving odd degree and uniform clearance on short pin
intervals. One may use the variable upper bound $H$.

N and G show that $k$ is locally constant. In the
horizontal parallel case it is fixed by the support of
$A$. For perpendicular supports at $B,C$ the $B$
abscissa is fixed at some $e$, and the complementary
level $(p(k)-e)^2-k^2$ fixes $k$ since $p(k)<e$
at the solutions. There is no attachment as in AC3
since the $B$ height is positive and $C$ has smaller
abscissa. In the common direction case $A,P$ are on
a fixed line of strictly negative slope, again fixing
$k$. Thus the unique scalar is fixed on each short pin
interval. This is impossible on the full punctured
initial interval in the $P$ projection since
$0<k<H\to0$. This proves the upper-side claim.

### AC7. No second positive-inward lower arm

Use AC6 including the extra hypotheses of its lower-side
claim. No further arm on $f$ can leave zero as
$Q=(w,-H)$ with $w\ge0,\ H>0$ thereafter.

Use exactly the lower-side pin test of AC6, this time
$h_a=H+h$ with the second equation of (AC6) unchanged.
At $h=0$ the second residual is strictly negative, and at
the fixed far end it is positive for sufficiently small pins.
Thus every compact inner pin interval off $D^-$ has odd
degree by the two bracketings and horizontal elimination.
In particular the witnesses have $h_a\ge H>0$, even at
limits over positive contact heights. The support alternatives
are as in AC6, except that a line for the pin in $(w,H)$
has small **negative** slope
$$
                   -h_a/(4r-p-w-2p_a).
$$
A conic has small negative slope too and is a level of
$G(w,H)-2p_aw$. All these absolute slopes can be taken
less than $\min(\lambda,1)$ by shortening first.

Consider a component of the pins missing $D^-$, shortening
so that either it starts at zero or both ends are contacts.
The first alternative is impossible. A horizontal has positive
height, an oblique line through zero has negative slope, and
a level $G-2p_aw=0$ misses $w\ge0,\ H>0$ close to zero.
In the second alternative the endpoints are distinct by
injectivity on any of these supports.

Label the ends $1,2$ in increasing order on $D^-$ folded
to $D^+$, and put $f_i=G(w_i,H_i)$, so $f_1\le f_2$.
On the gap, $x_\lambda$ is strictly monotone. In the
nonhorizontal cases $H$ increases and $w$ decreases
in this ordering. Thus a conic is impossible since
$G$ then strictly decreases.

For a horizontal use just the $D^-$ interval between
the contacts for $B$. At either end the second residual
of (AC6) has the sign of $p-w$ on the height equation,
giving opposite strict signs on the two ends for all
interior pins. As in AC3 exhaust the pin interval.
On each horizontal family the $B$ height $h$ is fixed.
Take a common limit $h_*$ of these heights. At end 1,
$G(p,h_*)\ge f_1$ implies $p\ge w_1$ by (AC6), thus
$h_*\le H_1$ by the same equation. At end 2 the reverse
inequalities give $h_*\ge H_2=H_1$. At any fixed inner
pin the same limiting height forces $p=w$, a contact.

Finally take a pin line of strictly negative slope.
$G$ on the line is strictly convex in $H$. If $f_1<f_2$,
take the final open subinterval where $G>f_1$. We have
$G<f_2$ throughout. Again use the $B$ interval between
the contacts. At $B$ end 1 the residual is negative
since $w_1>w$, and at end 2 it is positive since $w_2<w$.
On each resulting link the $B$ positions are on the
same line as the pins. Take limits over compact pin
intervals exhausting the indicated subinterval. At its
first end the pin value is $f_1$, so $h$ at that end is
at most the pin height, and at its final end $h\ge H_2$
as in the horizontal case. Thus $B$ covers a point
of the open pin interval, impossible.

If $f_1=f_2$, then $G$ is constant on $D^-$ between
the contacts. For interior pins sufficiently close to
end 2 the same strict signs hold. At $B$ end 2 use
$G<f_2$, and at end 1 use $w_1>w_2$ and a fixed
positive lower bound for $p_a$ since $h_a\ge H$.
Again $B$ must be on the pin line. It can meet the
level $G=f_1$ only at the two contacts, both excluded
by the strict signs. This completes the proof.

### AC8. The antipode of a prescribed germ

In AC6 suppose a point-reflected copy of either $D$ arm
about the tip also occurs as a passage on $f$. Then
$p=h/\sqrt3$ initially.

Use height sign so that the additional arm has positions
$Q_t=(-p_t,h_t)$. At every small height admitting genuine
crossings the two abscissas $\pm p_t$ obey
$p_t\le h_t/\sqrt3$. Otherwise the common translation
$$
               (-\sqrt{4p_t^2-h_t^2},-h_t)
$$
puts both on genuine negative-ray interiors. This is the
same horizontal two-output test as R §81. The bound extends
to all positions by continuity, using both ends on constant
intervals of height, as the abscissa there is monotone.

Write $H=h_t$ and suppose $p_t<H/\sqrt3$. Pin $Q_t$ in
opposite pairs $A,P$ and $C,Q_t$ with
$$
                  A=D^+(a),\quad C=D^+(c),\quad P\in L.
$$
Use $0\le c\le t,\ c\le a\le a_0$ with $t$ so small that
$h_{a_0}>H+\max_{[0,t]} h$. The equations after horizontal
elimination are
$$
 \begin{split}
    h_a&=H+h_c,\\
    R&=(p_c+p_t)(2p_a+p_t-p_c)+h_c^2-H^2=0.
 \end{split}
$$
The first equation has bracketing ends in $a$. On its
zeros the second residual is negative at $c=0$ by the
strict bound for $p_t$ and weak bound for $p_a$. At $c=t$
it is $4p_a p_t>0$. Thus the degree is odd.

At every root $h_c<H$, since otherwise the order of $G$
gives $p_c\le p_t$. The horizontal output
$p_c-p_t-p_a$ is strictly negative. Indeed if $p_c-p_t \ge p_a$ the same order gives
$$
  (4r-p_c-p_t)p_a\le H^2-h_c^2\le(p_c+p_t)p_a ,
$$
impossible. Use a genuine horizontal traversal with slack,
and keep the same windows on a small closed pin interval.
The two diagonals stay separated from zero.

By AC3 or R §81 the pin interval is horizontal or lies
on a line of strictly negative slope in plane coordinates
or on a conic $(x-e)^2-y^2=\mathrm{constant}$ with
$e=p_a>0$. Indeed the $C,Q_t$ line in a common direction
has strictly negative slope since $h_c<H$, and in a
mixed principal part $A$ is on the vertical at $e$.
An attachment is excluded since $h_a>0$ and $P_x<0$.

Exhaust each component of $p<h/\sqrt3$ near the start.
On each nonhorizontal support both $p,h$ increase
strictly, by the support equations and the order of
$x_\lambda$. A horizontal component cannot start at zero
or have both ends on the equality ray. Discard a possible
component ending at the far end by shortening. Thus both
$p,h$ increase strictly on an initial interval, using
the same order on the equality set. R §81 now applies
to the additional arm, giving
$-p=p-\sqrt{p^2+h^2}$ as claimed.

### AC9. A restriction on any excursion paired from zero to zero

This is a consequence of (89) in the [steps](several-axes.md).
Suppose two whole excursions at zero are paired by reflection
about a line through zero, missing the line in their interiors.
Use width $X>0$ and signed ordinate $Y$ along that line.
The supports on the line are maximal walk traversals
$$
          [-L,-a],\qquad [b,R],\qquad 0<a<L,\quad 0<b<R,
$$
bracketing $2Y$ by their sum. Use the following orders from
the turn tests in the steps:
$$
 S_0=\max(J_{-L},J_R),\qquad T_0=\min(J_{-a},J_b),
 \qquad J_c=X^2-(Y-c)^2.
$$
Here $S_0$ is monotone on each interval avoiding
$Y=(R-L)/2$. If $R-L\ne b-a$ it has no peak above two lower
values. On each interval avoiding $Y=(b-a)/2$, $T_0$ has
no peak above two lower values, and it is monotone if the
two extreme bracket heights are also avoided.

**Claim.** If $L=R$ or $a=b$, then both equalities hold.
More generally, $L>R$ forces $a>b$.

For $L=R$ and $a\ne b$, the no-peak bound
$S_0\le -R^2$ is impossible near zero since
$S_0=X^2-(R-|Y|)^2$. Suppose $L>R$ and $a\le b$.
The endpoint values give $S_0\le-R^2$. Hence the interior
ordinates have a single strict sign, necessarily negative
since a small positive ordinate is impossible by this bound.
We also have $T_0\le-b^2$ throughout since $Y<(b-a)/2$
in the open excursion. Both bounds hold up to the endpoints
by continuity.

Take the two germs at the opposite ends of one excursion.
Use coordinates $(q,v)$ with $v=-Y$ pointing toward the
longer support, $q=X$ on the excursion. On the two germs
the functions
$$
       H_b=2bv+v^2-q^2=-b^2-T_0,\qquad
       H_R=2Rv+v^2-q^2=-R^2-S_0
$$
are nondecreasing from zero by the orders. Indeed the germs
avoid both changes of anchor on punctured intervals and
$Y=0$ is strictly within the extreme heights. The longer
support has $(0,R)$ interior, and there is a departure
from $(0,-R)$ off the shorter support by maximality.
Use the two reflected germs if necessary to put that
departure on their positive side. Now (89) with $B=R$,
$A=C=b$ gives a contradiction. Interchange the two
ends of the axis if $L<R$.

### AC10. The whole excursion containing the shifted vertical

Under the hypotheses of AC9 with either pair of ends
tied, put the lower terminal $O$ at zero with upward
ordinate in the original coordinates, the other terminal at
$U=(r,s)$, $r,s>0$. Suppose one excursion has the following
portions, in the indicated order or the reverse, for $S>s$.

* It sees $(0,-2s)$.
* It follows $K=(-V,-k-s)$ from $(0,-2s)$ to $(0,-S-s)$
  with $V>0,\ k>s$ in between.
* It traverses the vertical to $(0,-S+s)$, then follows
  $F=(V,-k+s)$ in reverse parameter order to zero.

**Claim.** Only horizontal reflection is possible. That too
is excluded if $k^2-(r+V)^2$ is nondecreasing in the direction
$k=s$ to $k=S$, and the walk has $(V,k+s)$ with distinct
visits at both ends from those on the horizontal reflection
of $K$. No condition on the location of the radial supports
within the time gaps is used.

By AC9 write $L=R$, $a=b$. Choose the line direction
$(\cos\theta,\sin\theta)$, $|\theta|<\pi/2$, possible since
the line misses the vertical portion.
Put $c=\cos\theta$, $t=|\sin\theta|$, and
$z_\pm=S\pm s$. The bracket at $(0,-z_+)$ gives
$R\ge a+2z_+t$. On the vertical the value at $(0,-z)$ is
$$
                     z^2\cos(2\theta)+2Rzt-R^2.
$$
Its derivative is at least $2z$ for $0<z\le z_+$.

For $\theta>0$ we have $Y<0$ from $(0,-2s)$ along $K$
and through the whole vertical to $(0,-z_-)$. Both
$2s$ and $z_-$ are smaller than $z_+$. The three values
contradict monotonicity on this portion.

For $\theta<0$ we have $Y>0$ across the vertical including
short adjacent pieces of $K,F$. Thus $S_0$ is nonincreasing
from $K$ through the vertical to $F$. At $k=S,V=0$ both
$S_0(K)$ and $S_0(F)$ have strictly positive partial
derivative in $k$, by the derivative on the vertical.
Their partial derivatives in $V$ are respectively
$$
              2c(2z_+t-R)<0,\qquad 2c(R-2z_-t)>0.
$$
For a parameter sufficiently close to the vertical with
$V>0$, the bound $S_0(K)\ge S_0(0,-z_+)$ therefore gives
$k>S$, whereas $S_0(F)\le S_0(0,-z_-)$ gives $k<S$
at that same parameter. This proves the first claim.

Finally suppose $\theta=0$. On $K$ the height is
$Y=-V<0$ in the open interval. Thus
$$
                          S_0=(k+s)^2-(R-V)^2
$$
is nondecreasing by its endpoint values. The horizontal
reflection of $K$ gives a passage $(-V,k+s)$, hence with
the additional passage a reflected pair between distinct
axial positions. But
$$
 \frac{R[k^2-(r+V)^2]+r S_0}{R+r}
        = k^2-V^2+\frac{2rs}{R+r}k+\mathrm{constant}
$$
is nondecreasing. This contradicts the
one-anchor lemma[†](#ref-one-anchor-lens)
in the translated height coordinate $k$.

For example in the one-return application the visits
at $(0,2s)$ are distinct because the two continuing arms
are on opposite sides of the vertical. At $(0,S+s)$ the
reflected $K$ continues vertically down and the positive
passage continues vertically up. Thus they too use
different visits.

### AC11. A point-reflected arrival at two equal lower ends

Use coordinates $(q,v)$ with horizontal abscissa $q$.
Suppose there are vertical traversals on $f$ from
$(0,\pm B)$ toward increasing height, $B>0$, and matched
passages from these two positions
$$
                           \pm(d,B+\eta)
$$
starting with $d=\eta=0$. Require nonzero $d$ arbitrarily
early. Suppose near zero we have two passages $X,Y$ on
different time sides, available also with their reflections
in the vertical. On their positive sides write
$X=(x,u),Y=(q,v)$ with both coordinates strictly positive
after start. Suppose
$$
   H_B(w,z)=2Bz+z^2-w^2,\qquad M_B(w,z)=2Bz-z^2+w^2
$$
are nondecreasing on each, and some smooth function $G$
with both partial derivatives strictly positive at zero
is nondecreasing on $X$.

**Claim.** These hypotheses are inconsistent.

Both $u,v$ increase strictly by adding the two orders
and using absence of pauses. Use them as parameters.
$M_A(X)$ increases strictly for **every** $A$ sufficiently
near $B$, in sufficiently small windows. Indeed if $x$
decreases its loss is at most a constant times the gain
in $u$ by $G$, so $x^2$ cannot cancel the gain of
$2Au-u^2$. We can also use $u-tx$ as a strictly increasing
coordinate on $X$ for all negative $t$ of sufficiently
small absolute value.

After taking a small enough window on the matched
arrivals, a zero of $d$ has $\eta=0$. Otherwise one of
the two passages hits the interior of its continuing
vertical, impossible by S. Thus use a nonzero component
from such a zero, reflecting horizontally if necessary
so $d>0$. Write $A=B+\eta$.

#### Two long positions and two short positions

Our long pair will be $D=(d,A)$ and $T$ on the vertical
from $(0,-B)$, or $D=(d,-A)$ and $T$ on the vertical
from $(0,B)$, reflecting the transverse coordinate of
the configuration for the second choice. For the short
pair use $X,Y$ with signs $\sigma,\tau=\pm1$ on their
abscissas. Thus
$$
 d=\sigma x+\tau q,\qquad
 T=(0,u+v\mp A),\qquad
 \begin{cases}
   M_A(X)=M_A(Y)&\text{at }D=(d,A),\\
   H_A(X)=H_A(Y)&\text{at }D=(d,-A).
 \end{cases}                                                   \tag{AC11}
$$
We will have slack for $T$ inside a small punctured
genuine vertical. Use W on the other three passages.
Tests of odd degree in three equations at a moving pin
give connected positive families across compact pin
intervals with boundary clearance, by N §§1–2.

Here are the assignment rules for such families.

1. On a single principal assignment the $T$ support is
   vertical. At a fixed stage some moving part on one
   gate is principal, by G §§5–6. Its nongate $T$ moves
   and is on the vertical. In detail take a nontrivial
   subcontinuum in one gate condition, by the finite
   closed cover and boundary bumping in an open part.
   It cannot just be a mirror length interval inside
   a principal assignment: the changing opposite
   positions on one common line would be on distinct
   prescribed lines or a nonlinear support. Thus use
   the moving principal part. Consequently the
   assignment gives either vertical parallels or
   $D$ horizontal with the shorts on one constant
   level of the displayed quadratic. A fan would
   require equal lengths, impossible. For the second
   limit use N §2.
2. On compact tests with $d$ separated from zero,
   a network has one short line of small nonzero
   slope
   $$
            t=\frac{d}{u+v\mp 2A}.
   $$
   In fact the common mirror direction is oblique,
   arbitrarily close to vertical for the long pair.
   A varying part off it would have the vertical $T$
   support by the same principal argument, impossible
   for an attached assignment aligned with this
   direction. Thus all members have the exact direction.
   The short-line coordinate $u-t\sigma x=v-t\tau q$
   is fixed by any short gate, or by a $D$ gate since
   then $T$ is fixed by direction and the vertical.
   There is no $T$ gate. Finitely many possibilities
   at each stage and connectedness prove the assertion.
   In particular $D$ lies on the reflection of the
   vertical in this fixed short line. Its absolute
   slope in abscissa over height is $2|t|/(1-t^2)$.

The rules pass to limits of the pin intervals as long
as we keep positive clearance from collisions and the
plane tuples vary. In particular a pin running in $D$
over a component from $d=0$ to a fixed $d>0$ forces
the principal case if the tests apply on compact inner
intervals exhausting it. Indeed a sequence of networks
would give a constant limiting direction with vertical
and nonvertical witnesses. This last reasoning can be
applied first at each compact interval, then letting
them increase, since the slope formula at the two ends
has disjoint ranges.

#### Contacts using opposite signs

Suppose $X$ and $Y$ have common positions arbitrarily
near zero. The contact set in height is totally disconnected
by N §2 and the graph property. Use a small gap between
contacts in that order. At one of its two ends, say
height $u_0$, $M_B(Y)$ cannot be constant for any
interval into the gap. Indeed an initial plateau gives
$q<x$ at the same heights immediately inside, by the
strict order on $X$. A final plateau gives $q>x$.
Both together would force an interior contact.

Use $D=(d,A)$ as a pin, with $\tau=-\sigma$.
The $X$ window is a short interval about $u_0$, with
$Y$ going from $u_0$ a shorter way into the gap.
Uniformly for $A$ close to $B$, the scalar equation
in (AC11) determines $u$ uniquely and continuously
with slack, since the range on $X$ strictly brackets
that on $Y$. At the first end $x=q$. At the other end
$x\ne q$, since equality at the same scalar level
would force equal heights as well. Choose $\sigma$
so that $\sigma(x-q)>0$ there, and take $d$ uniformly
smaller. This gives odd degree for the three tests:
first use the vertical output, then on the scalar
roots interpolate the horizontal bracket to the one
with $u$ eliminated, and use the strict scalar bracket.
$T$ is strictly inside the required punctured traversal
since the two heights are close to $u_0>0$ and
$|A-B|$ is chosen afterwards. The opposite short
signs give a uniform positive area bound.

Use compact pin intervals from $d$ tending to zero
to a fixed positive $d$, on the chosen component.
The rules give a limiting principal assignment with
$D$ horizontal since its abscissa varies. Thus $A=B$
on this assignment and $M_B$ on $Y$ is constant.
At the witness with $d=0$ the shorts have equal
unsigned abscissas and hence equal heights. Thus
they are the contact at $u_0$. At the other witness
the $Y$ time differs by uniqueness of $X$. The
intervening $Y$ interval therefore contradicts the
choice of $u_0$.

#### A whole departure using equal signs

Now shorten the two arms so there are no contacts
off zero. We show that the positive component of
the departure is locally on a single line at every
sufficiently early point. Fix $d>0$ there.
If $\eta\le0$, use $D=(d,A)$, and if $\eta>0$,
use $D=(d,-A)$ after reflecting. In either case
use $\sigma=\tau=1$.

Pin on a small closed interval of $D$ about the
selected point. The degree is odd in (AC11).
For clarity, use short windows on $X,Y$ from zero
to fixed positive positions, with both final widths
larger than any $d$ in the test. In the first case
$M_A$ is strictly positive off zero on both arms.
In the second $H_A$ is strictly positive by $A>B$
and $H_B\ge0$. On the initial faces the scalar
brackets thus hold on the horizontal roots. Replace
the scalar difference by $u-v$ there by linear
interpolation, since neither final face can have
a horizontal root. On the equal-height diagonal the
horizontal sum starts at zero and ends above $d$
using a common terminal height. Equivalently one
may interpolate the two widths to increasing linear
functions with their given terminal values after
the scalar replacement. The vertical output is
inside the required traversal: the height above its
start is $u+v-\eta$ or $u+v+\eta$ respectively.
At $\eta=0$ restrict the pin interval after noting
the positive minimum of $u+v$ on the horizontal
roots at this $d>0$. These vertical checks can use
an enlarged range first and excision. Separation
from degeneracy follows from absence of contacts.

The rules now place each pin interval on a vertical,
a horizontal or a tilted line of slope $O(d)$ in
abscissa over height. Overlap fixes the line since
there are no pauses. A vertical cannot reach zero
abscissa, and a tilted line is impossible by the
slope bound at arbitrarily small abscissas. Hence
$D$ is horizontal through height $B$.

Finally use that horizontal departure in the
first comparison with equal signs and pin **$X$**
on a compact nontrivial interval sufficiently close
to zero. Use genuine horizontal and vertical
traversals for $D,T$ with slack on the punctured
rays. Indeed $M_B(X)>0$ is small compared with the
last $M_B(Y)$ on a fixed short $Y$ interval, and
the horizontal output $d=x+q$ stays strictly
positive and small. Thus the scalar and two linear
brackets give odd degree. There is no contact.
The two genuine straight slots exclude parallel
assignments. The perpendicular case requires $M_B$
constant on $X$, impossible. A network requires
$u-tx$ constant on $X$ with $t$ small and negative,
also impossible. This proves AC11.

### AC12. A crossed tie and the tangent at the long end

Use the physical coordinates of AC10, this time assuming
that the two supports in AC9 overlap radially only at
one positive value $B$, namely
$$
                    [-B,-b],\quad[B,L],\qquad 0<b<B<L .
$$
Denote the width and height coordinates by $q,v$ with
$q>0$ on the excursion of AC10. Use the additional hypotheses
of AC10 on $K,F$, and the following one-return configuration.

* The excursion starts with $-\Lambda$ from zero through
  $-U$ to $(0,-2s)$, then runs through $K$, the vertical
  and reversed $F$ as there.
* The walk has $\Lambda$ as well. Its part from $U$ to
  $(0,2s)$ is the reflection in $y=s$ of a walk passage
  $D=(x,y)$ from zero to $U$, used in reverse. On $D$
  we have $x>0,\ 0\le y<s$ in the interior.
  Its reflection in the physical vertical is also on the
  walk, and $D$ continues to the right horizontally at
  $U$ on a different visit from $\Lambda$.
* There is no initial straight interval on the excursion
  from either end. In particular $S\ge3s$, since
  otherwise $(0,-2s)$ is inside the vertical traversal
  at a separate time.
* There are point-reflected arrivals at the support ends
  $\pm B$ as in AC11, with nonzero width arbitrarily
  close to these ends.

Write $X=F$, $Y=-\Lambda$ for the initial arms from the
two ends. Put
$$
                  p=(L-B)/2,\qquad p'=(B-b)/2.
$$
Then $0\le v\le p+p'$. Near zero the controls are
$$
             S_0=-B^2-H_B,\qquad T_0=-B^2+M_B .
$$
$M_B$ is nondecreasing on either germ by the no-peak
property since it starts at its strict minimum.
The other function $H_B$ is monotone on each germ.

**Claim.** Necessarily $p=p'$. From zero $H_B$ must be
nondecreasing on $Y$ and strictly negative off zero on
an initial interval of $X$.

Indeed if $p\ne p'$ then $H_B\ge0$ near both ends by
the no-peak rule on $S_0$ with equal end values, so
$H_B$ is nondecreasing on both germs. Whenever both have
this order, $v>0$ there and AC11 applies: the function
$G=k^2-(r+V)^2$ on $X$ has gradient $-2U$ at zero.
Its $q$ derivative is positive since $-U$ is on the
excursion. For clarity, AC11 needs only this derivative
positive and the $v$ derivative bounded, as seen in the
loss estimate at its start. Consequently $p=p'$ and on
one germ $H_B<0$ off zero after shortening. On that germ
$v=O(q^2)$, and $q$ is strictly increasing. In fact
$q^2-v^2=(M_B-H_B)/2$ increases, and a decrease of
$q$ with a decrease in $v$ would also decrease $M_B$.
Equality on an interval is excluded by the two orders
and absence of pauses.

Use the orthonormal coordinates
$$
               e=(\epsilon c,-t),\qquad n=(-\epsilon t,-c),
     \qquad v=e\cdot z,\quad q=n\cdot z,
     \qquad c^2+t^2=1,\quad\epsilon=\pm1 .
$$
Here $c>0$ since the vertical portion has $q>0$,
and $t>0$ by $v\ge0$ on the vertical and on both
$F,K$. In these coordinates
$$
\begin{array}{lll}
 &q&v\\
 K & c(k+s)+\epsilon tV & t(k+s)-\epsilon cV\\
 F & c(k-s)-\epsilon tV & t(k-s)+\epsilon cV .
\end{array}
$$
Write $z_\pm=S\pm s$. At $(0,-z)$ in the physical
vertical choose $A=B$ when $tz<p$, and $A=L$ when
$tz>p$. This chooses $T_0$ below and $S_0$ above. The
function
$$
                    J_A=(c^2-t^2)z^2+2Atz-A^2
$$
has positive derivative there, as $A>2tz$ from
$B>2p$, $L>4p$. Thus if $tz_+\ne p$, this control is
nonincreasing from the end of $K$ onto the vertical,
and if $tz_-\ne p$ the corresponding control is
nonincreasing from the vertical onto reversed $F$.
The low portion is strictly between the extreme heights
locally, as required for monotonicity of $T_0$.

#### If the $Y$ germ is tangent

Suppose $H_B<0$ initially on $Y$. In the $(-q,v)$
coordinates the two passages $\Lambda$ and the reflection
of $Y$ in the $v$ axis start with common positive
horizontal direction. Their open initial time windows
are disjoint: coinciding time sides would require $v=0$
on an interval from zero, excluded. The second passage
has increasing horizontal coordinate. Thus the
[height theorem following (82)](several-axes.md)
applies to the entire matched pair through $K$.
In particular $v$ is nondecreasing and strictly positive
off zero from $Y$ through $K$. Indeed its positive
components cannot have both end values zero, since
$q>0$ throughout, and no initial ray occurs.

If $\epsilon=1$ and neither of $tz_\pm$ equals $p$,
the monotonicity just obtained for the two controls at
the vertical ends is impossible. Both have strictly
positive $k$ derivative there. Their $V$ derivatives
on $K,F$ are respectively $2c(2tz_+-A)<0$ and
$2c(A-2tz_-)>0$, each with its own $A$. This forces
$k>S$ and $k<S$ at the same nearby parameter.
If $\epsilon=-1$, then $v$ on $K$ increases up to
$tz_+$, so $k<S$ and $q<cz_+$ just before this end.
Thus $tz_+=p$, for otherwise the chosen $J_A$ would
be strictly smaller there than at the end.

It follows that $2st\le p$ since $S\ge3s$. On
$Y=-\Lambda$ up to but excluding $(0,-2s)$ we have
$v<p$. Indeed equality before the end would require
$\epsilon=1$, $2st=p$ and a final interval with $v=p$.
But on the reflected $D$ portion $v=t(2s-y)-cx<2st$.
Hence $S_0$ is nondecreasing to that endpoint and
$$
          q^2\ge v(2B+v),\qquad v/q<1/\sqrt5,\qquad
          t/c<1/\sqrt5 .
$$
Since $v$ is also nondecreasing, $q$ is nondecreasing.
In physical coordinates $\Lambda$ has
$$
                   x=\epsilon(tq-cv),\qquad y=cq+tv .
$$
Its height increases strictly through the whole passage.
Consequently $D$ too is a graph over height.

In fact $x_D/y\to t/c$ at zero. We give the order
checks, using that two disjoint time intervals of the
walk cannot cross stably by uniform approximation by
simple circuits. When $\epsilon=-1$, the order of $v$
on the reflected $D$ portion gives $cx_D\le ty$.
Also $-x_D(y)\le x_\Lambda(y)$ up to height $s$,
since the order is strict at $s$ and a reversal would
be a stable crossing between the two graphs. Their
open time intervals are disjoint since their heights
increase strictly from zero to $s$ and their ends there
differ. The limit now follows from $v=o(q)$ at the
start of $Y$.

When $\epsilon=1$, $x_\Lambda(y)\le x_D(y)$ until
height $s$. Otherwise $\Lambda$ would cross $D$ and its
horizontal continuation stably. Indeed take a height with
strict reverse order and follow $\Lambda$ to just above
$s$. At height $s$ it hits $U$, strictly to the left of
the tip of the horizontal continuation. In the region
above the starting height, the graph $D$ with that
continuation separates this passage from the upper side:
one may close it by the right and lower edges of a
rectangle, or extend the topological crossing a little
at both ends. More explicitly take the bottom below
the strict-order height and close the arc down from the
right end by a path staying to the right of $\Lambda$,
which is possible by the strict order there near $s$
and by taking the path farther right at lower heights.
The two test ends have different indices in this closed
curve, a stable obstruction. These passages use different
visits to $U$, and have disjoint time interiors by the
same height argument after trimming the extensions.

The reflection of $Y$ in the $v$ axis has physical
coordinates
$$
                     (tq+cv,\ cq-tv).
$$
Its height is positive off zero and is $2s(c^2-t^2)>s$
at the end. At a hit of height $s$ its abscissa is
$ts/c+v/c>r$, since $ts-cr>0$ at $-U$ on $Y$.
It must stay weakly to the right of $D$ before the
first such hit. A passage to the left would give a
stable crossing of the graph, using the strict final
order. Indeed the two open passages in $0<y<s$ cannot
overlap in time unless they start on the very same
time side from zero, in which case the first hits of
$s$ could not differ. This gives the other bound on
$x_D/y$ by using the first hit of each small positive
height, again with $v=o(q)$.

Finally take $D$ and its physical vertical reflection
as short arms. Their limiting directions form angles
$\pm\arctan(t/c)$ to the upward vertical. On $\Lambda$
take the open component of $x>0$ through $U$. It begins
and ends on the vertical, allowing zero itself, and
all its angles from the upward vertical are at most
$\arctan(1/\sqrt5)$ by the coordinate formulas. Thus
the short-pair test at (81) of the steps applies on
this component and its negative, with bisector vertical
and both projection margins strict. This is impossible,
proving the claim.

### AC13. Short reflected graphs with no limiting angle

The following comparison uses the continuation argument
of [Matching VIII and X](../matching/matching.md).
Let two short passages on the walk have graphs
$$
                  (w(y),y),\quad(-w(y),y),
         \qquad 0<w(y)\le\rho y\quad(y>0),
$$
where $w(0)=0$, with Lipschitz constant $M$.
Exclude the case $w(y)=y$ throughout an initial interval.
Suppose there are matched long passages
$$
            \pm Z(z)=\pm(V(z),z),\qquad A\le z\le B,
$$
where $A>0$, $V$ is continuous, zero at both ends,
strictly positive inside, and
$$
                         \rho\max V(z)/z<1 .
$$
**Claim.** This is impossible.

#### Cutting the two long copies

Choose $Q>(2M\rho+1)/A$. There are interior cuts
$a<b$ with
$$
 \begin{split}
 V(a+\delta)-V(a)&> Q V(a)\delta,\\
 V(b+\delta)-V(b)&<-Q V(b)\delta
 \end{split}
$$
for all sufficiently small positive $\delta$.
Require the directions of $Z(a),Z(b)$ not parallel
or perpendicular to any line carrying a segment in
$K$. There are only countably many such directions
by the free straight intervals. For $a$ use last hits
of positive levels of $e^{-2Qz}V(z)$ before a higher
value, and for $b$ last hits of positive levels of
$e^{2Qz}V(z)$ after a higher value. On each selection
the ratios $V(z)/z$ are strictly ordered, so both
avoidances are possible.

Take $-Y$ on the negative copy with $Y$ running over
$[a,b]$, and the other slot on $Z$ with parameter
in a slightly larger closed interval still interior
to $[A,B]$. Call the short positions
$D=(w(u),u)$ and $E=(-w(v),v)$. Pin $v>0$ sufficiently
small after choosing a short $u$ range from zero to
$u_*>0$. Consider
$$
                   Z-Y=D+E,\qquad
                   (Z+Y)\cdot(D-E)=0 .
$$
The height component has opposite strict signs at the
two $Z$ ends. The scalar has opposite strict signs at
the $u$ ends by the projection margin. On these two
equations, writing $m$ for the ratio of abscissa to
height on $Z+Y$,
$$
       |w(u)-w(v)|\le M|u-v|
               = Mm(w(u)+w(v))\le M\rho m(u+v).
$$
At a $Y$ end, say $Z(a)$, the other long position is
$Z(a+u+v)$ so $m\le2V(a)/A$, and likewise at $b$.
Consequently the horizontal residual has opposite
strict signs at the $Y$ ends. Interpolating it there
to the parameter test, then using the other brackets,
gives odd degree.

#### Exact ends and shrinking witnesses

Lift the $Y$ ends exactly at the long stages by
Matching VIII §1. Take $v_0>0$ as above, then the
long stage $n$ large, then any $0<v_1<v_0$ and a
sufficiently fine short stage, with errors arbitrarily
small relative to $v_1$. At a fixed pair of such stages
short coincidences are excluded since the exact graphs
are disjoint on these compact tests. The two $Z$ ends
and $u=u_*$ are excluded uniformly. At exact scalar
roots with late stages we have
$$
                           c v\le u\le C v
$$
for fixed $0<c<C$ by the projection margins, including
errors. Thus $u=0$ is excluded as well. By continuation
a positive family joins $v_0$ to $v_1$ or a $Y$ end.

We check that the last exit is impossible uniformly
for large $n$ and sufficiently small relative errors.
Otherwise take $n$ tending to infinity with errors
tending to zero in that sense. At the $Y$ exit both
short positions must tend to zero by the strict end
checks, whereas at $v_0$ both stay away from zero.
No limit on a single principal assignment or unmarked
family can span these scales, by Matching VIII §2.
Indeed a tree of the indicated type or a pair of
perpendicular lines would require initial straight
intervals in the two reflected directions, either
parallel or perpendicular, impossible here. On a
single smooth branch the two initial intervals would
have to use opposite directions or overlap, impossible
by the positive vertical margins and opposite signs
of width.

Thus we have networks. The direction $e$ of $Z+Y$ on
their mirrors stabilizes exactly after extraction by
[N §4](../compact/continuation.md). It is strictly
to the right of vertical, with both short projections
positive by uniform margins. It is parallel or
perpendicular to a line carrying a segment in $K$ by
G §§5–6: a moving mirror uses an actual axis interval.

At the shrinking witnesses the actual direction must
tend to $e$, as in Matching X §1. To recall the details,
if it stays separated take components up to a small
fixed change of direction still missing $e$. These
use single aligned mixed assignments. Both short
positions tend uniformly to zero there, by the same
principal exclusion. The two long positions now vary
macroscopically since their lengths are bounded below
and their directions vary. They have opposite limiting
images. By N §2 stabilize their supports. They cannot
use perpendicular lines and their common hyperbola must
be centered at zero, since it contains a nontrivial arc
and its negative. Hence the short positions use the
two axes $e,Je$ through zero exactly. But $E$ is bounded
in angle away from both by the sign of its abscissa,
the strictly positive tilt of $e$, and the projection
margin, even with the relative errors. This proves the
direction assertion. The exit would therefore have
$e$ in the direction of the chosen $Y$ end, contrary
to its selection.

#### Rotating one initial interval

Fix a sufficiently late long stage. The families now
cross down to arbitrarily small $v_1$. Take connected
crossings in $v_1\le v\le v_2$ with $v_2>0$ so small
that the midpoint cannot be on any of the finitely
many long gate lines missing zero. This is possible
by $u\le C v$ and the short errors. Send $v_1$ to zero
and the short stages to infinity.

In a limit of these crossings there must be limits
of marks at both zero and some positive short height.
Indeed if they miss zero, crossings up to a sufficiently
small fixed positive height can be taken unmarked. If
they are all at zero, start just above all the marks,
at heights tending to zero, and cross to $v_2$. Both
are impossible by the unmarked exclusion just proved.
Formally, first extract the compact sets of marks with
records along with the families. Principal families are
excluded in the same way. The marks have just one
line through zero at each stage by the common direction,
and it can be fixed by the finite list. Its direction
is strictly to the right of vertical as above.

Between marks approaching the two indicated heights,
Matching VIII §3 gives a continuum joining the $D$
positions whose reflection in this line belongs to
the $E$ projection. In the limit it contains the entire
initial graph up to some positive height, by the graph
property. Composing with reflection in the vertical,
a rotation through a fixed nonzero angle of magnitude
less than $\pi$ carries a germ of the positive graph
into that same graph. Take a point of sufficiently small
norm to iterate: all images have the same norm, smaller
than the available height. Its rotation orbit cannot
stay in the first quadrant. This proves the claim.

### AC14. The remaining tangent is impossible

Return to AC12, so $p=p'$, $0\le v\le2p$, and on $F$
we have $H_B<0$ initially. Write
$$
            z=k-s,\qquad D_0=c^2-t^2,\qquad z_\pm=S\pm s .
$$
Since $v_F=o(q_F)$ we must have $\epsilon=-1$ and
$V/z\to t/c$. The initial comparison of
$G=k^2-(r+V)^2$ gives $rt\le sc$.

First $tz_+\le p$. Otherwise $J_L$ is nonincreasing
from the last part of $K$ with $v>p$ onto the vertical
by AC12. But its value at the beginning of this part
is smaller than at the vertical. Indeed at a last hit
$t(k+s)+cV=p$ we have $k<S$ and both $q,v$ are smaller
than at the vertical. The same holds at the start of
$K$ if there is no such hit. In this range $J_L$ strictly
increases in both coordinates.

Also $v_F<tz_-$ throughout the open return. From the
upper bound on $G$ we have
$$
             k-S\le \frac{(2r+V)V}{k+S},
 \qquad t(2r+V)<c(k+3s)\le c(k+S),
$$
using $q_K>0$ and $S\ge3s$. Subtract $cV$ from
$t(k-s)$. Thus $v_F<p$ throughout, and
$$
 S_0+B^2=D_0(z^2-V^2)+4ctzV+2B(cV-tz)
$$
is nondecreasing from zero and strictly positive at
the vertical. This gives
$$
                 z_-D_0>2Bt>4t^2 z_+,\qquad t^2<1/6.
$$

In fact $z$ increases strictly. To verify this take
differences of $G,S_0$ using the derivatives at the
arithmetic midpoint, which is exact for quadratics.
There $0\le V\le tz/c$ and $z>0$. The $V$ derivatives
are respectively negative and positive. A quarter
of the Jacobian determinant in $(z,V)$ is
$$
 B(ck-tr-tV)+D_0(rz-sV)+2ct(kz+(r+V)V)>0 .
$$
Indeed the sum of the first two terms is at least
$D_0z(B-st)/c>0$ since $B>2p\ge8st$. Thus the
increment of $z$ is nonnegative and equality requires
both other increments zero. A constant $z$ interval
would then be a pause.

#### Height order on the third passage

At the junction $(0,-2s)$ of $Y,K$ the control $T_0$
is monotone across the junction, since $0<2st<p$.
In physical coordinates $(-X,-Z)$ it is
$$
       T_0+B^2=D_0(Z^2-X^2)-4ctZX+2B(tZ+cX).
$$
On $K$ we have $X=V,\ Z=2s+z$, so its gain from
the junction divided by $z$ tends to
$4s(1-4t^2)+4Bt>0$. Consequently it is nondecreasing
approaching the junction as well. With $X=x,\ Z=2s-y$
on the negative of the reflected $D$, the displayed
function is therefore nonincreasing from zero on $D$.
Its derivatives in $x,y$ there are respectively
$$
                    2c(B-4st),\qquad -2(2sD_0+Bt).
$$
Use also the nondecreasing order of
$(r+x)^2-(s-y)^2$ on $D$, from the horizontal
support comparison. This is the only additional
order on $D$ needed for AC14.

The two inequalities on increments force $y$ to
increase strictly near zero and $x=w(y)$ to be
Lipschitz there. Indeed by taking derivatives at
the arithmetic midpoint again they bound
$\Delta x$ below by a negative multiple of $\Delta y$
and above by a positive multiple of $\Delta y$, with
bounded coefficients. Equality in height forces
a pause. The upper coefficient can be taken strictly
below $c/t$ since
$$
       \frac{2sD_0+Bt}{c(B-4st)}<\frac ct,
       \qquad B D_0>2st(3-4t^2)
$$
by $B>8st$ and $t^2<1/6$.

Apply AC13 with this graph and its reflection as
short arms, and the two matched copies of $K$ as
long arms, parametrized by height $k+s$. Their
width divided by height is at most $t/c$ since
$v_F\ge0$. The exceptional case $w(y)=y$ initially
is impossible. The reflection of $F$ in the support
line at zero starts in physical direction $(-t,c)$,
strictly between those perpendicular rays and off
their bisector. This violates the sector restriction
of the steps. Thus AC13 contradicts the remaining
case. This finishes the crossed tie exclusion.

### AC15. One protected comparison in the fiber at the return end

This application is local to the one-axis sign problem
at one center, before imposing comparisons to other
centers. Take $O=0$ with no straight ray on $f$ at $O$
and a return as in AC12, with the additional order on
$D$ of AC14. Use the ordinary comparisons of the
[one-axis result](one-axis.md#the-one-axis-result), with the
schedules for its exterior links. We first give two
details of the application of those comparisons to
equal-center ends.

#### A closed excursion in a comparison

Between two aligned reflected collisions at $O$,
the moving slots are matched excursions by the centered
comparison in the steps. There can be many of them.
The two supported slots always interpolate in one
component of $\Sigma$ at their collisions. Take one
nontrivial matched excursion. Its height cannot be
constant since there is no horizontal ray at zero.
Thus at least one supporting interval varies, and
its inner pure cut can be used as in the ordinary
passage reduction of the steps. All maximal vertical
extensions of the two supports miss $O$, even as an
endpoint, again by absence of rays. The two varying
slot argument applies when both slots vary in the
aligned interpolation. In particular it supplies
the orders assumed in AC9 on the excursion. This
uses the whole interpolation to test variation.
For the cut argument it suffices that the limiting
marks and terminal witnesses span the reflected
interval in time. The proof following (27) in the
steps gives exactly this, including for gaps whose
end positions agree.

For a stationary slot the proof at (18) gives the
same conclusion after enlargement, or excludes the
excursion. We detail the change in its end conditions.

1. The other support covers $-e$; orient the heights
   so $e<0$ and the nontrivial support is strictly
   positive. Rescale to $e=-1$ if desired. Throughout
   $Y-e>0$. Reverse the heights for the opposite
   extreme test. Thus the strict separation and
   single-sign conditions in (18) hold.
2. Each use of the impossibility of monotonicity of
   $F=J_e$ follows here just because the end values
   agree. Constancy would put an excursion on the
   branch $Y=e+\sqrt{e^2+X^2}$, returning along
   its own image. Similarly the exceptional singleton
   in the pure vertical position argument would force
   constancy on the interpolation, hence on the excursion.
3. The departure, contact, plateau and crossing tests
   at (18) use only the two active positions, the closed
   bounds, the original witnesses and the local orders.
   In the last alternative the absence of peaks gives
   $F\le -e^2<0$, hence $Y>0$ inside as $e<0$ and
   $Y-e>0$. Thus only an upper contact can support a
   minimum, exactly the case of Z4–5. At no point is
   a strict difference of end values needed.

Consequently every such excursion has two nontrivial
maximal supports and the orders of AC9. If the component
of their opposite times in $\Sigma$ reaches $E^2$,
where $E=f^{-1}(O)$, the overlap of their two positive
radial ranges has either a tied inner end, a tied outer
end, or just one common radius. Indeed without any of
these conditions at least one time is interior to a
straight traversal all along their common radial
interval. No point-reflected match can leave that
interval, by the argument for (27). In the singleton
overlap case orient the axis as in AC12. The two
support times can only continue by a point-reflected
match on their other sides. A continuation along one
of the straight intervals would extend the opposite
one, violating maximality. Thus there are precisely
the arrivals needed for AC11: nonzero width occurs
arbitrarily near the two ends. This argument uses
the monotone graph in the product of excursions,
through the given long pair to its attachment in
$E^2$, as in (2).

#### The comparison to be protected

Write cyclic slot names $A,B,P,C$. Suppose at $O$
the two zero slots are $A,P$ at visits $a,p$,
and the opposite times $b_*,c_*$ have positions
$(0,-S-s),(0,S+s)$. In the application the vertical
traversal at $b_*$ continues up to $(0,-S+s)$,
then along reversed $F$ to the visit $p$, with
$D$ leaving there. The traversal at $c_*$ continues
upwards and on its other side has the positive copy
$(V,k+s)$, then the horizontal reflection of $D$
back to $U$, using the other visit there. Take lifts
$a<b_*<p<c_*<a+1$. We can prescribe sign $+$ at this
state, with the full-gap convention $-,+,-,+$.
Here the ray mark just beyond $U$ on the direct
horizontal at the other end of the switch is in
gap 2 when the corresponding supported time is
farther along that traversal.

If the component of $(b_*,c_*)$ in $\Sigma$ misses
$E^2$, use the clopen adjustment below directly.
Otherwise the two vertical intervals meet radially
only at $S+s$. Thus the attaching pair
$(\beta,\gamma)\in E^2$ is reached on the other
sides of these intervals, with
$$
               a\le\beta<b_*<p,\qquad p\le\gamma\le a+1 .
$$
In fact the first time moves back from $b_*$, since the
path to $p$ uses the vertical. It must be this way
round in the lifts: an interval going positively from
$p$ to $b_*$ would have passed $c_*$, outside the path.
The second time moves from $c_*$ towards the indicated
copy of $U$, in whichever time direction uses that
side. The two matching intervals up to the first hits
of $O$ therefore give exactly $\pm\Lambda$ of AC12
followed by $\pm K$. Neither can cross an intervening
visit of $O$. Put
$$
                           I_*=[\beta,p].
$$
This is one excursion, traversing $-\Lambda,K$,
the vertical and reversed $F$ as required.

Use weight one on $I_*$ alone and (2) of the steps.
We temporarily disregard (1). These provisional signs
are continuous and alternating, with all full-gap
prescriptions. At the designated state
$$
         L(a,p)=H(a)+H(p)=H(\beta)+H(\gamma)=L(b_*,c_*),
$$
so its sign is positive. The last equality uses the
lift along the point-reflected match. This is unaffected
by a shared end of consecutive excursions.

A discrepancy in a same-center comparison requires
movement across $I_*$ by one of its collapsed slots.
Indeed agreement in components is automatic. Of the
other comparisons at this center only the ordinary
reflected motions can be nontrivial, by the reductions
at a supported collision and in the one-axis result.
There is no axial ray here for a supported motion or
cap. Between two ordinary reflected collisions at this
center there is no other center at an intervening zero
by the zero-set argument after (27). If the other pair
has its component in $\Sigma$ meeting $E^2$, apply
the first part of this section to the traversal of
$I_*$. For a tied inner or outer end AC9–10 exclude
the reflection. In the horizontal alternative of AC10
the positive companion of $K$ uses different visits
at the two ends: both adjacent portions at $(0,2s)$
are on the right, and at $(0,S+s)$ its continuation
is vertical upwards whereas the putative reflection
continues downwards. For a singleton overlap AC12–14
give the exclusion. Hence **both** long-pair components
at every discrepancy miss $E^2$.

#### Clopen adjustment away from total collisions

At this center use the closed same-center comparison
relation of the one-axis result with component
replacements included. Its provisional discrepancies
form a compact set. All their ends are nontotal by
the preceding paragraph, and their long pairs project
to a compact subset of $\Sigma$ in components missing
$E^2$. When the designated pair itself misses the
components of $E^2$, start with the ordinary weight
test instead and include that pair in the compact set.
Take a symmetric clopen neighborhood in $\Sigma$
missing $E^2$ by compact component separation. On
degeneracies with long pair in that neighborhood use
sign $+$ for $B,C$ long, $-$ for $A,P$ long. The
condition is clopen and misses all total collisions.
At any same-center comparison using this neighborhood
the long pair stays in its one component, in the same
slots, including in all component replacements. Thus
the signs remain equal on comparisons, and all
discrepancies are removed.

This proves compatibility at $O$ for the one designated
prescription. It is also valid for several prescribed
states if all lift equalities above hold with the same
choice of $I_*$ and any prescriptions outside the
components of $E^2$ use the stated clopen convention.
It makes no assertion about compatibility of distinct
choices of protected excursion.

### AC16. The left horizontal cannot be longer

In the application of AC15 with the point-reflected
attachment, use the horizontal comparison with maximal
horizontal traversals
$$
      [-L,-r],\ [r,R]\quad\text{at height }s,\qquad R\ge3r .
$$
Assume the two-control orders on the full match through
$D$ and $F$ and the sum bracket on it. Then
$$
                   L\le R,\qquad
         L=R\ \Longrightarrow\ s^2<2Rr-r^2 .
$$

Indeed suppose $L>R$ or equality with $s^2\ge2Rr-r^2$.
Use height $x>0$ and width
$h=s-y$ on $D$, then height $V>0$ and width $k$
on $F$. Both active controls
$$
             h^2-(R-x)^2,\qquad h^2-(r+x)^2
$$
with the same replacements on $F$ are nondecreasing
in the order from $U$ via zero to the vertical. For
the first order compare a short positive time on $F$
with zero, since $k>s$, $0<V\le (R-r)/2$. When
$L=R$ compare $U$ with zero separately using
$s^2\ge2Rr-r^2$, since the switch is at zero height.
For the second order use the two end comparisons.
Use here the monotonicity on the whole closed
range for the second order, as in the steps.

On $D$ from zero these inequalities give strictly
increasing $y$ and
$$
          -\frac{s-\bar y}{r+\bar x}\Delta y
        \le\Delta x\le
           \frac{s-\bar y}{R-\bar x}\Delta y
$$
near zero, by the two derivative tests at chord
midpoints. Thus its graph and its reflection are
available in AC13 with $\rho$ arbitrarily close
to $s/R$ from above. On $F$ the same orders give
strictly increasing $k$, since $V<R$ everywhere.
The angle inequality of AC13 for the matched copies
of $K$ now follows from $V/(k+s)\le(R-r)/(4s)$.

The no-ray hypothesis at this center excludes the
exceptional initial graph $x=y$. This suffices for
AC13 and proves the claim.

### AC17. The two attachments are incompatible with two direct visits

Suppose we have the data of AC15 at $O$ and the two
ordinary comparisons at a single switch. Use the
horizontal ranges of AC16 and put $B=S+s$. The
horizontal positions of the long pair at $U$ are
$$
                 A_0=(-r,s),\qquad P_0=(3r,s).
$$
Use names of positions also for their specified times.
Take the positive order as in AC15. There is a visit
$U_1$ from $D$ onto the horizontal to $P_0$, and a
visit $U_2$ from the reflected $D$ onto the other
passage, in either time direction at $U_2$. Write
$C_0=(0,B)$. Thus, cyclically,
$$
                    A_0,\ U_1,\ P_0,\ U_2 .
$$
Here $P_0$ is on the continuation from $U_1$.
The negative horizontal continues from $A_0$ down
the vertical reflection of $D$ to $O$ in increasing
time. Indeed the opposite time arc from the visit
$a$ at $O$ to $A_0$ would contain $b_*$, outside
this passage. The visit $p$ at $O$ similarly precedes
$U_1$ along $D$.

**Claim.** Suppose these are the only two visits to
$U$ and the only ray there on $f$ is the horizontal
pointing right. The long pairs at $O$ and $U$ cannot
both have components meeting their respective $E^2$.
Use $\Sigma$ at $O$ and the enlarged $\Sigma^*$ of
the steps at $U$. The extra relation at $U$ allows
reflection in the horizontal when the sum relative
to $U$ lies on the ray. In particular for a pair
of plane positions in this relation,
$$
          y+y'=2s,\qquad |x-r|=|x'-r|,\qquad x+x'\ge2r .
$$

Assume the attachment at $O$. We have $\Lambda$ from
$O$ through $U_2$ to $C_0$, with $-\Lambda$ on the
time interval $[A_0,U_1]$ as in AC15, here including
the final portion of $\Lambda$ from $(0,2s)$ to
$C_0$ and the negative $K$. Thus
$$
   \Lambda=Q\ \cup\ \{(x,2s-y):(x,y)\in D\}
                       \ \cup\ \{(V,k+s)\},
$$
with $Q$ the part from $O$ to $U_2$. The entire
passage lies in $y\ge0$. Indeed apply (80) of the
steps, with final direction the positive vertical.
Its proof only needs the final direction: of the two
open angular extremes separated by more than $\pi/2$
use the one missing that direction. The proof there
by a centered support then applies without a final
radial interval.

Assume also the attachment at $U$. Take the product
of the two closed time intervals between $U_1,U_2$
containing $A_0,P_0$ in their respective interiors.
There is a continuum in the product from $(A_0,P_0)$
to its boundary by boundary bumping, applied to the
component in $\Sigma^*$. A boundary point has both
times at $U$. The second time cannot reach $U_1$:
take a short pure-ray mark between $U_1$ and $P_0$
whose opposite is absent as in the one-ray argument
of the steps. Its only other possible partner would
be itself, excluded by the time-arc condition.

#### Both times reach $U_2$

On one side of $U_2$ we have the part of $\Lambda$
up to $C_0$ via the reflected $D$ and the positive
counterpart of $K$. On the other side we have $Q$
back to $O$. Take a connected part from this corner
up to first contact with one of these two cuts in
the product, using boundary bumping again. We can
also cut at $A_0,P_0$ if reached earlier. These
cannot occur before the indicated cuts: their height
is $s$, whereas the side towards $C_0$ has strictly
greater height off $U_2$, and at $U_2$ its partner
must also be at $U$.

At $C_0$ the mate has height $s-S<0$, impossible
on $Q$. At $O$ the mate has to be $2U=(2r,2s)$
since $x=0$ is strictly left of $U$. But the sole
point of height $2s$ on the side towards $C_0$
is $(0,2s)$. This excludes the corner.

#### The first time reaches $U_1$

If $R>3r$, the only mate at $A_0$ is the interior
time $P_0$. Thus for all first times sufficiently
near $A_0$ their mates are still interior to that
horizontal traversal by compactness. This excludes
the first times immediately towards $U_1$, on the
vertical reflection of $D$ below the row. Hence
$R=3r$. The sum bracket gives $x\le r$ on $D$
and $V\le r$ on the return. In increasing order
the interval $[A_0,U_1]$ has the following parts:
$$
  \text{vertical reflection of }D,\quad
  [a,\beta],\quad -\Lambda,\quad
  \text{lower vertical},\quad F\text{ reversed},\quad D .
$$
Only $[a,\beta]$ can contain a position of height
greater than $s$.

If the $C_0$ side at $U_2$ is the one towards
$P_0$, take a connected part from the new corner
$(U_1,U_2)$ until the first slot reaches $p$.
Until then the first slot is on $D$ and thus
its mate has abscissa at least $r$. In particular
the second slot cannot cross $C_0$ and stays on
the part of $\Lambda$ between $U_2,C_0$. Yet at
$p$ it would have to equal $2U$, impossible.

Otherwise the $Q$ side points towards $P_0$.
Take a connected part from the corner up to
first-slot time $\beta$. Since the first slot
stays at heights at most $s$, its mate cannot
pass $O$ and stays on $Q$. But this part covers
$-\Lambda$ in its first projection. Thus some
height on $Q$ is $2s+\max_\Lambda y$, impossible.
All these uses of connected parts are component
cuts by the indicated closed intervals, requiring
no parametrization of a folded correspondence.
This proves the claim.

At this one-ray center a clopen change using the
long pair in $\Sigma^*$ works as in AC15. Indeed
in the centered reduction of the steps an ordinary
reflected collision only changes its long pair
within $\Sigma$, and between supported collisions
the long pair can only move within $\Sigma^*$.
To change which pair is long, or reach a total
collision, its component would meet $E^2$. A
nonzero supported cap requires perpendicular rays.

### AC18. One horizontal ray and a narrow double graph

Return to the local frame of AC6, put $d=2r$ and suppose the
only straight ray of the walk at zero is the negative horizontal.
Assume the following passages on the walk:
$$
       L\longrightarrow D^-,\qquad D^+,\qquad A,
       \qquad D^\pm=(p(h),\pm h),\qquad A=(d-p(h),-h),
$$
where $L=[-d,0]$ on the horizontal and $h$ runs from zero
to a small positive height, in either time orientation. Assume
$$
    p(0)=0,\qquad p\ge0,\qquad
              |p(h)-p(k)|\le M|h^2-k^2|.
$$
In particular $p$ is nonzero arbitrarily near zero by the ray
assumption. Then **every component of $\Sigma^*$ meeting
$E^2$ is a singleton**, with no bound on the number of visits.

Here and below the local consequence of such a component would
be two nontrivial passages from zero, paired by a connected
correspondence, whose respective points have the form
$$
          (w_+,H),\quad (w_-,-H),\qquad
          |w_+|=|w_-|,\quad w_++w_-\le0,\quad H>0.          \tag{AC18}
$$
Indeed remove $E^2$ and use boundary bumping as in (2)
of the steps. In a product of distinct closed excursions cut
down to a small closed rectangle at an attaching corner,
using the component of the corner. It still meets the
rectangle boundary. Take a component off the corner with
that corner in its closure. Every nonzero position has a
partner and vice versa in these projections. Height zero
away from the corner is clopen here, since one position is
on the short locally pure negative ray and the other has
to be on the horizontal. Coinciding on that ray is impossible
by the time-arc condition and uniqueness there. Thus height
identically zero would produce an opposite ray of the walk.
This proves (AC18), after a possible interchange. The two
passages can be taken as short as necessary. Distinct initial
time sides from a given one can then be compared on disjoint
time interiors.

#### A bound on both passages

We first show
$$
                            |w_\pm|\le p(H).                 \tag{AC19}
$$
We use the small-angle and farther-left tests of
[R §89](endpoints.md). Here are the details of
their use when $p$ is nonnegative. For **either** passage a
strict violation $w<-p(H)$ cannot border equality at positive
height in a sufficiently short window. Indeed near equality
it is in $|w|<H/10$, off the corresponding $D$ graph. The
small-angle proof with $\tau=-1$ applies without any extension
of the opposite arm on the horizontal. In its notation $a$
or the pair $p(a),b$ is constant on the open piece and
$a\to0$ at such an end. In the latter case $p$ would vanish
on an initial interval since $a$ varies continuously to zero.
This is the only use here of the oscillation hypothesis there.
Thus a strict violation arbitrarily soon would persist from
zero. For the **upper** passage this too is impossible by
the farther-left proof there, which uses $L\to D^-$.
In that proof we are already on the upper side, so the
crosscut argument for the other side at a designated visit
is unnecessary. All its estimates use only the graph bound
and $w<-|p(H)|$ here. The exceptional positions
$w=-H,\ p(H)=0$ cannot fill a passage from zero, since $p$
does not vanish initially. Thus $w_+\ge-p(H)$ near zero.

If $w_-<-p(H)$ throughout a short punctured interval,
(AC18) now gives $w_+>p(H)$ on the corresponding upper
interval. This is impossible by the lower-side test of AC6
starting at zero. More explicitly, use height parameters
$h_a,h$ there. The height equation $h=H+h_a$ brackets
the $h$ variable. At $h_a=0$ the second residual of
(AC6) has the sign of $p(H)-w_+$ and at a fixed short
positive $h_a$ it is strictly positive for all sufficiently
small pins. The output $c$ is strictly to the right of
$-d$ since $w_+>0$. Thus on every compact inner interval
the same degree and support conclusions apply. At pins
approaching zero the heights $h_a,h$ of **all** roots
approach zero, since
$$
      h^2-H^2=(w_+-p(h))(2d-p(h)-w_+-2p(h_a)).
$$
At any fixed inner pin $h_a$ is bounded away from zero.
The parallel and inclined lines are excluded just as in
AC6, by constancy of the heights or of the positive slope
there. In the nonlinear case the abscissa $d-p(h_a)$ is
constant, so by connectedness on exhausting intervals $p$
vanishes on an initial interval, again impossible.
This proves $w_-\ge-p(H)$ too, hence (AC19) by (AC18).

#### A band where the farther part of the graph is wider

There are arbitrarily small $H_0>0$ such that
$$
                        P=p(2H_0)>3p(H_0).
$$
Otherwise iterate $p(2h)\le3p(h)$ towards zero and use
$p(h)=O(h^2)$. Take a fixed sufficiently small $\delta>0$
depending only on $M$, and use the band
$$
                 |H-H_0|\le \delta P/H_0 .
$$
Throughout it $H$ is comparable to $H_0$ and
$p(H)<0.4P,\ p(2H)>0.9P$. Consider either projected
passage, reflecting vertically if necessary to use the
upper sign, with pin $Q=(w,H)$. On $w<p(H)$ compare
$$
        A'=(p(H+k),H+k),\qquad C=(p(k),k)
$$
on the same $D$ graph of that sign, with opposite slots
$A',P'$ and $C,Q$. Here $P'=Q+C-A'$ is on $L$, and
the height of $A'$ is specified by the height equation.
The remaining residual is
$$
       R=(p(k)-w)(2p(H+k)-p(k)-w)+k^2-H^2 .
$$
In $H-KP^2/H_0\le k\le H$, for a sufficiently large fixed
$K$ and then sufficiently small $H_0$, the output abscissa
$w+p(k)-p(H+k)$ is less than $-0.05P$ by the graph bound.
The first term in $R$ is $O(P^2)$ and has Lipschitz
constant $O(PH_0)$ as a function of $k$. Hence $R$ is
strictly increasing there and changes from negative to
positive. Its unique zero depends continuously on the pin,
and at a contact $w=p(H)$ extends to $k=H$.

As in R §81 we have odd degree on a neighborhood of every
strict pin: use a genuine traversal with slack for $P'$
and bracket $H+k$ by the height on the other graph slot.
The two graph slots use disjoint short windows, and $C,Q$
are distinct by $k<H$. The same proof gives constancy
of $k$ on a short pin interval. Indeed in the common
direction case the fixed line of $C,Q$ has slope
$$
         \frac{w-p(k)}{H-k}
             =-\frac{H+k}{2p(H+k)-p(k)-w}
$$
in abscissa over height, of absolute value much larger
than the Lipschitz constant of the graph. Thus $C$ is
fixed. In the parallel case its height is fixed, and in
the remaining principal case $A'$ is on a vertical at $e$,
so the level $(p(k)-e)^2-k^2$ fixes $k$ by strict decrease.
The attachment exclusion is exactly that of R §81, since
all slots other than $P'$ are strictly off the horizontal
and $A'$ has different abscissa from $P'$.

Take a closed crossing interval of the band in the pin
time, interior to the band between its ends. On any
component of $w<p(H)$ in its interior the height $k$ is
constant. If both ends are contacts, they have the same
height $H=k$. Yet the pin is a single-valued graph over
height on the closure, since
$$
        w=p(H+k)-\sqrt{(p(H+k)-p(k))^2+H^2-k^2}.
$$
A return on this graph would repeat a nontrivial connected
arc in disjoint time intervals, impossible by C §2.
Consequently every noncontact component reaches a band
boundary, and its heights stay within $KP^2/H_0$ of that
boundary. On the middle half of the band the passage
therefore traces an interval of the corresponding $D$
graph. This works separately on both passages. For
arbitrarily small bands the only possible time sides are
the actual two $D$ sides, by the same disjoint-interval
rule. But then both abscissas equal $p(H)$ throughout a
short initial match, contradicting (AC18). This proves
the claim.

For example, at the direct end of AC17 with $R=3r$,
use abscissa $p=r-x$ and height $h=s-y$ along $D$ from
$U$ towards $O$. The sum bracket gives $p\ge0$. When
$h^2+2dp-p^2$ and $h^2-2dp-p^2$ are both nondecreasing,
their chord differences give the graph hypotheses above,
using absence of pauses. Thus the direct end is protected
on its own, independently of all the opposite visits.

## Supplementary references

A dagger marks a citation to a separate working note omitted from this collection. The titles below identify the arguments cited in the text.

- <a id="ref-one-mirror"></a>An odd obstruction with a single center and one mirror
- <a id="ref-cross-complete"></a>A central pair of perpendicular mirrors cannot carry the cyclic obstruction
- <a id="ref-broken-vertical"></a>A reversal with a broken vertical traversal
- <a id="ref-mirror-turn"></a>A constraint on reversals along reflected passages
- <a id="ref-one-anchor-lens"></a>A monotone quadratic on a reflected passage
- <a id="ref-conic-reversal"></a>A vertical and a horizontal slot cannot launch the exceptional conic
