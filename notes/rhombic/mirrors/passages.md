# Two reflected passages supported on a vertical line

[Weak rhombic Big Peg](../README.md) · Mirror axes · Partial results · [† Supplementary references](#supplementary-references)

The first two sections introduce the two quadratic functions and the change of anchor. [Continue to R §§78–109](endpoints.md).

Use the ordinary locally connected walk of [C, Appendix W](../compact/compact.md),
[S and G](../compact/straight-traversals.md) and
[N](../compact/continuation.md). The two passages are
$$
                   (\pm X(t),Y(t)),\qquad 0\le t\le1 ,
$$
from $O=(0,0)$ to $U=(0,1)$, with $X>0$ in the open interval
and two different visits at each end. Either time direction on
each copy is allowed. In the application two vertical traversals
with ranges $I,J$ on the respective complementary arcs satisfy
$2Y\in I+J$. Enlarge these traversals to maximal ones. As in
the half-height test[†](#ref-favorable), S gives
$$
               I=[a,b]\le0,\qquad J=[c,d]\ge1 .
$$
The first two sections use nontrivial $I,J$. The local square
tests in §§3–6 need no vertical traversals.

## 1. Two functions with one change of anchor each

Write
$$
 l=(a+c)/2,\quad h=(b+d)/2,\quad p=(a+d)/2,\quad q=(b+c)/2.
$$
Thus $l\le Y\le h$. Throughout any open time interval with
$l<Y<h$ put
$$
 \begin{split}
 J_e&=X^2-(Y-e)^2,\\
 S&=\max(J_a,J_d),\qquad T=\min(J_c,J_b).
 \end{split}
$$
The function $S$ is monotone on each component avoiding height
$p$. Similarly $T$ is monotone on each component avoiding height
$q$. The active anchors are given by
$$
\begin{array}{c|cc}
 & \text{below the change height}&\text{above}\\ \hline
 S & a & d\\
 T & c & b
\end{array}
$$
For each, $2Y-e$ is interior to the other vertical traversal and
$Y-e$ has a strict sign. Apply
the reversal conclusion[†](#ref-conic-reversal)
using maximality at the anchor. Its local variation hypothesis follows
off finitely many heights by M[†](#ref-mirror-turn) on both active
anchors. Indeed by C Theorem 5 the required verticals have genuine
crossings except at finitely many divisions. Subtracting the two
quadratics recovers the height up to a nonzero affine change.
This argument uses no conclusion about variation at the divisions.

**If $p\ne q$, then $S$ has no peak strictly above two end
values.** In fact $T-S$ depends just on $Y$ and strictly increases up
to $p$, strictly decreasing thereafter. On the two outer ranges its
slopes are $2(c-a)$ and $-2(d-b)$. The middle slope is $2(b-a)$
if $q<p$ and $-2(d-c)$ if $p<q$. In a proposed peak window the
maximum of $S$ must be attained at height $p$ by the monotonicity
on the complementary components. Thus $T$ also has a strict peak
over the ends, attaining its maximum **only** at height $p$.
Its maximum must be attained at height $q$, impossible.

In particular if $l<Y<h$ at every interior time, $S$ is
nonincreasing to its minimum interval and nondecreasing thereafter.
We may include the ends by continuity. Interchanging ends by
reflection in height if necessary take $p\le1/2$. Then
$$
                     S\le S(U)=-(d-1)^2 .
$$
Consequently $Y<1$ throughout the open interval, since $X>0$
forbids height one. Also $X<d-Y$ since $d>c\ge1$.

## 2. Consequences of the switches

Assume in this section that $l<Y<h$ at interior times.

**The case $q<p\le1/2$ is impossible.** If $q$ is never reached,
$J_b$ is monotone on the entire passage, contradicting
the single-anchor theorem[†](#ref-one-anchor-lens). Otherwise $J_b$
is nonincreasing from the last $q$ to $U$, since $b<q<1$.
Between that last $q$ and the first subsequent $p$ the value of
$S=J_a$ strictly drops overall since $J_b-J_a$ increases with $Y$.
Thus $S$ is nonincreasing up to the last $q$.

If $p>0$, every interior $Y\le0$ has $S>S(O)$ since $a<Y\le0<p$.
This is impossible up to the last $q$, so either that contact
itself is impossible, or the rest is strictly positive too. The
strict strip contradicts the strip theorem[†](#ref-strip-mirror),
including its §6. If $p\le0$ then $q<0$ and $J_b$ is nondecreasing
from $O$ to the first $q$ by endpoint comparison. On the last
drop from $p$ to this first $q$, $J_b$ is nondecreasing and
$J_a=S$ nonincreasing, forcing $Y$ nondecreasing. This proves
the exclusion.

**For $p<q$, $p\le1/2$, $0<q<1$, there is a single change
sufficient for monotonicity.** Let $\tau$ be the last $q$.
Then $J_c$ is nondecreasing on $[0,\tau]$ and $J_d$ nondecreasing
on $[\tau,1]$. In fact $J_c$ is nondecreasing to the first $q$
by endpoint comparison. On a final rising portion to this first
hit, with heights above $p$, $S=J_d$ strictly gains overall, by
$J_d-J_c$ and $d>c$. Hence $S$ is nondecreasing from the first
$q$ onwards. On any complete excursion from $q$ back to $q$,
$T$ is monotone with endpoint difference that of $S$, so is
nondecreasing. Below $q$ this gives $J_c$ directly. Above $q$
interpolate between $J_b$ and $J_d$, using the convention that
$J_e+e^2$ depends affinely on $e$. On the $q$ contacts themselves
$J_c$ follows $S$ in order. Finally $J_b$ is nonincreasing on
$[\tau,1]$ by its end values, so $Y$ there is strictly increasing.
Equality on a nontrivial subinterval would force both quadratics
constant, giving a pause. The case $q\ge1$ with $p<q$ is already
excluded by $Y<1$ and the single-anchor theorem.

**For $p=q$ in $(0,1)$ there is an open cone between the first
and last visits to this height.** Throughout that closed time
interval,
$$
                        Y-X<p<Y+X .                            \tag{1}
$$
In fact on each complementary excursion from $p$ to $p$, $S,T$
are both monotone in the same direction by comparing their end
values. Below $p$ we have $J_c>-(c-p)^2$, hence $X>p-Y$.
Above $p$ use $J_b>-(p-b)^2$. On the initial interval up to the
first $p$, $J_c$ is nondecreasing by its end values, so $Y+X>0$
away from $O$. On the terminal interval $J_b$ is nonincreasing,
giving $Y-X<1$ away from $U$. In particular **every** symmetric
square
$$
      X(s)=X(t)=x>0,\qquad m=Y(s)+x=Y(t)-x
$$
with $s<t$ has $0<m<1$.

On an open excursion between $p$ contacts the two monotonicities
in the same direction make $X$ strictly monotone. In the orientation
of increasing $X$, the secant slope of height over width is bounded
between
$$
      -\frac{\bar X}{c-\bar Y},\quad
       \frac{\bar X}{\bar Y-a}
        \quad(Y<p),\qquad
      -\frac{\bar X}{d-\bar Y},\quad
       \frac{\bar X}{\bar Y-b}
        \quad(Y>p)
$$
where bars denote arithmetic averages. These follow by subtracting
the respective quadratics. At either contact of a symmetric square,
if on such an excursion, the absolute slopes are therefore locally
bounded strictly below one. Indeed in the low range $x<c-Y$
follows from $m<c$ at a lower contact, and from $m>b=2p-c$
at an upper contact. Also $Y-a\ge c-Y$. Above $p$ use $x<Y-b$
similarly. The same assertion applies on the initial or terminal
interval when both active quadratics have the same monotonicity.
When they have opposite monotonicities there instead, $Y$ is
strictly increasing and $X$ is locally Lipschitz in $Y$ at
positive width by subtracting the two inequalities.

Thus (1) prevents a square with both contacts in the middle
interval, and §4 below also prevents two of the indicated
graphs of slope less than one meeting in a square. This does
not resolve a change of width direction at $Y=p$.

## 3. Square notation and a stationary slot

Use the local square[†](#ref-local-square) and
matching block[†](#ref-flat-square) conventions. Write
$$
 A=(-r,u),\quad B=(s,v),\quad P=(w,z),\quad C=(-k,y)
$$
in the indicated slots of two lower and two upper patches on the
two copies. In these sections $r,s,w,k$ denote positive widths,
and $a,b,i,j$ the respective parameters. In positive orientation
near a symmetric square the relations include
$$
 \begin{split}
  r+s&=w+k,\quad v-u=z-y,\qquad
  H=y-u=z-v>0,\\
  H^2&=(r+s)^2+(v-u)^2-(r-k)^2 .                               \tag{2}
 \end{split}
$$
At a symmetric square $a=b,\ i=j$. Translate in height and scale
so its lower and upper right positions are $(1,-1),(1,1)$.

We record a detail needed in the local square[†](#ref-local-square) §2,
the matching block[†](#ref-flat-square) §1 and their applications.
Suppose the lower graph is $(x,L(x))$ with Lipschitz constant
$\kappa<1$ and the upper chart is injective. Suppose in a
connected part on a single assignment both signs of $b-a$ occur,
and all its zeros are symmetric squares. Localize by small
spanning bands as in the matching block. If the limiting zero
continuum is not a point, the lower projections have a common
interval of positive length. In the one-point case both lower
projections, **if both nonconstant**, overlap nontrivially on
each small spanning part since both signs occur.

If $A$ stays fixed at $a=r=1$, the $B$ width $s=b$ is determined
near the square by **either** upper position on that part.
In fact by (2)
$$
 z=L(s)+\sqrt{(1+s)^2+(L(s)-L(1))^2-(w-s)^2},
 \qquad
 y=L(1)+\sqrt{(1+s)^2+(L(s)-L(1))^2-(1-k)^2}.
$$
At fixed $w$ or $k$ respectively these are strictly increasing
in $s$, since each radical has secant slopes $1+o(1)$ uniformly
and $\kappa<1$. Thus each upper parameter determines $b$
continuously on its projection. Its only possible value giving
$b=1$ is the central parameter since the square with lower slot
fixed is unique on an injective upper chart. Both signs force
each upper projection to straddle that parameter. Use reflection
if $B$ is fixed.

Consequently **one** of the two pairs of adjacent supports agrees
after vertical reflection over a nontrivial interval. This gives
the same conclusion for the other pair by the shared center and
levels, also for a fan by perpendicularity. More explicitly the
common assignment is preserved by swapping the two pairs of
copies and reflecting in the axis. For the conics the common
center is on the axis and the levels determine each other by
reflection. For parallels the reflected common direction has to
be horizontal or vertical. For a fan the intersecting reflected
lines fix the center on the axis. A mixed assignment is already
excluded by reflection of a line to a nonlinear conic. The
calculations of the cited proofs now apply.

## 4. Two graphs of absolute slope less than one

**Theorem.** There is no symmetric square with one contact in
each of two open charts $(x,L(x))$, $(x,V(x))$ on the right
passage, both Lipschitz of constant strictly below one.

### An invariant assignment

Normalize as in §3. Take arbitrarily small closed width intervals
about $1$ on each chart, using the same cuts on their reflected
copies. Use midpoint and perpendicularity in the four independent
slots, in positive orientation. Both diagonal lengths have lower
bounds. Let $\sigma$ interchange $a,b$ and $i,j$. For any
continuous signs on the boundary roots changing under $\sigma$,
the degree modulo two on adjoining an extension as fourth test
is one. Indeed the strip test[†](#ref-strip-mirror) §2 reduces
it to the fixed equations $w=r,\ V(r)-L(r)=2r$. These have one
strictly decreasing crossing.

We give the details of the use of the diagonal test[†](#ref-diagonal-passage),
abbreviated D, to avoid any assumption of genuine crossings of
the whole two charts. Use its candidate assignments from §1
and generic marks of §2 at the four independent chart cuts.
These cuts are available in any sufficiently small open ranges
on the indicated sides of $1$ by the free intervals of W. For
the two copies use the simultaneous choices as in D. All angles
$\theta$ of $P-A$ are so close to $45^\circ$ that lines in
either diagonal direction meet the graph in a given slot at
most once. This follows from the strict Lipschitz bounds.

Every nonconstant link is on a principal assignment. In fact
an attached assignment reaching a common direction would have
both slots of its aligned zero pair fixed by the preceding
transversality, impossible by N §2. For a network one can use
D §1 directly, since neither common direction occurs on any
time interval in a slot. Equivalently, take the $AP$ mesh fine
first and interpolate by N §§3,5. Each value of the transverse
center coordinate specifies the $AP$ line, hence both positions
in these two slots and thus the other center coordinate. That
other coordinate takes only countably many values in the
intermediate continuum by N §5 and is constant. In the final
limit this fixes $BC$ and then all slots. We use the indicated
mesh order also for the sign test.

On the boundary roots identify any two members joined in the
full box on one principal assignment. The resulting compact
quotient is zero-dimensional, by D §5. Here are the precise
simplifications in that argument.

* D §§1–2 give closedness and uniqueness of the assignment at
  any marked tuple involving a nontrivial identification.
  The relation is invariant under $\sigma$.
* There are no ordinary mirror identifications. At fixed mark
  and fixed opposite, the remaining pair is fixed by the
  transversality. Even a fixed angle on the face fixes all
  positions, hence times. There is no tangent case of D §5.
  In particular both exceptional sets in that argument are
  absent.
* On the image of any closed face, a nontrivial continuum with
  singleton fibers in this face would lift to a nontrivial
  continuum there, contradicting the extraction of D §3.
  Otherwise at a multiple fiber the opposite position varies
  in the principal connection. D §5 localizes on its support
  and then uses the component of its support interval and the
  complementary level of D §3 as totally disconnected
  coordinates. This part is independent of time order between the four
  slots. The same proof applies to
  each of the eight faces, a finite closed cover.

If the involution had no fixed class we could color the quotient
by opposite continuous signs on exchanged clopens. Pull back
and apply N §§1–2. A link between the signs contradicts the
principal identification. Hence there is a class containing
a boundary member and its mate. They are different since the
only fixed root is interior. The connecting principal assignment
is itself reflection invariant by uniqueness at that member.

At this boundary tuple either $r,s$ strictly straddle $1$ or
$w,k$ do. Otherwise with $m=(r+s)/2=(w+k)/2$ all widths are
weakly on the same side of $1$, and
$$
      |H-2|\le2\kappa |m-1|,\qquad
      H=2m+O((m-1)^2)
$$
by (2), using a common Lipschitz constant $\kappa<1$.
This is impossible in a small box away from the central tuple.
In particular at least one chart has an **interior** interval
through $1$ on the assigned support, by connecting to the mate.
Both charts have nontrivial intervals on the assignment since
at least three slots move.

Reflected parallels must be horizontal and give a contradiction
by the horizontal interval test[†](#ref-row-square), reversing
heights and ends if necessary. A mixed assignment is not
reflection invariant and a fan cannot have three moving slots
of absolute slopes less than one. Pass to shrinking boxes and
a subsequence with one chart giving the interior intervals.
Their common germ fixes its conic and thus the reflection
invariant assignment. Both normalized contacts are on it.
The two alternatives in the local square[†](#ref-local-square) §2
are
$$
        x^2-(y-c_*)^2+2\eta x(y-c_*)=k_*
                \quad(A,P),\qquad \eta=\pm1 ,
$$
with the reflected equation at $B,C$. The case $\eta=1$ is
impossible since $L'(1)+1$ and $V'(1)-1$ on these conics would
both equal $2/(-c_*)$, whereas the slope bounds give opposite
signs. Here $c_*=0$ would give a vertical tangent on the chart
with a through germ. The other chart need only contain intervals
converging to the contact to impose its slope bound there.

Thus $\eta=-1$ and the analytic supports on the right are
$$
           y=-Z(x),\quad y=Z(x),\qquad
           Z(x)=\sqrt{2x^2+2}-x .
$$
These are the branches through the contacts, with $Z\ge1$,
equality just at $1$. Each chart contains a supported interval
from $1$ to its right. To see this for the other chart, the
first pair of widths agrees somewhere on the connection to the
mate. By vertical midpoint the two other heights agree there,
so either those widths straddle $1$ or the tuple is the
central square. In either case $1$ is reached by the other
pair in the union of its two parameter projections. This
union is an interval since each width of the chosen tuple occurs
in both projections by the mate. Also every noncentral member
has $m>1$ since perpendicularity gives
$$
               (r+w)(s+k)=(Z(r)+Z(w))(Z(s)+Z(k))\ge4
$$
with strict inequality off the central square. Thus the other
pair reaches widths $>1$ as well.

### Ending the conic intervals

Continue the two traversals on these branches maximally within
the right passage and do the same in reflection. They are
injective by N §2 and are graphs over closed width intervals,
since the displayed branches are graphs on $x\ge0$. At least
one interval has $1$ interior. Each end admits arbitrarily short
extensions on the walk terminating off the whole assigned
conic. At an axis end this uses the conic traversal test[†](#ref-conic-traversal)
since the tangent of slope $1$ or $-1$ would have the transverse
reflected germ at the other visit. Choose the extensions paired
in reflection except possibly at axis visits.

Now use the argument of the horizontal interval test[†](#ref-row-square)
§§2–3, with the following checks. On the unextended intervals
both diagonals have a strict vertical separation. At a root on
the extensions a terminal point off its support requires at
least one other slot off support. Indeed for complementary
traceless levels at the common midpoint, equality of levels
for one opposite pair implies equality for the other by
perpendicularity and the two orthogonal gradients. At the
common center of the conics both equalities are automatic by
central symmetry. Hence all limits of boundary roots with
extensions shrinking have at least two slots at ends. There
are only finitely many such ideal corners by the finite circle
or line intersections after two slots are fixed.

If the central square is a corner, it is not approached by these
boundary roots. Say only the lower chart starts at width $1$.
A boundary slot approaching this end has width $<1$ off support
in the original Lipschitz chart. The upper pair stays on support
so the other lower slot is off support too, also at width $<1$.
Consequently $m<1$ and
$$
      H\ge 2-\kappa(1-m),\qquad
      H\le 2m+O((1-m)^2)
$$
by $Z\ge1$ and (2), impossible. Reverse heights if it is the
upper chart.

Mark all ideal faces at zero width as in the horizontal test,
positive for $A,C$ and negative for $B,P$. Opposite prescriptions
cannot meet since $r=s=0$ or $w=k=0$ forces all widths zero,
and $r=w=0$ or $s=k=0$ would require the other diagonal
horizontal, contrary to the vertical separation. Color the
remaining finite corners compatibly with $\sigma$. The cited
degree argument applies unchanged. In particular interpolation
to symmetric extensions is protected by the zero-width marks,
and on the fixed plane the only contact is at $1$, with the
original strict crossing there even in the one-sided case.

Choose the meshes sufficiently late to preserve the off-support
terminations, again with fine $AP$ first. The link between
the signs in the limit must carry two distinct corners. At
least three moving slots on a limiting principal part would
fix this nonlinear assignment, so such a part cannot reach
an off-support termination as a single-assignment link.
No nontrivial attached part is possible since there are no
moving lines. In a network the same two-mesh argument as before
works since a prescribed line now gives at most finitely many choices
on each nonlinear conic, still forcing a countable range and
then constancy of the other center coordinate. This excludes
the last case and proves the theorem. $\square$

## 5. An upper chart tilted toward increasing width

Here is a second test useful for a change from opposite anchors
to two anchors on the same side. Suppose the lower chart is
$(x,L(x))$ with $\operatorname{Lip}L=\kappa<1$, and $X$ is
strictly increasing all the way from one axis end up through
this chart in the indicated time direction. In an upper chart
allow arbitrary backtracking in both coordinates but assume
$$
                 R=Y+\epsilon X
             \quad\text{strictly increasing},\qquad 0<\epsilon<1 .
$$
The two time directions are independent. Use an upper interval
whose widths are in the open lower width range. Put
$$
                \psi(x)=L(x)+2x,\qquad D=Y-\psi(X).
$$

**Theorem.** $D$ cannot be negative and subsequently positive.

### The sign and two choices of box

Write $s_0,t_0$ for upper endpoints in increasing $R$ order with
the proposed signs. Use the same parameters on the copies, as
in §3. We use the lower parameter test $\Phi=b-a$. For now take
the lower chart wide enough to contain all upper widths in its
interior. At any positive root with $\Phi=0$, the upper heights
agree and (2) gives
$$
 r=s=(w+k)/2,\qquad
            0\le\psi(r)-y=2r-\sqrt{4r^2-((w-k)/2)^2}.
$$
If $w\ne k$ this is strictly smaller than $|w-k|/2$.
Since $\psi$ has secant slopes greater than one, the earlier
upper slot then has $D>0$, the later $D<0$. In particular
neither is an upper boundary point, just as for a symmetric
square.

First suppose there is a choice with no positive value of $D$
followed by a negative value. There is a central interval of
zeros, possibly a point, between the last negative and first
positive contacts (using supremum and infimum). Keep a fixed
closed lower chart bracketing all widths on that central
interval and take the two upper cuts, with their strict signs,
approaching its endpoints. All roots of $\Phi=0$ are symmetric
squares.

In the other case there are uncountably many points to which
intervals with the proposed signs shrink. Indeed subdivide
recursively into two disjoint closed intervals with the same
strict signs. Distinct infinite branches have disjoint limit
intervals, of which at most countably many are nontrivial. At
the singleton limits $D=0$ and $R=\psi(X)+\epsilon X$, so the
widths there are distinct. Pick a limit of width $x_*$, height
$y_*=\psi(x_*)$, for which the lower graph has no germ on a
circle of center $(x_*,y_*)$. There are only countably many
excluded circles by finite intersection. With both upper
slots fixed at this limit, (2) would require
$$
            r+s=2x_*,\quad L(r)=L(s),\quad
            (r-x_*)^2+(L(r)-y_*)^2=4x_*^2 .
$$
Thus take lower cuts arbitrarily close on the two sides of
$x_*$ avoiding that circle. For a sufficiently small upper
interval with strict signs there are **no** roots on the
lower faces. Use these small boxes so every angle is close
to $45^\circ$. No enlargement will be needed in this case.

In both cases $\Phi$ gives odd degree. One may first shorten
the shoulders in the first case, or shrink the box in the second,
so that $\chi^{-1}(R)$ is defined in the lower chart for
$\chi(x)=\psi(x)+\epsilon x$. With $R$ fixed deform the upper
width from $X(R)$ to
$$
           (1-\lambda)\chi^{-1}(R)+\lambda x_0
$$
for small $\lambda>0$ and a fixed $x_0$ strictly between the
two end values of $\chi^{-1}$. The signs of $D$ at the two
cuts persist since they are the signs of $\chi^{-1}(R)-X(R)$.
All upper widths remain inside the lower chart. Thus the
$\Phi=0$ boundary clearance persists by the above calculation.
Opposite slots have positive horizontal separation. At the final
graph $Y$ is strictly increasing, so the ordinary triangular
degree calculation of the matching block[†](#ref-flat-square) §3
gives one. Equivalently, use the fixed-plane degree as in §4
above, eliminating the common lower width first.

### Order in the exact direction

For a network send the $AP$ mesh to zero first. As in
the local square[†](#ref-local-square) §4, take the interpolated
continua of N §§3,5, first at this intermediate limit and then
at the final limit. We give the argument in the original
charts, either throughout a small box in the second case above
or locally at a symmetric square in the first case.

Write $t=\tan\theta$, $s_\theta=\sin(2\theta)$ and let $x_t$
be the increasing inverse of $L(x)+tx$. Use center coordinates
$\nu=Y_{\rm center}-tX_{\rm center}$ and
$\mu=Y_{\rm center}+X_{\rm center}/t$. With $(w,z)$ the
right upper slot, $R_i=z+\epsilon w$, one has
$$
\begin{split}
 \nu&=z-tw,\qquad w=x_t(\nu)+s_\theta(\mu-\nu),\\
 R_i&=(t+\epsilon)s_\theta\mu+W_t(\nu),\\
 W_t(\nu)&=[1-(t+\epsilon)s_\theta]\nu
                              +(t+\epsilon)x_t(\nu).
\end{split}                                                     \tag{3}
$$
The secant slopes of $W_t$ are uniformly positive for $t$
sufficiently close to one, since the bound at one is
$-\epsilon+(1+\epsilon)/(1+\kappa)>0$. The same equations
hold at the left upper slot with $1/t$ and the center
coordinates interchanged.

In each intermediate continuum $R_i$ determines $\nu,\mu$
and both are nondecreasing in $R_i$. Indeed (3) is the sum
of two increasing functions of these coordinates, and the
centers are covered by countably many coordinate lines, as in
N §§5,7. Both weak orders survive in the final continuum.
There $R_j$ is increasing with $R_i$ by the interchanged
equation, strictly when $R_i$ changes. Thus both projected
upper intervals have strictly increasing height with
$\Delta X\le C\Delta Y$ in their time order, by
$$
                    z=\frac{tR_i+\epsilon\nu}{t+\epsilon}
$$
and its counterpart. In particular neither carries an upward
crossing of $D$ by the matching block[†](#ref-flat-square).

At angle exactly $45^\circ$ a nonconstant final interpolated
continuum through a symmetric square is impossible. In fact on
a short one-sided interval of represented values of $R_i$, the
corresponding $R_j$ are on the same side of the square value
and approach it, so belong also to that interval. Equation
(3) gives reversed center pairs at the two arguments. Order
forces equality of the two center coordinates on this whole
short interval. As in the matching block §4, by N §4 the
intermediate common angles can be taken exactly $45^\circ$
eventually. The two functions of $R_i$ in (3) are then the
same already at these stages, so a compact inner interval has
uncountably many diagonal center pairs there. This contradicts
N §5. For local use, take components of the intermediate
continua through approximations of the square in a sufficiently
small closed ball in the tuple variables, reaching its sphere,
and pass to a limit exactly as in that proof.

## 6. Finishing the tilted test

### Localization of the sign change

In the small boxes of the second case take a link between the
two boundary signs by N §§1–2. Every boundary witness is on an
upper face. For a network use the interpolated continuum of §5
and two connections on limiting attached assignments from the
witnesses to the limiting exact set by N §3. Include the
witnesses themselves if already in that set. For a single
assignment just use the link. Call the resulting connected set
$E$.

On the upper projection of each slot of $E$ an upward crossing
of $D$ is impossible. Indeed this projection is an interval
covered by finitely many closed intervals, one as in (3)
when present, the others on analytic supports. On the latter
near any point with nonpositive derivative of $Y$ in oriented
arc length, the derivative of $X$ is positive by the $R$ order,
so $D$ is strictly decreasing locally. At all other points
$Y$ increases with $\Delta X\le C\Delta Y$ locally. These
alternatives include the one-sided ends of the supported
intervals. To see that they suffice on the union, subdivide
at the finitely many joins and at the finitely many horizontal
tangencies, keeping short decreasing neighborhoods of these
tangencies. On a horizontal segment $D$ decreases throughout.
All other pieces, trimmed away from those tangencies, have
the increasing-height estimate. Combine consecutive pieces
having that estimate. None contains opposite strict signs of
$D$ by the matching block, using smaller inner windows if
necessary. Between them the strictly decreasing pieces cannot
pass from a nonpositive to a nonnegative value. This proves
the assertion.

Consequently **every** zero of $\Phi$ on $E$ is symmetric. At
a nonsymmetric one the earlier upper time has $D>0$ and the
later $D<0$. If a witness is at the left cut, its slot
projection from there contains the earlier time, contradicting
the preceding paragraph. At the right cut use the later time.

In the first case of §5 all $\Phi=0$ roots are already
symmetric. We describe the lower extensions there before taking
the link. They are needed to avoid sign changes carried by whole
intervals of squares.

### Principal parts and lower extensions

On a single assignment spanning both signs with only symmetric
zeros, use §3 and the calculation of the matching block §1.
The only alternatives are horizontal rows, its negative
cross-term conics, and the positive cross-term supports
$$
 \begin{array}{ll}
   2X^2-(Y+X-c_*)^2=k_* &\text{on the lower graph},\\
   2X^2-(Y-X-c_*)^2=k_* &\text{on the upper graph}.
 \end{array}                                                    \tag{4}
$$
For the latter the two parenthesized arguments are strictly
positive at a square obtained by the localization in §3,
by the lower slope bound. As there, a nontrivial interval of
lower widths and upper widths coincides using the same root,
giving a matching interval. For clarity, on a small spanning
part near the square each union of projected widths over the
two copies is an interval containing the square width. If
those two intervals intersected only there, the equality of
the sums of the widths would force all of them constant.
A nontrivial continuum of squares gives the same conclusion
directly.

In the first case of §5 extend **only the lower chart** on
the maximal supports (4) of matching intervals, whenever such
a continuation reaches a chart end. Use the same extension on
the other copy. Two instructions at the same end agree by
overlap. The increasing parameter $s'=Y+X-c_*$ gives
$X=\sqrt{((s')^2+k_*)/2}$ as in the matching block §2.
On the left this parameter cannot become negative since $X$
increases from the axis end. On the right it increases from
an already positive value. Thus width is strictly increasing
throughout each extended chart. Terminate each extension a
little off the prescribed support as in the matching block §2,
with paired parameters. Before these last short additions
a zero of $\Phi$ would require the common lower width to be
the average of two original upper widths, so occurs in the
original lower chart. Thus all such zeros are symmetric
squares with a compact margin. This and separation of opposite
positions persist after sufficiently short additions by
compactness, and the degree is unchanged by excision.
Use N §§1–2 to take the link between the two boundary signs
in this first case as well.

No part on a single assignment (4) spanning the signs can
reach the boundary. For lower faces this is exactly the
off-support termination argument of the matching block §3.
For upper faces there is the following extra observation.
On this part
$$
                       |w-k|\le |r-s| .                         \tag{5}
$$
In fact the entire union of the lower widths belongs to the
covered lower support interval through the square, since
the two lower projections meet there. The corresponding
lower graph is $c_*-X+\sqrt{2X^2-k_*}$. Start at the
square with the positive branch upstairs too. At nearby
points the absolute secant slopes of the lower supported
graph are strictly less than those of the corresponding
upper graph $c_*+X+\sqrt{2X^2-k_*}$. This gives (5) locally
by vertical midpoint. Continue the closed conditions (5)
and use of the upper positive branch on the connected part.
Where (5) holds, both upper widths lie between the lower
ones, so lie inside the original lower chart and on the
covered lower support interval. In particular the square
root is positive there. At equality, if the widths differ,
the two unordered pairs agree and vertical midpoint is
impossible since the upper secant has strictly larger
absolute slope. If the widths agree we are at another
symmetric square and the local argument applies again.
This proves openness as well as closedness. Thus both upper
slots have $D=0$ throughout, excluding either upper face.

For the horizontal rows and the negative cross-term case
the upper support has horizontal tangent at a symmetric
square, and in the normalized second case it is $Y=Z(X)$ of
§4. Hence $D$ strictly decreases locally in $R$ along that
support. A witness on either upper boundary is impossible
since from the left cut the projection would have to encounter a
strictly positive value just before the zero, or from the
right a strictly negative value just after it. Use the
no-upward-crossing property on this projection proved above
for an analytic support. This also applies when just one
slot in the upper pair reaches the boundary, since both
projections contain the shared square time.

A lower boundary is relevant here only in the first case of
§5. It cannot be reached for cuts sufficiently close to the
central zero interval. Otherwise let the two shoulders shrink.
The upper projections on the assignment shrink to a point since
each contains the common square time, and on a uniform
neighborhood of it $D$ decreases strictly along the support.
Indeed $Z'$ vanishes at $1$, the scale stays in a compact
positive range and $\psi$ has a fixed strict slope bound.
A projected interval reaching a fixed distance would therefore
contain strict signs away from the zero on part of the
central zero interval in the limit, impossible. More explicitly
the decrease per unit $R$ is bounded below there, whereas
$D$ tends uniformly to zero on the trimmed upper intervals.
With the two adjacent upper positions fixed in the limit,
finite circle intersections on the converging lower supports
exclude movement of the lower pair from an interior square
to a fixed lower boundary. The argument needs only the
original chart up to its boundary.

### The remaining network

Thus a single assignment cannot give the link, nor any
connection spanning both signs and carrying a boundary
witness. In a network if the common angle is different from
$45^\circ$, the interpolated continuum has just one sign,
since all zeros in the connected set used here are symmetric.
The connection from the opposite witness gives the excluded
single assignment.

At $45^\circ$ a nonconstant attached assignment cannot meet
a symmetric square. As in the local square §3, take $AP$
aligned, after reflection if necessary. The lower slope
bound fixes $A$, and an origin at $P$ would fix $B$ too. With
origin $A$, the slot $B$ is horizontal and the two upper
heights agree. The positions $P,C$ are on the diagonal of
slope one and the vertical through $A$, respectively. A
change of height would move both upper parameters to the
same side of their shared value since $R$ changes by
$1+\epsilon$ and $1$ times that change, respectively.
This would put a nontrivial upper interval on two different
lines. Thus these positions are fixed as well. Consequently
the interpolated exact set contains the square and at least
one further member. Near the square all positions lift
uniquely in the original charts, by their strict coordinates
and separation from the short off-support additions. The
local $45^\circ$ argument of §5 now gives the contradiction.
$\square$

## 7. A common change of anchor below half height

**Theorem.** In the setup of §1 suppose $l<Y<h$ throughout
the open passage. The case
$$
                p=q,\qquad 0\le p<1/2
$$
is impossible, and so is its reversal $1/2<p=q\le1$.

Here and below the tracks are on the respective complementary
arcs as in the introduction. We will isolate one direction by
the diagonal test[†](#ref-diagonal-passage), D, using
the conic collar[†](#ref-conic-collar), L, and
the strip test[†](#ref-strip-mirror), R. The strategy is to
force **one network at $45^\circ$** reaching both actual lower
ends, even if there are diagonal segments and even if a common
root can occur at a lower and upper end for another angle.

In this proof use $a_0,b_0,c_0,d_0$ for the vertical track
endpoints, to free $a,b$ for the times of $A,B$ in §3. Thus
$$
 b_0=2p-c_0<0,\qquad a_0\le-c_0,\qquad c_0\ge1,\qquad d_0\ge2 .
$$
Call the first and last times at $p$ the dividers, allowing
the first to be zero. Call the three resulting closed pieces
initial, middle and terminal. By §2 the middle lies in
$Y-X<p<Y+X$, allowing equality at $O$ if $p=0$. The proof
there applies also to a complete excursion with an end at
$O$ for $p=0$, using the weak anchor bound there and the
strict cone inequality away from the axis. We have $Y+X>0$
at every time other than zero.

In fact $Y\le1/2$ throughout the middle. On an excursion
above $p$ back to $p$, $J_{b_0},J_{d_0}$ are monotone in
the same direction. If the excursion reaches above $1/2$,
use its rise through $1/2$ in the increasing case and its
fall in the decreasing case. Both are impossible by
the half-height test[†](#ref-favorable). The same test on the
terminal piece makes $J_{d_0}$ nondecreasing there, since
$J_{b_0}$ is nonincreasing by its end values. Thus $Y$ is
strictly increasing there. We may assume it starts later
than time zero, since otherwise the single-anchor theorem
already applies. In particular
$$
                      Y<1\quad\text{except at }U .             \tag{6}
$$
There is no repetition of an interior terminal position at
an earlier time. Such a repetition would have to be on an
open high excursion of the middle. In coordinates
$(J_{d_0},-J_{b_0})$, which are local coordinates at positive
width, the terminal piece increases weakly in both coordinates
while the other piece increases weakly in one and decreases
weakly in the other. Here each piece is injective. To see the
crossing explicitly, take sum and difference coordinates.
One is a graph with slope bound one over the sum and the
other such a graph over the difference. At a common point
their intersection is a stable crossing unless they coincide
on a nontrivial segment. Indeed substituting one graph in the
other gives a nonexpanding function, so its difference with
the identity changes sign at every isolated zero and any two
zeros give equality throughout between them. The overlap is
forbidden by S, and stable crossings of disjoint time arcs
are impossible on W.

## 8. Which boundary class can carry the degree

We give the details modifying D. Use its full box and smaller
box (L (2)), with times $a,b,i,j$ at $A,B,P,C$ and outer
cuts denoted by $\lambda,\rho$ in place of $l,q_1$. The
preliminary inner records $\tau_0,\tau_1$ can be chosen so
that at each of them there is **no** root at $45^\circ$.
At the lower end, if $p>0$, use the proof of
the single-anchor test[†](#ref-one-anchor-lens) §1 with $J_{c_0}$
nondecreasing locally from $O$. The proof uses only a small
end window. At $p=0$, both upper slots at a $45^\circ$ root
must be terminal since $Y-X$ there is the $Y+X$ at a lower
slot and hence nonnegative. Use the reversed single-anchor
argument at the upper end with $1-b_0>0$. These exclusions
hold with slack, so use the generic inner cuts $t_0,t_1$ just
outside the preliminary records as in L §4. Keep the generic
outer cuts of D arbitrarily near zero and one.

Keep both collars of L §7 together with the smaller box, but
omit the open corners where a left and a right slot would
both be strictly beyond their respective outer cuts. Equivalently,
on the **left collar** allow $a\le\lambda$ or $j\ge\rho$ while
$b\ge\lambda,\ i\le\rho$, and reverse sides for the **right
collar**. The inner bounds and the two orders stay in force.
Use the actual continuations slightly past $0,1$ with the
off-support termination rule of D §9, letting the extensions
shrink with errors as prescribed there. The ideal limiting
domain has all times in $[0,1]$. Neither $0^\circ$ nor
$90^\circ$ can occur in it since one opposite pair would
have to be on the vertical axis. Here we used omission of
the corners, and the outer cuts are held fixed in this limit.
Use the two meshes in N, with $BC$ first sent fine, then $AP$.

In the boundary quotient of D §§4–8 use **one additional
exceptional angle**, $45^\circ$. More explicitly, include
it in $\Phi$ and define $Y_{45}$ just as in D §5, omitting
the assertion there of its emptiness. In addition to the
links in the smaller box, include the boundary representatives
of all network links with this common angle on the union with
the two collars, and their reflected versions. Take closures
as in D. We also allow links on one collar. Only representatives
on the original boundary of the smaller box are used in this
definition.

Here are the checks on the quotient.

* The relations and total disconnectedness away from the finite
  exceptional sets in D §§4–5 do not use absence of diagonal
  segments, apart from the assertion ruling out $45^\circ$.
  Constant-angle families on a face at that angle are included
  by the second rule of D §5. The proof of finiteness in D §4
  treats $45^\circ$ as exceptional from the start.
* D §6 holds for this enlarged $Y_{45}$ with alignment required
  only in the ideal union with the collars. Indeed for a
  representative not already at this angle the connection on
  a single assignment is in that union. For an unaligned
  representative at this angle, fixed-angle purity gives the
  identical exclusion by local one-gate motions. This uses only
  the actual walk in the limit. In particular a point also on
  a principal continuum has that very component reaching
  alignment, in the full box. The smaller box has no
  $0^\circ,90^\circ$ roots. By the possible alignment
  differences in D §6 the new set is therefore disjoint from
  every other exceptional set. The two critical angles
  $22.5^\circ,67.5^\circ$ still use only the smaller box and
  D §7 is unchanged.
* Collapse $Y_{45}$ to one point and use the other groups of
  D §7 as there. The quotient $Y'$ is compact metrizable and
  zero-dimensional by D §§5,8. A network link in the smaller
  box identifies all its boundary members, as does any
  connected set on one principal assignment in the full box.

We check the marks possible over the new point. Any representative
there either has angle $45^\circ$ or is joined on one principal
assignment to a placement aligned at $45^\circ$. This follows by
D §6 and the definition of the first quotient, including the fact
that ordinary mirror identifications have just one angle and miss
the principal continua. At alignment the supports of one pair
are perpendicular diagonal lines and those of the other pair
are either horizontal and vertical or
$$
                     (x-x_*)(y-y_*)=k\ne0 .                    \tag{7}
$$
An inner mark cannot occur. The strict exclusion around its
preliminary record would require that slot to travel across
the record on one of these supports. None admits a local
maximum of width strict on one side.

**Corner check.** No placement with $a\le\lambda,\ i\ge\rho$
or $b\le\lambda,\ j\ge\rho$ occurs at $45^\circ$ or can be
joined to an alignment there on a single such assignment in the
full box, for sufficiently extreme outer cuts. Otherwise pass
to a limit, taking $A=O,\ P=U$ at the corner by symmetry. Its
angle is $90^\circ$. The motion is nontrivial, so the assignment
stabilizes as in D §1. At the $45^\circ$ placement $P$ cannot
still be $U$. Indeed with the widths of §3 the $45^\circ$
relations give $Y_C=Y_P-X_P+X_B$, impossible by (6) and
distinct positions. Thus $P$ moves from $U$. This excludes a
coordinate line at $P$ by $X>0$ and (6), and (7) cannot pass
through both $O$ and $U$. Therefore $P$ moves on the diagonal
of slope $-1$ from $U$, and $A$ is on the line of slope $1$
through $O$. The latter slot is fixed by $Y+X>0$ off $O$.
The assignment origin is $(1/2,1/2)$. At the corner $B,C$
are at height $1/2$ by midpoint and perpendicularity, forcing
the zero complementary level. This is a fan, hence consists
of squares. But at angle $45^\circ$ with $A=O$ a square would
have $X_C=0$ and $Y_P=Y_C=1$, again impossible. This proves
the check. The simultaneous lower and simultaneous upper
outer marks were already excluded by L §5.

Consequently over the new point there are only outer marks
and no joint left and right mark. The old fixed classes have
the same property by D §8. We may now apply the boundary index
argument there. It supplies nested symmetric clopen neighborhoods
of a fixed point shrinking to it, with preimages $N_m$ on the
boundary, such that
$$
              I(N_{m,L})=I(N_{m,R})=1 .                        \tag{8}
$$
Here the subscripts separate left and right outer marks as in
L §6. Any fixed point other than the new one is excluded by
D §9, unchanged. In that argument a network on either collar
at $45^\circ$ already puts the limiting representative in the
new class, and all other directions are treated there. Thus
the point is the image of $Y_{45}$.

## 9. One link across the two collars

We explain how to retain the **same** first-limit component in
both collars, without hypothesizing an extension symmetric in the
physical plane. Regard a root on either interface with the smaller
box as a shared root. All the proper inner faces and the exposed
corner walls of the omitted open corners will be called the
unwanted faces. The remaining external faces are the actual
extensions, distinguished as left or right.

Fix $m$ large in (8). At sufficiently late fixed stages, label the
shared roots by the clopen partition $N_{m,L},N_{m,R},N_m^c$ of
the limiting boundary. Use disjoint small closed neighborhoods
containing these compact sets in their interiors, and within
$N_m^c$ use just the portion needed. There must be a component
of the **whole** first-limit root space meeting $N_m$ and also
having one of the following properties:

1. it reaches a shared root outside $N_m$,
2. it reaches an unwanted face,
3. it reaches actual extensions of both sides.

For if not, in the zero-dimensional space of components give
the components meeting $N_m$ two disjoint clopen neighborhoods,
allowing either one to be empty. Call them left and right.
Make both avoid the first two events and make each avoid the
actual extensions on the other side. This is possible by
separating the compact images of the indicated sets, first
near the components meeting $N_m$ and then within that
neighborhood.

Use the boundary formula of L §6 with these two clopen labels.
The number modulo two of right-labeled hits of $N_{m,L}$ is zero,
by applying the formula in the left collar. Indeed these are its
only right-labeled boundary hits. Likewise the left-labeled
hits of $N_{m,R}$ contribute zero. All the left-labeled shared
hits together contribute zero by the smaller box. Thus the
left-labeled hits of $N_{m,L}$ also contribute zero, contradicting
(8). Formally, extend real functions giving the labels on the
recorded roots, as in N §2. Use a common sufficiently close
piecewise linear perturbation of the three equations on the
actual domains for a late original index. The zero curves in
the positive orientation retain their labels throughout, with
the same boundary protections, by compactness in the records.
They miss boundaries of codimension two by general position.
In the smaller box the counts in the prescribed neighborhoods
are the indices of (8) by boundary homotopy, as in L §6. This
justifies the use of the same counts on the two interfaces.

Take the two limits, first in the $BC$ mesh, then in $AP$, with
extensions shrinking and accuracies as in §8. Fix one of
the three events along subsequences. For each fixed $m$ this
gives a nonconstant link. Indeed the opposite shared labels are
separated and $N_m$ misses all unwanted and actual external
faces. In event 1 the limiting faces carry the specified clopen
labels. These assertions are for fixed $m$, before considering
$m\to\infty$.

For all sufficiently large $m$ only event 3 can occur, and
the link is from networks with common angle $45^\circ$. Here
are details of that inference.

* On a single principal assignment event 1 contradicts saturation
  in the first quotient of D. If another event occurs for
  arbitrarily large $m$, take limits as $m\to\infty$. The motion
  remains nontrivial since the limiting shared class misses all
  the other named faces. Its assignment stabilizes and the
  component containing the limiting shared representative reaches
  alignment at $45^\circ$, by D §6 as used in §8. Neither a
  corner nor an inner mark is possible by the same checks there.
  At an actual extension the slot moves a positive distance in
  time since the shared root is in the smaller box. Thus H §3,
  with the extension rule, would give a through conic with
  vertical tangent. None of the aligned supports in §8 admits
  this.
* Outside the finite list $\Phi$, D §4 excludes every event.
  For the corner walls one uses that to reach such a wall the
  link must also reach another cut, even when it starts on the
  wall's own marked face.
* For a common angle in $\Phi$ other than $45^\circ$, suppose
  the events are possible for arbitrarily large $m$, fixing
  that angle $\phi$. The proof of D §6 at the limiting
  representative applies, now allowing its alignment in the
  ideal union with both collars. In detail if the representative
  has angle different from $\phi$ it reaches that angle on one
  attached assignment by N §3 and stabilization. If its class
  lies on any nonconstant principal continuum, uniqueness and
  fixed-angle purity at the mark give alignment on that component
  as in D §6, even for shrinking links. Otherwise the class
  has just one angle. Since the class is also over $Y_{45}$,
  this forces the difference from $45^\circ$ to be zero or at
  least $45^\circ$. But neither $0^\circ$ nor $90^\circ$ occurs
  on this domain.
* At $45^\circ$ event 1 contradicts the enlarged definition of
  $Y_{45}$ and saturation. Event 2 is impossible by §8, since
  its witness is either at the common angle or joined to it on
  a single aligned assignment by N §3.

This proves the inference. Take the resulting link for fixed
large $m$. At an actual extension witness the exact-direction
set in the limit reaches this same face. Otherwise the N §3
connection to that set moves the marked slot on a single
aligned assignment, impossible by the through rule as above.
By (6) the actual upper faces admit no $45^\circ$ root. Thus
the limiting exact set reaches **both $A=O$ and $B=O$**.

## 10. Retaining the low branch in the two limits

We need the order argument of N §7 only on certain intervals
of the $B$ time. We give the interpolation detail since the
passage need not be simple in the middle.

At angle $45^\circ$ write $X_A=r,\ X_B=s,\ X_P=w,\ X_C=k$
for positive or zero widths, and $Y_A,Y_B,Y_P,Y_C$ for heights.
Use the two diagonal coordinates of the center,
$$
 \begin{split}
   \nu&=Y_A+r=Y_P-w,\qquad \mu=Y_B+s=Y_C-k,\\
   w-r&=s-k=\mu-\nu,\qquad
   Y_P=\mu+r,\quad Y_C=\nu+s .                                  \tag{9}
 \end{split}
$$
By N §3 we can join the two marks by a continuum $Q$ of such
tuples, with times on the original passages, keeping the inner
bounds and orders. We can take $Q$ as a limit of compact connected
sets $Q_n$ satisfying (9), with $B,C$ exactly on their passages,
$A,P$ tending uniformly to theirs, and with centers lying on
**countably many coordinate lines** for each $n$. We keep the
marks in $Q$, and no longer require omission of the corners.

For clarity, fix the coarse $AP$ stage $n$ and pass to the
intermediate limit of the exact direction sets in positions
and times. The common direction can be taken exactly
$45^\circ$ at late stages by N §4, using a diagonal sequence
if necessary. The two fine slots are exact, with one minor
convention: take the lengths of extensions for $B,C$ tending
to zero with their own mesh, as permitted in §8. The centers
of these intermediate marked sets are covered by N §5.

Use N §3 on all bridges of these intermediate marks. Keep the
fine times by that proof. Every interpolation with nonconstant
center runs along a coordinate line from a **countable** list.
If $BC$ is the aligned zero pair, the line carries a nontrivial
interval from one fine slot. If $AP$ is that pair, the axis
is through the center of the complementary conic (7) in the
fine slots. At a zero level both fine slots move on the two
different coordinate lines through that center, by the fan
formulas at alignment. These supports on the walk are countable
by N §2. Taking closures adds no problem. Interpolations of
center diameter bounded below have only finitely many possible
lines: for (7) one fine slot moves a definite distance, and
for the fan both do. Interpolations of vanishing center
diameter add only limiting centers of the compact marked set.

The coarse times may be retained with an error tending uniformly
to zero in the positions on their passages. Here is a detailed
justification. Along each interpolation allow continuous coarse
times between the two corresponding endpoint times, joining
those endpoints. The best possible uniform error in the two
positions on $f$ tends to zero uniformly over these choices
of bridges as $n\to\infty$. Otherwise take offending bridges
and pass to limits. Their four slot projections now follow the
walk. Each moving projection lies on a stabilized support by
N §2, with injective time inverse, and a constant projection
has just one time on the connected bridge. The interpolation of
N §3 therefore lifts exactly to those limiting time intervals.
Indeed in a rotating frame its formulas use linear interpolation
of one positive length and the positive square root for the
other, so the interpolating position paths themselves converge
uniformly, even if the limiting interpolation is constant.
The limiting time lifts, adjusted linearly for the small endpoint
errors and clamped to the two endpoint times, give the required
vanishing errors, a contradiction. When coarse times over short
extensions occur, use their nearest endpoint on the original
passage for this error estimate.

Include all these paths with the marked set and take closure.
The bridge principle N §1 gives one component containing the
marks. This gives $Q_n$ with the stated properties. Pass to
a limit for $Q$. The orders there follow also from connectedness
and impossibility of equality at adjacent slots. In particular
the construction does not substitute time inverses on arbitrary
parts of the middle piece.

At every member of $Q$ we have $\nu,\mu\ge0$, with equality only
at $A=O,B=O$ respectively. Also $\mu,\nu<1$ by (6), (9) and
distinct positions. At a member with $A=O$ write
$$
            \mu=M,\qquad k=K.
$$
Then
$$
      P=(M,M),\quad B=(M+K,-K),\quad C=(-K,M+K),
                       \qquad M,K>0 .                          \tag{10}
$$
Indeed $M=0$ is impossible, and $K=0$ would give $P=(1,1)$.
Fix one such member. Its $B$ is in an open low excursion
of the middle, or on the initial piece. In the latter case
the initial piece must have $X$ strictly increasing, since
the opposite anchor orders would force strictly increasing
height. Call the closed excursion or closed initial piece
$E$. Choose the member (10) minimizing $M$ among the $A=O$
members of $Q$ with $B$ time in this same $E$. Its $B$ time
is strictly interior by (10).

In $Q_n$ take the component through an approaching point
restricted to the $B$ time in $E$. It reaches an endpoint of
$E$ by boundary bumping since the other mark has $B$ time
tending to zero. To avoid any endpoint ambiguity, if $E$
begins at zero replace that end by a small positive time
whose $\mu$ value is less than the chosen $M$.
Pass to a limit $Q'$ within $Q$. We claim throughout $Q'$
$$
      \mu\ge M,\qquad s\ge M+K,\qquad
      C\ \text{is terminal},\qquad Y_C\ge M+K .                 \tag{11}
$$

In the restricted components $0<\mu<1$ with uniform slack
for late $n$, by compactness and the choice of $E$. In the
orientation of increasing width, $J_{a_0},J_{c_0}$ increase
weakly along $E$. Here $s<c_0-Y_B$ since $\mu<1\le c_0$.
Thus $s$ is uniquely and strictly increasingly determined
by $\mu$. Indeed $J_{c_0}<0$ on this part, so between two
such times the same bound holds and the slope bounds in §2
are strictly inside $(-1,1)$. This uses $Y_B-a_0\ge c_0-Y_B$
on $E$ by $Y_B\ge l$. In particular the secant slopes of
$s(\mu)$ are strictly greater than $1/2$ locally.

The $C$ time determines $\mu=Y_C-k$ and hence
$\nu=Y_C-s(\mu)$. When $E$ is a middle excursion, $\mu>p$
already forces terminal $C$. In the remaining case the
initial piece has the horizontal graph bounds just used.
No nontrivial subinterval of the represented $C$ times can
be nonterminal. Otherwise there would be one on a width
graph with $|\Delta Y_C|<|\Delta k|$ for distinct widths.
Indeed use a subinterval off $p$, or a horizontal one if
$Y_C=p$ throughout. The bounds in §2 are strict here since
$k<Y_C\le1/2$ by $\mu>0$, with $Y_C-b_0>k$ above $p$
and $c_0-Y_C>k$ below. Along that graph as $k$ increases
$\mu$ strictly decreases and $\nu$ strictly increases,
by the secant bound for $s(\mu)$. This contradicts the
countable lines. Thus $C$ is terminal unless its projection
is a singleton. If this last alternative persists along a
subsequence, (9) fixes $\mu,\nu,s$ on $Q'$ and $B$ cannot
reach an endpoint.

Now $Y_C$ strictly orders the $C$ interval and
$$
                          Y_C=\nu+s(\mu).
$$
By the countable-line observation of N §7, both summands
are nondecreasing in this order. This passes to $Q'$.
There $\nu\ge0$ and every $\nu=0$ member has $\mu\ge M$
by the minimizing choice. Comparison with (10) proves (11).

## 11. The endpoint contradiction

By (11) the endpoint reached has $Y_B=p$. There $s>p$.
For a middle excursion use $M>p$ at (10), and for the
initial piece use $J_{a_0}\ge J_{a_0}(O)$, giving
$s^2\ge p^2-2a_0p$ (and $s>0$). Thus
$$
              Y_P=\mu+r\ge p+s>2p,\qquad Y_P>M+K .
$$
For the second strict inequality use $p>0$, or if $p=0$
use strict increase of $s(\mu)$ when passing from
$Y_B=-K$ to $Y_B=0$ with $\mu$ nondecreasing.

This puts $P$ on the terminal piece. Indeed otherwise
$2p<Y_P\le1/2$ and it is in the high part of the middle,
where $J_{b_0}\ge-(p-b_0)^2$. But $w\le Y_P$ by (9), so
$$
               2(c_0-2p)(Y_P-p)\le p^2 ,
$$
impossible since $p<1/4$.

Let $C_0$ denote the time of $C$ in (10). Initially $P$
has earlier time than $C_0$, by its lesser height and
the terminal order. At the endpoint just found it has later
time. Restrict in $Q'$ to the component through (10) with
$P$ time at most $C_0$. It reaches equality. Throughout this
component $A$ has earlier time than $B$. In fact time equality
would give $\mu=\nu$, $r=s$, and $P,C$ reflected copies
of the same position at width $s$. But $C$ is terminal with
time at least $C_0$ by (11). The terminal nonrepetition
in §7 forces both times to equal $C_0$, unless $C$ is the
terminal divider itself, when again its time is $C_0$.
In either case its width $K$ is less than $s$ by (11).

At $P$ time $C_0$ we have $w=K,\ \nu=M,\ r\le K$ by (9).
If $E$ is the initial piece, $A$ is earlier in this same
piece and $Y_A+r=M$ forces $r=M+K$ by uniqueness on $E$.
If $E$ is a middle excursion, $Y_C=\nu+s\ge2M+K$
gives $M<1/2$. At the original $B$ of (10),
$J_{c_0}\ge-(c_0-p)^2$ gives
$$
    2(c_0-M)K\le M^2-2c_0p+p^2\le M(M-p),
    \qquad 2K<M-p .
$$
It follows that $Y_A-r=M-2r>p$, so $A$ must be terminal,
again impossible before the low $B$. This proves the
theorem of §7. $\square$

## 12. Distinct switches around a positive last divider

**Theorem.** Under the range hypothesis of §7 the case
$$
             p<q,\qquad p\le1/2,\qquad 0<q<1
$$
is impossible.

Write $e=c_0\ge1,\ D=d_0\ge2$ for the upper track endpoints
and
$$
                    F_v=X^2-Y^2+2vY .
$$
Use §2 and let $\tau$ be the last time at height $q$. Then
$F_e$ is nondecreasing up to $\tau$, and $Y,F_D$ increase
thereafter, strictly for $Y$. Also $F_D$ is nondecreasing
in a neighborhood of every time at height above $q$.
Indeed these times are after the first $q$, with $S=J_D$
there. Throughout the initial part up to $\tau$,
$$
                 Y-X<q\le e/2 .                                \tag{12}
$$
Above $q$ use $J_{b_0}>-(q-b_0)^2$ on complete excursions,
by §2. We have (6) and $Y+X>0$ off $O$ by $F_e\ge0$ up
to $\tau$.

Thus §§8–10 apply up to and including (10), with the same
two meshes. In particular at the upper inner records one
can again use $J_{b_0}$ in reversal, and at the lower ones
use the increasing $J_e$. Write subscripts $0,1$ for chosen
marks with $A=O,B=O$ respectively. At mark 0 we have (10)
and at mark 1 the reflected formulas with $\nu=L>0$,
$\mu=0$ in place of $\mu=M,\nu=0$. Write $i_r,j_r$ for
the corresponding $P,C$ times as in §8. The two lower
nonzero marks are at negative heights, hence before $\tau$.
In particular
$$
  0\le V=F_e(B_0)=M^2-2(e-M)K\le M^2,\qquad
          F_e(C_0)=2eM-V,\quad F_e(P_0)=2eM .                   \tag{13}
$$
Use the reflected formulas at mark 1. We choose mark 0
with **least $M$** over $Q$.

### An ordered sweep estimate

Use the variation argument of
the single-anchor test[†](#ref-one-anchor-lens) §3 in the
particularly simple case of $45^\circ$. Take the $C$ time
sweep from $j_1$ to $j_0$, imposing the $B$ bound in time
from zero to its time at mark 0. On the intermediate continua
$Q_n$ use approximations to these times. As in that proof,
first span the two upper times by a subcontinuum confined
between them. At its first end the lower times must tend to
zero since $\mu=0$ there in the limit. If the lower bound
at the other end of its allowed range is reached somewhere,
trim to a lower-time span up to that bound, retaining that
upper starting end in the limit. Equivalently use the component
at the starting witness truncated at the upper bound on $B$
time. Thus the $\mu$ sweep reaches $M$ in the limit since either
final target gives $M$. The lower time projection lies before
$\tau$ and $F=F_e(B)$ ranges in $[0,V]$ up to vanishing errors.

Take first visits to $0<\mu<M$ in the selected $C$ time
direction, paired as in that proof on countably many fixed
$\nu$ lines of the intermediate centers. Dots below are
derivatives in $\mu$ on those pieces. With
$G=F_e(C)$, $G_D=F_D(C)$ we have
$$
 \begin{split}
 F+G &= 2(e\mu+e\nu-\mu\nu),\\
 \dot F+\dot G&=\frac{2e^2-F-G}{e-\mu},\\
 \dot F+\frac{e-\mu}{D-\mu}\dot G_D
    &=2(e-\mu)\left(1-\frac{k}{D-\mu}\right)+2s
                  \ \ge\ \frac{e^2-F}{e-\mu},\\
 \dot F+2(e-\mu)\dot Y_C &= 2(e-\mu)+2s .
 \end{split}                                                   \tag{14}
$$
Here use (9), $Y_B=\mu-s,\ Y_C=\mu+k$, and
$0\le k\le1-\mu\le(D-\mu)/2$. In particular
$F=2e\mu-\mu^2-2(e-\mu)s$. Each differential identity is
needed only where the upper quantity differentiated on its
left is monotone in $C$ time.

The integral of $|\dot F|$ over these pieces is at most $V$
in the limit, and the same bound with transformed endpoints
holds for $-\log(e^2-F)$. This is exactly the area-formula
argument in the cited §3: every nonplateau value specifies
the $B$ time by monotonicity, hence specifies $\mu$, and
plateau values form a countable exceptional set. For $G,G_D$
or $Y_C$ on an indicated interval of monotonicity their
integrals of absolute derivative are bounded by their
oscillations in the appropriate time range. One uses the
estimates first on closed inner $\mu$ ranges, and then
exhausts $(0,M)$. The formulas are exact on the two fine
slots. When a time range terminates at $\tau$ we can take
the exact time $\tau$ in the upper projection if there are
approximating times on both sides. Otherwise the range is
already on the desired side. Any vanishing extra time
interval contributes only a vanishing $\mu$ range by
continuity. These conventions also apply to subcontinua
in a fixed open time window below.

### Ordering the two upper times

Always $j_1<j_0$. Otherwise the times are different since
$\mu$ differs and the sweep goes backward in time. Whenever
$Y_C\le q$ use $C$ before or at $\tau$ and
$G\le2eY_C\le e^2$, giving
$$
                     \dot F\ge\frac{e^2-F}{e-\mu}
$$
by the second identity of (14). Above $q$ use the third
identity and the local monotonicity of $G_D$. The inequalities
hold almost everywhere by restriction to the respective
intervals, using also the whole part before $\tau$ for $G$.
Integration of $\dot F/(e^2-F)$ gives
$$
                \log\frac{e^2}{e^2-V}\ge\log\frac e{e-M},
$$
or $V\ge eM$, contrary to (13).

We record also an exclusion when all four times are strictly
before $\tau$. A strict order $b<a,\ i>j$ is impossible.
In fact by (9),
$$
                 F_e(P)-F_e(C)=F_e(B)-F_e(A).
$$
Both differences would have to vanish. A small nontrivial
limiting continuum there would have the two levels constant
by countability of plateau levels. Use components in small
closed balls reaching their spheres as in the cited test §4.
The oscillations of $F,G$ tend to zero, whereas
$\dot F+\dot G=2(e-\nu)$ is uniformly positive by §10.
Any nontrivial $\mu$ sweep in either direction is therefore
impossible by the same first-visit estimate. At constant
$\mu$, (14) fixes $\nu$ too, then (9) and the fixed levels
fix every position since $\mu,\nu<1\le e$. This contradicts
absence of pauses.

## 13. The two budgets

Choose mark 1 maximizing $j_1$. If $i_0<j_0$ then
$j_1\ge i_0$: otherwise the $C$ projection crosses time
$i_0$ where $\mu=0$, another mark 1. Also, whenever
the $P$ or $C$ projection includes $\tau$ we have
$X(\tau)\le q$, since $Y-X$ on either projection is
nonnegative. Thus $F_e(\tau)\le2eq$ in that case.

**If $j_1\ge\tau$**, both $C$ ends are terminal. Then $L\ge M$.
Indeed for terminal $P_0$ we have $i_0<j_0$ by the heights
so that $j_1\ge i_0$. Otherwise $P_1$ is terminal since
$Y_{P_1}-X_{P_1}=L\ge q$. Hence the $P$ projection crosses
$\tau$, giving $2eM\le2eq$ and $L\ge q\ge M$. Now the last
line of (14) on the whole sweep gives
$$
              2eM-M^2\le V+2eK=M^2+2MK .
$$
This is impossible since $M+K<1\le e$.

**If $j_1<\tau<j_0$**, $P_0$ cannot be terminal by
$j_1\ge i_0$ when $i_0<j_0$. We have
$$
   i_0\le j_1,\qquad 2eM\le F_e(C_1)\le F_e(\tau)\le2eq,
                     \qquad M\le e/2 .
$$
Use $\dot F+\dot G$ up to $\tau$ and
$\dot F+2(e-\mu)\dot Y_C$ afterwards. In the first
part $G\le e^2$ and $F\le V$ in the limit, so the first
integrand is at least $e-V/e$, up to vanishing errors.
The second integrand is at least $e$ since $\mu\le M\le e/2$.
The upper oscillation costs at most
$2e(q-M)+2e(M+K-q)=2eK$. Therefore
$$
 (e-V/e)M\le V+2eK
               =\frac{eM^2-MV}{e-M}\le(e-V/e)M .
$$
The left inequality is strict: on closed inner intervals
of the sweep the first bound gains from $e-\mu<e$, the
second from $\mu<e/2$. This excludes the mixed case too.

**If $j_0\le\tau$**, $i_0<\tau$ by (12). Both upper
endpoints of the sweep are in the first interval of
monotonicity. Since $F+G\le V+F_e(C_0)=2eM$ up to vanishing
errors, the second identity of (14) gives
$$
        2e(e-M)\log\frac e{e-M}
              \le V+F_e(C_0)-F_e(C_1)=2e(M-L).
$$
Consequently $L<M$, and $j_1<i_0$. We must have $i_1<\tau$
as well. Otherwise the $P$ projection through $\tau$ gives
$M\le q\le e/2$. The displayed inequality and
$\log(e/(e-M))> M/e$ give $L<M^2/e\le M/2$. But the
reflected form of (13) gives
$$
             Y_{P_1}\le L+\frac{L^2}{2(e-L)}<M\le q ,
$$
impossible on the terminal piece.

Now apply the last exclusion of §12 at mark 1. It gives
$i_1\le j_1$, since $b=0<a$ there. The $P$ projection from
$i_1$ to $i_0$ thus hits the time $j_1$, where $\nu=0$.
This is a mark 0 with parameter $L<M$, contrary to the
minimizing choice. All cases have been excluded. $\square$

## 14. A last divider at or below zero

In this and the next sections keep $l<Y<h$ at all interior times,
$p\le q\le0$. We give some more exclusions, and independent local
tests for the overhang. The subscript convention of §7 remains
in force. In particular
$$
                  b_0\le -c_0\le-1,\qquad d_0\ge2-b_0 .
$$

Suppose first that $p<q$. We may assume a last visit $\tau>0$
to $q$, as otherwise $J_{b_0}$ is monotone throughout. On
$[\tau,1]$ this function is nonincreasing by the end values.
On that interval $J_{d_0}$ is nondecreasing, as the other
choice is excluded by the half-height test[†](#ref-favorable).
Thus $Y$ increases strictly from $q$ to $1$ with $X=g(Y)$
locally Lipschitz at positive width, by subtracting the two
bounds. The same assertions about $[\tau,1]$ apply to $p=q$.

Before $\tau$ we have
$$
                         Y-X<0
$$
except at $O$. Indeed on complete high excursions the
$J_{b_0}$ bound of §2 gives $Y-X<q$. If $q<0$ the high piece
from zero to the first hit of $q$ has $J_{b_0}$ nondecreasing
by comparison with the initial value. At positive heights
there $X^2\ge Y^2-2b_0Y$. Also if $p=q$ still $Y<1$ off
$U$, by the half-height test on complete high excursions
and on this initial piece as in §7.

**If $p<q$ and $S$ is nondecreasing throughout, there is a
contradiction.** Indeed $F_{c_0}$ is nondecreasing up to
$\tau$. This follows exactly as in §2, including on an initial
high piece by interpolation between $b_0,d_0$.
For $q<0$ use §§17–19 below, which do not
require this claim. The necessary increasing-width
diagonal of (23) has $\mu<1\le c_0$, so that
$F_{c_0}$ decreases strictly along it. This is
impossible before $\tau$, and after $\tau$ height
increases strictly. We make no inference that a
negative-height lower mark must precede a negative
divider.

For $q=0$ use (12) with $0$ in place of $q$
on the left inequality, omitting $O$. Now $Y+X>0$
off $O$ since terminal heights are positive. The
inner and outer checks and §§8–10 up to (10) work
unchanged. Apply (13), the ordered sweep of §12
and the last line of (14). The nonzero lower
marks precede $\tau$ by their negative heights.
Both upper slots necessarily stay on the terminal
piece since $Y-X\ge0$ there is required by (9),
and the upper time bounds exclude $O$.
A backward $C$ sweep would give
$2eM-M^2\le V\le M^2$ as in §13, impossible. Thus $j_1<j_0$.
Maximize $j_1$ as there, giving $L\ge M$ by the terminal
order. Now use the first budget of §13 to get the contradiction.

This also excludes **all of $p<q=0$**. Indeed if $S$ is
not nondecreasing throughout, it is nonincreasing on a
short initial interval. On that interval $Y<0$ off $O$,
as $J_{d_0}\le J_{d_0}(O)$ and $X>0$. Up to the first
return to zero height, $J_{c_0}$ is nondecreasing by
its end values. At that return $S>S(O)$, so $S$ is
nondecreasing from there on. This gives exactly the same
$F_{c_0}$ monotonicity up to $\tau$, sufficient throughout
the preceding argument.

Consequently for $p<q<0$ there is at least an initial
subinterval on which $Y$ is strictly decreasing and $J_{d_0}$
nonincreasing. Indeed $S$ decreases to its minimum by §1
and $J_{b_0}$ is nondecreasing to the first $q$. In
particular in this case $Y<0$ initially. On the first
high interval either this decreasing-height description or
the description by a width graph applies if $p=q<0$ as well.

## 15. A comparison with one off-axis side at a lower anchor

Use local coordinates at $O$. Suppose the walk has two passages
$$
                    (\pm q,v(q)),\qquad 0\le q\le Q ,
$$
where $v(0)=0$ and $v$ is strictly decreasing and Lipschitz.
Suppose also there is a point $(0,b)$ on $f$ with $b<0$
and a departure on one side, and $-b$ is interior to a
vertical traversal of $f$. Reflect to take the departure
on the right, meaning that arbitrarily close to the indicated
visit there are points of positive abscissa. The vertical
need not be a genuine passage.

**Graph comparison.** Another graph $(\pm x,u(x))$ on $f$
from zero satisfies $u(x)\ge v(x)$ for all sufficiently small
$x>0$, on **either side**. On the right, if $u\le0$ on an
initial interval, the two graphs agree initially. Thus in
this latter case the extra graph cannot be on a distinct
time side.

We allow a departure reaching the right by arbitrarily short
excursions. Fix a short parameter interval $D$ on $f$ starting
at $(0,z_0)$ with $z_0$ near $b$ and then of strictly positive
abscissa. Take the last hit of the axis before a positive
position in the prescribed small neighborhood. Write $z$ for
its varying height. Use the vertical $F$ with slack about
$-z_0$, choosing $D$ short relative to the original slack at
$-b$. For the short contacts use
$$
       X=(\sigma x,u(x)),\quad V=(q,v(q)),\quad \sigma=\pm1.
$$
Trim the $q$ interval at a positive value $Q'$ so small that
the final abscissa on $D$ exceeds $2Q'$, then take $x$ small.
At roots the three equations become
$$
 D_x=\sigma x+q,\qquad F_y=u+v-z,\qquad
                 J_z(X)=J_z(V),\quad J_z=X_1^2-(X_2-z)^2 ,       \tag{15}
$$
where $X_1,X_2$ in the last definition are dummy coordinates.
The corresponding slope of $XV$ is
$$
                \theta=\frac{\sigma x+q}{u+v-2z}.
$$
In this proof $\theta$ is a slope, not an angle.

For a proposed strict inequality $u(x)<v(x)$ use
$x\le q\le Q'$. The two values of the last residual at
these bounds have strict opposite signs uniformly in $z$,
because $J_z(V)$ increases strictly, both ordinates exceed
$z$ and at $x\to0$ the upper bound has slack. In particular
$q>x$. For $v(x)<u(x)\le0$ use only $\sigma=1$, with
$0\le q\le x$. Again there is strict bracketing since
$J_z(X)>J_z(O)$ and $J_z(X)<J_z(x,v(x))$.
Now $q<x$. In either test $\theta>0$ is as small as desired:
$q\to0$ uniformly as $x\to0$ by (15).

On each compact interval of the indicated strict inequality
the degree in $q,D,F$ for the pin $X$ is odd. Indeed deform
the last test at midpoint solutions to an affine $q$ test
using these strict signs. At its target the horizontal
bracketing is strict on $D$, even for $\sigma=-1$, and the
vertical bracketing is then strict on $F$. The intervals
with a moving $q$ bound can be identified affinely with
a fixed interval. The original midpoint and perpendicularity
tests give the same calculation by elementary elimination
on midpoint roots. The angle is unambiguous, the diagonal
lengths have positive lower bounds and the orientation is
fixed on the roots of each test, by the strict orders.
As in the reversal test[†](#ref-mirror-turn) §3 this gives
links spanning the pin interval. Use W and N, with $X,V$
sent fine first.

### A connected limit at the exact slope

In a network use the exact-direction interpolation of N §§3,5.
When $\sigma=1$, in this interpolation $q$ is nonincreasing
in $x$. To see this first take the intermediate limit with
$X,V$ on the graphs. In coordinates along the diagonals
$$
 \begin{split}
       \nu&=u(x)-\theta x=v(q)-\theta q,\\
       2\mu&=x+\theta u(x)+q+\theta v(q),\\
       x&=\frac{2\mu}{1+\theta^2}
                  -\frac{2\theta\nu}{1+\theta^2}-q(\nu).
 \end{split}                                                     \tag{16}
$$
Here $x$ determines both coordinates and $q(\nu)$ is the
strictly decreasing inverse. The last two terms in the last
line give a strictly increasing function of $\nu$, by the
Lipschitz bound and small $\theta$. As in N §7 the centers
are on countably many coordinate lines, so the two summands
in this expression for $x$ are nondecreasing in $x$. This
persists in the final interpolation. One may use the
plane version of N §3 throughout, since both fine graphs
are injective. In either sign of $\sigma$ any exact tuple
on the final interpolation satisfies (15), with $X,V,D,F$
in their respective projected intervals. In the negative
case $\sigma=-1$ the condition $q\ge x$ follows also from
$D_x\ge0$, and equality away from an end at $u=v$ is
impossible. The interpolation does not impose any artificial
simultaneous restrictions on the slots.

### Getting to a gap end

First use $\sigma=1$. To exclude $u<v$ take a gap of
this inequality starting at $s$ with $u(s)=v(s)$, possibly
$s=0$. Test $[s+\epsilon,t]$ with $t$ fixed inside the gap
and let $\epsilon\downarrow0$. At $s$ all roots have $q=s$
by strict monotonicity of $J_z(V)$. No limiting part on
one assignment can span from $s$ to any larger $x$ in
this interval. Both $X,V$ would move from the same point
towards larger abscissas. Two parallel lines would have to
coincide. On one nonlinear conic they would retrace the
same local graph, since the Lipschitz bound on $V$ excludes
a vertical tangent. On perpendicular lines the graph of
$X$ would increase, whereas $u<v$ and $v$ decreases.
These arguments use only the projected intervals and the
assignment of the pair. Through a sequence of pin intervals
approaching an end, pass to one assignment on any limiting
part with both projections moving by N §2. Equivalently,
the two supports stabilize directly on shared open portions
of the moving graphs. This does not need a positive length
bound uniform in $\epsilon$.

Thus the exact interpolations have to reach $x$ tending
to $s$ as well as $x$ bounded above $s$. Indeed the two
pin witnesses either belong to the limiting exact sets
or reach them on a single attached assignment, for each
$\epsilon$ separately by N §3. A failure of either
conclusion would give the forbidden assignment in the
limit. The nonincrease of $q$ in (16) is now impossible
since $q=s$ at $s$ and $q>x$ beyond it.

The same argument excludes gaps of $v<u\le0$ ending
at $t$ with $u(t)=v(t)$ by approaching that end from the
left. Both graphs would now move towards smaller abscissas
and the increasing line of $X$ would again give the wrong
order. Also a gap starting at zero is impossible by using
its initial end, even if the other end is not available.
In the perpendicular case the increasing line of $X$
would have positive height. The order (16) would force
$q\le0$ away from the start. These tests prove the
right-side assertions by taking arbitrarily small gaps
or one initial gap.

### The graph on the other side

Let $\sigma=-1$ and again take $u<v$ with gap start $s$.
At this end $q=s$, and $D_x=0$ forces $z=z_0$. Thus
$\theta\to0$ as $x\downarrow s$. At a fixed interior pin
the slope is bounded away from zero. It suffices again
to exclude an assignment spanning from the initial end
into the open gap. Indeed otherwise the exact sets must
approach the initial end and so their common slopes tend
to zero. Hence they cannot have any limit at a positive
distance into the gap. The final witness would now yield
such a spanning assignment.

If $s>0$ is sufficiently small, $2v(s)-z_0$ is interior
to a genuine vertical interval, by C Theorem 5 and
strict negativity of $v(s)$ (there is no need for
$-z_0$ itself to be generic). Choose $t>s$ close enough
that this short genuine passage suffices for $F$ at all
the roots. This is legitimate by the end calculation
and compactness, restricting the vertical from its
original range by excision, then using projected
interpolation in it. Thus $F$ cannot gate. In an assignment
with both $X,V$ moving, the support of $F$ is vertical.
Indeed a moving one-gate principal part must move every
non-gate slot, and in the genuine $F$ slot it moves on
the vertical. This observation applies first with
$\epsilon$ fixed and still to a limiting assignment
by stabilizing the supports or using the equations of
their levels. Four vertical parallels are impossible.
For a vertical-horizontal zero pair $D,F$ the other
pair is on a common level of $J_{z_*}$, where the
origin is $(0,z_*)$ and $z_*$ is the height of $D$
near $b$. This contradicts the strict increase on $V$.

If $s=0$ take a limit of the spanning assignments. Both
$X,V$ move on their supports from zero, and $D,F$
approach $(0,z_0),(0,-z_0)$ there. A common line would
have to carry both graph germs in opposite abscissa
directions with strictly negative heights. Perpendicular
lines are impossible: the designated reflected copy of
$V$ is present too, giving three rays in an open
semicircle with unequal consecutive gaps, unless the
two left germs already coincide. Use C §9a. Finally on
a common nonlinear conic the tangent at zero must be
horizontal. Indeed write its defining quadratic as
$(Z-o)^T L(Z-o)$ with $L$ symmetric and traceless.
Equality of the complementary level of $D,F$ at the
two limiting positions gives $(Lo)_1=0$, by rotating
the matrix through a quarter turn on one side. Thus
the equation gives a horizontal tangent at zero. The
two graphs on the left, $X$ and the reflection of $V$,
have identical nonzero coefficients of the quadratic
term. If distinct they contradict the two close
coefficients test of C §9a. This completes the proof.

## 16. Transport past a single lower visit

Here is a useful strengthening of the order supplied by the
two meshes. Keep $BC$ fixed and let $AP$ tend to the walk,
**including a fixed small interval on the actual continuation**
at $A$. Use common direction $45^\circ$ at the stages.
In the intermediate interpolation of N §§3,5 the diagonal
coordinates of §10 are covered by
$$
               \mu\in E\quad\text{or}\quad \nu\in D,
               \qquad |E|<\infty,\quad |D|\le\aleph_0.          \tag{17}
$$
Indeed the finite list in N §5 belongs to the coarse slots.
It applies to the interpolations with the retained fine times
as well. Each nonconstant interpolating center moves along
an actual limiting axis by N §3. A $BC$ axis therefore uses
one of the finitely many limiting $\mu$. An $AP$ axis of
such an interpolation supplies a nontrivial straight interval
in one of the two fine projections at that $\nu$, so these
additional $\nu$ are countable. Take closures as in §10.

We give a local lemma using just (17). Suppose $A$ has a
connected interval of represented times about a visit at
zero, put that time at $0$, and write
$$
             A(t)=(-r(t),Y(t)),\qquad P=(g(z),z).
$$
Here $r$ is signed on a continuation. Require the $P$
projection locally at the visit to be on a single graph
over $z$, with $g$ locally Lipschitz, and keep the times of
$A$ in a compact connected set of represented tuples.
It suffices that all tuples at time zero have $P$ in an
open graph window as above. Shorten the $A$ intervals
and take spanning subcontinua to stay there. The equations
are
$$
        z=\mu+r,\qquad V(t):=Y(t)+r(t)=z-g(z)=:H(z).             \tag{18}
$$

**One side.** On a time side where $r>0$ and $V$ is
nonconstant arbitrarily close to zero, there is a short
initial interval with
$$
                     Y(t)=M-g(M+r(t))                          \tag{19}
$$
for one fixed $M$ satisfying $H(M)=0$. In particular $r$
is strictly increasing away from the visit. A side with
constant $V$ follows the diagonal $Y=-r$ and again the
width is strictly increasing.

To check (19), take nested compact connected sets spanning
smaller and smaller intervals from zero, confined to those
intervals. If considering both sides simultaneously, span
$[-\delta,\delta]$ in this way. This uses N §1. The
intersection at the visit has $z=\mu$ ranging over a
compact interval $[L,M]\subset H^{-1}(0)$. For sufficiently
small $\delta$, every member of the chosen continuum with
$V\notin D\cup\{0\}$ has $\mu\in E\cap[L,M]$, by finiteness.
On our side $z=\mu+r$ must exceed $M$, so in fact $\mu=M$,
again by finiteness. This proves (19) at all such times and
on their closure.

Choose a short interval ending at one such time. Each
remaining open gap has constant $V$, since its values are
in a countable set. At each of its two ends approximate
by the indicated times and span between those approaching
times inside their time bounds. In the limit $H$ is constant
on a connected $z$ interval containing the two limiting
values $M+r$. The $A$ path on the gap itself follows
one straight line injectively, so its $r$ stays between
the two end values. This extends (19) across the gap.
Finally a return of $r$ on the graph would repeat an
interval of the graph on disjoint time intervals, contrary
to S. Reflect signs for $r<0$, using $L$ in place of $M$.

**Both sides.** Suppose the designated side has $r>0$
and is not initially diagonal. Then the other side either
has a diagonal germ, or $r<0$ on a punctured initial
interval there and
$$
                        Y(t)=L-g(L+r(t)).
$$
Thus the two sides of a true visit must change the sign
of the abscissa unless one has a diagonal germ.

Indeed in a simultaneous spanning continuum as above any
member on the other side with $V\notin D\cup\{0\}$ has
$r\ne0$, with $\mu=M$ if $r>0$ and $\mu=L$ if $r<0$.
In particular at all those times
$$
 V(t)=W(r(t)),\qquad
 W(r)=
 \begin{cases}
      H(M+r),&r\ge0,\\
      H(L+r),&r\le0 .
 \end{cases}
$$
The function $W$ is continuous at zero. If $V$ is
nonconstant arbitrarily early on the other side, repeat
the gap argument on that side. In a gap with endpoints
of opposite signs of $r$, the limiting $z$ interval
contains $[L,M]$ and reaches both $M+r_+$ and $L+r_-$,
where $r_\pm$ are the two endpoint values. Thus $H$
is constant (necessarily zero) over the whole range,
so the same identity holds throughout the gap.
The same proof covers an endpoint with $r=0$ by
limits of the signs. We have obtained a single graph
$Y=W(r)-r$ on a two-sided time window. By nonrepetition
and absence of pauses $r$ is strictly monotone across
zero, as claimed.

## 17. The two lower marks below the last divider

Keep the assumptions of §14 with $p\le q<0$, still strictly
inside the extreme height bounds on the open passage.
We assume there is a visit to $q$, as otherwise the
single-anchor result applies. Write $\tau$ for the last
one. We use the initial, middle and terminal pieces as in
§7, **now divided at $q$**.

**Claim.** We have the conclusion of §§8–10 up to (10),
and $P,C$ are terminal throughout the resulting continuum
$Q$. In particular we have the approximation $Q_n$ for
which $B,C$ are exact, $\nu$ is in a finite list or
$\mu$ is in a countable list at each $n$ as in (17) with
the pairs exchanged,
and $C$ is on the terminal graph $X=g(Y)$, uniformly away
from its ends.

In fact
$$
               Y+X>q\quad\text{everywhere}.
$$
On any open excursion below $q$ the function $J_{c_0}$
is monotone, and its two end values give
$X^2>(q-Y)(2c_0-q-Y)$. The inequality elsewhere is immediate.
Thus $\nu,\mu>q$ in (9). At $A=O$ we have $P=(M,M)$
with $M>0$ by distinct positions, and $C=(-K,M+K)$,
where $K=0$ is impossible as in §10. These two positions
are terminal by §14. Neither upper slot can then cross
$\tau$, since $Y-X<q$ there. Neither can reach $U$ by
(6), as in §9. The assertions follow by compactness,
once the two marks are obtained.

Here are the checks for obtaining them.

* On the initial interval $J_{b_0}$ is nondecreasing and
  $J_{d_0}$ is monotone. If the latter is nonincreasing,
  height decreases strictly by subtraction, so a lower
  inner record $C$ is impossible: $A$ must be earlier and
  yet $Y_C>Y_A$ by H §1. If it is nondecreasing, width
  increases strictly, by the signs of $Y-b_0$ and
  $Y-d_0$. Use H §1 directly. The upper inner checks use
  the same terminal piece as before.
* In the corner check we have to allow $A$ on the line
  of slope one through $O$, now possibly moving. The same
  argument up to that point, using (6) from §14, gives
  the fan with origin $(1/2,1/2)$, with $P$ moving on the
  line of slope $-1$ from $U$. At the corner the square
  has $B=(1/2,1/2), C=(-1/2,1/2)$. Thus $B$ is vertical
  and $C$ horizontal on this assignment. Both are terminal
  there by §14, and $C$ must remain fixed since no horizontal
  interval passes through its time. Near the corner with
  $P=(r,1-r)$ the midpoint equation gives
  $A=(-r,-r),\ B=(1/2,1/2-2r)$. The assigned $P$ interval
  reaches $(1/2,1/2)$, since at alignment $P$ is the fan
  origin. It is terminal, as it is a time interval ending
  at $U$ with heights at least $1/2$. The terminal graph
  therefore has $X=1/2$ just below half height and $X=1-Y$
  just above. But $X^2+Y^2$ strictly increases and
  $X^2+(Y-1)^2$ strictly decreases through this crossing,
  contrary to the ordered crossing test[†](#ref-ordered-crossing).
* The remaining quotient and collar arguments are unchanged.
  The finite list in the approximation is (17) with the
  pairs exchanged, using the same interpolations as §10.

In particular on $Q$
$$
        s,r<1-q,\qquad Y_B,Y_A>2q-1\ge b_0,\qquad
                           q<\mu,\nu<1 .                        \tag{20}
$$
Use $s=Y_C-\nu$, $Y_B=\mu-s$, and the analogous formulas
in the other pair. All the bounds are strict with slack
except possibly the numerical comparison $2q-1\ge b_0$.

## 18. Removing the motions on diagonals

Use any compact connected set of the intermediate tuples
described in §17. Use $b$ for the $B$ time and continue
to reserve $b_0$ for the upper end of the lower track.
Write $s=X_B,\ t=-Y_B,\ y=Y_C$, so $X_C=g(y)$, with
$g$ Lipschitz on the compact interior interval being used.
By (9) and (17) with the pairs exchanged,
$$
 \begin{split}
    \mu&=s-t=y-g(y),\qquad \nu=y-s=g(y)-t,\\
    &\hspace{25mm}\mu\in E\quad\text{or}\quad\nu\in D             \tag{21}
 \end{split}
$$
for $E$ countable, $D$ finite. Denote the two functions
giving $\mu$ by $u(b)$ and $H(y)$.

In the projected $B$ interval take the maximal nontrivial
closed intervals on which $u$ is constant at a value in
$E$. Each traverses a diagonal of slope $-1$, injectively
by S, so $s$ and $t$ have the same signed increments
there. Write $\Lambda(b)$ for the cumulative **signed**
change of $s$ on these intervals, starting from the left
end of the projection. In the upper height interval let
$\Gamma(y)$ be the cumulative length of the analogous
intervals for $H$. They have $g$ increasing with slope one.
Put
$$
  s_*=s-\Lambda,\qquad t_*=t-\Lambda,\qquad
  y_*=y-\Gamma,\qquad g_*=g-\Gamma .
$$
The functions $\Lambda,\Gamma$ use actual intervals, not
arbitrary subsets of the level sets.

**Compensation.** On the connected set
$$
                        y_*-s_*=g_*-t_*                       \tag{22}
$$
is constant. In particular $s_*$ determines $t_*$ since
$y_*$ determines $g_*$. Indeed $g$ is Lipschitz and
$g_*$ is constant on every interval of constancy of $y_*$
by integration.

### Bounds for the lower correction

Consider the $B$ time projection of $Q$ and all sufficiently
late $Q_n$. The strict bounds in (20) hold uniformly.
On an interval at constant $\mu$ the exact formula is
$$
                     J_e=2(\mu-e)s-(\mu-e)^2 .
$$
Thus whenever the active anchor in $S$ is fixed, an
increment of width there costs at least a fixed positive
multiple of its size in total variation of $S$. Here
$\mu$ stays uniformly above $a_0$ and below $d_0$.
Split a diagonal at a change of anchor as necessary.
For $p<q$ we have just two intervals of monotonicity of
$S$, by §1. Consequently the sum of the absolute width
changes is finite. On each monotonicity interval $\Lambda$
is Lipschitz in $S$. These bounds hold also if we take
**all** the diagonal intervals regardless of $E$.

For $p=q$ there is the same bound on the initial and
terminal pieces. There are no diagonal intervals in the
middle. Indeed every complete high or low excursion has
both active quadratics monotone in the same direction by
end comparison, whereas the two slopes in the last
display have opposite signs there. No nontrivial diagonal
can stay at height $q$.

It follows that $\Lambda$ is continuous. We will use the
fact that $(s,\Lambda)$ on the lower time interval can
be covered by countably many Lipschitz parametrizations on
compact parameter sets. Off $p,q$ use compact inner intervals
on which the two active quadratics are monotone. The sum
of their signed values with both signs chosen to make
them nondecreasing is a strict parameter. Indeed their
difference determines $Y_B$, hence the two together
determine $s$, and there are no pauses. Both quadratics
are Lipschitz in this parameter. Thus so are $s$ at
positive width, and $\Lambda$ by the bounds just proved.
On either exceptional height use $s$ itself: $S$ is $s^2$
plus a constant, and we split into the indicated intervals
of monotonicity or use constancy of $\Lambda$ in the middle
when $p=q$. The one possible zero width can be added
separately.

### Proof of (22)

The image under $\Lambda$ of the times outside the open
interiors of its chosen intervals is null. Indeed for the
corresponding cumulative **absolute** change the open
images removed have total length equal to its whole range.
The signed function is one-Lipschitz in this absolute
change. The analogous null assertion holds for $\Gamma$.

Consider the compact set of tuples with $\nu\in D$ and
both variables outside the interiors just removed.
On this set
$$
                     y_*-s_*=\nu+\Lambda(b)-\Gamma(y)
$$
has null range. For each fixed $\nu$ use $y=s+\nu$ in the
Lipschitz parametrizations above. On the represented
parameter subsets both corrections individually have null
range. They are Lipschitz, so both derivatives vanish almost
everywhere on those subsets. The same then holds for
their difference, which therefore has null range by the
one-dimensional area formula. One can extend the two
functions from compact parameter sets before applying
this argument. This proves the assertion by countability.

If $y_*-s_*$ were nonconstant, choose a closed nontrivial
inner interval of its range missing the compact null set.
Span that interval by a subcontinuum confined over it
by N §1. Throughout this subcontinuum $\mu\in E$ by (21)
and the definitions of the removed intervals. Hence $\mu$
is constant. Each projected interval is either a point
or lies on a diagonal counted in the corresponding
correction. Thus $y_*-s_*$ is constant there, impossible.
The identity with $g_*-t_*$ follows from (21).

### Order consequences

If there is no lower diagonal interval, $s=s_*$ determines
$t=t_*$, so width is a strict parameter on the represented
lower times, by absence of repeated continua and pauses.
Also $s$ and $\nu$ are nondecreasing in $y$.

If $t$ is itself a strict parameter, $t_*$ is nondecreasing
in $t$ and determines $s_*$. Indeed the removed increments
are exactly length in the $t$ coordinate. On any interval
of constancy of $t_*$ the open removed pieces have full
measure. Where $s$ is locally Lipschitz in $t$ this makes
$s_*$ constant too, and one can include a zero width by
continuity. In this use the Lipschitz condition away from
zero holds, for instance, on the initial interval with
strictly decreasing height or the terminal interval,
by the two opposite quadratic orders. Therefore $t_*$ and
$y_*$ are in monotone bijection. If their orders agree
then $s(t),g(y)$ are nondecreasing on the respective
projected intervals.

## 19. A necessary descending diagonal

At the marks of §17 take the notation
$$
 \begin{array}{c|cccc}
                &s&y&\mu&\nu\\ \hline
       A=O      &M+K&M+K&M&0\\
       B=O      &0&L&0&L
 \end{array}
 \qquad  M,K,L>0 .
$$
Write $b_*$ for the $B$ time in the first row. Then
on the original passage from $0$ to $b_*$, the sum of
the **positive** width changes over all the maximal
intervals where $Y+X$ is constant is at least
$$
                          \min(L,M+K)>0 .                        \tag{23}
$$
In particular a diagonal of slope $-1$ with increasing
width is necessary. This is a statement about actual
straight traversals, even if exceptional level sets
have positive measure.

Indeed compare approximating members in $Q_n$ in the
order from the second row to the first. By (22) the
change of $\Lambda$ equals the change of $\Gamma$ minus
that of $\nu$, so is at least
$$
                   \min(0,M+K-L)+L-o(1).
$$
The chosen $B$ times are ordered for large $n$ and the
change is bounded above by the total positive changes
between those times. This latter total has a continuous
cumulative function by the absolute variation bound in
§18, applicable to all the diagonals on a common small
enlargement of the limiting projection by (20). This
proves (23).

If $p=q$, all these increasing diagonals must be on the
initial interval. The middle was excluded in §18 and
terminal height increases. Moreover on an increasing-width
diagonal $J_{d_0}$ strictly decreases. Thus on the initial
interval $J_{d_0}$ must be nonincreasing and $J_{b_0}$
nondecreasing, so **height decreases strictly** by
subtraction. In particular
$$
                         \min(L,M+K)\le -q .
$$

If $p<q$, all increasing diagonals in (23) lie above $p$
and on the nonincreasing part of $S$, up to possible
endpoints. Indeed below $p$ such a diagonal would have
$S=J_{a_0}$ strictly increasing and $T=J_{c_0}$ strictly
decreasing. Until the next $p$ the same weak orders hold
by §1. But $T-S$ is strictly increasing in height there,
so that return is impossible. Above $p$ the claim follows
from $S=J_{d_0}$. Its total available drop is at most
$(d_0-p)^2-d_0^2$, since $S$ is always at least
$-(d_0-p)^2$. Thus
$$
           \min(L,M+K)\le
                    \frac{(d_0-p)^2-d_0^2}{2(d_0-1)} .
$$
The strict initial decrease of height in this case was
already obtained in §14.

## 20. A terminal exclusion using a straight ray at zero

Here is a local test independent of (23). Suppose $c_0<2$
and $K$ has a ray $(d,d)$, $d>0$, from $O$. In a sufficiently
small neighborhood of $U$ **every point of $K$ in
$x\ge0,\ y\le1$ belongs to the designated terminal graph**
there. A ray $(-d,d)$ gives the left-hand conclusion.
The rays need not be on $f$.

Indeed set $V=(q,1+v)$ on the right terminal graph,
$-\delta\le v\le0$, with $q=g(1+v)$. For a position
$X=(x,1+u)$ near $U$ with $x\ge0$ and $u\le0$, take
$D=(d,d)$ on the ray and $F=(0,w)$ on the vertical just
below height two. At midpoint $X+V=D+F$ we have
$$
       d=x+q,\qquad w=2+u+v-d .
$$
Perpendicularity then reads
$$
           (v-u)(2+u+v-2d)-(q^2-x^2)=0 .
$$
Choose $\delta$ small enough for genuine traversals on
the indicated punctured intervals, using C Theorem 5 and
$c_0<2<d_0$. The last residual is strictly negative at
$-\delta$ for pins sufficiently near $U$, and strictly
positive at zero unless $X=U$. For a proposed off-graph
pin shorten the upper end to a strictly negative $v$.
The outputs $d,w$ now stay in compact inner ranges of the
genuine traversals. All the strict inequalities hold on
a small ball about the pin. Thus the degree in $V,D,F$
is odd by linear elimination and the two end signs, with
orientation fixed at roots since $v-u=(q-x)d/(w-d)$ and
$X$ is off the graph. One can restrict to a single sign
of $q-x$ if necessary by splitting on the compact root
set. In detail, at the chosen pin $q=x$ on a root would
give $v=u$ and $X=V$, impossible. The two signs contribute
a total of one modulo two, so use one odd part throughout
a smaller ball.

Use W for $V$ and take a short genuine pin passage in the
ball with distinct limiting ends, by first exit. The odd
degree gives a nonconstant connected first-limit family
at a sufficiently late stage, with **only $V$ allowed to
gate**. Thus $V$ is fixed on it. A principal part must
move the three other positions by G §5, impossible as
the opposite supports of $D,F$ are at angle $45^\circ$.
On a mirror with $X$ fixed, $D,F$ would move on a common
line. On a tangent mirror with $X$ moving, $D,F$ are
reflected in the $XV$ line. Its slope $d/(w-d)$ is
arbitrarily small and the reflection of the diagonal
cannot be vertical. These contradictions prove the test.


## 21. Actual sides at the lower end

Return to the hypotheses of §§17–19. In particular height
strictly decreases initially and there is a departure
at height $b_0$ with $-b_0$ in the interior of $J$.

**Claim.** The two designated sides at $O$ have the form
$(\pm x,v(x))$ with $v$ strictly decreasing and Lipschitz
from zero. Each of their actual continuations is a graph
of a Lipschitz function of abscissa on one strict side of
the axis initially. Reflect the horizontal coordinate so
the departure at $b_0$ can go right as in §15. All these
graphs have height at least $v(x)$ at width $x$. A
continuation on the right cannot have nonpositive height
on an initial interval.

If the designation is not initially diagonal, a continuation
staying on the same side as its designated arm must start
with one of the following graphs, with $S>K>0$:
$$
       x,\quad -x,\quad -Kx/(S+x),\quad -Sx/(K-x).               \tag{24}
$$
Here $S$ in (24) is a width and does not denote the
quadratic of §1. In particular if the right continuation
stays on the right, it starts on the upper diagonal.

### Holding a short extension through the fine limit

Explain the argument for $A$, with the designation on
the left. Repeat with left and right exchanged for the
other visit. Use §17 but with the mesh order of §16:
$AP$ fine and $BC$ coarse. Take a positive extension length
at $A$ fixed for the fine limit and tending to zero with
the coarse mesh. This is permitted in §§8–9. More explicitly,
after fixing the clopen neighborhood in (8), choose the
lengths tending to zero, take the coarse stages sufficiently
late for the extension rule, then let the fine stages
tend to infinity. All three events and their exclusions
in §9 use only the final limits with the prescribed
accuracy at off-support ends. Thus we can take the
intermediate exact direction to be $45^\circ$ and the
two actual extension witnesses as there. Indeed after
subsequences the final link has positive scale, so N §4
gives this exact direction on the first-limit families
for all sufficiently large coarse stages and arbitrarily
late fine stages. A failure of this last assertion gives
a contrary diagonal sequence.

At each sufficiently late coarse stage the intermediate
exact interpolation includes $A$ times bounded positively
away from zero, by the other lower mark in the final limit.
It also includes time zero. To see this, if all its times
were positive, N §3 from the witness on the actual
extension would put the $A$ passage **through** this
visit on one aligned support. This is impossible by the
through argument H §3 as used in §9: neither a line nor
a nonzero level (7) works. This argument is already valid
in the fine limit, as the $A$ time interval is on the
walk and has both sides of positive length at the
chosen coarse stage. All exact tuples with this time zero
have $P$ on an open interior part of the terminal graph
for sufficiently late stages, by §17 and compactness.
Thus §16 applies.

The one-sided part there proves the graph statement for
the designation, including the case $Y=-x$. When an
actual time on the extension is represented as well,
use the two-sided argument of §16. Its proof of the
identity $Y=W(r)-r$ on that side uses only that
$V=Y+r$ is nonconstant arbitrarily early there, not
the corresponding assumption on the designation.
Otherwise the actual side too starts on $Y=-r$.
This proves the graph assertion for it and forces a
sign change of $r$ if both sides are nondiagonal.

### When the exact times stop at the visit

In this case N §3 puts the actual extension on one
aligned support up to time zero, again because passage
beyond that time is impossible. If the $A$ support is a
line of the aligned pair, it has slope $1$ or $-1$.
Otherwise the aligned pair is $BC$ and the $A$ support
is (7), or a coordinate line. A coordinate line would
have to contain $O$ and $P=(M,M)$ on the same line,
or be part of a fan. The first is impossible for $M>0$,
and at alignment a fan requires the square excluded by
(10), since $K>0$. Here (10) and positivity are used
in the final limit, so also with slack for the chosen
late coarse stages. For (7) the origin at alignment
is $B$ or $C$. Take the final limit in (10) and set
$S=M+K$. The fixed actual germ on the walk must therefore
satisfy
$$
            Y=-Kr/(S+r)\quad\text{or}\quad Y=-Sr/(K-r)
$$
for signed $r$ on $A=(-r,Y)$. Indeed in the two cases
the center is $(S,-K)$ or $(-K,S)$ and the level passes
through zero. The supports on shrinking extensions cannot
change, since they contain overlapping nontrivial
intervals of this same germ. This proves (24) and the
graph assertion. The inequalities and right-side exclusion
are now §15.

## 22. Two upward continuations with access to height two

Under §§17–19, suppose **both** actual continuations start
on the upper diagonals. Then $c_0\ge2$.

Indeed by the right-angle test[†](#ref-right-angle)
the only possible positions of the walk strictly between
these rays near $O$ are on the positive vertical axis.
In fact they are absent. Otherwise there is a vertical
ray there, by joining a nearby position to $O$ in a small
neighborhood on the walk, taking a last hit of $O$ and
using the sector restriction. At a point $(x,v)$ on the
right designation, $v<0$, the position $(x,x)$ and the
two vertical outputs at
$$
       v+\sqrt{(x-v)^2-x^2},\qquad x+\sqrt{(x-v)^2-x^2}
$$
give an impossibility for all sufficiently small $x>0$.
Both outputs are strictly positive. This is the
equal-shift test of S §1 with the designated point
fixed, using genuine passages on the punctured diagonal
and vertical rays. If both continuations are on upward
rays, they are on different ones by nonrepetition.
They must each be on the same side as their designation,
since the opposite pairing gives a stable crossing at
$O$ by the strict cyclic order of the four arms.

Close the right passage by returning on the left. Its
winding number modulo two is one on the open vertical
interval between the ends and zero on the exterior
vertical intervals. For example deform the two paths
inside their respective open half-planes to semicircles,
retaining the endpoints. Near $O$ the sector below
both graphs and between them has the exterior value.
The other sector has the interior value. This follows
also by joining points within the respective local
sectors to the axis. At $U$ the interior sector is the
one below $U$ between the two terminal graphs. In using
these descriptions one may work in small rectangles:
there are only the two end arcs there by strict positivity
of width away from the ends and the local graph descriptions.

On either complementary parameter arc, positions off
these two passages have locally constant winding value
even across intervening contacts, except possibly at
$O,U$. In detail take any compact subinterval avoiding
both ends in position. Two positions off the passages
on it have the same value. Approximate on simple stage
circuits of W, closing the two designated subarcs by
short joins at $O,U$, reversing the time direction
where necessary. Both joins miss the subinterval and
its approximants miss the two approximating subarcs
by simplicity. Thus the two winding values on the
approximants agree, and at the two positions in question
they converge to the prescribed values.

Start on an upward continuation and stop at a vertical
hit strictly outside $OU$ on its complementary arc.
The two values differ. Positions off the passages are
dense in the intervening interior by S §1. Thus the
closures in time of the two sets with different values
meet, at a time interior to the complementary arc and
at $O$ or $U$. At $U$ this is impossible if $c_0<2$ by
§20 on both sides, since the interior sector is absent.
At $O$ take the two designated visits with their actual
continuations in a small disk. Each visit gives a simple
crossing arc separating its side sector from the opposite
side and the lower sector. One can take radial cuts since
distance from zero increases on each germ. Near the
additional time both values occur, one below the graphs
between them, the other necessarily in a side sector
by the exclusion between the upper rays. Joining such
positions on a sufficiently short time interval would
cross one of the two indicated visits. This is a stable
crossing: keep the joining interval inside a smaller disk
and retain the longer crossing arc up to both ends with
reserve. The two time intervals are disjoint, so the
simple stage approximations forbid it. This proves
the assertion.

## 23. An exactly even interval on the terminal passage

Under §§17–19 the terminal graph satisfies
$$
                         g(y)=g(-y)\quad (|y|<\eta)               \tag{25}
$$
for some $\eta>0$. Here $q<0$ is important. Height zero
is an interior height on this graph and $g(0)>0$.

### Two short arms and two remote arms

By §21 there are two Lipschitz graph germs
$$
                 (x,u_1(x)),\qquad (x,u_2(x)),\qquad x\ge0,
$$
after reflection if needed, one a designation and the
other its continuation on the same side. Indeed if both
continuations changed sides, each would be on or above
the other designation. Take small widths on each side
at which the two graphs on that side are strictly
separated, available by nonrepetition. In the rectangle
between these two verticals the two visits would then
give paths with strictly interleaving ends, impossible
on the simple approximating circuits. Use a little
reserve at the cuts and above and below the graphs.
At least one of the chosen germs is analytic, by (24)
or an initially diagonal designation. The designating
graph has $u_1<0$ at positive widths.

Use the two germs as opposite slots
$A=(x,u_1(x))$, $P=(r,u_2(r))$, and put
$$
                  B=(g(y),y),\qquad C=(-g(z),z)
$$
on the remote terminal graph and its reflected copy.
Write $L$ for a common Lipschitz bound, including an
interior window of that graph about height zero.
Suppose that for arbitrarily small $\delta>0$
$$
                         g(\delta)\ne g(-\delta).
$$
Use $|y|\le\delta$, $|z|\le 2\delta$, keeping both
lower widths much smaller. The equations reduce to
$$
 \begin{split}
      z&=u_1(x)+u_2(r)-y,\\
      r-x&=-\frac{y-z}{g(y)+g(z)}(u_2(r)-u_1(x)),\\
      x+r&=g(y)-g(z).
 \end{split}                                                     \tag{26}
$$
Choose $\delta$ small compared to the Lipschitz and
positive width bounds. For each fixed $\delta$, at
the two $y$ faces the last equation has strict opposite
signs for sufficiently small widths whenever the first
equation holds. The second equation has coefficient
of $u_2(r)-u_1(x)$ of absolute value $\le c\delta$,
where $c$ is independent of $\delta$.

Choose an open gap $u_1\ne u_2$ with left end $s$
sufficiently small, possibly zero. Such gaps start
arbitrarily close to zero, or one starts at zero.
Use only a short initial portion $s<x\le t$ and take
$s\le r\le s+2(t-s)$ in (26). At a root of the
first two equations,
$$
                |r-x|\le c\delta L((x-s)+(r-s)).                \tag{27}
$$
In particular the second equation has strict bracketing
at both $r$ faces after imposing the first.

For every $s<e<t$ there is odd degree in the three
other slots with pin $x$ on $[e,t]$. Indeed interpolate
the last test to an affine test of $y$, then the second
to $r-x$, using the end comparisons, and solve the
first. On this fixed box there is uniform clearance from
degeneration. Equality of $A,P$ is impossible in the gap
and the other diagonal stays long. The short diagonal
has fixed vertical sign since
$$
       |u_2(r)-u_2(x)|\le Lc\delta|u_2(r)-u_1(x)|.
$$
Thus W with N §§1–2 supplies links spanning the pin
interval, using $AP$ fine first.

### The exact direction cannot move the pin

In the case of a network use N §§3–5. At a common
direction write the long diagonal along $(1,\theta)$,
where $|\theta|\le c\delta$. In the intermediate
interpolation the fine slots are exact graphs, so
$$
     \mu=x+\theta u_1(x)=r+\theta u_2(r),\qquad
     2\nu=u_1(x)-\theta x+u_2(r)-\theta r
$$
are diagonal coordinates of the center. The parameter
$\mu$ determines both $x$ and $r$ uniquely, so it
determines $\nu$. As in §16 the centers are covered by
countably many coordinate lines. Consequently the
continuous range of $\nu$ is countable, hence a singleton.
This persists on the final exact-direction interpolation.
There both remote slots are on one fixed line
$Y-\theta X=\nu$, which meets each of their Lipschitz
graphs at most once by smallness of $|\theta|L$.
Both are fixed, hence so are the center, the short
slots and all four times. This argument uses only
the projected intervals, since all four slots are
on graphs with injective parameters.

It follows that a single assignment must reach from
the contact $s$ a positive distance into the gap.
Indeed let $e$ tend down to $s$ and take limits of the
spanning links. If one assignment accounts for the
whole link along a subsequence this is immediate.
Otherwise the two pin witnesses reach the singleton
exact tuple on individual attached assignments by
N §3. If the limiting singleton has $x>s$ use the
first connection, and if $x=s$ use the other one.
Any such nonconstant connection has a single limiting
assignment by N §2. In passing $e\downarrow s$ one can
also see the required stabilization directly. Both
short slots have moving projections of size bounded
below by (27), and at least one long slot moves a
fixed distance by horizontal midpoint. All three
supports are thus from finite lists, as in N §2.
The three moving supports determine the assignment.

By (27) the short slots move together to the right
from the same point. Distinct parallels are impossible,
and on one nonlinear conic they would repeat its same
germ, since finite Lipschitz slopes exclude a vertical
tangent. Thus they must run on perpendicular lines.
If $s>0$, the analytic graph would follow its straight
line also across $s$ and the other visit would violate
S. If $s=0$, the two initial lines must be the diagonals.
Indeed a negative designating slope requires a positive
continuation slope, and in the nondiagonal case (24)
makes that slope one, forcing the designating slope
to be minus one as well. The origin of these lines
is zero. The complementary level carrying the long
slots is therefore
$$
                             XY=\text{constant}.
$$
In the windows $|Y|\le2\delta$, $|X|\ge g(0)/2$,
no nonconstant interval on this support can lie on
either remote graph. Indeed between two positions on
the same side $|\Delta Y|\le (4\delta/g(0))|\Delta X|$,
contrary to the Lipschitz bound, also at the zero
level. This is the last contradiction and proves (25).

## 24. Allowing exceptional low valleys in the even test

For (25) one can drop the exclusion in §14 of a globally
nondecreasing $S$ and allow the closed extreme bounds, with
the following hypotheses. Keep $p\le q<0$, the order of $S$
in §1 on each component off $p$ and the no-peak condition
there if $p<q$. Allow the order of $T$ to fail on complete
excursions below $q$. Assume $T$ is monotone above $q$.
We require a visit to $q$ as before.

Indeed $Y<1$ off $U$ still holds. For $p=q$, each high piece
starting and ending below half height, including the initial
one, cannot pass above it by the half-height test using just
$J_{d_0}$ monotone in either order. The final piece has
$J_{d_0}$ nondecreasing by that same test, giving $Y<1$
before its end. Thus when $p=q$ one can equally assume the
order of $T$ above $q$ except for failure on an interval
reaching $h$. For $p<q$ use §1. The terminal graph description
of §14 is unchanged, as is $Y-X<0$ before the terminal piece
off $O$. On the initial piece, if $p<q$, use monotonicity of
$S$ there, since it avoids $p$, as for $p=q$. The initial
$J_{b_0}$ is nondecreasing by end comparison.

For clarity, repeat §17 **only up to the two marks**.
The preliminary lower record now misses $45^\circ$ directly
if height decreases initially, since its earlier slot cannot
have lower height. If width is initially the parameter,
the two increasing quadratics make $Y=O(X^2)$ with
Lipschitz constant tending to zero as a graph over width.
At a lower record $C$ the earlier $A$ has no greater width.
Equations (9) give
$$
       Y_C-Y_A=s+r\ge r,\qquad Y_C-Y_B=s+k\ge k .
$$
In particular for such a proposed record tending to zero
we have $s+r=o(k)$ and $\mu=Y_C-k<0$. Thus $B$ has width
tending to zero and negative height tending to zero and must
be initial. But there $Y_B+s\ge0$, impossible. The upper
record is treated as in §17. Its reversal uses just the
local terminal chart.
The corner check uses only $Y<1$ and the sign of $Y-X$
before the terminal piece. At $A=O$, $P=(M,M)$ with
$M>0$, and $C=(-K,M+K)$, $K>0$, are both terminal because
their heights minus their widths are nonnegative. Neither
is at the divider or $U$. The same holds at the reflected
mark. This supplies exactly the local terminal property
needed for §21 at a visit to $O$. In particular we need
no assertion about terminal times on the rest of the link.

If $J_{d_0}$ is nonincreasing initially, §§21,23 now
apply unchanged. Otherwise use the graph conclusion
of §21, including its proof for either sign of the
continuation. This conclusion up to (24) uses just
the local terminal property and (17), not §15.
Choose one continuation, on whichever side, with the
designation lying on that side. No comparison of their
heights is needed in (26)–(27). At the end of that proof
the possible perpendicular pair is now excluded without
analyticity: in a sufficiently small interval the absolute
slope on the designation is less than $1/(L+1)$, where
$L$ bounds the Lipschitz constant on the continuation.
This proves the stated extension of (25).

## 25. A nonlinear version of the three-ray test

Here is a separate local result. Use Cartesian coordinates
in which a right-angle bisector is the positive diagonal.
Suppose $K$ contains the negative horizontal ray from zero.
Suppose $f$ has two actual intervals parametrized by
$$
          (t,F(t)),\qquad (F(t),t),\qquad 0\le t\le t_0,
$$
where $F(0)=0$,
$$
       0\le F(t)<t\quad(t>0),\qquad
       |F(t)-F(r)|<|t-r|\quad (t\ne r).
$$
Then $F$ vanishes on an initial interval.

Suppose not. Use
$$
 A=(a,F(a)),\quad B=(b,F(b)),\quad P=(F(p),p),\quad C=(-c,0).
$$
Use a gap $F>0$ with left end $s$ sufficiently small,
possibly zero. Use the pin $b$ on an arbitrarily chosen
compact interval in a sufficiently short initial portion
of this gap, $s<b\le t$. Require $2t<t_0$, and use
C Theorem 5 so the ray is genuine throughout $0<c\le 3t$.
On midpoint roots we have
$$
           p=F(b)-F(a),\qquad c=b-a-F(p).
$$
The last test $|A-C|^2-|A-B|^2=0$ then reads
$$
            E=(a-F(p))(b+c)+F(a)^2-p^2=0.                      \tag{28}
$$

Use the open test window $0<a<b$, $0<p<2t$,
$0<c<3t$. At midpoint solutions in the closure with
$a<b$, one has $p<b-a$, $c>0$, with strict clearance
at the far ends. For $a=0$ one has $p=F(b)>0$ and
$E<0$. For $p=0$ one has $F(a)=F(b)>0$ and $E>0$,
also at $a=b$. Thus the degree in the three unpinned
slots is odd. Explicitly interpolate $E$ to $a-\epsilon$
with $\epsilon>0$ less than every $b$ and every $a$
giving $p=0$ in the pin range. Choose $\epsilon$ so
small also that $F(\epsilon)<\min F(b)$ on this range.
The remaining equations are triangular. All actual
tests have the required clearance by these compact
comparisons. For $C$ use a compact inner interval of
the punctured ray, shortening at the origin after
checking the full homotopy, and interpolate in its
line parameter. Use W in the other three slots.

At roots, $p>F(a)$, since otherwise $a>F(a)\ge p$
would give $E>0$. Also $a>F(p)$ by (28). The diagonal
$BC$ has slope
$$
                      \theta=\frac{F(b)}{b+c}\in(0,1).
$$
Orientation is fixed and there is positive clearance
from degeneracy on each compact pin range.

### A constant angle and a forced increase

On every pin interval $[e,t]$, $s<e<t$, with $F(e)<F(t)$
we obtain a connected family at **one angle**, both
when sending $BC$ fine first and when sending $AP$ fine
first. Here and below only $B$ needs a cut stage in $BC$.

Indeed take the links of N §§1–2 across the pin. A
moving principal part at the first limit must move the
genuine slot $C$ on a horizontal interval, by G §§5–6.
Thus a single assignment requires $B$ vertical or
horizontal. Neither can span the pin, since both
coordinates of $B$ change with strict end differences,
preserved at late stages. In a network at a fixed stage
any moving attached part would again have to move $C$
horizontally. This requires the common direction to be
horizontal, vertical or a diagonal, since this direction
is aligned with a zero pair and each straight support
makes a multiple of $45^\circ$ with it. All three
possibilities have been excluded, with uniform margins
for these pins. Thus the first-limit family has only
the common direction. The same conclusions apply if
one uses the single principal assignments and the
attached parts separately in G §6. In particular N §5
gives intermediate continua at one angle with centers
on countably many coordinate lines. No interpolation
is needed here.

Keeping $B,C$ fine gives exact values for them in the
intermediate limit. The angle $\theta$ is bounded below
by $F(t)/(2t)$ at $b=t$, since $c\le b$. At $b=e$ it
is at most $F(e)/e$. This already excludes a gap with
$s>0$, by decreasing $e$ to $s$. Thus there must be a
gap with $s=0$.

Take such a gap and fix $t$ in its short initial portion.
In the coordinates along $(1,\theta)$ and its normal
the diagonal coordinates of the center are
$$
        \mu=b-\frac{1-\theta^2}{2\theta}F(b),\qquad
        \nu=F(b)-\theta b=\theta c .
$$
In fact $2\mu=b+\theta F(b)-c$. Thus
$$
      b=\frac{2\mu}{1+\theta^2}
                     +\frac{1-\theta^2}{\theta(1+\theta^2)}\nu .
$$
Both summands are nondecreasing in $b$ by N §7, since
the two coordinates are functions of $b$ on its whole
interval. In particular $F(b)-\theta b$ is nondecreasing.
Take the final limit and then $e\downarrow0$ on a
subsequence. We have $0<\theta<1$ by the bounds at
$t$, and
$$
             F(b)-\theta b\quad\text{is nondecreasing on }[0,t].
$$
Moreover at every $0<b\le t$ there is an actual limiting
root with this angle, by compactness at that pin.

### The other mesh order

Since $F$ now increases strictly, the root at each such
pin is unique. Indeed $p=F(b)-F(a)$ decreases in $a$,
and
$$
              E=(b-F(p))^2+F(a)^2-(b-a)^2-p^2
$$
increases strictly. Apply the pin test again to $[t/2,t]$,
sending $AP$ fine first. Its final common slope must be
the same $\theta$ by uniqueness. On each intermediate
continuum, with its own common slope $\theta'$,
$$
     \mu=a+\theta' F(a)=F(p)+\theta' p,\qquad
     2\nu=F(a)-\theta' a+p-\theta' F(p).
$$
All these $a,p$ belong to $[0,t]$ in the final limit.
One can in fact restrict to $a,p<t$ with slack already
at late intermediate stages by compactness and (28).
Thus $\mu$ determines both positions. The countable
lines give countable range for $\nu$, hence constancy.
In the final limit $\nu$ is still constant, but its
last expression is strictly increasing with $\mu$:
both $a,p$ increase and $p-\theta F(p)$ increases
strictly. Therefore $\mu$ is constant too. Then $c$
is fixed by $\nu$ and $b$ by the midpoint, contradicting
the spanning property. This proves the local assertion.

## 26. An asymmetric version in the opposite quadrant

Suppose now that $K$ has **both** negative coordinate
rays from zero. Suppose $f$ has two one-sided intervals
from zero,
$$
                       (b,w),\qquad (z,p)
$$
in the closed positive quadrant, with $b>w$ and $p>z$
off zero. Assume that $b-w$ and $p-z$ respectively are
strictly increasing from zero. No symmetry or regularity
of the two curves is needed. Then the intervals follow
the two positive axes initially.

Here is the modification of §25. For the first interval
write $B=(b,w)$ and $A=(a,v)$ with earlier time, and
for the second $P=(z,p)$. Use $C=(-c,0)$ as in §25.
At midpoint roots
$$
        p=w-v,\qquad c=b-a-z=(b-w)-(a-v)+p-z .
$$
Choose the pin interval in a sufficiently early component
$w>0$, always using the strictly increasing parameters.
Allow $A$ to run from zero to the time of $B$, and $P$
on a short interval from zero to an end with $p$ greater
than all the pin values of $w$. At a midpoint solution
$c>0$ unless $A=B$, in which case $p=0$. The last test is
$$
                     E=(a-z)(b+c)+v^2-p^2 .
$$
At $A=0$ it is strictly negative, and at $p=0$ strictly
positive. Interpolating to a small positive target for
$a-v$ gives the same odd degree: use $p=w-v$ by end
bracketing even if $p$ itself is not a parameter. At roots
$p>v$ and $a>z$ as before since $a>v$ off zero and $p>z$.

In the argument excluding a single principal assignment,
$B$ cannot move vertically throughout the selected pins
if we take end pins with different $b$ as well as different
$w$. When the left end of the gap has positive parameter,
we can ensure those differences from the limiting end
unless $b$ is constant initially on the gap. In fact to
the right of that left end $w$ is positive and $b-w$
is strictly larger, so $b$ is larger too. The same holds
at zero. The horizontal option is excluded by variation
of $w$ on these pins. Thus the exact-angle conclusion
still holds. Using the two pin ends as in §25 excludes
a gap starting with positive parameter and gives one
slope $0<\theta<1$ on approaching the origin inside an
initial gap.

In the fine $BC$ comparison,
$$
       \mu=b-\frac{1-\theta^2}{2\theta}w,\qquad
       \nu=w-\theta b=\theta c,\qquad
       b-w=\frac{2(1-\theta)}{1+\theta^2}\mu
                 +\frac{1-2\theta-\theta^2}{\theta(1+\theta^2)}\nu .
$$
Each summand is nondecreasing in $b-w$ by N §7.
When the second coefficient vanishes, $\nu$ is constant
by countability since $b-w$ then determines $\mu$
bijectively and also determines $\nu$. A nonpositive
coefficient along a subsequence tending to the origin
is therefore impossible: $\nu$ is positive with a lower
bound at the fixed inner pin, and tends to zero at the
approaching pin. For this lower bound note that all
actual limiting roots at the fixed pin have $c>0$.
Thus passing to the limit as in §25 we find $\nu$
nondecreasing in $b-w$. Then
$$
                    b=\frac{b-w+\nu}{1-\theta}
$$
is strictly increasing and $w$ is strictly increasing too.

We have proved that each of the two intervals is
initially axial or has both coordinates strictly
increasing. Indeed the other interval uses the other
negative ray. Now if one is nonaxial, use it for
$(b,w)$ and repeat its comparisons on sufficiently
short intervals. Use $b,p$ as parameters and write
$w=F(b)$, $z=G(p)$. Both functions are nondecreasing,
and $b-F(b),p-G(p)$ strictly increasing. The root is
again unique since
$$
               (b-G(p))^2+F(a)^2-(b-a)^2-p^2
$$
increases strictly with $a$, using $p=F(b)-F(a)$.
We have $F(b)-\theta b$ nondecreasing for the common
slope $\theta$ by the fine $BC$ comparison. The fine
$AP$ comparison gives the contradiction of §25 with
$G(p)$ in place of $F(p)$ in its last two formulas.
This proves the assertion.

## 27. The upper rays at zero

Use the strictly decreasing lower designation in §21.
The argument is equally valid with exceptional low valleys
as in §24 whenever the initial $J_{d_0}$ is nonincreasing.

* If the designation is not initially diagonal, neither
  actual continuation staying on its designated side
  can start on an upper diagonal.
* If the designation is initially diagonal and the two
  actual continuations stay on their respective designated
  sides, both start on upper diagonals.

For the first assertion take the left visit $A$ by
reflection. The proposed continuation is $(-r,r)$ for
$r>0$ small. In the proof of §21 this is possible only
when the exact times stop at the visit: both sides
would have nonconstant $V$ and the same sign of $r$,
contrary to §16. Thus the continuation lies on the
attached $A$ line of slope $-1$. The other aligned line
has slope $1$ and carries $P$. Indeed the $BC$ aligned
case allows only (7) or the horizontal and vertical
lines for $A$.

We check carefully that a perpendicular ray then occurs
at $O$ in $K$. Keep the extension length positive while
taking the fine limit in §21, with a sufficiently late
coarse stage fixed. Use N §3 from the extension witness
up to the exact direction. The $A$ motion has fixed
positive size, so its support stabilizes already on this
fine subsequence by N §2. Its line is the **actual**
line just given. The frame origin tends to $O$, because
at alignment $A$ is the origin, and the limiting $A$
time at this end of the connection is precisely zero.
These connections may be taken up to errors tending
to zero at the exact end, by N §3.

On each attached assignment at the first limits there
is an actual germ on the mirror axis at the frame origin
and the interval on the $A$ support from the moving $A$
to that origin lies in $K$. This is the mirror germ in
G §5 and §6c: following the assignment to its incidence
with the axis keeps the assignment until the attachment,
and the oriented alignment picks the axis. At this
alignment $A$ is the slot at the origin. Equivalently one
can follow the connected principal parts and their common
nodes up to the first symbol in G §6c, with its limiting
incidences included. The attachments are mixed, not fans,
by (10) and the unequal diagonal lengths there.
Consequently a whole interval of this fixed line contains
all the approaching origins, up to shortening the
subsequence and taking closure of the union. On this
interval only finitely many interior positions can have
a transverse germ, by C Theorem 5. Thus the origins
eventually equal $O$. This gives the claimed perpendicular
ray without a lower bound on the lengths of those germs.

If this is the lower left ray, the right-angle test of
§22 forces the strictly negative left designation to
follow it: inside the left sector only the bisector is
available, and both adjacent sectors are excluded.
Thus we have the upper right ray instead, and now the
same test gives $v(x)\le -x$ on the designation. Rotate
to coordinates
$$
                  (t,w)=(-x-y,x-y)
$$
with a common rescaling understood. The lower left
designation is $(t,F(t))$ with $t=x-v(x)$ and
$F(t)=-v(x)-x$, where $x>0$ denotes width on that
side. The reflected designation is $(F(t),t)$.
The strict increase of both $x,-v(x)$ gives exactly
the strict secant bounds of §25. A negative coordinate
ray is supplied by an upper diagonal. Thus §25 forces
the designation to be initially diagonal, a contradiction.

For the second assertion the two lower diagonal rays
are present. By the right-angle test the continuations
on their respective sides must have heights at least
their widths. Positions on the given rays are excluded
by S. Rotate now to $(y-x,y+x)$: the continuations
satisfy the hypotheses of §26 since their widths are
strict parameters. Thus they are the upper diagonals.

## 28. A ray on the other side of the origin

Replace the negative horizontal ray of §25 by a **positive**
horizontal ray. Keep the other hypotheses, including the
reflection. Again $F$ vanishes initially.

### A comparison with two contacts on the ray

Suppose otherwise. If
$$
                   0<F(t)<t-F(F(t))                            \tag{29}
$$
at a sufficiently small width, then $F$ is locally
constant there. Indeed take
$$
   P=(t,F(t)),\quad C=(F(p),p),\quad
   A=(F(p)+d,0),\quad B=(t+d,0),
$$
where $p=F(t)$ and $d=\sqrt{(t-F(p))^2-p^2}>0$.
A short pin interval in $t$ has odd degree in the other
three slots. Use $p$, and the abscissas of $A,B$,
as parameters. The two midpoint equations determine $p$
and the difference of the two abscissas, and the remaining
test is just the square equation for $d$ with a simple
positive root. The two ray passages can be taken genuine
with slack at the ends by C Theorem 5. Use W in $P,C$.
In each connected first-limit family spanning the pin,
the common ordinate of $P,C$ is constant. Indeed at least
one of these slots must be a gate, so the common value is
in a finite set. The final limit proves the local assertion.

Each component of (29) with $t$ small must therefore run
up to the chosen upper bound, since on it the rightmost
member increases strictly and $F(t)$ is a fixed positive
constant. A component of $F>0$ starting at a positive
position would satisfy (29) just after its start, impossible.
Thus, after shortening,
$$
               0<F(t),\quad t\le F(t)+F(F(t)),\quad
                      F(t)>t/2 .                               \tag{30}
$$
In particular
$$
      \rho=\limsup_{t\downarrow0} F(t)/t,\qquad
                       \rho\ge 1/(1+\rho)>0
$$
by applying its upper bound also to $F(F(t))/F(t)$.
So $\rho>1/2$.

### A test with one contact on the ray

Exchange the axes to place the available ray on the
positive vertical. Use
$$
 A=(a,F(a)),\quad B=(b,F(b)),\quad P=(F(p),p),\quad C=(0,c),
$$
and pin $p$. Horizontal and vertical midpoint give
$$
                    b=a+F(p),\qquad c=p-F(b)+F(a)>0 .
$$
The strict sign follows from the strict secant bound.
Use $a$ from zero to a small fixed positive cut, with
margins for $b,c$ on the indicated graphs and ray.
At $a=0$ the test $|A-C|^2-|A-B|^2$ reads
$$
                     p^2-2pF(b)-b^2<0 ,
$$
since $p\le b+F(b)$ by (30). At the positive cut the
test is strictly positive for all sufficiently small
$p>0$, since its limit is $a^2+F(a)^2$. Thus we have
odd degree on each compact pin interval in this range.
As before one can interpolate the last test before
eliminating the midpoint equations. Use a genuine ray
interval covering all required $c$ with slack for each
fixed compact interval of positive pins. As $p\to0$ on
roots one must have $a,b\to0$ as well, by the argument
at the positive cut.

At a root write
$$
             \theta=\frac{F(b)-c}{b}
                        =\frac{2F(b)-F(a)-p}{b}.
$$
Then
$$
                a-F(p)=\theta(p-F(a)),\qquad
                      p>F(a),\qquad -1<\theta<1.               \tag{31}
$$
In fact if $p\le F(a)$ then $a-F(p)>F(a)-p$, forcing
$\theta<-1$. But $p+F(a)\le2F(a)<2b<2F(b)+b$.
This proves $p>F(a)$, which gives the lower slope bound
since $a+p>F(a)+F(p)$. The upper bound is immediate.
Thus there is area clearance and orientation is fixed.

### The angle estimate

Take the links for the pin intervals $[\epsilon,t]$
with $t$ fixed, sending $BC$ fine first. Use W for
the three slots other than $C$. At $p=t$ the width
$b$ is bounded below by $F(t)>0$, and $F(b)>b/2$.
At $p=\epsilon$ both tend to zero as
$\epsilon\downarrow0$. Thus for sufficiently small
$\epsilon$ both coordinates of $B$ have strict end
differences in the limit. The single principal option
cannot work, since $C$ must move vertically on a
one-gate principal part, and $B$ would be horizontal
or vertical. As in §25 any moving attachment in the
network requires the common slope to be zero by
(31), since the nongated slot $C$ must move vertically.

We claim that for all sufficiently small $b>0$ such
that $F(b)$ is not a plateau value, there is a root
of the limiting equations with that $b$ and
$\theta\le0$. Here plateau values refer to nontrivial
intervals of constancy of $F$, so there are at most
countably many of them.

Indeed consider the common slopes $\theta_\epsilon$
in the two-stage limits. If a subsequence is positive
and bounded below, the corresponding late first-limit
families have no attachments, so are at exact direction
throughout. In the intermediate continua with $BC$
exact and slope $\theta'>0$, the center coordinates are
$$
     \nu=F(b)-\theta'b=c,\qquad
     2\mu=b+\theta'(F(b)+c),\qquad
     (1+(\theta')^2)b=2\mu-2\theta'\nu .
$$
They are functions of $b$ and the countable lines give
$c$ nonincreasing in $b$ by N §7. This persists in the
final limits. But $c\to0$ at the $\epsilon$ pins and
$c\ge t-F(t)>0$ at $t$, whereas $b$ increases overall.
Thus pass to a subsequence with limiting common slope
nonpositive.

For any one of the specified widths $b<F(t)$ choose
a witness in each sufficiently late final link by
connectedness of its $B$ projection. It is at the
common slope or reaches it on one attached assignment.
In the latter case all corresponding $B$ positions
on the connection have the same $b$ or the same
$F(b)$, by the vertical or horizontal support of $B$.
This also follows directly by passing to the limit
of the assignments since the available support of
the nongated $C$ is vertical. The $B$ projection is
connected and $F(b)$ is not a plateau value, so $b$
is unchanged. Thus we have a witness at the common
slope. Let $\epsilon\downarrow0$, noting that positive
$b$ keeps $p$ positive. This proves the claim.

### Contradiction at large ratios

Choose $b\downarrow0$ as in the claim with $F(b)/b\to\rho$.
One can avoid the plateau values by taking values
arbitrarily close from below at widths no larger
than a proposed width. Write $\theta=-u$ at the
chosen roots. From (30) and (31),
$$
    2F(b)+ub=p+F(a)
          \le(1+\rho+o(1))F(p)+(\rho+o(1))a
          =(1+\rho+o(1))b-a .
$$
But $u+a/b\ge1/2$. Indeed this is immediate for
$u\ge1/2$, and otherwise
$$
     F(p)-a=u(p-F(a))\le 2u F(p),\qquad
                     \frac ab\ge\frac{1-2u}{2-2u}.
$$
Thus $2\rho\le1+\rho-1/2$, contrary to $\rho>1/2$.
This proves the assertion.

## 29. Replacing the ray by an analytic conic

Here and in §§30–31 use the following hypotheses:
$$
  B(t)=(t,F(t)),\quad P(t)=(F(t),t),\quad U(t)=(\psi(t),t)
                    \qquad (0\le t\le t_0) .
$$
These are three arcs on the walk issuing from zero, on
distinct parameter sides with no common interval of
positions. We require
$$
 \begin{gathered}
 F(0)=\psi(0)=0,\quad
 |F(t)|\le\rho t,\quad \rho<1,\qquad
 |F(t)-F(s)|<|t-s|\quad(t\ne s),\\
 F(t)\ge\psi(t),\quad
 |\kappa|<1,\qquad \kappa=\psi'(0).
 \end{gathered}                                                  \tag{32}
$$
Here $U$ runs on a nonlinear rectangular hyperbola.
In particular it is analytic, with nonzero second
derivative, after shortening. In the application take
coordinates $(x-y,-x-y)$ for designations at $O$ and
the actual lower continuation on the left in (24).
The letter $U$ in these local lemmas denotes the
additional arc only.

### Three contacts on the conic

If $\psi$ is strictly convex, define $d_*(p)$ and $T(p)$
for small $p>0$ by
$$
 |U(d_*)|=|U(d_*+p)-U(d_*)|,\qquad
                 T(p)=\psi(d_*+p)-\psi(d_*).
$$
Use the positive solution $d_*=p+O(p^2)$ analytic at
zero. Indeed use analytic signed lengths for both
quantities, positive in the stated ranges, and apply the
implicit function theorem. The left minus the right is
strictly increasing in $d_*$ near zero. We have
$$
                         F(p)\ge T(p).                          \tag{33}
$$

To see this first eliminate $\psi(p)<F(p)<T(p)$.
Take opposite pair $P(p),U(d)$ and other pair
$U(s),U(c)$, with $0<s<d<c$. Impose the midpoint
ordinate and the equality of the lengths from $U(d)$
to $U(s),U(c)$. That is, solve
$$
           s+c-d=p,\qquad |U(s)-U(d)|=|U(c)-U(d)|.
$$
Parametrize by the half-difference
$h=(c-s)/2$. Solve analytically for $m=(c+s)/2$ and
$d$ using $2m-d=p$ and equal distances. To include
$h=0$ divide the difference of the squared distances
by $2h$. The resulting equation at $h=0$ is
$2(U(m)-U(d))\cdot U'(m)=0$ and has nonzero derivative
in $m$ after the substitution. We have $m=p+O(h^2)$,
$d=p+O(h^2)$, even in $h$. As $h$ increases from zero
to the first $s=0$ we have $s<d<c$ off the ends
and the last endpoint has $d=d_*(p)$.
The remaining midpoint output
$$
                   \psi(m-h)+\psi(m+h)-\psi(d)
$$
starts at $\psi(p)$ and has derivative in $h^2$
tending to $\psi''(0)>0$, using $2m-d=p$.
Thus the proposed strict inequalities give a transverse
three-slot test for the pin, with three distinct positive
parameters on $U$.

Use the pin on a compact interval about this $p$ in
the indicated open set, so that the solution stays in
a small interior box with odd degree. Use W, taking
the pair $P(p),U(d)$ fine. No nonconstant limiting
principal part can occur. By N §2 at least three slots
would move. Three moving slots on $U$ are impossible
by adjacency. If just two $U$ slots move they must be
opposite and $U(d)$ is fixed. But then $P$ moves on
the complementary level through $U(d)$. Near this
contact that level has strictly horizontal cone tangents
$|\Delta Y|<|\Delta X|$, since it is orthogonal to
$U$ there. This is true throughout a small common
neighborhood of zero: the gradient of the complementary
quadratic at zero is nonzero. Such motion is impossible
on $P$ by (32).

Thus the network interpolation must span the pin. Its
$U(s),U(c)$ direction is strictly in the vertical cone
and its opposite direction strictly in the horizontal
cone. In the intermediate interpolation the center
coordinate normal to the latter determines both fine
slots by (32), so the other coordinate is constant by
the countable lines as in §23. In the final interpolation
this places $U(s),U(c)$ on a fixed line, hence they are
fixed by connectedness. But then the other conic slot
is on a fixed line and cannot move either. This
contradiction excludes the strict inequalities, and
nonrepetition and continuity give (33) since
$T(p)>\psi(p)$.

## 30. No degree with two adjacent conic contacts

Continue with (32) and use
$$
            A=U(d),\quad C=U(c),\quad B=B(b),\quad P=P(p)
$$
in the two opposite pairs $AP,BC$. In the strictly convex
case set aside the alternative $F=T$ on an initial interval.
At $d=0$ solve midpoint for $B,C$, that is
$$
          c=p-F(b),\qquad b=F(p)-\psi(c).
$$
There is a unique solution with $0\le b<p$, $c>0$,
by the strict contraction bound $|\psi'|<1$ and
$F(p)\ge\psi(p)$. At $b=p$ use
$|\psi(p-F(p))|<p-F(p)$. We claim for all sufficiently
small $p>0$ that
$$
                      |B(b)|^2-|U(c)|^2\ge0 .                  \tag{34}
$$
In particular $b>0$, $F(p)>\psi(p)$.

### A positive pin interval

For a general $d\ge0$ the same elimination reads
$$
       c=d+p-F(b),\qquad b=F(p)+\psi(d)-\psi(c).
$$
Write $D(d,p)=F(p)-\psi(d+p)+\psi(d)$. Whenever
$D(d,p)>0$ the solution has $0<b<p$, $c>d$
by the same inequalities. At equality $b=0,c=d+p$.
Write
$$
             R(d,p)=|B(b)-U(d)|^2-|U(c)-U(d)|^2
$$
on this closed range. Suppose $R(0,p_2)<0$ for some
sufficiently small fixed $p_2>0$. We show there is a
compact nontrivial interval of positive $d$ on which
$R$ goes from strictly positive to strictly negative as
$p$ runs from some $p_1>0$ to $p_2$, with $D>0$
throughout the rectangle.

If $\psi$ is concave, $D>0$ whenever both parameters
are positive by (32) and strict concavity. Choose
$d>0$ small with $F(d)>\psi(d)$ and $R(d,p_2)<0$.
This is possible by nonrepetition. At $p=0$ one has
$b=0,c=d$, giving the required positive sign for
sufficiently small $p_1$. Keep all strict inequalities
including $F(d)>\psi(d)$ on a short interval.

If $\psi$ is convex, use $d=d_*(p_0)$ at an arbitrarily
small $p_0<p_2$ with $F(p_0)>T(p_0)$. By (33) and
strict increase of $d_*$ this gives $D(d,p)>0$ on
$[p_0,p_2]$. Again the upper sign holds. Let $p'$ be
the largest zero of $D(d,p)$ below $p_0$, allowing
$p'=0$. At this zero $b=0$ and $d>d_*(p')$, giving
$R(d,p')>0$. Take $p_1$ a little larger and then a
short compact pin interval as before.

These inequalities give odd degree in $p,b,c$ with
$d$ as pin. Use the graph windows $0<b<p$, $c>d$
with slack at the remaining upper end. Interpolate
the last test at midpoint roots to an affine function
of $p$, then use the triangular elimination above
with a strictly increasing one-variable residual
for $b$. The opposite pairs stay distinct at roots:
$B,C$ have disjoint strict cones and equality $A=P$
would violate $F(d)>\psi(d)$. Use W in all slots
and send $AP$ fine first.

### Excluding the continuation

At least one orientation carries odd degree, by separation
on the compact root set and additivity. No nonconstant
limiting part on one assignment can move $A$. If $P$
moves with it then $P$ is on the same conic as $A$,
contrary to $F>\psi$ on the selected $p$ interval
when (33) applies and to nonrepetition in any case.
If $P$ is fixed, $B,C$ both move by N §2, impossible
since $A,C$ are adjacent on the same nonlinear support.
Consequently the exact-direction interpolation in a
network must span both pin ends.

If the $AP$ direction is in the closed horizontal
cone, its normal coordinate determines both fine
positions by the strict secant conditions. Thus the
other coordinate is constant by countability. As
in §29 this puts $B,C$ on a fixed line in the final
interpolation. $B$ is fixed by the strict cone bound
and $C$ by its nonlinear support. This again fixes
$A$, impossible. At a boundary direction of the
cone one may use the exact stabilization N §4 on the
first-limit families, as in §21.

Otherwise reflection of an arc of $U$ across any line
perpendicular to $AP$ gives a graph with secants
strictly in the horizontal cone. Here are details
of this direction claim. Use any actual limiting
exact tuple, so that $c>d$. The two equal-length
vectors
$$
                    R_1=B-A,\qquad R_2=C-A
$$
sum to $P-A$. The second is in a fixed closed cone
strictly inside the open upward sector $Y>|X|$.
For the first,
$$
             (R_1)_x-(R_1)_y=b-F(b)+d-\psi(d)
$$
is bounded below by a fixed positive multiple of
$b+d$, hence of $|R_1|$. It cannot lie in the closed
downward sector $Y\le-|X|$ either, since the sum
of equal-length vectors in these opposite sectors,
the upward one strictly interior, has strictly horizontal
direction whenever nonzero. In fact $R_1$ is uniformly
strictly in the horizontal cone. This follows by
compactness on the unit circle, as at either downward
boundary the sum has a strict horizontal direction.
Reflection in the sum direction swaps the vectors,
so reflection of the $R_2$ line in the perpendicular
has the $R_1$ line direction. All secants of $U$ in
the chosen window are arbitrarily close in direction
to $R_2$, which proves the claim, including for the
late intermediate directions.

Now the center coordinate along $AP$ determines the
perpendicular coordinate. Indeed for that fixed value
$P$ is the reflection of $A$ in a fixed line perpendicular
to $AP$, and the reflected graph intersects $P$'s graph
at most once by the strict cone bounds. Countability
therefore makes the perpendicular coordinate constant.
This confines $A$ to one line and gives the contradiction
in the other case as well. This proves (34).

## 31. A strict version of the comparison is impossible

Continue with (32)–(34). Then equality in (34) occurs
at arbitrarily small positive $p$. Thus in addition to
the special alternative $F=T$ of §29 the only case
that can remain has arbitrarily small triangles
$$
        B(b)+U(c)=P(p),\qquad |B(b)|=|U(c)|.                  \tag{35}
$$
We give the proof, which uses nonlinearity of $U$
rather than its slope.

### One angle over the initial interval

Suppose the contrary. Take the new slots
$$
             A=B(a),\quad B=B(b),\quad P=P(p),\quad C=U(c).
$$
Pin $p\in[\epsilon,t]$ with $t$ small fixed. Use
$0\le a\le p$ and the midpoint equations
$$
             b=a+F(p)-\psi(c),\qquad c=F(a)+p-F(b).
$$
They have a unique solution with $b>a$ and $c>0$ by
contraction. Indeed at $b=a$ the scalar residual after
solving for $c$ has strict sign by $F(p)>\psi(p)$.
The solution has $b-a=O(p)$, uniformly for the stated
$a$, using the strict Lipschitz bound on $\psi$.
We have $c>0$ by continuity from $a=0$, since
$c=0$ would give $b-a=F(p)$ and $F(b)-F(a)=p$.
One may extend $\psi$ analytically a little past zero
for this calculation.

At $a=0$ the last residual $|A-C|^2-|A-B|^2$
is strictly negative by hypothesis. At $a=p$ it is
strictly positive: $P-A$ is a positive multiple of
$(-1,1)$, since $F(p)<p$, whereas $B-C$ has strictly
positive first coordinate minus second coordinate.
The residual at midpoint is $-(P-A)\cdot(B-C)$.
This gives odd degree as before, using W in all four
slots. At roots $0<a<p$ and the direction of $AP$
is strictly in the upward vertical cone by the strict
secant bound, since both the sum and the second minus
first coordinate of $P-A$ are positive. Thus $BC$
has slope of absolute value strictly below one and
orientation and area have clearance for fixed
$\epsilon$.

In a nonconstant limiting part on one assignment,
$C$ cannot move. Otherwise $B$ would have to be on
the conic of $C$, impossible in the short window:
$B(b)$ for $b>0$ is outside that conic by its strict
cone. This applies also when $B$ is fixed, using
stabilization of the $C$ support. At the upper pin
$c$ is bounded positively below independently of
$\epsilon$, and at the lower pin $c=O(\epsilon)$.
Thus for small $\epsilon$ the spanning link must
be of network type. Its exact-direction interpolation
has $C$ positions with those same bounds, since
connections to the exact direction preserve $C$ by
the preceding argument and N §3.

Send $BC$ fine first and take the interpolations of
N §§3–5 as in §10. At the intermediate step $B,C$
are on the exact graphs, with centers on countably
many coordinate lines. In the final interpolation
all slots are on their graphs. Let $\epsilon\downarrow0$
and take a further limit. Its slope $\theta$ of
$BC$ still satisfies $|\theta|<1$. Indeed we have
an actual exact-direction witness with $c$ bounded
positively below, so its $p$ stays positive and
$a=p$ is impossible also in this limit. The interpolation
includes the zero tuple at the other end. To see this,
the exact witness there has $c\to0$. For a limiting
positive $p$ this would be impossible by the $c=0$
calculation. Thus $p\to0$ and the other positions
tend to zero as well. We have a nontrivial interval
of $b$ values from zero, since also at the first
witness $b>a\ge0$.

### Using the same graph at two parameters

The exact direction equations are
$$
 \begin{split}
    \nu&=F(b)-\theta b=c-\theta\psi(c),\\
    2\mu&=b+\theta F(b)+\psi(c)+\theta c,\\
    \mu&=a+\theta F(a)=F(p)+\theta p,\\
    2\nu&=F(a)-\theta a+p-\theta F(p).
 \end{split}                                                     \tag{36}
$$
On the final interval from zero the parameter $b$
therefore determines $\nu,c,\mu,a,p$ successively
by Lipschitz functions, using $|\theta|<1$ and
the Lipschitz bounds in (32).

Almost everywhere on this interval,
$$
 \nu'=0\qquad\text{or}\qquad
  2\mu'=1+\theta^2+
   \frac{(1-\theta^2)\psi'(c)+2\theta}{1-\theta\psi'(c)}
                         \nu'=0.                                \tag{37}
$$
In fact the displayed derivative formula follows
from the first two lines of (36). It holds also at
the intermediate steps with their own slopes.
There the countable lines give the alternative
almost everywhere by vanishing of derivatives on
countably many levels. Take one diagonal sequence
of the intermediate continua converging to the
final one just described, with $b$ projection
intervals converging too. Away from a single null
set at every inner $b$ the alternatives pass to
the limit, since $F$ is fixed and $c$ is determined
continuously by the slope and $b$.

If $\theta=0$ the second alternative is impossible
since $|\psi'|<1$. For $\theta\ne0$, at almost every
$b$ with $\nu'\ne0$ we get
$$
             \mu'=0,\quad a'=0,\quad p'\ne0,\quad
                         F'(p)=-\theta .
$$
Indeed use the last two lines of (36), first using
the Lipschitz inverse in $a$ and then the Lipschitz
bound on $F$. The area formula allows ordinary
differentiation at $p$ almost everywhere on this set
since $p'\ne0$. Work sufficiently close to zero so
$p$ itself belongs to the interval where (37) holds.
We are thus allowed to use (37) at argument $p$ as
well. There $\nu'(p)=-2\theta\ne0$. Consequently
$$
                  (3\theta-\theta^3)\psi'(c(p))=1-3\theta^2 .
$$
This is impossible on a set of positive measure
in $p$: it fixes $c(p)$ by strict curvature, but
$c'(p)\ne0$ since $\nu'(p)\ne0$. Again using the
area formula shows that $\nu'=0$ almost everywhere
near zero in $b$.

Hence $\nu=0$ and $c=0$ there by absolute continuity.
Now $F(b)=\theta b$, $\mu=(1+\theta^2)b/2$, and
$a=b/2$ by (36). Its last equation gives
$p-\theta F(p)=0$, forcing $p=0$, inconsistent
with $\mu>0$. This proves (35).

## 32. Exclusion of the convex continuation

Use (32). In the strict convex case we have
$\kappa>0$ in the application, since the continuation has
the steep form $-Sx/(K-x)$ of (24). We show that this
case is impossible, including the exceptional alternative
in §30. We first give a constraint valid for both signs
of the curvature in the ordinary case.

### Equality forces a slope bound

Whenever §30 applies, at (35) we have
$$
                         F(b)/b\le-\kappa+O(p).                \tag{38}
$$
In fact for each such $p$ there are arbitrarily small $d>0$
with $R(d,p)\ge0$. Otherwise use the pin interval of §30
with $p_2=p$. In the convex case choose the special
$d=d_*(p_0)$ of that proof within the assumed interval
of negativity, in the concave case any sufficiently small
$d$ with $F(d)>\psi(d)$. The contradiction is unchanged.

Write $b(d),c(d)$ for the corresponding solutions tending
to $b,c$ at zero. For $0<d<p$ sufficiently small,
$$
                b(d)-b=O(pd),\qquad c(d)-c=d+O(pd).
$$
Indeed substitute $c+d$ at the old $b$ in the scalar
equation. The residual is $O(pd)$ by bounded second
derivative and the contraction factor is uniformly less
than one. Thus
$$
 R(d,p)-R(0,p)=-2(\kappa b+F(b))d+O(p^2d+d^2).
$$
Since $R(0,p)=0$, taking the specified sequence $d\to0$
proves (38): at equality $b,c$ are comparable with $p$
by (32) and (35). In the convex case with $\kappa>0$
this is impossible as $F(b)\ge\psi(b)>0$. Now §31
excludes that case except for $F=T$ initially.

### A transverse test at the actual visit

It remains to assume $F=T$ on an initial interval.
Use the application in §29: $P$ is the left designation
continued on the left by $U$, and $B$ the right
designation continued on the left by a graph $E$ as in
§21. At the same original width $x>0$ the height of
$E$ is at least that of $U$. Indeed $P$ is strictly
below $U$ since $T>\psi$. If $E$ enters the open strip
between them then the passage from $B$ to that point
crosses the passage from $P$ to $U$ stably at the visit,
impossible on W. Use the two graphs out to a slightly
larger width, with the crossing test in the rectangle
truncated at that width. The other possibility of staying
at or below $P$ is excluded by §21 and nonrepetition.

Write $(z,t)$ for a position on $E$ in the coordinates
of §29. Then $z<t$, and if $t>0$ we have $z\le\psi(t)$.
Indeed $t=x-Y$ is at most its value on $U$ at width
$x$, and $x$ on $U$ is strictly increasing in $t$.
Now use $z=t-2x$.

Pin $P=P(p)$ at a small positive $p$. Take $A=U(d)$,
$C=U(c)$, and use the actual $B$ slot through zero.
At $B=0$ there is a positive solution
$d=d_*(p),c=d+p$. Midpoint determines $d,c$ smoothly
for $B=(z,t)$ near zero since
$$
             c=d+p-t,\qquad z=T(p)+\psi(d)-\psi(c)
$$
and $\psi'(c)>\psi'(d)$. The remaining equation is
$R=|B-A|^2-|P-B|^2=0$. At zero its differential is
$$
  \tfrac12\,dR=(P-A)\cdot(dz,dt)+D(dz-\psi'(c)dt),\qquad
       D=\frac{A\cdot U'(d)}{\psi'(d)-\psi'(c)}
         =-\frac{1+\kappa^2}{\psi''(0)}+O(p).
$$
Hence its sign is the negative of the sign of
$dz-\lambda\,dt$, where
$$
 \lambda=\frac{D\psi'(c)-(P-A)_y}{D+(P-A)_x}
         =\psi'(c)+O(p^2),\qquad \kappa<\lambda<1.
$$
Here $P-A=O(p^2)$ by §29. At fixed small $p$ the
expression $z-\lambda t$ is strictly positive on the
$B$ designation and strictly negative on $E$, with
linear slack in distance to zero on both sides.
For $E$ with $t>0$ use $\psi(t)/t\to\kappa$ and for
$t\le0$ use $z<t$. Consequently the local degree is
odd, uniformly on a small pin interval.

All of $A,C,P$ may be taken on genuine free windows
throughout the interval. Indeed each of the three
graphs is analytic and injective, with a dense open
set of free patches by C Theorems 5–6 and W. The three
parameters $d_*(p),d_*(p)+p,p$ increase strictly. Shrink
the pin interval and the other windows about a simultaneous
free choice. In these slots use genuine paths crossing the
free patches. Thus any positive first-limit root requires
a gate at $B$. A component spanning the pin would have
$B$ fixed, and $P$ varying. No principal assignment
can do this: with $B$ fixed the other three must move
by N §2, impossible with adjacent $A,C$ on one nonlinear
conic. In a network the same argument excludes moving
principal parts. The common direction then fixes $C$
by intersection of its conic with the line through $B$,
and fixes $A$ by the perpendicular through their
midpoint. This contradiction proves the claim.

## 33. The equality is persistent

Keep (32) with the shallow continuation. Thus
$\kappa<0$, $\psi''(0)<0$. Then the equality (35)
holds for **every** sufficiently small $p$.

First set $\alpha(t)=\arctan(F(t)/t)$. For the midpoint
solution in (34), $B$ makes angle $\alpha(b)$ with the
horizontal, $U$ makes angle $\pi/2-\arctan(\psi(c)/c)$,
and the sum makes angle $\pi/2-\alpha(p)$. The difference
of the first two angles has absolute value less than
$\pi$, using (32). By (34) the sum is at least as close
to the direction of $B$ as to that of $U$, hence
$$
      2\alpha(p)+\alpha(b)\ge\pi/2+\arctan(\psi(c)/c).         \tag{39}
$$
Since $|\alpha(b)|\le\arctan\rho<\pi/4$, the right hand
side has limit strictly greater than $\pi/4$, so
$F(p)/p$ is bounded positively below.

### Changing the pin

Assume there are strict inequalities in (34) arbitrarily
near zero. Then $F$ has no analytic initial germ, by the
equalities arbitrarily near zero of §31. Indeed for an
analytic germ the two midpoint equations of §30 at
$d=0$ determine $b,c$ analytically by
$|\psi'(0) F'(0)|<1$.

Use the box of §31 with the other mesh order and with
$c$ as pin. The slots are
$$
            A=B(a),\quad B=B(b),\quad C=U(c),\quad P=P(p).
$$
For small $c>0$, at every $0\le a\le D c$ for fixed
large $D$ there is a unique solution of
$$
             p=c+F(b)-F(a),\qquad b=a+F(p)-\psi(c)
$$
with $p>0$ and $b>a$. Indeed substitute for $p$,
starting at $b=a$. The residual for $b$ is strictly
increasing while defined, by the strict secant bound.
It is negative at $b=a$, positive at a first $p=0$
since that requires $b-a>c$. If that end is not
reached, at a sufficiently large fixed multiple of $c$
for $b-a$ the sign is positive since $p\le c+b-a$
and $F(p)\le\rho p$. Uniqueness over the whole range
also follows by comparing any two solutions. The
bounds give $b-a,p=O(c)$ independently of $D$, so
take $D$ large enough that $p<a$ at $a=Dc$.
At $a=0$ this is the solution of §30, described
equivalently by either positive parameter: given a
sufficiently small $p$ the solution there supplies
such a $c$ and conversely.

Choose a fixed small upper pin $c=t$ with $R(0,p)>0$
there. Use the range $\epsilon\le c\le t$, $a\le p$,
with a possible boundary at $a=0$. The last residual
$$
                       |A-B|^2-|A-C|^2
$$
is strictly negative at $a=p$ by §31. Thus on the
upper pin face we have odd degree in the other three
slots. One can homotope the residual to $\eta-a$ for
a small $\eta>0$, then use the first midpoint equation
and the strictly increasing second residual, taking
$\eta$ small enough that $p>\eta$ at $a=\eta$. Equivalently
use the moving constraint $a\le p$ before solving
midpoint, with the other outer bounds taken with slack.
No other faces except the two pin faces and $a=0$
allow roots. For fixed $\epsilon>0$ the area and
orientation conditions of §31 hold even at $a=0$.
Use W in all slots with $AP$ sent fine first.

By the boundary count and clopen separation as in §9
there is a link from $c=t$ to $c=\epsilon$ or to
$a=0$. A nonconstant part on one assignment cannot
move $C$, as in §31. Thus this must be a network,
and both stated $c$ values at the two witnesses are
retained on the exact-direction interpolation. At an
$a=0$ witness this time too is retained: any connecting
part moving $A$ from zero would give an initial line or
conic germ, contrary to nonanalyticity. Here a line or
nonlinear conic is an analytic graph by (32). The
positive clearance for fixed $\epsilon$ suffices to
use N §§2–5.

### The other order

Let $\theta\in(-1,1)$ denote the slope of $BC$ on
the exact interpolation, as in §31. We have (36).
In the intermediate interpolation $AP$ is exact, so
$p$ determines $\mu$, then $a$ and $\nu$, and
$$
                 p-\theta F(p)=2\nu+[-F(a)+\theta a].          \tag{40}
$$
The left side strictly increases with $p$, the two
summands are functions of the two center coordinates
separately, and the centers lie on countably many
coordinate lines. Thus both summands are nondecreasing
in $p$ by N §7. This persists on the final interpolation.

An $a=0$ witness must have $\theta=-F(p)/p<0$ by
(36). Moreover $c<t$ since equality fails on the
upper pin face. Thus $\nu$ at the upper witness is
strictly greater and $p$ there must be greater too.
But the second summand in (40) is zero at the first
witness and strictly negative at the upper one. This
excludes this exit.

Consequently the links span the whole $c$ interval.
Take a limit with $\epsilon\downarrow0$. The exact
interpolation contains the zero tuple and its slope
still has absolute value less than one, by the same
bounds as in §31 using the positive witness at $c=t$.
By (40) the whole $a$ projection satisfies $F(a)\le \theta a$. This projection contains an initial interval
of positive length since equality fails at $c=t$.
But the $b$ projection also contains such an interval,
and by (36) on it
$$
                         F(b)-\theta b=c-\theta\psi(c)\ge0 .
$$
On the common initial interval this requires $c=0$.
This forces the zero tuple by the midpoint bounds,
which hold also on the interpolations using the
projected graphs: $b-a=F(p)-\psi(c)$ and
$p\le c+|b-a|$ force $p=0$, and then the third
line of (36) gives $a=0$. This contradiction proves
the persistent equality.

## 34. Secants in the persistent equality

Here is an elementary regularity consequence of (35)
at every sufficiently small positive scale. Write
$$
       \psi(t)=\kappa t-d t^2+O(t^3),\qquad d>0 .
$$
Then
$$
 \begin{gathered}
    \alpha=\frac{\pi/2+\arctan\kappa}{3}
                     \in(\pi/12,\pi/8],\qquad r=\tan\alpha,\\
    \lambda=2\sin(2\alpha)>1,\qquad
    \sigma=\sqrt{\frac{1+r^2}{1+\kappa^2}},\qquad
    f_2=-\frac{d\sigma^3}{2\lambda+1}<0,\\
    F(t)=rt+f_2t^2+Q(t),\qquad
                   \operatorname{Lip}_{[0,t]} Q=O(t^2).
 \end{gathered}                                                  \tag{41}
$$
Indeed (39) is now an equality. Taking upper and lower
limits at zero shows that the difference of those limits
of $\alpha(t)$ is at most half itself. Thus $\alpha(t)\to \alpha$ as displayed. The upper bound on $\alpha$ follows
from (38), since $r\le-\kappa$.

### The map from the smaller parameter

Let $\chi$ denote the analytic inverse of the signed
length of $U(c)$ near zero, positive for positive length.
Define
$$
        \Phi(s,v)=(v+c,\ s+\psi(c)),\qquad
                 c=\chi\big(\sqrt{s^2+v^2}\big).
$$
The equality says $\Phi(b,F(b))=(p,F(p))$. This is an
increasing correspondence of initial intervals, by the
uniqueness in §30 and the inverse formula just given.
Also $b<p$, $c/b\to\sigma$.

The limiting derivative matrix at the direction $(1,r)$
is
$$
       L=\begin{pmatrix} D&1+rD\\1+\kappa D&\kappa rD\end{pmatrix},
       \qquad D=\cos\alpha\,\sin(3\alpha).
$$
The eigenvector $(1,r)$ has eigenvalue $\lambda$ by
$\kappa=-\cot(3\alpha)$, giving $p/b\to\lambda$. The
trace is $\sin(2\alpha)$, so the other eigenvalue is
$-\lambda/2$. Its eigenline has slope
$$
               h_*=\frac{-\sin(2\alpha)-D}{1+rD}<-1 .
$$
For the strict inequality use
$\sin(3\alpha)>\cos\alpha-\sin\alpha$.

For each secant of the graph take the ratio of its
second to its first coefficient in this eigenbasis,
using $(1,h_*)$ as second vector. The ratio is uniformly
bounded by the strict separation from the slopes in
$[-1,1]$. On every secant with $0<b_1<b_2$ tending
to zero the map acts by $L+o(1)$ uniformly, since
the straight segment between its two arguments has
directions tending uniformly to $(1,r)$. The same holds
with $b_1=0$ by continuity. Thus the ratio on the
output secant is $-1/2$ times that on the input,
up to uniform $o(1)$. Taking the supremum in absolute
value on $[0,t]$ gives $o(1)$ for this supremum by
$b_i\le p_i$. In fact it gives $O(t)$ once
$F(t)/t=r+O(t)$ is known, since the derivative error
is then $O(t)$ by the explicit formula for $\Phi$.
This last bound on $F(t)/t$ follows directly from (39)
at equality, taking the supremum of
$|\alpha(u)-\alpha|$ for $0<u\le t$ and using $c=O(p)$.

### One more term

Put $W(t)=F(t)-rt$. We have just shown
$\operatorname{Lip}_{[0,t]} W=O(t)$. The map yields
$$
  p=\lambda b+E_1(b),\qquad
  W(p)=-\frac{\lambda}2 W(b)+Jb^2+E_2(b),
$$
with $\operatorname{Lip}_{[0,t]} E_i=O(t^i)$ for
$i=1,2$ and a constant $J$. To see the second
estimate, the output for $W(p)$ has the form
$b H(b,W(b)/b)$ with $H$ analytic near $(0,0)$.
Expand at zero: $H(0,0)=0$ and the derivative in its
second variable is $-\lambda/2$ by the two eigenvalues.
The quotient $W(b)/b$ has bounded Lipschitz constant
by the estimate for $W$ applied up to the larger
of two arguments. Thus the quadratic remainder of
$H$ contributes the stated Lipschitz error.
The first estimate is identical to first order.

Set $f_2=J/(\lambda^2+\lambda/2)$ and $Q(t)=W(t)-f_2t^2$.
It follows that
$$
             Q(p)=-\frac{\lambda}2 Q(b)+E_3(b),
                   \qquad\operatorname{Lip}_{[0,t]} E_3=O(t^2).
$$
Since $|\Delta p|\ge(\lambda-O(t))|\Delta b|$, taking
the supremum on $[0,t]$ proves the claimed estimate for
$Q$. Finally in (39) at equality compare the terms
linear in $p$, using $b/p\to1/\lambda$, $c/b\to\sigma$.
This gives
$$
        \frac{(2+1/\lambda) f_2}{1+r^2}
                       =-\frac{d\sigma}{\lambda(1+\kappa^2)},
$$
as asserted.

## 35. Excluding the shallow continuation

Keep (32) in the application with the shallow continuation.
By (34), $F>\psi$ initially. Thus as in §32, the actual
continuation $E$ of the right designation is on the left
and on or above $U$ in original heights, and in the
coordinates of §29 each nonzero position $(z,t)$ of $E$
satisfies
$$
              z<t,\qquad z\le\psi(t)\ \text{if }t>0.            \tag{42}
$$
We show the test of §33 can now run through zero on this
actual continuation.

### The sign on the continuation

Use (41). At fixed $P(p)$ and $A=(z,t)$ sufficiently near
zero solve
$$
            b'=z+F(p)-\psi(c'),\qquad c'=t+p-F(b').
$$
Use $b,c$ without primes for the solution at $A=0$.
We have $b'-b,c'-c=O(|A|)$ by the contraction bound.
Let $h$ denote the secant slope of $F$ from $b$ to
$b'$, taking any limiting slope at equality. Write
$k=\psi'(c)$. Then
$$
  b'-b=\frac{z-kt}{1-kh}+O(|A|^2),\qquad
  c'-c=\frac{t-hz}{1-kh}+O(|A|^2).
$$
At midpoint solutions the last residual
$R=|A-B(b')|^2-|A-U(c')|^2$ equals
$|P-U(c')|^2-|P-B(b')|^2$. Thus (35) gives
$$
 \begin{split}
  R/2&=\frac{-(D+Gh)z+(Dk+G)t}{1-kh}+O(|A|^2),\\
  D&=-(\psi(c)+ch),\qquad G=-(bk+F(b)).
 \end{split}                                                    \tag{43}
$$

For all sufficiently small $p>0$, then $A$ sufficiently
small, we have
$$
         D,G>0,\qquad
                     D+Gh>Dk+G>0.                              \tag{44}
$$
If $r<-\kappa$, the ratio $D/G$ tends to $\sigma$ in
this order of limits, by (41). This suffices since
$$
               0<\sigma\le1,\qquad
                 \sigma(1-\kappa)>1-r .
$$
At $r=-\kappa$ we have $\sigma=1$, $\lambda=\sqrt2$.
Use (41) in the form $h=r+2 f_2 b+O(b^2)+o(1)$, where
$o(1)$ is for $A\to0$ at fixed $p$. Then
$$
        D/b^2\to d-2f_2,\qquad G/b^2\to 2d-f_2
$$
in the same successive limit sense, meaning both upper
and lower limits agree. The ratio of the two positive
numbers is less than one and strictly greater than
$1/2$, hence greater than $(1-r)/(1+r)=\sqrt2-1$.
This proves (44) also at equality.

On $E$ the numerator in (43) is therefore strictly
positive to first order. Indeed $z<0$ by (42), and
if $t<0$ use $z<t$, while if $t\ge0$ both terms have
the desired weak sign. The linear slack holds uniformly
on every compact pin interval of sufficiently small
positive $p$. Consequently $R>0$ on a short punctured
interval of $E$.

### The last pin test

Return to §33 with $\epsilon\le c\le c_1$ for any sufficiently
small $c_1>0$. Extend the $A$ window a little past zero
along $E$. When $A=0$, $p$ stays on a compact interval
of small positive values for each such test. Thus the new
lower face has the strict positive sign, by (43) and
compactness. More explicitly, at fixed $c$ the midpoint
solution continues uniquely for small $A$ by the equations
$b=z+F(p)-\psi(c)$, $p=t+c+F(b)$ and the local Lipschitz
bound strictly less than one in (41). It stays in the
open $b,p$ windows, and there are no roots on the
punctured added interval. Hence we have odd degree on
the upper pin face, by the same calculation with the
extended $A$ parameter, and the link spans the entire
$c$ range.

Every limiting root still has $A$ on the original closed
designation. The argument of §33 now gives (36), (40)
on a continuum from the zero tuple reaching $c_1$.
If $a$ is ever positive we obtain the same contradiction
on overlapping initial $a,b$ intervals. If $a$ is
identically zero then $\mu=0$ and $F(p)=-\theta p$
on an initial interval of positive length, contrary
to $f_2<0$ in (41). This excludes the shallow continuation.

Putting §§21,23,27–35 together, the initial designation
in the setting of §§17–19 must be **diagonal**. Indeed
if not, both actual continuations cannot change sides
by §23. A continuation staying on the designated side
cannot be an upper diagonal by §27 or a lower one by
§28, rotating as in §29, since the lower one would
give $F\ge0$ by §21. Thus the right continuation
changes sides and the left is one of the two nonlinear
choices of (24). The steep choice was excluded in §32
and the shallow one here.

## 36. A required further visit at the upper end

Continue with §§17–19. The only remaining case has
$x=\pm s,\ y=-s$ on the two designated germs from $O$,
$s>0$. Some **other** visit at $U$, distinct from both
designated visits, must be approached arbitrarily closely
by positions of $f$ satisfying
$$
                u=1-y>0,\qquad |x|<g(1-u).                    \tag{45}
$$

In fact, near $O$ the walk has no positions strictly in
the sector below the two germs. By the right-angle test
any such positions would lie on the vertical bisector.
A short vertical interval there would follow, by joining
a nearby position to $O$ in a small neighborhood on the
walk, as in §22.

To exclude that interval use the lower anchor departure
of §15. As in the first paragraph of that proof, take a
genuine short passage $D$ with heights near $b_0$, from
the axis to a strictly positive abscissa, reflecting
if needed. Such a genuine passage exists by local
connectedness and the trace chain argument of
the distance comparison[†](#ref-distance-identity) §1.
For $F$ use W on the vertical about $-b_0$. This
position is strictly interior, since $q<0$ and $h\ge1$.
For $X=(0,-x)$ on the proposed ray compare $V=(v,-v)$
on the right designation. At midpoint $D_x=v$ and
$F_y=-x-v-z$, $z=D_y$. The remaining equation
$J_z(X)=J_z(V)$ from (15) gives
$$
                          v=x+x^2/(2z).
$$
Use $x$ on a compact nontrivial interval of sufficiently
small positive values. The same degree argument as in
§15 gives a link spanning this interval: bracket $v$
between $x/2$ and $2x$, then use the horizontal and
vertical ends of $D,F$. Take $X,V$ genuine by C Theorem
5, so only $F$ can gate. It is fixed at any fixed stage.
A principal part would require the opposite moving
$X,V$ on lines making angle $45^\circ$, impossible.
A mirror length motion with $D$ fixed would put both
on one line. A mirror with $D$ moving reflects the
two in the line $DF$, arbitrarily near vertical,
again impossible. This proves the sector exclusion.

By the same right-angle test the actual continuations
at $O$ are in the opposite closed sector near the visit,
using S on the original rays. They therefore start
with winding value one as in §22. Each complementary
arc reaches an exterior vertical position on its track.
Use the winding argument of §22 up to the meeting of
the two closures at an interior time of a complementary
arc. At $O$ this meeting is now impossible simply by
the sector exclusion. Thus it is at $U$ and the
interior positions have (45). In fact at least two
distinct additional times are needed, one for each
continuation out to its exterior position, by taking
disjoint intervals in time for these comparisons.

## 37. The terminal wedge with two genuine targets

Use the terminal coordinates of (45), centering at $U$.
Put
$$
       B=1-b_0>0,\qquad D=1-d_0<0,\qquad
       s(v)=g(1-v),\qquad L_z(x,u)=u+(x^2-u^2)/(2z).
$$
The terminal arms are $(\pm s(v),v)$ for small $v\ge0$.
The two functions $L_B(s(v),v),L_D(s(v),v)$ are
nondecreasing by §14. In particular $s^2$ is Lipschitz,
by subtracting their two inequalities at any two heights.
The bound is independent of how short the terminal
interval is.

**Proposition.** Suppose genuine open vertical intervals
are available about both $-B,-D$, in these coordinates.
Then a visit as in (45) is impossible. No specification
of a common side for the two departures is necessary.
In original coordinates the required crossings are
at $2-b_0,2-d_0$. This is a variant of the
cone argument[†](#ref-vertical-cone), using both sides
and allowing a horizontal tangent or oscillation in width.

### The local comparisons

For $j=B,D$ choose a genuine departure $Z$ in an
$\epsilon$ neighborhood of $(0,j)$ from the axis to
a strictly signed abscissa, as in §36. Write $\sigma$
for that sign and $z$ for its varying ordinate. Let
$T$ be the corresponding genuine vertical at $-j$,
with end margins large compared with $\epsilon$.
Compare
$$
            X=(x,u),\qquad Y=(\sigma q,v),\quad q=s(v),
                      \qquad X+Y=Z+T .
$$
Take $v$ on a fixed sufficiently short terminal interval
so $q$ is less than half the absolute abscissa available
at the end of $Z$. We use $X$ in the open wedge (45)
very near $U$, and take W in $Y$. At midpoint the
last equation is
$$
             L_z(X)=L_z(Y),\qquad Z_x=x+\sigma q.             \tag{46}
$$

Here is the bracketing rule we need. Work on a subinterval
of $v$ with $u$ strictly inside, and suppose $L_z(Y)-L_z(X)$
is strictly negative at its first end and positive at
its last for the whole range of $z$. Then the degree
in $Y,Z,T$, restricted by $q>|x|$, is odd. Indeed,
at $q=|x|$ the difference has the sign of $v-u$,
which is nonzero since $s(u)>|x|$. Thus it may be
homotoped to $v-u$. At $v=u$, horizontal bracketing in $Z$
and vertical bracketing in $T$ give odd degree. Equivalently
first restrict to the component of $q>|x|$ containing
$u$, since the other components give zero. Excision
with slack is possible on a compact interval of pins
with these protections: at roots $q=|x|$ is impossible,
and the strict end inequalities are uniform. Both diagonals
are nonzero with fixed orientation by $q>|x|$. The
homotopy can be performed with the same protections at
late stages by N §2.

In particular the $B$ comparison holds **throughout**
the sufficiently small wedge. At $v=0$ one has the
strict negative sign since $z>0$, and at a sufficiently
small fixed positive $v$ the strict positive sign holds
for $X$ near zero. We do not need this assertion at $D$.

### What the comparison implies

As in the cone argument[†](#ref-vertical-cone) §2, on an
open time interval of $X$ satisfying either comparison,
$X$ lies on a single support of the following forms:

1. a vertical line,
2. a nonvertical line of nonzero slope $\theta$, satisfying
   at each point for some root
   $$
              \theta=\frac{x+\sigma q}{u+v-2z},               \tag{47}
   $$
3. a nonlinear conic $L_z=\mathrm{constant}$ with $z$ in
   the departure window.

Indeed W in $X,Y$ allows only those two slots to gate.
A moving principal part must move the other two slots,
so uses the genuine vertical at $T$. It gives vertical
parallels or the horizontal and vertical at $Z,T$,
respectively, with the common conic at $X,Y$. The latter
assignment has no mirror attachment here since $Z_x\ne0$
and the other slots stay away from the origin of the
frame. On a network the direction is fixed and the line
of $XY$ is fixed by the gate in that pair, as in the
cited argument. Thus the conclusion holds locally by
taking the pin on a small closed interval inside the
given one. Distinct supports meet only finitely and
there are no pauses, so a single support works on the
interval. On a straight portion one can also use a
genuine traversal of any inner straight trace for $X$
and use W only in $Y$. Thus $Y$ is stationary on a
connected first-limit family covering both pin ends,
for **either** comparison. In particular one $Y$ supplies
(46) at both ends, with possibly different $z$. In
the nonvertical case (47) holds since the principal
options were excluded. Use C Theorem 5 to reach
individual positions by closure. These assertions also
hold for the restricted comparisons just given.

### Gaps in the wedge

Call an open time interval a gap if $X$ is in (45)
throughout and at both ends $X$ lies on the two
terminal arms, including their vertex. Take the gap
sufficiently small and near zero. Write $X_i=(x_i,u_i)$
for its endpoints. The $B$ comparison gives a single
support, traversed injectively by N §2.

There is no gap starting or ending at zero. Indeed
$L_z=0$ with $z$ near $B$ misses the wedge. On a
nonvertical line (47) would tend to zero, because
(46) forces $v\to0$ as $X\to0$ for $z>0$. Finally
on the vertical through zero we can use one genuine
pin interval from height $u$ to height $Nu$ by C
Theorem 5. Here $N$ is a large fixed constant and
$u>0$ sufficiently small. At each root $v$ is
comparable with the pin height, since $s(v)^2=O(v)$
and $z$ stays in a fixed positive window. For large
enough $N$ this contradicts stationarity.

In fact every remaining gap has $u_1=u_2$. Otherwise
order the heights by $u_1<u_2$. If the support is
a conic at $z$ near $B$, take an inner portion with
$u_1<u<u_2$. On the conic,
$$
            L_{z'}(X)=(1-z/z')u+(z/z')L_z(X)
$$
strictly increases with $u$ for every $z'$ near $D$.
Thus the $D$ comparison holds on this portion, taking
$v$ between $u_1,u_2$, since at the two endpoints
$x_i^2=s(u_i)^2$. This puts it on a different support,
which is impossible.

It remains to exclude a straight interval between
different heights. Put $R=u_2-u_1>0$. For all $X$
on the interval and $v\in[u_1,u_2]$,
$$
               |u-v|+|x^2-s(v)^2|\le C R .                   \tag{48}
$$
Indeed $s^2$ is Lipschitz and when $x_1,x_2$ are
on the same side the line gives the estimate directly.
Otherwise one end has $\sigma x_i\ge0$ for the $B$
departure. By (47) and continuity $|x_i|\le C|\theta|$,
so $x_i^2\le C|\theta||x_2-x_1|=C R$. This also bounds
the other squared abscissa. All constants in (48)
are uniform over sufficiently small $\epsilon$.

For one of $j=B,D$ the difference $L_j(X_2)-L_j(X_1)$
is at least $R$, since $u$ is a convex combination
of the two coordinates. Take an inner portion of the
line between the first and third quartiles of this
$L_j$ interval staying in that middle band. On this
portion the indicated comparison applies with
$v\in[u_1,u_2]$. Indeed the error in replacing $j$
by $z$ in a **difference** of $L$ values is
$O(\epsilon R)$ by (48). By C Theorem 5 at most
156 genuine pieces suffice for the straight portion,
so a single one has endpoint $L_j$ difference at least
$R/312$. The stationary $Y$ assertion and (48) bound
this by $O(\epsilon R)$, impossible for small enough
$\epsilon$. This proves the equality of the two gap
heights.

### Returning to the visit

Take the additional time supplied by §36 and a short
interval from it to an interior position, starting
at the last hit of zero before that position. Keep
the interval in the neighborhood of the comparisons.
It stays in the closed wedge, since otherwise there
would be two positions off the designated passages
with different winding values on a compact subinterval
avoiding both endpoints in position, contrary to §22.

The contact times with the terminal arms have a
height image containing no interval of positive length.
Indeed the two closed sets of contacts on the two
different arms have compact height images, each with
empty interior by nonrepetition and the graph property.
If there were a contact at positive height, every
gap between zero and that contact has equal end heights.
Consequently the contact heights cover the whole
intervening interval: for a missing intermediate
height, the two disjoint closed sets of earlier
contacts below and above it would have a complementary
gap between them. If there is no positive contact,
the first open wedge interval starts at zero.
The earlier exclusion of such a gap used only the
end at zero. Both cases are impossible, proving
the proposition.

## 38. Removing the second genuine target

In §37 keep the genuine vertical about $-B$, but allow
the target at $-D$ merely to be interior to a vertical
traversal on $f$. The exclusion still holds. In particular
this covers $h>1$ with only the crossing at $2-b_0$
genuine.

Use the $B$ comparison and its consequences exactly
as in §37. We have only to rule out a gap between
different heights $u_1<u_2$ when the $D$ comparison
is needed. At the latter comparison continue to use a
genuine departure near $D$, but use W on its vertical
target. Write $w=|x|$.

### Reducing to a width graph

For a conic gap, $X$ is a graph $u=\phi(w)$ strictly
decreasing on $[w_2,w_1]$, with $w_i=|x_i|>0$,
$w_2<w_1$. It cannot cross the axis, since that
would give an inner point of width $w_2$ and
height $u_2$, contrary to (45).

For a straight gap with
$$
          L_B(X_2)-L_B(X_1)\ge (u_2-u_1)/3
$$
the $B$ comparison alone in §37 gives a contradiction,
using the same proof with the fixed factor $1/3$.
Otherwise $w_1>w_2$ by the displayed formula for $L_B$.
Take the $B$ departure to the right by reflection, so
the line has strictly negative slope by (47), a vertical
already being excluded. Hence $x_1>x_2$ and $x_1>0$.
We have $x_2>0$ as well, after taking $\epsilon$ and
the neighborhood sufficiently small. Indeed write $-\beta$
for the slope. By (47) approaching the lower-height end,
$$
                  \beta\ge (1-o(1)) x_1/B.
$$
If $x_2\le0$, the formula
$$
 \frac{L_B(X_2)-L_B(X_1)}{u_2-u_1}
        =1-\frac{u_1+u_2}{2B}-\frac{x_1+x_2}{2B\beta}
$$
gives at least $1/2-o(1)$, impossible.

Consequently in both cases we may reflect so that
$x=w>0$ throughout. The graph $\phi$ has strictly
negative slope of small absolute value. For the line
use (47) with $j=B$ and the bound $v\le u$ there
on roots with $q>|x|$. In particular the $D$ comparisons
on $u_1\le v\le u_2$ have strict end signs for every
interior $x$. Indeed $L_{z}(X)$ for $z$ near $D$ is
strictly increasing in $u$ since $w$ decreases with
$u$ and $D<0$.

### Spanning the gap in the pin

Use this last comparison with $X$ on compact inner
parts of the gap exhausting it, sending the $XY$
slots fine first. The bracketing and the restriction
$q>x$ of §37 hold. The links retain these bounds
and the equations, including $q>x$ and $v>u$,
with the $T$ slot now a W slot. Denote by $\sigma$
the sign of the $D$ departure after the reflection
just made. In limits as the pin ranges exhaust the gap
there are witnesses at both ends satisfying
$$
        q\ge x,\qquad u\le v\le u_2 .
$$
In particular at $u=u_2$ we have $v=u_2$, $q=x=w_2$.

No one assignment can span these pin intervals along
a subsequence. One can pass to a single limiting
assignment: there is a positive member at any fixed
inner pin and the support argument of N §2 applies,
also to the second limits as the pin ranges increase.
If $X$ is on a conic $L_{z_*}=\mathrm{constant}$
with $z_*$ near $B$, $Y$ would have to be on that same
conic. But $L_z(X)=L_z(Y)$ with $z$ near $D$ then
forces the same height and squared width, impossible
at an interior pin. If $X$ is on the line, $Y$ would
have to be on a parallel or perpendicular line.
The absolute slope of its chord between the two
witnesses is at most $\beta$, since $q\ge w_1$ at
the lower end. Equality is necessary and forces $v=u_i$,
$q=w_i$ at both ends. But then the whole intervening
$Y$ graph coincides with the $X$ interval up to
reflection, impossible by (45).

In a network, a connection to the common direction
cannot move $X$, for each fixed inner range. This was
just shown for the conic by the same two-level argument.
For the line the slope $\theta$ of the common $XY$
direction is small and has sign $\sigma$ by (46)–(47).
If $X$ moved on an aligned assignment its line would
make a multiple of $45^\circ$ with that direction, so
$\theta=-\beta$. This is impossible if $\sigma=1$.
For $\sigma=-1$ it forces
$$
             v=u+\beta(q+x)>u+\beta(x-w_2)=u_2
$$
at any exact-direction member. Therefore every pin
has a witness at the common direction, in the original
limit of the exact marks, by N §3.

Pass to a subsequence with limiting $\theta$. If
$\sigma=-1$ the witness at $u_2$ requires $\theta=0$
by (47), whereas at a fixed interior pin any limiting
root has $q>x$, hence $\theta\ne0$. Thus $\sigma=1$,
$\theta>0$.

### The order contradiction

In the intermediate exact-direction interpolations,
$X,Y$ lie on their graphs. Write the center coordinates
as
$$
       \nu=\phi(x)-\theta x=v-\theta s(v),\qquad
       2\mu=x+s(v)+\theta(\phi(x)+v).
$$
Here use the appropriate slope for that interpolation.
The formula for $\nu$ determines $x$ strictly.
In particular $v$ determines both coordinates, and
$$
              v=\frac{2\theta}{1+\theta^2}\mu+
                 \left(\frac{2}{1+\theta^2}\nu-\phi(x)\right).
$$
The two summands are functions of the two coordinates
separately. By the countable lines of N §§3–5 and
the order observation N §7 the first is nondecreasing
in $v$. Thus $\mu$ is nondecreasing in $v$.

At an exact lower-end witness $v\le u_2$. If the
limiting $v$ here equals $u_2$ then $x=w_2$ too by
the strict determination, impossible. So it is strictly
less. But at this witness and the upper one, respectively,
the limiting values satisfy
$$
           \mu_1\ge w_1+\theta u_1>w_2+\theta u_2=\mu_2 ,
$$
by the small slope of $\phi$. This contradicts the order
by passing to limits on the two ordered witnesses.
This proves the stronger exclusion.

## 39. Missing crossings at a point

Here are two local finiteness rules for a point $P$ of
$K$. Use one-sided regular $C^1$ germs from $P$, and
call one **uncrossed** if

* it contains points of $K$ arbitrarily near $P$ other
  than $P$, and
* in some sufficiently small open punctured sector about
  the tangent ray there is no genuine passage between
  strict sides of the germ.

Use sectors in which each small circle about $P$ meets
the germ just once. The sector in the second condition
is allowed to have any fixed positive aperture, as small
as needed. The passage must be confined in it, including
its limiting support, with the two limiting ends on
different open sides. Thus failure of the second condition
allows arbitrarily local strict crossings staying off $P$.

**Angle rule.** The uncrossed germs at $P$ have only
finitely many tangent rays.

**Second-order rule.** Suppose $K$ contains a vertical
segment through $P$ in its relative interior. Among
uncrossed horizontal-tangent germs
$$
                     y=a x^2+o(x^2)
$$
in coordinates based at $P$, only finitely many
coefficients $a$ occur.

### Sectors between uncrossed germs

We use the following observation for both rules. For
three ordered uncrossed germs, mutually disjoint near
$P$ except at $P$, there is a genuine passage from $P$
to a different point confined between the two outer
germs, arbitrarily short. Here the three initial germs
are given in increasing angle on each small circle,
in a common sector of aperture less than $\pi$.

Choose a small radius at which the ordering and the
two flank protections still hold. Start at an approximating
point of the original curve tending to a fixed nonzero
$K$ point on the middle germ strictly inside the radius.
Follow to first exit from the radius. If these paths
approach $P$, stop at a first approach to $P$ in the
limit. In detail, for each sufficiently small $\rho>0$
trim at first distance $\rho$ and pass to the limit,
then let $\rho\downarrow0$. Until then they cannot
reach any fixed positive distance outside the closed
region between the flanks. Indeed with distance from
$P$ bounded below, a change out of the region gives
a strict crossing at one flank. One can take, in
the polar angle relative to that moving flank, a
traversal of a sufficiently small fixed band about
zero entirely in its protected sector. This contradicts
the second condition. The first approach thus gives
the assertion by compactness. Otherwise the whole
limiting path to the outer radius stays in the region
by the same argument. Take middle starting positions
tending to $P$ if the first type of path never occurs.
Again compactness gives the desired passage.

### Proof of the angle rule

Otherwise take distinct tangent rays tending from
one side to the positive horizontal, from above after
reflection. Use disjoint triples and the observation
to obtain genuine departures in closed sectors of
strictly positive angles tending to zero. We give
the version of [X §1](../../rhombic-big-peg.md#s-x-01)
which allows the widths of these sectors.

Take one such passage for $C$, at angles bounded
away from zero and below $\pi/2$. In coordinates
scaled by a small common factor use the portion
crossing heights $[1/2,3/2]$, so $0\le C_x\le M$ for
a fixed $M$. On a much shallower second passage
take the pin $P'=(p,1)$ with
$$
                     10(M+1)<p\le M'
$$
for a fixed finite $M'$. Finally use a passage in
a sufficiently shallow third sector twice, traversing
the abscissas $[p/2,3p]$, for $A,B$. The third sector
can be chosen after the two bounds for $p$, before
taking the common scale sufficiently small.

At horizontal $A,B$, the equations
$$
              A+P'=B+C,\qquad |A-C|^2=|A-B|^2
$$
require $C_y=1$, $B_x=A_x+p-C_x$, and
$$
                 A_x=C_x\pm\sqrt{(p-C_x)^2-1}.
$$
Only the plus choice lies in the abscissa windows,
strictly inside for both slots. The roots have
positive area. These statements give uniform boundary
and degeneracy clearance for the two bounded windows
for $p,C_x$. Hence one can flatten $A,B$ by a homotopy
for sufficiently small third aperture, and then set
$C_x=0$. The scalar traversals now have odd degree,
with the unique root in the coordinate box simple.
Use the same homotopies on the original paths with
the pin tending to $P'$. This contradicts collapse.

### Proof of the second-order rule

Take a sequence of distinct coefficients tending to
a finite or infinite limit, with the germs on the
same side in abscissa, say $x>0$. By the observation
there are genuine departures from $P$ confined between
any two flanking parabolas
$$
                        c x^2\le y\le C x^2
$$
whose coefficient band strictly includes a triple
from the sequence.

Choose two such closed disjoint bands $I,J$, bounded,
with
$$
                     0\notin I+J-4J.
$$
For a nonzero finite limit use two disjoint triples
sufficiently near the limit. For limit zero take
$I$ separated from zero first and then $J$ very
near zero. For an infinite limit choose $J$ first
and then take $I$ sufficiently far out.

Take a small $r>0$, and rescale abscissas by $1/r$
and ordinates by $1/r^2$. Take a pin $P'=(1,p)$
on the first passage, $p\in I$, and use the second
passage twice for $A=(a,u),B=(b,v)$ in fixed small
abscissa windows about $1,2$. Thus $u/a^2,v/b^2\in J$.
Use $C=(0,c)$ on the vertical. By the two band conditions
one can fix the abscissa windows so that
$$
                   p+u-v\ne0,\qquad p-u\ne0
$$
with margins. Use a compact inner interval of the
punctured vertical for $c$ containing all the values
$p+u-v$ strictly inside, genuine by C Theorem 5.

In these variables the three equations are
$$
        b=a+1,\qquad c=p+u-v,\qquad
        a^2+r^2(u-c)^2=(a-b)^2+r^2(u-v)^2 .
$$
They have odd degree for all sufficiently small $r$.
Indeed the terms with $r^2$ can be removed first.
Then $a=1,b=2$ and the remaining test in $c$ is
bracketed. All scalar crossings can backtrack, as
in the first proof. At actual ideal roots the
determinant of $P'-A$ and $C-A$ in these scaled
coordinates stays away from zero by $p-u\ne0$
and $a\to1$. For each fixed sufficiently small $r$
the test therefore transfers to the original curves
with positive area. This proves the second rule.

## 40. The support of a stationary fourth position

We apply §39 at $P=(0,-B)$ in §37 coordinates, assuming
$P$ is interior to a vertical traversal of $f$.
The $B$ comparison now takes W in $T$ on a short
vertical neighborhood of $P$, genuine $Z$ as before
and W in $X,Y$. Use a sufficiently small neighborhood
that $K$ is locally just the vertical at every target
point except possibly $P$, by C Theorem 5. Use the
$B$ departure on the positive side after reflection.
Take any compact pin interval inside the open wedge
with the strict bracketing of §37. All the following
arguments apply also with the restricted $v$ windows
of that section. At the final limit we have
$$
      X=(x,u),\quad Y=(q,v),\quad q=s(v)>|x|,
         \quad 0<v<u,\quad
      \theta=-\frac{x+q}{2z-u-v}<0,                           \tag{49}
$$
where $\theta$ is the ordinary slope of $XY$. It
is uniformly small by reducing the wedge, and stays
away from zero for each fixed compact test.

A limit of nonconstant principal parts of definite
plane diameter, including a limiting connection on
one attached assignment in N §3, has a stabilized
assignment and at least three moving slots by N §2.
Here the genuine slot $Z$ poses no issue in the
stabilization or in N §4. For clarity, arbitrarily
chosen subcontinua of $K$ on lines or rectangular
hyperbolas of diameter at least a given $\delta>0$
also use only finitely many supports. Otherwise
take a Hausdorff limit on a nonzero limiting quadratic
or linear equation, normalizing its coefficients.
The limiting continuum contains a free arc by C
Theorems 5–6, lying on one line or conic after
shortening. In a neighborhood of an inner point
the approaching continua must follow that very
arc for a positive distance by boundary bumping.
This fixes their supports. Likewise the simultaneous
free patches in N §4 can be obtained for any moving
$Z$ by applying C Theorems 5–6 to its nontrivial
position projections there.

In particular, if the stabilized support of $T$
is **not** the vertical of the target, $T$ is
stationary. This is because its intersection with
that vertical is finite. We claim in this case that
$$
 \begin{gathered}
              T=P,\quad\text{and a germ of its assigned
                      support at }P\text{ is uncrossed.}       \tag{50}
 \end{gathered}
$$

### Approaches on a support

Here are details about possible isolated positions
in this assertion. In the approaching parts at fixed
stages, $T$ must move or be a gate. Indeed a nonconstant
positive continuum on one assignment has a moving
one-gate part, by G §6. This follows also by taking a
small component out to a sphere away from the totally
disconnected two-gate set. The part cannot move on
a mirror there. A length interval needs two moving
slots on a common line, and motion at a tangent gate
with moving opposite slot needs the gate and its
opposite on that same line throughout, both impossible
on the assignment. Thus all three nongate slots move
by G §5. If $T$ is stationary the gate at $T$ uses
the assigned support. Indeed the three moving supports
determine the assignment, and the principal alternative
for a fixed gate requires the gate on a listed support
of that assignment by G §§2,5.

A gate on such a support cannot be a point of the
vertical target: away from $P$ the target is pure,
and at $P$ it either is locally vertical as well
or is on no free graph arc. Use here that a gate on
a listed support in a free arc must have the free
arc locally on that support, by the residual choices
in G. Equivalently avoid the relative boundaries of
the intersections with all listed supports. Therefore
the approximating $T$ positions on the stabilized
support include points other than the stationary
limit arbitrarily close to that limit. By local
vertical purity this limit must be $P$. Some one-sided
germ then has $K$ points arbitrarily close to $P$.

### Why that germ cannot be crossed

In the limiting part with $T=P$, $X,Y,Z$ all vary
on their assigned supports. We may select a positive
tuple with all three locally inside genuine arcs
of those supports and away from frame origins. Indeed
every nontrivial subcontinuum still moves all three
by N §2, or directly by intersecting a support with
a line or circle. Every relatively open part contains
a nontrivial subcontinuum by boundary bumping. The
free genuine open subarcs given by C Theorems 5–6
on nonconstant projections thus give open dense
conditions, also allowing finitely many positions
to be avoided in each. When necessary, use the
connected plane projection of the limiting part for
this argument.

Suppose there are arbitrarily local genuine crossings
of the selected $T$ germ in a punctured sector. In
the parallel assignment put the lines horizontal
and write $x,y,z,t$ for abscissas in the four slots
$X,Y,Z,T$. Fix $X$ and use the genuine arcs in
$Y,Z$ and the crossing in $T$. The normal component
of midpoint requires $T$ exactly on its horizontal
support. Then $z=x+y-t$, and perpendicularity reads
$$
                    (y-t)^2-(x-t)^2+\mathrm{constant}=0 .
$$
Take $y\ne t$ at the selected tuple. The remaining
two equations have invertible derivative in $y,z$.

For the other assignments use the frame centered
at the assigned origin, with the first quadratic
$Q(w)=w\cdot S w$ on $X,Y$ for a symmetric orthogonal
reflection $S$. The second is $R(w)=w\cdot JS w$
on $Z,T$, where $J$ is a quarter turn. Take
$m=(X+Y)/2\ne0$, avoiding a single $Z$. At midpoint,
$Q(X)=Q(Y)$ implies that $X-Y$ is a nonzero multiple
of $JS m$. Thus perpendicularity is locally equivalent
to $R(Z)=R(T)$, with continuous nonzero factor.
This includes an assigned line through an origin
on a zero level. The crossing sector in $T$ can be
taken small enough to miss the other line of that
zero level. The two tangents at $X,Y$ are independent:
for assigned lines they are perpendicular, and on
an irreducible level dependence would give $X=Y$
or $X=-Y$. One is therefore independent of the
tangent at $Z$. Pin the other slot of the pair.
The two midpoint equations have invertible derivative
in the remaining two genuine arc parameters.

In each case take small fixed parameter windows
at the independent positions and then an arbitrarily
small crossing in $T$. The scalar test in $T$ has
opposite end signs and the two remaining equations
are regular throughout the window after shortening.
One can freeze $T$ at $P$ in just those two equations.
In the conic calculation replacing perpendicularity
by the support test uses only its equality up to a
factor at midpoint, so the substitution is also
valid for degree. Use the genuine passages with
bracketing ends and a fixed approximating pin.
This gives odd degree and positive area on the
original curves, impossible. This proves (50).

## 41. No movement on attached assignments at the lower anchor

Consider the $B$ comparison of §40. Use the mesh of
$T$ fine first, so that the two $XY$ stages are fixed
when first sending the $T$ stage to infinity. The
following assertion about assignments also applies
to any diagonal subsequence on which all stages go
to infinity.

In a network of G the exact direction has slope
$-t$ satisfying $t>0$, uniformly small in (49).
For fixed compact pins take a subsequence with
converging $t$ and use the same notation for its limit.
Let
$$
                 e=(1,-t)/N,\qquad n=(t,1)/N,\qquad
                 N=\sqrt{1+t^2}.
$$
The exact directions stabilize by N §4. We show that
**no limiting connection to an exact mark on one
aligned assignment can have positive plane diameter**
if the wedge is sufficiently small.

Suppose such a connection exists. Its stabilized
assignment is mixed. A fan gives equal diagonal
lengths, whereas $ZT$ stays long and $XY$ is small.
The $T$ support cannot be vertical, since a line
of an aligned mixed assignment is parallel to $e$
or $n$. Thus (50) applies. Every line of these two
directions through $P$ is excluded by §39, by taking
the wedge sufficiently small since $t\ne0$ and tends
uniformly to zero. Consequently $X,Y$ form the zero
pair and $Z,T$ occupy an irreducible level.

At the exact member of the connection write
$$
           X=P+H n-Qe,\quad Y=P+H n+Qe,\quad Z=P+2H n
$$
with $H,Q>0$. The $X,Y$ line of direction $e$ contains
one slot at the frame origin. The other line of
this pair is perpendicular to $e$. The $Y$ slot
cannot move on the line of direction $e$. Indeed,
at this member
$$
          t=\frac{x+q}{2B+u+v}<\frac{q}{B+v} .
$$
The equality follows from reflection with $T=P$
and the strict inequality from $x<q$ and $v<u$.
The terminal bound from $L_B$ reads
$$
        s(v_2)^2-s(v_1)^2\ge
          (v_2-v_1)(v_1+v_2-2B),\qquad v_2>v_1 .            \tag{51}
$$
Even a one-sided $Y$ interval on the proposed line
at that position would have $s'(v)=-1/t$, contrary
to (51). Since $Y$ moves, the frame origin is
therefore $Y$ at the exact member.

In the frame $(e,n)$ with this origin, the level
through $T=P$ is a level of $\xi^2-\eta^2$. Its
normal at $P$, ignoring a factor of two, is
$$
                           -Qe+Hn=X-P .
$$
This tends uniformly to $(0,B)$ in shrinking wedges.
By the angle rule and (50) it must be exactly
vertical. Thus $x=0$ at this member. In the
original horizontal and vertical directions based
at $P$ the coefficient of the quadratic term of
that level, as a graph over the horizontal, is
$$
                 -\frac{1-t^2}{2(1+t^2)(B+u)} .
$$
It tends uniformly to $-1/(2B)$, but is strictly
greater than that value since $u>0$. This contradicts
the second-order rule of §39 at $P$, proving the
assertion.

By the last assertion after the interpolation lemma
in N §3, every member of the limiting link is
therefore a limit of exact-direction members.
In particular every member satisfies (49) with
$\theta=-t$.

## 42. The exact line in the wedge comparison

In the situation of §41, in any remaining network
limit **all the $XY$ pairs use one line**. Write
$$
         \nu=u+t x=v+tq,\qquad \mu=T_x-t T_u=Z_x-t Z_u
$$
for the two line coordinates at the exact direction,
using the appropriate $t$ at each stage. We must
prove $\nu$ constant.

Suppose it varies. In G alternative 2 there is just
one axis. An $XY$ axis already gives the assertion
for all exact marks. For a $ZT$ axis use a nontrivial
length interval on that axis. Here, as in G §§5–6
and N §5, the axis of an unmarked length interval
is the line of the moving pair. Without a nontrivial
length interval we have G alternative 1. Since the
axis is tilted from the vertical, its moving $T$
positions must tend to $P$ by vertical purity.
So the limiting axis is the line
$$
                           \ell=P+\mathbb R n .
$$
At the exact direction all $ZT$ pairs in this case
use that line in the limit. The approaching axes
carry $K$ points arbitrarily near $P$, other than $P$.

In G alternative 3, a $ZT$ axis requires a gate at
$T$ since $Z$ is genuine. This is a gate on a listed
line, and as in §40 all such gates must approach $P$
without equalling $P$. Indeed $t$ stays separated from
zero on the compact test. Thus all these axes tend
to $\ell$. The $XY$ axes may be numerous. We use
the following version of the two-mesh argument of
N §5 to deal with them.

First keep the $XY$ stages fixed and take the $T$
mesh fine, using the exact-direction interpolation
of N §3 at each stage. The $\nu$ range of the
interpolation is the interval between the extremes
on the exact marks. Outside a finite list of
$\nu$ values in the intermediate limit, every level
in this interval has a tuple approached on $ZT$
axes. Indeed the number of $XY$ lines is bounded
by the finite gate lists at the fixed stages, and
we take limits of their coordinates. The same
assertion holds at the remaining values by closure
whenever the interval has positive length, taking
the approximating levels tending to the desired
one. Then send the $XY$ stages fine. The nontrivial
final range of $\nu$ is preserved since the extremes
are obtained on the marks and §41 applies. At
every level in this interval we obtain a tuple
at the exact direction approached on $ZT$ axes.
In these arguments take subsequences at each limit,
including for the alternatives of G and the angles.
The small nonzero slope bounds hold uniformly for
late meshes on the compact test by (49).

Consequently in either case we have an interval
of levels $\nu$ with tuples at the exact direction
and $Z,T$ on $\ell$, approached on axes as above.
Here $T=P$ by the vertical projection and $t\ne0$.
Although the interpolation preserves only the
individual slot projections, we have
$$
   |X-P|^2=|Y-P|^2,\qquad
   R(v)=v+(s(v)^2+v^2)/(2B)
$$
with $R$ strictly increasing by (51). Since the
pin is in the open wedge we get $v<u$ and $q>|x|$.
Thus still
$$
                       t<q/(B+v).
$$
The coordinate $\nu=v+t s(v)$ strictly orders the
qualifying $v$. Indeed for $v_2>v_1$ with $s(v_2)<s(v_1)$
use (51) and
$s(v_i)>t(B+v_i)$ to obtain
$$
 t(s(v_1)-s(v_2))
   \le (v_2-v_1)\frac{2B-v_1-v_2}{2B+v_1+v_2}.
$$
This also gives a Lipschitz inverse on the compact
test, since $v$ stays away from zero by positivity
and the wedge condition. Take the compact set of
tuples given by the corresponding closed limits.
Thus in coordinates along $e,n$ based at $P$, an
entire nontrivial interval of $r=(B+\nu)/N$ gives
$$
      X=(-Q(r),r),\quad Y=(Q(r),r),\quad
              Z=(0,2r),\quad T=(0,0),                         \tag{52}
$$
where $Q>0$ is Lipschitz. Indeed $Y$ is on the
terminal graph and $s^2$ is Lipschitz at positive
width bounded away from zero. The $Y$ interval
is traversed on $f$ by continuity of the inverse
and the terminal graph property.

Take a smaller interval of $r$ so that $Z$ is
inside a genuine pure line interval on $\ell$.
Such intervals exist by C Theorem 5. The approaching
$ZT$ axes are **exactly** $\ell$ for late stages
along a diagonal subsequence approaching such a
tuple. The directions stabilize by N §4, and the
approaching $Z$ is in $K$ in the pure line patch.
This gives $K$ points on $\ell$ arbitrarily close
to $P$ on one punctured ray by the gate or length
interval property above. Since the angle with the
vertical is small and nonzero, §39 gives arbitrarily
local genuine strict crossings of $\ell$ in the
sector of that ray, away from $P$.

### A direct comparison at the paired interval

Write $F(r)=Q(r)^2-r^2$. If $F$ is nonconstant on
the smaller interval choose an inner $r$ with
$F'(r)\ne0$, possible on a set of positive measure
by Lipschitz continuity. Otherwise use any inner $r$.
In either case avoid the countable exceptional times
of W §7 on the $Y$ passage.

Fix $X$ in (52) and take a sufficiently local genuine
crossing $T=(a,w)$ as just proved. Its $w$ has one
strict sign and its extreme ends have $a$ of opposite
strict signs. At a test position $Y'=(b,r')$ in these
rotated coordinates, with $Z'$ vertical, the equations
reduce to
$$
        a=b-Q(r),\quad Z'_y=r+r'-w,\quad
        b^2-(r')^2-F(r)+2w(r'-r)=0.
$$
Use the genuine vertical about $2r$. For $Y'$ take
an arbitrarily small genuine passage with the prescribed
ends on (52) on either side of $r$, by W §7. The
horizontal equation is bracketed in $T$ by taking
this passage small after $T$, and the vertical
one is bracketed in $Z'$. The last equation at
the two ends of $Y'$ has opposite strict signs
uniformly in $w$, by the derivative choice and
smallness of $T$, or by $w\ne0$ in the constant
case. Thus the degree is odd by the three pairs
of faces. The substitution of the last test only
uses the midpoint equations, as in §37. Area is
bounded away from zero on these small windows,
contrary to collapse. This proves the exact-line
assertion.

## 43. Two extra entrances and the end of the strict upper case

**Theorem.** In the situation of §§36–37 suppose
both $-B,-D$ are interior to their respective vertical
traversals on $f$. Neither crossing needs to be
genuine. Then the two additional times required in
§36 are impossible. In particular this excludes the
remaining configuration of §§17–19 whenever $h>1$.

We first prove the gap statement needed here.
In a sufficiently small wedge,

* no open wedge interval starts at $U$, and
* every gap with different end heights is a straight
  interval from one terminal arm to the other. Both
  arms are straight on the whole intervening height
  interval. The endpoint with **smaller** width is
  on the positive arm, using the choice of side
  in §40.

Use the $B$ comparison on compact inner pin ranges
exhausting the gap. For the assertion starting at
$U$ it suffices to use a short interval with just
that endpoint on the boundary. Choose a subsequence
of the same type. For single assignments the supports
stabilize on passing to a subsequence, as in §38,
since there is a positive member over a fixed inner
pin and a nonconstant pin image. Thus the full
pin interval lies on one support. For networks
§§41–42 give one line through the entire pin image,
since each sufficiently large inner range includes
the same two different pin positions. In all cases
take endpoint witnesses by compactness: they have
$v\le u$, $q\ge |x|$ and satisfy (46). On a network
they also satisfy
$$
                    t=(x+q)/(2z-u-v),                          \tag{53}
$$
by continuity. Each pin interval in the argument
on one support is traversed injectively by N §2.

### The single assignments

If $T$ is assigned the vertical, the possibilities
for $X$ are a vertical or $L_z=\mathrm{constant}$
with $z$ near $B$, exactly as in §37. The latter
cannot start at $U$, and for different end heights
it is excluded by the $D$ comparison of §38.
For a vertical, $Y$ also stays on a vertical.
At an end at $U$, $v\to0$ gives $q=0$ throughout,
impossible. If the gap has different heights,
write $u_1<u_2$ for them. Repeat the $B$ comparison
with $v\in[u_1,u_2]$, since $L_z(X)$ strictly
increases with $u$ there and agrees with $L_z(Y)$
at the ends for $v=u_i$. No network can give a
vertical $X$. In the same vertical assignment
case we now have $q=|x|$ at the first end since
$v=u_1$, hence throughout, impossible. Any other
single assignment will be treated next.

If $T$ is not assigned the vertical, $T=P$ by
§40 and all members satisfy $|Y-P|=|X-P|$.
At each endpoint with $|x|=s(u)$ this forces
$v=u$ by the strict increase of $R$ in §42.
Thus the terminal graph includes the part of
the assigned $Y$ support between the corresponding
heights.

At an end at $U$, both $X,Y$ start there. Distinct
parallel lines are impossible. On one nonlinear
conic they have to issue on different sides or
repeat an interval. As both have positive height,
the tangent is horizontal. Now $X$ and the
reflection of $Y$ are distinct analytic germs
on the same side with the same nonzero quadratic
coefficient. This is excluded by C §9a, the test
of two close coefficients. Finally at perpendicular
lines let the initial $Y$ ray have angle $\alpha$
to the horizontal, $0<\alpha<\pi/2$. Then $X$
has angle $\alpha+\pi/2$ and the wedge condition
gives $\alpha<\pi/4$. The three rays of $Y,X$
and reflected $Y$ are in an open semicircle with
different successive gaps, again impossible by
C §9a.

Now let $0<u_1<u_2$. On one nonlinear conic
$X,Y$ cannot meet at a positive-abscissa endpoint.
Indeed the squared distance to $P$ is a local
coordinate on this conic at that endpoint. By
(51) its increases along the $Y$ arc are bounded
below by a positive constant times height increases
and hence by a positive constant times chord lengths,
since $s$ is Lipschitz near that positive height.
This gives a nonzero tangential derivative, including
at a one-sided end. Equal distances would therefore
force coincidence of $X,Y$ nearby. If both endpoints
of $X$ instead have negative abscissas, the conic
contains $(\pm s(u_i),u_i)$ for both $i$. Subtracting
the two equations at each height eliminates both
the mixed coefficient and the linear coefficient
in abscissa. Hence the squared width is determined
by the height, contradicting the strict wedge
between the endpoints. Here a vanishing coefficient
of the squared abscissa would not give an irreducible
conic, since the quadratic part is traceless.

For lines, endpoints on the same side would identify
the two intervals up to reflection, again impossible.
Endpoints on opposite sides give an intersection at
the positive endpoint, so the two lines are perpendicular.
If $r$ is the positive abscissa and $-w$ the negative
one, perpendicularity yields
$$
                     w^2-r^2=(u_2-u_1)^2>0.
$$
These are precisely the exceptional intervals
in the gap assertion.

### Networks

We have a line of slope $-t<0$ throughout the pin.
At an end at $U$, (53) forces $t=0$, impossible.
For $0<u_1<u_2$, write $x_i$ for the two signed
abscissas. If $x_2>0$, also $x_1>x_2$ and the
$D$ comparison of §38 applies on the decreasing
graph. In that proof the only properties needed
after reaching the graph are small negative slope
and the strict end signs, both automatic here.

Suppose $x_2<0$. In each large inner comparison
the $Y$ point is stationary. Indeed at a negative
pin we have $q\ge(2B-o(1))t$ by (53), with the
error uniformly small by first reducing the departure
window, then the wedge. On the line of slope $-t$
this contradicts (51) for any nonconstant connected
$Y$ interval at this position. Thus, subtracting
(53) at two pins with that same $Y$, and passing
to the endpoints, gives
$$
            (1/t-t)(x_1-x_2)\le 4\epsilon .
$$
Consequently $x_1\le 6\epsilon t$ for small $t$.
On the whole pin interval $L_z(X)$ now increases
strictly with $u$ for every $z$ in the window,
since its derivative is $1-u/z-x/(tz)$. Repeat
the $B$ comparison with $v\in[u_1,u_2]$.
Single assignments have already been treated.
For a network the line slope must still be $-t$.
But at the lower end $v=u_1$, $q=|x_1|$ gives
$$
                  t=\frac{x_1+|x_1|}{2z-2u_1},
$$
impossible by $x_1\le6\epsilon t$ for sufficiently
small $\epsilon$. This proves the gap assertion.

### The two times

As in the last part of §37, take two time intervals
from $U$ to interior wedge positions, one for each
additional time in §36. These intervals are disjoint
in time, stay in the closed wedge, and have compact
nowhere dense sets of contact heights with the two
arms. Both must have a positive contact height, by
the exclusion of an open interval starting at $U$.
Choose a positive height below both such heights
and missing the two contact sets. On each passage
there is a gap whose two end heights lie strictly
on opposite sides of this height, by the closed-set
argument of §37.

Their open height intervals intersect. Neither
interval can contain an endpoint height of the
other, because the two terminal arms there would
be interiors of straight traversals and the other
gap would give a repeated visit, contrary to S.
Hence the intervals are identical. The smaller-width
and larger-width ends are on specified sides by
the gap assertion. The two gaps therefore traverse
the same straight interval, again impossible by S.
This proves the theorem.

## 44. The upper endpoint when the track crosses height two

Suppose $h=1$ and $c_0<2$. Again $p\le q<0$.
The exclusion still holds, using the two actual
downward diagonal rays at $O$ from §36. Take the
$B$ comparison of §37 with **the anchor replaced
by $1$**, so in coordinates based at $U$ the two
departures are
$$
                   Z=(\pm r,1+r),\qquad r>0 .
$$
Use genuine passages on either punctured ray and
W at the vertical target $(0,-1)$, which is interior
by $c_0<2<d_0$. The bracketing rule for a positive
anchor applies in the whole sufficiently small open
wedge. At an inner compact pin range the horizontal
output at $v=u$ is bounded strictly away from zero
in the signed direction, so the ray can be shortened
at zero. Equivalently shorten after checking all
homotopies in §37, since a zero output requires
$q=|x|$, excluded there.

As in §40 the slopes of $XY$ are uniformly small
and nonzero. The two departure choices give opposite
strict signs. On any limiting assignment with a
vertical $T$ support, a moving $Z$ would have to
be horizontal or vertical. Nor can $Z$ be stationary
on a first-limit principal part, by G §5 since
it is genuine. Thus there are no such assignments,
including a limit in which $Z$ is stationary:
a movement of any size fixes its oblique support
at the first limit. On a limiting assignment with
other $T$ support, $T=P=(0,-1)$ by §40 and $Z$
moves on the oblique ray.

In a network, no moving assignment is possible
because the oblique $Z$ line cannot be aligned
with the small nonzero slope, even modulo
$45^\circ$. At the exact direction, a $ZT$ axis
in G alternative 3 carries a gate in $T$ as well
as a $Z$ position. The argument of §42 excludes
a varying $\nu$ directly: over all but finitely
many intermediate levels a limiting $ZT$ line
would have a nontrivial projected segment by
N §5, impossible for vertical $T$ and oblique
$Z$. A $ZT$ length interval in G alternative 2
is impossible for the same oblique $Z$ reason.
Thus $X$ lies on one line with the signed small
slope prescribed by the departure side.

For the single-assignment issue use both comparisons
on the **same compact pin interval** in the open
wedge. If either gives a network then $X$ is on a
line of small nonzero slope. The other network
slope has the wrong sign. Also in the other
comparison a principal assignment containing the
oblique $Z$ interval has $XY$ either on parallel
oblique lines or on a nonlinear conic: a fan is
excluded by the unequal lengths. Thus both comparisons
must give principal assignments with $T=P$.
Parallel assignments give different slopes for $X$
on the two sides, impossible. Mixed assignments
have $Z,T$ on perpendicular lines. The origin is
then determined by the oblique $Z$ line and the
perpendicular through $P$. For the two signs the
origins have opposite nonzero abscissas, hence
the two assigned irreducible conics for $X$ have
different centers. They cannot share an interval.
Nor can such a conic share one with a line. This
excludes every pin interval in the open wedge,
in contradiction with §36.

## 45. A conic cap and an axial gap

Use the one-cap notation of [O §§3,20](attachments.md).
In the original coordinates write
$$
      L(x)=\sqrt{r^2+x^2},\qquad T(x)=(x,L(x)),\quad r>0,
      \qquad F=(0,r).
$$
The two reflected copies $(\pm X,Y)$ start at $F$ on the
cap, travel to $(\pm t,s)$ with $0<t$, $s=L(t)$, then run
to the two different visits at $(0,U)$, staying at positive
width up to this end. The left copy is unbroken. Only the
right copy has a change of visit, at $T(t)$. The two initial
legs at $F$ belong to one actual traversal there. In particular
there is a genuine traversal through $F$ by the stabilized
cap assignment, as in O §20. We use $U$ for the ordinate
or the position as appropriate.

Suppose two axial intervals on the walk have ranges
$I=[a,b]$, $J=[c,d]$, with $b<r<c$, allowing singletons.
On the whole passage
$$
              2Y-r\notin(a,b)\cup(c,d).                         \tag{45}
$$
For nontrivial $I,J$ this gives
$$
                 b<(r+b)/2\le Y\le(r+c)/2<c .
$$
In fact any incursion into the forbidden set gives a
small open time interval with $Y\ne r$ and $2Y-r$ in the
interior of one genuine vertical crossing. Here we remove
the finitely many divisions of C Theorem 5, using continuity
from $Y=r$. Avoid also the change of visit. Choose a smaller
subarc of one copy on a genuine Lipschitz graph by W.
Use the right coordinates for this graph, reflecting the
entire test if necessary. For a fixed pin $(-x,y)$ on its
reflected copy use $(v,z)$ on the graph. The other two slots
are on the genuine crossings through $F$ and on the vertical.
Midpoint eliminates them as
$$
                T(v-x),\qquad (0,y+z-L(v-x)).
$$
The remaining scalar is
$$
   J_r(v,z)-J_r(x,y)+2(L(v-x)-r)(z-y),\qquad
                 J_r(x,y)=x^2-(y-r)^2 .
$$
It cannot change sign locally through the given graph
parameter. Indeed both diagonals at equality have positive
length since $x>0$ and $y\ne r$. The eliminations have
slack and opposite signs give odd degree on three genuine
passages with fixed pin, using their graph coordinates and
trimming with bracketing ends as in G §2.

Thus $J_r$ has zero derivative almost everywhere on the
Lipschitz parametrization: the last term is cubic in the
parameter difference. Hence it is constant. On this level
both coordinates are strictly monotone after shrinking
because $x>0$, $y\ne r$. The cubic term itself now changes
sign, impossible. This proves (45).

Here is another useful gap. If the initial legs follow $T$
to some width $k>t$, with genuine crossings locally at every
punctured position apart from the split, then
$$
                       U\notin(r,2L(k)-r).                     \tag{46}
$$
Indeed at such an ordinate a three-contact test uses
$T(\pm x),F$ with $2L(x)=r+U$ and $0<x<k$. For a fourth
point fixed at $U$ the test in these three parameters
is nonsingular. With signed contacts $T(v),T(-w)$ the
third contact is $T(v-w)$ by horizontal midpoint. Vertical
midpoint determines the sum to first order while the
perpendicularity residual after midpoint is
$2L(v-w)(L(v)-L(w))$ up to sign.

Near $U$ the implicit solutions persist, so every point
of $K$ near $U$ must have one of the three contacts at the
split. This forces $x=t$. Moreover the contact at $T(t)$
is then fixed throughout. The locus of such plane points
is a regular analytic arc: fixing this contact in the three
contacts, the remaining distance equation solves simply
for the middle contact near $F$, and the resulting plane
point varies regularly, also by the nonsingular pin test.
Indeed for the equal distances from $T(u)$ to $T(t),T(-w)$
the derivative of the squared difference in $u$ at $(0,t)$
is $-4t$. The map from the equal-distance surface to the
fourth point is locally invertible by the test. A walk with
two distinct visits at $U$ cannot be locally confined to
this one arc, by no pauses and nonrepetition of subarcs.

## 46. A split inside a continued conic in a strict strip

**Theorem.** In §45 suppose the two initial legs follow
$T$ strictly past $t$, to some $k>t$, with locally genuine
conic crossings on the legs apart from the split. This
holds up to the mark $k_0>t$ of O §20. Suppose $r<U$ and
$$
                         r<Y<U
$$
except at the ends. Use also the end hypothesis of
the strip test[†](#ref-strip-mirror) near $U$, automatic
for two vertical tracks supporting the matched heights
near $U$ as in §6 there. This configuration is impossible.
No monotonicity or simplicity in the strip is assumed.

Use H for the height test[†](#ref-height-lens), R for
the strip test[†](#ref-strip-mirror) and D for
the diagonal test[†](#ref-diagonal-passage). Work with the
formal continuous positions on the whole passage, including
the change of visit, and with the variables, orientation,
end cuts and orders from H §§1–2 and R §1. The four slots
are $A,B,P,C$ at times $\alpha,\beta,i,j$, on the left,
right, right and left copies respectively. The order
constraints are $\alpha\le j,\ \beta\le i$. Write $\theta$
for the angle of $P-A$ with the positive horizontal.
There is clearance from both degeneracies and order equalities
by H §1. Write $z$ for the parameter of width $t$ on the cap.

Use the prescribed exterior signs of H (2), positive at
$\alpha=0,\ i=1,\ j=t_0,\ \beta=t_1$, negative at their
reflections. On the exterior boundary roots these are the
signs of $\theta-45^\circ$ except for the possible equality
at the upper inner records of R §1. Indeed the lower inner
records have no roots by increasing cap width, and R's
angle equality at an outer end is impossible since there
is no initial horizontal. Choose the upper inner record
sufficiently late that all roots there are as close as
desired to the fourfold terminal position. By R §2 adjoining
**any** continuous scalar with these exterior signs gives
odd degree on the full formal domain. The odd extension
used in computing the degree need not be used inside the
domain, by straight homotopy on the boundary.

We divide this domain so that every nonzero contribution
can be computed on actual passages. A reflected box is as
good as the original, since we use degree modulo two.
There are two issues in the division: how to assign signs
at new faces, and how to avoid a simultaneous change of
visit in both orientations.

### Exact conic windows

Use a cut time $u>z$ strictly inside the continued conic.
Choose the two corresponding contacts in free conic patches
generic for the one-gate assertion of G, in both orientations.
Indeed after reflection the residual choices on both copies
are available simultaneously. We can choose these cuts on
a common dense family by W and C Theorems 4–6. As in
D §3, every connected compact set of ideal roots on a
single such face, even without passage to a family on the
approximations, has the following property. If the opposite
position varies, there is a nonconstant subcontinuum on a
principal assignment with the marked slot on its prescribed
conic. In that case its opposite is also on that conic.
The extraction applies on formal subboxes too: a moving
time can first be localized to an ordinary open subinterval
without the change of visit, just as in O §6. A stationary
slot needs only its position.

At late stages we use exact conic windows on compact
subintervals of the two cap legs short of $k$, excluding
the actual split on the right. Use finite chains with
generic nonlinear conic joins as in O §22. They can be
inserted into a W slot between two free conic joins chosen
on either side of an interior test interval. Trim at
levels bracketing the inserted part. At $F$ the exact
neighborhood comes from the genuine through traversal.
Take the joins with the residual choices of G among the
other gates.

We use repeatedly the following local observation. Where
two adjacent slot times stay inside these exact conic
windows, **no nonconstant link can start**, in the unbroken
orientation. Indeed in one-gate principal motion each
slot on that exact conic would have to use it, whether
moving or held at a generic nonlinear gate. Adjacent
supports cannot both be this conic. In one-gate mirror
motion a moving axis slot on this conic is impossible.
If both axis positions are fixed the other pair lie on
one line, impossible as well. Otherwise one axis position
is fixed on the conic, the opposite moves along the axis,
and the adjacent pair moves in reflection. This requires
the fixed position to gate on a listed line, excluded by
the nonlinear gate choice. These checks include the tangent
part of G §5. Apply the finite closed gate cover to small
nonconstant connected parts at late stages, taking them
up to a small sphere by boundary bumping.

### The faces at $u$

Cut the formal domain at $\alpha=u$ and $\beta=u$.
Three of the four resulting regions are immediately
available on actual passages, since if $\beta\ge u$ then
$i\ge u$, and if $\alpha\ge u$ then $j\ge u$ and we can
reflect. We keep the original labels and angles in either
case. Write $M$ for the union of the two new faces in
the ideal root space. The inner upper records have no
roots there by the choice near the upper end.

There is a continuous choice of signs on $M$ with the
following properties.

1. It agrees with the exterior signs where prescribed.
2. It agrees with the sign of $\theta-45^\circ$ away
   from a small angular band around $45^\circ$.
3. In the three available regions no link joins contrary
   signs among these and the exterior signs.

Here and below a link uses the convention of H §2 with the
small extensions and chosen off-support terminations at
the exterior faces, then shrinking them to zero. Leave
the new faces at $u$ unchanged.

To construct the signs, choose the closed band narrow
enough to avoid the exterior angles on $M$. Also require
that neither opposite pair on $T$ can occur in it. This
uses the strict slope bound below one of the positive
branch of $T$ in the compact box and positivity of all
heights. Write $M_0$ for $M$ restricted to this band.
Every component of $M_0$ has constant angle. Indeed on a
single face a moving opposite is impossible by the
extraction of D §3 above. With the opposite fixed the angle
is fixed. Any component in this face meeting the other
face is a point: the other two positions could only slide
along the bisector, and near the common mark one lies on
a nonlinear conic. The times are constant as well since
no time interval is a pause. Accordingly the component
quotients of the two faces in the band can be glued at
the common representatives. This is a compact Hausdorff
quotient by the closed equivalence relation consisting of
the two component relations. It is zero-dimensional by
the finite closed union theorem, proving the assertion.

We detail the control on links needed to use that
quotient. First, on one principal assignment meeting the
mark $A$ at $\alpha=u$, the positions $A,P$ are on
$T$, so the angle is strictly below the band. At the
mark $B$ the angle is strictly above. This applies even
for a stationary mark: locally at late stages in its
free patch a nonconstant one-gate part requires that
conic, including when the position gates. For a network
write $\phi$ for its limiting common angle. If a witness
in $M$ differs in angle from $\phi$, then N §3 connects
it to that angle on one attached assignment. The same
argument gives the conic in the corresponding pair.
Consequently both angles are on the same strict side
outside the band. In particular any witness in $M_0$
has angle exactly $\phi$.

Except for finitely many $\phi$ in the band, any such link
meeting $M_0$ has all its marked witnesses in **one face
component** there and meets no exterior face. This is D §4,
with the following direct verification for the conic. Work
in a short fixed free patch of the marked time. All
nonconstant motions confined to the patch are in the
common direction at late stages. Indeed a principal motion
off that direction in a network would require an attached
assignment using $T$, with horizontal or vertical common
direction. The perpendicular bisector of the marked pair
is fixed on connected parts confined to the patch, as
in D §4. For example if its line coordinate varied at a
fixed stage, cross a band of line coordinates avoiding the
finitely many projections of gates in the other pair.
A gate in the marked pair fixes its own diagonal line, so
the marked position has finitely many possibilities by
intersection with $T$. On this connected part it is
therefore fixed. For its opposite to move along that
diagonal the marked position would have to gate on a
listed line, impossible. This uses the finite gate cover
and G exactly as in D §4.

If the marked slot leaves a smaller fixed window, a
connected part at late stages covers a fixed subarc on
one side of the mark with fixed bisector. In the limit
the projection of this nonlinear subarc on the bisector
has length bounded below uniformly in its direction.
Thus one adjacent slot moves a definite distance on
that line. Only finitely many such lines occur by
uniform continuity on the four passage intervals: any
time interval of that diameter contains an interval of
a fixed finite mesh, and the latter does not give a
pause. Add their directions and perpendiculars to the
exceptional list.

Otherwise the bisector stays fixed throughout, and the
opposite point is the reflection of the marked point on
its small window. Two witnesses on the same face have
the same opposite position and time by injectivity on
the reflected arc, since a return would repeat an
interval on a simple arc. The remaining positions
interpolate on the common line within their own time
projections, lifting by injectivity there and preserving
the orders since equality would give coincident adjacent
positions. This gives the face component assertion.
To see why there is no other mark, the adjacent mark
at the other cut would have both times in exact conic
windows, excluded above. There is no exterior mark either.
The outer angles cannot belong to the band, taken small
enough using the strict margins on all outer faces. At
the upper inner records all positions are near $U$,
away from the chosen patch.

Assign signs as follows. On the exceptional angles in
the band except $45^\circ$ prescribe the usual strict
angle signs and at $45^\circ$ prescribe one common sign.
Do the same with the usual signs at the two band edges.
These are disjoint compact prescriptions on the
zero-dimensional quotient just constructed, so clopen
separation gives the signs on the whole band. Use the
ordinary angle signs outside it. The sign at $45^\circ$
need not change under reflection: this is an **interior**
cut of the degree computation.

Here are the remaining checks for property 3. They also
explain why the use of exterior faces at the actual ends
causes no new terminal assumption. For an outer mark at
$F$ on a single assignment with the marked slot moving,
that slot would follow $T$, so the opposite would be
on $T$ too. At $A=F$ the angle is strictly above
$45^\circ$, incompatible with the chord. At $B=F$ use
the reflection. At $U$, R §3 applies without change:
the actual through support at a moving mark in such
a family would have to be a conic with vertical tangent,
excluded there by the reflected germ and strict angle.
At an upper inner mark use the same record rule as R §3.

In a single-assignment link carrying contrary signs, a
witness in $M$ thus forces a strict angle on one side
for every witness, impossible. If both marks are exterior,
the two marked slots move: otherwise that time stays on
the same marked face throughout. So only the inner marks
remain and they force centers on opposite sides of the
axis by R §3. In a network, an exterior sign opposite to
the strict sign of $\phi-45^\circ$ is impossible by R §4:
reach the common angle from the mark on a single assigned
part, making the marked slot move since its face has all
angles on the prescribed weak side. The inner record
obstruction there uses only the local record and the
order of the slot on the other passage, unchanged here.
For $\phi=45^\circ$ the same reasoning excludes strict
outer faces. An upper inner equality face cannot link to
a contrary sign by R §5. Indeed to do so the slot leaves
a fixed neighborhood of that face, since the contrary
marks avoid it. Thus the proof of R §5 using an inner
interval of its plateau applies exactly there, with
local times in the terminal window. Finally for $\phi$
inside the band, a link from $M$ is either in the face
component case above, or has the prescribed common sign
on its representatives in $M$. For $\phi$ outside, the
representatives have its strict angle sign. These facts
prove property 3 in all three regions.

### The part with two lower conic contacts

It remains to divide the region $\alpha,\beta\le u$.
Subdivide all four coordinates at two times very close
to $z$, one on each side, inside the continued conic.
Choose all cut values generic in free conic patches
as above. The resulting cells are available in one
orientation unless both a left and a right slot can
visit the small central time interval. In every available
cell there is no nonconstant link by the observation
about adjacent conic slots, since both lower slots use
exact conic windows in the chosen orientation.

The only limits of roots in unavailable cells as the
two cuts approach $z$ are of these types.

* At $\alpha=\beta=z$ no exterior face occurs. Indeed
  $P,C$ would have equal heights and a width sum $2t$,
  impossible if one is at the terminal position, since
  the other would also be there. The inner records
  are disjoint by time order and the cut choices.
* At $\alpha=i=z$ or $\beta=j=z$ the angle is respectively
  $0^\circ$ or $90^\circ$. Such exterior incidences have
  only the corresponding strict angle sign.
* The case $i=j=z$ puts all four points on the same
  branch of $T$, impossible. At the common midpoint
  both diagonal differences would be orthogonal to the
  same nonzero gradient of $x^2-y^2$.

These compact sets are disjoint since otherwise two
adjacent slots coincide. The sets also avoid the faces
at $u$: in the opposite-pair cases the other diagonal
is vertical, requiring the other lower slot on the axis.
Use disjoint compact neighborhoods in root space with
these same separations. For sufficiently close cuts all
roots of the unavailable cells lie in their interiors.
Assign a constant sign to each neighborhood on those
cells, including their boundaries, consistent with any
exterior signs. By continuity a scalar with these values
has no zeros on the constrained roots there.

Finally the ideal roots on each new internal subdivision
face are zero-dimensional. Indeed one fixed generic
conic position gives the extraction above if its opposite
moves. This is impossible since both lower slots are on
$T$. To spell out the support check, in the principal
motion supplied by extraction the marked slot is fixed
on its prescribed conic and the other three slots move,
so two adjacent slots cannot be on $T$. If the opposite
stays fixed the other two must slide along a line, again
impossible since at least one lies on $T$. Thus the
finite closed union of the internal subdivision faces'
root sets is zero-dimensional. Extend all existing sign
prescriptions to it by clopen separation. On its overlap
with $M$ keep the signs already chosen.

Extend the resulting signs continuously as a real scalar
to the full domain, prescribing also the values on the
unavailable cells' roots as above. Every internal cut
is clear of four-equation zeros. By additivity, at least
one available cell has odd degree. Use the indicated
actual orientation on it, and make the exterior extensions
as in R §2, with their accuracies and terminations. The
degree and boundary signs persist by compact clearance,
including on the extended cuts. Hence N §§1–2 force a
link between the two signs. The two witnesses remain
distinct in the limit by disjointness of the closed sign
sets. This contradicts property 3 or the adjacent-conic
observation. The theorem follows. $\square$

## 47. Joining across the conic cut for a variation estimate

There is a more general way to use the division in §46.
We state the details for later use. Work in the same formal
box with the two orders. We may take the cap either at
the initial end or at the terminal end, reversing height and
the parametrization together. Use the actual unscaled
coordinates of §44 when discussing $T$. Require all heights
**in those coordinates** to be positive. Assume the end cuts
and exterior signs give the clearances and odd formal degree
used there. For the part with two conic positions assume the
roots at simultaneous changes of visit can be partitioned
into two compact sets with the required exterior signs.
For the terminal cap use the cuts $i=u,\ j=u$ near that end
and the terminal region $i,j\ge u$, in place of the initial
ones. In this region an adjacent pair is again on $T$.

Use any one specified fine pair on the formal domain,
taking the correspondingly exchanged mesh order in reflected
tests. The conclusion below holds provided each ordinary link
between contrary exterior marks is either excluded or already
gives the conclusion. No geometric meaning is required of the
exterior signs. As in §46 the extension procedure must give
limiting roots on the unextended exterior faces. In the three
available regions use both actual and limiting witnesses,
retaining their face labels.

### The marked contacts

A mark at the new cut $u$ cannot have its opposite on the
same conic. Indeed the equality of $x^2-y^2$ in one opposite
pair gives equality of $xy$ in the other pair since the
midpoint has positive ordinate. But $xy$ has opposite weak
signs there, so both positions of the other pair are on the
axis. They would have to be the two tips. This prescribes
$2L(X(u))=r+U$, which we avoid in choosing $u$.
This argument works also if the other pair runs in the
reverse orientation. It applies to the cap tip itself
when marked and $U\ne r$.

Consequently on the entire union $M$ of cut faces every
component lies in one face and has its marked position and
opposite fixed. This follows as in §46 by D §3, now with
no angular restriction. The compact component quotient is
zero-dimensional. A component containing two different
witnesses simply joins them on the remaining bisector line.
Its center and angle are fixed.

For every nonconstant link with a witness on $M$ the fixed
stages must be networks and this witness occurs in the
limit of the **exact** common directions. Indeed in the
marked free conic patch no nonconstant principal part is
possible locally. This holds also for a gate there, by
genericity and the exclusion at its opposite. A member
missing the common direction at a late fixed stage would
yield such a part by boundary bumping in that open region
and G. Thus near this witness the common angle applies,
and its bisector is fixed on connected parts in the small
marked window, exactly as in §46.

Here is a finiteness refinement of D §4 important for the
variation estimate. **There is a finite set of centers**
containing the centers of all marked witnesses of links
meeting two different components of $M$. In fact a link
staying in the small window about any such mark would have
just one face component there by the fixed-bisector and
interpolation argument of §46. It cannot meet the other
cut since the two adjacent conic positions exclude motion.
If it leaves the window, one of the adjacent slots covers
a definite interval on the corresponding bisector. There
are only finitely many such lines as proved there. Project
the fixed cut point onto each of them to get the possible
centers. In particular the possible common angles for
these links form a finite list as well.

### The alternatives from degree

Fix the face conventions and the successive limits in
N, including the fine pair, throughout. For precision
one can use as links the full compact families of limits
obtained by allowing all subsequences at each limit.
For the graph argument take their closures with marked
witnesses retained, allowing constant limits. All assertions
just made apply to nonconstant limits in these closures by
diagonal selection. A constant link has only one tuple of
positions and times since the passages have no pauses.

In the component quotient of $M$ label a point positive
if some representative occurs on a link also meeting a
positive exterior witness. Include also representatives
already on that exterior face. Use the negative label
likewise. These are compact prescriptions, not necessarily
disjoint. Join two quotient points by an edge if a single
link between representatives exists. Each nonidentity edge
has both endpoints over the preceding finite list and at
one common angle.

If the labels admit separation by a clopen partition with
no edge crossing, use its signs on $M$. The last part of
§46 handles the subdivision of the remaining region with
two conic positions. Indeed the compact prescriptions at
simultaneous changes can be thickened there with the
exterior signs respected. These loci avoid $M$ by the
same coordinate checks (with orders reversed for a terminal
cap). The generic subdivision faces are zero-dimensional
as there. Degree now gives an ordinary link between
contrary exterior marks. Thus unless we already have the
desired conclusion, no such separation exists.

Take finite clopen partitions of the quotient with mesh
tending to zero. For each there is a finite chain of cells
from a positive label to a negative one, with successive
cells joined by actual edges. This is the elementary
reachable-set argument in a finite graph. Two representatives
whose classes are in the same cell can be joined with
vanishing errors by a single face component. More precisely
there is such a component at distance tending to zero from
each representative, uniformly as the mesh decreases. If
not, take convergent subsequences of two offending
representatives. They belong in the limit to a single
component, a contradiction.

If the chains use no edges along a subsequence, take limits
of their two labeled incidences. This gives two links, either
possibly constant, joined by one face component. Otherwise
pass to a subsequence with nonempty edge chains. All the
edges in each chain have **the same** angle for sufficiently
fine partitions. Indeed angle is continuous on the quotient,
the mesh tends to zero and the edge angles form a finite
list. Fix this angle along a subsequence. Take limits of
the two extreme labeled incidences, including their
corresponding links if used. They now have this angle
at the cut. Use these two limiting links at the two ends
of the respective finite chains instead of the original
extreme links. The errors in the preceding paragraph
still vanish: at each end also take a limit of its nearest
edge witness and use the common limiting face component.

Thus there is one angle $\phi$ for all the nonconstant
links used. At the marked faces all their incidences can
be taken in the limiting exact direction sets. There are
two extreme exterior witnesses, carrying opposite signs.
Whenever an extreme witness is not in the exact direction
limit, the connection of N §3 from it to that limit uses
one attached assignment in its cell. In applications we
check that the corresponding exterior mark is retained
at that direction. Constant links at the ends already
have the desired incidences.

### The intermediate continua

Suppose these exterior marks are retained. We give the
precise scope of the gluing. Use the exact-direction
intermediate continua as in §10, with the selected fine
pair. Their construction there works at any fixed angle:
in the verification concerning the zero pair use a frame
rotated to that angle. In particular a fan contributes
either an interval on the axis in the fine pair or two
moving intervals on the other lines through the origin.
In the mixed case a fine nonlinear support again determines
its center. The time argument uses only injectivity on a
single stabilized support and the absence of pauses.
All slot bounds are kept in the limit by the projection
property. One can also use the simpler construction in
the single-anchor test[†](#ref-one-anchor-lens) §2 if the
passages are simple. For a nonconstant link in a closure,
take the intermediate continua by diagonal selection.
The approximating network directions are eventually
exactly $\phi$ by N §4 applied to the resulting diagonal
sequence.

For each finite chain take one such intermediate continuum
for each nonconstant link, late enough for errors tending
uniformly to zero along the sequence of chains. In
particular approximate the indicated exact-direction
witnesses, retaining their times. Keep a constant link as
its one tuple. Adjoin the face components just found and
linear segments in positions and times filling the
vanishing jumps to them. This gives compact connected
sets $Q_n$. Their limits are continua of placements
at $\phi$, with both exterior witnesses and all the
required slot times on the formal passages. The order
conditions follow as in §10 by connectedness and
impossibility of adjacent coincidences. Each piece of
the interpolations has uniformly positive diagonal
lengths by N §3. On the face components the same is true
by compact clearance. Thus taking the number of pieces
unbounded is harmless.

Outside a shrinking neighborhood of **finitely many
center positions**, the $Q_n$ have exact angle $\phi$,
the fine pair is exactly on the given passages, and the
centers are on countably many coordinate lines parallel
to the diagonals. The only additions to the intermediate
continua are the components and small segments. All have
center near the finite list by the fixed-center property
of a component. In the no-edge case use the one center of
that component as the list. Uniform approximation of the
time positions holds everywhere. The conclusion is also
valid when a chain reduces just to a single face component.

In particular all the integral estimates of the
single-anchor test §3 remain valid. Use its $x,y$ for
the two center coordinates. On the two fine time
intervals use the functions giving $x$ from each time
through the actual passage and $\phi$. They agree with
the corresponding coordinate everywhere up to $o(1)$
and agree **exactly** outside the exceptional neighborhoods.
When selecting first visits along the upper time interval
use the function of that time. Outside a vanishing union
of short intervals about the finitely many exceptional
$x$ values every selected pair uses the exact equations
and the countable-line property. The lower time determines
$x$ on this set exactly, so the area-formula bound is
unchanged even for arbitrarily many glued pieces. The
same applies to the upper budget. Work first on compact
inner sweeps with strict coefficient bounds. The omitted
intervals cost $o(1)$ in the integral of the bounded
required lower bound, independent of the number of jumps.
No estimate on integrals of derivatives in the omitted
intervals is needed. Restricting to smaller continua by
the two time bounds works as before with the same
vanishing endpoint errors.

## 48. One monotone quadratic with the split

**Theorem.** In the setting of §45 with $U\ne r$, suppose
$Y>0$ everywhere and the continued conic hypothesis of
§46 holds. Then no $J_e=X^2-(Y-e)^2$ is monotone on the
whole formal passage. In particular $J_0$ cannot be monotone
on the entire matched portion from the split on, since it
is constant on the earlier cap.

Write L for the single-anchor test[†](#ref-one-anchor-lens).
Assume such monotonicity. Use L §1, in particular its
normalization with the end heights $0,d$, $0<d\le1$, and
$0\le J=X^2-Y^2+2Y\le 2d-d^2$. The normalizing change can
reverse the passage. The hypotheses of §47 concerning
positive heights refer to the original coordinates. The
formal passage in these new coordinates is simple by the
proof of L §1. Indeed a returning subinterval would be on
a conic level or line. An interval crossing the change of
visit is also injective on such a support. Near the change
it is already an injective conic interval, and on either
actual piece a reversal is impossible. The inner record
choices, exterior sign prescriptions and odd formal
degree of L §1 therefore apply. The inner cut near the cap
tip has no roots. Take the other inner cut sufficiently
near the opposite tip to keep its roots away from the
continued conic windows being used.

Check the simultaneous changes of visit for §47.
Opposite-pair coincidence of the two *times* with the
cap split time $z$ would give $2s=r+U$, excluded by
(46). At two adjacent changes in different orientations
we must have $\alpha=\beta=z$ or $i=j=z$. If this is the
pair farther from the cap end in time order, the two
other slots are on the same conic too, impossible as in
§46. With the initial cap and $\alpha=\beta=z$, the
upper outer faces are excluded by strict upper height
in L (1), as in §46.

For a terminal cap and $i=j=z$, write $w>0$ for the
rescaled width at $z$ and $v$ for the rescaled height.
The lower widths $x,2w-x$ have equal heights
$$
                  y=v-\sqrt{4w^2-(x-w)^2}.
$$
This follows by midpoint and the side length $2w$.
When one of the lower times is zero we have $v=\sqrt3 w$.
But as its width $x$ increases from zero the displayed
height starts with derivative $-1/\sqrt3$. Hence
$x^2-y^2+2y<0$ at all sufficiently small positive widths,
impossible. The two opposite exterior prescriptions are
thus separated by clopens within the simultaneous locus.
This proves the required partition in all cases.

Apply §47 with the meshes of L §2. The checks for an
ordinary link between opposite exterior signs in L §2
still hold. At the cap tip a moving marked slot on a
principal assignment would require the conic of the cap
in both opposite slots. That is impossible by the
product identity in §47. This replaces the ordinary
two-visit mark rule at precisely this end. At the other
tip and the interior records the mark and termination
arguments of L §2 use the same germs as before, and the
time order constraints are unchanged. A conic through
a whole middle projection still faces the original
vertical-tangent record obstruction. In particular an
ordinary link giving both signs cannot be on one principal
assignment. On a network the exterior marks are retained
at the exact direction by the proof of L §2, since in
an attachment to that direction the same mark rule
applies. A stationary marked slot keeps its time on this
simple passage. The retention argument is for each
individual mark and applies equally at the extreme
links of the chains in §47.

This gives the single-angle continuum of L §2 with both
signs, and the intermediate continua for one fine pair,
with at most the finite set of exceptional center
positions in §47. Reflect if necessary, exchanging the
fine pair as well, to arrange $\phi\le45^\circ$. The
exclusion $\phi=0$ in L §3 still applies by the exterior
marks. The variation estimates in L §3 hold by the last
paragraph of §47. The arguments in L §§4–9 use exactly
these estimates and the limiting connectedness, position
equations, time bounds and exterior marks. Thus they
give the same contradiction. $\square$

## 49. Ordinary ends at the split point of a cap

Use the [cap](attachments.md) §§3,20 in
its physical coordinates
$$
 T(x)=(x,\sqrt{r^2+x^2}),\qquad m=T(t)=(t,s),
 \qquad r,t>0.
$$
Its long pair at $m$ is $A=(2t,0),\,P=(0,2s)$, and
$[(0,0),A]\subset K$. Assume both punctured sides
of $T$ at $m$ are present with genuine crossings on
compact inner intervals. We do not require a genuine
crossing at $m$, or even that both sides occur on $f$.

**Proposition.** At $m$ there cannot be an ordinary lower
end as in §36 in any orientation. At an ordinary upper end
as in the [terminal collision](one-axis.md)
of §§36–37 with $h=1$, the long pair cannot be
$\{A,P\}$. Thus the collisions cannot have the same
position tuple, even allowing different times.

Indeed at a lower end we have two perpendicular rays.
Neither punctured conic germ can enter their open angle
by the right-angle test[†](#ref-right-angle) §1. Neither
can lie in either adjacent quadrant. In the coordinates
there, on such a germ choose a pin $(x,-s_0)$ and compare
with points $(u,-v)$ of that same germ, starting very
near zero and ending at $u=x/2$. Both positive
coordinates increase strictly, even at a tangent along
an axis, by analyticity. The signs in (1) of that test
change from positive to negative. All three tested
contacts are genuine, so the contradiction uses only
fixed-pin degree. The two punctured germs cannot both
lie in the remaining closed quadrant since their
tangents are opposite.

For the upper end write
$$
 B=\sqrt{t^2+s^2},\quad e=(s,t)/B,\quad n=(-t,s)/B .
$$
The terminal frame $(x,u)$ centered at $m$ has first
vector $e$ and second vector $n$ or $-n$, since
$P-m=Bn=m-A$. Both tracks at $(0,\pm B)$ go toward
increasing $u$. The arms $(\pm g(v),v)$, with $g>0$
for small $v>0$ and $g(0)=0$, satisfy
$$
                   g(v)^2\le 2Bv+v^2
$$
by $L_{-B}\ge0$. There are points arbitrarily near
$m$ in $u>0,\ |x|<g(u)$ by §36.

### The inward direction

Use coordinates $(\xi,\eta)$ along $e,n$. The conic
is $\gamma(\xi)=(\xi,F(\xi))$ where
$$
 F(\xi)=a\xi^2+b\xi^3+O(\xi^4),\qquad
 a=\frac{r^2}{2B^3}<\frac1{2B},\qquad
 b=-\frac{2st}{B^3}a\ne0 .
$$
If $u=\eta$, both terminal positions at every small
$v>0$ lie strictly above this graph by the bound on
$g(v)^2$. But no two points $(\pm\xi,\eta)$ with
$\xi>0$ near zero can both belong to $K$ strictly
above the graph.

To see this apply C Appendix T3. An upper point $X$
has three distinct contacts on $\gamma$ tending to
zero as $X\to0$, with
$$
  X=\gamma(p)+\gamma(q)-\gamma(w),\quad q<w<p,\quad
  |\gamma(p)-\gamma(w)|=|\gamma(q)-\gamma(w)|.
$$
One contact must be zero since otherwise the
invertible degree in all three is genuine. For $w=0$
we have $q=-p-2abp^4+O(p^5)$ by squaring distances.
Thus $X$ has abscissa of one strict sign and tends
in the normal direction. If instead one endpoint is
zero, write the other parameter as $w+\xi$.
The equal lengths give $w=\xi+O(\xi^3)$ and hence
$$
 X=(\xi, F(w+\xi)-F(w))
   =(\xi,3a\xi^2+7b\xi^3+O(\xi^4)).
$$
These positions tend in tangent directions and do
not occur in pairs of equal height at opposite
abscissas because $b\ne0$. This proves the assertion.

### The outward direction

Now $u=-\eta$. The horizontal physical ray from $A$
to the left supplies
$$
                 Z=(w,z),\qquad z=B+(t/s)w,\quad w<0
$$
for all small $|w|$. The other track at $P$ supplies
a genuine vertical target at ordinates just above
$-B$ in the terminal coordinates. Use the $B$
comparison of §37 with $Y=(-q,v)$, $q=g(v)$ and
pins $X=(x,u)$ very near zero inside the open wedge.
Equation (46) requires
$$
       w=x-q,\qquad T_u=u+v-z,\qquad L_z(X)=L_z(Y).
$$
The restriction $q>|x|$ puts $w<0$, so $T_u>-B$.
Take $v$ from zero to a fixed small positive value,
with $q$ everywhere less than half the available
width on the oblique ray. For all sufficiently small
pins the target's far boundary has slack. The two
end signs of $L_z(Y)-L_z(X)$ are strict, and at
$q=|x|$ its sign is that of $v-u$, nonzero since
$g(u)>|x|$. Homotope to $v-u$ as in §37. At $v=u$
both linear midpoint tests bracket strictly. On a
compact small pin interval in the open wedge one
can therefore excise to compact inner ranges of both
straight traversals and use C Theorem 5 there.

This gives odd degree and a spanning link, using W
in $Y$ and genuine passages for the two long slots.
For the varying pin take a short genuine first-exit
passage inside the wedge. Apply the list just after
(23) of the terminal collision proof. A principal
part cannot have these two long supports since they
are neither parallel nor perpendicular. On a network
with $ZT$ of direction $(\theta,1)$ the oblique
contact must be on a line of slope
$(1-\theta^2)/(2\theta)$. It must move, since
otherwise the vertical contact and the gated short
contact are both fixed at the fixed stage. But
$\theta\ne0$ is arbitrarily small by taking short
tests, while the actual slope is $t/s$. This is
impossible. $\square$

## 50. Touching exterior sectors at a split conic

In the setting of §49 allow an arbitrary terminal axis
and arbitrary long pair. Suppose the two terminal arms
$(\pm g(v),v)$ have limiting directions strictly in the
exterior half-plane of the tangent to $T$ at $m$.
Here this is required of **every cluster direction**, not
just one direction on each side. Then the axis is the
exterior normal and $g(v)/v\to1/\sqrt3$.

Indeed, center at $m$, with exterior height $h$ above
the tangent. Reverse the tangent coordinate $x$ if
necessary so that the terminal axis has slope
$\gamma\ge0$, where slope means $x/h$. Label the two
arms so the positive side has slopes above $\gamma$.
Both slope ranges are bounded. If
$\liminf_{v\downarrow0}g(v)/v>0$ the separated ranges
lemma of [O §35](attachments.md)
proves the assertion.

Suppose instead that the lower limit is zero. Both
arms attain slopes arbitrarily close to $\gamma$.
Fix a small positive $v_0$ on the traversals and use
positive-side pins $X$ at arbitrarily small $v$ with
small $g(v)/v$ and
$$
             g(v)=\min_{v\le w\le v_0}g(w).
$$
These pins exist with ratio tending to zero by taking
the minimum on $[v_j,v_0]$ for a sequence with ratio
tending to zero. The minimizers themselves tend to
zero by strict positivity.

Run precisely the inner-position test of O §35, with
$X,B$ on the positive arm, $A$ on the negative arm,
$Y$ on $T$ and $X+A=B+Y$. For clarity, in the
notation there take the far $A$ cut at height $\tau$
with slope arbitrarily close to $\gamma$ and the
$B$ cut at a larger height than every preceding
$A$ height, say twice their maximum. The entire
$B$ prefix is cut at the first such height.
The first residual brackets in $B$ by the same
estimate since $T$ has nonpositive ordinate
$f_0(q)=O(q^2)$. With that residual zero, the second
residual divided by $h^2$ at $A=0$ is
$$
        (x/h)^2-2(x/h)b-1+o(1)<0
$$
where $b\ge\gamma$ is a bounded slope on $B$,
$x/h$ near $\gamma$ and $h$ the pin height.
At the far $A$ cut, dividing by $\tau^2$, the sign
is positive by
$$
             b^2+1-(b-\gamma)^2\ge1+\gamma^2
$$
up to arbitrarily small errors. Indeed at zero first
residual the height of $B$ is asymptotic to $\tau$
as $\tau\to0,\ h/\tau\to0$, by the bounded slopes
and the quadratic error. Fix the far cuts first,
with all terminal parameters below $v_0$.

No root has $Y=0$ at such a pin. In terminal
coordinates $A=(-g(a),a)$ and $B=X+A$ would give
$g(v+a)=g(v)-g(a)$ with $a>0$, impossible by
minimality. Thus the strict protections persist on
a neighborhood of the pin. As in O §35 excise to
genuine conic intervals. The two diagonals are
separated since $X,A$ are on distinct sides of the
axis, and $B,Y$ are at different exterior heights.
The fixed-line conclusion there puts $X$ locally
on a line through a point of the negative arm at
parameter $a\ge0$. One can require $a>0$ because
the first residual forces the second one strictly
negative at $A=0$.

Consequently $g$ is affine near $v$ with strictly
positive slope by right minimality and the opposite
contact. That slope is $(g(v)+g(a))/(v-a)>g(v)/v$.
Extending backwards on this line preserves right
minimality, and decreases $g(w)/w$. The entire
backward affine interval therefore satisfies the
same test. It cannot end at a positive parameter,
by continuity of the minimum condition and the
same local line conclusion there. But its line hits
width zero at a strictly positive parameter. This
contradiction proves the assertion. $\square$

## 51. The two translates at the exterior normal

In fact the configuration in §50 is impossible. Use
the exterior normal and the tangent as there. We now
have $g(v)/v\to k=1/\sqrt3$ and the conic graph
$$
                 f_0(x)=-a x^2-b x^3+O(x^4)
$$
with $a>0,\ b\ne0$ by §49. For each $\epsilon=\pm1$
use a pin $X=(\epsilon g(v),v)$ and a moving
$A=(-\epsilon g(w),w)$ on the other arm. Translate
both by one vector of length $|X-A|$ to two positions
on the conic, taking the translate of horizontal
component near $\epsilon k v$.

For every sufficiently small $v>0$ there is a
solution with $A$ translating to zero. Indeed, divide
by $v$ in the entire test. With the conic replaced
by its tangent the root at $w/v=1$ is simple. The
common vertical displacement determines $w/v$,
the length gives the horizontal displacement
$\epsilon\sqrt{4k^2-1}=\epsilon k$ with nonzero
derivative, and the two outputs follow. Thus there
is odd degree in a small fixed scaled box, with
all roots tending to this model. The translate of
$X$ stays away from zero. If no translate of $A$
were zero, excise to the punctured conic and use the
same two-contact test as in O §35 at (50), with a
short genuine pin passage and W for $A$. Two genuine
adjacent nonlinear conic slots exclude the required
spanning motion. This proves the assertion.

At such a solution set $\lambda=g(v)/v,\ w=v+d$.
The equations $|X-A|=|A|$ and $X-A\in T$ read
$$
 \begin{split}
      g(w)&=v h(\lambda)+d/\lambda,
         &h(\lambda)&=(1-\lambda^2)/(2\lambda),\\
          d&=-f_0\big(\epsilon[v j(\lambda)+d/\lambda]\big),
         &j(\lambda)&=(1+\lambda^2)/(2\lambda).
 \end{split}
$$
The latter determines an analytic $d=d_\epsilon(v,\lambda)$
near $(0,k)$ by the implicit function theorem. It has
the expansion
$$
 d_\epsilon(v,\lambda)=a j(\lambda)^2v^2+
      \big(2a^2 j(\lambda)^3/\lambda
                 +\epsilon b j(\lambda)^3\big)v^3+O(v^4).
$$
Thus the function $\lambda(v)=g(v)/v$ satisfies each
of the two equations
$$
 \lambda(v+d_\epsilon(v,\lambda(v)))
    =H_\epsilon(v,\lambda(v)),\qquad
 H_\epsilon(v,l)=h(l)+\frac{d_\epsilon(v,l)}
                          {v+d_\epsilon(v,l)}j(l).
$$
The maps $H_\epsilon$ are analytic and
$h(k)=k,\ h'(k)=-2$. For either sign there is a
unique polynomial $Q_\epsilon=k+c v+e_\epsilon v^2$
giving residual $O(v^3)$ in this equation. In fact
at each degree one and two the coefficient being
determined enters the left side minus the right
with factor $1-h'(k)=3$. At degree one the result
is independent of sign. At degree two the only
other sign dependence is $-\epsilon b j(k)^4$ in
that residual. In particular $e_+\ne e_-$.

Each polynomial must approximate $\lambda(v)$ to
$O(v^3)$ without any regularity hypothesis. Suppress
the sign. The derivative in $l$ of
$H(v,l)-Q(v+d(v,l))$ approaches $-2$. Subtract
the polynomial residual from the functional equation
and apply the mean value theorem to obtain
$$
   |\lambda(v)-Q(v)|
     \le \tfrac23|\lambda(w)-Q(w)|+C v^3,
       \qquad w=v+d(v,\lambda(v)).
$$
Iterate for $v$ below a fixed sufficiently small
threshold. The arguments increase past the threshold
in finitely many steps since $d\ge c_0 v^2$ for some
$c_0>0$. Throughout we can take $w/v\le1.05$.
On dividing by $v^3$ the coefficient of the next
normalized error is then strictly less than one,
and the error on the exit band is bounded. This gives
the asserted estimate. The incompatible quadratic
coefficients are a contradiction. $\square$

## 52. The split when the outgoing passage leaves the conic at once

Use the one-cap setup and notation of §45. Write
$Q,\bar Q$ for the two reflected passages after the
change of visit. In this section suppose $Q$ does not
begin on $T$, and use the stage conclusions of
[Both sides of the conic at the split](one-axis.md).
In particular there are genuine punctured traversals
on $T$ just past the split on **both** copies, and
there is a genuine crossing through $m'=T(-t)$. No
crossing through $m=T(t)$ is required.

**Theorem.** The function $J_0=X^2-Y^2$ cannot be
monotone on $Q$. Together with §48 this excludes
one cap with that monotonicity even when the seam
is at the very end of the conic traversal. We give
the proof also for $U=0$.

Suppose otherwise. By O §21 at $m'$ we have
$J_0\ge-r^2$ on a short initial part, hence $J_0$
is nondecreasing, strictly above $-r^2$ at all
positive times of $Q$. A zero initial increment
through any positive time would give a conic germ.
Consequently $|U|<r$ and $Y>0$ everywhere except
possibly at $U$, since crossing zero height in the
interior would give $J_0>0$. Normalize by
$$
                 (X,Y)\longmapsto (X/r,1-Y/r).
$$
This is L §1 with $d=1-U/r$ and initial conic
$Y=\ell(X)=1-\sqrt{1+X^2}$. Thus $0<d\le1$,
$0\le J=X^2-Y^2+2Y\le2d-d^2$, and (1) of L
holds. In particular $Y\ge\ell(X)$, strictly
after the seam. Each $Q$ is simple, by L §1.

### A short additional conic interval

Choose a fixed $k>t$ sufficiently close to $t$.
At both $T(k),T(-k)$ require a free conic patch
and the generic one-gate choices of §46. Use
the following **formal** path on each side, with
the original width units in this display:
$$
      F\ \xrightarrow{\ T\ }\ T(\pm t)
        \ \xrightarrow{\ T\ }\ T(\pm k)
        \ \xrightarrow{\ T\ }\ T(\pm t)
        \ \xrightarrow{\ Q,\bar Q\ }\ U .
$$
The added interval is traversed twice in opposite
directions. Write $z<u<z'$ for the first split
time, the turn and the return to width $t$. In
the formal four-slot test of L §1 use the same
orders, orientation, cuts and signs. This scalar
degree is odd exactly as in L §1. Indeed $J$ is
constant on the extra part, the width records
are unchanged, and on the fixed plane the same
homotopy to the tent has boundary clearance.
Degeneracies and order equalities are still
excluded by H §1, which needs only positive
interior widths and the two distinct tips.

One simplification is that **neither upper slot
can be on the conic** at any positive root.
For clarity use the lower widths $\rho,\sigma$
in $A,B$, the upper widths $p,c$ in $P,C$, and
the normalized ordinates $y_A,y_B,y_P,y_C$.
Suppose $i\le z'$ for $P$. Then $B$ too is on
the conic by order. Use (2) of L:
$$
  H=y_P-y_B=y_C-y_A>0,\quad D=y_B-y_A,\quad
  H^2-D^2=(p+\rho)(\sigma+c),\qquad
  c=\rho+\sigma-p .
$$
We have $p<\sigma$ and $H<\sigma-p$. If
$\rho\ge\sigma$ this already contradicts the
last identity for the product. Otherwise
$D\le\ell(\sigma)-\ell(\rho)<0$, hence
$$
 H^2-D^2\le
   (\ell(p)-\ell(\rho))
   (\ell(p)+\ell(\rho)-2\ell(\sigma)).
$$
The right side is nonpositive if $\rho\le p$.
If $p<\rho$ it is strictly less than
$(\rho-p)(2\sigma-p-\rho)$ by $|\ell'|<1$.
This is at most the required product, again
impossible. Reflection gives the other slot.
By compactness one may therefore cut **both**
upper ranges to start strictly after $z'$,
with a positive gap from all roots at the new
cuts. This excision is made after computing
degree.

The same observation applies if a genuine initial
conic interval is already long enough for §48
and $J_0$ is nondecreasing. In that case there
is no added interval and $z'$ denotes the end
of the initial constant level. In particular
the argument below applies at $U=0$ as well.

## 53. Realizing the cut regions of the added interval

Cut the two lower slots at the formal turn $u$.
A lower slot ending at $u$ uses only the outward
conic traversal. A lower slot beginning there
uses only the return along $T$, then its actual
outgoing passage. Each is injective on its own
interval. The upper slots are ordinary portions
of $Q,\bar Q$ by §52.

We describe the approximations in detail because
a conic interval somewhere in $K$ would not alone
justify the return slot. Use successive stages
on the common sequence in the split claim of
Steps. For **each** return slot we need, at
each sufficiently late stage $n$, a generic
nonlinear gate in a free conic patch at width
$$
                    t<k_n<k,\qquad k_n\longrightarrow t ,
$$
also reached at this stage in a time window
tending to the designated start of $Q$ or $\bar Q$.
The two widths need not agree.

* On the left take the $C$ projection of the
  attachment up to its mark, as in O §20.
  When the outgoing passage leaves at once,
  the stage conic runs past $m'$, to some
  width strictly larger than $t$. Indeed $m'$
  cannot gate on a change of support by G §2,
  and the exclusions in O §20 apply. Any
  nontrivial limiting continuation beyond $t$
  on this projection would give an actual initial
  conic interval at the unbroken visit, impossible.
  The portions between widths converging down to
  $t$ can be taken in windows tending to that visit.
* On the right use the $B$-visit window in the
  split claim. If $f$ itself uses the extra
  conic there, take widths sufficiently close to
  $t$ and lift from the final passage to this
  stage, as in O §20. The chosen points need
  approach the visit from only one time side.
  Otherwise use the positive-width conic portions
  in the shrinking windows supplied by the claim.
  No lower bound uniform in $n$ on their lengths
  is needed.

In both assertions about windows, one can also
use compactness of the prescribed time projections
and no pauses. On their limiting conic portions
the times are injective. Any nonshrinking
interval between consecutive bracketing cuts
tending to the endpoint would supply a repetition
or a pause. At a fixed stage choose a smaller
open width interval on the indicated portion.
The contiguous approximations of N §2 realize
its intermediate widths. Avoid the finitely many
stage gates when trimming there, and use a free
patch by C. Thus a generic conic gate is available
with actual positions tending to it at this stage.
In the case of lifting directly from $f$, every
intermediate position already lifts at each fixed
ancestor stage, and proximity of its time to the
designated visit follows by using shrinking
descendant intervals there. Choose the new gates
from residual sections along with all other
gates as in §46.

Use a chain of genuine conic pieces from width
$k$ to $k_n$, then this gate, then the stage
passage from that position in its designated
window toward the ordinary end. On the conic
pieces insert finitely many generic joins as
in §46. Subdivide with mesh tending to zero and
trim between successive levels with no large
backtracking, using a last visit to one level
before the first visit to the next. The omitted
short end before $t$ in the return parameter is
absorbed into the shrinking window. More precisely
parametrize the conic pieces in their formal
intervals and rescale the remaining stage passage
from its initial time to the subsequent part
of the walk by a time change tending uniformly
to zero displacement. By W §6, on first taking
the polygon limit and then $n\to\infty$, this
gives uniform convergence to the return slot.
The join at $k_n$ uses only its one prescribed
gate. This construction works whether the
chosen time lies before or after the limiting
visit in the stage parametrization.

For an outward slot on the left use the genuine
conic intervals including the passage through
$m'$. Thus three of the four regions are
available on actual pieces, reflecting when
necessary to put a sole outward slot on the
left. In these regions use both mesh orders
as in §47. The extra chains do not affect the
finiteness assertions of N §2. A contiguous
projection of diameter bounded below either
has a subprojection of diameter bounded below
in the ordinary W part, or on the conic itself.
In the latter case the support of a single
line or conic projection has to be $T$.
Each fixed stage has only finitely many new
gates. The two-mesh assertion N §5 uses just
this finiteness on the coarse pair and the
countable list of lines carrying intervals of
$K$ on the fine pair. The lower time inverse
is taken separately on each closed side of
the turn. Each upper time inverse is single
valued throughout. Thus the extra traversal
of the same positions in a **different** cell
introduces no freedom of time on a link.

In the remaining region both lower slots are
on the outward conic. Use §46, subdividing
only the lower ranges just below and above $z$.
Select these cuts strictly short of $u$. If one
lower slot avoids the central interval, put it
on the right. All its positions are then on
one of the two punctured genuine sides, or
run through the cap tip, so this cell is
available. Both lower slots use exact conic
windows and there is no nonconstant link.
The unavailable cells approach just the locus
$a=b=z$. At this locus the upper heights agree,
the upper widths sum to $2t$ in unscaled units,
and neither can be the terminal tip since only
that tip reaches height $d$. All other exterior
and cut faces miss this locus. Assign a constant
sign on the unavailable roots. The subdivision
faces have zero-dimensional root sets by §46,
so this prescription is compatible with any
clopen signs already chosen on the turn faces
and agreeing with the exterior signs.

## 54. Completing the monotone test with a turn

Apply §47 at the two faces $a=u,\ b=u$.
The opposite of a lower conic mark can never
be on $T$, now simply by §52 and the strict
inequality after the return. This includes a
mark at the tip $F$. It replaces the use of
positive physical heights in §47. In particular
the argument works at $U=0$. On the marked
faces the fixed-position and component
arguments of §47 apply in formal times. If
the two lower marks occur simultaneously,
the adjacent conic windows exclude all local
motion as there. For one mark with opposite
fixed, an interval on the remaining bisector
cannot pass through the turn since a whole
neighborhood of that parameter is on the
nonlinear conic. More generally all component
arguments using injectivity can be applied
within each of the three available regions,
using the time inverses of §53. When the
other orientation is used, the cut still
denotes the same formal time.

By §53 the sign separation alternative and
its contradiction in §47 apply. The original
marks and their extensions are handled as
in §48, with no lower inner incidences. Thus
one obtains the connected limiting placements
with both signs and the intermediate continua
of §47 at one common angle. In particular
no ambiguity from the return interval affects
the finite list of exceptional centers. For each
nonconstant link the relevant marked position
is the fixed turn on its indicated side. Leaving
this patch still requires a definite bisector
interval as in §47. Matching representatives
in the clopen chains always refers to formal
**times** as well as positions, so it cannot
jump from one visit to the other.

The remaining variation argument is L §§3–9.
To check explicitly the effect of the turn,
every fine time determines its coordinate
on both sides, and every lower level outside
the countable plateau list determines a unique
time on the entire formal passage. The repeated
conic lies on the single plateau $J=0$. This is
exactly the multiplicity used in L §3, part 2.
If all positions are fixed on a connected part,
all times are fixed since no fiber contains
an interval. This suffices in the zero-oscillation
argument of L §4. Order comparisons, restriction
of sweeps by time and the integral estimates
only use this same continuous formal parameter
and the nondecreasing $J$, with the exceptional
center treatment of §47. Hence the final
contradictions of L apply unchanged, proving
the theorem. $\square$

## 55. An angular test with one end on a conic

We give a version of §§7–14 for the single cap of
§45 when $U<r$. For now assume the initial conic
continues strictly past the split as in §46. In
particular on each copy the split is interior to
the conic in the formal parametrization. Normalize
by
$$
       (X,Y)=(X_{\rm phys},r-Y_{\rm phys})/(r-U).
$$
Write $O=(0,0)$ for the cap tip, $U=(0,1)$ for the
other end, and put $e=r/(r-U)\ge1$. The initial
conic is now
$$
       Y=L(X)=e-\sqrt{e^2+X^2}.
$$
Keep the notation $z$ for the split time, as in
§46. Suppose
$$
           Y<1\ \text{off }U,\qquad Y+X>0\ \text{off }O.       \tag{48}
$$
At $U$ suppose the two designated visits are
distinct, with $J_b$ nonincreasing near the end
for some $b<0$. Here $J_b=X^2-(Y-b)^2$ as before.
No simplicity is assumed in the middle.

**Conclusion.** We obtain the continuum of (9)
and both marks (10) and its reflection, with the
$BC$ mesh sent fine first as in §10. The intermediate
continua have the properties used there **outside
sets of vanishing total length in each center
coordinate**, in the sense made precise in §56.
This suffices in both the order and the variation
arguments. The two actual visits at the cap tip
used in the earlier proof are not required.

### Generic cuts in place of a collar

Use the box, orders and orientation of §46, with
the normalized heights of this section. As in §8
write $a,b,i,j$ for times in $A,B,P,C$, reserving
$b$ as an anchor only in the preceding hypothesis.
The lower inner records $i=t_0,j=t_0$ have no
roots since the cap width increases initially.
Choose the upper inner records $a=t_1,b=t_1$
as in §8. At them all roots have **strict**
angle sign in H (2). Indeed the initial-record
proof of the single-anchor test[†](#ref-one-anchor-lens)
§1 applies locally in reversal with anchor
$1-b>1$ after rescaling. Only arbitrarily small
end windows are used there: as a record tends
to the end its adjacent ordered slot tends to
the same tip and hence all slots do so. In
the monotone-width case one can take records
without roots. At $i=1$ the angle is strictly
above $45^\circ$ since $Y_C<1$ and
$X_A-X_C=-X_B\le0$. At $j=1$ use reflection.

Replace the lower outer faces by $a=\lambda$,
$b=\lambda$ with $\lambda>0$ arbitrarily small.
Require the two conic points to be generic as
in §46, and $\lambda<t_0$. These two faces
are disjoint on roots: otherwise let $\lambda$
tend to zero and both lower slots coalesce at
$O$, impossible by the fixed inner records.
Neither $0^\circ$ nor $90^\circ$ is possible
since both lower widths are positive. The
degree for any continuous scalar nonzero
on boundary roots and odd there under reflection
is one modulo two. Extend the boundary values on
the roots equivariantly, use the fixed-plane
argument of the strip test[†](#ref-strip-mirror)
§2, and then homotope on the boundary. On the
fixed plane the smaller domain has the same
degree by excision, since no fixed roots can
have $a=b$ sufficiently near zero. This proof
requires no angle prescription on the two new
outer faces.

In addition to these two faces use the cuts
$a=u,b=u$ strictly inside the continued conic
past $z$ as in §46. They are internal cuts only.
Keep all four conic cuts fixed, making the usual
small accurate extensions at the upper marks.
All upper-outer and upper-inner choices are
independent of $\lambda$ for small $\lambda$.
In particular the upper inner roots miss the
conic cuts. Use the three available cells and
the subdivision of the fourth cell from §46.
The simultaneous-change loci there cause no
difficulty. At $a=b=z$ both upper heights agree
and neither can be the upper tip by (48) and the
width sum. The case $i=j=z$ is impossible as
in §46. The two opposite-pair cases are already
excluded since they would put a lower slot on
the axis. Thus all the unavailable roots in
that subdivision avoid the exterior and turn
faces for sufficiently close subdivisions at
each fixed $\lambda$.

### Isolating exactly the diagonal angle

Let $M$ now comprise all four conic faces at
$\lambda,u$ on ideal roots. The assertions of
§47 on the marked contacts hold without any
exception. Indeed in physical coordinates the
heights are positive except possibly at the axis
tip $U$. If the opposite of any of the four marks
were on the same conic, the product identity
of §47 would put the other pair on the axis,
contrary to positive lower widths. Use §47 on
the component quotient of $M$. Its proof applies
to this finite union: at a meeting of two faces
the marks are adjacent and on nonlinear conic
intervals. Such a component on either face is
a singleton, and no nonconstant link staying
in both windows is possible. For the latter
assertion in the three available cells use
the chosen orientation and the exact conic
windows of §46. Thus the quotient is compact
zero-dimensional. The angle and center are
constant on each fiber.

Use as edges the pairs of classes incident on a
common link in an available cell, with the closure
convention of §47. Every nonidentity edge has
endpoints of one common angle, with both centers
and the angle in finite lists by §47. A link
meeting a conic face and an upper mark is
a network and has angle at the conic face
strictly on the side prescribed by that upper
mark. Moreover the angle is bounded away from
$45^\circ$ for these links. To see this take
a band about $45^\circ$ missing all the upper
marked angles. The moving-mark test of the strip
test §§3–4 excludes a common angle in the band
or on the wrong side of it. Indeed if the angle
at the upper witness differs from the common
one, use N §3. On the connecting assignment
the mark must move since all angles on its
face are separated from that common angle.
At the outer end this is impossible by the
through-conic test there. At the inner mark
the strict record excludes reaching alignment,
as in the strip test §4. These proofs use only
the genuine end at $U$ and the record order.
The same arguments exclude a network between
opposite upper signs. A single principal
assignment between opposite upper signs is
excluded as in §46 by the through rule and the
incompatible sides of the two possible inner
centers.

Shrink the closed band further so the only
possible nonidentity edge angle in it is
$45^\circ$. At that angle in the quotient
of $M$, write $D_A,D_B$ for the two compact
disjoint sets touching $a=\lambda,b=\lambda$.
There is **no clopen separation** on this
angle fiber with $D_A$ positive, $D_B$ negative
and no edge crossing.

Indeed, given such a separation, keep its
signs on this fiber. Outside the open band use
the strict angle sign on $M$. On the image of
$a=\lambda$ extend these prescriptions by
clopens and on $b=\lambda$ use reflected
opposite signs. Reflection preserves face
components. The choices already agree on
their compact intersections with the prescribed
sets. Extend to the whole quotient by clopen
separation. No edge crosses and there is no
link to a contrary upper sign. In the fourth
cell finish the subdivision signs exactly as in
§46, retaining all these values. The exterior
root signs are odd under reflection, which is
all the degree calculation requires. Now use
additivity and the actual tests as in §46 to
obtain a link between contrary signs. This
contradiction proves the assertion.

In particular the two sets at $45^\circ$ are
nonempty. Apply the finite clopen chain argument
of §47 **on this fiber**, joining $D_A$ to $D_B$.
There are only edges of angle $45^\circ$, and
the extreme incidences are now the actual conic
cuts. At each end adjoin the face component
to a representative on the prescribed outer
face with vanishing jumps, as in §47. Thus
we obtain the intermediate continua of §47
with witnesses on both cuts, at the exact
diagonal angle. There is no need to change
mesh order.

## 56. The limiting marks and the order with exceptional values

Use the notation of §10. Let $\lambda\downarrow0$.
At each $\lambda$ use sufficiently fine chains and
late intermediate continua in §55 that in the
notation $(\mu,\nu)$ of (9) the exceptional
neighborhoods of §47 project to intervals of
total length tending to zero in each coordinate.
This is possible before changing $\lambda$ since
the center list is finite at each fixed cut.
Here the two center coordinates are defined by
the corresponding linear functions of the actual
plane center even on the short joining segments.
Outside these exceptions the continua have (9)
exact, $B,C$ on the formal passages at the
indicated times, and centers on countably many
coordinate lines. Approximation of all four
time positions and (9) is uniform everywhere,
including the joining segments. In using §10,
a moving time interval on one fixed support is
injective even through the split because there
the formal passage is an injective conic
interval. A reversal elsewhere on such an
interval would repeat a subarc on the walk.

Take limits to obtain $Q$ with both marks
$A=O,\ B=O$ at respective members. Conditions
(48) give (10) and its reflection. In particular
$K>0$ in (10), for otherwise $P$ would be a
nonterminal position of height one. All
center identities, the orders and the limiting
bounds of §10 hold. The variation estimates
of §§12–13 work unchanged by the last paragraph
of §47. One uses first visits in the fine upper
time even over the added short segments, testing
the coordinate as a function of this time. The
exceptional intervals can be slightly enlarged
to account for the uniform errors since the
number at a fixed cut is finite and the errors
can be chosen arbitrarily small there.

Here is the analogous justification for the
order arguments of §10. Restrict on the
intermediate continua as there and then take
limits. On the indicated low piece of the
$B$ time, suppose as there that $s=s(\mu)$
is strictly increasing with local secant
slopes above $1/2$ on the represented range
of $\mu$, with compact slack at the two
end values $0,1$. For every represented $C$
time set
$$
       m=Y_C-k,\qquad n=Y_C-s(m).
$$
These are the exact center coordinates at
that time in the limit. Use compact inner
subintervals of the limiting $C$ time range.
Every such time is represented on all late
intermediate continua. At each time with
$m$ outside the slightly enlarged exceptional
intervals the coordinates there are exactly
$m,n$, by (9) and uniqueness of $s$. The sum
of the lengths of the enlarged intervals
tends to zero. The same assertion holds for $n$:
on these restrictions the two estimates in
(9) for the fine slots have arbitrarily small
error at a fixed cut, and the continuous
inverse giving $s$ can be used in estimating
the error in $n$. One may make the enlargements
after applying the uniform modulus of continuity,
still at each fixed cut.

Thus on a fixed time interval where $k$
strictly orders the positions and $m,n$ are
strictly monotone in opposite directions,
a whole interval of $m$ values, apart from a
set of vanishing length, would be covered by
countably many coordinate lines each meeting
the graph in at most one point. This is
impossible. Likewise where $Y_C$ increases
strictly in time and $Y_C=n+s(m)$, neither
summand can decrease between two times.
For a decrease of $s(m)$ take the first
visits to intermediate $m$ values. Then
$n$ strictly increases on this selection.
For a decrease of $n$, use first visits to intermediate $n$ values,
where $m$ strictly increases. In the latter
case use the exceptional intervals projected
onto $n$. These arguments on compact inner
subintervals extend to the endpoints by
continuity. They prove just the countable-line
consequences needed in §§10–11.

## 57. The positive last divider for a cap

Keep the cap hypotheses and normalization of §55,
including the continuation strictly past the
split, but do not assume (48) or monotonicity
near $U$. Use §1 with
$$
            a_0\le b_0<0,\qquad 1\le c_0=e\le d_0=D,
         \qquad l\le Y\le h,\quad h\ge1 .
$$
Take $a_0<b_0,\ e<D$ for the distinct-switch
argument of §1. Assume the two piecewise
monotonicities there on $Q$ including any
contacts with $l,h$, off their respective
switch heights $p,q$.

**Theorem.** The range $p\le q,\ q\ge0$ is
impossible except possibly $p=q=1/2$. There is also the following conclusion
without any condition on $p$. Suppose $0\le q<1$,
$b_0=2q-e<0,\ D\ge2$, there is a last divider
$\tau>0$ at height $q$, and
* $F_e=X^2-Y^2+2eY$ is nondecreasing up to
  $\tau$, with $Y-X<q$ there if $q>0$, or
  $Y-X<0$ off $O$ there if $q=0$,
* $Y<1$ off $U$, with $Y$ strictly increasing
  and $J_{b_0}$ nonincreasing after $\tau$,
* for $q>0$, $F_D$ is nondecreasing locally at
  all times of height above $q$.

Then the same exclusion holds. These separate
hypotheses concern the whole formal passage,
including $F_e=0$ on its conic.

### The half-height comparison

All uses of the half-height test[†](#ref-favorable)
below are after the seam. Its crossing conclusion
still holds in either direction of height.
Use §§1–5 there with the signed window at the cap
tip and any actual side of either visit at $U$,
including a continuation. The signed window is a
single actual conic traversal. At this visit the
stationary-seam argument in §4 simply uses the
fact that the opposite slot near $U$ misses this
conic. At $U$ use the ordinary mark rule unchanged.
The other two slots use ordinary reflected arcs
in the crossing window. The same argument works
with reversed heights and times, choosing the
signed window again at the cap tip.

Thus, if the crossing were possible, both
designated germs at $U$ and every off-axis part
of the two other sides there would have to lie
on the height reflection of the initial cap.
The designated germs cover both sides of this
graph near the tip. Any off-axis interval on
a sufficiently short other side would repeat
a subarc. Thus there is a vertical ray at $U$.
This is impossible by (45) applied to that ray,
since $2Y$ in normalized coordinates passes
through height one on the actual crossing. The
argument does not use winding or two visits at
the cap tip.

### Unequal switches

On the conic up to the split each of $J_{a_0}$
and $J_D$ is strictly monotone, the former
increasing and the latter decreasing. Also $J_e$
is constant and $J_{b_0}$ strictly increasing.
Since the conic continues into $Q$, the assumed
monotonicities extend over the formal passage.
This works even for a switch at the seam:
no extension across the switch itself is being
asserted. In particular if $p>1/2$, $J_{a_0}$
increases weakly through the first rise across
half height, by its initial strict increase.
This was just excluded. Thus $p\le1/2$.

For $p<q$, $S$ has no peak by §1. Its endpoint
comparison gives (48) for the upper height.
If $q\ge1$ then $J_e$ is monotone throughout,
contrary to §48 since $e$ corresponds to the
physical anchor zero. For $0<q<1$ the proof of
§2, including (12) in §12, gives the three
separate hypotheses of this theorem. Here
$D\ge2-b_0>2$ by $h\ge1$. For $p<q=0$ use
§14 through the first return to zero height,
which exists strictly after the seam. More
explicitly $J_e$ is nondecreasing until then,
since its initial value is reached on the cap
and at the return its increase is $X^2>0$.
At the return $S>S(O)$, so $S$ is nondecreasing
thereafter. The proof of §14 again gives the
separate hypotheses.

For the separate hypotheses, $Y+X>0$ off
$O$ follows from $F_e\ge0$ before $\tau$
and positive height afterwards. Thus apply
§§55–56. When $q>0$, the proof from (13)
through §13 uses just the stated hypotheses
and the variation estimate of §56. At $q=0$
both upper times must stay terminal by (9)
and the negative heights of the nonzero
lower marks put these before $\tau$. Thus
apply the proof in §14 using the last line of
(14). This gives the exclusion in both cases.

### A common divider below half height

Suppose $0\le p=q<1/2$. All the geometric
conclusions in §7 hold. Indeed the middle
lies in the cone (1) and the half-height
comparison just proved gives both the middle
upper bound and strict increase in terminal
height. The nonrepetition argument there
concerns only heights above $p$, all after
the split. When $p>0$ the initial piece has
$J_{a_0}$ nondecreasing by the strict conic
increase, and $J_e$ nondecreasing by its end
values. For $p=0$ use the first low excursion
from $O$ instead. Its end height is zero, and
its width is positive, so both conclusions
hold there as well.

Thus (48) and the hypothesis on $J_{b_0}$ near
$U$ hold. Use §§55–56 and the proof of §§10–11
from (10) on. For clarity, on a selected low
excursion containing part of the cap the
strict increase of width follows just as on
an actual interval of the walk, since the
quadratic orders agree and there are no
pauses. Its graph bound uses only $Y\ge l$.
The reaching of an endpoint, and the final
contradiction with the two upper time orders,
are on the limiting continua. The two uses of
the countable-line observation before taking
the limit are precisely those verified in
§56. This proves the exclusion.

## 58. A negative last divider for the cap

Use the initial cap of §55, $p\le q<0$ and the
monotonicities off the two switch heights through
the axial band, as in §57. Assume $q$ is attained,
and let $\tau$ be its last time.

**Conclusion.** The assertion of §17, up through
(20), holds, with the finite-center qualifications
of §47. In particular for fixed sufficiently small
$\lambda$ the centers introduced in passing between
links have only a finite exceptional list. The fine
pair is $BC$. At the intermediate step away from
these exceptions the $\nu$ list is finite and
the $\mu$ list countable. Every restriction of a
nonconstant edge to its own intermediate continua
has these lists without exceptions.

On the initial conic $Y$ strictly decreases and
$X$ strictly increases. As in §57 the two piecewise
monotonicities extend over the formal passage.
Thus the proof at the start of §14 applies. In
detail $J_{b_0}$ increases weakly up to the first
$q$, and decreases weakly after the last, by end
comparison. On that terminal interval $J_D$ must
increase weakly because the other choice gives
the forbidden half-height comparison of §57.
Hence $Y$ increases strictly, and width on this
graph is locally Lipschitz at every positive
width by subtracting the two inequalities.
On the initial high piece and all complete high
excursions the same half-height test prevents
heights above $1/2$ if needed. Indeed a complete
excursion has both quadratics monotone in the
same direction, so one uses either its rise or
its fall. In particular $Y<1$ off $U$. Moreover
$$
     Y-X<0\quad(0<t\le\tau),\qquad Y+X>q
                  \quad\text{on the whole passage}.
$$
These are precisely the comparisons of §§14,17.
At the split itself and on the added initial
portion they also follow directly from the
conic.

In §55 the inequality $Y+X>0$ was not used in
the degree, marked face or angular arguments.
It can be dropped through the production of the
two marks. Thus we get the same chains with
$A,B$ reaching the respective $\lambda$ faces.
For each fixed $\lambda$ take the limit of these
chains, denoted by $Q^\lambda$. One can form it
first with actual limiting links interpolated
by N §3, the face components and the short
joining segments of §47, retaining witnesses
and times, and then take a Hausdorff limit as
the clopen mesh tends to zero. The corresponding
intermediate continua can approximate those
chosen limiting links arbitrarily closely before
this last limit. Use (17) with the pairs exchanged
on each intermediate continuum. There are only
finitely many links in each approximating chain,
so the union retains finiteness on the coarse
side. The face components have fixed center and
all the joining segments lie arbitrarily close
to the finite list at this $\lambda$. These are
the only departures from the exact fine equations
and line lists.

In $Q^\lambda$ we have (9) exactly. The position
and time limits as $\lambda\downarrow0$ have
both (10) and its reflection, since at $A=O$
the width of $P$ is $\mu$ and cannot vanish.
The rest of §17 then gives $M,K>0$ and terminal
$P,C$ at this mark. The bound $Y+X>q$ gives
$\mu,\nu>q$ uniformly, so the two upper times
cannot cross $\tau$. They cannot reach $U$ by
$Y<1$ off $U$ and (9). Thus both upper time
ranges are compactly inside the terminal piece.
The strict bounds in (20) follow. All these
conclusions about ranges and slack hold uniformly
for sufficiently small $\lambda$, by subsequence
compactness, and then on sufficiently late chains
and their intermediate continua. In particular
both upper slots may use one fixed compact
terminal height chart. This is the local setup
for the correction of §§18–19.

## 59. The terminal cap

Use the notation of §45 in the case $U>r$.
Normalize by $(X,Y)=(X_{\rm phys},U-Y_{\rm phys})/(U-r)$,
**reversing time** so the ordinary end $O$ is
$(0,0)$ and the cap tip $F$ is $(0,1)$. Assume
as in §46 that the formal conic continues on
both copies about the split time $z$, and is
genuine locally except at the split. We use
$$
 \begin{gathered}
   Y+X>0\text{ off }O,\qquad
   Y\ge1\text{ off }F\ \Longrightarrow\ X>Y,\\
   F_e=X^2-Y^2+2eY\ \text{nondecreasing near }O
                     \quad(e\ge1).
 \end{gathered}                                                   \tag{49}
$$
In particular $Y<1$ off $F$ suffices for the
upper condition. No monotonicity in the middle
is needed in this step.

**Theorem.** Under (49) the marks (9)–(10)
and the conclusion of §56 hold, now with
the ordinary end at the two lower marks.
One may use the coarse/fine labeling of §17.

We use the diagonal test[†](#ref-diagonal-passage)
D with the conic collar[†](#ref-conic-collar) L,
as in §§8–9. The upper end has no need of
a collar. We give details about passage between
the different actual tests since the conic
cut cannot be treated as an actual continuation.

### Cuts

Use the smaller box of §8, writing
$\lambda,\rho$ for the outer cuts near $0,1$.
Make all the generic choices of D §§2–4 also
for one additional cut $u<z$ on the terminal
conic, strictly within its continuation. Use
$i=u$ and $j=u$ as internal faces. The
preliminary lower inner record has no
$45^\circ$ root by the proof of §8, using (49)
in a sufficiently small window. At the upper
inner record there are no roots by the strict
increase of width in reversed order. Choose the
nearby generic inner cuts $t_0,t_1$ as there.

For $\theta\le45^\circ$ one has
$$
             Y_C-X_C\ \ge\ Y_B+X_B\ \ge0
$$
by the slope of $BC$. In particular $Y_C<1$
unless $C=F$. Thus at $i=1$ the angle is
strictly above $45^\circ$, since (2) of the
single-anchor test would otherwise give
$Y_C\ge1+X_B$. At $j=1$ use reflection. Keep
these strict angles for $\rho$ sufficiently
close to one.

On a mark at $u$ or $\rho$ the opposite position
cannot be on the cap conic. Indeed the high
branch $Y=e'+\sqrt{(e'-1)^2+X^2}$,
$e'=U/(U-r)>1$, is excluded by (49). If
$A,P$ lie on the low branch, their chord has
absolute slope below one, hence $Y_B<Y_C\le1$
by the preceding observation. Both are then at
positive physical heights, so the product
argument of §47 applies. Reflect for $B,C$.
Choose the cuts to avoid $2L(X)=r+U$ in
physical coordinates. This works on the full
box including $a=0$ or $b=0$. Consequently no
nonconstant principal continuum in the full
box can contain such a marked tuple. Indeed
a generic mark on any candidate assignment
would have to use the conic by D §2.

The face arguments of D and the assignment
lists of D §1 apply to the formal passages.
For clarity, an interval of a moving projection
contains an ordinary subinterval avoiding the
split. For simultaneous localization of the
moving projections use the ordinary-interval
argument in §46. An interval on one support
crossing the split is injective: near this
time it is already an injectively traversed
conic interval, and a return would repeat a
subarc. Include the supports of both reflected
passages and the whole conic in the lists.
In the exceptional-opposite choices of D §2
one can also list the two split positions.
These choices impose no condition on continuations
off the formal passages.

### The three cells and the final cell

Divide at $i=u,j=u$ as in §47. Use either
ordinary orientation in the cell $i,j\le u$,
the original one when $i\le u\le j$ and the
reflected one when $j\le u\le i$. The orders
put the earlier slot on the split side before
the cut too. Thus each cell uses only actual
passages, with the exact conic windows of §46
and the intended fine pair after exchanging
labels as needed. No nonconstant link in
these cells can meet the walls adjacent to
the last cell $i,j\ge u$, since both upper
positions then have exact adjacent conic
windows in the chosen orientation. Around
these walls there is a fixed relative
neighborhood with the same exclusion. The
other slot on the unbroken conic can be at
the width of the split.

The last cell of the **smaller** box can be
disposed of as in §46 whenever compatible
continuous signs are given on its boundary
roots. Only the simultaneous changes need
checking. A pair of opposite changes is
excluded by the chord and product argument:
one of the lower slots would have to be on
the axis. Both lower slots at $z$ would
put all slots on the same conic. When
$i=j=z$ write $w,v$ for their common width
and height. At a lower width $x$ the lower
height must equal
$$
                         v-\sqrt{4w^2-(x-w)^2}.
$$
No sufficiently small positive lower time
can satisfy this. Otherwise $v=\sqrt3 w$
and the indicated graph has derivative
$-1/\sqrt3$ at zero, contradicting $F_e\ge0$
there. Thus this compact locus misses both
lower cuts $\lambda$ for sufficiently small
$\lambda$, and misses the other faces by
the inner-record and cut choices. The
subdivision faces in §46 are zero-dimensional,
so constant signs on the unavailable parts
suffice. In the collars below we will omit
the last cell altogether.

## 60. Boundary classes at the terminal cap

Use D's first quotient on the boundary $L_\partial$
of the smaller box only. For the three cells allow
network links meeting this boundary from within
a single cell, with its chosen orientation as in
§59. Include their images by reflection. For
$45^\circ$ permit the whole extended domain of
§61 as in §8, including either collar separately.
In applying D §4 take also the cut $u$ as a mark
to be avoided outside the finite list $\Phi$.
This is exactly the same argument with independent
opposite-cut choices. Enlarge $\Phi$ symmetrically
by the finite list from §47 for the faces at $u$
on the whole domain including the lower collars.
All additions to the list there come from lines
carrying segments. Include $45^\circ$.

Write $M$ for the roots on the two cut faces at
$u$ in the three cells. Use the component quotient
of $M$ from §47 on each domain under discussion.
Every component has fixed angle and center. At
the walls $i=u,\ j\ge u$ or $j=u,\ i\ge u$ it
is a point since the other upper position is
on the nonlinear branch. We make one addition
to D §5 in forming the exceptional sets
$Y_\phi$ before taking closure. Include a
representative of $L_\partial\cap M$ of angle
$\phi\in\Phi$ if its component in $M$ is
nontrivial. Permit the larger domain here
as well. Such representatives, including their
limits, are on the generic conic cut, with **no**
principal continuum through them. Thus their
classes in the first quotient have just one
angle. They satisfy D §6 immediately. In
particular none can affect the alignment
test there for a class on a principal continuum.

D §§5–8 and the modifications in §8 now give
the same compact zero-dimensional quotient
$Y'$ of $L_\partial$. In fact the proof of
total disconnectedness off the exceptional
sets needs only the second rule of D §5
concerning ideal face components. The
alignment proof in D §6 for an ordinary network
link is local in its actual cell. If the
cell used the other orientation, undo that
reflection first and use the choices on the
reflected marks. For the two critical angles
of D §7 any required alignments are obtained
in the smaller box. The additional $45^\circ$
set is disjoint from the other groups by the
argument of §8 since no angle $0^\circ$ or
$90^\circ$ is possible even with the lower
collars: both upper times are strictly between
zero and one.

### Saturated indices

We verify the zero index of every saturated
clopen set of $L_\partial$. If the two
prescribed signs gave odd index, try extending
them to the component quotient of $M$ in the
smaller box as in §47. A sign is prescribed
on a component by a boundary representative
in it or by any link in an available cell
from the boundary to the component. No single
link joins contrary boundary signs by D §§4–8.
If clopen separation respecting all the edges
of §47 were possible, extend the signs to the
remaining domain, using §59 for the last cell.
Additivity and N would give a contrary link.
Thus there must be a chain as in §47 between
the two boundary signs, allowing a single
face component and possibly constant links
at the ends.

We spell out the effect of this conclusion.
Every nonconstant constituent reaching $M$
is a network with the marked angle equal to
its common angle. In the chain limit the two
end links and the intervening components have
one common angle $\phi$ by §47. An endpoint
reached on a constant end link is either on
a nontrivial face component of $M$ or on an
ordinary network link already. Indeed if its
component is a point, the nearest nonidentity
edge has a limiting link through this very
point. Those links have size bounded below
since they leave a fixed conic window in
§47. If there is no edge, use the other
end link instead.

For $\phi\in\Phi$ both boundary members
therefore belong to the same collapsed
set by the definition above. Outside $\Phi$
there are no nonidentity edges. Moreover a
nonconstant end link from the boundary cannot
reach the other cut by D §4. With just one face
component, a change of an adjacent marked
position on its bisector would put that
mark on a listed line, specifying an angle
in $\Phi$. Thus the boundary mark stays
fixed as the opposite of the conic cut,
and the boundary representatives already
have an ordinary mirror identification.
To be explicit, if the boundary mark itself
is adjacent to the conic cut, motion on the
bisector must move it. The two remaining
positions move together by midpoint. This
proves the asserted saturation, a contradiction
in all cases.

### Localizing at one fixed class

The only fixed classes are the $45^\circ$
group and the invariant principal classes
of D §8. None reaches the upper cut $\rho$.
There can be no principal connection there
by §59, and a network at that conic mark
has exactly its common angle, whereas the
upper marked angles are strictly separated
from $45^\circ$. The same exclusion applies
to the other rules defining $Y_{45}$. Inner
marks are excluded as in §8: to get from the
nearby lower inner cut to $45^\circ$ along
a principal connection one would have to
cross the preliminary width record on a
line or a nonzero level of (7), impossible.
For invariant assignments use L §4 and D §8.

No fixed class meets the closed part
$i,j\ge u$. Indeed neither upper position
can move on a principal continuum locally
there, since this would require its opposite
on the conic and the product argument puts
the other pair on the axis, impossible with
the outer cuts. At least three positions
would have to move. A fixed-angle family
on a boundary face there is constant too:
fixing one lower position gives finitely
many choices of its upper opposite, then
of the other upper position along its line.
Upper marks have already been excluded.
At the wall there is also no approach by
the added network links or nonconstant
$M$ components because of the two conic
windows in §59. All these local checks use
relative neighborhoods, and the closed
cutoffs are held fixed.

Thus every fixed class has only the two
types of lower marks, $a=\lambda$ on the
left and $b=\lambda$ on the right, disjoint
by the choice in L §5. Apply the index
argument of D §8 to obtain (8) on the
shared boundary, with $N_m$ shrinking to
one such fixed class. These sets avoid the
closed last cell, upper marks and inner
marks. The index counts of their two parts
are therefore unchanged when the last cell
is omitted, by the boundary formula in L §6.

## 61. The two lower collars with internal faces

Adjoin the lower collars, $a\le\lambda$ or
$b\le\lambda$, using the actual short extensions
at the ordinary end and keeping the opposite
lower slot in the smaller range. Use the
off-support rule of §8. No upper extension is
made at $\rho$. Retain the three cells of §59
and keep only $i\le u$ or $j\le u$. The exposed
walls of the omitted cell are now unwanted
faces along with $\rho$ and the inner marks.
The ideal union uses $a,b\ge0$. The full
extension of the lower collar of a given side
is used in each cell, in the orientation of
that cell. In particular a reflected test
uses actual continuations at the exchanged
visits, with labels and angles restored after
reflection. When the left or right continuation
is important below we will specify which
cells can meet the relevant class.

We need the following form of the count in
§9. At fixed sufficiently large $m$ there is
one of the three events of §9, either on
a single ordinary link or by connections over
$M$. Event 3 requires the connection to
touch $N_m$ as well as both extensions.
For a single collar the corresponding assertion
is a connection from its part of $N_m$ to a
different shared label, an unwanted face or
its own extension. In either assertion one
can retain a tree with at most three specified
incidences, connected by ordinary links and
the face components with vanishing errors
of §47.

### Verification of the count

Here is one precise way to keep the incidences
when different cells use different actual
passages. Partition the component quotient of
$M$ on the indicated ideal union into finitely
many clopens. Mark incidences on the shared
boundary with the three labels of §9 and
on the other named faces with their own labels.
Use disjoint small closed neighborhoods of
the compact preimages of the partition and,
separately, of the shared boundary labels.
Make every relevant root interior to its
neighborhood. At late fixed mesh stages take
the component space of the recorded first-limit
roots in each cell on the whole indicated
union, including its collars. Group components
incident with a common partition piece of $M$.
Here use roots on the interface or sufficiently
near it, with the incidence just specified.
Give a piece of the partition itself every
named label met by its ideal roots on $M$.
For the interface one can use closed
near-incidences with tolerances tending to
zero. For an actual extension, require the
**exact extended face** at this stage. The
only other way to acquire its label is
directly on $M$, at the ideal end parameter,
where the conic-cut angle is already exact.
All these prescriptions use compact sets.

If there is no asserted connection, give
all components touching $N_m$ through these
groups the left or right labels of the
argument in §9. In detail give a group
meeting one actual side that side's label,
and assign either side to a group meeting
neither. No such group reaches an unwanted
face or the complement of $N_m$. Use clopen
separation preserving these conditions,
assigning any remaining components meeting
$N_m$ but no partition piece in the same
way. This is possible since the finitely
many grouped partition incidences use
disjoint compact sets of components, and
a component in none of them is subject to
only the ordinary compact prescriptions of
§9. All other components may be given a
third label. The label on each interface
piece agrees on its incident components.
Use the two labels of the single-collar
degree if only one collar is involved.

We explain why this supplies one count on
the polyhedral union even though the cell
tests are different. After the clopen
extensions to the recorded data, pass to
late actual problems as in N §2. In a thin
neighborhood of the internal interfaces
replace the three test functions by the
common ideal test, clamping any extended
parameters to the original ends for that
test. Use linear interpolation to the
cell tests in this neighborhood and use
the ideal test on the interfaces themselves.
All maps are uniformly close, in the two
limits. For the fixed partition the
neighborhoods and errors can be chosen so
that every root during the interpolation is
in a unique prescribed interface neighborhood,
with the label of that partition piece.
Indeed use compactness on $M$ first, taking
the widths and errors smaller than the
incidence tolerances. If at the edge of
this neighborhood an original cell root
could have a different label, it would
have the corresponding near-incidence
already at the first limit, by the same
compactness with slack. The same observation
applies to its named boundary incidences.
Equivalently, extend the labels as real
functions in the cell and set them equal
to the interface labels near the interfaces,
interpolating in an overlap where all the
root labels agree. Only the near-incidence
conditions require thickness. They can
be required on slightly larger closed
neighborhoods before taking actual problems.

Now perturb this one continuous map on the
union generically as in §9. All labels persist.
There is no interface contribution. Count on
the two collars and the retained portion of
the smaller box. On the shared boundary
the counts for $N_{m,L},N_{m,R}$ still equal
their ideal indices by uniform approximation
and separation, since the sets miss the
other faces. The three zero counts of §9
contradict (8). In the single-collar case the
same contradiction uses just its one index.
This proves the required connection.

With the partition fixed choose a minimal tree
of incidences giving the event. The first type of
vertices are the ordinary first-limit components,
and other vertices are partition pieces.
The number needed is bounded in terms of the
finite partition since paths never need to
visit a partition piece twice. Let the mesh
stages tend to infinity in the indicated
order, using vanishing incidence tolerances.
Retain the limiting links, allowing points,
and the named witnesses. For each partition
this gives a finite tree, with matching
representatives allowed anywhere over the
same partition piece. Then refine with
partition mesh tending to zero.

### The resulting chains

If the connection uses a cut and no single
ordinary link suffices, the analysis is as
in §47. On each path between named witnesses
one has incidences with $M$. Between distinct
partition pieces they use nonconstant
networks and a common angle at both ends,
from the finite list in §47. At one piece
all its representatives can be joined with
vanishing errors by face components. For
three representatives this follows just as
for two, by taking limits in one component.
So the angles along an entire tree agree in
the limit: edges between different pieces
have exactly the same angle at fine enough
partitions by the finite list. At the ends
or at a branch take limits of the finitely
many incident links as in §47. If there is
only one piece, use the limiting angle of
its face component. At an end carried only
by this component the angle is already
exact. Every nonconstant end link meeting
$M$ uses the common angle, with the usual
N §3 connection at its other witness.

Any such connection from $N_m$ to a
different shared class, an unwanted face
or an actual extension has angle in $\Phi$.
Indeed if it uses a nonidentity edge this
follows already from §47. Otherwise a
nonconstant ordinary link from a shared
mark reaching $M$ is covered by D §4,
and a trivial incidence on $M$ either
reaches a nonconstant link at the same
representative or uses a moving component
there. In the latter case the argument of
§60 applies. Unless the angle is on the
finite list, the moving component stays
on the original shared mark with its
opposite fixed. It can reach neither another
mark nor an actual extension by D §4. Any
subsequent link there would again have
a shared witness. These alternatives also
apply to one collar, and to a path
restricted to two of the named witnesses.
When a common angle is obtained through
the cuts, it is the angle of an ordinary
network incident with the initial shared
class or of the added $M$ representative
of §60.

## 62. The two actual lower marks

First suppose the selected fixed class of
§60 is invariant principal. Use §61 separately
on the two collars. Follow D §9, with the
following checks.

* A principal link establishing the event
  cannot pass through the cut by §59. Its
  shared representatives already belong to
  one principal class. For an unwanted or
  actual witness take limits as $m\to\infty$.
  The limiting link is still nonconstant by
  separation. The upper outer and exposed
  walls are impossible by the conic marks
  and the inner faces are excluded by the
  record argument of D §9. Its extension
  argument at the actual lower end is
  unchanged.
* On a network connection take one common
  angle by §61 and D §4, fixing it as
  $m\to\infty$ by the finite list. A limiting
  representative on $M$ is impossible for
  this principal class. Thus there is an
  actual nonconstant network at the
  approaching shared representative, even
  when the connection later uses the internal
  cut. The fixed-angle purity proof of D §6
  gives alignment on this same assignment
  inside the limiting collar, exactly as
  in D §9. In particular it is the invariant
  fan there.
* Both upper times at all representatives
  of this fixed class are **strictly before**
  $u$. Otherwise a principal component
  connecting a representative to its mate
  would either move an upper slot on the
  cap conic or keep both upper times fixed
  at the same time there. The former would
  put the other pair on the axis, impossible
  at the starting member of the smaller
  box. Two fixed upper positions preclude
  nonconstant principal motion as in D §1.
  Use compactness to keep this separation
  at approaching witnesses. Thus in both
  collars the actual network reaching the
  alignment from the shared witness is in
  the **original orientation**, using the
  cell $i,j\le u$. The two mirror germs
  obtained in D §9 are genuinely present in
  $K$ with their indicated directions.
  The fan contradiction there applies
  without reflecting any extra germ.

The selected class is therefore over $Y_{45}$.
Apply the joint count in §61. For sufficiently
large $m$ the connection realizes event 3
and has common angle $45^\circ$:

1. A single principal link cannot have event 1.
   For the other events take limits as in §9.
   Its component through the shared class
   reaches alignment at $45^\circ$ by D §6.
   A terminal conic mark is impossible by
   §59, an inner mark by the record, and a
   moving actual mark by the through rule of
   §9. Indeed none of the aligned supports
   there has a vertical tangent on a nonlinear
   branch.
2. For networks suppose a different angle
   works for arbitrarily large $m$. Pass to
   a fixed angle from the finite list. At the
   limiting shared class D §6 applies to the
   initial network as in §9. If the incident
   representative is provided only by $M$,
   even its limiting class has no principal
   connection and has just that one angle.
   Thus the exclusion of differences less
   than $45^\circ$ in §9 still applies.
   Neither extreme angle is available.
3. At $45^\circ$ all shared incidences
   belong to $Y_{45}$, excluding event 1.
   Neither a nonconstant link nor a moving
   component of $M$ can reach the exposed
   walls by §59. The proper upper and inner
   marks are excluded as in §60, also if
   reached directly on an $M$ component.

Fix such an $m$. At a witness on an actual
extension the exact-direction limit retains
the mark as in §9. If it was already reached
at an incidence on $M$ the angle is exact
there. This gives $A=O,B=O$ in (9) at
respective witnesses. For a connection over
$M$ take the path in the finite trees from
one actual side to the other. Apply §47
to these edges and components, using the
limiting extreme links, the fine pair $BC$
and the finitely many exceptional centers
as there. A single ordinary link uses §10
directly. The ideal time bounds and orders
survive as in §47.

At $45^\circ$ we have $\nu,\mu\ge0$, with
equality exactly at $A=O,B=O$ respectively.
Thus $Y_P,Y_C\le1$ by (49). Neither can be
one: for $P=F$ the relation in (49) used in
§59 already excludes $45^\circ$, and similarly
at $C=F$. In particular (10) and its reflection
hold with $M,K,L>0$. This proves the theorem
of §59. The use of §56 on a low graph now
requires no varying outer cut, only the finite
exceptional list of §47. $\square$

Consequently the distinct-switch argument
in §§12–13 applies whenever the hypotheses
there on the lower and upper time ranges
hold. In particular one can use the three
separate conditions of §57 for $q>0$.
The common-switch argument of §§10–11 also
applies under its bounds. Whenever the
terminal piece crosses the split, its
injectivity and height order are those of
the **formal** arc. In the nonrepetition
argument of §7 use the actual unbroken
copy for both time intervals being compared.

## 63. Angular tests when the passage leaves the conic immediately

Use the immediate-departure hypotheses of §§52–53,
including the stage passages there, with **no**
monotonicity of the quadratic at the center of the
conic. Call the passage with the split but no added
interval the original passage. It uses the unbroken
copy on the left and the specified two visits on the
right.

**Claim.** The conclusions of §§55–56 and §§59–62
hold under their stated geometric hypotheses, with
no initial continuation of $Q$ on the conic. The
marks, time comparisons, and the tests on the
intermediate continua apply on the original passage.
The geometric hypotheses used after the marks have
to hold on that passage, including across the split
when required. We do not infer their extension
across it from monotonicity on $Q$ alone.

The version of §58 with $Y+X>q$ in place of
$Y+X>0$ is included, subject as there to the stated
terminal and lower comparisons. We give the
terminal version for this weaker bound in §65.

### A turn in two slots

Let $z$ be the time of the split. In the initial
case add the short conic interval of §52 to the
**two lower slots only**, in the terminal case
to the **two upper slots only**, reversing time
in the latter. In either case go from width $t$
to a common generic width $\kappa>t$ and back
to $t$. Take the whole addition, including its
turn $u$, between $z$ and the ordinary end in
time, leaving its cap-side endpoint at $z$.
Make room by a linear time change on a short
neighboring interval on the ordinary side.
Denote by $\pi$ the nondecreasing map of this
altered time back to the original time, constant
at $z$ on the addition. Take it to be the
identity elsewhere outside this short interval.
Take the altered interval of time and $\kappa-t$
tending to zero. Retain the other two slots
without modification.

Use the original time inequalities $a\le j$,
$b\le i$ in these parameters. There is positive
clearance from their equalities and both
degeneracies, uniformly for all sufficiently
small alterations. Indeed the four positions
converge uniformly to the original ones, where
the assertion is H §1. In particular replacing an
altered time by $\pi$ of that time preserves the
strict orders on roots. The same clearance holds
at the full ends with the fixed inner records.
Reflection still exchanges the two altered slots
and the two unaltered slots. Thus the fixed-plane
degree, or the boundary index of D, is unchanged.
For this assertion choose the inner and exterior
cuts away from $z$, first with their strict
margins on the original passage. The fixed plane
has no boundary root there, and both this and
the prescribed angle margins persist by uniform
convergence. Equivalently use the straight
homotopy in the two altered slot maps for the
fixed-plane degree. The cuts tending to the
ordinary end in the collar proof may of course
be made closer for each fixed alteration.

At fixed $\kappa$ divide the altered slots at
$u$. The side of the turn toward the cap tip
will be called the cap side. On the other side
each slot follows an added interval of $T$
toward the split and then the actual ordinary
passage, in the orientation away from the tip.
Use §53 to realize this slot, independently for
each copy. In particular the connecting conic
gate of width tending to $t$ occurs in the
correct shrinking visit window. A slot on the
cap side is available on the unbroken left
copy through the split width. As in §§55,59
there are now three available cells. Put a
sole cap-side slot on the left. By the order,
the unaltered slot on the right stays on the
ordinary side of $z$, since $u$ lies strictly
on that side. When both altered slots are on
the ordinary side of $u$, either orientation is
available. The apertures of the windows may
depend on $\kappa$.

The fourth cell has two adjacent conic slots.
In the smaller box of §59 or the cut box of
§55 neither unaltered slot can even reach the
split or the conic between it and the cap tip.
Indeed if it does, it makes a conic pair with
its opposite. In §55 the product identity of
§47 is impossible since the other altered slot
has positive physical height and positive
width. In §59 the argument of that section
at a conic mark applies to any position on
this cap side, again with strictly positive
widths. In particular there is positive time
clearance on the ordinary side of $z$ for the
unaltered slots throughout this cell.

Consequently we may subdivide just the two
altered slots of this cell on the two sides of
$z$ as in §53. On every available subcell both
conic windows are exact, so no nonconstant
link occurs. In the initial case the simultaneous
locus $a=b=z$ misses the exterior and turn faces
as in §55. In the terminal case $i=j=z$ has the
same exclusion by §59, or the sign extension
in §65 below. All subdivision faces have
zero-dimensional root sets by §46. At a wall
of the fourth cell one slot is in the free
turn window and the other on the unbroken copy.
The no-link neighborhood of §59 therefore still
holds in the three cells, also in their collars.

### Checks on the formal times

Here are details about repetitions in the use of
§§55,59–62.

* On each closed side of a turn a time interval
  mapped to a simple arc is injective. This holds
  separately on the genuine part of the walk and
  the conic part by absence of repeated intervals.
  A reversal at their junction would force an
  initial subinterval of $Q$ on $T$. On the cap
  side it is just an injective conic traversal.
  The unaltered copy also has this property, since
  its positions are the reflected or original
  positions of the unbroken walk. Thus on every
  **cell** D §4 and §47 have exactly the inverses
  they need. This includes the time inverse on
  an interval of a reflected free arc. The generic
  conic cut at $u$ is tested on the side of it
  in that cell. Leaving a window about it still
  costs motion on a fixed nontrivial subarc.
  There is no assertion uniform as $\kappa$
  tends to $t$.
* A principal continuum in the full box cannot
  move an altered slot through the turn. In
  fact any motion on an open subinterval of
  the added conic would prescribe $T$ for its
  opposite too. In §55 the other pair would
  violate the product identity. In §59 the
  argument there places the remaining pair on
  the axis, now allowing the full ends. They
  would be fixed, impossible on a nonconstant
  principal continuum by D §1. In making this
  argument localize to a moving part about an
  inner conic time by boundary bumping. Thus
  all the principal connections and their time
  uniqueness in D §§5–8 still hold. A line
  interval cannot cross a turn either. For a
  stationary slot keep its actual time, even
  if a second time has the same position.
* In the fixed-mark extractions of D §3 each
  moving interval has ordinary free patches or
  free patches on $T$. For its level argument
  one can split a candidate time interval at
  the turn. The two compact totally disconnected
  level sets still have totally disconnected
  union. Generic crossings on an added interval
  are supplied by its genuine conic passages.
  In all such extractions one can exclude also
  the finitely many junction times when choosing
  interiors of moving projections. This changes
  no support list, except to include $T$ itself
  and the indicated junction endpoints. In
  particular the fixed-angle and opposite-slot
  choices on free patches remain available.
* On each cell the finite-stage and two-mesh
  arguments work as in §53. A limit motion on
  the added interval, when on a support, fixes
  that support. Gate finiteness is needed only
  at each fixed stage. The interpolation of
  §10 is performed on individual cell links
  with their respective time inverses. All
  joins over $M$ compare **formal times**.
  A moving component of a cut face is a
  bisector slide in the remaining two slots.
  Neither of these can cross its turn during
  such a slide.

With these checks the constructions in §55 or
§§59–62 give the marked chains at each fixed
sufficiently short alteration. In the latter
proof the cell $i,j\le u$ is still used in its
original orientation for both of the actual
lower collars near an invariant principal
class. The fan argument of §62 thus uses
actual germs as before.

## 64. Removing the small turn

Keep the mesh and clopen limits at fixed cuts
and fixed $\kappa$ first. Then let $\kappa$
decrease to $t$, taking any outer cuts that
have to tend to the ends as in §§55–56.
Throughout this last limit put the altered
times back on the original passage by $\pi$.
Positions, times, and the identities (9)
now have errors tending uniformly to zero.
The limiting continua, including both marks,
are on the original passage. In particular
all choices of the lower excursion $E$ in §10,
of a last divider, or of a sweep between the
two upper marks refer to this limiting
passage. For the intermediate continua one
restricts by the projected times, which remain
continuous.

We check the uses of exactness before this
limit. On $BC$ only **one** slot has been
altered. If it lies on the addition then
$\mu$ is in a single short interval $J$,
tending to the value at the split of $Y+X$
for $B$, or of $Y-X$ for $C$. Indeed these
are the formulas (9), also up to a vanishing
error on the joining segments. Off this
interval and the exceptional intervals of
§56 the exact fine equations and countable
line cover hold in the original parameters.
In the other mesh order use $\nu$ instead.
In both cases we may also use the fine
time formula for its coordinate when testing
membership in the exceptional intervals,
enlarging those intervals slightly as in §56.

For §§12–13 this is exactly the permission
to omit coordinate intervals of vanishing
total length. On the remaining first visits
the differentiated functions are on the
original subintervals with their stated
monotonicities. A nonplateau value specifies
the same time and hence coordinate as before.
The omitted intervals affect only the length
integrated on the lower-bound side, and the
estimates can first be used on compact inner
ranges.

For the argument of §§10–11 use $m,n$ of
§56 on the true $C$ interval, on compact
inner intervals of the restricted limiting
projection. The inverse $s(m)$ there is the
one on the true low branch. At each $C$ time
with $m$ off the enlarged exceptions, the
center coordinates are exactly $m,n$ as
before. The proof by opposite strict orders
and the proof excluding a decrease of $s(m)$
therefore go through. To exclude a decrease
of $n$ while $Y_C$ strictly increases, choose
the first visits to the intermediate $n$
values as in §56. For the original finite
lists of exceptional centers use their
projections onto $n$ as in that proof when
neither slot is on the addition. For the
extra exception $m\in J$, the loss of
$n$ values on these first visits is at
most
$$
                    \operatorname{osc}_{J}s .
$$
In fact on that selection $m$ strictly
increases while $n=Y_C-s(m)$ decreases.
Take the oscillation on the represented
range, allowing the same vanishing
enlargement of $J$ for position errors.
It tends to zero by continuity of the
inverse. For clarity, on the entire
restricted approximating set $X_B-s(m)$
tends uniformly to zero, by compactness and
uniqueness in the limit. On the addition
we use only this fact and the single short
$m$ interval. There is no need to bound
the product of the number of exceptional
centers and the size of the added arc.
This proves the required order on the
limit and finishes the checks for §56.

### The corrected comparison

For §§17–19 use
[the corrected comparison](one-axis.md)
at **fixed** $\kappa$ and fixed outer cuts.
First take a final limit with both marks
to choose the enlarged projection intervals
as there. Assume the hypotheses of that
comparison on the original passage, with
the strict bounds (20) and the upper times
in a compact inner interval of the terminal
height graph. The bounds hold uniformly at
all late choices by compactness. On an added
lower piece use its separate analytic
parametrization. There is no interval of
constancy of $Y+X$ there. The correction
$\Lambda$ is simply the original one
composed with $\pi$.

If the upper slot $C$ is altered instead,
use its time $j$ and count intervals of
constancy of $Y_C-X_C$ in that time. There
are none of positive length on the added
pieces, so use the original $\Gamma$ at
the projected time. In particular
$y_*=Y_C-\Gamma$ uses the **actual**
altered ordinate before passing to the
limit. The upper interval is now a finite
union of closed pieces on each of which
$y=Y_C$ is strict in time and $X_C=g(y)$
is Lipschitz. On each added piece this
follows from $t>0$ and the conic derivative,
and there $\Gamma$ is constant.

Here are the only changes in the proof
of constancy of $W=y_*-s_*$. On each
upper piece the null-range argument of
§18 and the first level observation in
the corrected comparison still apply,
using its own Lipschitz graph and adding
a constant to its cumulative correction.
Take finite union of the resulting null
or nowhere dense compact ranges. On a
connected part where $\mu$ is fixed, each
nontrivial projected interval is still
one of the intervals counted in the
corrections, since it cannot use a
positive part of the addition. Thus the
argument by spanning a missing interval
of $W$ applies unchanged. This proves
constancy in the limit at fixed cuts.
As the turn shrinks these corrections
converge to the original ones by their
definitions and continuity. Consequently
the conclusion (23) is on the original
time range. This completes the proof of
the claim in §63. $\square$

## 65. Terminal cap with a nonpositive last divider

For the terminal normalization in §59 retain the
ordinary end at zero with distinct visits, the
terminal cap at height one and the hypotheses on
the split, allowing §§63–64. The following
weaker conditions suffice to produce the chains
through the two lower marks.

1. $Y<1$ off the cap tip. Near the ordinary
   end either $Y$ strictly decreases or $X$
   strictly increases.
2. Write $w>0,v$ for the normalized width and
   height at the split. If $v=\sqrt3\,w$,
   there is **no** square with both upper
   times at the split, both lower times
   equal and the indicated order. In fact it
   suffices to exclude the circular intervals
   described below.

In this version no lower bound on $Y+X$ is
needed to obtain the marks. In particular one
may use the strict bound $Y+X>q$ for $q<0$.
For $p\le q<0$ with the initial quadratic orders
of §17 the first local condition at the ordinary
end holds by that proof.

The lower inner records have no roots by H §1
when width increases, or by $Y_C>Y_A$ when
height decreases. The argument at $i=1$ only
needs $Y_C<1$ there. Indeed the contrary angle
would give $Y_C\ge1+X_B$ as in §59, and $C$
cannot be the same position as $P$. Reflect
for $j=1$. All the physical heights are now
positive, so the product argument at a conic
mark applies directly. The upper outer marks
are excluded on the fixed classes as in §60,
without the corner argument of §8. It remains
to justify the subdivision of the fourth cell
of the smaller box in §59.

When $v\ne\sqrt3\,w$, the same argument as in
§59 keeps the simultaneous locus off the lower
cuts. Otherwise let $Z$ denote the compact
locus $i=j=z$ on the roots of this cell. It is
disjoint from the turn faces, inner cuts and
upper outer faces. Its two lower widths are
$x$ and $2w-x$, at one common height
$$
             V(x)=v-\sqrt{4w^2-(x-w)^2}.
$$
This follows from (2). In every component of
$Z$ each lower time is uniquely determined
by its width. Indeed its time projection is
an interval on this circular graph. It
cannot cross the split, by the order and the
clearance from equality. In particular it
is on the ordinary passage and cannot repeat
an arc.

Choose $\lambda$ so small that $X(\lambda)<w$.
A component touching both lower cut faces
would traverse the entire range of widths from
$X(\lambda)$ to $2w-X(\lambda)$ on this circle.
At $x=w$ the height is $v-2w$. Taking that same
lower time on both copies gives the excluded
square. Thus each component meets at most one
lower face and meets it in at most one point,
by the unique time on the other slot.

It follows that **every** clopen sign
prescription on the exterior roots extends
to $Z$. Indeed the two prescribed compact
sets in $Z$ have disjoint compact images in
the zero-dimensional component space of $Z$.
Use clopen separation there. Take small
disjoint compact neighborhoods of the two
resulting parts of $Z$, containing them in
their interiors and avoiding contrary exterior
signs and the turn faces. For sufficiently
fine subdivision all unavailable roots are in
these interiors, and may use the respective
constant signs. This proves the required
extension, since the remaining new internal
faces have zero-dimensional root sets. The
collars in §§60–62 omit this entire cell and
require no further property of $Z$.

This gives (9) with both lower marks. At
$A=O$ its opposite is $(M,M)$ with $M>0$
by distinct positions. If $K=0$ in (10) then
$C$ must be the terminal tip and $P$ would
have height one also, impossible. The same
applies at $B=O$. This proves the assertion
about the marks.

If $q<0$, let $\tau$ be the last visit to
$q$. Suppose $Y+X>q$ everywhere, $Y-X<0$
before and at $\tau$ off $O$, and the
hypotheses on the terminal graph in §17 hold.
Then $P,C$ are terminal by (10) and (9), as
in §§17,58. Indeed they cannot cross the
divider and cannot reach the cap tip.
Consequently (20) holds with the same slack,
and the corrected comparison of §64 applies
under its hypotheses. In particular the
ordinary end is the end used for the lower
time interval in (23).

## 66. Excluding the circular obstruction at the ordinary end

In the terminal case of §65 suppose that the
physical tracks are $[0,b],[2s,d]$ and
$$
                  d/2\ \ge\ s+b/2\ \ge\ U ,
                   \qquad U<2s .
$$
Assume the monotonicities of §1 on the actual
ordinary passage off their respective switches.
Then condition 2 of §65 can be dropped, in the
sense that all sufficiently small generic lower
cuts admit the sign extension there.

Indeed suppose $v=\sqrt3\,w$ and take cuts tending
to zero with components joining the two lower
faces on the simultaneous locus. Pass to **physical**
coordinates, rescaled to $t=1$. Thus
$U=s+\sqrt3$, $s>\sqrt3$. The original ordinary
arc starting at $U$ must follow
$$
              (x,V(x)),\qquad
      V(x)=s+\sqrt{4-(x-1)^2},\quad 0\le x\le2 .                 \tag{50}
$$
To see this, the lower time interval starting at
each cut in §65 traverses the circular graph from
its width to two minus that width. Take a limit
of the far times. The whole interval from the
ordinary end to that limit follows (50), and
width is strict there by absence of pauses and
repeated arcs. This interval is on the actual
ordinary passage before the split, since its
end has width two and the split has width one.
In particular there is an actual continuation
at its far end, with the reflected copy available
as well.

### The outward motion at width two

Put $q_*=s+b/2$. If $q_*=U$, the whole open arc
has active function $J_b$ in $T$ of §1. Its
increment between the ends is four but its
derivative at zero is $-2(U-b)/\sqrt3<0$,
impossible by monotonicity. Here $b=2\sqrt3$.

For $q_*>U$ we first show that $J_{2s}$ is
nondecreasing on a neighborhood of the far
time in the **whole ordinary passage**. This
is the active function in $T$ near that time.
If $q_*>s+2$, use its positive derivative near
zero on (50). If $q_*=s+2$, use the positive
derivative at width one on its right. In the
remaining case let $x_1<1<x_2$ be the two
widths at height $q_*$ and set
$h=V'(x_1)=-V'(x_2)>0$. Between them $J_b$
increases weakly by the two end values. Its
right derivative at $x_1$ gives
$$
                x_1\ge(q_*-b)h=(2s-q_*)h .
$$
Hence the right derivative of $J_{2s}$ at
$x_2$ is $2(x_2-(2s-q_*)h)>0$, as needed.
Also $J_0$ is nondecreasing near the far time,
by its positive derivative from the left and
$d/2\ge q_*>U$.

Write a subsequent position as
$P=(2+\alpha,U+\delta)$. Then, for all
sufficiently short positive increments in time,
$$
 \alpha>0,\qquad
 -\frac{2+o(1)}{s-\sqrt3}\alpha
       \ \le\ \delta\ \le\
             \frac{2+o(1)}{U}\alpha .                            \tag{51}
$$
Indeed subtract $J_0$ and $J_{2s}$ separately
between these times, using the average width
and height in the differences. The two
inequalities force nondecreasing width. Its
constancy on any interval would give a pause.

### Two contacts on the same side

Use the residual $\mathcal R$ in
[Steps (32)–(35)](one-axis.md) with the
second contact $C=(\beta,V(\beta))$ on the **same**
side as $P$, for $\beta>0$ small. At
$(\alpha,\delta,\beta)=(0,0,0)$ the residual is
zero. Its linear part after division by four is
$$
 - (3+\sqrt3/s)\alpha-(s-\sqrt3)\delta
                 +(6+s/\sqrt3+\sqrt3/s)\beta .
$$
For example for $P-C=(u,v_1)$ the derivative
of $\lambda(u,v_1)(v_1,u)$ at $(2,0)$ is
$(s\,dv_1,du/s)$ and $V'(0)=1/\sqrt3$.
At the far time of (50) the residual is
strictly positive for small $\beta>0$.
At a nearby time in (51) it is strictly
negative for sufficiently small $\beta>0$
relative to $\alpha$.

This is impossible. Use a short open time
interval about the far time for $P$ and an
open interval $0<\beta<\beta_0$ on (50) for
$C$. On their product the simultaneous
positions of Steps (34) never occur. Indeed
they would require displacement $1+\beta$,
thus $|V(\beta)-s|=\sqrt{4-(1+\beta)^2}< \sqrt3$, contrary to (50). All other zeros
have the local weak sign rule there. To check
its use at this end of the displacement
range, at the limiting pair the lower conic
positions are $(-1,s),(1,s)$ with nonzero
diagonals of slopes $1/\sqrt3,-\sqrt3$.
Both are transverse to their respective
conic tangents by their signs. Midpoint
elimination is regular. The same clearances
therefore hold in the whole short rectangle.
The proof of the rule only requires that
**both** moving time intervals and their
reflections are available. At a nonsimultaneous
zero one may reflect and exchange labels to put
the contact away from the split on the right.
It imposes no cyclic order or requirement
that the two moving intervals be on opposite
sides. Here the intervals are disjoint on
the same ordinary passage, with genuine free
subarcs available as in that proof.

The residual has no open rectangle of zeros
by Steps (32). Therefore the two local weak
signs give disjoint open sets covering a
connected rectangle. This contradicts the two
strict signs, proving the exclusion. $\square$

## 67. Keeping the actual lower extension on one link

Continue in the terminal normalization of §65
with $p\le q<0$. We explain how to obtain the
local conclusions of §§21,23,27–35. There
is no assertion here about the winding at the
remote end used in §22.

Suppose the lower inner record test and the
sign extension of §65 hold. Use $Y<1$ off
the cap tip, $Y-X<0$ off $O$ through the last
divider $\tau$ at height $q$, and a strictly
increasing terminal graph of width $g(y)$,
locally Lipschitz at interior heights. It is
the **original** terminal graph, including
the cap. The split is at positive height by
the gap in §45, also in the version (37) of
Steps. Indeed $U>r$ gives $U>2s-r>s$ in
physical coordinates. The two visits at
the ordinary end are distinct.

We need the mesh order with $AP$ fine and
the actual continuation at $A$. At an
ordinary-end witness $A=O$ of exact angle
$45^\circ$ we have
$$
 P=(M,M),\qquad C=(-K,M+K),\qquad M,K>0 .                      \tag{52}
$$
Both upper times are terminal and $i<j$ by
the hypotheses. On the full compact locus
of such witnesses in the original box these
inequalities have slack. In particular their
upper times lie on a compact inner terminal
interval. The only case requiring this
observation is when that locus is nonempty.
For the small turn use the same conclusions
up to uniformly vanishing errors, by compactness
as the alteration shrinks.

### One internal interface

For this test merge the cells of §59 into the
following two closed regions, with the last
cell still treated separately:
$$
     i\le u\quad\text{with arbitrary }j,\qquad
     i\ge u,\quad j\le u.
$$
The first uses the original orientation and
the second the reflected one. The only internal
interface in the retained region is now
$i=u,\ j\le u$. Denote its ideal roots by
$M_{\rm cut}$. The remaining walls at the
fourth cell are exposed as in §61. This is
the division both in the smaller box and for
the subsequent collar count.

Indeed if $i\le u$ then $b\le u$, so the two
slots on the right are available. The left
slots use the unbroken copy. With a conic
continuation on the walk this already suffices.
For immediate departure, in the $C$ slot
realize the added interval by an actual return
at the turn. Start on the ordinary side and
use the gate of §53 in its specified shrinking
window on the left. Go out on the conic to
width $\kappa$ and back, continuing toward the
cap tip through the genuine left split. One
may choose a free interval about $\kappa$,
reversing the actual path within this interval
with **no join at the reversal**. For example
go to a first attainment of its width in
the short last conic piece and traverse the
same piece backwards before continuing. The
other joins use the generic choices of §53.
A join on an exactly retraced path can also
be replaced by two independently chosen nearby
generic conic joins on the two passes. Uniform
approximation in the formal times follows by
the trimming in §53. In the second cell there
is no such return within a slot.

Here are the checks for using §§60–62 with
this division.

* Use $M_{\rm cut}$ for the component quotient
  and its incidence trees. Include also the
  reflected contributions to the definition
  of the exceptional sets in §60, so the
  boundary quotient retains its involution.
  The two ordinary test regions themselves
  need not be exchanged by reflection.
  The proofs on the internal face now use just
  the one mark $i=u$, with the opposite $A$
  on the unbroken copy in the first region.
  Near the exposed walls there are still two
  exact conic windows, as in §63.
* In the merged region the time inverse on
  an arbitrary simple arc in the $C$ slot
  could fail at the added turn. No interval
  on a line can cross that turn. Neither can
  a moving projection of a principal connection,
  by the product argument of §63. In particular
  this covers every interpolation bridge of N §3
  when all times have reached their formal limits.
  In the intermediate interpolation only the
  $AP$ times need exact inverses, and neither
  crosses a turn.
* In the fixed-bisector argument of D §4
  there is one further possibility. A reflected
  opposite arc crossing the $C$ turn reflects
  part of the marked patch exactly onto $T$.
  Choose each free mark patch on a line, a
  conic or with no subarc on either, as in D §2.
  Only a conic can occur here. Two prescribed
  nonlinear conics yield finitely many directions
  of reflections mapping one onto the other,
  by their centers and axes. Include these
  directions and their transforms in $\Phi$,
  using the corresponding countable list for
  all candidate conics before making the generic
  choices. Outside $\Phi$ the opposite inverse
  is thus still injective. All other fixed-mark
  arguments work as in §63.

The subdivision in the omitted cell, including
the possible circles of §65, is unchanged. The
index of the fixed class still has support
strictly outside that cell. For an invariant
principal class both upper times are strictly
before $u$ by §62, so its analysis still uses
the original orientation. This verifies the
count with the merged region. In particular
any chain over $M_{\rm cut}$ has the common
angle conclusion of §61, since it uses only
the cut at $P$, a free nonlinear mark with
opposite off $T$.

### The link leaving the actual side

In the joint count of §62 take the path in
the incidence tree from the $A$ extension to
the $B$ extension, keeping the common angle
$45^\circ$. At the cut we have
$$
                         X(u)\ne Y(u):
$$
choose the generic conic width to avoid the
one possible equality. Hence **no incidence
on the cut can supply the actual $A$ label
at this angle**. Such an incidence would have
$A=O$ so $P$ would satisfy (52). This
exclusion applies to the whole component
of each cut representative, since its
opposite and angle are fixed. It applies
also on passing from the finite partitions
to these components, by compactness with
the cut fixed.

Thus the path starts on an actual first-limit
component reaching the exact extended face.
In travelling to its next incidence, either
there is no cut and it reaches the other
actual extension, or it reaches $M_{\rm cut}$.
The limiting link is nonconstant. Indeed
separation at a cut follows from the preceding
exclusion, and for the two actual faces from
(52). More explicitly a constant end link at
the extension in §61 would itself be the cut
representative at $A=O$ in the common direction.
If there is no cut the two end positions
cannot both be the ordinary tip. On a
nonconstant end link all the relevant
direction conclusions of §62 apply. The cut
witness belongs to the limiting exact set:
a nontrivial connection from it on one
assignment would require the cut conic in
both opposite slots. At the other actual
extension use the through rule as in §62.
In either case the next incidence therefore
gives a **strictly positive $A$ time** on the
limiting exact set.

At the actual $A$ extension the limiting
exact set reaches the visit by the same
through rule. This witness cannot be supplied
by the reflected region $i\ge u,\ j\le u$:
it would contradict $i<j$ in (52), also
for every sufficiently small alteration by
the slack there. Thus this is a single link
on the original orientation, retaining the
actual $A$ side. The argument also gives
positive separation of that side from the
exposed walls at exact angle. The two upper
times at such an incidence have strict order,
and reaching a wall of the omitted region
with $i\le u$ would require $i=u$.

All assertions here concern the chosen link,
not just the formal representative of the
chain after gluing. They follow by first
taking the end links of the finite trees as
in §61 and then their limits as the clopen
mesh shrinks. Use diagonal sequences preserving
the specified end incidences. Exact extension
incidences persist since the actual end label
requires this at the fixed stage. Only the
alternative direct label on a cut component
would not give such a witness, and has just
been excluded.

## 68. The fine interpolation at the ordinary visit

Use the end link of §67. As in §21 hold a
short extension at $A$ fixed in the limit
with $BC$ coarse and $AP$ fine, with its
length tending to zero along the coarse
stages. This choice can be made already in
§61 at each fixed partition. Choose the
lengths with the stated accuracies before
letting the fine stages tend to infinity.
The restrictions on the extensions use only
eventual accuracy in the two limits. For the
end links on refining partitions take diagonal
choices of coarse stages and then arbitrarily
late fine stages at each. The end link has
positive scale, so N §4 gives the exact
direction $45^\circ$ on the fixed-stage
networks after these choices.

By §67 the intermediate exact interpolation
of N §3 contains positive $A$ times, bounded
away from zero for these late choices. It
contains time zero as well. Otherwise the
actual extended-face witness reaches the
exact direction through the visit on one
aligned assignment. Indeed use N §3 in the
fine limit, where the $A$ time projection
of this connection covers the whole interval
between the negative extension and a positive
time. This is the impossibility in §21, since
the through rule H §3 excludes both lines
and nonzero levels (7) through this visit.
The interpolation is on this single component
at each stage, so the lists in (17) have
**no gluing exceptions**.

### The upper graph for $A$ close to zero

When the conic continues on the walk, (52)
and compactness put all represented $P$
times at this visit in a compact inner
terminal interval, as required in §16.
We check the same assertion with the added
turn, where $P$ could in principle follow
an added arc on the wrong graph. It will
suffice that in a small neighborhood of this
visit the intermediate $P$ positions belong
to the original graph. Widths in the next
paragraphs are in the normalization of §59.

At an exact tuple with $A=O$, the fine $P$
has $X_P=Y_P$. Thus choose the added interval
so short that it contains no such position
except possibly at its initial width, the
split itself. If the split has $v\ne w$,
the assertion follows at once by compactness.
Suppose $v=w$. At the original mark with
$P$ at the split, (52) puts $C$ strictly
farther along the terminal graph, on the
inner conic at a **strictly smaller** positive
width. Indeed $Y_C=v+K$ is strictly larger
than $v$. By compactness these positions are
in a compact interval of the punctured
cap between the tip and the split. Use
exact conic windows with slack on that
interval in the coarse $C$ slot. Thus any
original exact-direction mark near $A=O$
with $P$ near the added interval has $C$
in these windows, for sufficiently small
alterations and sufficiently late coarse
and fine stages. This follows by taking a
contrary sequence back to (52). It uses
only marks, before any bridge interpolation.

Fix such an alteration and late coarse
stage. A member of the fine limit of actual
exact-direction marks in this neighborhood
cannot have $P$ in the punctured added
interval. For each **fixed** width there,
the sufficiently late fine stages use an
exact conic window at $P$ too. A moving
first-limit component cannot enter the two
adjacent exact windows by §46. This is a
local assertion at the given width. There
is no need for one fixed punctured window
uniform in its distance from the split.

Nor can an interpolating arc of N §3 add
such a member near $A=O$. If the position
is not itself a limit of marks, use a
nonconstant interpolation from a bridge.
A punctured added $P$ time belongs to the
projected interval on the bridge. Therefore
its principal assignment has $P$ on $T$,
and hence $A$ on $T$, impossible near $O$.
For precision, at the approximating stages
localize a moving part on that assignment
to a small inner window of the added conic
about the indicated time. This is possible
by the connected time projection on the
bridge, or by approaching its endpoint.
A moving one-gate part there either moves
$P$ on this very conic or fixes $P$ at a
generic gate of this conic. This proves the
assignment assertion even if the $P$ motion
vanishes in the fine limit. The interpolation
keeps the same two supports, as in N §3.
Interpolation arcs of diameter tending to
zero contribute only limits of the marked
set. This proves the desired exclusion.

Consequently in the intermediate continuum
near time zero all $P$ positions are on
the single original terminal graph, even
if a represented time is exactly at the
split. The graph is available on an open
height interval by the assumed original
terminal order. This verifies (18), without
any assertion of a true through passage on
the split copy.

## 69. The two ordinary visits for a terminal cap

Continue in §§65–68 with $p\le q<0$. We claim
that the two designated germs at $O$ satisfy
$$
                           Y=-X .
$$
Use the following hypotheses.

* The cleared angular chains of §§65–68 are
  available, with the hypotheses for (20) and
  the corrected comparison of §18 in
  [Steps, “Keeping the diagonal comparison
  across finitely many cuts”](one-axis.md).
  The original terminal height is strict and its
  width graph locally Lipschitz as in §67.
* $J_{d_0}$ is nondecreasing from the last $q$
  to the cap tip, with $d_0=U/(U-r)$. The
  unbroken cap has the genuine through
  traversal at the left split $m'$.
* Height strictly decreases initially. There is
  an off-axis departure at $b_0<0$ with $-b_0$
  interior to the opposite vertical traversal
  as in §15.

These conditions are adapted to the physical
tracks of §66. In that application
$$
 b_0=(U-2s)/(U-r),\qquad
 c_0=(U-b)/(U-r),\qquad d_0=U/(U-r).
$$
We have $c_0<-b_0<d_0$ by $q<0$ and $U>s$.
Use the maximal vertical traversal at $b_0$
for the departure. At its maximal end the
other side goes off the axis arbitrarily
early by injectivity on line intervals.
The initial strict decrease follows from
(23) as in §19 with the indicated correction.
Indeed for a common switch a positive
width change on a descending diagonal must
occur on the initial piece, forcing $J_{d_0}$
nonincreasing there. For distinct switches
such a diagonal requires a strict drop of
$S$ above $p$, so $S$ is nonincreasing
initially by absence of peaks. In both cases
$J_{b_0}$ is nondecreasing initially by the
end comparison at the first $q$. Subtraction
and absence of pauses give strict decrease
of height.

The second hypothesis actually forces the
conic continuation before the split. In
physical coordinates
$X_{\rm phys}^2-Y_{\rm phys}^2+r^2$ is a
positive multiple of $J_{d_0}+(d_0-1)^2$.
Near $m'$ this expression is nonnegative
on the walk by [O §21](attachments.md)
and the genuine through traversal. It is
zero at the split. Hence it vanishes on an
initial portion of the motion away from the
cap at that contact. Reflect to the other
designated copy. Thus the formal graph
already follows the conic across the split,
without a backtrack. We only need the cut
$u$ in a short free patch before the split
on the right, and exact windows on the
unbroken copy. In particular the cut can
be chosen in the indicated continuation.
Use §§59–62 with the merged cells of §67.

First use $AP$ fine. By §§67–68 the actual
extension and a positive $A$ projection
occur on one link, with (17) and (18).
Thus §21 gives the designated sides
$$
                    (\pm x,-v(x)),\qquad x\ge0 ,
$$
where $v(0)=0$ and $v$ is strictly increasing
and Lipschitz, and the assertions there about
the actual continuation at $A$. Suppose
$v(x)=x$ does **not** hold initially.
To apply §§23,27–35 we need the same result
for the actual continuation at $B$. It does
not suffice to reflect the test just made,
since at the internal face $i=u$ a mark with
$B=O$ could use the reflected continuation.

### What the wrong visit would force

Repeat with $BC$ fine, keeping the same cells.
As in §68 keep the short actual $B$ extension
fixed while taking the fine limit, shrinking
it only with the coarse stages.
Use the glued continua of §§47,61–62, with
both lower marks. Write $Q$ for their final
continuum at angle $45^\circ$. As in §§17–18
write $b$ for the time of $B$, $s=X_B$,
$y=Y_C$, and now set
$$
           z_1=Y_P,\qquad H(z_1)=z_1-g(z_1).
$$
Suppose a witness on $Q$ has $b=0$, $i\ge u$.
Write $L$ for its $y$. By (9),
$$
      L=H(z_1)>0,\qquad
      y=H(z_1)+s\ \text{ on }Q .
$$
The corrected comparison gives
$$
           b>0\text{ sufficiently small}\quad
                       \Longrightarrow\quad y>L .             \tag{53}
$$
Indeed $y_*-s_*$ is constant on $Q$ and
$y_*$ is nondecreasing in $y$. Initially
$s_*$ is strictly above its starting value at
each positive width. Otherwise the removed
diagonal intervals would have full length
between zero and that width. By absolute
continuity of $v$ and $v'=1$ on those
intervals, this would give the excluded
initial diagonal.

Choose a slightly earlier cut $i_-<u$ in
the same free patch, still in the conic
continuation, and put $z_-=Y(i_-)$,
$\ell=H(z_-)$. Thus $\ell<L$ since $H$ is
strictly increasing on that conic graph.
Fix $\ell'$ strictly between these numbers.
Take $\delta>0$ so small that (53) holds
up to $\delta$, and $s<\ell'-\ell$ for
$0\le b\le\delta$. Shrink it also below the
$B$ time of the mark with $A=O$.

We claim there is a continuum $Q'$ in $Q$
with $0\le b\le\delta$ joining the indicated
witness to a point with
$$
                        b>0,\qquad i\le i_- .                  \tag{54}
$$

Here are the mesh details of the claim. In
the construction of §47 one can use the
**final** exact interpolations of the
individual links, taken as limits of their
intermediate interpolations with $BC$ fine.
The fine comparison is then constant on each
piece by §18, with the extension check below,
and the comparison passes to $Q$ as in Steps. Equivalently approximate
these finitely many pieces first with the
intermediate continua at every fixed
partition before taking the partition limit.

For the extension check consider one such
limit of interpolations with the $B$ extension
present at the intermediate step. On this
limit all $b$ are nonnegative. Among its
members at $b=0$, the possible values of
$y_*-s_*$ form a compact nowhere dense set.
Indeed there $H(y)=0$, so use observation 1
in the corrected comparison of Steps. If
the comparison varied, choose a nontrivial
compact inner interval of its range missing
this set. Extend its formula to the
intermediate interpolations by clamping
negative $b$ to zero. For late stages any
member over this interval has $b>0$ by
compactness. Span the interval by a
subcontinuum confined over it, as in N §1.
The unmodified comparison of §18 applies
there with $B,C$ exact and gives the
contradiction. Thus no regularity of the
actual continuation is being assumed.

Fix the lower outer cut as in §62. For
each finite chain outside the jumps the
values of $\mu$ at $i\ge i_-$ belong to a
**countable** set. We only need this for
the late chains, for which $P$ is in the
compact inner terminal range of §65 with
slack. To check it, a face component or
a constant link gives one center. On a
nonconstant link in this range $P$ is in
an exact conic window of its test. In the
first cell this uses the small free patch
up to $u$, in the second the unbroken copy
from $u$ onward. The opposite $A$ is off
the conic with slack, since its chord with
$P$ has slope one and physical heights are
positive. No moving principal part can enter
a small such neighborhood at the stages:
it would either move $P$ on that conic or
gate it on the same conic. This also prevents
a bridge interpolation of §10 adding a new
tuple there. Indeed a bridge reaching these
times in the $P$ projection uses that conic
as the assigned support at late stages, by
localization inside the exact window as in
§68. Then the opposite is on the same conic
throughout the assignment, including the
interpolated positions. Shrinking interpolations
add only limits of marks.

At a limiting mark there, take connected
parts from the approaching marks up to a
sufficiently small fixed sphere in plane
positions. This is possible by nonconstancy
of the link. Stay in the indicated window
by choosing the sphere small relative to
the separation of the $P$ position from its
two window ends. The fixed-bisector proof of
§46 gives common direction throughout these
parts and constant $\mu$, the coordinate
specifying the $BC$ line. In the limit one
of $B,C$ varies on that line, since fixing
both would fix $P$ by intersection with the
conic. Thus the line contains a nontrivial
segment in $K$. There are only countably
many such parallel lines, by C Theorem 5
and local connectedness. This proves the
countability assertion.

In the connected chains take components
from approaching witnesses confined to
$b\le\delta$ and reaching $b=\delta$,
using boundary bumping. Their $\mu$ ranges
cover a fixed nontrivial interval away from
zero for all late choices. Indeed
$s-v(s)$ has nonzero oscillation arbitrarily
early, the width strictly increases and the
time equations have uniformly vanishing
errors. The jumps have $\mu$ values in
intervals of vanishing total length by
§47. Hence some member over this range has
$i<i_-$ and $b$ bounded away from zero,
proving (54) by taking limits.

Take the component in $Q'$ from this member
restricted to $i\le i_-$. It reaches $i=i_-$.
At that face $y=\ell+s<\ell'$, so (53) gives
$b=0$, $y=\ell$. From such a member take
a subcontinuum confined to $y\le\ell'$ and
reaching $y=\ell'$, again by boundary bumping.
Throughout it $b=0$. We have obtained a
nontrivial interval of $z_1$, ending at
$z_-$, on which
$$
 \begin{gathered}
 z_1>g(z_1)>0,\qquad
 P=(g(z_1),z_1),\qquad A=(-z_1,-g(z_1)),\\
               C=(-H(z_1),H(z_1)).
 \end{gathered}                                                   \tag{55}
$$
Indeed $g(y)=y$ at these contacts, and
the formulas follow from (9). If $\ell\le0$
this is already impossible. In (55) the two
passages in $P,A$ and the diagonal interval
in $C$ are all on the actual walk. The upper
times are before the split, since $y<z_1$
and $i\le i_-$. Also $Y_A<0$ puts $A$
before the split. Each projected time
interval follows the specified graph and
cannot repeat a subarc.

But $H$ reaches $\ell'>H(z_-)$ at an earlier
point, whereas $z_1 g(z_1)$ strictly decreases
near $z_-$. The latter assertion uses
$g'=-(d_0-z_1)/g<-1$ on the conic and
$z_1>g$. This contradicts the next lemma.

## 70. A turn about an oblique axis

**Lemma.** Suppose on a compact interval
$z>g(z)>0$ with $g$ Lipschitz. The walk
traverses the two graphs $(g(z),z)$ and
$(-z,-g(z))$ and the diagonal interval
$(-h,h)$ for the range of $H(z)=z-g(z)$.
Suppose also that the walk has the two
germs $(\pm x,-v(x))$ at $O$ of §69, with
$v$ strictly increasing, Lipschitz and not
initially the identity. Then $G(z)=zg(z)$
cannot have a peak strictly above its two
end values.

In particular this excludes (55): trim
the left end to the earlier point where
$H=\ell'$. There $g$ is strictly smaller
than at the right end, so $G$ is smaller
as well. The decrease near the right end
gives the peak.

Use rotated and rescaled coordinates
$$
           (\xi,\eta)=(x+y,y-x).
$$
The graphs become
$$
        (\pm X,Y),\qquad X=z+g(z)>Y=z-g(z)>0.
$$
The target interval is at $(0,2Y)$ and
$J=X^2-Y^2=4G$. The two available
departures $D$ from zero, in order left
and right, have coordinates
$$
              (-x-v,x-v),\qquad (x-v,-x-v).
$$
Neither has a vertical or horizontal germ
in this frame. If $Y$ is constant
throughout, $G=z(z-Y)$ increases strictly.
Otherwise M §3[†](#ref-mirror-turn) shows
that $J$ is monotone on each interval
avoiding finitely many $Y$ values, by
the finite concatenation of C Theorem 5
on the vertical. Include the target ends and all
positions without a pure vertical neighborhood
in this finite exception.

### The chosen peak

Let $c$ be the last time of the maximum
of $J$, and $[b,c]$ the maximal plateau
ending there, possibly a single point.
Just after $c$ we have $Y>Y(c)$ by the
maximum property and increase of $z$.
Thus $J$ is nonincreasing on a right
neighborhood. On a left neighborhood of
$b$ it is nondecreasing. Indeed the only
possible exceptional height there is
$Y(b)$. If contacts with that height do
not accumulate from the left, use M and
the end value. Otherwise on the contacts
$G=z(z-Y(b))$ increases strictly, and in
every intervening gap M gives the same
weak order. This proves the assertion.
The peak has strictly lower values on
both punctured sides. Also $Y$ increases
strictly on the plateau and $Y(c)$ is
below the upper end of the available
range.

Take a turn about this peak with
sufficiently close regular ends as in
BV §§1–2[†](#ref-broken-vertical). In fact
the two endpoints at a common level of $J$
have different $X$ since $Y>0$ and
$2z=X+Y$. The endpoint inequalities
of BV (1) follow by choosing almost any
nearby level, using the one-sided
monotonicities and Lipschitz continuity of
$Y$ in $z$. For example the inverse of the
monotone level parameter has finite derivative
almost everywhere, omitting plateau levels
as in BV §1.

Use either departure if $Y(b)$ is interior
to the available range. If $Y(b)$ is its
minimum use the right departure only.
For this latter case the target may use
its closed lower end. Indeed for $D=(u,w)$
with positive time on the right $w<0$, so
the target $B$ in the square of BV §2 has
height $Y(a)+Y(p)-w$ strictly above
$2Y(b)$. If also $b=c$, M §3 already
gives the contradiction. To see this choose
the turn so short that all targets for
small positive pins are inside the next open
genuine interval above that endpoint.
At each fixed off-axis pin there is slack,
also for a sufficiently short pin interval,
as required in the proof of M. That proof
gives a horizontal germ or no such turn.

### Escape at the initial pin

Run the full-square degree of BV §2, with
one modification: begin the $D$ path at
zero itself. End it at any sufficiently
small off-axis pin time. Use W for all four
slots. The final face still has the same
odd degree. Its positive label is disjoint
from all other boundary roots. At the
possible closed lower end of the $B$ slot
a boundary root must have $D=0$, so give
these roots the negative sign as well.
The resulting connection has one negative
witness with $D$ on the axis. Whenever
$D$ is on the axis, the two graph times
coincide by BV (2), since $Y-w>0$ and
$X+Y=2z$.

Consider first departure from this negative
witness on a single principal assignment,
either the entire connection or the one
up to the common direction in N §3.
If the witness is at a turn endpoint,
BV §3 forbids departure. The only extra
possibility here is therefore that the
initial pin $D=0$ moves off the axis, with
the two graph times starting at a common
$\zeta$ in the turn.
N §2 applies since there is motion.
If $B$ moves then it moves vertically,
forcing a vertical or horizontal germ of
$D$, impossible. Thus $B$ is fixed at
$(0,2Y(\zeta))$ and both graph slots move.
As in BV §4 this vertical target must be
exceptional. Indeed a pure vertical window
there would require a vertical support for
$B$ in any moving one-gate part, including
the case where that position gates.

The two projections must use opposite
one-sided germs at $\zeta$. For if they
share a time side, the supports there are
reflections as in BV §3. Parallels would
be vertical or horizontal. A common
nonlinear conic would be invariant by
reflection and centered on the axis,
giving a vertical-horizontal zero pair
through $B,D$. The same follows for two
reflected perpendicular lines. These all
contradict the germ of $D$. Thus both
one-sided germs of the $X,Y$ graph are
prescribed by the assignment. Neither can
have constant $J$ since the corresponding
pair of supports would then be the nonlinear
level of $J$ and the complementary zero
level through $B,D$.

If there is **no** such initial departure
on an assignment, the negative witness
reaches the exact direction with $B,D$
both on the axis. On the positive side
BV §4 now applies. In particular, at the
right pins the resulting support back to
a point on the axis is horizontal or on
a level
$$
             (\xi\mp X_*)^2-(\eta-Y_*)^2
                              =\text{constant}
$$
with both a vertical and horizontal germ
in the graph at $(X_*,Y_*)$. Here
$X_*>Y_*>0$, and the level through the
axis contact is nonzero for sufficiently
small pins. These two germs require a
strict turn of $J$ at a single point:
on a horizontal interval $J$ strictly
increases in $z$, and on a vertical one
it strictly decreases. The same alternatives
hold for left pins. On the left the level
alternative is always impossible since the
only axis contact is zero. The required
slope $|d\eta/d\xi|$ at zero is $X_*/Y_*>1$,
whereas $|\eta|\le|\xi|$ on the left
germ. A horizontal support is also impossible
on the left since it would be a whole initial
horizontal germ. On the right it is
impossible by strict decrease of $\eta$.

Finish first the minimum case $Y(b)=\min Y$
with $b<c$. There is no strict turn at a
single point on this window, so the right
test forces the initial principal departure.
Shorten the turn near its two ends so that
the only possible exceptional heights beside
the plateau are $Y(b)$ on its left and
none on its right. This uses $Y>Y(c)$
on the right and the finite list. On the
plateau including its ends, one of the
two germs has constant $J$, impossible.
At $Y(\zeta)=Y(b)$ the fixed target gives
$w=Y(a)+Y(p)-2Y(b)\ge0$, also impossible.

## 71. Comparing departures at the peak

In the remaining case both pins are
available. The left test forces the initial
departure on an assignment, with the two
opposite time sides at $\zeta$ described
in §70. We check that this requires a sharp
turn of $J$ **exactly at $\zeta$**.

Abbreviate $X=X(\zeta)$ and $Y=Y(\zeta)$.
In a parallel assignment the common line
direction in the original coordinates has
positive finite slope, by the left germ
$(-x,-v(x))$. Thus on both sides $g$ has
positive slope, so $J$ strictly increases
with nonzero one-sided derivatives. This is
impossible since the distances of the two
graph contacts from the fixed $B=(0,2Y)$
are equal. Indeed the squared distance
on either graph is
$$
          X(z)^2+(Y(z)-2Y)^2 ,
$$
whose two derivatives at $\zeta$ are those
of $J$. The two times on opposite sides
occur simultaneously arbitrarily near
$\zeta$. For instance if one time remains
$\zeta$, that same distance equation on the
other support has only finitely many
solutions by circle intersection. Thus the
contact with both times at $\zeta$ is
approached by pairs off both endpoints,
by connectedness and the support intervals.

For a complementary assignment including
a fan write the level of $B,D$ and that
of the graph pair, in coordinates centered
at $(a_0',b_0')$, as
$$
      \xi^2-\eta^2+2h\xi\eta,\qquad
      h(\xi^2-\eta^2)-2\xi\eta .
$$
The omitted pure-product first form is
impossible since $B,D$ are initially on
the axis and $D$ cannot move on a
coordinate line. Put
$\delta=(d\eta/d\xi)_D$ at zero, so
$|\delta|\le1$. The first level at $B,D$
and its tangent at $D$ give
$$
       b_0'=Y+ha_0',\qquad
       (1+h^2)a_0'=(\delta-h)Y .
$$
For $h=0$ both graph positions are on
the horizontal of the second zero level,
away from its center since $X>Y$.
This does not give the required pair of
supports. Thus $h\ne0$. At the two
positions of the graph pair the second
level now gives the tangent slopes, after
reflection back to the same graph,
$$
       u_\pm=\frac{dX}{dY}
         =\rho+\frac{\pm1-\rho\delta}{h},
                         \qquad \rho=Y/X\in(0,1).
$$
These slopes are finite and neither equals
$-1$, by Lipschitz continuity in
$z=(X+Y)/2$. In particular the one-sided
derivatives of $J$ exist and have signs
$$
                   \operatorname{sgn}
                     \frac{u_\pm-\rho}{u_\pm+1}.
$$
They are nonzero. By the distance comparison
above they must have opposite signs, proving
the sharp turn. Thus $b=c=\zeta$ by the
monotonicities on the two sides. Moreover
both $u_\pm+1>0$, since the numerators have
opposite signs and one slope exceeds $\rho$.
Consequently $Y$ increases strictly through
$\zeta$ locally, on these analytic germs.

Use a still smaller regular turn and the
right test. There cannot be horizontal
and vertical germs at the peak, since both
slopes above are finite. Thus an initial
principal departure is again required.
By strict increase of $Y$ and finiteness
of the exceptional levels, it uses exactly
the same $\zeta$ and fixed $B$.

The squared distance from $B$ is strictly
monotone on each of the two small one-sided
germs, by the nonzero derivatives and
analyticity. Hence the two parameters paired
by equal distance determine each other
uniquely. Both connections use a nontrivial
initial interval of each germ, so use a
common pair of parameters. Up to exchanging
which slot uses which germ, this gives the
same $D$ by midpoint. The exchange just
reflects $D$ in the axis $\xi=0$, preserving
the sign of the product of its **original**
coordinates. But this sign is positive on
the left and negative on the right. This
proves the lemma. $\square$

## 72. Completion at the actual second visit

By the lemma no member with $B=O$ in §69
can have $i\ge u$. In the tree path of §67
used now with $BC$ fine, the $B$ end therefore
cannot be a direct label at the internal
interface. Nor can its extension link be
in the reflected cell. The actual $B$
extension is in the first cell, and its
next incidence in the path has **positive**
$B$ time on the exact direction set:
it is on the interface or is the opposite
ordinary mark. These assertions follow
also for paths with growing numbers of
edges by taking the limiting end link first
as in §§47,61. Its exact incidences are
retained on $Q$, and would otherwise give
the excluded witness or coincide with the
opposite ordinary mark.

Consequently the argument of §68 applies
on this one link, with $BC$ fine. The
actual extension has positive length at
each of the fixed late coarse stages.
Passage from the extended face to strictly
positive exact times without representing
zero would force a through support,
impossible by §21. Thus §16 applies with
no gluing exceptions. Its graph hypothesis
holds as in §68: the corresponding upper
slot $C$ is in a compact inner part of
the original terminal graph, and there
is no added turn at all.

This gives §21 for both actual visits.
In particular (24) when needed uses a
connection **on the chosen end link**,
with $K>0$ in (52) and the corresponding
strict positivity at the other visit.
The proof concluding §35 now applies:
the two continuations cannot both change
sides by the rectangle comparison of §23.
The upper and lower diagonal alternatives
for a continuation staying on its side
are excluded by §§27–28. The other two
alternatives are excluded by §§29–35.
These are local arguments at $O$, with
the lower anchor of §15 and the actual
continuations. The height-zero window
of the terminal graph used in §23 is
strictly before the split since the split
has positive height. The uses of an actual
extension in §27 are on the very same
unglued link just verified. No winding
about the cap is needed.

This contradicts the supposition that
$v$ was not initially the identity,
proving §69. The first local argument
of §36 excludes any walk positions in
the open sector below the two diagonals
near $O$, using the same anchor and
$-b_0$ interior. These are precisely the
two ordinary-end conclusions needed for
[AB3](vertical-center.md)
when the physical tracks are as in §66
with $0<b<r$ and $p\le q<0$. $\square$

## 73. The initial cap rising to the ordinary end

Here are the versions with $F$ initial and $U>r$.
Use physical coordinates as in §45, with positive
physical heights. This last condition follows from
(45) if $I$ is nontrivial and $b\ge0$, even if
$J$ is a point. Assume the stage hypotheses at the
split of [Steps (28)](one-axis.md), allowing
either a conic continuation or immediate departure.
For the latter use the return slots of §§52–53.

Normalize by
$$
     (X,Y)=(X_{\rm phys},Y_{\rm phys}-r)/(U-r),
     \qquad e=r/(U-r)>0 .
$$
Thus $F=O=(0,0)$, the ordinary end has height one
and the initial cap is
$$
                  Y=\sqrt{e^2+X^2}-e .
$$
By (46) or Steps (37) we can work up to a width
$k>t$ so short that $2L(k)<r+U$. This includes
immediate departure, since the three-contact proof
uses just the two punctured sides and the unbroken
left traversal. In particular the split height is
strictly between zero and $1/2$.

**Angular conclusion.** Assume $Y<1$ off the
ordinary end and $J_\beta$ nonincreasing near that
end for some $\beta<0$ in normalized coordinates.
Then §§55–56 hold. This includes the hypotheses
(48). In fact no lower bound on $Y+X$ is needed
until the subsequent order arguments.

**Strip conclusion.** The strict strip
$0<Y<1$ in the interior is impossible under the
local end condition of §46, including just one
monotone $J_\beta$ near the ordinary end with
arbitrary anchor.

Here are the checks for both conclusions. The cap
increases in width and its slopes are strictly
between zero and one at positive widths. As before
there are no roots at the inner records near $F$.
For the angular conclusion use the generic lower
outer cuts $\lambda$ of §55 and the strict record
rule near the ordinary end there.
For the strip use the tip marks and upper
records of §46. In particular its handling of
an equality at an upper inner record is unchanged.
Use §46 for a continued conic, and §§63–64 with
a turn at a generic $\kappa\in(t,k)$ for immediate
departure. In the latter case alter only the lower
slots. All signs at the ends and the fixed-plane
degree hold by the uniform approximation in §63,
since any possible upper inner equality is localized
in the unchanged end window.

In both tests, if a lower slot of width at most $k$
on the indicated conic has its opposite on the
conic, the product identity of §47 puts the other
pair at the two tips. The first width $w$ would
satisfy $2L(w)=r+U$, impossible. Thus the
conic-mark arguments apply in full, even at the
vertex, without using the sign of the opening
of the conic in the normalized coordinates. In
the fourth cell the upper slots are clear of the
whole cap and its split. In particular it suffices
to subdivide only the two lower slots as in §53.
At the simultaneous lower split the upper heights
agree by midpoint and the widths sum to $2t$ in
physical units. Neither can be at height one in
the normalized units since $Y<1$ off the ordinary
end. This verifies the separation from exterior
faces used there.

If the larger-width portion of the right conic
is given only on $f$, use the refinement after
Steps (37). In the ordinary cells the conic cut
is free and the other conic slot is unbroken.
In the fourth cell use the smaller punctured
width subdivision and (34)–(35) there. With
immediate departure and a larger-width side on
$f$ at the $B$ visit, the return from $\kappa$
to $t$ followed by $Q$ is itself an actual walk
interval, since that side and $Q$ use different
time sides at the visit. Thus this refinement
uses only actual intervals also in that case.
If the larger side is supplied by genuine stage
pieces, §53 applies directly.

The signs and links of §46 now give its contradiction
in the strip case. In the angular case §§55–56 give
the two marks and the intermediate continua, using
§64 to retain the estimates on the original passage.
Here at $A=O$ the equality $K=0$ in (10) would
again put a positive-width point at height one.
The weak hypotheses on $Y+X$ in §58 may thus
be used here as well. The estimates apply to
the final time orders on the given passage,
regardless of monotonicity across the split.

## 74. A single increasing anchor with the split

Under §73, suppose $J_D$ is nondecreasing on
the entire original passage, with $D\ge1$ in
normalized coordinates. This too is impossible,
**without** the strict strip hypothesis. In
particular a globally nondecreasing physical
$J_{2s}$ is excluded even when $J=\{2s\}$.
If $2s<U$, simply cross $2s$ at positive width
to contradict monotonicity.

For a continued conic this is §48, including the
walk-only refinement after Steps (37). For
immediate departure use the scale of
L §1[†](#ref-one-anchor-lens) by dividing $X,Y$
by $D$, with terminal height $1/D$. Thus L (1)
holds, and height is strictly below the terminal
height away from that end. The original passage
is simple: monotonicity confines a returning
time interval to one level, which cannot contain
an open part of this strictly increasing initial
cap in the level parameter. Elsewhere use L §1.

Use the marks and signs of L §§1–2. Make the
small lower turn as in §73. The degree and the
marks apply at fixed sufficiently small turns.
Indeed the cuts near the ends use the original
windows, the opposite-sign clearances of L (3)
persist, and the fixed-plane degree is unchanged
as in §63. The conic-mark check and the fourth
cell are exactly those of §73.
Hence §47 applies as in §48: an ordinary link
between opposite signs is either excluded there
or already supplies the required two marks.
In the check of actual continuations at the
ordinary end and records, all through conditions
use unchanged short windows. A supported
projection cannot cross the added interval,
since this would require an opposite on the
conic as well. On each side of the turn the
time inverse needed for a support is the one
in §63. In particular a stationary slot retains
its time. No simplicity of the doubled portion
is needed.

Take the limits of §47, then shrink the turn.
This gives the exact continuum with both signs
of L §2 on the original normalized passage.
Reflecting if necessary, the limiting common
angle is $0<\phi\le45^\circ$ by L §3. Its
zero-angle exclusion uses only the final
witnesses. For the estimates of L §3 retain
the chosen fine pair through these limits.
For each short turn the finite-list exceptions
can have arbitrarily small total projection
on either center coordinate by §47. There is
only one further exception for the first-visit
integral. The lower fine slot on the addition
has
$$
                  x=Y_{\rm low}+\tau R
$$
in the notation of L (5), hence $x$ in one
interval shrinking to the value at the split.
Here $\tau$ is either the tangent of the angle
or its reciprocal and stays bounded. As in
§64, on the complement of these intervals
the lower parameter is the original one,
its nonplateau $J$ levels specify unique
times, and the upper passage is unchanged.
Thus L §3, parts 1–2, works on that complement.
For part 3 take restrictions with the continuous
projected lower times $\pi$ of §63. The loss
of length on compact inner sweeps tends to
zero, before exhausting the sweeps, and the
oscillations are those of the original $J$
on the indicated time intervals up to $o(1)$.
The proof in L §§4–9 therefore gives the
contradiction as in §48.

## 75. Initial cap above its vertex with a negative divider

Use §73 and the maximal physical tracks
$I=[a,b],J=[c,d]$, with $0\in\{a,b\}$,
$b<r<c$ and $2s\in J$. Assume the matched
heights after the split satisfy $2Y_{\rm phys} \in I+J$ and the two component monotonicities
of §1, including contacts with the extreme
rows. Use $a_0,b_0,c_0,D$ for the four endpoints
in the scale of §73, and define $p,q$ from
these normalized endpoints as in §1. In the
immediate case assume the ordinary capped
configuration of [O §§29,33](attachments.md).

**Claim.** The case $p\le q<0$ is impossible.

Indeed $a+d<2r$ and $d\ge2s$ imply $a<0$
and $b=0$. Hence $d\ge2U>2s$, while
$c<2r<2s$. The tracks are nontrivial,
$2s-d\in(a,0)$, so O §33 with $g=d$
already excludes immediate departure.
In the continued case the following proof
needs no such anchor test.

We have $b_0=-e<0$ and $1<c_0<D$ by
(45), since $U<c$. On the initial conic
$J_{b_0}$ is constant and $J_D$ strictly
increases. As the conic continues beyond
the split, all component monotonicities
extend to the full passage. If $q$ is not
reached then $J_D$ is nondecreasing
throughout, impossible by §74.

Thus there is a first and a last $q$. Up to
the first, $J_{b_0}$ is nondecreasing by end
comparison. On every complete excursion above
$q$ both active quadratics are monotone in
the same direction by their end values.
Consequently $Y\le1/2$ through the last $q$.
Indeed apply the half-height comparison of
§57 on a rise when $J_{b_0}$ is nondecreasing
or in reverse on a fall when it is
nonincreasing.
The same test applies in this normalization:
the cap is still an actual signed through
window, the crossing is after the split by
$2s<r+U$, and a vertical ray at $U$ is
excluded by (45) as in §57. On the terminal
part $J_{b_0}$ is nonincreasing by end
comparison. The half-height test in height
reversal forces $J_D$ nondecreasing there.
Thus terminal height increases strictly with
a locally Lipschitz width graph at positive
width, and $Y<1$ off $U$.

Apply §73. We have $Y-X<0$ off $F$ through
the last $q$, by $J_{b_0}\ge J_{b_0}(F)$
on the initial piece and the strict cone
of §2 on each complete high excursion from
$q$ back to $q$. Also $Y+X>q$ throughout
by the lower excursion calculation of §17.
Hence the proof in §58 gives (20) and the
terminal placements. The corrections of
Steps give (23). The required descending
diagonal cannot have increasing width on
the terminal piece. For $p=q$ the middle
has no such diagonal by §18, and the initial
$J_D$ increases weakly, whereas on this
diagonal it strictly decreases by $\mu<1$.
For $p<q$ the initial strict increase of
$J_D$ on the conic forces $S$ nondecreasing
everywhere by §1. Such a diagonal would
force a drop of $S$ above $p$ by §19.
This proves the claim. $\square$

## 76. Both switches at the midpoint with a cap

Use the cap, ordinary end $U\ne r$ and two
nontrivial maximal tracks of
[Steps (28), (49)](one-axis.md).
In particular the two component monotonicities
hold on the **whole formal passage**, and the
height range is assumed only after the split.
We exclude
$$
                     a+d=b+c=r+U .
$$

Start at $F$, subtract its ordinate, reverse the
height if $U<r$, and divide both coordinates by
$|U-r|$. Write $a_0,b_0,c_0,D$ for the four
normalized track ends in increasing order,
$H=1/2$, and $w,v$ for the normalized split
width and height. As in §§55,73 we have all
physical heights positive and $v<H$, using
[Steps (37)](one-axis.md) when $U>r$.
The normalized controls have
$$
         a_0=1-D,\qquad b_0=1-c_0,\qquad
             D\ge c_0+1,\qquad c_0\ge2 .                     \tag{56}
$$
Indeed $(b_0+D)/2\ge1$ by support at $U$, and
the last inequality follows from §45 at $U$. Thus the
normalized lower extreme is at most zero.
The entire cap stays in range since its height
is between zero and $v$.

When $U>r$, we have $b>0$ by $2s<r+U$
and $c\le2s$, so $a=0,\ d=r+U$. In fact
$c\le2r$ by the lower extreme. Thus $2s-c$
is interior to $I$ and immediate departure
is excluded by O §33. When $U<r$ necessarily
$b=0$ since $d\ge2s$. The normalized conic
is $Y=c_0-\sqrt{c_0^2+X^2}$, so $J_{a_0}$
increases strictly on it and is nondecreasing
up to the first $H$ by the component order.

Use the beginning of Steps, “Simultaneous changes
at half height”, through the two end-graph bounds.
Those facts use only the positions and orders.
We have
$$
 \begin{split}
 Y+X&>0\quad\text{off the start},\qquad
 Y-X<1\quad\text{off the end},\\
                 Y-X&<H<Y+X\quad\text{between
                       the first and last }H .
 \end{split}                                                   \tag{57}
$$
Call the portions before, between and after
these dividers initial, middle and terminal.
At either end we have either a width graph
(height a function of strictly ordered width
reaching width greater than one), or strictly
increasing height, according to whether the
active orders agree or are opposite. If there
is a choice use the width graph. In particular
the initial portion for $U<r$ is a width graph.
These statements and bounds are unchanged
under time reversal with height replaced by
$1-Y$ and the track ends reordered.

If both ends have width graphs, the comparison
at widths zero and one in Steps gives a square
at some width $x\in(0,1)$, with the two local
slope bounds strictly below one in absolute
value. Off the split §4 applies to these actual
graph windows. At $x=w$ use Steps (36), in
physical coordinates. The graph from the
ordinary end runs to the adjacent divider and
first reaches its final height there. It has
positive physical heights, slope zero at zero
by the two estimates of §2, and the required
strict slope bounds near $w$. This checks all
the hypotheses at the split.

Here is the endpoint detail for §4. A lower
contact before the split is on $T$ and the
invariant-assignment argument already excludes
it, since neither a horizontal nor the conic
with mixed term in §4 contains an interval of
$T$. For a later contact continue the assigned
intervals as in §4 and the horizontal interval
test. They cannot run through a positive part
of the cap, for the same reason. A supported
interval reaching a continued split is likewise
impossible. For immediate departure, if one
ends at the split, the off-support extensions
there may be taken on the reflected pair of
short return slots of §53. Use that construction
for each mesh, or the actual conic side at the
specified visit when available as in Steps
after (37). Thus the ideal reflected extensions
terminate off support and all the link and mesh
arguments there apply. An extension at the
ordinary end is unchanged. No passage through
the two different visits at the split is used.

## 77. One height parameter at the midpoint

It remains to choose the orientation so that
height increases strictly on the terminal
piece. Use the original normalization if
possible. Otherwise the original initial
portion was ordered by height, so $U>r$
and we are in the terminal-cap setting of
§59. In these coordinates (56)–(57) still
hold. The only possible overshoots are now
in high excursions of the middle. On those
excursions $J_{b_0}\ge-(H-b_0)^2$, giving
$$
        Y\ge1\ \text{off the end}\quad\Longrightarrow\quad
              X^2\ge Y^2+3/4 .                                \tag{58}
$$
For a terminal cap use §§59–62. Indeed (49) of §59
holds with $e=c_0$, since $J_{c_0}$ is
nondecreasing on the initial portion. Use the
refinement in Steps after (37) for any continued
conic given only on the walk.

For an initial cap use §§55–56, 63–64 and 73.
The strict upper bound there may be replaced
by (58) in this case, with the following
checks.

* Near the end $J_{b_0}$ is nonincreasing.
  At $i=1$ an angle at most $45^\circ$ gives
  $Y_C\ge1+X_B$ and $Y_C-X_C\ge Y_B+X_B\ge0$
  as in §59, impossible by (58) and separation
  of the positions. Reflect at $j=1$.
* At a simultaneous lower split the two upper
  heights agree. If one were the end, the
  other width would be $2w$ and perpendicularity
  gives $1=v+\sqrt3 w$. When $U>r$ this gives
  $w<1/\sqrt3$. When $U<r$ we have
  $v=c_0-\sqrt{c_0^2+w^2}$, so $w<13/20$.
  Indeed $\sqrt3 x+c_0-\sqrt{c_0^2+x^2}$ is
  strictly increasing and at $13/20$ is at
  least $\sqrt3 x-x^2/4>1$. In either case
  $(2w)^2<1+3/4$, contrary to (58). This gives
  the required clearance in the fourth cell.
* At (10) the alternative $K=0$ would force
  $P=(1,1)$, also excluded by (58).

Thus we have (9) and both lower marks, with
the fine slots $B,C$ and the order conclusion
of §56. No angular test at an overshooting
ordinary end has been presumed.

For completeness the last argument is very
short here. Throughout the limiting continuum
$0\le\mu,\nu<1$ by (57) and absence of the end
faces at $45^\circ$. At $A=O$, formula (10)
gives $Y_B=-K<0$. If $B$ were in the middle,
the lower excursion would give
$$
          M^2-2(c_0-M)K\ge c_0-1/4
$$
by $J_{c_0}\ge-(c_0-H)^2$. This is impossible
by (56) and $M<1$. Thus the initial portion
has to be a width graph.

Starting from the other mark $B=O$, the $B$
time stays initial throughout since the first
divider has width greater than one. Thus
$X_B=s(\mu)$ with local secant slopes above
$1/2$, by §2. On the intermediate continua
take components from approximants to $A=O$
with $\mu\ge\delta$, reaching equality, where
$0<\delta<M$. Pass to limits. The $C$ projection
varies and must be terminal, by the order
argument of §56 as in Steps. Indeed on any
interval elsewhere one could use a subinterval
on a width graph of absolute slope less than
one. For $Y_C<H$ use $X_C<Y_C<H$, for $Y_C>H$
in the middle use $X_C<Y_C-b_0$, and on an
interval of height $H$ use the row. Along the
graph in increasing width, $\mu=Y_C-X_C$
strictly decreases while $\nu=Y_C-s(\mu)$
strictly increases, which §56 excludes.

On the terminal piece $Y_C=\nu+s(\mu)$ is
a strict parameter. Hence both $\mu,\nu$ are
nondecreasing in this order by §56, also with
the turn errors of §64. Comparing the ends
with $\mu=\delta,M$ therefore gives
$0\ge H-s(\delta)$. Letting $\delta$ decrease
to zero proves the contradiction. $\square$

## Supplementary references

A dagger marks a citation to a separate working note omitted from this collection. The titles below identify the arguments cited in the text.

- <a id="ref-favorable"></a>A half-height crossing with one monotone quadratic
- <a id="ref-conic-reversal"></a>A vertical and a horizontal slot cannot launch the exceptional conic
- <a id="ref-mirror-turn"></a>A constraint on reversals along reflected passages
- <a id="ref-one-anchor-lens"></a>A monotone quadratic on a reflected passage
- <a id="ref-strip-mirror"></a>A strip with no regularity in its interior
- <a id="ref-local-square"></a>A local obstruction at a reflected square
- <a id="ref-flat-square"></a>A crossing block of reflected squares
- <a id="ref-diagonal-passage"></a>A line at forty-five degrees in every reflected passage
- <a id="ref-row-square"></a>A horizontal interval at the square level
- <a id="ref-conic-traversal"></a>A traversal of a nonlinear conic and a second analytic arm
- <a id="ref-conic-collar"></a>A straight interval in any reflected passage
- <a id="ref-ordered-crossing"></a>Two strictly monotone distances at half height
- <a id="ref-right-angle"></a>An empty quadrant beside a right angle
- <a id="ref-distance-identity"></a>The distance identity with vertical traversals
- <a id="ref-vertical-cone"></a>No additional arms in a vertical cone
- <a id="ref-height-lens"></a>Reflected passages with monotone height
- <a id="ref-broken-vertical"></a>A reversal with a broken vertical traversal
