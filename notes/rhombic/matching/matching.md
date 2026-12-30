# Matched excursions of the limiting walk

[Weak rhombic Big Peg](../README.md) · Matched excursions · Research draft

Let Jordan curves enclosing a fixed open disk converge in Hausdorff
distance to a compact locally connected set $K$. Suppose the supremal
areas of their inscribed rhombi tend to zero. Use the limiting walk
$f$ of [C, Appendix W](../compact/compact.md) with the generic choices
in [S, Appendix G](../compact/straight-traversals.md).

**Theorem.** There are no matched excursions on $f$. In other words,
after any translation, one cannot have two passages
$$
 z,\ -z,\qquad z:[0,1]\longrightarrow K,\qquad
 z(0)=z(1)=0,\qquad z(t)\ne0\quad(0<t<1).
$$
The passages can be reparametrized monotonically, in either direction.
No simplicity or length hypothesis on them is needed.

The first step is a local result about **any** two passages available
with their negatives. It puts each excursion in a quadrant. We then
analyze a straight radius at the vertex, and finally the angular
behavior at the two ends. The estimates for oscillating angles are
grouped in [Sectors](sectors.md).

## Conventions

Use C §1 throughout, writing W and G for the two appendices above.
We also use [EP](../compact/exceptional-positions.md) and the
[continuation lemmas](../compact/continuation.md), denoted by T.
Here are the conventions for applying these results.

* A patch is an open time interval mapped homeomorphically onto a
  free Lipschitz graph arc in $K$. Every open time interval contains
  such a patch. When using several copies we take patches
  simultaneously by successive restriction. Two disjoint time
  intervals cannot retrace a nontrivial arc. In particular passages
  on a line or one branch of a hyperbola are injective. We use also
  the stronger uniqueness for a straight traversal in S.
* A support is a line or a nonlinear rectangular hyperbola. Listed
  supports carry traced intervals. They are countable, and include
  every support carrying a geometric interval in $K$, by C Theorems
  4–5. In the interior of any straight interval, except at finitely
  many positions, $K$ is locally the line and there are genuine
  crossings. On any free graph arc we obtain genuine crossings by
  trimming in the graph coordinate.
* The first limit is in the actual curve index at a fixed cut stage.
  Each of the finitely many artificial joins shrinks to a gate.
  In limits of continua of roots we retain the component records
  of EP III §3 on the full parameter circle as in C §1. Thus on
  **every** subcontinuum each slot has image a chain of a bounded
  number of traces with junctions in a fixed finite list. This holds
  also over a restricted parameter box. In the second limit the stages
  tend to infinity and the parametrizations tend uniformly to $f$,
  with the first-limit errors tending to zero. Keep the ordinary
  parameters, dropping the records only at this step. Inside a patch
  a time can be selected by a transverse hit giving the exact
  position in the first limit. On several prescribed visits use
  these hits in order.
* A root of positive area in the first limit uses a gate. Here and
  below we mean a limit of actual roots, taking first the unperturbed
  continua at each actual index if regularization was used. On a
  continuum of such roots apply G with opposite pairs $A,P$ and
  $B,C$. It either has constant plane tuple, lies in one principal
  assignment, or uses mirrors with a common directed direction of
  $AP$ and attached mixed assignments or fans. We call the last
  alternative a network. A nonconstant part away from the common
  direction uses an attached assignment. In restricting to a small
  neighborhood we use boundary bumping, taking the boundary in plane
  coordinates when motion of the plane tuple is needed. On a
  nonconstant one-gate principal piece the three other slots move.
  All lines and conics in G are listed.

All counts are modulo two. When using the countable exclusions of G
for additional pins, impose them on the indicated patches. For
additional exclusions on the gates themselves use the order of choices
in C §1. One can impose countably many residual product conditions on
the whole list.

## I. A quadrant from the two copies

**Angular comparison.** Suppose $z,v$ and their negatives are
passages of $f$, and $v$ misses zero. If $w\ne0$ at an interior visit
on $z$ and $w\cdot v$ has strictly opposite end signs, then locally
at that visit $z$ is on a line or a rectangular hyperbola centered at
zero.

### 1. A square and an interpolation

Restrict $z$ to a small compact interval $I$ about the visit, of
angular spread less than $\pi/8$. Use the stage copies of
$(A,P,B,C)=(z(a),-z(b),v(s),-v(t))$. Put $D=A-P$, $d=A+P$ and use
the tests of C §3
$$
 D\cdot(2B-d),\qquad D\cdot(2C-d),\qquad R=\det(D,B+C-d).
 \tag{1}
$$
The first two have strict opposite end signs in $s,t$ respectively,
and both diagonals are bounded away from zero at joint roots. These
facts persist under the interpolations below since $d$ is small.

Choose $p<q$ in $I$ on simultaneous patches, $x=z(p),y=z(q)$ distinct,
with $\pm x,\pm y$ off all gates and
$$
 |x-g|\ne|-y-g|,\qquad |y-g|\ne|-x-g|
$$
for every gate $g$. These are residual choices by the circle
exclusion in G. Trim to exact first-limit hits. At both corners
$(p,q),(q,p)$ of the $(a,b)$ square there is then no joint root at
late indices of any sufficiently late stage. Indeed even a limiting
gate is impossible. Count the degree of the first two tests on
$R>0$ at these corners.

We record three rules, with their justifications, for the use of
C §§3b–3c in the presence of lines.

1. **Different counts give a crossing.** If they differ arbitrarily
   late at a fixed stage, there is a first-limit continuum of positive
   roots meeting both the union of the sides $a=p,b=p$ and the union
   $a=q,b=q$. Regularize (1) on the box. Its one-manifold has an
   odd number of ends on each union and no other ends. Pass to the
   limits described above. The two long slots $A,P$ cannot both be
   constant, by the endpoint positions for opposite sides and the
   gate exclusions for adjacent sides.
2. **A missing corner gives different counts.** If there is no joint
   root on the walk at $(p,q)$, the counts differ at every sufficiently
   late stage. Indeed the total count is odd and simultaneous
   interchange and negation of the two pairs negates $R$, exchanging
   the first two tests up to signs. This calculation on the walk
   persists by boundary clearance. Here the generic inequalities are
   unnecessary.
3. **Incompatible patches force a crossing.** Fix generic $x$ as
   above and a small closed interval $J$ in the second patch. Suppose
   that for $A=x,P\in-z(J)$ and also with both signs reversed there
   is no principal assignment on listed supports and no reflection
   between these positions in a listed line. If $x$ is on a straight
   patch, require also that $-z(J)$ miss its line. Make these
   exclusions on a slight enlargement of $J$. Then the counts cannot
   agree for both of two different eligible $q_0,q_1$ in $J$ at all
   sufficiently late stages.

Here are the details for rule 3. At fixed $x$ on the walk, no
continuum of roots spanning $[q_0,q_1]$ is possible. With $P$ fixed,
motion would give a listed line reflecting $A$ to $P$. With $B$ or
$C$ fixed it would give an arc of a circle centered at $x$, excluded
generically. Thus all three other slots move on every nonconstant
piece. G §2 gives a principal assignment. Indeed one can restrict
successively by boundary bumping to smaller continua with each
moving slot on a free patch, since each moving image contains one.
This is all that the two-rectangle argument there needs, using the
last exclusion for a straight gate. Also no first-limit continuum
can continue $A$ from $x$ to the boundary of a small ball while
$P$ stays on the enlarged patch. At $x$ both principal and mirror
possibilities in G are excluded. The same holds after negation.

Now interpolate the two corners as in C §3c, varying $q$ in
$[q_0,q_1]$ and interpolating linearly in $\lambda$ after the
interchange and negation. Agreement would give odd three-test
degree in $(\lambda,s,t)$ on each $q$ face. By the first exclusion
separate all walk roots over the two $q$ ends by a clopen partition
and use a relative open neighborhood of the first part with closure
missing the second and boundary clear of roots. In this neighborhood
both $\lambda$ faces contribute zero. Indeed move the pin to the
boundary of a small ball as in C §3c, choosing the radius at the fixed
stage to preserve both $q$-end gate exclusions. Nonzero degree would
give the forbidden first-limit continuum. Thus only one $q$ face
contributes, contradicting even boundary degree.

### 2. Finding support intervals

We claim every open subinterval of $I$ has a simultaneous patch on
a line or a centered hyperbola.

First, on a patch without straight subarcs one can shrink so there
is no correspondence between nontrivial subintervals
$$
                 -z(b)=R_L z(a),\qquad b=b(a)\text{ increasing},
 \tag{2}
$$
where $R_L$ denotes reflection in a line. The subintervals may
overlap. At each visit use the middle direction $\psi$ of the closed
interval of limiting local forward chords as in G §2a. Their angular
width is uniformly less than $\pi$ on a Lipschitz patch. The endpoints
are semicontinuous in their respective senses, so $\psi$ is continuous
at a residual set of points. Under (2) the middle directions are
transported by the linear part of $-R_L$, reflection in the direction
of $z(a)+z(b)$. At a continuity point with $\psi$ nonradial, arbitrarily
local correspondences are thus impossible. If all continuity points
are radial, shrink about one so that the radius is strictly monotone,
using the chord margin. On any correspondence choose paired continuity
points off the normal through zero, using density and absence of
straight subintervals. The linear reflection already pairs their
radial directions, so the translation along the normal must vanish.
Equal radii would give identical times, fixing an arc in a line.

Suppose the claim fails on a patch. Shrink as above, taking either
a patch without hyperbola intervals or one on a noncentral hyperbola
disjoint from its negative, and either a circular arc or a patch
without circular intervals. Use both $p,q$ on this patch. Trim the
stage copies between the last hit at $p$ before the first hit at $q$
and that hit, within the free graph neighborhood. Thus first-limit
positions stay between the two cuts. With two $q$'s use the first
hit at $q_0$ on the passage trimmed for $q_1>q_0$.

Rule 1 is impossible. A principal assignment would place a moving
long slot on a hyperbola and the other on that same hyperbola.
For the same reason a network has the common direction $e$ of
$A-P$ throughout, localizing any contrary motion to a one-gate
piece of an attachment. The offset $(A+P)\cdot e$ is constant.
A short gate fixes it. At a long gate the other long slot lies on
a line parallel to $e$ and hence allows a compact nowhere dense set
of offsets. Take the finite union. Thus a fixed line reflects $A$
to $P$, giving a homeomorphism of nontrivial graph intervals.
It must be decreasing in the signed-back parameters by (2). Meeting
adjacent required sides then forces an interchanged corner. For
opposite sides, one projection covers the full arc and equal arclength
forces the other to do so too, with the same contradiction.

If the patch is not circular centered at zero, rule 3 now gives a
contradiction. Generic $x$ excludes principal assignments by the
support choices. By G §2a the images of $x$ in listed reflections
are nowhere dense on the opposite arc. The exception there needs
both patches on the same circle. Apply this also with reversed signs
and choose $J$ afterwards.

On a circle centered at zero, for fixed $x$ the line of $B,C$ at a
walk root is a diameter line with angle strictly varying with $y$.
Avoid the countably many angles of endpoints, local extrema and
exceptional times of W §7 on the $v$ copies. Require genuine passages
at the circular contacts, available on open dense subintervals.
Now a walk root would give a genuine positive root by G §2a.
Hold $C$ at its limiting position, solve midpoint with the two
independent circular tangents and use a short genuine angular
crossing at $B$ for perpendicularity. Indeed after solving midpoint
the last test is a nonzero factor times $\det(B,C)$. Thus rule 2
contradicts the impossibility of rule 1, proving the claim.

### 3. Extending a support interval

Take an incoming support interval ending at a first departure
$w=z(r)$ interior to $I$, reversing if necessary. Choose $p<r$ on
the interval and $q>r$ arbitrarily near $r$ in simultaneous patches
off its support.

**A centered hyperbola $H$.** Choose $p$ so that the radius is
strictly monotone on $[p,r]$, and the second patches, by §2, on
lines or centered hyperbolas. Shrink the first patch and take the
second patches so close to $r$ that the radii are separated. Rule 3
applies. Indeed a generic $x$ requires $H$ for both long slots in a
principal assignment. A listed reflection pairing it to a position
on a second patch would have to send $H$ to its signed support, by
finite intersection and countability. This would preserve zero and
the radius.

Suppose rule 1 holds for a sequence $q\to r$ at arbitrarily late
stages. By symmetries take the first witness with $A=x$. A single
principal assignment is impossible by the second witness. While
$A$ is in a small closed patch about $x$ the common network direction
holds. A contrary part would have an attached assignment using $H$
for $A$, whether moving or gated there. This must be mixed, attaching
with $B$ or $C$ at zero, impossible throughout the box. On each
connected part in the patch the offset is constant as in §2.
With $P$ gated the possible positions of $A$ are finite, and with
$A$ gated any line through that gate meets $K$ in no interval by
generic avoidance of listed lines.

The component from the first witness must reach the patch boundary.
Otherwise the family stays there, reflecting a subarc of $H$ to the
free patch of $-y$ at the second witness, impossible as above.
Take a second limit of these components and the fixed reflections.
Both long slots move on the signed copies of $[p,r]$. Reflection
between hyperbola arcs preserves the center, and strict radial
monotonicity gives $A=-P$ throughout. This confines a moving arc to
a normal line, impossible.

**A horizontal line at height $d_0\ne0$.** Write $w=(u,d_0)$.
Shorten the incoming interval so every position before $r$ is free
and genuine on both copies. Measure angles from $w$, with incoming
angles negative. On $v$ measure from a perpendicular to $w$ in the
same sense, trimming to a crossing from $-\delta$ to $\delta$ with
interior angles strictly between them. Use a small enough range that
negative angles correspond to the incoming interval. The strict
margins for (1) still hold on a smaller neighborhood of $r$.

At every negative angle $v$ is locally horizontal. Indeed for the
corresponding $V,Z$ with $V\cdot Z=0$ we have $V_x\ne0$. Near
$B=V,C=-V$ the genuine horizontal contacts at $Z,-Z$ solve horizontal
midpoint and perpendicularity with independent columns since
$B_x-C_x\ne0$. Any local height variation of $v$ gives a short
genuine height crossing near $V$ by S §1. Fix $C$ at the negative of
a corresponding position. Vertical midpoint has opposite end signs
on this crossing, giving a genuine positive root. Hence the initial
negative part is a horizontal traversal at some height $h\ne0$
reaching angle zero, so $u\ne0$ as well. A later negative component
would have both ends at angle zero, impossible by injectivity on
one line. Decrease $\delta$ and trim again about this transition
so the open negative part is free on both copies.

Take $x=(a,d_0)$ near $w$. When $A=x$ and $P=-z(b)$ with $p\le b\le r$,
the direction of $A-P$ is strictly on the incoming side. The angles of
$B,-C$ at a root bracket its perpendicular, by (1), so one of them is
free at height $h$ and midpoint puts both at that height.
At $b=r$ their abscissas are
$$
       \frac{a-u}{2}-\frac{2d_0 h}{a+u},\qquad
       \frac{u-a}{2}-\frac{2d_0 h}{a+u}.
$$
Both are nonconstant analytic functions of $a$. Choose $a$ so that
both positions and their negatives, when in $K$, are free horizontal.
The excluded sets are nowhere dense on each line by closedness of
$K$ and C Theorem 5. Thus by compactness all roots at $A=x$ for
$b$ close to $r$ on either side have $B,C$ free horizontal, forcing
$P$ at height $-d_0$. Use the same choice after interchange and
negation. A nearby $q$ off the horizontal now gives rule 2.

At a limiting first witness of rule 1 at least three positions are
free horizontal. Before $r$ use the two long positions and one short
one, and near or beyond $r$ use $x$ and both short positions. Thus
on sufficiently late first-limit families near this witness **all**
four heights are fixed, by midpoint. Localize a nonconstant piece
there. In a network, attached principal motion off the common
direction is excluded by three moving slots on parallel lines.
At fixed direction the four heights, distinct in each opposite
pair, fix both separations. The finite gates then allow only
finitely many tuples. Hence the entire family has one parallel
assignment with those four heights, contradicting the $q$ witness.

**Radial lines.** By the preceding cases it remains to treat
radial patches dense in $I$. Use angle zero along the incoming ray.
Choose $|x|\ne |w|$ and a second radial patch of angle $\beta\ne0$
so that on $[r,q]$ the radius stays separated from $|x|$ and
$-\beta$ does not occur. Indeed use a small first record of absolute
angle. Its opposite is missed with positive margin, so nearby
times work. Rule 3 applies, since a reflection mapping between
the two lines fixes their intersection and hence the radius.
Each other listed reflection costs at most one choice of $x$.
In a principal assignment the two long positions cannot run on
these two lines, neither parallel nor perpendicular. For precision,
choose generic $x$ off other supports and the second patch on its
ray. A principal assignment through $x$ could intersect that patch
in isolated points. In the first use in rule 3 the opposite slot
moves and must use its own line. In the second use, restrict both
slots to the specified free rays. On a nonconstant one-gate principal
piece each long slot uses its own line whether moving or gated.
Thus only the common direction is possible. It is strictly between
the rays, and a gate on any slot fixes the offset, so any movement
reflects the rays in one fixed line, impossible by radial separation.

Choose both endpoints generic on their respective lines. In rule 1
a single principal assignment is excluded by the two witnesses.
Let the common directions $e_j$ of $A-P$ in the networks tend to
angle $\omega$ in the small sector. We use two observations.

