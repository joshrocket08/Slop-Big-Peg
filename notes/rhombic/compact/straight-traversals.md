# Straight traversals on the limiting walk

[Weak rhombic Big Peg](../README.md) · Compact limits · Research draft

Suppose that a sequence of Jordan curves enclosing a fixed open disk
has supremal rhombus areas tending to zero and converges in Hausdorff
distance to a compact, locally connected set $K$. Use the limiting
walk $f$ of Appendix W in [the compact note](compact.md),
denoted below by C, with the generic choices in Appendix G here. In
particular $f$ is obtained by nested cuts. It need not be a uniform
limit of the original parametrized curves.

**Theorem.** Every interior point of a straight traversal of $f$ has
just one visit on $f$.

This is a research proof draft. Here the traversal is a time interval
with image on a line and the interior is taken relative to that line.
There is no condition on the number of repeated positions elsewhere,
on the number of circuits or on length.

The proof uses the following observation. Two departures into one
side of a straight traversal admit a comparison with a pin on
**either** departure. If the genuine curves have vanishing rhombus
areas, the cuts can interfere with the comparison. After taking two
limits the part of the interference capable of carrying a traversal
along a ray pairs off two reflected time intervals. Mark the
**first** traversal of a specified radial band on a ray, regardless
of the direction of that ray. It must then be paired with the first
such traversal on the other departure. Changing the choice of pin
forces a common interval on the two departures.

## 1. Setting up the two arms

Use [EP](exceptional-positions.md) and C with the same
conventions on the polygonal approximants and the common compact
family of traces. We recall the facts we will use.

* The stage circuits converge uniformly to $f$ in the two-stage sense
  of W §6. They are simple, and each gate is used at most once. The
  walk has no pauses. Every open time interval contains a smaller
  interval mapping homeomorphically to a Lipschitz graph arc free in
  $K$ with unique visits. In fact the image contains a free arc by C
  Theorems 5–6, and W §6 applies there. Disjoint closed time
  intervals have totally disconnected common image, by the same
  theorems on any proposed common continuum. Any time interval on one
  line or one branch of a rectangular hyperbola is traversed
  injectively.
* Every straight interval of $K$ is locally pure line at all but
  finitely many of its interior points, and is a finite concatenation
  of genuine straight traces by C Theorem 5. Thus on either side of
  any point of such an interval, sufficiently short punctured
  intervals that are present have both properties.
* For any linear coordinate, except at countably many levels, every
  visit on $f$ to that level gives a genuine crossing of the level
  arbitrarily close to the position and confined to an arbitrarily
  small neighborhood. Discard the levels of local extrema, which are
  countable by considering rational intervals. Apply C Appendix A7 to
  the images of arbitrarily short intervals about the visit. This
  also works for any finitely many specified paths in $K$. At a pure
  straight crossing interior to a genuine straight trace there is no
  exception.

Suppose that an interior point of a straight traversal has another
visit. Put the point at zero and the traversal on the vertical axis.
All nearby nonzero axis positions have only their indicated visit. As
in C §11a, take a short time window about the other visit missing the
traversal. It cannot have positions on both open sides, since this
would give a stable crossing in a small disk spanned by the straight
traversal, impossible on the simple stage circuits.

After reflection we have two **arms** $\alpha,\beta$, passages of $f$
starting at zero and having $x>0$ thereafter. Use one component off
zero on each side in time, starting at its endpoint nearer the given
visit, if there are accumulating returns. Their time intervals are
disjoint apart from a possible common start. They are as short as
needed in comparison with the two available vertical lengths. Their
common image is totally disconnected. For a proposed common continuum
away from zero trim off the starts. One containing zero and another
point would have a nontrivial subcontinuum away from zero by boundary
bumping.

The following same-side estimate holds for two positions
$(x,y),(x,Y)$ of $K$ near zero at the same small $x>0$, provided at
least one gives arbitrarily localized genuine crossings in abscissa.
$$
             |y-Y|\le x \quad\text{or}\quad
                 \{y,Y\}=\{x/\sqrt3,-x/\sqrt3\}.             \tag{1}
$$
Indeed if $|y-Y|>x$, put $d=\sqrt{(y-Y)^2-x^2}$. For either sign the
two axis positions at $y\pm d,Y\pm d$ complete a rhombus. If both
heights are nonzero, hold the other off-axis position fixed and use
the crossing with the two genuine vertical traversals. The horizontal
midpoint test changes sign. After solving the vertical midpoint test,
the remaining test has derivative of absolute value $2d$ under common
vertical translation. This gives odd degree modulo two, by freezing
the crossing in the last two tests on a sufficiently small crossing
and using the two axis positions as height variables, allowing
backtracking with bracketing ends. Thus each sign must give a zero
height, giving (1).

We first dispose of the following special case in Appendix R below.

**Straight germ lemma.** At any interior point of a straight
traversal of $f$, no different visit uses a straight germ.

Thus neither arm starts with a straight interval. We shall also use
this lemma at other points.

## 2. The abscissas of common positions

Let $R=\alpha\cap\beta$ in plane positions, using compact intervals
for both arms. The compact set $x(R)$ is nowhere dense sufficiently
close to zero.

### Charts at two visits

A chart at $m$ consists of two genuine passages giving odd degree in
the midpoint equation $X+Y=2M$ for centers $M$ throughout a ball
about $m$, with boundary clearance. The contacts stay separated, and
the directions of $Y-X$ at solutions stay in a specified angular
window. We use charts with arbitrarily small windows tending to one
direction $e$.

If $f(s)=f(t)=m$ at distinct times, and other pairs $(s_j,t_j)$
approach this pair with common positions $m_j\ne m$, every limiting
direction of $m_j-m$ is perpendicular to $e$.

Here are details accounting for the cuts even at exceptional times.
After taking subsequences the approaching times use prescribed sides
at $s,t$. On these two sides, sufficiently short one-sided intervals
have images contained respectively in two arbitrarily small genuine
traces $T_s,T_t$ whose intersection contains no free graph arc.
Indeed fix an ancestor stage $l$ of W so fine that $2^{-l}$ is
smaller than the desired size and a tenth of the diameters of fixed
nonconstant subintervals inside both complementary time intervals.
Take limiting images of its finite list of marks in the later
parameter circles as in W §7. Use open one-sided intervals avoiding
those finitely many times, allowing a mark at the excluded initial
endpoint. Exhaust them by compact intervals. Each compact interval at
sufficiently late stages lifts to one genuine edge of that ancestor
up to endpoint join errors. On the simultaneous diagonal of W §7,
take limits of these lifted images for the expanding compact
intervals. Their limits have the desired small size and contain the
initial positions too by continuity.
Both intervening portions still have size greater than $2^{-l}$ with
fixed slack from the two nonconstant subintervals, since their
retained points occur in the earlier circuit in order up to vanishing
join errors. Hence W §4 gives the intersection assertion.

Suppose one limiting direction has positive scalar product with $e$,
reversing $e$ if needed. Use a chart so narrow that the product is
strictly positive throughout its closed directional window. Use
traces as above small enough to be inside the chart ball. Fix $X_+$
on the first side from the sequence of common positions. On the
second side, around a sufficiently late term, there is an open time
interval whose positions $Z$ have $Z-m$ and $X_+-Z$ strictly positive
against the whole window. By the bracketing argument of EP V §5 all
these $Z$ belong to $T_s$. Indeed trim the genuine passage of $T_s$
between positions tending to $m,X_+$. If it misses a neighborhood of
$Z$, use a genuine point tending to $Z$ and a point moving on that
passage as the other diagonal. At the two ends the perpendicularity
test has opposite strict signs on midpoint roots, giving odd degree
and a positive area bound. This argument uses the chart on the same
subsequence, available for the crossings below by the common trace
convention. Thus $T_s\cap T_t$ contains the indicated open passage of
$f$, including a free arc, a contradiction.

### Applying the charts

Suppose some closed nontrivial interval $I$ of small positive
abscissas is in $x(R)$. Require $2I$ below both terminal abscissas.
After shrinking $I$, at every $x\in I$ there are two different
positions of the arms at abscissa $2x$ in separated ordinate ranges.
Indeed at every doubled level except countably many, all hits on the
arms cross that level in arbitrarily short parameter intervals. Thus
two different positions there persist on an interval.
Otherwise take a simple crossing arc in each arm image in the closed
strip over $2I$, by trimming and taking a simple arc between the two
ends. Both arcs are monotone in abscissa by uniqueness at a dense set
of levels. At each interior level the two one-sided limits at those
dense levels determine the whole vertical section of either arc,
including any vertical interval. This gives a shared arc, impossible.

Take a minimal compact set $E$ of pairs of times on the two arms with
equal image and projecting by abscissa onto $I$. Use nested compact
intersections for existence. Every relatively open nonempty part of
$E$ has projection containing a nonempty relatively open interval
since the closed complement fails to project onto $I$.

At a pair with image $m=(x,y)$ discard the countably many exceptional
$x$ for doubled crossings. For any doubled hit $(2x,v)$ with
$v\ne 2y$, use the genuine crossing and a genuine vertical passage at
$2y-v$. They give charts at $m$ with directions tending to the
direction of $(x,v-y)$. Indeed the abscissa equation has bracketing
ends and the vertical interval can be chosen to absorb all ordinate
errors, as small as desired. At least one such chart direction is
available.

There cannot be such a hit with $v\ne y$. Otherwise it persists with
both strict inequalities on a relatively open part of $E$, apart from
the countable exceptions. At each of the remaining pairs all limiting
common-position directions have nonzero abscissa component by the
chart argument. The abscissas of these pairs are covered by countably
many compact nowhere dense sets. In detail use the closed subsets of
$E$ on which
$$
              |x'-x|\ge |m'-m|/k
$$
for every pair in $E$ at parameter distance less than $1/j$, using
positive integers $j,k$. Cut each into compact pieces of parameter
diameter below $1/j$. On their plane images projection to $x$ is
injective and the images are totally disconnected, so their
projections are nowhere dense. This contradicts the open interval
property by Baire.

Thus every nonexceptional pair has only vertical limiting
common-position directions. Use countably many compact pieces as
before with $|x'-x|\le |y'-y|$ to put their images on Lipschitz
graphs over $y$. The abscissas of the nonexceptional pairs on each
piece have measure zero. In fact at each such pair the ratio
$|x'-x|/|y'-y|$ tends to zero for distinct approaching positions of
pairs approaching it. One can impose the stronger bound with any
given factor $\epsilon>0$ at a sufficiently small neighborhood of the
pair. To account for possible other time preimages on the same graph,
take a Lipschitz extension of its abscissa function. At any ordinate
of nonzero derivative, a pair over that ordinate is isolated in plane
image among pairs sufficiently close to it in parameter. Such
positions are countable by a countable basis of parameter
neighborhoods. The nondifferentiability set and the image of the zero
derivative set cost zero measure by the one-dimensional area formula.
This proves the assertion, again impossible since $E$ covers $I$.

## 3. The local comparison

Write
$$
 A=\alpha(a)=(x,y),\quad P=\beta(p)=(w,Y),\quad
 B=(0,b),\quad C=\gamma(c)=(u,v).
$$
Use either arm as $\gamma$ on a short initial interval, so that $u$
stays below both terminal abscissas. In these formulas $C$ denotes a
vertex. The midpoint and perpendicularity equations are
$$
 \begin{split}
      x+w&=u,\qquad b=y+Y-v,\\
      F&=x^2-w^2-y^2+Y^2+2v(y-Y)=0 .                 \tag{2}
 \end{split}
$$
The available heights on the vertical traversal bracket all the
outputs for $b$ with slack. Pin intervals will be compact and away
from $c=0$. Thus $u$ is bounded below on each box.

### An odd degree

Call a pin good if every position $(u,V)$ on either arm satisfies
$$
                    (V-v)^2<u^2+v^2 .                       \tag{3}
$$
At a good pin fixing $c$ gives odd degree modulo two. Indeed
eliminate $b$. At $a=0$ on the first equation we have
$F=(Y-v)^2-u^2-v^2<0$, and at $p=0$ the sign is positive. At the
other two ends the first equation fails. Interpolate $F$ to the
difference of the normalized arm parameters. On their diagonal the
first equation changes sign. This does not require any disjointness
of arm images.

There are good pins arbitrarily near zero on each arm. By (1) and §1,
except at countably many abscissas a pin can fail only on the three
rays of slopes $0,\pm c_0$ with $c_0=1/\sqrt3$, and on the latter two
there must then be a position on the ray of opposite slope.

Suppose the assertion fails on one arm. Each component of the arm off
these three rays has constant abscissa by the
intermediate value theorem. It is therefore a straight
vertical traversal. Sufficiently close to zero such
pieces must join distinct rays. A piece with one end
at the initial time is impossible and we may omit
a final piece. The traversal of a vertical interval is injective.

