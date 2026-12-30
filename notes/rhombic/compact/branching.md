# Weak Rhombic Big Peg with infinitely many branches

[Weak rhombic Big Peg](../README.md) · Compact limits · Research draft

**First theorem.** Suppose Jordan curves $\Gamma_j$ surround one
fixed open disk and converge in Hausdorff distance to a compact
set $G$ of finite one-dimensional Hausdorff measure. If $G$
contains only finitely many distinct simple closed curves, then
$$
                         \liminf_j M(\Gamma_j)>0 ,
$$
where $M$ is the supremum of the areas of rhombi with all four
vertices on the curve. No order of the vertices on the curve
or containment of the sides is required.

For example, take a circle with finite or infinite trees attached
at a dense set of points, of summable lengths. Neither the number
of branch points nor the number of levels of branching is bounded.
The actual approximating curves can have unbounded lengths and
arbitrarily complicated returns along the limit. The hypothesis
on the number of circuits is on the limit alone.

**A second theorem allows infinitely many simple circuits.**
The same conclusion holds for a compact limit of finite length
with no nontrivial straight segment. It may have positive
length on lines and arbitrary arcs of rectangular hyperbolas.
See [Part VI](#gates) for the argument using totally disconnected
families of rhombi through typical fixed points, and
[Part VII](#without-straight-segments) for the extension when
these families can move. For example the second theorem covers
any finite-length compact limit covered up to a null set by
countably many nonlinear conics.

This is a research proof draft. It does not give a bound for all limits
of finite length or a universal constant for arbitrary curves.

## Proof guide

Assume a collapse $M(\Gamma_j)\to0$. The set $G$ is connected
by Hausdorff convergence. Such a continuum of finite length
with only finitely many simple circuits is a local dendrite.
The metric and decomposition we use are proved below.

We extend the [finite graph proof](networks.md),
abbreviated FG. Its edges can have infinite length but there
are only finitely many of them. In the setting here there
might not be a single relatively open edge interval anywhere.
We replace its dimension argument by cutting at finitely many
carefully chosen positions.

1. [A circuit with trees](#trees) extracts the space in which
   the degree will be computed. In the one-circuit case use
   $G$ itself. This part also gives the length and traversal
   tests from FG.
2. [Measurable rigidity](#measure) is an independent result
   about pairs on a set of finite length. Even if the admissible
   pairs have no interior, transversal pairs admitting rhombi
   are supported almost everywhere by the special conics of
   [Chapter Y](../../rhombic-big-peg.md#s-y-03).
3. [Cut selection](#wall) makes the scalar test vanish only
   when a vertex is at a specified cut with its diagonal
   transverse to the tangent there. A motion passing every cut
   tangentially cannot change the center or direction.
4. [Connected motions](#motion) shows why a finite choice of
   such cuts works. Fixing a typical vertex confines each
   connected motion to one of the explicit families in FG.
   Horizontal and vertical portions might at first seem able
   to alternate. An integral on the covering tree rules out
   such a change.
5. [The closing point and the cutoff](#closing) selects
   compatible signs, even in the presence of branches arbitrarily
   close to the point used for closing the extracted path.
   The last length comparisons and the degree transfer are
   those of FG Part III §§7–8, with the modifications explained
   here.

We use plane positions $A,B,P,C$ in positive geometric order,
with opposite pairs $A,P$ and $B,C$. When the positions are
in a lifted space, the displayed plane equations always use
their projections. References to FG with a section number
alone are to **Part III**. Section numbers within this note
restart in each part.

<a id="trees" name="trees"></a>

## I. The circuit and its trees

### 1. Metric and core

We record the underlying elementary continuum facts with some
details. Every compact connected set $K$ of finite length is the
image of a Lipschitz path. Indeed take maximal $\epsilon$-separated
finite nets in $K$. They have at most $3\mathcal H^1(K)/\epsilon$
points for small $\epsilon$, using disjoint balls of radius
$\epsilon/3$ and the distance function on $K$. Join pairs at
distance at most $3\epsilon$ and take a spanning tree. This graph
is connected by connectedness of $K$. The doubled tree tours have
uniformly bounded Euclidean lengths and converge along a subsequence
to the required path by arclength parametrization. This works for
every subcontinuum.

The intrinsic length metric on $K$ gives its compact topology.
Indeed the preceding parametrization is Lipschitz into this metric
as well. A shortest path exists between any two points by compactness,
and is simple between distinct ends. A collection of pairwise
disjoint connected subsets with pairwise disjoint closures except
possibly for shared ends and with intrinsic diameters bounded below
must be finite. This follows by taking their compact closures,
which contain rectifiable paths between their points, and adding
their lengths. These observations apply also to the path metric
on a finite union of copies of such continua joined at points.

There is a finite connected core graph $G_0$ containing all the
simple circuits, with the rest consisting of compact real trees
attached at single points of $G_0$. Here and below combine all
trees with the same root. For details, start with one circuit and
add the others together with simple joining arcs when necessary.
An arc with both ends in the graph built so far and interior off
it generates a new simple circuit by a simple return path in that
graph. Thus only finitely many such additions are possible. The
same argument applies to components of an added circuit outside
the current graph, using its circle parameter. It proves that
the process uses only finitely many edges. Every remaining open
component attaches at a unique point. Indeed the intrinsic length
metric makes open components path connected, and different
attachments would give another simple circuit. More explicitly
each point can reach the graph by a shortest path to it. Two
different roots reached from the same component by arcs avoiding
the graph until the last point would give a simple joining arc
by trimming the two terminal pieces and an interior route. Every
limit on the graph of points in that component is also this
unique root by taking shortest paths to the graph. Paths away
from the root in the resulting attached piece are unique since
it contains no simple circuit. This gives the tree description.
Their diameters tend to zero when distinct roots are used, by
finite length. Collapsing the trees gives a continuous retraction.

The case with no circuit is impossible. In that case the same
unique-path argument on $G$ makes it a compact real tree. A
walk there would be contractible. But continuous closed walks
in $G$ uniformly approximate the parametrized original curves,
by connecting close samples by short paths, and wind about the
disk center. The same approximation in the general case can use
finite concatenations of simple paths. The core projections are
then finite walks in edge parameters with the same winding.

If there is just one circuit $Q$, use $H=G$, with no seam, and
all the approximating closed walks. They are homotopic in $H$ to
a positive traversal of $Q$ since the winding is one. Use the
unicyclic length test below directly in this case.

### 2. A finite reduction even with infinitely many trees

Otherwise work in the covering tree of $G_0$, adjoining at every
lift of every root the corresponding isometric copy of its attached
real tree. This is a proper metric tree with the indicated covering
projection. On each finite part of the original cover compactness
after the additions follows from the vanishing diameters.

Apply the minimal essential interval construction of
FG §1 to the finite core walks. In lifting the
selected intervals keep all tree excursions of the original walks,
but cut at genuine visits to the two endpoint core positions.
For a constant core interval there take the last outgoing or first
incoming actual visit to its root as appropriate. Thus no hanging
tree at an endpoint is used. The lifted core images project
injectively except for the endpoint identification. Their intrinsic
lengths are bounded by the length of $G_0$. The full lifted images
lie in one fixed compact subtree after deck transformations. Take
a Hausdorff limit $T$ of these full images.

The projection of $T$ has finitely many multiple values, all on
the core. For the core this is exactly the argument on the original
finite covering tree. Open overlap on a core edge would persist
for large indices. For an off-core point two different preimages
would be in two different copies of the same attached tree.
Approaching that point on both copies requires entering both copies
at the very same projected core root at every sufficiently late
index. This is impossible by the core injectivity and the trimming
of the two ends. The same argument shows that over a multiple
core value only one lift can carry a nontrivial part of its attached
tree in $T$.

The limiting lifts of the selected endpoints remain distinct by
positive core girth and have identical projection. Choose among
all distinct equally projecting pairs in $T$ a pair $x,y$ at
minimum distance $p>0$. Then $[x,y]$ projects to a simple circuit
$Q$ based at $V$, oriented positively by reversing if necessary.
Trim the walks at the first visit just short of $y$ and the last
preceding visit just past $x$, as in FG §1.
These visits exist by the separating property of the covering
tree, starting with visits approaching $x,y$ in the chosen order.
Their omissions can tend to zero sufficiently slowly.

Retract these paths to $T$ by the metric nearest-point retraction,
moving them by $o(1)$. Their projections onto $[x,y]$ stay in
the corresponding trimmed interval. Retain in $T$ just $[x,y]$
and its branches attached strictly inside this interval. This is
closed. The omitted components are open, and the diameters of
branches based at distinct points of the interval tend to zero.
Adjoin the omitted short end segments of the circuit and identify
$x,y$ at $V$. Call the resulting compact unicyclic space $H$.

The walks in $H$ are homotopic there to a positive traversal of
$Q$. In the plane their projections are uniformly close, with
pauses allowed, to the selected actual paths closed across the
missing interval by straight segments tending to $\pi V$.
The omitted interval uses graph positions tending to $V$ itself.
The projection $\pi:H\to G$ is locally injective, also at $V$.
Indeed it is a local embedding off the identification, and only
finitely many projected values are multiple, each with finite
fiber. The point $V$ has no extra branch based at it. Small
branches can still accumulate there.

### 3. Length and compactness

At a positive cyclic rhombus of side $L$ on $Q$, paths of two
opposite slots to a common projected position cannot have total
length strictly less than $2L$. In the uncut case every such
connection contains one of the two circuit arcs between the
slots. In the cut case the proof of [X §2](../../rhombic-big-peg.md#s-x-02) applies verbatim with
$p$ above. In detail trim to terminal portions beyond $Q$ of
lengths $a,b$ with roots $R,S$. The circuit distance between the
initial positions is at least $2L$, so $d_Q(R,S)>a+b$. In the cut
tree the route between the roots omits a complementary arc longer
than $a+b$, giving distinct equally projecting points of distance
less than $p$. At the seam either endpoint copy as needed is
allowed.

Each connected component of the inverse image of an individual
line or nonlinear hyperbola branch is a compact simple lifted
interval, allowing singleton intervals. It is a subcontinuum
of finite length, thus path connected. Local injectivity into a
line precludes a triod, a circle or a reversal on any simple path.
One can also see surjectivity of a simple joining arc between
the preimages of the two extreme coordinates onto the entire
component by uniqueness of paths over a line. For a union of
two crossing lines the corresponding components are finite graphs.
There are only finitely many points over the crossing, and
away from them the same interval description applies to the
pieces reaching a point over the crossing.

There are at most countably many nondegenerate straight or
rectangular hyperbola tracks and only finitely many whose plane
diameter exceeds any fixed $d>0$. Indeed distinct maximal tracks
meet in finitely many points or are disjoint. Use their lengths.
Consequently all the compactness and long-track arguments in
FG §7 apply as soon as the indicated description
of the positive components is available. The smooth three-ray
exclusions there use genuine traversals. The next paragraph
gives their finite-length justification here.

#### Testing at almost every position of a smooth interval

On a straight or smooth simple support interval choose an interior
point $p$ where the total length of the trees attached on either
side at arclength distance at most $s$ from $p$ is $o(s)$ as
$s\downarrow0$. This holds at almost every point by differentiation
of the finite atomic measure of their lengths, omitting the finitely
many core vertices and projected overlaps. When the interval
is in a hanging tree, root it on a compact shorter
interval and include all adjacent branches, omitting where it
first meets the core. In a tree the off-interval components attach
at one point and have summable lengths. For the full projected
graph one can take the same good points before any lifts.

Use actual approximating graph walks on the full $G$. For a
fixed simple interval as above its interior coordinate can be
reached from its two ends, up to attached trees, as in the finite
case. To make this precise, choose a compact interior subinterval
away from core vertices and places where the two directions
could be joined off the interval locally. Include with it every
tree whose only attachment to the interval is in its interior.
Any path entering from elsewhere must enter through one end.
Retraction of these passages to the interval gives the usual
two maximal reaches from its ends. Their limits cover the
interval by Hausdorff convergence. Thus except at most one
additional coordinate, arbitrarily small intervals about the
chosen good point have traversals up to the intervening trees,
after subsequence extraction. Use countably many inner subintervals
and diagonal extraction. The point can be kept strictly within
one reach.

In a window of radius $s$ about a good point such traversals
deviate from the support by $o(s)$, first taking late curves
and then small $s$. A transverse test on finitely many slots at
such points therefore works by degree. For the three-ray test
choose a common dilation avoiding the null exceptional sets on
the three moving slots. This works also with one fixed slot,
using its actual nearby values. In the shrinking fan argument of FG §7
the point on the fourth line is available on a nontrivial
track or is a density point on that line at each stage,
as explained in Part IV. Select it on a positive length
set arbitrarily close to that position. The three other contacts
on the actual germs can thus again avoid all exceptional
positions. This suffices for that argument.

### 4. Transfer once the section has been chosen

The sets $X_\delta,Y_\delta$ and the quotient relation in
FG §2 have the identical compactness and interval
properties here. The proof of shrinking of the entire class of
a shrinking cyclic representative in §4 there also carries over.
Indeed if a pair of long lifted straight tracks starts on the
circuit, pass to fixed maximal tracks by the length bound. Their
intersections with $Q$ are intervals, since simple paths between
points of $Q$ stay on $Q$. Thus the same straight-germ argument
applies even with infinitely many tiny branches.

For a cut-free argument take any continuous anti-invariant scalar
on the quotient respecting the signs of sufficiently small cyclic
placements on $Q$, with the property that no lifted zero component
meets both the cyclic placements and the cutoff. In the cut case
also require that no such component meeting a cyclic placement
meets a slot at $V$. Then the clopen isolation, Tietze extension,
odd cyclic degree and moving open restriction of
FG §8 apply without change. The homotopy starts
with the simple circuit and moves in the fixed compact $H$.
Afterward keep the graph positions for the restriction and
interpolate the plane map to the true walk. All artificial
positions on the omitted interval are excluded because their
graph positions tend to $V$. All homotopy arguments use the
parameter circle, so no manifold structure of $H$ is needed.

In particular no seam work is needed for unicyclic limits.

<a id="measure" name="measure"></a>

## II. Measurable two-parameter rigidity

Let $K$ be a plane continuum of finite length. Products of its
length measure are used for pairs. For almost every ordered pair
$A,P$ with independent tangents, **every** completion to a
positive rhombus $A,B,P,C$ has the following property. In a
translated and rotated frame,
$$
       E=2xy=q\ \text{at } A,P,\qquad
       D=x^2-y^2=p\ \text{at } B,C.                          \tag{1}
$$
Each indicated irreducible support contains a positive length
of $K$ and has the given tangent at the contact. At level zero
the two slots use the two different lines, both of which carry
positive length. The tangent pairs at opposite slots are
independent and each tangent has nonzero dot products with
both incident sides. The same assertions hold in a finite
lift locally embedded in the plane with lengths preserved.

The assertion is relevant when the set of admissible pairs has
positive measure but may have empty interior. No area collapse
is assumed for this result.

### 1. A regular measurable system

Up to length zero $K$ is covered by countably many $C^1$ charts
in the sense of measurable subsets of regular $C^1$ arcs, with
the actual tangent. Use for instance a Lipschitz tour and the
one-dimensional area formula, and the chart restriction in
Part IV §1. A pair involving an exceptional position is
sent to a plane null set by the midpoint map. The same is true
for a pair with dependent tangents by the area formula.
Conversely a plane null set of midpoints costs a null set of
pairs with independent tangents, by local inversion on the
charts. Thus for the pairs in the assertion all completions
have regular charts and independent opposite tangents.

The nonzero dot products hold for all completions after
discarding another null set, by the argument of Part II §2
of FG. Apply it on each choice of four
compact $C^1$ arcs. It uses only lengths on those arcs and
the midpoint area formula, so restricting the contacts to
subsets of the arcs is harmless. We may also require the two
opposite tangents at every slot pair to be defined on their
charts and each position to be a density point of the portion
of the chart used.

Work in the two local midpoint charts. Write $s,t$ for graph
parameters of $A,P$, $u,v$ for those of $B,C$. The equation
$A+P=B+C$ defines a $C^1$ local diffeomorphism
$(s,t)\mapsto(u,v)$ on the extended arcs. Let $D_0$ denote
the measurable set in this chart where all contacts lie
in the chosen portions and give a rhombus. Discard null
sets freely on $D_0$. All scalar identities there can be
differentiated at its density points when derivatives exist.

Write $a(s),d(t),b(u),c(v)$ for the tangent angles in local
coordinates, and $T(\alpha)=(\cos\alpha,\sin\alpha)$.
At density points, differentiation while keeping $v$ fixed
gives
$$
 T(b)\ \parallel\
       \frac{T(a)}{(A-C)\cdot T(a)}
       +\frac{T(d)}{(P-C)\cdot T(d)} .                       \tag{2}
$$
Indeed at fixed $C$ the two distances from $C$ agree, so
the two differential displacements have the same dot product
with their respective radius vectors. Both displacements are
nonzero in this variation by the dot product bounds. Their
sum is the displacement of $B$. The same argument with
labels interchanged gives nonzero entries in the Jacobian
and its inverse. In particular any two distinct slot parameters
are local coordinates.

Use $C=A+P-B$ in (2), taking the appropriate local argument.
On smaller neighborhoods we have the relation
$$
         b(u)=H(A,P,B,a(s),d(t)),\qquad H_a H_d\ne0,          \tag{3}
$$
with a smooth function of the displayed inputs. Differentiating
the first fraction with respect to its angle gives a nonzero
vector perpendicular to $A-C$. This is not parallel to $T(b)$
since $A-C=B-P$ and the incident dot product is nonzero.
This proves the assertion for $H_a$, and the other is identical.
We next prove that the tangent functions admit differential
identities of all orders on $D_0$ up to null sets.

### 2. A Hölder estimate on large subsets

We can cover $D_0$ up to measure zero by countably many measurable
pieces on which $a(s),d(t)$ are each Hölder of exponent $3/4$
in their own variables. We prove that any positive-measure
subset has a further such subset of positive measure. Countable
coverage follows by taking the supremum of measures of countable
unions.

Work near a density point of the given subset, using that
subset in place of $D_0$. Scale the two input parameters by
nonzero constants to have $u_s=u_t=1$ at the point. Rescale
the two angle variables by fixed nonzero constants so the
absolute values of $H_a,H_d$ there equal one. Choose a small
square $[-r,r]^2$ centered there. The slopes of $u$ and the
two angle coefficients are uniformly close to their nominal
values. For any fixed sufficiently small $\epsilon>0$, we can
arrange that the complement of $D_0$ in the square has measure
less than $\epsilon^2 r^2$. Use the sets $S,T$ of parameters
in $[-r/2,r/2]$ for which the missing length of the respective
row or column in the square is at most $\epsilon r$. The
discarded lengths in those central intervals are at most
$\epsilon r$ each.

For $s_1,s_2\in S$ at distance $l<r/100$ take the change
$t\mapsto t'$ given by
$$
                         u(s_1,t)=u(s_2,t').
$$
On the central interval this is uniformly close in derivative
to the identity and moves positions by at most $(1+\epsilon)l$,
by taking the square small enough. We can choose $t_0,t_1,t_2$
in $T$ with two successive applications of this change and
with both pairs $(s_1,t_i),(s_2,t_{i+1})$ in $D_0$ for
$i=0,1$. Indeed use $t_0$ in $[-r/4,r/4]$ and discard
the exceptional sets and their inverse images of total
length $O(\epsilon r)$.

Subtract (3) at each pair with the same $u$. Since all positions
vary by $O(l)$ and the two angle coefficients are close to
their fixed signed values, the two differences
$d(t_{i+1})-d(t_i)$ equal a common signed multiple of
$a(s_2)-a(s_1)$ with magnitude factor between $1-\epsilon$
and $1+\epsilon$, up to errors at most $Cl$. Here the sign
is common and the two factors may differ within those bounds.
Summing gives
$$
  2(1-\epsilon)|a(s_2)-a(s_1)|
                      \le |d(t_2)-d(t_0)|+2Cl .
$$
The same estimate holds with the functions interchanged.
Thus for the maximum $\omega$ of their moduli on $S,T$
we have
$$
        \omega(l)\le\frac{\omega(2(1+\epsilon)l)}
                              {2(1-\epsilon)}+C' l .
$$
For small $\epsilon$ the coefficient times $[2(1+\epsilon)]^{3/4}$
is strictly less than one. Iterate to scale $r/100$, using
boundedness there. This gives the required Hölder bounds.
The retained subset of $D_0$ in $S\times T$ has positive
measure.

### 3. Differentiating an angle

Restrict to a piece from §2, using again $D_0$ for it. Take
almost any point of this set as basepoint. It is a plane density
point as well as a density point in the horizontal and vertical
slices through it, by Fubini. For this step only take coordinates
$$
       s=|A-B_0|^2-l_0^2,\qquad t=|P-B_0|^2-l_0^2,
$$
where $B_0,l_0$ are the position and side length at the
basepoint. These are separate $C^1$ changes with nonzero
derivatives by §1. They preserve the density and Hölder
properties. Use the original angle variables.

For two pairs within distance $O(r)$ of the basepoint with
the same $u$, hence the same $B$, we have
$$
                 t_2-t_1=s_2-s_1+O(r^2).                    \tag{4}
$$
Indeed at both pairs $|A-B|^2=|P-B|^2$. Replacing $B$ by $B_0$
after subtraction gives an error bounded by twice $|B-B_0|$
times the sum of the two displacements. This choice of coordinates
avoids any assumption about the regularity of the charts on
the gaps of the measurable sets.

Use the derivatives of $H$ at the basepoint as constants and put
$$
       f(s)=H_a a(s)+H_A\cdot A(s),\qquad
       g(t)=-H_d d(t)-H_P\cdot P(t).
$$
At these pairs (3) and Taylor expansion in the listed inputs
give
$$
             f(s_2)-f(s_1)=g(t_2)-g(t_1)+O(r^{3/2}),          \tag{5}
$$
since the $B$ terms cancel and the angle variations are
$O(r^{3/4})$.

In $[-4r,4r]$ take a set $S_r$ of rows of missing total
row-parameter length $o(r)$ such that each retained row
has missing column-parameter length $o(r)$ in $[-20r,20r]$.
This follows from density and Markov's inequality, and the
row zero can be included. For any $s_1,s_2,s_3,s_4$ there
with $s_2-s_1=s_4-s_3$ we obtain
$$
  |f(s_2)-f(s_1)-f(s_4)+f(s_3)|\le C r^{3/2}.                \tag{6}
$$
Indeed take $t_1=t_3$ within $[-r,r]$ and match the two
equal-$u$ pairs as in §2. The changes of variable are uniformly
bi-Lipschitz and reach within $[-20r,20r]$, since the two
partial derivatives of $u$ now have equal magnitude at the
basepoint. The latter also follows by differentiating the
side equality there in the constant-$u$ direction. We can
thus retain both matches in $D_0$. Now (4) gives
$|t_2-t_4|=O(r^2)$ and (6) follows from (5) and the Hölder
estimate for $g$.

For $|h|\le r$ let $L(h)$ be the average of $f(s+h)-f(s)$
over pairs in $S_r$ with this increment. Every such difference
agrees with $L(h)$ up to $O(r^{3/2})$. We have
$$
                    L(h+k)=L(h)+L(k)+O(r^{3/2})
$$
when all arguments are in $[-r,r]$, by choosing three positions
with the indicated increments, possible by the small missing
length. With $d_0=r/4$ average $L(v+h)-L(v)$ over
$-d_0\le v\le d_0$. For $|h|\le d_0$ this agrees with $L(h)$
up to the same error. The average is absolutely continuous
and its derivative almost everywhere is
$$
 \frac{L(h+d_0)-L(h-d_0)}{2d_0}
                =\frac{L(d_0)-L(-d_0)}{2d_0}+O(r^{1/2}).
$$
Consequently there is a slope $b_r$ with
$$
            f(s)-f(0)=b_r s+O(r^{3/2})
                      \qquad(s\in S_r,\ |s|\le r/4).
$$
On dyadic scales $|b_r-b_{r/2}|=O(r^{1/2})$ by taking a
common retained $s$ of size comparable to $r$. The slopes
converge. The resulting derivative is an approximate derivative
at zero, since in each dyadic annulus only a vanishing fraction
is omitted. This gives an approximate derivative for $a$
because $H_a\ne0$ and the position term is differentiable.

More precisely one may extend the Hölder angles of §2 continuously
from their restricted sets before this calculation. All comparisons
were made only at retained positions and give the same approximate
derivative there at density points. Interchange the inputs and
the two opposite pairs to get approximate derivatives of all
four angles at almost every tuple on countable restrictions.

### 4. Derivatives of every order

We give details about working on measurable restrictions. A
measurable function with a finite approximate derivative almost
everywhere on its domain is Lipschitz on countably many subsets
covering up to measure zero. Indeed restrict to points with
a common bound on the approximate derivative and a common
radius below which the corresponding slightly larger bound
on slopes holds from each point except on less than a tenth
of each centered interval. Two nearby retained points have
a common good comparison point within twice their separation,
which gives the Lipschitz estimate. Subdivide the domains as
necessary. On each piece extend the function Lipschitzly.
The derivative of the extension agrees almost everywhere on
the piece with the approximate derivative, by density.
Approximate derivatives can be taken measurable, for instance
using the limits of approximate difference quotients via
medians on shrinking intervals.

Use such restrictions for the four angles in the original graph
parameters. Null exceptions in any single parameter cost a null
set in the plane by the local diffeomorphisms of §1. Differentiate
(3) in the direction $\partial_s-(u_s/u_t)\partial_t$, using the
Lipschitz extensions just described at density points. This gives
$$
                 a'(s)=R\, d'(t)+S,                           \tag{7}
$$
where $R,S$ are smooth expressions in the positions and the
four angles. Indeed $u_s,u_t$ and all first derivatives of the
positions are smooth expressions in these data, since the
parameters are fixed graph coordinates, and we divide by the
nonzero $H_a$. The left side of (3) has zero derivative in the
chosen direction.

On a positive-measure subset take $d'$ bounded and keep all
earlier Lipschitz bounds and the smooth expressions on a small
regular compact neighborhood. In a sufficiently full rectangle
of this subset take the rows of more than three quarters
occupancy, retaining only points where (7) holds. Any two
such rows have a common $t$ at which to compare (7). This
proves a uniform Lipschitz bound for $a'$ on those rows,
since $u,v$ are locally Lipschitz and all four angles are
Lipschitz in their own variables on the restrictions. Every
positive-measure subset permits this argument, so as in §2
we have countable coverage up to measure zero. Repeat with
each slot. We may now differentiate these first derivatives
on the restrictions in the same fashion.

Inductively apply $\partial_s^{j-1}$ to (7) for $j\ge2$.
This expresses $a^{(j)}$ in smooth expressions in jets of
the angles of order at most $j-1$ and the positions. Indeed
$d'(t)$ is held fixed and the first derivatives of $u,v$
use only undifferentiated angles. The same comparison at
a common $t$ gives the next Lipschitz restrictions. This
proves the induction for all slots.

This use of jets requires no convergence of Taylor series.
At each finite stage take all identities on countably many
measurable pieces, using the chain rule on the indicated
Lipschitz extensions and differentiating at density points
of the pieces. The identities for mixed derivatives follow
as well, starting with the first derivative formulas from
the inverse midpoint maps. Repeated derivatives commute
formally since these formulas are obtained by differentiating
the two inverse equations with invertible Jacobians. Equivalently
use implicit inversion of the jets of the two sum maps.
Angle and graph jets depend only on their individual parameter
almost everywhere on the restrictions. At overlaps the
one-variable jets agree almost everywhere by uniqueness at
density points, successively for each order. Discarding the
countable union of null exceptions, both midpoint maps have
invertible formal jets and all the rhombus identities hold
as formal identities in the center variables.

### 5. The formal calculation

The calculation of [Y §3](../../rhombic-big-peg.md#s-y-03) applies
to the resulting formal power series. Here are the details
of the two places where it uses open intervals. With its
notation the coordinate changes are invertible at the basepoint.
The identities preceding (4) there use formal differentiation
and integration in one variable, yielding $F(\theta)$ and
$\chi(\rho)$, and
$$
       (4\rho^2-D)\chi'=U\cos(2\chi)+V\sin(2\chi).
$$
Suppose $\chi'$ is not the zero series. Divide in the Laurent
series field in $\rho-\rho_0$. Compare the coefficients of the
powers of $\theta-\theta_0$ as equations on the vector
$z=(\cos(2\chi),\sin(2\chi))/\chi'$. If two coefficient
vectors of $(U,V)$ are independent over the reals, then
$z=a+b\rho^2$ with constant vectors $a,b$, impossible by
$\det(z,z')^2=4|z|^2$ as in Y. Otherwise the constant vector
is nonzero since the constant equation has the term $4\rho^2$.
Every higher coefficient vector is a multiple of it and
comparison of the coefficient of $\rho^2$ forces that multiple
to vanish. Thus $D,U,V$ are constant. As in Y,
$F'(4F+F'')=0$ forces either $F$ constant or a linear
combination of the sine and cosine of $2\theta$, by formal
uniqueness for the linear equation. Substitution gives the
same contradiction to a nonzero constant coefficient vector.

Thus $\chi$ is constant. After the fixed rotation of Y,
multiply the equation in $v=4\theta$ through by $\sin v$.
Then $G=F\sin v$ satisfies $G_{vv}+G/4=0$. This gives
$F=p/\cos(2\theta)+q/\sin(2\theta)$ as a Laurent identity
with any singular term necessarily absent. The remaining
algebra of Y gives (1) as formal identities. In particular
each individual graph jet lies on the indicated conic,
since each graph parameter is a coordinate of a formal
diffeomorphism. On a line pair a jet uses a single line by
the integral domain property. Opposite slots cannot use the
same line because their tangents are independent.

### 6. From jets to supports of positive length

An irreducible support of the indicated type is determined by
the graph jet at a position. A line and a nonlinear hyperbola
are distinguished by the second derivative in graph coordinates.
A nonlinear irreducible conic has a formal graph jet of order
four shared by no other distinct irreducible conic, since
substituting a local rational parametrization into a quadric
gives a numerator of degree at most four. One can use lines
through a fixed point of the conic for the parametrization.
These determinations are measurable, also seen by solving
the linear equations on the coefficients of the quadric.

In a nonlinear pair the supports assigned by the individual
jets of the opposite positions coincide. For almost every
pair with this property that common support must carry positive
length. Indeed fix the first parameter and use one-dimensional
measure in the second, then Fubini. The same applies on the other
pair by the local diffeomorphism. There are only countably many
such supports, since distinct irreducible curves intersect in
length zero. When one pair is nonlinear and the other straight,
the nonlinear support determines the center and line directions,
hence the two lines. Null exceptions on this countable list
can be removed.

In the case $p=q=0$ the rhombus is a square at the given
tuple. On this measurable subset $B$ is the sum of two fixed
similarity images of $A,P$, by
$$
                     B=(A+P-J(P-A))/2
$$
in positive order. The two transformed tangents are parallel
and parallel to the tangent at $B$ at density points by this
identity. Use a common graph direction on small pieces, taking
$s,t$ now to be the abscissas after the two similarities.
Thus we have
$$
                     f(s)+g(t)=b(s+t)
$$
on a measurable plane set, with Lipschitz graph functions.
We recall why this forces straight supports of positive
length at almost every such pair.

It suffices as before to find the claimed conclusion on a
positive fraction of any positive-measure subset. In a very full
square $[-r,r]^2$ of the subset use rows in $[-r/2,r/2]$ missing
less than $r/100$ of the column parameters, with omitted
row-parameter length less than $r/100$. For two retained
rows $s,s+h$, $|h|\le r/4$, we have
$$
                  f(s+h)-f(s)=g(t+h)-g(t)
$$
for all $|t|\le r/2$ except a set of length at most $r/50$.
Thus any two such differences with increment $h$ agree
exactly. As in §3, three retained positions give additivity
of the common difference for small increments, so it is
linear there by boundedness. This makes $f$ affine on the
retained rows in sufficiently short intervals. Use the same
argument for columns. Keeping both types of good coordinates
retains positive area. On small rectangles the two affine
slopes must agree since their sum is a function of $s+t$
on a set of positive area. Thus $B$ too is on a line carrying
positive length. The same proof applies to $C$.

Finally at almost every such contact the tangent is that of
the indicated line, which is therefore the support of its
formal straight jet. Countable restrictions and the local
diffeomorphisms ensure that all the discarded tuple sets cost
only a null set of input pairs, even when considering all
completions. This proves the assertion.

<a id="wall" name="wall"></a>

## III. Finitely many transverse cuts

Here $H$ is a compact unicyclic length space as in Part I.
It consists of a rectifiable circuit and compact real trees of
summable lengths, with locally injective projection $\pi$ to the
plane preserving the length of simple arcs. Write $X=X_\delta$
for the compact positive placement space
$$
    A=m-he,\quad P=m+he,\qquad B=m-kn,\quad C=m+kn,\qquad
    n=Je,\quad |e|=1,\quad h,k\ge\delta>0 .
$$
The letters are positions in $H$ and the equations use their plane
images. Collapse the connected components of each fiber of $(m,e)$
to obtain $q:X\to Y$ as in FG. The classes in $X$
are products of compact intervals of straight motion in $h,k$,
allowing either or both to be a point. In particular $q$ is a
closed map to a compact metrizable space and the induced map from
$Y$ to $(m,e)$ has totally disconnected fibers.

### Choice of positions

At a regular point $a\in H$ use its unoriented unit tangent $\tau_a$.
In particular $a$ has order two locally, belongs to the interior of
a simple arc, and every simple arc through it in its interior has
the indicated tangent in plane coordinates there. At such a point
a straight track even with $a$ as an endpoint must be parallel to
$\tau_a$. These properties hold almost everywhere. The available
positions below form a set of full length measure. At each selection
we can discard an additional null set depending on earlier choices.

Use countably many compact simple arcs so that every compact simple
arc, up to endpoints, is covered by their interiors, with each inner
subarc in a tree contained in a member after local restriction. Take
the circuit subdivided at a few points and paths from the roots to
a countable dense set in each tree. On these use rational open
subintervals and a countable basis of open cones of unoriented
directions. Whenever the tangent belongs to the designated cone
on a positive length subset of the designated interval, select
one such regular position, subject to all exclusions. Include
at least three points on the circuit at the outset.

Write the chosen positions as $a_1,a_2,\ldots$. They separate $H$
into arbitrarily small pieces. Indeed every nontrivial arc contains
one in its interior. Cutting at the first $N$ gives finitely many
components with closures compact trees, and each incident cut is
a leaf of the corresponding closure. Their maximum diameter tends
to zero. Otherwise nested closed pieces have a nontrivial connected
intersection, which contains an arc and cannot contain a cut
in the interior of that arc. We use also the following property.
On an arc whose interior cuts all have tangent in a given closed
cone, almost every tangent is in that cone, by the selection rule.

At $a_i$ in a given slot use the test
$$
             |\det(\tau_{a_i},e_i)|\ge 1/N,                  \tag{1}
$$
where $e_i$ denotes the diagonal direction of the slot, either
$e$ or $n$. Take the closed subset of $Y$ represented by placements
at this cut satisfying (1). Call this one wall. Its specified slot
is fixed throughout each class in that wall, since any length motion
moving the slot gives a straight track at $a_i$ parallel to the
diagonal. Use all four slots and $i\le N$, writing $W_N$ for the
union of the walls. These are invariant under cyclic relabelling.

### Small pieces in the quotient

**Lemma.** For every $\epsilon>0$, for large $N$ there is a finite
partition of $Y\setminus W_N$ into relatively clopen sets of diameter
less than $\epsilon$, permuted by cyclic shift.

Take the finite products of four closed pieces in $H$ after the
first $N$ cuts. Join two products whenever they share a placement
whose class is outside $W_N$. A class outside $W_N$ lies in just
one component of this finite incidence graph, by connectedness of
the class and the closed cover. This gives the required relatively
clopen partition since the images of the finite closed unions are
compact.

Suppose the diameter conclusion fails on a subsequence. Join
witnesses by chains of products in the incidence graph. They give
paths in $H^4$, using placements outside $q^{-1}(W_N)$ at all the
joins and at the two ends, and connecting them inside each product
by the four simple paths with constant paths allowed. These paths
are uniformly close to $X$ as sets, in the sense that the supremum
of the distance of their points from $X$ tends to zero. On the
connecting portions the direction $e$ computed from $AP$ differs
by $o(1)$ from that at either join, since $|AP|\ge 2\delta$ at
the joins. A slot passing through one of the first $N$ cuts does
so at a join or endpoint, or on a constant portion with such a
join or endpoint. This uses the leaf property. Thus a visit to
a cut has tangent within sine $1/N+o(1)$ of its diagonal direction
there.

Pass to a subsequence with initial placement converging and
write $e_0,n_0$ for its limiting frame. Suppose the directions do
not converge uniformly to $e_0$. For any sufficiently small fixed
$\sigma>0$, follow the paths to the first time
$|\det(e,e_0)|=\sigma$ and pass to limiting endpoints in $X$.

For each of the four slots choose a simple arc between the two
limiting positions, on which almost all tangents are within sine
$\sigma$ of the relevant initial direction. Here are details of
the limiting assertion. The actual slot paths contain simple arcs
joining their endpoints. In the attached trees the route is
unique, and between distinct circuit roots pass to a subsequence
for the choice of the circuit interval. A limit of the routes
contains an arc joining the limiting positions if they differ.
Every fixed interior cut of this arc, except possibly the two
limiting circuit roots, belongs to all sufficiently late routes.
In a tree this follows by separation, and on the circuit by
convergence of the chosen intervals. This remains true if a
limiting interval goes once around the circuit, in which case
a surplus loop can be deleted. The cut conditions and the
selection rule give the assertion.

Let $L(\sigma)$ be the total length in $H$ where a tangent exists
and makes sine in $(0,\sigma]$ with $e_0$ or with $n_0$.
Then $L(\sigma)\to0$ by finiteness of length. The changes of
both $A$ and $P$ normal to $e_0$ are at most
$\sigma L(\sigma)$ by integration on the chosen arcs.
In particular
$$
             2\delta\sigma\le 2\sigma L(\sigma),
$$
which is impossible for small $\sigma$. Excluding zero from the
interval in this estimate matters when a straight track is long.

So the directions do converge uniformly. Applying the same
argument to arbitrary initial portions, now with sine bound
zero in the limit, gives zero limiting change in the $n_0$
component of $A,P$ and in the $e_0$ component of $B,C$.
Consequently $m$ converges uniformly to its initial value.
A Hausdorff limit of the paths is a connected subset of a single
$(m,e)$ fiber in $X$, joining the two limiting endpoint placements.
They belong to one class, contrary to the assumed separation in
$Y$. This proves the lemma.

### Obtaining the sign

Suppose prescribed signs on compact subsets of $Y$ are consistent
and are negated by a cyclic shift. Choose $\epsilon$ smaller than
the distance between opposite prescriptions, and smaller than the
minimum displacement of any nonidentity cyclic shift. This is
possible since the direction rotates by a quarter turn at each
shift. Take the partition for large $N$.

A prescribed set may itself meet a wall, so we explain how to avoid
zeros there. Use an invariant metric. Choose fixed open neighborhoods
of the two prescribed sets with disjoint closures and respecting
the sign symmetry. Take $\epsilon$ also smaller than the distance
between those closures. Give each piece a sign agreeing with any
such neighborhood it meets. The remaining choices can be made
equivariantly since no piece is stabilized by a nonidentity shift.
The signed pieces are relatively open in the open complement of
$W_N$. Unite them with the corresponding open neighborhoods.
The two open sets so obtained are disjoint, interchanged by shift
and together contain $Y\setminus W_N$ and the prescriptions.
The difference of distances to their respective complements,
with the sign chosen appropriately, is the desired continuous
scalar. It has no zeros except on the finite list of walls.
If actual values $\pm1$ are required, rescale and truncate using
compactness of the prescribed sets.

<a id="motion" name="motion"></a>

## IV. What a transverse cut can carry

Use the notation of Part III. All generic choices
are for length measure on $H$, or for its product. A finite length
tree is covered up to a null set by countably many arcs. For
example take the increasing subtrees spanned by finite nets.
Their total lengths are bounded. The complementary components
have diameters summing to at most the total length of the unused
edges in the union, since the dense tree paths approach every
point. This sum tends to zero and covers the residual ends.
Use arclength charts on those countably many arcs. In the plane
products involving a length-null exception have zero area
measure in dimension two, also seen by using a Lipschitz tour
of the entire set and the one-dimensional area formula.
We use the ordinary Lipschitz area and coarea formulas, including
the slicing bound for finite Hausdorff measure.

At almost every point of an arc, the total length of all branches
based within arclength $s$ of that point is $o(s)$. This is
differentiation of a finite atomic measure on the arc. Localize
to tree neighborhoods to make the attachments single-rooted.
Consequently at almost every $X_0$, in the signed arclength
coordinate $u$ along its arc based at $X_0$, all positions $X$
approaching it have the expansions
$$
  X-X_0=\tau u+o(|u|),\qquad d_H(X_0,X)=|u|+o(|u|),           \tag{1}
$$
using the root coordinate for attached positions. Here the first
difference is in the plane and $\tau$ is the oriented unit tangent.
The same expansion with the appropriate derivative holds for
each fixed Lipschitz scalar on $H$ at almost every such point.
There is no branch at $X_0$ itself. Countable simultaneous
conditions are allowed.

Use principal assignments with the supports of FG §2. All four
individual supports must carry positive length of $\pi H$.
There are countably many individual lines and nonlinear conics
of this kind, since distinct ones meet in length zero. There are
thus countably many choices of geometries, meaning assignments
of these full supports to the four labels. A track is a connected
component of the inverse image of one line or one nonlinear
hyperbola branch. Use one nontrivial compact track per slot,
with one exception. At the cut slot itself allow also a single
fixed point if it is a length density point of $\pi H$ on the
indicated support and is neither a branch point nor the seam.
This exception is needed because a positive-length intersection
with a line need not contain an interval about the chosen cut.
Require the chosen cuts to be such density points on every
listed support to which they belong and avoid the seam, all
branch points and all multiple values. These are full-measure
requirements. With countably many cuts there are still only
countably many assignments with tracks.

For the parallel case opposite levels differ. For a zero-level
conic the two assigned lines are different. As in FG §3 take
all classes having a representative on the four tracks,
allowing the straight motions within such classes.

**Cut lemma.** For almost every choice of $A_*$ in $H$, consider
the wall given by $A=A_*$ and
$$
                    |\det(\tau_{A_*},e)|\ge\lambda>0.          \tag{2}
$$
Every nontrivial component in $Y$ of this wall is contained in
the image of a single principal assignment. We can require this
simultaneously for countably many positive cutoffs and thresholds.

### 1. Slicing at a fixed vertex

For almost every $A_*$ the plane tuples of the entire inverse
image of the wall have finite length in the product plane metric.
Indeed using $B,C$ as parameters we have
$$
       (A-(B+C)/2)\cdot(B-C)=0,\qquad P=B+C-A .                \tag{3}
$$
On $C^1$ charts for $A$ its arclength parameter is locally a
Lipschitz function of $B,C$ by (2). Here and below such charts
may agree with the arc and its derivative just on a measurable
subset. They cover up to length zero by one-dimensional
differentiability and restriction to compact subsets with uniform
first-order remainders and continuous derivatives, interpolating
the gaps by cubic Hermite interpolation.

Restrict $A_*$ to a compact chart piece and subdivide using
finitely many direction windows covering (2), with a uniform
transversality bound for the extended tangent throughout each
small parameter interval for the directions in the corresponding
window. Use the implicit scalar in (3) there, where
$|B-C|\ge2\delta$. On the attainable pairs in that window
it is Lipschitz, by the mean value theorem. The product of two
copies of the plane image of $H$ has finite two-dimensional
Hausdorff measure, by a Lipschitz tour. Slicing by this scalar
gives finite length in $B,C$ at almost every value, and $P$ in
the plane is then obtained by addition. Also a prescribed null
set of pairs in two-dimensional measure contributes only a
length-null subset of the slice at almost every value.

Every compact connected part of the lifted wall admits
rectifiable joining paths in $H^4$. For detail, endow $H$
temporarily with the infimum of the total plane distances on
chains of intrinsic steps shorter than $c>0$, chosen so that
balls of radius $3c$ have injective projection. This metric
agrees locally with Euclidean distance and is compatible with
the topology. Indeed exiting any intrinsic ball of radius
less than $c$ incurs a positive cost by the first exit step
and injectivity on the larger ball. In the resulting product
metric the entire inverse image of the wall has finite length
by a finite chart cover. A compact connected subset thus
admits rectifiable joining paths. The finite-net tree tour
argument works also here, taking limits of the uniformly
bounded tours on the nets with steps tending to zero, or
embedding the compact metric space isometrically in a Banach
space first. Such paths are rectifiable in $H^4$ since each
coordinate path has its plane length. Indeed within an
injective chart its intrinsic endpoint distance is bounded
by the plane length, by taking a simple arc in the trace
between the two endpoints. Subdivide paths within these
charts.

Take the entire inverse image of a component of the wall in
$Y$. It is compact connected since the quotient has connected
fibers. In this inverse image $A=A_*$ throughout by (2).
If $P$ is fixed in plane positions, $(m,e)$ is fixed, so
the component in $Y$ is trivial. We henceforth suppose $P$
moves.

We use the measurable conic calculation of Part II. For almost every pair
of arc positions $A,P$ with independent tangents **every**
completion is regular and carried at these two slots by the
same level of a rectangular hyperbola, with a perpendicular
pair of lines allowed at level zero. The supports in that
calculation carry positive length and belong to a countable
list. For a nonlinear support a generic point of it belongs
to no other listed support. For a line a generic point can
also be used to exclude all intersections with other supports.
We require the calculation both as stated and with $B,C$ as
the independent pair. In this paragraph and below a pair
called generic is a product-measure choice. Thus even when
the fiber of possible completions over a particular pair is
large, the assertion about every completion is essential.

### 2. Nonlinear positions

For almost every fixed $A_*$ the preceding pair assertion holds
for almost every $P$. Moreover for positive measure of $P$ to
have tangent parallel to that of $A_*$, the latter direction
must be one of the countably many atoms of tangent direction
on $H$. At almost every position of a nonlinear conic support
this alternative is excluded. Thus if $A_*$ lies on such a
support, the entire connected image of $P$ lies on the same
support. Indeed any open part of the image off the support
has positive length by connectedness and a distance test.

If $A_*$ is on none of the listed supports and has no atomic
direction, this reasoning excludes motion altogether. We
record why a tangent direction atom alone, without a straight
support at $A_*$, gives no further case.

### 3. A horizontal tangent at the cut

Take one of the countably many atomic directions to be horizontal,
and require $\tau_{A_*}$ horizontal. Thus $y_P\ne y_A$ and
$x_B\ne x_C$ by (2). On the fixed wall we have the following
differential alternatives almost everywhere along every simple
rectifiable joining path, in the sense of derivatives in path
arclength.

1. If the tangents of $B,C$ are both horizontal, then
   $\dot y_P=0$ and $\dot x_P=\dot x_B+\dot x_C$.
2. If they are parallel but nonhorizontal, then $\dot P=0$,
   and $A,P$ are reflected positions across a line through
   $B,C$ carrying positive length.
3. If independent, then the measurable conic result applies.
   The support for $A$ must be a horizontal line, that for
   $P$ is vertical, and $\dot x_P=0$. The supports for $B,C$
   have nonhorizontal tangents here.

Here is verification of the alternatives. In the product of the
$B,C$ charts take the measurable set on which (3) gives the
actual $A$ on its designated chart portion with horizontal
tangent and $P\in\pi H$. Use its density points. The chart of
$A$ may be extended as in §1. On this set the plane position
$P$ as a function of the two variables has rank at most one
almost everywhere, by the area formula. If the two tangents
are parallel to a nonhorizontal vector $v$, the derivatives of
$B+C$ span this direction, whereas $A$ has horizontal derivative.
Thus the derivative of $A$ in the parameter direction giving
$dB=v,\ dC=-v$ is zero. Differentiating (3) gives
$(A-m)\cdot v=0$, so $B-C$ is parallel to $v$. For almost every
such pair the common line carries positive length, by fixing
$B$ and using its tangent line. At fixed $A$, differentiation of
(3) now forces $\dot B+\dot C=0$, since the change of $B-C$
is parallel to $v$. This is alternative 2.

For independent tangents apply the conic result with $B,C$
as input. Exclude the null set of cuts on nonlinear supports
at horizontal tangencies and on other supports not tangent
to the chart, using §1. On the resulting line pair $A,P$
use different lines. In the perpendicular pair or nonlinear
conic of the other slots, horizontal tangencies cost a null
set of pairs. Each vertical line specified for $P$ is in
a countable list, so the derivative assertion follows by
differentiating at accumulation parameters on that line.
All null sets just used for $B,C$ contribute only length
zero on the fixed slice by §1. Along a simple path the
nonzero velocity in the plane tuple is detected by the
$B,C$ coordinates by addition. This proves the alternatives.

Suppose first $A_*$ belongs to no listed line or nonlinear
support. Then $P$ moves on a single horizontal line by the
first two alternatives and rectifiable joining paths. This
line contains a nontrivial interval of $H$, so is among a
countable list. Alternative 2 would place $A_*$ on the
reflection of that line across one of countably many lines.
At a generic position outside all line supports this is
impossible. Hence $B,C$ move horizontally as well, and both
must move nontrivially. Indeed fixing one leaves the other
on a horizontal line and a fixed circle centered at $A_*$.
Their heights and that of $P$ are thus from countable lists.
By addition the same holds for the height of $A_*$. We
have excluded all these horizontal lines at the outset,
unless they carry positive length. So this case is impossible.

It remains to treat $A_*=(a,0)$ on a fixed horizontal line
carrying positive length. We will prove that the entire image
of $P$ uses a single horizontal or vertical line. The derivative
alternatives by themselves would still allow repeated changes
between those two directions.

### 4. Excluding a change of direction

On the covering tree of $H$ define the Lipschitz function
$$
           \Phi(Z)=\int_{[Z_0,Z]}
                        {\bf1}_{\text{horizontal tangent}}\,dx       \tag{4}
$$
along the unique arc from a basepoint. On any simple arc its
derivative is the indicated part of the horizontal derivative,
by additivity of oriented integrals. Use (1) also for this
function in countably many local charts of the cover. Lift
$B,C$ along rectifiable paths. The three alternatives imply
$$
                   x_P-\Phi(B)-\Phi(C)=\text{constant}        \tag{5}
$$
on such paths. Indeed the differentiated identity holds almost
everywhere and the functions are absolutely continuous. The
exceptions for (1) in the two slots cost nothing by §1.

Fix now **one** position $P_0=(x,y)$ with $y\ne0$.
The following statements hold for almost every $a$. All uses
will be for countably many fixed positions. We may suppose
$a\ne x$. At every solution over $P_0$, $B,C$ are regular
positions satisfying (1) also for (4). Indeed
$$
           (a-x_B)^2=|P_0-B|^2-y_B^2                         \tag{6}
$$
and likewise for $C$. Away from $a=x_B$ this expresses $a$
locally as a Lipschitz function of $B$ on countably many
pieces. At equality use $a=x_B$. All exceptions of length
zero can thus be discarded.

At almost every $a$ all these possible $B,C$ are differentiable
in $a$ on countably many measurable pieces, with derivatives
in their respective tangent lines. On a $C^1$ parameter chart
each formula in (6) is $C^1$ wherever its square root is strictly
positive, and on the separate equality set use the abscissa.
Critical values have measure zero. Use the local inverses,
restrict to the actual solutions and differentiate at density
points of the restricted sets for the two slots simultaneously.
In particular
$$
                    \frac{dB}{da}+\frac{dC}{da}=(1,0).        \tag{7}
$$
So both tangent lines cannot be parallel to $BC$. That would
make $BC$ horizontal, forcing $a=x$.

For this fixed $a$, all nearby solutions at **varying** $P$
satisfy, near each one of the solutions $(B_0,C_0)$ at $P_0$,
$$
       |B-B_0|+|C-C_0|=O(|P-P_0|).                           \tag{8}
$$
Otherwise normalize the two displacements by the left side
and take a limit. By (1) we get two nonzero opposite vectors
in the two tangent lines. By (3), since the change of $B+C$
is negligible on this scale, both are perpendicular to
$A-(B_0+C_0)/2$, hence parallel to $B_0-C_0$. This is impossible.
It gives local isolation at fixed $P_0$ and therefore finiteness
of the solutions in $H$ by compactness.

At each of these solutions either both tangents are horizontal
or neither is. Indeed the ordinates of all horizontal tangencies
form a Lebesgue null set by the area formula in one dimension.
As $y_B+y_C=y$, a horizontal tangency at $B$ would place $y_C$
in a fixed null set, thus except on a set of length zero of
$C$ positions its tangent must likewise be horizontal. Use (6)
and interchange the two labels as needed.

Moreover two solutions of **different** types cannot have
the same value of $\Phi(B)+\Phi(C)$ for this $a$. On the
pieces used in (7) the derivative of this sum is one in the
horizontal case and zero in the other. Equality of two such
values can only occur on a null set, by differentiation on
the coincidence set. This is a countable set of tests, also
allowing all choices of lifts for (4).

Use any one rectifiable path in the inverse image of the
component under consideration. If its $P$ image contains
$P_0$, all solutions on it over $P_0$ therefore have the same
type, by (5). By compactness, (1), (5) and (8), as $P$ in
this image approaches $P_0$ we have
$$
       y_P-y=o(|P-P_0|)\quad\text{in the horizontal case},
       \qquad x_P-x=o(|P-P_0|)\quad\text{otherwise}.           \tag{9}
$$
In the first case add the two ordinate estimates. In the second
both primitive changes have zero derivative. The estimates apply
to all approaching sequences on the path.

Use a countable collection of test intervals in $H$ as follows.
Take the paths between points of a countable dense set in small
tree neighborhoods. Each compact inner subarc of a simple arc
in such a neighborhood is contained in one of the paths, by
extending into the two open components beyond its ends. Include
all subintervals with rational endpoints in fixed coordinates
on these paths. Every simple arc not lying on one horizontal
or vertical line contains such a subinterval with the same
failure. To see this use local injectivity and overlaps, then
extend the ends of a small nonconforming inner subarc slightly.

For each such test interval away from $y=0$ which fails the
line condition, there is an interior point violating the
alternative (9) on the interval. Otherwise in arclength parameters
let $E$ be the relatively closed set of interior points with no
neighborhood lying in one such line. Around each point of $E$
all secants based there are in a narrow closed cone about one
of the two axes for some positive radius. If $E$ is nonempty,
Baire on $E$ gives an open interval meeting it where the cone
and radius can be fixed on $E$. Take the interval shorter than
this radius. Every complementary interval therein follows the
chosen axis by its endpoint in $E$. At almost every point in
$E$ itself the tangent follows that axis by (9). Integration
gives one straight interval, a contradiction.

Use one violating position $P_0$ for each of the countably
many tests. The entire lifted component has a rectifiable tour
by §1. Thus (9) for that tour excludes every such interval
from the $P$ image. This connected image is a single horizontal
or vertical track or part of one. Indeed any two of its points
can be joined by a simple arc within it, and a nondegenerate
straight interval fixes the line. This proves the claim in §3.

### 5. Fixing the remaining levels

In the horizontal alternative $P$ is on a line $y=d\ne0$ from
a countable list, since it moves. The sum $y_B+y_C=d$ is fixed.
At almost every height $b$, both levels $b,d-b$ have finitely
many positions in $H$, by the one-dimensional area formula.
For fixed $B,C$ there is only one possible cut $A=(a,0)$ by
(2) and (3). Thus for almost every $a$, the possible $y_B$
have measure zero by Fubini. Here and in the next application
the relations with the cut and level are measurable by compact
projection, using compact parameter restrictions if needed.
The level is constant on our connected set. We have the four
parallel lines. The $B,C$ levels differ since otherwise $BC$
horizontal would fix $x_P=a$ and hence $P$. Both slots move
since fixing one restricts the other to a circle and a line.

In the vertical alternative $A,P$ are on the two different lines
of a zero-level conic. The position of the vertical line belongs
to a countable list. Thus in this and the nonlinear case we have,
in fixed coordinates from a countable list,
$$
          E(A)=E(P)=q_0,\qquad E(X)=2x_Xy_X .
$$
In the line case the origin is the intersection, and $A$ is
different from that point by generic choice. Consequently
$$
       D(B)=D(C),\qquad D(X)=x_X^2-y_X^2 ,
$$
by the rhombus identity. For almost every $p$, $D=p$ has only
finitely many positions in $H$, by the same area formula.
For fixed $B,C$ the perpendicular bisector intersects $E=q_0$
in finitely many possible $A$ positions satisfying (2). In the
line case the bisector cannot contain the cut line. Thus again
for almost every cut the possible levels have measure zero.
The common level $p_0$ is fixed on the connected set.

For $p_0\ne0$ both tracks are nontrivial, since fixing one
of $B,C$ restricts the other to the intersection of its conic
and a circle centered at $A$. The connected set is in a single
principal assignment. At $p_0=0$ the same nontriviality holds
and the line pair may require attachments.

Indeed both $B,C$ on the same line require $m$ on that line,
hence only finitely many possible $P$ positions. The condition
is a line constraint on $P$, transverse or with finite
intersection with the assigned support. We exclude $m=0$,
which would force $A$ onto a line of $D=0$, a null exception.
Away from the exceptional $P$ positions the slots use distinct
lines of $D=0$ with a definite assignment to the labels and
to lifted tracks. At an exceptional $P$ position we have
$B,C$ on one common line, allowing one of them to be the origin.
Their connected motions in that fiber are straight intervals
collapsed to single classes. We explain why changing the
assignment through those classes is impossible.

Take a rectifiable tour as before. At a passage with $P$
constant on the exceptional set, the connected interval in
the other length can reach a distinct-line assignment only
at an anchor with one slot at the origin and the other at
$2m$. Which slot can reach the origin is fixed by the direction
of the oriented diagonal and positivity of its length. The
anchor, if present, is unique in the class by injectivity
of the straight tracks. At each lifted origin there is at
most one maximal track of the other line containing that
position. Thus all limits from distinct-line assignments
give the same assignment there. For full detail the $B,C$
images lie in fixed connected components over the union
of two lines. Each is a finite graph by the track observation
in the extraction. Hence there are only finitely many possible
individual tracks. The preimage on the tour of the finitely
many exceptional $P$ positions is closed and $P$ is constant
on each of its connected components. Each such component
has an endpoint approached by ordinary positions since the
tour is nonconstant in $P$. It maps into one class in $Y$,
with the anchor just described. The finitely many closures
of the ordinary assignments in the component in $Y$ therefore
cover it and are disjoint by uniqueness at anchors. Only one
occurs. Both individual tracks are nontrivial since on any
moving ordinary portion fixing one position would again fix
the others up to finitely many choices. This completes the
cut lemma.

### 6. Intersections of the walls

We spell out how to choose the cuts and assemble the conclusion.
We can avoid any countable list of classes, since on a wall
the indicated slot is fixed on its entire class. Include the
exceptions of the principal assignment argument. In particular
mark all endpoints of nontrivial maximal tracks, all branch positions,
all multiple values, the crossings of all distinct supports
and all origins of pairs of lines in the assignments. Mark
only the indicated points on each track. There are countably
many marks. Branch points are countable by using three points
of a countable dense set in different local directions in tree
charts. Use all classes with representatives in a principal
assignment having two marked positions. There are countably
many by fixing the two positions, as in FG.
For fixed opposite positions this uses the fact that in a
principal assignment the other two supports cannot both be
one common straight line.

Any two distinct walls at a stage have finite intersection.
To ensure this choose each cut regular for the coordinate
projections of the previously chosen walls in $X$, simultaneously
for the countable thresholds and cutoffs. The finite length
statement of §1 gives finite fibers almost everywhere. For
clarity use the plane tuples there and apply the slicing
bound with target the position on each simple subarc of $H$,
using countably many bi-Lipschitz pieces for the parameter.
Plane positions have finite multiplicity. If two walls meet
then all representatives satisfy both cut constraints by (2).
No two labels can have the same cut position at positive area.

We check that two nontrivial wall components containing a common
class must use the same principal assignment. Each generic
cut avoids every marked position, and its support in a principal
assignment is uniquely determined if it exists. For adjacent
cuts the class is a singleton by (2) in the two slots. The
geometry is determined by the two cut supports. Two parallel
lines force the parallel assignment. A nonlinear support fixes
the frame and its level, and the other cut fixes the remaining
level. Two lines of a fan in adjacent slots meet at the fan
origin and determine the axes. Zero conics use the two different
lines, so the individual line for the slot opposite each cut
is fixed as well. The tracks are determined by the positions.

For opposite cuts the class too can be required to be a
singleton. In any one earlier wall there are at most countably
many nonsingleton classes by the finite length of its inverse
image, since their disjoint intervals of motion have positive
length. Exclude these classes when choosing later cuts. With
two opposite cuts, parallel lines again force the parallel
assignment, or the frame is fixed by the nonlinear support or
the perpendicular line pair. The two remaining positions then
give the remaining levels. If one is at the common origin of
a pair of lines, the other determines the individual lines.
Thus the assignments still agree.

Finally connected subsets of the finite union of compact
walls with pairwise finite intersections cannot pass between
components of different assignments. Use the compact component
spaces of the individual walls. Identify elements meeting at
common classes. Only finitely many elements are involved and
the resulting space is totally disconnected, since the component
spaces have clopen bases and a finite identification preserves
that property. The continuous map from the union of the walls
to this space takes each connected set to a point. A singleton
component at a common class cannot change the assignment by
the same uniqueness there.

The scalar supplied by Part III has its zeros
inside this union. Every connected component of the lifted zero
set is therefore in one class, or in the saturation of a single
principal assignment. In the latter case replace any shifted
representatives by their anchors. This is continuous on the
component by compactness and uniqueness of representatives
in the assignment. Indeed two positions on distinct parallel
lines, different lines of one zero conic or one nonlinear
hyperbola determine their length uniquely when the center
and diagonal direction are fixed. For a nonlinear support the
half-length is determined by substitution except if the full
diagonal line belongs to that support, which is impossible.
All the excluded countable classes of FG can
be omitted in this construction.

<a id="closing" name="closing"></a>

## V. The seam and the cutoff

If Part I uses no seam, designate any point of order two
on the circuit as $V$. We can impose the same avoidance
condition there even though the whole walk is genuine.

The two germs at $V$ belong to the simple circuit $Q$, without any tree based at
$V$ itself. There can be trees arbitrarily close to $V$.

We recall the input from Parts III–IV. In a positive window
$h,k\ge\delta$, write $q:X\to Y$ for the component quotient
over $(m,e)$. A **geometry** means the four assigned full supports
in FG §2, using individual lines on a zero
conic, the whole level on a nonlinear conic, and the given four
levels in the parallel case. Use geometries with positive
length on all four supports. This is a countable list. Let $Z_g$
be **all** placements on the four supports of $g$ in $H$, with
no restriction on the tracks or branches. Write $Y_g=q(Z_g)$.
All these sets are compact.

For any consistent disjoint compact prescribed signs in $Y$,
interchanged by a cyclic shift, Parts III–IV give a continuous
scalar negated by shift and respecting the signs, with the following
property. Each connected component of its lifted zero set is in
one class, or lies over $Y_g$ for a single geometry, with anchors
on fixed tracks in all four slots, allowing the one fixed
cut exception of Part IV.
In this second case every length motion is a standard attachment
of FG §3. That is, one pair uses the two lines
of a zero conic and one member is at their intersection $o$ at
the anchor. The pair can then move on the line through $o$ and
the other member. The reflected pair stays fixed.

In fact $q|Z_g$ is always one-to-one. On a fixed diagonal a
nonlinear support meets the line in at most two points, and two
different specified lines cannot both contain the diagonal.
Hence the anchor lengths are unique. The lifts at those lengths
are unique in a given class. Thus $q|Z_g$ is a homeomorphism onto
$Y_g$, and a connected subset there has a connected set of anchors
even when its members admit other, incidental length motions.

We will give signs ensuring both the cutoff and seam conclusions
of Part I §4. The idea is to guard only classes
which meet both the seam and the cyclic placements at first.
Outside fixed neighborhoods of these classes only finitely many
geometries can carry a zero component between the two sets.
Now each geometry can use its own signs on the seam.

### 1. The signs where the seam already meets the circuit test

Let $\mathcal C$ be the classes with a cyclic representative on $Q$
and $\Sigma$ the classes with a slot at $V$. Both are compact.
On $\Sigma$ the label of $V$ is unique within a class, since its
projection lies on just one of the four open rays from $m$. Call
the sign positive for $A=V$ the default. Everywhere use cyclic
shifts, negating on one shift. A **circuit seam** means a single
representative which is cyclic on $Q$ and has a slot at $V$.
This is stronger than membership in $\mathcal C\cap\Sigma$.

We use one global choice of sign of the successive-gap test
$$
                    \max(g_1,g_3)-\max(g_2,g_4)                \tag{1}
$$
on sufficiently small cyclic placements. These signs descend
to classes, by straight interpolation on $Q$ as in
FG §4. Also, as cyclic representatives shrink
the entire classes shrink, uniformly in the cutoff, by
Part I §4.

Call a circuit germ at $V$ usable if it is a straight interval
or lies on a nonlinear rectangular hyperbola. If neither germ
is usable, no length motion at $V$ is possible. Every class in
$\mathcal C\cap\Sigma$ has a circuit seam representative.
Use the first-hit construction of FG §4 just
on $Q$. This gives clopen signs on $\mathcal C\cap\Sigma$
compatible with (1) near zero. Indeed all cyclic representatives
of such a class are joined by interpolation on $Q$ keeping the
slot at $V$. There will be no geometry-specific seam requirements
in this case.

Otherwise call a usable germ $R$, choosing a straight one if
available. By reflecting the plane and reversing the traversal
if needed, take $R$ outgoing. Call the other germ $L$. Put
$V=0$ in plane coordinates with $R$ tangent to the positive
horizontal ray. In the convention $A=V$, a tiny circuit seam
has the first $i$ slots of $B,P,C$ on $R$ and the others on $L$.
The signs of (1) are positive for $i=0,2$ and negative for
$i=1,3$. The last case is impossible by strictly monotone
projection on $R$, since the midpoint equality forbids four
strictly ordered projections.

If both germs are usable, at most one of these two signs occurs
arbitrarily near zero. Indeed distinct outgoing ray directions
give a strictly monotone projection across the join. For a
common ray direction write the two graphs as
$y=\kappa_R x^2+o(x^2)$ and $y=\kappa_L x^2+o(x^2)$.
The coefficients cannot both vanish, since the nonlinear supports
have nonzero curvature. Only $i=1,2$ can occur by monotonicity
on each arm. For $r=|B|=|C|$ we have $B_x,C_x\sim r$ and
$P=B+C$. Occurrence of $i=1$ along a shrinking sequence forces
$\kappa_R=3\kappa_L$, and $i=2$ forces $\kappa_L=3\kappa_R$.
Choose the global sign so every tiny occurrence has default sign.
Use default everywhere on $\mathcal C\cap\Sigma$.

#### One usable germ

The only possible nondefault type for (1) without reversal is
$i=1$. Parametrize $R$ by its distance $r$ from $V$, writing
$b(r)$ for the point. A placement of this type satisfies
$$
           B=b(|C|),\qquad P=T(C)=C+b(|C|),                 \tag{2}
$$
where $P,C$ are on $L$ and $P$ is farther along $L$ from $V$.
Take compact initial intervals of both arms, as short as desired.
Use the compact set of configurations (2) in those intervals with
the ordering and orientation just stated, allowing weak inequalities
and adjoining the total collision. No other degeneracy is included.
Indeed for $r>0$ the points $B,C$ are distinct, and $P=V$ would
contradict its order relative to $C$ on $L$.

If the component of the total collision is a point, take a clopen
neighborhood of it in this set, sufficiently small to miss all
outer ends of the intervals. Among circuit seams prescribe the
nondefault sign precisely on its positive part, and use the default
elsewhere. This exceptional set is clopen among positive circuit
seams, and contains every sufficiently small one of type $i=1$.
It can be confined to an arbitrarily small neighborhood of the
collision. Use (1) without reversal.

We check the other possibility. If that component is nontrivial,
its $C$ projection contains a whole initial interval of $L$.
Thus (2) maps every sufficiently early nonzero point of $L$ to
a later one on $L$. Each such point has an infinite sequence of
predecessors tending to $V$. Indeed apply the intermediate value
theorem to the arc coordinate of $T$ on the initial interval.
The successive parameters strictly decrease, and their limit
has to be a fixed point. A straight $R$ is impossible, since
$T$ would preserve the nonzero ordinate.

For a nonlinear $R$ let $\kappa\ne0$ be its graph coefficient.
We claim $L$ is locally a graph with
$$
                   y=(\kappa/3+o(1))x^2,\qquad x>0.          \tag{3}
$$
Write $(x_i,y_i)$ for the successive predecessors, starting at
the given point with index zero, and $r_i$ for their radii.
Then
$$
 (x_{i-1},y_{i-1})=(x_i,y_i)+b(r_i),\qquad
 b(r)=(r+O(r^3),\kappa r^2+O(r^3)).
$$
Summing gives $x_i>0$ and $|y_i|\le C\sup_{l>i}r_l\,x_i$.
The supremum is uniformly small on a short initial arc, so
$y=o(x)$ and $x_i/x_{i-1}\to1/2$ uniformly as the initial
arc shrinks. Summing again gives $y=O(x^2)$ and then (3) by
the geometric series $\sum_{i\ge1}4^{-i}=1/3$.

For injectivity of $x$, take two predecessor sequences, and use
$d_i$ for the larger of their two abscissas. On the joining
segment at step $i$ we have $x>0$ and $|y|\le C d_i x$.
The differential of $T$ there is
$\operatorname{diag}(2,1)+O(d_i)$ by the smooth expansion
above. If $|\Delta x_i|>|\Delta y_i|$, then the same strict
inequality holds at $i-1$ on short enough arcs. Thus equal
initial abscissas imply $|\Delta x_i|\le|\Delta y_i|$ throughout,
and $|\Delta y_{i-1}|\le(1+C d_i)|\Delta y_i|$.
The product is bounded since $\sum d_i<\infty$, while the
differences tend to zero. This proves the claim.

Now $i=0$ is impossible, and $i=2$ would require coefficient
$3\kappa$ for $L$ by the preceding sum calculation on $B,C$.
Thus every sufficiently small circuit seam has $i=1$. Reverse
(1) globally and take the default everywhere.

#### Passing to classes

In the exceptional clopen case denote the nondefault classes by
$N$, initially in the $A=V$ convention. At these placements no
motion of $A$ is possible. Indeed the only possible straight
germ is $R$ itself, whereas for straight $R$ in (2) we have
$$
           B=(r,0),\qquad C=(x,y),\qquad
           P=(x+r,y),\qquad y>0,\quad x+r>0.                \tag{4}
$$
Every cyclic representative in the class is therefore a circuit
seam and has the same sign by straight interpolation on $Q$.
This remains the only possibility on $\mathcal C\cap\Sigma$
near $N$, since an $AP$ direction different from the available
straight direction is an open condition. Hence $N$ is clopen
there at each fixed cutoff. Give all remaining classes of
$\mathcal C\cap\Sigma$ default signs.

For completeness, a class meeting the seam may have a tiny cyclic
representative with $A'\ne V$. Its seam label is still called $A$.
Uniformly as such representatives shrink, all positions tend to
$V$ in $H$. The $A'$ to $V$ straight segment must be on the
initial straight $R$, and $P'$ lies on the same plane line.
It cannot be on $R$ as well, since the short straight circuit
arc between two opposite contacts would contain a third vertex.
Also $P'\ne V$ by uniqueness of the seam label. Thus $P'$ is
on the opposite extension of that line, on $L$. This is
impossible when both germs are usable. Neither $B'$ nor $C'$
can lie on the line, so both are on $L$ too. Consequently the
large gap is $A'B'$ and (1) has default sign, as required in
the one-straight-germ case. This also proves uniform compatibility
as the cutoff decreases.

Choose a fixed small threshold so the signs on all cyclic
representatives of side at most that threshold and those on
$\mathcal C\cap\Sigma$ agree. Together they give disjoint compact
signed sets $U_+,U_-$ at each fixed cutoff. In particular cyclic
zeros have both half-diagonals bounded below uniformly as in
FG §4.

### 2. The seam within a geometry

Use the following compact subset $S_g\subset Y_g\cap\Sigma$.
Include a class if at the anchor the seam slot equals $V$ and
its assigned support contains a germ of $Q$ there. Include also
the classes where the seam slot is on the movable pair of a
standard attachment, the motion line contains such a germ and
the class reaches $V$ in that slot. These are closed conditions
for fixed supports. They include every seam occurrence needed
in the second alternative of our positive-component input.
Indeed a nontrivial track at $V$ must use a circuit germ,
and a singleton cut slot cannot be at $V$ or move within
its class.

We show that on every component of $S_g$ the prescribed signs
on $\mathcal C\cap\Sigma$ agree. Only the exceptional set $N$
needs consideration. Let a component meet $N$, and take a cyclic
representative there. At this representative $A=V$ and $P$ are
fixed throughout its class, so the anchor uses these very
positions. The $A$ support must follow the usable germ $R$.
If $R$ is nonlinear the $P$ support is the same conic, which
is impossible. Near $V$ the other half of that conic has negative
scalar product with $B$ whereas $P\cdot B=|P|^2/2>0$, and $P$
is on $L$, not $R$. Thus only (4) with straight $R$ remains.

Every connected set of anchors in this component has each slot
on a single compact track, allowing a singleton. Recall that a
simple path in $H$ between points of $Q$ stays on $Q$. In
particular a straight track leaving the interior point $B$ of
the straight circuit germ in an oblique direction immediately
enters a tree attached at $B$, and cannot return to $Q$.

#### An incidental shift at (4)

Suppose first that the anchor $\widehat B$ differs from $B$.
The straight line $\ell=BC$ is oblique to $R$, so $\widehat B$
is in such a tree. Its assigned support cannot contain $\ell$.
In the parallel case this is immediate. Otherwise the $A$
support is horizontal and the $P$ support vertical, with
intersection $o=(x+r,0)$. A line support for $\widehat B$
would require a fan, with the two diagonal lines at $o$.
If $\ell$ is one, its intersection with the horizontal is
$B=o$. Since $\widehat B\ne B$, the opposite anchor
$\widehat C$ on the other line would then equal $o$. The
opposite slots cannot both reach $o$ in one positive class.

Hence the whole $\widehat B$ track stays in the same component
of $H\setminus Q$ attached at $B$. To reach $Q$ it would have
to include the straight segment back to $B$. At any other class
of this seam component having a cyclic representative, its
anchored $B$ slot must reach $Q$ by a straight segment through
this same $B$. The initial direction from $B$ is the same
$\ell$, since paths in one component of a rooted real tree
share an initial interval. The cyclic $B$ slot is exactly $B$,
as $\ell$ is transverse to the circuit there. The line of $AP$
is perpendicular to $\ell$ through $V$. This fixes $m$, and
there is no $A$ motion on this line. All cyclic positions are
therefore the original ones. This proves the required agreement
in this case.

#### The anchor itself has (4)

For parallel supports the assigned levels of $A,B,C,P$ are
$0,0,y,y$. Along the seam anchors we have $A=0$ and
$$
            C=(t,y),\quad B=(\sqrt{t^2+y^2},0),
            \quad P=(t+\sqrt{t^2+y^2},y).                   \tag{5}
$$
At any other class in the component with a cyclic representative,
all anchor positions are on $Q$. Indeed $AP$ cannot move at
$V$ since it is not horizontal. If the anchored $B$ or $C$
were off $Q$, the route back to $Q$ would start horizontally,
by the horizontal track joining it to its original position
in (4). But the motion line $BC$ is not horizontal. Interpolating
in its class on $Q$ proves this anchor is cyclic.

Between these two cyclic anchors (5) stays on $Q$. The abscissas
of $P,C$ are increasing, and the abscissa of $B$ stays between
zero and the larger endpoint value. The horizontal track from
$0$ up to that value is on $Q$, using the initial germ and the
track between the two $B$ positions. Thus (5) gives a path of
positive circuit seams. It stays cyclic by distinctness, so
the clopen signs agree.

In a conic geometry the axes for $A,P$ meet at $o=(x+r,0)$.
The $B$ support is transverse to the interior of $R$ at $B$,
either a nonlinear level
$$
                   (u-o_x)^2-v^2=x^2
$$
or, for $x=0$, a diagonal through $o=B$. This track can meet
$Q$ only at $B$. For a cyclic representative elsewhere on the
seam component its anchored $B$ must in fact equal $B$. On a
nonlinear track a straight return to $B$ is impossible, since
the route is the intervening nonlinear arc. On a diagonal an
off-circuit anchor returning along that diagonal would put the
opposite anchor at $o=B$, again impossible. A seam reached only
by moving $A$ in an attachment cannot have this anchored $B$,
since the moving line through $V$ would be horizontal and the
reflected slots off it. Thus $A=V$ at the anchor. With $B$
fixed and $P$ on the designated vertical, (4) is unique by
orientation and $|C|=r$. This concludes the agreement proof.

### 3. Compatibility with the cutoff

Use stages $j$, with $r_j=1/j$ and an increasing finite list
of geometries closed under shifts, exhausting the countable list. Take $\delta=\delta_j<r_j$
sufficiently small at each stage. For $g$ in the list let
$D_g\subset Y_g$ be the compact cutoff prescriptions in
FG §5. For other geometries put $D_g=\varnothing$.
In mixed rule 2 one may drop the finite-track requirement,
using all anchors on the supports. We will resolve intersections
between different geometries separately, so the crossing test
there is unnecessary. We recall the prescriptions.

* With two nonlinear supports take $h=\delta$, $k\ge r_j$,
  and likewise after switching pairs. Use positive for the
  first if $V$ projects to the first support only, negative
  otherwise.
* With one nonlinear support put the axial pair at
  $(2a,0),(0,2b)$ in its own frame, and the other pair on
  $u^2-v^2=p$. Choose axes so $a>|b|$. Only $p=z^2>0$
  in this frame requires a prescription. For $k=\delta$ take
  positive if the projection of $V$ is on either axis and
  differs from $(z,0)$, negative otherwise. At an attachment
  where $k\ge r_j$ and the axial pair reaches $h=\delta$ in
  its class, take positive exactly when the horizontal axis
  contains the projection of $V$.

On each geometry these signs are consistent and agree with the
default on $S_g$. One may take $\delta$ off the countable
exceptions in FG §5. Indeed an incidental
non-attachment motion at an anchor on a diagonal line fixes
both positions of that pair up to finitely many choices on the
given line, then the other pair up to finitely many choices.
There are countably many lines carrying motion. Thus at the
prescriptions on an anchor with a length equal to $\delta$
only ordinary attachments need be considered. The formula
$a-z=\sqrt{z^2+\delta^2}-z<\delta$ excludes $(z,0)$ on the
moving pair at the short nonlinear prescription. At the other
attachment prescription the axis distinguishes the two pairs
even if both lengths can move. For two nonlinear supports a
point on both could not be on the collapsing pair for arbitrarily
small $\delta$, since the other pair would have it as a midpoint
on its nonlinear conic. These are the default compatibility
checks. The disjointness
$$
                         D_g\cap\mathcal C=\varnothing        \tag{6}
$$
for small enough $\delta$ at each stage follows exactly as in
FG §5. A cyclic start could not shrink in
such a class, and in the limit a straight motion joining one
opposite pair would violate the length test.

We claim that for each fixed listed $g$ a component of $S_g$
meeting $N$ cannot meet $D_g$ for arbitrarily small $\delta$.
Here $N$ refers to the exceptional case only. By §2 it suffices
to treat a mixed geometry in (4), with axial pair $A,P$.
Write $o=(x+r,0)$ in the original frame, where $A=0$. Take
the exceptional neighborhood so small once and for all that
$0<o_x\le 2r$ is interior to the straight circuit germ. Also
take the intrinsic ball of radius $100r$ about $V$ inside a
fixed neighborhood of local injectivity, with the four circuit
positions in that neighborhood and the connecting short circuit
arcs there. We will use that all points reached from those
positions by arcs of length at most $50r$ stay in the neighborhood.
This last requirement follows by choosing the four positions
in a smaller fixed neighborhood first. It does not require a
chord-arc bound on $L$.

On the connected set of seam anchors at issue the $P$ slot
cannot reach $o$. Its track from $(o_x,y)$ to $o$ would be
vertical and of length $y\le r$, thus reaching the very lift
of $o$ on the circuit by local injectivity. A vertical simple
path on $Q$ ending at this interior point of the horizontal
germ is impossible. In particular the seam remains $A=V$
on the anchors, and cannot be obtained just by an attachment
motion. No attachment involving the axial pair is possible
there, since $A\ne o$ as well.

It remains to rule out a short nonlinear pair, $k=\delta$.
For clarity put the axes at $o$ without interchanging them
and write
$$
         A=(2a,0),\quad P=(0,2b),\quad
         k^2=h^2\left(1-\frac{p}{a^2-b^2}\right),
             \qquad h^2=a^2+b^2 .                            \tag{7}
$$
Here $a=-o_x/2$ is fixed and $p$ may have either sign.
The component lies in $h>k$, as the prescribed end does
and $p\ne0$. At its starting anchor in the class of (4),
$h\le r$ and $|p|\le r^2$. This holds also for the incidental
shift treated in §2. At the prescribed end $|b|<2r$ by (7).
Indeed otherwise $\delta\le r$ and
$|p|=|a^2-b^2|(1-\delta^2/h^2)>r^2$.
Thus the two nonlinear tracks between the respective anchors
have lengths at most $30r$ by the $\sqrt2$ chord bound, and
any initial straight shifts have lengths at most $2r$.

Suppose these incidences persist for $\delta\to0$ with $g$
fixed. Pass to limits of the starts, ends and connecting
tracks. Since $r\ge o_x/2>0$, the original cyclic limit is
positive and still in the chosen small neighborhood. Indeed
its four positions are on the simple circuit in cyclic order
with side bounded below. The tracks of the two nonlinear
slots now reach the same projected point. They reach the same
lift by the local injectivity just arranged. Together with any
initial straight shifts, they thus give a route in $H$ from
$B$ to $C$ consisting of a straight interval along $BC$, a
piece on the nonlinear support, and a straight interval along
$BC$, allowing trivial pieces. The limiting straight and
nonlinear tracks exist by compact connected set convergence
as in FG §7. This route must contain one
circuit arc from $B$ to $C$, hence a nontrivial horizontal
interval at $B$. Its three supports contain no such interval,
a contradiction. This proves the claim.

Consequently if
$$
                               K_g=S_g\cup D_g,
$$
no component of $K_g$ meets both $U_+$ and $U_-$. Indeed the
default and cutoff signs already agree on their intersections.
A component of $S_g$ meeting $N$ is disjoint from $D_g$ and
remains a component after the union, by separation from the
compact $D_g$ by clopen neighborhoods in $S_g$. Use (6) for
the rest of the cyclic prescriptions.

### 4. Only finitely many geometries need attention

Fix the stage and the cutoff, and an invariant metric on $Y$.
For each $\epsilon>0$ there are only finitely many geometries
whose $Y_g$ contain a connected subset of diameter at least
$\epsilon$. Otherwise take the lifted connected sets of anchors,
using their compact closures, and pass to a compact connected
limit in $X$. Its $q$-image has diameter at least $\epsilon$.
Every slot which varies in this limit has had its supporting
track fixed on a subsequence, by the long-track finiteness
of Part I §3.

At least three slots must vary. Two fixed adjacent positions
would put each other varying position on a circle and a fixed
support, giving only finitely many choices. Two fixed opposite
positions give a fixed perpendicular diagonal line, and at
least one of the other two fixed supports, if both slots vary,
meets that line in finitely many points. A single varying slot
alone is impossible by the midpoint equality. The lifts over
individual positions have finite fibers. But three supports
determine the geometry. For parallel lines use the midpoint
formula on levels. In a fan use their intersection and line
directions. Otherwise one nonlinear support fixes the center and
frame up to the finite choices and one more support determines
the other level and any complementary line. This proves the
finiteness assertion.

Choose disjoint compact neighborhoods $U'_+,U'_-$ of $U_+,U_-$
interchanged by a shift, so small that no component of any
$K_g$ meets both. This is possible by the preceding finiteness
applied at half the separation of $U_+,U_-$. For each of the
finitely many relevant compact sets use clopen separation of
the two prescriptions and shrink the neighborhoods. Empty
prescriptions can simply be omitted.

Any connected subset of $Y$ avoiding the interiors of $U'_\pm$
and meeting both $\mathcal C$ and $\Sigma$ has diameter bounded
below by a positive number. Indeed the two compact sets outside
the interiors are disjoint. By the same finiteness assertion we
need only a finite list of geometries to account for such subsets
in single $Y_g$. Include also the fixed cutoff list, and close
the list under shifts. For each of these geometries choose
clopen signs on $K_g$ consistent with $U'_\pm$. This is possible
by the component separation proved above. Choose equivariantly.
A stabilizer can only contain even shifts since a one-step shift
cannot preserve a geometry. In case of a two-step stabilizer
take the union of a clopen positive set and its two-step image.

#### Overlaps away from cyclic classes

For distinct geometries the intersection $Y_g\cap Y_{g'}$ is
countable. For identical anchor positions at least two assigned
supports must differ, fixing two slots up to finitely many
choices by intersection. The other two then have finitely many
choices by the circles or the perpendicular line as above.
Classes with a nonstandard motion relative to either anchor
cost at most countably many possibilities as in §3. In the
remaining case there is only one moving diagonal. Its line is
the common attachment line, and the reflected positions are
the same for both anchors. If any reflected support differs,
its intersection fixes that position up to finitely many choices,
thus the center by perpendicular projection onto the fixed line,
then the two anchors. If both reflected supports agree, they
determine the other axis and the origin. The same slot must be
at the origin on both anchors since opposite slots cannot both
reach it in a positive class. This is the identical geometry.

The finite union $E$ of all pairwise intersections is compact
and countable. The compact subset where the individual $K_g$
signs conflict misses both $\mathcal C$ and $U'_\pm$, by their
construction and (6). Cover that subset by finitely many open
sets with pairwise disjoint closures, permuted freely by the
shifts, avoiding $\mathcal C$ and $U'_\pm$ even in closure,
and with boundaries missing $E$. Take them so small that for
each $g$ each closure meets at most one sign in $K_g$.
For detail take a finite clopen partition of $E$ of sufficiently
small mesh, refining by its translates, and retain just the
pieces meeting the conflict set. Use thin disjoint open
neighborhoods of these compact pieces. The minimum displacement
of every nonidentity shift is positive by compactness.

Outside these open sets use the prescribed signs of $K_g$.
On each boundary intersected with $Y_g$ use the sign in its
closure for $K_g$ if present, otherwise an arbitrary sign, chosen
equivariantly. These extra prescriptions are disjoint for
different geometries since the boundaries miss $E$. This gives
consistent disjoint compact signed sets in $Y$ including $U'_\pm$.
For any scalar respecting them, a connected zero set in $Y_g$
meeting $\mathcal C$ misses $K_g$. Indeed to reach an omitted
part it would have to cross a protected boundary in $Y_g$.

### 5. Conclusion

Use the positive-component input with these compact signs.
A zero component meeting the cyclic placements cannot reach
the seam. A single class would meet $\mathcal C\cap\Sigma$.
Otherwise its geometry is on the finite list by the diameter
test, and its seam class would belong to $S_g$, excluded by §4.

Nor can such components reach the cutoff for arbitrarily late
stages. Apply FG §7 with the uniform lower
bound on cyclic zeros from §1 and the length and traversal
tests of Part I §3. Whenever that proof uses
a prescription on a fixed geometry it is exactly the exclusion
of $D_g$ from a component in $Y_g$ meeting $\mathcal C$.
The geometry is on the finite list at all sufficiently late
stages. No nonzero requirement at the omitted overlaps in other
components is needed.

The clopen isolation and odd-degree transfer of
Part I §4 now apply. This excludes the assumed collapse and proves the first theorem.

<a id="gates" name="gates"></a>

## VI. Small cuts in a finite-length limit with arbitrarily many circuits

This part uses the result of Part II, independently of the
argument with a finite number of circuits.

**Gate theorem.** Suppose the Jordan curves $\Gamma_i$ enclose
one fixed disk $B(O,1)$ and converge in Hausdorff distance to a
compact set $G$ of finite one-dimensional Hausdorff measure.
For a point $a$ of $G$ let $\mathcal R(a)$ be the space of
ordered positive rhombi $A,B,P,C$ on $G$ with $A=a$.
We use opposite pairs $A,P$ and $B,C$. Positive means strictly
positive oriented area. Suppose that

> for length-almost every $a\in G$, every nonempty compact connected
> subset of $\mathcal R(a)$ is a singleton.                         (G)

Then $\liminf_i M(\Gamma_i)>0$. Call positions satisfying
the pointwise condition in (G) good.

In particular the conclusion holds under the two hypotheses

* No line carries a positive length of $G$.
* $G$ contains no nontrivial arc of a rectangular hyperbola.

For instance, $G$ may be covered up to length zero by a countable
collection of circles, ellipses and parabolas. These may
intersect and repeat shapes. Both hypotheses follow by finite
intersection with each forbidden curve. There is no bound
on the number of circuits, on their accumulation or on the
number of traversals by the actual boundaries.

Here is the proof. Close up a simple circuit at many small
artificial segments. At each fixed stage the segments shrink
to finitely many good points. The number of segments can be
unbounded across stages. At the second limit keep the circuit
rectifiable with essentially unit traversal multiplicity. We
try to label all vanishing diagonals by signs forcing a genuine
positive rhombus. If we cannot, two whole excursions of the
limiting circuit are reflections of each other through their
common endpoint.

Two local degree tests exclude this possibility. A symmetry of
the first forces both excursions into opposite closed quadrants.
The second compares a reflected passage with two short paths
going out from the origin. It forces a scalar coordinate to be
monotone on that excursion although it starts and ends at zero.
The local tests allow arbitrary order of the four contacts.
Only the original sign argument requires cyclic order.

We use the cyclic mod-two degree of [the finite graph argument](networks.md),
Part III §4. In particular, on a positively parametrized Jordan
loop, use four parameters in positive cyclic order modulo cyclic
shift. Along with the three rhombus equations use any continuous
scalar negated by cyclic shift. On sufficiently small cyclic
positive rhombi its sign must be that of
$$
             \max(g_1,g_3)-\max(g_2,g_4),                     \tag{1}
$$
where the $g_j$ are the successive parameter gaps starting at
$AB$, in units in which the parameter circle has length one.
There is at least one common zero giving a positive rhombus.

### 1. A sufficient test for the good points

Use the measurable rigidity result of Part II. For almost every $A$ in $G$, for almost every $P$ where
the tangent is independent of the tangent at $A$, a positive
completion is possible only if $A,P$ lie on one support
$2xy=q$ in some orthonormal frame, each individual irreducible
support used carrying positive length of $G$. There are only
countably many such lines or nonlinear conics since distinct
ones have length-null intersection. The hypotheses on lines
exclude the zero level. We may assume $A$ lies on at most
one of the remaining supports and that there its tangent agrees
with that of the support.

Fix such an $A$. The $P$ projection of a compact connected
set of completions is a finite-length continuum. A continuum of
finite length is the image of a Lipschitz path, by the elementary
argument of Part I §1. In particular any
two points can be joined in it by a rectifiable simple arc. If
$A$ is on one of the nonlinear supports, we may discard the null
set of such $A$ with a tangent direction occurring on positive
length in $G$. There are at most countably many such directions,
and a fixed direction occurs at finitely many points of each
hyperbola. Thus the connected $P$ projection lies, up to length
zero, on that hyperbola. If nontrivial it lies entirely there by
connectedness and the distance test, and contains an arc, excluded.

Otherwise the tangent at almost every $P$ in the projection
is parallel to the tangent at $A$. If it is nontrivial, on a
joining simple arc the same holds almost everywhere for the
arc tangent, since tangents agree almost everywhere on an
intersection of rectifiable sets. Integrating the normal
coordinate makes the arc straight, also excluded. Now $P$ is
fixed. The other two positions on one fixed perpendicular
bisector cannot move on a connected set without a straight
interval in $G$. This proves (G).

### 2. Shortening the curves at finitely many points

We may use oriented simple polygons for the original curves
with errors tending to zero in parametrization and increases
of $M$ tending to zero. This follows by polygonal Jordan
approximation and compactness at fixed index. Keep a fixed
slightly smaller disk if necessary. All winding numbers used
below are taken away from the curves.

Use square grids with mesh $h_n\to0$ chosen as follows.

1. No corner lies on $G$. Each horizontal or vertical line
   of the grid meets $G$ in finitely many points, all good
   in (G). The lines avoid polygon vertices and all grid
   corners avoid all the polygons.
2. For each coordinate $x$, first the ordinary abscissa, then
   the ordinate, and each open set $U$ that is a finite union
   of rational open rectangles, we have
   $$
   h_n\#\{p\in G\cap U:\ x(p)\text{ is a grid level}\}
       \ \longrightarrow\ \int_{\mathbb R}
                     \#(G\cap U\cap\{x=t\})\,dt.             \tag{2}
   $$
   Include also the full plane.

For clarity, each integrand in (2) is integrable, by the
one-dimensional area formula on the rectifiable set $G$.
It is measurable also by compact exhaustion and requiring
separated points when testing multiplicity. For a uniformly
shifted grid in one coordinate the expected mesh sum equals
the integral. Its expected absolute error tends to zero by
approximation in $L^1$ by continuous functions of bounded support.
Use successively larger finite lists and pass to a sequence of
meshes with suitable shifts. The null exceptions in the first
requirement are avoided by almost every shift. We work only
in a large fixed box about $G$ and the curves.

For a fixed grid and late index $i$, all intersections of
$\Gamma_i$ with grid lines lie on short line segments shrinking
to the finite list of points where that grid meets $G$.
Take one segment at each such point, called a gate, with all
the gates disjoint, corners avoided, and none meeting the
center of the disk. We can take endpoints off the polygon.

On the closed polygonal walk identify all contacts of each
gate, obtaining a finite walk with the gates as vertices.
The edges between consecutive contacts lie in single grid
squares. Decompose the walk into simple directed circuits,
allowing loops of one edge. Realize a circuit in the plane
by using its original polygon arcs and joining the two
corresponding contacts along each gate, with zero length
allowed. Each realized circuit is Jordan. Indeed its vertices
in the gate graph are all distinct, gate interiors used for
joining are missed by the open edges, and the original polygon
is simple. The winding numbers sum to one since along each
gate the added segments sum to a closed chain on a segment.
Some circuit has positive winding and hence winding one.
Use one such circuit $C_{n,i}$ oriented positively. In particular
it visits each gate **at most once**. The only artificial parts
are the joins in the gates.

For all large $n$ choose a representative polygon with index
as large as necessary so the gates have lengths at most $h_n$.
By first taking an infinite subsequence in $i$ at each $n$,
the cyclic lists of gates and of squares used in passing between
them can be taken fixed at that stage. There are $O(1/h_n)$
visits by (2). Join the limiting gate points in that cyclic
order by chords. The polygon of chords has bounded length
independently of $n$, since each chord has length at most
$\sqrt 2 h_n$. Each pair of successive gate points is distinct
for fine grids, since one square cannot contain a circuit of
winding one this close to $G$ outside the disk. Parametrize
these polygons of chords at constant speed on the unit circle,
and parametrize $C_{n,i}$ in the same order on the corresponding
subintervals, matching the starts of joins. The uniform
distance is $O(h_n)$, uniformly on the retained late indices.

### 3. The limiting walk visits almost every position just once

Take a uniformly convergent subsequence of the polygons of
chords with Lipschitz limit $f$. Its image $F$ lies in $G$
and its winding is one about the center. In fact it has
winding one everywhere in the given open disk by compactness
on each smaller disk.

For either coordinate $x$ and a finite collection of disjoint
closed parameter intervals $I$ with $f(I)\subset U$, we have
$$
        \sum_I |\Delta_I(x\circ f)|
          \ \le\ \int_{\mathbb R}
                      \#(G\cap U\cap\{x=t\})\,dt.             \tag{3}
$$
Indeed on $C_{n,i}$ each intervening grid level costs a gate
visit in $U$ for all large $n$ and late $i$, up to a possible
endpoint loss of two levels per interval. Distinct intervals
cannot charge the same gate except for visits split by their
ends, also covered by the endpoint loss. One may simply
count only levels strictly between the endpoint coordinates.
Use (2) and uniform convergence. Taking variations inside the
open preimage gives
$$
           \int_{f^{-1}(U)} |(x\circ f)'|
                    \le \int_{G\cap U}|\tau_x|\,d\mathcal H^1 ,
$$
where $\tau$ is the unit tangent. Adjacent partition intervals
can be shortened slightly to make them disjoint. This measure
inequality holds for all open sets by exhaustion and then all
Borel sets. By the area formula the left side integrates
$|\tau_x|$ with the multiplicity of $f$ over $F\cap U$.
Add the inequalities for the two coordinates. Since the sum
of the two absolute tangent components is positive, the set
of positions with two or more preimages has length zero.

Parametrize $f$ now at constant positive speed in arclength,
removing pauses. This preserves the conclusion. We can retain
parametrizations of the actual circuits converging uniformly
to this new $f$ in the two-stage sense above. Indeed the
nondecreasing onto change from the old parameter to arclength
is a uniform limit of orientation preserving homeomorphisms.
Use their inverses on the actual circuits. In particular $f$
now has no constant interval, and each point preimage is totally
disconnected.

### 4. Signs at all the degenerate placements

Take the compact space $T$ of a circular starting parameter
and four nonnegative gaps with sum one. Write the four parameters
as $a,b,p,c$ in that order. Cyclic shift acts by starting at
the next parameter and shifting the gaps one place. The action
is free even on this compactification. Indeed a shift by two
fixing the gaps makes the advance in starting parameter one
half, and the same argument applies after squaring a one-step
shift.

In $T$ take the closed set $D$ on which
$$
       A+P=B+C,\qquad A=P\ \text{or}\ B=C ,
$$
where $A=f(a)$ and likewise for the three others. If $B=C$,
the midpoint $m$ is $B$. The same holds with the roles
exchanged. Except at a single gap of size one, every point
of $D$ has a midpoint visited at least twice. Indeed if the
parameters corresponding to $B=C$ coincide, one of the intervening
positions must be there too, so all four positions coincide,
and similarly for $A=P$. If all four parameters are equal
one gap must have size one.

Write $D_m$ for the part of $D$ with midpoint $m$ and
$g=\max_j g_j$. An excursion at $m$ is the restriction of
$f$ to the closure of a component of the complement of
$f^{-1}(m)$. Two different excursions are matched if one
is the point reflection of the other through $m$, as paths,
allowing reversal. Use constant speed on the entire walk.

**Claim.** Unless there are matched excursions, $D$ admits
continuous signs negated by cyclic shift and agreeing with (1)
when $g$ is sufficiently close to one.

First fix a midpoint $m$ with more than one visit. Lift an
excursion to $[u,v]$ of length less than one, and choose a mark
inside it. On the part of $D_m$ with no parameter in $(u,v)$
give the sign according to the gap containing the mark, positive
for odd gap number and negative for even. This is continuous
and agrees with (1) at $g=1$.

Elsewhere just one parameter can lie in $(u,v)$. Indeed its
two neighbors must be at $m$, hence its opposite parameter
lies on the complementary arc. Shift so this single parameter
is $a$. Work on the compact part described by
$$
 u\le a\le v\le b\le p\le c\le u+1,\qquad
 f(b)=f(c)=m,\qquad f(a)+f(p)=2m .
$$
The map to $T$ is injective since $a$ has a unique lift in
$[u,v]$ and the gaps specify all the rest. The mark requires
positive sign at $a=u$ and negative at $a=v$.

Suppose a component meets both ends. Its $a$ projection is
$[u,v]$ and its $p$ projection a closed interval $J$ in the
complementary arc. Project the component to $(a,p)$. The
resulting continuum has singleton fibers in each direction
at almost every parameter. Indeed the multiple-value set
has length zero, its reflection has length zero too and
both pull back to null sets by constant positive speed.

Cut at any interior $a_0$ with singleton fiber. Both closed
pieces are connected, since a separation of either would
detach a part away from that singleton from the entire
continuum. Their projections on $J$ are intervals, each
nontrivial by the absence of pauses. They overlap only at
the singleton value, since almost every parameter of any
nontrivial overlap would have two preimages. Thus one
projection is a lower interval and the other an upper
one. This ordering is consistent for all such cuts by
nesting the left pieces. Comparing at this dense set of cuts
proves monotonicity throughout. A vertical interval of ambiguity
is impossible by the same argument with the roles exchanged.
Hence the matching is a monotone homeomorphism.

Corresponding subpaths have the same length by reflection.
Thus the homeomorphism is an isometry of parameter intervals.
In particular $J$ is a whole second excursion, giving a match.

In the absence of a match, separate the two ends by clopen
pieces and give them the required signs. Extend by shifts.
The compact pieces overlap only where the original mark
prescription holds. This gives continuous signs on $D_m$.

The same choice works near that midpoint, with agreement
with (1) for $g$ sufficiently close to one. Indeed take
disjoint neighborhoods of the two compact sign sets of $D_m$
in $T$, interchanged by shift, with closures avoiding the
oppositely prescribed points at $g=1$. Use compactness of
$D$ and continuity of the midpoint.

Cover the midpoints for $g\le3/4$ by finitely many such
neighborhoods. Choose $0<\eta<1/4$ so their choices all
agree with (1) when $g\ge1-\eta$. The compact midpoint set
for $g\le1-\eta$ still has length zero by §3. It admits a
disjoint clopen refinement of the finite cover by these
neighborhoods and the complement of the midpoint set for
$g\le3/4$. Just cut with small rectangles whose boundary
coordinates miss the projections. On the last kind of piece
use (1). All choices paste with (1) on $g\ge1-\eta$.

This proves the claim. Assume for the moment that such signs
exist on $D$.

Choose disjoint compact symmetric neighborhoods of the
positive and negative parts of $D$ in $T$, where symmetry
means that the shift interchanges them. Call the union $N$.
Choose these small enough that near $g=1$ the prescribed
sign is (1). They contain a neighborhood of the entire set
$g=1$.

### 5. Avoiding all the gates

Equip $T$ with an invariant metric. For the fixed grid of
stage $n$, take the compact set $E_n$ of all limits in $T$
of positive cyclic rhombi on $C_{n,i}$ having at least one
artificial vertex as $i\to\infty$ in the retained sequence.
The same set is obtained by first keeping also the four plane
positions and then projecting the compact set of limits.
Write $\widehat E_n$ for that compact set before projection.
Each limiting tuple has all positions in $G$ and at least
one on the finite list of gate points for that stage.

Outside the interior of $N$ the members of $\widehat E_n$
have positive area bounded below uniformly for all sufficiently
large $n$. Otherwise take a convergent subsequence in both
the circular parameters with gaps and the plane positions.
The latter positions must be the $f$ values at the former
by §3. The limiting parallelogram has perpendicular diagonals
and zero area, hence a vanishing diagonal. Its parameters
belong to $D$, impossible.

Consider the restriction of $\widehat E_n$ to the complement
of the interior of $N$. Its projection to the plane tuples
is totally disconnected. It is a finite union of compact
totally disconnected parts by (G), after specifying one gate
and one label. Here and below we use the elementary compact
space facts that components are intersections of clopen
neighborhoods and a finite union of closed zero-dimensional
subspaces is zero-dimensional. In particular a connected
set in this restriction has its plane tuple fixed.

We carry out the sign construction **on the product**
of $T$ with the four plane positions. Restrict the latter to
one fixed closed disk. Denote the product by $T'$ and continue
to write $N$ for its full preimage. On
$\widehat E_n\setminus\operatorname{int}N$ the diameters of
all components tend uniformly to zero. Otherwise take a
Hausdorff limit of nontrivial components of diameter bounded
below, taking also limits of their fixed plane tuples. The
connected limit has each of its four parameter projections
in a point preimage of $f$, hence fixed by §3. For fixed
parameters the possibilities for the gaps are finite. This
contradicts positive diameter.

Take $n$ sufficiently large. The compact set
$\widehat E_n\setminus\operatorname{int}N$ has a finite
partition into clopen pieces of diameter less than the
distance between the opposite prescriptions on $N$ and
less than the minimum displacement under any nonidentity
shift on $T'$. Indeed each component has such a clopen
neighborhood by compactness, and we can refine a finite
cover by these neighborhoods. Use an invariant metric and
refine also by the cyclic translates. Each piece can be
given a sign agreeing with $N$ where they meet and negated
by shift. This is possible since no piece has a nontrivial
stabilizer. These signs combine with the prescriptions on
$N$ into a continuous nonzero choice on $N\cup\widehat E_n$.
Extend the values $\pm1$ continuously to $T'$ and use
alternating averaging to retain the symmetry.

For this fixed $n$ and late $i$ evaluate the extension on
$C_{n,i}$ and its parameters. It cannot vanish on any positive
cyclic rhombus involving an artificial vertex, by compactness
and the definition of $\widehat E_n$. Also it agrees in sign
with (1) on sufficiently small cyclic rhombi of each particular
circuit, since that circuit is Jordan and the entire region
of sufficiently large gaps is protected. By the odd degree
there is a positive cyclic rhombus at a scalar zero. Its
area stays bounded below for large $n$ and late $i$, by
the same compactness argument outside $N$ at the beginning
of this section, which used no gate condition. All four
vertices are genuine, contradicting collapse.

### 6. Local degree tests

We have proved that there must be two matched excursions.
Translate their common endpoint to zero. A reflected passage
is a subpath paired with its reflection as in §4. We will
test four parameters independently on such passages. From
now on either geometric orientation is allowed.

We use a version of §5 for closed four-dimensional boxes.
Let four parameters of $f$ be continuous functions of the
box variables and suppose the map to those parameters is
one-to-one on the root set of the three rhombus equations.
Use the two midpoint equations and perpendicularity. If a
continuous fourth test gives no common boundary zeros and
excludes every degenerate root of the three equations, then
the degree modulo two of the four tests is zero.

Indeed perturb the fourth test away from the boundary and
the degeneracies to miss all limiting gate contacts. Work
on the product of the box with four plane positions as in
§5. Protect a small closed neighborhood of the boundary
and of the degenerate roots in the box by keeping the old
fourth values on its full preimage. On this neighborhood
the four tests on $f$ have a uniform gap from zero. At
sufficiently fine stages this still holds throughout the
interpolation to the actual circuits.

At each fixed fine stage take all limits of roots of the
three equations using at least one gate, keeping parameters
and positions together. Outside the interior of the protected
neighborhood they have area bounded below by compactness.
Components there have constant positions by (G), allowing
a reversal of labels. Their diameters tend uniformly to
zero as the stages get fine. Otherwise a connected limit
of positive diameter has all parameters fixed by no pauses,
hence all box variables fixed by the assumed injectivity
on roots.

As in §5 partition into clopen pieces small enough to avoid
opposite prescriptions where they meet the protected set.
Assign signs, extending the absolute values from the overlap
as strictly positive continuous functions, then extend the
fourth test to the whole product keeping its old values on
the protected set. The degree on sufficiently late circuits
at this stage is unchanged by the boundary agreement.
Any common zero there gives a genuine rhombus of area bounded
below, by the two exclusions. This proves the assertion.

### 7. Perpendicular directions

Take two reflected passages $z(t),B(p)$, away from the origin.
**Lemma.** Let $z(t)$ and $B(p)$ be reflected passages.
No direction of $z$ can be perpendicular to an interior value of
an angular lift of $B$.

For otherwise choose compact parameter intervals $J,K$ for the
two passages and an interior $t_0$ of $J$ such that

* $z(J)$ is disjoint from $-z(J)$, and $B(K)$ from $-B(K)$,
* $z(t_0)\cdot B$ has opposite strict signs at the ends of $K$,
* the endpoint positions and their negatives all satisfy (G).

Indeed near a crossing of a perpendicular direction take a
narrow angular subinterval giving both signs. If the original
direction of $z$ is taken at an endpoint, move it slightly into
its parameter interval, preserving those signs. Take a small
interval around it. By arclength, shortening or extending the
test intervals slightly inside the original passages allows the
endpoint choices on both copies, preserving all strict conditions.

On $J^2\times K^2$ impose the three real equations
$$
 H=\big(z(t)-z(s)-B(p)+B(q),\
      (z(t)+z(s))\cdot(B(p)+B(q))\big)=0 .
$$
These are the rhombus equations with opposite pairs
$z(t),-z(s)$ and $B(p),-B(q)$. Every root is nondegenerate
by the two disjointness conditions. Its area has a uniform
positive lower bound. The involution
$$
                (t,s,p,q)\longmapsto(s,t,q,p)
$$
negates the vector equation and fixes the scalar equation.

Use the additional invariant scalar
$\tau=(t+s)/2-t_0$. At the fixed points of the involution
the two remaining tests are
$$
               (4z(t)\cdot B(p),\ t-t_0)
$$
on $J\times K$. These have no boundary zero and have degree
one modulo two by the opposite endpoint signs.

We can perturb $\tau$ by an arbitrarily small invariant continuous
change so that $H,\tau$ have no common boundary zero on the
four-dimensional box. In fact the boundary part of $H=0$ is a
compact zero-dimensional space. On each face one position is a
good endpoint. The four positions have totally disconnected
image by (G), interchanging two labels for the opposite orientation.
With all positions fixed the parameters vary in products of
totally disconnected sets by absence of pauses. Use the finite
closed union theorem for the faces. Approximate $\tau$ there by
an invariant locally constant nonvanishing function, using a
finite clopen partition and its image under the involution to
obtain an invariant partition. Extend the small difference to the
box, averaging with its translate. The fixed-point degree is
unchanged for a sufficiently small change.

The degree of the four tests modulo two equals the degree on
the fixed locus. Here both source and target split into a
two-dimensional fixed space and a two-dimensional space where
the involution is multiplication by $-1$. For detail, approximate
smoothly and average to keep equivariance, then perturb the fixed
target by a small constant to get finitely many transverse fixed
zeros on the fixed locus. The derivative there is block diagonal.
Add a small scalar multiple of a fixed isomorphism on the two
moving coordinates to make all normal blocks invertible, without
affecting the fixed locus. The remaining zeros lie away from
the fixed locus and can be made transverse equivariantly. One can
cover them by finitely many open balls each disjoint from its
translate, using arbitrary small vector parameters with bump
functions on the balls and the transformed perturbations on
their translates, then take a regular choice by Sard's theorem.
These zeros count in pairs. All changes preserve boundary
clearance. Thus the four-dimensional degree is one modulo two.

This contradicts §6. Consequently a whole matched excursion
has all its directions in a closed quadrant. Indeed on its
open parameter interval lift the angle continuously. If its
range has width greater than $\pi/2$, two interior values
differ by $\pi/2$. Take compact subintervals giving the two
passages of the lemma.

### 8. Two tests on the same passage

Choose a matched excursion and use coordinates making its
closed quadrant the first quadrant. Parametrize it by
arclength $z(t)$, $0\le t\le L$. Take small disjoint
initial and reversed terminal pieces
$$
                      B(b)=z(b),\qquad C(c)=z(L-c).
$$
They start at zero and have no other visit there.

Call an interior parameter regular if the velocity exists
and has unit length and the position has unique preimage on
the entire walk. Almost every parameter is regular. At such a
parameter $a$ consider the sign of
$$
                      \det(z'(a),B+C).
$$
Say it is forced if one of the two arms admits arbitrarily
small nonzero pinned positions such that for every position
on the other short arm with
$$
                       X\cdot(B-C)=0                          \tag{4}
$$
the sign holds with absolute determinant at least
$\kappa(|B|+|C|)$. Here $\kappa>0$ is fixed and $X$ ranges
over a fixed neighborhood of $z(a)$ within the closed
quadrant. The short arms may be taken as short as desired
before selecting the pin.

**Comparison.** If opposite signs are forced at $a<d$ then
$z([a,d])$ lies in a straight line.

Suppose otherwise. Take $t\in[a,d]$ and
$s\in[a-\eta,d+\eta]$, choosing $\eta>0$ small with the two
extended endpoints giving uniquely visited positions. Use
opposite pairs $z(t),-z(s)$ and $B,C$, with three tests
$$
 \begin{split}
   H_1&=z(t)-z(s)-B-C,\\
   H_2&=(z(t)+z(s))\cdot(B-C).
 \end{split}                                                  \tag{5}
$$
The first diagonal is bounded below in length by the quadrant
condition. The two parameters on the short arms vary as follows.

Fix very short intervals $[0,b_*],[0,c_*]$ first, then much
smaller pins for the two signs. For different pinned arms,
relabeling if necessary, let them be $b_0,c_1$. For $w$ in
$[0,1]$ intersect the short rectangle with
$$
                 (1-w)b/b_0+w c/c_1=1.
$$
Parametrize the resulting segment linearly by $v\in[0,1]$
from the end with smallest $b$ and largest $c$ to the
opposite one. This is continuous including $w=0,1$.
If both pins use the first arm, interpolate the two distinct
$b$ values linearly in $w$ and use $c=(1-v)c_*$, interchanging
both arms throughout if necessary.

At different pins the only ambiguity in inversion is the
pair $(b_0,c_1)$ itself. Make $|C(c_1)|$ sufficiently small
relative to $|B(b_0)|^2$ so this pair cannot be a root of
(5). Indeed at a vector root
$(z(t)+z(s))\cdot B\ge |B|^2$ by nonnegative coordinates,
whereas the analogous scalar product with $C$ is bounded
by a constant times $|C|$. Thus §6 applies. The parameters
of the four slots on $f$ recover $t,s,b,c$ individually,
since the intervals are proper subintervals of the walk.

On $v=0$ either $B=0$ or $c=c_*$ with $b$ at most twice
its pin. On $v=1$ either $C=0$ or $b=b_*$ with $c$ at most
twice its pin. Thus at vector roots $H_2$ has strict opposite
signs, negative and positive respectively, by the same estimate
and smallness of both pins after fixing the outer ends. The
$s$ ends are excluded by unique preimage and compactness.

Choose a continuous unit vector $n(t)$ in the open quadrant
for which $\det(z'(t),n(t))$ has the two prescribed strict
signs at $a,d$. Such choices are possible since each sign
holds for a sum in the quadrant at (4). For example take
$X$ interior sufficiently close to the indicated position
and the pin sufficiently small, so that (4) has a solution
by the intermediate value theorem.

At the two corners $(t,w)=(a,0),(d,1)$ there is no root of
(5). The same is true when $B+C$ in $H_1$ is interpolated
linearly to $\epsilon n(t)$ for small $\epsilon>0$.
Indeed at a hypothetical vector root with $t=a$, say,
$s$ is close to $a$ by uniqueness, taking the initial arms
and $\epsilon$ sufficiently small. At $H_2=0$ use (4) with
$X=(z(t)+z(s))/2$. The interpolated displacement is nonzero
and has the required determinant sign with a uniform angular
margin, impossible for a chord at $a$ by differentiability.

Give $w=0$ or $t=d$ negative fourth sign and $w=1$ or
$t=a$ positive fourth sign on the boundary roots of (5).
These agree by the corner observation. On any component of
the degenerate roots $B=C$ both parameters $b,c$ are fixed,
by the length-null multiple-value set and no pauses. Thus
$w$ is fixed. Moreover the $t$ projection cannot cover
$[a,d]$ for sufficiently short initial arms. Otherwise
$$
                        z([a,d])-2B\subset F
$$
for arbitrarily small nonzero $B$, where $F$ is the image
of the walk. Pass to a limiting direction of $B$. At every
regular interior parameter all nearby positions of $F$
approach tangentially by uniqueness and unit derivative.
The tangent would have the fixed direction almost everywhere,
making the passage straight.

Consequently no degenerate component receives opposite signs.
Use clopen separation on the compact degenerate set to extend
the two closed sign prescriptions without zeros there. Extend
to a continuous fourth test on the box. The degree modulo two
must vanish by §6.

On the other hand replace the fourth test by
$w-(t-a)/(d-a)$, preserving degree by agreement of boundary
signs at the roots of (5). Interpolate the vector test as
above, keeping the fourth test unchanged. No boundary root
can be lost. The $t,w$ faces need only the corner test. The
$s$ ends stay clear. On $v=1$ at a root of the interpolated
vector test, with interpolation parameter $\lambda$, we have
$$
 (z(t)+z(s))\cdot B\ge
        (1-\lambda)|B|^2+\lambda\epsilon\nu|B|,
$$
where $\nu>0$ bounds both components of $n(t)$ below.
If $C=0$ this is enough. Otherwise $b=b_*$ and $C$ is as
small as needed. Use the same argument at $v=0$. Here fix
$n$ first, then sufficiently short arms and small $\epsilon$,
then sufficiently small pins, taking the second smaller again
for unique inversion. The choice of $n$ uses just the two
required signs and is independent of these small scales.

Now replace $H_2$ by $2v-1$ by its end signs at vector
roots. Eliminate the two linear equations, using the degree
rule for a graph since every root lies over interior $t$.
It remains to count
$$
                       z(t)-z(s)-\epsilon n(t)=0.             \tag{6}
$$

### 9. The near-diagonal count

The degree modulo two of this last vector equation on the
$(t,s)$ rectangle is one when the two determinant signs differ.
Here the same passage occurs twice, allowing self-intersections.

The boundary separation persists for every sufficiently small
$\epsilon>0$. Approximate $z$ by a polygonal arc interpolating
its values at $a,d$ and using a short straight piece through
each parallel to its derivative. The approximation and straight
homotopy can be taken with the same narrow cone bound at each
end, uniformly on a fixed short interval. Indeed the one-sided
secant cones at a regular parameter are convex. Use compact
separation on the remaining boundary. Thus the degree stays
unchanged for all sufficiently small positive $\epsilon$. On
the two outer intervals beyond $a,d$ also arrange that no
intersection with the middle piece occurs. Initially take
$\eta$ sufficiently small for these intervals to be separated
from remote portions by uniqueness, and from the other side
of the same end by the cones.

Put the polygonal arc in general position, retaining the
endpoint cones, with only transversal double points away from
vertices and the ends. Make $n$ constant on short neighborhoods
of vertices and double-point parameters, not parallel to any
incident segment, keeping the endpoint signs. For small
$\epsilon$ each double point contributes twice, once per order.
Near an inner vertex there is one crossing if and only if
the velocity determinant with $n$ changes sign between incident
segments. Indeed the displacement lies in one of the open cones
spanned by successive velocities or by their negatives exactly
in that case. On the remaining portions of single straight
segments roots occur precisely when $n$ is parallel to the
velocity. Choose piecewise smooth angle interpolation making
each a simple crossing. Each contributes once. There are no
endpoint contributions. Thus the parity is the change of
sign between the two ends. This proves the comparison.

### 10. A monotone coordinate

Let $\alpha$ be the largest limiting direction angle of
$B(b)$ as $b\downarrow0$ and $\beta$ the smallest of $C(c)$
as $c\downarrow0$, using angles in $[0,\pi/2]$. Let $p,q$
be the unit vectors at these angles. Use positively oriented
orthonormal coordinates $(x,y)$ whose first axis bisects
them, so $p,q$ have angles $\psi,-\psi$ in the new frame,
with $|\psi|\le\pi/4$. Put
$$
                k=\tan^2\psi,\qquad U=x^k y .
$$
For $k=0$ use $U=y$, also at $x=0$. Then $U$ is continuous
on the closed quadrant, including the origin. Along every
compact interior part of the excursion it is absolutely
continuous, since $x>0$ away from zero for $k>0$.

At any regular parameter where the position $Z=z(t)$ is
strictly inside the original quadrant, set
$$
                W=\frac{p}{Z\cdot p}+\frac{q}{Z\cdot q}.
$$
Every strict sign of $\det(z'(t),W)$ is forced in §8.
In fact under (4) with $X=Z$ the sum $B+C$ divided by the
common individual projection is given by the same formula
using the two actual directions. Keeping the first direction
at $\alpha$ and varying the second over its limiting directions
moves $W$ from the displayed value along one ray perpendicular
to $Z$. Keeping the second at $\beta$ and varying the first
moves it along the opposite ray. This follows from monotonicity
of the tangent function in the open right half circle.
By linearity at least one of those choices preserves the
strict sign throughout with a margin. Pin the corresponding
arm at positions approaching the indicated extreme direction.
The required uniform estimate follows by compactness and strict
positivity of both projections on unit directions, also for
$X$ close to $Z$.

In the new coordinates $W$ is a positive multiple of
$(x,-ky)$. Thus at each nonzero derivative of $U(z(t))$
the opposite sign is forced. The conclusion holds also on
the two bounding rays at regular parameters. There the
velocity is along the ray by differentiability. On the
original lower ray $U$ is a nonpositive constant times
the radius to power $1+k$. For a nonzero derivative at
least one of $p,q$ lies strictly above this ray. Pin that
arm toward that direction. In (4) the original vertical
component of $B+C$ is bounded below by a positive multiple
of $|B|+|C|$. Otherwise in a normalized limit with $X\to Z$
the pinned vector must vanish, leaving just a unit vector
along the lower ray, impossible by equal projection.
This gives the required sign for either radial velocity.
On the upper ray $U$ has the opposite weak sign and the
same argument uses the horizontal component.

Both ends of the excursion have $U=0$. If $U$ is nonconstant
there are interior regular parameters of both strict
derivative signs by absolute continuity on compact subintervals.
By §8 every interval joining parameters of opposite signs
is mapped into a straight line. All these intervals lie on
one line. Fix two such parameters. Every further parameter
of either sign joins to one of them by a straight interval,
and the common endpoint has nonzero derivative fixing the
same line. Hence the closed interval spanned by all regular
parameters with nonzero derivative lies on that line in
the image. On the remaining initial and terminal pieces
$U=0$ by absolute continuity and the endpoint values. Thus
both ends of the straight portion lie on the bisecting line.
They are distinct since a nonconstant return on a line
repeats a positive length of positions. The straight portion
therefore also lies on the bisecting line, a contradiction.

Thus $U=0$ throughout, confining the entire excursion to
a line. This is again impossible for a nonconstant return
with essentially unit multiplicity. The gate theorem follows.

<a id="without-straight-segments" name="without-straight-segments"></a>

## VII. Finite length without any straight intervals

**Theorem.** Let Jordan curves enclose a fixed open disk and converge
in Hausdorff distance to a compact set $G$ of finite length. Suppose
$G$ contains no nontrivial straight segment. Then along these curves
the supremal inscribed rhombus area has strictly positive lower limit.

There is no bound on the number of circuits in the limit and there
may be rectangular hyperbola arcs. In particular this includes limits
covered up to a null set by countably many nonlinear conics. It also
allows positive length on a line provided no interval of the line is
present. The length of the approximating curves can tend to infinity.

We continue Part VI, called VI below. As there, we argue by contradiction from collapse.
Only the vertices have to lie on the curves. We impose no ordering
when testing a local configuration. The global test uses the odd
degree in positive cyclic order.

The new difficulty is a family of rhombi on two rectangular
hyperbolas. An artificial join at a typical point may now carry
a whole interval of solutions. The global argument uses the fact
that in the limit a connected family on these supports can lead to
just one degeneration. In the local argument we have to avoid
connecting two opposite sides of a degree test, possibly through
a component of degeneracies. The choice of the two short contacts
will be important there.

### 1. What can move through a typical cut

Use a countable list of all lines and nonlinear rectangular
hyperbolas carrying positive length in $G$. Each two distinct
members have finite intersection. By a conic below we mean a
**nonlinear** rectangular hyperbola unless stated otherwise. We
use pairs of supports
$$
       E=2xy=q\quad(A,P),\qquad D=x^2-y^2=p\quad(B,C)
                                                               \tag{1}
$$
in translated orthonormal coordinates. Both levels are nonzero.
The support of one pair determines the center, the axes up to
finitely many choices and the pencil of complementary levels.
The two conics are always distinct.

We will use the following local fact, proved in [the appendix to this part](#barrier). At almost every pair of positions $A,P$ with independent
tangents, every positive-area completion on $G$ has a neighborhood
in which all solutions on $G$ stay on the four assigned supports
of Part II above. This local statement includes
a zero level, with two lines for that pair.

**Cut assertion.** At almost every $A$ each nontrivial compact
connected family of positive-area rhombi on $G$ through $A$
in the specified slot is confined to one pair (1). All three
other slots move. The same conclusion about confinement holds
for a nontrivial component of the union of a finite generic list
of cuts, allowing all labels, above any positive area cutoff.

In fact the projection onto $P$ has to move since otherwise
$B,C$ would lie on a fixed line and $G$ contains no segment.
A nontrivial finite-length continuum contains a rectifiable
simple arc. On this arc some positive length has tangent
independent of the tangent at $A$, by integration of the normal
coordinate. We may use the local fact at such a pair by Fubini,
as in VI §1. A zero level there is impossible. In the given
neighborhood the two slots on lines vary in totally disconnected
sets. For fixed positions at those two slots the remaining
ones are on a line too. Thus a sufficiently small compact
neighborhood in the solution space is totally disconnected.
A point in its relative interior has arbitrarily small clopen
neighborhoods in the whole space, impossible in a nontrivial
continuum. We have used the elementary fact that a compact
space mapping into a totally disconnected space with totally
disconnected fibers is totally disconnected.

Consequently $A$ belongs to one conic of positive length and
we may suppose it belongs to no other listed support. For
almost every such $A$ its tangent direction occurs on length
zero in $G$, since only countably many directions have positive
length and each occurs only finitely often on this conic.
By Part II and Fubini the whole connected projection of $P$
is on this same conic. Otherwise a relatively open portion
outside it would have positive length. Now $D(B)=D(C)$ by
the rhombus identity. For almost every real $p$ there are
only finitely many positions on $D=p$ by the area formula
on a Lipschitz tour. For fixed distinct $B,C$ their perpendicular
bisector meets $E=q$ in finitely many choices of $A$.
Fubini over $p$ and $A$ shows that the possible levels at a
typical cut form a null set. These relations are measurable by
compact exhaustion in the positive-area region. The common
level must be constant. It cannot be zero by the absence of
straight intervals. Both $B,C$ move since fixing one confines
the other to the intersection of its conic with a circle about
$A$. This proves the first assertion.

Here are details of the union assertion. We use positive cutoffs
from a countable sequence tending to zero. At any two different
cuts and any two labels the intersection of the two cut sets is
finite for product-almost every choice. For adjacent cuts $A,B$
we need only intersect $G$ with the circle of radius $|A-B|$
about $B$ to get $P$. For fixed $B$ almost every radius has
finite fiber. For almost every $A$, almost every $B$ avoids
the normal line at $A$, since at a typical $A$ this normal
line carries zero length. Indeed on a listed line the tangent
almost everywhere is along the line, and there are only
countably many such lines. Thus the derivative in $A$ of the
radius is nonzero for almost every pair. The area formula
gives the assertion.

For opposite cuts $A,P$ use $|A-B|^2=|P-B|^2$ and the same
identity with $C$ in place of $B$. At least one derivative
in the two cut parameters is nonzero, since both sides at
a vertex cannot be perpendicular to its tangent. Use the
countably many compact pieces of regular $C^1$ charts for
the cut parameters as in Part IV §1.
On a compact piece with nonzero derivative, localize to
solve for that parameter as a Lipschitz function of the other
one and $B$ or $C$. The remaining slot is obtained by addition.
Each such solution patch has finite two-dimensional measure
since $G$ has a Lipschitz tour. On fixed compact pieces of the
two cut charts and above a fixed cutoff we need only finitely
many patches by compactness. Slicing by the two cut parameters
gives finite fibers almost everywhere. This applies on
countably many choices of pieces.

The cut sets are compact. Identify each component of each
such set to a point in its own compact component space.
The finite union of these spaces needs only finitely many
further identifications at the intersections, so stays totally
disconnected. Thus a component of the union can be formed
only by joining individual components at their intersections.
Any two nontrivial ones meeting use the same pair (1).
With adjacent cuts the two supports are fixed by the two
typical positions. With opposite cuts one conic is fixed and
the other level is determined by a remaining position.
Singleton components at an intersection cannot change this
conclusion.

### 2. The two-stage approximation

Use VI §§2–3, replacing goodness by the full-measure and
product-full-measure conditions of §1. The limiting walk $f$,
parametrized at constant positive speed, visits almost every
position just once. Its image is written $F$. It is a uniform
limit of Jordan circuits $C_{n,i}$ in the two-stage sense,
first with the original index $i$ late at fixed mesh stage
$n$, then with $n$ large. Each fixed stage uses finitely
many joins shrinking to its cut positions.

We give the modification ensuring product-generic cuts.
For each coordinate require every original grid level $t$
to be a Lebesgue point of
$$
                 \#\{X\in G\cap U:x(X)=t\}
$$
for every rational rectangle $U$, with the notation of VI.
This costs a null set. Near each hit choose a disjoint small
rational rectangle about it, meeting only that grid line
and containing no other hit, whose two sides transverse
to the line miss $G$ over levels close to $t$. The nearby
levels with just one hit inside the rectangle have density
one at $t$, by the integer count. Change that grid segment
to a nearby one at such a level, joining back on the two
sides in the region missing $G$. The new hit tends to the
old one by compactness. Independent continuous level choices
restricted to these positive-measure sets give independent
hit distributions absolutely continuous with respect to
length, by projection of null sets. The choices can avoid
all polygon vertices and coincidences with polygon edges,
using a slight change of the joining segments away from
$G$ if needed.

Take all hit displacements and all grid changes $o(h_n)$
at mesh $h_n$. The combinatorial grid is unchanged.
The chord-length bound in VI §2 now uses $\sqrt2 h_n+o(h_n)$.
In VI §3 count levels separated from both end values by
more than the grid error. The changed line separates the
same two ends, and one charges its original hit, using
compact subintervals mapped strictly inside $U$. This costs
at most a bounded number of extra levels per interval.
Thus the same walk and multiplicity conclusions follow.

The following compactness rule will be used throughout.
Retain **all plane positions as well as all parameters** when
taking limits. Above a positive area cutoff at fixed stage,
every limit of solutions on the circuits uses a cut position,
since a fully genuine solution violates collapse. Consequently
every connected set of such limits has fixed plane positions
or uses a single pair (1).

Now take connected limits as the mesh tends to zero,
even allowing the cutoff to decrease at this second step.
Suppose the resulting continuum contains a positive-area
solution. If nontrivial it is confined to one pair (1),
provided the parameters determine the positions by $f$
and conversely the fibers over plane tuples are totally
disconnected. Indeed both pairs must have nonconstant
projections. If one were fixed, it would be a pair of distinct
points, confining the other to a fixed line. Both pairs thus
have some slot moving a distance bounded below on the
approximating connected sets. There are only finitely many
possible conics carrying this much length of $G$, so pass
to fixed supports. The assertion also holds for any Hausdorff
limit of continua already on conic pairs in $F$ by the same
proof. Continuity of $f$ in this argument means that each
limiting position is its value at the indicated limiting
parameter. For the cyclic parameter space the fiber claim
follows from absence of pauses and finitely many gap choices.
For the local tests it follows in the same way with a unique
choice of the box variables on roots.

For a fixed conic the components of its preimage on $f$ are
closed intervals or points, and $f$ is one-to-one on each.
Indeed an interval projects to one branch and a reversal
would repeat positive length. The whole parameter circle
cannot occur, since the walk has positive winding. Distinct
nontrivial intervals for that conic have images with disjoint
relative interiors. We use the same assertions on restrictions
of the parameter circle.

### 3. Global signs

We first prove that $f$ has matched excursions as in VI §4.
Use its compact cyclic space $T$ and degenerate set, now
denoted $\mathcal D$. Here all positive placements have
positive orientation. In a connected set confined to (1)
each slot stays on its own parameter interval over that
conic. The circular parameters have continuous real lifts
on these intervals. The integers needed to recover the
four gaps from the lifted differences are constant by
connectedness.

**One degeneration.** A continuum of these placements on
(1), allowing degeneracies and containing a positive placement,
meets $\mathcal D$ in at most one point.

Suppose first it contains $A=P=m$ with $B\ne C$. The two
parameters for $A,P$ are different, by cyclic order. They
therefore use different maximal parameter intervals on
$E=q$, since the projection on one is injective. The branch
intervals in the plane can meet at just one point. This also
holds if one of the intervals is a point. Hence every
coincidence of $A,P$ has this same value $m$.

There cannot also be a total collision. A total collision
would put $m$ on $D=p$. But on a nonlinear hyperbola a
point is never the midpoint of two different points of the
hyperbola. This follows by restricting its quadratic equation
to the line through them.

Suppose there is a second type of degeneration $B=C=m'$,
with $A,P$ distinct. Each pair then uses one fixed branch
for both its slots and the two slots move on intervals
meeting at their common degeneration. Here and below a
constant slot is allowed. Normalize the axes, reflecting
or interchanging coordinates as necessary, so the first
branch has $xy>0$ in the positive quadrant, and the second
has $x^2-y^2=p>0$ with $x>0$. This is possible because $m$
is on the first branch and is a midpoint on the second.
Write $S$ for their intersection on these branches. At $m$
we have $D(m)>p$ by strict convexity of the right branch.
Thus $m_x>S_x$ and $m_y<S_y$. Likewise $m'_x>S_x$ and
$m'_y>S_y$ by strict convexity of the first branch and the
equation of the second.

At $m'$ the two ends $A,P$ of the chord on the first
branch are strictly on opposite sides of $S$ in branch
order. The end with larger abscissa has abscissa greater
than $S_x$, and the end with larger ordinate has ordinate
greater than $S_y$. At $m$ the ends $B,C$ on the second
branch also straddle $S$ strictly. One ordinate is below
$S_y$ and the larger ordinate is above $S_y$ since the
center ordinate is positive and at least one abscissa is
greater than $S_x$. Consequently one slot of the first
pair traverses $S$ in the interior of a branch interval
on $f$, in going from its position at $m'$ to $m$.
The same applies to the second pair. This is impossible.
The two conics cross transversely at $S$, so in two
disjoint parameter intervals $f$ traverses a transverse
crossing. In a small disk the two traversals join alternating
sides. The crossing persists for sufficiently close Jordan
approximants, by the nonzero local degree of the difference
of the two paths. Their parameters are disjoint.

We are left with the first type of degeneration alone.
There the positions of $B,C$ are fixed up to order. Indeed
their line has to be perpendicular to the nonzero gradient
of $D$ at $m$, and the line meets the conic in at most two
points. The order cannot reverse. The vector $B-C$ is a
nonzero continuous multiple of the rotation by a right
angle of that gradient at the varying center of the rhombus.
The center stays in the positive quadrant in coordinates of
the common $E$ branch. This fixes the parameters and gaps
too. The case starting with a degeneration of the other
type follows by rotation of labels.

If only total collisions occur, each is at the intersection
of the two specified branches, which have at most one common
point. The parameters and gaps are again unique. This proves
the assertion.

If $f$ has no matched excursions, assign signs on $\mathcal D$
by VI §4. Extend to decreasing disjoint compact neighborhoods
of the two sign sets as in VI §5. On the complement of their
interiors the areas of limiting cyclic rhombi are bounded
below for each such choice and all sufficiently fine stages.
Consider the compact sets of limiting gated placements at a
fixed stage in that complement. We claim that for sufficiently
small neighborhoods and all sufficiently fine stages no
component meets both prescriptions, and no component is fixed
as a set under an odd shift of labels.

Indeed otherwise let the neighborhoods shrink, taking a
sequence of violating components with mesh tending to zero.
Use the compactness rule of §2. A connected limit entirely
in $\mathcal D$ is impossible by the continuous signs there.
A nontrivial limit containing a positive placement uses a
fixed pair (1). It cannot meet both prescriptions by the
one-degeneration assertion. It cannot be invariant under
an odd shift, since all positions would lie on both conics
and there are only finitely many intersections. A singleton
also cannot give either violation.

For completeness, these two properties of components suffice
to extend the signs. On the compact zero-dimensional space
of components take the quotient by the double shift. This
quotient is again zero-dimensional by using invariant clopen
neighborhoods. The remaining involution is free since no
component is invariant under an odd shift. The two compact
prescribed subsets are disjoint there. Take a finite clopen
partition refined by its image, separating these sets and
with no piece fixed by the involution. Choose opposite signs
on paired pieces and pull back. As in VI §5 extend continuously
to the ambient product by alternating averaging. The odd
degree gives an actual rhombus with no artificial vertex and
with area bounded below, a contradiction. We have obtained
the required matched excursions.

### 4. Perpendicular directions on reflected passages

Use the measurable rigidity of Part II and the compactness rule
of §2. We refer to these two facts as assertions 1 and 2 in this
section. At almost every independent-tangent input pair one
can require every completion to avoid any prescribed null set
in the other slots. Indeed midpoints with a slot in that set
form a plane null set by the Lipschitz tour, and one pulls back
by the midpoint map on independent-tangent charts as in Part II.

Put the common center of point reflection at zero. A reflected passage
is an interval $z$ of $f$ for which $-z$ is also a parameter interval
of $f$, with reversal if necessary. Use arclength. The four parameter
slots can independently trace any chosen intervals on the approximants.
No order on the original boundary is used.

#### 1. Crossing forces a central conic

Let $w$ be an interior position of a reflected passage $z$, $w\ne0$.
Suppose another reflected passage $v$ stays off zero and $w\cdot v$ has
strictly opposite signs at its endpoints. Then $z$ near that visit to
$w$ lies in a single nonlinear rectangular hyperbola **centered at
zero**.

Choose a small parameter interval $I$ about the visit such that $x,y$
on $z(I)$ all satisfy the following statements. Put
$$
                     D=x+y,\qquad d=x-y .
$$
The vector $D$ is nonzero, and on the two ends of the $v$ interval each of
$$
          2D\cdot v-D\cdot d,\qquad 2D\cdot v+D\cdot d
$$
changes sign with strict margins. Also $|d|$ is much smaller than the
minimum norm on the $v$ interval. We use contacts
$$
           A=x,\quad P=-y,\quad B=v(s),\quad C=-v(t).
$$
The two scalar tests
$$
          D\cdot(2B-d)=0,\qquad D\cdot(2C-d)=0                \tag{4a}
$$
each have odd crossing count. Together with
$$
                        R=\det(D,B+C-d)=0                    \tag{4b}
$$
they say precisely that $A+P=B+C$ with perpendicular diagonals. All
joint zeros have area bounded below by a fixed positive number, since
$|A-P|=|D|$ is bounded below and $|B-C|\ge2|B|-|d|$. These margins
persist on the approximants, where $D=A-P$, $d=A+P$ use their actual
positions.

Assume $p<q$ in $I$ are chosen so that for $x=z(p), y=z(q)$ there is no
joint zero. At this pair count (4a) on $R>0$ modulo two. At the
reversed pair exchange $s,t$. The tests interchange up to signs and $R$
negates, so there is no joint zero there either and the two counts are
complementary. This remains true for the two-stage approximants at
these two corners by uniform convergence and compact margins.

On the whole square $[p,q]^2$ of the $x,y$ parameters times the two $v$
intervals regularize the three equations by arbitrarily small
perturbations, tending to zero first at each fixed grid. Require
regularity of the three tests on the faces also and of the two tests
(4a) at the corners, with empty joint zero set of all three tests over
the corners. The last condition follows for the two distinguished
corners by the margins and for the others by dimension. Ordinary smooth
approximation and regular values suffice, using the same perturbations
on all shared faces.

We get a compact one-manifold with ends only on the four square sides.
On each of the two boundary paths from $(p,q)$ to $(q,p)$ the total
number of ends is odd. Indeed it is the change of degree of (4a) on
$R>0$, by the compact boundary count, with the other parameter ends
excluded by the sign margins. Consequently there is an interval
component joining the two boundary paths.

Pass to a connected Hausdorff limit of such intervals at this fixed
fine grid, keeping both the parameters and all four plane positions.
The perturbations may be chosen so small at each index that all roots
are arbitrarily close to actual solutions of the unperturbed equations
on this compact domain. Such solutions away from gates would be genuine
rhombi of uniformly positive area, impossible. Thus the connected limit
lies over the fixed-grid gate set of assertion 2. This step uses
**connectedness in the full tuple space** and does not take components
after projecting to the parameter square.

Pass now to finer grids. A connected limiting set still joins the two
boundary paths. Its two indicated corner pairs are excluded by compact
margins, so its projection has positive diameter. Indeed the boundary
paths meet only in those corners. Since $f$ has no pauses, at least one
of the first two position projections has positive diameter as well.
Therefore along a subsequence the fixed-grid connected limits have
nonconstant plane tuples, and their $A,P$ positions are on one
nonlinear hyperbola $H$ independent of the grid. To see finiteness
here, a connected projection of diameter at least $\delta>0$ costs at
least $\delta$ of length on the assigned hyperbola in $G$. Distinct
nonlinear rectangular hyperbolas meet in a length-null set and $G$ has
finite length.

The possible side pairs are now very restrictive.

* If the connected limit meets opposite sides it puts all $z([p,q])$ on
  $H$, or all $-z([p,q])$ on $H$, and also some position of the
  opposite passage on that same $H$.
* If it meets adjacent sides it puts $z(p),-z(q)$ on $H$, or $z(q),-z(p)$ on $H$.

Thus to obtain a contradiction it suffices to choose $p,q$ with no
joint zero and excluding both bullet points. In particular if an
interval of $z$ is not contained in any one of the supporting conics
and its endpoints are not on a common reflected pair of such supports,
this gives the two required exclusions.

#### 2. Choice of the two endpoints

Let the countable list of nonlinear hyperbolas carrying positive length
of $G$ include their negatives as well. Discard the null set of
positions on more than one of these supports. At almost every parameter
on a specified nonlinear support the tangent of $z$ agrees with that
support's tangent. On a positive-measure set of these parameters the
tangent directions have no atoms, since a fixed direction occurs only
finitely often on a nonlinear hyperbola. The arclength and
almost-everywhere uniqueness assumptions justify all null exclusions in
the independent choices of $p,q$. Reflection carries the second
parameter through another arclength passage of $f$.

If some noncentral $H$ carries positive length of $z(I)$, choose both
parameters from this support in a small interval whose whole image
misses $H\cap(-H)$ and $-H$. This is possible since $H\ne-H$ and the
intersection is finite. Choose independent tangents and use measurable
rigidity for the pair $z(p),-z(q)$. The two points are not on one
support, so have no completion. The same holds for the two interchanged
endpoints, or simply use the reflection of any supposed completion from
the test. The adjacent-sides conclusion is excluded. The opposite-sides
one would require all of this subinterval on the support determined by
its endpoints and a position in its negative, impossible by the choice
of interval.

If two different central supports each occur on positive measure,
choose one typical parameter on each. Again the two tangents can be
chosen independent and the two endpoints, even with the reflection, are
on distinct supports. Both side conclusions are impossible.

If a positive measure of parameters lies on none of the nonlinear
supports, the same choices work when a central nonlinear support also
has positive measure. Indeed almost every position on a nonlinear
support misses all the countably many positive-length lines. Thus
neither the nonlinear nor the zero-level completion is possible for
such a mixed pair.

Suppose finally that almost all parameters lie on none of the nonlinear
supports. Choose any two typical parameters with independent tangent
directions. There are such choices since a single unoriented direction
almost everywhere on an interval would make the passage straight by
integration. In fact the only case remaining is

> On the interval in question, almost all positions are on a countable
list of lines with just two perpendicular directions, with the
corresponding tangents. Both directions occur in positive measure on
every subinterval.

Indeed the two side conclusions of §1 are impossible for any two
typical parameters on this interval, so the joint zero **must** exist.
Thus for almost every independent-tangent pair the measurable
calculation has to use the zero level, placing the two positions on
perpendicular positive-length lines. Taking first a typical pair of
independent directions and comparing each other typical direction with
them shows that only the two directions occur and almost every position
is on such a line. An interval with just one direction almost
everywhere is again impossible. This proves the alternative.

#### 3. Eliminating the two line directions

We now have a dichotomy on the small interval $I$ of §1. Either its
whole image is on a single central nonlinear hyperbola, by continuity,
or the two-line-direction alternative of §2 holds. Suppose the latter
and take its axes as horizontal and vertical.

Choose a still smaller open angular interval in the range of $z$ inside
$I$. There is one since a constant direction on an interval would give
a straight segment. Shrink the chart in §1 as necessary. The angles
orthogonal to our new interval, with one choice of sign, are crossed by
$v$. We can use a chart with $v$ off zero throughout. For precision,
when an endpoint sign change covers several turns take a strict
interior crossing of one of the perpendicular directions, then use the
intermediate value theorem for a small range about that crossing. The
signs at the original ends persist over a neighborhood of $w$, so a
sufficiently small choice of $I$ works. We may take a subinterval of
$v$ crossing a still smaller angular range and staying within the
chosen perpendicular range. For $v$ close to this crossing there are
strictly opposite signs of projection on a fixed pair of $z$ positions.
We can therefore apply §§1–2 with the roles reversed.

More explicitly, choose an angle interior to the $z$ range and use two
$z$ positions at nearby angles on its two sides as the ends of the new
crossing test for $v$. All the strict inequalities of §1 then hold for
any two sufficiently close $v$ positions near a chosen crossing. One
can take a subpassage $v_*$ there still crossing an open angular range.
At an interior level of a continuous angular function a crossing occurs
arbitrarily locally, unless there is a constant subinterval, excluded
here by the absence of straight segments. Use this fixed $v_*$ for the
reversed dichotomy. By shrinking to a nontrivial $z$ interval $I_*$
about any matching angle, we have the strict inequalities of §1 for the
$z$ pair with opposite passage $v_*$. We can take the $z$ image in a
chart missing the coordinate axes through zero, by choosing an interior
angle different from those axes.

For almost every choice of $x$ at a horizontal tangent and $y$ at a
vertical tangent in $I_*$, the joint zero on $v_*,-v_*$ exists and is a
zero-level completion in the first opposite pair. We can impose the
full-measure support conclusions for the $v_*$ positions by the
midpoint argument of assertion 1. In particular the center of the
assigned conics is the intersection
$$
                             o=(-y_1,x_2)
$$
of the horizontal through $x$ and the vertical through $-y$. It is
nonzero. If $v_*$ lies on one central nonlinear hyperbola, this is
impossible. The second opposite pair must use that nonlinear support by
typicality, so its center must be zero.

Thus $v_*$ has the two-line-direction alternative as well. Its two
directions must be the $45^\circ$ lines in the chosen axes and the
second opposite pair uses the different lines of those slopes through
$o$. Both directions of $z$ have positive measure in every open
subinterval of $I_*$. Consequently for every $w'=(a,b)$ on this passage
choose such typical horizontally and vertically tangent positions $x,y$
tending to $w'$. In a subsequential limit $B+C=0$ and $B,C$ lie on the
two different lines of slopes $1,-1$ through $(-a,b)$. Solving gives
$$
                         B=\pm(-b,a)=\pm Jw'.
$$
This computation is only in the case when **both** levels are zero.

It follows that $Jz(I_*)$ lies in the union of the two reflected $v_*$
images. This is impossible. Up to length zero the first consists of
portions of countably many horizontal and vertical lines, whereas the
second consists of portions of countably many lines of slopes $1$ and
$-1$. Their intersection has length zero but $Jz(I_*)$ has positive
length. This completes the proof of the local central-hyperbola
assertion.

#### 4. Aperture of a matched excursion

Suppose $z$ is a full matched excursion from zero back to zero, with no
interior return there. Lift its angle $\alpha$ continuously on the open
parameter interval. Then
$$
                         \sup\alpha-\inf\alpha\le\pi/2 .
$$
Otherwise choose a finite $c$ strictly between $\inf\alpha$ and
$\sup\alpha-\pi/2$, allowing unbounded extrema. At every parameter with
$\alpha<c$ there is an orthogonal crossing on a compact subinterval of
the same excursion by using nearby angles on either side of
$\alpha+\pi/2$. This also applies if the original parameter realizes an
angular extremum. Thus each connected component of $\{\alpha<c\}$ is on
one central nonlinear rectangular hyperbola by the preceding result.
Indeed neighboring local supports have nontrivial overlap and must
agree. A branch of such a hyperbola stays away from zero and is a graph
over the polar angle, by homogeneity of its quadratic equation. Its
angle is strictly monotone along this component, since a pause is
excluded and an angular reversal would repeat a whole nontrivial arc,
contrary to multiplicity one almost everywhere. Neither endpoint can be
at the origin, so both must have angular value $c$, impossible.

Thus the excursion lies in a closed right angle. No claim that the
endpoint directions are omitted is needed.

### 5. What a failed local test requires

Use the matched excursion $z$ and the quadrant just obtained,
with the notation of VI §§8–10. Use the two short arms
$$
                  B(b)=z(b),\qquad C(c)=z(L-c).
$$
Write $I_B,I_C$ for their compact intervals of limiting
directions in $[0,\pi/2]$. Choose the largest angle $\alpha$
of $I_B$ and smallest angle $\beta$ of $I_C$. We may
interchange the names of the arms before doing so.
Use the coordinate function $U=x^k y$ of VI §10 and the
corresponding vector $W$, with $U=y$ when $k=0$.

At two regular parameters $a<d$ of opposite strict derivative
signs for $U(z(t))$, we have the opposite forced signs of
VI §8. We require these positions uniquely visited on $f$,
and neither parameter an endpoint of a nontrivial maximal
interval on any listed conic. We can impose these conditions
on a full-measure set. Delete also multiple-support intersections,
including for supports reflected through zero. More conditions
on the choice will be given below.

Use the box of VI §8 with variables $t,s,w,v$, in particular
$t\in[a,d]$. Its three equations are
$$
                 z(t)-z(s)=B+C,\qquad
                 (z(t)+z(s))\cdot(B-C)=0.                  \tag{2}
$$
The first opposite pair is $A=z(t), P=-z(s)$. Use both
orientations. The two pinned positions are chosen toward
the extremes specified by VI §10 for the respective
forced signs. Make the second sufficiently small after
choosing the first. On $w=0$ one short-arm parameter is
fixed at the first pin. On $w=1$ one is fixed at the second.
This can be the same arm. On roots the parameters of the
four contacts determine the box variables. The ends in
$s,v$ have no roots. The opposite corners $(t,w)=(a,0),(d,1)$
have no roots. At the boundary roots prescribe
$$
       +\quad(t=a\text{ or }w=1),\qquad
       -\quad(t=d\text{ or }w=0).                         \tag{3}
$$
By the homotopies of VI §8 and the count in VI §9, every
continuous fourth test with these boundary signs on roots
has degree one modulo two together with (2). This conclusion
uses only the forced signs, uniqueness and the smallness
conditions there, independently of any gate hypothesis.

Let $D_*$ be the compact set of degenerate roots $B=C$ in
the box, on $f$. On each of its components $b,c$ are fixed
by the multiplicity property and no pauses. The common
position $Y$ is nonzero. As the arms shrink the diameters
in $t$ of all these components tend uniformly to zero.
Otherwise, on some fixed nontrivial interval the translates
$z(t)-2Y_j$ belong to $F$ with $0\ne Y_j\to0$. At every
regular point on that interval with unique preimage on
$f$, all such secants approach its tangent, by compactness
and unit derivative. A subsequential limiting direction of
$Y_j$ is therefore the tangent almost everywhere. Integration
gives a straight segment, impossible.

Call a compact connected set of roots a **link** if it is
a point or if it contains a nondegenerate root and lies on
one pair (1). It meets $D_*$ at most once. In fact if
$B=C=Y$ occurs, the intervals of these slots on the
complementary conic have disjoint interiors in the plane
by multiplicity and the disjoint short parameter intervals.
Their common point is unique, as are the parameters. If
one is stationary this holds as well. At $Y$ the other two
positions are determined by the conic $E=q$ up to order,
since their line is perpendicular to its gradient at $Y$.
The gradient cannot vanish since $Y$ lies on $D=p\ne0$,
using coordinates centered at the conics. Their order is
fixed since $A-P$ is nonzero in the closed original quadrant
of $z$. Their parameters are unique by injectivity on the
tracks. The box variables are then fixed.

At most one of the four slots can be constant on a nontrivial
link. Two fixed opposite positions at a nondegenerate placement
leave a line for the other two. Two fixed adjacent ones
leave a circle intersecting the third support in a finite set.

**Connection rule.** Under collapse there is a link joining
two boundary faces of opposite prescriptions, or two links
from such faces meeting the same component of $D_*$. A
point link allows a boundary face to touch $D_*$ directly.

Indeed the family of links together with the continua in
$D_*$ is closed in the compact hyperspace of continua of
roots. If a nontrivial limit includes a nondegenerate root,
use §2 to fix both supports. Mark in $D_*$ the points
reachable from each boundary sign by a member of this
closed family. The two marked sets are compact. Unless
one of the two stated connections holds, no component of
$D_*$ meets both marks. (A continuum contained in $D_*$
does not change which components are marked.)
Give continuous signs there by clopen separation. Combine
with (3) on the boundary roots.

Extend these two compact sign sets to small disjoint compact
neighborhoods in the box. On the product with the plane
positions, keep the signs on the full preimages of the
neighborhoods. Components of the limiting gate-root sets
outside their interiors cannot meet opposite signs, for
sufficiently small neighborhoods and then all sufficiently
fine stages. Otherwise let the neighborhoods shrink and
the mesh tend to zero, using the positive lower bound on
area outside the chosen neighborhoods for late enough stages.
By §2 the connected limit is a link or lies in $D_*$.
Neither can meet opposite signs, by the one-point property
of a link at $D_*$ and the marking rule.

Now use clopen separation and extension as in VI §6 to
obtain a continuous fourth test. It may depend on the
parameters and the plane positions. It has the prescribed
boundary signs at roots on $f$ and is nonzero on the
limiting gate roots and near the degeneracies. The degree
persists upon interpolation to sufficiently late circuits
of this fine stage. For boundary clearance, all boundary
roots on $f$ have a neighborhood with the sign protected
regardless of the plane positions, and the three equations
stay away from zero on the remaining compact boundary.
All common zeros on the circuits give genuine rhombi with
area bounded below for the fixed stage, by the protections
at the degeneracies and gates. This contradicts collapse
and proves the rule.

### 6. Choices on the two arms

We collect some pin sequences **before** choosing $a,d$.
For each of the two extreme directions, take pins tending
to zero on the specified arm, with directions approaching
that extreme. Require the pin position to be unique on $f$
and to belong to at most one listed nonlinear support.
Also avoid all endpoints of nontrivial maximal parameter
intervals of those supports. These are full-measure conditions.
For clarity write $B(b_j)$ for the pin in this discussion,
interchanging $B,C$ whenever needed.

#### Avoiding a specified pencil

A pencil here consists of the levels of a fixed homogeneous
quadratic form $Q$ defining rectangular hyperbolas centered
at the origin of $z$, with scalar multiples of the form
giving the same pencil. We can keep a choice of at most two
sequences for each extreme so that, given **one** specified
pencil, a sequence is available avoiding all its listed
nonlinear supports eventually.

Indeed take any such sequence of pins. A pin can belong
to listed nonlinear supports of at most one such pencil.
Pass to a subsequence where either no pencil repeats (allowing
absence of any pencil), or one pencil recurs throughout.
In the latter case add a second sequence avoiding that pencil.
To justify this, near the prescribed extreme direction there
are arbitrarily small open arm intervals in the angular
window on which $Q(B(b))$ is nonconstant. If the angle has
a limit, a whole small initial interval is in the window,
and constant level would be zero by continuity, giving a
straight interval. Otherwise take a component of an angular
cap around the extreme with both ends at the same cutoff
angle and an interior value strictly farther into the cap.
Such components occur arbitrarily near zero by the two
distinct limiting angles. No nonzero level is possible on
the component, since a branch has strictly monotone angle
on an injectively traversed interval. A zero level is
again impossible. The function of the arm parameter is
Lipschitz. Its nontrivial interval of values therefore
allows deletion of all listed levels and the images of
the null parameter exceptions. This supplies the second
sequence.

#### A finite list of exceptional directions

After subsequences each chosen sequence has the following
property. Consider any sequence of links, one per selected
pin, each meeting the pin face and $D_*$. Let the arm
lengths tend to zero. Suppose both at the pin root and
at the degenerate root we have
$$
                    A-P\longrightarrow 2Z,\qquad Z\ne0.
                                                               \tag{4}
$$
Then the unoriented direction of $Z$ belongs to a fixed
**finite list**, determined before the test by the chosen
sequence alone.

The slot $B$ has to move from the pin to $Y$, since the
pin is visited only once and $B,C$ have disjoint parameter
intervals. Thus $B$ lies on a nontrivial parameter interval
of its unique conic. If infinitely many pins have no
such interval, keep that subsequence with empty exceptional
list. Otherwise discard the finitely many such pins. Denote the conic
by $D_j=p_j$ using a normalized equation
$$
         D_j(X)=(X-o_j)^T Q_j (X-o_j),\qquad
             Q_j^T=Q_j,\quad Q_j^2=I,\quad\operatorname{tr}Q_j=0 .
$$
Pass to a convergent sequence of the matrices. Both short
slots stay on the branch through $Y$, so their midpoint
cannot be the conic center. At every
nondegenerate root the vector $A-P$ is parallel to
$N_j(M)=Q_j(M-o_j)$ for $M=(B+C)/2$, by the chord on $D_j=p_j$.
The same holds at the degenerate end by continuity. Indeed
$B=C$ occurs only there and $N_j(Y)\ne0$.

If $C$ moves too, $Y$ has to be one of the two ends of the
maximal $B$ interval on this conic. Indeed another nontrivial
interval approaches $Y$ on the same branch and the relative
interiors of their images are disjoint. Take subsequential
limits of the two unoriented directions $N_j$ at the ends.
They give two possibilities for (4).

If $C$ is fixed at $Y$, write $V=B(b_j)$. Then
$$
               N_j(V)=2N_j((V+Y)/2)-N_j(Y).
$$
Take the limiting direction of $N_j(V)$ as well. This is
the direction in (4) unless along a subsequence
$|N_j(V)|/|N_j(Y)|\to0$, by the displayed formula and (4).
In that case
$$
       N_j(Y)^T Q_j N_j(Y)=p_j=N_j(V)^T Q_j N_j(V)
$$
shows that the limiting direction in (4) is null for the
limiting quadratic form. There are two such projective
directions. This proves the finite-list assertion, using
subsequences for all the indicated choices. Keep the union
of the lists for the sequences for both arms.

#### Selecting the long contacts

Choose the names of the arms as follows.

* If $I_B,I_C$ are disjoint keep either naming. If they
  meet only at one angle and that angle is an upper endpoint
  of one and lower endpoint of the other, take $\alpha=\beta$
  equal to that angle.
* In the remaining cases choose the order so that
  $\alpha>\beta$ and their bisector angle $\phi$ lies
  strictly inside one of the two intervals. This is possible
  also when one interval is a point interior to the other.

Use the sequences and the finite lists above for this naming.
In the first case choose opposite strict derivative signs
at $a,d$ with $z([a,d])$ not on one centered conic. This
is possible. The continuous function $U\circ z$ vanishes
at the ends and is absolutely continuous on compact
interior intervals. It is not constant since the zero level
would confine $z$ to a line. Neither is it constant near
an end for the same reason. Thus regular parameters with
nonzero derivative occur arbitrarily near the initial end.
If every opposite pair gave a centered conic interval, take
a sequence of parameters of one strict sign tending to zero
and compare to a single parameter of the other sign. The
overlapping intervals must be on one conic, which cannot
approach the origin. All regular full-measure requirements
may be imposed in this argument.

In the second case choose opposite crossings of the bisector
angle on the oscillating arm. In polar coordinates about
zero,
$$
        U=r^{1+k}\cos^k(\theta-\phi)\sin(\theta-\phi).
$$
In a sufficiently small angular window about $\phi$ the
angular derivative is strictly positive. On a compact
passage in the window from one side to the other, in the
increasing sense, there is a positive measure of parameters
with both $\theta'>0$ and $(U\circ z)'>0$. Indeed otherwise
$(U\circ z)'\le C|U\circ z|$ almost everywhere there since
the radius is bounded below. This precludes a crossing
from zero to a positive value by integration. Reverse the
parameter for the other sense of crossing. Choose $a,d$
from these two sets, in parameter order, avoiding the
finite exceptional directions for $z(a),z(d)$. On a fixed
angular level the angle derivative is zero almost everywhere.
Again $z([a,d])$ cannot lie on a centered conic since the
angle would be monotone. The selected points are strictly
inside the quadrant in this second case.

Finally choose the required sequence separately at each
of $a,d$, with the following exclusion. If $z$ near this
parameter lies on a centered conic, exclude the listed
members of its complementary pencil for the pin at this
end. Only one pencil needs to be excluded per choice.

### 7. Ruling out all connections

Keep $a,d$ fixed and let the short arms shrink to zero.
At each stage choose the first pin sufficiently short along
its selected sequence and then the second pin much shorter.
Here a centered conic means one centered at the origin of $z$.
We verify that none of the alternatives of the connection
rule is possible.

#### The two pin faces

First the second pin can always be taken small enough that
there is no connection from $w=0$ to $w=1$. For this
argument alone fix the outer short arms and the nonzero
first pin, and let the second tend to zero. Use the
quadrant bounds at roots
$$
        |B|^2,\ |C|^2\ \le\
        (z(t)+z(s))\cdot B=(z(t)+z(s))\cdot C ,
$$
which follow from (2) since $z(t)=z(s)+B+C$.
Thus at the first face both short slots stay uniformly
away from zero and at the second both go to zero.

For a single link between the faces, both short slots
would traverse intervals on a common conic from positions
approaching zero to positions bounded away. For two links
with a common intervening degenerate component the same is
true on at least one link after taking a subsequence,
according as the common $Y$ tends to zero or stays away.
The long movements fix this conic along a subsequence.
The limiting intervals are on the two disjoint parameter
arms, both beginning at zero and each continuing a nonzero
distance on this conic. In a closed quadrant only one
germ of a smooth conic through the origin is possible.
The two arms would repeat positive length. This is impossible.

Henceforth use the resulting choices, with both pins and
the outer arms tending to zero.

#### A movement of positive limiting size at a long contact

Let $u$ mean either of the two end parameters $a,d$.
Take a sequence of links meeting $t=u$. Suppose the diameters
of their $t$ projections stay bounded below. We claim that
they must use a fixed centered conic $H$ containing $z$ near
$u$. Both $t$ and $s$ remain on its same maximal parameter
interval $J$ on $z$.

Indeed the movement of $t$ bounds the diameter of its
plane projection from below by compactness and no pauses.
Pass to a fixed conic $H$ by the length bound. At $t=u$ we
have $s\to u$ by uniqueness on $f$ and $s\ne u$ by (2)
and nonzero displacement. The parameter $u$ is interior
to a conic interval by the choice excluding endpoints.
Hence $z(s)$ is on $H$ as well as on $-H$ at these roots.
The distinct positions tending to $z(u)$ force $H=-H$,
so $H$ is centered at zero. The assertion about $J$ follows
by connectedness.

Such a link cannot reach $t$ at the other long endpoint by
the choice of $[a,d]$. Nor can it reach the pin face for
$u$, by the pencil exclusion. The same two exclusions
apply if we first go along the link to a degenerate root,
then within its degenerate component, and then along another
link. We give the details because a change of supports at
such a root would invalidate the test.

At the degenerate root let $t_*,s_*\in J$ with
$$
                       z(t_*)-z(s_*)=2Y .
$$
Here $Y\ne0$, $Y\to0$. The two parameters are close by
injectivity on $J$. If both are interior to $J$, this
degenerate root is isolated within its degenerate component.
Indeed $b,c$ are fixed there and locally we are intersecting
$H$ with $H+2Y$, a finite intersection. If one, say $t_*$,
is an endpoint of $J$, pass to a fixed endpoint. The other
is then interior for all sufficiently late choices. Any
nontrivial connected variation in this degenerate component
would require a germ outside $J$ at $t_*$ lying on $H+2Y$.
For detail, take a compact connected part from the given
root confined to a neighborhood with $s$ interior and
reaching its boundary. Such a part exists on a nontrivial
continuum by the component property applied to its intersection
with a small closed ball. The $t$ interval must be nontrivial
since fixing $t$ fixes $s$ there. Its image lies on $H+2Y$
and cannot continue inside $J$. Two different translations
cannot use this same outside germ. Thus this case too has
a singleton degenerate component eventually. The argument
for $s_*$ at an endpoint uses $H-2Y$.

Now consider a second nontrivial link from the same root.
Some long slot moves. If a moving long parameter starts
inside $J$, its conic, allowing for the negative sign at
$s$, is necessarily $H$. The same is true for a movement
into $J$ at an endpoint. In the only remaining case an
endpoint moves on the outside germ using another conic.
This conic is fixed along a subsequence because the germ
is fixed. The other long position at the root is on both
conics and takes infinitely many values, since one position
is fixed and the sum is $2Y\to0$, never zero. The two conics
would be identical. This again fixes $H$ and keeps both
parameters in $J$, proving the claimed exclusions.

In particular no connection between the two $t$ ends
is possible. Otherwise one link must have $t$ movement
bounded below, by the uniform shrinking of the degenerate
components in that parameter.

#### A connection at one corner

The only remaining pair of opposite prescriptions is
$t=u$ and the pin face for $u$. First suppose that a single
link meets both. By the preceding case its $t$ diameter
tends to zero. Throughout the link $t,s\to u$, by uniqueness.
If $t$ is fixed this contradicts the corner exclusion of VI §8.
If $t$ moves, however little, the curve near $u$ is on a
fixed smooth conic. Indeed the interval starting at $u$
forces its support, and we excluded the endpoints. All
short secants of $z$ between $t$ and $s$ therefore approach
the tangent line at $u$. But on the pin face the forced
sign in VI §8 keeps $B+C=z(t)-z(s)$ a definite angle away
from that line. This rules out a single link.

Suppose then that two links from the indicated faces meet
the same degenerate component. The link from $t=u$ has
shrinking $t$ diameter as before. Up through the degenerate
component we have $t,s\to u$. The other link, from the
pin face, must also have shrinking $t$ diameter. Indeed
otherwise a fixed conic $H$ carries its $A$ slot. Its
limiting $t$ interval is nontrivial and contains $u$, so
$z$ is on $H$ near $u$. Also its $s$ intervals have a
nontrivial limiting interval containing $u$. To see this,
pass to limiting intervals in both parameters. Their
images by $z$ agree by (2) and shrinking of the arms.
The second interval uses $-H$, forcing $H=-H$. This is
incompatible with the pencil exclusion at the pin.
Consequently (4) holds on the pin link with $Z=z(u)$.

If the two limiting direction intervals are disjoint,
$B=C\ne0$ is impossible on sufficiently short arms. If
the chosen extremes are equal and the common direction
is the only one in both intervals, $Y/|Y|$ tends to that
direction. At the degenerate root on the link from $t=u$
the direction of $2Y=z(t)-z(s)$ must approach the tangent
line at $u$. Indeed if $t=u$ use differentiability at $u$.
If $t$ has moved from $u$, use the smooth interval there
as in the single-link case. This contradicts the strict
derivative sign, since $U$ is now the linear coordinate
perpendicular to the common direction.

In all other cases $z(u)$ avoids the finite list of §6,
contrary to (4). The link from the pin face cannot be a
point here since we chose a unique-preimage pin.
This finishes all the alternatives of the connection rule.
The resulting contradiction proves the theorem.

<a id="barrier" name="barrier"></a>

## Appendix to Part VII. Local rigidity near a two-dimensional family

Suppose Jordan curves $\Gamma_n$ with collapsing rhombus areas
converge in Hausdorff distance to a compact continuum $G$ of finite
length. Use plane positions $X=(A,B,P,C)$ and the three equations
$$
        H(X)=(A+P-B-C,\ (P-A)\cdot(B-C)).
$$
The argument uses only the actual curves at positive area. There
are no artificial joins.

### 1. Regular support positions

Fix a countable list of lines and smooth conics. On each support
$S$ use almost every position of $G\cap S$ in its length measure.
At these positions we have the following two properties, taking
a common subsequence.

1. There are genuine passages across every sufficiently small
   window around the position with coordinate in the tangent
   direction. The passage lies in the window between its two
   end levels and the transverse displacement is little-oh of
   the window radius, taking the curve index late first.
2. For each $\epsilon>0$, for some $r>0$, the position is a
   density point on $S$ of positions $Y\in G\cap S$ satisfying
   $$
         |(Z-Y)\cdot N_Y|\le \epsilon |(Z-Y)\cdot T_Y|
           \qquad(Z\in G,\ |Z-Y|<r).
   $$
   Here $T_Y,N_Y$ are the unit tangent and normal to $S$ at $Y$.
   Require the position itself to satisfy this estimate too.

For a specified coordinate $v$, for almost every level $v=t$
the fiber in $G$ is finite, and at every point $p$ in it $G$
has a tangent transverse to that level in the following strong
sense. For all $q\in G$ approaching $p$,
$$
           q-p=(v(q)-v(p))\,w_p+o(|q-p|),\qquad v(w_p)=1.    \tag{1}
$$
At such positions $G$ contains points on both sides arbitrarily
close, except for a null set of levels.

Here is one justification. Use a Lipschitz tour of $G$ as in
Part I §1. Its $v$ coordinate has a finite
fiber at almost every value, by the one-dimensional area formula.
Discard also the images of endpoints, nondifferentiability
positions and zero derivatives of this coordinate. At almost
every level the vectors obtained at different preimages of
the same point by dividing velocity by the $v$ derivative
agree. Indeed the regular parameters are covered up to a null
set by countably many restrictions to compact sets where the
tour extends to a regular $C^1$ arc with nonvanishing $v$
derivative. Use uniform differentiability and continuity of
the velocities on compact pieces, with cubic interpolation
on the gaps. Two such graphs in $v$ have identical first
derivatives at every nonisolated coincidence. This proves
the agreement. Now compactness and the first derivatives on
the original tour give (1), including the two-sided assertion.
These charts give also measurable choices of the other coordinate
as a function of level, with its indicated derivative, on
countably many pieces.

After one subsequence for each of the finitely many coordinates
to be used, we have actual crossing paths at all these points
except on a further null set of levels. Use the countably many
rectangles in the chosen frame with rational ends and two
side walls missing $G$, leaving just the upper and lower
edges available for entry. Take rectangles small enough
that the whole limit is not contained in their closures.
On actual curves record the highest level reached from below
in the rectangle and the lowest reached from above, assigning
the respective entry levels when there is no such path.
Pass to a subsequence on which these two values converge
for every rectangle. Omit the countable set of resulting levels.

Around $p$ choose such a rectangle with the point strictly
inside and the only point at its level in the closure. This is
possible by (1) or directly by isolation in the fiber. By
Hausdorff convergence one of the two limiting reaches goes
strictly past that level. Thus for all small $s>0$ and late
indices there are actual passages across the levels $t\pm s$
remaining between them in the rectangle. In the limit as
$s\downarrow0$ after taking late indices all points of these
passages approach $p$, and (1) gives deviation $o(s)$ from
its tangent, with level as coordinate. In particular any
positive rhombus where three such moving positions give a
nonsingular derivative of the two midpoint equations and one
equal-side equation is impossible. Use an actual point tending
to the remaining fixed vertex. On a product of three trimmed
passages the linearized equations have separation of order $s$
on the boundary and nonzero degree, by interpolating the level
coordinates to affine coordinates with the same endpoints.
The $o(s)$ errors preserve this degree.

Use both coordinate directions and the one-dimensional area
formula to get the assertions for length-almost every position
on each of the prescribed supports.
At almost every position, all nearby secants of $G$ approach
the tangent line. This gives 2 by countable choices of $\epsilon$
and $r$ and differentiation on the support. The good transverse
crossings there for one of two fixed coordinates give 1 also
along the actual tangent by shortening the passages. These
conditions require no interval of $S$ to lie in $G$.

### 2. The barrier

Consider a positive rhombus $X^0$ with the properties of
§1 at all four assigned supports. In each slot use coordinates
$(s_i,w_i)$ along the tangent and normal to its support at
$X_i^0$, subtracting the graph of the support in the normal
coordinate. Thus $w_i=0$ on the support. Assume

* on the supports the three equations hold on a local smooth
  two-dimensional family through $X^0$,
* the four columns of $H_s$ have rank two and each two are
  independent,
* for a nonzero linear functional $\rho$ annihilating $H_s$,
  each $d_i=\rho H_{w_i}$ is nonzero.

All derivatives in these assumptions are at the given tuple.

**Barrier lemma.** Every sufficiently nearby rhombus on $G$
uses these same four supports.

Choose a projection $R$ onto two equations which is nonsingular
on the range of $H_s$. For any two slots kept free, call them
$U,V$, solve $RH=0$ for the other two longitudinal coordinates,
called the solved coordinates. This is smooth in $s_U,s_V$
and all four $w_i$. The remaining test $g=\rho H$ is identically
zero at $w=0$ by the family hypothesis. Also $g_{w_i}=d_i$ at
the base configuration. Thus in a sufficiently small neighborhood
if the nonzero $d_i w_i$ all have one sign then $g$ has that
strict sign. Each solved coordinate has nonzero derivative in
each free longitudinal coordinate by independence of all pairs.

Suppose two distinct slots $U,V$ admit points of $G$ arbitrarily
near their base positions with, respectively,
$$
                         d_U w_U>0,\qquad d_V w_V<0.
$$
We show this forces a genuine positive rhombus, a contradiction.

Choose a sufficiently small fixed cone bound in §1. In all four
slots take the sets of good positions of 2 there with a common
positive radius of validity. In the coordinates based at $X^0$
the bound on normal displacement from a good position is at
most a small multiple of longitudinal displacement, by continuity
of the support tangents. Choose the multiple sufficiently small
relative to the inverse matrices of the two solved columns
of $RH_s$. In particular, if the solved positions on their
supports are good, they are the **only** positions in $G$
in the local windows solving $RH=0$ with these controls.
Indeed subtract two solutions, with one at the good positions.
The linear part in the longitudinal differences is invertible.
The normal differences are bounded by the small multiple and
the nonlinear remainder by a further arbitrarily small multiple
on these windows. This proves uniqueness.

Take the solved windows to have longitudinal radius $M h$ and
the free windows radius $h$, where $M$ is a sufficiently large
fixed constant and then $h>0$ is sufficiently small. All windows
are much smaller than the radius of validity just chosen. Use
actual passages across the solved windows by 1. On the boundary
where a solved slot is at an end level, $RH$ stays away from zero
uniformly for any controls within their windows, with deviations
from the tangent lines bounded by a small multiple of the
respective radii. In fact $RH$ is dominated in the sense of the
linear homotopy there by the invertible solved matrix applied to
the two longitudinal coordinates. The control contribution is
$O(h)$ and choose $M$ first. Then the cone and nonlinear errors
are small compared with $M h$.

Take a point in each free slot giving the specified strict sign
within longitudinal distance $h/8$ of its base. Along the actual
curves take nearby points converging to them. In each slot follow
the curve from there to one of the two ends of the free window.
It must exit by an end since the two sides at small fixed
transverse distance proportional to $h$ miss $G$ by 2 at
the base. Take a subsequence fixing which end is reached in
each slot. This supplies a path from the chosen point to every
intervening longitudinal level on that side.

First hold the specified off-support point in $U$, and choose a
good point in $V$ on its support, at longitudinal distance between
$h/2$ and $3h/4$ on the selected side. We can require both
solved positions at $w_i=0$ for the solved slots to be good too.
Indeed the complement of each good set in any fixed multiple of
the $h$ window has length $o(h)$ by 2, and both solved coordinates
vary with derivatives bounded away from zero in the variable
longitudinal coordinate of $V$. At this control pair the unique
solution of $RH=0$ on $G$ in the solved windows therefore has
$\rho H>0$. In the same way keep the off-support point of $V$
and choose a good point of $U$ giving $\rho H<0$.

The actual control paths can reach these good points in the limit.
At their longitudinal levels the good positions are the only
points of $G$ in the windows by 2. Run the controls together
between the two chosen pairs. At the first end every actual root
of $RH$ on the two solved passages has $\rho H>0$ for late
indices by compactness and uniqueness. At the other end the sign
is negative. Thus on the product of the control interval and the
two solved passages the degree modulo two of $(RH,\rho H)$ is
one. Replace the last test by $1-2t$ in the control parameter,
then the first two by the solved linear map and interpolate
the two longitudinal coordinates to affine crossings. All
boundary exclusions persist. This gives actual positive rhombi
near $X^0$ of area bounded below.

The contradiction excludes opposite signed departures in
distinct slots. If at most one slot admits nearby departures,
$g=0$ forces that slot on its support too. Otherwise every
departing slot has only one possible sign nearby, common to
all the departing slots. Again $g=0$ forces all four positions
on their supports. This proves the lemma.

### 3. Independent tangents

Apply the measurable two-parameter theorem of Part II. Use the countable list of lines and rectangular
hyperbolas carrying positive length of $G$. At almost every
ordered pair $A,P$ with independent tangents, **every** positive
completion then has the local barrier.

Indeed §1 at all four positions and all the regular conclusions
of the measurable theorem apply after deleting a null set of
pairs. In the two midpoint charts used there, every two slot
coordinates are local coordinates and all incident side dot
products with the slot tangents are nonzero. The rank and pair
independence in §2 follow, since the midpoint equations already
have rank two. To see the full local family, take the two
midpoint charts now on the assigned analytic supports. Write
$E=2xy$ and $D=x^2-y^2$ in their common frame. The midpoint
$m$ is not the origin since antipodal positions on a nonlinear
support would have parallel tangents, and distinct zero-level
lines cannot carry a distinct antipodal pair. Now $E(A)=E(P)$
and $D(B)=D(C)$ make the two diagonals perpendicular to
$\nabla E(m)$ and $\nabla D(m)$ respectively. The gradients
are nonzero and perpendicular throughout the local chart.

Finally $\rho H_{w_i}$ cannot vanish. Otherwise $\rho$ annihilates
the two-dimensional image of the entire slot differential.
Write the differential in each slot as
$(\sigma_i dX_i,\sigma_i L_i\cdot dX_i)$, with
$\sigma_i=1,-1,1,-1$ and
$$
          L_i= C-B,\ A-P,\ B-C,\ P-A
$$
in label order. It follows that $(L_j-L_i)\cdot T_j=0$
for each other slot. For an adjacent slot this is a vanishing
incident side dot product, excluded.
