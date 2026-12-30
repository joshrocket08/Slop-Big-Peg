# Weak Rhombic Big Peg for finitely many interleaved polar petals

[Weak rhombic Big Peg](../README.md) · Geometric families · Research draft

Let a Jordan domain contain the open disk of radius $\rho$
centered at the origin. Normalize $\rho=1$. Its positive
boundary has $N$ pairs of continuous polar walls, traversing
$$
 F_i(t)=te^{if_i(t)}\quad\text{outwards},\qquad
 G_i(t)=te^{ig_i(t)}\quad\text{inwards},
 \qquad 1\le t\le T_i,\quad T_i>1 .
$$
Each $f_i(T_i)=g_i(T_i)$ and $0<g_i-f_i<2\pi$ below the tip.
Use the cyclic lift order
$$
 f_1<g_1<f_2<g_2<\cdots<f_N<g_N<f_1+2\pi
$$
on common open levels, deleting the terminated pairs as
needed. The remaining boundary pieces are the unit-circle
arcs from $G_i(1)$ to $F_{i+1}(1)$ across the gaps.
Write $M$ for the supremum of areas of rhombi inscribed in
the boundary with no order condition.

**Theorem.** For every positive integer $N$ there is a $c_N>0$
such that $M\ge c_N\rho^2$ before normalization. No bound is assumed on
the lengths, the winding, the terminal radii or their ratios.
For a constant independent of $N$, including infinitely many
excursions and weak monotonicity, see the follow-up proof of
[the uniform theorem](petals.md). It uses several
local arguments from the present proof.

This is a research proof draft. It uses the following notes.

* [TP, two petals](two-petals.md), in particular the
  preliminaries, B.I, D, E §1 and F §§3–4.
* [L, limits](../compact/limits.md), Parts 1 and 6.
* [CS, connected circular sections](circular-sections.md),
  Parts I–II, and the
  [diagonal incidence theorem](../../rhombic-big-peg.md#s-s-01).
* [C, compact limits](../compact/compact.md), especially §§7
  and 9h, with [FG, finite graphs](../compact/networks.md)
  Part III and [B, branching](../compact/branching.md)
  Parts I and V. Bare section numbers of FG refer to Part III.

## Plan

Suppose $M\to0$ in a sequence of normalized examples.
Pass to subsequences for the tip limits in $[1,\infty]$
and for actual graph limits on compact radial ranges,
as in the TP preliminaries. A regular radius has a singleton
fiber on each wall present, and at any other radius we keep
all genuine limiting angles on each wall, including one-sided
limits. Use the perturbation and degree conventions of TP,
with parity counts modulo two and identical perturbations
on shared faces. All scans with a parameter going to zero
slowly allow the original index as late as needed at each
fixed stage.

Call a petal **pinched** if its two physical limiting fibers
meet at any finite level at least one. This means that two
genuine positions approach each other, possibly at different
radii tending to this common level. An **unpinched** petal
necessarily has tip limit infinity.

1. Part I shows that any pinched petal with infinite tip
   limit has zero angular opening at all sufficiently high
   regular radii.
2. Part II proves that the limiting graph on compact ranges
   has only finitely many simple circuits. It includes the
   open-passage argument when there is one distant artificial
   join and only one position at high regular radii.
3. If all petals are pinched, clip the escaping ones at
   a high regular radius. The genuine passages between
   successive clips have dendritic limits. Part III gives
   the signs needed to transfer the circuit degree despite
   all the distant clips.
4. If some petal is unpinched, use the local comparison
   degrees of Part IV. Two separation results are needed.
   Part V gives a global lower bound on the distance
   between high walls seen on distinct rays. Part VI
   rules out a meeting after separation on any one
   diverging scale, even for walls of general shape.
5. Part VII reduces a sequence with an unpinched petal to
   one picture with only two opposite directions. It uses
   translations of two bisectors across all other petals.
   When both perpendicular rays appear, two perpendicular
   sweeps compare the signs of four-ray placements.
6. Part VIII handles the two opposite directions. A count
   holding a middle contact fixed gives an order threshold.
   A second normalization distinguishes the transverse
   positions, forcing exactly two parallel lines on one
   side. Interchange of the diagonals on these lines
   contradicts the threshold.

Section and equation numbers are local to a part.

### A terminal-shell observation

We record a detail used in Parts I and V and in applying
TP B.I §1. Suppose two retained walls have a common
limiting upper join in real lifts, at a positive
radius in the tested units and angle zero, with $F$
below $G$. Their two joins are at physical distance
$h$ from one another and the retained cross-distances
are at least $h$, with $M=o(h^2)$ and $h$ tending
to zero in the tested units. The terminal angular
interval of $G$ lies in the nonnegative half-line,
and that of $F$ in the nonpositive half-line.

Indeed if a negative $G$ angle were reached on the
terminal shell below the $F$ join, the simultaneous
$F$ angle is at most that angle. This gives two
disjoint retained traversals approaching a common
nontrivial circular arc, by trimming between two
interior angles. L Part 1, Consequences gives a
rhombus with two adjacent vertices on each, hence
area at least $h^2/2$ in physical units. If the
$G$ join is higher than the $F$ join, then between
their radii $G$ stays above the angle of the $F$
join, by order at the smaller radius and separation
by $h$ from the $F$ join since a first equality would
give distance at most their radial difference, which
is strictly less than $h$ for an interior equality.
An equality at the upper endpoint would have the
same limiting angle zero. This proves the assertion,
including the analogous one for $F$ by reflection.
For the argument below the lower cuts have radii
bounded away from the limiting upper radius. In
particular a terminal $G$ crossing from zero to a
positive angle can be followed to its first small
positive target without leaving the small angular
window, up to vanishing errors.

## I. The high end of a pinched petal

Let $F,G$ be the two true walls of one petal with
tip radius tending to infinity. Suppose their physical
fibers meet at a finite $t_0\ge1$. We claim that the
real lifts agree at all sufficiently high regular levels.

### 1. An odd count on the lower wall

Consider an open component $(a,b)$ above $t_0$ of the levels where
the two physical fibers are disjoint, with $a\ge t_0$ finite. First
suppose $b$ finite with a real meeting at $b$. Thus $a$ is a
physical meeting and $b$ has a meeting at equal real lifts.

Choose a fixed small protected band in $(a,b)$ and use the two
distance scans of CS I §1 with $h\downarrow0$ slowly. A close
pair is available at each end by the meeting conditions. The cuts
tend to the stated levels by compact separation in the open
interval. The upper joins are close in real lifts. Otherwise a
single shell gives meetings of both lift types, excluded by the
angular test of CS I §1. The intervening capped loop is Jordan
and winds positively about a point between the arms in the
protected band, by the equal-level order, since the upper
replacement has the required lift increment. These are exactly
the conditions needed through CS II §6, which uses no lower
continuation. The far disk $D_R$ there fills the genuine upper
excursion $E_R$ with its straight cap. It has radii at least
$b_j-2h$, where $a_j=t(Y_L)\to a,\ b_j=t(Y_R)\to b$ indicate
the actual cut levels, and real angles interpolated between the
two upper walls above the joins. As in CS one can first join the
short cap to the upper of the two cut levels within that shell
in the lifted coordinates, then use the true sectors. More
explicitly, one may fill the first strip by coning its boundary
in the lifted chart to one join, using on the upper level the
same polar sector as for the rest of the disk. The union of the
terminal angular intervals at the joins omits a ray and is
connected, so every limit of this strip is in that union.

After reflection and exchange of $F,G$ if needed, (7) and (8)
of CS II §6 give
$$
 \begin{gathered}
  \#\{\, P=Y_R,\quad A=X_L,\quad
               B\in D_R,\ C\in G[Y_L,Y_R]\,\}=1,\\
                    \det(Y_L,Y_R)\ge-3h b_j.                 \tag{1}
 \end{gathered}
$$
All counts use the three equations of an oriented positive
rhombus $A,B,P,C$ in that order, in particular $A+P=B+C$.
Disks and true paths are used in parameter space. Counts are
modulo two. Write $L,H$ for the two limiting cut positions,
$|L|=a, |H|=b$.

**The same odd count holds as $A$ moves all the way down the
true $F$ wall to radius one.** Indeed $|AP|$ stays bounded
below. A short $BC$ would place $B,C$ both at the upper radius
or higher in the limit, impossible by
$|A+P|\le a+b+o(1)$. Thus neither a genuine $B$ nor a zero
diagonal can occur. A $B$ on the cap or $C=Y_R$ gives a
short side. The possible exit $C=Y_L$ is precisely the
corner of CS II §7, whose proof requires only
$|A|\le a_j+h$ and (1). In physical units the resulting
$(b_j-a_j)^3\le16h b_j^2$ is impossible.

All algebraic tests here and below can use the original
continuous equations with the degree conventions of TP. At a
fixed index the polygons and perturbations of CS can be chosen
with arbitrarily small errors, with genuine contact faces
regularized consistently. Restrictions of nonzero degree away
from excluded boundary faces persist under these choices.

### 2. Diverging upper contacts

Suppose the claim fails. Opposite-lift contacts at
arbitrarily high levels are excluded by TP B.I §2 at
divergent scales. A component with finite lower end
and unbounded upper end is excluded by TP B.I §3,
with the actual tip available for the outward scan.
For the latter, take a fixed protected band sufficiently
far above $t_0$ and the inward contact there at $t_0$.
The outgoing scan with $h\to0$ slowly has real upper
joins and escapes to infinity. Thus we must have
components as in §1 with $b\to\infty$.

For these components use (1) at $A=F(1)$, with all lengths
divided by $b$ and $H=1$ in complex notation. Take actual
indices so late that all the bounds above hold and pass to
scaled limits on compact subannuli. Since $A\to0,\ P\to1$,
$|B|\ge1-o(1)$ and $|C|\le1+o(1)$, equality
$|B-A|=|C-A|$ gives at the limit
$$
                 C=e^{i\pi/3},\qquad B=e^{-i\pi/3}.
$$
Thus moving $P$ on the true $G$ wall down from $Y_R$ toward
one such $C$ reaches every sufficiently small positive angle
$\theta$ at radius tending to one, staying in the same small
angular window until first arrival. This uses the single-wall
shell bound. Keep $C$ free on the retained $G$ and $B$ free
in the disk. The count remains odd. At every limiting root
on this motion, writing $P=e^{i\psi}$, the other positions
rotate by the same $\psi$. A genuine $B$ is impossible, the
upper cap and $Y_R$ are away from the targets, and $Y_L$
cannot tend to $e^{i\pi/3}$ by (1).

Choose a small open interval of these $\theta$ for which
$\theta+\pi/3$ misses the incoming $G$ angle at radius one in
the scaled limit, and $\theta-\pi/3$ misses all outgoing
upper wall angles there. Use closed smaller intervals for
uniform margins. Above scaled radius one all regular openings
vanish by TP B.I. Consequently all disk limits strictly above
one and sufficiently close to it have angles close to a
common outgoing value. This follows from the two one-sided
limits and interpolation in real lifts. If the true tip has
scaled limit one there are no such limits. Increase $A$
on the true $F$ to a small fixed scaled radius $\kappa>0$.
The same degree exclusions persist, by compactness as
$\kappa\downarrow0$. At every limiting root both $B,C$ now
have radius exactly one. A strictly smaller radius for $C$,
or a strictly larger one for $B$, violates the corresponding
one-sided angular margin. Hence $\det(A,P)=0$ by the rhombus
identities. Take $\kappa$ a regular level and choose $\theta$
off its $F$ direction and antipode. This proves the claim.

## II. Finite circuits on compact ranges

**Claim.** The limiting union of the boundary pieces up to
any regular level above all finite terminal levels has only finitely many simple circuits.
Every compact trace made by one contiguous genuine passage in
it is a dendrite. For this last assertion, as also in the proof
below, use C §9h. The results there about compact traces apply
to a bounded sequence of genuine simple passages on possibly
unbounded Jordan curves. If an ambient compact curve is desired,
replace each such passage by the boundary of a sufficiently
thin tube about it, taking a polygonal approximation first.
At a fixed index compactness of four contact positions permits
this replacement with at most an arbitrarily small increase
in maximal area. The passage is then a trace in the same limit.
No protected disk is used in that result.

### 1. The local lens obstruction

Consider any two distinct polar walls on a common open radial
range. A contact level means that their physical limiting
fibers intersect, allowing different radii in the approximants.
These levels form a relatively closed set. A lens interval
$(a,b)$ has contacts at both ends and none inside. In such
applications the calculation below will be used only for lenses
whose two retained walls are of small diameter, with both ends
available as interior points of the actual graphs.

Here is the precise situation that is impossible. Let disjoint
lens intervals accumulate from one side at a finite level $s$
with both limiting wall ranges extending a positive distance
past $s$ upwards. Assume either $s>1$, or that the two walls
have a genuine lower connector below each such lens, the latter
in the following sense. For each fixed lens there is a true
connecting passage between points of the two walls below $a$,
entirely at radii below $a$ by a fixed margin. The margin may
depend on the lens. The order of this entire configuration on
the original curve is irrelevant.

Indeed by the one-sided limits the positions in these lenses
approach one common point $Z$ with $|Z|=s$. This includes all
fibers at their endpoints, staying strictly on the stated side
of $s$. Fix an upper level $s+\varepsilon$ within both ranges.
When using the first alternative also fix a lower level
$s-\varepsilon>1$ in both ranges. Take one of the lenses so
close to $s$ that all the limiting positions on $[a,b]$ lie
within $\varepsilon/100$ of $Z$.

Apply the two scans of CS I §1 with $h\downarrow0$ slowly and
$M=o(h^2)$, growing in each direction from a protected fixed
subinterval inside the lens. A pair of distance $o(h)$ is
available at either end by the definition of contact, and the
scan levels tend to $a,b$ by compact separation inside.
Order the two lifts locally so that the upper meeting is real,
interchanging the walls and shifting by a turn if necessary.
This uses the short common chart near $Z$. The retained walls
and caps lie in $B(Z,\varepsilon/50)$, and the capped loop is
Jordan and has winding one about a point between the two graph
positions on a regular interior level, in positive orientation.
For example, both caps stay away from that level and in the
common short chart, and an interior subinterval of the sector
at that level is separated from the walls. These properties
give precisely the input of CS I §§2–6 and II §§1–4. Those
parts use only the genuine retained walls, the scanned pieces,
and the two caps. In particular no assumption that the strip is
on the interior side of the *original* curve is needed.

Use an upper continuation $E_R$ comprising the two genuine
wall pieces beyond the upper joins up to $s+\varepsilon$,
connected by the circular arc in the real lifts there.
This last arc is artificial. The resulting loop with the
upper cap has zero argument increment about the center,
so the disk filling $D_R$ of CS II §6 is available with
radii at least $b_h-2h$, where $b_h=|Y_R|\to b$. There is
no use of the small-area bound on an artificial position.
In CS II §§5–6, in all tests involving $B\in E_R$ the
adjacent positions $C,P$ belong to the retained wall.
Thus the common side is less than $\varepsilon/20$, and
$B$ cannot reach the artificial arc. This verifies the
genuine comparisons and gives (7) and (8) of CS II §6
after reflection if necessary.

In the lower-connector case continue exactly as in CS II §7.
The true lower continuation, including the discarded lower
wall pieces, has radii at most $a_h+h$ where $a_h=|Y_L|$.
Again $P,C$ lie on the retained wall whenever the genuine
upper comparison is needed. Otherwise move $A$ from $X_L$
down its own genuine wall to $s-\varepsilon$. At this end
there are no roots, because the same side bound forces
$|A-C|<\varepsilon/20$. All other end exclusions and the
calculation at $C=Y_L$ are identical, using only the upper
bound on $|A|$. Consequently in either case
$$
                 (b_h-a_h)^3\le16h b_h^2
$$
in physical units. This is impossible for the fixed lens.

### 2. A finite union of dendrites

On a compact range each individual wall image in the limit
is a dendrite. To see local connectedness, use the regular
levels, where the position is unique, and the one-sided
limits at any given level. At an exceptional level there is
one proper closed angular interval in the fiber. Nearby
lower or upper bands can each be taken arbitrarily small
about its respective incoming or outgoing value. Each such
full band, with that value included, is connected. This follows
also by projecting to radii on compact inner subbands, since the
fibers are connected. Small subintervals in the given fiber
together with any such bands incident to their interiors
supply connected neighborhoods. This works also at the ends,
and the singleton radial-range case is just an interval.
A circuit using a nonconstant radius would meet some regular
level at least twice, impossible. The base arcs of the unit
circle also limit to dendrites.

The intersection of any two fibers on the same circle is
empty or connected. Otherwise their union would cover that
circle. Four square angles avoiding all endpoints would then
give the contradiction in the angular test of CS I §1 using
disjoint windows, with genuine angular crossings also available
on the base arcs. Hence wherever the common contact levels
of two walls form a finite union of compact intervals or points,
the two limiting images intersect in only finitely many
components. Indeed the projection of a compact set onto an
interval with connected fibers has connected domain.

