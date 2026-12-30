# Uniform weak rhombic Big Peg for polar petals

[Weak rhombic Big Peg](../README.md) · Geometric families · Research draft

**Theorem.** There is an absolute $c>0$ with the following
property. Suppose a Jordan curve $\Gamma$ encloses the open
disk of radius $\rho>0$ about $O$ and touches its circle.
On each component of $\Gamma$ at distance strictly greater
than $\rho$ from $O$, assume that distance from $O$ is
nondecreasing and then nonincreasing in order along the
open arc. Then
$$
                       M(\Gamma)\ge c\rho^2 ,
$$
where $M$ is the supremum of areas of rhombi on $\Gamma$,
with no ordering restriction.

The disk need not be maximal. A single constant works for
infinitely many excursions, arbitrary winding, vanishing
angular gaps and unbounded diameter relative to $\rho$.
This is a research proof draft. The argument gives no
numerical value for $c$.

### Reduction and guide

Normalize $O=0,\rho=1$. Prove the assertion first for
strict finite lists, with no bound on their lengths along
a sequence. In positive order the boundary runs out on
$F_i(t)=te^{if_i(t)}$ and back on $G_i(t)=te^{ig_i(t)}$
over $1\le t\le T_i$, $T_i>1$, with continuous lifts and
$f_i(T_i)=g_i(T_i)$. At common levels including the starts
one has
$$
             f_1<g_1<f_2<g_2<\dots<f_N<g_N<f_1+2\pi
