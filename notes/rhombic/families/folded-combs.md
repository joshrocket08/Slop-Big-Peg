# A weak rhombic bound for folded combs with unrestricted returns

[Weak rhombic Big Peg](../README.md) · Geometric families · Research draft

Let $M(\Gamma)$ be the supremum of the areas of rhombi with four
vertices on a Jordan curve $\Gamma$ in any order. A passage is a
contiguous subpath, in either orientation and with arbitrary
backtracking. An actual horizontal crossing of $[-L,L]$ means a
passage between its two vertical walls. One can always trim it to
stay between them.

We give a fixed finite transverse pattern of passages which forces
a positive lower bound for $M$, even when the joins may lie at
arbitrarily large, unrelated distances. No assumption is made on
the part of the curve outside the test window or on its ordering
of the passages. The pattern itself, the amount of clearance and
the aspect ratio matter. This is a subclass result. In particular
it does not assert such a bound for three arbitrary almost
parallel traversals.

Sections 1–8 prove the finite pattern theorem and give nested
examples. Section 9 replaces the finite pattern by separated
perfect sets of heights. Section 10 gives a packing bound for
strands in a strip without any prescribed relations among their
heights. It uses the comparison machinery of §§2–7 and 9, together
with Theorems 1 and 4 of [the limits note](../compact/limits.md).
Sections 1–9 use ideas of Part 6 of that note but are
self-contained apart from elementary properties of degree
modulo two. The observed heights can be extremely sparse.
There is no initial patch becoming dense in a disk.

## 1. The test and the theorem

Use coordinates in units of a scale $r>0$, after any rigid motion.
Put
$$
             \sigma=10^{-3},\quad \delta=10^{-16},\quad
             \Delta=100\delta,\quad \lambda=100\Delta.
$$
The small constants leave generous margins in the estimates.

Take seven primary heights, for instance $2,4,8,\ldots,128$.
For every triple $h,b,c$ of **distinct** primary heights
use four more heights, called companions,
$$
                   b+c-h\ \pm\delta,\qquad
                   b+c-h\ \pm\Delta.                          \tag{1}
$$
The primary heights are separated by at least one, and all
companions are at distance at least one from every primary
height. This follows from uniqueness of the binary expansion
of a sum of two distinct powers of two. The proof works with
any fixed seven primary heights satisfying these separations.

**Theorem.** There are absolute constants $L<\infty$,
$\epsilon>0$ and $c_*>0$ with the following property.
In the window $|x|\le L$ require

* a crossing at every primary height and every height in (1),
  each staying within $\epsilon$ of its stated height,
* for each primary height $h$, no point of $\Gamma$ in the two
  gaps $\epsilon<|y-h|\le20\sigma$ in the window.

Then $M(\Gamma)\ge c_* r^2$ in the original units.

There are at most $7+4\cdot7\binom62=427$ prescribed heights.
Any extra passages or return patterns within the window are
allowed subject to the fourteen gaps. In particular if the
inradius is $R_{\rm in}$, for each fixed $C$ the family admitting
this test at some scale $r\ge R_{\rm in}/C$ satisfies weak
rhombic Big Peg with constant $c_*/C^2$. The diameter divided
by $R_{\rm in}$ is unrestricted. Section 8 describes examples
with nested returns and oscillation onto a flat interval.

### Why the companions are useful

On a very long outgoing passage at one height $h$, comparing
positions near abscissa $u$ to two other passages near $u/2$
requires a fourth position near the origin at a height close
to $b+c-h$. There may be no passage at that exact height. The
two companions at offset $\delta$ give both signs in a degree
test for the heights of first visits. The larger offsets
$\pm\Delta$ absorb the resulting errors in a test for last
visits. We then use a separate two-passage comparison in the
reverse horizontal direction. It suffices to control the first
half of the long interval in this way. The small-offset test
then controls **all** visits on a much larger interval.

Seven labels allow four to be selected on one side in a
two-coloring. Four suffice to compare any two of them to the
same other pair. At a later step we need two available labels
even after discarding a specified one and at most one
exceptional one.

## 2. Collapse setup and the extension to be proved

If the theorem fails take $r=1$, $L=i$, $\epsilon=1/i$,
$c_*=1/i$ and failing curves $\Gamma_i$. Thus
$M(\Gamma_i)\to0$. The following facts hold on this one sequence.

1. At every primary and every fixed companion height there are
   actual traversals of every fixed compact horizontal interval,
   with ordinate errors tending to zero.
2. In every fixed bounded abscissa interval all visits within
   $20\sigma$ of any primary height $h$ have ordinate $h+o(1)$.

The second fact holds also in windows tending to infinity
sufficiently slowly. Choose $L_i\to\infty$ so that it holds
uniformly for $|x|\le L_i$ and that we have actual primary
traversals across this window with errors $o(1)$.

Say a label $h$ is available to the right to distance $R$ at
slope $t$ if there is a traversal of $[0,R]$ with
$$
                          |y-tx-h|\le\sigma.                    \tag{2}
$$
Use $[-R,0]$ on the left. A slope, distance and side are
successful if at least four primary labels are available
with that same slope, distance and side.

**Extension.** Suppose the right side is successful along a
sequence with $R=R_i\ge L_i/2$ and $t=t_i=O(1/L_i)$. There is
a corrected slope $t'$ with
$$
                         |t'-t|R\le3\sigma                      \tag{3}
$$
such that the following holds on all late curves. For **any**
primary label $h$, a passage meeting $x=0$ and staying in
$$
           -.75R\le x\le1.6R,\qquad |y-tx-h|\le10\sigma
$$
satisfies
$$
                         |y-t'x-h|\le \sigma/100 .             \tag{4}
$$
The reflected statement follows on the left.

We prove this in §§3–6. Section 7 shows how the extension
closes the argument, without any bound on the sizes of excursions.
All assertions used for the extension can be checked on
subsequences. If needed, to choose slopes on the whole sequence,
make a fixed choice of four qualifying labels and traversals
at each index, and use the slope formula of §5. Since there
are only finitely many choices of labels, for the proof one
may keep those labels fixed after extraction.

### Coordinates and degree conventions

Rotate to orthonormal coordinates
$$
     X=(x+t y)/d=d x+tY,\qquad Y=(y-tx)/d,
                              \qquad d=\sqrt{1+t^2}.
$$
All heights under discussion are in a fixed bounded range.
Thus for bounded $X$ both facts 1–2 apply in the rotated frame,
using slightly longer traversals followed by trimming. In
particular every visit in a fixed $X$ window within $12\sigma$
of a primary height is at that height to $o(1)$.

Call the four chosen labels active. From each
chosen rightward traversal keep the passage from its start until
the first visit to
$$
                         S=dR-1 .
$$
Write this passage as $T_h$. It starts at $X=o(1)$, has
$-1\le X\le S$, and remains within $2\sigma$ of height $h$
in the rotated coordinates. It may run back and forth
arbitrarily often.

Choose a fixed large $K$ so that every height considered has
absolute value less than $H$ with $K>1000(1+H)^2$. We use $X_Z,Y_Z$
for the coordinates of a position in slot $Z$. All tests count roots
using degree modulo two. When a strict sign of a scalar quantity
marks the roots, the degree restricted to that sign is constant
on a connected compact set of parameters if no boundary root
or tie occurs. This follows from local homotopy invariance and
compactness. When the equations prescribe targets strictly inside
the corresponding traversal walls, their total degree is one,
by interpolating each target to a fixed interior value. This works
for arbitrarily many visits and no regularity of the passages
is necessary.

The relevant scalar matchings can also be taken connected. Two
continuous scalar paths between their common minimum and maximum
admit a compact connected set of equal-value pairs joining the
corresponding ends. Approximate by piecewise linear paths with
strict end extrema, no flat edges, and distinct intermediate vertex
values across the paths. The equality locus in the parameter
rectangle consists of polygonal curves with just two boundary
ends at the indicated corners. Take a Hausdorff limit of the
connecting arcs. We apply this also after clipping values to
a common closed interval.

## 3. First and last visits

Use the term displacement for $Y-h$ on $T_h$. We show that
displacements near first visits to any level agree up to a small error
across all the active labels. We will also need the same property
for visits near a specified last crossing. The two common
displacements are not yet asserted equal.

### 3a. Comparing three active labels

Take three distinct active labels $h,b,c$ and
positions $A,B,C$ on their respective traversals. Put $q=b+c-h$.
Use $P$ on a central traversal at height $p=q\pm e$
where $e=\delta$ or $\Delta$. Suppose we match $A,B$ so that $X_A-2X_B$ is
bounded by a fixed constant. We will use either the actual
abscissas $a_0=X_A,b_0=X_B$ or a lower clipping of the pair
specified below. In either case $a_0-b_0\ge K/2$. Prescribe
$$
 \begin{aligned}
 X_C&=a_0-\sqrt{(a_0-b_0)^2+(Y_A-Y_B)^2-(Y_A-Y_C)^2},\\
 X_P&=b_0+X_C-a_0 .
 \end{aligned}                                               \tag{5}
$$
In the second target substitute the first one for $X_C$.
The first target differs from $b_0$ by less than one. The
second stays in a fixed bounded interval, so one sufficiently
long central passage serves throughout.

Mark the degree in $C,P$ by
$$
                       F=Y_A+Y_P-Y_B-Y_C>0 .
$$
At an unclipped tie there is a parallelogram $A+P=B+C$
with $|A-B|=|A-C|$. Its diagonal $AP$ has length at least
$K/2$ and $BC$ has length bounded below by the vertical
separation of the two labels. This contradicts collapse.
Whenever there is lower clipping all three primary contacts
are at bounded abscissas, giving $F=p-q+o(1)$ at the roots
and again no tie.

In each application the horizontal targets are interior, and
at the starting pair of a connected matching $F$ has the
sign of $p-q$ at all roots. At its final pair write $D_A=Y_A-h$,
$D_B=Y_B-b$, and let $I_C$ be the range, or the closed interval
hull of the range, of $Y_C-c$ over the specified possible visits
of $C$ at the final pair. We get
$$
                   \operatorname{dist}(D_A-D_B,I_C)\le e+o(1).      \tag{6}
$$
Indeed for a violation with a fixed positive margin choose
the appropriate sign in (1) at offset $e$ to
make the initial and final signs opposite. The marked degree
would change between zero and one. This argument gives
uniformity in the indicated final visits by testing any
violating sequence.

