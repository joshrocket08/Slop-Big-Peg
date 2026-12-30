# Compact limits for weak rhombic Big Peg

[Weak rhombic Big Peg](../README.md) · Compact limits · Research draft

Let the Jordan curves $\Gamma_i$ enclose one fixed open disk
and converge in Hausdorff distance to a compact set $K$. Write $M$
for the supremum of areas of rhombi with four vertices on the curve,
in any order.

**Theorem 1.** We have
$$
    K\text{ contains no line interval}\quad\Longrightarrow\quad
                 \liminf_i M(\Gamma_i)>0 .
$$
Line intervals here have positive length. There is no finiteness
hypothesis on length, branching, or the number of circuits, and
no restriction on rectangular hyperbolas.

There is also a necessary condition on every remaining
compact limit of a collapse. A **trace** is the Hausdorff
limit of a single contiguous passage on the approximating
curves. As in EP one first passes to a subsequence with
a fixed compact limiting family of traces.

**Theorem 2.** In a compact limit of $M(\Gamma_i)\to0$,
every open subinterval of any straight segment contains a
nontrivial straight trace. This assertion does not require
an enclosed disk.

**Theorem 3.** If $K$ is locally connected and contains only
finitely many simple closed curves, then $\liminf_i M(\Gamma_i)>0$.
Straight segments, infinite length and infinite branching are
allowed simultaneously.

**Theorem 4.** In every compact collapse limit, each nonstraight
simple arc contains a free Lipschitz graph subarc. The arc
need not itself be a trace. This assertion too is independent
of any protected disk.

**Theorem 5.** Every straight segment in a compact collapse
limit is the concatenation of at most **156 genuine straight
traces**. At most 77 interior positions fail to be flat in
the sense of EP I §5. At locally connected positions flatness
forces the limit to consist locally of the line.

**Theorem 6.** Every nonstraight compact connected subset
of a compact collapse limit $K$ contains a Lipschitz graph
arc free in $K$. Consequently the failures of connectedness
in the small occur exactly on the maximal straight intervals
having no free subinterval. These intervals are disjoint and
at most countably many. Collapsing each to a point gives a
hereditarily locally connected continuum. The same conclusions
hold for each subcontinuum, using freeness relative to it.