Recall two elementary facts about finite unions of dendrites.
Such a union is locally connected, by joining small connected
neighborhoods from the finitely many members through each
given point. If all pairwise intersections have finitely many
components, the union has only finitely many simple circuits.
For details, add one dendrite at a time. Its intersection
with the previous union has finitely many compact connected
components, each a subtree of the added dendrite. Between any
two distinct such subtrees there is only one joining arc with
interior off those two subtrees, by uniqueness of arcs in a
dendrite. Any excursion of a new simple circuit off the old
union must use one of these arcs with interior off the whole
old union. Indeed it cannot join two points of the same
subtree by another route. Thus only finitely many new joining
arcs need be added. In each old component take a finite
connected graph containing its simple circuits and all
specified attachment points there, using C §7a or the same
addition of simple arcs. The other hanging trees in that
component contribute no new alternatives, as a simple path
with endpoints on the graph must stay on it. This proves
the assertion by induction.


### 3. One distant join

We isolate the open-passage form of C §§7 and 9h needed
here. On compact ranges we will have a finite union of
genuine passage limits made of bounded polar wall portions
and possible base arcs, locally connected with finitely many
simple circuits. Later we will also use these preparations
to treat several artificial joins on a unicyclic union.

The properties of genuine traversals used in C §7b hold on
these compact unions. Indeed on every simple arc interval
pass to a smaller interval lying in a fixed selection of the
finitely many passage traces and avoiding all the others.
One can do this successively, since the traces are closed.
Use C Theorem 4 on each of the traces containing it, shortening
successively so freeness holds in each, or C Theorem 5 for
straight intervals. A single passage is covered by the
compact tube argument above. The open test intervals can
avoid the finitely many clipped positions, and traversals are
available on the original true passages, by first exit as
in C §7b. In particular C §7c, including the classification
of nonconstant zero components, applies. The same facts
apply to a lifted subspace as in C §§7a and 9h. To see this, restrict
first to a small interval of local injectivity.

Consider such a union for arbitrarily large regular $R$,
where one passage forming the whole union is genuine
except for a single artificial join at radius $R$ which
tends to a point as the original index goes to infinity.
Suppose there is one fixed $R_0$ such that above it, up
to $R$, there is just one limiting position on every
regular circle. We claim that for all sufficiently large
$R$ there can be no circuit in this union. Indeed any
circuit is inside $R_0$ since at a regular intermediate
radius it would otherwise have two distinct positions.
A circuit on one fixed larger circle is impossible by
the angular test.

Use C §9h (the open passage with finite circuits) on this
compact union. The initial construction there uses only
approximation by walks and the presence of a circuit, not
genuineness at the join. It gives the unicyclic lifted space
$H$ with simple circuit $Q$, possibly a finite closing seam
$V$, and the strict length test. All projected circuits
lie in the fixed central disk of radius $R_0$, so in
particular this holds for $Q$. Use the scalars and genericity
of C §7. They exclude the cutoff and the finite closing
seam on all zero components meeting cyclic placements for
sufficiently late cutoff stages. The only new check needed
for transfer is that none of those components can include
the distant join.

Here and below a class means the length class in C §7c, thus
fixing the center and directed diagonal frame and allowing
continuous changes of the two half-lengths on their straight
tracks. A class containing a placement with all points in
the central disk has every position in a fixed bounded
disk. In fact a half-length increasing beyond $4R_0$ would
give the two opposite straight continuations through one and
the same regular circle of radius between $2R_0$ and $3R_0$,
at two distinct positions. The center is in the central
disk. This is impossible by the single position there.
The same argument with a larger disk bounds any class having
a representative in that larger disk, uniformly for large $R$.

Thus a counterexample for $R\to\infty$ requires nontrivial
connected components of scalar zeros in the class quotient.
By C §7c, on any such component the anchors lie on four fixed
nontrivial tracks of a single geometry. The initial anchor
in the cyclic class is bounded by the preceding paragraph.
The final anchor must be unbounded in norm along a subsequence,
since its class contains a placement at the join. Here norm
means the maximum radius of the four contacts.

At least two anchor positions diverge, by midpoint equality,
passing to subsequences so each slot stays bounded or tends
to infinity. Every diverging slot traverses its support
through the same arbitrarily many intermediate regular
circles between the bounded starts and the final positions.
Its support therefore agrees with that of every other
diverging slot, since two different individual supports
intersect in at most four points. In a parallel geometry
this permits at most an adjacent pair. A rhombus with just
two adjacent diverging positions and the other two bounded
is impossible by equality of sides. In a geometry on the
two rectangular conics the only possible coincident
supports belong to one opposite pair on a nonlinear
hyperbola. Its positions would have bounded midpoint by
the other pair, so tend in opposite directions rather than
through the one available end.

For precision in the last assertion, both tracks run through
the same projection at a regular circle of fixed large radius.
They therefore use the same branch. If the two escaping
positions are on the same side along this branch of the
common position, the shorter terminal position is between
the common one and the other in branch order. In axes of
the perpendicular asymptotes both coordinates are monotone.
Hence in a coordinate where the nearer position is unbounded,
the farther is unbounded with the same sign, contradicting
the bounded midpoint. If the two positions leave on opposite
sides they trace disjoint terminal arcs and would meet a
larger intermediate regular circle in distinct positions.
This argument is uniform even if the assigned geometry
varies.

This proves the extra exclusion. FG §8 now applies unchanged. In particular,
the invariant clopen part of the geometric zero set containing
the cyclic zeros can be chosen disjoint also from positions
projecting to the distant join. The isolating neighborhood
and final interpolation therefore use no artificial contacts,
a contradiction.

### 4. Two walls of one petal

Two walls of the same petal cannot have two physical
contact levels strictly above one with a separated regular
level in between. Indeed suppose so, and discard their
parts below a regular level $r>1$ strictly below the two
contacts. Their intersection on every compact radial
range above $r$ has only finitely many components.
For a finite limiting tip this includes the tip.
To see it, use §1 and the fiber argument of §2. The only
possible accumulation of lens intervals not covered by
§1 is from below at a finite tip limit. There the same
proof works with the **genuine** upper excursion through
the tip, moving $A$ down as in §1.

If the tip limit is finite, take the entire upper passage
of these two walls joined at the tip. If infinite, by
Part I they agree at every sufficiently high regular
level. Take their upper passage out to $R$ with one
artificial join as in §3. In either case the union
is a dendrite by §2 and C §9h or §3, respectively.
This contradicts the two contacts. Indeed connected
compact subsets of a dendrite have connected intersection
when nonempty, since each contains the unique arc between
any two of its points.

### 5. Finitely many lens intervals

Split the compact radial range at all the distinct finite
tip limits, starting at $1$. On each open interval $(u,v)$
between splits the order of the active walls is fixed.
We show successively, in order of increasing radius, that
every pair has only finitely many complementary intervals
of its closed contact set on that range. It suffices to
consider lens intervals with both endpoints strictly inside.
Infinitely many such intervals would have a subsequence
accumulating from one side. If the accumulation is in
$[u,v)$ and is above one, this contradicts §1. We detail
the reductions for either of the remaining endpoints.

In any sequence accumulating from one side, all wall
positions on the lenses and their endpoints tend to a
common point for the offending pair. Order this pair so
that the angular sector from the first wall to the second
in positive angular order is short, using the one-sided
limits and equal-level order. At every endpoint contact
on these late lenses, **all the intervening active walls**
share the contact angle in the limit. Indeed, take equal
real lifts of the two approaching contacts in this short
chart. At the radius of the first contact the intervening
angle is at least that of the first wall, and at the radius
of the second it is at most that of the second. Continuity
gives the angle in its limiting fiber. On a regular level
inside each lens the two limiting positions are distinct.
Thus at least one consecutive pair between them is separated
there, and by finiteness one fixed consecutive pair has
infinitely many lenses accumulating in the same way. We
may use this new pair and its corresponding subintervals.

A consecutive pair from the same petal is impossible here
by §4, since each such lens has the requisite two contacts. Otherwise the pair consists of $G_i,F_j$ of
two distinct petals in this order. The genuine passage
between them through the base uses only intermediate petals
whose terminal limits are at most $u$. For accumulation at
one this supplies exactly the genuine lower connector of
§1 for each fixed lens, since $u=1$.

There remains accumulation from below at $v>u$. For each
fixed regular $t$ in $(u,v)$, the entire genuine passage
from $G_i(t)$ through that lower connector to $F_j(t)$
has a limit with only finitely many simple circuits.
Indeed the earlier intervals have already been treated,
and inside $(u,t]$ the preceding arguments exclude
accumulation at or below $t$. Individual endpoint circles
cost at most one common level each. Apply §2 to all the
pieces of this passage, including the unit arcs. It is
a dendrite by C §9h. But we can take $t$ strictly above
one of the alleged lens intervals. Then the two partial
walls in this dendrite have disconnected intersection because
they meet at both ends of the lens and are disjoint at
its intermediate radii. This is impossible for connected
compact subsets of a dendrite, which contain the unique
arc between any two of their points. The induction follows.

Applying §2 and C §9h again proves the claim. In particular
this part applies even when some petals remain unpinched.

## III. All petals pinched

### 1. Clipping at a high regular level

Assume all petals are pinched. We allow any fixed finite
$N$. If all tip limits are
finite, Part II and C Theorem 3 give the contradiction
directly. Otherwise let $m$ be the number of infinite
tip limits. On each such petal the two wall angles
agree in real lifts at sufficiently high regular levels,
by Part I.

Choose regular clipping levels $R$ arbitrarily high. Replace
each of the $m$ outer excursions at $R$ by its circular
crosscut. This gives winding one about the center, and
the replacements tend to single positions for each fixed
$R$. Let $K_R$ be the limiting image. Between the $m$ cuts
the $m$ genuine passages, called corridors here, limit to
dendrites by finite circuits. We use the same clipping levels
on all walls. The compact sets and individual corridor images
are nested by inclusion as $R$ increases. They can all be
fixed simultaneously from the wall limits.

For any two adjacent surviving petals, the limiting physical
contact levels of the adjacent walls $G_i,F_j$ above the
last bounded tip form an interval, possibly empty. Indeed
at any still higher regular cut the two terminal wall
portions are subcontinua of their common corridor dendrite.
Thus two contacts with a separated regular level in between
are impossible. It follows that at sufficiently high regular
levels each adjacent pair is either always coincident or
always distinct, and in the latter case has no further
contact even on exceptional levels. In the former case the
relative lifts at regular levels can be taken to stay on the
same turn since switching from zero separation to a full turn
would require both limiting contact types in one shell by
the one-sided limits and connected radial range, excluded
by CS I §1. More explicitly the regular levels are dense
and the two types cannot accumulate at the same level, so
their closures give a disjoint closed partition of the tail
interval.

Consequently the positions at sufficiently high regular
levels are grouped into fixed coincident classes. Each
class of a common position is a cyclically consecutive block
unless all are equal, by equal-level order. Distinct classes
have disjoint fibers at all sufficiently high levels. To
verify the last assertion, a limiting physical contact gives
one of the two arcs of intervening walls by equality of
appropriate endpoint lifts. Every intervening wall shares that
contact by the continuity argument of Part II §5.
Since different blocks are involved, at least one intervening
adjacent pair is permanently distinct, which is impossible.

Beyond one fixed regular $R_0$ the union of walls in any
one class consequently forms one tree out to each larger
regular $R$, attached at its single position on $R_0$.
Indeed the fibers are connected proper angular intervals,
using the common one-sided values, and at each regular level
there is just one point. The single-wall dendrite proof of
Part II §2 applies. Thus the simple circuits of
$K_R$ are all in the fixed $K_{R_0}$. The same conclusion
holds for any consecutive collection of corridors. The
union has at most $m$ positions at each regular level above
$R_0$.

### 2. A passage using just one distant join

The union of **two consecutive corridors** cannot contain a
simple circuit. Otherwise fix such a pair. At larger and
larger regular $R$ take their union across their one shared
cut. In doing so keep the ends at the other cuts at $R_0$
by retaining the old two corridors and adding only
the outward and returning true walls of the one petal between
them to the new $R$. This is a single passage with one
artificial join at radius $R$, tending at fixed $R$ to a
single point. The limiting union has the old circuit, and
its part above $R_0$ now has just **one** position on every
regular circle. The assertion also covers two corridors which
are the only two.

Apply Part II §3 to this modified union. Its compact
parts have the required properties by Part II and
the argument in §1. Thus there cannot be a circuit.

For one corridor the limiting image is already a dendrite,
impossible by the winding-one approximating walks. For two,
the preceding assertion and the same winding argument suffice.

### 3. A single circuit from the order of many corridors

For $m\ge3$ write the limiting images of the corridors as
$D_1,\ldots,D_m$ in cyclic order, so that $D_i$ includes
the inward wall $G_i$ and the next outward wall $F_{i+1}$
of the surviving petals, numbered just among themselves.
There can also be intervening bounded petals. Each adjacent
intersection is connected, since each adjacent union is
a dendrite. The intersection of any consecutive chain of
corridors is therefore empty or connected. Indeed, on adding the
last member, intersect the previous intersection with the
last adjacent intersection inside the penultimate dendrite.

At every position the indices of the corridors containing
it form a cyclic interval, allowing the entire cycle.
Here is the check, including at exceptional levels. At any
level where a true corridor has positions their angles
are between $g_i$ and $f_{i+1}$, in these cyclic lifts.
For positions on two different corridors approaching the
same physical point compare their lifts at their own
approaching radii, using an interval of indices in cyclic
order. Their difference tends on subsequences to zero or
$2\pi$. Indeed compare with the $G$ wall of the later
corridor and the $G$ wall of the first corridor one turn
higher. Each such intervening bound changes by at most
$3\pi/2+o(1)$ between the two levels in the shrinking
shell. This excludes all other multiples. In the zero
case every intervening corridor contains the common point
in the limit because the lift of its $G$ wall is at least the
first angle at the first radius and at most the second
angle at the second. Apply continuity. The full-turn case
gives the same conclusion for the complementary chain.
All these surviving walls are available at both levels.

On adding $D_i$ to $D_1\cup\cdots\cup D_{i-1}$, their
intersection is therefore exactly
$$
 (D_i\cap D_{i-1})\ \cup\ (D_i\cap D_{i+1}\cap\cdots
                                 \cap D_m\cap D_1).
$$
Indeed a position shared with an earlier corridor either
occurs also on the preceding corridor or belongs to the
entire complementary chain displayed. Both terms are
connected if nonempty. Thus at most one new joining arc
through $D_i$ is needed in Part II §2. If ever these two
terms are nonempty and disjoint, choose a point in the
second one. It now belongs to both terms at every
subsequent addition, so no subsequent addition produces
a new joining arc. It follows that the whole union has at
most one simple circuit. Winding forces one, and we are
in the unicyclic case with **no finite seam**. Approximating
the clipped curves by walks in $K_R$ as in C §7a, their
winding one implies that they are homotopic to the positive
traversal of the unique circuit $Q$, since hanging trees
retract and a simple circuit has index $0$ or $\pm1$.

### 4. Opposite straight continuations

Take $H=K_R$, without lifting, in C §7. Only the upper
joins require an extra exclusion. We first record details
on classes and choices of $R$.

There are only countably many straight lines and branches
of nonlinear rectangular hyperbolas carrying nontrivial
tracks in any finite part of the union as $R$ increases.
Use C §7b on a countable exhaustion. A geometry here and
below uses individual assigned supports as in C §7c.
Its anchor is the unique representative on those supports.
A standard shift changes one length of a zero-level conic
pair when its two positions at the anchor are the conic
origin and a point of one assigned line. The motion follows
that line. The two assigned lines of the pair are distinct.

Choose the arbitrarily high regular clipping radius $R$
off the countable exceptional set of radii of any slot at
an anchor admitting a nonstandard length motion, for any
geometry in this countable list on the exhaustion. This
is possible by B V §§3–4. Indeed a motion line carrying
an interval is one of countably many. Unless it contains
an assigned line of the moving pair, it fixes both positions
up to finite choices by intersection, and then fixes the
other two positions up to finite choices as well. If it
contains an assigned line, the motion requires the other
position at the intersection of the two assigned supports,
which is exactly a standard shift. This is only a generic
choice for anchors. No such assumption is made about
arbitrary cyclic representatives.

**The signs of lines.** Use the finite list of straight
lines carrying a track from a position on $Q$ out past
$3R_0$. This list is finite already on one fixed compact
clipping above $3R_0$, by C §7b. Of their directions keep
just those for which the limiting union of all clippings
contains two straight rays going to infinity in opposite
senses, allowing different starting points on the line.