### 3b. First visits

For $u\to\infty$ with $u\le S$ and fixed $D_0\ge1$, write
$E_h(u,D_0)$ for the set of displacements at $|X-u|\le D_0$
up through the first visit of $T_h$ to $\min(u+D_0,S)$.
Put $w=u/2$ and use $e=\delta$. For any fixed $D_1\ge1$ we claim
$$
 \operatorname{diam} E_h(u,D_0)+\operatorname{diam} E_b(w,D_1)
           \le\operatorname{diam} E_c(w,D_1+2)+2\delta+o(1).            \tag{7}
$$

Independently choose any two of the specified visits of $A,B$,
one for each slot. On their prefixes up to these visits clip
$X_A,2X_B$ to the interval
$$
                [K,u-D_0-2D_1-2].
$$
The starting positions attain the lower clipped end, the
chosen positions attain the upper one, and the connected
matching of §2 applies. On the matched pairs $X_A-2X_B$ is
bounded in terms of the fixed constants. For (5) use
$$
                 a_0=\max(X_A,K),\qquad b_0=\max(X_B,K/2).
$$
If clipping changes one abscissa then both clipped scalar
values are at the lower end. Else on the portion of the
matching away from the upper end we have $a_0=2b_0$, and at
the upper end $a_0-b_0\to\infty$. Use $C$ up to its first
visit to $w+D_1+2$. By (5) its target is always interior, and
at the chosen pair all roots give visits in $E_c(w,D_1+2)$.
At the starting pair all three primary contacts have bounded
abscissa. Thus (6) holds. The range of the independent
differences $D_A-D_B$ has diameter the sum on the left of
(7), proving it.

Alternate $b,c$, increasing $D_1$ by two each time, and sum
(7) for any fixed number of steps. All diameters are at most
$4\sigma$, so letting the number of steps increase **after**
the limit in $i$ gives
$$
                         \operatorname{diam} E_h(u,D_0)\le2\delta+o(1).
$$
This holds for every active label. In (6) use the respective
first visits at $u,w$. If $f_h(u)$ denotes the displacement
at that first visit, we have proved
$$
                     |f_h(u)-f_b(u/2)-f_c(u/2)|\le3\delta+o(1).            \tag{8}
$$
For any two active labels on the left we may choose the same
two labels on the right, by the four active labels. Their first
displacements therefore agree within $6\delta+o(1)$. Fix one label for
the common function $f$ on $[0,S]$, defining it as zero
on $[0,1]$. The bounded range of $u$ is covered
by the central isolation. We obtain, uniformly,
$$
 \begin{aligned}
 |f_h(u)-f(u)|&\le6\delta+o(1),\\
 |f(u)-2 f(u/2)|&\le15\delta+o(1),\\
 |f(u)-f(v)|&\le2\delta+o(1)\quad\text{if }|u-v|\text{ stays bounded}.
 \end{aligned}                                               \tag{9}
$$
In the first line use the same convention near the starting
wall. For the last line both visits are in a common first
window. Each assertion follows for variable arguments because
any violating sequence has a subsequence with bounded or
diverging $u$.

### 3c. Last visits before a specified wall

Take $u\to\infty$, $U-u\to\infty$, $U\le S$. Let
$G_h(u,U,D_0)$ consist of displacements at $|X-u|\le D_0$
between the last visit to $u-D_0$ before the first $U$
and that first $U$. Use $e=\Delta$. With $w=u/2$ put
$$
                   J_b(D)=G_b(w,U/2+D,D).
$$
We have
$$
 \operatorname{diam}G_h(u,U,D_0)+\operatorname{diam}J_b(D_1)
                \le\operatorname{diam}J_c(D_1+2)+2\Delta+o(1).        \tag{10}
$$
Indeed match the portions from any chosen visits on the left
up to their respective terminal walls $U,U/2+D_1$, clipping
$X_A,2X_B$ to $[u+D_0+2D_1+2,U]$. Start the matching at the
terminal walls. Here $X_A-X_B\to\infty$ uniformly, so use
(5) without the lower clipping. Use $C$ between the last
$w-D_1-2$ before the first $U/2+D_1+2$ and this first visit.
Its horizontal target stays interior. At the terminal walls
all $C$ roots are near the first visit to $U/2$ in the
sense of §3b, since they have $X_C=U/2+O(1)$ and precede
the first visit to $U/2+D_1+2$. The same first-window
estimate holds for $B$. By (8) the initial value of $F$
differs from $p-q$ by at most $7\delta+o(1)$, using
$2\delta+o(1)$ for each of the two first windows. Since
$e=\Delta$, the starting sign is strict as required.
At the other end the possible $C$ visits
give displacements in $J_c(D_1+2)$. Thus (6) proves (10).

Telescope as in (7), using the same definition of $J$ each
time. No nestedness of these last windows is required. It
follows that the diameters of the $G_h$ are at most
$2\Delta+o(1)$. For any two choices of $h$ use the same
other labels $b,c$, the same visit of $B$ in $J_b(D_1)$,
and the same $J_c(D_1+2)$. By (6) their last displacements
differ by at most $4\Delta+o(1)$, since $J_c(D_1+2)$ has
diameter at most $2\Delta+o(1)$. In particular all visits
in the four windows agree within $6\Delta+o(1)$ with the
displacement at the last $u$ before the first $U$ for any
one active label. This slightly weaker bound also permits
using different fixed window sizes in this comparison,
since each contains the corresponding last $u$.

## 4. Intermediate visits

Put $U=.98S$, $V=.9S$. We prove, on every active passage up
through the first visit to $V$,
$$
                           |Y-h-f(X)|\le\lambda+o(1).          \tag{11}
$$
For $X<0$ put $f(X)=0$. The issue is an arbitrary interior
visit with no restriction on how far the passage has already
gone and come back.

### 4a. A comparison in the reverse direction

Let $u\to\infty$, $u\le V/2$. Write $\alpha$ for the
displacement on one fixed active passage at its **last**
visit to $u$ before the first $U$. Look on each active
passage at **all** visits with $|X-u|\le1$ up to the first
$U$. Among any two active passages there cannot be visits
on both whose displacements exceed $\alpha+18\Delta$ by
a fixed positive amount. Nor can both be below
$\alpha-18\Delta$ by a fixed positive amount.

To prove this use any two active labels $h_0<h_1$. Assign
$A,B$ to the lower strip and $C,P$ to the upper. Take
$g=h_1-h_0\ge1$ and use reflected, rescaled coordinates
$$
              \xi=(U-X)/g,\qquad \zeta=(Y-h_0)/g,\qquad
                          v=(U-u)/g .
$$
The two main passages are the prefixes to the first $U$.
We also use four reference passages, oriented in the
direction of increasing $\xi$ between their end walls:

* For $A,C$ take the portions from the first $U$ back to the
  last $u-10g$ before that visit. Their $\xi$ end walls are
  $0,v+10$.
* For $B,P$ take the portions from the first $U+10g$ back to
  the last $u-10g$ before **that** visit. Their $\xi$ end
  walls are $-10,v+10$.

The first pair of reference passages are subpassages of the
main ones. At visits within 10 of $v$ in the reference
passages, the displacements of $A,C$ in the original units
are within $6\Delta+o(1)$ of $\alpha$ by §3c. Those of
$B,P$ are within the same error of a possibly different
common value $\beta$, taken at the last $u$ before the
first $U+10g$. It is important that the two left slots
use the same terminal wall as each other. Their common
value cancels from the mark.

On the four references use
$$
 \begin{aligned}
 \xi_A+\xi_P&=\xi_B+\xi_C,\\
 s t_0&=\kappa,\qquad s=\xi_A-\xi_P>0,\quad
                         t_0=\xi_C-\xi_B>0,\\
 \kappa&=(\zeta_P-\zeta_A)(\zeta_C-\zeta_B).
 \end{aligned}
$$
We have $.99^2\le\kappa\le1.01^2$. Mark by
$F=Y_A+Y_P-Y_B-Y_C>0$. A tie would give a rhombus
with both diagonal lengths at least $.99g$, impossible.
The marked degree with supplements $\xi_A=v,s=1$ equals
that with $\xi_C=v,t_0=1$. To see this, keep the common
midpoint at $v-1/2$ and interpolate the other equation by
$$
              (1-z)(s-1)-z(t_0-1)=0,\qquad 0\le z\le1 .
$$
At roots $s,t_0$ lie between $.99^2$ and $1.01^2$ by
their product. All positions remain interior. Changing the
supplements to the stated ones at either end is an invertible
linear recombination of the equations.

Now move $A$ on its **entire main passage**, with $a=\xi_A$.
Replace $s=1$ by $s=D(a)$, where
$$
 D(a)=
 \begin{cases}
  1/2,&a\le v-2,\\
  (a-v+3)/2,&v-2\le a\le v-1,\\
  1,&v-1\le a\le v,\\
  1+2(a-v),&a\ge v.
 \end{cases}
$$
Count in $P,B,C$ on the three references. Their targets are
$$
 \xi_P=a-D(a),\quad
 \xi_B=a-D(a)/2-\frac{\kappa}{2D(a)},\quad
 \xi_C=a-D(a)/2+\frac{\kappa}{2D(a)} .                         \tag{12}
$$
For $0\le a\le v-2$ the last target is between $a+.7$
and $a+1$, and the other two exceed $a-2$. For $v-2\le a\le v$ all three are within four of $v$. Finally for
$a\ge v$ the midpoint is $v-1/2$ and
$\xi_P=2v-a-1$, which stays positive for large indices
since
$$
           a\le (U+1)/g,\qquad 2v-(U+1)/g\to\infty .
$$
Thus every target is interior. The total degree is one and
the marked degree is constant. The positive product equation
and (12) give the same degree. With $s$ prescribed one may
subtract the multiple $t_0(s-D(a))$ from $s t_0-\kappa$,
divide by $D(a)>0$ and solve the two linear equations for
the remaining targets.

This conditional marked degree equals the four-slot degree
just computed. Indeed on the reference for $A$ add its
scalar equation $\xi_A=v$, which has odd crossing degree.
On this equation the replacement of $s=1$ by $s=D(a)$
has no effect. With the scalar equation retained, the
position of $A$ in the remaining tests and in the mark
can be moved to any prescribed visit of its main passage
by linear interpolation of its path parameter. The
interior estimates and no-tie property hold throughout.
At the end the degree splits as the product with the
scalar crossing degree.

