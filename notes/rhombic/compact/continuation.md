# Continuing rhombi through cuts

[Weak rhombic Big Peg](../README.md) · Compact limits · Research draft

The [appendix on local order](#local-order) treats a topological consequence of a midpoint chart. The local order conjecture remains open.

Suppose Jordan curves converge in Hausdorff distance to $K$ and the
supremal area $M$ of inscribed rhombi tends to zero. This note
collects lemmas used for four moving positions. The main issue is the
order of the limits. A degree test can first give a **connected set**
of placements with at least one position at a cut, with no continuous
choice of the four positions as a fifth parameter varies. Only later
can the mesh shrink and the cut disappear.

* §1 gives the topological rule for passing from degree to connected
  sets. §2 specifies what information survives the two limits.
* §3 allows one to work **at a single diagonal direction** even when
  the set of placements at that direction is disconnected. §§4–5 give
  exact stabilization, the consequence of omitting one pair of cuts
  and a result for two independent meshes.
* §6 uses two genuine midpoint tests to cover a neighborhood by four
  Lipschitz graphs. It is independent of every other section.
* §7 turns the two-mesh result into an order theorem and a
  connectedness test on an end face.

The hypotheses concerning cuts come from
[EP, Part III](exceptional-positions.md),
[C, Appendix W](compact.md) and
[G](straight-traversals.md) in the straight traversal note.
The abstract arguments and §6 need none of the conclusions of those
notes.

<a id="bridge"></a>

## 1. Separation, bridges and the sign test

Use compact Hausdorff spaces at a fixed stage. A continuum means a
nonempty compact connected set. We use two standard consequences of
compactness. Components are intersections of clopen neighborhoods, so
two disjoint closed sets missing each other's components can be given
continuous opposite signs. More precisely this works if no component
meets both sets. Also a component of a proper closed part of a
continuum meets the relative boundary of that part. Both follow by
taking finite subcovers after clopen separation.

Here are two useful forms of the same argument.

1. If a continuum meets the interiors of two disjoint compact
  neighborhoods, a continuum outside their interiors meets both
  neighborhoods. Otherwise apply clopen separation outside the
  interiors and paste with the two prescribed signs inside. In
  particular one can span a closed interval of values of a real
  function by a subcontinuum with values confined to the interval.
  For endpoint equalities apply the same argument with slightly
  smaller intervals and take a compact limit.
2. Suppose $H_j$ are continua with continuous projections into a
  common compact metric space. Let $T_j\subset H_j$ be nonempty
  compact sets with projected Hausdorff limit $T$. A **bridge** is a
  Hausdorff limit of projected subcontinua of $H_j$ missing $T_j$,
  along any subsequence. Let $D$ be a compact set containing $T$.
  Suppose whenever two points of $T$ belong to a bridge they lie in
  the same component of $D$. Then $T$ lies in one component of $D$.

Indeed otherwise split $D$ by a clopen partition separating points of
$T$. Take shrinking disjoint closed neighborhoods of the two
resulting pieces of $T$, shrinking slowly enough to cover the
projections of $T_j$ by their interiors. Apply 1 to their inverse
images and take a limit. The bridge meets both pieces, a
contradiction. We can include extra marked witnesses in $T_j$. When
retaining coordinates of these witnesses it suffices to approach them
to any required positive accuracy at each step, by further shrinking
neighborhoods at that step on their side of the partition.

### A sign obstruction

Consider a system whose first equations give compact spaces of roots
at stages $j$, with the same convention on projections. Suppose all
limit points of projected roots belong to $R$, a compact space with
closed degeneracy set $D_0$. Assume that on each compact set away
from $D_0$, late roots have positive area bounded below. A **link**
is a connected limit of projections of positive continua of roots,
with a positive lower bound required only separately on each
approximating continuum. Subsequences and singletons are allowed.
This family is compact by diagonal selection.

Give opposite prescriptions on two disjoint compact sets $R_+,R_-$
whose union covers $D_0$ and the required boundary roots. In
applications an odd degree would force a zero of any additional real
test preserving the prescribed signs, even if the test is first
chosen on the compact space of recorded roots and then extended. In
particular suppose that, for all sufficiently small fixed closed
neighborhoods of the prescriptions and all sufficiently late stages,
a continuous sign on the roots agreeing on the preimages of the
neighborhoods is impossible.

**Sign lemma.** A link meets both prescriptions.

Use shrinking disjoint closed neighborhoods covering the
prescriptions by their interiors. Outside the interiors all roots
have area bounded below at late stages for each fixed neighborhood
choice. Some component there must meet both closed neighborhoods,
since otherwise the signs extend by clopen separation. Let the
neighborhoods shrink and the stages increase. The desired link
follows.

If the degeneracies have yet to be colored, suppose every link
containing a positive member meets $D_0$ in at most one point. Then
either a link connects the two prescribed boundary signs, or two
links from the opposite boundary signs meet a common component of
$D_0$. A boundary degeneracy itself counts as a point connection.
Indeed mark in $D_0$ everything reached by links from each boundary
sign, including direct contacts. The marks are compact. Unless the
indicated conclusion holds, give them their signs by clopen
separation in $D_0$. A link inside $D_0$ now has only one sign. A
link reaching positive area cannot join opposite signs either, by the
one-point property and the markings. This contradicts the sign lemma.

### Cyclic form

For four slots in cyclic order with the gaps retained, let $s$ be the
shift by one. Suppose all data respect this action and the
prescriptions change sign under $s$. The same proof works for signs
changing under $s$, provided no component outside the interiors is
invariant under an odd shift. In the compact zero-dimensional
component space first quotient by $s^2$. This quotient is still
zero-dimensional by taking invariant clopen neighborhoods. On it $s$
is a free involution. Opposite prescribed compact sets interchanged
by the involution have disjoint interchanged clopen neighborhoods. On
the remaining part take a finite cover by clopens missing their
mates. The partition generated by these and their mates consists of
disjoint pairs, which can be signed arbitrarily in opposite ways.
Pull back. Extensions of real tests can be averaged with alternating
signs.

At a fixed stage in G, invariance of a connected positive family
under an odd cyclic shift is impossible. On one principal assignment
each position would be on every support. The common intersection is
empty or finite, and a constant ordered tuple cannot be invariant. In
a network an actual moving mirror would be carried to one with its
directed diagonal rotated by a quarter turn. All moving mirrors have
the same directed diagonal. The same argument applies to a tangent
node carrying a gate in each of two slots, by the incidence assertion
of G §6.

The sign lemma separates the topological argument from the degree
calculation. In using it one must check that boundary interpolation
is allowed, that the test extends to the actual domains, and that
positivity away from the signed neighborhoods gives a genuine rhombus
or a forbidden root at the first limit. The next section describes
the latter transfer.

## 2. What survives the cuts

Hereafter take the locally connected compact case of W with the
protected disk, except where indicated. Use the same original
polygons throughout. Write $C_{n,i}$ for the stage circuits, $i$ the
polygon index and $n$ the stage. Their pieces are genuine paths
except for a bounded number at each stage of joins shrinking to the
prescribed gates. Use G choices on **every finite union** of the gate
lists by W §1, retaining residual sections on the countably many
remaining products at each choice.

At first hold the stages fixed. Different slots may use different
stages, with the same $i$, when we impose no order between them on
the original polygon. Use EP III §§2–3 on every slot of every root of
the first equations, retaining plane positions, relevant parameters
and component membership records. These equations are
$$
       A+P=B+C,\qquad (P-A)\cdot(B-C)=0 .
$$
Additional constraints are allowed. We include the zeros of both
diagonals when taking closed root sets unless the test already keeps
a diagonal nonzero.

* Every positive first-limit root uses a gate in an eligible slot.
  Otherwise it is approached by positive actual roots with all slots
  genuine, contradicting collapse.
* Every subcontinuum of the first-limit data projects in each slot to
  the limiting image of one contiguous passage at that stage. This is
  the component membership assertion of EP, applied on the full
  parameter path even if the particular test restricts it. In
  particular it gives a finite chain of traces as required by G.
  Compact connected positive subsets with area bounded below
  therefore obey G.
* Continuous signs on these roots can be extended as real tests to
  the compact product of the data. By compactness as in EP III §2,
  nonvanishing on the roots and strict protections on closed
  prescribed sets transfer to the actual problems for a set of $i$ in
  the common ultrafilter. One can prescribe signs on whole small
  closed neighborhoods before the extension when the prescriptions on
  those neighborhoods agree with the root signs. In degree arguments
  it is enough to protect all boundary roots and any degeneracies
  through the homotopy.

For the second limit discard the records, retain the
finite-dimensional data and let the stages tend to infinity. The
plane positions are now the values at the limiting times on the same
continuous walk $f$, by W §6. Over fixed positions, time choices are
totally disconnected since $f$ has no pauses. With cyclic gaps there
are at most finitely many choices once the times are fixed.

### Two finiteness statements

Every nonconstant time interval contains an open interval of unique
visits to a free Lipschitz graph arc, by C Theorems 5–6 and W §6.
Also disjoint closed time intervals have totally disconnected common
image. Indeed any common nontrivial continuum would contain such a
free arc. On an interval on a line, a branch of a hyperbola or two
crossing lines the walk is injective. Any return in one of these
trees would repeat a subarc. Here and below one can lift a connected
projection on one of these supports to this time interval by the
continuous inverse.

For each $\delta>0$ only finitely many lines and irreducible conics
occur as the supports of **whole** slot projections of diameter at
least $\delta$ in the first limit across late stages. This follows
from W §5 and the contiguous passage property. For a slot on $f$
directly it follows by a common parameter subinterval and finite
intersection of different supports. Also only finitely many straight
segments of $K$ of length at least $\delta$ occur as maximal
segments. Otherwise take a limit containing an interval, then an
interior position with a neighborhood in $K$ on that line by C
Theorem 5. The lines are eventually identical, leaving only finitely
many disjoint component intervals of that size in a bounded set.

Here is a useful consequence for **single assignments** in G. If a
second limit has positive area somewhere and varying plane tuple,
each moving slot that was confined to one support fixes that support
on a subsequence. At least three slots vary. Indeed two fixed
opposite positions would put the other two on one common line,
impossible since their fixed supports are distinct lines or
nonlinear. If just one of the other two moved the midpoint equation
would fail. Two fixed adjacent positions put the next on a circle
meeting its support in finitely many points. To use this argument
when both fixed positions are only fixed in the limit, note that at
the positive member they are distinct and the supports of the moving
slots have already stabilized. In particular the two **opposite**
moving lines in one pair, when present, are distinct because after
extraction both are the very lines of the assignments before taking
the limit.

The stabilized supports and one positive tuple give the assignment.
In the parallel case take the last height by midpoint. A nonlinear
support fixes a frame up to finitely many choices, and one moving
slot of the other pair fixes its level. In a fan two opposed
perpendicular supports determine the origin. For a zero level pass to
fixed choices of the two lines. This reasoning also applies when the
stages are held fixed and there are finitely many possible supports
of large projections there.

<a id="alignment"></a>

## 3. Staying in one direction

In the network alternatives of G write $e=(P-A)/|P-A|$ on the
mirrors. Call $S$ the set of members of the family with this same
directed diagonal, **including** members of the principal parts. G
gives a finite list of axes parallel to $e$ or to $Je$, where $J$ is
a quarter turn. The center of every member of $S$ lies on one of
them. A moving connected part missing $S$ stays on one attached
assignment by G §6.

**Interpolation lemma.** At a fixed stage with a positive lower bound
on both lengths, the plane tuples of $S$ lie in a continuum of rhombi
with the same direction $e$, the same orientation and centers still
on the finite union of axes. Each plane position stays in its
individual slot projection of the original family. The half-lengths
and both center coordinates in this frame stay between their
respective extremes on $S$.

There is also a limiting form. Let the stages tend to infinity with
the lower bounds uniform, and pass to limits of the directions and
the compact sets $S$ projected to positions and times. Keep the times
of any slots tending to the walk in closed parameter intervals. The
resulting marked set is in one continuum with the same conclusions,
using the limiting direction and the projected slot intervals. For
the center restriction one can use any closed limit of the unions of
axes in a large closed ball. In particular if all the marked $AP$
lines agree in the limit, one can retain that line throughout. One
can retain weak time orders between slots on the same passage. A time
interval with marked ends at the same time can be kept a singleton.

Neither statement asserts that the new continuum is contained in the
old one. It is the four **individual** projections that are preserved
as bounds.

### Proof

Apply §1, part 2, with $S$ as marks, taking a constant sequence for
the fixed-stage statement. Use for $D$ all tuples satisfying the
conclusions in the product of the allowed slot projections. For the
limiting form impose the bounds given by the marked times on each
interval as well. Consider a bridge with two marked witnesses. We
show they can be joined in $D$. If its entire plane tuple is constant
there is nothing to prove, since retained limiting time intervals
with constant position are singletons.

Otherwise the approximating continua missing the marks move in plane
positions and hence each uses one assignment with a zero pair aligned
with a designated axis of the list. Rotate labels as necessary and
use coordinates on the two lines of that pair,
$$
                  A=(2a,0),\qquad P=(0,2b).
$$
Here axes in the plane have bounded origins since they meet
orthogonally and each contains a bounded slot position. Pass to
convergent frames with fixed conventions. In the limit the other pair
lies on $x^2-y^2=p$, possibly with $p=0$. For half-lengths $h,k$ of
these respective pairs the identity is
$$
            h^2=a^2+b^2,\qquad
            p=(a^2-b^2)(1-k^2/h^2).
$$
It follows directly by writing the other pair as
$(a,b)\pm (k/h)(b,a)$.

At the two witnesses one of $a,b$ vanishes and the other equals $h$
times the same sign. This is alignment with the assigned axis and the
prescribed direction. Interpolate $h$ between its two values. Keep
that sign and zero coordinate and take $k>0$ from the identity. Thus
$k^2$ differs from $h^2$ by a constant, so both lengths stay between
the end values. The center moves linearly on the assigned axis. This
proves all assertions on the center.

Each slot stays in its connected position projection on the bridge.
For the first pair this is linear interpolation on lines. For the
other pair each position has strictly monotone projection on the axis
when $h$ varies. It travels on its conic branch along the unique
simple arc between its ends. Even when the limiting level vanishes
the same statement holds on the cross, a tree. The projected time of
each retained slot on the bridge varies in an interval on that
support, so §2 gives a continuous inverse, and the interpolated time
stays between its end values. Distinct positions prevent any
specified order from reversing. This constructs the desired path. The
bridge principle now proves the lemma. $\square$

When applying this argument to a projected Hausdorff limit of the
whole families, the marked set means the limit of the **exact**
direction sets. It need not contain every member with the limiting
direction. An extra witness elsewhere can always be joined to the
marked set by a limiting part on one assignment, or is itself in the
marked limit. Indeed use its component outside a shrinking open
neighborhood of the exact direction set at each stage. It reaches the
boundary. One can use any prescribed accuracy in the data when
shrinking those neighborhoods.

### A separator with extra restrictions

A convenient variant is to assign two signs to the exact direction
sets and additional distinguished witnesses. Suppose these are
uniformly separated in the projected data. Assume every limiting part
on one assignment reached between opposite signs is impossible when
either witness is distinguished. It suffices then to exclude opposite
signs on the **interpolations** above. This follows immediately from
the same separation outside the signed neighborhoods. It needs no
restrictions on the number of attached assignments. One can check
additional constraints just on those interpolations.

<a id="exact"></a>

## 4. Exact directions at positive scale

In each of a sequence of networks $H_j$ let $e_j$ be the directed
$AP$ direction on the mirrors. All stages in use tend to infinity.
Take a connected limit $H$ in plane positions and times, and suppose
$e_j\to e$. Assume $H$ contains a positive member and has nonconstant
plane tuple. Here the lower bound on area in $H_j$ may tend to zero.

**Stabilization.** Eventually $e_j=e$.

Suppose otherwise and pass to pairwise distinct directions even
modulo quarter turns. No continua on single aligned assignments can
retain positive plane diameter along this subsequence. One moving
projection of definite size fixes its support by §2. A line in a zero
pair fixes finitely many alignments, as does any nonlinear conic.

Every positive member of $H$ therefore has direction $e$. Otherwise
take a small closed ball in plane tuples about that member, with
directions separated from $e$ and with positive area throughout. At
late stages the component through an approaching member reaches the
sphere, taking the ball small enough to miss some other limiting
tuple. This contradicts the preceding observation by G §6.

Take a nonconstant subcontinuum of $H$ entirely at positive area by
the same ball argument. Among all such continua choose one with the
fewest varying slots. For every varying slot, a dense open set in
this continuum has that slot in a free graph patch of one of two
kinds, straight or containing no straight subarc. Indeed every
nonempty relatively open part contains a nontrivial subcontinuum. By
the time fibers in §2 and minimality all the designated slots move on
it. Each of their time intervals gives a free patch, and one can
shrink it to one of the two kinds.

Use a simultaneous hit and small position neighborhoods within those
patches. No designated slot can now move in a neighborhood along a
line parallel to $e_j$ or $Je_j$ for large $j$. Nor can it be a gate
on such a listed line, by the gate choices of G. Take components
reaching a small fixed sphere in these neighborhoods at late stages.

If at least three slots are designated, this rules out every moving
one-gate part there. Indeed a moving mirror has an axis pair with at
least one designated member. On a length interval both positions of
the moving pair move on the axis. On a tangent part with moving
opposite slot the other member is a gate on the axis. On a principal
part the two aligned line slots must each move or be the gate on that
line, since the other three slots move by G §5. These alternatives
exhaust the one-gate motions by G §§5–6. Some such motion must occur.
The nonconstant plane continuum cannot be covered by the totally
disconnected two-gate tuple set. Around a member with only one
eligible gate take a smaller component out to a plane sphere.

If only two slots vary, the constant slots are opposite. Two adjacent
positions determine finitely many rhombi at prescribed directions.
The moving slots are on a single line. Their free patches are
straight on that line, so their two positions determine the exact
directed diagonal at late stages throughout the small neighborhoods.
This direction is $e$, distinct from $e_j$. Our components are again
on single aligned assignments, already excluded. Fewer than two slots
cannot move. This proves stabilization.

In particular if $f$ traverses no straight interval, the sole
possibility for a nonconstant positive-scale limit of G families is a
**single pair of nonlinear complementary conics**. For single
assignments this follows from §2. In a network every positive member
of the limit has direction $e$, since any motion away from it would
yield a nontrivial limit on a single assignment with a line pair. On
a positive subcontinuum of minimal motion all four slots now vary. A
fixed slot would put its opposite on a line, then fix both remaining
slots. Use simultaneous free patches without straight subarcs as
above to exclude the network.

<a id="omission"></a>

## 5. Omitting a mark and choosing independent meshes

### No mark on $AP$

At a fixed stage call a tuple marked on $AP$ if a gate in that pair
lies on a listed line and its opposite lies on the same line. In a
connected family as in G with **no such marks** the two $BC$
projections have one of these forms as bounds.

1. They are fixed or carried by the $BC$ supports of one principal
  assignment.
2. They lie on one line and segments of $K$ issuing perpendicularly
  from it. We may fill in the main interval through all the feet even
  when that interval does not lie in $K$.

Indeed a network with several axes requires a simultaneous mark in
both pairs by G §6. For a single $BC$ axis every attached assignment
has one $BC$ slot traveling out from the axis on its perpendicular.
The segment is supplied in that slot projection by the connection to
the attachment. For an $AP$ axis with no $AP$ mark we are in G
alternative 2 with only the $AP$ length changing off one principal
assignment. This leaves its $BC$ projections unchanged. The assertion
follows.

Suppose now both $BC$ stages tend to infinity. We allow the $AP$
stages to stay fixed. On the walk take the limiting $B,C$ times on
two passages starting at zero in a common closed quadrant, visiting
zero only at their starts, with disjoint time interiors. If the
connected limit includes the two initial times and a pair of strictly
positive times, the passages must start on **perpendicular straight
rays**.

In case 1 each moving support stabilizes by §2. Distinct parallel
lines cannot both contain zero. Only one germ of a smooth branch
through zero can lie in the quadrant, and a shared interval is
excluded. The perpendicular lines remain. In case 2 take limiting
main lines and compact limits of the collections of segments,
including zero segments on the bounded main interval. The nontrivial
limiting perpendiculars are still in $K$. After merging at each foot,
only finitely many of length above each fixed threshold remain by §2.
Thus this union is a tree. The unique simple connection between any
two points consists of at most three intervals and is contained in
every path joining them, by projection on the main line and local
finiteness off it. A return on either time interval would repeat an
arc. Thus the two paths are simple arcs in this tree with disjoint
image interiors. The two distinct initial directions in the quadrant
can only be perpendicular.

<a id="meshes"></a>

### Two independent meshes

Keep the stage of $AP$ fixed while the stage of $BC$ tends to
infinity. Take networks with both lengths bounded away from zero and
$e_m\to e$. Use moving orthonormal coordinates along $e_m,Je_m$
tending to those along $e,Je$. Consider a Hausdorff limit of the
exact direction tuples. Write $(x,y)$ for the center coordinates.

**Two-mesh lemma.** The limiting centers lie on finitely many
horizontal and countably many vertical lines. If $y$ varies, every
center outside the finite horizontal list has its vertical line
carrying a straight segment of one of the limiting $B,C$ slot images
of the whole families. In particular if neither of these images
contains a vertical segment, $y$ is constant. It suffices to exclude
vertical time intervals on the prescribed parts of $f$, by local
purity in C Theorem 5.

Apply §3 separately at each stage in plane positions. The enlarged
continuum of exact direction tuples has its centers on a finite union
of horizontal and vertical lines. The horizontal list has bounded
cardinality, by the fixed gate list for $AP$ in G alternative 3 and
the single axis in alternative 2. Pass to a fixed number of
horizontal lines with converging ordinates and to a compact limit of
the enlarged continua. The range of $y$ in this limit is an interval
with the original limiting extremes.

If this interval is nontrivial, take a member at a height outside the
limiting horizontal list. Use a closed horizontal band about that
height missing all late horizontal lines and missing at least one end
of the height range. The component in the enlarged continuum through
an approaching member inside the band reaches its boundary. On the
component $x$ is fixed since only finitely many vertical lines are
available. Both $B,C$ lie on this vertical. Their average ordinate
moves a distance bounded below, so in the limit at least one slot
image contains a nontrivial vertical segment there. There are only
countably many such lines by §2. This proves the lemma.

The countable list pertains to the intermediate limit. It need not be
closed. To pass to a second shrinking mesh, §7 will use an order
conclusion which is closed under taking limits.

<a id="charts"></a>

## 6. Two midpoint charts give four Lipschitz graphs

This section is independent of §§1–5 and of all structure theorems
about collapse. The useful principle is a last exit argument for
**two orders on the same path**. The two angular windows can have
very different widths.

Let compact connected curves tend in Hausdorff distance to a
nontrivial compact set $K$. Work in $U=B(a,R)$ with
$0<R<\operatorname{diam}(K)/2$. For a closed nonempty interval $E$ of
directed unit vectors of angular width less than $\pi$ write
$$
       X<_E Y \quad\Longleftrightarrow\quad
       u\cdot(Y-X)>0\quad\text{for every }u\in E .
$$
We use the following bracketing property, also with the order
reversed. Along every subsequence, if a passage in a compact subset
of $U$ has endpoints tending to $X,Y$ and
$$
                        X<_E Z<_E Y,\qquad Z\in K ,
$$
its distance from $Z$ tends to zero. Here a passage is a contiguous
part of a parametrized curve, in either orientation. The only other
input we need is the existence of first exits from small balls, which
holds on these curves.

### The degree test giving the order

Suppose $M\to0$ for the supremal areas of rhombi on the curves. A
genuine midpoint chart in $U$ with window $E$ means that two actual
passages give odd degree modulo two in
$$
                         A+P=2m
$$
for $m\in U$, with boundary clearance, a positive lower bound on
$|P-A|$ at roots and directions of $P-A$ there in $E$. One can use a
restricted open test region in the two parameters. All bounds are
uniform on compact subballs, on a common tail or a common
subsequence.

Such a chart gives bracketing. More generally, let $B(t),C(t)$ be
**any continuous pair** of actual positions parametrized by a closed
interval, with midpoints in a compact subball. The displacement $B-C$
cannot go from strictly negative to strictly positive against the
whole window, with fixed margins, while staying bounded away from
zero. Otherwise use
$$
              A+P=B(t)+C(t),\qquad (P-A)\cdot(B(t)-C(t))=0 .
$$
Interpolate the scalar to an affine function of $t$ with the given
end signs, then fix the midpoint target. There are no boundary
solutions and the final degree is odd. At each resulting original
root both diagonals have a positive lower bound, impossible. To get
bracketing, use $B$ on the passage and $C$ fixed tending to $Z$. In
particular, if two points of a limiting passage strictly bracket $Z$,
the passage contains $Z$, by trimming between approximations to the
two points.

### The four graphs

**Theorem.** Suppose bracketing holds for two intervals $E,F$
separated modulo $\pi$ by angular distance $\Delta>0$. Write
$\tau=\sin(\Delta/2)$. In the ball
$$
                        V=B(a,\tau R/8)
$$
the set $K$ is covered by at most **four Lipschitz graphs** of
constant at most $\cot(\Delta/2)$ in suitable frames. For any ball of
radius $s$ in $V$ the length of $K$ inside it is at most $8s/\tau$.
Every nontrivial compact connected subset of $K$ in $V$ contains a
Lipschitz graph arc free in $K$.

**Proof.** For each $X\in K\cap V$ at least one of the four open
sectors specified by the two strict signs against $E,F$ at $X$ misses
$K\cap V$ entirely. To see this, take a passage starting in the limit
at $X$ and stopped at its first exit to distance $R/2$, with
endpoints tending to $Y$ after extraction.

The normal to $Y-X$ has projective angular distance at least
$\Delta/2$ from one window. After interchanging and reversing orders
we have
$$
                 \min_{u\in E}u\cdot(Y-X)\ge\tau R/2 .
$$
Thus every point of $V$ precedes $Y$ in this order.

Suppose $X<_E Z_1,Z_2$ for positions $Z_i$ of $K\cap V$ with
$Z_1<_F X<_F Z_2$. Start the passage afresh at its **last** visit to
a small closed ball about $X$. Take the radius positive and small
enough for both strict $E$ comparisons to persist. The remaining
passage must approach both $Z_1$ and $Z_2$ by $E$ bracketing. The
portion between those two approaches must return arbitrarily close to
$X$ by $F$ bracketing. This contradicts the choice of the last visit.

Each of the four sectors has aperture at least $\Delta$. Indeed the
boundary directions are the normals at the ends of the two windows,
with signs fixed on the gaps. Group the points missing each given
sector. No chord in such a group can point into that sector or its
negative. Projection perpendicular to the sector bisector therefore
gives a graph with the claimed constant, extendible to the full line
by linear interpolation and constant end extensions. Its length over
a projection interval of length $2s$ is at most $2s/\tau$.

Finally, for a nontrivial continuum in $V$ avoid the relative
boundaries of its intersections with these four closed graphs. In a
small ball each graph either misses the ball or contains the whole
local portion of the continuum. By boundary bumping that portion
contains a nontrivial compact connected set. It is an arc on each of
the graphs present. Near an interior point of the arc those graphs
therefore coincide, as required. $\square$

In particular there is a strong tangent line at length-almost every
point here. Each full graph has this property by ordinary
differentiability and absolute continuity. Points where two
differentiable graphs meet transversely are isolated in their
intersection and hence countable. The remaining tangent lines agree,
and there are only four graphs.

### Narrow windows also exclude small circuits

**Proposition.** For each lower bound on the separation $\Delta>0$
there are $\epsilon,\lambda>0$ such that, if both windows have width
at most $\epsilon$, $K\cap B(a,\lambda R)$ contains no simple closed
curve. Each of its points has a compact neighborhood in $K$ that is a
dendrite.

Suppose this fails for the circuits, with widths and radius fractions
tending to zero. Let the two limiting directions be $e_1,e_2$ after
extraction. For the corresponding $K_j$, choose a bounded
complementary component inside each small circuit. Such a component
exists by the four graphs. Take a largest open disk there, center
$z_j$, radius $r_j$. In the coordinates $(K_j-z_j)/r_j$ take a local
Hausdorff limit $D$. The original chart balls exhaust the plane. The
component $W$ of the complement of $D$ containing zero has inradius
one. Indeed a larger open disk would give a slightly smaller closed
disk of radius greater than one and a compact path from its center to
zero missing the rescaled sets for all large $j$.

Use coordinates $x=e_1\cdot Z$, $y=e_2\cdot Z$. Each point of $D$
interior to a bounded closed coordinate box lies in a continuum $T$
in $D$ within that box reaching its boundary, with this property for
both $u=x,y$,
$$
          Z\in D,\quad \min_T u<u(Z)<\max_T u
                     \quad\Longrightarrow\quad Z\in T .
$$

Take limits of first exits from the box, first on each sequence
giving $K_j$, then in $j$. Two positions strictly bracketing the
level of $Z$ bracket positions tending to $Z$ throughout the
shrinking window for large $j$. Trim in the first limit, so the
property follows by bracketing. No uniform lower bound on the lengths
of the long diagonals under rescaling is needed.

For each coordinate all but countably many levels meet $D$ in at most
one point. Consider $x$ and two disjoint closed rational boxes. Let
$I$ be the set of levels attained in the interiors of both. For each
such level take $T$ in the first box as above from an interior
position at that level. The interior of the interval $x(T)$ misses
$I$, since the other box supplies a point at any level in $I$. Thus
if $x(T)$ is nontrivial our level is a gap end of $\overline I$.
Otherwise $T$ is a nontrivial vertical interval. At distinct such
levels these intervals have disjoint projection interiors on $y$, by
the property for $y$. Both lists are countable. Now vary the boxes.

Take a point of $W$ on a horizontal line with at most one point of
$D$. One entire horizontal ray lies in $W$. On it take centers
$(x_i,y_0)$ of pairwise disjoint closed coordinate squares of radius
$20$, with each vertical line $x=x_i$ meeting $D$ at most once. In
these squares the maximum $y$ oscillation of any continuum of $D$
tends to zero. Indeed, those from distinct squares have disjoint
projection interiors by the countable-exceptions assertion, and all
the projections are confined to a common bounded interval.

At each center one vertical ray also lies in $W$. Its three positions
of vertical displacements $0,5,10$ in absolute value are within
Euclidean distance one of $D$, hence within one in each coordinate.
Use the three nearby positions of $D$ to reach the square boundary as
above. For late $i$ the three continua have $y$ oscillation less than
one. Thus they are disjoint and each reaches a vertical side from
within one of $x_i$. Two reach the same side, contradicting disjoint
interiors of their $x$ intervals.

Take the radius fraction smaller if needed to lie inside the
four-graph ball. For the neighborhood assertion take a sufficiently
small closed ball centered at the chosen point. Only finitely many
components of its intersection with $K$ meet the inner half, since
they reach the sphere by boundary bumping and the total length is
finite. Thus the component of the point is a compact neighborhood. It
is locally connected by the same finite-length argument applied
within the component, and contains no simple circuit. This proves the
proposition.

<a id="order"></a>

## 7. Ordered centers and connected end faces

Here is the part of the two-mesh conclusion that persists on letting
**both** meshes shrink. Use physical coordinates in which the two
fine slots are on reflected pieces of $f$ given by
$$
             B=(X(b),Y(b)),\qquad C=(-X(c),Y(c))
$$
on the same interval of parameters. Assume $Y$ is nondecreasing and
$$
               X(t)-X(s)\le L(Y(t)-Y(s))\qquad(s<t)
$$
for some $L>0$. Thus $X$ strictly decreases on each plateau of $Y$ by
absence of pauses. This allows arbitrary decreases of $X$. For
instance the hypothesis holds on a bounded monotone rise with $X$
bounded below by a positive constant if $X^2-(Y-l)^2$ is
nonincreasing for some fixed $l$.

Take the exact direction tuples as in §5, passing first to the limit
at $BC$, then if desired at $AP$. Assume the resulting directed slope
for $P-A$ is $(\phi,1)$ where $\phi>0$ and $2\phi L+\phi^2<1$.
Reflection and interchange give the negative case. Use the orthogonal
linear coordinates
$$
                  \lambda(x,y)=y+\phi x,\qquad
                  \nu(x,y)=x-\phi y .
$$
On each such tuple the two center coordinates satisfy
$$
\begin{aligned}
             \lambda&=Y(b)+\phi X(b)=Y(c)-\phi X(c),\\
             2\nu&=X(b)-X(c)-\phi(Y(b)+Y(c)).
\end{aligned}                                                     \tag{1}
$$

**Order theorem.** On the whole interval between the least and
greatest represented $b$, (1) defines unique continuous
$c,\lambda,\nu$. The functions $c,\lambda$ are nondecreasing and
$\nu$ is nonincreasing. Moreover $Y(b)+Y(c)$ is strictly increasing.

First take the intermediate limit. Since $Y-\phi X$ is strictly
increasing, $c$ is unique where it exists. It exists throughout the
interval by the limiting form of §3 on the two fine slots with their
times. One can discard the times of the other pair at this step. The
centers for the represented $b$ lie on a countable union of
coordinate lines by §5. This still holds over the gaps. Indeed at
each gap split the represented times at the gap and use §1 to get a
bridge missing the exact directions at the approximating stages. The
two witnesses span the gap. The interpolation in §3 has center moving
on a single coordinate line and $b$ passes through the gap. Only
countably many lines have been added.

We use the elementary observation that, if $u,v$ are continuous on an
interval, their pair lies on countably many coordinate lines, and
$u+v$ is nondecreasing, then **both are nondecreasing**. Indeed on a
fall of $u$ take the successive first hits of every intermediate
value. The values of $v$ strictly increase on this uncountable set in
time order, impossible since each line covers at most one of the
selected pairs.

Here,
$$
     Y(b)=W(\lambda)-\frac{2\phi}{1+\phi^2}\nu,\qquad
     W(\lambda)=\frac{2\lambda}{1+\phi^2}-Y(c(\lambda)).
$$
The function $Y(c(\lambda))$ is Lipschitz with constant at most
$(1-\phi L)^{-1}$, so $W$ is strictly increasing. Apply the
observation to the two summands. This proves the weak orders. Now
$$
              Y(b)+Y(c)=\frac{2(\lambda-\phi\nu)}{1+\phi^2}
$$
increases strictly, since equality would keep $\lambda,\nu$ fixed,
hence $c$ and the position and time of $B$.

For the final limit the slopes at each intermediate step obey the
same strict inequalities on a tail. Take limits of the full interval
graphs. The whole limiting interval is still represented, with unique
continuous solutions by (1), and the weak orders persist. The same
argument gives strictness. $\square$

### A face lemma

Let $D$ be a compact connected set of exact direction solutions in
closed intervals of all four times, now on $f$. Require $b$ in the
interval of the order theorem. For example §3 places the limiting
marked tuples in such a continuum. If an end of the $A$ interval
starts no straight germ parallel to $(\phi,1)$, the face of $D$ there
is connected if nonempty. The same holds for $P$.

We give the argument in a form requiring just two consequences of the
order. Denote the times at $A,P$ by $t,w$, with the end at $t=0$. Put
$g(t)=\nu(A(t))$. Throughout $D$,
$$
           \nu(P(w))=g(t)=\nu(b),\qquad
           P_y(w)+A_y(t)=Y(b)+Y(c(b)).
$$
Thus $(t,w)$ determines the tuple by strict increase on the right.
Also $t$ determines the **position** $P(w)$ unless $g(t)$ belongs to
a countable set $Q$, the plateau values of the monotone $\nu(b)$.

Suppose the face is disconnected. Its projection to $w$ is
homeomorphic to it, so split at a gap of that compact projection. For
some $\delta>0$, the portion $0\le t\le\delta$ still lies over two
disjoint compact $w$ intervals $I_1,I_2$ and $D$ reaches past
$\delta$. By boundary bumping from either part of the initial face we
get two continua projecting onto $[0,\delta]$, one over each $I_i$.

At every $t$ with $g(t)\notin Q$, the common position determined by
$t$ lies in
$$
                          P(I_1)\cap P(I_2),
$$
a compact totally disconnected set by §2. Since $g$ is nonconstant,
two such positions differ. Give them opposite signs by a clopen
partition of this intersection. Take the closures in $[0,\delta]$ of
the two corresponding classes of times with $g(t)\notin Q$. Either
these closures meet or there is a gap between them with ends in
different classes of closures. In both cases we obtain $s\le t$ in
opposite closures with $g$ constant on $[s,t]$. Indeed in the open
gap its values are in the countable set $Q$.

Approach the ends by times of the specified signs, taking limits of
their positions. These limits differ. In each of the two continua
span the intervals between the approaching times by subcontinua
confined to those intervals, by §1. In the limit both position
projections at $P$ are connected in the single line $\nu=g(s)$ and
contain both limiting positions. Thus the intersection contains a
segment, a contradiction. $\square$

<a id="local-order" name="local-order"></a>

## Appendix. Local order and the topology of a midpoint chart

Use the compact collapse setting of [C](compact.md).
Jordan curves $\Gamma_i$ converge in Hausdorff distance to $K$
and the supremum of areas of rhombi with four vertices on
$\Gamma_i$ in any order tends to zero. No disk is assumed.

On two disjoint simple arcs which are limits of genuine passages,
suppose the midpoint map is locally a homeomorphism at two interior
positions. Use that inverse $A(m),P(m)$ on an open disk. Write
$$
 e(m)=\frac{P(m)-A(m)}{|P(m)-A(m)|},\qquad
 F(X,Y)=(Y-X)\cdot e((X+Y)/2).
$$
Work in a smaller **closed** disk $U$ in the chart, with directions
in an angular window of width less than $\pi/2$. Keep room to
enlarge $U$ slightly for the actual tests.

The local order conjecture asks for a neighborhood of the specified
midpoint in which **every** simple arc of $K$ admits a direction with
$F(X,Y)\ge0$ for $X$ before $Y$.

### 1. One genuine passage cannot enclose a hole in the chart

**Theorem.** Every Hausdorff limit $S\subset U$ of single genuine
passages has connected plane complement. In fact, on lifting the
passages to the double cover about any point off $S$, no limiting
lift can contain both lifts of one position.

This applies even to an open passage with arbitrary backtracking.
Every subcontinuum of $S$ also has connected complement. Indeed
$K$ has empty interior by [L](limits.md),
so a bounded complementary domain of a subcontinuum would contain
a point off $S$ still separated from infinity. In particular $S$
contains no simple circuit.

#### The comparison on actual passages

For two actual positions at fixed positive separation in the
chart use the degree modulo two of
$$
             A+P=X+Y \quad\text{on}\quad (P-A)\cdot(Y-X)>0 .
$$
Use signs $+,-$ for bits $1,0$. The sign reverses on interchange,
is constant on continuous motions retaining a fixed positive
separation, and agrees with any strict limiting sign of $F$.
All assertions hold for sufficiently late indices for each fixed
separation. The two positions can move simultaneously.

Trim the two genuine long passages on compact inner subintervals
of their limiting arcs. Extend each arc coordinate continuously
to the plane. Trim between the last hit of a lower level before
a first hit of an upper level, reversing direction as needed.
The positions are uniformly close to the arc parametrizations
in these coordinates. Choose the parameter rectangle inside the
homeomorphism patch with the desired centers in the interior of
its image. This is possible after shrinking $U$. The midpoint
degree is odd with uniform boundary clearance, by interpolation
to the parametrizations in the coordinates and then to linear
traversals in the coordinates, fixing their ends. The positions
at all midpoint roots converge uniformly to the chosen inverse.
A zero on the scalar boundary gives a rhombus with both diagonals
bounded below, impossible. This proves the assertions as in
[Continuation §6](#charts).

#### Two paths and a separating set of coincidences

Use the double cover of the punctured plane about $O$, given by
a square root of $(Z-O)/|Z-O|$. Write $\pi$ for the covering map.
Consider two paths on the actual curves with limiting images
in $U$, staying a fixed distance from $O$. Pass to compact limits
in the cover for the lifted images and ends.

Suppose the initial points tend to different lifts of $r$, and
the terminal points to the **same** lift of $X$. Assume that
on each limiting lifted image the covering map is injective.
Then
$$
                              F(r,X)=0.                       \tag{1}
$$

Indeed otherwise the opposite corners $(0,1),(1,0)$ of the
parameter square have opposite strict signs. For any sufficiently
small fixed $\epsilon>0$, at late indices the closed set where
the two plane positions are at distance at most $\epsilon$
separates these corners. It thus contains a compact connected
set joining the bottom and left edges taken together to the
top and right edges taken together. This is the planar rectangle
crossing lemma, with the two other boundary arcs taken in
small clear neighborhoods of the indicated corners.

Take $\epsilon\downarrow0$ sufficiently slowly and take a limit
of these connected sets in the **pair of lifted positions**.
At every member the projections agree, so the two lifts agree
throughout or are opposite throughout. On the first two edges
the projections must equal $r$, hence the lifts are opposite by
the injectivity on each lifted image. On the other two they must
equal $X$, hence agree. This proves (1).

The same proof without lifts shows that for any two genuine
traces in $U$ on a common sequence, **different components of
their intersection have zero comparison throughout their product**.
Use the two specified common points as the initial and terminal
positions of both paths. Opposite strict corner signs would give
a connected subset of the intersection containing both points.

#### A minimal lifted passage

Suppose the stronger assertion of the theorem fails. Start with
a limiting lifted passage having two positions above one point.
Take an inclusion-minimal such lifted trace $T$ among limits of
subpassages, allowing subsequences. This is possible since the
family of all subsequential limits of lifted subpassages is closed
by diagonal selection, and the double-point condition is closed.
For instance minimize a continuous strictly inclusion-increasing
function of compact sets, using a negatively signed summable
weighted sum of distances to a countable dense set in the compact
ambient space.

Fix two points $a,b\in T$ over $r$. On a realizing sequence trim
between approximations to $a,b$. The new limit is still $T$ by
minimality. A proper lifted subtrace in $T$ projects injectively.
We claim
$$
                         F(r,X)=0\qquad(X\in\pi T).           \tag{2}
$$

Take prefixes up to first hits of decreasing small closed balls
about $b$ in the cover. On the same sequence take suffixes from
last hits of such balls about $a$. Pass to limits on a common
subsequence for these countably many choices. Each prefix limit
is proper since it misses a neighborhood of $b$, and each suffix
limit is proper by the analogous exclusion of $a$. The prefix
limits are increasing with dense union in $T$, since the closure
of that union is a lifted trace containing $a,b$. The same holds
for the suffixes.

Every relatively open nonempty part of $T$ contains an open arc
free in $T$. Work in a small covering chart. If some subcontinuum
in the part projects to a nonstraight continuum, use C Theorem 6,
which supplies an arc free even in $K$. Otherwise every point in
a smaller open part lies on a nontrivial segment by boundary
bumping. There are only countably many lines carrying segments
of $K$ by C Theorem 2 and [EP](exceptional-positions.md)
III §1. Baire gives a nonempty relatively open part on one line,
and boundary bumping again supplies the desired arc.

On the interior of a free arc an increasing dense union of
connected sets as above can omit at most one point. If it omitted
two, it would meet both the open interval between them and its
relative exterior while avoiding its two boundary points. Thus on
a dense set of lifted positions both a prefix and a suffix contain
the position. Trim the prefix and the reversed suffix to respective
approaches to that lift on the common sequence. They satisfy (1).
Continuity proves (2).

#### The side of the pin

Translate $r$ to zero and take the horizontal parallel to $e(0)$.
By (2) every other point $X=(x,y)$ of $\pi T$ lies in a fixed
vertical double cone $|x|\le C|y|$, and $x=o(|y|)$ at zero.

In fact all these points are on one side of zero in height.
For a small radius $\rho>0$ use the two closed lifts of the
disk of that radius about zero, named by $a,b$. Trim the actual
paths from the last visit to the $a$ disk before the first visit
to the $b$ disk, up to that first visit. The lifted limit $T_\rho$
is contained in $T$ and misses both open disks. Thus $\pi T_\rho$
is on a single strict side by connectedness. Let $\rho$ decrease
to zero along a sequence. Any limiting lifted trace contains $a,b$,
so is all of $T$ by minimality. This proves the assertion. Take
the side to be $y>0$.

#### Selecting a subpassage with one weak sign

Move $O$ slightly if necessary so it is off the vertical through
zero, and choose the horizontal sign and order of the long slots
so $O_x>0$ and $e_x>0$. The change of $O$ is just for testing
odd winding of passages closed near zero. It does not change
that winding since the paths stay a fixed distance from the
original $O$. Fix $0<c<O_x/2$.

The two end positions of $T_\rho$ have **different** projections,
say $u,v$ in that order, since $T_\rho$ is proper. We will find
$Z=u$ or $v$ and a further genuine subpassage with limiting
plane image $D\subset\pi T_\rho$ such that
$$
                     F(Z,X)\le0\qquad(X\in D).               \tag{3}
$$
The subpassage still joins the two sheets near zero. Its ends
in the cover lie in different sheets over the disk of radius
$2\rho$, and the actual subpassage closed by the segment between
its ends winds oddly about $O$.

Stabilize the actual comparison sign of the two ends. In case
of sign $+$, hold the actual terminal position. Stop the path
at first entrance into a small closed ball about $v$ of radius
less than $|u-v|/3$ and less than $\rho/2$. Take the radius so
small that over this ball the whole of $T_\rho$ lies in the
terminal sheet, by compactness and injectivity. The moving first
position stays a fixed distance from the held one, so the sign
stays $+$. This gives (3) with $Z=v$ after passage to a limit.
In case of sign $-$ hold the actual initial position and keep
the suffix after last exit from a similarly chosen ball about
$u$. This gives (3) with $Z=u$. In both cases the sheets at the
ends give the claimed parity because the closing chord lies in
the small disk. No uniform separation as $\rho$ decreases is needed.

#### A translate which must cross

Now $|Z|=\rho$ and $Z/\rho\to(0,1)$. If $X\in D$, $x\ge c$ and
$X+Z\in\pi T$, then (2) at $X+Z$ gives
$$
            F(Z,X)=-2Z\cdot e((X+Z)/2)>0
$$
for small $\rho$. Indeed at all positions of $\pi T$ of abscissa
at least $c/2$ the vertical component of $e$ at their half is
strictly negative with a uniform margin, by (2) and the chosen
signs. Thus by (3) the translate by $Z$ of the part of $D$
with $x\ge c$ misses $\pi T$.

Consider the line through $O$ parallel to $Z$. In the bounded
working region its right closed half-plane lies in $x\ge c$.
Both ends of each actual subpassage above and the closing chord
are strictly to its left. Some excursion into the right half-plane
has its two ends on opposite rays of the line from $O$, by the
odd winding. For instance, take polygonal approximations with
vanishing uniform error transverse to the line. The number of
crossings on one of the rays is odd, and excursions returning to
the same ray contribute evenly.

The endpoints of that excursion are a fixed distance apart,
since the paths avoid a fixed disk at $O$. Hence for $\rho$
small they alternate along the line with their translates by
$Z$. Planar separation makes the excursion intersect its
translate. Take limits at this fixed $\rho$ to get $X,X+Z\in D$
with $x\ge c$, a contradiction. This proves the assertion
about lifted passages.

Finally if $S$ separated $O$ from infinity, an injective limiting
lift would supply a continuous square root on $S$, hence on a
neighborhood. For instance extend its two coordinates and
normalize, then correct the small error of its square using the
root near one. Every neighborhood of $S$ contains a loop winding
oddly about $O$. To see this use a sufficiently fine grid with
$O$ off its edges. The finite cluster of squares reachable from
the square of $O$ across edges using only closed squares disjoint
from $S$ is bounded by separation. Its boundary chain decomposes
into loops in the neighborhood, with total winding one about $O$.
This contradicts the square root and proves the theorem.