$$
with equality allowed at a tip within its pair and
terminated pairs deleted. The remaining pieces are
precisely the intervening unit-circle gaps. [Part G](#g)
recovers the stated generality by approximation.

Suppose $M\to0$. Use the conventions and lemmas of
[polar comparisons](polar-tools.md), cited as
T1–T8. Take simultaneous local limits for the whole
boundary $K$, families of compact genuine passage limits
(**traces**) and individual petals as in T1. Label each
complementary component of $K$ interior or exterior by
subsequences, writing $\Omega_\infty$ for the union of
the interior components. Compact paths off $K$ eventually
have constant label and there are only countably many
components. All further stages can require arbitrarily
small absolute errors at each fixed scale. A limiting petal
is **unpinched** if its two walls have no physical meeting
at finite radius, including one.

* [A](#a1) and [B](#b1) rule out unpinched petals.
  A single such petal forces two opposite asymptotic rays.
  We keep every intervening short excursion in the degree
  comparisons, even when only compact separation in physical
  units is available. The resulting switch in the two
  input rows is realized by one actual petal. First visits
  to moving circles then force a contradiction.
* In the remaining case [C](#c1) supplies finitely many
  high cut positions and proves hereditary local connectedness
  away from the unit circle. The full boundary limit can
  still be unbounded and can fail to be locally connected
  at the base.
* [D](#d1) works on the clipped boundary, keeping the
  order of the actual passages. It gives the initial degree
  and the structure of the scalar zero sets that could
  transfer it to an artificial contact. [E](#e1) controls
  long straight motions. [F](#f1) separates the relevant
  connected parts and transfers the degree to genuine
  contacts.

We use [L, limits](../compact/limits.md),
[EP, exceptional positions](../compact/exceptional-positions.md),
[C, compact limits](../compact/compact.md),
[FG, finite networks](../compact/networks.md) and
[B, branching](../compact/branching.md). Bare FG references
are to its Part III. Letter-number citations such as B2
are local. Equations are numbered locally within
these sections.

<a id="a1"></a>

## A1. Line barriers in radial limits

A **scaled limit** is a local limit after division by
$d\to\infty$. Its base shrinks to zero. Every point
belongs to an inward limiting individual wall ending at
the origin, obtained by following the actual wall down to
its start. It is a dendrite on compact portions by T1,
also at zero by the radius bound. In the original limit
$K$ an analogous wall reaches the unit circle, for every
starting position at radius strictly above one.

We record a common argument for these two settings. In
the original setting only, assume for now a finite $L$
such that no horizontal traversal from the unit circle
at height $0<|h|\le1$ reaches abscissa $L$ in any rotated
or reflected coordinates. We will supply this hypothesis
in C1. A traversal of all strictly inner subintervals
suffices by closure. In the scaled setting take $L=1$,
since the base is a single point.

**Parallel finiteness.** On compact sets only finitely
many distinct horizontal lines support traces of a given
positive minimum length. Otherwise use the local assertion
and extension in EP I §1. These use only bounded tests
and absence of interior by L Part 6. From infinitely
many heights over one interval the extension gives
infinitely many over one of length at least $1.1$ times
as large, so by finitely many steps obtain a common
interval of length $3L$ on the positive abscissa side
after reflection. Take heights converging from one side.

Follow an individual inward wall from near the right
end at each of these heights. The local assertion
of EP I §1 keeps the wall horizontal in the concentric
interval of $1.3$ times the length. Use first exits
from the corresponding vertical strip on actual
passages and take limits. Motion along the line can
only decrease the abscissa and cannot pass zero by
radial monotonicity. Hence either the unit circle is
reached, impossible at every nonzero height by the
choice of $L$ (and impossible at those heights in
the scaled setting), or the common interval extends
inward by a fixed fraction of its length. Use the
same inward passages and translate the original
test interval to the left by a tenth of its length
at a time. After finitely many applications its
enlargement contains zero abscissa in its interior,
forcing the impossible arrival at the base.

**Inward extension of approaches.** Say a line interval
is *approached* if there are traces traversing it strictly
on one side and converging to the line there. The missing
levels and flat rectangles of EP I §§2–5 apply locally over
its concentric open triple. They need just the preceding
parallel finiteness. In using a narrow vertical strip
in the unbounded limit one can also stop at a fixed small
height departure. A limiting passage containing the axis
position and such a departure on the opposite side is
excluded by EP I §2 and its asymmetric form in §4.
On the approaching side use the missing heights of §3.
In particular a path starting on the line stays on it
while its projection remains in the open triple, by
the flat rectangles. This applies on each individual
wall by local connectedness.

Take a closed approached interval $[u,v]$ at height $h$
on the positive branch, $u>0$. Put
$d=(v-u)/4$, $w=u-d$, $z=v-d/2$. Start at approaching
positions over $z$ and follow individual walls inward
to abscissa $w$ or the base. In the limit they stay
horizontal by flatness. Indeed one may stop also at
$v$ or a small fixed height displacement. Neither can
occur in the limit, by radial monotonicity and flatness.
As long as $w>0$ is strictly before the base is reached
in this motion, the individual approaches stay strictly
on the approaching side to $w$. Touching the line would
force the reverse subpassage onto it. Thus $[w,z]$ is
approached, an increase of length by $9/8$. Repeat
to reach the projection of the base. One can use any
$z'<v$ close enough to $v$ to retain the previous
range on all strict inner subintervals, and shorten
the last step arbitrarily. If the line misses the base
altogether this forces passage through zero abscissa,
impossible. In the scaled setting even on a line through
the origin the final step with $w<0$ forces actual
limiting individual walls to reach the origin within
the triple, contrary to flatness. Thus **no interval
is approached in a scaled limit**. In the original
setting every approach extends back to a unit position
on its line. At tangency the approach must be toward
the disk in height, since from the other side the
final step extending past zero cannot reach a unit
start without crossing the line.

**Isolation.** On a full ray in a scaled limit at
most 77 positive radii lack a neighborhood of agreement
with the ray. Use C Appendix S §7 in its local form
on any compact subinterval, then exhaust. Indeed at a
flat position, off-axis points approaching would give
an approached interval. Start at approaching actual
points and follow to a vertical side between pairs of
missing heights on the same side, passing to limits.
No boundedness of the full scaled limit is used.

<a id="a2"></a>

## A2. Positive openings force an opposite strip

Call an unpinched member used for T7 a **marker**. In
its frame T8 gives an interval $[l,u]$ of width $q=u-l$.
The open half-strip $[0,\infty)\times(l,u)$ belongs to
$\Omega_\infty$. Indeed a horizontal line at any such
height is inside the petal far to the right and stays
between the two walls down to the disk, by their global
ordinate bounds in T8. Check this on arbitrarily close
actual markers on each compact segment. At the unit
circle the direction is strictly inside their base arc,
also giving a neighborhood in the domain.

Two useful consequences hold for any frame.

* Outside a large disk every disk of fixed positive radius
  in $\Omega_\infty$ is accounted for by one of **finitely
  many** markers, with center at distance $o(1)$ from its
  half-strip as the norm grows. Shrink the disk first.
  Each actual disk is in a single petal by connectedness
  above radius one. The limiting petal offers a physical
  opening bounded below at a regular level near the center,
  thus before first meeting by T4. T8 excludes infinitely
  many distinct choices at arbitrarily large radii, and
  every finite first meeting on the remaining list is
  eventually passed. Use T8 again.
* For $-1<a<1$, if the horizontal half-line at height
  $a$ in either direction from the vertical axis misses
  $K$, it belongs to $\Omega_\infty$. Its portion outside
  the disk lies in a single limiting petal, by realizing
  successively longer compact intervals inside the actual
  domains. Neighborhoods of each fixed point off the disk
  give positive openings at arbitrarily high regular
  levels. Thus this is a marker pointing in that direction,
  with $a$ in its closed interval.

For a right marker $D$ give a left input on the true
boundary the **state** consisting of the two bits
$E_{F_D,G_D}(A,P)$, with right inputs $P$ on $F_D,G_D$
in that order, sufficiently far out relative to the
tested disk. T7 gives $00,01,11$ as the only possibilities.
They are constant on genuine passages in the disk and
compatible on growing disks. Indeed we can increase the
right label continuously over the required finite ranges
by the physical lines of T8 and compact separation of the
marker, taking indices sufficiently late at each stage.
The two marker walls have states $00,11$ by T7 (3) and
monotonicity. For a bounded limiting input the three
states respectively imply
$$
                   y\le l,\qquad l\le y\le u,\qquad y\ge u
                                                        \tag{1}
$$
by the two middle and two right heights in T8.

Suppose some right marker $D$ has $q>0$. Write $P_+,P_-$
for the unions of the open intervals of the right and left
markers, using the same physical ordinate. Intervals in
each list are disjoint by order. We prove
$$
       a\in P_+\setminus P_-,\quad a>l
                \quad\Longrightarrow\quad a+q\in P_+
                              \quad\text{for a.e. }a .       \tag{2}
$$
This suffices. If the lists do not overlap, choose
$a\in(l,u)$ avoiding the null exceptional set and all
its integer translates by $q$. Induction gives
$a+nq\in P_+$ for every positive integer $n$, contradicting
$P_+\subset[-1,1]$. Overlap supplies a full infinite open
strip in $\Omega_\infty$ by the half-strip assertion.

### A held contact

Take a slowly diverging scale $T$ and work in its units.
The scaled limit contains the full positive ray. By A1,
multiplying the scale by a sufficiently large fixed factor
first, arrange local agreement with that ray from $1/100$
on. Take all petals present at $1/10$ in the isolated
positive group, using a small angular window separated
by a larger one. If one wall belongs so does the other,
by T3, closure from regular levels or a common tip, and
connectedness of the fibers. Each follows the ray wherever
present on compact bands above $1/20$, including terminal
positions. Other petals reaching $1/10$ stay off it
on higher compact bands. These assertions are uniform
by extracting any offending wall sequence.

The positive group is one ordered block among the petals
present at $1/10$ and includes $D$. Let $V$ be the
complementary genuine passage from the top extreme to
the bottom through the other angular sector, using end
radii between $1/20$ and $1/10$. It may run arbitrarily
far out. Hold $B$ at radius one on $F_D$, move $A$
through $V$, and use $P$ on the excursion of $D$ between
its two positions at $1+\kappa$, with $\kappa>0$ small.
Let $C$ run on the positive boundary passage from $P$
to $A$ through $G_D$ and the upper end of the block.
Count in $P,C$ by the two bisectors and sign of T7 (1),
also requiring $(C-B)\cdot Jn>0$.

The degree is constant. Indeed $A$ stays a fixed scaled
distance from $B$, so $|P-B|=|A-B|$ excludes the $P$
ends for small enough $\kappa$. No $C$ end is on the
bisector. The inputs stay separated on compact bands
by the group choice and at larger radii by T5, applied
to an alleged offending pair. A short $BC$ would require
$C$ near radius one on $G_D$ or a wall above it, physically
separated from $F_D$ by the positive opening. This excludes
order and sign ties.

The degree is zero. Use $A$ on the bottom extreme wall
at a level between $1/20$ and $1/10$, allowing that extra
end interval in $V$. It gives $00$ by order. Then $P$
is near $2-x_A$ on either marker wall. The two signs put
$C$ on the open bisector segment from $B$ to $Z=A+P-B$,
hence near radius one on or above $G_D$ in the radial
chart. For each $P$ choice use the centered comparison
of T7 with middle contact $B$ fixed. Adjoin the $A$
label, change to the common distance from $B$, and
approach a slightly larger distance at the first
outward visits of both inputs. At the resulting single
pair $Z$ lies strictly below $G_D$ by the zero bit
for that choice. If the segment is upward its intersection
parity with the prescribed $C$ passage is zero, since the
same ends can be joined below $G_D$ within the chart,
away from the $C$ ends. This persists up to those first
visits and proves zero.

### The translation

For $a\in P_+$ every bounded genuine input approaching
a point $A\in K$ of ordinate $a$ belongs to $V$ for late
indices. Indeed the marker containing $a$ gives it state
$01$ by (1). Every active positive wall has state $00$
or $11$ for that marker by order, using a right label
much farther out, and the same state along its lower
portion. Intervening petals within the block are shorter
than $1/10$, giving genuine connectors for this test.
All markers in question use the very same block by T8,
with simultaneous approximations on increasing finite
lists.

Return to physical units. Choose $B$ on $F_D$ at radius
$T+x$ for any fixed $x$. The preceding comparison works
unchanged. For the bounded input the distance equality
puts $P$ near scaled abscissa two, and uniformly in
physical units
$$
        Z=A+P-B=
        \begin{cases}
          (T+x,a)+o(1) & (P\in F_D),\\
          (T+x,a+q)+o(1) & (P\in G_D).
        \end{cases}
$$
Indeed $x_B=T+x+o(1)$ and $x_P-x_B=T+x-x_A+o(1)$
by bounded ordinates. For $a>l$ both segments run up
the bisector. Their $C$ intersection parity is one
for $Z$ exterior and zero for $Z$ interior. In this
chart above the lower marker wall the $C$ passage
includes every boundary position other than $F_D$.
Start just inside the petal above $F_D$, deforming
within the region below $G_D$ if necessary. There
are no $C$ positions there and the segment ends off
the boundary by the genuine comparison and the fixed
height margin from $F_D$. Thus use the ordinary change
of interior label.

The first target is strictly interior with clearance
since $a\in P_+$. Each $P$ wall has odd unrestricted
distance crossing parity. The zero total therefore
forces an interior $Z$ at some second target too.
Take the local limit $K'$ of $K-(T,0)$, also realized
by the actual boundaries. This can be done with the
same labels off $K'$ by approximating the boundaries
and closed domains on disks of radius $10T$ before
diagonalizing. If $a+q$ is outside the closed intervals
of all right markers, the entire horizontal at this
height belongs to $K'$. Otherwise some translated
target has positive clearance and is interior, giving
fixed disks in $\Omega_\infty$ arbitrarily far out.
The finite-list assertion above would put the height
in the closed interval of a right marker. By L Part 6
only a null set of heights gives full lines in $K'$.
Marker endpoints are countable. Finally, if there is
no such $A\in K$, the negative half-line puts $a$
in $P_-$ or at one of the countably many endpoints.
This proves (2).

<a id="a3"></a>

## A3. When all asymptotic widths vanish

This includes the possibility of no unpinched petal.
In any frame for all but countably many $-1<y<1$
there is a point of $K$ on the corresponding horizontal
on **each** side of the disk. Indeed use the half-line
assertion of A2 and the countability of markers.
If there are none this holds at every such height.

### The horizontal test

Suppose $B=(x',y)\in K$ and a compact genuine passage
limit strictly crosses height $y$ at abscissas $X$
in a given compact range. Use independent genuine
traversals of a horizontal at height $h\ne y$ for
$P,C$. As in EP I §3 impose
$$
 \begin{aligned}
  y_A+y_P &= y_B+y_C,\\
  x_P &= x_B\pm
       \sqrt{(x_A-x_B)^2+(y_A-y_B)^2-(y_A-y_C)^2},\\
  x_C &= x_A+x_P-x_B .
 \end{aligned}                                             \tag{3}
$$
When the radical at the crossing is strictly positive
and the two targets lie with slack in the traversed
intervals, substitute the second target into the third
equation and trim the crossing in height. The three
strict face tests give a genuine rhombus with both
diagonals bounded below by the ordinate gap up to
vanishing errors. Thus such crossings are impossible.

In particular, put $x_v=\sqrt{1-v^2}$. A whole genuine
horizontal half-line from $(x_h,h)$ is impossible for
$0<|h|\le1$, allowing separate traversals of all compact
inner intervals. Reflect to make $h>0$ and take
nonexceptional $y<h$ sufficiently close to $h$. A passage
in $x>0$ cannot strictly cross that $y$, since
$X\ge x_y$, $x'\le-x_y$ and the first positive-branch
target in (3) is at least
$$
             x_y-(h-y)^2/(2x_y)>x_h
$$
by $x_y-x_h=(h-y)(h+y)/(x_y+x_h)$. The other target
is still farther out. But a point $(X,y)\in K$ exists
on the positive side. From approaching actual points
take first exit from a small closed height window in
this open band, with sides $0,R$ for any $R>X$.
The disk guarantees an exit and excludes the left one.
Every limiting passage stays horizontal by the
strict-crossing test on the dense nonexceptional heights.
Thus $[X,\infty)\times\{y\}\subset K$. On a set of
heights of positive measure $X$ may be taken bounded
by a fixed integer, by countably many compact projections.
This contradicts zero area by L Part 6.

We will need the uniform finite variant. If $\Omega_\infty$
is bounded by radius $B>2$, opposite positions exist at
all disk heights with $|x'|,X\le B$. A traversal from
$(x_h,h)$ up to $L=10(B+2)$ for $0<|h|\le1$ suffices
for the same contradiction. Use exits with $R=B+1$,
since both targets then stay below $2(B+1)+B$.
For $h=0$ the whole half-line still excludes any strict
crossing in $x\ge2$ of a nonexceptional $0<|y|<1/10$
by (3). In particular a marker cannot have this whole
half-line as one wall. Its other wall would approach
the same half-line by zero width yet could not change
ordinate on its entire sufficiently high connected part.

### A bound on first contacts

There are only finitely many unpinched members and
all finite first contacts are bounded by some $B$.
Otherwise use distinct open members and regular levels
$R_j\to\infty$ before first meeting. Use the last
frames in T8, passing to a limiting frame, with $h$
the common limiting ordinate of the two unit starts.
On the last scaled bands the physical ordinates tend
in measure to a common affine function $z(t)$ on
compact inner intervals. The initial two inequalities
before (2) of T8 give $2z(t/2)-z(t)=h$, since bounded
shifts of order $O(1/R_j)$ preserve convergence in
measure to a continuous function. Using any other
convergent bounded inputs in those inequalities gives
the limit bounds $y\le h$ on the lower walls and
$y\ge h$ on the upper walls at every finite radius.

Order this sequence monotonically after extraction in
consistent lifts with the base intervals accumulating
at one position. The two final limiting angular intervals
over **every** fixed radius agree. Indeed for increasing
order bound the extrema of the lower wall between those
of the preceding and current upper wall. Both maximum
and minimum satisfy the corresponding inequalities on
any compact radial band with endpoints regular throughout,
by simultaneous actual order. First pass to limits along
the sequence and then shrink the band to the given
radius. At an end keep the unit start included.
For decreasing order reverse the comparison.

The common interval lies at height $h$ by the two
bounds and so is a singleton. The branch is positive
for large fixed radii by the uniform frame estimates
in T8, hence for all $r>1$ by connectedness. Thus we
have the whole horizontal half-line from $(x_h,h)$
with all inner traversals by diagonal selection. The
horizontal test forces $h=0$. At a regular radius near
four take a sufficiently late member of the distinct
list. Its two positions have distinct small heights
on the positive branch. Each must stay at its height
all the way out to first meeting, since it cannot
cross any of the dense excluded levels while $x\ge2$,
and cannot return to $x=2$ horizontally by radius
order. This rules out a finite meeting, and also
an infinite range by zero limiting width. The bound
is proved. In the absence of markers $\Omega_\infty$
is bounded by the same $B$, since an interior disk
farther out would give a regular opening after first
meeting as in A2.

### The opposite marker at width zero

Suppose a marker $D$ points right, with common limiting
height $h$. Form states on growing disks as in A2
and take limits of the three labeled sets. They cover
$K$ and satisfy
$$
 K_{00}\subset\{y\le h\},\quad K_{01}\subset\{y=h\},
 \quad K_{11}\subset\{y\ge h\},\qquad
                           K_{00}\cap K_{11}=\varnothing .
                                                               \tag{4}
$$
The last exclusion is the approaching-input test of
T7, at the same fixed large right labels for any two
approaching left positions. Each actual wall has one
state on the part in a given disk, and starts joined
by a unit arc have equal states. Thus a petal changing
state between its starts along a sequence has tip
escaping to infinity.

If such a changing petal has a wall of state $01$,
that wall limits to a whole horizontal half-line at
height $h$ by radial order. It points left. Indeed
at high positive levels a true wall must be on or
outside the marker pair in their common chart and
thus gives $00$ or $11$ by input monotonicity in T7,
using the right label farther out. The horizontal
test shows that $h=0$ and this changing petal must
be pinched.

Follow the cyclic starts from the upper start of $D$
to the lower. Either there is a direct $11$ to $00$
transition or there are transitions $11$ to $01$ and
$01$ to $00$. Choose them on the actual lists and pass
to limits. In the second case both limiting petals
are pinched and the two $01$ walls are the same
negative horizontal half-line. At a fixed high common
regular level the two other walls must therefore agree
by T4, contrary to (4). In the direct case (4) makes
the petal unpinched. Its direction must be horizontal
and the limiting height $h$ by (4) and zero width.
It points left since in the positive chart the order
lower then upper is incompatible with $11$ then $00$.
This gives opposite markers also in the zero-width case.

<a id="b1"></a>

## B1. A limit with isolated rays

Assume there is a marker. By A2–A3 choose a horizontal
frame with two opposite markers. In physical units we have
either a common open strip $h_0<y<h_1$ in
$\Omega_\infty$, or the zero-width case with $h_0=h_1=h$
and the compact separation (4) of A3.

Take the space of all local limits of $K/T$ as
$T\to\infty$, a compact metric space invariant in both
directions by dilation by two. Each is also a scaled
limit of the genuine curves, by taking arbitrarily late
indices at each fixed $T$ as before. Both horizontal
rays are present throughout. Choose a nonempty minimal
compact invariant subset by nested intersection of chains.
For each vertical direction the presence of the full ray
is closed and invariant. Thus it is either always present
or always absent. In the latter case no member contains
an initial interval or a whole tail of that ray, since
rescaling in the appropriate direction and taking limits
would give the full ray.

Take an invariant probability on the minimal set by
weak limits of empirical orbit averages. For any present
axial ray the probability of a failure of local agreement
at some radius in $[1,2)$ is zero. The disjoint dyadic
translates have equal probabilities and at most 77
can occur in any one limit by A1. This event is Borel
by exhausting the interval by compact ones and testing
for off-axis points arbitrarily close to them.
Fix such a limit with every present axial ray locally
isolated at all positive radii.

A limiting individual wall touching such a ray follows
it throughout its positive range by connectedness.
Every compact inner ray interval thus has a genuine
traversal, using an inward wall from beyond it.
Other walls stay strictly in the upper or lower open
half-plane and are separated from the horizontal rays
on compact annuli. Both walls of each petal belong to
the same group by T3 and closure from regular levels
or the common tip. On the actual curves the groups on
any fixed finite list of positive levels are in cyclic
order, compatibly under restriction. The horizontal
groups have vanishing angular errors, the others have
positive angular separation from them. Uniformity follows
by extracting any alleged offending sequence of walls.

**A present vertical ray fills its sector alone.**
For instance if the upward ray is present, a point
$(x,y)$ with $|x|>y>0$ gives a rhombus using the side
from $(0,y)$ to $(x,y)$ and its translate by
$(\sqrt{x^2-y^2},-y)$. For $0<|x|<y$ translate the side
from $(x,0)$ to $(x,y)$ by $(-x,\sqrt{y^2-x^2})$.
These tests are transverse in the three line parameters.
The midpoint equations determine the matching level
and difference, then the side length fixes the nonzero
shift simply. A remaining point $|x|=y>0$ would force
an oblique ray interval from zero by following its wall
inward. This gives three traversed rays at $0,45,135$
degrees after rigid motion and reflection. Use a small
common multiple of
$$
 P=(1,1),\qquad C=(-1,1),\qquad
 A=(\sqrt3-1,0),\qquad B=(\sqrt3+1,0).
$$
Fix $P$, determine $C$ and $x_B-x_A$ by midpoint,
and $x_A$ simply by equal sides. This excludes the ray.

### The two passages

At each horizontal end choose the extreme walls among
petals reaching a specified high scaled radius, and
cut there. Use the lower extremes at both ends for a
passage $X$ through the lower sector and upper extremes
for $Y$ through the upper sector, orienting both left to
right. Keep all intervening shorter excursions. Whenever
an off-axis part is cut, both new ends will have strictly
signed scaled height in that sector.

We record the separation used on **all bounded genuine
parts** of such passages. At each large fixed $T$ there
is $\rho_T>0$ in physical units, and we can take original
indices sufficiently late that
$$
 \begin{gathered}
   y_X\le h_0+\epsilon,\qquad y_Y\ge h_1-\epsilon,\qquad
   \operatorname{dist}(X,Y)\ge\rho_T,\\
             M=o(\rho_T^2),\qquad T\epsilon=o(\rho_T^2).
 \end{gathered}                                             \tag{1}
$$
With an open strip use the extreme order relative to the
two markers, and continuation on each connected genuine
part off the strip. With zero width use states $00$ and
$11$ of the right marker. On the positive ends this
follows by order on bands slightly below the cuts, using
a much more distant right label. On the negative ends
the opposite marker of A3 has these same lower and upper
states. Apply T7 input monotonicity in physical height
there, keeping the midpoint on the positive side.
Off-axis cuts have the corresponding states by A3 (4)
and the strict scaled height. Now use constancy along
each genuine piece. This also gives the appropriate
bound and state on any individual wall outside the
respective marker at a fixed nonzero label, and on
bounded returns between such consecutive walls on
the same side.

All disks used at a given stage are fixed multiples of
$T$. At that stage compact separation and approximation
on the disks can be imposed before passing to larger
$T$, giving (1). Along nearly vertical lines or circle
branches with bounded tilt, lower positions are strictly
below upper ones in either case. No uniform lower bound
on $\rho_T$ is used.

<a id="b2"></a>

## B2. Excluding off-axis visits when a vertical ray is absent

Cut $X,Y$ at scaled horizontal radii two. In each sector
without its vertical ray choose $R>10$ whose vertical
point is absent. Then on a small closed radial neighborhood
of $R$ in that half-plane all absolute abscissas exceed
some $c>0$. Truncate each off-axis excursion extending
past the neighborhood at one of its levels by a cap of
diameter $o(1)$, uniformly possible by T3 as in T4.
If one vertical ray is present truncate its individual
excursions likewise at levels more than ten times the
preceding bounds. Write $L$ for a fixed upper bound
on all resulting radii.

Take $s>0$ small compared with $1,c$ and the radii
available in each nonempty sector. Use (1) of T7 on
$B\in X,C\in Y$ with horizontal inputs $A,P$ in
$|x|\le2s$ up to vanishing errors and positive gaps
with slack. Allow also one input of norm at most $r$
with the other at horizontal distance comparable to
$s$ from the origin. Choose $r>0$ sufficiently small
after $s,L$. Then all bisectors have abscissas in
the tested region as close as needed to the midpoint
abscissa. Ends and nonvertical caps are excluded.
A sign tie with a vertical cap would require an
impossible opposite height. Genuine ties are excluded
by B1 (1). Thus the degree continues even as the
midpoint abscissa passes zero.

### Moving an input into a sector

Suppose the upper sector is nonempty. Start $A$ on
the top negative horizontal wall among those reaching
$s$, and $P$ on the bottom positive one, both at radius
$.9s$. Move $A$ inward and through the upper side to
a small upper off-axis wall. More precisely stop on
the first such petal reaching $r$, adjusting the stop
within it below $r$. Choose $r$ smaller than some
upper radius offered by the limit. By order at $r$
such a petal occurs before any positive group member
there. Preceding negative petals reach at most $s$,
and their positions are horizontal in scaled limits
by B1. Other preceding petals have radii below $r$.
Thus these motions keep the stated margins.

At a terminal $A$ of strictly positive limiting ordinate
the degree is one. For the evaluation take $r$ small
enough that the middle abscissas are near $.45s$,
where off-axis positions within the bounds are separated
in ordinate from zero by much more than $r$, by isolation.
All horizontal middle visits together have odd crossing
count on each path. Indeed the full end signs are opposite
and each off-axis excursion taken above radius $s/10$
has even count since both its low ends are on the same
side of the bisector. These groups include all visits
by the angular classification at a still smaller radius.
The sign is positive for the two horizontal groups.
A term with just one middle position off-axis has
constant sign at its roots and contributes zero by
even parity. A vertical group misses the bisector
altogether. If both middle positions can be off-axis,
the next argument proves their terms vanish as well.

Reflecting and exchanging the inputs gives zero when
the right input instead moves to a small lower wall
from the same starting pair, since the unrestricted
count at this end is odd. Thus two nonempty sectors
would already contradict continuation.

### Two off-axis excursions

Here both vertical rays are absent. If some term is
odd, select one such lower and upper excursion at each
actual index. Close each at a low regular limiting level
in $(s/20,s/10)$ by a chord. This changes nothing at
the bisectors. The chord shrinks by T3. Their limiting
spaces $H_B,H_C$ are dendrites. Their walls agree at
regular levels and the combined fibers are connected
by one-sided limits, their tip or short cap, so the
argument of T1 applies. Limit also the small upper
$A$ wall. It has points of nonzero abscissa at arbitrarily
small positive radii, since otherwise it supplies the
absent initial vertical interval. Choose the terminal
input and a second position of much smaller positive
radius so the two differ in both coordinates. Keep
the intervening genuine $A$ portion, with uniformly
positive limiting ordinate and radii bounded away from
zero. This choice can be made before selecting the odd
term. The same term continues over that portion and
also as $P$ varies in a small slack interval about
$.9s$. The spaces $H_A,H_P$ are the corresponding
limiting wall portion and horizontal interval.

We give the scalar argument for these two loops. On the
compact set of limiting rhombi in the four spaces
approximate $x_P-.9s$ arbitrarily closely by a scalar
whose zero set has no connected component meeting both
specified $A$ ends. Indeed $A,P$ are separated and
the middle positions are strictly on opposite sides
of the axis near the bisector, so both diagonals are
bounded below. Use C §§7b–c on the four individual
spaces, or their disjoint union. Each has the needed
free subintervals and traversals by shortening within
its finitely many genuine traces as in T4. The four
patches at each positive placement can be taken with
disjoint plane images. Thus the dimension and attachment
calculations of C §7c apply to the ordered assignments
to these four copies, with no cyclic symmetry needed.

In a length class $A,P$ cannot move since $P$ is
horizontal and $A$ strictly above, so this scalar
descends to the quotient. Choose the perturbation
there by the same dense open conditions of C §7c,
avoiding zero on the countably many compact marked
sets of dimension zero and giving zero-dimensional
zero sets on the indicated compact charts of dimension
at most one. On a nonconstant quotient component the
anchors are on one geometry and $A,P$ stay at their
anchor positions. The open support of $P$ must be
horizontal. Thus $A$ is horizontal in a parallel
assignment and vertical in a conic assignment, where
this opposite pair must be on the two different lines
of a zero conic. Neither permits both chosen $A$ ends.
A single class does not permit them either.

Extend the scalar correction continuously to a compact
testing neighborhood with the same bound. Adjoin the
$P$ target $x_P=.9s$ and interpolate it to this scalar
equation. Its faces and the bisector and genuine sign
exclusions have the same margins as before. Move
each closed middle loop into its limiting dendrite
with error tending to zero and contract it there to
the low cut position. For the first motion sample
finely and join nearby approximating points by short
arcs in the locally connected tree. At the end the
bisectors are missed, and the two middle parameters
have no ends.

If the selected term is odd, boundary parity at the
first $A$ end gives odd degree of the two bisectors,
the scalar and sign equality in $B,C,P$ and the
contraction parameter. There are no roots at the two
contraction ends or $P$ ends. Every limiting root
lies in the compact scalar zero set just described.
Separate its two closed parts over the two $A$ ends
by a clopen partition and take neighborhoods with
disjoint closures. For late indices these cover all
roots throughout the $A$ motion, with the two end
families in opposite neighborhoods. Continuation of
the odd degree restricted to the first neighborhood
is impossible. This proves vanishing for an arbitrary
number of excursions.

### One empty sector

By reflection suppose only the upper sector is nonempty.
Now all of $X$ is horizontal in scaled limits. Use both
mixed input orders on $X,Y$ at
$$
               x_A=-.51s,\qquad x_P=-.49s ,
$$
counting all horizontal visits with the extra target
equations. The visits on $Y$ are precisely those on
its part from the negative end down to the first
upper off-axis wall reaching $r$ as before, stopping
at a small upper position of strictly positive limiting
height. This follows by order at $r$. No later petal
can belong to the negative group there, and earlier
petals apart from that group have radius below $r$.
Both input parities are one. Off-axis middle visits
of $Y$ give negative sign and contribute nothing.

Both mixed counts equal one. For $A$ on $Y$ first move
the target of $P$ along $X$ to $s$. Now compare on
the indicated $Y$ subpath with $x_A\ge-.51s$ by boundary
parity. This boundary consists of the original target
visits and the terminal upper position. The gap stays
positive, since the limiting $A$ positions before the
small pieces have abscissas in $[-.51s,0]$. At the upper
position every horizontal middle pair gives positive
sign, the other upper visits negative, with the same
margins near $s/2$ as above. For $A$ on $X$ keep its
target fixed and compare on the $Y$ subpath with
$x_P\ge-.49s$. The gap is at least $.02s-o(1)$.
At its terminal point use the same signs with midpoint
near $-s/4$. These finitely many margins can all be
imposed when choosing $r$.

But the mixed counts are complementary by T7 (2), with
$t=-.50s$, $L=.02s$ on the horizontal parts in a window
of radius $.30s$. Isolation separates these parts from
all off-axis visits, and B1 (1) supplies the required
bounds. This contradiction finishes B2.

<a id="b3"></a>

## B3. Four rays

If both vertical rays occur, B1 gives exactly the coordinate
axes. Cut $X,Y$ with respective horizontal radii $H=10$
and $2H=20$. In each vertical group cut the two extremes
reaching $.05$ there, joining them by one shrinking cap
and omitting everything between them. Retained vertical
excursions have height at most $.05+o(1)$ by order.
Use $X_\pm,Y_\pm$ for the aggregates of all horizontal
visits at the indicated sign of abscissa, $x_\pm$ for
the individual end walls of $X$. These aggregates are
genuine and odd by end signs. They are unchanged if
the vertical cap radii are increased to $1,2$ on
$X,Y$ respectively, giving paths $X',Y'$. Indeed
at a smaller fixed common radius all group classifications
are compatible and cyclically ordered.

### Vertical motion

Fix any downward and upward walls $b,c$ reaching $.6$.
Write $s=.3,t=.4$. With $B,C$ on these walls near
ordinates $-t,t$ use the count $\sigma(A,P)$ on
horizontal portions near abscissas $-s,s$ given by
$$
 \begin{gathered}
 A+P=B+C,\qquad x_P-x_A=2s,\qquad y_C-y_B=2t,\\
                         (P-A)\cdot(C-B)>0 .                 \tag{1}
 \end{gathered}
$$
Unrestricted parity is one by the model linear equations
and odd crossings. A sign tie is excluded by area. One
may replace either gap by one individual radial label
or an aggregate coordinate target on that pair, by
interpolation with the matching sign in the linear model.

We claim $\sigma(Y_-,X_+)=0$. First let $A,P$ range
over all of $X,Y$, and put $B,C$ at radii $t-m,t+m$
for $-.08\le m\le.08$. Use midpoint equality and the
same dot sign. Neither $m$ end occurs since
$|y_A+y_P|\le.05+o(1)$, and the $P$ ends are too far.
Genuine ties are excluded by B1 (1) and the vertical gap.
At either artificial cap the limiting dot sign is strictly
positive. Thus the two $A$ ends give equal contributions.
At the left end move $A$ in on its individual wall to
$s$, with slack for the opposite $P$ aggregate and
$m\to0$, then use the label substitutions. At the
right end interchange the horizontal slots, complementing
the sign. This gives
$$
       \sigma(x_-,Y_+)+\sigma(Y_-,x_+)=1 .
$$
Moreover, as ordinary bits,
$$
          \sigma(x_-,Y_+)\ge\sigma(x_-,x_+)
                                \ge\sigma(Y_-,x_+).
$$
For the first comparison fix $A,B$ on $x_-,b$ and
use the negative sign. At midpoint equality the dot
product is $|C-A|^2-|B-A|^2$. Trim $c$ from slightly
below $t$ in radial label to its first distance
$L$ from $A$ slightly greater than $\sqrt{s^2+t^2}$.
Move $B$ from its initial label to its first such
distance. No negative root can leave at the cut and
the lower end has slack. The negative parity is now
the crossing parity of $Z=B+C-A$ against the $P$
portion as $C$ runs to its cut, since every earlier
distance is smaller. This starts below both portions
and ends off both by area. If the terminal downward
parity on $Y_+$ is one and that on $x_+$ zero, then
a downward segment from $Z$ meets $Y_+$ and an upward
one meets $x_+$ at the same abscissa, impossible by
B1 (1). Thus complementing gives the first comparison.
Reflect left to right and exchange $A,P$ for the second.
Hence $\sigma(Y_-,x_+)=0$.

The other visits on $X_+$ come in shorter positive
excursions with both ends at unit radius in physical
units. For each prescribe $x_P=s$, fix $B$ on $b$ and
move $x_P$ to $1.2H$. The opposite $Y_-$ still has
slack, $C$ stays near height $t$, and both diagonals
stay large. The excursion never reaches the final
target. This proves
$$
                         \sigma(Y_-,X_+)=0 .                 \tag{2}
$$

### Horizontal motion

Put $a=.1$ and take $x_A=m-3a,x_P=m+3a$ on
$Y_-,X_+$ with $-a\le m\le a$. Use $B\in X',C\in Y'$
in T7 (1). At $m=a$ the answer is one. Indeed keep
$x_P=4a$ and compare on the part of $Y$ from its left
end up to the first upper vertical wall reaching a
tiny fixed $r<.05$, stopping there, with $x_A\ge-2a$.
As in B2 this includes exactly the required horizontal
target visits. Throughout this part the bisectors
miss both vertical groups and all ends by taking $r$
sufficiently small. At the upper stop all middle
visits are horizontal in the limit with positive sign.
The same argument at $m=-a$ with $x_A=-4a$ and the
right part of $X$ down to a lower stop, $x_P\le2a$,
gives zero.

Thus the sign ties have odd total parity. Genuine
ones are impossible, and the upper cap would require
an impossible opposite height. Hence $B$ is on the
lower cap near ordinate $-1$, $C$ near ordinate $1$
and $m$ near zero. At ties the bisectors and sign
equality are midpoint equality and perpendicularity
by an invertible change. Eliminate $m$ to keep
$x_P-x_A=6a$. Thus the tie parity is the difference
of the two dot-positive counts on the cap ends,
with midpoint and that gap imposed. Indeed apply
boundary parity as $B$ traverses the cap. With $B$
near $(0,-1)$, midpoint and the gap already force
$A,P$ near $-.3,.3$ and $C$ near $(0,1)$, so no
other ends occur.

Each cap end actually gives zero. There $B$ lies
on a true wall reaching one. Retain on $Y'$ only
upper vertical petals reaching $.6$, down to
radius $.2$ on each retained wall, through the
true tip where present or up to the cap at two.
This keeps all original $C$ contacts. Move $B$
down to $.4$ on its wall. The middle equality
keeps $C$ near the corresponding upward height,
so there is no exit and no genuine dot tie. At
$.4$ every retained piece gives individual wall
tests of (1), all with slack, each zero by (2).
Their finite sum contradicts odd tie parity.
This excludes the four-ray case.

<a id="b4"></a>

## B4. A switch on one petal

The chosen scaled limit is now just the horizontal axis.
Use $X,Y$ with both outer levels $H=1000$. They are
genuine, satisfy B1 (1), and have the through order in
T7. Indeed all negative visits at a fixed nonzero level
occur before all positive ones by angular order at a
smaller common radius. Petals reaching $H$ are called
active. A **return** on either side goes between the
successive active walls there, cut at $H$, through
all intervening shorter petals. Take $E=E_{XY}$.

Use first opposite input abscissas of sizes small
compared with $H$, with both aggregate choices $X,Y$
for each input. Their values are nondecreasing in both
variables by T7, also on inserting active individual
walls as choices between the aggregates. Moving the
midpoint through zero is allowed. Reciprocity T7 (2)
gives
$$
          E(X,Y)+E(Y,X)=1,\quad E(X,X)=0,\quad E(Y,Y)=1 .
$$
Thus after a half-turn if necessary the two-by-two
matrix depends just on the positive column and changes
from zero to one.

For each active positive petal $j$ we claim that
$$
       \sum_{\sigma=X,Y}\big(E(\sigma,F_j)+E(\sigma,G_j)\big)
                                                     =0 .     \tag{1}
$$
We give the argument in a form also used in B6.
First suppose $j$ is at or above the positive marker
$D$ of B1. Hold $B$ at abscissa one on $X$, using
all visits. Alternatively take just the individual
wall $F_D$ there. For $A$ use the high part of any
negative excursion reaching $.25$, between its two
positions at that level. Take $P$ on the positive
excursion of $j$ above level one, and $C$ on the true
positive boundary passage from $P$ to $A$ through the
upper side. Count the two bisectors in $P,C$ with
the positive sign and $C$ above $B$ on the bisector.

The count is constant on the negative excursion.
Indeed the two $P$ ends are excluded by distance from
$B$, $C$ cannot be a passage end, and $A,P$ have
scaled separation by T5 since their rays differ on
every common compact band. Any $C$ close to $B$
would be on $G_j$ or above in the positive block,
thus separated by B1 (1). This excludes genuine
sign ties and order changes. Sum over all $A$
visits at radius $.5$, an even count on each whole
excursion, converting the target to $x_A=-.5$ in a
compact negative band. Sum also over the stated
$B$ visits.

Now $P$ is near $2.5$ on its two individual walls.
The two signs put $C$ between $B$ and $A+P-B$ near
abscissa one. Thus its visits consist of $Y$ and
the positive returns starting at $G_j$ or higher.
This includes $G_j$ whether $P$ is on the outward
or returning wall. These visits are upper ones in
B1 (1), so the order restriction is automatic.
Replace the $x_B$ target by $x_P=2.5$ as in T7 (1).

For $B\in X$ each positive middle return now gives
zero after summing the negative $A$ visits. Move
$x_A$ from $-.5$ to $-4$ on the band $.3<|A|<6$
of negative excursions reaching $.25$. The midpoint
becomes negative and no positive return can meet
it. Neither middle path has an end in the range and
they remain separated. Thus only $C\in Y$ remains.
Decompose the negative $A$ visits at the $H$ cuts
into the through aggregates and negative returns.
Each such input return contributes zero by moving
$x_A$ to a small positive target below $2.5$, which
it misses. This last cancellation also applies for
the alternative $B=F_D$ keeping all upper returns,
since the midpoint stays positive. This proves (1).
Vertical reflection proves it below $D$, complementing
each of the four individual entries.

Two successive active positive walls $G_j,F_{j+1}$
have equal entries in both rows. Indeed their return
as an input gives zero by moving $x_P$ from $2.5$ to
a small negative target above $-.5$. Each intervening
shorter excursion also gives zero separately. Move
its target instead to $1.2H$. The midpoint stays
below $.61H$, the ends at the unit circle stay away
and the final target is beyond the excursion.
The same argument removes all shorter positive inputs
from the through columns, leaving their individual
extreme walls. These are finite sums at each actual
index, without any minimum spacing of tips.

Each row therefore switches on one active petal, and
by (1) it is the same petal for both. Denote its walls
temporarily by $F,G$. Thus
$$
            E(X,F)=E(Y,F)=0,\qquad E(X,G)=E(Y,G)=1.         \tag{2}
$$
The aggregate row labels can now move to any smaller
abscissa, negative or positive, with a fixed gap from
the right input and the usual endpoint margins.

<a id="b5"></a>

## B5. First visits resolve the switch

### A limiting marker

At each large fixed $T$ the tests of B4 apply at arbitrarily
late actual indices. Indeed failures of the uniform margins
on unbounded ranges, including T5, at arbitrarily large
stages and arbitrarily late indices would give a contrary
diagonal sequence. Fix the rotation by extraction. In
physical units take the two switch positions $P^-,P^+$
at any common radius between $5T$ and $6T$. Write
$d=y_{P^+}-y_{P^-}>0$ so the abscissas differ by $o(1)d$
as $T$ grows. In T7 (4) take distances in
$I=[1.5T,1.7T]$. For almost every distance $D$ write
$$
                A_*^\pm=B_0^\pm+C_0^\pm-P^\pm .
$$
By B4 (2) the downward segment from $A_*^-$ to below
the chart intersects $Y$ in odd parity, and the upward
one from $A_*^+$ intersects $X$ in odd parity. In particular
$$
       y_{A_*^-}\ge h_1-\epsilon,\qquad
       y_{A_*^+}\le h_0+\epsilon .                          \tag{1}
$$
By T7 (6) the mean of each plus-minus first-height
difference is bounded below by $-o(1)d$. Thus
$d\ge h_1-h_0-2\epsilon-o(1)d$.

For $h_1=h_0=h$ we show that the two positions still
cannot approach one point at any fixed sufficiently
large stage. Otherwise take such a sequence, common
limit $P$, with $d,\epsilon\to0$ at this fixed $T$.
By (1) and T7 (6) the heights of both $A_*^\pm$
converge to $h$ in $L^1(I)$, and each of the two
integrals $\int_I(b^+-b^-)$ and $\int_I(c^+-c^-)$
tends to zero. Here $b,c$ are the respective first
heights of $B_0,C_0$. Indeed the individual integral
lower bounds are $-O_T(d)$ and (1) bounds their sum.

The two $A_*^\pm$ have identical limiting distributions
against continuous test functions. To see this,
$c^\pm=h+y_P-b^\pm+o(1)$ in measure, and their resulting
$A_*$ abscissas differ in measure by $o(1)$ from
$$
 x_P-\sqrt{D^2-(b^\pm-y_P)^2}-\sqrt{D^2-(h-b^\pm)^2}.
$$
The square roots have slack. Apply T7 (7) to continuous
functions of these positions. Yet by the vertical
intersections giving (1), $A_*^-$ approaches the compact
upper state set of A3 (4) in measure, and $A_*^+$
the disjoint lower set. A continuous function separating
them contradicts this agreement.

Take the original limiting switch petal along a subsequence
for each fixed $T$. At regular levels in the band it
is open by the preceding bounds and T4. If $h_1>h_0$,
the uniform positive opening and T8 leave only finitely
many choices along the stages. If $h_1=h_0$, A3 already
bounds the finite first meetings and gives finitely many
unpinched members. In either case take one fixed unpinched
member serving as switch along a subsequence. It points
right. Denote it by $D_*$ and its actual switch walls by
$F,G$. Their physical heights are $l+o(1),u+o(1)$
uniformly on every tested compact positive band in scaled
coordinates, by T8 and sufficiently late realization at
each stage. Write $q=u-l\ge h_1-h_0$.

### All positive visits in one band

For any $2\le a\le4$ use the actual bottom and top
positions $A^-,A^+$ at physical radius $aT$ in the
positive group. They are the first positive-group
visits of that radius on $X,Y$ respectively, by order
at a smaller common level. All preceding positive
excursions are shorter. Thus for either $A$ and a
right input on $F$ or $G$ at a fixed scaled gap to
the right we have
$$
                      E(A,F)=0,\qquad E(A,G)=1 .            \tag{2}
$$
Indeed carry $A$ back along its prefix to a negative
aggregate target, say $-.5$ in scaled units. All visits
to that target are on the prefix, with odd parity.
Every bisector stays well inside the through ends and
the input gap persists. Use B4 (2).

Apply T7 (5) to each center $A^\pm$, with physical
distances $8T<D<10T$. By (2) the common translated
point $P_*^\pm$ lies between $F,G$ in their radial
chart. Thus
$$
                  l-o(1)\le y_{P_*^\pm}\le u+o(1).
$$
Let $d=y_{A^+}-y_{A^-}$. Again the abscissa discrepancy
is $o(1)d$. Now T7 (6) for the **left** centers bounds
the mean of each plus-minus first-height difference
from above by $o(1)d$. Since $P_*=B_0+C_0-A$,
$$
              -q-o(1)\le
                \operatorname{mean}_D(y_{P_*^+}-y_{P_*^-})
                       \le -d+o(1)d .
$$
It follows that $d\le q+o(1)$, uniformly by arbitrary
selection of $a$. Both marker walls occur at this
radius, and no other petal enters their open interval.
Consequently **all** positive visits in $2T\le|z|\le4T$
are within $o(1)$ physically of their respective marker
lines.

### The zero-width contradiction

If $q=0$, on each of $X,Y$ take the last $x=0$
before the first $x=.1T$. All visits to $x=-.5T$
are on its prefix, by group order and the choice of
last zero. This prefix has $x\le.1T$. Thus (2) holds
at both central positions with the right input at
radius $6T$. The two middle contacts have
$x=3T+o(T)$, so both their heights and both right
heights equal $l+o(1)$. The two signs and unrestricted
oddness force $y_A=l+o(1)$ at both central positions.
They therefore approach the same bounded point, contrary
to A3 (4). This eliminates all zero-width switches.

<a id="b6"></a>

## B6. The positive-width contradiction

Here $q>0$ and the original right marker of B1 must
be $D_*$ itself. Otherwise both its walls would lie
on the same side of the switch and have vanishing
width by B5. Representatives of the same open limiting
member must eventually coincide since their base
intervals overlap. Use $F,G$ for these walls.

Use T7 (1) on the positive band with inputs at scaled
abscissas $2.5,3.5$. For any active $j>D_*$ on the
positive side, the held-contact calculation of B4
with just $B$ on $F$, keeping the upper middle returns,
gives
$$
    \sum_{a=X,Y}\ \sum_{p=F_j,G_j}\ \sum_c E_{F,c}(a,p)=0,
                                                               \tag{1}
$$
where $c$ ranges over $Y$ and the positive returns
starting at $G_j$ or higher. Indeed the negative
input returns already cancel in that calculation.
Enlarge the right target and then move the left
aggregate from $-.5$ to $2.5$, so the midpoint
remains positive throughout. The upper middle terms
remain separated from $F$.

For $a=Y$ the sign is strictly positive by the
physical lines of B5 since both inputs are upper.
Unrestricted degrees cancel between the two $p$
choices. For $a=X$ reciprocity T7 (2) gives
$$
             E_{F,c}(X,p)=n_c+E_{X,p}(c,F).
$$
Again the first terms cancel. For a return $c$ the
last term vanishes by moving its left input target
to small negative abscissa, keeping the midpoint
positive. Thus
$$
         E_{X,F_j}(Y,F)=E_{X,G_j}(Y,F)\qquad(j>D_*).
                                                               \tag{2}
$$

With a positive upper return $c$ as middle,
$E_{X,c}(Y,F)=0$ by moving the aggregate $Y$ target
to $-4$. The midpoint becomes negative and $X,c$
are separated throughout by B1 (1). Each intervening
shorter positive excursion contributes zero separately.
For such $c$ reciprocity gives
$E_{X,c}(Y,F)=E_{F,Y}(X,c)$ since $n_c=0$.
Move its input target up to $1.2H$ as in B4, keeping
the midpoint positive below $.61H$. The same
cancellation removes the shorter positive visits
from $E_{X,Y}(Y,F)$ on $Y$ itself. Telescoping (2)
from the switch to the extreme therefore gives
$$
                 E_{X,G}(Y,F)=E_{X,Y}(Y,F)=0                \tag{3}
$$
by the switch.

In fact the left side equals one. First
$E_{F,G}(Y,F)=1$. In the right-center comparison for
individual middle walls in T7 the common translated
point is below $G$ by (3) of T7. Its upward parity
is also one on $Y$, since all $Y$ positions in
this chart are on or above $G$ and the unrestricted
parity is odd. The centered proof with an aggregate
input uses the abscissa equation in place of the
individual label, with precisely the same side count.

Now compare the middle $B$ slot on $F$ and $X$.
Fix $C$ at radius three on $G$ and use
$|A-C|=|P-C|=v$ near $.5$ on $A=Y,P=F$ by the
middle comparison of T7. We explain the one-point
reduction for the aggregate. At generic $v$ trim
$Y$ at its first visit to distance $v-\delta$
from the negative end, on this left branch. The
discarded tail contributes zero. Increase the
common distance to four, making the final $A$
abscissa negative, absent there. The cut cannot
contribute, and the bisector stays near three,
with room for both choices of $B$. For $P$ one
may already have trimmed the individual marker at
its first distance $v-\delta$ coming from the
right. To justify this, begin at a slightly larger
distance with fixed slack and decrease to $v$.
The $P$ cut also works throughout the tail cancellation.

Let $\delta\downarrow0$. At the resulting single
positions, of odd unrestricted parity as in T7,
the count is the indicator that $A+P-C$ is above
the $B$ portion by the bisector crossing from below.
The same point tests both portions, with ties
impossible. Since it is above $F$ and every $X$
position is on or below $F$ in this chart, its
downward parity on $X$ is one too. This contradicts
(3) and eliminates the last marker.

<a id="c1"></a>

## C1. Finitely many high cuts

There are no unpinched petals by Part B. Increase $B>3$
to bound all first meetings and $\Omega_\infty$ by A3.
Put $L=10(B+2)$. Thus the original-unit hypothesis
of A1 holds, including after any rotation about zero.
Every approached branch extends back to a unit point
and has length at most $L$ from it. For a line through
zero this last conclusion needs a check. If the length
exceeds $L$, (3) of A3 excludes every strictly crossed
height $0<|y|<1/10$ over $2\le x\le4$, using the opposite
positions with $|x'|\le B$. Consequently the approaching
traces there are horizontal, contrary to parallel finiteness.
The uniform bound, allowing two branches on one line,
also supplies the length supremum needed in the no-overlap
theorem EP I §4.

For any fixed $t>10L$ there cannot be infinitely many
pairwise disjoint individual wall traces across the
whole closed radial band $[t,10t]$. Otherwise by
L Parts 2 and 6 a subsequence converges to a straight
interval. Its end fibers are singletons since connected
on the line, so its ends lie on the indicated circles.
On a common polar chart the disjoint graphs are strictly
ordered, since the order of disjoint closed interval
fibers is locally constant. Take a monotone subsequence.
On every strict inner band this gives approach to the
line strictly on one physical side, by strict outward
projection of a line meeting each circle once.
Trimming in the line coordinate gives an approached
interval of length at least $7t$, impossible.

Take $r$ arbitrarily large with $r/10>10L$ and above
the high lens bound of T4 even at $r/10$. Among individual
walls with terminal radius at least $100r$ there are
only finitely many classes under agreement at all
common regular levels in $(r,2r)$. This is an equivalence
by density and closedness at singleton fibers. Indeed
two inequivalent members are disjoint on $[r/10,r]$
or on $[2r,20r]$. A contact in each would enclose a
lens about a regular level of disagreement, ending
strictly before $20r$ or at $20r$ itself. In T4 one
may take terminal radius **at least** five times
the upper meeting, since the artificial connection
uses just four. Infinite Ramsey and the preceding
paragraph now prove finiteness.

Moreover the union of exceptional levels of all these
members in $(r,2r)$ is countable. Across **all** members
only finitely many levels have a fiber of angular length
at least any given $\epsilon>0$. Otherwise take a sequence
on distinct circles converging to a common circular arc,
using genuine angular traversals of a smaller interval.
This contradicts L Parts 2 and 6. Thus choose a common
regular $R\in(r,2r)$ with only finitely many positions.

On the actual curves clip **exactly** the petals
with $T_i>100r$, truncating both walls at $R$ and
joining by the intervening circular cap. These caps
all have length $o(1)$ uniformly and limit to the
specified finitely many positions. Otherwise take
a limiting pair, which has a first meeting below
$r$ and hence zero opening in real lifts at $R$
by T4. In particular the clipped contour winds once
around the origin, stays within radius $100r$, and
all of it except the caps is genuine.

<a id="c2"></a>

## C2. Off-line accumulation forces a unit point

Put an approached interval on $y=h$ on the positive
branch from $(p,h)$ with $p=\sqrt{1-h^2}$. Write
$d$ for the supremal length of this approach from that
start, meaning every compact inner subinterval is
approached from the given side. By A1 and C1,
$0<d\le L$, and the flat rectangles of EP I §5
apply on the line throughout
$$
                         p-d<x<p+2d .                        \tag{1}
$$
In particular a continuous path starting on the line
stays on it while in this strip. All off-line positions
near any point strictly inside the approach are on
the designated side. Otherwise follow approaching
actual positions between two missing levels on the
other side to a first vertical wall in a flat rectangle.
This gives an opposite approach on a subinterval,
contrary to EP I §4.

We also record a closure observation. Suppose straight
traversals on **distinct** varying lines converge to
a nontrivial interval. Then after extraction every
strict inner interval is approached. Pass to a limit
of the intersection positions with the limit line
in the compactified line. On either side of this
position there is strict one-sided approach after
extraction. An interior intersection is impossible
since the flat rectangles given by either adjacent
approach would force the intersecting traversals
onto the limit line. Thus limits of approached
intervals are approached on their strict interiors,
also for constant lines by A1 and the definition of $d$
after fixing the branch and side.

### A longer genuine traversal

At least one of the following is available at height
$h$, with genuine traversals of all inner intervals
in the displayed open ranges.
$$
 \begin{array}{ll}
   (p,p+2d), &\text{or}\\
   (p-d,p),\ (p,p+d) &\text{with }p=0 .
 \end{array}                                                 \tag{2}
$$

For $p>0$ reflect to make the approach from above.
Even at $(p,h)$ there are no negative-side positions
approaching it. Use a narrow flat rectangle with
sides at $p\pm\epsilon$, $0<\epsilon<\min(p,d)/10$.
An opposite approach must go right because the
left wall at height $h$ is inside the unit disk.
So the unit circle has a missing arc ending at
$(p,h)$ from below. This arc is covered by the
open base of one limiting petal, with its upper
start at $(p,h)$. Indeed use one compact inner
interval and then exhaust the arc in the actual
base openings. If the limiting opening extended
strictly past the point, some wall fiber at one
would have to contain the point. Otherwise both
walls stay away and all other petals and unit
pieces stay away by actual angular order, even
for a tip tending to one. A fiber reaching the
point from a different start would contradict
flatness by giving a circular arc there.

The upper wall follows the line out by (1) and
radial order. If it ended before $p+2d$ the other
wall traced back from its tip would follow the
same horizontal to the same start. This includes
a tip limit at one. Both walls would then have
identical positions and singleton fibers throughout.
Their initial lift difference would be a full turn
and terminal difference zero, impossible by continuity.
This proves (2) at nontangency.

For $p=0$ reflect so $h=1$, with approach from below
by A1. Every closed inner subinterval of $(-d,2d)$
has a collar just above height one missing $K$.
Otherwise first exits between two missing levels
as above would give an approach on one branch
from the wrong side.

For $0<q<d$ there are levels $v<1$ tending to one
missing $K$ over $[-q,0]$. Take approaches in a
small fixed window in $(0,(d-q)/3)$. They are
nonhorizontal at all sufficiently late choices
by parallel finiteness. Any strictly crossed height
near one is missing on the left, by (3) of A3
with $A$ moving in the window and $B$ held on
the left. Both targets, near $x_A,2x_A-x_B$,
are strictly in $(0,d)$. Each such missing
interval of $K$ lies in $\Omega_\infty$ since it
meets the open disk.

If the line segment over $[-d,0]$ lies in $K$,
inward walls from its interior give the required
traversals by (1). Otherwise some $(w,1)$ with
$-d<w<0$ misses $K$. It is interior by the
preceding levels with $q>|w|$. Thus the collar
gives an interior segment $(0,1+v)$ for all
sufficiently small positive $v$. One limiting
petal covers these positions in its angular sector,
with positive opening at every regular level
there. Exhaust by compact subintervals on the
actual curves, using also interior neighborhoods
of each fixed position. By T4 its fibers at one
are disjoint. One of the two walls starts at
$(0,1)$. Indeed the closed limiting sector contains
this direction there, and strict containment between
two fibers avoiding it is impossible by actual order
as before. Fibers meeting the point are singleton
by flatness. This wall must follow the horizontal
to $-d$ or $2d$, as an earlier tip would force
the other wall back to the same unit start.
This proves (2).

### Missing levels over the whole outer interval

For $0<\eta<d/10$ put
$$
 J=[p+3\eta,p+d+\eta/4],\qquad
 J'=[p+2.9\eta,p+d+.3\eta].
$$
Take a nonhorizontal approach in a window between
$p+\eta$ and $p+1.2\eta$. Each ordinate in a
nonempty open interval $V$ there supplies a held
contact $B$. No genuine passage limit over $J'$
can strictly cross any $y\in V$ for sufficiently
close approaches. In the first case of (2) use
(3) of A3 with $A$ moving in $J'$ and targets
near $x_A,2x_A-x_B$. In the second use the opposite
sign, with targets near $2x_B-x_A,x_B$ in the left
and right halves respectively. All margins are strict.

Some level of $V$ is missing from $K$ over $J$.
Otherwise at each such height use first exits from
a small closed height window in $V$ with the sides
of $J'$. The limiting passage would stay horizontal
and have length at least $.05\eta$, violating
parallel finiteness. Thus there are missing levels
on the approaching side over $J$ tending to $h$.

If a continuum $W\subset K$ has off-line positions
converging to an inner point $(x,h)$ of the approach
then $(p,h)\in W$. Otherwise choose $\eta$ small
with $p+3\eta<x$ and $W$ staying away from
$(p+3\eta,h)$. Trap the off-line positions between
pairs of missing levels tending to $h$. The component
in the resulting closed rectangle over $J$ containing
a chosen position hits a side by boundary bumping,
since $(x,h)$ is outside. It must go right. Thus
off-line positions converge to the axis also at
$x'=p+d+\eta/8$. For each take actual first exits
between the same missing levels on a small interval
about $x'$ inside $(p+d,p+d+\eta/4)$. This gives
a longer approach by A1, a contradiction.

<a id="c3"></a>

## C3. Hereditary local connectedness off the base

Every compact subcontinuum of $K$ missing the unit circle
is hereditarily locally connected (HLC). We detail the
localization, since $K$ itself can be unbounded and the
clipped curves have no assumed area bound.

### Local arcs

EP Theorem 2 applies to bounded traces and C Theorem 4
to compact simple arcs in $K$, with freeness in $K$.

* The local straight-segment results of C Appendices T1
  and S §7 and the EP I §§1–5 barriers apply by A1
  and C1. In EP I §§6–7 and II §§1,4 take compact
  patches. Only traces of a fixed small diameter meeting
  a prescribed compact neighborhood are needed. Their
  closure is bounded, so disjoint-sequence and star-cover
  arguments use L as before. First exits at that diameter
  exist on the actual curves.
* EP V–VII use compactness on the given bounded passage
  and its restricted family. The ambient charts, tests
  and first exits are in bounded regions at each use.
  In EP V §9 one may truncate a narrow vertical strip
  also in height, since both exclusions prevent exit
  at a height end for starts tending to the line.
* C §8 and Appendix T use the preceding EP results,
  graph intervals and chains of prescribed accuracy,
  again in bounded regions.

### Every nontrivial continuum contains a simple arc

For C Appendix A3 a compact ambient continuum is needed.
Use C1 well outside a given bounded region, taking a
compact limit $E$ of the clipped contours. Then
$E\subset K$ and $E$ agrees with $K$ in that region.
If $K$ is bounded we can directly use the compact
proofs since the original boundaries are connected
and meet the unit circle. Otherwise there is a cut at
all late indices.

Every point of $E$ lies on a genuine trace there of
diameter at least $(R-1)/2$. Move a cap position to
a neighboring end by $o(1)$ and use the genuine part
between consecutive cuts, going through a unit start
and a cut at $R$. This also works with a single cut.

Construct the plane quotient in C Appendix A3 on $E$.
An interval without a relatively free piece in $E$
has none in $K$. Such intervals are flat even at
their ends and have uniformly bounded lengths.
Indeed C supplies dense straight traversals on
geometric intervals, EP V §9 gives density of approaches,
and A1 and C1 bound the length from the unit circle,
allowing two branches. Choose $R$ high enough that
all intervals to be collapsed have length below
$(R-1)/2$.

The maximal intervals define the closed relation of
A3 with singleton fibers on arc-free nontrivial
continua. Projected diameters of the long genuine
traces above have a common positive lower bound by
compactness, since no limit can lie in a collapsed
interval. Use first attainment of small fixed projected
diameter along these genuine passages, starting near
any given point. The resulting traces stay in $E$.
Use for the stars of A3 all genuine traces contained
in $E$ of this projected diameter, a compact family.
An infinite disjoint sequence would limit on a
subsequence to a straight interval without a relatively
free part in $E$, by L and the same window argument
as in A3. This contradicts positive projected diameter.
Straight chains along common fibers are genuine by
the local straight-interval result. This gives local
connectedness of the projected continuum and approximation
of its small loops by boundedly many genuine portions
and shrinking joins as in A3.

Now C A1–A6 apply. Their plane loop argument uses
the compact quotient just constructed. All other
steps use only bounded tests on genuine passages,
local stars near arc-free continua and the preceding
local arc results. No test uses the caps. This proves
the simple arc assertion.

### The HLC conclusion

A nontrivial Hausdorff limit of disjoint subcontinua
contains a straight interval without a free part in $K$.
Indeed any simple arc in that limit has a straight or
free Lipschitz subarc by the local results. The disjoint
subcontinua cannot approach the interior of a free arc
through a fixed inner window, by boundary bumping and
the overlap argument of C A10.

If a continuum is not HLC, use the disjoint components
argument of C A3 inside a subcontinuum to obtain such
a sequence. On the resulting interval take a strict
inner approached interval by the density above. There
must be off-line positions of the original continuum
converging to an inner point there. Otherwise a smaller
interval would be relatively free in the continuum and
the same disjoint-subinterval argument would apply.
C2 therefore forces a unit start in it, proving the
assertion.

<a id="d1"></a>

## D1. A scalar for the bounded placement space

We need the geometry conclusion of C §7c despite
possible failure of local connectedness at the unit
circle. On a closed bounded part $K_0\subset K$ take
the ordered positive placements
$$
        A=m+he,\quad B=m+kJe,\quad P=m-he,\quad C=m-kJe
$$
with $|e|=1,\ h\ge\eta>0,\ k\ge\delta>0$. Collapse the
components at fixed center $m$ and frame $e$, obtaining
the **physical quotient** $X\to Y_0$. These classes are
products of compact length intervals. Use the involution
of two cyclic steps, reversing $e$.

Use the geometries $g$ of C §7c, in which slots are
assigned individual full supports carrying nontrivial
intervals of $K$.

* In the parallel case they are parallel lines, distinct
  in each opposite pair.
* In a conic frame about $o$, the assignments are
  $2xy=q_0$ for $A,P$ and $x^2-y^2=p_0$ for $B,C$,
  using different lines at a zero level. Rank counts
  nonzero levels, with rank zero also in the parallel
  case. A **fan** has both levels zero.

Write $Y_g$ for the closed set of classes with a
representative on all four assigned supports, called
the **anchor**. It is unique and continuous by C §7c.
Tracks are connected intervals of $K$ on individual
lines or branches. A **standard shift** changes just
one length from an anchor using a zero pair with
one position at $o$, moving both along the line
through the other position.

**Scalar lemma.** Respecting any consistent disjoint
equivariant compact sign prescriptions one can choose
a continuous odd scalar whose every nontrivial zero
continuum lies in one $Y_g$, its anchors on fixed
individual tracks, with only standard shifts. This
works also with the record refinement of D2 below.

### Countable charts

Use nondegenerate components in the closed annuli
$1+1/n\le |z|\le n$ as compact charts, using positions
strictly inside their bounds. They are HLC by C3.
On each annulus there are countably many, since each
contains a straight interval or an ambient free graph
interval. The latter use disjoint open sets and the former
use disjoint intervals on countably many lines by
C Appendix S, EP I §6 and local parallel finiteness.
Every position off the unit circle is covered with
slack by following a limiting wall inward. Every compact
connected subset missing that circle fits in one chart.

On each nontrivial subcontinuum of a chart in its
interior range there is a graph interval open in the
chart, with genuine traversals. Use a simple arc,
then C Theorems 4 and 5. On a straight piece all but
finitely many interior points are flat in $K$ and
inside genuine traversals. Local connectedness makes
the chart agree with the line near them by EP I §5.
Absent straight pieces use ambient free graph intervals
with traversals by first exit. Thus on compact inner
parts the complement of these open intervals is
compact totally disconnected. Use also the part of
$K$ in the unit circle itself with its genuine open
arcs, again leaving a compact totally disconnected
remainder by C Theorem 4.

Nonlinear supports carrying intervals are countable
by ambient free arcs and finite intersection, so
there are countably many geometries. For distinct
geometries $Y_g\cap Y_{g'}$ is countable as in
B V §4. Indeed nonstandard length motion at an
anchor uses a listed straight line meeting both
assigned supports of its pair in finitely many
positions, leaving finitely many possibilities
there. For ordinary intersections and standard
shifts the argument there uses only the individual
supports.

### The exceptional positions

Call an occurrence principal if all four positions
are off the unit circle on open chart intervals of
their assigned supports with genuine traversals.
These are singleton classes. Any length motion would
start within the corresponding charts by annular
slack, impossible for the assigned pair. Principal
occurrences need only be open **within the chart
product**.

Classes without such an occurrence are covered by
countably many compacta of dimension at most one.
For nontrivial length motions use the listed straight
lines, and for any representative with a slot in a
compact totally disconnected remainder use the two
slicings of FG §2 as in C §7c. Otherwise use countably
many products of four compact inner intervals of
the open graph pieces in disjoint patches, including
the unit-circle option. Discard first the closed
straight-piece direction and center conditions of FG §2,
already covered in dimension at most one, then the
relatively open principal pieces. A circle interval
cannot be principal. On the remaining countably many
compact pieces apply FG Part II exactly as in C §7c,
since the four graph intervals have genuine traversals,
same-line mirrors were discarded and there is no
principal rectangle.

On each support mark the complement in $K$ of the
open genuinely traversed support intervals, requiring
flatness on a line and ambient freeness on a nonlinear
support. Add all unit-circle intersections and $o$
for a zero pair. Work in a fixed sufficiently large
closed disk. These marked sets are compact totally
disconnected. Marks belonging to nondegenerate intervals
on a given line are countable by C Theorem 5 on its
countably many maximal intervals, including their ends.
At an unmarked position any chart containing it with
slack agrees locally with the support, since the short
support interval belongs to the component and the
chart is locally connected.

Choose the scalar by FG §6 and C §7c. Require
zero-dimensional zeros in each of the above compacta
of dimension at most one, and avoid classes having
two marked anchor positions, by the finite fibers
over two such positions. Also avoid all intersections
$Y_g\cap Y_{g'}$ and every class with a nontrivial
standard shift having both shifted positions marked
on their motion line. The latter costs countably many
classes. Both marks on nontrivial line intervals have
countably many choices, fixing center and frame and
leaving at most finitely many anchor choices. Thus
by closed sum, zeros without principal occurrences
are contained in a zero-dimensional set. This includes
every class with a unit contact in any representative.

### Three slots off the circle suffice

In a nontrivial zero continuum $W$ the principal
occurrences are dense by boundary bumping. Projections
to the individual slots of **all** representatives
are continua by monotonicity. Suppose first all four
miss the unit circle. Each then stays in a fixed
chart. C §7c applies verbatim within $W$. Take a
geometry $g$ of largest principal rank present.
At a limiting anchor in $Y_g$ three unmarked slots
force their supports in nearby principal occurrences.
At a shifted representative only a standard shift is
possible, since one slot of the moving pair is unmarked.
The two unchanged supports and maximal rank force the
conic frame, with the moving pair at level zero. But
now both its positions are nonzero on a single axis.
Thus $W\cap Y_g$ is relatively open as well as closed.
This argument uses only the four fixed charts, even
if a different chart was used at a nearby principal
occurrence. Both charts contain the same small support
interval at an inner position by connectedness.

Suppose now just three slots are protected in this
way. Again choose $g$ of largest principal rank.
If $W\cap Y_g$ fails relative openness, take principal
occurrences of different assignment tending to a class
there, with representatives converging. At the anchor
three unmarked slots again suffice unless one of them
is the unprotected slot on a straight support. A
nonlinear unmarked slot has an ambient free interval.

In this exception two supports are still fixed. For
conic $g$ its rank is at most one. A fixed nonlinear
support fixes the frame and rank forces the remaining
level zero. With two fixed lines we must have a fan,
since the unprotected slot gives a third line slot.
The two lines fix the frame and rank forces a fan.
In neither case can the fixed supports belong instead
to a parallel geometry. The assignments on zero pairs
are fixed too, since both positions cannot be $o$.

For parallel $g$ the two fixed supports force the
parallel type and direction, even if identical in
adjacent slots. Here there are no length shifts at
the limiting class, and all positions avoid the
unit circle, since the unprotected slot is unmarked.
Take a small closed ball there in $W$ missing some
point of $W$, with all four slots avoiding the circle.
By boundary bumping its components through the
approaching classes have diameters bounded below.
Each uses just one geometry by the four-chart case,
necessarily the approaching assignment by the intersection
exclusion. The representatives stay on the four parallel
lines, without shifts.

Extract a nontrivial connected limit. Its limiting
parallel lines are those of $g$ by convergence at
the anchor. At least one of the two remaining slots
moves on this limit since fixing two positions leaves
finitely many choices. Hence a remaining slot spans
intervals of length bounded below along a subsequence.
Parallel finiteness and C Theorem 5 leave only finitely
many such lines, forcing that line to stabilize.
Three levels give the fourth by midpoint, impossible.

Finally at a shifted limit the unchanged supports
again suffice unless the unprotected slot is on a
straight unchanged support. Thus $g$ is a fan and
both shifted slots are protected. At least one shifted
position is unmarked on the motion line. It and the
unchanged protected slot force two lines at angle
$\pi/4$ modulo reflection. Rank forces the same fan,
impossible with the shifted positions both nonzero
on one axis. This proves relative openness also with
three protected slots.

### The unit contacts

Among scalar zeros let $D$ consist of classes with
two different slots meeting the unit circle among all
representatives, allowing separate witnesses. It is
compact zero-dimensional and misses every $Y_g$.
Indeed at most one anchor slot is marked. A shift
uses that mark at $o$, so the unchanged slots are
off the circle. Both moving positions could meet
the circle only at the same length. The opposite
intervals on their line avoid the open disk, hence
distinct contacts use the two ends of a secant chord,
each at the smallest allowed length. Tangency cannot
give contacts from both sides of the center at positive
lengths. This would therefore be two marked positions
together, already excluded.

In any nontrivial zero continuum, each point outside
$D$ has a neighborhood with three specified slots
protected. Boundary bumping gives a nontrivial
subcontinuum through it inside that neighborhood.
By the three-slot case the point lies in some $Y_g$.
Thus $D$ and the $Y_g$ give a countable disjoint
closed cover on the continuum. By Sierpiński's theorem
only one can occur, necessarily a $Y_g$. Connected
anchor projections meet principal intervals and lie
on fixed individual tracks. This proves the lemma.

<a id="d2"></a>

## D2. Cut expansion with ordered records

All cutoffs are fixed and positive while taking actual
indices to infinity. Use one disk containing the high
clipping $Q_i^R$ of C1.

### Two stages

List all limiting petals $U$ with first contact
$b_U>1$. Mark actual representatives of the first
$n_i$ at index $i$, increasing $n_i$ sufficiently
slowly to exhaust the list. This can be done
simultaneously with stability at every fixed positive
base width. The limiting open bases are disjoint and
a nondegenerate base has only one approaching actual
petal by overlap. Thus any limit of unmarked petals,
or of marked petals varying through distinct members,
has first contact at one.

For each marked $U$ take its initial cut approaching
$b_U$ **from below**, using regular levels increasing
by a slow diagonal. Include only the incoming positions
at $b_U$ in the retained limit. In particular the
opening at the cut need not vanish. Require that all
actual retained positions for all marked petals be
within $o(1)$ in the graph metric of their own limiting
pair strictly below the first contact, in real lifts.
Approximate on each finite list and its prescribed
closed retained intervals before increasing the cuts.

Starting from the unit circle, insert the marked
petals one at a time to these cuts using real circular
caps. Call the resulting initial contour $Q_i^0$.
In a second stage, the **extension**, expand all
petals to $Q_i^R$ simultaneously by linear interpolation
of cut radii, using the same cap convention. Allocate
fixed positive parameter lengths to outward, circular
and inward pieces on each curve, allowing constant
pieces. The angular order at common levels is preserved.

Every initial or extension position is uniformly
$o(1)$ from $K$. At first contact the two fibers
cover the interval between the incoming values by
real overlap. Above it use also the common one-sided
values from T4. On an omitted base or a varying
or unmarked petal use the same fact at one. This
includes a whole range shrinking to one by the tip
meeting. The earlier insertion stage need not have
this property.

**Distinct marked members.** Suppose $b_j\to b>1$
along distinct members. After extraction their retained
walls and every intervening cap converge to the same
approached straight branch from the unit circle up to
radius $b$. In fact on any compact band in $(1,b)$
use every other member in a subsequence monotone in
base order. Omitting the first few, the limiting walls
of different kept members are disjoint there. A common
position forces that position on both walls of an
intervening member by order at the two approaching
levels and continuity between. Use an earlier member
before both for a contact around the complementary
lift. The intervening member is still open, impossible.
Thus L Parts 2 and 6 and the ordered argument of C1
give a one-sided approach to a straight interval.
The two limits coincide by angular packing on regular
levels. Exhaust the open radial range. A1 and the
flat rectangles of C2 include both endpoints, so
no nontrivial circular fiber can occur even there.
The two starts coalesce with real opening zero, proving
the assertion also for every intermediate cap.

If $b_j\to1$, both angular diameters on the retained
parts go to zero. Otherwise take strictly decreasing
first radii and monotone base order as above. On
one wall with common direction of angular excursion
trim each limiting passage strictly below first
contact, retaining a fixed positive excursion by
the incoming convention. Again every second passage
after the first few gives pairwise disjoint limiting
traces. Indeed an intervening member has first radius
strictly above any common position. Now their limit
would be a nontrivial circular arc, contrary to
L Part 2. Both assertions apply also to actual
retained portions by the uniform diagonal choice and
to iterated limits first taken on each fixed member.

### Records

Use four ordered cyclic vertices $A,B,P,C$ modulo
two steps, with actual nonnegative parameter gaps
summing to one, allowing coincidences. Write
$t=m\cdot e,\ Y=m\cdot Je$ at a positive rhombus.
The letter $B$ for the fixed radial bound will not
occur in a formula using $B$ for a vertex.
Keep the four plane positions, extension time and
real angular changes $D_{UV}$ on the indicated
positive contour arcs for every pair. They are
continuous, uniformly bounded by T1 on a finite
radial mesh, since a whole intervening petal adds
just its base width. At equal radii including caps,
order gives
$$
                         0\le D_{UV}\le2\pi .                 \tag{1}
$$
For unequal radii compare at a common level on the
respective walls. Keep also the continuous data
$$
      \operatorname{sgn}(|U|-|V|)
        \operatorname{dist}(D_{UV},[0,2\pi]).
$$

Keep the individual petal data as follows. At each
mesh $1/n$ label actual petals by finitely many
approximating wall pairs with ends and starts in the
compact graph space, lifts normalized from the base.
Include bits for the use of the designated actual
representative of each fixed marked member. In each
slot multiply this code by its radial excess over one,
using zero on intervening unit arcs. These quantities
are continuous. At positive excess, dividing it out
gives a code in a compact zero-dimensional space,
determining the limiting pair continuously by the
mesh bounds. It is constant on connected sets with
that slot above one, also in further limits.

We need connected sets of records to be approximable
by **paths** in the original domains. Write
$f_i:D_i\to Z$ for the preceding record maps on
the compact locally path connected parameter domains,
into a fixed compact metric box. Before taking limits
add the following countable coordinates and their
two-step translates. For an open finite union $V$
of basic balls in $Z$ and a closed basic ball $W$
inside $V$, put on $f_i^{-1}(V)$
$$
 \min(1,\operatorname{dist}(f_i(x),Z\setminus V))
 \mathbf1_{\text{component of }x\text{ meets } f_i^{-1}(W)}
$$
and zero elsewhere, using a countable basis. The
components of the inverse image of $V$ are open and
path connected, so these coordinates are continuous.
Add copies requiring the visit to $W$ at exact time
zero. Pass to a common Hausdorff limit in the compact
product, keeping also the initial records as a
designated compact subset.

The projection of every compact connected subset
to the original coordinates is a Hausdorff limit of
images of paths in $D_i$, with arbitrary finitely
many prescribed visits, including initial visits
for designated initial records. Choose $V$ enclosing
the projection in an arbitrarily small neighborhood
and finitely many $W$ whose interiors meet and densely
sample it. After dividing by the positive distance
factor the corresponding bits are constant one on
the connected set. From any approximating visit one
can therefore join to all required visits within
$f_i^{-1}(V)$. This also applies to connected unions
and further diagonal limits. In particular a slot
staying above one by a fixed amount along the path
uses one actual petal.

### Quotient with path information

Restrict the compact records to positive rhombi
with the bounds of D1. Factor projection to physical
classes as
$$
       \text{records}\longrightarrow Y'\longrightarrow Y_0
$$
by collapsing exactly the components of each inverse
image. These are our **record classes**. The relation
is closed by Hausdorff limits of compact connected
sets, so the quotient is compact metrizable. The
second map has zero-dimensional fibers by clopen
separation. The involution is free since it reverses
$e$. Odd scalars on $Y'$ pull back to records and
extend equivariantly to the full ambient box by
Tietze and averaging, so can be evaluated on actual
domains.

D1 applies on $Y'$. All compact exceptional sets
pull back without dimension increase by the dimension
bound for compact maps with zero-dimensional fibers.
Apply the same generic choices to these pullbacks.
A nontrivial connected compact zero set projects to
a nontrivial physical continuum by lightness. Use
all physical representatives above its image when
applying the chart arguments, including the two
unit contacts test. At the parallel step a nontrivial
connected limit still has nontrivial projection.
Principal occurrences are dense as before, and
their physical classes are singletons. Consequently
when taking limits of these classes in the one
geometry, anchors occur in the corresponding **record
classes themselves** by compactness.

Thus every compact connected zero set in the records
has one record class or lies over one geometry with
all anchors present, only standard shifts and continuous
anchor positions. Identifications have used connected
components at fixed $m,e$ throughout.

<a id="d3"></a>

## D3. Angular signs and initial degree

Write $s=|m|$. In the fixed bounded clipping choose
$\eta$ small, then $\lambda\ll\eta^2$. We prescribe signs
on the $h=\eta$ face and on part of the whole band
$\delta\le k\le\kappa$, taking $\kappa$ sufficiently
small after all preceding fixed choices, independently
of the final $\delta$. In particular a contradiction
argument with $k\to0$ may select a sufficiently small
band edge. Prescriptions are always reversed by the
two-step shift and imposed on entire record classes.

### 1. Lifts and radial minima

For slots approaching equal radii one has
$$
             -3\pi/2-o(1)\le D_{UV}\le2\pi+3\pi/2+o(1).     \tag{1}
$$
Compare at the lower radius. If the earlier slot $U$
is higher use its later wall $G$, no earlier in angle
than $U$ at the higher level and no later than $V$
at the lower one. If $V$ is higher use its earlier
wall $F$. This works also on a single petal by contour
order, including a wrap. Use T1 on the one wall
and apply the result in both orders. At coincident
positions the change is therefore zero or $2\pi$.

In one record class each slot moves on a line segment
avoiding the open disk. Its argument has a continuous
real lift as a function of its length. The angular
changes between slots are differences of these lifts
plus constant multiples of $2\pi$ by connectedness.
In particular the same branch of $D_{BC}$ occurs
throughout the small band, even if intermediate lengths
are larger.

A slot moving through the closest point of its line
to zero cannot cross from one side to the other if
the distance exceeds one. Its whole projection uses
one limiting petal pair. Two positions would occur
at regular radii just above the minimum, forcing the
two walls to have a common limit at the minimum,
contrary to T4. This applies also in further limits
by the codes of D2. A secant crossing is excluded
by the disk itself. Tangency will need separate tests.

### 2. The basic signs

* At $h=\eta$ use the sign of $D_{AP}-\pi$.
* In the small $k$ band orient so $D_{BC}$ is near
  zero, the short lift through $P$. On the face $U$
  given by $|P|\le s+\lambda$ use the sign of
  $D_{AB}-\pi$.

The alternatives near zero and $2\pi$ are split at
$\pi$. All conditions are closed. At $U$,
$t\ge h/2-O(\lambda/\eta)>0$ by squaring, so the
angle from $A$ to $m$ is acute in absolute value
modulo $2\pi$. Thus the signs stay strict and are
consistent on their respective faces within a class
by §1.

Check compatibility even if both lengths change.
Otherwise take $\eta\to0,\lambda=o(\eta^2)$ and
$\kappa=o(\lambda)$ with paths from D2 approximating
the classes to arbitrary accuracy at each stage.
Pass to limits of the axes $e,Je$ and $m=(t,Y)$,
$s\ge1$. At the $U$ end put $h_0=\lim h$.
If $h_0=0$, consecutive angle changes there tend
to zero or $2\pi$, with $D_{BC}\to0$. Thus $D_{AB}$
and $D_{AP}$ have the same limit, the latter unchanged
at the $h$ end. Assume $0<h_0\le2t$, so $t>0$.
If $k\to0$ also at the $h$ end, compare $D_{AB}$
there with its value at $U$. Moving $A$ along
$m+he$ cannot change its angular branch relative
to $m$. We may therefore suppose $k$ has positive
limit at the $h$ end.

Reflect and swap $B,C$ if needed to have $Y\ge0$,
reversing contour order. Both signs reverse since
the new $D_{AB}$ is the old $D_{CA}$ and
$D_{AB}+D_{CA}=2\pi-D_{BC}$. In common ordered lifts
from $A$ through $B,P,C$, evaluate $A,P$ at $h\to0$
and $B,C$ at $k\to0$. Each value is the angle of
$m$ plus $2\pi n_X$. Thus $n_B=n_C$ and
$n_P-n_A=0$ or $1$.

We have $n_P\ge n_B$. Indeed $B$ stays at radius
at least $s>1$, since if $s=1$ then $P$ moving
to smaller radii would immediately enter the disk.
At the $h$ end $B$ is higher than $P$, so $P$
is no earlier in angle than the later wall of the
$B$ petal at the radius of $P$. Compare with $B$
at the $U$ end, at radius tending to the same $s$.
The actual petal stays fixed along the approximating
path. Its later wall changes by at most $3\pi/2+o(1)$
between the approaching radii. Use lifts normalized
from the base and followed continuously alongside $B$.
If $Y=0$ the same argument with $C$ higher gives
$n_P\le n_C$ too.

For $Y>0$, if $n_P>n_C$ then $D_{PC}\le-2\pi$
in the limit throughout, since $P$ moves counterclockwise
and $C$ clockwise from $m$ in ordinary lifts. By (1)
$|P|-|C|$ cannot change sign or approach zero.
At $U$ this requires $|P|<s$ by $h_0\le2t$.
At the $h$ end it requires $|C|>s$. Hence $k$
has passed through $Y$ to beyond $2Y$, crossing the
radial minimum of $C$. This is impossible by §1
unless $t=1$, when $|P|<|C|$ at that minimum
is impossible. Therefore $n_P=n_B$, proving
compatibility by taking the lift of $A$ back to
zero length.

### 3. Incidences on approached lines

In the same short-$D_{BC}$ orientation add a sign
when $P$ is farther out on an approached branch
through $m$, with $|P|>s$. We only need $P$ on the
line, allowing it beyond the approach. Require $m$
on the outward branch from its unit start, in the
open triple of some approached interval there extended
back to the start. In particular $t\le0$, equality
only at a tangent start.

Use compact sets of incidences, requiring approach
length $d\ge1/n$ and distance of $m$ along the ray
from the start in $[0,2d-1/n]$, with all positions
bounded and $h\ge\eta$. One may take compact closures
with slack by C2. Use one sufficiently large fixed
$n$ including all cases with length and outer slack
at least a fixed small fraction of $\lambda$.
Choose a nonzero $z$ arbitrarily near zero off
this compact countable set of lines. Write
$D^z_{AP}$ for the angle change about $z$, adjusting
the endpoint arguments by their continuous differences
as the center moves in the open unit disk. Use
$$
                    \operatorname{sgn}(D^z_{AP}-\pi)
$$
on sufficiently small closed neighborhoods of the
indicated incidences in the small $k$ band. Require
$t<\eta/4$ and positive clearance of the lines from
$z$. One may include the whole neighborhoods with
$|P|\ge s+\lambda$ and a little slack. These classes
cannot meet $U$, even by changing $h$. The additional
sign is constant within a class since $m,e$ fix
a line avoiding $z$, and agrees with the $h$ sign
when present.

### 4. Initial parity

In the prefix insertion homotopy use $D^z_{AP}-\pi$
as scalar. On $k=\delta$, oriented with $D_{BC}$
near zero, use instead $D_{AB}-\pi$ for
$|P|-s\le\lambda$, interpolating back linearly
over $[\lambda,2\lambda]$. Extend across a short
collar with antisymmetry, retaining the $h$ signs.
They agree on the overlap by the $h_0=0$ argument
of §2. Only boundary signs matter, so one can
equally extend by Tietze. Keep the scalar unchanged
near starting-circle rhombi.

We claim no cutoff zeros occur for sufficiently
small band edge and late indices. Moreover all
small-$k$ signs on the initial contour are covered
by §§2–3. Only $D_{BC}$ near zero and $|P|>s+\lambda$
need checking. Suppose this occurs for $k\to0$.
The petal containing $P$ satisfies
$$
       f(|B|)\ge\arg B,\qquad g(|C|)\le\arg C
$$
in ordered lifts from $B$ through $P$ to $C$,
also for neighbors on the same petal. By order
and continuity between these two close levels both
limiting fibers at $s$ contain the common angle.
A fixed marked member is impossible since the retained
radius is at most its first meeting. On varying
marked members D2 gives an approached straight
branch from the unit circle containing $m,P$.
The approach extends beyond $m$ by at least
$\lambda$. Thus the neighborhoods of §3 cover
every such placement for sufficiently small band
edge. The transition interval is impossible since
$t\le0$ in the limit and $h\ge\eta$, by squaring.
This reasoning uses only positions up to the retained
cuts and hence works throughout the prefix.

At the starting circle every positive cyclic rhombus
is a square, $h=k=1$. The displacement selects
one diameter modulo two steps, with a unique positive
cyclic completion. This is a simple zero by the
three-equation circle test and rotation of the
incident diameter. The mod-two degree is therefore
odd on the initial contour. It remains odd on changing
linearly to any continuous odd scalar on $Y'$ with
the prescribed signs, extended as in D2. Compatibility
on actual initial cutoff placements follows by
compactness at fixed choices. In particular every
scalar zero with an initial representative has
$k\ge\kappa$ there, with this lower bound independent
of $\delta$.

<a id="d4"></a>

## D4. The possible escape to the small cutoff

Fix the clipping, $\eta,\lambda$ and the signs of
D3 with band edge $\kappa$. Suppose for $\delta\to0$
connected compact zero sets meet both the initial
classes and $k=\delta$. We show there is only one
possible obstruction, in a fixed mixed geometry.

For the conic assignment $2xy=q$ on $A,P$ and
$x^2-y^2=p$ on $B,C$, write $m-o=(a,b)$ in its
frame and $r=|m-o|$. When $r>0$ the anchor lengths
$h_*,k_*$ satisfy
$$
 e=\pm(a,-b)/r,\qquad q=2ab(1-h_*^2/r^2),\qquad
          p=(a^2-b^2)(1-k_*^2/r^2).                        \tag{C}
$$
Subtract and then average the equations on each
opposite pair. A zero pair has anchor length $r$
even on an axis, since it uses different lines.
If the origins escape with bounded anchors, both
levels are nonzero, since two perpendicular axes
meeting bounded sets have bounded origin. Each
support then tends on compact sets after extraction
to a line, the two lines perpendicular. Divide the
translated equations by $|o|$. The linear parts
have nonzero orthogonal limits, and bounded positions
keep the constant terms bounded.

### 1. A passage through the smaller radius

Exchange both opposite labels so at the cutoff
$D_{CA}+D_{AB}\to0$. D3 gives after extraction
$$
      B,C\to m_*,\qquad s_*=|m_*|\ge1,\qquad
                    |A_*|\ge s_*+\lambda .                 \tag{1}
$$
Use all records of the classes in the zero continua,
still compact connected sets by D2. Take a limit
$V$ in ordinary coordinates and angles, including the
initial and final visits. Then the $A$ projection
of $V$ contains $m_*$, with one temporary alternative.
The initial $A_0$ may lie on the same approached
straight branch as $m_*$ with $|A_0|>s_*$, and $m_*$
in the open triple of an approached interval there.

To prove this use D2 paths, starting at exact time
zero, ending at the visit in (1), satisfying the
equations up to vanishing errors. At the terminal
visit put $r_1=|C|, r_2=|B|$. The petal of $A$ satisfies
$$
           f(r_1)\ge\arg C,\qquad g(r_2)\le\arg B             \tag{2}
$$
in lifts from $C$ through $A$ to $B$, also for
neighbors on the same petal. The right sides differ
by $o(1)$ and represent $m_*$.

Start after the last visit of $A$ to the unit circle
if there is one, otherwise at the exact initial visit.
The actual $A$ petal is fixed from there on, including
its walls on the closed range. If $A$ starts below
both $r_i$, take a crossing between these two levels
staying radially between them. At the levels its own
angle is bounded as in (2), even on a moving cap.
By continuity it attains a point tending to $m_*$,
also for equal levels.

If it starts above one, it is on a marked member at
its initial cut or below. For a fixed member (2)
forces both fibers at $s_*$ to contain $m_*$, so
the first meeting is no later than $s_*$. Thus
only the case of initial and cut radii both tending
to $s_*$ remains. For $r_i$ below the initial radius,
the indicated wall value tends to the incoming one
by D2. The initial angle therefore satisfies that
inequality up to $o(1)$. If both levels are below,
this gives $m_*$ directly. If only one is below,
use the initial angle and a crossing of the other
level, or a crossing between the two in case of
a previous dip. For distinct marked members D2
gives the same conclusion when the initial radius
tends to $s_*$. A larger limiting initial radius
gives the temporary alternative by (2) on the
straight branch.

### 2. Reduction to a line

By D2 the connected $A$ projection lies on a line,
a rectangular hyperbola or a cross of perpendicular
lines. For a single class this is clear. For a
geometry take limits of the assigned supports, using
(C) or bounded origins, with standard shifts on
the zero-level axes.

In the temporary alternative write $L$ for the
approached line. It is flat at $A_0$ and $m_*$,
including a possible outer endpoint at $A_0$.
If $A_*\notin L$, flatness and boundary bumping
force an initial segment on $L$. Thus the support
is a cross containing $L$ and a perpendicular
through $A_*$. The opposite $P_*$ lies on this
cross too. Since $A_*,m_*,P_*$ are distinct and
collinear, $P_*$ cannot lie on $L$, and their
line is the perpendicular through $m_*$. The
connected $A$ projection changing arms contains
the intersection $m_*$. The remaining alternative
has $A_*P_*$ along $L$.

### 3. Flat centers

In a single class the center is constant, so
$m_*$ cannot lie in the $A$ projection by $h\ge\eta$.
The remaining alternative is impossible too,
since $B,C$ move on the perpendicular through
$m_*$ from coincidence there to $k\ge\kappa$
initially, violating flatness.

For a conic assignment if the limiting $AP$ support
contains the diagonal line $L$ through $A_*,P_*$,
the limiting $BC$ supports intersect $L$ only
finitely. With bounded origin they are nonlinear
or at angles $\pm\pi/4$ to the axes, with escaping
origin use (C). Thus $m_*$ cannot be flat on $L$.
Otherwise each $B,C$ projection through $m_*$
would be constant by boundary bumping in a flat
rectangle, contradicting the initial bound on $k$.

In the remaining temporary alternative with
$A_*\in L$ the $AP$ support contains $L$ if the
$A$ projection is nonconstant. If $A$ is constant
and the support does not contain $L$, use first
the component through the terminal tuple in a
small closed neighborhood of $B=C=m_*$ in $V$.
Both $B,C$ stay on $L$ by flatness, and so does
$P=B+C-A$. Thus $P$ has finitely many choices and
is fixed there. The diagonal stays on $L$, impossible
with distinct $B,C$ on that same line. The component
remains at $B=C=m_*$, again contradicting boundary
bumping.

### 4. Parallel assignments

If $m_*$ lies in the $A$ projection, the two parallel
levels of $A,P$ coincide in the limit by collinearity.
In the temporary alternative with $A_*\in L$ this
holds also if the $A$ projection is nonconstant by
flatness at $A_0$. If $A$ is constant, the limiting
$B,C$ levels are the same line through $m_*$, which
must equal $L$ by flatness, giving the same result.
At each stage the level differences are constant
$$
                   2h\sin\theta,\qquad 2k\cos\theta
$$
with $\theta$ the angle of $e$ from the parallel
direction. Thus $\sin\theta\to0$ uniformly by
$h\ge\eta$, and $k\to0$ uniformly since the final
$k$ tends to zero. This contradicts $k\ge\kappa$
initially.

### 5. Stabilization of the obstruction

It remains that $m_*$ lies in the $A$ projection
for a conic assignment. The limiting $AP$ support
contains $A_*,m_*,P_*$, hence their line $L$.
Even on a cross the $A$ projection joins $m_*$
to $A_*$ along that line. By §3, $m_*$ is not
flat there.

After extraction the actual supports at these stages
contain the exact $L$. Otherwise on the interval
between $m_*$ and $A_*$ away from the at most two
limiting intersections with $L$, off-line positions
of $K$ approach every point. Use a flat rectangle
from C Theorem 5 and first exits between missing
levels as in C2. This gives approached inner intervals
arbitrarily close to $m_*$. The line must meet the
unit disk by A1. The inward extensions of these
approaches and their open triples give flatness at
$m_*$. Indeed if $m_*$ is farther outward than
the approaches, take them close enough that the
triple of an extension reaches it. This is a
contradiction.

We have actual zero-level $AP$ axes with one exactly
$L$. Their origins stay bounded by bounded positions on
both axes. Take $L$ horizontal and the limiting relative
center $m_*-o=(a_*,0)$, $a_*>0$ after reflection.
It is nonzero since the anchors themselves occur,
with $h_*=r\ge\eta$. A zero $BC$ pair cannot have
$k\to0$ there since a shift requires its center on
one of its assigned lines, neither horizontal.
Hence $p_j\ne0$ and (C) gives
$$
             p_j\to a_*^2,\qquad a^2-b^2\ge p_j
$$
throughout the connected sets for all late $j$.
Indeed $r^2>k^2$ at the end and equality is excluded.
Take $a>0$ throughout.

The horizontal assigned slot has abscissa $2a$
at the anchor and $a+h$ after a shift. This cannot
reach $m_*$ since $h\ge\eta$. Thus $A$ is the
vertical assigned slot and must undergo a standard
shift somewhere with
$$
             A=o+(a-h,0),\qquad a-h\to a_*,
                 \qquad a\ge a_*+\eta-o(1).                 \tag{3}
$$
Here $k^2=a^2-p_j$ is bounded below. A complementary
nonlinear track from $m_*$ to a $B,C$ position
at (3) has positive limiting length. Its support
stabilizes. Otherwise on a regular open interval
of its limiting nonlinear conic, avoiding the
limiting finite list of intersections, off-support
positions converge to every point. This violates
an ambient free subarc by C Theorem 4. We used
connectedness on a single branch and finite
intersection of distinct quadratics. Thus the
frame, origin and $p$ are fixed after extraction.
Only (3) with $a_*=\sqrt p$ remains. We will
block it by a fixed intermediate level in F1.

<a id="e1"></a>

## E1. Straight tracks and the tangent test

### 1. Long supports and projected crossings

For each $D$, only finitely many lines and nonlinear
rectangular hyperbolas carry connected tracks of $K$
from the closed disk of radius $D$ past one sufficiently
large fixed circle. Otherwise stop at that circle and
take limits of the tracks and normalized support
equations. A nonlinear subarc forces stabilization by
C Theorem 4 and finite intersection as in D4 §5.
In the line or cross case use a short interval in
the outer annulus beyond every approach by C1.
It exists by connectedness along the line or cross.
Away from the limiting intersections with the varying
supports, off-line positions approach every point.
A flat rectangle from C Theorem 5 gives an approach
as in C2, impossible.

Thus a line used for arbitrarily long opposite shifts
from bounded positions actually carries two opposite
terminal rays in $K$, after restricting to the fixed
choices. Each ray is isolated past a fixed bound.
Indeed exhaust by C Theorem 5 with the absolute bound
on exceptions. Beyond the last departure off-line
accumulation would give an approach. An inward wall
therefore supplies whole genuine traversals on compact
inner intervals in this terminal range.

We also use **projected crossings** inside a straight
interval supplied by one slot in a connected movement
of D2. On a strict inner interval with strictly monotone
radius above one, a single wall supplies its regular
positions. Indeed follow a crossing within this interval
by actual paths up to vanishing errors. The slot keeps
one petal. Above its first contact the regular positions
agree. Strictly below, an extension slot lies on one
of two separated walls and cannot switch between them.
Use the same wall across an intermediate first contact.
The argument also applies in successive limits on
fixed inner intervals.

For a continuous test $H$ strictly crossing zero along
this segment, suppose the zero is isolated locally
on the circle about the radial origin through the
crossing. Then there are genuine passages arbitrarily
near it with the two strict endpoint signs. Take
regular levels on opposite sides. In the limit of
shrinking the levels the intervening wall is near
a proper circular arc by T1. In an angular chart
choose a small interval about the zero with strict
constant signs on each side wall for sufficiently
small radial errors. Excursions outside it must
return through the same wall. Trim between opposite
strict signs inside the interval.

In particular on a horizontal at nonzero height $c$
relative to the radial origin, off its radial minimum,
one can cross abscissas $[x-w,x+w]$ with ordinate
errors at most $Cw$ for sufficiently small fixed $w$.
The angular derivative of abscissa is $-c$. Take
regular ends just outside the prescribed abscissas
and a chart interval of size $O(w/|c|)$, with factor
large relative to the radial errors, at most $3w$
between the ends. Thus $C$ depends just on a coordinate
bound and $|c|^{-1}$, though how small $w$ must be
may depend on the position.

### 2. A complete tangent

Two opposite rays from $(0,1)$ tangent to the unit
disk cannot both have the projected crossings of §1
at all nonzero abscissas. It suffices that one ray have them, with ordinary
horizontal traversals available off the finitely
many exceptional positions on the other ray.

Translate the line to height zero with the disk below.
At every height $-d$ just below it there are positions
on both sides with $\sqrt{2d-d^2}\le|x|\le B$ by
bounded interior. In any small open range of such
heights one can find two genuine passage limits, one
on each side in $|x|\le B+1$, crossing a common
subband. Indeed first exits from smaller bands as
in A3 give a strict crossing on each side, since
otherwise the horizontal traces fill a rectangle.
Work successively on smaller bands. The abscissa
windows can also be narrowed arbitrarily by trimming
at a height with no horizontal trace. Only countably
many heights are excluded by A1.

For abscissas $X>Z$ in the right and left windows at
a common height put $D=X-Z,\ u=\sqrt{D^2-d^2}$.
The two pairs of targets in (3) of A3 are
$$
                  (p,c)=(Z+u,X+u),\quad(Z-u,X-u).           \tag{1}
$$
The first pair is positive and the second negative
by the disk margin. In each bounded target range
avoid the finitely many departures and exceptions
to genuine traversal of C Theorem 5. Over a closed
interval avoiding them one **whole** genuine traversal
is available. Follow an inward wall from the farther
end, using flatness and radial monotonicity. Narrow
the two windows and band so each individual target
range contains at most one exceptional position.
Work inside the windows with room for both crossings.

**Horizontal rows.** There is no nontrivial horizontal
trace in either closed window at any inner height of
this band. Otherwise take a longest such trace at
one height over both windows, of length $w$, on the
right by reflection. Trim the left crossing to levels
approaching that height on either side. Its limiting
horizontal interval has length at most $w$, with
midpoint $Z_*$. On the positive choice in (1),
$p$ has derivative at least one in $X$ and $o(1)$
in $Z$, uniformly as the original range of $d$
shrinks since $D\ge2\sqrt{2d-d^2}$. The $c$ derivatives
are between $2$ and $2.01$ in $X$ and of absolute
value at most $1.01$ in $Z$. Choose $X_*$ in the
middle $90\%$ of the long trace with $c(X_*,Z_*)$
at distance $>.8w$ from the possible exception,
since its range has length at least $1.8w$.

Hold $P$ at $p(X_*,Z_*)$ as in C Appendix S §7.
On $[X_*-.04w,X_*+.04w]$ the target $p$ strictly
brackets this value for every allowed $Z$, and all
$c$ values stay in one interval of good positions.
Thus move $A$ on the long trace, $B$ on the sufficiently
trimmed left crossing, and $C$ on a whole genuine
traversal of this last interval. The three strict
face signs of (3) of A3 give a contradiction.

**A narrow crossing.** At each inner height there
is now a strict crossing arbitrarily close to a
point in each window. Indeed nested trimmings of
the retained crossing have a point limit since
there is no horizontal trace. For any such pair
at a common height, at least one target in **each**
choice (1) must be exceptional. Hold one point and
move the other through the height, using whole
horizontal traversals for both targets otherwise.
This conclusion still holds for *any* position
in the first window paired with a strict crossing
point in the second.

Fix two such crossing points $(X,-d),(Z,-d)$.
The preceding assertion forces a crossing in the
first window through height $-d$ with margins $v$
and abscissa error $O(\sqrt d\,v)$ for all sufficiently
small $v>0$. To see this, trim the two crossings to
the band $[-d-v,-d+v]$, converging to the stated
points. Pair every position of the first trimmed
trace with a strict crossing point in the second at
its height, using slightly more margin on the second.
The two exceptional target values for this pair are
also the corresponding target values at the fixed
points, for small enough $v$, by finiteness. The
derivative rows in $(X,Z)$ of the four targets tend
uniformly to
$$
                        (1,0),(2,-1),(-1,2),(0,1).
$$
Any pair from opposite choices is uniformly invertible,
also on averaging along a sufficiently short segment.
The height derivatives are $O(d/D)=O(\sqrt d)$.
Subtracting the two equations at the fixed and nearby
points proves the claimed error. For actual passages
allow arbitrarily small additional errors after
fixing $v$.

Finally choose the ray with all projected crossings,
say the positive one. Hold the left point and take
the two positive targets of (1) with abscissa
half-width $w$ and ordinate errors $\le Cw$ from §1,
$C\ge1$ uniform on the bounded ranges. Move the
right point with margin $v=4Cw$. In (3) of A3
the abscissa target derivatives in the heights
are $O(d/D)$ at the given data and the abscissa
derivatives are bounded. Hence the abscissa target
errors are $<w/2$, taking the original range of
$d$ sufficiently small and then $w$ small. These
three face signs give a genuine rhombus with fixed
positive diagonals, a contradiction. This last test
also works with a known moving graph of arbitrarily
small derivative in place of the narrow crossing.

### 3. The opposite ray in mixed geometry

In coordinates of a mixed frame with origin $o=(0,0)$,
suppose $K$ contains both germs of the right branch
of $X^2-Y^2=w^2,\ w>0$, at $(w,0)$, a vertical
germ of either sign at $o$, and a positive horizontal
interval from $o$. It cannot also supply the negative
horizontal ray by a connected length movement, allowing
ordinary genuine horizontal traversals instead on
terminal portions. Only the fixed ranges below are
needed.

If $(-w,0)$ is off the radial minimum take a small
nonzero $z$ on the vertical germ, $f=\sqrt{w^2+z^2}$.
Hold $(f,z)$ on the hyperbola. Use $(0,u)$ on the
vertical germ and contacts $X,Y$ near $(-w,0)$ and
$(f-w,0)$ respectively. Choose $z$ so the latter
point and $(0,z)$ have genuine traversals by C
Theorem 5. Midpoint and the substituted side test
are
$$
    Y_x=X_x+f,\quad u=z+X_y-Y_y,\quad
               X_x^2-X_y^2-w^2=2Y_y(z-X_y).
$$
The last left side changes sign along the ray at
$(-w,0)$ and has an isolated zero there on its
circle about the radial origin. Use the projected
crossing of §1, close enough to preserve the first
two face margins on small fixed traversals at $Y$
and $(0,z)$. At late indices the right side is
arbitrarily small, giving the third test. Errors
at the held contact and in the vertical abscissa
are harmless by the same substitution. The four
limiting positions are distinct. This test used
only the conic germ of the same sign as the
vertical germ.

At a radial minimum a movement through $(-w,0)$
requires tangency by D3 §1. At height $z$ on the
side toward the disk, arbitrarily close to zero,
hold a left-side position available by A3. Move
$(f,z)$ on a genuine hyperbola arc of abscissa
derivative $O(|z|/w)$, choosing $z$ in dense open
traversed intervals. Both leftward targets in (1)
are strictly left of the tangent point by the disk
margin. They have projected crossings with uniform
ordinate error factor for the fixed geometry. The
final test of §2 gives the same contradiction.
If the required position has a genuine horizontal
traversal the first argument applies directly.

<a id="e2"></a>

## E2. Rays from the disk

Consider the horizontal branch from $(p,c)$,
$p=\sqrt{1-c^2}$, heading right. Assume availability
as in E1 §1. At every inner abscissa there are
projected crossings or genuine horizontal traversals,
and individual walls supply ordinary portions at
regular levels. It suffices to have these properties
through $30(B+2)$ for the following inner tests,
where $B$ bounds the limiting interior.

### 1. Angular excursions

At $(b,c)$, $p<b\le10(B+2)$, no supplying wall can
have an angular excursion through that point toward
the disk's height range. This excludes either direction
for $|c|<1$. Indeed the angular crossing in the shell
gives a moving contact
$$
                   A=(X(y),y),\qquad X(y)=\sqrt{b^2+c^2-y^2}
$$
on the available side near $c$. At $y\ne c$ near
$c$ hold $(Z,y)$ on the opposite side with $-B\le Z<0$.
The horizontal targets are
$$
             p_0=Z+\sqrt{(X-Z)^2-(y-c)^2},\qquad
             q_0=X+p_0-Z.
$$
The first tends to $b$ but differs from it. For $c\ne0$
the displacement of $X$ is first order and the correction
quadratic. At $c=0$ both changes are negative. Thus $p_0$
has a genuine horizontal traversal for all sufficiently
close choices, by the finite exception bound. The
second target is at most $2b+B+1$.

For the remaining contact $C$ use the projected crossing
unless ordinary horizontal traversal already suffices.
Eliminate the ordinate of $A$ and the first target in
the exact circle and line data. Writing $v=y_C$, the
height equation gives $y_A=y+v-c$, hence
$$
 \begin{aligned}
   p(v)&=Z+\sqrt{(X(y+v-c)-Z)^2+(v-c)^2-(y-c)^2},\\
   H(C)&=x_C-X(y+v-c)-p(v)+Z.
 \end{aligned}
$$
At $v=c$ the derivative of the abscissa target for $C$
is
$$
       -\frac yX\left(1+\frac{X-Z}
                  {\sqrt{(X-Z)^2-(y-c)^2}}\right).
$$
For $c\ne0$ it tends to $-2c/b$, separated from the
slope $-c/q_0$ on the circle through the second target
since $q_0>b$ with slack. At $c=0$ it is nonzero for
the chosen $y$ while the circle slope vanishes.
Thus E1 §1 supplies a genuine crossing of $H$ arbitrarily
near the target. Fix the slack intervals for $A,P$
first. Keep the original height and first target
equations. On their joint zero set the last equation
differs from $H$ by uniformly vanishing errors.
Interpolate it to $H$ without boundary zeros. The
triangular system has odd degree by the three face
signs, a contradiction.

### 2. Consequences

For $0<|c|<1$ the branch is impossible if a common
limiting wall supplies the required regular positions.
The absence of angular excursions gives whole inner
traversals and A3 applies. At $c=0$ no approach
is possible even on an inner interval. Otherwise
extend back to the unit point by A1. On a small
window just to the right of one, (3) of A3 forbids
strict crossings of sufficiently small nonzero
heights. The approaches would yield infinitely
many parallel traces.

In particular these conclusions apply when a slot
from a varying marked member travels outward on
the same line as its retained approach, starting
at its end or inside. If the start of the motion
is above one, the same limiting petal supplies
both the inward segment to the unit start and the
outward motion. Its first contact is one, so one
wall suffices at every regular level. At a unit
start of the motion just use its outgoing part.
This works also in limits of increasing thresholds
by testing on fixed compact ranges.

### 3. Tangency at the approached line

Suppose both slots on a horizontal line can move
outward along their opposite rays. Put the center at
$(x,1)$, $x\ge0$, with initial positions $(x+h,1)$,
$(x-h,1)$, $h>0$. An approach from $(0,1)$ to at
least $d=x+h$ is impossible.

The flat strip $(-d,2d)$ supplies any missing
portions back to zero. In fact the other slot
supplies the full negative ray by its movement
if $x-h\ge0$. If $-d<x-h<0$, an inward wall from
slightly beyond that position stays horizontal to
the unit start. Thus E1 §2 applies. This works
also for $x=0$ if the approach extends beyond $h$.

It remains that $x=0,\ h=d$. If the segment
$[-d,0]$ at height one is present, its inner
traversals follow as in C2 and E1 §2 applies even
missing the crossing at $-d$. Otherwise use an
individual limiting wall supplying the negative
ray just beyond $-d$. In the dendrite of its
inward passage to the unit start take the arc
to $(-d,1)$. All positions of height one have
abscissa in $[-d,d]$. If any occurs to the right
of $-d$, the arc stays on the line from there to
the endpoint by flatness, and also back to the
unit point, giving the missing segment. Thus the
arc reaches $(-d,1)$ strictly from below, supplying
negative-side positions at every sufficiently near
height below one.

Use a rising window in $(d/10,d/5)$ of the approached
branch at heights tending to one from below. Choose
it small about $X$ with $2X+d$ avoiding the finitely
many horizontal exceptions, using the outgoing
positive movement from $d$. The approaching traces
are nonhorizontal for arbitrarily late choices by
A1. At an intermediate height hold a negative-side
position just found. Both targets, near $X$ and
$2X+d$, have genuine horizontal traversals with
slack. Apply (3) of A3, a contradiction.

<a id="e3"></a>

## E3. Long motions from an initial placement

In a record class with an initial representative call
the motion horizontal ($H$) if $h$ reaches $D/2$,
vertical ($V$) if $k$ reaches $D/2$. Both may occur.
Take $D$ sufficiently large compared with the initial
radius bound $B$, before choosing the still larger
high clipping and then the small thresholds. The
same tests work with $D/4$ as threshold for a single
motion. By E1 §1 these lines belong to finite lists
with opposite isolated terminal rays. In a fixed
orientation $e,Je$, the horizontal ordinate $Y$ or
vertical abscissa $t$ therefore belongs to a finite list.

Check consistency by taking $\eta\to0$,
$\lambda=o(\eta^2)$ and sufficiently small $\kappa$
after these. For D3 §3 incidences first check on
the compact sets at fixed $\eta,\lambda$, taking
$k\to0$, then on sufficiently small neighborhoods
by compactness. In using D2 paths take errors arbitrarily
small relative to the fixed margins including $\delta$.
The tests use labels and signs on fixed compact ranges.
If arbitrarily long motions are needed, failure for all
large $D$ gives the indicated intervals on every bounded
range in a further limit.

### 1. The natural lift

In an $H$ movement with $\inf h\to0$ necessarily
$$
                      t\to0,\qquad |Y|>1 .                  \tag{1}
$$
For $|Y|<1$ the disk blocks at least one motion,
for $|Y|>1$ neither position can cross the radial
minimum by D3 §1, and at equality E1 §2 applies
to the complete tangent, allowing one junction.
Interchange the roles for $V$ with $\inf k\to0$.

At $h=D/3$ the lift $D_{AP}$ in $H$ is the ordinary
argument of $P$ near $\pi$ minus that of $A$ near
zero. Compare at the lower radius by (1) of D2.
Both positions are on isolated terminal rays, and
their walls at all intervening levels stay there
with no excursion. This **natural lift** fixes
$D_{AP}$ throughout the class by continuation on
the two straight intervals. At $h\to0$ its sign
relative to $\pi$ is negative for $Y>1$ and positive
for $Y<-1$. For $V$ at $k\to0$ we have $Y\to0$,
and the natural $D_{BC}$ through $P$ tends to
$2\pi$ for $t>1$ and zero for $t<-1$.

### 2. A vertical class

At $k\to0$ this excludes the prescription $U$,
which requires $D_{BC}\to0$ and $t\ge0$. An
approached-line prescription is impossible too.
At fixed $\eta,\lambda$ on an exact incidence,
$m$ is flat on the horizontal, so a moving vertical
position cannot reach it.

If $h\to0$ and $Y>0$ in the limit, $D_{AP}$
tends to $2\pi$. Indeed if the short lift through
$B$ occurs and $k\to0$ there, (1) for $V$ is
violated. Otherwise $B$ is strictly higher. Use
D4 §1 with $A,P$ as the bracketing pair, using
just its path argument with the actual initial
visit. It puts $m$ on the $B$ track, again giving
$k\to0$ somewhere, or gives an initial $B$ farther
out on an approached branch through $m$. In this
last case the motion from that initial position
continues outward on this very line, since $Y>0$.
The nonzero secant case is impossible by E2 §2,
the radial case by the approach there, and tangency
by E2 §3 using the companion $C$ at the initial
length. Reflection gives the opposite result if
$Y<0$.

When $Y=0,\ |t|\le1$, the $h\to0$ face is
impossible. For $|t|<1$ it enters the disk, and
at equality both $B,C$ are higher unless $k\to0$.
Use the same argument on whichever belongs to the
short lift, allowing the center itself to be the
tangent point in E2 §3. No sign is claimed for
$Y=0,\ |t|>1$ except the prescribed $D_{AP}-\pi$
sign itself.

### 3. Approached lines in a horizontal class

For fixed $\eta,\lambda$ and $k\to0$ on an exact
incidence, the lift through $P$ higher by $\lambda$
is short. D4 §1 puts $m$ on the $P$ projection,
impossible by $h\ge\eta$, or gives an initial $P$
on an approached branch through $m$, farther out
on it. Its line is horizontal and the outward
movement from there gives the contradiction of E2
as in §2. Here $t\le0$ so in coordinates pointing
out along $P$ the center has nonnegative abscissa.
The tests need only the fixed large $D$ independently
of the small thresholds. The terminal rays supply
any required intervals beyond the motion itself.

### 4. The $U$ face in a horizontal class

At every such occurrence in the limit, $h\to0$
somewhere on the class, hence (1) applies and the
sign is the natural one in §1. We prove this now.

At $U$ we have $k\to0$, $D_{BC}\to0$, $|P|\le s$
in the limit. If $h_U=\lim h$ there is zero, use
§1 and the coincident angles of D3 §2. Otherwise
$$
                   0<h_U\le2t,\qquad t>0,\qquad s\ge1 .
$$
No $h\to0$ is now possible by (1). Reflect and
swap $B,C$ if necessary so $Y\ge0$.

If $Y=0$, then $k\to0$ uniformly on the class.
Otherwise at regular levels corresponding to a
positive inner interval of limiting $k$ the two
positions $B,C$ have equal radius and the negative
change $-2\arctan(k/t)$ by continuation from coincidence.
This violates order at those regular levels by
comparison on the two fixed actual petals, kept
on any strict inner range. Hence at high $h$ both
$A,P$ are strictly higher with the same short lift
through $P$. D4 §1 applies. Its temporary alternative
is impossible as in §3, since the initial $P$
continues left to the high end on the negative
side of the disk. The conclusion $h\to0$ somewhere
is also impossible.

Let $Y>0$. The complementary length cannot reach
$D/4$, since it would then give a long vertical
movement with $k\to0$, contrary to (1) for $V$.
Thus at $h\ge D/2$ the radius of $P$ exceeds
both $|B|,|C|$. Use the ordinary positive argument
$\alpha_P$ of $P$ and $\alpha_B,\alpha_C$ in
$(-\pi/2,\pi/2)$. Throughout the limit we have
$$
       D_{BP}=\alpha_P-\alpha_B+2\pi j,\qquad
       D_{PC}=\alpha_C-\alpha_P-2\pi j
$$
by continuation from $k\to0$, with the same integer
$j$. For $j<0$, $D_{BP}<0$ with slack. For $j\ge0$,
$D_{PC}<0$ with slack since $h$ is bounded below
and $\alpha_C\le\arg m$. Thus on approximating paths
from the high end, equality order at equal radii
forces $|P|>|B|$ for $j<0$ and $|P|>|C|$ for
$j\ge0$. In either case at the face
$$
                         |P|\to s,\qquad h_U=2t .
$$
Now $j>0$ would give $D_{PC}<-2\pi$ with slack at
the face, violating D3 (1).

For $j<0$ the strict actual inequalities at the face
are $|P|>|B|>|C|$, since $Y>0,k>0$ at fixed stages
and errors are arbitrarily small. D4 §1 needs only
these strict inequalities, even without a limiting
gap. It forces $m$ on the $P$ track or the temporary
alternative with $|P_0|>s$. The former is impossible,
and in the latter the initial $P_0$ has abscissa
$<-t$. It cannot be on one outward branch from
the disk together with $m$ of abscissa $t>0$.
For the incoming convention when $s=1$ and initial
radii tend to one use also the shrinking case in D2.

It remains that $j=0$. Denote the actual face radii
by $r_B,r_C,r_P$. Since $r_P>r_C$, the later wall
of the petal containing $P$ satisfies
$$
                         g_P(r_C)\le\arg C                   \tag{2}
$$
in the ordered lifts. The argument of $P$ throughout
the movement exceeds $\arg m$ with a fixed margin,
in exactly this lift. The right side tends to $\arg m$.
Consequently the path from the face to the initial
visit or to the high end cannot pass radius $r_C$.
Indeed at a first such passage the slot still belongs
to that actual petal and is bounded by $g_P(r_C)$,
even on a moving cap. Thus its petal is fixed.

The initial radius cannot have limit below $s$.
If it tends to $s$ and either the cut also tends
to $s$ or the marked members vary, (2) excludes
the initial position by D2. Use the incoming
convention for fixed members, and convergence of
the whole retained portion for varying members.
For varying members with initial radius of greater
limit, the retained branch is horizontal by flatness
at the initial position and the outgoing motion.
That position has abscissa $<-t$, so at the lower
radius $r_C$ the retained later wall tends to
$(-t,Y)$ on the negative branch. The angle there
is the ordinary one in $(0,\pi)$ by continuation
from the initial position along the retained straight
branch. It exceeds $\arg m$, contradicting (2).
Only a fixed marked member with first cut $b>s$
remains.

If $f_P(r_B)\ge\arg B$, the two inequalities force
a common position of the walls at $s$ by continuity
between $r_B,r_C$, impossible. In particular this
applies if $B$ is on another petal or on the earlier
wall. Otherwise $B$ is earlier in the same petal
on its later wall. The extension cut stays at least
the initial cut tending to $b>s$, so a cap at these
face radii is impossible. Then $P$ is on this same
later wall.

Continue to the high end. Both slots must cross
any sufficiently near regular level in $(s,b)$
on this wall. For $P$ this follows from its high
radius, the cap bound and no unit visit. While
both are on the later wall $B$ is no lower than
$P$, so cannot leave via the unit circle, and to
leave across the cap must first cross the chosen
level. Their actual order is strict since errors
are much smaller than the fixed length cutoffs.
But $B$ there has abscissa tending to $t$, whereas
$P$ has abscissa bounded strictly below $t$ throughout.
At a regular level of one wall this is impossible,
proving the claim.

<a id="e4"></a>

## E4. Standard shifts to the high circle

Fix an anchor bound $\Lambda$, then $R$ sufficiently
large relative to it and the inner constants. Call a
movement **admissible** if it is the full preimage
of a compact connected set of record classes in one
geometry with the following properties from D2.

* Every class contains its anchor record and all
  representatives are anchors or standard shifts.
* Principal occurrences are dense.
* There is an initial occurrence, with all anchor
  radii throughout the movement at most $\Lambda$.

A high endpoint is a class in such a movement admitting
a standard shift to radius $R$. Keep the designated
motion of that pair only, meaning the representatives
along the shift from the anchor with complementary
length unchanged. We treat a horizontal shift, cycling
the pairs first for the vertical analogue. Use the
compact closures of these eligible data at fixed
cutoffs, keeping axis, assignment, anchors and primary
motion. At a limit allow all available lengths on
this standard motion in the class. We justify possible
extra identifications in F3.

### 1. The short complementary length

Suppose $k\to0$ at horizontal high endpoints, allowing
$\eta$ to shrink or stay fixed. We claim
$$
                    t\to0,\qquad |Y|>1 .                    \tag{1}
$$
In conic coordinates about $o$ with first axis along
the motion, up to reflection and interchanging slots,
the primary anchors and center are
$$
       o+(2a,0),\quad o+(0,2b),\quad m=o+(a,b),
                    \qquad h_*^2=a^2+b^2 .
$$
The complementary pair is on $x^2-y^2=p$. At the
endpoint $b=0$, take $a>0$ there, and $k^2=a^2-p$
including a fan. Pass to limits also of frames and
bounded origins. Write $w$ for the limiting endpoint
$a$. If $w=0$ the anchor already has $h\to0$,
giving (1) by E3 §1 with the larger bounded and
high thresholds. Otherwise $p\to w^2>0$ and
throughout the late movements
$$
 a>0,\qquad p=(a^2-b^2)\left(1-\frac{k^2}{a^2+b^2}\right),
                    \qquad a^2-b^2\ge p                    \tag{2}
$$
by connectedness and the barrier $h_*^2>k^2$.
The complementary length cannot shift, and for
$b\ne0$ neither can the primary length.

At the high visit the complementary positions tend
to $m_*=o+(w,0)$ with both primary positions strictly
higher in radius. Use their short lift in one of
the two orders and D4 §1. Either $m_*$ belongs
to the intervening primary projection, or it is
on an approached branch with that slot's initial
position farther out. In the latter case flatness
at the initial position forces a segment of the
approached line on the two primary axes. Only the
horizontal one contains $m_*\ne o$. Thus $m_*$
is flat on this horizontal. Both complementary
projections are constant at $m_*$ by finite
intersection and boundary bumping as in D4 §3.

Whenever both complementary projections are constant
at $m_*$, all limiting centers and primary axes are
fixed by (2) and the anchor formulas. The primary
slots move on the two horizontal half-lines from
$m_*$. In the approached alternative the initial
outward slot continues along the outward ray, the
case of E2 §§2–3 with its initial companion present.
For the common-petal requirement use the approximating
paths of D2. A unit encounter on this outward
half-line requires $m_*$ on the circle and $h\to0$,
impossible by the disk or E1 §2 on the complete
tangent. Thus the same petal is available, giving
the contradiction of E2. In the other alternative
$h\to0$ somewhere. Both opposite rays from $m_*$
are supplied beyond the required test ranges, so
(1) follows as in E3 §1. For projected crossings
and radial minima use D2 on the whole connected
movement, whose limiting primary positions all
lie on this one line.

### 2. Nonconstant complementary projections

Now at least one complementary projection is nonconstant.
The temporary alternative was just excluded, so a
primary slot reaches $o+(w,0)$ in the limit. Its
horizontal anchor abscissa is $2a\ge2w$, so it must
use a standard shift from center $(a,0)$ relative to
$o$, with
$$
                          a\ge w,\quad h=a-w.
$$
At equality this is a shift to zero. In every case
the segment from $o$ to $o+(w,0)$ lies in $K$.
The high shift supplies the negative ray from $o$
with projected crossings away from its radial minimum
and unit circle. Take $R$ large enough for all tests
of E1, which use just ranges depending on $\Lambda,B$.

The complementary support stabilizes by D4 §5
using a free nonlinear subarc, so take the frame
and support fixed. A vertical germ occurs at $o$.
The vertical anchor track contains $o$ and another
position by principal density on a fixed late
movement. Indeed a principal vertical position
cannot be the intersection with the horizontal
interval at $o$. The right hyperbola at $(w,0)$
supplies a germ of the same sign as some vertical
germ. If $b$ has a nonzero limit somewhere, the
vertical anchor track reaches $2b$ and one of the
complementary positions reaches at least $b$ in
that sense. If $b\to0$ uniformly the nonconstant
complementary pair supplies both germs. This uses
connectedness along the single right branch by
(2). In particular a shifted visit with $a>w$
supplies both germs.

E1 §3 now applies. Off the radial minimum it uses
just the matching germ. At the minimum only $a=w$
needs attention, since otherwise both germs suffice.
For $a=w$ the shift down to zero also gives the
interval $[0,2w]$ relative to $o$. The high shift
gives all the rest including passage across the
minimum on the negative part. This requires tangency,
where E1 §2 applies using the complete projected
crossings on the left and ordinary traversals except
at finitely many positions on the right. This proves (1).

### 3. Consequences for prescribed signs

A horizontal designated motion with prescribed
$h\to0$ gives (1) directly with natural sign as in
E3 §1. A $U$ prescription has $k\to0$ so (1)
holds by §§1–2. At that prescription $|P|\le|m|$
in the limit, hence $h\to0$ there too, giving the
same sign by the coincident angles. A prescription
on an approached line is impossible by (1) and
$|Y|\le1$ on the exact incidence.

For a vertical shift the $k\to0$ prescriptions
are excluded by the natural lift and flatness as
in E3 §2. An $h\to0$ sign requires $Y\to0$ and
$|t|>1$ by (1) with primary pair vertical.

For horizontal signs the visit with $h\to0$ is
on that very motion, so both primary labels cover
the required intervals from there to the high ends.
All these statements hold for the compact closures
specified above. Indeed approximate high visits
at fixed cutoffs before taking the successive limits.
Even for a new primary length available only in
a limiting class, (1) for small complementary length
uses just the initial and high visits.

<a id="e5"></a>

## E5. Signing the long motions

Work at fixed positive cutoffs with the following
compact pieces of the record quotient.

* Take horizontal and vertical classes with initial
  representatives as in E3 and add the respective
  high endpoint classes of E4 with their compact
  closures. For the initial classes respect every
  D3 prescription. For the others require the
  prescriptions on the designated motions. Identify
  the two types only at classes with initial visits,
  called bridges. Within one type always identify
  at the same record class.
* We also allow repeated arrivals of one type at
  the separator of F2. These identifications occur
  only in orientations with no perpendicular long
  line and preserve $m,e$, anchor positions and
  angular changes. For vertical arrivals they also
  preserve the positions, lifts and codes of $A,P$
  throughout the class. The relation is closed.

We claim that the prescribed signs extend to clopen
signs on this union, reversed by two steps. It
suffices to check consistency on connected components.
The directions $e$ belong to a finite list by E1 §1.
Choose one of $e,-e$ in each pair and work separately
on each orientation. In this orientation there are
fixed finite lists of horizontal and vertical lines
carrying opposite terminal rays.

Recall the conclusions of E3–4 in successive limits
of small cutoffs. A prescribed horizontal sign requires
$t\to0,\ |Y|>1$ with a visit $h\to0$, and is negative
for $Y>1$, positive for $Y<-1$. A prescribed vertical
sign occurs at $h\to0$, and is positive for $Y>0$,
negative for $Y<0$, with $Y=0$ possible only if
$|t|>1$. It is the sign of $D_{AP}-\pi$ there.
The codes used below are those of D2, constant on
compact connected parts where the slot stays above
one. At fixed mesh they are locally constant after
division by the radial excess.

### 1. Offsets

If there is a horizontal line on these lists and
at least two vertical lines, all vertical abscissas
lie in $[-1,1]$. Take two $l,u$. Use their upward
terminal traversals near height $T$ for the middle
slots and hold $P$ at $(u,2T)$. Take a bounded input
$A=(x,y)$ from a horizontal terminal ray. Requiring
each middle point to be equidistant from $A,P$
prescribes at its abscissa $\xi$ the ordinate
$$
        (y+2T)/2-\frac{u-x}{2T-y}\big(\xi-(x+u)/2\big).
$$
The horizontal midpoint discrepancy for the pair
is $x-l$. If $|l|>1$, choose $x$ beyond $l$ on
that side and follow $A$ down its actual wall to
its unit start. It stays bounded. Take $T$ large
after the input range and use isolated terminal
traversals on the true curves, with arbitrarily
small absolute errors. The abscissa discrepancy
changes sign with slack, and the two bisectors
have strict height tests throughout. A zero gives
full midpoint equality since the discrepancy is
perpendicular to $P-A$. The middle separation tends
to at least $|u-l|$, contradicting collapse. Exchange
the lines.

### 2. Horizontal components

On a given horizontal line at $|Y|>1$ the codes of
$A,P$ are constant on connected components since
these slots stay above one. All prescribed horizontal
signs agree there. For sufficiently small cutoffs
a component with a prescription cannot reach a vertical
piece.

Indeed in a contrary sequence suppose $Y>1$ by
reflection. From a visit with $t\to0,h\to0$ the
two slots continue out to their opposite far rays.
Thus the two limiting labels supply the opposite
horizontal positions at regular radii just above
$Y$. These are distinct petals, since at common
far regular levels the two walls of each already
agree. In angular order from $A$ to $P$ their
supplying angles enclose an interval shrinking to
zero as the radius decreases to $Y$.

At a bridge use its actual initial representative.
Its $B$ slot is strictly higher than $Y$ with
fixed slack. Its coordinates are $(t,Y+k_0)$
with $t$ in a finite list. For $t=0$ the movement
of $C$ to the negative end requires $k_0\ge Y+1$
by the disk. Moreover $B$ is on a third petal
between the two horizontal ones. Its ordinate
stays at least $Y$ along the vertical continuation,
which gives a different regular position on common
far levels. The order from $A$ through $B$ to $P$
is fixed by the initial occurrence and preserved
between these petals. Only the two horizontal
labels have to be common along the component.

Both walls of the third petal are therefore squeezed
to $(0,Y)$ at $Y$, strictly below its initial
radius. This is impossible for a fixed marked
member. A varying marked member gives an approached
line flat there, impossible since the horizontal
interval through that position would force this
line to be horizontal, missing the unit disk.

We will also need the high visits of $A$ on horizontal
motions with $|Y|\le1$. If two such visits in one
class have different codes, there is a unit encounter
between them on approximating paths. Take the first
and last encounters, following the respective petals
from them to the high visits. This supplies two
limiting labels each containing on one wall the
positive horizontal branch from its unit start to
the chosen high range, by E1 §1. Even at a tangency
one can use the positive outgoing interval from
the tangent point. For $0<|Y|<1$ this is impossible
by E2 §§1–2. The three remaining heights are
treated in §5.

### 3. Vertical pieces with $|t|\le1$

Use the integer
$$
 n=(D_{AP}-\alpha_P+\alpha_A)/(2\pi),\qquad
 \alpha_A=\arg A\in(-\pi,\pi),\quad
 \alpha_P=\arg P\in(0,2\pi).
$$
These branches are continuous by the disk condition
and positive lengths. On a prescribed positive
vertical sign $n=1$, on a negative one $n=-1$
for sufficiently small cutoffs. Indeed the limiting
$Y$ is nonzero by E3–4 and we have the corresponding
branch of $D_{AP}$. At a bridge $n=0$ by the
natural high horizontal lift. Thus signed vertical
pieces do not meet horizontal ones. Extend the integer
by zero on horizontal pieces for clopen separation,
using §1 if both types occur.

### 4. Vertical pieces with $|t|>1$

When a horizontal piece occurs there is only one
vertical abscissa $X$ by §1. Otherwise treat each
such abscissa separately. Arrange $X>1$ by shift
or reflection. First assume the following on a
connected component. All vertical representatives
have $A$ on one limiting petal pair. This is
automatic without horizontal links since $x_A>X$.
We address the general case in §5.

On vertical classes $P$ is the reflection of $A$
across $x=X$. At every horizontal link use a common
high pair
$$
                       (X+H_0,Y),(X-H_0,Y)
$$
with natural $D_{AP}$ near $\pi$. Use the initial
representative and full high interval at each
bridge to choose the same $H_0$ there. Whenever
a bridge occurs $X\le B$, so arrange $W=X+H_0$
well inside the isolated terminal ranges. Every
horizontal height occurring on a component meeting
the vertical part has a bridge, since otherwise
all horizontal classes of that height give a disjoint
clopen piece by the finite list.

Keep over vertical classes their connected representative
sets and over purely horizontal classes just this
common pair with its lift. At a bridge that pair
is already in the connected projection. This gives
a compact connected image in $(A,D_{AP})$, since
the union over the component is compact with connected
fibers. Repeated vertical arrivals preserve these data.

The compact portion of the limiting petal pair in use,
taken up through a common regular level above first
contact or its finite tip, is a dendrite by T1 and
T4. Its two walls are dendrites meeting in a connected
set. In the projected subtree, $x_A\ge X$ and $A$
avoids $(2X,0)$ by the disk for the reflected $P$.
Both arguments therefore have real lifts on the subtree.
Their difference and the connected $D_{AP}$ differ
by one constant multiple of $2\pi$.

Suppose opposite prescriptions occur for arbitrarily
small cutoffs. Take limits of these compact connected
projections with their common bounded clipping and
limiting petal, extending above first contact as
needed. At the resulting positions $(X,Y_+)$,
$(X,Y_-)$ with $Y_+\ge0,\ Y_-\le0$, the lifts
are $2\pi$ and zero respectively. Equality of the
positions is impossible. Otherwise take the simple
arc in the subtree from the upper to the lower point
and close just to the left of $x=X$ by a vertical
return with short horizontal connectors. This Jordan
circuit has winding zero or $-1$ about $(2X,0)$
since the left edge goes upward. It misses the
origin with winding zero. Reflection reverses the
first winding, and on shrinking the return to $x=X$
the two argument changes there agree. Hence the
change of $D_{AP}$ along the arc is zero or $+2\pi$,
a contradiction.

### 5. When high labels change

For each $Y=0,1,-1$ on the horizontal list let
$\mathcal L_Y$ be the closed set of limiting codes
supplying the whole positive horizontal interval from
its unit start to $W$ on one wall. The three sets
are disjoint, since the two walls agree at common
far regular levels. Identify the codes within each
set. The quotient is still zero-dimensional by
clopen separation.

Use the resulting value at high representatives of
$A$, allowing all abscissas at least $W$ with slack
available past it. It is well-defined on each horizontal
class by §2. Over the vertical pieces use the value
of the code of $A$, unchanged in each class since
$x_A>X$. The two values agree at bridges. The combined
value is continuous by compactness and agreement at
identifications, so constant on the component.

If the value is a single code, §4 applies. Otherwise
it is one $\mathcal L_Y$. Every bridge has that
height, by comparing on an interval just before
$W$ at common far regular radii. Consequently so
does every horizontal part of the component by
the bridge observation of §4. If there are no
links the original code was already constant.

Each prescribed vertical class in such a component
reaches a bridge in its own vertical component.
Otherwise clopen separation from the compact bridge
set makes that component a component of the union.
On each of these vertical components separately use
§4 with its one limiting label. In the small-cutoff
limit each gives a projected subtree reaching $(W,Y)$
with its natural lift, in a petal supplying the whole
specified horizontal interval.

At $Y=0$ a positive prescription at $(X,Y_+)$
cannot join to $(W,0)$ there. The joining arc
cannot meet the horizontal interval over $[X,2X]$
since the unique arc from such a point to $(W,0)$
would pass through $(2X,0)$. Thus $Y_+>0$ and
the reflection along the arc has argument in
$(0,2\pi)$, approaching $\pi$ at the high pair.
The argument of $A$ stays in $(-\pi/2,\pi/2)$.
From the initial lift $2\pi$ one obtains $3\pi$
instead of the required $\pi$. Reflect for the
negative prescription.

At $Y=1$, among all limiting petal pairs supplying
the tangent interval **at most one** can have a
connected subset in $x\ge X$ joining $(W,1)$ to
a point below height one. To see this, take two
distinct such pairs. At common regular radii
$1<r<\sqrt{W^2+1}$ their supplying walls have
angle $\tau(r)=\arcsin(1/r)$. Normalize their lifts
so that they agree at these positions. This is
consistent throughout by the continuous branch
and T1, since a change of turn would give a full
turn in a shell. Put the two in real order with
their gap tending to zero, using simultaneous
realization. In particular the earlier wall $F$
of the later petal supplies the tangent positions
itself, by the order between the two supplying
walls if needed.

At each inner position of the branch in the required
range, $F$ has no excursion below $\tau$ by E2 §1.
For this test the second target is on the same
available ray, with its isolated terminal continuation
if necessary. Use the test up to the start of the
isolated range, taking $W$ sufficiently large.
The other wall cannot reach $\tau+2\pi$ in its
fiber there. Such a meeting would be of the wrapped
type, impossible by T4. Thus no positions of this
petal can accumulate from below on the tangent in
$x\ge X$. Indeed a nearby angle strictly below
$\tau$ in the local lift forces the earlier wall
below it in the corresponding fiber by order, an
excluded excursion. Approaching at the other end
of the lift gives the excluded wrapped meeting by
closedness. Beyond the inner range the ray is
locally isolated in $K$. The assertion follows
by connectedness or by using the unique joining arc.

Yet any subtree from a signed position to $(W,1)$
must go below height one. The negative end already
does. If the positive projection stayed above or
on the line, the ordinary upper arguments of $A$
and its reflection could not take a lift of $2\pi$
at the initial end to the natural high lift. Thus
both signed subtrees belong to the same limiting
petal dendrite. They meet at $(W,1)$ with identical
angular data. Apply §4 to their union, and reflect
for $Y=-1$. This proves consistency.

<a id="f1"></a>

## F1. Blocking a fixed mixed geometry

Use $D$ as in E3, a larger generic $\Lambda$ as in
F2, and eventually a still larger $R$. Only admissible
movements of E4 with **initial anchor** radii bounded
by $D$ are needed. In particular an axial pair gives
$|o|\le\sqrt2D$ by its two perpendicular axes.

In the fixed obstruction from D4 §5, $AP$ is axial
and $BC$ lies on $x^2-y^2=w^2$, $w>0$. There is a
vertical germ at $o$ by principal density as in E4,
a positive horizontal interval from $o$, and both
germs of the right hyperbola at $(w,0)$. Indeed at
(3) of D4, $a\ge w+\eta$ in the limit, $k^2=a^2-w^2$
and the nonlinear positions joined to $(w,0)$ have
opposite nonzero ordinates. The shift to $a-h\to w$
gives the horizontal interval. E1 §3 therefore
applies if a negative horizontal ray is supplied.

Use an increasing exhaustion by finite lists of these
possible geometries and branches closed under two steps.
For each choose
$$
              \eta<d_g<\min(2\eta,\sqrt{\eta^2+2w\eta}).
$$
Use the compact slice of anchor classes with
$$
           a>|b|,\qquad k=d_g,\qquad
                    \max|\text{anchor slot}|\le\Lambda .
$$
Indeed $a^2-b^2\ge w^2$ here. One may require the
anchors to be present as records. This slice meets
any sequence giving the fixed obstruction for arbitrarily
small $\delta$ with $\eta$ fixed. The connected anchors
span lengths from $k\to0$ to at least
$\sqrt{\eta^2+2w\eta}$ in the limit and satisfy
(2) of E4.

Take $d_g$ off the countable exceptional lengths
for nonstandard motions and pairwise assignment
intersections by B V §4 and D1, using the enlarged
list of F2. Thus only $h$ can move. Since
$h_*=\sqrt{a^2+b^2}>k>\eta$, a sign at $h=\eta$
can occur only at a standard shift with
$$
                       b=0,\qquad a=\sqrt{w^2+d_g^2}.
$$
On each connected component of the slice all such
signs agree. The two axial anchor positions move
on their respective lines missing the open disk,
so admit continuous real arguments. The difference
$D_{AP}$ at the anchor differs from the difference
of arguments by a fixed multiple of $2\pi$. Indeed
anchor angular changes are unique at fixed lengths
in each record class and continuous by compactness.
At repeated shifts with the displayed center all
these data are identical, hence so are the lifts
at $h=\eta$ by continuation. All $k$ prescriptions
are disjoint since $\kappa<\eta$. Different assignments
give disjoint compact slices and two steps change the
ordered assignment on the axes. Thus clopen separation
gives compatible signs.

No slice class can be a high endpoint, since its
only possible long motion is horizontal from $o$,
giving E1 §3. The test needs the position $(-w,0)$
inside the movement and traversal through any radial
minimum encountered. At tangency take the final windows
using the bounded disk-side contacts. All these inner
ranges fit well within the high threshold by the
anchor bound. Nor can the slice meet an initial class
with long motion of E3. There the center is bounded by
$B$ and the line belongs to the fixed finite list of
E3. The origin $o$ lies on it as the vertical slot
at the anchor, and is bounded independently of $D$.
Indeed the transverse vertical germ is impossible on
the isolated terminal rays. Thus $a,w$ are bounded
too, and sufficiently large $D$ gives the same
opposite-ray test. Finally F2 §2 excludes the slice
at the separator independently of face signs.

<a id="f2"></a>

## F2. The anchor separator

Take $D\gg B$, then $\Lambda\gg D$ and $R\gg\Lambda$.
For admissible movements of E4 with initial anchor
radii at most $D$ take all classes at which the
maximum anchor radius equals $\Lambda$, including
the compact limits below. Call this the separator.
If a zero continuum reaches the bound from an initial
anchor within $D$, take the component through the
start of the closed part up to the bound. It reaches
the bound by boundary bumping and still has dense
principal occurrences by D1–2.

### 1. Assignments and compactness

Enlarge the countable assignments to include formal
complementary zero levels in any frame determined
by a listed nonlinear support, assigning two distinct
lines in either order. Add frames determined by fixed
straight supports and their intersections as needed.
Individual intervals need not be present for such
formal assignments. Choose $\Lambda$ off the countable
exceptional maximum anchor radii for nonstandard
motions and pairwise assignment intersections, using
B V §4 and D1 on the enlarged list. Do this on the
whole exhaustion independently of cutoffs, using
all positive lengths. A connected length identification
at fixed cutoffs remains one with those restrictions
removed.

**Variation of anchors.** At fixed positive cutoffs
take connected compact movements with the anchors
retained in their graphs. Suppose the supports converge
to lines, crosses or nonlinear conics and the connected
limit reaches two disjoint compact sets of record
classes. At least three limiting anchor slots vary.
Indeed two fixed opposite positions fix center and
frame. The fiber in $Y'$ there is zero-dimensional
since in $Y_0$ it is a component space of the product
of compact length sets, and the remaining map is light.
Two fixed adjacent positions instead constrain both
others to circles with the fixed side length, meeting
their respective limiting supports only finitely.

Choose $L$ large enough that only finitely many
supports have a connected track from the disk of
radius $D$ to radius $L$, by E1 §1. Call separator
slots reaching that radius far. At least two are
far by midpoint. If just two, they are opposite
for $\Lambda$ sufficiently large, since two adjacent
bounded slots would bound the side length. With
three far slots the assignment is on a finite list
since three supports determine the fourth up to
finite choices.

With two far slots the center is bounded by $L$.
In a parallel assignment fix the far levels, which
are distinct. At fixed positive cutoffs the other
two have only finitely many choices. Otherwise pass
to a limit of connected anchor movements from the
initial bound to the separator, keeping the two
far levels and limiting shorter levels. The two
level differences up to sign are
$$
                      2l_1\sin\theta,\quad 2l_2\cos\theta
$$
for lengths $l_1,l_2$ with the far pair first and
angle $\theta$ of its direction from the parallel
lines. The second difference stays away from zero,
since $l_2$ is bounded below and at the separator
$l_1$ is large compared with the first difference,
bounded by $2D$. The two endpoint sets in the
variation observation are disjoint even in the
limit. A fixed frame and center determine both
lengths by these differences. Thus a shorter slot
spans intervals of length bounded below, stabilizing
its line along a subsequence by A1 and C Theorem 5.
Midpoint fixes the other.

In a conic assignment the two far opposite slots
cannot use perpendicular lines at large radius
with bounded center, since their common origin
is bounded by $\sqrt2D$ from the initial anchor.
Thus one fixed nonlinear support carries them,
fixing frame and origin. Again one shorter slot
varies in the limit. Indeed if both were fixed,
their center and frame leave just finitely many
placements on the far conic and one line. The
remaining level is bounded by the initial anchors.
Unless it tends to zero, it stabilizes along a
subsequence by the nontrivial limiting track and
C Theorem 4 as in D4 §5.

In the zero limit take $AP$ far on $2xy=q\ne0$.
Its chord direction is near a coordinate axis by
the asymptotes and bounded midpoint. The limiting
$B,C$ on $x^2-y^2=0$ use distinct lines and neither
is at the origin, since their direction is near
an axis and their length bounded below. No standard
shift is possible in this case.

Thus the compact closure at fixed cutoffs is covered
by countably many compact assignment sets with their
anchors present in the record class. Take for each
assignment the classes there with a corresponding
anchor at the separator. The sets are disjoint by
choice of $\Lambda$, so each component uses one
assignment by Sierpiński's theorem. Its anchor is
unique and continuous.

### 2. Both lengths stay positive at the separator

For sufficiently large $\Lambda$, neither length can
be arbitrarily small there as the cutoffs shrink,
even at shifted representatives. Otherwise use
arbitrarily large $\Lambda$ with lengths tending
to zero. Choose all errors arbitrarily small at
each fixed clipping first. By genericity only
standard shifts are possible. Interchange the pairs
so $h\to0$, taking the short lift through $B$ or $C$.

Suppose first centers remain bounded. Then $B,C$
diverge, with fixed supports from the finite list,
and do not shift. Indeed a zero pair cannot have
unbounded anchor length with bounded center and
origin, the latter bounded by the initial anchor.
Thus use two fixed distinct parallel levels or one
fixed nonlinear support.

D4 §1 puts the limiting center on one of these far
supports. Here is the compactness detail. The small
end positions and bracketing levels stay bounded.
Follow the higher slot by approximating paths from
the initial visit or the last unit visit up to those
levels. On each bounded range it lies in the limit
on the fixed support. The angular inequalities at
the two levels use only their short difference and
therefore still force the limiting position on that
support. In the temporary alternative its initial
position is flat on the approached line through the
center. Since it moves nontrivially on the fixed
support, that support must equal the approached line.
This also covers initial radii tending to one by
D2. A shifted representative is joined to its anchor
within the same class.

Between distinct parallel levels the center lies
strictly between them, impossible. On the fixed
nonlinear conic the two far positions with bounded
sum diverge on opposite ends of the same asymptote.
The limiting center belongs to that asymptote,
which is disjoint from the conic.

Suppose instead centers diverge. At least three
slots are far and we have a fixed assignment by §1.
Distinct parallel levels exclude a short $h$.
In conic coordinates $m-o=(a,b)$, $r=|m-o|$,
use (C) of D4. At a short anchor $ab=O(1)$ as
$r\to\infty$. At a standard shift decreasing $h$
the center is on a coordinate axis. In both cases
$e$ approaches an axis, $k_*/r\to1$, there is no
standard shift of the other pair, and both $|B|,|C|$
are asymptotic to $\sqrt2 r$. Thus both are strictly
higher than $A,P$.

The slot between the small pair in their short
lift passes arbitrarily near the center **in units
of $r$**. Indeed its initial radius is bounded and
a crossing between the bracketing radii uses the
two angular bounds of D4 §1. The lift is short in
one order by the shell bound in scaled units.
But every position of that slot throughout is on
$x^2-y^2=p$, including possible earlier standard
shifts of a zero pair. After division by $r$
this stays away from the center, a contradiction.

These arguments apply also at the stated closure
points. In the only new zero level of §1 no new
standard shift is possible. For assignments on
fixed lists, retain the connected movements and
initial visits by compactness, still with the slot
projections on their prescribed supports. One can
take lengths and errors small enough at each fixed
$\Lambda$ before passing to larger $\Lambda$.
This proves the required exclusion, including
disjointness from D3 and the slices $d_g<2\eta$
for $\eta$ sufficiently small.

### 3. Signs on components

No separator class is initial. Its center would
be bounded by $B$ and the only possible shift
would have a zero pair with origin bounded by
$\sqrt2D$ from the initial anchor of the movement.
Its anchor length is then at most $B+\sqrt2D$,
too small for $\Lambda$.

No separator component meets its two-step translate.
Ordered parallel levels or the distinct axes of
a zero pair exclude this. For two nonlinear supports,
$\sin(2\arg e)\ne0$ in their frame since $q\ne0$,
including at $m=o$ by substitution. Thus $e$
cannot pass to $-e$. It remains to show that
all meetings with the long movements are consistent
on each component.

### 4. Repeated arrivals at a standard shift

A separator class meeting a high endpoint must use
a standard shift from its very separator anchor,
since $\Lambda$ was generic and $R\gg\Lambda$.
Cycle the pairs if necessary and use the horizontal
convention of E4 with $a>0$ at the shift. Both
$|o|$ and $|p|$ are bounded in terms of $D$.
The relative pairs there are
$$
                 (0,0),(2a,0),\qquad
                       (a,\pm\sqrt{a^2-p}).
$$
Here $a\sim\Lambda/2$. Along any such sequence
with $\Lambda\to\infty$ the initial movements
supply the two oblique terminal directions at
angles $\pm\pi/4$ from the positive horizontal.
Indeed the three far supports can be taken fixed
by §1. Their connected tracks from bounded initial
positions to the far slots give entire terminal
intervals of lines or fixed nonlinear hyperbolas
in $K$. The horizontal line already carries both
terminal rays by E1 §1.

There cannot also be a vertical terminal direction.
We give the test explicitly. Three directions of
unequal consecutive gaps in a strict semicircle,
put at $0,\alpha,\beta$ with $0<\alpha<\beta/2$
by reflection, give
$$
 \begin{aligned}
      P&=(\cot\alpha,1),\quad C=(\cot\beta,1),\\
      w&=\cot\alpha-\cot\beta>\csc\beta,\\
      A&=(\cot\beta+\sqrt{w^2-1},0),\quad B=A+(w,0).
 \end{aligned}
$$
All are strictly on the respective rays. Holding
$P$, midpoint fixes the second ordinate of $C$
and $B_x-A_x$, and the side equation has derivative
$2\sqrt{w^2-1}$ in $A_x$ up to sign. Dilations vary
all four positions with nonzero derivatives. This
test persists on scaled inner arcs of the asymptotic
supports, which converge in $C^1$ to the rays.
By the implicit function theorem and C Theorems 4–5,
choose one dilation parameter in the intersection
of the four dense open sets giving genuine traversals.
This contradicts collapse. Use the negative oblique,
positive horizontal and upward vertical, or reflect
for a downward vertical. Thus for all sufficiently
large $\Lambda$ such a separator component precludes
every perpendicular long line in that orientation.

The vertical anchor slot $(0,2b)$ stays bounded
on that component as $\Lambda$ increases. Otherwise
connected tracks from $o$ on this fixed axis give
an additional vertical ray. The two complementary
slots therefore stay far out with the same oblique
signs. Indeed to reach bounded $a$ the component
must pass through $a=\Lambda/10$, where (C) gives
$k\sim a$ and all positions below $\Lambda$.
Thus $a$ stays large positive. At every return
to a high shift $b=0$ and $|o+(2a,0)|=\Lambda$
fixes $a$ uniquely there. Hence $m,e$ and anchor
lengths are the same on every such repetition.

All angular changes at these repeated anchor positions
agree. Each slot moves on one connected part of
its support missing the open disk, with a continuous
real argument. Use uniqueness at fixed lengths
and connectedness as in F1. The two far oblique
labels are unchanged since their radii stay above
one. In particular at vertical returns these are
the $A,P$ labels, and this pair and its lift remain
unchanged throughout the class since nonstandard
motions are excluded. These are exactly the
identifications allowed in E5.

Take the compact metrizable zero-dimensional component
quotient of the separator. On the long pieces identify
arrivals above the same point of this quotient, a
closed relation. E5 gives consistent signs, defining
a signing on the compact part of the component quotient
met by those pieces. Extend it equivariantly over
the rest by clopen separation, since the involution
is free by §3.

<a id="f3"></a>

## F3. Separating conflicts at high endpoints

All arguments here use fixed positive cutoffs. The
issue is an identification at a high endpoint not
witnessed by its designated motion. We preserve the
assignment locally near such conflicts.

### 1. Compact prescriptions

Write $I\subset Y'$ for classes with an initial visit.
The following compact signs will all be kept.

* $U_0$ consists of the D3 face signs, including
  the whole prescribed part of the small-$k$ band.
* $H_0,V_0$ are the long parts of $I$ with threshold
  $D/2$ on the respective lengths as in E3.
* Take the separator of F2 including its limits,
  and the finite stage of slices in F1.

Also take $S_H,S_V$, the projected compact closures
of the respective high endpoint data of E4 with
initial anchor bound $D$ and all anchor radii
at most $\Lambda$. The zero pair fixes both axes
through an origin bounded from the initial anchor.
The complementary level is likewise bounded, with
zero limit allowed. At the shift a complementary
zero limit uses distinct lines since its midpoint
lies on a primary axis at distance at least the
fixed length cutoff from the origin and the chord
is perpendicular to that axis. All these high shifts
use one of finitely many fixed lines by E1 §1.

Apply E5 to $H_0\cup S_H$ and $V_0\cup S_V$,
identifying the two types at $I$ and using the
separator identifications. In $I$ respect every
face sign. On the added parts require the signs
witnessed by a representative with the designated
anchor lengths or a standard shift from that anchor.
These are compact requirements, using the same
$m,e$ and the closed conditions on lengths and
anchors. In $I$ any such high endpoint is already
in the corresponding long part. Extend over the
separator by F2 and the mixed slices by F1.
This gives compatible signs on the permanent
sets in the bullets.

Let $E$ be the compact set of conflicts of
$S_H,S_V$ with each other or with $U_0$. It
misses $I$, the separator and the slices. A conflict
with $U_0$ requires a representative whose lengths
are neither the designated anchor lengths nor a
standard shift. If $E$ is empty keep all signs.
Otherwise we will omit some high endpoint signs
off $I$, protecting the boundary of the omission.

### 2. Countability near conflicts

Choose an invariant compact neighborhood $L$ of
$E$ missing $I$, the separator and the slices.
For each defining admissible movement with high
endpoint in $L$ keep its assignment data. Their
**compact closure is countable**. Indeed along
a convergent sequence also take limits of the
compact connected movements with their anchors
retained. The limit reaches both $I,L$. Its four
slots lie on the limiting supports, allowing
a cross for an unassigned complementary zero limit.
By the variation observation of F2 §1 at least
three vary, so one complementary slot varies.
A nonlinear limiting support carries an actual
interval, fixing frame and origin up to finitely
many choices. At a cross some line carries an
interval. It makes angle $\pi/4$ with the fixed
primary line, fixing the origin by intersection.
These are countable choices by D1. This also
accounts for formal zero assignments with one
axis determined from the other.

Thus $E$ is zero-dimensional. Conflicts between
types fix $m,e$ up to finitely many choices by
the long lines. Use the zero-dimensional fibers
there from F2. For conflicts with $U_0$ there
are at most countably many physical classes with
nonstandard motion per assignment by B V §4,
and their fibers in $Y'$ are zero-dimensional.
Apply closed sum to the intersections with these
compact fibers. All closure points are accounted
for since $E$ is interior to $L$.

### 3. Retaining assignments

On each such movement keep each class $y$ with
its high endpoint assignment data $\chi$, including
primary type, ordered zero pair, origin, frame
and complementary level. Take positive horizontal
direction in the conic frame along the primary
shift axis toward the nonorigin primary anchor,
and vertical by rotation. With relative center
$(a,b)$ keep only
$$
            a\ge\tfrac12\min(\eta,\delta),\qquad
                         |b|\le a/4 .                       \tag{1}
$$
Take the compact closure $T$ of the pairs $(y,\chi)$
with projection $\pi:T\to Y'$. All defining high
endpoints are strictly inside (1). On $T$ the
anchors remain continuous and present in their
classes. The primary slots are $(2a,0),(0,2b)$ in
the fixed order, with complementary length given
by
$$
                 k_*^2=(a^2+b^2)(1-p/(a^2-b^2))
$$
after cycling pairs for vertical type. At zero level
the complementary slots are on distinct lines by
(1), since we stay away from $|a|=|b|$. Thus
every point of $T$ is an ordinary assigned anchor,
allowing the listed formal zero levels.

The projection has countable fibers. Different
lifts can occur only over the countably many
pairwise physical assignment intersections. Indeed
the ordered assignment and positions determine
the data in (1). Even in a fan the primary type
is determined since by (C) the first diagonal
direction is within $\arctan(1/4)$ modulo reversal
of its direction at the high shift. For different
primary types the reference directions differ by
at least $\pi/4$, more than twice this tolerance.
Switching active axes of one pair gives $\pi/2$,
and reversal on the same line would make $a<0$.

Let $J_0\subset Y'$ consist of all fibers above
those countable physical intersections and above
the classes with nonstandard motion relative to
any of the lifted assignments. It is zero-dimensional
by closed sum. On $\pi(T)\setminus J_0$ the lift
is unique and all representatives have the lifted
anchor lengths or a standard shift from them.

In $T$ keep the compact limits of signed high
endpoints in $L$, with their signs. Also prescribe
$U_0$ whenever witnessed at the lifted anchor
lengths or a standard shift thereof. The prescriptions
are compact and agree where they meet by §1.
Inside $L$ every projected high endpoint sign has
a corresponding lift in these sets.

### 4. Protecting the boundary

The compact space $\pi^{-1}(E)$ is zero-dimensional
by §2 and the countable compact fibers of $\pi$.
In it take disjoint clopen neighborhoods of the
positive and negative lifted high signs, interchanged
by shift, avoiding the boundary of (1) and any
opposite lifted face signs. Use the remainder as
a third clopen part. Extend these to equivariant
relatively open neighborhoods in $T$ with disjoint
closures and the same avoidances. By compactness
there is an invariant open neighborhood $N$ of
$E$ in $Y'$, with closure interior to $L$, such
that $\pi^{-1}(\overline N)$ is partitioned by
these three neighborhoods into clopen parts.
All lifted high prescriptions there have the
indicated color.

We may also require $\partial N\cap J_0=\varnothing$.
Indeed $E\cup J_0$ is zero-dimensional by closed sum.
In it take a clopen set containing $E$ inside a
smaller neighborhood whose closure lies in the
previous $N$. Use the open set of points closer
to this clopen set than to its relative complement
enlarged by the outside of the smaller neighborhood.
Its boundary misses $E\cup J_0$. Take the union
with its translate.

Keep the permanent signs and those on
$(S_H\cup S_V)\setminus N$. On $\partial N$ add
the projections of the two signed clopen parts
of $\pi^{-1}(\overline N)$. These are consistent
equivariant compact prescriptions. All original
conflicts lie inside $N$, and on its boundary
uniqueness and standard motions outside $J_0$
ensure that even a face prescription is witnessed
by the lifted lengths whenever it occurs.

An admissible zero movement from $I$ cannot reach
an omitted high endpoint in $N$. Lift that movement
with its own $\chi$ on (1). At the endpoint it is
in a signed part. The component through it staying
in $\overline N$ and (1) reaches one of the two
boundaries by boundary bumping since $I$ is outside.
But the lift stays in the same signed clopen part.
Thus it cannot reach the boundary of (1), and the
sign on $\partial N$ prevents a zero there too.

<a id="f4"></a>

## F4. Degree transfer to genuine contacts

To make the quantifiers explicit, proceed in this
order.

1. Choose the long threshold $D$ large relative to
   $B$ for E3 and F1. Then take a large generic
   $\Lambda$ as in F2 and a still larger clipping
   radius $R$ of C1 as required in E4. All homotopies
   now lie in a fixed disk. Take the D2 records.
2. Choose $\eta>0$ sufficiently small for D3, E3–5
   and F2. Then take $\lambda$ sufficiently small
   relative to $\eta^2$, the compact collection of
   incidences with the margins for D3, and a small
   displacement $z$ off those lines. Use sufficiently
   narrow compact neighborhoods and a sufficiently
   small band edge $\kappa<\eta$ fixed independently
   of $\delta$. The small-face contradiction arguments
   work as $\eta\to0,\lambda=o(\eta^2)$ with the
   lesser thresholds taken sufficiently small after
   these. The incidence tests use compactness at
   fixed $\eta,\lambda$.
3. Exhaust the countable mixed possibilities of F1
   by finite lists, choosing $d_g$ when each first
   occurs. Take $0<\delta_j<\kappa$ tending to zero.
   At each stage use the F3 signs and choose a generic
   scalar on the quotient of D2. No agreement across
   stages is needed.

No component of its compact zero set meeting the
initial classes $I$ can have a representative at
radius $R$. A single class with that property is
already signed by E3 and F3. Otherwise the component
has one geometry with all anchors present and only
standard shifts. At the initial class both lengths
stay below $D/2$ throughout the class by the same
signs, so its anchor radii are below $D$. An
anchor at $\Lambda$ is excluded by F2. Thus the
component is admissible and any visit at $R$ is
a high standard motion, prevented by F3.

Nor can such components meet $k=\delta_j$ for
arbitrarily late stages. D4 gives on a subsequence
only its fixed mixed obstruction (3). Its F1 slice
is included at every sufficiently late stage of
this subsequence, impossible. The boundary $h=\eta$
is already signed. Fix a sufficiently late stage.

In the compact zero set use a clopen subset to
separate its initial part from classes meeting
either length boundary or having a slot at radius
$R$. This is possible by the component exclusions.
Make it invariant under two steps and take its full
preimage in the records. Use a small invariant open
neighborhood in the ambient compact record box
separating this part with its closure from the rest
of the zeros, with frontier free of limiting zeros.
Extend the scalar by Tietze and antisymmetrization.

On actual curves use the four ordered parameters,
the strict positive orientation and length bounds,
and the chosen open neighborhood. Use the midpoint
vector $A+P-B-C$, the scalar $(A-P)\cdot(B-C)$
and the extended odd scalar. The first three equations
are invariant under two steps. The last gives the
sign line on the free two-step quotient. Take the
mod-two degree there, equivalently the local zero
count by transverse approximation of this rank-four
bundle. There are no boundary zeros for sufficiently
late indices by compactness of the augmented records.
The length bounds prevent adjacent coincidence and
orientation degeneration at a rhombus. All initial
zeros belong to the neighborhood by the same compactness.

D3 gives odd initial degree. Thus each sufficiently
late clipped contour has a zero in the neighborhood.
No vertex can be on an artificial cap since its radius
would be $R$, excluded by compactness. We have four
genuine vertices with both half-lengths bounded below
by the fixed positive cutoffs, contradicting collapse.
This proves the uniform theorem for finite strict lists.

<a id="g"></a>

## G. Countably many excursions and nonstrict radii

Normalize again to the unit disk and orient positively.
The circle itself is covered by taking $c\le2$.
We approximate every other case of the theorem by
finite strict lists.

### Base intervals

Suppose first there are at least two unit contacts.
An open excursion has distinct ends $a,b$ in that
order. Exactly one closure by a circular arc encloses
a domain missing the open disk, since the two windings
about zero differ by one and each is zero or $\pm1$.
Call this domain the lens and its closing arc the
base interval.

The rest of $\Gamma$ with $a,b$ deleted misses the
closed lens. Indeed the intersection with the closed
lens is relatively open as well as closed in this
open remainder. At an inner point of the base a
small neighborhood on the exterior side of the
circle belongs to the lens, and the remainder
cannot meet the excursion. If the whole remainder
were in the closed lens, the open disk would be
joined to infinity off $\Gamma$. This is impossible.

Crossing the base from the disk shows that the lens
lies inside the domain of $\Gamma$. Its excursion
therefore has positive boundary orientation, so the
base runs positively from $a$ to $b$ in circle order.
The lifted angle change on the excursion equals this
length since the lens has zero winding about zero.
Open base intervals are distinct components of the
circle minus the contacts, by orientation and injectivity.
The open lenses are disjoint as well. Their boundaries
meet only at possible common ends, and each interior
has points close to its own base away from the other's
closure.

Replacing each excursion by its base gives a continuous
injection from the parameter circle to the unit circle,
hence onto. Indeed only finitely many excursions have
diameter above any fixed positive threshold by uniform
continuity and disjoint parameter intervals. On a
shrinking excursion the lift change is small as well,
so its base shrinks to its ends. This also proves
continuity at accumulation points. For a single unit
contact use one excursion with base of length $2\pi$,
the total lifted change by orientation.

### Strict approximation

On each excursion use the two nondecreasing halves
up to the ends of its maximum interval of radius
$T>1$, reversing the second half. Use the lifts from
the original excursion, thus starting at the two
ends of the lifted base. At every $1<r<T$ for **any**
visits on the two halves, the second angle minus the
first lies in $(0,2\pi)$. On compact inner bands
the space of pairs is connected by its interval-product
fibers and no multiple of $2\pi$ can occur. Use the
starting values for distinct ends. For a single
contact the starting difference is $2\pi$, but
the other limit at $T$ is the change on a simple
circular arc or zero, of absolute value less than
$2\pi$. This also shows that the maximum arc is
positive or just a point.

At a level with unique visits, the positive angular
interval between them, except for its ends, lies in
the open lens in the multiple-contact case. This
holds just above one by the base description and
persists by orientation at the outgoing crossing.
Equivalently, at each intervening level the two
fibers are disjoint compact arcs, leaving nonempty
open intervals in both gaps. Each gap can be followed
across that level at a fixed angle by compactness,
so lens membership cannot change. Thus at common
regular levels the different excursions give disjoint
closed angular intervals. Only countably many levels
are excluded by constant radial stretches.

Keep growing finite lists including all excursions
of diameter at least an error tending to zero.
Discarded excursions and their bases are uniformly
close to their ends. For each finite list choose
a common regular starting level $r>1$ close to one
and individual regular upper cuts $T'<T$ close
to the maxima. The starting intervals have strict
gaps. Their ends converge in cyclic order to the
original ends, and the intervening arcs at $r$
approximate the remaining base. A zero limiting
gap is a unit contact. The parts below $r$ lie
uniformly near their ends. For a single contact
the new gap shrinks to it.

On each trimmed arm replace its radius by a convex
combination with a strictly increasing affine radius
in its outward parameter, fixing both endpoint
radii. Give the affine term arbitrarily small positive
weight and keep the angles. Compact disjointness
of the finitely many trimmed arms persists. Close
each pair over its positive angular interval at $T'$
with radius rising strictly to a slightly higher tip
at the angular midpoint and falling strictly back to
$T'$. These closings approach the corresponding
maximum arcs as $T'\uparrow T$ and the radial
excess decreases to zero. They miss all other
retained excursions by compact separation at the
distinct maxima, and miss their own trimmed arms
except at the intended ends by radius. Choose the
levels first and then the perturbations.

With the intervening arcs at $r$ this is a strict
finite example. The order persists at all common
levels by continuity and disjointness. Angular changes
give winding one, so the open disk of radius $r$
is enclosed. These boundaries converge to $\Gamma$
in Hausdorff distance. Take rhombi on them of area
at least $c r^2-o(1)$ and pass to a subsequence
of their four vertices. The limit has area at least
$c$, hence four distinct contacts on $\Gamma$.
Scaling proves the theorem.