Hold $C$ instead and prescribe $t_0=D(\xi_C)$, interchanging
the roles $A,C$ and $P,B$ but keeping the same mark.
The estimates and the argument are identical. Thus the two
conditional marked degrees are equal. At the chosen visit
of $A$, with $|X_A-u|\le1$, all three other targets are
within four of $v$. The mark is determined by
$$
                 F=(Y_A-h_0)-\alpha+E,\qquad
                                   |E|\le18\Delta+o(1).
$$
At a chosen visit of $C$ it is determined by
$F=\alpha-(Y_C-h_1)+E$ with the same error bound. The two
forbidden pairs of deviations would give opposite marked
degrees. This proves the comparison.

### 4b. Using two of the remaining labels

At first visits to $u$ the displacements on all active
passages are within $6\delta+o(1)$ of $f(u)$. Applying
§4a to two such visits gives
$$
                        |\alpha-f(u)|\le19\Delta+o(1).
$$
Consequently among the active labels at most one can
have visits in the stated window with displacement above
$f(u)+40\Delta$ on a late curve. Likewise at most one
can have a visit below $f(u)-40\Delta$. The exceptions
may differ.

To prove (11), consider a visit of $A$ at $X_A=x_0\to\infty$
on its prefix to the first $V$, and set $u=x_0/2$. For an
upper bound choose two other active labels $b,c$ with no
upper exception at $u$. Such two exist among four labels.
Take $B,C$ on the prefixes to the first $U$ and use a
central traversal $P$ at $p=b+c-h-\delta$. As $A$ runs
over its whole prefix to $V$, prescribe
$$
 \begin{aligned}
 a_0&=\max(X_A,K),\qquad b_0=a_0/2,\qquad X_B=b_0,\\
 X_C&=a_0-\sqrt{(a_0-b_0)^2+(Y_A-Y_B)^2-(Y_A-Y_C)^2},\\
 X_P&=b_0+X_C-a_0.
 \end{aligned}
$$
Substitute the preceding target in the last equation.
The targets are interior, since $X_B,X_C$ are within one
of $a_0/2$ and $X_P$ is bounded at the roots. The substitution
also bounds its target throughout. As in §3a, the mark
$F>0$ is false on all roots at the starting end, and there
is no tie, including at clipped positions. At the indicated
visit $x_0$ all possible displacements of $B,C$ are at
most $f(u)+40\Delta$. Thus
$$
             Y_A-h\le2f(u)+80\Delta+\delta+o(1)
                      \le f(x_0)+81\Delta+o(1)
$$
by (9), since a strict excess would reverse the mark.
For the lower bound choose two other labels with no lower
exception and use $p=b+c-h+\delta$. This proves (11).
Bounded $x_0$ is already covered by central isolation.

## 5. The affine estimate

We show
$$
                      |f(x)-kx|\le8\lambda+o(1)
                  \quad (0\le x\le V),\qquad k=f(V)/V.       \tag{13}
$$
Here $x$ in the argument of $f$ denotes a rotated abscissa.
Take $0\le a\le b\le V$, $m=(a+b)/2$. We claim
$$
                    |f(a)+f(b)-2f(m)|\le8\lambda+o(1).       \tag{14}
$$
For bounded $b-a$ use (9). Otherwise take a subsequence
where $b-a\to\infty$. Choose two distinct active labels and use their prefixes to the first $V$.
Use the lower one for $A,B$ and the upper one for $C,P$.

Use $A,C$ between their first visits to $a$ and the first $m$,
taking the initial point instead if $a\le1$. For $B,P$
use the portions from the last $m-K$ before the first
$b-3K$ up to the latter. Hold $B$ at $m-K$ and move $P$
from $b-3K$ to $m-K$, then hold $P$ there and move $B$
to $b-3K$. For each such pair put
$$
        \ell=|P-B|,\qquad s=Y_B-Y_A,\qquad t_0=Y_P-Y_C .
$$
Count in $A,C$ the equations
$$
        X_A=X_B-\sqrt{\ell^2-s^2},\qquad
        X_C=X_P-\sqrt{\ell^2-t_0^2},                          \tag{15}
$$
marked by $t_0>s$. The vertical gap of $B,P$ is at least
$1-4\sigma$, whereas $|s|,|t_0|\le4\sigma$. The square roots
therefore lie between $|X_P-X_B|$ and $|X_P-X_B|+2H$.
One of $X_B,X_P$ equals $m-K$ and the other is between
$m-K$ and $b-3K$, so both targets are interior, lying between
$a+K-2H$ and $m-K$. At a tie the two translations from $A$
to $B$ and $C$ to $P$ coincide and have length $\ell$.
The parallelogram is a rhombus. Its area is at least
$$
                   (1-4\sigma)\sqrt{\ell^2-s^2}
                                  -4\sigma |X_P-X_B|,
$$
bounded below by a positive constant.

At the initial end $A,C$ have abscissas within bounded
distance of $a,m$, respectively. At the final end the roles
are exchanged. Use (11) for all four slots and (9) to
remove bounded abscissa shifts. The combined error is at most
$4\lambda+8\delta+o(1)$. The initial mark $t_0-s$
equals $f(a)+f(b)-2f(m)$ up to $8\lambda+o(1)$. At the
other end it equals the negative of that expression to the
same accuracy. The degree comparison gives (14).

The estimate is uniform by the sequential proof. Subtract
the affine function $kx$, using $f(0)=0$ and the definition
of $k$. Every point is the midpoint of an endpoint and
another point, so twice the supremum norm of the remainder
is at most that norm plus $8\lambda+o(1)$. This proves
(13). In particular on each active passage up through the
first $V$,
$$
            |Y-h-kX|\le10\lambda+o(1),\qquad |k|V\le2\sigma . \tag{16}
$$

## 6. Every label, on both sides

Let $h$ be any primary label. Consider a passage as in §2
meeting $x=0$. At each contact tending to that line in
abscissa its height is $h+o(1)$ by isolation. It suffices
to bound the whole passage separately on the two sides of
the line, using subpassages from it with either time direction.
In the rotated coordinates it stays within $11\sigma$ of
height $h$ for large indices.

### Right side

On a subpassage $A$ with $0\le x_A\le1.6R$ put
$a_0=\max(X_A,K)$, $b_0=a_0/2$. Use two distinct active labels
$b,c$ different from $h$. Use $B,C$ on their prefixes in (16), and $P$
on a central traversal at $p=q\pm\delta$ with $q=b+c-h$. Count
$$
 \begin{aligned}
 X_B&=b_0,\\
 X_C&=a_0-\sqrt{(a_0-b_0)^2+(Y_A-Y_B)^2-(Y_A-Y_C)^2},\\
 X_P&=b_0+X_C-a_0,
 \end{aligned}
$$
again substituting the preceding target in the last equation
and marking by $F>0$. The targets of $B,C$ are within one
of $a_0/2$, hence between their starting walls and $V$,
since $1.6dR/2<V-2$ on late curves. The target of $P$
is bounded. As in §3a a tie is impossible at any unclipped
position, and when $a_0=K$ bounded abscissas give
$F=p-q+o(1)$, including at the starting contact on $x=0$.

At any other root (16) gives
$$
                      F=(Y_A-h-kX_A)+p-q+E,
                       \qquad |E|\le20\lambda+o(1).
$$
Indeed $X_B+X_C=a_0+X_P$, where $X_P$ and $a_0-X_A$
are bounded and $k\to0$. Using the two choices of $p$ and
the starting comparison therefore gives
$$
                         |Y_A-h-kX_A|\le21\lambda+o(1).        \tag{17}
$$

### Left side

For $-.75R\le x_A\le0$ choose an active label $p$ for $P$
different from $h$. Choose a third primary label $b$. For $B,C$ take central traversals at $b$
and at $c=q\pm\delta$, where $q=h+p-b$.
Use the $P$ passage in (16). Prescribe
$$
 \begin{aligned}
 X_P&=K-X_A,\\
 X_B&=(K-W)/2,\qquad X_C=(K+W)/2,\\
 W&=\frac{(Y_A-Y_P)(Y_B-Y_C)}{2X_A-K}.
 \end{aligned}
$$
The first target is strictly interior since $.75dR+K+1<V$
for large indices. The other targets are at bounded abscissas
and we take sufficiently long fixed central passages. At a
tie $F=0$ the diagonals would have a common midpoint and
be perpendicular, with $|X_A-X_P|\ge K-2$ and $|Y_B-Y_C|$
bounded below by the separation of companions from primary
heights. At the starting contact we have $F=q-c+o(1)$.
At all roots we have
$$
                      F=(Y_A-h-kX_A)+q-c+E,
                       \qquad |E|\le10\lambda+o(1)
$$
by (16) and $kK=o(1)$. This proves (17) also on the left.

