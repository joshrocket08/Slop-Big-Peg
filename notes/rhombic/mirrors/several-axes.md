# Changes between a bounded number of mirror axes

[Weak rhombic Big Peg](../README.md) · Mirror axes · Partial results · [† Supplementary references](#supplementary-references)

[Steps §§1–2](one-axis.md) introduce the notation. The bounded-axis case remains open. The results here restrict possible turns and returns under the hypotheses of each comparison.

## 3. A bounded number of axes

### Two departures at a change of axis

We give a local restriction for the turns of the two
quadratics. It uses no bound on the number of axes.
Put a switch at the origin and suppose that its two
reflections can both leave the straight intervals.
Specifically, use matched passages on the walk, in
either direction of time on each copy,
$$
       (\pm X(t),Y(t)),\qquad (V(s),\pm Z(s)),
       \qquad (X,Y)(0)=(a,0),\quad (V,Z)(0)=(0,b),
       \qquad a,b>0.
$$
On the preceding time sides use the rays of widths
$a+\sigma l$ on the horizontal and $b+\tau l$ on
the vertical, for $l>0$ small and
$\sigma,\tau\in\{1,-1\}$. Assume there are arbitrarily
early nonzero $Y$ and likewise for $V$. The case
$\sigma=1,\tau=-1$, for instance, describes a
departure at the **inner** ends of the two horizontal
intervals and the **outer** ends of the vertical ones.

The active quadratics at these endpoints, normalized
to vanish there, are
$$
 F=X^2-a^2-Y^2-2\tau b|Y|,\qquad
 G=Z^2-b^2-V^2-2\sigma a|V|.                                \tag{52}
$$
Here *active* means that an endpoint of a supporting
interval serves as the anchor and the opposite position
is in the other interval. For example $Y>0$ uses
the anchor $-\tau b$ and the opposite ordinate
$\tau b+2Y$. On the preceding rays the signs of
$F,G$ are $\sigma,\tau$ respectively.

**Lemma.** On sufficiently short initial intervals
at least one of
$$
                     \sigma F\le0,\qquad \tau G\le0           \tag{53}
$$
holds throughout its interval. Thus there cannot be
a strict turn of both quadratics into the two
departures. The conclusion allows equality along
a straight line or hyperbola.

**Proof.** Suppose both strict reverse signs occur
arbitrarily early. At every sufficiently early return
to $Y=0$, $\sigma F\le0$, since the open part of
the preceding ray has no second visit. On a component
off this level $F$ is monotone, by
M[†](#ref-mirror-turn) at the active anchor. This uses
the other departure there, with a pure punctured
interval in the supporting vertical opposite it.
In the horizontal-germ case of M shorten the window
first to have small enough width range. Thus the
components bounded on both sides by zeros cannot
carry the strict reverse sign. The component reaching
the end of the window has to start at time zero,
with $\sigma F>0$ throughout its open part by
monotonicity. Apply the same reasoning to $G$.
By coordinate reflections take $Y,V>0$.

If $\sigma=\tau$, $\sigma F>0$ implies
$\sigma(X-a)>0$ for small $Y>0$. The
simultaneous turn test[†](#ref-simultaneous-turns),
with $h=a$, $k=b$ and pin $(-\sigma X,Y)$, gives
$\sigma G\le0$, a contradiction.

Interchanging coordinates if necessary, the remaining
case has
$$
 \sigma=+1,\quad\tau=-1,\quad F>0,\quad G<0.
$$
We will use the triangle test of M §3 twice. Recall
the relevant form. For a reflected pair with positive
width $W$ and axial coordinate $H$, use
$J_e=W^2-(H-e)^2$. If the passage, including its
preceding straight side, makes a strict turn of $J_e$
then a sufficiently close pin off the axis at
transverse displacement $u\ne0$ and axial position
$e+w$ gives the two equations
$$
  W(s)-W(t)=u,\qquad
  J_{e+w}(s)-J_{e+w}(t)=0 .
$$
The choice of the two copies fixes the sign in the
first equation. At a sufficiently close regular
level on the turn one gets two distinct extreme
positions, one on the preceding straight side and
one on the departing side. Indeed equal widths at
equal level here would give equal axial coordinates.
The triangle in M §3 therefore has odd degree.
Only at the roots of these two equations must the
output $H(s)+H(t)-e-w$ be interior to a genuine
opposite traversal. With this strict condition,
take a compact inner interval bracketing the outputs
for the fixed pin and a small window of pins. Linear
elimination gives the odd degree with the genuine
traversal, since throughout interpolation its
endpoints miss all roots. This suffices for the
moving-pin conclusion of M §3. In particular the
pin is locally on a straight line, parallel or
perpendicular to the supporting line, or tending
in direction to parallel as the pins approach the
tip. In this last alternative the line is the
reflection of the supporting line across the
other diagonal. All the non-axis hypotheses hold
by the positive widths and strict displacement
of the pin. We keep each tested window small enough
for all outputs near its tip to be within the length
of the given ray whenever on its open side.

First we have $Z\ge b$ near the start. Otherwise
pin $(V,Z)$ at $Z<b$ and use the turn of $F$ with
anchor $b$. The opposite ordinate is
$Y(s)+Y(t)-Z>-b$, as required for the inward
vertical, using zero height on the straight side.
Consequently the open set of these pin times is
locally on lines. Each component uses just one line
by overlap and absence of pauses. It cannot have
two ends with $Z=b$, by injectivity there, so
arbitrarily early such pins force a straight germ
from $(0,b)$. It is oblique since $V>0$ and $Z<b$,
contradicting the direction conclusion as the pins
approach their start.

Now pin $(-X,Y)$ and test the turn of $G$ at
anchor $-a$. Use the preceding vertical as well
as the outgoing match, so $V=0$ on the preceding
side. Denote the two folded positions of a root
by $(v_1,z_1),(v_2,z_2)$ with
$z_2-z_1=Y$. Then
$$
   (2X+v_1+v_2)(v_2-v_1)=Y(z_2+z_1).
$$
Hence $v_2>v_1\ge0$ and $z_2\ge b$ by the preceding
paragraph. The opposite horizontal output
$X+v_1+v_2$ must exceed $a$. Indeed otherwise
$$
  2bY-Y^2\ \le\ Y(z_2+z_1)
       \ \le\ (2X+v_1+v_2)(v_2+v_1)
       \ \le\ a^2-X^2 ,
$$
contrary to $F>0$. This gives the required genuine
interval on the outward horizontal. The pin now
follows a straight germ. The only possible direction
is vertical by $Y>0$ and the direction conclusion.

Finally for this vertical germ choose $(v,z)=(V,Z)$
on the other departure, arbitrarily close to its
start. Put
$$
                 z_1=\sqrt{z^2-2av-v^2}.
$$
Then $0<z_1<b\le z$ since $G<0$. The four vertices
$$
 (-a,z-z_1),\qquad (0,-z_1),\qquad (a+v,0),\qquad (v,z)
$$
give a transversal with three genuine straight
interiors. For a fixed last position, midpoint
eliminates the first height and the third abscissa,
and the remaining equation has derivative of
absolute value $2z_1$ in the second height.
As usual approximate the pin by genuine positions
and use interpolation of the three straight
traversals. This contradicts collapse and proves
(53). $\square$

### A sign forced by two straight interiors

There is a second restriction that applies also when
the two pairs do **not** depart together. Use the four
positions
$$
                    (\pm a,0),\quad (0,\pm b),\qquad a,b>0.
$$
Suppose the positions at $(-a,0)$ and $(0,-b)$
are in genuine straight interiors on their axes.
At $(a,0)$ and $(0,b)$ respectively let there be
passages on $f$ with positions off their axes
arbitrarily close in time. Then there is one sign
$r$ such that, locally,
$$
 \begin{array}{ll}
  (x,y)\in K\ \text{near }(a,0)  &\Longrightarrow r y\ge0,\\
  (v,z)\in K\ \text{near }(0,b)  &\Longrightarrow r v\ge0 .
 \end{array}                                                     \tag{54}
$$
In particular these are restrictions on the **entire
limit set**, even if the indicated passages use only
one of several visits.

Suppose the second passage has $v>0$ arbitrarily
close and $K$ has $y<0$ arbitrarily close at the
first position. Pin $(x,y)$, use $(v,z)$ on the
second passage, and take the two other vertices at
$(v-x,0),(0,y-z)$. After midpoint the equation is
$$
                 v(2x-v)+y(2z-y)=0 .
$$
Use a short closed interval of the second passage
from $(0,b)$ to a fixed positive $v$, and then a pin
sufficiently close with $y<0$. The scalar has strict
opposite signs at the two ends, and the straight
outputs have slack throughout. This gives odd degree
by the two linear eliminations. In particular all
roots have $v>0$ with a positive margin for a fixed
pin.

These conclusions hold on a small closed neighborhood
of the pin. We may move the pin there on a nontrivial
**genuine** passage. Indeed the pin is in $K$, and
one may take the approximating polygons from a point
tending to it to first exit from a small ball inside
the neighborhood, passing to a subsequence. Project
on the displacement of the two limiting ends and
use two levels strictly between them. Keep the two
genuine straight targets and use W in the second
passage. The odd degree at each pin and N §1 give
a connected family of first-limit roots spanning
the pin levels. Explicitly one can add the projection
of the pin as fourth test, between the two levels.
Its degree at an intermediate level is odd by the
fixed-pin degree and the end signs, also with
backtracking. The component records of N §2 apply
to the genuine passages too.

Only $(v,z)$ may be at a gate, so it is fixed on
this family. Both other straight positions have to
move. If one were fixed, either $x$ or $y$ would
be fixed, hence both by the scalar equation with
$v>0$ and $z-y>0$. Apply G at the one gate. A
nonconstant principal part is impossible since its
two moving adjacent straight slots would have to
be on perpendicular lines. The only nonparallel
straight supports at adjacent slots in a principal
assignment make angle $\pi/4$ modulo $\pi/2$.
If the gate and its opposite are constant, the
moving slots are opposite, whereas here all
three nongate slots must move on any nonconstant
part. If the opposite of the
gate moves on the mirror line through the gate,
it cannot follow the vertical through $(0,-b)$
since $v>0$. This contradicts G §5.

The same calculation works with both strict signs
reversed. Interchanging the coordinates proves the
assertion at the other position too, since both
passages have off-axis positions arbitrarily close.
This proves (54).

At a general corner let $\epsilon$ denote the sign
of the selected horizontal abscissa and $\eta$ that
of the selected vertical ordinate. Reflecting the
coordinate axes, the two quantities that must have
one weak sign are then $\epsilon y$ and $\eta v$.
In particular at a switch of two pairs of maximal
straight traversals, take an end of the common
width interval in each pair. If just one of the
two times is an endpoint of its traversal in each
pair, (54) applies whenever the other two straight
interiors are genuine. This is a test on the two
ends **away** from the simultaneous departures
in (52).

### The signed degree across a positive match

Here is an extension of (39) to arbitrary positive
width, with a formula for the **integer** degree.
We state it locally, on a matched passage. In
particular it makes no assertion that distant
switches on a network can be separated by one such
section.

Take
$$
 A=(-X(s),Y(s)),\quad P=(X(t),Y(t)),\qquad
 B=(d,b),\quad C=(w,c),\quad X>0
$$
on the two reflected passages and two supporting
intervals of $f$. The supports are vertical, with
ordinates in closed intervals $I,J$ respectively,
extended a little on the walk when specified below.
We orient the $s,t$ parameters in the common matching
order and the other two parameters in **increasing
ordinate** order on the supports. Forward walk
directions need not agree with these choices. At
parameter $t$ of the match write
$$
 {\cal K}(t)=\{k:Y(t)-k\in I,\ Y(t)+k\in J\}
                =[k_i(t),k_o(t)] .
$$
Assume $0<k_i<k_o$ with exactly one supporting
position at an endpoint of its traversal at each
of the two bounds. Work on an open interval where
this holds. Call the two endpoint ordinates $e_i,e_o$,
fixed there. They are distinct, possibly ends of the
same traversal. Assume at each such end there are
positions off the line arbitrarily close in the
continuation of the traversal on $f$. Write $d_j$
for either choice of **sign** of the transverse
coordinate attainable arbitrarily near $e_j$, for
$j=i,o$. Put $\zeta_j=1$ for an end in $C$ and
$\zeta_j=-1$ for an end in $B$.

Suppose the two functions
$$
             J_{e_j}=X^2-(Y-e_j)^2
$$
are monotone and both nonconstant on the interval.
Let $\nu_j$ be $+1$ for increase and $-1$ for
decrease. Then on arbitrarily short subintervals
where both still vary, there are transverse sections
of the whole range of supported pairs with degree
$$
            \boxed{\displaystyle
                 \frac{\zeta_o\nu_o d_o-\zeta_i\nu_i d_i}{2}}.
                                                               \tag{55}
$$
Use the equations, in order,
$$
 \begin{split}
 E_1&=X(t)-X(s)-d-w,\\
 E_2&=Y(t)+Y(s)-b-c,\\
 E_3&=(X(t)+X(s))(w-d)+(Y(t)-Y(s))(c-b),\\
 \psi&=t-\theta((c-b)/2)
 \end{split}
$$
with variables ordered $s,t,B,C$, using the indicated
time coordinates for $B,C$. Here the parameter of the
match may be changed increasingly first. The continuous
function $\theta$ takes values inside the short
interval. On approximations use the same times and
the actual positions in the equations. The degree
is stable under uniform perturbation. A cyclic
application requires four distinct visits in the
prescribed order, as in (39).

**Making the section.** Parametrize by
$t=\nu_i J_{e_i}+\nu_o J_{e_o}$. Indeed the two
summands are nondecreasing and together determine
the position. They cannot be constant together on
a nontrivial interval. Each summand is now Lipschitz,
as are $Y,X$ on compact inner intervals. The supports
of variation of the two summands cover the interval.
Since both vary, there is a point in both supports
by connectedness. Take a very short closed interval
about such a point with both summands still varying.
Choose an interior $t_j$ of positive derivative of
the respective summand. In particular its value there
occurs just once. Use $\theta=t_i,t_o$ in disjoint
neighborhoods of the two ranges of $k_i,k_o$ on
the short interval, interpolating in between.
The neighborhoods can have widths large compared
with the oscillation of $Y$ by shortening first,
since there is a fixed positive gap between the
bounds near the chosen point.

Use the closed interval in both $s,t$, and the
full two supporting intervals. At the active ends
$e_j$ append very short departing portions finishing
strictly on the sides $d_j$. Inactive ends need
no extensions. At a root, only one departure is
possible. Indeed on the limiting ranges before
extension only the two separate active ends can
occur with $b+c=Y(t)+Y(s)$, and then the other
position is strictly interior. If a departure
is used, $t=t_j$ at that end, by the choice of
neighborhoods. These assertions apply also to
all sufficiently small changes of the ordinates
on the extensions.

On $E_2=0$ the other two equations are equivalently
$$
 \begin{aligned}
 H_b&=J_b(t)-J_b(s)-2(X(t)+X(s))w=0,\\
 H_c&=J_c(t)-J_c(s)-2(X(t)+X(s))d=0 .
 \end{aligned}                                                 \tag{56}
$$
If the departure is in $B$ then $w=0$ and
$J_b(t_j)=J_b(s)$ forces $s=t_j$. Indeed the
strictly positive divided differences of
$\nu_j J_{e_j}$ with one argument $t_j$ have
a uniform positive lower bound by differentiation
there and compactness elsewhere. Changing the
anchor a small amount preserves the strict sign
since $Y$ is Lipschitz. Likewise for a departure
in $C$. Thus all roots have $s=t$ and $d=w=0$,
including on the supports themselves by injectivity.
The boundaries are clear. As the extensions shrink,
the cut roots have exactly the limiting range
$s=t=\theta(k)$ and $k\in{\cal K}(t)$. Each of
these choices on the unextended supports does give
a root.

**Computing the sign.** Straighten the two extensions
in their ordinates, continuing the increasing coordinates
linearly for very short distances. Interpolate their
transverse coordinates to a linear ramp from zero to
a small nonzero value of the prescribed sign. The
argument for (56) gives boundary clearance throughout.
Use now the actual ordinates $b,c$ as variables.
Eliminate $b+c$ by $E_2$ and $t$ by $\psi$, writing
$k=(c-b)/2$. The full degree is the negative of
the degree of $(H_b,H_c)$ in $(s,k)$. In fact
the change of tests to $(H_b,H_c,E_2,\psi)$ has
negative determinant, by (56) or by the two rows
$(X(t)+X(s))E_1\mp E_3$ modulo $E_2$.
Changing the source coordinates to $(s,k,b+c,t)$
also has negative determinant. The eliminated
block has determinant $-1$.

For clarity, the remaining domain is a rectangle
with two variable bounds on $k$, each a continuous
function of $s$. These are the extended bounds
using the mean of $Y(t_j)$ and $Y(s)$ at the
corresponding end. Indeed only near these ends
can the bounds become active, and there $\theta$
is constant. The displacement vector
$$
                  D=-2(X(t)+X(s))(w,d)
$$
is zero except near the two ends, and there has
only its indicated entry possibly nonzero. Write
the residual as
$$
                    (t-s)U+D .
$$
Off the diagonal $U$ is the pair of divided
differences of $J_b,J_c$ in (56), with ordinates
held fixed. Interpolating the two entries as an
affine function of the anchor to $e_i,e_o$ gives
two values whose signed sum with signs $\nu_i,\nu_o$
is one. This follows from the chosen parametrization
since the constant square of the anchor disappears
on subtraction. Interpolation is invertible as
$c-b=2k>0$.

We can replace $U$ by the continuous vector $U_0$
whose interpolated values are $\nu_i/2,\nu_o/2$.
Use linear interpolation of the products by
$t-s$, which stay continuous on the diagonal.
Where $D=0$ there can be no new zeros away from
$s=t$. On the support of either ramp the entry
corresponding to its anchor retains the strict sign
$\nu_j$ by the divided difference bound, also for
$U_0$ by closeness of the anchor to $e_j$. That
entry has no displacement. Hence there is no boundary
zero in the homotopy.

Apply the orientation-preserving change of target
basis with columns $-U_0,-J U_0$, where in this
formula $J$ denotes positive quarter turn. Such
changes over a disk preserve the degree by contraction.
The first coordinate is $s-t$ plus a contribution
from $D$. The second coordinate is
$\det(-U_0,D)/|U_0|^2$. Where the ramp at $e_j$
is nonzero this has strict sign $-\zeta_j\nu_j d_j$:
the displacement is in the second entry at a lower
slot $B$ and the first entry at an upper slot $C$.
Thus one may remove the contribution of $D$ to
the first coordinate. On the two $s$ faces it
now has opposite strict signs and on the two $k$
faces the second coordinate has the signs just
computed. The planar degree is half the latter
sign at the upper bound minus half that at the
lower bound. Restoring the negative sign from
elimination proves (55). $\square$

For example, suppose $I=[a,b]$, $J=[c,d]$, and
$p=(a+d)/2<q=(b+c)/2$. Across a band
$p<Y<q$ with positive inner width and a strict
gap between the two bounds, **both** active ends
are in $C$, at $c,d$. Equal departure signs there
and the same order of $J_c,J_d$ give degree zero.
On either exterior band $Y<p$ or $Y>q$ the active
ends are in different slots. For the same order of
the two active quadratics the zero-degree condition
then requires opposite departure signs. These
assertions concern the section. Using it to separate
links requires the further control of attached
assignments and returns, as for (39).

### Two excursions at perpendicular axes

Here is a restriction on **returns** to the two
lines through a switch. It works at macroscopic
scale. Neither excursion needs to be simple or a
graph, and their transverse displacements may
oscillate arbitrarily often. Use the positive
rhombus tests of N without cyclic order.

Let the walk carry the pairs
$$
   (\pm h(t),u(t)),\qquad (v(z),\pm k(z)),
                    \qquad 0\le t,z\le1,
$$
in the usual sense of a common parametrization
on each pair, with time reversal allowed separately.
Suppose $u,v$ vanish at the ends and are strictly
positive in the open intervals. Coordinate reflections
allow the choice of signs. Use
$$
 h(0)=r,\quad h(1)=R,\qquad
 k(0)=s,\quad k(1)=S,\qquad
             0<r<R,\quad 0<s<S ,
$$
with $h,k$ positive throughout. Assume that for
some $a\ge R,b\ge S$ both
$$
          h^2-(b+u)^2,\quad k^2-(a+v)^2
                     \quad\text{are nondecreasing}.             \tag{57}
$$
These are just the inner controls at the two
axes. For example on a match supported by
vertical intervals ending at $-b$ and starting
at $b$, $T$ uses the first formula for $u>0$.
Monotonicity on an excursion then gives the
specified order by comparison at the ends.

We use the following condition at $(-r,0)$.
If a line or rectangular hyperbola carries a
traversal **through** this time of the specified
walk passage, it must be a nonlinear conic with
horizontal tangent. Use the exchanged condition
at $(0,-s)$, with vertical tangent.

Here are some ways the condition holds.

* The previous side is along the axis, or
  positions on the axis accumulate on that
  side in time. A through support would be
  the axis itself.
* There are positions with $u\ge0$ arbitrarily
  close on the previous open side. A through
  support has a local minimum of ordinate by
  analyticity and positivity on the given side.
* The reflection matching continues through
  this time, and at either of $(\pm r,0)$ a
  **different** visit has a germ reflected in
  the horizontal line from one side of that
  continuation. An example is when the two
  paired passages share a piece of the walk
  and the other matching reflects this piece.
  A through line is impossible by S at the
  repeated position. A through nonlinear conic
  cannot have vertical tangent by
  $h^2-r^2\ge 2bu+u^2$. An oblique tangent
  contradicts the
  through conic test[†](#ref-conic-traversal)
  with its transversely reflected germ.

**Two-excursion proposition.** Under these hypotheses,
$$
             2\max u\ \ge S-s\quad\text{or}\quad
             2\max v\ \ge R-r .                                \tag{58}
$$
In particular a pair of return excursions with
these end conditions cannot both have displacements
strictly too small to reach across half the
width change in the other.

#### The two ordered triangles

Assume both strict inequalities in the other
direction. Use slots
$$
 A=(-h_1,u_1),\quad P=(h_2,u_2),\qquad
 B=(v_1,-k_1),\quad C=(v_2,k_2)
$$
on the product of the two triangles
$t_1\le t_2,\ z_1\le z_2$. The subscripts denote
evaluation on the respective parameters. Put
$H=h_1+h_2$, $L=k_1+k_2$. The equations are
$$
 \begin{split}
 h_2-h_1&=v_1+v_2,\qquad k_2-k_1=u_1+u_2,\\
              H(v_1-v_2)&=L(u_2-u_1).
 \end{split}                                                   \tag{59}
$$
On these roots the angle $\theta$ of $P-A$
satisfies
$$
       \tan\theta=(u_2-u_1)/H=(v_1-v_2)/L .
$$
It stays strictly between $-\pi/4$ and $\pi/4$
since $h>u,k>v$ by (57).

A **corner** will mean $t_1=t_2$ at one end
and $z_1=z_2$ at one end. The diagonal faces
$t_1=t_2$ or $z_1=z_2$ have roots only at the
corners. Indeed at the first equality both
$v$ values are zero, and $k_2-k_1=2u_1<S-s$.
Thus the $k$ times agree and $u_1=0$. Use the
exchanged proof for the other face.

The high faces $t_2=1$ or $z_2=1$ likewise
have roots only at the corners. In fact (59)
gives
$$
 \begin{split}
 \Delta[k^2-(a+v)^2]
     &=\frac{2L}{H}\big((h_2+a)u_2+(h_1-a)u_1\big),\\
 \Delta[h^2-(b+u)^2]
     &=\frac{2H}{L}\big((k_2+b)v_2+(k_1-b)v_1\big).
 \end{split}                                                   \tag{60}
$$
At $t_2=1$ off the corners we have $h_1<R$
by midpoint and $u_1>0$ since $2\max v<R-r$.
This contradicts the first inequality in (60),
whose left side must be nonnegative. Exchange
the pairs at $z_2=1$. On the remaining
noncorner boundary, $\theta>0$ at $t_1=0$
and $\theta<0$ at $z_1=0$.

#### Cutting and computing the degree

Trim the ends of each passage very slightly.
For $u$ at the low end choose a last attainment
of a small positive value on a fixed short
initial window. Then $u$ is strictly larger
thereafter up to a fixed short terminal window.
At the high end use a first attainment measured
in forward order on that terminal window,
so $u$ is strictly larger just before the cut
and back to the initial window. Use independent
choices for $v$. Take the end windows small
enough that the difference of $h$ between the
two windows always exceeds $2\max v$, and
likewise with $k$ and $2\max u$.

On these trimmed triangles the two order
equality faces have no roots. The low $t_1$
and high $z_2$ cuts give strictly positive
$\theta$. The high $t_2$ and low $z_1$ cuts
give strictly negative $\theta$. For instance
at the $t_1$ cut the $t_2$ parameter cannot
be in the far window by the width difference,
so $u_2>u_1$.

The degree modulo two of (59) with $\theta=0$
adjoined is one. One can use the first two
equations and $u_2-u_1=v_2-v_1=0$ as the
four tests. Deform $h,k$ to affine functions
with the same end values and $u,v$ to tents
of the same maxima, with vertices at the time
midpoints. The strict record inequalities and
the window margins persist by taking small
enough windows and sufficiently late cuts.
Write $U=\max u,V=\max v$. On the tents the
common values $p$ of $u$ and $q$ of $v$
satisfy
$$
       (R-r)(1-p/U)=2q,\qquad(S-s)(1-q/V)=2p .
$$
There is exactly one solution with
$0<p<U,\ 0<q<V$, by $2V<R-r,\ 2U<S-s$.
It lies in the interiors for sufficiently late
cuts and is nonsingular since the two displayed
affine equations are independent and the
opposing tent slopes are nonzero.

We specify the cuts further to handle families
which might shrink to a corner.

* If an end has strict monotonicity of the
  transverse coordinate in a short window from
  that end, restore the **actual** end. Where
  two restored ends meet, excise a tiny open
  neighborhood of the corner in their two small
  monotonicity windows. Take for example the sum
  of all four parameter distances to the indicated
  ends less than a small constant. Off the corner
  the only possible roots there have strict angle
  of one sign, determined by both monotonicities.
  For low-low and high-high the two signs conflict,
  so there are no such roots there. At low $h$,
  high $k$ the sign is positive, and at high $h$,
  low $k$ negative.
* Otherwise we may choose cuts tending to that
  end such that any line or conic traversal
  **through the cut** has a local minimum of the
  transverse coordinate there, and hence is
  nonlinear with tangent along the axis. To see
  this at the low $h$ end, take arbitrarily early
  $t<t'$ with $u(t)\ge u(t')$, and the last
  attainment of the minimum from $t$ to a fixed
  small interior parameter. It is strictly after
  $t$ and gives such a cut. The cuts tend to zero
  by strict positivity on compact inner intervals.
  Use time reversal at the high end.

The degree assertion still holds. Indeed start
with trims also at the strictly monotone ends,
as close to the ends as necessary. Excise the
corner neighborhoods first, since they carry
no angle-zero roots on this domain. Now restore
the strictly monotone ends. In the added portions
there are still no angle-zero roots for
sufficiently close initial trims. On the
restored faces this follows by (59) off the
corners, and compactness then suffices. Each
remaining cut has its previous strict angle
sign on boundary roots, and the excision faces
have the signs above when used.

At each fixed choice of cuts and excisions
make further arbitrarily short extensions of
the four individual end faces along the actual
walk as in the mark rule[†](#ref-height-lens).
More precisely extend the low face of the
first parameter and the high face of the
second in each triangle, keeping the order
constraint. Near a restored corner keep the
same affine inequality for excision, using
signed distances. All strict boundary
clearances and signs persist by compactness.
If the inward germ at a marked face is on a
line or conic which does not continue on
the other side, take the extended end off
this support.

By N §§1–2 and the nonzero degree, connected
positive first-limit families must meet boundary
witnesses of both signs. Indeed otherwise
extend separated signs instead of the angle,
using linear interpolation to the angle on
the boundary roots. Use extensions going to
zero, taking stages so late that the errors
at the extended ends are smaller than half
their prescribed nonzero distances from the
supports. The limiting data on the trimmed and
excised domains have both witnesses with
strict signs.

On a single principal assignment carrying
the corresponding marked points, if a marked
slot moves a positive distance in the limit
then its support carries a through traversal
at the marked cut or restored end. Indeed
N §2 stabilizes the support and the contiguous
projection from the mark gives the inward
germ. The choices of extensions and errors
rule out failure to continue. Thus a moving
mark off an excision face at either low end
forces a minimum with tangent along its axis,
by our hypothesis at a restored end. At an
unrestored high end the same holds by the
choice of cut. For a restored low end this
argument also works if all other trims and
excisions tend to zero in the same sequence,
provided the limiting motion in that slot is
nonconstant.

#### A corner has no exit

Send all remaining cuts to the ends and
the excision sizes to zero. We record why a
nonconstant limiting family cannot contain a
corner. A nonconstant limit on one assignment
from the corner moves at least three slots,
by N §2. Suppose $A,P$ both move. Their
folded projections contain a common time
interval from the corner. Thus their supports
are exchanged by vertical reflection. In a
parallel assignment the two different lines
would both be vertical, forcing a moving
$B$ or $C$ to stay on $x=0$. In a complementary
assignment the common level at $A,P$ is
symmetric about $x=0$, with center $(0,e)$.
For a nonlinear level its trace-zero quadratic
part is diagonal. For a zero pair the two
perpendicular reflected lines have slopes
$\pm1$. In either case the complementary
level containing $(0,\pm k)$ is $x(y-e)=0$.
A moving slot of $B,C$ must be horizontal,
and at most one can move. This keeps the sum
of their ordinates zero, contrary to
$u_1+u_2>0$ somewhere. Exchanging the pairs
treats motion of both $B,C$.

There is also no nonconstant continuum of
horizontally aligned tuples from the corner
in the full product of the four time windows.
Such tuples have $u_1=u_2,\ v_1=v_2$. For
a movement of the $h$ slots, the farther
of their two times from the chosen end
must pass a first record of a sufficiently
small positive value of $u$, measured from
that end. The times then agree, so both
$v$ values vanish. Near the corner both
$k$ times are at the chosen end, impossible
by $u_1+u_2>0$. One can first restrict to a
small neighborhood of the corner by boundary
bumping. Exchange the pairs if needed.

Together these exclusions apply also to a
network. If the limiting common angle is not
zero take a small ball at the corner missing
the exact marks to obtain an assignment
through the corner by boundary bumping.
For common angle tending to zero use N §3.
Either the corner is reached on an assignment
from a limiting mark, or itself belongs to
the marked limit. All marks would then be at
that corner by aligned interpolation. A
witness elsewhere gives an assignment out
of the corner once again. This reasoning
applies to diagonal choices of the earlier
extensions and stages, since all areas are
bounded below and the individual time
windows converge.

#### The marked tangents are incompatible

Consider first a nonconstant limiting family.
There is no corner, so the positive witness
is at $t_1=0$, the negative at $z_1=0$.
Only restored low ends could supply a moving
mark on an assignment here: a line or conic
germ from the lower end with strictly positive
transverse coordinate is strictly monotone
in that coordinate initially. Thus the
through rule above applies whenever the
corresponding marked slot moves. At a
constant limiting family the witnesses
coincide at a corner by the boundary signs.
We will work in that case at each fixed
sufficiently late choice of cuts, sending only
the further extensions to zero.

Here is the conic calculation for a positive
low $A$ mark at $(-h,u)$ which moves on one
principal assignment. By the mark rule it
is a minimum of ordinate on a nonlinear conic.
Write the equation with $\xi=x+h,\ \eta=y-u$:
$$
      \xi^2-\eta^2+2\lambda\xi\eta-2D\eta=0,\qquad D>0 .
$$
The center is
$$
               (-h+\lambda d,u-d),\qquad
                      d=D/(1+\lambda^2)>0 .
$$
At the witness the opposite slot has
$\xi=H,\ \eta=u_2-u_1>0$, with $\eta<H$.
Consequently
$$
          2D=H^2/\eta-\eta+2\lambda H.                       \tag{61}
$$
There is a uniform strict bound $\eta/H<1$
on the compact products. Thus $H^2/\eta-\eta$
is bounded below by a positive constant
whenever the formula is used.

On a single assignment joining the two low
witnesses both marked slots must move, since
keeping the face parameter fixed preserves
its strict angle sign. At the negative $B$
mark $(v,-k)$ interchange the coordinates.
The two nonlinear supports are complementary,
so in the $B$ formula the mixed-term coefficient
is $1/\lambda$ and $\lambda\ne0$. Indeed the
matrices are proportional to
$$
             \begin{pmatrix}1&\lambda\\\lambda&-1\end{pmatrix},
             \qquad
             \begin{pmatrix}-\lambda&1\\1&\lambda\end{pmatrix}.
$$
The common center gives, with $w>0$ the
counterpart of $d$,
$$
         \lambda d+w=h+v,\qquad d+w/\lambda=k+u .
$$
Thus $\lambda=(h+v)/(k+u)>0$. After exchange
take $\lambda\ge1$. In our applications
$h\to r,\ k\to s,\ u,v\to0$, or these
are the exact values. Hence $\lambda$ stays
bounded. Since $H\ge2h$, (61) gives
$\lambda d>h$ with a fixed positive margin,
contradicting the first center equation.

In a network take the common angle tending to
$\phi$. If $\phi\le0$ use the positive $A$
mark. Starting there, take a component above
the common angle by a margin tending to zero,
reaching equality with that threshold by
boundary bumping. This is on an attached
assignment by G. It has nonconstant limit
and the marked slot moves, since the angle on
the marked face stays strictly positive in the
limiting family. The mark forces a mixed
assignment with conic as above, and its axes
are at $\phi,\phi+\pi/2$. Thus
$\lambda=\tan(2\phi)\le0$. At alignment one
of $B,C$ must be at the center of the conic,
impossible since its abscissa is negative.
For $\phi\ge0$ use $B$ and interchange the
coordinates, which reverses the angle. This
excludes the nonconstant limit.

Finally suppose the families shrink to a
corner. It must be low-low or high-high since
the two faces at a mixed corner have the same
sign, also on the associated excision face.
At low-low neither end can be strictly monotone
initially. For example strict increase of $u$
would prohibit the negative witness nearby by
the ordered times. At high-high the same proof
uses strict decrease. Thus at either corner
both witnesses come from **unrestored** cuts.
For each fixed sufficiently late choice we
have both strict signs, and through tangency
of any moving mark, as proved above. All
positions in these families approach the
corner uniformly as the choices tend to
their limits. Formally take the second limits
at each fixed choice first, and then a
subsequence as the choices vary. This is
allowed by diagonal selection in the preceding
nonconstant-limit argument.

The low-low contradiction now follows from
the same computation and network argument
at these fixed choices. At high-high the
negative mark is $P=(h,u)$ with a horizontal
minimum, the positive $C=(v,k)$ with a
vertical minimum in the exchanged frame.
On one assignment their common center would
give
$$
        \lambda d+w=v-h,\qquad d+w/\lambda=u-k .
$$
Both right sides are strictly negative, so
$\lambda>0$ by division and the first equation
is impossible. In a network take the negative
$P$ mark for $\phi\ge0$. The marked angle
stays strictly negative for this fixed choice,
so again the marked position moves on the
attachment reaching alignment. Its center
has abscissa $h+\lambda d\ge h$ since
$\lambda=\tan(2\phi)\ge0$. But $h$ is near
$R>0$ and both other abscissas are uniformly
near zero. Exchange coordinates for $\phi\le0$.
This final contradiction proves (58). $\square$

### The first reach of half the opposite gap

In fact the larger displacement in (58) has
a further cost. Retain all the hypotheses of
the two-excursion proposition. Write $d=S-s$.
If $2\max u\ge d$, let $T$ be the **first**
time with $u(T)=d/2$. Then
$$
 \boxed{\displaystyle
      h(T)\ \ge\ a\left(1+\frac{(b+d)d}{2sS}\right)>a,
                  \qquad a^2<sS .}                            \tag{62}
$$
There is an exchanged conclusion if
$2\max v\ge R-r$. In particular the two large
displacements cannot both occur. When $a\le b$
it is the $h$ excursion that must pass **beyond**
the horizontal anchor width $a$ before its
return. Equality $a=b$ is impossible. This
excludes all pairs under (57) and the stated
through conditions whose widths stay within
their respective anchor bounds.

#### A test at a first record

Set $m=d/2$ and $H_*=h(T)$. Assume the first
inequality in (62) fails strictly. Use the same
slots as in (59), with residuals
$$
   X=h_2-h_1-v_1-v_2,\qquad
   Y=k_2-k_1-u_1-u_2,\qquad
   E=H(v_1-v_2)-L(u_2-u_1).
$$
Fix $t_2=T$ for now and restrict
$$
 t_0\le t_1\le T,\qquad
                0\le z_1\le\delta,\quad 1-\delta\le z_2\le1,
$$
where $0<t_0<T$ is sufficiently close to $T$
and $\delta>0$ is chosen small afterwards.
In this box at $X=E=0$ we have $Y<0$
except at
$$
                 t_1=t_2=T,\quad z_1=0,\quad z_2=1 .            \tag{63}
$$
There all three residuals vanish.

In fact if this fails as $\delta\downarrow0$,
then off (63) we have $t_1<T$, hence
$u_1<m$ and $v_1>v_2\ge0$. Also $t_1\to T$
by strict first attainment and $E=0$.
Using $Y\ge0$ and (57) gives
$$
 \begin{aligned}
 d(S+s)&\ge k_2^2-k_1^2+(2a+v_1+v_2)(v_1-v_2)\\
       &\ge Ld+2(a-h_1)(v_1-v_2),\\
 2d(k_1-s)&\le\left(2(h_1-a)+dH/L\right)(v_1-v_2).
 \end{aligned}
$$
Here $k_2-k_1\ge d-(m-u_1)$ and
$m-u_1=H(v_1-v_2)/L$. We also have
$$
 \begin{aligned}
 (k_1-s)(k_1+s)&\ge2av_1,\\
 H(v_1+v_2)&\ge(2b+u_1+u_2)(m-u_1)
 \end{aligned}
$$
by the two monotonicities. Thus
$$
 \limsup \frac{v_1-v_2}{v_1}\le\frac{S+s}{b+S},
 \qquad
 \frac{2da}{s}\le
      \left(\frac{4S H_*}{S+s}-2a\right)\frac{S+s}{b+S}.
$$
In the second bound the coefficient in parentheses
must be positive already by the preceding inequalities.
Rearrangement gives precisely the contradicted
lower bound on $H_*$. This verifies the assertion
about (63).

For $t<T$ close to $T$ which is a strict first
record of $u$ take $t_2=t$ and
$t_0\le t_1\le t$, with the same two $z$
intervals. The degree of $(X,Y,E)$ on this
three-dimensional box is odd.

* At $t_1=t_0$ we have $X>0$ by (57),
  first attainment at $T$ and small $\delta$.
  At $t_1=t$ we have $X<0$ unless
  $z_1=0,\ z_2=1$, where $Y>0$.
* At $z_1=0$ we have $E<0$ whenever $X=0$
  except at the same exceptional point. At
  $z_2=1$ we have $E>0$ at $X=0$ with
  $t_1<t$. Indeed
  $H v_1\ge(2b+u_1+u_2)(u_2-u_1)$ and
  $2b>L$ for sufficiently small $\delta$.
* On either of the far $z$ faces we have
  $Y<0$ whenever $X=E=0$ by compactness
  from the calculation at $T$.

Thus one can first replace $Y$ by
$\xi-z_1-(1-z_2)$, $0<\xi<\delta$.
On this zero section $E$ can next be
replaced by $z_1-\xi/2$ by the two strict
end signs where $X=0$. The opposite signs
of $X$ in $t_1$ now give odd degree.

#### Where the family must end

Now allow $t\le t_2\le T,\ t_1\le t_2$.
Every root on this slab is arbitrarily close
to (63) for $t$ sufficiently close to $T$,
by compactness. Apart from $t_2=t$ the only
boundary roots are (63) and those at $z_1=0$.
Indeed the far faces were cleared already,
and an equality $t_1=t_2$ would force (63).
At $z_2=1$ off (63) we would have $v_1>0$
and $u_2>u_1$, and the same strict sign of
$E$ as before. The $t_2=t$ face has strictly
positive angle by first attainment. At
$z_1=0$ off (63) the angle is strictly negative.

For fixed $t$ there is a link from the first
face to the remaining boundary by the pin
degree just proved. To spell out the sign
test, on a slightly longer slab starting
just before $t$ use the fourth test $t_2-t$.
The degree is odd by elimination. All boundary
roots near $t_2=t$ lie on the starting face
with strict negative fourth test, as all other
faces there are clear. Take the added length
to zero, also extending $z_1$ just before
zero to implement the same through rule as
above. Take errors sufficiently small for
both marks. Thus at any nonconstant assignment
on which a marked $P$ at $t$ or a marked $B$
at zero moves, its support continues through
the marked time. This argument permits roots
on the order equality face near (63), which
are assigned to the remaining boundary.

There can be no such link meeting (63). For
an assignment leaving (63), both $h$ slots
move by order and uniqueness at $t_2=T$.
They share a time side in the fold. As in
the no-exit proof at a corner this forces a
horizontal motion of just one of $B,C$, or
neither moves. In either case
$u_1+u_2=S-s=2m$ throughout, impossible.
For horizontal interpolation use first records
of $m-u$ from $T$ backwards. At a first
positive record of the farther time,
$u_1=u_2$ would imply $t_1=t_2$, then
$v_1=v_2=0$, and hence $u_1=u_2=m$. Apply
N §3 just as at a corner. The interpolation
here need only stay in the four slot intervals.

Consequently the link meets $z_1=0$ at
strictly negative angle. If $u$ increases
strictly up to $T$ on a terminal window,
this is impossible by the order of the
two $h$ times and uniform closeness to (63).
Otherwise choose strict first records $t$
tending to $T$ which are local maxima of $u$.
Indeed take $p<q<T$ arbitrarily close to $T$
with $u(p)\ge u(q)$ and the first attainment
of the maximum up to $q$. It is before $q$
and tends to $T$ by strict first attainment
at $T$.

On one principal assignment both marked slots
would have to move by the opposite signs.
At $B$ the support is a nonlinear conic with
vertical tangent, by the through hypothesis.
It is the **same** conic for all the chosen
records giving such an assignment, since the
inward germ is fixed. The complementary level
at $P$ must be a nonlinear conic with a
horizontal maximum of ordinate at the record.
Its center and quadratic part are fixed by
the $B$ support, though the level could vary.
This is impossible. At the marked witness
$A,P$ have the same quadratic value and at
$P$ the horizontal derivative vanishes. In
the limit they are distinct positions at the
same height. On the horizontal the quadratic
coefficient is nonzero, by the horizontal
tangency on a nonlinear rectangular hyperbola.
A quadratic cannot take its stationary value
twice.

In a network take the common angle tending to
$\phi$ at fixed record. At $\phi\ge0$ use
the $B$ mark and the argument following (61).
The attached mixed assignment reaching the
common angle would require $A$ or $P$ at a
center of negative ordinate. At $\phi\le0$
use $P$. The equation at this horizontal
**maximum** has the sign of $D$ in (61)
reversed, so its center has abscissa
$h_2-\lambda D/(1+\lambda^2)$ with $D>0$
and $\lambda=\tan(2\phi)\le0$. This is at
least $h_2$, bounded below near $H_*>0$.
But $B,C$ both have abscissas uniformly near
zero, again impossible at alignment. This
proves the first inequality of (62).

Finally (57) gives
$$
                H_*^2\le R^2+bd+d^2/4\le a^2+bd+d^2/4 .
$$
Squaring the lower bound for $H_*$ and
discarding the positive quadratic term gives
$a^2(b+d)/(sS)<b+d/4$, hence $a^2<sS$.
Exchange coordinates for the other inequality.
Since $s<S\le b$, the first large displacement
requires $a<b$, and the second $b<a$. The
proposition (58) now gives all the assertions.
$\square$

### Exclusion of the two excursions

**Theorem.** The two excursions in (57), with
the through conditions there, are impossible.
This includes equality in (58) and allows
overhang past either or both supporting widths.
In particular the conclusion imposes no
bound on the height or on the number of
changes of height of either excursion.

Assume they exist. Exchange coordinates to
take $a<b$, using (62) to exclude equality.
Put $d=S-s$, $m=d/2$, $T$ the first reach of $m$
by $u$ and $H_*=h(T)$ as before. We have
$$
           H_*>a\ge R>r+2\max v .                              \tag{64}
$$
We need one more fact from the pin test.
The walk has no line or conic traversal
through the specified $B$ time at $z_1=0$.

Indeed there must be points other than (63)
arbitrarily near (63) with $t_2=T$, $X=E=0$,
$Y\ge0$ and $t_1\le T$. Otherwise take a
sufficiently small box of the first-record test.
The proof from the pin degree onwards uses
only the strict sign $Y<0$ at all such
noncentral points, so it gives the same
contradiction. For a sequence of the points
just obtained the inequalities following (63)
in the proof of (62), specifically the bound
on $2d(k_1-s)$, give a constant $C$ with
$$
  0<v_2<v_1,\qquad
  \frac{a}{s}v_1+o(v_1)\le k_1-s\le C(v_1-v_2).
$$
The first strict inequality follows also from
$\Delta[h^2-(b+u)^2]\ge0$ and $2b>L$ near
(63). A vertical tangent at $B$ is impossible,
and the through hypothesis proves the fact.

#### The boundary count

Choose $p<T$ a strict first record of $u$
close enough to $T$ that $h(p)>R$. Keep
**the entire remaining interval** for $t_2$,
even past all reaches of $m$. Take
$$
  0\le t_1\le t_2,\qquad p\le t_2\le1,\qquad
                        0\le z_1\le z_2\le1 .
$$
Give positive boundary signs on $t_2=p$
and $t_1=0$. These two parts are disjoint
on the roots since $h(p)>R>r+2\max v$.
At both faces $\theta>0$, by first attainment
on the former and $u_2>0$ on the latter.
Indeed $t_1=0,t_2=1$ is impossible by (64).

Give negative signs on the rest of the
boundary. The only possibilities there are

* $z_1=0$ with strictly negative angle,
* the two corners $t_1=t_2=1$,
  $z_1=z_2\in\{0,1\}$,
* or
$$
 t_1=t_2=c,\qquad u(c)=m,\qquad z_1=0,\qquad z_2=1 .           \tag{65}
$$
The last two cases have angle zero.

Indeed, at $t_2=1$ with $0<t_1<1$ we have
$u_1>0$ and $h_1<R$, since $v_1=v_2=0$
would give angle zero. This contradicts (60).
For $t_2<1$, $z_1=z_2$ is impossible since
$u_2>0$. At $t_1=t_2$ we have $v_1=v_2=0$,
hence (65). At $z_2=1$ we have $k_1<S\le b$,
so (60) gives $v_1=0$. Thus $u_1=u_2=m$
and $h_1=h_2$. This last equality implies
constancy of the first control between these
times, putting the whole passage there on the
same line or hyperbola branch. Such travel is
injective by S §1. This gives (65), and the
same reasoning applies at $z_1=0$ if $v_2=0$.

We compute the degree modulo two on the
positive boundary. On the record face take
$t_1$ in its full interval and the entire
$z$ triangle. In $E$ replace $L$ by
$\max(\epsilon,2k_2-u_1-u_2)$, with
$0<\epsilon<\min(2b,2\min k)$.
This does not change the degree since
$Y=0$ gives the old coefficient. On $X=0$
the resulting $E$ is strictly negative at
$z_1=0$ and strictly positive at $z_2=1$
when $t_1<t_2$, using $u_2>u_1$ and
$$
            H v_1\ge (2b+u_1+u_2)(u_2-u_1)
                         \qquad (z_2=1).
$$
At $t_1=0$ we have $X>0$, and at
$t_1=t_2$ we have $X<0$ except at the
vertices of the $z$ triangle. On $z_1=z_2$
we have $Y<0$. At $t_1=t_2,z_1=0,z_2=1$
we have $Y=d-2u_2>0$. Replace $Y$ by
$\xi-z_1-(1-z_2)$, $0<\xi<1$. Exactly as
in the pin test at (63) the degree is one.

The $t_1=0$ face contributes zero. Increase
$h_2$ on this face by a constant, continuously
until $X>0$ throughout. The end faces at $p,1$
are clear by the strict first-coordinate bound.
The other boundary exclusions on this face
still hold. In the interior $u_2>u_1=0$ and
the first control comparison to the low
end can only improve. In particular a root at $z_2=1$
is excluded by (60). This proves the
claimed total degree.

For detail, if the first three tests have no
roots where different boundary pieces meet a
given positive face, the degree with a fourth
test prescribing the signs is the sum modulo
two of the first-three degrees on the positive
faces. This follows by taking the fourth test
negative except in thin collars about the
positive boundary roots, with its only transition
on each collar at a small inward distance.
Use compactness to restrict to the interiors
of the selected faces, and eliminate that
distance. Straight interpolation on boundary
roots allows any test with the same signs.

Extend each of the two positive faces and
the low $z_1$ face just past the indicated
mark as before. Thus the added widths tend to
zero, with the support and approximation
conventions of (61). The compact positive
and negative sets of boundary roots are
separated. The same degree holds by compactness
and boundary homotopy, also at (65) where
all incident faces are negative. We obtain a
link from a positive face to a negative one,
with the through rule for any moving marked
slot on a single assignment. At (65) and at
the corners we do not need a through rule.

#### A single assignment

We use one exclusion throughout. If the two
$h$ slots move on a single assignment with
a common nontrivial time interval in the fold,
the supports are interchanged by vertical
reflection. In the complementary case $B,C$
must be on $x(y-e)=0$ as at a corner. At
**any** tuple of strictly positive angle we have
$v_1>v_2>0$, impossible there. In the parallel
case the lines are vertical and a corner or
(65) would put $B,C$ on the same line.
On an attached piece from an angle different
from the common one only the complementary
case occurs.

On one assignment carrying the two witnesses
$B$ moves from $v_1=0$ to $v_1>0$. The negative
witness cannot be a corner, since both $h$
times then have to reach $1$ from strictly
earlier times and the overlap exclusion applies.
By the through rule at $z_1=0$ this leaves only
(65). Put $l=h(c)$, so
$l\ge H_*>a$ by (57). The marked slot at
the positive witness moves, since otherwise
the positive face would contain the negative
witness too.

* If $t_2=p$ at the positive witness, both
  $h$ slots have to reach $c\ge T>p$.
  Since $t_1<p$ initially their folded
  projections overlap on an interval.
* If $t_1=0$, the marked $A$ conic has a
  horizontal minimum at $(-r,0)$. If the $P$
  time is less than $c$ the projections again
  overlap. Otherwise its width at the mark is
  at most $r+2\max v<R<l$, so its time is
  strictly after $c$ and its ordinate strictly
  less than $m$ by (57). On the conic the two
  roots in abscissa at $y>0$ are
  $$
       x_\pm(y)=-r-\lambda y
                      \ \pm\sqrt{(1+\lambda^2)y^2+2Dy},
       \qquad D>0,
  $$
  by (61). At $m$ the two roots are $-l,l$,
  so $\lambda=-r/m$. The $A$ portion up to
  $c$ follows $x_-$ near $m$ from below and
  $P$ from $c$ follows $x_+$ back to lower
  ordinates. Indeed height is a strict parameter
  on each such arc by injectivity and the displayed
  formula, with the two roots distinct for
  $y>0$. Put $h_L=-x_-$ and $h_R=x_+$. The
  first control of (57) on the two time intervals
  gives
  $$
               l h_L'(m)\ge b+m\ge l h_R'(m).
  $$
  But $h_R'(m)-h_L'(m)=2r/m>0$.

Thus neither of the two positive faces can work.

#### An attachment from a boundary witness

Take the limiting common angle $\phi$ in
a network. As before $|\phi|<\pi/4$, and
from a witness strictly off it we can take
an attachment reaching that angle.

If $\phi\le0$ use the positive witness. A
marked $A$ minimum at $t_1=0$ forces the
center of the attachment to have negative
abscissa by (61), impossible at alignment.
The marked slot moves since the angle at
the face is strictly positive.

It remains to check the $p$ witness, where we
need no regularity at all. The $P$ time at
alignment is some $t'>p$. The $A$ time there
is at most $p$ since otherwise the folded
projections overlap as before. Consequently
$$
                 u(t')\le u(t_1)\le u(p)
$$
at alignment. On the traversed interval
$[p,t']$ the maximum of $u$ occurs before
$t'$, possibly at $p$. It is a local maximum
on the full walk passage by first attainment
at $p$. If needed at $p$ use the through rule
since this is the moving marked slot. Thus
$P$ is on a nonlinear conic with a horizontal
maximum. A constant portion of ordinate at
this maximum cannot occur on such a support,
and a horizontal line through $p$ is impossible
by strict first attainment. At the maximum
$h\ge h(p)$ by (57). In (61) for this maximum
the sign of $D$ is reversed, so the center has
abscissa $h-\tan(2\phi)D/(1+\tan^2(2\phi))$
with $D>0$. This is at least $h(p)>R$, again
impossible for the center at alignment.

If $\phi>0$ take the negative witness and
its attachment. The $B$ slot has to move
since $v_1>v_2\ge0$ at alignment. By the
through rule this leaves (65) and the corners.
But from a corner both $h$ times would have
to move from $1$ to times strictly before $1$,
since $u_2>u_1$ at alignment. Again the overlap
exclusion applies.
This leaves (65). Put again $l=h(c)$.

* If $B,C$ are the zero pair their two
  perpendicular lines meet at the center of
  the assignment. On the line at angle $\phi$
  through $(0,-s)$ an increase of abscissa
  gives $k_1<s$, whereas $k_1>s$ whenever
  $v_1>0$ by (57). If $B$ is on the other
  line, the intersection with the line at
  $\phi$ through $(0,S)$ has negative
  abscissa. Neither slot can reach it.
* If $A,P$ are the zero pair and $P$ is on
  the perpendicular to direction $\phi$, the
  intersection of the lines is
  $$
                (l\cos(2\phi),m+l\sin(2\phi)).
  $$
  The $P$ slot must reach it at alignment.
  Its first control in (57) there is strictly
  smaller than at $c$. So its time is less
  than $c$, forcing the $A$ time less too.
  If $A$ is on the perpendicular, it must
  instead reach
  $$
                (-l\cos(2\phi),m-l\sin(2\phi)).
  $$
  Its first control there exceeds the value
  at $c$ by
  $2l\sin(2\phi)(b+m-l\sin(2\phi))>0$,
  since the final ordinate is nonnegative.
  Thus both times are greater than $c$.
  In either case the two folded projections
  overlap. The perpendicular lines would
  be exchanged by vertical reflection, which
  requires angles $\pm\pi/4$.

This proves the theorem. $\square$

### A sign at two far ends without genuine crossings

We strengthen (54) for the following setting
on the walk. Take $a,b>0$. Suppose a straight
traversal on the horizontal contains $(-a,0)$
in its interior, and one on the vertical contains
$(0,-b)$ in its interior. Suppose also that

* at $(a,0)$ one time side is horizontal and
  the other has positions off the horizontal
  arbitrarily near, and use the analogous
  condition at $(0,b)$ on the vertical,
* the maximal traversal through $(-a,0)$ stops
  strictly short of $(a,0)$, and likewise that
  through $(0,-b)$ stops strictly short of $(0,b)$.

**Proposition.** In the two specified departures
the ordinate at the first and abscissa at the
second must have the **same weak sign** throughout
sufficiently short intervals. This requires no
genuine through traversal of either straight
interior and no initial interval of strict
departure. As in (54), for arbitrary choices of
signs of the initial positions, use the sign of
the starting abscissa times the departing
ordinate, and the sign of the starting ordinate
times the departing abscissa. The assertion here
concerns the specified time sides.

The stopping condition is in particular fulfilled
when the two maximal intervals in each axis have
separated inner ends. The individual intervals
are allowed to go past the center.

#### A variation of the exceptional conic test

Use the notation of
the conic test[†](#ref-conic-reversal).
For $u>0$ replace the two supplementary ray
conditions by these:

1. The maximal horizontal traversal starting
   from $(-r,0)$ to the right stops strictly
   before $(r,0)$.
2. If $r=h$, at the time using the downward
   vertical at $(r,0)$ the other time side is
   horizontal in either direction.

The same exclusion holds. In the case $r<h$
the maximal rightward abscissa is $x_*<r$.
In §2 of the test follow the branch
$$
           t=\sqrt{h^2-2ru+u^2}
$$
to its end or to a value $u$ strictly between
$\max(r,r+x_*)$ and $2r$. In this whole open
range $0<u<2r$ one has $t<h$ and $u<t+h$,
the latter by $t^2-(u-h)^2=2u(h-r)>0$.
In §3 the artificial far face, if used, has no
root by $u-r>x_*$. Thus all conclusions needed
for the exit argument in §4 are unchanged.

In the line case $r=h$ we need only to prevent
the line $t=h-u$ reaching $(r,0)$. A leftward
ray works as in the test. With the rightward
ray instead, reaching this point gives three
rays, to the right, down and northwest. They
form part of a finite straight star by the
sector restriction above. In the two sectors
of angle $135^\circ$ only their bisectors
could be added, and those are excluded by the
right angle lemma[†](#ref-right-angle) on the
rightward and downward rays. The only remaining
possible ray is southeast. Since the number
used is even, it occurs, and it must be paired
with northwest at a visit since the other two
are already paired. This gives a straight
traversal through a repeated position, contrary
to S. This proves the variation. We use the
original conic test unchanged for $u<0$.

#### The two flat slots

Suppose now that $P=(x,y)$ has $y<0$ and
$C=(v,z)$ has $v>0$ arbitrarily early in the
respective departures. The other conflict
exchanges the axes. Use $A$ on the given
horizontal interior and $B$ on the vertical.
At midpoint and perpendicularity we have
$$
 A=(v-x,0),\quad B=(0,y-z),\qquad
            v(2x-v)+y(2z-y)=0 .                               \tag{66}
$$
Choose all the windows small enough for the
midpoint outputs to be strictly interior and
for the angle of $P-A$ to have absolute value
less than $\pi/4$. There is a uniform positive
area bound on solutions.

Choose a short passage at $C$ from the last
zero of $v$ before some strictly positive
value, up to that value. Write the starting
position as $(0,b_0)$, possibly different from
$(0,b)$. Now take any sufficiently early open
interval of $y<0$ on the $P$ passage, measured
from its left endpoint with $y=0$, and work
up to any inner time there. Its initial
position is $(a_0,0)$. We mean here a component
of $y<0$ in a short initial window, with the
window short enough for (66) to have opposite
strict signs on the two $C$ faces whenever
$y<0$. Throughout the open component, on
compact inner intervals of the pin the degree
in the other three variables is odd by (66)
and the two eliminations.

Use N §§1–2 on all four slots to obtain a
link spanning the pin interval. Start the pin
interval sufficiently near its left endpoint.
We can insist that the two ends have different
angles throughout their sets of roots. Indeed
the angle tends to zero at the start while it
is strictly negative on the whole compact pin
interval.

Such a link uses a single assignment upon
passing to a subsequence. Otherwise the limiting
common angle of a network is strictly between
$-\pi/4$ and zero for this fixed interval.
At least one end would have an attachment to
that angle. On a moving part of that assignment
at least one of $A,B$ must move by N §2. Its
coordinate line is impossible, since the only
lines in the attachment make angles that are
multiples of $\pi/4$ relative to the common
direction.

Let the start tend to the left endpoint,
keeping the other end fixed. By N §2 the
assignment stabilizes. At the left endpoint
$v=0$, so $C=(0,b_0)$ by the choice of its
interval. Both $P,C$ move. Exactly one of $A,B$
moves since adjacent lines of a principal
assignment cannot be perpendicular.

* If $B$ moves, it travels vertically and $A$
  stays at $(-a_0,0)$. Thus $C$ moves horizontally,
  since it cannot be vertical. This gives
  $z=b_0,\ x=a_0+v$, and
  $$
                 x^2-(y-b_0)^2=a_0^2-b_0^2 .
  $$
  The corresponding starting passages in
  (66) violate the conic test with exchanged
  coordinates, $r=b_0,h=a_0,u=y<0,t=x$.
  Indeed $A$ is interior to the stipulated
  traversal, and the moving $B,C$ supply both
  rays of that test.
* If $A$ moves, $B$ stays at $(0,-b_0)$ and
  $P$ moves vertically. Thus $x=a_0,\ z=b_0+y$
  and
  $$
                  (v-a_0)^2-z^2=a_0^2-b_0^2 .
  $$

The second case holds for every choice made
above. In particular an early negative component
cannot return to zero within the short pin window.
Indeed the passage is vertical up to every
inner time, and cannot repeat a position there
or at its ends. Thus $y<0$ immediately, and
$a_0=a$. Now use the variation of the
conic test with $r=a,h=b_0,u=v>0,t=z$ and
$B$ interior to the stipulated vertical.
The outgoing $C$ arc starts on the displayed
conic since the projection from $v=0$ is
connected and the travel is injective there.
The other time side at $P$ is horizontal.
The stopping condition for the traversal at
$A$ is precisely the one required. This gives
the last contradiction. $\square$

### A monotone quadratic cannot flatten against the departing anchor

The next test rules out an interval of constancy
as well as a strict change of order. It uses no
cyclic order. Take a reflected pair
$$
        A=(-X(s),Y(s)),\qquad P=(X(t),Y(t)),\qquad X>0
$$
on two time intervals of the walk with a common
parametrization as above. Fix an ordinate $e$ with
$Y>e$ and put
$$
                     S=X^2-(Y-e)^2 .
$$
Assume $2Y-e$ stays interior to a vertical
traversal on the walk. At $(0,e)$ assume a
passage
$$
               B=(v,e+w),\qquad v>0,\quad w<0                \tag{67}
$$
strictly on a punctured initial interval. The
copy with $v<0$ follows by reflection. In
particular the motion of this pin need not be
ordered in either coordinate.

**Lemma.** Suppose $S$ is nondecreasing and the
reflected passage admits a Lipschitz
parametrization on compact inner intervals.
It is impossible for $S$ to increase overall
up to a nontrivial interval of constancy on
which $Y$ increases. The same conclusion holds
if the Lipschitz assumption is made locally
only in the part before the interval of
constancy. For instance it suffices to have
another monotone quadratic at a distinct
anchor there.

To see this, put $c$ at the **first** time
at the constant level and choose $\beta>c$
in the interior of the constant interval. On
that interval the height increases strictly
by injectivity on the branch. Before $c$ use
parameters $\alpha$ arbitrarily close to $c$
with $S(\alpha)<S(c)$ and
$$
         S(t)-S(\alpha)\ \ge\ \rho |Y(t)-Y(\alpha)|,\qquad
         S(t)>S(\alpha)\quad(\alpha<t\le\beta)
$$
for some $\rho>0$ depending on $\alpha$. Such
choices follow from positive differentiation
in a Lipschitz parameter where $S$ still gains,
and compactness outside a short right
neighborhood. We can choose $X(\alpha)<X(\beta)$.
Work sufficiently close to $c$ for all the
midpoint outputs below to be interior.

#### A pin triangle

Use $\alpha\le s\le t\le\beta$ and
$C$ on the given vertical. With $B$ pinned,
eliminate the ordinate of $C$ and use (56).
The remaining equations are
$$
 \begin{split}
     X(t)-X(s)&=v,\\
     S(t)-S(s)+2w(Y(t)-Y(s))&=0,\qquad
     C=(0,Y(t)+Y(s)-e-w).
 \end{split}                                                   \tag{68}
$$
For every sufficiently early pin (67) this
has odd degree. At $s=\alpha$ on the first
equation the second residual is positive.
At $t=\beta$ on the first equation the second
residual is negative. To check the latter
it suffices to consider potential zeros or
wrong signs. In the limit of shrinking pins
one need not have $s=\beta$ just from the
first equation. We choose the left interval
so short that
$$
           \max_{[\alpha,c]} X < X(\beta) .
$$
Then $s$ must be in the constant interval
and $Y(s)<Y(\beta)$, giving the strict sign.

Interpolate the second residual to
$\alpha+\beta-s-t$. The corner $(\alpha,\beta)$
is clear by the strict width margin, and the
diagonal by $v>0$. On the resulting line the
first residual has opposite strict signs at
its ends. All lengths have fixed positive
lower bounds, using $X>0$ and $Y>e$.

Apply N §§1–2 with W in **all four slots**
to get a link from the initial pin to a
positive pin. Indeed first use a closed inner
interval of pins with the pin time as fourth
test, next let its near end tend to the start
by diagonal choice. The final pin is fixed for
each $\alpha$. At every witness with $v=0$,
(68) gives $s=t$ since $Y>e$ and a repeated
position would put the intervening passage
on a single level of $S$. Denote that common
parameter by $t_0$. In particular the angle of
$AP$ there is zero, whereas it is strictly
positive for each positive pin.

We need only exclude a limiting part on a
single principal assignment from an initial
pin to **any** positive pin. Indeed in a network
with nonzero limiting common angle use the
attachment from the initial pin to that angle.
For zero common angle use the attachment from
the positive pin. This is N §3 on the actual
families with the indicated marks, so (68)
and the ordered triangle continue to apply.

#### Which initial pin could leave?

Suppose there is such a part on one assignment.
The $B$ slot moves in both coordinates. Thus
$C$ cannot move on the vertical, since that
would force $B$ horizontal or vertical. Both
$A,P$ must then move by N §2. The constant
$C$ has only finitely many possible heights
here. Indeed within the given compact inner
range of the vertical only finitely many
points fail local purity. At a pure position
the moving assignment must use the vertical
even in a slot fixed in the limit, by the
pure-slot argument following (39). More
explicitly, a nonconstant projection before
the limit on that pure interval fixes the line,
and an already constant projection requires
a gate on its support, again forcing that line
by genericity.

Write
$$
                H=X(t_0),\qquad K_0=Y(t_0)-e>0 .
$$
We claim that for such a part
$$
                  w/v\longrightarrow-H/K_0                  \tag{69}
$$
on the specified germ. This will fix $H$
once $K_0$ is chosen, since the $B$ support
contains a fixed one-sided passage and has
a tangent at $(0,e)$.

Approach the initial witness by positive pins
on this part. This is possible at every such
witness. At a fixed $C$ and initial $B$ the
heights of both $A,P$ are fixed by (68). They
cannot both use that horizontal as support, so
there are only finitely many such tuples. The
time at $s=t$ is unique by monotonicity and
branch injectivity. Use connectedness.

At positive pins tending to this witness
$$
 \begin{split}
  Y(t)-Y(s)&=(H/K_0+o(1))v,\qquad
  Y(t)+Y(s)-2Y(t_0)=w,\\
  S(t)-S(s)&=-2w(Y(t)-Y(s))=O(|w|v).
 \end{split}
$$
In fact $s\le t_0\le t$ since the two folded
time projections cannot overlap in an interval.
Otherwise their supports are interchanged by
reflection. The parallel case would require
verticals and hence a vertical $B$. In the
complementary case the calculation at a corner
in (59) gives $x(y-e')=0$ on $B,C$, impossible
for the indicated motion of $B$ from $(0,e)$.
Thus the common time $t_0$ separates the two
projections, in the specified order.

If (69) fails, on a sequence both individual
height increments from $Y(t_0)$ have magnitude
at least a positive constant times $|w|+v$.
The two individual changes in $S$ have
magnitude $O(|w|v)$ by monotonicity. Hence
both assigned tangents are those of the
common level of $S$, with abscissa derivatives
in height $-K_0/H$ and $K_0/H$ respectively.

This cannot occur. The tangents are not
parallel. If they are the assigned perpendicular
lines then $H=K_0$ and the lines are exchanged
by reflection. If the support is a nonlinear
conic, write its equation in $\eta=y-Y(t_0)$.
There is no linear term in $x$ by equality at
$x=\pm H$. The two derivatives just found
force the mixed term to vanish and the conic
to have center $(0,e)$. Indeed for the
quadratic part $\alpha'(x^2-\eta^2)+2\lambda x\eta$
the two tangent equations give $\lambda=0$,
and $\alpha'\ne0$ by the finite derivatives
on this nonlinear level. Again the complementary
level through $B,C$ would give $x(y-e)=0$.
This proves (69).

#### Moving the left cut

The preceding argument leaves only finitely
many candidate $t_0$ in a fixed compact
neighborhood of $[c,\beta]$, independently of
$\alpha$. Indeed $2Y(t_0)-e$ belongs to the
finite exceptional list on the vertical and
(69) determines $X(t_0)$, since every such
assignment includes a germ on the **same**
$B$ passage. Each such position occurs only
once on our reflected interval.

Take $\alpha$ sufficiently close that no
candidate less than $c$ remains. The $P$
time projection runs from $t_0$ to larger
values, hence on the constant interval.
If this is a nonlinear branch, its complementary
level at $B,C$ is again $x(y-e)=0$.
If it is a line it has slope $+1$. Parallel
lines are impossible by (67), since a line of
slope $+1$ from $(0,e)$ cannot carry that
departure. With perpendicular lines for $A,P$
the reflected one through $A$ and the one
through $P$ meet at $(0,e)$, again giving the
excluded complementary level. This finishes
the proof. $\square$

#### Two variations

* In (67) the interval for $2Y-e$ may include
  the lower endpoint of the vertical. Keep the
  upper end strict. At positive pins the output
  in (68) is strictly above that lower endpoint
  since $w<0$. The lower endpoint adds at most
  one value to the finite list in the proof.
* For $v>0,w>0$ there is the analogous exclusion
  for $S$ **nonincreasing**, first dropping
  strictly and then constant on a nontrivial
  interval of increasing height. Use interior
  outputs as originally. The only possible
  exception requires both a zero level of $S$
  there and $w=v$ on an initial interval.
  In fact the signs on the two outer faces of
  the pin triangle are both reversed, leaving
  odd degree. The estimate of the two individual
  changes of $S$ works for either order. This
  time it is $Y(t)-Y(t_0)$ that has size at
  least a positive multiple of $|w|+v$, and
  the two-tangent proof gives $w/v\to H/K_0$
  with a plus sign. Finiteness and the final
  exclusion work as before, except that the
  line of slope $+1$ in the parallel case can
  occur only for the stated exceptional germ.

#### A pin with arbitrarily many returns

Both versions, including the closed lower
endpoint for $w<0$, also exclude a pin along
which $w$ has the required strict sign and
$v$ takes both zero and nonzero values
arbitrarily early. Here there is no exception
in the version with $w>0$. No sign consistency
of $v$ is needed.

Use the **full square** in $s,t$. At any fixed
off-axis pin the degree is still odd. For
$v>0$ any root has $t>s$ since $X(t)>X(s)$,
$J_{e+w}(t)=J_{e+w}(s)$ imply $Y(t)>Y(s)$,
and the sign of $S(t)-S(s)$ is then the
strict one in the asserted order. For $v<0$
exchange $s,t$ and reflect. No root uses
an end of the square at an off-axis pin.
Indeed an equality of $J_{e+w}$ at $\alpha$
is excluded by the strict order relative to
that point. At $\beta$ the width margin and
the strict variation of $J_{e+w}$ on the
plateau suffice.

Choose an arbitrarily early last pin at the
first attainment of a positive local maximum
of $|v|$, by maximizing up to a return to zero.
Test on the pin interval from its start to
this mark, with signs positive on that face
and negative on the rest of the boundary.
The positive face has odd degree by the
preceding paragraph. Extend the last pin
slightly as in (61) to ensure the through
rule there. Every negative witness has
$v=0$, hence $s=t$. At the possible closed
lower endpoint of the $C$ interval this
requires the initial pin.

On a single assignment from a negative
witness the pin cannot move off-axis. At its
start a support would carry infinitely many
returns to the line as well as points off it,
impossible for a line or hyperbola. Otherwise
$s=t$ is at an endpoint of the square.
If $C$ moves it moves vertically and $B$
is horizontal, forcing constancy of $J_{e+w}$
for a moving reflected slot at this end, on
the level of the initial position of the
motion. This contradicts the strict inequalities
there. If $C$ is fixed both reflected slots
must move, sharing a folded time side. As
in the proof of (69) the only possibility
with $B$ off-axis is a complementary zero
level on $B,C$ with horizontal $B$ motion.
The center must then be $(0,e+w)$ at the
witness, giving the same contradiction.

Consequently a network must have common
angle zero in the limit. On the attachment
from the last pin to alignment the $B$ slot
moves, and at the mark its support must be
nonlinear with a vertical tangent. A line
through this local extremum is impossible
by first attainment. Thus $A,P$ are the
aligned zero pair. At alignment their
positions have the same height, and this
is the center height $Y_*$ of the conic
carrying $B,C$. On a level of
$(x-x_*)^2-(y-Y_*)^2$ a vertical tangent
requires $y=Y_*$. But the pin ordinates are
strictly below all the reflected heights.
This proves the exclusion. $\square$

### An inner end against an outer end with returns

We give an extension of
[R §80](endpoints.md#80-an-inner-departure-against-an-outer-departure).
Use the two reflected pairs
$$
                  (\pm X,-Y),\qquad(V,\pm Z)
$$
starting at widths $a,b>0$ respectively,
$Y=V=0$ at the starts. Assume on short
initial intervals
$$
 \begin{gathered}
 Y>0,\qquad V\ge0,\qquad
     V>0\ \text{arbitrarily early},\\
      F=X^2-(b-Y)^2\ \text{nonincreasing},\qquad
      G=Z^2-(a_*+V)^2\ \text{nondecreasing},
                            \qquad a_*\ge a.                   \tag{70}
 \end{gathered}
$$
The strict inequality for $Y$ applies off
its start. At $(0,b)$ assume a preceding
vertical interval on the walk, toward smaller
widths.

**Proposition.** $F$ is constant initially.
Independent coordinate reflections are
permitted. In particular $V$ can have
arbitrarily many zeros or entire intervals on
its starting line. The inequality $a_*\ge a$
permits use of the first contact with a row
even if a later one supplies the control $G$.

When $V$ is strictly positive off its start
this follows from R §80. The comparison of
$G$ there is used only where $V>V'$ at two
ordered times. There it implies the comparison
with $a$ in place of $a_*$ by adding
$2(a_*-a)(V-V')$. We give the proof for the
case of arbitrarily early returns.

#### A record face on the full square

Write $s,s'$ for the two parameters in the
first passage and $t,t'$ in the second, using
primes for the respective evaluations. Put
$$
    A=(-X,-Y),\qquad P=(X',-Y'),\qquad
    B=(V,-Z),\qquad C=(V',Z').
$$
Continue $C$ on its preceding vertical with
$V'=0,\ Z'=b+t'$ for $-D\le t'\le0$.
Take $D$ small for purity on the punctured
interval and the other windows small compared
with $D$. The residuals are
$$
 \begin{aligned}
 L_1&=X'-X-V-V',\\
 L_2&=Z-Z'-Y-Y',\\
 L_3&=(X+X')(V-V')-(Z+Z')(Y-Y').
 \end{aligned}                                                \tag{71}
$$
The angle of $AP$ is within $(-\pi/4,\pi/4)$
and both lengths have positive lower bounds.

Suppose $F$ drops arbitrarily early. On a
short initial interval choose $S>0$ minimizing
$F+\eta Y$, with $\eta>0$ so small that
the minimum is strictly below $F(0)$.
Thus $X(S)<a$. Take
$$
  0\le s,s'\le S,\qquad
             0\le t\le T,\qquad -D\le t'\le t .
$$
Here $T$ is an arbitrarily early strict first
record of $V$ that is a local maximum. Obtain
it by using a maximum up to a return to zero.
Choose it so early that
$$
     2\max V<a-X(S),\qquad
     0\le Z-b<\min(Y(S),\eta/2)
$$
on $[0,T]$. In fact $Z>b$ at every $t>0$.
A return to $(0,b)$ would be on a constant
level of $G$ throughout an initial interval,
contrary to injectivity there.

Every root with $V+V'>0$ has $s>s'$.
Otherwise (70) gives
$$
      (X+X')(V+V')\le (2b-Y-Y')(Y-Y') .
$$
This forces $Y>Y'$ and is impossible by
$L_3=0$ and $Z+Z'=2Z-Y-Y'>2b-Y-Y'$.
Every root with $V+V'=0$ has $s=s'$ by the
same injectivity argument for $F$.

The only boundary roots with $V+V'>0$ are
at $t=T$. To check this use the following
strict signs when $L_1=L_2=0$ and $V+V'>0$.

* At $s'=0$ one has $Y>0$ and $L_3<0$.
  Indeed if $V>V'$ use
  $$
      L_3=-(G-G')-2(a_*-a+V+V')(V-V')<0 ,
  $$
  with $G$ continued on the preceding vertical.
  Otherwise the sign is immediate.
* At $s=S$ one has $t'<0$, hence $V'=0$
  and $L_3>0$. For $Y>Y'$ use
  $$
       L_3=F'-F-2(Z-b)(Y-Y')>0
  $$
  by minimality and the choice of $T$.
  Otherwise again the sign is immediate.

At $t'=-D$ one has $L_2>0$. At $t'=t$
one has $L_2<0$ if $L_1=0$ and $V+V'>0$.
At $t=0$ both abscissas vanish. This proves
the boundary assertion.

On the face $t=T$ all roots have strictly
positive angle since $V>V'$ by first
attainment. They give odd degree. Indeed
restrict first to the triangle $s'\le s$,
since no root is lost and $V>0$. Interpolate
$L_3$ to $s+s'-S$ by the two end signs
above. On the diagonal $L_1<0$, and the
two $t'$ faces are clear by $L_2$ when
$L_1=0$. On $s+s'=S$ interpolate $L_2$ to
an affine decreasing function of $t'$ with
an interior zero. At $s=S,s'=0$ we have
$L_1>0$, so this gives the stated degree.

Give positive sign to this record face,
negative elsewhere. As before use the through
rule at the record face by a short extension.
Take the resulting link between the two
signs. At the negative witness the angle
is zero. We have one of
$$
       t=0,\qquad t=t',\qquad s=s'=S .                       \tag{72}
$$
Indeed $t'=-D$ is clear, and $s=s'=0$
gives $Z=Z'$, hence $t=t'$ since $V=V'=0$
and the $G$ passage is injective. In the last
alternative of (72), $t'<0$ and $C$ is in
a pure vertical interior.

#### The conic at the record

On a single assignment from the record to
a negative witness the $B$ position moves.
Its support through the record must be a
nonlinear conic with a vertical tangent at a
rightmost point. A vertical line through that
time is impossible by first attainment.
Write $v=V(T)>0,z=Z(T)$ and use coordinates
$\xi=x-v,\ \eta=y+z$. Its equation is
$$
       \eta^2-\xi^2+2\mu\xi\eta+2D_0\xi=0,\qquad D_0>0 .
$$

At the negative witness the two points $B,C$
on this conic are distinct on $x=0$. Both
have $\eta>0$. For $B$ this follows from
$Z(t)<z$ by (70), using $V(t)=0<v$.
For $C$ it is immediate. But the product
of the two roots in $\eta$ at $\xi=-v$ is
$-v^2-2D_0v<0$, impossible.

In a network with limiting common angle
$\phi\le0$ use the attachment from the record
to alignment. Again $B$ moves, since the
whole record face has strict positive angle.
The same vertical tangent forces the same
nonlinear form. The center of this conic then
lies at an aligned $A$ or $P$ position, so
is bounded. Also $\mu$ stays bounded since its
principal directions are at $\phi$ and
$\phi+\pi/2$, with $|\phi|$ uniformly small
by the windows. Thus $D_0$ stays bounded.
But at the record $C$ has $|\xi|\le v$ and
$\eta$ uniformly near $2b$. As $T$ tends
to zero this contradicts the equation.
This rules out that alternative on a sequence
of shrinking records.

#### An attachment from a zero

For $\phi>0$ use the attachment from the
negative witness. Its $B$ slot moves because
$V>V'$ at alignment. A pure vertical
interior of $C$ is impossible at the witness
by the pure-slot rule following (39), since
the lines in the assignment are all oblique.
Thus $t=0$ or $t=t'$ there.

If $B,C$ are the zero pair and $C$ lies
on the line at $\phi$, the origin at the
intersection with the perpendicular through
$B$ has negative abscissa, impossible at
alignment. Otherwise $B$ must reach this
intersection along the line at $\phi$, at
strictly positive abscissa and **smaller**
$Z$. By (70) its time strictly decreases.
This excludes $t=0$. If $t=t'$ initially
then the time of $C$ decreases too, since
$t'\le t$. The folded projections would overlap
nontrivially. Reflection across the horizontal
would have to interchange perpendicular lines,
which requires angles $\pm\pi/4$.

If $A,P$ are the zero pair, write
$X=l,Y=u$ at the witness, where $s=s'$.
As in the proof at (65), if $P$ is on the
perpendicular it must reach
$$
                (l\cos(2\phi),-u+l\sin(2\phi))
$$
at alignment. Its value of $F$ strictly
decreases, so $s'$ increases. But $s>s'$
at alignment, forcing an overlap. If $A$
is on the perpendicular its position at
alignment is
$$
                (-l\cos(2\phi),-u-l\sin(2\phi)).
$$
Its value of $F$ increases by
$2l\sin(2\phi)(b-u-l\sin(2\phi))>0$, since
all $Y$ values are below $b$. Thus $s$
decreases and forces $s'$ to decrease too.
Either overlap is impossible as before.
This proves (70)'s initial constancy
assertion. $\square$

### A chain of turns between different centers

These local tests give a restriction on a
whole chain of axis changes. We first specify
the class of changes and the order hypotheses,
since a turn at two simultaneous lower ends
is different from an inner or outer end.

Take an aligned motion along a line between
two distinct centers. Use positive half-lengths
and the actual indicated visits and cyclic order
on the walk. The two supported positions stay
on two fixed maximal straight traversals. The
other positions travel on a matched reflected
pair. At either center require the supported
positions to be able to leave their line **as
a reflected pair on the perpendicular axis**,
with a common interval of positive length in
the widths on the straight sides.

Call the end **inner** if this common interval
goes to larger widths from the departure, and
**outer** if it goes to smaller widths. In
a chain use the same traversals and continuations
at the common turn, allowing the two widths
to change independently at the center. Thus,
for example, the incoming reflected match
joins the very two horizontal intervals used
by the next horizontal motion. We take each
match up to the first point on the relevant
paired straight portion, so nonzero transverse
displacements occur arbitrarily near the join.
It need not be the first time on that row.

By [O §64](switches.md#64-reading-a-change-of-axis-at-a-contact)
the two centers must be one inner and one
outer. Read such a motion in either direction,
and normalize it going from inner to outer,
with center ordinates $0,d$, $d>0$. The
maximal vertical intervals at $B,C$ must be
$$
            [-m,-b],\quad [b,m+2d],\qquad 0<b<m.              \tag{73}
$$
Indeed the two inner endpoints are opposite
about zero, and the two outer endpoints are
opposite about $d$. On the reflected motion
$(\pm X,Y)$ write
$$
 \begin{split}
 S&=\max(J_{-m},J_{m+2d}),\quad
 T=\min(J_{-b},J_b),\qquad J_e=X^2-(Y-e)^2,\\
 l&=(b-m)/2,\qquad h=d+(m-b)/2,\qquad l\le Y\le h .
 \end{split}
$$
At $Y=d$ the value of $S$ is
$X^2-(m+d)^2$ and at $Y=0$ the value of $T$
is $X^2-b^2$.

We will use the following orders on each
such passage, including short paired straight
continuations at the ends. On these continuations
keep the same cyclic positions by varying only
the straight width.

* $S$ has no peak above two lower values.
  It is monotone on each interval avoiding
  $Y=d$.
* $T$ is monotone on each interval avoiding
  $Y=0$ and the two extremes $l,h$. On an
  interval avoiding zero it has no peak above
  lower values, and a valley between higher
  values requires a nontrivial minimum
  interval with one end at $l$ or $h$.

These suffice also for local Lipschitz
parametrization away from the changes of
anchor and an extreme. When a strict gain
of a monotone $S$ is used to choose the left
cuts of (68) before a constant interval,
only such a parameter at some places of gain
is needed. For completeness, below $d$ near
a point at $Y=0$ or $Y=l$, on each side of
the exceptional height the two active controls
determine $X,Y$ by Lipschitz formulas, and
the orders give a parametrization by the sum
of their variations. If an interval of gain
contains no subinterval of gain avoiding the
exceptional height, then on every complementary
gap of that height $S$ is constant. A gap with
both ends there would repeat a position on the
constant level, impossible. Hence some gain
is on a horizontal traversal itself. The same
argument works for $T$ with a change of $S$.

In particular these orders hold if the entire
motion avoids $l,h$. Use the two-anchor
argument of R §1. Here are details for applying
it with positive widths instead of collisions
at the ends. M gives local bounded variation
of $Y$ except at finitely many heights from
the two active anchors, as in R. Use the
broken vertical[†](#ref-broken-vertical)
and horizontal[†](#ref-horizontal-reversal)
tests. For the exceptional conic in the former
test use §5 of the conic test with the variation
above. In fact in the case of a horizontal
ray toward the other reflected position its
maximal straight traversal must stop strictly
before that position. Otherwise it would share
the terminal ray with the reflected copy,
and both reflected times would be on a
single horizontal traversal. Between them on
it would be one of the vertical positions by
cyclic order, impossible at positive lengths.
This supplies the required stopping condition
and the reflected ray in the line case is
present. Thus the monotonicities hold across
all the interior heights under consideration.

On open ranges the no-peak assertion for $S$
now follows as in R since $T-S$ has its
strict maximum at $Y=d$. The stated orders
also allow extreme contacts wherever the
earlier reduction following (15) and (18)
gives them. We retain the hypotheses explicitly
for purely geometric continuations.

**Turn theorem.** Take three consecutive
motions of this kind. At the two intervening
turns, both horizontal and vertical pairs have
the indicated common straight intervals.
Then the **inner** end of the middle motion
cannot meet the **outer** end of its neighbor.

In fact we prove a slightly more local statement.
Read the middle motion as in (73). Assume that
the horizontal at zero uses widths immediately
**smaller** than the incoming reflected width
$r$. At $d$, if the horizontal uses widths
immediately larger than the final reflected
width $a_*$, require that its reflected
continuation goes on to another outer center
as in (73), with the same order hypotheses
after exchange of coordinates. Require in
this latter case that the perpendicular
departure of the two vertical slots at $d$
has one weak sign in abscissa near its start.
Then the configuration is impossible.

The sign requirement is automatic for the
three motions in the theorem. Indeed at zero
the far vertical position is $(0,-m)$ with
opposite ordinate $m$ strictly interior.
The analogous far horizontal position from
the other motion through zero has its opposite
strictly interior too, by (73) with the
coordinates exchanged and possibly reversed.
The two maximal traversals on each line are
disjoint in position. Use the sign result at
(66) on the two far ends. It controls the
abscissa of the departure at $-m$, which is
the same as at $m+2d$. This is where the
preceding motion in the chain is used.

#### Orders up to the next row

On the preceding horizontal at zero $S$
strictly increases toward the joint. Hence
it is nondecreasing along the middle passage
by the no-peak assertion. Since $T-S$ is
strictly larger at $d$ than at zero, $T$
gains strictly overall from the last zero of
$Y$ to the end at $d$. There cannot be a
strict drop on the continuation into the next
horizontal, since that would give a peak of $T$
away from zero. Thus the horizontal at $d$
must use **larger** widths from its starting
width $a_*$.

Set $B_*=m+d$. Use coordinates relative
to $(0,d)$ for the next horizontal motion,
reflecting the abscissa if necessary to put
its other center at $d'>0$. Its positions
are $(v,\pm Z)$ with $Z(0)=B_*$.
Its supporting intervals are
$$
          [-n,-a_*],\quad [a_*,n+2d'],\qquad n>a_* .
$$
Write $S',T'$ for its two controls (primes
denote the next motion here). Now $S'$ too
is nondecreasing, since the preceding straight
widths in the vertical were smaller than $B_*$.
We claim that initially
$$
                 G=T'=Z^2-(a_*+|v|)^2
                         \quad\text{is nondecreasing}.         \tag{74}
$$

Locally each component off $v=0$ has monotone
$G$. On the zeros $G$ has the order of $S'$.
On any sufficiently early gap between zeros
$G$ is therefore nondecreasing. If the zeros
accumulate at the start this already proves
(74) by ending the initial window at one
such zero. If $v>0$ immediately, use
$T'-S'$ strictly increasing in $v$ near zero
on that side. This leaves a strictly negative
initial excursion.

It must return to zero since the next center
is at $d'>0$. Thus its end value of $G$ is
at least its starting value. If $G$ drops
below that value near the start it must have
a minimum interval touching
$v=-(n-a_*)/2$. On that interval $z=-v$
strictly increases. Indeed $S'$ has the order
of $z$ there, since
$$
             S'-G=2(n+a_*)z-(n^2-a_*^2) .
$$
Constancy of both on an interval is impossible.
Thus the contact with the extreme is at the
**end** of this minimum interval. Up to the
interval $G$ is nonincreasing by absence of
a peak. Apply the second variation of (67)
at the start of the minimum, using $z$ as
height and $e=-a_*$. The opposite horizontal
output is strictly interior there.

Here is the pin. Use the reflected passage
of the middle motion just before it reaches
the horizontal traversal at $d$. In the
coordinates for $z$, the displacement from
the anchor in the axial coordinate is
$w=a_*-X$. The transverse coordinate, up
to sign, is $Y-d$. We have
$$
 X^2-(B_*-|Y-d|)^2
          \ \le\ a_*^2-B_*^2
$$
near this end by the order of $S$. Thus
$w>0$ at all earlier nearby times. Equality
in width could only occur at another
identical position, and between the two
times $S$ would be constant on a single
graph of width over height, precluding a
return. If the transverse coordinate has
arbitrarily early zeros use the pin-with-returns
version. Otherwise the only exception requires
$G=0$ on its minimum interval and $w=|Y-d|$
on the initial pin germ. But the first requires
$B_*>a_*$ since $G$ dropped strictly, whereas
the latter requires $B_*\le a_*$ by the
displayed inequality. This proves (74).

#### At the first visit to the row

Let $a$ be the reflected width the **first**
time $Y=d$ on the middle passage. By the
order of $S$ we have $a\le a_*$. Approach
this visit from below and apply (70) in
reverse order on that portion, with first
displacement $d-Y>0$ and $b$ of (70) equal
to $B_*$. For the second displacement take
$|v|$ on the next motion, using the one-sign
condition near its start and (74). The
preceding vertical at the upper slot is
present. The first control in (70) is exactly
$S$ on this portion. Therefore $S$ is
constant on a nontrivial interval up to
the first attainment. Height increases
there by injectivity on the level.

This is impossible by (67). Indeed use
$e=-m$ on the middle passage, starting on
the short preceding horizontal. We have
$$
           b\le 2Y+m<m+2d
$$
up to but excluding the first attainment,
so the possible lower endpoint is covered
by the first variation. There is a strict
gain of $S$ on the preceding horizontal.
The pin at $-m$ is the **lower** of the two
vertical positions departing into the next
motion, with $w=B_*-Z<0$ by (74). Strictness
at a zero of $v$ follows also by injectivity
on a constant level of $G$. The case with
returns is covered by the full square after
(69). This proves the turn theorem. $\square$

#### A strict order along the chain

Suppose a motion as in (73) has paired
horizontal widths toward **smaller** values
at its outer end. Then
$$
      T(d)\le T(0),\qquad
      (X(0)^2-b^2)-(X(d)^2-(m+d)^2)
               \ \ge\ (m+d)^2-(b+d)^2>0 .                    \tag{75}
$$
Here and below the arguments $0,d$ mean the
two designated end times, even with repeated
heights in between. Indeed $T$ drops along
the outgoing horizontal, so it is nonincreasing
all the way from the last zero of $Y$ to the
end by the no-peak property. The difference
$T-S$ takes its strict maximum in height at
$d$. Since $Y\ne d$ arbitrarily close on
arrival, $S$ is strictly larger than its
terminal value at such times. Thus $S$ is
nonincreasing up to the terminal time, again
by absence of a peak. In particular its value
at the last zero is no larger than at the first,
which gives the same comparison for $T$ at
these two zeros. This proves the first
inequality. Substituting $T(d)=X(d)^2-(b+d)^2$
gives the second.

Take a finite chain under the turn theorem,
and omit the first and last motions. At any
remaining joint, mixed ends are impossible
by applying the theorem with the motion on
the inner side as the middle one, reversing
the order if needed. Thus all these joints
alternate between **both inner and both
outer**. At each such joint take the two
half-lengths $h_H,k_V$ at their respective
departures, and write
$$
                         L=h_H^2-k_V^2 .
$$
Then $L$ is strictly monotone along the list
of those joints. In fact in the direction
from inner to outer it drops across a vertical
motion by (75) and rises across a horizontal
one by the exchanged inequality. The type of
motion and the order of its ends both alternate.
This also forbids any closed chain of this
kind, even with arbitrary repeated visits
to the rows along the individual motions.

### How close the supporting intervals can come to a collision

Here is a restriction on the **end** of a
chain. It uses a test at a pair of positions
which need not be the positions at the turn.
In particular it applies if the two long
positions could otherwise be brought together
at the collision by straight interpolation.

#### A horizontal departure tested against both sides of a line

Take $r,s>0$. Assume the following.

* There is a horizontal traversal with
  $(-r,0)$ interior, stopping strictly short
  of $(r,0)$. At $(r,0)$ there is a horizontal
  time side and on the other side positions
  off the horizontal arbitrarily near.
* There is a vertical traversal with
  $(0,-s)$ interior. At $(0,s)$ there are
  two passages leaving immediately into the
  two respective strict sides of the vertical.
  No straight side is required for either.

Then the passage at $(0,s)$ leaving to the
left starts **horizontally**. The departure
at $(r,0)$ starts with $y>0$ on
$$
                 x^2-(y-s)^2=r^2-s^2 .                       \tag{76}
$$
Moreover $r\ge s$. If $r>s$, the maximal
vertical traversal through $(0,-s)$ reaches
$(0,s)$, and the conic (76) starting at
$(r,0)$ is traversed at least to $(r,2s)$.

In fact use (66), with $P=(x,y)$ at the
horizontal end and $C=(v,z)$ at the other
position. If $y<0$ arbitrarily early use
the passage with $v>0$. The proof of (66)
applies unchanged. To check the hypotheses,
the starting ordinate $b_0$ of $C$ in that
proof is $s$. If $B$ moves, the conic test
uses the sign $u=y<0$, which has no extra
conditions. If $A$ moves, the vertical
departure of $P$ continues back to its start
by injectivity as there, so the other side
at $P$ and the stopping of the horizontal
give exactly the variation used there. Neither
argument requires stopping of the vertical
or a preceding side at $C$.

There must therefore be $y>0$ arbitrarily
early. This time use $v<0$. The same pin
intervals with both strict signs reversed
give a single assignment up to the initial
end of each short positive component of $y$.
Indeed the two scalar signs still bracket,
and the angle at the pin now tends to zero
from the positive side. If $A$ moves, $P$
is vertical and $C$ starts on the exceptional
conic with $u=v<0$. This is again excluded
without any stopping condition.

Thus $B$ moves, $C$ runs horizontally, and
$P$ lies on (76) with $r$ replaced by the
abscissa at the start of the positive component.
This component cannot end again at height
zero in the short window. It stays on the one
support up to every inner time, the abscissa
would return to the same positive value, and
a traversal on the support is injective.
This proves immediate departure and (76).

Apply the conic test in exchanged coordinates,
with its $r,h$ equal to $s,r$ here, and $u=y>0$.
Its case $r_{\rm test}>h_{\rm test}$ requires
no stopping condition on the straight
continuation, since that conic portion ends
before it can reach the given through position.
Thus $s>r$ is impossible. For $s<r$ the variation
at (66) rules out stopping the vertical strictly
before $(0,s)$. Also the conic itself must reach
$y=2s$. Otherwise use its maximal traversal in
the proof of that test. Through its finite
positive end, $0<y<2s$ and
$$
           0<x=\sqrt{r^2-2sy+y^2}<r,\qquad y<x+r
$$
hold off its start. These supply all the strict
margins for the box and exit argument of
the conic test[†](#ref-conic-reversal)
§§2–4, with no artificial face. This proves
the assertion. In the case $r=s$ the same
argument on the line requires travel at least
to $(0,s)$.

#### A terminal vertical followed by a horizontal change of center

Put the switch at zero. From here one motion
is a match $(\pm X,Y)$ from $(\pm a,0)$ to a
collision at $(0,s)$, with $X>0$ until then.
Take $s>0$ by reflection. The vertical intervals
are
$$
              I=[-b,i],\qquad J=[j,b],\qquad
              -b<i\le s\le j<b,\quad b>s.
$$
These are maximal straight traversals in time.
This is an outer end in the terminology of (73).
The other motion uses a matched pair $(v,\pm Z)$
from $(0,\pm b)$, and is a horizontal change
between two distinct centers as in (73), with
the orders there. At the common turn use the
same four traversals, with nonzero transverse
displacements arbitrarily near on each outgoing
pair as before. On the motion to the collision,
including the preceding paired horizontal, we
need just the no-peak assertion for
$$
                    S=X^2-(b-|Y|)^2
$$
in the sense of the turn theorem.

**Proposition.** Necessarily
$$
                             i\le -s .                         \tag{77}
$$
In particular the two vertical intervals miss
the whole open segment of length $2s$ about
the turn. This conclusion uses no assumption
that the ordinate changes monotonically and
no hypothesis on degrees at sections of
the two motions.

Suppose $i>-s$. The horizontal motion has a
far endpoint of the common width range at
which one traversal ends and the other is
interior, as in (73). Reflect horizontally
to place this end at $(r,0)$ with $r>0$.
The opposite horizontal traversal stops
strictly short of it by the separated intervals
of (73). Apply (76), using both incoming
passages at the collision. By their matching
**both** passages start horizontally from
$(0,s)$.

Thus $S$ strictly decreases at the end, and
is nonincreasing on the whole passage by the
no-peak assumption. In particular the preceding
horizontal must use **larger** widths. Also
$$
                    a^2-b^2>-(b-s)^2,\qquad
                    a^2>2bs-s^2>s^2 .
$$
The horizontal motion therefore starts at its
inner end, with $r>a>s$. By (76) the vertical
traversal through $(0,-s)$ reaches $(0,s)$,
giving $i=s$. At $(0,s)$ the walk now uses both
horizontal rays and the downward vertical.
By [J §1](../compact/junctions.md)
the only possible other ray is the upward
vertical and the set is locally confined to
this cross. Thus the upward ray occurs too,
by evenness of the number of used rays.

Apply (74) to the horizontal motion, reflecting
abscissas back if necessary. For clarity, its
proof needs a preceding vertical with smaller
widths, a horizontal inner-to-outer change of
center, and the bound
$$
                 X^2-(b-|Y|)^2\le a^2-b^2
$$
on the reflected pair departing from the
horizontal. These all hold. In checking the
strict pin sign in that proof, equality $X=a$
at a second sufficiently early time would
force $Y=0$ there and a return on the constant
level of $S$, again impossible by injectivity.
Consequently
$$
                  Z^2\ge b^2+2a|v|+v^2
$$
for all sufficiently early times.

Fix such a pin $D=(v,Z)$ with $v\ne0$
arbitrarily small. Put
$$
 \xi=Z-s-\sqrt{(Z-s)^2-v^2}.
$$
This is positive of order $v^2$, whereas
$Z-b$ is at least a positive constant times
$|v|$. Use the opposite pairs
$$
     (0,s+\xi),\ (v,s),\qquad
     D,\ (0,2s+\xi-Z).
$$
They have common midpoint and perpendicular
diagonals by the equation for $\xi$. The
first two positions are on the short punctured
rays at $(0,s)$. The last is strictly below
$2s-b$ and tends there from within $I$. Thus
all three variable positions have genuine
straight crossings by C Theorem 5, including
in the event of a defect at $2s-b$ itself.
Midpoint eliminates the horizontal parameter
and the last ordinate. The remaining equation
has nonzero derivative of absolute value
$2\sqrt{(Z-s)^2-v^2}$ in $\xi$. The two
diagonals are nonzero. This gives genuine
positive area by degree, impossible. $\square$

For a vertical motion starting instead at an
inner end with vertical intervals ending at
$-b$ and starting at $b$, the separation in
(77) already holds by $s\le b$. Indeed $s$
must be below or at the start of the upper
interval, since it cannot be interior there
by S and the collision is bracketed by the
two intervals. Thus the same gap restriction
holds for **either** type of terminal reflected
collision before a horizontal motion of (73).

### A restriction on every additional passage at an end

This test is useful even when neither outgoing
passage has a tangent. It applies at a collision
that still has a vertical supporting interval of
positive length. One end of the allowed range of
lengths is used, with the opposite position
interior on its straight traversal. We do not
require a genuine crossing there.

Translate the collision to zero and write points
as $(x,u)$, with the second coordinate positive
into the two designated passages. Suppose the
walk has the matched passages
$$
       (\pm q(t),v(t)),\quad 0\le t\le t_0,\qquad
       q(0)=v(0)=0,\qquad q,v>0\quad(t>0).
$$
Assume a vertical traversal with $(0,B)$ in its
interior, $B>0$, and a departure of the walk from
$(0,-B)$ into $\sigma x>0$ arbitrarily near,
$\sigma=\pm1$. Write
$$
           L_R(x,u)=u+\frac{u^2-x^2}{2R}.
$$
On the designated passages require
$$
             L_{B-\epsilon}(q(t),v(t))\ge0                     \tag{78}
$$
for some $0<\epsilon<B$. Thus for $R$ sufficiently
near $B$ the inequality for $L_R$ is strict off zero.

**Proposition.** There is no further walk passage
$X=(x,u)$ starting at zero with $u>0$ on a
punctured initial interval there and either of
the following properties throughout that interval.

1. At **every** time of the designated passages
   with $v(t)=u$ one has $|x|<q(t)$.
2. $\sigma x\ge0$, $L_{B-\epsilon}(X)\ge0$ and
   $X$ misses the designated passage
   $(\sigma q,v)$.

In both conditions the comparisons can be with
any fixed short initial portions. In particular
in the first condition the width need not be
single valued at a given height.

#### Two analytic germs

We recall a consequence of the three-contact
calculation of [C, Appendix T3](../compact/compact.md).
Two distinct analytic graph germs
$u=g(x),u=h(x)$ for $x>0$ with the same
value, first derivative zero and same **positive**
second derivative at zero cannot both occur in
$K$.

Order them with $g<h$. Write $p=x+a$,
$q=x-b$, $r=x+a-b$. As in T3 solve
$$
   |G(p)-G(r)|=|G(q)-G(r)|,\qquad
   g(p)+g(q)-g(r)=h(x),\qquad G(t)=(t,g(t)).
$$
For clarity, the length equation after taking
out the horizontal factors is $b$ times a
positive analytic factor equal to one at the
origin, minus $a$ times another such factor.
Solve for $b=b(x,a)$, with $b(x,0)=0$ and
$b/a\to1$. The left side of the second equation
minus $g(x)$ is $ab$ times an analytic function
tending to $g''(0)>0$, by a mixed difference.
Since $h(x)-g(x)>0$ is $o(x^2)$, there is a
solution $a>0$, $a=o(x)$ with nonzero derivative
in $a$ after the length elimination. Indeed the
difference is $a^2$ times a positive analytic
factor. The solution depends analytically on $x$
for $x>0$ small. All three abscissas are
asymptotic to $x$, so none is constant on any
open interval.

The three graph positions can therefore be
taken simultaneously on free genuine interiors.
Such intervals are dense by C Theorem 6, and
the inverse images under the three nonconstant
analytic functions are open dense. Pin $(x,h(x))$
and use the three positions on $G$. The horizontal
midpoint equation eliminates $r$, and the other
two equations are regular as just shown. This
gives positive area by degree, a contradiction.

#### The comparison with the departing end

Use a short interval of the departure
$D=(d,-R)$ from a last zero of $d$ up to a
strictly signed value, keeping $R$ in the
specified neighborhood of $B$. Take $F$ on
the vertical through $(0,B)$ with slack for
all opposite outputs. Use the opposite pairs
$X,Y$ and $D,F$, with $Y=(\sigma q,v)$.
After midpoint the equations read
$$
     F=(0,u+v+R),\qquad d=x+\sigma q,\qquad
                  L_R(Y)=L_R(X).                             \tag{79}
$$
Shorten the designated passage first so that
$q$ stays well below the absolute terminal
abscissa of $D$. Next take the pins $X$
sufficiently small. In either case of the
proposition $L_R(X)>0$, in case 1 by using
a designated point of the same height.
Thus the last equation has opposite strict
end signs in $Y$, uniformly in $R$ for each
compact punctured pin interval.

In case 1 restrict to $q>|x|$. On its boundary
$q=|x|$ the last difference $L_R(Y)-L_R(X)$
has the sign of $v-u$, strictly by hypothesis.
Interpolate it to $v-u$, without any boundary
zeros. Indeed on the restriction the second
equation has strict opposite end signs on
$D$, and the vertical output has slack.
Every solution of $v=u$ is inside the
restriction so we may now drop it. Eliminating
the scalar and the two midpoint coordinates
by their end signs gives odd degree. In
case 2 use the same homotopy on the whole
interval. The only possible zero of
$x+\sigma q$ on it would require $x=q=0$,
precluded on scalar roots since $t=0$.
Both short positions are distinct on the
original roots in either test. These
clearances hold on the approximations
for each fixed compact punctured pin interval.

Take such intervals from successively earlier
pins to one fixed pin. At the former end,
$Y\to0$ uniformly on the roots, by (78) and
(79). Hence $d\to0$. On any compact punctured
interval $|d|$ is bounded below on roots.
In particular the direction of $DF$ tends
to vertical at the small end, and stays
strictly off vertical on every compact
punctured interval.

Use W in **all four slots**. By N §§1–2 take
connected positive families spanning these
pin intervals, with mesh errors tending to
zero sufficiently fast after each choice.
There are subfamilies on a single assignment
whose limits still reach from pin zero to
a fixed positive pin. Indeed this is immediate
for principal families. For networks pass
to a limiting common direction. If vertical,
restrict first to closed pin intervals away
from zero, letting the lower ends decrease
sufficiently slowly. Otherwise restrict to
a short fixed initial window in which the
directions on roots stay away from the limiting
one. In either case N §1 gives connected
crossings and N §3 puts each such crossing
on one assignment.

By N §2 the assignment stabilizes. Both short
slots move, since both are zero at one witness
and nonzero at the other. Their time projections
contain initial intervals. Distinct parallels
cannot both pass through zero. On a single
nonlinear conic both arcs would have to leave
zero in opposite directions by the disjointness
assumptions. Its tangent would be horizontal
since both heights are positive. Its curvature
is nonzero, so the graph has positive second
derivative. Reflecting the designated germ
to the side of $X$ gives precisely the two
analytic germs just excluded. They are distinct
by the strict inequality of case 1, and the
opposite sides are already impossible in case 2.

This leaves perpendicular lines. In case 2 both
directions are in one quadrant, with heights
strictly positive, so cannot be perpendicular.
In case 1 the ray of $X$ is strictly inside the
open sector of the two reflected rays, by
comparing at equal height. By the sector
restriction it would have to bisect them.
The bisector is not perpendicular to either.
This proves the proposition. $\square$

If it is instead $(0,-B)$ that is interior and
the departure is at $(0,B)$, **both exclusions
hold without the $L$ inequalities**. Use
$L_{-R}(x,u)=u+(x^2-u^2)/(2R)$ for $R$ near
$B$. It is strictly positive near zero in the
given open half-plane. The long vertical output
is now $u+v-R$, and on the width boundary the
level difference again has the sign of $v-u$.
These are the only changes in the proof.

### An obstruction to leaving the axis in a component of long pairs

In these same coordinates suppose there is a
passage $Z$ from zero, not hitting zero again,
available with its negative as in (2). Suppose
it reaches a nontrivial vertical interval on
the positive ray, traversing the interval in
either order. Use the portion through an
interior point of that interval. A long-pair
component connecting a total collision to a
positive interval of vertical pairs supplies
just such passages by the argument for (2).
No simplicity of the passages is assumed.

Measure signed angles from the positive vertical
toward the positive horizontal. Use the
continuous lift $\theta$ on $Z$ with zero angle
on the indicated interval. Then
$$
                \sup\theta-\inf\theta\le\pi/2.                 \tag{80}
$$
Indeed use [Matching I](../matching/matching.md)
for the antipodal pair. If the range is wider,
choose a level strictly between its infimum
and its supremum minus $\pi/2$. On the part
below this level and on the part above it
plus $\pi/2$, the angular comparison applies
at each interior time, since the perpendicular
is crossed on the same passage. Take whichever
of these two open parts misses the final
angle. On each of its components one line or
centered rectangular hyperbola carries the
passage by overlap. A radial line cannot reach
the bounding angle. Every other support misses
zero and can meet that bounding ray just once,
whereas the component would have to have two
interior ends on the ray. This proves (80).

**Angle condition.** Use the hypotheses at (78),
including the alternative with the other long
end interior. Suppose $Z$ and the positive
designated passage have limiting directions at
zero, say signed angle $\alpha$ on $Z$ and
angle $\beta$ on the designated passage.
Then
$$
            |\alpha|=\beta,\qquad
            \sup|\theta|\ \ge\ \pi/2-\beta.                   \tag{81}
$$
Thus even if the point-reflected pair starts
in a direction common to one of the two
passages, its angular range before the straight
interval can be constrained. For example if
$\beta<\pi/4$, the angle has to reach at least
$\pi/2-\beta$ in absolute value, strictly
beyond the limiting directions of both passages.

#### A short-pair test on part of a matched passage

Here are details of the use of Matching II and X.
Work in quadrant coordinates with angles from
$0$ to $\pi/2$. Let two short walk passages from
zero have limiting angles $a\ge b$ there. Put
$\phi=(a+b)/2$. Require that

* either $a>b$ and both punctured passages stay
  in the closed quadrant, or the part of the
  long passage used below has both limiting
  unit projections strictly positive with
  uniform margins,
* the short positions stay distinct from each
  other off zero, and neither returns to zero,
* if $a-b=\pi/2$ the two short passages do not
  both start with straight intervals.

It is enough that the two limiting directions
lie in the quadrant in the second alternative,
even if the actual directions stray a little.
The short directions are understood on
sufficiently short tails. Consider a portion
of $Z$ with angles strictly above $\phi$ in
the quadrant, with a position at which
$U=x^k y>0$ in the bisector coordinates of
Matching II, $k=\tan^2((a-b)/2)$. Suppose
this portion runs between levels $U=0$,
allowing zero itself as an endpoint and the
bisector at either end. This is impossible.

Cut the long passage at a small positive
level of $H=U+\delta\ell$ as in Matching II §1.
The linear perturbation can be taken small
enough after the level is chosen, since the
two relevant ends have $U=0$. The cut is
strictly inside the given portion. Hence
the winding disks and the two contacts of
that proof are available using just this
portion and its negative. In the uniform-margin
version one may take the perturbation toward
the bisector, using $\ell=x$ and a sector
containing the long cut strictly within
$|\arg Z-\phi|<\pi/2$. The field $(x,-ky)$
has positive derivative on $\ell$. For $k=0$
use a horizontal translation in that frame.
The test (3) of Matching II §2 has odd
degree with the smaller pin on the arm of
angle $b$. In the margin version all scalar
end signs follow directly from the uniform
projections on the direction of the sum of
the normalized long positions. These long
positions are arbitrarily close to each other
on vector roots by smallness. For $a=b$
the sum of the two short positions points
arbitrarily close to the common direction.

For precision we give the remaining checks
for applying Matching X, since the two shorts
need not come from a matched excursion. Use
the long stage with exact disk contacts,
then send the small pin down towards zero
with finer short stages. On any fixed closed
positive interval of the pin we have
separation of the two short positions by
compactness. As in X a connected family must
run from the fixed larger pin to the smaller
one, to the other short parameter zero, or
to a disk contact. None of the other exits
change. At the larger pin both short positions
stay away from zero. At any of the exits
both tend to zero when the long stage tends
to infinity and the smaller pin tends to zero,
by the disk and projection inequalities on the
walk.

A principal or unmarked family cannot in the
limit go from both short positions zero to
both nonzero. In the tree of Matching VIII §2
this would give two initial straight intervals
parallel or perpendicular, impossible by the
hypotheses, including disjointness if $a=b$.
The same applies on the two perpendicular
lines of a principal assignment. Distinct
parallels miss a common origin, and the two
germs on a smooth branch through zero cannot
both have directions in this quadrant without
repeating an arc.

For the remaining network, its common direction
$e$ is exact after extraction by N §4 and is
above $\phi$ by a fixed margin. In the
closed-quadrant case Matching X §1 applies
verbatim to exclude $e$ on the upper edge
and to obtain comparability of the two short
lengths. In that argument the arm with smaller
limiting angle $b$ cannot be along $e$ or
its perpendicular once $e$ is interior.
With uniform margins the lengths are directly
comparable, taking the short errors small
relative to the smaller pin range. A shrinking
witness has direction tending to $e$ here
too. Otherwise as in X §1 a part off $e$
has two shrinking short positions and
macroscopic variation of the long positions.
It must use a centered long hyperbola and
short lines along $e$ and its perpendicular.
The smaller angle $b$ is strictly below
$e$ even for $a=b$, and is not perpendicular
by the margins. This also excludes the exit
at the zero value of the other short parameter.

Finally (16) of Matching holds by the same
angular slack. Two small short vectors
reflected in a line through zero in direction
$e$ would have angular bisector $e$, impossible
also for $a=b$. Thus the two attachment
exclusions at the exact disk contacts in
X §2 apply without change. They use only
the long passages and their fixed end hits,
comparability and (16). The finite long
gate lines away from zero can be avoided
by decreasing the small pin with the long
stage fixed. Lines through zero are excluded
by (16), leaving an unmarked crossing to
arbitrarily small pins, already excluded.
This proves the short-pair test.

#### Proof of the angle condition

Reflect so that $\alpha\ge0$. If $\alpha<\beta$
the first case of (78) applies, since the
ratios of width to height are strictly
separated on sufficiently short intervals.
This includes the infinite ratio on the
designated side.

If $\alpha>\beta$ take as short arms $Z$
itself near zero and the positive designated
passage. Their limiting directions are
distinct, and a right angle between them
would require $\beta=0$, where the designated
passage cannot start straight by $q>0$.
Both lie in the quadrant $[0,\pi/2]$ by
(80) and the strict sign on the designated
passage. Cut $Z$ from zero up to the first
time its angle drops to $(\alpha+\beta)/2$.
The short-pair test contradicts this, proving
$\alpha=\beta$.

If the angular range fails the second bound
in (81), take as short arms the two designated
passages. Here $\beta<\pi/4$ since $\alpha=\beta$.
If $Z$ is entirely vertical, it already violates
the first case of (78). Otherwise use a
component of nonzero angle, changing the
horizontal sign to make the angle positive.
It ends at the vertical and begins there or
at zero. All long angles on the component
are less than $\pi/2-\beta$ by a fixed margin,
so both limiting projections are positive
with uniform margins. The sector from $-\beta$
to the supremum of these positive angles
fits within a quadrant. The short passages
have no common position off zero by their
opposite abscissas. Thus the same test applies
with bisector the vertical, even if $\beta=0$.
This proves (81). $\square$

### A common tangent when only one short passage has a negative

We can strengthen the angular test in an important
case of equality. Two short passages may have the
same limiting direction and may even have infinitely
many common positions at arbitrarily small scales.
We first record a symmetry of the intervening arcs.

#### Two coincidences and a reflection

Use the conventions and the long marks of
[Matching VIII](../matching/matching.md).
Here $B,C$ denote the two short slots and
$Z,-Y$ the long slots. Hold the long stages fixed
and send the short stages to infinity. Suppose
the two short walk passages are simple on
disjoint time interiors and contain no straight
intervals. They can share the visit at zero.
Let a link as there contain two short coincidences,
at different positions $m_1,m_2$. Write $B_{12}$
and $C_{12}$ for the images of the two time
intervals between these hits. Then
$$
                  B_{12}\cup C_{12}
          \quad\hbox{is invariant by reflection in } L,         \tag{82}
$$
where $L$ is a long gate line in the direction
of the network.

In fact by Matching VIII §2 we cannot have a
principal or unmarked limit. Pass to networks
retaining their marks. By VIII §3 only one
marked line can occur at late short stages
after extraction. Two distinct ones from the
fixed list would require an interval of length
at least their separation perpendicular to them
in a short projection, impossible. Retain the
limits of the marks, all on the one line $L$
in the sense that they pair the short positions
by reflection in $L$.

Each coincidence is itself a limit of marks
or joins such a limit on a limiting unmarked
part. For the latter assertion take components
up to shrinking neighborhoods of the marked
set at each short stage, using N §1. In the
unmarked case either both short positions stay
fixed or they move on a common nonlinear conic
by VIII §2. Both short projections on this
part contain the arcs from $m_i$ to the
corresponding short positions of the mark,
and these arcs lie on the same branch. Their
sum modulo two, up to endpoints, is the arc
between the reflected positions. Indeed the
two intervals on the branch start at $m_i$.
That arc is symmetric in $L$, since the
conic is invariant in the line of reflection
at alignment by VIII §§2–3. If the reflected
positions coincide the sum is empty.

Between the two chosen marks the two short
arcs themselves correspond by reflection in
$L$. To see this, apply the second consequence
in VIII §3 at the short stages and take a
limit of the paired continua in the short
projections. By simplicity on both passages
the unique intervening subarcs are paired.
Consequently the sum modulo two of the six
arcs just described is invariant, ignoring
finitely many endpoints. On each simple short
passage this sum reduces to its interval
between the two coincidences, by cancellation
even with backtracking in the chosen marks.
The two resulting arcs have totally disconnected
intersection by N §2. Their symmetric difference
still has their union as closure after any finite
deletions. This proves (82).

#### The height theorem

Take two walk passages $B,C$ on disjoint
time interiors, both from zero with common
limiting direction the positive $x$ axis.
Suppose that

* a negative copy of a short initial part
  of $B$ occurs on the walk,
* a $C^1$ function $V$ near zero with
  $V(0)=0$ and $V_x(0)>0$ is nondecreasing
  outwards on $C$ near zero.

Then on **any** passage available together
with its negative, height $y$ is monotone
on each interval in $x>0$ with $y$ of one
strict sign. In particular an arc from zero
in $x>0$ with its negative cannot go strictly
to one side of the $x$ axis and return to it
while still in that open half-plane. We allow
a distinct visit to the common starting position
on each of the short passages.

Suppose the assertion fails. Use the horizontal
box of Matching XI §1, reversing the height sign
if necessary. In this proof the normalized long
passages are in $x,y>0$ and $B,C$ are shortened
so all their nonzero positions have
directions arbitrarily close to horizontal.
With the long positions chosen there we have
$$
       Z-Y=B+C,\qquad (Z+Y)\cdot(B-C)=0 .
$$
At roots both short sizes are comparable by
the projection margins, and the angle of
$Z+Y$ stays in a compact interval inside
$(0,\pi/2)$. These statements on the walk
apply also with sufficiently late stages as
in XI, using the exact short positions in
the limit. On a fixed small positive pin
face, after choosing the other short range,
the three-test degree is odd. The only
possible exits are the smaller positive
pin face and short coincidences. The disk
and end protections at the long faces are
as in XI §§1–2.

Here are the reductions from Matching XI used
before the new argument.

* If either arm starts with a straight interval,
  the other misses that punctured interval
  locally by purity and uniqueness. The test
  following (81)'s statement applies in its
  uniform-margin form with common angle zero.
  Indeed the degree and exits in its proof
  need only the two disk contacts with the
  corresponding clearances. They are exactly
  those of XI §1, with the horizontal
  displacement. Equivalently apply the line
  argument of Matching II §3 with that
  displacement.
* If either arm has straight intervals arbitrarily
  early without a straight germ, Matching XI §§2–3
  exclude this box. That proof uses only
  disjoint short time interiors, the common
  direction and absence of straight germs on
  the short arms. The long passages in the
  box are available with both signs, which
  suffices for the 4000 choices there.
* We may therefore take both short arms to
  contain no straight intervals. On $B$ itself
  the same horizontal box in either strict
  height sign is impossible sufficiently near
  zero by XI §1. All four slots then have
  no straight intervals, using the negative
  copy of $B$. The same simple-branch argument
  as above excludes a principal connection from
  two zero positions to two positive times.

Consequently $y$ is monotone on $B$ on a
short initial interval. Indeed an excursion
of nonzero height returning to zero would
give the box in its interior, and an initial
horizontal is impossible. The monotonicity
is strict by absence of straight intervals.
On $C$ the monotonicity of $V$ gives simplicity
too. A return would be on a level throughout,
locally a graph by $V_x>0$, contradicting
absence of repeated arcs. Here shrink the
whole neighborhood so the levels are graphs
over height.

#### Choosing the directions before the short scale

Put $p=(1,0)$ and let $R_\gamma$ denote
linear reflection in the direction $\gamma$.
Use the choices of Matching XI §2 for the
original horizontal box. We may make as
many tests as desired with mutually disjoint
compact sets $E_i$ of possible long mark
directions and with
$$
         |\nabla V(0)\cdot R_\gamma p|\ge 2c,\qquad
         |\sin 2\gamma|\ge 2c
                  \quad(\gamma\in E_i),                       \tag{83}
$$
where $c>0$ is fixed **before** the number of
tests is chosen.

Indeed the contacts stay in a fixed compact
angular interval inside $(0,\pi/2)$. Exclude
also the one possible direction in this interval
violating the first nonvanishing in (83). On
a prescribed ray the heights of nonordinary
positions have nowhere dense closure as in XI §2.
Choose an open interval of disk heights avoiding
this closed set with slack, inside the range
provided by the open odd disk. The contacts
of the two sliding disks are arbitrarily close
in height to the selected horizontal for
sufficiently small radii. Thus all nonordinary
contacts stay a fixed positive angular distance
from the excluded ray, by compactness. The
additional successive exclusions for disjoint
windows in XI §2 can be made inside this interval.
This gives (83).

In each test use the mesh choice there. First
fix the long stages outside the windows about
the nonordinary contacts. Choose outer short
ranges and the larger pin sufficiently small
for all tests. The smaller pin will be chosen
later. Refine the long windows after this pin
is fixed, before sending the short stages to
infinity. The fixed unrefined gates cannot
give marks by XI §2, since the lines through
zero cannot reflect the two short directions
and the other finitely many lines miss the
small midpoints. Marks on the refined portion
have directions in $E_i$, by taking the
closed windows with slack. This applies also
to links reaching short coincidences at this
fixed choice of the two positive pins.

There are uniform separations in size from
the two pin faces. A link from the larger pin
cannot reach coincidences tending to zero as
the smaller pin decreases, and links from
the smaller pin can reach only coincidences
tending to zero. Nor can a link join the two
pin faces for arbitrarily small choices. Indeed
otherwise a sequence would go from both short
positions tending to zero to both bounded
away. Unmarked and principal limits are
excluded as in VIII §2. At fixed long stages
each remaining link uses only one marked line,
as at (82). Even for varying refinements of
the long stages we can take a convergent
subsequence of these lines. If the limit line
misses zero, no sufficiently small pair can
be marked. If it passes through zero, the
same holds on each sufficiently small **closed
punctured** band of short sizes at late steps.
Indeed reflection in the limit direction
cannot preserve the common limiting ray.
The angle windows have fixed margins. In
both cases take connected crossings from one
fixed small size down to arbitrarily small
ones without marks, by decreasing the lower
bound slowly and taking sufficiently late
short stages. This is the same unmarked
contradiction. This argument uses comparability
of the short sizes to keep both slots away
from zero in a punctured band.

#### How much of the second arm can be used

The directions $R_\gamma p$ modulo $\pi$
for the different tests lie in disjoint
compact sets, since $0<\gamma<\pi/2$.
Choose disjoint closed neighborhoods $D_i$
of these sets of unoriented directions.
Shrink the short ranges if necessary so that
on any chord $U_1U_2$ in these directions
in the small neighborhood,
$$
                |V(U_1)-V(U_2)|\ge c |U_1-U_2|.               \tag{84}
$$
Here use (83), taking the neighborhoods small
enough. Keep $M\ge1$ bounding $|\nabla V|$.

On the $V$ levels define a measure $\nu_i$
as follows. Take compact subsets of the
$C$ arc with **all** their chord directions
in $D_i$. Retain a countable union of their
compact $V$ images of maximal Lebesgue measure.
Such a union is obtained by approaching the
supremum and taking the union again. Let
$\nu_i$ be Lebesgue measure restricted to the
result. Thus in every band it counts, up to
a null set, the whole $V$ image of each such
compact subset. Moreover
$$
                           \sum_i \nu_i\le dV .                 \tag{85}
$$
Indeed two such subsets for different tests
meet in at most one point. A level with two
different positions on $C$ is a plateau
level, of which there are at most countably
many. This proves (85) without a length
assumption on $C$.

Let $\mu$ be the pushforward of the height
variation $|dy|$ on $B$ by $V$. For small $s$,
$$
                         \mu([s,2s])=o(s)
$$
by monotonicity of $y$ and the common
direction. In fact $V\sim V_x(0)x$ and
$|y|=o(x)$ on both arcs by hypothesis.

Here is the estimate for a link of test $i$
between two different coincidences. Let $I$
be the full range of $V$ on $B_{12}$. It
contains the range on $C_{12}$ by monotonicity.
Then
$$
       |I|\ \le\ K_0\mu(I)+K_1\nu_i(I),\qquad
                     K_1=M/c .                                \tag{86}
$$
The constant $K_0$ can depend on the final
windows. Importantly $K_1$ is fixed before
the number of tests.

Write $l$ for the range length of $x$ on
$B_{12}$ and $h$ for the range length of $y$.
Then $h\le\mu(I)$. Take first hits of all
levels between an extreme of $x$ and an
opposite extreme, reading from smaller to
larger. The resulting function of $x$ giving
the hit height is monotone, of variation at
most $h$. For any $\eta>0$ we can discard
a set of abscissas of length at most $12h/\eta$
so that the remaining hits form an
$\eta$-Lipschitz graph. Indeed use the
variation measure, including any jumps.
Whenever a difference violates the bound
the centered interval at its first argument
with radius the difference of abscissas has
mass greater than $\eta$ times its radius.
The disjoint interval selection as at
Matching XII (18) gives the estimate, extending
the function constantly outside the interval
and allowing the endpoints to be omitted.

Take $\eta$ so small that the reflection of
any such graph by (82) has all its chords in
$D_i$ and with absolute height component
at least $c$ times chord length. Work with
compact subsets of the remaining hits, losing
arbitrarily little in abscissa measure. The
reflected points lie in $B_{12}$ or $C_{12}$.
The first part costs at most $h/c$ in original
abscissa measure by the height projection.
The second costs at most $\nu_i(I)/c$ by (84)
and its defining property. These estimates use
the Lipschitz inverse on the indicated sets.
Thus
$$
            l\le 12h/\eta+h/c+\nu_i(I)/c .
$$
As $|I|\le M(l+h)$, this proves (86).

#### Separating two sizes

Choose the number of tests much larger than
$K_1$, for instance greater than $1000(1+K_1)$.
After fixing all windows take $K_0$ large enough
also that $K_0>10M/c$. Fix the larger pin in
each box as above. Take $s>0$ small, then
the smaller pin sufficiently small, so contacts
reached from the larger pin have $V>2s$ and
those reached from the smaller one have
$V<s$. This can be arranged for all tests by
the face separation. In choosing $s$ require
also $K_0\mu([s,2s])<s/1000$. By (85)
there is a test $i$ with
$$
          \omega([s,2s])<s/500,\qquad
                  \omega=K_0\mu+K_1\nu_i .
$$

For a positive measure of cuts
$\lambda\in[1.4s,1.6s]$ we have
$$
     \omega([\lambda-r,\lambda+r])\le r/2
                  \qquad(0<r\le0.3s).                         \tag{87}
$$
Indeed discard the centers of violating
intervals by the same disjoint selection,
at cost at most $12\omega([s,2s])$ in length.

For any link comparing distinct coincidences
in this test, the whole symmetric set in (82)
has $V$ oscillation at most a tenth of its
largest $V$ value. This just uses sufficiently
short initial arms. If $x_*$ is its largest
abscissa then the height range is $o(x_*)$
uniformly as the arms shrink. Reflect the
chord between the two extreme abscissas.
By (83) the abscissa range must be $o(x_*)$
as well. Use $V\sim V_x(0)x$ to get the
assertion, shortening before choosing the
pin faces. Thus if $I$ contains a cut in (87)
it lies in a band in (87) of radius at most
$|I|$. Its length cannot vanish, since the
strict height variation between different
times gives $\mu(I)>0$ whereas (87) has
no atom there. Now (86) contradicts (87).

Choose such a cut avoiding also the values
on $B$ of positions on listed lines with
directions in $E_i$. This is possible since
on each such line the level measure of the
$B$ hits in any band is at most $M/c$ times
the $\mu$ measure there. Indeed along the line
height determines the position with inverse
Lipschitz bound $1/c$ by (83), and on $B$
the heights in the band have measure bounded
by $\mu$ of the band. Thus a density point
of these levels cannot satisfy (87). Use the
countable list of lines.

With both long stages fixed, there is a
neighborhood of equality $V=\lambda$ among
the common positions incident to no link
joining two distinct coincidences. Otherwise
pass to limits of their two pairs of times.
For distinct limiting coincidences we retain
(82) in one line on the finite list. The
proof of (86) uses only this invariance, so
again it contradicts (87). For equal limiting
coincidences the two arcs shrink to the one
position by simplicity. This position must
lie on the line, which was excluded at the
cut. The neighborhood may also be taken
disjoint from contacts reached from either
pin face.

Use the two signs on common positions according
to the strict sides of the cut, setting aside
first a clopen neighborhood of equality inside
the protected neighborhood. Such a neighborhood
exists since the common positions are totally
disconnected. Give it either sign. By (86)–(87)
no link joins opposite signs and the pin faces
are compatible by their size separation.
This contradicts the sign rule of Matching
VIII §1 and proves the height theorem. $\square$

### The side and the order at the radial interval

In (81) suppose $\alpha=\beta\in(0,\pi/2)$
after reflection. Suppose further that

* $Z$ starts on a different time side from
  the designated passage of angle $\beta$,
* on that designated passage some $C^1$
  function strictly increasing to first order
  in its limiting direction is nondecreasing
  on a short initial interval. For instance
  one may use any monotone $L_R$ of (78)–(79),
  of either sign of $R$, increasing out of zero.

Then
$$
              \beta>\pi/4,\qquad
             0\le\theta\le\beta,\qquad
             u\sin\beta-x\cos\beta
                \text{ is nondecreasing on } Z=(x,u).         \tag{88}
$$
In particular $Z$ traverses the whole indicated
straight interval **outwards**.

First use the height theorem with the short
$B$ on $Z$ and the short $C$ on the designated
passage. Any component above angle $\beta$
begins and ends with transverse height zero
and stays in the strict positive projection
half-plane, since $\theta\le\pi/2$ by (80).
Thus $\theta\le\beta$. On the initial positive
component of $\theta$ the projection is again
strictly positive. The transverse height
$u\sin\beta-x\cos\beta$ is nonnegative and
nondecreasing from zero there. Indeed on
each component where this height is positive
it is monotone, so it cannot return to zero
after rising from it.

If $\beta<\pi/4$, this first positive component
is excluded by the last test in the proof of
(81) using both designated passages. For
$\beta=\pi/4$ the same proof works unless
$\theta$ actually attains $\beta$ at a
positive time of that component. Indeed
after cutting the long passage at a small
positive level the projections have strict
margins by compactness if there is no such
attainment. At an attainment $Z$ starts along
the ray at angle $\beta$ by the height order.
By purity and the different time sides the
positive designated passage locally stays
strictly off this ray. It must stay strictly
below it in angle by the first case of (78).
Thus the two short designated passages stay
in the closed quadrant $[-\beta,\beta]$,
and cannot start on two straight intervals.
The closed-quadrant test following (81)
rules out the component once more.

#### The opposite side of the vertical

We must account for a right angle at a long
position, now with two short directions making
an **obtuse** angle. Suppose a component has
$\theta<0$. In this argument use angle
$t=-\theta$, positive on the component. Its
two end angles are zero and by (80)
$$
                  0<t\le d=\pi/2-\beta .
$$
As short arms use the designated one of
angle $\beta$ in these coordinates, and the
initial part of $Z$, of limiting angle $-\beta$.
Call these $B$ and $C$ respectively, using $C$
as pin. In particular the directions of $C$
are at least $-\beta$ by the upper bound on
$\theta$. Write $Y',Z'$ for the normalized
long positions on the positive $t$ component.

Use the preceding short-pair test with
$k=\tan^2\beta>1$. We check the changes.
In the bisector coordinates $(l,h)$ the long
test still uses
$$
             U=l^k h,\qquad W=\operatorname{dir}(l,-kh).
$$
Cut the component at a small positive level
of $U+\delta l$, which has positive derivative
along $W$. The two disk contacts exist by
the same winding argument. Indeed follow a
positive $U$ trajectory in the sector
$0\le t\le d$ from an odd point with $U$
above the cut level. It leaves through
the upper edge in one direction and travels
to infinity in the other, missing the radial
closing segments. Take the portion for $Y'$
between the two contacts and that for $Z'$
on the whole cut.

Use the vector interpolation
$$
       Z'-Y'=(1-\lambda)(B+C)+\lambda\epsilon W(Y').
$$
The $B$ unit directions have strictly positive
projection on the long directions with uniform
margins, since $\beta<\pi/2$ and $\beta>d$.
Thus the outer $B$ end is clear for a sufficiently
small pin. At $B=0$ we have
$$
      (Z'+Y')\cdot C
        =2Y'\cdot C+(1-\lambda)|C|^2
                         +\lambda\epsilon W(Y')\cdot C>0.
$$
Indeed the first term is nonnegative by
$t\le d$ and the lower angle bound on $C$.
The angle of $W(Y')$ is between $-\beta$ and
zero, by $\tan^2\beta\tan d=\tan\beta$, giving
a strict positive projection on the short
$C$ direction. At a simultaneous root the
sum direction is arbitrarily close to $W(Y')$.
This follows from equal projection as in
Matching II §2, since the projection of the
unit $B$ direction is bounded below. The
limiting sum cannot cancel for $2\beta<\pi$.
Thus both disk exclusions and the height
increase at the $Z'$ ends hold throughout
the interpolation, giving odd degree.

The continuation with fixed long stages in
Matching X now works as follows. On the walk
a nonzero short pair has both positions
nonzero by the two projection tests just used.
The two disjoint angular windows prevent
short coincidences away from zero. At the
larger pin both positions stay away from
zero. A conic or parallel assignment cannot
connect them to zero, since their directions
are neither equal nor opposite. A tree or
perpendicular assignment cannot do so either,
since the directions are not perpendicular.

The stabilized network direction is strictly
between $0$ and $d$. The lower margin comes
from the cut. On the upper edge $Y',Z'$
would both be on the edge ray. Their difference
would be along that ray and the short positions
would have to be reflections in it. For two
nonzero shorts their bisector is near zero,
not $d$. Here the common projection is positive
by the $B$ margin. As in Matching X §1, a
symbol on the upper edge would therefore require
a principal crossing from positive short sizes
to arbitrarily small ones. At any shrinking
witness off the stabilized direction the same
argument as at (81) forces the short lines of
a centered assignment, impossible since the
angle $-\beta$ is neither the limiting direction
nor its perpendicular. Thus we have comparability
of the two sizes exactly as in X §1. The
remaining proof at (81) uses (16), which holds
by strict separation from the bisector, and
needs no quadrant condition. This excludes the
negative component.

We now have $0\le\theta\le\beta$ throughout.
The projection in direction $\beta$ stays
positive away from zero, so the transverse
height order proved on the initial component
holds on the whole passage. On the vertical
interval it is the order of $u$. This proves
(88). $\square$

### A tilted comparison through arbitrarily many coincidences

Here is a stronger use of the far end in
(78). Only one of the two short passages
needs any order. The other can reverse,
intersect itself, and have arbitrarily many
positions in common with the ordered one.

Put $P=(0,B)$ in the interior of a vertical
traversal, $B>0$. From $(0,-B)$ let the walk
have a departure with positive abscissas
arbitrarily early. Suppose $X=(x,u)$ and
$Y=(q,v)$ are two passages from zero on
different time sides, with $x\ge0$ and
$u,q,v>0$ off their starts. For some fixed
$0<A<B$ and $0<C<B$ require
$$
   \begin{array}{ll}
      L_C\ge0 &\text{on }X,\\
      L_A,\ L_B&\text{nondecreasing on }Y .
   \end{array}                                                 \tag{89}
$$

**Theorem.** This configuration is impossible.

Write $H_R=2R L_R$. The passage $Y$ is
simple since the two ordered coordinates
determine $v,q^2$ and pauses are excluded.
It is rectifiable locally away from zero
by the same coordinates and $q>0$. Also
$H_R$ is **strictly** increasing on $Y$ for
$A<R<B$, being a positive weighted average
of $H_A,H_B$. Use small compact sections
throughout.

The common positions are **countable**.
Indeed at every sufficiently small positive
contact $(x,u)$ there is a midpoint test
along the walk as in
[J §7](../compact/junctions.md#sliding).
Use the given departure to cross abscissa
$2x$, with vertical slack on the traversal
through $P$ to absorb the ordinate error.
The two brackets give odd degree with
uniform separation. Thus the midpoint theorem
applies even if no genuine through crossing
at $P$ is available.

#### Finitely many uncrossed conics

We will use a slight extension of
[R §39](passages.md#39-missing-crossings-at-a-point).
At $P$ only finitely many irreducible
rectangular hyperbolas can have an uncrossed
germ tangent to the horizontal. Here uncrossed
means having $K$ points on the germ arbitrarily
close to $P$ and having no genuine strict
crossing in some sufficiently small punctured
sector about its tangent ray.

By the second-order rule of R §39 we can fix
the nonzero quadratic coefficient $\kappa$,
and take the positive horizontal ray after
reflection. In coordinates based at $P$ the
equation has the form
$$
                  y=\kappa(x^2-y^2)+\lambda xy .
$$
Thus different conics have different cubic
coefficients $\lambda\kappa$. If there were
infinitely many, choose two disjoint closed
bounded intervals $I,J$ each containing three
such coefficients strictly inside. As in R §39,
the three ordered germs on each side give
genuine departures from $P$ confined to
$y=\kappa x^2+c x^3$ with $c$ in the
respective interval. Indeed follow from a
point on the middle germ until the outer
radius or first approach to $P$. The two
flanks forbid an exit at positive distance
from $P$ and the starting points may tend
to $P$.

Use the scaling $(x,y)=(r a,r^2 u)$ and
the test of R §39. Take a pin $(1,p)$ on
the first passage, and $(a,u),(b,v)$ near
abscissas $1,2$ on the second. The vertical
slot is $(0,h)$ on a punctured genuine
interval about $-2\kappa$ in scaled height.
The equations are
$$
 b=a+1,\qquad h=p+u-v,\qquad
 a^2+r^2(u-h)^2=(a-b)^2+r^2(u-v)^2 .
$$
They have odd degree for small $r$ by
first removing the $r^2$ terms, then using
the three scalar brackets as in R §39.
Use sufficiently small fixed abscissa
windows, with $p+u-v$ close to $-2\kappa$.
On actual limiting roots $a=1+O(r^2)$, so
$$
        p-u\in r(I-J)+O(r^2).
$$
The determinant of the vectors to the pin
and to the vertical slot from $(a,u)$ is
therefore nonzero for every sufficiently
small fixed $r$. Genuine positive area is
impossible. This proves the finiteness rule.

#### The forms of a link on an interval without contact

Use the comparison (79) with positive choice
of side, writing $T$ for the vertical slot,
$D=(d,-R)$ for a **genuine** crossing near
$(0,-B)$, taking
$$
        T=(0,u+v+R),\quad d=x+q,\quad
                 L_R(X)=L_R(Y).
$$
A crossing from abscissa zero to some small
positive value is available by the one-sided
ancestor construction of S §2 applied to the
departure. Keep $R$ near $B$ and above
$\max(A,C)$ throughout.
Use W in $X,Y,T$, making the $T$ mesh fine
first. Take a compact pin interval of $X$
missing the $Y$ passage on which the test
has odd degree and face clearance. Shrink
the original windows, before choosing such
pins, so that all chord slopes
$$
                    t=\frac{x+q}{2R+u+v}
$$
are positive and uniformly small. There is a
strictly positive lower bound on $t$ for each compact pin test, and
the short diagonal stays nonzero there.

Take a link across the pins by N §§1–2.
We claim that, on taking limits, we have one
of the following alternatives.

1. $X$ is on a vertical line, on a graph
   $x^2-(u+R_0)^2=\mathrm{constant}$ with
   $R_0$ near $B$, or on a line of slope
   $t$ as above. The last possibility comes
   from a network and both $X,Y$ are on
   that same line.
2. There is one principal assignment with
   $T=P$ throughout.

In the principal case use N §2 and
[R §40](passages.md#40-the-support-of-a-stationary-fourth-position).
If the $T$ support is not the vertical, it
must be stationary at $P$ and its support
there has an uncrossed germ in the sense of
R §39. The proof of R §40 applies verbatim
to these positive compact tests. Its
hypotheses on the slots are the vertical
traversal with purity on its two punctured
sides, three W slots, one genuine slot $D$
and the nonconstant link. With the vertical
support we have either parallels or the
zero pair $T,D$ with horizontal $D$ line,
giving precisely the first two choices in 1.
The two very different diagonal lengths
exclude a fan.

We will use also that if the pin interval
lies on a line of sufficiently small strictly
positive slope $t_0$, alternative 2 is
impossible in small windows. Indeed in
parallels the line at $P$ of that slope
violates the angle rule of R §39. Otherwise
$X,Y$ lie on perpendicular lines, and the
hyperbola of $T$ has axes in those directions.
Their intersection is close to zero since
the short slots are, so the normal at $P$
is uniformly close to vertical as the windows
and slope shrink. It must be exactly vertical
by the angle rule. The finiteness just proved
excludes all sufficiently small strictly
positive $t_0$.

#### A line for every network

We give the network argument since the
ordered quadratics allow the $Y$ height
to reverse arbitrarily often. First any
positive-size limiting connection on an
attached assignment to an exact mark is
impossible. Indeed this is a mixed assignment
aligned at the small positive slope $t$.
The $T$ support cannot be vertical, so use
R §40 again. By the angle rule of R §39
the germ cannot be a line in either of
the aligned directions, by smallness and
strict positivity of $t$. Thus the zero
pair is $X,Y$ and the support through $P$
is a rectangular hyperbola. At the exact
mark one short slot is at the frame origin.
The normal to the hyperbola at $P$ is
parallel to the vector from $P$ to the
**other** short slot. Indeed in the aligned
frame the hyperbola has equation
$\xi^2-\eta^2=\mathrm{constant}$ and $X,Y$
are reflections in the line $PD$. This
normal is arbitrarily close to vertical
in small windows. Thus it must be vertical,
and the same finiteness rule applies since
the principal axes have directions at slope
$t$ and perpendicular to it. By N §3 all
members of the limiting link are limits
of exact marks.

We next show that all $XY$ lines agree.
Use R §42 up through its two-mesh argument,
with the sign of the slope changed. Here
are the details of the conclusion we need.
If the range of $v-tq=u-tx$ varies, in
coordinates at $P$ along the aligned short
direction and the perpendicular toward $D$
there is a whole interval of $r$ with tuples
$$
      X=(-Q,r),\qquad Y=(Q,r),\qquad
      D=(0,2r),\qquad T=(0,0),\qquad Q\ne0 .                  \tag{90}
$$
No uniqueness of $Q$ is asserted. Indeed
interpolate the exact marks by N §3. At
fixed $X,Y$ stages the axes carrying these
slots have only finitely many line coordinates
in G alternative 3. On all intervening levels
a $DT$ axis is needed, and it has a gate in
$T$ since $D$ is genuine. Such gates must
tend to $P$ without equalling it, by vertical
purity and the generic choices as in R §40.
So the axes tend to the perpendicular through
$P$ and the vertical projection forces
$T=P$. Take the missing finitely many levels
by closure and then send the two short meshes
fine. In alternative 2 a short axis gives a
constant line coordinate already. For a long
axis carrying a nontrivial length interval
its moving $T$ positions force the same
limiting perpendicular by purity. Without
such an interval use the principal alternative.
These arguments retain the individual
projections and the lower bounds for both
lengths.

In (90) take a shorter interval with $D$
on a pure genuine straight interval. The
approaching long axes there must equal
the limiting line $\ell$ along a diagonal
subsequence. Indeed their directions stabilize
by N §4 and their $D$ positions lie in the
pure patch. Hence there are $K$ points on
$\ell$ tending to $P$ on a punctured ray,
by the gates or moving length intervals just
used. By the angle rule of R §39 that ray
has arbitrarily local genuine crossings in
a small punctured sector.

It suffices to have **one** differentiable
$Y$ for the rest of R §42. Parametrize $Y$
by length on its compact portion away from
zero. In the coordinates of (90) write
$Y(s)=(b(s),r(s))$ and $G=b^2-r^2$. Choose
a tuple (90) with $b,r$ differentiable,
$r'(s)\ne0$, and $s$ outside the countable
exceptional set of W §7. Such a choice
exists since the projected levels fill
an interval and the images of all excluded
parameters under the Lipschitz function $r$
have length zero.

Pin $X$ at this tuple. For a short genuine
crossing $T=(a,w)$ of $\ell$, $w$ has one
strict sign and the ends have opposite
signs of $a$. With $D$ on $\ell$ the midpoint
tests set
$$
      a=b(s')-b(s),\qquad D_2=r(s)+r(s')-w ,
$$
and the remaining equation is
$$
     G(s')-G(s)+2w(r(s')-r(s))=0 .
$$
For the fixed crossing, sufficiently near $P$,
the derivative $G'(s)+2wr'(s)$ has one
strict sign with a uniform margin, also
when $G'(s)=0$. Thus the last test brackets
at ends sufficiently close on either side
of $s$. Use W §7 to obtain a genuine passage
with those ends small enough to retain the
first two brackets. The three pairs of faces
give odd degree with positive area, impossible.
This proves the common-line assertion and
hence the stated alternatives.

#### The estimate over a gap

Call a contact a position of $X$ on the
compact short passage $Y$. Take this $Y$
passage sufficiently small after choosing the
genuine departure. Then take $X$ sufficiently
short for both the scalar bracket in $Y$
and the horizontal bracket in $D$. These
choices are possible by (89) and give odd
degree on compact pin intervals without
contact as in (79). Indeed $H_R$ is positive
off zero on both passages. There are contacts
arbitrarily near zero by case 2 of (78).
That proof uses just the one $Y$ passage
in this case.

Put $G=(A+B)/2$. Consider any open gap in
$X$ between positive contacts, missing $Y$
inside. We claim that for all sufficiently
small windows, chosen in the indicated order,
the end differences satisfy
$$
                |\Delta H_B|\le \tfrac14|\Delta H_G|.          \tag{91}
$$
In proving the estimate we may work by
contradiction on a sequence with the $D$
windows tending to $(0,-B)$, hence
$R=B+o(1)$ uniformly, and both short windows
tending to zero. In fact any fixed positive
factor instead of $1/4$ would work.

Exhaust the gap by compact inner pin
intervals. The second alternative for links
cannot persist. Indeed the assignment
stabilizes by N §2 since $X$ varies by a
fixed positive amount in plane positions
on this particular gap. At each end $T=P$
forces $X=Y$. It gives $R=B-u-v$ strictly
between $A$ and $B$, so $H_R$ strictly
orders the $Y$ passage. Thus $Y$ must be
the contact itself. A repetition of the
same end by $X$ on one support is impossible.
Distinct lines of the short pair cannot
both contain two contacts and on an
irreducible conic the intervening arc
would be common to the two passages.

Consequently each gap is vertical, on a
level of $H_{R_0}$ with $R_0=B+o(1)$, or
straight at small positive slope $t$.
Here take a subsequence in the exhaustion
for a fixed gap. Overlap fixes the support
and the traversal is injective. In the level
case $\Delta H_B=2(B-R_0)\Delta u$ while
$\Delta H_G=2(G-R_0)\Delta u$, proving (91).

We will repeat the test with $Y$ **restricted
between the two contacts**, in either order.
This is allowed on any compact inner pins
with $H_R(X)$ strictly between the two end
values for every $R$ in the window. Those
are the scalar brackets and the other
two still work. At a witness over a contact
$X_i=(x_i,u_i)$ obtained in the limit of
such tests one has
$$
          H_A(Y)-H_A(X_i)=2(A-R)(v-u_i).
$$
Thus at the lower $H_A$ contact $q\le x_i$
and at the higher one $q\ge x_i$, by the
restriction and the scalar equation.
Both statements apply in case of equality
of the $H_A$ end values.

This excludes the vertical case. Indeed
the restricted test applies on the whole
open gap and we exhaust again. A network
requires strictly positive finite slope
and the stationary alternative was excluded
by the endpoint proof. In parallels $q$ and
$x$ are fixed. The two contact inequalities
give $q=x$ and thus $Y=X$ even inside the
gap, impossible.

#### A tilted straight gap

Write $x_1<x_2$ for the two end abscissas
and $s=x_1+x_2$. On the gap
$$
         \Delta H_R=(x_2-x_1)
                     ((2R+u_1+u_2)t-s).
$$
Only networks are possible even on compact
inner intervals, by the exclusion in the
principal case above. Thus over **every**
pin $x$ there is a solution with $Y$ on the
line of this gap and
$$
                  q=(2R+u+v)t-x=(2B+o(1))t-x,
                    \qquad q\notin(x_1,x_2).                 \tag{92}
$$
The last exclusion follows since that open
segment is missing from $Y$. We can use
(92) also in the restricted test whenever
its brackets hold, and at the corresponding
limits of pins.

If $\Delta H_B>0$, then $\Delta H_A\ge0$
by the order on $Y$, so
$(2A+u_1+u_2)t\ge s$. For all late windows
$H_R$ increases strictly from $x_1$ initially
and its end difference is positive uniformly
in the crossing. Thus use the restricted test
on pins tending to $x_1$. There $q\le x_1$,
whereas (92) gives $q>x_2$, a contradiction.

Suppose $\Delta H_B<0$ and (91) fails.
Pass to limits $x_i/t\to a_i$, possible
by (92) at the ends. The failure implies
$$
                         a_1+a_2>2B ,
$$
since equality would give ratio zero as
$G<B$. Thus $q/t$ at $x_1$ tends to
$2B-a_1<a_2$. By the exclusion in (92)
we have $a_1\ge B$. Strict inequality would
give $H_R$ strictly decreasing throughout
the gap for all late windows. The restricted
test at $x_1$, now the higher $H_A$ contact,
would give $q\ge x_1$ in contradiction to
$2B-a_1<a_1$.

So $a_1=B<a_2$. Fix
$0<\epsilon<\min(a_2-B,2(B-A))$ and pin at
$x=x_1+\epsilon t$. The restricted brackets
hold with slack on each late gap. Indeed the
differences from $H_R(X_1)$ divided by $t^2$
tend uniformly to $-\epsilon^2$ at this pin
and $-(a_2-B)^2$ at the other end.
Equation (92) gives $q/t\to B-\epsilon$.
But $Y$ on the same line now has
$$
    H_A(Y)-H_A(X_1)
      =(q-x_1)((2A+v+u_1)t-q-x_1)>0
$$
since both factors are negative. This exceeds
the larger end value, impossible. This proves
(91).

#### Adding the estimates without ordering the contacts

End $X$ at a sufficiently small contact.
Let $M>0$ be the maximum of $H_G$ on its
contacts, including zero. At that maximum
the value of $H_B$ is at least $M$ by
$v>0$. Every level between zero and $M$
of $H_B$, apart from the countably many
contact values, lies strictly between the
two end values of some gap. For example take
the first contact with value at least that
level. It has a last preceding contact of
smaller value, by compactness and exclusion
of the level.

Select finitely many of the corresponding
open intervals of $H_B$ covering length
greater than $M/2$ in $[0,M]$. Pass to the corresponding
closed end intervals in $H_G$. Delete any
one of these covered by the union of two
others meeting each other. This preserves
the length of the finite union in $H_B$,
since $H_B$ is nondecreasing as a function
of $H_G$ on $Y$. Continue until the
multiplicity in $H_G$ is at most two. Indeed
among three intervals meeting at one point
the two reaching farthest left and farthest
right cover the third, allowing one of them
alone to cover the others. The
remaining $H_G$ intervals all lie in
$[0,M]$ and sum to length at most $2M$.
Thus (91) bounds the covered length in
$H_B$ by $M/2$, a contradiction.
This proves the theorem. $\square$

In particular in (88), if $L_A,L_B$ are
nondecreasing on the positive designated
passage and the departure at $(0,-B)$ has
positive abscissas arbitrarily early, even
the **outward** case with those different
time sides is excluded. Indeed take $X=Z$
and $Y$ the designated passage. More
generally no limiting directions are
needed in this application if the positive
side and $L_C\ge0$ on $Z$ are known directly.

### A passage on the other side of the collision

There is a related test at the shorter end
of a radial interval. Keep the vertical
through $P=(0,B)$ and the positive departure
from $(0,-B)$ in (89). This time take $A>B$
and let $Y=(q,v)$ leave zero with $q>0$.
Allow $v$ to have either sign, but assume
$v\le0$ arbitrarily early. Suppose
$$
  S=q^2-v^2+2A|v|,\qquad N=q^2-v^2-2Bv                         \tag{93}
$$
are nondecreasing outwards. Thus in particular
both are nonnegative.

**Proposition.** A passage $X=(x,u)$ leaving
zero on a different time side in the closed
quadrant
$$
                         x\ge0,\qquad u\le0
$$
must start on the vertical. If $v\le0$
throughout a short interval, this requires
$Y$ to start on the horizontal.

In particular the conclusion that $X$ starts
on the vertical does not require $Y$ to have
a limiting direction. When $v$ changes sign
one cannot simply take the second quadratic
in (89) with its sign reversed.

#### The order at the stationary position

On the negative side $v\le0$ we have
$S=-H_A$ and $N=-H_B$. On $v\ge0$ the two
expressions determine $v,q^2$ by subtraction.
The function
$$
                     J=N+2v^2
$$
is strictly increasing throughout. On $v\le0$
compare two values by taking differences of
$-H_{B-v_1-v_2}$, with $B-v_1-v_2<A$ on
short windows. This is a strict intermediate
order unless both $v_i$ vanish, in which case
either order suffices. On $v\ge0$ use $N$
when the ordinate increases and
$J=S-2(A+B)v+2v^2$ when it decreases.
The orders are strict for distinct times
on each such interval since simultaneous
constancy would force a pause. Across zeros
use continuity and monotonicity on the zero
set by $N$, with strictness supplied either
in the gaps or on a horizontal interval.

Thus $Y$ is simple. It is rectifiable on
compact portions off zero, since on each
sign side $v$ is a fixed multiple of $S-N$,
and the variation estimate by the variations
of $S,N$ extends across zeros. At $T=P$ in
(79) we now have equality of $J$ at the two
short positions, so at a contact the other
position is forced to be the very same one.

Use the same genuine departures shrinking
to $(0,-B)$. Keep $R$ near $B$ and below $A$.
For each choose a short $Y$ interval ending
at $v\le0$, with $q$ throughout smaller than
half the final departure abscissa. Then
$H_R$ at the chosen end is strictly negative
uniformly. Thus (79) again has odd degree
for small enough compact pin tests off $Y$,
since $H_R(X)<0$ off zero. The alternatives
at (90) hold without change. They used only
the brackets, the positive small slopes,
the different time sides and rectifiability
of $Y$ on the compact tests.

If an initial interval off zero misses $Y$,
exhaust it up to zero. Overlap fixes the
support as before. A tilted line through
zero of positive slope cannot carry $X$,
nor can $H_{R_0}=0$. A vertical in the
parallel case cannot occur if $v\le0$
throughout, since $q$ is fixed and $H_R(Y)$
would have to tend to zero with $q>0$ fixed.
On a stationary assignment the $Y$ slot
also starts at zero by $J$. An irreducible
conic cannot carry both germs. They would
use opposite directions, requiring vertical
tangency and $v>0$ initially on $Y$.
Distinct parallels are impossible, and on
perpendicular lines the two directions lie
in the specified closed quadrant by
$v\le0$ arbitrarily early. Since $q>0$,
only vertical $X$ and horizontal $Y$ remain.
This gives the assertion in this case.

#### Contact gaps for (93)

Suppose instead there are positive contacts
arbitrarily early. They are countable as
plane positions by J §7. We prove
$$
                 |\Delta N|\le \eta|\Delta S|                 \tag{94}
$$
over all sufficiently early gaps between
contacts, for any fixed $\eta>0$, with
successively small windows as at (91).

Exhaust each gap as at (91), using $J$ to
exclude the stationary alternative over
the full gap. Thus $X$ has one of the three
supports there. On $H_{R_0}$ the estimate
follows as before since $S=-H_A$ at both
contacts. Repeat the restricted test of
(91) between the contacts whenever its
brackets hold. At the end with **larger**
$S$ we have $q\ge x_i$ at witnesses there
from restricted tests. Indeed if $v>0$
this is automatic by (79), and if $v\le0$
use
$$
                    S(Y)-S(X_i)=2(R-A)(v-u_i).
$$
At the end with **smaller** $S$ we have
$q\le x_i$ provided $v\le0$.

First exclude a vertical. The restricted test
works on the entire open gap. Use subscripts
$h,l$ for the higher and lower ordinates on
the vertical, respectively, so $S_h<S_l$.
On the parallel assignment $q$ is fixed and
$q\ge x$ by the test at $l$. Equality gives
contacts inside. For $q>x$ put
$w=(q^2-x^2)/(2B)>0$. At both witnesses
$$
                v_i=u_i+(1+o(1))w
$$
by (79). At $h$ we must have $v_h>0$, so
the $Y$ interval from that contact to the
witness crosses height zero. To get to zero,
$N$ must increase by at least
$2(A-B)|u_h|$, by the $S$ order. But by
(79) the total change of $N$ to this witness
is $o(w)$. Hence $u_h=o(w)$ and $v_h\sim w$.
On $q$ fixed the two orders forbid an interval
with varying positive $v$. Thus the connected
projection gives $v_l=v_h$, whence
$u_l=o(w)$. Yet at the $h$ witness
$$
                  S-N=2(A+B)v_h\sim 2(A+B)w
$$
while at contact $l$ we have $S-N=o(w)$
and $N_l-N_h=o(w)$. This contradicts the
upper bound $S_l$ on the restricted interval.

#### A crossing of the sign in the tilted test

In the tilted case retain (92) and $x_1<x_2$.
Use increments from 1 to 2. If $\Delta N>0$
then $\Delta S\ge0$, hence
$(2A+u_1+u_2)t\le x_1+x_2$. The restricted
brackets hold for pins approaching $x_2$,
since $H_R$ is decreasing there and strictly
lower than at $x_1$. At $x_2$ equation (92)
gives $q<x_1$, contrary to the requirement
$q\ge x_2$. This requirement still holds
when the two $S$ values agree.

For $\Delta N<0$ suppose (94) fails on
a sequence. Write $x_i/t\to a_i$ after
extraction. Then $a_1+a_2<2B$ by the end
difference formula preceding (92) and
failure of the estimate. By (92) from the
unrestricted test at $x_2$, the limiting
ratio $q/t$ there is $2B-a_2>a_1$, hence
$a_2\le B$.

We claim $u_2=o(t^2)$. If $a_2<B$, the
restricted brackets hold on the whole gap
for late windows. At $x_2$ the restricted
witness has $q>x_2$ by (92). This is the
smaller $S$ end, so $v>0$ and as in the
vertical test,
$$
                  2(A-B)|u_2|\le N(Y)-N_2=o(t^2).
$$
If $a_2=B$ take $x=x_2-\epsilon t$ for any
fixed $0<\epsilon<\min(B-a_1,2(A-B))$.
The restricted brackets hold as at (91),
now comparing with $x_2$. We have
$q/t\to B+\epsilon$. If $v\le0$, the common
line gives
$$
 (H_A(Y)-H_A(X_2))/t^2
                \longrightarrow\epsilon(2A-2B-\epsilon)>0 ,
$$
contrary to $S(Y)\ge S_2$. Hence $v>0$
and
$$
       2(A-B)|u_2|\le N(Y)-N_2=(\epsilon^2+o(1))t^2.
$$
Taking arbitrarily small $\epsilon$ proves
the claim.

The restricted test also works approaching
$x_1$ since $H_R$ increases initially and
has a strict gain overall for all $R$.
Here $u_1/t^2\to -(a_2-a_1)$ and (92)
gives at the witness
$$
            v/t^2\longrightarrow 2B-a_1-a_2>0,
                   \qquad N(Y)-N_1=o(t^2).
$$
But the upper bound $S_1$ would require
$$
       (A+B)(2B-a_1-a_2)\le (A-B)(a_2-a_1),
$$
impossible since $a_2\le B$. This proves
(94).

Finally $S,N$ are ordered on the contacts
and $S\le (A/B+o(1))N$ there, by $u\le0$.
Use the finite covering argument of (91),
with $S+N$ as strictly ordered coordinate
and $N$ as the coordinate to cover. The
maximum of $N$ on a compact initial contact
set with positive end is at least a fixed
positive fraction of the maximum of $S+N$.
Taking $\eta$ small gives the contradiction.
$\square$

### A reflected arm that also has its point reflection

Use ordinary W with either orientation on each
passage. Take
$$
          Z=(X,Y),\qquad (-X,Y),\qquad -Z
$$
on the walk from zero, with $X,Y>0$ off zero.
The negative copy need only follow the first
through the indicated interval.

**Proposition.** Suppose that for some $D>0$
$$
             X^2-(Y+D)^2\quad\text{is nonincreasing}.           \tag{95}
$$
If $Z$ traverses a nontrivial horizontal
interval, it has a limiting direction at zero
or approaches the horizontal along a sequence.

For example take a terminal approach from
zero to a turn at $(0,s)$ with outer vertical
radius $b>s>0$. Suppose $0<Y\le s$ and $S$
in (77) is nonincreasing up to and along the
beginning of the horizontal at this turn toward
smaller widths. Then $D=b-s$ works. If the
arm with a negative copy goes on to the
**other** side of the vertical before the
copies reach the radial interval in (80),
the arm necessarily has a limiting direction.
Indeed the sign change and (80) exclude a
horizontal approach.

The proof compares signs of the radial
derivative at visits on the way to the row.
We use different short arms in different
angular ranges. In the overlap a short pin
can be chosen almost perpendicular to the
long position, allowing the signs to be
compared across the two ranges.

#### The two choices of coordinates

Suppose the limiting interval of angles
$\Theta=\arctan(X/Y)$ is
$$
                 [l,L],\qquad 0\le l<L<\pi/2 .
$$
Use [Sector](../matching/sectors.md)
and [Matching](../matching/matching.md).
We give the changes for partial passages
and for a possible loss of projection.

Use coordinates $(u,v)$ in one of two ways.
The two long positions normalized onto the
same copy follow $(u,v)$ as in Sector II.
The short arms are $B=(u,v), C=(u,-v)$ near
zero. All four parameters are independent.

* For $(u,v)=(Y,X)$ use $Z$ as the positive
  copy and $Z,(-X,Y)$ as shorts.
* For $(u,v)=(X,Y)$ use $-Z$ as the positive
  copy, reversing both physical coordinate
  signs. The shorts are $-Z,(-X,Y)$.

Write $\theta=\arctan(v/u)$. The limiting
short intervals are $[\alpha,A]$ on $B$
and $[-A,-\alpha]$ on $C$, with
$$
   (\alpha,A)=(l,L)\quad\text{or}\quad
   (\alpha,A)=(\pi/2-L,\pi/2-l).
$$
Use each choice on compact intervals where
$$
                 0<\theta<\pi/2-\alpha .                     \tag{96}
$$
Thus the first choice needs $\Theta<\pi/2-l$
and the second needs $\Theta>\pi/2-L$.
There is a uniform positive projection margin
for all short $B$ directions on all long
directions. This also holds on $C$ near its
extreme $-\alpha$.

Use regular contacts as in Sector I §3, with
unique visits and strong tangents for $K$
on both copies, differentiability with unit
velocity in arc length, and the countable
exclusions there. We need
$$
                   R'=uu'+vv'\ne0,                           \tag{97}
$$
in the order out of zero. Inside common free
graph intervals the other requirements hold
almost everywhere. These intervals are
available in every open part of the passage
since the open choices on either copy are dense
and their arc length coordinates agree up to
direction and translation.

In any fixed open band strictly inside $(l,L)$
we can take an arbitrarily early regular contact
with $X',Y'>0$. Indeed use Sector I §§1–3 in
the original quadrant. The two charts there
need just separate excursions above and below
each interior angle returning to it. Both
are available arbitrarily near zero, with
their negatives. Thus we have regular sweeps.
Use an increasing angular crossing, avoiding
zero angular derivative. In a smaller fixed
band $Y+D>X^2/Y$ near zero, so
$$
          (Y+D)Y'\ge XX'>(X^2/Y)Y' ,
$$
as required.

Choose a nonempty open band $J$ with closure
in
$$
 \big(\pi/2-L,\ \pi/2-l\big)\ \cap\
 \big((L-l)/2,\ \pi/2-(L-l)/2\big) .                           \tag{98}
$$
In every open interval with $\Theta\in J$
we have a regular contact satisfying (97).
Otherwise the radius would be constant on
common free graph intervals by absolute
continuity. This gives two opposite genuine
circular subarcs about zero. In the first
coordinates $\theta-\pi/2$ is interior to
the short $C$ angular range. Take two short
$C$ positions on this ray with different radii,
one a genuine angular crossing. For this vary
the angle on an open interval, using two
short sweeps with radii separated. Avoiding
gate directions gives an arbitrarily localized
genuine crossing as in M §2.

The sum of the two positions is small, so the
circular positions with this sum and their
chord perpendicular to the sum are interior
to the genuine circular intervals, taking
the sweeps sufficiently short. The midpoint
equations eliminate both circle parameters
regularly since the sum is nonzero and shorter
than the diameter. The remaining equation
changes sign at the angular crossing. Indeed
the chord is perpendicular to the sum and the
determinant of short sum and difference is
twice a signed determinant of the shorts.
Holding the other short fixed gives odd degree
with three genuine contacts, impossible.

#### What to pin at a regular contact

Take as contacts the initial increasing one
just obtained, the intermediate ones from
(98), and a regular one inside the terminal
horizontal interval. Choose the latter in
its interior in both copies. We will compare
two contacts of different radial signs in
the order **positive followed by negative**.
Use a single choice of coordinates satisfying
(96) on the whole intervening interval.
Allow the initial contact only when
$\theta+A<\pi/2$ or $\Theta\in J$.

Write $W,W'$ for the normalized long positions,
using the prime here just to label the second
copy. The tests are
$$
     W-W'=B+C,\qquad (W+W')\cdot(B-C)=0.                     \tag{99}
$$
At a simultaneous root near an end contact
$V$, put $\theta_*=\arg(W+W')$.
On equal projections the direction of
$B+C$ is given by Sector II (5). If pinning
$B$ near $\alpha$, then for the slope $m$
of $B+C$ we have, in the limit of shrinking
arms and angular errors,
$$
         -\cot\theta\ \le m\le
                     -\tan^2\alpha\,\tan\theta .              \tag{100}
$$
Indeed the upper bound uses the largest
allowed $C$ angle $-\alpha$, and the lower
is perpendicular to the long direction.
It includes the limit of zero unit projection
on the $C$ side. All possible sum directions
are uniformly away from vertical at such
roots by (96) and the projection bound on
$B$. The same bounds up to small errors
apply when $\theta_*$ is close to $\theta$.

Our pin will force
$$
      \operatorname{sgn}\det((u',v'),B+C)
                   =-\operatorname{sgn} R'                    \tag{101}
$$
with angular slack at the specified end,
using just the scalar equation and directions
near $\theta$.

* At the initial contact use a $B$ pin, by
  both derivatives positive. At the horizontal
  contact use a $B$ pin too. Indeed $X'<0$
  by (95), so in the first coordinates $u'=0$
  and in the second $v'=0$, with $\alpha>0$
  in the latter.
* At intermediate contacts, in the first
  coordinates a negative $R'$ always allows
  a $B$ pin. For $Y'\le0$ use $X'<0$ by
  (95), (97), and $m\le0$. For $Y'>0$ use
  $X'/Y'<-Y/X$ and the lower bound of (100).
  In the second coordinates a positive $R'$
  always allows a $B$ pin. Here $Y'>0$ by
  (95). If $X'\ge0$ use $m\le0$, and if
  $X'<0$ use $Y'/X'<-X/Y$.
* If both derivatives $X',Y'$ are weakly of
  the same sign, (100) gives (101) by a $B$
  pin in either choice with $\alpha>0$.
  If $l=0$ we need no intermediate contacts,
  as the first choice works throughout.
  In the remaining cases at (98) use a $C$
  pin with angle near $\theta-\pi/2$, on the
  side with **strictly positive** projection,
  in a small closed angular window on that
  side. This is possible in the interior of
  its angular range. At equal projections
  $|B|/|C|$ is uniformly small as the window
  approaches the perpendicular, and (101)
  follows from (97).

Thus at least one of the two pins is on $B$.
At an intermediate contact with radial tangent
we have no face roots even without pinning.
The sum direction has angle at most
$(A-\alpha)/2+o(1)$ since equal projections
on a direction above the bisector give
at least as much length on the lower arm.
Here $\theta>(A-\alpha)/2$ by (98).
A perpendicular sum in the one-zero case
cannot be radial either. Use strong tangency
at $V$ in the opposite copy. We take a $B$
pin at these contacts.

Use the support exclusions of Sector II §1.
For $B$ pins take the angular turns there.
We need a small extra choice for a $C$ pin.
Write $\delta=-\arg C$. We can take this
pin on a **forward** sweep of increasing
$\delta$ through the desired angular window.
Choose $C_*$ near direction $-\alpha$ before
the sweep, stopping as soon as the far edge
of the window is reached. Thus from $C_*$
to the pin, projections are strictly positive
on the direction at the chosen long end.

Here are details of the countable exclusions.
We need this pin only when $X'<0$ and $Y'>0$
at $V$, by (95) and the $B$ choices. Besides
countably many positions, exclude levels of
one linear form or one homogeneous quadratic,
according to the listed support through $V$.
For the linear form the levels are parallel
to the long tangent. For a centered long conic
the forbidden levels are complementary. At
the direction perpendicular to $V$ their
tangents too are parallel to the long tangent.
Indeed for a symmetric trace-zero matrix $M$
of the long form and a quarter turn $J_0$,
a complementary matrix is $J_0M$, and
$J_0MJ_0V=MV$.

On these levels close to that direction, the
forward tangent in the original $(X,Y)$
coordinates is therefore close in direction
to $(-X',Y')$. The sense follows from (95)
at small sizes, since the $Y$ component is
bounded away from zero per unit length.
In the first choice $\tan\delta=X/Y$ on
the shorts. At the perpendicular limit
$\tan\delta=Y(V)/X(V)$ is strictly greater
than $-X'/Y'$ by the positive radial sign
needed for a $C$ pin. In the second choice
$\tan\delta=Y/X$ on the shorts. Its limiting
value $X(V)/Y(V)$ is strictly greater than
$Y'/(-X')$ by the negative radial sign
there. In both cases the angular derivative
of $\delta$ would be strictly negative along
a forbidden level. A forward sweep through
a sufficiently small window cannot follow
one level. The form thus takes an interval
of values and the exclusions are possible.

#### A square of short parameters with one-sided projection

Use the two-end test of Sector II with $t$
on the first long copy between the two chosen
visits, $s$ on the other over the same interval
slightly extended at both ends. Normalize $t$
to $[0,1]$, reversing if needed to place a
$B$ pin first. The two signs in (101) remain
opposite. Take the long stages sufficiently
late with both $t$ contacts exact as in
Matching VIII §1. Keep them fixed as the
short arms shrink, so that all long marks
must use radial lines. Choose the short
stages last.

Write $b,c$ for the short parameters.
Use the square $0\le w,z\le1$, where $z$
parametrizes an affine segment in $(b,c)$.
The two $w$ ends pin the respective positions
assigned to the two $t$ ends. For two $B$
pins use linear interpolation of the pin time
and at every $w$ take $c$ from $c_*$ to zero,
where $C_*$ is fixed near direction $-\alpha$.
Use pins sufficiently small in comparison
with $|C_*|$.

For a $B$ pin at $b_0$ and a $C$ pin at
$c_1$, take an outer $B$ end $b_*$, then
choose $c_1,c_*$ as above with $C_1$ small
compared with $B_*$. Finally take $B_0$
sufficiently small compared with both.
Use these ends of the affine segments,
interpolated linearly in $w$ between the rows.
$$
 \begin{array}{c|cc}
   & z=0 & z=1\\ \hline
 w=0   &(b_0,c_*)&(b_0,0)\\
 w=1/2 &(0,c_*)  &(b_*,0)\\
 w=1   &(0,c_1)  &(b_*,c_1)
 \end{array}
$$
The arms are disjoint in position except
at zero, and the parameters never vanish
together.

At boundary roots give positive sign on
$t=0$ or $w=1$, negative on $t=1$ or $w=0$.
The $s$ faces are clear by uniqueness,
using the opposite small time sides at
the regular visits as in Sector I §4.
The two corners $t=w=i$ are clear by
(101) and strong tangency. On the $z$
faces the scalar in (99) at vector roots
is strictly negative for $z=0$ and positive
for $z=1$, except possibly when $w>1/2$
in the mixed construction and $z=0$, so
$b=0$. Give those roots positive sign.
They miss both $t$ ends. Indeed $C$ would
be perpendicular to $W+W'$ and parallel
to $W-W'$, contrary to strong tangency and
(97). For $t$ in a fixed small neighborhood
of $1$ even the scalar sign there is strict
by the choice of the passage $C_*$ to $C_1$.

The degree with these signs is odd. In
Sector II §3 use $w-\lambda(t)$ with
$\lambda(0)=0,\lambda(1)=1$, strictly
between at interior times and $\lambda\le1/2$
outside the indicated neighborhood of $1$.
This agrees in sign on the boundary and
keeps both scalar signs strict on the $z$
faces after setting $w=\lambda(t)$. Deform
$B+C$ as in Sector (10) to $\mu N(t)$,
with $\mu>0$ small and the end directions
chosen with the signs of (101) against the
oriented tangents. The signs hold throughout
the interpolation by the strict direction
margins, since $W'$ is near $V$ at an end
and the vector roots still give directions
near those in (96) everywhere. Replace the
scalar by $2z-1$ and eliminate. The final
degree is the odd near-diagonal count of
Sector II §3. As there use a fixed reference
small displacement before fixing the long
stages and exact end visits to go down to
the chosen test displacement.

#### Why the boundary prescriptions are incompatible

We check the links of Sector III §1,
first sending the short stages to infinity.
There are no short coincidences. A bounded
number of angular alternations on the short
$B$ projection suffices to handle both pin
faces and the extra $b=0$ face.

In detail put $4\eta<\min\theta$ on the
interval, taking $\eta$ small also compared
with $A-\alpha$. At each limiting mark
$\arg B\ge\alpha+6\eta$, since reflection
in the radial mark line gives
$\arg B+\arg C=2\arg(W+W')$ and
$\arg C\le-\alpha+\eta$. Use sufficient
accuracy in the long stages. This identity
uses a positive common projection, by the
$B$ margin and nonzero positions at a mark.
A low visit $\arg B<\alpha+\eta$ cannot
intervene between two such marks on the
same link. Use the bridge proof of Sector V
§3, just between marks. On the tree the
intervening $B$ segment stays on the same
side of the ray of angle $\alpha+2\eta$.
For a nonlinear short support the same
test coordinate is strictly monotone on
the traversed branch arc since its normals
modulo sign are close to the long directions
by Matching VIII §2. Here those directions
are in a compact subinterval of $(0,\pi/2)$,
which gives the required positive margins
on the ray. Single principal assignments
can again be treated on the entire link.

Consequently no link spans twenty low
visits alternating with $\arg B>\alpha+3\eta$.
Indeed at least ten alternations would be
on one side of the marked range, hence on
an unmarked crossing. Such a crossing uses
at most three straight intervals or a single
branch, with at most two angular tangencies.
This also excludes any $B$ motion from a
zero parameter, so $b=0$ cannot connect to
$w=0$ or either $t$ end. For two $B$ pins
choose the second sufficiently small after
the first to preclude a connection by this
bound. In the mixed choice a connection would
reach some $c=c_*$ since at $w=0$ we have
$c\le c_*$ whereas $c_1>c_*$. There $b$ is
bounded away from zero independently of
$b_0$ by the projection margin for $C_*$.
Taking $b_0$ sufficiently small again rules
out this link.

It remains to apply the end lemma of Sector
III §2. We spell out the change for (96).
Let $r=|B|+|C|$. At a root at $W=V$ one
still has
$$
               |B|\asymp |C|\asymp |B+C|\asymp r .
$$
The angle between the two short directions
is bounded away from $\pi$, since $2A=\pi$
only for $l=0$ in the second choice, which
we do not use then. This already gives
the lower bound on $|B+C|/r$. If one size
were negligible,
the displacement would be perpendicular
to $V$ in the limit by equal projections,
contrary to strong tangency and (97). This
proves the claim. The radial tangent case
has no end root as seen above, so the tangent
line $\tau$ is transverse to both $V$ and
its perpendicular.

Localize in the same fixed long-pair ball
at $V$ with no long gates. In the network
case with a fixed short axis, let $e$ be
the common direction and let $a$ denote
the absolute value of the common short
projection on $e$ at alignment. This number
is fixed, and one short still has projection
of absolute value $a$ on every attached
part. At an attachment from the end, $W$
is still $V$ by the chord estimate of Sector
(12) and transversality to the perpendicular
of $V$. This uses only smallness of the
short slots throughout the ball. Thus at
this alignment $a\asymp r$ by the end estimate
and the uniform $B$ projection, and
$e=\operatorname{dir}V+O(a)$. The same
conclusion holds if already aligned at
the end.

On all mirrors the transverse coordinates
of the normalized long positions are $O(r)$.
Since $a\le r$, strong tangency and
transversality to $V$ imply
$$
               |W-V|+|W'-V|=O(r).
$$
Hence the displacement is within $o(r)$ of
$\tau$ on these mirrors. The end comparability
argument now gives $r\asymp a$ on all of
them. On an attached part the chord estimate
continues the displayed bound since its
initial distance is $O(a)$, and again
$a\le r$. This gives exactly Sector (11).

The remaining arguments of the end lemma
apply unchanged. With just long lengths
varying, transversality forces $W=V$.
In the single assignment case a moving
$W$ fixes its listed support through $V$.
The only escapes from the ball are on
parallels or a centered long conic. The
pin exclusions above give the same impossibility
of reaching the assigned pin in either case.
With no escape, (101) and the tangent estimate,
or the corresponding common straight support,
exclude that pin. The use of the end lemma
is on links where neither short can vanish,
by the alternation bound and the $B$ margin.

Finally no link can connect the two long
ends. Otherwise we have the escape case
and, as the long stages increase with short
choices sufficiently small afterwards, the
entire intervening long passage lies on one
line or one centered rectangular hyperbola.
This follows from the connected projection
of the long time interval with both end
times, and uniform convergence. The radius
squared on such a traversal cannot have a
positive derivative at the earlier end and
a negative derivative at the later end.
On a line use the coordinate on the line,
and on a centered conic use the coordinate
in $(a\cosh h,a\sinh h)$ up to isometry
fixing zero. The radius squared has a
single minimum and no reversal of the
required type.

All opposite boundary comparisons are
therefore excluded. This contradicts the
degree by the sign rule of Matching VIII §1.
We have excluded any such comparison
interval with the stated two radial signs.

#### Passing between the angular ranges

If $l=0$ use the first coordinates throughout,
with an initial increasing contact at
$\Theta$ close to zero so that $\theta+A<\pi/2$.
For $l>0$ choose the increasing contact near
$l$ if $l+L<\pi/2$, starting in the first
coordinates. If $l+L>\pi/2$ choose it near
$L$, starting in the second. Thus
$\theta+A<\pi/2$ at this contact. In equality
choose the increasing contact in $J$, starting
with either choice. In all cases take the
negative contact inside the horizontal
interval, by (95).

In between use the following finite subdivision.
Choose two interior angles of $J$ in increasing
order. Starting low use the first coordinates
until reaching the higher angle, switching at
a regular contact in $J$ just before that
attainment. Keep the second coordinates
until reaching the lower angle and switch
back the same way. When starting high use
the reverse rule, and in the equality case
start between the chosen angles. Stop at the
horizontal contact, omitting any unnecessary
last switch. Only finitely many changes occur
by uniform continuity on this compact time
interval. All comparisons have strict (96).
Some consecutive contacts must have positive
radial sign followed by negative. This is the
excluded comparison and proves the proposition.
$\square$

### A matched passage cannot change sides and then reach the ray

Use the point-reflected passage of (80). Suppose
$Z$ starts with $X,Y>0$, and $(-X,Y)$ is also
supplied on a short initial part. Suppose either

1. $Z$ has a limiting direction at zero, or
2. the hypotheses of (95) hold up to and on
   a nontrivial horizontal interval in $X,Y>0$,
   with the line-reflected copy throughout that part.

Then on the whole passage to the radial interval
$$
                         X\ge0 .                              \tag{102}
$$
In the first case no monotone quadratic, vertical
pair at prescribed distance or order of travel on
the ray is required.

Suppose there is a negative component. By (80)
the upper limiting angle of $Z$ at zero is
strictly below $\pi/2$, so in the second case
(95) gives the first. Write $\beta$ for the
limiting angle. In the component measure
$t=-\theta>0$. Its end angles are zero and
$$
                   t\le d=\pi/2-\beta .
$$
The two short passages are the initial reflection
and $Z$ itself, with limiting angles $\beta$
and $-\beta$ in this order in the new coordinates.

If $\beta=0$, the two short passages are distinct
off zero and the long angles stay uniformly below
$\pi/2$ since $Z$ has a positive angle somewhere.
The short-pair test at (81) applies. If
$0<\beta<\pi/2$, use the opposite-side test
at (88). Here are the details of the range
of that test.

* The projections of the short direction $\beta$
  on $[0,d]$ are uniformly positive for the full
  range of $\beta$. If $\max t=d$, the actual
  directions of the short copy of $Z$ are at
  least $-\beta$ by (80). If $\max t<d$, use
  the strict positive projection instead.
* With $k=\tan^2\beta$ the angle of $(l,-kh)$
  stays between $-\beta$ and zero since
  $k\tan d=\tan\beta$. Thus the same cut and
  interpolation apply. The exclusion of the
  sector edge uses only $d>0$, and at an
  interior direction the negative short
  direction is neither that direction nor its
  perpendicular.
* In the continuation to zero the directions
  are neither equal nor opposite. A perpendicular
  pair in the tree or principal alternative
  would require $\beta=\pi/4$ and two actual
  straight initial intervals, since the two
  short positions both reach zero.


It remains to check exactly those straight
intervals. Here $d=\pi/4$. In coordinates
$$
        x=(Y-X)/\sqrt2,\qquad y=(Y+X)/\sqrt2
$$
we have $x>0$, $0\le y<x$ on the negative
component and
$$
                  Q=x^2-y^2=-2XY
$$
is positive there, zero at the two ends.
The two positive axes are present up to their
first departures on the walk, at distances
$a,b>0$. The negative $y$ axis is present
by point reflection, and the negative $x$
axis follows from J §1 and evenness.

Use the first boundary test following (5).
It uses just the two positive axis lengths
$a,b$ for $s,d>0$, with no need for equal
opposite lengths. Indeed for that quadrant
the ordinary-level exclusion only needs the
two positive interiors. At unequal height
magnitudes and $0<s<a,\ 0<d<b$ take a genuine
crossing of $Q$ in one long slot and use the
two free intervals on the axes by S. The
subsequent band and extension argument uses
these same positive traversals. In its parallel
case the fixed short slot is in a free interior,
so it cannot supply a gate on an orthogonal support.

Take a component of the maximum of $Q$ on the
closed angular component. For ordinary $q$
increasing to that maximum take the closed
excursion above $q$ containing it. The end
heights differ for sufficiently close $q$.
Indeed these intervals shrink to the selected
level component. On a nontrivial one $y$ is
injective. At a singleton use local injectivity
as in Matching III §1. A sufficiently small
simple circuit in the matched image would
give two distinct crossings of an ordinary
level nearby. Their heights are nonnegative,
so both differences $s,d$ can be made positive
and strictly within the two straight lengths,
contrary to (5) using the negative of one
position. A return in a small time interval
would give such a circuit by taking an open
part of a free patch and closing it through
the remainder of the interval.

Apply the boundary test to this excursion
and its negative. The second ordinate $v$
is nonpositive. Exactly one of the four
endpoint pairs has both $s=x-u>0$ and
$d=y+v>0$, by strict increase of
$\sqrt{q+y^2}$ for $y\ge0$. This contradicts
the test and proves (102). $\square$

## Supplementary references

A dagger marks a citation to a separate working note omitted from this collection. The titles below identify the arguments cited in the text.

- <a id="ref-mirror-turn"></a>A constraint on reversals along reflected passages
- <a id="ref-simultaneous-turns"></a>A bound at two simultaneous turns
- <a id="ref-conic-traversal"></a>A traversal of a nonlinear conic and a second analytic arm
- <a id="ref-height-lens"></a>Reflected passages with monotone height
- <a id="ref-conic-reversal"></a>A vertical and a horizontal slot cannot launch the exceptional conic
- <a id="ref-right-angle"></a>An empty quadrant beside a right angle
- <a id="ref-broken-vertical"></a>A reversal with a broken vertical traversal
- <a id="ref-horizontal-reversal"></a>The reversal test with a horizontal departure