There is an assignment of signs $\sigma$ to these unoriented
directions giving opposite signs to any two separated by
$\pi/4$ or $\pi/2$ modulo reflection. Indeed if there are
three distinct directions, each cyclic triple in the half
circle of directions must be evenly spaced. Otherwise take
three representatives on rays in an open semicircle with
unequal successive gaps. The three-ray test of Chapter X
§1 of the main note, dilated by a sufficiently large
fixed factor, gives a forbidden transverse rhombus.
Translations of the rays are harmless because in the dilated
coordinates they approximate the model rays on compact
inner subintervals, and the proof uses only crossings of
small intervals there. For detail, first choose the scale
arbitrarily large and fixed, and use exactly those long
straight intervals in some fixed larger clipping.
Each required contact coordinate on its line varies in
an interval under variation of dilation in the limiting
model. On the three translated lines the translated
solution persists with each contact coordinate varying by
the implicit function theorem, since after rescaling the
equations the three line offsets are arbitrarily small.
All four positions can thus be chosen inside the dense
open sets of genuine traversals from Part II §3. This
contradicts collapse. Cyclically permuting the three
directions now shows that all three angular gaps in their
half-circle sum $\pi$ are equal. Consequently whenever
any pair making $\pi/4$ or $\pi/2$ exists there is no third
direction, proving the assignment assertion.

Consider a class with a cyclic representative on $Q$ and
a representative with some slot at radius $R$. All cyclic
positions and the center are in the fixed disk of radius
$R_0$. If $A$ or $P$ is at radius $R$, both positions on
that pair can move out along their diagonal from the
bounded cyclic positions to opposite positions of radii at
least $R-2R_0$. The same applies to $B,C$. For sufficiently
large $R$, all such motion lines have directions on our
list. This follows by finiteness of the lines, since any
one used for arbitrarily large $R$ has the required rays.
Give such a class the sign $\sigma$ of that line for the
first pair and the negative of $\sigma$ for the second.
If both pairs can reach the far circle the prescriptions
agree by perpendicularity.

This sign prescription is continuous and equivariant on
the indicated classes at each fixed positive cutoff.
Indeed there are finitely many possible lines and the
conditions for each are closed by compactness of the
representative and class relations. Moreover these classes
avoid all classes of sufficiently small cyclic placements by
the uniform shrinking in C §7d. Here it suffices to fix
$R$ before choosing the small-size threshold.

**Compatibility within a geometry.** For any fixed $g$
consider the classes $S_g$ in its anchor image $Y_g$ that
can reach an upper join by an anchor or a standard shift
from one. We may include all positions of radius $R$.
These sets are compact at a positive cutoff. Indeed the
anchor map is continuous, and allowing also the unshifted
case makes the standard-shift condition closed.

In every connected component of $S_g$ all classes containing
cyclic representatives must have the same prescribed sign. To see this, a representative
at the distant join can be used in the following way.
If that representative is the anchor, reaching a compact
cyclic representative from it is by standard shifts only,
by the choice of $R$. If a nontrivial standard shift itself
gives the representative at the join, the slot at $R$ either
was already there on the anchor or belongs to the shifted
pair, which is moving on its assigned axis. Thus whenever
a cyclic sign is prescribed the long motion on the pair
giving that sign is on a zero-level axis. This includes the
whole interval from the bounded cyclic positions to opposite
positions of radii at least $R-2R_0$ on that line, by the
product description of the class.

For two nonlinear supports or parallel lines there is no
such shift. For one nonlinear support it is always the
same pair which can shift. There can be two possible
axes for this pair, so we make one further distinction.

On mixed geometries split the anchor set by whether
$|a|>|b|$ or $|a|<|b|$ in the notation (6) of FG §5.
Here the two axial slots on the anchor are $(2a,0)$ and
$(0,2b)$ in the conic frame. Equality cannot occur for a
positive anchor because the other level is nonzero.
The two pieces are disjoint compact sets at any given
positive cutoff, and a component using this geometry stays
in one piece. On the first piece a standard shift must
be on the horizontal axis, and on the second on the
vertical axis. Thus the sign is fixed on each piece,
which may be treated as its own geometry for the signs.

In a fan a nontrivial standard shift may use an axis of
either pair. In the conic frame the axial contact formula
again holds and the other pair sits on the lines at
angles $\pm\pi/4$ to these axes. A standard shift needs
one contact at the common origin. We group classes in
$S_g$ by the pair which can shift and by the particular
axis used, giving the sign determined by that axis on
classes meeting cyclic representatives. Two different
pairs give compatible signs when their axes differ by
$\pi/4$, by the choice of $\sigma$.

The only possible disagreement is therefore on two
perpendicular shift axes of the same pair. We show that
for large $R$ two such cyclic classes cannot belong to
one component of $S_g$. Otherwise pass to $R\to\infty$
and take the two long motion lines fixed by the original
finite list. Their intersection fixes the fan origin.
The anchors of the two cyclic classes have bounded norm since
their centers are in the central disk and their half-lengths
equal the distance of the center from the fan origin, as
the anchor square has that origin on its circumcircle.

Any component of $S_g$ joining these classes contains an
anchor with a slot at radius $R$. Otherwise every class
there requires an axis shift to reach $R$. At fixed positive
cutoff the subsets for the different shift axes are closed
and disjoint, since the anchor needs a slot at the origin
and only one such slot is possible. Thus the anchor set
of the component is connected and ranges from bounded
positions to a square with half-length tending to infinity.
On the other pair, at least one anchor position goes to
infinity. Its connected projection supplies an interval
on a diagonal line of the fan, reaching from bounded
positions to infinity along the sequence. There are only
two possible lines, both fixed by the original fan axes.
Hence in the union of the clippings we have a ray in one
of their directions. This is impossible together with
the two pairs of opposite straight rays on the shift axes. To see this,
after rotation take the extra direction to be $\pi/4$
and use $\pi/4,\pi/2,\pi$ in the unequal-gap test above.
This proves the required component compatibility even
for a fan.

### 5. Scalar and transfer

We spell out how §4 replaces the finite seam part of
C §§7d–e, to avoid any tacit nonintersection assumption
about different geometries. Use B V §§3–5 with the
following changes. At a fixed large $R$ use cutoffs
$\delta_j\downarrow0$ and the finite lists of geometries
there as usual. Write $\mathcal C$ for classes meeting
the cyclic representatives of $Q$ and $\Sigma$ for
classes with some position at radius $R$. For $U_\pm$
use the compact signed classes of §4 together with the
usual small cyclic prescriptions of FG §4. These are
consistent, and cover $\mathcal C\cap\Sigma$. Cyclic
zeros have both lengths bounded below uniformly in the
cutoff, exactly as there.

For a mixed geometry use the two compact pieces of §4,
which are disjoint even in the quotient by anchor uniqueness.
Use $D_g$ for the cutoff sets of B V §3, empty for
geometries not yet listed. They are disjoint from
$\mathcal C$ for sufficiently small cutoff at each stage,
by (6) there. Only nonvanishing on the relevant component
is needed for the FG cutoff proof. Now on each
$$
                     K_g=S_g\cup D_g
$$
no component meets both $U_+$ and $U_-$. Indeed
for a fan $D_g$ is empty, and in every other geometry
piece all classes in $S_g$ with cyclic representatives
have the same sign. Use §4. A geometry cannot
be stabilized by an odd cyclic shift. All classes
in $K_g$ meeting $\mathcal C$ are already included
in $U_\pm$.

For clarity, the finite-list and overlap argument of B V
§4 applies verbatim. Enlarge $U_\pm$ slightly to disjoint
compact neighborhoods interchanged by shift. Require that
no component of any $K_g$ touch both enlarged sets. The
finiteness of geometries carrying connected sets of diameter
above a fixed positive threshold and clopen separation
give this choice. Outside the interiors of the enlarged
sets the compact $\mathcal C$ and $\Sigma$ are disjoint.
Thus only finitely many geometries need attention for a
connected subset in one $Y_g$ meeting both and missing
those interiors. Add the finite cutoff list. Choose clopen
signs on each $K_g$ consistent with the enlarged sets.
Intersections of distinct $Y_g$ are countable as there.
The compact conflict set misses $\mathcal C$ and the
enlarged sets. Isolate it by small disjoint open sets
whose boundaries miss all pairwise intersections on this
finite list. Keep the prescriptions outside, and on each
boundary in a given $Y_g$ prescribe the one sign of $K_g$
in that small closure, or an arbitrary sign if none occurs.
This gives disjoint equivariant compact prescriptions.
No connected zero set inside a listed $Y_g$ meeting
$\mathcal C$ can reach $K_g$, since it would first have
to cross a prescribed boundary to reach any omitted part.

Take the scalar of C §7c with these prescriptions. A single
zero class meeting $\mathcal C$ cannot meet $\Sigma$. A
nontrivial zero component in the quotient meeting both
would belong to one of the listed $Y_g$, with every
motion a standard shift from its anchor, so would meet
$S_g$. This too is impossible. No component meeting
$\mathcal C$ reaches the cutoff at all sufficiently
late stages, by C §7e. Indeed its proof uses only the
length test, the cyclic lower bound and the exclusion
of $D_g$ from such a component in $Y_g$ for each fixed
listed geometry. Those inputs have just been retained.

Finally isolate the cyclic zero part and use FG §8,
avoiding all positions at radius $R$ as in Part II §3. The
interpolation to the clipped curves cannot use any
artificial contacts. This gives true rhombi of area
bounded below, the required contradiction.

## IV. Comparisons along a ray

Assume for the rest of the proof that some petal is unpinched.

### 1. Sections near a ray

Take the outward first-distance cuts of the unpinched petals as in TP E §1, with
$h\to0$ slowly and $M=o(h^3)$. In this section all radii called
large are **slowly divergent**. We can require distance to the tips
and all these cuts, divided by the largest tested radius, to diverge.
We can also require disjoint physical fibers on every compact
interval to give any needed comparison of their actual minimum
distance with a prescribed quantity tending to zero, by taking the
original indices late enough at each fixed stage.

On such scales each unpinched petal converges on compact subannuli including
all excursions to a single straight ray by TP B.I and D, and has
the local degrees $d_-=0,\ d_+=1$ of TP E §1 on its own ordered
pair. We use those results on the separate unpinched petals. Pass to
subsequences and rotate as necessary. A block is a collection of
walls on one and the same ray, ordered in the same chart in a
fixed band about the ray. The band in question can have any fixed
finite range of strictly positive radii. We use these conclusions
also if the scale is multiplied by any fixed positive number.

In horizontal coordinates for the block use a left slot $A$ and
right slot $P$ on specified walls near $x=a,p$, and middle slots
$B,C$ on specified walls $b<c$ near $x=(a+p)/2$. Here $0<a<p$
are fixed. Suppose $b,c$ separated in physical units compared
with $\sqrt{M}$ on these fixed multiples. Write
$$
 m=(A+P)/2,\quad n=(P-A)/|P-A|.
$$
Use the mod-two degree
$$
 E_{bc}(A,P)=
 \#\{(B-m)\cdot n=(C-m)\cdot n=0,\quad
                  (A+P-B-C)\cdot Jn>0\}.                       \tag{1}
$$
Here $J$ is positive quarter-turn. Lowercase indices for $A,P$
will also denote the choices by their order in the block. Take
each of their levels fixed as indicated, using ordinary radial
parameters on the walls. Any fixed small bands with slack around
the limiting middle levels give the same answer. The unrestricted
count is one, all roots stay interior by the flat limit, and
a sign tie gives a forbidden genuine area. Thus (1) is constant
on each input wall and on changing $a,p$ over compact ranges with
the indicated strict inequalities. This includes independent
motions in the two inputs. We record further details of the tests.

* The values $E_{bc}(b,c), E_{bc}(c,b)$ are complementary.
  This is TP D §§1–3 and F §3. Only a common limiting straight
  ray, order and separation of the indicated pair are used.
  In the case of a single petal, in our left-to-right convention
  they are $0,1$ respectively by TP E §1. Say the pair is
  **narrowing** for $0,1$, **widening** for $1,0$. These names
  refer only to the tests.
* Each left or right input separately increases (weakly) the
  value on moving up the ordered list of walls. For a moving
  left input this is exactly the centered-circle comparison
  TP F §4. At each fixed right input take the same two middle
  points by last or first visits to the same distance from it.
  The value is the indicator that their sum minus the right
  input is below the left wall. For the right input reverse
  the horizontal axis, using the same ordinate. The centered
  comparison works unchanged since it uses horizontal midpoint,
  distance from the fixed input and strict transverse sign.
  More explicitly one may take common distances near $(p-a)/2$
  from the left input, retaining first outward visits to a
  slightly larger distance in place of last visits to a
  slightly smaller one. On approaching this distance from
  below both contacts tend to their single terminal points.
  The side indicator again gives (1), with above and below
  tested in the original ordinate. No monotonicity of either
  actual middle wall in a tilted projection is being assumed.
* Raising either middle wall weakly **decreases** the test,
  provided both tested pairs are separated. To check this for
  changing $C$ keep $B$ on its given wall. At the first equation
  of (1), sum in $C$ using the second equation and the sign.
  The result is the indicator that
  $Z=A+P-B$ is above the $C$ wall. This follows by following
  the nearly vertical bisector upward to $Z$. We can thus
  count $|A-B|=|P-B|$ with this side test.

  Prescribe $B$ at its middle level and impose
  $|A-B|=|P-B|=(p-a)/2$ in $A,P$ with the same side test.
  The count is unchanged. Indeed adjoin the targets $|A|=a$,
  $|P|=p$ to the first equation, change the second of those
  targets to $|B|=(a+p)/2$, and then the first to
  $|A-B|=(p-a)/2$ with the direction reversed. Linear
  interpolation works since at the distance equality in the
  horizontal model $2B_x=A_x+P_x$. All three targets have an
  isolated common solution in the model throughout, with a
  fixed slack box.

  With $B$ fixed, trim each of the end paths at a first
  visit outward from $B$ to a slightly larger common distance
  from $B$ within this slack. All visits to the prescribed
  distance are retained by the approximation. Continue the
  common distance to the new one from below. The selected
  degree cannot change, and both positions approach their
  single trimmed endpoints. Thus the answer is the ordinary
  side indicator of the **same** $Z$ against either choice of
  the $C$ wall. The claim follows by radial order. This
  argument is symmetric in the two middle contacts.
* The count (1) is unchanged on restricting to $B$ below $C$
  on the bisector. To check this use the same centered-circle
  proof with the extra condition of that vertical order, which
  cannot change in the interpolations since the middle walls
  are disjoint and the first equation obtained by subtracting
  bisectors has a strictly positive horizontal coefficient.
  Put the fixed input on the left and take first outward
  visits on the middle walls to a slightly larger distance
  than $(p-a)/2$. These first visits on the right side of the
  same circle are strictly ordered in height. Indeed start the
  two disjoint paths on a common slightly lower radial level
  strictly inside the circle. In the strip between that inner
  end and the right arc of the circle, the orders at the two
  ends agree by planar separation. For clarity take the
  portion within a fixed small height range, bounded on the
  left by the starting radial arc and on the right by that
  circle arc. The paths avoid the two other sides by the ray
  approximation. Initial and terminal arcs are strictly ordered
  left to right with room between. The first-exit paths give
  the assertion even with tangencies. Thus near the first
  common distance approached from below the negative-order
  count is zero, giving the claim.
* At a high horizontal comparison keep the right input fixed
  and move the left input through a bounded genuine connector
  to another wall. This is allowed whenever the middle tests
  keep the indicated margins. In particular the move can be
  down to the unit circle and out to any fixed multiple of
  the scale on a neighboring wall in the same block, with
  right radius greater by a fixed margin. This is the
  bisector version of TP E §2. At an arbitrarily small
  multiple one can use any direction, since the bisectors
  and the middle roots still stay within the allowed chart.
  A left input strictly above the axis there in limiting
  units forces value one, and one strictly below it forces
  zero.

When the left input lies on the opposite (negative) ray
with the midpoint still on the positive ray, the same
monotonicity of the right input and the same positive
order restriction apply. The centered-circle test keeps
the left input fixed and uses local charts only for
the three positive positions. The comparison with the
midpoint on the negative ray follows by reflection and
interchange of the inputs.

### 2. Approaching inputs

We recall one continuity feature of (1). At a sufficiently
large **fixed** scale, let two positions of one of the
inputs approach each other. Suppose the two middle walls
are separated on their compact testing bands in the
original units. If the other input uses two wall choices
also separated on their compact bands, the value cannot
change at both choices simultaneously. Here the original
indices are taken late for the fixed scale.

For the right input approaching this is TP F §4. In that case
the two translated endpoints of the centered-circle
test approach each other for suitable common distances.
They cannot lie on opposite sides of both of the two
separated comparison walls. We use precisely the same
proof if it is the left input approaching. Take that
input as center and the middle walls on its right,
using local radial charts on their band and on both
comparison walls farther right. The approaching left
points can also be at bounded physical radius near the
core, in any direction. For completeness, choose on
each middle wall last outgoing visits to a slightly
smaller distance, or first outgoing visits to a slightly
larger one. The levels of those visits converge to
common radii for generic choices of the distance, by
the monotone squeeze of TP F §4. If their two limiting
positions at one of those radii differ, they are
symmetric about the ray of the limiting center or
its opposite. Use last visits if the ray is the one
in the middle chart because the intervening position on it
would have strictly smaller distance, impossible
after the earlier last visit. In the opposite case
use first visits, since the intervening position has
strictly larger distance, impossible before the later
first visit. The choice can be made in advance according
to the half-plane of the limiting center, since the
middle chart occupies a small angle and its two
distinct positions cannot be opposite. The center
is nonzero at fixed scale. Thus the same translated
endpoint comparison applies. As usual one may choose
the tested scales to grow slowly enough to retain all
needed consequences of this fixed-scale argument.