Finally take $t'=(t+k)/(1-tk)$. Then
$$
            (t'-t)R=\frac{d^2 kR}{1-tk},\qquad
                 y-t'x=\frac{d}{1-tk}(Y-kX).
$$
Since $V=.9(dR-1)$, (16) gives (3) on late curves. Since
$21\lambda<\sigma/100$, (17) gives (4), proving the extension.

## 7. The largest successful distance

At each index maximize the successful distance $R$ over both
sides and all $|t|\le L_i^{-1/2}$. It is at least $L_i$
by §2. A maximum exists by compactness of the parameter
circle, of the choices of oriented subintervals and of the
slope range. Non-strict walls can be used throughout, followed
by trimming. Reflect horizontally if necessary to have a
success on the right. Write $M_i$ for this maximum and
$t_i$ for its slope.

In fact $|t_i|L_i\le2\sigma+o(1)$. On one of the successful
traversals up to the first visit to $L_i$ the ordinate
cannot leave $|y-h|\le 10\sigma$, by continuity and the
central gap in $|x|\le L_i$. Thus it is $h+o(1)$ there.
Use (2) at the wall.

Apply the extension with $R=M_i$, obtaining $t_1$. Start
from a contact at $x=0$ tending to any given primary height
$h$. Follow the curve to its first exit from the rectangle
of §2 in the coordinates $x,y-t_i x$. Such a boundary
visit exists because there are contacts on $x=0$ at other
primary heights. Until then (4) holds and by (3)
$$
                   |y-t_i x-h|\le \sigma/100+1.6(3\sigma)
                                      <10\sigma .
$$
Thus the exit must be at $1.6M_i$ or $-.75M_i$. Keep this
whole passage and trim from the last zero abscissa to obtain
an available traversal with slope $t_1$.

Color the labels by their exit side. At least four labels have the
same side, giving a success. It cannot be on the right by maximality,
since $|t_1|=O(1/L_i)$ is admissible on late curves.
Apply the reflected extension at $R=.75M_i$ on the left
with input slope $t_1$. Call the resulting slope $t_2$.
One of the left traversals just obtained satisfies (4)
with both slopes. At the far end it gives
$$
                         |t_2-t_1|M_i\le 3\sigma/100 .
$$

Start again at the central contacts, now following to the
first boundary of
$$
             |x|\le1.2M_i,\qquad |y-t_1x-h|\le\sigma/2 .
$$
Every position of nonnegative abscissa up to then can be
reached from the most recent zero abscissa by a portion
staying on the right. It satisfies the hypotheses of the
first extension since $|t_1-t_i|M_i\le3\sigma$.
Every position on the left can likewise use the second
extension, since $1.2=1.6\cdot .75$. The central contacts
themselves are at height $h+o(1)$. We obtain everywhere
$$
                  |y-t_1x-h|\le \sigma/100+1.2(3\sigma/100)
                                        <\sigma/2.
$$
The only exit is therefore at a wall $|x|=1.2M_i$. Another
two-coloring gives a success at that distance with slope
$t_1$, a contradiction.

This proves the theorem. The constants $L,\epsilon,c_*$
are simultaneous existence constants obtained by compactness.
The transverse labels and the clearance $20\sigma$ are explicit.

## 8. Nested examples and a comb limit

Here is a construction of individual Jordan curves in this family.
It allows arbitrarily large ratios between neighboring reaches
and arbitrarily many returns. We describe one sequence. The
essential features can be varied independently.

Take $r=1$. At stage $n$ form the finite list consisting of all
primary heights and the companions (1), with repetitions removed.
To give the comb a branching set of levels, fix one companion
$q$ and add all the heights
$$
          q+\tfrac1{10}\sum_{j=1}^n e_j 4^{-j},\qquad e_j\in\{0,1\}.
$$
Use each distinct height only once. The added heights stay far
from every primary gap. Two addresses first differing at digit
$j$ give heights separated by at least $4^{-j}/15$.
Add four auxiliary heights larger than all these lists by at least
100, separated by 20 from one another. Keep these auxiliary
heights fixed in $n$. If necessary add another fixed height
below the lists to make the count even. Write the ordered heights
as $z_1<\cdots<z_{2m}$. All the lists fit inside one fixed
height interval, and $m\to\infty$.

Across $-n\le x\le n$ draw a strand at each $z_i$. For example take
$y=z_i+\delta_i x/n$ with the $\delta_i$ distinct and
$$
        |\delta_i|<\min\{1/n,\tfrac1{20}\min_j(z_{j+1}-z_j)\}.
$$
Keep the top strand flat initially, with $\delta_{2m}=0$.
The strands are disjoint, in order and generally not parallel.
Near the middle add this simple detour on the top strand.

Put its original height at zero for this description. Choose
$0<t_1<1/10$ and $0<t_{j+1}<t_j^2/100$. Define the continuous
graph $(x(y),y)$ for $0<y\le3t_1/2$ by traversing $[0,1]$
linearly on each $[t_j,3t_j/2]$, from zero to one for odd
$j$ and in reverse for even $j$. Use constant $x$ on the
intervening intervals. Use odd stages $n$. Truncate the graph
at $t_n$ and prepend the segment from $(0,0)$ to $(0,t_n)$.
Replace a short interval of the top strand about zero by the
outer boundary of a thin tube along this polygonal arc. More
explicitly put narrow rectangles along the edges and small
square neighborhoods at the internal vertices and the tip,
joining the sides at each turn. The initial rectangle starts
exactly on the axis. Use widths less than $1/n$, sufficiently
small to avoid any overlap of nonincident pieces. The
boundary except for the initial base is the required simple
detour, lying above the strand. Its limiting image includes
both the positive graph and the cluster segment $[0,1]$ at
height zero.

Join the right ends with the matching $i\leftrightarrow 2m+1-i$.
Join the first $2m-2$ left ends with the matching
$i\leftrightarrow 2m-1-i$ and the final two with one another.
On each side the matching intervals are nested or disjoint.
Use a different reach for each pair, strictly increasing outwards
under containment. For example the reaches can be separated by
more than twice the entire vertical span, with successive ratios
as large as desired. A right join goes out horizontally to its
reach, moves vertically between the two heights, and goes back
horizontally to its other end. Use the reflected construction
on the left. Small distinct slopes on the outward and inward
parts can replace the horizontal parts, keeping the changes in
height below one tenth of the minimum separation at that stage.
The strict order of the segments on every common horizontal
range of abscissas then gives the same disjointness.

The two matchings together give one cycle. Their composition
is translation by two modulo $2m$ in one of the two composition
orders. This visits all indices of one parity, and each matching
interchanges the parities. The resulting curve is therefore
Jordan. Within either first-digit cluster about $q$
there are ever more crossings whose returns on the right are
nested, with analogous nesting on the left. There is no
uniform bound on the number of joins between a fixed pair of
levels, on the number of overlapping abscissa ranges or on
the diameter divided by the inradius.

If desired make **every** joining turn oscillate at every
smaller scale. On its vertical connecting segment use a
horizontal perturbation
$$
 \rho_n \sum_{j\ge0}4^{-j}\operatorname{dist}(16^j t,\mathbb Z),
                     \qquad 0\le t\le1 ,
$$
with $t$ the normalized height and $\rho_n\downarrow0$
sufficiently small. This is a continuous graph in height
fixing both ends. A sufficiently small perturbation misses
all other strands and joins, since nonincident segments have
positive separation at the fixed stage. The adjacent segments
can be kept horizontal near the two ends. The graph has
no interval of monotonicity in horizontal position. On a
full mesh interval of length $16^{-j}$ the $j$th summand
rises by $4^{-j}/2$ to its midpoint and falls by the same
amount. All finer terms vanish at the three test points.
The coarser terms together have slope bound
$\sum_{k<j}4^k<4^j/3$, hence their change on either half is
less than a third of this rise. Such intervals occur in every
open parameter interval. In particular a subarc between
two equal horizontal positions always admits smaller such
subarcs strictly inside it. There need be no innermost
return for these turns. One can also give each joining arc
finitely many additional thin branches by replacing disjoint
short segments with polygonal hairpins inside disjoint
small disks. At each new branch use two smaller disks on
its outward side and repeat for any prescribed finite depth.
All these choices are made outside the central window.

The inradius stays bounded above by a fixed constant, since
the entire curve stays in a fixed band of heights. It is
bounded below as well. In a vertical section at $x=5$ the
top pair of auxiliary strands enclose the first interior
interval from above. For large $n$ a fixed disk of radius
one centered midway between their nominal heights at $x=5$
lies inside, by the straight crossings and separation there.
The modifications of the top strand miss this disk. In
particular the quantitative conclusion at $r=1$ implies
one uniform weak rhombic bound for all sufficiently late
stages, with all the allowed remote modifications.

On every fixed window the limiting set now includes the
whole flat primary lines, and the full horizontal lines
at the Cantor set of heights above $q$. At the latter levels
the limit is locally a product of a horizontal interval
and a totally disconnected set of heights. On the top strand the compact graph pieces
converge to the full positive-height oscillation together
with its horizontal cluster interval. The limit is not
locally connected there. At an interior point of that
interval, take a small box avoiding the ends of the
cluster interval and the other added segments. There are
heights tending to zero where the graph misses the box
and intermediate heights at which it enters it. The
connected component in the box through the axis point
must therefore be horizontal and cannot contain a relative
neighborhood. This also gives a compact example of the
local obstruction within the unbounded sequence.

In fact the top limiting graph together with its **entire
horizontal baseline** contains no nondegenerate rhombus.
To check this, return to the coordinates at that baseline.
The positive-height fibers are singletons. For a rhombus
order the four heights increasingly, with opposite pairs
$1,4$ and $2,3$. A tie at zero would require an upper tie
as well, or all heights zero. Hence the four heights are
distinct. Put
$$
   d=y_2-y_1=y_4-y_3,\quad h=y_3-y_1,\quad
   u=x_2-x_1=x_4-x_3,\quad v=x_3-x_1 .
$$
Equality of sides gives $u^2-v^2=h^2-d^2>0$, so the step
$x_3-x_2=v-u$ has sign opposite to $u$. Since $y_3>y_4/2$,
the last step meets just one moving interval in positive
length, say the $j$th. Then $y_4\ge t_j$ and
$d\ge t_j|u|/2$. The preceding reversal requires
$y_2\le3t_{j+1}/2$, even when $y_1=0$. It follows that
$d\le3t_j^2/200$ but $h>t_j/2$, forcing $|u|>t_j/3$
by the side identity, a contradiction.

The corridors used in the theorem prescribe neither the
contacts outside them nor a simple circuit in a fixed
bounded region. In this construction all the joins leave
each bounded window. The elementary examples illustrate
why a bounded-diameter reduction, a uniform count on transverse
visits or an assumption of local connectedness throughout
the limiting picture would lose members of the family.

## 9. Three interleaved perfect combs

Here is a different family. In particular no companions at
prescribed sums of heights are required. A perfect set below
means a nonempty compact set without isolated points.

**Theorem.** Let $H_1,H_2,H_3\subset\mathbb R$ be perfect sets
with pairwise distance at least one, satisfying
$$
           (H_j-H_j)\cap(H_k-H_k)=\{0\}\qquad (j\ne k).          \tag{18}
$$
There are $L<\infty$, $\epsilon,c>0$ depending only on these
sets such that in units of any scale $r$ the following test
implies $M(\Gamma)\ge c r^2$.

* For every height $p$ in any of the three sets there is a
  traversal of $[-L,L]$ within $\epsilon$ of height $p$.
* For each $H_j$, at $|x|\le L$ no point of the curve has
  vertical coordinate at distance strictly greater than
  $\epsilon$ and at most $20\sigma$ from $H_j$.

In particular for each fixed $C$ this gives a uniform weak
rhombic bound when $R_{\rm in}\le Cr$. No count or ordering
is assumed for passages, turns, or repeated visits inside
the three bundles. The test concerns individual curves.
It suffices to have a finite sufficiently fine net of the
indicated heights with correspondingly smaller traversal errors.

For example let
$$
             F=\left\{\sum_{n\ge1}e_n16^{-n}:
                                    e_n\in\{0,1\}\right\}.
$$
Take $H_1=F$, $H_2=3+2F$, $H_3=6+4F$. Every positive
difference has size between $14/15$ and $16/15$ times
$a16^{-n}$, where $n$ is the first different digit and
$a=1,2,4$ in the three bundles. These ranges are disjoint
for different choices of $a$, proving (18). The constructions
of §8 work with just the three sets of finite digit strings
of length $n$ as the list of prescribed levels. The separation
between descendants splitting at depth $j$ is now at least
$14\cdot16^{-j}/15$ in the model. Take traversal errors
smaller than one twentieth of the minimum separation as in
§8. The auxiliary heights and the oscillating top strand
can again be retained. Thus the repeated branching alone
can provide the transverse data for this theorem.

### 9a. The setup

Suppose a collapse passed the test with the window widths
tending to infinity and the errors tending to zero, in
normalized units. Every $p\in H_j$ supplies actual traversals
at height $p+o(1)$ on every fixed horizontal interval. In the
window all positions sufficiently near the $j$th bundle have
ordinates approaching $H_j$. We use the following elementary
consequences.

1. Each $H_j$ has empty interior by (18). Otherwise its
   difference set contains a neighborhood of zero, whereas
   either other set has nonzero differences arbitrarily
   close to zero. In particular a connected interval lying
   in shrinking neighborhoods of $H_j$ has length tending
   to zero.
2. Each $H_j$ contains three distinct nominal heights within
   an interval of length $\lambda$, each approached in $H_j$
   from both sides. Indeed the one-sided points lie among
   the countably many ends of complementary intervals, and
   any relatively open piece of a perfect subset of the real
   line is uncountable, by successive binary subdivision
   into separated smaller pieces.
3. Choose the nine nominal heights this way. Initially there
   are crossings of $[-L_i,L_i]$ at all nine nominal heights
   to $o(1)$, with $L_i\to\infty$ chosen sufficiently slowly.
   In this window any subpath in $|y-h|\le12\sigma$ for one
   nominal height $h$ has vertical oscillation $o(1)$,
   by item 1 and the second condition of the test.

We use $R\ge L_i/2$, $t\to0$ and the rotated coordinates of
§2. Every bounded-$X$ contact with $|Y-h|\le12\sigma$
has all limiting heights in the bundle of $h$. Again any
fixed central traversal height can be used in these coordinates.
For clarity, a **central contact** in a sequential argument
is one with bounded abscissa, even if the bound is a very
large fixed number.

### 9b. No change of height on a central return

This is the additional ingredient replacing the primary gaps.
Suppose we have a rightward traversal of (2) for a label in
bundle $k$. Call this the comparison traversal. Take an
actual passage $A$ with both ends central, staying within
$|y-tx-h|\le10\sigma$ for a label $h$ in a different
bundle $j$. Suppose it stays on either one of the sides
$$
                          [0,1.6R],\qquad [-.75R,0]
$$
in abscissa. Then its endpoint heights differ by $o(1)$.
The assertion holds uniformly for each fixed central bound.
We prove it first on the right.

Suppose the limiting endpoint heights are different. Both
lie in $H_j$. Bound the absolute endpoint abscissas by $D$.
Take a fixed $d_0>D+5$. On the comparison traversal trim
from the last $x=d_0$ before the first $.9R$ to that first
visit. The initial height tends, on a subsequence, to some
$k_0\in H_k$. In rotated coordinates the trimmed portion
has $X\ge d_0-o(1)$. Choose $p\in H_k$ with
$$
                     0<|p-k_0|<\text{endpoint height gap}.
$$
Only perfection is needed. Orient $A$ so its limiting
initial and terminal heights $a,b$ satisfy
$$
                      k_0-p\ \text{strictly between }0
                                       \text{ and } b-a.     \tag{19}
$$

The maximum $U$ of $X$ on $A$ tends to infinity. Otherwise
item 1 would give equal endpoint heights. Take $B$ on the
prefix of this same passage from its start to its first
maximum. Use the trimmed comparison traversal for $C$.
Append **incoming** traversals at their starts, at height
$a$ for $B$ and $k_0$ for $C$. More precisely, for a fixed
large $K$ with $K>1000(1+D+d_0+\max_j\max |H_j|)^2$ use
genuine central traversals from $X=-K-5$ to the limiting
initial abscissas, joining their ends to the indicated starts
with straight bridges of lengths tending to zero. Extract
the limiting abscissas first. Write $\max|H_j|$ here for
the maximum absolute value of an element.

Move $A$ over its whole passage. On the two extended
passages and a central passage $P$ at height $p+o(1)$
impose
$$
 \begin{aligned}
 X_B&=X_A/2-K,\\
 X_C&=X_A-\sqrt{(X_A-X_B)^2+(Y_A-Y_B)^2-(Y_A-Y_C)^2},\\
 X_P&=X_B+X_C-X_A.
 \end{aligned}                                               \tag{20}
$$
In each target substitute all preceding abscissa targets,
retaining the actual ordinates. The radical is positive,
the $C$ target is within one of the $B$ target, and
$|X_P+2K|<1$ at roots and for the substituted target.
All targets are interior. Indeed the $B$ target is at most
$U/2-K$, and the $C$ target is at most $.8dR-K+2$
where $d=\sqrt{1+t^2}$ as in §2. Use a sufficiently
long fixed traversal for $P$.

At both ends of $A$ the other two targets are strictly
negative, below the abscissas of any point of the original
parts of $B,C$ and of their bridges. Thus for the usual
mark $F$ the limiting values are $p-k_0$ and
$b-a+p-k_0$, with opposite signs by (19). A tie away
from both bridges gives a genuine rhombus of area bounded
below as in (5). We check the bridges separately.

If $C$ is on its bridge, $Y_C\to k_0$. If $B$ is on its
bridge, $X_B\le D+o(1)$, and $X_C<X_B+1<d_0-1$ forces
$C$ onto its genuine incoming passage, again with
$Y_C\to k_0$. In either case **all** abscissas are bounded
by (20). Both limiting ordinates of $A,B$ belong to $H_j$,
including the possible incoming or bridge positions. A
tie along a subsequence would therefore give
$$
                         k_0-p\in H_j-H_j ,
$$
contrary to (18). The different starting walls of the two
passages were chosen to ensure this use of the same $k_0$
at either bridge. The marked degree contradiction proves
the assertion on the right.

In particular every bounded-abscissa visit on a rightward
traversal has its starting height up to $o(1)$ if a second
bundle also supplies a rightward traversal. In our use we
always have that additional traversal.

For a passage on the left we assume this last conclusion
on the comparison traversal. Let $k_0\in H_k$ now be its
limiting starting height. In the left-side test of §6 use
it for $P$ and use genuine central passages at heights
$a\in H_j$, $p\in H_k$ for $B,C$ respectively. Here $a,b$
are the initial and terminal limiting heights of $A$,
after choosing the orientation so that $p-k_0$ lies
strictly between zero and $b-a$. Such a $p$ exists if
the heights are different. At the two central ends $P$
has ordinate $k_0+o(1)$ at every root, by the right-side
conclusion. The marks tend to $k_0-p$ and $b-a+k_0-p$.
No bridges are needed and the two central slots have
vertical separation bounded below. The same degree test
gives the contradiction on the left.

### 9c. Keeping track of the starting heights

Here a label $h$ is available on the right as in (2) with
the extra requirement that the initial height at $x=0$
lie in a prescribed closed interval $J_i(h)$ about $h$.
Use the same rule on the left. Success means two available
labels in each of at least two bundles, all on the same
side with the same $R,t$. In any two-coloring of the labels
there is a successful selection in one color, by taking
the majority first within each triple and then among the
three bundles.

We can take $J_i(h)$ shrinking to $h$ sufficiently slowly
so that the following two facts hold.

* There is an initial success to $L_i$ with slope zero on
  either side. For each $h$ we also have a specified central
  contact at $x=0$ with height in $J_i(h)$.
* Whenever there is a rightward success and
  $R\ge L_i/2,\ |t|\le L_i^{-1/2}$, consider any passage
  in the two-sided region of the extension of §2 for label
  $h$, starting at $x=0$ in $J_i(h)$. Then every visit
  of the passage to $x=0$ has height in $J_i(h)$.
  The same holds after reflection.

Indeed first take fixed small closed intervals $J(h)$ with
$h$ interior, endpoints outside its bundle, lying within
$\sigma/10$ of $h$. Such intervals exist by §9a. The first
fact holds eventually by the initial traversals. For the
second take any successful selection, ignoring all starting
restrictions for the moment. It has a comparison traversal
from another bundle for any $h$, and the same is true of
each comparison traversal itself. By §9b the two ends of
every excursion from $x=0$ back to it on either side have
heights differing by $o(1)$, uniformly. On $x=0$ a fixed
open neighborhood of either endpoint of $J(h)$ is missing
in the indicated strip on late curves, by the test. Thus
an excursion cannot change membership. This is enough even
for infinitely many excursions. On the compact parameter
set of visits to $x=0$, membership and nonmembership would
be disjoint closed sets. A first nonmember and the last
member before it would be joined by precisely one such
excursion. This proves the two facts for each fixed choice
on all sufficiently late curves. Taking a sequence of
such interval choices shrinking to the labels and delaying
each change of choice gives the two facts simultaneously.
No rate for the return estimate has been used.

### 9d. Common records in different bundles

We prove the extension of §2 for this definition of success,
with the input slope $t=O(1/L_i)$ as there. In the conclusion
we require the given passage to start at $x=0$ with height
in $J_i(h)$. We will use it in either time direction.

Keep rightward traversals giving the success, and cut them
as in §2 at $S=dR-1$. They start at the nominal heights up
to $o(1)$ and, by §9b, so do all their central visits.
Statements about the records below remain true on shortening
all the passages at a common first wall $S'\le S$ tending
to infinity. We may also include another passage up to
that first wall, from a central starting contact at $x=0$
of height in $J_i(h)$, with $x\ge0$ and
$|y-tx-h|\le10\sigma$ up to that wall. The same central
conclusion holds for this passage by §9b.

For any two such passages from different bundles, with
labels $h,l$, use (5)–(8) of §3 with $A$ on the first
and $B,C$ on the two themselves, in either order. The
threshold $q$ there is $l$. The contact slots are independent
even if two use the same passage. The vertical separation
in the side test is bounded below because $B,C$ use
different bundles. The lower clipping uses only central
visits, already controlled. The choices of $p$ can now
approach $l$ from either side, by the choice of the nominal
labels. Thus (6) holds with right side $o(1)$, by testing
any violation of fixed margin using a sufficiently close
fixed $p$. In (7) telescope with $b,c$ alternately $h,l$
and $l,h$, exactly as before, with no fixed error. Hence
the first-window diameters tend to zero.

Apply the same test at first records, with the two roles
for $A$. For every $u\to\infty$ up to the available wall,
$$
 \begin{aligned}
 f_h(u)&=f_h(u/2)+f_l(u/2)+o(1),\\
 f_l(u)&=f_h(u/2)+f_l(u/2)+o(1).
 \end{aligned}
$$
So the two first functions agree. Two labels in the same
bundle can be compared through a third in another bundle.
This includes duplicate labels carried by different passages.
Thus (9) holds with only $o(1)$ errors, using a common
function $f$ from one fixed active traversal on $[0,S]$.
At any shortened wall we use its restriction, since the
first visits have not changed.

Likewise the proof of (10) with the same choices for $B,C$
has only $o(1)$ error. At the terminal walls the initial
sign is strict using any fixed $p$ strictly to either side
of $l$, by the first-record formulas. For the common
last-window displacement take $A$ on either passage and
keep $B,C$ fixed on the original two. The common last-window
assertion follows as in §3c, with $o(1)$ errors, again using
a third passage to compare labels in the same bundle.

### 9e. Comparing to two close levels in another bundle

Here we give a different intermediate-visit argument.
On any of the passages of §9d up to the first wall $S'$
write $W=S'$. We claim
$$
                           |Y-h-f(X)|\le2\lambda+o(1).         \tag{21}
$$
Take a visit of this passage, denoted by $A$, to $X=u$, with
$u,W-u\to\infty$. The cases of bounded $u$ or $W-u$
are covered by the central or first-window assertion.
Use $B$ on the same passage and $P,C$ on two active ones
in a different bundle, with distinct nominal heights
$l_1,l_2$ differing by at most $\lambda$. We will use
both assignments of these last two labels.

If $u\ge W/2$ put $\xi=X,v=u$ and use as references for
$B,C,P$ the respective prefixes up to the first $u+5K$.
Otherwise put $\xi=W-X,v=W-u$ and take as references
the portions from the last $u-5K$ before the first $W$ up
to that first $W$. Here $K$ is as in §2, chosen for all the
bounded heights in this proof. In either frame the reference
walls in $\xi$ are a value at most one and $v+5K$.

Move $A$ over the entire prefix to the first $W$. With
$\alpha=\max(\xi_A,2K)$ put
$$
  D'=K+2\max(0,\alpha-v-2K),\qquad
  k_0=(Y_P-Y_A)(Y_C-Y_B)>0.
$$
Count in the three references with the usual mark $F>0$ and
targets
$$
 \xi_P=\alpha-D',\quad
 \xi_B=\alpha-D'/2-k_0/(2D'),\quad
 \xi_C=\alpha-D'/2+k_0/(2D').
