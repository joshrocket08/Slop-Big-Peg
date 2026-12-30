# Endpoint comparisons for reflected passages

[Weak rhombic Big Peg](../README.md) · Mirror axes · Partial results · [† Supplementary references](#supplementary-references)

[R §§1–77](passages.md) introduce the notation. The section numbers continue from the two-passage analysis. The later comparisons have separate hypotheses, including those for the staircase in §107.

## 78. Four turn integers and two chord intersections

This section does not require a mirror. Use the ordinary walk $f$,
a uniform limit of counterclockwise Jordan circuits with a dense
set of unique times. At a cyclic tuple $A,B,P,C$ on the walk impose
midpoint and perpendicularity. Retain the times in cyclic order
as usual. Call a tuple **total** if all four positions coincide.
Away from the total tuples successive positions are distinct, so
one can use strictly increasing real lifts $t_i$ of the times,
extended by $t_{i+4}=t_i+1$.

### The ordered chord lift

There is a continuous lift
$$
 \Lambda(s,t)=\arg(f(t)-f(s)),\qquad
 \Omega=\{s<t<s+1,\ f(s)\ne f(t)\},
$$
and any such lift has
$$
 \Lambda(t,s+1)=\Lambda(s,t)+\pi.
$$
Indeed $\Omega$ is path connected. The slanted strip is convex,
and inside it the vertical and horizontal lines through unique
times form a path connected grid with arbitrarily small mesh.
To see the connection, a compact straight segment joining grid
points can be followed by a staircase on these lines inside the
strip. Every point of $\Omega$ has a small open box in $\Omega$
meeting the grid. Every loop in $\Omega$ has chord winding zero
by uniform approximation, since for each Jordan approximant the
chord argument lifts on the whole strip. This proves existence.
For a counterclockwise Jordan circuit the displayed exchange
rule follows first up to an odd multiple of $\pi$ by continuity,
and then exactly since simultaneous unit translation adds $2\pi$.
The latter follows by deforming to a counterclockwise circle
through Jordan circuits, for instance by polygonal approximation
and the planar Schoenflies theorem with the disk isotopy.
Pass the exchange rule to $f$ along a compact path joining the
two ordered pairs in $\Omega$. More generally approximating lifts
normalized at one point converge uniformly on compact subsets,
by continuation on finitely many paths and boxes.

### The integers

Fix $\varepsilon=1$ or $-1$. At positive tuples of orientation
$\varepsilon=\operatorname{sgn}\det(P-A,C-B)$ let $\delta_i$ be
the signed exterior turn at vertex $i$, in $(-\pi,\pi)$. At any
nontotal degeneration put $\delta_i=0$ at a vertex of the collapsed
pair and $\delta_i=\varepsilon\pi$ at either remaining vertex.
These are continuous extensions from the prescribed orientation.
Consequently
$$
 \kappa_i=\frac{\Lambda(t_i,t_{i+1})-
        \Lambda(t_{i-1},t_i)-\delta_i}{2\pi}
 \quad\hbox{are integers},\qquad
 \sum_{i=0}^3\kappa_i=1-\varepsilon .
$$
Each is independent of both lift choices. Thus all four are
constant on any connected set of these tuples avoiding totals.
In particular no bound on the number of axes in a link is needed
for this assertion. A connected positive family has a fixed
orientation, and one can keep that orientation on a subsequence.

At a nontotal degeneration put
$$
 w_i=\frac{\Lambda(t_i,t_{i+1})-\Lambda(t_{i-1},t_i)}{\pi}.
$$
These four integers sum to two and are defined independently of
the incoming orientation. They are even on the collapsed pair and
odd on the other pair. Along a comparison as above with the same
collapsed pair at both ends all four $w_i$ agree. In changing
from a collapsed $A,P$ to a collapsed $B,C$ add $\varepsilon$
to $w_A,w_P$ and subtract it from $w_B,w_C$. In particular
$$
                  (w_A-w_P,\ w_B-w_C)
$$
is unchanged even under a chain of such comparisons with arbitrary
orientations. Cyclic shift rotates the vector by a quarter turn.
Where the vector is nonzero this already gives continuous signs
on the nontotal degeneracies alternating under shift and constant
under all these comparisons, by alternating on each four-element
orbit of integer vectors. This does not assert continuous
extension across totals.

### The geometric intersection numbers

For a compact set of positive tuples or nontotal degeneracies
with $B\ne C$, approximate $f$ by a sufficiently close simple
counterclockwise polygon $F$, and take an arbitrarily close
interior parallel Jordan polygon $F'$ in corresponding time.
Define
$$
 I_{AP}=[F(a),F(p)]\cdot F'[b,c],\qquad
 (a,b,p,c)=(t_0,t_1,t_2,t_3).
$$
The straight chord is directed from $A$ to $P$ and the dot
denotes oriented intersection, a transverse crossing counted
by the sign of the determinant of the two tangents in this order.
The chord misses the two arc ends by compactness and the arc
misses the chord ends by nesting. Hence intersections are
well defined by perturbation or degree. Define $I_{BC}$ by
cyclic shift when $A\ne P$.

In fact
$$
 I_{AP}=1-\kappa_A-\kappa_P,\qquad
 I_{BC}=1-\kappa_B-\kappa_C                         \tag{57}
$$
whenever defined, so the numbers are independent of sufficiently
late choices. To check the first formula let $\alpha_B,\alpha_C$
be the signed principal angles from $A$ to $P$ viewed at $B,C$.
Take the negative boundary winding of the chord minus the arc
on their parameter rectangle, and pass to the limit. This gives
$$
 \begin{split}
 2\pi I_{AP}={}&\Lambda(a,c)-\Lambda(a,b)
       +\Lambda(p,b+1)-\Lambda(p,c)-\alpha_B+\alpha_C .
 \end{split}
$$
Indeed the change at the $p$ end of the chord along $[b,c]$
can be evaluated with a minus sign along $[c,b+1]$, because
$F(p)$ is outside $F'$. For either change, use the lifted
argument of $F'(t)-F(s)$ on the strip, which obeys the same
compact convergence after normalization, since the two curves
are disjoint. Thus a time of a second visit in the interior of
an arc causes no ambiguity. The limiting identity is exact for
all sufficiently close choices, uniformly on the compact set,
since the left side is an integral multiple of $2\pi$ and
so is the right side. Indeed use the exchange rule and
$\alpha_B=\delta_B-\varepsilon\pi$,
$\alpha_C=\varepsilon\pi-\delta_C$ to get (57), including
the case $A=P$ where both angles vanish.

At every positive tuple we have in particular
$$
                        I_{AP}+I_{BC}=1+\varepsilon .
$$
At an $A=P$ collapse $I_{AP}=1-(w_A+w_P)/2$. The analogous
formula holds at $B=C$. Hence these two endpoint indices sum
to $1+\varepsilon$ across any of the above comparisons changing
the collapsed pair, even if the two physical centers coincide.

## 79. Two simultaneous transverse matches

Use ordinary W. Suppose that on open parameter intervals about
zero we have four passages on $f$
$$
 A(s)=(-x(s),\alpha(s)),\quad P(s)=(x(s),\alpha(s)),
 \quad B(t)=(\beta(t),-z(t)),\quad C(t)=(\beta(t),z(t)),
$$
where $x(0)=v>0$, $z(0)=u>0$. On each copy use the same
continuous parametrization up to a time homeomorphism in either
direction. Suppose both $\alpha$ and $\beta$ have a strict
crossing at zero, in the sense of opposite strict signs on the
two open sides, with no monotonicity required. Reorient so the
positive side has positive sign.

**Crossing lemma.** Either the $A,P$ passages traverse vertical
lines through the displayed positions or the $B,C$ passages
traverse horizontal lines through theirs. Here a traversal is on
an open time interval about the indicated time. In particular the
configuration is impossible if at least one position of **each**
pair has more than one visit, by S. No cyclic order on the four
passages is needed.

### The pin difference

Use independent parameters $s,s',t,t'$ at $A,P,B,C$.
Take midpoint and perpendicularity with fourth test $s-s'$.
This gives odd local degree at the central tuple. Indeed at
$s=s'$ the first coordinate of midpoint and perpendicularity
are an invertible linear system for $\beta(t),\beta(t')$ since
$x>0$. Thus $t=t'=0$ and the remaining midpoint equation reduces
to $2\alpha(s)=0$. For the degree interpolate the factors $x(s)$
to $v$ and the contributions of $z(t),z(t')$ to their central
values, keeping $s=s'$ at zeros. Then use the three strict
crossings. This applies on a small closed box, with the fourth
test bounded away from zero on its boundary roots.

By N §§1–2, on the four prescribed W charts there are connected
first-limit families spanning both signs with a fixed margin,
with uniform positive area. Indeed the degree survives at late
stages, and a continuous separation of the two sets where the
test is at most the negative margin or at least the positive
margin would contradict degree after extension. Pass to a
connected limit with both witnesses. Every fourth-test zero
here is the central tuple.

### One assignment

On a nonconstant limiting part on one assignment through the
central tuple, at least three slots move and the supports
stabilize by N §2. Say a pair **shares a side** if its two
folded parameter projections contain a common nontrivial
interval from zero. Their supports are then exchanged by
reflection since they agree after reflection on an arc.

If $A,P$ share a side, in the parallel case their lines must
be vertical, being distinct reflected parallels through
$(\pm v,0)$. This would require the same vertical for $B,C$.
In the other cases the complementary assignment has origin on
$x=0$. Perpendicular lines for $A,P$ would be exchanged by
vertical reflection so are at angles $\pm\pi/4$. If $A,P$
use a nonlinear conic its symmetry forces the equation
$x^2-(y-e)^2=q$ up to a constant factor: the center is on
the symmetry axis and the quadratic part is diagonal.
In either case the complementary level is $x(y-e)=0$
since both $(0,\pm u)$ are on it. One of $B,C$ uses the
vertical and is fixed by the strict crossing. The other uses
the horizontal and its height is fixed. Thus
$\alpha(s)+\alpha(s')=0$. The analogous conclusion for
$B,C$ sharing a side is $\beta(t)+\beta(t')=0$,
with one of $A,P$ fixed.

Suppose one assignment spans both signs of $s-s'$. If
$A,P$ share a side then $\alpha(s)-\alpha(s')$ takes
both signs by the sum identity. Perpendicularity reads
$$
 (x(s)+x(s'))(\beta(t')-\beta(t))+
 (z(t)+z(t'))(\alpha(s')-\alpha(s))=0.                     \tag{58}
$$
The moving horizontal slot therefore uses both sides of zero,
giving the asserted through traversals by reflection. If
$A,P$ do not share a side, one is fixed and the other
crosses, since otherwise the two projections use opposite
sides and $s-s'$ has only one sign. Again
$\beta(t')-\beta(t)$ takes both signs. Since both $B,C$
must move they share a side, and the assertion follows
by the exchanged argument.

### A horizontal interpolation

There is no nonconstant continuum through the central tuple
in these charts with $AP$ horizontal. In that direction
$\alpha(s)=\alpha(s')$ and $\beta(t)=\beta(t')$. Equality
$s=s'$ forces the central tuple. A component off it has
that tuple in its closure by boundary bumping. Both $s,s'$
there have the same strict sign and a fixed strict order.
The projection farther from zero, on adjoining the central
tuple, contains a whole interval from zero. This is impossible
at a first attainment from zero of a small nonzero level of
$\alpha$ on this side, since the nearer projection would
give an earlier attainment.

It remains to check attachments in a network. If the central
tuple is not a limit of aligned marks in N §3, after taking
a subsequence with convergent marked sets, restrict the
first-limit families to connected parts spanning
$[-\delta,\delta]$ in $s-s'$ and confined to these values,
for small fixed $\delta>0$. All their tuples stay close to
the central tuple by uniqueness at zero and compactness.
Thus one assignment spans both signs, as above.

Otherwise the aligned interpolation through the central tuple
is horizontal, hence constant. Each witness off it joins it
by a limiting part on one attached assignment by N §3.
If its aligned zero pair is $A,P$, the horizontal slot of
that pair stays fixed and the other moves vertically. Their
lines meet at $(e,0)$ with $e=\pm v$. Both $B,C$ slots
move, with $\beta(t)+\beta(t')=0$ by midpoint. Thus their
folded projections cover the two sides of zero. Together
they traverse the same local analytic graph in the fold,
on
$$
                  (x-e)^2-y^2=v^2-u^2
$$
near $(0,u)$, also when this level is zero. Its slope
there is $-e/u$, nonzero and finite. Consequently no
attachment with $B,C$ the aligned zero pair can occur:
it would require a horizontal motion at one of those two
slots. Nor can the other value of $e$ occur. To reach
both signs the same vertical $A$ or $P$ slot must then
move on both sides of zero, proving the assertion.

If the aligned zero pair is $B,C$, the same argument gives
a single choice of the moving horizontal slot, with $A,P$
traversing a folded analytic graph over height, of nonzero
finite slope. Midpoint gives $\alpha(s)+\alpha(s')=0$.
By (58) both signs of $s-s'$ require both signs of the
motion in the horizontal slot. This proves the lemma.
$\square$

## 80. An inner departure against an outer departure

Use four passages as in §79, this time writing the two
folded positions as
$$
                   (\pm X(s),-Y(s)),\qquad (V(t),\pm Z(t)).
$$
Here $(X(0),Y(0))=(a,0)$ and $(V(0),Z(0))=(0,b)$ with
$a,b>0$. Take $Y,V$ strictly positive on the respective
short open outgoing intervals, without monotonicity.
At $(0,b)$ suppose that the preceding side on $f$ uses the
vertical toward smaller positive ordinates. No preceding
side is needed for the other three positions.

**Lemma.** Put
$$
 F=X^2-a^2-Y^2+2bY,\qquad G=Z^2-b^2-V^2-2aV .
$$
If $G$ is nondecreasing on an initial interval then $F\ge0$
throughout some initial interval.

The two coordinate directions can be reflected independently.
Thus in the notation of Steps (52), if the first pair leaves
at the **inner** end and the second at the **outer** end, and
neither quadratic turns back strictly, then the first one
has an initial plateau. Indeed with $\sigma=1,\tau=-1$ the
no-turn inequalities in that notation are $F\le0,G\ge0$.
Use M for monotonicity on the short strict departure of the
second pair. The lemma itself does not need both preceding
outer rays or any assumption on the lengths of the straight
intervals.

### The test

Write $A=(-X,-Y),P=(X',-Y')$ using parameters $s,s'$,
and $B=(V,-Z),C=(V',Z')$ using $t,t'$ respectively.
Primes mean evaluation at the second parameter, not
differentiation. Continue the $C$ passage by $V'=0$,
$Z'=b+t'$ for $-D\le t'\le0$, with $D>0$ small and
the punctured interval pure vertical in $K$, by S §1.
Then $G'\le0$ on this extension. For $t>0$ we have
$Z>b$ since $G\ge0$ and $V>0$.

Suppose $F<0$ arbitrarily early. Choose $S>0$ as small
as desired minimizing $F+\eta Y$ on a short initial
interval with negative minimum, taking $\eta>0$ small
after the interval is chosen. Thus $X(S)<a$, and
$$
            F(s')-F(S)\ge\eta(Y(S)-Y(s'))\quad(0\le s'\le S).
$$
Fix $T>0$ small and work on
$$
         0\le s'\le s\le S,\qquad
         0\le t\le T,\quad -D\le t'\le t .
$$
Take the outgoing windows short compared with $D$.
All roots have a uniform positive area bound. For every
sufficiently small $\lambda>0$ the following test has
odd degree:
$$
 \begin{array}{ll}
 R_1=V+V'-\lambda, & R_2=X'-X-\lambda,\\
 R_3=Z-Z'-Y-Y',&
 R_4=(X+X')(V-V')-(Z+Z')(Y-Y').
 \end{array}                                                  \tag{59}
$$
These are midpoint and perpendicularity with a fourth test,
up to invertible row operations.

* On $t=0,T$ the signs of $R_1$ are negative and positive.
  On $s=s'$ we have $R_2<0$.
* On $t'=-D$ we have $R_3>0$. On $t'=t$ we have
  $R_3<0$ when $R_2=0$.
* On $s'=0$ with $R_1=R_2=R_3=0$ we have $R_4<0$.
  Indeed this is immediate if $V\le V'$ by $Y>0$,
  and otherwise
  $$
                 R_4=-(G-G')-2\lambda(V-V')<0.
  $$
* On $s=S$ with $R_1=R_2=R_3=0$ we have $R_4>0$.
  As $\lambda\downarrow0$ we have $t\to0$ and $t'<0$
  eventually, since $V'\to0$ and $Z-Z'\ge Y(S)>0$.
  Thus $V'=0$, and if $Y>Y'$ use
  $$
                R_4=F'-F-2(Z-b)(Y-Y')>0
  $$
  by the choice of $S$. Otherwise the sign is immediate.

First interpolate $R_4$ to $s+s'-S$, then $R_3$ to
$-t'-D/2$, then $R_1$ to $t-T/2$. On $s+s'=S$ the
two ends have opposite strict signs of $R_2$ since
$X(S)<a$. This proves odd degree.

### The horizontal limit

Fix a small upper value $\lambda_0$ for which all these
checks hold on $(0,\lambda_0]$. For every
$0<\epsilon<\lambda_0$ use only midpoint and
perpendicularity in the slab
$\epsilon\le V+V'\le\lambda_0$, using the indicated
functions of the time charts for the slab. Its two signs
cannot be separated on the roots by the same degree
argument as in §79. Apply N §§1–2 and let $\epsilon$
decrease to zero by diagonal selection. This gives a link
spanning from $V+V'=0$ to $\lambda_0$. All members at
zero are horizontal in the $AP$ direction, with $t=0$,
$t'\le0$, $X=X'$, $Y=Y'$.

No continuum of aligned horizontal tuples can connect this
end to $V+V'>0$, even in the product of the individual slot
intervals. Indeed $V=V'$ throughout. At a positive common
value $t,t'>0$, and $t=t'$ is impossible since it would
give $Y=Y'=0$ by midpoint, then $s=s'=0$ and $V=V'=0$.
The maximum of $t,t'$ would have to pass from zero to a
positive value. Take a first attainment of a sufficiently
small positive level of $V$ from zero, as in §79.

### A single assignment cannot leave zero

We check this for a limiting part on one assignment spanning
from $V+V'=0$ to a positive value. The $B$ position moves
from $(0,-b)$ with $V>0,Z>b$, hence follows neither a
horizontal nor a vertical support. The assignment stabilizes
as in §79. If a zero witness has $t'=0$ then $s=s'=0$ there.
The $s$ projection is nontrivial. If the $s'$ projection
is nontrivial too then $A,P$ share a side, and the same
support calculation as in §79 forces $B$ horizontal or
vertical. The possibility $s'\equiv0$ contradicts the
$R_4<0$ calculation on that face.

Otherwise $t'<0$ at a zero witness. If the $C$ position
moves it uses the vertical support since its time projection
contains a nontrivial interval of negative times. Again $B$
would be vertical or horizontal. If $C$ is constant, it is
in the pure vertical interior of $K$, so at sufficiently
late fixed stages all $C$ positions are on the exact vertical.
The assigned $C$ support must still be vertical. Indeed if
not, its finite intersection with that line forces $C$
constant already at the fixed stage. A nonconstant
principal part then requires $C$ as its gate, and a gate
on a pure vertical uses that vertical as its own support
by G §§2,5. To spell out the part argument, on this one
assignment no nonconstant mirror interval can occur since
opposite supports cannot both carry a common line. A
nonconstant fixed-gate part exists by the finite gate list
and closed component separation, or by taking a smaller
connected crossing off the finitely many double gate
positions in the plane tuple projection. Its three moving
supports determine the same assignment. For parallels the
fourth line is fixed by midpoint, for a nonlinear level the
frame and complementary level are fixed, and for a fan
the perpendicular pair fixes the origin. This proves the
assertion, again impossible for $B$.

Finally in a network if the limiting direction is not
horizontal, a small fixed slab next to zero misses all
aligned marks, so has a spanning part on one assignment.
Otherwise apply N §3. Every zero or positive witness off
the limiting marked set joins that set on a single
limiting assignment. By the previous paragraph the marks
therefore include both a zero and a positive value.
Their horizontal interpolation was excluded above.
This finishes the proof. $\square$

## 81. A bisector at a tip with an axial ray

Take the tip as origin, with the axial ray pointing left.
This local test does not require the other reflected arm.

**Lemma.** Suppose $K$ contains a negative horizontal ray,
of any positive length, and $f$ has a passage
$$
                  D(r)=(r,s(r)),\qquad 0\le r\le R,
$$
with $s(0)=0$, $s>0$ thereafter. Suppose $f$ also has a
passage $Q=(w,h)$ from zero with $h>0$, $w\le0$ thereafter.
Then $s$ is nondecreasing initially. The germ of $Q$ is
the image of the germ of $D$ under
$$
           (r,h)\longmapsto (r-\sqrt{r^2+h^2},h).             \tag{60}
$$
This includes any horizontal intervals. Thus the ray at
each $Q$ bisects the angle from the negative ray to the
corresponding point of $D$.

If $s$ is already strictly increasing initially, write
its inverse as $p$. For an arbitrary second passage from
zero with $h>0$, either (60) holds initially or
$$
           w\ge\min_{0\le k\le h}(p(k+h)-p(k))>0              \tag{61}
$$
initially.

### The bound from the ray

At a common small height $s(r)=h>0$ off the exceptional
levels of S §1,
$$
                       w\ge r-\sqrt{r^2+h^2}.               \tag{62}
$$
Indeed if not, $d=\sqrt{(r-w)^2-h^2}>r$ and the two
positions at that height and their translates by
$(-d,-h)$ give a rhombus. Both lower positions are
in genuine straight interiors by C Theorem 5. Use
one genuine upper height crossing and hold the other
position fixed as in S §1.

If a fixed subinterval of $D$ reaches strictly above
and strictly below $h$, with all abscissas at least
$r_0$, then (62) with $r_0$ applies to **every** $Q$
at height $h$. At times with no constant height neighborhood,
approximate by nonexceptional heights on $Q$, using the fixed
subinterval on $D$ and monotonicity of the bound in $r$.
Across a constant interval use its two ends and injectivity
on that line. Take a short $Q$ window from zero to a fixed
positive height and apply this at strictly smaller heights.

### Excluding a decrease of $s$

Use opposite pairs $A,P$ and $Q,C$, with
$$
 A=(r,s(r)),\quad C=(c,s(c)),\quad P=Q+C-A
                 \text{ on the negative ray}.
$$
After midpoint the residuals are
$$
 \begin{split}
 H &= h+s(c)-s(r),\\
 R &= (r-w)^2+s(c)^2-(r-c)^2-h^2 ,
 \end{split}                                                 \tag{63}
$$
using $|A-Q|^2-|A-C|^2$ on $H=0$.
Take the $D$ window up to a first attainment $r_*$ of a
small positive height below the final height of $Q$.
Suppose at $0<r<r_*$ the height later falls strictly below
$s(r)$ before $r_*$. A later subinterval straddles $s(r)$,
so (62) is strict with this $r$ for all $Q$ at that height.

Pin $A$ and take $0\le c\le r$ and the chosen $Q$ window.
On the $c=0$ face $H$ changes sign between its ends, and
$R<0$ at its zeros by the strict bound and $w\le0$. On
$c=r$ or at the initial $Q$ position the zeros of $H$
give $R>0$. The final $Q$ end has $H>0$. This is odd
degree by boundary winding. At roots $0<c<r$, $h>0$,
and $P$ has strictly negative abscissa. Use a genuine
ray traversal bracketing all horizontal outputs at
these roots, with slack, shortening all the windows in
advance compared with the ray length. Interpolation on
the ray followed by elimination of its coordinate gives
the same degree for the three equations. The strict margins
persist in a small pin window, keeping the original box.

As in M §3 the pin interval must be on a line. Indeed
a principal part moves the genuine $P$ horizontally so
$A$ uses a horizontal or vertical line. There is no
attachment to a moving principal part: a zero pair
$A,P$ with $P$ horizontal would have to be aligned at
the origin in one of these slots, whereas $A$ has positive
height and $A,P$ have strictly different abscissas. In
the common direction the line of $Q,C$ is fixed by a
gate in that pair or by one at $A$ since the direction
then fixes $P$. Use finiteness at each fixed stage and
connectedness. Thus $A$ is on the reflection of the
horizontal in this line. This proves the local line
assertion on passing to the limit.

If $s$ ever decreases, choose a level strictly between
the higher and lower heights and a component strictly
above it ending before the lower height and containing
the higher position. Both ends have that level.
Throughout the component the local line assertion holds.
Overlapping intervals force a single line, impossible
with these ends. Thus $s$ is nondecreasing.

### Pinning the other passage

Let $p_-(h),p_+(h)$ be the least and greatest abscissas
on $D$ at height $h$. The bound (62) holds with $p_-(h)$
by taking $r_0$ up to this value. Suppose on a time
interval of $Q$ that
$$
                w>p_+(h)-\sqrt{p_+(h)^2+h^2}.                \tag{64}
$$
Continue to assume $w\le0$ or, in the strictly increasing
case, allow any $w$ strictly below the bound of (61).
Work with heights $h$ well below the top of $D$.

At any such pin $Q$, (63) has odd degree. Let $c$ run
from zero to $p_-(h)$, and $r$ from zero to a position
above height $2h$. On the $r$ ends $H$ has opposite
strict signs. On $H=0$ we have $r>c$, and $R$ goes
from strictly negative on the $c=0$ face by (64) to
strictly positive on the other $c$ face. Indeed write
$$
             R=(c-w)(2r-c-w)+s(c)^2-h^2.
$$
Also $w+c-r<0$ on $H=0$ by hypothesis, so use the
negative ray with slack as before. At every root
$0<k=s(c)<h$ and $c>w$. The height $k$ is unique:
if it increases between roots then both $c,r$ strictly
increase, and $R$ strictly increases by increasing
$r$ first and $c$ second. The same fixed windows work
on a small pin interval, retaining the strict contacts
and the uniqueness of $k$ in the windows by compactness.

We claim $k$ is locally constant in this open test.
Take a link spanning an arbitrary short closed pin
interval with these margins, using W in $A,Q,C$.
On a common direction the line of $Q,C$ is fixed as
before. It has strictly negative slope since $c>w$
and $k<h$, so the nondecreasing graph of $D$ gives
only one $C$. On principal parts the genuine $P$
again gives a horizontal support. In the parallel
case $C$ has constant height. Otherwise $A$ uses
a vertical, so is fixed since $D$ is a graph.
The complementary level of $C$ is then
$(c-r)^2-k^2=\mathrm{constant}$ by the assignment
with origin $(r,0)$. This too fixes $C$, since $c<r$
and the graph is nondecreasing. Thus by uniqueness
the scalar $k$ is constant on the pin interval,
proving the claim.

With $w\le0$, a component of (64) cannot have its
left end at zero since $0<k<h$. At any other left end
the strict inequality must fail, by upper semicontinuity
of $p_+$. But at a limiting root with fixed $k>0$ the
abscissa $r$ is strictly greater than $p_+(h)$ there,
since $s(r)=h+k$. The value of $R$ at $c=0$ for this
$r,w,h$ is then positive by failure of (64), and
increasing $c$ to the limiting value only increases it.
This is impossible. We conclude that $Q$ lies in (60)
throughout a sufficiently short initial interval. The
image in (60) is a simple graph over the original
interval in the topological sense: on each horizontal
interval the first coordinate increases strictly. By
continuity the passage from zero contains its initial
subarc, as claimed.

For the last assertion let $s$ be strictly increasing.
Use the same proof on the larger open set given by (64),
$w<p(h)$ and $P$ strictly negative at the unique root
of (63). Here (63) before imposing the ray still has
the odd degree computed above, with unique root depending
continuously on the pin. The negative ray needs slack
only at the roots. This open set includes every point
satisfying (64) and strictly violating (61).
On each component $k$ is fixed, so $C$ is fixed.
Further, $Q$ is on one line of strictly negative slope:
in the principal cases $C$ is fixed and $A$ is fixed
as well, by strict increase and its horizontal or vertical
support. Then $h$ and $w$ are fixed, impossible on a pin
interval. Thus the common-direction lines apply and
agree by overlap. The height $h$ is strictly monotone
there by injectivity. A component cannot end at height
zero or at equality in (64), as before. Take the end with the larger height,
if both ends are in the window. At this end $h>k$ and
$w\le p(k)<p(h)$. Also $P$ stays strictly negative since
$w+p(k)-p(k+h)$ strictly decreases with increasing $h$.
Thus this end is impossible too. Only a component reaching
the far end of the window could remain, and it cannot
start at zero. Near zero the two alternatives (60) and
(61) are separated at every positive height, so just one
holds. $\square$

## 82. Rigidity of the bisector at a reflected visit

**Lemma.** Suppose $f$ has the following passages from the
origin, using the coordinates of §81.

* The negative horizontal ray continues on $f$ into
  $D^-(h)=(p(h),-h)$.
* There is also $D^+(h)=(p(h),h)$, and another passage
  into $x\le0$, $y>0$.

Here $p$ is continuous, strictly increasing, $p(0)=0$.
Then on an initial interval either
$$
             p(h)=h/\sqrt3
             \quad\text{or}\quad
             p(h)=\cot(\pi/5)h .
$$
In particular **all four** germs are straight. Their
angles in positive order are $-\theta,\theta, (\pi+\theta)/2,\pi$ with $\theta=\pi/3$ or $\pi/5$.

By §81 the extra germ is
$$
 Q(h)=(-d(h),h),\qquad
 d(h)=\sqrt{p(h)^2+h^2}-p(h).
$$
We use
$$
 \kappa=1/\sqrt3,\qquad m(h)=p(h)/h,\qquad
 g(x)=\sqrt{1+x^2}-x,\qquad d(h)=h g(m(h)).
$$
Thus $g(\kappa)=\kappa$, $g'(\kappa)=-1/2$.

### A pin test

Put $A=D^+(h)$, $C=D^-(k)$, $B=Q(h+k)$
and take $P=B+C-A$ on the negative horizontal.
Then $|A-B|^2-|A-C|^2$ is
$$
 R(h,k)=2[p(h)-p(h+k)]d(h+k)+2p(h)p(k)+k^2-p(k)^2 .
$$
Suppose
$$
 R(h,k_0)>0,\quad
 p(h)+d(h+k)>p(k)\quad (0\le k\le k_0).                    \tag{65}
$$
Take all heights sufficiently small compared with the
length of the ray.

Then $p$ is affine on a neighborhood of $h$. Moreover,
if (65) holds with arbitrarily small $k_0$ at the same
$h$, this affine function has zero intercept.

Indeed continue $C$ a short way onto the negative ray,
using its $f$ passage. The residual there after midpoint
is $2p(h)c-c^2<0$ at abscissa $c<0$. Vary the height
of $B$ independently to bracket $h+k$ throughout, using
$k=0$ on this extension. Use a genuine negative ray
traversal with slack for $P$, by S as in §81. The
degree after pinning $A$ is odd by eliminating these
two variables. There is uniform boundary clearance and
positive area at the roots, since $A$ and $P$ differ in
height, and $B$ is strictly higher than $C$. Keep the
same windows over a small pin interval.

Use the local line argument of §81 for this test with
$B,C$ in the role of $Q,C$ there. A spanning link
cannot use one principal assignment, since $p$ varies
strictly and $P$ is genuine horizontal. Thus the line
of $B,C$ is fixed, and $A$ follows the reflection of
the horizontal in it. Since the graph of $p$ is not
parallel to the horizontal, the intercept of its line
is the intersection of this fixed line with the horizontal.
At the original pin a witness has $0\le k\le k_0$ since
the residual is strictly negative on the extension.
As $k_0\downarrow0$, $C\to0$ and $B\to Q(h)$.
The intercept, unique by overlap of the pin intervals,
must be zero. This proves both assertions.

### Slopes near zero

If $N=\limsup_{h\downarrow0}m(h)\ne\kappa$, the graph
is an initial straight ray. Indeed
$$
              R(h,h)=(p(h)+d(2h))^2-3h^2 .
$$
For finite $N$ use $N+2g(N)>\sqrt3$ by strict convexity
and the derivative at $\kappa$. Thus for some $c<N$,
at all sufficiently small $h$ with $m(h)>c$, (65)
holds with $k_0=h$. For infinite $N$ take $c=\sqrt3$.
On each component of this open set $p$ is affine, so
$m$ is monotone. No component can have both ends interior,
where the end values of $m$ would be $c$. Hence a
component starts at zero. This proves the straight
assertion by continuity of $p$ there.

Now suppose $N=\kappa$. For almost every $h>0$ small
we have
$$
               p'(h)\ge\min\{m(h),\,\kappa p(h)/d(h)\}.
$$
In fact at a differentiability point the limsup of
$R(h,k)/(2k)$ as $k\downarrow0$ is
$\kappa p(h)-p'(h)d(h)$. If positive, the pin test
gives $p'(h)=m(h)$. This proves the inequality.

In particular
$$
              m'(h)\ge -C(\kappa-m(h))_+/h
$$
almost everywhere, since $g$ is decreasing and smooth
near $[0,\kappa]$. On compact subintervals of positive
heights the singular part of the distributional derivative
of $m$ is nonnegative by monotonicity of $p$. On any
component of $m<\kappa$, $h^{-C}(\kappa-m(h))$ is
therefore nonincreasing. Thus if $m(r)<\kappa$, the
same strict inequality holds at every earlier height.
For every sufficiently small $h>0$ take $k_0=r-h$.
The horizontal margin in (65) follows from
$d(h+k)\ge\kappa(h+k)$ and $p(k)\le\kappa k$.
Also
$$
           R(h,r-h)\longrightarrow d(r)^2-p(r)^2>0.
$$
Thus $p$ is affine throughout an initial interval, which
would force $m$ identically $\kappa$ there. This contradiction
proves $m\ge\kappa$. Our derivative inequality now gives
$m$ nondecreasing. Unless we are done, we have
$m(h)>\kappa$ throughout and $m(h)\to\kappa$ at zero.

### A second test, with two positions on the bisector

Take
$$
 A=Q(y),\quad B=Q(z),\quad P=D^+(k),\quad C=D^-(h).
$$
Use $z$ as pin and impose $z=h+k+y$ by midpoint.
For $z>0$ small take the square $0\le y,k\le z/4$.
The remaining equations are
$$
 \begin{split}
 H&=p(k)+d(z)-p(h)-d(y)=0,\\
 T&=(z-y)^2+(d(z)-d(y))^2-(h+y)^2-(p(h)+d(y))^2=0 .
 \end{split}
$$
Here $T=|B-A|^2-|C-A|^2$. The degree is odd:

* At $k=0$, $d(z)-d(y)\le(z-y)g(m(z))<p(z-y)$.
  At $k=z/4$, $H>0$ since $H=2\kappa k+o(z)$
  uniformly.
* At $H=0$, $k=o(z)$, so $T<0$ on $y=z/4$ for small $z$.
  At $y=0$, still imposing $H=0$,
  $$
        T=k(k+2h)-p(k)(2p(h)-p(k))>0
  $$
  by $k>0$ and the slopes tending to $\kappa<1$.

For the original three equations take $h$ between $z/3$
and $2z$, eliminating the vertical midpoint equation
first. At every root $y,k>0$ and both diagonals are
nonzero. By N §§1–2 take positive families spanning
$\epsilon\le z\le z_0$ for a fixed small $z_0$, then
let $\epsilon\downarrow0$ by diagonal selection.
Their limit contains the total collision and a positive
member.

No limiting part on one principal assignment can contain
both the collision and a positive member. Indeed all
four positions move from zero and the supports stabilize
by N §2. The opposite pair $A,P$ tends to zero on rays
of directions $(-\kappa,1)$ and $(\kappa,1)$, neither
parallel nor perpendicular. This excludes distinct
parallels, one regular hyperbola through zero and the
zero pair of lines alike.

Consequently we are in the network alternative of N §3,
and the limiting set of aligned marks contains both the
collision and a positive member. To see this last point,
a witness outside the marked set joins it on one
limiting assignment. If the marks were empty the full
family would use a single assignment. The only
nonpositive member is the collision. These observations
give the assertion. Interpolate at each fixed stage and
pass to the limit. We obtain a continuum from zero to
positive $z$, in the four individual germ projections,
with one common direction at all positive members.
The interpolation preserves $y\le z$ by the order
assertion of N §3, or just by midpoint.
The box bounds divided by $z$ need not be retained.

On this continuum $z=h+k+y$ with all heights
nonnegative. At $z>0$ we have $B\ne C$, and $A=P$
would force $k=y=0$, impossible by $H=0$ since
$d(z)<p(z)$. Thus the direction of $B-C$, by taking
$z$ to zero, is exactly $(-\kappa,1)$. In particular
$k>y$ since $P-A$ points right and up. Put
$$
              a(h)=p(h)-\kappa h,\qquad b(z)=\kappa z-d(z).
$$
Both functions vanish at zero and are positive thereafter.
The direction and $H=0$ give
$$
       a(h)=b(z)\le a(z)/2,\qquad
       2\kappa k=a(h)+b(z)-a(k)-b(y).
$$
The inequality uses convexity of $g$ at $\kappa$.
Consequently for every sufficiently small $z>0$ there
is $0<h<z$ with
$$
             z-h\le a(z)/\kappa,\qquad a(h)\le a(z)/2 .
$$
Iterating gives a sequence tending to zero since $a$
tends to zero along it, yet its total decrease is at
most $2a(z)/\kappa=o(z)$. This is impossible.

Finally write $p(h)=h\cot\theta$ on the resulting
straight interval. If $\theta<\pi/3$, the first three
rays in the statement lie in an open semicircle and must
have equal successive gaps by the three-ray test of
Chapter X §1, using C Theorem 5 to choose a simultaneous
genuine scale. This gives $\theta=\pi/5$. If
$\theta>\pi/3$, the rays at $(\pi+\theta)/2,\pi,2\pi-\theta$
are in an open semicircle with unequal gaps. This excludes
that case and proves the lemma. $\square$

## 83. A reflected graph with a through side

**Lemma.** Keep $L\to D^-$ and $D^+$ as in §82, with $p$
strictly increasing. No further passage on $f$ from zero
has both coordinates strictly increasing on a short interval.
Here and below the short passages used as different arms
have disjoint time interiors. They may leave the same visit.

We use the two copies of $D^+$ in different **slots**, and
then replace just one by the putative additional graph. This
replacement is useful in the presence of arbitrarily small
returns to $D^+$.

### A consequence of the two meshes

We describe the continuation argument used twice in the
proof. Use closed parameter intervals for four positions,
with $A,P$ on graphs strictly increasing in both coordinates.
Suppose an odd pin degree for the three equations of
N §2 holds throughout a closed interval of pins on $P$,
with boundary clearance and both diagonals separated
from zero. We will allow the starting pin to tend to a
contact while the final pin stays fixed. At each fixed
starting pin use W with $A,P$ on the finer common stage,
$B,C$ on a coarser common stage. This uses the unordered
test of N §2, including when two slots follow the same
time chart. Take a connected first-limit family spanning
the pins by N §§1–2, keeping the bounds on the parameters.
Let the fine stage tend to infinity first, then the
coarse stage. Take a compact limit as the starting pin
tends to the contact.

Suppose the resulting witnesses over the contact have
$A=P$ and all such witnesses give just one plane tuple.
All other tuples have positive area, and at every positive
tuple $B-C$ has two strictly positive coordinates.
The limiting family contains a positive member. We claim
that the contact and some positive member can be joined
in the four individual graph or passage projections by
an aligned continuum on which **the line of $B,C$ is
fixed**, provided the following prohibition holds:

* No limiting connected part on one principal assignment
  contains the contact and a positive member.

Indeed use diagonal selection for the families with their
exact direction marks on the network subsequences. By N
§§2–3 and the prohibition, there must be a network, and
both the contact and a positive witness must belong to
the limiting marks. Otherwise the full family or a
limiting part from an unmarked witness to the marked set
is forbidden. This argument uses N §3's last
boundary-bumping observation, which needs a positive
area bound only at each fixed approximation. Thus the
limiting direction $e$ of $B-C$ has strictly positive
coordinates.

At the intermediate limit the direction of $B-C$ also
has strictly positive coordinates for all sufficiently
late choices of the two outer indices. Neither fine
slot has a segment perpendicular to this direction.
N §5 (two-mesh lemma, with $BC$ coarse) says precisely
that the centers of the limiting marks have constant
projection perpendicular to it. Passing to the last
limit gives the asserted common line on all the marks.
Interpolate the exact directions by N §3 and take
compact limits to obtain the conclusion. In detail,
at each fixed stage the enlarged continuum stays
between the extreme center coordinates of its exact
marks in that frame. Hence its limit still has the
common line. It suffices throughout to keep the
individual position projections. The equation
reflecting $A$ to $P$ in this line holds even at limits
of zero area.

### Two choices for the long slot

Write the further graph as $(q(h),h)$ with $q(0)=0$.
We use
$$
 A=(p(y),y),\quad P=(q(h),h),\quad B=(b(z),z),\quad
 C=(c(t),-k(t)),
$$
where $b=p$ or $q$. Take $c=t,\ k=0$ for $t\le0$ on
$L$, and $c=p(t),\ k=t$ thereafter on $D^-$. The first
two equations are
$$
 z=y+h+k,\qquad b(y+h+k)+c=p(y)+q(h).                        \tag{66}
$$
The second is strictly increasing on the left in $t$.
Use a fixed short interval about zero for $t$, so
short that the $z$ interval brackets the required sum
for all small $y,h$, with $z=0$ allowed at the lower
end of the box. Take $y,h$ much smaller, to ensure
strict bracketing also in the second equation. Thus the
two equations give unique continuous $B,C$.

First suppose arbitrarily small positive $u$ are
contacts $p(u)=q(u)$. Choose one with an open interval
of noncontacts immediately to one side, by total
disconnectedness of the common image and compactness.
Use both choices of $b$ in turn. At $y=h=u$ the vector
$B-C$ is strictly positive in both coordinates since
$z\ge 2u$, $b(z)>p(u)$ and $c<p(u)$. Keep this
property in short windows. Use a $y$ interval
bracketing $u$, then vary the pin $h$ inside a much
smaller interval on the gap side. On the two $y$
ends $P-A$ is strictly positive and strictly negative
respectively in both coordinates. This gives odd
degree for the three equations, first replacing
$(P-A)\cdot(B-C)$ by a linear sign change in $y$,
then using the two strict bracketings in (66). There
are no degeneracies for gap pins. At $h=u$ the only
solution has $y=u$ by strict increase of $p$, so only
the one contact tuple occurs.

To check the prohibition at this tuple, a nonconstant
part reaching positive area must stabilize on one
assignment by N §2. Parallels are impossible at
$A=P$. For a regular branch through this position the
tangent must be perpendicular to $B-C$, by taking
the chords $P-A$ approaching the contact. But then
neither of the two strictly increasing graphs can move
there on this branch.
 For the zero pair of lines,
a single moving slot would likewise have a forbidden
slope. Two moving slots would require perpendicular
intervals, both with strictly positive slope. This
verifies the prohibition.

We obtain, for each choice of $b$, a line through
the contact reflecting the same two graph germs there
into one another. Indeed the $P$ projection contains
an initial interval on the gap side, and the $A$
positions are determined by equality of projection
onto $e$. They move to the same side of the contact
in height since $e$ is strictly positive. The line
is unique: a chord from the contact to any one such
$P$ position must reflect to the chord of the same
length on the corresponding $A$ germ, which is unique
by strict increase in both coordinates.

But now $C$ is the same fixed point in both tests.
Its passage meets this positive-slope line in at most
one point. Consequently $B=A+P-C$ traverses a common
nontrivial interval in the two tests. This contradicts
nonrepetition of subarcs on the two graphs.

### A whole punctured interval without contacts

It remains to use $b=p$ alone, with $h$ decreasing to
zero in an interval without positive contacts. Take
$0\le y\le r$ with $r$ small and fixed, and $h$ much
smaller. At (66) the vector $B-C$ is strictly positive
in both coordinates since $z>k$ and $c\le p(k)$.
Thus $y=0,r$ give opposite strict signs as before,
and the degree conclusion holds. At $h=0$, $y>0$
would give $C=0$ and $B=A$, impossible. So the only
limiting contact is total collision.

No assignment through this collision is possible.
Both $A,P$ would have to move. Distinct parallels
cannot meet. A regular branch through zero has at
most one germ strictly in the first quadrant in these
supports, so the two graphs would share an interval.
Perpendicular lines are again impossible.

The resulting fixed line of $B,C$ through zero has
strictly positive slope, so $C=0$ throughout. Hence
$B$ traces a nontrivial initial straight interval of
$D^+$ there. Since $A$ is on the same graph,
arbitrarily small positive members have $A$ on this
line too, giving $P=A$ by reflection. This contradicts
the absence of contacts. More explicitly, the enlarged
continuum projects to a whole interval of small pin
heights $h$ starting at zero. At $h=0$ the midpoint
and orthogonality equations still force total collision,
so these positive-height tuples become arbitrarily
small. This proves the lemma. $\square$

## 84. A further arm disjoint from the reflected graph

**Lemma.** Keep the hypotheses on $L,D^-,D^+$ in §83.
No further $f$ passage $P$ from zero stays strictly in
$x,y>0$ and misses $D^+$ on a punctured initial interval.
There is no monotonicity hypothesis on $P$.

Write $P=(w,h)$, parametrized by time. Repeat (66)
with $q(h)$ replaced by $w$, $b=p$, and the last
test of §83 with $y$ from zero to a fixed $r$.
All strict comparisons, the contact at total collision
and the prohibition on one assignment hold verbatim.
For the latter, a nonconstant $P$ occupying an interval
on an assigned line or regular branch would still use
a whole germ in the open quadrant. We obtain a network
with limiting exact marks at zero and at a positive
tuple. Write
$$
 e=(\alpha,\beta)=(\cos\phi,\sin\phi)
$$
for its limiting direction of $B-C$, strictly in the
first quadrant by the positive mark. Use coordinates
$\xi(X)=e\cdot X$, $\eta(X)=(-\beta,\alpha)\cdot X$,
also writing just $\xi,\eta$ for the center coordinates
of an aligned tuple.

### Retaining the countable lines

In this case a perpendicular segment in $P$ is not
excluded in advance. We claim we still have a continuum
from total collision to a positive member, with
individual slots in their original passages, satisfying
$$
 \xi=\xi(P)=\xi(A),\quad
 \eta=\eta(B)=\eta(C)=(\eta(P)+\eta(A))/2,
$$
on which $(\xi,\eta)$ lies on a **countable union**
of coordinate lines.

Keep the two-mesh order of §83 with $AP$ fine.
In this argument the limiting direction is **exact**
for all sufficiently late intermediate limits by N §4.
Indeed otherwise diagonal selection would yield
networks of different directions converging to this
same family with nonconstant plane tuple and a positive
member. The direction is understood as directed, with
the indicated order of $B,C$.

At an intermediate limit keep the exact marks and
the interval of their $P$ times. Every intervening
time has an aligned tuple in the individual projections
by N §3. Its center coordinates are uniquely determined
by that time, since $A$ on its graph is determined by
$\xi(P)$. On the marked times the center is on a
countable union of coordinate lines by N §5. The same
holds over the gaps as in N §7. To recall the argument,
inside each gap use the two sides of the marked set
to get a bridge avoiding the exact directions at the
approximating stages. The two witnesses span the gap.
The interpolation on this single assignment in N §3
has center moving on one coordinate line. Thus the
uniquely determined centers over the gap use that
line.

Pass to the final limit, from time zero to a positive
marked time on $P$. Every interior time belongs to
some such intermediate interval. Its center coordinates
are unchanged there, since the direction is exact
and both fine projections already use $f$. Union over
the sequence of intermediate limits, adding the
endpoints. This proves the countability claim. For
clarity, availability of the four positions at every
time in the final interval follows by compact limits
of the individual interpolations, or N §3.
The tuple there is unique: $C$ is determined by
$\eta(C)$ since that coordinate strictly decreases
on $L\to D^-$, and then midpoint gives $B$. Thus
the resulting tuples form a continuum as claimed.

### A monotonicity on the doubled interval

Index it now by the height $z$ of $B$. This too
determines the tuple uniquely, since $\eta(B)$
fixes $C$, then $\xi$ fixes $A$. In particular we
have a full interval from zero in $z$. Write
$$
 \eta=-\beta p(z)+\alpha z=-\beta c-\alpha k,\qquad
 2\xi=\alpha p(z)+\beta z+\alpha c-\beta k.
$$

When $\alpha\ge\beta$, $\eta$ is nondecreasing in
$z$. Indeed on any drop between two increasing $z$
values,
$$
 2\Delta\xi\ge
 \alpha\Delta p+\beta\Delta z+(\beta/\alpha)\Delta\eta
 =(\alpha-\beta^2/\alpha)\Delta p+2\beta\Delta z>0,
$$
since $c,k$ are nondecreasing when $\eta$ drops.
First hits of all intermediate $\eta$ levels on the
drop give uncountably many pairs with $\xi$ strictly
increasing and $\eta$ strictly decreasing, contrary to
the countable lines. Likewise when $\alpha\le\beta$,
$\eta$ is nonincreasing. On any rise use
$$
 2\Delta\xi\ge
 \alpha\Delta p+\beta\Delta z-(\alpha/\beta)\Delta\eta
 =2\alpha\Delta p+(\beta-\alpha^2/\beta)\Delta z>0 .
$$
In both cases $\xi$ is nondecreasing. A drop would
again give uncountably many pairs with both coordinates
strictly ordered, since between any two equal values
of $\eta$ the value of $\xi$ strictly increases.

The coordinate $\eta$ cannot vanish at any positive
$z$. Otherwise it is constant from zero, forcing $C=0$
and $D^+$ initially straight in direction $e$. Then
$A=P$ as at the end of §83. This is impossible, since
at pin time zero the tuple is total, while at all
positive times in this test $P$ misses $D^+$.

### The two signs

Suppose first $\eta>0$. Then $C=(c,0)$ with $c<0$,
and $z=h+y$. Since $z>y$,
$$
 \eta(P)=2\eta(B)-\eta(A)\ge\eta(A)
$$
by monotonicity and the use of $D^+$ in both $B,A$.
The inequality is strict since the two positions differ
and $\xi(P)=\xi(A)$. Thus $w<p(y)<p(h)$.
This lies in exactly the enlarged open test at the
end of §81: the pin there is our $P$, the two graph
contacts there are our $B,A$ in that order, and its
horizontal output is $c<0$. The two equations (63)
hold by the rhombus conditions. That proof excludes
this open set on a short initial interval. This
rules out $\eta>0$.

Suppose now $\eta<0$, so $\phi>\pi/4$ and
$C=D^-(k)$ with $k>0$. Here $k$ is continuous
nondecreasing from zero and covers a full initial
interval. Apart from countably many values of $k$,
these values are covered by interiors of intervals
on which $\xi$ is constant in $z$. Indeed discard
the countable list of $\eta$ levels in the coordinate
line cover. Every other value is attained with
$\xi$ in the remaining countable list, and the
preimage of each such $\xi$ is a closed interval or
a singleton. Discard their end values of $k$ too.
On a constant $\xi$ interval the parameter $k$ is
strictly increasing, by the formula for $2\xi$.

For two increasing $z$ in such an interval, the
corresponding chords of $B,C$ are reflections of
one another in the line $\xi=\mathrm{const}$.
Let $\theta_z$ denote the angle of the $D^+$ chord,
and $\theta_k$ that of the $D^+$ chord at the
corresponding two heights $k$. Both are in
$(0,\pi/2)$. Reflection of the angle $-\theta_k$
gives
$$
             \theta_z=\theta_k-(\pi-2\phi).
$$
Thus a lower bound $\gamma$ on all $D^+$ chord
angles on a sufficiently short initial interval
improves to $\gamma+\pi-2\phi$ on the interiors
of the corresponding $k$ intervals.

This is impossible if the new bound is at least
$\pi/2$. Otherwise the new bound holds across the
entire shorter interval from zero. In fact the
continuous function
$$
               p(k)-k\cot(\gamma+\pi-2\phi)
$$
is nonincreasing in each of the indicated open
intervals. A rise would have uncountably many
first hits of intermediate levels, all outside
these open intervals, which is impossible.
Starting at $\gamma=0$ and iterating gives the
contradiction. $\square$

## 85. An outward or vertical approach at a direct entry

Use the frame of §82. Here is a complementary test in the
case of nonpositive abscissas. Write $d=2r>0$. Assume:

1. There is a passage $L\to D^-$ on $f$, with $L$ the
   negative horizontal ray through $(-d,0)$ in its interior.
   There are also passages $D^+$ and $A$ on $f$, where
   $$
     D^\pm=(p,\pm h),\qquad A=(d-p,-h)
   $$
   follow the same parameters up to homeomorphism.
2. The graph starts at $(p,h)=(0,0)$, with $h>0$ thereafter.
   We assume $p\le0$ with negative values arbitrarily near
   the start. For some $S>0$ the functions
   $$
             G=h^2+2dp-p^2,\qquad
             J=h^2+dp-p^2+2Sh
   $$
   are nondecreasing.
3. A further passage $Q=(w,y)$ on $f$ at the other end of
   the visit $D^+$ starts at zero, using a different time
   side from each displayed arm.

No genuine traversal through $(-d,0)$ is needed.
**Restriction (§§85–88).**
$Q$ must meet $D^+\cup D^-$ arbitrarily soon off the
origin, and all such contacts sufficiently near the
start have $w=0$. Moreover $w\ge0$ on the short passage.

Use $t=p+\ell h$ as a parameter with
$0<\ell<\min(1/4,2S/d)$. It is strictly increasing after
shortening, by expressing its increments as positive
combinations of the increments of the two displayed
controls at their chord midpoints. Simultaneous constancy
would be a pause. Write $p_t,h_t$ for this parametrization.

Since $G\ge0$, $|p|\le h^2/(2d)$ and $h_t\sim t/\ell$.
We may also take
$$
                       J_0=h^2-p^2
$$
nondecreasing. In fact on each component of $p<0$
apply M[†](#ref-mirror-turn) to $D^\pm$ with the
departure at zero and the genuine output $2p$ on $L$.
If the component starts at zero, $J_0>0$ gives the
direction. If zeros accumulate, end our interval at a
zero and compare the two ends of each gap: on the
zero set $J_0=(t/\ell)^2$.

### The two horizontal outputs

One has the sharper bound
$$
                        G\ \ge\ 2p^2,                         \tag{67}
$$
strict at arbitrarily early parameters.

Indeed translate $D^-,A$ onto $L$ with the common left
shift $l=\sqrt{(d-2p)^2-h^2}$. The outputs are
$p-l,d-p-l$. In a strict violation the latter is
negative and the former is strictly below $-d$ since
$p<0$. They are both inside genuine punctured
intervals. This is impossible at regular heights
by the same two-output test as in (62). The inequalities
extend by continuity, also across horizontal intervals:
there $p$ is increasing and the quantity $G-2p^2$ is
increasing.

For use below, if $K$ has also a positive horizontal ray
at zero, the same test shows that on the initial interval
one of the two equations
$$
             h^2=-2dp+3p^2,\qquad h^2=-6dp+3p^2              \tag{68}
$$
holds identically. These are the only two ways an output
can equal $0$ or $-d$ respectively. For precision, the
regular-height points are dense outside the interiors of
horizontal intervals, except possibly for endpoints of such
intervals, where the assertion holds by one-sided limits.
At positive height the two branches are separated. A
horizontal interval can only switch from the more negative
to the less negative one, by strict increase of $p$.
There is at most one such switch. Indeed between any
two switches one would have to switch the other way,
by continuity applied to the fraction of the distance
between the two branches. Shorten before it.

To prove strictness somewhere in each initial interval,
suppose instead that the first equality in (68) holds
throughout. Use height parameters and write $p=p(h)$
for its smooth negative solution. Pin
$P=(p(u),-u)$ on $D^-$ at a short positive height. Take
$B=(v,-b)$ on $L\to D^-$ near zero, $A$ as above and
$C$ on a genuine horizontal interval strictly below
$-d$ in abscissa, with $A+C=B+P$. At midpoint roots
$a=u+b$ where $A=(d-p(a),-a)$, and
$$
 C_x=-d+v+p(u)+p(u+b),\qquad
 F=(v-p(u))(2d-2p(u+b)-v-p(u))+b^2-u^2=0
$$
is the remaining equation. At $B=0$, $F=0$ by the
assumed equality. On $L$ it is strictly negative nearby,
and on $D^-$ the derivative in $b$ there is
$2p(u)p'(u)>0$. Thus use a small two-sided interval for
$B$, with both other coordinates bracketing as prescribed.
There is odd degree and the only roots are at $B=0$,
with separated diagonals. These checks persist in a
short pin interval.

Use N §§1–2, with $A,B,P$ on W. A limiting family on
one assignment forces the moving $A$ horizontal or
vertical since $C$ moves horizontally. In a network
the common line of $B,P$ is fixed as in §81: the three
nongenuine slots are separated from the possible origin
of a zero pair with $C$ horizontal, and $A$ is off the
horizontal. More explicitly the origin of that pair
would have abscissa near $d$, so neither $B$ nor $P$
can be there, and $A,C$ have different heights and
different abscissas. Thus M §3 excludes the attachments,
also for $B$ near zero. Hence $P$ would have to follow
a line. Both alternatives contradict (68). This proves
the strictness assertion.

### Sides of the folded graph

For any position $P=(w,y)$ near zero put $H=|y|$,
$s=w+\ell H$. If $s>0$, call it **right** when
$H<h_s$, **left** when $H>h_s$. Put positions with
$s\le0$ other than zero on the left. These are the two
open sides of the folded graph of $D^\pm$.
A left position has $w<0$. The position $Q$ cannot
be on $L$ off zero by S, and cannot be left with $y<0$.
Indeed the latter open sector is separated from $D^+$
by $L\to D^-$ in a small neighborhood. In the lower
half-plane use coordinates $(x+\ell |y|,|y|)$ to
see the separation by a simple crosscut. Passage from
$D^+$ through its visit at zero to such a point in
$Q$ would cross that crosscut stably, impossible on
the simple stage circuits, just as in S §1. Here the
two indicated visits use disjoint small time windows.

## 86. The upper left sector

We use two local comparisons with $A+C=B+P$,
$C$ a genuine negative horizontal near zero and $P$
a pin on $Q$. We reuse letters locally. At midpoint roots the
remaining test is $|A-P|^2-|A-B|^2=0$. In both comparisons
$A,P$ are strictly off the horizontal, $A,C$ have different
abscissas and $B,P$ have opposite height signs, except for a
specified possible endpoint height zero of $B$ dealt
with below. Thus we may
use the three alternatives of S §4, with coordinates
interchanged, as in M §3. On a connected limiting family
spanning a short pin interval one has

* horizontal parallels, so each height is constant,
* $A$ vertical, say at $e$, and
  $B,P$ on a level of
  $$
                        F_e(x,y)=y^2-x^2+2ex ,
  $$
* or $B,P$ on one line, with $A$ on the reflection of
  the horizontal in that line.

To be explicit, a moving principal part at a fixed
stage moves $C$ horizontally since it is genuine.
In the zero-pair case neither $A$ nor $C$ can be
the origin, nor can either other slot when
both are off the horizontal. This excludes an attachment
by G §§5–6. Otherwise the fixed direction and a
gate in $B,P$ specify their line, and a gate in $A$
also specifies it since it fixes $C$. There are only
finitely many choices at the stage. This gives the
three alternatives by connectedness and passage to
limits. They apply to any compact inner pin interval
admitting a single box and uniform strict margins,
by N §§1–2. In particular overlapping pin intervals
put the whole open piece on a single line or irreducible
conic. Use injectivity on that support by S §1.

Take $P=(w,H)$ in the upper left, $H>0$.
Temporarily omit
$$
                 E=\{w=-H,\quad p_{\ell H}=0\}.
$$
Let $A=(p_a,a)$ on $D^+$ and $B=(v,-b)$ on
$D^-$, writing a subscript $a$ on $p$ here for
the position at the chosen **time** of height $a$.
The equations are
$$
 a+b=H,\qquad C_x=w+v-p_a,\qquad
 (v-w)(2p_a-v-w)-a(2H-a)=0.                                 \tag{69}
$$
Use fixed short terminal cuts of both $D$ arms
above the pin heights. Start $A$ at zero. If
$s>0$ start $B$ at parameter $s$. On that
face when $a+b=H$ we have $a>0$, $v-w=\ell a$,
so the last residual is negative since
$2p_a-v-w\le 2\ell H$. When $s\le0$ instead
begin $B$ on the negative horizontal well to
the left, with $b=0$, using the passage
$L\to D^-$. Take the starting abscissa fixed
and the pins sufficiently small. Again the
residual is negative there. On $a=0$ when
$b=H$ it is $w^2-v^2>0$, since $w<v\le0$
by the parameter restriction.

This is odd degree by winding in the two coordinates:
the height equation changes sign on the starting
$B$ face and all its zeros there have negative
last residual, while all its other boundary zeros have
positive residual. At roots $a>0$ and $v>w$. For $b>0$
the latter follows from the time cut, and if $b=0$
use $p_a-w>0$ and
$(p_a-w)^2=(p_a-v)^2+H^2$. Thus $2p_a>v+w$
and $C_x<p_a\le0$. This validates the horizontal
elimination with slack, and the diagonals are nonzero.
As usual use the same cuts near each pin, after checking
the strict margins.

In (69) the attachment exception would require
$b=0$, $v=p_a$, $w=p_a-H$. Since $E$ is omitted,
such a $B$ lies in the pure negative horizontal.
But at an attachment there the $B$ germ must move
on the inclined line of $B,P$, by G §5. The same
exclusion holds for limiting attachments of G §6a
by purity in an open neighborhood and the separation
of the inclinations from horizontal. Thus the three
alternatives apply.

The inclined lines for $P$ have the form
$$
                  w=e-\lambda H,\qquad
                  v=e+\lambda b,\qquad
                  \lambda>0,\quad e\le0 .
$$
In the second alternative $e=p_a\le0$, and
$w<e$ since $2p_a>v+w$. Even a line on a zero
level has the indicated negative slope in the
$(H,w)$ graph. In particular only the horizontal
case has constant $H$.

Consider an open piece off $E$ on this left side.
Apart from a possible end at the far cutoff its ends
are zero, points of $E$, or points of $D^+$.
There cannot be an end at zero: a horizontal cannot
reach it, a level through zero would require $e=0$
since $w<e\le0$, and hence $w=-H$. On a network
line through zero $e=0$ implies $v=b=0$, and reflection
would put $A$ on a line through zero. Since then $a=H$
and $p_a=O(H^2)$, it must be vertical, again giving
$w=-H$. But on that diagonal either description requires
$b=v=p_a=0$ by (69), the line identities or the common
level. Thus it is in $E$. Nor can both ends lie in $E$
since the only possible support through two such points
is that same diagonal.

If one end is a graph contact, a network line has
$\lambda\le |w_i|/H_i=O(H_i/d)$ there by $e\le0$,
writing $i$ for that contact. A zero-level line
$w=e-H$ cannot reach the contact. Take the end of
larger $s$, necessarily a graph contact $2$ (points
of $E$ have $s<0$). In the line case $H$ increases
toward that end since $\lambda<\ell$, or is constant
on a horizontal.

Near this end restrict the $B$ parameter in (69) to
$[s,s_2]$. The new last face has height sum greater
than $H$, except on a horizontal at $a=0$, where
$w<v$ and the residual is positive. Thus the degree
still applies. Here and below cuts depending continuously
on a pin may be used on a compact inner interval:
each pin determines its own interval in the original
slot parameters. Boundary clearance is uniform by
compactness. With the pin fixed the degree is unchanged
and using that pin parameter for the fourth equation
still computes the product degree, or one can linearly
rescale the varying intervals.

As the pin tends to contact $2$, $b\to H_2$ and
$v-w\to0$. This contradicts the fixed positive
$\lambda$. In the horizontal case take compact pin
intervals from a fixed interior pin near this end
toward the end. The height $b$ is constant on each
witnessing family and tends to $H_2$. At the fixed
pin this implies $a=0$, impossible by the strict
face checks.

For a nonlinear level, an $E$ end and a graph contact
$i$ are impossible: one has $|e|\le |w_i|\le H_i^2/(2d)$,
but then $-2eH_E$ cannot equal
$F_e(w_i,H_i)\ge H_i^2-w_i^2$.
Only two graph contacts remain. Along the level
$dw/dH=H/(w-e)$, strictly negative with large
absolute value between the two contacts (by the
endpoint bounds and the level equation). Thus $w$
increases to contact $2$ and $H$ decreases.
If $e=0$, the graph between the two contacts has the
same constant $J_0$ by monotonicity, so covers this
same arc since $p\le0$. This is impossible.

If $e<0$ use the same restricted window $[s,s_2]$.
On its final face when $a+b=H$, (69) has last
residual $2(p_a-e)(w_2-w)>0$ near the end since
$a=H-H_2\to0$. Hence the degree applies and forces
the same conic, in particular $p_a=e$, impossible
since all its witnesses have $a\to0$.

There is no initial interval in $E$: it would
give $p=0$ on an initial interval. A nonconstant
passage on the ray in $E$ is injective. Also $E$
has no nonzero limiting point on $D^+$. Thus there
are no upper left positions sufficiently early.
Indeed on a left excursion with both ends retained,
any component off $E$ would have just the excluded
types of ends. A passage entirely in $E$ would have
both ends at zero. At most one component can reach
the far cutoff, and it cannot start at zero. The
same argument on its prefix excludes even accumulation
of $E$ on the initial side of that component.

## 87. The narrow right side with negative abscissa

There is an additional local degree on this side that
does not require a genuine passage through $-d$.
Take a right pin $P=(w,-H)$ with $w<0$,
reflecting the local test in the horizontal if needed.
This time both $A=(p_a,a)$ and $B=(p_b,b)$ are on
$D^+$. Use $A$ from the start to a fixed small cut
with height above all possible $b$, and $B$ with
parameter from $0$ to $s$. We have
$$
 b=a+H,\quad C_x=w+p_b-p_a,\quad
 F_{p_a}(p_b,b)-F_{p_a}(w,H)=0 .                              \tag{70}
$$
On $a=0$ when $b=H$ one has $p_b<w<0$ by the
time cut, so the last residual is negative.
On the final $B$ face on the height equation
$a>0$, $p_b=w-\ell a$, and the residual is
$$
                 a[2H+a-\ell(2p_a-p_b-w)]>0 .
$$
Here $|w|<\ell H$ and $|p_b|\le b^2/(2d)$.
There are no other boundary hits of the height
equation. This gives odd degree as in (69). At roots
$p_b<w$ by $b>H$ and the time cut, hence
$2p_a>p_b+w$ by (70), giving $C_x<p_a$.
The three alternatives of §86 apply.

### The remote test

Return to the original orientation and put
$P=(w,y)$ for either sign of height. In this test
$A=(d-p_a,-a)$ on the remote passage and
$B=(p_b,-b)$ on $D^-$. The equations are
$$
 b=a+y,\quad C_x=-d+w+p_b+p_a,\quad
 F_{d-p_a}(p_b,b)-F_{d-p_a}(w,y)=0 .                         \tag{71}
$$

Take any sufficiently early cutoff $T$ for $B$
with $G>2p^2$ there. Use the parameters $[s,T]$
for $B$ and a fixed initial interval for $A$
reaching a greater height with slack. Pins on the
right are taken sufficiently small. The same
boundary count works for all $w$ on that side.

* On $B$ at $s$, $b>H$ and $p_b-w=-\ell(b-H)$,
  so the residual is strictly negative there on
  the height equation. At $a=0$ it is positive
  at height-equation roots since $b=y$ forces $p_b>w$.
* At the final $B$ cut the residual is positive.
  Indeed at the limiting pin $w=y=0$ we have
  $a=b$, and it is $G(p_b,b)-2p_a p_b$. If
  $p_a<p_b$, then $G(p_a,a)\le G(p_b,b)$ and
  $2p_ap_b<2p_a^2$ unless $p_a=0$, excluded in
  this comparison. Otherwise use the strict
  inequality at $T$.
* On the height equation roots satisfy
  $$
             (p_b-w)(2d-2p_a-p_b-w)=H^2-b^2 .
  $$
  Thus at simultaneous roots $b>H$, since
  $p_b+\ell b>s$ and the coefficient in
  $p_b-w=-(b-H)(b+H)/(2d-2p_a-p_b-w)$ is
  small compared with $\ell$. In particular
  $a>0$ and both diagonals are separated.

For $w<0$, $C_x<-d$ so again use a genuine interval.
The alternatives of §86 apply equally to (71).
In the conic case its center is at $d-p_a\ge d$,
but (70) would require it to be at $p_a\le0$.
Thus no open nonlinear piece is possible.

### Finishing the negative-abscissa test

An open component with $w<0$ on this side thus
uses a horizontal or
$$
                     w=e+\lambda H,\qquad \lambda>0
$$
by (70): the line through $B,P$ has
$\lambda=(w-p_b)/(b+H)>0$. The line $w=p_a-H$
of a zero level in (70) is impossible since
$w>-\ell H$.

The position at the smaller $s$ end, if retained,
must be a contact $1$ with $D^\pm$ and $w_1<0$
since $w$ strictly increases with $s$. Use (70)
again near this end with $B$ restricted to $[s_1,s]$.
On the new starting face $b=H_1\le H$, with
equality possible only in the horizontal case.
When $a=0$ there the last residual is still
negative by $p_b=w_1<w$. Thus the degree still
applies. At these roots as the pin tends to contact
$1$, $a\to0$ and $p_b-w\to0$. The fixed positive
$\lambda$ or a horizontal is impossible exactly
as in §86. The possible one component reaching the
far cutoff cannot start at zero either. This rules
out all early right positions with $w<0$.

By §86 and §85 there are now no sufficiently early
positions with $w<0$: the noncontacts are excluded,
and all sufficiently early neighborhoods on $Q$
contain noncontacts by total disconnectedness of
the common image, S §1. Thus every early contact
is at $p=w=0$.

## 88. A right arm from the origin without contacts

Assume now that a subpassage on $Q$ from zero
has $w\ge0$ and is disjoint from the folded graph
on a punctured initial interval. It is right by
definition. We show this is impossible. This suffices
to obtain contacts off zero arbitrarily soon:
otherwise take any short component off zero and
start at its near end. No further hypothesis is
needed on the shape of the subpassage.

Use (71) with the horizontal slot $C$ on the
walk through $-d$, genuine away from shrinking
neighborhoods of $-d$ as in S §3. Recall the
construction. Trim the stage passage there at
generic positions on the two sides of $-d$ at
distances between $\epsilon$ and $2\epsilon$.
Use it in this middle portion, joining to actual
horizontal traversals extending out on each side
by shrinking joins at the chosen two positions.
Choose $\epsilon\to0$ slowly, using purity on the
punctured intervals and W §1 at each stage.
The middle portion stays within $O(\epsilon)$
of $-d$. Horizontal elimination in the degree
is justified as in S §3, first projecting, then
straightening with bracketing ends. Thus (71)
has odd degree in each compact inner pin interval
sufficiently near zero, also for $w\ge0$.

We can and do choose $T$ in (71) so early that
$$
             b/(2d-3p_b)
$$
throughout the $B$ window is smaller than the
absolute value of $dw/dy$ on any initial oblique
line germ of this subpassage. This concerns at
most one fixed nonzero number. If the passage starts
horizontally, there are no horizontal intervals
of $D$ near zero by (68). As always fix the pin
window after these choices.

Take connected fixed-stage families across the
pin interval from a positive time tending to zero
to a fixed final time, by N §§1–2. Use diagonal
selection, keeping the positive area margin for
each fixed starting time first. The limiting
continuum contains a witness over the start of
the passage. At any such witness,
$$
 a=b,\quad p_a=p_b,\quad G(p_b,b)=2p_b^2 .
$$
Indeed this follows from (67) as in the final
face of (71), with equality allowed.

We claim the limiting continuum contains the
tuple
$$
                B=P=0,\qquad A=(d,0),\quad C=(-d,0).
$$
If not, the witnesses at pin time zero have $b$
bounded below, $p_b<0$ by (67) with equality there,
and $C_x=-d+2p_b<-d$. By compactness the part
over all sufficiently small pins stays in the
genuine horizontal regime, also at the approximating
stages. Restrict the fixed-stage families to
connected parts spanning an interval from their
initial pins to one small fixed pin time and
confined between these times. Apply the three
alternatives of §86. This is legitimate even
if $P$ is on the horizontal since the possible origin
of a zero pair is at abscissa near $d$, separated
from both $B,P$, and $A,C$ differ in both
coordinates with slack. The direction argument
for the line of $B,P$ uses that $A$ is strictly
off the horizontal.

A conic alternative through $P=0$ would require
$F_{d-p_a}(w,y)=0$ with $w\ge0$, impossible near
zero except at zero. The horizontal alternative
would require $B$ moving horizontally, or fixed.
If $B$ is fixed, $A$ of the same fixed height
must also be fixed since (68) applies. This
precludes an assignment by the three moving slots
rule of N §2. Finally a line for $P$ through zero
and $B$ has $dw/dy=-p_b/b=b/(2d-3p_b)$,
excluded by the choice of $T$. This proves the claim.

There is no limiting part on a single assignment
joining the specified tuple to a positive member.
Indeed $A,B$ would both have to move, since $a,b>0$
at any other tuple. Thus both use initial intervals
of $D$ up to reflection and translation, and neither
can be a line: their tangent lines at zero height
are vertical, but $p$ is negative arbitrarily early.
The moving supports stabilize by N §2. Hence $A,B$
would use nonlinear conics, forcing $C$ stationary
since it lies on a horizontal. Now $P$ must move
on the same conic as $B$ by N §2. This conic has
a vertical tangent at zero and nonzero curvature.
It bends strictly to the left there by the sign
of $p$, so cannot admit any such motion of $P$.

In a network, by N §3 a witness off the limiting
exact marks joins them on a single attached
assignment. Thus the specified tuple must be a
limiting exact mark. The common direction of
$A-C$ must be horizontal. No other tuple of the
limit can have that direction since $a>0$ there,
so a positive witness would again give the excluded
assignment. This finishes the proof of the
restriction in §85. $\square$

## 89. Oscillation about the vertical in a height graph

Here are extensions of the preceding comparisons. Use
the same passages as in §85 but now suppose $p$ takes
both signs arbitrarily early. Retain the two controls
$G,J$, and assume also that
$$
                  h^2-2cp-p^2
$$
is nondecreasing for some $c>0$. The latter assumption
can also be replaced
by strict increase of $h$ and a bound
$$
        |p(h)-p(k)|\le M|h^2-k^2|
$$
for some fixed $M$. In fact the two controls with
abscissas $d,-c$ express $\Delta(h^2)$ as a positive
combination of their increments on a short initial
interval, by taking the chord midpoint in $p$. This
gives strict increase by absence of pauses, then the
bound as stated. Write $p(h)$ for this graph.

The conclusions are:

1. Every sufficiently early point $(w,y)$ of $Q$ satisfies
   $$
                         w\ge -p(|y|).                         \tag{72}
   $$
   Thus at contacts with the folded graph $p\ge0$.
2. Right gaps, on which $w>p(|y|)$, occur arbitrarily
   soon and none can start at zero. A positive-ordinate
   end of a right gap must have $w=p=0$.

We need no genuine traversal through $-d$ here either.

### The small-angle comparison

Put $H=|y|$ and first consider
$$
       w<-p(H),\qquad w\ne p(H),\qquad |w|<H/10.
$$
We have $H>0$ since a point on the horizontal off
zero cannot have negative abscissa by S. Use (69)
or (70) according as $\tau=\operatorname{sign}(w-p(H))$
is negative or positive, reflecting in the horizontal
if needed. No actual horizontal extension of $B$ is
used. In both cases set
$$
     b=H+\tau a,\qquad
     R=b^2-H^2+(p(b)-w)(2p(a)-p(b)-w).
$$
Take $0\le a\le H/2$ and bracket $b$ with slack.
The sign at zero is $-\tau$ since $R(0)=w^2-p(H)^2$.
At the other end it is $\tau$. Moreover $\tau R$
is strictly increasing: increments of $\tau b^2$
are at least $H\,\Delta a$, and the product has
Lipschitz constant $O_M(H^2)$. At its unique zero
$$
          |p(b)-w|\ge 4a
$$
by $|2p(a)-p(b)-w|<H/4$ and $|b^2-H^2|\ge aH$.
Thus $w-p(b)$ has sign $\tau$ since
$|p(b)-p(H)|=O_M(aH)$. The other factor
$2p(a)-p(b)-w$ is positive and at least $4a$
by the same estimates. Hence $C_x=w+p(b)-p(a)$
is negative and strictly below $p(a)$.
We have odd degree with the three alternatives
of §86.

On an open component of this test, the unique
heights $a,b$ are continuous. The pin support is
one line or one nonlinear conic. If it is horizontal,
both heights are locally constant. If it is inclined
and arises by reflection, the line of $B,P$ has
$|dx/dy|<1/4$. Its reflection of the horizontal
has $|dx/dy|>1$ and thus fixes $A$ by the Lipschitz
bound. A level line in the second alternative
cannot occur since $|p(a)-w|<H/2$. This gives
constant $a$ in the line cases. On a nonlinear
conic, $p(a)$ is constant and $b$ is constant,
since $F_{p(a)}(p(b),b)$ strictly increases with
$b$ by the same Lipschitz bound for small $p(a)$.

No component can end at $w=\pm p(H)$ off zero.
There $a\to0$ by the strict monotonicity just
proved. This contradicts the positive constant
$a$ in the line cases. On a conic the constant
$p(a)$ would vanish, contrary to the oscillation
of $p$ on every initial interval of $a$. Neither
can an end be zero by constancy of a positive
$a$ or $b$. Consequently the closure in a short
pin window of all the strict violations of (72)
cannot meet $w=-p(H)$ at $H>0$. Indeed near
such a meeting all nearby violations are in the
small-angle range. They include noncontacts
arbitrarily close since no nonconstant interval
of $Q$ is contained in the folded graph. Any
such noncontact and the meeting would give a
component end of the excluded kind.

The same argument excludes a contact $w=p(H)$
inside the strict violation set. Thus a violating
passage from zero would have to stay on just one
side. On the right it is wholly in the small-angle
test, which cannot start at zero.

### Farther to the left

On the left one has $w<-|p(H)|$ and $y>0$
by the crosscut argument of §85. At $w\le-H/10$
use (69) including the extension along $L$, omitting
again $E=\{w=-H,\ p(H)=0\}$. At $a=0$ when $b=H$
the residual $w^2-p(H)^2$ is positive. At the
fixed negative extension end it is negative.
All degree and attachment checks of §86 still
hold. Indeed on the $D$ portions with $a+b=H$,
$p(a),p(b)=O_M(H^2)$ so that $v>w$ and
$2p(a)-v-w>H/20$. On the horizontal extension
at a root we still have $v>w$, by the square
identity in §86, and $C_x<p(a)$ with $C_x<0$
by $w\le-H/10$ and $v\le0$.

Consequently each piece off $E$ again lies on
one line or irreducible conic, including through
the overlap with the small-angle test. It cannot
end at zero. For clarity, if it were to do so,
in the line case the height $H$ would vary and
therefore the line would be inclined through zero.
On the nonlinear alternative the center abscissa
$p(a)$ tends to zero since $a\le H$, hence the
level through zero would give a line. On an
inclined line through zero, a sequence of pins
approaching zero must use the same slope.

The zero-level line option through zero requires
$w=-H$, $p(a)=0$, and $|p(b)|=b$ when $b>0$,
impossible then. At $b=0$ it requires $v=0$.
In the reflected-line case $v=\lambda b$ for
a fixed $\lambda>0$, also forcing $b=v=0$
sufficiently early. Thus $a=H$ and in that case
the reflected horizontal must be vertical by
$p(a)=O_M(a^2)$ as $a\to0$. In either case
$w=-H$, $p(H)=0$, excluded off $E$.
The same diagonal is the only support possible
between two distinct points of $E$, and is excluded
in just the same way since $|p(b)|<b$ for $b>0$.

This leaves no violating component from zero,
even allowing pieces of $E$ as in §86. Hence
(72) holds.

### Right gaps

In this setting (67) follows as before since a
strict violation requires $p<0$. Strictness occurs
arbitrarily early, for instance at every positive
height with $p=0$. The remote degree (71) still
holds on any compact interval of right pins close
enough to zero: at the pin origin a final cut
$b=T$ gives $a=b$, so the residual is
$G(p(b),b)-2p(b)^2>0$ when $T$ is chosen as
indicated. One can use the same tilted parameter
or simply $b\ge H$: on the latter initial face
the residual is negative since $p(H)<w$.
In that version the sole possible
height-equation root with $a=0$ is on the initial
$b$ face and has the same negative sign. Interpolate
the residual to the affine sign change in $b$
before eliminating the height equation.

The argument of §88 now applies to a right passage
starting at zero. Indeed (68) precludes an initial
positive horizontal ray in $K$, since that argument
applies at all regular heights and the graph is
continuous here. At a positive-$b$ witness over
the pin origin the inclined-line exclusion is
unchanged. In the conic case a level through zero
would have center abscissa $d-p(b)>d$, since (67)
is an equality at such a witness. If there is any
such nonlinear germ on $Q$, shorten the $B$ window
so that $d-p(b)$ cannot attain its fixed center
abscissa. This is the same choice as the slope
cutoff in §88. Finally at the specified tuple
of §88 even one moving $A$ or $B$ cannot use a
single support since $p$ changes signs arbitrarily
near zero.

For the positive-ordinate endpoint of a right gap,
write $H_i>0$ for its height. Suppose $w_i=p(H_i)>0$.
Use (71) with $H\le b\le H+\delta$ near this
pin, where $\delta>0$ is arbitrarily small with
$p(\delta)>0$. The residual on the upper face
is strictly positive at the limiting pin.
Indeed $F_{d-p(\delta)}(p(b),b)$ is strictly
increasing in $b$ since it is a positive convex
combination of $G$ and the control with parameter
$-c$. Thus the degree still holds. All the
$C$ positions at roots are strictly above $-d$
in abscissa for small $\delta$, since at the
limiting contact with $\delta=0$ the output
is $-d+2w_i$. Use a genuine interval there.

By §86 the gap near this end has one support.
A horizontal forces $H=H_i$, and on a witnessing
parallel family $b$ and $a$ are both constant.
Since $p$ is a graph this fixes $B,A$ and is
impossible. A reflected line has slope
$$
                    dw/dH=a/(2d-2p(a)-p(b)-w)>0 ,
$$
impossible as $\delta\to0$. On a nonlinear conic
the center abscissa must be $d$ by the same limit.
Then $F_d(w,H)=G(p(H_i),H_i)$ and $H<H_i$ by
right strictness and the monotonicity of $G$.
For each sufficiently small $\delta$ with
$p(\delta)>0$ use the pin on this arc at
$H=H_i-\delta$. The upper $b$ face still has
strict positive residual: $b=H_i$ there,
$F_d$ agrees at the two positions, and
$2p(\delta)(w-p(H_i))>0$ since this conic graph
decreases in $H$. Use the box in a small pin
interval about that pin. Its family would require
$p(a)=0$ and $G(p(b),b)=G(p(H_i),H_i)$.
This is impossible at the chosen pin if $H_i$
is the first height of that level, since
$b\le H_i$ and $a=\delta$ is excluded. If it
is not the first height, right strictness already
fails on this same arc just below $H_i$. This
proves the endpoint assertion.

Finally $Q$ takes nonzero heights arbitrarily
early, since a horizontal interval would have
to be on the positive ray, excluded by (68).
On the way to each such height it attains
absolute heights with $p(H)<0$, where (72)
puts it strictly on the right. This completes
the proof. $\square$

## 90. A stronger outward control rules out accumulating contacts

**Direct-entry theorem.** Keep the reflected passages,
the arm $Q$, the negative ray through $-d$, and the
controls $G,J$ of §85. Suppose $p$ has negative
values arbitrarily early, $h$ strictly increases, and
$|p(h)-p(k)|\le M|h^2-k^2|$ near zero. If $p$ also
has positive values arbitrarily early, assume that
for some $E>d$
$$
                        F_E(p(h),h)
$$
is nondecreasing on each component of $p>0$.
These hypotheses are impossible.

In particular the extra condition in the oscillating
case applies to a far tie, when $f$ has horizontal
traversals $[-E,0]$, $[d,E]$ and a departure at $E$
off the horizontal arbitrarily near. Indeed $2p-E$
is then in the punctured negative interval when
$p>0$ is small. Apply M with anchor $E$, shortening
in advance also to allow a perpendicular departing
germ. The direction follows from the two zeros of
$p$ at the ends of the component. If the traversal
also has a departure off the horizontal arbitrarily
near its end $-E$, M gives the opposite anchor
control on $p<0$ by the corresponding argument.
The graph condition here is assumed separately.

Use §§85–88 if $p\le0$ near zero, and §89 otherwise.
The graph bound in §89 yields a nondecreasing
negative-anchor control for sufficiently small
$c>0$ by the chord formula. In either case
there are arbitrarily early right gaps, that is,
components of
$$
                             w>p(|y|).
$$
Indeed in the nonpositive case the noncontacts are
on the right. No gap starts at zero, even at a return
in $Q$, by the same proof applied from that zero.
This applies in either orientation. Take gaps
with both ends sufficiently early, omitting the
possible component meeting the outer cutoff.

Each end is a contact at a positive absolute
height $H$. Its abscissa $p(H)$ is nonnegative,
and zero on the upper side $y>0$. In particular
$p$ cannot have an initial line or conic support.
In the nonpositive case there are infinitely many
distinct positive zeros by §88, so that any such
support would be the vertical, impossible. The
oscillating case is immediate.

Use **downward** ordinates in the rest of the proof,
so $u=-y$ on $Q$. We use one more strict ordering:
$$
                  \rho(h)^2=(d+p(h))^2+h^2                   \tag{73}
$$
is strictly increasing. This function is locally
absolutely continuous. On $p<0$ its derivative is
at least $2h(-2p)/(d-p)$ by $G$. On $p>0$ the
bound from $F_E$ is $2h(E-d-2p)/(E-p)>0$.
On $p=0$ its derivative is $2h$ almost everywhere.

### Two crossings rule out infinitely many changes of side

We will use the following observation at a repeated
contact $m=(p(H),\pm H)$. Suppose that near $m$
there is a genuine midpoint chart with directions
in a closed window $V$ against which the graph
through $m$ has strictly positive chords in one
time direction and strictly negative ones in the
other. No limiting unit chord direction of the
other visit from $m$ can be strictly positive or
strictly negative against $V$. This is the proof
of S §2: take one-sided small genuine traces at
the two visits with no common free arc. A strict
product would bracket a whole open time interval
of the second visit by $m$ and a nearby point of
the first, forcing a common free arc. It suffices
that the charts cover a neighborhood of $m$ with
any fixed positive size depending on the contact.

Suppose there are infinitely many right gaps
approaching zero containing both signs of $u$.
There are then nonzero contacts tending to zero,
and we can assume on a subsequence that their
ordinates have one sign, say $+$. Each mixed
gap gives a position $(x_j,0)$ with $x_j>0$
from which positive ordinates are reached arbitrarily
close on one side in time. In case of a horizontal
interval use its appropriate end. Choose two such
positions, distinct and small enough that
$4M x_j<1$. Use disjoint short abscissa windows
$I_j$ about them, with the same smallness condition.

For each $j$ the one-sided ancestor argument of S §2
gives a genuine trace containing the position and a
positive height, with all abscissas in $I_j$.
At every sufficiently small $H>0$ use a crossing
of height $2H$ in this trace and the genuine part
of $L$ near $-x_j$ to give a chart at the contact.
Indeed the latter interval absorbs all abscissa
changes for nearby centers, with slack. At the
center the directions are positive multiples of
$$
                        (x-p(H),H),\qquad x\in I_j .
$$
The two closed direction windows can be taken
disjoint modulo sign. The graph at the contact
has both strict chord signs for each chart,
by $|p(h)-p(H)|\le M(h+H)|h-H|$ and the
choice of $x_j$. The other visit would have
no possible limiting direction. Reflection in
the horizontal handles the other sign.

Thus all sufficiently early right gaps use
just one closed half-plane. A gap on the
horizontal alone is impossible by its ends.

## 91. The aligned part over one gap

**Claim.** Every such gap is on the lower side $u\ge0$,
and its entire image has abscissa strictly decreasing
as a function of $u$.

In downward coordinates (71) uses
$$
 A=(d-p(a),a),\quad C=(c,0),\quad
 B=(p(b),b),\quad P=(w,u)
$$
with $A+C=B+P$. At all the roots over the
open gap
$$
 b>|u|,\quad a=b+u>0,\quad
 \frac{w-p(b)}{b-u}=\frac{a}{d-p(a)-c}>0.                    \tag{74}
$$
Use the version $b\ge |u|$ in §89. Take the
cutoffs $a,b$ small enough that $A-C$ is nearly
horizontal with positive first component and that
each $D$ graph has $|dx/dh|$ bounded by $1/10$
in the Lipschitz sense. The strict far-face
condition at a positive height $T$ is available by
(67), for instance at a zero of $p$. As before take
the gap early enough after fixing these windows.

### From compact intervals to the gap

Apply the odd degree from (71), with $C$ on the
straight traversal of $f$ using W as for the
other slots. We may use the modification in §88
or leave this slot on W throughout. Exhaust the
gap by closed inner pin intervals. At each fixed
interval take the two slots $A,C$ on the finer
mesh, first letting that stage tend to infinity,
then the common stage of $B,P$. As in §84 use
N §§1–2 and keep the pin times and plane positions.
Take a final limit as the intervals exhaust the gap.
All root families have uniform positive area at
each fixed pin interval for sufficiently late stages.
The last limit has a positive member and nonconstant
tuple by any nontrivial inner pin interval.

If the families can be taken on single assignments
along these limits, the final continuum is on
one assignment by N §2. Otherwise after extraction
we have networks at the fixed stages. Their exact
marks have $A-C$ of strictly positive slope in the
limit for each fixed pin interval by (74). In the
last limit this slope $\mu$ is still strictly
positive by N §4. Otherwise diagonal selection
would give networks of positive slopes tending to
zero with the nonconstant limit just described.

In the network case, **all marked positions of
$B,P$ lie on one fixed line**
$$
                          \xi=x+\mu u=\xi_0,                  \tag{75}
$$
using $u$ here for the downward coordinate in
the plane. Indeed fix an inner pin interval
and the coarser mesh sufficiently late. At the
intermediate limit the same small strictly positive
slope condition holds for the exact marks. Neither
of the fine slot projections, on the graph for $A$
and on the horizontal for $C$, has a straight
segment parallel to this oblique direction.
Use N §5 with $BP$ coarse and $AC$ fine.
The center projection onto the $AC$ direction
is constant on the marked set. Passing to the
two remaining limits proves (75). The limiting
interpolation of N §3 preserves that line for
$B,P$ and retains the $P$ times. We will show
that **both endpoint witnesses are marked**, so
the whole gap lies on the line.

### One assignment and genuine horizontal positions

For a single limiting assignment, a moving $C$
has horizontal support. So does $C$ if it is fixed
away from $c=-d$ and one uses unmodified W there.
To see the latter assertion, local purity gives
the horizontal at all sufficiently late stages.
Each nonconstant one-gate part has $C$ moving
there or as its gate. In the latter case G §§2–5
give the horizontal support of the gate, by
genericity. Use N §2 for support stabilization.
With the genuine modification a fixed slot in the
limit may have had small horizontal motion, giving
the same conclusion.

Consequently in this case either $P$ is horizontal
or $P$ is on a level of $F_e$ with $e=d-p(a)$
constant. A horizontal has identical ends since both
are on the graph and we stay in one half-plane. This
is impossible by injectivity. The level gives a
single branch with
$$
                          \frac{dw}{du}=-\frac{u}{e-w}.
$$
It cannot have two distinct ends of abscissa zero
on the upper side, and on the lower side it gives
the claimed strict decrease.

It remains to examine single assignments with
$C=(-d,0)$ fixed and attachments in networks.
On any nonconstant attachment $C$ must likewise be
fixed at $(-d,0)$. Indeed an attached assignment
has a zero pair in the limiting frame of slope
$\mu$ and its perpendicular, by G §§5–6 and
N §3. There is no horizontal support in such an
assignment. This gives the assertion by the
preceding argument.

### The radial restriction at the exceptional position

When $C=(-d,0)$, equality of the distances from
$C$ to $B,P$ reads
$$
                    \rho(b)^2=(d+w)^2+u^2 .                  \tag{76}
$$
At a gap end let $u=\pm H$, $w=p(H)$.
Then $b=H$ by (73). At an upper end this forces
$a=0$, so there is no such single assignment
or attachment from that end. Indeed $A$ must
move by N §2 since $C$ is fixed, contrary to the
absence of an initial support on its graph.

For clarity, any part under consideration joining
different witnesses has positive area somewhere.
Otherwise the pin stays at one end, $B=P$ there
since $A,C$ are separated, and all positions
are fixed by midpoint and the graph. The pin
time is fixed as well.

At a lower end $B=P=M=(p(H),H)$. No single
assignment with $C$ fixed can span two such ends.
Indeed the $P$ traversal would have different ends
by injectivity, so the $B,P$ supports would meet
twice. The only possibility is a common nonlinear
conic. But then the two slot projections cover
the same subarc between the two ends. This violates
the totally disconnected common image of their
disjoint time windows.

## 92. Attachments at a lower contact

We exclude an attachment from an unmarked lower
end to a limiting exact mark in §91. Use (76)
throughout it. There $b\ge u$ by (73), since on
the lower gap $w\ge p(u)$. Translate $C$ to zero,
and put
$$
             M=(D,H),\qquad D=d+p(H),\quad
             e=(\cos\phi,\sin\phi),\quad
             n=(-\sin\phi,\cos\phi),\quad
             \tan\phi=\mu>0 .
$$
Thus $A=2M$, $B=P=M$ at the unmarked end in
these translated coordinates. The letters for
the moving positions below also refer to these
translated coordinates.

If $BP$ is the zero pair, its two perpendicular
supports meet at $M$. The $B$ line must be parallel
to $n$ since the graph is nearly vertical. At
alignment $P=M$ since $B-P$ is then parallel to
$n$. By (76) also $B=M$. This is the original
tuple, impossible. Indeed $P$ also has the same
time by injectivity on its support. A marked
witness includes the pin time, so this would
already have marked the end.

If $AC$ is the zero pair, $A$ likewise moves on
a line parallel to $n$. The center of the assignment
is $O=2(e\cdot M)e$. Its complementary level
through $M$ is that of
$$
              (e\cdot(X-O))^2-(n\cdot(X-O))^2 .
$$
At alignment $A=O$, hence the two positions of
$B,P$ have $e$ coordinate $e\cdot M$, with
opposite $n$ coordinates of modulus $|n\cdot M|$.
One is $M$, the other its reflection in the $e$
axis. They must differ, since otherwise this is
again the original tuple. By (73) and (76) it
is $B$ which equals $M$. Thus the aligned $P$
has strictly smaller height than $H$, since $u\le b$
and equality in (76) at the same height would
give the same position. In particular
$$
                           0<\mu<H/D .                        \tag{77}
$$

At $M$ the gradient of the complementary quadratic
is $-2M$. So the common level is a regular graph
over height, of slope $-H/D$ in abscissa.
The $B$ projection must cover a nontrivial initial
arc toward heights **larger** than $H$. Indeed
the $P$ projection covers an arc to the smaller
side since its aligned end is there: on this
hyperbola the points $M$ and its reflection are
joined on the same branch by varying $n\cdot X$
between their two values. In detail, the level is
positive by the small angles and
$e\cdot(X-O)<0$ on that branch. The height
increases strictly with $n\cdot X$ since the
absolute derivative of the $e$ coordinate in
that parameter is at most one and $\phi<\pi/4$.
The two projections cannot share an arc. All three
remaining slots move by N §2.

If $p(H)>0$, the slope $-H/D$ on that side
contradicts the nondecreasing control $F_E$
since $E-p(H)>D$ after shortening. If $p(H)=0$,
write $B=M+(x,v)$ with $v>0$ small and
$x=-(H/d)v+O(v^2)$. The exact level equation
gives
$$
     2dx+2Hv=\cos(2\phi)(x^2-v^2)+2\sin(2\phi)xv .
$$
Hence the increment of $G$ from height $H$ is
$$
 \begin{aligned}
  2dx+2Hv-x^2+v^2
    &=(1-\cos(2\phi))(v^2-x^2)+2\sin(2\phi)xv\\
    &=\frac{2\mu}{1+\mu^2}
       \left[\mu\left(1-\frac{H^2}{d^2}\right)
                      -\frac{2H}{d}\right]v^2+o(v^2)<0
 \end{aligned}
$$
by (77), also impossible. This check uses neither
a strict quadratic order nor a genuine crossing at
the exceptional position.

We have shown that both gap ends in the network
case of §91 belong to the limiting exact marks,
by N §3. Thus the full gap is on (75). Two upper
ends would both have abscissa zero, impossible by
$\mu>0$ and injectivity. On the lower side the
line has $dw/du=-\mu<0$. This proves the claim
of §91. $\square$

## 93. Completion by increasing records

If $p$ is nonpositive near zero every early contact
has abscissa zero by §§85–88. The gap conclusion
of §91 is already impossible. So suppose $p$
takes both signs arbitrarily early. Work on a short
closed window of $Q$, shortening at a contact if
necessary, so every right gap in it has both ends
in the window and satisfies §91.

Every sufficiently small positive height $h$ occurs
on the lower side of $Q$, since there is a lower
gap. If $p(h)>0$ is a strict record from zero
(that is, $p(t)<p(h)$ for $0\le t<h$), the
position of $Q$ at this height must be
$(p(h),h)$. It cannot be left by the crosscut
test. On a right gap the endpoint at the smaller
height would have still larger abscissa, contrary
to the record. Thus the record is a repeated
contact.

Take the first heights of all sufficiently small
positive levels of $p$. They form an uncountable
set of just such records. We may take an uncountable
subset of associated pairs of times on $D^-,Q$
at which other such pairs tend to the given
pair, discarding isolated points by a countable
basis. Use one pair per height. All their
limiting common chord directions, up to sign,
are in the closed first quadrant by the order
of the records, with strictly positive vertical
component by the graph bound.

Discard also countably many heights so that at
$2h$ the height crossings on the remote graph
and on $Q$ are genuine arbitrarily locally at
every visit, by S §1. If $2p(h)+p(2h)\ne0$,
the remote crossing at
$(d-p(2h),2h)$ and the negative horizontal
at $-d+2p(h)+p(2h)$ give a midpoint chart
at the record. Its direction is arbitrarily close
to that of
$$
                       (d-p(2h)-p(h),h).
$$

This contradicts S §2 at the accumulating
pairs. Hence $p(2h)=-2p(h)$. By (72) every
lower position $(w,2h)$ of $Q$ satisfies
$w\ge2p(h)$. A strict inequality gives the same
contradiction using the genuine crossing on $Q$
and the negative horizontal at $2p(h)-w$,
with direction tending to that of $(w-p(h),h)$.
Both uses of the ray are at punctured positions
with slack.

It follows that $Q$ contains the uncountable
collection
$$
                            (2p(h),2h).
$$
All these positions are in right gaps since
$p(2h)<0$. The abscissa strictly increases
with height in this collection. But there are
only countably many gaps, each strictly decreasing
in abscissa with height. This contradiction
completes the proof of §90. $\square$

## 94. The graph theorem with no extra outward control

**Theorem.** The direct-entry theorem of §90 holds
without the hypothesis on $F_E$. Thus retain the
hypotheses on the passages, $G,J$, strict increase of $h$,
and the graph bound
$$
                   |p(h)-p(k)|\le M|h^2-k^2| ,
$$
with negative values of $p$ arbitrarily early.
This is impossible.

Only the case where $p$ takes both signs arbitrarily
early remains. We give the proof in §§94–99. Use
(72), downward ordinates, and the right gaps of §90.
The two-chart argument there needs no order on $\rho$,
so again all sufficiently early gaps are on one side.
Work on a short interval of $Q$ ending at a contact
with every gap subject to these conclusions.
The two changes from the previous proof are:

* We will allow a radius level in (73) to repeat, but
  charge some of the increasing records to the downward
  variation at repeated levels.
* We need a restriction on the supports that can
  accumulate through the exceptional position $(-d,0)$.
  For this we use actual crossings near that position,
  even if there is no genuine horizontal through passage.

### Covering a gap by pieces

For every right gap keep the limiting family of §91,
with its two endpoint witnesses. Its construction, (74),
(75) and the assertion about horizontal supports in §91
use no monotonicity of $\rho$. In particular if the
horizontal slot has a nonhorizontal support in an
assignment then it is fixed at $C=(-d,0)$. On each
such assignment (76) holds.

Upper gaps are still impossible. At an upper end
$u=-H$ we have $w=0=p(H)$ by §89. Thus (76)
implies $b=H$: for $b\ge H$,
$$
       \rho(b)^2-d^2=G(p(b),b)+2p(b)^2\ge G(0,H)=H^2,
$$
with equality only for $p(b)=0$, $b=H$.
This forces $a=0$ at that end, impossible by the
absence of any initial support of $A$ just as in
§91. Thus in a network both upper ends would be
marked, and the line (75) cannot contain two such
ends. A single assignment with horizontal support
for $C$ was already handled in §91.

Consider a lower gap. In the network case retain a
chain from one endpoint witness to a marked witness,
between marks on the interpolated family, and from
a mark to the other endpoint witness. This uses
N §3, as in §91. Either end piece may be a point.
Otherwise it is on one assignment with $C$ fixed
at $(-d,0)$. Each part is connected and we retain
the pin times, so the projection covers the entire
gap. At alignment we have
$$
  \xi_0=d-p(a)-(\mu^{-1}-\mu)a/2,\qquad
  c=d-p(a)-a/\mu .
$$
The first expression is strictly decreasing in $a$
since $\mu$ is small. Thus $C$ is the same at
all marks. In particular if there is any nontrivial
end piece, **both** gap ends have witnesses with
$C=(-d,0)$.

When the end heights are different, label them
$h_1<h_2$ and write $p_i=p(h_i)\ge0$. For either
a single assignment with $C=(-d,0)$ or a network
with a nontrivial end piece we have
$$
    b_i\ge h_i,\qquad \rho(b_i)^2=\rho(h_i)^2,
            \qquad p(b_i)\le p_i.                              \tag{78}
$$
In the single assignment case
$$
                          b_1\ge h_2.                           \tag{79}
$$
Indeed otherwise the $B$ projection includes the
position at $h_2$ and an interval of the graph
before it. So its support meets the $P$ support,
excluding the parallel case. Perpendicular lines
are impossible as both chords are nearly vertical.
On a common nonlinear rectangular hyperbola
the two projections then share an arc at the larger
end, contrary to S. In fact the two chords from
that end toward the smaller one and to a nearby
preceding point of the graph have positive dot
product. Chords toward opposite sides of a point
on one branch have negative dot product, by strict
monotonicity in both asymptote coordinates.

### Order on the network pieces

In a network with end pieces $p$ is strictly
decreasing between $b_1$ and $b_2$, if these
differ. This holds on the middle piece by (75).
On an end piece with $BP$ the zero pair, $B$
must be on a line with $dp/db=-\mu$ by the graph
bound, and the $P$ line has $dw/du=1/\mu$.

When $AC$ is the zero pair use the frame of §92.
After translating $C$ to zero write
$B=(X,b),P=(Y,u)$, so $X=d+p(b),Y=d+w$.
The moving $A$ lies on a line parallel to $n$ and
the common support of $B,P$ has center
$O=(e\cdot A)e$ and quadratic form
$(e\cdot Z)^2-(n\cdot Z)^2$ in $Z$ relative to it.
Consequently
$$
 \frac{dp}{db}=-\frac{b+\mu(Y-X)+\mu^2u}
                       {Y+\mu(u-b)+\mu^2 X},
 \qquad
 \frac{dw}{du}=-\frac{u+\mu(X-Y)+\mu^2 b}
                       {X+\mu(b-u)+\mu^2 Y}.                   \tag{80}
$$
The denominators are positive. Also $Y-X\ge0$
by (74), and $b>0$ since $b=0$ would give $u=w=0$.
Thus the first derivative is negative. The union
of the three overlapping $b$ intervals gives the
claimed order.

One further estimate applies to **every** witness
with $C=(-d,0)$ at a pin with
$$
                            w=-p(u)>0.                          \tag{81}
$$
Namely $u<b\le K_1u$ with a uniform constant
$K_1$. Indeed $p(b+u)+p(b)=-w$, so
$|p(b)|\le M(bu+u^2)$ by the graph bound, and
$$
             b^2-u^2=(w-p(b))(2d+w+p(b))
                          \le 3dM(bu+2u^2).
$$
In particular in (80) the second derivative
formula also gives $dw/du<0$ locally at any
such pin.

## 95. How many increasing records are missed?

Take a short graph cutoff $T$ for $b$ as in §91,
with $\operatorname{Var}(p;[0,T])<d/4$, then fix
a sufficiently short $Q$ window as above. It
contains lower gaps and hence a lower contact of
some fixed positive height. For all sufficiently
small $x>0$ let $h=h(x)$ be the first height
of the level $p=x$. Call the record missed if
$(x,h)$ is absent from $Q$.

A missed record is strictly between the end
heights of some lower gap. Indeed take the first
contact with downward ordinate above $h$ and
the last contact before it, including zero as
a contact. There is no left gap reaching these
positive ordinates by the crosscut test, and a
right gap cannot start at zero or mix sides.
A gap on a decreasing line or decreasing graph
in §91 would have $p_1>x$ since $w>x$ at
$u=h$, contrary to the first record.

In the remaining cases $b_1>h$. This follows by
(79) in a single assignment. In a network the
opposite would give
$x\le p(b_1)\le p_1$ by §94 and $b_2\ge h_2$.
It follows from (78) that
$$
                  \rho(b_1)^2<\rho(h)^2.                       \tag{82}
$$

Write $\psi(x)=\rho(h(x))^2$. This strictly
increasing function has an inverse on its image
with Lipschitz constant at most $1/(2d)$.
For $0<x<R$ and a missed record, (82) gives
a later downward crossing of $\psi(x)$ by
$\rho^2$ except for a null set of levels.
Here and below take $R$ sufficiently small.
To justify the crossing assertion, omit the
countably many local maximum values, so the
level is exceeded after $h$ and before $b_1$
since all earlier values are strictly smaller.
Omit as well the images of the nondifferentiability
set and the zero derivatives of $\rho^2$,
null by Lipschitz continuity and the one-dimensional
area formula. At the first subsequent return from
above the derivative is strictly negative.

At such a crossing height $t$ we have $p(t)<x$
by $t>h$ and equality of radius. Also $p(t)>0$
almost everywhere on downward crossings by the
derivative estimate for $p\le0$ in §90, discarding
the image of a null set. On $0<p(t)<R$ the
negative part of the derivative of
$\rho^2=d^2+G+2p^2$ is at most $4R|p'(t)|$.
By the area formula the outer measure of all
the missed values of $\psi$ is therefore at
most $4R\operatorname{Var}(p;[0,T])<dR$.
So the missed $x$ have outer measure at most
$R/2$. In particular there are uncountably many
actual record contacts even after making $R$
arbitrarily small.

## 96. A sequence of exceptional conics

Apply the doubling argument of §93 to these
contacts, retaining uncountably many after the
same omissions. It gives lower pins
$$
                         (w,u)=(2x,2h(x))
$$
in the interiors of right gaps satisfying (81).
Both coordinates are strictly increasing in $x$.
There are arbitrarily small gaps each carrying
uncountably many of these pins. Indeed there are
only countably many gaps, any fixed closed gap
misses zero, and disjoint time intervals have
oscillation tending to zero by continuity.

No decreasing support in §91 or on the middle
piece of a network is possible for an uncountable
subset. On a network end piece with $BP$ the
zero pair the slope $1/\mu$ is excluded even
for two such pins by (81) and the graph bound.
On an end piece with $AC$ the zero pair the pin
support is locally decreasing at each of them by
(80)–(81), which permits at most countably many.
Thus we have a sequence of **single assignments
with $C=(-d,0)$**.

Use the notation of (78). The ends have distinct
heights by injectivity on the support. By (79)
and monotonicity,
$$
 \begin{aligned}
 G(p_2,h_2)&\le G(p(b_1),b_1)\\
           &\le G(p_1,h_1)+2p_1^2.
 \end{aligned}
$$
A pin line would have positive slope, necessarily
parallel to the $B$ line by the graph bound on
both chords. On this pin interval $h_1<u<h_2$
and $w>p_1$. But
$$
 2dw\le G(p_2,h_2)-G(-w,u)\le 2p_1^2
$$
by (81), impossible.

Thus $B,P$ lie on a common nonlinear rectangular
hyperbola. Choose on each such assignment a pin
of the selected collection accumulating others
on the same support. The limiting chords give
a finite tangent slope
$$
                 0\le m=\frac{dw}{du}\le\frac{u}{d+w},        \tag{83}
$$
by (81), the graph bound and the monotonicity
of $G(-w,u)$ on the collection. At this pin
$u<b\le K_1u$ by §94. We have $u\to0$ in this
sequence.

## 97. The complementary level as a barrier

Keep one of these single assignments. Translate
$C$ to zero. Write its $BP$ level as
$$
 (Z-O)\cdot H(Z-O)=\text{constant},\quad
 H=\begin{pmatrix}\alpha&\beta\\ \beta&-\alpha\end{pmatrix},
 \qquad \alpha^2+\beta^2=1 .
$$
The $AC$ level uses $JH$ in place of $H$, where
$J$ is the positive quarter turn in these coordinates.
Write $\mathcal S$ for this latter level through zero.
We use two facts.

* There are points of $K$ on $\mathcal S$ distinct
  from zero arbitrarily close to zero.
* No sufficiently local genuine passage has limiting
  ends strictly on opposite sides of this level.

For the first assertion use stabilization in N §2
through the limits of §91. The assignment is fixed
along a subsequence since the other three slots all
move. At the approximating stages any movement of
$C$ gives the assertion. If fixed, this slot must
be a gate on its support by G §§2–5. Indeed a
nonconstant principal part at one gate moves the
three remaining slots, and with $BP$ nonlinear
there is no mirror interval on the assignment.
Genericity gives the supported passage in $K$.
This proves the assertion even if this gate is
exactly zero.

For the second assertion take a positive member of
the limiting family where $B,P$ both lie on free
open subarcs of the hyperbola with genuine local
traversals, and the midpoint $M$ differs from $O$.
Here is the choice in detail. Every nonconstant
subcontinuum at positive area has $B,P,A$ all
moving. If one of $B,P$ is fixed the other is on
a circle by (76), giving only finitely many choices.
If $A$ is fixed, $B,P$ are on a fixed line by
orthogonality and midpoint. Over fixed positions
the pin time cannot vary.
Thus one can make the three choices successively by
boundary bumping in relatively open sets, using N §2
and S §1 on the two projected time intervals.

The two hyperbola tangents at this member are
independent: parallel tangents at distinct points
require midpoint $O$. Thus with $A$ fixed and $C'$
near zero, midpoint determines local $B',P'$ on
these arcs. Put $M'=(A+C')/2$. The difference of
their levels gives
$$
              B'-P'\quad\parallel\quad JH(M'-O).
$$
Consequently $(B'-P')\cdot(A-C')$ is a continuous
nonzero factor times the difference of the $JH$
levels at $A,C'$.

A genuine passage across $\mathcal S$ in this
neighborhood now gives odd degree on the three
slots $B',P',C'$, using a pin converging to $A$.
Indeed the midpoint chart has degree one modulo
two over all these centers, and on it the last
equation is a scalar sign change at the two passage
ends. Equivalently deform that equation to the
affine sign change in the passage parameter before
using the midpoint degree. One may first straighten
the two genuine hyperbola traversals between
bracketing ends, by projecting to the arcs and
interpolating their local parameters. The endpoint
slacks for midpoint and the strict signs when
midpoint holds protect these homotopies, since the
traversals converge to the arcs in the chosen
patches. All four positions remain separated.
This contradicts collapse and proves the barrier
assertion.

## 98. Slopes and second-order terms of the barriers

Use the selected pin (83) in each assignment,
still with $C$ translated to zero. Write
$$
 P=(R,u),\quad B=(X,b),\quad R=d+w,\quad X=d+p(b),
 \qquad Y=b-u,\qquad
 \lambda=\frac{R-X}{Y}=\frac{b+u}{X+R}.
$$
Here $u<b\le K_1u$. In particular
$X,R=d+O(u^2)$.
Write $H(P-O)=g(1,-m)$. Substitution of the
chord $B-P=Y(-\lambda,1)$ into the quadratic gives
$$
 g=-\frac{Y[\alpha(1-\lambda^2)+2\beta\lambda]}
               {2(\lambda+m)}.
$$
Hence $g=-\alpha\tau+O(u)$, where
$$
 0<\tau=\frac{Y(1-\lambda^2)}{2(\lambda+m)}
 \le \frac{b-u}{b+u}\frac{X+R}{2}\le (1-\epsilon)d
$$
for some fixed $\epsilon>0$ after shortening.

A tangent vector to the $AC$ level at $A=B+P$
is
$$
 H(A-O)=(g+\alpha X+\beta b,\ -gm+\beta X-\alpha b).
$$
Its first component is $O(u)$ times the second
in absolute value by the graph bound at $a=b+u$,
since $A$ moves on that graph. The inequality
holds trivially at a zero vector. The bound on
$\tau$ gives $\alpha=O(u)$ and $g=O(u)$.
Consequently
$$
 T=H(C-O)=(g-\alpha R-\beta u,\ -gm-\beta R+\alpha u)
              =\big(O(u),-\beta d+O(u^2)\big),
$$
where $|\beta|\to1$. Thus all these levels are
regular graphs about zero with abscissa slopes
$k=T_x/T_y\to0$.

If $k=0$, then $g=\alpha R+\beta u$ and the
formula above for $g$ gives
$$
 v=-\alpha/\beta=\frac{\lambda b+m u}{b+Rm}>0,\qquad
 D_*=-T_y/\beta=R+vu-(vR-u)m\ge R>d .
$$
Here we used (83) and $w>0$. The level equation at
zero is
$$
         -2T_y x-\beta x^2+2\alpha xy+\beta y^2=0,
$$
so the graph satisfies
$$
                       x=-\frac{y^2}{2D_*}+O(y^3).
$$
The remainder here is for each fixed assignment.
Since $D_*\to d$ from above, we have obtained
either infinitely many different nonzero slopes
tending to zero, or infinitely many different
quadratic coefficients at zero slope, with a
common nonzero limit.

## 99. Three barriers and a genuine pin comparison

Take three of the barriers distinct to first order
or three distinct to second order at zero slope.
Their graphs are strictly ordered off zero in each
half-plane sufficiently near zero. Choose points
of $K$ on the middle graph tending to zero on
one side by §97. For each such point follow
genuine paths to first exit from a small common
disk, taking the limit. There is such an exit
since $K$ extends outside the disk. Each trace
lies between the two outer graphs: a position
strictly beyond one would give a genuine passage
across it starting at the chosen point. More
precisely both weak side constraints determined
by the starting point hold on the whole trace.
Take the points to zero and use diagonal selection.
We get a genuine trace from zero to the fixed
radius in the closed region. For distinct first
derivatives this region lies on the side of the
starting points since the order reverses at zero.
For distinct quadratic coefficients it may meet
both sides.

We obtain a pin at height $h$ and a genuine
traversal crossing the levels from $0$ to $3h$
in the following two ways. Reflect heights to
make $h>0$.

* For first derivatives keep infinitely many slopes
  with the same side of approach in §97. Choose
  one $k_0$ with $0<|k_0|<10^{-3}$ and a pin on
  it at arbitrarily small height $h$, with
  $x=k_0h+o(h)$. Use three other slopes of modulus
  below $|k_0|/20$ for the genuine trace, so that
  $|x|\le |k_0|y/10$ on it. Here $k_0$ refers to
  the slope after reflection.
* For second-order terms choose nine ordered
  coefficients for $-x$ in $(q,1.05q)$ for
  some $q>0$. Use consecutive disjoint triples.
  The three genuine traces are in disjoint
  closed bands of $-x/y^2$ in $[q,1.1q]$ off
  zero by shortening. Two of them reach a fixed
  positive height on the same side. Use one for
  the pin and the other for the genuine traversal,
  with $h$ arbitrarily small on that side.

Call the pin $P$. Use $B$ on the genuine traversal
between heights $0.9h,1.1h$, and $A$ on it between
$1.8h,2.2h$. Use subpassages confined to the
indicated bands, by first and last crossings.
The midpoint equation $A+C'=B+P$ with $C'$ on
the horizontal requires
$$
          y_A=y_B+h,\qquad x_{C'}=x_B+x_P-x_A .
$$
The latter output stays a positive distance from
zero for each small fixed $h$. In the first case
it has the sign of $k_0$ by the bounds, and in
the second it is at least
$$
            q(y_B+h)^2-1.1q(y_B^2+h^2)>0 .
$$
Thus one genuine horizontal interval of $L$ with
slack suffices, even at this exceptional position.

At midpoint roots, $(B-P)\cdot(A-C')$ has opposite
strict signs at the two ends of the $B$ traversal.
Indeed the vertical product there is
$\pm0.1h(y_B+h)$ and the horizontal term is smaller
by the displayed bounds. At no midpoint root
is $B=P$, by the separation of the bands at
equal height. Now deform the last equation to
the affine sign change in the $B$ parameter,
leaving the midpoint equations. They have odd
degree at fixed $B$ by the height crossing of
$A$ and then the horizontal crossing of $C'$.
All signs and separations transfer to the original
paths with a pin tending to $P$. This gives genuine
rhombi of area bounded away from zero. The resulting
contradiction proves §94. $\square$

## 100. A tilted axis when both opposite positions use W

This extends the exact-line argument of §42.
Use opposite pairs $AC,BP$. Position $C$ is
on a horizontal traversal with a fixed interior
point $c_0$. Shorten it so that all other
positions are pure horizontal. Use W in all
four slots, with $AC$ on the fine mesh and $BP$
on the coarse mesh in N §5. Use the
modification of §88 in $C$. If $K$ is locally
horizontal at $c_0$, use $C$ genuine there.
Thus $C$ is never gated exactly at $c_0$.

**Exact-line lemma.** Suppose a network limit as
in §91 has common direction $e$ for $AC$,
sufficiently close to horizontal but different
from horizontal. Here:

* $B$ on the walk has a simple Lipschitz
  parametrization with Lipschitz inverse. Its
  image intersects the pin image in a totally
  disconnected set.
* Take a compact test with positive area
  margins as in N §§2–5. More exactly, allow a
  final limit of shrinking or exhausting tests as
  in §91 provided the final limit has a positive
  member and nonconstant tuple. Assume $AC$ stays
  separated in the whole final product.

Then all the limiting exact marks of $B,P$ have
one common line perpendicular to $e$. The angle
cutoff depends only on $K$ and $c_0$. No similar
direction restriction on the segments of $A$ is
needed.

Throughout this argument use N §4 and diagonal
selection to keep the common direction **exact**
along the limiting subsequences. The direction of
a network throughout the successive limits is
eventually $e$: otherwise choose approximating
networks with different directions and the same
final limit. Use the enlarged exact-direction
continua of N §3, taking further compact limits
when needed. The range of the center coordinate
$\xi$ along $e$ on each such continuum lies
between its extremes on the exact marks. We need
to show that the limiting range is a singleton.

### Where a nontrivial range could go

Suppose the range were nontrivial. First hold
the coarse stage fixed and pass to the intermediate
limit. For sufficiently late choices its range
too is nontrivial. Except on finitely many levels
of $\xi$, the intermediate limit has a segment
of $A$ on an $e$ line at the level in question,
in the following sense. Use a closed subband
about that level missing all the coarse-axis
levels as in N §5, and a component of the enlarged
continuum reaching one edge of the band. The
center coordinate perpendicular to $e$ is constant
there at each sufficiently late fine stage, since
only finitely many axes occur and all in the band
are parallel to $e$. Take the compact limit, with
a fixed positive variation in $\xi$. On this
component $C$ is now on the horizontal and also
on one line $\ell$ parallel to $e$, so is fixed
at their intersection $c$. Hence $A$ covers a
nontrivial segment of $\ell$.

We claim that $c=c_0$, and that $K$ has points
on $\ell$ arbitrarily near $c$ other than $c$.
We can exclude beforehand any direction $e$ with
a ray perpendicular to $e$ in $K$ at $c_0$.
In fact there are only finitely many such rays:
among infinitely many one could choose three
in an open semicircle with unequal successive
gaps, contradicting Chapter X §1 by S §1.
The horizontal is a pure line near every other
candidate $c$.

If the claim fails, $c$ is isolated on
$K\cap\ell$ and there is no perpendicular ray
at $c$. At fine stages $C$ cannot be gated
at $c$, by the assumption at $c_0$ or by
using the genuine modification on the punctured
intervals. We use this modification here if
$c\ne c_0$.

Indeed take an open ball in which $K$ is locally
just the line of the $A$ segment, about an inner
point of that segment, using S §1. In the enlarged
continua at late fine stages, whenever $A$ is
there the line of $AC$ is exactly $\ell$.
The projection $C$ approaches the horizontal
uniformly, so $C=c$ there by isolation. The same
holds for all sufficiently late intervals of the
modification if $c\ne c_0$.

At a fixed stage, on the exact marks in this
ball the possible $A$ positions are finite.
There is a gate in $A,B$ or $P$. Any of these
specifies the position of $A$ since the center
projects onto the $e$ coordinate of $B,P$.

For clarity we justify why the interpolation of
N §3 cannot fill an interval here. Use the closure
of the union of the exact marks and the interpolating
paths between them constructed there. This is a
continuum by the bridge argument there, since all
marks are in one component and every added path
has marked ends. A nonconstant such path has
strictly varying center along one axis. It cannot
travel perpendicular to $\ell$ in the ball. For
motion along $\ell$ the zero pair is $AC$, and
$C$ fixed there must be the origin of the assigned
frame, with its assigned line perpendicular to
$\ell$. This would give a ray in $K$ at $c$ on
that perpendicular. To see this, the underlying
bridge at the fixed stage has variable tuple on
an assignment, reaching $C=c$ at the two end
marks. The $C$ projection lies on the assigned
perpendicular and must move or be gated by the
argument of §40. The latter is impossible at $c$.
Equivalently if $C$ stayed fixed on this
fixed-stage limit bridge, every tuple would
have one of the other finitely many gates.
Fixing each such position leaves only finitely
many tuples, by intersecting the remaining
supports with a circle or a perpendicular
bisector as in N §2. This excludes even motions
shrinking to zero in $C$ during the bridge limit.

Thus the enlarged $A$ projection is still finite
inside a smaller ball, impossible for a connected
projection approaching the indicated segment.
This proves the claim.

### A genuine comparison on the tilted line

Translate $c_0$ to zero and take $\ell$ horizontal
in the rotated frame, with $e$ its positive axis.
By the claim and closure every level of the
nontrivial intermediate range has a tuple with
$C=0$. Take the remaining limits. At every level
$r$ of a nontrivial interval there is thus a
tuple of the form
$$
          A=(2r,0),\quad C=0,\quad
          B=(r,q),\quad P=(r,-q).                              \tag{84}
$$
Shrink the interval so $q$ stays away from zero
using the compact totally disconnected common
image on this line. Also take $2r$ inside a free
genuine subinterval of $\ell$ by S §1.
By §39 and the claim there are arbitrarily local
genuine crossings of $\ell$ in a punctured
sector at zero, with the first coordinate of
fixed strict sign. Here we used a sufficiently
small nonzero tilt to miss the finite list of
exceptional directions.

Take the Lipschitz parameter $s$ of $B$ and
write its coordinates $r(s),q(s)$. Choose one
tuple (84) with $r'(s)\ne0$ and $q'(s)$ existing,
avoiding the countable exceptional times for
the one-sided ancestor construction of W §7.
Indeed the images under $r$ of the failures
have measure zero by the one-dimensional area
formula. Use $P$ as pin and write $C'=(w,z)$
on a genuine crossing as above.
With $B'=(r',q')$ nearby (primes here specifying
positions), and $A'$ horizontal, the equations are
$$
 z=q'-q,\qquad A'_x=r'+r-w,\qquad
 (q')^2-(r')^2-(q^2-r^2)+2w(r'-r)=0 .
$$
At the selected parameter the derivative in $s$
of $q(s)^2-r(s)^2+2wr(s)$ has one strict sign
throughout a sufficiently local crossing. This is
clear if the derivative without the last term is
nonzero, and otherwise follows from $w\ne0$ of
fixed sign and $r'(s)\ne0$. Thus take a short
genuine passage at $B$ with ends on the walk
at parameters just before and after $s$, as in
§42. The last equation has opposite strict end
signs uniformly over the crossing, by compactness
of its $w$ range. We may take this passage so
small that $z$ brackets $q'-q$ on the ends of
the crossing, and use the genuine traversal
at $A$ for the other equation. This gives odd
degree at positive area, a contradiction exactly
as in §42. The exact-line lemma follows. $\square$

## 101. Direct entry with a more distant control

**Theorem.** In §85 use the same passages
and the controls $G,J$, but let $p$ have either
sign, with negative values arbitrarily early.
Assume that on a short initial interval
$$
                   F_E(p,h)=h^2+2Ep-p^2
             \quad\text{is nondecreasing for some }E>d .
                                                               \tag{85}
$$
These hypotheses are impossible. In particular we
do not assume $h$ monotone, nor a bound on the
positive values of $p$ at a given height.

Continue with $t=p+\ell h$ as in §85. As there,
this is a strictly increasing parameter and both
coordinates are Lipschitz in $t$. Indeed at chord
midpoints $t$ is a positive combination in
increments of $F_E,J$, with coefficients inside
a compact positive interval, and the change of
coordinates is uniformly nonsingular. The same
test on the gradients shows that
$$
  F_e(p,h)\ (e\text{ near }d),\qquad \rho^2=(d+p)^2+h^2
                                                               \tag{86}
$$
are all strictly increasing: their half-increments
have coefficients $(e-\bar p,\bar h)$ or
$(d+\bar p,\bar h)$, strictly between the two
directions $(E-\bar p,\bar h)$ and
$(d/2-\bar p,S+\bar h)$ for every nontrivial
chord on sufficiently short initial intervals.
Use also $J_0=h^2-p^2$ nondecreasing on each
short negative component with both ends retained
as in §85, choosing our cutoff at a zero in the
oscillating case.

There is no initial line or conic support on the
graph. This is immediate for oscillation. If
$p\le0$ initially, §§85–88 already give infinitely
many zeros and the assertion follows as in §90.

### No right gap

Use the right and left sides defined at the end
of §85 by $s=w+\ell |y|$, keeping there the
crosscut exclusion below the horizontal. For
the moment use downward ordinates $u=-y$ as in
(74). On any compact inner interval of right
pins use (71) exactly as in §87 with the modified
$C$ of §88. Its degree remains odd. Indeed the
initial $B$ face at parameter $s$ has $b>|u|$
and $p_b-w=-\ell(b-|u|)$, so the residual is
negative at height roots. At $a=0$ a height
root has $b=|u|$, $p_b>w$ and positive residual.
At the far $B$ face use strict positivity in
(86) with $e=d-p_a$, then take the pins small.
At simultaneous roots (74) holds with $b>|u|$
by the parameter comparison of §87. At any
retained gap end on the folded graph (including
zero) we have
$$
              p_b=w,\qquad b=|u|,\qquad a=|u|+u .              \tag{87}
$$
Indeed $F_{d-p_a}$ agrees at these two graph
positions, so apply (86).

As in §91 exhaust each gap by compact inner
intervals. After N §§1–4 take a limiting family
on one assignment or on networks. Slopes of $AC$
at roots are positive and as small as needed by
shortening in advance. In a network the limiting
common slope $\mu$ remains strictly positive by
N §4, and the limiting exact marks have $B,P$
on one fixed line (75) by §100. Any end witness
off the marks can be joined to them on one
attached assignment. An end at zero or at an
upper contact has $a=0$ by (87). It cannot
be marked, nor can one assignment make the
connection from such an end to a different
witness since it would give an initial support
on $A$. Thus a right gap cannot start at zero,
and by shortening we need consider only gaps
with two lower contact ends.

On a single assignment the possibilities for
$C$ are as in §91. With $C$ horizontal, a
horizontal pin requires constant $b,u$ on the
whole family, impossible by (87) and interior
strictness. Otherwise $P$ is on a level of
$F_e$, $e=d-p_a$ constant. Both folded ends on
it must coincide by (86), impossible by pin
injectivity. For $C$ stationary on a different
support both ends have $B=P$, impossible as
in the last paragraph of §91.

In a network consider an attachment from a lower
end. Again $C=(-d,0)$ is stationary since none
of the assigned supports can be horizontal.
This includes a fan, since its frame is tilted
by the small nonzero angle of the common direction.
If $AC$ is the zero pair then $C$ has an
uncrossed line germ by §40, which applies
verbatim with $C$ stationary and the three
moving slots on the walk. Its line is parallel
or perpendicular to the common direction. This
is impossible by §39, using a sufficiently small
nonzero tilt.

For $BP$ the zero pair its lines meet at the
lower end position $M=B=P$. At alignment one
of the two slots must again equal $M$, since
$BP$ is then perpendicular to the common direction.
If it is $P$, then $B=M$ as well by (76) and
(86), giving the original tuple, with the same
pin time by injectivity. It was therefore marked
already. Otherwise $B=M$ at alignment and $P$
moves on the very line (75) throughout this
attachment.

Thus all pin times in the closed gap are on
(75), using the interpolation of N §3 between
the two marked witnesses with pin times retained.
The end heights are distinct, say
$0<H_1<H_2$. The graph position at $H_2$
has larger parameter since $\mu<\ell$.
By (85) and $p_2-p_1=-\mu(H_2-H_1)$,
$$
                      \mu\le\frac{H_1+H_2}{2E-p_1-p_2}.
$$
But for the marked witness associated to the
larger end we have $b=H_2$, $u\ge H_1$, by
the preceding description and injectivity of the
pin along (75). Thus
$$
       \mu=\frac{b+u}{2d-2p_a-p_b-w}
                 \ge \frac{H_1+H_2}{2d+o(1)},
$$
impossible for short windows since $E>d$.
This excludes all right positions.

## 102. Contacts on the left of the rising side

We now use **upward** ordinates. By §85 the arm
$Q$ cannot be left below the horizontal. An open
interval on the lower graph alone is excluded by
S. Nonzero horizontal positions are excluded by
S on $L$ and by the right-side conclusion on
the opposite ray. Thus choose a short passage
of $Q$ from zero with $H=y>0$ thereafter.
It is everywhere left or in contact with $D^+$.
For $p\le0$ initially this is already impossible
by §86. Assume henceforth $p$ takes both signs
arbitrarily early.

Consider a sufficiently early parameter $t$ on $D$
with
$$
          v=p(t)<0,\qquad h=h(t),\qquad
          h(T)>h\text{ for }T>t\text{ arbitrarily close}.      \tag{88}
$$
We claim that $Q$ misses $(v,h)$.

### A local left gap

Suppose there is a contact at this position.
Take $T$ as in (88) and so close that $D$ stays
at negative abscissas between just before $t$
and $T$. Use a small time neighborhood of the
contact on $Q$ with $H<h(T)$ and positions
arbitrarily near $(v,h)$ by shortening.
For a noncontact pin in this neighborhood use
(69) as in §86, $B$ from parameter $s=w+\ell H$
to $T$, and $A$ from zero to a short fixed
cut with height above all required $H-b$.
Take this latter cut first with the entire
$A$ abscissa range small compared with $h$,
then take $T$ close enough and the pin
neighborhood small enough. The residual at the
initial $B$ face is strictly negative at height
roots since $p_b-w=\ell a$ there, and at $a=0$
it is positive since $w<p_b<0$. The other end
faces have strictly positive height residuals.
At roots $p_b>w$ by the parameter cut, so
$2p_a>p_b+w$ and
$C_x<(p_b+w)/2<0$. Hence the same odd degree
and the three alternatives of §86 apply, without
requiring $p_a\le0$.

No gap can have both ends in this neighborhood.
Here are the endpoint checks. An inclined pin
line has $dw/dH=-\lambda$ with
$\lambda=(p_b-w)/(b+H)<\ell$, by the choice
of small neighborhoods. Toward the end of
larger $s$, $H$ increases or, on a horizontal,
is constant. Cut $B$ at that end parameter as
in §86. The limiting $\lambda$ would have to
vanish, or in the horizontal case a common
height $b$ would have to equal $H$ even at
a fixed interior pin, both impossible.

In the nonlinear case write $e=p_a$ for the
center abscissa. Then $w<e$ in the open gap
and $dw/dH=H/(w-e)$, of large negative
magnitude by smallness of $|e|,|w|$ relative
to $h$. Thus toward the larger parameter
$s_2$ we have $w$ increasing, $H$ decreasing.
Since the two ends have equal $F_e$ and $J_0$
is nondecreasing on the intervening negative
interval, $e\le0$. At $e=0$ the two passages
would share the arc by constancy of $J_0$
and negativity of $p$. Otherwise cut $B$ at
$s_2$. The new face at height roots gives
the strict positive residual
$2(p_a-e)(w_2-w)$ near that end, since
$a=H-H_2\to0$. As in §86 this would force
the same nonlinear support and $p_a=e$ as
all witnesses shrink to $a=0$, impossible.

### At the contact itself

By total disconnectedness of the common image
there is no interval of contacts. Thus our
contact is isolated locally by the preceding
gap assertion, with a noncontact passage on
each side.
Each has a single support nearby. Neither
can be horizontal: an approach with $s<t$
is excluded by the cut at $t$ just used,
and $s>t$ would require $h(s)<h$ for a
whole interval on the right of $t$, contrary
to (88).

Now repeat the comparison taking $T\to t$
as in (88), each time on a sufficiently small
neighborhood. By overlap the supports persist.
Since $p_b\to v$ and $a\to0$, the inclined
line is impossible and the nonlinear support
has $e=0$. On it $J_0$ has the contact value.
At a noncontact on the left,
$$
               H^2-w^2> h(s)^2-p(s)^2
$$
since $w=p(s)-\ell(H-h(s))$, $H>h(s)$
and $|v|=O(h^2)$ by (85). Thus $s<t$ by
monotonicity of $J_0$. Both time sides would
use the same germ of the nonlinear level,
impossible by S. This proves the claim.

### A bound at the same height

For every point $(w,h)$ on $Q$ with $w<v$
we also have
$$
                              w\ge v-h.                         \tag{89}
$$
Indeed at nearby regular heights $H>h$ take a
$D$ position close to $(v,h)$, available by
(88) for all sufficiently close heights. The
bound with that position follows from the
two-output test (62): in a strict violation both
positions have negative abscissas and a left
shift through $\sqrt{(\Delta x)^2-H^2}$ gives
two genuine horizontal outputs strictly inside
$L$. Thus a violating point at height $h$
cannot have arbitrarily close points of $Q$
at greater heights, by continuity and omission
of countably many exceptional levels.

To cover tangencies we show that near such a
violation $Q$ would have to be horizontal.
Use (69) with both terminal parameters at $T$
as in (88), close to $t$, and start $B$ on
the horizontal as for $s\le0$ in §86.
Both $D$ windows have $|p|=O(h^2)$: the upper
bound follows from (85) at $T$, and for the
lower bound use first $J\le J(T)=O(h)$ and
$G\ge0$ to bound every height by $O(h)$.
In fact when $p\le0$, $J=G-dp+2Sh$.
Every $D$ position on the windows at height
$h$ has negative abscissa, since at earlier
times than $t$ it is even smaller than $v$ and
on $[t,T]$ we retained negativity. This persists
for heights sufficiently close to $h$.

Here $w<-h$. The residual on $a=0$ is strictly
positive, and on the initial $B$ face negative
as in §86. At roots with $b>0$ one has
$p_b>w$ and strictly negative output by the
bounds. On the horizontal with $b=0$ the same
strict inequalities follow from
$(p_a-w)^2=(p_a-B_x)^2+H^2$ and $p_a>w$.
Indeed $C_x=w+B_x-p_a<0$ since $B_x\le0$
and $p_a>w$. The attachment exception in §86
would have $B_x=p_a$ on the pure negative
horizontal, also excluded there. Hence the
three alternatives apply. But in the inclined
line or nonlinear case height itself is a
local parameter on the pin support since
$w<p_a$ in the level case. This gives higher
positions arbitrarily nearby. Therefore $Q$
is locally horizontal at the violation.
The full component at this same height with
$w<v-h$ cannot end toward smaller abscissas,
by injectivity and this local assertion.
The window starts below and ends above $h$.
This contradiction proves (89).

## 103. Gluing the two pin faces

Fix a parameter as in (88). Use (69) again with
$P=(w,H)$ moving on $Q$, $A=(p_a,a)$ on
$D^+$ and $B=(p_b,-b)$ on $D^-$. The closed
pin faces are specified by
$$
         \max(t_A,t_B)=t,\qquad w\le v,                         \tag{90}
$$
where $t_A,t_B$ denote the times on the same
graph. Their union in the two graph parameters
is an interval. On it we use the equations
$$
       a+b=H,\qquad
       (p_b-w)(2p_a-p_b-w)-a(2H-a)=0
$$
and the negative horizontal output $C_x=w+p_b-p_a$.

### The boundary count

On the height equation at the two ends of
the interval in (90) we get the following signs.

* At $a=0$, $b=h$ the residual is $w^2-v^2>0$
  by $w\le v<0$ and no contact.
* At $b=0$, $a=h$ the residual is
  $(w-v)^2-v^2-h^2<0$ by (89).

On $w=v$ the residual is strictly negative.
For $t_B=t$ use $a>0$ there by no contact.
For $t_A=t$ one has $-(p_b-v)^2-h(2H-h)<0$.
The $Q$ end positions are clear by height,
taking $t$ sufficiently small in comparison
with the terminal height.

Consequently the count modulo two is the count
at $a=0$ of crossings of height $h$ on $Q$
with $w<v$. This is odd. At that height the
restriction says $s<t$, and at $s=t$ we
always have $H>h$ by the absence of right
positions and of contact at $t$. Thus the
scalar count starts below $h$ at $s=0$ and
ends above it on every cutoff that can
intervene.
Equivalently use boundary winding against the
positive residual axis, perturbing to finite
crossings inside the strict margins. There is
no need for finitely many components in the
pin restriction: one may interpolate $w$ as a
cut function within the boundary clearance.

At all roots we have $a,b>0$, $w<v$ and
$p_b>w$. Indeed on the $A$ face $p_b\le w$
would give a nonpositive product since $w<v=p_a$.
Thus $C_x<p_a$ and $C_x<0$, the latter immediate
on the $A$ face and following from
$C_x<(p_b+w)/2$ on the $B$ face.
The four slots are separated. Use a genuine
negative horizontal interval with slack for
$C$. All these comparisons persist on a small
closed interval of the output $t$, even if
(88) was required only at the original pin.
The degree is the same with the additional
equation $\max(t_A,t_B)=t$, on fixed graph
windows extending past the interval: use the
maximum and the parameter of its two successive
faces as product coordinates near it.

We can use these tests on W exactly as in the
earlier pin arguments. Both graph parameters
are retained. Thus no separate choice of
passages at a changing pin is made: the fourth
test uses their maximum continuously. By N §§1–2
there is a limiting connected family spanning
the small output interval. All uses of positive
area are uniform on this compact test.

### The local alternatives

Use §86, since $C$ is genuine, with $A,C$
differing in both coordinates and $B,P$ off the
horizontal at opposite height signs. In the
parallel case each height is fixed. In the
vertical case $A$ has abscissa $e$ and $B$
has $F_e$ fixed. In either case $p$ is
nondecreasing on the output interval. In fact
on the $A$ times this follows by constancy or
the horizontal, and on the $B$ times use the
horizontal or (85) with
$F_E=F_e+2(E-e)p$.
The two time projections are intervals by
connectedness, covering the output interval.

In the remaining case $B,P$ are on one line
and $A$ is on the reflection of the horizontal
in it. Write the equations as
$$
 p_b=e+\lambda b,\qquad w=e-\lambda H,\qquad
 p_a=e+\frac{1-\lambda^2}{2\lambda}\,a,\qquad
 \lambda=\frac{p_b-w}{b+H}>0 .
$$
On output times the $A,B$ lines in folded
coordinates can meet only if their slopes
agree, since the heights are positive.
Consequently either $p$ is locally nondecreasing
or we have on a whole neighborhood
$$
                 p=e-\gamma h,\qquad
       0<\gamma=\frac{\lambda^2-1}{2\lambda}.                  \tag{91}
$$
Here if $h$ decreases with $t$ on the line,
$p$ increases, so the exceptional alternative
requires $h$ increasing and $p$ strictly decreasing.
In this alternative every pin has a witness
with $t_A=t,\ t_B\le t$ and
$$
               p_b=e+\lambda b,\quad
               H=h+b,\quad w=e-\lambda H .                    \tag{92}
$$
The constants in (91) and (92) are determined
by the affine graph in (91) alone.

## 104. The end of a negative descent

On any sufficiently short closed component
between successive zeros with $p<0$ inside,
$p$ has a single initial descent as in (91),
followed by a nondecreasing part. To see this
use absolute continuity. At any interior time
where $p'<0$, $h$ increases to first order
by the definition of $t$, so (88) applies.
Thus the open set of times having a neighborhood
of the strictly decreasing form (91) accounts
for all negative derivative times. Each
component has one affine formula by overlap.
It extends backwards to the start of the
negative interval: at any earlier endpoint
in its interior, (88) would hold by the
strict increase immediately to its right.
Section 103 then extends the same affine
formula farther back, a contradiction. There
can be only one descent and absolute continuity
proves the assertion after it. Since the starting
zero has positive height by oscillation, the
intercept $e$ of this descent is **positive**.

By (92) this gives positions with $p>h$
arbitrarily early. Choose one such early time
$T$, and take the minimum $p_*<0$ on $[0,T]$.
It is attained at the end of a descent with
positive terminal height $h_*$. Since $J$ at
the minimum is at least $2Sh_*$ while
$J(T)=O(p(T))$, we have $h_*=O(p(T))$.
Thus every position on the short graph at
height at most $3h_*$ has $p\ge p_*$. Indeed
after $T$ a negative value at such a height
would give
$$
                  F_E\le9h_*^2<F_E(T).
$$

Take (92) to the end of the descent.
At each witness $b<p_b$, and
$F_E(p_b,b)\le F_E(p,h)\le h^2$ implies
$b\le O(h^2)$ since $E>0$. Pass to limits.
There is a point of $Q$ with
$$
       h_*\le H\le2h_*,\qquad
       w=e-\lambda H
       \le p_*-(\lambda-\gamma)H<p_*-H
$$
since $\lambda-\gamma=\sqrt{1+\gamma^2}$.
This is impossible by the two-output test.
Indeed any position of $D^+$ at that height
has abscissa $p\ge p_*$, and a horizontal
shift to the left by
$\sqrt{(p-w)^2-H^2}$ puts both outputs strictly
on the negative ray. For $p>0$ use $p-w>p+H$.
The strict margins persist at nearby heights,
and there is no need for regularity of $Q$
at this witness.
If necessary follow its maximal constant-height
interval toward the smaller abscissa, using
injectivity there. This interval is internal to
the $Q$ window since the window starts below
and ends above the indicated heights. Thus the
strict violation also occurs at nearby ordinary
heights, avoiding the countable exceptions in
S §1. At such a height one can use the pin on
$Q$, a genuine crossing on $D^+$ and the two
genuine straight outputs as in (62).
This contradiction proves §101. $\square$

## 105. A level arriving at an inner joint

We use ordinary W and the terminology of Steps (52).
At a joint take the horizontal and vertical supports
at widths $\ge a$ and $\ge b$ respectively, $a,b>0$,
with positive lengths available. Let the reflected
horizontal pair leave the supports downwards with
positions $(\pm X(u),-u)$, $u\ge0$ small. Let the
vertical pair leave to $(v(t),\pm Z(t))$, starting
at $(0,\pm b)$ at $t=0$. Assume $v\ge0$ with positive
values arbitrarily early, and
$$
                 Z^2-v^2-2av\quad\text{nonincreasing}.
$$
Assume that the folded position $(v,Z)$ is injective
on a short initial interval. These assumptions on the
second pair hold at the start of a regular horizontal
change from inner to outer in §107 below, once confined
to its strip.

**Lemma.** The first pair cannot start on
$$
            X(u)=\sqrt{a^2+2Nu+u^2},\qquad N>b .             \tag{93}
$$
This includes $N=a$ and allows infinitely many early
zeros of $v$. Only the short passages just described
are needed.

### Pinning the upper departure

Write $C=(v,Z)$, $B=(w,-Z')$ on the indicated departures,
including at $B$ the preceding vertical ray of increasing
width. Use $P=(X(U),-U)$ and $A=(-X_A,-u)$, including
at $A$ the preceding horizontal of increasing width.
Thus $X_A=X(u)$ on the curved side and $u=0$ on the
straight side. The equations are
$$
 \begin{split}
 X(U)&=X_A+v+w,\\
 H&=Z'-Z-U-u=0,\\
 R&=(X(U)+X_A)(v-w)-(2Z+U+u)(U-u)=0 .
 \end{split}                                                  \tag{94}
$$

Take the preceding $B$ interval of fixed small length.
Then take the $A$ interval so short that the resulting
values of $U$ with $v=w=0$ and the values of $u$ are
small compared with this length. Retain a $P$ interval
with slack beyond all these values. Use a still shorter
departure at $B$, ending with $w>0$, and finally a
very short $C$ interval ending with $v>0$. Eliminate
$U$ by the first equation. For fixed $v>0$ it is
strictly interior. The degree of $(H,R)$ at the final
pin is odd.

Indeed $H>0$ at the preceding $B$ end. On $H=0$ the
sign of $R$ on the curved $A$ side is the sign of
$$
                         (N-Z)v-(N+Z')w                       \tag{95}
$$
by substitution. On the straight side, $U\ge0=u$.
Hence at the far departing $B$ end, $R<0$ on $H=0$
by taking $v$ sufficiently small compared with its
fixed $w$. At the far preceding $A$ end the positive
margin of $U$ gives $R<0$ too. At the far departing
$A$ end the equation $H=0$ requires $B$ on the preceding
vertical, so $R>0$ for $v>0$. On this last edge $H$ has
opposite strict signs at the ends. This proves odd
boundary winding. These checks also show that every
boundary root away from the final $C$ face has $v=0$,
and at all such roots
$$
          v=w=0,\qquad U=u,\qquad Z'=Z+2u .                    \tag{96}
$$
Indeed at $v=0$ the curved-side formula forces $w=0$;
on the straight side the two terms in $R$ then force
$w=U=0$.

By N §§1–2 obtain a link from such a boundary root
to a final pin, since declaring the final face positive
and the other boundary roots negative gives the odd
degree obstruction. All roots here have uniformly
positive area. At any horizontal alignment the equal
ordinates of $A,P$ and the first equation force (96),
with the sole apparent exception $u=U=0$ which gives
the same conclusion since $X_A\ge a$.

### No connection

In the network case any limiting horizontal interpolation
of N §3 therefore stays at (96). Each slot time on $B,C$
stays in one connected component of its zero-abscissa
set. We only need the following alternatives on such
an interpolation through the starting boundary root:

* the $B$ time is on the preceding vertical or at its
  endpoint $t=0$,
* or the two times are in the same zero component of the
  matched departure, extended at $B$ by its preceding
  vertical.

In fact on the initial $C$ face the $C$ time is zero;
$Z'\ge b$ forces $B$ on the preceding vertical or at
zero by the order and injectivity. On the far departing
$A$ face the $B$ time is strictly on the preceding
vertical. The only other possible face is $U=0$,
where $Z'=Z$ gives identical departure times. The
component at time zero contains no positive time by
the hypothesis on $v$. This proves the alternatives
and their persistence.

We exclude a part on one limiting assignment from any
of these aligned positions to positive $v$. As in N §2
the supports stabilize. If $N\ne a$, a moving conic
slot at $A$ or $P$ fixes the rectangular hyperbola
centered at $(0,N)$, forcing $B,C$ on the two separate
lines $x=0$, $y=N$. At an aligned position both are
strictly below $N$ by shortening, impossible. Such a
moving slot is necessary. At positive $v$ the slot
$P$ is on the open conic, so if it never moves, the
aligned $U$ is positive and $A$ must move from $u=U$.
Here and below one can use the part up to the first
exit from the axis: if $v=0$, (96) holds also on the
assignment, and moving $u$ there already moves both
conic slots.

If $N=a>b$, the moving inclined line at $P$ or $A$
and the opposite aligned position force the same origin
$(0,N)$ for a perpendicular pair. This is again impossible.
In a parallel assignment at most one of $A,P$ moves,
and both $B,C$ must move on parallels of slope $1$ or
$-1$. Neither can move vertically. Starting at a zero
of abscissa on a departure, motion to the right on
either such line is strictly **forward** in its time,
since $Z_0\le b<a$ there, and
$$
                  (Z_0\pm v)^2-v^2-2av
$$
strictly decreases as $v$ increases. In the same zero
component both would have to start at its rightmost
time and use the same forward germ, impossible since
their folded lines have opposite slopes. In the other
alternative $B$ must start at time zero. If the
departure has an initial germ of either indicated
slope, take the short departure windows inside this
germ from the outset. The only zero there is zero,
giving the same contradiction.

This proves the exclusion for one assignment, including
a link entirely on it. In a network the initial boundary
witness must belong to the limiting marks unless the
part attaching it lies entirely in $v=0$, in which case
the limiting direction is horizontal anyway. More
explicitly, on any part with $v=0$ both times at $B,C$
remain in their respective zero components. Such a
part is horizontal and preserves the alternatives
above. A part reaching positive $v$ is excluded as
just proved. Thus N §3 gives horizontal interpolation
through the indicated zero components, and the final
positive witness cannot belong to it or attach to it.
This proves the lemma. $\square$

## 106. One strict passage through the joint

Here is a more general version when $v>0$ immediately.
Keep §105 except for (93) and the parametrization
by $u$. Write $(X(t),u(t))$ for the first folded
passage, starting at $(a,0)$, $u>0$ thereafter.
Assume on every sufficiently small initial interval
$$
    F=X^2-a^2-u^2-2bu \quad\text{is nondecreasing},
    \qquad F>0\quad(t>0).                                     \tag{97}
$$
Suppose the first passage admits a Lipschitz
parametrization on compact intervals away from zero.
Then this configuration is impossible too.

If the second passage starts horizontally, use a
pin $(X,-u)$ on the first and the three positions
$$
      (-\sqrt{a^2+F},0),\quad
      (0,-b-u),\quad
      (X-\sqrt{a^2+F},b).
$$
They lie in genuine punctured straight intervals
after shortening, with strict slack at each pin.
Eliminate by midpoint and use the regular scalar
$X^2-(X-v)^2=2bu+u^2$. Thus genuine crossings give
a positive-area root. We may assume there is no
initial horizontal side on the second passage.

Choose a short terminal time $T_0>0$ on the first
passage such that
$$
    F(T_0)>F(t),\qquad
    F(T_0)-F(t)\ge\rho|u(T_0)-u(t)|\quad(0\le t<T_0) .
$$
Use a point of positive derivative in a compact
Lipschitz chart of gain, with $\rho>0$ small.
In the box (94) take both first-pair departure
windows through this time. Take the preceding $B$
interval before choosing $T_0$ and the departing
$B$ interval afterwards, ending with $w>0$.
Use a short preceding $A$ interval too. At each
sufficiently short positive $C$ pin the degree is
odd.

### Homotopy to (93)

Interpolate $F,u$ on the first passage to
$F(T_0)t/T_0,u(T_0)t/T_0$ and recover the positive
$X$ from (97). The end inequalities are uniform.
At $v=0$, $Z=b$, a root with $w>0$ would give
$$
  (X(U)+X_A)w=(Z'+b)(u-U)
   \ \le\ Z'^2-b^2\ \le\ 2aw+w^2\ \le\ (X(U)+X_A)w .
$$
Here and in (94) $X(U)$ now denotes the width at
the $P$ time and $U$ its downward displacement.
Equality would give $U=0$, impossible. Hence all
such roots have (96) with $B$ on its preceding
vertical or at zero.

A boundary root at positive pins tending to zero
is therefore possible only near a root with one
first-pair time $T_0$ or on the initial $P$ face.
The latter is excluded by $X(U)=a$ there.
At time $T_0$ the other first-pair time tends to
$T_0$ too, by the strict end value of $F$. Thus $B$
is on the vertical, and (94) requires equality of
$$
                   F+2(b-Z)u
$$
at these two times. This contradicts the uniform
end inequalities since their widths differ by $v>0$.
Consequently there is no boundary root for small
positive pins, uniformly in the homotopy. At the
end we have (93) with $N=b+F(T_0)/(2u(T_0))>b$.
Shorten just the departing $A$ window to half its
parameter length. The same argument works uniformly,
by strict end inequalities on the resulting conic
and injectivity on the intervening parameter range.
Choose both preceding $A$ and departing $B$ windows
sufficiently short in the first place. Now §105
computes the degree.

### The resulting link

Take the initial $C$ face and the final pin as
the two prescriptions. Every initial-face root
has the same first-pair times. Indeed equality at
two times would give an interval on one level of
$F$, hence injectivity there. A horizontal aligned
continuum from this face cannot reach $v>0$.
There $v=w$, so both $B,C$ would have to move
through the initial time onto the second passage.
On the larger of their two time parameters take
a first attainment of a short positive level of
the abscissa. Both times would be equal, so
$u=U=0$ by midpoint and $v=w=0$. This argument
also applies to aligned interpolation in the
individual projections by N §3.

A part on one assignment from an initial-face
root to positive $v$ is impossible. If the
initial $u$ is positive, $B$ starts in the pure
punctured vertical. As in §80 (the argument
with a stationary slot in a pure interior) its
support is vertical. Thus $C$ starts horizontally
or vertically, both excluded. At $u=0$ the $P$
slot moves with $X>a$ and $U>0$. If the preceding
vertical at $B$ is used the same conclusion holds.

Otherwise, if $A$ moves it cannot use its horizontal
side: the opposite moving support would require
$P$ horizontal or vertical. The two moving $A,P$
then share a folded initial subarc. If on a nonlinear
level, its reflection in the vertical agrees with that
level, so its center is on the vertical and its axes
are horizontal and vertical. The complementary level
for $B,C$ is zero, impossible since $C$ departs in
neither direction. If on two lines, they are neither
horizontal nor vertical, and symmetry rules out
parallels. Perpendicularity forces slopes $\pm1$
and the origin $(0,a)$ for this pair. Again $B,C$
are on a zero level with horizontal and vertical lines.

If $A$ does not move then $B,C$ both move by N §2.
They share a folded initial subarc. Apply exactly the
same symmetry argument to these two positions
instead, now forcing $P$ onto horizontal or vertical
lines, impossible.

In a network the part from the initial witness
to the aligned set, if necessary, thus keeps $C$
at time zero and stays horizontal by (96). The
limiting direction is horizontal and its marked
interpolation stays on that face. The final witness
cannot be on it or join it on a single assignment.
This proves the assertion. $\square$

## 107. A regular staircase

Consider a chain starting with a terminal vertical
motion at a collapse $A=P=O$ and ending with a
terminal horizontal motion at $B=C=U$. Between them
let there be $2n$ regular motions as in Steps (73)–(75),
$n\ge1$, horizontal then vertical in alternation. The
first and last joints are inner in both pairs, the
intermediate joints alternate outer and inner in both.
Use the same time visits at the joins. Throughout these
reductions assume the nonzero section tests of Steps
(55) and O §§95–100, including splicing on embedded
windows, for the passages under discussion. Keep the
order hypotheses at (73).

### Directions of the steps

Normalize one internal motion to go vertically from
an inner end at height zero to an outer end at height
$d>0$. Write the support intervals
$$
                   [-m,-b],\quad [b,m+2d].
$$
Use $\delta_i,\delta_o$ for the signs of the transverse
departures at the inner and outer ends, respectively.
The two slots at one end have the same signs because
they are matched there. The inner sign is fixed on a
short departure, allowing zeros. Indeed at the outer
joint the far vertical position relative to the
outer center, with its opposite interior, is at
ordinate $b$ in the present coordinates. There is a
horizontal position with its opposite interior too,
from the other regular motion at that outer joint.
Use Steps (66) there.

First suppose the opposite sign is unavailable
at the outer departure. Thus both signs are fixed
and the same. By O §95 the reflected width $X$ is
strictly monotone on the open motion. The required
local injectivity follows at all times from one
monotone fixed quadratic, by (73), since the two
anchor changes have distinct heights. Between a
last visit to zero and a first subsequent visit to
$d$ both active orders $S,T$ are nonincreasing.
For $S$ this is (75). For $T$ one may use the last
zero on the whole motion and stop at the first
$d$ thereafter, using the outgoing smaller widths
as in (75).

On this crossing the two formulas are
$$
                S=X^2-(m+Y)^2,\qquad T=X^2-(b+Y)^2.
$$
If $X$ is decreasing both orders strictly lose
overall. This contradicts the spliced sign rule
of O §§96–98 since both active ends are lower
with equal departure signs. Thus $X$ increases.
Now $Y$ cannot repeat a level, since $S$ is
nonincreasing. Hence the passage goes strictly
from zero to $d$ and $T$ is constant throughout:
$S$ drops strictly overall since $T-S$ gains,
and any drop in $T$ gives the same contradiction.
Furthermore at the inner lower endpoint $-b$
the transverse departure cannot have negative
longitudinal displacement arbitrarily early at
nonzero transverse displacement. That would give
the same negative order by O (112) on this
plateau.

We have proved the strip property $0\le Y\le d$
when the two departures have the same fixed sign.
In the remaining case choose an outer sign opposite
to the inner. On $Y<0$ and $Y>d$ the active anchors
are on opposite supporting positions. Thus in each
region O §100 applies with arbitrarily large $e$
of one sign, including the version allowing one
oscillating departure. This forces monotonicity
of $Y$ in each component by taking a limit, so
neither region is visited.

Consequently the departure sign of each regular
motion along its own axis is fixed at each end,
pointing toward its other center. For the first
and last regular motions an adjoining terminal
departure is also fixed by Steps (66) at the
outer joint, as above. In particular the
equal-sign alternative just considered or the
opposite-sign alternative now holds at each
motion with no remaining ambiguity.

These alternatives agree across neighboring
regular motions. To check this take the signs
$\epsilon,\epsilon'$ of the displacements of
the two centers on their respective axes,
measured separately from inner to outer.
For each motion the far end with opposite
position interior has relative sign $-\epsilon$
or $-\epsilon'$ at **either** type of joint,
by (73). Call the departures at the far ends
$d,d'$. Thus $\epsilon d=\epsilon'd'$ by (66).
At the joint itself the two departures have
signs $\epsilon',\epsilon$ if inner and
$-\epsilon',-\epsilon$ if outer. This gives
the assertion.

As soon as two regular motions meet at an inner
joint, the equal-sign alternative is impossible.
Indeed on the neighboring motion the reflected
width strictly increases going from inner to
outer. Hence the departure of the first motion's
support at $-b$ has the forbidden negative
longitudinal displacement on the $T$ plateau.
This proves the opposite-sign alternative for
$n\ge2$. For $n=1$ we retain it as a hypothesis
when needed; the only other possibility just
found requires two full $T$ plateaus.

In the opposite-sign alternative, after reflecting
coordinates take the regular changes in the order
right, up, right, up, and so on. Indeed a reversal
of sign between consecutive horizontal steps
would give equal signs on the intervening vertical
motion, and likewise with the coordinates exchanged.
At the first center the incoming terminal motion
comes from below locally, allowing returns to
the central row; at the last center its outgoing
counterpart leaves to the right locally.

### A strict turn and a returning departure

In §106 suppose the hypothesis $v>0$ is relaxed
to $v\ge0$, with both zeros and positive values
arbitrarily early. Suppose additionally that
for some $m>a$
$$
                  Z^2-(m+v)^2\quad\text{is nonincreasing}.
$$
This holds on the initial part of the regular
horizontal motion just discussed. The conclusion
of §106 still holds, in fact with just $F$
nondecreasing rather than strictly positive.

Indeed take positive excursions of $v$ tending
to the start. The end widths on each are
distinct by injectivity. Reverse each excursion
so its two zero-displacement widths are ordered
$s'<S'\le b$. At the smaller-width end the
through condition of Steps (57) holds by $v\ge0$
on both sides. Take $T$ the first attainment of
$u=(S'-s')/2$ on the first departure. By the
**first inequality** of Steps (62), using $m$
for the anchor in the $Z$ order,
$$
                              X(T)>m .
$$
For clarity the proof needed here begins with
the pin test at a first record in Steps and ends
before the upper bound on $H_*^2$. It requires
neither a return of the $X$ passage nor an upper
bound on its terminal width, nor a through
condition on that passage at its beginning.
It uses only the order $X^2-(b+u)^2$ up to $T$,
the order $Z^2-(m+v)^2$ on the reversed
excursion, the bound $S'\le b$, and the indicated
through condition. For small excursions we can
keep $X>u$ up to $T$ and $Z>v$ throughout as
required there. Since $T$ tends to zero while
$X(0)=a<m$, this proves the assertion.

## 108. Narrow sections without an embeddedness assumption

Here is a modification of O §§95–100. It applies to
any ordinary matched time intervals as in (55), with the
same hypotheses on the support intervals and the choices
of variation or plateau. The folded passage $Z=(X,Y)$
on the compact time interval $W$ need **not** be
embedded. We require that the positive-width and support
assumptions of the particular section being used hold.
In particular in O §96 we still use $0<i<o$ throughout
the relevant height range.

### The time restriction

Choose an increasing homeomorphism $\rho$ of $W$ onto
$[0,1]$, used only to define the boundaries
$$
               |\rho(s)-\rho(t)|\le\delta_j,\qquad
                           \delta_j\downarrow0 .               \tag{98}
$$
It can be chosen so that none of the new faces contains
a pair $Z(s)=Z(t)$. To see this take all pairs of
disjoint compact subintervals with endpoints from a
fixed countable dense set including the ends of $W$.
In each product the coincidences project to compact
totally disconnected sets on both intervals. Indeed
if one projection contained an interval, its nontrivial
image would contradict the common-image assertion of
N §2. For each fixed positive $\delta_j$, avoiding
the prescribed distance on the two projected sets is
open and dense among increasing homeomorphisms.
Starting with any such homeomorphism, use a fine
partition with interior nodes missing both image sets.
Within each cell compress their compact inner portions
into an arbitrarily small interval. One may use a
one-sided interval at either global end. The centers
of these finitely many small intervals can be chosen
in order to avoid the finitely many distance equalities,
including at the two global ends for $0<\delta_j<1$.
Make the intervals sufficiently short and interpolate
increasingly. The change is uniformly small with the
mesh, and so is the change of inverse by uniform
continuity. Use Baire in the complete metric of
uniform convergence of map and inverse.

Consequently every connected set of matched parameter
pairs in $W^2$ meeting the time diagonal remains on it.
Its distance in (98) has connected range and omits
the $\delta_j$. This includes an interpolated reflection
on the same two passages, retaining the actual times.

### The degree

Take $j$ first, then the tails arbitrarily short at
that fixed $j$, and the approximating stages sufficiently
late. In O §§95,100 apply the cut in (98). With zero
tails each boundary root under consideration would
require $Z(s)=Z(t)$, impossible on the new faces.
At the original reflected time boundaries, take $j$
sufficiently large: a limiting boundary root as
$j$ increases would be diagonal at such a boundary,
excluded in the original construction. Thus these
clearances persist with short tails. On a strict
extremum cut the extracted equality of scalar values
and the coefficient signs still give zero degree.
The same applies to the plateau cut $g(t)=t-\tau$
on a short plateau. Indeed the scalar values are
constant on this window. For the perturbation
argument it suffices that all roots on the cut
satisfy the weak sign condition on the perturbed
residual. Equal positions at distinct times in
the interior cause no problem. The tail homotopy
for one oscillating departure in O §100 is unchanged:
the new faces are protected already at zero tail size.

For O §96 take $\delta_j$ small at the two selected
times. Each has an embedded neighborhood by the fixed
monotone order there, or a strict derivative comparison
to the chosen value, which suffices. On either support
end at zero tail size the cut fixes one selected time
and (98) puts the other time in this neighborhood.
Consequently equality there forces the same time.
Time boundary clearance follows as before from the
distance of the range of $\theta$ to the time ends.
In applying the plateau shear in O §96 the changes
can be taken arbitrarily small at this fixed $j$.
The new faces remain protected, including during
tail straightening and the change to extended bounds.
Distinct selected times in our use have distinct
positions or lie on disjoint time neighborhoods on
which the local shears may be performed separately.
For the latter option, (98) is taken so small that the
two localizations are disjoint in the product.

After elimination in O §96 the reduced domain has
$t=\theta(v)$ and $|\rho(s)-\rho(t)|\le\delta_j$.
Use the same chord calculation just on its boundary.
A symmetric real lift of the argument of
$$
                 \frac{V(t)-V(s)}{t-s},
                 \qquad V=(X^2-Y^2,2Y),
$$
exists off coincidences and the diagonal by §78.
Indeed use the right-hand walk interval, reversing
time if needed. The change to $V$ preserves the lift:
the chord difference is transformed by an upper
triangular matrix with diagonal $X(t)+X(s),2$,
both strictly positive, so use the straight-line
homotopy from the identity. For quotients with
opposite time orders use the same lift under
interchange. These arguments apply also after a
small plane shear. If independent local time shears
were needed, first take the lift before the shear.
On the new time faces compact clearance transports
it. At the two short end strips about the selected
times use the single plane shear of that neighborhood
to transport the lift there, agreeing by continuation
on their overlap with the time faces.

Thus the limits of the chosen quotient angle from
the two sides agree at either selected time. To
check this, the small straddling chords used in
O §96 have uniformly nonzero quotients by the
nonzero derivative there. At a plateau take the local
height parameter before the shear. Now interpolate
to $U(v)$ as there. This is a homotopy of boundary
values only; no lift at interior coincidence pairs
is required. The new time faces have a positive
minimum chord length at this fixed $j$. Use the same
positive frame and sign computation as in O §96,
with $s-t$ having strict opposite signs on the new
time faces. Equivalently parametrize the reduced
rectangle by $\rho(s)-\rho(\theta(v)),v$. This
proves the unchanged integer formula (131).

Finally let $j$ increase after these limits. All
remaining section roots are diagonal by (98);
every original diagonal root is included. This gives
the same limiting section data used in the nonzero
section hypotheses, with the actual two reflected
times retained. In particular wherever these tests
are available on the matched passage with (98),
any two available opposite roles on a compact window
in $0<i<o$ can be compared directly, with no
local injectivity requirement in the transport
of O §98.

## 109. Two returns when the long width exceeds the anchor

Here is a variation of Steps (57)–(65). Use the same
two excursions, coordinates, order of the times and
through conditions at the two low marks, but put
$S=b$ and **replace** the bound $a\ge R$ in (57) by
$a=r$. Thus
$$
 \begin{gathered}
 (h,u):(r,0)\longrightarrow (R,0),\quad
 (v,k):(0,s)\longrightarrow (0,b),\qquad
               u,v>0\text{ internally},\\
 h^2-(b+u)^2,\quad k^2-(r+v)^2
                       \quad\text{nondecreasing}.
 \end{gathered}
$$
Assume further that

* $h$ is strictly increasing and $R>r+2\max v$,
* at $A=(-r,0)$ there is no through line or
  rectangular hyperbola, and
* at $P=(R,0)$ any such through traversal is
  nonlinear with a horizontal minimum of ordinate.

In the last condition it suffices to have $u\ge0$
at arbitrarily close times on the other side.
These hypotheses are impossible.

### Boundary and high marks

If $2\max u<b-s$, run the proof of (58). The
only change in the boundary list is that the
$t_2=1$ face may have noncorner roots. They have
strictly negative angle since $0<t_1<1$, using
$R>r+2\max v$ and the corner rule at equal times.
Thus all trimming, corner and degree arguments
there still apply, including the high cut with
negative angle. In the nonconstant limit a
positive mark at $t_1=0$ cannot move on an
assignment by the through rule. This excludes
a single assignment or a network with $\phi\le0$.
For $\phi>0$ proceed as in (61) at the low $B$
mark. If instead the negative witness is at
$t_2=1$ the moving marked $P$ has a horizontal
minimum. This applies to a nonconstant limiting
attachment as well: motion on an inward line or conic
forces strict monotonicity of the transverse coordinate
near that end, so the end was restored. Its center
has abscissa $R+\tan(2\phi)d$, $d>0$ as in (61).
At alignment a $B,C$ slot would have to reach this
center, impossible by the width bound. The cases
shrinking to corners are unchanged. This proves
$2\max u\ge b-s$.

Take $T$ the first attainment of $(b-s)/2$.
As in the paragraph following (64), no line or
rectangular hyperbola passes through the $B$
time at $z_1=0$. This proof uses only the local
order comparisons in (57), the given through
condition at $B$ and the first-record box up to
$T$. In particular the argument excluding strict
$Y<0$ on the noncentral points of that box uses
no comparison of $h(T)$ with $R$.

### The record face without a width bound

Take $0<p<T$ a strict first record of $u$ close
to $T$. Use the slab and signs of (64)–(65),
retaining the negative $t_2=1$ face just discussed.
No lower bound on $h(p)$ beyond $h(p)>r$ is needed.
In fact compute on the **union** of the two positive
faces $t_1=0$ and $t_2=p$. Increase $h_2$ on the
first by a large constant $L$ and on the second by
$L(1-t_1/p)$, interpolating simultaneously.
The deformations agree at the common edge. They do
not cross any negative boundary root. At $t_2=1$
on the first face use $R>r+2\max v$. At $z_1=0$
and $z_2=1$ the strict angle and the order
comparison of (60) still exclude roots there,
since $u_2>u_1$ and the first control comparison
can only improve. On $z_1=z_2$ use $u_2>0$,
and at $t_1=t_2=p$ use $0<2u(p)<b-s$.
Thus the boundary degree is unchanged: one can
extend this homotopy over the other faces and the
box, keeping the negative boundary prescriptions
off the common frontier. For instance compute
the boundary degree on open neighborhoods of the
positive roots avoiding the negative faces, by
excision. The first face is now clear and the
degree on the second is one by the replacement of
$Y,E$ in the record-face computation following
(65). The replacements need only the first
control comparison, the unchanged equality at
$t_1=t_2$ and the strict first-coordinate bound at
$t_1=0$, all secured by the deformation.

Use the through rule on all four end marks
$t_1=0,t_2=p,t_2=1,z_1=0$, extending the
corresponding faces separately as in Steps,
and the corner and (65) prescriptions there.
All actual terminal corners here have negative
prescription. On a single assignment $A$ cannot
move from $t_1=0$. From the positive $p$ mark
the exclusion for overlapping folded $h$ times
in (65) rules out a link to (65) or a corner,
since both $h$ times would have to reach a common
time $\ge T$. The low $B$ mark cannot move,
and a link to $t_2=1$ would force $P$ to move
on a single through conic with horizontal minimum
at the end. It must also have an interior maximum
between $p$ and $1$ since $u(T)>u(p)$. This is
impossible on one branch of a hyperbola.

For a network with $\phi>0$ the high and low
negative marks are excluded as above and the
calculation at (65) applies unchanged. In that
calculation $l=h(c)>0$ at a half-height visit
is sufficient. For $\phi\le0$ the positive mark
must be $t_2=p$. The following estimate replaces
the use of $h(p)>R$.

### Width at a tilted attachment

Put $q=-\tan\phi\in[0,1)$, $H=h(p)$, $U=u(p)$.
On the attachment from the positive mark to
alignment, let $t'_1,t'_2$ be the aligned times.
As in (65), $t'_2>p$ and $t'_1\le p$ by the
overlap exclusion, so $u(t'_2)\le u(t'_1)\le U$.
The $P$ support has a horizontal maximum at
some $(h_*,u_*)$ with time in $[p,t'_2)$, using
the through rule if necessary. Here $h_*\ge H$
and $u_*\ge U$. A horizontal line at the
maximum is impossible by first attainment and
the through rule. By (61) the center is
$$
       (D,E)=\left(h_*+\frac{2q}{1-q^2}d,\ u_*+d\right),
             \qquad d>0 .
$$
The complementary lines carry $B,C$, with $C$
at the center at alignment since $E>0$. Hence
$B$ uses the perpendicular line and $C$ the
line at angle $\phi$. Write primes on the
widths and displacements at alignment.
Then $k'_1\le E=k'_2$ and
$$
 v'_1+v'_2=2D-q(E+k'_1)\ge 2(h_*-qu_*) .
$$
Also $q=(u'_1-u'_2)/(h'_1+h'_2)$, so
$qu_*\le h'_1$ since $u_*<h_*\le h'_2$
and $u'_1<h'_1$. Using midpoint gives
$$
                 q\le U/(2h_*) .                              \tag{99}
$$

Now evaluate at the positive witness on $t_2=p$.
Here $k_1=k_2-U-u_1$ and
$$
 v_1=D-q(E+k_1),\qquad k_2=E+q(D-v_2).
$$
Eliminating $d$ gives
$$
          h_*-v_1=q^2(h_*-v_2)+q(2u_*-U-u_1).
$$
Since
$$
       (2b+u_*+U)(u_*-U)\le h_*^2-H^2 ,
$$
(99) gives $2q(u_*-U)\le h_*-H$, hence
$$
         \Delta=H-v_1=h_1+v_2\le\frac{3U^2}{4H}.
$$
But $k_2^2\le b^2+2rv_2+v_2^2\le b^2+\Delta^2$,
and the remaining angle equation in (59) now gives
$$
 \begin{aligned}
 H^2-\tfrac32U^2
  &\le (v_1-v_2)(H+h_1)\\
  &=(k_1+k_2)(U-u_1)
       \le (2b+\Delta^2/b-U)U .
 \end{aligned}
$$
This contradicts $H^2>2bU+U^2$ since
$U<b/2$ and $\Delta<U$. This proves the
exclusion. $\square$

## Supplementary references

A dagger marks a citation to a separate working note omitted from this collection. The titles below identify the arguments cited in the text.

- <a id="ref-mirror-turn"></a>A constraint on reversals along reflected passages
