# A single mirror axis and its attachments

[Weak rhombic Big Peg](../README.md) · Mirror axes · Partial results · [† Supplementary references](#supplementary-references)

The opening sections describe the limiting positions on a single axis. Later sections treat the possible attachments. [Continue to O §§61–126](switches.md).

Use the locally connected walk and cyclic links of
[Steps §1](one-axis.md). References are to
[N](../compact/continuation.md),
[S, including G](../compact/straight-traversals.md) and
[C, including W](../compact/compact.md).
Write $H_j$ for the positive first-limit continua and $H$ for their
second limit in positions and cyclic data, allowing the area bound to
decrease to zero. Assume one axis in G alternative 2 or 3, horizontal
in the limiting coordinates, carrying $A,P$ on its mirrors. We can
use converging moving frames, since the axes meet a fixed ball.
Fix the directions and orientation conventions by subsequence.

We prove the one-component assertion for alternative 2. For
alternative 3 we describe the reduction to mirror contacts with
possible terminal conic arcs, and an exclusion involving the two
different kinds of degeneration. We do not yet exclude two distinct
ends with terminal arcs.

## 1. Coordinates and times

On an attached assignment put its origin at zero and take
$$
 A=(2a,0),\quad P=(0,2b),\qquad
 B,C=(a,b)\pm\lambda(b,a),\qquad
 p=(a^2-b^2)(1-\lambda^2).
$$
Here $h=|A-P|/2=\sqrt{a^2+b^2}$, $k=|B-C|/2=|\lambda|h$,
and $D(B)=D(C)=p$ for $D=x^2-y^2$. In the fan $|\lambda|=1$.
Use a shift by two and reflections as needed. At a positive contact
with the mirror direction we have $b=0$, $a\ne0$, and $k^2=a^2-p$.

By G the two full $A,P$ projections at a fixed stage lie in the
horizontal axis with vertical segments attached. Every off-axis
position supplies its segment to the axis in $K$ by connection to
an attachment. The same description holds in the limit. Indeed take
limits of the vertical segments, filling in the bounded base interval
whether or not in $K$. After merging segments at a foot, only
finitely many above each positive size remain by N §2. This is a
tree, as in N §5. The unique arc between two points belongs to any
path between them by horizontal projection and local finiteness off
the base.

Each of these slot time projections is a point or a proper closed
interval and $f$ is injective on it. Indeed the tree cannot carry
the whole walk of nonzero winding and any return in it would
repeat a subarc. If the two time intervals meet, the same
injectivity holds on their union. If disjoint, their images meet in
at most one point since an intersection containing two would contain
their connecting arc. In particular a nontotal $AP$ collision implies
disjoint time intervals and gives a unique pair of meeting times.
We impose no disjointness otherwise.

## 2. One assignment with length intervals (G alternative 2)

**Proposition.** Here $H\cap\mathcal D$ lies in one component of
$\mathcal D$ when nonempty.

A length interval by itself has one fixed opposite pair. If that
pair coincides in the limit all is degenerate. Otherwise a
degeneration fixes the whole tuple and the times by §1 and absence
of pauses. Gap offsets are fixed as in Steps §1.

Now take one attached assignment per stage. Its origin is bounded
since the two perpendicular lines each have a bounded position.
Pass to convergent origins and fixed line choices. In each added
interval $B,C$ stay fixed at $(a,\pm k)$ in the translated frame and
$A,P$ run on the horizontal, with the whole length interval back
to $h=|a|$ present in plane tuples by G. Thus $B,C$ stay on the
assignment's supports throughout the family.

If both $B,C$ are constant in $H$, the previous fixed-pair
argument applies. Otherwise in the mixed case the **whole** moving
projection on the nonlinear conic fixes the support on a subsequence
by N §2. So $p$ stays fixed and nonzero. For fans use the limiting
frame and fixed allocations. Each of $B,C$ now has a single injective
time interval too. All positions lift continuously and uniquely in
the four projections and the four gap offsets are fixed. In
particular every limiting length interval lifts with its attachment
by taking compact limits of the intervals in plane tuples.

For degeneracies which are limits of principal tuples, Steps §1
gives one component of $\mathcal D$. Indeed its mixed and fan
arguments need only the common assignment and these injective slot
tracks, since the track connecting two positions of $P$ on the
vertical is vertical even in the axes cross. An added interval end
with $k=0$ slides in $\mathcal D$ to its attachment. An end with
$h=0$ at $a=0$ is already the attachment.

Suppose there is an additional end $h=0$, $k>0$ at $a>0$ after
reflection. The $A,P$ tracks contain $[a,2a]$ and $[0,a]$ split at
the two visits to $(a,0)$. No principal $AP$ collision is possible
at zero by §1. A principal $BC$ collision has $p>0$ in a mixed
assignment, and lies at $(s,t)$ on the right branch. The branch
tracks from $(a,\pm k)$ to this point include a traversal through
$F=(\sqrt p,0)$ if $t\ne0$. This crosses the $P$ traversal
transversely since $0<\sqrt p<a$, impossible on the uniform
two-stage Jordan limit by local degree. At $t=0$ it gives a repeated
position on that interior straight traversal, excluded by S.
Finally all such additional ends give the same $a$ by §1, hence the
same $k$ by $k^2=a^2-p$, with order fixed by orientation. This
proves the proposition.

## 3. The mirror continuum and terminal arcs

Mark the exact directed diagonal sets $S_j$ of N §3. Their limiting
marks lie in one continuum of aligned mirror tuples with the four
individual slot bounds, now including zero lengths and keeping all
cyclic times and gaps.

Indeed apply N §1 with the closed set of these allowed tuples.
A bridge off the marks with nonconstant limiting plane tuple has
one attached assignment per stage by G §6. Pass to convergent
origins and levels, with $p$ now possibly zero. Each slot time
interval of the bridge is injective on its line, conic branch or
limiting diagonal cross, as in N §2. At each of two marked witnesses
$b=0$, $a=\sigma h$ for the same sign, and $k^2=h^2-p$, also
at zero lengths by the positions of $B,C$ on the aligned vertical.
If both witnesses are degenerate these relations force identical
positions, hence times and gaps. Otherwise interpolate $h$ as in
N §3 with $k=\sqrt{h^2-p}$. Each slot runs along the unique intervening
support arc, since $B,C$ have monotone horizontal coordinate.
This lifts in the four time intervals. Keep the fixed integer offsets
from their lifted time differences to the gaps. Starting at a positive
witness, strict cyclic order persists while both lengths are positive
since adjacent positions differ, and weak order follows at the end.
The constant-tuple case follows from absence of pauses. The bridge
lemma proves the assertion.

Any unmarked limiting degeneration is linked to a limiting mark by
one such off-mark piece, taking components outside shrinking open
neighborhoods of the exact marks as in N §3. If that piece lies in
$\mathcal D$, or its marked witness is degenerate, we have connected
the end in $\mathcal D$ by connectedness or Steps §1. Otherwise the
piece has a positive mark and a degeneration. Its assignment
stabilizes by N §2. Put $a=a_0>0$ at the mark, taking $B$ uppermost.
The following alternatives give explicit additions to the mirror
continuum. Each interpolation below runs in the four projected time
intervals of this piece by the same inverse and gap argument. We
assert membership only in the product of the slot projections,
not in the original link.

* In a fan interpolate $h=k$ down to zero at the common origin.
* In a mixed piece with $B=C=(s,t)$, $p>0$ and
  $s=\sqrt{p+t^2}$, since the two positions at the positive
  mark must lie on the same branch. The two branch tracks from ordinates
  $\pm k_0$ at the mark have disjoint relative interiors and meet
  at $t$, by the two times of this collision. Thus $|t|\le k_0$.
  Extend the mirror to $h=s$, $k=|t|$, keeping $P=0$.
  For $t=0$ this reaches the degeneration itself. Otherwise one
  reflected slot is already at the repeated point and the other
  traverses the cap
  $$
                     x=\sqrt{p+y^2},\qquad -|t|\le y\le |t|.
  $$
  The remaining difference is $P=(0,2t)$ instead of $P=0$ at
  the degeneration.
* In a mixed piece with $A=P=0$, $p<0$. Write $u,-u$ for the
  terminal abscissas of $B,C$. Put $d=\min(|u|,a_0)$. By the
  point-reflection homotopy in Steps §1 first replace $|u|$ by
  $d$ within $\mathcal D$. Indeed when $|u|>a_0$ the two branch
  projections from $a_0$ to $u,-u$ include both required intervals.
  Extend the mirror to $h=d$, $k=\sqrt{d^2-p}$, keeping $P=0$.
  For $d=0$ this reaches the degeneration. Otherwise one reflected
  slot is already at the desired position and the other traverses
  the cap
  $$
               y=\pm\sqrt{x^2-p},\qquad -d\le x\le d
  $$
  with fixed sign. At the degeneration $A=0$ instead of $(2d,0)$.
  Unless this end already reduces to the mirror up to a component
  of $\mathcal D$, a vertical ray at the origin is present too.
  Indeed if $P$ is constant, the piece's $h$ projection runs from
  $a_0$ to zero with matching abscissas of $B,C$ at every positive
  length $h$. This supplies both reflected branches up to abscissa
  zero, hence a connection in $\mathcal D$ by Steps §1.

In particular a nonzero $BC$ cap cannot coexist in this link with
**any** $AP$ collision. Indeed the two axial projections in the
horizontal comb then have connected union on $f$ spanning
$[0,2a_0]$, since at the cap's original mark they contain its two
ends. The interior foot $F=(\sqrt p,0)$ has both horizontal rays on
$f$, possibly at different visits. But one branch traversal goes
through $F$ as the vertex of the nonlinear conic. This is impossible
by the next section. The same argument excludes such a cap whenever
the horizontal projections together cover a neighborhood of its foot.

## 4. A conic traversal at a perpendicular line

**Lemma.** A traversal on $f$ through zero on
$$
           T:\quad x=L(y)=\sqrt{r^2+y^2}-r,\qquad r>0,
$$
cannot coexist with the two horizontal rays at zero on $f$.

We give the details of a variant of the
conic traversal test[†](#ref-conic-traversal). Local odd degree in
three varying contacts throughout a pin interval forces a connected
second limit spanning the pin as in N §§1–2. We always keep the pin
and three test windows small, with strict face margins for the
three-variable equations and positive area bounded away from zero.
An arbitrarily short fixed interval for the pin suffices. These are
unordered tests and can use either genuine passages or W.

### A moving conic slot

If one slot moves on $T$ and its opposite stays off $T$, then on a
smaller connected limit still moving this slot the other two slots
are on one fixed line. The opposite slot moves along the reflection
of $T$ in this line. Their reflected pair has varying sum since
projection onto the line cannot be constant on a conic interval.

Indeed localize the moving slot in a small free subarc of $T$ by C
Theorem 4 and take components crossing a smaller window there at the
fixed stages by boundary bumping. Now the slot is on the exact
conic. There is no moving principal part, since this slot would
either move on the conic or be a gate on it, by G §§5–6 and genericity.
Either forces its opposite onto $T$. The remaining mirrors have one
direction. The perpendicular bisector of the designated pair has
only countably many choices at the stage. If it is an axis, it is
listed. Otherwise the conic slot is on a listed axis, in a countable
set by finite intersections, and cannot itself be a gate there.
A gate at the opposite slot then fixes the bisector, and a gate at
either other slot is on the bisector, fixing it by direction.
Connectedness gives a single line and the assertion follows by
taking limits.

### The extra arm

A horizontal germ uses a different visit from the through traversal.
Its other time side cannot traverse either horizontal ray at zero,
by S and absence of repeated arcs. Near zero, nonzero horizontal
positions are locally pure by C Theorem 5. Take a component off zero
on that side and use a short arm from its zero end. It misses the
horizontal thereafter and the positions $X=(x,y)$ off $T$ are dense,
since a whole interval on $T$ would repeat an arc.

First $\limsup |x/y|\le1$. In the region
$|x|>(1+\epsilon)|y|$ sufficiently near zero, use the two adjacent
points $X,T(y)$ and their horizontal-axis translates, by the common
displacement
$$
        (\operatorname{sgn}(x)\sqrt{(x-L(y))^2-y^2},-y).
$$
Both targets are strictly inside genuine punctured horizontal
traversals by C Theorem 5. With $X$ pinned, midpoint fixes the
height on $T$ and the horizontal difference, then the length
equation has nonzero derivative in common translation. This gives
odd degree, unchanged by straightening the two genuine traversals
with their bracketing ends.

Use any small genuine pin passage near $X$ from the point to a small
fixed distance, and W for $T$. At a late fixed stage only this last
slot can be a gate, so it is constant in a spanning connected family.
Midpoint forces the pin trace horizontal. Consequently every position
in the strict region lies on a horizontal interval, giving countably
many possible ordinates by C. Each component there on the arm has
constant ordinate. It cannot return to the same boundary abscissa by
injectivity on a line. Restricting to a short initial arm inside the
test neighborhood leaves at most one component reaching the far end,
which cannot start at zero. This proves the bound.

Conversely $\liminf|x/y|\ge1$. Otherwise use a sequence off $T$
with $|x/y|\le1-\epsilon$. Use $A,B,X,C$ in this order with
$$
 A=(L(v),v),\quad B=(L(y+v),y+v),\quad C=(q,0).
$$
After midpoint in ordinate the equations are
$$
       q=x+L(v)-L(y+v),\qquad
       (x-L(y+v))^2+v^2=(x-q)^2+y^2 .
$$
At scale $|y|$ they have the two simple limiting solutions
$q/|y|=x/|y|$, $v/|y|=\pm\sqrt{1-(x/y)^2}$, taking limits of
the ratios. Thus there are simple solutions at small scales.
If $x=o(|y|)$ the two values of $q$ are
$x+y^2/(2r)+o(y^2)$ and $x-3y^2/(2r)+o(y^2)$. Always take one
with $q\ne0$. These are positive rhombi since $A\ne X$ and $B\ne C$.
Also $B\ne0$, since otherwise equality of distances gives
$x=q/2=L(y)$.

Pin $X$ on a sufficiently short time interval off $T$ about the
selected position. Keep $B,C$ away from zero. In the spanning
second limit $A$ cannot move. Otherwise the moving conic assertion
puts $B,C$ on one line with varying sum, so $B$ is fixed and the
line horizontal, forcing $B=0$. Thus both $B,C$ move, since fixing
either adjacent to fixed $A$ confines the other to a circle meeting
its support only finitely. Apply the conic assertion to $B$.
It would reflect a conic interval onto the horizontal, impossible.

### The diagonal ray

The arm therefore has a limiting diagonal ray. Use a frame in which
the arm, one ray of the conic tangent and a horizontal ray have
respective angles $0,45,135$ degrees. On these ideal rays use
$$
 X=(\sqrt3-1,0),\quad Y=(\sqrt3+1,0),\quad
 Z=(1,1),\quad U=(-1,1)
$$
with both first contacts on the arm. At fixed scale the test is
simple with any one contact pinned. Indeed with $X=(u,0)$,
$Y=(v,0)$, $Z=(z,z)$ and $U=(-w,w)$, midpoint gives $z=w$,
$v-u=2z$, then $(u+z)^2=3z^2$. The diagonal directions $XZ,YU$
are $75,165$ degrees.

At sufficiently small scales take short intervals about the model
parameters so the directions stay within five degrees of these
values. On the arm use first and last hits giving closed crossings
of the designated abscissa bands inside those bands. The degree
persists for any one pin in a sufficiently small inner band by
straightening to the rays at the scaled positions, allowing
backtracking. The tests in the other three parameters have uniform
slack after scaling.

First pin $Z$ on the conic. The moving conic assertion puts $Y,U$
on one line with varying sum. As the line is transverse to the
horizontal of $U$, it supplies a straight interval on the arm at
$Y$ of direction within five degrees of $165$. Use that interval
for the pin **in the role of** $X$ in another test, at the scale
making an inner abscissa of the interval equal to $\sqrt3-1$.
The ratio of scales is bounded. Make the first scale sufficiently
small and then take any sufficiently short inner pin interval.

No nontrivial second limit on single principal assignments is
possible within these boxes. Motion of $Z$ would put $X$ on $T$.
With $Z$ fixed, at least three slots move by N §2, giving adjacent
moving straight slots $X,U$ whose directions are about $30$ degrees
apart. G allows only $0$ or $45$ degrees. Thus the diagonal direction
is constant in the spanning second limit by the last assertion
of G §6, since a definite direction change would give a nontrivial
limit on one principal assignment. Now $X$ moves transversely to
$XZ$, so $Z$ moves. The conic assertion would put $X$ on a reflected
conic, the final contradiction. $\square$

## 5. Angular degree across a join inside a conic cap

Here is a local test for the unmatched end of §3. Use the horizontal
axis and reflection in it. Take positions
$$
 A=(L(\alpha),-\alpha),\quad B=(L(\beta),\beta),\qquad
 P=(X(t),Y(t)),\quad C=(X(s),-Y(s))
$$
near a square $\alpha=\beta=1$, $t=s=t_*$, $Y(t_*)=1$,
$X(t_*)=L(1)+2$. We have normalized the half-side to one.
Suppose
$$
              L(v)=q+\sqrt{p+v^2},\qquad p>0,
$$
on an open interval about $1$, and $Z=(X,Y)$ is a simple arc with
$X$ nondecreasing on an open interval about $t_*$. Each of the
four passages is assumed to consist of finitely many passages on
$f$, with an arbitrary change of visit permitted at their joins.
At each parameter at least one of the two reflected copies of that
position must have a whole time neighborhood available as a single
passage on $f$. The latter permits an unmatched seam on the conic
in one of $A,B$ while the opposite reflected contact is inside
the unbroken traversal.

**Local exclusion.** Sufficiently near $t_*$ there are no two
times $t_-<t_+$ with
$$
  X(t_-)-L(Y(t_-))-2Y(t_-)<0,\qquad
  X(t_+)-L(Y(t_+))-2Y(t_+)>0.
$$
A symmetric crossing at strictly interior conic contacts is thus
impossible even with these changes of visit. We do not assume
smoothness of the second arc or isolation of the symmetric squares.

### The degree and the fixed slopes

Use midpoint, slope $m$ of $AP$ and slope $-1/m$ of $BC$, first
at $m=1$. With $\mu=(L+\mathrm{id})^{-1}(X-Y)$ the two slope
tests determine $\alpha=\mu(t)$ and $\beta=\mu(s)$ in short
intervals about $1$ with slack. Use $t,s\in[t_-,t_+]$. The
midpoint tests reduce to
$$
 S(t)+S(s)=0,\qquad U(t)-U(s)=0,\qquad
 S=Y-\mu,\quad U=X+L(\mu).
$$
The first function $S$ goes from positive to negative at the two
ends. On the boundary with the first equation imposed the second
difference has the strict sign of $t-s$. Indeed if $t<s$ there,
$S(t)>S(s)$ and $X(t)\le X(s)$ force $\mu(t)<\mu(s)$ by
$X=L(\mu)+2\mu+S$. Interpolation to $t-s$ gives odd degree,
persisting for all $m$ close to $1$.

For all but countably many such $m$ this root set is totally
disconnected. To see this, given $P=(X,Y)$ determine
$\alpha,\beta$ from
$$
     Y+\alpha=m(X-L(\alpha)),\qquad
     m(\alpha+2\beta-Y)=X+L(\alpha)-2L(\beta).
$$
Both eliminations are simple and $\alpha_m>0$ in this patch.
Now $C=F(P,m)=P+A-B$. This is analytic and, at fixed $m$,
invertible with analytic inverse by exchanging the reflected
slots and using $1/m$. Any connected set of distinct roots
therefore traces nontrivial parameter intervals on both upper
slots.

We need the following elementary rank property in the small patch:
for any $P$ and any nonzero vector $v$, the vectors
$F_Pv,F_m$ are independent except at isolated slopes. We check it
below. If uncountably many slopes carried nontrivial connected
root sets, on a common open interval of $t$ we could arrange
that $P$ runs on a free Lipschitz graph interval and $F(P,m)$
lies in a common free arc. Indeed use C Theorems 4–5 and the
unique continuous correspondence just obtained, first on one side
and then on an inner interval on the other, choosing from countable
bases. At a differentiability point of the graph parametrization of
$P$ let $v$ be its nonzero velocity. Choose a nonisolated slope of
this uncountable set with the stated independence. At that slope
$F(P,m)$, as $P$ varies, traverses the free arc with nonzero tangent
$F_Pv$. But at the fixed $P$ the same arc contains the positions for
a sequence of other slopes tending to this one. This forces $F_m$
to be tangent too, a contradiction.

Choose a slope off these exceptions, also avoiding roots which use
a join both in the given test and in its reflection with the two
parameters on each side interchanged. To justify the latter choice,
such a root specifies two distinct slots at fixed positions from
finite lists. For opposite slots the slope is fixed. For adjacent
slots on different ends the side circle about a specified slot meets
the other lower slot's conic in finitely many points. If both upper
slots are specified, the two lower positions are fixed by midpoint
since $L$ is strictly increasing. If both lower slots are specified,
their radii must coincide: locally only one of $A,B$ can require
a join, and there is at most one join in that slot after shrinking.
Thus $X(t)=X(s)$. If $t=s$ we have $m=1$. Otherwise their common
abscissa is a plateau level, of which there are at most countably
many. Each determines just finitely many choices by the side circle.

Divide the compact totally disconnected root set into finitely
many clopens, each in a box where either the given test or its
reflection uses only single passages of $f$. Use disjoint open
neighborhoods with cleared boundaries inside the boxes. One has
odd local degree. Reflection preserves that degree, changing the
slope to $1/m$. Thus we have an ordinary test with odd degree
at every slope of some small open interval.

Adjoin the slope as a variable, using also the linear equation
setting it to the middle value. Degree continuation as in N §§1–2
forces positive connected first-limit sets across this interval.
The slope is determined by the plane positions. Thus G §6 gives
connected parts on one assignment with a definite slope change,
taking a subinterval away from the common angle in the network
case. In the second limit at least three slots move by N §2.
Either lower slot moving puts its opposite on the same nonlinear
conic, impossible near this square.

### Rank calculation

Write $a=L'(\alpha)$, $b=L'(\beta)$. At fixed $P$ use $\alpha$
in place of $m$. Rank loss would permit $dP=v$ and $dC=0$,
since $F_P$ is invertible and $F_m\ne0$ (the two lower tangent
lines are transverse). Thus $dB=dA+v$ and differentiating
$|A-B|^2=|P-B|^2$ gives
$$
                 (P-B)\cdot dA+(B-A)\cdot v=0 .
$$
Using $dA=(a,-1)d\alpha$ and $(1,-b)\cdot dB=0$, this becomes
$N\cdot v=0$ where
$$
 N=B-A-\lambda(1,-b),\qquad
 \lambda=\frac{(X-L(\beta))a-Y+\beta}{a+b}.
$$
It suffices to check that this normal takes two nonparallel
directions at the model $P$ as $\alpha$ varies. This is an open
condition on $P$, then analyticity gives the result.

Put $z=L'(1)\in(0,1)$, $d=z(1-z^2)$, $e=-3z^2d$.
At the square $N=(-1,2+z)$. For $\epsilon=\alpha-1$ with
$P=(L(1)+2,1)$ fixed, use
$$
\begin{split}
 L(1+\epsilon)&=L(1)+z\epsilon+\tfrac12d\epsilon^2
                    +\tfrac16 e\epsilon^3+O(\epsilon^4),\\
 \beta&=1-\frac{\epsilon}{1+z}
          -\frac{z^3+z^2+3z-1}{4(1+z)^2}\epsilon^2+O(\epsilon^3).
\end{split}
$$
The second expansion follows by substituting in the side equality.
In $N_y+(2+z)N_x$ the linear coefficient is
$(1+z)(z^2-4z+1)/z$. When it vanishes, substituting $z^2=4z-1$
in the quadratic coefficient gives $-3z^2\ne0$. This proves the
rank property. $\square$

## 6. A square at the end of the conic

Here is a different test that works just up to an end of the
conic. It uses D §§1–5[†](#ref-diagonal-passage) and
[the square test, §4](passages.md). Rotate coordinates
so width is horizontal and the mirror axis vertical. Normalize the
square as follows:
$$
 A=(-r,L(r)),\ B=(s,L(s)),\ P=(w,V(w)),\ C=(-k,V(k)),
          \qquad L(1)=-1,\quad V(1)=1.
$$
All widths vary in open intervals about $1$. Assume $L,V$ are
Lipschitz with constants strictly below one. On $r<1$ assume
$$
                   L(r)=q+\sqrt{p+r^2},\qquad p>0.
$$
All four charts are on $f$ except for one permitted change of visit
in the lower pair at $1$, say at $B$. In particular the other lower
chart $A$ has a through passage there. The hypotheses on
continuations at the far ends of support intervals used below are
stated separately.

**Claim.** Such a square forces one of the following.

1. A circular germ
   $V(1+v)=-1+\sqrt{4-v^2}$ for all sufficiently small $|v|$.
2. Open horizontal upper interval and horizontal right-hand lower
   interval, both at the contacts.
3. The same two intervals on
   $V(x)=Z(x),\ L(x)=-Z(x)$ respectively, where
   $Z(x)=\sqrt{2x^2+2}-x$.

The last two cases are excluded under the continuation hypotheses
of §8 below. The first case is left open here.

### A grid argument

Exclude 1. Use a small symmetric box, i.e. the same width cuts on
the two lower slots and the same cuts on the two upper ones. Take
all cuts generic as in D and the cited square test, taking the two
upper cuts first so the following set misses them:
$$
 J=\{r=s=1,\ w+k=2,\ V(w)=V(k)=-1+\sqrt{4-(w-1)^2}\}.
$$
These are precisely the roots using both lower contacts of width
one. Such cuts can be chosen arbitrarily close by the failure of 1,
since the avoided set is closed. Take the two lower cuts close
enough to one that there are no roots on either upper face, by
compactness.

Any nontrivial connection by a continuum on one principal
assignment has at least three moving slots as in N §2. Call the
equivalence classes on marked faces under this identification
principal classes. D §§1–5 in the version of the square test §4
give a compact zero-dimensional quotient on all the marked faces.
This also applies when adding finitely many inner cuts in either
lower slot, the same on the reflected slot. Indeed the uniqueness
at a mark, the closedness and the zero-dimensionality on the image
of each face apply to these very same cuts. There is no order
condition. Transversality to both diagonal directions holds for
all four graphs. A fixed mark and angle fix the full placement,
and there are no mirror identifications. All the generic choices
use cuts on the open ordinary charts, away from the change of visit.
Whenever a connection uses a time interval across that change, its
projection is still a simple Lipschitz graph. For D's extraction
on a marked face one may first localize on the varying open
subintervals disjoint from the change as in D §3. The necessary
free patches on the two sides are the same as for ordinary charts.

On any closed subbox avoiding the change of visit in at least one
of the lower parameters, a continuous assignment of signs on its
boundary roots constant on the principal classes gives degree zero.
Use the orientation, original or reflected, with both lower slots on
ordinary charts. In that orientation the odd-degree alternative
would give a nonconstant link. Every such link is principal by
the strict slope bounds, as in the square test §4. Namely a network
would require an interval of one of the two diagonal directions,
by D §1, and no such interval occurs. Reflection preserves the
principal identification.

We record a separation property of $J$. After choosing the box
sufficiently small, **a continuum on one principal assignment
can't join two distinct members of $J$**. At least one lower
slot must move, and its motion from width one is on the outgoing
side $x>1$, since otherwise its opposite would be on the lower
incoming conic. This is impossible near the square. The outgoing
germ fixes a support. If it is nonlinear, its opposite is on
that very conic. The circle condition at the opposite contact
then gives finitely many possibilities independent of the box.
Near the square at most one remains. For a line germ of slope $b$
in the right chart, the opposite moves too (the proposed $J$ ends
differ in both upper slots), so only parallels are possible:
a perpendicular opposite line violates the slope bound.
For $b\ne0$ use the secant slopes of the upper circle, arbitrarily
small near the square. For $b=0$ the two different $J$ members
would have interchanged widths, and the intervening horizontal
interval would give the wrong value at $1$. This proves separation.

Suppose for now that no outer class contains a member and its
mate under
$\sigma:(r,s,w,k)\mapsto(s,r,k,w)$. Suppose also that no principal
connection from an outer member reaches the central square.
By compactness an entire relatively clopen neighborhood $J_0$ of
the square in $J$ is then missed by all such connections. It may
be chosen symmetric since 1 fails. Give $J_0$ negative sign.
Give the rest of $J$ the sign of $w-k$.

Make two new generic lower cuts approaching $1$ from either side,
inside the original lower interval. Remove the central box with
both lower slots between the two new cuts. Its roots, including
its boundary roots, belong to small disjoint neighborhoods of
the signed parts of $J$ for sufficiently late cuts. Use the
corresponding signs on them. These do not conflict on any
principal class of the marked faces, by separation and compactness.
Indeed any connections contradicting this as the cuts shrink would
have a limit connecting distinct $J$ members, on one stabilized
assignment by N §2. Likewise no class prescribed by $J_0$ reaches
the outer boundary. On the outer boundary we may thus require
opposite signs on exchanged classes. To see this, in the
zero-dimensional quotient of all faces the classes meeting the
outer boundary form a compact invariant set with free involution.
The closed prescriptions already made there respect the involution.
Color the remaining pairs by clopen separation as in N §1.
Then extend to all face classes by clopen separation, without a
symmetry requirement away from the outer boundary.

The scalar with these boundary signs gives odd degree on the
original box by the fixed-plane degree calculation in the square
test. The fixed equations are $w=r,\ V(r)-L(r)=2r$ with one
strict decreasing crossing. But the central box gives zero degree
by the signs on its whole root set, and the eight remaining
rectangular boxes give zero degree by the ordinary argument
above. Use one common continuous scalar on the grid and extend
it over the box, keeping the signs on the roots in the central
box. This contradicts additivity.

The argument admits one exception to the requirement on outer
classes meeting the square. We can allow finitely many isolated
single-point outer classes, exchanged in pairs, **each of degree
zero in its own face**. Give these all negative signs, and omit
them when choosing the neighborhood $J_0$. Use their isolation
also when checking compatibility of prescriptions from the inner
cuts. For example any conflicting principal connection at one of
these points would in the limit join the square to a different
$J$ member on that same assignment by uniqueness at the outer mark.
The odd degree is unchanged: switching the boundary sign at an
isolated root adds just the mod-two degree in its face. This
follows by adjoining the linear homotopy of the scalar to the
three equations in the boundary cylinder, whose only new zero
at this root is the product with one simple scalar crossing.

### What assignment can reach the center?

An outer class containing a member and its mate gives an invariant
assignment by uniqueness at the generic mark. Exactly as in the
square test §4, at least one pair straddles width one. This must be
the upper pair since the lower incoming conic cannot carry a
movement on that assignment. The calculation there gives 2 or 3
of the claim. In applying it to shrinking boxes use the common
upper interval through the square to stabilize the support.
It suffices here to exclude this alternative along a sequence of
boxes tending to the square.

Consider a principal connection from the square to the outer
boundary. Neither lower slot can move into the incoming chart.
If both move, their projections overlap on the outgoing side so
the assignment is invariant under reflection and exchange of slots.
For any nonsquare root near the square one width pair strictly
straddles one, as in the square test §4 (use the common bound
strictly below one in (2) there). Thus the upper pair straddles
and gives a through interval on its reflected support. Again 2
or 3 follows. The same argument applies if the assignment is
invariant and just one lower slot moves.

In the remaining case reflect if necessary to take $A$ stationary
and $B$ outgoing. The two upper slots move too. The moving lower
germ fixes at most one such noninvariant assignment through this
square. For a line germ only parallels are possible since $C$
moves and cannot have the perpendicular slope. In this case the
common slope is nonzero. For a conic germ the complementary
level is specified at $A$. We verify below that in this case
both opposite pairs are on **distinct branches** of nonzero
levels. In either case the support at the stationary $A$ meets
its lower chart only at the central contact, locally. On the
incoming side it can't be that conic since $P$ is off it. On
the outgoing side coincidence would give invariance.

For the branch assertion write the two symmetric matrices of the
quadratic forms at $A,P$ and $B,C$ as $M,JM$, with $J$ the positive
quarter turn here,
$$
 M=\begin{pmatrix}a&b\\b&-a\end{pmatrix},\quad a^2+b^2=1,\qquad
 u=a+b,\quad v=a-b .
$$
Use the overall sign with $v\ge0$. The common center is
$tM(1,-1)$ by equality on $A,P$. The slopes in the plane
at $B,P,C$ are
$$
         \frac{u+t}{v-t},\qquad \frac{u-t}{v-t},\qquad
         \frac{u-t}{v+t}.
$$
The first and third have strict absolute bound one from the
nonlinear support. If $P$ is at the center, the center formula
would give $u=v=t=\pm1$, violating the slope bound at $B$.
Thus its slope bound holds as well. In particular
$|u|+|t|<|v-t|$ so $v>|u|$ and $t<v/2$. If $t\le-1$,
$|u-t|\ge |t|-|u|\ge |v-|t||$ by $v>|u|$ and $v+|u|\le2$,
contrary to the third slope. So $|t|<1$. The dot product of
the half-gradients at either opposite pair is $2(t^2-1)<0$.
This gives different branches in both pairs: at two different
lines of a zero level the gradients would be perpendicular.

## 7. A stationary lower slot costs no degree

Use a noninvariant assignment from §6 reaching the square.
In the naming with $A$ stationary take the broken visit at $B$ in
the **test** below. This is available: if the stationary contact
would be at the broken visit instead, reflect the whole parameter
calculation, using the actual through chart at $A$ and the outgoing
chart at $B$. The unreflected and reflected face degrees are the
same modulo two since the ideal charts agree after reflection.
No assertion about the other time germs after reflection is needed.

### Outward distance

Hold $A$ fixed at the central square contact. For a root on the
assignment we have
$$
              |B-A|=|C-A|,\qquad P=B+C-A .
$$
On the two moving supports through $B,C$, any arc on which this
radius increases starting from the square has strictly increasing
radius all the way outward, on the whole supporting branch.
For lines this is immediate.

For the conic case use its frame with the $B,C$ level
$x^2-y^2=p>0$. Center there and scale the square to unit diagonal
radius. Arrange $B=m+e,\ C=m-e,\ A=m-Je$ at the square with
$e=(k,l)$, $k>|l|$. This is possible since $B,C$ are on opposite
branches. Their equal levels give $m=t(l,k)$, $|t|<1$. Thus
$$
       A=(l(1+t),-k(1-t)),\qquad C=(tl-k,tk-l).
$$
On the left branch let $\rho(y)=|(-\sqrt{p+y^2},y)-A|^2$.
For $l\ge0$ this is strictly convex. For $l<0$ we show it is
strictly increasing beyond $y_C=tk-l$ and has positive derivative
there. In fact
$$
 \rho'(y)/2=2y-A_y-|A_x|y/\sqrt{p+y^2}.
$$
For $y_C\ge0$ use $|C_x|>|A_x|$ and $y_C-A_y=k-l>0$.
For $y_C<0$ use $2y_C-A_y=k(1+t)-2l>0$ up to zero, then
$-A_y-|A_x|>0$ since $t<0$. This proves the assertion at $C$.
Exchange $B,C$ and reverse the horizontal coordinate for $B$.

### The one boundary tuple

Near the square $B$ moves toward increasing width and increasing
radius. Thus $C$ must follow an increasing-radius side too.
If it can start either way on its support, radius has zero
derivative at the square, so $s-1=o(|k-1|)$ in the width notation
of §6. Thus $w-1$ and $k-1$ have opposite signs for noncentral
members. If both choices actually occurred, the upper slots would
follow both supports on overlapping width intervals, giving the
excluded invariance. This argument works also for distinct
connections, since they have the same assignment. Therefore there
is just one possible side.

With $B$ and hence the radius specified the tuple is now unique
on the connection. In particular the outer class from the square
gives just one outer member, on the outgoing $B$ cut. The
stationary slot stays fixed throughout that class because its
intersection with its assigned support is isolated. Nor can
another increasing-radius side of $C$ be reached in the class,
since any change would pass back through the square and give both
choices above. The outer member is isolated even in the root
space on the outer boundary. Indeed the moving slots are on
their supports in open intervals there, by interiority of the
upper contacts and the generic cut at $B$ (avoid also endpoints
of every candidate support interval on any of the four graphs, including hits in the other slots. On this fixed stationary branch their preimages at the $B$ cut are countable by strict radius and uniqueness of $B,C$ given $A,P$ explained below).
This puts $A$ on its support by the complementary level identity
(midpoint alone for parallels), hence at the fixed point.
For the identity use the perpendicular gradients of the two
forms at the midpoint. An equality of levels for one opposite
pair gives the equality for the other, also at the common origin
by central symmetry.

### Extending past the three moving supports

The individual degree in this $B$ face is zero. Suppose it were
odd. Use a small through interval at $A$ with the stationary
point its only hit of the fourth support. Take $B$ from the
indicated cut onward, $P,C$ from just before their corresponding
positions onward, in their directions of motion away from the
square. Follow the supports maximally on the three individual
time intervals of $f$. They are injectively traversed by N §2.
An arbitrarily short continuation terminating off support is
available at each far end by maximality. Do not add it yet.

Every root in these intervals has $A$ fixed as above.
The increasing-radius property gives a unique $C$ from $B$,
and then $P$. There is just one root at the initial $B$ face,
and no root at the initial $C$ or $P$ face. Indeed the $C$
start has smaller radius. The $P$ start corresponds to a smaller
radius too, and cannot recur since $A,P$ determine the other
two by their assigned supports and orientation. For the conics
use intersection with the perpendicular bisector, for parallels
the distinct opposite lines. Opposite positions stay separated
by their different branches or parallel lines. These exclusions
and the isolation of the initial $B$ root persist after the
short off-support additions, by compactness. In particular no
other roots in the initial face can approach an added end.
Use additions sufficiently short and fix them.

Prescribe one sign at the initial $B$ root and the opposite
at every other boundary root. Its odd face degree would force
a nonconstant link between them by N §§1–2. Near this initial
tuple all four slots still use the strict-slope charts. Take
components from approximations to that tuple reaching a small
fixed sphere. If these are parts of networks missing their
common direction they use an attached assignment. Such an
assignment, as well as a single-assignment limit in general,
would have to stabilize to the specified assignment. Indeed
at least two slots among $B,P,C$ move. For nonlinear supports
motion in either pair specifies its conic and hence the frame.
The remaining level follows from the initial tuple. For parallel
lines any two of the moving supports among $B,P,C$ force
parallels (they are not perpendicular or at $45$ degrees).
The remaining levels follow from the initial tuple.
Neither the both-nonlinear nor parallel assignment is an
attachment. If the parts contain their common direction,
D §1 excludes that network motion in these same charts.
Hence the original families are on the single assignment,
which stabilizes. They cannot reach any off-support termination
in the second limit. No other negative faces remain, a
contradiction.

This proves the zero-cost exception in §6 for all noninvariant
connections and completes the proof of the claim. $\square$

## 8. Termination when the lower row starts at the join

Consider 2 or 3 of §6. Use the maximal intervals of the
two supports within the reflected path as in
the row argument[†](#ref-row-square) and
[the square test](passages.md) §4 respectively.
Assume the interiors of these maximal intervals are ordinary
passages on both copies and admit the continuations off support
used in those tests at all of their ends, except possibly the
lower left end at $1$. At any other axis ends retain the
two-visit hypothesis of the cited proofs. The broken visit
at $1$ is supposed to join different times.

Assume in addition that the upper off-support terminations can
be chosen in reflection. This is automatic if the upper maximal
interval ends within a matched passage, without encountering
further changes of visit. The two cases are impossible under
these assumptions.

Use a virtual continuation in $B$ by reflection of the incoming
conic in $A$. Both terminating endpoints have widths $<1$ and are
off the prescribed support. Do not use the actual continuation
on the other side of the change of visit. All four extended
charts now admit simultaneous reflection and exchange. The
degree calculation in the cited arguments works unchanged.
In particular no boundary root tends to the central square as
the excesses shrink. All limiting boundary roots have at least
two ideal end contacts by the complementary level identity
(or by vertical midpoint for rows), hence there are only
finitely many such corners.

Denote the two lower parameters by $a,b$, with value one at
the join, and in this paragraph use parameter values rather
than widths on terminating extensions. Put constant negative
signs on all roots in a small closed box
$|a-1|,|b-1|\le\delta$. Also put constant negative signs
on all roots with
$$
                         |a-1|=\lambda |b-1|.
$$
Choose $\lambda>0$ avoiding the finitely many noncentral
limiting boundary corners. This is possible since on the
ideal supports $a=b=1$ requires the central square: the two
upper widths average to one and both upper heights are at least
one, so (2) of the square test forces equality throughout.
Choose $\delta$ small enough that the box also misses all
limiting boundary corners. Thus these prescriptions still have
a positive margin from the limiting boundary corners. Impose
opposite signs on exchanged outer corners as in the cited
proofs. There is no need for antisymmetry of the scalar inside.

The degree is odd, so on one of the four remaining regions it
is odd. These are the regions cut out by the two strict choices
of the ratio inequality outside the central box and the sign
of the parameter farther from $1$ in that weighted comparison.
Each region has one lower slot away from the join. Use the
ordinary orientation or reflect so that the other has the
through traversal. The signs require a link with witnesses
distinct in the limit of vanishing extensions. One witness is
at a positive outer corner, and the other tends to a different
corner or stays on the interior dividing set, separated from
that corner. As in the row argument §3, on single assignments
the three moving supports stabilize to the prescribed assignment,
impossible at any off-support terminal witness. For a network
use the same two-mesh exclusion there for the row case and in
the square test §4 for the conic case. In the latter case no
nonconstant attached part is possible, and after interpolation
a fixed transverse coordinate gives only finitely many hits on
each nonlinear conic, so still only countably many values of
the other coordinate in the intermediate continuum. This
contradicts the two distinct witnesses. This proves the
conditional assertion.

If the upper support reaches the axis and the two actual
upper terminations need not agree after reflection, this
particular proof does not apply. Homotoping the upper terminal
point through the ideal axis position can produce boundary
roots limiting anywhere in that whole width-zero face.
Such roots need not have two terminal contacts.

## 9. An open set forbidden by the two straight slots

Use a horizontal time interval of $f$ on the positive $x$-axis
with open abscissa range $I$, and a positive vertical time
interval on the $y$-axis with open height range $J$.
No passage between them is necessary. Then $f$ misses
$$
       X\in I,\qquad Y>X>0,\qquad
       v=\sqrt{Y^2-X^2}\in J,\qquad v+Y\in J.              \tag{9}
$$
No genericity or genuine interior crossing is required at any
of those three positions.

Indeed take a nonconstant short passage $P=(X,Y)$ in this open
set and the three slots
$$
              A=(0,v),\qquad B=(X,0),\qquad C=(0,v+Y).
$$
Use ordinary independent windows with compact slack inside
their straight intervals. With $P$ fixed the midpoint tests
determine $B_x=X$ and $C_y=A_y+Y$, and the remaining test is
$X^2-Y^2+A_y^2=0$. Thus this is the unique solution and has
odd degree. The direction of $AP$ has slope $X/(Y+v)$, strictly
between zero and one. The diameters and angle margins can be
taken uniform on this compact passage.

Degree continuation gives a link on the whole $P$ interval.
A network is impossible. Indeed its limiting common angle is
strictly between zero and $45$ degrees. Any motion on a limiting
attached assignment requires at least two moving coordinate
lines among $A,B,C$, unavailable at this angle even in a fan.
Without such motion the whole link has that angle by N §3.
Then $X,Y$ are proportional, so the three straight slots and
$P$ all move along rays. The former three have no germ parallel
to either diagonal direction. Every nonconstant connected part
moves all three. As in N §4, localize to simultaneous free
patches of these three slots. Neither of the two axis slots
in any mirror at that direction can move or be a gate on its
axis in one of these patches. The same holds for the aligned
pair of any attachment. At least one of the two would have to
do so in a moving one-gate component of a family in the patches.
This excludes networks.

On one assignment at least three slots move. The adjacent
perpendicular lines at $A,B$ can't both move. Thus either
$X$ is constant and $A,C,P$ move on verticals, or $v$ is
constant and $B,C,P$ move on two axes and the hyperbola
$Y^2-X^2=v^2$. The following termination argument excludes
both, including hidden motion at a stationary position.

In the first case choose a subinterval with $Y$ increasing.
Existence follows from injectivity on a vertical line, allowing
reversal of time. In the second choose one with $X$ increasing,
similarly. Start $P$ at an interior point there and continue it
along its support maximally in this direction. Start the other
two moving slots slightly earlier in their corresponding motions
and continue each maximally too. In the first case all three
heights increase. In the second $X,Y,v+Y$ increase. Keep a
short open neighborhood of the stationary position on its
original straight interval, with closed ends there.

Before adding short off-support terminations, all roots are
still given by the same unique formulas with $P$ as pin and
the stationary slot at its original position. Indeed the
positive root is the only possibility, $B_x$ is fixed by
$P$ in the vertical case, and $A_y$ by the hyperbola in the
other. The two earlier starting faces are missed. The same
is true of the ends of the stationary slot. Angle and area
margins are strict throughout. The initial $P$ face has one
root, interior to all other intervals, of odd degree.

Now use sufficiently short continuations on $f$ terminating
off support at the three far ends, available by maximality.
The strict exclusions persist. The initial face still has
just that one root, since in the limit no other slot there
can lie at a far end. A link from this initial face to a
different boundary face is necessary by N §§1–2. Near its
initial tuple both the original moving-slot motions and
angle bounds hold. Take connected parts reaching a sufficiently
small fixed sphere there. If they miss the common direction
of a network, they would have to be on one attached assignment.
Otherwise apply the preceding network exclusion locally,
using that a common angle would fix a tuple in either
of the two given motions. Thus the whole families use single
assignments. The three motions at the initial tuple stabilize
their supports, so none of the off-support terminating faces
can be reached. This proves (9). $\square$

For the cap take $X$ as transverse width, $Y$ as height along
the axis, with origin at the foot of the *other*, displaced
straight slot. Write the seam as $(t,s)$, $s^2-t^2=p>0$,
$t>0$. Then $I=(0,2t)$ is available, and $2s$ belongs to the
closure of the maximal axial range $J=(c,d)$. Consequently
at a square with an upper member $(t,s+2t)$,
$$
         c\ \ge\ \sqrt{(s+2t)^2-t^2}
   \quad\hbox{or}\quad
         d\ \le\ s+2t+\sqrt{(s+2t)^2-t^2}.                   \tag{10}
$$
Here and in (10) the positive vertical interval can be truncated
at zero if necessary. In particular if the companion axial
range has upper endpoint zero, then $d\ge 2(s+2t)$ at any
such upper **mirror** placement, and $c>s+t$.

## 10. A single normal ray at the vertex

In fact §4 needs just **one** horizontal ray on $f$ at the
vertex of $T$. This gives strict clearance of the axial slots
from every cap tip. We detail the changes.

Write $\sigma$ for the sign of that horizontal ray. A visit
using it is different from the through traversal of $T$.
On its other time side we have, locally,
$$
                   \sigma(x-L(y))\ge0 .
$$
Indeed otherwise this passage would cross the through traversal
in a small curvilinear rectangle, impossible by uniform two-stage
Jordan approximation. The same argument as §4 gives a nonzero
arm on this side with no horizontal position after its start.
To justify this with just the one ray, the displayed inequality
rules out the opposite ray, and a short initial interval in the
given ray would repeat an arc. The short punctured part of that
ray is pure. An occurrence of such a horizontal point on a
small component off zero starting at zero would require a
traversal down the ray to zero, since one cannot enter the
punctured part from off the ray inside a short neighborhood.
This too would repeat an arc.

The steep test of §4 works unchanged, since $|x/y|>1+\epsilon$
forces $\operatorname{sgn}x=\sigma$ near zero. In the shallow test
$|x/y|\le1-\epsilon$ use the simple solution with
$\operatorname{sgn}v=-\sigma\operatorname{sgn}y$. Then
$$
 q=x+L(v)-L(y+v)=
        (x-L(y))-\frac{yv}{r}+o(y^2),
$$
so $\operatorname{sgn}q=\sigma$ strictly. This gives both
limiting bounds as before.

The diagonal ray now makes angle $45$ degrees with the given
horizontal ray. In the model of §4 use $Z$ on that ray and
$U$ on the tangent ray of the conic at $135$ degrees, reversing
orientation if necessary. Pinning $U$ puts $X,Z$ on a line
of direction within five degrees of $75$. Thus $Z$ is fixed
and the arm at $X$ supplies the line interval. Use that interval
in the role of $Y$ on the smaller scale. Motion of $U$ on
any principal part would then put $Y$ on the conic. If $U$
is fixed, $Y,Z$ move on lines about $30$ degrees apart, again
impossible. The diagonal direction must therefore stay constant,
forcing $U$ to move since $Y$ moves transversely to $YU$.
This contradicts the moving conic assertion, proving the
strengthening.

## 11. Ending a circular exception

Keep the setting of §6, with the permitted lower change of visit.
Assume $L$ has all secant slopes in $[\zeta,\kappa]$ on a
neighborhood of $1$, for some $0<\zeta\le\kappa<1$. Assume the
upper circular germ extends on both sides out to a common shift
$0<v<1$. The two upper charts are available as ordinary reflected
passages on open intervals about $1-v$ and $1+v$ and there
$V$ is Lipschitz of constant strictly below one. Put
$$
        h=\sqrt{4-v^2},\qquad \sigma=2/h,\qquad \lambda=v/h .
$$
Suppose additionally the upper graph near $1-v$ has all
secant slopes bounded above strictly below $(2-v)/h$.
If $\lambda<\zeta$, this cannot be the end of the common circular
germ.

### A moving upper pin

At the displayed end the tuple is
$$
        r=s=1,\quad w=1+v,\quad k=1-v,
            \quad V(w)=V(k)=-1+h .
$$
Fix $w$ near this value. The other three width coordinates
are uniquely determined locally, continuously and with odd
degree. Indeed by midpoint $k=r+s-w$, and the remaining
equations are
$$
 \begin{split}
 V(w)&=L(s)+R,\qquad V(k)-V(w)=L(r)-L(s),\\
 R&=\sqrt{(r+s)^2+(L(r)-L(s))^2-(w-s)^2}.
 \end{split}
$$
With $w$ fixed, the secant slopes of $R$ in $r,s$ separately
are uniformly $\sigma+o(1),\ \sigma+\lambda+o(1)$ on shrinking
boxes. Solve the first equation strictly for $r$ as a function
of $s$. If $s$ increases by $\delta$ and $L$ has secant slope
$b$ there, $r$ decreases by
$\gamma\delta$ where
$\gamma=1+(\lambda+b)/\sigma+o(1)>1$.
The left side minus the right side of the second equation now
increases by at least
$$
          \delta\left[-(\gamma-1)+\zeta\gamma+b\right]>0
$$
since $\zeta>\lambda$ and $\sigma>1$. This proves the assertion
by successive monotone eliminations, using small intervals with
strict endpoint margins.

### Leaving the two central lower positions

For $w$ just above $1+v$ take any component where
$(r,s)\ne(1,1)$ and its initial endpoint. Such components exist
arbitrarily close if the common circular germ ends. At that
endpoint both upper contacts still lie on the circles. Use a
component or a short initial part wholly in the small patch,
and replace $v$ by this endpoint's shift. All strict inequalities
are retained.

On every sufficiently short closed subinterval in the open
component we can use an ordinary test, reflecting if necessary:
one of the lower slots stays away from the join. The degree
just proved forces a link spanning the $w$ interval. By uniqueness
all tuples of this solution curve over the interval belong to
the link. Every such link lies on one principal assignment.

Here are details of the network exclusion for this last assertion.
At the initial placement $AP$ has slope
$H=(2+v)/h>1$, $BC$ has slope $-1/H$. The same strict bounds
on $AP$ relative to all the Lipschitz constants hold near it.
The $BC$ direction is also transverse to both its slots by the
upper bound on the left upper chart. Use the $AP$ mesh fine
first in the naming with $v>0$, even when reflecting the actual
test. No nonconstant attached assignment can reach an alignment
here. One of its two zero lines has the steep positive slope,
hence fixes one slot. Both complementary slots would have to
move. But at alignment one of these has nearly vertical tangent
on its assigned support, impossible. Indeed the level is nonlinear
since the diagonals have different lengths. The center of the
assignment is one of the four vertices. Reflection of an edge
vector from that vertex in its diagonal gives the other edge
vector, and this reflection is the gradient map of the
complementary traceless form up to scale and sign. At the model
tuple one edge at each vertex is horizontal, so one of the
complementary normals is horizontal. This exclusion is uniform on
a small box by compactness.

Thus in a network both distinct witnesses lie in the limiting
exact direction set by N §3. Interpolate as there. At the
intermediate stage after the fine mesh a specified $AP$
line gives just one point on each of its graphs, hence fixes
the other center coordinate. The countable coordinate lines
of N §5 therefore give that latter coordinate just countably
many values, so it is constant on the interpolated continuum.
In the final limit this fixes the $BC$ line, hence both its
slots by transversality. This fixes the center and all four
positions, impossible.

### The assignment on the resulting interval

The assignment is the same throughout the open component or its
chosen short part. On overlapping intervals three moving supports
fix the geometry and the remaining placement. In a fan or a mixed
case the allocation at a zero slot is also fixed by its nonzero
opposite whenever necessary. Use connectedness to propagate the
assignment, then continuity at the initial endpoint.

Neither lower slot can go below $1$ since its opposite would have
to be on the incoming conic. The latter has height
$\sqrt{d^2-1+x^2}-d-1$ at width $x$, where $d=\sqrt{p+1}>1$
uses the incoming parameter of §6. At $x=1\pm v$ this is
strictly below $-1+h$, since $v<1$, $h>\sqrt3$ and
$2v+v^2\le3$. If both lower slots move, their supports agree
after reflection. Lines would have to be horizontal for parallels,
and in a zero-level case the moving $P$ would have to lie on a
steep perpendicular to the lower line or the reflected lower
supports would be of different kinds. These are impossible.
For two nonlinear conics we obtain as in the square test
the equations
$$
 2x^2-(L(x)+\eta x-c)^2=k_*,\qquad
 2x^2-(V(x)-\eta x-c)^2=k_*,\qquad \eta=\pm1 .
$$
The second equality at both upper contacts forces
$c=-1+h+\eta$. Thus the assigned outgoing lower slope at $1$
is $-\eta-2/h<0$, impossible.

There remains a stationary lower slot, say $A$. For this naming
we may have reflected, so allow also $-1<v<0$ and use the signed
$\lambda$ and $H=(2+v)/h$ with this convention. The inequality
for the lower slopes is $b\ge\zeta>|\lambda|$. The three other
slots move. If $B$ is on a line only parallels are possible as
in §6. In the nonlinear case the following computation shows
that both pairs again occupy different branches.

Translate the lower positions to height zero and write the
symmetric traceless matrix of the form at $B,C$ as
$N=\left(\begin{smallmatrix}m&n\\n&-m\end{smallmatrix}\right)$.
Use the common center and normalize the half-gradient $n_B$
to $(-b,1)$ at $B$, where $b$ is the slope there.
The matrix for $A,P$ is $-JN$ with $J$ the quarter turn.
From equality at $B,C$ we get $vm+hn=H+b$, using
$C-B=(v-2,h)$. Put $u=b+2m$. Direct substitution gives
$$
 \begin{array}{ll}
 n_C=(H-2m,-u/H),& n_P=H(p_*,-1),\\
 n_A=(-H(\lambda+b)+\lambda u,u),&
 p_*=\sigma+b-\sigma u/H .
 \end{array}
$$
Here $|p_*|<1$ by the slope of $P$, so $u>0$.
The normal at $C$ is vertically dominant too, giving
$n_B\cdot n_C<0$. Also $n_A\cdot n_P<0$. For $p_*\ge0$
use $(n_A)_x<u$. For $p_*<0$ we have
$u>H(1+b/\sigma)$, so
$$
 (n_A)_x+u>H\left(1-b+(1+\lambda)b/\sigma\right)>0 .
$$
These prove the branch claim and exclude zero levels as well.

The intersection of the $A$ support with its lower through chart
is isolated at the initial position, just as in §6. Coincidence
on the outgoing side would give the two reflected supports
already excluded. Thus §7 applies, with the following minor
changes.

* In the outward-distance calculation with $B=m+e,\ C=m-e$
  take $A=m-HJe$ since the ratio of the two diagonal lengths
  now is $H$. Then $|t|<\min(1,H)$ follows from opposite branches.
  In the case $l<0$ the derivative bound on $y\ge y_C$ becomes
  $$
         \rho'(y)/2\ge2y_C-A_y-|A_x|
              =(k+l)(H+t)-2l>0.
  $$
  This proves the same strict outward property.
* Use an inner initial pin on the moving solution branch, away
  from its initial endpoint. The increasing $B$ radius determines
  the outward choice on $C$ there, and the same uniqueness of $P$
  holds. The individual degree across this branch is one because
  we already proved it with $w$ as pin. Equivalently, to transfer
  it to an inner $B$ face, restrict to a small neighborhood of
  the branch between two inner pins. On that branch $w$ determines
  $B$ and conversely, by the radius property and the formula for
  $P$. Align the signs at the two ends and homotope the two pin
  tests. As in §7 use the through copy for the stationary slot.
* The network exclusion local to the initial face comes from the
  same transversality and absence of attachments proved above,
  replacing the appeal there to slopes close to $45$ degrees.

This contradicts the zero face degree of §7, excluding the last
possible departure from the circles. $\square$

## 12. A one-sided test across the seam

Use unscaled width and height coordinates. Let the incoming
cap be $T=(x,\sqrt{r^2+x^2})$ up to $(t,s)$ with $r,t>0$.
Write $Z=(X,Y)$ for the outgoing matched passage starting
there. As earlier assume that the two incoming germs and
the two outgoing germs in reflection are all available separately
on $f$. The incoming cap is traversed through its axis vertex
from one tip to the other. Set $J_e(X,Y)=X^2-(Y-e)^2$.

Suppose a departure $D$ from $(0,e)$ on $f$ has off-axis
positions arbitrarily near the start. Suppose also
$$
                e\ne0,s,\qquad |s-e|\ne t,\qquad
     2s-e\ \text{is interior to an axial traversal}.
$$
Then there is no initial interval on which for every $v$ in
a neighborhood of zero one has
$$
        \frac{J_{e+v}(Z)-J_{e+v}(t,s)}{2(e+v)}<0
                                                              \tag{12}
$$
strictly after the start. Thus in particular a reversal of $J_e$
from its cap direction cannot be strict to first order uniformly
on the outgoing side. For a differentiable graph departure
$Y=L(X)$ directed toward increasing width the necessary inequality
is
$$
              e\big[t-(s-e)L'(t+)\big]\ge0.
$$

To prove the assertion put
$$
  A=T,\quad P=(-X,Y),\quad B=(0,b),\quad D=(u,e+v).
$$
We can also interchange the sides used for $A,P$ depending
on the desired sign of $u$. Midpoint and perpendicularity are
equivalent to
$$
 b=Y_T+Y-e-v,\qquad
 Y_T=Y+\frac{J_0(Z)+r^2}{2(e+v)},\qquad X_T-X=u .
$$
Restrict to a short outgoing interval. The second expression
equals $s$ at its start and is strictly lower everywhere else
by (12). The positive width $X_T$ is uniquely determined with
room inside the incoming germ except for equality at its tip.
Use a compact axial interval for $B$ with margin. The lengths
have positive lower bounds. With $u=0$, equal widths and
$J_{e+v}$ imply equal heights as $Y-e-v$ stays of one strict
sign.

End the outgoing interval at a point off $T$, possible because
an arc would otherwise be repeated. There the computed $X_T-X$
has a strict sign bounded away from zero for all small $v$.
Take a short pin passage from $(0,e)$ to an off-axis point,
giving its final $u$ this same sign by the side choice. Make all
$|u|$ small enough. The other three variables have odd degree
at this final pin: the first two eliminations are simple and
$X_T-X-u$ changes sign between the outgoing endpoints. Every
other boundary root has $u=0$, so a link connects a vertical
$BD$ placement to a nonvertical one.

On any single principal connection between such witnesses
$A$ cannot move: that would put $P$ on the incoming conic,
forcing another traversal of the cap since $Y_T<s$ on the
short window and coincidence on this conic requires $Y=Y_T$.
With $A$ fixed the three other slots move. Thus $B$ moves on
a vertical and $D$ on the horizontal through its axis contact
$(0,e')$. Parallels would not let $D$ leave the axis.
The remaining pair is on one level of $J_{e'}$. At the
aligned witness the position of $P$ is the reflected cap
contact. If at the tip, the outgoing interval on this level
contradicts (12), with $e'=e+v$. If not at the tip, the
reflected contact is interior to the incoming conic traversal,
and the outgoing interval is on another nonlinear conic
transverse to it. Indeed the levels are nonzero by
$|s-e|\ne t$ and the small windows, and the two centers differ
on the axis. Apply the conic traversal test, since these are
different visits on $f$.

For a network, if the common limiting $BD$ direction is not
vertical, use the connection to it from the vertical witness
by N §3. If it is vertical use the nonvertical witness instead.
In either case this gives exactly the excluded connection on
one assignment. This proves (12)'s impossibility. $\square$

## 13. Half height between two conic tips

Use width horizontally and height vertically. In applications the
two tips below come from §3, but we give the precise local hypotheses
so that no inference about visit order or existence of a simple arc
is required. The tips $F,U$ at heights $-d,d$, $d>0$, give two
actual traversals through the axis, locally
$$
 A=(a,T(a)),\qquad P=(p,Q(p)),\qquad
 T(a)=-d+\sigma(\sqrt{r^2+a^2}-r),
 \quad Q(p)=d+\sigma'(\sqrt{r'^2+p^2}-r')
$$
with positive radii and signs $\sigma,\sigma'\in\{1,-1\}$.
Assume the two supporting conics are distinct and their vertices
at the indicated heights cannot lie on the other's germ.
Suppose a continuous passage $Z=(X,Y)$ from $F$ to $U$, $X>0$
inside, is available on $f$ in both signs of $X$, except for
finitely many changes of visit. Every change of visit at $Y=0$
is incident to a genuine conic leg of the displayed form from
the corresponding tip, with the other reflected copy unbroken
there. The passage need not be simple or have bounded variation.

**Claim.** The two tips must be exact horizontal reflections,
$Q=-T$. Every transition from negative to positive heights has
a nontrivial interval at height zero. More precisely every closed
subinterval with strict opposite end heights contains such a
closed interval with opposite signs approaching its two ends.

### A local degree

Put $B=(X_b,Y_b)$ and $C=(-X_c,Y_c)$ on the two passages, using
a reflection of the whole picture when needed. Near a time $z$
with $Y_z=0$ the equations
$$
   a+p=X_b-X_c,\qquad
   (p-a)(X_b+X_c)+(Q(p)-T(a))(Y_b-Y_c)=0
$$
determine $a,p$ near zero uniquely with odd degree by the
implicit function theorem. Retain the scalar
$$
               E(b,c)=Y_b+Y_c-T(a)-Q(p).
$$
Thus $E(b,b)=2Y_b$ and
$E(b,c)=Y_b+Y_c+O((X_b-X_c)^2+(Y_b-Y_c)^2)$ locally.
Both diagonal lengths have positive lower bounds.

No link in this box can contain a contact $b=c$ and a contact
with $Y_b$ or $Y_c$ nonzero. In fact its diagonal direction
must be constant. Otherwise G §6 and N §§2–3 give nontrivial
motion on a single principal assignment. At least one of $A,P$
moves there, putting the other on its same conic, impossible
in these small patches. Thus $AP$ stays vertical and
$Y_b=Y_c=(T(a)+Q(a))/2$ with $a=p$. For a variation of this
height away from zero, take a compact connected part crossing
a smaller height band avoiding zero, as in N §1. There is then
motion on the conic of $A$. The moving conic assertion of §4
would put $B,C$ on a horizontal line reflecting this conic
interval to the other one. That line has height zero by the
vertices of these two germs, impossible. The same argument
works starting at any vertical placement at height zero.

On an interval where both copies are unbroken there can be no
arbitrarily short strict sign transitions accumulating at $z$.
Take such a short interval for both $b,c$. The test $b-c$ gives
odd degree by restriction to the diagonal and $E(b,b)=2Y_b$.
Boundary roots have a strict height in one of the two slots.
A link between the signs must contain a diagonal contact, a
contradiction.

At a change of visit an arbitrarily short transition not of this
previous type would have strict opposite heights approaching on
the two sides. Put the incident conic leg first in time, at
negative heights, reversing signs or time as needed. Use the
through copy for $C$. Fix $c_-$ on that leg sufficiently near
$z$. Then $E(z,c)<0$ on $[c_-,z)$ by the nonzero derivative
of the conic height in width there and the error estimate above.
Let $b$ run from $z$ a very short way forward to $b_+$ with
$Y_{b_+}>0$, so $E(b,c_-)<0$ throughout. Use $c_-\le c\le b$.
The last $b$ face has odd degree by $E(b_+,b_+)>0$. All other
boundary roots are on the diagonal, by the strict exclusions.
An increasing pin test just before the last face therefore gives
the forbidden link. The sloping boundary can equally be made
rectangular by affine reparametrization of $c$ for each $b$,
using the usual independent time records on the original slots.

The two strict height sets thus have disjoint closures on any
compact inner interval with opposite end heights. Take the
closed interval between a nearest pair in these closures.
Both copies run along the row there, including its two closed
ends, since an incident conic leg rules out a change of visit
inside. The row is injectively traversed, by N §2. Write its
positive width interval as $[L,R]$, $0<L<R$.

If $T+Q$ is not identically zero, it has a strict sign near zero
off zero, by analyticity and evenness. Choose the row end
approached by that sign of $Y$ and call it $z$. Again use
the through copy for $C$ at that end. Choose $c_-$ in the row
sufficiently close to $z$. On $[c_-,z)$ we have
$$
                 E(z,c)=-(T+Q)((X_z-X_c)/2)
$$
of the opposite strict sign. Use exactly the preceding sloping
box, with this strict sign at $c_-$, to obtain the same
contradiction. This proves the claim.

### A row that fits between the tips

Consequently write
$$
              Q(x)=-T(x)=d-\sigma(\sqrt{r^2+x^2}-r).
$$
Suppose $r>d$ when $\sigma=-1$, as for outward caps centered
beyond the opposite tip. Let $w=(R-L)/2$. **The two through
conics cannot both extend strictly beyond width $w$ in both
signs.** In fact only the sign used in the test is needed beyond
a small neighborhood of zero. Choose the orientation of $X$ so
the copy of $C$ through both row ends is available. This is
possible for two caps since at a height-zero change of visit
the positive width must equal the unique positive zero of $T$.
Thus at most one of the two distinct row ends has such a change.
Use the other copy for $B$ at width $R$, with its passage
leaving the row on that end. This last phrase requires only
the one-sided passage starting at the end.

Suppose we have both conics with the stated room. Then $Q>0$
through width $w$, since an earlier or equal zero would give
a transverse crossing of the two through conics on $f$.
Take $b$ from the end $R$ to a very short off-row time and
$c$ from a short off-row time at $L$ through the row to $b$.
Choose the two off-row heights of opposite signs. Throughout
the unperturbed row the first two equations determine
$a=p=(R-X_c)/2$. Their Jacobian remains invertible, uniformly
on this compact interval. Use a small tube about these solutions
and then sufficiently short off-row pieces, so only this implicit
solution is used, with both lengths bounded below. More explicitly
one can use fixed compact subintervals in the two conic charts
containing all the displayed widths in their interiors. At zero
height difference the first two equations have exactly these
solutions.

On this solution the exact residual is
$$
 E=(1-\chi)Y_b+(1+\chi)Y_c,\qquad
 \chi=\frac{Q(p)-T(a)}{X_b+X_c}\,
              \frac{T(a)-T(p)}{a-p}
$$
using the derivative at equality. At $b$ on the $R$ end and
$c$ in the row, $1+\chi$ is strictly positive. For inward
caps $\chi\ge0$, and for outward caps
$$
 |\chi|=\frac{Q(a)}{\sqrt{r^2+a^2}}\frac{2a}{R+X_c}<1 .
$$
The positivity persists. Choose the off-row $c$ end first and
then make the $b$ interval short enough to retain the strict
sign of $Y_c$ on that face. At $b$ on the initial face all
roots have $Y_c=0$ and vertical $AP$. At all other boundary
roots except the last $b$ face we have $b=c$ or the same
zero-height condition. Thus odd degree on the last face yields
a link from a vertical zero-height placement to a placement
with $Y_b\ne0$. The constant-direction argument above applies
on the enlarged patches since the two conics remain disjoint
there. This proves the exclusion. $\square$

## 14. Two separate tests at the two row ends

Here is a reduction for a longer row in §13. The lemma below is
local to a chosen pair of signed continuations and needs neither
bounded variation nor injective paths. It describes the exceptional
links still to exclude.

Suppose the right end of the positive row at $R$ has a departure
to positive heights and the end of the negative row at $-L$ has
a departure to negative heights, each joined on $f$ to the row
itself. It suffices that the indicated signs occur arbitrarily
soon. Reverse heights or signed widths to arrange this when
allowed by the available through passages. Set $w=(R-L)/2$.
Take two actual continuations
$$
       A(t)=(x(t),-H(t)),\qquad P(s)=(u(s),G(s))
$$
with $0<x,u<w$ and $H,G>0$. At their starts the paths
$(x,H),(u,G)$ agree, in the same order, along a small arc on
which both
$$
    U(x,H)=H^2-x^2+2Rx,\qquad
    V(x,H)=x^2-H^2+2Lx
$$
increase with strictly positive derivatives in $x$. Take these
starts interior to a smooth common travel, with neither starting
point revisited on its respective short test interval. These
conditions hold on a sufficiently small inner part of the initial
conics in §13. The two later ends of the time intervals will be
called cuts. Assume each cut misses the other entire test path in
the coordinates $(x,H),(u,G)$.

**Claim.** At one of the two row ends there is a departure germ of
one of the following types.

* A vertical straight interval.
* A level interval of
  $$
          (X-x_*)^2-(Y-y_*)^2=\mathrm{constant},
  $$
  including a line when the level is zero. At a matched pair
  $(x_*,\pm H_*)$ in the two intervals, one of these two contacts
  is $(x_*,y_*)$ and gives a horizontal ray, while the other gives
  a vertical ray. The opposite-row position $(2x_*-e,0)$, where
  $e=R$ or $-L$ is the row end in question, is interior to its
  straight traversal and is not locally pure in $K$.

In the second case $x_*,H_*$ are fixed by the departure support
if nonlinear. The claim is a variant of the
broken vertical test[†](#ref-broken-vertical). The new
point is the odd degree for at least one pin without an assumed
turn, plateau condition or control of the cuts' order.

### Degree on the independent rectangle

Use the departing slot $D=(e',y)$ near $(e,0)$ and the remaining
horizontal slot $E$. When $e=R$ take $y>0$ and when $e=-L$
take $y<0$. Midpoint fixes $E_x=x+u-e'$ with compact slack
inside the opposite row. The remaining equations are
$$
         G-H=y,\qquad
         x^2-H^2-2e'x=u^2-G^2-2e'u .
$$
All lengths have positive lower bounds on roots. On either of
the two initial sides of the parameter rectangle, at small pin
distance the only possible roots are at the initial corner with
$y=0$. Indeed by compactness and the no-return hypothesis these
roots must be near that corner. Both quadratics remain strictly
monotone there with $e'$ near their respective $e$, so the other
time must be at the same start. The two terminal sides are clear
by the hypothesis on cuts.

For nonzero small $y$ deform $e'$ to $e$. Write
$\Delta U=U(x,H)-U(u,G)$ and similarly for $V$. The map $(U,V)$
is injective on the patch: the sum gives $2(R+L)x$, then $U$
gives $H>0$. At $\Delta U=0$,
$$
  (H+G)(G-H)=(2R-x-u)(x-u)
               =(2R-x-u)\Delta V/(2(R+L)).
$$
Likewise at $\Delta V=0$,
$$
  (H+G)(G-H)=-(2L+x+u)\Delta U/(2(R+L)).
$$
Thus the two degrees are those of $(\Delta U,\Delta V)$ about
small positive points on the $V$ axis and the $U$ axis,
respectively. Replace the positive continuous scale factors by
constants; no boundary contact appears since the initial sides
near the corner are strictly in the first and third open quadrants
except at the corner.

These two degrees differ by one modulo two. Near the origin the
boundary map has just the two pieces from the initial sides:
one in the first open quadrant with both coordinates strictly
increasing out of zero, one in the third with both decreasing.
The short segment joining the two positive coordinate tests
crosses the first piece just once, transversely, and misses
all remaining boundary images. This proves the odd degree.

### Necessity of a special departure

Take the odd pin from a short nontrivial way inside its row,
through the end of the row to any sufficiently early terminal
pin with the required strict sign. The odd last face forces a
link from this pin to another boundary face by N §§1–2. That
other face has $D$ on the horizontal, either the first pin
or the initial corner in the two test intervals. The latter
assertion uses the same boundary clearance for either sign
of $y$, including zero. At every such negative witness $DE$
is horizontal.

A connection on one principal assignment from the negative
witness cannot move $D$ off the horizontal. At the first pin it
would traverse a positive horizontal interval and then leave
it. At the initial corner a moving conic slot would, in the
application to §13, have to put its opposite on its own conic,
impossible. For the general smooth starts use the following
argument of the broken vertical test §3. If $E$ moves then
$E,D$ can only be the perpendicular zero pair with center
at $(e',0)$ at alignment, forcing the initial quadratic
$x^2-H^2-2e'x$ constant on a moving slot. If $E$ is fixed,
both $A,P$ move on reflected germs, forcing either parallel
horizontal or vertical lines, a reflected invariant conic,
or two perpendicular lines of slopes $\pm1$. Parallel
lines are impossible since they would either keep $D$ on
the horizontal or put $A,P$ on the same vertical. The other
two cases give a center on the horizontal and its zero pair
through $E,D$, again forcing the same constant quadratic.
This contradicts strict initial variation.

Consequently by N §3 the limiting common direction of $DE$
is horizontal. From the final pin follow its connection to
alignment on one attached assignment. If $D,E$ are the zero
pair then $D$ runs vertically. Otherwise the zero pair $A,P$
at alignment is a matched pair since $G=H$ and the quadratic
is strictly monotone in $x$ at fixed $H$. Its center is one of
these contacts, and $E$ cannot move since its horizontal meets
its assigned support in only finitely many points. Thus $D$
follows the indicated level and both the indicated straight
rays occur. Nonpurity of the $E$ position follows exactly as
in the broken vertical test §4: a stationary slot transverse
to an open pure interval there cannot be a gate and the
remaining finitely many gates cannot carry the nontrivial
motion on the stabilized assignment.

Applying this to arbitrarily short terminal pin intervals gives
an initial departure germ. More explicitly, after reducing the
window, each such vertical or level arc meets the horizontal
in the window at just its initial position, since the possible
centers are uniformly separated in abscissa from the row end.
On a component of strict required sign, the arc back to its
preceding horizontal contact is unique on overlaps, so the
component cannot return to the horizontal in the window by
injectivity on that support. Thus the initial such component
starts at the row end. The claim follows. $\square$

### Why cuts exist until the two paths match

Suppose the two exceptional outcomes have been excluded, with
the same hypotheses on the common starts and the two coordinate
ranges. Then the two paths agree up to a monotone change of time
until the end of at least one interval. Indeed if two prefix images
are incomparable by inclusion, take a cut on each prefix outside
the other. This contradicts the claim. Each path's prefix images
are strictly increasing by inclusion, since a new open time
interval contains a point visited just once on $f$. Comparable
prefixes form one chain. To parameterize that chain, integrate
minus distance to each prefix over a fixed disk containing the
two paths in its interior. This is continuous in the endpoint
and strictly increasing with proper inclusion. Thus prefixes
of equal parameter agree up to the lesser terminal value, and
the paths agree pointwise by continuity and taking limits of
newly added points.

## 15. Horizontal departures and closed height ranges

The horizontal reversal lemma[†](#ref-horizontal-reversal)
for $J_e$ holds with the other vertical traversal **closed**.
Thus on an interval of actual reflected passages
$(\pm X,Y)$ with $X>0$, assume an actual horizontal germ from
$(0,e)$, a fixed strict sign of $Y-e$ and
$$
                  2Y-e\in[c,d]
$$
for a straight traversal of this closed vertical interval. Then
$J_e=X^2-(Y-e)^2$ is monotone. A constant other traversal is
permitted: then $Y$ is constant and the result follows by
injectivity on the row.

Indeed use that proof unchanged except for the following
boundary checks. At a nonzero pin $u$ on the horizontal, its
equations (1) preclude either endpoint output for $B$. Such
equality would require $Y(a)=Y(p)$, hence $X(a)=X(p)$ by
the quadratic and positivity, giving $u=0$. Compactness gives
strict clearance at all roots for the bend test through the
horizontal part. Thus the short off-line extension in that
test still has clearance. In the corner test the only extra
boundary roots have $u=0$. These already carry the negative
prescription: the test $(u-r)(s-u)$ is negative there too.
For a fixed nonzero pin, elimination in that proof can use
an enlarged vertical interval first, excising back by the
strict clearance. No change is needed in the link analysis.

### Two caps with distinct approach heights

Suppose two terminal caps face an intervening actual reflected
passage as in §13. Use the path from the lower tip $F$ to the
upper tip $U$ and call their changes of visit the seams. These
may be chosen at $|t|$ of §3, including any conic continuations
from $|t|$ to $k_0$ in the actual passage. Its endpoint heights
are $y_F,y_U$. Suppose the axial projections of the mirror are
in two disjoint closed vertical traversals $I<J$, allowing
singletons, with $2Y\in I+J$ on the intervening passage, and
that each cap uses an origin in one and its axial companion
in the other as in §3. Use the *projected* axial intervals, so
an origin with a horizontal displacement is an endpoint by
injectivity on its comb. By §10 both tips are strictly between
the axial intervals. Assume the true intervening passage has
positive width including its ends.

We have
$$
       y_F\le0\le y_U,\qquad Q=-T .
$$
Indeed a strict crossing already on the interior of a conic
leg is excluded by the local argument of §13. Whenever a
seam lies at zero and extends through zero on the same conic
to the original mark, the same exclusion applies. Otherwise
§13 applies directly unless both changes are at the same
time. In this exception both seam heights are zero and their
common width determines both radii, giving $Q=-T$ anyway.

Denote the common radius by $r$. For inward tips put $h=d+r$,
so $T=-h+\sqrt{r^2+x^2}$. Define $\xi$ by
$$
                     -T(\xi)=\xi>0 .
$$
The two signed through conics cannot both extend strictly
past $\xi$ in both signs. Their symmetric square at $\xi$
would violate §5, taking the upper width in decreasing order
so that its height increases through the strict crossing.
Consequently both seam heights cannot vanish, since the
positive zero of $T$ is larger than $\xi$.

**The strict case $y_F<0<y_U$ is impossible.** For inward
tips the two horizontal origins are $-h,h$. The other two
axial contacts are $2y_F+h<h$ and $2y_U-h>-h$.
Thus $I=[a,b]$, $J=[c,d']$ have $a=-h,d'=h$ by the
endpoint observation. At every nonpositive height of the
intervening passage $2Y+h$ belongs to $J$, by $2Y\in I+J$.
At every nonnegative height $2Y-h$ belongs to $I$.

For outward tips put $h=r-d$. The origins are now $h,-h$
in this order, with $h>d$ by the strict separation from
the tips. Indeed the origin for the lower tip is higher
than that tip and must be in the upper interval, and
likewise for the other. The companion contacts similarly
give $b=-h,c=h$. At nonpositive heights $2Y-h\in I$ and
at nonnegative heights $2Y+h\in J$.

In either case take the continuous function which uses
$J_e$ with the lower cap's origin on $Y\le0$ and the upper
cap's origin on $Y\ge0$. The sign of $Y-e$ is strict on
each region. This function is monotone on any closed
subinterval in either region, by the closed version above.
Every switch of strict signs passes through a nontrivial
interval at zero by §13, and on this interval the function
is strictly monotone. Thus the orientations agree across
the switch. More explicitly the two strict sign sets have
disjoint compact closures, hence only finitely many alternations
in order. Cover by finitely many closed single-sign intervals
overlapping on these zero intervals. The function is monotone
on the entire passage and strictly varies somewhere. But its
two end values are both $-r^2$, impossible.

**Reduction in the equality case.** Reverse heights if needed,
so $y_F=0<y_U$. These are inward tips. Write
$$
              x_0=\sqrt{h^2-r^2},\qquad
              y=y_U,\qquad u=X_U,\qquad y=Q(u)>0 .
$$
Now $I=[-h,b]$, $2y-h\le b<-d$, so $2y<r$.
If $J$ is a singleton or has $h$ as upper end, the preceding
proof applies unchanged, including the initial nontrivial
zero interval from §13. Here that interval is needed if the
true passage never goes below zero. To verify it, take the
part of §13 from just inside the lower conic through the
first positive height in the true passage.

Only $J=[h,d']$ with $d'>h$ remains. The true passage then
satisfies $Y\ge0$. It starts with a row from $X=x_0$ to
another positive width. For clarity, if a positive height
occurred arbitrarily early, §13 would give an initial zero
interval by applying it at the seam. Take the maximal
initial zero interval. The departure from its other end
has positive heights arbitrarily soon and is unbroken
on both sides since this end is interior to the true
passage. Put $[L,R]$ for its width range and $w=(R-L)/2$.

## 16. Excluding a decreasing initial row

Continue with the last case of §15. Since the upper signed conic
through the tip reaches $u$, we have $u\le\xi$, so $y=Q(u)\ge u$.
On the entire interval up to the first attainment of height $y$,
the function
$$
                   J_h=X^2-(Y-h)^2
$$
is monotone by §15, using $2Y-h\in[-h,2y-h]\subset I$.
If the initial row goes from $R=x_0$ to $L<R$, then $J_h$
is nonincreasing. After some strict decrease on the row it
stays strictly less than $-r^2$. Thus at the first height $y$
the width is strictly less than $u$. The function
$$
                    Y-T(X)-2X
$$
is strictly negative inside the row sufficiently near the start
and strictly positive at that first height. Keep this whole
interval between the two strict signs. Its widths are compactly
inside $(0,x_0)$ since $0\le Y\le y<h$ and $J_h<-r^2$.

Use the lower contacts $A=(-a,T(a)), B=(b,T(b))$ on a compact
width interval inside $(0,x_0)$ bracketing all the indicated widths.
Take $P=(X(t),Y(t)), C=(-X(s),Y(s))$ on the upper passage over
the indicated time interval. These four passages are unbroken.
The fourth test $t-s$ gives odd degree. Indeed on $t=s$ midpoint
gives $a=b=X(t)$ by strict monotonicity of $T$, and the last
condition is the displayed square test with strict opposite
end signs. Heights separate the diagonals and the lower slots
have room at every such root. By N there is a link joining the
two signs of $t-s$ on the boundary, using the $AP$ mesh fine
first. In particular the link contains a symmetric square.

There can be no motion on a single principal assignment:
one lower slot would move, forcing its opposite onto the same
conic. This is impossible since $T$ is strictly negative on
our upper width range. Thus the entire link is in the limiting
exact-direction set by N §3, with slope $1$ on $AP$ by the
square. We can take the intermediate slopes exactly $1$ for all
sufficiently late coarse meshes by N §4. Otherwise take a
diagonal sequence of stages with different slopes from $1$ and
the same final limit.

Write the center coordinates as $\nu=Y_{\rm center}-X_{\rm center}$
and $\eta=Y_{\rm center}+X_{\rm center}$. At angle $45^\circ$
these are determined on the $P$ projection by
$$
     \nu=Y-X=T(a)+a,\qquad \eta=X+T(a).
$$
On the $C$ projection the same formulas give the interchanged
coordinates. On the entire interval of limiting represented
$t$ both coordinates are nonincreasing. In fact at each late
intermediate stage they are prescribed by these same formulas
on the interval between the extreme marked $t$ values, and
the center pairs are on countably many coordinate lines by
N §§3,5. As in N §7 each gap in marked times can use one more
line, by bridging it and interpolating through the gap. Writing
$\lambda=T'(a)/(1+T'(a))$, the differential of $J_h/2$ is
$$
   (X+h-Y)d\eta+
          \big((h-Y)(1-\lambda)-X\lambda\big)d\nu .
$$
Both coefficients are strictly positive since $h-Y>X>0$
and $0<\lambda<1/2$. On any sufficiently short time interval
this gives the order by the first-hit argument of N §7:
on a rise of either coordinate, at all first hits of the
intermediate levels the other coordinate strictly decreases.
This contradicts the countable lines. Pass the weak orders
to the final interval.

At the final stage a $t$ determines the position of $C$, and
an $s$ determines that of $P$. Thus a nonconstant continuum
moves both $s,t$. Take a small connected part through a
symmetric square with time $t_*$, reaching a sufficiently
small sphere there by boundary bumping. For $t>t_*$ on
this part we have $\nu,\eta$ weakly below their common
value at $t_*$, with at least one strict by absence of
pauses. Therefore also $s>t_*$ by the interchanged formulas,
the same strict differential signs near the square and
monotonicity of $J_h$ on the whole upper passage. The reverse
holds for $t<t_*$. If $t=t_*$ then $s=t_*$: in the level
interval of $J_h$ at the square the position is injective
by N §2. Thus on a nontrivial interval to one side of $t_*$
both times are in the ordered $t$ projection, shortening by
compactness. More explicitly, as $t$ approaches $t_*$ on
this side, every corresponding $s$ approaches $t_*$ from
that same side. The two center pairs at $t,s$ are interchanged,
so order forces $\nu=\eta$. A fixed positive-length inner part
of this interval is covered also at the intermediate stages,
where the exact same formulas apply. It gives uncountably
many distinct diagonal pairs there, impossible by the
countable lines. This excludes a decreasing initial row.
$\square$

## 17. How far the opposite tip must extend

The remaining initial row runs from $L=x_0$ to $R=x_0+2w$.
Here both $J_h$ and $J_{-h}$ are nondecreasing along the row
and a short continuation of the true passage. Indeed $I$ extends
above $-h$ and $J$ above $h$, and §15 applies to both while
$$
             0\le Y<\min\{y,(d'-h)/2\}.
$$
Thus $X$ is strictly increasing throughout this continuation.
For two positions use the convex combination of the two
quadratics cancelling the height difference at their average
height (the average is between $-h,h$). This gives $X$
nondecreasing, with equality on an interval forcing a pause.
In particular the continuation has **no vertical interval**.
It has $Y>0$ arbitrarily close to its start.

In each sign follow the actual upper conic traversal from its
tip until it first leaves its support. Denote its terminal
width in that sign by $\tau$. At least one sign has
$\tau\le\xi$ by the square test in §15.

**Claim.** Neither sign can have $\tau<w$ and $\tau\le\xi$.
In particular $0<w\le\xi$ and both signed traversals reach $w$.

Take the sign in question to be positive. Use
$A=(a,T(a))=(a,-Q(a))$ near $a=\tau$, interior to the
lower traversal since $\xi<x_0$. Use $P=(u,v)$ on a
continuation from $(\tau,Q(\tau))$. Take a short interval
from this point ending strictly off the upper conic, as
short as needed. For each endpoint sign of $v-Q(u)$ use
a pin $D=(e',Y_D)$ near a row end $(e,0)$ as follows:
$$
 \begin{array}{c|c|c}
  \text{sign}&e&\text{pin passage}\\ \hline
       + & R &\text{positive departure at }R\\
       - &-L &\text{negative conic leg from }-L .
 \end{array}
$$
Both passages are available individually even when the second
one is separated from its row by a change of visit. In each case
the remaining slot $E$ uses an open inner part of the opposite
row about $2\tau-e$. This is where $\tau<w$ is needed.

By midpoint and perpendicularity the equations become
$$
 \begin{split}
       E_x&=a+u-e',\\
       a^2-Q(a)^2-2e'a&=u^2-v^2-2e'u,\\
       v-Q(a)&=Y_D .
 \end{split}
$$
The second determines $a$ near $\tau$ simply since half the
derivative there is
$$
              h\tau/\sqrt{r^2+\tau^2}-e',
$$
strictly negative at $e'=R$ and positive at $e'=-L$.
Indeed $h x/\sqrt{r^2+x^2}$ increases to $x_0$ at $x=x_0$.
At $v=Q(u)$ the solution is $a=u$ and the derivative of
$v-Q(a)$ in $v$ is
$$
                   \frac{u-e'}{hu/\sqrt{r^2+u^2}-e'}>0 .
$$
Thus its strict sign at the last $P$ agrees with the selected
pin sign. Use a sufficiently short pin from $(e,0)$ to that
strict side. At the final pin we have odd degree by these
eliminations and the opposite residual signs at the two $P$
ends. All other boundary roots have $Y_D=0$, so a link
joins horizontal $DE$ to nonhorizontal $DE$.

On a limiting single assignment with a definite direction
change $A$ would be fixed since $P$ stays off its conic,
and all of $P,D,E$ would move. Opposite $E,D$ then require
a horizontal and a vertical, impossible by the choices of
pin, or parallels. Parallels cannot include the horizontal
witness since the two opposite supports would coincide.
In a network every connection back to the limiting common
direction is on an attached assignment by N §3, excluding
parallels already. Thus this common direction would have to
agree with both witnesses. This proves the claim.

## 18. The corner at the end of the shorter traversal

Keep $0<w\le\xi$. Choose the sign so the negative $F$
contact $(-L,0)$ has the actual through passage, along
the conic and then the row. Use
$$
 \begin{array}{ll}
 A=(a,T(a)), & P=(u,v),\\
 B=(b,y_B), & C=(c,Z(c)),\\
 Z(c)=0\quad(c\le -L),& Z(c)=T(c)\quad(c\ge -L).
 \end{array}
$$
Take $A$ near $a=w$ on the through conic, $P$ near
$(w,H)$ where $H=Q(w)>0$ on the upper traversal and its
actual continuation, $B$ near $(R,0)$ on the row and its
true departure. By §17 these are four actual intervals,
and $b$ increases strictly through $R$ with $y_B\ge0$.
Positive heights approach from the right. Only the
one-sided regularity on these two short row pieces is used.

### Eliminating two contacts

At the central tuple $a=u=w$, $b=R$, $c=-L$, put
$$
 j=\frac{w}{\sqrt{r^2+w^2}},\qquad k=L/h,\qquad
 \lambda=\frac H{L+w},\qquad
 \beta=\frac{k(1+j\lambda)}{1-\lambda k}.
$$
We have $j,k\in(0,1)$ and $\lambda(k\cdot2+j)<1$.
In fact $r>2y\ge2\xi>d$ by §15 and
$2\xi=(h^2-r^2)/h$. Thus
$j/k\le(w/L)h/r<2w/L$, giving
$\lambda(2k+j)<2H/h<1$.

For given $P,B$, solve
$$
     a=b+c-u,\qquad
     (2u-b-c)(b-c)+(v-T(a))(y_B-Z(c))=0 .
$$
The second left side after substitution has derivative in $c$
equal at the central tuple to $-2(L+w)$ on the row side,
$-2(L+w)(1-\lambda k)$ on the conic side. Hence both equations
solve uniquely with odd degree and compact room for $A,C$
after choosing the $P,B$ intervals sufficiently small.
Retain the scalar
$$
                E(P;B)=v+T(a)-y_B-Z(c),\qquad
                E_0(P)=E(P;(R,0)).
$$
These functions are continuous. The two formulas giving
$E$ on the two sides have smooth extensions across their
common face. At the central tuple their differentials are
$$
 \begin{array}{ll}
  \text{row:}& dv+j\,du-(1-j\lambda)\,dy_B,\\
  \text{conic:}&dv+(j+2\beta)\,du-\beta\,db
                   -(1-j\lambda-\beta\lambda)\,dy_B.
 \end{array}
$$
In particular both coefficients of $db,dy_B$ on the conic
side are strictly negative. These identities follow by
differentiating the two eliminated equations. At $y_B=0$
the row formula applies exactly when $2u-b\le-L$, giving
$a=u$, $E=v-Q(u)$ there.

### Negative values

No $P$ sufficiently near the central time has $E_0(P)<0$.
Otherwise move $B$ slightly into the row $b<R$. While the
row formula applies the residual stays constant. Once the
conic formula applies, the residual increases strictly as
$b$ decreases. At a fixed short distance inside the row
it is positive for all $P$ sufficiently close by the strict
derivative at the central tuple. Thus there is a simple
root with $B$ interior to the row and $C$ strictly on its
conic side. Pin $P$ on a sufficiently short nontrivial
interval about that position. Take the other windows so
the indicated interiors and the odd degree persist. The
spanning link cannot move $C$: by §4 this would reflect a
conic interval onto the line of $B$. It cannot move $A$:
that would put $B,C$ on one line with varying sum, whereas
$C$ has negative height and $B$ height zero. With both fixed,
$B$ lies on the side circle about $A$, giving only finitely
many choices, impossible.

### Positive values

Suppose $E_0(P)>0$ at times arbitrarily close to the central
one. These are on the outgoing side. Use shrinking $P$ windows
from an incoming conic point $u_i<w$ to such a positive end.
Use $B$ as pin from $(R,0)$ a very short way into the outgoing
piece to $y_B>0$. Throughout, $E$ is strictly positive on
the last $P$ face. At $u_i$ keep $C$ on its row side.
There $E=0$ on $y_B=0$ and $E<0$ for $y_B>0$ by the
strict derivative of the row formula. Therefore a link
goes from the last $B$ face to the initial $B$ or $P$ face.

Its diagonal direction is constant. In fact on any limiting
single assignment with motion $A$ is fixed since $P$ stays
off its conic. Thus $B,C,P$ move. Since $B$ stays off the
conic of $C$, this requires $C$ to move horizontally.
The perpendicular option for $B$ is impossible since $b$
is strictly increasing. Parallels cannot span the witnesses
since $B$ changes height between them. In a network every
connection back to the limiting common direction is on an
attached assignment by N §3, excluding parallels already.

Write $\theta$ for the angle of $BC$ to the horizontal,
positive at the last face since $Z\le0$. At the initial
$P$ face the angle is zero, so the other witness is on the
initial $B$ face. Thus $B$ runs on the link from the original
row end to the last pin. On a sufficiently short interval
of this projection from the row end we have $Z(c)<0$
at every member, by $\theta>0$ and the strict width gap.
There both $A,C$ are on the same nonlinear conic.

In every open subinterval of this last $B$ interval, the
walk at $B$ has a nontrivial subinterval either on a line
of direction $\theta$ or on a reflection of $T$ in a line
of direction $\theta+\pi/2$. Indeed take a smaller link
spanning an inner interval by N §1. At least one of $A,C$
moves since fixed adjacent contacts and a fixed direction
give only finitely many possibilities. Apply §4 to that
moving conic slot. Both opposite positions stay off the
conic, and the strict variation of $b$ ensures the $B$
interval in the resulting motion is nontrivial: at fixed
angle a fixed $B$ with $C$ on the conic fixes $C$, then
fixes $A$ by midpoint and direction.

But for our shrinking windows the positive angles tend to
zero. Take two different sufficiently small such angles and
an open interval common to the two initial $B$ projections
just used. Apply the subinterval assertion twice successively.
A common line is impossible and a line and conic meet finitely.
The two reflected nonlinear conics have different asymptote
directions, also impossible. This excludes positive values
sufficiently near the central time.

### Zero values

Thus $E_0(P)=0$ throughout a short continuation. This zero set
is a single graph in $u$, given by $v=Q(u)$ for $u\le w$
and the conic-side implicit solution for $u>w$, by the positive
$v$ derivatives. The passage must continue to $u>w$, since
a return on this graph would repeat an interval. Take a
short closed nontrivial pin interval strictly on this side.

At $B=(R,0)$ we now have $C$ strictly on the conic for every
pin. Keep it there by shortening the $B$ window on both
sides. The strictly negative $b,y_B$ derivatives on this
patch show that the residual is positive on the incoming
row before $R$ and negative just afterwards. Thus $B=(R,0)$
is its only zero, with odd degree. A link spanning these
$P$ pins therefore has $B$ fixed, and $A,C$ on the same
nonlinear conic. A single principal motion is again impossible
since either conic slot moving puts its opposite on that
conic. Hence direction is constant, and fixed $B$ fixes
the other positions as above. This last contradiction
excludes the increasing initial row. $\square$

## 19. One cap and a strict regular half-height crossing

For one cap at $F=(0,0)$ and a repeated ordinary end
$U=(0,1)$ write the through conic near $F$ as
$$
               T(x)=\sigma(\sqrt{r^2+x^2}-r),\qquad r>0.
$$
Here we require the opposite end $U$ off that conic, as is
automatic when the cap's origin is below $F$ or above $U$.
Suppose the intervening true passage crosses upwards through
$Y=1/2$ with $Y$ strictly increasing locally, $X=X(Y)>0$
Lipschitz there. Use **one actual visit at $U$** with its
designated arm going into a reflected passage. Both reflected
passages are assumed to continue from the crossing to their
two distinct visits at $U$ without changes of visit, staying
strictly off the axis until $U$.

Here is a necessary exact symmetry of the crossing. Write
$$
 b=(1+T(a))/2+t,\quad c=(1+T(a))/2-t,\quad
          a=X(b)-X(c).
$$
The last equation has a unique small solution $a=a(t)$
continuous and odd for all small $t$, by the small Lipschitz
constant of $T$ at zero.

**Claim.** The remaining scalar must vanish **identically**
for all sufficiently small $t$:
$$
          a(X(b)+X(c))=2t(1-T(a)).                           \tag{19}
$$
Equivalently $(a,T(a)),(X(b),b),U,(-X(c),c)$ form an
interval of rhombi with one position fixed at the visit $U$.
We do not regard (19) itself as a contradiction.

### A shrinking collection of tests

Suppose otherwise. Write $A=(a,T(a))$, $B=(X(b),b)$,
$C=(-X(c),c)$ and take $P=(p,z)$ along the designated arm
from $U$, ending a sufficiently short way off-axis. For
$t=(b-c)/2$ replace the first equations above by
$$
        b,c=(z+T(a))/2\pm t,\qquad a=X(b)-X(c)-p.
$$
Midpoint eliminates the sum of heights and then $a$ with
strict margins and odd degree by the same contraction. At $P=U$
the remaining scalar is the difference in (19), odd in $t$.
Use a sequence $\epsilon_n\downarrow0$ at which this is nonzero,
testing $|t|\le\epsilon_n$. For each $n$ after choosing this band,
choose the $P$ interval short enough that the opposite end
signs persist at the two $t$ ends. All other windows have
strict slack by the eliminations. This gives a link spanning
the pin interval. Use the full genuine through $A$ window on
$f$ and W for all slots. As in
the half-height test[†](#ref-favorable) §4, first
extend the initial $P$ face a little past the visit along
its other time side with off-support termination where
possible, and let this extension shrink. At each $n$ the
initial mark is retained by the actual extended face.

On a principal part with motion the conic slot $A$ must
stay fixed, since $P$ stays off the same conic. A single
assignment reaching the initial mark by those marked points
cannot have any motion. Indeed $P$ would have to move, hence
would have a line or conic traversal **through** the visit by
the extension rule. By the ordinary-end mark rule of
the monotone-height test[†](#ref-height-lens) §3 there is
no through line, and any such conic has vertical tangent, so
it misses the other end $F$. Choose the $A$ window small
enough to miss it as well. The opposite slot would have to
be on it.

Thus we have networks. The common direction of $AP$ tends to
the vertical as $n$ increases since all windows shrink to
the central tuple. For a fixed $n$ and the limiting common
direction $\phi$, every open subinterval of the pin projection
contains a nontrivial interval of one of the following types:

* a line parallel or perpendicular to $\phi$,
* the reflection of $T$ in a line perpendicular to $\phi$.

To see this take a smaller link spanning an inner pin interval
as in N §1, remembering the original common directions. If
some witness misses $\phi$, its connection to the exact
direction limit within this restriction is on one attached
assignment, or a nonconstant part missing the directions
altogether is on such an assignment. This uses G §6 as
in N §3. The aligned zero pair cannot be $B,C$ since both
would move with $A$ fixed, and one would give a nearly
horizontal line, impossible by the Lipschitz bound in $Y$
for all large $n$. Thus $P$ gives a line in the first list.
If the angle stays constant at $\phi$, then either $A$ is
fixed giving such a line for $P$, or apply the moving conic
assertion of §4.

Consequently the limiting common directions at these tests
are **eventually exactly vertical**. Otherwise use two distinct
sufficiently close directions on a common initial open pin
interval. Applying the subinterval assertion successively
gives incompatible supports, just as in §18. The reflected
conics have different asymptote directions.

At this vertical direction a placement has $b=c$ and then
$a=p=0$ by the equations. The final pin is off-axis. Use
N §3 to reach the vertical direction from it on a single
attached assignment. Again $B,C$ cannot be the aligned zero
pair. Thus $A$ is fixed at $F$, $P$ moves horizontally starting
from $U$, and the other two slots follow
$$
                    X(Y)^2=(1-Y)^2+q                         \tag{20}
$$
for a fixed $q$, with $q=0$ allowed. Indeed the only axial
contact on this pin interval is $U$ and the fixed $A$ is
the other axial slot at alignment. The midpoint equation
$b+c=1$ shows that both sides of the height $1/2$ are
traversed on (20), since at the final pin $b\ne c$.

### Terminating (20)

Take the sign of the horizontal departure along $P$ to
be positive. We have an initial family with $A=F$, $P=(p,1)$
and
$$
 \begin{split}
       b&=1/2-t,\quad c=1/2+t,\qquad t>0,\\
       p&=\sqrt{q+(1/2+t)^2}-\sqrt{q+(1/2-t)^2}.
 \end{split}                                                   \tag{21}
$$
Extend $B,C$ maximally on their respective supports in these
directions, and $P$ maximally along the positive horizontal,
using actual time intervals. When $q>0$ the graphs on their
respective sides of the axis are defined for all heights and
the formula for $p$ is strictly increasing in $t$, with values
in $(0,1)$. When $q\le0$, $C$ ends before its abscissa
can reach zero. Indeed in increasing height it is traveling
toward $U$ on its true passage. A hit at
$1-\sqrt{-q}$ is impossible for $q<0$ and in the line case
the approach to $U$ would have slope of magnitude one,
contrary to the horizontal germ on the reflected passages.
Up to the maximal ends the formula for $p$ is again strictly
increasing, and $p<1$ since the difference of the two
squared widths is $2t<1$ and each width is positive.

Keep $A$ on a sufficiently short through interval. On these
supports every root still has $a=0$. In fact equality of
the two levels (20), together with midpoint and
perpendicularity, gives $2a(X(b)+X(c))=0$. Thus the entire
root locus on the chosen portions is given by (21).
This elimination is simple. In particular on an initial
$P$ face with $p>0$ small and $B,C$ starting slightly
earlier in (21) there is one root of odd degree. All roots
are at a strict angle from the vertical and from
$45^\circ$, since the compact interval used has $0<p<1$
at the roots and $A=F$. Both lengths have a positive
lower bound.

Continue $P,B,C$ just past the far ends to off-support
terminations. All these strict exclusions persist, and
the initial root is unchanged by compactness. As in
the termination proof[†](#ref-conic-reversal)
§§3–4 a link must go from this first face to another
boundary face. Near that first face the root is unique
for each pin by (21), with strictly varying angle. A network
is impossible: restrict to a short inner pin interval here
away from the limiting common direction. On the resulting
attached assignment the moving $P$ would have to lie on
a horizontal interval, impossible at the strict oblique
angles, also away from $45^\circ$. On a single assignment
the three initial motions stabilize their supports, so no
off-support termination can be reached. This proves (19).
$\square$

## 20. A crossing past the marked end of a cap

We return to a terminal $BC$ cap of §3, now with the axis vertical.
Translate its origin to zero and reflect if necessary, so that
$$
 T(x)=(x,L(x)),\qquad L(x)=\sqrt{r^2+x^2},\qquad
 m=T(t),\quad m'=T(-t),\quad s=L(t),\quad t>0 .
$$
The collapsed $B,C$ positions are $m$, with **different times**.
Write $B$ for the right-hand contact at alignment, $C$ for the
left. Thus $C$ travels on $T$ from $m'$ through the vertex to $m$.
The aligned width at the original mark is $k_0\ge t$. At the
collision the supported pair is $(2t,0),(0,2s)$.

We use a residual choice at the vertical gates. For each listed conic
in these coordinates, regard any $x$ in a compact interval in
$(0,\infty)$ at which $T(x)$ belongs to $K$ but is not locally
a free open interval of that conic as bad. The bad set is closed
and nowhere dense by C Theorems 4–6. Exclude from the vertical
gates the ordinates $2L(x)$ of such points. This keeps residual
choices, by local strict monotonicity. Include the reflected
choices of frames. Also exclude every listed frame origin for
a mixed assignment. Only countably many lists are needed, since
the conic is listed by its nontrivial traversal. As in W take
sections at all successive choices.

**Claim.** There is a genuine trace on $T$ through $m'$. There are
also intervals of $T$ in $K$ arbitrarily close to $m$ on the
side $x>t$. In the through assertion one can require bracketing
limiting ends on both sides of
$m'$ in the through assertion.

In the application where the unbroken passage through $m'$ does
not follow $T$ initially past $m'$, the gate choices just given
suffice as stated. More generally if it does follow $T$ initially
on that side, we use ordinary $f$ intervals there and require a
genuine through trace only if $m'$ is not a gate. A gate in the
interior of a free conic interval already has such a trace by
first exit.

To check the claim use the stage pieces on single attached
assignments in §3, including their witnesses in the exact
direction. These may be the closures of components outside
the exact marks, since such a component starting at an
unmarked witness reaches a mark in its closure by boundary
bumping. Each connected part outside the marks belongs to
one assignment by G §6, fixed throughout the component by
overlap and then up to the closure. Equivalently take a limit
at the **fixed stage** of connected parts terminating at
distance tending to zero from the marks, retaining a nonconstant
part, using N §2 for stabilization there. A limit with positive
mark and the indicated cap has nonconstant motion, so all
sufficiently late pieces use the indicated exact assignment
on a subsequence by N §2. Hence they have a mark
$$
 B=T(k_j),\quad C=T(-k_j),\qquad
       (0,0),\quad (0,2L(k_j)),\qquad k_j\longrightarrow k_0 .
$$
Here and in this argument one can keep actual fixed-stage
marks in taking the compact limits. Gate incidence is closed.

Suppose $k_0=t$. In the limiting $B$ projection there is
just one visit at $m$, by injectivity on its conic interval.
This allows a possible excursion to the larger-width side.
By compactness the $B$ times at positions tending to $m$
converge to that one visit. Thus for all late stages the
corresponding small $B$ time window is separated from the
incoming $C$ time window at $m$, with both intervening arcs
of fixed positive diameter. At any such fixed stage this $B$ projection cannot
contain an interval of $T$ just below $t$. Indeed the whole
short incoming $C$ interval of $f$ is present in the limit of
the corresponding contiguous subpaths at that **same stage**,
by lifting from all later stages as in Steps, “A surviving
visit inside a bridge”, observations 1–4. One can also lift
the two ends of a slightly larger time interval from the final
contours. Every retained position between them lifts on the
same subpath up to vanishing join errors. Use N §2 for the
contiguous approximation of the $B$ projection. This would
give a common free arc forbidden by W §4.

Consequently $k_j<t$ is impossible. If $B$ moves on the
piece one has just such an interval. If fixed, it must
be a gate, since the nontrivial one-gate principal motion
moves all three other slots. Indeed along a nonconstant
connected piece off alignment the finite closed gate cover
supplies a nonconstant one-gate part. There is no moving
mirror off the common direction, by G. A gate on $T$
strictly below $t$ in the indicated interval is on the
incoming $C$ passage, with unique last time there by
Steps, observation 3, also impossible. Equality $k_j=t$
is impossible too when $m'$ is not a gate. Neither $m$
nor $(0,0)$ can gate, and $(0,2s)$ was excluded since
$m$ is a repeated position.

In particular in the case of a change of support at $m'$
one has $k_j>t$ at a sufficiently late **fixed** stage.
The $C$ projection then runs over a whole interval of $T$
through $m'$. By the contiguous approximation in N §2,
trim at levels on either side, closer than the distances
to all the finitely many gates at that stage. This gives
the genuine through trace. For the right extension use
the $B$ projection. It supplies a point of $T$ above $t$
arbitrarily close to $t$ in the late-stage limit. It also supplies an interval on that side,
since the projection either moves or is a gate as before. For
$k_0=t$ this does not by itself supply the entire
connection to $m$, while for $k_0>t$ the interval $[t,k_0]$
already occurs on $f$.

## 21. Exterior excursions along a genuine strictly convex conic

Here $T$ is any interval interior to a genuine traversal of a
nonlinear rectangular hyperbola. Near an interior point use a
small-slope representation $(x,f_0(x))$ with $f_0''>0$.
Put
$$
       H(x,y)=f_0(x)-y.
$$
We use $f$ for the walk, as before. The neighborhood can
be chosen so that $K$ has $H\ge0$ there. Indeed C, Appendix T3,
gives three contacts on the graph for each sufficiently shallow
point of negative $H$. With this point fixed, the equations have
invertible derivative in the three graph parameters. All three
are genuine, impossible.

**No passage between different contacts.** Any passage of $f$
in a sufficiently small neighborhood with $H>0$ except at its
two ends on $T$ has **the same position at both ends**. Thus a
passage from one contact to another in the neighborhood already
contains the intervening conic interval in its image. The same
statements hold on a genuine passage, using its limiting
positions and arbitrary trimming.

The following comparison proves this. Fix bounds
$$
 |f_0'|\le 1/100,\qquad 0<f_0''<M_0,
$$
with reserve of domain much larger than the neighborhood.
Take $M>4M_0+1$. Suppose $X=(x,f_0(x)-D)\in K$ with
$D>0$, and let $(u,f_0(u)-h)$ run on a passage starting
on $T$ and staying on the side $u\ge v>x$ up to a first
hit $u=v$. Then
$$
        v-x>20D \quad\Longrightarrow\quad
                       h(v)\le D+M(v-x)^2.                    \tag{22}
$$
The notation $h(v)$ refers to that particular hit, without
requiring $u$ monotone. Shorten the whole neighborhood so
$M|u-x|<1/100$ everywhere. One can also reverse the coordinate.

Write $Y=(u,f_0(u)-h)$ and $d=u-x$. If (22) fails, stop at
the first $h=D+Md^2$. From the start to this stop use the
two contacts
$$
             B=(x-w,f_0(x-w)),\qquad
             A=(u-w,f_0(u-w)),\qquad d/2\le w\le2d .
$$
Here the horizontal part of $A-B=Y-X$ has been eliminated.
The equation $|B-X|=|Y-X|$ has a unique solution for $w$
in the open interval, with strictly positive derivative on
the left. Indeed $D/d<1/20$, $|h-D|/d<1/20$, and the
horizontal component alone gives the upper bound. The
vertical part of $Y-X-(A-B)$ is
$$
 D-h+f_0(u)-f_0(x)-f_0(u-w)+f_0(x-w).
$$
The last four terms have sum strictly between zero and
$2M_0d^2$. Thus there are strict opposite signs at the
two ends. This gives odd degree with $X$ fixed. One may
use full independent intervals for $A,B$ and restrict to
the indicated range of $w$ in computing the local degree.
Equivalently use $w/d$ as interval coordinate and include
a small error interval in the horizontal output for $A$,
then excise. Genuine traversal with backtracking can be
trimmed to bracket the compact ranges and straightened in
graph coordinates with these clearances. All solutions have
positive area: $A\ne X$ since $H(X)>0$, and $B\ne Y$ by
abscissa.

For precision with arbitrary backtracking one can work on
fixed genuine parameter intervals, using the abscissas of
the contacts on the actual paths in the restriction on
$w/d$. The negative shift solutions are separated from
all others by the two cleared levels $w/d=1/2,2$. Their
mod-two count is preserved in straightening because the
two endpoint signs and this separation are uniform. The
same restrictions hold through sufficiently close actual
approximations.

An odd count with $Y$ genuine is impossible. For $Y$ on
$f$, vary $X$ on a sufficiently small genuine pin passage
to a positive distance, keeping $H(X)>0$ and all strict
margins. Such passages follow by first exit. The same degree
persists and gives a connected positive first-limit family
spanning the pin by N §§1–2. Only $Y$ can be a gate, so it
is fixed at that stage. The other three slots are genuine,
with $A,B$ on the exact conic. A one-gate principal motion
would move $B$ on that conic with opposite $Y$ off it, or
would move $A$ with opposite $X$ off it. The latter alone
is impossible. A mirror interval cannot move either required
conic slot on a line. In a moving tangent part at the gate,
its opposite $B$ could not move on the gate line, and if
fixed then $A$ again lies on a line. Thus G §5 allows no
motion, proving (22).

Now suppose the two contacts have abscissas $a<b$. Take
an intermediate level $z$. For each $v\in(a,b)$ use the
first hit from the $b$ end. Write $\delta=(z-a)/n$.
The first step of (22) gives $h(a+\delta)\le M\delta^2$,
by taking exterior pins tending to the $a$ end. Use each
first hit as the next pin. All depths are positive by the
hypothesis on the passage. At step $j$ the depth is at most
$jM\delta^2$, since the gap $\delta$ is more than twenty
times the preceding bound if $20M(b-a)<1$. In particular
$h(z)\le nM\delta^2$ for every $n$, impossible. This proves
the first assertion. For the second, every open component
of the times off $T$ between the two contacts has equal
ends. Replace the passage there by this constant value.
The resulting path is continuous by uniform continuity
and takes values on $T$, proving the assertion about its
image.

Here is a consequence used below. Put an interior contact at
abscissa zero. If $T$ has nonpure positions of $K$ at abscissas
$x_n>0$ decreasing to zero, any sufficiently small passage of
$f$ from zero that misses $T$ afterwards must satisfy
$$
                  u<0,\qquad 0<h\le M u^2 .                   \tag{23}
$$
Indeed take exterior pins approaching $T(x_n)$ and reverse
the abscissa in the proof of (22). Up to the first hit of
$x_n$ this gives $h\le M(x_n-u)^2$ **at every time**.
For a prescribed time before a first hit there is a positive
minimum gap up to that time. If the bound failed, use this
gap in the proof and stop at the first equality for a pin
sufficiently close to $T(x_n)$. Thus the passage cannot hit
$x_n$ since its depth is positive. Let $n\to\infty$.

## 22. The other active anchor at the cap

Use §20 with the support change at $m'$ and its counterpart at
$m$. Assume the two outgoing reflected passages use positive
width, and take a short initial part, writing the right position
as $Q=(x,y)$ and the left as $\bar Q=(-x,y)$. At $m'$ the
incoming conic and the outgoing passage are consecutive parts
of one time interval, whereas at $m$ they are at different visits.
We suppose
$$
 \begin{gathered}
             g\ne 0,s,\qquad b_*=2s-g
       \text{ is interior to a vertical traversal of } f,\\
             D=(u,z)\text{ is a side of an actual visit at }(0,g)
       \text{ with off-axis positions arbitrarily early},\\
             J_g=x^2-(y-g)^2\text{ is monotone on the initial part}.
 \end{gathered}                                                 \tag{24}
$$
These are local hypotheses. In particular we do not here use
such monotonicity through a terminal switch. Suppose that $Q$
does not follow $T$ initially. Then:

1. Throughout a sufficiently short punctured initial interval
   $J_0(Q)>-r^2$.
2. There is a genuine interval of $T$ **from $m$ in the direction
   of increasing abscissa**. The matching interval beyond $m'$ is
   locally pure in $K$ throughout a punctured neighborhood.
3. All sufficiently early off-axis positions of $D$ have one
   sign, and their off-axis intervals start at $(0,g)$.
   The outgoing $Q$ has a one-sided tangent at $m$. With
   $\kappa=\operatorname{sgn}((g-s)/g)$ these are given by
   $$
    \operatorname{sgn}u=-\kappa,\qquad
    \operatorname{sgn}(x-t)=\kappa,\qquad
    \frac{y-s}{x-t}\longrightarrow \frac{t}{s-g}.             \tag{25}
   $$
   In particular the departure at the seam is transverse to the
   incoming hyperbola, even without derivative assumptions.

### Two local pin tests

We first describe what a genuine conic slot forces. Reflect
left and right as needed, writing $X=(x,y)$ for the arbitrary
nearby position near $m$, $V=(-q,L(q))$ for a contact near
$m'$ and $D=(u,z)$ for the departure in these coordinates.
The fourth slot is $F=(0,b)$ on the vertical. We may reflect
the test when the genuine slot is at $m$, giving the same
formulas with $u$ negated. The opposite pairs are $X,V$ and
$D,F$. At midpoint and perpendicularity,
$$
 \begin{aligned}
  b&= y+L(q)-z,\qquad  u=x-q,\\
  L(q)&=y+\frac{x^2-y^2+r^2}{2z},\\
  x^2-q^2&=(x^2-y^2+r^2)\left(1-\frac{y+L(q)}{2z}\right).
 \end{aligned}                                                  \tag{26}
$$
The formula determining $q$ from $X,z$ is simple with a
unique positive solution in the patch. For $X$ exterior to
$T$ the required $u$ therefore has sign $\kappa$. Use a
departure with this sign, starting on the axis at $g$ and
strictly on this side up to a short fixed terminal time.
For the moment one may replace $g$ by any sufficiently close
initial height $g'$ and $b_*$ by $2s-g'$. The genuine slot
can be required in either of these ways:

* the computed $q$ is always in a genuine interior;
* it can cross a single division $q=t$ between two genuine
  intervals, but **no** simultaneous solution with $q=t$
  occurs on the chosen compact pin interval.

It suffices on either punctured side that each point is
interior to a genuine crossing on $T$. Indeed the compact
conic windows can then use finite chains of such crossings
with joins in free intervals of $T$ at generic gates, by
C Theorem 4 and the section choices of G. Interior to a
genuine crossing means that the passage contains intervals
on both sides of that point, confined to the conic. One
can trim it between prescribed levels in the conic coordinate.

For any fixed $X$ sufficiently near $m$ on the strict
exterior side the remaining equations have odd degree.
Use a short vertical interval with slack and a conic width
interval bracketing all the computed $q$. Solve the two
displayed eliminations for $b,q$. The residual $u-x+q$
changes sign since $u$ starts at zero and at the other end
its absolute value exceeds all the required displacements.
Both lengths and orientation are cleared. In the second
case one may first compute on the full conic interval and
then excise separately to the two punctured sides. In
particular no artificial join between them is needed to
apply the degree test.

On every sufficiently short closed interval of such pins
on $f$ the positions $X$ lie in the reflection of $T$ in
one line through $(0,b_*)$. Here $b_*$ refers to the
starting height actually used. To check this, use W for
$X,D$. Use W for $F$ with the replacements of S §3, so
every part away from $(0,b_*)$ is genuine and exactly
vertical at late stages. The replacement is possible by
C Theorem 5 as in that proof, since this is interior to
one vertical traversal. Take the conic slot genuine or
use the indicated chain with only generic conic joins.
A connected positive family spanning the pin interval
is necessary by N §§1–2. In the excision case use both
pieces in the sum of degrees, or take a pin with odd
degree on one piece and shorten the pin interval.

At a fixed late stage there is no principal motion. Either
$V$ must move on $T$ with its opposite off $T$, or $V$ is
a generic nonlinear gate on $T$, again requiring its opposite
on $T$ by G §§2–5. Hence the angle is constant and so is the line of
$DF$. Indeed a gate on it determines it, and a gate at $X$
determines $V$ up to finitely many choices by intersection
of $T$ with the opposite line, since the direction is fixed.
Outside the resulting finite list of lines a gate at $V$
alone is possible. On each connected part there $V$ and
$X$ are fixed by the nonlinear gate rule of G §5. If the
line coordinate varied, take a smaller connected part
crossing an interval avoiding the finite list. In the
limit this line is not vertical since $u$ is bounded away
from zero on the compact root set. Thus $F$ is fixed. If
it were different from $(0,b_*)$, the same would be true
at sufficiently late stages, with $F$ genuine. A gate at
$X$ or $D$ would then leave at most finitely many choices
for the whole tuple: in the second case $V$ is restricted
to a line by the fixed midpoint and direction. The same
connected-part argument for a possible gate at $V$ alone
precludes spanning the pin. This proves the reflection
claim.

For $X$ near $m$ this line is uniquely prescribed among
the near-vertical lines through $(0,b_*)$. In fact the
equality of distances to $F=(0,b_*)$ determines $L(q)$
near $s$, since
$$
     |V-F|^2=2L(q)^2-2b_* L(q)+b_*^2-r^2
$$
has derivative $2g$ at $s$. Let $\phi(X)$ be the small
signed tilt from vertical of the bisector of $X,V$ so
obtained. This is smooth, and $\phi=0$ precisely on $T$.
Its transverse derivative there is nonzero: a varying
line through $F$ rotates the reflected point with velocity
normal to the conic up to a nonzero factor, since the
squared radial coordinate just differentiated has nonzero
derivative along $T$. In particular $\phi$ is locally
constant on the strict exterior pin intervals admitting
the above test.

### The two conic intervals

At $m'$ the genuine crossing in §20 gives $J_0\ge-r^2$
by §21. Distinct contacts with $T$ imply the entire
intervening time interval follows $T$. Indeed in each
open gap the two ends agree by §21. The function $J_g$
would be constant on such a gap by monotonicity. Locally
its level is an injectively traversed conic or line,
precluding a return. This works also for two identical
contacts. Since there is no initial conic interval, the
outgoing passage therefore has strict $J_0>-r^2$ as
claimed.

If $D$ has arbitrarily early positions with sign $\kappa$,
take a short departure with that sign from its last axial
contact, using $g'$ if necessary. The first genuine case
of (26) applies right up to the seam on the punctured
outgoing passage. Constancy of $\phi$ and its limit zero
contradict strict exteriority. Therefore only the opposite
departure sign occurs. Take any such short departure,
reflecting the test. At present only $q<t$ is known to
be available near $m$. Indeed each compact inner portion
of the incoming piece belongs to a single exact $C$
projection on $T$ at a sufficiently late fixed stage in
§20. Away from the finitely many gates trim on the
genuine pieces. A gate itself has a free interval and
hence a genuine crossing there.

We claim that the left conic interval beyond $m'$ is pure
throughout a punctured neighborhood. Otherwise (23) applies,
using the reflected tangent coordinate pointing toward larger
$q$. Thus in the right coordinates every outgoing position
satisfies
$$
     x<t,\quad x^2-y^2+r^2=O((x-t)^2),\quad
     y=s+(t/s)(x-t)+O((x-t)^2).
$$
Here the tangent reversal in (23) gives the first inequality
and the quadratic normal bound gives the expansion. In
(26) the computed $q$ is then strictly below $t$ for every
$z$ in the chosen small range. Once again $\phi$ must stay
constant on the initial punctured interval, impossible.

To get an actual right interval past $m$ use $k_j>t$ in
§20 and the exact marks at that stage. Fix a small
$\eta>0$ with the left conic pure for $t<q\le t+\eta$.
Among all exact marks retain as good those having
$C=T(-q)$ with $t+\rho<q<t+\eta$, for $0<\rho<k_j-t$.
They form a relatively open subset of the marks. The other
marks form a closed set, nonempty for late stages since
we are considering a link reaching another end away from
this neighborhood. For example an aligned collision
witness or its neighboring marks cannot approach a
positive tuple in this small patch. If necessary one can
instead assume explicitly that a second exact mark outside
the patch is available.

Take the component from the mark at $k_j$ staying at
distance at least $\lambda$ from the bad marks in the
compact stage data, for sufficiently small $\lambda>0$.
It reaches that distance. Both of its projections $B,C$
lie on $T$. This holds at every good mark. For an
unmarked member take the component off the marks
within this continuum, whose closure reaches a good mark.
It uses one attached assignment. A neighborhood on the
unaligned side of that mark still has $C$ in the pure
conic patch. In a nonconstant one-gate principal motion
there $C$ must move in the patch or be a generic gate
there, so the assignment gives $T$ in both positions.
Such a motion exists arbitrarily near the mark on the
component: take a subcontinuum across a small nonzero
angle band, using N §1 and the finite gate cover. The
same conclusion applies throughout the component.

Let $\lambda$ decrease to zero at fixed stage, retaining
the projections and the witness at distance $\lambda$.
One obtains a continuum on $T$ reaching a bad mark.
At this new mark $q\le t+\rho$ or $q\ge t+\eta$, using
positive width and the same branch. The second choice
cannot occur for arbitrarily late stages. Otherwise take
the second limit of these continua, retaining times.
The $C$ projection traverses $T$ from the time at $m'$
past $m'$ toward greater widths. Neither side of that
time is available for this traversal: one follows $T$
toward smaller widths, the other immediately leaves $T$.
Use N §2 and no pauses.

Consequently at a sufficiently late fixed stage take
$\rho\downarrow0$. In the resulting continuum the $B$
projection on $T$ contains $[t,k_j]$ in its abscissa.
By the contiguous passage property in N §2 and finitely
many stage gates, trim to a genuine passage in $T$ from
$m$ to some larger abscissa. This proves assertion 2.

### The forced direction

Use (26) with the reflected sign and now both genuine
sides of $q=t$. Denote the chosen short departure by
$D=(u,z)$ again in the original coordinates, starting
at $(0,g')$. For reflected contacts a root with $q=t$
requires
$$
                x=t-u,\qquad J_z(Q)=J_z(m).
$$
These equations define a compact arc image $E$ in the
patch when $D$ runs from the initial to the terminal
pin position, using the unique nearby ordinate in the
second equation. In fact only continuity of the image
is needed. As $Q\in E$ approaches $m$, its preimage
tends to the start since $u$ has strict sign elsewhere.
Thus
$$
     \operatorname{sgn}(x-t)=\kappa,\qquad
       y-s=\frac{t}{s-g'}(x-t)+o(|x-t|)
                                      \quad(Q\in E\setminus\{m\}).
$$
The ray in this formula is transverse to $T$. On each
open gap off $E$ in the outgoing passage, $\phi$ is
constant by the second case of the pin test. Such a
gap cannot start at $m$, since the passage is strictly
exterior. On a gap with both ends in $E$, the two ends
therefore lie on one small reflected conic graph, with
bounded slope, and all intermediate abscissas lie
between theirs by injectivity. Moreover as the gaps
approach the start, the two values of $x-t$ at their
ends have ratio tending to one. Indeed $\phi$ has the
same nonzero first-order coefficient in $x-t$ on both
ends by transversality. This gives the displayed ray
asymptotics on the entire outgoing passage.

They hold for each sufficiently small departure under
consideration. Hence each must start at $g'=g$.
This proves (25), allowing a priori returns at the
departure. $\square$

## 23. Directions at the split visit

Keep (24) and the support change of §22. The following further
restriction holds on **all** of $K$ near $m$. Use tangent
coordinates at $m$ with first unit vector $(s,t)/\sqrt{s^2+t^2}$
and second unit vector $(t,-s)/\sqrt{s^2+t^2}$ pointing to the
exterior of $T$. In these coordinates write the transverse
outgoing ray of (25) as $(k,1)$ up to positive scaling. Thus
$$
                   k=\frac{s}{t}-\frac{s^2+t^2}{tg}.
$$
Apart from $T$ itself, every limiting direction at $m$ is
the outgoing ray, with a possible second ray $(-k,1)$
when $k^2=1/3$.

### The side and the tangencies

In the chosen neighborhood $K$ lies on $T$ and its exterior.
To see this, use the unreflected test of (26) with the initial
departure sign $-\kappa$ and pins of the opposite, interior
sign $x^2-y^2+r^2<0$ near $m$. The slot at $m'$ is genuine
throughout. The same argument forces $\phi$ constant on every
sufficiently short genuine pin passage on that side. Indeed
take a passage between two positions with separated values
of $\phi$ if it varies, using the pin test of N §1. A constant
$\phi$ is impossible on passages with those two end values.

A sequence of such interior positions tending to $m$ would
give first-exit traces from them up to the boundary of a
fixed small disk about $m$, each entirely on its own fixed
reflection of $T$. Here the tilt is constant up to exit:
otherwise take a subpassage across two intermediate levels
of tilt on the same strict side, before the first return
to zero tilt. This uses actual passages, so it does not
require parametrizations of the traces. The first-exit traces
have size bounded below but their nonzero tilts tend to zero.
After passage to a subsequence they approach a nontrivial
interval on $T$. In its interior choose a free conic patch
by C Theorem 4. Distinct nearby reflections cannot run across
it. This is impossible, since the radial transversality in
§22 makes different tilts disjoint in the small disk.

Next no exterior positions can approach $m$ tangentially.
In this paragraph reverse the sign of the second coordinate
so the conic is a strictly convex graph $y=f_0(x)$ with
$f_0(0)=f_0'(0)=0$. Write such a proposed exterior pin as
$X=(x,f_0(x)-D)$, $D>0$, $D=o(|x|)$, taking $x>0$ after
reflection. Use the outgoing arm from zero for
$Y=(u,f_0(u)-h)$, up to the first $h=2D+Mx^2$ for a
large fixed $M$. Throughout this part $|u|=O(h)=o(x)$
by transversality. Choose the two genuine contacts
$$
        A=(x+w,f_0(x+w)),\qquad B=(u+w,f_0(u+w))
$$
with $A-B=X-Y$, $|B-Y|=|X-Y|$ and $x/2<w<2x$. As in
(22) the length equation determines $w$, here $w/x\to1$
uniformly. The vertical residual
$$
           h-D-f_0(x+w)+f_0(u+w)+f_0(x)-f_0(u)
$$
is negative at zero and positive at the final $h$ by the
bound on $f_0''$. Both contacts lie strictly on the same
punctured side of the genuine conic. They cannot coincide
with either of the opposite contacts on the root set:
$B$ differs from $X$ since $X$ is off $T$, and $A$ differs
from $Y$ in abscissa. Vary $X$ on a short genuine pin passage
and apply the same one-gate argument as in (22), impossible.

### Two tangent tests

Scale about $m$ by small positive factors $\rho$ in the
original tangent coordinates with exterior above the line.
Suppose positions of $K$ converge after division by $\rho$
to $(a,1)$, distinct from $(k,1)$. The two punctured
horizontal half-lines can be tested genuinely in every
compact inner interval by the two genuine passages of
§§20–22 (with a clarification below). For the ray $(k,1)$
use W, at the fixed scales before letting $\rho\to0$.
Arbitrary prescribed positive heights in compact ranges
can be bracketed with uniform $o(1)$ position errors from
the ray at that scale, allowing backtracking, by (25).
Thus we may use transverse tests on these tangent rays
and pass to limits of any required links.

First,
$$
        |a-k|\le 1\quad\text{or}\quad
              a=-k,\quad k^2=1/3 .                           \tag{27}
$$
If $|a-k|>1$, translate $(a,1),(k,1)$ to the horizontal
by $(\pm\sqrt{(a-k)^2-1},-1)$. If for either sign both
target abscissas are nonzero, the three-variable test is
transverse by the height and the strict derivative in
common shift. Use the two genuine conic positions and
the one W slot on the outgoing passage. Vary the pin a
small distance on a genuine trace at the given scale.
As in (22) the only eligible gate is on the outgoing
passage, and the two genuine conic positions exclude all
the possible one-gate motion. If both signs have a zero
target they give precisely the exception in (27).

For the next test we need only the two conic contacts
separately at punctured positions. For clarity about (27),
each compact scaled portion of the incoming side need not
be one genuine crossing uniformly down to zero. As in §22
use a finite chain there on $T$ with generic nonlinear
gates. In a link using the two conic positions and their
opposites off $T$, no one-gate principal motion is possible
even with these gates by G §§2–5. The mirror alternatives
cannot give pin motion either. At a one-gate part with
fixed opposite pair the other pair lies on a line and
contains a position on the exact conic, precluding
motion. The tangent-gate alternative is possible only at
the outgoing slot, with its opposite on the conic and
thus unable to move on a line. This excludes nonconstant
one-gate parts, so also excludes a spanning connected set.

We show that $|a-k|<r_0=\sqrt{1+k^2}$ is impossible.
Use the pin $X=(a,1)$ and horizontal position $T_*=(a-k,0)$.
Write $l=(k,1)/r_0$, and let $V,W$ be the two positions
on the ray of $l$ obtained by translating $T_*,X$
respectively to this ray with common displacement having
longitudinal component
$$
             d=\sqrt{r_0^2-(a-k)^2/r_0^2}.
$$
Both ray coordinates are strictly positive since
$d>|k(a-k)|/r_0$. Also $X-T_*=r_0 l$. The opposite pairs
are $X,V$ and $T_*,W$. The midpoint equation fixes the
abscissa of $T_*$ by transverse projection and fixes the
longitudinal difference. The remaining length equation
has nonzero derivative $2d$. Thus the pin test has odd
degree, persisting through a genuine pin passage with a
small **fixed** displacement in scaled coordinates.

Here use W for both ray slots. Again at the fixed unscaled
tests, before taking $\rho\to0$, there is no principal
motion, since the $T_*$ slot uses the exact conic with
opposite off it. This uses either a genuine interval or
the generic conic chain. In the resulting fixed angle the
line of $XV$ is constant. A gate there fixes the line,
and a gate at $W$ fixes $T_*$ up to finitely many choices.
A generic nonlinear gate at $T_*$ alone cannot move $W$,
as in §22. Passing to the scaled limit gives a line through
$X,V$ carrying a nontrivial range of $X$. We can make the
test neighborhoods as small as required. The angle of this
line stays away from $l$ by transverse separation, so $V$
is fixed in this limit. Midpoint now requires $W,T_*$
both to move, and they are interchanged by reflection in
that line.

This reflection is impossible for the model, with uniform
slack on a small neighborhood. In the $l$ frame the vector
$V-X$ has longitudinal component $d-r_0$ and transverse
magnitude $|a-k|/r_0$. The ratio of these absolute values is
$$
       \frac{|a-k|}{r_0(r_0+d)} <
                 \frac{1}{r_0+|k|} .
$$
The right side is the smaller of the two ratios for
bisectors of $l$ and the horizontal, with equality at
$|a-k|=r_0$ in the formula on the left. This proves the
assertion.

### A remaining endpoint of the inequality

Together the two tests give the desired result except
when $k=0$ and $a=\pm1$. In this case the only three
allowed slopes $x/y$ are $0,\pm1$. If either additional
direction occurs, its entire initial ray occurs in a
local tangent limit. Indeed the punctured angular sectors
of those three directions and the two horizontal directions
are separated in a sufficiently small disk. A short path
in $K$ from a point in the sector to zero, trimmed before
the first hit of zero, stays in this sector. Local
connectedness supplies such paths. At successively smaller
scales the angular errors on compact annuli tend to zero.
Thus the tangent limit contains one horizontal ray, the
vertical ray and the proposed diagonal with unequal
successive gaps in an open semicircle, using the horizontal
opposite to the sign of $a$. The three-ray test of C §9a
applies also in the local tangent limit: use C Appendix
T1 on all scaled translations of the model along its
rays, choosing the contacts in genuine intervals by the
open dense assertion there. This gives the contradiction
and completes the direction restriction.

## 24. Two genuine transitions at the split

Here and in §25 keep the assumptions of §22 and assume only
one exterior direction in §23. In particular the argument
applies whenever $k^2\ne1/3$. Near $m$ there are three
separated punctured sectors of $K$, one for each of the
two conic sides and one containing all exterior points.
In the two conic sectors $K$ is exactly the conic.

One can test on genuine passages from **either** conic
side into the exterior. They can be taken arbitrarily
small, and with independently chosen sufficiently small
positive end radii on the two sides. More precisely we
may prescribe the distance to $m$ along the conic at
one end, and along the exterior may use any sufficiently
small positive value of a linear functional strictly
positive on the limiting exterior direction. The entire
limiting passage stays on the selected conic side or in
the exterior or at $m$, with diameter bounded by a fixed
multiple of the larger requested scale.

Here are details accounting for the order of the passages.
Use disjoint short time windows of the visits at $B,C$
over $m$, with both intervening diameters positive. Near
the $B$ visit we have the outgoing exterior and near
the $C$ visit we have the incoming conic side $x<t$.
The other side $x>t$ is also present in a fixed-stage
limit in the $B$ window, by §22. To verify the time
restriction there, take the components with **both**
slot projections on $T$, starting at the mark $k_j$ and
reaching a width at most $t$. They can first be stopped
once $B$ reaches the edge of a small prescribed time
window. Any limiting nontrivial time interval in $B$
from the mark is an injective traversal on $T$, and
any portion toward $x<t$ would repeat the $C$ interval.
If it heads toward $x>t$, it already supplies a genuine
positive length on this side on the walk. It cannot then
return to $t$ on the same traversal. Thus for the compact
parts through the first hit of $t$ one can confine the
times to the indicated $B$ window. Equivalently take
the components up to that first level by boundary bumping
on $x_B\ge t$ with reserve on the time window. If a
part of larger motion toward $x>t$ is encountered before
this restriction one may use that fixed positive length
instead, lifting it from $f$ as in §20.

Choose a sufficiently late such fixed stage. Each of the
two windows in stage order has the indicated nontrivial
conic interval down to $m$ in its limiting support.
Neither can use any of the other's side immediately
at $m$, by W §4. In fact any point sufficiently far down
that open side requires a subinterval there, by local
purity and connection to a prescribed point of the
window outside the small arc. The $C$ window also
has points in the exterior. Indeed its continuation
on $f$ can use neither conic side, by nonrepetition
and the fixed-stage separation, and $f$ has no pauses.
Use the lift of this window from later stages, including
the limiting images of the retained times, as in §20.

The windows can be chosen inside a small disk of the
three-sector description, with stage errors small at this
**fixed** stage. In each window take a passage from an
indicated conic point to an exterior point. It must go
through $m$ in the limit by separation of the sectors.
In the punctured conic sectors the closure away from $m$
of any sufficiently small annular core is separated from
the other sectors. Thus trim on the actual passages at
the last prescribed conic radius before the first
prescribed exterior exit. More explicitly, the excluded
conic side cannot be reached at a smaller radius without
hitting a free arc already forbidden by W §4. If it is
present farther out, entry from that side cannot avoid
the same forbidden arc before the approach to $m$.
The small disk for the trimming misses all the finitely
many gate positions, since $m$ is not a gate. This gives
the claimed genuine passages, using ordinary first or
last hits in the disjoint compact pieces of the punctured
annuli. No uncontracted traversal from one visit at $m$
to the other is used.

## 25. A constant second quadratic is impossible

In the setting of §24 the outgoing $Q$ cannot have $J_g$
constant initially. If it does, its initial arc $Z$ is a
straight segment or an analytic conic arc, transverse to $T$.
We show that this is the **only** possible exterior germ,
which is impossible since two visits of $f$ at $m$ need
at least four distinct time sides.

Use new orthonormal coordinates putting $m=0$ and the
outgoing tangent along the positive horizontal. Write
$Z$ as $(p,f_1(p))$ with $f_1'(0)=0$. Suppose an exterior
point $X=(x,y)$ off $Z$ approaches zero. We have $x>0$
and $y=o(x)$ by the unique direction. Use opposite pairs
$X,A$ and $B,Y$ with
$$
                A=(p,f_1(p)),\qquad B=(q,f_1(q)),\qquad
                Y\in T .
$$
There is a simple solution in the three variables for each
such small $X$, with $p/x\to1$, $q/x\to2$ and $Y=o(x)$.
Indeed $q=x+p-Y_x$ and
$$
         |A-Y|^2=|X-Y|^2,\qquad
               f_1(q)-f_1(p)-y+Y_y=0.                       \tag{28}
$$
In the coordinates scaled by $x$ the length equation
eliminates $p/x$ near one, and the second equation is
transverse to $T$ since $T$ is transverse to the outgoing
tangent. The rhombus has positive area since $X$ is off
$Z$ and $B,Y$ are separated.

We must have $Y=0$. Otherwise use an ordinary small pin
passage near $X$, keeping $Y$ strictly inside one conic
side. Use W for $Z$ and a genuine or generic conic chain
for that side. Odd degree in (28) forces a connected
limit moving the pin. But $Y$ cannot move. The moving
conic assertion of §4 would put $A,B$ on one line,
with varying sum. If $Z$ is a conic this is impossible.
If $Z$ is straight, the same assertion puts $B$ on
the reflection of $T$ in this line, again impossible.
Here the argument of §4 for the conic slot $Y$ also
applies on an interval with only generic conic joins,
as in §22. The opposite $B$ stays off $T$ by the
transversality. With $Y$ fixed, neither $A$ nor $B$ can
stay fixed while $X$ moves. If $A$ is fixed, $B$ lies on
the circle about $A$ through $Y$; if $B$ is fixed, $A$
is on the perpendicular bisector of $BY$. If $Z$ is a conic,
motion of $A$ with $X$ off $Z$ puts $B,Y$ on one line
and again contradicts motion of $B$. We give the straight
case separately.

For that check use genuine punctured intervals on $Z$
by C Theorem 5 and a genuine passage for the pin $X$.
If $Y\ne0$, its conic side can be taken genuine in a
small enough patch at this position. Indeed for the
incoming side this was verified in §22 and for the
other side we have the whole interval. Thus (28) gives
the forbidden degree directly. The equality $Y=0$ in
(28) would give $y=0$, impossible.

For a nonlinear $Z$ put $f_1(p)=c p^2+O(p^3)$ with
$c\ne0$. The possible positions with $Y=0$ are on a
single analytic graph
$$
             q=2p+O(p^3),\qquad
             x=q-p,\qquad y=f_1(q)-f_1(p).
$$
Indeed $|B-A|^2=|A|^2$ determines the positive branch
for $q$ near $2p$ by scaling by $p$. The graph has
height $3cx^2+O(x^3)$, so it is disjoint from $Z$
except at zero. If it occurs arbitrarily near zero,
it occurs on an initial interval, by local connectedness
and the absence of other exterior positions.

Fix $X$ on this graph with $p$ small and positive.
In (28) let $Y$ run on a transition of §24. The first
two eliminations leave a scalar in $Y$ with nonzero
derivative in the outgoing direction at zero. Indeed
$p_{Y_x}=O(p^2)$ there by the length equation, giving
derivative
$$
                -f_1'(q)+(f_1'(q)-f_1'(p))p_{Y_x}
                           =-4cp+O(p^2).
$$
Its derivative in the vertical direction tends to one.
Therefore its derivatives in the two conic directions
of $T$ have opposite signs for small $p$. Choose the one
opposite to the outgoing derivative. The genuine passage
from this side of $T$ into the exterior has opposite end
signs when sufficiently short, since all exterior
directions tend to the outgoing one.

Choose $p$ also so that both $A,B$ are interior to
genuine subarcs of $Z$, by density of the open choices
on the conic and the analytic changes of parameter.
Shrink the transition after this choice. The midpoint
elimination and the length equation in (28) keep strict
margins within these genuine subarcs, so with fixed $X$
the sign change gives positive area on genuine products.
This last contradiction proves the assertion.

## 26. A second graph in the exterior sector

We will prove the following local exclusion, using §§20–25.

**Proposition.** In the setting of (24) assume a single limiting
exterior direction at $m$ and assume $J_0(Q)$ monotone initially.
Then an immediate departure of $Q$ from $T$ is impossible.

For example §15 gives the additional monotonicity if $2y$ stays
in a closed vertical traversal opposite the horizontal germ at
zero. We can work throughout on arbitrarily short initial parts.
The conditions on $g$ imply also $g\ne 2s$, since otherwise the
horizontal germ would start inside a vertical traversal, contrary
to S.

For the proof suppose there is such a departure. Write
$$
 \epsilon=\operatorname{sgn}g,\qquad
 c=\frac{t}{|g-s|},\qquad
 p=\kappa(x-t),\qquad R=-\epsilon(y-s),\qquad
 H=J_0(Q)+r^2,\qquad W=\epsilon[J_g(Q)-J_g(m)].
$$
Thus $p>0$, $R\sim cp$, $H=2|g|R+\epsilon W$ increases weakly
and $W=o(p)$ by (25). The monotone $W$ is nonzero after the start
by §25.

### A doubling test

We first exclude the case
$$
                g<s,\qquad J_g(Q)<J_g(m).                    \tag{29}
$$
Here the outgoing passage is a Lipschitz graph over its initial
ray, and all its limiting secant directions lie in the acute
sector between that ray and the line tangent to $T$. In fact
with bars denoting averages over any two positions one has
$$
  2\bar x\Delta x=\frac{g-\bar y}{g}\Delta H
                            +\frac{\bar y}{g}\Delta J_g.
$$
The two terms have the same weak sign, and both vanish only
at identical positions. No nontrivial passage in this neighborhood
can return to the same position, by monotonicity and no pauses.
The chord slopes in the original coordinates are therefore
between $\bar x/\bar y$ and $\bar x/(\bar y-g)$, both positive.
Their limiting endpoints are the slopes of $T$ and the outgoing
ray, as claimed.

Put $m=0$ in new orthonormal coordinates, with the ray the
positive horizontal. Write the outgoing graph as
$Z(x)=(x,G(x))$, where $G=o(x)$. Let the slope of the tangent
of $T$ be $a\ne0$, finite. All limiting slopes of $Z$ are between
zero and $a$. In particular they avoid $-a$.

Take any exterior point $X=(x,y)\in K$ off $Z$ sufficiently
near zero. Thus $x>0$ and $y=o(x)$. Apply (28) with
$A=Z(v), B=Z(q), Y\in T$ and this $X$. There is odd degree near
$$
              v/x=1,\quad q/x=2,\quad Y/x=0
$$
in the three varying slots. Indeed after scaling the maps approach
the straight test with a simple root, as in §25. Use one fixed
sufficiently small scaled box. All roots tend to this central
scaled tuple as $x\to0$. The diagonals are separated for each
fixed $X$ since $X$ is off $Z$.

We claim that some root has $Y=0$. Otherwise excise a neighborhood
of zero in this slot, so it uses only genuine conic intervals on
the two sides. Apply the pin test varying $X$ on a sufficiently
short genuine first-exit passage, and W for $A,B$. A connected
second limit spanning this displacement has a **fixed line of
$XA$**, nearly vertical, with $Y,B$ reflected in it. Indeed at
a fixed stage the genuine conic slot has its opposite off $T$,
so no one-gate principal motion is possible, by G §§5–6.
The angle is fixed and there are only finitely many line choices.
A gate on $XA$ specifies its line, and a gate at $B$ fixes $Y$
up to finitely many choices on $T$, hence also specifies finitely
many lines. Connectedness gives a single choice, then pass to
the limit.

In this limit $B,Y$ cannot move. Otherwise $B$ follows a reflected
interval of $T$ of slope near $-a$. The slot $A$ cannot move on
the nearly vertical line since its graph has bounded slope.
The resulting fixed $X$ is impossible.

At $Y=0$ we have
$$
 q=x+v,\qquad y=G(x+v)-G(v),\qquad
 v^2+G(v)^2=x^2+[G(x+v)-G(v)]^2 .                            \tag{30}
$$
The last equation determines $v=v(x)$ uniquely near $x$, with
$v$ strictly increasing and uniformly Lipschitz. On
$x/2\le v\le3x/2$ the squared graph terms have Lipschitz
constants $o(x)$ locally in either variable, uniformly, so the
difference of the sides is strictly increasing in $v$, strictly
decreasing in $x$, with rates comparable with $x$. It has opposite
signs at the two stated bounds. This proves the assertion by
comparison and gives $v/x\to1$.

Thus all exterior points near zero lie on $Z$ or the second
Lipschitz graph $Z_*(x)=(x,G(x+v(x))-G(v(x)))$. Another exterior
passage of $f$ is required, by the two visits at $m$ and the two
available conic sides. More precisely, restrict the four time
sides to a small neighborhood. A side entering a punctured conic
sector uses the initial conic interval there since it must enter
from $m$. At most two sides can do this, by no common arcs, and
one exterior side already uses $Z$. On the other exterior side
take any nonconstant passage from $m$ in the exterior, using a
component off $m$ if necessary. It cannot hit $Z$ off $Z_*$,
since it would then use a subarc of $Z$. So it travels along
$Z_*$ and supplies an entire initial traversal there. Its
intersection with $Z$ contains no open subarc.

Repeat the same degree test with $X$ on $Z_*$ off $Z$, taking
$A$ on $Z$ as before but now $B$ on $Z_*$. If $Y=0$ is avoided,
vary $X$ over a small interval of its traversal, using W also
for this slot. The same fixed-line argument applies regardless
of the slope of $B$, and now $X$ itself is unable to move on
the nearly vertical line. Hence $Y=0$ is required again.
The equality of the radii $|A|=|X|$ gives the same $v(x)$,
by strict increase of $v^2+G(v)^2$. Thus
$$
                  Z_*(x+v(x))=X+A=Z(x+v(x)).
$$
This holds for a whole open interval of $x$ with $Z_*(x)\ne Z(x)$,
hence gives a common arc. This contradiction excludes (29).

## 27. A synchronized arc of available pins

Retain the notation and assumptions of §26. We treat both remaining
cases
$$
 \begin{array}{ll}
 \mathrm{I}.& J_g(Q)>J_g(m),\\
 \mathrm{II}.&g>s,\quad J_g(Q)<J_g(m).
 \end{array}
$$
The passage $Q$ is a Lipschitz graph over some linear coordinate
$\ell$, oriented to increase away from $m$. Indeed the map
$(H,W)$ is nonsingular at $m$ and both coordinates are monotone,
so one can take the differential at $m$ of $H+|W|$ with the
chosen sign of $W$. It controls the lengths of all chords in a
small enough neighborhood by the mean value estimate. Parametrize
by $\lambda=\ell(Q-m)$, which is strictly increasing by no pauses.
In particular $\lambda\asymp p$, and on every compact punctured
interval the following pin is Lipschitz:
$$
      d=\frac{W}{2R},\qquad
      D_0(\lambda)=(-\kappa p,g+d),\qquad d=o(1).
                                                               \tag{31}
$$
Equivalently $J_{g+d}(Q)=J_{g+d}(m)$. The pin arc is injective
since its abscissa fixes $x$ and the equality determines $y$
uniquely near $s$. Its inverse on its image is locally Lipschitz
by the same implicit equation.

**Claim.** A whole initial interval of $D_0$ belongs to $K$.

Use the departure $D=(u,z)$ from $(0,g)$ in (24), on a short
interval with $\operatorname{sgn}u=-\kappa$ off the start by
§22. Such intervals start at $(0,g)$ even if there are returns.
The second case of the pin test (26) shows that every sufficiently
early $Q$ outside the image corresponding to this interval of $D$
lies on an open interval of constant $\phi$. In other words
$D_0(\lambda)$ belongs to this chosen $D$ image whenever
$\phi(Q(\lambda))$ is not locally constant. Such parameters
occur arbitrarily close to zero since $\phi=0$ at the start
and nowhere else.

In II there is no interval of constancy at all. Indeed $R$ strictly
increases by $2|g|R=H-(J_g-J_g(m))$ and no pauses, so $y$ strictly
decreases. On a constant tilt the right-hand $Q$ lies on a small
rotation of $T$ about $(0,b_*)$, say by angle $\theta$. At the
rotated image of $T(v)$,
$$
        H=-2\theta v(2L(v)-b_*)+O(\theta^2)
$$
with the same expansion after differentiation in $v$. The
coefficient $v(2L(v)-b_*)$ and its derivative are strictly
positive at $t$, since $2s-b_*=g>0$. Thus $H>0$ requires
$\theta<0$, and $H$ and $y$ both strictly increase with $v$,
contrary to their orders along $Q$.

### A local degree with a conic position

In I we show that **every** position of the chosen departure,
sufficiently near its start and satisfying
$\epsilon(z-g)\ge0$, belongs to (31). Put $w=-\kappa u>0$.
Use opposite pairs
$$
        V=(v,h),\ \bar Q=(-x,y),\qquad D=(u,z),\ F=(0,b)
$$
with $V=T(v)$ near $m$. For the reflected passage $\bar Q$ we
have $Q$ available on W. With $D$ pinned, midpoint and
perpendicularity are
$$
           x=v-u,\qquad J_z(Q)=J_z(V),\qquad b=y+h-z.         \tag{32}
$$
The first two prescribe a smooth target $Q_D(V)$ near $m$,
since $z\to g\ne s$. At $V=m$ its displacement from $m$ is
$w(\kappa,-\epsilon c)+o(w)$ by the implicit equation. Its
derivative in $V$ tends to the identity.

Take $q=\kappa(v-t)$ from $-\delta w$ to $\delta w$, for a
sufficiently small fixed $\delta>0$. Eliminate $b$ with slack
about $b_*$. Then use the graph coordinate $\ell$ to match
$Q_D(V)$ to $Q$, leaving a scalar transverse residual. There is
slack in this elimination, using a slightly wider compact graph
interval with $\lambda$ comparable to $w$. The endpoint residuals
have opposite signs: after rescaling by $w$, the target tends
to a line parallel to the tangent of $T$ through
$(\kappa,-\epsilon c)$, while $Q$ approaches the ray through
that point, transverse to the line. All roots satisfy
$$
             q=o(w),\quad p=w+o(w),\quad R=cw+o(w).
                                                               \tag{33}
$$
The error estimates here and below are uniform as the initial
scale decreases. The graph and target eliminations are simple
coordinate changes for degree, or one can first interpolate the
cleared slots to their limiting graph parameters as in N §1.
Both diagonals stay separated since their lengths tend to $2t$
and $2|s-g|$.

Suppose $D$ is not in (31). There is no root at $q=0$, and by
(33) there is also none at $b=b_*$:
$$
              b-b_*=-\epsilon R-(z-g)+o(w).
$$
Excise to the punctured conic sides for $V$ and the punctured
vertical sides for $F$, all genuine by §§23–24 and S §3.
Use an arbitrarily short genuine pin passage from $D$ to a
positive displacement, preserving these clearances. Only $\bar Q$
can be a gate, hence it is fixed at a late stage in any spanning
connected family. Its opposite $V$ is on the genuine conic with
$\bar Q$ off it, impossible in any one-gate principal motion.
The line of $DF$ has a fixed direction and is fixed since the
line normal to it through $\bar Q$ meets $T$ in finitely many
points. It is strictly oblique by $u\ne0$. Thus $F$ on the vertical
is fixed and so is the entire tuple. This contradicts the odd
degree and proves the assertion.

In I the pins (31) have $\epsilon d>0$. The assertion excludes
any departing position with $z=g$ off the start. The positions
corresponding to nonconstant tilt supply the sign $\epsilon d>0$
arbitrarily close to the start of the departure. More explicitly
one can first take a short departure ending in strict sign of $u$
and then apply (26) with that fixed terminal point. The preimages
of those pins approach the start by strict sign of $u$ elsewhere.
Thus $\epsilon(z-g)>0$ throughout a sufficiently short initial
interval, and all its positions lie on (31). Injectivity and
continuity of (31) prove the claim also in I.

## 28. Forcing a differential equation at the split

Continue with I and II. Fix a synchronized pin $D=D_0(\lambda)$
and write $w=p(\lambda)$. At $V=m$ the computed height of $F$ is
$$
                       b=b_*-\epsilon R-d.
$$
Call the parameter ordinary here if $b\ne b_*$. This holds
automatically in I.

### What an odd transition would require

At an ordinary parameter test (32) on one genuine transition of
§24 from $q=\delta w$ or $q=-\delta w$ on $T$ to a sufficiently
small positive exterior value of $q$. We use the same graph
interval with slack as before. We can require the entire exterior
part as small as desired at fixed $w$, by trimming at the first
prescribed value. At exterior positions, including $m$, the
height output after the graph elimination stays strictly away
from $b_*$, by continuity. On the conic part the roots still
satisfy (33). Use W for $\bar Q$ and the modified vertical
passage of S §3 for $F$. The latter is genuine and exactly
vertical at late stages on compact pieces away from $b_*$.
The limiting scalar after the graph elimination makes sense
at every point of the transition. Strict opposite endpoint
signs give odd degree. In detail, in the approximants one
interpolates the two graph slots to their graph traversals
and uses the smooth target of (32). Their graph parameters
bracket the required outputs with slack. In the genuine
transition no monotonicity is needed, only the end signs
and confinement to the indicated patch. One can compute
the scalar along the actual transition, using the same
eliminations in a neighborhood of its limiting image.
The endpoint signs then persist on a subsequence.

We claim these opposite signs are impossible for every sufficiently
small ordinary $\lambda$. Suppose otherwise. They persist for
every pin of $K$ in a small ball about $D$ using this same
product. **Every such pin lies on a line containing an interval
of $K$**, horizontal, vertical or of slope
$$
               -\frac{\epsilon j |g-s|+o(1)}{w},
                    \qquad j=1\ \text{or}\ 2.                \tag{34}
$$
Here and in what follows the errors tend to zero with the scale.
We can choose the exterior end arbitrarily small when we have
opposite signs along a sequence of such choices. For the stated
estimates we use an end with exterior portion $o(w)$, and shrink
the pin ball as needed so (33) and its analogues on that portion
hold at all limiting roots. More precisely the claim concerns
opposite signs obtainable with arbitrarily short exterior parts,
which is all we will need.

To verify the line restriction vary any such pin over a small
genuine first-exit passage to a positive distance. Use the
connected first-limit families of N §§1–2, spanning the pin.
At a fixed sufficiently late stage of W, consider the witness
over the initial pin. It lies in a nonconstant connected part
in an arbitrarily small prescribed plane neighborhood. Use
boundary bumping in the full connected set and a small closed
ball about its plane tuple. The component records over a fixed
plane tuple are totally disconnected. The following alternatives
hold in sufficiently small neighborhoods of all witnesses at
late stages, by the positive margins at the fixed scale.

* Where $F$ is near $(0,b_*)$, the genuine $V$ is strictly
  on one of the conic sides. No principal motion is possible
  since $\bar Q$ is off $T$. The direction is constant and
  so is the line $DF$, by the finite choices from gates at
  $F$ or $\bar Q$ and the intersection with $T$. If $D$ were
  fixed, a gate at $\bar Q$ would give finitely many choices
  of $V$, and a gate at $F$ fixes the midpoint and also gives
  finitely many choices of $V$. Thus $D$ moves on this line.
  Its slope is (34) with $j=2$, by $u=-\kappa w+o(w)$ and
  $b-z=2(s-g)+o(1)$.
* Away from this neighborhood $F$ is genuine and vertical.
  Only $\bar Q$ can gate and so it is fixed. On a single
  principal motion $F$ moves on the vertical, giving $D$ on
  a horizontal or vertical line. On a mirror with $V$ fixed,
  $F$ could not move on the oblique line $DF$. On a moving
  tangent part at $\bar Q$ the line of $\bar Q V$ is fixed.
  The $D$ projection is on the reflection of the vertical
  in this line. Its slope has (34) with $j=1$, since the
  slope of $\bar Q V$ is
  $$
                \frac{h-y}{v+x}
                =\frac{\epsilon w}{2|g-s|}+o(w).
  $$
  These alternatives cannot switch between a tangent part
  and an attached assignment. At the attachment the zero
  pair is $\bar Q,V$ on its mirror line, and a moving $F$
  on the vertical would require a fan with mirror direction
  at $45$ degrees to the vertical. Likewise any attached
  fixed-opposite mirror interval is impossible since $F$
  cannot move on the oblique $DF$. This is G §5. In all
  allowed motions $D$ varies, proving the line restriction.

The prescribed pin belongs to the moving line itself in the
first limit, since we used its genuine start and varied on a
connected part through that witness. All lines so obtained
are listed, by C Theorem 5. Since (31) belongs to $K$, Baire
on a small closed interval of these parameters supplies a
nontrivial subinterval where the pins (31) lie on one such
line. Use a sufficiently short subinterval that $p/w=1+o(1)$
there, by the original choice of pin ball.

This gives a contradiction even using **only small transitions**
at an inner parameter of the subinterval. For a nonvertical line
one may use $p$ as parameter since $D_0$ is injective. The
function $d$ is affine in $p$ and $Q$ analytic by (31).
For the vertical line $p$ is constant and $Q$ moves on a vertical.
Choose an inner parameter where $\bar Q$ is in a free genuine
patch on its support, by C Theorem 4, and hold the pin fixed
there. Take $F$ genuine near its ordinary output, and take the
transition sufficiently short on both sides.

For the nonvertical line solve the abscissa equation in (32)
first, replacing $p$ by $p+q$ on $Q$. With $d$ held at the
pin value, the scalar is
$$
 W(p+q)-2dR(p+q)
       -\big\{\epsilon[J_g(V)-J_g(m)]-2d R_V\big\},
                \qquad R_V=-\epsilon(h-s).
$$
Its first-order coefficients in $q$ on the exterior and on
$T$ are respectively
$$
                   2R\,d_p+2cd,\qquad
                   2R\,d_p-2\kappa\epsilon(g+d)t/s.          \tag{35}
$$
For the first one use $R_V\sim cq$ and $J_g(V)-J_g(m)=o(q)$
by the unique exterior direction. On a horizontal pin line
$d_p=0$, and both coefficients are nonzero. On the oblique
lines we have
$$
       d_p=(\kappa\epsilon j |g-s|+o(1))/w,\qquad
       2R\,d_p=2\kappa\epsilon j t+o(1).
$$
Again both are nonzero since $g\ne s,2s$. On a vertical pin
line instead eliminate $y$ by the quadratic of (32), leaving
the scalar abscissa difference with nonzero first-order
coefficient on both sides. In every case choose the conic
side giving opposite signs to the exterior. This gives odd
degree on genuine passages at the fixed pin, impossible.
It proves the claim about the transition signs.

### Vanishing of the exterior derivative

At any sufficiently small ordinary parameter where $Q$ is
differentiable in $\lambda$, the derivative of the target
$Q_D(V)$ along the limiting exterior ray at $V=m$ must be
parallel to $Q'(\lambda)$. Indeed otherwise the scalar after
the $\ell$ elimination has a nonzero first-order coefficient
there in exterior $q$. All sufficiently small positive $q$
give the same strict sign. Choose the opposite sign at one
of the two conic ends of §27 and use the genuine transition,
contrary to the preceding claim.

The target derivative has abscissa component $\kappa$, and
as $\lambda\to0$ it approaches $(\kappa,-\epsilon c)$.
Its $\ell$ projection is therefore positive. Consequently
$p'(\lambda)>0$ at these parameters. Equivalently, by the
first coefficient of (35), we have almost everywhere on
the open set of ordinary parameters
$$
                    d'=-\frac{c}{R}\,d\,p'.                  \tag{36}
$$
This computation only takes first derivatives at the point:
in the abscissa coordinate the two tangent vectors have the
same first component, so equality of the second components
is the vanishing of the corresponding scalar derivative.
Since $d$ is locally Lipschitz and nonzero on the punctured
interval, $|d|$ strictly decreases on each ordinary interval.
This already contradicts $d\to0$ in I.

### The exceptional circle

In II the remaining equality $d=-\epsilon R$ puts $Q$ on the
circle through $m$ about $(0,b_*)$, directly from (31). The
pin $D_0$ runs then on a translated reflection of this circle.
There can be no open interval of this equality. Otherwise
use $p$ as coordinate there, with $R_p=c+o(1)$ by the circle,
and choose an inner parameter at which both the $\bar Q$ and
$D_0$ slots are on genuine circle patches, by C Theorem 4.
In (35) the first coefficient is
$-2\epsilon R(R_p+c)\ne0$ and the second is bounded away
from zero. Take the transition with opposite end signs and
small enough to keep $\bar Q$ in this genuine patch.

Vary the pin over a short genuine circle interval, using W
for $F$ through $(0,b_*)$. The only eligible gate is at $F$.
It is fixed in the spanning connected first-limit family.
G §5 permits no variation of its opposite $D$ along a circle:
it would be on a line or a rectangular hyperbola in a principal
motion, on a line in a tangent part and fixed in a fixed-opposite
mirror. Equivalently use the countable support list in G §5
for the principal pieces and the one gate line for the tangent
part. Their intersections with the circle are countable. This
contradicts connected variation.

Finally $R$ strictly increases in II. Every component of the
ordinary set between two exceptional points would give $|d|$
strictly decreasing between two increasing values $R$. Since
the exceptional set has empty interior, it therefore has at
most one point on the short interval. Again (36) contradicts
$d\to0$. This proves the proposition of §26. $\square$

## 29. The exceptional two directions

Use (24), the departure of §22, and again assume $J_0(Q)$
monotone initially. Here we allow both exceptional directions
of §23 in $K$. In §§29–31 we will exclude this possibility for
a cap with one ordinary opposite end. For clarity the axial
hypotheses used in the exclusion are as follows.

* The horizontal segment from $(0,0)$ to $(2t,0)$ comes from
  the cap in §3. There are two disjoint closed vertical intervals
  $I<J$ traversed on $f$, allowing singletons where appropriate,
  with $0$ an end of $I$, $r$ strictly between the intervals
  and $2s\in J$. The active $g$ is an end of one interval and
  $b_*=2s-g$ is interior to the other.
* The two reflected passages continue from $m,m'$ to two visits
  at an ordinary end $(0,U)$, with no more changes of visit
  and with strict positive width until this end. At that end
  $U$ is the average of positions on $I,J$ respectively, and
  the corresponding two axial times separate the two visits
  cyclically. The conic traversal from $m'$ to $m$ and the
  reflected passage from $m'$ to $(0,U)$ form one interval of
  $f$, as in §22.

In particular **each** interior position of the horizontal
segment is interior to a genuine passage on the segment.
Indeed the fixed-stage assignments approaching the cap stabilize
as in §20, and the corresponding projection on the exact
horizontal extends from zero to abscissas tending to $2t$.
Use the contiguous passages of N §2 at a late fixed stage.
Away from the finitely many gate positions just trim between
bracketing abscissas avoiding the gates. At a gate in this
interval $K$ is locally just the horizontal and there is
also a genuine crossing. This use of the cap is stronger
than having genuine passages only at the pure positions
of a straight interval.

### A pair of displacement identities

Use the orthonormal coordinates of §23 at $m$, with tangent
first and exterior second. Put
$$
        k=1/\sqrt3,\qquad l=2k,\qquad
             \beta=\frac{s}{t}-\frac{s^2+t^2}{tg}=\pm k .
$$
Suppose both exterior directions occur. Write $E_\sigma$ for
the portion of $K$ in the punctured sector of $(\sigma k,1)$,
where $\sigma=\pm1$. The other two sectors are just the conic,
by §23. Let $B_\sigma(a)$ be the position at distance $a$
from zero on the conic side of sign $\sigma$, in these
coordinates. Then for all sufficiently small $X\in E_\sigma$:
$$
        M_\sigma(X)=X+B_{-\sigma}(|X|)\in E_{-\sigma},
       \qquad X=M_{-\sigma}(Y)
                \ \text{for some }Y\in E_{-\sigma}.           \tag{37}
$$
If the opposite sector contains the outgoing passage $Q$,
both outputs there can be required on $Q$.

Indeed for a point $X$ of second coordinate $\rho$ use
a height crossing of the opposite sector over a small band
bracketing $\rho$, and two positions on the conic. Such
crossings exist genuinely at all sufficiently small scales.
To check this, from points of that sector tending to zero
use first exits to a fixed small circle. If one limiting
trace reaches zero on its way to the circle, its portion
from the sector to zero supplies the crossings at all
smaller scales. One can trim to the first hit of a lower
height and last preceding hit of the upper height. Otherwise
each first exit stays in the sector by separation, and
taking the initial point small enough gives the required
crossing. This argument uses separation on compact punctured
annuli for the actual trimming. For the specified outgoing
passage one may use W instead.

Translate $X$ and the other height contact by one common
displacement to the conic, requiring its length to equal
the distance between the two contacts. After dividing by
$\rho$, the limiting straight model has two transverse
solutions: the other height equals one, and the common
horizontal shift is $\pm k$. Indeed the vertical equation
determines the height and the squared length has nonzero
shift derivative. At each solution one conic output is
zero, the other at abscissa $2k$ or $-2k$. Use separate
small scaled boxes about these solutions. The odd degrees
persist by straightening the height crossing and the
conic positions with strict face margins. All solutions
have positive area bounded below at each fixed scale.
If the near-zero conic output avoids zero, excise to
punctured conic sides, all genuine. With the other height
slot genuine this is already impossible. With W for that
slot, vary $X$ a small distance on a genuine pin passage.
Only the W slot can be gated. Both conic slots have opposites
off $T$, so no one-gate principal motion is possible.
Nor can a mirror move: with the gate fixed its opposite on
$T$ cannot move on a line and the other pair also has a
slot on $T$. This contradicts connected variation.

Thus one output is zero in each test. The other output
is on the indicated side at the required distance, giving
exactly (37).

Both $M_\sigma$ are injective with Lipschitz inverses on
small sectors. Their derivatives approach the matrices
$$
        \begin{pmatrix}1/2&-\sigma/l\\0&1\end{pmatrix}
$$
there as one shrinks the angular and radial apertures, so
one can apply the mean value estimate on a convex sector.
The outgoing $Q$ is a simple arc by monotonicity of
$H,W$ as in §27, also when $W$ is initially constant.
Consequently the other sector is exactly one arc near
zero. By (37) it lies in the image of $Q$ under one
of the maps and contains an initial arc by local connectedness
and sector separation. More explicitly connect a point of
this sector to zero by a small path, stopping at its first
zero. The subarc it must contain includes a neighborhood
of zero in that image arc. Use (37) again with this sector
as target to get the same conclusion on the outgoing side,
so the latter sector is exactly $Q$ near zero.

It follows that $K$ near $m$ is the union of four arcs with
pairwise disjoint punctured parts in the four sectors. The
two visits on $f$ use all four germs, by no pauses and no
repeated subarc, and there is no third visit. Neither can
cross the other, by W uniform approximation by Jordan curves.
Also the incoming visit cannot use $T_+$: the separated visit
has a fixed-stage interval on this side by §§22–24, so W §4
excludes it. Since one side is the incoming conic and the other visit
uses the outgoing $Q$, if $\beta=k$ the pairing is necessarily
$$
          T_+\ \text{with }E_+,\qquad T_-\ \text{with }E_- .
                                                               \tag{38}
$$
Here $T_\pm$ denote the two conic sides in order of increasing
original abscissa for the positive sign. The alternative would
cross stably in the separated sectors. The corresponding
transitions are genuine in small windows. As in §24, lift
the two passages at a late fixed stage. Each contains the
indicated branches in its limiting support and cannot use
any initial arc assigned to the other visit, by W §4.
Trim close to $m$ away from the finitely many stage gates.
This proves the transition assertion with either end
arbitrarily short.

### Excluding $\beta=-k$

In this case $0<g<2s$. The vertical just below $2s$ is
available: if $g\in I$ use $b_*=2s-g$ interior to $J$,
and otherwise use $g\in J$. Take a pin $V=(v,h)$ on $E_+$
in original coordinates, with $\bar Q=(-x,y)$ on the reflected
passage. Use $D=(u,0)$ and $F=(0,b)$. As in (32) the equations
are
$$
                 H(Q)=H(V),\qquad u=v-x,\qquad b=h+y.
$$
Here $H(V)=v^2-h^2+r^2$. The first equation has opposite
strict endpoint signs for a crossing of $Q$ on a short
initial interval from $m$ to a fixed positive depth, once
$V$ is sufficiently near $m$. All roots have
$0<u\ll1$ and $b<2s$ close to $2s$. Indeed, writing
$N=\sqrt{s^2+t^2}$, the two exterior ordinates in tangent
coordinates agree to first order, both asymptotic to
$H(V)/(2N)$. Thus $u$ has positive leading coefficient
$2ks/N$ in this common ordinate and $b-2s$ has negative
coefficient $-2s/N$.

Use genuine punctured intervals for $D,F$, with slack.
Vary the pin on a short genuine passage. Only $\bar Q$ can
be gated in a spanning connected first-limit family, so
it is fixed there. Thus $H(V)$ stays constant while $V$
moves through a nontrivial interval on this level. This
allows only countably many levels by C Theorem 4 and the
free arc property. But $H$ takes a whole interval of values
on $E_+$, a contradiction.

## 30. Curvature at the exceptional pair

Continue with $\beta=k$. Then $g=(s^2+t^2)/(s-kt)>s$,
$\kappa=\epsilon=1$. We prove
$$
      g-s<t,\qquad J_g(Q)<J_g(m)
                      \quad\text{initially off }m.             \tag{39}
$$

First suppose $J_g(Q)>J_g(m)$ on this interval. Then the
synchronized pin argument I in §27 is unchanged, since it
uses only the punctured conic sides. Here $p$ is a strictly
increasing graph coordinate by the chord formula in §26,
since $g>s$ and both $J_0,J_g$ are nondecreasing. Also $d>0$
in (31). Use the genuine transition in (38) from the positive
conic side into $E_+$. At $q=\delta w$ the scalar of (35)
before differentiation is strictly negative, by $W=o(p)$,
$d=o(1)$ and the nonzero conic derivative $2gt/s$.
If the first expression in (35) is positive at a differentiability
point of $d$, there are arbitrarily small exterior ends giving
the opposite sign.

The line argument of §28 now uses only the second case there.
Indeed $b=b_*-R-d$ at $V=m$, and at every conic root (33)
keeps $b<b_*$ as well. The exterior part can be taken as
small as desired. Thus only a horizontal or vertical pin line
or (34) with $j=1$ occurs. On the resulting pin subinterval
$p$ is not constant. The first expression in (35) is positive
and the second negative both for a horizontal and for an
oblique line, since $g>s$. The single transition (38)
again gives the genuine contradiction. Thus
$Rd_p+cd\le0$ almost everywhere. This is impossible since
$d$ is locally Lipschitz, positive and tends to zero.

### The second coefficient

For brevity write $(\xi,\eta)$ in the orthonormal frame of
§23 and retain $N=\sqrt{s^2+t^2}$. Put
$$
       A=\frac{s^2-t^2}{N^2},\qquad B=\frac{2st}{N^2},
       \qquad C=\frac{A}{2N},\qquad D=\frac{BC}{N}.
$$
In this calculation $D$ is a coefficient. The two equations
in this frame are
$$
 \begin{aligned}
 H&=2N\eta+A(\xi^2-\eta^2)+2B\xi\eta,\\
 J_g-J_g(m)&=L(\xi-k\eta)+A(\xi^2-\eta^2)+2B\xi\eta,
             \qquad L=2tg/N.
 \end{aligned}                                                   \tag{40}
$$
The conic has graph $\eta=-C\xi^2+D\xi^3+O(\xi^4)$, hence
$$
 B_\sigma(a)=
 \left(\sigma a-\tfrac12\sigma C^2a^3,\,
               -Ca^2+\sigma Da^3\right)+O(a^4).
$$

At every position of $E_\sigma$ we have the uniform expansion
$$
          \xi=\sigma k\eta+\sigma M\eta^2+O(\eta^3),
                      \qquad M=Cl^3/3>0 .                    \tag{41}
$$
Here no regularity of the sector arcs is assumed. For a point
with error $u=\xi-\sigma k\eta$, its image by $M_\sigma$ in
(37) has ordinate $\eta'=\eta+O(\eta^2)$ and error
$u'=(1/2+o(1))u+O(\eta^2)$ at sign $-\sigma$, by the
derivative computation of §29 and the expansion on the ray.
It follows that $u=O(\eta^2)$. Indeed every point has a
predecessor by (37) with the same estimates. Starting at
height $\eta$, take $\lfloor\eta^{-1/2}\rfloor$ predecessors.
Their heights remain in $[\eta/2,2\eta]$, by the quadratic
height estimate (or bounded change of reciprocal height).
Apply the error bound forward with contraction factor $3/4$.
The initial error at the distant predecessor contributes
$o(\eta^3)$, and the remaining errors form a geometric sum.

With $u=O(\eta^2)$ the improved expansion is
$$
         u'=\tfrac12u-\sigma kCl^2\eta^2+O(\eta^3).
$$
Indeed the length is $l\eta+\sigma u/2+O(\eta^3)$ and
$\eta'=\eta-Cl^2\eta^2+O(\eta^3)$. Subtract the proposed
second coefficient, using $3M/2=kCl^2$. The same contraction
argument with errors $O(\eta^3)$ proves (41).

Since $J_g(Q)\le J_g(m)$, (40) at $\sigma=+1$ gives
$$
             LM\le A(1-k^2)-2Bk .
$$
In particular $B/A<k$. Equivalently $t/s<2-\sqrt3$,
which gives $g-s<t$ by the formula for $g$.

### Ruling out the constant level

If $J_g(Q)=J_g(m)$ on an initial interval, $E_+$ is a
nonvertical analytic graph in $\eta$ by (40). So is $E_-$,
using (37) with $M_+$ on this graph: the length of the
analytic position has the one-sided analytic expansion with
linear coefficient $l$ and the image ordinate has linear
coefficient one. Write the next coefficient as
$$
       \xi=\sigma k\eta+\sigma M\eta^2+P_\sigma\eta^3
                                                +O(\eta^4).
$$
We record the cubic comparison to avoid relying on strictness
of the quadratic inequality. In (37) the input length and the
output height have expansions
$$
 \begin{aligned}
 a&=l\eta+\tfrac12M\eta^2+
          (\sigma P_\sigma/2+3M^2/(8l))\eta^3+O(\eta^4),\\
 \eta'&=\eta-Cl^2\eta^2-(ClM+\sigma Dl^3)\eta^3+O(\eta^4).
 \end{aligned}
$$
Comparing the first coordinate on the output graph gives
$$
 P_{-\sigma}=\tfrac12P_\sigma+\sigma E-kDl^3,\qquad
 E=-3M^2/(8l)+C^2l^3/2-kClM-2MCl^2=-2C^2l^3/3 .
$$
Hence
$$
           \frac{P_+}{l^3C^2}=\frac49-\frac{4kB}{A}>-8/9.
$$
On the other hand (40) on the constant level requires
$$
   \frac{P_+}{l^3C^2}=-\frac{2(Ak+B)}{3LC}<-2k<-8/9.
$$
For the strict bound use $LC/A=t/(s-kt)<1/3$, since
$t/s<2-\sqrt3$. This contradiction proves (39).

## 31. The short cap and the other end

We conclude the exceptional-direction exclusion under the
hypotheses of §29. Write $I=[0,b]$, $J=[g,d_1]$. Indeed by
(39) and $t/s<2-\sqrt3$ we have
$$
         g/2<2s-g=b_*<b<r<s<g<2s\le d_1 ,
$$
using that zero and $g$ are ends and $b_*$ is interior.
The order $U\in[b,g]$ follows since $U$ is between the axial
positions and cannot be inside either straight traversal,
by S applied to the two visits at $U$.

On the outgoing passage use $(X,Y)$ in the original coordinates.
As long as $b<Y<s$ we have
$$
                   H\ \text{nondecreasing},\qquad
              J_g\ \text{nonincreasing},\qquad
                   Y\ \text{strictly decreasing}.            \tag{42}
$$
These assertions are on the initial open component in the
displayed range, including the initial limits. Indeed $Y$
initially decreases from $s$ by (25) and the two local
monotonicities. On the component $2Y\in J$ and $2Y-g$ stays
interior to $I$, so §15 and
the conic reversal test[†](#ref-conic-reversal) §5
extend the monotonicities with their initial signs from
(39). Here we use the reversal test on an axial departure
continuing its nontrivial vertical traversal. Its bounded
variation hypothesis off finitely many heights follows
from the two quadratics by M[†](#ref-mirror-turn) on
the pure vertical portions, using C Theorem 5. The
continuation condition for a horizontal ray directed
toward the axis in that test holds here too. It cannot
continue through $(0,U)$ by the repeated visit and S.
At the other end it would meet $m$ or $m'$ on the given
passage, impossible by the nonhorizontal tangent from
(25). Thus the proof there, including the use of the
reflected ray in the line case, applies without needing
that second end on the axis. Subtract the quadratics
and use no pauses for strictness.
Also
$$
   X^2\le t^2+(s-Y)(2g-s-Y)\le t^2+3(g-s)^2<4t^2             \tag{43}
$$
since $s-Y\le s-b<g-s$.

### An obstruction from the horizontal segment

We describe a test also useful with a short starting part of
(42). Take a pin $V=(v,z)$ and use the positive passage
$(X,Y)$, with horizontal and vertical positions $(u,0),(0,a)$.
Here the equations are
$$
           H(X,Y)=H(V),\qquad u=v+X,\qquad a=z+Y .           \tag{44}
$$
At any level strictly between the two terminal $H$ values
of a monotone passage, other than countably many plateau
levels, the first equation has one parameter, with opposite
signs at the ends. Suppose its outputs are interior to
genuine horizontal and vertical passages and the two diagonal
lengths are positive. Then the eligible $H(V)$ for $V\in K$
form a countable set.

In fact use an inner interval about the unique crossing with
the stated slack and strict end signs, which gives odd degree
after eliminating the two axis coordinates. Use W for $(X,Y)$
and vary $V$ a small distance on a genuine pin passage.
Only the W slot can gate, so it is fixed on a spanning
first-limit continuum and $V$ moves on one level. These
nontrivial level intervals are countably listed. In the
applications we have $u>0,a>0$ and $Y>z$ at the crossing,
so the length conditions hold.

The passage cannot hit $Y=b$ with $X>0$ at its first such
hit. Otherwise $H$ has increased from zero to a value strictly
greater than $r^2-b^2$. Use $V=(0,z)$ for $z<b$ close to $b$
on the lower vertical. At the nonplateau outputs we have
$Y>b>z$, $0<X<2t$ by (43), and $g<z+Y<2s$. All horizontal
outputs are interior to genuine passages by §29. The vertical
outputs miss the finitely many possible exceptional positions
for all but finitely many such $z$, since both $Y$ and $z$
increase in this ordering by (42). This contradicts (44)
over the interval of levels.

Consequently (42) holds all the way to $U$, which is strictly
less than $r$ by $H(0,U)>0$. Write $X=X(Y)$ for the resulting
graph. The two graphs $(\pm X(Y),Y)$ from $U$ to $m,m'$,
together with the conic from $m'$ through its vertex to $m$,
form a simple circuit. Indeed $H>0$ throughout the outgoing
parts, so neither hits the cap again. We refer to the bounded
region as the interior.

The positions of $K$ in this interior sufficiently near
$(0,U)$ use only countably many $H$ levels. Indeed for any
such pin $V=(v,z)$ we have
$$
          z>U,\qquad |v|<X(z),\qquad
          0<H(V)<H(X(z),z)\le H(0,U).
$$
All outputs of (44) satisfy $Y>z$, giving $X>|v|$. Hence
$0<v+X<2t$ sufficiently near the end by the uniform margin
in (43). Let $Y_0$ be the largest height on the terminal
level $H(0,U)$, allowing $Y_0=U$. Then
$$
         a=z+Y>U+Y_0,\qquad a\longrightarrow U+Y_0
$$
as the pins approach this end. This is an interior height
of $J$, so every sufficiently close such output is genuine
by punctured purity. The asserted countability follows
from (44) and countability of the plateau levels.

### The walk at the other end

Use the two designated arcs of $f$ from $(0,U)$ to $m$.
One runs on the right graph. The other runs on the left
graph and then the conic. By separation of the two end
visits at $(0,U)$ each of the complementary arcs contains
one axial position strictly outside the circuit: the
lower position is strictly below $U$ and the upper above
$r$. Neither lies on a designated arc. The $E_-$ arm at
$m$ is inside the circuit, between the incoming conic
and $E_+$, and is used on a complementary arc by (38).

Start on this arm and go toward the axial position on
that complementary arc. Until a first hit of $(0,U)$ all
positions off the circuit stay inside. Indeed there is
no further visit to $m$ and the winding of the circuit
modulo two is constant off it on any such compact portion
of this time arc. Approximate on the simple circuits of W
and join the two designated arcs of each approximant at
their respective ends by short segments. The approximating
complementary passage misses both segments and both arcs.
The winding values agree and pass to the limit at the
off-circuit positions. This is the winding comparison of
[R §22](passages.md). Hence a first hit
of $(0,U)$ is necessary before the axial position.

Take a short interval approaching that first hit from
the interior side. Interior positions are open dense there
since no interval can repeat a boundary arc. On each open
component of interior positions $H$ is constant by the
countability just proved. Any component with both ends
in this window has distinct ends since its level is a
graph $z=\sqrt{v^2+r^2-H}$ there and a return would
repeat an arc. It cannot end at $(0,U)$, whose level
is strictly larger. Its ends must lie on different
boundary graphs. Indeed the portion on one boundary
graph between two positions of this level has that same
level by monotonicity, so joining them on the level
would repeat this boundary arc.

On a compact inner time interval away from the hit the
two boundary graphs are separated by a positive distance
at all such ends. Uniform continuity therefore allows
only finitely many interior components meeting that
interval, including at most two extending beyond it.
As their union is dense and $H$ is continuous, $H$ is
constant on the compact interval. Thus the value stays
constant all the way to the first hit, impossible.
This excludes the last exceptional case. $\square$

## 32. When the horizontal test at zero is unavailable

In (24) and §29 suppose $2Y\in I+J$ on the initial reflected
passage. We can drop the hypothesis that $J_0$ is monotone
initially. As before assume that the departure at $m'$ is
immediate and that one strict complementary anchor $g$ in
(24) is available.

By (25), $Y-s$ has strict sign $-\operatorname{sgn}g$.
If $2Y\in J$ initially apply §15. If this fails and $g<0$,
then $2s$ is the upper end of $J$ and $I$ must extend above
zero to accommodate $2Y$. This contradicts $g<0$ in $I$
since zero is its end. The remaining possibility is
$$
          I=[a,0],\qquad J=[h,g],\qquad
          h=2s<g,\qquad 2s-g\in(a,0).
$$
Indeed $I$ must extend below zero and $g$ must be the
upper end of $J$. If the walk at the lower end of $J$
extends vertically below $h$ use §15 on the extended
traversal. Otherwise it has off-axis positions arbitrarily
early on that continuation. Thus the conic reversal test
gives monotone $J_h$ on the punctured initial passage, since
$2Y-h$ is strictly inside $I$ there. Apply on all compact
inner intervals and take limits. It is nondecreasing,
by the leading term
$$
                 J_h(Q)-J_h(m)=2(g-h)R+o(p)>0 .
$$
The reversal test applies as in §31. Here the two pure
controls away from finitely many heights are $J_h,J_g$,
both with outputs in the interior of $I$ on the punctured
passage.

In §§27–28 the graph coordinate $\ell$ is now taken using
$J_h,J_g$, which again have independent differentials.
In case I the proof of the synchronized arc is unchanged.
In II $R$ strictly increases by subtraction. On any
sufficiently small rotated copy of $T$ near $m$ the
quadratic $J_h$ strictly increases with its height,
since this is strictly so on $T$ with nonzero derivative.
This excludes the constant tilts as in §27. All other
arguments of §§27–28, including (36), are unchanged.
Here (29) does not occur, and §25 did not need the
monotonicity of $J_0$.

If both exceptional directions occur then $\beta=k$,
and (37)–(38) still hold using the new graph coordinate.
The coefficient in (40) evaluated using (41) makes
$J_g(Q)>J_g(m)$ initially, since the reverse weak inequality
would require $g-s<t$, impossible here. Thus case I
applies. To finish we explain the slight modification to
the first paragraph of §30 when $p$ need not increase.

### Using a single transition without monotone width

Keep the $\ell$ coordinate, with parameter $\lambda$.
At an ordinary pin, here every pin, the test of §28 on
$T_+$ to $E_+$ has opposite signs if
$$
                    R d'+c d p'>0                           \tag{45}
$$
at the differentiability point, where prime denotes
$\lambda$ derivative. Indeed use the nonsingular coordinates
$(p,J_z)$ with $z=g+d$ fixed at the pin. On the graph
the derivative is $(p',2Rd')$, and on the target for the
exterior it is $(1,-2cd)$, by (32). The determinant of
the latter with the former is twice (45). This is the
first-order transverse residual after matching the linear
coordinate $\ell$, up to a positive multiplier upon choosing
the sign accordingly. One can see this by subtracting
from the target derivative the graph derivative times its
$\ell$ component before taking the determinant. At the
positive conic end $q=\delta w$ the limiting target
direction after scaling is $(1,2gt/s)$ in these coordinates,
whereas the limiting graph ray has direction $(1,0)$.
This gives the opposite sign with a strict scaled margin.

As in §30 the $F$ slot stays on the genuine side in all
roots, and the line restriction in §28 applies. Thus at
every occurrence of (45) the pin belongs to a listed
line interval, including possibly one of its ends. Except
at countably many parameters it is locally on a pure
line by C Theorem 5 and injectivity. On such a neighborhood
the graph $Q$ is analytic as in §28, including when $p$
is constant. Its $\ell$ coordinate remains nonsingular
by the chord estimate. Thus (45) persists on an open
interval. Choose a parameter there interior to a genuine
free graph subarc in the $\bar Q$ slot.

In this last test replace a small neighborhood in $\bar Q$
by a genuine traversal of the subarc. This is the replacement
of S §3 in a free graph coordinate. Take two generic cuts
strictly on opposite sides of the chosen position, with room in
the free interval. Use W up to the first cut and beyond the
second cut, and join to a genuine crossing between them,
trimming at the same coordinates. The new joins shrink to
the cuts. As the exterior part of the transition shrinks,
all roots there, including at $V=m$, tend to the chosen
$\bar Q$ position by the graph elimination. Thus for a
sufficiently short exterior part this slot is genuine at
all those roots, with room left. This also holds for all
pins in a small enough ball.

Consequently in a spanning connected first-limit family
only the conic side away from $m$ is possible for $V$,
since all four slots would otherwise be genuine. The only
eligible gate is in $\bar Q$. Exactly as after (33) this
precludes connected pin motion, a contradiction. We have
proved $R d'+c d p'\le0$ almost everywhere.

Finally $d>0$ and $R\sim cp$ with $p$ Lipschitz and
$p\sim c_1\lambda$ for a positive constant $c_1$. For
fixed sufficiently small $\lambda_0$,
$$
 \int_\lambda^{\lambda_0} \frac{c p'}{R}
   =\log\frac{p(\lambda_0)}{p(\lambda)}
                         +o(\log(1/\lambda))\longrightarrow+\infty .
$$
Indeed the error integrand is $o(1)/\lambda$, using the
bounded derivative of $p$. Integration of
$(\log d)'\le-cp'/R$ contradicts $d\to0$. This finishes
the extension. $\square$

## 33. Strict complementary anchors and an endpoint tie

In §29 suppose both axial intervals have positive length and
use their maximal continuations on the axis at the two visits.
They remain separated from $r$ by §10, and zero remains an end
of the first interval by S and the horizontal displacement at
zero. Suppose $2Y\in I+J$ on the paired passage and that there
is no initial continuation on $T$ past $m'$.

If the equation
$$
        z+a=2s,\qquad z\in I,\quad a\in J
$$
has a solution with one position an end different from zero
and the other strictly interior, then §§22–32 exclude this
configuration. In fact denote that end by $g$. Maximality
gives the departure in (24), with $g\ne s$ since $r<s$ and
the intervals are on opposite sides of $r$. We explain why
$J_g$ is monotone initially without assuming the direction
in (25).

The conic reversal test applies as in §31. For its local
variation hypothesis use $J_g$ on pure portions at $2Y-g$
by M, and $J_0$ likewise when $2Y$ is interior to $J$.
If $2s$ is an end of $J$ and $2Y$ falls outside $J$, use
$J_{2s}$ by M, since $2Y-2s$ is interior to $I$ for such
nearby heights. These two anchors are distinct in the
case where the last one is needed, since $2s=g$ would
give an interior position at zero. Thus away from finitely
many heights the difference of two locally monotone
quadratics gives local bounded variation. The horizontal
continuation check in §31 does not need (25): at $m$ there
is a repeated visit, and at $m'$ the unbroken continuation
on the conic has nonhorizontal tangent. So a horizontal
ray on either designated passage directed toward the axis
cannot continue through these contacts toward or across
the axis. The other end is repeated. This verifies (24).

### A tie at the inward ends

For one remaining configuration write
$$
     I=[0,b],\qquad J=[c,d_1],\qquad b+c=2s,\quad
                      0<b<r<s<c<2s\le d_1 .
$$
Use short continuations $D=(u,z)$ at $(0,b)$ and
$F=(w,h)$ at $(0,c)$ beyond their vertical intervals.
They cannot have $u\le0$ and $w\ge0$ respectively throughout
short initial intervals, with strict signs arbitrarily
early on each.

To prove this use $Q=(x,y)$ near $m$ as pin and the
genuine conic passage through $m'$ of §20. In the two
other slots start on the strict vertical portions a small
distance $\delta$ before their ends and continue through
those ends to points with the indicated strict signs,
keeping the continuations within $\delta/10$ of their
starts at the axis. With the opposite conic position
$(-q,L(q))$ the equations are
$$
   q=x-u-w,\qquad G=z+h-y-L(q)=0,\qquad
   B=-zu+hw-\frac{(h-z)H(Q)}{2(x+q)}=0.                      \tag{46}
$$
Indeed at midpoint, twice $(zu-hw)(x+q)$ equals
$(z-h)H(Q)$ by perpendicularity and
$x-q=u+w$, $z+h=y+L(q)$. The width $q$ is eliminated
with slack inside the genuine passage. The two diagonal
lengths stay bounded below by shrinking these windows.

We have $H(Q)\ge0$ by §21 applied at the reflected
passage. Choose a sufficiently short pin interval on the
walk starting at $m$, ending at a position with $H(Q)>0$,
which exists by absence of an initial conic continuation.
Uniformly for the whole pin interval $B$ is positive on
both terminal faces of the other two slots, since the
strict terminal displacement there is fixed in advance
and $H(Q)$ is small. On the final pin, $B<0$ at the
two initial faces' common corner. At a zero of $B$ on
the initial $D$ face, $F$ is on its continuation and
$G<0$ by the margin $\delta$. At a zero on the initial
$F$ face we have $G>0$ similarly. Thus the last pin
has odd degree: the two initial edges cross $B=0$ from
negative to positive, with opposite signs of $G$ at
the crossings, and the two remaining edges have $B>0$.
This winding calculation requires only continuity, since
one may approximate the boundary map keeping all these
strict clearances.

On all other pins the same boundary exclusions hold
whenever $H>0$. Additional boundary roots have $H=0$,
hence $u=w=0$ by (46). Use negative signs on this
closed aligned set and positive signs at the last pin.
The odd degree forces a link meeting both sets by N §§1–2.
This is impossible. Wherever $H>0$ in a compact band,
the genuine conic slot has its opposite off the conic,
so the angle is constant on connected parts in the
band by G, also in the second limit. More explicitly
trim to a continuum spanning from $H=0$ to the final
positive value by N §1 and then take subcontinua
spanning $[\eta,H_{\rm final}]$. One can take these at
late stages where the conic and off-conic conditions
are exact. Letting $\eta\downarrow0$ gives a fixed direction
from an aligned vertical placement to a strictly oblique
one, since $-zu+hw>0$ with opposite weak signs implies
$u\ne w$. This proves the assertion.

## 34. Equal products at the tied ends

Keep the tie of §33. A common strict sign occurring arbitrarily
early at both departures forces an exact relation. After shortening,
both departures take just this sign and their products
$$
                         k_D=zu,\qquad k_F=hw
$$
are monotone in the same direction, possibly with constant
intervals. At every common sufficiently small nonzero product
outside a countable set, the two positions are unique and satisfy
$$
                z+h=s+L(t-u-w),\qquad k_D=k_F.              \tag{47}
$$
The same holds at corresponding first ends and corresponding
last ends of any plateaus. This does not assert (47) on the
full product of two plateaus.

Here is a proof. We stay in small fixed windows of the two
departures, with their incoming vertical parts available.
The strict sign in question is denoted by $\sigma$.
Omit the countable set of local extremum values of either
product on these windows, the endpoint values, and all
constants $k$ for which $XY=k$ carries an interval of $K$
in the present coordinates. We first check that any
equal-product pair at a remaining small nonzero value satisfies
$$
                      z+h\ge s+L(t-u-w).                     \tag{48}
$$
If not, there is a solution of
$$
                    L(x)+L(x-u-w)=z+h
$$
slightly below $t$ by strict increase. Use the two conic
positions $T(x)$ and $T(-(x-u-w))$. Both are interior to
genuine conic passages, by §20 and the incoming side of §22.
More precisely the incoming-side assertion there used only
the cap assignment and N §2. With $D$ pinned and $F$ in
a sufficiently small neighborhood of the chosen preimage
of its product, use the midpoint equations to determine the
two conic parameters, with strict margins. Perpendicularity
is exactly $k_D=k_F$ by (46). Bracket the value on the
$F$ interval, possible by the local-extremum omission.
This gives odd degree. Vary $D$ on a short genuine first-exit
passage, using W for $F$. Only $F$ can be a gate and hence
it is fixed on a spanning first-limit continuum. The pin
therefore moves on one product level, contrary to its
omission. This proves (48).

### Strictly positive terminal residuals

First let $\sigma=+1$. Use two short terminal choices on
the departures, with positive products. Suppose the magnitude
of one terminal product is strictly greater than **all**
magnitudes in the other prefix. At the smaller terminal
assume in addition that the inequality in (48) is strict
at every position on the other prefix with that product.
Such choices cannot occur on windows tending to zero.

For this assertion start both intervals on their incoming
verticals as in §33, with the departures much shorter in
diameter than the initial vertical margins. These margins
also tend to zero. Use (46) again. At every sufficiently
early pin $Q$ with $H>0$, on the larger terminal face
$B$ has fixed strict sign. At a $B$ zero on the smaller
terminal face $G>0$, by the assumed strict inequality
and compactness as $Q\to m$. At zeros of $B$ on the initial
$D,F$ faces one still has respectively $G<0,G>0$ by
the same margins as before, since the other slot must
be on its continuation. No sign restriction is needed on
the prefixes before the terminals.

The degree is odd. In fact at both initial positions
$B<0$. It is also negative at the terminal
$D$ and initial $F$, and positive at the terminal $F$ and
initial $D$. Thus there is exactly one edge of odd
crossing parity on the initial faces, with $G<0$.
The smaller terminal edge has odd parity with $G>0$.

This forces the early pin passage onto one reflection
of $T$. More precisely take any small closed interval with
$H(Q)>0$ throughout. The odd degree at every pin requires
a link spanning the interval, using W for $Q,D,F$.
As in §22 there are no principal motions, since the
conic position is genuine and its opposite off the conic.
The angle and line of $DF$ are fixed by the finite gates
and the intersections on $T$. Thus the whole pin interval
lies on one reflection of the conic. These reflected supports
agree on overlapping open intervals by no pauses and finite
intersection. A positive component of $H$ cannot return
to zero in this early window: its two ends there would have
equal positions by §21 at $m'$ and that would repeat an
arc of its reflected conic. Nor is there an initial interval
at $H=0$ by hypothesis. Thus there is a whole punctured
initial interval on one such reflection. But for the
proposed sequence of windows the reflecting lines approach
the vertical axis, since the $D,F$ positions approach
$(0,b),(0,c)$. The initial intervals overlap, and the
one common reflected support must be $T$ itself. This is
impossible since $H>0$.

### Unique positions at ordinary products

For positive sign choose fixed terminal times on both
departures with positive products, so early that the
preceding exclusion holds for all shorter choices including
these ends. Shorten both prefixes so that every product
magnitude in them is smaller than **both** original terminal
products. At an unomitted positive level reached by both
shorter prefixes, each position is unique. Indeed if there
were two different $D$ heights use the larger as the smaller
terminal choice and the original $F$ end as the larger.
The residual against every matching $F$ on its original
prefix is then strictly positive, by (48) with the smaller
height. At fixed product $k$ the function
$$
              z+h-s-L(t-k/z-k/h)
$$
is strictly increasing in each height by the derivative
bounds for small $k$. The same argument works for $F$.

Choose still earlier positive terminals inside these
uniqueness prefixes, and shorten once more to stay below
both new terminal magnitudes. At every unomitted level
attained by both final prefixes (47) now holds. Otherwise
use either position for the smaller terminal choice and
the second pair's opposite terminal for the larger, since
every matching position on those prefixes is unique.

These assertions force positive and nondecreasing products
initially. Indeed any drop after a strictly positive value,
including any return to or below zero, traverses a whole
interval of positive values for a second time on disjoint
time intervals. The values can be taken below the maximum
reached by the other prefix by shortening first. This
would give a repeated arc or at least a common nontrivial
continuum: for an explicit argument on a repeated interval
of values, choose two traversals from its lower to its
upper end or conversely, with disjoint times. At all
unomitted levels the two positions agree. If a plateau
prevents pointwise agreement at some omitted level, see
the argument below for trimming past a plateau.

Indeed if the positions at unomitted levels had two
different accumulation points over one level in that
interval, choose pairs of those levels tending to it
with the indicated different limits. On each traversal
trim between the two values, staying in their closed
band. By compactness the limiting images would each
contain a continuum in that one product level between
the two different positions. In the small window this
level is a graph over height, so the same connecting
arc belongs to both traversals, impossible. Thus the
positions extend continuously over the interval, giving
a common continuum after all. This proves monotonicity,
and strict positivity follows by the arbitrarily early
strict sign. Formula (47) at corresponding plateau ends
follows by taking the unomitted levels from the respective
sides.

### Negative sign

If the positive sign occurs arbitrarily early for both,
the result just proved already excludes either departure
having early negative positions. So assume now that at
least one of the two departures is weakly nonpositive
initially. If every position of $T$ just above $t$ is
interior to a genuine traversal there, the proof of
(48) works also for the reverse strict inequality, with
negative products as well as positive ones. Thus (47)
holds immediately at every unomitted sufficiently small
negative product for every matched pair, and uniqueness
follows by strict increase in the heights. The same
argument gives monotonicity and the plateau assertion.

It remains to consider a missing continuation on this
side of the conic. Then
$$
                    x<t,\qquad H(Q)=O((t-x)^2)
                                                               \tag{49}
$$
on a sufficiently short initial interval off its start.
Indeed if the conic beyond $m'$ is locally pure throughout
a punctured neighborhood, the good-mark argument in §22
already supplies a genuine interval from $m$ toward larger
abscissas, since it uses only that purity and the immediate
change of support. Otherwise use §21, (23). To justify
strict departure before applying (23), the following
argument suffices. Between any two contacts with $T$
each intervening excursion has equal ends by §21.
Distinct contacts therefore require the intervening
conic segment in the image. Contacts beyond $m'$ toward
smaller widths cannot occur arbitrarily early since that
would repeat an arc. A positive excursion from $m'$ itself
has (49) throughout by (23) applied to its proper prefixes.
Hence $Y<s$, and it cannot return since $J_0$ is monotone
by §15, with $2Y$ in $J$.

An excursion starting from a contact on the larger-width
side stays at $Y>s$. In the coordinates of §21 directed
toward larger widths take a nonpure position strictly
between the starting abscissa and zero. The argument of
(23) with this one position shows that until its first
hit the depth is bounded above by $M$ times the squared
abscissa gap to that position. The hit is therefore
impossible. The depth bound gives $Y>s$ since conic height
there increases to first order in the tangent abscissa.
Now if $d_1>2s$ use §15 again. For $d_1=2s$ use M with
anchor $d_1$, since $2Y-d_1$ stays on a pure punctured
interval of $I$ near zero. The continuation beyond $d_1$
can be assumed off-axis arbitrarily early: otherwise extend
the upper traversal, giving the previous case. For a
horizontal germ at $d_1$ take the whole window sufficiently
short as in M. Thus a quadratic is monotone and an excursion
returning to its own start would repeat an arc on one
level. Hence any early second contact would give an initial
conic interval, excluded. This proves (49).

With (49), reflect the test (46), using $\bar Q$ as pin.
Choose both terminals with negative products, one with
magnitude larger than the entire other prefix, and take
the smaller terminal product at an unomitted value.
At matched products $k<0$ on the smaller terminal
face the new residual is strictly positive at the
limiting pin by
$$
       z+h\ge s+L(t-u-w)>s+L(t+u+w).
$$
Thus the same odd degree as in the positive case applies
with signs of the two abscissas reversed.

Here the output conic parameter is $v=x+u+w$. At every
root with $H(Q)>0$ we have $zu-hw=O(H(Q))$ by reflection
of (46). At least one departure is nonpositive in
abscissa, so $u+w\le O(H(Q))$ and (49) gives $v<t$.
Thus only the genuine incoming side of $T$ is needed,
with clearance on compact punctured pin intervals.
Use the generic conic chain of §22 if necessary after
excision. The reflected-support conclusion on these
intervals follows exactly as there. As the windows shrink
the fixed reflection approaches the vertical and we have
the same contradiction to $H>0$ as for positive sign.
This proves the assertion for negative sign as well.

## 35. Separated angular ranges at a split conic

The following result does not require an axial anchor. At a
point of a nonlinear rectangular hyperbola $T$, put the
origin at the point, the horizontal tangent and the positive
ordinate toward the exterior as in §23. Suppose the two
punctured sides of $T$ are available genuinely, locally at
each point. We need no passage through the origin on $T$.
Suppose two germs of $f$ from zero have positive ordinate
away from the start and bounded ratios of abscissa to
ordinate. Use the same common W approximations, and allow
the slots in a test to overlap in time.

**Separated ranges lemma.** If the two compact intervals
of cluster values of these ratios are disjoint, then they
are the two singletons $-1/\sqrt3,1/\sqrt3$.

In fact interchange the arms and reflect horizontally
as necessary so that on the right arm the lower limiting
slope $\gamma$ is positive. This can be done since the
two limiting intervals are disjoint. Let $\beta<\gamma$
be the upper limiting slope of the left arm. In this section
slope means abscissa divided by positive ordinate.

### Choosing an outer position

Use shrinking scales $\rho_n$ and pass to a local limit
after division by $\rho_n$. This limiting set has empty
interior by the local empty-interior theorem or uniform
porosity, as in C. Work in a fixed bounded box containing
the two initial arms up to their first hits of height four
in scaled coordinates. At a dense set of heights between
one and two the limit has no horizontal interval there.
Indeed for each rational pair of abscissas the heights
containing the intervening segment are closed and have
empty interior.

At any such height $h$ there is a point $(ah,h)$ in the
scaled left arm limit with crossings of the left arm in
arbitrarily small neighborhoods at these scales. We use
the following precise meaning. For every prescribed open
ball at the point, on a subsequence of the scales there
are left passages in the ball from height $h-\delta$ to
$h+\delta$, where $\delta>0$ is fixed on that subsequence.
One can choose the ball and then take all late scales on
one common subsequence for a countable nested set of balls.
To see this take limiting images of subpassages crossing
$[h-\delta,h+\delta]$ within that band on the way to the
first height two, for a decreasing sequence of $\delta$
and using a common subsequence. As $\delta\to0$ every
accumulation of the images is connected on the indicated
horizontal, hence a point. Take one such accumulation
and the corresponding subsequence of bands.

Every right-arm limit $(bh,h)$ at this same height satisfies
$$
           |b-a|\le1\qquad\text{or}\qquad
             a=-1/\sqrt3,\quad b=1/\sqrt3 .                 \tag{50}
$$
Use the pin on the right arm and the crossing on the left.
Translate both to $T$ by the same vector, requiring its
length to equal their distance. If the gap exceeds one in
these slope units, the scaled horizontal shifts are
$\pm h\sqrt{(b-a)^2-1}$. Unless both choices have some
zero output, choose a shift with both conic contacts
strictly away from zero. A small fixed ball as above
suffices. The horizontal difference and length equation
eliminate the two conic parameters with strict margins.
The vertical residual changes sign at the crossing ends,
since the scaled conic tends to the horizontal, with
$\delta$ now fixed. As in (27) vary the pin a small
distance at that scale on a genuine passage. The only
eligible gate is on the left arm and the two conic slots
exclude all motion. The simultaneous zero-output exception
gives exactly (50).

We can choose a sequence of outer positions on the left
arm, at heights $\tau\to0$ reached before the first height
$2\tau$, with the following strict inequality in the limit
for **all** right-arm positions at heights asymptotic to
$\tau$:
$$
                    b^2+1-(b-a)^2>0 .                       \tag{51}
$$
Here $a,b$ are the respective limiting slopes. This assertion
is made unless the conclusion of the lemma already holds.
Indeed if any crossing selected as above has $a\ne-1/\sqrt3$,
(50) gives (51) since $b\ge\gamma>0$. Take the corresponding
actual positions by diagonal choice converging to this
crossing position. One can for instance use the scaled
height $h\rho_n$ itself for $\tau$.

Otherwise write $k=1/\sqrt3$. If (51) cannot be obtained
as above, **every** such choice at every sequence of scales
gives $a=-k$ and admits also $b=k$. In particular every
local limit at zero contains the full four rays given by
the horizontal and the slopes $\pm k$ above it. Indeed
for any fixed sequence one has this on a dense set of
heights between one and two, then by closure on that
interval. Apply the same argument at all fixed multiples
of the chosen scales to cover the other heights.

### Isolation of the angles in a tangent limit

We explain why this last possibility already gives the
conclusion. A local limit containing those four rays has
no points with slope sufficiently close to, but different
from, $k$ or $-k$. For this check use C Appendix T1
in the local limit, available by diagonal approximation.
Each of the prescribed rays has a dense open subset of
parameters interior to genuine straight traces.

At a pin $(x,y)$ use the displacement test of §23 with
the ray $(k,1)$ and write $l=2k$. The three output
parameters are
$$
 T_+=x-ky,\quad
 V_+=\tfrac12(x-ky)+\sqrt{l^2y^2-(x-ky)^2/l^2},
 \quad W_+=V_++ly .
$$
These give respectively the horizontal contact and two
positive longitudinal coordinates on the ray. Indeed
translate $(x-ky,0),(x,y)$ together to the ray, with
the positive longitudinal shift. When $x/y$ is close to,
but not equal to, $k$, the outputs are nonzero and give a
transverse pin test with positive area. At least one
parameter must therefore be outside the dense open set
on its prescribed ray.

On the side $x/y<k$ use also the three outputs $T_-,V_-,W_-$
given by horizontal reflection, replacing $x$ by $-x$
in these formulas. They too give the transverse test,
since $|-x-ky|<ly$ and both longitudinal coordinates
are strictly positive. On the side $x/y>k$ use instead
the same-height translation from the negative ray as
in (50), with the three parameters
$$
             y,\qquad x+\Delta,\qquad -ky+\Delta,
                 \qquad\Delta=\sqrt{(x+ky)^2-y^2}.
$$
Both outputs on the horizontal are strictly positive.

No function of the first triple is proportional to a
function of either other triple on an open angular interval
near the direction $k$. Indeed at $(k,1)$ the value and
abscissa derivative of the first triple are respectively
$$
             (0,1),\quad(l,1/2),\quad(2l,1/2),
$$
and for the second and third triples they are
$$
        (-l,-1),\quad(0,-2),\quad(l,-2),
          \qquad (1,0),\quad(l,3),\quad(0,2).
$$
Among those vanishing at the point, the first one is
linear and the other two have nonzero second derivative.
The functions are analytic and homogeneous, so a joint
level of two such nonzero functions from the respective
triples is locally discrete. In fact their ratio at
$y=1$ is nonconstant, fixing isolated angles, and the
scale is then fixed.

If any point in one of these open sectors existed, take
a bounded nontrivial trace about it inside the sector by
first exit, then a simple arc trace therein, by C Appendix
T1. By the two transverse tests and Baire there is a
subarc on which one output of each triple misses the
corresponding dense open set throughout. Continuity
makes both outputs constant, contrary to the preceding
check. Reflection proves isolation at $-k$ too.
Each original cluster interval contains its specified
slope by the outer-position argument and cannot contain
any different nearby one, by scaling sequences of
positions. The intervals are therefore singletons.

### The inner position and an angle extremum

It remains to consider (51). Take the coordinates
$$
         X=(x,h),\quad A=(u,s),\quad B=(v,t),\quad
                      Y=(q,f_0(q))\in T .
$$
Here $X$ is on the right arm near its **smallest** limiting
slope $\gamma$. The position $A$ varies on the left arm from
zero to one selected outer position at height $\tau$.
The position $B$ varies on the right arm from zero to its
first height $3\tau$. We will use $h\ll\tau$. After eliminating
$q=x+u-v$ with slack in a small conic chart the equations of
midpoint and equal lengths become
$$
       K_1=t-s-h+f_0(q)=0,\qquad
                  K_2=|B-X|^2-|B-A|^2=0 .
$$
There are opposite strict signs of $K_1$ at the ends for
$B$, since $f_0\le0$ and $f_0(q)=O(\tau^2)$ and $s\le2\tau$.
At $A=0$ and $K_1=0$ one has $t=h+O(h^2)$, since
$t=h+O((h+t)^2)$ in the bounded slope ranges. Thus
$$
            K_2/h^2=(x/h)^2-2(x/h)(v/t)-1+o(1)<0
$$
uniformly for $x/h$ close to $\gamma$, by $v/t\ge\gamma-o(1)$
and $\gamma>0$. At the other $A$ end and $K_1=0$ we have
$t/\tau\to1$ as $\tau\to0$ and $h/\tau\to0$. Now
$K_2/\tau^2$ is strictly positive by (51) and compactness.
Thus fix one sufficiently small $\tau$ and take every
sufficiently small $h$ with slope in the indicated inner
neighborhood. These strict signs give odd degree, with
no monotonicity required. For example interpolate $K_2$
to a linear sign change in the $A$ time and then $K_1$
in the $B$ time.

There can be no root with $Y=0$. Otherwise $|X|=|A|$
and $B=X+A$, so the angle of $B$ is the mean of those
of $X$ and $A$. In the angles $\arctan(x/h)$ from the
vertical this mean is bounded strictly below $\arctan\gamma$
by the gap between $\beta$ and $\gamma$, a contradiction.
The diagonals stay separated at the fixed pin: $X,A$
cannot coincide and $B,Y$ have different ordinates.

Vary the pin on a sufficiently short time interval of
its passage. Use W for all three off-conic slots and
excise $Y$ to genuine conic crossings, with a finite
chain of generic conic joins if required. The same
fixed-line argument as for (30) puts the whole pin
interval on one line of $XA$. For a chain use the
argument of §22: a sole nonlinear gate on $T$ fixes its
opposite on any connected part not using the other
gates, and no principal motion is possible. The line
does **not** go through zero, since $A$ and $X$ have
strictly separated angles and positive ordinates.
The pin argument therefore makes the right arm locally
straight on a line missing zero wherever its slope is
sufficiently close to $\gamma$ and it is sufficiently
near the start. Local lines coincide throughout each
open time component, since the walk has no pauses.

This contradicts the lower cluster value $\gamma$.
Indeed on such a line the injective traversal has
strictly monotone slope. Every sufficiently early
component of slopes below $\gamma+\delta$ for a small
fixed $\delta$ would have both ends at that level,
or run up to the starting time, which is impossible
on a line missing zero. At most one component reaches
the far end of the short window. This proves the
separated ranges lemma. $\square$

## 36. The positive common sign at the tied ends is impossible

Keep §34 including the orientation of $m$ to the right. We
exclude $u,w>0$ on the departing intervals beyond the verticals.
Thus the only possibilities left in this inward tie are
$u,w<0$ or the opposite weak signs $u\ge0,w\le0$.

### A choice of pins

Take a sequence of times on $Q$ tending to its start, with
$H_n=H(Q_n)>0$, where $Q_n=(x_n,y_n)$. They can be chosen to
have this additional property: no neighborhood of such a time
on $Q$ lies on the reflection of $T$ in any line sufficiently
close to the vertical axis, with a **fixed** neighborhood of
that axis in the space of lines. Indeed if arbitrarily early
positive times are not locally on any reflection, use them.
Otherwise, by finite intersection of distinct supports and no
pauses, each sufficiently early time component of $H>0$ lies
on one reflected support. There cannot be an early component
returning to zero: its two end positions coincide by §21 applied
at the unbroken reflected visit, and returning along a hyperbola
branch repeats an arc. The absence of an initial conic interval
therefore leaves just one punctured initial interval of positivity.
Its reflected support differs from $T$. Reflections in lines
tending to the vertical have supporting conics tending to $T$,
so the additional property holds also in this case.

We may thus use either version of (46), at $Q_n$ or at its
reflection, in any sufficiently small fixed windows of $D,F$
with their initial vertical portions, without an odd degree
whose conic slot is genuine. Indeed all lines $DF$ in these
windows are as close to the vertical axis as required. Odd degree
would persist on a short pin interval with $H>0$ and force a
local reflection as in §34. In the reflected test, if both
punctured sides of $T$ at $m$ are available, odd degree thus
requires a root with the conic slot at $m$ itself, by excision
and the generic conic chains of §22.

### Obtaining $x_n<t$ and $y_n<s$

If the necessary continuation on the larger-width side of
$m$ is missing then (49) gives both inequalities for large $n$.
Otherwise use the reflected test, with
$$
        v=x_n+u+w,\quad
        G=z+h-y_n-L(v),\quad
        B=zu-hw-\frac{(h-z)H_n}{2(x_n+v)} .
$$
Take fixed ordinary terminal products with the $F$ product
larger, using initial vertical margins $\delta$ as before.
The initial $D$ and terminal $F$ faces have $B<0$. On the
initial $F$ face at $B=0$ we have $G>0$. On the terminal
$D$ face at $B=0$ we have $G<0$ for large $n$: by (47)
its limit there is
$$
                 L(t-u-w)-L(t+u+w)<0 .
$$
These two faces have opposite endpoint signs of $B$, so
the degree is odd. Consequently a root at $v=t$ is necessary.
At this root
$$
          k_D> k_F\ge0,\qquad
          x_n=t-u-w<t,\qquad z+h=s+y_n<s+L(x_n).             \tag{52}
$$
This gives $y_n<s$ as well. These assertions hold for all
large $n$. In (52) the chosen $D,F$ depend on $n$.

### A height drop at every product

Use the unreflected test (46). Its initial $F$ face has
$B<0$, and at $B=0$ on the initial $D$ face we have $G<0$.
The following observation applies with either choice of
smaller terminal product in short enough fixed prefixes.
Take two positive terminal products, one strictly smaller
than the other. For large $n$ the larger terminal face has
strict sign of $B$, negative for $D$ and positive for $F$.
There must be a root of $B=0$ with $G\le0$ on the smaller
terminal face. Otherwise that face has $G>0$ at every
$B=0$, giving odd degree as in §34. The threshold on $n$
for this assertion is uniform if the smaller terminal
ranges in a compact interval of positive products strictly
below the larger. Indeed the only necessary estimates are
the strict corner and face signs of $B$ and the initial
vertical margins for $G$; strict positivity on the smaller
terminal, if it occurs, need hold only for the particular
test being contradicted.

For a small positive product $k$ write $D_L(k),D_R(k)$
and $F_L(k),F_R(k)$ for the first and last positions at that
product, with heights $z_L,z_R,h_L,h_R$ respectively. On
every plateau of $F$, the height decreases along it. To see
this, take the smaller terminal anywhere on that plateau,
the larger terminal on $D$ at a fixed higher product. At
the required point on the smaller face $k_D<k$, with
$k_D\to k$. Thus $D\to D_L(k)$ by monotonicity. Taking
limits in $G\le0$, using (47) at the first ends and strict
increase of the residual in each height, gives $h\le h_L(k)$.
Along a plateau the position is on one product graph and
the height is injective by no repeated arcs, proving the
assertion.

Now take the smaller terminal $D_R(k)$, with a fixed
higher terminal on $F$. The point on the smaller face
has $F$ at a product $k'$ satisfying
$$
             c_0 H_n\le k'-k\le C_0 H_n
$$
for fixed positive constants, by (46). At the height $h_R(k)$
the residual with this product would satisfy
$$
 \begin{split}
 z_R(k)+h_R(k)-y_n-L(x_n-u-k'/h_R(k))
     &\ge s-y_n+c_1(t-x_n) ,
 \end{split}
$$
by (47), $u=k/z_R(k)$ and strict increase of $L$ with
derivative bounded below in the relevant neighborhood of $t$.
Since the actual residual is nonpositive and the derivative
in height is bounded above and below by positive constants,
the plateau assertion gives
$$
               h_R(k')\le h_R(k)-c_2(t-x_n).                 \tag{53}
$$
All these estimates are uniform for $k$ in any fixed compact
inner interval of sufficiently small positive products.

Iterate (53) from any such $k_1$ up to the first product
at least $k_2>k_1$ in that interval. If the continuation
past $m$ was missing, (49) shows the total drop would grow
without bound, since there are at least
$(k_2-k_1)/(C_0 H_n)$ steps. This is impossible. In general
the final product tends to $k_2$ from above, allowing equality.
By right continuity of last positions we obtain
$h_R(k_2)\le h_R(k_1)$, so $h_R$ is nonincreasing.

Finally take (52). If $k_D$ itself is a plateau, we also
need its first height. Monotonicity of $h_R$ gives
$h\ge h_L(k_D)$ whenever $0<k_F<k_D$, and also if $k_F=0$
since the initial vertical there has $h\ge c$. Moreover $h$
is at least the height of **either** matched plateau end
at $k_D$. Choose the end having smaller $D$ height. The
actual $D$ height is no smaller since its plateau is also
a graph traversed injectively. Evaluate
$$
               z+h-s-L(t-k_D/z-k_F/h).
$$
Increasing $k_F$ to $k_D$ increases this expression, so
to use the height comparison we must keep track of this
change. Equivalently, compare the expression using the
*actual* loss of depth in (52).

At the actual products the expression is
$-H_n/(y_n+L(x_n))$. Increasing $k_F$ to $k_D$ changes
it by exactly
$$
          L'(\xi)\frac{h-z}{2(x_n+t)h}H_n
$$
for an intermediate $\xi$, by the equation $B=0$ of the
reflected test. The coefficient tends to
$(c-b)/(4sc)<1/(2s)$, since $u+w=t-x_n\to0$,
$z\to b$, $h\to c$. Thus the expression remains strictly
negative after this change. But with both products now
equal to $k_D$ it is at least zero by the height comparison,
strict increase in each height and (47) at the selected end.
This contradiction proves the exclusion. $\square$

## 37. A comparison through the other visit

We exclude the negative common sign in §34. Unlike §36, this
requires using a passage from the conic on the **larger**-width
side of $m$ into the outgoing passage $Q$ on the right.
We give details of the degree comparison, including the use
of the two different stages.

Write the positive magnitudes of the products as
$$
       a=-zu,\qquad d=-hw.
$$
On matching products $a=d=k>0$ we have the formula
$$
          z+h=s+L(t+k/z+k/h)                                 \tag{54}
$$
at ordinary levels and corresponding first and last ends by
§34. We use the same small prefixes and first and last notation
as in §36.

### Access to the larger-width side

The left conic continuation past $m'$ is locally pure
throughout a punctured neighborhood. Otherwise (49) holds by
the proof of §34. The reflected test in the last paragraph of
that section then gives a contradiction: at its roots
$v=x+u+w<t$, and the limiting terminal residual is strictly
positive with the two negative displacements. This argument
for purity needs no assumption that a right continuation is
missing. Consequently the good-mark argument of §22 gives
the right continuation, in the fixed-stage window of $B$ as
in the first part of §24.

We use only the following weak form of access. From a position
$T(t+\varepsilon_j)$, $\varepsilon_j>0$ possibly tending to
zero, we can go on a single fixed-stage W interval to a position
arbitrarily close to a specified early $Q_*$ on $Q$. The whole
passage can be required in an arbitrarily small neighborhood of
$m$ by prescribing the neighborhood first, then taking $Q_*$
sufficiently early and the stage sufficiently late. As usual,
positions at that stage are limits along the approximating
sequence. Indeed choose the short $B$ window first. It contains
a short initial piece of $Q$ by lifting the retained visits,
and contains a position on the larger-width side as just shown.
If a time interval of $f$ itself supplies the latter, lift that
interval too. Otherwise use the supported abscissas $[t,k_j]$
in the window, shortening if necessary. Take the intervening
stage passage, without any claim that the full passage is
genuine or that it avoids other sectors. This uses neither
transversality nor the directional conclusions of §23.

### A projection with one genuine conic position

Throughout this argument take $V=T(-q)$ on the genuine
interval through $m'$. The other three slots are $X$ near
$m$, $D,F$ near their tied ends. We use the following form
of G. In any sufficiently small neighborhood with $a,d>0$,
a nonconstant connected first-limit family using only finitely
many W gates either lies in a single assignment with $X$ on
$T$ and $a=d$ constant, or has **one fixed line** of $DF$.
Indeed any nonconstant one-gate principal motion off the
mirror direction must move $V$, hence use that same conic in
the opposite pair. Its complementary level for $D,F$ is
nonzero here. Such a principal piece with both levels nonzero
does not attach to the mirror network, by G §§5–6. In the
fixed direction the line is fixed by the finite gates as in §22:
a gate on $DF$ fixes it immediately, and a gate at $X$ leaves
finitely many $V$ by linear intersection with $T$. The same
fixed-line conclusion holds without the condition $a,d>0$
whenever $X$ is off $T$ throughout, since then no principal
motion is possible. If $X$ varies on the fixed-line family,
at least one of $D,F$ moves, since their midpoint is the
projection of $V$ onto that line and $V$ cannot move on a line.
In particular the line is listed, meaning it contains a
nontrivial interval in $K$.

### The two rectangles

Fix an ordinary small product $k>0$. Use a fixed larger
terminal product on $D$. As in §36 omit the countably many
plateau levels and assume both positions at $k$ are unique,
writing $D_k,F_k$ for them. Also omit the countably many
products whose graph $xy=-k$ is listed and the products for
which $F_k$ lies on two distinct listed lines. Assume for now
that the line of $D_kF_k$ is **not** listed.

Take the $F$ terminal at $F_k$ in (46). At an early pin
$X=Q_*$ with $H(X)>0$ use the intervals from the two initial
vertical margins to the two terminals. This is the first
rectangle. The conic parameter $q$ is always eliminated
with slack. Now
$$
                     B=a-d-\frac{(h-z)H(X)}{2(x+q)}.
$$
On the initial and terminal $D$ edges it has strict signs
$-,+$ respectively, and at the initial $F$ edge $B=0$
requires $G>0$. The only possible boundary root is at $F_k$.
We claim that if there is **no** root on this terminal edge,
the first rectangle has odd degree, provided $Q_*$ is
sufficiently early depending on $k$.

Otherwise the parity of $B=0$ crossings with $G>0$ on the
$F_k$ edge is odd. This is the mod-two winding calculation:
the initial $F$ edge contributes one since it crosses from
$B<0$ to $B>0$ with all crossings at $G>0$, and the two
other edges have none. One can use a small polygonal
perturbation on the cleared boundary throughout.

For the second rectangle hold $F_k$ fixed, take the same
$D$ interval, and vary $X$ on the passage from
$T(t+\varepsilon_j)$ to the endpoint near $Q_*$ just
described. The initial and terminal $D$ signs are again
$-,+$, since $d=k$ and $H(X)$ is uniformly small. At the
new $X$ start the only possible $B=0$ is at $D_k$, and
there $G<0$ by (54) and strict increase of $L$. At the
other $X$ end the crossings with $G>0$ have odd parity.
Thus this second rectangle has odd degree.

For precision in this comparison use the first rectangle
on the limiting walk and preserve its terminal edge parity
by strict clearance. Choose the fixed stage $j$ for $X$
sufficiently late that this parity holds at its far end.
Keep this stage fixed and use $D$ on a still later W stage,
chosen *after* $\varepsilon_j$ is known. This preserves the
strict clearance at the $X$ start however small it is. Use
the actual stage paths for the $X$ variable, which need
only satisfy the indicated uniform bounds throughout and
the conditions on their two ends. The computation by edge
parities uses no uniform parametrization of these passages.
As in N §1 the same degree is obtained with the conic
position on its genuine approximations by straightening in
the conic coordinate. For the application of G there is a
single finite list consisting of the gates of the chosen
stages. Each individual slot still has the contiguous
passage property and finite trace cover, and a positive
first-limit root requires one of these gates since otherwise
all four slots are genuine. No cyclic order on the test
slots is needed.

Vary the pin $F_k$ on a sufficiently short genuine passage
starting there and reaching a positive displacement, using
first exit in the approximations. All strict clearances
persist. At every root, $F$ is close to $F_k$ and $D$ is
as close as desired to $D_k$ by uniqueness at the product,
by making the $X$ neighborhood small first. Thus $a,d>0$.
The required spanning first-limit family cannot be principal,
since the genuine pin starts at $F_k$ and the level $xy=-k$
is not listed. In the other case its fixed line is listed,
since $F$ moves on it. It passes through $F_k$, and we may
require its direction as close as desired to $D_kF_k$ by
the same small neighborhood condition. There is at most one
listed line through $F_k$, and that one differs from
$D_kF_k$ if present. Choosing the neighborhoods in this
order gives a contradiction. This proves the claim.

### A terminal root on an entire interval

Choose a short closed interval of $Q$ with $H>0$ containing
one of the pin times of §36 in its interior, sufficiently
early for this $k$. It may be shortened as much as needed,
keeping that time interior. We claim that **every** pin
on its interior has a root at $F_k$.

If not, the preceding comparison gives odd degree at such a
pin. The pin cannot be the chosen time itself, since that
would force a local reflection as in §36. Vary it from the
pin of odd degree to the opposite end of the closed interval,
past the chosen time. By N §§1–2 a connected family must
reach either the far pin end or a terminal $F_k$ root. In
detail the starting pin face is cleared on its boundary,
and all other boundary parts are cleared except the far pin
face and the $F$ terminal. Put one sign on the starting face
and the other on these two closed parts. Their simultaneous
zeros are disjoint, with a compact gap. Use W for the three
walk slots as in §34. A resulting family has one fixed
line of $DF$ since $H>0$ on the compact pin interval.
This holds in the second limit too by taking limits of
the fixed lines; $D,F$ are uniformly separated.

Reaching the far end would put $Q$ on a single reflection
through an interval containing the chosen time in its
interior, impossible. If the family reaches $F_k$, it
does so at a different time of $Q$ from the starting pin,
by the missing terminal root. Hence $X$ varies by no pauses,
so this fixed line is listed also in the second limit. At
the terminal $D$ is as close as desired to $D_k$ for our
sufficiently early pins, by the equation $B=0$ and
uniqueness. Thus as before we have a listed line through
$F_k$ with forbidden direction. This proves the claim.

For fixed $F=F_k$, the root $(V,D)$ at each such pin is
unique and depends continuously on $X$. Indeed the equation
$$
                      |V-F|^2=|X-F|^2
$$
has strictly positive derivative in $q$ on the left,
since at the limiting positions it is $2t(2-c/s)>0$.
Then $D=X+V-F$. On any closed inner time interval of
positive length we therefore have a nonconstant continuum of
positive rhombi with vertex $F_k$ fixed. Exclude the
countably many $k$ for which $F_k$ is the center of a listed
circle. Now on every nonconstant subcontinuum $X$ moves by
uniqueness, $V$ moves since otherwise $X$ moves on such a
circle, and $D$ moves since otherwise the direction and
midpoint fix $V$ up to finitely many choices on $T$.

Apply J §2 to this moving continuum with $F_k$ fixed and
$D$ its opposite. For clarity, the listed nonlinear
hyperbola in that theorem, if it contains $F_k$, need
not be $T$ in this application. We verify below why the
alternative in which $D$ stays on the same listed support
causes no difficulty.

If that support is a line, either $D$ is off it on some open
subinterval, or $D$ stays on it throughout. In the former case
J §2 (5) is impossible. Indeed $V$ moves on the nonlinear
conic $T$, so the only candidate has $X$ on the same conic.
In the latter case $X$ lies on the reflection of $T$ in that
line, impossible on a closed inner interval containing the time
of §36 in its interior.

For a nonlinear prescribed support one may simply apply the
proof of J §§2–3 with the additional conditions that $V$ is on
$T$ and $X$ is separated from $T$. More precisely, for each
prescribed nonlinear hyperbola only countably many fixed
vertices there admit such a moving family. In the perfect-set
selection impose the indicated closed conditions with a
positive lower bound on the separation. In J (6) and through
the regularity argument the relevant line exclusion is that
the fixed vertex lies on no listed line, which omits countably
many points on the prescribed nonlinear support. No exclusion
of $D$ from that support is needed for the regularity or analytic
completion. In the final analytic alternative the fixed-vertex
arc is that nonlinear support, so the parallel-lines case is
impossible. The opposite pair $V,X$ must therefore lie on
one complementary level, and $V$ varying on $T$ identifies
this as $T$, contrary to separation. This also explains why
one cannot just apply the weaker nonlinear conclusion of the
statement in J §2. All supports in its list are countable.

Consequently for all but countably many sufficiently small
positive $k$, the line through $D_k,F_k$ is listed.

### The direction cannot jump upwards

Use the first rectangle at the special pins of §36, which
forbid odd degree also without the hypothesis on the line.
With either terminal smaller, there must be some $B=0$
on the smaller terminal face with $G\ge0$. Indeed the
initial $F$ face has $G>0$ on its odd crossings of $B=0$,
the initial $D$ face has $B<0$ and the larger terminal
face has strict sign. As in §36 keep the products fixed
before taking $n$ large.

On a $D$ plateau at $k$, take any point as the smaller
terminal. The corresponding $F$ product is strictly less
than $k$ and tends to $k$, so its position tends to
$F_L(k)$. By (54) and strict increase in each height we
obtain $z\ge z_L(k)$. Thus the $D$ plateau runs upward
by injectivity. On an $F$ plateau the corresponding $D$
product is strictly greater, so we obtain $h\ge h_R(k)$
by the same reasoning at the last ends. Thus the $F$
plateau runs downward.

Consider the slope of the line $D_RF_R$ as abscissa per
unit of height:
$$
                 \lambda(k)=\frac{k}{z_R(k)h_R(k)}>0 .
$$
It is right continuous with left limits from the first
positions. Its range is countable by the listed-line result
and it tends to zero at zero. All jumps are **downward**.
Indeed at fixed $k$ on (54)
$$
          \frac{dh}{dz}
            =-\frac{1+L' k/z^2}{1+L' k/h^2},
$$
with $L'$ evaluated at $t+k/z+k/h$. Thus $zh$ is strictly
increasing in $z$ in the small neighborhood, since
$h-z$ stays positively separated. Compare the two matched
ends using this local graph, with $z_R\ge z_L$.

A right-continuous function starting at zero with left
limits and no upward jumps must attain every intermediate
value on the way to a positive value, by the first time
it reaches or exceeds that intermediate value. This
contradicts the countability, proving the exclusion.
$\square$

## 38. Doubling with an arbitrary Lipschitz graph

The doubling test in §26 admits the following extension.
Suppose at $m$ both punctured sides of $T$ are available
as genuine conic intervals, a single limiting direction
transverse to $T$ is allowed outside $T$, and there are two
distinct visits of $f$. Then **no outgoing passage of $f$ in
this direction is a Lipschitz graph over its tangent ray**.
Here graph over the ray means the projection along the ray
can be used as parameter, with a uniform Lipschitz bound
on the perpendicular coordinate. We make no restriction on
which slopes in this graph could occur on the reflections of
$T$. This removes the sector requirement on secants used in
the first doubling test of §26.

Again write $m=0$ with the ray positive horizontal,
$Z(x)=(x,G(x))$ for the proposed graph, $G=o(x)$. We have
another passage $E$ of $f$ off the conic from zero with no
return to zero up to its other end. Indeed the two conic
sectors are locally pure, and each can be entered along the
walk from zero at most once by no common arcs. At least
two of the four time sides must use the transverse sector.
One is $Z$. On another use a component off zero, allowing
earlier returns. Work on a sufficiently short such initial
interval; the images on $E$ and $Z$ have no common arc.

Define
$$
       Z_*(x)=(x,G(x+v(x))-G(v(x)))
$$
by the last equation of (30) exactly as in §26. It is a
Lipschitz graph with the same tangent at zero, and
$v(x)$ is strictly increasing with $v(x)\sim x$.
Recall the argument. In $x/2\le v\le3x/2$ the derivative-free
Lipschitz bounds in either variable on the squared graph
terms of (30) are $o(x)$ locally, whereas the two square
terms $v^2,-x^2$ have strict bounds of order $x$ with
opposite signs. This gives uniqueness, local two-sided
slope bounds for $v$ and the asserted facts.

### What happens off both graphs

On **any open time component** of $E$ off $Z\cup Z_*$
the passage is on a single straight line arbitrarily close
in direction to vertical, uniformly as the neighborhood
shrinks. In fact take $X$ on this component, $A,B$ on $Z$
and $Y$ near zero on $T$ in (28). On the scale of $x=X_x$
the model has the simple root at $A=(1,0)$, $B=(2,0)$,
$Y=0$: the length equation determines the first abscissa,
the transverse coordinate determines $Y$ and the other
abscissa follows from the midpoint. Thus there is odd
degree in a small fixed scaled box, and all roots approach
the model as $x$ decreases. At each such pin the diagonals
are separated since $X$ is off $Z$. There is no root with
$Y=0$ by (30) and $X$ off $Z_*$. Excise to the punctured
conic sides. The same remains true on a short closed time
neighborhood of the pin, keeping all strict margins and
using one side with odd degree.

Vary $X$ over that interval **on $E$**, using W for $X,A,B$.
Exactly as for (30), or the last test of §35, there is no
principal motion since $Y$ is on $T$ and its opposite $B$
off $T$. Use genuine intervals with the generic conic chain
if necessary. On a spanning family the line of $XA$ is fixed,
and it is almost vertical since perpendicular to $BY$.
Thus the pin interval is on this line. Such lines coincide
on overlaps by no pauses, proving the assertion on the
component. In particular its abscissa variation is bounded
by $\eta$ times its ordinate variation with $\eta$ as small
as desired. Each component is injectively traversed, since
a return on a line would repeat an arc.

### No connectors

Take $\eta$ much smaller than the reciprocal of one plus
the larger graph Lipschitz constant. Any component strictly
between the ends of our chosen passage, when completed by
its two limit positions, has one end on each graph. The ends
cannot be on the same graph by the steepness estimate and
injectivity. Nor can such a component start at zero, which
belongs to both graphs. An open component extending to the
far end, if present, can be discarded by shortening to an
earlier time unless it is the entire interval; that case
contradicts the horizontal limiting direction. Thus any
component arbitrarily near zero supplies a contact $P$ of
$E$ with $Z$ off $Z_*$, at a time interior to the chosen
passage.

Near that time $E$ avoids $Z_*$. Times of $E$ off $Z$ are
dense since $E,Z$ share no arc. No open component off the
graphs can have two ends in that neighborhood, since both
would lie on $Z$. Consequently on both time sides of $P$
there is a straight segment of $E$ going from $P$ toward
$Z_*$. More explicitly one can restrict to the interior
of the earlier time window, so both segments belong to
components with both ends on the graphs. They leave $P$
on the same vertical side, since every such steep segment
to $Z_*$ has that sign by the Lipschitz bound of $Z_*$
and the height of that graph directly over $P$. They are
distinct rays since the walk cannot repeat a segment.

These two nearly vertical rays at $P$ contradict the
passage of $Z$ through $P$. To see this, translate $P$ to
zero and take a nearby point $W$ of $Z$ on either side of
it. Let $a,b$ be unit directions of the two rays, ordered
so that $W$ is on the $b$ side of the line of $a$.
The vector $V-W$ is parallel to $a$ at
$$
                    V=\frac{[W,a]}{[b,a]}\,b ,
$$
where brackets denote determinant. This is on the positive
$b$ ray. The slope bound on $Z$ gives
$|[W,a]|\ge c|W|$ with $c>0$ independent of the contact.
Since $|[b,a]|\le 2\eta$ we can require $|V|>10|W|$.
Translate $W,V$ together to the positive $a$ ray by a
shift of length $|V-W|$ with positive longitudinal component.
Indeed the necessary transverse shift has magnitude at most
$|W|$, so both targets are strictly positive. These are three
nonzero ray positions, arbitrarily near zero as $W\to0$ at
this fixed pair of rays. The test with $W$ pinned is simple:
the transverse projection determines $V$, the length
equation has strict derivative in the longitudinal shift,
and the two targets are then fixed. It has positive area
since $[W,a]\ne0$. The three targets are interior to
genuine straight passages by C Theorem 5 for sufficiently
small choices, impossible. This rules out the components.

### The second test

We conclude that an initial piece of $E$ lies on $Z_*$
by density of its positions off $Z$. It gives an entire
initial traversal of this graph. The two graphs cannot agree
on any open interval there. Use an open interval where they
differ, with $X$ on $Z_*$, $A$ on $Z$ and now $B$ on $Z_*$
as well. The same model and odd degree apply. A missing root
at $Y=0$ would put a subinterval of the pin graph on a steep
line, impossible by its Lipschitz bound. Hence at every
such $x$ a root has $Y=0$. Then $|A|=|X|$ gives the same
$v(x)$ by strict increase of $v^2+G(v)^2$ and the defining
identity. Thus
$$
                     Z_*(x+v(x))=X+A=Z(x+v(x)).
$$
The parameters can be taken so small that all these positions
are on the chosen traversals. Strict increase and continuity
supply a common arc. This contradiction proves the extension.
$\square$

## 39. Opposite signs at the tied ends

After §§33–37 the remaining inward tie has $u\ge0,w\le0$
on short departures, strict arbitrarily early on each. We
show that it requires a decreasing height and a particular
strictly ordered pair of quadratics:
$$
 \begin{gathered}
       H(Q)>0,\qquad J_c(Q)<J_c(m),\qquad y<s,\\
    H\ \text{nondecreasing},\quad J_c\ \text{nonincreasing},
       \quad y\ \text{strictly decreasing}.
                                                               \tag{55}
 \end{gathered}
$$
These statements refer to a punctured initial interval after
the split, under the same immediate-departure hypothesis as
in §33.

### Both sides and their exterior

Use the left reflected test of §36. Here it has odd degree
at **every** sufficiently early pin with $H>0$, by the
corner argument of §33 with signs reflected. Fix both
strict terminals and vertical margins before shrinking
the pin neighborhood. At a root
$$
      v=x+u+w,\qquad
      0\le u-w=O(H),\qquad z+h=y+L(v).
$$
If the left conic beyond $m'$ is nonpure arbitrarily close
to $m'$, (49) holds by the proof in §34, and thus $v<t$ at
every root. At a pin time chosen as in §36 we can excise
to that genuine side, impossible. So the left conic is
locally pure on that punctured side, and §22 gives the
larger-width right conic continuation in the $B$ window.

In particular all sufficiently early positions of $Q$
other than $m$ have $H>0$. First, a different contact
with $T$ would require the intervening conic interval by
§21 at $m'$. The smaller-width interval would repeat an
arc. The larger-width interval is pure on the left, so to
reach it from $m'$ inside a small patch the passage would
have to traverse it from $m'$ itself. The start of that
traversal might for now be a later return to $m'$.
We next rule out such returns.

In fact $K$ near $m$ lies on $T$ and its exterior. For
any $X$ on the interior side the **right** test (46) with
the same terminals has odd degree by §33, reversing the
sign of $B$. Vary the pin on any sufficiently short
genuine first-exit trace confined to that side. The
resulting spanning family forces this trace on a reflection
of $T$ in a line as close to the vertical axis as desired
by taking the two terminal windows small first. This
uses the fixed-line argument of §37 with $V$ genuine
through $m'$, and $X$ off $T$. On the other hand by
C Appendix T3, every such pin must have one of its three
conic outputs exactly at $m$, since each nonzero output
is interior to a genuine conic traversal. Thus it lies on
one of three fixed analytic germs, none contained in $T$.
For details parametrize the two outer contacts by the
length of their chord segment to the middle one. With
the middle contact prescribed at $m$ take the two conic
positions at this small common distance. With one outer
contact prescribed at $m$ take the middle conic position
at that distance on the desired side, then the other
outer contact at the same distance on the farther side.
These are analytic in the distance by regular analytic
parametrization and inversion of signed chord length.
Their output is the sum of the outer positions less the
middle one. It is strictly on the interior side for
positive distance by strict convexity. A nontrivial
trace on a reflected conic in this union implies one
germ contained in that conic by analytic uniqueness.
Only finitely many supports are possible, all distinct
from $T$. By shrinking the terminal windows in advance
these can all be avoided. This proves the assertion.

### The seam or a single reflection

On any sufficiently early open time interval with $H>0$
we have the following alternative at each time. Either
there is a seam root of the reflected test with $v=t$,
or $Q$ locally follows a single reflection as in §36.
In the latter case excise a neighborhood of $v=t$ and
use a side with odd degree. On a time interval entirely
without seam roots this reflection is fixed by overlap.
Here and below the reflected conic for $Q$ is obtained
by reflecting $T$ to $\bar Q$ and then in the vertical
axis. The first reflecting line passes through the two
axial positions and has equation
$$
              X_1+\alpha X_2=\alpha e,\qquad
     \alpha=\frac{u-w}{h-z}>0,\qquad e\in[z,h].
$$
The strict inequality follows from $H>0$ and the signs.
The second reflection just changes the sign of the first
coordinate. In particular, on this image of $T(v)$,
$$
 \begin{split}
             H &= 4\alpha v(2L(v)-e)+O(\alpha^2),\\
           x_v &= 1+O(\alpha),\qquad y_v=L'(v)+O(\alpha).
 \end{split}                                                   \tag{56}
$$
The expansion for $H$ holds with its derivative. Indeed
the reflection subtracts
$2(v+\alpha L(v)-\alpha e)(1,\alpha)/(1+\alpha^2)$
before reversing the first coordinate. The coefficient
of $\alpha$ in $H$ and its derivative are strictly
positive since $e\le c+o(1)<2s$. Thus on each such
interval $H,x,y$ vary strictly in the same direction,
and $H$ stays positively separated from zero even up
to the ends, for that one fixed reflection. At a seam
root instead,
$$
       t-x=u+w,\qquad s-y=\frac{(u-w)(t+x)}{h-z}>0 .
                                                               \tag{57}
$$
Here and in (56) we retain witnesses in the limiting
windows; the line can be read at any fixed interior
time of a spanning pin family. Its small positive tilt
and bounded $e$ suffice for the whole local formula.

Every early component of $H>0$ returning to zero must
have $y<s$ throughout. Indeed a point with $y\ge s$ lies
on a subinterval without seam roots by (57), maximal
inside that component. Neither end of the subinterval
can have $H=0$ by (56). Both therefore have seam roots by
closedness of the seam condition. Their heights are
strictly below $s$, impossible by monotonicity on the
subinterval. But then $2y\in J$ and §15 makes $H$
monotone throughout that component, excluding the return.
Since there is no initial interval on $T$, we now obtain
$H>0$ on a punctured initial interval. In the argument
for $y<s$ at most one interval without seam roots can run
up to the far edge of that window. It cannot run down to
the initial time by (56). Shortening once more gives
$y<s$ everywhere off the start.

Thus $H$ is nondecreasing by §15. The reversal theorem
for $J_c$ applies since $2y-c$ is strictly interior to
$I$ and tends to $b$ from below. Use the same verification
as in §33: the two distinct anchors $0,c$ give local
bounded variation by M on the pure vertical portions,
and the horizontal continuation condition is unchanged.
Every sufficiently early ordinary height here is on
punctured pure intervals. This proves monotonicity of
$J_c$.

### The nondecreasing alternative

Suppose $W=J_c(Q)-J_c(m)\ge0$ initially and is
nondecreasing. Then $x$ is strictly increasing:
$$
     2\bar x\,\Delta x=\frac{c-\bar y}{c}\Delta H
                          +\frac{\bar y}{c}\Delta W
$$
with bars denoting averages, and no pauses excludes
simultaneous constancy on an interval. The graph in
$x$ is Lipschitz by this identity and
$2c\Delta y=\Delta W-\Delta H$.

At a seam root the equations give
$$
     W=-\frac{2(t+x)}{h-z}
                       \big((c-z)u+(h-c)w\big).              \tag{58}
$$
Consequently $h\ge c$ and $u=o(|w|)$ there for early
pins, with $w<0$. Indeed $u-w>0$ and $c-z$ stays
strictly positive, so $w=0$ is impossible. As the pins
tend to $m$, $w\to0$. A possible return of the $F$
departure to a **different** vertical position $h>c$
at this limit causes no problem: the windows can be
chosen arbitrarily small in advance. More precisely the
estimate is $u\le |w|\sup|h-c|/\inf(c-z)$ in each chosen
window. Hence by (57) the limiting slopes on the
corresponding seam set differ arbitrarily little from
$$
                        \frac{y-s}{x-t}=-\frac{t}{c-s}.
                                                               \tag{59}
$$
The intervening intervals without seam roots have both
endpoints on this set, apart from a possible last one,
as above. Both $x$ and $y$ increase on those intervals
by (56) and the order of $x$. Thus $s-y$ and $x-t$
there have opposite monotonicities and their ratio
stays between the two endpoint ratios. Letting the
windows shrink proves the one-sided tangent (59).

We explain how §§23–30 now apply despite the absence
of a two-sided vertical interval at $b$. Put $g=c$.
The conic availability, exterior condition and transverse
tangent needed in §23 have just been proved. Its tests
excluding tangential access and restricting the exterior
directions do not use (24) again. In particular the
possible exterior directions are the single direction
of (59) or the exceptional pair of §29. The transition
arguments of §§24 and 29 apply since the larger-width
conic is in the $B$ window. If $W$ is initially constant,
the single direction is excluded by §25. In the
exceptional case the negative sign of $\beta$ in §29
is impossible by the same horizontal test there
($2s$ has the required vertical interval just below it).
The positive sign with $W$ constant is excluded by the
second and third order comparison in §30, which uses
only (37), (40) and $W=0$.

It remains that $W>0$ off the start. There are arbitrarily
early pins of the synchronized graph (31) in $K$. To verify
this without assuming a two-sided vertical interval, take
the times in §36 and the corresponding seam roots.
By (58) they include points $F=(w,h)$ in $K$ with
$w<0,h>c$ arbitrarily close to $(0,c)$, using windows
tending to zero. At **any** such point sufficiently
close, including also $h=c$, the local degree of §27,
case I, applies with $F$ in the pin role and a vertical
lower output. At all roots of that test the lower
height is strictly below $b$, since by (33) it is
$$
                   b-R-(h-c)+o(|w|),\qquad
                  R\sim \frac{t}{c-s}|w| .
$$
It is interior to a genuine punctured vertical interval.
The two conic sides are available as before and the
only remaining W slot is the reflected $\bar Q$.
Consequently the same proof gives membership in (31).
In particular $h=c$ is impossible. The required uniform
positivity of the depth and the graph coordinate in
(33) follow from (59) and the strict graph order in $x$.

In fact a whole initial arc of (31) belongs to $K$.
One can use a first-exit trace in the open region
$w<0,h>c$ from one of the given points. Until its
boundary it lies on (31), a graph over $-w$ by (59)
and the strict order in $x$. The only boundary point of
the region in the closure of this graph near the start
is $(0,c)$. If arbitrarily small such traces reach this
point, they supply the arc. Otherwise use traces from
a sequence approaching $(0,c)$ up to exit of a fixed
small disk. They remain on the graph and supply a
common positive range of the first coordinate up to
closure, since the graph tends to $(0,c)$ at zero.
Equivalently take paths in $K$ to the disk boundary and
use the first hit of the boundary of the open region.

The graph has the positivity of $d$ in case I of §27.
All lower vertical outputs at ordinary pins, including
the nearby conic roots used with the transitions of §28,
are strictly below $b$ by the same estimate. Thus they
are genuine and need no termination at the upper endpoint
$b$. The line argument and differential contradiction
of §28 for the single direction and the positive-$W$
argument of §30 for the exceptional pair apply verbatim
with this one-sided clearance. This excludes $W>0$.
Finally in the remaining nonincreasing case $W<0$
off the start after shortening, since initial constancy
was excluded. The identity $2c\Delta y=\Delta W-\Delta H$
with no pauses gives strict decrease of $y$. This proves
(55). In particular (56) shows that every sufficiently
early position is synchronized by (57), since $H$ cannot
decrease while $y$ decreases. $\square$

## 40. A width bound in the remaining case

In (55) one has, sufficiently early,
$$
                    t\le x\le t+\frac{s-b+o(1)}{t}(s-y).
                                                               \tag{60}
$$
Moreover every other outgoing exterior passage of $f$ from
$m$ lies between two explicit boundaries. For its position
$V=(v,z)$ with $H(V)=\ell>0$, let $\widehat x(\ell)$ be the
largest abscissa at this level on the initial part of $Q$.
Then
$$
                    |v-t|\le\widehat x(\ell)-t.               \tag{61}
$$
These bounds apply to a punctured initial interval. There
is at least one such other passage since we have two visits
and both punctured conic sectors are pure as shown below.

Put $a=s-b=c-s$, $N=\sqrt{s^2+t^2}$ and use the tangent
coordinates of §23 near $m$, with exterior positive second
coordinate. Equation (57) holds at all sufficiently early
positions, in any sufficiently short fixed axial windows
if the outgoing passage is then shortened. Thus
$$
             |x-t|\le\frac{a+o(1)}{t}(s-y).
$$
In particular $H$ is comparable with distance to $m$, since
$a<s$. The same uniform transversality holds for *all*
exterior points of $K$ near $m$, by the second test in
“The side and the tangencies” of §23. That test only needs
a passage from $m$ with tangential displacement bounded by
a constant times depth, which we have on $Q$. Consequently
the two punctured sectors tangent to the conic are pure
by §39.

Write $\alpha$ for tangent abscissa over tangent ordinate.
For $Q$ the upper bound just found gives
$$
             \alpha\le k+o(1),\qquad
           k=\frac{s}{t}-\frac{N^2}{tc}.
$$
Indeed the ratio is
$(s(x-t)-t(s-y))/(t(x-t)+s(s-y))$.
We claim $z<s$ for every sufficiently near exterior $V$.
Otherwise along a sequence its limiting ratio satisfies
$\alpha_V\ge s/t>1$ and
$$
              \alpha_V-k\ge \frac{N^2}{tc}>1.
$$
Use (27) with this pin and a crossing on $Q$ bracketing its
tangent height. We give details since $Q$ does not yet have
a given limiting ratio. Scale the height at $V$ to one.
For a sufficiently small fixed band $[1-\delta,1+\delta]$
use a crossing on $Q$ confined to that band. At a limiting
height one and any limiting abscissa $q\le k$ of $Q$ there,
the **positive** shift along the tangent for the same-height
test is
$$
             w=\sqrt{(\alpha_V-q)^2-1}>0.
$$
Both target abscissas are strictly positive: for $q<0$
use $w^2-q^2=\alpha_V^2-1-2\alpha_V q>0$.
All margins are uniform in the bounded ranges. For
$\delta$ small and the scales sufficiently small solve the
length equation for the near-positive shift and use the
horizontal difference to determine the second conic position.
The remaining height residual changes sign between the ends
of the band since the rescaled conic converges in $C^1$ to
the tangent. This gives odd degree with both targets on
the genuine larger-width interval; the length derivative
in the shift is separated from zero at the model solutions.
The positive area of all roots follows also from the
strictly positive gap between the two abscissas of $V,Q$.
Vary the pin on a short genuine passage. Only $Q$ can be
a gate and the two genuine conic slots exclude all motion
as in (27), impossible. This proves the claim about $z$.

Now take an exterior passage $E$ on a different time
side from $Q$, as in §38. Use an open interval on it
starting at $m$ and avoiding $m$ subsequently. At every
sufficiently small positive level $\ell$ except for
countably many, the horizontal test (44) gives
$$
           v\le x(\ell),\qquad
           v\ge 2t-x(\ell)\ \text{or}\ V=Q(\ell),            \tag{62}
$$
at every point of $E$ at this level. Here we omit plateau
levels so the indicated $Q(\ell)$ is unique. For the
first inequality use $\bar Q$ and the horizontal output
$v-x(\ell)$, for the second use $Q$ and $v+x(\ell)$.
Both have vertical output $z+y<2s$ tending to $2s$,
hence interior to a genuine interval. The positive area
check in (44) requires just distinct opposite positions
and a nonzero horizontal output. There is no restriction
on the order of $z,y$ in that calculation.

There cannot be an ordinary level with $x(\ell)<t$.
Otherwise on an open interval of levels *every* $Q$ point
has abscissa below $t$, by compactness and the unique
position at the original level. Thus at all but countably
many levels there, every $E$ point is that same $Q$ position.
This forces a common continuum exactly as in §34. In
detail, if two different limits occur at a given inner
level from these ordinary levels, trim between corresponding
pairs of levels on each passage, staying in their closed
bands. Each limiting connected image contains both distinct
positions and lies on the same small level graph, so both
contain the intervening arc. Otherwise the common positions
extend continuously across the interval, again impossible.

Taking limits gives the lower bound in (60) at the two
ends of each plateau. Within a plateau of $Q$ the abscissa
is monotone by injectivity on the level graph. This proves
(60). At an arbitrary level on $E$, take limits from
ordinary levels in (62). The right-hand bound in (61)
uses the largest possible limiting abscissa on $Q$, so
it holds at all such limits. On an open interval of times
of $E$ missed by these limits, continuity of $H$ makes
the level constant since the omitted set is countable.
Such intervals with both ends in the window again use a
level graph injectively, and (61) follows by the end
bounds. Shorten before a possible last such interval.
This proves (61). $\square$

## 41. Continuing the height order to the axis

Assume the ordinary other end $(0,U)$ of §29, so the two
paired passages continue from $m,m'$ up to this end with
positive width throughout, with $2Y\in I+J$. We complete
the exclusion of the inward tie. Write $Q=(X,Y)$ and use
the upper departure $F=(w,h)$ at $(0,c)$.

### The upper departure goes below its start

We claim that sufficiently near $(0,c)$ there are no
positions of $K$ with $w<0$ and $h\ge c$. Use any such
position as pin, the passage $\bar Q$ on a fixed short
initial interval with the orders (55), $T(q)$ on the
smaller-width side of $m$, and a lower vertical slot
$(0,z)$. At midpoint and perpendicularity
$$
       q=X+w,\qquad J_h(Q)=J_h(T(q)),\qquad z=Y+L(q)-h .
                                                               \tag{63}
$$
Initially $q=t+w<t$ and $J_h(Q)>J_h(T(q))$ since
$J_h(T(q))=-r^2+2h L(q)-h^2$ strictly increases near
$t$. At the other end of the short interval the sign
reverses for all sufficiently near pins: the difference
at the limiting pin $w=0,h=c$ is
$$
              H(Q)\left(1-\frac{2c}{Y+L(X)}\right)<0
$$
since $c>s$ and $H>0$. All roots have $q<t$, since
$$
       J_h(Q)-J_h(m)=J_c(Q)-J_c(m)+2(h-c)(Y-s)<0
$$
away from the initial time. Hence all satisfy $z<b$,
with $z$ close to $b$ and $q$ close to $t$. For each
fixed pin the margins at all roots are strict; compute
odd degree first on larger intervals, then excise.
Use a genuine lower vertical by punctured purity and
the genuine conic or its finite chain of §22.
The two diagonal lengths are bounded below.

Vary $F$ a short distance on a genuine first-exit passage,
keeping the strict margins. Only $\bar Q$ and possible
nonlinear conic joins can gate. There is no principal
motion since $T(q)$ has its opposite off $T$. Thus the
line through $F$ and $(0,z)$ is fixed by the argument of
§22 and is oblique. Consequently $z$ is fixed. A gate
at $\bar Q$ then allows finitely many choices by linear
intersection of the opposite line with $T$. A gate solely
at the nonlinear conic fixes $\bar Q$ on connected
parts there. As in §22 this precludes connected variation,
contradicting the odd degree.

It follows that on a short upper departure
$$
                      h\le c,\qquad
             w<0\ \Longrightarrow\ h<c .                     \tag{64}
$$
Indeed a positive time interval with $h>c$ would have
$w=0$ and repeat an arc of the incoming vertical.

### The lower edge of the range

The mirror condition gives $Y\ge c/2$. On the component
$Y<s$ starting just after $m$, $H$ is nondecreasing
throughout by §15, using $2Y\in[c,2s]$. Also $J_c$ is
nonincreasing throughout. Here are the details at the
possible boundary of the other traversal, $Y=c/2$.

On $c/2<Y<s$ use the same conic reversal theorem as in
§39, with $2Y-c$ interior to the lower traversal. Local
bounded variation off finitely many heights follows
from the two distinct anchors and M, as in §33. Near
$Y=c/2$ use M itself on the genuine punctured vertical
just above zero. Its proof works without change with
the lower endpoint included in the *a priori* bound
$2Y-c\ge0$. Indeed in M §3 the pin on the upper departure
has $w<0$, so by (64) $h<c$. Every output on the whole
pin triangle has
$$
                       Y_1+Y_2-h>0,
$$
with strict slack for each fixed pin. It is in the pure
punctured interval by the short height window and by
taking the pin sufficiently near the end of the upper
vertical. There is no horizontal departure exception by
(64). Thus the local reversal proof uses an open genuine
vertical just as in M.

For clarity about a reversal through a constant interval,
local monotonicity alone is not sufficient. Across the
entire region $c/2<Y<s$ the reversal theorem applies
on each compact time interval in that region. A turn
across a level plateau extending to $Y=c/2$ needs a
separate check, given below.

Apply the broken-vertical proof[†](#ref-broken-vertical)
on a compact time interval in $c/2\le Y<s$ containing a
purported turn of $J_c$. Include $c/2$ in the finite exceptional
height list for the endpoint selection there. Its other endpoint
regularity hypotheses hold as above. Use the square of that
proof, with lower vertical output $z=Y_1+Y_2-h$ and our upper
departure $F=(w,h)$ as pin. Extend this pin backwards a little
along the upper vertical as in that proof. Use the actual lower
vertical from zero to a height with strict slack at the upper
end. We give the boundary checks at zero.

* At an off-axis final pin one has $h<c$, so **all** outputs
  have strict positive slack. To compute its odd degree one
  can eliminate $z$ first using an enlarged interval, interpolate
  the pin height to $c$ for the two remaining equations as
  in that proof, and use the strict slack at the original pin.
* Give all additional faces $z=0$ the negative sign of the
  initial and square boundaries. Any such witness has $h\ge c$
  and $w=0$ by (64) and the choice of backwards extension.
  On a single limiting principal assignment it cannot move to
  an off-axis pin. For a witness on the backwards extension at
  $h>c$ this follows as for the initial pin face, by the vertical
  interval the pin must first traverse. For $h=c$, the lower
  slot cannot stay fixed at zero since off-axis pins have $z>0$.
  If it moves vertically, the complementary pair of supports
  through the two different axial positions can carry $F$
  off-axis only on a horizontal through $(0,c)$, impossible by
  (64). Indeed parallel lines containing a vertical only give
  vertical motion, and in a perpendicular pair the other line
  is horizontal. Thus these witnesses work in §3 of the
  broken-vertical proof as well.
* In §4 of that proof, if the aligned position has lower
  ordinate zero, the alternative requiring the lower slot
  fixed again cannot move to an off-axis pin. In the final
  initial-germ conclusion the alignment is at the original
  upper visit, so any remaining exceptional lower ordinate
  $2Y_*-c$ is strictly positive. The proof of the initial-germ
  conclusion uses just the same finite intersection with the
  axis on each component off it. The other end of the lower
  interval has strict slack throughout.

Thus a reversal would give either a horizontal upper germ
or the same exceptional conic with its opposite strictly
interior to the lower traversal. The first is excluded by
(64), the second by the conic reversal proof[†](#ref-conic-reversal)
as before. This verifies the monotonicity across the entire
height range, including the possible lower equality.

Consequently $Y$ strictly decreases throughout the component
by the two orders, which precludes returning to $s$. We obtain
a Lipschitz graph in $Y$ on compact portions with $X>0$
by the two secant inequalities and $0<Y<c$. It goes all
the way to the ordinary end, with
$$
                         c/2\le U<r .
$$
Indeed $H(0,U)>0$ by monotonicity. Together with its
reflection and the cap from $m'$ to $m$ these graphs
give a simple circuit as in §31.

## 42. The two ends of the circuit

We exclude the remaining inward tie without any upper bound
on the total width of the circuit.

### No approach from the inside to the ordinary end

First suppose there is no terminal plateau of $H$ on $Q$.
Then the proof of §31 gives countably many $H$ levels for
all interior points of $K$ sufficiently near $(0,U)$. In
fact at such a pin $V=(v,z)$,
$$
          z>U,\qquad |v|<X(z),\qquad
          0<H(V)<H(Q(z))\le H(0,U).
$$
Thus at each solution of $H(Q(Y))=H(V)$ we have $Y>z$,
$X(Y)>|v|$, and $Y\to U$, $X(Y)\to0$ uniformly as the
pins approach that end since there is no terminal plateau.
The outputs $0<v+X(Y)<2t$ and
$c\le2U<z+Y<2s$ are interior to genuine intervals for
all sufficiently close pins by punctured purity.
This proves countability by (44). As in the last argument
of §31, an interval of $f$ approaching this end with all
off-circuit points inside is then impossible. Indeed on
components of the times off the circuit $H$ must be
constant, and such a component with both ends in the window
must run between the two boundary graphs; a return or a
connection on one graph repeats an arc by monotonicity
of $H$. Neither end can be $(0,U)$ at an interior level.
On each compact time subinterval before the hit there
are only finitely many such components meeting the
subinterval, by uniform continuity and separation of the
two graphs there, allowing the two outer components. The
off-circuit times are dense by no common arcs. Hence $H$
would be constant up to the hit, impossible.

If there is a nontrivial terminal plateau, its two sides
are on the conic $Y=L_U(X)=\sqrt{U^2+X^2}$. In this case
use an arbitrary compact time interval of $f$ with values
$V=(v,z)$ inside the circuit sufficiently near the end.
Thus $z>L_U(v)$. The three other slots are
$(-q,L_U(q))$ on the left terminal arc, the upper departure
$F=(w,h)$ of (64), and the lower vertical. The equations are
$$
       q=v-w,\qquad J_h(V)=J_h(q,L_U(q)),\qquad
                     z_{\rm low}=z+L_U(q)-h.                  \tag{65}
$$
Take a short fixed upper departure ending at $w<0$, with
displacements small compared with the length of the terminal
arc. Initially the difference of the two quadratics is positive
since $q=v$, $z>L_U(v)$ and $h>z$. Compute first on the
algebraically enlarged conic, allowing negative $q$. At
the fixed other end the difference is strictly negative
for sufficiently close pins, since the limiting value
there is $-2h(L_U(-w)-U)$. At every root $|q|>|v|$
by $J_h(V)>J_h(v,L_U(v))$ and strict increase of the
conic value with absolute width. Since $q\ge v$, this
gives $q>|v|$, $w<0$. The lower output lies strictly
above $2U-c\ge0$ by (64) and $z>U$. Also $2U-c<b$ since
$U<s$. Thus use a genuine punctured lower vertical,
choosing the departure and pin neighborhood sufficiently
small. For our compact pin interval all these margins
are uniform. Excise to compact inner ranges. The degree
at every pin is odd, and the diagonal lengths are
positive throughout the root set.

Use W for $V,F$ and the left conic, and apply N §§1–2.
A spanning connected second limit has **constant $q$**.
Indeed if $q$ varies, choose a free patch on its interval
of the conic by C Theorem 4, and a smaller closed band
in this patch still spanned by the family. At late stages
take connected parts spanning this band and confined to
it, using N §1. The conic slot is then exactly on the
conic since the patch is free. Its opposite $V$ stays
away from the conic. There is no principal motion,
even with a gate on the conic by genericity. The line
of the lower and upper slots is fixed by the finite gates
as in §22, and oblique since $w<0$. The lower slot is
therefore fixed. A gate at $F$ fixes the midpoint and
leaves finitely many choices on the conic. A gate at
$V$ likewise leaves finitely many by intersection with
the line through it. With solely a nonlinear conic gate
the conic position is already fixed. These are finitely
many choices of $q$ at that stage, impossible. This
argument does not assume a genuine traversal along the
whole terminal conic.

With $q$ fixed in this second limit the pin interval lies
on a single line or on a graph
$$
               v^2-(z-h_*)^2=\text{constant},\qquad h_*>z.
                                                               \tag{66}
$$
To see this, on a single assignment all three remaining
slots must move by N §2. The lower slot moves vertically,
so either the assignment consists of verticals, or $F$
moves horizontally on the complementary zero pair. In
the latter case the height $h_*$ of that horizontal is
near $c$, and (65) gives (66). In a network the limiting
common direction of the lower-upper diagonal is strictly
oblique and arbitrarily close to vertical, since at each
mark $w<0$ with strict slack on this compact root set and
the height difference stays separated from zero. No
nonconstant limiting part attached to that direction
is possible: it would have to move the lower vertical
slot on an aligned assignment by the same three-slot
condition. A coordinate vertical line cannot be a line
of the zero pair at this oblique direction, nor a line
at $45$ degrees to it. Thus the whole limit has that
direction by N §3 and $V$ stays on one line through
the fixed conic slot. This proves the assertion.

Now consider a time interval approaching the first hit
of $(0,U)$ from the inside in the sense above. On each
open component of the off-circuit times in this window,
*every* compact inner interval therefore traverses
a line or graph (66) injectively. The latter is a graph
over $v$ in the neighborhood since $h_*$ stays near
$c>U$. In particular no return is possible, even on
the closure of the component: the local supports agree
on overlaps by no pauses and finite intersection, taking
the line in case (66) is reducible. The same conclusion
on a line follows from the injective coordinate there.
By exhausting a component with compact subintervals
and taking a limit of the constants $q$, we have the
same $q$ in (65) for all its positions up to the ends,
allowing $F$ to be chosen separately. This $q$ is
nonzero, since at any one interior pin strict slack
holds. At a boundary position one must have $|v|=q$
by (65), since there $z=L_U(v)$ and $h>0$.
Consequently a component cannot end at $(0,U)$ and
must run between the two different boundary graphs
if both ends are in the window. In particular the two
ends have identical $H$.

On compact time intervals before the first hit there
are again only finitely many components meeting them
by separation away from that hit. Since the off-circuit
times are dense, a sufficiently late such component has
two ends in the window. At its later end another component
starts immediately, by the same local finiteness and
density, and these two components must have the same
value of $q$ by their common end. Continuing, none can
end at the hit, and infinitely many such components with
the same $q>0$ are impossible by uniform continuity.
This proves the terminal obstruction also in the plateau
case.

### Any extra visit at the cap

Every exterior arm from $m$ on $f$ begins in the closed
circuit region, by (61). Indeed use a point $(v,z)$ on
that arm and choose the same level on $Q$ with largest
width, say $(X(Y_*),Y_*)$. Then $v\le X(Y_*)$, hence
$z\le Y_*$ by equality of $H$ and positivity near $m$.
The order of $H$ in (55) and §41 gives
$H(Q(z))\ge H(v,z)$, thus $v\le X(z)$. On the other
side $H(v,z)>0$ puts it strictly outside the original
conic, as required for being inside this circuit near
$m$.

Take the complementary time arc from the incoming conic
visit at $m$ toward its corresponding visit at $(0,U)$,
and stop at its designated axial position strictly
outside the circuit. Such a position on each of the two
complementary arcs is supplied by the same cyclic order
as in §31: the ordinary end has one lower position
strictly below $U$ and one upper position above $s$.
If there is an earlier hit of $(0,U)$, stop instead at
the first such hit. Use the **last** time at $m$ before
the resulting stop. The side following it cannot use the
smaller-width conic since that arc is already on the
designated circuit. It cannot use the larger-width
conic either: its time is separated from the $B$ visit,
which has an initial interval of this side in its
fixed-stage window. The same W §4 argument as in §24
excludes the shared arc. Thus the side is an exterior
arm by the sector separation in §40, and starts inside
the closed circuit region by the preceding paragraph.

There are interior positions arbitrarily near this
last time, since no subinterval can repeat a boundary
arc. Winding modulo two as in the last part of §31
therefore forces all subsequent off-circuit positions
up to the stop to be inside. To recall the reason, on
a compact inner time interval avoiding $m,(0,U)$ close
the two approximating designated arcs by short segments
at the two ends. The complementary passage misses these
arcs by simplicity and the segments by compact clearance.
Its off-circuit positions thus have one limiting winding
value. Hence the stop cannot be the exterior axial
position, and instead it is a first hit from inside at
the ordinary end. Both versions of the terminal
obstruction have just excluded this. This completes
the inward tie, allowing arbitrary further visits at
$m$ and without a width bound. $\square$

## 43. Product comparisons at the outward tie

Suppose instead that
$$
          I=[a,0],\quad J=[c,d],\qquad
          a<0<r<s<c\le2s<d,\qquad a+d=2s .
$$
The terminal departure assumption is again immediate change
of support at $m'$ and the corresponding passage at $m$.
Use $D=(u,z)$ at $(0,a)$ and $F=(w,h)$ at $(0,d)$ with
$z<0<h$. We prove that necessarily
$$
                     u\le0,\qquad w\le0                       \tag{67}
$$
initially on these two departures. We use their maximal
axial traversals so there are strict displacements arbitrarily
early on each. The signs of the initial vertical margins in
the rectangle tests have both reversed: start at heights
$a+\delta,d-\delta$. The formulas (46) are unchanged.

We give the changes to §§34–37. The choice of pins in
§36 works verbatim; in particular the prohibition on local
reflections there applies to all sufficiently small windows
at either sign. Also (49) holds if the left conic continuation
is not pure in a punctured window. In its proof, $2Y$ just
above $2s$ now always lies in $J$. For $Y$ just below $s$
use §15 if $c<2s$, and otherwise use M at $c$ with the
punctured lower vertical just below zero. This is precisely
the monotonicity needed to rule out a positive excursion
returning to $m'$ itself.

### Common negative products

First suppose that $zu,hw$ can both be strictly negative
arbitrarily early. Write $A=-zu,\ B_0=-hw$. The ordinary
equal-product inequality (48) holds at $A=B_0=k>0$, since
its proof with $T$ at widths below $t$ does not depend on
the signs of the axial heights. At fixed common product the
residual
$$
                  z+h-s-L(t+k/z+k/h)                         \tag{68}
$$
is strictly increasing in each height in the small windows.
Again the two positive magnitudes increase monotonically
at the start, possibly with plateaus, and (68) is zero
at ordinary levels and corresponding plateau ends.

To check this, in the right test
$B=A-B_0-(h-z)H/(2(x+q))$, a larger positive terminal
on $D$ has $B>0$ throughout its face if it exceeds all
absolute magnitudes in the other prefix. A larger such
terminal on $F$ has $B<0$. On the initial $F$ face at a
zero of $B$ the residual $G$ is negative, and at the initial
$D$ face it is positive. The two initial edges together
give odd crossing parity on the $F$ edge, even on the
$D$ edge. Thus the smaller positive terminal cannot have
strictly positive limiting residual against every matching
position on the other prefix, by the pins of §36. This
requires no signs on the early prefixes themselves. It is
exactly the terminal exclusion in §34. The argument there
with successively shortened prefixes gives uniqueness at
ordinary levels, then equality, monotonicity and the plateau
assertion, allowing for the change of notation to $A,B_0$.

At a plateau of $F$ the height is nondecreasing. In fact
take any of its positions as the smaller terminal, at
$B_0=k$. There must be some crossing of $B=0$ on this
face with $G\le0$ at each sufficiently early pin of §36.
Here $A>k$ and $A\to k$, so $D\to D_R(k)$. This gives
$h\le h_R(k)$ by (68), hence the order by injectivity.

Let $Q_n$ be those pins. If the continuation on the left
near $m'$ is not pure we have (49) as above. Otherwise
the larger-width right side is available by §22. Use the
reflected test with fixed ordinary positive terminals of
different magnitudes. The scalar $B$ becomes
$B_0-A-(h-z)H/(2(x+v))$. At the smaller terminal at
$B=0$ the limiting $G$ is
$$
                    L(t-u-w)-L(t+u+w)<0,
$$
since $u+w=-k(1/z+1/h)>0$ at a matched positive magnitude.
The odd initial crossing parity is now on the initial
$D$ edge where $G>0$. Thus, by the same argument as for
(52), there is a seam root with
$$
         B_0>A\ge0,\quad t-x_n=u+w,\quad
           z+h=s+y_n=s+s-\frac{(u-w)(t+x_n)}{h-z}.
                                                               \tag{69}
$$
Here $u\ge0,w\le0$, with $w<0$, so $y_n<s$. At these
roots $z\to a$ and $h\to d$: the strictly monotone
product germs off zero, allowing nonzero plateaus, approach
their starts when the products tend to zero, and even if
$A=0$ on the incoming vertical the height follows from
the sum. In particular $H_n$ is comparable with $u-w$.
We need the estimate
$$
       s-y_n+\tau(t-x_n)+
           \frac{\tau(d-a)}{4td}H_n \ \ge\ c_0 H_n ,
                     \qquad \tau=t/s .                       \tag{70}
$$
Indeed $\frac{d-a}{4t}H_n=B_0-A+o(H_n)$, so the left
side is
$$
       s-y_n+\tau\bigg(1-\frac{|a|}{d}\bigg)u+o(H_n),
$$
which gives (70) by (69). If (49) holds instead, the
same bound holds with a positive constant times $t-x_n$
in place of $H_n$.

We now use the right test iteratively as in §36. Take
the smaller terminal at $D_R(k)$ and a fixed larger
terminal on $F$. There is a crossing $G\le0$ with
$B_0=k'<k$ and
$$
          k-k'=\frac{h-z}{2(x_n+q)}H_n .
$$
The estimates are uniform on compact inner intervals
of small products as in (53). At the height $h_R(k)$
and this new product $k'$ the residual is
$$
               s-y_n+L'(\xi)
                    \left(t-x_n+\frac{k-k'}{h_R(k)}\right).
$$
By (70) this is bounded below by a positive constant
times $H_n$, or times $t-x_n$ in (49). To justify the
uniform constants, first restrict to sufficiently small
product windows so that the coefficients are as close
as required to those in (70), then take $n$ sufficiently
large for the given compact inner interval. In (69)
$|t-x_n|=O(H_n)$, and in (49) $H_n=O((t-x_n)^2)$.

For the iteration with descending products we use the
**first** heights. Take instead $D_L(k)$ in the same
calculation, comparing with $h_L(k)$. Exactly the same
strict estimate holds by (68), and the ordered plateau on
$F$ gives
$$
                h_L(k')\le h_L(k)-c_1 H_n ,
$$
with the stronger drop $c_1(t-x_n)$ in (49). Since each
step in product has size comparable with $H_n$, iteration
on any compact inner interval excludes (49) and otherwise
gives $h_L$ nondecreasing, using left continuity as in
§36 with reversed orders.

Return to (69). Compare
$$
                z+h-s-L(t+A/z+B_0/h)
$$
with the matched-product equation at $A$. The expression
is initially $-H_n/(y_n+L(x_n))$. Replacing $B_0$ by $A$
increases it by
$$
                    L'(\xi)\frac{h-z}{2(x_n+t)h}H_n ,
$$
whose coefficient tends to $(d-a)/(4sd)<1/(2s)$ since
$d>|a|$. The expression is therefore still negative.
But for $A>0$, $h$ is no smaller than either matched
height at $A$ by monotonicity of first heights and
the plateau order. Use the end of the $D$ plateau with
smaller height, exactly as in §36. This gives a nonnegative
expression by (68). For $A=0$ we have $z\ge a,h\ge d$
by the initial vertical and the same monotonicity from
the initial value. This is again impossible.

### Common positive products

It follows that at least one departure has nonnegative
product on its initial interval. Suppose both have strictly
positive products arbitrarily early. We first have the
larger-width right conic by §22. Otherwise (49) holds.
Take terminals with $zu,hw>0$, one larger than the
entire absolute range of the other, the smaller at an
ordinary level. Use the reflected test. At the smaller
terminal the limiting $G$ on $B=0$ is strictly positive
by (48), since at matching products $u+w<0$. The odd
initial crossing parity is on the $F$ edge where $G<0$.
Moreover at every root $zu-hw=O(H)$. As one initial
product range is nonnegative and $1/z+1/h<0$, this
gives $u+w\le O(H)$. Thus $v=x+u+w<t$ by (49), and
the odd degree contradicts the choice of pins in §36.
This proves availability as asserted.

At ordinary equal products $k=zu=hw>0$, (47) now holds
by testing both conic sides as in §34. Thus again the
positions are unique at these levels, the two products
are nondecreasing and strictly positive initially, and
the corresponding first and last positions match. Here
the residual is
$$
                   z+h-s-L(t-k/z-k/h).
$$
Use the two rectangles of §37. We spell out the signs
and any changes in its proof. Hold the **smaller $D$
terminal** at $D_k$ and use a fixed larger terminal on
$F$. At a pin $Q_*$ with $H>0$ in (46) the two $F$
edges have signs $-,+$ for $B$. On the initial $D$
edge $G>0$ at $B=0$. If there is no terminal root and
the degree is even, the terminal $D$ edge therefore
has odd crossing parity at $G>0$. In the second rectangle
hold $D_k$ fixed, using $F$ on its full interval and $X$
from $T(t+\varepsilon_j)$ to near $Q_*$ in the earlier
$B$ window. At the conic start $G<0$ on $B=0$ by the
matched product relation. The stage choices and degree
argument of §37 give the same conclusion: a spanning
family from a genuine pin motion at $D_k$ would yield
a listed product or a listed line through $D_k$ with
direction arbitrarily close to $D_kF_k$. Therefore,
excepting countably many products, either that line is
listed or we have odd degree at every missing terminal
pin. Transport of that degree through the pins in §36
now forces a terminal root on an entire interval as
before. These roots are unique since
$$
                      |T(-q)-D_k|^2=|Q_*-D_k|^2
$$
has left derivative close to $2t(2-a/s)>0$ in $q$.
The J §§2–3 argument is unchanged with the two axial
slots exchanged. This proves that the line through the
matched positions is listed except for countably many $k$.

On a $D$ plateau the right test of §36, now with the
opposite vertical margins, gives $G\ge0$ at some
crossing on the smaller terminal, where $hw>k$ tends
to $k$. Thus $z\ge z_R(k)$ and the plateau runs downward.
On an $F$ plateau we have $zu<k$ at the corresponding
crossing, so $h\ge h_L(k)$ and the plateau runs upward.
Consequently
$$
                    -\frac{k}{z_R(k)h_R(k)}>0
$$
has no upward jumps since $z_R$ is negative. This is
the line slope as in §37, so the same countability
contradiction excludes the common positive sign.

### The remaining signs

There is now one initial weak product sign on each
departure, opposite at the two ends, since strict
displacements occur arbitrarily early. This means the
two abscissa signs agree. If both are nonnegative use
the right test (46) at the pins of §36. Both terminal
edges have $B>0$ and the initial corner has $B<0$.
At the initial $D$ edge one has $G>0$ on $B=0$,
and at the initial $F$ edge $G<0$. This has odd
degree, impossible. This proves (67). $\square$

## 44. An acute sector in the outward case

Keep (67). Then there is a fixed cone of angle less than
$90^\circ$ containing all early positions of $Q$ relative
to $m$, excepting returns to $m$:
$$
           x>t,\qquad
           |y-s|\le \left(\frac{t}{s-a}+o(1)\right)(x-t).
                                                               \tag{71}
$$
We specify the returns below. The cone is strictly separated
from both conic directions since $s-a>s>t$.

Indeed now the reflected test at $H>0$ is favorable: both
terminal faces have $B>0$, the initial corner has $B<0$,
the two initial faces have opposite strict signs of the
height residual at $B=0$. If the left conic continuation
were not pure, (49) would give $v=x+u+w<t$ at every
root, contradicting the chosen pins of §36. Thus both
punctured conic sides on the right are again available,
and the proof of §39 excluding $H<0$ in $K$ near $m$
uses exactly the reversed signs in the right test.

At every sufficiently early time with $H>0$, either (57)
holds or the position moves locally on a fixed reflection
as in §39. The first alternative gives (71) directly:
$x-t=-u-w>0$ and $|u-w|\le x-t$. In the second alternative
write $p=-u,\ l=-w$. The reflecting line has equation
$$
       X_1+\alpha X_2=\beta,\qquad
     \alpha=\frac{l-p}{h-z},\quad
     \beta=\frac{-ph+lz}{h-z}.
$$
Thus $\beta<0$, $p+l>0$, and the formula for the image
of $T(v)$ used in (56) gives
$$
       H=\frac{4v}{h-z}\{p(h-2L(v))+l(2L(v)-z)\}
                          +O((p+l)^2).
$$
Its two coefficients are strictly positive since $d>2s$
and $a<0$. This includes the case of a translated vertical
reflector. Hence on each fixed reflection in the indicated
small windows $H$ stays away from zero up to the ends.
The derivative $dy/dx$ there is $t/s+o(1)$, strictly
larger than $t/(s-a)$. On an interval without a seam
root, both endpoints thus satisfy (71) and the whole
interval satisfies its same cone bound. In detail, for
each fixed allowance in that bound choose the windows
first to ensure the seam estimate and the strict derivative
margin. The gap to each sloping boundary is monotone in
$x$ on the reflection. As in §39 shorten before a possible
last such interval. This proves (71) wherever $H>0$.
A return of a positive component is necessarily to $m$
by (71), since $H$ there is comparable with $x-t$.

If $c<2s$, $2y$ stays in the interior of the upper traversal,
so $H$ is nondecreasing throughout a short window by §15.
This rules out any return and gives $H>0$ off the start
by the immediate departure assumption. If $c=2s$, an
initial interval at $H=0$ is again impossible. Nor can
a different conic position occur before some one positive
excursion from $m$ has returned. Indeed the smaller-width
side would repeat an arc by §21, and the other side is pure
on the left. The following additional estimates do not
yet rule out such a return in this boundary case.

On any initial interval at $H>0$ with $y>s$, the two
quadratics $J_0,J_d$ are nondecreasing by the same
monotonicity checks as in §39 and the endpoint values.
Hence $x$ strictly increases, and the secants of $y$
in $x$ are between $-\bar x/(d-\bar y)$ and
$\bar x/\bar y$. On an initial interval at $H>0$ with
$y<s$, $J_a$ is nondecreasing. If $c=2s$, then $J_c$
also increases weakly because $x^2-t^2-(c-y)^2+(c-s)^2$
is strictly positive by (71). Then the secants are between
$-\bar x/(c-\bar y)$ and $\bar x/(\bar y-a)$. These
secant sectors have angle strictly less than $90^\circ$
after shortening. For $c<2s$ the two nondecreasing
controls below $s$ are $J_a$ and $J_0$, which by
themselves do not give the same secant estimate.

## 45. Several visits at a genuine conic

We settle the return issue in §44 for $c=2s$. At $m'$
we have a genuine conic **through** the contact; in this
section only we reflect that location back to $m$ and
reflect $K$ along with it. In the original axis directions
use local coordinates
$$
                     P=x-t,\qquad R=y-s,\qquad \tau=t/s .
$$
On the possible excursions (71) gives $P>0$, $|R|\le \kappa P$ with some fixed $\kappa<\tau<1$. Their closures
start and end at the origin. In fact if there is no
punctured initial interval with $H>0$, there must be
infinitely many such excursions arbitrarily near the
start. To see this, if $H>0$ initially on no interval and
there are only finitely many returning positive components,
the absence of an initial conic interval is contradicted.
All the ends of early returning components coincide with
the origin, by (71).

Every subinterval of an excursion between successive
hits of $R=0$, with either sign in between, is a graph
in $P$ with Lipschitz constant strictly below one,
including the endpoints. Indeed by taking the excursions
early, the active controls of §44 have interior vertical
outputs throughout the open subinterval. Use $J_d,J_0$
above and $J_a,J_c$ below. Both are monotone there
as in §44. Their differences between the two ends are
identical, and cannot vanish, since simultaneous
constancy would give a pause. Thus the same chord
bounds as in that section apply, reversing the traversal
when necessary.

### A line off the common intersection

Choose three such excursions with disjoint time interiors,
and use a short initial portion of each from zero. Their
images will be called the three arms. In local orthonormal
tangent and exterior coordinates $(\xi,\eta)$ the conic
has form $Y=(q,f_0(q))$ with
$f_0(0)=f_0'(0)=0$, $f_0\le0$. The ratios $\xi/\eta$
on the three arms stay in a compact subinterval of
$(0,\infty)$ since $|R|\le\kappa P$. Let $\gamma>0$
be the minimum of their three lower limiting ratios
at zero. The ratio $\xi/\eta$ is a strictly increasing
function of $R/P$, so write $\mu$ for the corresponding
minimum in $R/P$.

On any of the three arms at ratios sufficiently near
$\gamma$, sufficiently early and **off the common
intersection of all three**, the arm lies locally on
one straight line. We verify this on a short open
time interval missing one prescribed other arm.
Use a pin $X=(x,h)$ there, and positions $A=(u,r)$,
$B=(v,w)$ on the missing arm. With $Y$ on the genuine
conic, midpoint and equal lengths are as in §35:
$$
       q=x+u-v,\qquad
       w-r-h+f_0(q)=0,\qquad
                |B-X|^2-|B-A|^2=0 .
$$
At $A=0$ and a zero of the height residual, $w=h+O(h^2)$.
Thus the last residual divided by $h^2$ is
$$
                (x/h)^2-2(x/h)(v/w)-1+o(1)<0
$$
since $v/w\ge\gamma-o(1)$. At the far end of the $A$
interval take a position tending to its own lower
limiting ratio $\gamma_i$. For $h$ much smaller than
this chosen height, at zeros of the height residual
the last residual divided by $r^2$ tends, along
subsequences, to
$$
                  1+2\gamma_i b-\gamma_i^2>0,
                              \qquad b\ge\gamma_i ,
$$
where $b$ is a limit of $v/w$. Indeed $w/r\to1$;
the term $f_0$ is quadratic and all ratios are bounded.
First fix a sufficiently early far end for $A$ with
this margin. The whole $B$ window can be taken inside
the prescribed missing arm, ending at a positive height
much greater than all preceding $A$ heights. To arrange
this take its end first, then the $A$ end as small
as needed. Thus the height equation has strict opposite
signs on the $B$ faces, and there is odd degree.

The slot $B$ stays away from zero at the roots for
the fixed pin, and $A$ misses $X$ by choice; both
lengths are positive. There is no need to avoid $Y=0$
since the conic is genuine through zero. The line of
$XA$ is fixed on a spanning family for the pin interval,
as in §35, by the genuine conic with opposite off it.
This proves the local assertion by using W for all three
arm slots, then using overlap. In particular at each
position on a straight interval so obtained, there is
a limiting root with $A$ on its indicated line. All
bounds can be imposed for the three arms simultaneously.

### Removing the common contacts away from $R=0$

In this near-minimum sector there are no common contacts
with $R\ne0$ sufficiently close to zero. We need only
consider the chosen short arms, all of whose times
approaching zero do so at their own initial ends.
Near any proposed contact with $P>0,R\ne0$ there are
only finitely many local graph pieces to consider.
This follows from the graph description above and
uniform continuity, since only finitely many excursions
from $R=0$ can reach half the nonzero height. All
these local pieces are graphs in $P$ with a uniform
Lipschitz constant less than one.

Suppose there is a triple contact in the open region
of the preceding local assertion. Choose such a contact
of smallest total multiplicity, counting *all* graphs
passing through it, say $m_0\ge3$. In a small rectangle
about this point there are just the $m_0$ graph pieces,
each over the same abscissa interval; this uses the
finite local description, after shrinking the abscissa
range to keep those pieces in the rectangle. Every
triple contact there involves all $m_0$ graphs by
minimality. Their common abscissas form a closed set
without any interval since the walk does not repeat
an arc. Off it each graph is affine on every component
by the previous paragraph. No gap can have both ends
in the common set since all the graphs would follow
the same chord. Thus the central contact is isolated
from other triple contacts in this rectangle.

It follows that on either side of this contact there
are $m_0$ distinct straight rays, all in angle sectors
of width less than $90^\circ$ about the two horizontal
directions in the $(P,R)$ frame. This contradicts the
three-ray test of C §9a. In detail, take three directions
on the right and one on the left. The opposite of the
left direction must be the middle of the three right
directions. Otherwise two of the latter are strictly
on the same side of it, giving three rays in an open
semicircle with unequal successive gaps, one less
and one greater than $90^\circ$. Another left direction
is therefore impossible. This proves the assertion.

### The lowest ratio

If $\mu\ne0$, on any arm attaining this lower limiting
value all sufficiently early pieces with ratios near
$\mu$ are therefore locally straight. Restrict to
$R/P<\mu+\epsilon$ with $\epsilon$ small and the
time window so short that $R/P>\mu-\epsilon$ throughout.
Each component is on one line. Unless through zero,
its ratio is strictly monotone, so it cannot have both
ends at $\mu+\epsilon$ or extend to the start. On a
line through zero the ratio is constant, likewise
excluding those end values. There is at most one
component reaching the far end of the time window.
The lower limiting value forces an exact initial
straight ray of ratio $\mu$.

Such a ray excludes every other arm. Indeed the tangent
tests (27) and the following translated-ray test in §23
apply at the genuine through conic with the ray
$ (\gamma,1)$ in tangent coordinates. There is no
exception in (27), since neither conic output has to
avoid zero. The subsequent test excludes any distinct
limiting ratio within distance $\sqrt{1+\gamma^2}>1$.
For this last conclusion one may directly use the two
punctured straight positions on the ray, genuine by C
Theorem 5, and the single genuine conic. Thus all
three ratios tend to $\gamma$. On each arm the same
straightness argument now forces the very same ray,
contrary to no common arcs.

It remains to treat $\mu=0$. There can be no arbitrarily
early negative portions $R<0$. In fact all such portions
are within the near-minimum sector after shrinking, so
each is straight. Between two contacts with $R=0$ this
is impossible. If one begins at zero itself, it would
supply a straight ray with negative limiting ratio.
Shorten before a possible last portion. All three arms
now have $R\ge0$.

Consider an arm attaining the lower limiting ratio zero.
On any sufficiently small component with $R>0$ and both
ends at $R=0$, the graph near its **larger** $P$ end is
straight of strictly negative slope in $P$. We exclude
such components tending to zero. In fact in the
line test above, let the pin approach that endpoint on
the straight segment of negative slope. Take a limiting
root; $A$ still lies on the same line since the pin line
on that open segment was fixed. Use original coordinates
and write the positions
$$
       X=(p,0),\quad A=(a_1,R_A),\quad B=(b_1,R_B),
               \quad Y=(q_1,R_T(q_1)).
$$
Here $p>0$, $R_A,R_B\ge0$ and $R_A\le\kappa a_1$,
$R_B\le\kappa b_1$. The other arms can be shortened
in advance to ensure these conditions on all the
windows of the test. Write $-l<0$ for the slope of
the pin line, with $l<1$. Thus $a_1\le p$. Projection
onto that line gives
$$
             q_1-l R_T(q_1) = b_1-lR_B,
        \qquad q_1+b_1=p+a_1 .
$$
This projection equality follows before passage to
the endpoint from perpendicularity, even if $A=X$
in the limit. Since $R_T(q_1)/q_1$ is close to
$\tau>\kappa$ at nonzero arguments, the equalities
give $q_1\ge b_1$ and $q_1>0$. Consequently
$q_1\ge(p+a_1)/2\ge a_1$, and
$R_T(q_1)>R_A$. This contradicts the midpoint equation
$R_A=R_B+R_T(q_1)$.

If instead a component with $R>0$ begins at zero itself,
the same locally straight ratio argument as for
$\mu\ne0$, now on this component, forces an initial
ray at ratio zero, impossible. Thus an arm with lower
limiting ratio zero has an initial horizontal segment.
By the genuine ray argument above the other arms have
the same lower limiting ratio and therefore the same
horizontal segment. This final contradiction rules out
the proposed excursions.

We conclude that (71) holds with $H>0$ throughout a
punctured initial interval also when $c=2s$. $\square$

## 46. A single extra entrance to a terminal wedge

We use the notation and the gap assertion of
[the terminal wedge proof](passages.md) §43.
Here $U$ is the origin, and the two terminal passages are
$(\pm s(u),u)$ with $s(0)=0,\ s(u)>0$ for $0<u\le u_0$.
The wedge is the open region between them. Both opposite
targets $-B,-D$ are interior to vertical traversals. Only
the local hypotheses of §§37–43 are needed: $B>0>D$,
the two monotonicities of $L_B,L_D$ on these terminal
passages, and arbitrarily small genuine departures at
both anchors from an axial position to an off-axis one,
with one consistent choice of sign at $B$. Reflect so
that choice is positive. Use the right-angle theorem
of the quadrant proof[†](#ref-right-angle) as well.

**Claim.** Even one further time interval of $f$ from $U$
into the closed wedge, with interior positions arbitrarily
near the start and no further hit of $U$, is impossible.

Indeed by §43 no open wedge interval starts at $U$.
Every gap, meaning an open interval inside the wedge
with both ends on the two arms, joins **opposite** arms.
For different end heights this is in that section.
For equal end heights, its single line or conic support
there is traversed injectively, including the ends:
a line or one branch of a rectangular hyperbola is
homeomorphic to an interval, so a return repeats an arc.
Thus there are distinct ends at the given height.
By uniform continuity only finitely many gaps can
meet any compact inner time interval after the start,
since the arms are separated there and at most two gaps
extend beyond it. Interior positions are dense since an
interval on the boundary would repeat an arc. Hence
each inner end of a gap, sufficiently near the start,
is shared with another gap. We need a gap of different
end heights having both ends that near the start.
Otherwise every pair of sufficiently early contacts
would have the same height by local finiteness, contrary
to positive heights tending to zero.

Let $P=(r,u_P)$ be its end on the positive arm and
$N=(-w,u_N)$ the other end. By the gap assertion
and its perpendicularity calculation,
$$
        w>r,\qquad w^2-r^2=(u_N-u_P)^2.
$$
Orient the vertical coordinate locally so the displacement
to $N$ has second coordinate $\Delta>0$. The two straight
rays from $P$ on the positive arm and on the gap are
$$
                  (w-r,\Delta),\qquad (-w-r,\Delta).
$$
They are perpendicular. We check the other gap at $P$.

* If it goes in the same vertical direction, both straight
  gaps give the same two height intervals. Otherwise an
  endpoint of one would be interior to a straight traversal
  on a terminal arm of the other, violating S. Thus the
  chords coincide, also impossible.
* If it goes in the other vertical direction its ray is
  $(-w'-r,-\Delta')$ with $0<\Delta'<w'+r$. It is in an
  open adjacent quadrant of the two rays, forbidden by
  the right-angle theorem.
* If it has equal end heights and is straight, its horizontal
  ray going left lies in the same forbidden quadrant.
  If it is nonlinear, its support must be $L_z$ constant,
  $z$ near $B$. Indeed the case of a stationary fourth
  position and nonlinear support is excluded exactly as
  at the positive endpoint in §43. That argument only needs
  one positive endpoint: the $Y$ interval reaches that
  point, strict growth of squared radius on the arm makes
  the tangential derivative nonzero there, and equal
  distances would give coincidence. The remaining
  $L_z$ support is a graph over abscissa with absolute
  slope less than one in this neighborhood. Hence it
  leaves $P$ going left and cannot enter the closed
  quadrant opposite the two given rays: there a leftward
  displacement has downward slope magnitude at least
  $\Delta/(w-r)>1$. The right-angle theorem leaves
  only the two given rays and their bisector. A nonlinear
  arc cannot be contained there.

All possibilities contradict the existence of the adjacent
gap. This proves the claim. $\square$

## 47. A terminal conic at a negative anchor

The terminal plateau argument of §42 also has a version
with **no genuine crossing at the opposite vertical slot**.
Continue to use absolute heights. Suppose the two terminal
arcs are $(\pm q,L_U(q))$, $q\ge0$, $U>0$. Suppose there
is an axial departure at height $a<0$ admitting arbitrarily
small genuine passages from the axis to strictly negative
abscissas, and a vertical traversal of $f$ containing
$$
                 P=(0,p),\qquad p=2U-a
$$
in its relative interior. Reflect if necessary to choose
the sign of the genuine departures. Then there is no other
passage of $f$ from $(0,U)$ entering the closed wedge
$z\ge L_U(v)$, with off-boundary positions arbitrarily
early and no return to the starting position.

For an interior pin interval $V=(v,z)$ as in §42, use
a fixed small genuine departure $(w,h)$ at $a$, W on
the left conic position $Y=(-q,L_U(q))$, and W on the
vertical slot $T$ near $P$. The equations are (65) with
$T_y=z+L_U(q)-h$. Since $h<0$, both strict end signs
in the proof there reverse. At every root $|q|>|v|$ by
strict decrease of $J_h(q,L_U(q))$ in absolute width,
and $J_h(V)<J_h(v,L_U(v))$. Restrict to $q>|v|$.
This has odd degree: in the enlarged equations $q=v-w$
the other side $q<-|v|$ contributes zero, as may be
seen by contracting all the positive blips of $w$ to
zero. On the interface $q=-|v|$ the inequality just
given is strict. The starting abscissa is zero and
the last one is strictly negative, with the latter fixed
first. All the vertical outputs have interior slack.
At roots $w=v-q<0$ and the slope of $VY$ is
$$
                 -k=\frac{v-q}{z+L_U(q)-2h}<0 .
$$
It is uniformly small in magnitude and bounded away
from zero for the fixed compact pin test.

Take spanning families as in §42, sending the vertical
slot mesh fine first as in
[the terminal wedge proof](passages.md)
§§40–42. We claim $q$ constant in the resulting limit.
On one principal assignment $Y$ cannot move, since this
would put $V$ on the same nonlinear conic, impossible.
Nor is any nontrivial limiting assignment attached to
the network direction possible: with $Y$ fixed the
vertical $T$ must move by N §2, impossible at that
slightly oblique direction as in §42. Thus on a network
we have the exact direction, stabilized by N §4.

We give the details for the remaining line coordinate,
using the two meshes as in the cited §42. Put
$\nu=z+kv=L_U(q)-kq$. If $\nu$ varies, every intermediate
value has an interpolated tuple approached on axes
of the $T,(w,h)$ pair. For G alternative 3 the finitely
many lines in the $VY$ pair with the two meshes in that
pair held fixed miss a dense set of the levels, then
take closure and send those meshes fine. For G alternative
2 a nontrivial length interval in the other pair is
required, as in that proof. Each of the approaching axes
has points in $K$ arbitrarily near the limiting vertical
position other than that position: a gate in $T$ since
the departure is genuine, or points of a length interval.
By punctured vertical purity this forces the limiting
position to be $P$, and the axes tend to
$\ell=P+\mathbb R(k,1)$. The interpolation keeps all
four individual slots in their prescribed sets.

At these members $V$ is the reflection of $Y$ in
$\ell$. In particular $|V-P|^2=|Y-P|^2$. On the terminal
arc this squared distance is
$$
               q^2+(p-L_U(q))^2 ,
$$
strictly decreasing in $q>0$ sufficiently small since
$p>2U$. Interior $V$ has still smaller squared distance
than the conic position of width $|v|$. Thus $q>|v|$
holds even after interpolation. Since $V$ is to the
right of $Y$ this gives $q>k(p-L_U(q))$ by projection
on $(1,-k)$. On the interval of such qualifying widths
$$
      \frac{d}{dq}(L_U(q)-kq)=q/L_U(q)-k>0,
$$
again since $p>2L_U(q)$. The inverse is Lipschitz on
the compact range under consideration. Therefore the
whole interval of levels supplies the reflected graph
(52) of the cited §42 in the rotated coordinates, with
a Lipschitz graph function and $Y$ traversed on $f$.

The direct comparison there now applies verbatim.
On an inner interval the genuine departure positions
on $\ell$ are in a pure straight patch by C Theorem 5,
so the approaching axes are exactly $\ell$ by stabilization
of direction. Thus $K$ has punctured points of $\ell$
arbitrarily near $P$. Its angle with the vertical is
small and nonzero, so §39 there supplies arbitrarily
local genuine strict crossings away from $P$, by
choosing the initial neighborhood sufficiently small.
Use the genuine straight patch, one of these crossings
and a short genuine passage at an ordinary time of
$Y$ in the direct comparison. The endpoint signs there
use differentiation of the Lipschitz graph, or the
strict sign of the punctured crossing coordinate in
the constant case. The resulting positive degree is
impossible.

Thus $\nu$ is fixed. The line intersects the nonlinear
conic in finitely many positions, proving the claim
about $q$. The rest of §42 now applies without change:
on a single assignment all three slots other than $Y$
move, including $T$ vertically, yielding a vertical
or (66) with $h_*<0$ instead of $h_*>z$. On a network
$V$ is on the fixed line. These supports are injectively
traversed, and the common positive $q$ up to the ends
of an interior component forces $|v|=q$ at either
boundary end. The same local finiteness argument excludes
the further visit. $\square$

## 48. Which side of the split can the other passage use?

Return to (67), (71) with $c<2s$. Write $Q=(X,Y)$
and use the reflected passage $(-X,Y)$. The initial
$H$ values are nondecreasing and positive off the start
by §44. For small $\ell>0$ let $X_+(\ell)$ be the largest
width on the initial graph at that level. The following
bound holds on a sufficiently short initial portion of
any other exterior arm $V=(v,z)$ from $m$ on $f$:
$$
                         v\le X_+(H(V)).                      \tag{72}
$$
Here “exterior” is relative to $T$, that is, $H(V)>0$.
As before take an interval up to a first small exit or
the next return, missing $m$ after the start. The tangent
separation and purity used in §40 hold by the same proof,
since (71) bounds tangential displacement by depth.
The issue now is that the output $z+Y$ in the horizontal
test (44) may equal the exceptional height $2s$.

First, no $H$ plateau crosses from below $s$ to above it
or in reverse. On each early component $Y<s$, $J_a$ is
nondecreasing by the conic reversal test as in §44.
Indeed the other axial output is interior, and from the
initial $s$ endpoint $J_a$ gains strictly, since $H$
is nondecreasing and $a<0$. Above $s$, $J_d$ is likewise
nondecreasing. Thus an $H$ plateau below $s$ can only
decrease height, and one above can only increase it.
Each plateau has monotone height by injectivity on
the level.

The set of times on $V$ when (72) fails is relatively open
by compactness. Take one open component. At any ordinary
level in its range, meaning outside a countable list,
the comparison with $(-X,Y)$ as in §40 gives
$$
                          z+Y=2s,\qquad z>s>Y.                \tag{73}
$$
Indeed omit plateau levels on $Q$, and use the output
$v-X\in(0,2t)$, with the genuine horizontal interval
of §29. The vertical through $2s$ is pure and genuine
at every nearby output except possibly $2s$ itself;
the other outputs give only the countably many levels
of (44). Since $v>X$ at the common level, $z>Y$.

We claim that on a component with varying $H$ either
$z$ is constant throughout or **one positive constant**
$\theta$ works at all its ordinary levels in
$$
                   v-X=\theta(z+Y).                           \tag{74}
$$
To prove this, take compact subintervals exhausting
the component with the pin on $V$. Use W for both $V$
and $(-X,Y)$ and the vertical through $2s$, and a
genuine horizontal as above. The equations are (44)
with $u=v-X$. They have odd degree at every pin by
bracketing $H$ on $Q$ and eliminating the two axial
coordinates. For each compact test all outputs stay
strictly inside the chosen ranges and $v-X>0$ with
uniform margin at roots. Send the meshes fine as usual.

By N §2 on a single assignment the horizontal slot
has its horizontal support, even if stationary in the
second limit. Indeed it is genuine and a nonconstant
one-gate principal part at the first limit moves it
on that support, as in the argument for the stationary
slot in [the terminal wedge proof](passages.md)
§40. Thus either all four supports are horizontal or
its opposite is on a vertical through its axial position.
The latter puts the origin at zero and fixes $H$ on
$V$, impossible on a compact test where the level varies.
In a network the common slope of the first pair is
strictly positive and small, by $v-X>0$ and $z+Y$
near $2s$. No nonconstant limiting part on an aligned
assignment is possible: at least one of the horizontal
and vertical slots would have to move, by N §2, yet
neither direction is available on such an assignment,
even modulo $45^\circ$. Thus the whole limiting family
has that common slope by N §3. At every ordinary level
the $Q$ position is unique, giving (74). Take a
subsequence of the exhaustion. If not horizontal,
the same $\theta$ is determined throughout by any
one inner ordinary level. This proves the claim.

In the network case (74) holds with **some** $Q$ position
at every pin, by compactness. Since $H$ agrees we also have
$z-Y=\theta(v+X)$, so
$$
         (1-\theta^2)v=(1+\theta^2)X+2\theta Y,\qquad
         (1-\theta^2)z=2\theta X+(1+\theta^2)Y .
$$
Thus $V$ is on an invertible linear transform of the
initial graph on $Q$, which is injective since a return
can only occur on an $H$ plateau. Therefore the portion
on $V$ is injectively traversed on that transformed
graph and $H$ is monotone. In the horizontal case
monotonicity follows from injectivity on the line.

Consider the end of **smaller** $H$ of any varying
component, assuming it is not the far end of the whole
window. Along ordinary levels toward it we have $Y<s<z$
by (73) with a fixed positive margin, by either constancy
of $z$ or $z-Y=\theta(v+X)$. In particular this end
cannot be $m$. On the $Q$ level at this end all positions
have $Y\le s$ by the no-crossing property. On $V$ the
height remains strictly above $s$ up to that end. In
fact in the horizontal case it is constant. In the network
case on any concluding plateau, going toward this smaller
end, the preimages on $Q$ run backwards and hence
**increase** in height, as observed above. Their widths
also increase by the fixed level. The formula for $z$
thus preserves the strict lower bound. This contradicts
the smaller endpoint's abscissa being at most the
largest on its $Q$ level.

Finally on a constant-level component the width is
strictly monotone by injectivity on the level. It cannot
have both ends satisfying (72), nor reach $m$. Thus
at most one component can occur, extending to the far
end of the window, and none starts at $m$. Shorten
before that possible component. This proves (72).
$\square$

## 49. The outward tie with distinct transition heights

In (67) suppose $c<2s$. The outward tie with immediate
departure is excluded, with the following endpoint convention:
if the ordinary end is at $U=(a+c)/2$, we obtain instead
the singleton $\mathcal D$ conclusion of Steps, “A terminal
collision at both ends of the supporting tracks”.

We specify precisely the closed-range input used here.
For $l=(a+c)/2,\ q=c/2$, we need **only**
$$
   J_a\ \text{monotone on open intervals with}\quad Y<s,
             \quad\text{including interior contacts }Y=l.      \tag{75}
$$
We need (75) only in the case of actual $Y<q$.
The open-range assertion off $l$ and the analogous
one for $J_c$ at $l<Y<q$ are the ordinary conic reversal
theorem, with hypotheses as in §33. The version including
$l$ uses the two-varying-slot proposition of Steps,
“Consequence for the two piecewise quadratics”, for the
lower outer control alone. There is no appeal to the
zero-degree argument about the other control. An initial
constant axial slot on the **whole** alignment can only
be at $0$ or $2s$ by the cap mark. In the former case
$Y\ge q$ automatically. In the latter the lower extreme
$l$ is missed since $c<2s$. In particular any use at
an actual contact with $l$ has both axial slots varying.

There is a useful localization in applying the lower
outer-control argument of Steps. Every compact turn
testing (75) can be taken strictly away from the ends
of the paired passage, with its plateau ends away from
the cap. Indeed a failure of monotonicity requires a
strict inequality compared to **two** exterior times,
and the compact test is taken inside the component
$Y<s$. On a component reaching below $q$, $J_a$
gains strictly from its last $s$ before the first $q$,
by the gain of $H$ below, so a purported peak plateau
at $l$ cannot extend all the way to $m$. The obstructions
to axial overrun and surviving cuts use just positive
width on these tests. The two horizontal-ray continuation
checks at the ends are the ones in §33. This states
the required input independently of high-row contacts.

### Two overlapping height ranges

On any interval with $Y\ge q$ we have $2Y\in[c,d]$,
so $H$ is monotone by §15, including the closed ends.
On the initial one $H$ is nondecreasing with strict
gain near $m$ by §44. If the passage never reaches $q$
before its end, this holds throughout, and
$$
                      0<q\le U<r,\qquad Y>U
$$
off the end, since $H\le H(0,U)$.

Otherwise start at the last $s$ before the first $q$.
From there to that $q$, $J_a$ gains strictly because
$H$ is nondecreasing and $a<0$. Thus $J_a$ is nondecreasing
up to the next $s$ or the end by (75). If there is a
next $s$, then from the last $q$ before it $H$ gains
strictly, so is nondecreasing from that $q$ up to
the next $q$ or the end. Repeat. There are only finitely
many transitions between the two separated heights
by uniform continuity. In particular the $H$ values at
**all** hits of $q$ are nondecreasing, even on the stages
ordered by $J_a$, since the two differ by a constant
there. A terminal stage of $H$ increase from $q$ with
$U\ge q$ is impossible: $X>0$ at the starting $q$.
On a terminal stage of $J_a$ increase containing $q$
we necessarily have $U<q$, again by the endpoint
comparison with positive width. Here $U\ge0$ because
it lies between two axial positions and cannot lie
inside either straight traversal by S. We have $Y>U$
throughout: any $Y\le q$ has $J_a\le J_a(0,U)$ by
the ordering just proved, yet $X>0$ and $a<Y\le U$
would give strict reverse inequality.

On the last descent from $q$ to $U<q$ the control
$J_c$ is nonincreasing by the open-range theorem,
since $Y>U\ge l$ and its endpoint comparison is
strict. Here and below “last descent” means just
the interval from the last $q$, before imposing
this order. Together with the order of $J_a$ this
makes $Y$ strictly decreasing by subtraction and
absence of pauses. Consequently the two terminal
arcs are graphs over $Y$, with squared width Lipschitz
by the same two inequalities.

### The region of odd winding

Throughout the passage $H\ge0$. Indeed every part at
$Y\ge q$ in the alternating argument has $H>0$ off the
start if it is ordered by $H$. On an intervening part
ordered by $J_a$, at heights $Y\ge q$ we also have
$H>0$: after the first $q$ use $J_a$ nondecreasing
and $a<0$, and before it the initial $H$ order applies.
For $Y<q$ any change to $H<0$ would cross the interior
of the left conic, since at a zero with $Y<q<s$
the width is less than $t$. This is impossible by
§21. Each such interior conic position has a genuine
through interval by the fixed-stage argument of §20:
take the $C$ projection through it, trimming between
the finitely many gate positions, or use purity if
the position itself is a gate. This also applies at
the vertex of the conic. In particular $U\le r$.

Use the closed path from $m$ along $Q$ to $(0,U)$,
back on the reflected passage to $m'$ and on $T$ to
$m$. It need not be simple. If $U=r$, necessarily
$U<q$. The conic itself leaves $(0,U)$ **inside**
the closed terminal wedge since $H\ge0$ on the two
terminal graphs. It gives an extra entrance with
interior positions arbitrarily close by no common
arcs. In this case $l\le U$; the terminal tests below
apply directly to this entrance.

Otherwise $U<r$. No other part of the closed path
meets $m$, by positivity of $H$ at every later visit
to $s$. No other part meets $(0,U)$ since the terminal
graphs are on opposite sides of the axis and the cap
is above it. The lower axial position of the ordinary
mark lies strictly below $U$ and the upper one above
$r$. Both have even winding modulo two: the open
downward ray from the lower position misses the path
by $Y>U$, and the open upward ray from the upper
position misses it by $H\ge0$.

Near $m$ every exterior arm as in §48 has odd winding
at its off-path positions. In fact an off-path position
in (72) has abscissa strictly **below** the minimum
over its level, because every intermediate abscissa
is attained on the plateau or singleton. Go left
on the level toward an abscissa slightly smaller
than $t$ and then vary $H$ to a small negative value
at that fixed abscissa. One crosses $T$ once and
misses the rest of the path by the local isolation
just proved and (71). The negative side connects
to infinity since $H\ge0$ everywhere on the path.
This proves the parity.

Now take the complementary time arc used in the last
paragraphs of §42, starting at the incoming conic
visit to $m$ and stopped at the designated axial
position or the first earlier hit of $(0,U)$. At its
last visit to $m$ before the stop the same exclusion
by W §4 of the larger-width side applies. Thus it
starts from there on an exterior arm. Off-path points
are dense sufficiently near that visit, as the local
path consists just of the two injective arcs.
The winding comparison of §31, which needs simplicity
only of the approximants, forces every off-path point
up to the stop to have odd winding. Hence the stop is
a hit of $(0,U)$ and the approach is from the closed
region of odd winding.

### The terminal tests

Suppose first $U<q$. If $U<r$, the odd-winding approach
stays in the closed wedge of the two terminal graphs.
Indeed the outside on either side of a sufficiently
short portion connects locally to the axis below $U$
without meeting the closed path, by the graph property
and local isolation. In case $U=r$ we already have
the required entrance. In coordinates translated by
$U$ the anchors are $B=c-U>0$ and $D=a-U<0$.
Both $L_B,L_D$ are nondecreasing in upward height
by the two terminal orders. There are arbitrarily
small genuine departures from the axis at each
anchor by maximality and W §7: use the one-sided
version, avoiding the finite limiting mark times
of a sufficiently fine fixed stage on the open
interval on the departing side, and reaching back
to the anchor by taking the earlier endpoint to it.

If $U>l$ the opposite targets $2U-c,2U-a$ are
interior to the respective traversals. Section 46
is a contradiction. If $U=l$, both maximal axial
traversals go in the direction of increasing height
from the anchors. Thus the local hypotheses in Steps,
“A terminal collision at both ends of the supporting
tracks”, hold and give the stated singleton conclusion.

Suppose finally $U\ge q$. In the case of a terminal
plateau of $H$ the odd-winding approach is in the
wedge of the two conic arcs. We have
$c<2U-a<d$ since $a<0$ and $U<s$, so §47 is a
contradiction.

If there is no such plateau, the argument of §42
works in coordinates $(v,H)$ about $(0,U)$,
since $U>0$. The two local boundary arcs are
injective by monotonicity of $H$ and injectivity
on each level. Write $\ell_U=H(0,U)$.
An odd-winding position sufficiently near the end
has
$$
     0<H(v,z)<\ell_U,\qquad |v|<X
             \quad\text{for every }Q\text{ at level }H(v,z).
$$
Indeed levels above $\ell_U$ miss the terminal arcs
and connect to the axis below $U$. At levels just
below $\ell_U$ every point farther out than the
whole width interval on its side connects to such
an upper level by going outward at its fixed level
and then following a fixed abscissa outside all
these widths. Here the widths tend to zero uniformly
because the terminal level contains only the end.
The abscissa interval itself is covered. The same
argument on the terminal level excludes its points
other than the end.

In these inequalities $z>U$ follows from $H(v,z)<\ell_U$,
and at a matching level $Y>z$ follows from $X>|v|$.
Thus $z+Y>2U\ge c$ and $z+Y\to 2U<d$. The punctured
vertical is genuine, and $0<v+X<2t$ for all sufficiently
near pins. Now (44) and the countable-level argument
of §42 exclude the approach. That argument uses only
monotonicity on the boundary, injectivity on each
plateau, and separation between the two boundary
arcs away from their common end. This completes the
outward case with $c<2s$, subject to the endpoint
convention and (75). $\square$

## 50. Eliminating folds at the common height

Keep the outward tie and suppose now $c=2s$. We prove
that **$P=x-t$ is a strict increasing parameter initially**
on $Q$, and $R=y-s$ is Lipschitz in $P$ with constant
strictly below one. Use the through conic at $m'$ as in
§45, reflecting this location to $m$ with its copy of
the passage. The return exclusion there gives $P>0$
on a punctured initial interval.

If $R$ has just one sign there, the assertion follows
from the two orders in §44, in the case of a strict
sign. If $R=0$ initially it follows by no repetitions.
In the remaining case take an initial interval ending
at a fixed contact $R=0$, shortened so all the graph
bounds between successive such contacts have one
Lipschitz constant $\sigma<1$, as in §45. On each
such open part $P$ is strictly monotone, including
the ends. The same is true on any straight part at
$R=0$. Thus it suffices to show strict increase on the
closed contact set near the start. Indeed if that holds
the global Lipschitz estimate follows by using a
contact between two positions in different open parts.

Otherwise there are arbitrarily early pairs of contact
times with a strict decrease of $P$ between them. Weak
increase with a nontrivial equality on the contact
set would force a pause or a return on a graph.
From the first contact of such a pair to the fixed
terminal contact take the **minimum** $p$ of $P$,
attained at an inner contact $D=(p,0)$ in the local
$(P,R)$ coordinates. The minimum is at a contact by
the graph property. We can require $p$ arbitrarily
small compared with the terminal width in local
coordinates. On the entire interval of this minimization
$$
                        |R|\le\sigma(P-p).                    \tag{76}
$$
Indeed on each complementary graph compare to its
smaller-width endpoint. Thus both time sides of $D$
and a passage from $D$ to the fixed far end are in
this one acute cone.

Take a pin $X$ on the first side very near $D$,
and $A$ on the other side from $D$ to any different
position sufficiently close to $D$, keeping that
whole $A$ window small. For $B$ take the entire
passage from $D$ to the fixed end, regardless of
overlap with the other slots. Require
$$
       Y=X+A-B\in T,\qquad
       K=|B-X|^2-|B-A|^2=(A-X)\cdot(2B-X-A)=0 .
$$
Here and in this formula for $Y$ use local coordinates,
so the conic is $R=T_0(P)=L(t+P)-s$ and $T_0$ is strictly
increasing through zero. Use the genuine through
interval, having chosen the fixed far end sufficiently
near zero to give slack for the full abscissa range
of $Y$. The residual $Y_R-T_0(Y_P)$ is negative and
positive at the two ends for $B$ respectively, first
at $X=A=D$, then uniformly in sufficiently small windows.
At the far end this uses $Y_P<0$. At every residual
zero $B$ stays a fixed positive distance from $D$ by
the same strict inequality there. By (76), $2B-X-A$
is in a slightly enlarged acute cone of slope bound
$\sigma'<1$ if the windows are small enough. At $A=D$
therefore $K<0$ whenever $X\ne D$, and at the fixed
different end of $A$ we have $K>0$ for all $X$
sufficiently near $D$.

Take a small pin interval on the first side missing
the $A$ image. This is possible by no common arcs
and no pauses, since the two time intervals meet
only at their end. One can take a subinterval on one
of the graphs above or on $R=0$. The signs just
proved give odd degree, with separated diagonals
because $A\ne X$ and $B-Y=2B-X-A$ stays away from
zero. The opposite $B$ is off the conic by (71).
The fixed-line test of §45 puts this pin interval
on a line perpendicular to a vector of slope magnitude
at most $\sigma'<1$. This contradicts the graph bound.
Thus no such pairs occur, and the initial graph
assertion follows. $\square$

## 51. Which times are specified by a cap?

Use a nonzero cap of §20 followed by an aligned passage to
its first contact $U$ on the axis. Write
$$
    D=(2t,0),\qquad F=(0,d),\qquad d=2s.
$$
These are the long positions at the cap collision $m=T(t)$.
Use the strengthened gate choices and the two conic
intervals from Steps, “Both sides of the conic at
the split”. In particular the larger-width interval at $m$
is supplied in the window of the $B$ visit, and the actual
fixed-stage widths satisfy $k_j>t$ at all sufficiently late
stages on the selected subsequence. The latter also holds
when $Q$ follows $T$ initially. Indeed the additional
exclusion of a gate at $m'$ when $m$ is nonfree gives
strictness in §20.

Fix the incoming geometric conic $T$ and the position $m$.
The center, vertex on this branch, and half of the branch
containing $m$ fix the frame. No uniqueness claim about
the choice of $T$ is needed here.

1. The two times over $m$ and the time over $D$ are
   unique among these cap data. So are the two reflected
   intervals to $U$, their time orientations and both
   terminal visits. These determinations respect cyclic
   labels once the role of the slots has been fixed.
2. The time over $F$ is unique if $K$ contains a positive
   vertical interval upward from $F$. Otherwise the entire
   upper projection of the link is stationary at $F$ in the
   second limit. The lower position at $U$ is then
   $(0,2U_y-d)$ at a unique time, and the upper visit
   there retains precisely its own time over $F$.

For 1, the conic to $m$ and the horizontal segment to $D$
on $f$ give the two specified end times by absence of
repeated arcs. For the $B$ time use also W §4. If there
were two choices, use disjoint short time windows about
them with both complementary intervals of positive image
diameter. At one sufficiently late common stage the limiting
supports on these windows contain overlapping intervals of
$T$ just above $t$. In fact in each window use the two-sided
conclusion of Steps at a still later stage, possibly
different for the two choices, and lift to the chosen stage.
The lifts have the same positions up to vanishing join errors
and lie in the chosen windows by observations 1–4 of Steps,
“A surviving visit inside a bridge”. One may keep slack by
taking the windows slightly larger before that lift. The two
interval lengths need only be positive, with no uniformity
in the stage. A common free subarc contradicts W §4.

From the $C$ visit follow the conic through the vertex to
$m'$ and continue on that same time side until the first
axis contact after $m'$. This fixes the left interval.
The other interval is its reflected copy starting at the
$B$ visit. Two choices of that time side would repeat an
arc. The matching fixes the correspondence by C §2.
In particular on this half of a fixed $T$ there cannot even
be two different split widths. The larger would give a
continuation on $T$ past the smaller split in its *incoming*
window, contrary to the same W §4 argument.

For 2, the marks give positions on the axis at
$d_j=2L(k_j)>d$. If $k_0>t$, the upper slot already
traverses the intervening vertical on $f$. Otherwise
$d_j\to d$ and the times of these positions tend to the
specified time at $F$ by injectivity on the comb.
Given an upward interval in $K$, shorten it to have
every punctured position pure by C Theorem 5. The
support of a fixed sufficiently late window about the
specified time contains a positive initial piece of the
interval. Indeed lift the positions at $d_j$ to this window
as above. The limiting support is connected, contains those
positions and also $F$. From any such position it must
contain the interval down to $F$ or up to the fixed far
end of the shortened interval. Otherwise two missing
inner points on either side would cut off a nonempty
clopen part, by punctured purity. Using $d_j\to d$ proves
the assertion. Thus two windows would again violate W §4.

Without an upward interval, $k_0=t$, and the vertical
projection cannot go below $d$ either. A single sufficiently
late stage would then supply the interval from below $d$
to $d_j$ on the comb. Nor can the upper slot move along
a horizontal tooth in the limit. A tooth of positive
limiting length would have foot exactly at height $d$
at all sufficiently late stages by N §2, giving the same
contradiction. This proves stationarity. In particular,
when $C$ reaches the vertex in the attachment, the $B$
position has height $2s-r$ and width $2\sqrt{s(s-r)}>t$.
Thus this case really has a traversal of $T$ beyond $m$
on $f$, even if the width returns to $t$ at alignment.
At $U$ the midpoint gives the claimed lower position.
The horizontal segment from $D$ to the origin and the
intervening vertical segment from the origin give its
unique time, by injectivity on this comb and absence
of repeated arcs. This includes a zero vertical segment.

## 52. Only one upper time can attach to a total collision

Use $\Sigma$ at $m$ as in Steps, “An integer test at one
center”, with $E=f^{-1}(m)$. Among all the choices in §51
there is **at most one time over $F$** for which the
component of the long time pair in $\Sigma$ meets $E^2$.
We call such a pair attached in this section.

Indeed an attachment gives a point-reflected match in
the two closed excursions containing the two long times,
from the given pair to a pair in $E^2$. This follows by
boundary bumping off $E^2$ and the monotone graph property
in the product of the two excursions. If there are two
upper times then by §51 the upper projection is stationary
and $B$ moves a positive distance along $T$ above $t$
in the attachment. Thus **both punctured conic intervals
at $m$ have genuine crossings throughout** by the fixed
assignment argument in Steps. The following comparison
does not infer this from a traversal on $f$ alone.
Two different attached upper
times would require different time sides at $D$, since a
common side would give a repeated reflected arc in disjoint
upper windows. One of the matches therefore travels along
the whole horizontal segment from $D$ to the origin before
it can reach $m$. Thus $K$ also contains its reflection
$$
                       [0,2t]\times\{d\}.
$$
The two matches give two different pairs of point-reflected
germs at $m$. In fact the two sides in the excursion of $D$
are disjoint near their ends and both upper excursions
are different from that excursion. Two upper sides could
not overlap near an end, since they would then repeat
the reflected arc on the two lower sides.

We prove that just **one** such pair of germs is possible
in the presence of both horizontal segments. A germ here
is an end of a nonconstant passage of $f$ from $m$ with
no further visit to $m$ on its punctured interval. Both
members of a pair occur on $f$ and are matched by point
reflection in $m$.

### A forbidden region and the possible germs

Near $m$, in any fixed parabolic neighborhood
$|y-s-(t/s)(x-t)|\le M(x-t)^2$, there is no
$X=(x,y)\in K$ with
$$
                x>t,\qquad y>s,\qquad y<L(x).
$$
Indeed put $b=L^{-1}(2s-y)$ on the positive half branch.
Use $T(b)$ opposite $X$, and the two horizontal contacts
at heights $0,d$ respectively, with abscissas
$$
                  \frac{x+b}{2}\ \pm\ \frac{2s(y-s)}{x-b}.
$$
These solve midpoint and perpendicularity. At
$x=L^{-1}(y)$ the two abscissas are $x+b<2t$ and $0$,
the strict inequality by strict concavity of $L^{-1}$.
Increasing $x$ makes the second positive and keeps the
first below $2t$, since this last condition is
$$
               (2t-b)^2-(2t-x)^2>4s(y-s)
$$
and we are near $t$. Both horizontal positions are
interior. In the stated parabolic neighborhood the first
abscissa tends to $2t$ and the second tends to zero, so
punctured purity on both horizontal segments suffices,
by C Theorem 5. The contact $T(b)$
is genuine since $b<t$ is close to $t$. With $X$ fixed,
the ordinate equation has nonzero derivative in $b$,
then the other two equations are nonsingular in the two
horizontal parameters since $x\ne b$. This contradicts
collapse.

Take orthonormal coordinates $(u,v)$ based at $m$, with
$u$ increasing along $T$ and $v$ directed into its convex
side. Write $T$ locally as
$$
             v=g(u)=a u^2+O(u^3),\qquad a>0 .
$$
Every point of $K$ strictly above this graph sufficiently
near zero must have one of the three graph contacts in
C, Appendix T3, exactly at zero. Otherwise all three
are genuine and the invertibility there gives a
contradiction with this point fixed. In the notation
$q<s_0<p$ of those three abscissas, the three possibilities
are as follows.

* For $s_0=0$ the points lie on one normal half-arc $N$.
  In fact $q=-p+O(p^3)$ by equal lengths and the output
  has coordinates $(O(p^3),2ap^2+O(p^3))$.
* For $q=0$ or $p=0$ they lie respectively on one of
  two arcs $L_+,L_-$ given by
  $v=3a u^2+O(u^3)$, with the indicated sign of $u$.
  For example, with $q=0$ one has
  $p=2s_0+O(s_0^3)$ and the output is
  $(p-s_0,g(p)-g(s_0))$.

These are analytic parametrizations up to zero. In
the equal-length equations divide the other abscissa
by the small positive parameter, then divide the
squared-length equation by its square. The indicated
ratios are simple roots at zero. In particular $N$
can be parametrized analytically in the square root
of its positive height.

The punctured matched passage and its reflection
therefore lie either on one of these three arcs and
its negative, or in the strip
$-g(-u)\le v\le g(u)$. These alternatives are locally
separated away from zero after shrinking. In the
strip the member with $u>0$ is in the tangential
regime above, with $x>t,y>s$. It must be on $T$.
The alternative $L_-$ is impossible by the same test
on its negative. Thus the only possible pairs are the
positive side of $T$ with its negative, $L_+$ with
its negative, and $N$ with its negative. Each of these
can occur at most once by absence of repeated arcs.

### Excluding simultaneous pairs

For clarity these are genuine three-contact tests, even
when the extra arcs were initially obtained only on $f$.
Use the negative of a tangential member and reverse
the tangent coordinate so this negative has abscissa
$x>0$. Retain the letter $g$ for the transformed graph.
Write $X=(x,y_X)$ for a pin on that negative and
$Y=(u,y_Y)$ for a position on a second negative. Use
$$
 A=(x-w,g(x-w)),\quad B=(u-w,g(u-w)),\quad
 |A-X|=|Y-X|,\quad R=y_X+g(u-w)-y_Y-g(x-w).
$$
The horizontal midpoint equation is already eliminated.
At $R=0$ the opposite pairs are $X,B$ and $Y,A$.

If both tangential pairs occur take
$y_X=-3ax^2+O(x^3)$ and
$u=\rho x,\ y_Y=-au^2+O(u^3)$ with $1.2<\rho<1.5$.
The length equation has a simple solution
$w=(1-\rho)x+O(x^3)$, and
$$
        R=ax^2(-2-4\rho+4\rho^2)+O(x^3).
$$
The positive root of the leading polynomial is simple
and strictly inside the interval. Both conic abscissas
are nonzero since they are asymptotic to $\rho x$ and
$(2\rho-1)x$.

For a normal pair and either tangential pair write
$y_X=-ca x^2+O(x^3)$ with $c=1$ or $3$. On $-N$ take
$y_Y=-\lambda a x^2$, $u=O(x^3)$, with
$c+2<\lambda<c+4$. Choose the simple length solution
$w=-x+O(x^3)$. Now the two conic abscissas are
asymptotic to $2x,x$, and
$$
                    R=ax^2(\lambda-c-3)+O(x^3).
$$
Again the leading zero is simple and interior.

In each test use $w/x$ as variable and divide the
squared-length equation and $R$ by $x^2$. The equations
extend analytically to $x=0$ near the specified root
by the expansions and the parametrization of $N$.
Thus the simple roots persist and the $Y$ parameter
varies over an interval as $x$ varies, since it tends
to zero without reaching it. Choose an inner $Y$
position of a free subarc there by C Theorems 4–6.
First exit gives a genuine traversal there. Both other
contacts are genuine by the punctured conic hypothesis.
The three equations with $X$ fixed have nonsingular
derivative by the two eliminations, and both diagonals
are nonzero since $X,Y$ are strictly off the graph.
This gives a positive-area test, a contradiction.
Hence at most one matched pair is possible and the
assertion about upper times follows. $\square$

## 53. Clopen separation of the other long pairs

Fix $m,T$ as in §51 and the time $\tau$ over $D$.
Let $V$ be any compact set of times over $F$ with
$(\tau,v)\in\Sigma$ for $v\in V$. If $V$ is not a
singleton assume both punctured conic intervals at $m$
have genuine crossings throughout, as just proved when
there are several candidate times. In particular one may
take the closure of the candidate times. Section 52 gives
at most one attached value in $V$. Its proof uses only
the tooth on the side of $\tau$, the two punctured conic
intervals and the two attachments.

Suppose a continuous change indicator $\epsilon:V\to \{0,1\}$ is given, zero at the attached value if there
is one. There is a symmetric clopen $G\subset\Sigma$
missing $E^2$ such that
$$
                    1_G(\tau,v)=\epsilon(v).
$$
In fact each component through a pair with prescribed
value one avoids $E^2$. It stays in a product of two
distinct excursions and is a monotone graph if
nontrivial. Thus it meets no other pair with first
coordinate $\tau$, and no exchanged pair with second
coordinate $\tau$, since the first and second times
stay in their separate open excursions. Compact
component separation gives a clopen neighborhood
avoiding $E^2$, the compact family with value zero
and their exchanges. Use a finite cover of the compact
family with value one and adjoin the exchanges.
One may likewise avoid any further closed set whose
components miss the prescribed one pairs and their
exchanges.

On $\mathcal D_m$ reverse signs precisely when an
opposite pair belongs to $G$. This is clopen, invariant
under cyclic shift and zero at every total collision.
At a nontotal collision only the long pair can belong
to $G$. The change is constant on components and
preserves comparisons where the long pair interpolates
in $\Sigma$, allowing a swap. It also vanishes if the
long pair can reach $E^2$ inside $\Sigma$.

For example, when the upper time is not unique in
§51, both the source tuple and the terminal tuple at
$U$ are continuous in that time, using one cyclic
labeling. The only varying time is the upper time
itself. At either end all four times are distinct,
so the gap data are continuous as well. This remains
true on taking the closure of the candidate times
since the upper position differs from all other
positions at these ends. Thus a discrepancy of two
continuous signs on the two ends is a clopen
condition on $V$. If the attached pair, when present,
already has the required sign, all other discrepancies
can be corrected by this construction **at the source
fiber**. Otherwise the same argument makes the
discrepancy constant, leaving the attached comparison
to be resolved.

This is a separation assertion in one fiber. Its use
for simultaneous comparisons still requires checking
the other incident links, especially any arriving at
this center, and their accumulation before thickening
to neighboring fibers. It gives no assertion that
the attached component itself can be changed while
preserving the total-collision comparisons.

**Combining with [AA](vertical-center.md).**
If AA6–7 are used, one may stop the proof in §52 after
the forbidden region. Two different matched germ pairs
would supply both negative copies of $T$, but the copy
of the smaller-width side lies in that forbidden region.
In this version the upper conic side need only be as
in AA, and the extra restriction in §53 about genuine
crossings is unnecessary.

At a center with no straight ray on $f$, AA8 gives
a change on any prescribed compact set of nonfull states,
preserving the same-center comparisons there. Thus to
realize **any** specified continuous change on the
source tuples at $v\in V$, first apply this change of
AA8 to the entire compact family if the attached value
requires a reversal. Otherwise do nothing at this step.
The residual change at the attached value is zero, so
the clopen construction above completes the prescription
on $V$ and its cyclic copies. This resolves the attachment
issue for a source taken by itself. The AA8 change need
not preserve independent prescriptions at an incoming
terminal family in the same fiber.

## 54. Only finitely many large cap passages

For each $\delta>0$ there are only finitely many choices
of $(T,m)$ as in §51 with $|U-m|\ge\delta$. In fact on
any sequence of distinct such data the entire incoming
cap interval on $f$ and the two reflected time intervals
up to the first axis contact shrink in parameter diameter.
The assertion does not count different upper times or
different choices of the axial positions at $U$.

Use the interval $I$ from $m'$ to $U$ on $C$ and its
matched interval $J$ from $m$ to $U$ on $B$, oriented
in the direction of this travel. Their open interiors miss
the reflecting axis. At the start of $I$, immediately
preceding it on the same oriented time circle, is the
incoming interval on $T$ from $m$ through its vertex
to $m'$. All these incoming intervals for distinct
$(T,m)$ have disjoint time interiors. Distinct nonlinear
conics cannot coincide on an arc, and on a given branch
and split side §51 gives just one width. Opposite split
sides on the same branch would both use an interval
through its vertex with opposite orientations of the
traversal in the naming above. If necessary pass to one
choice of side on each branch, losing at most a factor
two. Thus the incoming intervals shrink, as do $t$ and
the difference between the start positions of $I,J$.

Suppose now that $I$ does not shrink. Extract intervals
$I_j,J_j$ with fixed time orientations converging to
nontrivial intervals $I_*,J_*$. Indeed a nonshrinking
interval has image diameter bounded below by absence
of pauses, so its mate cannot shrink. Use real lifts of
the times, allowing a whole turn in a limit. Let $R_j$
be the line reflection matching the two passages,
with increasing time correspondence $\varphi_j$ in the
chosen orientations. The axes meet a fixed ball. Pass
to a limit $R$ and take limits of the correspondence
graphs. There are no vertical or horizontal intervals
in the limiting monotone graph by absence of pauses.
It therefore gives an increasing homeomorphism
$\varphi:I_*\to J_*$ with
$$
                 Rf(s)=f(\varphi(s)).
$$
In particular the maps converge uniformly on every
compact inner interval.

If the axis is fixed on a subsequence, take two intervals
$I_i,I_j$ overlapping on a common inner interval. The
incoming conic interval at the later start lies after
the earlier start by disjoint interiors of the incoming
intervals. Its vertex is therefore strictly inside the
earlier reflected passage, impossible since the vertex
lies on the same axis.

### Varying the axis

Take the reflections all distinct and different from $R$.
On compact inner intervals of $I_*$ the maps
$h_j=\varphi^{-1}\varphi_j$ tend uniformly to the identity
and satisfy
$$
          f(h_j(s))=S_j f(s),\qquad S_j=R^{-1}R_j .
$$
The $S_j$ are nonidentity translations or rotations.
It follows that $f(I_*)$ lies on a line or a circle.
Here is the argument. For translations use an invariant
linear projection normal to their displacement, passing
to a converging choice of unit normals. For rotations
with centers tending to a finite point $c$, use squared
distance to their centers. For centers $c_j$ tending to
infinity use the invariant
$$
        \frac{|z-c_j|^2-|c_j|^2}{2|c_j|},
$$
passing to a subsequence of directions. In each case
the invariants converge on compact sets to a nonzero
linear projection or to $|z-c|^2$.

On a compact inner interval, avoiding the position $c$
in the finite-center case, $h_j$ has no fixed point for
large $j$. Otherwise $S_j$ would fix a position there.
Iterate $h_j$ from the nearer end in the direction of
its displacement, stopping on exiting the interval.
It exits after finitely many steps by compactness and
the strict displacement for this $j$. The mesh tends
to zero. The invariant takes the same value on all
these iterates of the starting position, so the limiting
invariant is constant on the interval. In the finite
case no component avoiding $c$ can have a boundary
in the interior where $f=c$, by this constant positive
distance. The alternative $f\equiv c$ is impossible.
This proves the assertion for $I_*$, and $J_*$ lies
on the reflected line or circle.

### The first departure from the circle or line

Denote these two curves by $L_I,L_J$. Each sufficiently
late $R_j$ maps $L_I$ onto $L_J$, by applying the
matching on a fixed smaller open time interval and
using absence of pauses. Fix such an inner time $s_*$
and let $a,b$ be the backward endpoints of the maximal
intervals on $L_I,L_J$ containing $s_*,\varphi(s_*)$
respectively. These intervals exist on the oriented
lifts since the walk also uses a nonlinear hyperbolic
arc. The start of $I_j$ cannot be interior to the
interval on $L_I$, because immediately before it
lies the incoming hyperbolic arc. Equality with $a$
can occur only once by disjoint incoming interiors.
Thus $I_j$ starts before $a$ for all sufficiently late
$j$. The matching then carries $a$ exactly to $b$:
on the entire interval between the start and $s_*$
membership in the respective curves is equivalent,
and $\varphi_j(s_*)$ is interior to the indicated
interval on $L_J$.

Consequently all these reflections take $f(a)$ to
$f(b)$. If the positions are distinct the axis is
their perpendicular bisector. Otherwise it passes
through this fixed position and must take the tangent
line of $L_I$ there to the tangent line of $L_J$
there, giving at most two axes. Both conclusions
contradict distinctness. This proves the finiteness
assertion since $|U-m|=|U-m'|$. $\square$

## 55. Genuine crossings when the reflected interval starts on the conic

The conclusion of Steps, “Both sides of the conic at the
split”, can be strengthened to give genuine crossings of
$T$ at **every** sufficiently close punctured position
on either side, including when the outgoing passage
starts on $T$. We use two additional residual choices.

* In the vertical gate exclusion there, also exclude
  heights $2L(p)-z$ for $p>0$ such that $T(p)\in K$
  is not free on the conic, for every row $z$ of a
  nontrivial horizontal interval in $K$. These rows are
  countable by the free arc property, so the same
  nowhere dense argument applies.
* At the cuts (17) in Steps choose the face levels so
  neither of their reflected positions is a nonfree
  point of a listed conic. Indeed each face position
  moves continuously and injectively on a graph with
  the level by strict monotonicity. It cannot run for
  an interval in a nonfree part of a listed conic.
  Exclude the countably many closed nowhere dense sets
  on compact subarcs, also for the reflected choices.
  This is used only for the finitely many jumps at a
  fixed stage.

It remains to treat $k_0=t$ with $B$ stationary on the
attached piece and $Q$ following $T$ initially. The same
argument as in Steps gives a genuine crossing on $T$
through $m'$ and a genuine vertical through $(0,d)$,
since $k_j>t$. The horizontal from the origin has
genuine crossings for $0<x<2t$.

First, near each pair $T(\pm p)$ with $t<p<t+\eta$
for some fixed $\eta>0$, **all aligned pairs in $K$**
lie on $T$. Here and below alignment uses the specified
vertical axis. At $m'$ the genuine crossing gives
$H\ge0$ by §21. If the left conic is pure for all
sufficiently close larger widths the assertion follows
immediately. Otherwise fix $p$ and take a nonpure
left position at width $q$ strictly between $t$ and $p$.
There are points of strict $H>0$ arbitrarily near
this left position. In any prescribed small neighborhood
of it there are therefore genuine crossings of all but
finitely many levels in some interval $0<H<\alpha$.
Indeed take a short simple arc from the zero level to
a strictly positive value by local connectedness.
Approximate it by a finite chain of genuine traces in
this neighborhood by EP II §4 and omit the levels at its
joins. At a strict crossing one can trim actual paths
between the two strict witnesses.

Now there can be no points of $K$ with $H>0$ tending
to $T(p)$. For such a pin use the crossing of its
level on the left, avoiding the finitely many exceptional
positive levels by taking the pin close enough. The
horizontal and vertical outputs of (44) are close to
$p-q>0$ and $L(p)+L(q)$, in genuine interiors by the
choices of $\eta$ and of the neighborhoods. Both
diagonals are separated. This gives a forbidden odd
degree with three genuine slots. Thus near $T(p)$ one
has $H\le0$, proving the assertion by symmetry of $H$.

### Lifting a width crossing

Fix such a $p$ where $T(p)$ is not already free. Use
the fixed-stage interpolation from Steps immediately
before “From the interpolated interval to a genuine
passage”. At arbitrarily late stages it crosses from
width below $p$ to width above $p$ in the indicated
neighborhood. To spell out the choice of interpolation,
take second limits of those fixed-stage continua with
their filled times and append the terminal extensions
as in §3. The matched time intervals include the
passage from the seam to the first axis contact. Its
initial increasing-width portion cannot come from the
extension at the other end. Such an extension reaching
the axis runs from its mark toward width zero, and
the extension at the present end has width $t=k_0$.
Thus we can use a short increasing-width interval
inside the matched projection of the marks, containing
$p$ strictly inside. Cut in the $B$ time at two inner
parameters bracketing $p$. The matched $C$ times are
fixed by the correspondence. Compactness and the
time bounds in Steps put the fixed-stage interpolations
between those cuts inside the neighborhood, with
widths straddling $p$ at the two cuts. Use the closed
interval crossing principle there.

At this fixed stage no aligned attachment with $B=T(p)$
is possible. Its foot $z$ is on the finite list from
Steps and is not a gate, and neither reflected position
nor $(0,2L(p)-z)$ can gate by the exclusions. This holds
also for limiting attachments at this stage. In the
neighborhood all aligned pairs are on $T$, so one may
take a smaller width interval about $p$ missing the
attachment widths and the widths of the jumps there.
There are only finitely many by the foot and gate lists
and the strict increase of $L$. Also avoid every stage
gate at $T(x)$ for $x$ in this interval.

Use a connected crossing of this smaller interval in
the neighborhood. If a nonconstant interpolating arc
meets its interior, the arc itself spans the interval.
Indeed the portion there lies on $T$, and it can neither
stop inside, by the attachment exclusions, nor exit the
neighborhood there, by choosing the width interval with
the graph clear of the other sides. Width is monotone
on the arc by N §3. Its bridge has its actual $B$
projection on this same conic and supplies the indicated
interval. This also holds for limits of such arcs at
this stage.

Otherwise the crossing uses just actual marks. Here
one can keep the full original mark records in applying
N §1. For example embed the compact record space in
the Hilbert cube and retain the original records over
the marks. On each added bridge arc interpolate the
auxiliary record coordinates linearly between its two
records, in addition to the exact plane interpolation
and the filled times in Steps. Take the closure and
apply N §1 to these sets. For chains include the
specified jumps between records in the same way. An
added arc of zero plane length at this stage would
still require an attachment at its marked position
or a jump, both excluded here. Thus in this case
the crossing is a connected set of original records
inside a single member of the chain. Its $B$ projection
again lies on $T$ throughout the width interval.

In either case N §2 and trimming inside the gate-free
interval give the claimed genuine crossing. $\square$

## 56. No reflected arrival about the normal

Use §55 at $m=T(t)$ and $R=\sqrt{s^2+t^2}$. In
orthonormal coordinates based at $m$ take the tangent
pointing toward **smaller** original abscissas as first
direction and the inward normal $(-t,s)/R$ as second.
Thus the two long positions are $(0,\pm R)$. The
conic graph is
$$
   g(x)=a x^2+b x^3+O(x^4),\qquad
   a=\frac{s^2-t^2}{2R^3},\quad b=\frac{2st}{R^3}a>0.
$$
In particular $0<2aR<1$.

**Proposition.** There are no two matched passages of
$f$ starting at this point with positions
$$
       (x,h),\quad(-x,h),\qquad x>0
$$
on a punctured initial interval. Thus a reflected
arrival about the normal of $T$ at $m$ is impossible,
whatever its two long positions on that normal.
We need no order in height or width and no graph or
variation hypothesis.

### Preliminary restrictions

One always has $h\le g(-x)<g(x)$ near zero. Indeed an
interior point above the graph lies on one of the three
arcs of §52 by the genuine crossings on both punctured
sides. The two outer arcs have heights
$3ax^2\pm7bx^3+O(x^4)$ at abscissas $\pm x$,
by expanding $g(u+w)-g(w)$ with $w=u+O(u^3)$.
On the normal arc the abscissa has one strict sign:
in the notation of §52,
$q=-p-2abp^4+O(p^5)$ by the equal lengths. Hence a
point at $-x$ above the graph has height also above
the opposite graph and cannot have the required mate.
This is the interior comparison of
[R §49](passages.md).

We will translate two positions $X,Y$ to two conic
contacts $A,B$ by a common displacement of length
$|X-Y|$. The equations are $X+B=Y+A$ and
$|A-X|=|Y-X|$. With $X$ pinned use $Y$ on one
of the passages starting from zero and the two contacts
on punctured parts of the conic. The odd tests below
with separated diagonals and $X$ off the conic are
impossible by the argument of §21 at (22) and the
chain clarification in §23 at (27). In detail, allow
a short genuine pin passage through the strict test
neighborhood. Cover the needed compact conic ranges
by finite chains with generic conic joins and use W
at $Y$. A principal motion would move a conic contact
opposite an off-conic position, or pin such a contact
at a generic nonlinear gate, still requiring its
opposite on the conic. A length motion or a tangent
mirror would require a moving position of this
nonlinear conic on a line. Here $B$ is the contact
opposite $X$. This applies even when excising to
the two sides of zero after computing a test on
the full graph, provided no zero has a contact at
zero. All uses below can take $Y$ off the conic at
roots, or with $A$ separated from $Y$ by abscissa.

### Strict exterior directions

Suppose first $v=-h>0$ on an initial interval and
$x/v$ is bounded there. We explain how R §§50–51
apply without their graph hypothesis.
If the lower limiting ratio is positive the separated
ranges lemma of §35 gives $x/v\to1/\sqrt3$.

If the lower limit is zero fix a short time interval
from the start. For small $d>0$ consider
$$
                   M(d)=\min\{x:v\ge d\}
$$
on this interval. There are arbitrarily small $d$
with $M(d)/d$ arbitrarily small, by using the
heights of a sequence realizing the lower limit.
Every minimizing time tends to the start as $d\to0$,
by positivity of $x$ away from it and continuity.

Apply the inner position test of §35 as in R §50 with
limiting slope zero. Use $X,B$ on the positive side,
$A$ on the negative side and a single conic position
$Y$, so $X+A=B+Y$. For the far cut of $A$ take a
position with ratio sufficiently small, and for the
$B$ cut the first height twice the maximum of the
preceding $A$ heights, within our fixed interval.
At a height-equation root the height of $B$ is the
sum of those of $X,A$ up to an error quadratic in
that sum. This follows by the bounded ratios, as in
§35, even if the chosen $A$ height is much less than
its preceding maximum. Hence the height and length
signs there and at $A=0$ are strict, uniformly for
all sufficiently early pins of sufficiently small
ratio. At any minimizing position $X$ for $M(d)$,
a root with $Y=0$ would have $B=X+A$ with
$0<x_B<x_X$ and $v_B>v_X\ge d$, impossible.

Thus whenever $d$ and $M(d)/d$ are sufficiently
small the fixed-line conclusion in §35 puts the
passage locally at each minimizer on a line through
that position and a position at negative abscissa
and positive height. The local traversal is injective
and the minimizer is interior in time. Going on the
line toward smaller abscissa must immediately decrease
the height below $d$, by minimality. Consequently
$v_X=d$ and the line has strictly positive slope in
the form $x=l v+c$, with $c<0$.

There is only one minimizing time. Two different lines
through $(M(d),d)$ at two visits would cross transversely,
impossible by the uniform two-stage approximation by
simple circuits of W (the local crossing has nonzero
degree). A common line would repeat an arc. Therefore
$M$ agrees locally with this affine function. Indeed
the line gives competitors for all nearby heights,
and every sequence of minimizers at heights tending
to $d$ has limit points only at the unique minimizing
time, by compactness. As $d$ decreases on this line
$M(d)/d$ decreases. The affine interval continues down
to its zero at a **positive** height: at any proposed
earlier stop while the value is positive, the limit
on the line bounds the minimum there from above.
The same local affine conclusion therefore applies
and the two lines must agree by overlap. But at the
zero itself compactness would give a position of
positive height and width zero. This contradiction
eliminates the zero lower limit.

For $x/v\to1/\sqrt3$ the two translates of R §51
give the contradiction without injectivity in height.
Indeed at every sufficiently early point of either
sign use the opposite passage bracketed in height
about $v$. After division by $v$ the same straight
model gives odd degree by the uniform ratio limit.
One translated position must be zero as there.
The resulting position on the opposite arm has
height $w=v+d_\epsilon(v,x/v)$ and ratio
$H_\epsilon(v,x/v)$ in the notation of R §51.
Thus one can iterate its error estimate at the
actual positions, always using the chosen sign by
reflection. No single-valuedness at a height is
required. Each starting ratio has both incompatible
expansions of that lemma.

### Reduction to a quadratic strip

Otherwise arbitrarily early pins $X=(x,h)$ have
$|h|\le x/3$. We show that the whole passage satisfies
$|h|=O(x^2)$. Write $Y=(-u,k)$ on the opposite arm.
If the assertion fails we may fix an early endpoint
with $-k$ arbitrarily large relative to $u^2$.
Choose a large constant $M$ first, then such an
endpoint and finally an arbitrarily early pin.
Use the $Y$ prefix up to the first event
$$
                   -k=2|h|+M(x^2+u^2).
$$
Translate to $A,B$ with abscissas $x+w,w-u$,
respectively. Solve the length equation at $Y$,
$$
       w^2+(g(w-u)-k)^2=(x+u)^2+(h-k)^2.
$$
At $w=u$ the left side minus the right side is
$-x^2-2xu-h^2+2hk<0$. Indeed
$|k|\le2|h|+M(x^2+u^2)$, increasing $M$ for the
upper bound on $k$, and $|h|\le x/3$. At $3(x+u)$
the sign is positive. There is a unique simple root
between, since $|g'(w-u)|=O(w-u)$ there.
The vertical residual
$$
                   h+g(w-u)-k-g(x+w)
$$
is negative at the start: there $w\ge(1-o(1))x$
and $h\le g(-x)$. It is positive at the far end by
taking $M$ large compared with the local graph bound.
The two conic positions are strictly positive in
abscissa. $X$ is off the conic and $Y$ cannot
coincide with $A$. This gives the forbidden odd test.
We have the claimed quadratic bound, including in the
case of repeated changes of sign of $h$.

### Two choices of shift

Use either orientation of the horizontal coordinate.
In the formulas below $G(x)$ denotes $g(x)$ or $g(-x)$,
the pin is $X=(x,h)$ and an earlier moving position
has form $Y=(u,k)$ or $(-u,k)$, $u\ge0$. Thus the
same mirrored passage is available for either $G$.
Write $v$ for the signed abscissa of $Y$. The two
contacts have abscissas $x-w,v-w$. The length and
remaining scalar are
$$
 \begin{split}
 w^2+(G(x-w)-h)^2&=(x-v)^2+(k-h)^2,\\
 Z&=h+G(v-w)-k-G(x-w).                                      \tag{77}
 \end{split}
$$

First take $G=g(-\,\cdot)$ and $v=-u$, moving from
zero to the position matched to $X$ on the opposite
passage.
If $h<-g(x)$, then $X$ is off the conic. Use the
positive length solution $w=x+u+O((x+u)^3)$, simple by
the horizontal term. At $u=0$ this has $w=x$
exactly, and $Z=h+g(x)<0$. At $u>0$ it has $w>x$:
the length residual at $w=x$ is
$-2xu-u^2+2hk-k^2<0$ by the quadratic bounds.
Thus both contacts are punctured. The moving position
is strictly off the conic by $k\le g(-u)<g(u)$.
At the far end $u=x,k=h$, giving $Z\sim8ax^2$.
Trim just after the start to preserve the strict
signs. This contradicts the odd test, proving
$h\ge-g(x)$.

Now take $G=g$ and $v=u$, from zero to the first
hit $u=\rho x$ with fixed $0<\rho<1/2$. Use the
positive root $w=x-u+O(x^3)$ of (77). The contact
$x-w$ is strictly positive for $u>0$, since the
length residual at $w=x$ is
$2xu-u^2+2hk-k^2>0$. The other contact is negative.
The two original positions are strictly off the
graph for positive abscissas. At zero we have
$Z=h+g(-x)$. Hence whenever $h>-g(-x)$ the end
residual cannot be negative. Write
$$
                         H=g(x)-h>0 .
$$
This $H$ is a graph depth, distinct from the physical
quadratic of §55. For $H_Y=g(u)-k$, the comparison
at the first hit gives
$$
              H\le H_Y+2a(1-\rho)^2 x^2+O(x^3).               \tag{78}
$$
Indeed the mixed difference
$g(x)-g(u)-g(x-w)+g(u-w)$ is
$(2a+O(x))w(x-u)$ by integration.

Since $H_Y\le2g(u)$, using $\rho=2/5$ gives
$H\le1.04ax^2+O(x^3)$ whenever $h>-g(-x)$.
Thus by continuity either this shallow case holds
throughout a short punctured interval, or
$h\le-g(-x)$ throughout, giving $H\sim2ax^2$ by
the lower bound on $h$. In the latter case both
passages are strictly off the conic. The first
comparison with horizontal orientation reversed
gives $h\ge-g(-x)$, hence equality identically.
But then $h+g(x)>0$, and (78) with $G=g(-\,\cdot)$
in place of $g$ gives the contradictory shallow
bound on that side.

We may therefore use (78) at every sufficiently
early pin. Put $V=H/(ax^2)$. Each first hit tends
to the start as $x\to0$, by strict positivity of
the width off the start. Taking upper limits in
(78), then $\rho\uparrow1/2$, gives
$$
              \limsup V\le
       \lim_{\rho\uparrow1/2}\frac{2(1-\rho)^2}{1-\rho^2}
                         =\frac23 .                         \tag{79}
$$
In particular $h>0$ on a punctured interval.

### A short shift detects the cubic asymmetry

Put $G_\pm(x)=g(\pm x)$ and let
$H_\pm(x,h)=G_\pm(x)-h$, so $H_+=H$.
Suppose $c=\liminf V<2/3$. Fix
$$
                     0<\gamma<\beta<1/2+c/4.
$$
We will exclude any sequence of pins $X$ tending
to zero with $\gamma\le V\le\beta$.
For each pin use the **same** earlier position on
the two mirrored passages, namely the first hit of
$$
                u=x-\delta,\qquad
                \delta=(1+\sqrt x)H .
$$
Thus $\delta\asymp x^2$ and
$H_\pm(X)/\delta\to1$. In this argument the notation
$X=(x,h)$, $Y=(v,k)$ keeps positive abscissas after
a possible coordinate reversal.

Use (77) on the prefix to this first hit, with either
$G=G_\pm$ and $0\le v\le u$. Since
$x-v\ge\delta>H_+(X)\ge H_-(X)>0$, the length
residual at $w=0$ is strictly negative. There are
simple roots on both sides in $|w|\le3x$, by strict
convexity there and the quadratic bounds. For the
negative root $Z$ starts strictly negative since
$w=-x+O(x^3)$ at $v=0$. Both conic contacts have
positive abscissa. For the positive root $Z$ starts
strictly positive, and $x-w>0$ for $v>0$ as before.

Neither positive-root test can have $v=w$ at a zero.
Otherwise
$$
       h=k+G(x-v),\qquad |(v,k)|=|(x-v,G(x-v))|.
$$
Hence $v=x/2+O(x^3)$ and the corresponding depth
at $X$ is the depth at $Y$ plus $2av(x-v)+O(x^3)$.
Thus $V\ge1/2+c/4-o(1)$, a contradiction.

For $G_+$ the original positions are strictly off the
conic away from the start. Consequently the positive
root has $Z\ge0$ **throughout** the prefix, since every
strict violation gives the forbidden test, excising at
$v=w$. For $G_-$ we must also exclude a degenerate
root with $Y=A$. It would require $k=G_-(v)$ and
$w=x-v=:d'$. In that case
$$
  H_-(X)=G_-(x)-2G_-(v)+G_-(2v-x)=(2a+O(x))(d')^2,
$$
so $d'$ is bounded below by a fixed multiple of $x$.
At this same position the positive length root for
$G_+$ is $d'+O(x^4)$: the change of the squared
length residual at $d'$ is $O(x^5)$ and the derivative
is of order $x$. Subtracting the two vertical residuals
gives
$$
        Z_+-Z_-=2b\big((2v-x)^3-v^3\big)+O(x^5)<0,
$$
contrary to $Z_+\ge0$ at $Z_-=0$. A degeneracy with
$Y=A$ for a negative root is impossible by abscissa.
The other diagonal is always separated at a root
since $X$ is off either target. It follows that for
both choices of graph the two residuals at the end
retain the two respective weak signs.

Fix either graph and let $W$ be the larger absolute
value of the two length roots at the end. The mixed
difference in (77) has magnitude at most $C\delta W$.
Hence
$$
 \begin{split}
       |H_\pm(X)-H_\pm(Y)| &\le C\delta W,\\
       W &\le\delta+|k-h|
          \le(1+Cx)\delta+C\delta W .
 \end{split}                                                   \tag{80}
$$
Thus $W=O(\delta)$ and $k-h=o(\delta)$. Since
$G(x-w)-h=H_\pm(X)+O(x\delta)\sim\delta$,
the length equation now gives $W=o(\delta)$.
By (80) both depths change by $o(\delta^2)$. Yet
the difference $H_+-H_-=2b x^3+O(x^5)$ changes by
$(6b+o(1))x^2\delta$ on this same step.
This contradiction proves the exclusion.

If $c>0$, choose $\gamma<c<\beta$, impossible.
If $c=0$, continuity on the punctured interval and
the exclusion for every fixed $0<\gamma<\beta<1/2$
give $V\to0$. In this case apply just the $G_+$
test above with $\delta=2H$. Both original positions
are strictly off the conic and $v=w$ is still excluded
by the depth calculation. Thus (80) gives
$|H(X)-H(Y)|\le C_1 H(X)^2$. Take successive such
steps to earlier positions. Their depths stay bounded
away from zero: each is at least its predecessor times
$1-C_1 H$ with $C_1 H<1/2$, and the sum of the depths
is at most half the starting width. This contradicts
the width decrements. We have proved $V\to2/3$.

### Two incompatible cubic coefficients

Thus $h\sim a x^2/3$, and **both** original positions
are strictly off the conic. Use the positive root of
(77) from zero to the first hit $u=3x/4$ on the
same side, for either choice
$G(x)=a x^2+\sigma b x^3+O(x^4)$, $\sigma=\pm1$.
The initial sign is positive, whereas at the end
$$
     \frac{Z}{ax^2}\ \longrightarrow\
       -\frac23+\frac23(3/4)^2+2(1/4)^2<0.
$$
The positive abscissa $x-w$ still cannot vanish
after the start. Thus at some zero the other conic
position has abscissa zero, or excision again gives
the impossible odd test. We obtain, for each sign,
an earlier position $(u,k)$ satisfying
$$
        u=x/2+O(x^3),\qquad h=k+G(x-u).
$$
Iterate backwards with the sign fixed. The quantity
$h-ax^2/3-\sigma b x^3/7$ equals its counterpart at
the earlier point up to $O(x^4)$, by substitution.
The widths shrink geometrically and these errors sum
to $O(x^4)$. Therefore the original height has the
two incompatible expansions
$$
                  h=ax^2/3\pm b x^3/7+O(x^4).
$$
This contradiction proves the proposition. $\square$

## 57. No reflected arrival about the tangent

We retain §56, including genuine crossings locally on
both punctured sides of the conic. We now exclude a
pair of matched passages of the walk with positions
$$
                       (x,h),\quad (x,-h),\qquad h>0
$$
from $m$. Here $x$ may have either sign. We use the
fact that $f$ visits $m$ at least twice. Thus there
must be at least four time sides departing from $m$
without an immediate further hit. Indeed the complement
of $f^{-1}(m)$ has at least two component intervals
since the walk has no pauses. Distinct time sides of
this kind cannot share a nontrivial arc in their
initial images, by W.

### Two interior alternatives

If the upper member is ever strictly above the graph
on a sufficiently short initial interval then it
stays on one of $N,L_+,L_-$ of §52 throughout that
punctured interval. In fact those arcs are separated
both from the graph and from one another away from
zero. Each supplies an interval from zero, together
with its reflection in the tangent. Neither alternative
is possible.

Here and below the elementary tests with analytic
arcs use C, Appendix T1. We recall the convenient
form for several curves tangent to the same line,
writing their ordinates as $qax^2+O(x^3)$ with
different constants $q$. Choose two at abscissas
$x\pm x^3 z$ for one opposite pair, the other two
at $x(1\mp u)$, using $x>0$ and reversing the
tangent first if necessary. With respective
coefficients $q_1,q_2,d_1,d_2$, a simple positive
root $u\ne1$ of
$$
            q_1+q_2=d_1(1-u)^2+d_2(1+u)^2                    \tag{81}
$$
gives a forbidden test if $q_1\ne q_2$ and the four
sides of the arcs are available. Divide the ordinate
midpoint equation by $ax^2$ and perpendicularity
by $x^4$. The second equation at zero is linear in
$z$ with nonzero derivative. Thus the solution is
regular, with all four abscissas varying, so T1
applies. For an outer leaf and its reflected copy use
$(q_1,q_2,d_1,d_2)=(1,3,-3,3)$ and $u=1/3$.

For $N$ and its reflection use their common graph
of abscissa as a function of ordinate,
$$
      n(v)=-c v^2+O(|v|^3),\qquad c=b/(2a)>0,
$$
an even function analytic on each closed half.
Here use $b>0$ as in §56. Pin $(-\lambda^2,g(-\lambda^2))$
on $T$. Take the other positions on the graph of
$n$, two at ordinates $p>0,q<0$ and their common
neighbor at $w$ opposite the pin. Write $p,q,w$ as
$\lambda$ times unknowns and impose
$$
 \begin{split}
           p+q-w &= g(-\lambda^2),\\
      n(p)+n(q)-n(w) &= -\lambda^2,\\
  (p-w)^2+(n(p)-n(w))^2 &= (q-w)^2+(n(q)-n(w))^2 .
 \end{split}
$$
Divide these equations by $\lambda,\lambda^2,\lambda^2$
respectively. With the positive analytic branch used
at $w$ the solution at zero is the simple one
$(1/\sqrt{2c},-1/\sqrt{2c},0)$ in the scaled variables.
In fact $w>0$ for small $\lambda>0$: by evenness
$n(p)-n(q)=O(\lambda |p+q|)$, so the last equation
gives $p+q-2w=O(\lambda^2 |p+q|)$ and hence
$w\sim g(-\lambda^2)$. All parameters vary on these
analytic arcs and the two diagonals are separated,
again impossible by T1.

### The two remaining arms

We have $0<h\le g(x)$ and $x$ has a fixed sign.
Use the coordinate pointing to this side for a moment,
so $x>0$ and the graph is $G(x)=g(\pm x)$.
Use (77) with $v\ge0$ and positive length root,
as in (78) through the first $v=2x/5$. First take
the lower copy as pin and earlier passage. It is
strictly off the graph. Whenever $h<G(-x)$ the
initial residual is strictly positive, so the last
one must be nonnegative. Writing $k>0$ for the
corresponding earlier upper height gives
$$
        0\le -h+k+a\big((2v-x)^2-v^2\big)+O(x^3),
       \qquad h\le .04ax^2+O(x^3).
$$
Thus either $h<G(-x)$ throughout a short punctured
interval, or $h\ge G(-x)$ throughout, by continuity.
In the first case the upper copy is also strictly
off the graph. Its positive-root test starts strictly
positive too. The sum of the two last residuals is
$2a((2v-x)^2-v^2)+O(x^3)<0$, impossible.

Hence $h\ge G(-x)$, forcing $G=g$ with $b>0$.
This is precisely the smaller-width side of the
original conic, already traversed on $f$ from $m$.
By [AB5](vertical-center.md), any other
departing time side in a small window cannot reach
even one positive contact with this graph. Otherwise
it would repeat a whole subarc. If the upper arm
is on such a different side, it is strictly exterior
with $0<g(x)-h=O(x^3)$. The last $c=0$ argument of
§56 applies with just this arm: for each pin of depth
$H$ use the first earlier $u=x-2H$. The two shifts
give (80), since no zero can have $v=w$ by the depth
estimate there. The same iteration is impossible.
Consequently the proposed matched arms have exactly
the images
$$
           (x,g(x)),\quad (x,-g(x)),\qquad x>0.               \tag{82}
$$
In what follows denote the second of these arcs
by $T_*$. It is only required on $f$.

### A degree test with both graphs

We record a test for a pin $X=(x,h)$ on $f$ near
zero off the conic $T$. Use the following opposite
pairs with $d>0$:
$$
 \begin{array}{ll}
 X,\quad A=(u,qg(u)), & q=1\ \text{or}\ -1,\\
 Y=(z-d,g(z-d)),\quad P=(z+d,-g(z+d)), & z=(x+u)/2 .
 \end{array}
$$
Use only punctured positions of $T,T_*$ as indicated
and assume $X$ is off the conic supporting $A$.
A regular solution with the pin fixed is impossible.

For $q=1$ the two slots $A,Y$ have genuine crossings
and the other is on the walk. The two-contact argument
of §56 applies, since $X,P$ are off $T$. For $q=-1$
we have two walk positions on $T_*$ and $Y$ genuine
on $T$. Apply the argument of [AA4](vertical-center.md)
with target slots $A,P$ on $T_*$. Only the positive
half of this target is needed since the remaining
variable slot $Y$ stays off its support throughout
its small window. Here are the details.

A regular root gives odd degree in a small box for
an interval of pins, which can be shortened to a free
arc with genuine crossings. In a nonconstant principal
second limit at least one of $A,P$ moves on $T_*$.
Its opposite is off that conic, impossible by N §2.
The same applies to limiting pieces off the marks.
A spanning second limit must therefore have fixed
direction of $XA$. Neither $A$ nor $P$ can move
through free patches simultaneously on an open
part of this continuum. Indeed in such patches the
late fixed-stage positions are on the exact conic
and only these two slots can gate. At a sole gate
no principal motion is possible, by the other
conic slot and its opposite off the support. A
generic nonlinear gate can otherwise only have a
length motion, impossible with the other conic slot.
As in AA4, take connected parts from inside the
patches to their boundary to get the contradiction.
Thus on a nonconstant subcontinuum one of $A,P$
is fixed, by closed cover with the two nonfree
sets and boundary bumping. If $P$ is fixed, $Y$
is fixed by the direction, then $A$ by midpoint
and the line of $XA$. If $A$ is fixed, $Y,P$
would run on arcs interchanged by reflection in
the line of $XA$ through $A$. This line would
reflect $T$ to $T_*$. The only possibilities are
the horizontal through zero or its perpendicular
through the center of the original hyperbola,
by composing with its known reflection in the
horizontal. The latter misses a neighborhood of
zero since the original point is not a vertex,
and the former misses $A$. This proves the test.

### Excluding another exterior time side

Use this test on any further time side from zero.
The equations after horizontal midpoint are
$$
 \begin{split}
         2d(x-u)&=(h-qg(u))(g(z-d)+g(z+d)),\\
       0&=h+qg(u)-g(z-d)+g(z+d).                             \tag{83}
 \end{split}
$$
If $|x|=O(d)$ and $|h|=o(d)$, the first equation
determines $u=x+O(d(|h|+x^2))$ by its simple derivative.
Indeed near $x$ the derivative in $u$ of the right
side is $O(d^3+|h|d)=o(d)$ and its value at $x$
is $O((|h|+x^2)d^2)$. After substitution the second
left-over scalar is
$$
   h+qg(x)+4axd+2bd^3+6bx^2d+
                      O(d^4+d^2(|h|+x^2)).                   \tag{84}
$$
All the scaled limits below hold with first
derivatives in the remaining scaled variable. For
example put $d=\lambda D$ with $D$ bounded above
and away from zero. The implicit equation for $u$
after division by $d$ uses $u/\lambda,x/\lambda, h/\lambda$ in bounded sets; the same Taylor error
bounds apply on differentiating in $D$.

First a strict exterior limiting direction other
than the outward normal is impossible. Indeed take
$x\asymp|h|$ in absolute value with $h<0$, put
$q=1$, $d=|h|^{1/3}D$, and divide (84) by $|h|$.
The simple root of $-1+2bD^3$ gives a forbidden
test. The coordinate $u\sim x$ is nonzero,
$z-d<0<z+d$ and the pin is off $T$. Thus every
additional strictly exterior arm, if it stays
exterior, tends to a tangent direction or to
the outward normal: its cluster directions form
a connected set. A transverse exterior arm is
impossible by the shallow pin test in §23 with
pins on $T_*$ and this arm as the transverse
passage. The only requirements there are a
strict exterior pin of depth $o(|x|)$ and a
transverse passage with bounded ratio of abscissa
to depth.

If $x<0$ and $h=o(|x|)$, any strictly exterior
position arbitrarily close to zero is impossible
as well. Use $q=1$ and
$\lambda=\max(\sqrt{|x|}, |h|^{1/3})$. Substitute
$d=\lambda D$ in (84), divide by $\lambda^3$
and pass to limits. We get
$$
                  -c_0-4a c_1 D+2bD^3
$$
with $c_0,c_1\ge0$ and $\max(c_0,c_1)=1$, since
$h\le g(x)$ and by the normalization. The positive
root is simple, $u\sim x$, and $z-d<0<z+d$, giving
the contradiction.

For $x>0$ on a further arm no contact with $T$ is
possible by (82) and AB5. Consider a strictly exterior
arm tending to the positive tangent, with $h=o(x)$.
Its depth $H=g(x)-h$ satisfies
$$
                           H\ge ax^2/4                        \tag{85}
$$
sufficiently near zero. Here we give details since
$H/x^2$ need not be bounded above on the arm.
Otherwise start at a pin violating (85) and apply
(77) on the same arm to the first earlier $u=x-2H$
with $G=g$. Throughout $0<v\le u$, $k=o(v)$.
The length equation has simple roots of either sign
in $|w|\le3x$ since its residual at zero is negative
and it is strictly convex there. For the positive
root $x-w>0$ since
$2xv-v^2+2hk-k^2>0$. At a root with $v=w$ we
would have $h=k+g(x-v)$, hence $k=O(x^2)$, giving
$v=x/2+O(x^3)$ and $H\ge ax^2/2+O(x^3)$, impossible.
Both original positions are strictly off the graph.
Thus the two endpoint signs of (77) persist and
(80) gives $|H(X)-H(Y)|\le C H(X)^2$.

Now $H=ax^2/4$ itself is impossible sufficiently
close to zero. At such a pin use (83) with $q=-1$,
$d=xD$. After division by $ax^2$, (84) has simple
positive root $D\to1/16$. Both target abscissas
for $T_*$ are positive and the one for $T$ is near
$15x/16$. The pin misses both graphs, impossible.
Thus if (85) failed arbitrarily near zero, by
continuity it would fail on a whole short punctured
interval. Then the iteration of the preceding estimate
contradicts the width decrements exactly as in §56.
This proves (85).

Choose positions on this arm off $T_*$ tending to
zero, possible by absence of repeated arcs. If
$h/(ax^2)\to j$ finite, we have $j\le3/4$.
Use $q=-1$ and $d=xD$ with (84) divided by
$ax^2$. Its simple root tends to $(1-j)/4>0$.
The $T$ contact is nonzero unless $j=-3$, when
we choose $q=1$ instead and obtain $D\to1/2$.
All $T_*$ contacts are at positive abscissas.
Finally if $h/(ax^2)\to-\infty$ take $q=1$ and
choose $\lambda>0$ by
$4a x\lambda+2b\lambda^3=|h|$.
Then $\lambda\gg x$ in the sense $\lambda/x\to \infty$. Use $d=\lambda D$ and divide by $|h|$.
After a subsequence we obtain
$-1+\alpha D+(1-\alpha)D^3$ with $0\le\alpha\le1$,
again a simple root at $D=1$, with $u\sim x$
and $z-d<0<z+d$. This finishes the exterior tests.

More precisely these tests classify **all** further
time sides which do not start in the strict interior.
Near zero they can use only the negative half of
$T$. Indeed, the cluster-direction argument still
applies with incidental contacts on $T$, since the
only such directions are tangent. On the negative
side every strict exterior position is excluded by
(83) and on the positive side any contact is
excluded by AB5. Thus at most one such side remains.

### Interior time sides in the presence of (82)

A further side on $L_+$ is impossible by (81) with
$(q_1,q_2,d_1,d_2)=(1,3,-1,3)$, $u=\sqrt5-2$.
For $L_-$ take $(1,-1,3,-1)$ and $u=2+\sqrt3$.
Finally for $N$ take short positions on $T,T_*$
at $x\pm x^3 z$, long positions on $N,T_*$,
the first at ordinate $ax^2 v$ with abscissa
$O(x^4)$ and the other at abscissa $2x+O(x^4)$
by midpoint. The remaining midpoint equation in
units of $ax^2$ gives $0=v-4$ at zero, and
perpendicularity divided by $x^4$ again fixes
$z$ linearly. All parameters vary, so T1 applies.
This leaves at most three departing time sides
altogether, a contradiction. $\square$

## 58. Which oblique reflections can occur?

Together with [AB4–7](vertical-center.md)
the preceding results have the following consequence.

**Proposition.** If any two nontrivial initial
intervals of $f$ from the split $m$ are matched by
reflection in a line through $m$, off that line
thereafter, then
$$
                        t/s=\sqrt2-1 .                         \tag{86}
$$
The walk near $m$ has exactly four analytic arms,
traversed once each, with two visits to $m$.
They are the two halves of $T$, the inward part
$N_+$ of $XY=ts$ in physical coordinates, and
one of the two outward arms $N_-$ or $-N_+$,
the minus sign denoting point reflection about $m$.
In particular this center is isolated from all
other repeated centers.

Write $T_{\rm in},T_{\rm out}$ for the smaller and
larger physical widths at the split, respectively.
The possible pairs and reflecting lines are
$$
 \begin{array}{c|c}
    Om & T_{\rm in},N_- \quad\text{or}\quad T_{\rm out},N_+\\
    \text{perpendicular to }Om\text{ at }m
          & T_{\rm out},-N_+ ,
 \end{array}
$$
where $O$ is the center of the conic.

By §§56–57 the line is oblique to the tangent.
If the inward arc $N_+$ occurs, even just in $K$,
AB7 gives the four arms and the scale identity
$r^2=2st$ needed for such a reflection. This is
(86). The table follows directly. In coordinates
of §56, $b=2a^2$ under (86), and the reflection
$(x,y)\mapsto(-y,-x)$ sends $T$ to $N$. Indeed
the equations from AA1 are
$$
       y=a(x^2-y^2)+2axy,\qquad
       x+2axy-a(x^2-y^2)=0 .
$$
The line $x=-y$ in these coordinates is $Om$.
A reflection sending the tangent to the normal
has just the two possible axes in the table.

Suppose $N_+$ absent. If an outer leaf occurs on
the walk then either AB4 excludes all matches
or the initial comparison of AB6 confines every
walk direction to the tangent, impossible for
an oblique line. Thus each time side from zero
is on or exterior to $T$ locally, by the three
interior alternatives.

### Two strict exterior sectors

Use exterior-positive coordinates with horizontal
tangent, and choose horizontal sign so the reflecting
axis directed into the exterior makes angle
$\theta\in(0,\pi/2)$ from the exterior normal
toward the positive tangent. Every pair of limiting
unit directions has nonnegative exterior ordinate.
Their sum is a positive multiple of this axis:
the sum cannot vanish by obliqueness, since two
opposite allowed directions would be horizontal.
Ordering the angles from the exterior normal,
they have the form $\theta-\alpha,\theta+\alpha$
where $0\le\alpha\le\pi/2-\theta$. Thus the
lower-angle arm stays in a strict transverse
exterior sector, with bounded horizontal to
vertical ratio. The shallow pin argument of §23
therefore excludes every strict exterior point
approaching tangentially. Indeed it requires just
such a transverse passage and the two punctured
conic targets. Consequently the higher-angle arm
either uses $T$ throughout a short initial
interval or stays in a strict transverse exterior
sector too. These cases cannot interchange in a
short punctured interval, by continuity.

Consider the latter case. Write the matched
positions in the axis frame as $(\pm w,u)$ with
$u,w>0$ and $w/u$ bounded. If $\liminf w/u>0$
the separated ranges lemma of §35 gives the
two limiting slopes $\pm1/\sqrt3$, forcing the
axis to be normal. If the lower limit is zero,
[R §50](passages.md) applies with
the same minimum modification as in §56. To
spell this out use
$$
             M(d)=\min\{ w:u\ge d\}
$$
on a fixed short initial interval. For $d,M(d)/d$
sufficiently small take any minimizing pin $X$ on
the higher-angle arm. Its ratio in tangent and
exterior coordinates is close to $\gamma=\tan\theta$.
Use $B$ on its arm, $A$ on the opposite arm,
and $Y$ on $T$ with $X+A=B+Y$. The cuts and the
strict signs are those in R §50, using the exterior
height, including the far cut at twice the greatest
preceding exterior height of $A$. All these initial
portions lie in the fixed interval. At $Y=0$,
$B=X+A$ would have axial coordinate greater
and positive width smaller than those of $X$.
The fixed-line conclusion thus applies. It puts
the passage near the minimizer on a line through
a point of negative signed width and positive
axial coordinate. Exactly as in §56, the minimizer
must have $u=d$, is unique by noncrossing, and
gives a local expression $M(d)=ld+c$ with
$l>0,\ c<0$. Its continuation to the positive
zero of this affine function is impossible.

### A reflected copy of the conic

It remains that one arm uses $T$. Its mate is a
transverse analytic arc $M$, the line reflection
of this conic. There must be another exterior
time side $E$, since the two halves of $T$ and
this arc account for at most three sides and at
least four are required. Here again the tangential
exclusion makes each side transverse or on $T$.
Write $k_1$ for the slope of $M$, abscissa per
unit exterior height. By the last two tests of
§23 the other exterior limiting slopes can only
be $k_1$ or, when $k_1^2=1/3$, its negative.
Those tests require only the limiting ray on $M$
with its height crossings, the punctured conic
targets, and the shallow exterior exclusion
already proved. In the endpoint case $k_1=0$,
a whole additional ray in a tangent limit can
also be obtained just from an initial time side
with the additional limiting slope. The cluster
interval of slopes of $E$ is connected, so it
has a single slope.

It cannot have the slope of $M$, by §38. In that
argument $M$ is the Lipschitz graph, $E$ is the
second arm, and we use the proof from (30) and
“what happens off both graphs” onward. The
single-direction hypothesis there was used to
supply the second arm. For those two given arms
of equal direction the proof is unchanged.

For distinct slopes let $k=1/\sqrt3,\ l=2k$,
and $k_1=\sigma k$ with $\sigma=\pm1$. Write
$M$ at exterior height $v$ as
$$
                  x=\sigma k v+D v^2+O(v^3).
$$
Its unsigned curvature gives $|D|=a l^3$, since
$M$ is an isometric copy of $T$. Use the first
displacement of (37) from §29 from $M$ to $E$
and back, with W on the target arm each time.
These two uses need just the respective limiting
rays of the two arms and the genuine punctured
sides of $T$, as in AA5. Specifically for every
such point $X$ the first displacement is
$$
             X\longmapsto X+B_{-\sigma}(|X|),
 \qquad B_{\nu}(r)=(\nu r+O(r^3),-a r^2+O(r^3)).
$$
This point must lie on $E$ and the analogous
second displacement from it on $M$. Its new
ordinate is $v'=v-a l^2v^2+O(v^3)$ and abscissa
$-\sigma k v'+(D/2-\sigma k a l^2)(v')^2+O((v')^3)$,
using $|X|=lv+\sigma k D v^2/l+O(v^3)$.
The second displacement therefore requires
$$
                 D=D/4+\sigma k a l^2/2,
               \qquad D=\sigma a l^3/3,
$$
contrary to the curvature. This completes the
proof of the proposition. $\square$

## 59. A width test before the first axis contact

Use one cap as in §51 with first ordinary axis contact
$(0,U)$ on the matched passage. In physical coordinates
let $I=[a,b], J=[c,d]$ be the two axial traversals
containing the tracks, allowing singletons, so
$$
           0\in I,\qquad b<r<c,\qquad 2s\in J,
       \qquad 2Y\in I+J
$$
on the match starting at width $t$. As in
[R §45](passages.md) use the two formal
initial conic legs only for the height bound.
No strict complementary anchor, graph, monotonicity,
or continuation of the matched passage on $T$
is required. These interval assumptions follow from
§§1,3,10: the comb tracks from the seam positions
on the axis give the sum condition, and neither
can reach the vertex, since that would supply a
normal ray on the walk. The case $U=r$ is excluded
by Steps, “A repeated contact at the vertex of the
cap”. Indeed the incoming passage traverses the
vertex, and both terminal visits are different
from this through visit. If one coincided with
it, that arm would run on the conic. Its reflected
mate would repeat a piece of the same through
passage at a different time.

**Width bound.** For $U\ne r$ one has
$$
 \begin{array}{ll}
       U>r:\quad & s+2t\le (r+c)/2,\qquad
                         t/s\le1/\sqrt{17},\\
       U<r:\quad & s-2t\ge (r+b)/2,\qquad
                         t/s\le(8-\sqrt{13})/17 .
 \end{array}                                                    \tag{87}
$$
Thus no exceptional split (86) is possible in these
comparisons. In particular this excludes every
simultaneous reflected arrival of §58 at such a
source, also if $c=2s$.

Indeed throughout the match
$$
                   (r+b)/2\le Y\le(r+c)/2 .
$$
For a nontrivial interval this follows on its
respective side by R (45), since $2Y-r$ starts
at $r$ on the formal passage and cannot pass
through the interior of that interval. The test
in R only needs the vertex, the two reflected
arcs and the relevant vertical traversal. For
$I$ a singleton the lower bound follows from
$2Y\ge b+c$, and for $J$ a singleton the upper
one follows from $2Y\le b+c$. In particular
$r/2\le Y\le s+r/2$.

Use the scalar
$$
            W_\epsilon= \epsilon(Y-L(X))-2X,
            \qquad \epsilon=\operatorname{sgn}(U-r).
$$
It starts strictly negative at the seam and is
strictly positive at the axis. If the corresponding
height inequality in (87) fails then **every** zero
has $0<X<t$. This uses strict increase of
$L(X)+2X$ and decrease of $L(X)-2X$ for $X>0$.

### A sign change is impossible at these widths

Here is why an interval of zeros of the scalar
causes no difficulty. On a compact inner time
interval with opposite end signs, take independent
times on the right and left copies for $P,C$
respectively, parametrizing them by the same
variable in the match. Here the letters $A,B,P,C$
are reassigned in geometric order. Use the residual
(32) of [Steps](one-axis.md), “Two adjacent
contacts on a rectangular hyperbola”. Explicitly,
with $P-C=(u,v)$ and $u>|v|$, the unique solution
of midpoint on the two lower conic windows, when
present, is given by
$$
 B-A=(u,v),\qquad A+B=\lambda(v,u),\qquad
 \lambda=\sqrt{1+4r^2/(u^2-v^2)} .
$$
The elimination is regular by the strictly different
tangents. The residual
$|P+C-\lambda(v,u)|^2-4(u^2+v^2)$ equals
$4(|C-A|^2-|B-A|^2)$.
At a diagonal zero of
$W_\epsilon$ we have a square with $A=T(-X)$,
$B=T(X)$, $0<X<t$. The two lower contacts are
genuinely crossed locally by §20. To see this
at any specified inner point, take a single late
fixed stage whose contiguous projection on $T$
brackets that point, from the $C$ slot of the
original cap. Trim around it away from the finitely
many gates. At a gate itself the free patch agrees
locally with the conic, and first exit suffices.
Both opposite positions are strictly off $T$. These conditions
hold with slack on small ordinary time rectangles
at each such parameter.

The residual has at most one strict sign throughout
such a rectangle. In fact there is no open rectangle
of zeros by Steps (32)–(33). If both signs occurred,
one of the variables could be held fixed while
the other attains both signs, by testing cross
products of open intervals of the two signs. The
regular elimination of midpoint gives odd degree
with this pin fixed. Indeed choose the two genuine
conic windows first, then shorten the rectangle
so both outputs have slack inside them throughout.
The bracketing ends allow straightening in their
conic parameters before elimination. Vary the pin
a little on a short genuine first-exit passage,
retaining the signs and all margins. N §§1–2
force a positive connected family spanning this
pin passage. This is impossible by the two-contact
argument of §56: use a single genuine crossing
about each of $A,B$, and W only at the remaining
slot. At a late fixed stage only that slot can
carry a gate, so it is fixed on a connected family.
Its opposite is on the conic so cannot move on
the gate line. The other opposite pair has
a conic member too, excluding a length motion,
and the opposite of each conic contact stays
off that conic, excluding a principal motion.
Only the algebraic claim after (32) is used here.
In particular none of the transversality or
continuation assumptions at (34) are needed.

On the diagonal (32) is $4((Y-L(X))^2-4X^2)$,
so its local sign is that of $W_\epsilon$ near
each such zero. These local choices agree on
overlaps about a zero, by absence of an open
rectangle of zeros. Thus the strict sign rule
off the zeros extends to a locally constant sign
on the interval, a contradiction. This proves
the height inequalities. Substituting $b\ge0$,
$c\le2s$ and $r^2=s^2-t^2$ gives the stated
numerical bounds. $\square$

## 60. The independent changes at the interior branches

For clarity, here is how to use
[AB4,6,7](vertical-center.md) with the
**whole one-axis** comparison relation. Take a
split with a comparison to the first ordinary
zero. In AB7 the exceptional ratio is excluded by
§59. In AB4 and AB7 call both visits at $m$
specified. In AB6 call just its paired visit $i$
specified. The following are the local inputs.

* No straight ray on the walk issues from $m$.
  Each specified visit is isolated among the
  repeated times of the walk. Both time sides
  there follow analytic nonlinear germs, neither
  of which can be matched to any other time side
  from $m$ by line reflection through $m$.
* In AB4 and AB7 the only visits are the two
  specified ones. In AB6 no component of $\Sigma$
  through a nontotal long pair meets $E^2$.

In particular any nontrivial aligned reflected
motion from a short pair containing a specified
visit is impossible. Indeed an analytic germ
there is strictly off the axis immediately,
after shortening. Thus even in a match with
arbitrarily many zero widths the initial piece
would give the excluded line reflection.

Start with signs satisfying the same-center
conditions. At $m$ prescribe the desired continuous
change on the outgoing source tuples, including
cyclic translates. There is just one geometric
choice of incoming support by AA2. With this
support and $m$ fixed, §51 gives one comparison
up to the upper time and the cyclic shifts,
allowing interpolation of the long pair at the
ordinary end. Use the closure of the candidate
upper times as in §53. In particular, to agree
with already assigned signs at the ordinary end,
the required change is continuous on this closure.

In AB4 and AB7, if a change at an attached pair
is required, first reverse all nonfull signs in
this fiber. This set is clopen globally: the
center is isolated among repeated positions, and
at this center any nonfull state uses at least
two of its finitely many visits. Apply §53 to
the remaining prescription. In AB6 apply §53
directly, restricting its reversal to states
whose short pair contains $i$. For this last
change the long restriction avoids $E^2$ and
the short times at a nontotal state are different.
Any sufficiently nearby nontotal state must
therefore still use $i$ and have this very center.
This proves openness; closedness follows from
the compact restrictions. The other §53 changes
are clopen by isolation of the nonfull fiber.
All changes are cyclically invariant and miss
the full gaps.

Here is the check on incident comparisons.
Work with $D(H)$ of Steps, “Patching signs between
centers”, so that the adjustment of an end in its
component is harmless. Every change is constant
on each component by clopenness.

1. A link inside $\mathcal D$, a single assignment
   or G alternative 2 needs only that constancy.
   In the remaining case, a reduction at a supported
   collision with more than one component requires
   a straight ray at its center. Indeed the supported
   tracks reach the collision from a positive
   alignment, or there is the supported cap of §3.
   This cannot have center $m$. At another center
   it reaches this fiber at most on full-gap circles,
   by the component observation in Steps.
2. Between two aligned reflected degeneracies
   centered at $m$, the long times interpolate
   in $\Sigma$, staying nontotal. The two short
   time projections are constant if either end
   involves a specified short visit, by the
   analytic-germ observation above and the monotone
   matching. Thus the changes at the two ends
   agree. The same argument prevents such an end
   from being compared to an aligned end at another
   center or reached along a gap from a different
   cap. This uses the matched intervals themselves,
   without assuming isolated zeros of width.
3. A nonzero reflected cap centered here is off
   its alignment axis. With an intervening zero
   its comparison to that first zero is exactly
   one of the prescribed comparisons. Two such
   caps at this same center in a single link give
   the same tuple. Indeed AA2 needs only the §20
   data on a competing cap. Thus they use the same
   conic, frame and split. The slots agree by
   the common directed alignment and orientation
   at the two positive marks. Both long times
   are fixed by injectivity on the comb tracks
   of §1. The incoming short time and the time
   at $m'$ are fixed by the common incoming arc.
   At $m'$ the other aligned time is unique by
   the monotone matching on the aligned continuum
   with both terminal extensions of §3, also if
   both reflected projections are constant. This
   is the remaining short time at the split. All
   four times are distinct, so the gaps agree
   too. For caps at different centers with no
   intervening zero use the separate two-cap
   reduction of §§13–19 and Steps.

This check is for a single axis in the network,
allowing arbitrary directions between different
links. It makes no assertion about a passage
switching axes within a link.

Only finitely many of these sources require a
change for any initial continuous signs satisfying
the same-center comparisons. To see this, at the
first zero choose the two supported ordinates by
changing $0,2s$ monotonically in the same direction
to sum to $2U$. This is possible in $I,J$, with
each change at most $2|U-s|$. It does not change
the target sign: interpolate the long times
inside $\Sigma_U$ from the given choice, since
$b<U<c$ by §59. On a sequence of distinct sources
§54 makes both short motions tend to zero in
time, and gives $t,|U-s|\to0$. In the two comb
tracks the paths to the chosen long positions
also have vanishing image diameter, hence vanishing
time diameter by absence of pauses. The lower one
uses the tooth followed by a vertical segment.
These lifts compute the actual gaps by §3: the
two supported time projections are intervals,
so replacing a motion by the simple path in its
track adds no turn. Thus the cyclic data at the
two ends converge together, precluding a sign
discrepancy. The finitely many required changes
do not affect one another's target signs by 2.

## Supplementary references

A dagger marks a citation to a separate working note omitted from this collection. The titles below identify the arguments cited in the text.

- <a id="ref-conic-traversal"></a>A traversal of a nonlinear conic and a second analytic arm
- <a id="ref-diagonal-passage"></a>A line at forty-five degrees in every reflected passage
- <a id="ref-row-square"></a>A horizontal interval at the square level
- <a id="ref-broken-vertical"></a>A reversal with a broken vertical traversal
- <a id="ref-horizontal-reversal"></a>The reversal test with a horizontal departure
- <a id="ref-favorable"></a>A half-height crossing with one monotone quadratic
- <a id="ref-height-lens"></a>Reflected passages with monotone height
- <a id="ref-conic-reversal"></a>A vertical and a horizontal slot cannot launch the exceptional conic
- <a id="ref-mirror-turn"></a>A constraint on reversals along reflected passages
- <a id="ref-right-angle"></a>An empty quadrant beside a right angle
