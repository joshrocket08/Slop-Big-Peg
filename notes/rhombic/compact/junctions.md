# Straight junctions and repeated positions

[Weak rhombic Big Peg](../README.md) · Compact limits · Research draft

Let $K$ be a compact locally connected Hausdorff limit of a sequence
of Jordan curves on which the supremal areas of inscribed rhombi tend
to zero. The vertices may occur in any order. We use the common
subsequence and the family of **traces** of
[EP](exceptional-positions.md). A trace is a Hausdorff limit
of a single genuine passage on the curves. We can include the two
limiting endpoints in these data. For assertions about the walk $f$
we assume also that the curves enclose a fixed open disk, and use
the walk of [C, Appendix W](compact.md#nested) with the
choices of [S](straight-traversals.md), including Appendix G.
There is no length assumption.

We use C Theorems 5–6 repeatedly. Every nontrivial subcontinuum
of $K$ contains a Lipschitz graph arc free in $K$. Every line
interval in $K$ is a finite concatenation of straight traces.
At all but finitely many of its positions $K$ is locally just
the line and the position is interior to a straight trace.
Any open time interval of $f$ contains a smaller one tracing
a free arc injectively, with unique visits. Disjoint closed
time intervals have totally disconnected common image.

Degrees below are modulo two. In particular one can use a genuine
traversal in a bracketing variable even if it backtracks. After
ensuring strict endpoint signs, interpolate to its projection on
the limiting graph and then to a linear traversal in the graph
coordinate, keeping the bracketing ends. With separated diagonals,
odd degree on genuine passages contradicts collapse. We use the
same test with a position of $K$ held fixed, by taking genuine
points converging to it.

<a id="star"></a>

## 1. The star at a line with an additional ray

A **ray** in this note means a straight interval of positive length
starting at the specified point.

**Star theorem.** Suppose $K$ contains both horizontal rays at zero
and the ray $L$ of points $(kw,w)$ above zero.

* In a sufficiently small neighborhood the only positions
  strictly above the horizontal are on $L$, except that for
  $|k|=1/\sqrt3$ the other ray $(-kw,w)$ is allowed too.
* Strictly below the horizontal there are either no positions
  or one ray $(ht,-t)$, $t>0$, with $|h|=|k|$. Both such
  rays are allowed for $|k|=1/\sqrt3$.

Each ray used in this description is a whole initial interval
in $K$. Thus $K$ is locally a finite union of rays.

Reflect left and right to take $k\ge0$ and put $r=\sqrt{1+k^2}$.
Use short punctured intervals on the three given rays where
there is local purity and genuine traversal, by C Theorem 5.
All tests will be in a square $|x|,|y|\le\eta$, with $\eta$
so small that all nonzero outputs on these rays in the formulas
are inside the chosen intervals. All bounds for the outputs
are constant multiples of $\eta$ depending only on $k$.

### A displacement

For every $(a,s)\in K$ in this square with $s>0$ one has
$$
         |a-ks|\le s\qquad\text{or}\qquad
          k=1/\sqrt3,\quad a=-ks .                         \tag{1}
$$
Indeed compare with the genuine height crossing $(ks,s)$ on
$L$ by the same-side argument of S §1. If $|a-ks|>s$ one may shift both abscissas in either
direction by $\sqrt{(a-ks)^2-s^2}$ onto the horizontal.
Unless each choice of shift puts some contact at zero,
the height crossing and the nonzero derivative in common
translation give odd degree. This yields (1).

Take $B=(a,b)\in K$ off $L$ and its supporting line,
and a genuine passage for $A=(z,t)$ in the square. Use
$$
       P=(q,0),\quad C=(kw,w),\qquad w=t-b,\quad q=a-z+kw
$$
as prescribed by midpoint. Perpendicularity reads
$$
                F=(a-2z+kw)(a-kw)-t(2b-t)=0.                \tag{2}
$$
Suppose the limiting passage of $A$ has $t\ne0$ throughout
and $w\ge0$, with $w>0$ on every root of $F$. If $F$ has
strictly opposite signs at its ends, some root has $q=0$.
In particular there is a position of $K$ at
$$
             A=B+\frac{|B|}{r}(k,1).                         \tag{3}
$$

Indeed one first uses full affine intervals for $P,C$ with
slack, eliminating them by midpoint. If $q=0$ is absent,
excise to intervals strictly inside the punctured rays by
compactness, using both signs of $q$ if necessary. Genuine
traversals then give the same odd degree by (2). At a limiting root $A,P$ differ in ordinate and
$B,C$ differ since $B$ is off the line. Thus this gives a
positive area bound, impossible. With $q=0$, (2) becomes
$r^2w^2=|B|^2$, giving (3).

### Above the line

Suppose first that positions $Q_n=(a_n,s_n)$ of $K$ with
$s_n>0$, $a_n>ks_n$ approach zero. We call this the outer
side. We will also treat the inner side
$$
                (k-1)s_n\le a_n<ks_n .
$$
The exceptional ray in (1) is omitted from both cases.
For $k=0$ the outer case suffices by reflection. In the
case $k=1$ first apply that $k=0$ result to exclude the
presence in $K$ of an upward vertical ray, which would be
inconsistent with $L$.

For all sufficiently small $s>0$ there is a genuine passage
of $A$ inside the upper half-square on the indicated side,
starting at height $s$, ending at some fixed height $T>0$,
and with limiting heights everywhere at least $s$. We may
also require the terminal abscissas to be bounded strictly
above zero for the inner side at $k=1$.

To verify this follow actual curves from positions tending
to $Q_n$ to their first exit from the open upper half-square
and take a limiting trace $E_n$ at each fixed $n$. The curves
exit by choosing the square small compared with the given
rays. If $E_n$ meets the horizontal or $L$ then it contains
zero. Otherwise its intersection with those rays would be
open and closed by purity. In this case use the actual
passages between positions tending to zero and $Q_n$,
in that order, for just one such $n$. If no $E_n$ contains
zero, all the traces reach height at least $\eta/(1+k)$ by
(1), since they reach a wall or the top. Use $n$ with $s_n<s$.
In either case choose a fixed height $T$ strictly between
zero and the upper height obtained. At $k=1$ choose $T$
missing the vertical position, possible by the preceding
paragraph. Take the part from the last hit of $s$ before
the upper end up to the next hit of $T$. In checking its
side, the whole portion from this last hit to the upper
end lies on the specified side in the limit. It cannot
hit $L$ by purity and connectedness above zero. Nor can
it change between the interval range and the exceptional
ray of (1), since these alternatives are separated in a
closed band away from zero. At $k=1$ on the inner side
all abscissas are nonnegative and the chosen terminal level
therefore gives the additional uniform bound.

Take **any** $B=(a,s)\in K$ on the indicated side in the
square. At a position $(z,s)$ of the passage the value is
$$
                      F=a^2-2az-s^2<0 .
$$
On the outer side $a>ks$, $z>ks$, so
$F<(a-ks)^2-(1+k^2)s^2\le0$. On the inner side put
$A_*=a/s$ and $Z_*=z/s$ in $[k-1,k)$. When $A_*\ge0$
the largest possible value of $F/s^2$ is bounded by
$A_*^2-2(k-1)A_*-1\le-(k-1)^2$, with strict inequality
at $k=1$ since $A_*<k$. When $A_*<0$ the bound is
$A_*^2-2k A_*-1\le-k^2<0$.

At the terminal height $T$, the limiting expression as
$s\downarrow0$ is
$$
                    T^2(1-k^2+2kz/T),
$$
uniformly up to vanishing error by (1). On the outer side
the coefficient is at least $1+k^2$. On the inner side it
is at least $(1-k)^2$, and for $k=1$ the special choice of
$T$ gives strict positivity with a uniform margin as well.
Thus the displacement (3) applies.

This step preserves the strictly signed offset $a-ks$
and hence stays on the same side, including the lower
bound $(k-1)s$ in the inner case. It multiplies height
by at least $1+1/r$ and at most
$1+\sqrt{1+(k+1)^2}/r$. Fix a threshold $\rho>0$ small
enough for this test through height $\rho$ and to keep all
outputs of one step in the small square, by (1). Iterate
from $Q_n$ until the first height above $\rho$. We obtain
positions of $K$ off $L$ tending to its pure punctured part,
impossible. This proves the upper assertion except for
the possible presence of a proper subset of the exceptional
ray. If that ray has positions arbitrarily close to zero,
it is present on an initial interval. For example join
one such position to zero by a short path in $K$ using
local connectedness. Above the horizontal the exceptional
ray is separated from $L$, and meets the horizontal only
at zero.

### Below the line

First, for small $s>0$ a position $B=(a,-s)\in K$ satisfies
$$
                              |a|\ge ks .                    \tag{4}
$$
For $k>0$ and $|a|<ks$ use the fixed position $B$ and
the horizontal position $(h,0)$ where $h=a+ks>0$.
In a frame with first unit vector $(k,1)/r$ the two
positions are at common transverse coordinate $-h/r$.
Their longitudinal coordinates are $(ka-s)/r,kh/r$,
differing by $rs$. Translate both longitudinal coordinates
forward by
$$
                          D=\sqrt{r^2s^2-h^2/r^2}
$$
and put the contacts on $L$. Both are strictly positive
since $D^2-(ka-s)^2/r^2=k^2s^2-a^2>0$.
The horizontal passage crosses the transverse level, and
the equal-shift test has derivative of magnitude $2D$.
These are three genuine passages at punctured positions,
giving the usual odd degree contradiction.

Suppose lower positions approach zero. There is a genuine
trace from zero to a fixed point at strictly positive depth
$T_0$ in the closed lower half-square. Indeed follow the
actual curves from approximations to the approaching
positions up to their first exits from the open lower
half-square. If any limiting trace meets the horizontal,
it contains zero by purity. Otherwise the depths at exits
are bounded below by a fixed positive number, since exits
approaching the two horizontal corners from below would
violate purity there. Take a limiting trace. In the first
case trim between positions tending to zero and the
chosen strictly lower position.

For $k>0$ suppose the terminal abscissa is positive. For
a negative abscissa reflect all abscissas, using the same
test (2) with $-k$ instead of $k$. For $k=0$ no sign
condition is imposed. We claim that every sufficiently
small $s_0>0$ has $(ks_0,-s_0)\in K$ in the positive
case (use $|k|s_0$ after the reflection), or
$(0,-s_0)\in K$ at $k=0$.

Indeed if a position is missing, choose $0<s_0<T_0$
in the open set of such depths avoiding the countably
many local extreme values of depth on a continuous
surjection from an interval to $K$. This surjection
exists by local connectedness. Write $A=(z,-t)$,
$B=(a,-s)$ so $t,s$ are now depths. Trim the actual
passage from its last hit of small fixed depth $\delta$
before the terminal point up to the next hit of $s_0$.
In the limit the end $Z=(a_0,-s_0)$ has
$a_0^2>k^2s_0^2$ with a uniform margin independent of
$\delta$. For $k>0$ this uses (4) and the sign of the
terminal abscissa, since the whole last portion to that
terminal point stays at depth at least $\delta$.

Choose $B\in K$ arbitrarily close to $Z$ at strictly
greater depth $s>s_0$ using the regular-level choice.
Then (2) at $Z$ is strictly negative by continuity, since
at $B=Z$ it is $-a_0^2-s_0^2$. At the initial depth
$\delta$ the value is positive for sufficiently small
$\delta$ and sufficiently close $B$. Indeed $z$ tends
uniformly to zero on such shallow positions by purity
of the punctured horizontal, so the limiting expression
is $a_0^2-k^2s_0^2$. All vertical outputs $w=s-t$ are
strictly positive. But (3) would give
$w=|B|/r>s$, impossible since $t\ge\delta$.
This proves the claim about the ray.

Reverse the vertical coordinate and apply the upper assertion
to the lower ray just obtained, reflecting left and right as
needed. This proves the whole statement.

<a id="folds"></a>

## 2. A vertex chosen from an arbitrary perfect set

The next two sections address a difficulty with cutting a curve at a
multiple point. We can often choose that point from an uncountable
set, but need not have an arc of choices. The usual rectangle
argument of S, Appendix G §2b, then lacks one of its intervals.
Here is a substitute that uses only secants in that variable.

Use plane positions and positive rhombi
$$
               X+Y=Z+D,\qquad |X-D|=|Y-D|,\qquad X,Y,Z\in K .
                                                        \tag{4}
$$
For fixed $D$ call a continuum of solutions **moving** if it is
nonconstant and on every nonconstant subcontinuum all three of
$X,Y,Z$ vary. A continuum means a compact connected set.

**Fixed vertex theorem.** Except for countably many $D$, a moving
family requires $D$ on one of a countable list of lines and
nonlinear rectangular hyperbolas. On any prescribed nonlinear
rectangular hyperbola, except at countably many $D$ there, no such
family can have $Z$ off that hyperbola throughout. On a prescribed
line, taken horizontal at height zero, except at countably many
$D$ there, every moving family with $Z$ off the line contains a
nonconstant subcontinuum of one of the following forms:
$$
 \begin{array}{ll}
 X,Y,Z &\text{on three horizontal lines},\\
 x_Z=b,\qquad Q_b(X)=Q_b(Y)=q, &
                          Q_b(x,z)=(x-b)^2-z^2 .
 \end{array}                                             \tag{5}
$$
There are countably many choices of supports in (5). A zero level
can use the two lines individually.

Call a line or irreducible conic **listed** if it carries a
nontrivial interval of $K$. There are countably many by the free
arc property and finite intersection. For the first assertion take
all listed lines and rectangular hyperbolas. Add the complementary
axes of each listed nonlinear rectangular hyperbola, the fourth
line when three listed lines belong to the two pairs of axes
of $xy=0$, $x^2-y^2=0$ in some orthonormal frame, and the
parallel lines obtained from three listed parallels by adding
two transverse coordinates and subtracting the third.

### A persistent choice

In each assertion suppose there are uncountably many counterexamples.
On a prescribed support discard its intersections with all other
listed lines and rectangular hyperbolas. Keep a compact perfect set
$E$ of parameters with a continuous choice $H_D$ of witnessing
continua. To justify this, in the compact space of pairs of a
parameter and a continuum of solutions first impose compact bounds,
positive lower bounds on area and diameter and, where needed, on
distance of $Z$ to the prescribed support. Failure to be moving is
a countable union of closed conditions, by testing for a subcontinuum
of diameter at least $1/j$ constant in one projection. Likewise
delete subcontinua on (5) in that case, using the listed supports.
After the other countably many closed exclusions, every ball still
containing uncountably many eligible parameters contains two smaller
closed balls with disjoint parameter projections retaining uncountably
many in their interiors, avoiding the next exclusion. This follows by
discarding the countably many parameter values locally countable
in a countable basis of the pair space. Iterate with diameters tending
to zero.

Use countably many free Lipschitz graph patches and their compact
inner rational intervals, sufficient in every open part. For a graph
$X(a)$ write $r_X(a,D)=|X(a)-D|^2/2$. Discard the countably many
centers of listed circles. Also discard the $D$ where on some patch
$\partial_a r_X$ vanishes on a positive measure set. Distinct such
zero sets are essentially disjoint: their intersection would lie on
a line with tangent perpendicular to it, impossible on a positive
measure set. Countability follows from finite measure on each patch.

Choose $D\in E$ outside these exceptions and the relative boundaries
of the following countably many closed conditions. Thus any of them
holding at $D$ holds throughout a relative neighborhood.

* In a closed product of three graph intervals the members of $H_D$
  cover a prescribed inner rational interval in one graph coordinate.
* Two specified radial functions $r_X,r_Y$ on specified intervals
  have equal maxima, or equal minima.
* One such radial function on a specified interval is nondecreasing,
  or nonincreasing.

Take a unit limiting secant $\xi$ of $E$ there. Translate $D$ to zero
and take $\xi$ as the first axis. We can restrict to a nonconstant
subcontinuum inside three free graph patches, by successive boundary
bumping on open parts, since every varying projection contains a free
graph arc. We can arrange
$$
                     X_xY_x(X_x-Y_x)\ne0 .                 \tag{6}
$$
Here subscripts denote coordinates. Failure on an open part would
force a listed line through $D$ in $X,Y$ or $Z$, using $X-Y\perp Z$.
Only the prescribed horizontal line is possible in the line case,
where $Z$ is off it. In the same way take $X_y,Y_y\ne0$, except
that in the line case a slot on a horizontal interval of the axis
can be used immediately as the strictly monotone slot of §3.
We may choose patches with no line interval in common support
between $X$ and $Y$. If a straight interval occurs on one
projection, restrict that slot to its interior and the other off
its line. Having both on it on an open part would fix $Z$ by
reflection. Otherwise use a patch without straight subintervals.

### Turning of the radius

Use graph coordinates $a,p$ for $X,Y$ and put
$u(a)=|X(a)|^2/2$, $v(p)=|Y(p)|^2/2$. At almost every common
value $s=u(a)=v(p)$, at every member in the chosen open patches,
the derivatives $\alpha=X'(a)$, $\pi=Y'(p)$ exist, $u'v'\ne0$
and
$$
       Y_x\alpha_x\pi_y+X_x\alpha_y\pi_x+
                               (X_y+Y_y)\alpha_y\pi_y=0.     \tag{7}
$$
Here are details for the quantifier over all members. The exceptional
values from either radial function have measure zero by Lipschitz
continuity. At the regular values the inverse of $v$ is Lipschitz
on countably many pieces covering its regular arguments, by centered
lower bounds and restriction to short intervals. On each piece,
$Z=X+Y$ as a function of $a$ has derivative
$W_1=\alpha+(u'/v')\pi$ along its domain, ignoring isolated points.
Almost everywhere this is zero or tangent to the differentiable
graph at $Z$, by the area formula in its graph coordinate. All
exceptions in $a$ cost a null set in $s$.

Except for countably many further $a$, solutions for nearby $D'$
along $\xi$ can be taken with this same $a$ arbitrarily near the
given tuple. Indeed in each arbitrarily small closed graph box
the components of $H_D$ in the box through interior members have
nontrivial closed interval projections on $a$, by boundary bumping.
The union of these intervals except for their open interiors
contributes only countably many remaining points, endpoints of
components of the open union. Use the first persistent condition
on an inner rational interval and shrink the boxes. At fixed $a$
the displacement of $Z$ divided by $|D'-D|$ then tends to
$W_2=\pi((Y-X)\cdot\xi/v')-\xi$ by (4). Thus
$[W_1,W_2]=0$, with brackets denoting determinant. This is (7).

A consequence of (7) is that locally, after possibly exchanging
$X,Y$, if the same $a$ has two partners $p_-<p_+$ at such a regular
value with opposite signs of $v'$, the **order** of those signs
is fixed, independent of $a$. Write $\theta,\phi$ for the angles
of $X,Y$ and set
$$
        \Gamma(\theta,\phi)=\tan\phi+
                             \frac{\sin(\theta-\phi)}{\cos^2\phi}.
$$
We can arrange $\partial_\phi\Gamma\ne0$. Indeed vanishing
requires $\tan((\theta-\phi)/2)=-2\tan\phi$. Simultaneous
vanishing after exchange would give $\tan\theta=-\tan\phi$,
inconsistent with this equation for either choice modulo $2\pi$,
since $\sin(\theta-\phi)\ne0$.

Let $e$ be the graph axis of $Y$. For $\alpha_y=0$ both partner
tangents are horizontal by (7), with the same radial sign.
Otherwise, with $t=\alpha_x/\alpha_y$, the tangent $\pi$ is
the normalization to $e\cdot\pi=1$ of
$$
       W=(Y_x t+X_y+Y_y,-X_x),\qquad
                    Y\cdot W=Y_x^2(t+\Gamma).
$$
For the two partners the normalizing divisors have the same sign
in a sufficiently small box. Before dividing by $\alpha_y$ the
vector is a uniformly invertible linear image of $\alpha$ by (6),
and its $e$ component is bounded away from zero by the Lipschitz
bound on $\pi$. For opposite signs $t$ is therefore between the
two values of $-\Gamma$. At that central value $W=-(X_x/Y_x)JY$,
where $J$ is positive quarter turn. If $e\cdot JY=0$ at the
reference tuple, the Lipschitz bound precludes opposite signs
nearby. Otherwise the normalization sign is fixed in this case,
as is the order of $\phi$ at the partners since $e\cdot JY$ is
the derivative of the graph coordinate on the circle. The fixed
sign of $\partial_\phi\Gamma$ gives the claimed order.

### A monotone interval

No paired arguments in this box can both be local maxima of $u,v$,
or both local minima. Otherwise on small rational intervals their
extreme values agree persistently, whereas displacement of $D$
along the secant changes the radial functions by strictly separated
amounts on those intervals, by (6).

Take a nonconstant subcontinuum in the box projecting onto a
$p$ interval $I$. Suppose $p_0$ interior to $I$ is a local maximum
of $v$ with value $M$. Take a connected part spanning a small closed
band around $p_0$ inside which $v\le M$, with end values strictly
lower. We use here and below the elementary crossing fact: some
component of the restriction of a continuum to a closed band
spanned by a real coordinate joins the faces, since otherwise
clopen separation there extends to the two outer parts.
On the projected interval of $a$ we have $u<M$ throughout its
interior by the exclusion of paired maxima. Narrow the band and
take a connected crossing within this part. All $a$ are now near
one endpoint $a_0$ of the former interval with $u(a_0)=M$,
by compactness and connectedness.

For a regular $s<M$ close to $M$ take the two first hits
$p_-<p_0<p_+$ of $s$ going away from $p_0$. Both pair with the
first hit $a_s$ of $s$ going inward from $a_0$. Indeed take
connected crossings of $[p_-,p_0]$ and $[p_0,p_+]$ in the
narrower part. Each has $a=a_0$ at $p_0$, and $a_s$ on its
projection must pair with the far endpoint by first attainment.
The signs of $v'$ are therefore $+,-$. A local minimum gives
$-,+$, so the two kinds of turns cannot both occur. It follows
that $v$ is strictly monotone on a nontrivial interval: a function
with no local minimum has no strict valley and is monotone on
either side of a maximum on a closed inner interval, and constant
intervals have been excluded.

## 3. From secants to a second analytic parameter

On an inner rational interval of the preceding monotone interval,
the radial function of $Y$ remains monotone with the same sense
for nearby $D'\in E$. In fact at some such point its derivative
has uniform strict sign wherever the graph is differentiable.
Choose $D_j\to D=0$ along $\xi$. Fix a late $j$, then choose
$k$ so much later that $Y-D_k$ is a positive combination of
$Y$ and $Y-D_j$, with both coefficients bounded below on this
interval. This follows by determinants from $[Y,\xi]\ne0$.
The two spanning vectors have scalar products of the same weak
sign with $\pi$, and at least one is bounded away from zero
by uniform independence. The strict derivative bound persists
in a neighborhood of $D_k$. In the omitted case of an interval
on the prescribed axis, make that slot $Y$ and use its strictly
signed radial derivative directly.

Choose a smaller product box with $Y$ on the indicated interval
and with a nonconstant continuum projecting over a rational
$a$ interval. By persistence this interval is covered in $H_{D'}$
for nearby parameters, taking the previous choices late enough.
Thus on a fixed open interval of $a$, for a perfect set of
parameters which we again denote by $D\in E$, (4) has a solution
in the chosen box. It is unique by the strict derivative and
absolutely continuous graph parametrization. Write
$Y_D(a)=Y(p_D(a))$. These maps and the resulting $Z_D$ are
jointly Lipschitz in $a,D$ by the same bound. Each of the three
contacts varies on every interval: a fixed $Y$ would give a
circle centered at $D$ and fixed $Z$ would put $X,Y$ on a
common line.

### A regularity argument

Choose $D_j\to D_0$ in this perfect set with normalized
directions tending to $d$, and a unit limiting secant $d_j$
of the set at $D_j$, with $d_j\to d_*$ on a subsequence.
Use $d$ as the limiting secant at $D_0$. Shorten the $a$
interval so that at $D_0$ the three vectors
$$
                   X-D_0,\quad Y-D_0,\quad Y-X
$$
have nonzero product with both $d,d_*$. Each failure throughout
an open interval would give a listed line through $D_0$ as
in (6). The same margins hold at the late $D_j$ with $d_j$.

For any of these parameters use $\xi$ for its indicated secant,
temporarily translating it to zero and making $\xi$ horizontal.
Write $a_1=X\cdot\alpha$, $p_1=Y\cdot\pi$.
Almost everywhere $p_D'=a_1/p_1\ne0$, and the graph at $Y$
is differentiable there. Indeed the inverse radial parametrization
is Lipschitz and $a_1\ne0$ almost everywhere by the original
exclusion, so null sets of $p$ have null preimage by the area
formula. Equation (7) applies again, directly by comparing
at fixed $a$ as the parameter moves along $\xi$. In particular
$$
       \pi=L(Y_D,X,D,\xi,\alpha),\qquad
       Y_D'=M(Y_D,X,D,\xi,\alpha)=\pi a_1/p_1,             \tag{8}
$$
where in fixed coordinates $L$ is the analytic normalized
projectivity of (7). All derivatives used below have uniform
bounds on neighborhoods of the arguments: the determinants
have strict margins, the normalizing divisors stay away from
zero by the graph bounds, and $p_1$ is uniformly separated
from zero. Also along the chosen secant
$$
     \frac{Y_{D'}(a)-Y_D(a)}{|D'-D|}
                      \longrightarrow \pi (Y-X)\cdot\xi/p_1 .
                                                              \tag{9}
$$

At $D_0$ there is a positive measure set of $a$ on which
$Z_D'$ is not parallel to $Z-D$, since the polar angle is
absolutely continuous and not constant. On this set (7)
is a **nonzero linear condition** on the secant direction,
viewed in fixed coordinates. In fact it is
$$
       [\,\alpha+\pi a_1/p_1,\ \pi((Y-X)\cdot\xi/p_1)-\xi\,]=0 .
$$
Were it identically zero, the linearized equations would permit
every displacement of $D$ while holding $Z$ fixed, by subtracting
a multiple of the $a$ derivative. In coordinates with $D=0$
this requires
$$
                \delta D=\delta X+\delta Y,\qquad
                        Y\cdot\delta X=X\cdot\delta Y .
$$
The two graph tangents would be independent and perpendicular
to $Y,X$ respectively. Differentiating equal radii gives
$X'=\lambda JY,\ Y'=-\lambda JX$ as $[X,Y]\ne0$ by positive area.
Then $Z'\parallel Z$, impossible. In particular $M$ has nonzero
angular derivative at these arguments: the linear condition has
a simple direction zero, so the line of the nonzero vector
$Y_D'$ varies to first order by (7).

Put $\epsilon_j=|D_j-D_0|$. The functions $Y_{D_j}$ converge
uniformly at rate $O(\epsilon_j)$, so the derivatives converge
in distributions. But (8) also gives almost everywhere convergence
to its expression using $d_*$. Consequently $d_*=\pm d$ by
the nonzero linear condition, since the derivative determines
the tangent. Reverse representative signs to take $d_*=d$.
In fact $d_j-d=O(\epsilon_j)$. Otherwise divide the derivative
difference by $|d_j-d|$ along a subsequence on which the angular
sign is fixed and $\epsilon_j/|d_j-d|\to0$. The distributional
limit is zero, but Taylor expansion of (8) converges in essential
supremum to the signed angular derivative, a contradiction.

Thus (8) gives the same $O(\epsilon_j)$ bound on the derivative
differences in essential supremum. The quotients
$(Y_{D_j}-Y_{D_0})/\epsilon_j$ have a common Lipschitz bound
and converge uniformly on compact inner intervals to the
Lipschitz representative $T$ of (9). Its graph component
is bounded away from zero. Normalizing $T$ recovers $\pi$,
then inverting (7) recovers $\alpha$ analytically in $X,Y,T$.
The margins extend by continuity. Pass to a subsequence with
$(d_j-d)/\epsilon_j\to\zeta$. Expanding (8) again, now dividing
by $\epsilon_j$ and using the uniform convergence, gives at $D_0$
$$
     X'=\alpha,\qquad Y'=M,\qquad
                 T'=M_Y[T]+M_D[d]+M_\xi[\zeta].
$$
Partial derivatives are taken before substituting for $\alpha$.
This analytic system holds first in distributions. Absolute
continuity and the analytic ODE theorem give analytic solutions.

### Analytic completion

We give this step separately because it also works for an arbitrary
sequence of fixed vertices. Translate $D_0$ to zero. We have analytic
arcs $X(a),Y(p),Z(t)$ and an analytic family of positive solutions
parametrized by $t$, with all three derivatives nonzero after
restriction. We may require
$$
                        Z\cdot Z'\ne0,\qquad [Z,Z']\ne0       \tag{10}
$$
by the circle and line exclusions. Here and below the only further
hypothesis needed is that arbitrarily near an interior solution,
for infinitely many distinct $D_j\to0$, there are solutions on
these same analytic arcs covering a nontrivial interval of $t$.
This holds here by uniform convergence on a smaller interval,
since the analytic subarcs have relatively open interiors on the
free graph patches.

In (4) the two columns for $a,p$ are independent. Dependence
requires the tangents parallel and perpendicular to $Z$, contrary
to (10). Solve two equations for $a,p$ in $(t,D)$, leaving an
analytic residual $G(t,D)$. Its $D$ gradient at zero is nonzero
by exactly the arbitrary-displacement argument following (9).
In a small common product neighborhood $G(t,D_j)$ vanishes on
an interval, hence identically in $t$, for infinitely many $j$.
At one fixed $t$ the zero locus is a regular analytic arc of
$D$ through zero containing these $D_j$. For every $t$ the
identity theorem on this arc supplies the second parameter.
The arc need not be contained in $K$.

If the tangents of $Z,D$ are somewhere independent, take their
midpoint as a plane coordinate. [Chapter Y §3](../../rhombic-big-peg.md#s-y-03)
puts the two pairs on complementary levels of $xy$ and
$x^2-y^2$ in an orthonormal frame, and the identities extend
analytically. If both levels are zero each opposite pair must
use both of its lines, since a pair on one line would give
midpoint rank at most one. Thus the arc of $D$ is on the list
of §2. If instead the two arcs lie on parallel lines, their
lines are distinct by the exclusion of $Z$ on a line through
$D$. Holding the midpoint fixed and changing their separation
along the lines makes $X,Y$ move with opposite nonzero velocities
because the direction of $Z-D$ varies to first order. Varying the
midpoint then shows their parallel tangents are parallel to the
given lines, since their velocities must sum to a nonzero vector
along those lines. This too gives a listed support for $D$ in
the enlarged list.

For the first assertion of §2 this contradicts the choice of
parameters. For a prescribed line or conic the analytic arc of
$D$ must coincide locally with that support by analytic uniqueness.
On a nonlinear rectangular hyperbola this forces $Z$ on it also.
On a line the two alternatives give (5), since $Z$ is off the
line. The identities hold on a nontrivial compact interval of
the analytic solution at $D_0$, in the chosen witness $H_{D_0}$.
This proves the fixed vertex theorem.

<a id="fixed-line"></a>

## 4. Continuation with a vertex fixed on a line

Here we upgrade the existence of a part on (5) to a statement
about an entire connected family. This matters when there are
infinitely many changes of support. We first record the simpler
case away from lines.

On each listed line mark the endpoints of maximal segments of
$K$ and the finitely many exceptions per segment to purity and
interiority of genuine traversals. On each listed conic mark
the endpoints of components of the open union of relative
interiors of genuine traversals. These lists are countable.
A position on a nontrivial genuine conic interval, if unmarked,
is interior to some such interval.

For $D$ off the list of §2 and outside its countable exceptions,
also avoid the perpendiculars to each listed line through
midpoints of two of its marks, and the centers of listed circles.
Then in every connected compact positive family (4), $Z$ is
constant. The same holds in the prescribed nonlinear hyperbola
case of §2 with $Z$ off it, except for countably many $D$ there.

Indeed every nonconstant subcontinuum of the position image
contains a motion with one slot fixed. Fixing $X$ or $Y$ would
give a circle centered at $D$, so $Z$ is fixed there and $X,Y$
move on a listed line $L$, with $Z$ the reflection of $D$ in $L$.
Consider the component through this motion in the closed condition
$X,Y\in L$. At each member both slots are on nontrivial intervals
of $L$, and at least one unmarked, hence locally confined to $L$.
The component has a neighborhood in the condition. Otherwise a
smaller open part outside it with that slot still confined to $L$
would have a nonconstant subcontinuum by boundary bumping, and
the preceding argument would force the same line on a still
smaller motion, impossible. This proves continuation: a component
of a closed subset of a compact Hausdorff space can be enclosed
in a relative clopen inside any prescribed neighborhood, and if
that neighborhood lies in the subset, this clopen is open and
closed in the whole space.

### The line case

Use $D=(t,0)$ from a perfect compact subset of the horizontal
axis. Suppose every point of this set is approached in $K$
from both strict sides, or use the one-sided provision below.
Write $X=(x,z)$, $Y=(p,k)$, $Z=(b,w)$. We may omit countably
many $D$. Consider a compact connected family of positive
solutions of (4), allowing extra compact records, with
$$
              w\ne0,\quad b\ne t,\quad |b-t|\ne |w|,
                         \qquad Q_b(X)\ne0.                  \tag{11}
$$
On every subcontinuum let the projections on $X,Y$ be traces or
points. In the **one-sided provision** forbid any member at which
$K$ is locally confined to the vertical through $Z$ and locally
confined at $X,Y$ to their common conic $Q_b=q$.

Then if the position tuple moves, throughout the family we have
one of the following:
* $Z$ fixed, $X,Y$ on its bisector with $D$,
* the three fixed horizontal lines of (5),
* the fixed vertical and conic of (5).

The second alternative, once it occurs with movement, persists
even on a larger continuum allowing $w=0$ and collisions $X=Y$,
provided $D$ stays fixed at all positive members and $b\ne t$
there. Indeed $z\ne k$ at every positive member by perpendicularity.
On this assignment $w=z+k\ne0$, so $z^2\ne k^2$. Of the three
slots $X,Y,Z$ at most one can be marked on its horizontal, by
excluding countably many $t$: any two abscissas determine $t$
up to finitely many choices by
$$
                     b=x+p-t,\qquad
              (x-t)^2+z^2=(p-t)^2+k^2 .
$$
All three slots vary in a motion on these lines. On the component
through that movement two of the slots thus remain locally confined
to their lines, keeping the third there by the height sum. Neither
a collision nor $w=0$ is in its closure. Apply the clopen argument.

To see that a motion on one of the three assignments exists, apply
§2 to the position image as before. The bisector in the first case
is oblique and has slope different from $\pm1$, so that case
continues by the same proof as above. In a motion on the third
assignment $X,Y,Z$ all vary on every nonconstant subcontinuum,
by (11) and the absence of any line in the conic. We can obtain
such a motion with records: choose simultaneous locally pure
positions in it, by successive boundary bumping using the dense
free intervals in each moving projection. In the original family
through any lift of that tuple take a connected part reaching the
boundary of a small ball in positions. It stays on the assignment.
This observation already excludes this motion in the one-sided
case.

### Continuing the conic assignment

Take the component through this last motion in the closed
assignment $x_Z=b$, $Q_b(X)=Q_b(Y)=q$. On it $X,Y$ are on
nontrivial genuine conic intervals by the projection hypothesis,
possibly at their ends. The vertical projection is a nontrivial
segment. Choose $D$ accumulated in the perfect set from both
horizontal directions. At each marked $Z$ at least one conic
slot is unmarked, since pairs of marks on listed levels give
only countably many $t=x+p-b$. At a marked $Z$ we can require
also that neither tangent be horizontal. Indeed $b,w,q$ there
come from countable lists, and a horizontal tangent at $X$
gives $x=b$, $z^2=-q$, $k=w-z$, $(p-b)^2=q+k^2$, hence finitely
many $t$. Likewise for $Y$.

We show first that $K$ at every such $Z$ is locally on the
vertical. Only marked $Z$ require proof. Shift $D$ slightly
in the perfect set, keeping $Z$ fixed, and solve midpoint
on the two conics. Their tangents are independent: parallel
tangents at distinct points would require antipodes, contrary
to $b\ne t$. Both velocities under horizontal translation are
nonzero since neither tangent is horizontal. Thus we can move
both solutions into genuine conic interiors, choosing the sign
to move a possible endpoint inward.

For $U$ near $Z$ and $D'$ near the shifted point solve
$X'+Y'=U+D'$ on these genuine intervals. Perpendicularity
there is a nonzero factor times
$$
                 F(U)-F(D'),\qquad F(u,v)=(u-b)v.
$$
Indeed $X'-Y'$ is parallel to $(M_y,M_x-b)$ at their midpoint
$M$, by equality of conic levels. If positions $U\in K$
arbitrarily near $Z$ are off the vertical, $F(U)$ takes a
strict sign since $w\ne0$. Choose $D'\in K$ approaching the
shifted point with this same strict sign of $F(D')$, available
by the two sides and $t\ne b$. This gives forbidden bracketing
between $Z$ and a fixed nearby witness $U$. In detail, connect
the two by a small path in $K$ and hence by a finite chain of
genuine traces with those limiting ends inside the comparison
neighborhood, by local connectedness and EP II §4. Choose
$D'$ close enough that the signs at all joins are strict.
One genuine passage brackets the scalar. The two midpoint
equations on the conic intervals then give odd degree with
that scalar by interpolation on the midpoint roots.

Local confinement of $Z$ need not give a single genuine traversal
through it at a subdivision point or an endpoint. We avoid that
requirement by testing variation of the level.

On any compact connected positive part on this vertical the
level $Q_b(X)=Q_b(Y)$ is constant. Equality follows from
$$
                 Q_b(Y)-Q_b(X)=2v(z-k)                       \tag{12}
$$
for a rhombus with fourth contact $(d,v)$ in place of $D$.
Exclude the countably many $t$ for which reflection in a listed
oblique line of the first alternative can land on this listed
vertical. The reflected horizontal is not vertical by (11).
If the level varies, take a connected crossing of a closed inner
band of levels avoiding all marked $Z$ on its vertical segment.
Such a band exists: there are finitely many marks there, and at
each the bisector with $D$ has totally disconnected section in
$K$ by the reflection exclusion. Its possible levels form a
compact nowhere dense set, by subdividing the quadratic on the
line into monotone or constant pieces.

Inside the crossing take another motion on a conic assignment
with records, necessarily the third alternative since a moving
horizontal assignment cannot stay on this vertical. At every
member of its component on that level the conic slots are on
nontrivial genuine intervals. We prove local confinement of $X$
to the level, now with $Z$ interior to a genuine traversal.
Shift $D$ slightly in the perfect set to put the abscissa
$p+t'-t$ in the interior of the indicated conic interval near
$Y$, with nonzero ordinate. One can do this on at least one
side even at a vertical tangent. For $X'$ near $X$ and
$D'=(d,v)\in K$ near $(t',0)$ solve the midpoint equations
on that conic and the genuine vertical by the abscissa and
ordinate tests. The remaining scalar is
$$
                         q-Q_b(X')-2v(y_{X'}-y_{Y'})
$$
by (12). Here $y_{X'}-y_{Y'}$ stays strictly signed since
$z\ne k$. Either strict deviation in $Q_b(X')$ arbitrarily
near $X$ would bracket the scalar with $X$ by choosing the
appropriate strict side for $D'$ sufficiently close to $(t',0)$.
Use the finite chain argument again: at a join with level $q$
the last term alone gives strict sign, and at all others use
$|v|$ sufficiently small. This proves the confinement. The
component therefore has a neighborhood at the same level
inside the crossing, impossible by the clopen argument.

Returning to the original component, local confinement of $Z$
proved first gives it a neighborhood on the vertical. It is
the full component on that vertical by constancy of the level.
The clopen argument proves continuation.

<a id="chart"></a>

## 5. Countability in a midpoint chart

A **genuine midpoint chart** on a ball $U$ consists, on a subsequence,
of two genuine passages with independent parameters for $X,Y$ such
that $X+Y=2M$ has odd degree for $M\in U$, with uniform boundary
clearance and $|X-Y|\ge\delta>0$ on roots. One may impose an open
restriction on the parameter square depending on the index, with
clearance on its boundary too.

**Chart theorem.** Only countably many positions of $U$ have more
than one visit on $f$. There is no restriction on the directions
of $X-Y$. The same conclusion holds for a union of chart balls,
by second countability.

### Three groups of visits

Suppose uncountably many such positions occur. Use two disjoint
closed time intervals supplying the visits and a ball with
closure in $U$ of diameter below $10^{-3}\delta$. We can retain
a compact perfect set of positions with continuous choices of
the two times, avoiding the countably many exceptional images
of W §7. The same selection works with any countable list of
open or closed requirements retaining uncountably many positions,
by the nested construction of §2 on positions with their visits.

We use two genuine ancestor passages $T_1,T_2$ inside $U$ with
totally disconnected common image in the limit, each containing
the corresponding small time neighborhoods in the limit. After
restriction arrange inside them subpassages $T_{\lambda i}$,
$\lambda=1,2$, $i=1,2,3$, with each pair at $i$ confined to
a small ball about one of three distinct selected positions.
Use balls with disjoint closures, arbitrarily small after choosing
their centers. Each pair contains time neighborhoods over a
perfect subset $E_i$ there. This is the construction of S §2
at two successive fixed stages of W. Choose the first stage
fine compared with the nonconstant spans on both complementary
time intervals, so W §4 excludes any common free arc between
the ancestor edges. At a finer stage choose the group edges.
Avoid limiting mark times at both stages, restricting to small
time neighborhoods and stabilizing labels on the common
subsequence. W §7 gives the required inclusions, with each
finer passage lifted to its genuine ancestor.

For separated positions $Z,D$ on the actual passages use the bit
$$
     \deg_2\bigl(X+Y=Z+D\ \text{on}\ (Z-D)\cdot(X-Y)>0\bigr).
$$
This bit complements under interchange, and for sufficiently late
indices is constant along motions preserving a fixed positive
separation, by collapse. Between the two different ancestors
in order $1,2$ it has a single value $k$ whenever one limiting
position is off the opposite support. Indeed stabilize the value
on two such anchors, then move one slot at a time. Put $k_1=k$,
$k_2=1-k$. Between different group balls the cross-ancestor value
holds on the whole product, by starting at an anchor of the
first group off the opposite support and using separation.
Such anchors exist by total disconnectedness.

On each ancestor stabilize the bits between the three groups.
Draw $i\to j$ on ancestor $\lambda$ when the bit in this order
differs from $k_\lambda$. Exactly one direction occurs for each
pair. At most one group lacks an outgoing arrow on each ancestor,
so some $i$ has an outgoing arrow on both.

For any such arrow fix $D\in E_j$. Interpolate linearly in the
plane between actual positions approaching $D$ on the two
passages of group $j$. For $Z$ use all of $T_{\lambda i}$ or
any subpassage with nonconstant limiting image. For each $Z$
the two long parameters and the interpolation parameter have
odd degree in midpoint and perpendicularity. Indeed the boundary
degree on the positive scalar is the difference of the endpoint
bits, with all other faces clear. Hence a compact connected
family of roots spans the $Z$ parameter. Otherwise clopen
separation between its two end fibers gives a continuous fourth
scalar nonzero on the compact roots with prescribed opposite
end signs. Homotopy to the linear parameter test contradicts
odd degree. This is the degree continuation used below as well.

Take a limit with the component records of EP III §§2–3.
We have obtained a compact connected family (4) covering the
entire chosen $Z$ passage. On every subcontinuum the projections
on $X,Y$ are traces or points. Both diagonals stay separated.

### Applying continuation

Outside the countable union of lines, conics and points of §§2–4,
$Z$ cannot vary. If uncountably many repeated positions lie on
one prescribed nonlinear rectangular hyperbola, restrict to it
and omit the countable exceptions there. In the group with both
outgoing arrows one of the two passages has positions off that
hyperbola. Otherwise two connected intervals on it have
uncountable intersection. On this passage take a nontrivial
subpassage off the hyperbola, by a small first exit. Section 4
again gives a contradiction.

It remains to treat uncountably many positions on a line, taken
horizontal. Omit those on horizontal intervals of $K$. This
costs only the countably many marks since at a locally pure
interior point two visits would repeat an open subarc.
Retain positions approached in $K$ from both strict sides, or
ones with the same strict side only and a uniform neighborhood
missing the other side. These selections are possible by
countably many open and closed conditions. Require the three
balls so small that $|w|<10^{-3}|b-t|$ for $Z=(b,w)$ and
$D=(t,0)$ in different groups. Choose $D$ outside the exceptions
of §4 for $E_j$, and take the whole first group passage for $Z$.

In the one-sided case take both interpolation ends on the
given strict side. Their heights can tend to zero much more
slowly than the Hausdorff errors to $K$, by first choosing
strict positions of the group passages arbitrarily near $D$.
They exist since no horizontal interval through $D$ is present.
At any putative member locally pure on the three supports in
the one-sided provision of §4, the actual $Q_{x_Z}$ difference
in (12) is then little-oh of the smaller absolute endpoint
height. The right hand side is bounded below in modulus by
that height times a positive constant, impossible.

Indeed $X-Y$ is within $0.002$ of vertical in unit direction
by the short-pair bound. The small ball and midpoint equation
give $|x-b|,|p-b|\le0.01|X-Y|$ and $z,k$ of opposite signs
with magnitudes at least $0.49|X-Y|$. In particular the level
in (11) is strictly negative. On any compact connected part
with $w\ne0$, §4 now gives $b$ constant. The horizontal
alternative would continue throughout the family, impossible
since $Z$ covers horizontal positions as well. But between
two such positions of $E_i$ there must be a nontrivial closed
abscissa interval missing $K$ on the horizontal. A connected
crossing of this band has $w\ne0$ and varies $b$, the desired
contradiction.

<a id="horizontal"></a>

## 6. Reflection across a line of repeated positions

In the next two sections we remove artificial joins from a
midpoint comparison at a repeated position. An ordinary join
can often be moved to avoid the test. The main difficulty is
a whole interval of reflected matches. We treat it first.

On a prescribed line $L$ consider positions with two visits on
$f$ in disjoint compact time intervals. Outside countably many
positions we have the following conditions, also after omitting
a prescribed countable set in the choice of nearby positions.

* The visits are ordinary in W §7 and no interval on $L$ in
  $K$ contains the position.
* Each pair of visits is approached by pairs at other positions
  from both directions on $L$.

For the second condition apply countability of one-sided isolated
points of any subset of a line to the pairs in each member of a
countable basis of time rectangles. For the first use the marks
of §4 and uniqueness of visits in a pure open interval. We call
such a choice ordinary. Over the two visits we can take arbitrarily
small genuine passages with limiting ends at these nearby common
positions on opposite sides. Their limiting supports have totally
disconnected intersection, by W §§4,7 as in §5. We may take one
passage much smaller after fixing the other.

Set an ordinary position to zero and $L$ horizontal. Write
$\rho(x,y)=(x,-y)$. Consider a midpoint comparison with uniform
boundary clearance and odd degree
$$
                     B+C=X+Y                                  \tag{13}
$$
for all short positions $X,Y$ in a small ball at zero. Here
$B,C$ run on continuous paths with genuine portions and finitely
many joins on a subsequence of the curves. There may be an open
restriction as in §5. Assume at all limiting roots, including
varying short targets, the following properties.

* $B,C\in K$, with $x_C-x_B$ uniformly positive.
* At a join both positions are on the axis.
* One slot is in a pure genuine horizontal interior on the axis.
  For the other slot $U$, whenever it is horizontal, $-U$ is
  in such an interior too.

**Reflection lemma.** This comparison is impossible.

### Synchronized passages

Use the two genuine passages just described for $X,Y$. Take $Y$
first, then $X$ so small that on every limiting root of (13) the
two ends of $Y$ strictly bracket the scalar $(X-Y)\cdot(C-B)$
for all $X$. For each $X$ the three tests in $B,C,Y$ have odd
degree by interpolation of the scalar on the midpoint roots.
The degree continuation of §5 gives a compact connected part of
the zeros spanning the $X$ parameter.

In the limiting projection on $X,Y$ we have $Y=X$ by collapse
unless a long slot uses a join, when $Y=\rho X$ by the tests.
Off the axis these alternatives are disjoint and the first
lies locally in a totally disconnected set. It cannot occur
there in our nonconstant limiting continuum by boundary bumping.
Thus the whole continuum has $Y=\rho X$. At each actual index take
a path between the two end faces in an arbitrarily small open
neighborhood of the connected zero set. By uniform continuity
these give genuine paths $P_i,Q_i$, possibly backtracking, with
$$
                       \|Q_i-\rho P_i\|_\infty\to0 .
$$
We may start with arbitrarily small balls and take the limiting
ends of $P_i$ at $a_*<0<b_*$ on the horizontal.

There is a closed gap inside $(a_*,b_*)$ of length greater than
$4\eta$ over which $K$ misses all heights in $[-2\eta,2\eta]$
for some $\eta>0$. Choose $\eta$ small enough and regular in
the sense that every position at either height $\pm\eta$ is
approached in $K$ from nearer zero in ordinate. Only countably
many levels fail this by local extremal values on a continuous
surjection from an interval onto $K$.

Trim from the last contact in $|y|\le\eta$ on the left of the
gap before the first such contact on the right, to that first
right contact. Exchange the paths if necessary. This gives
synchronized paths with the upper one at heights at least
$\eta-o(1)$ and ends tending to $(a,\eta),(b,\eta)$ on the
left and right, $b-a>4\eta$. Take an inclusion-minimal Hausdorff
limit $F$ of the upper supports with these properties, allowing
varying ends and subsequences in a fixed closed ball strictly
inside the comparison. Such limits form a compact family by
diagonal selection, and the intersection of a decreasing chain
is in the family. Fix paths realizing $F$. We show that
$$
  \begin{gathered}
  F\cap\{y=\eta\}=\{(a,\eta),(b,\eta)\},\\
  \operatorname{diam}\{x:(x,h)\in F\}<b-a
                           \qquad (h>\eta).                   \tag{14}
  \end{gathered}
$$

### Horizontal comparisons

For $X=(x,h),Y=(p,k)$ genuine short positions define the bit
of (13) on its positive scalar part. As long as $|h+k|,|X-Y|$
are bounded below it is constant under continuous motions at
late indices. Indeed joins are clear, and collapse excludes
genuine scalar zeros. At limiting roots with $h+k\ne0$, one
long position is off the axis at abscissa $u$. The scalar has
the sign of
$$
               x-p-\frac{h^2-k^2}{x+p-2u}.                    \tag{15}
$$
This follows by substituting $(u,h+k),(x+p-u,0)$ in either
order and using $x_C>x_B$. A strict sign throughout the roots
with slack determines the bit by the odd degree.

This proves the first assertion of (14). A third position at
height $\eta$ strictly between the ends can be approached by
a fixed contact a little below, still positive. Compare that
contact against the upper path. The two ends give opposite
strict signs in (15). For an extra position outside the ends
use the anchor just below the nearer end and compare the
extra position and the farther end.

Consider all $d\ne0$ with $(-d,0)$ interior to a genuine
horizontal traversal and $(d,0)$ approached in $K$ from off
the axis. There is at least one. Use (13) for targets of
strict heights tending to zero, taking limiting roots and
then applying the last hypothesis there. The two possibilities
below specify how small to take the synchronized passages
before choosing the gap and $F$.

**Two choices of $d$.** Each gives a genuine comparison of
the form (15) with $u$ as close to $d$ as desired for short
positions strictly on one prescribed side of the horizontal.
Indeed use a small arc in $K$ from $(d,0)$ to an off-axis
position and a finite chain of genuine traces by EP II §4.
Take a step with one end horizontal and one strictly on the
chosen side. With the other long slot on the genuine horizontal
traversal opposite, the midpoint degree is odd by horizontal
bracketing then height bracketing. First make the step small
enough for horizontal clearance, then choose the short ball
small compared to its strict end height. Use the test only
with both short heights strictly on this side with slack.
No joins occur here.

Thus in one comparison the reciprocal in (15) is strictly
above a constant $L_1$, in the other strictly below $L_2$,
where $L_1>L_2$ separate the two values $-1/(2d)$. Use
the upper or reflected lower path according to the side
of each test. Every $(x,h)\in F$ satisfies
$$
          a+L_1(h^2-\eta^2)\le x\le b+L_2(h^2-\eta^2).
$$
For the first inequality use the first test, holding a contact
approaching the left end on its side from nearer zero. The
right end gives strict positive sign. A strict violation would
give negative sign for the same anchor sufficiently close.
The second test with the ends interchanged proves the other
inequality. This gives (14).

**Just one $d$.** Now $u\to d$ uniformly at limiting roots
as $0<|h+k|\to0$ by compactness and uniqueness. Take the ball
small relative to $|d|$. Put
$$
                   S(x,h)=\operatorname{sgn}(-d)((x-d)^2-h^2).
$$
It increases strictly in $x$. There is a nondecreasing
$\omega(s)\to0$ as $s\downarrow0$ such that (15) has the
strict sign of $S(x,h)-S(p,k)$ whenever
$$
                 |S(x,h)-S(p,k)|>\omega(|h+k|)|h+k| .       \tag{16}
$$
Multiply (15) by $|x+p-2d|$ and use the uniform denominator
bound and $|h^2-k^2|=O(|h+k|)$.

For levels $\eta_j\downarrow\eta$, $\eta<\eta_j<2\eta$,
trim the same paired passages again between the two sides
above level $\eta_j$. Use the last and first hits as before.
For fixed $j$ take limiting upper supports $F_j\subset F$ and
ends. Then $F_j\to F$ by minimality, since any subsequential
limit is allowed by diagonal selection. The ends converge
to the respective original ends by the first assertion of (14).

Let $I(t)$ be the smallest closed interval containing all
$S$ values on $F$ at height $t$. We claim $I(h)\subset I(t)$
for heights $\eta\le t<h$. First take $t>\eta$ and $s=h-t$
small. If a point at $h$ has $S$ value outside $I(t)$ by more
than $3\omega(2s)s$, take a nearby point in $F_j$ at height
$h_j$ with $0<h_j-t<2s$ and separation more than
$2\omega(2s)s$. Choose arbitrarily large $j$ then hold it fixed.

Use as $X$ a point on the corresponding trimmed **lower**
passage tending to the reflection of this point. Against
either end $Y$ of the original upper passage we can evaluate
the bit by moving $X$ to its opposite end on the trimmed
lower passage. The sum of ordinates stays negative with
slack by $\eta_j>\eta$. For large fixed $j$ the two bits
are different by (15) and convergence of the trimmed ends.
But with $X$ fixed, move $Y$ inward from either end of the
original upper passage to its first hit of $t$. The bit is
defined throughout, and at every such hit it has the same
value by (16) and separation from $I(t)$. This is impossible.

Thus $I(h)$ lies within $3\omega(2s)s$ of $I(t)$, uniformly
over these heights. Subdivide into equal small increments
and sum the errors to get exact inclusion. Compactness
gives inclusion also for $t=\eta$. At height $h>\eta$ the
abscissas now lie between the images of $a,b$ by
$$
               v\longmapsto d+\operatorname{sgn}(-d)
                           \sqrt{(v-d)^2+h^2-\eta^2}.
$$
Its derivative is strictly between zero and one, proving (14).

### The degree on reflected paths

Use parameters $s,t$ on the upper path and $u,v$ on the
lower. Require two horizontal chords, with common positive
signed width $w$ and squared side equality
$$
                w^2=q^2+(h+k)^2,\qquad q=x(u)-x(s),         \tag{17}
$$
where the two chords are at heights $h,-k$. This is a
four-equation test giving positive area bounded below.
There are no limiting face zeros. If an upper parameter
is an end, then $h=\eta$ and $w=b-a$ by (14). This requires
$k=\eta$ too, so $q=0$, contradicting $b-a>4\eta$. The
lower faces are identical and zero width is excluded.

Thus replace the lower path by the exact reflection of
the upper by uniform interpolation. Exchange the two parameter
pairs. As equations use the width difference, the two height
differences within pairs using positive depths for the second,
and (17) with average width and the two left heights. The width
difference negates, the two differences are exchanged and the
last test is fixed. On the fixed plane $s=u,t=v$ the fixed
part becomes, up to positive factors,
$$
                    h(s)-h(t),\qquad x(t)-x(s)-2h(s).
$$
Its degree modulo two equals the four-variable degree. Indeed
both domain and target split into a fixed plane and a plane
acted upon by negation. Perturb the fixed restriction a little
to have finitely many regular zeros. In a sufficiently thin
tube interpolate to that perturbed test independent of the normal
variable, with identity in the normal variable under a fixed
identification of the normal planes. This equivariant change
can be arbitrarily small since the normal output vanishes on
the plane. The fixed zeros now contribute one each, and all
remaining zeros on a compact free part count in pairs by small
equivariant perturbation there. One may use piecewise linear
perturbations on simplices disjoint from their translates
with generic values at paired vertices.

The fixed degree is odd. Use the whole parameter square since
the width condition is automatic at its zeros. By arbitrarily
small changes arrange the exact limiting ends with both heights
$\eta$ strictly below all interior heights. This is possible
up to errors tending to zero by the height bound. Interpolate
to linear abscissa from $a$ to $b$ and height
$\eta+\epsilon t(1-t)$ with $\epsilon>0$. On a face the first
equation would require both parameters to be ends, impossible
in the second. On the model $t=1-s$, $s<1/2$, and the width
decreases from $b-a$ to zero against increasing doubled height.
There is one simple root. This proves odd degree and contradicts
collapse, proving the reflection lemma.

<a id="sliding"></a>

## 7. Removing ordinary joins at a repeated position

**Midpoint theorem.** Except at countably many repeated
positions $m$ of $f$, two paths along $f$ cannot give odd
midpoint degree at $m$ with boundary clearance and positive
separation of the two slots at every root. We allow a path
to be made of finitely many intervals of $f$ in either
orientation, switched at common positions. All switches
must be clear of the midpoint roots.

There is the following version with one possible uncleared
switch in $C$ at $T$. Require $T$ ordinary in W §7, with
$B_0=2m-T$ a singleton component of
$$
                          H=K\cap(2m-K)
$$
if $B_0\in K$. Then an odd test can occur only with
$B_0\in K$. Moreover at a late fixed stage there is a
comparison of odd degree localized arbitrarily close to
$B_0,T$, clear of all joins except one shrinking seam at
$T$ in $C$. The comparison has uniform boundary clearance
in a ball about $m$. The localization is by an open condition
on the long positions. In these assertions $T$ may be
chosen after $m$.

### The adjustable joins

Call a position on a straight interval pure if it has
both local confinement and interior genuine traversal.
Off countably many centers $m$, every free open Lipschitz
graph arc carried into $K$ by reflection about $m$ has
a straight subinterval. Indeed one can test the contrary
on a countable list of closed free graph intervals without
straight pieces. Each has only finitely many reflected
copies by C Appendix A9, applied to its negative.

List the midlines of parallel straight supports of $K$,
allowing coincident lines. This is a countable list. Omit
intersections of different nonparallel midlines and all
midpoints of two straight marks of §4. Thus off the list
$H$ is totally disconnected by the free arc property.
On a listed line $L$ through $m$, every nontrivial component
of $H$ is an interval parallel to $L$, with at least one
pure slot at each pair $B,2m-B$ there. Indeed each such
component contains a straight interval by the preceding
argument. Extend it to the maximal closed interval of
$H$ in its line. At least one slot is unmarked at each
pair, hence $H$ itself is confined locally to this line.
So the interval is a component. For example cut just
beyond its ends at two positions absent from $H$ and use
a thin open rectangle to isolate a clopen part of $H$
confined to the line.

Use a sufficiently late fixed stage of W on the paths
in the theorem, with the approximation error as small as
needed for all stated clearances. At clear switches use
short straight joins, still strictly clear. We can adjust
every ordinary internal join independently in a free
Lipschitz graph patch at its gate. Here are details.
Trim the two incident genuine passages in the patch at
points freely chosen on small open subintervals arbitrarily
near the gate. Use first transverse hits going away from
the old end, passing to a subsequence fixing a side reached
before leaving a small neighborhood. Consecutive joins
have distinct limiting positions, and truncated end joins
or vanishing end pieces can be dropped by end clearance.
Insert a genuine traversal between the chosen points with
shrinking joins at its ends. This is available on the
genuine graph interval of the gate, also for choices on
the same side of the old gate by taking distinct points
and trimming. Changes are uniformly small after pauses,
and the new joins have independent open ranges of choices.
We use no gate classification at these new positions.

For each range either choose $g$ there with $2m-g\notin K$
or pass to a matched subinterval. In the latter case the
preceding argument and C Theorem 5 give a compact range with
interior where both slots are pure on parallels to $L$.
This alternative is absent off the listed lines. The
seam at $T$ can be made shrinking to $T$ by W §7. At each
of its two visits take a short genuine end passage approaching
$T$, starting in a nearby free patch on that visit. Overlap
with the stage approximation in that patch, using one more
adjustable join between them. Indeed the genuine end passage
with its specified limiting end on the patch must exit on one
side in graph coordinate. Choose that end well inside a
free interval of $f$ with both sides available, pass to a
subsequence fixing the exit side, then take the stage late
enough to bracket an inner interval on the same side.
All these changes are within any prescribed small tolerance.

### Localization

Take disjoint small clopen neighborhoods in $H$ of the
finitely many components carrying the adjustable joins
that have not been cleared. For a join on $C$ use its
reflected range on $B$. Each whole range belongs to one
nontrivial component. Take separately an arbitrarily
small clopen neighborhood of the optional $B_0$, grouping
the remainder together. These choices are possible by
equality of components and quasicomponents. Test each
piece in open neighborhoods of the $B$ positions with
disjoint closures. All new boundaries stay clear in a
small ball about $m$, uniformly over the retained choices
by compactness. This uses only the possible limiting
positions, since the long slots at roots are in $K$ and
every uncleared join satisfies its stated condition. We
may realize individual choices on subsequences.

The remainder has even degree for all choices at late
indices. Otherwise summing over products of genuine
portions gives a genuine odd chart at $m$ with the given
restriction. We omit the countably many repeated positions
in such charts by §5. Thus off the listed lines we are done.
On each listed line take $m$ ordinary as in §6, excluding
also the orthogonal projections of all its parallel straight
marks. The omitted sets are countable even over all the lines.
Set $m$ to zero and $L$ horizontal.

At a component on the axis, $x_C-x_B$ has one strict sign
throughout since no horizontal interval of $K$ contains
zero. Keep this margin in its neighborhood. Cover the
paired positions by small rectangles, in each of which
one slot is in a pure horizontal interior, and the
negative of the other slot belongs to that same interior
whenever it is on the axis. Use smaller closed rectangles
inside this cover when choosing the clopen neighborhoods.
At any ordinary join on the piece the two long positions
are on the axis. Thus its degree is even by §6, exchanging
roles if necessary.

### A component across the vertical

Consider now a component at height $t\ne0$ containing
$(0,t)$. Both slots at $(0,\pm t)$ are pure by the
projection exclusion. We claim $K$ near zero must lie
weakly on one side of the axis.

Otherwise take another nearby ordinary repeated position
$(a,0)$ on the axis. One strict side approaches it, since
no interval on the axis contains it. In the ball of radius
$|a|/10$ at zero take a small arc to the opposite strict
side and a finite chain of genuine traces there as in
§6. Hold $Y$ near $(a,0)$ on the first strict side,
so close that $-y_Y$ avoids the finitely many endpoint
levels and one genuine passage of $X$ brackets it.
With the two genuine horizontals as $B,C$, at $y_X=-y_Y$
we need
$$
         x_B+x_C=x_X+x_Y,\qquad
         (x_X-x_Y)(x_B-x_C)+2t(y_X-y_Y)=0 .
$$
The unique solution is strictly inside the available
intervals since $|x_X-x_Y|>|a|/2$, $a$ can first be
made small and then $|y_Y|$ arbitrarily small.
This gives odd degree. Interpolate to the horizontal
model, solve the two displayed equations for the two
abscissas on height roots, and homotope these solutions
to fixed interior values there. The remaining height
degree is odd, with both diagonals separated, impossible.

Take $K$ locally at nonnegative height. Then at limiting
roots on this piece, for all targets sufficiently near
zero at strictly positive height, $|x_C-x_B|$ has a
uniform positive lower bound. Otherwise a limit at
zero lies over the vertical abscissa. We take our
neighborhood there inside the two pure patches, by
keeping the rest of that vertical line outside the
chosen clopen. But in these patches the height sum
must vanish.

Use the two small genuine ancestors at the visits as in
§6, with the second trimmed between horizontal anchors
on opposite sides. Choose a fixed $X$ on the first visit
arbitrarily near zero, at positive height and outside the
second support. Indeed any time neighborhood has points
at strict height. A nontrivial open time portion there
cannot lie in the totally disconnected intersection.
Use a genuine position approaching $X$ and let $Y$ move
on the trimmed passage. On these midpoint targets the
height sum is strictly positive with uniform slack, so
joins are absent. Split by the two signs of $x_C-x_B$.
If the piece was odd, one of the signs has odd degree
throughout this motion on a subsequence. The two $Y$
ends strictly bracket $(X-Y)\cdot(C-B)$ by the horizontal
margin and the choice of $X$ sufficiently close to zero.
This forces a genuine root with positive separation,
again impossible.

### All other matched components

Each remaining piece has a strict horizontal difference
with a fixed margin, and the joins here have heights
$t\ne0$. Use the same two genuine ancestors and horizontal
anchors. First choose $X=(a,z)$ on the first visit
sufficiently near zero for strict scalar bracketing on
all these pieces. Take $z\ne0$ with no interval of $K$
at height $-z$, possible by continuity and countability
of horizontal supports.

At a join $g=(u,t)$ a scalar zero would require
$$
          Y=(p,-z)\in K,\qquad (p-u)^2=(a-u)^2-4zt ,
$$
by equal distances to $g$. Adjust $u$ inside its available
interval to avoid this. Indeed away from the finitely many
discriminant zeros each real branch has nonzero derivative
$(p-a)/(p-u)$ since $zt\ne0$. Its closed set of forbidden
values has empty interior. Make these choices independently
for the finitely many joins. All these exclusions persist
under small changes of $X$ by compactness. Now move $X$
slightly on its time neighborhood to put it outside the
opposite ancestor support by total disconnectedness.

With these joins, odd degree on any remaining piece would
give the same scalar bracketing contradiction with this
fixed $X$ and the other genuine passage. The two diagonals
are separated and a join at a root of the three tests is
excluded by construction. Thus all these pieces are even
simultaneously. We have not assumed constancy of their
individual degrees during adjustments. The total remains
odd, proving the midpoint theorem.

<a id="switch"></a>

## 8. Countability at a split line

Suppose the two vertical rays at zero are traversed on $f$
at distinct visits. At each visit take the other short arm
of $f$, directed away from zero. Say an arm goes right if
all its subsequent abscissas are strictly positive. Use
the analogous convention on the left.

**Split theorem for common positions.** If both arms go
right, their set $R_+$ of common positions is countable in
some neighborhood of zero. Suppose instead that one goes
right, one left, and at a third visit to zero one arm goes
right and one left. Use $R_+,R_-$ for the common positions
of the two right and two left arms respectively. Then at
least one of these sets is countable in a neighborhood of
zero.

Take the arms closed, on disjoint time intervals except at
the corresponding visit when appropriate. The common sets
are compact totally disconnected. We use rightward centers
below, reflecting for leftward centers. Use vertical ends
at heights $\pm4\eta$ for small $\eta>0$, with both
punctured intervals genuinely traversed. Take all arms
in $|y|<\eta$.

### Doubling

For all sufficiently small $m\in R_+$ except countably
many, every hit of $2x(m)$ on either right arm is $2m$.
Indeed if a crossing between strict sides of this abscissa
misses $2m$, compare it with the two vertical intervals
switched at zero. The switch is clear. The midpoint degree
at $m$ is odd by vertical then horizontal bracketing, and
the slots are separated by abscissa. This contradicts §7.

In detail, with $d=2x(m)>0$ below both terminal abscissas,
take the first reach of $x>d$ in the sense of infimum
and the last $x<d$ before it in the sense of supremum.
The intervening image is a vertical interval, possibly
a point. Every eligible $2m$ with this abscissa belongs
to it, by slightly enlarging in time to a strict crossing.
The two intervals on the two arms have at most one point
in common by total disconnectedness. Thus we can discard
the countably many local extreme abscissas at the cost
of countably many more $m$. At every other abscissa
each hit is approximated on both sides, as required.

### Switching the receiving arm

Take $m\in R_+$ small with $4x(m)$ below both terminal
abscissas. We omit the countably many exceptions of §§5–7
and doubling. Require uncountably many eligible positions
in every neighborhood, again omitting at most countably
many. Call a nonzero $D\in R_+$ available if both right
arms reach it within prefixes in $|x|<x(m)$. Similarly
use $E\in R_-$ in the second setting. We claim, outside
further countably many $m$, that
$$
 \begin{array}{ll}
    2m-D\in R_+ & \text{for every available }D
                         \text{ in the first setting},\\
    2m-D\in R_+\ \text{or}\ 2m-E\in R_+
                  & \text{for every available pair }D,E
                         \text{ in the second}.
 \end{array}                                               \tag{18}
$$

In the first setting form a path $B$ from the vertical end
on one visit to zero, out to $D$ on its arm, back to zero
on the other arm and then to the other vertical end.
For $C$ use any right arm missing $2m-D$. All switches are
clear. The equation $B+C=2m$ has odd degree. Contract
the detour linearly. The two $C$ faces stay clear by
$|x_B|<x(m)$ and the $B$ faces by ordinate. Then use
ordinary coordinate bracketing. At roots $x_B<x(m)<x_C$
with slack. This contradicts §7, proving the first claim.

In the second setting take $B$ similarly from the vertical
visit with right arm, via $D$ to the third visit at zero
and via $E$ to the remaining vertical visit. If (18)
fails, use a nearby $m'\in R_+$ with doubling, and put
$T=2m'$ so that
$$
                       x(2m-D)<x(T)<x(2m-E).
$$
Take for $C$ the right arm missing $2m-D$ up to its first
hit of $x(T)$, then the one missing $2m-E$ from its last
hit of $x(T)$ to its terminal end. Both hits are $T$.
The switches at $D,E$ are clear and we have the same
odd degree with separated slots.

We can choose $T$ outside W §7 exceptional images, and
outside all straight segments of $K$ since $T$ is repeated
on $f$ and only countably many repeated positions on such
segments are possible. The latter follows from the marks
in §4 and countability of supports. Thus $B_0=2m-T$,
if present, is a singleton component of §7. By that theorem
it must be present, with an odd comparison localized as
close as desired to $B_0,T$. This comparison is clear of
every join except the shrinking seam at $T$ in $C$.

### Away from a list of lines

Divide the eligible centers according to $T=2m$ in §4,
omitting the countable exceptional points there. We first
work off the countable list of lines, including all halves
of lines in §§2,4. Thus $2m$ is either outside those
supports altogether or on a specified nonlinear rectangular
hyperbola $G$. Use the corresponding class of centers
also to choose nearby $m'$. If near a nonzero $m$ the class
lies on its radial line, transfer that position to the
line argument below. This adds only countably many lines
by a countable basis.

Otherwise take centers $m_j$ in the class approaching $m$
off its radial line, with unit secants tending to $v$ and
pairs of visits converging to a pair over $m$. Take two
choices $T_i=2m_j$ arbitrarily close to $2m$ with $T_i-m$
nonparallel to each other and having nonzero products with
$v$. Indeed these vectors tend to $m\ne0$, none parallel
to that limit. If $m\cdot v=0$ use the strict limiting
secant product of the differences. In the conic class
require $2m-T_i\notin G$ by finite intersection, excluding
the center of $G$ in choosing $m$. Thus in the two localized
comparisons the directions of $C-B$ lie in disjoint windows
even up to sign, each with a strict projection against $v$.
Require also $B$ off $G$ in the conic case.

Take small genuine ancestors at the two visits over $m$
inside both comparison balls as in §5. Trim $Y$ between
limiting ends $m,m_j$ for a sufficiently late $j$.
Choose $X$ on a nontrivial genuine subpassage very near
a still later $m_k$ on the first visit, off the opposite
ancestor support. This is possible by total disconnectedness
and free arcs on every time interval. Its projections
against both windows are strictly bracketed by those of
the $Y$ ends by the secant choice. All passages can use
the common trace family.

In each test the degree continuation of §6 now gives
a compact connected limit of
$$
                  B+C=X+Y,\qquad (X-Y)\cdot(C-B)=0           \tag{19}
$$
covering the chosen $X$ passage. Both diagonals are
separated. Hence every member requires $C=T_i$ by collapse.
By §4, used with $D=T_i,Z=B$, the position $B$ stays
fixed. The nontrivial $X$ passage then lies on one line
perpendicular to $T_i-B$. This cannot hold in both windows.

### The seam on a line

On each prescribed line choose $m$ ordinary and a condensation
point of the eligible positions there. Use coordinates in
which the original origin is $(0,2c)$, $m=(a,c)$ and the
doubled line is the horizontal axis. Take $a>0$, $a\ne|c|$
by orientation and omission of finitely many points.
Use eligible $T=(t,0)$ arbitrarily close to $(2a,0)$ in a
perfect compact set as in §5, either with both sides
approaching throughout or just one common side and the other
locally absent. Take $T$ outside the countable exceptions
of §4 and such that $B_0$ avoids all horizontal marks.
If $c=0$ and $B_0$ belongs to a horizontal interval of
$K$, the localization can keep $B$ in a pure patch and
the reflection in $m$ of every horizontal $C$ in that
same patch. Only the seam can be used, when both long
positions are horizontal. This contradicts §6.

In the one-sided case arrange both seam ends strictly on
the available side with heights much greater in absolute
value than the Hausdorff errors to $K$. Indeed the genuine
ends in §7 approaching $T$ contain strict positions
arbitrarily close to $T$ on their limiting supports since
no horizontal interval contains $T$. Trim there with the
same diagonal choice as in §5. The localization proof uses
only the limiting positions of the shrinking seam and so
works with this choice.

Use the two genuine short passages of §6 for $X,Y$ based
on common anchors on $y=c$ bracketing $a$, with $X$ small
enough for strict scalar bracketing by the $Y$ ends.
Choose the $X$ ends $(x_1,c),(x_2,c)$ with $x_1<a<x_2$
off all listed nonhorizontal lines and nonlinear rectangular
hyperbolas. These exclusions cost countably many positions
in the approach property of §6. Use (19) and continuation
as before, retaining the records of EP III §§2–3 so that
$X,Y$ project every subcontinuum to traces or points.
At positive members, meaning $X\ne Y$, we have $C=T$.
In the one-sided case the extra provision of §4 holds
by (12) and the dominance of the seam-end heights as in §5.
Indeed $z\ne k$ at positive members since $t>x,p$.

On every compact connected positive part with $B$ off
the horizontal, $s=x+p-t=x_B$ is constant. Apply §4 with
$D=T,Z=B$ and the stated separations (11), ensured by
$a>0$, $a\ne|c|$ and sufficiently small neighborhoods.
The horizontal alternative would persist throughout and
is impossible since the $X$ projection cannot lie on a
horizontal segment through $m$. Thus if positions move,
either $B$ is fixed and $X,Y$ are on an oblique bisector,
or the vertical and conic of (5) occur.

At either prescribed $X$ end one must have $X=Y$.
Indeed at a positive member with $B$ horizontal the short
positions have equal abscissas and opposite heights, which
is impossible near $c\ne0$ and gives coincidence at the
anchor for $c=0$. If $B$ is off the horizontal, take a
nonconstant connected part in that open condition through
the member, by boundary bumping in a small closed position
ball. Both remaining assignments would put the anchor on
an excluded support.

Use $s=x+p-t$ also at collisions. Its range covers
$[2x_1-t,2x_2-t]$. If $c=0$ choose a closed nontrivial
inner band missing $K$ on the horizontal, possible since
$B_0$ is on no horizontal interval by the case already
excluded. For $c\ne0$ take any such inner band. Restrict
to a compact connected crossing of the band. Every
positive member on it has $B$ off the horizontal with
uniform slack.

The collision positions of $X=Y$ are totally disconnected.
If there is at most one, a smaller band missing its $s$
value must be crossed on the positive part, contradicting
constancy. Otherwise separate them into two disjoint
nonempty compact sets. On the pairs $(X,Y)$ use the
distance to the first diagonal set divided by the sum
of distances to both. Take connected crossings of
$[1/n,1-1/n]$ for this function. They are positive parts
with nonconstant plane image. Take a Hausdorff limit of
these images, keeping one assignment type and the sign
of $y_B$ on a subsequence. It meets both collision sets.
But for fixed $B$ the only collision is $(B+T)/2$.
On the conic assignment take limits of $b,q$ in (5).
At a collision $x=(t+b)/2$ and $z^2=(x-b)^2-q$ with the
sign of $z$ given by $y_B=2z$ with uniform slack.
Again only one collision position is possible.
This proves (18).

### Translation on a compact set

For each side in the problem let $Q_s$ consist of the
condensation points of $R_s$. These compact sets have no
isolated points and $R_s\setminus Q_s$ is countable.
Suppose every $Q_s$ has nonzero positions arbitrarily
near zero. Take $\tau>0$ so small that $|x(m)|\le2\tau$
on the common sets ensures all required smallness, by
strict signs away from zero and compactness.

First $2m\in Q_s$ for $m\in Q_s$, $|x(m)|\le2\tau$,
by doubling and closure. Second, for any $m\in Q_s$,
$0<|x(m)|\le\tau$, there is a side $\sigma$ with
$$
     2m-d\in Q_s\qquad
     (d\in2Q_\sigma,\quad 0<|x(d)|<|x(m)|).                   \tag{20}
$$
Indeed at an ordinary center (18) implies that all
available positions of one side work. Doubled positions
of ordinary half-sized inputs are available at their
first hits by doubling. Vary the inputs in the perfect
set to get (20) by condensation. Then approximate any
center by ordinary ones, keeping one side on a subsequence.
The strict inequality on the inputs suffices.

Put
$$
           F_s=\{z: |x(z)|\le\tau,\quad 2^{-n}z\in Q_s
                                      \ \text{for all }n\ge0\}.
$$
Each is compact and contains nonzero positions. Double
arbitrarily small nonzero choices up to first abscissa
magnitude in $[\tau/2,\tau]$ and take a limit. Each
$F_s$ is stable under halving.

Use a nonempty relatively open patch of $F_s$ in
$a<|x(z)|<b$, $0<a<b<\tau$, and $0<c<\min(a/2,\tau-b)$.
For each $z$ there apply (20) at $2^{-n-1}z$, keeping a
side $\sigma$ occurring infinitely often. The inputs
$2^{-n}d$ give
$$
                 z-d\in F_s\qquad(d\in F_\sigma,\ |x(d)|<c).
$$
Indeed $2^{-n}(z-d)\in Q_s$ for infinitely many $n$,
so doubling gives it for all $n$. For each sign this
condition is relatively closed. Thus one sign works on
a smaller nonempty relatively open patch. Start there
with a small ball whose intersection with $F_s$ stays
in the patch. For arbitrarily small fixed nonzero
$d\in F_\sigma$ iterate subtraction until the resulting
mesh spans half the ball radius. Passing to a subsequence
of directions gives a nontrivial line segment in $F_s$,
contrary to total disconnectedness. This proves the split
theorem for common positions.