We will use these facts for genuine passages between
surviving petals, that is, those with tip limits infinity.
All bounded petals intervening in a passage can be included
since the actual passage is genuine. For a marker petal $D$
that is unpinched and points right, write $E_D=E_{F_D,G_D}$.
Use the two values of $E_D$ for the two right inputs on
$F_D,G_D$, in that order. The **state** of a left input
is this ordered pair of values. Right-input monotonicity
gives $00,01,11$ as the only possibilities. Each state
persists on genuine paths at sufficiently small radii
relative to the right input, by the bisector margins.
In particular an entire passage between the high walls
of consecutive surviving petals through the core, up to
any fixed compact multiples, has a state. Use the right
input at a sufficiently large multiple, and independence
under changing this multiple. Such passages are called
**connectors**.

If two connectors have states $00$ and $11$, their limits
are disjoint on compact ranges of the original physical
radii. Indeed an approaching pair could be used as the
two left inputs in the comparison above, taking arbitrarily
large fixed testing scales, since the right choices and
the middle walls of the marker are separated on the
respective compact bands. At each fixed scale this applies
to all sufficiently late indices. Consequently, by the slow
choice of indices, such connectors can also be required to
have minimum separation much larger than $\sqrt M$ on
the tested multiples of the scale. These assertions include
the end portions running along the designated high walls.

## V. Global separation above a pair of distinct rays

### Statement and a forced shell

Take the two walls $G_U,F_V$ of distinct petals of an
interleaved polar-petal sequence. Any number of petals may
intervene, even varying with the index. Assume every rhombus
on the genuine boundary has area at most $M\to0$. Let $T\to\infty$ and suppose at all
compact multiples of $T$, in length units $T$, the walls converge
to two **distinct** rays. This includes all excursions. Both
terminal radii are assumed much larger than $T$.

**Then all pairs of positions above radius $T$ have distance at
least $cT$ for some fixed $c>0$.** In particular, a first close
pair arbitrarily far beyond the scales used to see the rays
is impossible. No single genuine low connection between the two walls is
assumed. We allow all intervening petals to reach arbitrarily
far across the scaled band.

Assume failure along a subsequence. Use the two distance scans
of CS I §1 with middle radius $T$, middle protection for
$[T/2,3T/2]$, and $h=cT$ for a sufficiently small fixed $c$.
For the upper cut use only the available ranges of the two
walls, possibly unequal. A close upper pair is supposed available
and a lower one exists at radius one. The lower join radii are
asymptotic to $h/|e_1-e_2|$ for the two limiting unit rays
$e_1,e_2$. Indeed over $s,t\ge u>0$ on the two rays the minimum
is attained uniquely at $s=t=u$, by
$$
               |s e_1-t e_2|^2=(s-t)^2+st|e_1-e_2|^2 .
$$
We use this at fixed positive multiples of $T$. The upper
radii are asymptotic to each other and much larger than $T$.
Retained cross-distances are at least $h$, with equality just
at the two cut pairs by the extremal sum choices of CS.

Choose the names $F,G$ and lifts so $F$ is below $G$ in real
angles by less than a turn and the upper joins approach in
these lifts. This is possible by the shell bound and exchange at
a wrapped approach. The capped loop is Jordan and winds
positively about a point between the two arms at radius $T$.
Indeed a circular test arc there intersects just the two ordered
arms, with the exterior on the side missing the short upper
cap after following the complementary angular sectors. Equivalently
the caps stay on the respective sides of the level, and the
upper cap has change of argument given by the real join
difference. Orient $F$ outwards.

The diagonal-incidence count of CS I §2 uses just these conditions.
One may make the same generic polygonal approximations on the
individual radial graphs. At each fixed index, before scanning,
one can require all errors arbitrarily small, preserving the
area hypothesis by compactness and the strict comparisons on
the stated scales. By reflection and exchange if necessary
$$
                 n_{LF}+g_L=1 \pmod2.
$$
Here $g_L=0$ even directly. With the relabelling of CS I §3
the mixed diagonal has length at least $h$, the other diagonal
is $o(h)$, and the side is at least $h$. Thus (3) there would
give
$$
         |X_L|^2-|Y_L|^2\ge 2h^2-o(h^2),
$$
impossible by the lower join asymptotics.

Divide lengths by the upper radius $b=|Y_R|$ and rotate so both
upper joins tend to $H=1$ in complex coordinates, at real
angle zero. Put $d=h/b\to0$. Lower radii are $O(d)$, retained
cross-distances at least $d$. The odd degree $n_{LF}$ is in
$B,C,P$ on positive rhombi $A,B,P,C$ with
$$
 A=X_L,\quad B\text{ on the upper cap},\quad
              C,P\in G\quad\text{in increasing radius}.
                                                        \tag{1}
$$
It uses $A+P=B+C$ and $|A-B|=|A-C|$. At a limiting root
$A=0,B=1$, hence $|C|=1$ and then $|P|=1$ by radial order.
The positive orientation forces
$$
                   P=e^{i60^\circ},\quad C=e^{i120^\circ}.
$$
We use degrees for angles below.

Use limiting graphs on the retained walls, as in the
preliminaries to TP. A nontrivial common angular interval
on the same circle is impossible, since passages on both
walls across a smaller interval tend to a common nonstraight
Jordan arc. L Part 1 would give a mixed rhombus of area at
least $h^2/2$ in physical units. The same argument forbids
any common nonstraight Jordan arc approached in Hausdorff
distance by two trimmed traversals.

The two terminal angular intervals have common endpoint
zero, with union of length at most $270^\circ$. As the second
contains the targets of (1), they are therefore
$$
   [-a,0],\quad [0,b_*],\qquad a\ge0,\quad
   b_*\ge120^\circ,\quad a+b_*\le270^\circ.
$$
Indeed $60^\circ$ cannot be represented by $-300^\circ$, and
then $120^\circ$ cannot be represented by $-240^\circ$.
Write $f,g$ for the incoming angles from below one. Each is
an endpoint of its interval by TP.

We will use the following exclusion at every limiting genuine position
$r e^{i\theta}$ with $0<r<1$. None of the triples
$$
 \psi,\qquad\psi\pm\gamma,\qquad
 \begin{cases}
    \psi=\theta,\ \cos\gamma=(1+r)/2,\\
    \psi=\theta+180^\circ,\ \cos\gamma=(1-r)/2
 \end{cases}                                            \tag{2}
$$
can have all three positions strictly inside the available arcs,
avoiding zero. This is the three-circle test of TP, also in its
antipodal form in TP B.I §1. In particular $60^\circ$ is
excluded at every such radius on both walls.

### A lower connection with small replacements

For any fixed sufficiently small $\eta>0$ we can join the two
lower wall positions at scaled radius $\eta$ by a path of radius
at most $\eta$, consisting of genuine parts and possibly many
short replacements. Follow the two walls to the unit circle in
physical units and traverse the intervening petals. Keep
petals with scaled terminal radius at most $\eta$ unaltered.
Truncate each longer one at some scaled radius in
$[\eta/2,3\eta/4]$ and join its two positions there by a
segment of length $o(1)$ in scaled units. This is possible
uniformly by TP B.I. Indeed, a sequence of individual petals
for which the minimum does not tend to zero would contradict
that result at a regular level in the stated band. A limiting
position on any such replacement, even with its index
varying, is therefore a limiting genuine position of radius
in $[\eta/2,3\eta/4]$. All genuine limiting positions obey
(2), by the same angular degree test. In particular there is
no requirement that the connecting path be simple.

### The case $f\le -60^\circ,\ g=b_*\ge120^\circ$

The angle $210^\circ$ is excluded by (2) using
$\psi=30^\circ$ and $60^\circ<\gamma<90^\circ$.
The angle $30^\circ$ itself is excluded for both walls
as well. The only possible exception to the direct test
has $\gamma=30^\circ$, a split at zero. But any contact
there would force that wall to follow the isolated branch
$$
      Z_+(r)=r e^{i\gamma_+(r)},\qquad
             \cos\gamma_+(r)=(1+r)/2
$$
all the way to one. Indeed near every point of this branch
with $0<r<1$ all nearby positions other than the branch
itself violate (2) since the other two angles are strictly
interior and the first angle can equal the split only on
the branch. Connectedness of the limiting wall graph
on interior radii then gives the assertion, contradicting
the incoming angles.

Consequently for all radii strictly between zero and one
the limiting real angles obey
$$
              -150^\circ<F<30^\circ,\qquad
               30^\circ<G<210^\circ .
$$
Here $f=-a\ge-150^\circ$ and $g\le210^\circ$. At the two
possible extreme equalities we justify the indicated sides
as follows. If $f=-150^\circ$ then $g=120^\circ$. In (2)
use instead any $\psi$ slightly smaller than $30^\circ$,
positive. Its antipodal barrier lies below $-150^\circ$ in
the $F$ lift, and taking the barrier back proves the claim.
If $g=210^\circ$ use $\psi$ slightly larger, with its
antipode just above $210^\circ$.

Fix $P$ genuine tending to angle $30^\circ$ at radius one,
and allow $B,C$ genuine crossings of small angular windows
about $-30^\circ,90^\circ$ respectively there. For $A$ on
the lower connection count $B+C=A+P$ with the sign of
$|A-B|^2-|A-C|^2$ positive. For small fixed $\eta$, the
midpoint equations on exact unit arcs have a unique simple
solution in the two windows, uniformly away from their ends.
The unrestricted count is odd by angular degree. No sign
tie occurs on genuine portions because of the genuine area
bound. At a replacement, a tie in the limit would be at a
positive radius with all three outer angles strictly in
the available arcs, impossible by (2). The degree can
therefore be transported through the lower connection.
But at its two ends the signs in the limit are opposite since
on exact circles $B-C$ is perpendicular to $A+P$ and
the signed expression is $-2A\cdot(B-C)$. The two
directions of $A$ are strictly on opposite sides of the
$30^\circ$ line. This is impossible.

### Continuation in $A$

First suppose $g=b_*\ge120^\circ$. We may move $A$
in (1) up the retained $F$ wall to any fixed scaled
radius below one, preserving odd degree. In checking this,
$A$ is a definite distance from $H$. Thus $C=P$,
$P=Y_R$ or a zero side is impossible. The mixed
diagonal $AP$ has length at least $d$. A vanishing
limiting $BC$ would put $C=H$ and $P=2H-A$ outside
the closed unit disk, impossible. Thus a genuine $B$
is impossible by the area bound.

The only issue is $C=Y_L$, tending to zero. It forces
limiting positions
$$
                 A=(1/2,-y),\qquad P=(1/2,y),\qquad
                   0\le y\le\sqrt3/2 .
$$
Indeed equal sides and the midpoint relation put $A$ on
the vertical bisector and orientation gives the signs.
If the limiting common radius is less than one, the real
angles of $A,P$ must be $-\beta,360^\circ+\beta$ with
$0\le\beta<60^\circ$. This follows from the $60^\circ$
barrier. In particular, $F$ is in $(-300^\circ,60^\circ)$ and $G$ in
$(60^\circ,420^\circ)$. For $\beta>0$, equal-level order
at each of the two radii implies that both fibers cover
$[-\beta,\beta]$ modulo a full turn. This is the forbidden
common interval. For $\beta=0$ use the exact identities.
The formula
$$
             |P|^2-|A|^2
                 =2\frac{|P-A|}{|B-C|}\det(B,C)
$$
gives radial difference $o(d)$ since $|C|=O(d)$.
Also $\det(A,P)>0$ at the actual roots since $P-A$ is
perpendicular to $C-B$ and approaches the upward direction
after normalization, while $A\to(1/2,0)$. Thus the actual
lift of $P$ exceeds that of $A$ by more than a full turn.
Equal-level order and the intermediate value theorem on
the short radial interval give equal angles modulo a turn
at radial distance $o(d)$, contradicting separation.
These arguments concern the original equations at each index,
so arbitrarily small regularizations preserve the exclusions.

If $-60^\circ<f<0$, then $a=-f<60^\circ$ and this same
continuation can be used to reach terminal angles $-\epsilon$
arbitrarily close to zero. Indeed the possible remaining exit
at radius one would require angle $-60^\circ$ on $F$.
Stop at the first $-\epsilon$ on the terminal portion,
starting at a radius tending slowly to one with angle
tending to $f$, before its terminal excursions. All earlier
positions stay a definite distance from $H$ by the
one-sided limit and the choice of stop. But the side
$|A-H|$ in the limit is then arbitrarily small. Both
$C,P$ must be close to $H$ and hence exactly on the
unit circle in the limit, by the incoming $G$ angle.
With $B=H$ this would require $A$ to be strictly inside
the disk for a nonzero sufficiently small side. More
explicitly three circular positions here give
$$
         P=e^{i\theta},\qquad C=e^{2i\theta},\qquad
                   A=(2\cos\theta-1)e^{i\theta} .            \tag{4}
$$
This follows from $|P-B|=|P-C|$, choosing the nearby
bisector, and the case $C=B$ is already excluded.
This disposes of $-60^\circ<f<0$.

If $f=0$, the same formula for $A$ at each regular
radius sufficiently close to one from below forces the
branch $Z_+(r)$ there, since the $G$ terminal arc has
angles on the positive side. Indeed all $F$ positions
there are close to $H$ by the one-sided limit, so (4)
applies. We will need only these regular radii arbitrarily
close to one.

Now suppose instead $g=0$. Then (1) forces one of the
following two branches on the entire open interval, namely
$$
     Z_+(r),\qquad
     Z_-(r)=-r e^{i\gamma_-(r)},\qquad
                     \cos\gamma_-(r)=(1-r)/2 .               \tag{5}
$$
Here are details justifying continuation. Near $A=0$ all
roots have $P,C$ near $60^\circ,120^\circ$ and thus on
the limiting unit circle by $g=0$. They obey (4).
As $A$ runs from $X_L$ to any fixed regular radius
strictly below one, the odd initial degree gives a
continuing connected set of roots unless it reaches
a boundary exit. One can use a compatible regular
one-manifold and take limits of a component linking
the initial face to a different face. The cap endpoints,
the $P$ end and degeneracies are excluded exactly as
above. In the connected limit, the condition (4) with
$0<\theta<90^\circ$ is both open and closed. Indeed
the two angles stay off the incoming position zero,
so all nearby limiting $C,P$ are also on the circle,
and the two extremes of $\theta$ would require $|A|=1$.
This condition excludes the remaining face $C=Y_L$.
Thus $A$ reaches the chosen radius while (4) holds
throughout this component in the limit. The projections
of the actual components cover the entire parameter
interval up to that radius. Consequently every limiting
$F$ position in the open range lies on one of (5), and
connectedness fixes a single choice. The same reasoning
works with arbitrarily small perturbations chosen after
the earlier compact exclusions.

The positive choice forces $f=0$ and the same branch on
$G$ near one. Indeed at regular radii there the $G$
angle tends to zero, is at least $\gamma_+(r)$ by
order, and cannot be greater by (2) using the open
arc $(0,120^\circ)$. The same argument bounds whole
fibers by equal-level order and the singleton $F$ values.
This would give the two traversals of a common nonstraight
arc excluded earlier. For the negative choice $f=-90^\circ$
and hence $a=90^\circ$.

Exactly two cases remain.
* $f=0,\ g=b_*\ge120^\circ$, with $F$ on $Z_+$ at
  regular radii close to one.
* $f=-90^\circ,\ g=0$, with $F$ on $Z_-$ throughout.

### A translated-chord test for the remaining cases

In coordinates rotated by an angle $\phi$, suppose genuine
terminal passages supply the open arc about the positive
$x$ axis through half-angle $45^\circ$, possibly more.
Let $U,V$ range independently on portions of a path $T_0$ from
a point of $F$ down through a lower connection as above
and up to a point of $G$. We work in the closed unit
disk up to $o(1)$. Write
$$
 q=x_U-x_V,\quad l=y_V-y_U,\quad m=(U+V)/2,\quad
 Z=(\sqrt{\max(0,1-l^2/4)},0),\quad R=|m-Z|^2-l^2 .
                                                        \tag{6}
$$
Use the degree of $(q,R)$ on $l>0$, counting $q=0$ with
$R<0$ modulo two on the four parameter edges. At $l=0$
there can be no such count, nor a root, as long as the
apex $(1,0)$ stays away from $T_0$, as it will. All
counts can use generic infinitesimal shifts of $q$.

At a limiting root with $l>0$ the chord $U,V$ and
the chord with midpoint $Z$ and the same upward vector
form opposite sides of a rhombus. Indeed $|m|\le|Z|$
gives $l\le2|Z|$, hence $l\le\sqrt2$. Equality requires
both $U,V$ on the unit circle with $m=-Z$. The translation
$m-Z$ cannot be vertical, since at $x=Z_x$ the disk has
room only for the outer chord itself. Thus the area is
positive and the required outer angles are
$\pm\arcsin(l/2)$. The choices below ensure positive
margin in a genuine open arc also at these outer angles.