$$
The two vertical factors have the same sign and are bounded
away from zero by the bundle separation. At an unclipped
tie the diagonals have a common midpoint and are perpendicular.
All three targets are interior. For $\alpha\le v+2K$
use $\alpha\ge2K$ and $0<k_0/(2D')<1$. For larger
$\alpha$ the midpoint is $v+3K/2$ and
$\xi_P=2v+3K-\alpha\ge3K-1$, since $\alpha\le W+1\le2v+1$.

At clipped positions, including one end of the moving
passage, the four $\xi$ coordinates at roots are bounded.
Their displacements therefore agree to $o(1)$ by central
control in the first frame and by the first-window assertion
at $W$ in the second. Hence $F=h_P-h_C+o(1)$ with strict
sign and no artificial tie. At any visit of $A$ to $u$ the
three reference roots are within fixed distance of $u$ in
$X$. Their displacements agree with a common value $g(u)$
to $o(1)$, by the first-window assertion in the first frame
and the last-window assertion in the second. The mark is
then given by
$$
                         F=(Y_A-h)-g(u)+h_P-h_C+o(1).
$$
Either deviation beyond $\lambda$ by a fixed positive margin
would reverse the starting sign for one of the two assignments.
Thus every displacement, including the first one, is within
$\lambda+o(1)$ of $g(u)$. This proves (21).

### 9f. Closing the extension

Use §5 on two active passages from different bundles, with
$V=S$ and (21) in place of (11). All errors in (9) are
now $o(1)$. This gives (13) and (16), with $k=f(S)/S$.
The affine estimate in (16) also holds on each additional
passage in §9d, up to its shortened first wall, by (21)
and (13) for the same $f$.

For a positive-side portion of the passage in the extension,
starting from $x=0$, let $U$ be its largest rotated abscissa.
All starting heights are in $J_i(h)$ by §9c. If $U$ stays
bounded the required estimate follows by central control.
Otherwise take $S'=\min(U,S)$ and use the prefix to the
first $S'$ as the additional passage of §9d. In the
right-side test of §6 use this **same prefix** for $B$.
Use one active passage of another bundle for $C$, of
nominal height $l$. The $B$ targets are interior since
$U\le1.6dR+o(1)$ and $U/2+1<S'$ for late indices.
For $P$ take central passages at heights approaching $l$
from either side, always fixed before the limit. The initial
marks have strict signs by §9b, and there are no clipped
ties for the same reason. The rest of the argument in §6
is unchanged, giving (17) over the whole portion including
all visits after the first maximum.

For a negative-side portion take $P$ on an active passage
at height $l$ in another bundle, $B$ on a central traversal
at $h$ and $C$ on central traversals with heights approaching
$l$ from either side. Again (17) follows as in §6. Combining
the two estimates gives (3)–(4) for the corrected slope by
the same rotation calculation. Here and throughout this
argument, (3)–(4) refer to the numbered displays of §2.

Now maximize the successful distance as in §7, using the
closed intervals $J_i(h)$ in the definition of availability.
The condition at the initial endpoint is closed, so the
maximum still exists. Use §9a item 3 in the slope bound.
The first exits with corrected slope $t_1$ are at the
same two walls as in §7. The last zero abscissa before
each exit is still at a height in $J_i(h)$ by §9c. The
majority rule gives the left success at $.75M_i$ and
the second extension and slope comparison of §7 apply.

In the final symmetric window of §7 each excursion on
either side again preserves membership in $J_i(h)$.
Indeed the right portions satisfy the input strip condition
for the first extension and the left portions for the second.
Use §9c on an excursion whose initial height belongs to
$J_i(h)$, and the same closed-set argument on the visits
to zero as in §9c. Thus the final exits give a success at
$1.2M_i$, exactly as before. This proves the second theorem.

## 10. A packing bound in a strip

Here is a version with no prescribed transverse arithmetic,
clearance or limit sets. It gives a weak rhombic bound on
families containing even a small positive power of the
number of available strands. We now also use Theorems 1
and 4 of [the limits note](../compact/limits.md).

Fix $B,\gamma>0$. Use a strip $|x|<W$ and scales
$0<r\le R_0\le W/\gamma$. Require that **each** component
of the curve in the open strip join its two walls. Call
such a component a strand. Require
$$
                   |y-y'|\le Br\qquad (x=x')                  \tag{22}