There are arbitrarily small vertical joins since
otherwise we would have a straight germ. Away from
zero the joins are locally finite by uniform continuity and the lower
bound on their diameters.
Each is adjacent to a ray interval of slope $c_0$ or
$-c_0$, since two consecutive vertical pieces with
no traversed ray between can be merged into one.
More explicitly, take maximal vertical intervals and
omit isolated contacts with an intermediate ray
during a join. Outside the locally finite joins the
arm uses just one ray on each intervening interval.
At arbitrarily small abscissas $\delta>0$ we have
both positions $(\delta,\pm c_0\delta)$ by the remark
about opposite slopes.

Fix one join near zero at abscissa $s$, adjacent
to a traversal of slope $c_0$ after reflection if
necessary. It covers the heights from $0$ to $c_0s$.
On one side of abscissa $s$ there is an adjoining
open range of abscissas with the entire ray interval
of slope $-c_0$ present, by closedness. We show either
choice of side is impossible. Use (2), now just as plane equations.

* If this range is to the right, put
  $A=(\delta,-c_0\delta)$, $P=(s,Y)$ on the join,
  and $C=(u,-c_0u)$ on the opposite-slope ray.
  The horizontal equation gives $u=s+\delta$.
  At $Y=0$ we have $F<0$ for small $\delta$, while
  at $Y=c_0s$ we have $F=4\delta(s+\delta)/3>0$.
  The derivative in $Y$ is $2Y+2c_0u>0$.
  Also $b=Y+c_0s>0$.
* If the range is to the left, take
  $A=(\delta,c_0\delta)$, $P=(w,-c_0w)$ on the ray
  and $C=(s,v)$ on the join. Now $w=s-\delta$.
  At $v=0$ we have $F<0$, and at $v=c_0s$ we
  have $F=4s\delta/3>0$. The derivative in $v$
  is $2c_0s>0$, and $b=c_0\delta-c_0w-v<0$.

Take the fixed contacts at a sequence of available
$\delta$ tending to zero. Both constructions give
the other three positions on genuine intervals for
all sufficiently small $\delta$. In fact the moving
join position tends to its height $c_0s$ from below,
and the ray position tends from within the given
range to its end. Thus the required positions are
interior to genuine straight intervals by C Theorem 5. The vertical
positions at
abscissa zero are also on the short punctured
intervals there. Both diagonals are nonzero. The
horizontal equation, the vertical equation and the
nonzero derivative just computed give the forbidden
rank-three test with $A$ held fixed. This proves
the assertion about good pins.

### Keeping the whole vertical, including zero

In the comparisons on approximants use independent parameter slots
for $A,P,C$ on the stage circuits, even if two intervals overlap. We
describe a useful choice for $B$. Keep the middle of the vertical
passage from the stage circuit and replace the two outer parts by
genuine passages. This gives a single continuous path for $B$, with
no artificial contact possible at a nonzero limiting height in the
second limit.

To do this take $h>0$ small enough that the intervals $[-2h,0]$ and
$[0,2h]$ on the axis are genuine straight traces with punctured
interiors free in $K$. Use $[-h,h]$ as the height interval bracketing
the outputs, shortening the arms first. At a fine stage choose one
extra generic point on each side at height of order $\epsilon$, then
let $\epsilon$ decrease slowly to zero. Use the section property of W
§1 with the preceding gates of this stage. For each fixed scale and
all sufficiently late stages, the ordered circuit passage between
heights about $-3\epsilon$ and $3\epsilon$ can be trimmed between
contacts at the two new heights. Their plane positions tend exactly
to the prescribed points at fixed stage. Indeed take the positive
height in $(\epsilon,2\epsilon)$ and the negative one in
$(-2\epsilon,-\epsilon)$. The compact inner intervals on the
punctured rays are isolated locally, and at fixed stage the entire
circuit approaches $K$. Choose the stages with uniform errors
sufficiently small for these intervals, then take the original
indices late. The retained middle stays within $O(\epsilon)$ of zero.
Join its ends to contacts at the same heights on the genuine vertical
passages by shrinking segments. Trim the outer passages at $\pm h$
and the new heights, keeping their heights between the corresponding
levels. All this is allowed with arbitrary backtracking.

Use the actual vector midpoint and perpendicularity tests, with sign
of the last chosen to give (2). At fixed stage take compact first
limits in the original index, retaining all plane positions, box
coordinates and EP III §§2–3 component records as in C §1. For $B$
use the same records on its interval. A **link** is a connected
second limit of nonempty compact connected sets of such roots having
positive area bounded below at their respective stages. This lower
bound can decrease arbitrarily in taking the second limit. Retain
$a,p,c$ and all positions in this limit, dropping the remaining
records and the redundant height parameter. Thus (2) holds. A
connected limit with constant positions has constant $a,p,c$ as well.

At a fixed stage each positive root uses a gate by collapse. Indeed a
tuple with all four vertices genuine would give positive area bounded
below on the original curves. Use the closed sets of artificial
incidences, by slot, for the gate cover in Appendix G. A genuine slot
need not be counted in the cover even when passing a listed position.
The component records give exactly its finite trace property. When
applying G to a connected set, project to the plane positions and
component records alone, with the closed gate subsets given by
projection of the incidences on that set. This keeps the fibers over
plane positions totally disconnected, even if an approximating
parametrization spends a long interval at nearly one position. For
the intervening clopen arguments and the second limit we keep the
original time coordinates. In particular, away from zero in the $B$
slot, at all sufficiently late stages $B$ is on the exact vertical
and is never a gate. All supports on which one of $A,P,C$ moves a
distance bounded below in a connected set at such stages can be fixed
on a subsequence when that slot is on a single line or irreducible
conic, by W §5. This uses that the connected projection in the
component records is a limiting contiguous subpath, as in C §1.

### Prescribing signs

On a pin interval $[c_-,c_+]$ having a good interior pin $c_0'$ call
$a=0$ or $p=0$ an **end root**, and $A=P$ a **collision**. These are
disjoint compact root sets. There is no $B=C$.

Prescribe minus at the near pin face and plus at the far pin face. At
end roots prescribe the sign of $c-c_0'$. At collisions prescribe any
continuous signs consistent with these requirements. Then some link
meets two opposite prescriptions.

Indeed otherwise take shrinking disjoint closed neighborhoods of the
signed sets in the parameter and position data. Outside their
interiors the limiting roots at all sufficiently late stages have
area bounded below for each fixed neighborhood choice. For
sufficiently small neighborhoods and then sufficiently late stages no
component there meets both closed neighborhoods. Otherwise taking
second limits as the neighborhoods shrink would give the claimed
link. Extend the signs at one such fixed stage by clopen separation
on the remaining compact root set with records. Extend to a
continuous real fourth test, preserving the signs on the full
prescribed neighborhoods in the record space. As in C §5 these
properties persist on the actual domains for late indices of the
fixed stage, by the compact first limit with records. In particular
the scalar is nonzero on all roots.

The boundary degree is still odd. On boundary roots interpolate the
scalar to $c-c_0'$ using the prescribed signs, which include all
boundary solutions with slack for sufficiently late stages. The other
arm ends have abscissas too large and $B$ has slack at both ends. Now
homotope $A,P,C$ to their walk values and $B$ to its projection onto
the vertical, using the uniform position errors. Finally straighten
the height of $B$ to the affine height with the same ends. The last
homotopy is safe since the height always lies in the allowed range
and the good pin excludes the end roots. This contradicts
nonvanishing and proves the assertion.

Here and below the same separation works inside a continuum with two
prescribed witnesses and a closed marked subset. If two disjoint
closed neighborhoods cover all the marks in their interiors and the
continuum meets both interiors, a compact connected part outside the
interiors meets both neighborhoods. Otherwise a clopen separation
there extends over the two interiors to disconnect the continuum.

## 4. The possible movements

Use Appendix G, in particular its attachment rule. We will specify
the few details of that rule needed in taking two limits. All
assignments concern opposite pairs $A,P$ and $B,C$.

### Where the vertical slot is genuine

First suppose the limiting continuum under consideration stays off
$b=0$ and has $x,w>0$ everywhere. The same applies with fixed
positive clearance at sufficiently late stages. A nonconstant
connected set then has one of the following descriptions.

1. All three of $A,P,C$ are on respective vertical lines.
2. $C$ is horizontal at height $d$ and both $A,P$ use
$$
                    X^2-(Y-d)^2=q.                           \tag{4}
$$
3. $A,P$ use one line and $C$ is the reflection of $B$ in that line.

In fact at the fixed stages every nonconstant principal part moves
$B$ since it is never a gate. This gives vertical parallels or
perpendicular zero lines for $B,C$, the latter with origin $(0,d)$
and $C$ horizontal. A fan allows the two zero lines in (4). The case
of an attachment with a moving $A,P$ mirror requires $A$ or $P$ at
that origin, impossible. A moving $B,C$ mirror cannot have $B$
moving, since then $C$ is on the vertical axis. Nor can $C$ then move
on such a mirror with $B$ fixed. A gate on one of the reflected slots
fixes both and hence fixes $C$, and the gate list is finite. With
$B,C$ both fixed one may equally describe the motion as an $A,P$
mirror. An attachment requiring a $B,C$ mirror germ at the origin is
impossible since the zero slot would have to move on that mirror
line. Thus only one principal assignment or one $A,P$ mirror is
possible. In the latter case the common direction fixes the line
direction, and the mirror axis is fixed as well.
Indeed for fixed direction of $C-B$ with positive horizontal
component, a gate on $C$ fixes $B$ on the vertical, and a gate on $A$
or $P$ fixes the parallel line directly. Only finitely many axes are
possible. The three descriptions are closed in taking limits here,
using boundedness of $d,q$ and the perpendicular bisector of $BC$ in
case 3.

**End roots cannot connect to other roots on a link**, after
shortening the whole initial pin range. They have $b\ne0$, since
$B=0$ in (2) implies $|A|=|P|$. Any departure would contain a
nontrivial connected limit of the above kind reaching from one end to
a positive time on its arm. To spell this out, near $a=0$ all roots
have $w$ and $|b|$ bounded below by compactness. If the link also has
$a>0$, take connected crossings of $a$ from successively smaller
positive levels to a fixed sufficiently small positive time, working
on the fixed stages and taking limits with the lower level fixed
first. Use the preceding descriptions, then pass to a further limit
as the level decreases. The other end works identically. Thus a
departing arm would start on a line or on $X^2=Y^2-2dY$. Lines are
excluded by the straight germ lemma, including the two lines when
$d=0$. Each arm admits at most one nonzero $d$ giving this initial
germ, by subtraction on a common initial interval. Shorten the
initial pin range so $v$ avoids those at most two values, impossible
in case 2. This proves the assertion. A link staying in the end roots
cannot connect opposite signs since the interior good pin has no such
root.

### Leaving a fixed direction at height zero

In all subsequent applications consider a link $H$ disjoint from the
end roots. Write $H_j$ for the connected sets at the corresponding
fixed stages with their records. After passing to subsequences a
nonconstant link can have two origins.

* At each stage there is a single principal assignment for $H_j$.
* There is a common direction $n_j$ for $C-B$ on the mirrors of
  $H_j$, as in G. Use the same orientation throughout each connected
  positive set. Take a limit $n$ of these unit vectors. Its
  horizontal component is positive since $u$ is bounded below on the
  box. Every attached principal assignment is mixed or a fan. Its
  zero pair has perpendicular assigned lines, one parallel to $n_j$
  and one perpendicular to $n_j$, for **at least one** of its zero
  pairs. This follows at the attachment, whether the mirror line
  carries $A,P$ or $B,C$.

In the second case put
$$
                   F_n=\{ B=0,\ C/|C|=n\}
$$
in the compact set of roots of (2) on the box. We use this set in the
entire box, including collisions. The following fact describes the
possible connections away from it.

Fix $\eta>0$, and consider compact connected parts of $H_j$ where,
writing $\nu=(C-B)/|C-B|$,
$$
                 \max(|B|,|\nu-n_j|)\ge\eta.                 \tag{5}
$$
For all sufficiently late stages, every such part with nonconstant
plane tuple is on one $A,P$ mirror normal to $n_j$, or on one mixed
or fan assignment with the alignment just stated.

Indeed on a part missing $\nu=n_j$ apply G afresh. No moving mirror
or tangent node is possible there. The part has one principal
assignment, attached in the larger set as in G §§5–6. For precision
one can start with a nonconstant one-gate piece there. Such a piece
exists by the finite closed cover and the totally disconnected record
fibers over positions. It is in an attached assignment in the larger
set and all three nongate slots move on their assigned supports.
These supports determine the assignment, since the fourth support is
fixed by those three and the tuple. In particular the parallel and
two-nonlinear types would have forced a single principal assignment
on the larger set.