The short replacements in the lower connection are allowed
provided the limiting roots cannot meet them. To ensure
this, avoid either vertical pole $\phi\pm90^\circ$ being
any incoming angle or endpoint of the terminal intervals.
It suffices to do this for the portions actually included
in $T_0$. Then take $\eta$ sufficiently small and fixed.
Indeed if one of $U,V$ tends to zero in the limit
$\eta\downarrow0$, (6) requires the other to tend to a
vertical pole on the unit circle. By its angular margin
from both incoming positions and the one-sided limits,
for sufficiently small fixed $\eta$ the latter contact
at a limiting replacement root must already be exactly
on the unit circle. It is then strictly in the interior
of an available open arc as well. Since the replacement
position is a genuine limiting position of positive
radius, (2) excludes the resulting three circle contacts.
This is a contradiction, also when the number of
replacements varies.

For the degree transfer impose the additional two equations
that a pair of outer contacts has difference $V-U$. Near the
limiting roots these equations uniquely and simply determine
the two outer angles on the branch whose midpoint is near
the positive axis. Use as side test the squared distance
between chord midpoints minus $|V-U|^2$. On $q=0$ this
reduces to $R$. The same degree therefore holds on excising
to that branch, using first exact angle variables on compact
subarcs of the available open arc. Use true angular passages
crossing these subarcs at radii tending uniformly to one,
with independent parameters. The two angular degrees are
odd, and interpolating the radial errors back in preserves
the degree by the strict exclusions. An odd count would
give genuine rhombi contradicting collapse.

Here is a convenient rule when both traverse all of $T_0$. Arrange that
$T_0$ starts near $(x_1,-t_1)$ and ends near $(x_2,t_2)$,
with $x_1,x_2>0$ distinct, $t_1,t_2>0$. Suppose on
$q=0$ at either endpoint that $R$ is negative for
the other point on the opposite side of the $x$ axis,
positive on the same side, with neither on the axis.
Suppose also that the path never crosses the $x$ axis
at or to the right of $\min(x_1,x_2)$. All conditions
are strict on limiting positions. Then the count is odd.
Indeed at the lower endpoint only $U$ fixed there
contributes, with $V$ crossing the upper half of
$x=x_1$, and at the upper endpoint only $V$ fixed
there contributes, with $U$ crossing the lower half
of $x=x_2$. The first parity is one if $x_2>x_1$
and zero otherwise, by membership in the open
upper-right quadrant based at $(x_1,0)$ along the
path. The second is the reverse. This works with
generic shifts and requires no smoothness of the
individual paths.

#### The positive branch with $f=0,\ g\ge120^\circ$

Use first $\phi=60^\circ$. Take $T_0$ from a regular
$Z_+(r)$ with $r$ sufficiently close to one up through
the lower connection to the first terminal angle
$120^\circ-\epsilon$ on $G$. We specify the latter
as a first arrival after a level tending slowly to
one, with the incoming angle there tending to $g$
and no terminal excursions included in the earlier
portion. One obtains such cuts by using first
fixed regular levels increasing to one, then taking
a diagonal subsequence. The terminal angles included
therefore lie in $[120^\circ-\epsilon,b_*]$.
The two endpoint abscissas can be taken distinct,
both just greater than $1/2$, the ordinates near
$\mp\sqrt3/2$ respectively. Indeed
$r\cos(60^\circ-\gamma_+(r))>1/2$ near one, since
$1-r=2(1-\cos\gamma_+(r))$. The forbidden axis
crossing and apex are excluded by (2) and the
terminal choice.

We check the signs in the rule carefully. At $x$
near $1/2$, an ordinate near $\pm\sqrt3/2$ and
another of opposite sign always give $R<0$. At
$x=1/2$ and exact extreme ordinate this follows
since the squared horizontal displacement is at
most $1/4$, the squared vertical displacement at
most $3/16$, and $l^2\ge3/4$. For the same sign
let $t$ be the magnitude of the endpoint ordinate
and $u$ that of the other. Thus
$t$ is near $\sqrt3/2$ and both are bounded by
$s=\sqrt{1-x^2}$. We must have
$$
 D(x,t,u)=1+x^2-2x\sqrt{1-(t-u)^2/4}
                                -t^2-u^2+3tu>0.            \tag{7}
$$
This is exactly $R$. For these parameters $D$ is
strictly increasing in $u$ on $[0,s]$ since the
derivative is
$$
           -x(t-u)/(2\sqrt{1-(t-u)^2/4})-2u+3t>0 .
$$
Its simple zero lies in $(0.15,0.22)$, by substitution
at $x=1/2,\ t=\sqrt3/2$ and continuity. On
$0\le u\le0.22$ the derivative in $t$ is strictly
negative. Thus a violation of (7) implies
$u\le u_*(x)$, the zero for the **extreme** $t=s$.

At that zero the endpoint of ordinate $\pm s$
is itself a unit position strictly in the open arc
$(0,120^\circ)$, since $x>1/2$. Both remaining
outer angles are also there by (6). Therefore the
position with ordinate of magnitude $u_*(x)$ lies
in the forbidden angular interval from the direct
test (2). Explicitly this is
$$
     \arctan(u/x)+\arccos\big((1+\sqrt{x^2+u^2})/2\big)
                              <60^\circ.                    \tag{8}
$$
Indeed the three outer angles must be the symmetric
triple from (2), with the middle on the same ray
rather than the antipode since all are within
$60^\circ$ of the chosen axis, while the interior
position is near that axis. The left hand side of
(8) is strictly increasing for $0\le u\le0.22$
and $x$ near $1/2$. In radians its derivative is
$x/(x^2+u^2)-u/(2r\sin\gamma_+(r))>0$,
$r=\sqrt{x^2+u^2}$. Thus every possible violation
of (7) would place a position in that forbidden
interval. This proves the required strict signs.

All these endpoint, axis and apex conditions have
positive margins on compact limiting sets. We can
perturb $\phi$ slightly to avoid any incoming or
endpoint angle at a vertical pole, retaining all
conditions and a margin for the two outer contacts.
The count is odd, a contradiction.

#### The negative branch with $f=-90^\circ,\ g=0$

Here use $\phi=-45^\circ$. Choose the $F$ endpoint
at its first terminal angle $-90^\circ+\epsilon$
for small fixed $\epsilon>0$, and stop on $G$ just
before the terminal excursions, with limiting
angle zero. Use the same slow cuts as before.
Thus the endpoint abscissas are near $1/\sqrt2$
and distinct, and the ordinates near $\mp1/\sqrt2$.
All terminal positions of $T_0$ are in the two
indicated small neighborhoods, away from the
vertical poles and the apex. The equality case
$l=\sqrt2$ in (6) would require terminal points
on the opposite side of the unit disk and is
therefore impossible. The available open arc
$(-90^\circ,0)$ suffices.

For $x$ near $1/\sqrt2$, all $F$ positions are
close to the lower endpoint as $\epsilon\to0$
and $x\to1/\sqrt2$. Indeed $Z_-(r)$ has angle
between $-120^\circ$ and $-90^\circ$ so its
abscissa in this frame is strictly less than
$1/\sqrt2$ for $r<1$. The $G$ positions have
strictly positive ordinate there. To see it, for
$r\ge 0.65$ strictly below one the angle $-45^\circ$
is forbidden by (2) on the $F$ arc, since
$\gamma_+(r)<45^\circ$. Hence $G$ has lift
greater than $-45^\circ$ there. The other bound
is $G(r)\le \arg Z_-(r)+360^\circ\le270^\circ$
from equal-level order and the continuous $F$
limit. An angle giving nonpositive ordinate
and $x\ge1/\sqrt2$ would thus require the
extreme $270^\circ$ at radius one, impossible
by the terminal choice. This also excludes
the forbidden axis crossings.

In this last case use (6) on the smaller product in
which $U$ ranges just up $F$ from the lower join and
$V$ just up $G$ from the other lower join. No artificial
lower connection is needed. At either outer edge with
$q=0$, the two ordinates are necessarily opposite in
sign, by the preceding paragraph. We have $R<0$ there since
at $x=t=1/\sqrt2$ the squared horizontal displacement
is at most $(1-1/\sqrt2)^2$, the squared vertical
displacement at most $1/8$ and $l^2\ge1/2$.
At a lower edge in the limit $q=0$ puts the other
point on the vertical axis, so $R$ is one minus
the squared radius of that point, strictly positive
since both poles are absent. The two outer endpoint
abscissas are distinct and positive, so the two outer
edge counts of $q=0$ are complementary by the
intermediate value theorem with parity. This gives
one last odd count and proves separation.


### Transfer to arbitrary walls

The conclusion also holds for any choice of one wall
on each of $U,V$ if all four walls approach the indicated
two distinct rays on the tested compact multiples. Indeed,
suppose two positions at radii $r\le s$ above $T$ are
at distance $o(T)$. Let $U$ denote the petal supplying
the position at $s$, and $V$ the other. The two lifted
angles must agree up to $o(T/r)$ or differ by a turn
up to $o(T/r)$ in the cyclic comparison. Compare first
at radius $r$ and use the shell bound of CS I §1 on
the longer wall between $r$ and $s$ in units of $r$,
since their radial difference is $o(T)$. There are no
other possible multiples.

In the first case order $U$ before $V$ for the lift
comparison. At $r$ the value of $G_U$ is at most that
of $F_V$, which is at most the given $V$ angle. At
$s$ the value of $G_U$ is at least the given $U$
angle. Thus $G_U$ between $r,s$ takes an angle within
$o(T/r)$ of $F_V(r)$, giving an impossible exterior
pair at distance $o(T)$. In the full-turn case take
the other cyclic comparison $V$ before $U$. Apply
the same argument to $F_U$ between $r,s$ and $G_V(r)$.

This transfer also works for a meeting at a fixed
positive scaled level in any limiting picture, without
assuming convergence to rays. One only uses the two
outer wall values on the available common range
and the intervening values of the longer wall.

## VI. Contact after separation on one diverging scale

### 1. Finite circuits with the origin at the base

At any divergent length scale $d$, fix the limiting walls
on every compact annulus as usual and pass to subsequences
so all terminal radii divided by $d$ converge in $[0,\infty]$.
At scaled radius zero the level set is a single point. Every
two walls of the same petal have equal real lifts at every
regular level of the common open range by TP B.I. In particular
they have contact at every level by closure. The limiting
walls together over bounded ranges contain only finitely many
simple circuits. Here and below this means the union of the
full fibers of the available walls over a compact initial range.
One may always end at a regular level above the finite tip limits.

We give details extending Part II. Each wall is again
a dendrite by II §2, with local connectedness at zero immediate
because the subbands down to zero are connected sets tending
to zero in diameter. Repeat the induction of II §5 on the
finite list of splits, starting at zero instead of one.
For possible accumulation of lenses at a **positive**
level all arguments there are unchanged, using TP B.I
for pairs on the same petal and C §9h for genuine passages.
It remains to start this induction by excluding infinitely
many lenses accumulating at zero from above.

For such a sequence order the two walls of each lens so the
upper contact is real, interchanging them and adjusting the
lifts if needed. At the lower contact the opposite wrapping
may occur, so there need not be a common short angular chart
throughout the lens. We give the needed reduction separately
to account for this. An upper contact in real lifts forces
all intervening walls with positive scaled terminal limits
to share the contact, by equal-level order and the
intermediate value theorem. In the small radial range in
question all such walls are available throughout. At a
regular level inside the lens the two positions differ,
so some consecutive pair in this stack has distinct limiting
positions there. This pair must be $G_i,F_j$ of two
different petals by TP B.I. After a subsequence it is
the same consecutive pair for infinitely many lenses.
It has exterior contacts at all their upper levels, and
a separated regular level inside each of the chosen lenses.
In particular for the consecutive pair itself there are
lenses with both endpoints positive tending to zero. To find them,
take the open separation component of each chosen regular
level, using still smaller positive contacts from the
same subsequence. No agreement of the two contact types
is necessary.

For each such lens $(a,b)$ of the consecutive pair the
intermediate petals on the original curve have scaled
tips tending to zero. Thus the true connector through
the base lies below $a$ by a fixed margin at sufficiently
late indices, when attached to the discarded lower wall
pieces. Choose one fixed upper radius $s>0$ inside the
common range. For a lens sufficiently close to zero the
entire retained portion lies in the disk of radius $s/50$.
Use the same calculation as the local obstruction of II §1 with upper
continuation out to $s$. There is no need for angular
smallness throughout the lens. Indeed for each fixed
lens both cut levels are strictly positive, the two
terminal lift types at each separate end are exclusive
by CS I §1, and one orders the walls for a real upper
contact. The loop has positive winding between the
retained portions by the same radial test. The
artificial upper arc cannot enter the comparisons
since the common side is bounded by the diameter of
the retained portion. The lower connector up to the
cut levels obeys exactly the radius bound of II §1.
This gives the same impossible estimate
$(b_h-a_h)^3\le16h b_h^2$ in scaled lengths for
$h$ tending to zero at that fixed lens.
This proves the induction at zero and the finite-circuit
claim. In applying the local argument, the chosen $h$
tends to zero in the **scaled** units, slowly compared
with the area bound in those units and the errors in
the two endpoint contacts.

Consequently every limiting image of a **contiguous
genuine passage** of bounded scaled radius is a
dendrite, by C §9h and the compact passage convention
of Part II. This use allows the whole ambient
curve to be unbounded in the scaled units.

### 2. No real meeting at a bounded multiple after separation

Suppose $G_U,F_V$ have distinct limiting positions at a
positive regular scaled radius $q$ but have a real
contact via actual positions tending to a common larger
scaled radius $s<\infty$. Split their positive angular
sector at all intermediate petals with **infinite**
scaled terminal limit. The two walls of each inserted
petal share the real contact by equal-level order, and
have the same position at $q$. Thus at least one of the
resulting exterior pairs has the real contact and
distinct positions at $q$. But the passage from the
two contact positions on this pair through the base
is a contiguous genuine passage of bounded scaled
radius since it includes only intermediate petals with
finite scaled tip limits. Its limiting dendrite includes
both partial walls from the origin to the contact.
These two subcontinua meet at the origin and the
contact, but not at the regular level $q$, impossible.
For contact positions supplied by the intermediate
value theorem one merely takes the corresponding
approaching positions on the two walls and their
genuine intervening passage. This accounts also for
unequal terminal ranges at the top.

## VII. Reduction to two opposite rays

Assume some petal is unpinched. We prove there is at least
one slowly diverging sequence on which every surviving
petal is on one of two opposite rays, with all excursions
included. This will suffice for the aligned argument with
the backwards choice of scales.

### 1. Choosing a limiting picture

Use large **fixed** scales followed by sufficiently late
original indices, as in Part IV. Call a limiting
picture the limiting graphs in the units of such a
diverging sequence of scales, on all compact subannuli.
Keep the unpinched walls separated by much more than
$\sqrt M$ on the compact ranges as usual. Every slow
choice can be realized by first working with the
original limiting graphs on the finite ranges, then
taking actual indices late enough on a countable
exhaustion, and we may prescribe all needed fixed-scale
conclusions before each successive choice. In particular
positions in pictures are limits of positions on the
original limiting graphs as well as of actual positions.
A limit of rescalings of a picture toward the origin,
after extraction, gives another such picture by a
diagonal choice. In doing so the testing scales still
diverge, since each fixed positive fraction of a
diverging testing scale diverges.

Fix one unpinched petal $D$ on the positive horizontal
axis, by TP D and E. All its positions, including excursions
in the picture, are on this ray by those results. The
connectors between surviving petals include entire bounded
petals in between, as in Part IV. Each connector has a
state $00,01$ or $11$ from the two right input choices in
the narrowing test $E_D$, as in Part IV §2.
In detail one can evaluate with left input at the base,
or on any fixed initial scaled range on either incident
wall, using a sufficiently large fixed multiple on the
right. All these give the same pair by genuine continuation.
A connector with a point strictly above the axis must have
state $11$, one with a point strictly below the axis $00$.
Take the right multiple sufficiently large for the chosen
input so that the middle targets are near the horizontal
ray with slack, and use the strict limiting sign there.
A wall on the positive axis at all regular levels in a
small band is below or above both marker walls in their
common angular chart, giving $00$ or $11$ respectively.
For this last assertion it suffices to take one regular
input in such a band. Use the subintervals of the
right and two middle walls in the ray chart, the
centered-circle comparison with the left input on its
wall there, and the slack estimates in Part IV
§1. Alternatively, for a wall of state $01$ it
is already known that the **whole wall** is horizontal,
since every off-axis position is excluded. Its ray is
then constant by connectedness and cannot be positive
by that monotonicity test. The comparison between
approaching left inputs in Part IV §2 shows
that connectors of states $00$ and $11$ have disjoint
compact limits on every fixed initial range. We require
their actual separations on the chosen bands to be much
larger than $\sqrt M$.