**Finite translates.** If $T$ is a fixed nonstraight compact
connected set, only finitely many translations carry $T$ into a
compact collapse limit $K$. This also holds for point reflections.
Neither $T$ nor $K$ needs to be locally connected. See
[Appendix A9](#translates).

**Theorem 7.** If $K$ is locally connected and at most one
point of $K$ is a limit of shrinking simple circuits in $K$,
then $\liminf_i M(\Gamma_i)>0$. Under collapse, the closure
of any increasing union of dendrite traces is itself a dendrite
whenever this closure is locally connected.

**Theorem 8.** In a collapse, suppose a single passage converges
uniformly to two simple arcs traversed in succession. If they
share no nontrivial arc they meet only at the joining point.
There is no restriction on the number or order of contacts
in the hypotheses, and no protected disk is required.

**Theorem 9.** If the original Jordan parametrizations of a compact
collapse converge uniformly to a nonconstant path, then two disjoint
compact time intervals traverse a common nontrivial free Lipschitz
graph arc, allowing backtracking. No restriction on the number or
order of multiple points is needed.

For a locally connected limit, the companion note on
[straight traversals](straight-traversals.md)
proves that the limiting walk of Appendix W, even with
the cuts needed to construct it, has no repeated visit at
an interior point of any of its straight traversals.

In particular a counterexample sequence in the compact case
would need a straight interval in its limit, together with
either a failure of local connectedness or at least two distinct
points approached by shrinking simple circuits.
These are research proof drafts. The general compact case
remains open here.

## Guide

For Theorem 1 assume a collapse and use the notation of
the following notes.

* [EP, isolated arcs and exceptional positions](exceptional-positions.md)
  supplies the free arcs, traces and component records.
  An arc is free if near each interior point the only
  positions of $K$ are on the arc.
* [B, infinitely many branches](branching.md)
  gives the degree arguments. Several parts of B VII need
  only a topological substitute for its length hypotheses.
  We specify exactly where this applies.
* [Appendix G](#cuts) describes positive families at
  artificial joins. [Appendix W](#nested) constructs
  the limiting walk. Every parameter interval in the
  no-line case visits a free Lipschitz graph arc by
  Theorem 4.
  We state the results where used so the main argument
  can be read first.
* [Appendix S](#segments) gives an independent proof
  of Theorem 2. [Its last section](#straight-cuts) strengthens
  this to the uniform bounds of Theorem 5.
* [Section 7](#local-dendrite) proves Theorem 3. The argument
  separates families of rhombi by counting how many opposite
  pairs use nonlinear conics. It builds on the finite graph
  and branching proofs, independently of the limiting walk.
* [Section 8](#geometric-arcs) proves Theorem 4. It uses
  Theorem 2 and [Appendix T](#tangent-tests), which treats
  strictly convex graphs by passing to simultaneous limits at
  the tangents of the four positions.
* [Appendix A](#free) proves Theorem 6 without assuming
  that a given connected set contains paths. It uses Theorems
  2, 4 and 5. Part A10 identifies all failures of local
  connectedness in the small.
* [Section 9](#increasing) proves Theorem 7. It also gives
  a bound of 24 on the number of distinct straight and nonlinear
  conic germs at any one position. Only the two ends of a
  trimmed circuit need uniform estimates in this argument.
* [Section 10](#two-arms) proves Theorem 8 by a separate argument
  using point reflections and the order of visits to double points.
  It gives a restriction on the possible failure of local injectivity
  of a uniform limit of the original paths.
* [Section 11](#uniform) proves Theorem 9. For a genuine
  uniform limit with no repeated arc, a second visit through
  a straight traversal is impossible. Interpolating reflected
  passages and using the geometry of §7c then rules out
  the matched excursions forced by §2.

The new angular argument in §3 compares *two close copies*
of a passage by an interpolation of the rhombus equations.
An essential family of completions would have a fixed vertex,
so the earlier four-arc argument of EP applies. In §§4–6
we use contacts with disks in place of arclength derivatives
of a limiting walk. We will not need the walk to be rectifiable.

## 1. The walk and the positive families

Use polygonal approximants as in EP, with the same common
compact family of traces throughout. Choose the free cuts in
W subject to G. For residual restrictions on pairs or finite
products, successive choices can be made by the category
theorem on sections, using the countable lists of rational
arc patches. Equivalently, retain for each further list of
patches the residual section property on those patches.
A countable intersection suffices at each step.

Write $C_{n,i}$ for the resulting positive Jordan circuits.
All limits are taken first in the original index $i$ at
fixed stage $n$, then with $n$ increasing. At each fixed
stage the circuits consist of a bounded number of true portions
and joins shrinking to a fixed finite list of gate positions.
They converge uniformly in the two-stage sense to
$f:S^1\to K$ of winding one about the fixed center, without
pauses. Thus the maximum errors in the parametrizations tend
to zero with $n$ after taking limsup in $i$. Every parameter
interval has in its interior a smaller open interval mapped
homeomorphically onto a free Lipschitz graph arc of $K$
whose positions are visited only once on the entire walk.
We use this property repeatedly.

Here and below a parameter interval of $f$ confined to a
nonlinear rectangular hyperbola is injective, since a reversal
would repeat a whole arc containing a free position. Two such
disjoint intervals on the same branch have disjoint image
interiors. For each fixed $\delta>0$ only finitely many
different hyperbolas carry images of parameter intervals of
diameter at least $\delta$. Otherwise, by compactness and
uniform continuity, infinitely many intervals contain the
same nonconstant parameter interval, impossible by finite
intersection of distinct conics. The corresponding finiteness
**across the fixed stages** for limiting images of actual
subpaths follows from W §5.

Use the component membership records of EP III §§2–3 at
every fixed stage when taking compact limits of roots,
always retaining all plane positions. For cyclic problems
keep the cyclic parameters with gaps. For boxes also keep
the parameter data in the box. One can use an ultrafilter
in $i$ as in EP. In this proof we use compact connected subsets,
called continua, of these limiting spaces.
Any such continuum of the data projects in each slot to
a finite union of traces as in G. In particular for a projection
on one nonlinear conic, the entire interval is a limiting
image of one contiguous subpath at that stage. These assertions
use the records on the full parameter circle. They apply also
when a slot is restricted to a parameter interval in a test.

**Compactness rule.** A connected set of limiting solutions of
positive area bounded below at a fixed stage has constant plane
tuple or lies on a single pair
$$
        E=2xy=q\quad(A,P),\qquad D=x^2-y^2=p\quad(B,C)
                      \qquad pq\ne0                         \tag{1}
$$
in one translated orthonormal frame. Indeed every solution
uses at least one cut by collapse, so G applies. No mirror
or zero level is possible here. This is a statement on
the full connected set before forgetting the records.

As in B VII §2 the rule passes to connected limits of these
sets as $n\to\infty$, allowing the cutoff to decrease at this
second step, provided the resulting continuum contains a
positive placement. For clarity, discard the fixed-stage
records for this second limit, retaining parameters and
positions. Over a fixed plane tuple the parameter fibers in
the limit are totally disconnected by absence of pauses,
with finitely many choices of gaps in the cyclic case.
The box parameters used later are recovered from the four
slot parameters at roots. Thus a nontrivial continuum has
some motion in the plane. Each opposite pair has some slot
moving a positive distance. Otherwise the fixed pair is
distinct at the positive placement and would confine the
other to a line. Use W §5 on both moving projections to
pass to a subsequence of fixed supports. The same argument
works for limits of connected sets on (1) on $f$ itself,
using the finiteness for $f$ above.

One additional fixed-vertex fact suffices later. On a
residual set of each free graph arc a position $A$ has
the following property. In a connected family of positive
rhombi in $K$ fixing $A$, if on every connected subset
each nonconstant slot projection contains a nontrivial
trace, any nonconstant plane motion requires $A,P$ on
one fixed listed nonlinear rectangular hyperbola.
Here listed means carrying a nontrivial trace. Indeed use
G §2, or EP III §1 through the four-arc rectangle argument.
For fixed $P$ any motion gives a straight interval. For
fixed $B$ or $C$ any motion gives a circular arc with a
trace centered at $A$, excluded generically. Thus all
three remaining slots vary on each nonconstant part.
Apply the extraction in arbitrarily small neighborhoods
of any tuple by boundary bumping. The support at the gate
is unique by excluding the countably many other intersections,
and is closed. This proves the assertion. The motions on $f$
satisfy the required trace property by the free subinterval
property above. We use no finite bound on traces for this
last observation.

## 2. Global signs force a matched excursion

Let $T$ be the space of a circular starting time and four
nonnegative gaps summing to one, in order $A,B,P,C$.
Use the closed degeneracy set $\mathcal D$ on $f$ of B VI §4.
We need continuous signs changing under cyclic shift, with the sign
of the number of the full gap prescribed when one gap is one
(positive for an odd number). An excursion at $m$ means the
closure of one complementary interval of $f^{-1}(m)$, with
the path along it. Two excursions are matched if distinct
and related by point reflection about $m$ and a monotone
homeomorphism, allowing reversal.

Here is a shortcut in the global choice of signs. Let $U$
be the open dense set of parameters mapping into the interiors
of free Lipschitz arcs and fix **one** mark $u\in U$.
The complement of $U$ is compact totally disconnected.
On all total collisions use the sign of the gap containing
$u$. At a full gap use the full-gap rule even if $u$ is
the common parameter. This is continuous. Indeed a total
collision with more than one distinct parameter has every
parameter outside $U$ by uniqueness. At a full gap with
common parameter in $U$, nearby total collisions therefore
still have full gaps.

On the part $B=C$ where $b,c\notin U$ use the component
space. This part is compact and covers every nontotal
degeneracy of this type, since $b=c$ as times would put
an intervening slot there too. On a component, $b,c$ are
fixed and so is $m=f(b)=f(c)$. If $b=c$ it consists of
total collisions with constant sign by continuity. Otherwise
the parameters $a,p$ lie on the two complementary closed
intervals between $b,c$, in definite order. Here lower-case
letters denote the parameter of the corresponding slot.

Suppose two total collisions on the component give different
prescribed signs. The slot on the interval containing $u$
then has to cross $u$. Suppose it is $a$, rotating by two
labels if needed. The $a$ projection includes the closure
$[l,r]$ of the excursion containing $u$, since the two
end witnesses have $A=m$. Take a subcontinuum spanning
that interval and confined to it, by clopen separation
between the two levels. Write $J$ for its $p$ projection.
On its projection to $[l,r]\times J$ we have
$$
                          f(a)+f(p)=2m .
$$

Each projection has singleton fibers on a dense set. Indeed
in any open subinterval of $[l,r]$ take an open free graph
subarc with unique visits. Some open subinterval of $J$ maps
into its reflection, by relative openness in the common image
and continuity. Take there a parameter with unique visit.
The corresponding $a$ has singleton fiber. Interchange the
two projections for the converse. As in B VI §4, cut the
relation at each such interior singleton. The two closed
sides are connected, since a separation on either side
would detach a closed part away from the singleton. Their
projections on the other interval are nontrivial intervals
overlapping only at the cut value by density of the reverse
singletons. The order of the two sides is consistent under
nesting, giving a monotone relation. Vertical intervals
are excluded by the same argument in reverse. Thus we have
a homeomorphism. It makes $J$ a whole second excursion,
since only the endpoints map to $m$.

Without a match the two prescribed sign sets therefore
do not meet a common component. Clopen separation extends
the signs on this compact part, invariantly under double
shift. For instance first take a clopen separating set and
union it with its double shift. Paste with the total
prescriptions and use negative shifted signs on $A=P$.
Continuity gives agreement near full gaps as well.
This argument requires no measure or dimension bound on
the **image** of the multiply visited positions.

This sign assignment is impossible. Apply B VII §3,
“One degeneration”, to the walk here. The proof uses
injectivity on each conic interval, disjoint image interiors
of disjoint such intervals, and impossibility of transverse
crossings on disjoint parameter intervals of a uniform
Jordan limit. All hold by §1. In particular a continuum
on (1) containing a positive placement meets $\mathcal D$
at most once. The proof for the two different types of
degeneration uses just the strict crossing of the two
specified branches in their common quadrant, as there.
No such continuum is invariant under an odd shift, since
then all slots lie in the finite intersection of the two
conics.

To recall the extension step, give the two sign sets
disjoint compact symmetric neighborhoods shrinking to them
in $T$. Work at a sufficiently late fixed stage with all
limiting cyclic solutions outside the interiors of those
neighborhoods, using the records of §1 in addition to $T$.
These solutions have area bounded below by compactness for
each neighborhood choice and all sufficiently late stages.
For sufficiently small neighborhoods and then sufficiently
late stages no component meets both signs and no component
is invariant under odd shift. Otherwise let the neighborhoods
shrink and the stages increase, using §1 on the offending
components. A connected limit in $\mathcal D$ contradicts
the continuous signs there. A limit containing a positive
placement contradicts the preceding paragraph, or is a
point and equally impossible. Now use the clopen partition
of B VII §3 on the component space modulo double shift,
extend and average with alternating signs. The sign at
all small placements is protected on each actual Jordan
circuit by the neighborhoods of the full gaps. The odd
cyclic degree forces a zero on a cyclic rhombus, impossible
by the sign construction and compactness in $i$.

We have obtained matched excursions. Translate their
basepoint to zero and parametrize the common path by
$z:[0,1]\to\mathbb R^2$, so $z(0)=z(1)=0$ with no other
visit to zero. Each of $z,-z$ is a subpath of $f$ up to
monotone reparametrization. We do not assume unit speed.

## 3. Reflected passages and a comparison of degrees

We prove the following local assertion of B VII §4 without
its length assumption.

**Lemma.** Let $z$ and $v$ denote any two reflected passages
of $f$ about zero, so both paths and their negatives are
available. Suppose $v$ stays off zero and $w\cdot v$ has
strictly opposite signs at its ends for some $w\ne0$ on $z$.
Near that visit to $w$, the path $z$ lies on a nonlinear
rectangular hyperbola centered at zero.

Shrink to a small closed interval $I$ around this visit.
For $x,y\in z(I)$ put $D=x+y,\ d=x-y$. Use actual positions
$A=x,\ P=-y,\ B=v(s),\ C=-v(t)$. The three equations are
$$
 F_1=D\cdot(2B-d)=0,\qquad F_2=D\cdot(2C-d)=0,\qquad
 R=\det(D,B+C-d)=0.                                         \tag{2}
$$
For arbitrary positions use $D=A-P,\ d=A+P$. These equations
say exactly midpoint equality and perpendicularity here.
The first two separately have strict opposite signs at the
corresponding ends of $s,t$, for all $x,y$. Every root has a
fixed positive area bound since $|D|$ is bounded below and
$|d|$ is small compared to $\min |v|$. Shrink $I$ first to
give slack in all these conditions. They persist through
all sufficiently close approximations and interpolations.

### 3a. Choosing the two parts of the first passage

If the conclusion fails on $I$, we can find a smaller
interval, still called $I$, an interior time $p$ and
a disjoint nontrivial closed subinterval $J$ in its
interior with the following properties. Reverse $z$ if
needed so $p<J$.

1. Near $p$ and on a slightly larger interval than $J$
   the visits are in free Lipschitz arcs on **both** copies,
   with unique visits. The position $x=z(p)$ and its negative
   satisfy the last fixed-vertex assertion of §1.
2. For $y\in z(J)$ neither $x,-y$ nor $y,-x$ are on a
   common listed conic.
3. For each time $q\in J$, no one listed conic contains
   $z([p,q])$ and some position of $-z([p,q])$, or the
   reverse.

Indeed times interior to simultaneous free visits form
an open dense set by the two parametrizations. If there
is a common free subarc containing no listed subarc at
all, take $x$ on it off all listed supports and their
negatives by category. Take $J$ on the same subarc.
Here and throughout the list can include reflected
supports for purposes of exclusion. If some common free
subarc is on a noncentral listed conic $L$, take both
parts inside it on a smaller arc disjoint from $-L$,
with $x,-x$ on their unique listed supports. Otherwise
central conic subarcs are dense. Unless the whole interval
lies on one of them, pick two different ones and keep
the second away from the first support. This gives all
three requirements by finite intersections. For the
density assertion one may always repeat the first
alternative on any smaller common free arc without a
conic subarc.

Choose two times $q_0<q_1$ interior to $J$ so that for
$y_j=z(q_j)$ and for **every** gate $g$ in the countable
union of stage lists
$$
       |x-g|\ne|-y_j-g|,\qquad |y_j-g|\ne|-x-g| .
$$
These are residual choices, since no gate is the center
of a circle carrying a trace. Also avoid the gates in
the four signed positions, including $\pm x$. Choose $p$
with that last countable exclusion at the outset.

In the actual passages from the two-stage parametrizations,
pick visits to each indicated free position on both
copies, with limiting positions exact for every fixed
sufficiently late stage. This is possible by crossing
a small transverse segment in the graph patch, with fixed
slack of the two limiting ends and uniform two-stage
convergence. As $n$ tends to infinity the selected
parameters tend to the designated times by uniqueness.
We may adjust each of the two parametrizations by a
homeomorphism tending to the identity so the indicated
times agree exactly. This preserves two-stage convergence.
Write $z^+,z^-$ for the approximations to $z,-z$, and
$v^+,v^-$ for those to $v,-v$, suppressing $n,i$.

### 3b. The counts at interchanged corners agree

For (2) on $A=z^+(a), P=z^-(b), B=v^+(s), C=v^-(t)$
use the degree modulo two of $F_1,F_2$ on $R>0$ at a
specified $(a,b)$ when there is no joint root. At the
corners $(p,q_j),(q_j,p)$ there is no joint root for
late indices at each fixed late stage. Otherwise it
would have to use a join and the inequalities at the
selected free positions exclude even a limiting gate.

The counts at each pair of interchanged corners are
equal. Otherwise, as in B VII §4.1, on the parameter
square $[p,q_j]^2$ times the two $v$ intervals take a
small transverse perturbation of the three equations,
regular also on the faces. Its compact one-manifold
of roots has no ends on the $v$ faces. On each of the
two boundary paths from $(p,q_j)$ to $(q_j,p)$ there
are oddly many ends, by change of the indicated degree.
Thus one interval joins these two boundary paths.
Perturbations at each actual index may be taken so
small that the perturbed roots are arbitrarily close
to unperturbed roots in all the data used in the limit.
More precisely take first the compact connected limit
as perturbations tend to zero at that index, giving
an unperturbed continuum with the same side incidences.

Pass to a fixed-stage connected limit with the records.
It cannot have constant plane positions. In fact the
possible side pairs either put both distinct endpoint
positions in a single slot projection, or put the two
slots at an excluded corner in plane positions if
constant. The latter is impossible by the very same
gate inequalities. By §1 it therefore lies on (1).
For adjacent sides the conic of $A,P$ contains
$x,-y_j$ or $y_j,-x$, contrary to condition 2.
For opposite sides one slot goes between the two
endpoint positions on the conic fixed by its signed
$x$. In the first and third choices of §3a even
the two endpoints on that copy are impossible.
In the noncentral choice the other slot stays close
to the reflected arc which misses that conic, also
impossible. This proves equality.

### 3c. Interpolating the corners

Now vary $q$ from $q_0$ to $q_1$. In (2) interpolate the
four positions linearly, with parameter $\lambda\in[0,1]$,
from
$$
            (z^+(p),z^-(q),v^+(s),v^-(t))
   \quad\hbox{to}\quad
            (-z^-(p),-z^+(q),-v^-(s),-v^+(t)),
$$
in the order $A,P,B,C$. The end at $\lambda=1$ is the
negated, interchanged pair of slots for the other corner,
with the two $v$ parameters exchanged. Under the interchange
$D$ stays fixed and $d$ negates. The two $F$ equations
interchange up to signs and $R$ negates. The total degree
of $F_1,F_2$ is odd by the end signs. It follows from
§3b that at either $q=q_j$ the two counts for $R>0$
at $\lambda=0,1$ are complementary. Consequently
$$
          \deg_2((F_1,F_2,R)\text{ on }(\lambda,s,t)
                          \text{ at }q=q_j)=1 .             \tag{3}
$$
This is the same boundary count, with no $s,t$ exits.
All interpolated positions stay arbitrarily close to
the common limiting descriptions as $n$ increases.

There may be roots on the $\lambda$ ends at intermediate
$q$. To control them, first look on the walk itself. In the
$(q,s,t)$ box take **all** solutions of (2) for
$$
                           (x,-z(q),v(s),-v(t)).
$$
No component of this compact set meets both $q$ ends. Indeed
every nonconstant slot projection of each subcontinuum is
the image of a nontrivial parameter interval, hence contains
a trace. The fixed-vertex assertion at the end of §1 would
put $x,-z(q)$ on a listed conic, contrary to condition 2.
Separate the two ends by a clopen partition of these solutions.
Choose a relatively open set $O$ in the box containing the
first part, with closure disjoint from the second and relative
boundary missing all solutions. Thus the three equations have
a uniform positive clearance on this relative boundary, on
the $q_0$ face outside $O$ and on the $q_1$ face in its closure.

Use this **same** $O$ throughout the interpolation at all
sufficiently late stages and actual indices. The three
clearances persist by uniform convergence, even with a
sufficiently small further change in the positions.

**No contribution from a $\lambda$ end.** On either face
$\lambda=0,1$ the degree of the three equations in $O$,
with variables $(q,s,t)$, is zero at sufficiently late
indices of each sufficiently late fixed stage.

Indeed first use $\lambda=0$. Move the position $A$ from
the selected $p$ visit along the actual circuit to its first
exit from a small fixed ball about $x$. The exit is available
by the size of the circuit. Take the radius sufficiently
small for the preceding clearances and the $s,t$ margins.
Decrease it further, depending on the fixed stage, so that
no roots are possible on the $q$ ends for late actual
indices during this variation. For this last assertion
avoid the finite gate set in the closed ball, and retain
the strict distance inequalities of §3a for every choice
of $A$ in the ball. Any exact root on a $q$ end would
have to use a join by collapse. The chosen $-y_j$ are
off the gates and neither remaining slot can be at one
in the limit, by the inequalities.

Nonzero degree would give a compact connected set
of roots spanning this variation of $A$, by clopen separation
and homotopy invariance. In a fixed-stage connected limit
with circuit records the $A$ slot moves from $x$ to
the chosen sphere, and every solution uses a gate.
By §1 the whole continuum uses (1). Its $P$ slot is
close to $-z(J)$, missing the unique possible conic
through $x$ for all sufficiently large $n$ by condition 2.
If there is no listed support through $x$, the motion
was already impossible. For $\lambda=1$ undo the interchange
and negation and move the slot starting at $-x$, using
the reverse exclusion. The argument works on any subsequence
where the asserted degree would be nonzero, and proves
the claim.

Now count boundary roots in $[0,1]_\lambda\times O$.
The mod-two sum of the degrees on the faces must be
zero. Indeed regularize the three equations, including
on the faces, to obtain a compact one-manifold in this
part with ends counted by the indicated degrees. All
edges where two faces meet are clear at this actual
index by the endpoint choices and the $s,t$ margins,
and the relative boundary of $O$ has uniform clearance.
The $q_0$ face contributes one by (3), the $q_1$ face
nothing, and each $\lambda$ face contributes zero by
the preceding claim. This contradiction proves the lemma.

### 3d. The quadrant

The argument of B VII §4.4 now gives a closed quadrant
containing the entire matched excursion $z$. To recall it,
lift its angle on $(0,1)$. If its range has width greater
than $\pi/2$, choose $c$ strictly between its infimum
and its supremum minus $\pi/2$. At every angle below $c$
there is a perpendicular crossing on a compact subpassage.
The lemma puts each connected component of the open set
of times with angle below $c$ on one centered conic, by
overlap and no pauses. Its branch is a graph over polar
angle and the traversal is injective. Its distance from
zero is positive, so both ends must have angle $c$,
impossible. Rotate to the closed first quadrant.

## 4. Two contacts and a box on the walk

Write $B(b)=z(b)$ and $C(c)=z(1-c)$ on two small initial
and reversed terminal intervals, called arms. Their limiting
direction intervals at zero are compact and nonempty.
Let $\alpha$ be the upper endpoint for $B$, $\beta$ the
lower endpoint for $C$. Use the field $W$ and its first
integral $U$ from EP IV §5. In particular $W(R)$ is the
direction of
$$
                  p(R\cdot q)+q(R\cdot p),
$$
where $p,q$ are the two indicated unit directions, using
their common value if the vector vanishes. Here $R$ is
nonzero in the quadrant.

### 4a. Pins and a finite set of forbidden directions

A pin on an arm is a time strictly between zero and its
outer end. We specify candidate sequences of times tending
to zero with directions tending to the indicated extreme,
before choosing the long contacts. Call a pencil the
levels of one translated nonzero harmonic quadratic
$Q(X)=(X-o)^T L(X-o)$ with $L$ symmetric of trace zero
and $L^2=1$, identifying the two choices of overall sign.
We will need to avoid any **one** specified pencil for
each pin. For a pencil not centered at zero there is
an exception if a whole initial arm lies on a level
through zero. We explain below why that exception is
harmless.

Choose a first sequence with the pin position lying on
at most one listed conic, and with time neither endpoint of
a nontrivial maximal conic interval of the walk. Only
countably many positions and times respectively are
excluded. Avoiding countably many positions on any
nonconstant open interval is possible by connectedness.
Pass to a subsequence with no repeating pencil, allowing
absence of a support, or with one fixed pencil throughout.
In the second case add a sequence avoiding all listed
levels of that pencil if possible.

For the latter choice it suffices to have arbitrarily
small intervals near the extreme on which $Q$ varies,
since its range then contains an interval and the
excluded positions, times and listed levels cost
only countably many values. If the angle has a limit,
failure requires a whole initial interval on one level
through zero. If the angle oscillates, take small
components cut out by an angular threshold near the
extreme, both ends at the same angle and the interior
reaching closer to the extreme. Such excursions occur
arbitrarily near zero. A fixed level on any one such
component would have to be a nonlinear conic, since
a zero level uses two lines. On that conic the arm
is injective. A centered one has strictly monotone
angle on a branch. For a fixed noncentral pencil the
same conclusion holds near zero **if the gradient is
not orthogonal to the limiting radial direction**.
We give the precise qualification next.

In fact when the extreme is a unit vector $u$ with
$\nabla Q(0)\cdot u\ne0$, the radial derivative is
nonzero in the entire small cap near zero. A radial
line meets each level there at most once. Equal end
angles would therefore give equal positions. The
same derivative also excludes an initial level
interval through zero. Thus our two choices suffice
for each desired pencil centered at zero or satisfying
this radial derivative condition.

Here is the other feature of the pin sequences. Pass to
further subsequences as in B VII §6 to obtain a finite
list of directions with the following property. Consider
any compact connected families on (1), one per pin, in
which $B,C$ are on the shrinking short arms, the family
contains a degeneration $B=C$ approached by positive roots,
and $B$ **moves** on a parameter interval containing
the indicated pin. Suppose its long diagonal direction
tends uniformly to a fixed unoriented direction. This
direction belongs to the list. Use the analogous statement
for a pin on $C$. We give details to clarify that no
uniqueness of the pin on $f$ is required.

If there is no conic interval at the pin there is nothing
to prove. Pass to subsequences with either this case always
or such an interval always. In the latter case write the
unique short-slot support as $D_j=p_j$, with
$$
              N_j(X)=L_j(X-o_j),\qquad
              D_j(X)=(X-o_j)^T L_j(X-o_j).
$$
Take limits of $L_j$ and the directions of $N_j$ at the pin
and at the two ends of the corresponding maximal parameter
interval. The two short slots stay on the same branch by
connectedness and coincidence somewhere. At positive roots
the long diagonal is parallel to $N_j((B+C)/2)$.
This holds also at a degeneration in the closure of positive
roots. In the application below the degeneration is unique,
as proved in §5. One may use just such a degeneration here.

If $C$ also moves, its nontrivial interval reaches the same
position $Y$ as the $B$ interval at the degeneration. Thus
$Y$ is an end of the maximal $B$ interval on this support,
since the two visits are distinct and overlap in an open
arc is impossible. This gives two possibilities. If $C$
is fixed, write $V$ for the pin and use
$$
               N_j(V)=2N_j((V+Y)/2)-N_j(Y).
$$
Unless $|N_j(V)|/|N_j(Y)|$ tends to zero on a subsequence,
the limiting direction is that at the pin. In the remaining
case $N_j(Y)^TL_j N_j(Y)=N_j(V)^TL_j N_j(V)$ makes the
direction null for the limiting form, giving two more
possibilities. This proves the finite-list assertion.
Combine the lists for all our sequences, including
both quadrant edges as forbidden directions.

### 4b. Choosing contacts

Use the closed path $z$ in the plane. We can find odd
winding disks in the open quadrant arbitrarily near
zero. On every sufficiently short initial interval
there is a free arc with unique visits. Take an interior
position away from both axes, available by absence of
straight intervals. In a small graph neighborhood the
two local sides have different parities by transverse
crossing. The passage is traversed once there and the
rest of the path misses a smaller neighborhood by
uniqueness. This proves the assertion even if the
entire excursion has winding zero about the original
protected disk.

Using EP IV §5 choose two disks disjoint in their interiors
from $z$, with different parities, each touching $z$ at
a position $V_h$, $h=0,1$, with inward displacement from
the disk center to the contact having unit direction $N_h$
satisfying
$$
                          N_h\cdot W(V_h)<0 .                \tag{4}
$$
Use first a trajectory of $W$ from an odd disk forward
to the unbounded component, then slide disks in reverse
to obtain the contact with even disk. Select a visit
at this contact.
For the odd disk use a starting odd
point as near zero as needed, following $-W$ until just
outside the quadrant. Both original coordinates are
nonincreasing up to the exit. The trajectory avoids zero
by taking $U\ne0$, as in EP. The radii in this first-touch
construction are positive and decrease sufficiently
rapidly to give (4).

Both contacts may avoid the finite list in §4a. Indeed
on each ray the closed set of positions of $z$ has no
interval. Its image under $U$ is nowhere dense, since
on the ray $U$ is a constant times the radius to a
fixed positive power. Choose the trajectory's initial
$U$ outside this finite union and nonzero, possible
in an open disk. A sufficiently small radius keeps
all possible touches clear as well.

Take the second contact so near zero that it is outside
any centered conic interval through the **chosen time**
of the first. There are at most two maximal such
nontrivial intervals through a time, by finite intersection
of supports, and each avoids zero. Thus the two selected
times cannot lie in one centered conic interval. In
particular the two contacts are distinct, also immediate
from (4) and opposite disk parities.

Write $Y(r)$, $0\le r\le1$, for the subpath of $z$
between the selected times, traversed in the order
$V_0,V_1$. The actual vertex will be $-Y$. Put
$\ell(X)=X_1+X_2$ in the original quadrant. For sufficiently
small $t>0$ take $Z(s)$, $0\le s\le1$, to be the longer
portion of $z$ from its last visit to $\ell=t$ before
the selected interval to its first such visit after.
Use either orientation on $Z$. Both paths are off zero
and $\ell(Y)>t$. The small omitted portions and closing
chord are near zero, so the disk parities for $Z$ closed
by the chord are unchanged. Here one may shrink the disks
tangentially at their contacts first, away from zero.
Varying either path parameter corresponds to varying a
parameter on the original walk monotonically.

### 4c. Boundary signs

Use the equations
$$
        Z-Y=B+C,\qquad (Y+Z)\cdot(B-C)=0.                    \tag{5}
$$
At each contact select one of the two pin arms by
EP IV §5. Namely for every sufficiently late pin
approaching that arm's extreme, at equal projection
on $R$ near $V_h$ one has
$$
                 N_h\cdot(B+C)\le-\kappa(|B|+|C|)            \tag{6}
$$
for a fixed $\kappa>0$ and sufficiently short arms.
This follows from (4) and monotonicity of the sum
direction in each short direction, as in EP. The estimate
holds for **all** points of the other short arm, including
the limiting endpoint in the implication about equal
projections.

For this choice of arm use a sequence from §4a as follows.
If the one-sided germ of $-Y$ from $r=h$ lies on a
nonlinear rectangular hyperbola $H$ containing **both**
$V_h,-V_h$, avoid all listed levels of its complementary
short-slot pencil. There is at most one such $H$. At a
noncentral $H$ the radial derivative condition holds.
Indeed the equality of the long quadratic at $V_h,-V_h$
makes its gradient at zero perpendicular to $V_h$.
The complementary quadratic has nonzero gradient there
parallel to $V_h$, which lies in the open quadrant.
Thus either extreme of the short arms has nonzero
scalar product with that gradient. This is the only
pencil restriction at that contact.

On $0\le b\le b_*,\ 0\le c\le c_*$ with small fixed outer
parameters choose a nonzero pin for each contact, the
second sufficiently small after the first. Use the
$(w,v)$ square of B VI §8. At $w=0$ use the first pin
and at $w=1$ the second. If the arms differ call the
pins $b_0,c_1$ after relabeling and parametrize
$$
                       (1-w)b/b_0+w c/c_1=1
$$
by increasing $b$ and decreasing $c$, linearly in $v$.
For pins on the same arm interpolate linearly between
their distinct parameters, using the opposite arm
in reverse as $v$ runs from zero to one. Call the
pinned arm $B$ in this case.

At vector roots we have
$$
                   (Y+Z)\cdot B\ge |B|^2
$$
and similarly for $C$. Thus in the different-arm case
no root uses both pins simultaneously, by taking the
second sufficiently small. Consequently at roots the
four slot parameters recover the box variables, including
$w,v$. There is no root at $s=0,1$ by $\ell$. The
$v$ ends are clear, with the scalar test strictly
negative and positive respectively on the vector
roots. The corners $(r,w)=(0,0),(1,1)$ are clear by
(6), since $V_h+B+C$ would be in the open disk.

Prescribe signs on boundary roots as follows,
$$
       - \ \ (w=0\text{ or }r=1),\qquad
       + \ \ (w=1\text{ or }r=0).                           \tag{7}
$$
For any scalar fourth test respecting these signs the
degree with (5) on this box is odd. Use EP IV §§6–7
with $w-r$ and the interpolation from $B+C$ to
$\epsilon n(r)$ in the first equation, where $n$ joins
open-quadrant directions satisfying $N_h\cdot n(h)<0$.
Take $\epsilon$ small before choosing pins. At vector
roots in that interpolation
$$
    (Y+Z)\cdot B\ge (1-\lambda)|B|^2+
                           \lambda\epsilon\nu |B|
$$
with $\nu>0$ bounding the coordinates of $n$ below.
This and the analogous inequality for $C$ give the
$v$ end signs of B VI §8, using the actual zero ends
of the arms here. If one arm is at its outer end,
the other is in the initial interval up to its pin,
or between pins, hence uniformly small by continuity.
If one arm is at zero the other is nonzero.

The same disk test by (6) works throughout the interpolation
at the two corners, since the displacements are uniformly
in an inward cone. Replace the second equation by $2v-1$
and eliminate the two linear equations. Close $Z$ by the
short chord, clear by $\ell$. The two winding parities at
$V_h+\epsilon n(h)$ differ. This proves odd degree.

## 5. What that degree forces under collapse

A link is a point of the root set of (5) or a compact
connected subset containing a nondegenerate root and
lying on (1). Let $D_*$ be the degeneracies $B=C$.
On each component of $D_*$ the two arm parameters are
fixed. Indeed a variation in either parameter would repeat
a free position on two disjoint intervals of the walk.
Both short positions here are nonzero, since they cannot
both vanish on our parameter square.

The $r$ and $s$ diameters of these components tend uniformly to zero
as the outer arms shrink. Failure for $r$ would put a fixed
nonconstant interval of $Y$ translated by $2B_j$ inside the image of
$z$ for some $0\ne B_j\to0$. This forces the interval onto a line by
[Appendix A9](#translates), impossible here. For $s$ use the opposite
translations.

Each link meets $D_*$ at most once. Indeed $B,C$ stay
on their parameter intervals on the short-slot conic.
These are injective and can meet in at most one position
by disjoint interiors, allowing a constant slot as well.
At the common position the other pair is unique up to
order by the gradient and line argument of B VII §5.
The quadrant fixes that order and the parameters are
unique on their conic intervals. We may recover $w,v$
as above. On any nontrivial link at most one slot is
constant, since two adjacent fixed positions give only
finitely many completions on the assigned conics, as do
two opposite fixed positions at a positive placement.

Thus the connection rule of B VII §5 applies. There must
be a link joining opposite prescriptions in (7) or two
links from opposite prescriptions meeting one common
component of $D_*$. To verify all the topological details,
the family of links together with the continua in $D_*$
is closed in the hyperspace by §1. Mark in $D_*$ everything
reachable from either prescribed face set by one member of
this family. The two marked sets are compact. In the absence
of the stated connections they are separated by clopen
signs on $D_*$. Combine these with (7), and take shrinking
compact neighborhoods of the signs in the parameter box.
Apply the same tests on the stage circuits with the same
parameters and (5) using the actual slot positions. Retain
their positions and records as in §1. Above the complement
of the interiors of the signed neighborhoods all limiting
roots at sufficiently late stages have positive absolute
area bounded below. No component there meets opposite
signs for sufficiently small neighborhoods and then
sufficiently late stages. Otherwise pass to a connected
limit as in §1, obtaining a link or a continuum in $D_*$
violating separation by the one-point property and the
marks. Extend clopen signs at one such fixed stage to
a real fourth test in the product with all records,
protecting the prescribed neighborhoods on their full
preimages. Exactly as in B VII §5 the boundary degree
is unchanged. Indeed on the boundary we can interpolate
the scalar to $w-r$ at the actual roots by the protected
signs, then interpolate the three equations to (5) by
uniform two-stage convergence. The actual scalar avoids
zero on all roots for late indices of the chosen stage.
This contradicts the odd degree, proving the rule.

## 6. Excluding the connections

### 6a. The two pin faces

Fix the outer arms and a nonzero first pin, then take the
second pin sufficiently small. This precludes a connection
from $w=0$ to $w=1$. At roots over the first pin both
short positions stay bounded away from zero. At roots
over the second both approach zero, by equal projection
and the quadratic lower bounds. Thus along a sequence
of such connections one of the links must have both
arm positions traveling from positions tending to zero
to positions bounded away from zero. For two links use
constancy of the two short positions along the intervening
degenerate component.

Finiteness in §1 fixes the short conic after passage
to a subsequence. It follows that both initial arms
run on this conic a positive distance from zero. Indeed
their parameter intervals in the link have ends tending
to zero and other ends bounded away. There is only one
germ of the smooth conic through zero in a closed quadrant.
This would repeat an interval with free positions, impossible.

Use this choice henceforth and let the outer arm parameters
and both pins tend to zero along the selected sequences.

### 6b. A link moving a long slot a positive limiting distance

Suppose a sequence of links has $r$ diameter bounded
below. On a subsequence it uses a fixed long support $H$
by the finiteness in §1. Both long slots span intervals
of positive limiting diameter, since $Z-Y$ tends to zero
uniformly. Their limiting images as subpaths of $z$ agree,
forcing $H=-H$ by finite intersection. Thus $H$ is centered
at zero. Both parameters on $z$ lie in the **same** maximal
interval $J$ for this conic. Indeed their two intervals
belong to maximal intervals of size bounded below, with
only finitely many choices by uniform continuity and
disjointness. After a subsequence the two maximal intervals
are fixed. They have overlapping image interiors by the
common nontrivial limiting image. Conversely a movement of
positive limiting size in $s$ implies the same for $r$.

If such a link reaches a degeneracy $B=C=T$, it is isolated
in its degenerate component for all sufficiently late
choices along the sequence. This is the endpoint argument
of B VII §7. The two long visits in $J$ have displacement
$2T\ne0$ tending to zero. At two interior times one is
intersecting $H$ and its nonzero translate, giving only
finitely many points locally. If one time is at an end of
$J$ the other is interior, since the visits are distinct
and become close by injectivity on $J$. A nontrivial
degenerate component would force a germ outside $J$ on a
translate by $\pm2T$, by boundary bumping and constancy
of the short parameters. Such a germ at a fixed end can
serve at most one translation, whereas the translations
are nonzero and tend to zero.

A second nontrivial link starting there must use $H$ as
well. Some long slot moves. Motion from an interior time
or into $J$ forces $H$. The only remaining possibility
uses an outside germ at a fixed endpoint and thus a fixed
other conic along a subsequence. But the opposite position
at the common root takes infinitely many different values
on both conics, since its relation to that fixed endpoint
involves $2T\to0$ nonzero. This proves the assertion.

There cannot be a connection from $r=0$ to $r=1$. Such a
connection would require at least one link as above by
the shrinking degenerate components. The entire $Y$
interval would then be on the same centered conic, contrary
to the choice of the two visits. Similarly no connection
from $r=h$ to $w=h$ can use a link with $r$ diameter
bounded below. Indeed the common conic $H$ then contains
a one-sided $-Y$ germ at $h$, and both $V_h,-V_h$.
All short positions on the link or links use listed levels
of the complementary pencil, by (1) and the intervals
of motion in each opposite pair. This includes the
selected pin, even if its own link is a point, by the
common root. It contradicts §4c.

### 6c. Small links at the corners

Suppose there is a remaining connection from $r=h$ to
$w=h$. Throughout it $Y,Z\to V_h$ uniformly by §6b,
the shrinking degenerate components and (5).

If a single link realizes it, either $r$ is fixed, which
violates the disk exclusion, or the long support contains
the one-sided germ of $-Y$ at $h$. Such a support is fixed
even for arbitrarily small nonzero $r$ movement, by the
nontrivial overlap of any two of these initial intervals.
It contains $-V_h$ and by passage to the limit also $V_h$.
Thus the selected pin is excluded by the pencil choice
of §4c.

If there are two links, consider the pinned short slot,
say $B$, starting on the pin side. If its parameter moves
on this link, the finite-list assertion of §4a applies.
The long diagonal direction tends to the direction of
$V_h$, excluded by the choice of that contact.
If the
parameter does not move on this link, it still has its
pinned value at the other end of the common degenerate
component. Apply the same finite-list argument on the
link on the contact side if the parameter moves there.
Otherwise at $r=h$ the pin is still in force, contradicting
(6) and the disk at the contact. This last use only needs
the pinned position, regardless of the interpolation
parameter $w$. This accounts also for point links.

We have contradicted every alternative of §5. This proves
the compact assertion under the stated no-line hypothesis.

<a id="local-dendrite"></a>
## 7. Locally connected limits with finitely many simple circuits

**Theorem 3.** Let $K$ be locally connected and contain only
finitely many simple closed curves. If the Jordan curves $\Gamma_i$
enclose a fixed open disk and converge in Hausdorff distance to
$K$, then $\liminf M(\Gamma_i)>0$.

There is no bound on length, complexity of the individual arcs,
or branching. For example, the circuit may have infinite length
and carry infinitely many trees of infinite length with diameters
tending to zero. The attachment points can be dense. In a
putative collapse, the proof will first find many open arc
intervals despite allowing this topology.

We use [the finite graph proof](networks.md), abbreviated
FG, and the [branching proof](branching.md), abbreviated B.
A bare section number after FG means a section of its Part III.
The only new input on arcs is [Theorem 4](#geometric-arcs) below,
proved independently of this section. Assume a collapse after
taking a subsequence.

### 7a. The lifted circuit

Here are details of the topological and metric reduction so that
no summability of lengths is needed. We can join nearby points
of $K$ by simple arcs of small diameter. Indeed a compact locally
connected metric continuum is a continuous image of an interval
by Hahn–Mazurkiewicz. If pairs of distinct points tend to the
same point, pass to convergent preimages of both in such a
parametrization. The images of the two short intervals to the
respective limiting parameters give small paths meeting at the
limit point, from which we may extract simple arcs.

The finite core construction of B I §1 therefore applies. Construct
the finite connected graph containing all simple circuits by
the same addition of arcs with interiors outside the graph
so far. If there are no circuits use one point provisionally.
Every point off the core has an arc to it, stopped at first
contact. The end is the same throughout each open component of
the complement, since otherwise a simple arc through that
component joining different roots would give another circuit.
The components are open and path connected by the small arcs
just proved. Any accumulation point of one on the core is
its root, by small arcs to that point. For the same reason
the closures of the components form a null family in diameter.
Otherwise choose points bounded away from their roots in
distinct components and take a converging subsequence. Its
limit must be on the core, forcing the distances to the roots
to tend to zero. The retraction onto the core is continuous.

Each closed attached piece is a compact uniquely arcwise
connected tree with the same small-arc property. Indeed a
simple path between two points of it cannot leave through the
unique attachment and return. Combine the trees at each root.
Such trees admit compatible geodesic metrics of finite diameter.
For an explicit construction start with the root, add arcs to
a dense sequence, and give the newly added part at step $i$
length $2^{-i}$ if nonempty, using any interval parameter.
Retraction to each finite subtree along the branches is
continuous by the same small-arc argument. The sum of the lengths
of intersections of the simple path between two positions with
the successive additions is a metric. To see separation,
retractions to the finite trees converge uniformly to the
identity in the original topology, since every point is joined
by a uniformly small arc to a sufficiently fine finite net.
The metric is continuous by uniform convergence of its finite
sums, each a finite tree distance after retraction. Compactness
gives the original topology, and additivity on arcs gives the
asserted geodesics. Every connected set in a tree contains the
joining arcs of its points, by separation at interior points
of those arcs.

Scale the tree metrics to have diameters tending to zero
and use arbitrary fixed interval metrics on the core edges.
As in B I §§1–2 approximate the parametrized curves by
finite concatenations of simple paths in $K$, using the
small-arc property. Their winding excludes the case of no
circuit. In the one-circuit case use $H=K$, with the original
walks and no artificial seam. Otherwise perform the reduction
of B I §2 to a compact subtree $T$ in the cover, including
the hanging trees.
All compactness and injectivity arguments there use just these
auxiliary metrics. In particular only finitely many pairs in
$T$ have the same projection, all on the lifted core.

Choose the minimizing pair among these as in FG §1, using
successively finer chord partitions of the core edges and
a subsequence with the same minimizing pair. Use the fixed
topological metrics for trimming and retraction as in B I §2.
This gives $H$, a simple circuit $Q$ with trees, locally
injective projection $\pi:H\to K$ with only finitely many
multiple values and finite fibers, and approximating walks
homotopic in $H$ to a positive traversal of $Q$. In the cut
case there is a single seam $V$ with no tree rooted there,
although trees may accumulate at it.

We have the strict length test of FG §1. Two opposite positions
of a cyclic rhombus of side $L$ on $Q$ cannot be joined to
the same projected point by paths in $H$ on finitely many
straight and smooth conic intervals of total Euclidean length
less than $2L$. In the cut case any coincidence of different
lifts is on the core. The relevant simple paths to these lifts
stay in the lifted core and the chord-metric proof there applies
directly. For a coincidence at one lift the combined path contains
one circuit arc between the initial points, so the two end
chords to the intervening vertex suffice.

### 7b. Tracks and open intervals

Every nontrivial subcontinuum of $H$ contains a simple arc.
In fact inside sufficiently small balls the space is a tree,
so use boundary bumping and the joining-arc property. This also
shows that every subcontinuum is locally connected. For example
in a small closed tree ball the components meeting the inner
half and reaching the sphere are finite in number. Two disjoint
such components have distinct routes through the ball, and a
compact tree has only finitely many disjoint arcs of diameter
bounded below. To see the latter, retract to a finite subtree
with uniformly small displacement as in §7a. A long arc contains
the entire subarc between the two projected endpoints when
those projections differ.
Thus each point of the subcontinuum has arbitrarily small
connected neighborhoods, using its component in the ball and
avoiding the finitely many others that come close. This proves
the assertion.

A **track** is a component of the preimage in $H$ of a straight
line or a branch of a nonlinear rectangular hyperbola. It is a
compact simple interval with injective projection, or a point,
as in B I §3. Indeed simple paths in the component project
locally injectively to the supporting line or branch, so have
strictly monotone coordinate. Use the joining arc between
extreme points. Any additional point would give a triod or a
circle, both impossible by local injectivity.

Only finitely many tracks have plane diameter at least any
given $d>0$. In the geodesic metric this gives a uniform
positive lower bound on diameter by compactness. Retract to
the circuit with finitely many tree edges added, moving points
by less than a tenth of that lower bound. The long tracks
therefore contain subarcs in this finite graph of length bounded
below in its auxiliary metric. Distinct tracks intersect only in
finitely many points, using the finite projection fibers and
finite intersection of distinct supports. This proves finiteness
and hence also countability of all nontrivial tracks.

Every open part of every simple arc in $H$ contains an interval
open in $H$ projecting onto an arc free in $K$ which is a
Lipschitz graph. First restrict to an interval of injectivity.
For a nonstraight projection use Theorem 4. On a straight interval
apply Theorem 2 and EP V §9. If no subinterval were free, there
would be a flat point with off-line approaches. A connected
neighborhood in the flat rectangle excludes those approaches
by EP I §5 and local connectedness. In either case the open
arc property lifts after shortening, by local injectivity.
Each such interval contains smaller intervals with genuine
traversals of all their subintervals. Use first exit on the
original curves in the free neighborhood and trim in the graph
coordinate.

In particular the exclusions on three or four rays in
[Chapter X §1](../../rhombic-big-peg.md#s-x-01) hold. The permitted
common dilations for each required moving contact contain
an open dense set in the interval of scales in question.
Intersect the finitely many such open dense sets. This also
handles a fourth slot in a shrinking fan, as detailed in §7e.

### 7c. A zero component lies in one geometry

Use the spaces of ordered positive placements $X_\delta$ on $H$
and the quotient $q:X_\delta\to Y_\delta$ of FG §2, identifying
each component over a fixed center and directed diagonal frame.
The two half-lengths $h,k$ are at least $\delta>0$. Classes
are products of compact intervals of lengths, by the track
description. All the compactness and metrizability assertions
there follow unchanged.

A geometry $g$ specifies four full supports in one of the
following ways.

* Four parallel lines, distinct in each opposite pair.
* In a translated and rotated frame,
  $$
           E=2xy=q_0\quad(A,P),\qquad D=x^2-y^2=p_0\quad(B,C).
  $$
  At a zero level specify one of the two lines for each
  slot, using different lines.

Use only supports carrying nontrivial tracks. This is a
countable list. The **open part** of $g$ consists of placements
in which $H$ is locally an open interval of the individual
assigned support at each of the four positions, in the sense
of projection by $\pi$. These are singleton classes since a
length motion requires both opposite slots to move on one line.
Their images are open in $Y_\delta$.

The closed remainder $R$ in $Y_\delta$ after removing these
open parts has covering dimension at most one. Here are the
details of applying FG §2 beyond finite graphs. As good
positions use the interiors of the genuinely traversed free
graph intervals of §7b, restricted further to straight intervals
or intervals with no straight part. The complement $S$ in $H$
is compact and totally disconnected, since every nontrivial
subcontinuum contains an arc and hence a good position.
For classes with any specified slot in $S$ at some representative
use the two successive slicings of FG §2, by direction and
transverse center coordinate. That argument uses only that the
list of straight tracks is countable, that fibers over positions
are totally disconnected, and that on a line with no track
the entire preimage is totally disconnected. As there, classes
over a listed line with a diagonal on that line cost dimension
at most one.

For the rest cover **all four** slots by compact inner intervals
of the indicated open arcs. On each product, discard the closed
direction and center conditions of FG §2 for the straight pieces.
The rest is a countable union of compact subsets of singleton
classes. Indeed each possible length motion would need one of
the discarded directions at its open interval. Locally the four
positions now lie on four disjoint genuinely traversed arc
intervals. Use FG Part II on compact pieces with these four
patches, restricting so their plane images are disjoint, possible
by positivity. Its proof after the reach subdivision is local
on those four intervals. The same-line mirrors were discarded,
and any of its open principal assignments would be one of the
open parts removed above. This proves the dimension bound by
the countable closed sum theorem as in FG.

Let $Z_g\subset X_\delta$ use the full supports of $g$, with no
track restriction, and let $Y_g=q(Z_g)$. This notation agrees
with B V. Both sets are compact. Each class in $Y_g$ has a unique
**anchor** in $Z_g$, continuously depending on the class. In
fact two different admissible lengths for one opposite pair
would force both different assigned lines to contain the same
diagonal, or would give four distinct collinear positions on a
nonlinear conic. At a given length the lifts are unique within
a class.

In the preimage of each individual support mark the complement
of its open interval positions in $H$, using the same local
test as for the open part of $g$. Add the points over the
origin for the lines of a zero pair. This marked set is compact
and totally disconnected by §7b. Its cardinality need not be
estimated.

Choose a continuous scalar $F$ on $Y_\delta$ negated by cyclic
shift, respecting any consistent disjoint compact sign
prescriptions interchanged by shift. Require the following.

1. Its zero set in $R$ is zero-dimensional or empty.
2. In each $Y_g$ it has no zero at a class with two or more
   marked anchor positions.

These choices are possible by FG §6. For the second assertion,
on $Z_g$ specify the two marked slots and project to their marked
sets. The fibers are finite. Two adjacent fixed vertices
constrain the other positions by circles about the fixed
vertices, and two opposite ones constrain the others by a
line which cannot contain both assigned supports. Use also
the finite lift fibers. Hence the compact subset with these
marks is zero-dimensional by the disjoint refinement argument
of FG Part II §1. The anchor homeomorphism gives the same
assertion in $Y_g$. Avoiding zero on each such compact set
is a countable collection of open dense conditions after
localization off the sign prescriptions to compact patches
disjoint from their other translates. On a patch approximate
by nonzero constants on a fine clopen partition, extend the
small change by Tietze and apply the shifted changes.

Consider a nontrivial connected component $C$ of the zero set
of $F$ in $Y_\delta$. Its points in open parts are dense in it.
Otherwise boundary bumping gives a nontrivial subcontinuum
in the zero set in $R$. For a parallel geometry give rank zero,
and for a conic geometry use the number of **nonzero** levels
among $p_0,q_0$. Choose a geometry $g$ of largest rank among
those whose open parts meet $C$.

**Claim.** $C\subset Y_g$.

It suffices to show that $C\cap Y_g$ is relatively open.
By density and closedness of $Y_g$, it suffices near each
member of this intersection to check just the open parts
meeting $C$. If there are counterexamples tending to this
member, take their representatives converging to a representative
of the member, by compactness.

If the limit is the anchor, three anchor slots are on open
support intervals by the choice of $F$. This fixes those three
individual supports exactly for all late open parts. Three
supports determine the geometry. Three parallel lines give
the fourth by midpoint. Otherwise a nonlinear support fixes
the frame up to symmetries and the remaining level and lines
are determined by the known supports. With three lines of a
fan their directions and intersection determine the last one.

If the limit is shifted from the anchor, a length motion occurred.
At the anchor one member of that pair must be marked and the
other must be on an open line interval along the diagonal.
This is possible only for a zero pair with the marked slot at
its origin $o$. Indeed the parallel case would require the
two distinct levels to be equal. Only that one length can move.
After naming the pair $A,P$ and exchanging its members if
necessary the anchor has the form
$$
  A=o=(0,0),\quad P=(2a,0),\quad
  \{B,C\}=\{(a,k),(a,-k)\},\quad k^2=a^2-p_0,\quad a\ne0 .
$$
At the shifted representative, both $A,P$ are nonzero on
the horizontal axis. The other two slots are unchanged and
on open intervals of their prescribed supports.

This fixes the $B,C$ supports in the approaching open parts.
They are either the same nonlinear conic or the two different
lines of a zero level. In either case they force the conic
type, the frame and the level of this pair. The $A,P$ level
must be zero, since otherwise the rank increases. Thus one
of $A,P$ must be on the vertical axis, impossible at the
limit. This proves the claim.

Notice that the proof did not have to control the sum of two
totally disconnected sets of possible marked positions on a
moving line. It checked the marks only at the anchor.

The continuous anchors of $C$ lie on four fixed nontrivial
tracks, since their connected projections each meet the open
part originally chosen. Every class motion is the standard
attachment just described. A connected component of the lifted
zero set therefore either lies in one class, or has the
geometry, track and attachment properties required at the
start of B V. There is no additional fixed cut exception here.

### 7d. Signs on the seam

Use B V §§1–4 to choose the compact prescribed signs at a
sequence of decreasing cutoffs. We detail the transfer because
a compatible metric on $H$ need not measure plane arclength.

* A class with a shrinking cyclic representative shrinks
  throughout, uniformly in the cutoff, by B I §4. The
  finiteness of long tracks used there is §7b. All
  interpolation arguments on the circuit use the fact that
  a simple path in $H$ between points of $Q$ stays on $Q$.
  The choice of $V$ in the uncut case is possible since
  nontrivial trees are based at only countably many positions.
* B V §§1–2 concern circuit arcs, the unique anchor on the
  full supports, and connected tracks of the seam positions.
  Each of these has the same properties here. In particular
  a nontrivial track ending at $V$ contains a circuit germ,
  since $V$ has no attached tree. Distinct points of one
  component off the circuit have paths to its root sharing a
  nontrivial terminal subarc.
* In B V §3 the requirement of local injectivity for a route
  of length at most $50r$ from the small exceptional circuit
  seam is available by compactness. For each neighborhood of
  $V$ in $H$, connected sets meeting positions tending to $V$
  and having projected diameters tending to zero eventually
  stay in that neighborhood. Otherwise a connected limit
  through $V$ would be nontrivial in a finite projection fiber.
  Apply this observation with projected diameter bounded by
  plane length. All numerical length estimates there are on
  the same straight or smooth hyperbola tracks.
* In B V §§3–4 the countable list of incidental class motions
  is unaffected by the new marks. At a nonstandard motion
  the moving line is one of countably many lines. Either
  neither assigned support contains that line or one does.
  In the latter case the opposite position is at the
  intersection of the supports, the standard attachment.
  In the former case the pair and then the remaining pair
  have only finitely many choices for a specified geometry
  and motion line. The countability of pairwise geometry
  intersections in §4 uses this fact and the same finite
  fibers. Finiteness of geometries capable of carrying a
  connected subset of fixed positive diameter follows there
  from long-track finiteness in §7b.

Thus the sign selection in B V applies with the scalar of
§7c. As there, no lifted zero component meeting the cyclic
placements reaches the seam, and cyclic zeros have both
half-lengths bounded below independently of the cutoff.

### 7e. Cutoff and transfer

Apply FG §7 as in B V §5. Its track compactness is supplied by
§7b, and the strict inequalities on lengths use §7a. At the
shrinking-square alternative in a fan, three lines and the
origin are fixed after passing to a subsequence, and the
corresponding three radial germs occur. If the fourth germ
occurs too we have the four-ray exclusion. Otherwise the
remaining contacts tend to the origin on the fourth line.
At each late stage they are on a **nontrivial** track, even
if the contact itself is an end. Hence there are nontrivial
intervals of possible fourth-line positions arbitrarily close
to the origin. Use the three-ray calculation of FG §7 with
the fourth-line position fixed after choosing its distance
in one such interval. The other three positions are positive
constant multiples in distance on the known germs and can
simultaneously be chosen interior to genuinely traversed
intervals by §7b. The same open dense dilation argument
applies to the equality case of the fan length estimate.

This accounts for every use of traversal or finiteness in
that cutoff argument. Therefore for a sufficiently late stage
no lifted zero component meeting the cyclic placements meets
the cutoff either. The clopen isolation, odd cyclic degree
and interpolation to the original curves of B I §4 and FG §8
apply on the fixed compact $H$. They give a positive lower
area bound on the original curves, a contradiction. This
proves Theorem 3.

<a id="geometric-arcs"></a>
## 8. Free Lipschitz arcs inside arbitrary simple arcs

**Theorem 4.** In a compact collapse limit $K$ every nonstraight
simple arc contains a nontrivial subarc free in $K$ which is a
Lipschitz graph. This applies to each nonstraight open subarc
separately. The given arc need never be approached in one pass along
the original curves. No enclosed disk is required.

Here and in [Appendix T](#tangent-tests) we use EP, the limits
note, Appendix S and the independent two-chart theorem. Call a passage genuine if it is on the original
approximating curves, allowing the preliminary polygonal
approximation of EP. A midpoint chart uses genuine passages for the
two contacts $A,P$, giving odd degree for $A+P=2M$ with clearance
over a neighborhood of the indicated center and directions restricted
as in EP V §5.

### 8a. The reduction to continuous graphs

We use the two-chart theorem of
[Continuation, §6](continuation.md#charts). Its proof uses
only the degree calculation there. Thus two genuine charts with
disjoint closed angular windows modulo $\pi$ on a common subsequence,
overlapping at an interior point of a simple arc, give a free
Lipschitz graph subarc of that arc. Take a nontrivial subarc inside
the smaller ball of the theorem.

Assume a nonstraight simple arc has no free Lipschitz graph subarc.
By Appendix S it has no straight interval. By EP V §5 it has a
continuous graph subarc. The dichotomy of EP V §8 leaves two
possibilities. Strict convexity up to reflection is treated in
Appendix T. For the two tests the issue is lifting both to genuine
passages **with centers still on the graph**. We do this without any
Lipschitz assumption on the graph.

### 8b. Countably many translated copies

Let $S$ be any nontrivial compact continuous graph without straight
subintervals. Then
$$
                         \{v\in\mathbb R^2:S+v\subset K\}
$$
is countable. The same holds for either sign, any fixed positive
scale and allowing a nontrivial open subarc of $S$ in place of $S$,
by taking countably many inner intervals.

Suppose otherwise and choose a nonempty compact perfect set $W$ of
translations, possible since the displayed set is compact. Put
$R=S+W$. Every nonempty relatively open patch of $R$ contains a copy
interval. No such patch lies in a simple arc. Indeed it contains a
graph interval and arbitrarily small translates of a fixed inner
interval of it. In a simple arc the translates would be on the same
graph by local injectivity and continuity of the inverse. This gives
constant increments on a fixed subinterval for nonzero shifts tending
to zero, forcing an affine interval by iteration as in EP V §8.

Thus by the transfer lemma EP V §7, case 1, two ordinary midpoint
tests with disjoint closed angular windows modulo $\pi$ at one point
of $R$ are impossible. This applies to tests on any simple arcs of
$K$. Apply EP V §8 to $S$. It remains only to handle a strictly
convex graph subarc, allowing reflection.

Take two sufficiently close distinct copies of this graph. Over a
common compact inner interval their heights differ at some interior
abscissa $u$, since otherwise a nonzero small shift would give
constant increments of a strictly convex function. Call the graphs
$g,l$ with $g(u)>l(u)$, shrinking the interval for choosing $u$ first
so that a fixed positive half-width $h_0$ is available on both sides.

At the center $(u,g(u))$ the scalar
$$
                       g(u+h)+l(u-h)-2g(u)
$$
is negative at zero and strictly positive at $h=\pm h_0$. The last
inequalities hold uniformly for close copies by strict convexity on
the compact inner interval. Thus there are two tests from horizontal
elimination, one with $h$ positive and the other with $h$ negative,
both bounded away from zero. At every root the chord has slope
$$
                          \frac{g(u+h)-g(u)}{h}.
$$
The compact slope sets for the two signs are strictly separated by
convexity. This is the contradiction.

This preliminary countability result is used before we know that
every nonstraight continuum contains a free arc. A finiteness result
for whole continua follows later.

### 8c. A winding bit cannot change along the graph of centers

Use the notation of EP V §2. A genuine path has limiting support $E$
and both limiting ends outside a closed disk $D$. Stabilize its
winding bits $0,1$ on the interior of $D$ away from $E$, by closing
outside. A witness of a bit means a position off $E$ with that bit.
Both witness sets are open and $E$ has empty interior.

Let $J,P$ be compact graph intervals in $K$ in the same continuous
graph coordinates, neither with a straight subinterval. They need not
be traced. Assume $P$ has no free subarc. Suppose $2J-P$ is in the
interior of $D$. We allow restriction to small subintervals and the
usual separation and direction margins for a chart using the
indicated genuine path and a passage near $P$.

**Lemma.** Suppose that for every $M\in J$ and every sufficiently
small genuine passage with support $T$ near $P$, the set $2M-T$ has
no witnesses of opposite bits. Then at each fixed $p\in P$ the set
$2J-p$ has no witnesses of opposite bits either.

Here sufficiently small means that all passages in a fixed
neighborhood of $P$ of diameter below a fixed positive bound are
admitted, with $2J-T$ inside $D$. The hypothesis holds in the absence
of genuine charts in these patches by trimming a path between two
strict witnesses, exactly as in EP V §2.

#### 1. One common free interval

Suppose instead that two positions of $J$ witness opposite bits at
$p$. The witnesses persist on a smaller open $P$ interval. Take $d>0$
sufficiently small for the small-passage hypothesis and so the two
bits persist for $2M-T$ at the two specified centers whenever $T$ is
a diameter-$d$ trace meeting this smaller interval.

Every such trace contains an interval of a free Lipschitz graph arc.
This follows from EP Theorem 2 for nonstraight traces. For a straight
trace with no free interval, EP I §7 and V §9 make all its points
flat, including its ends. That is impossible at a point of $P$, since
a graph through a flat point must be straight locally by EP I §5.

Use a countable list of compact intervals in free Lipschitz graph
neighborhoods, containing some subinterval of every free Lipschitz
arc. Such a list follows from second countability and rational inner
intervals on chart domains. For each listed interval the set of
positions of the smaller $P$ interval on traces of diameter $d$
containing the listed interval is relatively closed by compactness.
They cover it by first exit. By Baire, on a nontrivial compact inner
interval $P_0$ one fixed free arc $U$ works throughout.

Let $B$ be the union of the supports of all diameter-$d$ traces
meeting $P_0$ and containing $U$. It is compact connected, contains
$P_0$, and stays in the prescribed $P$ neighborhood. For $M\in J$ the
sets $2M-B$ cannot meet both bits. First this holds when $2M-U$
contains a witness, since all the traces then have that common
witness. These centers are dense. Otherwise an entire set $2J'-U$
with $J'$ a nontrivial subinterval of $J$ lies in $E$, contrary to
the sum observation EP V §1. The assertion follows for every center
by openness of strict witnesses.

#### 2. A transition of color

Use the parameter interval of $J$. For $j=0,1$ let $O_j$ be the open
set of parameters $m$ for which $2M(m)-B$ has a witness of bit $j$.
The two sets are disjoint and nonempty, with dense union by the
preceding argument. Thus
$$
                          H=\overline {O_0}\cap\overline {O_1}
$$
is nonempty. At each $m\in H$ the whole translate $2M(m)-B$ lies in
$E$.

In particular $2M(m)-P_0\subset E\subset K$. Since $P_0$ is a
continuous graph without any straight subinterval, §8b gives
countability of $H$.

#### 3. A transition confines genuine passages to the graph

Take an isolated member $m_0$ of the nonempty countable compact set
$H$. It is interior since the prescribed interval may be bounded by
the original strict witnesses. On two sufficiently short adjacent
intervals to the left and right of $m_0$ the dense witness sets
therefore have opposite single bits, by connectedness and the absence
of any further common closure points. Thus on each entire side $2M-B$
avoids the other bit. At $m_0$ it lies in $E$.

Return to the original graph coordinates. Write $M(m)=(m,f(m))$ and
$P_0$ as the graph of $g$. On a fixed common open abscissa interval
inside the graph $2M(m_0)-P_0$, the graphs $2M(m)-P_0$ have heights
$$
                       \psi(m,x)=2f(m)-g(2m-x).
$$
Restrict $m$ to a small closed interval on each side, including
$m_0$. The range of $\psi(\cdot,x)$ on either interval is a closed
interval containing $\psi(m_0,x)$ and nondegenerate for a dense open
set of $x$. Otherwise $2f(m)-g(2m-x)$ would be independent of $m$
throughout an open product, giving constant increments of $g$ on a
subinterval and thus linearity. On a smaller abscissa interval both
ranges are nondegenerate. They cannot overlap in a nontrivial
interval at any abscissa, since by continuity of their endpoints this
would put an open overlap in $E$. Thus they extend in opposite
directions from the base graph. We have open strips immediately above
and below a subarc of $2M(m_0)-P_0$, each missing one of the two
bits, with the missed bits opposite.

In fact $2M(m_0)-B$ has no position in either strip. Otherwise use a
small nontrivial subcontinuum $T\subset B$ about such a position
before reflection. All of $2M-T$ stays in the same strip for nearby
centers. Use the approaching open set of centers witnessing its
missing bit, as at the end of step 2, to contradict the sum
observation again. Thus $B$ is locally confined to $P_0$ near an
inner subarc. Through each such point it contains a genuine
diameter-$d$ trace by construction. A short first exit on a realizing
passage gives a genuine graph interval in $P_0$. By EP V §9 this
contains a free subarc, a contradiction.

### 8d. Transferring a sign change to genuine passages

Take the continuous graph subarc of §8a in the second alternative of
EP V §8 and write $\gamma(x)=(x,f(x))$. It has no free subarc, since
on a free subarc first exit would give a nonstraight simple arc trace
and EP V §9 would apply.

#### 1. A barrier supplied by §8c

Take small contact neighborhoods about two distinct graph positions
and a graph interval $J$ of potential centers near their midpoint.
Choose them with strict separation and a prescribed open direction
range at midpoint roots. All positions here may be restricted well
inside the graph domain. In particular take enough room in $J$ that
the abscissas $(x_X+x_B)/2$ are strictly interior whenever $X$ is in
the first neighborhood and $B$ in the second, with uniform margin.

Suppose no genuine midpoint chart in these neighborhoods, with center
on $J$ and in the given direction range, occurs on any further
subsequence. For a fixed graph contact $B$ in the second neighborhood
consider
$$
                  \Phi(X,B)=y_X+y_B-2f((x_X+x_B)/2).
$$
On every genuine passage confined in the first neighborhood this
quantity cannot have both signs.

Indeed trim between strict witnesses in its limiting support,
obtaining a genuine passage with opposite strict signs at its
limiting ends. Call its support $E$. The simple arc $2J-B$ lies on
the graph of the function being compared with $y_X$. Its two ends
miss $E$ by the horizontal slack. Its mod-two intersection count with
the genuine passage is odd for all late indices. To see this
eliminate the horizontal equation $x_X+x_B=2t$ on the parameter of
$J$ by interpolation to its unique interior solution. The remaining
scalar test on the passage has opposite signs at its ends.
Equivalently interpolate this scalar test first to $\Phi(X,B)$ while
retaining the horizontal equation.

Use a thin closed topological disk about $2J-B$ missing the limiting
ends of the passage. For example a narrow strip about its graph with
two end extensions suffices. After restriction to a short graph
interval $P$ about $B$, $2J-P$ is strictly inside the disk. The
winding-bit argument and §8c work with a topological disk, since the
only use of the disk is to close the passage outside it and evaluate
the mod-two intersection with paths inside. Closing the passage and
stabilizing bits, the two ends of $2J-B$ witness opposite bits by the
odd count. The hypothesis of §8c holds since any genuine small
passage near $P$ with reflected witnesses of both bits at a center of
$J$ gives the excluded chart, by trimming between them. The lemma
contradicts the opposite endpoint bits at this fixed $B$. This proves
the barrier.

#### 2. Lifting a sign change

Write $D(a,b)=f(a)+f(b)-2f((a+b)/2)$. Suppose a pair $(a_0,b_0)$ with
$a_0<b_0$ is in the common closure of the two strict signs of $D$. We
claim that there is a genuine midpoint chart arbitrarily close to
these contacts, centered on the original graph arbitrarily close to
$\gamma((a_0+b_0)/2)$, with directions arbitrarily close to the chord
direction. As always the chart may be on a subsequence preserving the
fixed trace family.

Take the contact neighborhoods and $J$ of the barrier argument as
small as desired, with the required horizontal slack. In any small
open product rectangle about the pair some fixed $a$ has opposite
strict signs at two choices of $b$, or the same with the two roles
interchanged. Otherwise open strict-sign rectangles of opposite signs
would force $D=0$ on the product of the first projection of one and
the second projection of the other. Comparing $(a,b)$ with
$(a+h,b-h)$ there gives constant increments of $f$ on a fixed
subinterval for all sufficiently small $h$, impossible without an
affine interval.

Use the first alternative for notation. Suppose the claim fails in
these neighborhoods. The barrier applies for every $B=\gamma(b)$
between the two strict witnesses. On a sufficiently small
neighborhood of $\gamma(a)$ those two strict endpoint signs hold
uniformly for $\Phi(X,B)$. Through every graph position there take a
genuine trace $T$ of some fixed small positive diameter, contained in
this neighborhood by first exit. For each $b$ the sign on $T$ is
weakly constant by the barrier. The two closed conditions of a single
weak sign cover the whole interval of $b$ and each has strict
witnesses. Thus at some $B_*$ we have
$$
                             T\subset 2J-B_*.
$$
This trace contains a nontrivial interval of the translated graph by
connectedness. There are only countably many choices of $B_*$ by §8b
on rational inner subintervals of $2J$.

Consequently a nontrivial subinterval of the original graph near
$\gamma(a)$ lies in one fixed translate $2J-B_*$ and has the
specified traces in that same translate through all its positions.
Indeed for each fixed choice the graph positions belonging to such
traces form a closed set by compactness of the fixed-diameter trace
family with the indicated containment. Restrict first to a compact
inner interval of the neighborhood. Baire gives the assertion. At any
interior point of the common interval a short first exit along its
trace supplies a genuine interval of the original graph. EP V §9
gives a free Lipschitz graph arc, a contradiction. This proves the
claim.

#### 3. Lifting the two tests

Now take the two changes of sign given by EP V §8. They persist
throughout a common open graph interval of centers. For each change
choose a center where the zero half-widths contain no interval,
possible by the countability argument in that section. Then the
closures of the two strict signs meet at an interior width. Apply
step 2 in arbitrarily small neighborhoods of these contacts, keeping
the chart directions inside the specified window.

Lift the first change, then the second on a smaller center interval
inside the first chart ball. Both charts hold on a common
subsequence. Section 8a gives the excluded free Lipschitz subarc.
Together with Appendix T this proves Theorem 4.

<a id="increasing"></a>

## 9. Increasing unions of dendrite traces

**Theorem 7.** Suppose at most one point of a locally connected
limit $K$ is approached by simple closed curves in $K$ shrinking to
that point. If the approximating Jordan curves enclose a fixed open
disk then $\liminf_i M(\Gamma_i)>0$.

In particular the number of simple circuits can be infinite and the
small circuits need not be disjoint or have a common vertex. In a
compact collapse, without requiring a protected disk, we prove two
facts about the common limiting family of traces.

1. A locally connected trace containing only finitely many simple
   circuits is a dendrite, allowing a singleton.
2. If $D_1\subset D_2\subset\cdots$ are dendrite traces and the
   closure of their union is locally connected, that closure is a
   dendrite.

The second assertion is the main step. Even if a joining arc has a
simple limit except for one identified pair of ends, infinitely many
other identifications may occur in the trees along it. Use the cutoff
argument in a fixed embedded tree, with the cutoff chosen *after*
that tree. Use a completion only to compare signs on positive cyclic
configurations and to limit the geometries needed at the two ends.

Use B and FG as in §7. Call a straight line or a nonlinear rectangular
hyperbola a support. A supported path has finitely many successive
pieces on lines or single branches of such hyperbolas. Assume a
compact collapse throughout.

### 9a. A uniform bound on incident support arcs

We count **directed germs** at a point $p$ of the compact collapse limit
$K$. Two arcs starting there define the same germ if they coincide on
some initial interval.

**Lemma.** The number of germs on straight lines or nonlinear conics
at $p$ is at most 24. More generally the same bound holds if we include
regular real analytic arcs whose curvature at $p$ is nonzero. No
hypothesis on the rest of the arcs or on genuine traversal near the
common point is needed.

Every open interval of any indicated arc contains a smaller open
interval with genuine traversals on all compact subintervals. This
follows from Theorems 2 and 4 and the first-exit argument on a
free Lipschitz arc. We can therefore use an analytic one-parameter
family of solutions with all four arc coordinates nonconstant and
with three independent columns of the differential test. Shrink to an
interval of regular parameter values, and choose the three moving
contacts over genuine intervals by finite intersection of dense open
sets. At a fixed such solution the invertible three-variable degree
gives a positive rhombus, as in Appendix T1. Equivalently, when
the four parameter derivatives are nonzero the moving differential
test of T1 applies directly.

There are at most six directed tangents. Indeed three in an open
semicircle with unequal successive gaps are excluded by the three-ray
test of [Chapter X §1](../../rhombic-big-peg.md#s-x-01). Scale the coordinates by $1/r$ around $p$ with
$r\downarrow0$. The analytic parametrizations at parameters $r t$
converge analytically in these coordinates to their tangent rays at
parameter $t$. The implicit function theorem at the transverse ray
solution, keeping the fourth scaled parameter fixed, gives analytic
actual solutions on the germs. Each original parameter has strictly
positive derivative at zero, as required. Among four directions in an
open semicircle some triple has unequal gaps. Split any seven
directions into two open semicircles avoiding their endpoints to
obtain the bound.

Fix the positive horizontal ray at zero as tangent. On its upper
closed side write the analytic graphs as $y=u(x)$ for $x>0$ with
$$
           u(x)=a x^2+O(x^3),\qquad a\ge0,
$$
where the only germ with $a=0$ that we use is the axis itself. There
are at most two germs on this side, as follows.

#### Two close coefficients

Suppose $f<g$ have coefficients $a,b$ with $0<a\le b<3a$. We give the
argument also for $a=b$. Let
$\gamma(s)=(s,f(s))$. Solve for $p,q$ near $s$ by signed chord
distances $d,-d$ on this graph. These functions are analytic because
the signed chord length from $s$ to $p$ is
$$
     (p-s)\sqrt{1+\left((f(p)-f(s))/(p-s)\right)^2}
$$
with derivative one at $(0,0)$ in $p$. Define
$(x,H)=\gamma(p)+\gamma(q)-\gamma(s)$. Solve the first coordinate for
$s$ in terms of $x,d$ since at $d=0$ it equals $s$. Both $s$ and $H$
are then analytic in $x,D=d^2$ by symmetry. At $D=0$ they equal
$x,f(x)$ respectively, and $H_D(0,0)=2a$ by using
$p=s+d+O((|s|+|d|)^2)$ and $q=s-d+O((|s|+|d|)^2)$.

Thus $H=g(x)$ gives a positive $D$ for small $x>0$ with
$D/x^2\to (b-a)/(2a)<1$. For $d=\sqrt D$ the three abscissas are
strictly positive and tend to zero, so they are nonconstant analytic
functions on the open positive interval. The parallelogram has equal
adjacent sides and positive area by strict convexity of $f$. The test
with the $g$ contact fixed has invertible derivative. Indeed in the
other three variables use the two signed distances and $s$ as
coordinates. Equal sides eliminates one distance, the horizontal
equation eliminates $s$ and the height equation has derivative
$2d H_D\ne0$. These are the usual tests up to invertible row
operations at the solution. This case is impossible.

#### Three widely separated coefficients

If three germs $f<g<l$ remain, let their coefficients be
$0\le a<b<c$. The case just proved gives $b\ge3a$. For an abscissa
$t>0$, put the long contacts $A,P$ on $l,f$ at abscissas
$t(1-d),t(1+d)$ respectively. Put the short contacts $B,C$ on $f,g$
at $t-t^3 s,t+t^3 s$. The horizontal equation is automatic. Divide
the vertical midpoint equation by $t^2$ and the orthogonality
equation by $t^4$. Both are analytic through $t=0$, with values
$$
  c(1-d)^2+a(1+d)^2-a-b,\qquad
  4ds+\big(a(1+d)^2-c(1-d)^2\big)(b-a) .
$$
The first is positive at $d=0$ and its minimum on $[0,1]$ is
$4ac/(a+c)-a-b<0$, also when $a=0$. It has a simple zero in $(0,1)$.
There the second determines $s$ with nonzero derivative.

The resulting analytic solution has positive area, with the vertical
separation of $B,C$ asymptotic to $(b-a)t^2$. The residual test has
rank two in $d,s$ and the horizontal equation independent of these
variations has nonzero differential in the full four parameters. All
abscissas have strictly positive derivative at zero. This again
contradicts collapse.

The same bound holds below by reflection, so there are at most four
germs per tangent and at most 24 in total. The proof includes
arbitrary spacings of curvature scales.


### 9b. A completion and a restricted length test

To prove the second assertion write $U=\bigcup D_n$ and put
$Z=\overline U$, locally connected by hypothesis. Give $U$ the metric
$$
                 d(x,y)=\operatorname{diam}[x,y]
$$
using the unique arc in any $D_n$ containing the two positions. Arcs
agree by the inclusions. These are the only arcs we use in $U$. The
triangle inequality follows from the tree property in each $D_n$.

The completion $T$ is a compact dendrite, and every interior point of
every arc joining two points of $T$ belongs to $U$. Here are details.

First, $Z$ contains no infinite pairwise disjoint collection of
subcontinua of diameter bounded below, by Theorem 6 and local
connectedness. For every $\epsilon>0$ a finite subtree $F\subset U$
approximates $U$ to within $\epsilon$ in $d$. Otherwise add
repeatedly a branch from $F$ to a point at distance at least
$\epsilon$ from it, adjoining the unique route computed in a common
$D_n$. Compact closed subarcs off the old tree of diameters at least
$\epsilon/2$ would contradict the disjointness observation. On each
finite subtree $d$ induces the original topology by continuity of the
arcs. This gives total boundedness. Take nested such $F_i$ with
errors decreasing to zero. First-point retractions $r_i$ from $U$ to
$F_i$ are nonexpanding and extend over $T$, with the same errors. In
particular the projections separate points and are compatible for
nested trees.

For clarity, two distinct $x,y\in T$ have distinct projections to
$F_i$ for all large $i$. The arcs $[r_i x,r_i y]$ are then nested,
extended only at their ends. Their union together with $x,y$ is an
arc since the added tails have diameters tending to zero. Each
interior point $z$ separates $x,y$. Indeed it lies strictly between
the projections for some $i$, and then $T\setminus\{z\}$ has separate
branches there.
More explicitly a point other than $z$ projects away from $z$ at some
sufficiently late stage. At any common stage with projections away
from $z$, lying on the same side (the same component after deleting
$z$) is independent of increasing that stage, by tree retraction. The
sides are open by continuity of the retractions. This proves
separation and uniqueness of the arcs. The $d$ diameter of each arc
equals its endpoint distance by passage to the limit on the finite
trees, so the space is locally connected.

The plane projection $\pi:T\to Z$ is continuous and injective on $U$.
It is onto by compactness.
All fibers are totally disconnected, and every point off $U$ is
terminal. On a nontrivial track (a component over a line or a single
branch), an arc projects monotonically and injectively by interior
injectivity. There are no triods in a track, so it is an arc. There
are only finitely many tracks of diameter bounded below, by
retraction to $F_i$ as in §7b. Distinct tracks on distinct supports
cannot share a subarc. We use length on the finite tree in this
argument only in an auxiliary interval metric.

Suppose that $\pi$ is not injective. Fix a multiple value $p$.
Call a point of $T\setminus U$ over $p$ usable if it is an end of a
nontrivial track. The plane germs at distinct such ends are distinct
by injectivity on $U$. By §9a there are only finitely many usable
ends over $p$.

Take the finite list of these ends and the point of $U$ over $p$ if
there is one. Pad the list with further points over $p$ if needed
to have at least two positions. On their finite spanning subtree
use the successive chord metrics of FG §1. Minimize the distance
between distinct listed points, passing to a subsequence fixing
the minimizing pair $x,y$. These metrics use Euclidean chords on
finer partitions of each projected edge and linear interpolation on
parameter intervals. Subdivide the subtree in advance at the listed
points and all branch points, adding interior vertices as needed so
each edge projects injectively. This is possible since every open
edge is in $U$, with a repeated projection along its closure possible
only at the listed positions over $p$.

The interior of $[x,y]$ is in $U$ and contains no point over $p$,
since such a point would be listed, violating minimality. Retain
$[x,y]$ and all its trees at interior positions, discarding all
branches based at $x,y$. This is a closed subtree by the small
arc property. Identify $x,y$ to $V$ to form $H$, a simple circuit
$Q$ with attached trees. The circuit projects injectively. We use
the same letter for the plane circuit and take it positively
oriented. All inner compact arcs of
$Q$ avoiding $V$ belong to some $D_n$. Indeed every compact inner
portion of $[x,y]$ is in one of the finite trees used above. There is
no branch based at $V$. Tracks in $H$ are still embedded intervals,
since at $V$ the two germs of a track cannot overlap in the plane.
The finiteness at a prescribed positive scale holds here too by the
finite tree argument with the circuit retained.

We need just this restricted length test on $H$.

> From opposite vertices of a positive cyclic rhombus of side $L$ on
$Q$, two supported paths to positions over **$p$** have total plane
length at least $2L$.

Indeed if they reach the same lift, their union contains one of the
two circuit arcs and the two side chords through the intervening
vertex suffice. Otherwise each terminal position other than $V$ is on
the list. Indeed if it is outside $U$ the last nonconstant support
piece makes it usable. Discard detours in the attached trees. The
paths are now in the finite spanning tree with $x,y$ identified. In the chord metrics the lower
limit of the circuit distance between the initial slots is at least
$2L$ and the upper limit of the lengths of the paths is at most their
total plane length, exactly as in FG §1. If the latter were strictly
smaller, in some minimizing metric the terminal portions off $Q$ have
lengths adding to less than the circuit distance between their roots,
allowing either length to be zero. Join the roots in $[x,y]$. The
omitted complementary length exceeds the total of those portions.
This gives a shorter listed pair over $p$ in the finite tree,
impossible. No test is claimed for the other multiply covered plane positions.

### 9c. Embedded trees and the two ends

Call an end of the cut circuit usable if its germ at $V$ follows a
support. Choose pairs of points $E_l^+,E_l^-$ on $Q$ approaching $V$
from opposite sides and let $J_l$ be the closed joining arc avoiding
$V$. They can be chosen so that on each side any **fixed** support
containing the chosen points infinitely often carries the
corresponding circuit germ. Indeed use the countable list of supports
carrying arcs in $H$. On a side with no usable germ avoid the first
$l$ supports. Otherwise a finite union of supports would cover a
whole initial interval, and by finite intersection a single support
would carry a germ. On a usable side simply stay on the germ.

Take one $D_n$ containing $J_l$. Retain $J_l$ and the trees in $D_n$
attached at its interior points. This gives a compact embedded dendrite
$T_l$ in $U$ by §7a. It also embeds in $H$, since the retained roots
are strictly between $x,y$ and the tree metric $d$ induces the given
topology on each $D_n$ by the small-arc property. There is no branch
based at either end of $J_l$. We
have genuine paths whose positions are uniformly approximated by
paths in $T_l$ from one end to the other, in the direction of the
positive circuit. To see this, approximate a realization of $D_n$ by
paths in $D_n$ by the small-arc property. The projections to a longer
arc of $Q$ in a larger $D_n$ may be used, taking the original $n$
large enough to contain this longer arc. Their projected ranges
contain $J_l$ eventually. Trim between the last visit to the first
end and the next first visit to the second, reversing the traversal
as needed. The open part projects strictly between the two ends so
the trimmed paths have the asserted property.

All uses of genuine approximation in this step are at **fixed** $l$.
In particular the error in these paths can be required as small as
desired after fixing any cutoff on $T_l$.

### 9d. Prescribing signs by looking only at cyclic representatives

Write $(A,B,P,C)$ for the ordered slots and $h,k$ for their
half-diagonals. Work first on the positive cyclic rhombi on the fixed
simple circuit $Q$. At every positive cutoff the positions form a
compact set. We use equivalence by positive length motions, as in FG
§2, in which the center and directed frame are fixed and each slot
moves continuously on its track in $H$. A class is a product of two
intervals of half-lengths, restricted to positive lengths. Two cyclic
representatives in a class interpolate on $Q$ by linear changes of
these lengths, since simple paths in $H$ joining points of $Q$ stay
there. In particular the equivalence relation on positive cyclic
representatives is closed relative to pairs of such representatives.
Also the entire class shrinks uniformly as any cyclic representative
shrinks. The proof of B I §4 applies by long-track finiteness. In
detail, failure would give straight tracks of length bounded below
through opposite vertices, going in opposite directions as those
positions approach the same point of $Q$. Pass to fixed tracks, whose
intersections with $Q$ are intervals. Opposite vertices cannot use
one straight circuit germ since a third would lie between them there.
On two distinct straight germs the short circuit arc has a strictly
monotone projection across the join, again impossible by the midpoint
equation. One vertex at the common position allows the same one-germ
argument.

Let $\mathcal V$ consist of the positive cyclic positions whose class
in $H$ has a representative with a slot at $V$. For a specified such
slot the condition is closed among positive cyclic positions. In fact
keep the length of the other pair at its cyclic value. If the chosen
length were to tend to zero along a sequence having positive cyclic
limit, the two straight motions would give paths on tracks from
opposite cyclic positions to projected position $p$, of total length
their original diagonal. This contradicts §9b. Otherwise use
compactness of the tracks. This also shows that if a class of cyclic
representatives on $J_l$ reaches $E_l^+$ or $E_l^-$ in $T_l$, every
positive limit of those cyclic representatives belongs to
$\mathcal V$, with that slot the seam label.

On $\mathcal V$ and on cyclic positions of sufficiently small side
prescribe the signs of B V §1. To recall their properties, on small
cyclic positions they give the sign of
$$
                   \max(g_1,g_3)-\max(g_2,g_4)
$$
for the four gaps on $Q$, up to one global reversal. They agree
between equivalent representatives on the prescribed set. On
$\mathcal V$ the seam label is unique by the four distinct rays of a
positive placement. When at least one germ is usable, with seam label
$A$ the sign is positive (default) except possibly for the
exceptional clopen part $N$ of B V §1. In this case there is just one
usable germ $R$, taken outgoing by reflection and reversal if
necessary. On $N$ every cyclic representative has $A=V$, $B$ on $R$,
and $P,C$ near $V$ on the other germ $L$. There is no straight motion
of $A$, and the direction of $AP$ is different from that of the
available straight germ if present. The exceptional set can be
confined as close to the total collision as desired. These facts use
only the simple circuit, straight motions, absence of a tree rooted
at $V$ and the uniform shrinking just proved. When neither germ is
usable the signs on $\mathcal V$ need only be continuous and
compatible with the small signs, as provided by the first-hit proof
there.

We specify a small fixed enlargement of the prescriptions in the
space of positive cyclic representatives on $Q$. It still gives the
same signs in a neighborhood of each prescribed position and gives
consistent signs to equivalent positions in the enlargement,
including when one is in the original prescription. For detail adjoin
the four types of total collision in the compact cyclic parameter
space with gaps of §2, with their full-gap signs. The two
prescribed parts are now disjoint compact sets. The closed relation
of equivalent pairs cannot acquire a pair of opposite signs in their
product by taking limits. At total collisions this follows by uniform
shrinking and the interpolation on $Q$ keeping one and the same gap
larger than $3/4$ throughout for sufficiently small side.

Thus take small disjoint closed sign neighborhoods related by cyclic
shift with no such pair. Fix these once and for all. They cover all
cyclic positions having a slot sufficiently close to $V$ **on $Q$**,
by compactness.

At fixed $l$ and positive cutoff $\delta$ use the ordered placements
$X_\delta$ with both lengths at least $\delta$ on $T_l$, and the
length-class quotient $Y_\delta$ of §7c. Let $\mathcal C$ be the
compact set of classes with a cyclic representative on $J_l$, and
$\Sigma$ those with a slot at either end in some representative.
Prescribe the signs $U_+,U_-$ obtained as the class images of the
enlarged signed cyclic sets above, restricted to positions in
$X_\delta$. These are disjoint compact sets. They cover
$\mathcal C\cap\Sigma$ for all sufficiently large $l$ uniformly in
the cutoff, by the convergence to $\mathcal V$ or to a total
collision. Every cyclic representative outside the sign neighborhoods
has
$$
                         h,k\ge\eta>0                       \tag{1}
$$
uniformly, by simplicity and compactness. Fix such an $\eta$.

### 9e. The possible routes from a cyclic position to an end

The scalar selection and component theorem of §7c apply on each
$T_l$. Here open intervals are needed only in the tree itself.
A nonstraight subarc contains a Lipschitz arc free in $K$ by
Theorem 4. A straight subarc is locally an open line in $Z$ at
all but finitely many interior positions, by Theorem 5. Indeed at a
flat position any connected neighborhood in $Z$ sufficiently small
lies in that line by EP I §5. Theorems 2 and 4 and first exit on free
intervals therefore give the intervals with genuine traversals used
in §7b. In particular the dimension and marking arguments hold on
$T_l$ even if $K$ is not locally connected.

Recall that a geometry $g$ is a principal assignment of four supports
as in §7c, specifying the lines separately at a zero level. Write
$Y_g$ for classes having an anchor on the assigned supports,
including positions not on any open piece of them. The anchor is
unique and continuous on $Y_g$. A standard shift from an anchor
changes one length on a zero pair with one member at the origin and
the other on the line of that length motion. The other length stays
fixed. We allow no shift as well. The condition of being a standard
shift **or the anchor** is closed at a fixed positive cutoff. A
nonconstant zero component in $Y_\delta$ for the scalars of §7c has
one geometry. Its anchors are on four nontrivial tracks, and all
class motions on this component are standard shifts.

Here and below consider connected sets in one $Y_g$ starting at a
class of a cyclic position satisfying (1) outside the sign
neighborhoods. Require all anchors on four fixed nontrivial tracks
and the initial and terminal representatives used in the comparison
to be anchors or standard shifts. They need not be zero sets.

**Only a fixed finite list of geometries needs to be considered to
keep these sets away from the two ends**, for all sufficiently large
$l$, independently of the cutoff.

Suppose otherwise, taking $l\to\infty$ and distinct geometries. Use
an end representative in the terminal class. We show first that the
diameters of the connected anchor sets tend to zero in $H^4$.

If not, and if the starting anchors have both lengths bounded below
on a subsequence, take a nontrivial compact connected limit confined
to positive placements. This is possible by boundary bumping in a
small ball about the start. On this limit at least three slots vary,
as in B V §4. Each varying slot fixes its support after a subsequence
by long-track finiteness. Two fixed adjacent contacts force any
moving one to lie on a circle and its fixed support. Two fixed
opposite contacts confine the other two to a line, and the two fixed
supports of a moving pair cannot both contain that line. A single
moving slot is impossible by midpoint. Three supports determine the
geometry up to finitely many choices.

Otherwise the starting anchor has a vanishing length in the limit by
a nontrivial shift. Only the mixed case is possible since a fan has
equal lengths at the anchor and the unshifted length is bounded
below. In a mixed assignment the two axial anchor positions are
determined by twice the projections of the center displacement from
the origin onto the axes. Thus a movement of positive limiting size
requires movement of some nonlinear position, which fixes the
nonlinear support. There are only finitely many mixed assignments
using this support. Here and throughout, positive limiting diameter
of connected sets in $H$ implies positive limiting plane diameter by
compactness and total disconnectedness of the fibers. This proves the
assertion about anchor diameters.

Pass to a positive limit of the starting cyclic representatives. The
common limit of the starting and terminal anchors has at least one
positive half-length, since at most one length at the start has been
shifted. The frame therefore has a unique limit. In the pair of the
end label, the two opposite cyclic positions have straight motions in
the limit to positions of the end representative, with the specified
slot at $V$. Indeed concatenate the straight intervals to and from
their common limiting anchor positions. The compact connected limits
lie on the same lines, including limits of trivial motions. A track
is injective so intervening straight subintervals suffice. If the end
length of this pair tends to zero we contradict the restricted length
test at $p$. Otherwise leave the other pair at its cyclic length,
obtaining a cyclic representative in $\mathcal V$ at the limit. This
contradicts exclusion of the fixed sign neighborhoods. This proves
the finite list assertion. Enlarge the finite list by cyclic shifts.

#### End sets on the finite list

For $g$ on this list let $S_g\subset Y_g$ consist of the following
classes, taking the closure at each fixed $l,\delta$.

* At the anchor, or after a standard shift, a specified slot equals
  one of the two ends. Require the assigned support of that slot at
  the anchor to carry a nontrivial track through the end if that slot
  has not moved. If the slot moves to the end, require its motion
  line to carry the corresponding interval.
* There is some cyclic representative satisfying (1) in a class of
  $Y_g$, itself an anchor or standard shift, with its four anchor
  slots joined to the four present anchor slots on respective
  nontrivial tracks of $T_l$ of the assignment. Require the two
  anchors to be in a connected set of anchors in this same product of
  tracks.

Keep the end and slot labels during closure. Use empty $S_g$ outside
the list. All required end occurrences on a nontrivial zero component
from §7c are included by construction. For all late $l$, a slot in
$S_g$ can occur at an end only along the fixed usable germ there. In
fact each end is terminal on $T_l$, so any nontrivial track through
it must follow an initial part of $J_l$. The only possible motion
lines for standard shifts are among the assigned lines. This
observation persists in the closure.

**No sequence in these sets with $l\to\infty$ has anchors, or
standard shifts thereof, tending to total collapse at $p$.** The
cutoffs are arbitrary. We prove the assertion also if the limiting
anchor in the assertion is reached by closure. Indeed when a standard
shift is taken from a limiting anchor, the shift itself need not be
approximable from the anchors before closure. The joining tracks to
the cyclic starts, however, persist as compact connected sets,
including singletons. For the fan case we retain the possibility of
approximation by nontrivial tracks at each fixed stage.

Fix the geometry and pass to limiting joining tracks in $H$. The
cyclic starts have positive limits.

1. Parallel geometry is impossible since the two opposite levels are
  different.
2. On two nonlinear supports the shorter pair at the cyclic start has
  tracks to positions over $p$ on a single hyperbola branch. If $p$
  lies between the starts their lengths add to the intervening
  length. Otherwise the two arcs overlap on a nontrivial projected
  interval to $p$, so their terminal lifts agree by injectivity on
  $U$ along the interiors. We then use the intervening subarc alone.
  Its length is strictly less than $\sqrt2$ times the end chord by FG
  §7, hence less than twice the side. This contradicts §9b in the
  first case and the joining arc property in the second.
3. For a fan a shrinking shifted representative implies a shrinking
  anchor, since the other half-length is unchanged. Thus the origin
  is $p$. At least three of the starting square positions stay a
  positive distance from $p$, since the starting square has its
  unshifted length bounded below. This gives three fan rays. Four are
  excluded, and the last track would have nontrivial intervals
  arbitrarily close to the origin on the fourth line. The three-ray
  argument of §7e, choosing a fourth contact in such an interval,
  is impossible.
4. In mixed geometry write the axial slots at the anchor as
  $(2a,0),(0,2b)$ with $|a|>|b|$ and the other two on
  $x^2-y^2=c\ne0$. Use this choice of axes on the connected part of
  interest. A shifted total collision requires $k\to0$ on the
  nonlinear pair and $b=0$ at the attachment, so $c=z^2>0$ and, after
  changing signs, $p=(z,0)$ in this frame.

   At an unshifted cyclic start $k<h$ by FG (6), so the same argument
   with the shorter pair applies to the nonlinear pair. At a shifted
   cyclic start the two axial slots are at $a_0\pm h'$ on the
   horizontal axis, where $a_0$ is the starting center abscissa and
   $h'$ the shifted half-length. Both slots have horizontal paths to
   projected position $p$. Indeed use the initial shifts, the
   horizontal $A$ track, the constant $P$ position at both attachment
   anchors and the terminal shifts, all on the same line. For $P$ the
   two origin positions are the same lift by the intervening vertical
   track. Taking intervening intervals gives total length
   $$
                 2\max(h', |a_0-z|)<2\sqrt{(h')^2+k_0^2}
   $$
   since $a_0\ge z$ and $k_0^2=a_0^2-z^2>0$. This again contradicts §9b.

This proves the assertion.

### 9f. Compatibility of the end and cutoff prescriptions

At a fixed large $l$ use a sequence of stages $j$ in $T_l$ with
$r_j=1/j$, increasing finite geometry lists containing the end list
and exhausting the countable geometries. Take $\delta=\delta_j<r_j$
sufficiently small at each stage. Use the sets $D_g$ and signs of B V
§3 for these lists, with **the point $p$** as the projected seam
position. These sets can be empty. They are internally consistent on
each geometry and disjoint from $\mathcal C$ for sufficiently small
cutoffs at the fixed stage. Indeed the arguments of FG §5 and B V §3
here use the ordinary strict length test on $T_l$. For paths meeting
in the plane they meet in the tree, and their union contains the
$J_l$ subarc between the two opposite cyclic positions, containing an
intervening vertex. This proves that test at fixed $l$ for **all**
meeting positions. We are not passing to the completion in this
argument.

Give each $S_g$ its default sign, positive if the end slot is $A$ or
$P$ and negative otherwise. For all sufficiently late $l$ this is
well-defined and continuous at any cutoff. Otherwise different pairs
can reach different ends of $J_l$ in the same class with the
specified motions, which can be performed simultaneously. At most one
pair permits a nontrivial standard shift from a given anchor. The two
adjacent contacts approach $p$, giving total collapse there at an
anchor or standard shift, excluded by §9e. The sets with specified
labels are compact.

These default signs agree with the signs on $D_g$ at every overlap,
for all sufficiently large $l$ and then sufficiently late stages and
small enough cutoffs. Here are details, taking a hypothetical
sequence of failures with $l,j\to\infty$, passing to one of the fixed
end geometries.

* For two nonlinear supports and $h=\delta$, the sign is positive
  exactly if $p$ belongs to the support of $A,P$ only. An end slot on
  that pair when $p$ is also on the other support would make $p$ the
  midpoint of two distinct positions on the other conic, impossible.
  Indeed coincident positions would give a total collision there. An
  end slot of either pair puts $p$ on its fixed support. The other
  length rule is symmetric.
* For mixed geometry use the frame of §9e with $a>|b|$ and $c=z^2>0$.
  At $k=\delta$ the sign is positive exactly when $p$ is on an axis
  and differs from $(z,0)$. The positive branch of the nonlinear pair
  meets the axes only there. An end on the axial pair with $p=(z,0)$
  cannot occur at the anchor since $a\ge z$. At a standard shift from
  $b=0$ we have $a\to z$, so this occurrence would again give total
  collapse at $p$.
* At an attachment with $k\ge r_j$ and the axial length reaching
  $h=\delta$ the sign is positive exactly when $p$ is on the
  horizontal axis. An axial end is necessarily on that axis. A
  nonlinear end tending to the axis would give $k\to0$ and $a\to z$,
  and using the shift to $h=\delta$ gives total collapse at $p$.

We must account for possible nondefault values specified by $U_\pm$.
Recall that these are prescribed on cyclic classes only. We claim
that **each component of $S_g\cup D_g$ meets at most one of
$U_+,U_-$** for all sufficiently large $l$ and then sufficiently late
stages with suitably small cutoff.

#### A nondefault cyclic occurrence

Take occurrences in $S_g$ with prescribed sign different from the
default for arbitrarily large $l$. Pass to a fixed geometry, end, and
slot $A$ there. Choose cyclic representatives giving those signs.
Their sides stay bounded below on this sequence. Otherwise all
representatives of those classes shrink uniformly by §9d, and since
one slot can reach the end this gives a total collision of the
anchors at $p$, contrary to §9e. Thus a limiting cyclic representative
is in $\mathcal V$ with that seam label, and has nondefault sign by
the closed sign neighborhoods. The used germ is usable. Consequently
there is just one usable germ $R$ and the limiting class is in the
exceptional set $N$.

The direction of $AP$ therefore excludes any motion of $A$ at that
end for all sufficiently late occurrences. The only available
straight line there would be that of $R$. Thus the anchor and cyclic
representative have exactly the chosen end $E$ as $A$ and have the
same $P$ position. Moreover $B$ in the cyclic representative is on
$R$, and $P,C$ on $L$, as close to $V$ as desired by the choice of
$N$ in §9d. If $R$ is nonlinear then $P$ must be on the very same
conic since the end support is fixed. This is already impossible at
the limit as in B V §2. The part of the conic ahead of $V$ is on the
other circuit germ from $P$, and the part behind has negative scalar
product with $B-V$ in coordinates based at $V$, whereas
$(P-V)\cdot(B-V)=|P-V|^2/2>0$.

Thus uniformly for all sufficiently late nondefault occurrences with
a usable end, $R$ is straight and in coordinates based at $E$, with
outgoing $R$ horizontal to the right, the cyclic positions have the
form
$$
             A=0,\quad B=(r,0),\quad C=(x,y),\quad
             P=(x+r,y),\qquad y>0,\quad x+r>0 .               \tag{2}
$$
Choose $N$ small enough that the whole interval $0<u\le2r$ on this
axis lies strictly along $J_l$ (with room beyond $2r$). The other end
of $J_l$ cannot occur anywhere on the end list since $L$ is not
usable. In particular on the whole component of $S_g$ through (2) the
label of the end is fixed, since at a fixed plane position the label
is unique.

#### Propagating the exceptional sign

There is a simplification over B V §§2–3 here. By Theorem 5
and local connectedness, on a sufficiently short open straight
germ $R$ every interior position has a neighborhood where $Z$
consists just of that line. Choose $N$ small enough to have $B$
strictly inside this interval. In particular $B$ cannot move on
the oblique line $BC$ to a different anchor, so (2) is the
anchor. Its assigned $B$ support must be the horizontal line,
since $B$ is a limit of positions on nontrivial tracks of
that support and $Z$ locally contains nothing else. The $A$
support is also horizontal. Only a parallel assignment allows
this. There is no $D_g$ prescription for it.

The component of $S_g$ through (2) has each anchor moving
on one fixed track. With $A=E$ it has anchors
$$
  A=0,\quad C=(t,y),\quad B=(\sqrt{t^2+y^2},0),\quad
                          P=(t+\sqrt{t^2+y^2},y).
$$
At any further cyclic incidence the anchor itself is cyclic. The pair
$A,P$ cannot move there, and a straight motion from an off-arc $B$ or
$C$ returning to $J_l$ would have to start horizontally along its
track, whereas $BC$ is oblique. If a representative moves along $J_l$
use interpolation. Between the two cyclic anchors this formula stays
on $J_l$ by monotonicity for $P,C$ and the horizontal segment from
$E$ to the farther $B$. It remains cyclic by distinctness. Hence the
signs agree, since **all** positive cyclic positions with $A=E$ are
in the fixed signed neighborhoods of §9d. In using this path one need
not preserve the cutoff.

We have checked consistency of every component involving an
exceptional sign. All other occurrences agree with the default sign,
and $D_g$ misses $\mathcal C$. A component of $S_g$ missing the
compact $D_g$ remains a component after adjoining it, by clopen
separation from $S_g\cap D_g$ within $S_g$. This proves the claim.

### 9g. Scalar and transfer

Fix such a large $l$ and abbreviate $T=T_l$ in this section. At the
chosen cutoff take the finite list including all end and cutoff
geometries. For each use clopen separation on $K_g=S_g\cup D_g$ to
choose signs compatible with $U_\pm$, equivariantly. This is possible
by §9f, as in B V §4. The two-step stabilizer, when present, is
handled by union with the shifted positive part.

The signs are needed in order to block zero components arriving from
$\mathcal C$. Possible conflicts between geometries can be removed
exactly as in “Overlaps away from cyclic classes” of B V §4. Indeed
$T$ has injective projection so the countability of intersections of
different $Y_g$ holds there by the same support calculation.
Conflicts miss both $U_\pm$ and $\mathcal C$, since
$S_g\cap\mathcal C$ is already prescribed and $D_g$ misses
$\mathcal C$. Cover them by small disjoint open sets with boundaries
missing the union of the pairwise intersections, permuted freely by
the shifts, avoiding $\mathcal C$ and $U_\pm$ in closure. Require
each closure to meet at most one sign for any given geometry. Impose
the signs outside these open sets and on their boundaries within each
$Y_g$ as in B. Thus a connected zero set in $Y_g$ from $\mathcal C$
cannot reach $K_g$ even inside one of the omitted open sets.

Choose the scalar of §7c with all these compact prescriptions. No
lifted zero component from a cyclic position meets $\Sigma$. For a
single class this follows from §9d. Otherwise §9e puts the end geometry
on the finite list and gives membership in $S_g$, impossible. For
some sufficiently late stage no such component reaches the cutoff
either. Apply §7e and FG §7 at fixed $T$, with the usual strict
length test for all coincidences, long-track finiteness, (1), the
three-ray calculation and the exclusions of $D_g$.

Isolate the union of the relevant components by clopen separation as
in FG §8, obtaining a compact invariant part containing every cyclic
zero, missing both the cutoff and any occurrence of either end.
Extend the scalar to $T^4$ and choose an invariant isolating
neighborhood there, with the usual strict length and orientation
margins. It misses the two ends in every slot even in closure.

For the degree start on the full simple circuit $Q$. Use the scalar
just chosen at cyclic placements supported on $J_l$ above the cutoff.
Give all other positive cyclic placements the signs in §9d. Indeed the
placements outside the interior of $J_l$ in any slot are covered by
those neighborhoods, and at the cutoff and below every cyclic
placement is sufficiently small by compactness and simplicity on $Q$.
The prescriptions agree on the common boundaries, being imposed as
values $1,-1$. Thus the resulting continuous alternating scalar on
positive cyclic placements has the required signs at tiny placements.
As in FG §8 extend it on the open cyclic parameter space and use
interpolation at the geometric placements. Its degree is odd and all
of it lies in the isolating neighborhood over the interior of $J_l$.

On this restriction we may use just four parameters of an interval in
their given order, since cutting the circle outside $J_l$ fixes the
first parameter of the cyclic orbit uniquely. Homotope the arc
parametrization in $T$ relative to its ends to the paths of §9c, using
the unique tree arcs. No root on the isolating boundary is possible,
interval ends are excluded by the neighborhood, and parameter
collisions are excluded by positive area. Interpolate to the actual
approximating paths, retaining the tree restriction and scalar on the
tree positions. All margins persist by compactness at this fixed
stage. The odd degree now gives genuine rhombi of area bounded below,
a contradiction. Thus $\pi$ is injective and $Z$ is homeomorphic
to the dendrite of §9b.

### 9h. Open paths and nested passages

#### A trace without small circuits

We prove the first assertion of this section in the following form.
A locally connected trace $R$ with a positive lower bound on the
diameters of its simple circuits is a dendrite.

First, there are only finitely many simple circuits. Choose
$\epsilon$ smaller than a tenth of the diameter lower bound. Every
subcontinuum of $R$ of diameter at least $\epsilon$ contains a
nontrivial open arc free in $R$, by Theorems 5 and 6 and local
connectedness of $R$, just as for $Z$ above. In each such
arc mark two distinct interior points with room before, between and
after them. Every sufficiently close member of that compact family of
subcontinua contains at least one of the marks. Otherwise it would
meet the open arc between the marks and its relative exterior without
meeting either boundary point.

A finite subcover supplies finitely many marks. Every open component
after their removal has diameter at most $\epsilon$ because its
points can be joined by compact paths there by local connectedness.
There are finitely many components since each has a mark in its
closure and a mark has just two local sides. Each closure is a
dendrite, since it is a subcontinuum of diameter below the bound. A
circuit visits finitely many marks once each, and between them must
take the unique arcs in these closures, so there are only finitely
many possibilities. A circuit through only one mark would already lie
in one closure.

Apply §7 to $R$ using open approximating paths. For clarity the
following is the change in the initial reduction. Were a circuit
present, project the approximating passages to walks in $R$, up to
vanishing uniform error, then use the finite core with trees of §7a
also when there is just one circuit. In the tree cover use a shortest
parameter interval returning to the same projected core position at
distinct lifts if one exists, retaining its lifted subtree. The
minimum duration is achieved since core girth is positive. Such a
return can be taken between visits to the core since a walk to a tree
point in a different copy must pass its projected root in each copy.
Otherwise keep the whole lifted path. In the return case trim
endpoint tree excursions as in B I §2. The lifted core projects
injectively except for the selected return, by minimality. Without a
return it projects injectively throughout.

As there the retained subtrees lie in a fixed compact part after deck
transformations. A limiting tree has only finitely many multiple
projected values. In the return case two distinct points of the
limiting tree have the same projection by positive girth. In the
other case the tree projects onto all of $R$, so cannot be injective
since $R$ contains a circuit. This gives the same minimizing pair,
simple circuit and single closing seam as in §7a. The rest of §7
applies unchanged. Indeed the paths realize the full trace, so
traversals on free intervals used for the dimension and three-ray
tests exist on the full approximating curves by the same argument
as for $T_l$ in §9e above. Winding
of the approximants is not used after the initial choice of a return.
The contradiction proves the assertion about $R$.

#### Nested passages

Now take the hypotheses of Theorem 7. By Theorem 6, $K$ is
hereditarily locally connected. Choose $p$ as in that theorem,
using any point of $K$ if there is no exceptional position.
Every trace missing $p$ has a positive lower bound on the diameters
of its simple circuits by compactness, hence is a dendrite.

Choose $X$ in the protected open disk off $K$. Take decreasing radii
$r_1>r_2>\cdots\to0$ with $r_1$ less than a quarter of the distance
from $p$ to $X$. Use the polygon approximants, varying the fixed
radii slightly to avoid polygon vertices and tangencies at every
index.

For a finite list up to $r_N$ take a sufficiently late polygon
passing inside the smallest ball. One of its outside passages for
that ball has nonzero winding about $X$ on closure by the chord of
its endpoints, since the inside passages with the chords contribute
nothing. Within this passage choose such a passage outside the next
larger ball, again by additivity. Continue up to $r_1$. Taking
$N\to\infty$ and a diagonal subsequence gives nested limiting traces
$D_1\subset D_2\subset\cdots$ avoiding the open balls of the
respective radii. Each is a dendrite by the preceding argument.

Their limiting endpoints $x_n,y_n$ lie on the corresponding circles.
The unique arc between them in $D_n$ has nonzero winding on chord
closure. Indeed approximate the passages at fixed $n$ uniformly by
paths in $D_n$ with those endpoints, using local connectedness. The
approximation and chord change preserve winding since $X$ is off both
the trace and the ball. The paths in the tree are homotopic relative
to the endpoints to its joining arc.

By the second assertion of this section, $Z=\overline{\bigcup D_n}$
is a dendrite. Its unique arcs between $x_n$ and $y_n$ are precisely
those in $D_n$. Since both endpoints tend to $p$, these arcs have
diameters tending to zero, impossible by their winding. This proves
Theorem 7.

<a id="two-arms"></a>

## 10. Two simple arms on one passage

Work in a collapse $M(\Gamma_i)\to 0$ of Jordan curves. A passage
is a contiguous subpath, with either orientation. We allow monotone
changes of parameter. This result does not require a protected disk.
Use FG as in §7. We can take strict changes of parameter since
monotone surjections on compact intervals can be approximated
uniformly by homeomorphisms.

**Theorem 8.** Suppose passages converge uniformly to a path consisting
of a simple arc $\alpha$ ending at $p$, followed by a second simple
arc $\beta$ in reverse, also ending at $p$ in its own parameter.
If the two arcs have no common nontrivial subarc then their
intersection is precisely $\{p\}$.

There is no length restriction, no requirement that the intersections
occur in the same order and no restriction on straight intervals.
Even a Cantor set of common positions is allowed in the hypotheses.
Uniform convergence of the parametrized passages is important.

Both arc parameters increase toward $p$. Call a common point other
than $p$ a contact. At a contact $s$ the terminal subarcs from $s$
to $p$ form a closed path $f_s$ using the first in its forward and
the second in its reverse order. Write $s\prec m$ when $m$ is later
than $s$ on both arcs. In that case let $H_{s,m}$ be the closed path
using just the two parts between $s,m$, in the directions of $f_s$.
Incomparability means that the order is opposite. Two contacts are incomparable exactly when their four visits
alternate in time.

The set of contacts together with $p$ is compact and totally
disconnected in either parameter. The two induced topologies are
the same. Call $s$ exposed if there is a gap free of contacts
immediately after it on $\alpha$ or on $\beta$. In this case $f_s$
is simple near its closing time, because double points there would
approach $s$ from later positions on both arcs. Exposed contacts
are dense among all contacts by taking left ends of gaps on
$\alpha$.

### 10a. A closing point and the degree

For each exposed $s$ there are Jordan circuits converging uniformly
to $f_s$, made of a genuine passage and one vanishing join. Indeed
take a pair realizing the smallest distance between small disjoint
closed one-sided parameter windows, taking both windows within the
subpath from $s$ to $s$. The limiting windows have just this one
common value, attained uniquely in each.
The joining segment therefore shrinks to $s$. Its open part misses
both windows by minimality and misses the intervening compact
passage by uniform convergence. Shorten a passage slightly at an
original end if necessary to avoid repeated endpoints in the actual
curve. This construction allows windows cut off at original ends.
When the curve itself is the passage with identical endpoints
one can also use the curve with no join. Parametrize the join on
a vanishing time interval at the closing point.

For orientation take the one given in $f_s$ throughout. In applying
the cyclic degree of FG III §4 one can reflect the plane to make
the approximants positive, passing to a subsequence. Use the compact
data of §2 consisting of a starting time and four nonnegative gaps
of sum one, giving four successive parameters $a,b,q,c$ with slots
$A,B,P,C$. A full gap has size one. Prescribe a positive sign at
full gaps of odd index, negative at the others, starting with $AB$,
allowing one global reversal. A shift of the slots negates signs.

On $f_s$ consider the compact set of the following data.

* Degeneracies, meaning $A+P=B+C$ with $A=P$ or $B=C$.
* Positive cyclic rhombi with a slot at the closing time, called the
  seam. Positive here refers to the orientation required for the
  degree.

Continuous alternating signs on this set with the stated full-gap
values are impossible. Indeed extend the signs as constant values on
small disjoint closed neighborhoods of their two compact sets and
extend to a real scalar by Tietze and alternating averaging. All
positive cyclic rhombi of the actual circuits must be in those
neighborhoods for sufficiently large indices. Otherwise take a limit.
Any positive limit uses the seam since the original curves have
collapsing areas. All other limits are degeneracies. This contradicts
the odd cyclic degree, since the scalar is nonzero on the actual
placements and has the prescribed signs near total collision with
one full gap on each of the Jordan circuits.

At the seam use positive by default when $A$ is there, with the
shift conventions, making only the local changes of FG III §4.
For detail, the path is simple near the seam and the seam value
occurs only there. Use two short disjoint initial arms from $s$
and cut them at first distance $r$, and also at first distance
$3r$. With $A=s$ take $B,C$ on the short parts and $P$ on the
longer ones. Exit from the box at a positive configuration
requires $B,C$ to be at the two first distances $r$, since
$|B-s|=|C-s|$ and $|P-s|\le 2r$. The order fixes which is which,
and there is at most one $P=B+C-s$ in the longer parts. For each
assignment of germs the nearby full-gap type is fixed by the order.
Choose the global reversal to make the only possible exit have
default sign. Use the required full-gap signs within the box, and
default elsewhere. This is continuous on the positive seam and
compatible with all full-gap limits there. A nonfull degeneracy in
the closure of this seam has $B=C=m$ at two distinct times with
$P=2m-s$. It gets the default. Indeed in the small box there is
no such degeneracy by simplicity.

If the contact set is nonempty but does not accumulate at $p$, take
the last contact along $\alpha$. Its path is simple so has only
full-gap degeneracies, already a contradiction. Assume henceforth
that contacts approach $p$. Each $f_s$ fails to be locally injective
at its time at $p$, and is locally injective at every other time for
exposed $s$.

### 10b. What failure of signs implies

We show that for **every exposed** contact $s$ there are contacts
$s\prec m\prec h$ such that
$$
         h=2m-s,\qquad
    2m-\alpha[s,h]=\beta[s,h]\quad\text{in reverse order}.    \tag{1}
$$
Here intervals denote subarcs in their own parameters and order
equality allows monotone reparametrization. The reflection takes
$H_{s,m}$ to $H_{m,h}$ preserving their orientations as closed
paths. In particular this is much more than a three-point
arithmetic progression.

Use times in $[0,1]$ on $f_s$, with $0=1$ at the seam. Fix an
exposed $s$. At a double point $m$ write $b<c$ for the two times,
the first on $\alpha$ and the second on $\beta$. For these times
consider the compact relation
$$
 \mathcal E_m =
 \{(a,q): c\le a\le b+1,\ b\le q\le c,\
                   f_s(a)+f_s(q)=2m\}.                      \tag{2}
$$
Use periodic notation. Embed this relation in the data by the gaps
$b+1-a,\ q-b,\ c-q,\ a-c$. It and its shifts cover all nonfull
degeneracies at $m$. Indeed a coincident pair with distinct
parameters can be put in the $B,C$ slots in the stated order. If
both opposite pairs use coincident times the ordering forces a
full gap.

A nonconstant connected compact subrelation of (2) is a monotone
homeomorphism between the two projected intervals. Indeed both
intervals are nontrivial by finite time fibers. In each projection
a dense set of positions have a unique partner. Indeed ambiguity
requires that the reflected position belong to the totally
disconnected set of double values. Its inverse image contains no
interval, and we may include $p$ to keep the set closed. Cut at any
interior parameter with a unique partner. The two closed sides are
connected since a separation on one would detach a closed piece
away from the singleton. Their projections on the other interval
are nontrivial intervals meeting only at the partner, by density of
the reverse singletons. Nesting makes their order consistent on the
dense set of cuts. A fiber over any exceptional parameter must be
an interval too, since the intervening values between the two
limiting cuts can occur only there. A nontrivial such interval is
excluded by absence of pauses. This proves the assertion in both
directions.

Thus no component of (2) can contain two different total collisions.
If it did, both projections would span their whole intervals since
the only occurrences of $m$ are at their ends. But the outer path
$[c,b+1]$ is locally injective everywhere, including at the seam,
and the inner path $[b,c]$ fails this at the visit to $p$. They
cannot agree by point reflection as paths.

The seam requires a positive sign at $a=1$ in (2). The only
intersections with the shifted relations are at total collisions,
and the only two total collisions in (2) interchanged by an odd
shift are
$$
                     (b+1,c),\qquad (c,b).                  \tag{3}
$$
Indeed both opposite pairs must have distinct times for such an
intersection. The two-step shift orders $b,c$ oppositely and has
no intersection with (2).

Suppose that no $m$ has **both** components at (3) reaching $a=1$.
We can choose all signs continuously. Take the compact totally
disconnected set of contacts later on both arcs than $s$, including
$p$ as a last point. Compactness follows from exposure of $s$.
Take the family of (2) over this set, using $b=c$ at $p$ equal to
its unique time. At $p$ the relation consists just of (3), giving
the full fourth and first gaps respectively. This is a compact
family with $b,c$ continuous, and every component is over a single
contact or $p$.

For either point of (3) the condition that its component meet
$a=1$ is closed on this base, by compact connected limits. These
two closed sets are disjoint and miss $p$. Use a clopen separation
on the base to assign opposite signs at (3), positive for a
component reaching $a=1$ and agreeing at $p$ with the prescribed
full-gap signs. On the whole family of (2) these signs together with
positive at $a=1$ are now compatible on components. Extend them to
continuous signs by compact clopen separation. The shifted versions
agree wherever needed by (3) and the rule at full gaps. Adjoin the
rest of the full gaps with their required signs. This gives continuous
signs on the compact degeneracy set, and by §10a the signs agree
with the seam signs at all their limits. This is impossible.

We therefore have a double point $m$ at which both components in
(3) reach $a=1$. In the first component restrict to the part from
$b+1$ to $1$ in the first coordinate. By the homeomorphism this
reflects the first part of $\alpha$ from $s$ to $m$ onto a final
part of $[b,c]$ ending at $c$. The second component similarly
reflects the part from $m$ to $s$ on $\beta$ onto an initial
part of $[b,c]$ starting at $b$. The two reflected parts cannot
overlap on an interval because the originals have no common
subarc. They cannot meet at just one time either,
since that would reflect the entire outer path to the inner path,
again impossible by local injectivity.

Their two other ends are therefore distinct visits to the same
point $h=2m-s$, one on each arc. We obtain (1) by combining the two
parts.

### 10c. A color for contacts near $p$

For all contacts later on both arcs than a sufficiently late fixed
contact there is a locally constant color $\tau(s)\in\{+1,-1\}$
with the following properties.

1. $f_s$ and every $H_{s,m}$ with $s\prec m$ have winding
   numbers in $\{0,\tau(s)\}$ off their images and have nonzero
   winding somewhere.
2. Incomparable contacts have opposite colors.

Start with one earlier exposed closing as in §10a and work on
those Jordan circuits. For a finite list of later contacts we
can cut at all of them simultaneously, including unexposed
ones. Take small disjoint two-sided time windows about their
visits with no endpoint a common position, possible by absence
of shared arcs. Between the two windows of a contact join a
closest pair on the actual circuits. For fixed windows and large
indices these points stay off the ends and their distance tends
to zero. The open segment misses the two windows by minimality.
It misses the rest for large indices as well. Indeed the compact
set of possible common positions of the two limiting windows
misses the rest of the limiting path, since each has exactly two
visits. Shrink the windows to the specified times sufficiently
slowly. The chords are disjoint since the contacts are distinct.
Take the late tail small enough that all loops cut off toward $p$,
including any segments between two ordered cuts, lie inside a disk
missing a fixed position on the earlier part, with slack.

An interior chord cuts off a Jordan circuit of the orientation of
the original circuit. An exterior chord cuts off one of the opposite
orientation toward $p$. Indeed the two circuits obtained by closing
on a chord add to the original as oriented chains. Near the interior
of an exterior chord their winding numbers must cancel, so the
orientations are opposite. The large circuit has the original
orientation by testing near the fixed remote position.

The orientations persist at the limit by tracking winding off the
limiting paths. Indeed $f_s$ has winding nonzero somewhere. Any
position in a small open subarc with no other visits is approached
from two sides with different winding, by the local arc form of the
Jordan–Schoenflies theorem and a short transverse crossing. Such
points are dense on the two arcs, since the common positions form
a totally disconnected set. The same reasoning applies to
$H_{s,m}$. The sign on $f_s$ is thus determined independently of
the choices. It is locally constant in $s$ since the paths vary
continuously with the two cutting times and one may keep a witness
point of nonzero winding. Incomparable contacts must have chords on
different sides by alternating ends and Jordan separation in each side.

For $s\prec m$, closing at both chords gives a Jordan circuit tending
to $H_{s,m}$. Its sign agrees with that for $f_s$. Indeed near $s$
the removed loop $f_m$ has zero winding. At the actual cuts the
earlier part stays outside that small loop since it is connected
to the fixed remote position without crossing the loop. In the
limit the position $s$ has positive distance from the image of
$f_m$. Now use $f_s=H_{s,m}+f_m$ in winding and test near $s$ on a
single-visit arc. This proves both claims.

In particular, contacts close to a given contact have its color.
They are ordered in the same way on both arcs. By (1) and the first
claim, for any exposed $s$ on this tail we have
$$
                            \tau(m)=\tau(s).                 \tag{4}
$$
Indeed $H_{s,m}$ and $H_{m,h}$ are point reflections of each other
with their given orientations.

### 10d. Two reflected boundary arcs

Here is the geometric observation preventing an infinite sequence
of interleavings.

**Lemma.** Let a simple circuit have complementary closed arcs
$U,V$ and closed inside $L$. Suppose
$$
                 2x-U\subset L,\qquad 2y-V\subset\operatorname{int} L
$$
for some points $x,y$. Then $2x-U$ shares a nontrivial subarc
with $U$.

Choose a height coordinate in which $x$ and $y$ both have height
zero. This is possible by taking a normal to $x-y$, or any direction
if the centers coincide. The extreme heights of $L$ are opposite
since every boundary position reflects to a position of $L$.
Neither extreme occurs on $V$, by the strict inclusion. Thus for an
open interval of heights near the top and the corresponding interval
near the bottom, every boundary position is on $U$.

Write $L'=2x-L$. In a strip about the top height, including a
neighborhood above it, the boundary of each closed region lies
in the other region by the reflection hypotheses. Both have
the same top height. Near a top point of $L$ their boundaries
agree. To see this, the point lies in $L'$ and must be on its
boundary by the height bound. In the strip the components of
the two open exteriors containing the portion above the top
are identical, since a path in either from above cannot cross
the boundary of the other. At a top point of a Jordan region
all exterior points sufficiently near it belong to this component.
Indeed straighten a small neighborhood by Jordan–Schoenflies and
use the local exterior half disk, which also contains points
above the top. The two open exteriors therefore agree locally,
proving the lemma.

### 10e. The order of the contacts

Work on the tail in §10c. Suppose an exposed contact $s$ is before
some $t$ on $\alpha$ but after it on $\beta$. Among all such $t$
choose the last along $\beta$. It exists by compactness. Indeed on
restricting to choices at least as late as one given choice on
$\beta$, a limit stays on the tail and cannot be $s$ by the opposite
colors and their local constancy. This $t$ is exposed by the gap
after it on $\beta$, since every sufficiently near contact is still
a choice in the same strict order. Write $m_s,h_s$ for a choice as
in (1) and similarly at $t$. We claim that $h_s$ must still precede
$t$ on $\alpha$.

Put
$$
                   U=\alpha[s,t],\qquad V=\beta[t,s].
$$
These arcs have disjoint interiors. Another contact inside both
would be incomparable with both $s$ and $t$, impossible for two
colors. Their union thus bounds a closed Jordan region $L$.

The rest of $\alpha$ after $t$ and of $\beta$ after $s$ lies in $L$.
Indeed on the complement of the paths the winding of the boundary
$U+V$ equals the difference of the windings of $f_s,f_t$. Since the
two signs are opposite, the difference is nonzero wherever either
winding is nonzero. Single-visit points on those remaining parts
can be approached by such points off both paths, by the local arc
argument. They are dense there.

We have $m_t$ strictly after $s$ on $\beta$. Otherwise this contact
would be another choice of $t$ later on $\beta$, since it is later
than $t$ on $\alpha$. It cannot equal $s$. Therefore $2m_t-V$ lies
strictly after $t$ on $\alpha$ by (1). It misses $U$ by simplicity
of $\alpha$, and misses $V$ by the same last-choice condition.
Consequently
$$
                           2m_t-V\subset\operatorname{int} L .
$$

If $h_s$ were later than $t$ on $\alpha$, the reflection $2m_s-U$
would lie strictly after $s$ on $\beta$, again by (1), so inside $L$
including its boundary. It cannot share any subarc with $U$.
This contradicts §10d. The equality $h_s=t$ is also
impossible by the order on $\beta$, proving the claim.

In particular $h_s$ is incomparable with $t$, so it has the same
color as $s$. Also every contact of this color between $s,h_s$ is
incomparable with $t$ in the same way, since contacts of one color
are totally ordered by $\prec$.

### 10f. A repeated piece is impossible

If there is any incomparable pair, choose $s$ exposed with an
opposite-order partner as in §10e, possible by density and the strict
inequalities. Use the contacts of its color on the tail. If there is
no incomparable pair, choose any exposed $s$ on the tail and use all
contacts there. In both cases the contacts in use are totally ordered.
For $m=m_s,h=h_s$, we have $s\prec m\prec h$ among the contacts in
use, by (4) and §10e in the color case.

The reflection in $m$ carries the two arcs between $s,m$ to those
between $m,h$, exchanging arms and reversing their orders. The
contacts in use in these closed intervals correspond bijectively,
in reverse order. This is immediate when using all contacts. In the
color case any retained contact between the endpoints lies on both
corresponding subarcs, since all contacts of the color are ordered.
For an interior such contact $u$ the reflected contact $u'$ has
the same color, since $H_{s,u}$ reflects to $H_{u',h}$ with
orientation preserved. In reverse use $H_{m,u'}$ and $H_{u,m}$ to
verify the same assertion.

There is a next contact $v$ in use after $s$, by exposure,
compactness between $s,m$ and local constancy of color. Thus the
union of the two arcs between $s,v$ has a congruent copy between
a strictly later consecutive pair $v',h$. Here $v'$ is exposed
even in the color case, since the other color cannot accumulate
at $v'$. And in that case $v'$ still has an opposite-order partner
by §10e.

We can therefore repeat at $v'$, obtaining infinitely many copies
on successive pairs of subintervals with disjoint interiors on
each arc. Their diameters are constant and positive, contrary to
uniform continuity. This proves the theorem.

### 10g. A necessary perfect set of times

**Corollary.** In a compact collapse a uniform limit of the full
Jordan parametrizations, without pauses, must either have disjoint
parameter intervals whose images share a nontrivial arc or have a
nonempty perfect nowhere dense set of times of failure of local
injectivity.

Assume no shared arc. On any nontrivial open parameter interval
the image of a closed subinterval is a nontrivial locally connected
continuum. It contains an arc free relative to that image, by
Theorem 6 or by straightness. A small open time interval stays in
its interior, and the walk must be injective there since a turn
on an arc repeats a subarc. Thus the closed set of failures is
nowhere dense.

There can be no simple loop traversed on a parameter interval, by
Theorem 8 applied to its two halves. On any compact time interval
where the walk is locally injective it is injective, since otherwise
a shortest nontrivial return exists by local injectivity and gives
such a loop. The same argument around the whole circle if there are
no failures either gives such a loop or the whole walk is a simple
circuit, equally impossible. And if a failure is isolated, both
sides are injective on a short interval right up to the failure
time, using the same exclusion if one side returns to the common
point. They are two simple arms as in Theorem 8. Its conclusion
gives local injectivity after all.

<a id="uniform"></a>

## 11. Uniform limits must retrace an arc

**Theorem 9.** Suppose the original Jordan parametrizations converge
uniformly to a nonconstant path $f$ without pauses, in a compact
collapse. There are two disjoint compact parameter intervals on the
circle whose images contain a common nontrivial simple arc. The
common arc can be taken to be a free Lipschitz graph, traversed
between its endpoints on both intervals, allowing backtracking.

There is no hypothesis on the number of self-contacts, the total
variation, or the existence of an enclosed disk. The curves here are
genuine throughout. In particular, uniform convergence of circuits
made using shrinking joins would not give the hypothesis.

The restriction on pauses is harmless. Collapse each constant time
interval to a point. The quotient is again a circle, for example by
using its induced circular order, compactness, connectedness and
separability. The resulting monotone projection is uniformly
approximable by homeomorphisms. Precompose the approximants with
their inverses to obtain uniform convergence to the path on this
quotient. Disjoint compact intervals there have disjoint compact
interval preimages.

For a path on an interval or circle say it has **no repeated arc** if
no such pair has a common nontrivial arc in its images. Under this
condition on a path without pauses, on any subinterval confined to a
line or a graph arc the coordinate is strictly monotone. A turn would
repeat an interval. We will also use two consequences.

* In the image $H\subset K$ of one or finitely many such paths, every
  nontrivial subcontinuum contains a graph arc free relative to $H$.
  For a nonstraight continuum use Theorem 6. On a straight interval
  use Theorem 5 and local connectedness of $H$. Indeed at a flat
  point of $K$ a connected neighborhood in $H$ inside the flat
  rectangle stays on the line, by EP I §5. All but at most 77
  interior positions of the interval are therefore locally pure line
  in $H$. Parts of a free graph arc away from the finitely many end
  values have genuine traversals if the paths are uniform limits of
  genuine passages. Take an interior visit, where local confinement
  to the arc gives a monotone traversal.
* For one such path its set of interior times mapping to interiors of
  these free arcs in its own image and avoiding end values is open
  and dense. Indeed apply the first assertion to images of smaller
  compact time intervals. Every such visit is unique on that path,
  since a second visit would give two traversals of a common
  interval. Also the intersection of the images of any two disjoint
  compact time intervals is totally disconnected by the first
  assertion.

For the last sentence of the theorem, once a common arc exists use
Theorems 4 and 5 and local connectedness of $K=f(S^1)$ to get a free
subarc, shortening away from the four end values. On each of the two
time intervals a traversal of a smaller common subarc is available.
To see this, first cover the free interior by the images of closed
time intervals entirely in that interior, using a countable basis for
time. On each side of the comparison the union of the interiors of
the resulting image intervals is dense open. Choose a smaller common
interval there and trim by first and last hits.

The main assertion for the proof will be local. A path $z$ from $0$
to $0$ with no intermediate visit to $0$, no pauses and no repeated
arc cannot occur together with $-z$ as two uniform limits of genuine
passages on the same collapsing curves. Allow either orientation for
either passage. We first prove this assertion and then deduce the
theorem.

### 11a. Two departures from a straight traversal

On $z$, the interior of any straight traversal has no second visit,
including at points that may be exceptional for Theorem 5. To prove
this use local coordinates with a vertical traversal through the
suspected double point, temporarily denoted by $(0,0)$. This is not
the common end of $z$, so every visit is interior. By Theorem 5 all
sufficiently close nonzero heights on this line are pure line in the
path image, hence occur only on the traversal.

Take a small time window at another visit, disjoint from the
traversal. Off the double point the window is on just one side of the
line after shortening. Indeed if it meets both sides, in a small disk
spanned vertically by the traversal, the two portions cross stably.
The horizontal difference has opposite signs at the ends of the
crossing portion and the vertical difference has opposite signs at
the ends of the traversal. This contradicts simplicity of the genuine
approximants. Reflect to make this the right side. We obtain two
short arms issuing from $(0,0)$ with $x>0$ thereafter, on disjoint
time intervals except possibly the initial time. Choose one on each
side in time, using a component off the point if there are
accumulating returns. Start at its endpoint nearer in time to the
given visit. Their common image is totally disconnected, by the no
repeated arc condition, which still applies after omitting a shared
end. In detail, for a proposed common subarc away from the end one
can trim off both initial pieces by continuity.

Write $(u,v),(u,V)$ for any two positions of these arms at a common
positive abscissa. Take the arms short compared with the two
available vertical lengths. Except at countably many $u$,
$$
                              |V-v|\le u .                   \tag{11}
$$
Exclude end levels and levels of local extrema of the abscissa on
either arm, countably many by taking extrema on rational intervals.
If $|V-v|>u$, the given two adjacent vertices can be completed by
$$
           (0,V+d),\quad (0,v+d),\qquad
                   d=\sqrt{(V-v)^2-u^2}>0 .
$$
These are interior to the traversal even if a height is zero. Hold
the first off-axis position fixed and take an arbitrarily short
crossing of level $u$ near the other. The horizontal midpoint
equation has opposite signs at the two crossing ends. In the two
height variables the vertical midpoint and perpendicularity equations
have nonsingular derivative, since their restriction after solving
the first has last derivative $2d$. Equivalently take the product
degree, freezing the crossing position at $(u,V)$ in these last two
tests by a small homotopy. This gives a positive rhombus on the
approximants, proving (11).

Choose an arbitrarily small nonexcluded $u$ and a position $C=(u,v)$
on either arm with $v\ne0$. Such positions exist. Otherwise every
excursion of either arm off the horizontal axis sufficiently near the
start must have constant abscissa by the intermediate value theorem.
It cannot start at the origin or return to the horizontal axis since
these are vertical pieces without reversals. Omitting a possible
terminal piece, both arms would therefore have horizontal germs, a
repetition.

Thus $(V-v)^2<u^2+v^2$ for every position on either arm at $u$. The
strict condition persists in a neighborhood of $C$ by compactness.
Take a small parameter interval there on that arm with different end
abscissas, using the exclusion of extremum levels. Keep $0<u$ below
both terminal abscissas.

Use $A=(x,y),P=(w,Y)$ on the two respective arms and $B=(0,b)$ on the
traversal. For any such pin $C$ the equations are
$$
        x+w=u,\qquad b=y+Y-v,\qquad
                  x^2-w^2-y^2+Y^2+2v(y-Y)=0 .
$$
Eliminate $b$, interior throughout. At the first arm's start the last
test on the first equation is $(Y-v)^2-u^2-v^2<0$, and at the second
arm's start it is positive. At either far end the first equation
fails. Interpolate the last test to the difference of the two
normalized arm parameters. On their diagonal the first test changes
sign. This gives odd degree, including the eliminated linear
equation.

Vary the pin on its interval. On the genuine approximants a connected
set of roots meets both pin faces. We use here and below ordinary
continuation by degree. In the absence of a spanning component,
clopen separation of the compact zero set gives an isolated part
containing all roots on the first face and none on the last,
contradicting constancy of its degree with no other exits. The tests
on the approximants may of course use the full midpoint and
perpendicularity equations, taking the last one with sign chosen to
give the displayed expression after elimination. The boundary
clearance and degree persist by uniform convergence.

In a connected limit every root must have $A=P$ since $B=C$ is
impossible. So $A$ is constant by total disconnectedness of the
common image. This fixes $u=2x$ even though the two pin faces have
different abscissas. This proves the claim.

### 11b. A comparison without joins

Use $z,-z$ as in the local assertion. Let $w\ne0$ be a visit on $z$
and suppose $w\cdot v$ has opposite signs at the ends of a subpath
$v$ of $z$ avoiding zero. Take the interval $I$ around the visit as
in §3, so small also that directions of $z(I)$ have spread less than
$\pi/2$. We claim $z(I)$ lies on a line (possibly off center) or a
nonlinear rectangular hyperbola centered at zero.

Use a closed interval $L$ in $I$ on which $z$ traverses a free graph
patch in
$$
                           H=z([0,1])\cup -z([0,1]).
$$
Take it interior to that patch. Choose the patch straight, on a
single nonlinear rectangular hyperbola, or containing no interval of
either kind. Such choices exist in every open subinterval by the
first observation of §11. Let $J$ be any compact nontrivial
subinterval of $I$. In the straight case require $-z(J)$ disjoint
from the full line of the patch. We prove the following alternative.

* For a straight patch, $-z(J)$ is on a single line parallel or
  perpendicular to its line.
* Otherwise the patch along $L$ and $-z(J)$ are on one nonlinear
  rectangular hyperbola.

To see this, put $a\in L,\ b\in J$. With $z^\pm,v^\pm$ denoting the
two genuine approximations to each signed pair of paths, use the
interpolation in §3c, starting at
$$
      (A,P,B,C)=(z^+(a),z^-(b),v^+(s),v^-(t))
$$
and ending at
$$
            (-z^-(a),-z^+(b),-v^-(s),-v^+(t)).
$$
For late indices there is no joint root of (2) at the interpolation
ends on the whole $I^2$, by the positive lower area bound of §3 and
collapse. Thus the count of the first two equations with $R>0$ at the
start is constant throughout $I^2$. At the finish it is the
complementary count, by interchanging $a,b$ and $s,t$ as in §3c. The
total count of the first two equations is odd by the end signs.
Therefore the joint degree on the $(\lambda,s,t)$ box is odd for
every $(a,b)$, with no boundary roots.

Consider the limiting positive solutions in $L\times J$ times the two
$v$ intervals. These are rhombi on $H$. On them the two positions
$A,P$ cannot move within a length class of §7c. Indeed that would
require a straight interval at $A$ along $AP$, which is excluded by
the patch condition and, in the straight case, the restriction on
$J$. In particular the two $a$ faces give disjoint compact sets of
classes.

Use §7c with $H$ itself in the plane and with both orientations,
using separate copies as needed. Choose a continuous real scalar on
the classes negative and positive on the respective $a$ faces of
these solutions, satisfying the two generic requirements of §7c. We
need no shift symmetry. Use a cutoff below the uniform lower bound on
both half-lengths.

For clarity, the dimension and geometry argument of §7c applies here
without a finite-circuit assumption. A connected component on a line
or conic branch is a compact interval or a point. The nontrivial ones
are countable because each contains a relatively open arc by the
first observation of §11, and distinct supports intersect only in
finite sets. The good intervals in §7c are supplied by that same
observation, so their complement contains no nontrivial continuum.
There is no lifting multiplicity. These are all the hypotheses for
its two slicings, the application of FG Part II on disjoint genuine
patches, the marked-set bound, and the choice of scalar. In
particular on the closed remainder outside the open principal
assignments the scalar has totally disconnected zero set. By the
maximal rank proof of §7c every nontrivial zero component lies in the
classes of a single geometry. We do not use the later estimates or
the seam argument of §7d.

Pull back the scalar to limiting roots and extend to the compact box,
also in $\lambda$, the limiting positions being independent of
$\lambda$. Its signs on roots on the $a$ faces persist at large
indices. At every fixed $b$ the joint degree with this fourth scalar
on $(a,\lambda,s,t)$ is odd. Indeed interpolate the scalar to a
linear test of $a$ and use the preceding odd degree. As in §11a take
a connected limit of root sets spanning $J$. Its classes form a
nontrivial continuum of scalar zeros since $P$ varies and cannot move
inside a class. Hence they lie in a single geometry, and at least one
lies in its open part. The positions $A,P$ agree with the anchors
throughout, again by absence of length motion of this pair. The open
part fixes the support type at $A$ by our choice of the patch, and
the list of geometries gives precisely the stated alternative.

If the patch is on a line missing zero, choose $J$ containing $L$ and
extend in both directions towards a first intersection of $-z$ with
that line, or to the ends of $I$. Every such $-z(J)$ stays on the
negative of the patch line, so an intersection is impossible. If the
patch is nonlinear, take $J=I$. Its hyperbola agrees with its
negative on an interval, giving center zero. In the remaining case
all our patches are radial lines. Choose one. An interval off its
line would have a patch also on a radial line parallel or
perpendicular to the first, impossible by the angle bound on $I$.
This proves the claim.

Consequently $z$ lies in a closed quadrant based at zero. Otherwise
take a continuous angle lift on the open excursion and choose a level
$c$ strictly between its infimum and its supremum minus $\pi/2$,
allowing infinite bounds. At every visit with angle below $c$ the
hypothesis about $v$ holds. Indeed continue towards a larger angle
above $c+\pi/2$ and use the first crossing range around the
perpendicular, without reaching zero. On a component of the open
sublevel the local supports coincide by overlap, finite intersection
and absence of pauses. A radial support makes the angle constant,
impossible since some end of the component is interior with angle
$c$. A nonradial line or a branch of the centered hyperbola stays
away from zero and meets every ray at most once. Both ends would then
be interior and have the same position. This contradicts strict
monotonicity on the support.

### 11c. The short pair cannot stay coincident

Use the closed quadrant just proved. Take the initial arm $B$ and the
reversed terminal arm $C$ of $z$, both starting at zero. Use their
limiting extreme directions, maximum on $B$ and minimum on $C$, to
define $W$ as in EP IV §5.

As in §4b, there are points of odd winding parity for $z$ in the open
quadrant arbitrarily near zero. Take a short free graph arc visited
just once. The two sides have different parities locally, and even
for an arc on an axis the odd side must be inside the quadrant. By
the sliding disks of EP IV §5 obtain a fixed even contact $V_0$ and
odd contacts $V_1$ arbitrarily near zero satisfying (4). Here the
parity refers to the open touching disk. No pencil restrictions or
exclusions of rays are needed. In particular the contact itself can
be on the boundary of the quadrant. The trajectory for an odd disk
starts as close to zero as desired with nonzero first integral, and
both coordinates are nonincreasing until it exits the quadrant away
from zero.

Fix a time at $V_0$. For each sufficiently small $V_1$ choose a time
there and take $Y,Z$ from §4b. Thus $Y$ runs from $V_0$ to $V_1$ on
$z$, and $Z$ uses a slightly longer interval containing it in its
interior, cut at small equal levels of the sum of the quadrant
coordinates. The actual long slots are $-Y,Z$. Their genuine
approximations use the corresponding subpaths of the approximations
to $-z,z$.

Apply the box of §4c for arbitrarily short arms $B,C$. For each
contact pick a pin at a unique visit on the indicated arm approaching
its required extreme. This is possible by density of unique visits
and continuity away from zero. As there, choose the second pin
sufficiently small after the first. The argument for (6) uses only
the closed quadrant and the direction of the pins. Thus for (5) the
boundary exclusions, signs (7), and odd degree with any fourth test
respecting (7) hold unchanged.

In the limiting box the degenerate roots have exactly the form
$$
                    B=C=m,\qquad Z=Y+2m ,
$$
since $Y+Z\ne0$. Here $m\ne0$ by the pin parametrization and the
absence of other visits to zero. No such root meets either pin face
$w=0,1$, by uniqueness of each pinned visit. A component of the
degenerate roots must meet both $r$ faces. Otherwise give it and all
the others continuous signs respecting those faces, by clopen
separation. Add the boundary prescriptions (7) on all boundary roots
and extend the scalar to the box. For all sufficiently late genuine
approximants the joint degree is still odd, but a limit of their
roots with scalar zero must be degenerate by collapse, contradicting
the sign on every degeneracy.

On the spanning component $m$ is constant by total disconnectedness
of the common image of the two short arms. In particular there are
nonzero vectors $d_j=2m_j\to0$, obtained by shortening the arms with
$Y,Z$ fixed, such that
$$
                      Y([0,1])+d_j\subset z([0,1]).
$$

By [Appendix A9](#translates) these translations already force
$Y([0,1])$ onto a line.

Now let $V_1\to0$. Along a subsequence the selected times approach
one end of $z$. The intervening straight intervals from the fixed
time at $V_0$ overlap on a nontrivial interval, so they are on one
line. Thus $z$ is straight from that time up to the indicated end, on
a line through zero. In any one of the tests above, one of the
sufficiently short arms already runs along that straight interval.
Its nonzero positions close to zero are interior points of a straight
traversal. The common visit at $m_j$ contradicts §11a. This proves
the local assertion.

### 11d. Passing from the circle to the local assertion

Suppose $f$ in Theorem 9 has no repeated arc. The unique visits on
free graph intervals are dense and open as observed above. Thus the
first part of §2, through the sign assignment on degeneracies,
applies without change. If no basepoint has two matched excursions
the signs extend continuously over all degeneracies, alternating and
satisfying the full-gap rule. Such signs are impossible already on
the genuine approximations. Extend to a scalar on the whole compact
cyclic parameter space as in §10a, with no seam to consider. The odd
degree of FG III §4 forces a positive cyclic rhombus with scalar
zero, and any limit of these must be a degeneracy by collapse.

Hence there are two matched excursions. Translate their basepoint to
zero and reparametrize to get $z,-z$. These are uniform limits of the
two corresponding genuine passages. Neither has a repeated arc or a
pause, contradicting the local assertion and proving Theorem 9.

<a id="cuts"></a>

## Appendix G. Positive families through cuts

Assume $K$ has no straight interval. Use a countable
collection of compact free Lipschitz graph intervals
with all rational restrictions, interior to corresponding
genuine traversals as in EP III §1. Their interiors meet
every open subinterval of any free Lipschitz arc. The
**listed** nonlinear rectangular hyperbolas are those
carrying a nontrivial trace. They are countable, since
such a trace on a branch contains a free open arc by
EP Theorem 2 and distinct conics have finite intersection.
The same holds for circles. Use cuts, called gates, on
the graph intervals, with residual choices on every
finite product of their parameter intervals.

The families below are compact connected parameter sets
with continuous maps to positive rhombi in $K$. We use
the assumption that on **every** compact connected subset
each slot projection is a finite union of traces, as
supplied by the records of EP III §§2–3. In the first
step of G §2 even the weaker hypothesis in the last
paragraph of §1 of the main proof suffices.

### 1. Choices

Make these generic exclusions.

* Avoid circle centers for the listed circles.
* On any graph interval avoid all listed conic hits
  outside the relative interiors of coincidence with
  that support, and all intersections of distinct
  listed conics. Thus a gate on a listed support is
  locally on that support, with $K$ locally just that
  conic.
* Exclude three gates occurring in one positive
  placement. From three slots there is a middle
  vertex at equal distances from the other two.
  Choose this vertex and one other first, using
  the circle-center exclusion. The remaining gate
  arc has no open portion on the corresponding circle.
  These closed coincidence conditions cost no open
  product.
* For two adjacent gate slots $A,B$, require the circle
  about $B$ of radius $|A-B|$ to contain no arc in $K$.
  For a rational angular interval the condition of
  containing the indicated arc is closed on the product.
  In an open rectangle choose the center $B$ as above.
  The radii would contain an interval, contradicting
  empty interior of $K$.

All gate positions are chosen distinct.

### 2. One gate

With $A$ fixed at a gate, in every nonconstant motion
all the other slots vary. A constant $P$ would force a
straight interval, and either $B$ or $C$ constant would
give a circular trace centered at $A$.

Use the extraction and four-arc rectangle argument
of EP III §1. For precision, on each of the countably
many graph intervals restrict to smaller intervals
each either on a listed conic or with no subarc on
any listed conic. These choices cover a dense open
set, using the interiors of all conic coincidences
and the interior of their complement. In particular
one can require $A$ in that open set. At a motion
with $A$ fixed restrict successively in the other
slots, keeping a nonconstant continuum by boundary
bumping and using EP Theorem 2 each time. For the
resulting four disjoint intervals there is a rational
subinterval of the opposite $P$ arc all of whose
positions admit completions at $A$ above a fixed
positive rational cutoff. Avoid at $A$ the boundaries
of these countably many closed conditions. Thus we
have an open rectangle of completable $A,P$ pairs.
As proved in EP III §1, “Why a rectangle gives the
conics”, we get open subarcs on a complementary pair
(1). Consequently the four chosen intervals are
themselves on those supports. This extraction can be
made in arbitrarily small neighborhoods of any tuple
of the original motion. The gate fixes the support
of $A$ uniquely. Thus $P$ lies throughout on the same
listed hyperbola $E=q$. This step used only that a
nonconstant projection on each subcontinuum contains
a nontrivial trace.

For the next step use the whole finite union property.
On a branch carrying traced intervals mark the points
of these intervals which are not interior to any
traced interval on the branch. There are at most
countably many, since each is an end of a component
of the union of the interiors.

In the frame of $E$ we have $D(B)=D(C)$ by the midpoint
equation and perpendicularity. At $m=(A+P)/2\ne0$,
$P-A$ is perpendicular to $\nabla E(m)$ and hence parallel
to $\nabla D(m)$. At zero use antipodality in both pairs.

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
the gradient identity above. This gives a genuine positive
rhombus. For detail the two midpoint equations have nonzero
degree for each nearby target, including on actual traversals
by projection to the arcs and interpolation of their parameters
to linear traversals. At the two ends of the $B$ crossing
the last test on their zeros has strict opposite signs,
uniformly on the actual traversals by compactness. Interpolate
the last test to an affine function of the crossing parameter
with those end signs. The resulting product degree is nonzero,
as required. Thus the common level is constant. It cannot
be zero by the absence of straight intervals. Both supports
carry traces by motion of the corresponding slots.

### 3. Several gates

Let $H$ be the original continuum, each member having
at least one of the finitely many gates in some slot.
Suppose it has nonconstant plane positions. Use the closed
subsets $H_i$ specifying a gate and a slot. Let $Z$ be
the union of their pairwise intersections. At a fixed
pair of gates the set of possible plane tuples is totally
disconnected. Indeed for adjacent slots the next position
lies on the indicated circle and determines the last,
and for opposite slots the other pair lies on the
bisector, which contains no interval of $K$.

If one $H_i$ is all of $H$ the result follows by §2.
Otherwise every component of each nonempty $H_i$ meets
$Z$, by clopen separation within $H_i$. A continuous
label on $Z$ with totally disconnected range, constant
on its intersections with each such component, is
constant. Indeed a nontrivial clopen partition of the
label range extends from $Z$ to each $H_i$ by clopen
separation in the component space. The extensions
agree on overlaps and would disconnect $H$.

Construct a label equal to the ordered conic pair on
every nonconstant one-gate component meeting $Z$.
Work separately for each gate pair, on disjoint compact
sets since triples are absent. If one gate has no listed
support or the two supports are incompatible, use a dummy
value. For compatible adjacent slots use their fixed pair
of supports. For opposite slots on the same listed support
use that support and the quadratic level on the first
remaining position, even if the other position would not
give that level. Fix a frame for each support, identifying
equivalent conventions for the resulting pairs. These
labels may be represented by the two ordered normalized
quadratic equations up to signs, including possible zero
levels. On opposite slots the level has totally disconnected
range by piecewise monotonicity on the bisector and compact
total disconnectedness there. A finite closed union
retains total disconnectedness. The label has the required
constancy on every incidence by §2 and the uniqueness
of the listed support at each gate. Thus all nonconstant
one-gate components have the same assignment.

Finally such components have dense union in plane positions.
Indeed in any open neighborhood of a plane tuple take a
compact connected subset with nonconstant plane positions
by boundary bumping. In its connected plane image the
pieces coming from $H_i$ form a finite closed cover.
More directly, if the projections of all components of
the restricted $H_i$ were constant, decompose on $Z$
by **plane tuples** using the same label argument.
The plane tuples there have totally disconnected range
by the pair assertion and finite union. Each component
meets the overlaps unless one restricted piece covers
the whole subcontinuum, and either alternative would
give constant plane positions throughout. This proves
density and, by closedness, the common assignment on $H$.

<a id="nested"></a>

## Appendix W. Nested cuts and a limiting walk

### 1. Gates

Use $X$ for the center of the protected disk. Size in
this appendix means diameter in the plane.

A gate is at a prescribed interior position of a
Lipschitz graph arc free in $K$. Choose its transverse
coordinate near normal to the abscissa, so the graph
is still a Lipschitz graph in the rotated coordinates.
Small transverse segments at this abscissa meet $K$
only at that position. Use a fixed segment in such a
graph neighborhood with the ends off $K$. The actual
contacts all lie in a subsegment shrinking to the
prescribed position. Use this subsegment with endpoints
off the polygon. As in EP III §1 we can choose directions
and positions avoiding all polygon vertices and
parallelisms. For any finite collection of distinct
positions the shrinking gates are disjoint at late
indices.

We may restrict positions to any dense choices in free
graph intervals, allowing the choices at each step to
depend on the previous finitely many gates so long as
positions remain available in every open subinterval.
In particular one may choose from residual or full
length subsets with finite preceding constraints of
that form. When transverse directions are chosen first,
the countable vertex exceptions are also excluded.

Residual product requirements of the compact gate
classification can be used in these adaptive choices.
Work on its countable list of prescribed graph intervals
and all finite ordered products of them. Require all
gate positions interior to genuine graph traversals.
At each step retain the residual choices of the new
position for which every remaining finite extension
condition still has residual sections, including an
empty extension. This is the Kuratowski–Ulam theorem
and countable intersection, applied inductively. A
missed gate can stay on the list for this purpose.
These choices are available on every open free graph
subinterval by passing to smaller listed intervals.

**Finite covers.** For each $\delta>0$ finitely many
gates suffice so that every genuine passage of size
at least $\delta$ on sufficiently late original curves
meets one of them. Indeed a trace of this size contains
a free Lipschitz arc by EP Theorem 2. Use
tubes as in EP III §1 with two gate cuts, choosing the
trace to meet the strict inside and strict outside.
These are open requirements in the compact family of
traces of size at least $\delta$. Take a finite subcover.
A limiting genuine passage violating the assertion
would have to cross a tube wall, contrary to the
construction. Small changes of all gate positions are
allowed, by choosing the finite subcover with slack.
In particular the finite cover may be implemented with
successive generic choices of distinct positions.

### 2. The shrinking operations

Start with the positively oriented Jordan polygons.
At a new gate $p$ apply the following to the **currently
retained** Jordan circuit, passing to subsequences as
needed. If it has no contact, do nothing. If there is a
single contact, mark that contact. Otherwise use consecutive
visits cyclically to split the circuit into Jordan circuits,
each the corresponding original portion of the current
circuit closed by a segment in the new gate. The open
portion misses this segment. Earlier joins are missed
by the new gate for sufficiently late indices. Winding
numbers sum to one, because the added segments sum to
a closed chain on a segment. Keep one circuit of winding
one. Its new join is marked at $p$. The loop added for
a single contact may be regarded as a join of length zero.
Every surviving earlier mark and join can be kept.
The new artificial segments shrink to their prescribed
gate positions.

We use the cyclic order projected monotonically from an
earlier circuit to any later one. In this description
each gate join is contracted to a single marked time.
A cut replaces one closed parameter interval by a single
time and retains the rest in order. The marked times
inside the discarded interval are sent to the replacement
time. Physical positions at contracted joins are understood
up to their vanishing errors at fixed stages. Alternatively
parametrize the whole join by a short interval and use
either of its ends when comparing positions. All
incidence statements below can be made first at fixed
finitely many stages, where the different gate positions
are separated and the same ordered pattern holds on a
subsequence.

Insert successively finite covers from §1 for
$\delta=2^{-k}$, $k=1,2,\ldots$, interspersing further
cuts as below. After each cover every genuine edge
between consecutive marked joins has size at most
$2^{-k}+o(1)$ at late indices. Indeed a larger edge
would contain a genuine open subpassage of size
$2^{-k}$ meeting one of the cover gates. No earlier gate
acquires new hits on the retained edges, and no later
join at a different prescribed position hits it.
If there are no surviving marks, apply the same
argument to the whole circuit, impossible for all
sufficiently fine covers by winding one about $X$.

### 3. Large deletions are finite

Fix a coarse stage after a sufficiently fine cover.
Mark the images of its finitely many gate times
through all later contractions. We call them the
coarse marks, allowing coincidences of their images.
They are tracked even when the actual old positions
are erased. Suppose the coarse genuine edges have
size at most $a+o(1)$.

Between two consecutive distinct images of coarse
marks, the size at every later fixed stage is at
most $a+o(1)$. Indeed between those images all
surviving positions apart from joins come from one
old edge. Inserted joins there have both ends within
vanishing distance of that edge. At an end of the
interval take the position of the new join next
to the indicated edge. The same assertion holds for
the entire remaining circle if just one image is left.
Equivalently one can see the bound by monotonicity of
the parameter contractions, using the inverse images
of the successive coarse marks as closed intervals.
Thus a portion of size strictly greater than $2a$
with fixed slack must contain at least two distinct
coarse mark images. This includes the case that one
is at an endpoint.

Consequently for any fixed $\epsilon>0$ only finitely
many cuts in a nested sequence can delete a portion
of limiting size at least $\epsilon$. Apply the preceding
argument with $a<\epsilon/3$. Each such deletion after
the coarse stage decreases the number of distinct images
of the coarse marks. There is no increase at any step.
One may pass at each cut to a subsequence fixing which
old marks were erased and the limits of all finite
edge supports. The argument bounds the number of large
deletions even if arbitrary further choices are made.

### 4. Exhausting repeated passages

At the end of the finite cover stage $k$ do the following
until it is impossible. If a permissible new gate has
two visits such that **both** intervening cyclic portions
have size at least $2^{-k}$ on infinitely many retained
indices, take that subsequence and cut at this gate.
The new winding-one circuit uses only a subarc between
two consecutive contacts, so its deleted portion contains
at least one of the indicated cyclic portions. There
cannot be infinitely many repetitions by §3. For the
finitely many earliest stages use if necessary an
extra preliminary cover of mesh less than $2^{-k}/4$
before doing these cuts at stage $k$. Thus termination
requires no advance assumption that the next stages
have been reached.

Write $C_{k,i}$ for the circuits after these cuts.
At fixed $k$ there are finitely many joins at prescribed
generic positions, independent of $i$ on the retained
subsequence. We have the following consequence at this
stage.

**No common free subarc.** Suppose two disjoint parameter
intervals on $C_{k,i}$ have both complementary portions
of size strictly greater than $2^{-k}$ with fixed slack.
The intervals can vary with $i$. Take Hausdorff limits
of the two images on a subsequence. There is no common
free Lipschitz graph subarc of $K$ in the two limits.

Indeed take an inner interval of such an arc missing
all gate positions used so far and all four limiting ends
of the paths. Use a small tube there with only its
two transverse ends available for entry on the actual
paths. In a still smaller interval choose three distinct
permissible cut positions in its graph coordinate and
with the same transverse direction. At late indices
each path must meet at least two of these three cuts.
In fact its visits to the tube come from either end,
and the abscissas it covers there are a union of an
initial and a terminal interval. The one possible gap
has length tending to zero in the smaller interval
because the entire graph interval is in the limiting
support. Thus the two paths meet a common cut, the
same one on a subsequence. This is a gate available
for a further deletion at stage $k$, a contradiction.

In particular the intersection of the limiting images
contains **no trace of positive size**, by EP Theorem 2.
The interval supports themselves are finite unions
of genuine traces and positions at the stage, even
when the intervals are picked using further component
and phase records as in EP III §§2–3.

### 5. Finitely many supports of long passages

Fix $\delta>0$. Consider all stages and the irreducible
lines or nonlinear conics carrying the entire limiting image
of a contiguous subpath of $C_{k,i}$ of size at least
$\delta$. **Only finitely many distinct such supports
occur across the late stages.** The subpaths may be
chosen on further subsequences. Here a conic need only
be an irreducible real quadratic curve, and we use that
two different listed supports have finite intersection.

Choose a coarse stage with $a<\delta/10$ as in §3.
We pass to subsequences at each stage fixing the
ordered pattern of all old marks and the limiting
supports between them. This is possible with only
finitely many data at each step. For a designated
subpath use the first and last coarse mark images on it.
The span between them has size at least $\delta-2a$
in the limit since each of the two omitted ends lies
in one coarse gap. In particular the two mark images
are distinct. Use fixed choices from the original finite
list of coarse labels, fixing also order around the
circle on a subsequence if needed.

For the same two labels in the same order at two
stages $k<l$, as long as their images are distinct,
the limiting physical support of that span at $l$ is
contained in its support at $k$. Indeed the later
open span comes from the earlier one by monotone
contraction. The endpoint joins have vanishing lengths,
and each endpoint is still attained from the inner
side of the earlier span. Thus all supports assigned
to the same ordered pair of coarse marks must coincide,
by nontriviality of the later span. There are finitely
many possible pairs. This proves the assertion.
If desired this also handles any finite earlier stages
by applying the same argument to these stages after
their fixed number of contractions whenever a coarse
cover is already in force.

For example, a compact connected set of the component
records of EP III §§2–3 with nonconstant physical
projection in one irreducible conic supplies precisely
such a subpath, with physical image the whole projection.
When this projection is an arc, its image is a finite
union of genuine traces and points. Therefore every
open subarc contains a subinterval which is a genuine
trace. For a nonlinear conic, EP V §9 gives a dense
union of free Lipschitz graph subarcs on it.

### 6. Parametrization and multiplicity on free arcs

There are order-preserving parametrizations of the
circuits such that after passing to a sequence of stages
$$
             C_{k,i}\longrightarrow f:S^1\to K
$$
uniformly in the two-stage sense, taking $i$ late at
fixed $k$ first. The walk $f$ can be taken to have no
constant intervals and has winding one about $X$.

Here are details without a length bound. At each
coarse stage $l$ the finite list of marks gives, at
every later stage, a partition into at most $N_l$
arcs of size at most $2^{-l}+o(1)$, using §3.
Here $N_l$ can be increased if needed to count join
intervals too. Take one representative actual circuit
at stage $k$ so late that all these estimates for
$l\le k$ have errors below $2^{-k}$, and all its
positions are within $2^{-k}$ of $K$. For each
$l\le k$ distribute a weight $2^{-l}$ equally on
the partition intervals of this representative at
scale $l$, uniformly in their original parameter.
Give also weight one uniformly in the original
parameter. Normalize the total mass and parametrize
by its cumulative value. Any subarc of parameter
length smaller than $2^{-l}/(2N_l)$ meets at most
two consecutive intervals of that partition except
possibly at their endpoints. Thus the representative
circuits are equicontinuous
in the limit. Take a uniform subsequential limit.
For each fixed stage put all other late circuits in
the same parametrization of the stage edges and joins
as its representative. The corresponding points then
differ by $O(2^{-k})+o_i(1)$,
using the size bounds and the fixed limiting joins.
Take the representative late enough also for its own
join errors in this comparison. The winding and range
assertions follow by convergence. Remove pauses by collapsing
the closed constant intervals of the limit walk.
For example the quotient by connected components of
point fibers has the induced circular order and is a
circle, or use a nonatomic probability of full support
on the closed complement of the open pauses to give
the new parameter. This complement has no isolated
points by continuity and nonconstancy. The nondecreasing
surjection of parameter circles can be approximated
uniformly by homeomorphisms. Use their inverses on the
circuits to retain two-stage convergence.

On a free Lipschitz graph arc the walk cannot traverse a common open subinterval twice
on disjoint parameter intervals. In fact shorten the
two traversals if needed so both complementary portions
are nonconstant. At all sufficiently late stages their
images must meet one and the same gate chosen inside
the common graph interval, by the opposite endpoint
positions in the graph coordinate. Equivalently apply
§4 to their fixed-stage limits, which span a common
inner graph interval by connectedness in the free
graph neighborhood.
This is impossible. In particular the walk is locally
strictly monotone when in such an arc, as a reversal
would repeat an interior interval and pauses were
removed. Thus each position of a free Lipschitz graph
arc has at most one visit.

It follows that a graph interval with dense free
Lipschitz subarcs, including every nonlinear conic
arc obtained in §5, cannot be retraced by $f$.
This applies also to any subinterval of such an arc.

### 7. Small genuine neighborhoods away from countably many times

The order construction has a further consequence.
Except at countably many parameter values $s$ of $f$,
there are genuine portions approaching the visit at
$s$ with endpoints at any sufficiently close pair
of times on either side, and with supports arbitrarily
small in the plane. More precisely, for every
$\delta>0$ there is a parameter neighborhood $V$ of
such an $s$ so that for every closed $[a,b]\subset V$
one can take a genuine trace of size at most $\delta$
containing $f([a,b])$, with limiting ends $f(a),f(b)$.

To verify this, follow the images of all marks of a
fixed stage $l$ through the later parameter contractions.
Mark also the ends of any join left uncontracted in
actual parametrizations. The parameter lengths of all
late joins tend uniformly to zero, since their sizes
do and the limit walk has no pauses. After a diagonal
subsequence the later parameter values of the images
of each earlier mark converge. Use the countable list
of all resulting times as exceptions. Choose $l$ so
$2^{-l}<\delta$ and work in a neighborhood whose closure
misses all the limiting times for this stage. Each
late $[a,b]$ lifts in the ancestor at $l$ inside one
genuine edge. The lift may contain additional parts
subsequently deleted. It is a genuine passage, of size
at most $2^{-l}+o(1)$. Its limiting image contains
the walk on that interval since later
retained points are still present and the new joins
approach their endpoints.

For precision in the diagonal passage to original
indices, for each representative stage $k$ choose
a late enough index in all the retained subsequences
of stages up to $k$. Require the bounds at earlier
stages for all finitely many such ancestor edges,
and all join and order errors, to hold with precision
tending to zero as $k$ increases. One may lift endpoints
on newly introduced joins to either of the corresponding
earlier interval ends, with vanishing errors. A
Hausdorff limit of these genuine ancestor passages
has the specified ends and belongs to the common
trace family.

<a id="free"></a>

## Appendix A. Free positions in arbitrary continua

**Theorem 6.** Every nonstraight compact connected subset of a
compact collapse limit $K$ contains a nontrivial Lipschitz graph arc
free in $K$. There is no need for the subset to be traced, to be
locally connected, or to surround a disk.

Consequently, in the no-line case of Theorem 1 the image of every
nontrivial closed parameter interval of the walk in W §6 contains a
free Lipschitz graph arc. By W §6 the visits there are unique. This
is the assertion used in §1. For this particular application one can
alternatively just take a simple arc in the image of the path and
apply Theorem 4.

We prove the full statement for use with straight segments. In A1–A6
we prove that **every nontrivial subcontinuum contains a simple
arc**. Here a continuum is compact and connected. For the record
spaces we allow compact Hausdorff spaces. Call a continuum arc-free
if it contains no nontrivial simple arc. All fixed-scale degrees in
this argument are ordinary degrees modulo two unless otherwise
indicated. We use Theorems 2, 4 and 5, whose proofs are independent
of this appendix.

The proof has four ingredients.

1. An arc-free continuum of positive diameter would contain disjoint
  subcontinua approaching a nontrivial arc-free limit $D$. We
  construct two separated chains of genuine passages winding oddly
  about the same small portion of $D$.
2. At a center $M$ in that portion, all surviving intersections of
  these chains with reflections of the approaching continua are
  collinear with $M$, by the arc-free midpoint argument.
3. Take a second degree limit, first on the individual approaching
  continua and then on $D$. At each $M$, contacts in the support of
  this limit are accumulation positions along the common line at that
  **fixed** center. An auxiliary record at a differentiability
  position of a free graph allows us to retain the tangent constraint
  through connected continuation, even if support points jump.
4. A connected set of pairs of contacts has either constant or
  genuine motions in both slots. The straight case is excluded by an
  elementary level test. The two remaining small graph pieces have
  tangents in the angular range of their common lines. Their
  separation then forces that range to be a singleton, and all the
  centers to lie on one line.

In A7–A8 a countability observation lets the same three-level test
as in EP VII handle all remaining continua. A9 deduces finiteness
of translations and A10 describes the exact exceptional set for
local connectedness.

### A1. The sum of a continuum without arcs and a graph

Let $C$ be a nontrivial compact connected plane set containing no
nontrivial simple arc. The main statement is purely topological.

**Lemma.** Suppose each of $T_1,T_2$ contains nontrivial continuous
graph arcs, in any directions, arbitrarily close to a common
position. Then
$$
                    \operatorname{int}(C+T_1)
                 \cap\operatorname{int}(C+T_2)\ne\varnothing .
$$
Here $+$ is vector addition of sets. The hypothesis means that every
neighborhood of the common position contains such an arc of each set.
In particular it holds for the small genuine initial supports of EP V
§2 based at the same join, by first exit and EP V §6, including
straight initial supports.

#### 1. A component of the open sum

Let $A$ be any nontrivial subcontinuum of $C$ and $U$ a compact
nontrivial continuous graph arc with an interior position $u$. Then
some component of $\operatorname{int}(A+U)$ has closure containing
all of $A+u$.

Use graph coordinates $U=\{(x,g(x)): |x|\le b\}$ with the abscissa of
$u$ zero. Choose $0<d<\min(b/8,\operatorname{diam}(A)/4)$. Through
each $a\in A$ take a compact connected $A_a\subset A$ in the closed
radius-$d$ ball about $a$ reaching its sphere by boundary bumping.
Over $|x-a_x|<b/2$ the set $A_a+U$ is the region between the
continuous extrema of
$$
                       c_y+g(x-c_x),\qquad c\in A_a.
$$
At each such $x$ the range is an interval of strictly positive
length. Otherwise $A_a$ would lie in a translated reflection of a
graph, hence itself give a nontrivial simple arc. The open strip
between the extrema is connected and its closure contains $a+u$.

The component of $\operatorname{int}(A+U)$ containing this strip is
independent of the choice of $A_a$. Indeed for two choices take their
union, connected since both contain $a$, whose strip contains both
open strips. The component choice is locally constant in $a$. If
$a_j\to a$, take a Hausdorff limit of a subsequence of the
corresponding $A_{a_j}$. It is another admissible choice at $a$. At
any fixed central abscissa the two extrema converge, so the open
strips of the subsequence meet the limiting strip eventually. This
rules out a sequence of different component choices. By connectedness
of $A$ the choice is constant, proving the assertion.

#### 2. Gaps and one-sided crossings

There is an $\eta>0$ such that in **every** prescribed direction some
line in that direction meets $C$ in a set with a complementary
bounded interval of length greater than $\eta$.

Use coordinates making a chosen direction horizontal. Some horizontal
line has two points of $C$, since otherwise vertical projection is a
homeomorphism onto an interval. Its intersection contains no
interval, so at height zero after translation choose two nonempty
parts separated by a positive horizontal gap.

A compact connected subset $A$ in one of the two closed half-planes
meets both parts of this horizontal fiber. Otherwise in each compact
half of $C$ the two fiber parts can be separated by a clopen
partition, since no component meets both. This is the equality of
components and quasicomponents in compact spaces, applied using
compactness of each part. Combining the partitions disconnects $C$,
impossible. Reflect vertically to take $A$ in the upper half-plane.

This fiber gap persists in every sufficiently close direction,
allowing a small move of the line. Indeed take a shorter closed
central gap. A small rectangle there misses $C$. At the two contacts
of $A$ on opposite sides of the gap take small nontrivial subcontinua
of $A$ in disjoint windows on the two sides by boundary bumping. Each
has a position of strictly positive height, since no horizontal
interval lies in $C$. A horizontal line at a sufficiently small fixed
positive height crosses both continua, and so do all sufficiently
close lines by the strict height margins. They miss the prescribed
shorter central gap. Thus a uniform positive gap bound holds in a
direction neighborhood. Use compactness of the direction circle.

#### 3. Interleaving

Choose distinct interior arc positions $t_1\in T_1,t_2\in T_2$ close
enough to have $0<h=|t_2-t_1|<\eta$. Use a common translation and
rotation to have $t_1=0,\ t_2=(h,0)$. By part 2 above take a
horizontal line, written $y=0$, with a gap longer than $h$. Use a
compact connected $A$ in one closed half-plane meeting both parts of
the fiber, say in $y\ge0$.

In the zero-height fiber of $A$ let $l,r$ be the extreme abscissas,
and let $(s,t)$ be the gap containing the previously chosen gap, so
$l\le s<t\le r$ and $t-s>h$. Consider the two contacts $l,t$ of $A$
and $s+h,r+h$ of $A+(h,0)$. Their order is
$$
                             l<s+h<t<r+h .
$$
Each contact misses the opposite compact set, by the gap or
extremality.

Take arbitrarily short closed graph subarcs $U_i\subset T_i$ about
$t_i$. By part 1 above there is a path in $\operatorname{int}(A+U_i)$
between points arbitrarily close to the corresponding two contacts of
$A+t_i$, since open connected plane sets are path connected. The
entire paths are as close to their own closed sets as desired by the
small diameters of $U_i$. In particular they stay above $-\epsilon$
and avoid fixed small balls about the opposite two contacts. Join
their endpoints to the four indicated abscissas on the line
$y=-2\epsilon$ by segments in disjoint contact balls, taking
$\epsilon$ sufficiently small. These extensions miss the opposite
paths. But the resulting two crossings in a closed half-plane must
meet by interleaving, by the planar crossing theorem or by polygonal
approximation and loop removal. Therefore the original paths meet and
the open sums overlap.

### A2. Transferring midpoint tests over a continuum without arcs

Let $C\subset K$ be a nontrivial arc-free continuum. Use midpoint
tests in the sense of EP V §2, including the finite chains with the
uniform margins in A4 below.

Every test stable over a relatively open patch gives a genuine chart
centered on that patch. Indeed the sum hypothesis of EP V §2 holds.
Each nonempty relatively open part contains a nontrivial subcontinuum
by boundary bumping. The initial supports contain Lipschitz graph
arcs arbitrarily close to their ends by first exit and EP V §6, so A1
gives the required interior. If there is no chart, the alternative of
EP V §2 gives two incident supports $T_1,T_2$ at a common join with
the overlap of $2J-T_1$ and $2J-T_2$ having empty interior on a
smaller center patch $J$. Apply A1 to twice a nontrivial subcontinuum
there and $-T_1,-T_2$. This is impossible.

Consequently two tests with disjoint closed angular windows modulo
$\pi$ cannot occur at the same point of $C$. Lift successively on a
common subsequence, restricting the second patch to the first chart
ball. By [Continuation, §6](continuation.md#charts) a small
nontrivial subcontinuum of $C$ in the overlap contains a simple graph
arc, a contradiction.

### A3. The quotient and small loops

Every nontrivial arc-free continuum in $K$ misses every flat position
of EP I §5. Otherwise take a small nontrivial subcontinuum through
that position in its flat rectangle by boundary bumping. The missing
levels confine it to a line.

We recall the quotient used only to produce loops. Collapse each
maximal closed nontrivial line interval without any free subinterval
to a single point. Every point in such an interval is flat, including
the ends, by Theorem 2, EP V §9 and EP I §7. Hence intersecting such
intervals are on the same line and can be combined. Closures of
increasing unions still have no free part, so the maximal intervals
are well-defined and disjoint. The equivalence relation is closed. In
fact, any Hausdorff limit of such intervals of positive limiting
diameter is itself an interval with no free part. If it had an open
free subinterval, on a disk about an inner point $K$ would lie on
that line. All late intervals would overlap this same free
subinterval nontrivially, impossible.

Use the same quotient on the sphere, taking every other point as
singleton.
[Moore’s decomposition theorem](https://arxiv.org/abs/1001.5140)
identifies the quotient with the sphere since all elements are
nonseparating continua, the relation is closed and more than one
class remains. Write $\pi$ for the resulting plane quotient after
removing infinity and $Q=\pi K$. In particular $\pi$ is a
homeomorphism on every compact arc-free continuum, and over a
singleton fiber the inverse fibers shrink into every neighborhood of
that point. Odd winding of a closed path about a singleton position
is equivalent to odd winding of its projection about the projected
point. Indeed the induced homomorphism on the first homology of
punctured planes sends a large circle enclosing $K$ to a Jordan curve
enclosing $Q$, since the outside of that large circle is mapped
homeomorphically to its projected outside. It is therefore an
isomorphism.

The continuum $Q$ is locally connected. In fact for every
sufficiently small $d>0$ there are finitely many compact connected
stars of projected diameter at most $3d$ covering $Q$, each the
projection of a union of traces connected by chains of at most three
traces. Use EP II §1 with diameter measured in the quotient. To see
finiteness, an infinite disjoint sequence of traces of projected
diameter $d$ would have a subsequence converging to a straight
segment by the separated subarc theorem. Its projection would still
have diameter $d$. But it cannot have a free inner interval.
Otherwise each late trace entering a small central window there has
to follow the line out to one of the ends of a larger free window, by
connectedness and convergence to the segment. Two such traces
overlap, impossible. Thus the segment is collapsed. This proves
finiteness of the maximal disjoint collection used for the stars. For
coverage at a prescribed position, use first attainment of diameter
$d$ on actual paths using the continuous map $\pi$, then take limits.
The finite closed stars of arbitrarily small diameter give local
connectedness by retaining at each position the stars through that
position.

A polygonal loop sufficiently close to $Q$ can be followed to any
prescribed small accuracy in the quotient by actual closed chains,
each consisting of a bounded number of genuine portions and straight
joins shrinking to fixed positions. Here and below first prescribe
the accuracy, then require a sufficiently close loop, and then pass
along the original sequences. For detail, use the preceding stars and
compactness. Every point of $Q$ has a relative neighborhood any two
of whose points can be joined in the nearby stars by a finite chain
of traces. When only projections of two traces meet, connect the
representatives across their common fiber by a finite chain of
straight traces, by Theorem 5. Choose a fine subdivision of the
polygonal loop and positions of $Q$ sufficiently close to the
subdivision positions that successive choices are in these
neighborhoods, using a Lebesgue number. Any chosen lift of a point in
$Q$ can be connected to the representative in the appropriate star
along its fiber. Realize the resulting finite list at all
sufficiently late indices by trimming and adjoining the shrinking
joins, reversing portions as needed. All approximations are uniform
after parametrizing on the individual subdivision intervals. By
choosing the errors sufficiently small one preserves any strict
annular bounds and winding about a specified point.

#### A planar fact

In a planar locally connected continuum, an arc-free subcontinuum of
positive diameter has a point not on the boundary of any
complementary domain. Here are details.

First, every nontrivial compact metric continuum without arcs fails
local connectedness, since a nontrivial locally connected compact
metric continuum contains an arc. Thus it contains pairwise disjoint
subcontinua $C_i$ tending in Hausdorff distance to a nontrivial
continuum $D$. Indeed at a failure of local connectedness take a
small closed neighborhood for which the component of the given point
$p$ is not a neighborhood of $p$. Other components accumulate at $p$,
and each reaches the boundary by boundary bumping. Take a Hausdorff
limit along a subsequence. This works inside any nontrivial
subcontinuum of the arc-free continuum as well.

If the boundary of a complementary domain $U$ contained a nontrivial
arc-free continuum, take this $C_i,D$ inside it. Near two different
points of $D$ take disjoint small connected compact neighborhoods in
the ambient locally connected continuum, inside two small disjoint
disks with centers at the chosen points. Use three late disjoint
$C_i$ meeting both neighborhoods. These three sets give three
separate connections, and each can also be connected to one common
compact tree in $U$ away from the two neighborhoods. This gives a
planar $K_{3,3}$ minor, impossible.

Explicitly use disjoint open neighborhoods of the three compact $C_i$
with a common small positive thickness around them. Use a line
perpendicular to the segment joining the disk centers at its
midpoint. In a thin band along this line take finite sufficiently
fine samples of the portions of the three $C_i$ there. Near each
sample take a point of $U$ and join the finitely many points by a
finite polygonal tree in $U$. Take the sampling and approximation
errors small compared with the common thickness and distance from the
band to the disks. The tree misses the ambient continuum by positive
distance. Now thicken the two original compact neighborhoods to
connected finite polygonal regions inside the disks missing the tree.
In their disjoint open neighborhoods approximate the $C_i$ by
polygonal paths sufficiently close to miss that tree, going from one
region to the other. Trim each path from the last contact with the
first region to the first subsequent contact with the second, and use
an arc in it. From its crossing of the middle line draw a short
segment to the nearby sampled point of the tree inside the same open
neighborhood and off the regions. Stop at first tree contact,
trimming also at a last contact with that arc. Thus the three
disjoint connected middle pieces are adjacent to both regions and the
tree. Subdivision and contraction give the stated minor in a finite
planar graph.

If all points of an arc-free continuum lay on such boundaries, one
boundary would contain a relatively open patch by Baire, since the
complementary domains are countable. Boundary bumping in this patch
contradicts what we just proved.

We also recall that the complementary domains of a planar locally
connected continuum form a null family on the sphere. One elementary
proof is to suppose there are infinitely many different domains
meeting two fixed small disks at positive distance. Take disjoint
polygonal crossings in those domains of a common strip separating the
disks, trimmed to simple arcs between the walls with interiors in the
open strip. One can use only bounded domains since there is only one
unbounded one. Pass to an ordered subsequence in the plane order of
these crossings. Between consecutive crossings the middle line of the
strip contains a point of the ambient continuum. Indeed take a
segment of that line joining the two arcs without further hits of
either, using that the two domains are distinct. These points in the
successive regions cannot be joined to one another in the continuum
within the strip, since a crossing separates them. This contradicts
uniform local connectedness on the compact continuum.

#### Choosing the two loops

Suppose now there is an arc-free nontrivial continuum in $K$. Take
the disjoint $C_i$ and their nontrivial Hausdorff limit $D$ inside it
as above. The planar fact gives $M_0\in D$ whose image $p=\pi M_0$ is
on no complementary-domain boundary of $Q$.

There are odd winding polygonal loops arbitrarily close to $Q$ in
arbitrarily small annuli around $p$, with a fixed positive inner
clearance at each annulus. Indeed fix a small outer radius. Only
finitely many complementary domains of $Q$ have diameter comparable
to that radius or larger. Their closures miss $p$. With sufficiently
small positive inner radius, no complementary domain joins the two
circles. Consequently the part of $Q$ in this closed annulus
separates $p$ from infinity. Cover it by a sufficiently fine finite
grid of closed squares touching it. The boundary of the component of
the remaining open set containing $p$ is a finite edge chain modulo
two, decomposing into loops of total odd winding, by counting
intersections with a generic ray. Equivalently use the outer and
inner edges bounding the finite union of grid faces accessible from a
face containing $p$ by face adjacencies without entering any of the
chosen squares. Some loop has odd winding, and it lies as close as
desired to that part of $Q$.

By the chain approximation above, and because the fiber of $p$ is the
singleton $M_0$, this gives actual chains of odd winding about $M_0$
inside every prescribed Euclidean neighborhood of $M_0$, with a fixed
positive lower bound on distance to $M_0$ for each such chain
sequence. Choose two at successively smaller scales so their
Euclidean radial bands about $M_0$ are disjoint with positive gap.
Denote the two sequences of closed paths by $A_{j,n}$ for $j=1,2$,
where $n$ indexes the original collapsing polygons. Each uses
finitely many genuine portions with the number bounded in $n$, and
joins shrinking to finitely many prescribed positions. Use the same
two sequences throughout.

Fix $W\in D$ different from $M_0$, taking both bands much smaller
than $|W-M_0|$. For each sufficiently late $i$ take positions
$u_i,v_i\in C_i$ tending respectively to $M_0,W$. Discard finitely
many indices. On a small closed ball about $M_0$, for every center
$M$ the two positions
$$
                              2M-u_i,\qquad 2M-v_i
$$
are inside the inner and outside the outer Euclidean radii
respectively for both loops, with uniform positive clearances. Choose
there a nontrivial compact connected $B\subset D$ by boundary
bumping. Make the ball so small that for either loop the liminf of
$|A_{j,n}-M|$ is strictly positive.

### A4. One direction at each center

Use A2. An ordinary test here may use any two sequences of paths
formed for all late indices by finitely many genuine portions,
uniformly bounded in number, with joins shrinking to finitely many
prescribed positions. It asks for odd degree modulo two of
$$
                              A+Y=2M
$$
on the product of parameter intervals, with uniform boundary
clearance, a positive lower bound on $|A-Y|$ at roots, and chord
directions in a prescribed angular interval of width less than $\pi$
with strict margin at the roots. Require these properties on an open
ball about the center, as holds by compactness if the separation and
direction margins hold on all roots in the limiting supports. This
version of the transfer works directly on the chains, omitting the
initial arc approximation in EP V §2. The proof only uses those
conditions on the chains. In particular at a member of $B$ no two
such tests with disjoint closed direction intervals modulo $\pi$ can
coexist on a common subsequence. Apply the first transfer on a small
relatively open patch of $B$, then the second on a smaller such patch
in the first chart ball.

Each $C_i$ is arc-free and misses every flat position. Thus for
$k=1,2,\ldots$ there are sequences $Y_{i,k,n}$ of paths going from
$u_i+o(1)$ to $v_i+o(1)$ inside the $1/k$-neighborhood of $C_i$, with
boundedly many genuine portions and shrinking joins for each fixed
$i,k$. Indeed use the finite stars in EP II §1 on a closed
neighborhood of $C_i$ missing $S_d$ for a fixed small scale
$d\ll1/k$. Within the stars meeting $C_i$ the two ends can be joined
by a chain since $C_i$ is connected. These choices can all be made on
the common sequence by the fixed compact trace family. The same
reasoning applies to every compact connected subset of any of the
arc-free continua under discussion.

For each $j,i,k$ and sufficiently late $n$, the midpoint test with
the closed path $A_{j,n}$ and the open path $Y_{i,k,n}$ has total
degree one for all $M\in B$. One may regard the domain as a cylinder.
The degree is the difference of winding parities at the reflections
of the two open ends, by the boundary formula.

#### Degrees on the loop records

For each closed loop sequence use the compact record space of EP III
§§2–3, using the membership coordinates for components of inverse
images of open subsets of the plane. Write $R_j$ for its compact
limit and $a(r)$ for the plane position of a record $r$. The space is
formed using one free ultrafilter in $n$. We need two features of
these records.

* At a fixed plane position the record fiber is totally disconnected.
* Every continuum of records with nonconstant position projects to a
  finite union of traces and in particular contains a nontrivial
  trace in its position image.

These hold also on the circle of loop parameters. For the second
assertion select in one component of the inverse image of a shrinking
neighborhood of the projection increasingly dense finite samples by
the membership coordinates, then trim a parameter interval or use the
entire circle, as in EP III §3. The number of genuine portions is
bounded.

For $E=C_i$ or $D$, the compact fiber
$$
           F_{j,M}(E)=\{r\in R_j:2M-a(r)\in E\}
$$
is therefore totally disconnected. A nontrivial connected component
with varying position would supply a trace in $2M-E$ and hence a
simple arc in $E$, by EP V §6. A component with constant position is
a point. In these compact Hausdorff spaces this gives a clopen basis.

Define a finitely additive mod-two weight on the clopen subsets of
$F_{j,M}(C_i)$ by taking intersection degrees first in the limit in
$n$, then in $k$ along a free ultrafilter. Define the weight on
$F_{j,M}(D)$ by the same limits and finally the limit in $i$, again
along a free ultrafilter. All ultrafilters are fixed once for all.
Denote the weights by $\mu^i_{j,M}$ and $\mu_{j,M}$ respectively.
They have total weight one.

For clarity, for a clopen subset choose an open neighborhood $O$ in
the ambient compact product of records with closure missing the rest
of that fiber and boundary disjoint from it. Take degree on the open
portion of the parameter cylinder where the actual loop record
belongs to $O$. The open-end clearances hold throughout. The boundary
of $O$ cannot support limiting roots in the indicated iterated limit
since at a limiting record the reflected position must be in $E$.
Thus boundary clearance is uniform on a member of the iterated
ultrafilter. Indeed if the norm of the midpoint test there tended to
zero along the iterated filter, compactness of the record product and
the inclusions of the $Y$ paths would give such a root. Excision
gives independence of the neighborhood and finite additivity. The
same clearance gives **local constancy**. For all sufficiently nearby
centers $M'$ use the same $O$, whose boundary still misses
$F_{j,M'}(E)$ by compactness. The weight in $O$ is unchanged by
straight center interpolation and the uniform clearance. Moreover for
each fixed $M,O$ as above for $D$, the weights in $O$ for $C_i$ agree
with that for $D$ on a member of the ultrafilter in $i$, since the
boundaries miss the former fibers for all late $i$.

The support of a weight on a fixed fiber is the closed set of points
for which every neighborhood contains a clopen subset of odd weight.
It is nonempty, and every clopen set of odd weight meets it, by
finite subcovers and clopen refinement. Any two clopen sets agreeing
on the support have equal weight. This also defines weights on clopen
subsets of the support by clopen extension.

#### Localizing an intersection

Fix $M\in B$, $i,j$, and a point of the support of $\mu^i_{j,M}$. Its
direction is the line through $M$ and its plane position. We can
realize ordinary tests in arbitrarily short open angular
neighborhoods of this direction, with a subsequence available
simultaneously for any prescribed finite number of such choices.

Indeed isolate an odd clopen piece near that record by $O$ as above,
with closure giving the required direction margin. We use ordinary
subintervals of the closed loop, as follows. The components of
$$
                  A_{j,n}^{-1}\big(N_\delta(2M-C_i)\big)
$$
have arbitrarily small diameter of their position images by choosing
$\delta>0$ sufficiently small and $n$ sufficiently large. If not,
take limits along $\delta\downarrow0$ of closed subpassages with
positive limiting diameter. This puts a nontrivial trace in $2M-C_i$,
impossible. In particular these components are proper arcs of the
parameter circle for such choices. On such a component the
oscillations of any fixed finite collection of record coordinates can
also be made arbitrarily small. For a membership coordinate the only
new issue is a change of selected component status. If the passage
stays in the defining open set, that status is constant. Otherwise
the distance weight is uniformly small.

Choose disjoint compact neighborhoods of the two clopen parts of
$F_{j,M}(C_i)$ inside $O$ and outside its closure respectively, with
interiors still covering the fiber. They are separated on finitely
many coordinates. All actual roots have loop records in those
interiors on a member of the iterated filter, by compactness. Choose
$\delta$ as above so no component can account for both classes of
roots. Take $k$ sufficiently large with $1/k<\delta/4$ for which all
degree assertions hold on a member of the filter in $n$. The ends of
every component are clear from roots by the $\delta$ threshold,
uniformly. Only finitely many components meet actual roots for each
$n$, by compactness of the root set and the open covering. Thus by
degree additivity there is a component with odd degree in the
indicated class. On its closed interval and the whole $Y_{i,k,n}$
path we have the required ordinary test. All roots have the
stipulated direction at $M$ by the neighborhood choices. If needed
choose $O$ with small position diameter and take $\delta$ even
smaller so the whole selected loop portion is in a small position
neighborhood giving that direction at all nearby roots as well. The
positive distance from $M$ to the two loop bands gives separation.
These choices work on a member of the common filter in $n$.
Restricting to an ordinary subsequence stabilizes the finitely many
limiting ends and supports. The selected loop portion still uses
boundedly many genuine pieces with joins at the original list of
positions.

It follows by the two-test obstruction that **all** support
directions of all the $\mu^i_{j,M}$ give a single unoriented line
$L_M$ through $M$. At this same center any other ordinary test
available throughout the sequence must have this direction in its
closed range, by considering arbitrarily short intervals about the
support direction. The direction of $L_M$ is continuous in $M$ on
$B$. Indeed the preceding test for an arbitrarily short interval
persists in an open neighborhood of $M$, on the chosen member of the
common filter, so every support direction for a nearby center must
belong to its closed range too.

In particular every point of the support of $\mu_{j,M}$ has position
on $L_M$. More strongly, its position $X$ is an accumulation point of
other positions of $K$ on $L_M$ for that **fixed** $M$. In every
neighborhood of the record choose an odd clopen piece, then use a
support point in its isolating neighborhood for each of infinitely
many $\mu^i_{j,M}$. The positions so obtained are distinct since
their reflections in $M$ belong to pairwise disjoint $C_i$.

### A5. Retaining tangents under connected continuation

Shrink to a nontrivial subcontinuum $B$ if necessary and choose
coordinates such that the lines $L_M$ have slopes $s(M)$ in $(-1,1)$.
These slopes are continuous on $B$. All previous conclusions hold on
this restriction.

The supports of the weights need not vary upper semicontinuously with
$M$. We retain extra records before taking their closure. Consider a
free Lipschitz graph near a point $X$ at which its parametrization in
graph coordinates is differentiable. If $X$ is the position of a
support record at $M$, its tangent line is parallel to $L_M$ by the
fixed-center accumulation just proved. We describe how to keep this
property in the needed form.

For every such graph and interior $X$, use every open interval $J$ of
slopes whose closure avoids that tangent direction, and a nonnegative
continuous weight $w(s)$ positive on $J$ and zero outside $J$. Use a
disk about $X$ so small that $K$ there lies in this graph and that
any secant between two graph points strictly on opposite sides of $X$
in graph parameter has direction outside $\overline J$. The same
exclusion holds for secants from $X$ itself. These statements follow
by differentiability at $X$, since the lengths of the two parameter
increments on opposite sides add to the parameter difference. Choose
a nonnegative continuous cutoff $\rho$ of position supported strictly
inside the disk and equal to one on a smaller disk. We can take it to
be one on any prescribed compact inner set by suitable choice,
although only positivity near $X$ is needed.

Append to every support record $r$ of $\mu_{j,M}$ the coordinate
$$
       w(s(M))\,\rho(a(r))\,
               1_{\{a(r)\text{ on the later side of }X\}} .      \tag{1}
$$
Use the graph abscissa to define the two sides. The value away from
the disk is zero. There is no ambiguity at $X$ for support points,
since there $w$ vanishes. Use all these coordinates at once in a
compact product, with bounded weights. In this product and with the
center retained take the closure $T_j$ of the lifted supports over
$M\in B$. Every point over $M$ projects to $F_{j,M}(D)$ and its
position is on $L_M$. For a fixed $M$ the support itself is compact
and lifts continuously since (1) is continuous there. The fiber of
$T_j$ is totally disconnected, because it projects to a totally
disconnected space and over each fixed record each additional
coordinate has at most two possible values. Take the weight of any
clopen subset of this fiber by its intersection with the lifted
support.

**Claim.** The new weights have the same local constancy property. If
a clopen part of a fiber at $M$ is isolated by an open neighborhood
with boundary missing the fiber, its weight computed by the same
neighborhood is unchanged for every sufficiently nearby $M'$.

Take the closure of $T_j$ throughout as above. Divide the compact
fiber at $M$ into its two clopen parts using the isolating
neighborhood. They have disjoint ambient open neighborhoods, one
strictly inside that isolating neighborhood and the other outside its
closure. These open neighborhoods may be taken to use only finitely
many of the added coordinates, by finite subcovers. All fibers over
nearby $M'$ remain in the two neighborhoods by compactness.

Work on the entire original totally disconnected fiber
$F=F_{j,M}(D)$, including any points off $L_M$. For each original
record $r\in F$ consider the possible limiting vectors of these
finitely many added coordinates in the closure of the lifts over
$(M,r)$. If none exist, a neighborhood of $(M,r)$ misses all the
lifts. If all coordinates are continuous at $(M,r)$, the vector is
unique, so nearby lifts all lie in the same one of the two
neighborhoods. The only other case relevant to lifts is
$$
             a(r)=X,\qquad w(s(M))>0
$$
for one or more of the finitely many tests at that position. This
record is outside the support at $M$. In a sufficiently small
neighborhood of it, for each nearby **fixed** $M'$ all lifted support
positions lie strictly on just one graph side of $X$ for each
exceptional test, if any positions occur. Indeed a support position
exactly at $X$ is excluded by the tangent constraint, and two
positions on opposite sides would give a secant on $L_{M'}$ excluded
by the choice of the disk. Thus for each $M'$ all those lifts are on
a single side of the two-neighborhood partition. To spell out the
uniformity, otherwise take two lifts for the same $M'$ approaching
$(M,r)$ with $M'\to M$, in opposite neighborhoods. Use compactness,
or convergent subnets, and the common side property. The limiting
vectors agree in every one of the finitely many coordinates, and they
agree in the original data. They could not belong to the two
different neighborhoods that together cover the limiting fiber.

Now take a finite clopen refinement on $F$ of these neighborhoods of
the original records, taking the exceptional ones disjoint from the
support at $M$. Isolate its pieces by disjoint open sets in the
original product with boundaries clear of $F$. The same conclusions
hold there for nearby centers by choosing the neighborhoods small
enough before refining. Each ordinary piece has unchanged weight and
is assigned to the same part of the partition. Each exceptional piece
has unchanged total weight zero and, at any nearby center, all its
support assigned to only one part, so contributes zero regardless of
which. This proves the claim.

Consider the compact product over common centers
$$
                    T=\{(M,r_1,r_2):(M,r_j)\in T_j\}.
$$
It has total weight one on each fiber and locally constant weights on
isolating neighborhoods of clopen parts of a fiber. Indeed take the
product weights by finite clopen rectangle refinements, possible by
the clopen bases on the two compact fibers. Disjoint isolating
neighborhoods of these finite partitions suffice also at all nearby
centers by compactness and the claim.

Some connected component $H$ of $T$ projects onto all of $B$.
Otherwise each component has a clopen neighborhood missing some
center fiber, by equality of components and quasicomponents and
compactness. Finitely many of the neighborhoods cover $T$, and a
finite clopen refinement gives pieces each missing a fiber. The
weight of each piece is locally constant on $B$, hence constant,
hence zero, contrary to total weight one.

#### What the extra coordinates imply

Write $X_j=a(r_j)$ for the two positions. On every subcontinuum $H'$
of $H$ they still satisfy
$$
                X_j\in L_M,\qquad Y_j=2M-X_j\in D .
$$
Every subcontinuum with more than one point has varying $M$, by total
disconnectedness of the fibers. A nonconstant $X_j$ projection
contains a nontrivial trace by the original records.

Suppose the projection of $X_j$ on $H'$ lies in one free Lipschitz
graph patch and varies. Then every tangent at a differentiability
point interior to the projected graph interval has slope in the
compact interval $s(H')$ of slopes on $H'$. Otherwise choose $J$
enclosing this compact interval and with closure avoiding that
tangent. In a neighborhood of the tangent position the coordinate
(1), divided by the positive weights, separates the two sides
continuously, even on the closure. More explicitly, on $H'$ use the
ordinary graph-side bit away from $X$ and at $X$ use (1) divided by
its positive weights. The two formulas agree near $X$ off it and the
resulting bit is continuous with values in $\{0,1\}$. Both values
occur because the graph interval has $X$ interior. This is impossible
by connectedness.

### A6. Straight positions and the final estimate

No nontrivial subcontinuum $H'$ of $H$ can have one of its position
projections in the interior of a straight interval of $K$, even if
the projection itself is constant there. For this argument use
separate coordinates making that interval horizontal at height zero,
and write $X,Y=2M-X$ for the positions in this slot.

Restrict to a smaller nontrivial subcontinuum so that $2x_M-x_{Y'}$
is strictly inside the interval with slack for **all** $M$ and $Y'$
from the two projections. This is possible by continuity and boundary
bumping, as are the analogous small restrictions below. For clarity,
one can take the component of the inverse image of a small closed
ball in plane data through any specified tuple. It reaches the sphere
provided the full data extend beyond the ball. The projected centers
form a nontrivial continuum without arcs, so their heights vary.
Since
$$
                              y_Y=2y_M ,
$$
the $Y$ projection $E\subset D$ is also nontrivial. It is arc-free.

There are two disjoint small windows of $E$, separated in abscissa,
with subcontinua in both strictly crossing one common height $t\ne0$.
Indeed the horizontal gap and one-sided arch in A1, part 2, give two
such crossings at any sufficiently close level on the arch side. The
windows can be taken arbitrarily close to their two distinct contact
positions. Fix these windows disjoint even after a small enlargement.
Take a center $M$ in the center projection with $2y_M=t$.

For each crossing use the arc-free finite-chain approximation in A4
to connect a position strictly below $t$ to one strictly above,
keeping the path close enough to the given crossing continuum.
Against a traversal of the horizontal interval this gives odd degree
for the midpoint equation at $M$. The horizontal equation has strict
opposite signs at the traversal ends and the vertical equation has
strict opposite signs at the crossing ends, uniformly as
$n\to\infty$. A finite chain of genuine traversals of the horizontal
interval suffices, including the case of flat intervals. Every root
has its first position arbitrarily close to height zero and the
opposite position close to height $t$, with abscissas in the two
separated windows respectively for the two tests.

For explicit direction separation choose the windows first with
disjoint compact abscissa ranges. At the chosen nonzero $t$ the two
closed ranges of directions from $M$ to the corresponding horizontal
targets are disjoint modulo $\pi$, since $M$ is off that line. By
shrinking the path approximation errors, their strict separation
holds at all roots. Thus the two tests contradict A4. This proves the
assertion about straight positions.

Now take any sufficiently small nontrivial subcontinuum of $H$. If
the first position projection moves, it contains a nontrivial trace
by A5. For a nonstraight trace there is a free Lipschitz graph
interval by EP Theorem 2. For a straight trace with a free
subinterval use that subinterval. For a straight trace with no free
subinterval choose an interior position. It is flat, so taking a
small nontrivial subcontinuum through a tuple with that position
confines the position projection to the line within the original
interval. This is the excluded case. Thus after a further nontrivial
restriction the first projection is constant or lies in a free graph
patch. Repeat with the second projection, keeping the first
restriction. Both cannot be constant, as the centers would be
confined to the line through the two distinct positions. By further
restriction choose the lengths of the projected graph intervals as
small as desired, since the patch parametrizations are Lipschitz. For
a constant projection use length zero.

Return to the original coordinates with slopes $s(M)$ in $(-1,1)$.
Write $H'$ for the last subcontinuum, $h=\operatorname{osc}_{H'}s$,
and $\ell_j$ for the lengths of its position intervals. For any two
tuples in $H'$ use primes for the second tuple and write
$X_j=(x_j,y_j)$. By A5, at almost every graph parameter the tangent
slope belongs to $s(H')$. Hence absolute continuity gives, for each
$\sigma\in s(H')$,
$$
                    |(y_j-y'_j)-\sigma(x_j-x'_j)|
                              \le h\,\ell_j .
$$
This uses graph coordinates in any direction, since one integrates
$|dy-\sigma\,dx|\le h|dx|$ and the variation of $x$ is at most the
arc length. Subtract the two estimates with $\sigma=s(M')$. Both
contact pairs are on their respective common lines, giving
$$
                 |s(M)-s(M')|\,|x_1-x_2|
                        \le h(\ell_1+\ell_2).
$$
The left abscissa separation has a fixed positive lower bound by the
two disjoint radial bands and the slope bound. Take the lengths
smaller in sum than this bound and take the supremum on the left. We
get $h=0$. The preceding single-position estimates then fix the
intercept as well. Every center on $H'$ lies on this one line,
contrary to its projection being a nontrivial arc-free continuum.
This excludes every nontrivial arc-free continuum in $K$.

The only substitute for genuine passages in the argument of EP VII is
a countability observation about level crossings.

### A7. Regular levels for arbitrary continua

For a fixed direction, say horizontal, there is a countable
exceptional set of levels with the following property. If a
nonexceptional level $h$ is strictly between the extreme heights of
**any** compact continuum $E\subset K$, some position $Y=(a,h)\in E$
admits genuine crossings of $h$ in arbitrarily small neighborhoods.
The crossings need not lie in $E$.

First exclude the heights of all nontrivial horizontal intervals of
$K$, using Theorem 2 and EP I §1. Also exclude the heights of the
endpoints of a finite covering by genuine straight intervals of each
maximal nontrivial geometric straight interval of $K$, using Theorem
5. This is still a countable list. There are only countably many
supporting lines by EP III §1 and Theorem 2, and on each line
countably many maximal intervals.

For each plane disk with rational data and pair of rational heights
$p<q$, check whether a finite chain of traces contained in that disk
can join a position below $p$ to one above $q$. If possible choose
one such chain and one meeting position at each change of trace.
Exclude the heights of those finitely many joining positions, over
the entire countable list.

Suppose now that $h$ is not excluded. Take connected crossings of
shrinking closed bands about $h$ in $E$. They exist by clopen
separation between the two levels, or by trimming polygonal paths in
shrinking neighborhoods of $E$ and taking limits. A subsequential
limit of the crossings is a single point $Y=(a,h)$, since a
nontrivial horizontal interval is impossible there.

If $Y$ is flat, it lies in a nontrivial straight interval by first
exit on the approximating curves inside its flat rectangle. This
interval is tilted and $Y$ is interior to a genuine straight interval
by the choice of exceptions. This gives the claimed crossings.
Otherwise in every prescribed small rational disk about $Y$, all
points of $K$ sufficiently close to $Y$ may be joined to one another
inside the disk by finite chains of traces. Indeed use the finite
stars of EP II §1 at a sufficiently small scale on a closed
neighborhood of $Y$ missing $S_d$, and retain the stars through $Y$.
There are points arbitrarily close to $Y$ on both strict sides of $h$
by the shrinking-band construction. Choose $p<h<q$ between two such
strict heights. The preselected chain for that disk and pair crosses
$h$, and some individual trace strictly crosses $h$ since no join is
at that height. This proves the claim.

### A8. The last height test

Suppose a nonstraight continuum $R\subset K$ contains no Lipschitz
graph arc free in $K$. Use the second choice in EP VII. Its pieces
are all subcontinua of $R$, by the polygonal construction there. We
check the six assumptions of the three-level lemma.

Every nontrivial subcontinuum contains a straight interval by A1–A6
and Theorem 4. The same holds in every relatively open part of it by
boundary bumping. Choose a horizontal interval after rotation. No
straight interval under consideration contains a free subinterval, so
its interiors of one-sided approaches are dense by Appendix S and EP
V §9. In particular its points are flat throughout, including at its
ends by EP I §7. This gives 1, 4 and 5 with the dense genuine
intervals of Theorem 2. Every horizontal interval of length at least
$\epsilon$ supplies a genuine trace of length at least $\epsilon/156$
by Theorem 5, so only finitely many heights are possible by EP I §1.
This gives 2, and Theorem 2 gives 3. Assumption 6 is A7.

The three-level lemma therefore implies that $R$ is straight after
all. This proves the free-arc assertion in Theorem 6.

<a id="translates"></a>

### A9. Only finitely many translates

**Theorem.** For any nonstraight plane continuum $T$ the set
$$
                         \{v:T+v\subset K\}
$$
is finite. In particular there are only finitely many centers of
point reflections sending a given nonstraight continuum into $K$.
There is no local connectedness hypothesis on either set. The
continuum must be fixed. Permitting an arbitrary nontrivial subarc
without straight pieces gives a countability conclusion by taking
rational inner intervals.

If the set were infinite, by compactness and translation we could
assume $T\subset K$ and
$$
                   T+v_j\subset K,\qquad 0\ne v_j\to0
$$
with the vectors distinct. By A8 some Lipschitz graph arc in $T$ is
free in $K$. At each interior differentiability point all
sufficiently small translates of that point belong locally to this
graph. Hence a limiting unit direction of the translations is
parallel to its tangent almost everywhere. By absolute continuity it
is a straight interval. Rotate it to horizontal. By freeness at any
interior position all late $v_j$ are **exactly** horizontal, say
$(d_j,0)$.

Use the localization lemma of EP VII §1 with every subcontinuum of
$T$ as a piece. Its assumptions 2 and 3 again follow from Theorems 5
and 2. For 1 take any horizontal interval in $T$ and any point of it,
even an end. All late translates of this interval overlap, so lie on
a single segment of $K$. The translated points are distinct. At least
one lies at a flat interior position of that segment, by Theorem 5.
Translating its missing levels back proves flatness **relative to
$T$** at the specified point. This is why only relative flatness was
required for localization.

Thus there are a genuine horizontal interval $I$ at zero and continua
$M,A\subset T$ as in EP VII (1). Choose $u>0$ strictly inside the
height range of $M$ with $u,2u$ both regular in A7, in particular
with no horizontal interval of $K$ at either level. Take
$m=(x,u)\in M$. At height $2u$ choose a position $(a,2u)$ in $A$
approached by connected crossings in $A$ of shrinking bands about
that height. These crossings have diameter tending to zero along a
subsequence, as in A7.

Fix one late nonzero shift $d_j$ with $2x-a-d_j$ still inside $I$.
Apply A7 to the small crossing continua and also to their translates
by this shift. We get genuine crossings of $2u$ arbitrarily close to
$(a,2u)$ and to $(a+d_j,2u)$, on the same original sequence. Pair
each with the genuine horizontal traversal in $I$ as in EP VII §2.
This gives two charts at $m$ as narrow as desired about the
directions
$$
                            (a-x,u),\qquad(a+d_j-x,u).
$$
They are distinct modulo $\pi$. In particular $K$ has finite length
in a neighborhood of $m$ by
[Continuation, §6](continuation.md#charts).

But inside that neighborhood take a nontrivial compact subcontinuum
through $m$ in $M$ by boundary bumping. Its height range has positive
length $b$ since there is no horizontal interval at $u$. All
sufficiently small translates in the sequence also lie inside the
neighborhood. Choose any $N$ distinct ones. At every height of this
range their union has at least $N$ points separated by the minimum
distance between the $N$ shift vectors, by translating a common
point. Projecting any cover by sets of smaller diameter to the height
axis and integrating the covering multiplicity gives total diameter
at least $Nb$. This contradicts finite length and proves the theorem.

### A10. All failures of hereditary local connectedness

For any continuum $X\subset K$ let $F_X$ be the union of all
nontrivial closed straight intervals in $X$ having **no** subinterval
free in $X$ itself. Thus the exception depends only on $X$. We
distinguish being connected in the small at a point, meaning the
existence of arbitrarily small connected neighborhoods there, from
the existence of a basis of connected open neighborhoods. Globally,
connectedness in the small at every point is equivalent to local
connectedness, since in that case every component of every open set
is open.

The following conclusions hold.

* Every nontrivial Hausdorff limit of pairwise disjoint subcontinua
  of $X$ is a straight interval contained in $F_X$.
* $F_X$ is exactly the set where $X$ fails to be connected in the
  small, and every one of its points belongs to such a nontrivial
  limit.
* For every subcontinuum $Y\subset X$ one has $F_Y\subset F_X$. Thus
  **local connectedness and hereditary local connectedness coincide**
  for each continuum in $K$.
* Collapsing the maximal intervals defining $F_X$ gives a
  hereditarily locally connected quotient. More generally the image
  of $X$ in the quotient collapsing those of $F_K$ is hereditarily
  locally connected.

For the first assertion let $C_i$ be the disjoint subcontinua with
limit $D$ of positive diameter. It cannot contain an arc free in $X$,
since then near an inner point each late $C_i$ must follow that arc
to the edge of a fixed small window by connectedness. More
explicitly, use an inner arc coordinate on a free patch with a
central closed subinterval and room on both sides, and take a
connected subset of $C_i$ from a position in the central subinterval
out to one of the two ends by boundary bumping. Infinitely many on
the same side would overlap. In particular $D$ has no Lipschitz graph
arc free in $K$, so it is straight by the theorem, giving the first
assertion.

Every interval used for $F_X$ has no subinterval free in $K$. All its
positions are therefore flat, including the ends. If $X$ had a
connected neighborhood at such a position confined to a flat
rectangle, the neighborhood would lie on that line. Then an inner
subinterval of the original interval would be free in $X$, a
contradiction. Conversely at any failure of connectedness in the
small take the disjoint components converging to a nontrivial
continuum through that point, as in A3. The first assertion puts the
whole limit in $F_X$. This proves the second, and the third follows
directly from the definition.

For the quotient, the maximal intervals for $F_X$ are disjoint and
define a closed equivalence relation by the same argument as in A3,
using free intervals in $X$ in that argument. The quotient is a
compact metric continuum with connected fibers. For disjoint
subcontinua of the quotient the preimages are disjoint subcontinua of
$X$, since a closed continuous map with connected fibers has
connected preimages of connected compact sets. Their diameters **in
the quotient** tend to zero. Otherwise a subsequential nontrivial
limit of the preimages projects onto a set of positive diameter,
impossible by the first assertion since the limit is collapsed. Thus
local connectedness cannot fail on any subcontinuum of the quotient,
by the disjoint components argument. Taking $X=K$ gives the general
image assertion as well.

For completeness, these maximal intervals come in at most countable
number on each $X$. Their lines support genuine traces by Theorem 2
and are countable by EP III §1. On each line the intervals have
disjoint interiors. Thus all failures of connectedness in the small
occur on a countable union of pairwise disjoint closed segments, all
of whose positions are flat in $K$.

<a id="segments"></a>

## Appendix S. Every line interval contains a straight trace

Work with a compact Hausdorff collapse limit $K$ and a fixed limiting family of all subpassages on a common subsequence, as in EP. We use Theorem 2 there, EP I §1, and the empty-interior theorem for local limits or the uniform holes corollary of [the limits note](limits.md). There is no protected disk assumption.

**Theorem.** Every nontrivial straight interval in $K$ contains a nontrivial straight trace.

The first ingredient is an oblique traversal at every sufficiently small scale, somewhere over each interval of that scale. The second is that, if the theorem fails, arbitrarily small genuine rises occur near every point of a smaller open interval. Two separated horizontal traces at nearly the same positive level would then produce a rhombus. In their absence the free-arc theorem gives simultaneous differentiable crossings on twenty rises. Two such crossings and the oblique traversal again produce a rhombus.

### 1. Oblique traversals

Put the reference interval on $y=0$. Use any fixed real $\lambda$ and the coordinates
$$
                         u=x-\lambda y,\qquad y=y.
$$
For any closed inner interval $J$ there is an $m>0$ such that, for every sufficiently small $\eta>0$ and every interval $I\subset J$ of length $\eta$, some $u_*\in I$ has a genuine traversal
$$
                  u_* -m\eta\ \longrightarrow\ u_*+m\eta,
                    \qquad |y|\le\eta/10                      \tag{1}
$$
in the limiting sense. Trim to those two walls as usual. All slopes, including the value of $\lambda$, are fixed before taking $\eta$ small.

Indeed, if this failed with $m\to0$, translate and rescale $I$ to $[0,1]$ in the indicated coordinates. Pass to a Hausdorff limit of the normalized sets in a larger closed rectangle. This limit has empty interior by uniform porosity, which persists under similarities, the fixed linear change of coordinates and local Hausdorff convergence. Alternatively pull back through the fixed shear and use the empty-interior theorem for local limits by diagonal approximation.

For each $s\in(0,1)$ start near $(s,0)$ on the original paths in the limiting sense for each fixed normalized example. Follow to first exit from
$$
             [s-4m,s+4m]\times[-1/10,1/10] .
$$
An exit over either end of the abscissa interval gives (1) about $s\pm 2m$ in normalized coordinates, impossible for sufficiently small $m$. The full curve reaches outside the rectangle since it approximates the reference interval. Thus a trace reaches height $1/10$ or $-1/10$ there. Taking limits yields a vertical interval at $s$ from zero to one of these heights. The two closed sets of positions admitting the upper and lower intervals cover $(0,1)$, giving interior by Baire. This proves (1).

### 2. Rises and the coordinate equations

Suppose an open interval on the axis contains no nontrivial straight trace. For each sign consider the set of points of the interval for which every neighborhood contains a trace meeting the axis and reaching strictly to that side. These two sets are relatively closed and cover the interval. Indeed first exit from an arbitrarily small ball centered on the interval gives a trace through its center which cannot stay horizontal. Thus, after reflection if needed, some open subinterval $J$ has the positive property throughout. In particular, in any open abscissa window in $J$ there is a genuine rise from the axis to a positive height in that window. Trim on the approximants as necessary. All sufficiently small positive levels are strictly crossed in the limiting sense.

Choose twenty-one disjoint ordered closed abscissa windows $I_j$ with positive distances between them, all in a short inner interval of $J$, so every $2X-Z$ for $X,Z$ in their union is strictly in $J$ with uniform margin. In each window choose a rise and then choose a common $b>0$ so each rise strictly crosses all heights in $(0,b)$. We may make $b$ as small as necessary depending on the windows. When applying §1 later use a compact subinterval of $J$ containing all the indicated abscissas with slack.

We use opposite pairs $A,P$ and $B,C$, with $A,B$ in distinct windows. For $x_A\ne x_B$ set
$$
 Q_*=\operatorname{sgn}(x_A-x_B)
       \sqrt{(x_A-x_B)^2+(y_A-y_B)^2-(y_A-y_C)^2}.
$$
All uses will be at small heights compared to the window separation, so the root is positive before multiplying by its sign. The three equations are
$$
   y_A+y_P=y_B+y_C,\qquad x_P=x_B+Q_*,\qquad x_C=x_A+Q_*.       \tag{2}
$$
These give the common midpoint and $|A-B|=|A-C|$. With both diagonals nonzero this is a rhombus. Our solutions have both diagonals bounded below by fixed positive vertical gaps.

At fixed heights the map from $(x_A,x_B)$ to the two right sides in the horizontal equations has determinant $-1$. In fact with $r=(x_A-x_B)/Q_*>0$ its matrix is
$$
                         \begin{pmatrix}r&1-r\\1+r&-r\end{pmatrix}.
                                                                    \tag{3}
$$
In particular each target is strictly increasing in $x_A$.

### 3. One horizontal row excludes the others

Suppose a nontrivial horizontal trace in one of the windows occurs at height $t\in(0,b)$. In each other window there is an open interval of heights about $t$ carrying no nontrivial horizontal trace confined to that window.

Otherwise take $A$ on the fixed horizontal trace in the first window and $B$ on nontrivial horizontal traces in the second at heights $t_n\to t$, possibly equal to $t$. Choose abscissas $z_n$ strictly interior to the $B$ intervals and pass to $z_n\to z$. Write $\Delta_n=t_n-t$. After restriction to one sign, prescribe the higher of the two remaining contacts to be $P$ if $\Delta_n\ge0$ and $C$ otherwise. Call it $U$ and call the other $V$, with the heights to be
$$
                        y_U=|\Delta_n|+w,\qquad y_V=w .
$$
The choice gives the first equation of (2) for every $w$.

At the limiting heights $t,t,0,0$, with $x_B=z$, let $x_A$ vary in the interior of its fixed trace interval. By (3) the abscissa target for $U$ covers a nontrivial interval. Choose a smaller open window with closure strictly inside it. By continuity that closure remains in the target range at heights $t,t_n,|\Delta_n|,0$ in the corresponding slots with $x_B=z_n$ for all large $n$. Both targets stay inside $J$ by the choice of the windows and small $b$.

Choose a genuine rise in this smaller $U$ window, reaching a fixed positive height. Now fix $n$ sufficiently large so $|\Delta_n|$ is strictly below that height and less than $t/4$. Choose $w_l\downarrow0$ so the levels $|\Delta_n|+w_l$ carry no nontrivial horizontal trace. Only countably many levels are excluded by EP I §1. At each such level the rise supplies arbitrarily small genuine crossings about some $U_l$ at that level. Indeed trim actual crossings in bands shrinking to the given level and take limits. Every resulting horizontal trace is a singleton. Pass to $U_l\to U_0$.

At $w=0$ we can now solve the abscissa equation for $U_0$ with $x_A$ strictly interior, $x_B=z_n$. Let $V_0$ be the resulting other contact on the axis. Both horizontal targets are now prescribed, and (3) gives nonzero degree and boundary clearance for the two horizontal equations on a sufficiently small rectangle strictly inside the $A,B$ intervals. This persists for $U,V$ sufficiently close to $U_0,V_0$, including arbitrary heights near their prescribed values.

Choose a second rise in an abscissa window about $V_0$ so small as to preserve this clearance, and then take $l$ so large that it reaches height $w_l$ and $U_l$ is sufficiently close to $U_0$. Fix $V$ at such a position in the limiting sense. Vary $U$ on a sufficiently small crossing at $U_l$. The height equation has strict opposite signs at its ends. The horizontal equations retain degree by interpolating their $U,V$ data to $U_0,V_0$ while leaving the height equation unchanged. On the reference traces, the height equation does not depend on the two horizontal parameters. Thus we have a product of the two-dimensional degree and a height crossing. Genuine traversals on the two horizontal traces preserve the degree even with backtracking, by interpolation of their abscissas to linear traversals fixing ends. Plane errors tend to zero on late polygons. The resulting root has both diagonals bounded below by positive vertical gaps, a contradiction. The small horizontal interval for $B$ need not have a length bound uniform in $n$.

Consequently there are twenty windows and a common nonempty open interval of heights in $(0,b)$ with no nontrivial horizontal trace confined to any of those windows at these heights. If even one horizontal row occurs, discard its window and use the finite intersection of the neighborhoods just obtained. Otherwise choose any twenty windows.

### 4. Simultaneous differentiable crossings

In any smaller open height band in the common interval and in any one of the twenty windows, we can find a genuine simple arc trace which is a Lipschitz graph in some direction and has nonconstant height. Indeed trim the rise to a nontrivial crossing in the band. If its limiting trace is straight, use it. Otherwise apply EP Theorem 2 to get a free Lipschitz graph arc in that trace. First exit inside a small free neighborhood of an interior point gives a nontrivial restricted subarc which is itself a trace. It cannot be horizontal.

Choose such arcs successively in the twenty windows, each time restricting the available height interval to lie strictly inside the range of the new arc. Thus a nonempty open interval lies strictly inside all twenty ranges. For almost every height $t$ there, each arc has an interior point where its Lipschitz parametrization is differentiable with nonzero vertical derivative. Indeed the height function sends the null set of nondifferentiability points to a null set, and its derivative-zero set to a null set by the one-dimensional area formula. Omit the finite set of endpoint heights as well.

Fix such a $t$ and one such point $(X_j,t)$ in each window. Translate and scale the corresponding parameter, allowing reversal, so the point at parameter $s$ on this arc has the expansion
$$
             (X_j+\alpha_j s,\ t+s)+o(|s|),\qquad s\to0 .       \tag{4}
$$
There is no bound assumed on any of the real numbers $\alpha_j$. Every sufficiently short subinterval in these parameters has genuine traversals. Extend the simple arc parameter continuously to the plane, trim the approximating paths at the desired two parameter levels, and use uniform proximity to the arc at that parameter. Backtracking has no effect on strict endpoint signs.

### 5. A pair with two moving horizontal targets

For $j<k$ write $X=X_j$, $Z=X_k$, $\alpha=\alpha_j$, $\beta=\alpha_k$ and
$$
     D=X-Z,\quad Q=\operatorname{sgn}(D)\sqrt{D^2-t^2},
                 \quad p=Z+Q,\quad c=X+Q .
$$
At the two chosen positions for $A,B$ and with $P,C$ on the axis, the horizontal targets in (2) are $p,c$. Denote their first derivatives when moving the two parameters in (4) by equal increments by $p',c'$. We claim that for some pair
$$
                              p'c'\ne0.                       \tag{5}
$$
This holds provided $b$ was chosen sufficiently small depending only on the fixed separated windows.

To prove this color every failing pair by one of its vanishing derivatives. Put $u_i=\alpha_i/t$ and
$$
         g_{jk}=\sqrt{1-t^2/(X_j-X_k)^2},\qquad v_{jk}=1/(X_j-X_k).
$$
Differentiation gives $Q'=(D(\alpha-\beta)-t)/Q$, so the two color equations are respectively
$$
       u_j+(g_{jk}-1)u_k=v_{jk},\qquad
       (1+g_{jk})u_j-u_k=v_{jk}.                              \tag{6}
$$
If all pairs failed for arbitrarily small $t>0$, take a sequence with $t\downarrow0$ and convergent $X_i$. The limits are still strictly ordered. By the elementary Ramsey bound $R(4,4)\le\binom{6}{3}=20$ there is a monochromatic set of four indices, which can be fixed on a subsequence. Relabel them $1,2,3,4$.

For the first color put $a_{jk}=g_{jk}-1$. On a triple $i<j<k$ the equations give
$$
       (a_{ik}+a_{ij}a_{jk})u_k=v_{ik}+a_{ij}v_{jk}-v_{ij}.
$$
Each $a_{jk}/t^2$ tends to a strictly negative finite number. The right side has nonzero limit. Thus $u_k$ is unbounded of order $t^{-2}$ while $u_j=v_{jk}-a_{jk}u_k$ remains bounded. The triples $1,2,3$ and $2,3,4$ give opposite conclusions for $u_3$.

For the second color the first three equations on $1,2,3$ have invertible limiting matrix, since $2u_1-u_2=2u_1-u_3=2u_2-u_3=0$ implies all three vanish. Thus the first three unknowns and then $u_4$ are bounded. In the limit the left sides $2u_j-u_k$ for rows $1,2$ and columns $3,4$ have zero mixed difference. The right sides cannot, since $1/(x-y)$ has mixed second derivative of fixed nonzero sign on the rectangle. This proves (5).

### 6. An oblique traversal completes the rhombus

Take the pair in (5). For varying parameters $s_A,s_B$ in (4), with $C$ on the axis, the horizontal targets $x_B+Q_*$ and $x_A+Q_*$ in (2) have expansions
$$
    p+P_A s_A+P_B s_B+o(|s_A|+|s_B|),\qquad
    c+C_A s_A+C_B s_B+o(|s_A|+|s_B|).
$$
In particular $P_A+P_B=p'$ and $C_A+C_B=c'$. Put
$$
                \lambda=\frac{P_B C_A-P_A C_B}{c'} .
$$
Use (1) for this fixed $\lambda$ at a sufficiently small scale $\eta$ with $I$ centered at $p$. Let $u_*$ be a good abscissa there and set
$$
         \tau=(u_*-p)/p',\qquad C=(c+c'\tau,0).
$$
Here $\tau=O(\eta)$ by (5), so $C$ is on the original axis interval. Keep it fixed in the limiting sense. Use $P$ on (1), and use $A,B$ on the two arc traversals with
$$
      s_A=\tau+a,\qquad s_B=\tau+d,\qquad
                    -H\eta\le a,d\le H\eta ,
$$
where $H>1+(|C_A|+|C_B|)/|c'|$ is fixed. These intervals stay interior to the arcs.

Writing $w=y_P$, the three equations (2) in a convenient order and with a choice of signs are, up to uniform errors $o(\eta)$,
$$
            a-d+w=0,\qquad C_A a+C_B d=0,\qquad
               x_P-u_*-P_A a-P_B d=0 .
$$
A fixed invertible linear change on the three tests therefore gives, still up to $o(\eta)$,
$$
        a+\frac{C_B}{c'}w=0,\qquad
        d-\frac{C_A}{c'}w=0,\qquad
        x_P-\lambda w-u_*=0 .
$$
The first two have strict opposite signs on the respective parameter ends by $|w|\le\eta/10$. The last has opposite signs with margin $m\eta$ at the two oblique ends. First take $\eta$ small enough for all the stated errors, then use actual traversals on sufficiently late common polygons. The face signs persist and give a zero. In (2) the limiting vertical gaps of the two diagonals are at least $t/2$ by small $\eta$. This is a positive-area contradiction and proves the theorem.

### Consequences

If a straight interval of $K$ contains no free subinterval, then the interiors of intervals approached strictly from one side are dense in it. Indeed every smaller open interval contains a straight trace by the theorem and one can apply EP V §9 to that trace. By EP I §7 the entire original interval is flat, including its ends.

Thus if a simple arc in $K$ containing any straight interval has no free Lipschitz subarc, it is itself straight. At an interior parameter endpoint of a maximal straight portion, flatness confines the simple arc locally to the same line, forcing straight continuation by injectivity.

<a id="straight-cuts"></a>
### 7. An absolute bound for the exceptional positions

In fact Theorem 2 can be strengthened from one trace per open
interval to a uniform bound on the number of passages needed.

**Theorem 5.** In any nontrivial straight segment of a compact
collapse limit, at most **155** interior points fail to be
interior to a straight trace along it. There is a set of at
most **77** interior abscissas meeting the projected interval
of every trace confined over the open segment that touches
it and also leaves the line. Off this set all interior
points are flat in the direction of the segment. The closed
segment is a concatenation of at most **156** straight traces.
Where $K$ is locally connected, a flat interior point has
a neighborhood in which $K$ consists just of the line.

The two counts concern different phenomena. Even with the
first property everywhere, neighboring branches could in
principle approach a straight trace. Flatness gives an exact
restriction on connected sets near the segment, including
cases in which whole other passages accumulate on it.
We make no optimality claim about the bounds.

Normalize the segment to $[0,1]$ on the horizontal axis.
Let $O$ be the open set in $(0,1)$ covered by interiors of
straight traces, allowing trimming. Write $S=(0,1)\setminus O$.
By Theorem 2 this is relatively closed and nowhere dense.

Call an abscissa an upper departure if every open vertical
strip about it contains a trace meeting the axis and having
a point of strictly positive height. The height is allowed
to depend on the strip. Define lower departures likewise.
The two sets are relatively closed. We use the following
two observations.

* A window strictly containing two different points of $S$
  contains a departure passage of one of the two signs.
  Start at an actual position tending to an axis point
  strictly between them and stop at first exit from a
  smaller closed rectangle with walls beyond both points.
  Use a small rectangle in the window which cannot contain
  the full original curve. A horizontal limiting trace
  to a wall would put one of the two points in $O$.
* Off the union of the two departure sets, every interior
  point is flat. This follows from EP I §5 and the wall
  argument of EP V §9. In a small strip with neither kind
  of departure passage, if off-axis points approach, take
  a subsequence from one side.
  Follow actual paths from them to a fixed strip wall,
  first fixing the starting point and taking a limiting
  trace. These traces stay strictly on the chosen side
  and converge uniformly in height to zero, by the two
  exclusions and compactness. Thus there is an approached
  interval with the point in its open triple. If there is
  no approach, flatness is immediate. At a flat point a
  connected neighborhood inside the flat rectangle must
  stay on the line by EP I §5.

#### Two usable reflections

We first show that $S$ is countable. Otherwise let $E$
be its condensation points, the positions of $(0,1)$ where
every neighborhood meets $S$ uncountably. Then $S\setminus E$
is countable by second countability, $E$ is relatively closed
and each neighborhood of each of its points meets $E$
uncountably. By the first observation and passage to a fixed
sign, each such point is an upper or a lower departure.
Restrict to an open interval meeting $E$ in which all members
of $E$ are upper departures, using Baire and reflection if
necessary.

There are two different such positions $p,q$ with
$$
                       2p-q,\ 2q-p\ \in O .                    \tag{7}
$$
Here is a gap argument. Take a complementary interval of $E$
with both endpoints in the chosen interval, and let $c$
be its right end. Use distances to the right of $c$, with
$0$ representing $c$, and put $D=E-c$. Choose $r>0$
less than the gap length and small enough that all positions
within $2r$ of $c$ stay in the chosen interval. If (7)
were impossible, we would have
$$
         x,y\in D,\qquad 0\le 2y<x<r
                      \quad\Longrightarrow\quad 2x-y\in D .
$$
Indeed $2y-x$ is in the gap in translated coordinates.
For fixed $y$ approximate $x$ by members of $D$ avoiding
the countably many positions which put either output in
$(S\setminus E)-c$. The second output is then forced into
$D$, and we use closedness.

Take $s\downarrow0$ in $D$ with $s>0$. Two doublings put
$4s$ in $D$. Starting there iterate $x\mapsto 2x$ and
$x\mapsto 2x-s$ independently for $n$ steps, where
$r/2\le 4\cdot 2^n s<r$. All the inputs exceed $2s$
and all the resulting positions
$$
            4\cdot 2^n s-js,\qquad 0\le j<2^n
$$
belong to $D$. Passing to a subsequence on which the right
end converges to $R\ge r/2$ gives $[3R/4,R]\subset D$,
a contradiction to empty interior. This proves (7).

By openness choose three distinct upper departures, one
near $p$ and two near $q$, and short pairwise separated
closed windows about them. Say the single window is to
the left by reflection. For either pair consisting of the
left window and one right window, and **in both orders**,
all $2X-Z$ for $X$ in the first and $Z$ in the second
are strictly interior to one genuine straight trace
on the axis. We allow different traces for the different
ordered pairs. Choose upper rises in their windows as
in S §2, strictly crossing every height $t\in(0,b)$
for some sufficiently small common $b$.

#### Excluding horizontal rows

For either such pair there is no nontrivial horizontal
trace in either window at any $t\in(0,b)$. Suppose one
exists. Use a longest such trace in the two closed windows
at this height for $A$, of length $w>0$. It exists by
compactness. Use the rise in the other window for $B$.
As we trim $B$ to bands $[t-\epsilon,t+\epsilon]$
and let $\epsilon\downarrow0$, a limiting horizontal
trace there has width at most $w$. This assertion holds
for the prescribed rise by trimming on the actual paths
before taking the limits.

Use (2) with $C$ moving on the genuine axis interval at
the reflected output. This time **hold $P$ fixed** on
the axis in the limiting sense.
At the limiting heights $t,t,0,0$ put
$$
         Q=\operatorname{sgn}(X-Z)\sqrt{(X-Z)^2-t^2}.
$$
The target $Z+Q$ for $x_P$ has derivative at least one
in $X$ and derivative of absolute value less than $1/4$
in $Z$, by (3) and small $b$. Choose $x_P$ to be
this target at the midpoints of the $A$ interval and
the limiting $B$ interval. It lies strictly in $(0,1)$.
At the two ends of the middle three quarters of the
$A$ interval the target strictly brackets $x_P$ for
every $Z$ in the limiting $B$ interval. The variation
from its midpoint costs at most $w/8$. The target for
$x_C$ is strictly bracketed by the ends of its genuine
traversal by (7) and small $b$.

Both comparisons persist for a sufficiently small fixed
band in the chosen sequence of trimmings of $B$. The
vertical equation has strict opposite signs at the two
$B$ ends. Thus on the actual traversals for $A,B,C$
the three face tests give a genuine rhombus, impossible
since the vertical diagonal gaps stay bounded below.
This proves the row exclusion.

#### Two partners give incompatible derivatives

By S §4 choose simultaneous differentiable rising or
falling crossings on three genuine Lipschitz graph traces,
with tangent vectors $(\alpha_i,1)$ at positions $(X_i,t)$,
indexed from the left. For either partner $j=2,3$, put
$$
            D=X_j-X_1,\quad u=\sqrt{D^2-t^2},\qquad
            u'=\frac{D(\alpha_j-\alpha_1)-t}{u}.
$$
Again hold $P$ fixed, and use $C$ on the genuine axis
traversal. If the derivative of the first horizontal
target in (2) along equal height increments were nonzero,
the three equations on $A,B,C$ would have invertible
derivative, impossible by the local degree test on those
genuine arcs. Indeed the height equation makes the two
increments equal and the other horizontal equation then
determines $x_C$.
The two choices of order give $P$ abscissas $X_1+u$
and $X_j-u$. Hence
$$
          \alpha_1+u'=\alpha_j-u'=0,\qquad
          \alpha_1=-\frac{t}{2D-u}.
$$
But $2D-\sqrt{D^2-t^2}$ is strictly increasing in $D$
in the indicated range. The two partners give different
values, a contradiction. This proves countability of $S$.

#### From countability to a uniform bound

We claim there cannot be twenty disjoint, positively
separated closed windows in the open left half of the
segment, each carrying an upper rise. The same holds by
reflection in each half and on either side.

Suppose there are twenty. Order them **from right to left**.
For each $j<k$, the target $2X_j-X_k$ is strictly interior
to the segment with a uniform margin. Choose $b>0$ small
as in S §§2,5 so that all rises strictly cross the band
$(0,b)$ and all the target bounds hold. Except for the
countably many heights carrying horizontal traces,
each rise gives an arbitrarily small genuine crossing
about some position $(X_j,t)$ at each common height
$t$ in this band. Indeed trim to shrinking bands and
take limits as in S §3.

For every pair $j<k$ at least one of the two numbers
$$
      X_k+\sqrt{(X_j-X_k)^2-t^2},\qquad
      X_j+\sqrt{(X_j-X_k)^2-t^2}                              \tag{8}
$$
belongs to $S$. Otherwise keep the upper position in
window $k$ fixed, cross its height on the rise in window
$j$, and use genuine straight crossings at both outputs.
The three strict signs of (2) again give a positive
rhombus. Only one arbitrarily small crossing at the
specified height in window $j$ is needed, selected
after the two genuine horizontal intervals are fixed.

There are only countably many ways to prescribe one such
output and its value in $S$ for each pair. Use a fixed
prescription, viewed as smooth equations in the twenty-one
variables $t,X_1,\ldots,X_{20}$ on an open neighborhood
of the indicated ranges. At any solution in these ranges
the common kernel of the differentials has **no** vector
with $\mathrm dt=1$. Indeed the components $\mathrm dX_j$
of such a vector would be the arbitrary slopes in S §5,
and at every pair one of the two derivatives would vanish.
This contradicts (5) for small enough $b$. The computation
there works in either horizontal order by reflection.

For clarity this differential assertion does not require
any regularity of the chosen $X_j$ as functions of height.
At each solution take a maximal linearly independent list
of the equation differentials. Where this list is independent
its equations alone cut out a smooth manifold. The solution
is a critical point of the height coordinate on this manifold,
since the tangent space at that point is the common kernel.
By Sard's theorem the critical values form a null set, also
meager by compact exhaustion of the critical locus. There
are only finitely many sublists for each prescription.
Thus the admissible heights in (8) form a meager set, which
cannot cover the band apart from the excluded countable set.
This proves the claim.

In each open half consider all closed abscissa intervals
contained in that half over which a trace meeting the axis
and leaving it can be confined. There are at most $38$
pairwise disjoint such intervals, or there would be twenty
disjoint windows carrying rises of one sign. Hence $38$
points suffice to hit all of them. For a finite list choose
the least right end, remove all intervals containing that
point, and repeat. The selected intervals with those right
ends are pairwise disjoint. Then use compactness in the
product of $38$ copies of the closed half for all the closed
incidence conditions, discarding any points on its boundary.

Use both point sets and add the midpoint. This gives the
claimed set of at most $77$ interior positions. The flatness
conclusion follows from the second observation at the start.
In each complementary open interval $(a,b)$ every trace
confined over that interval and meeting the axis is horizontal.
For any $x\in(a,b)$ start near $(x,0)$ and use first exit
to two inner walls bracketing $x$, including height bounds
if necessary. The trace must reach a wall on the line.
Taking the walls to $a,b$ and using closure of the trace
family shows that $[a,x]$ or $[x,b]$ is a trace. By closure
again, using the maximal reach from the left, the full
interval is the concatenation of at most two straight traces.
This proves the bounds $156$ and $155$.

The bounds on the number of traces, exceptional crossings and
positions needed to meet all departures also hold in the local
limits of T1. Use the meager exception for horizontal levels in
place of the countable exception and the local Lipschitz
traces there.

<a id="tangent-tests"></a>
## Appendix T. Strictly convex arcs

**Proposition.** In a compact collapse limit, every open part of a
strictly convex continuous graph contains a subarc free in $K$.
Neither genuine traversal of the given graph nor the existence of any
$C^1$ interval is assumed.

We prove this independently of §§7–8. There are two different sides
to consider. Approaches from below supply two incompatible directions
for midpoint tests. Above the graph, a point close to it completes
three graph positions to a rhombus. The resulting coordinates allow
three possible tangents to a genuine arc approaching from this side.
Two successive applications of a second rhombus test supply a whole
arc on which one of the coordinates is constant. A final test then
forces a genuine interval on the original graph.

### T1. Tangent tests

Use the polygonal convention of EP, with labeled endpoints on all
limiting passages. In every nonempty relatively open subset of a
nontrivial compact limit there is a Lipschitz graph arc which is
itself a trace. Take a short first-exit trace. If straight it
suffices. Otherwise take a further first exit inside a free Lipschitz
graph arc supplied by EP Theorem 2.

#### Local form of Theorem 2

Let Jordan polygons with maximum rhombus area tending to zero
converge locally to $K$, with no diameter bound. Stabilize the
compact families of subpath images in successively larger closed
balls by a diagonal subsequence. A bounded trace in a fixed ball may
be used along all sufficiently late indices of this subsequence.
Every nontrivial geometric segment in $K$ contains a nontrivial
straight trace.

The proof in Appendix S requires only the following two adjustments.

* In S §3 a dense set of regular heights suffices. In any bounded box
  the heights carrying a horizontal geometric interval form a meager
  set. Indeed take the countable union over rational abscissa pairs
  of the closed sets of heights carrying the corresponding interval.
  Each of these is nowhere dense by empty interior. This covers the
  horizontal traces as well.
* In S §4 we require only a Lipschitz simple arc *trace* inside any
  given bounded nonstraight trace. Freeness relative to the entire
  local limit is unnecessary. Approximate each realizing simple
  polygonal passage by a Jordan polygon following it and returning
  along a close parallel copy with small ends. Equivalently take the
  boundary of an arbitrarily thin simple polygonal neighborhood of
  the finite simple path with two sides following its parameter.
  Choose the thickness separately at each index so the Hausdorff
  errors and increases in maximal area tend to zero, by compactness
  at that index. These Jordan polygons have compact limit equal to
  the given trace. Apply EP Theorem 2 to this whole limit. In the
  interior of the resulting free Lipschitz graph arc, first exit on
  the *original* realizing paths in a ball where the trace consists
  just of the arc gives a nontrivial subarc which is a genuine trace.

The oblique traversal argument works without change by uniform
porosity of the local limit. All other passages and test positions in
that proof stay in a fixed bounded set. In particular every straight
line of a local limit has a dense open set covered by the relative
interiors of straight traces.

#### A moving differential test

Take a finite list of arcs in a local collapse limit, with
differentiable parametrizations at interior parameters taken to be
$0$. Let $z_j$ and $v_j\ne0$ be those positions and derivatives. They
need not give genuine passages. Suppose a $C^1$ map $\Phi$ from the
product of position planes to $\mathbb R^{n-1}$ vanishes at
$z=(z_1,\ldots,z_n)$ and the linear map
$$
            T(s)=D\Phi(z)[(s_1v_1,\ldots,s_nv_n)]
$$
has rank $n-1$ with kernel spanned by $w$ having every coordinate
nonzero.

Then there are genuine product degree tests for $\Phi=0$ arbitrarily
close to this configuration on a subsequence, fixing any one slot at
a position of the approximants. In particular, a rhombus of positive
area on four differentiable geometric arcs cannot have this rank and
kernel condition for the three usual equations. For the midpoint test
$A+P=2M$ the condition simply says the three tangent lines are
pairwise nonparallel. The resulting genuine charts can be centered at
positions on the original center arc itself.

To prove it take scales $h_i\downarrow0$ sufficiently slowly that the
relevant local approximation errors are $o(h_i)$ and the maximal
areas are $o(h_i^2)$. Take simultaneous local limits of the curves
translated by $-z_j$ and magnified by $1/h_i$ in the different slots.
Each limit contains its full line $\mathbb R v_j$ by
differentiability. Apply the local theorem, stabilizing the trace
families on a common subsequence. The set of real $\tau$ for which
$\tau w_j v_j$ is strictly interior to a genuine straight trace on
that line is open dense. Choose a common $\tau$ for all slots by
finite intersection.

Fix one of the slots on the original curves tending to $\tau w_j v_j$
in those rescaled coordinates. In the other slots take genuine
traversals of short closed intervals about $\tau w_k v_k$ on their
tangent lines in the scaled limits. The test divided by $h_i$
converges on these bounded products to the linear test, up to
arbitrary backtracking of each line parameter. Indeed the first order
expansion is uniform on bounded position sets. The linear test with
the one slot fixed has a unique interior zero and invertible matrix,
since the deleted coordinate of the kernel is nonzero. Traversal
degree or a linear change of the equations gives a genuine zero with
boundary clearance of order $h_i$.

For a midpoint test one may hold the center on its original geometric
arc at parameter $h_i\tau w_j$. To get a chart of fixed positive
radius on a tail of the original sequence, first select one
sufficiently small scale where the limiting tangent traversals have
the required accuracy and the corresponding subpath images on the
original curves have stabilized at that scale. The stabilization
argument below spells out the order of these limits.

The same argument allows $w_j=0$ in some slots if the corresponding
arcs are genuine simple arc traces. Fix a slot with nonzero
coordinate. For each stationary slot use the actual arc traversal on
a small scaled parameter interval about zero, taking the scales
sufficiently slowly that its positional errors are $o(h_i)$ by the
extended-parameter argument. The other slots still use the local
theorem. Invertibility after deleting the fixed slot is unchanged.

#### Stabilization at fixed scale

For the chart assertion, and whenever tests must persist on a tail
near a chosen configuration, first fix the limiting family of labeled
traces on the original sequence, recording both endpoints of each
subpassage. Use a diagonal of compact families in increasing closed
balls. In each blowup at scale $h_l$ select an original index $i(l)$
large enough that the Hausdorff distance of these families, including
endpoints, from their limiting families is less than $h_l^2$ in every
relevant ball, as well as satisfying the scale bounds above. Take the
local tangent limits along these indices.

After choosing the tangent traversals and a common $\tau$, fix one
sufficiently large $l$. The tangent subpassages in this row pull back
to labeled subpassages inside the chosen original balls, and are
within $h_l^2$ of labeled traces of those balls. Thus these same
positions and endpoint approximations, with errors $o(h_l)$ as $l$
increases, can be realized on every sufficiently late original curve.
Closeness of images and endpoints suffices for degree, by projection
onto the straight tangent lines. Thus the degree at this fixed scale
persists and gives the stated genuine chart about a center on the
geometric arc. An arbitrary finite collection of such tests can be
handled on common subsequences.

### T2. Slopes and the exterior side

Write $\gamma(x)=(x,f(x))$ for the strictly convex graph. Suppose an
open interval of the graph contains no free subarc.

Work in a compact inner graph patch. The function is Lipschitz there.
At each abscissa $x$ let $G(x)$ be the interval between its left and
right slopes, writing $t_x=(1,l)$ with $l\in G(x)$ for an admissible
tangent. These slope intervals have closed graph, are ordered and
disjoint at different abscissas by strict convexity, and are
singletons except at countably many corners. All limiting secants at
$x$ belong to $G(x)$. Rotate and restrict about a differentiability
point to have uniformly small slopes. The slope conventions apply in
any of the small rotations below.

We repeatedly use the following facts. A Lipschitz scalar parameter
$c(u)$ is differentiable almost everywhere, and its derivative
vanishes almost everywhere on the preimage of any countable set. The
latter follows by removing isolated points of each level and the
nondifferentiability set. Thus almost everywhere $\gamma(c(u))$ has
derivative $c'(u)t_{c(u)}$ for **any** admissible choice. This
applies also for Lipschitz functions on a subset of the line, taking
a Lipschitz extension and using density points of the subset.

If points of $K$ strictly below the graph approach every graph point,
take a genuine Lipschitz graph arc in the lower region very close to
the graph. At a regular position $X=(x,y)$ of this arc there are two
representations
$$
                   X=2\gamma(t)-\gamma(p),\qquad p=2t-x ,
$$
one on either side of $x$. Indeed $2f(t)-f(2t-x)$ increases strictly
before $x$ and decreases strictly after it. The four abscissas
$p_-<t_-<t_+<p_+$ tend to the limiting graph abscissa as $X$
approaches the graph.

Their coordinates are locally Lipschitz off the graph. Indeed
$p=2t-x$ for $x$ the abscissa of $X$, and at fixed $x$ strict
separation of the slope ranges near the distinct contacts gives a
uniform lower bound on the absolute difference quotients in $t$ of
$2f(t)-f(2t-x)$. Lipschitz dependence on $x$ is immediate.

On this Lipschitz arc of positions $X$ take a parameter where both
representations obey the derivative rule. In a representation with a
stationary slot, the tangent of $X$ must be parallel to the tangent
at the other moving slot. These moving tangents are distinct for the
two representations, so at least one has both slots moving. Both are
then differentiability positions, and both tangent lines are
transverse to the tangent of $X$ by differentiating the
representation. Thus the midpoint test of T1 gives the first genuine
chart. Its center can be taken arbitrarily close to the
differentiability point $\gamma(t)$ with direction separated from all
slope intervals there. Choose the chart narrow enough and restrict
its ball so its closed directional range misses the graph tangents
there. Repeat at a lower arc arbitrarily close to a differentiability
point of the graph inside the ball. Its chord directions approach the
graph tangent there. Thus two charts on a common subsequence overlap
on a nontrivial graph subarc, with disjoint closed angular ranges
modulo $\pi$. Both can be taken nearly horizontal.

The two-chart theorem of
[Continuation, §6](continuation.md#charts) puts a free
Lipschitz graph arc on this subarc, a contradiction.

Consequently we can restrict to an open patch with no lower positions
of $K$. Then upper positions approach every graph point, since
otherwise a subarc is free. In what follows work over compact inner
intervals with room for all neighboring constructions.

### T3. Three graph contacts

Each sufficiently shallow upper plane point $X$ has a representation
$$
     X=Y+P-B,\qquad
     Y=\gamma(q),\quad P=\gamma(p),\quad B=\gamma(s),\quad
     |P-B|=|Y-B|,\qquad q<s<p .                               \tag{1}
$$
The opposite pairs are $Y,P$ and $X,B$. The three abscissas depend in
a locally Lipschitz way on $X$ above the graph, and $q,p$ are
independent local coordinates. For $X=(x,y)$ put
$$
                      p=x+v,\quad q=x-u,\quad s=x+v-u .
$$
For small $u>0$, determine $v>0$ by
$$
                |\gamma(p)-\gamma(s)|=|\gamma(q)-\gamma(s)|.
$$
The difference left minus right is strictly increasing in $u$ and
strictly decreasing in $v$, with absolute difference quotients
between $.9$ and $1.1$ for fixed other variable if slopes are bounded
by $.01$. Indeed length of a chord increases at rate between $.99$
and $1.01$ with horizontal width at one fixed end, and translating
both abscissas together at fixed width changes the length by at most
$.02$ times the translation. Thus $v$ exists uniquely between $u/2$
and $2u$, is Lipschitz in $x,u$, and increases with $u$. The ordinate
$$
                    f(x+v)+f(x-u)-f(x+v-u)
$$
is strictly increasing in each of $u,v$ separately by strict
convexity, with positive local lower bounds on the difference
quotients at any $u,v>0$ by separation of slope ranges. It starts at
$f(x)$ when $u=v=0$. This proves existence and uniqueness over a
shallow upper region and Lipschitz dependence locally off the graph.
The converse parametrization $\Phi(q,p)$ is also locally Lipschitz by
the bisector equation and the small slope.

At each fixed representation work in an orthonormal frame with $B=0$
and chord $YP$ horizontal, so
$$
              Y=(-r,h),\qquad P=(r,h),\qquad X=(0,2h).
$$
Set $d=h/r$, and write admissible graph tangents in this frame as
$$
              t_q=(1,-a),\qquad t_s=(1,m),\qquad t_p=(1,b).
$$
By strict convexity $|m|<d<\min(a,b)$ and all four numbers are
uniformly small. We linearize in graph abscissas in this fixed frame,
which only rescales individual tangent parameters. Writing
$\Phi(q,p)=Y+P-B$ we get
$$
 \begin{split}
       s_q&=(1+da)/2,\qquad s_p=(1+db)/2,\\
       V_q&=\Phi_q=t_q-s_qt_s,\qquad V_p=\Phi_p=t_p-s_pt_s,\\
       V_0&=V_q-(s_q/s_p)V_p .
 \end{split}                                                   \tag{2}
$$
In the $t_p,t_s$ basis put $u=(-a-m)/(b-m)<0,\ v=1-u$. Then
$$
           V_q=(u,v-s_q),\qquad V_p=(1,-s_p).
$$
Their determinant is $u(1-s_p)-(1-s_q)<0$. The three lines in (2) are
distinct and are precisely the kernels in the linearized system of
$\mathrm dp,\mathrm dq,\mathrm ds$ respectively.

All these formulas are valid for limiting secants as well. Use the
smooth equations in the plane positions, writing each graph increment
as its abscissa change times a vector of that secant slope. In the
limit one obtains (2) with some admissible slope at each position,
with any choice allowed for a vanishing term. The estimates are
uniform in a compact neighborhood at positive depth. In particular,
when the three contacts are differentiability points, (2) is the
ordinary derivative and the three equations have invertible
derivative in the three graph parameters. One can first eliminate the
bisector equation for $s$ and then use the nonzero determinant just
computed.

On any genuine Lipschitz graph trace above the original graph, almost
every parameter satisfies the derivative rule on all three contacts.
If all three move they are differentiability positions, the moving
test of T1 applies by the determinant above and gives a
contradiction. Otherwise precisely one of $p,q,s$ is stationary, and
the actual tangent is respectively $V_q,V_p,V_0$. These are
unambiguous at such a parameter. In particular $V_q$ is independent
of the choice of slope at a stationary $p$, and $V_0$ independent of
the choice at a stationary $s$.

When $X$ approaches a differentiability position on the graph,
$V_q,V_p$ tend in line direction to the graph tangent there. The line
$V_0$ tends to the graph normal. In fact $V_0$ normalizes in ordinary
chord coordinates to
$$
                  (\xi,1),\qquad \xi=\frac{d(a-b)}{a+b+2dab},
                  \qquad |\xi|<d .
$$
This holds for all admissible tangent choices, by the closed graph of
the slope intervals.

### T4. Replacing the left graph contact

Keep $X$ near one fixed position strictly above the graph. Replace
$Y=\gamma(q(X))$ in (1) by a nearby independent plane position, still
written $Y$. Solve
$$
                              P-B=X-Y
$$
for $P=\gamma(\pi),B=\gamma(\sigma)$ on the graph. This has a unique
local Lipschitz solution in $X,Y$, since for a fixed horizontal
difference $c$ the equation in $f(\sigma+c)-f(\sigma)$ has slope
bounded away from zero by strict separation of the slope ranges. The
remaining equation is
$$
                      F(X,Y)=\tfrac12(P-Y)\cdot(X-B)=0 .          \tag{3}
$$
All positions stay close to the positive-area rhombus of (1).

Take directions $V=x_pt_p+x_st_s,\ W=y_pt_p+y_st_s$ at $X,Y$
respectively. Linearizing at any nearby root with admissible tangents
at its mixed contacts gives
$$
 \begin{split}
          \mathrm dF&=A(V)-D(W),\\
          A(V)&=((P-B)\cdot t_p)x_p+((P-Y)\cdot t_s)x_s,\\
          D(W)&=((X-B)\cdot t_p)y_p+((P-B)\cdot t_s)y_s .
 \end{split}
$$
If $D(W)\ne0$, the kernel motion on these two lines is proportional
to $(D(W)V,A(V)W)$. Hence the two remaining graph parameters move
with derivatives $K_p,-K_s$ where
$$
                   K_p=x_pD-y_p A,\qquad K_s=x_sD-y_s A.        \tag{4}
$$

First compute at (1). Divide $A,D$ by $r$, so
$$
              A=(1+db)x_p+2x_s,\qquad D=2db\,y_p+(1+dm)y_s .
$$
For $W=t_q$ we have $(y_p,y_s)=(u,v)$ and $D>0$ as $u<0$, $v=1-u$ and
the slopes are small. Differentiating the original representation
gives
$$
                  A(V_q)=D(t_q),\qquad A(V_p)=0 .
$$
Thus the only zeros in (4) at $W=t_q$ occur for $K_p$ with $V_q$, and
for $K_s$ with $V_0$. They correspond exactly to the stationary
contacts in (2).

For $W=(a,1)$, the normal at $Y$,
$$
 y_p=\frac{1-ma}{b-m}>0,\qquad y_s=\frac{ab-1}{b-m}<0,\qquad
 D=\frac{2db(1-ma)+(1+dm)(ab-1)}{b-m}<0
$$
by the small slopes. We claim neither entry in (4) vanishes at this
normal for any of the three choices of $V$. For $V_p$ this follows
from $A=0$. For $V_q$,
$$
              K_s=2db(vy_p-y_su)-s_qD>0
$$
since $vy_p-y_su=(1+a^2)/(b-m)>0$. Writing $x_1$ for the ordinary
horizontal component of $V$ gives
$$
              K_p=d(b-m)x_py_p+(1+dm)x_p a-2x_1y_p .
$$
For $V_q$ this is strictly negative as $x_p=u<0$ and $x_1=1-s_q>0$.

For $V_0$, $K_s$ is a nonzero linear functional of $W$ since its
coefficient of $y_p$ is $2db x_s\ne0$. It vanishes on $t_q$ and so
cannot vanish on the normal. Normalize $V_0$ to $(\xi,1)$ as above.
Direct substitution gives
$$
                (b-m)K_p=(1-m\xi)(d+a)-2\xi(1-ma)>0 .
$$
Indeed $\xi\le0$ is immediate. For $\xi>0$ use $\xi\le d(a-d)/(a+d)$,
giving $2\xi/(a+d)\le1/4$, while $1-m\xi$ and $1-ma$ are uniformly
close to one.

### T5. Pairing on compact patches

In the upper strip take a nontrivial Lipschitz graph arc trace from
T1. The first goal is to find one such arc with $p$ or $q$ constant.
Call it a leaf.

Given an upper genuine Lipschitz graph arc of $X$ positions, if $p$
or $q$ is constant on any subinterval we already have the leaf needed
below. Otherwise both vary on every subinterval. Work in a smaller
patch satisfying one of the following alternatives.

* The base position has all three graph contacts regular, meaning
  that the graph is differentiable there.
* $s$ is constant at a corner on the entire subarc and the base has
  $p,q$ regular.

This selection is possible by Baire on the countably many
corner-level sets of the three coordinates. In the second case the
arc has tangent type $V_0$ almost everywhere.

Pair $X$ with an independent $Y$ close to $\gamma(q(X))$ and strictly
above the graph. Use T4, taking the $X$ patch bounded away from the
graph. Denote the three candidate tangent lines of T3 at $Y$ by
$W_q,W_p,W_0$.

The following uniform interpretation of that calculation is
important. At any nearby root choose arbitrary admissible tangents
for $\pi,\sigma$, independently of the original contacts of $X$ and
$Y$. At $X$ use the candidate types $V_q,V_p,V_0$ with its original
admissible choices in the first alternative, and only $V_0$ in the
second. At $Y$ use its own three candidate types $W_q,W_p,W_0$, with
arbitrary admissible choices. Then on sufficiently small
neighborhoods the following hold.

* $D(W)$ is bounded away from zero on unit directions of all three
  $Y$ types. When the type $V_q$ is used, $A(V_q)$ is bounded away
  from zero as well.
* The two entries $K_p,K_s$ cannot vanish for $W_0$ with any of the
  stated $X$ types, or for $V_p$ with any $Y$ type.
* For $V_q$, $K_s$ cannot vanish for any $Y$ type, and $K_p$ is a
  nonzero linear functional of $W$.

Indeed pass to limits at the base pair. In the first alternative all
$X$ and mixed graph slopes converge to their unique values. In the
second, the only potentially different choices are at $s,\sigma$, and
$V_0$ is independent of the original choice there. Thus the same
calculation at the base with the mixed choice is valid. The original
$q$ position is regular, so the limits of the $Y$ lines are its
tangent and normal. The required strict comparisons were proved
algebraically in T4 for all the resulting choices. Compactness proves
the assertions.

Keep room for either horizontal reflection in the choice of
neighborhoods. For a short interval on our arc choose two positions
with different $q$, and $q_0$ strictly between them. We have
$F(X,\gamma(q_0))$ of strict opposite signs at those positions.
Compare $F(X,\gamma(q_0))$ with $F(X,\gamma(q(X)))$. The strict sign
of $D(t_q)$ persists for all limiting secant choices, by the same
compactness argument. The same estimates of the linear forms hold for
sufficiently short secants on a smaller patch. In detail, the smooth
equations in plane positions have first order errors $o(\delta)$ over
increments of size $\delta$. Each graph displacement equals its
abscissa difference times the vector of its secant slope, and the two
mixed parameter changes are Lipschitz in the input changes. Thus the
linear forms compute difference quotients up to $o(1)$ with these
secant choices.

The strict opposite signs persist on a neighborhood of $\gamma(q_0)$.
By the upper approach and T1 choose a genuine Lipschitz graph arc
$Y(v)$ strictly above the graph in this neighborhood. On compact
parameter intervals put $H(u,v)=F(X(u),Y(v))$, so every $v$ gives at
least one root at interior $u$. At every zero with $v$ regular as in
T3, the difference quotient in $v$ with $u$ fixed has absolute value
bounded below for all sufficiently short secants by the $D$ estimate.
This does not require differentiability of $\pi,\sigma$ there. Hence
the root set at these parameters is covered by countably many
Lipschitz graphs $v=v(u)$ on subsets. Group the regular-$v$ roots by
positive integers $j,k$ for which
$$
          |H(u,v')-H(u,v)|\ge |v'-v|/j
                         \qquad (|v'-v|<1/k).
$$
Subdivide each group to $v$ diameter less than $1/k$. For two roots
in the same piece comparison first in $v$ and then in $u$ gives
$$
                     |v'-v|\le j\operatorname{Lip}(H)|u'-u|.
$$
The parameter sets can be taken measurable, for example use the
closed groups for the lower-secant inequalities first, subdividing by
closed $v$ intervals, and then remove the exceptional $v$ values.

On each such graph apply the derivative rule in $u$ to
$v(u),\pi(u),\sigma(u)$ as well as to $X$ and its original graph
parameters. One may use ordinary Lipschitz extensions for these
functions and differentiate along the root set at density points. All
discarded $u$ values project to a null set of $v$. Thus outside a
null set of $v$ every intervening root has both regular input
parameters as in T3 and a derivative along the root set satisfying
$$
                 v'=A(X')/D(Y'),\qquad
       (\pi',\sigma')=(K_p,-K_s)/D(Y') ,
$$
using the actual velocities $V=X'(u), W=Y'(v)$ and individual nonzero
coordinate rescales if computed in a chord frame. In particular if
both entries are nonzero, both mixed graph contacts are
differentiability positions, giving a contradiction to T1. Indeed the
midpoint equations have invertible differential on the parameters of
$P,B$, and $D(Y')\ne0$ gives rank three. The kernel moves both
geometric parameters $\pi,\sigma$, while $X,Y$ are on genuine arcs.

In particular $W_0$ is excluded almost everywhere, since on it both
entries would be nonzero. This first pairing gives an upper arc with
only the two tangential types almost everywhere.

#### The second pairing

Use the resulting arc as $X$ and repeat unless a leaf is already
available. The second patch alternative of T5 is impossible since $s$
is moving almost everywhere on this arc. In the new pairing at almost
every $v$, every root has $X$ of type $V_q$, $Y$ of type $W_q$ or
$W_p$, and $K_p=0$. At these roots $q(X),s(X),\sigma$ are regular
graph contacts. Indeed the first two move by type $V_q$, and $\sigma$
moves by $K_s\ne0$.

For each of these three coordinates and each corner, the part of the
compact root set with that prescribed value has compact null
projection to the $v$ axis. These countably many projections are
therefore meager. At every remaining root we claim that at least one
of the two entire $Y$ types is excluded for $V=V_q$, with the
exclusion persisting in a neighborhood.

Here $V_q$ is unambiguous, since it is independent of the original
$p(X)$ slope. The zero line of $K_p(V_q,\cdot)$ is also unambiguous,
even if $\pi$ is a corner. Indeed vanishing means precisely that the
linearized equations have a nonzero kernel motion with
$\mathrm d\pi=0$, a condition independent of the choice of tangent at
$\pi$. The rank and nonzero-functional assertions above hold for
every choice. The possible $W_q$ and $W_p$ lines are disjoint compact
sets. In the chord frame of $Y$ they have slopes strictly below its
left end tangent and strictly above its right end tangent,
respectively, by (2). Thus at most one set can contain the zero line.
Compactness of slope choices and the closed graph property preserve
the exclusion locally.

Cover these roots by countably many closed pieces of the compact root
set on each of which one fixed type is excluded, using small closed
neighborhoods. Their compact projections, together with the
exceptional compact null projections above, cover the $v$ interval.
Baire gives a nontrivial subinterval in the projection of one
exclusion piece. Thus almost everywhere on that interval one and the
same type is forced, by taking a root on the piece. Consequently
either $p(Y)$ or $q(Y)$ has derivative zero almost everywhere by (2),
hence is constant by absolute continuity. Since $p,q$ are
coordinates, the other parameter is injective. We have obtained,
after reflection if needed, a genuine simple leaf
$$
                             X(u)=\Phi(u,p_*)
$$
over a nontrivial interval of $u$.

### T6. Finishing with a finite chain

Choose an interior $q_0$ of this interval where the graph at $q_0$
and at $s(q_0,p_*)$ is regular. This is possible since $s$ increases
strictly along the leaf by the bisector equation, or by its positive
difference quotients in chord coordinates. The leaf is Lipschitz, has
nonzero derivative $V_q$ there up to parameter rescaling, and all its
secants near this position tend in direction to that tangent. This
last assertion follows by the same secant linearization of (2) with
the $p$ slot fixed.

Return to the mixed test of T4 near $X(q_0),Y_0=\gamma(q_0)$, now
with $X$ on the leaf. The mixed $\pi$ position may limit to a corner
$p_*$. Nevertheless the strict bounds for $A(V_q)$ and $K_s(V_q,W)$
for all allowed $Y$ types persist exactly as in T5, since $V_q$ does
not use the original $p_*$ slope. Solving $P-B=X-Y$ and then the
scalar equation $F(X(u),Y)=0$ gives unique locally Lipschitz
functions $u(Y),\pi(Y),\sigma(Y)$ of the plane position $Y$. Indeed
the second equation has strict monotonicity and a positive bound on
absolute difference quotients in $u$ by $A(V_q)\ne0$ with fixed sign
for all admissible choices. These are again consequences of secant
linearization.

Along the graph $\pi=p_*$. In fact this level is exactly the graph
locally. At the base the derivatives of $\pi$ for motion of $Y$
transverse to the graph are nonzero for every admissible slope of
$P$, by $K_p$ at the graph normal and $A(V_q)\ne0$ in T4. Thus on
vertical lines in the original small-slope frame the $\pi$ increments
have a uniform strict sign by secant linearization. Restrict to a
neighborhood on which this holds.

Suppose a genuine passage strictly above the graph in this
neighborhood has limiting support $R$ and two limiting ends with
differing $\pi$ values. For $t$ in a nontrivial compact interval
strictly between them, hold $P=\gamma(t)$ fixed in the limiting
sense. Test the three rhombus equations on this passage for $Y$, a
genuine traversal of the leaf for $X$, and a short original graph arc
for $B$. Choose the $X,B$ parameter intervals with a margin
containing the full ranges of their solution parameters on the
neighborhood.

These products have odd degree and uniform boundary clearance. Here
are details with the corner at $p_*$ allowed. Compare the three
equations at any parameter triple $(u,t,s')$ with their values zero
at $(u(Y),\pi(Y),\sigma(Y))$, where $s'$ is the parameter of $B$.
Their difference is a matrix on the three parameter differences, with
the graph secant slopes as columns in the linearization and error
arbitrarily small relative to the norm of the parameter differences
after shrinking. At the base the matrices are invertible for every
admissible $\pi$ slope, by the two mixed-contact inverse and
$A(V_q)\ne0$. These matrices form a compact line segment, since only
the $\pi$ column can have more than one value. Thus we can
interpolate to a single fixed invertible matrix on the parameter
differences without additional zeros. The differences have the
opposite face signs on the two variable parameter intervals and the
passage ends bracketing $t$ in $\pi$. Backtracking on the genuine
leaf is harmless using the projected parameter and uniform vanishing
errors.

Use a finite-chain approximation of sufficiently high fixed accuracy
to the $B$ arc by EP II §4, retaining the margins. For each $t$ one
of its finitely many limiting endpoints $Q$ must allow a root with
$B=Q$ and $Y\in R$. Otherwise the shrinking joins contribute nothing
and every genuine product has limiting boundary clearance. Additivity
gives a genuine root on a subsequence, impossible since all roots
stay near a positive-area rhombus. The conditions on $t$ are closed
by compactness. One fixed $Q$ works over a nontrivial subinterval by
Baire.

For fixed $B=Q$ and $P=\gamma(t)$ the equations are
$$
               Y=X(u)-P+Q,\qquad
               (2P-X(u)-Q)\cdot(X(u)-Q)=0.
$$
The second equation has strict monotonicity and uniform lower bounds
on absolute difference quotients in $u$. At the base its derivative
in $u$ is $2(P-X)\cdot X'(u)$, strictly positive as $P-X=(r,-h)$ and
the leaf tangent points nearly horizontally right. It defines a
unique locally Lipschitz $u(t)$, hence a Lipschitz arc $Y(t)$ in $R$.
Its derivative is nonzero almost everywhere since the leaf tangent
and $P$ tangent remain uniformly nonparallel. Indeed $V_q$ has slope
below the original left tangent and every admissible $P$ slope at the
base is positive in the chord frame. The same secant separation also
gives local injectivity.

At almost every parameter apply the derivative rule to the three
original contacts of $Y(t)$. If any is stationary, $Y'$ lies on one
of the lines $W_q,W_p,W_0$ of T3. But in the mixed test
differentiation along this arc has $B$ stationary, forcing $K_s=0$, a
contradiction. To spell out the robustness with $Q$ off the graph,
use any tangent at $B$ sufficiently close to the regular base
tangent, since its velocity is zero. The linearized formulas of T4
use only the plane positions and the chosen tangents, and hold for
such a formal $B$ tangent just as well. All choices have $D(W)\ne0$
and $K_s(V,W)\ne0$ for the leaf direction $V$ and each candidate $W$
by the strict margins at the base. Thus all three original contacts
of $Y(t)$ move. They are differentiability positions at almost every
such parameter, so the moving differential test applied to this first
representation is a contradiction.

Consequently no genuine upper passage in the neighborhood can have
differing $\pi$ values. A first-exit trace through $\gamma(q_0)$
cannot reach another value either. Otherwise trim on the actual
passage between two fixed intermediate values strictly on that side
of $p_*$, giving a passage whose limiting support is strictly above
the graph, since there are no lower points and $\pi=p_*$ on the
graph. Thus the first-exit trace lies on the graph. EP V §9 supplies
a free subarc, completing the proof.