* On a free radial patch transverse to $e_j$ the direction is
  exactly $e_j$. A contrary part would use a mixed or fan attachment,
  whose lines have directions $0,\pi/4,\pi/2$ modulo $\pi/2$ relative
  to $e_j$, impossible in our sector. Use the gated or moving line
  as above.
* When both long slots are on such patches their radii agree and
  $e_j$ bisects their angles after signing back. Localize a component
  varying the long pair by taking a sufficiently small boundary in
  that pair, possible by rule 1. The offset is fixed by the gates.
  The two ray lines are distinct by transversality and the direction
  of $A-P$. The resulting reflection preserves zero.

Use the $p$ witness if $\omega\ne0$ and the $q$ witness otherwise.
In the second limit denote this signed-back long slot by $U$, the
other by $V$. Near this witness time for $U$ we have $U+V$ directed
at $\omega$ by the first observation. The transverse projection
of $U$ varies strictly with its time and is opposite that of $V$.
If the $U$ time is constant, the other witness forces an interchanged
corner, impossible by the second observation and unequal radii.
Otherwise take a nontrivial crossing in the $U$ time arbitrarily
near the witness. The $V$ time varies, hence meets a radial patch,
transverse by the projection equation. The second observation applies
at approximating tuples. For $\omega\ne0$ it gives a $V$ off the
initial ray of radius arbitrarily near $|x|$, and for $\omega=0$
it gives angle $-\beta$. Both are impossible.

This excludes every departure and proves the angular comparison.

### 4. The quadrant

On an excursion lift the angle continuously. If its range is wider
than $\pi/2$, take $c$ strictly between the infimum and the supremum
minus $\pi/2$, allowing infinite bounds. Each visit below $c$ has a
compact subpassage of the excursion crossing its perpendicular.
On every component below $c$ the local supports therefore agree by
overlap. A radial line would give constant angle, impossible since
at least one end is at angle $c$. Every other possible support stays
away from zero and meets each ray at most once. Both ends are then
interior and at the same position, contradicting injectivity.
Thus the excursion lies in a closed quadrant.

## II. Two short arms

Write $F=z([0,1])$ and choose a closed quadrant $Q$ containing it.
The two arms start at zero, the second taken in reverse time. They
are disjoint in time except for the identification of their origins.
The following form of the comparison in C §4 will be useful several
times.

### 1. Choosing the long passages

Take unit directions $p,q\in Q$ with angle $\theta$ between them.
Use coordinates $(x,y)$ on their bisector and its perpendicular,
with either choice of sign for $y$. Write $\ell$ for the sum of
the two quadrant coordinates. Put
$$
 W(X)=\operatorname{dir}\big(p(X\cdot q)+q(X\cdot p)\big),\qquad
 U(X)=x^k y,\qquad k=\tan^2(\theta/2).
$$
Here $\operatorname{dir}$ denotes normalization. For $p=q$ use
$W=p$, $U=y$ everywhere. Otherwise $W$ has direction $(x,-ky)$.
In either case $U$ is a first integral.

Suppose $F$ has a position with $U>0$. Choose such a time on a
patch. Choose $\tau>0$ well below its value and $\delta>0$ so small
that $\delta\ell<\tau/2$ on $F$. Write $H=U+\delta\ell$. Use as $Z$
the closed passage about the chosen time cut off at $H=\tau$ on
each side, with $H>\tau$ in between. All directions on it are
strictly above the bisector with uniform slack. Close $Z$ by the
two radial segments, on which $H\le\tau$. The winding parity is odd
somewhere with $U>\tau$ since the free visit changes it by one.
The odd region is inside $Q$ even if that visit is on its edge.

As in C §4b follow $W$ forward to the unbounded component and backward
until outside $Q$, keeping $U$ constant while in $Q$. The trajectory
cannot hit the closing segments. Sliding disks backwards along it
on the two parts gives contacts $V_0,V_1$ on $Z$ with open disks
of opposite winding parities missing the closed path, with
$$
                 N_i\cdot W(V_i)<0,
$$
where $N_i$ points from disk center to contact. These contacts are
distinct since otherwise the open disks would meet in the direction
$W(V_i)$. Use for $Y$ the portion of $Z$ between the selected visits,
with either orientation. On the compact portion of $Q$ used here
$DH\cdot W=\delta\ell(W)>0$.

### 2. The degree at a short pin

Use $A=-Y,\ P=Z$ and two short positions $B,C$ in $Q$. Use a
passage of $B$ from zero to a small nonzero point $B_*$, with all
nonzero directions sufficiently close to $p$. Fix $C$ much smaller
and nonzero with direction sufficiently close to $q$. The tests
$$
              Z-Y=B+C,\qquad (Y+Z)\cdot(B-C)=0                  \tag{3}
$$
have odd degree in the three parameters of $Y,Z,B$.

Indeed deform $B+C$ linearly to $\epsilon n(Y)$ with weight $\lambda$,
where $n$ is a continuous unit field sufficiently close to $W$,
strictly inside $Q$ with uniform margin $\nu>0$. Choose the small
$B$ passage first, then $\epsilon>0$ small, then $C$. On vector
roots
$$
 (Y+Z)\cdot B\ge (1-\lambda)|B|^2+\lambda\epsilon\nu |B|
$$
and likewise for $C$. Thus the scalar end signs in $B$ are strict.
At simultaneous roots both short positions are nonzero. Their equal
projections on $Y+Z$ give $B+C$ in direction
$W(Y+Z)$ up to an arbitrarily small error, by the defining formula
with their actual directions. At $p=q$ use the directions of the
summands directly. Thus the displacement is nonzero, small and
directed near $W(Y)$. It increases $H$ strictly, excluding both $Z$
ends, and at either $Y$ end it would put $Z$ in the open disk.
After deformation replace the scalar test by the affine parameter
test with the same end signs and eliminate it. Close $Z$ as above,
with no new roots by increase of $H$. The degree is now the difference
of the two winding parities as in C §4c.

These conclusions persist on the stage paths, uniformly for $C$
in a fixed compact subset of the indicated punctured range. If
$B,C$ stay distinct at roots, the degree over a whole such passage
of $C$ supplies a first-limit continuum spanning the passage.
Otherwise separate the two end sets by a clopen partition of the
limiting roots with records and apply degree invariance in the part
containing the initial end, as in C §5. We can use different stages
for the two pairs of slots, or a genuine straight traversal for $B$.
The estimates only need the indicated positions in the limits.

### 3. One geometric ray forces the two axes

**Ray lemma.** If $K$ contains a segment from zero with direction
$p\in Q$, the two arms of $F$ start on the boundary rays of $Q$,
one on $p$.

Use a short genuine $B$ interval on $p$, free except possibly at
zero by C Theorem 5. An arm either starts on that ray or stays off
it on one side, by connectedness in a punctured ball. Consider an
off-ray arm, measuring angles from $p$ toward it. Take $q$ at the
upper limiting angle $\theta$ of this arm. Then $F$ has positions
strictly above the bisector, even for $\theta=0$. Use §§1–2.
For any compact subpassage $C$ of this arm sufficiently small and
in a sufficiently narrow angular window about $q$, its **entire
image lies on one line**. Its direction is parallel or perpendicular
to $p$, or is the reflection of $p$ about a direction strictly above
the bisector by a fixed margin and at most $\pi/2$.

To prove this apply G to the spanning continuum in §2. Both diagonals
are bounded below in this test and squares are excluded by smallness.
The direction $e=\operatorname{dir}(P-A)$ lies strictly above the
bisector with uniform slack. Also $e\cdot p>0$ with slack for this
test by $(Y+Z)\cdot B\ge |B|^2$ and exclusion of $B=0$. The gates
needed are only at $A,P,C$. Thus on a nonconstant principal part
$B$ moves, by the one-gate rule. The assigned $B$ line has direction
$p$, so $C$ is parallel or perpendicular to it. In a network the
direction $e$ is constant throughout. An off-direction attachment
would require a mixed assignment with perpendicular short lines,
one along $p$, and at attachment the common direction would be
parallel or perpendicular to $p$, impossible. In coordinates along
$e$ the center ordinate is fixed. Otherwise cross an interval of
ordinates avoiding those of all long gates. Only a $C$ gate is
possible there, fixing $C$ and then $B$ since $e\cdot p>0$.
Thus $C$ is reflected from $B$ in one fixed line along $e$.
Pass to second limits of the lines to obtain the assertion.

If there is a lower limiting angle strictly below $\theta$, choose
a threshold between them close enough to $\theta$. On arbitrarily
short tails there is a closed excursion of angles above this
threshold with both ends at it. The line just proved would have to
meet the threshold ray twice, impossible by injectivity on a line.
Thus there is a unique limiting direction. Apply the assertion on
nested compact intervals exhausting a punctured tail, obtaining a
single line by overlap. It passes through zero and is distinct from
the line of $p$. Reflection would give an angle strictly above
$\theta$ and at most $\pi$, impossible. Hence this arm is on the
perpendicular. Since the two arms cannot repeat a ray, this proves
the lemma.

## III. The walk if the axes occur

We show in Parts III–VII that the conclusion of the ray lemma is
impossible. Use the two initial rays as positive coordinate axes,
and put
$$
             D=X^2-Y^2,\qquad u=(X+Y)/\sqrt2,\quad
             v=(X-Y)/\sqrt2,\qquad D=2uv .
