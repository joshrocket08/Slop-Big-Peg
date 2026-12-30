# Matched excursions in the quotient walk

[Weak rhombic Big Peg](../README.md) · Quotient walks · Partial results · [† Supplementary references](#supplementary-references)

[Walk hypotheses and the straight radius](#radius) · [Reduction for a matched pair](#reduction)

The reduction assumes the matching and the stated properties of the quotient walk. The existence of such a pair in a general compact collapse remains open.

<a id="radius" name="radius"></a>

## M. A straight radius at a pair of matched excursions

**Claim.** In a compact collapse consider two matched excursions based at
$o$ with physical supports $F,2o-F$ in opposite closed quadrants. Assume
the walk and matching properties below, including that the quotient fiber
of $o$ is a singleton. There cannot be a straight segment of $K$ issuing
from $o$ into the quadrant of $F$. In particular a single straight germ
of either excursion at the matching center is impossible. The other
arm has no regularity assumption.

There is no local connectivity or length assumption on $K$. All areas
refer to four boundary points, in arbitrary cyclic order on the original
curve. We make no assertion here about which global sign comparisons
produce the pair of excursions.

### Walk hypotheses and references

Use [the compact note](../compact/compact.md)
(C), [the exceptional positions note](../compact/exceptional-positions.md)
(EP), and the full positive-family classification
[G in the straight traversals note](../compact/straight-traversals.md),
always referring to Appendix G of the latter by its internal sections.
The elementary three-ray exclusion is Chapter X §1 of the
[main notes](../../rhombic-big-peg.md).
C's theorems on arbitrary geometric continua and straight intervals
supply free graph arcs and the finite exceptional sets on every
straight interval. A **genuine** interval or passage is supplied by
one contiguous portion of the original approximating curves. A gate
refers only to the auxiliary stage paths.

Here are the precise further inputs. They can also be read as
hypotheses on a particular matching. Translate $o$ to zero.

1. The approximants to the walk are Jordan circuits made from finitely
   many original passages and vanishing joins at a fixed finite stage.
   The number need not be bounded over the stages. First take the
   original curve index to infinity at a fixed stage and then let
   stages tend to infinity. Use the compact component records of
   EP III §§2–3 at fixed stage, and the gate choices and repetition
   exclusions of W[†](#ref-compact-walk) §§1–6. Thus two fixed time
   windows with a positive walk displacement on each separating
   gap have first-limit supports with no common free interval at
   sufficiently late stages. The same two-stage convention applies
   to stage subpaths, and W §5 is available at positive quotient
   diameter. Include time parameters whenever used for a second limit,
   keeping the component records for applications of G.
   When applying G we can forget the ordinary time parameters,
   retaining the fixed-stage records and positions. In these
   coordinates a fixed plane tuple has totally disconnected
   fibers and EP III gives the trace property directly on every
   connected compact subset of the projection. Time parameters
   may still be retained on the original sets for taking limits.
2. The continuous quotient walk $f$ on the parameter circle has no
   pauses. The closed graph of physical positions $T_s$ is the
   two-stage graph limit. These convex sets are contained in the
   fibers of $\pi:K\to Q_0$ over $f(s)$, and singleton physical
   positions vary continuously at ordinary times. Every open
   time interval contains a homeomorphic passage on a free Lipschitz
   graph arc visited just once. Use O §1[†](#ref-ordered-match)
   for strict monotonicity on the quotient of a straight interval.
3. In the non-locally-connected setting use P[†](#ref-portals) for the
   disjoint maximal collapsed segments and the portal comparisons,
   H §4[†](#ref-horizontal-cuts) for graph convergence and at most
   one shared physical position at distinct times,
   S[†](#ref-cluster-sets) for the one-sided alternatives and finite
   visits to each collapsed segment, and
   the fiber equality[†](#ref-no-excess) for the convex hull of the
   two one-sided cluster sets. These requirements are void for
   singleton fibers. The support of an excursion includes all
   physical positions over its times.
4. The two excursions are gaps between visits to zero. On their
   closures we have a compact connected matching of the two
   positions by negation, covering the full time intervals and
   joining their corresponding end pairs. Use
   the enhanced records[†](#ref-full-ranges) for this matching,
   in particular for staying in a prescribed neighborhood when
   taking the intervening path between any two matched records
   in a connected subset. For ordinary continuous excursions
   matched in monotone order this last property follows directly
   by taking the subinterval between the two times.
5. Throughout, choose the gates in advance with the residual
   choices of G and the further countable exclusions specified
   in the proof. In particular on a listed line or conic a
   gate is generic within a supported interval, and avoids
   intersections with other listed supports. All frames used
   in exclusions below come from listed lines and nonlinear
   conics, including the original axes once their existence is
   proved. No post-selection of the walk according to its
   unknown future positions is used.

The term **symbol** below means the common directed vector
$e_*=(P-A)/|P-A|$ of the moving mirrors in the corresponding
alternative of G. Members of attached principal parts can have
other directions. A principal assignment fixes four supports,
one per slot, including which of the two different lines of a
zero level belongs to each of its slots.

### Route through the proof

* Parts I–II turn the one radius into the two perpendicular
  initial intervals. Small genuine passages along them compare
  levels of $D=X^2-Y^2$ throughout the walk.
* Parts III–IV give finitely many exceptional visits, describe
  the two visits to an ordinary repeated position, and control
  the strictly higher side of a repeated nonzero level.
* Part V moves a pin through the center and obtains an odd
  degree ending at a clipped exit. The exit imposes the
  diagonal direction on its positive family.
* Part VI follows this direction across all possible degeneracies.
  A change of direction would give a compact connection of
  centrally reflected pairs near a particular four-ray model.
* Parts VII–VIII rule out such a connection. The method first
  gives a path covered by locally ordered graphs. At a right
  angle the remaining obstruction would be a long interval
  on a hyperbola. An odd-degree comparison at the successive
  corners of its two-parameter family rules that out too.
* Part IX uses the direction at the pin to force genuine
  transverse passages, contrary to the Jordan property.

Unqualified section numbers refer to the current part. We use
compactness in the sense of subnets in the auxiliary record
spaces, and ordinary subsequences for the metric projections.
The four slot names $A,B,P,C$ designate opposite pairs $A,P$
and $B,C$ even if their order on an actual curve is different.

### I. The two perpendicular initial arms

Let $F$ occupy the quadrant $Q$, and let $q\in Q$ be the direction of
the hypothesized geometric segment from zero. The direction need
not initially be a direction known on the walk.

**Claim.** Suppose $K$ contains any nontrivial segment from
zero in a unit direction $q\in Q$. Then in a neighborhood
of zero the two arms of $F$ are exactly straight intervals
on the two boundary rays of $Q$, one along $q$.
In particular the stated direction has to be on the boundary.
This does not assume that the given segment is on the walk.

The proof first localizes a degree test strictly on one side
of a bisector. It uses a *single genuine* short segment in
direction $q$. On the other short arm a whole sufficiently
small angular range is then rigid on the walk.

#### 1. Free positions in a physical patch

If some physical position on an open time interval
of the excursion belongs to an open half-plane, then
there is a visit on that time interval to a free Lipschitz
arc in the half-plane, unique on the walk.

Indeed, ordinary times with singleton physical fiber
entering the region suffice by upper semicontinuity and
the free-interval property. Otherwise only countably many
times enter, by S §6 of the cluster argument[†](#ref-cluster-sets). The set of all positions at a nontrivial
fiber is the interval spanned by two cluster sets, by
no excess[†](#ref-no-excess). Therefore, whenever a **strict
linear inequality** in position occurs on a fiber, it
occurs arbitrarily near that time at distinct times.

To finish the proof write the inequality as $L(X)>c$. Choose a smaller
closed time interval about a witness, with endpoints
of singleton type. Under the supposition of no singleton
witness, increase $c$ a little, still retaining a witness,
and avoid the countable list of maxima of $L$ on the
nontrivial fibers. The set of times of the closed interval
with some $L(X)\ge c$ is now nonempty, compact, countable,
and contained in the interior. Each such time has a strict
witness, hence is nonisolated by the cluster observation.
This is impossible for a countable compact space.
This proves the half-plane assertion. In particular strict
angular thresholds in the quadrant are allowed.

The directions of $F$ away from zero form an interval of
positive width. They form an interval by connectedness of
the time graph on the open excursion. If the width were
zero all positions would be on a single line, impossible
by O §1 and the equality of the two endpoint values.
In particular zero is not flat. Otherwise a short beginning
and end, with zero included, would both lie on the same
ray, repeating positions on the quotient of a line as
in O §1.

#### 2. The given ray near zero

By C Theorem 5, a sufficiently short segment $[0,b_*]q$
is a genuine trace and all its positions apart from zero
are flat. We can also assume the open ray there is free
in $K$. To see this use P for the portal lemma[†](#ref-portals).
An interior flat position approached off the line belongs
to a maximal collapsed interval there. Indeed in a flat
rectangle one obtains a one-sided approached interval
from such approaches, extending to a fixed vertical wall
by the first variation of EP I §5. The closed approached
interval includes the original position.

If there are such positions tending to zero they require
distinct maximal intervals on the ray, since a maximal
interval meeting zero would make it flat. By disjointness
these intervals shrink to zero. Thus there are arbitrarily
small portals approaching zero on the ray by P §6.
Take two on the same side, $J$ fixed sufficiently near
zero and $J'$ still closer to zero so that $2J-J'$ is
strictly inside the given genuine ray passage. The
comparison of P §2 is impossible. Indeed the inputs
of that comparison are strictly separated in abscissa,
the two horizontal targets have strict margins on
genuine passages, and no clipping or join is needed.
Thus the degree there gives a genuine positive rhombus.
This proves the assertion on freeness.

Consequently either short end arm of $F$ has a germ on
$q$, or stays entirely off this ray at all sufficiently
small nonzero times. Indeed the connected union of its
time fibers on a small punctured interval lies inside
a ball where this ray without zero is both open and
closed relative to $K$ without zero. In the first case
the motion along the ray is strictly monotone near zero
by O §1. In the second case the directions are strictly
on one side of $q$, by connectedness and the quadrant.
We study this second case.

#### 3. The long paths on one side of a bisector

Write $v$ for a unit limiting direction of the second
arm. Choose the angular orientation so that $q$ has
angle zero and the arm has positive angles. In the
application $v$ is the upper limiting direction.
Let $\theta\in[0,\pi/2]$ be its angle. For now assume
there is a position of $F$ with angle strictly larger
than $\theta/2$. This holds if $\theta>0$, and also
if $\theta=0$ since the chosen arm is strictly on that
side.

Use the field $W(X)=w(q,v;X)$ and its first integral
$U$ of EP IV §5. For directions $q,v$ and a nonzero
vector $X$ in the closed quadrant, $w(q,v;X)$ is the
unit normalization of $q(X\cdot v)+v(X\cdot q)$.
In the exceptional case of a zero numerator take the
common direction $q=v$, giving a continuous extension.
In bisector coordinates $(x,y)$
with signed second coordinate toward the larger angles,
$$
         U=x^k y,\qquad k=\tan^2(\theta/2)
$$
for $k>0$, with $U=y$ at $k=0$. Use $U(0)=0$.
In particular $U>0$ is the indicated side of the
bisector. Choose a free time $t_0$ of the first
excursion where $U>0$, by §1. Put $\ell(X)$ equal
to the sum of the two quadrant coordinates. Select
$\tau>0$ well below $U(t_0)$, and then $\delta>0$
so small that on the compact support in question
$\delta\ell<\tau/2$. Use the cutoff
$$
                         H=U+\delta\ell .
$$
On $H\ge\tau$ in that support the angle exceeds
$\theta/2$ by a fixed positive margin. This set
stays away from zero, and
$$
                         DH\cdot W=\delta\ell(W)>0 .          \tag{1}
$$

On the actual compact connected obstruction furnishing
the match, in the enhanced data of
full ranges[†](#ref-full-ranges), take a compact connected
subset in $H\ge\tau$ joining the two parts of $H=\tau$
with first-excursion times on opposite sides of $t_0$.
Indeed absence of such a component would give a clopen
separation on $H\ge\tau$, extended on $H\le\tau$ by
the two sides in time. There is just one physical
position at $t_0$, so those added closed sets are
disjoint. This would separate the obstruction, whose
two end tuples are at zero.

Denote by $F'$ the compact projection of this subset
in plane positions of the first excursion. Its opposite
projection is exactly $-F'$. There are stage paths $Z$
on the first excursion running between the two selected
records at $H=\tau$, with support in a vanishing
neighborhood of $F'$ and with those visits in their
specified time order. Indeed by EP III §§2–3 applied
to the enhanced records the two endpoint representatives
belong to one component over every neighborhood of the
projected set. Use a neighborhood missing a whole
time slice outside the excursion, which makes the
intervening subpath the prescribed one. One can
require the limiting support to contain every specified
interior time fiber, as in (1) of full ranges.
If needed take a limit of the supports of just these
intervening subpaths, a compact subset of $F'$ denoted
$F_Z$. In particular the unique free crossing at
$t_0$ occurs on $Z$.

Close these paths by segments from the two ends to
zero. The closing pieces lie in $H\le\tau$ in the
limit by homogeneity of $U$ and linearity of $\ell$
on each ray. As in EP IV §5 the closed paths give
locally constant limiting parity off the limiting
support. An open disk of odd parity is available near
the free position at $t_0$, at $U>\tau$. Indeed a
small graph neighborhood is crossed once in the
limit by the walk there, and all other times stay
out of a still smaller neighborhood by uniqueness.
The true subpaths may backtrack, but on the two
sides of a transverse cut across this graph the two
winding parities differ by the single net crossing.
This also works at a quadrant edge, with the odd
disk necessarily inside the quadrant.

Follow $W$ forward from the odd disk to the unbounded
component, and backward from it to just outside the
quadrant, as in EP IV §5. Use a point with $U>\tau$.
The whole trajectory inside the quadrant has this
same $U$, so misses the closing pieces. The sliding
disk argument there gives contacts $V_0,V_1$ on $F_Z$
of opposite disk parities with
$$
                N_h\cdot W(V_h)<0\qquad(h=0,1),               \tag{2}
$$
where $N_h$ points from disk center to contact.
Shrink the disks tangentially as necessary so that
they stay away from the closing pieces.

Use now the opposite projection of the same connected
subset to choose a stage path $-Y$ with endpoints
tending to $-V_0,-V_1$ and with support tending into
$-F'$. No winding or orientation of this path is
required. Thus $H(Y)\ge\tau$ in the limit, including
at every intervening visit. These approximations and
the endpoint choices use the common product ultrafilter.
Equivalently impose arbitrarily small fixed tolerances
at all sufficiently late stages in that ultrafilter
and then at the original indices of each such stage.
All paths used in the degree are subpaths of the
fixed-stage circuits, except for the genuine short
segment to be used next. There are only the finitely
many generic joins at that stage.

#### 4. A line test on the other short arm

Use $B$ on the genuine short segment $[0,b_*]q$,
with a traversal from zero to $b_*q$ in the limit.
Take $C$ on any stage subpaths of the other short
arm whose limiting support $I$ lies in the following
range
$$
        0<|C|<\eta,\qquad |\arg C-\theta|<\eta,\qquad
                    C\notin\mathbb R q .                     \tag{3}
$$
Here $\eta>0$ is fixed sufficiently small, depending
only on the long construction and the choice of $b_*$.
The compact support $I$ at a particular test has
positive distance from zero and the line, not required
uniformly over different tests. Take the paths in an
arbitrarily small compact portion of the open excursion
as needed, with the two-stage limiting support used
in (3).

**Line test.** The entire $I$ lies on a single line.
Its direction, as an unoriented line, is one of
$q$, the perpendicular to $q$, or the reflection
of $q$ in a line of angle strictly larger than
$\theta/2$ by a fixed margin and at most $\pi/2$.

Here and in the proof use $A=-Y,\ P=Z$. The equations
in the degree are
$$
            Z-Y=B+C,\qquad (Y+Z)\cdot(B-C)=0 .               \tag{4}
$$
We give all the boundary checks. Deform the first
right hand side to
$$
        (1-\lambda)(B+C)+\lambda\epsilon n(Y)
                  \qquad(0\le\lambda\le1),                  \tag{5}
$$
where $n$ is a continuous unit field uniformly close
to $W$, inside the open quadrant by a uniform margin.
It is used also at nearby actual positions, by
continuous extension and normalization. Take the
field close enough for (1), (2) with strict margins.
The following verifications are in limiting positions,
so give the actual clearances by compactness.

First take $b_*$ small enough, then $\epsilon>0$
sufficiently small and then $\eta$ sufficiently small.
At the scalar zeros in this deformation the direction
of $B+C$ is uniformly close to $W(Y)$. Indeed
equal projections on $R=Y+Z$ give the sum direction
$w(q,C/|C|;R)$, using the limiting interpretation
if a projection vanishes. Also $Z-Y$ is uniformly
small and $Y$ stays off zero. Here it suffices to
check the conclusion with $B\ne0$. At $B=0$ the
scalar test is strictly negative at vector roots,
since
$$
       (Y+Z)\cdot C\ge
         (1-\lambda)|C|^2+\lambda\epsilon\nu |C|>0,
$$
with $\nu>0$ a lower bound from $n$. At $B=b_*q$
the analogous lower bound for $B$ gives strict
positive sign of the scalar test, taking $\eta$
small after $\epsilon$.

On the simultaneous roots the displacement (5) is
nonzero and points uniformly close to $W(Y)$.
By (1) and compactness $H(Z)>H(Y)$, so neither
end of $Z$ is possible. At the ends of $Y$,
(2) puts $Z$ strictly inside the corresponding
disk, again impossible. These estimates use only
the proximity in direction and the small displacement.
All strict inequalities have margins for the
particular compact support $I$.

At each parameter of $C$ the three-dimensional
degree modulo two on $Y,Z,B$ is therefore odd.
Indeed use (5) and then replace the scalar equation
by the signed linear parameter of the $B$ interval
using its two end signs. After eliminating this
equation close $Z$ by the stated two radial segments.
The added segments have no roots against
$Y+\epsilon n(Y)$ by the strict increase of $H$.
On the resulting cylinder the degree is the difference
of winding parities at the two perturbed ends,
which are in the opposite-parity disks by (2).
This is just the computation of EP IV §7 with
one pin held fixed throughout the degree calculation.

At the original equations every limiting root
has both diagonals bounded below for this test.
The long diagonal is bounded below by the quadrant
and the short one by (3). The odd degree, with all
the side faces clear, gives a compact connected
subset of roots projecting over the whole $C$
parameter interval on each sufficiently late
actual system. This follows by clopen separation
between the two end faces and invariance of degree
in the separated part. Take limits with component
records on the paths at the fixed stage, preserving
all plane positions. The resulting compact connected
family contains the entire limiting support of the
chosen $C$ path in its $C$ projection. Every member
uses a gate at $A,P$ or $C$, since $B$ is a genuine
passage and the areas collapse. Only these three
kinds of gate subsets are needed when applying G.

Here is the classification needed at such a fixed
stage. The strict angular margin for the long
direction
$$
                     e=(P-A)/|P-A|
$$
above $\theta/2$ holds uniformly for all sufficiently
late stages, since both $Y,Z$ are in that sector
with fixed slack in the second limit. Also
$e\cdot q>0$ with a strict margin for this test.
Indeed at vector roots $(Y+Z)\cdot B\ge |B|^2$
in the second limit, and $B=0$ is impossible at
simultaneous roots. By smallness of the arms a
square is impossible.

On any principal assignment carrying a **nonconstant**
connected subfamily the $B$ position must move.
To see this, some one-gate component has nonconstant
plane tuple, by the finite closed union property for
dimension zero and the totally disconnected record
fibers. If $B$ and a gate at another slot were fixed,
two adjacent fixed slots allow only finitely many
positions of the next slot on the assigned line or
noncircular conic, by the circle equation. Two
opposite fixed positions put the remaining slots on
the bisector, giving only finitely many choices as
the assigned supports are nonlinear or distinct
lines. Thus the $B$ projection contains a nontrivial
interval along $q$. In particular a principal
assignment gives $C$ parallel or perpendicular to
$q$. The perpendicular case uses the zero level
of the short pair in a mixed assignment.

In the alternative with mirrors the entire direction
$e$ is constant. For detail, if it were not, G §§5–6
would give a nontrivial connected principal part
off the common direction, on an assignment attached
to it, mixed or a fan. As just seen it must be mixed
with $B,C$ on perpendicular lines, one along $q$.
At attachment one of them is at their intersection
and the other on its prescribed line. The long
direction at that tuple is parallel or perpendicular
to $q$, impossible by the two strict margins.
This also covers a connection to a tangent node
as in G §6c.

In coordinates with first direction $e$, write
$(x,y)$ for the center. Then $y$ is constant on
the family. Otherwise restrict to a connected
crossing of a small closed interval of values of
$y$ avoiding the ordinates of all the $A,P$ gates.
Only the $C$ gate remains, hence $C$ is constant
there. Since $e\cdot q>0$, the equality
$e\cdot B=e\cdot C$ fixes $B$, impossible.
It follows that $C$ lies on the reflection of the
line of $B$ across the line of ordinate $y$.
This proves the line test at the fixed stage,
including the trivial case of a constant plane tuple.
Take the second limit using compactness of the
lines meeting the bounded disk. The direction
description follows from the uniform angular
margin and $e\cdot q>0$ in the limiting test.

#### 5. Elimination of angular oscillations

Apply the test with $\theta$ the upper limiting
angle of the off-ray arm in §2. If there is also
a strictly lower limiting angle, choose a threshold
$\theta_0<\theta$ strictly above the lower one
and strictly inside the range of (3). On an
arbitrarily short punctured end portion choose
three ordered free times strictly below, strictly
above and strictly below this threshold, respectively.
This follows from the definition of the two limiting
angles and §1 for the corresponding half-planes.
All intermediate positions can be required to have
norm strictly below $\eta$ and angle below
$\theta+\eta$, by upper semicontinuity at zero
and the upper limit.

On the actual stage paths trim between the last
crossing of the threshold before the middle time
and the first subsequent one. These subpaths are
in a compact time interval avoiding the endpoint
at zero, so their limiting images are away from
zero and, by §2, from the line of $q$. They
satisfy (3), including the two threshold ends.
They retain a whole small time interval about the
middle visit, by upper semicontinuity at that free
time. By §4 their limiting support is on a line.
The two ends on the threshold ray must be the
same position, since the support contains the
point of strictly higher angle. But the projected
walk between these two limiting times is now
confined to the quotient of this line interval
and is nonconstant. This contradicts O §1,
including when the two end positions have
nontrivial time fibers.

Thus the arm has limiting direction $v$. Every
sufficiently short compact punctured time interval
of the arm now satisfies the line test. Use the
full paths on these intervals, with nested intervals
exhausting a short open arm. They give a single
line by overlap and absence of pauses. The line
must pass through zero by convergence. It cannot
be the line of $q$ by the off-ray condition, so
$\theta>0$. The reflection alternative in §4
would give a line angle strictly above $\theta$
and at most $\pi$, impossible for this ray.
The only remaining direction is perpendicular to
$q$, as claimed.

Both arms cannot use the same ray by the unique
free visits, or by O §1 and the free-interval
theorem. Applying the argument to each proves
the claim.

### II. The two axes and the level comparison

Now take the original coordinates $X,Y$ on the two perpendicular
rays, so $F$ is in the closed first quadrant. We also use $x,y$
for these coordinates when speaking of a single position.

#### 1. The axes

By C Theorem 5 all sufficiently short axial intervals at zero are
genuine separately on each side. Suppose $X=(u,v)\in K$ is small,
$uv\ne0$, and $D(X)>0$. Hold the $A$ position at $X$ in the limit.
The targets
$$
  P=(p,0),\qquad p=-\operatorname{sgn}(u)\sqrt{D(X)},\qquad
  B=(u+p,0),\qquad C=(0,v)
$$
are interior to genuine intervals. They solve the midpoint and
orthogonality equations. The latter, after elimination of $B,C$,
has a simple zero in $p$, and both diagonals are nonzero.
Thus a product of three small true intervals gives a nonzero
degree and area bounded away from zero. Here and below an odd
degree on indicated limiting intervals is available on the
original curves since one can straighten the small transverse
errors and then reparametrize by straight interpolation on the
intervals, preserving boundary clearance. The same test with
coordinates interchanged handles $D(X)<0$.

Hence the only possible extra positions near zero are on the
diagonals. Such a position sufficiently near zero would give
a whole interval on its diagonal by first exit on the original
curves. In fact a connected component of $K$ in the closed
small disk through the position reaches its boundary, so an
arbitrarily close sequence of extra positions gives diagonal
segments down to zero. Reflect coordinates to use the positive
diagonal. Take small $u>0$ and
$$
  A=(u,u),\qquad P=(p,0),\qquad B=(0,-p),\qquad
  C=(u+p,u+p),\qquad p=(1+\sqrt3)u .
$$
Again the other three positions are on genuine intervals,
and the remaining scalar $2u^2+2up-p^2$ has a simple zero.
This is impossible. The four axial intervals at zero are
therefore free. Each is already used on one of the two
excursions. No further excursion can meet zero by absence
of pauses and uniqueness at free positions.

The initial arms are strictly monotone by O §1. For now
take $a,b$ as suprema of their lengths before first
leaving their respective rays. In any compact interior part of either signed
horizontal arm, $K$ locally lies in the union of the axis and
finitely many levels
$$
                             D=d^2,\qquad 0<d<a .              \tag{1}
$$
Indeed apply the first test with $X$ near the axis. The two
small shifts are on genuine intervals as before. Only the
opposite position $p$ might fail to lie in the interior of
a genuine axial interval, and it has only finitely many such
values by C Theorem 5. The same conclusion on the vertical
arms uses levels $D=-d^2$, $0<d<b$. This argument applies as
soon as the geometric signed intervals are present, whether
or not every position is attained at a singleton time.
In particular only finitely many interior positions on either
arm can be nonfree.

#### 2. Regular levels of $D$

Use C Appendix A7 with the indicated quadratic in place of a height.
Off a countable list, a level strictly crossed by any compact
continuum in $K$ has arbitrarily small genuine crossings
near some position of that continuum on the level.

For completeness exclude zero, all levels carrying nontrivial
arcs in $K$, and the values at the ends of a finite covering
by genuine intervals of each maximal geometric straight
interval. These lists are countable by C, since each nonlinear
level arc has free subarcs. Also exclude the values at all
stationary points of $D$ on the listed lines. For each rational
disk and rational pair of levels, if a finite chain of traces
in the disk connects below the lower level to above the higher
one, choose such a chain with one joining position per change.
Exclude $D$ at all these joining positions.

Given a strict crossing, take connected crossings of shrinking
closed bands about the chosen level by clopen separation.
A subsequential limit is a point since a nontrivial connected
subset of that level would contain an arc. At a flat point
first exit gives a geometric line interval there, hence a
genuine interval through the point by the exclusions. It
crosses the level. At a nonflat point use the finite stars
of EP II §1 on a small closed neighborhood missing the
exceptional set at the chosen scale, inside any prescribed
rational disk about the point. The stars through that point
join all sufficiently close positions by finite chains
inside the disk. This gives a preselected chain crossing
the level and thus one genuine crossing by the exclusions.

The algebra used with this observation is
$$
 \begin{gathered}
             A=-Y,\qquad P=Z,\qquad B=(u,0),\quad C=(0,v),\\
        u=Z_x-Y_x,\qquad v=Z_y-Y_y,\qquad D(Z)=D(Y).
                                                               \tag{2}
 \end{gathered}
$$
For distinct sufficiently close first-quadrant positions
of equal nonzero level, both shifts are nonzero and interior
to the short genuine intervals at zero. One of $-Y,Z$ may
be any position of $K$. A genuine strict crossing of the
common level sufficiently near the other position is
impossible. Indeed use that crossing and the two axial
intervals in the product degree, with the midpoint equations
eliminating the axial parameters. The remaining scalar
changes sign strictly, and both diagonals have lower bounds.

#### 3. The physical walk away from the diagonal

We first show that every nontrivial time fiber lies on $D=0$.
Indeed every nontrivial time fiber is a straight interval
contained in a maximal collapsed interval. By P §6 it
contains an inner interval approached by connected
traversals off the supporting line. If $D$ varies choose a small
inner interval on which it is strictly monotone. Choose
a genuine or connected limiting traversal off the line
so close that its $D$ range strictly covers an open interval
of these inner levels. At a regular such level use §2
on the traversal. The corresponding point on the straight
interval has its negative on the other excursion. This
contradicts (2), since both shifts are arbitrarily small
and nonzero at the two distinct positions on the level.
The same argument applies to any straight interval contained
in $F$ approached from either side by connected traversals
of any fixed strict inner interval. The off-line positions
need not be on the excursion. It suffices to work close
to an inner point with both coordinates positive, since
segments on either axis are covered by §1. In fact at an
axial point the same test works directly with the nearby
off-axis position since the large coordinate remains of the
same sign and the small shift is nonzero.

Hence $D$ must be constant on the approached interval,
so the supporting line is a zero line of $D$.
The same argument applies to the negative excursion.

It follows that $h=D$ on the time fibers of our excursion
is continuous and that the physical position itself is
continuous where $h\ne0$, by compactness of the time graph.
Near any such time use a small time interval with small
physical diameter and $h$ bounded away from zero. Its image
contains no simple closed curve. Otherwise $D$ is nonconstant
on that curve. Between a minimum and a maximum its two
arcs strictly cross a common regular level at distinct
positions. Apply §2 to one arc and take the negative of
a level position on the other, contradicting (2).

The time interval therefore maps injectively. Indeed any
repetition would give a subloop with a small free graph
arc traversed just once in its interior by W and the
free-interval property. Joining the ends of a smaller
open subarc by the rest of this loop gives a simple arc
outside that open subarc, thus a simple closed curve.
Also $h$ is monotone on the small time interval. A strict
reversal would give two disjoint time intervals strictly
crossing a common interval of levels, again impossible
by (2) and injectivity.

### III. Finitely many repeated and collapsed visits

**Claim.** There are only finitely many times of the matched
walk over nonsingleton quotient fibers, and only finitely many
times at multiply visited quotient positions. In particular
the projected walk is a finite graph walk with no retraced
edge. At a collapsed visit one can still have an oscillating
approach in the plane.

The strongest point needed is that genuine small *circuits*
cannot accumulate on a segment of the diagonal. The proof
synchronizes their two arms using height parallel to that
segment. Then one arm just outside a hyperbola on the
other arm gives three moving contacts on a common nonlinear
support, forbidden by G.

#### 1. Local facts

Work on the positive excursion with support $F$, using the
negative one for reflected positions. The only other
excursion is its negative by Part II §1. Put
$$
   D=x^2-y^2,\qquad u=(x+y)/\sqrt2,\qquad v=(x-y)/\sqrt2 .
$$
Thus $D=2uv$. By Part II §§2–3, $h=D$ on physical
time fibers is a continuous function of time. A nontrivial
time fiber is contained in $v=0$. No sufficiently small
simple circuit lies in $F$, since $D$ is nonconstant on
any such circuit, and the two arcs between a minimum and
a maximum would cross a common regular nonzero level
at distinct positions, violating the tiny-axes test (2)
of Part II. Here and below we can use a single
positive distance threshold $\delta_0$ for that test,
smaller than the lengths of the genuine signed axial
intervals near zero. At a common nonzero level the two
shifts in the test are nonzero whenever the two
first-quadrant positions are distinct.

Every visit to a nontrivial quotient fiber has nontrivial
physical time fiber. Indeed S gives finitely many visits
to this fiber and describes each of the two adjacent
cluster sets. A singleton time fiber would require the
two sides to be the same free axial approach, repeating
free positions. Consequently each visited nontrivial
quotient fiber is a segment of the diagonal. All other
times have ordinary physical positions, continuous there
by the closed time graph.

On every time interval with whole physical image of
diameter less than $\delta_0$, $h$ is monotone. For
detail, a failure gives two disjoint closed time intervals
strictly crossing the same open range away from zero.
Take smaller intervals crossing a smaller range, on
which all levels have the same nonzero sign. Here
the positions are continuous. Each interval is
injective, since a repetition gives a subloop with
a unique free open subarc in its interior, hence
a simple circuit as in Part II §3. Nor can
two such arcs have two common positions. Their
intersection contains no open interval of either
arc since any such interval contains a unique free
visit. Given two common positions one can thus take
a component of the first arc outside the second between
them and close it by a subarc of the second, producing
a simple circuit. Choose a common regular level avoiding
the single possible common position and use the
tiny-axes test. This proves monotonicity.

The projected walk is injective on each such small
time interval. If two visits coincide they have the
same $h$, which is therefore constant between them.
On a nonzero level the image is on a hyperbola, so
a repetition would repeat a free interval. On level
zero the image is on the diagonal and O §1 applies.

#### 2. Only finitely many collapsed visits

On any compact geometric line interval $I$ in $K$
there are only finitely many nontrivial collapsed
fibers meeting it in nontrivial subintervals. Otherwise
use disjointness to take a sequence of shrinking
collinear fibers tending to a position on $I$. Apart
from at most two, the fibers are contained in $I$.
Take a side of approach and an interval from the
limiting position on that side which is a genuine
trace by C Theorem 5. In each of infinitely many
fibers there is a portal on the same chosen side
of the line by P §6. Choose one $J$ sufficiently
close and then another $J'$ still closer to the
limiting position, so that $2J-J'$ lies strictly
inside this genuine interval. This is impossible
by the comparison of P §2 with no clipping or joins.
Indeed the abscissas of the two inputs are strictly
separated, and both horizontal outputs have strict
margins on true traversals.

If collapsed visits accumulate at a collapsed visit,
S rules this out. On either side sufficiently close
to the time, the visits are either free axial or
strictly off the diagonal. Otherwise the accumulation
time has ordinary position, and has an interval of
small physical diameter about it by upper semicontinuity.
All the collapsed visits have $h=0$, so by §1
the interval between two such visits is on the
diagonal. Infinitely many distinct visits accumulating
would give a compact diagonal interval in $K$ meeting
infinitely many distinct nontrivial collapsed fibers
in nontrivial intervals. Indeed use the closed interval
from the accumulation time to one of the visits,
and its connected physical image, using S for
finiteness of visits to each fiber. This is impossible.

#### 3. A small-gap comparison near the diagonal

Consider simple circuits $J_i\subset F$ converging in
the sense of inclusion to one fixed nontrivial collapsed
segment $I\subset\{v=0\}$. Thus $\max_{J_i}\operatorname{dist} (\cdot,I)\to0$. We assume each circuit lies strictly on
one side, say $v>0$. The other case follows on swapping
$x,y$. There are fixed bounds $0<c<u<C_0$ on this
neighborhood, since the matching center is an ordinary
position.

Call a value of $v$ regular if the regular-level property
of C Theorem 6's proof applies to $v$, and omit also
the local extremum values of $v$ on all the $J_i$.
There are only countably many exclusions. At a regular
value each circuit position has arbitrarily small
genuine crossings of that level arbitrarily near it.
Indeed every small connected neighborhood in the
circuit strictly crosses the level, so use the
regular-level property there.

There is a number $\eta_*>0$ such that for each fixed
$0<\eta<\eta_*$, all sufficiently late circuits have
no pair of positions at the same regular $v$ with
$$
                         \eta\le |u-u'|\le2\eta .              \tag{1}
$$
To verify this, partition the interval $I$ into finitely
many genuine intervals by C Theorem 5. Take $\eta_*$
so small that $20\eta_*$ is below the length of every
part. If (1) occurs along a subsequence, take limits
of the two abscissas in $I$. One order of the limits,
say $r,s$, has both $r$ and $2r-s$ strictly inside
one genuine part. Indeed if a partition point or
endpoint is within $4\eta$ of either position, order
the pair with $r$ farther from this point, otherwise
either order works. In a tie take either position.

Now use EP I §3 (4), with that order. The crossing at
the first abscissa can be taken arbitrarily small,
and the second position is held fixed. The two
horizontal outputs approach $r$ and $2r-s$ as the
circuit heights go to zero. Both targets have room
on the genuine interval. The separated abscissas
make the radical positive, and the positive common
height at the fixed test gives positive diagonal
bounds. This is impossible, proving (1).

#### 4. Synchronizing the two arms of a circuit

Split each $J_i$ into two closed simple arcs from
a minimum to a maximum of $v$. Use parametrizations
$R_i,S_i$ on $[0,1]$ in this same direction. There
is a compact connected subset $E_i$ of the parameter
square from $(0,0)$ to $(1,1)$ on which
$$
                       v(R_i(s))=v(S_i(t)).                    \tag{2}
$$
Indeed if the extreme values are reached only at the
ends, use the two strict signs on the opposite pairs
of sides off the two corners, or the crossing lemma
in the square. For an elementary formulation, approximate
the heights by piecewise linear ones with generic
interior vertex values strictly inside the two extremes.
The zero set of their difference on the triangular
grid has a polygonal path between the corners because all
interior vertices of the zero set have degree two,
and the two corners have degree one. Hausdorff limits
give the claim including repeated extremes. The
projections are the two full intervals.

We have
$$
            \sup_{(s,t)\in E_i}|u(R_i(s))-u(S_i(t))|\to0 .      \tag{3}
$$
Otherwise take a compact connected crossing of the
band (1) by this difference in absolute value, using
that the endpoints are zero. By §3 the common height
on each such late crossing takes values only in
the countable exceptional set, hence is constant.
Neither of the two abscissas can move a fixed
positive distance on these crossings. Indeed that
would give horizontal geometric intervals of fixed
length at positive heights tending to zero, impossible
by C Theorem 5 and EP I §1. This proves (3).

For clarity, in the polygonal proof of (2) one can
triangulate the rectangular grid of the two one-variable
partitions, taking diagonals avoiding the two corners
in their incident rectangles. The only grid vertices
of zero value are the two prescribed corners. Their
two edge neighbors have opposite signs. Thus the
indicated polygonal path indeed exists.

#### 5. A minimum hyperbola and the other arm

Assume each $J_i$ consists of at most two simple subpaths
of the actual limiting walk in the open half-plane $v>0$.
We now show that the sequence is impossible. Reversing
subpaths in the use of the walk is permitted.

Let $M_i>0$ be the minimum of $D$ on $J_i$. Each component
of this minimum level is a closed subarc of diameter
at least $\delta_0$. In fact a singleton component or
a shorter subarc would have a small open arc around it,
still of diameter below $\delta_0$, with values above
$M_i$ on both sides. Two distinct positions strictly
crossing a common regular level nearby contradict the
tiny-axes test, using the two disjoint crossing subarcs.
The whole circuit cannot lie on a single level.

Fix one such minimum subarc. Its $u$ projection has
length bounded below independently of $i$, since
$v=M_i/(2u)\to0$ uniformly. Its interior is on just
one of $R_i,S_i$ since $v$ is strictly monotone on it.
Use $R_i$ for this arm. After a subsequence there is
a fixed nontrivial compact inner interval $[p,q]$ of
its $u$ coordinates, with a larger closed interval
$[p',q']$ still in the interior with fixed slack.
We can arrange that the $u$ coordinates of all points
where the two subpaths of the walk are joined are
outside $[p',q']$, also with fixed slack. This follows
on taking limits of those at most two coordinates
before choosing the inner intervals.

Over the part of $R_i$ with $u\in[p,q]$ on this
minimum subarc take a compact connected crossing
in $E_i$ from one end of this part to the other
and staying over it. Such a crossing exists by
clopen separation, using the first projection.
Its second projection is a closed parameter interval
on $S_i$ giving a subpath $X$. This interval misses
the join positions by (3). It is therefore a subpath
of the limiting walk. Uniformly on it,
$$
 \begin{gathered}
     p-o(1)\le u_X\le q+o(1),\qquad
       D(X)>M_i,\qquad D(X)/M_i\longrightarrow 1,\\
                    \operatorname{osc}(u_X)\ge q-p-o(1).
                                                               \tag{4}
 \end{gathered}
$$
Indeed (2) identifies its height with that of a paired
point of the minimum subarc. Then (3) gives (4), since
$D(X)=M_i$ would force identical positions in the
interiors of disjoint arcs.

#### 6. Three contacts on the same nonlinear support

Use $M=M_i$ and the closed level arc $D=M$ over $[p',q']$.
For fixed large $i$ and each $X$ in (4) there is a
unique positive rhombus of the following order, with
one opposite pair $A,P$ on the level arc, $u_A<u_P$,
and the other pair $B,X$ with $B$ on the same arc.
Use
$$
      E=u^2-v^2=2xy,\quad E(B)=E(X),\qquad
      O=(X+B)/2,\quad
      (u_{A,P},v_{A,P})=(u_O,v_O)\mp
                    \sqrt{1-M/D(O)}\, (u_O,-v_O).
                                                               \tag{5}
$$
The equation for $B$ has a unique solution on the
positive branch near $X$, since $E$ is strictly
increasing in $u$ there. More explicitly $X$ has
both coordinates strictly larger than $B$ because
$E(X)=E(B)$ and $D(X)>D(B)$. Thus $D(O)>M$ and
the square root is positive. The formula follows
from $D(A)=D(P)$ and the midpoint, which give
$P-A$ parallel to $(u_O,-v_O)$. Orthogonality is
then equivalent to $E(B)=E(X)$.

Uniformly as $i$ increases, $u_A,u_P,u_B=u_X+o(1)$
in the sense that each of the three differs from $u_X$
by $o(1)$. Indeed $v_B,v_X=O(M)$, $u_B-u_X=O(M^2)$,
and $D(O)/M\to1$. All three contacts are strictly
inside the enlarged arc. For fixed $i$ the diagonals
have positive lower bounds on this compact pin path.
The solution has nonzero three-variable degree, since
the two different tangents at $A,P$ are independent
in the midpoint equation and $E$ varies with nonzero
derivative at $B$. The ordered version uses the domain
$u_A<u_P$, with its diagonal face clear. On that
face $O=A=P$ cannot be assumed to satisfy $E(B)=E(X)$,
so use instead the continuous scalar test
$$
                    (u_A+u_P,-v_A-v_P)\cdot(B-X)=0 .           \tag{6}
$$
For distinct points of the prescribed level arc this
is equivalent to orthogonality at midpoint roots,
but it is nonzero on the diagonal there because a zero
would give $E(B)=E(X)$ and then $D(O)>M$.
Choose a small positive lower cutoff on $u_P-u_A$
strictly below all ordered solutions, and use the
actual scalar orthogonality on this trimmed domain.
The replacement (6) on the limiting level arc has
the same zeros as the actual scalar after trimming.
Thus the degree on the trimmed domain is odd, with
all boundary faces clear. The cutoff can equally
be imposed in the true time parametrization of the
arc since its $u$ coordinate is strictly monotone.

Use the four prescribed subpaths of the stage walks.
On each of these closed subpaths every time has an
ordinary position, so convergence in the two limits
is uniform in physical positions there. The odd degree
continues across the whole pin interval. Take a compact
connected family projecting across that interval on
the original paths by clopen separation, and take
the fixed-stage limit with records. At each sufficiently
late fixed stage every member uses a gate and G applies.
All limits as stages tend to infinity obey (5).

Here the directed long-slot unit vector $e$ along
$P-A$ has slope in the $(u,v)$ frame equal to
$$
                      -\frac{v_O}{u_O}
                    =-\frac{M}{2u_X^2}+o(M) .                 \tag{7}
$$
This estimate follows from (4)–(5) and is uniform.
Consequently for fixed sufficiently large $i$ and
all sufficiently late stages its diameter in the
connected family is at least $\gamma M$, for a
constant $\gamma>0$ independent of $i$. Use the
two positions near $p,q$ in (4). By G §6c there is
a compact connected subfamily on a single principal
assignment with direction diameter at least
$\gamma M/4$. Pass to a subsequence in the stages
with $i$ fixed and take limits of these subfamilies.
By (7) the $u_X$ range on the subfamily limit has
length bounded below independently of large $i$.
The same holds for each of $u_A,u_P,u_B$ by (5).

For fixed such $i$ the latter three projections
therefore have positive quotient diameter, being
nontrivial intervals on a nonlinear conic. The
record property EP III §3 and W §5 give only finitely
many possible assigned supports for each of the
three slots across these late stages. Fix them on
a subsequence. By finite intersection all three
must be the same nonlinear hyperbola $D=M$.
No principal assignment permits this. This proves
the asserted impossibility of the sequence of circuits.

#### 7. Repeated visits

Suppose there are infinitely many repeated visits
in the quotient. Each quotient position has only
finitely many visits by S at a collapsed segment
and by local injectivity at an ordinary position.
Take distinct repeated positions tending to a single
position $z$ and pairs of their times tending to
$s,t$, respectively. It suffices to work on the
positive excursion, since away from zero it cannot
share positions with the negative one. Indeed all
visits to nonsingleton quotient fibers are on the
diagonal and such a fiber cannot meet both excursions
without containing zero.

First let $z$ be ordinary. By §1 the times $s,t$
are distinct and have disjoint neighborhoods where
the physical images have arbitrarily small diameter
and $h$ is monotone. If the repeated positions have
infinitely many distinct levels, choose two such
pairs sufficiently late to obtain a common open
interval of strictly crossed nonzero levels. Use
the argument of §1 on the two neighborhoods, with
union of diameter less than $\delta_0$, to get
a contradiction. Otherwise on a subsequence the
level is constant. It gives a common traversed
interval of the level arc on both neighborhoods,
since both are monotone in $h$. For a nonzero level
this repeats free positions, and at zero the same
follows from O §1 applied to two distinct common
quotient positions on the diagonal.

Finally let $z$ be a collapsed segment $I$. By S,
on a sufficiently short one-sided neighborhood at
each of $s,t$ we have either free ordinary visits
along the axis of $I$ or positions strictly on
one side. Choose the relevant sides by subsequences.
Free visits cannot repeat. Hence both approach on
the same strict side, and after swapping coordinates
we have $v>0$. Use two successive distinct repeated
positions of the sequence. They are connected by
a subpath on each of the two chosen time neighborhoods.
These subpaths avoid the diagonal and converge in
the sense of inclusion to $I$. If $s=t$ and both
times approach from the same side, use instead the
single loop between the two occurrences of each
repeated position on that side.

If any one of the indicated subpaths has a repetition,
choose a shortest closed subinterval between repeated
positions on it. Such a minimum exists by local
injectivity on the compact subpath, and gives a
simple circuit. Otherwise the two simple subpaths
between the two distinct positions lie on disjoint
time intervals and cannot share an open subarc.
Close a component of the first outside the second
by a subarc of the second, as in §1. In all cases
we have the sequence excluded by §§3–6. This
proves the claim.

### IV. Ordinary repetitions and their two windows

#### 1. The four germs

Every visit to any repeated ordinary position away from the
matching center has four possible types of one-sided germ.
There are at most one strictly higher and one strictly lower
germ of $h=D$ at the position, by Part III §1 applied to
one interval in each of the two proposed germs. Indeed if
both were higher or both lower, they would strictly cross
a common open interval of levels and the tiny-axes test
would give a contradiction, since two common positions on
the two small intervals would create a small circuit.
Here use sufficiently small pieces with disjoint interiors
in time. On any side with $h$ constant initially there is
a germ on the level arc, in one of its two directions,
and there is at most one of each by unique free visits
and O §1. The alternatives exhaust the germs by local
monotonicity and injectivity of Part III §1. At a
diagonal ordinary position the level arc is the diagonal.

There must therefore be exactly two visits, with one of
each type of germ. At an axial position off the matching
center only one of the two constant germs is possible,
so no repetition occurs. The two constant germs at a
repeated ordinary position must belong to different
visits. Otherwise the passage across the level and the
passage along it would cross stably near the repetition.
One can use a narrow rectangular chart along the level,
choosing a short crossing of its sides inside the
horizontal range of the level traversal. Since the
positions are ordinary in small neighborhoods by
Part III §2, this is impossible by the Jordan
approximations. Thus each visit uses one varying side
of $h$ and one side of the level arc.

#### 2. Fixed-stage windows

Let $m$ be any ordinary repeated position, $H=D(m)$. There are
only finitely many such positions in the whole excursion by
Part III. At $m$ we have the four simple walk germs of
§1. Use the names $L_+,L_-$ for the two germs
on $D=H$ and $G_+,G_-$ for the ones on its two strict sides,
respectively. Each of the two visits uses one $L$ and one $G$.
Take two small closed time windows, one about each visit,
with all their positions ordinary, in which these assertions
hold. Shrink so that they have positive separation in each
time direction on the circle and no other repeated time.

In a sufficiently small neighborhood of $m$, for all levels on
either side sufficiently close to $H$, except countably many
levels, the position in $K$ on that level is unique and belongs
to the indicated $G$. This uses the reflected walk germ and
the tiny-axes test of Part II §§1–2. Both original
coordinates are strictly positive by §1, so
at a common level both coordinate shifts are nonzero if either
is. We also exclude plateau levels of these germs.

Each $L$ is free in a punctured neighborhood. Every open interval of
the level germ contains a free subarc by ordinary times
and W. For $H\ne0$ one can also apply C Theorem 4. Explicitly, about
any fixed position on $L$ other than $m$ take a small closed disk
missing both $G$ germs and meeting only exceptional levels, using
the preceding paragraph. Every disk component reaching its inner
half has constant level and reaches the boundary. Distinct levels
accumulating at the indicated position would therefore give a
fixed nontrivial subarc of $L$ approached throughout by the other
levels, impossible.

Here is a useful strengthening of the regular-level observation.
Every connected compact subset of $K$ in this small neighborhood
from $m$ to a point on the higher side contains a whole initial
subarc of $G_+$, and likewise on the lower side. Indeed it contains
every intervening regular position. At a plateau of $G_+$ between
two such levels take a connected crossing between regular levels
tending to its two sides. Such crossings exist by clopen separation.
Their limits are connected in the level arc and contain the two
ends of the plateau by local monotonicity and injectivity. They
therefore contain the whole plateau. Regular positions, their
limits, and these plateaus exhaust an initial subarc.

At every sufficiently late fixed stage, in the first limit, the
two indicated closed time-window supports meet **only in $m$**.
To check this, choose ends of each window a short way along its
two germs. The end on $L$ lies on that level exactly at the late
stages by freeness. The other end is strictly on its designated
side. The connected window therefore contains points on its
designated $G$ at regular levels tending to $H$, hence $m$ and
a whole initial $G$ subarc. It contains its $L$ subarc to $m$
as well. For instance any omitted intermediate position on this
free subarc separates the end from $m$ in the local portion,
as the subarc is free all the way to the outer boundary of a
slightly larger neighborhood. Neither window can reach the
wrong strict side, as then it would contain a free interval
common with the other, contrary to W §4. Neither can enter a
punctured subarc of the other $L$ near $m$, by the same freeness
and disjointness. Take all windows well inside the neighborhood
of these assertions. The same argument applies to the negative
excursion.

In particular a position $m$ here is in a countable list
independent of the gates, once one lists the axes in $K$ and
uses their intersection for the origin. For a nonlinear level
list all its supported arcs and all their points isolated in
the relatively closed set of nonfree points. For a linear one
the two strict sides force nonflatness at $m$ by the connected
window supports. Use C Theorem 5. We exclude the listed
positions as gates, and require that for each such $m$ the
other position $2m-g$ of any gate $g$ avoid the same list and
the other gates. We may similarly exclude any countable list
of positions or their reflections about these $m$. We use
all listed intersections of different conic or linear
supports, and the exceptions of C Theorem 5 on the lines,
including endpoints of the maximal intervals. In particular
if a gate or its reflection is on a nontrivial straight
interval containing it, it is interior to a genuine interval
of that line.

#### 3. Two possibilities for the higher germ

Suppose $m=(s,t)$ with $s>t>0$, interchanging original
axes to arrange $H=D(m)>0$ when this level is nonzero.
Use $E(X,Y)=2XY$. By §2 we can take the two punctured
germs of $D=H$ at $m$ to be free, and also to have
genuine intervals through every point. For the latter
assertion there is at most one exceptional point on a
connected free open arc. Between any two proposed exceptions
start on the original curve near an intermediate position
and go to the first exit from a slightly longer compact
subarc chart. A limiting passage covers a neighborhood
of at least one of the two proposed exceptions. Trim
the punctured germs at any such exception.

For $X$ on the higher germ sufficiently near $m$, make
three contacts $U,V,B$ on the level arc $D=H$ by the
formula of Part III §6, with $U,V$ the opposite
pair and $B$ opposite $X$. The same construction
applies near a fixed positive level. Explicitly take
$B$ near $m$ with $D(B)=H,\ E(B)=E(X)$, unique
by strict monotonicity along the arc. Then both
$u,v$ coordinates of $X$ exceed those of $B$
and $D((X+B)/2)>H$. The square-root formula gives
$U,V$ tending to $m$ from within the available
arc, and fixing $X$ gives a transverse three-variable
solution by the two distinct level tangents and
strict variation of $E$. Thus at least one of
$U,V,B$ must be $m$, or there is a true positive
rhombus.

When $B=m$ this puts $X$ on $E=E(m)$, perpendicular
to the level $D=H$. When $U=m$ or $V=m$ use local
orthonormal coordinates with $m$ as zero, level arc
$\gamma(z)=(z,f(z))$, and higher side upward.
Here $f(z)=\kappa z^2+O(z^3)$ is real analytic
with $\kappa>0$. Then
$$
     B=\gamma(t'),\qquad
     X=\gamma(p(t'))-\gamma(t'),\qquad
                       p(t')=2t'+O((t')^3).
$$
Indeed the two ends at equal chord distance from
$\gamma(t')$ are zero and $\gamma(p(t'))$.
The signed chord length from parameter $t'$ to
parameter $z$ is $(z-t')$ times a positive
analytic function $1+O((|t'|+|z|)^2)$, so this
is the unique local solution and is analytic.
This second arc has horizontal derivative one
at zero and height $3\kappa(t')^2+O((t')^3)$.
The possible open one-sided germs just found
are disjoint near $m$. The higher walk germ is
therefore one of them, by connectedness. None
is straight.

#### 4. The stationary alternative forces tangency on the other side

In the second alternative of §3 the interior
germ on the walk must approach along the tangent
line of $D=H$ at $m$. We mean that no limiting
direction off that line is possible.

Use local orthonormal coordinates with origin $m$
and level graph $\gamma(z)=(z,f(z))$,
$f(z)=\kappa z^2+O(z^3)$, $\kappa>0$. The higher
$D$ side is above. Choose the horizontal orientation
so that the stationary-contact arc is
$$
           X(t)=\gamma(p(t))-\gamma(t),\qquad t>0,
$$
where $p(t)=2t+O(t^3)$ by equality of the two
chord lengths from $\gamma(t)$.
For a fixed small such $t$ one has an exact
positive solution with $A=0$, $B=\gamma(t)$,
$P=\gamma(p(t))$ and opposite pairs $A,P$ and
$B,X$. Allow now $A=(a,b)$ near zero. Solve
$$
                   |\gamma(z)-A|^2=|X(t)-A|^2
$$
near $z=t$ and the horizontal midpoint equation
for the parameter of $P$. These eliminations
have invertible derivative since
$t+f(t)f'(t)>0$. The remaining scalar is
$$
    G(A,t)=b+f(z+X_x(t)-a)-f(z)-X_y(t) .
$$
It is analytic there. At $A=0$ one has
$z_a=O(t^2)$ and $z_b=O(t)$ by differentiation
of the squared distances. Consequently
$$
 G(0,t)=0,\qquad
 G_a(0,t)=-4\kappa t+O(t^2),\qquad G_b(0,t)=1+O(t^2).
                                                               \tag{8}
$$

Suppose some limiting direction of the interior
germ has strictly negative second coordinate.
The negative horizontal germ of the level arc
has $G>0$ at all sufficiently close positions.
Each of the other three germs has positions
arbitrarily close with $G<0$. For the two positive
horizontal tangents use (8), and for the remaining
germ use the indicated limiting direction,
taking $t$ small first. This holds uniformly over
a small compact interval of positive $t$, choosing
the endpoint positions after that interval.
Take a walk subarc at the visit with the negative
horizontal germ, whose limiting ends have opposite
signs and whose entire image is sufficiently close
to the origin.

We detail why a possible shrinking join at this
visit does not prevent the test. Choose the compact
$t$ interval with interior on which $B,P$ can
both be taken on genuine intervals, by density
and the analytic motion of the two coordinates.
For two distinct sufficiently small values in
its interior the gradients in (8) are independent,
since the ratio of the two entries is analytic
at zero with nonzero derivative. Thus in a
small disk about $A=0$ the only position at
which the analytic function $G(A,\cdot)$ vanishes
identically on this interval is zero, by the
inverse function theorem. Use that disk when
choosing the walk subarc. A gate cannot be at $m$ since it is nonfree and is on a listed nonlinear level,
so is excluded as a straight gate as well.

There are only countably many gates over the
stages. Choose $t$ in the interval so that
$G(A,t)\ne0$ at **every** gate in this small disk,
using isolated zeros of nonidentically zero
analytic functions. Now hold $X(t)$ fixed and
use a late stage path for $A$ and the two
genuine intervals for $B,P$. On those intervals
one may solve as above or homotope the first
two equations to the unique local targets,
with strict margins after choosing the short
$A$ path inside a sufficiently small disk.
The remaining scalar has opposite signs at its
ends, hence the three-variable degree is odd.
All solutions in the patch have positive diagonal
bounds. At the fixed-stage limit the two true
intervals give the exact coordinates of the
displayed elimination, and $A$ must be a gate,
a contradiction. This proves the tangency assertion.

#### 5. A transverse analytic interior germ

Suppose the lower germ at the repeated point is on
a regular analytic arc transverse to the level at
$m$. By §§3–4 the exterior germ is on the
complementary $E$ level, perpendicular to $D=H$.
Then the interior tangent is exactly opposite to
the exterior one. Indeed the two opposite $D$
tangents and the $E$ tangent are present. If the
fourth direction on the lower side were not
opposite the $E$ direction, three directions in
an open semicircle would have unequal successive
gaps. This is excluded by the scaled three-ray test
as in C §9a.
The same reasoning applies if the germ is only a
one-sided analytic arc parametrized up to the end
with regular nonzero velocity. The argument needs no curvature for the transverse-direction test.

In particular any straight interior transverse
germ must be normal to the level. Its line,
and the tangent of the complementary exterior
germ, point along $(s,-t)$. This statement is
local at the given repeated position, whose
coordinates are $(s,t)$ in the original frame.

### V. The bent pin and the clipped excursion

#### 1. The pin and the three-slot degree

Let $F$ be the positive excursion in the first quadrant,
starting on the positive horizontal axis and returning on
the positive vertical. We use the negative excursion of
support $-F$ and the two-stage walk, with physical time
fibers $T$. Near zero $K$ consists just of the two axes.
The walk at zero connects the positive horizontal arm
to the negative vertical and vice versa with coordinates
swapped. Indeed it cannot connect the two horizontal
arms to each other and the two vertical arms to each
other by the crossing obstruction for the Jordan circuits.
For detail, within a small square where these are the
only limiting strands, the two passages between opposite
sides would have alternating ends on the boundary after
trimming there. Uniform physical convergence holds on
these small intervals.

Traverse as pin $A$ the walk from $(a_0,0)$ down to
zero and on through the negative vertical arm, then
further into the negative excursion. Here $a_0>0$ is
small and fixed. Use a parameter interval for this
motion on which the initial positive part is followed
in reverse. For a small $\delta>0$ let
$$
              r=3a+\delta
$$
at pin $(a,0)$ on this initial part and $r=\delta$
thereafter. On $F$ take the subpath between its initial
$(r,0)$ and final $(0,r)$ positions. We call it the
clipped excursion. For each pin take the other three
slots $B,P,C$ in this order on it, allowing equality
of parameters on the boundary. Use the three real tests
$$
                 B+C=A+P,\qquad |B-A|^2=|C-A|^2 .              \tag{1}
$$
These are tests on actual stage paths with the cuts in
time specified by the limiting walk. The times of the
two ends of the clipped excursion vary continuously
with $r$. Parametrize its interval affinely by $[0,1]$,
using one fixed ordered simplex in the three parameters.

At the initial pin the degree on the simplex modulo two
is one, with the boundary clear. This persists through
the entire positive arm and at zero. Here are full
checks at the level of limiting physical positions.
Choose the small zone of straight arms first, then
$a_0,\delta$ sufficiently small. For $(a,0)$ we have
$r>3a$. On the boundary $B=P$ or $P=C$ would give
one of the other slots equal to $A$, impossible on
the clipped excursion. If $B=(r,0)$, the only possible
$C$ at equal distance from $A$ is on the same arm
at that same position, or on the vertical at height
$\sqrt{r^2-2ra}$. The same position forces equal
times and then all three equal, impossible. The
vertical alternative is outside the clip except at
$a=0$, when $P=(r,r)$ is unavailable. If $C=(0,r)$,
the only other possibility is
$B=(a+\sqrt{a^2+r^2},0)$, giving
$P=(\sqrt{a^2+r^2},r)$, again unavailable.
All three positions in these checks must be in the
small zone by (1).

To compute at $A=0$ straighten the clipped path to
two axial portions ending at a fixed small radius $R$
and the intervening quarter circle of radius $R$.
Require $R>4r$ and take it within the straight zone.
All the middle portion can be deformed staying outside
radius $2r$. Indeed its limiting positions are in
the quadrant and have norm at least $R$, so even
linear interpolation to the quarter-circle parametrization
suffices. Preserve the closed ends of this middle
portion up to vanishing errors and straighten the
axial ends within the small zone. The boundary checks
remain strict during the homotopy since the
middle portion cannot contain $(r,r)$ or a point of
norm $r$. Backtracking on the axial portions can be
removed by interpolation in their order coordinate,
since on them the limiting walk is strictly monotone.
Thus the homotopy on every sufficiently late actual
system has the claimed clearance. No convergence of
a continuous plane parametrization on the middle
portion was used.

For the model there is exactly one solution. Both
$B,C$ have radius $R/\sqrt2$ on their respective axes,
and $P=(R/\sqrt2,R/\sqrt2)$ on the circle. Two
positions on the outer circle could not give a sum
on the clipped path by the radius bound in the quadrant.
The solution has nonsingular differential by the two
midpoint equations and the strict crossing of the
diagonal by the circle. This proves the degree assertion.

#### 2. Where a continuation must go

Choose an ordinary endpoint of the pin motion on the
negative excursion with position $-Y$ of squared
norm greater than $\max_{F}|X|^2-\delta^2$. Such
ordinary positions approach the maximum by the
half-plane property of Part I §1
at a maximizing direction. At the endpoint (1) is
impossible since
$$
                 P=Y+B+C,\qquad
                 |P|^2\ge |Y|^2+|B|^2+|C|^2 ,
$$
and $B,C$ have norm at least $\delta$ on the clip.
The strict inequality survives both approximations.

A compact connected set of actual roots therefore
joins the initial face to some side of the simplex.
Indeed otherwise isolate the components meeting the
initial face by a clopen separation in the compact
root set, missing all other boundary faces. Degree
is invariant in an isolating neighborhood, contrary
to §§1–2. Use the full fixed-stage records in taking
limits of these sets. Denote the resulting compact
connected first-limit set by $H_c$. At negative pins the only possible
side exits in the limit are $B$ at its initial end
or $C$ at its final end, by the adjacent coincidences
in §1. In either case
$$
                 B,C\longrightarrow0                           \tag{2}
$$
uniformly at the exits as $\delta\downarrow0$.
Indeed $|B|^2+2Y\cdot B=|C|^2+2Y\cdot C$ in the
quadrant and one norm is $\delta$.

There is a fixed lower bound on
$\max(|A|,|B|,|P|,|C|)$ at all limiting roots for
every fixed small $\delta$, independent of $\delta$.
If all slots were in the straight zone, the two strictly ordered
axial portions there would force $B$ on the
horizontal and $C$ on the vertical. To check the
possibility that the two slots are on one arm, distance
to $A$ is strictly increasing with the arm coordinate
on the clip for every indicated pin. Equality of
two distances there forces equality of visits and
all three slots equal, impossible. The order of the
two arms is as stated. Now $P=B+C-A$ has both
coordinates strictly positive, impossible in the
zone. Also every root over pins sufficiently near
zero has $B,C,P$ bounded away from zero uniformly.
This follows at once by (1) in the quadrant and
the preceding all-small exclusion. At exits, therefore,
the pin stays a fixed distance from zero as $\delta$
decreases. All these assertions refer to the limits
first at a fixed stage and then over the stages.

#### 3. Possible collisions

For fixed small $\delta$ take a connected second limit
as in §2, retaining all physical positions **and**
time parameters. Degeneracies can only have $B=C$,
since $A=P$ puts the pin on the clipped excursion.
For distinct times of $B,C$ the common position is a
repeated physical position. There are only finitely
many, by Part III and H §4. None is axial, by Part IV
§1. For a single time of $B,C$, also $P$ is at this
time. Its fiber must be nontrivial since otherwise
$A=B=C=P$.

Write $u=(x+y)/\sqrt2$, $v=(x-y)/\sqrt2$. Each
nontrivial physical time fiber on $F$ is an interval
$[l,r']$ on $v=0$ with $0<l<r'$ and
$$
                            r'\le2l .                          \tag{3}
$$
Indeed if not choose a point $u_0$ in $(l,r'/2)$
approached by off-line positions of $K$ so that
$u_0,2u_0$ are both interior to genuine intervals
on the line. This is possible by C Theorem 5 and
the approached-interval property of a collapsed
segment. Use EP I §3 (4) holding an off-line position
near $(u_0,0)$ at a small nonzero height $v$ fixed.
For the other input take a genuine crossing of this
height on one of the short axes through zero. The two
outputs approach $u_0,2u_0$ with room on the indicated
genuine intervals. This gives a true positive rhombus
at the fixed small height, impossible.

Consequently in the single-time case $B=C$ is the left
end of this interval and $P$ is its right end, with equality
in (3) and $A=0$. Indeed $A$ is on the diagonal and
nonpositive there, and $P=B+C-A$. These possibilities
are also finite by Part III.
A collision in a nontrivial quotient fiber cannot occur.
Indeed in small flat rectangles about this position all
connected subsets through the collision have both $B,C$ on
the diagonal. The long direction $e=(P-A)/|P-A|$ has strictly
positive first component along $u$, so $B=C$ on such a set.
Hence $B,C$ remain at their fixed position by the finite list,
which contradicts boundary bumping up to a small physical
threshold. Here the threshold is in the two short slots alone.
The exit of §2 is outside it.

At any remaining second-limit collision the two times are the
different ordinary visits to some $m$ as in Part IV §2. Thus for every
sufficiently late fixed stage every collision in $H_c$ occurs
in just these windows for some $m$, hence $B=C=m$ **exactly**.
Over the entire continuation $e$ is strictly inside the original
first quadrant, with angular margins for fixed $\delta$. For
the nonpositive pins use $P-A=B+C-2A$ and the quadrant. At an
axial direction both short slots would be on the same axis and
equal by the distance equation, impossible since no such position
repeats and all axial positions are ordinary. For pins at or near
zero use §§2,4 below with the same axial exclusion. Fix the small
positive arm of the pin accordingly. This last choice is uniform
for all sufficiently small $\delta$.

Every positive member of a first-limit root set uses a
gate, since otherwise it would give genuine rhombi of area
bounded below. This assertion holds also for the localized
perturbation introduced in Part VI §6, supported in a
shrinking neighborhood of the collision set. Thus G applies
on any compact connected positive subset, where both
diagonals have positive lower bounds by compactness.

#### 4. The common direction is forced at the exit

We use fixed-stage connected families as in §3, choosing
$\delta\downarrow0$ and stages sufficiently late after
each choice. Restrict to a small fixed closed time window
of the pin at zero, from a short fixed distance on the
positive horizontal to a short fixed distance on the
negative vertical. A compact connected part $H$ of
the family spans this window and stays over it, by
clopen separation. This follows from §2, since no exit
can occur with pin near zero.

Within this window the directed unit vector
$$
                            e=(P-A)/|P-A|
$$
is in the open first quadrant with uniform angular
margins. To check this at zero, $P=B+C$ with $B,C$
of equal nonzero norm. If $P$ were axial, both
points would be the same axial position, hence by
Part IV §1 at the same ordinary time, forcing $P$
equal to that position. Compactness and §2 give
the margins by shortening the window. At every
sufficiently late stage in its **first limit** the
$A$ positions throughout $H$ lie exactly on the
two coordinate axes, since $K$ near zero has just
this form. The two opposite ends of the window
give positive positions on the indicated signed
rays. Very small excursions into the other two
rays at a fixed stage are allowed in this argument.

Suppose $H$ is positive. No single principal assignment
of G can carry $H$,
since its $A$ projection contains segments on two
different axes. Thus G applied to a positive continuation containing it
requires the mirror alternative. Let $e_*$ denote
its common directed vector. The set $H$ has a member
of this direction. Otherwise the connected set $H$
off the direction would itself lie on one principal
assignment by G §6c. Thus $e_*$ is strictly oblique
in the first quadrant.

We recall two details of G used here and below.

1. For a point off $e_*$ in a compact connected set
   also meeting $e_*$, take the component through it
   where $|e-e_*|\ge\epsilon$ for $\epsilon$ positive
   and below its starting value. It reaches equality
   by boundary bumping. It lies on a single attached
   principal assignment, mixed or a fan, by G §§5–6.
   Its connection to the common direction need not
   lie in the indicated set for this statement. At
   a mixed attachment one of the slots of the zero
   pair is at the frame origin and the other lies on
   its assigned line. Thus $e_*$ is parallel or
   perpendicular to that line. In a fan the
   corresponding statement uses the lines of the
   pair with the slot at the origin.
2. On a nonconstant connected part in a principal
   assignment, a slot confined to a finite list of
   lines in $K$ must use one of these lines as its
   assigned support, when the lines are listed.
   To see this, take a nonconstant one-gate component
   by the finite closed union property for dimension
   zero and the totally disconnected record fibers.
   For the gated slot use genericity at intersections.
   Every other slot moves since two fixed slots on the
   assignment give only finitely many completions by
   the circle or bisector equation. Use finite
   intersection for the moving slots.

Independently take a compact connected part between the exit
of §2 and a small fixed positive value of
$\max(|B|,|C|)$, staying below this value. Both $B,C$
are on the initial axial intervals of $F$ in the
second limit. At the late fixed stages they lie in
the two exact axes in $K$, bounded away from zero
for the fixed $\delta$ by clipping. The long diagonal
is bounded below by the all-small exclusion and
the midpoint equation. Thus a square is impossible
if the fixed threshold was sufficiently small.
The connected part has nonconstant plane tuple
by (2), and is positive by choosing the threshold
well below the sizes of all possible collisions.
Suppose a compact connected positive family containing
this part carries a symbol $e_*$. It too is strictly inside
the first quadrant by §3. The symbol is attained on
that family, and otherwise there would be only a
single principal assignment.

If this part did not meet $e_*$, it would carry
one of the attached assignments on the whole part,
by G §6c. If it meets $e_*$ but has another direction,
use detail 1 above. In either case the two axial
slots would have to be the zero pair in a mixed
assignment by detail 2, forcing $e_*$ axial at
attachment. Thus the whole part has the common
direction. It follows that, exactly at every
sufficiently late chosen fixed stage,
$$
                         e_*=(1,1)/\sqrt2 .                    \tag{4}
$$
Indeed $B,C$ cannot be on the same axis since they
have equal projections on $e_*$ and are distinct.
Write them as $(b,0),(0,c)$ in either order, and
$e_*=(\cos\theta,\sin\theta)$. Then
$b\cos\theta=c\sin\theta=q$. In coordinates along
$e_*$ the longitudinal and transverse center
coordinates are
$$
                    q,\qquad \frac q2(\cot\theta-\tan\theta).
$$
At any gate of the short pair $q$ lies in a fixed
finite list. At any gate of the other pair the
transverse coordinate lies in a fixed finite list.
Unless (4) holds both coordinates are therefore
fixed by connectedness, as are $B,C$, contradicting
the threshold crossing.

### VI. Transport of the direction through collisions

#### 1. Incidence tuples

Use the pin family $H_c$ of Part V, with the localized
perturbation of §6 below. In the diagonal coordinates
$(u,v)$ call $u$ horizontal. Until reaching the final
pin calculation in Part IX we use the term horizontal
for this direction. The open first quadrant still
refers to the original coordinates.

Each positive configuration in $H_c$ uses a gate. Each incidence
of the positive part with the collision set, that is, each
collision in its closure, therefore has the form
$$
       B=C=m,\qquad A+P=2m,\qquad
       A=g\ \text{or}\ P=g
$$
for exactly one of the finitely many gates $g$. In particular
there are only finitely many incidence **plane tuples**,
though any of them may occur with different auxiliary records.

#### 2. A finite connection rule

The following description applies also after restriction to
any compact connected subcontinuum. Take the incidence plane
tuples for nodes, with their full compact collision fibers in
the given set. One may also mark finitely many individual
positive members. Connect nodes by two kinds of links.

* A compact connected subset of the collision set meets both.
* There are compact connected subsets of the positive part
  approaching both, in the sense of meeting arbitrarily
  small neighborhoods of both nodes.

The resulting finite graph is connected if there are any
nodes. Indeed if partitioned into two nonempty classes
missing links, partition the compact collision set into
clopen parts respecting both colors, using absence of a
collision component meeting both. Adjoin the marked positive
points in their colors. Between arbitrarily small disjoint
closed neighborhoods of these two disjoint compact sets
take compact connected crossings missing both interiors,
by clopen separation in the given continuum. They lie
in the positive part. Subnets of their ends converge
to marked positive points or to collision points in the
closure of the positive part, giving a missing link.
The collision and positive links may be used successively
even for different occurrences of one plane tuple.

For the positive links we use G on each approximating
compact connected subset. The orientation is constant
there. If two different nodes are linked the plane
diameters are bounded below. We need the following local
description at any one collision endpoint of such a
link.

In fact the same description applies at every incidence.
In a small closed plane-tuple ball about it avoid all other
incidence tuples, taking the radius so small that the
continuation also reaches outside the ball. For a positive
member inside take its component in the closed ball with
$|B-C|\ge\epsilon$. For sufficiently small $\epsilon$ it
reaches the sphere or the cutoff by boundary bumping.
If it reaches arbitrarily small cutoffs for any one starting
member, take that sequence, whose limiting collision has
the indicated plane tuple. Otherwise take starting members
converging to the incidence and connected parts reaching
the sphere. Either way there are positive continua of
diameter bounded below approaching the incidence in plane
tuples. We use nets for compactness in the auxiliary record
spaces, or subsequences when only metric projections are
retained.

#### 3. An endpoint with only one available gate

Fix the stage and let the positive approximations to a link
approach the collision with gate $g$. Interchange $A,P$ for the
local argument so $A=g$. Write $P_0=2m-g$. Take a small closed
ball in plane tuples about the collision containing no other
gate condition. In the positive approximations take connected
parts from near the collision to the sphere by boundary bumping.
In these parts $A=g$ throughout and $B,C$ belong to the designated
two windows. The ball may be taken so small that neither time can
leave these windows from the collision. To see this, at late
stages the time walls avoid $m$ by convergence to the ordinary
visits there. In a connected limit of the parts both $B,C$ move.
Indeed with one fixed the other is confined to a circle about $g$,
where $K$ contains no interval by gate genericity.

We use a finite-support observation for this fixed stage. A
sequence of connected slot intervals on single principal supports
with a nontrivial limit through $m$ has fixed support after
passing to a subsequence. Otherwise the limit is on one conic
or on the union of at most two lines, by normalization of the
coefficients. If a nonlinear interval results, use C Theorem 4
and a free inner subarc, forcing coincidence by finite intersection.
In the linear case a nontrivial interval issuing from $m$ has
no free subarc by the same finite-intersection observation.
It is therefore collapsed by P, impossible since $m$ is ordinary.
For a family of parallel lines, even away from $m$, use C Theorem
5 and EP I §1 to obtain finiteness at any fixed positive size.

There are three possibilities at an incidence.

1. A moving mirror direction given by the line $gP_0$,
   which is listed and carries an interval containing $P_0$.
   There are nontrivial connected germs through $m$ in the
   two indicated windows reflected into one another by this
   line. More precisely there is a connected set of the
   reflected pairs through $(m,m)$ and away from it, arising
   as a limit of tangent parts of G §5.
2. A moving mirror with a common line through $m$ for $B,C$,
   perpendicular to $gP_0$. There are opposite straight germs
   in the two windows on this line.
3. A principal assignment with $B,C$ on perpendicular lines
   through $m$, with a straight germ on the assigned line
   in each window. The other pair is on a nonlinear level
   centered at $m$. If there is a symbol in the positive
   approximations of this link then the common direction is
   parallel or perpendicular to those lines.

The assertions about the direction of a moving mirror hold
exactly for sufficiently late members of a subsequence, and
refer to the directed direction of the original labels (before
the possible interchange), fixed by the open quadrant.

Here is the verification. If the parts are each in a single
principal assignment, fix the $B,C$ supports on a subsequence
by the preceding observation. Both contain $m$, so distinct
parallel lines are impossible. If the two are on a common
nonlinear conic its center is not $m$ and its frame is fixed.
The listed complementary level for $g,P$ is fixed by $g$.
A nonlinear complementary support meets its reflection about
$m$ only finitely often, since the centers differ. A perpendicular
pair of lines with prescribed sum also gives one pair of positions.
Both are excluded by genericity. This leaves perpendicular lines
at $B,C$, and excludes a fan since the length ratio tends to
zero. We obtain case 3 by G §§5–6, since a mixed principal part
in the presence of a symbol is attached with that direction.
One can use the assignment of the full fixed-gate component
containing the part. Nonconstant principal intervals in the
part determine it uniquely, by the movement of all nongate
slots and finite intersection. A tangent or fixed-opposite
mirror with nonconstant positions cannot be such an interval.

In the remaining cases use G §5 for each of the small
one-gate parts. First consider a principal part with finitely
many fixed-opposite mirror intervals, or just one such mirror
interval. The diameters of the latter cannot account for
a movement from arbitrarily near the collision to a fixed
distance unless one has a nontrivial interval in the limit
issuing from the collision, or the principal part has a
nontrivial limit through it. Indeed in this case the number
of attachments is uniformly bounded, since they are the
zero-slot solutions on a fixed level with one gate, by the
formulas of G §5. If the principal part tends to a single
tuple, every limiting interval not containing the collision
can be discarded for this assertion. If an interval containing
the collision persists, both short slots are on the same line
and $P$ is fixed. Fix this line along a subsequence, as it
carries intervals of positive size. It contains $m$, so $P=P_0$
by reflection of $g$, giving case 2. Otherwise a nontrivial
principal limit through the collision gives case 3 as before.
This use of the finite-support observation requires only a
connected projection on a single support, so it applies to the
principal projection obtained by retraction.

There remains a tangent part at a gate on a listed line,
with the possible transverse attachments of G §5. A singleton
tangent part leaves just one principal part with fixed-opposite
attachments as above. Otherwise its direction is the common
symbol by G. If the collision is approached off the tangent
part, follow the transverse assignment to its attachment on
that part in the plane, as in G §5. If $P_0$ is off the gate
line, the $P$ motion is on a perpendicular line crossing a
fixed height range. Fix that line by finiteness, and restrict
to a smaller ball missing the gate line, reducing to the
preceding cases. If $P_0$ is on the gate line, these connecting
motions have $P$ tending uniformly to $P_0$. Otherwise a
listed perpendicular line through $P_0$ results, excluded
by genericity. Here the $P$ motion is between its initial
height and zero on the same perpendicular, or one may first
trim at a small fixed nonzero absolute height to rule out
any overshoot. Consequently the connection either tends to
the collision tuple or gives a nonzero limiting interval on
the common perpendicular through $m$, case 2. In the former
case the tangent part approaches the collision. Its connected
limit now either is nontrivial, giving case 1 or 2, or is just
the collision. In this last case apply the same argument to
the attachments from the *outer* sphere. Again $P$ must tend
to $P_0$ throughout those attachments, giving case 2.
Whenever $P$ moves in the tangent limit, the gate line
contains an interval with end or interior point $P_0$ and
hence a genuine open interval there by genericity. In the
fixed-opposite case the listed common line determines the
direction even though $gP_0$ need not itself be listed.
The nonconstant fixed-opposite and tangent parts in this
argument have the common direction of the full positive
approximations, by the one-gate and finite-gate conclusions
of G. For a nontrivial tangent part the reflected pairs have
both entries moving, by the same circle argument as above.

In particular **no positive incidence can lie over the
pin window of Part V §4**, for all sufficiently late stages.
The $A$ position is on one of the two original axes, exactly
at these stages. In cases 1 and 2 it is on a line through
$m$ in a listed direction. In case 3 it lies on the indicated
listed nonlinear conic. Since $m$ is strictly inside the
quadrant, the possible intersections are in a countable
list. Exclude their positions and their reflections about
$m$ as gates. This reasoning is unchanged if the gate is
in the $P$ slot.

#### 4. Which directions can meet

First use the original labels. Take a compact connected
crossing of the fixed pin window as in Part V §4. By §3 here it
is entirely positive or entirely degenerate, since otherwise
there would be an incidence in that window. The latter choice
cannot occur along infinitely many late stages. The short pair
would be constant at one $m$, and in the second limit $F$ would
contain both segments
$$
          2m-(a,0),\qquad 2m+(0,a) \qquad(0\le a\le a_1)
$$
for some $a_1>0$. Since both coordinates of $m$ are positive,
both segments run to strictly smaller $D$ from their common
end. The tiny-axes test with the reflected intervals in $-F$
gives a contradiction. Thus this crossing is positive and has
a symbol, since a principal assignment cannot carry the two
different pin axes.

A second compact connected positive part is the crossing from
the exit to the small short-pair threshold of Part V §4, taken
below the sizes of all possible collision positions. If there
is no collision in the continuation, the symbol of the whole
is horizontal by Part V §4, as desired. Otherwise join each
of the two designated parts towards a collision by positive
compact connected sets containing the entire part, reaching
$|B-C|=\epsilon$ and staying at or above that value, with
$\epsilon\downarrow0$. Use boundary bumping and pass to
subsequences fixing the incidence nodes. The sets starting at
the exit must have symbols. Otherwise the two assigned axial
lines at $B,C$ would persist up to the limiting nonaxial
collision, by the moving-slot argument of Part V §4. The
symbol at the exit is horizontal **exactly** for all late
members by the end of Part V §4. Here the alternative of an
axial symbol is impossible by the angular margins of Part V §3.

Use §2 with just the collision nodes to connect the two
incidences obtained in this way. A positive link without a
symbol, on passing to a subsequence, uses case 3 of §3 at
both ends. Both have the same $m$, the intersection of the
same fixed perpendicular lines, by the finite-support
argument. Otherwise each end is of one of types 1–3, with
the same symbol on both ends of the positive link. In
cases 1 and 2 it is fixed by the endpoint positions. In
case 3 pass to a subsequence choosing the same frame.

We examine a collision position reached from the exit by a
symbol in the horizontal direction, possibly after a chain of
collision links and principal-only links at the same $m$.

* If $D(m)\ne0$, take it positive by swapping original axes.
  The higher germ is on the complementary level or a
  nonlinear analytic arc tangent to $D=D(m)$, by Part IV §3. Every simple arc in a window support from $m$
  has initial germ one of its two designated germs. Indeed
  if it enters a free level arm it must follow it, and if
  it enters a strict side it must contain the corresponding
  initial subarc by Part IV §2. In particular no straight germ is
  available in the window on the higher side. This rules
  out cases 2 and 3 at once. In case 1 the connected
  projection in this window contains one of those germs,
  and the reflected simple arc in the other window has the
  corresponding property. In the $(u,v)$ frame, put
  $k=v_m/u_m\in(0,1)$. One of the two slopes $-k,1/k$
  of the higher or level arc reflects to $k,-1/k$,
  respectively, neither possible on the other side by
  Part IV §5.
* At $D(m)=0$ we have two opposite horizontal germs. If a
  vertical straight germ occurs, no other tilted straight
  germ can occur by the three-ray test in Chapter X §1.
  Indeed on either side of the vertical use the intervening
  horizontal and the tilted ray on the other side of that
  horizontal, taking the short angular span. Thus any
  case 2 or 3 giving a symbol must use the horizontal
  direction by the strict margins. The same holds for
  case 1. Reflecting a horizontal or vertical germ into
  another such germ requires a horizontal, vertical, or
  original axial mirror. If the pair uses two varying
  germs, one is the vertical straight germ just given and
  the other must be straight as well.
* In the remaining case the horizontal arrival requires
  case 1. It cannot reflect the level arms, which are on
  opposite rays. Thus the varying arms are reflections in
  the horizontal. This statement uses only the simple-arc
  argument just given, and works for arbitrary shapes of
  those arms. Case 2 would now require the varying arms
  to form a full straight line, necessarily vertical.
  Two different mirrors cannot both reflect the varying
  arms into one another, since their product is a nonzero
  rotation preserving a simple arc germ based at the center
  of rotation. Its first visit to every sufficiently small
  radius would be fixed. Therefore a different symbol in
  case 1 must reflect a horizontal arm into a varying arm,
  making both varying arms straight. Case 3 likewise
  requires both varying arms straight if there is no
  vertical arm.

#### 5. The four rays at a change

In this last straight case we have the following exact
local model. Translate to $m$ and orient new orthonormal
coordinates $(x,z)$ with $x$ along the horizontal towards
the two varying rays, and choose the sign of $z$ so that
the four rays are
$$
       L_\pm=\{\pm x>0,\ z=0\},\qquad
       V_\pm=\{x=\lambda|z|,\ \pm z>0\},
                    \qquad \lambda>0,
$$
paired in visits $L_-\to V_+$ and $L_+\to V_-$, up to
reversal. The upper bound $\lambda\le1$
follows from the three-ray calculation. Indeed writing
$\alpha=\arctan(1/\lambda)$, use the three rays at angles
$0,\alpha,2\alpha$ from $V_-$ to $V_+$. In the formula of
Chapter X §1 one has $w=\csc(2\alpha)$ and
$\cot(2\alpha)+\sqrt{w^2-1}>0$ if $\alpha<\pi/4$.
By C Theorem 5 the moving positions may all be taken in
genuine intervals. The only possible different symbol
has slope
$$
                 t=\tan(\alpha/2)=\sqrt{1+\lambda^2}-\lambda,
$$
pairing $V_+$ with $L_+$. The mirror pairing $L_-$ with
$V_-$ is outside the strict quadrant. A perpendicular
assignment in case 3 here requires $\lambda=1$ and then
cannot have a symbol, since its two directions are the
original axes.

These are exact geometric rays of $K$ in a small neighborhood,
without any other positions there. Indeed at every sufficiently
small strict level the reflected varying arm gives an actual
crossing, using C Theorem 5 near its end and the nonvanishing
derivative of $D$ there. The tiny-axes test gives uniqueness.
By Part IV §2 the two windows use precisely their two designated
arms locally. They give **genuine traversals through the two
bends**. For detail, in a fixed late stage trim across the
change between its two arms, in a small ball missing the
finitely many gates, using the support of that window and
the freeness off $m$. In this ball the window support is the
two indicated arms. Start and finish on distinct arms at
fixed small radii and take the last and first hits of an
inner radius before and after the change. The intervening
contiguous passage stays in this ball and has no joins.
In the limit it traverses the required bend. This argument
does not assert confinement of the other window to the same
two rays.

#### 6. Removing the wrong-angle collisions

For the finitely many candidate models just described, the
following small modification may be made **before taking
the continuation**. The signs of the coordinate choices are
fixed by the two straight varying germs and the two visits.
Write $a=e_z/e_x$. If $a<-\lambda$, projection on $(1,a)$
of the entire first germ $L_-\cup V_+$ is strictly negative
away from $m$, while projection of $L_+\cup V_-$ is strictly
positive away from $m$. Use a perturbation that vanishes
in the **first** limit, supported in a shrinking neighborhood
of $B=C=m$. This last qualification ensures every positive
member of that limit still uses a gate.

For detail, at a sufficiently late fixed stage let
$\eta_i\to0$ bound the errors from the two designated
unions of rays on the respective actual window portions in a
small closed ball. Such bounds hold along the fixed
ultrafilter by §5. Use positive $\rho_i\to0$ with
$\eta_i=o(\rho_i)$. Write the scalar orthogonality
equation as the difference of the projections (second
minus first), and add
$$
                 \rho_i\,(-a-\lambda)_+
$$
times a continuous cutoff equal to one when
$\max(|B-m|,|C-m|)\le\rho_i$ and zero beyond $2\rho_i$.
Also cut off in slightly larger time windows around the
visits and in $|P-A|$ and direction, with the cutoffs
one with slack near all candidate collisions. These ranges
may be chosen in advance by Part V §3 for fixed $\delta$, using
the unperturbed equations in both limits. The time-window
pairs can be disjoint. Equivalently multiply by the
nonzero factor relating the two scalars and modify the
original test, cutting off away from where the factor
is defined. All degree and side controls of Part V §§1–2
persist by uniform smallness and the same limiting tests.

At a proposed limiting collision with $a<-\lambda$ the
angle inequality has strict slack. On the indicated
rays the unmodified projection difference is bounded
below by a positive multiple of $|B-m|+|C-m|$, and
the errors are $O(\eta_i)$. Thus outside the inner
cutoff it is strictly positive, and inside it the added
term dominates the errors. This excludes the collision.
All positive first-limit members are limits of actual
unmodified positive roots since the cutoff shrinks, as
required for G.

#### 7. What a change of symbol gives

If the horizontal symbol from the exit reaches the pin
window, we can continue directly to Part IX. Thus for any failure
of that argument there must be a connection at a single
diagonal $m$ in the above model, from a horizontal mirror
to the mirror of slope $t$, consisting of collision links
and possibly principal-only links. At the ends of these
links we have points $R=(x,z)$ with
$$
                   m+R,\ m-R\ \in K,\qquad
                 x>0,\quad -\lambda\le z/x<1,\quad |z/x|<1.
                                                               \tag{1}
$$
Here take $R$ in the direction of increasing $x$, by the
same choice of the two opposite slots throughout this
connection. Both inequalities about the open quadrant
hold with positive margins for the fixed stage. At a
collision the direction of $R$ is the direction of the
long diagonal as an unoriented line. The additional
restriction is §6. The initial and final points $R$
have slopes $0$ and $t$ respectively. At both, **both
positions are interior to genuine intervals on their
lines through $m$**, by case 1 and the gate choices.

Each collision link already gives a compact connected
set of this type. Each principal-only link requires
$\lambda=1$. In its limit the $A,P$ projections are
on one common rectangular hyperbola $xz=q\ne0$ in
these coordinates at $m$, complementary to the two
perpendicular varying lines. Each projection contains
the whole arc between its endpoint positions by
connectedness. Use this arc and its negative in (1).
They preserve the angle bounds since $z/x=q/x^2$
is monotone there. Keep the records on
each collision link. Part VII specifies the resulting
compact connection precisely.

### VII. Excluding an oblique transfer below the right angle

Resume Part VI §§5–7. In the notation there the short rays
are $L_\pm$ and $V_\pm$, the angle parameter satisfies
$0<\lambda\le1$, and $t=\sqrt{1+\lambda^2}-\lambda$.

#### 1. A putative transfer

The data to exclude consist of a compact connected space $Z$
mapping continuously to a compact set $Y$ of positions
$R=(x,z)$ with
$$
   x>0,\qquad -1< r=z/x <1,\qquad r\ge-\lambda,\qquad
                    m+R,\ m-R\in K .                         \tag{1}
$$
There are two marked positions in $Y$ with $r=0,t$ respectively.
For both signs the two marked positions are interior to genuine
intervals on their radial lines. We assume the following
projection property. For every compact connected subset of
$Z$ the positions in each copy $m\pm R$ form a chain of
finitely many traces with joins in a fixed finite list of
generic positions, including their reflections about $m$.

To see that the connection of Part VI §7 has these
properties, take one abstract continuum for each link, keeping
the records for the collision links. For a principal-only link
use the interval of the complementary hyperbola as abstract
space. Every subarc projects in each copy to the projection
of a compact connected subset of the limit of the positive
approximations. Indeed take a connected crossing of its two
ends in the monotone coordinate on that conic branch. The
conic is fixed in the positive approximations by Part VI
§3, and their connected limit retains the fixed-stage records.
This establishes the trace property separately in the two
slots, which is sufficient. Glue successive abstract continua
at one chosen point of each giving their common incidence
position. This forms a linear chain. A compact connected subset
meeting any one of these pieces intersects it in a connected
set, by retracting the portions on its two sides to the
indicated joining points. The only new joins in the physical
copies occur at the prescribed gates or their reflections.

We will use genericity at straight lines and conics in the
following elementary way. The relevant $m$, directions and
$\lambda$ range over a countable list by Parts IV §2 and VI §5.
All irreducible conics carrying a geometric interval in $K$
are countable by C Theorems 4–5. For any countable list of
positions exclude gates or their reflections at these
positions. On any listed line, a gate or its reflection
lying in a geometric interval is interior to a genuine
interval, by the exclusions of Part IV §2.

#### 2. Comparison tests

For two positions write
$$
   \Delta x=x_1-x_2,\quad \Delta z=z_1-z_2,\quad
                   a=\frac{z_1+z_2}{x_1+x_2}.
$$
Use the antisymmetric functions
$$
\begin{aligned}
   U &= \Delta x-(2\lambda+a)\Delta z,\\
   V &= \Delta x+(2\lambda-a)\Delta z,\\
   W &= a\Delta x+\lambda^2\Delta z,\\
   T &= \begin{cases}W,& a\le\lambda,\\
                       \lambda V,& a\ge\lambda .
         \end{cases}
\end{aligned}                                                   \tag{2}
$$
The last function is continuous. We use $U$ everywhere in
(1), $V$ at $a<\lambda$ (also at $a>\lambda$ when necessary),
$W$ at $0<|a|<\lambda$, and $T$ at $a>0$. Positions are taken
in a sufficiently small neighborhood, with its closure satisfying
any strict angular restrictions. When the inequalities are
specified for an average, they may also be imposed on just
a compact pair of neighborhoods.

Here is the basic separation test. Hold $p\in Y$ fixed in
one argument, and suppose the image of a compact connected
$C\subset Z$ reaches both signs of a comparison with $p$.
Then it contains $p$. The statement for $U$ takes $p$ off
the line $r=t$, and that for $V$ takes $p$ off $r=-t$.
We use this assertion for $W,T$ only for $\lambda<1$
and, for $W$, with the two positions of the same strict
sign of $r$. The comparison with $\lambda=1$ and $W$ will
be handled separately.

We give the proof. Suppose $p$ is missing. A zero must
have $\Delta z\ne0$, since for $W,T$ their average $a$
is nonzero. Take a connected crossing of a sufficiently
narrow band about zero in the comparison, keeping one
strict sign of $\Delta z$. This is possible by clopen
separation on $C$ and compactness. We may interchange
the two arguments, changing the sign of the comparison.
Use long slots
$$
               P=m+R_1,\qquad A=m-R_2 .
$$
In centered coordinates the short slots must satisfy
$$
             B+C=(\Delta x,\Delta z),\qquad
                     (B-C)\cdot(1,a)=0.                       \tag{3}
$$
The following choices make the scalar equation exactly
the indicated comparison in sign up to a fixed factor.
All short targets have size bounded by a fixed multiple
of the distance between the two positions.

* For $U$, take $w=\Delta z>0$, $B=(\lambda w,w)$,
  $C=(\Delta x-\lambda w,0)$. At a zero the last
  abscissa is $(\lambda+a)w>0$. Equality $a=-\lambda$
  would require both positions on $r=-\lambda$, where
  $U$ is nonzero on distinct pairs.
* For $V$ take $w=-\Delta z>0$, $C=(\lambda w,-w)$,
  $B=(\Delta x-\lambda w,0)$. At a zero the abscissa of
  $B$ is $(\lambda-a)w$, nonzero by the strict restriction.
* For $W$ with $0<a<\lambda$, take $w=-\Delta z>0$ and
  $B=(\lambda b,b)$, $C=(\lambda(w+b),-w-b)$ with
  $b=(\Delta x-\lambda w)/(2\lambda)$. At a zero
  $\Delta x=\lambda^2w/a>\lambda w$. For negative $a$
  reflect the choice in $z=0$.
* For $T$ use the actual bend $L_-\to V_+$ for $B$ and
  $V_-$ for $C$. Write $w=-\Delta z>0$. The coordinate
  $B_x+\lambda B_z=\Delta x-\lambda w$ varies strictly
  along the bend, and
  $B_z=(\Delta x-\lambda w)_+/(2\lambda)$. The residual
  in (3) is $V+2(a-\lambda)B_z$. As a function of the
  abscissa difference for fixed $a,w$ it is strictly
  increasing. Its zero is at $\lambda^2w/a$ if $a\le\lambda$
  and at $(2\lambda-a)w$ otherwise. Thus its sign is
  exactly that of $T$, including at the junction.

These assertions have uniform margins on sufficiently
narrow bands, except for the intentional bend crossing.
For fixed $p$ the variable position therefore runs in a
specified copy on a trace chain. Perturb $p$ in $Y$ if
necessary so that no join is a zero, preserving the strict
crossing and margins. To justify this perturbation, multiply
each comparison by $x_1+x_2$. For a fixed join $q$ the
resulting quadratic in $p$ for $U,V$ has leading form
$x^2-z^2\mp2\lambda xz$ and linear part determining $q$
uniquely. It is nonsingular unless $q$ is on the zero
level of that leading form. This follows by completing
the square. In the latter case the only zero in our
patch is on the same characteristic line $r=t$ or
$r=-t$, respectively. For example if $q=(d,td)$ then
$$
        U((x,z),q)=-(z-tx)
               \frac{(2\lambda+r+t)x+2\lambda d}{x+d}
$$
with a strictly positive factor, and use the reflected
formula for $V$. For $W$ the leading form is
$(1+\lambda^2)xz$ and the linear coefficients again
determine $q$ uniquely since $\lambda<1$. Completing
the product gives a nonsingular conic when $q_x q_z\ne0$.
The exceptional characteristic lines are absent in the
respective comparisons by the restrictions on $p$,
including $T$ where $r>0$. Exclude the countably many
joins giving a nonsingular conic which carries an
interval in either translated copy of $K$. The resulting
finitely many zero loci cannot cover a relatively open
part of $Y$ since any such part contains a nontrivial
continuum by boundary bumping.

Now one genuine trace crosses the two signs in the
chosen band. Use it for the variable copy, a true fixed
position approaching the other copy, and true short-ray
passages in (3). The three-variable degree is odd.
Indeed the first two linear equations prescribe the two
short-ray parameters, with the third equation having
opposite signs on the two ends of the variable passage
after this substitution. For the bend one may prescribe
the coordinates $B_x+\lambda B_z$ and then $C_z$.
Use rectangular parameter ranges with room around all
these targets. The genuine traversals may backtrack.
On them replace the two short parameters by the
indicated scalar coordinates along the rays or bend,
with vanishing errors, then straighten these coordinates
between their ends by interpolation. No boundary zero
occurs in these homotopies. Equivalently first subtract
the prescribed target coordinates and use the triangular
form of the equations. Trimming a realization of the
variable trace between two strict signs gives the needed
end faces. All roots have two diagonals bounded below,
since the long positions stay in a small patch away
from zero and $w$ is separated from zero. This contradicts
collapse and proves separation.

#### 3. Ordered graphs on small connected pieces

Use these pairs of tests on small open patches.

* At $r\le0$ use $U,V$.
* At $r>0$ use $U,T$ if $\lambda<1$, and $U,V$ if
  $\lambda=1$.

The two linear forms on differences at each fixed
position are independent in each case. Choose patches
so small that the corresponding statement holds with
slack, using the forms at a fixed reference point.
We always work within (1). At most one of the two
tests in a patch can have a characteristic line there,
meaning $r=t$ for $U$ and $r=-t$ for $V$. If present
we call it the exceptional line.

**Claim.** Every nontrivial connected compact subset
of $Z$ with image $J$ in such a patch and $J$ nontrivial
has image a Lipschitz graph arc. In either orientation
of the arc, each of the two comparisons on successive
points has one weak sign for **all** ordered pairs.
Every closed subarc is itself the full image of a
compact connected subset.

Here and below a comparison with no characteristic line
in a patch has no open rectangle of zeros on the
product of any two nontrivial connected subsets.
The same holds away from the line for either comparison.
Indeed intersecting the zero sets from two distinct
fixed positions would have to give a nontrivial
continuum. The distinct nonsingular conics in §2 have
finite intersection. For a piecewise formula first
restrict to a smaller open rectangle with a single
formula. If $a=\lambda$ everywhere on the rectangle,
either bordering formula suffices.

First take generic triples of distinct points in $J$
off the exceptional line, all pairwise comparisons
strict for both tests. For each test the three signs
give a total order. A cyclic order would give all
three positions the following property. Every
subcontinuum of the given data meeting the two other
position fibers meets this one by separation. Two
disjoint fibers cannot both have this property.
Indeed use small disjoint open neighborhoods of
the three positions in place of the fibers, keeping
the strict signs. Each separation then holds
between the other two **whole neighborhoods**. From the remaining fiber take a compact connected
crossing to the union of small closed neighborhoods
of the first two within their open sign neighborhoods,
avoiding both interiors. Whichever neighborhood it
reaches, it misses the other fiber, a contradiction. The same
argument rules out different medians for the two
tests. Indeed each of two different medians would
separate open neighborhoods of the two other points
by its own comparison. Thus on a strict triple the
two orders agree up to reversal.

It follows that the two comparisons have a fixed
product sign on all strict pairs off the exceptional
line. To compare pairs use generic quadruples and the
triples therein, then approximation. Strict tuples
are dense by the no-open-rectangle observation and
boundary bumping in $J$. This applies also on a
relatively open part of $J$ off the exceptional line.

The same product sign holds if just one point lies on
the exceptional line. To see this for a strict pair
replace its off-line member by two nearby points
on the same side of the line, keeping all previous
strict signs and making their mutual comparisons
strict by the no-open-rectangle observation. For the test with characteristic
line the on-line point is an extreme by the formula
of §2 for comparison with a characteristic point.
Thus it is never needed as a separating pin for
this test, even in the order argument above.
This proves the assertion. If all of $J$ is on the
exceptional line the claim holds directly.

Let $\sigma\in\{1,-1\}$ be the product sign. The sum
of the first form and $\sigma$ times the second, at
the reference point, is a fixed linear functional
$\ell$ giving
$$
            |\ell(q-p)|\ge c|q-p|\qquad(p,q\in J)
$$
for some $c>0$. Indeed the sum with the current
coefficients has absolute value the sum of the two
absolute values, bounded below by independence.
In shrinking patches the errors are $o(1)|q-p|$.
Thus $J$ is a graph as stated, in the order of
$\ell$, with both prescribed weak signs. Taking
a connected crossing between the two $\ell$ values
of any subarc proves the last assertion.

#### 4. Continuations agreeing on an interval

Call the small arcs of §3 supplied arcs. We may shrink
the common scale so the union of any two meeting small
arcs is in a patch of §3. We claim that if two such
arcs agree on a nontrivial subarc they cannot separate
into two different continuations at either end.
Only the individual supplied arcs, not their union,
are assumed to come from connected data.

Suppose there is a separation at a position $p$.
Use a common incoming arc towards $p$ and two outgoing
arcs from it. On each concatenation the two tests
have fixed weak signs along the order. We use the
same pair of tests for both, applying §3 in the
common patch. Choose a test $J_0$ with no characteristic
line in the patch. The signs along the two arcs agree
for this test, by the common interval and no open
rectangle of ties. Change its overall sign so the
comparison of later minus earlier is nonnegative.

If both outgoing arcs have points arbitrarily close
with $J_0(q,p)>0$, fix one such $q$ on one of them.
For all sufficiently near points $s$ on the other
with $J_0(s,p)>0$, we have
$$
             J_0(p,s)<0<J_0(q,s).
$$
By §2 on the subarc between $p,q$, every such $s$
belongs to the first arc. The identical argument
works if only one outgoing arc has such points and
the other has $J_0(s,p)=0$ identically near $p$,
provided the incoming arc has points $b$ with
$J_0(p,b)>0$. In this case replace $p$ in the strict
inequality by such a $b$ sufficiently near and then
let $s$ tend to $p$.

For precision, these arguments require that a
separation really give two disjoint outgoing open
subarcs. This can be arranged without any assumption
on the intersection of arbitrary arcs. If the common
incoming interval is not on the exceptional line,
its strict product sign is shared by both arcs,
so they are graphs over the very same $\ell$. This
also applies when the common interval is radial
but their product signs agree. If one arc is
entirely radial choose its product sign freely.

There cannot be a gap of equality in the graph
domains with **both** ends common. For if the
ends are $b,c$, each point $q$ in such a gap on
one arc and off the exceptional line must tie to
$b$ or $c$ under each test. Otherwise the other
arc between $b,c$ crosses strict signs for that
test with pin $q$, and contains $q$ by §2.
The two tests are independent and their zero
loci for the fixed ends are from different
quadratic leading forms, with the
noncharacteristic test giving only nonsingular
conics. Thus these intersections are finite.
If even one point in the gap is off the line
this is impossible by openness on the arc.
If both arcs stay on the line the gap is
impossible as well. Hence the common graph
portion is an interval. At an end of a genuine
separation we thus have the stipulated common
incoming interval.

It remains to consider different product signs. Any two common points have zero product
of the two comparisons. Once a common off-line point
occurs, its comparison with the whole common radial
interval would then vanish for the noncharacteristic
test, impossible. Thus the intersection lies on the
exceptional line. On either arc the portion between two
points on this line is on the line throughout. Indeed
the comparison of any off-line point with those two
points would have the same strict sign by the
characteristic formula in §2, precluding an
intermediate visit. Hence the common radial points
form an interval, and beyond it the two outgoing
arcs are disjoint.

Here are the details needed when some of the
comparisons with $p$ vanish identically. The zero
locus of $J_0(\cdot,p)$ near $p$ is a single smooth
conic, except possibly for $T$ at $r=\lambda$, where
it consists of two smooth one-sided germs with the
same tangent. A supplied arc with weakly ordered
$J_0$ cannot follow this zero locus on both sides
of $p$. On a single conic this follows by direct
substitution. The comparison, multiplied by the
positive sum of abscissas, between two of its points
$q,s$ equals a nonzero constant times
$\det(q-p,s-p)$, by subtracting their equations
with $p$. The determinant for ordered points has
opposite signs on one side and across $p$, by
nonzero curvature. Also the comparisons in the
outgoing direction on the two different halves
have opposite signs. Thus the preceding argument
with the past applies whenever just one outgoing
part is identically tied to $p$, and both outgoing
arcs cannot be identically tied.

In this choice of $J_0$ one can always avoid the
piecewise junction except at $r=t=\lambda$. Simply use $U$ near $r=\lambda$ if $t\ne\lambda$. For
$T$ at $r=\lambda$, use $S=z-\lambda x$. On the
locus $T(q,p)=0$, $S$ increases locally with $z$.
The ratio $(x_q-x_p)/(z_q-z_p)$ is
$-\lambda^2/a$ below and $a-2\lambda$ above, strictly
increasing in $S$ near zero. Thus in increasing $S$
the determinant for later minus earlier on each
open side is positive. Its coefficient for $W$ is
$1-\lambda^2>0$, while for $\lambda V$ it is
$-2\lambda^2<0$. Thus no ordered supplied arc can
again follow both halves of the locus.

There remains the possibility of two different
outgoing halves identically tied by $T$ at
$r=t=\lambda$. They are on opposite sides of the
characteristic line for $U$. If the $U$ orientations
agree on the two arcs this is impossible by comparison
with $p$. Otherwise the common incoming interval
is radial, by the orientation discussion above.
On the lower outgoing half $T$ is negative in the
outgoing direction, by the calculation in increasing
$S$. The preceding radial interval must therefore
extend from $p$ to larger abscissas. For
$q$ approaching $p$ on that lower half one has
$V(q,p)>0$, since $W(q,p)=0$ and
$$
              W-aV=(a-\lambda)^2\Delta z .
$$
Against any fixed incoming radial point the $V$
comparison is negative for $q$ sufficiently near $p$.
Use §2 with $V$ and pin $q$ along the supplied
incoming radial subarc. The average slope is
strictly below $\lambda$ for the whole comparison,
and $q$ is absent from the radial subarc. This
last contradiction proves the no-separation claim.

#### 5. A path covered by supplied arcs

We give the details of the passage from compact connected
data, since no local connectivity of the records is assumed.

Every nontrivial subcontinuum of $Y$ contains an open arc
locally isolated in $Y$. For a nonstraight one use C
Theorem 6 in the positive copy. For a straight one take
a small inner interval in a patch of §3, where both copies
are genuine intervals by C Theorem 5. At a fixed inner
position one of the two independent comparison forms is
nonzero on the direction of the line. For an off-line
point of $Y$ sufficiently close, comparison with the
interval therefore has opposite strict signs at the ends
of a small subinterval. This is impossible by the proof
of §2, using the genuine interval in whichever copy the
sign of $\Delta z$ requires. This reasoning has no
characteristic exception since there is no artificial
join. It also proves that near each marked position
$Y$ is contained in the indicated radial line, using
the genuine radial intervals there. A connected portion
of $Y$ goes along that line in at least one direction,
by boundary bumping.

Take $d>0$ sufficiently small compared with the patch
scales, so all sets of diameter at most $10d$ lie in a
common patch whenever needed. There is a finite list
of disjoint nontrivial compact marker intervals in free
arcs of $Y$ such that each subcontinuum of diameter
at least $d$ contains a full marker interval. Indeed
for each such subcontinuum choose a free inner arc of
diameter much smaller than $d$. Every sufficiently
near subcontinuum in the Hausdorff metric visits the
middle portion and also the exterior, so it contains
one of two fixed neighboring inner intervals by
connectedness. Take a finite subcover of the compact
family of subcontinua, then shrink the finitely many
marker intervals to make them disjoint and to avoid
the two marked positions.

Make a finite graph on these intervals and the two
marked positions, considered as singleton markers. Join
two if a supplied arc of diameter at most $5d$ contains
both markers. There is a graph path between the marked
positions. Indeed take arbitrarily fine chains in the
compact connected space $Z$ between representatives of
the two positions. Use the compact uniformity, or
successively finer finite open covers. Cut such a
chain at the first displacement $d$ in plane position
from its starting point and repeat from that point.
Each full step has diameter at most $2d+o(1)$ and
is arbitrarily close to containing one of the full
marker intervals. To verify the latter assertion, a
failure along refining covers gives by compactness
a limiting connected subset of $Z$ with image diameter
at least $d$ and missing all the markers as full
intervals. Here limits of the finite chain sets can
be taken in the compact space of closed subsets of a
compact Hausdorff space, using subnets. Such a limit
is connected, since disjoint open neighborhoods of
the two parts of a separation would disconnect all
sufficiently fine chain sets. The closeness to
containing a marker means the maximum distance of
the marker to the projected chain set tends to zero.

Label each full step by a closest such marker.
Each consecutive pair of labels recurring along
arbitrarily fine covers has an edge, by taking
a limit of the two steps together. The same applies
to the first and last full steps with the corresponding
endpoint, including the final incomplete step if
needed. There are only finitely many possible pairs,
so sufficiently fine chains give graph paths as
asserted.

Use a shortest graph path. For each edge follow a
chosen supplied arc between the centers of its
markers. At each intermediate marker the two arcs
agree on an interval, and by §4 their union in the
common patch is one arc. For clarity, the no-separation
argument on a common graph rules out disjoint
continuations at either end and any two different
values over an overlap of graph domains. In the
case of opposite product signs the common interval
must be radial and no two continuations on the same
side are possible. Thus the orientations through
the marker agree. If both edges approached from
the same side, the farther edge would already
contain the entire nearer marker by disjointness
of the markers, shortening the graph path.
Consequently we have a continuous path between
the marked positions, rectifiable and locally
simple, every point having a small path neighborhood
on a supplied arc. Its initial and final portions
lie on the two designated radial lines.

#### 6. Angular monotonicity for $0<\lambda<1$

We will use the signs of the comparisons along this path
with its orientation from $r=0$ to $r=t$. In a small
supplied arc where any comparison of §2 applies and
there is no characteristic interval for that comparison,
it has a fixed weak sign on ordered pairs. One can
use §3 for the chosen pair of forms. More generally
use the separation assertion on subarcs. On an open
rectangle of disjoint ordered parameter intervals a
fixed row or column cannot take strict opposite signs,
since the pin is outside the opposite subarc. Two
strict opposite signs in the rectangle would therefore
give an open rectangle of zeros by using cross pairs.
Hence the weak sign is fixed on the rectangle. By
overlap and no open rectangles of zeros, the sign is
fixed on any connected open region of the ordered pair
triangle where the test applies. The same reasoning by
continuity allows an endpoint $r=-\lambda$ when using
$W$ for $r<0$. Indeed at both angular values
$-\lambda$ the comparison $W$ is strictly nonzero on
distinct pairs, so every separated crossing band in
§2 still has $a>-\lambda$. The identical observation
applies to $V$ at $r=\lambda$ on an arc with
$r\le\lambda$.

Write a comparison, after a continuous factor of fixed
sign, in differential form as $dx+b(r)\,dz$. On an
interval avoiding $1+rb=0$ its weak sign along the
path therefore gives monotonicity in one direction of
$$
        \log x+\int^r \frac{b(s)}{1+s b(s)}\,ds.              \tag{4}
$$
Indeed the differential is $(dx+b\,dz)/(x(1+rb))$,
and one can use arclength and almost everywhere
differentiation. The signs on overlapping neighborhoods
agree because a comparison with no characteristic
interval has some strict pairs on every subinterval.
For $U$, $b=-(2\lambda+r)$ and (4) tends to minus
infinity on approach to $r=t$ from either side.
For $W$, $b=\lambda^2/r$, and (4) tends to minus
infinity on approach to zero from either side. For
$T$ at positive $r$, use this same $b$ below $\lambda$
and $2\lambda-r$ above, continuous at the junction.
Its factor $1+rb$ stays positive, and the divergence
at zero is the same.

There is no return to the same level $r=t$ after
leaving it. On an intervening open interval off it
use $U$ and (4), which cannot be monotone with the
same infinite limit at both ends. Likewise there
is no return to zero, using $T$ on positive intervals
and $W$ on negative ones. The path therefore consists
of initial and final radial portions and an intervening
part with $0<r<t$ throughout. There $U$ is nonpositive
and $T$ nonnegative on sufficiently near ordered
pairs. Indeed both factors $1+rb$ are positive there,
and the respective divergences are at the final and
initial ends. The $V$ comparison is nonpositive from
the initial radial portion until $r$ first reaches
$\min(t,\lambda)$. On the radial portion its sign
agrees with $U$ and it has no characteristic interval.

If $t\le\lambda$ this is already impossible. The
signs of $T$ and $V$ extend to the final radial
portion, where they must agree and are nonzero.
For $t=\lambda$ use the one-sided observation about
$V$ at the start of this section.

#### 7. Passing the intermediate angle

Suppose $\lambda<t$, so $3\lambda^2<1$. Near the first
visit to $r=\lambda$ the weak signs $U\le0$ and
$T\ge0$ imply $\Delta z>0$ on ordered pairs, with the
later point first in (2). Indeed the two coefficients
$b$ there have opposite strict signs. Moreover
$$
      S=z-\lambda x,\qquad N=x+\lambda z
$$
have $\Delta S>0$ there, since
$\Delta x\le(2\lambda+a)\Delta z$ and
$\lambda(2\lambda+a)<1$. Thus $S$ passes strictly
through zero. Parametrize a sufficiently small
supplied subarc by $S$ on $[-\epsilon,\epsilon]$.

Throughout the connected open pair region with
$S_1>S_2$, $S_1+S_2<0$, we have $a<\lambda$ and
$V\le0$. This uses the rectangle argument of §6,
starting with the part on the lower side. Thus
$$
    \frac{\lambda}{a}(a-\lambda)\Delta z
       \ \le\ \Delta N\ \le\ (a-\lambda)\Delta z              \tag{5}
$$
by $W\ge0$ and $V\le0$. Letting the sum tend to
zero gives $N(d)=N(-d)$ for every small $d>0$.
Now fix $S_2=-d$ and approach $S_1=d$ from below.
Because $a-\lambda=(S_1+S_2)/(x_1+x_2)$, dividing
(5) by $S_1-d$ and taking limits gives the left
derivative
$$
                    N'_-(d)=\frac{d}{N(d)} .
$$
Here at symmetry the two quantities $\Delta z$
and $x_1+x_2$ are $2d/(1+\lambda^2)$ and
$2N(d)/(1+\lambda^2)$. Consequently $N^2-S^2$
is constant on the positive side. For instance
a continuous function with left derivative zero
everywhere on an interval is constant, by adding
or subtracting a small linear term and using extrema.

But this smooth relation implies on that side
$$
        \frac{dx}{dz}+2\lambda-r
           =\frac{-2\lambda(r-\lambda)^2}
                        {1-\lambda^2+2\lambda r}<0.
$$
Indeed differentiate $N^2-S^2$ using
$S/N=(r-\lambda)/(1+\lambda r)$. This violates
$T=\lambda V\ge0$ since $z$ increases. We have
excluded the transfer for every $0<\lambda<1$.

### VIII. The right-angle transfer

We close the remaining case $\lambda=1$ of
Part VII. Retain the turn,
the two copies $m\pm R$ and the fixed-stage record data
of that note. The short rays $V_+,V_-$ are now
perpendicular. An exact comparison level can have a
long plateau, so local monotonicity alone does not give
the conclusion.

#### 1. A plateau with two descending ends

Use the path of Part VII §5. The comparisons $U,V$ of
that note are available on the whole angular range,
and (4) there applies to either. The last radial
level $r=t$ cannot be visited and left before the end. Between two visits use the divergence for $U$ exactly
as in Part VII §6. The sign of $U$ is negative in
the weak sense on all small forward pairs before the
last radial portion. If the path stays at $r\ge0$,
$V$ has no characteristic interval and its sign is
likewise negative by comparison on the initial
radial portion. Thus on the final radial portion
$x$ is strictly decreasing. Consequently $xz$ has
a positive maximum attained strictly in the interior
of the parameter interval. If instead the path visits
$r<0$, use an interior negative minimum and reflect
$z$. Only the unordered pair of short rays will be
needed below.

At every position with $0<z<x$, the function $xz$
on the path is locally monotone. To verify this, a
failure in a sufficiently small simple subarc gives
two disjoint parameter intervals strictly crossing
a common range of positive levels. At a common regular
level, one has genuine crossings in a chosen physical
copy, by C Appendix A7 applied to this quadratic.
The same argument works for this function because level
intervals are conic arcs and countably many levels
are excluded by the supported conics. At a flat
position exclude also tangencies to the countably
many supported straight lines, and the divisions
of C Theorem 5. The countable finite-star choices
away from flat positions are identical. One can
choose the level regular in both copies. At two
distinct close positions of the same level
$$
          \Delta x>0,\qquad \Delta z=-a\Delta x,\qquad
                   0<a=(z_1+z_2)/(x_1+x_2)<1
$$
after ordering. Use $P=m+R_1,A=m-R_2$. The short
slots can be taken on $V_+,V_-$, at distances of
order $|\Delta x|$ from $m$ and strictly positive.
The midpoint determines their two parameters and
orthogonality becomes exactly $x_1z_1=x_2z_2$.
Thus a true crossing in the first copy with the
other held fixed gives a positive rhombus. A regular level
can be chosen to avoid local extrema and plateaus of the scalar on
these intervals. Every position at the chosen
level in their interiors then has true crossings
arbitrarily close, by applying A7 on shrinking
subarcs.

A component of the maximum level is therefore a
nontrivial interval and on each side sufficiently
close the product is strictly smaller. There is
such a component with parameter on both sides by
the initial and final strict bounds just shown.
On it the path has the form
$$
             (x,q/x),\qquad x\in[d,e],
                       \quad \sqrt q<d<e,\quad q>0.             \tag{1}
$$
Orient in increasing $x$ on this interval. In fact
$x$ is strictly monotone on a slightly larger arc,
and so are both $x+z,x-z$ in the same direction.
Indeed on (1) the two ordered signs of $U,V$ agree
strictly. They stay weakly so near the endpoints by
Part VII §3. Together these signs imply
$\Delta x>|\Delta z|$ on distinct near pairs since
$|a|<1$, $\lambda=1$.

#### 2. The four supports and countability of their ends

Use coordinates
$$
      s=(x+z)/2,\qquad y=(x-z)/2,\qquad
                      Q=s^2-y^2=xz
$$
centered at $m$. This is an orthogonal frame with
a uniform scale change. Write
$$
    s(u)=(u+q/u)/2,\qquad y(u)=(u-q/u)/2 .
$$
Our opposite long slots follow
$$
         P=(s(u),y(u)),\qquad A=-(s(v),y(v))
             \qquad(d\le v<u\le e).                            \tag{2}
$$
Their two departure ends are $u=e$ and $v=d$,
respectively. The short slots $B,C$ are on the
positive $s,y$ axes (the rays $V_+,V_-$ in some
order). Use the initial intervals traversed by
the two varying arms of the walk at $m$, up to
their first departures from these rays. Write
their lengths in the new coordinates as $b_*,c_*$.
We call these the short ends.

All four ends can be listed independently of the
gates. For the short arms note that they are parallel
to the original axes. On either arm $D$ in the
original coordinates is nonzero away from $m$
and strictly monotone, as long as the position stays
in the positive quadrant, including a possible last
point on its boundary. Thus all these times including
the last are ordinary. Use also O §1 for monotonicity
along a line. There must be a first departure since
the arms do not contain the origin of the original
coordinates. At departure we have a nonflat point,
since arbitrarily small connected pieces leave the
axis. The positions are therefore countable by
C Theorem 5 and the countable ends of maximal
geometric line intervals.

For (1), first list $q$ by the nonlinear support
of the conic in $K$. On each such level there
are at most countably many positions $R$ in
$0<z<x$ from which a simple arc with both copies
in $K$ departs immediately to $xz<q$. Indeed
two distinct sufficiently close such ends are
impossible by taking disjoint small entering arcs and
a regular common level just below $q$, as in §1.
The short rays available at $m$ are the same for
the entire comparison. This proves the assertion
for both long ends.

The candidate corners used below are specified
by **two or more** slots being at these listed
ends in (2) and the two-axis midpoint equations.
Every pair of coordinates in that parametrization
determines all the others up to finitely many
choices, as verified in §4. Thus all four positions
at any corner are on a countable list. Require
that none be a gate or a gate reflected about
one of the listed centers. This is a permissible
choice in advance by the preceding arguments.

#### 3. Genuine passages through the ends

At a long end we have a true traversal of a short
inner piece of the conic continuing onto an arbitrarily
short piece of the indicated strict departure.
The same holds on the needed side of (1) for
any long interior position of a listed corner.
Indeed each sufficiently short subarc is supplied
by Part VII §5. Take it short enough to avoid
the fixed finite joins, using §2. Its physical
copy is one trace. On an arc this gives the
required true traversal by trimming and using
its interval coordinate.

For a short end call it traversable if a genuine
straight interval extends through it, including
both sides. At every short end, traversable or not,
there are true passages from the line to off-line
positions in arbitrarily small neighborhoods of
the end. At a nontraversable end there is also a fixed
inward interval with true traversals from its
inner end to off-axis positions arbitrarily near
the short end. The limiting path images for these
traversals can be kept on that interval apart
from arbitrarily small neighborhoods of the short
end. At either type of end use a subsequence of
the off-axis endpoints having one strict sign of
the transverse coordinate.

To prove this, use the ordinary walk passage at
the short end $p$. In a punctured interval just
inward of it all positions are free on the line.
Indeed use C Theorem 5 on the reflected walk
interval in $-F$, so all points sufficiently near
the end are interior to genuine intervals, and
use the strictly varying original $D$ on these.
The tiny-axes comparison of orthogonal arms forces
every position of $K$ sufficiently near each such
inner point to be on the same line. Both original
coordinates there are positive.

Take a fixed sufficiently
late stage of the walk approximating a short
time window from an inward free position to a
position off the axis, entirely within the
neighborhood of the indicated inward line.
In its first limit the initial end is exactly
on the line, the other off it. Its trace chain
has no join at $p$. Thus a first trace leaving
the line gives the assertion for traversable ends,
by using arbitrarily small initial windows. For
a nontraversable end the initial straight portions
cannot pass through $p$ to the other side, as
one of them would traverse $p$. Therefore the
first trace that leaves the line starts on the
inward side and contains $p$, by freeness on
the punctured inward interval. We may choose a
true passage on it from a fixed inner position
to an off-line position.

Trim these true passages to obtain the assertion
with arbitrarily small departure neighborhoods.
For a prescribed small radius $\rho$ use the ball
of radius $\rho$ at $p$ and a sufficiently thin
tube along the inward portion outside the half
ball. On compact inward pieces only the axis is
present, so the tube sides have clearance in the
limit and the inward end of the tube can be
extended beyond the whole chosen trace. Stop
at the first exit from the union. If necessary
take $\rho$ much smaller than the distance to the
chosen off-axis endpoint. A limit of these initial
passages has an off-axis point in the closed ball,
since otherwise it would give the excluded straight
traversal through $p$. Trim there and trim the
initial end to a fixed inner position, keeping
the off-axis part within the same ball. This
proves the stated property.

#### 4. A strip of principal assignments

Put $B=(\beta,0), C=(0,\gamma)$ in the coordinates
of §2. The midpoint equations on (2) give
$$
      \beta=s(u)-s(v),\qquad \gamma=y(u)-y(v).                 \tag{3}
$$
Both are positive and the scalar equation holds
identically. We increase the four coordinates
$$
                       u,\quad -v,\quad \beta,\quad \gamma
$$
toward the four ends $e,-d,b_*,c_*$, respectively.
Equivalently use $s(u),-s(v)$ for the first two.
Any two coordinates determine a principal position
uniquely for $v<u$, since $s,y$ are strictly increasing
and
$$
     \frac{y'(v)}{s'(v)}>\frac{y'(u)}{s'(u)}>1.
$$
In particular fixing $\beta$ makes $\gamma$ strictly
decrease as $u$ increases. All these coordinate pairs
have nonsingular derivative. In the variables
$(s(u),-s(v))$ the outward normals to the four
constraints have strictly increasing angles in the
order
$$
                      P,\qquad B,\qquad C,\qquad A.            \tag{4}
$$
Indeed their directions are $(1,0)$, $(1,1)$,
$(y'(u)/s'(u),y'(v)/s'(v))$, $(0,1)$.
These facts also verify the countability assertion
used in §2.

Stay in the four inequalities, and consider the
boundary where at least one is tight. There is
a connected chain from a pure $P$ end to a pure
$A$ end in $v<u$. To see this take
$v=w-\tau,\ u=w+\tau$ for $d<w<e$, increasing
$\tau$ from zero to the first tight constraint.
The stopping value is positive and continuous in
$w$ by strict monotonicity. Near $e$ it stops at
$P$ alone, and near $d$ at $A$ alone. Each pair
of tight constraints occurs at most once, so
there are just finitely many corners. At a
corner the two active constraints at the extremes
of the order (4) are the ones bounding the strip
on its two sides. This follows from the strict
ordering of normals, or by linearizing at the
corner. Along the line given by either extreme
normal, heading inward on the opposite extreme
also heads strictly inward on every intermediate
constraint. Two nonextreme active constraints
do not exchange roles on the boundary there.

The scalar useful at this strip is
$$
\begin{split}
     G &= Q(P)-Q(A)+k\big(J(B)-J(C)\big),\\
     J(s,y)&=sy,\qquad k=2(P-A)_y/(B-C)_s>0.                 \tag{5}
\end{split}
$$
Indeed at midpoint roots, writing
$M=P+A=B+C$, the scalar in (5) equals
$M_s(P-A)\cdot(B-C)/(B-C)_s$. The factors are
positive near each indicated corner. Assign to
a slot the sign its own departure contributes
to (5). For $P$ it is minus, for $A$ plus.
For the short slots use the signs selected in
§3, taking the minus sign before $J(C)$ into
account. At any fixed corner these choices give
arbitrarily small off-support endpoints with
the prescribed signs. We will show the two
extreme active slots at every corner have the
same sign. The chain then contradicts the two
different signs at its ends.

All arguments below take place in small fixed
patches about one corner, where the diagonals have
positive lower bounds and (5) has the stated
equivalence with orthogonality. Intervals on an
assigned support are taken small enough that any
two variable support positions can be solved from
the midpoint equations by their nonsingular
derivative. This derivative condition follows
also from the coordinate independence in (3).
We use true traversals with the following degree
convention. A midpoint solution with slack on its
two variable arcs has degree one modulo two there,
and one can add a third variable on whose two end
faces (5) has strict opposite signs at midpoint
roots. The resulting degree is one. Indeed first
homotope the scalar to a linear function of this
third parameter, then use the midpoint degree.
Straightening small geometric errors and
interpolating interval coordinates gives the same
degree on actual passages, even with backtracking.
The third variable need not follow a smooth arc
if the signs and the slack hold over its full
limiting image. The approximations to any fixed
positive and negative endpoints are taken only
after the passages and margins have been chosen.

#### 5. A corner with two active slots

We show that opposite signs are impossible if
the other two slots are interior. The same proof
allows one of the other slots to be at a traversable
short end, since its true support then extends
past it. We will use this extra option at a
three-slot corner.

First suppose we have genuine support intervals
through both other positions. Use one active slot
as a variable from the support to a nearby
off-support endpoint of its sign. Use the other
as a fixed off-support position of opposite sign,
arbitrarily closer to its support. For these choices
the two interior support variables solve the
midpoint equations throughout with slack, and
(5) has the two strict opposite signs at the
ends of the variable passage. The preceding
degree convention gives the contradiction. The
passage need not start on the inward side of
the end.

The only possible difficulty is an interior
short position not covered by an open genuine
interval. If both long ends are active, fix
$P$ slightly beyond its end and vary $A$ from
its end to the other side, decreasing $Q(A)$
farther than the small decrease in $Q(P)$.
All short parameters prescribed by the midpoint
equations are **strictly larger** than their
corner values. Indeed both coordinates of $P$
increase strictly and those of $-A$ decrease by
§1. They can be kept arbitrarily close to the
corner values, hence with room on genuine
intervals by C Theorem 5 at each interior
position, or by traversability. Apply the same
degree. If both short slots are active, the long
interior positions have genuine intervals by §3.

It remains to treat an active short and an
active long slot, with the other short interior
position possibly exceptional. Fix the active
long traversal from its conic to a selected
off-conic endpoint. In the active short slot
use a small nonconstant passage of pins on
the strict sign side, so close to the short end
that the same two signs and midpoint slack
hold uniformly. Such a passage exists by
trimming a true crossing of two intermediate
nonzero values of the transverse coordinate
in §3. The interior long interval is genuine
by §3. In the interior short slot only, use
a small interval of the actual stage walks,
crossing the desired position along the
given short arm. The passage is in ordinary
times. It thus converges in the two limits
to the indicated monotone segment. We are
free to take these stages later than the
ones used to obtain the other three paths.

The uniform odd degrees give on the actual
paths compact connected sets of roots spanning
the pin interval, by clopen separation and
homotopy invariance. Take first limits with
records at each sufficiently late stage.
The active short slot moves, and the active
long slot is strictly off its assigned conic,
since at a second-limit root the short pin
contribution to (5) is nonzero with uniform
slack. Every root uses a gate in the interior
short slot. On the connected set that gate
is constant, by finiteness.

Apply G §5 with this single gate. No principal
part with motion is possible since all three nongate
slots would move, so the genuine interior long
slot on its nonlinear conic forces the other
long slot onto the same conic by finite
intersection. Neither is tangency at the short
gate possible. Indeed in a sufficiently small
neighborhood of the indicated interior short
position, $K$ is contained in its line and
finitely many levels of the original $D$.
Use the reflected short arm in $-F$, C Theorem
5 and the tiny-axes test, just as in §3. The
levels here are nonzero and the original
coordinates strictly positive. Thus the only
possible local line support of a tangent gate
is the indicated short axis, which misses the
active short pin. Consequently by the
fixed-gate conclusion of G only a fixed
opposite is possible in the presence of motion.
This contradicts the movement of the active
short pin. This finishes the two-slot argument.

#### 6. At least three active slots

Let $i,j$ be the extreme active slots in (4).
First suppose any short end among these two
is nontraversable, so that §3 supplies true
passages from its inward side to arbitrarily
small departures of the assigned sign. This
case includes all corners where $i,j$ are
the two long slots.

Choose an intermediate active slot $k_0$,
necessarily short, and hold its value fixed
on the line a little inward of its end.
On the principal surface this cuts out a
small interval with one endpoint at the $i$
constraint and the other at the $j$ constraint.
Indeed the direction along that level of $k_0$
has opposite strict signs against the two
extreme normals. Inward displacement by a
small amount $\epsilon$ gives an interval of
length comparable to $\epsilon$, on which
every other intermediate constraint is strictly
interior with slack comparable to $\epsilon$.
This follows by linearization with the strictly
ordered normals, or by using the two extreme
coordinates as local coordinates, in which
each intermediate one has both partial
derivatives positive.

The fourth slot $l$ is interior along this
whole interval and has a genuine passage with
room about its positions. For a long interior
position use §3 at the original corner. If $l$
is short the extremes are the two long slots,
so its value is strictly below its corner
value throughout the slice, by (3), and as
close to it as desired. This gives the assertion
also in case of an exceptional division at that
corner, by C Theorem 5. Take the actual $k_0$
slot fixed at any true position tending to its
prescribed value. First fix $\epsilon$, then
use departures in $i,j$ sufficiently small
compared to the resulting slack.

Use independent true passages in $i,j$ from
slightly *farther inward* than their full
ranges on the slice to the selected off-support
ends, and the genuine interval in $l$.
Normalize both $i,j$ parameters to $[0,1]$ in
this order. The vector equations have no root
on an inward end face or on the ends in $l$,
by the sliced description. At an outer face
of $i$ the slot $j$ must be on a strict inner
interval of its support at limiting midpoint
roots, and likewise with the roles exchanged.
Thus the scalar (5) has the prescribed strict
signs on these faces at midpoint roots.
All these facts have slack. On the exact
supports the projected solution set is the
slice just described, and the possible
departures were chosen in arbitrarily small
neighborhoods of the two ends. In particular
both outer faces cannot occur together at a
midpoint root.

If the signs disagree, homotope (5) to the
difference of the two normalized parameters
with the appropriate sign. Boundary clearance
holds by the preceding paragraph. Now return
the two small departures to their ends, by
continuous projection onto short smooth support
arcs and clipping, and straighten all three
parameters along the arcs by interpolation.
Throughout this second homotopy the projected
positions remain in the same small ranges and
the outer and inner ends are preserved up to the
chosen small errors. The model has one transverse
solution. On the slice the $i,j$ normalized
coordinates vary strictly oppositely with
nonzero derivatives, and their difference
changes sign between the two ends. The two
vector equations are independent there by §4.
This gives odd degree, hence the required
contradiction.

#### 7. A traversable extreme short end

The only remaining active triples in (4) are
$P,B,C$ and $B,C,A$ with the extreme short end
traversable. Denote this extreme short slot by
$i$, the other short slot by $j$, and the
active long slot by $h$. The remaining long
slot is interior. By §5 applied to $h,j$,
using the straight extension through $i$,
their signs agree. If $j$ is also traversable,
apply §5 to $h,i$ as well, and we are done.

Suppose then that $j$ is nontraversable and
that $i$ has sign opposite to the common sign
of $h,j$. Hold $i$ just off its axis, of that
opposite sign, arbitrarily near the corner.
Use a genuine interval of the remaining long
slot and true passages from the inward side
through both $h,j$ to off-support endpoints.
We justify carefully the three-variable degree
for this case.

In the model fixing $i$ exactly at the corner
value, the two parameters of $h,j$ run in the
**same** direction on the principal surface.
By (4), $i$ is extreme. Thus the
level of its coordinate has the same strict
derivative sign against the two other normals
in one direction. Use outward parameters
$w_h,w_j$ zero at the corner, negative on
the inward sides. Locally the midpoint roots
on the supports form a single smooth curve,
with both $w_h,w_j$ increasing towards zero.
Take short inward ranges $[-\eta_h,0]$ and
$[-\eta_j,0]$ and an interval in the remaining
long slot containing the necessary positions
with slack. On either inward end face, any
midpoint root has the other varying slot
strictly inward. On either outer face, midpoint
roots have the other varying slot at its end.
These assertions persist with the latter
condition weakened to arbitrarily near the end
when we allow sufficiently small displacements
of the three active slots.

Choose the departures in the following order.
First take a sufficiently small departure of
the long slot $h$. Then take that of $j$ so
small that its transverse errors anywhere
on the passage cannot change the scalar sign
on the outer end face of $h$. Finally take the
fixed position in $i$ sufficiently close to its
end. On the outer end face of $j$ the $h$
contribution always has the common weak sign,
by $Q\le q$ throughout the long departure.
Thus the common strict sign prevails on both
outer faces. At midpoint roots on either
inward face both varying slots are on their
supports in the limit. Hence only $i$ contributes
to (5), with the opposite strict sign.

Use the two outward coordinates projected back
to the closed inward ranges. The expression
$-w_h-w_j-\eta$ for a sufficiently small fixed
$\eta>0$ is positive on the inward faces and
negative at midpoint roots on either outer
face, by taking the small displacements after
$\eta$. Thus homotope (5) to this expression
or its negative with matching signs. As in §6,
return the displacements to zero and straighten
the passages. The model curve has strictly
increasing $w_h+w_j$ with nonzero derivative
and crosses $-\eta$ exactly once on the prescribed
ranges. The resulting degree is odd. This proves
the contradiction and completes all possible
corners.

The signs on the two active boundary arcs at
every corner must agree, while the first and
last signs differ by (5). Thus (1) is impossible.
Together with Part VII §§6–7 this excludes every
change of symbol in Part VI §7.

### IX. Two incompatible traversals at the center

Return to the original axes of Part V. By Parts VI–VIII
the connected positive crossing $H$ of the pin window
in Part V §4 has, on each sufficiently late chosen
stage, the symbol
$$
                   e_*=(1,1)/\sqrt2 .                         \tag{4}
$$
Indeed the positive continuations containing the whole
pin crossing have the indicated symbol, since all routes
from the exit preserve it. We use their classification
on $H$. Formula numbers continue Part V.

#### 1. A single limiting corner

Return to $H$ in the pin window. Every tuple there
off direction (4) is a square. By the two details
in Part V §4 the attached assignment at such a tuple must
have an axial line as the support of $A$. In the
mixed case this would be the zero pair and would
force an axial $e_*$. Thus it is a fan with $P$
on the perpendicular to the axis supporting $A$.
In particular at $A\ne0$ this assigned axis is
the one through that position.

At a fixed stage the following two compact sets have
empty interior in $\mathbb R$
$$
  \{P_x:(A,B,P,C)\text{ in }H,\ A_y=0\},\qquad
  \{P_y:(A,B,P,C)\text{ in }H,\ A_x=0\}.                       \tag{5}
$$
Consider the first. Away from (4), at nonzero $A$,
$P_x$ belongs to the countable list from the vertical
supports. At $A=0$ on a square the nonzero gated slot
determines all the positions up to finite choice.
Here zero is not a gate by genericity. At direction
(4) with $A=(a,0)$ write $P=(k,k-a)$. A gate at $P$
or at $B,C$ fixes $k$, since $B,C$ both lie on
$x+y=k$. If $A$ itself is a gate then $P$ lies on
the diagonal line through that gate. Its intersection
with $K$ contains no interval, by genericity of the
gate on the horizontal axis and C Theorem 5. Thus
the set in question is covered by a countable set
and a finite union of compact sets without intervals.
The second assertion follows in the same way.

Take $P_x$ as a scalar at nonzero horizontal $A$
and $P_y$ at nonzero vertical $A$, using the whole
closed interval between these values at $A=0$.
The union of the values over $H$ is an interval
by the closed graph with connected fibers.
Outside the two sets (5) every value of this interval
must come from a square at $A=0$ with $P_x\ne P_y$.

The lengths of the intervals just obtained tend
to zero along the chosen sequence. Otherwise fix a
nontrivial common inner interval after a subsequence.
For every one of its values $k$ there are squares
as above at $A=0$ with intervals between $P_x,P_y$
approaching $k$. Indeed the complement of (5) is
dense. Those two coordinates must tend to one
another since in any limit the other three positions
are in the first quadrant. A square there at zero
has its two adjacent vertices on the two axes.
Consequently both $(k,0),(0,k)$ belong to $F$ for
every $k$ in the common inner interval.

In each of these new axial intervals $K$ locally lies
in just the line except possibly at finitely many
interior positions. This is the three-axis test of
Part II §1, using the reflected axial
intervals in $-F$ and the genuine short intervals
at zero. Thus choose $k$ in the common interval
with these two local properties. The squares giving
this $k$ must have both adjacent positions exactly
on the axes already at the fixed stages, forcing
$P_x=P_y$. This contradiction proves the assertion
on the lengths.

After a subsequence the interval tends to a single
number $R>0$, using the angular and size bounds of
Part V §§2,4. In the connected second limit of $H$, therefore,
$$
                     P_x=R\quad(A=(a,0),\,a>0),\qquad
                     P_y=R\quad(A=(0,-a),\,a>0).
                                                               \tag{6}
$$
At $A=0$ the limiting position is $(R,R)$.
For this last assertion the limiting directions
are (4) since any other limiting tuple there
would be a square at zero in the quadrant.
All limiting positions of the pin are now on the
two designated signed rays.

#### 2. Two genuine straight intervals

On the negative vertical pin arm write
$A=(0,-a)$, $P=(R+p,R)$ with $a>0$. A square
would require the two adjacent positions, in either
order,
$$
      \left(R+\frac{p+a}2,-\frac{p+a}2\right),\qquad
      \left(\frac{p-a}2,R+\frac{p-a}2\right).
$$
They cannot both be in the first quadrant. Thus
the direction is (4), giving $p=a$. We have
obtained a whole horizontal interval in $F$
to the right of $(R,R)$.

Consequently every position $X\in K$ sufficiently
near $(R,R)$ with $D(X)>0$ must lie on this
horizontal interval. Indeed the point of equal
$D$ on the interval has its negative on a genuine
horizontal traversal of $-F$ by C Theorem 5,
since the point is strictly inside the interval
and sufficiently near its starting end. Its $D$
varies strictly there. Any different position $X$
would give the tiny-axes contradiction (2) of
orthogonal arms, since both coordinates are positive
and the shifts are nonzero.

For $A=(a,0)$ write $P=(R,R+p)$ in the limit.
For all sufficiently small $a>0$, $p$ is small
uniformly, by compactness and the $A=0$ assertion.
A direction (4) here would give $p=-a$, precluded
by the preceding paragraph. Thus we have a square,
and necessarily $p\ge0$. Its adjacent positions are
$$
                 (R+t,t),\qquad (w,R-w),
             \quad t=(a+p)/2,\quad w=(a-p)/2 .
$$
Thus $a/2\le t\le a$. In particular $F$ contains
a whole small interval $(R+t,t)$ from $t=0$.
To see coverage use connected crossings of the
pin ranges $[\epsilon,a_1]$ inside this positive
arm for fixed sufficiently small $a_1$, letting
$\epsilon\downarrow0$. The first displayed position
is distinguished by being near $(R,0)$ on this
range. Its $t$ coordinates therefore cover the
intervals between $\epsilon$ and $a_1/2$.

It follows that $K$ contains no position $(k,0)$
with $k>R$ sufficiently close to $R$. Indeed
$$
               D(R+t,t)=R^2+2Rt
$$
takes the value $k^2$ at a small positive $t$.
Use the genuine negative interval as above and
the two short axial shifts, both nonzero.

#### 3. An actual crossing at zero

At each sufficiently late fixed stage take a smaller
compact connected crossing within $H$, now spanning
a shorter fixed pin window and staying over it.
Choose this shorter window **after** §2, so that
every possible $(R,R-a)$ for a positive $a$ in
the shorter window lies in the neighborhood where
the positive $D$ exclusion of §2 holds. The smaller
crossing still has $A$ positions spanning both axes
and thus meets direction (4). Take a point on this
crossing at its fixed positive horizontal pin end. The direction is different from
(4) by a uniform margin, by compactness and the
last calculation at such pins. Take nested components
through this point where $|e-e_*|\ge\epsilon$ as
$\epsilon$ decreases to zero. Each reaches equality
and lies on one fan with the horizontal axis at $A$,
by Part V §4. The line at $P$ is therefore vertical, with
fixed abscissa $k$ throughout these components,
since it contains the original $P$. The closure of
their union is a compact connected subset of the
fixed-stage family and contains an attachment of
direction (4) in the required form, a square
with
$$
    A=(a,0),\qquad P=(k,k-a),\qquad
              \{B,C\}=\{(k,0),(a,k-a)\}.                      \tag{7}
$$
All its $A$ positions are on the horizontal axis.
In particular this assertion concerns a connected
set with the actual fixed-stage records, not just
a chain of adjacent plane tuples.

In (7) we have $k\to R$ by §1. The case $a=0$
is impossible even at the fixed stage. The abscissa
$k$ comes from a listed vertical support and the
four positions in (7) at $a=0$ can all be excluded
as gates in advance. This is a countable exclusion
over all frames given by the two listed axes and
all such vertical supports.

If $a>0$ occurs on a subsequence, its limit must
be zero. Otherwise §1 and the shorter window give a
limiting $(R,R-a)$ excluded by §2. Now each positive $a$ in (7) would give
$D(P)>0$ and hence $k-a=R$ by §2. Then $k>R$
with $(k,0)\in K$, also excluded by §2. Thus the
fixed-stage attachment has $a<0$. The projection
onto $A$ of the connected subset just obtained
contains a nontrivial horizontal interval on
both sides of zero. By EP III §3 it is a finite
chain of genuine traces on that line with changes
only at the fixed gate positions. No change can
occur at zero. Hence a genuine horizontal interval
through zero is available.

Repeat the entire test with the axes interchanged,
reversing the traversal of $F$ and using the other
actual bend. It gives a genuine vertical interval
through zero on the same stabilized family. These
two transverse genuine traversals are impossible. In a small square about zero trim the actual paths
between opposite walls in arbitrarily thin strips
around their lines. The two parameter portions are
disjoint since each has endpoints away from the
other strip and any common subinterval would
require an endpoint in the other portion. Their
images must meet by alternating ends, contradicting
simplicity of the original curves. This proves the
claim.

<a id="reduction" name="reduction"></a>

## Reduction. Eliminating matched excursions on arbitrary compact limits

Use the compact collapse setting and the walk and matching
hypotheses listed at the start of
[the straight-radius argument](#radius) (M).
In particular use the full-range records and
the physical matching[†](#ref-no-excess) (N) §5. No bound on
length or local connectedness of the compact limit $K$
is assumed. This is a reduction **after** the obstruction
has given a matched pair. It does not assert that the
global sign comparison gives such a pair.

**Claim.** Such a matched pair is impossible.

Here is the proof with the replacements needed in the
ordinary-walk arguments. We refer to the compact and
exceptional positions notes as C and EP. S is
[straight traversals](../compact/straight-traversals.md),
including G. Use the walk[†](#ref-compact-walk) (W), the
extra cuts[†](#ref-horizontal-cuts) (H), and the conventions
for time fibers and stages in M. Throughout, a stage
limit means the limit in the original polygons at a
fixed stage. We use the two-stage convention including
further limits as orders are specified. Plane positions
and times can always be kept, retaining the EP component
records for G at fixed stages.

### 1. The two ordinary ends

Translate the common center to zero. The first excursion
has physical support $Z$ in a closed quadrant $Q$, and
the other has support $-Z$. Both visits at the base
are at a singleton quotient fiber. On the interiors
there is no visit to zero. Apply in order

* the portal angle comparison[†](#ref-portal-angle) (PA),
* the gated midpoint test[†](#ref-portal-midpoint) (PM).

The first says that a nontrivial time fiber is a radial
interval. The second makes **all sufficiently short arms
ordinary**, including the normalized opposite copies.
Here ordinary means the whole quotient fiber is one
point. The physical passages on these arms are continuous
and the stage approximations converge uniformly in plane
position in the two-stage sense. The two copies agree in
ordinary order after normalization and reparametrization.
Indeed the two projections of the matching are monotone,
and on these portions a plateau on one side would give
a pause on the other. The angles on the rest of the
open excursion are ordinary continuous functions, even
at a nonsingleton fiber, because the time fibers are
radial and avoid zero. Use the ordinary arms to define
the two closed limiting angular intervals.

We will also use the following consequences.

1. At a point of $K$ with singleton quotient fiber,
   any nontrivial compact connected subset of $K$ through
   it contains a free graph interval. This is C Theorem 6
   in the nonstraight case. A straight interval through
   this point, possibly just ending there, cannot have
   no free subinterval by the definition of the quotient.
   Consequently a sequence of moving projections on single
   supports stabilizes if its nontrivial connected limit
   contains even one such point. Indeed all late sets
   must cross a common inner interval of the free graph
   on a subsequence, by a connected exit in its
   neighborhood as in
   straight pairing[†](#ref-straight-pairing) (P) §2.
   This observation applies throughout the ordinary arms.
2. In any straight segment of $K$ through an ordinary
   point the sufficiently short punctured sides there
   that are present are pure. More generally the interior
   of a straight interval consisting of ordinary points
   is pure except for the finite flatness exceptions
   in C Theorem 5. For the latter assertion use EP I §5:
   off-axis approaches at a flat point give an approached
   subinterval ending or passing there, contradicting
   ordinariness. For the assertion about sides at one
   point, there are only finitely many portals contained
   in each fixed straight interval. In
   the portal comparisons[†](#ref-portals) §§2–3 one only
   needs a finite horizontal chain of genuine traces in
   the second version, supplied on the whole interval by
   C Theorem 5. Hence the proof of (5) and finiteness apply
   across the finite nonflat exceptions too. Any nontrivial
   quotient fiber containing an inner point of the segment
   in its relative interior has the same line by flatness.
   These maximal nonfree intervals are finite unions of
   portals. Thus a fixed maximal segment contains only
   finitely many such fibers, all closed, and a short
   interval at the ordinary point avoids them. A fiber
   meeting a line interval only at its endpoint and on
   another line is likewise impossible by flatness.
3. Inside any compact angular band strictly interior to
   the full angular range, all sufficiently small nonzero
   positions on either sign have neighborhoods with no
   nontrivial quotient fibers, by PM §3. The quotient
   is a homeomorphism there and local connectedness is
   available. At each sufficiently small nonzero target
   of $Q$ the one-chart part of PM also excludes all
   nonfree intervals in directions near the radius and
   its perpendicular in a neighborhood of the target,
   with slack depending on the target.
4. For an interior ray in $Q$, any nontrivial time fiber
   on the ray contains a full portal by
   the cluster description[†](#ref-cluster-sets) §§5–6:
   either one side gives it or the two axial sides span
   the whole quotient fiber. Use
   the first-hit test[†](#ref-portal-first) with
   the portal order lemma[†](#ref-portal-order). The first
   hits of every sufficiently small abscissa along the
   ray on the two arms must be reflections across it,
   reversing the second arm as usual. The opposite
   baseline is available by N §5. In particular if the
   limiting angles are two numbers $\alpha,\beta$, the
   only such interior ray is their bisector. All first
   times tend to zero by strict positivity of the
   abscissa off zero.

The countable exclusions of reflected supports used at
the gate-selection stage can be imposed in advance:
the overlap replacement[†](#ref-nonlc-overlap) §1 proves
countability of the possible centers from just the
ordinary ends. PA and PM used to obtain these ends
require no such exclusion.

### 2. Local uses of straight traversals, trees and stages

All uses of S §1 on the short arms, including uniqueness
of an interior straight traversal against a second
**ordinary** visit on those arms, hold as stated. Here
are the localization details.

For two such visits use small time neighborhoods in the
ordinary arms. The straight traversal has pure punctured
intervals near the proposed second visit by §1 above.
No other visit can occur on the open pure intervals
by W. The stable crossing argument in S §1 uses only
these two ordinary time windows and the Jordan stage
circuits. Thus the two departures and their entire
small neighborhoods in S may be taken ordinary. The
one-sided traces of S §2 have arbitrarily small plane
diameter by quotient control at each singleton fiber,
with no shared interval by H §2. Their uses in the
charts, and the genuine crossings from C Appendix A7,
are unchanged. The comparisons of S §§3–6 involve
these same local passages, the genuine vertical pieces
and the vanishing middle. Uniform physical approximation
and the stabilizations are just those above. The
generic gates on the auxiliary vertical use the
section property as before. In particular an eligible
nonfree straight gate cannot be the repeated point:
the latter is ordinary and is not in a free patch.

For Appendix R of S, all the fixed short rays have
pure punctured intervals by §1 above. The only
additional local connectedness step, obtaining the
two left arms, can be replaced by continua. Take a
small compact connected neighborhood of the repeated
point in $K$. Such neighborhoods exist since it has
singleton quotient fiber, by lifting compact connected
neighborhoods in the locally connected quotient
under the monotone map. From each of the two indicated
left positions, take a component cut off by $x\le-\epsilon$ inside this neighborhood. It reaches
$x=-\epsilon$ by boundary bumping. The missing central
left sector separates the two angular ranges. Send
$\epsilon$ to zero, obtaining a continuum from each
position to the vertical axis, where the only possible
limit is zero by purity of the punctured vertical.
At all but countably many intervening abscissas C
Appendix A7 supplies a genuine localized crossing
in each continuum. Thus (1) of S forces the two
left rays as there. The rest of Appendix R uses
only the resulting local six-ray star and the
ordinary stage passages. This proves the local use
of S.

Use exact directions[†](#ref-exact-directions) (X) §2
on the short arms even when the long stages are kept
fixed. The one-gate and symbol arguments there are
entirely at fixed stage. On passing to limits the
short positions are ordinary. Any nontrivial limiting
motion fixes its single support by §1 above. For the
tree description there is a direct compactness
observation that avoids a global finiteness assertion
over all line directions. For any converging sequence
of main-line directions, a Hausdorff limit of their
bounded main intervals and of the attached segments
consists of one interval and segments normal to it.
Every nontrivial such segment belongs to $K$. In the
**limit**, the segments of length at least any positive
threshold are on finitely many parallel lines by C
Theorem 5 and EP I §1. At each foot merge the intervals,
using the two sides separately. This gives exactly
the tree and simple connections of X §2. Straight
or conic passages on the ordinary arms are injective
by the absence of any repeated interval. This gives
all the short-projection conclusions of X §2, including
for unmarked parts of a larger network.

The use of P also allows two short stages, one of
them fixed temporarily. In the final limit both short
passages are ordinary. In P §4 with $l$ still fixed
the $C$ passage is exact. For any moving projection
of $C$ the same stabilization applies. In the only
use with $C$ fixed and $B$ moving, the bridge starts
from the prescribed reflection with label $i$, hence
at a true position on $B(I)$, including the exceptional
point $p$ when $C=Q$. This one ordinary point suffices
for the stabilization of $B$ by §1. For a vertical
$C$ traversal the aligned line and tree assertions
are already sufficient. The fixed-$l$ gate list
at $B$ misses $p$ for the same reason as in S.
The rest of P involves only the true oblique and
vertical passages and the fixed finite lists.

Splicing on ordinary subintervals is always as in
P §1, using exact common contacts on the later
and ancestor circuits. At fixed stages only finitely
many joins are used. With a nonordinary part between
two free cuts, splicing still gives H's graph
approximation there: no graph values can be lost at
the two cuts, which have singleton fibers. The
strict compact sign and disjointness requirements
on closed subintervals therefore persist. In
particular the support of a spliced path lies near
the graph in the sense of pairs of times and plane
positions, and every given interior graph position
is approached.

### 3. Long passages and winding

This section concerns the tests which can run far from
the two ordinary ends. No parametrized physical walk
on the whole excursion is needed.

For a plane point $D$ outside the closed physical
support, each compact convex fiber $T_t-D$ misses zero.
Choose a continuous field $g(t)$ with
$$
                        g(t)\cdot(T_t-D)>0
$$
meaning positivity at every position. Indeed use strict
separation on each fiber, upper semicontinuity on a
neighborhood, and a partition of unity. Normalize
$g$ to be a unit vector. For a full loop any such
field has the same winding number, since two choices
are nowhere antipodal. The late stage paths have
exactly this winding about $D$ by graph convergence
and the same comparison. The same holds under
splicing with all stages sufficiently late. The
two normalized matched copies have identical parities:
on the common matching parameter the two fields
have positive product against at least one common
nonzero vector at each parameter by N §5, so again
are nowhere antipodal. The monotone reparametrizations
have degree one up to sign.

One can also use an open excursion of a strict angular
inequality, closing the passage by a chord on its
boundary line. All positions over either endpoint
are on this line, possibly including zero. A plateau
of the time correspondence across an endpoint adds
only positions on that line. For a test point off
the line include the closing segments between all
possible endpoint values in the closed support.
The same field construction works, taking a common
unit normal pointing from $D$ toward the line on
the closing segment and near the endpoint times.
All these choices are strict. Cutting a little
inside the ends and closing by the new short-height
chord preserves every fixed required parity off the
line and support. This follows also by closing
inside the small-height band, which misses the
test points. The same observations apply to
trimming near zero at the ends of a full excursion.
Two close points on opposite sides at a uniquely
visited free arc have opposite parities, by the
transverse passage with all other times separated.
The analogous assertion at a regular strong crossing
uses its two opposite secant cones, as in the ordinary
case. All these comparisons hold with fixed slack on
compact subsets of the complement.

Thus a sliding-disk choice uses the compact physical
support and this winding, with no loss of the
strict normals or of the odd and even disks. The
corresponding two contact positions can be prescribed
on the other normalized copy. In particular either
order of the two end prescriptions is available by
reversal. When only their intervening portion is used,
it stays in a compact inner time interval of the open
excursion if the contact positions are off the closing
line. This holds even if the two physical positions
are at the same time: take actual lifted visits and
their intervening path, passing to a subsequence
for the order. The intervening times then converge
to that time and all limiting positions belong to
its fiber.

Here is the lifting convention at irregular contacts.
Take approximating positions in the graph limit on
stages tending to infinity and lift to each earlier
fixed stage, as in X §3. Use either incident endpoint
of a later join with vanishing error. The diagonal
choice in the original polygons gives the prescribed
positions **exactly in the first limit at every
earlier fixed stage**. Order and localization follow
from the monotone contractions. The limiting images
of the marks are dense in the time circle by W §3
and absence of pauses, using quotient diameter
instead of plane diameter. Thus lifted times return
to the prescribed time as the ancestor stage
increases. This works also for a finite number
of contacts, with free cuts bracketing any
required local windows.

These comparisons suffice for degree computations
with a fixed displacement at a corner or an endpoint.
For example on the roots of a vector equation
$Z-Y=\Delta$ the physical and angular inequalities
can be checked in the closed graph, including all
fiber choices, and then on sufficiently late stages
by compactness. The shift homotopies and affine
eliminations are done on the actual parameter
intervals of the stage paths. After eliminating
the scalar tests and closing $Z$, the remaining
degree is the parity difference about the displaced
ends of $Y$. It is enough to keep the closing
chord clear of the displaced $Y$. Indeed the
boundary map of the rectangle for the two-vector
equation has the winding difference, by adjoining
the chord on the $Z$ interval and using absence
of roots on the added rectangle. This works with
any continuous displacement depending on the $Y$
parameter. No homotopy of an arbitrary stage path
to a point-valued physical selection of the limiting
graph has been used.

### 4. Two numerical limiting angles

If the two limiting angles are equal, apply
the equal-angle argument[†](#ref-equal-local) only
to boxes on the ordinary ends. It proves monotonicity
of the perpendicular coordinate on both sufficiently
short arms. All four passages in these boxes are
ordinary. In §2 there, with no straight traversals
on the tails, X §1 uses stabilization only on
these true passages. In §§3–4 choose the long
pulse in a small punctured disk as in §1 above.
On any radial line its contact windows therefore
have the pure positions required for the
nowhere-dense height exclusion there. The long
stages after the local refinements are fixed
when applying P. The first straight intervals
are ordinary traversals, so the local S and P
conclusions of §2 apply, including at the finitely
many nonfree positions. This proves the claimed
tail monotonicity without needing the stronger
conclusion elsewhere on the excursion. Now
the monotone cusp argument[†](#ref-equal), already
in the compact setting of M, excludes the pair.

For distinct angles $\alpha>\beta$ use X §3 with
$\phi=(\alpha+\beta)/2$. Use the physical support
of the open angular excursion above $\phi$, the
chord on the bisector and the conventions of §3
here. A free patch at an interior angle for the
odd disk exists by continuity of the angle and
the free-interval theorem. The two long slots
of X §3 are its full passage and the portion
between the chosen contacts on the other copy.
The whole intervening portion stays at positive
distance from zero and strictly above the
bisector with slack. The disk and quadrant
exclusions are pointwise on the closed graph.
In the degree at $c=c_0$ do the shift homotopy
on the late stages. Its strict boundary tests
hold by the same inequalities and compactness.
After the scalar elimination use §3 above. Thus
the continuation with the exact lifted contacts
and every assertion up to the principal exclusion
in X §3 is unchanged.

#### Stabilization at a small positive short scale

There is a change of order in the uniform estimates
of X §3. Use $S=|B|+|C|$ and suppose there are
witnesses with $S\to0$ on the connected sets
from the first pin. As there, a single principal
part cannot connect such witnesses to a fixed
positive short scale, unless both arms have
perpendicular straight germs, already excluded
by M. This uses only §2 above.

Take the networks with directions $e_j\to e$.
First prove that $e$ is strictly inside the quadrant
and above the bisector, *before* asserting exact
stabilization. It occurs at limiting tuples and
is above the bisector with slack. At the upper edge
both normalized long positions would have to be
on that edge, so the short positions would lie
on it and coincide. Thus both short positions
would vanish by separation of their angles.
The component from the first pin down to $S=\rho$
for fixed small $\rho>0$ then avoids the network
direction, so lies on one aligned principal
assignment by G. Letting $\rho$ decrease slowly
gives the excluded principal connection.

Next the long directions $u$ at **any** witnesses
with $S\to0$ must tend to $e$. Otherwise use
the closed angular neighborhood away from $e$
as in X §3. The components out to its boundary
are on a single aligned mixed assignment and
$S\to0$ uniformly there. Perpendicular long
lines are impossible by the opposite limiting
positions and positive angular variation. More
explicitly their variations are bounded by those
of the vector sum. If the short slots use the
perpendicular lines their origin tends to zero.
The nonlinear long level cannot tend to zero
in its orthonormal frame: each long projection
stays away from zero, and a connected limit on
the two axes through zero would have constant
direction, contrary to the angular variation.
Thus the limiting long support is nonlinear,
and stabilizes by C Theorem 6 and connected
exit. Its center is exactly zero, fixing the
perpendicular short lines through zero in the
directions $e,Je$. This contradicts the angle
$\beta$ of the nonzero $C$ witnesses with the
relative error bounds in X §3.

Choose now a sufficiently small **fixed** positive
$\rho$ and take connected crossings from $S=\rho$
to $S=2\rho$ on the networks, within that band.
We can require the normalized long positions
there to have directions strictly interior to
the quadrant and above $\phi$ with fixed margins:
otherwise choose contrary witnesses along bands
tending to zero, using $u\to e$ and $Z-Y=O(S)$.
All limiting long positions in this band are
ordinary by §1(4). In fact all the corresponding
time fibers are singletons, and a visit at a
nontrivial quotient fiber necessarily has a
nontrivial time fiber by the cluster description.
The short positions are ordinary as well. The
connected limit of the crossings has positive
area and nonconstant plane projection: a limiting
zero short position would force both zero, and
nonzero positions have disjoint angular windows.
Apply the **proof** of X §1 to these crossings.
Off $e_j$ the single aligned assignment property
is inherited from the full networks; all their
one-gate mirror and attached motions likewise use
the direction and alignment of those networks.
Every macroscopic moving supported projection
here stabilizes by §1(1), and varying time
intervals are true ordinary passages. Hence the
simultaneous free-patch argument of X §1 gives
$e_j=e$ eventually. This use on a restricted
crossing does not require that the crossing
itself still contain a moving mirror.

The remaining magnitude estimates and the two
long-end exclusions in X §3 are unchanged. They
use the exact lifted contacts and exact direction,
the local germ bounds, and C Theorem 5 at a fixed
segment. Finally the lower-pin exclusion uses a
finite list of long gates and §2 above. Thus X §3
forces perpendicular straight germs, contrary
to M.

### 5. Oscillating limiting angles

We give the remaining applications to the oscillating
cases to specify which passages and support estimates
are needed.

#### Interior bands and overlap

Use the movable joins[†](#ref-seams) and
the slit tests[†](#ref-slit). They give the
angular bands[†](#ref-angular-bands) (AB)
and uniform sectors[†](#ref-uniform-sectors) (US)
conclusions on the indicated ordinary short arms,
including repeated-position and regularity exclusions,
the two-chart length bounds and bracketing on the
strict sectors. In the application with a peak
on each arm at an outer edge below, the same
conclusions hold in a punctured sector pointing
up to that edge with the edge itself deleted.
Indeed the two tests at every fixed interior target
have separated direction ranges strictly inside
the quadrant. Thus PM §1 excludes a nonfree
interval in either sign there, since at least
one range avoids the line and its normal. This
supplies the needed local connectedness at every
fixed target. Neither angular range is required
to be above the target.

When the two limiting intervals meet, apply
the overlap replacement[†](#ref-nonlc-overlap)
with OL and OE. If one or both intervals are
nontrivial, only equal-length nontrivial intervals
touching at one endpoint remain. The strict
one-sided assertion of
touching angles[†](#ref-touching-angles) also
applies. Its single-chart bracketing and
thin-return tests are given by the slit tests
§§3–4, its two-chart use by §3 there, and all
its short passages are ordinary. Its final overlap
comparison uses the same replacements. Thus in
the touching case the actual sufficiently short
punctured arms are strictly on their respective
sides of the common ray.

#### Reflection

Use [separated ranges](../matching/reflected-turns.md#separation) (O),
including the touching interpretation at the
start of [ordered descents](../matching/reflected-turns.md#descents)
(D). Select the regular visit $V$ on an ordinary
short arm in a compact interior band, small enough
for the regularity and local connectedness in §1.
At $V$ and its negative the balls for O §4 can
be taken inside these locally connected
neighborhoods. Thus the principal support
stabilization used there, even at a fixed first
long stage, is by connected exit on a free patch.
The strong tangency and uniqueness assertions
refer to physical positions, since these have
singleton fibers.

In O §2 use the two compact normalized passages
with free trimming ends near zero on both copies.
Use the common support of the entire excursion
for the maximum and the winding comparison of
§3 here. The open condition that both coordinates
are positive is well defined on the times by
radiality of all fibers. Exhaust it separately
on the two copies by finite unions with free
cuts as in O §2, using §2 here to splice. On each
compact new piece the signs hold with fixed slack
for the whole graph; keep that stage fixed and
require errors in graph distance tending to zero
on later pieces. At each step refine the complement
as accurately as required. This gives the uniform
bound on negative coordinate parts and one finite
gate list on every compact interior sector. For
the latter assertion, the preimage in the graph of
such a sector on the compact trimmed interval has
compact time projection inside the open condition.
The same holds after a small angular enlargement.
The fixed ball excluding gates near $V$ uses the
compact graph away from the unique visit. The
larger actual maximum convention still works:
graph convergence attains the common maximum to
any required initial accuracy, and the strict
clearance from $V$, both ends and the chord
persists. The portion between the visit and the
attained maximum has these clearances by time
localization.

In O §3 compute the parity at a fixed reference
displacement by §3 here, then propagate down to
the prescribed displacement by the strong tangent
test. The remaining estimates use only the plane
inequalities on actual positions, with the stated
small negative coordinate errors. In O §§5–6
the supported projections requiring stabilization
are short, with the tree and bridge arguments
of §2 above. This proves the same reflection of
physical germs in both cases, with direction
strictly between the two open angular ranges.

#### Descents and the reflected turn

All the regular-contact and two-pin tests of
D §§1–2 are on the ordinary short arms. Use
the preceding band assertions and the same
balls at regular visits as in O. In D §3 use
the entire angular component when required.
The angular and height conditions hold on
its physical support, including every fiber.
Use the common winding convention and the
maximum comparison exactly as above. It is
enough to keep the resulting long charts with
gates: the straight brackets and thin-return
argument are the two statements of the slit
tests §4. In particular this permits radial
nonfree intervals far from the origin on these
long passages. This proves D §4. The two-peak
argument and the one-height argument of D §5
apply by the observations at the start of this
section. The lower-arm and upper-arm order
conclusions are therefore available with the
same constants.

Finally use [the reflected turn](../matching/reflected-turns.md#turn).
Its §1 has the same maximum and winding conventions
for the positive upper component, now closed on
the horizontal, and the same regular and gate
choices. In §§2–4 the short supports stabilize
by §1 above. Each assertion that a **fixed positive
variation of long direction** in the shrinking
windows stabilizes a nonlinear long level follows
as in §4 here. Indeed the center is tending to
zero, both long norms stay bounded below, and the
sum of the opposite long positions tends uniformly
to zero. A zero limiting level would confine each
connected projection to a single radial half-line,
contrary to that variation. A nonzero limiting
level stabilizes by C Theorem 6. This applies
also at the end of §6 of the reflected turn.
The small nonlinear arcs in its §5 have the
regularity and dendrite neighborhoods there by
the slit tests and PM. Their true one-sided
passages use only ordinary points. The last
one-gate contradiction is unchanged.

This exhausts the limiting angular intervals
and proves the claim.

## Supplementary references

A dagger marks a citation to a separate working note omitted from this collection. The titles below identify the arguments cited in the text.

- <a id="ref-compact-walk"></a>Nested cuts and a limiting walk
- <a id="ref-ordered-match"></a>Degenerate coincidences and an ordered reflected correspondence
- <a id="ref-portals"></a>Intervals approached by oscillatory passages
- <a id="ref-horizontal-cuts"></a>Additional cuts inside nonfree straight traces
- <a id="ref-cluster-sets"></a>One-sided positions at the endpoints of a visit
- <a id="ref-no-excess"></a>Removing excess positions at a collapsed visit
- <a id="ref-full-ranges"></a>Keeping physical ranges in the second limit
- <a id="ref-portal-angle"></a>Only radial intervals can collapse along a match
- <a id="ref-portal-midpoint"></a>A gated midpoint test forbids an approached transverse interval
- <a id="ref-straight-pairing"></a>Pairing across a straight traversal
- <a id="ref-portal-first"></a>A radial portal forces symmetric first hits near zero
- <a id="ref-portal-order"></a>Some low traversals have the opposite order
- <a id="ref-nonlc-overlap"></a>Overlap comparison on a compact limit without local connectedness
- <a id="ref-exact-directions"></a>Exact directions at positive scale
- <a id="ref-equal-local"></a>Two ends with a common limiting direction
- <a id="ref-equal"></a>Matched excursions with two monotone arms in one limiting direction
- <a id="ref-seams"></a>Bracketing when the long test has nonfree joins
- <a id="ref-slit"></a>Tests on open sectors adjacent to a ray
- <a id="ref-angular-bands"></a>Two charts from matched excursions
- <a id="ref-uniform-sectors"></a>Uniform angular sectors and selection of long contacts
- <a id="ref-touching-angles"></a>When the two angular ranges just touch