If the part meets $\nu=n_j$, take the component through such a point
where $|B|\ge\eta/2$. Use the genuine vertical analysis there. Any
nonconstant such component has to be on the single indicated mirror.
To see this, a nonconstant parallel part is already excluded by the
attachment rule. A principal part with $B$ on the vertical would have
$C$ horizontal with the zero pair meeting at $(0,d)$, and the only
possible attachment is at $B=(0,d)$, since all other slots are off
the vertical. This forces $n_j$ horizontal and $d=o(1)$. Indeed the
required horizontal germ of the $B$ slot in the attachment argument
of G cannot occur at any height bounded away from zero, where the
slot is confined to the vertical. This holds also for closure links
of G §6a, using the same confinement in all the witnessing components
at that stage.
But $\nu=n_j$ on the horizontal assignment would require $B=(0,d)$,
impossible on this component. Thus $\nu=n_j$ on the component and it
cannot reach $|B|=\eta/2$ by (5), even if the tuple there is
constant. Boundary bumping now gives the claim for the whole
connected part.

We will take connected limits of such parts, first fixing $\eta$, or
taking it to zero slowly enough for the conclusion to apply. We call
these limits bridges. Only bridges with nonconstant plane tuple will
be needed. We record the following conventions on supports, for
bridges and also for a single principal assignment on $H_j$.

* If any of $A,P,C$ moves on a nonlinear support in the limit, that
  support can be fixed at the stages by W §5. Its frame and center
  then have only finitely many choices. A moving slot on a line
  likewise fixes the line. For each slot a nontrivial time projection
  on one of these supports is injective by §1.
* In a mixed assignment if its two nonlinear positions are constant
  in the limit, then so is their midpoint. The two other positions,
  on perpendicular lines, are then constant too. Indeed the
  differences between any two such tuples in these two slots are
  perpendicular at the stages and sum to a vector tending to zero.
  Conversely if the two line positions are constant and the nonlinear
  support is fixed, the two other positions have only finitely many
  choices when the line positions differ, by their perpendicular
  bisector. When the two line positions coincide we will use the
  configuration directly.
* In a fan the rhombus is a square. The origins are bounded since
  they are intersections of perpendicular lines carrying bounded
  positions. Pass to a limiting frame.

Here if $B$ is on a nonlinear support it cannot move in the limit.
Motion would require at the fixed stages an interval on the exact
vertical away from zero, impossible on an irreducible conic. Thus in
every nonconstant mixed limit at least one of the nonlinear slots is
a moving slot among $A,P,C$, fixing the frame.

### A restriction on hyperbolas

Any open time interval on either arm sufficiently near its start that
lies on a nonlinear rectangular hyperbola uses a hyperbola through
zero.

Indeed pin $C$ on this interval. Take a smaller compact interval on
which its abscissa varies strictly and avoids $2x(R)$ by §2, with
coordinates avoiding the three exceptional rays for (3). Choose this
interval with a good interior pin by (1) and §1. There is no
collision anywhere on this box by $u=x+w$. Therefore §§3–4 give a
link reaching both pin faces and missing the end roots.

A single principal assignment on the stages forces $C$ to move on its
given nonlinear support, and $B$ is on the same support. This puts
zero on that support. In detail $B$ must be constant in the limit,
and if nonzero the genuine vertical analysis would make the pin
interval straight. In the case of the common mirror direction choose
two inner pin times bracketing a smaller arc avoiding the ray of $n$.
Take connected crossings between these times inside the closed band
at the fixed stages. Condition (5) holds for some fixed $\eta>0$ by
compactness. The resulting bridge carries the smaller nonlinear arc
and again has $B,C$ on that same nonlinear support with $B=0$.

In particular neither arm has an initial interval on a nonlinear
rectangular hyperbola. Otherwise repeat the preceding pin test so
close to zero that the slot on this same arm, say $A$, is still on
the initial interval at every root, by $0<x\le u$ and positivity of
abscissas off the start. On the part just found with $B=0$ the two
other slots have equal norms. Each must move, since fixing one
confines the other to the intersection of its assigned line or
hyperbola with a circle and hence fixes $C$ by connectedness. But $A$
must move on a line or on the complementary hyperbola, neither of
which contains an interval on the given hyperbola.

Consequently, on either arm a single interval on a line or
rectangular hyperbola cannot run from arbitrarily close to zero to
any fixed positive time. Otherwise two such intervals have an open
time overlap and therefore have the same irreducible support. This
would give an excluded germ. We will always shorten the pin ranges so
that $A,P$ at every root are also within the range of the hyperbola
restriction. This is possible by the same abscissa argument.

## 5. What can connect two witnesses

For $D$ on the positive ray of $n$ let
$$
                    L(D)=D/2+\mathbb R n^\perp
$$
be the perpendicular bisector of $0,D$. We need three properties of
bridges. A time interval below can be a singleton, in which case the
indicated position condition is retained.

1. On a bridge, or a link from a single principal assignment, any two
  collisions have the same pair of times $(a,p)$.
2. Two members of $F_n$ on a bridge are in the same component of
  $F_n$ in the full box.
3. From a member of $F_n$ on a bridge, with $C=D$, to any collision
  on that bridge, the intervening time intervals in both $a,p$ have
  images on $L(D)$.

For property 1, the intervals in $a,p$ are each traversed
injectively. A constant slot fixes the common position, and if both
move their supports are fixed after a subsequence. For parallels
their distinct lines cannot meet. For the same line or the same
hyperbola branch the two intervals cannot share two different
positions, since that would repeat an arc. The two perpendicular
lines intersect only once. These arguments cover mirrors too.

Here are the details of properties 2 and 3.

* On an $A,P$ mirror the line must be $L(D)$. At $B=0$ the pin
  position is fixed. For two such members interpolate the $A,P$
  positions linearly, retaining midpoint $D/2$. The projected time
  intervals on the line give the interpolation. The pin times
  coincide since the whole pin projection is on the reflected
  vertical. This proves both properties.
* In a fan no collision is possible since $B\ne C$. Between two
  members of $F_n$ interpolate $C$ on its ray and take the
  corresponding squares with $B=0$ and the given orientation. All
  positions interpolate linearly and are thus available on the
  respective projected intervals, with continuous parameters.
* In a mixed assignment with $A,P$ on the perpendicular lines through
  $o$, one line is parallel to $n$. At a member of $F_n$ both points
  lie on $L(D)$, so the slot on the parallel line is at $o$ and the
  other line is $L(D)$. Thus $D=2(o\cdot n)n$ is fixed and all
  positions there are fixed. This proves property 2 by injectivity on
  the projected intervals. At a collision both points are $o$, so the
  first slot has the same time as before and the second travels on
  $L(D)$, proving property 3.
* In the remaining mixed case $B,C$ are on perpendicular lines
  through $o$. One of $A,P$ moves, so their common hyperbola passes
  through zero by §4. At a member of $F_n$ we have $B=0$ and $C=D$.
  Since one assigned line is parallel to $n$, either $o=0$ or $o=D$.
  The first is impossible for the nonzero hyperbola level through
  zero. In the second use coordinates along $n,n^\perp$ at $o=D$, and
  put $d=|D|$. The hyperbola is
$$
                           X^2-Y^2=d^2.
$$
At that member of $F_n$ both of $A,P$ would have $X=-d/2$,
impossible. Thus there is no such member.

This proves the three properties, including limits with vanishing
$A,P$ separation. If a bridge is just one point the assertions are
immediate.

### A component in the full box

Suppose a link meets two witnesses $W_-,W_+$ at pin faces or
collisions, with the link disjoint from the end roots. For a single
principal assignment we keep the link itself. In the remaining case
one of the following holds.

* There is one bridge between the two witnesses.
* There are bridges, possibly points, from the two witnesses to
  members $U_-,U_+$ of one connected component of $F_n$.

To see this, take as bridges all connected limits from the same $H_j$
of parts on the indicated mirrors or aligned principal assignments,
including singleton parts. This is a compact family by diagonal
selection. In $F_n$ mark all members reachable from either witness by
one bridge. These are two compact sets. In the absence of the second
conclusion, separate them by clopen signs on $F_n$. Give the
witnesses their own signs as well, consistently since a point is
allowed as a bridge.

Take disjoint closed neighborhoods shrinking to the signed sets. The
connected $H_j$ meet both interiors at late stages since the two
witnesses are in their limit. Take a connected crossing outside the
interiors as in §3. For each fixed pair of neighborhoods condition
(5) holds on such crossings for some $\eta>0$ at all sufficiently
late stages. Otherwise a limit with $B=0$ and direction $n$ would
miss the interiors. Thus taking second limits while shrinking the
neighborhoods sufficiently slowly gives one bridge meeting opposite
signs. The limiting positions cannot all be constant by no pauses and
the distinct signs. Property 2 and the marks exclude every case
except a bridge between the witnesses themselves.

### The reflection on a component

On $F_n$ the positions $A,P$ are reflections of each other in the
line $\mathbb R n$ and $C=A+P$. If $Q$ is a component, the relation
of times $(a,p)$ it supplies is the graph of a homeomorphism between
its two projected intervals, or both are points.

Here is the argument as in C §2. If either projection is a single
time then so is the other by no pauses. Otherwise the two projected
path images are each other's reflections. In any open time interval
of the first projection there is a free arc of unique visits, open in
the projected image. Its reflection therefore has open preimage in
the second projection. Take there a free position of unique visit.
Thus the first projection has singleton fibers over a dense set. The
same holds in reverse.
Cut the compact connected relation at each interior singleton fiber.
The two closed sides are connected, since a separation on one side
would detach a closed part missing that singleton. Their projections
to the other interval are nontrivial intervals by absence of pauses.
Their intersection consists only of the cut value by density of the
reverse singletons. The choice of order of the sides is consistent
under nesting. The dense cuts give a monotone relation, with the
order possibly reversed. A nontrivial vertical interval would
preclude dense singleton fibers in the reverse projection, and
similarly for horizontal intervals. This gives the asserted
homeomorphism.

In particular, between the projected pairs of $U_-,U_+$ the two
passages are matched by reflection, and the sum of each matched pair
belongs to the pin arm. This assertion uses only connectedness in the
full box. No path lifting on the original connected sets is required.

## 6. First traversals of a radial band

Fix the compact arm ranges and small pin ranges as above. Use a fixed
good far pin for each choice of pin arm, with an interior good pin
and then a good near pin as close to zero as desired. On either far
face all roots have both arm times bounded below by a common positive
constant, by (3) and compactness. At the near face both arm times
tend uniformly to zero as the pin tends to zero, by $x+w=u$.

We use a buffer at these faces. Call an interval on a line or a
rectangular hyperbola a supported interval, allowing singletons. By
§4, for a fixed integer $k$ no chain of $k$ successive supported
intervals of an arm can reach from arbitrarily close to zero to a
fixed positive time. Indeed apply the assertion for one interval $k$
times. In particular times reachable from the far faces in at most
three such intervals on either arm are uniformly bounded away from
zero. Times reachable from a near face in at most three tend
uniformly to zero. This applies to the time of each of $A,P$
separately. Every bridge and every link on a single principal
assignment contributes at most one supported interval to each
projection.

### Existence of rays

Each arm has intervals of traversal along rays from zero arbitrarily
near its start. Suppose one does not. Use it as the pin arm,
shortening the pin range and choosing the fixed far and interior pins
within that range. On any component of $F_n$ the pin is then constant
since it would otherwise traverse an interval on that ray. Thus both
arm positions stay on the single line $L(D)$ where $D$ is the fixed
pin position.

Choose a time $a_*$ of unique visit in $\alpha$, sufficiently close
to zero to be outside the far buffer. Take the near pin so close to
zero that its buffer stays below $a_*$. Prescribe the collision signs
by $a-a_*$, which is nonzero at collisions. This is consistent with
the pin faces. By §§3–4 there is a link between opposite
prescriptions at pin faces or collisions.

If either witness is on a face, the alternatives of §5 connect the
two times on $\alpha$ by at most three supported intervals, contrary
to the buffer. Otherwise both are collisions. A single bridge or
principal assignment is impossible by property 1. In the remaining
alternative, property 3 puts both intervening arm intervals from the
first collision through the component to the second collision on
$L(D)$. Hence these two intervals have at most one common position
and are each injective, again giving the same collision times. This
proves the assertion about rays.

### The marks

Choose a closed band of radii $0<r_1<r_2$ traversed along a ray on
the first arm. Choose it so close to zero that every time on either
arm at those radii is below the far buffer. Indeed the origin occurs
only at the start. Keep the same two fixed far faces. Choose the near
faces so their buffers are entirely before all times in this band.
This can be done simultaneously for both choices of pin.

On each arm use **all** maximal intervals of travel on rays from zero
whose radial ranges contain $[r_1,r_2]$. They are closed intervals
away from zero by absence of a straight germ and $x>0$. Each is
strictly monotone in radius. There are only finitely many on the two
arms together, since their time interiors are disjoint and each has
diameter at least $r_2-r_1$. Choose $r_*\in(r_1,r_2)$ so that its
hits on all these intervals are in free straight interiors, possible
by C Theorem 5. Mark these hits. Write $a_*,p_*$ for the first marked
time on each arm, with value $+\infty$ if there is none. There is a
mark on the first arm.

At collisions prescribe minus for
$$
                         a<a_*,\qquad p<p_*,