$$
Call the $u$ direction horizontal in the rotated frame. All four
signed axial rays are present. By [J §1](../compact/junctions.md#star)
they exhaust $K$ near zero. All four are already used, so $f$
consists of exactly the two excursions. It has just two visits to
zero, each turning between rays of the two signs on different axes.
Indeed two traversals straight through zero would cross stably in
the Jordan approximations.

### 1. Comparing nearby levels

Let $Z,Y$ be distinct first-quadrant positions of the same nonzero
$D$ level, closer than a fixed small distance $\delta_0$. If
$Z,-Y\in K$, the prescription
$$
     A=-Y,\qquad P=Z,\qquad B=(Z_1-Y_1,0),\quad C=(0,Z_2-Y_2)
 \tag{4}
$$
solves the rhombus equations. Both shifts are nonzero and interior to
short genuine axial intervals. Thus there cannot be arbitrarily
small genuine strict crossings of this level near either of $Z,-Y$.
Use that crossing and the two axial intervals in the product
degree. After eliminating the axial variables by midpoint the scalar
is $D(Z)-D(Y)$. Strict end signs suffice since transverse errors
on genuine intervals can be straightened preserving boundary
clearance. Both diagonals are bounded below in this particular test.

Only countably many levels need be excluded for strict crossings
of a path of $f$ to supply such genuine crossings. Exclude values
at local extrema and at the exceptional times of W §7. We also use
this fact on any compact connected subset of $K$, in the sense that
a strict crossing gives arbitrarily small genuine crossings at some
position on it. This is C, Appendix A7 with $D$ for height.
For clarity, exclude levels carrying arcs and values at ends of
traced intervals in countable covers of the straight intervals as
in C Theorem 5, also stationary values on the listed lines. Choose
in advance one finite chain of traces for each rational ball and
rational pair of levels whenever such a chain in the ball crosses
the pair. Exclude the values at the joins. Connected crossings of
shrinking bands tend along a subsequence to a point, since a
nontrivial connected set in the level would contain an arc. At a
flat point use the genuine straight interval there. At a nonflat
point the finite stars of EP II §1 join close positions to the point
by finite chains inside any prescribed ball, so one of the preselected
chains gives a genuine crossing there.

No simple circuit in $F$ has diameter less than $\delta_0$. On a
circuit $D$ varies, and the two arcs from its minimum to its maximum
would cross a common regular nonzero level at distinct positions.
Use (4) with the negative of a position on the other arc. Every
time interval of $z$ with image of diameter less than $\delta_0$
is therefore injective. A return would give a loop containing a
free open arc traversed just once. Close a smaller such arc by a
simple arc in the rest of the loop. Moreover $D$ is monotone on
each small interval since a strict reversal would give the same
contradiction by (4). Two disjoint such time intervals with union
of images of diameter less than $\delta_0$ meet in at most one
position. Two common positions would enclose an open part of one
arc off the other, by absence of retracing. Close it by the other
arc to obtain a small circuit. Subdivide into finitely many intervals
of diameter less than $\delta_0/3$. This proves that there are only
finitely many repeated positions.

### 2. Two visits to a point

At a repeated $m\in F$ away from zero there are at most four
one-sided germs. On the level $D=H=D(m)$ there is at most one
in each direction, and there is at most one strictly higher and
one strictly lower by (4) on common regular levels. These exhaust
the possibilities by local monotonicity. Thus there are exactly
two visits with all four germs, and $m$ is strictly inside the
quadrant since otherwise one level germ would be missing. Write
$L_\pm$ for the level germs and $G_\pm$ for the higher and lower
ones. Each visit uses one $L$ and one $G$, since a traversal along
the level would cross a traversal across it stably.

Here is the local control needed also **at fixed late stages**.
In a sufficiently small neighborhood all levels sufficiently near
$H$ on either side, except countably many, have just one position
in $K$, on the corresponding $G$. Use (4) with the opposite walk,
avoiding also plateau levels. Each $L$ is free in a punctured
neighborhood of $m$. Indeed near any one of its positions away
from $m$ we can miss both $G$ germs. A connected neighborhood
there can take only countably many levels, hence is on the given
level. A compact connected subset in the neighborhood of $m$ from
$m$ to a point strictly on one side contains an initial subarc
of the corresponding $G$. It contains every intervening regular
position. At an intervening plateau take connected crossings between
regular levels tending to the two sides of the plateau, by clopen
separation. Their limit in the level contains both ends by monotonicity
and injectivity, and hence the whole plateau.

Take disjoint small closed time windows for the two visits with
one end on each designated germ. In the first limit for every late
stage their supports meet **only at $m$**. The $L$ end is on that
level exactly, and the other end is strictly on the designated side.
Thus each window contains regular positions tending to $m$, hence
$m$ and an initial $G$ subarc. It contains its $L$ interval to $m$
by freeness out to the boundary of a slightly larger neighborhood.
Neither window can reach the wrong strict side or enter the other
punctured $L$, since it would share a free interval with the other
window, contrary to W §4. Use the same observations on $-F$.

The possible $m$ form a countable list independent of the gates.
List the two axes and their intersection, and on each listed level
arc the isolated nonfree positions. Include all intersections of
different listed supports, endpoints of straight intervals maximal
in $K$ and their finitely many exceptions in C Theorem 5.
Avoid this list at each gate $g$ and at $2m-g$, and exclude two
gates reflected about any such $m$. In particular if either position
belongs to a nontrivial straight interval of $K$, it is interior
to a genuine interval of that line.

### 3. Nonzero levels at a repetition

Suppose $H\ne0$ and interchange axes to have $H>0$. Neither the
higher germ nor either level germ is straight. Furthermore any
regular analytic germ among the four has tangent either along
$D=H$ or normal to it. Here one-sided analytic germs with nonzero
end velocity suffice.

To prove this, trim the two punctured $L$ germs so that every
position is interior to a genuine traversal. On a free open arc
there is at most one exception. Between any two proposed exceptions
start near an intermediate point on the original curves and go to
first exit from a slightly longer compact chart. A limiting passage
covers a neighborhood of one of the two.

For $X$ on $G_+$ near $m$, put $E=u^2-v^2$ and take $B$ near $m$
on $D=H$ with $E(B)=E(X)$. Both $u,v$ coordinates of $X$ exceed
those of $B$, since $D(X)>H$ and $u,v$ are positive here. Thus
$M=(B+X)/2$ has $D(M)>H$. Use opposite pairs $B,X$ and
$$
             U,V=M\mp\sqrt{1-H/D(M)}\,(u_M,-v_M)
$$
in $(u,v)$ coordinates. These last two contacts are on the level.
Their distinct tangents solve midpoint transversely, and the
remaining test $E(B)=E(X)$ has nonzero derivative along that level.
Hence at least one of $U,V,B$ is $m$ or we have a genuine rhombus.

When $B=m$, $X$ is on the complementary nonlinear level $E=E(m)$.
Otherwise take $m$ as zero locally, writing the level arc as
$\gamma(t)=(t,f_0(t))$, $f_0(t)=\kappa t^2+O(t^3)$ analytic,
$\kappa>0$ with higher side up. Then
$$
            B=\gamma(t),\qquad X(t)=\gamma(p(t))-\gamma(t),
                 \qquad p(t)=2t+O(t^3).
$$
Indeed zero and $\gamma(p(t))$ are equidistant from $\gamma(t)$.
The signed chord length to $\gamma(s)$ is $s-t$ times a positive
analytic factor $1+O((|s|+|t|)^2)$, giving the stated unique
analytic solution. This second possible $X$ arc has derivative
$(1,0)$ and height $3\kappa t^2+O(t^3)$. All possible open germs
are disjoint after trimming, so $G_+$ follows one.

If $G_+$ is normal and $G_-$ regular analytic transverse, their
tangents must be opposite. Otherwise among the two level tangents
and these two there are three in an open semicircle with unequal
successive gaps, excluded by the scaled three-ray test of C §9a.

If $G_+$ is the second arc, orient so $t>0$. Suppose $G_-$ has
a limiting direction with negative second coordinate. Keep $X(t)$
fixed and vary the contact at zero to $A=(a,b)$. Solve
$|\gamma(s)-A|^2=|X(t)-A|^2$ near $s=t$ and solve horizontal
midpoint for the other level parameter. The eliminations are
regular since $t+f_0(t)f_0'(t)>0$. Vertical midpoint becomes
$$
 G(A,t)=b+f_0(s+X_1(t)-a)-f_0(s)-X_2(t)=0 .
$$
At $A=0$ one has $s_a=O(t^2)$ and $s_b=O(t)$ by differentiation.
Hence $G(0,t)=0$ and
$$
             \nabla_A G(0,t)=(-4\kappa t+O(t^2),1+O(t^2)).
$$
For small fixed $t$, $G$ is positive near zero on the left level
germ. On each of the other three germs it takes negative values
arbitrarily near zero, by these derivatives and the proposed
direction. This works uniformly on a small compact $t$ interval
with interior. Two gradients there can be taken independent.
Thus in a small disk only the origin has $G(A,\cdot)$ identically
zero, by the inverse function theorem. It is not a gate.

Take a short walk interval through the visit using the left level
germ with both ends of opposite signs, inside this disk and the
neighborhoods of the eliminations for that $t$ interval. Choose
$t$ avoiding zeros at all gates in the disk, possible by analyticity
and countability. Use the stage passage for $A$ and two genuine
level intervals at the other contacts. By the eliminations and
the end signs the degree is odd. In the first limit $A$ must be
a gate with $G(A,t)=0$, impossible. This proves the assertion on
directions.

## IV. Continuing a pin through zero

### 1. An ordered test

Orient $z$ from the positive first axis to the positive second.
Move $A$ from $(a_0,0)$ down to zero and on along the negative
second axis into $-F$ until a point of maximum norm there. This
is a passage by the pairing at zero. At $A=(a,0)$ on the initial
part use $r=3a+\delta$, and afterwards $r=\delta$. Take $a_0$
small and $\delta>0$ smaller. Clip $z$ at its two visits to
$(r,0),(0,r)$. Use the three tests
$$
             B+C=A+P,\qquad |B-A|^2=|C-A|^2                    \tag{5}
$$
on the closed simplex of times $B\le P\le C$ on this clipped
passage. Use its affine reparametrization, varying continuously
with the pin, also for the stage paths.

The initial degree is odd. First check the boundary for pins up
to and including zero. Adjacent time equality puts $A$ on the
clip. If $B=(r,0)$ the distinct option for $C$ is on the second
axis at height $\sqrt{r^2-2ra}$, outside the clip except at zero,
where $P=(r,r)$ is unavailable. Equal positions here would force
equal times by uniqueness, also impossible. If $C=(0,r)$ the
distinct option $B=(a+\sqrt{a^2+r^2},0)$ gives the unavailable
$P=(\sqrt{a^2+r^2},r)$. All contacts in these checks must be in
the small axial zone by (5). At $A=0$ replace the middle portion
between the two visits to a fixed radius $R>4r$ in that zone by
a quarter circle. Straight interpolation keeps it outside radius
$2r$, preserving the boundary checks. The model has just one
solution, with $B,C$ of radius $R/\sqrt2$ on their respective
axes and $P$ on the circle. Two positions of radius $R$ cannot
have their sum on the model. The root is regular by midpoint
and strict crossing of the diagonal. All clearances persist in
the two approximations.

At the terminal pin $-Y$, $|P|^2\ge |Y|^2+|B|^2+|C|^2$ is impossible.
Thus a compact continuation of roots runs from the initial face
to a side, by clopen separation and degree invariance. Denote the
first-limit continuum with records by $\mathcal H$. The following
checks on the walk hold with the resulting margins at late stages.

* Exits require a negative pin and $B$ or $C$ at its outer time
  face. Both $B,C$ tend to zero there as $\delta\downarrow0$ since
  $|B|^2+2Y\cdot B=|C|^2+2Y\cdot C$ and one norm is $\delta$.
* At every root some position stays uniformly away from zero.
  If all were in the axial zone, distance to $A$ increases strictly
  with the axial coordinate on either clipped arm. Thus $B,C$
  would be on different arms in the indicated order, making both
  coordinates of $P$ strictly positive. Consequently over a fixed
  sufficiently small pin window through zero, $B,C,P$ all stay away
  from zero uniformly, by (5). The exits are beyond this window.
* A degeneration can only have $B=C$. Their times are distinct
  since otherwise $A=B=P=C$. Thus at late stages any first-limit
  collision is in the two windows of III §2 for a repeated $m$,
  and has $B=C=m$ exactly. There are finitely many such $m$.
* The direction $e=\operatorname{dir}(P-A)$ is strictly inside the
  first quadrant, with margins for fixed $\delta$. At zero or
  negative pins use $P-A=B+C-2A$. An axial direction would put
  both short contacts on one axis at the same position by (5),
  impossible by absence of axial repetitions. At zero the margins
  are uniform as $\delta\downarrow0$ by the second check. Thus
  the same holds in the pin window including the whole small
  positive initial part, taking $a_0$ small enough.

We allow a perturbation of (5) tending uniformly to zero in the
first limit and supported arbitrarily close to collisions as
specified below. The same statements apply. All positive first-limit
members still use gates.

### 2. Directions forced by the two ends

Use $\delta$ sufficiently small and stages sufficiently late after
it. Call the common direction of a network its symbol. We use the
following two subcontinua obtained by clopen separation between
levels of the indicated real parameters.

* Take a crossing of the fixed pin window, staying in it. In the
  first limit $A$ is on the two axes exactly and covers a fixed
  segment on each of the indicated rays. If this crossing is positive
  it requires a network, since no one principal assignment allows
  both lines for $A$. Any positive continuation containing it has
  its symbol attained there, since otherwise the crossing itself
  would be in a single attachment.
* From the exit take a crossing up to a small fixed threshold of
  $\max(|B|,|C|)$, staying below it. Here the first-limit short
  positions are on the axes, bounded away from zero at fixed
  $\delta$. Take the threshold below all collision sizes and
  small enough to exclude squares by the preceding checks. Thus
  this crossing is positive.

Suppose a positive continuation containing the latter crossing has a
symbol $e_*$. On the entire crossing $e=e_*$. Otherwise localize
a nonconstant part off the symbol. On any principal piece there the
short slots use the two axes as assigned supports. Indeed a moving
slot does so by finite intersection and a gate by genericity, using
a nonconstant one-gate part. Thus the piece would be mixed and
its attachment would force an axial symbol. This proves the
assertion. The same assignment argument rules out a single
principal continuation from this crossing to arbitrarily near
any nonaxial collision.

In fact **the exit symbol is the diagonal exactly**. With
$e_*=(\cos\theta,\sin\theta)$ the distinct short positions cannot be
on the same axis since their projections agree. Write them in either
order as $(b,0),(0,c)$ with $b\cos\theta=c\sin\theta=q$. Along and
transverse to $e_*$ the center coordinates are
$$
                 q,\qquad \tfrac12 q(\cot\theta-\tan\theta).
$$
At short gates the first and at long gates the second belong to finite
lists. Unless $\theta=\pi/4$, connectedness fixes both and thus both
short positions, contradicting the threshold crossing.

### 3. A finite connection rule

An incidence is a collision in the closure of the positive part
of $\mathcal H$. Each has
$$
            B=C=m,\qquad A+P=2m,\qquad A=g\ \text{or}\ P=g
$$
for exactly one gate $g$. Indeed $m$ and pairs reflected about
$m$ were excluded at the gates. Thus there are finitely many
incidence plane tuples. Use these as nodes, retaining all collision
records over each. Join two if a collision continuum meets both or
if positive compact connected parts approach both, in the sense of
meeting arbitrarily small neighborhoods of both.

This finite graph is connected whenever nonempty. Otherwise separate
the compact collision set into clopen parts respecting a partition
of its nodes without links. This uses absence of a collision
component meeting both classes. Take compact connected crossings
between arbitrarily small disjoint closed neighborhoods of the two
parts, missing both interiors, by clopen separation in $\mathcal H$.
These positive crossings have ends tending along a subnet to
incidences, giving a missing link.

At each incidence one can approach by positive continua with plane
diameter bounded below. Use a small closed plane-tuple ball containing
no other incidence tuple and missing some of $\mathcal H$. Take
a positive starting member near the incidence and its component
in the ball with $|B-C|\ge\epsilon$. It reaches the sphere or
the cutoff by boundary bumping. If arbitrarily small cutoffs
are reached for a fixed starting member, the limiting collision
is the given node. Otherwise let the starting points approach
the incidence and use crossings to the sphere.

### 4. What a positive link can do at a collision

There are three forms of positive approach at a node, after
subsequences. Write $A=g$ locally, interchanging $A,P$ if necessary,
and $P_0=2m-g$. Directions below are unoriented lines, with the
directed symbol recovered by the original labeling in the open
quadrant.

1. The symbol is along $gP_0$. This listed line carries an
   interval containing $P_0$, and a germ at $m$ in one window
   reflects in it to a germ in the other.
2. The two windows supply opposite straight germs on a line
   through $m$ perpendicular to $gP_0$, with symbol along $gP_0$.
3. The two windows supply straight germs on perpendicular lines
   through $m$, one in each window. This is a mixed principal
   assignment with $A,P$ on a nonlinear level centered at $m$.
   If there is a symbol it is parallel to one of those lines.

The symbol statements are exact along the subsequence. They apply
to the full approximating positive continua. Here is a proof.

Localize these continua from near the node to a small fixed sphere,
avoiding all other gate conditions. Thus $A=g$ throughout and $B,C$
stay in their specified windows, whose time walls avoid $m$. In any
nonconstant connected limit through the node both $B,C$ move. With
one fixed the other would be on a circle about the gate, impossible
by genericity. We repeatedly use finiteness of listed supports
carrying intervals of diameter bounded below in $K$. Otherwise
normalize their equations and pass to a limiting continuum on a
nonzero polynomial of degree at most two. It contains a free
subarc by C Theorems 5–6, forcing coincidence by finite
intersection. A nontrivial connected germ from $m$ in either
window contains one of its two designated simple germs by III §2.
For a reflected pair take such a simple germ in the first projection
and then its image in the second.

In a principal limit fix both short supports by finiteness.
Parallel lines cannot meet at $m$. On a common nonlinear level
its center differs from $m$. A listed complementary conic for
$A,P$ would meet its reflection about $m$ only finitely often,
and two prescribed perpendicular lines with sum $2m$ give just
one pair. Exclude all these countable choices of $g$. This leaves
perpendicular short lines through $m$, giving form 3 since squares
cannot approach the node. A nonconstant principal interval fixes
its assignment by the moving nongate slots, and in a network it
is aligned at attachment by G.

For a transverse or nonlinear gate use G §5. A principal part has
at most a bounded number of mirror intervals changing only short
length, one for each possible zero-slot attachment in that frame.
Retract to the principal part as there. In a nontrivial limit at
the node either the principal part or a mirror interval has a
nontrivial limit through it. This follows also by taking a limit
of the finite union with its attachment points. In the latter
case the two short slots move oppositely on a fixed line through
$m$, giving form 2. The same applies to a mirror interval alone.

It remains to consider tangency on a straight gate line, with
possible transverse attachments as in G §5. A singleton tangent
part leaves just the preceding alternatives. If $P_0$ is off the
gate line restrict to a smaller ball missing it in the $P$ slot
and use them there too. If $P_0$ is on the gate line and the
limiting $P$ moves, then $P_0$ is in a nontrivial interval of
that line. Indeed the $P$ projections are intervals on the line
with perpendicular segments attached. Any perpendicular segments
of size bounded below have fixed lines after subsequences. The
remaining ones contribute only limiting points on the base.
A nontrivial perpendicular segment through $P_0$ is excluded by
the listed intersections. This proves the assertion, including
when the base shrinks to a point. By the gate choices $P_0$ is
then interior and locally pure on the gate line. Restrict to a
still smaller ball. There $B,C$ reflect in this line, giving form
1 if $P$ still moves and form 2 if it stays fixed. If already
in the original limit $P$ is fixed, $B,C$ likewise move oppositely
on the perpendicular through $m$. In these fixed-$P$ limits
the symbol is exact since the nontrivial tangent parts have the
fixed gate direction. In the earlier fixed-opposite alternative
it is exact by finiteness of long enough straight intervals.
This proves the classification.

In particular no incidence lies over the pin window of §2. There
the original $A$ is on an axis. In forms 1–2 it would be on a
line through $m$ in a listed direction and in form 3 on a listed
nonlinear conic. The intersections are countable since $m$ is
strictly inside the quadrant. Exclude them and their reflections
about $m$ at the gates.

### 5. The only possible change from the diagonal

The pin crossing of §2 is entirely positive or entirely degenerate,
by absence of incidences. The latter alternative is impossible at
arbitrarily late stages. Its short pair would be at a single $m$,
and in the second limit $F$ would contain the two segments
$$
              2m-(a,0),\qquad 2m+(0,a)\qquad (0\le a\le a_1)
$$
for some $a_1>0$. Both go to smaller $D$ from their common end,
contradicting (4) at a common regular level.

If $\mathcal H$ has no collisions, the diagonal symbol of the exit
therefore holds for the pin crossing too. Otherwise take the
component containing each designated crossing with
$|B-C|\ge\epsilon$. It reaches the cutoff by boundary bumping.
As $\epsilon\downarrow0$ this joins each crossing toward an
incidence, using a network by §2, diagonal at the exit. Between
these incidences apply §3. On a positive link the symbol is the
same at both ends by G and §4. A link with just a principal
assignment has form 3 at both ends with the **same** $m$, the
intersection of the fixed short lines. A collision link also
preserves $m$.

Consider where a diagonal symbol arriving from the exit can first
change, possibly after some links without symbols at one $m$. In
$(u,v)$ coordinates this arrival is horizontal.

* When $D(m)>0$, the higher and both level germs are nonlinear by
  III §3. Forms 2–3 need two straight germs and are impossible.
  In form 1 at least one germ used is among these three.
  With $k=v_m/u_m\in(0,1)$ the available analytic slopes are
  $-k,1/k$ by III §3, while reflection gives $k,-1/k$.
  This excludes even arrival. Swap original axes for $D(m)<0$.
* When $D(m)=0$ the level germs are horizontal. If a vertical ray
  is present, J §1 leaves only horizontal and vertical rays.
  A symbol reflecting one ray to another or aligned as in
  forms 2–3 can only be horizontal in the strict original quadrant.
* Otherwise horizontal arrival must use form 1 and reflect the
  two varying germs into one another. The opposite level rays
  cannot pair this way. Form 2 would require the varying germs
  to make a full line, then necessarily vertical for a reflected
  pair. Two distinct mirrors cannot both pair the varying germs,
  since their product is a nontrivial rotation preserving a simple
  germ, and would have to fix its first position at every small
  radius. Thus a new symbol requires straight varying rays, either
  by pairing a level ray with one of them or by form 3.

In this last case translate to $m$ and choose orthonormal coordinates
$(x,z)$, the first along the horizontal toward the varying rays and
the second signed to give the following visits, up to reversal,
$$
 \begin{array}{ll}
 L_- \to V_+,& L_+\to V_-,\\
 L_\pm:\ \pm x>0,\ z=0,&V_\pm:\ x=\lambda|z|,\ \pm z>0 .
 \end{array}                                                     \tag{6}
$$
Here $0<\lambda\le1$. Indeed with $\alpha=\arctan(1/\lambda)$
the three rays from $V_-$ through $L_+$ to $V_+$ would violate
[Chapter X §1](../../rhombic-big-peg.md#s-x-01) for $\alpha<\pi/4$,
since $\cot(2\alpha)+\sqrt{\csc^2(2\alpha)-1}>0$.
The only other possible symbol has slope
$$
                  t=\tan(\alpha/2)=\sqrt{1+\lambda^2}-\lambda ,
$$
pairing $V_+$ with $L_+$. The mirror for $L_-,V_-$ is outside the
strict quadrant. Form 3 here requires $\lambda=1$ and then cannot
have a symbol because the lines are the original axial directions.

These rays exhaust $K$ locally, since on every sufficiently close
strict level the reflected straight arm gives a genuine crossing,
hence uniqueness by (4). The two windows give **genuine passages
through the bends** in (6). At a fixed late stage choose a small
ball about $m$ missing all its gates. In it each window support
uses just its two designated rays by III §2. Trim the passage
at a change of arms to the last and first hits of a smaller radius
on either side. The intervening passage has no joins and in the
limit crosses the required bend.

### 6. The connection that would change the symbol

We first specify the promised perturbation. At a collision of
model (6) let $a=e_z/e_x$ in the local coordinates. Then $|a|<1$
by the strict quadrant. We can require $a\ge-\lambda$. Indeed for
$a<-\lambda$ projection on $(1,a)$ is strictly negative on
$L_-\cup V_+$ and positive on $L_+\cup V_-$ off $m$.

At the fixed late stage let $\eta_i\to0$ bound the errors from
the two unions on the actual windows in a small closed ball.
Choose $\rho_i\to0$ with $\eta_i=o(\rho_i)$. Write perpendicularity
as the second projection minus the first and add
$\rho_i(-a-\lambda)_+$ times a continuous cutoff equal to one for
$\max(|B-m|,|C-m|)\le\rho_i$ and zero beyond $2\rho_i$. Use also
cutoffs in the finitely many disjoint pairs of time windows and
on $|P-A|$ and direction, equal to one with slack near all possible
collisions. The ranges are available before continuation by §1 for
fixed $\delta$. To use the scalar of (5), multiply the modification
by the corresponding nonzero factor at midpoint roots. At a proposed
collision with $a<-\lambda$ the original projection difference is
bounded below by a positive multiple of $|B-m|+|C-m|$ up to
$O(\eta_i)$. Outside the inner cutoff it is strictly positive, and
inside the modification dominates the errors. Thus this collision
is excluded. The modification vanishes near every positive
first-limit member for late actual indices.

By §§3–5 a change of symbol would now give the following data at
a single $m$ with model (6). There is a compact connected space
$\mathcal Z$ mapping onto a continuum $Y$ of vectors $R=(x,z)$
satisfying
$$
        x>0,\qquad -1<r=z/x<1,\qquad r\ge-\lambda,\qquad
        m\pm R\in K.                                             \tag{7}
$$
There are marked positions at $r=0,t$. Both signs of each marked
position are interior to genuine intervals on their radial lines
through $m$. On **every** subcontinuum of $\mathcal Z$ the two
copies $m\pm R$ are each chains of finitely many traces with
junctions in a fixed finite list of gates and their reflections
about $m$.

Indeed follow the finite links from the last horizontal incidence
to the first incidence of slope $t$ without an intervening symbol.
At the ends both incidences have form 1, so the gate exclusions
give the required genuine intervals. Keep the records on each
collision link, using $m+R$ for the long position on the positive
$x$ side. A principal-only link requires $\lambda=1$. The two
long projections are on a fixed complementary conic $xz=q\ne0$
at $m$ by §4. Use the arc between endpoint positions in one
projection and its negative in the other. This preserves the
angular bounds since $z/x=q/x^2$ varies monotonically. Each
subarc in each copy is the projection of a connected crossing in
the limit with records, by its monotone branch coordinate.
Use this arc for the abstract space of this link. Glue successive
abstract pieces at representatives of their common node. A
subcontinuum meets each piece in a connected set, by retracting
the two sides to the joining points. This gives precisely the
asserted data.

## V. Reflected positions at four rays

Parts V–VI exclude the data (6)–(7). In this argument $Y$ need
not be simple and we use no local connectedness of the records.
The geometric parameters $m,\lambda$ and the frames range over
a countable list by III §2 and the listed lines. We may exclude
any further countable list of positions determined by $K$ and
these choices at the gates and at their reflections about $m$.

### 1. Four comparisons

For nearby $R_1,R_2$ write $\Delta x=x_1-x_2$, $\Delta z=z_1-z_2$,
$a=(z_1+z_2)/(x_1+x_2)$. Use the antisymmetric comparisons
$$
 \begin{aligned}
 U&=\Delta x-(2\lambda+a)\Delta z, &
 V&=\Delta x+(2\lambda-a)\Delta z,\\
 W&=a\Delta x+\lambda^2\Delta z, &
 T&=\begin{cases} W & a\le\lambda,\\ \lambda V & a\ge\lambda.\end{cases}
 \end{aligned}                                                   \tag{8}
$$
Here $T$ is continuous. Use $U$ everywhere, $V$ for $a\ne\lambda$.
For $\lambda<1$ use also $W$ for $0<|a|<\lambda$ with both slopes
of the same strict sign, and $T$ at positive slopes. A patch below
means a sufficiently small neighborhood in (7), with slack in the
strict restrictions in use. An average restriction can also be
imposed on a pair of compact neighborhoods.

**Separation.** Fix $p\in Y$ in one argument. If the image of a
subcontinuum of $\mathcal Z$ in the patch takes both strict signs
of a comparison with $p$, it contains $p$. For $U$ require $p$
off the characteristic line $r=t$, and for $V$ off $r=-t$.

Suppose $p$ is missing. At a zero necessarily $\Delta z\ne0$.
Take a connected crossing of a narrow band about zero in the
comparison, keeping one strict sign of $\Delta z$, possible by
compactness and clopen separation. Interchange arguments as needed.
With $P=m+R_1,A=m-R_2$ the short positions relative to $m$ must
satisfy
$$
              B+C=(\Delta x,\Delta z),\qquad
                          (B-C)\cdot(1,a)=0 .                  \tag{9}
$$
The following choices reduce the scalar, up to sign, to (8).
The targets have size bounded by a fixed multiple of the distance
between the two vectors.

* For $U$ take $w=\Delta z>0$, $B=(\lambda w,w)$ and
  $C=(\Delta x-\lambda w,0)$. At a zero the last abscissa is
  $(\lambda+a)w>0$. Equality $a=-\lambda$ would put both positions
  on $r=-\lambda$, where $U$ is nonzero on distinct pairs.
* For $V$ take $w=-\Delta z>0$, $C=(\lambda w,-w)$ and
  $B=(\Delta x-\lambda w,0)$. At a zero the last abscissa is
  $(\lambda-a)w\ne0$.
* For $W$ with $0<a<\lambda$, take $w=-\Delta z>0$ and
  $B=(\lambda b,b)$, $C=(\lambda(w+b),-w-b)$, where
  $b=(\Delta x-\lambda w)/(2\lambda)$. At a zero
  $\Delta x=\lambda^2w/a>\lambda w$. Reflect the choice for $a<0$.
* For $T$ take $w=-\Delta z>0$, the genuine bend $L_-\to V_+$
  for $B$ and $V_-$ for $C$. The coordinate
  $B_x+\lambda B_z=\Delta x-\lambda w$ varies strictly along the
  bend and $B_z=(\Delta x-\lambda w)_+/(2\lambda)$. The residual
  $V+2(a-\lambda)B_z$ is strictly increasing in $\Delta x$ for
  fixed $a,w$, with zero at $\lambda^2w/a$ below $a=\lambda$
  and $(2\lambda-a)w$ above. Its sign is that of $T$ throughout.

Perturb $p$ slightly in $Y$ so no join in the variable copy is a
zero, preserving the strict crossing and margins. Here is why this
is possible. Multiply each comparison by $x_1+x_2$. For fixed
join $q$ the quadratic in $p$ has leading form
$x^2-z^2\mp2\lambda xz$ for $U,V$ and $(1+\lambda^2)xz$ for $W$.
The linear terms uniquely determine $q$ in each case, using
$\lambda<1$ for $W$. By completing the square or product the
conic is nonsingular unless $q$ is on the zero level of the leading
form. The latter is excluded for $W$. For $U$ a characteristic
$q=(d,td)$ gives
$$
 U((x,z),q)=-(z-tx)\frac{(2\lambda+r+t)x+2\lambda d}{x+d},
$$
with strictly positive factor. Reflect for $V$. Thus only
nonsingular conics matter for the perturbation. Exclude the
countably many joins making such a conic carry an arc in either
translated copy of $K$, countable by C Theorems 4–5 and freeness.
The resulting finitely many zero loci cannot cover an open part
of $Y$ since each such part contains a nontrivial continuum by
boundary bumping. This also treats the two formulas for $T$.

One genuine trace in the resulting chain now crosses the signs.
Trim a realization of it between two strict signs and use a true
position approaching the fixed copy. In (9) solve midpoint on
genuine short intervals with slack and use the opposite signs for
the last test. For the bend solve in $B_x+\lambda B_z$ and then
$C_z$. One can remove transverse errors and straighten each scalar
coordinate between its ends, preserving boundary clearance. This
gives odd three-variable degree and both diagonals bounded below,
a contradiction. This proves separation.

### 2. Ordering the images of connected sets

Use $U,V$ at $r\le0$, and at $r>0$ use $U,T$ for $\lambda<1$
and $U,V$ for $\lambda=1$. The two forms on differences at the
reference position are independent. Use small patches retaining
this with slack and meeting at most one characteristic line.

**Order lemma.** Each nontrivial image $J$ of a subcontinuum of
$\mathcal Z$ in the patch is a Lipschitz graph arc. Each comparison
has a fixed weak sign on all pairs in arc order. Every closed
subarc is itself the image of a subcontinuum.

First, away from the characteristic line, neither comparison can
vanish on an open rectangle of two nontrivial continua. Otherwise
use two distinct pins on one side. Their nonsingular conics from
§1 have finite intersection. For $T$ restrict to a smaller rectangle
using one formula, using either if $a=\lambda$ identically.
Use boundary bumping for the nontrivial subcontinua. This also
applies to a comparison without characteristic line throughout
the patch.

Take generic triples off the characteristic line with all pairwise
comparisons strict. Each comparison orders the three, and the two
orders have the same median. Indeed a cycle or two different
medians would make each of two points separate the other two by
§1. This separation holds for the other two **whole neighborhoods**
with the same strict signs. Take a connected crossing from the
third point's fiber to the union of small disjoint closed
neighborhoods of the first two within those sign neighborhoods,
missing both interiors. Whichever neighborhood is reached, the
other fiber is missed, impossible.

Thus the product of the two comparisons has a fixed sign on
strict pairs, by taking generic quadruples, using their triples
and approximating. This extends to a strict pair with one point
on the characteristic line. Replace the off-line member by two
nearby points on the same side with strict mutual comparisons.
For the test with that line, the on-line point is an extreme by
the formula in §1 and need never be used as a separating pin.
Pairs on the line give zero product.

Let $\sigma=\pm1$ give the weak product sign. At the reference
point take the first form plus $\sigma$ times the second, a fixed
linear functional $\ell$. Then
$$
                 |\ell(p-q)|\ \ge\ c|p-q|\qquad(p,q\in J).
$$
Indeed the sum using the current coefficients has absolute value
the sum of the absolute values, bounded below by independence.
The error is $o(1)|p-q|$ on shrinking patches. This proves the
graph and order assertions. Connected crossings between levels
of $\ell$ give all closed subarcs.

### 3. Common intervals have unique continuations

Call the images in §2 supplied arcs. Work at a scale where two
meeting arcs lie in a common patch. If they agree on a nontrivial
interval, their union is a single arc.

First the intersection is an interval. When the two product signs
agree use the common graph coordinate $\ell$. A gap between common
points $b,c$ is impossible. Any point of the gap on one arc off the
characteristic line must tie to $b$ or $c$ under **each** comparison.
Otherwise §1 puts it on the other arc. There are only finitely many
such ties, since the two families have distinct leading forms and
the test without characteristic line gives nonsingular conics.
The two arcs therefore could only stay on the characteristic line
throughout the gap, also impossible. If the product signs differ,
all common pairs have zero product. The common interval is then on
the characteristic line, and there is no common point off it, by
comparison with that interval using §1. On each arc the portion
between two points on this line must stay on it since an off-line
point compares strictly the same way to both for its characteristic
test. This proves the assertion on intersections.

Suppose there is a common incoming interval ending at $p$ with two
disjoint outgoing open germs. Choose a comparison $J_0$ without
characteristic line there, using $U$ at $r=\lambda$ if
$t\ne\lambda$. Orient its sign to be nonnegative in the forward
order on both arcs, possible by the common interval. If both outgoing
arcs have points arbitrarily near with $J_0(q,p)>0$, fix one such
$q$ on the first. A sufficiently near $s$ on the second with
$J_0(s,p)>0$ gives $J_0(p,s)<0<J_0(q,s)$, contradicting §1.
If just one outgoing arc is identically tied to $p$, the same
argument works with $q$ on the strict one and $s$ on the tied one,
replacing $p$ by an incoming $b$ with $J_0(p,b)>0$.

Here is the verification for ties. For a single formula the locus
$J_0(\cdot,p)=0$ is a smooth conic of nonzero curvature. On this
locus the comparison between $q,s$, times $x_q+x_s$, is a nonzero
constant times $\det(q-p,s-p)$, by subtracting the equations with
$p$. Its signs for ordered pairs on one side and across $p$ differ.
Thus an ordered arc cannot follow both halves, and an incoming $b$
as above exists for a tied outgoing germ. Also the signs in the
outgoing directions on the two halves are opposite, prohibiting
two tied outgoing germs.

The only needed junction of formulas is $T$ at $r=t=\lambda$.
Put $S=z-\lambda x$. On the tied locus $S$ increases locally with
$z$, and $(x_q-x_p)/(z_q-z_p)$ equals $-\lambda^2/a$ below and
$a-2\lambda$ above, strictly increasing with $S$ near zero.
Thus in increasing $S$ the determinant for later against earlier
on each open half is positive. Its coefficients are $1-\lambda^2$
for $W$ and $-2\lambda^2$ for $\lambda V$. Again an ordered arc
cannot follow both halves. If both outgoing germs follow opposite
halves, the $U$ orientations must differ, so the incoming interval
is radial. On the lower outgoing half $T$ is negative in outgoing
order. Hence the incoming radial arc extends from $p$ to larger
abscissas. For $q$ on that lower half one has $V(q,p)>0$, by
$W(q,p)=0$ and
$$
                     W-aV=(a-\lambda)^2\Delta z.
$$
Against any fixed incoming radial point $V$ is negative for $q$
sufficiently near $p$. Apply §1 to $V$ with pin $q$ and the
incoming radial arc, with average strictly below $\lambda$
throughout. This contradiction proves unique continuation.

### 4. From records to an ordered path

There is a rectifiable locally simple path from the mark $r=0$
to the mark $r=t$, locally on supplied arcs and radial at both
ends.

Indeed every nontrivial subcontinuum of $Y$ contains a free arc
relative to $Y$ by C Theorems 5–6. Near each marked position $Y$
is on the designated radial line by local purity there, using the
gate choices. Take $d>0$ so small that all sets of diameter at most
$10d$ lie in appropriate common patches and the marks are farther
apart. Choose finitely many disjoint closed intervals inside free
arcs avoiding the marks such that every subcontinuum of diameter
at least $d$ contains an entire one. To see this choose in each
such continuum a free arc much smaller than $d$. Nearby continua
in Hausdorff distance visit the middle of the arc and also the
exterior, hence contain one of two neighboring fixed intervals.
Use a finite subcover of the compact family and then shrink the
intervals to be disjoint.

Use these intervals and the two singleton marks as vertices of a
finite graph. Connect two when a supplied arc of diameter at most
$5d$ contains both. There is a graph path between the marks.
Indeed take arbitrarily fine chains in $\mathcal Z$ between
representatives of the marks, using refining finite open covers.
Divide a chain at the first plane displacement of $d$ from its
start and repeat. Each full step has diameter at most $2d+o(1)$
in projection and comes arbitrarily close to containing a whole
marker interval. Otherwise take a subnet limit of the finite step
sets in the compact hyperspace of $\mathcal Z$. It is connected,
since a separation by disjoint open sets would disconnect fine
chains, and its image has diameter at least $d$. Label each full
step by the marker minimizing the maximum distance to the projected
step. Every consecutive distinct pair occurring on arbitrarily
fine chains has an edge, by a limit of the two steps together.
Include the end marks by the first and last full steps, adjoining
the last incomplete one if necessary. Finiteness gives the graph
path.

Use a shortest graph path and follow the corresponding arcs between
marker centers. At an intermediate marker two successive arcs agree
on an interval, so by §3 their union is an arc. If they approach
the marker from the same side the farther arc already contains the
nearer disjoint marker, shortening the path. Thus they continue
through the marker. This proves the assertion, since an open part
of each marker is shared.

### 5. Monotonicity in angle coordinates

On the path, comparisons from §2 have fixed weak signs on nearby
ordered pairs as long as there is no characteristic interval, by
overlap and absence of open rectangles of ties. This works also for
other comparisons of §1 where they apply. On any small rectangle
of disjoint ordered subintervals a row or column cannot have
opposite strict signs by separation on a subarc. Two strict opposite
signs on the rectangle would then give an open rectangle of zeros
by using cross pairs. Thus the sign is fixed on any connected
open region of the ordered pair triangle of a supplied arc where
the test applies without a characteristic interval. This permits
$W$ up to $r=-\lambda$ on the negative side, and $V$ up to
$r=\lambda$ on the side $r\le\lambda$. At equality of both slopes
the indicated comparison is strictly nonzero on distinct pairs, so
a separated crossing band can still use the strict inequality in §1.

Write the differential of a comparison along the diagonal, up to
a factor of fixed sign, as $dx+b(r)\,dz$. Where $1+rb(r)\ne0$
the weak comparison sign gives monotonicity in one direction of
$$
            \log x+\int^r\frac{b(s)}{1+s b(s)}\,ds.              \tag{10}
$$
Indeed its differential is $(dx+b\,dz)/(x(1+rb))$, and we may
differentiate almost everywhere in arclength. For $U$ use
$b=-(2\lambda+r)$. Expression (10) tends to minus infinity on
approach to $r=t$ from either side. Thus the path cannot leave
this level and return to it, since (10) would be monotone on an
intervening open interval with identical infinite limits at both ends.

For $\lambda<1$ use also $W$ with $b=\lambda^2/r$, and $T$ on
positive slopes with this same $b$ below $\lambda$ and $2\lambda-r$
above it. There $1+rb>0$ and (10) tends to minus infinity at zero
from either side. Thus there is no return to zero either. Between
the initial and final radial portions we have $0<r<t$, with $U\le0$
and $T\ge0$ on near ordered pairs, later point first, by the two
divergences. The $V$ sign is nonpositive from the initial radial
portion, where it agrees with $U$, up to the first visit to
$\min(t,\lambda)$. If $t\le\lambda$ this is impossible. Both $T$
and $V$ keep their signs on the final radial portion, where they
must agree strictly.

### 6. Passing the intermediate angle

Suppose $\lambda<t$, equivalently $3\lambda^2<1$. Near the first
visit to $r=\lambda$ the signs $U\le0\le T$ imply $\Delta z>0$
on distinct ordered pairs. Also $S=z-\lambda x$ increases strictly
since $\Delta x\le(2\lambda+a)\Delta z$ and
$\lambda(2\lambda+a)<1$ there. Parametrize a supplied subarc by
$S$ on $[-\epsilon,\epsilon]$ and put $N=x+\lambda z$.

On the connected pair region $S_1>S_2$, $S_1+S_2<0$ we have
$a<\lambda$ and $V\le0$ by §5, starting with the lower side.
Thus $W\ge0$ and $V\le0$ give
$$
      \frac{\lambda}{a}(a-\lambda)\Delta z
                 \le\Delta N\le(a-\lambda)\Delta z .
$$
Letting the sum tend to zero gives $N(d)=N(-d)$ for each small
$d>0$. Fix $S_2=-d$ and approach $S_1=d$ from below. Divide by
$S_1-d$ and use $a-\lambda=(S_1+S_2)/(x_1+x_2)$ to obtain
$N'_-(d)=d/N(d)$, since at symmetry $\Delta z=2d/(1+\lambda^2)$
and $x_1+x_2=2N(d)/(1+\lambda^2)$. Hence $N^2-S^2$ is constant
on the positive side. A continuous function with left derivative
zero throughout is constant by adding or subtracting a small linear
term and using extrema. Differentiating the resulting smooth relation
gives
$$
     \frac{dx}{dz}+2\lambda-r
        =\frac{-2\lambda(r-\lambda)^2}{1-\lambda^2+2\lambda r}<0,
$$
contradicting $T=\lambda V\ge0$ as $z$ increases. This excludes
every $\lambda<1$.

## VI. The perpendicular pair in (6)

### 1. A forced plateau

Let $\lambda=1$. The $U,V$ tests of V apply throughout.
By V §5 the terminal level $r=t$ cannot be visited and left
before the end. The ordered $U$ sign is weakly negative up to
that final radial portion. If the path stays at $r\ge0$, $V$ has
no characteristic interval and its sign is likewise negative by
the initial radial portion. Hence on the final radial portion $x$
strictly decreases and $xz$ has a positive maximum strictly in the
interior. If the path visits $r<0$, take an interior negative
minimum and reflect $z$. Only the unordered pair $V_\pm$ will
matter from now on.

At $0<z<x$, $xz$ is locally monotone on the path. Otherwise there
are disjoint intervals in a small simple subarc strictly crossing
a common positive range. At a common regular level each visit in
the two intervals gives arbitrarily small genuine crossings in
both copies. Use the argument of III §1 for this quadratic on
shrinking subarcs, excluding also the values at local extrema.
For two distinct close positions of equal product with $\Delta x>0$
we have $\Delta z=-a\Delta x$, $0<a<1$. Take $B,C$ on $V_+,V_-$
in (9), with strictly positive parameters. The remaining scalar
after midpoint is precisely equality of products up to a nonzero
factor. A genuine crossing in one copy with the other fixed gives
the contradiction.

Thus a component of the maximum level is a nontrivial plateau,
with strictly smaller values immediately to both sides. It has
the form
$$
                   (x,q/x),\qquad x\in[d,e],\qquad
                          \sqrt q<d<e,\quad q>0.                 \tag{11}
$$
Orient in order of increasing $x$. Both $x+z,x-z$ strictly increase
on a slightly larger arc. Indeed the strict $U,V$ signs on (11)
persist weakly at the ends by V §2, implying $\Delta x>|\Delta z|$
on nearby distinct ordered pairs since $|a|<1$.

### 2. The four slots and their ends

Use coordinates $s=(x+z)/2$, $y=(x-z)/2$ at $m$, orthogonal up
to scale. Write
$$
 \begin{gathered}
     Q=s^2-y^2=xz,\qquad J=sy,\qquad
     s(u)=(u+q/u)/2,\qquad y(u)=(u-q/u)/2,\\
     P=(s(u),y(u)),\qquad A=-(s(v),y(v)),\qquad d\le v<u\le e,\\
     B=(\beta,0),\qquad C=(0,\gamma),\qquad
     \beta=s(u)-s(v),\qquad\gamma=y(u)-y(v).
 \end{gathered}                                                  \tag{12}
$$
These solve all equations. Use for $B,C$ the two varying arms in
(6) up to first departure from their straight rays, of lengths
$b_*,c_*$ in these coordinates. First departures exist since these
rays miss the original zero. On this surface impose the upper bounds
$e,-d,b_*,c_*$ on $u,-v,\beta,\gamma$ respectively. Call a slot
active at equality. A corner has at least two active slots.

Here are the boundary facts.

1. Any two of these four scalar parameters determine all the others
   uniquely with nonsingular derivative. Both $s,y$ strictly increase
   and $y'(v)/s'(v)>y'(u)/s'(u)>1$. In particular $\gamma$
   decreases strictly with $u$ at fixed $\beta$. In coordinates
   $(s(u),-s(v))$ the outward normals have strictly increasing angles
   in the order
   $$
                         P,\quad B,\quad C,\quad A,               \tag{13}
   $$
   being $(1,0),(1,1),(y'(u)/s'(u),y'(v)/s'(v)),(0,1)$.
2. There is a boundary chain from $P$ alone active to $A$ alone
   active. Set $v=w-\tau$, $u=w+\tau$ for $d<w<e$ and increase
   $\tau$ from zero to first equality. The stopping value is positive
   and continuous by strict monotonicity. Each pair can be active
   at most once. At a corner the two extreme active slots in (13)
   bound the two neighboring boundary arcs, since in these extreme
   coordinates every intermediate constraint has both partial
   derivatives positive.
3. Every position at every corner is on a countable list independent
   of the gates. The short ends are departures from listed straight
   intervals, countable by C Theorem 5. List $q$ by the nonlinear
   supports. On each level there are at most countably many positions
   with $0<z<x$ from which a simple arc with both copies in $K$
   departs immediately to $xz<q$. Two sufficiently close such
   positions allow disjoint small entering arcs and a regular
   common level just below $q$, impossible by §1. This lists the
   long ends. Now apply item 1 and exclude all corner positions
   at the gates and at their reflections about $m$.

### 3. Traversals and signs

At a long end we have true traversals from the conic into the
indicated departure in arbitrarily small neighborhoods. At a
long interior slot of a corner we have a genuine interval through
the position. Indeed the small subarc is supplied by V §4 and
can miss the finite join list by §2, so each copy is one trace.
Trim in its arc coordinate.

Call a short end traversable if a genuine straight interval extends
through it. At every short end $p$ there are true passages from the
line to off-line positions in arbitrarily small neighborhoods.
At a nontraversable end they can start at a fixed small inward
distance, staying on the inward interval apart from arbitrarily
small neighborhoods of $p$ in the limit.

Here are details of the latter assertion. A punctured inward
interval is free by C Theorem 5. Use a fixed late stage window
from this interval to a nearby off-line visit. Its first-limit
chain has no join at $p$ and the first trace leaving the line gives
a departure. For a nontraversable end the initial straight traces
cannot run through $p$ to the other side. Hence the leaving trace
starts inward and contains $p$ by freeness up to $p$. Use one
such trace and trim realizations at first exit from the union of
a small ball about $p$ with a thin tube along the inward interval
outside the half ball. The sides of the tube have clearance by
freeness, and its inner end can extend past the whole chosen trace
by choosing the window small originally. Take the ball smaller
than the off-line excursion. A limit of the initial portions must
have an off-line position in the closed ball or it would traverse
$p$ on the line. Trim there and at a fixed inward position. For
each short end select one sign of its off-line endpoints recurring
arbitrarily near the end.

Use the scalar
$$
       G=Q(P)-Q(A)+k\big(J(B)-J(C)\big),\qquad
                  k=2(P-A)_y/(B-C)_s>0.                        \tag{14}
$$
At midpoint roots with $M=P+A=B+C$ this equals
$M_s(P-A)\cdot(B-C)/(B-C)_s$. The factors are positive near a
corner. Assign to each slot the sign of its departure contribution
in (14). For $P$ this is minus and for $A$ plus. Use the selected
off-line signs with the indicated coefficients for the short ends.

We shall prove that **the extreme active slots at each corner
have the same sign**. The boundary chain then contradicts the
different signs at its ends. Throughout the proof use small fixed
patches with both diagonals bounded below. Any two variable slots
on their supports solve the midpoint equations regularly near the
corner by item 1. With the solutions interior with slack, opposite
signs of (14) on the two end faces of a third variable passage at
midpoint roots give odd degree. Homotope the scalar to the affine
parameter test first, then use the midpoint degree, straightening
errors and interpolating coordinates on the two support intervals.
This allows backtracking on the actual passages.

### 4. Two active slots

Suppose two active signs disagree and the other slots are interior.
The same argument allows one other slot to be a traversable short
end. If both other slots have genuine support intervals through
their positions, take a true passage in one active slot from the
support to a nearby off-support value. Hold the other active slot
fixed off its support with arbitrarily smaller contribution. The
midpoint solutions on the genuine intervals have slack and (14)
has opposite end signs. This gives the contradiction of §3.

The only difficulty is an exceptional interior short position.
With both long slots active fix $P$ just beyond its end and vary
$A$ from its end to a departure decreasing $Q(A)$ further than
the small decrease in $Q(P)$. Trim on the outward side. Both
short parameters prescribed by midpoint are strictly larger than
their corner values by the increase of $x\pm z$ in §1. They can
be kept arbitrarily close to those values, hence with slack on
genuine intervals by C Theorem 5 or traversability. Use the same
degree.

With one short and one long slot active choose the active long
traversal from its conic to an off-conic endpoint. In the active
short slot use a small nonconstant passage of pins on the strict
sign side, so near the short end that both signs and midpoint slack
hold uniformly. Trim a true traversal between two intermediate
nonzero transverse values in §3. Use a genuine interval in the
other long slot. In the exceptional short slot alone use a small
interval of the stage walks across the desired position on its
straight arm, taking these stages arbitrarily late after the
other passages are chosen.

The uniform odd degrees give first-limit continua of roots spanning
the pins by clopen separation. The active short slot moves and
the active long slot is strictly off its conic, since at second-limit
roots the pin contribution in (14) has uniform slack. Every member
uses a gate in the exceptional short slot, fixed by finiteness.
No principal motion is possible by G §5 since the moving interior
long slot on a nonlinear conic requires the other on the same conic.
There is no tangency at the short gate. Indeed near this interior
short position $K$ is contained in its line and finitely many
levels of the original $D$. To see this, $D$ varies strictly on
this arm, which is parallel to an original axis and has both
original coordinates positive at the position. For all but
finitely many nearby values use (4) with the reflected arm, by
C Theorem 5. The exceptional levels are nonzero and nonlinear,
so the only possible local straight support at a gate is that
short axis. A gate on a listed line must be on a local interval
of it by G. This line misses the active short pin. The only
remaining one-gate motion fixes the opposite slot, contradicting
movement of the pin.

### 5. Simultaneous ends

Let $i,j$ be the extreme active slots at a corner with at least
three active. First assume every short end among $i,j$ is
nontraversable. This includes four active slots.

Fix an intermediate active slot, necessarily short, slightly
inward on its line. The resulting slice of (12) has one endpoint
at the $i$ bound and the other at the $j$ bound. The extreme
coordinates vary strictly oppositely with nonzero derivatives.
Indeed every intermediate constraint has strictly positive partial
derivatives in these coordinates. An inward displacement $\epsilon$
gives a slice of length comparable to $\epsilon$ with any other
intermediate bound slack by a comparable amount. The remaining
fourth slot has a genuine support interval covering its range
with slack. For a long slot use §3. For a short slot the extremes
are both long, and its values are strictly below its corner value
throughout the slice, so use C Theorem 5 even at an exceptional
division.

Take true passages in $i,j$ from slightly farther inward than
their full slice ranges to departures of the chosen signs,
arbitrarily close to their ends compared with the slack. Normalize
both parameters to $[0,1]$ in this order. At midpoint roots the
inward end faces and both faces of the fourth slot are excluded.
At the outer face of $i$, $j$ must be strictly on its inner
interval, and conversely. These statements hold with slack by
the slice description and the confinement of the departures in
§3. Hence on those two outer faces (14) has the two prescribed
signs. If opposite, homotope it to the difference of the normalized
parameters with matching sign. Return the departures to the ends
by projection to the small smooth arcs and clipping, then straighten
the three coordinates by interpolation. The same boundary clearances
for the new scalar persist, since the outer faces cannot occur
together at a midpoint root. The model has one transverse solution
by strict opposite variation on the slice, giving odd degree.

Finally suppose an extreme short end is traversable. There are
three active slots. Call the traversable extreme $i$, the other
short slot $j$ and the active long slot $h$. By §4 the signs of
$h,j$ agree, using the straight extension through $i$. If $j$ is
traversable use §4 again. Otherwise suppose $i$ has opposite sign.
Fix $i$ just off its axis with that sign. Use the genuine remaining
long interval and passages from the inward side through $h,j$
to off-support endpoints.

For precision, in the model fixing $i$ at its end, the midpoint
curve has the two parameters of $h,j$ increasing **together**
toward their ends by (13), since $i$ is extreme. Write $w_h,w_j$
for outward coordinates zero at the corner, negative on their
small inward ranges. Give the remaining long slot slack. On either
inward face the other varying active slot must be strictly inward.
On either outer face it must be at its end, or arbitrarily close
when small displacements are allowed.

Choose first a small departure of $h$, then one of $j$ so small
that its transverse errors cannot change the scalar sign on the
outer face of $h$. Take the fixed displacement of $i$ still smaller.
On the outer face of $j$ the $h$ contribution always has the common
weak sign since $Q\le q$ throughout its departure. Thus the common
strict sign prevails on both outer faces. At midpoint roots on
either inward face only $i$ contributes, with opposite sign.
Project the outward coordinates back to the closed inward ranges.
For small fixed $\eta>0$ chosen before the displacements,
$-w_h-w_j-\eta$ is positive on the inward faces and negative at
midpoint roots on the outer faces. Homotope (14) to this expression
or its negative with matching signs and straighten as before.
The model curve crosses $w_h+w_j=-\eta$ exactly once transversely,
again a contradiction.

This proves agreement of extreme signs at every corner, impossible
by §3. Thus (11) and the last possible change of symbol are excluded.

## VII. Two incompatible traversals through zero

By Parts IV–VI the positive crossing $\mathcal P$ of the pin window
in IV §2 lies in a network with symbol $e_*=(1,1)/\sqrt2$. Return
to the original coordinates. Every tuple in $\mathcal P$ off
this direction is a square. Indeed localize motion off the direction
as in IV §2. Its attached assignment must use one axis for $A$.
A mixed assignment would force an axial symbol. Thus it is a fan,
with $P$ on the perpendicular to the line of $A$.

### 1. One limiting corner

At each fixed stage the following two compact sets are nowhere dense
in the real line,
$$
       \{P_x:\mathcal P,\ A_y=0\},\qquad
       \{P_y:\mathcal P,\ A_x=0\}.
$$
For the first, off $e_*$ and with $A\ne0$, $P_x$ belongs to the
countable list from vertical supports. At $A=0$ on a square the
nonzero gated slot determines all positions up to finite choice.
At $e_*$ with $A=(a,0)$ write $P=(k,k-a)$. A gate at $P$ or at
$B,C$ fixes $k$ since $B,C$ are on $x+y=k$. If $A$ itself is a
gate then $P$ lies on the diagonal line through that gate, which
meets $K$ in no interval by genericity at listed lines. Thus we
have a countable set and a finite union of compact sets without
intervals. The second assertion is symmetric.

Take as scalar $P_x$ at nonzero horizontal $A$, $P_y$ at nonzero
vertical $A$, and the closed interval between them at $A=0$.
Its range is an interval by closed graph and connected fibers.
Outside the two nowhere dense sets each value must come from
a square at $A=0$ with $P_x\ne P_y$.

The lengths of these range intervals tend to zero. Otherwise fix
a common nontrivial inner interval along a subsequence. For each
$k$ in it take such squares with scalar approaching $k$, by
density. In the second limit the three other positions are in
the first quadrant, so a square at zero has its adjacent vertices
on the two axes, necessarily $(k,0),(0,k)$. Thus $F$ contains
both axial intervals. Choose $k$ with $K$ locally just the line
at both positions by C Theorem 5. The same squares then already
have both adjacent positions on the axes at the fixed stages.
This contradicts $P_x\ne P_y$.

After a subsequence the range therefore tends to one number $R>0$
by IV §1. In the second limit
$$
           P_x=R\quad(A=(a,0),\ a>0),\qquad
           P_y=R\quad(A=(0,-a),\ a>0).
$$
At zero $P=(R,R)$ since any limiting direction different from
$e_*$ there would give a square at zero in the quadrant.

### 2. Two forced straight intervals

For $A=(0,-a)$ write $P=(R+p,R)$ in this limit. A square would
require adjacent positions
$$
       \left(R+\frac{p+a}2,-\frac{p+a}2\right),\qquad
       \left(\frac{p-a}2,R+\frac{p-a}2\right),
$$
impossible in the first quadrant. Thus the direction is $e_*$
and $p=a$, giving a horizontal interval right of $(R,R)$ in $F$.
Every position of $K$ sufficiently near $(R,R)$ with $D>0$ must
be on this interval. Use (4) with the point of equal $D$ on its
reflected genuine interval, available by C Theorem 5 for all
sufficiently small positive levels.

For $A=(a,0)$ write $P=(R,R+p)$, with $p$ uniformly small for
small $a>0$ by compactness. Direction $e_*$ would give $p=-a$,
just excluded. Thus there is a square and $p\ge0$. Its adjacent
positions are
$$
          (R+t,t),\qquad(w,R-w),\qquad
                  t=(a+p)/2,\quad w=(a-p)/2 .
$$
Hence $a/2\le t\le a$. This gives a full interval $(R+t,t)$ in
$F$ from $t=0$. Indeed take connected crossings over pin ranges
$[\epsilon,a_1]$ within the arm and let $\epsilon\downarrow0$.
The position near $(R,0)$ is distinguished and its $t$ values
cover $[\epsilon,a_1/2]$. Consequently $K$ has no $(k,0)$ with
$k>R$ sufficiently close to $R$. Use (4) with the negative
interval as before since $D(R+t,t)=R^2+2Rt$ takes the value
$k^2$ at small positive $t$.

### 3. A transverse contradiction

Take at the fixed stages a smaller compact connected crossing inside
$\mathcal P$ over a shorter fixed pin window, chosen after §2 so
all possible $(R,R-a)$ with $a>0$ in the window lie in that
positive-level exclusion neighborhood. This crossing still meets
$e_*$ by IV §2. At the fixed positive horizontal pin end the
direction differs from $e_*$ by a uniform margin, by §2 and
compactness. Take the nested components from this member where
$|e-e_*|\ge\epsilon$ as $\epsilon\downarrow0$. Each reaches equality
and uses one fan with $A$ on the horizontal axis. The line at $P$
is vertical with one fixed abscissa $k$ since it contains the
initial $P$. The closure of the union is a connected subset with
the fixed-stage records and contains a square of direction $e_*$,
$$
     A=(a,0),\qquad P=(k,k-a),\qquad
                \{B,C\}=\{(k,0),(a,k-a)\}.                     \tag{15}
$$

Here $k\to R$ by §1. The case $a=0$ is impossible even at the fixed
stage. The abscissa $k$ comes from a listed vertical support, so
all positions of (15) at $a=0$ can be excluded as gates in advance.
If $a>0$ along a subsequence, its limit must be zero by §2 and
the shortened window. But then $D(P)>0$ forces $k-a=R$ by §2.
This gives $k>R$ with $(k,0)\in K$, also excluded. Therefore
$a<0$ at the fixed-stage attachment. On the connected subset just
obtained the $A$ projection lies on the horizontal axis and extends
to both sides of zero. It is a finite chain of traces with changes
only at gates, none at zero. Thus a genuine horizontal traversal
through zero exists.

Interchange the axes, reverse $z$ and use the other bend at zero.
The same proof gives a genuine vertical traversal through zero on
the same stabilized family. These are impossible. In a small square
trim the actual paths between opposite walls inside arbitrarily
thin strips about their lines. The parameter portions are disjoint,
since their endpoints are outside the other strip, but alternating
ends force intersection.

**Conclusion of Parts II–VII.** No geometric segment in $K$ issues
from zero into the closed quadrant occupied by the excursion.

## VIII. Limits of short pairs

We give common tools for the two ends. The long positions will
be $Z,-Y$, usually with short positions $B(b),C(c)$ on the two
arms directed out from zero. Write
$$
           u=\operatorname{dir}(Z+Y),\qquad
           h=|Z+Y|/2,\qquad k=|B-C|/2 .
$$
Use $h$ bounded below and $k<h/2$. A **family** is a positive
first-limit continuum with records at fixed stages, so G applies.
A **link** is a further connected limit of families, keeping at
least the short parameters and all four positions. The positive
cutoff may tend to zero. Unless otherwise stated the short stages
tend to infinity, so their positions in a link are the exact walk
values. We allow long stages fixed before this limit. A network
has symbol $e$ in the convention of $u$.

### 1. Stages and prescribed signs

Recall two useful rules for the nested circuits in W.

* At an arbitrary visit of $f$ one can require the exact position
  in the first limit of a fixed late stage, with time tending to
  the given time as the stage increases. Take occurrences at
  increasingly late stages and lift retained points to the ancestor
  circuit as in W §7. At a later join lift an incident end, with
  errors vanishing along a diagonal choice imposing all earlier
  stage requirements. Monotone contractions preserve the order
  between earlier marks. The limiting times of all marks are dense
  since complementary arcs at stage $l$ have limiting diameters
  at most $2^{-l}$ by W §3 and $f$ has no pauses. Bracketing by
  these marks proves convergence of the lifted times. This works
  simultaneously at finitely many visits.
* On a finite subdivision use different stages by splicing at
  free patches. Choose transverse hits off all gates on the later
  circuit, hence on true portions for late actual indices. They
  belong to the ancestor at the very same positions. No new join
  is needed. By freeness the first-limit positions are exact and
  the times converge by uniqueness on the walk. Reparametrize
  linearly on the pieces. On later pieces the errors tend to zero
  with the later stage even with the coarser one fixed. Records on
  spliced paths still give the finite trace chains, since there
  are only finitely many joins. We may apply this construction
  independently for the slots since no order on the actual curve
  is required.

We use a box with variables $Y,Z,b,c$, meaning the respective
passage parameters. On one $c$ face the degree of (3) in the
first three parameters is odd. Other than that face, call the
faces where roots have not been excluded exits. Give opposite
signs to the initial face and the exits at roots. In the short
parameters put
$$
                       \mathcal D=\{(b,c):B(b)=C(c)\}.
$$
For disjoint arm times this compact set and its two time projections
are totally disconnected by the dense free visits of multiplicity
one. The common positions are totally disconnected too, by
C Theorems 5–6 and absence of retracing. The same assertions hold
if the two arms share their initial position at zero, by first
working off zero.

**Sign rule.** Give continuous signs also on $\mathcal D$,
compatible with the face prescriptions. Some link meets opposite
prescriptions. This holds for iterated limits of the short stages
with all clearances and prescriptions in the resulting limit.

Indeed remove the interiors of disjoint compact neighborhoods
shrinking to the prescribed sets. For fixed neighborhoods the
remaining first-limit roots have both diagonals bounded below for
all sufficiently late short stages in the specified order. If
components bridge the neighborhoods for arbitrarily small choices
and arbitrarily late stages we have the link, taking successive
limits and then shrinking the neighborhoods sufficiently slowly.
Otherwise at suitable fixed stages use clopen separation on the
compact remainder, extending the signs and retaining them on the
neighborhoods. Extend to a real fourth function on the product
with records as in C §5. By compactness it avoids zero at actual
roots and gives the prescribed face signs. This contradicts the
odd degree, by continuation from the initial face. This argument
uses links closed under the indicated diagonal selections.

In particular if each link sees at most one pair in $\mathcal D$,
either a link reaches an exit from the initial face or two links
from the respective prescriptions reach the same pair, allowing
a direct contact. Indeed the two compact subsets of $\mathcal D$
reachable in this way could otherwise be separated by clopen signs.
The same holds with common positions in place of pairs when each
link sees at most one common position.

### 2. The unmarked parts of a network

A **mark** uses a long gate with its opposite slot on the same
listed line through that gate. In a network its direction is $e$.
This follows from G §6, also on an attached assignment, since
a tangent long gate there requires a zero long level with the
opposite at the frame origin. The short positions are reflected
in the marked line. At fixed long stages only finitely many lines
are eligible.

By T §5 on a family without marks, the short projections are fixed
or on the supports of one principal assignment or in a tree with
one main line and attached perpendicular segments. We can fill in
the bounded interval along the main line between the projections
of all attachment points. This holds also in limits. Indeed long
enough support intervals admit only finitely many supports as in
IV §4, and in the tree the attached segments in a limit can be
merged at each foot with lengths tending to zero at distinct feet.
A simple connection in it has at most three segments. With exact
short times on two disjoint arms the projections are injective on
their intervals of times, since any return repeats an arc. They
have at most one common position since otherwise they repeat the
interval between two positions on a single support or in the tree.
This applies also to principal families with marks.

Consequently **no limit of unmarked or principal families can
contain the pair of zero times and a pair of positive times**.
Both short slots would move. The tree or a line gives an initial
straight segment, excluded by Part VII. On a common smooth branch
there is at most one germ through zero in a quadrant, giving
retracing. This consequence permits diagonal limits and varying long
stages.

Here are more precise properties for an unmarked connected **part**
of a network. Use $e$ as horizontal, including in limits along
convergent directions. Besides fixed short positions we have the
following alternatives.

* The short positions are on horizontal and vertical lines of a
  mixed assignment or in a tree with vertical main line. At
  limiting direction $u=e$ both are on the same vertical, and
  each short projection contains the intervening vertical segment
  between any two such members.
* The short positions are on one nonlinear rectangular hyperbola
  of a mixed assignment, the long positions on perpendicular
  lines. At $u=e$ the short positions are reflections in the
  horizontal through the frame origin $o$. Their tangents on the
  support differ from the perpendicular to $u$ by at most
  $\arcsin(k/h)$ at a principal tuple.

Indeed apply T §5 retaining alignment in the ambient network.
A moving one-gate principal part fixes its assignment by all
three moving nongate slots, with the gate's support fixed by
genericity. Any off-direction such part is attached and mixed.
At direction $e$ the zero pair of an aligned mixed assignment
has one position at the origin, leaving only finitely many
possibilities with one generic gate fixed. Motion confined to
that direction is thus mirror motion. Without a long mark any
such short motion has both short positions on a common vertical.
An interval changing only the long length leaves the short pair
as at its attachment.

For the first alternative note $|B_x-C_x|\le2k|\sin\angle(u,e)|$
in this frame. One slot is on the vertical and the other on
it or on a perpendicular. Thus the assertion at $u=e$ passes
to limits, using connectedness in the tree. For the second,
when short motion persists fix the conic by finiteness.
With $M=(B+C)/2$ and $J$ reflection in a frame axis we have
$|M-o|=h$, $J(M-o)$ parallel to $u$, and the normal direction
at $B$ is $J(B-o)$. This gives the claimed angle bound, also
at $C$. At an interval changing only the long length use the
attachment with those same short positions. At $u=e$ the two
long ordinates equal $o_y$, also in limits since their deviations
are bounded by $2h|\sin\angle(u,e)|$.

### 3. Between marks

The following separation argument will be used repeatedly. In
a link from networks with fixed long stages and fixed $e$, label
every member with $u=e$ and midpoint on one of the finitely many
horizontal long gate lines by that line. This contains all limits
of marks. If a compact set containing the labeled members is
partitioned into two nonempty compact classes, some limit of
unmarked connected parts meets both. Indeed take disjoint closed
neighborhoods of the classes, and in the approximating families
take connected crossings between them outside their interiors by
clopen separation. With fixed neighborhoods these crossings
eventually have no mark. Shrink the neighborhoods sufficiently
slowly. We use this also with the classes at fixed stages containing
all actual marks.

Two consequences at fixed stages are particularly useful.

1. If there are different marked lines, two distinct such lines
   have marked tuples with both short pairs on a single perpendicular.
   The respective intervening segments belong to the short
   projections, and one has at least the separation of the lines.
2. If there is just one marked line $L$, between any two marks the
   $B$ projection contains a continuum joining their $B$ positions
   whose reflection in $L$ belongs to the $C$ projection.

For the first assertion partition the marks by their lines. The
nonlinear alternative of §2 gives just one midpoint height at the
two ends of the unmarked crossing limit. Thus we have the vertical
segments, with the size bound by averaging. For the second consider
the compact intersection of the $B$ projection with the reflection
of the $C$ projection. If two marked positions belonged to distinct
components use a clopen separation there to partition the marks.
The unmarked crossing limit again supplies the joining interval
and its reflection. On the vertical use the two corresponding
segments. In the nonlinear case the conic is invariant under the
reflection, and the branch intervals between corresponding
endpoints are reflections. This proves both assertions.

## IX. Pairing across a straight traversal

We isolate a consequence of Part VIII independent of the angular
behavior of the arms. Take fixed long stages, networks of one fixed
symbol $e$ called horizontal, and a compact time interval $I$
strictly inside a straight traversal of $B$. Assume its line is
oblique, meaning neither horizontal nor vertical, and $K$ has no
horizontal or vertical ray at interior positions of this traversal.

**Pairing lemma.** Use a short stage $l$ in disjoint small closed
windows about the nonfree positions in $I$, strictly inside the
traversal, with ends in free straight interiors. On $C$ we may
also use $l$ on closed windows strictly inside oblique straight
traversals. Elsewhere use a later short stage $m$, splicing as
in VIII §1. Take $m\to\infty$ first and then $l\to\infty$.
If connected parts of the networks have $b$ range exactly $I$,
the limiting $c$ range contains a traversal of the reflection of
the whole $B(I)$ in a single horizontal long gate line.

### 1. The possible break in a reflection

On a nonconstant connected part where one short position, say $B$,
is in a free oblique interval, $u=e$ throughout. Otherwise a
nonconstant part off $e$ uses an aligned mixed assignment, impossible
since $B$ would move on its assigned support or be a gate there.
The midpoint height $v$ is constant on the part. Otherwise cross a
compact height interval avoiding all long gate heights. Only short
gates remain, hence $B_x=C_x$ is fixed by finiteness. Then $B$ is
fixed and $C$ moves vertically. This requires $B$ to be a gate
on a listed vertical, contrary to genericity. When $B$ moves at
fixed $v$ the line $y=v$ carries a long mark, since short gates
alone would again fix $B_x$.

In the final iterated limit let $M_i$ be the compact set of
$(b,c)$ at labeled members of height $v_i$ as in VIII §3. Denote
reflection in that line by $R_i$. Thus on $M_i$
$$
                         C(c)=R_i B(b).
$$
Each component is a point or the graph of a homeomorphism of
closed intervals, by injectivity of $B$ and of a straight traversal
on $C$. Each endpoint of $I$ is attained in some $M_i$. Otherwise
separate that end from the labels and the other end by VIII §3.
An unmarked crossing limit cannot move $b$, since no possibility
of VIII §2 in this network contains an oblique interval.

Such an unmarked limit joining two labeled members either has
the same parameter pair at both or gives a vertical traversal on
$C$ from $R_i p$ to $R_j p$ with $i\ne j$, at one fixed $p=B(b)$.
Indeed use VIII §2 and injectivity on a support or tree.
In the latter case $p$ is nonfree by the constant-height observation
above. Only finitely many pairs can be joined this way. The nonfree
positions are finite by C Theorem 5, and for two specified distinct
positions there is at most one such vertical traversal by S.

These finitely many steps and the components of the $M_i$ connect
the ends of $I$. Indeed the $M_i$ are disjoint since $v$ is read
from the two positions. Identify the indicated pairs of components
of their compact union. The resulting component quotient is still
totally disconnected, since finitely many identifications can be
respected by clopen separation of distinct classes. Any nontrivial
partition would contradict VIII §3. Thus unless one component
projects onto all of $I$, an oblique traversal on $C$ is incident
to one of the vertical steps. The step must start at an end of
the oblique traversal, since an interior time has horizontal
displacement on both sides.

### 2. Why this break cannot occur

Read $C$ from the oblique traversal to the vertical one, meeting
at $Q=R_i p$ at time $c_*$. Take a small interval $[a,d]$
about $c_*$, with ends interior to the respective traversals,
missing all the stage $l$ windows on $C$. This is possible since
the corner is interior to no straight traversal. Choose it so both
$C(c)$ and $R_i C(c)$ are free oblique interiors for $a\le c<c_*$.

Take connected crossings of $[a,d]$ in $c$ from the given families.
Keep $l$ sufficiently large and **fixed** and take an $m$ limit.
Now $C$ is exact throughout. All occurrences of $B=p$ are strictly
inside the coarse window for $p$ by injectivity and small errors.
Thus only a fixed finite gate list missing $p$ is eligible there.
Every member at $c=a$ has label $i$. Indeed take components from
approaching members across a small $c$ strip at $a$ in the free
oblique piece. The $C$ position moves at late stages, giving a label
by §1. As $l$ increases only $i$ is possible since $B_x=C_x$
determines the unique point of $B(I)$ and the finite list of lines
was fixed before $l$.

Take $c_*<t<d$ arbitrarily near $c_*$ with $R_i C(t)\notin K$,
possible by absence of a vertical germ at $p$. Separate label
$i$ with $a\le c<t$ from all other labels and $c=d$ in this
$m$ limit. These prescriptions are compact. An unmarked limit
joins them by VIII §3. It cannot end at the same label.
Otherwise $C$ traverses a vertical interval through $C(t)$, since
an oblique interval on the unmarked limit is impossible. Then
VIII §2 places the intervening vertical segment in the $B$
projection too, including $R_i C(t)$.

Let $t\downarrow c_*$ still at fixed $l$. If the first end of
the limiting unmarked crossing has $c<c_*$, no $C$ motion is
possible and another label requires a vertical $B$ segment at a
free oblique position. Thus this end has $C=Q$, $B=p$. Changing
label or reaching $d$ requires the tree or perpendicular lines
of VIII §2, since in the latter case $C$ moves vertically.
Then $B$ is fixed at $p$, or a horizontal or vertical germ at
$p$ results by following the simple connection. Hence $C$ must
move vertically.

But this last motion is impossible at fixed $l$. Each long gate
$g$ requires $|C-g|=|p-g|$. Cross a compact smaller vertical
interval avoiding the finitely many possible positions, using the
exact $c$ coordinate. No $B$ gate is possible near $p$. On the
approximating connected crossings only $C$ gates remain, fixing
$C$ by finiteness. This contradiction proves the pairing lemma.

## X. Distinct limiting directions

From now on assume no geometric ray in the occupied quadrant from
zero, by Part VII. In particular each punctured arm is off either
specified ray or visits it arbitrarily near zero without traversing
any initial interval there.

Suppose the arms have limiting angles $\alpha>\beta$ in the
first quadrant, and put $\phi=(\alpha+\beta)/2$. Use Part II
with the limiting directions of $B,C$, respectively, taking the
upper side of the bisector. Fix $0\le b\le b_*$ small and then
$c_0>0$ sufficiently small. The degree at $c_0$ is odd. In (3)
both $Z$ ends and $b=b_*$ stay clear for $0\le c\le c_0$
on the walk. Indeed the $Z$ ends at $H=\tau$ are separated
from $Y$ except possibly if $Y$ reaches this same level.
The disk contacts have $U>\tau$ and are interior visits of
the chosen $Z$ interval, so the whole intervening $Y$ is
strictly above this level. At a $Y$ end the only possible
roots have both short positions zero by the disk argument.
The direction $u$ at roots is above $\phi$ with fixed slack.
Choose the short angular windows disjoint and sufficiently
small compared with this slack.

Use stage $n$ for $Y,Z$ with the two $Y$ ends exact in the first
limit by VIII §1. After fixing $n$ large take $0<c_1<c_0$ and
a sufficiently late short stage $m$ on $[c_1,c_0]$ and the
$b$ interval. There are no short coincidences for this test,
since the exact angular windows are separated and $C$ is
bounded away from zero. Thus at these fixed stages a family
joins $c_0$ to $c_1$, $b=0$ or a $Y$ end, by the same continuation
as in VIII §1. We choose errors on short slots arbitrarily small
compared with $\min_{[c_1,c_0]}|C(c)|$.

### 1. Alignment at shrinking slots

Consider sequences with $n\to\infty$, any choices of $c_1$ and
$m$ sufficiently large afterwards with relative errors tending
to zero. At the first pin both short slots stay away from zero.
At an exact root where either vanishes both vanish by the
quadrant inequalities of II §2. Suppose there are witnesses
on these families where both tend to zero.

No principal subfamilies can connect these witnesses to short
pairs bounded away from zero by VIII §2. Thus we have networks
and by T §4 their symbols stabilize exactly at some $e$ after
subsequences. The hypotheses hold since the first pin supplies
positive area and the short positions move. The symbol occurs
in each network, so its angle is above $\phi$ with slack and
at most $\pi/2$. Equality with $\pi/2$ is impossible. At a walk
root of that direction both long abscissas vanish, hence so do
the short ones. Equal heights of the shorts then force both
zero by angular separation. Consequently, above any fixed small
threshold for $|B|+|C|$, all directions would stay off the
symbol. The components from the first pin down to such thresholds
would be principal. Letting the thresholds decrease slowly gives
the prohibited principal connection. Hence
$$
                         \phi<\arg e<\pi/2 .
$$

At the witnesses $u$ must tend to $e$. Otherwise restrict to a
closed angular neighborhood of another limit missing $e$ and take
components from the witnesses reaching its boundary. They use single
aligned mixed assignments. Both shorts tend uniformly to zero there
by the same principal exclusion. Both long slots therefore move
macroscopically by the variation of direction and their length
bound, and have opposite limiting images. Fix their supports by
IV §4. Perpendicular lines are impossible and the common hyperbola
must be centered at zero. Its short lines are through zero along
$e,Je$. This contradicts the limiting angle $\beta$ of the
nonzero $C$ positions, using the relative errors.

It follows that uniformly at late stages on these families
$$
                        \eta|C|\le |B|\le M|C|
$$
for some $\eta>0,M<\infty$. The upper bound follows from the
positive projection margin on the directions near $\alpha$ and
the error bound. Failure of the lower bound gives the shrinking
witnesses just treated. The positive limiting projection of the
unit $C$ direction on $e$ contradicts the ratio tending to zero.
This also excludes $b=0$.

### 2. The two kinds of exit

Suppose a $Y$ end at $V$ is reached along such a sequence.
Both short positions tend to zero by the disk exclusion. Then
$e=\operatorname{dir} V$, exactly the symbol at late steps, and
$Y=V$ exactly at that end. On the families
$$
                  (B+C)\cdot Je\ne0\quad\text{whenever }u=e,
 \tag{16}
$$
since otherwise $B,C$ would reflect in $\mathbb R e$ and the
angle of $e$ would be close to $\phi$ by the ratio and angular
windows. Thus $u\ne e$ at this exit. It lies on an aligned mixed
assignment connected in plane tuples to a mirror with the indicated
direction and a germ on its line, by G §6.

If the short slots use perpendicular lines the frame origin is a
short position at attachment, hence nonzero. These origins tend to
zero since each is obtained from one coordinate of each short slot
at the witness. The long conic has a germ at the exact $-V$.
Indeed localize in a ball about the witness missing $e$ and take
a nonconstant connected part out to its boundary. The slot moves
on the support, or if constant it must be a gate there since two
fixed slots on an assignment allow only finitely many completions.
In the latter case use genericity, with agreement of assignments
at multiple-gate nodes by G. Infinitely many such germs through
$-V$ with different centers contradict C §9a.

If the long pair uses perpendicular lines, the one along $e$ is
the mirror line at attachment. The position $-V$ cannot be on it
by (16) at the attachment. Thus it is on the perpendicular, at
abscissa $-|V|$ in coordinates along $e$. At attachment this slot
is at the frame origin, whose ordinate is that of $Z$ at the
witness. These ordinates tend to zero and are nonzero since
$u\ne e$. Hence whole vertical segments to $-V$ occur in $K$,
with horizontal mirror germs at the origins. Pass to a subsequence
of origins strictly inside one segment, contradicting C Theorem 5.

Fix $n$ large enough for these exclusions, before taking $c_1$
small. Choose $0<c_2<c_0$ so small that for $c\le c_2$ none
of the finitely many long gate lines missing zero can contain
the midpoint, by the ratio bound. A line through zero cannot
carry a mark either, by the same angular margins as in (16).
Thus in a family reaching $c_1<c_2$ take an unmarked connected
crossing of $[c_1,c_2]$. As $c_1\downarrow0$, with $m$ sufficiently
late after each choice, this gives both the origin pair and two
positive times in an unmarked limit, impossible by VIII §2.
Distinct limiting directions are excluded.

## XI. Equal limiting directions force monotone heights

Suppose the two arms have the same limiting unit direction $q$.
Take $q$ horizontal and write $x,y$ in this frame, reversing $y$
when needed. We show $y$ is monotone on each sufficiently short
arm, the two senses allowed to differ.

### 1. A horizontal box

If monotonicity fails on an interval with $x>0$ and $y$ of one
strict sign, orient so $y>0$. Take a compact subpassage $Z$
with equal end heights and all interior heights strictly above
or all strictly below this level. Cut between the height at a
strict middle witness and those at the two outer witnesses.
Close by the horizontal chord. On the indicated side there is
an open odd disk by a unique free visit. On a horizontal through
it use the sliding disks of II §1, from the far right and from
the odd point moving left, obtaining contacts $V_0,V_1$ with small
rightward displacements entering opposite parities. Use $Y$ between
the selected visits and (3) on the resulting box.

The direction $u$ stays in a compact sector inside $(0,\pi/2)$.
Both short projections have uniform positive margins per unit
length on $u$ when the arms are sufficiently short. Take
$0\le b\le b_0$ small and then $0<c_1\le c\le c_0$ with
$c_0$ sufficiently small. Both $Z$ ends are clear by height
separation from $Y$, both $Y$ ends by the disks and both $b$
ends by the projections. The degree at $c_0$ is odd as in II §2,
interpolating $B+C$ to a small fixed multiple of $q$ and eliminating
the scalar test. We keep $k<h/2$.

If neither arm has straight traversals sufficiently near the start,
use this box with $Z$ in one of those tails, taking all stages to
infinity together after the pin choices. A link with nonconstant
plane motion and a positive member must come from principal
assignments. Indeed the argument of T §4 excluding varying
alignments applies also to a fixed symbol when none of the four
passages has straight intervals. To recall it, an aligned mixed
part with a positive member and limiting motion would give a
straight traversal. If the two line slots were constant, they
would confine the others to a line too. Thus by boundary bumping
off the limiting symbol all positive members of a network limit
have that direction. Take a nonconstant positive subcontinuum
with the fewest moving slots. At least three move, since two
fixed opposite positions force a line and two adjacent positions
and the direction determine the tuple up to finite choice.
Use simultaneous free patches without straight intervals in the
moving slots, as in T §4. A moving one-gate mirror or attached
part in those neighborhoods would need a moving or gated position
on a line in one of those patches, impossible.

Thus each link meets $\mathcal D$ at most once by VIII §2, or
directly by total disconnectedness for all-degenerate links.
Use VIII §1 and let $c_1\downarrow0$. At the near face both short
times tend to zero and at the far face both stay away from zero.
Either a single link or one of the two links via a common pair
has in the limit both the pair of zero times and a pair of positive
times, since the two positions vanish together by the projection
bounds. This is impossible by VIII §2.

### 2. Many tests with the same long passage

Suppose now that at least one arm has straight traversals arbitrarily
near zero. We may use the horizontal box anywhere in $x,y>0$.
We explain how to confine all long marks to prescribed disjoint
angular windows in any finite number of tests with the same $Z$.

Call a contact ordinary here if $K$ is locally a straight interval
through it. The sets of directions of the other contacts can be made
disjoint between tests. Indeed on each of finitely many previously
chosen rays the heights of nonordinary positions have nowhere dense
closure. Use the closed line section, C Theorem 5 inside its
intervals, and height as coordinate. Thus choose the horizontal
through the odd region avoiding those closures and take the disks
small enough to retain avoidance. Give the nonordinary contacts
small closed angular windows with their unions disjoint between
tests, all strictly inside $(0,\pi/2)$.

For each test fix a late stage $n$ for $-Y$, exact at its two ends
by VIII §1. Use $n$ on $Z$ too except near **all** preimages
of nonordinary contacts. Cover those preimages by interiors of
finitely many closed time intervals inside $Z$, with free cuts
and directions strictly inside the appropriate windows. There
splice in a later stage $N$. Choose $n$ first so the unrefined
portion of $Z$ stays away from the nonordinary contacts. Near
an ordinary contact $K$ lies on a line not parallel to $q$.
Indeed the walk traverses the line at this interior visit and the
disk contains a small displacement along $q$. Thus a small nonzero
displacement in a narrow cone about $q$ is excluded, also throughout
interpolation to the exact walk since nearby positions lie on this
same line in the first limit. Keep the strict projection margins
and the end-height separation.

After the $n$ choices take $b_0,c_0$ sufficiently small for all
tests. Choose $N$ sufficiently late **after** $c_1$ but before
the short stages. The $Y$ ends now stay clear during interpolation
to the walk. On the refined portions we have arbitrary accuracy
relative to the minimum nonzero displacement after $c_1$ is fixed.
Thus all clearances and the degree persist. A mark at an unrefined
gate would need a line in a fixed finite list. Lines missing zero
cannot contain the midpoint by the small arm choice. Those through
zero cannot reflect the two short directions near $q$ since $u$
stays strictly between the axes. This applies at late short stages,
by the projection margins after fixing $c_1$. Thus every mark
has direction in a window of this test, using the $Z$ position
on a refined portion and smallness of $B+C$.

### 3. First straight traversals

Use 4000 tests, a convenient absolute bound. On each arm without
arbitrarily early straight traversals shorten to have none.
For small $a>0$ on each other arm take the **first** maximal
straight traversal of length greater than $a$, in its compact
short range. Only finitely many qualify by uniform continuity and
injectivity on a line. Take an inner closed interval $I_B$ or
$I_C$ of length still greater than $a$ in the plane. Call the
later endpoint the stop, using infinity for a missing stop.
All finite stops tend to zero in time as $a\downarrow0$. Indeed
any fixed early traversal eventually qualifies, and an initial
straight germ is excluded by Part VII.

The times at the far face $c_0$ have common positive lower bounds,
and at $c_1$ tend uniformly to zero with $c_1$, by the projection
margins. Choose $a$ small so finite stops precede the far-face
times, and then $c_1$ so near-face times precede the chosen inner
intervals. On $\mathcal D$ prescribe the near sign if both times
are before their stops, the far sign otherwise. This is continuous
and agrees with the face signs since S precludes coincidences in
either chosen interval.

A link between opposite signs cannot be principal or unmarked
for sufficiently small $a$ and then $c_1$. Such a link cannot
join distinct pairs on $\mathcal D$ by VIII §2. On each arm
with a finite stop it projects onto at most three successive
support intervals. No such chain goes from times arbitrarily
near zero to any fixed positive time on this arm. Otherwise
take limits of the division times and use the first surviving
interval. Overlap fixes the support by finite intersection,
giving an initial straight or nonlinear germ. Neither is
possible since straight intervals occur arbitrarily early but
no ray starts at zero. Thus from the far face these links cannot
reach even the finite stops for small $a$, and from the near
face they cannot get as late as any finite stop for small $c_1$
after $a$.

Exclude directions $e$ making either first traversal horizontal
or vertical in its frame, or giving a horizontal or vertical ray
anywhere in its interior. By C Theorem 5 at most 77 nonfree
positions per traversal need checking. By J §1 if any additional
ray occurs there are at most six rays, hence at most 12 exclusions
per position. If both traversals exist exclude also directions
reflecting one line direction to the other, costing at most two.
Thus fewer than 4000 directions are excluded and some test has
windows avoiding them all.

For this test use the short windows of Part IX about the nonfree
positions in the two chosen intervals, and only the finer stage
on an arm without such an interval. The order of choices is
$n$, short ranges, $a$ and stops, $c_1$, $N$, then $l$ and $m$.
By VIII §1 some link meets opposite prescriptions. It comes from
networks with marks by the preceding exclusions, so take a fixed
symbol $e$ among the finitely many long gate directions, first
at fixed $l$ then as $l$ increases. It lies in a chosen window.

At the near prescription both times precede the chosen intervals
when present, by S. At the far prescription at least one time
is past a finite stop. In the approximating families restrict to
the rectangle up to both stops, using the full range for a missing
stop. The component from near the first witness reaches a finite
stop by boundary bumping, say the $B$ stop after subsequences.
Take a connected crossing of $I_B$ inside this rectangle confined
to $I_B$ in $b$. The pairing lemma forces in the $C$ prefix
through its stop an oblique traversal of length greater than $a$
reflected from $B(I_B)$ in direction $e$. Thus $C$ has a first
traversal and it contains this reflected interval. No earlier
traversal qualifies and no later one can meet the prefix through
an interior time of the first. This contradicts the exclusion of
the reflecting directions.

In both cases $y$ is monotone on each interval of strict sign
on a sufficiently short arm, with $x>0$. A component of nonzero
height cannot have zero at both ends. Hence there is at most one
such component, reaching the outer end. Part VII excludes an
initial interval of zero height. This proves monotonicity and
strictly nonzero height on both punctured short arms.

## XII. A height estimate at a common direction

Continue with monotone heights on both short arms. Each arm
is simple, since a return would require a horizontal reversal.
Each height section is a point or a horizontal interval, nontrivial
for at most countably many heights. Two arms meet at most once
on each common height, since otherwise they repeat a line interval.

### 1. A cut for directions away from both axes

Consider (3) with $u$ of angle in $[\alpha,\pi/2-\alpha]$,
$\alpha>0$, and $\arcsin(k/h)<\alpha/2$. Take the long stages
fixed before the short stages tend to infinity. Suppose at the
initial pin $c_0$ both short positions stay away from zero.
Suppose at every exit both tend uniformly to zero as the long
stages increase and $c_1\downarrow0$. We prove these hypotheses
incompatible with odd degree and the sign rule of VIII §1.

On each short arm take the measure $|dy|$, of mass the height
range on any subarc. Equivalently use Lebesgue measure on the
heights with unique position. On any network link let $T_B,T_C$
be the projected subarcs and $p(X)=e\cdot X$ for the limiting
symbol $e$. We claim
$$
      \max(\operatorname{osc}_{T_B}p,\operatorname{osc}_{T_C}p)
              \le K_\alpha\big(\operatorname{osc}_{T_B}y+
                                \operatorname{osc}_{T_C}y\big).
 \tag{17}
$$
The same estimate holds on limits of connected parts of the
networks, using the ambient symbol.

Take an interval $I$ of length $d$ strictly inside the $p$ range
of $T_B$. In the families take connected crossings of $I$ in the
corresponding $p_j(B)=e_j\cdot B$, staying in that band. For $d$
sufficiently small depending on the fixed long stages, the sum of
the two measures on $T_B,T_C$ restricted to $p\in I$ is at least
$c_\alpha d$. To see this use subsequences in the following
alternatives.

* If an unmarked subband of width $d/8$ exists, take unmarked
  crossings of a slightly shorter one. The limiting $B$ arc has
  $p$ range at least $d/16$. In the tree or perpendicular lines
  of VIII §2 it has at most three segments in directions $e,Je$,
  each of length at most its height range divided by $\sin\alpha$.
  On a nonlinear short support use the tangent estimate of VIII §2.
  The tangents stay at least $\alpha/2$ from horizontal modulo $\pi$,
  giving the same bound with $\sin(\alpha/2)$. Both estimates
  give the assertion.
* Otherwise two marks have $p_j(B)$ separated by at least $d/2$.
  If the crossing has only one marked line $L$, use the joining
  continuum and its reflection in VIII §3. Both stay in the
  band. Take limits with $L$ fixed. The sum of their height ranges
  is at least $d\sin\alpha$ since
  $y(X)+y(R_L X)=2\sin(\arg e)p(X)+\mathrm{const}$.
* If there are different marked lines, some short projection contains
  a segment perpendicular to $e_j$ at least as long as their minimum
  separation $\Delta>0$ by VIII §3. Its projection value is that
  of a mark in the band, even in the $C$ slot. The limit has height
  range at least $\Delta\sin\alpha$, sufficient for $d\le\Delta$.

Divide any compact inner interval into sufficiently short intervals
and use slightly shrunken disjoint ones. Adding gives (17).

Let $\mu$ be the sum of the two full short arm measures projected
to $x$. We have $\mu([s,2s])=o(s)$ as $s\downarrow0$ since
$|y|=o(s)$ there on each arm by the common direction. Fix
$\epsilon>0$ small compared with $\sin\alpha/(1+K_\alpha)$.
For all small $s$ a positive measure of cuts $\lambda$ in
$[1.4s,1.6s]$ satisfy
$$
          \mu([\lambda-\rho,\lambda+\rho])\le\epsilon\rho
                       \qquad (0<\rho\le0.3s).                 \tag{18}
$$
Indeed finitely cover any compact subset of the bad set by
slightly enlarged witnessing intervals. Choose disjoint intervals
whose triple dilates cover the originals to bound its length by
$O(\mu([s,2s])/\epsilon)$. Strict witnesses may be enlarged,
since the largest radius is already excluded for small $s$.
Choose such a cut with neither arm meeting at that abscissa any
listed line of direction in the prescribed angular sector. For
each such line a density point of the abscissas of intersection
would give heights of measure at least $(1-o(1))2\rho\tan\alpha$
there, contradicting (18). Use countability.

No network link with nonconstant short projections, meaning at
least one moves, can have both projections meet this cut. If
both projections stay within $0.3s$ of it in abscissa, take
$\rho$ the greatest deviation. For $\rho>0$ the projection
attaining it has $p$ range at least $(\sin\alpha-\epsilon)\rho$
by (18), while (17) bounds it by $K_\alpha\epsilon\rho$.
If $\rho=0$ the heights are constant by (18). Otherwise, when
the projections leave this band, start at a member with
$x_B=\lambda$. Equal projections on $u$ give
$$
           |x_B-x_C|\le\cot\alpha (|y_B|+|y_C|).
$$
Thus $x_C=\lambda+o(s)$, taking both short angular windows narrow
at the outset. On the approximating families take connected parts
from approaching members to the first boundary
$\max(|x_B-\lambda|,|x_C-\lambda|)=0.3s$ by boundary bumping.
In the limit the $p$ range of one projection is at least
$(0.3\sin\alpha-o(1))s$, contradicting (17) and $\mu([s,2s])=o(s)$.

### 2. Assigning signs at the cut

Use the near sign on common positions of abscissa below the cut,
the far sign above. A network link cannot join the two strict sides
when both short positions are on the indicated side at each witness.
By VIII §2 no principal link from the initial face can reach
common positions tending to zero or any exit in the stated limit.
Thus choose $s$ small enough that these links cannot even reach
common positions at $x\le3s$ for sufficiently late long stages
and small $c_1$. With $s$ now fixed no principal link from an exit
can reach a common position at $x\ge s/2$ either, by the same
limit argument. Take the initial prescriptions above $3s$ and
the exits below $s/2$ for both short abscissas.

For fixed long stages and $c_1$ a neighborhood of equality
$x=\lambda$ in the common positions is incident to no link joining
two different common positions. Indeed every such link requires
networks with marks, by VIII §2. A sequence approaching equality
gives another network link retaining a mark on the fixed finite
list even if the positions coalesce. Its short projections must
be constant by §1. A mark then puts their common position on an
excluded listed line. Also no network link can connect from this
neighborhood to a prescribed face, after shrinking the neighborhood,
by the same compactness and §1. Take a clopen subset of common
positions containing equality inside this neighborhood and
$s/2<x<3s$. Give it the near sign and use the strict rule on
the complement. No link meets opposite signs, contradicting
VIII §1. This proves the cut assertion.

### 3. Peaks and horizontal intervals

Apply the cut assertion to the horizontal box of XI §1, now
anywhere with $x,y>0$, and likewise with $y$ reversed. Take fixed
long stages increasing and the short limit at each, allowing
exits also at rough long ends. The first pin is fixed before the
long stages. The long sector margins and the length inequality
hold by shortening the arms. At every exact end root a nonzero
displacement is impossible by the disks or height separation.
The projection margins make the short positions vanish together,
so the exit hypotheses hold by compactness. This excludes all such
boxes.

If $q$ is interior to the quadrant we are done. Then $x>0$
on the whole open excursion. A visit with $y\ne0$ supplies the
box by cutting a component above a positive level after choosing
the sign. Thus we may take the occupied quadrant to be $x,y\ge0$.
Heights are strictly positive on the two short punctured arms
and nondecreasing out from zero.

On a compact passage in $x,y>0$ with nondecreasing height there
can be no rightward horizontal traversal at an intermediate height.
Suppose there is one. Take a free inner point $V_0$ of it. Use
for $Z$ a subpassage with end heights strictly below and above,
closing on the left by horizontal extensions and a vertical segment.
Immediately above $V_0$ the parity is odd. Indeed at nearby higher
levels with unique hit the crossing is to the right by the plateau
order and contributes one. At another strictly intermediate level
slide a shrinking disk from the right as in XI §1, obtaining an
exterior contact $V_1$ with a strict sector about the rightward
direction. Take $Y$ between the contacts, separated in height
from both $Z$ ends. The same degree and cut apply. Nonzero $B+C$
is directed right and has strictly positive ordinate. At $V_0$
it enters the odd side, at $V_1$ the even disk. For the homotopy
replace it by a fixed small vector directed right and slightly
up, retaining the $b$ signs. The closure stays clear, and any
additional exits at the long ends in the approximations again
have both short positions tending to zero. This proves the
assertion.

## XIII. The common direction at a quadrant edge

### 1. Two exact contacts at low heights

Follow $z$ from its start to its first subsequent visit to height
zero, possibly the final zero. This positive-height portion has
two end passages of nondecreasing height when directed from
their respective ends into the portion. At the original zero
this was proved in Part XI. At another zero of height we have
$x>0$ on a neighborhood, so a failure would give the excluded
box of XII §3. Use heights so low that the rest of the portion
stays above them.

At a height with one position on each end passage and distinct
positions there is a fixed left-to-right order, independent of
the height. Otherwise choose two levels witnessing a reversal and
trim the stage Jordan passages to crossings of the intervening
horizontal slab. The hits at either end of the slab converge
into small neighborhoods of the respective unique positions.
In a sufficiently wide rectangle alternating ends force intersection.
Such simple distinct levels are dense, by the countable plateau
levels and the totally disconnected common positions. Indeed the
projection of the latter on height is injective, since horizontal
intervals cannot be shared.

On each end passage take an interior position $V_i$ in a free
graph arc at these low positive heights such that sufficiently
short rightward displacements at small **strictly positive**
angles enter the right side of the passage oriented upwards.
On an arc of nonconstant height use an interior differentiability
point with strictly positive height derivative in its oriented
graph parameter, by absolute continuity. The height then has a
unique hit on this passage. On a horizontal arc use XII §3,
which gives a leftward traversal so the right side is above it.
Both contacts may be taken with positive abscissa by choosing
sufficiently close end passages.

Take $Z$ between cuts in the two passages well below both
contact heights, closing by a chord below them. The right sides
at the contacts have opposite parities. At a simple distinct
level each crossing contributes one, so the parity immediately
to the right of the left passage is odd and that to the right
of the right one even. This also computes the parity at the
chosen visits. For a leftward plateau the upper limit on its
passage is left of the chosen abscissa. If the other passage
is on the right, its entire section at this level stays to the
right of the contact by taking simple levels from below and
using connectedness and freeness. If it is on the left use
levels from above. This proves the assertion just above the
plateau. At a differentiable crossing use the unique height hit
and the two local sides.

Take $Y$ between the same visits. Its heights are bounded below
away from zero and the $Z$ cuts can be lower still. On (3) with
short arms as before arrange
$$
     \theta=\arg u>\theta_*>0,\qquad
     \arcsin(k/h)<\theta_*/4,\qquad k<h/2 .
$$
Take $b_*$ small, then $c_0$ sufficiently small. The degree at
$c_0$ on $0\le b\le b_*$ is odd by II §2 with a replacement
direction pointing right and slightly up. Indeed the displacement
enters the indicated opposite sides at the two ends and the
scalar signs use the quadrant inequalities there as throughout
the homotopy. In particular at $b=b_*$ the sign is strict also
on the original equations for $0\le c\le c_0$.

Use a fixed sufficiently late long stage $n$, with both $Y$ ends
exact by VIII §1. Then for each $0<c_1<c_0$ take the short
stage $m$ arbitrarily late on the box $c_1\le c\le c_0$.
The $Z$ ends remain clear by height separation. At either $Y$
end all nearby $K$ positions are on the indicated free graph,
which cannot be reached by the nonzero short sum. Its ordinate
is strictly positive with margin after $c_1$ is fixed, even
at $b=0$. Thus the only exits needed besides $c=c_1$ are
$b=0$, since fixed $n$ could allow $u$ slightly past vertical.
We will use the box in both orders of choice of $n,c_1$.

### 2. Long stage before the small pin

We claim one arm has an initial graph over $x$ with arbitrarily
small Lipschitz constant. Fix $\delta>0$ small. Restrict the short
arms to angles in $[0,\epsilon]$ with $\tan(2\epsilon)<\delta$.
Suppose neither has such a graph with constant $\delta$. In
particular neither has an analytic initial line or conic germ,
since its tangent would be horizontal.

Fix $n$ as in §1 and let $c_1\downarrow0$. No limit of links can
contain $(B,C)=(0,0)$ and another short pair. Indeed below a small
threshold of $\max(y_B,y_C)$, off the origin pair, there are no
limiting marks. The finite long list excludes lines missing zero
by smallness there. A line through zero reflecting the positions
would require direction near horizontal, contrary to the lower
angle bound. Cross from a fixed small level down to levels tending
slowly to zero, first keeping a positive lower cutoff so the
approximating families have no marks on these crossings. By VIII §2
a moving short projection would give a straight or conic germ.

In fact no limit of links can contain $B=0$ and another $B$
position, and likewise for $C$. Otherwise by the previous paragraph
and compactness the $C$ heights near $B=0$ are bounded below, so
these $C$ directions stay a positive angle from horizontal.
Take connected crossings in the approximations of
$r_j\le y_B\le r$, for fixed small $r$ and $r_j\downarrow0$
slowly. Require the $B$ directions on the band arbitrarily near
horizontal by taking $r$ small and the accuracy high after each
lower cutoff. Principal crossings again give the excluded germ.

There is at most one marked line on such a crossing for small $r$.
Otherwise VIII §3 gives two marks with both short pairs on one
perpendicular, carrying a segment at least the positive separation
from the fixed finite long list. Only finitely many such
perpendiculars occur by IV §4. Smallness of $B$ forces the line
through zero, impossible by the separated short angular ranges.

There must be marks with $y_B$ tending to zero and also marks
with $y_B$ bounded below. Otherwise an unmarked crossing from near
zero to a fixed positive level gives the excluded germ. Fix the
single marked line along a subsequence. By VIII §3 the limiting
$B$ arm contains a continuum from zero to positive height reflected
in this line into the $C$ arm. Thus an initial subarc reflects
to a subarc starting at some nonzero $Y_0$ of angle
$\alpha\in(0,\epsilon]$. The reflection line is the perpendicular
bisector of $0,Y_0$. The reflected height is
$$
               (Y_0)_y-x\sin(2\alpha)+y\cos(2\alpha).
$$
On a short punctured initial arc this is less than $(Y_0)_y$
by the limiting direction. Hence it is nonincreasing in the
forward order, since the reflected subarc runs monotonically
in the simple $C$ arm. Therefore
$0\le\Delta y\le\tan(2\alpha)\Delta x$ for every forward increment.
This gives the excluded graph.

For completeness apply the sign rule to deduce the claim. Choose
$r_0>0$ below the threshold excluding limiting marks and below
$y_C(c_0)$. Some $0<r'<r_0$ is so small that no link meeting
$\max(y_B,y_C)\le r'$ reaches $\max(y_B,y_C)\ge r_0$ for arbitrarily
small $c_1$. Otherwise a limit meets the origin pair and another
pair. Take $r'$ off the closed nowhere dense set of common heights,
as in §1. Prescribe the exit sign at coincidences below $r'$ and
the initial sign above. No link joins different coincidence signs,
since such a link stays below $r_0$ and at each fixed $c_1>0$ is
unmarked at late short stages, so sees at most one coincidence.
The low coincidences cannot reach the initial face by the choice
of $r'$. A link from $b=0$ or $c=c_1$ to a high coincidence or
to $c=c_0$ for arbitrarily small $c_1$ would in the limit move
one short position from zero. For $b=0$ to $c_0$ use also the
strict $b=0$ exclusion at that pin. All possibilities contradict
VIII §1. This proves the graph claim.

### 3. The small pin before the long stage

Call the arm supplied by §2 $B$, choosing
$$
                \arctan\delta<\theta_*/4,\qquad
                K_0\delta<1,\qquad K_0=\cot(\theta_*/2).
$$
Use a short range on this graph and keep both arms in angle
$<\theta_*/4$. Fix $c_1>0$ before taking $n$ sufficiently large.
Now $b=0$ stays clear by the exact quadrant inequalities, and
at roots with fixed $n$ and late $m$ we have
$$
                 \theta_*<\theta<\pi/2,\qquad k/h<\cos\theta .
 \tag{19}
$$
Indeed on the walk $(Y+Z)_x\ge x_B+x_C>0$. If $x_B\ge x_C$,
equal projection gives $y_B\le y_C$, hence
$|y_B-y_C|\le y_C<x_C$. Reverse for $x_C\ge x_B$.
Thus $|B-C|<x_B+x_C$. Apply compactness, keeping also the
bound on $\arcsin(k/h)$ in §1.

On every link from networks the $C$ subarc satisfies
$$
               x_2-x_1\le K_0(y_2-y_1)
                          \quad\text{for }y_1\le y_2 .           \tag{20}
$$
To see this, the finitely many long lines usable for marks at
fixed $n$ give finitely many reflected $B$ graphs. Each satisfies
(20) with strictly increasing height, since a forward chord of
angle $\gamma\in[0,\arctan\delta]$ reflects to angle
$2\theta-\gamma\in(\theta_*/2,\pi)$.

On a compact subinterval of $C$ times missing all these graphs
take connected crossings in the approximations, using slightly
inner ends as needed. They are unmarked. Use VIII §2 for their
limits. In the tree or perpendicular lines the upward orientations
of the symbol and its perpendicular both satisfy (20) and neither
is horizontal. The simple subarc is monotone in height. On the
nonlinear support its tangent differs by at most $\arcsin(k/h)$
from the perpendicular to the actual long direction, so the upward
orientation points strictly left by (19) and §1, with slack at
this fixed test. This proves (20) on those intervals. A horizontal
subinterval anywhere on the projected arc would contain a smaller
one missing the finitely many graphs, impossible. Thus height
is strictly monotone. As a function of height, $x-K_0 y$ is
nonincreasing on each of the finitely many closed sets of
intersection with the reflected graphs and on closures of all
complementary intervals. It is nonincreasing throughout, by comparing
through the first and last hits of a closed set and inducting on
their number. This proves (20).

Each link therefore meets $\mathcal D$ at most once. For a network
link two distinct common points would satisfy (20) and the
$\delta$ graph bound with $K_0\delta<1$. For principal links
use VIII §2. Apply the two-face consequence of VIII §1 and let
$c_1$ tend to zero, increasing $n$ sufficiently after each choice.
At $c_1$ both short positions tend to zero, and at $c_0$ both
stay away by the quadrant inequalities. Thus one link has in
the limit the origin pair and a pair of two nonzero positions,
taking a subsequential limit of the intervening coincidence if
needed. Principal assignments are excluded by VIII §2, while
(20) would give $x_C\le K_0 y_C$ on an initial subarc of $C$.
This contradicts its horizontal limiting direction. The equal
direction case is complete.

## XIV. Conclusion

The cluster set of each arm's direction at zero is a compact
interval by continuity on punctured tails. The
[sector theorem](sectors.md) excludes a nondegenerate
interval on either arm, using only Parts I–IX here. Thus both
limiting directions exist. Part X excludes distinct directions,
and Parts XI–XIII exclude equal directions. This proves the theorem.