$$
on each strand. There may be backtracking, and all
connections outside the strip are unrestricted. Choose
$N$ strands with specified heights $z_\nu$ at $x=0$,
mutually at least $r$ apart and lying in an interval of
length $R_0$. On each chosen strand require
$$
                   |y-y'|\le B(|x-x'|+r) .                    \tag{23}
$$
No lower bound on the subsequent separation of any two
strands is required.

**Theorem.** For every $\alpha>0$ there exist $c>0$ and
$C<\infty$ depending only on $B,\gamma,\alpha$ such that
$$
              M(\Gamma)\ge c r^2
                 \qquad\text{or}\qquad
              N\le C(R_0/r)^\alpha .                         \tag{24}
$$
For example given $a,\theta,D>0$, take $\alpha=\theta/2$.
The family with $N\ge a(R_0/r)^\theta$, $R_0/r$ sufficiently
large and inradius at most $Dr$ has a uniform weak rhombic
bound. We make no restriction on the ratio of diameter to
$R_0$.

### 10a. Choosing an intermediate scale

Suppose $M/r^2\to0$ and $N/(R_0/r)^\alpha\to\infty$.
Then $R_0/r\to\infty$. Choose $n\to\infty$ sufficiently
slowly and maximize
$$
       \#\{\nu:z_\nu\in I\}/(|I|/r)^\alpha
                  \quad\text{over}\quad r\le |I|\le R_0/n
$$
for closed intervals $I$. This maximum tends to infinity
by subdivision into $n$ intervals. Write $s=|I|$ for
a maximizing length. Then $s/r\to\infty$ by separation,
and $s/R_0\to0$. Translate vertically and rescale by $s$
so that the maximizing interval becomes $[0,1]$. We still
have collapse, the new strip width tends to infinity, and
the additive tolerances in (22) and (23) tend to zero.

Take a weak limit of the empirical probability measures
of the selected heights in the maximizing interval. For
each open interval of length $0<b<1$ its mass is at most
$b^\alpha$, by maximality at length $bs$ before rescaling.
The support $H$ is therefore perfect. For each point of
a countable dense subset of $H$ take approximating selected
strands, on one common sequence.

### 10b. Recovering parallel lines even after mergers

Take the countable subset to consist of points approached
from both sides in $H$, as in §9a. By (23), after extraction
the chosen strands converge on bounded $x$ intervals to
graphs on the whole real line of $B$-Lipschitz functions
through the indicated heights. Indeed take limits at rational
abscissas, and then (23) gives convergence for **every**
visit, uniformly on compact intervals. Each graph on a
compact interval is thus approached by actual passages
trimmed between its two walls. The graphs are ordered as
at zero, with equalities allowed. A strict reversal between
two fixed abscissas would force an intersection by the
connected matching in §2 on two such traversals.