$$
and plus otherwise. The signs are continuous on collisions since
every marked position has a unique visit on $f$. They agree with both
pin faces.

For each choice of pin arm take the link meeting two opposite
prescriptions. Its negative and positive witnesses $W_-,W_+$ are
faces or collisions. Property 1 and the buffers exclude a single
principal assignment or a direct bridge. Thus there is a component
$Q$ of $F_n$ as in §5, with $U_-,U_+$ reached from the two witnesses
by bridges.

On the way from each witness to the corresponding $U$ neither arm
time can cross or land on a mark. At a face use the buffer. At a
collision use property 3. A nonconstant interval on $L(D)$, which
does not pass through zero, cannot reach the interior of a radial
traversal in time. A constant time at a collision is unmarked. Thus
at $U_-$ both times are strictly before their first marks, and at
$U_+$ at least one is strictly after its first mark. The two pairs of
times are different. Use the reflection homeomorphism on the
intervening time intervals supplied by $Q$.

**Each mark between the two ends of either of these matched intervals
is paired with a mark on the other.** We detail why the whole band is
available. At an end reached from a face, both radii are outside the
band. At an end reached from a collision, neither projected time can
be interior to a radial traversal. For suppose it is the $A$ time.
Its time on the bridge to the collision must be fixed by property 3.
If $P$ moves to $A$ on that bridge, this gives a second visit to an
interior point of a straight traversal with a straight germ, excluded
by Appendix R. If it does not, the end already has $A=P$. Reflection
then fixes that radial ray, so near the end the two matched passages
repeat an open interval, also impossible. The same applies to the
other slot.

Consequently whenever a mark is passed, its full radial subinterval
across $[r_1,r_2]$ lies in the matched interval. Reflection preserves
both rays from zero and radii, so the partner traversal qualifies and
its hit of $r_*$ is marked too. Apply this in both directions. Since
at least one mark is passed, both first marks exist and must be
paired, reading the matched intervals from $U_-$ to $U_+$.

Finally let $v_1,v_2$ be the unit directions at those two first
marks. These are determined by the two arms and the band,
independently of the choice of pin. By §5 the pin arm contains the
whole interval
$$
                  \{r(v_1+v_2):r_1\le r\le r_2\}.
$$
Its length is positive since both abscissas are positive. Using the
other pin arm gives the identical interval, contradicting the totally
disconnected common image. This proves the theorem.

## Appendix R. The straight germ lemma

We give the local proof, using §1 alone from the main argument.
Suppose one arm has a straight germ $y=tx$, with
$\theta_0=\arctan t$. Its short positive positions have genuine
crossings. For a point of $K$ close to zero on the right at angle
$\theta<\theta_0$, (1) gives $\tan\theta\ge t-1$ except for the
equilateral pair. But
$$
     \tan((\theta_0-90^\circ)/2)=t-\sqrt{1+t^2}\le t-1 .