A pinched petal cannot take $11$ to $00$ in one step
by its finite meeting and the same approaching-input
comparison. In cyclic order from the upper wall of $D$
to its lower one we must pass from $11$ to $00$.
If one step does it, this is an unpinched petal on the
negative horizontal ray since its walls are on a single
ray by TP D, E, and all its other possibilities would
give equal states. Otherwise take a run of $01$ between
$11$ and $00$. The walls in state $01$ are on the
negative ray. The two exterior walls of the transition
petals then have these same positions at all regular
levels by TP B.I. Their states are $11,00$ and they
are physically separated on tested ranges as just
proved. Thus TP D §§1–5 applied to that pair gives
the negative ray **including** the excursions there
as well. In either case we have genuine negative
ray walls of both states $11,00$ in addition to the
positive ray marker.

At a meeting of any two petals in this picture at a
positive level their positions are identical at all
earlier regular levels. Indeed otherwise take a separated
earlier regular level and apply Part VI §2 to the
exterior order of the contact, transferring it to the
appropriate two exterior walls by the equal-level
argument at the end of Part V. In that transfer only
convergence in the scaled units is needed. The lifts of
a meeting differ in the limit by zero or a turn by
the shell bound. If changing which walls are used
at the earlier level, TP B.I gives the same regular
positions.

Any petal which agrees with one of the two horizontal
rays at all regular levels in an initial range is on
that ray throughout its open initial range. Indeed
use one of the two comparison walls on that ray of
state opposite its own, applying TP D §§1–5 on the
common scaled range. The walls of state $01$ were already
handled. The same argument applies to both walls,
using TP B.I. Here and below applying TP D on a
restricted open range is legitimate by rescaling its
upper level to one, retaining the separation at all
compact multiples below.

Among pictures choose one minimizing the number of
surviving petals with some off-axis regular position.
Each minimizing petal-list splits into the two
horizontal blocks and the petals that stay off both
horizontal rays on **every** compact subannulus,
including excursions. Otherwise a contact with a
horizontal ray forces agreement on an initial range,
and taking a further limit toward zero omits that
petal from the list with none added. A petal with
no off-axis regular position cannot switch between
the two rays. Indeed, at two regular levels with different
choices there would be a later contact with one
ray after a separated earlier level. Thus it stays
entirely on one ray as above. Each remaining petal
is strictly upper or strictly lower throughout,
by connectedness and TP B.I. The groups occur in
their angular order.

Assume for contradiction that the minimum is positive.
Among these pictures maximize also the number of
vertical half-rays entirely present, either zero, one
or two. Use a half-ray if present in the union of
the limiting wall traces, even if supplied by more
than one of them. On a fixed compact subinterval
of a present half-ray there is a dense open set
of positions with genuine straight traversals. To see this, use
the finite list of compact individual wall traces
as in Part II §3 and C Theorems 4–5.
Indeed one can first pass to smaller open intervals
in an individual trace, by the finite closed cover,
and then trim the genuine paths there. A vertical
half-ray present on just an initial interval would
be entirely present after a further limit toward
zero. Thus if absent, there is no such initial interval.
In particular, a specific off-axis wall on that
side has positions of nonzero abscissa arbitrarily
near zero.

### 2. When a vertical half-ray is present

If the upward ray is present, every point of the limiting
picture strictly above the horizontal axis is on that ray.
Indeed for a point $(x,y)$ with $y>0$, $|x|>y$ is excluded
by using that point and $(0,y)$ for one side of a rhombus
and two points on the full horizontal axis for the
opposite side. One can take the other side translated
from these two by $(\pm\sqrt{x^2-y^2},-y)$. Both
horizontal positions are nonzero. If instead
$0<|x|<y$, use $(x,0),(x,y)$ and translate to the
positive vertical axis by $(-x,\sqrt{y^2-x^2})$.
These are stable tests with three line parameters
and the point $(x,y)$ prescribed. For example in the
first case the vertical midpoint equation fixes the
vertical position, the horizontal midpoint equation
fixes the horizontal difference, and equal sides fix
the nonzero horizontal shift simply. The second case
is the rotated version.

To justify every use of the vertical traversal, first note
that any wall fiber containing a point of that ray must
be a singleton. Otherwise near its vertical point the
circular fiber contains positions in $0<|x|<y$ for which
both vertical heights in the second test vary strictly
along a small open interval of the circle. Choose the
two heights in their dense open sets of genuine
traversals. The test with that prescribed position on
the circle is impossible. All horizontal crossings used
here are available on compact inner intervals by §1.
Thus the finite closed cover of the vertical levels by
the walls supplying the ray actually gives a traversal
at every height. Indeed two walls sharing a point of
the ray have a common limiting position at all earlier
regular levels by §1, including the case of the same
petal by TP B.I. If a closed subinterval of the ray
is covered, a wall supplying its upper end supplies
the whole interval. To see this take any interior
regular level $r$ and use the finite cover between
$r$ and the upper end. The intersection graph of
the closed members meeting this interval is connected
by connectedness of the interval, and each overlap
identifies the two positions at $r$ (immediately
if the overlap occurs at $r$). Hence the upper
wall position at $r$ is the one on the ray. Closure
gives the same statement on the entire interval.
Since all fibers at the ray positions are singletons,
the resulting crossings are genuine.

Only the two exceptional possible directions
$|x|=y>0$ remain. A wall using one must stay on
that ray by connectedness and the other exclusions.
But the three directions $45^\circ,90^\circ,180^\circ$
give the transverse three-ray test of the main note
X §1, as do their reflections. This proves the assertion.
The downward version follows by reflection.

### 3. Horizontal translation

Define the two horizontal through passages $X$ below and
$Y$ above. These use the outer walls of the horizontal
blocks. In particular, on the right $X$ uses the bottom wall and
$Y$ the top wall, and similarly on the left. At the
base use the connectors in the respective lower or upper
sector between these horizontal ends, including the
excursions on all off-axis petals of that sector. We
will truncate each off-axis excursion separately, or
occasionally a whole group at once.

All genuine portions so used in $X,Y$ are separated in
the original units by much more than $\sqrt M$ on the
scaled bands in question. Indeed each connector in the
upper sector has state $11$ by §1, and in the lower sector
$00$. This includes any direct connection in an empty
sector since its positive end has that state by order on
the positive ray and the local input test. When the
sector is nonempty each connector has an incident
strictly off-axis petal. This proves separation even
if some of the vertical or other off-axis petals are
pinched.

We use scaled lengths in the rest of the proof. Set
$a>0$ small, using the freedom to choose it after
some truncations. Take $A$ on the upper negative
end and $P$ on the lower positive end at limiting
abscissas $m-3a,m+3a$ as $m$ decreases from $a$
to $-a$. Actual radial parameters $3a-m,3a+m$
suffice. Use the two equations
$$
 (B-(A+P)/2)\cdot n=(C-(A+P)/2)\cdot n=0,\qquad
                            n=(P-A)/|P-A| ,
$$
for $B$ on $X$ and $C$ on $Y$, selected by
$$
                  (A+P-B-C)\cdot Jn>0.                       \tag{1}
$$
Here $J$ is the positive quarter turn. Use no extra
order condition on these two intersections. Truncate
the horizontal ends far outside the tested abscissas.
At all genuine contacts a tie is impossible by the
two separations. The limiting bisectors are vertical
at abscissa $m$. In this section we assume that at
most one vertical half-ray is present.

For each off-axis petal in a sector without a vertical
ray choose a regular positive truncation radius where
its common limiting position has nonzero abscissa.
This is possible by §1 and closure. Use a short cap
there. Choose $a$ so small that all these abscissas
have absolute value greater than $10a$. Thus none
of these caps meets a bisector. If one sector contains
a vertical ray, it contains just this direction off the
axis by §2. Use the two exterior walls of this entire
vertical group up to a single cap at height much greater
in absolute value than all the other truncation radii
and the horizontal ends. Even though its abscissa tends
to zero, a sign tie at it would require the other
through position at a comparable opposite height.
This is impossible. We have proved constancy of
the selected degree throughout the translation.

We explain evaluation at the positive end. At $m=a$
the input $A$ can be taken along its wall to an
arbitrarily small multiple while keeping $P$ at
$4a$. If the upper sector is nonempty, continue $A$
through the true base connector onto the neighboring
off-axis wall, at very small positive radii. In
these motions the bisectors in bounded regions remain
arbitrarily close to vertical in a band of abscissas
from $a$ to $2a$, by first using the scaled rays
and then taking the off-axis motion sufficiently
small. We may therefore keep all cap exclusions,
including absence of the high vertical cap from
the bisectors at this end. The two horizontal
middle positions on the positive side give value
one at such a fixed upper off-axis input. Indeed
the intersections are near the positive horizontal
axis, at positive abscissas bounded away from zero,
and in the limiting model the strict sign in (1)
is positive by the ordinate of $A$. If the upper
sector is empty, carry $A$ instead via its genuine
bounded connector to the positive top wall. The
horizontal test there also gives one. In that
case the bottom sector is nonempty, so the reverse
choice of two positive inputs, bottom left and top
right, gives zero by carrying the bottom input
onto its neighboring lower off-axis wall as just
described. The two local mixed tests are complementary
by Part IV §1. This last argument concerns
only the local horizontal intersections in the
two middle variables.

The negative end similarly gives **zero** from
the two horizontal intersections. To see this, reflect in the
vertical axis and exchange the inputs, also
reflecting in the horizontal axis to exchange
the two sectors and complement the sign.

Any additional term with just one off-axis middle
position is zero. At either endpoint the relevant
intersections on an off-axis excursion have
ordinate bounded away from zero, since they have
abscissa away from zero and the truncated range is
compact. This remains so for a sufficiently small
input motion onto the off-axis wall. The sign in
(1) is then constant for that combination, and
the unrestricted crossing parity on the excursion
is zero. Indeed its two lower ends are near zero.
One can separate off the excursions by making
lower cuts at small regular scaled radii, joining
the lower ends by short chords which never meet
the bisectors, and counting each resulting closed
excursion separately. The remaining lower portions
make no other contribution. The same descriptions
apply at the negative end.

If either sector is empty, or just one vertical
half-ray is present, there is no term with both
middle positions off axis. We have obtained the
contradiction in these cases. If neither vertical
ray is present and both sectors are used, we
next prove zero for each of the remaining terms.

### 4. Two off-axis excursions

Fix one such term at the positive end, i.e. a lower closed
excursion in $B$ and an upper one in $C$ as just described.
At the negative end use the reflected argument. The
constant values $a$ and the upper and lower cuts are
fixed first. Keep $P$ near abscissa $4a$ on its
horizontal ray.

The moving input $A$ is on the true upper off-axis
wall adjacent to the negative end. On this wall take
a sufficiently small subpath in the preceding test,
at radii bounded away from zero in the scaled units,
whose limiting endpoints have **different abscissas
and different ordinates**. Indeed choose first an
arbitrarily small regular radius with abscissa nonzero
by §1, where the ordinate is strictly positive,
and then a much smaller regular radius. On the whole
chosen range the limiting ordinates are positive.
We need no convergence of parametrizations.

Use limiting position spaces $H_A,H_P,H_B,H_C$.
The first two are the respective limiting wall
portions, with $H_P$ a compact straight interval
of the positive horizontal ray. The latter two
are the limiting traces of the closed excursions,
which are dendrites. Indeed the two walls have
the same positions at every regular level by
TP B.I. Their common incoming values make each
fiber a connected proper arc or a point, and
the cuts are at regular levels. The single-wall
dendrite proof of Part II §2 applies.
The same proof gives a dendrite for $H_A$.
All the hypotheses on local free intervals and
genuine traversals in C §7b apply on each of
these spaces, by the finite selection of individual
genuine passage traces as in Part II §3.
The support countability and total-disconnection
properties there can equivalently be obtained by
passing to the disjoint union of the four position
spaces and applying that argument in each copy.

#### A scalar for the horizontal input

On the compact set of rhombi in these four spaces
relevant to the test, we use the following consequence
of C §7c. We can approximate the scalar $x_P-4a$
arbitrarily closely by a continuous scalar whose
zero set has **no component meeting both specified
end positions of $A$**.

Here are details of this use. Take a fixed small
interval about $4a$ for $H_P$, with both ends used
as the two limits of a true horizontal traversal.
The signs of the oriented diagonals at all the
rhombi here are fixed, and both diagonals are bounded
away from zero since $A,P$ are apart, the bisectors have
abscissa near $2a$ on the fixed bands, and the two
off-axis middle portions are on strictly opposite
sides at those abscissas. Thus a compact positive
region as in C §7c suffices. Use the quotient by
connected lengths at fixed center and directed
diagonal frame. The $A,P$ positions cannot move
at all in a class, since $P$ is on the horizontal
line and $A$ has strictly positive ordinate.
In particular $x_P-4a$ descends to the quotient.

Apply the scalar choice of C §7c, taking it uniformly
close to this given scalar, with no cyclic symmetry
needed. The small perturbation form is the same
dimension argument there since a continuous scalar can
be approximated on a compact set of dimension at
most one by one with zero-dimensional zero set,
and on each of the countably many compact
zero-dimensional marked sets by one avoiding zero.
Apply the successive dense-open conditions for
small mesh and the extension theorem as there.
The proof of the classification of the resulting
zero components is local on the four independent
position spaces. Here the classes are products of
intervals and the four patches at a positive
placement can be taken to have disjoint plane
images. Thus neither the graph dimension step
using FG II nor the anchor and attachment steps
of C §7c require a common parametrized walk or
a cyclic group action. If desired use the disjoint
union of the positions as above, where ordered assignments
to the four copies form a clopen part. On a class
the $A$ value is fixed. On a nontrivial quotient
component the anchors belong to one assigned geometry
and the $A,P$ positions are the anchor positions
throughout, by the absence of length motion for
that pair. A parallel assignment has its $A$
support horizontal because $P$ is horizontal.
A conic assignment has a zero pair of different
lines for $A,P$ and hence $A$ vertical. Here
there is an open support interval of $P$ in the
horizontal line by the open part in the proof of
C §7c. Neither assignment can contain both
specified $A$ positions. This proves the consequence.

#### Transfer through the two closed middle loops

Extend the correction of the scalar to the entire
compact testing neighborhood of geometric positions,
bounded by the same small error. We may use ordinary
continuous functions on the four plane coordinates
since the individual position spaces have no
multiplicity. Write $J$ for the resulting equation
in place of $x_P-4a=0$, meaning $J=0$.

Add a free true $P$ traversal over its slack range,
initially imposing $x_P-4a=0$. It crosses the target
with odd degree and the preceding tests continue
through any of these visits, since all caps and
genuine sign ties are excluded with the same margins
or the same area comparison. Changing this target
to $J=0$ by linear interpolation does not change
the selected degree, for the same reasons. We use
the two bisectors with (1) on the closed loops of
$B,C$, now also with this third scalar in $P$.
All these assertions hold throughout the chosen
motion in $A$.

Deform each closed loop toward its dendrite with
uniform error tending to zero, then contract it
in the dendrite to the position at the small lower
cut. To obtain the approximating loop in the tree,
sample finely, choose close points of the limiting
tree and join successive ones in it by short arcs,
using uniform local connectedness. The contraction
can use the ordinary contraction of a dendrite to
a point. The initial straight interpolation and the
contraction together give a homotopy all of whose
limiting positions are in the respective dendrites.
There are no parameter ends in these two slots.
At the final loop positions the bisectors cannot
be met. The two $P$ ends never solve $J=0$.
Keep the same scalar throughout this homotopy.

If the term were odd, for either end of the chosen
$A$ motion the degree of the **four** equations
(two bisectors, $J$, and sign equality) in
$B,C,P$ and the homotopy parameter would be odd.
This is boundary parity for the sign-selected
degree. No sign equality at the genuine starting
stage is possible, including the short caps
which miss the bisectors. At the final stage
the equations have no roots. The count is therefore
transportable through the $A$ motion also when
restricted to a clopen portion of the four-equation
zero set.

But all limiting roots are in the compact zero
set of the scalar on the rhombi described above.
That set has a clopen separation of its two closed
parts over the two $A$ ends, since no connected
component meets both. Use disjoint open neighborhoods
of the two compact pieces of the separation, with
disjoint closures. For late indices all roots on
the full homotopy lie in these neighborhoods,
and the two endpoint families lie in opposite
ones. This contradicts continuation of the odd
restricted degree from the first endpoint to the
second. The argument uses only compactness of
positions, not convergence of the $A$ parameters.
It proves the required zero and finishes §3.

### 5. Both vertical half-rays

By §2 all walls in the picture are axial. Use the horizontal
extremes of §3 and the two extreme walls of each vertical
group. Label on the horizontal ends $A_i$ on the left and
$P_j$ on the right, where $0$ is lower and $1$ upper at
both ends. For the downward $B_k$ and upward $C_l$, let
$0$ be the left and $1$ the right wall at both ends.
All these are true and have genuine radial parameters.
No separation in the original units is assumed between
the two vertical walls of either group.

#### The local four-ray count

