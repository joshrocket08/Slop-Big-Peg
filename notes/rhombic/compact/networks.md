# Weak Rhombic Big Peg for compact finite graph limits

[Weak rhombic Big Peg](../README.md) · Compact limits · Research draft

**Theorem.** Suppose Jordan curves $\Gamma_j$ surround a fixed open disk and converge in Hausdorff distance to a compact finite plane graph $G$. Then
$$
                    \liminf_j M(\Gamma_j)>0 ,
$$
where $M$ is the supremum of areas of rhombi with four distinct vertices on the indicated set. No order on the curve or containment of the sides is required.

The edges of $G$ can be arbitrary Jordan arcs. They need not be rectifiable. There is no bound on how often the approximating curves traverse an edge. The finiteness here is topological. The [branching argument](branching.md) also allows infinitely many branches, even dense branching, when the limit has finite length and contains only finitely many simple circuits. For example a sequence converging to two circles touching at a point, with arbitrarily rough deformations of their edges that preserve the graph embedding, is covered as long as the curves surround a fixed disk.

In particular this excludes **every compact definable limit** in a fixed o-minimal expansion of the real field. Indeed a collapse, meaning $M(\Gamma_j)\to0$, has a limit of empty interior by the [empty interior theorem](limits.md). Such a compact connected definable set is a finite graph or a point by cell decomposition, and a point is excluded by the disk. The definable facts used for this corollary include [one-variable monotonicity, cell decomposition and definable choice](https://maths.anu.edu.au/files/CMAProc43_Loi1.pdf).

**Uniform consequence.** In any fixed definable family of Jordan boundaries enclosing an open disk of radius $\rho$ and with diameter at most $K\rho$, there is a lower bound $c\rho^2$ with $c>0$ depending only on the family and $K$. For example, with this diameter bound, the boundary can consist of pieces of algebraic curves of bounded total degree, with no restriction on degenerating angles, width of passages, or curvature. For semialgebraic families the [arbitrary-diameter proof](../families/algebraic.md) removes the diameter hypothesis. For straight sides see the [polygon route in Parts I–II](../families/algebraic.md#tails).

For the consequence, translate the disk center to zero and scale to $\rho=1$, including these choices in the parameters. Failure for a definable family would give, by definable choice, a definable one-parameter family with $M<\epsilon$ for arbitrarily small positive $\epsilon$. Here the test on $M$ is definable by quantifying four positions, and one can take the family over a whole interval $0<\epsilon<\epsilon_0$. Its Hausdorff limit is definable. Indeed the distance to each fixed point has a limit by definable monotonicity, with convergence uniform on the containing compact ball by the common Lipschitz bound. The zero set of the limit is definable by the limit condition and is exactly the Hausdorff limit. Apply the theorem.

The algebraic example also follows directly. Normalize coefficients in a polynomial of bounded degree vanishing on each boundary, using the product of the defining polynomials for different pieces. Pass to a convergent coefficient sequence with nonzero limiting polynomial. Every Hausdorff limit is connected and contained in its zero set in the compact ball, a finite semialgebraic graph with possible isolated points. A compact connected subset of that graph is semialgebraic, since on each open edge it can only use intervals from the ends unless contained in a single edge.

## Proof guide

Suppose a sequence as in the theorem collapses, passing to a subsequence if necessary. The proof uses [Chapter X](../../rhombic-big-peg.md#ch-x) for the ordinary cyclic degree and the three-ray obstruction, and [Y §3](../../rhombic-big-peg.md#s-y-03) for a local smooth calculation. The graph theorem itself does not use the empty interior theorem.

1. [A graph inside each arc](#rough-arcs) shows that every open subarc traversed in the limit contains a Lipschitz graph. This uses midpoint crossings, reflection and a three-pass degree calculation.
2. [Families of rhombi](#rough-families) bounds the dimension of the set of placements, apart from explicit families. For a two-dimensional family we obtain a genuine chart of centers and use averaging to recover smoothness on one open patch.
3. [The cut and transfer](#rough-transfer) constructs a scalar equation on the finite graph. The degree starts on a simple circuit and survives the restoration of the excursions of the original curves. At a small positive cutoff on the two half-diagonals we identify the connected intervals of possible lengths for a fixed center and orientation. This treats all reflection axes simultaneously. A generic scalar on the quotient has a zero-dimensional zero set outside the remaining explicit families. We use a sequence of cutoffs to prevent a component of roots starting on the circuit from reaching a degeneracy.

Sections are numbered within each part. Throughout, a placement is ordered $A,B,P,C$, with opposite pairs $A,P$ and $B,C$. We work with positive orientation when a choice is necessary. Graph positions and their plane images are distinguished explicitly when working with a lifted graph.

<a id="rough-arcs" name="rough-arcs"></a>

## I. A Lipschitz graph in every limiting Jordan arc

Suppose the largest inscribed rhombus areas of Jordan curves tend
to zero. Let $\gamma$ be a nontrivial Jordan arc which is the
Hausdorff limit of subpaths of these curves.

**Theorem.** Every open subarc of $\gamma$ contains a nontrivial
subarc which is a Lipschitz graph over a straight line.

Sections 1–4 first prove the continuous graph version. The
last section excludes the obstruction to a Lipschitz graph by
looking at record maxima and minima in that graph.

We can test any finite list of subarcs in disjoint parameter
intervals by ordinary degree. Indeed on the approximating path
use the parameter of the arc extended continuously to a surrounding
disk, for example by Tietze extension. Each point of the path is
uniformly close to the arc at its extended parameter by compactness.
The range approaches the whole parameter interval. Reverse if
needed and trim successive traversals at the ends of the desired
intervals. Even if a traversal backtracks, a product degree
on a parameter box with no boundary zeros is preserved by composing
with such traversals. Interpolate the parameters to linear ones
fixing ends and then use the small plane errors. The same argument
works with repeated intervals when a positive-area test separates
the contacts.

### 1. A midpoint test

Choose disjoint compact contact subintervals $I_A,I_P$ and a
point $M$ of the arc outside them. A midpoint chart means that
$$
                   A+P-2M
$$
has nonzero degree on $I_A\times I_P$, with no boundary zeros.
We identify an interval with its image on the arc when convenient.
If the unit directions of $P-A$ throughout this box are within
$\delta$ of $e$, then on some open subarc about $M$, all ordered
chords $Y-X$ satisfy
$$
                  (Y-X)\cdot e\ge-\delta |Y-X|                  \tag{1}
$$
after reversing $e$ if needed.

Indeed use a small subarc where the center degree persists at
every midpoint of two of its points. If ordered pairs with both
strict opposite signs beyond the error exist, join their parameter
pairs by a segment inside the open triangle of ordered distinct
pairs $B,C$. Thicken the segment to a narrow rectangle. The third
test $(P-A)\cdot(C-B)$ has opposite strict signs on its two end
faces. Use signed distance from the segment line as the fourth
test. Together with $A+P-B-C$ this gives nonzero degree by
interpolating the third test to an affine longitudinal function
and using the midpoint degree. Pull this restricted test back
by the four traversal parameters, keeping the fourth test in
those parameters. The degree is unchanged, since each traversal
has degree one in the interior of its parameter interval.
Equivalently interpolate the traversals to linear ones using
the preimage of the rectangle as a moving open condition. The
true plane errors tend uniformly to zero on this preimage, so
nonzero degree gives a true rhombus. The rectangle keeps $B,C$
uniformly separated even with backtracking.

### 2. One-sided translates

Use a local topological disk straightening the arc into an interval,
with complementary sides called positive and negative. Such disks
exist by the planar Jordan arc theorem. If nonzero translates of
a fixed open arc segment by vectors $v_i\to0$ lie in the closure
of the positive side, a smaller subarc is a graph over a line.

In fact take a smaller straightening disk with compact closure
meeting the arc only inside the translated segment's original
parameter interval. Translation by $-v_i$ takes its negative
half into the negative side of the original disk for large $i$.
The translated half misses the arc and contains the translate of
a fixed interior point. Consequently translation by $v_i$ takes
positive points in a still smaller compact neighborhood to positive
points. They cannot hit the arc either by openness. Restrict to
a small Euclidean ball in this last neighborhood and pass to
$v_i/|v_i|\to v$. Iteration of the two inclusions and closure show
that closed positive-side points can move along $v$ and closed
negative-side points along $-v$ within this ball. Two arc points
on a line parallel to $v$ thus have the entire intervening segment
on the arc. Either there is a straight segment or the projection
normal to $v$ is injective on a smaller subarc, as desired.

### 3. Reflections and stable intersections

Suppose now that no subarc is a graph. Near an arithmetic triple
$A_0,M_0,P_0$ of distinct interior arc points with $A_0+P_0=2M_0$,
use three disjoint small parameter intervals and a straightening
disk about $P_0$. Consider the side of
$$
                           2M-A                              \tag{2}
$$
relative to the arc there. A change of strict sides with $M$
fixed and $A$ varying gives a midpoint chart there by ordinary
intersection degree. Use a subpath with endpoints on opposite
sides and a longer crossing arc at $P_0$ covering all its possible
intersections. In straightened coordinates the degree modulo two
is just the crossing of an interval by the second coordinate.

Thus if there are no charts in the three chosen neighborhoods,
(2) lies locally on one fixed closed side even as $M$ varies.
Indeed if some $A$ gives a strict side at $M_0$, it witnesses
that sign for all nearby $M$, and there is no crossing as $A$
varies. Otherwise a whole subarc reflects onto the arc at $P_0$.
For nearby $M\ne M_0$ these reflected images are translates by
$2(M-M_0)$ and each is on a single closed side. Take a sequence
with a common side and use §2, a contradiction.

There must be a midpoint chart in every open subarc with the
directions of $P-A$ confined to an arbitrarily narrow cone.
Otherwise apply the preceding argument on sufficiently small
neighborhoods of each distinct triple to ensure that cone bound.
Work on an inner interval with all reflections in a straightening
disk. For $M\ne A$ the preceding argument gives a locally fixed
weak side for (2), with strict witnesses arbitrarily nearby.
Hence the sign is constant separately on the two open parameter
triangles. They agree. Take an interior local maximum of a
linear functional by using a normal to the chord of a nonstraight
subarc. Nearby strictly lower points exist on both sides of the
maximum since no straight subinterval exists. Both reflections
are in the same small open half-disk on the outside of the
support line.

Call the common sign positive. No local chord can have a gap
on the positive side. Indeed close such a gap by its intervening
arc. The small Jordan region is free of the remaining arc, since
its other ends lie outside and the arc cannot enter across the
boundary. The region is on the positive side by the gap. At an
arc point farthest from the gap line, reflecting nearby points
in that point lands on the negative side, impossible. Thus the
closure of the negative side is locally convex, by trimming any
offending segment to a chord gap. This gives a convex boundary
subarc and hence a graph.

### 4. A second direction

Take a chart as above with $\delta=1/100$ and restrict to the
open subarc where (1) holds. Choose a direction $d$ at angle
between $50^\circ$ and $60^\circ$ to $e$, and use plane coordinates
$z,t$ along $d,Jd$. On every level of $t$ the order of positions
is strictly increasing in $z$ by (1).

We can take $d$ such that on every compact subinterval with rational
end parameters the maximum and minimum of $t$ are unique. For each
interval use the convex hull of its image. Only countably many
directions have a nontrivial support segment, since the relative
interiors of the segments are disjoint open intervals on its
boundary. The hull has interior by nonstraightness.

There is no interval of monotonicity of $t$ by the no-graph
assumption and absence of straight segments. Choose a compact
interval with the global minimum at the beginning and maximum
at the end, both attained uniquely. This is possible by first
choosing a rising pair, trimming to the first visit to the upper
level and last previous visit to the lower. Take an ordered
interior pair $s_1<s_2$ maximizing the positive drop
$t(s_1)-t(s_2)$. Write $b=t(s_1)$ and $a=t(s_2)$. Take the
last earlier visit $s_0$ to $a$ before $s_1$ and the first visit
$s_3$ to $b$ after $s_2$. The maximum $b$ on $[s_0,s_2]$ is
attained only at $s_1$ by maximal drop and the rational-interval
property. Likewise $a$ is attained only at $s_2$ on $[s_1,s_3]$.

Let $A,M,P$ vary on the three successive parameter intervals
between $s_0,s_1,s_2,s_3$. Shorten the middle interval slightly
at each end. The three tests
$$
          t_A=t_M=t_P,\qquad z_A+z_P=2z_M                    \tag{2a}
$$
have odd mod-two degree. Indeed with the first two equations
imposed the last difference is positive on the first end of the
shortened interval and negative on the other, by compactness.
At $s_1$ the first two positions would coincide and the third
would have larger $z$. At $s_2$ the last two would coincide
and the first have smaller $z$. The two level equations have
strict opposite endpoint signs on the first and last intervals,
respectively. Interpolate the last test to a function of the
middle parameter alone, then use the two level tests.

At every root $P-A$ is a positive multiple of $d$. If no midpoint
chart exists nearby in directions within $1/100$ of $d$, the
reflection (2) lies locally on a single closed side of the arc
at $P$, by §3. This contradicts the odd degree. For detail, use
one straightening homeomorphism on a neighborhood of the compact
arc, with the $P$ arc straightened to a horizontal interval.
The level equations and last difference in (2a) are equivalent
by a linear change to the vector equation $2M-A=P$ together
with $t_A-t_P=0$. On the compact zero set, the two possible
side prescriptions are relatively open and disjoint, since no
open rectangle of $A,M$ can have every reflection on the arc
by §2. They are therefore compact. Use disjoint neighborhoods
of these two sets inside the parameter box, small enough that
the indicated weak side holds in each. In the vector equation
push $P$ slightly to the opposite strict side in straightened
coordinates, by a continuous amount positive at every old zero
and zero outside the neighborhoods. At points where this amount
is positive the vector equation is impossible, and elsewhere
there were no zeros. The perturbation fixes the boundary,
contradicting degree.

We have obtained a second chart, with center in the first tested
subarc and direction close to $d$. On a smaller subarc both
inequalities (1) hold, for $e$ and either $d$ or $-d$. Their
intersection confines all oriented chords to a cone of angle
strictly less than $\pi$. Projection onto its axis thus gives
a Lipschitz graph, contrary to the assumption. This proves the
continuous graph version.

### 5. Upgrading a continuous graph

In coordinates where a subarc is the graph $y=f(x)$, suppose
there is no Lipschitz graph subarc in any coordinates. On each
interval the secant slopes of $f$ are then unbounded in both
directions. Indeed a one-sided bound would confine all ordered
chords to a cone of aperture strictly below $\pi$, giving a
Lipschitz graph in rotated coordinates. In particular there
is no monotone interval.

For $h>0$ with both arguments in the graph interval put
$$
           D(x,h)=f(x-h)+f(x+h)-2f(x).
$$
For fixed $x$ this cannot take opposite strict signs on a compact
interval $[a,b]$ of $h$ on which either $f(x-h)-f(x)$ or
$f(x+h)-f(x)$ stays strictly of one sign.

Indeed if it does, shorten $[a,b]$ so the opposite signs occur
at the ends. Use $A$ at $x-h$ and $P$ at a variable abscissa in
a slightly enlarged version of $[x+a,x+b]$. The two midpoint
tests at $(x,f(x))$ have nonzero degree. Solve the horizontal
one uniquely, leaving $D(x,h)$ with opposite endpoint signs.
At every solution the vertical component of $P-A$ has one
strict sign bounded away from zero. Both properties persist
at nearby centers by compactness. For $B,C$ very near the
center, ordered with increasing abscissa, choose chords of
arbitrarily large positive and negative slopes. The third test
of §1 has opposite signs on those pairs at every solution of
the midpoint tests. This suffices for exactly the rectangle
argument of §1, since the sign is needed only on the zeros of
the other equations. The resulting rhombus contradicts collapse.

#### A level cannot cross just once locally

Suppose for some $p$ the values immediately to the left are
strictly below $f(p)$, and those to the right strictly above,
say on $[p-r,p+r]$. Reflect the vertical coordinate for the
opposite case. There are $x_i\uparrow p$ from the left, each a
local maximum strictly exceeding all earlier values on $[p-r,x_i)$.
Indeed choose a descending pair tending to $p$ from the left and
take the first maximum up to the latter member of the pair. These
positions tend to $p$ by strict separation on compact intervals
away from $p$. At $x_i$ we have $D(x_i,h)<0$ for small positive
$h$. The strict left inequality and the preceding sign rule give
$D(x_i,h)\le0$ all the way to $h=r/2$ for large $i$.

From the right take last minima $p+\delta_i\downarrow p$ strictly
below all later values up to $p+r$. Similarly
$D(p+\delta_i,h)\ge0$ for $0<h\le r/2$. On passing to the
limit in both inequalities,
$$
                         D(p,h)=0\qquad(0<h\le r/2).
$$
Substitute this symmetry back in the right-hand inequality.
For $r/8\le h\le r/4$ and all sufficiently large $i$ it gives
$$
          f(p+h+\delta_i)-f(p+h-\delta_i)
                    \ge 2(f(p+\delta_i)-f(p))>0.
$$
Iteration in steps of $2\delta_i$ and continuity make $f$
nondecreasing on that interval, a contradiction.

#### One-sidedness at every nonhorizontal arithmetic triple

Suppose $D(p,h_0)=0$ and $f(p+h_0)\ne f(p)$. In a small open
rectangle about $(p,h_0)$ the latter difference stays strictly
of one sign. For each fixed first coordinate the sign rule
therefore gives a single weak sign for $D$ throughout the vertical
interval. We claim this sign is fixed locally even as the first
coordinate varies.

If $D(p,h)$ has any strict value near $h_0$, use it as a witness
for all nearby first coordinates. Otherwise $D(p,h)=0$ throughout
some interval about $h_0$. On a smaller interval and for small
$\delta\ne0$ this implies
$$
 D(p+\delta,h)=f(p+h+\delta)-f(p+h-\delta)
                          -2(f(p+\delta)-f(p)).
$$
The difference of the first two terms takes both strict signs
as $h$ varies in the smaller interval, for every sufficiently
small nonzero $\delta$. Otherwise iterate a sequence of one-sided
increment inequalities as above to get a monotone interval.
Hence $f(p+\delta)\ne f(p)$, and the weak sign of $D(p+\delta,h)$
must be the opposite of that increment at $p$. By the preceding
no-single-crossing result these increments have the same sign on
both sides of $p$. This proves the claim, including arbitrarily
nearby strict witnesses.

Now repeat the three-pass construction of §4 with $e$ horizontal
and the order of increasing abscissas. Every triple in (2a) is
nonhorizontal. The new one-sidedness statement applies, since
for the vector equation $A+P=2M$ the horizontal equation first
fixes $x_A=x_M-h,\ x_P=x_M+h$ and the vertical equation is
then precisely $D(x_M,h)=0$. As in §4 the compact zero set
splits into disjoint compact sets of the two weak signs, using
the strict witnesses. Perturb the vertical equation slightly
in the indicated sign near each, leaving the horizontal equation
unchanged. This removes every root without changing the boundary,
again contradicting odd degree. This proves the theorem.

<a id="rough-families" name="rough-families"></a>

## II. The two-dimensional families on a finite graph

Suppose a sequence of Jordan curves has supremal inscribed
rhombus area tending to zero. Let $G$ be a finite plane graph
whose edges are Jordan arcs. Suppose every open edge is traversed
in the limit, meaning each compact inner subarc can be approached
in Hausdorff distance by actual subpaths. A finite graph Hausdorff
limit satisfies this after finitely many subdivisions, as explained
below.

**Theorem.** The space of positive-area placements of rhombi
$A,B,P,C$ on $G$ is covered by the following countable list.

1. **Mirrors.** Two opposite slots lie on open straight pieces of
   the same line, so the other two are reflected in this line.
2. **Parallel assignments.** The four slots are on parallel open
   straight pieces with unequal levels for both opposite pairs.
3. **Conic assignments.** In one translated and rotated frame the
   open support pieces obey
   $$
        2xy=q\quad(A,P),\qquad x^2-y^2=p\quad(B,C).
   $$
   A pair at level zero uses the two different lines of that conic.
4. Countably many compact sets of covering dimension at most one.

Here a support piece is an open edge interval, and the sets in
1–3 can be taken relatively open in the positive placement space.
Order on the graph is unrestricted. In particular the residual
space after removing those open sets is relatively closed and has
covering dimension at most one. No smoothness or rectifiability
of the graph is assumed.

We use Part I and the smooth calculation of Y §3. The key point below is finding an
actual continuous center chart without assuming that a projection
has a continuous section.

### 1. Locating relevant rectangles

For a compact finite graph limit one may first approximate the
parametrized curves uniformly by graph walks. Sample each curve
finely, choose close graph points and connect successive ones by
short graph paths. Use any fixed interval coordinates on the
edges for the intrinsic metric. Shortness in that metric follows
by uniform continuity of the inverse embedding. A closed walk
approaches any edge from its two ends, unless the whole walk
stays in that edge. Passing to a subsequence, take limits of
the maximal reaches from each end. Their union covers the edge,
and any compact inner interval of either reach is traversed by
trimming between the two ends. In the exceptional single-edge
case trim between the attained extrema. Thus after subdivision
at finitely many reach endpoints we have the asserted property.

Partition $G$ into vertices, maximal open straight or nonlinear
rectangular hyperbola subarcs in the edges, and the remaining
relatively closed subsets of the edges. The open subarcs are
disjoint by uniqueness of their supporting line or irreducible
conic, hence countable. Use one specified piece of this partition
per slot. All these products and their positive placement sets
are countable unions of compact sets. If an opposite pair uses
straight pieces on the same line, this entire assignment is a
mirror. Otherwise both projections to the two opposite pairs
have totally disconnected fibers. For example with $A,P$ fixed,
$B$ is on their perpendicular bisector and determines $C$.
A nontrivial connected subset of this fiber would give straight
intervals on the same line for both $B,C$. Such intervals cannot
lie in a remaining closed piece of an edge.

We use two simple dimension facts. A compact set $K$ with
totally disconnected fibers under a continuous projection to
a planar parameter pair has dimension at most one if its image
has empty interior. Indeed for any finite open cover of $K$
each fiber has a disjoint finite clopen refinement there,
extending to disjoint open subsets that cover the inverse
image of a neighborhood. Refine this cover in the image by
open sets of multiplicity at most two. One can take a fine
square grid with vertices missing the image, using interiors
of squares and thin edge neighborhoods disjoint from one
another on the image. Pull back and split using the disjoint
sets above. This gives the required refinement.

Second, by the [countable closed sum theorem for separable metric spaces](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/engelking.pdf) (Engelking, Theorems 1.5.3 and 1.7.7), a compact $K$ of dimension greater than one contains
a nonempty compact subset $K_0$ on which every nonempty relatively
open part has dimension greater than one. Remove all relatively
open subsets of $K$ with closure of dimension at most one.
A countable subfamily suffices. The remainder is nonempty by
the sum theorem, and if any part of it had a nonempty relatively
open subset of dimension at most one, taking a smaller closed
neighborhood there and combining it with the countably many
removed closures gives the same contradiction.

Consequently, if a compact subset of our nonmirror piece has
dimension greater than one, take such a $K_0$. The projection of
each nonempty relatively open subset onto **either** opposite
parameter pair contains an open rectangle. Indeed take a compact
relative neighborhood therein and apply the first fact in edge
parameters. This excludes vertex slots. We may successively
restrict to nonempty relatively open portions with each of the
four slots on a Lipschitz graph, by the rectangle property and
Part I. Each remaining closed piece of an edge used
this way contains the chosen interval, and in it there is no
straight or conic subarc. Shrink to compact subarcs of the
Lipschitz graphs with relative interior still meeting $K_0$.
Use arclength parameters $(s,t)$ for $A,P$ and $(u,v)$ for $B,C$.

If one opposite pair uses parallel straight supports, its centers
are in a line. The rectangle in the other projection implies that
these other supports are parallel lines as well, by independently
varying each point. Thus the original assignment is covered by
case 2. Otherwise each open opposite rectangle has a midpoint
image containing a nonempty open plane set. Indeed there are nonparallel chords, hence independent tangents on a set of positive product measure by integrating the two arclength derivatives and taking determinants. An invertible derivative at a single point
gives interior by local degree on a small disk.

### 2. A full-measure set of regular centers

On the compact arc products both midpoint maps are Lipschitz.
For almost every center all preimages under both maps are
interior parameter pairs, the four arclength derivatives are
unit vectors at their Lebesgue points and both opposite tangent
pairs are independent. This follows from the area formula
applied to the critical sets, and preservation of null sets by
Lipschitz maps in equal dimensions. Each fiber there is finite
by compactness, since an invertible derivative isolates a
preimage and gives a positive local lower bound on the ratio
of image distance to distance from that point.

We also claim that at almost every center and every rhombus
over it the tangent at each contact has **nonzero** dot product
with both incident sides. Here and below we consider only
positive-area placements.

For example suppose $p'$ is the unit tangent at $P$ and
$(P-B)\cdot p'=0$. Work initially in $(s,t)$ with independent
opposite tangent vectors $a,p'$ at $A,P$. For fixed $t$ write
$n=Jp'$. Equality of the side lengths gives
$$
             B=P+\lambda n,\qquad
             \lambda=\frac{|A-P|^2}{2(A-P)\cdot n}.             \tag{1}
$$
The denominator cannot vanish at such a placement. For almost
every $t$ the normal line at $P$ has zero length of intersection
with the $B$ arc. Indeed only countably many lines carry positive
length of that arc. For each such line almost every parameter
of $P$ lying on it has tangent along it, by differentiation at
accumulation points. Thus the allowable $\lambda$ in (1) are a
one-dimensional null set. Their preimage at points of nonzero
$s$ derivative is null. For this last assertion one can split
the points into countably many pieces with a common local lower
Lipschitz bound, a common radius of validity and diameter smaller
than that radius. The inverse on each image is Lipschitz. By (1)
and Fubini it remains only to address
$$
                          (A-B)\cdot a=0                       \tag{2}
$$
simultaneously with the first normal condition.

Remove the countably many possible fixed $B$ equal to centers
of circles carrying positive length of the $A$ arc. These cost a
null set of centers $m$ since $2m=B+C$ and the $C$ arc has area
zero. They also cost a null subset of the regular $(s,t)$ by
the local lower bound argument just used. For the remaining
pairs, the normal conditions mean that the circle centered at
$B$ through $A,P$ is tangent to both arcs. Thus
$$
            \arg a+\arg p'\equiv 2\arg(A-P)\pmod\pi .
$$
If this remaining event has positive planar measure, two distinct
parameters of $P$, giving $P_1,P_2$, have a common positive-measure
set of $s$ in the event, by Fubini applied to pairs of $t$'s.
Subtracting their angle equations puts all these $A$ on finitely
many circles or lines through $P_1,P_2$, by the fixed subtended
angle. At almost every such parameter the tangent follows that
circle or line. A line is impossible by (1)–(2), since $A-P_1$
would be tangent at $A$. A circle forces $B$ to be its center
by the normal at $A$ and the perpendicular bisector of $AP_1$,
again excluded. This proves the nullity assertion. The exceptional
sets here are measurable directly from (1) and the derivative
conditions, since $B$ and then $C$ are determined.

Pass back to the center plane by the Lipschitz midpoint map.
Applying the same argument to all slots proves the claim.

### 3. Controlling the tangents on a rectangle

Here is the local use of collapse. Wherever $A,B,C$ have unit
tangents $a,b,c$, the three equations
$$
        A+P-B-C=0,\qquad |P-B|^2-|P-C|^2=0
$$
at fixed $P$ have singular derivative in those three parameters.
An invertible derivative gives a nonzero local degree on a
sufficiently small ball. The traversal argument in
Part I then gives true rhombi of area bounded below.
In particular, if $b,c$ are independent and the indicated dot
products do not vanish, we have
$$
          a\ \parallel\ \frac{b}{(P-B)\cdot b}
                              +\frac{c}{(P-C)\cdot c}.          \tag{3}
$$
Indeed a kernel vector satisfies
$a\,ds=b\,du+c\,dv$ and
$(P-B)\cdot b\,du=(P-C)\cdot c\,dv$, and $ds\ne0$ by
independence. The sum is nonzero. This argument needs no
derivative on the fixed slot.

Use a compact portion of $K_0$ in the four chosen arcs, with an
open rectangle in its $A,P$ projection. Choose $(s_0,t_0)$ in
that rectangle with center $m_0$ satisfying §2, possible by §1.
Let $(u_j,v_j)$ be all the completions in this compact set, a
finite nonempty list. Write $a_0,p'_0,b_j,c_j$ for their tangents.
We show that on sufficiently small intervals about $s_0,t_0$ the
tangents of $A,P$ are almost everywhere within arbitrarily small
fixed cones about $a_0,p'_0$. The completions need not vary
continuously or uniquely.

Take $|s-s_0|,|t-t_0|\le r$ inside the rectangle. Every completion
in the compact set has
$$
                       |u-u_j|+|v-v_j|\le Kr
$$
for some $j$, with $K$ independent of $r$. This follows from
compactness and the lower bound at each $(u_j,v_j)$ for its
midpoint map. In these parameter intervals of length $2Kr$ mark
as bad all $u,v$ with absent tangents or tangent farther from
$b_j,c_j$ than a fixed small tolerance. Their total length is
$o(r)$ by the Lebesgue point property.

On the $t$ interval we can discard length $o(r)$ so that for
all remaining $t_1,t_2$,
$$
     |P(t_2)-P(t_1)-p'_0(t_2-t_1)|\le \eta |t_2-t_1|           \tag{4}
$$
for arbitrarily small fixed $\eta>0$. Indeed the integral of
$|p'-p'_0|$ on the interval is $o(r)$. Discard all subintervals
on which its average exceeds $\eta$. Their union has length
$o(r)$ by the elementary one-dimensional maximal inequality,
or select disjoint intervals whose fivefold enlargements cover.

Fix **any** $s$ in its interval. For a given $j$ consider pairs
$(t,u)$ from completions in this neighborhood with $t$ retained.
Then $t$ is a Lipschitz function of $u$ on this relation with
constant independent of $r,s$. Indeed use
$$
          |P(t)-B(u)|^2-|A(s)-B(u)|^2=0 .
$$
For fixed $u$ the difference between its values at two retained
$t$'s has magnitude bounded below by a constant times
$|t_2-t_1|$ by (4) and
$(P(t_0)-B(u_j))\cdot p'_0\ne0$, taking $\eta$ small first.
For fixed $t$ it is uniformly Lipschitz in $u$. The same holds
with $C,v$ in place of $B,u$. Thus the retained $t$'s which
admit even one bad completion have total outer length $o(r)$.
All bounds are uniform in $s$.

In particular there is an attained completion with both tangents
close to their nominal values. If $a(s)$ exists, (3) puts its
line close to the line of $a_0$. Indeed at every nominal pair
the right side is parallel to $a_0$ by (3), and the denominators
and the transversality of $b,c$ have uniform margins for this
finite list. Orientation is fixed by the graph direction, since
a unit tangent of an oriented Lipschitz graph has projection
bounded below on its increasing axis. This proves the assertion
for $A$. Interchanging $A,P$ proves it for $P$.

By integration in arclength, the oriented chords in each of these
intervals satisfy the same cone bounds. Taking the cones small,
the $A,P$ midpoint map on the resulting rectangle is bi-Lipschitz.
Indeed the two cones and their negatives are separated from
parallelism by the independence of $a_0,p'_0$, and each arc has
a uniform lower Lipschitz bound in its parameter.

### 4. A chart of centers

Use the preceding construction on a compact relative neighborhood
in $K_0$, keeping all slots interior to the chosen Lipschitz
subarcs. Restrict to a smaller compact neighborhood with nonempty
relative interior and with $A,P$ in the bi-Lipschitz rectangle.
Its $B,C$ projection contains an open rectangle by §1. Apply §3
with the roles of the pairs reversed. We obtain an open rectangle
of $B,C$ parameters in that projection on which the $B,C$ midpoint
map is also bi-Lipschitz.

The latter rectangle gives an open set of centers by invariance of
domain. At each such center the two inverse midpoint maps give
the four contacts of a positive rhombus, since the selected compact
set supplies a completion and the two inverses are unique on the
chosen rectangles. This is the required continuous chart.

### 5. Smoothness by averaging

In the center chart just obtained, choose a center satisfying §2. Both inverse midpoint maps are differentiable there, by the first-order expansions with invertible derivatives. By §3 applied in both directions on this chart, shrink around that center so that on each of the four arcs the tangents are almost everywhere in arbitrarily small cones about their nominal oriented values. Hence independence of opposite tangents and the nonzero dot products in §2 hold almost everywhere in the corresponding arc coordinates with fixed signs and uniform margins.

Write
$$
   \ell=|B-A|=|C-A|,\qquad U_1=(B-A)/\ell,\qquad U_2=(C-A)/\ell .
$$
Vary $P$ with $A$ fixed. At the selected center
$$
           \ell_t=(U_1\cdot b)u_t=(U_2\cdot c)v_t .
$$
At least one of $u_t,v_t$ is nonzero by invertibility, so $\ell_t\ne0$. Use this observation also with the other slots in place of $A$. The relation (3) on tangents reads
$$
                 a\ \parallel\ W
                   =\frac{c}{U_1\cdot c}+\frac{b}{U_2\cdot b}.
$$
The vector $W$ stays close to a fixed nonzero vector. Translate the four arc parameters to zero at the selected center.

For fixed $s$ near zero, take a common closed interval of attainable
lengths $[l_1,l_2]$ of positive length, independent of $s$ after
shrinking the $s$ interval. Such an interval exists by the nonzero
$t$ derivative at the original center and continuity. The two radial
functions
$$
           u\mapsto|B(u)-A(s)|,\qquad v\mapsto|C(v)-A(s)|
$$
are strictly monotone and bi-Lipschitz on the small arcs, by
integrating the uniform signed derivative bounds. Their inverses
at $l$ give the positions $B,C$ occurring in (3). Take the length
interval so these positions stay in the chosen arcs. Both inverses
are continuous in $(s,l)$.

For almost every $s$, (3) holds for almost every $l$ in the chosen
interval. Indeed the exceptional parameters on $B,C$ give null sets
of lengths. The vector
$$
                            Z(s)=\int_{l_1}^{l_2}W(s,l)\,dl
$$
is nonzero and parallel to $a(s)$ there, since all the vectors being
averaged are close to the same nonzero vector. The two terms have a
useful change of variables. In the first use $v$ on $C$, obtaining
$$
  \int_{v(s,l_1)}^{v(s,l_2)}
   \frac{c(v)\,[U_2(s,v)\cdot c(v)]}{U_1(s,v)\cdot c(v)}\,dv. \tag{5}
$$
Here $U_1$ uses the unique $B$ at the same distance from $A(s)$
as $C(v)$. In the second term integrate similarly in $u$ on $B$.
The formulas are valid also for decreasing radial functions,
with oriented integration limits.

Both expressions are continuous in $s$ by bounded convergence
and continuity of the limits. Thus $a(s)$ agrees almost everywhere
with a continuous unit vector, the oriented normalization of $Z$.
Since the arclength parametrization is absolutely continuous, $A$
is $C^1$. Apply the same argument to the other three contacts.

Once all four arcs are $C^j$ for $j\ge1$, both integrals are $C^j$
in $s$. The radial inverse functions are $C^j$ by transversality.
In (5) the factor $c(v)$ needs no $s$ differentiation, so the
integrand has continuous $s$ derivatives through order $j$, and
joint derivatives through order $j-1$, enough for all boundary
terms. The other term works the same way. Hence $A$ is $C^{j+1}$
and likewise the other arcs. The argument is local at every point
of a fixed open patch with the strict transversality properties,
so bootstrapping gives smooth arcs there. The inverse half-sum
maps are now smooth, hence all four positions are smooth functions
of the center.

Chapter Y §3 applies on a small disk in that patch (interchange
$B,C$ first if necessary to choose the orientation), and gives the
two quadratic identities there.

Thus all four slots on a small disk in
this chart lie on one pair of conics as in case 3. Each slot
ranges over an open interval in its own edge, by the independent
variation of opposite pairs. On a line pair at level zero the
two slots must use distinct lines since the center varies openly.
No remaining closed edge piece can contain such an interval, and
on every marked open piece the supporting line or nonlinear conic
is fixed. Thus the entire original assignment was of type 3.

We have proved that on every piece not covered by 1–3 the compact
sets in its countable decomposition have dimension at most one.
Each special assignment is relatively open in positive placements,
since membership only requires that the four slots, or two in
case 1, belong to the designated open pieces. There are countably
many such choices. The countable closed sum theorem now gives the
asserted bound on the rest.

<a id="rough-transfer" name="rough-transfer"></a>

## III. Cutting the graph and restoring its excursions

### 1. The graph with one cut

Subdivide $G$ so that all compact inner edge intervals admit
approximating traversals, as in Part II §1.
Use graph walks linear in edge coordinates uniformly approximating
the parametrized curves. They have winding one about the disk
center. The following finite version of X §2 uses only topology
until the last length estimate.

Subdivide loop edges and subdivide at the finitely many turnarounds
of each particular walk. Among parameter intervals returning to
the same vertex with nontrivial reduction choose one minimal by
inclusion, using complete edge traversals. In the universal
covering tree its image
projects injectively except for the endpoint identification.
Indeed two distinct lifted vertices with the same projection
give an interval with nontrivial reduction, and repeated open
edges in different lifts repeat their end vertices. The endpoint
vertices are leaves of the lifted image.

Give the original edges any fixed interval metrics. The lifted
subtrees have total length bounded by that of the graph in these
metrics. Align them by deck transformations and take a compact
Hausdorff limit $T$ in a finite part of the original covering
tree. It projects with only finitely many multiple values.
Indeed on an original edge two different lifted portions can meet
in projection only at endpoints, since an open overlap persists.
The original endpoint limits are distinct by positive girth.

For a sequence of auxiliary intrinsic metrics on the original graph,
choose a closest pair of distinct points of $T$ with the same
projection. The metrics are defined by successively finer partitions
of each original edge, adding the Euclidean chord lengths of the
parts and interpolating affinely in the fixed edge parameter.
Use a subsequence with the same minimizing pair $x,y$, possible
by finiteness. Its joining arc projects to a simple circuit $Q$,
since any further identification within it contradicts minimality.

Trim the lifted walks between visits tending to $x,y$, reversing
where necessary. Use the first visit just short of $y$ and the last
preceding visit just past $x$, letting the omissions decrease slowly.
The nearest-point projections to $[x,y]$ remain between the chosen
cut points. Retract to $T$ by nearest-point projection in the fixed
tree and restore the short omissions. The retraction moves points
by $o(1)$ and there are no limiting excursions at $x,y$ since the
ambient finite tree has finitely many branch points. Identify $x,y$
at $V$ and let $H$ consist of the resulting circuit and the trees
of $T$ attached to its interior. Its projection $\pi:H\to G$ is
locally injective, with finitely many multiple values. There are
just the two circuit germs at $V$. The graph walks are homotopic
in $H$ to one positive traversal of $Q$, after orienting suitably.
Their plane projections are uniformly close, allowing pauses, to
the selected actual paths closed by a segment tending to $\pi V$.

**Length test.** Opposite contacts of a positive cyclic rhombus of
side $L$ on $Q$ cannot be joined in $H$ to a common projected
position by two paths on finitely many straight intervals or smooth
conic subarcs of total Euclidean length less than $2L$.

Indeed in the auxiliary metrics the lower limit of the distance
on $Q$ between these contacts is at least $2L$, since either
complementary path contains a third vertex. For each fixed
subarc the metric lower limit dominates its end chord by the
triangle inequality and vanishing mesh. On a rectifiable subarc
the upper limit is at most its length, by inner partition chords
and the two vanishing end errors. Thus in some one minimizing
metric the proposed paths are shorter in sum than the circuit
distance. Keep their terminal portions off $Q$ with roots $R,S$
and lengths $a,b$. Then $d_Q(R,S)>a+b$. The route between the
roots in the cut arc omits a complementary length greater than
$a+b$, contradicting the minimizing pair in $T$. Either endpoint
copy can be used when necessary. We use also the equality case
of the fan argument in X §6, with the forbidden three rays of
X §1. The latter test applies since its three open subsegments
can be chosen avoiding the finite subdivisions.

### 2. The quotient in a compact positive region

For $\delta>0$ let $X_\delta$ be the compact space of ordered
placements in $H^4$ satisfying in plane positions
$$
       A=m-he,\quad P=m+he,\quad B=m-kn,\quad C=m+kn,
           \quad n=Je,\quad |e|=1,\quad h,k\ge\delta ,
$$
where $J$ is positive quarter turn. Identify each connected
component of each $(m,e)$ fiber to a point, writing
$q:X_\delta\to Y_\delta$ for the quotient. These components are
products of two compact intervals in $h,k$, allowing points,
with each contact on the corresponding straight lifted track.
Indeed in the inverse image of a line any connected nontrivial
subset of the finite graph lies along a straight track, by local
injectivity. A connected interval lifts from a given point
uniquely when possible. The projection of a connected component
of such a line preimage is itself an interval without reversals.
This also follows by considering its simple paths in the graph.

The quotient is compact metrizable. The equivalence relation is
closed, since limits of compact connected sets in fibers are
connected sets in fibers. The induced map to $(m,e)$ has totally
disconnected fibers by the component quotient of each compact
fiber. Cyclic shift acts freely, rotating $e$ through right angles.

We use the following **principal assignments** in $H$.
Each slot is on an open edge interval with a fixed support, either
a straight line or a nonlinear rectangular hyperbola.

* Parallel lines, with nonzero differences of levels of opposite
  slots.
* In a translated and rotated frame,
  $$
             E=2xy=q_0\quad(A,P),\qquad
             D=x^2-y^2=p_0\quad(B,C).
  $$
  On each zero-level conic the two slots use different lines.
  When both levels vanish these are the square fans of X §4.
  When just one vanishes call the assignment mixed.

There are countably many choices. On the stated open intervals
all quotient classes of such placements are singletons. A varying
half-length would require the corresponding open supports to
be on one common line. Thus their images are relatively open in
$Y_\delta$.

**Dimension lemma.** The closed remainder $R_\delta$ after these
open images are removed has covering dimension at most one.

To prove this, the image classes with any nontrivial length
motion are contained in countably many closed sets of dimension
at most one. Indeed $m$ belongs to a fixed supporting line and
$e$ is parallel or perpendicular to it. Use the totally disconnected
fibers above and the elementary dimension refinement argument
of Part II §1. As usual the same argument
works over any compact image of dimension at most one by taking
refinements of multiplicity at most two.

We will also use the following slicing observation. If a compact
metric space maps continuously to an interval or circle with
fibers of dimension at most one, and all but countably many
fibers are zero-dimensional or empty, the space has dimension at
most one. Indeed for a finite open cover extend order-two
refinements on fibers over small intervals by compactness, first
shrinking their sets with closed refinements of the same order.
Choose a fine finite subdivision subordinate to these intervals
with interior cuts at good fibers. At each cut cover its fiber by
disjoint open sets with disjoint closures, each closure contained
in one chosen member of either neighboring refinement, one per
side. A sufficiently small closed band about the cut is covered
by these sets. In the band, remove all but each chosen member on
its respective side by deleting the appropriate closed parts of
the band. Use the side covers on the open sides and insert the
disjoint cut sets in a smaller open band. This glues the
refinements with multiplicity still at most two.

Call a position good if it lies in an open edge interval which
is straight, or in one containing no straight subarc. The
complement $S$ is compact and totally disconnected, since every
nontrivial interval contains a good position.

The classes with a representative having $A\in S$ form a compact
set of dimension at most one. Project to $e$. Away from the
countably many directions parallel or perpendicular to straight
pieces all classes are singletons. At fixed such $e$, use $A\in S$,
then $P$ on its line, then $B,C$ on a perpendicular. Each
successive fiber is zero-dimensional since the lines contain
no intervals in the graph. This gives zero-dimensional fibers
over these $e$ by the same refinement argument. At any fixed
$e$, next project to $m\cdot n$. Except at countably many levels
the line of $A,P$ contains no interval in the graph. Both
positions are then fixed on each class and give a continuous
map into a zero-dimensional product with totally disconnected
fibers by the fixed $(m,e)$. On any remaining level $m$ varies
on a line, giving dimension at most one. Applying the slicing
observation twice proves the assertion.

Cover good positions by countably many compact subintervals
strictly inside the indicated open intervals. For classes
having $A$ in one specified compact subinterval and $B$ in
another, a closed condition, discard the closed sets over the
corresponding line directions and centers if the pieces are
straight. These discarded sets already have dimension at most
one. The remaining sets are countable unions of compact sets
on each of which neither length can vary, so each lifts
homeomorphically to the original positive placement space.
Indeed any length motion would use a straight subinterval
through the specified position in the direction of the diagonal.
The ordinary same-line mirrors cannot occur at these singleton
classes, since the length of an open same-line pair can always
be increased slightly. The principal assignments were removed.
Thus Part II applies on these compact sets,
using the edge coordinates of $H$ and their plane projections.
Together with the previous argument for $A\in S$ or $B\in S$,
the countable closed sum theorem proves the dimension lemma.

### 3. Isolating the principal assignments

For each open assignment enlarge its four support intervals to
the connected components of the preimages in $H$ of the
corresponding full lines or nonlinear branches. These are compact
simple tracks by local injectivity. In a zero-level pair use the
specified individual line for this enlargement. Write $Z$ for
the placements in $X_\delta$ on those tracks and $Z^*=q^{-1}q(Z)$
for the saturated set. These are compact.

We shall avoid countably many classes when choosing the scalar
equation. In each track mark all graph vertices, all endpoints
of maximal open support pieces, and all intersections with the
other supporting lines or irreducible conics occurring in the
countable list. Include the fan or mixed origin on the line
tracks. Require a nonzero scalar at any class represented in $Z$
with two marked positions. These are countably many. Indeed two
fixed adjacent positions determine the other contacts up to
finitely many choices by circles and their assigned supports.
For a fixed opposite pair, the other pair on the perpendicular
diagonal also has only finitely many choices.

A nonsingleton class represented in $Z$ without two marks can
only be an **attachment**. For clarity, a changing length requires
one of the two opposite positions to be marked, with the other
on an open straight interval along the diagonal. They must be
assigned the two different lines of a zero conic, and the marked
one must be at their intersection $o$. In coordinates at $o$ along
the diagonal, after possible cyclic shift, the anchor is
$$
   \{A,P\}=\{(0,0),(2a,0)\},\qquad
   \{B,C\}=\{(a,k),(a,-k)\},\qquad
          h=|a|,\qquad k^2=a^2-p_0 .                          \tag{1}
$$
Throughout the class only $h$ can vary. For each assignment
exclude also the classes of such anchors with $|a|=\delta$ or
with both horizontal slots simultaneously marked in some
representative in that class, using the same marking rule for all
horizontal tracks.
Again this costs only countably many classes by (1).

Let $F$ be a continuous scalar on $Y_\delta$ nonzero at all the
excluded classes, and let $\mathcal Z$ denote the full lifted zero
set in $X_\delta$. For **each** principal assignment we claim
$$
 \text{every connected subset of }\mathcal Z\text{ meeting }Z^*
                            \text{ stays in } Z^*.              \tag{2}
$$
We give details to include possible accumulations from infinitely
many different support intervals.

For each slot let $D_i$ be the full closed preimage of its
algebraic support, using the union of **both** lines of a zero
conic now. Let $L_i$ be the connected component of $D_i$
containing its original track. Thus $Z^*\cap\mathcal Z$ uses
only the $L_i$. Each $L_i$ is a finite subgraph after subdivision,
as is any compact connected subset of a finite graph.

Near each point of $Z^*\cap\mathcal Z$, all placements have their
slots in the $D_i$. At a representative in $Z$ at least three
slots lie on open assigned supports. In the parallel case use
the normal component of the midpoint equation to force the
fourth. In the conic case use the identity
$$
                       E(A)=E(P)\iff D(B)=D(C)                \tag{3}
$$
for every rhombus, obtained by substituting the two perpendicular
diagonals. At a shifted representative of (1), the reflected two
slots still lie on open assigned supports, and at least one
horizontal slot remains on an open interval. This again suffices
by (3).

Moreover in a neighborhood of each of these points any placement
using the $L_i$ is in $Z^*$. Away from a slot at $o$ in a line
pair, the assigned line is locally fixed. On the finite subgraphs
$L_i$ one cannot jump to a different component of that individual
line locally. If a slot reaches $o$ in $Z$, we have (1), whether
or not the length interval there is nontrivial. For a nearby
placement on the original lines the assertion is immediate. If
both slots are horizontal, their nearby center $(a',0)$ still
permits the anchor $o,(2a',0)$ on the same tracks. Indeed the
slot at $2a$ is on an open interval, the other horizontal
track reaches $o$, and the nearby points of each $L_i$ on these
lines lie in the same straight components by the local finite
graph description. Interpolate the horizontal half-length back
to $|a'|$, still above $\delta$ since we excluded equality at
the anchor. This also works near every shifted representative
of (1), and proves the local assertion.

Finally use a neighborhood of the compact $Z^*\cap\mathcal Z$
with these two properties. Take any smaller open neighborhood
with closure inside it. Its boundary in $\mathcal Z$ misses
$\prod_i L_i$. Each $L_i$ is the intersection of its clopen
neighborhoods in the compact $D_i$. Thus by compactness the
boundary also misses a product of such clopen neighborhoods.
Intersect the smaller neighborhood with this product in
$\mathcal Z$. The resulting set is clopen there and contains
$Z^*\cap\mathcal Z$. We can do this in arbitrarily small
neighborhoods, proving (2).

We shall choose $F$ with zero-dimensional zero set on $R_\delta$.
Then every connected component of $\mathcal Z$ lies either in
one class of $q$ or in $Z^*$ for one principal assignment, by
the dimension lemma and (2).

On $Z\cap\mathcal Z$ the quotient is injective, since the
assigned lines in (1) give a unique anchor. Thus its restriction
is a homeomorphism onto the corresponding compact image. A
connected zero component in $Z^*$ therefore gives a connected
set in the original assignment by replacing all shifted
representatives by their anchors.

### 4. The cyclic degree and the seam

Use an arbitrary positive parametrization of $Q$ by a circle of
length one. On ordered, positively cyclic placements write $g_i$
for the four successive parameter gaps, starting with the gap
$AB$. Prescribe the sign of
$$
                    \max(g_1,g_3)-\max(g_2,g_4)                \tag{4}
$$
when the placement is sufficiently small. A single global reversal
of these signs is allowed. For small enough side length the largest
gap exceeds $3/4$ by compactness and simplicity. The mod-two
degree on cyclic parameters modulo cyclic shift is odd for any
section negating under shift and having these signs on small
positive cyclic placements. Interpolate to (4), then deform
the Jordan curve to a circle by Jordan isotopy. No tiny placement
can be lost along this homotopy since the largest gap tends to
one uniformly as placements shrink. A single vanishing diagonal
at positive side is impossible by cyclic order and injectivity.
On the circle one may use the angular section as in X §3, with
degree one. These are the ordinary three rhombus equations
together with the section, on the free cyclic quotient.

We need nonzero signs also on the seam, meaning a slot at the
specific lift $V$. We construct them for all positive placements
in $H$, before imposing the cutoff. Use the convention $A=V$,
shifting cyclically and negating for one shift when necessary.

Take two small disjoint circuit germs at $V$, called right and
left according to increasing and decreasing parameters. Choose
them within a neighborhood with no other edges. For a small
fixed $r>0$, cut each at its **first** visit to distance $r$
from $\pi V$. Take longer such initial intervals to distance
$3r$. For $B,C$ in the short intervals and $P$ in the longer
ones, we have
$$
       |B-V|=|C-V|\le r,\qquad |P-V|\le2r
$$
in plane coordinates. Thus exit from such a local box on the
positive seam requires that both $B,C$ be at the two first
visits to distance $r$. If they are on the same germ this
is impossible. On opposite germs it fixes $P=B+C-V$ uniquely
in the longer intervals, if that position occurs there at all.
Consequently for a fixed assignment of the two germs to $B,C$
at most **one** choice of germ for $P$ allows exit.

In a sufficiently small box the cyclic order, when present,
is clopen among positive seam placements in the box. Indeed
all four positions are on $Q$ and distinct. The sign in (4)
is determined just by which labels use which germs. In the
opposite-germ case cyclic order requires $B$ on the right,
$C$ on the left. Choose the global reversal of (4) so that
the possible exiting choice has positive sign. Give the seam
default positive sign in our $A=V$ convention, changing to
the sign of (4) on the cyclic parts of all nonexiting boxes.
This is continuous on the positive seam. It differs from the
default **only at cyclic placements**. It agrees with the
required sign on every sufficiently small cyclic placement
there. This construction uses no regularity at $V$.

The seam signs descend to their compact image in $Y_\delta$.
Indeed in a class meeting the seam the same label must be $V$
at every seam occurrence, and the corresponding length is
fixed there. The remaining interval is connected. Tiny cyclic
signs descend as well, since two cyclic representatives can
be interpolated in their two interval coordinates. A straight
track between positions on $Q$ stays on $Q$ in the unicyclic
graph. Hence all interpolated positions stay cyclic and their
side lengths do not exceed the larger endpoint length.

Here is why the two prescriptions agree for sufficiently small
cyclic placements, **uniformly in $\delta$**. If cyclic
representatives shrink to a point, the entire classes shrink
to that position in $H^4$. Otherwise pass to a limit of their
straight tracks. An opposite pair would have tracks of lengths
bounded below, leaving the same point of $Q$ in opposite
directions. The corresponding initial points on $Q$ either
equal the limit point or are on locally straight circuit germs.
For detail, on a fixed edge near an end the initial portion of
a long straight track either runs to that end or covers a fixed
inner subinterval. Along a converging subsequence either case
gives a straight germ at the limit. If the two initial points
use distinct germs, the circuit is locally two straight rays,
where a shrinking positive cyclic rhombus is impossible by X §3.
If they use the same germ, or one is the limit point itself,
the intervening short circuit arc is straight, impossible since
it contains a third vertex. This proves the assertion. Thus a
seam representative of such a class is also local on $Q$,
and is cyclic by the straight interpolation. Its assigned sign
agrees with (4).

Fix the tiny cyclic prescription on a closed positive range
of small side lengths in this sense, including all sufficiently
small placements. We get a fixed $\eta>0$ such that every cyclic
root for any section respecting it has
$$
                              h,k\ge\eta .                    \tag{5}
$$
This follows by compactness and simplicity on $Q$, since a
single diagonal cannot vanish at positive side.

### 5. Signs on a sequence of cutoffs

We will choose $\delta=\delta_j\downarrow0$. At stage $j$ take
the first $j$ members of each of the countable lists of conic
**geometries**, including all label and sector choices for each,
and of their nontrivial compact nonlinear support tracks in $H$.
Here geometry means the actual pair of conics and the lines
assigned on any line pair, independent of the interval choices.
Nontrivial maximal tracks of a fixed conic are countable since
each contains an open edge interval. Put $r_j=1/j$. Take
$0<\delta_j<r_j$ sufficiently small for these finite choices.

We describe closed sets of classes to keep off zero. Include all
cyclic translates with signs negated on a single shift. Except
for the specified track condition in the last prescription, we
can use all contacts on the designated algebraic supports in
$H$, without a particular track choice.

#### Two nonlinear conics

For $h=\delta,\ k\ge r_j$ in a two-nonlinear assignment prescribe
positive sign if $\pi V$ belongs to $E=q_0$ only, negative
otherwise. This is compatible with the default seam signs for
small $\delta$. Indeed if $\pi V$ is on both conics and the
shrinking pair contains it along such a sequence, $\pi V$ would
lie on the other conic as the midpoint of two distinct points
of it, impossible. We justify the use of the default seam and
compatibility in the quotient below.

#### Mixed geometry

Put the two assigned lines on the coordinate axes, with
$$
   \{A,P\}=\{(2a,0),(0,2b)\},\qquad m=(a,b),
        \quad h^2=a^2+b^2,\quad
   k^2=h^2\left(1-\frac{p_0}{a^2-b^2}\right).               \tag{6}
$$
Indeed substituting the two reflected positions in $D=p_0$
gives this formula and $a^2\ne b^2$. On a connected part orient
the axes so $a>|b|$, changing the sign of $p_0$ if necessary.
An attachment then has $b=0$, and throughout such a part the
same slot is at $o$ at every attachment.

Only $p_0=z^2>0$ requires prescriptions. Then $a>z>0$, $h>k$,
and $B,C$ are on the positive branch of $D=z^2$. Use the
following two rules.

1. At $k=\delta$ prescribe positive sign if $\pi V$ is on
   either coordinate axis and differs from $(z,0)$, negative
   otherwise. The only intersection of the positive branch with
   either axis is $(z,0)$. This point cannot be $A$ or $P$.
   Even in an attached horizontal interval it could be on the
   axial pair only at half-length
   $$
                   a-z=\sqrt{z^2+\delta^2}-z<\delta ,
   $$
   outside our cutoff.
2. At an attachment with $k\ge r_j$ in which the horizontal
   pair can move in its class down to $h=\delta$, prescribe
   positive sign if the horizontal line contains $\pi V$,
   negative otherwise. Here require at least one of $B,C$ to
   be on one of the finitely listed compact nontrivial tracks
   of this nonlinear support. These are the **distinguished**
   classes at this stage.

The two rules are compatible with the default seam sign.
The sets specified are compact, by (6), the positive cutoff,
closedness of the fiber relation and compactness of the chosen
tracks. In particular the condition of reaching a cutoff in a
class is closed.

#### Consistency

First choose $\delta$ off a countable set. On a two-nonlinear
prescription the class is then a singleton. Otherwise both
members of a pair would be on a common straight support allowing
motion. The line comes from the countable graph list and its
intersection with a nonlinear conic is finite. Fixing that pair
leaves only finitely many placements. For rule 1 likewise the
class has no $k$ motion and any $h$ motion is on the horizontal
attachment axis. Indeed a third line carrying both axial slots
would fix them by intersecting both coordinate axes. The line
of the other possible attachment is excluded by $a>|b|$.

Distinct listed nonlinear geometries with no quotient motion
have only finitely many common placements unless identical,
as in X §4. Two changed supports fix two positions, and three
common supports determine the geometry. For the last statement
one of the three is nonlinear, fixing the origin and axes up to
the finite coordinate choices, and the other level is determined
by a support. On a shifted rule 1 class the nonlinear pair is
fixed throughout. Intersections with another rule 1 prescription
with different nonlinear support again cost only finitely many
values of $\delta$, and the same nonlinear support determines
the geometry in this case. Rule 1 cannot meet a distinguished
class since its fixed short length is $\delta<r_j$ and the other
length must move in the distinguished prescription. In using
this observation take $\delta$ smaller than every $z$ in the
finite list.

Two distinguished prescriptions on the same axis agree. Two
perpendicular ones cannot meet for sufficiently small $\delta$.
Here is the crossing argument. If they do for $\delta\to0$,
pass to fixed geometries and tracks. At the limiting common
center both axial segments from their origins to their opposite
contacts are fully present, since only a middle gap of length
$2\delta$ could be missed. Take the shorter half-length, say
$a$ on the horizontal axis, and put the common center at zero.
Thus $[-a,a]$ occurs on both axes. A nontrivial nonlinear arc
approaches $(0,\pm k)$ with $0<k<a$, $k^2=a^2-z^2$, on
$$
                        y^2-x^2=k^2+2ax
$$
up to horizontal reflection. Take the sign with nearby $y>0$.
For a nearby $(x,y)$ with $x\ne0$ the other three positions
$$
        (x,0),\quad (0,-\sqrt{y^2-x^2}),\quad
                       (0,y-\sqrt{y^2-x^2})
$$
are strictly inside the two segments and form a rhombus with it.
All three coordinates vary, so avoid the finite subdivisions.
At fixed $(x,y)$ the midpoint equations give the horizontal
position and the vertical difference. The remaining squared
length equation has nonzero derivative in the lower ordinate.
This is a transverse test on actual traversals, impossible.

Finally the prescribed classes miss **all** cyclic representatives
for sufficiently small $\delta$ at each fixed stage. If not, they
have a representative with one length tending to zero and the
other bounded below, using the movable interval in rule 2.
Their cyclic representatives cannot shrink by §4. In a limit
the corresponding opposite contacts of a positive cyclic rhombus
could therefore reach a common projection by straight tracks
of total length just their initial diagonal, strictly less than
twice the side. This contradicts §1. Here and below convergence
of straight tracks with their lifts can be taken as compact
connected set convergence. The limiting set lies in the inverse
image of the limiting line and contains both limiting positions,
so provides the indicated straight subinterval. This proves
disjointness also from every exceptional seam sign in §4.

### 6. Choosing the section

On $Y_\delta$ prescribe values $+1,-1$ on the indicated compact
sets. Extend by Tietze and average with alternating signs over
cyclic shifts. In the space of continuous equivariant extensions
choose one avoiding zero at the countably many excluded classes
of §3 and with zero-dimensional zero set on $R_\delta$.

Here are details of the Baire argument. Avoiding zero at any one
class is open and dense, by a local perturbation and its translates.
Cover the compact remainder off the prescribed sets by countably
many compact subsets each in a neighborhood disjoint from its
other three translates and from the prescriptions. On any one
such compact set and for each integer $n>0$ require the zero set
to be covered by finitely many pairwise disjoint open sets of
diameter less than $1/n$. This is open by compactness and dense
by dimension at most one. Indeed take a sufficiently fine finite
open cover of order at most two, a subordinate partition of
unity and nearby nonzero sample values as coefficients. Zeros
of the resulting function lie only in pairwise overlaps, which
are disjoint. Extend the small perturbation to the neighborhood
with controlled norm and then equivariantly. By Baire and the
countable closed sum theorem this gives the stated section.

### 7. A connected zero component cannot reach the cutoff

Suppose for infinitely many $j$ a connected component of the
lifted zero set containing a cyclic placement on $Q$ also meets
$\min(h,k)=\delta_j$. Use subscripts $0$ and $1$ at the cyclic
start and the cutoff, passing to subsequences throughout. The
initial half-lengths satisfy (5). Limits of starts are positive
cyclic placements. For a component in a single class the
straight-track length test already gives a contradiction, as at
the end of §5.

By §3 otherwise we have a connected set in one principal
assignment at each stage, allowing shifts to the anchors at
the start or the cutoff. We use the following finiteness fact.
Whenever a slot moves between two positions staying a positive
distance apart on one track, its supporting line or nonlinear
conic and the track can be fixed along a subsequence. Indeed a
long track contains an open interval of uniformly positive size
in some edge parameter, by uniform continuity and finiteness of
the graph. Distinct open supporting intervals on that edge are
disjoint. A given nontrivial interval determines its support
and its maximal connected track. The same applies to any fixed
finite choice of long tracks.

In a parallel assignment every slot stays on its assigned line.
For the pair reaching the cutoff, the two lines coincide in
the limit. Take connected limits of the two tracks from their
starts to their final positions. As before their lifted straight
subintervals contradict the strict length test.

#### Fans

The initial square after moving to its anchor if necessary has
half-length bounded below by (5), since the reflected half-length
is unchanged. The fan origin $o$ lies on its circumcircle.

If the final square in the assignment has half-length tending
to zero, at least three radial tracks have lengths bounded
below, since at least three slots of the limiting initial square
are away from the limiting origin. Thus the origin and lines can
be taken fixed and three radial germs occur. Four are impossible.
The remaining initial slot must limit to $o$, so the three germs
are at angles $-45^\circ,0,45^\circ$ after rotation. Even a
sequence of nonzero points of $G$ tending to $o$ on the fourth
line is impossible. Indeed with a fixed such point on the positive
vertical ray, use the $-45^\circ,0,90^\circ$ test of X §1.
One may fix the last contact instead of the middle one, solving
for equal heights with the other ray and then for the two base
positions. Take the fixed point sufficiently close to $o$ that
all three other slots are interior on the actual germs. Reflect
for the negative ray. This excludes the remaining slot of the
shrinking squares, since if it ever equals $o$ its nontrivial
assigned track supplies the fourth germ itself.

Otherwise the cutoff is attained in the shifted class of a
final square of size bounded below, say with $A$ at $o$ at this
attachment and $h_1=\delta_j$. We give the limiting version of
X §6. Along a fixed slot's radial line the lifted track joins
its initial and final square positions. On the final horizontal
axis the two straight intervals from $o$ and the opposite
contact end at a common projection in the limit. Thus for a
start on the fan, $A_0,P_0$ have paths to a common projection
of total length at most
$$
                            |A_0-o|+|P_0-o| .
$$
Indeed the $P$ track stays on its radial line, and its overlap
with the final segment from $o$ contains a point between $P_0$
and $o$. All these assertions hold in the limit by compactness
of the lifted straight tracks. The bound is less than twice the
side unless $B_0$ or $C_0$ equals $o$, by the circumcircle.
In the equality case both perpendicular sides at $o$ are present
by the same overlap. The slot starting at $o$ on that pair
leaves it on its radial line to reach the final square, giving
a ray perpendicular to the internal bisector of the two sides.
Either choice gives the forbidden three rays of X §1.

If the start was shifted from an initial attachment with center
slot $A$ or $P$, both initial slots $A_0,P_0$ are on its axis.
Now the same bound equals $2\max(h_0,k_0)$, strictly less than
twice the side. For center slot $A$ use the overlap just
described, first going to $o$ on the initial axis. For center
slot $P$ both tracks reach $o$, one on that axis and the other
on its own radial line. If the initial center slot was instead
$B$ or $C$, already at each such index the two center slots
give germs along their radial lines by the two square positions.
The two nontrivial shifts at the ends give the remaining two
germs, impossible.

#### Two nonlinear conics

We use an elementary length bound. The intervening arc of one
branch of a rectangular hyperbola has length strictly less than
$\sqrt{2}$ times its end chord. In coordinates along its
perpendicular asymptotes both coordinates are monotone. The
length is strictly less than the sum of their variations, giving
the bound. Thus if the shorter initial pair in a limiting cyclic
placement can reach a common projection on a single such branch
by lifted branch tracks, the length test is violated. Indeed the
two tracks overlap in projection somewhere between the two
starting positions in branch order, so the intervening arc
suffices. Its length is less than
$2\sqrt{2}\min(h_0,k_0)\le 2L_0$.

There are no attachments here. If both final lengths tend to
zero, in each pair at least one slot has traveled a distance
bounded below. Hence both supporting conics may be taken fixed.
Each opposite pair has lifts to a common projected point in the
limit along its assigned branch tracks. The limiting contacts
cannot lie on different branches of the same conic, so this
contradicts the length bound just proved.

Otherwise say $h_1=\delta_j$ and $k_1$ stays bounded below.
One long track in the first pair fixes the first nonlinear conic.
The centers must move a distance bounded below, since otherwise
the midpoint of the two distinct limiting starts on this conic
would belong to it. Hence at least one slot in the second pair
has a long track too. This fixes the entire geometry, which is
therefore listed at every sufficiently late stage. The first
prescription of §5 now rules out the final placement. The rotated
argument covers the other choice of shrinking diagonal.

#### Mixed geometry

Use (6), with $a>|b|$ on the connected set of anchors. Name the
horizontal slot $A$ and the vertical one $P$, using a double
cyclic shift if necessary. The nonlinear slots are unchanged by
any move to an anchor.

If $k_1=\delta_j$ then a long nonlinear track fixes the conic,
its origin and its asymptotes. There are only finitely many
choices of the coordinate frame and sector, so take them fixed.
For $p_0<0$, equation (6) gives $k^2\ge |p_0|$, impossible.
For $p_0>0$ rule 1 of §5 applies eventually and forbids this end.

It remains to consider $h_1=\delta_j$. We explain the length
comparisons even when the geometries vary. After subsequencing
the axes have limiting directions and origin, since in (6)
$h$ bounds both $|a|,|b|$ and all positions are in a bounded
set. Use the limiting axes. The $A$ track is horizontal throughout
between the relevant positions and anchors. If the end is shifted
from an anchor, $P$ at that anchor is $o$ and then reaches the
limiting common projected position along the horizontal axis.
Otherwise $a_1,b_1\to0$ and the common position is $o$. Thus
if the cyclic start itself is shifted, both initial slots have
horizontal tracks to a common projection in the limit. For $P$
both relevant anchors have $P=o$ in the limit, and the intervening
vertical track is constant there by injectivity of its straight
component. Straight overlap contradicts the length test.

For a start in the original assignment the $P$ track instead
first reaches $o$ on the vertical axis. Its horizontal continuation
overlaps the projected $A$ track between $o$ and $A_0$. The
total length to an overlap point is thus at most
$$
                         2(|a_0|+|b_0|)
$$
in the limiting coordinates. Unless this is at least $2L_0$ we
are done. Squaring and using (6) now gives
$$
                    2|a_0b_0|\ge k_0^2\ge\eta^2 .
$$
In particular $|b_0|$ stays bounded below and the centers have
moved a distance bounded below. At least one nonlinear slot
therefore has a long track. As before this fixes the geometry
and also fixes one nontrivial compact nonlinear track. If
$p_0<0$ then $k_0^2\ge h_0^2+|p_0|$, contradicting the last
display.

For $p_0=z^2>0$ we have $h\ge z$ on the original assignment,
so the end is shifted from an attachment. If $k_1\to0$, the
nonlinear tracks of $B,C$ overlap in the limit. They lie on a
single branch and $k_0<h_0$ at the start. This is excluded by
the hyperbola length bound. Otherwise $k_1\ge r_j$ eventually
and the fixed geometry and track are both listed. Rule 2 of §5
excludes the entire class. This finishes all cases of §7.

### 8. Transfer

Fix one sufficiently late stage. In the compact lifted zero
set the cyclic placements on $Q$ and the placements at the
cutoff are compact subsets with no component in common.
Separate them by a clopen partition, using that components of
a compact metric space are intersections of clopen neighborhoods
and applying compactness twice. Take the union of the four cyclic
translates of the part containing the cyclic placements.

This invariant compact part misses the seam and both cutoff
faces. It has an invariant isolating open neighborhood in $H^4$
whose closure misses the complementary zeros and the seam, with
both projected half-diagonals strictly above $\delta$ and
positive oriented diagonal determinant throughout the closure.
Extend the scalar from $X_\delta$ to $H^4$ by Tietze and
alternating averaging. There are no boundary zeros of the three
rhombus equations and this scalar.

On the positively ordered configuration space of four distinct
parameters on the circle, modulo cyclic shift, use this test
first on a positive parametrization of $Q$ and in the indicated
neighborhood. Its degree is odd by §4. In detail, on true
cyclic placements outside the cutoff prescribe the tiny signs,
retaining the prescribed scalar above the cutoff. These agree
on the overlap at equality for sufficiently small $\delta$ by
compactness on $Q$ and §4. Together these values on the relatively
closed set of positive cyclic rhombi extend continuously and
equivariantly to the open ordered parameter space. This extended
test has all its zeros in the neighborhood and agrees there on
geometric placements, so interpolation gives precisely the same
local degree.

Homotope in $H$ to the lifted graph walks of §1. The open
condition is on their four current graph positions. There are
no boundary solutions, and parameter collisions cannot occur
at positive-area solutions. Then keep the graph positions for
the neighborhood and the scalar, while interpolating their plane
projections uniformly to the selected actual paths with the
artificial closing segment. Compactness of the graph and the
strict margins on the isolating closure give the same exclusions
for large indices, with the areas of all solutions there bounded
below. The odd degree persists, by the usual moving-domain
homotopy property. No slot at a resulting root can lie on the
closing interval since its corresponding graph positions tend
to $V$. We have true rhombi of area bounded below on the original
curves, contradicting collapse.