**A pair cannot agree on both sides of zero.** Otherwise
take a maximal interval about zero on which the graphs
are distinct. Both ends are finite, with the vertical
gap zero there. Choose $h>0$ small and $a<0<b$ with
$b-a>h$ such that the gap equals $h$ at $a,b$ and
exceeds $h$ between them. Use the component of the
superlevel set about zero. On the two approximating
traversals over $[a,b]$ there is a compact connected
set of pairs on a common vertical joining the two end
pairs. Each pair is of the form $A,A+w e_y$ with the
lower point written first. The sets of all lower and of
all upper points stay a positive distance apart by
compactness of the disjoint graph restrictions.

Join the end pairs by fine chains in the connected set,
interpolating linearly to form a continuous path of such
pairs. The widths converge uniformly to the gap at the
corresponding abscissas as the indices grow and the
mesh tends to zero. Fix $h'>h$ sufficiently close to
$h$ that the gap is strictly greater than $h'$ on
$[a+\epsilon,b-\epsilon]$ with $b-a-2\epsilon>h'$.
For all late indices and all sufficiently fine meshes,
trim a path of pairs from a last width $h'$ near the
left end to the next width $h'$ near the right end,
with widths greater than $h'$ between. Indeed a traversal
of the indicated inner interval separates these low
widths. Write $A(t),w(t)$ on this trimmed path, $0\le t\le1$.

On $0\le u\le v\le1$ set
$$
       F=w(u)-w(v),\qquad G=|A(u)-A(v)|^2-w(u)^2.
$$
On the open edges $u=0,v=1$ the signs of $F$ are negative
and positive respectively. On the diagonal $G<0$, while
at $(0,1)$ we have $G>0$. Thus the map has degree one
modulo two, by interpolation to the affine map with
values $(-1,-1),(0,1),(1,-1)$ at $(0,0),(0,1),(1,1)$.
A zero gives two parallel equal segments whose initial
points are also separated by their common length. Let
the mesh tend to zero at the fixed index. We obtain two
actual pairs forming a rhombus. Its two diagonals are
bounded below by the separation of the lower and upper
graph restrictions up to $o(1)$, contrary to collapse.

**Straight rays.** If a pair agrees anywhere at $x>0$,
all the intermediate graphs agree there too. In the open
interval of initial heights of that pair choose a perfect
subcluster of $H$ and retain the countable dense family
there. This is possible by the two-sided choice of the
end heights. These graphs are now pairwise disjoint on
$x\le0$. If no pair agrees at $x>0$, they are already
disjoint on $x\ge0$. After reflection use $x\ge0$ in
either case.

Take distinct retained heights converging to any point
of the subcluster, with graphs converging on bounded
intervals. Theorem 1 of the limits note on each $[0,k]$
shows the limiting graph on $x\ge0$ is a straight ray.
It is approached on each fixed interval by actual passages
on a common sequence, by diagonal selection.

**Only finitely many slopes.** Otherwise we can choose
three of these genuine rays and rotate and if necessary
reflect them so they point to the right, with the first
on the horizontal axis and the other two of slopes
$0<t_2<t_3$ satisfying $1/t_2-1/t_3>1$. Indeed take an
accumulation direction, choose the third at a small
positive angular distance on a side of accumulation,
and the first two arbitrarily close to the accumulation
direction on that side.

At a large height $v$ the other two rays have abscissas
$p,q$ respectively with $u=p-q>v$. Set
$$
 C=(q,v),\quad P=(p,v),\quad
 A=(q+\sqrt{u^2-v^2},0),\quad B=A+(u,0).
$$
These are interior positions on the rays. They give a
transverse rhombus with $C$ held fixed. In fact the two
equations $B-A=P-C$ fix the height of $P$ and the horizontal
difference of $B,A$. The remaining equation
$|C-A|^2=|B-A|^2$ has nonzero derivative in the common
horizontal translation. Hence the local degree is odd.
This transfers to the approximating passages. Take a
small parameter box about the three moving positions,
use abscissas on the first ray and height on the second,
and trim actual passages across its coordinate intervals.
On the projected rays the product of these scalar
parameters has degree one modulo two at the center by
bracketing. On the boundary the three equations stay
away from zero, so interpolation to actual positions,
including an actual position tending to $C$, preserves
the degree. The area stays positive, a contradiction.

Consequently there is a perfect set $H_0$ of initial
heights carrying rays of one common slope $m_0$.
Indeed choose one ray at each height. The slopes are
nondecreasing by order on the whole half-line, so some
one slope occurs throughout a relatively open piece.
Take a perfect subset there.

Move the origin along $(1,m_0)$ to abscissas tending
to infinity sufficiently slowly that all these rays are
now available as genuine full lines on bounded intervals.
Formally use increasingly fine finite nets in $H_0$
and the actual approximations on $[0,2k]$ before moving
to $k$, increasing $k$ only when the net errors are
small and the original gate extends past $2k$. Keep
both gate walls, now possibly at different distances
tending to infinity.

Put $D_0=\sqrt{1+m_0^2}$ and use orthonormal coordinates
$$
       Y_0=(y-m_0 x)/D_0,\qquad X_0=\rho+m_0Y_0,\qquad
       \rho=D_0 x .
$$
Write $W_i'\to\infty$ for the smaller distance to a gate
wall in $\rho$. We have actual traversals at every height
in $H_0/D_0$, to $o(1)$ in $Y_0$, on every fixed interval
of $X_0$ or of $\rho$. Write $h_-<h_+$ for the extremes
of this perfect set.

### 10c. Horizontal rigidity in the central band

Any sequence of bounded passages with a contact tending
to height strictly between $h_-,h_+$ has $Y_0$ oscillation
tending to zero. Here bounded refers to the entire image,
uniformly along the sequence.

First, a bounded passage cannot cross either extreme line
by a fixed margin. In a sufficiently large fixed rectangle
use approximating horizontal traversals spanning well
beyond it. Any passage crossing by a fixed margin meets
the corresponding traversal, by planar separation. Since
they are subarcs of one Jordan curve and the traversal
endpoints are outside the rectangle, the bounded passage
is then contained in the traversal, which is impossible.
In particular, starting at an inner contact one can
continue until reaching arbitrarily large fixed $|X_0|$,
remaining within $h_- -1\le Y_0\le h_++1$. The first exit
of this rectangle cannot be through a horizontal side,
and an exit exists since the curve contains the extended
traversals.

Suppose the proposed rigidity fails. Take two contacts
on a bounded passage with heights differing by at least
$\tau>0$. Choose two available horizontal heights with
difference $0<q<\tau/4$. Continue the passage as above
to a sufficiently large fixed horizontal distance. At
first exits through successively larger $|X_0|$ walls
spaced by a large fixed $K$, choose two with heights
differing by less than $q/2$, using sufficiently many
walls. Start the walls at least $K$ beyond the initial
passage, with $K>1000(2+|h_-|+|h_+|)^2$.

Hold $B$ at the later exit. Move $A$ from the earlier
exit backwards to one of the two original contacts whose
height is at distance at least $\tau/2$ from that of $B$.
Throughout, horizontal separation is at least $K$. Use
(5) in the $X_0,Y_0$ frame, reflecting if needed so $A$
is to the right, without clipping. Put $C,P$ on sufficiently
long fixed traversals of the two chosen heights, ordered
so the limiting difference $Y_C-Y_P$ has the sign of the
final $Y_A-Y_B$. The targets are interior since all
abscissas under consideration are bounded. The mark
$Y_A-Y_B-(Y_C-Y_P)$ has opposite signs at the two ends,
and a tie gives a true rhombus with diagonals bounded
below by $K$ and $q/2$. This proves the rigidity.

### 10d. Which heights can be visited

Call a visit central if both $\rho$ and $Y_0$ stay bounded.
On any strand with a central visit tending to an inner
height, **all** its central visits have that height up
to $o(1)$. For any fixed interval of $\rho$ containing
the abscissas in question, trim a traversal of the strand
between its walls. At the same $\rho$ it agrees with
the given inner visit to $o(1)$ in height by (22).
Starting there it cannot leave the enlarged vertical
range of §10c before reaching the end of the traversal
in either direction, by the same separation argument,
since $X_0$ is bounded up to any such exit. Thus the
traversal is bounded. Apply §10c and again (22) at
equal $\rho$. This proof works even if the passage
between the original visits leaves every compact set.

Choose a closed inner interval $J\subset(h_-,h_+)$ with
uncountably many of the available heights in its interior.
Take the compact limit $F\subset J$ of all heights on
$\rho=0$ lying in $J$, extracting once. It includes
$(H_0/D_0)\cap\operatorname{int}J$. Every height in $F$
is available on arbitrary fixed intervals, by the
strand assertion, trimming as above. Therefore $F$ has
empty interior by Theorem 4 of the limits note.

There is a further consequence of requiring actual
strands across the gate. On any passage lying in
$\rho\ge0$ between two central positions, every central
position is on one of the two endpoint strands. Otherwise
an entire component in the gate would occur between
them and reach the opposite side. On a traversal from
zero to the first $\rho=R>0$ staying in $\rho\ge0$, all
central visits belong to the starting strand. Indeed if
the target is inside the gate the whole traversal does.
Otherwise an additional central visit would again require
a complete intervening strand. The same facts hold on
the left.

### 10e. Central returns with arbitrary extra levels

Choose three triples of distinct nominal heights from
$\operatorname{int}J$ as in §9a. Use three separated
subintervals containing uncountably many heights of
$H_0/D_0$, and if necessary an additional fixed dilation
so their mutual separations and distances from the ends
of $J$ exceed one. Within each choose three heights in
an interval of length $\lambda$, approached from both
sides in $F$. This is possible by the countability of
the one-sided points. Choose $L_i\to\infty$ sufficiently
slowly, $L_i<W_i'$, so we have traversals in $\rho$
across $[-L_i,L_i]$ at these heights to $o(1)$ and so
that on every strand meeting $\rho=0$ within $12\sigma$
of a nominal height, all heights over $|\rho|\le L_i$
agree with this starting height to $o(1)$. This follows
by §10d first for each fixed window.

Use the definitions of availability and success in §9c,
with $\rho,Y_0$ replacing $x,y$ in (2). For $t\to0$
the corresponding orthonormal frame is
$$
  d=\sqrt{(1+t m_0)^2+t^2},\quad e=m_0+t(1+m_0^2),
  \qquad Y=(Y_0-t\rho)/d,\qquad X=d\rho+eY .