For positive $s,t$ take the four small bands at limiting
positions $(-s,0),(s,0),(0,-t),(0,t)$ respectively.
Define $\sigma_{ij;kl}$ by the mod-two count
$$
 A+P=B+C,\qquad x_P-x_A=2s,\qquad y_C-y_B=2t,\qquad
                   (P-A)\cdot(C-B)>0.                     \tag{2}
$$
Here each letter lies on its indicated wall. The four
scalar equations without the sign have unrestricted
degree one by the limiting linear system on the four
rays, and a sign tie is excluded by true positive area.
By localization and continuation the bit is independent
of the choices of $s,t$ on fixed compact positive ranges
with slack. For a fixed limiting position one can replace
the gap targets by fixing the radial parameter in just
one slot of each opposite pair, at $s,t$ respectively.
Indeed linear interpolation with the corresponding
normalized gap, using its half for each radial parameter,
has just the one simple limiting solution since each
pair has equal radial parameters at limiting midpoint
solutions. One can then omit a fixed variable and its
equation. The statements hold for each sufficiently
late actual index, without requiring that any sign
be strict in the limiting model.

For fixed $k,l$, the bit is increasing in $j$ and
decreasing in $i$, in the weak sense. We prove the
first assertion with $A$ fixed. Fix also $B$ as just
explained. On midpoint solutions
$$
              (P-A)\cdot(C-B)=|C-A|^2-|B-A|^2 .
$$
Use a slightly larger threshold $L$ than the limiting
distance $\sqrt{s^2+t^2}$, with all bands taken wide
enough for these small variations and $P$ given extra
slack. Trim the $C$ band already at the first
visit to distance $L$ from $A$, beginning a little
below height $t$. There is a fixed positive limiting
margin between this end and the height $t$ of
the initial midpoint solutions, so all initial
roots are preserved. Now move $B$ along its arm
to a first point with $|B-A|=L$. By the linear
model, a midpoint solution must have $C$ height
close to $-y_B$, so there is no escape through the
lower $C$ end or the ends of $P$. No negative root can leave at
the upper $C$ end while moving
$B$ to its first visit, and no midpoint solution
there is possible at the final $B$ by genuine
positive area. This gives the claimed trimmed count.

At the final positions the negative count is just
the intersection parity of $B+C-A$ with the $P$
wall, since every interior $C$ has smaller distance.
The moving point $B+C-A$ begins below both walls,
and its end avoids both by the same area test.
Use the radial graph chart near the positive
axis and choose all variations small enough that
$B+C-A$ throughout is in that chart with radial
coordinate strictly inside the $P$ range. Hence
negative parity is exactly the indicator that the
end is above the chosen wall. It weakly decreases
when $P$ is raised. The complementary count (2)
weakly increases. For the $A$ statement reflect
in the vertical axis and interchange $A,P$,
which complements (2).

#### Horizontal sweep

Repeat §3 with the pair $A_1,P_0$, now truncating
each vertical group as a whole at just its two
extreme walls, joined by a short cap. Use absolute
heights $L=10a$ for the lower group and $2L$ for
the upper one, and horizontal ends farther than
$3L$. Radial cuts at these values suffice. Keep
the two through paths $X,Y$ for the middle slots.
The endpoint counts are one and zero as in §3,
since neither vertical group can meet a limiting
bisector at either endpoint or during the small
input motions used there.

Thus the total sign-tie count in $B,C,m$ is odd.
A genuine tie is excluded by §3. A tie at the
upper cap would require an impossible opposite
height. Hence $B$ is on the lower cap, $m$ tends
to zero and $C$ is near height $L$ on one of
the two upward walls. The incidence count here
equals the change of (2) across the two ends
of the lower cap, for each choice of $C_l$.
Indeed the three equations for a tie are the
midpoint equations and perpendicularity after
an invertible change, and the two radial parameters
of $A,P$ have sum $6a$, parametrized by $m$ as
in §3. With $B$ running on the cap, use the
midpoint equations in $m,C$ selected by the
positive sign in (2). There is no escape at
the $m,C$ ends by localization. At the cap ends
$B_k$ the count is (2) by the allowed substitutions
with $s=3a,t=L$, fixing $B$ and using the half sum
of the two radial parameters in place of the
horizontal half gap. Boundary parity therefore gives
$$
                         \sum_{k,l}\sigma_{10;kl}=1
                                   \pmod 2.                 \tag{3}
$$

#### Vertical sweep

For each fixed $k,l$, use true $B_k,C_l$ at radial
parameters $3a-m,3a+m$ respectively, with
$-a\le m\le a$. Use the entire $X$ for $A$,
the entire $Y$ for $P$, truncating the horizontal
ends at radial parameters $L$ in $X$ and $2L$
in $Y$. Truncate both vertical groups by their
single short caps at absolute heights $a/2$.
Use the two midpoint equations selected by the
positive sign in (2). No midpoint solution is
possible at either $m$ end by ordinate comparison.
No sign tie is possible with genuine points by
the original-unit separation of $X,Y$ in §3
and the vertical gap. A sign tie at either cap
is also impossible because the limiting ordinate of $P$
is at least zero, that of $A$ at most zero, and
one inequality is strict there. The dot product
has a strictly positive limit.

The only ends giving counts are therefore the
two $A$ ends, since $P$ ends are too far away.
At an $A$ end, $P$ is at the opposite horizontal
position with $m$ tending to zero. The count at
the left $A$ end is $\sigma_{01;kl}$ and at the
right end it is $1-\sigma_{10;kl}$ by interchange
of the horizontal roles. This is again the substitution
rule, this time with $s=L,t=3a$. Boundary parity gives
$$
                   \sigma_{01;kl}+\sigma_{10;kl}=1 .
$$
Monotonicity forces $\sigma_{10;kl}=0$ for every
$k,l$, contradicting (3). This proves the reduction.

## VIII. The two opposite directions

Here $N$
is fixed but arbitrary, some petal is unpinched, and on one
sufficiently slowly diverging sequence of scales all surviving
petals are on **two opposite rays**, allowing rotation and
passage to subsequences. The hypothesis includes all excursions
on each compact subannulus of the scaled positive radii. A
surviving petal is one with tip tending to infinity. We need no
assumption about the relative growth of these tips or the
sectors below the tested bands. Under these hypotheses we
prove a contradiction.

Throughout, one can first take the local limits of the original
walls on every compact set, before choosing diverging test
scales. Use the aligned sequence of large **fixed** scales
$T_k\to\infty$ furnished by Part VII. Perturb each
$T_k$ by an arbitrarily small relative amount so every
positive rational multiple is regular in the original
limiting graphs. This does not affect any limiting
picture. Take original indices sufficiently late at each
successive scale, retaining the finite-scale limiting
graphs to any desired precision, including absolute
Hausdorff errors tending to zero up to $100T_k$ and
on all individual dyadic bands used below. These are
only finitely many compact-range requests at each step.
We state below all extra smallness requests depending
on those bands, and make them initially for every
possible choice from the finite lists of blocks and
thresholds. This preserves the discrete conclusions
on the very indices used in the argument.

Use Part IV §1 for the local
bisector degrees $E_{bc}$ and IV §2 for comparison of
approaching inputs, and Part V for the exclusion of
high approaches between opposite petals.

### 1. The two blocks and their ends

Each positive or negative ray contains a consecutive block of
petals. Pass to a subsequence fixing this assignment on
the chosen testing scales, orienting by one chosen
unpinched petal. Use arbitrary fixed compact ranges of
positive multiples in the limiting picture. At a late
actual index the degree values below continue through
the required compact ranges with slack, by the strict
exclusions in their definitions. Both blocks must occur. Without both,
the jump from above the upper to below the lower wall of an
unpinched petal cannot be made on going round the other walls
with the left input of the narrowing test, by the same
connector argument as Part IV §1. Indeed use a large
right input and a much smaller positive multiple for the left
inputs. Every other surviving petal has its two left positions
on the same side of the chosen one by angular order, hence
identical states $00$ or $11$, while every connector identifies
the states at its two ends by genuine continuation.

In physical bottom-to-top order on the right let the positive
walls be
$$
                  F_1,G_1,\ldots,F_m,G_m .
$$
Number the negative petals also bottom to top, using physical
ordinates. At the base
include the whole of every bounded petal in its connector.
The true connectors between the surviving excursions are then
of two types at high testing levels.
* the bottom and top through passages $X,Y$ between the two
  blocks, with right ends $F_1,G_m$ respectively,
* returns between the upper wall of a petal and the lower
  wall of the next one on the same side.

A through passage is truncated at the required large multiple
on each side. Use also $X,Y$ for their individual local walls.
These passages are separated in physical units on every
fixed compact range, meaning that the corresponding compact
limits are disjoint. Here is the argument which also applies
to any two right connectors separated in their right order
by an unpinched right petal $D$. Use its narrowing test
$E_D=E_{F_D,G_D}$ on sufficiently large fixed bands. The
two states on the two sides of $D$ are $00$ below and $11$
above by left-input monotonicity and narrowing. These states
are available throughout any fixed initial part of the two
connectors. To see this, use a right target at a large multiple, bring
the left input along the indicated wall down to the base
and over the bounded intervening pieces and out to any
fixed radius on the other wall. All middle targets remain
in the fixed horizontal bands with slack. A contact of the
two limiting passages would allow approaching inputs with
a change of both entries, impossible by Part IV §2,
since the right and middle pairs on $D$ are separated on
these fixed bands by unpinchedness. A negative unpinched
petal gives the reflected comparison. In particular this
proves separation of $X,Y$ whenever either side has an
unpinched petal. We require the actual separations to be
much greater than $\sqrt M$ on all the tested compact
multiples, by the slow choice.

### 2. A matrix for the opposite inputs

Use the horizontal bisector sign in physical coordinates as in
Part IV §1, with the two middle positions on $X,Y$
respectively. For a left end $A$ in the negative block and a
right end $P$ in the positive block the resulting bit is
independent of the chosen fixed positive sizes of the two
inputs, including either sign of their midpoint abscissa.
Use the two through passages in the test. Move the inputs
along their walls at the fixed multiples. In the limiting
model the bisectors stay vertical in a bounded band. The
through ends stay outside that band, and at a tie the long
input distance and the separation of $X,Y$ give the area
contradiction. All positions are horizontal in the scaled
limit, down to zero by bounding the radius of the lower
pieces by arbitrarily small positive multiples.

With midpoint on the right, the left input can be
carried down through its connector, keeping the right
one sufficiently large. Thus the two assignments from
the same negative return give one value. At a midpoint
on the left the same argument identifies the assignments
from each positive return. Write $L_{ij}$ for the matrix
of values in which the rows are the negative connectors in order,
the columns the positive connectors, numbered from zero,
with $X,Y$ the two extreme choices on either side. A
positive petal $j$ has its walls in columns $j-1,j$.
A negative petal $i$ has rows $i-1,i$.

This matrix is nondecreasing in each variable. To compare
the positive inputs use a midpoint on the right and
Part IV §1, and conversely for the negative ones.
For the two extreme negative inputs one may also carry
them through $X,Y$ to lower positive radii in the right
test. Thus
$$
      L_{XX}=0,\qquad L_{YY}=1,\qquad L_{XY}+L_{YX}=1
                                                               \tag{1}
$$
where the sum is ordinary. Indeed this is complementarity
of the two mixed inputs of the separated pair $X,Y$ and
monotonicity.

We record another consequence of translating the midpoint
from right to left. With opposite-block inputs, on the
right let one middle wall run on a through passage,
the other on a positive return. If the two passages
are separated, the two choices of wall of this return
give equal $E$ values. Indeed the sum modulo two on
the right is transported to zero at the negative
midpoint, where the return does not reach the bisector.
For each fixed positive or negative midpoint the two
targets have horizontal coordinates separated from zero,
so they are the same local tests. This does not assert
any such equality for two returns.

### 3. The held middle contact

Rotate by a half turn and relabel if necessary so an
unpinched petal $D$ is on the right. Keep $B$ at scaled
radius one on a positive wall $b\le F_D$. Let $j\ge D$
be a positive petal and $i$ any negative petal. For
$u$ a negative end and $p$ a positive wall of petal $j$
write $E_{bc}(u,p)$ with midpoint on the right. We claim
the parity identity
$$
   \sum_{u\in\{\text{walls of }i\}}
   \sum_{p=F_j,G_j}\ \sum_{c\ge G_j} E_{bc}(u,p)=0\pmod2 .
                                                               \tag{2}
$$
All the $c$ choices are separated from $b$ by $D$.
For $b=F_D$ or any other return wall we use the full
sum as written.

Move $A$ over the true high excursion of $i$ between
its two scaled radius $1/2$ ends. Use the entire high
excursion of $j$ between radius-one ends for $P$, and
the positive boundary passage from $P$ to $A$ via the top
through connector for $C$. Count in $P,C$ by the two
bisectors and positive sign of Part IV (1), requiring
also $(C-B)\cdot Jn>0$. The $A,P$ positions remain
separated by a fixed positive multiple of the testing
scale by Part V, using the transfer to arbitrary walls.
Use the scale halved if needed. No angle lift
condition is needed.

On $|A-B|=|P-B|$ the position $P$ has scaled radius
greater than two. Indeed the right-hand distance
would be at most $1+o(1)$ for $1\le|P|\le2$, whereas
the left one is at least $3/2-o(1)$ on $|A|\le4$
by the negative ray, and larger beyond. Thus a $P$
end cannot contribute. A $C$ end would put $A$ or $P$
on their perpendicular bisector. Further, if $C$
approaches $B$ even in scaled distance, it must
belong to one of the positive walls from $G_j$
upward. All negative positions near that radius
are on the opposite ray, the bounded connectors are
too small, and a visit on $F_j$ after $P$ would be
at a radius at least that of $P$. Every wall on
this list is separated from $b$ by much more than
$\sqrt M$ in physical units by §1. Hence the order
restriction is clopen on the two bisector equations,
and no sign tie is possible by genuine area. It
follows that the count is constant in $A$, using
ordinary interval coordinates for the varying
passage of $C$.

At each end $P$ is near scaled abscissa $5/2$,
on either of its walls, by the horizontal approximation
and $|P|\le2+|A|$. Positivity and order put $C$
between $B$ and $A+P-B$ on the bisector, hence
near abscissa one on the stated list of walls.
Conversely each such local band is in the
parameter passage whichever of the two choices
of $P$ occurs. For each $P,C$ assignment the count
is exactly $E_{bc}(u,p)$. Indeed in the local test
vary $P$, changing the extra target $|P|=5/2$
to $|B|=1$. The bisector through $B$ in the
horizontal model requires $2B_x=P_x-1/2$, so
linear interpolation on a slack box applies.
The order restriction gives the full selected
degree by Part IV §1, whose proof for the order
works equally with center $A$ on the negative ray
and $B,C,P$ on the positive ray. These endpoint
counts give (2).

Taking $b=X$ reduces the $c$ sum to the $Y$ term,
since all earlier walls in it are paired by the return
identity of §2. Consequently the rectangle difference
of $L$ across petal $i$ and petal $j$ vanishes modulo
two. Reflect vertically to obtain the same assertion for
$j\le D$, using the upper through wall held in place of
the lower one. A half-turn for the orientation of a
negative block simply transposes the matrix, changes
the end orders and complements the signs. Hence **every**
adjacent rectangle has even sum.

Together with monotonicity and (1) this implies the
matrix depends just on one variable. Indeed a column
change in one row must occur in every row at that
step and then all rows have that same threshold.
The alternative uses just the row variable. After
a possible half-turn we therefore have
$$
       L_{ij}=0\quad(j<D),\qquad L_{ij}=1\quad(j\ge D)
                                                               \tag{3}
$$
for a single positive petal $D$, now using that name
for the threshold.

The threshold must be unpinched. Otherwise
Part I gives agreement at all sufficiently high regular
**fixed** levels. Use their two approaching right inputs
at such a level near $T_k$, with the left input on
either $X$ or $Y$ at a smaller fixed multiple on the
positive shaft, identified with the two extreme rows.
Both entries switch by (3), contradicting
Part IV §2 and the fixed-band separation of the comparison
pairs. Here at each such high scale the comparison
excludes this switch for all sufficiently late actual
indices. Impose the exclusion initially for all finitely
many candidates. In particular we may continue to use (2)
with this new $D$.

Write $F=F_D,\ G=G_D$. Thus for **positive** inputs
at separated scaled levels, and any positive wall $A$
used on the left, we have
$$
           E_{XY}(A,F)=0,\qquad E_{XY}(A,G)=1 .              \tag{4}
$$
This follows first for $A=X,Y$ by the two genuine
connections and then for all intermediate walls by
monotonicity. The same assertions hold for left inputs
at arbitrary fixed bounded positions on the connectors
of positive walls, reached by the low motion in §1.
For $E_{FG}$ we have $00$ below $D$ and $11$ above,
including the two respective walls themselves. In
particular (4) and narrowing already exclude $D=1$
or $D=m$ by middle-wall monotonicity, though we
need not use this shortcut.

### 4. Resolving the transverse widths

This section uses physical lengths. We prove that on every
fixed band on the positive side the limiting walls from
$X$ through $F$ are in a single line, and those from $G$
through $Y$ in a second parallel line. The issue is that
the transverse widths can be arbitrarily small compared
with a diverging scale, and the walls need not have slope
bounds even on short intervals.