$$
If the angle inequality $\theta>(\theta_0-90^\circ)/2$ is strict, use
the three rays $-90^\circ,\theta,\theta_0$ with $\theta_0$ as the
base ray. The smaller-gap test of
[Chapter X §1](../../rhombic-big-peg.md#s-x-01) holds the middle position
fixed and moves the other three contacts on the two known rays. All
three moving positions are at positive radii uniformly $O(x)$ for
fixed $t$. Indeed the projection of the fixed point on the base and
its distance to the base are $O(x)$, and the third direction is fixed
strictly off the base line. This gives a forbidden transverse degree
on genuine passages.

Reflect for angles above $\theta_0$. The only possibilities for
another position on the right off this ray are $t=0$ with that
position on one of the two diagonals, or $t=\pm1/\sqrt3$ with the
other position on the opposite slope. The second arm must itself have
a germ on one of the possible rays, by connectedness and no
repetition. Applying the same argument to that ray excludes $t=0$.
Thus near zero the right side of $K$ consists exactly of the rays of
angles $\pm30^\circ$.

### Completing the six rays

Consider the rhombus
$$
       A=(0,0),\quad B=(0,2s),\quad
       P=(\sqrt3s,s),\quad C=(\sqrt3s,-s)
$$
for small $s>0$. Use the stage traversal through zero for $A$ and
genuine passages on the three other intervals. For $P$ fixed, the
other three variables give a transverse test. The abscissa equation
determines $C$, the vertical equation determines $B-A$ on the
vertical line and the remaining test has nonzero derivative under
common vertical translation. Trim the $P$ interval about the
displayed position and use slightly wider boxes for the other
contacts. The only exits for roots are at the two $P$ faces, with odd
degree for fixed $P$ throughout its short passage. This persists on
late stage approximants, by uniform convergence for $A$ and by
interpolation of the three genuine passages to linear passages with
the same limiting ends on the designated lines. The height range of
$P$ during interpolation can be kept inside a slightly larger valid
pin range by trimming.

By continuation of degree a connected set of roots meets both faces.
Pass to a first limit at fixed sufficiently late stage. Every root
must have $A$ at a gate, since all other contacts are genuine and
there is fixed clearance from degeneracy. The finite list and
connectedness fix $A=(u,v)$, while $P=(\sqrt3r,r)$ varies over an
interval. The midpoint gives $C=(u+\sqrt3r,-u/\sqrt3-r)$ and
$B=(0,v+2r+u/\sqrt3)$. Perpendicularity becomes
$$
       (u+\sqrt3r)(u-\sqrt3r)+(r-v)(v+3r+2u/\sqrt3)=0 .
$$
The linear coefficient forces $v=u/\sqrt3$. The gate is not at zero,
which is not free.

It cannot lie on the positive $30^\circ$ ray, either. That ray is
itself traversed by $f$ from zero. Take a short interval around its
start, disjoint from the interval used for $A$, from a fixed inner
point on the ray to a point off it. Such an end is available on the
other side in time by no repetition and absence of pauses. Keep the
interval in a small disk, with room left on the ray beyond its
starting position. For every sufficiently late stage its circuit
passage must cross any stage gate on the ray sufficiently near zero.
In fact at that fixed stage the compact portion from such a gate out
to the larger disk boundary is locally pure line in $K$, and as the
original index tends to infinity the circuit approaches $K$. Thus
this passage cannot leave the isolated strip to the specified end
without crossing the transverse cut. The gate used at $A$ would have
to be used twice, impossible by W §2. This argument does not require
the uniform stage error to be less than the distance of that gate
from zero. The possible gate positions at $A$ tend to zero since the
test is on the vertical traversal and $v=u/\sqrt3$.

Thus $K$ has positions arbitrarily near zero on the $210^\circ$ ray.
Reflection gives the same on the $150^\circ$ ray.

No point of $K$ sufficiently near zero has direction in
$(150^\circ,210^\circ)$. Indeed for $150^\circ<\theta\le180^\circ$
use the three rays $30^\circ,90^\circ,\theta$ in the
[three-ray test](../../rhombic-big-peg.md#s-x-01).
The successive gaps are strictly increasing. Hold the
arbitrary point at $\theta$ fixed and move the other three
contacts on the known rays. Their radii are positive and
bounded by an absolute constant times the fixed radius, by
the formulas there. All sufficiently short positive positions
on the known rays have genuine crossings. Reflection treats
the remaining directions.

Use short paths in $K$ from the indicated left points to
zero, trimmed at first contact with the vertical axis.
That first contact is zero by straight isolation at all
nearby nonzero axis positions. Such paths are available
by local connectedness and compactness. They give
two arms confined respectively to $[90^\circ,150^\circ]$
and $[210^\circ,270^\circ]$. At almost every small
abscissa $-x<0$ the ordinate difference is at least
$2x/\sqrt3>x$. By the same-side test (1) and §1 it must
be the exceptional pair $\pm x/\sqrt3$. Closure gives
both left rays. They have genuine crossings at every
sufficiently small positive radius by
C Theorem 5. Pairing either of them with an arbitrary
left point in the opposite angular window gives the same
exception, now at every abscissa. Thus locally $K$ is
exactly the star of six equally spaced rays.

### Genuine transitions

Choose an outer scale $p$ so small that the six ray intervals between
$p/10$ and $6p/5$ all have genuine passages, and likewise at every
smaller fixed scale. Suppose genuine subarcs
lie in the disk $|X|\le p/20$ with two positions tending
to nonzero points on distinct nonadjacent rays. Choose
an intermediate ray whose full line strictly separates
these positions. Rotate it to the positive abscissa
direction and rescale by $p$. Fix a genuine $P$ tending
to $(1,0)$. Use genuine passages $B,C$ along the two
neighboring rays, trimmed to radial range $[4/5,6/5]$,
and as $A$ the subarc between the two positions. Write
$b,c$ for the respective radii. On the exact rays,
$$
 \begin{split}
          |P-B|^2-|P-C|^2&=(b-c)(b+c-1),\\
          B+C-P&=((b+c)/2-1,\sqrt3(b-c)/2).
 \end{split}                                                    \tag{R}
$$
Thus the test $A=B+C-P,\ |P-B|^2=|P-C|^2$ has odd
degree. In detail first interpolate $P,B,C$ to their
nominal positions, replacing radial coordinates by
affine parameters with the same ends. The limiting
formulas require $b=c$ and $A=(b-1,0)$. This excludes
every boundary face uniformly by the radial range, the
size bound on $A$, and strict separation of its ends.
Eliminating $b,c$ leaves the ordinate of $A$ with
opposite end signs. This gives genuine rhombi of area
bounded below, impossible.

On a sufficiently late fixed stage follow the circuit passage for the
vertical traversal from radius $p/80$ on one ray to $p/80$ on the
opposite ray. The passage stays in $|X|\le p/20$, with its ends in
the respective ray neighborhoods away from zero. In the first limit
it gives a finite chain of genuine arcs with successive ends agreeing
at gate positions. Indeed all joins shrink to points of the six rays
other than zero, and at the ends of the passage we may trim away a
partial join. Take a subsequence fixing all its end limits. Each step
either stays at the same ray in its end labels or joins two
neighboring rays, by (R). An arc joining neighbors is confined within
$o(1)$ of the corresponding two rays. A nonzero limiting position on
any third ray would be nonadjacent to at least one end ray.

The finite walk in the six-cycle from a ray to its opposite has two
steps taking some intermediate ray to each of its two distinct
neighbors, ignoring the orientation of the steps. This follows for
example by removing loops. They give two genuine turn arcs. The radii
at their ends on the intermediate ray need not coincide.

### Two adjacent turns are impossible

Rotate the intermediate ray to angle $180^\circ$. The
genuine arcs just obtained join it separately to the
$120^\circ$ and $240^\circ$ rays. Choose a new fixed
scale from the preceding argument less than a tenth of all four
limiting
gate radii. Normalize this scale to one. Use a genuine
point $P$ tending to $(1,0)$ and genuine passages $B,C$
on the rays at $60^\circ,-60^\circ$ with radii from
$1/10$ to $6/5$, in this order for both. The nominal
identities (R) still hold. Put
$$
       F=|P-B|^2,\qquad H=|P-C|^2,\qquad Q=B+C-P .
$$
For large indices $|Q|<2$ everywhere. On $F=H$, $Q$
must avoid both turn arcs. Otherwise this gives a
rhombus with fourth vertex $Q$ and area bounded below,
since $B-C$ and $2P-B-C$ both have lengths bounded
below by the radial range and directions.

For each turn close the arc outside $|X|\le2$ by radial
extensions and the short circular arc between the two
directions. Use the two winding numbers modulo two as
the label of $Q$ on $F=H$. These labels are constant
on connected subsets. Away from the three limiting rays
the labels in the disk are those for the ideal sectors,
uniformly on compact subsets. Indeed the two arcs are
uniformly close to the unions of their respective ray
pairs, and their ends approach the indicated rays at
radii greater than ten. A thin neighborhood of such
a pair in a large disk retracts to the pair, and the
path on this tree can be replaced by the direct path
between its ends, without crossing the specified compact
sets. Thus the labels in the two narrow sectors between
$120^\circ,180^\circ$ and $180^\circ,240^\circ$ are
distinct and nonzero. Near the positive abscissa axis
away from zero the label is zero.

For convenience at each fixed late index approximate
the two real functions $F,H$ on their parameter intervals
by piecewise linear functions in general position.
Keep $Q$ unchanged. The approximation can be arbitrarily
accurate, in particular tending to zero with the index.
By compactness at the fixed index all new equal-value
pairs still give $Q$ avoiding the two turn arcs. Choose
nonzero slopes and disjoint lists of vertex values,
also avoiding the two levels
$$
                     D=13/16,\qquad D'=11/10 .
$$
Use $F,H$ for the perturbed functions. They are
uniformly $o(1)$ from $1-r+r^2$ in the respective
radii $r$. Hence hits of $D$ are either low, with radius
$1/4+o(1)$, or high, with radius $3/4+o(1)$. Hits
of $D'$ have radii tending to the single positive
root of $1-r+r^2=D'$, strictly between $1$ and $6/5$.
At a mixed pair of $D$ hits, one low and one high,
$Q$ tends by (R) to $(-1/2,\pm\sqrt3/4)$, with the
two different nonzero sector labels. At a pair of $D'$
hits it approaches the positive axis away from zero
and has label zero.

On each passage end at the first hit of $D'$ and start
at the last low hit of $D$ before that end. There is
such a hit by the radial crossing. The next $D$ hit is
high and between the two hits the value is strictly
below $D$, since the intermediate radius $1/2$ must
be passed. First consider the product of just these
two intervals from the low hits to the next high hits.
The set $F=H$ meets the boundary only at the four
corners. It is a disjoint union of simple polygonal
arcs and loops, with one end entering at each corner.
Indeed an interior vertex of a linearity rectangle
cannot be on the set by the disjoint vertex values,
and along a shared edge there is a unique continuation
on either side. At the corners both functions decrease
into the respective intervals. Thus the four corners
are paired without crossings. The low-low corner
must be joined to a mixed corner, since joining the
two diagonal pairs is impossible. In particular its
label is nonzero.

Finally take the whole product from the selected low
hits up to the first hits of $D'$. The only boundary
points of $F=H$ are the initial low-low corner, mixed
pairs with a low hit at one initial end, and the final
corner at level $D'$. The same polygonal description
applies. At the initial corner both values decrease
inward, at the final one both decrease inward too,
and all other boundary hits are transverse. Exactly
one boundary point has label zero. This contradicts
pairing of the ends of the arcs and proves the straight germ lemma.

## Appendix G. Generic cuts in a compact limit

Assume an area collapse with compact Hausdorff limit $K$.
We use the compact family of traces, flatness, genuine passages and
Theorem 2 of [the exceptional positions note](exceptional-positions.md),
called EP. This appendix uses no protected disk or local
connectedness assumption. The letters and numbered references
within G are local to this appendix.

Take positive placements of one orientation with both half-diagonals at
least $\delta>0$. As usual $A,P$ are opposite and so are $B,C$.
A component may have auxiliary data. We require of **every** compact
connected subset of the data that each of its slot projections is a
finite union of at most $N$ traces, with consecutive traces meeting
at points in a fixed finite list. A point counts as a trace.
This includes the records of EP III §3 at each fixed finite stage
of any cut construction. In particular, a slot projection missing the
finite list is one trace. Hausdorff limits of these slot projections
have the same property, by taking limits of the finitely many traces.

Choose finitely many gates independently in free Lipschitz graph arcs
of $K$, subject to residual conditions on the product. In fact the
proof also covers gates in any prescribed straight traces, including
ones with other strands approaching them. We use a countable list
of compact arcs with all their rational subintervals. It consists of
free Lipschitz graph arcs that are traces and straight intervals that
are traces. It is enough that any free Lipschitz graph arc have listed
arcs in every open part and likewise for all straight traces. For
straight intervals use the countable list of lines from EP III §1.
On any listed support, the union of the relative interiors of traced
intervals is open in that support and so has a countable subcover.
Trimming supplies the desired lists. We can always use gates on
smaller open parts of the prescribed arcs.

The principal assignments are the following fixed supports.

* Four parallel lines with different lines in each opposite pair.
* In one translated orthonormal frame
  $$
               E=2xy=q\quad(A,P),\qquad D=x^2-y^2=p\quad(B,C).
  $$
  On a zero level use both lines, one per slot. Call an assignment
  with just one zero level mixed and one with both levels zero a fan.

In a mirror one pair is on a line and the other pair is reflected in
that line. Its directed direction is $e=(P-A)/|P-A|$, even if the
line carries $B,C$. An attachment of an assignment to a mirror is at
a configuration with one slot at the origin of a zero pair, its
opposite slot nonzero, and the latter's line the mirror line.

**Claim.** Suppose a compact connected family $H$ as above has a gate
in at least one slot of every member. If the plane tuple is
nonconstant, it has one of the following descriptions.

1. It stays in one principal assignment.
2. It is a mirror interval with only one length changing, or one
  principal assignment with such intervals attached. All the
  intervals use a single mirror axis.
3. There is a finite list of mirror axes. Every tuple is on a mirror
  of the list or on an attached principal part. All the mirrors have
  the same directed $e$. Each axis has a gate **on** it with the
  opposite slot on it too, at a tuple of $H$. Form a graph by joining
  two axes when they occur this way simultaneously at one tuple, with
  a gate in each opposite pair. This graph is connected.

In 2 and 3 use $e$ of the mirrors. Each participating assignment is
mixed or a fan. It connects in the plane tuple projection to an
attachment on one of the indicated axes. At direction $e$ the two
slots of its aligned zero pair are on that axis, with one at the
frame origin. Thus the center of **every** tuple of direction $e$ is
on an indicated axis. Every line and irreducible conic used as a
moving support carries an interval that is a trace. We call 2 and 3
the network alternatives.

In particular, if a gate with its opposite on the gate line is
possible in only one specified pair, alternative 3 has just **one**
axis, carrying that pair. A change of axis requires a simultaneous
occurrence, even when the family is not path connected.

The fixed-gate theorem is proved first. A difficulty in this generality
is that it is insufficient to follow paths to a first exit from one
assignment. A connected set can exit by oscillating toward a whole
interval. The proof counts certain intervals of oscillation and uses
two of them at once.

### 1. Regular positions and intervals of oscillation

On a genuine horizontal interval all but finitely many interior
positions are flat with respect to the horizontal direction,
by C Theorem 5.

On each listed line mark the positions belonging to some nontrivial
straight trace but not strictly interior to any such trace, and those
in the union of these interiors where flatness fails. There are only
countably many marks. For the first kind each is an end of a component
of the open union. For the second use a countable subcover of the
interiors. On a nonlinear listed conic mark the positions of the
first kind in its branch order. On every interval that is a trace
on a nonlinear conic, the positions where $K$ is locally just that
conic contain a dense open subset, by EP Theorem 2 applied to all
subintervals. Thus among points on nontrivial traced intervals of
the conic those without this local property form a meager subset
of the full conic, by a countable cover and the first-kind marks.
The list of lines and irreducible conics carrying nontrivial traces
is countable, since the latter all contain open free arcs and distinct
ones have finite intersection.

Here is another countable list on any fixed line. Put it on the
horizontal axis. Take all nontrivial closed intervals $I$ with the
following two properties on the upper side, then repeat on the
lower side.

1. There are traces strictly above the axis converging to $I$.
2. In every slightly enlarged open strip of abscissas containing
   $I$, some trace passes from height zero to a positive height.
   The positive height can depend on the enlargement.

Call these intervals of oscillation. By closure each is a straight
trace. We claim that **their collection is countable**. It suffices
to show that each is isolated in the collection for a fixed side.

Normalize the first interval to $[-1,1]$ and let another $J$ on
the same side have endpoints within $1/10$ of the corresponding
ends. We show $[-1,1]\subset J$, after which interchanging the
intervals (with an arbitrarily small tightening of the initial
bounds if necessary) proves the claim. Take a trace $R$ as in 2
for $J$, confined to an arbitrarily small enlargement inside
$[-1.2,1.2]$. For any small $\epsilon>0$ take a passage $U$
from 1 for the first interval, trimmed to
$[-1+\epsilon,1-\epsilon]$. Fix $0<c<\epsilon/10$.
The heights on $U$ are strictly positive and can be taken
arbitrarily small compared to $c$ and to the top height of $R$.

At $M=(x,y)$ on $U$ count the crossings by $R$ of height $y$
to the left of $x-c$ and separately to the right of $x+c$,
using degree on the actual traversals. Both counts are constant
along $U$. Indeed a crossing of a small band about $y$ localized
near either dividing abscissa is excluded by EP I §3 (4).
The crossing there has abscissa $a$ with $|a-x|$ near $c$, so
$a$ and $2a-x$ are both strictly interior to the horizontal trace.

Here are details of this use of degree. Choose the low heights first
so that no horizontal trace of length $c/100$ occurs at any of them,
by EP I §1. On a fixed such $U$, on sufficiently late actual paths,
every component of $|y_R-y_M|<2\eta$ has abscissa spread $<c/50$
for sufficiently small fixed $\eta$, uniformly in $M$. This follows
by shrinking the tolerance to zero and taking a limit, with the
ends of $R$ outside the band. No traversal of
$[-\eta/3,\eta/3]$ by $y_R-y_M$ inside the band can come
within $c/10$ of a divider. Otherwise a limit for fixed $\eta$
gives the excluded crossing, using the spread bound. Count the
nonzero degrees on components of $|y_R-y_M|<\eta$ on each of
the indicated sides. They sum locally constantly as $M$ moves
by the narrower-band argument of EP VII §1. The total count
including the middle region is one with the rising orientation.

Somewhere near $x=-1/2$ the left count is zero. Use a short
subpassage of $U$ there of abscissa width, say, $c/10$. It is
nonhorizontal by the same horizontal finiteness. Pick a level
strictly traversed on it. No point of $K$ at that height in
$[-1.2,1.2]$ can lie to the left of the divider for a corresponding
$M$ on that subpassage, even with a small margin, by EP I §3 (4)
now using the crossing on $U$. Indeed $2a-x_R$ for $a$ in this
window and $x_R$ on the left is strictly inside $[-1,1]$.
Compactness gives the assertion on late paths. Likewise the
right count is zero near $x=1/2$. Thus the middle count is one
throughout. Every abscissa of the trimmed traversal is within
$c$ of the enlarged interval for $J$. Send the enlargement,
$c$ and $\epsilon$ to zero. This proves the claim.

We will also use the resulting countable lists of endpoints.
At a flat position on a line the same two sequences of missing
levels work on a whole neighborhood along that line.

### 2. Extracting a principal part at one gate

Fix a gate $A$ on one of the listed arcs $S$. By passing to a
dense open set and using countably many smaller arcs, we may
assume that $S$ is straight, lies on a nonlinear rectangular
hyperbola, or has no subarc of either kind. Use the same
subdivision convention on the lists for the other slots.
Require the gate to miss all the listed full supports unless
its arc is contained in that support. Also avoid centers of
circles carrying a nontrivial trace. There are countably many
such circles by EP Theorem 2. Thus on a nonconstant connected
family through this gate neither $B$ nor $C$ can be constant.
For instance a fixed $B$ would confine $C$ to a circle about
$A$ by the equal sides. With $P$ fixed the only motion is a
mirror interval on the perpendicular bisector of $A,P$.

For a straight $S$ work first in the transverse region, where
$P$ is off the line of $S$. For other $S$ work in the entire
positive region. For a residual choice of the gate we claim
that **every connected compact family with $P$ moving contains
a connected principal part with all of $P,B,C$ moving**.

#### 2a. Avoiding stationary opposite positions

The possible opposite positions supporting a motion at fixed
$A,P$ are in the countable set of reflections $R_L A$ across
lines $L$ carrying straight traces. We need an interval of
moving $P$ where none of these positions occurs.

First restrict to a subcontinuum with $P$ varying on one of
the listed arcs $I$. Indeed its projection contains a nontrivial
trace. If this trace is nonstraight take a listed free arc inside
it by EP Theorem 2. If straight use a flat interior portion.
In either case take the component through a suitable member in
the inverse image of a small closed $P$-ball. It reaches the
sphere by boundary bumping and stays on the chosen arc, using
flatness in the straight case. Make $I$ disjoint from $S$ by
shrinking both. All choices can be made from the countable lists.

Avoid the relative boundaries in $S$ of the closed conditions
$R_L A\in I$ for all the listed lines and arcs. Thus an interior
coincidence on $I$ gives an actual local reflection of the
two arcs at these points. We show that if the reflected
positions are dense in an interval of $I$, there is only a
circular possibility to check.

For an interior point $Q$ of a Lipschitz graph arc consider
the limiting set of unoriented directions of all its local
chords, intersecting the closed sets of directions on shrinking
neighborhoods of $Q$. This is a closed interval of angular
length less than $\pi$ in the projective circle. Indeed the
chord parameters with strict increasing order form a connected
set, and the graph has bounded slopes in its frame. Use the
midpoint $\lambda(Q)$ of that angular interval, modulo $\pi$.
The endpoints are continuous on a residual set, since the
lower and upper limiting slopes are semicontinuous in the
appropriate senses. Local reflections transport these intervals
and their midpoints.

If the reflected positions are dense on a fixed rational
subinterval of $I$, it follows at every continuity point $Q$
there that
$$
              \lambda(Q)=2\arg(Q-A)-\lambda(A)\pmod\pi .
$$
If only one $A$ gives density, exclude it, for each such choice.
For two distinct such positions $A,A'$ the difference
$\arg(Q-A)-\arg(Q-A')$ is constant modulo $\pi/2$ on the
entire subinterval by continuity and hence constant modulo
$\pi$ by connectedness. Thus the arc lies on a circle through
$A,A'$ or on their line. The latter possibility requires $S$
locally on that line by reflection and is excluded by the arc
choice and transversality. In the former case $S$ is locally
on the very same circle at $A$, since reflection interchanging
two of its points preserves that circle.

Such a circular interval cannot carry the proposed motion.
Write $O$ for the center and restrict to a smaller closed
interval avoiding the antipode of $A$, with free genuine
passages on the circle at both $A$ and the moving $P$.
Here and below a moving slot on a subinterval can be retained
by the ball and boundary bumping argument. We can avoid
$A+P-O\in K$ throughout some smaller interval. Otherwise
for a fixed rational interval $J$ we have $A+J-O\subset K$.
The condition is closed with empty interior in the circular
arc of $A$. An open interval of choices would put an open set
of sums in $K$, using two independent tangents, contrary to
empty interior. Use countably many circular subarcs from the
free graph lists, including all rational restrictions lying
on circles. This exclusion keeps $B,C$ away from $O$.

The line of $B,C$ passes through $O$ and its direction varies
with $P$. Thus the direction of $B-O$ modulo $\pi$ varies.
Use a short interval of directions. In the finite union of
traces for the $B$ slot, take a genuine strict angular crossing
of an interior direction at which the radial line carries no
straight trace. One can take this crossing arbitrarily small
about a limiting position $B_0$ by trimming in angular bands.
A limit in the single direction is necessarily a point. Use
a corresponding tuple and hold $C$ at its limiting position.
The circle passages at $A,P$ solve the two midpoint equations
with independent tangents. With the midpoint fixed, perpendicularity
is exactly collinearity of $B,C,O$, and has the two strict
signs at the ends of the $B$ crossing. Indeed $P-A$ is a
nonzero multiple of the rotation of the midpoint radius, and
the determinant of that radius and $B-C$ is, up to sign,
$\det(B-O,C-O)$. These tests on genuine passages give a
positive rhombus by degree. More explicitly, interpolate the
last equation to a sign-changing affine function of the crossing
parameter, using its signs on the zeros of the midpoint equations
on the two end faces. Then use the nonzero midpoint degree.
The strict boundary clearances persist on the actual passages.
This is impossible under collapse.

Consequently in the moving $P$ interval we can take a smaller
one avoiding every stationary mirror position. Every nonconstant
subcontinuum in it has all three other slots moving. Restrict
successively to a listed arc for each of $B,C$ as for $P$.
All motions remain nonconstant.

#### 2b. A rectangle

For each choice of the four disjoint compact arcs, a rational
subinterval in the $P$ arc, one in the $B$ arc and a rational
positive lower bound on the half-lengths, impose on $A$ that
all the indicated $P$ positions and all the indicated $B$
positions have completions on these arcs. The two requirements
are separate, with no prescription of both other slots at
once. Work with a strict transverse margin on the whole product
when $S$ is straight. These are countably many closed conditions.
Avoid their boundaries. The preceding extraction therefore
gives open rectangles of completable pairs $A,P$ and $A,B$
on the same four arcs.

Unless $A,P$ have parallel straight supports, use the argument
of EP III §1, “Why a rectangle gives the conics”, allowing zero
levels. There is positive product measure of independent-tangent
pairs by integration, and the local barrier on the four individual
arcs yields open subarcs on the stated four conic supports.
Traced straight arcs that are not free cause no difficulty.
At this step all positions and passages are restricted to the
four chosen arcs, exactly as in that proof. Since the arcs were
chosen on full supports or without any such subarc, the entire
four assigned arcs are on these supports.

For parallel $A,P$ use coordinates $A=(a,0),P=(p,h)$ with
$h\ne0$. At a fixed $B=(b,u)$ in the $A,B$ rectangle,
$$
        p=b\ \pm\sqrt{(a-b)^2+2uh-h^2},\qquad
        C=(a+p-b,h-u).
$$
As $a$ varies on an open interval one branch works on a
subinterval, by closedness and Baire. The abscissa of $C$
cannot be constant there. The only constant case gives
$u=h/2$ and $C=B$. Hence the arc of $C$ contains a horizontal
interval and is itself horizontal. By the midpoint equation
and the $B$ interval the same holds for $B$. If the latter
two lines coincide, $P$ is fixed by reflection at fixed $A$,
which was excluded. This proves the claim.

### 3. Recovering a level from one opposite pair

Suppose a compact connected family through the gate has $P$
moving entirely on the assigned $E=q$. For a zero pair this
means $P$ on the vertical line, with $A$ on the horizontal
axis in the transverse region. For $q\ne0$ use the frame of
the conic of $A$. There are only countably many such frames.

**Claim.** For a residual choice of $A$ the common value
$D(B)=D(C)$ is constant. Equality follows from the midpoint
and perpendicularity. For $m=(A+P)/2\ne0$ the chord $P-A$
is perpendicular to $\nabla E(m)$ and hence parallel to
$\nabla D(m)$, and for $m=0$ use antipodality.

At each marked $P$ of §1 require that the perpendicular bisector
of $A,P$ contain no nontrivial interval of $K$. This costs a
meager set. An interval of bisector parameters for an open
arc of choices of $A$ would give interior in $K$. Indeed
parametrize the line by $m+tJ(P-A)$ with $J$ rotation by a
right angle, and use closed conditions on rational $t$ intervals.
The lines vary analytically and are not constant since reflecting
a fixed $P$ gives $A$. Somewhere the two derivatives are therefore
independent. The same applies for $P=-A$ on a nonlinear conic
since the direction varies. We need only countably many such
conditions.

If $D(B)$ varies, take an interior value $p$ strictly crossed
on a $B$ trace, excluding the countable list of levels carrying
traces and also excluding values arising at any marked $P$ or
at $P=-A$. Indeed at each of these exceptional positions the
bisector has compact intersection with $K$ containing no interval.
The quadratic $D$ on the line takes this set to a nowhere dense
set, by subdivision into intervals of monotonicity or constancy.
Trim in bands about $p$ to get arbitrarily small genuine crossings
near some $B_0$ in the slot projection, and use a corresponding
tuple. The associated $P$ is an interior position of a genuine
passage along its support since the connected $P$ interval is a
finite union of traces and $P$ is unmarked. Here a nontrivial
connected interval covered by finitely many closed intervals and
points is already covered by its nontrivial intervals.

The midpoint equations solve on the genuine $A,P$ arcs with
independent tangents. For the nonlinear case parallel tangents
at distinct points would give antipodes. Hold $C$ fixed in the
limiting sense. On the midpoint solutions the remaining equation
is a nonzero continuous multiple of $D(B)-D(C)$ locally, by
the gradient identity above. The crossing gives a genuine
positive rhombus as in §2a. This proves the claim.

One further local observation concerns four parallel supports.
In a neighborhood of a parallel placement where any two of
the horizontal columns of the rhombus equations are independent,
suppose two specified positions have genuine horizontal passages
around them at their assigned levels. On a sufficiently small
compact connected family of solutions keeping these two levels,
the other two heights are constant. Indeed the two genuine
passages solve horizontal midpoint and perpendicularity
locally with invertible derivative. The remaining vertical
midpoint equation precludes a strict crossing of one of the
other heights through any value matched at the remaining slot.
A varying height would have such a crossing on a trace, so
the same three-test degree applies. This works with the gate
as either of the genuinely moving positions, since the test
for collapse is free to move away from the gate.

### 4. Continuing a single assignment

If the gate arc is on no listed support, §2 precludes any
$P$ motion. If it lies on a nonlinear conic, a moving $P$
must stay on the same conic throughout. Otherwise restrict
about a $P$ off it by boundary bumping in the $P$ coordinate.
The principal part supplied by §2 contradicts uniqueness of
the gate support. Thus §3 applies.

Let the gate arc now be horizontal, with $P$ off it throughout
the compact connected family $H$, and $P$ moving. Use §2 to
choose a compact principal continuum in $H$ with all three
other slots moving. Let $F$ be the closed condition of its
four supports. For a fan allow **either** line of $D=0$
for each of $B,C$, including the possibility that both
are on just one of them. Let $E_0$ be the component of
the inverse image of $F$ containing the chosen continuum.
There is a fixed positive area cutoff and transverse margin.

For reference the possible fan tuples at fixed $A=(a,0)$
relative to their origin have a simple description. Write
$P=(0,u)$. The principal tuples are squares with remaining
positions
$$
                ((a+u)/2,(a+u)/2),\qquad
                ((a-u)/2,(u-a)/2)
$$
in the order given by orientation. The other possibilities
occur at $u=\pm a$. Each is a mirror interval at fixed $P$
on which the two other positions slide on a single diagonal
line with fixed sum. It meets the squares only at the
attachment with one slot at zero. Thus a connected projection
in this set meeting two different $P$ values contains the
intervening square interval, including the attachment of any
mirror portions it uses. This follows by separation at the
attachment. A cutoff can only restrict the available part.

#### 4a. Small connected sets through the supported positions

For every plane tuple of $E_0$ there is an open neighborhood
such that **any** compact connected subset of $H$ with plane
image in the neighborhood and meeting $F$ stays in $F$.
Here are the generic choices and the proof.

For a parallel part put $A=(a,0)$, and write $u,v$ for the
levels at $B,C$. Set $d=x_B-x_C$, $Q=u^2-v^2$. Then $Q\ne0$,
and
$$
 x_P=a-Q/d,\qquad x_B=a-Q/(2d)+d/2,\qquad
 x_C=a-Q/(2d)-d/2.                                      \tag{5}
$$
Two prescribed abscissas in different moving slots determine
$d$ up to finitely many choices by subtraction, and then $a$.
The corresponding finiteness for a fan on its square interval
follows by the affine formulas above. Avoid every pair of
marks in §1, including also the endpoints of all intervals
of oscillation, on any two moving slots at such a tuple.
This costs only countably many choices of $a$. In the
parallel case all three traversed intervals consist of
positions on nontrivial traces by the finite trace property.
Thus at least two of the moving positions are flat. Use
their missing levels to keep them on their lines. The
vertical midpoint equation keeps the third there too.

In the conic case $P$ runs in a vertical interval. If it is
unmarked, its flatness keeps it on its line. Then §3 gives
the required constant level if $P$ moves. If $P$ stays fixed
and $B,C$ move, their line is a listed line $L$ reflecting $A$
onto the vertical line. For a generic gate this requires $L$
to be one of the two diagonals through the intersection of
the gate and vertical lines. Indeed $L$ must reflect the
entire gate line onto the vertical one by excluding the
countably many isolated coincidences. In this case the level
is zero throughout. This argument applies in a neighborhood
of every such tuple over an unmarked $P$, by the common
missing levels. The special values $u=\pm a$ can be required
to be unmarked whenever on a nontrivial vertical trace.
This covers also any attached mirror intervals in $E_0$,
since the $P$ projection contains the attachment on its
nontrivial traced interval.

At a marked $P$ on the square interval of a fan, $B,C$ are
unmarked by the two-position exclusion, and both nonzero.
Their positions are on nontrivial traces along their lines.
Indeed a compact inner square interval avoiding the special
values is covered by a connected lift crossing its $u$ range.
To see this use clopen separation in the closed band if no
component connects its two boundary levels. This would
disconnect the full continuum. End values follow by limits
and the uniform bound $N$ on the number of traces. Flatness
keeps $B,C$ on the assigned lines and the gradient identities
force the vertical support of $P$ too.

For a mixed part, at every fixed marked $P$, require that
when the two remaining positions are on nontrivial traced
intervals of the assigned nonlinear conic, $K$ is locally
just that conic at both of them. Indeed the positions vary
analytically with $a$ on the open parts where the assignment
has a positive solution. With $h=|A-P|/2$, $k=|B-C|/2$,
their common level satisfies
$$
             p=\tfrac14(a^2-u^2)(1-k^2/h^2).                \tag{6}
$$
The nonzero $p$ determines $k$ smoothly there. Neither
position can be constant on an interval by the fixed circle
equation for $A$ about that position. Thus preimages of the
meager exceptions of §1 are meager by analytic local inversion
away from isolated critical points. In $E_0$ both remaining
positions are on nontrivial trace intervals since their
projections are finite unions of traces, on a single conic
branch each, and nonconstant. The free conic neighborhoods
keep $B,C$ on the conic, forcing the vertical support of $P$.
In both uses of the gradient identities the midpoint is
nonzero by transversality.

#### 4b. What an exit would give

Suppose $H$ is not confined to $F$. Write $f$ for the distance
of the plane tuple to the closed assignment. For sufficiently
small $\eta>0$ the component $V$ of $\{f\le\eta\}$ containing
$E_0$ stays within the union of the neighborhoods of §4a,
since these components decrease to $E_0$. It reaches $f=\eta$.
Within $V$ there are compact connected sets $H_j$ with
$0<f\to0$ uniformly, converging in their plane images to
a nonempty compact connected set $T\subset F$. We can require
also that in every neighborhood of $T$ there is a compact
connected subset of $V$ meeting $F$ and also $f>0$, with all
its plane positions in that neighborhood. Moreover $T$ is a
projection of a connected compact subset of $V$.

Indeed choose $b_n\downarrow0$ below $\eta$. Take a continuum
in $V$ with $b_n\le f\le\eta$ meeting both levels, by boundary
bumping at $\eta$. Inside it choose nested subcontinua for
$b_n\le f\le b_j$ for $j<n$ from large levels to small, each
containing the same chosen $b_n$ point and reaching $b_j$.
Take compact connected limits for fixed $j$ along a free
ultrafilter in $n$. They are nested and meet zero and $b_j$.
Intersect over $j$ and project to get $T$. Choose the $H_j$
from the positive bands at sufficiently late $n$ for Hausdorff
approximation of each projected limit. Connectedness under
these limits follows by separating any two proposed parts
of a compact limit by open neighborhoods. This also works
for compact Hausdorff records. Here $T$ need not be assumed
to lie in the original $E_0$. We use that §4a holds near
$E_0$ for all contacts with $F$.

By §4a the set $T$ is not a point. In a mixed part it therefore
contains an analytic interval of solutions with $P$ moving,
by (6). On that interval choose both $B,C$ locally free on
their supports, by §1 and nonconstancy of both analytic
coordinates on every interval. This uses the finite trace
property for the continuum projecting to $T$. All nearby
solutions are in $F$, contrary to $H_j\to T$. This proves
continuation for the mixed case.

In a fan, $T$ cannot consist solely of mirror tuples. Indeed
then $P$ is fixed at one of the two positions $u=\pm a$.
One may take $V$ close enough to $E_0$ to avoid these values
unless they occur on $E_0$, by finiteness. In that case the
common missing levels at $P$ confine the entire connected
sets meeting $F$ near $T$ to the vertical line in that slot.
The argument of §4a using §3 keeps them in $F$, impossible.
So the fan case contains a nontrivial square interval.

#### 4c. Approaches to a parallel or square interval

First work on the nontrivial interval of parallel or square
tuples in $T$, away from any fan attachments. Each moving
slot varies analytically and nontrivially and its interval
is covered by finitely many straight traces, using the
connected lift of $T$ and the same band argument as in §4a
in the fan case.

Exclude finitely many parameters where one of the moving
positions is nonflat, lacks a genuine passage in both directions
along its line, or has zero derivative along the interval.
For the parallel formulas exclude also $d^2=|Q|$.
We claim that around every remaining interior tuple on a
parallel part or on the square interval away from attachments,
for all sufficiently large $j$ **none** of $P,B,C$ on $H_j$
can be exactly on its assigned line.

Indeed otherwise take tuples tending to this one with such
a slot on its line. By flatness this slot remains on the line
on the component in a fixed small closed ball about the tuple
in plane data, through the chosen member. This component
has plane diameter bounded below independently of $j$, since
$H_j$ reaches outside. On the parallel part the two horizontal
positions including $A$ solve the horizontal midpoint and
perpendicularity equations as in §3. The two corresponding
columns are independent by (5) and $d^2\ne |Q|$. Thus the other
two heights are constant on this component. At least one of
them differs from its assigned height, and the difference
tends to zero. The projections of **all three** moving slots
have diameter bounded below on these components. Otherwise a
connected limit inside $T$ in the ball would be nontrivial
but have a constant one of these coordinates, contrary to
(5). Hence a horizontal trace of length bounded below occurs
at a displaced height, by the uniform bound $N$. This
contradicts EP I §1.

In the fan, if the slot on its assigned line is $B$ or $C$,
a component of this size has $P$ moving, by the same limiting
argument. The principal extraction of §2 gives a fan with
the very same frame. Indeed a horizontal gate and a moving
adjacent slot on the specified diagonal line determine the
origin and force both levels zero. This contradicts $f>0$.
If the slot is $P$ on its vertical line, §3 gives a constant
level on this component. It must be nonzero, again since
$f>0$. We have already proved continuation for a mixed
part. Apply it to this principal component inside the
original $H$. The whole $H$ would be on the nonzero level,
contrary to its fan interval. This proves the claim.

It follows that every closed subinterval of regular square
or parallel tuples as above is approached in each moving slot
by genuine traversals strictly off its line. Indeed in $H_j$
take a connected crossing of a slightly larger regular band
of the real parameter $d$ or $u$, by clopen separation.
In the fan this band misses the mirror parameters. The
projections of the crossings converge to the respective
intervals, by the uniqueness of the tuple at each parameter
in this band. They miss all the fixed joining positions for
large $j$, since they stay strictly off the line and tend
uniformly to it. Thus each is one trace, and we may fix the
side by subsequencing.

By EP I §5 the open triple of any such projected interval
is flat. This gives flatness **up to every omitted parameter
and the ends**. Indeed on a neighboring regular interval the
coordinate is strictly monotone and reaches the omitted value
in the limit. Use a closed subinterval so near it on one end
that the open triple includes that value. In particular a
mirror protrusion in $T$ is impossible. At the attachment
its zero slot would have both a flat square line and a
transverse segment leaving it. Thus $T$ consists just of
parallel or square tuples. Each of its slot intervals is flat
throughout.

No member of any sufficiently late $H_j$ has a moving slot
on the corresponding line. Otherwise take a limit over the
exceptional parameters. A fixed small ball still confines that
slot to the line on a component reaching the sphere by flatness.
The resulting nontrivial connected limit in $T$ includes a
regular interior parameter, contradicting the preceding claim.

Finally at least two moving slot intervals of $T$ are intervals
of oscillation of §1. The $H_j$ give condition 1 for all
three after fixing sides, by avoidance of the finite joins.
For condition 2 use the nested compact connected sets in §4b
meeting $F$ and with positive maximum $b_j$. Their plane
images converge to $T$. At least two moving slots admit
off-line positions in each such set, since keeping two
slots on their assigned lines forces the third there too.
For a fan this uses the identities in §4a if $B,C$ are kept
on their lines. For $P$ and one other use the vertical and
horizontal midpoint relations and perpendicularity, as
qualified below. Each off-line slot has a trace meeting
both its line and an off-line position in the corresponding
strip, by connectedness and the finite trace property.
It cannot lie on the side opposite to the approach just
obtained, by EP I §2 with the limiting interval as reference
and a slightly enlarged strip.

In the fan the qualification is needed at $u=\pm a$.
Keeping $P$ and, say, $B$ on their lines also allows $C$
to move onto the same line as $B$ at this special position.
This is still in $F$. More generally once $P$ is on its
vertical line, $D(B)=D(C)$, so one remaining slot on its
line suffices for membership in $F$. Hence any member with
$f>0$ does have at least two slots off the assigned lines,
as used above.

Take a common pair of slots for infinitely many $j$.
In the fan their projected intervals have their endpoints
at the same two square parameters by the affine formulas.
For (5), the $P$ abscissa is strictly monotone and at most
one of the other two coordinates has a turning point on
the parameter interval of fixed sign. Even the coordinate
with a turning point attains at least one extreme at an
endpoint. Thus the two chosen slots have simultaneous
endpoints of their intervals for some parameter. This
violates the pair exclusion in §4a. The contradiction proves
the fixed-gate continuation in all transverse cases.

### 5. The shape of one fixed-gate component

We detail the resulting description, including tangencies.

For a gate on no listed support only mirrors with fixed $P$
are possible. For a nonlinear gate or a transverse horizontal
gate the preceding sections give the following possibilities.

1. A mirror interval, with $P$ fixed and $B,C$ on a common
   line which carries a trace if they move.
2. A connected principal part, possibly with finitely many
   mirror intervals attached at a zero level of the other pair.

In the second alternative the principal part moves in all three
non-gate slots. To verify the statement at a zero level where
$B,C$ share a line, $P$ then equals the fixed reflection of $A$
in that line. All variation is in the length of $BC$.
Its interval to the unique attachment with a slot at the
origin must be present, since any missing intermediate length
would separate the part with both slots nonzero on that common
line. The midpoint there cannot be the origin for a generic
gate. Indeed it would put the gate on a perpendicular through
the origin of the assigned frame, excluded for a nonlinear
gate and impossible on a transverse fan. Retracting the
intervals to the attachments leaves a connected principal
part in the plane tuple set. The assignments of distinct
lines to $B,C$ there cannot change since the two choices
are disjoint closed sets. All indicated nonconstant slot
intervals on supports supply genuine passages in their
interiors away from finitely many divisions. For square
intervals this was explained in §4a. For a nonlinear gate
one uses the branch parameter of $P$ in the same band
argument, on intervals where $P$ varies. If $P$ is fixed
in a principal conic part, the midpoint fixes $B,C$ up
to finitely many choices since their prescribed conic or
distinct lines meet their bisector in finitely many choices
for at least one of them. A nonconstant principal interval
therefore has all remaining slots moving, by the circle
argument. In general the finite trace property on the
whole continuum also supplies all these traversals on the
union of the assigned supports. A slot may turn from one
line onto another in such a union. Interior points away
from the crossings then have genuine passages along their
lines except for at most countably many divisions. Indeed
on a compact inner interval away from crossings each point
has a straight trace of fixed positive diameter through it
in that line, by first exit within a realizing trace.
Thus the open interiors of the straight passages cover
it except for endpoints of the open components.

For a horizontal gate $A=(a,0)$ allow now $H$ to meet
$Z_0=\{y_P=0\}$. There the tuple is a mirror with axis the
gate line. For each point outside $Z_0$ take the nested
components through it in the portions $|y_P|\ge\epsilon$
as $\epsilon$ decreases to zero. Each reaches the boundary
level, by boundary bumping. Their increasing union has
closure meeting $Z_0$, with $x_P=s$ fixed throughout by
§4 since the ordinate varies. The other level is fixed
as well, in the frame based at $(s,0)$, by §3. In that
frame use (6) with $a$ replaced by $a-s$. At $Z_0$,
$$
           h=|a-s|/2>0,\qquad k^2=(a-s)^2/4-p .
$$
The attachment is therefore unique, since orientation
fixes $B,C$. Retraction to this tuple and identity on
$Z_0$ is continuous by the formula, so the tangent part
in plane tuples is connected. Each preimage of a retraction
value in the plane tuples is connected by the joining
continua just constructed. A nontrivial such preimage
uses a single $s,p$, with a principal part and possible
mirror intervals as above. There are at most countably many
nontrivial ones since their vertical lines and levels are
listed. To see the listing, the $P$ motion contains an
interval on its vertical line, and away from mirror values
every other slot moves on a conic or a line, with the
band argument supplying traces. If the tangent part is
only a point, there is just one such principal assignment
when there is transverse motion.

We specify a detail on the use of actual germs of mirror
lines. For an attachment to a nontrivial mirror interval
at fixed $P$, the slot at the origin moves on the mirror
line. For an attachment to a nontrivial tangent part at
the horizontal gate, the slot $P$ at $(s,0)$ must also
move along the mirror line. Otherwise $B,C$ would move
on the vertical line of abscissa $(a+s)/2$. When this line
is listed exclude the equality at the outset for every
listed $s$. To justify the listing and the genuine germ
even if the tangent part has only been shown connected
in plane tuples, use the following observation.

If $P$ is fixed on the tangent part and there is only one
transverse assignment, the other two slot projections are
on a finite union of the vertical line just mentioned and
the conics and lines of that assignment and its finitely
many attachments. An interval on the vertical line gives
genuine subintervals by first exit away from the finitely
many intersections. If there is no transverse assignment
the listing is immediate.

#### A horizontal interval with vertical segments

Suppose $P$ moves on the tangent part. The entire $P$
projection of $H$ is a horizontal interval $I$ together with
vertical segments above or below its positions, on at most
countably many vertical lines. Indeed each transverse point
is joined in projection to its attachment. This set is a
finite union of traces. We claim that only finitely many of
the verticals occur.

Indeed by C Theorem 5 there are only finitely many nonflat
interior positions of $I$. Every vertical segment of positive
length meeting $I$ at an interior position gives such a position.
For example the segment is a finite union of genuine straight
traces, so no flat rectangle there could have the required
missing levels in both directions. Include the two endpoints
of $I$ as well.

In particular a nontrivial tangent part with $P$ moving
has genuine horizontal passages except for finitely many
positions, by C Theorem 5. Moreover transverse attachments
to a moving tangent part
occur at only finitely many $P$ abscissas. At each
abscissa of attachment, the boundedness of the possible
levels does not alone imply finiteness of attachments in
the full tuple. We use only finiteness of the abscissas,
and the earlier countability for the full attachments.

#### The direction of moving mirrors

At a mixed principal attachment, in the frame of (6),
$a^2-u^2$ cannot vanish. Thus the dominant coordinate and
its sign are fixed on a connected principal part. Only one
directed $e$ on the mirror side can occur, since contact
requires the other coordinate to vanish. This works also
with the two opposite pairs interchanged.

In a fan any connected principal part with two mirror
attachments at which the corresponding mirror germs are
present likewise gives the same directed $e$ at both.
Here it suffices for each germ and each traversed line
interval to have genuine passages except at countably
many divisions. We give the argument.
Write $A=(2\alpha,0)$ and $P=(0,2\beta)$ in the fan
coordinates, so the other two positions are
$(\alpha+\beta,\alpha+\beta)$ and
$(\alpha-\beta,\beta-\alpha)$ up to order.
Two attachments at adjacent zero slots give germs on
all four lines by the two mirror germs and the two
motions of the zero slots on their assigned lines.
This is excluded by the three-ray test in Chapter X §1
of the main notes, choosing its scale off the countable
exceptions. At opposite zero slots change labels and
reflect so $\alpha>0$ at one and $\beta>0$ at the other.
The positive horizontal and vertical rays occur, and
$\alpha-\beta$ changes sign. One of the two corresponding
rays of slope $-1$ gives the same forbidden test.
At the same zero slot a reversal of directed $e$ requires
a half-turn, which gives all the other zero slots on the
way and all four lines. These comparisons apply also
along finitely many connected principal parts meeting
successively in plane tuples. In particular all moving
mirrors in a single fixed-gate component have the same
directed $e$, since any two of them are compared directly
or through their attachments to the tangent part.

### 6. Combining a finite list of gates

Here we cannot assume that two gate conditions have only
finitely many common tuples. A compact totally disconnected
set of such tuples can intervene.

Use the following further residual choices, all on products
of the indicated arcs. In each occurrence of a gate the slot
is specified. No three different gates occur together.
Indeed, from three slots there is a middle vertex with
equal distances to two others. Fix it and one other first.
The remaining arc has no open portion on the prescribed
circle, by exclusion of centers of circular subarcs at
the middle vertex. Exclude also two gates reflected in
any listed line and all gates at origins of listed assignments.
For the latter there are only countably many relevant origins.
Two nonparallel lines of a fan determine its center, and
otherwise a nonlinear conic does. For two different gates
on the same line or on parallel lines require distinct
longitudinal coordinates. For gates on perpendicular
opposite lines exclude equality of absolute distances
from their intersection.

At two given gates the compact set of possible plane tuples
is totally disconnected. For adjacent labels $A,B$ fix $B$
and exclude all radii $|A-B|$ at which the circle about $B$
contains a nontrivial interval of $K$. More precisely for
a rational angular interval the condition that $K$ contain
the corresponding arc is closed and nowhere dense on
the product of gate intervals. On any open rectangle
fix a $B$ about which the distance from the $A$ arc is
nonconstant. An interval of radii would contradict empty
interior. Thus $P$ belongs to a closed subset of a circle
containing no interval, and determines $C$. For opposite
labels $A,P$ use the perpendicular bisector. For a fixed
$P$ no open interval of $A$ gives bisectors all containing
a fixed rational interval of line parameters in $K$.
For general Lipschitz gate arcs the argument in §3 still
works by differentiability somewhere with a nonzero
velocity of $A$. Both the direction derivative and
normal displacement derivative cannot vanish since
reflecting $P$ in the moving line gives $A$. Thus the
two-variable map has invertible derivative at some interior
pair, giving interior by local degree. We have excluded
only countably many closed nowhere dense conditions.

A common tuple of principal pieces from two different
gates determines the same principal assignment at each.
Indeed every gate on a listed support belongs to no other
one. Two parallel gate lines in a principal assignment give
the parallel type, with heights fixed by the positions.
A nonlinear gate support fixes its frame and the other
level is read from the tuple. Two nonparallel gate lines
determine the origin and the frame, by perpendicularity
at opposite slots or the fan angle at adjacent ones.
At a zero pair with one slot at the origin only the
other line of that pair is available for the zero slot.

A common tuple using two gates in a moving mirror has at
least one of its gates on the mirror axis, since the two
off-axis slots are reflected in a listed line. Call such
a gate occurrence tangent when its opposite is on the
same gate line. The directed $e$ there has just finitely
many possibilities from the finite gate list. Conversely
a principal tuple using two gates cannot have a tangent
gate. Indeed if both gates are opposite on one line this
is excluded by the assignments. If the other gate is
adjacent, tangency at $A$ requires a zero pair with $P$
at a listed origin $o$. Thus the projection of the adjacent
gate onto the line of $A$ is $(A+o)/2$, excluded by choosing
the former first. This uses countably many nowhere dense
conditions. These statements hold at the attachments as
well as in the interiors of the pieces.

#### 6a. A finite incidence lemma

We give the topological step separately. Let $H$ be compact connected
Hausdorff with a finite closed cover $H_i$. Let $Z$ be the union of
the double intersections, and $Z'$ its image under a continuous
projection, here to plane tuples. Suppose $Z'\ne\varnothing$ is
compact totally disconnected. Call its points nodes. Join nodes
occurring in a common component of some $H_i$. These edges, including
loops, form a closed relation. This follows by projecting the closed
component relations of the compact $H_i$.

Add a finite set of isolated vertices, called symbols, each joined to
a nonempty closed set of nodes. Suppose there is a continuous label
on $Z'$ into a totally disconnected space. Every edge between
distinct nodes either factors through a symbol, or has both ends
among at most $N$ distinguished nodes of **one** label. Here $N$ is
uniform, and the distinguished nodes for a given label must work for
all such edges of that label.

**Incidence lemma.** All nodes and symbols are connected by finite
chains.

Indeed replace every eligible edge by a passage through a symbol and
erase loops. Each run between symbols, or before the first or after
the last, uses at most $N+1$ nodes. Thus chain equivalence is closed
by compactness and the uniform bound. Its quotient is compact
Hausdorff. A clopen separation of the quotient would color the nodes
in two colors, constant on each component incidence. On every $H_i$
extend this coloring of $H_i\cap Z$ constantly on components. This is
possible since the disjoint compact color sets in the space of
components are clopen separable. We would disconnect $H$ by pasting
these colorings.

Away from the finitely many symbol classes every compact subset of
the quotient is totally disconnected. Indeed the label descends on
this subset, and each fiber is a compact subset of one label fiber
with at most finitely many identifications. Such a space stays
totally disconnected by clopen separation. A nontrivial connected
quotient would contain a nontrivial subcontinuum off those finitely
many classes by boundary bumping. This proves the lemma.

#### 6b. The labels and symbols

Use the closed subsets $H_i$ of $H$ defined by one specified gate in
one slot. If a single $H_i$ suffices, the claim follows directly from
§5. Otherwise every component of each $H_i$ meets $Z$, since one
missing $Z$ would have a clopen neighborhood in $H_i$ missing $Z$,
clopen also in $H$. The node set $Z'$ is totally disconnected by the
two-gate calculation above. There is a unique pair of gate
occurrences at each node, since triples are absent.

The label records a possible principal assignment, allowing finitely
many line allocations at zero levels. On each of the finitely many
disjoint compact gate-pair pieces use the following continuous data
even when the tuple itself does not obey such an assignment. If the
supports admit no assignment use a dummy label.

* Parallel supports are labeled by their direction and
  the four heights of the tuple in a common fixed normal
  coordinate. At opposite gates the variable heights are
  affine functions on a compact totally disconnected
  subset of their bisector. At adjacent gates the heights
  are determined by one height on a compact subset of
  the circle of $P$ about $B$ containing no interval.
  Projection in height is piecewise monotone, with
  totally disconnected image.
* For conic supports use the frame and the two levels,
  identifying equivalent frame conventions. There are only
  finitely many frames to consider, each taken in a fixed
  convention for the ordered opposite pairs. At adjacent
  gates both levels are fixed. At opposite gates the
  other level can be read by evaluating its quadratic
  at the first of the remaining positions. If necessary
  use the actual value even where the two evaluations
  disagree. The range is totally disconnected by
  piecewise monotonicity on the bisector.

The full label range is totally disconnected by the finite closed
union property. Distinguish the nodes actually on a principal
assignment with that label. Their number is uniformly bounded. For
given adjacent gates $A,B$, the circle about $B$ meets the assigned
support of $P$ in at most four points. For opposite gates $A,P$, the
bisector meets at least one of the two assigned supports in at most
two points, since in the straight cases the two supports differ.

The symbols are **lines**, with the pair they carry and directed $e$
recorded. Use the gate line at each tangent node, joining the node to
that symbol. If both pairs are tangent use both symbols. Also use the
gate line of any one-gate component on which the opposite slot moves
along the line on the tangent part. In that case join every node of
the component to this symbol.

There is one more incidence. If a one-gate component contains a
tangent node on a mirror interval with only the other length varying,
join every node of the component to the axis of that interval. This
axis already occurs at the tangent node. Indeed the second gate has
to be on it. Two gates off it would have been reflected in a listed
line. Take closures of the incidences for each symbol.

Here is the verification of the edge hypothesis. In a component with
moving tangent part as above, all edges factor through its symbol. If
the opposite slot is fixed throughout, the only motion is the length
interval just treated. Otherwise §5 leaves one principal assignment
with possible intervals changing the other length. All such intervals
use the same axis by §5 and alignment. A node on one of them gives
the last incidence, and all remaining edges have both ends on the
principal assignment. An isolated tangent tuple on the principal part
cannot be a two-gate node. This verifies all possibilities, so the
incidence lemma applies.

#### 6c. Which lines can change

At a tangent node every incident symbol describes an actual tangent
gate occurrence there. At a nontangent node joined to a symbol, there
is a connected principal part in the plane projection from the node
to an attachment on that line, with a mirror germ of the slot at the
origin. For the incidences before closure this follows from §5. In
particular a nontangent node cannot be on the moving mirror itself.

We check the assertion under closure. Tangency on a fixed gate line
is closed. For a limit of principal connections, pass to fixed gate
identities, frame, allocation and type of attachment. These choices
are finite by the two gate supports at the node. The origin is fixed,
so the mirror germ of the specified slot is still present in its
projection in $H$. With fixed levels take a connected limit. A limit
node on this assignment cannot be tangent.

The only varying level to consider is at perpendicular opposite gate
lines. With the dominant axis first, hold the gate at $(2a,0)$ and
move its opposite $(0,2u)$ to the origin. For a nonzero remaining
level the coordinate held fixed must be dominant, since at attachment
$u=0$ and $a^2-u^2$ cannot vanish. On the interval between the node
value of $u$ and zero, $a^2-u^2$ has a fixed positive lower bound by
the gate choice. The principal part contains this whole interval of
solutions by connectedness and (6). Hence as the level tends to zero
it gives a square interval up to attachment, and otherwise a mixed
interval. Orientation fixes the attribution of the remaining slots.
The limiting square interval has genuine subintervals on all its
moving lines by C Theorem 5, so its lines are listed too. The
two-gate rule still applies.

Replace every edge eligible for passage through a symbol by that
passage. Any remaining run through different nodes is on one
principal assignment, since the two gates at each common node
determine the assignment uniquely. A run between symbols through
nontangent nodes therefore connects the two attachments on this
assignment, including the end connections just proved.

By §5 the directed $e$ agrees at the attachments. So does the axis.
In a mixed assignment the direction picks which of the perpendicular
lines carries the zero pair. In a fan the two pairs of lines differ
in direction by $45^\circ$ modulo $90^\circ$, so the direction also
picks the pair. Thus different symbols can be joined only through a
tangent node carrying both symbols. They have the same $e$ there.

If symbols occur, this proves the graph assertion and accounts for
all the principal parts. Indeed a part without its own symbol
incidence meets a node. Follow a chain from this node up to its first
symbol. The run and last connection put that part on the assignment
of the attachment. Any intervals changing just one length on the part
use the very same axis, again by §5. A component with constant plane
tuple adds only its node. If there are no symbols, all nodes are on
one assignment whenever there is any motion. Intervals changing just
one length must be attached to it and the same comparison gives
alternative 2 if there are such intervals. At direction $e$ on any
aligned assignment the line perpendicular to its axis contributes the
origin, as asserted.

There is a useful local consequence. **In a network, every compact
connected part missing direction $e$ with nonconstant plane tuple
lies on a single attached assignment.** Apply the claim anew to the
part. Any moving mirror in one of its one-gate components would
already be on the moving mirrors of the larger component, and every
tangent node has direction $e$. For precision, in §5 the only moves
at fixed gate and fixed opposite slot are length intervals, including
those inside the tangent part. A principal support cannot carry such
a move since the other two assigned supports cannot both contain the
same line. A nontrivial tangent motion with moving opposite slot also
cannot lie on a principal assignment. Thus there is just one
assignment on the part.

It is one of the aligned assignments of the larger family. Indeed
some one-gate component of the part moves. The plane image of the
part cannot be covered by the totally disconnected set of possible
two-gate tuples, so take the component out to a small plane-tuple
sphere about a member with only one possible gate. It lies in a
principal part of the larger one-gate component off $e$, since away
from tangency the transverse part in §5 has one assignment, with any
length intervals at $e$. All three nongate slots move, fixing their
individual supports. Three such supports and the tuple determine the
fourth, by midpoint in the parallel case and the assigned levels and
lines otherwise.

Consequently if the diameter in directions is $d>0$ there is a
subcontinuum on one principal assignment with direction diameter at
least $d/4$. In a network take a point at distance at least $d/2$
from $e$ and its component where the distance is at least $d/4$. It
reaches that level by boundary bumping.