$$
For uniformly bounded $Y$ we have $|X-d\rho|\le C_0$
for a fixed $C_0\ge2$, and at bounded abscissas the
heights agree with $Y_0$ to $o(1)$. The available central
traversals may thus also be used in $X,Y$. Reflection
of $\rho$ and $X_0$ simply changes $m_0$ to $-m_0$.

We need shrinking intervals $J_i(h)$ as in §9c, with the
two properties stated there. Unlike §9, the extra levels
of $F$ may include isolated points. For a fixed $\eta>0$
group points of $F$ by chains in $F$ with steps of size
at most $\eta$. Distinct groups are separated by more
than $\eta$, and there are only finitely many groups,
each compact. Their diameters tend uniformly to zero
with $\eta$, since otherwise a limiting interval of
positive length would lie in $F$. For sufficiently small
$\eta$ choose closed intervals $J_\eta(h)$ isolating
the groups of the nominal heights $h$, with endpoints
outside $F$, containing $h$ in their interiors and
contained within $\sigma/10$ of $h$. Each point in any
of these groups has a different neighbor in $F$ within
distance $\eta$, since the group contains the nonisolated
point $h$.

For this fixed mesh consider a right success with the
given intervals, $R\ge L_i/2$ and $|t|\le L_i^{-1/2}$.
Consider an excursion from $\rho=0$ back to it in the
two-sided region of the extension for any nominal label
$h$. Suppose its two ends differ in membership in
$J_\eta(h)$. On a subsequence their limiting heights
$a,b$ are in different groups in $F$, so $|a-b|>\eta$.
By §10d the only possible central heights of the excursion
in the limit are $a,b$. Choose a comparison traversal from
the success in another triple and keep it from $\rho=0$
to the **first** $\rho=R$. Its central heights converge
to its initial height $k_0\in F$ on a subsequence. Choose
$p\in F$ with $0<|p-k_0|\le\eta$.

Apply §9b. For a right excursion orient as in (19), take
$B$ on its prefix to the first maximum of $X$, and take
$C$ on the comparison traversal just specified. The
maximum tends to infinity by §10c. Use the incoming
passages in (20) at $a,k_0$, now starting at
$X=-K-2C_0-5$, with $K$ also large compared to $C_0$.
The targets are still interior since $X_A\ge-C_0$ and
$X_A\le1.6dR+C_0$. At the two ends of $A$ they still
require the incoming portions for $B,C$. A tie on
either bridge would have all abscissas bounded. Thus
$Y_C\to k_0$ even if $C$ is on its original traversal,
and the possible limiting differences $Y_A-Y_B$ are
only $0,b-a,a-b$. None equals $k_0-p$, contradicting
a tie. The sign argument of (20) now applies without
any restriction on differences in $F$. On the left
use the last paragraph of §9b verbatim with $p-k_0$
strictly between zero and $b-a$ after orientation.
Here $|2X_A-K|\ge K-2C_0$.

This proves preservation of membership across every
excursion for all sufficiently late curves, for each
fixed choice of mesh. As in §9c this suffices on the
whole compact set of returns to zero, since the
endpoints of $J_\eta(h)$ are uniformly missed there.
We may now let $\eta\downarrow0$ sufficiently slowly
to give both properties of §9c.

Finally, for any one-sided portion in the extension
beginning at zero in $J_i(h)$, all central visits
have limiting height $h$. Indeed cut at a proposed
central exception and repeat the preceding proof.
There are still only the two endpoint heights at
central positions by §10d. The comparison traversal
now starts at a nominal height to $o(1)$, so we can
choose $p$ with positive distance from that height
strictly smaller than the proposed difference. Increase
$K$ also for the fixed bound on the endpoint abscissas.
This gives the same contradiction.

### 10f. Completion

All the inputs for §§9d–f are now available. Specifically
the active traversals and every additional passage up
to a first wall have their nominal heights at all central
visits to $o(1)$, and the two-sided choices of nearby
central test heights are in $F$. A passage in the
extension can be broken at any last visit to zero since
membership is preserved. For precision the changes in
the abscissa margins of those sections are as follows.

* Use $S=dR-2C_0$ and $K>1000(1+C_0+\max_J|Y_0|)^2$.
  The passages start in $[-C_0,C_0]$ in $X$, and
  $X\ge-C_0$ on the right. Lower clippings at $K$
  and $K/2$ still apply. Define the first functions
  as zero up to $C_0+1$ and extend them by zero on
  $[-C_0,0]$. All bounded shifts are absorbed by (9)
  with $o(1)$ errors. Last windows are unchanged.
* In §9e the initial reference walls are at most
  $C_0$ and $\alpha\le W+C_0$, so $\xi_P\ge3K-C_0$
  in the folded part of the test. In §5 take the
  actual initial point for $a\le C_0+1$. The bound
  (16) follows with $V=S$ as in §9f.
* In the final right test $U\le1.6dR+C_0$, and in the
  left test $X_P=K-X_A\le K+.75dR+C_0$ with
  $|2X_A-K|\ge K-2C_0$. Thus (17) holds in both tests.
  The corrected slope satisfies
  $$
     t'=t+\frac{d^2 k}{1-ek},\qquad
     Y_0-t'\rho=\frac d{1-ek}(Y-kX).
  $$
  Since $d\to1$, $e$ is bounded and $|k|S\le2\sigma$,
  this gives (3)–(4).

Maximize the successful distance as in §7. Up to the
first $\rho=L_i$ a successful right traversal reaching at
least that far remains on one strand, so its $Y_0$ variation
is $o(1)$ by choice of $L_i$. This gives the input slope
bound of §7, likewise after reflection. The two extensions
and the final symmetric exits now contradict maximality
exactly as in §9f. This proves (24).

### 10g. Nested examples at the packing scale

Take $r=1$, $W=R_0=8\cdot4^n$. Begin with one row at each
height
$$
                  8\sum_{j=1}^n e_j4^{n-j},\qquad e_j\in\{0,1\}.
$$
There are $2^n$ rows spaced at least eight apart. Use the
two nested matchings of §8 beyond the walls, now with
reaches exceeding $W+32$, spaced by at least sixteen on
each side. The ratios can grow without bound. Omit the
last left pair's connecting turn, ending those two rows
at $x=-W-16$ instead. This cuts the single cycle into
one simple polygonal arc.

Take the boundary of its closed tube of radius one for
the maximum norm. This is a Jordan curve. Indeed distinct
nonincident edges are separated by at least eight, by
the spacing and the rule on nested reaches. Each right
angle merely joins two rectangles at the common corner.
Equivalently one adds their radius-one edge rectangles
in order, each overlapping just the preceding one in
an end square. The same description works at radius
$3/2$.

Across the gate one may tilt each of the two long sides
of each row independently, adding $\epsilon_\nu x/W$
with distinct $|\epsilon_\nu|<1/20$ and tapering the
change back to zero within eight units beyond the gate.
The upper side of the very top row may be kept flat
and given the oscillating detour of §8 with $t_1<1/20$
and odd $n$. Apply also the nowhere monotone
perturbations of §8 to the vertical parts of the turns,
with amplitude below $1/20$, and insert the optional
branch visits in disjoint disks of radii below $1/20$.
All these modifications can be performed through
simple curves in the $3/2$ tube, using the sides of
the narrow detour in place of its short base as in §8.

Every strand satisfies (22) with $B=1$. Select the lower
side of each row. The heights differ by at least eight
and (23) also holds with $B=1$. Thus for any
$\alpha<1/2$ the second alternative in (24) eventually
fails. The inradius is between $1/2$ and three. A disk
of radius $1/2$ in a middle row near zero is still
enclosed. The entire interior is in the $3/2$ tube,
whose exterior is connected. From any point, changing
each coordinate by at most two can put it at distance
at least two in $x$ from every vertical supporting
line and at distance at least two in $y$ from every
horizontal supporting line of the original arc, by
the spacings. This gives an exterior point within
Euclidean distance $2\sqrt2$.

This realizes (24) with many nested passages, escape on
arbitrarily different scales and the non-locally-connected
limit near the upper side after recentering there. There
is no need to build the auxiliary levels of (1) or the
difference separation of (18) into this construction.

### 10h. A local version of the gate condition

Here are two independent relaxations of (24).

* On the selected strands (23) may be replaced by
  $|y-y'|\le a\,\omega((|x-x'|+r)/a)$ whenever
  $r\le a\le W$ and $|x|,|x'|\le a$, for a fixed
  nondecreasing modulus tending to zero at zero. Indeed
  at the scale of §10a take $a$ equal to any fixed large
  multiple of the maximizing length. This gives boundedness
  and uniform continuity in the limit on every compact
  interval, which is all that §10b needs. Constants may now
  depend on the modulus.
* Alternatively, keep the chosen strands crossing the
  original strip, but drop (22) and all conditions on
  the other components there. Instead require the following
  on each side of zero at each dyadic scale $a=2^j r$
  with $j\ge0$, $a\le W/2$. In $a<\pm x<7a/4$ every
  component of the curve meeting the middle third of
  this strip joins both its walls. There is no oscillation
  condition on those passages.

For the second relaxation run §§10a–b unchanged until
the parallel rays are obtained. In the rescaled units
choose one of the allowed dyadic scales $k\to\infty$
sufficiently slowly that the approximating rays are
available on $[0,5k]$ to $o(1)$ on increasingly fine
nets, as in §10b. This is possible since the rescaled
lower cutoff tends to zero and upper cutoff to infinity.
Use the gate $k<x<7k/4$ on the ray side and move the
origin along the common slope to its middle.

In this gate every component touching a central position
of inner height stays at that height to $o(1)$ **throughout
the component**. Indeed it cannot leave the enlarged
vertical range in §10c by the same two spanning
traversals. Apply the argument of §10c to any proposed
variation inside the component. Though the passage can
now have length of projection comparable to $k$, there
is room to continue through the requisite fixed number
of additional walls on either side. Before shifting
the origin the relevant abscissas in $X_0$ are between
$D_0k-O(1)$ and $7D_0k/4+O(1)$. The targets in (5) are
within one of $X_B$ and $2X_B-X_A$, respectively, so
even the latter lies strictly between $0$ and $5D_0k$
with margins tending to infinity. This proves the
assertion without (22).

Thus §10d holds directly. Every component used there
meets the middle third and therefore crosses both
walls, which suffices also for its last paragraph.
The remainder of the proof is unchanged.