#### Choice of scales and coordinates

For large fixed $R$ let $W(R)$ be the least possible
maximum distance from a line on the union of the limiting
positive walls over $[R,4R]$. The infimum is attained
by compactness. Use only scales with regular endpoint
levels. For all sufficiently large $R$, $W(R)>0$.
Indeed the two unpinched positions on $D$ are
different at each regular level, but uniformly near
one ray in scaled units by TP D and E. A line taking
both positions on one circle must be nearly perpendicular
to that ray, impossible for positions on two widely
separated circles. The same argument gives a positive
lower bound for $W(R)$ on any compact interval of
sufficiently large scales, using compact separation
of the $D$ walls. At the initially chosen scales
$T=T_k$, $W(T)=o(T)$.

Work backwards through $T_j=2^{-j}T$, $j\ge0$.
Stop at the first $j$ with
$$
                  W(T_{j+1})\ge W(T_j)/4
$$

and put $R=T_{j+1}$. This stop exists and $R\to\infty$. If this failed, in stepping back to a fixed sufficiently
large dyadic range we would have $W(T_i)\le 4^{-i}W(T)$,
contradicting the compact lower bound. At all steps
through $j$ the relative widths tend uniformly to zero.

At the chosen stop we still have $W(R)=o(R)$.
To see this take a limiting picture on the scales
$T_j$. On its levels from one to four all the positive
walls are on the positive ray of $D$. Indeed their
width bound confines them to its line, and on each
such band only the branch containing $D$ is possible.
For the last assertion start with the positive block at
$T$ and work backwards on overlapping bands, with $D$
uniformly on a single ray up to vanishing relative errors
on each band. Each individual limiting wall is connected
over each band and stays away from the origin there.
Thus the branch assignment cannot change. The estimates
are uniform by the width bound, irrespective of the
number of bands.

Now apply Part VII §1 at this picture on the scales
$T_j$, using $D$ as marker. In particular all regular
positions on earlier levels coincide with that ray by
the no-meeting argument in that section. The entire
positive walls at those levels, including excursions,
are on the ray by the comparison with a separated wall
on it. This proves the asserted width bound even in
the last band, by compactness. It also proves positive
ray approximation down to arbitrary fixed positive
multiples below this last scale. This part of
Part VII §1 needs no minimizing choice of picture.

Put $w=W(R)$. In coordinates with $x$ along a
minimizing line on $[R,4R]$, the ordinates on the
whole band $[R,8R]$ obey
$$
                       |y-\lambda|\le Cw,\qquad
                           |\lambda|=o(R),                   \tag{5}
$$
where $\lambda$ is the ordinate of the minimizing line
and the origin is still the center. Orient the $x$ axis
out along the positive side. For the extension use
the minimizing line on $[2R,8R]$. On the overlap two
positions separated by at least $R$ are within $O(w)$
of both lines by the stopping condition, so their
directions differ by $O(w/R)$ and they remain within
$O(w)$ on these bands. The offset bound follows from
the ray approximation.

Use actual indices sufficiently late for (5) with
an enlarged constant and such that the least maximum
distance to any line on the **actual** first band is
at least $w/2$. Require also $M=o(w^2)$. These choices
can all be made initially, by Hausdorff convergence on
the fixed bands with regular ends, since a finite list
suffices at each step. The actual separations of the
two pairs $X,Y$ and $F,G$ in the positive block on
every tested range are kept much larger than $\sqrt M$,
by §1 and unpinchedness. Hence the local positive
degrees of (4) and the narrowing signs continue from
the initial scales across all the overlapping dyadic
bands to the scales now in use. Indeed one can take
two input positions in each overlap separated by
a fixed relative gap, their bisectors meeting the
same middle bands with slack. Within one band the
inputs move with such gaps as in §1, and no sign
tie is possible. No negative wall is required during
this continuation. The conclusions with a bounded
left input on a connector follow again by continuing
the left input down the wall in the last picture,
using the ray approximation on compact scaled ranges
and the small absolute scaled radii below them.

#### Good radial labels

Label each wall by the dimensionless quantity
$$
                   s=\sqrt{r^2-\lambda^2}/R .
$$
Here $r$ is its actual radius. At any such label in
the band its abscissa is
$$
      x=Rs+O((|\lambda|+w)w/R)=Rs+o(w).
$$
Write $x_0(s),f(s),g(s),y_0(s)$ for the normalized
ordinates $(y-\lambda)/w$ of $X,F,G,Y$, respectively.
They are uniformly bounded and in that order by polar
order. We use fixed compact subintervals of $(1,8)$.

At any two labels $s<t$ with $t-s$ bounded below,
the bisector in the $E$ test meets either of its
middle walls only at labels
$$
                 (s+t)/2+O((|\lambda|+w)w/R^2).
                                                               \tag{6}
$$
Indeed its normal has slope $O(w/R)$ and all four
ordinates differ by $O(w)$. At the bisector
equations the sign is the sign of the ordinate
discrepancy, since the horizontal coefficient of
the normal is positive.

Except for a set of labels of measure tending to
zero, every one of these four wall functions has
oscillation $o(1)$ in windows as in (6), with any
fixed implied constant. Here and below these assertions
are along the chosen sequence. To verify this use the
uniform holes corollary of L Part 6. If a set of labels
of measure bounded below had oscillation at least a
fixed $\epsilon>0$ on one graph, partition the abscissa
variable $Rs$ into intervals of length $w$. There is
one such interval with the bad proportion bounded below.
Translate horizontally by its start and vertically by
$\lambda$, and divide both coordinates by $w$. In the
new coordinates the graph is in a fixed horizontal band
and the abscissa differs uniformly by $o(1)$ from the
translated and rescaled label. Every bad label yields
a vertical interval of length $\epsilon$ within
horizontal error $o(1)$ of the actual graph, by continuity.
After passage to a subsequence a fixed subinterval of
length $\epsilon/4$ can be used for a positive proportion
of the translated labels, by partitioning the bounded
range of heights. Take the Hausdorff limit of the
closures of those labels in $[0,1]$. It has positive
measure by outer regularity. The product with the height
subinterval belongs to the local limiting image of the
curves after extraction, and has positive planar measure.
This is impossible since $M/w^2\to0$ and any such limit
is uniformly porous by L, hence has measure zero by
the density theorem. This proves the assertion, using
a diagonal choice as $\epsilon$ decreases. The same proof
applies to any prescribed windows of horizontal length
$o(w)$, and to the scale $\max(1,w)$ in place of $w$
for the physical oscillations.

#### The inequalities in a thin band

For fixed $s<t$ let $m_0=(s+t)/2$, away from the ends.
Whenever this midpoint is good, a value one for an $E$
test implies the sum of the two input ordinates is at
least the sum of the two nominal middle ordinates up to
$o(1)$ in normalized coordinates. A zero gives the
reverse inequality with the same allowance. Indeed the
unrestricted degree is one, and if all roots have the
same strict sign this determines the value. We may take
the good levels so that this holds for almost every
fixed $(s,t)$ along a subsequence, by summable exceptional
measures. We can use all fixed gaps $t-s>0$ by diagonal
selection.

Put
$$
                    d=g-f,\qquad h=y_0-x_0 .
$$
The two signs $E_{XY}(X,G)=1,\ E_{XY}(Y,F)=0$
when subtracted give $d(t)\ge h(s)-o(1)$.
The two narrowing signs $E_{FG}(F,G)=0,\ E_{FG}(G,F)=1$ similarly give
$d(t)\le d(s)+o(1)$. By order,
$$
       d(s)-o(1)\le h(s)-o(1)\le d(t)\le d(s)+o(1).
                                                               \tag{7}
$$
Here each relation holds along the sequence for almost
all $1<s<t<8$. Thus after a subsequence the two widths
converge in measure on compact subintervals to the same
constant $d_0\ge0$. For example integrate the absolute
differences in (7) on the triangle, use boundedness, and
take an accumulation value of the mean of $d$.
The same reasoning shows $f-x_0$ and $y_0-g$ converge
to zero in measure. The two narrowing signs now imply
for $z=(f+g)/2$
$$
                 z(s)+z(t)-2z((s+t)/2)\to0
$$
in measure, and hence in $L^1$ on the triangle.

After another subsequence $z$ tends in measure to an
affine function $z_0$ on $(1,8)$. For completeness,
the primitives of the bounded functions $z$ have a
uniformly convergent subsequence. Average the last
relation over $t\in(1,8)$, with either order allowed.
The result expresses $z(s)$ up to an $L^1$ error as
a difference of integrals of $z$ over intervals with
continuously varying endpoints. Thus it converges in
$L^1$ to a continuous function. Its midpoint relation
holds everywhere and makes it affine. In this argument
the functions may be extended by zero on the $o(1)$
loss at the ends of their label ranges.

In fact $d_0>0$. If it were zero, all four heights
would tend in measure to $z_0$. Take **any** sequence
of labels $s$ corresponding to radii in $[R,4R]$,
even exceptional labels. Use $t$ in $[5,6]$
chosen for good approximation at $t$ and at the
midpoint, with (6) valid at that midpoint. Such
choices exist since the excluded sets have vanishing
measure. The signs $E_{XY}(X,G)=1$ and
$E_{XY}(Y,F)=0$ would imply
$$
               x_0(s)\ge z_0(s)-o(1),\qquad
               y_0(s)\le z_0(s)+o(1).
$$
All walls in between satisfy the corresponding
two-sided estimate. Since $x=Rs+o(w)$ this puts
the whole first band within $o(w)$ of the line
$y=\lambda+wz_0(x/R)$, contrary to the choice of
the actual band in (5).

#### What the estimates say about the original limiting walls

For any left input $A$ fixed in a compact portion
of a lower connector on the right and right input
$P$ on $G$ at a good label $t\in[5,6]$, compare
the two signs
$$
                     E_{XY}(A,G)=1,\qquad E_{FG}(A,G)=0 .
$$
For $A$ in an upper connector use instead
$$
                     E_{XY}(A,F)=0,\qquad E_{FG}(A,F)=1 .
$$
Here a connector at or below the one containing $F$
is called lower, one at or above the one containing
$G$ upper. We may take any approaching sequence
of actual positions with the indicated bounded limit.
All these signs follow from (4) and §1.

For precision in these applications put $w_1=\max(1,w)$.
With $A=(a,h_A)$, middle abscissas now localize, up
to $o(w_1)$, at
$$
      \xi=\frac{a+Rt}{2} -
                   \frac{(\lambda-h_A)^2}{2(Rt-a)} .
$$
Indeed this is the bisector abscissa at height $\lambda$
for $A$ and $(Rt,\lambda)$. The actual endpoint change in
$x$ is $o(w)$ and the $O(w)$ errors in ordinates in the
bisector formula incur $o(w_1)$ since $|\lambda|=o(R)$.
Thus the good-window argument applies at $\xi/R$,
using $w_1$ for its error scale. For any fixed $A$
one can choose $t$ so the nominal ordinates at $t$
and $\xi/R$ also have the convergence just proved,
since $t\mapsto\xi/R$ has derivative near $1/2$
on that interval. Its difference from $t/2$ is $o(1)$.

The two opposed tests therefore give, in physical
coordinates, for lower and upper positions respectively,
$$
 \begin{aligned}
 h_A&=\lambda+w(z_0(0)-d_0/2)+o(w_1),\\
 h_A&=\lambda+w(z_0(0)+d_0/2)+o(w_1).
 \end{aligned}                                               \tag{8}
$$
Indeed both middle sums have nominal ordinate
$2\lambda+2wz_0(t/2)+o(w_1)$, and the limit is affine.
A bounded position of each kind exists, for example
on the two walls of $D$ near the unit circle.
Subtracting proves $w$ is bounded, as $d_0>0$.
Then $\lambda$ is bounded as well. Take limits of
both and of the chosen axes. Since $A$ was arbitrary,
(8) puts **every** finite limiting position of the
lower positive walls on one line and every such upper
position on the other. The same holds throughout their
connectors. The two lines are distinct. If they coincided,
at any radius above one the two $D$ positions on
the positive ray side would agree, contrary to
unpinchedness. More explicitly each line has distance
at most one from the origin by the unit positions,
and each positive wall is confined to the positive
abscissa branch for $r>1$ by connectedness and the
large-scale direction. For this last use of
the direction, recall that the actual positions were
chosen to have absolute errors tending to zero from
their own limiting graphs on the entire ranges to
$100T_k$. A negative branch in the final limiting
frame would contradict the positive branch of the
actual wall on $[R,4R]$ in frames tending to it.
This proves the assertion.

### 5. A reciprocal identity at the two lines

For any lower walls $a,b$ and upper walls $p,c$ on the
positive side, we now have
$$
                      E_{bc}(a,p)+E_{ap}(c,b)=1 .             \tag{9}
$$
The sum is ordinary. We give the details since anisotropic
limits alone would not justify this identity.

Work on the **original** fixed limiting lines of §4.
Their spacing is some $v>0$. All the indicated middle
pairs are separated on compact bands by $D$. Take a
large abscissa $t$ comparable to $T_k$. On the bands
needed around that abscissa the actual walls approximate
these lines with absolute errors tending to zero, by
the choice of indices in §1. We may evaluate $E_{bc}$
on inputs near abscissas $t-u/2,t+u/2$ for
$v\le u\le t/4$. Indeed use bands wide enough to contain
the two middle intersections in the limiting parallel-line
model, at
$$
                t+v^2/(2u),\qquad t-v^2/(2u)
$$
respectively. The inputs remain in order horizontally,
the two middle crossings have degree one, and the
sign cannot tie since the two diagonals are bounded
below in physical units. This connects the earlier
value at a fixed relative gap on the **initial**
aligned scales to the value at $u=v$. One may prescribe
either the radial labels of the model positions or their
abscissas with ordinary degree on a slack box, since near
these positions on the actual graphs the abscissas
at matching radial labels have uniformly vanishing
absolute errors, by the parallel-line approximation.
The second test of (9) has the
same description after interchanging the two lines
for the inputs.

At $u=v$ use four variable contacts $A,B,P,C$
on $a,b,p,c$ in small independent boxes about the
four corners of this square. Put $S=A+P-B-C$.
Use the equations
$$
       (P-A)\cdot(C-B)=0,\qquad S_x=0 ,
$$
with the sign $S_y>0$. They compute the same
answer as the two bisectors, since we may change
$S\cdot(P-A)=0$ to $S_x=0$ by interpolating the
normal toward the positive horizontal. The perpendicular
test remains. At a sign tie in this homotopy we would
have $S=0$, impossible, and on the limiting parallel
lines $S_y$ vanishes identically, so the model solutions
do not move. One may use $S_y$ throughout since it
has the required sign on the original equations.

The two auxiliary prescriptions for the inputs can
be the sum of their abscissas equal to $2t$ and
$x_P-x_A=v$. On $S_x=0$ the first is also the
corresponding sum for $B,C$. Replace $x_P-x_A-v$
by $v-(x_B-x_C)$ by linear interpolation.
At a limiting solution the two gaps are positive
with product $v^2$ by perpendicularity, so the
two residuals have the same sign and the square
remains the sole solution. These changes are
legitimate by the strict box and tie exclusions.
The new prescriptions give the other test in (9),
with the complementary sign since its displacement
is $-S$. The unrestricted degree is odd by the
simple square equations, proving (9).

### 6. The final parity

Hold $b=F$ in (2) and take any $j>D$. Sum over
all negative petals $i$. Then their consecutive endpoints
cancel via the genuine negative returns, leaving
the rows $X,Y$. This uses only a right midpoint
and the local $E_{F,c}$ with separated middle walls.
Take the remaining left inputs to the right $X,Y$
walls through the corresponding two passages.
All terms $E_{F,c}(Y,p)$ with $p=F_j,G_j$ are one since
the two inputs are on the upper line whereas just
one middle contact is there. Use the fixed large
horizontal bands and the strict ordinate difference,
or §4 at any fixed such band. These terms cancel
in pairs. In the remaining terms apply (9) to obtain
$$
            E_{F,c}(X,p)=1-E_{X,p}(c,F).
$$
For this last test, the choices of $c$ from $G_j$
up through the wall just below $Y$ pair off because
they are now **left** inputs on the same successive
returns, and can be carried through their bounded
connectors with right input $F$ sufficiently far out.
Thus (2) becomes
$$
               E_{X,F_j}(Y,F)=E_{X,G_j}(Y,F)
                                      \qquad (j>D).           \tag{10}
$$
In the same expression the two choices $G_j,F_{j+1}$
are equal, now by the middle-return identity of §2. To see this,
use the $X$ through passage, the indicated upper
return separated from it by $D$, and the left
input on the opposite end of $Y$.

Starting at $G$ and ending at $Y$ therefore gives
$$
                    E_{X,G}(Y,F)=E_{X,Y}(Y,F).
$$
The left side is one by decreasing the lower middle
wall in $E_{F,G}(Y,F)=1$. The right side is zero
by (4). This proves the two-direction assertion and finishes
the theorem.
