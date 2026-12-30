# Straight segments and uniform porosity in limits of small-area sequences

[Weak rhombic Big Peg](../README.md) · Compact limits · Research draft

Let $M(E)$ be the supremum of areas of rhombi with four distinct vertices in $E$, taking zero if there are none. All curves are planar. A **collapse** means a sequence of Jordan curves $\Gamma_i$ with $M(\Gamma_i)\to0$. We impose no diameter bound. The weak rhombic Big Peg problem asks whether a collapse can enclose a fixed open disk. The results here constrain such a sequence without settling that question.

**Theorem 1 (separated subarcs).** Suppose $K_1,K_2,\ldots$ are pairwise disjoint compact sets in a fixed ball. For each $j$ there are subarcs $\Gamma_{i,j}\subset\Gamma_i$ converging to $K_j$ in Hausdorff distance as $i\to\infty$, along the same collapse. Then every Hausdorff accumulation set of the $K_j$ as $j\to\infty$ is a straight segment or a point.

Distinct $K_j$ may be arbitrarily close. Infinitely many disjoint limiting passages cannot accumulate on a bend of fixed size, however irregular. The theorem does not address repeated passages with coincident limits.

**Theorem 2 (dense patches).** Suppose a local Hausdorff limit of a collapse contains an open disk. In some smaller open disk, on a common subsequence, all sufficiently small subarc limits are parallel segments or points. After a further restriction, every point is the midpoint of a limiting segment of the same positive length. Here local convergence means every point of the limit is approached and all bounded convergent selections along subsequences have their limits in that set.

**Theorem 3 (empty interior).** Every compact Hausdorff limit of a collapse has empty interior. More generally, in the situation of Theorem 2 there must be arbitrarily wide bands in the same direction. A band means a rectangle in which every horizontal segment across the rectangle is a limiting subarc, after making that direction horizontal. Its width is measured along the segments.

**Theorem 4 (uniform holes).** Every local limit of a collapse has empty interior, including for unbounded diameters. In fact some absolute $c,\epsilon>0$ work as follows. For any compact connected planar set $E$ with $M(E)\le c r^2$, every open disk of radius $r$ contains a disk of radius $\epsilon r$ missing $E$. The uniform holes in the limits give an absolute upper bound strictly below two on their Assouad dimensions.

## Guide

1. [Two paths over a chord](#comparison) give a mixed rhombus. In particular this applies to two disjoint paths sufficiently close to the same nonstraight Jordan arc.
2. [Nested arches](#arches) force every accumulation in Theorem 1 to be convex.
3. [Opposite support points](#supports) rule out a convex set with interior, finishing Theorem 1.
4. [Local convex hulls](#patches) give a separate proof of Theorem 2. That result concerns a single limit with interior, without requiring pairwise disjoint limiting sets.
5. [Four linked comparisons](#bands) rule out bounded widths of these bands, giving Theorem 3.
6. [Long traversals and turns](#local-interior) exclude unbounded bands, proving Theorem 4.

The main tools are planar separation, compactness and ordinary finite-dimensional degree. A mixed rhombus has two adjacent vertices on each of two paths. Its diagonals join different paths, so the area is at least half the square of the distance between their images. No traversal order is imposed.

<a id="comparison" name="comparison"></a>

## Part 1. Equal ellipses and two paths over a chord

### A comparison theorem

Fix $X=(0,0)$ and $Y=(d,0)$, $d>0$, and write
$$
                        F(Z)=|Z-X|+|Z-Y|.
$$
Suppose two paths $L_i,U_i$ with disjoint images start at $X+o(1)$ and end at $Y+o(1)$ and stay within $o(1)$ of a fixed compact subset $K$ of the closed upper half-plane meeting the axis only at $X,Y$. Suppose both maxima of $F$ tend to the same number $H>d$.

There is one condition on the passages. For arbitrarily small fixed $a>0$, each path has a subinterval on which $F$ runs from $d+a$ back to $d+a$ without dropping below that level. The starting and ending positions tend uniformly to $X,Y$ respectively as $a\downarrow0$ and $i\to\infty$. The maximum of $F$ on each of the two subintervals tends to $H$ in that same limit. It suffices to have these properties along a sequence $a_j\downarrow0$, for all sufficiently large $i$ depending on $j$, with error bounds tending to zero with $j$.

Then for every sufficiently large $i$ there is a rhombus $A,B,P,C$ with $A,B$ on $L_i$ and $P,C$ on $U_i$. Its area is at least half the square of the distance between the two path images. Indeed each diagonal has endpoints on different paths.

### The signed count

Assume the conclusion fails on a subsequence. For fixed parameters of $A$ on $L_i$ and $P$ on $U_i$ let $m=(A+P)/2$, $n=(P-A)/|P-A|$. Let $J$ be counterclockwise quarter turn. On the two independent parameters of $B$ on $L_i$ and $C$ on $U_i$, in that order, use the equations
$$
                 (B-m)\cdot n=(C-m)\cdot n=0.             \tag{1}
$$
On this zero set $V=B+C-2m$ is a **nonzero** multiple of $Jn$. A zero vector would give the required rhombus, with both diagonals nonzero by disjointness.

When the perpendicular bisector strictly separates both starting points from both ending points, let $D$ be the integer degree in (1) restricted to $V\cdot Jn>0$. Use positive sign for a scalar crossing from negative to positive. With no restriction the degree is one, since the two scalar degrees are either both $+1$ or both $-1$. Set
$$
 S=
 \begin{cases}
    D & \text{when the starting points have negative sign in (1)},\\
    D-1 & \text{when they have positive sign}.
 \end{cases}                                                \tag{2}
$$
This is locally constant. The strict inequalities exclude boundary roots, so ordinary homotopy invariance of Brouwer degree applies, including at tangencies.

### Patching the count at the high levels

For some fixed $h<H$ sufficiently close to $H$, the count extends to a locally constant integer for all pairs with $F(A),F(P)\ge h$, agreeing with (2) wherever the strict separation holds. Here and below take $i$ sufficiently large.

First, distinct points on the same upper ellipse have a bisector strictly separating $X,Y$. Their two distances to the foci change in opposite directions, since the distances sum to the same number and determine the point in the upper half-plane. This proves strict separation near every limiting pair of distinct points at level $H$.

Near the remaining pairs put $p=\nabla F(A)/|\nabla F(A)|$. At a limiting pair $(Q,Q)$ with $F(Q)=H$ this is an upward pointing unit normal. Convexity gives
$$
 p(Q)\cdot(Z-Q)\le0\quad (F(Z)\le H),\qquad
 p(Q)\cdot(E-Q)<0\quad(E=X,Y).
$$
Consequently for all sufficiently close pairs in the high levels,
$$
 p\cdot V<0 \quad\text{if either }B\text{ or }C\text{ is a path endpoint}.       \tag{3}
$$
This follows uniformly by compactness, since every limiting path position has $F\le H$. For $p\cdot Jn\ne0$ take the degree of (1) restricted to $p\cdot V>0$, multiplied by $\operatorname{sign}(p\cdot Jn)$. Neither an endpoint exit nor equality in the sign restriction is possible at a root. At $n=\pm p$ and nearby all four path endpoints lie on the same side of the bisector. There the total degree is zero. The new formula on either side therefore equals the degree with $V\cdot Jn>0$, which also defines it at the exceptional direction.

Where the endpoints are strictly separated this new count agrees with (2). Indeed join the endpoints of $L_i$ by a straight segment and let $T$ be its intersection with the bisector. The vector $m-T$ points up and has positive dot product with $p$, by the strict focus inequalities and compactness. It is a positive multiple of $Jn$ if the starting sign is negative and a negative multiple otherwise. To see the sign, the directed segment is nearly horizontal to the right, and $m$ is strictly above its line. In the second case the degree on the complementary sign is $1-D$ before multiplication by $-1$.

These formulas suffice on the whole high set. One can first choose a small distance bound $|A-P|<\eta$ and a high threshold where (3) and the comparisons near the diagonal hold, and then raise the threshold to ensure strict separation whenever $|A-P|\ge\eta/2$. Otherwise take limiting pairs at level $H$.

### Joining the two orders

Choose $a$ small and fixed so the stated subintervals on both paths reach $F\ge h$. On these intervals set $f=\min(F,h)$. The set of parameter pairs on which $f(A)=f(P)$ carries the locally constant count just constructed. Indeed below $h$ there is strict endpoint separation even for nearly coincident pairs. A failure would give in the limit either two distinct points on one upper ellipse, already handled, or a point $Q$ with $d+a\le F(Q)\le h$ and a limiting chord direction perpendicular to $\nabla F(Q)$, by the mean value theorem. The limiting bisector is then the normal line through $Q$. It meets the open focal segment because $-\nabla F(Q)$ is a strictly positive linear combination of $X-Q$ and $Y-Q$, with $Q$ strictly above the axis. This again gives strict separation.

Choose a parameter of level $h$ on each of the two truncated profiles. There is a compact connected set of pairs of equal $f$ joining the start of the first interval and the end of the second to this chosen pair. The same is true with the start and end roles reversed. This is the elementary mountain climbers argument on the two pieces running from common minimum to common maximum. Approximate the profiles by piecewise linear functions with strict end extrema, no flat edges and distinct intermediate vertex values. The equality locus has just two ends, the opposite corners. Take a Hausdorff limit of the arcs joining them.

At the first starting pair $S=1$, and at the reversed starting pair $S=-1$. Indeed as $a\downarrow0$ they approach $(X,Y)$ and $(Y,X)$ respectively. The vertical midline of $XY$ meets $K$ strictly above the baseline, with a uniform margin. Thus every root is in the positive sign restriction for $D$ at the first pair, and none is at the second. But both pairs connect to the same chosen pair, a contradiction.

### Consequences

* If $L_i,U_i$ converge in Hausdorff distance to one compact connected $K$ as above, **irreducible between $X,Y$**, the hypotheses follow after trimming and reversal. Here irreducible means that no proper compact connected subset contains both endpoints. Choose a traversal from near $X$ to near $Y$. At low levels $F\le d+a$ all visits are near one or the other endpoint by compactness. Take the portion between a last low visit on the left and the next low visit on the right. Its two end levels are $d+a$. As $a\downarrow0$, every subsequential limit of these portions contains both $X,Y$ and hence is all of $K$. This proves both maximum conditions.
* In particular, any two disjoint paths sufficiently close in Hausdorff distance to the **same nonstraight Jordan arc** carry a mixed rhombus. Take a component off the line through its two ends, with the two resulting endpoints included. To retain the corresponding subarc in both paths, extend a parameter on the original arc continuously to the plane. Follow a passage between the two endpoint levels, using the nearest attained level if necessary. By uniform approximation of positions from their parameters and the intermediate value theorem, both trimmed paths converge to the subarc. It is irreducible between its two ends.

### A finite bound without irreducibility

For **every** compact $K$ in the indicated half-plane with exactly the two contacts $X,Y$, there are an integer $N$ and a number $\epsilon>0$ with the following property. In any $N$ pairwise disjoint paths staying within $\epsilon$ of $K$ and joining the $\epsilon$-balls of $X,Y$, some two paths have a mixed rhombus. No individual path needs to approximate all of $K$.

Suppose otherwise. For each $i$ take $i$ paths all within errors tending sufficiently rapidly to zero and with no mixed rhombus between any pair. Choose a strictly decreasing sequence $a_j\downarrow0$ starting so low that all positions near $K$ with $F\le d+a_1$ are in two disjoint neighborhoods of the foci on opposite sides of the vertical midline. Every passage between them reaches $F\ge d+b$ for a fixed $b>a_1$. At stage $i$ arrange that all original end values are below $d+a_i$.

On each path successively trim at the levels $d+a_i,d+a_{i-1},\ldots,d+a_1$. Each time use the subpassage from a last low visit on the left to a next low visit on the right. The two end values on each retained interval are exactly its trimming level. Denote its maximum value by $M_j$ for the trimming at $d+a_j$. This list is nondecreasing in $j$ and uniformly bounded.

There are two paths at each stage whose lists differ by $o(1)$ in each fixed coordinate. Indeed pad each list by repeating its last value and use total boundedness of the countable product of compact intervals with the product metric, taking a closest pair. Pass to a subsequence on which both lists converge coordinatewise to the same list $H_j$. Let $H=\lim_j H_j\ge d+b$.

Take as full paths for the comparison theorem the two trims at $d+a_{k(i)}$ where $k(i)\to\infty$ sufficiently slowly that both of their maxima tend to $H$. The endpoints converge to the two foci. The nested trims at each fixed $j$ supply exactly the required subintervals, since their maxima tend to $H_j$. This proves the finite bound.

Consequently an area-collapse sequence cannot have arbitrarily many **separated** passages of this shape. For the fixed $N,\epsilon$ above, any $N$ such paths on the same curve, at pairwise distances at least $\delta>0$, force area at least $\delta^2/2$. One may also use Hausdorff subpath limits by first allowing a smaller neighborhood and a little loss in the separation.

<a id="arches" name="arches"></a>

## Part 2. Nested arches and convexity

Let $\Gamma_i$ be simple polygonal curves whose maximum rhombus areas tend to zero. There is no common diameter bound. We use compact subarcs in a fixed ball. Suppose $K_j$ are pairwise disjoint nonempty compact sets, each obtained as a Hausdorff limit of subarcs of $\Gamma_i$ as $i\to\infty$, on the same sequence. The conclusion is

> Every Hausdorff limit of the $K_j$ as $j\to\infty$ is convex.

We will also use this for further subarcs after any common subsequence. For continuous Jordan curves use simple polygonal approximations arbitrarily close in parametrization, with area suprema increased by at most $1/i$. This is possible by compactness for each fixed curve, since four limiting points of an area bounded below form a genuine rhombus.

### 1. Conventions and the reduction to arches

One can work with a triangular array, with any fixed finite number of columns available for all sufficiently large row numbers. The subarcs in a fixed column have the indicated limit down the rows. Restrictions to countably many further subarcs, endpoints, and filled regions can always be made convergent down each column by compactness and diagonal extraction. Any two fixed columns are separated by a positive distance eventually, so a mixed rhombus on them is impossible on late rows. At any time we can take two columns tending to infinity and choose a common row sufficiently far out that they are disjoint and have no mixed rhombus.

An **arch** above a line is a simple arc with distinct endpoints on the line and interior strictly on one side, taken to be above. Its disk is the closed region bounded by the arch and the base segment between its endpoints. Two disjoint arches above the same line whose bases both contain a given point in their interiors have strictly nested bases and nested disks. This follows from planar separation in the upper half-plane. The smaller arch except for its endpoints is in the interior of the larger disk.

Suppose a Hausdorff limit $K$ of $K_j$ is not convex. On a line choose $X,Y\in K$ with a point $Z$ of $(X,Y)$ at positive distance from $K$. On all sufficiently late columns there are subarcs going from near $X$ to near $Y$ and avoiding a fixed disk about $Z$. We need the endpoints of an arch exactly on a common line. This can be arranged by shifting the line **slightly toward the side of the crossing**, as detailed next.

Indeed make the line horizontal through $Z=(0,0)$ and let the missed disk have radius $r$. All visits to $|y|\le r/3$ have $|x|>r/2$. Take the portion from a last such visit on the left to the next such visit on the right. It is an arch above $y=r/3$ or below $y=-r/3$, with width at least $r$ and height at least $2r/3$. The side can be fixed for each column by diagonal extraction of rows and then made the same by extracting columns.

So it suffices to rule out the following array. Each column consists of arches on a fixed side of a single line, with all bases containing the same open interval of positive length, and with heights bounded below by a fixed positive number. The limits of the arches down distinct columns are disjoint. Their two endpoint positions converge down each column. Base intervals in different columns have distinct limiting endpoints by disjointness, so after taking a subsequence of columns the arches are nested in increasing or decreasing order, for any finite list on sufficiently late rows.

### 2. Increasing arches

Use coordinates with the common baseline horizontal. Write $T_j$ for the limiting arch sets, $[X_j,Y_j]$ for their limiting bases, and $[X,Y]$ for the limiting interval as $j\to\infty$. The bases strictly increase. Extract also so $T_j\to T$, and put
$$
       F(Z)=|Z-X|+|Z-Y|,\qquad d=|X-Y|,\qquad H=\max_T F>d.
$$
The strict inequality follows from the height bound.

Here is the interior control supplied by nesting. For $k>j$, $T_k$ misses the entire segment $[X_j,Y_j]$. Otherwise at a contact it also meets $T_j$, or the smaller arch stays a fixed distance from that position so its disk contains a half-neighborhood there, excluding the larger arch. Moreover **all** later arches beyond column $k$ miss a fixed half-neighborhood of $[X_j,Y_j]$ on sufficiently late rows, by applying this same observation to column $k$ and the compact segment. Thus $T$ misses the open interval $(X,Y)$. It may meet the baseline beyond the two ends.

We need a stronger form near the largest ellipse. Given $d<h<H$, take $j$ large enough for $Z_0=(X+Y)/2$ to lie in $(X_j,Y_j)$ and for $T_j$ to contain a point $R$ with $F(R)>h$. Fix $k>j$. The compact connected set
$$
                         W=T_j\cup[X_j,Y_j]
$$
misses $T_k$, and it is in the closed half-plane. A fixed sufficiently thin neighborhood of $W$ restricted to the open upper half-plane is inside the disk of column $k$ on all sufficiently late rows. In detail this neighborhood is connected because it is a union of overlapping upper portions of equal-radius balls along a connected set. It misses the arch of column $k$ by a fixed margin, and contains interior points immediately above $Z_0$. Consequently there is a fixed path from $Z_0$, vertical at first and thereafter strictly above the line, to a point $R'$ with $F(R')>h$, missing every later arch on sufficiently late rows. We may keep it a positive distance from $X,Y$ by narrowing the neighborhood or choosing its first short vertical piece and then a compact path in the open half-plane.

Take pairs of successively more distant columns in this increasing order, choosing one common row for each pair so late that all earlier nesting, distance and approximation requirements hold. These paired arches converge to $T$. Apply the equal ellipses comparison, with the following minor changes to allow the extra baseline contacts.

For each pair use as foci the **actual two endpoints of its inner arch**, and use the resulting distance sum $F_i$ on both paths. These functions converge uniformly to $F$, and the two maxima tend to $H$. All positions of either arch above a common low level $d+a$ are strictly in the upper half-plane, since the four endpoint values are below $d+a$ for large $i$. On equal levels the bisector therefore strictly separates the inner endpoints and hence also the outer endpoints. No uniform margin is needed here. The high-level patching argument is unchanged even at a limiting outermost point on the baseline. The support inequalities at the two foci are still strict, the gradient nonzero, and the actual midpoint is strictly above the common line. Thus the same sign comparison with the directed baseline holds. In that proof the normal need not point strictly up.

It remains to check the passages. At levels $F_i\le d+a$ all visits approach the two foci as $a\downarrow0$ and $i\to\infty$, since $T$ misses $(X,Y)$. Use the last low visit on the left before a next low visit on the right. For any fixed $d<h<H$ and sufficiently small $a$, this intervening passage reaches $F_i>h$. To see this use the fixed path to $R'$ just constructed. Close the passage by dropping its endpoints vertically to the line and joining along the baseline. The two short drops are confined near $X,Y$, so the path from $Z_0$ to $R'$ misses the loop except at its start. The winding at $R'$ is nonzero, since a small ascent at $Z_0$ crosses the closing segment once from a point below the baseline. The other parts of the loop are strictly away from $Z_0$ for each chosen pair. The two drops and the segment have $F_i<h$. By convexity of $\{F_i\le h\}$ and $F_i(R')>h$, some point of the passage must have $F_i>h$. This proves the required maximum condition as $h\uparrow H$.

The comparison forces a mixed rhombus, impossible. This rules out increasing arches.

### 3. Decreasing arches

Let $D_j$ be the Hausdorff limits of the filled disks down the columns. They decrease, so let $C=\bigcap_j D_j$. It contains the limiting common base and a point of positive height, by the height bound and compactness.

We first prove $C$ convex. Suppose $A,B\in C$ and $Z\in(A,B)$ is outside $C$. After discarding finitely many columns the actual disks on sufficiently late rows miss a fixed open ball about $Z$ of radius $r>0$. The line $\ell$ through $A,B$ has interior points of each actual disk on both sides of $Z$ along the line, on sufficiently late rows for each column. Here are the details.

* If $A$ has positive height, then $A\in D_{j+1}$ and $A\notin T_j$. In fact if $A\in T_j$ then $A\notin T_{j+1}$ by disjointness. A ball about $A$ would be inside the actual smaller disks on late rows, since $A$ is approached by their points but not their boundaries. This contradicts nesting of the actual arches. Now $A\in D_j\setminus T_j$ at positive height implies the same interior assertion for column $j$.
* If $A$ is on the baseline, it cannot be outside the closed base interval for any column. Otherwise for all subsequent columns it is outside as well, and to be approached by points of their upper disks it must be approached by their true arches, by looking vertically down from these points. This contradicts disjointness of the limits. Thus $A$ is strictly inside each limiting base interval since these decrease strictly. At most one arch limit contains $A$, and we can discard this column. On late rows a small upper half-ball at $A$ is inside each such disk, which suffices since $B$ then has positive height.

The same argument applies to $B$. We may perturb $\ell$ through $Z$ arbitrarily little on each row so it misses all vertices and is transverse to the polygons, for all columns then in use. Keep both interior witnesses on its two sides along the line, meaning one on each side of $Z$, and let the perturbations tend to zero.

For each disk the line cuts the boundary on both sides of $Z$, with a positive even number of contacts on each side since $Z$ is exterior. In the two half-planes the boundary arcs match the contacts. At least one half-plane has an arc spanning $Z$, meaning its endpoints straddle $Z$ on the line, since the boundary is connected. In that half-plane the number of spanning arcs is even by the contact parity on one side. They are nested above their bases. Take the innermost spanning arc. It is a true portion of the original arch. Indeed its interior lies strictly inside the disk of a larger spanning arc, hence strictly above the original baseline, and its endpoints are interior to the larger base, which is strictly above the original baseline except possibly at one end.

When two columns use the same half-plane, their chosen arcs are **increasing** in the original column order. To see this, in the disk of the earlier innermost spanning arc there is a path from $Z$ to the interior of that arc avoiding the earlier polygon except at the final point. Use the open half-plane after leaving $Z$. Every other polygonal portion inside this disk is a nonspanning arch with both ends on one side of $Z$. One can bypass the finitely many outermost such arches on the side away from their bases. Thus the path starts and stays in the exterior of the earlier disk until reaching its final point. The later true arc cannot meet this path, by nesting and disjointness. If it were nested inside the earlier spanning arc it would separate $Z$ from that final point in the half-plane, a contradiction.

The new arcs have base intervals containing the radius-$r$ segment centered at $Z$ and heights at least $r$, by the missed ball. Pass to a common half-plane as in §1 and take limits of the new subarcs down columns. These limits are still disjoint, being subsets of the old ones. The common line can be restored by rotating each row back through a vanishing angle. This is precisely the forbidden increasing array of §2. So $C$ is convex.

Finally pass to a Hausdorff limit $T$ of the $T_j$. It is a connected subset of $\partial C$. Indeed it lies in $C$ by nesting, and each $T_j$ misses every positive-height point of $C$ by the argument above. It contains both limiting base endpoints and a point of positive height. If it is a proper subset of the convex boundary, it is a nonstraight Jordan arc. Two late columns on a sufficiently late common row then give the contradiction of the two-path comparison. If $T=\partial C$, the same argument works on a nonstraight subarc. Project the approximating paths to the boundary by rays from a fixed interior point. For each path lift the radial projection to an interval $[a_i,b_i]$ of angles. Its length is at least $2\pi-o(1)$ by density. Take two paths at a time and pass to limits of the two starting levels $a_i$ modulo $2\pi$, even for surjective projections. Some closed subarc away from those angles is nonstraight, since a Jordan loop cannot be made of two segments. Both paths have subpasses approaching that subarc by lifting their projections and trimming between the two end levels. This gives the same contradiction.

This proves convexity of every accumulation set of separated subpath limits.

<a id="supports" name="supports"></a>

## Part 3. Opposite supports and straightness

Use the hypotheses and convexity conclusion of Part 2. Thus $K_j$ are pairwise disjoint compact Hausdorff limits of
subarcs on the same rows of a rhombus-area collapse. After a subsequence
write $K_j\to K$. All these sets are bounded in one ball. Every
accumulation set of further subarcs, chosen in each column and then
limited down the rows, is convex.

**Claim.** $K$ is a point or a line segment.

### Crossings of a strip

Fix a unit vector $u$ and levels $a<b$ strictly between the two extrema
of $u\cdot Z$ on $K$. For all sufficiently large columns and all sufficiently
late rows in each such column take a subarc crossing from $u\cdot Z=a$ to
$u\cdot Z=b$, strictly between these levels otherwise. Orient from a
visit below $a$ to one above $b$ and use a last visit to $a$ before a
first visit to $b$. Pass to a common subsequence of rows where these
subarcs and their two endpoints have limits in each column, denoted
$T_j$ and $A_j,B_j$. The $T_j\subset K_j$ are pairwise disjoint.
Take a subsequence of columns on which $T_j\to T$ and the $A_j$ are
strictly ordered up the first wall, reversing the vertical axis if needed.

Then $T$ has empty interior. Otherwise take an open ball $D\subset T$
in the open strip. For a large fixed $j$ choose $p\in D\cap T_j$, then
fix $k>j$. A small ball about $p$ inside the strip misses the crossing in
column $k$ on all sufficiently late rows. It lies below this crossing,
since it meets the crossing of column $j$. Here a simple wall-to-wall
crossing in the strip separates its upper and lower ends by the Jordan
curve theorem. Disjoint crossings are ordered as on the first wall.
Thus for every fixed $l>k$ the same ball misses the crossing in column
$l$ on all sufficiently late rows, possibly depending on $l$. Its open
interior misses $T_l$ and hence $T$, a contradiction.

By convexity $T$ is a line segment crossing the strip. It lies in $K$.
Its endpoints on the walls are limits of the two crossing endpoints.

### Antipodal supports

Call a direction $u$ regular if the minimum and maximum of $u\cdot Z$
on $K$ are each attained at a single point, denoted $X,Y$. Suppose $K$
has nonempty interior. It is convex, so regular directions are dense.
Indeed the straight faces of positive length are at most countable,
since their relative interiors are disjoint open arcs of the boundary.

For every regular direction the segment $[X,Y]$ can be approximated
arbitrarily closely by crossings as above, including their endpoints.
To see this take $a\downarrow u\cdot X$ and $b\uparrow u\cdot Y$.
The corresponding limiting segments tend to $[X,Y]$ by uniqueness of
the supports. For any prescribed accuracy one can then choose arbitrarily
large columns with the approximation valid on all sufficiently late rows
of a subsequence. For finitely many directions choose the columns
distinctly and the rows in common, passing successively to subsequences
of rows. All previously chosen approximations persist. On late common
rows the chosen arcs are disjoint.

Two such segments cannot cross transversely in their relative interiors.
Sufficiently good approximations would intersect. Indeed the degree of
the difference of their positions on the parameter square is unchanged
by straight interpolation to the two directed segments. The endpoints
stay uniformly away from the other arc throughout the interpolation.

Consequently every regular segment $[X,Y]$ is a boundary edge of $K$.
If it met the interior, points of $K$ would occur on both sides of its
line. The two supports for a regular direction sufficiently close to
the normal of this line are on opposite sides. Their segment crosses
$[X,Y]$ in the relative interior of both, since $X,Y$ are extreme and
constitute the ends of the full section of $K$ on their line.

The length of every such edge is bounded below by the diameter of an
inscribed disk of positive radius, since it realizes a directional width
in projection. Only finitely many edges can have this length bound.
Indeed their total length is at most twice the sum of the horizontal
and vertical spans of $K$, by summing absolute coordinate increments
on the convex boundary. The convex hull of their endpoints has the same
support values as $K$ in the dense regular directions, hence equals $K$.
Thus $K$ is a convex polygon.

Let it have $n$ vertices in circular order. Start with a regular direction
and rotate through a half-turn. In the intervening open intervals of
regular directions the maximizing and minimizing vertices are adjacent.
At each transition either vertex advances one step, or both do. The
cyclic difference of their indices, represented in $\{1,\ldots,n-1\}$,
changes by at most one at each transition, since the two support vertices
can never coincide. It is always $1$ or $n-1$, yet the half-turn swaps
these values. This forces $n=3$.

### A stable rhombus on the triangle

All three edges of the resulting triangle occur among the regular
segments. Each pair of vertices can be made the unique maximum and
minimum by prescribing distinct affine values at the three vertices.

Write the triangle vertices as $0,E,A$ with $L=|E|$. Fix $U$ in the
open base $(0,E)$. For $0<t<1$ set
$$
 X=tU,\quad Y=tU+(1-t)E,\quad
 X'=tA,\quad Y'=tA+(1-t)E.
$$
All contacts are in relative edge interiors. These parallelograms are
rhombi when $t=L/(L+|A-U|)$. On the four scalar edge coordinates the map
$$
 (X,Y,X',Y')\longmapsto
 \bigl(X+Y'-Y-X',\ |Y-X|^2-|X'-X|^2\bigr)
$$
has rank three there. Its first two coordinates have rank two since
the edges are nonparallel, and along the displayed family the last
coordinate has strictly negative derivative.

Rank three suffices even with arbitrary backtracking. Fix one of the
four coordinates so the other three give an invertible minor. In a
small closed box of the three free edge coordinates the map has a
unique zero of degree $\pm1$ and no boundary zero. Use simultaneous
approximations to the three edges on a common row. Choose the fixed
contact close to its specified position by projection. For each free
contact trim a traversal to run between the two prescribed ends of
its coordinate interval in projection, strictly between them otherwise.
The two base contacts can use disjoint coordinate intervals. The three
projected coordinates can be homotoped to linear traversals in the box
while preserving faces. Thus on these three parameter intervals the
equations using the projections and exact fixed contact have degree
$\pm1$. The actual equations are uniformly close, so have the same
degree. The box can be chosen so small that all resulting rhombi have
area bounded below by half the positive reference area. This contradicts
the area collapse and proves the claim.

<a id="patches" name="patches"></a>

## Part 4. The structure of a dense patch

Let the simple curves $\Gamma_i$ tend locally in Hausdorff distance
to $K$ and have maximum rhombus areas tending to zero. Suppose $K$
contains an open disk. In that disk there is a smaller disk $D$ and a
number $t_0>0$ with the following property after subsequencing.

For every $0<t\le t_0$ there is a centrally symmetric compact convex
set $H_t$ centered at $0$. Every limiting subpath in $D$ of mean width
$t$ is a translate of $H_t$, including its entire interior if it has
one. If $s<t$ then $H_t=H_s+E$ for a centrally symmetric compact convex
set $E$ centered at $0$.

**Conclusion.** After decreasing $t_0$, every $H_t$ is a segment, all
parallel. In a still smaller disk the limiting family contains every
sufficiently short segment parallel to that direction.

### Limiting paths

Within a fixed closed ball containing the working disk take a Hausdorff
limit of the families of compact subarc images of $\Gamma_i$ contained
there, including singletons and the full loop if applicable. Each family
is compact by compactness of the closed parameter intervals on a circle. This uses compactness in the iterated Hausdorff metric.
All subsequent subpath limits in the ball belong to the limiting
family, and each of its members can be realized along the entire
subsequence. No common modulus of continuity is required.

For a compact set $L$, let $h_L$ be its support function and
$w_L(u)=h_L(u)+h_L(-u)$ its width in unit direction $u$. Its mean width
is the circular average of $w_L$, between $2\operatorname{diam} L/\pi$
and $\operatorname{diam}L$ by projection of a diameter. In any open
subdisk of the patch there are limiting subpaths of every sufficiently
small prescribed positive mean width. Start near its center and stop
at the first prescribed width, before leaving the disk.

### Reflected crossings and a transverse test

Suppose two limiting paths have positions $A,P$ confined to two
disjoint small disks inside the patch. Assume for some $z$ the convex
hulls of the first path and the reflection of the second in $z$ have
strictly alternating support dominance in four cyclic directions.
Then on suitable parameter intervals the map
$$
                        (A,P)\longmapsto (A+P)/2
$$
has nonzero degree throughout a fixed open disk $M$ about $z$ on all
late rows.

Indeed on each actual path use the subarc between two supporting
points in the winning directions, reflecting the second path.
Their endpoints alternate on the boundary of the convex hull of
the union, by circular order of supports. None of the four points
can be repeated, since directions supporting a single point form
one closed circular interval and the intermediate direction wins
strictly on the opposite path. The endpoints are separated from the
other hull by fixed positive support margins. Straight interpolation
within each hull therefore preserves the degree of the difference
map at zero, and the two straight chords cross transversely. The same
endpoint margins give the stated neighborhood $M$. It may be taken
inside the patch by convexity of the original disk.

Fix a unit vector $e$ with
$$
                      |(P-A)/|P-A|-e|\le\epsilon
$$
on the two disks. In a smaller disk compactly inside $M$, every
sufficiently small limiting subpath $B$ satisfies
$$
                    w_B(e)\le 10\epsilon\operatorname{diam}B.      \tag{1}
$$
Otherwise let $d=\operatorname{diam}B>0$ and choose a point $c$ with
$e$-projection the midpoint of its projected range and perpendicular
projection $2d$ beyond its maximum perpendicular projection. Then
$2d\le |B-c|\le4d$, and all midpoints $(B+c)/2$ are in $M$ for
small enough $d$. Approximate $c$ by fixed points $C$ of the actual
curves and trim the actual $B$ between two projected extremizers.
The system in the three varying parameters
$$
               A+P-B-C=0,\qquad (B-C)\cdot(P-A)/|P-A|=0
$$
has nonzero degree. The last scalar has strict opposite endpoint
signs uniformly. In the first two coordinates deform $(B+C)/2$ to
$z$ inside $M$, and in the last replace the normal by $e$ by straight
interpolation. The boundary stays zero free and the resulting degree
is the product of nonzero degrees. Any zero is a rhombus with diagonals
bounded away from zero, a contradiction.

Consequently one can find three pairwise disjoint small disks inside
the original patch such that no two limiting paths in distinct disks
have strictly alternating support dominance after reflecting one
about any point. To see this, if no reflected crossing occurs between
disks with angular uncertainty $\epsilon\le 1/100$, simply choose three
tiny disks in line with that uncertainty. Otherwise (1) holds in an
open subdisk. Choose the three disks inside it, in line perpendicular
to $e$, so small that their pairwise uncertainties are at most $1/100$.
Any reflected crossing between them would force (1) for the
perpendicular direction in a still smaller open subdisk. No positive
diameter path can have both perpendicular widths at most one tenth
of its diameter.

### Recovering the common convex hulls

Take two limiting paths in distinct chosen disks and let $H,G$
be their convex hulls. Their width functions are pointwise comparable.
Otherwise use two independent directions of opposite width comparison
and translate $-G$ to center the two projected intervals against those
of $H$ in both directions. The two directions and their negatives
would give strictly alternating dominance.

With equal mean width the widths must coincide. The difference
$f=h_H-h_{-G}$ is then odd and positively homogeneous. It is linear.
Indeed if not, pick independent directions $u,v$ and a direction
$w$ on their short intervening arc where $f$ differs from the unique
linear form agreeing at $u,v$. Such a triple exists by nonlinearity.
Perturb the linear form at both $u,v$ to make the residuals opposite
in sign to the residual at $w$. Oddness then gives strict alternation
at $u,w,v,-w$, impossible by translation. Thus $H$ is a translate
of $-G$. Comparing three disks, each offering all sufficiently small
mean widths, now shows all hulls of each fixed small width $t$ in
these disks are translates of a single centrally symmetric $H_t$.

For $s<t$ let $g=h_{H_t}-h_{H_s}$. This is even and nonnegative by
width comparison. In fact $g$ is subadditive. If
$g(u+v)>g(u)+g(v)$, the vectors $u,v$ are independent. A linear form
exceeding $g$ slightly on $u,v$ and falling below it at $u+v$ gives
strict alternation of residuals at $u,u+v,v,-(u+v)$, again impossible.
Hence $g$ is the support function of a centrally symmetric compact
convex set $E$, giving $H_t=H_s+E$.

### Why the entire hull is filled

Let $L$ be any limiting subpath in one of these disks with sufficiently
small mean width $t$ and hull a translate of $H_t$. Choose any direction
$u$ where the two supports of $H_t$ are unique. Every $H_s$ with
$s\le t$ has unique supports in that direction by Minkowski addition.

Fix a line $u\cdot Z=c$. On approximating subpaths, any portion whose
two endpoints are on this line and whose interior is on one side has
endpoint separation tending uniformly to zero. Otherwise a further
limiting subpath has two distinct points at the same extreme, contrary
to uniqueness. The same assertion holds for endpoints within $o(1)$
of the line, with the entire portion on one side up to $o(1)$.

Given two points of $L$ on the line, take visits approaching them. In
the intervening time retain just the visits within a vanishing closed
band about the line wide enough to include both visits. The endpoints
of each omitted interval have separation $o(1)$ uniformly, by the
preceding paragraph. Interpolate across those intervals in the
coordinate parallel to the line. By the intermediate value theorem
and the small jumps, retained visits approximate every point of the
segment. Thus every such section of $L$ is an interval.

Finally the good directions are dense, since a planar compact convex
body has at most countably many sides of positive length. The segment
case is immediate by connectedness. Suppose $p,q\in L$ and an open
ball about an intermediate point of $[p,q]$ misses $L$. Make this point
the origin and $[p,q]$ horizontal. On approximating paths take the
portion between visits approaching $p,q$, attaching short straight
segments to reach $p,q$ exactly. These paths miss a fixed disk of
radius $r>0$ about the origin. Between a last visit to the negative
horizontal ray and a next visit to the positive ray there is an arch
strictly above or strictly below the axis except at its ends. Pass
to a common side, say above. The arch reaches $x=0$ at height at least
$r$, so it crosses any sufficiently small tilt of $y=r/3$ both on
the left and on the right, with a fixed central gap. Choose a fixed
tilt in a good direction. Taking limits gives a disconnected section
of $L$, a contradiction. Thus $L$ is convex.

### Placing the centers

Write $E_{b,a}$ for the compact convex summand with
$H_b=H_a+E_{b,a}$ for $0<a<b\le t_0$. Its mean width is $b-a$.
For a realized limiting subpath $p+H_b$ in our disk, **every**
$p+c+H_a$ with $c\in E_{b,a}$ is also a limiting subpath.

First suppose $c$ is exposed by a unit vector $u$ on $E_{b,a}$.
Take a support point of $p+H_b$ in direction $u$ and visits
approaching it. On the approximating paths expand an interval around
the visit until its mean width is $a$. This is possible by continuity,
using the full parameter interval if necessary to reach that width.
A subsequential limit is $p+c'+H_a\subset p+H_b$ and contains the
support point. Thus $c'\in E_{b,a}$ by the support inequalities, and
$u\cdot c'=h_{E_{b,a}}(u)$, forcing $c'=c$.

For a general $c$ subdivide $[a,b]$ into $N$ equal steps. The sum of
the corresponding Minkowski increments is $E_{b,a}$ by the support
functions. Decompose $c$ as a sum of one point of each increment.
Each point is approximated arbitrarily closely by a convex combination
of exposed points of its increment. Indeed the closed convex hull of
the exposed points has the correct support function by density of
directions of unique support. Choose independently one exposed point
from each of these combinations with its prescribed probability.
The expected squared distance of the sum from its mean is bounded by
the sum of squared increment diameters, at most
$$
                        \frac{\pi^2(b-a)^2}{4N}.
$$
Thus sums of exposed choices approximate $c$ arbitrarily closely.
Such sums are realized by successive nested subpaths, applying the
first part in decreasing order of widths. Compactness of the limiting
family gives the assertion.

### A flat rhombus rules out bodies

Suppose $H_t$ has interior for every $0<t\le t_0$. Put
$$
     r_t=\min_{|v|=1} h_{H_t}(v),\qquad R_t=\max_{|v|=1} h_{H_t}(v).
$$
Then $0<r_t\le R_t\le\pi t/4$ and $r_t$ is nondecreasing. Fix a
realized $H_T$ in the disk, translating its center to the origin.
For every sufficiently small $t$ all centers in $B(0,r_T/2)$ are
available for $H_t$ by the preceding result, since
$h_{E_{T,t}}\ge r_T-R_t$.

Choose $D=r_T/4$ and $H=D/1000$. Take arbitrarily small $s,t$ with
$$
        s<t\le 1.01s,\qquad r_s<r_t,\qquad t<H/100.
$$
Such pairs exist since $r_s>0$ and $r_s\to0$. Choose a unit vector $e$
with $h_{H_s}(e)=r_s$ and $n$ perpendicular to it. Write
$a=h_{H_s}(n)$, $b=h_{H_t}(n)$. As $a\ge r_s$ and $R_s\ge s/2$,
we have $a\ge R_s/\sqrt2\ge s/4$. Also
$0\le b-a\le\pi(t-s)/4$ by the diameter bound for $E_{t,s}$.

Use four limiting paths
$$
  A\in -He+H_s,\qquad P\in He+H_s,\qquad
  B\in -Dn+H_t,\qquad C\in Dn+H_t.
$$
For $A,P$ take actual traversals between the two extreme $n$-values
in increasing order, reversing parameters as needed. For $B,C$ take
traversals from visits with offset near $-r_t e$ to visits with
offset near $r_t e$ relative to their respective centers. These visits
exist since the limiting images contain the entire inball.

Use a **single parameter** for the latter two traversals. Move $B$
first while $C$ stays at its start, then move $C$ while $B$ stays
at its end. Put $m=(B+C)/2$ and $v=(C-B)/|C-B|$. Throughout this
motion
$$
            |m\cdot n|\le b/2+o(1),\qquad
            |v-n|\le 2t/D+o(1).
$$
The first inequality uses the stationary contact. The second follows
by comparing $C-B$ with $2Dn$, since the offsets have norms at most
$R_t+o(1)$.

On the three independent parameters, those of $A,P$ and the combined
motion, use the three equations
$$
       (A-m)\cdot v=0,\qquad (P-m)\cdot v=0,\qquad
                        (A+P-2m)\cdot e=0.
$$
The first scalar is negative and positive respectively at the two
ends of its own parameter interval, uniformly in the other parameters.
Indeed
$$
               a-b/2 > 0.12s,\qquad
                 (H+2t)\,2t/D<0.003t
$$
bound the margin in the $n$ direction and the cost of changing the
normal to $v$. The second scalar has the same signs on its own faces.
On the two remaining faces $m=\mp r_t e+o(1)$, whereas
$|(A+P)\cdot e|\le 2r_s+o(1)$. Thus the last signs are strictly
opposite as well. The intermediate value theorem on a box gives a
common zero, or equivalently one can deform the three scalars to
signed coordinate functions without a boundary zero.

At a zero $A+P=2m$ since $v,e$ are independent, and $P-A$ is
perpendicular to $C-B$. The two diagonal lengths are at least $H,D$
on late rows, contradicting area collapse. This excludes the
positive-interior case.

Therefore some $H_t$ is a segment. All smaller positive-width $H_s$
are parallel segments by the summand property. Through each point of
a smaller closed disk take a limiting subpath of the same fixed small
width. In at least one of the two directions it extends from that
point by at least half its length. Every subsegment is obtained as a
limiting traversal by trimming projections. The two sets of points
offering the respective directions for this fixed half-length are
closed by compactness and cover the disk. One contains a nonempty
open disk. Shifting slightly in the available direction gives an
open disk with a common positive centered traversal length, as claimed.

<a id="bands" name="bands"></a>

## Part 5. Four linked comparisons exclude bounded bands

Suppose the conclusion of Part 4 holds. Work on a common subsequence
on which the compact families of subpath images converge in each
closed ball of integral radius about the origin, increasing the
initial radius if necessary. The families of limits increase with
the radius. In particular the family of limits in a bounded region
is closed under Hausdorff convergence, by using a slightly larger
ball. All its members are realized on the common subsequence.
One can trim a horizontal limiting segment to any subinterval by
taking crossings on approximating paths and using closure.

Call $I\times J$ a **band** if $I$ is a nontrivial closed horizontal
interval, $J$ a nonempty open interval and $I\times\{y\}$ is a limiting
subpath for every $y\in J$. Rotate to make the direction in Part 4
horizontal. There is a band of positive width. We will show that
the supremum $W$ of all such widths in this direction cannot be
finite. This proves the empty-interior assertion for bounded limits.

The argument has three steps.

1. A nearly widest band yields a list of crossings joined at alternating ends. Their heights change in small steps but cover a fixed interval.
2. For four linked tests on crossings, a degree calculation forbids two joint sign patterns. A crossing can double back arbitrarily often.
3. Moving a crossing to the next one in the list preserves one of two incident signs. A three-dimensional intermediate value argument now requires one of the forbidden patterns.

### A list of crossings

Assume $W<\infty$. Translate and scale so that $[-1/2,1/2]\times J$
is a band and $W<1.05$. The transformation is fixed, so areas still
tend uniformly to zero. We first verify that every limiting subpath
with heights in $J$ and horizontal projection contained in either of
$$
         [-0.65,0.43],\qquad [-0.43,0.65]                 \tag{2}
$$
is horizontal.

Consider the first interval. If the heights straddle a level $y$
strictly, use a fixed contact $P$ approaching $(1/2,y)$, two
horizontal passages $B,C$ at nominal heights $y\pm h$ for a small
fixed $h>0$, and a passage $A$ of the given subpath between heights
on either side of $y$. In the three varying parameters impose
$$
  A_y+P_y-B_y-C_y=0,\quad
  B_x-\frac{A_x+P_x}{2}+\frac{(B_y-C_y)(P_y-A_y)}{2(P_x-A_x)}=0,\quad
  C_x-\frac{A_x+P_x}{2}-\frac{(B_y-C_y)(P_y-A_y)}{2(P_x-A_x)}=0 .
$$
The denominator is bounded away from zero and the horizontal
midpoint stays strictly inside the band. Thus for small $h$ each
scalar has opposite signs on its two parameter faces. At a common
zero the diagonals $AP,BC$ have the same midpoint and are perpendicular,
with lengths bounded below. This contradicts collapse. Reflection
gives the second interval.

The levels in $J$ offering the full first interval of (2) as a
horizontal limiting subpath form a relatively closed set with empty
interior, since its length is $1.08>W$. The same holds for the second.
Choose a closed interval of positive length in $J$ avoiding both,
with midpoint $y_0$. Begin on an actual crossing of $[-0.43,0.43]$
approaching level $y_0$ and follow the curve until the height reaches
an end of this closed interval. Such an exit must occur because the
limiting heights include all of $J$.

Here and below a crossing of a closed interval of abscissas runs
from one end to the other, strictly between them otherwise. All
successive crossings are taken, in parameter order. There are only
finitely many on a given curve by uniform continuity. Directions
alternate and between consecutive crossings the path stays short
of the opposite end. For example, from the start of a right-to-left
crossing to the start of the next crossing it stays at $x\le0.43$.

Until the height exit these crossings and intervening arcs stay in
$|x|<0.65$ on late curves. Indeed at a first failure take the part
from the start of the last completed crossing before the failure.
It lies in one interval of (2) and spans it. A subsequential limit
would be horizontal by the test above, giving an excluded level.
The same test shows that each crossing together with its following
turn, including a final unfinished step, has height oscillation $o(1)$
uniformly. Otherwise one could take a nonhorizontal limit in one of (2).

After a subsequence the initial and last complete crossings thus
span a fixed nonempty open interval of heights between their limiting
heights. Call it $J_0$. For any fixed horizontal window strictly
inside $[-0.43,0.43]$, take all its crossings between subcrossings
of those first and last complete crossings. These also have height
oscillation $o(1)$ on each crossing and each turn, since every
original crossing contains a crossing of the smaller window. All
turns are still in $|x|\le0.65$. We can select a consecutive list
running between any two prescribed levels inside $J_0$, up to $o(1)$
at the ends, staying between the levels up to $o(1)$ throughout.
Use a last visit near the first level before a first visit near the
second. We require no monotonicity inside the list.

### The four tests

Use the constants
$$
    q=1/\sqrt2,\qquad c=\cos(15^\circ),\qquad
    s=\sin(15^\circ),\qquad c-s=q .
$$
The nominal positions, with independent slots even where positions
agree, are
$$
    B=K=(0,0),\qquad J=(q,q),\qquad J'=(-q,-q),
$$
and
$$
    A_0=(-c,s),\quad C_0=(-s,c),\quad
    A_1=(c,-s),\quad C_1=(s,-c).
$$
Take the four tests $(X,Y;A,C)$
$$
  1=(B,J;A_0,C_0),\quad 2=(J,K;A_1,C_1),\quad
  3=(B,J';A_1,C_1),\quad 4=(J',K;A_0,C_0).
$$
Each is a rhombus of side one and area $\sqrt3/2$. The nominal
center abscissas in test order are
$$
                -s/2,\quad c/2,\quad s/2,\quad -c/2 .
$$
Indeed the diagonals are $XC$ and $YA$. In particular $B$ lies on
opposite horizontal sides of the centers in tests $1,3$, $K$ does
so in tests $2,4$, and $C_0$ in tests $1,4$, since $s<c/2$.
These three shared contacts form a spanning tree. Also $C_1$ works
in place of $C_0$, on the edge $2,3$.

Scale the configuration by a small fixed $\ell>0$, leaving its
horizontal origin at $0$ and placing all its heights strictly inside
$J_0$. In actual units take small windows about the resulting
abscissas, with radii $\delta$ times the weights
$$
\begin{array}{c|cccccc}
 \text{slot}&A_i&C_i&B&J&J'&K\\ \hline
 \text{radius factor}&1&0.5&0.60&1.45&1.45&2.10.
\end{array}
$$
First take $\delta>0$ sufficiently small compared to $\ell$, then
take the height errors sufficiently small compared to $\delta$. A slot runs along an actual
passage from one end of its horizontal window to the other, never
leaving that window. Backtracking is arbitrary.

### The count

Use
$$
 L=Y_x-X_x-C_x+A_x,\quad
 Q=|C-A|^2-|X-A|^2,\quad
 F=Y_y-X_y-C_y+A_y.
$$
Let $\beta$ be the degree modulo two of $L=Q=0$ together with the
two upper abscissas $X_x,Y_x$ prescribed at their nominal values,
restricted to $F>0$. Here “upper” just designates the first pair of
slots. Equality $F=0$ is impossible at a root by the area collapse
and the fixed positive nominal area. Without the restriction the
count is one by horizontal rank, so $F<0$ gives $1-\beta$.
We will prove that the four bits cannot be $(1,1,0,0)$ or $(0,0,1,1)$.

Whenever some tests are marked with desired signs, the two equations
$L,Q$ of each such test stay fixed. Other equations vanishing at the
nominal solution may be changed between any two supplements giving
full horizontal rank there. First pass to linear supplements and then
join them through linear supplements, flipping one unmarked sign
if necessary since we work modulo two. This is possible by extending
a basis of the marked rows. The nominal zero is isolated uniformly
under this homotopy by the invertible linear parts, so no root lies
on the boundary for small $\delta$ and then small height errors.
The unrestricted degree is similarly reduced to the ideal equations
on linear horizontal traversals, hence is one.

### The horizontal equations

Write $x,y,u,v$ for horizontal displacements of $X,Y,A,C$ and put
$$
        h=\frac{A_x-X_x}{Y_x-X_x}
                    \quad\text{at the nominal configuration}.
$$
For tests $1,3$ this is $h_-=-(\sqrt3+1)/2$, and for $2,4$ it is
$h_+=-(\sqrt3-1)/2$. The linearized equations $L=Q=0$ are
$$
       y-x=v-u=h(u-x),\qquad
       u=x+\frac{y-x}{h},\qquad v=y+\frac{y-x}{h}.                 \tag{3}
$$

We need the signed count when a single contact is held at a visit
to its prescribed abscissa. It is useful to do this calculation at
once for both the small windows and much larger ones.

### Changing the widths of the windows

Use the two horizontal steps $t=C_x-A_x$ and $p=X_x-A_x$.
At the reference heights, $L=Q=0$ says
$$
     Y_x=X_x+t,\qquad p^2-t^2=(C_y-A_y)^2-(X_y-A_y)^2 .
$$
The right side is nonzero. Keep the larger absolute horizontal
step on its original sign branch. On this branch the smaller
horizontal step $r$ can vary freely. Given $r$ and the abscissa
of any one slot, the other three abscissas are uniquely determined,
smoothly, with nonsingular derivative of the equations in those
three unknowns. The same holds at nearby heights. For nominal
heights the rhombus never flattens on this branch. In fact the
larger horizontal step belongs to the side with smaller absolute
vertical step. Thus the determinant of the two sides cannot vanish.
All steps used below stay bounded, so the area has a positive lower
bound for the fixed scale $\ell$.

Write $w_i$ for the weight of slot $i$ in the table. Give the four
windows radii
$$
                         D+\delta w_i,\qquad 0\le D\le 0.42 .
$$
They are always centered at the respective nominal abscissas. In
these windows use the degree for $L=Q=0$, one slot abscissa and
$r$ prescribed at nominal values, with the branch and sign
restrictions above. The branch is imposed by a strict sign on the
larger step. No root can reach its boundary. For nominal data
the system has a unique horizontal solution with full rank.
Prescribing a different slot in place of the first one leaves the
degree unchanged. One can interpolate the prescribed abscissa
linearly between the slots, since the coefficient of common
translation stays one and the ideal solution stays fixed. For
$D=0$ this gives the original count by the supplement rule.

Hold slot $i$ at any point of its passage. We can prescribe $r$
continuously as a function of its horizontal displacement so that the
three other outputs stay inside their windows with a uniform positive
margin, returning to nominal $r$ at zero displacement. To see this,
parametrize the ideal solutions locally by $A_x,t$. In slot order
$(A,X,Y,C)$ the derivatives of the abscissas in $t$ are
$$
                (\sigma_j)=(0,-1/h,1-1/h,1).
$$
In the same order choose constants $\lambda_i$ as follows.
$$
\begin{array}{c|rrrr}
 &A&X&Y&C\\ \hline
 1,3&-1&-0.46&1.35&0\\
 2,4&-0.66&0.60&0.74&0
\end{array}
$$
Direct substitution gives
$$
          |w_i+(\sigma_j-\sigma_i)\lambda_i|<w_j
                 \quad (j\ne i).
$$
For a displacement $z(D+\delta w_i)$ of the held slot, $|z|\le1$,
change $t$ by $z\delta\lambda_i$ in the ideal system and prescribe
the resulting $r$. The other displacements are
$$
  zD+z\delta\bigl(w_i+(\sigma_j-\sigma_i)\lambda_i\bigr)
                     +O(\delta^2/\ell).
$$
This gives a margin of at least $\kappa\delta$ for some fixed
$\kappa>0$, first choosing $\delta/\ell$ small and then the height
errors small. The estimates apply at every solution, by the explicit
horizontal equations evaluated at its actual heights.

The conditional degree in the three free parameters is therefore
constant as the held parameter moves. Its sign restriction cannot
change through a tie, since that would give a genuine rhombus with
area bounded below. Imposing the scalar abscissa target on the held
parameter shows that the common degree equals the four-variable
count. Here we use the degree composition rule. One may first
approximate the paths by polygonal paths retaining all strict margins
and avoiding the ties by compactness, with the prescribed abscissas
met transversely. Sum the conditional counts over the visits to the
target, of odd total multiplicity, and then use stability. The
same argument applies with several scalar targets. It applies also
at any specified visit before approximation since the conditional
degree is constant on the entire passage.

Consequently one may replace any one passage by any subcrossing of
a slightly smaller window without changing the count. Use a held
visit at the nominal abscissa common to both passages. Reduce all
four radii in steps smaller than $\kappa\delta/2$, replacing the
passages one at a time. The same estimates still apply during a
step, since the other windows have shrunk by less than the available
margin. This proves that **the count at $D=0.42$ agrees with the
count on small subcrossings at $D=0$** obtained by successive
trimming. We need only one choice of such trimmings for each slot,
made independently of its test. In particular, when $D=0$ and one
upper parameter is held at any nominal visit, we may prescribe the
other upper abscissa by the supplement rule. The count is exactly
the original single bit or its complement, according to the chosen
sign.

### Two tests sharing the lower variables

Work at $D=0$. Use the pair $1,4$ or $3,2$, with both $X$ parameters held at visits
to their nominal abscissas, or with both $Y$ parameters so held.
The degree for the four remaining variables with both signs marked
is the product of the corresponding individual counts.

For fixed $X$ one has $v=(1+h)u$ in (3). For $h_-$ take $u$ as
input. The output bounds for $|v|,|y|$ in units of $\delta$ are
$0.367,1.367$, strictly below $0.5,1.45$. For $h_+$ take $v$ as
input. The bounds for $|u|,|y|$ are $0.789,0.289$, strictly below
$1,2.10$.

For fixed $Y$ one has $v=u/(1-h)$. For $h_-$ take $u$ as input.
The output bounds for $|v|,|x|$ are $0.423,0.578$, strictly below
$0.5,0.60$. For $h_+$ take $v$ as input. The bounds for $|u|,|x|$
are $0.684,0.184$, strictly below $1,1.45$.

Thus in either case the two horizontal slopes, viewed in opposite
directions, compose to a strict contraction in absolute value.
The two tests together have full horizontal rank. In each test
separately move its input parameter continuously to a fixed parameter
at the nominal abscissa, keeping its outputs free. All outputs are
interior for every input even after the small errors. At no stage
can the marked sign vanish since each test still uses true contacts.
At the end the two systems have disjoint outputs, so their degrees
multiply. For each one the degree is independent of the input.
Adding its scalar projection target and then changing the supplement
to the other upper abscissa gives exactly the single fixed-parameter
calculation. This proves the product assertion, including arbitrary
choices of signs.

### Full horizontal rank and the four bits

Use all four $Q$, three of the $L$, and prescribe $B_x=0$.
The remaining $L$ holds by $L_1+L_2=L_3+L_4$. Write
$V=J_x$, $W=J'_x$, $a=A_{0x}$, $b=A_{1x}$ at the nominal values,
namely $(q,-q,-c,c)$ in the original units. The variation of $K_x$ is the sum of those
of $V,W$, and the lower steps vary by $dV,dW$ respectively.
The four squared equations give
$$
  V\,dV=a\,da=(a-W)(da-dW),\qquad
  W\,dW=b\,db=(b-V)(db-dV).
$$
Consequently
$$
    dW=\frac{VW}{a(W-a)}\,dV=2\,dV,\qquad
    dV=\frac{VW}{b(V-b)}\,dW=2\,dW .
$$
Thus the rank is full.

For every proper subset of the four marked tests the restricted
degree equals the product of their separate counts. Omit $L$ of
an unmarked test, which changes the full equations only by an
invertible row operation. For the empty subset the degree is one.
For one marked test use independent scalar targets
on unused variables. For two sharing a lower pair prescribe both
$X$ abscissas and apply the paired computation. For two sharing
one upper slot prescribe the three upper abscissas and use the
single fixed-parameter computation twice. In each case add scalar targets
on all unused variables.

For three tests prescribe the two upper abscissas of the one
sharing a lower pair with the missing test. The remaining pair
then has both $X$ parameters or both $Y$ parameters held at visits
to the corresponding nominal abscissas. Its conditional count is
the product just proved, independent of those visits. Summing now
over the two prescribed upper coordinates gives the remaining
individual count as a factor. These supplements have full rank by
the conditional computations.

Finally mark signs $+,+,-,-$. All four cannot hold because
$F_1+F_2=F_3+F_4$. Nor can all four opposite signs hold.
The sum modulo two of the restricted degrees over all subsets
of the specified signs equals the degree with all signs reversed.
This follows by partitioning the roots into their sign patterns.
If all four desired single counts were one, the fifteen proper
subsets would each give one and the full set zero, a contradiction.
The same applies with every sign reversed.

### Passing around a turn

Use the windows with $D=0.42$ for all eight slots, chosen strictly
inside $[-0.43,0.43]$ by taking $\ell,\delta$ small enough. Suppose
two successive crossings for slot $i$ turn on the right, so from a
nominal visit on the first to one on the second the abscissa never
goes below the left endpoint of its window and never exceeds $0.65$.
Assume the height stays sufficiently near the prescribed height all
along. **If $i$ is to the right of the nominal center of its test,
the bit of that test is unchanged**, with the other passages fixed.
The reflected assertion holds on the left.

To prove this, keep using the signed conditional degree with $i$
held, moving its parameter along the entire turn. For nonpositive
horizontal displacement use the prescription already proved. For
positive displacement $u$ prescribe
$$
                       r=r_*+\epsilon u/2 ,
$$
where $r_*$ is nominal and $\epsilon=\pm1$ is chosen to move the
neighbor along the smaller horizontal step to the left relative
to the held slot. Indeed, relative to that slot the two adjacent
horizontal offsets at ideal heights are a signed copy of $r$ and
a signed copy of the larger step. The larger one is negative
because the held slot is on the right of the center. Thus these
offsets are $-u/2+O(\ell)$ and
$-\sqrt{r^2+O(\ell^2)}=-u/2+O(\ell)$, respectively. The opposite
slot has their sum as its offset. The absolute abscissas of the
other slots are therefore bounded by $u/2+O(\ell)$, strictly
inside all three windows since $u\le0.65+O(\ell)$. Small height
errors preserve these margins. The two prescriptions agree at
zero. The same branch stays regular even when the smaller step
changes sign, and ties still require rhombi of uniformly positive
area. The two conditional degrees agree, proving the assertion.

For each of $B,K,C_0$ choose a list of consecutive crossings as
above between the nominal level minus $\eta$ and the nominal level
plus $\eta$, in either order. Take $\eta>0$ fixed so small that
all the levels are in $J_0$ and all preceding estimates apply with
height errors $2\eta$. Choose the remaining five crossings at their
nominal levels up to $o(1)$. The choices for different slots are
independent, even at $B,K$. Each list step preserves at least one
of its two incident bits, **the same one for every choice of the
other slots**, since the turn direction is fixed and the two roles
are on opposite sides. By the change of windows the two joint sign
exclusions apply to every choice from the lists.

### The grid obstruction

Write $\sigma$ for the four bits encoded as $2\beta-1$, negating the
last two so the forbidden patterns have all four signs equal.
In the three-dimensional grid interpolate $\sigma$ multilinearly
on each elementary box. At least one coordinate is fixed at $+1$
or $-1$ on the whole box, since its three independent row changes
affect at most three coordinates. Thus orthogonal projection of
the interpolation to the hyperplane $\sum z_j=0$ never vanishes.
Otherwise at the vanishing point every component would equal
the fixed bit, forcing the same at a vertex by convex averaging.

On the other hand the ideal signed residuals
$(F_1,F_2,-F_3,-F_4)$ vary with the three row displacements by
the incidence matrix of the spanning tree, of rank three onto the
hyperplane. Use one height per crossing. Consecutive offsets
differ by $o(1)$, and each actual height differs from its selected
level by $o(1)$. At each grid vertex each component
of $\sigma$ agrees with the corresponding ideal sign whenever
the residual exceeds the sum of the height errors in absolute
value. The unrestricted count for the test is one.
On the boundary of the grid at least one offset is at an extreme,
so the ideal linear residuals have norm bounded away from zero.
The interpolated bits there have positive dot product with the
interpolated ideal residual vector on sufficiently late rows.
Indeed components near zero contribute a vanishing possible loss,
while every component bounded away from zero has the correct sign
on every vertex of its box. The same holds after projection.
The two boundary maps are thus homotopic through nonzero maps.
The ideal residuals have nonzero degree by the invertible incidence
map and the opposite endpoints of each offset list. This is the
contradiction. In particular a bounded Hausdorff limit of a collapse
has empty interior.

<a id="local-interior" name="local-interior"></a>

## Part 6. Empty interior for arbitrary local limits

**Theorem 4.** Every local Hausdorff limit of a collapse has empty
interior. The curves may have unbounded diameters. This conclusion
also holds for arbitrary local limits of subsets of the curves.

We use the convention on local convergence in Theorem 2. In fact it
suffices that every point of an open disk is approached along the
whole sequence. If necessary take a further subsequence on which the
distance functions to the full curves converge uniformly on compact
sets. They are 1-Lipschitz and bounded on compact sets since the
curves meet a fixed ball. The zero set of the limit gives local
Hausdorff convergence in the stated sense, and still contains the
disk. This explains the assertion for subsets.

### Proof guide

1. [A band extending to infinity](#infinite-band). Localizing the
   supremum in Part 5 gives all finite horizontal traversals at
   every height of an open interval, after translating the curves.
2. [Three long traversals](#three-traversals). Suppose three actual
   traversals of $[0,R_i]$, with $R_i\to\infty$, stay in separated
   narrow horizontal strips. In the interior of this range the
   ordinate of **every** bounded-height subpath is uniformly close
   to an affine function of its abscissa. The slope is common to
   all the paths. The result extends almost to $2R_i$.
3. [Turns of arbitrary lengths](#flat-turns). A path cannot change
   height by a fixed amount if every portion on either side of a
   central line stays horizontal up to vanishing errors. This uses
   the four tests from Part 5. The lengths of different excursions
   may have unbounded ratios.
4. [Maximizing the common reach](#common-reach). Pick the longest
   interval on which three of five prescribed height strips have
   actual traversals, allowing a common tilt. The two preceding
   steps extend the control through the central line. They force
   three traversals on a strictly longer interval.

An actual traversal of $[a,b]$ means a subpath with abscissas in
that interval joining the two end walls. We orient it as needed and
can trim it to be strictly between the walls except at its ends.
Subpaths can reverse direction arbitrarily often. As in Part 5,
all degrees used below are modulo two. For a marked degree we
restrict to the indicated strict sign. In every application a tie
at a root would give a rhombus of area bounded away from zero,
and there are no boundary roots. Thus the degree is locally constant
in the auxiliary parameters, in particular constant on connected
sets of those parameters.

<a id="infinite-band" name="infinite-band"></a>

### 6.1. A band extending to infinity

Suppose the local limit contains a disk. Use Part 4 and the common
subsequence of families in Part 5. Fix an abscissa $x_*$ strictly
inside the horizontal interval of the first band and denote its
open interval of heights by $J$. In **every** nonempty open
subinterval $J'\subset J$, the supremum of widths of bands with
heights in $J'$ and $x_*$ strictly inside their horizontal intervals
is infinite.

Indeed, if this localized supremum were finite, normalize a nearly
widest such band as in Part 5. In the list of crossings there, replace
$0.43$ throughout by a fixed $r\in[0.43,0.5)$ so that $x_*$ in
the normalized coordinates lies in $(-r,r)$. Both enlarged test
intervals $[-0.65,r]$ and $[-r,0.65]$ still contain $x_*$ strictly
and have width greater than the supremum. The horizontal test works
with a smaller fixed margin since $r<0.5$. The same closed-set
argument and the rest of Part 5 now give the same contradiction.

For each integer $n>0$ the levels offering either $[x_*-n,x_*]$
or $[x_*,x_*+n]$ as a limiting subpath form a relatively closed
subset of $J$. It is dense by the localized assertion, so it is
all of $J$. The levels offering the whole left ray, in the sense
of every finite length, and those offering the whole right ray
are two relatively closed sets covering $J$. One contains an open
interval.

Translate the origin out along that ray sufficiently slowly and
use a fixed similarity. We obtain the following hypothesis for
the rest of the proof.

**Central horizontal traversals.** For each fixed compact horizontal
interval and each fixed $p\in(-10,10)$, there are actual traversals
of that interval at height $p+o(1)$ on the same sequence.

For this diagonalization take successively longer intervals on the
ray and finite nets of heights, first fixing a smaller open height
interval with compact closure. Approximate slightly longer limiting
segments so that the actual paths can be trimmed to the desired
walls. All motions of the frame apart from the fixed similarity
are isometries, so collapse is preserved.

#### Two elementary tests

If $A,P$ vary on a connected set of pairs in $|y|\le4$, with
$x_A+x_P$ bounded and $|x_A-x_P|$ bounded below by a positive
constant, then $y_A+y_P$ has oscillation $o(1)$ there. Otherwise
take a fixed $q$ strictly between two different limiting sums and
use central traversals $B,C$ at heights $q/2\pm1$. For fixed
$A,P$ count
$$
 x_B+x_C=x_A+x_P,\qquad
 x_B-x_C+(y_B-y_C)\frac{y_A-y_P}{x_A-x_P}=0,                \tag{6.1}
$$
marked by $y_A+y_P>y_B+y_C$. The two traversals can be taken long
enough to keep both targets interior throughout deletion of the
correction in the second equation. The unmarked degree is one by
the two scalar crossings. A tie would give common midpoints and
perpendicular diagonals $AP,BC$, both bounded below in length.
At the two chosen sums the marked degrees would be opposite.

We also use two facts about matching continuous scalar paths.
Between two traversals of the same interval there is a connected
compact set of equal-value pairs joining the two corresponding
endpoint pairs. If instead the first path has arbitrary endpoints
and its whole range is strictly inside the interval traversed by
the second, there is a connected compact set of equal pairs
projecting onto the entire first path. For the first assertion
approximate by piecewise linear traversals with strict endpoint
extrema, no constant edges and distinct interior vertex values
across the two paths. The equality curves have only the two
endpoint pairs as ends. For the second assertion the corresponding
generic approximation gives an odd number of ends at each end
parameter of the first path and none at the ends of the second.
In either case take a Hausdorff limit of connecting arcs. We will
only need connectedness, not a monotone matching.

<a id="three-traversals" name="three-traversals"></a>

### 6.2. Three long traversals

Assume the central horizontal traversals. On $[0,R_i]$, with
$R_i\to\infty$, suppose there are three actual traversals each
within $0.001$ of one of three nominal heights in $[-1,1]$,
separated pairwise by at least $0.2$. Call these the comparison
strips and their traversals the comparison paths.

**Claim.** If $J_i=[d_i,e_i]$ with $d_i,2R_i-e_i\to\infty$,
there is a slope $k_i=O(1/R_i)$ such that every subpath with
abscissas in $J_i$ and $|y|\le4$ has oscillation $o(1)$ in
$y-k_i x$, uniformly. No hypothesis on long negative abscissas
is needed.

#### Returning to the same extreme

Let $A$ be any subpath in $|y|\le4$ with abscissa range $[l,r]$
where $l,2R_i-r\to\infty$. If both endpoints lie within a fixed
horizontal distance $H$ of the same extreme $u\in\{l,r\}$, their
heights differ by $o(1)$.

Write $\Delta_i$ for the absolute height difference. Fix an integer
$N$ and for $k=1,\ldots,N+1$ take a traversal $T_k$ of
$[l/2-k,r/2+k]$, alternating between two comparison strips. Write
$D_k$ for the spread of ordinates at all its visits with
$|x-u/2|\le k$. We will show
$$
                  \Delta_i+D_k\le D_{k+1}+o(1)
                 \qquad(1\le k\le N).                      \tag{6.2}
$$
Since the $D_k$ are bounded independently of $N$, summing and
then letting $N$ tend to infinity gives the assertion.

Take $B$ on $T_k$. All pairs of either endpoint of $A$ and any
of the specified visits of $B$ lie in a single connected set
where $|x_A-2x_B|$ has a fixed bound depending only on $H,k$.
For $u=r$ clip $x_A,2x_B$ to $[l,\max(l,r-H-2k)]$. The indicated
visits share the upper clipped value and both paths attain the
lower one. For $u=l$ clip to $[\min(r,l+H+2k),r]$ with the roles
reversed. The clipping error is bounded.

To connect two visits of one path paired with the same visit of
the other, use the intervening portion of the first path. From
the specified visit on the second path go to the first attainment
of the other extreme of this portion. Split the intervening portion
at an attainment of that extreme. Match both pieces to the chosen
second path by the first scalar matching fact in Section 6.1.
The connected sets of equal clipped pairs meet at their common
extreme pair. A constant portion needs no motion on the other
side. Exchanging the roles connects all the desired pairs.

For each such pair $A,B$ use $C$ on $T_{k+1}$ and $P$ on a
sufficiently long fixed central traversal at height $p+o(1)$.
Count
$$
 \begin{split}
 x_C&=x_A-\sqrt{(x_A-x_B)^2+(y_A-y_B)^2-(y_A-y_C)^2},\\
 x_P&=x_C+x_B-x_A ,
 \end{split}
$$
marked by $y_A-y_B+y_P-y_C>0$. Since $x_A-2x_B$ is bounded
and $l\to\infty$, the first target is $x_B+o(1)$ uniformly.
The two targets are interior and deleting the vertical terms
gives total degree one. At a tie the parallelogram has
$|A-B|=|A-C|$, with $AP$ tending to infinity and $BC$ bounded
below by the strip separation.

Among the indicated pairs the spread of $y_A-y_B$ is exactly
$\Delta_i+D_k$ by independence. At them every root has
$|x_C-u/2|\le k+1$. If (6.2) fails with a fixed margin, pass to
limits of the extreme values. For a suitable fixed $p\in[-8,8]$
the smallest $y_A-y_B+p$ is then strictly below the entire range
of the relevant $y_C$ and the largest strictly above it. The
marked degree would take opposite values on the connected set.
This proves (6.2).

#### Common displacements

On every interval $[a,b]$ with $a,R_i-b\to\infty$ the terminal
minus initial height of a traversal in $|y|\le4$, oriented from
left to right, is independent of the traversal up to $o(1)$.
For bounded length this follows from the preceding return
assertion. Otherwise assume $b-a\to\infty$ and take comparison
traversals $B,C$ in distinct strips on $[a/2,b/2]$. Fix an actual
$P$ at abscissa zero tending to a chosen height $p\in[-8,8]$.
On $A$ traversing $[a,b]$ and on $B,C$ count
$$
         |B-P|=|C-P|=\rho,\qquad x_A=x_B+x_C,
$$
marked by $y_A+y_P>y_B+y_C$. As $\rho$ ranges from $a/2+5$ to
$b/2-5$, the middle abscissas are within $o(1)$ of $\rho$.
There are no endpoint roots, and the total degree is one by
deleting the vertical terms. A tie gives a rhombus because the
parallelogram has $|B-P|=|C-P|$, with the same diagonal bounds
as above.

At both ends of the continuation all three contacts are within
fixed horizontal distances of their respective end walls.
Their heights there are the corresponding endpoint heights up to
$o(1)$ by the return assertion. Consequently the displacement of
$A$ equals the sum of those of $B,C$ up to $o(1)$. Otherwise choose
$p$ between the distinct limiting endpoint values of $y_B+y_C-y_A$
to force opposite marked degrees.

Write $D(a,b)$ for any representative of this common displacement,
with $D(a,a)=0$. Bounded changes of the two abscissas change it by
$o(1)$, by trimming a traversal of the enlarged interval and using
the return assertion near its ends. Reversing the horizontal frame
within $[0,R_i]$ simply negates the corresponding displacements.
Below, after such a reversal we use these already established facts
in the original physical coordinates.

#### Comparing an interior visit with the first visit

Take $u\in[a,b]$ with both $u-a,b-u\to\infty$. If necessary
reverse the horizontal frame so $u-a\ge b-u$. In each of two
comparison strips choose a traversal of $[a-100,b+100]$ and
inside it a main traversal of $[a,b]$. For this argument use
units in which the gap between the two nominal heights is one,
so each strip lies within $0.01$ of its nominal height. Write
$a,b,u$ in these units. The outer traversals have at least 50
extra units at each end.

In the lower strip take $A$ on the main traversal and $B$ on
the outer one. In the upper strip take $C$ on the main traversal
and $P$ on the outer one. Stop each at its first visit to $u+10$
to give four reference passages. In each strip all visits on
either reference passage within any fixed distance of $u$ have
the same ordinate up to $o(1)$. This follows from the return
assertion at the right ends, common displacements with bounded
endpoint changes, and the return assertion near the left end of
the outer traversal. Write $h_0,h_1$ for the two reference
ordinates. In particular these agree with the heights of the
first visits to $u$ on the two main traversals up to $o(1)$.

**Comparison.** On the two main traversals there cannot be
visits within a fixed distance of $u$ with ordinates exceeding
their respective $h_j$ by fixed positive amounts. Nor can there
be such visits both below their $h_j$.

On the four reference passages impose
$$
 x_A+x_P=x_B+x_C,\qquad
 st=(y_P-y_A)(y_C-y_B),\qquad
 s=x_A-x_P>0,\quad t=x_C-x_B>0.
$$
Mark $F=y_A+y_P-y_B-y_C>0$. At a tie the two perpendicular
diagonals have lengths at least $0.98$. The count with supplements
$x_A=u,x_P=u-1$ agrees with that using $x_C=u,x_B=u-1$.
Keep the horizontal midpoint equal to $u-1/2$ and replace
$s=1$ by $t=1$ through
$$
                  (1-\lambda)(s-1)-\lambda(t-1)=0.
$$
At positive solutions both $s,t$ stay in $[0.98^2,1.02^2]$
by their product, so all contacts stay interior.

Now hold $A$ and write $x=x_A$. Prescribe $x_P=x-d(x)$ where
$$
 d(x)=
 \begin{cases}
  1/2,&x\le u-2,\\
  (x-u+3)/2,&u-2\le x\le u-1,\\
  1,&u-1\le x\le u,\\
  1+2(x-u),&x\ge u.
 \end{cases}
$$
Move $A$ through its **entire main traversal** with the other
three contacts on their reference passages. The marked degree
in $P,B,C$ is constant. Indeed $a-1\le x_P\le u-1$ by the
choice of orientation, and
$$
          t\in[0.98^2,1.02^2]/d(x),\quad
          x_C=x-d(x)/2+t/2,\quad x_B=x-d(x)/2-t/2.
$$
For $x\le u-2$ we have $x+0.7<x_C<x+1$ and $x_B>x-2$.
For $x\ge u-2$ both targets are within 4 of $u$. Thus none
reaches a wall. The unmarked degree is one by deforming the
product of the vertical gaps to one and using scalar crossings.

At $x=u$ this conditional count equals the four-slot marked
degree above by the degree composition rule of Part 5 on the
reference passage of $A$. At any selected visit of $A$ within
a fixed distance of $u$ all three other contacts are within
fixed distances of $u$, so $F=y_A-h_0+o(1)$. Apply the same
argument holding $C$ instead, exchanging $A,C$ and $P,B$ while
keeping the original mark. The product of the vertical gaps is
unchanged. Now the same common degree is determined by
$F=h_1-y_C+o(1)$. This proves the comparison, with no equality
of the two deviations required.

#### Additivity and equal adjacent increments

For all $u\in[a,b]$ we have
$$
                    D(a,b)=D(a,u)+D(u,b)+o(1).              \tag{6.3}
$$
If one gap is bounded this follows from bounded endpoint changes.
Otherwise use the preceding comparison. On each main traversal
the last visit to $u$ differs in height from the first by
$$
                      D(a,b)-D(a,u)-D(u,b)+o(1),
$$
using the initial and final subtraversals. A discrepancy in
(6.3) would give two deviations of the same strict sign. This
also proves the formula in the original orientation.

Let $m=(a+b)/2$. We next prove
$$
                       D(a,m)=D(m,b)+o(1).                \tag{6.4}
$$
The bounded-length case is immediate. Otherwise take two
comparison traversals of $[a,b]$ as before. In the original units
write $g$ for the gap between their strips and $\eta$ for the
larger strip thickness, so $g>\eta$. Take $A,C$ on the lower and
upper traversals up to their first visits to $m$. For $B,P$ on
these same two paths take the portions from the last $m-10$ to
the next $b-30$. The heights at their ends agree up to $o(1)$
with the heights at the last $m$ and the terminal $b$,
respectively, by the return assertion.

Hold $B$ at $m-10$ and move $P$ from $b-30$ to $m-10$, then
hold $P$ there and move $B$ to $b-30$. Put
$\ell=|P-B|$, $s=y_B-y_A$, $t=y_P-y_C$. In $A,C$ count
$$
    x_A=x_B-\sqrt{\ell^2-s^2},\qquad
    x_C=x_P-\sqrt{\ell^2-t^2},
$$
marked by $t>s$. The roots of the radicals are between
$|x_P-x_B|$ and $|x_P-x_B|+4$. Both targets therefore stay
between $a+6$ and $m-10$. The unmarked degree is one by the
two crossing signs on the respective faces. At a tie the two
translations coincide, giving a rhombus of area at least
$$
       g\sqrt{\ell^2-s^2}-\eta |x_P-x_B|
                     \ \ge\ (g-\eta)\sqrt{g^2-\eta^2}.
$$
Initially the lower output is near $a$ and the upper near $m$.
Finally they exchange these roles. Using the return assertion on
the initial halves and (6.3), $t-s$ at the first end is
$D(m,b)-D(a,m)+o(1)$ and at the other end is its negative up to
$o(1)$. This proves (6.4).

On any window $[a_i,b_i]$ with $a_i,R_i-b_i\to\infty$, put
$f_i(x)=D(a_i,x)$. All the sequential estimates just obtained
hold uniformly on subintervals, since a failure gives a violating
sequence. By (6.3) and (6.4),
$$
       \sup_{x,z}|f_i(x)+f_i(z)-2f_i((x+z)/2)|\to0.
$$
Subtract the affine function through the two endpoint values.
Every point is the midpoint of an endpoint and another point
of the window, so twice the supremum norm of the remainder is
at most that same norm plus the displayed error. Hence
$D(x,z)=k_i(z-x)+o(1)$ uniformly for $x\le z$. We may take the
window to contain $[R_i/3,2R_i/3]$, giving $k_i=O(1/R_i)$.

#### All intermediate visits

Take an arbitrary traversal $A$ of $[l,r]$ in $|y|\le4$, where
$l,R_i-r\to\infty$. For a traversal starting at $(a,h)$ write
its deviation at $(x,y)$ as $y-h-k_i(x-a)$. Use a common window
for the affine slope containing all the intervals in this argument,
including the half-scale intervals with their fixed buffers.

Suppose $A$ has a positive deviation bounded below at a visit with
$x_A=v$. Both distances to the end walls tend to infinity after
extraction, by the return assertion and affine displacement. Use
three main passages, one from each comparison strip, with
$$
              a=l/2-10,\qquad b=r/2+10,\qquad u=v/2,
$$
each chosen inside a traversal of $[a-100,b+100]$. On any of
them, near $u$, deviations from the affine prediction agree up
to $o(1)$ with deviations from the first-visit level. This holds
in either horizontal orientation by the affine displacement formula.
After taking limits of the maximal deviations at visits within
1 of $u$, at most one limit can be positive, by the two-strip
comparison above. Use two passages with nonpositive limits as
$B,C$.

For fixed $p\in(-10,10)$ take $P$ at abscissa zero tending to
height $p$. Move $A$ over its traversal and count (6.1) in $B,C$
with the same mark. Both middle abscissas are within $o(1)$ of
$x_A/2$, so the degree is constant and the total degree one.
At $x_A=l$ both middle visits are near their left walls and have
deviation $o(1)$. At $x_A=v$ both have deviation at most $o(1)$.
The linear terms in $k_i$ cancel by the abscissa sum. Thus
$y_A-y_B-y_C$ at the selected visit exceeds its value at the
initial wall by a fixed amount, uniformly over the roots. All
these values are in $[-8,8]$. Choosing $p$ between the two limiting
thresholds gives opposite marked degrees. For a negative deviation
use two passages with nonnegative limiting minima.

This gives affine control on each traversal, including arbitrary
backtracking between its ends. Finally take two comparison
traversals of $[d_i/2-10,e_i/2+10]$. They are uniformly affine
up to $o(1)$ by what was just proved. The same fixed-$P$ test
now works for any subpath over $J_i$, since at a root
$y_B+y_C=k_i x_A+\mathrm{const}+o(1)$ uniformly. Two different
limiting extremes of $y_A-k_i x_A$ would force opposite degrees
for some $p$. All intervals on which the affine displacement
formula is needed, including their fixed enlargements, fit in
a common window with diverging margins in $[0,R_i]$. This proves
the claim of Section 6.2.

<a id="flat-turns" name="flat-turns"></a>

### 6.3. Turns of arbitrary lengths

We now need only collapse, with no assumption about horizontal traversals.
Suppose subpaths $T_i$ of the curves stay in $|y|\le1$ with one endpoint
below and the other above a fixed nondegenerate open interval $\mathcal J$.
Assume the following condition in coordinates that may depend on $i$.

For every fixed $K>0$, **every subpath of $T_i$ lying in $x\ge-K$,
and every subpath lying in $x\le K$, has ordinate oscillation $o(1)$,
uniformly.**

These assumptions are incompatible. The abscissas need not be
bounded, even after rescaling the vertical range to one.

#### A barrier from three longer excursions

Suppose a portion crosses a height interval $I$ inside $\mathcal J$ in
$|x|\le S_i$. Suppose three other contacts of $T_i$ have heights
$b,c,p$ in a compact subinterval of $\mathcal J$, possibly depending on $i$,
with $|b-c|$ bounded below and $b+c-p$ inside $I$ with fixed positive
margin. If all three contacts have $x\ge S_i+100$, this is impossible.
The same holds with the abscissas negated.

Indeed each supplies a traversal from 0 to $S_i+100$ at its height up
to $o(1)$. Follow the path back from the contact until $x=0$,
which it must reach by the hypothesis and the endpoint heights,
then trim. For $A$ on the first portion, take $P,B,C$ on these three
passages and impose
$$
 x_P=10+|x_A|,\qquad
 x_B+x_C=x_A+x_P,\qquad
 x_B-x_C=-\frac{(y_A-y_P)(y_B-y_C)}{x_A-x_P}.
$$
The middle abscissas lie within 1 of $5+\max(x_A,0)$. All horizontal
targets are interior, and the total degree modulo two in $P,B,C$
is one by deleting the last correction and using the three scalar
crossings. The degree marked by $y_A+y_P>y_B+y_C$ is constant, since
equality would give a rhombus with one diagonal at least 10 and the
other bounded below by the vertical separation of $B,C$. The
opposite strict signs at the ends contradict constancy.

#### Heights with controlled neighboring excursions

Fix $C_*=100$. In every fixed small cell $[v-h,v+h]\subset \mathcal J$ there
is, on all sufficiently late paths, a contact of height $z$ in that
cell and absolute abscissa $S$ such that
$$
          |y-z|\le\tau\quad\Longrightarrow\quad
          |x|\le S+C_* \quad\text{on }T_i,\qquad
                         \tau=h/1000 .                      \tag{6.5}
$$
Moreover $S$ can be taken to tend to infinity.

Start with a contact of largest absolute abscissa $S_0$ at heights
in $[v-h/10,v+h/10]$. It tends to infinity by the hypothesis,
applied to a traversal of that height interval. Whenever the current contact fails (6.5),
choose one within $\tau$ in height whose absolute abscissa has
increased by more than $C_*$. This process is finite by boundedness
of each individual path. We show it cannot leave the cell, so it
must stop at a contact satisfying (6.5).

Suppose the chain leaves at the upper end. With $d=0.105h$, it comes
within $\tau$ of the heights $v+jd$ for $j=1,\ldots,9$.
Even the first specified level is more than $\tau$
beyond the starting height and the last is inside the cell. Color
each specified level by the sign of the chosen abscissa, whose
absolute value is greater than $S_0+C_*$. Some three distinct
indices $j,k,j+k$ have the same color. Here is an elementary check.
If 1 and 2 have the same color then 3 has the other color.
If 4 has the first color then 5 and 6 have the second, and the
relations $3+5=8$, $3+6=9$, $1+8=9$ contradict the coloring.
If 4 has the second color then $3+4=7$ forces 7 to be first,
and $1+7=8$, $2+7=9$ force 8 and 9 to be second. Now 5 and 6
must both be first by $3+5=8$ and $3+6=9$, impossible.
If 1 and 2 have different colors, then 3 has the color of 1 or
that of 2. In the former case $1+3=4$ forces 4 to be second,
$2+4=6$ forces 6 to be first, and $1+6=7$, $3+6=9$ force
7 and 9 to be second, impossible. In the latter case $2+3=5$
forces 5 to be first, $1+5=6$ forces 6 to be second,
$2+6=8$ and $3+6=9$ force 8 and 9 to be first, impossible.

The three contacts give the preceding barrier in the original
middle tenth, since their height combination is within $3\tau$ of
$v$. The lower exit is identical on reflecting the heights. This
proves (6.5).

#### Fitting the four tests

Use the four tests and their eight nominal slots in Part 5.
Their sign obstruction and all its strict estimates survive a sufficiently small common
rotation. For the rank assertions this follows from invertibility,
and the one omitted horizontal equation is still an exact linear
consequence of the other three. The formulas for the horizontal
linearizations are unchanged with the rotated nominal values.

Choose this rotation so the positive heights of $A_0,C_0$ are
proportional to positive integers $m,n$ with $m<n$. This is
possible by linear independence of the two nominal vectors. The
height of $J$ is then proportional to $n-m$ since $J=C_0-A_0$.
Keep the rotation small enough that all relative horizontal sides
of the slots are unchanged. Thus the required nominal heights,
after vertical translation and scaling, have the index pattern
$$
 \begin{array}{c|rrrrrrrr}
    &B&K&J&J'&A_0&A_1&C_0&C_1\\ \hline
    &0&0&n-m&m-n&m&-m&n&-n.
 \end{array}
$$

Take $N=100n$. We will find a progression of $N$ equally spaced
nominal heights $z_j^0$ with the following data at each height.
There is a contact $(S_j,z_j)$ with $S_j\to\infty$ and
$|z_j-z_j^0|\le\mu=\tau/1000$, and (6.5) holds there with the same
$\tau$ throughout. Here a common horizontal reflection is allowed.

Indeed, take a sufficiently long finite arithmetic progression of
centers in a fixed compact subinterval of $\mathcal J$ and use equal cell
half-width $h$ much smaller than the center spacing. Color each
center by the sign of its contact from (6.5) and the bin of length
$\mu$ containing the shift of the contact height from the center.
The number of colors is bounded by a fixed constant since
$\mu=h/10^6$. The finite van der Waerden theorem gives a monochromatic
subprogression of length $N$. Shift all its centers by the same bin
midpoint and reflect horizontally if necessary. This gives the data.
The subprogression, bin and reflection have only finitely many
possibilities. Pass to a subsequence to keep them fixed. The ratio of $h$ to the
spacing can be chosen arbitrarily small after the progression
length and color bound are specified.

Put $W=\min_j S_j$. Call a height small if
$$
                        S_j\le W+2NC_*.
$$
Every three consecutive heights include a small one. Otherwise,
start with a triple of larger heights and propagate in both directions.
The adjacent height on either side has $S$ at least the minimum
of the triple minus $2C_*$. Indeed for the right neighbor use
the last two heights as $b,c$ and the first as $p$. Their actual
combination is within $4\mu$ of the designated neighbor height.
Apply the same barrier on a traversal of its height interval of radius
$\tau$ about the actual contact height. By (6.5) the whole traversal
has $|x|\le S+C_*$. The left neighbor uses the first two heights
and the last. Fewer than $N$ propagation steps would force even
the minimum strictly above $W$, impossible.

In the middle $80n$ indices there are more than $20n$ small ones.
Divide these $80n$ indices into $20n$ quadruples, each of the form
$j,j+n,j+2n,j+3n$, by taking blocks of size $4n$ and grouping
equal residues modulo $n$. Two small indices in one quadruple
differ by $an$ for $a=1,2$ or $3$. Use these as the two variable
heights for $B,K$ and $C_0$, respectively. All other slots fit
the progression using the index pattern above multiplied by $a$.
Scale and translate the rotated configuration accordingly, with
horizontal translation zero. The two small indices can be fixed by
another subsequence.

Consequently each fixed slot $J,J',A_0,A_1,C_1$ has a contact
of abscissa at least $W$ within $\mu$ of its nominal height.
For each of the variable slots $B,K,C_0$, take a traversal of the
height interval of radius $\tau/2$ about its nominal height. On the
whole traversal
$$
                          |x|\le W+E,\qquad E=(2N+1)C_* .    \tag{6.6}
$$
The ratio of $\tau$ to the scale of the nominal configuration is
as small as needed for the strict estimates below. All the
configurations have scales bounded below by a positive constant,
and their coordinates can be kept in $[-2,2]$ by taking the
progression inside a sufficiently short interval.

#### Rows and their turns

To avoid confusing a horizontal radius with the slot $K$, denote
the large fixed master radius by $H=10^4(E+1000)$. Write $x_Z^0$
for the nominal **abscissa** of slot $Z$. Its master interval is
$$
              [x_Z^0-H-\delta w_Z,\ x_Z^0+H+\delta w_Z],
$$
with the factors $w_Z$ of Part 5 and $\delta$
a sufficiently small fixed multiple of the configuration scale.
Take the cell ratio above small enough that $\tau$ is
sufficiently small compared with $\delta$.

Each fixed slot can use a traversal from its left master wall to
abscissa $W$. Indeed the selected contact lies far to the
right, and one can go back to the last left master wall before
that contact by the flatness hypothesis. Stop at the first visit
to $W$ thereafter. This entire traversal is within $\mu+o(1)$ of
the nominal height. Its first left-to-right crossing of the master
interval is the fixed row of that slot.

For each variable slot list successive crossings of its own master
interval along the chosen height traversal. Start at the first
visit to either wall, then take successive first visits to the opposite
wall. For each crossing retain the passage from the last visit to
the starting wall before reaching the other one. There are finitely
many for each $i$ by uniform continuity. Initial and final fragments
without a complete crossing have ordinate oscillation $o(1)$,
since they stay on one side of a fixed wall. Thus the list is
nonempty and starts and ends within $o(1)$ of the two designated
heights. Each row is horizontal up to $o(1)$. Consecutive rows
together with the intervening portion constitute a **turn**, lying
between two visits to the same wall, entirely to its right or
entirely to its left. The whole turn is horizontal up to $o(1)$.
Its reach is the greatest $x$ on a right turn or the greatest
$-x$ on a left turn. Both are bounded by (6.6). Each of its two
rows can itself be used as the first crossing of a traversal
out to that reach, reversing the latter row and the intervening
path as necessary. Its extensions to all intermediate walls are
nested by first passage.

For every choice of rows take their bits on nested narrow
subcrossings as in Part 5, choosing these once
per row. The details of passing between narrow and extended windows
are given below. Here are the three consequences needed, for any
one of the tests. The horizontal side of a slot means its side
relative to that test's nominal center.

1. If a **left slot** changes across a left turn, its bit is preserved
   provided the opposite slot has a positive extension to $W-200$.
   The other two slots need only their master intervals.
2. If a **left slot** changes across a right turn of reach $S$,
   its bit is preserved provided all three other slots have positive
   extensions to $S+100$.
3. If a **right slot** changes across a right turn of reach at least
   $W-200$, its bit is preserved provided all three other slots have
   positive extensions to $W-200$.

An extension here always starts with the designated row. In
particular different occurrences at nearly the same height are
never substituted for one another.

#### Three changes of bit

Keep the five fixed slots as selected above. Test 3 involves only
one variable slot $B$, which is on its left. Its bit must change
somewhere along the list of $B$, since the two end signs of its
mark are strict and opposite. The three fixed height errors total
at most $3\mu+o(1)$, much smaller than $\tau/2$. By rules 1 and 2
such a change must be a right turn of reach at least $W-100$.
Select the two rows of $B$ there. Both are within $3\mu+o(1)$
of the nominal height, because the turn is horizontal up to $o(1)$
and a greater deviation would give the same strict sign on both
rows. In exactly the same way, test 2, with its left slot $K$,
gives a pair of rows of $K$ on a right turn of reach at least
$W-100$ on which its bit changes.

Now hold **one** of the selected $B$ rows. In test 1 the remaining
variable slot $C_0$ is on the left and opposite $B$. Its bit must
change somewhere as $C_0$ runs through its list. The height errors from
all other slots total at most $5\mu+o(1)$, still much smaller than
$\tau/2$. Again by rules 1 and 2 the change is a right turn, this
time with reach at least $W-200$. Select its two rows of $C_0$.

All six selected rows now have positive extensions to $W-200$.
Rule 3 applied in test 1 to the right slot $B$ shows that its
bit changes with $C_0$ independently of the choice of $B$ row.
In test 4 **both** $K$ and $C_0$ are on the right. By rule 3
this fourth bit is constant. Thus on the eight choices $\beta_1$ changes with the $C_0$ choice,
$\beta_2$ with the $K$ choice, and $\beta_3$ with the $B$ choice,
independently and with $\beta_4$ fixed.
This contradicts the exclusion of $1100$ and $0011$ in Part 5.

#### Transport through the windows

Here are details proving the three rules. They also specify how
the narrow subcrossings can be used simultaneously in tests with
different widths of extension.

##### Horizontal equations

In any test write its two opposite pairs as $R_j,L_j$,
$j=1,2$, the right and left slots in each. Use the horizontal
equations
$$
 x_{R_1}+x_{L_1}=x_{R_2}+x_{L_2},\qquad
 st=\kappa,\qquad
 s=x_{R_1}-x_{L_1}>0,\quad t=x_{R_2}-x_{L_2}>0,
$$
where $\kappa=-(y_{R_1}-y_{L_1})(y_{R_2}-y_{L_2})$.
Keep the original sign of the mark $F$ from Part 5. Here $\kappa$
is uniformly positive and close to its nominal value, since all
vertical errors are small. A tie gives a
rhombus with each diagonal bounded below by its vertical separation.
This excludes ties even at very large horizontal displacements.
At the narrow windows these equations give the same marked count
as the original $L,Q$. On $L=F=0$ the perpendicularity equation
is the squared-length equation up to a fixed sign, by expanding the
dot product. On $L=0$ their horizontal quadratic parts agree up
to that same sign. Interpolate after correcting the sign. No tie
occurs and the same narrow-window estimates hold.

Use as supplements the nominal horizontal midpoint and the
nominal value of $s$. Equivalently prescribe the nominal abscissa
of any one slot and the nominal horizontal length of its diagonal.
Indeed one may first exchange $s$ for $t$ by the equation
$(1-\lambda)(s-s_0)-\lambda(t-t_0)=0$, as their product is fixed
at $\kappa$ near $s_0t_0$. The other changes are linear. All
contacts stay close to their nominal positions, well inside even
the narrowest windows. The narrow change from the supplements in
Part 5 is also valid by its horizontal rank argument.

If we hold one slot at abscissa $x$ and prescribe the positive
horizontal length $d$ of its diagonal, the opposite target
abscissa is $x-\epsilon d$ where $\epsilon=1$ for a right slot
and $-1$ for a left slot. The other two targets are
$$
                   x-\epsilon d/2\ \pm\ \kappa/(2d).        \tag{6.7}
$$
These target equations allow arbitrarily many visits at a single
abscissa.

##### Restriction of one slot

Suppose there is a continuous prescription $d(x)>0$, with the
nominal value at the nominal $x$, that keeps the other three
targets strictly within their windows as the held slot runs
through its whole passage. Its conditional marked degree in the
three free slots is then constant. Adding the held slot's scalar
projection at its nominal abscissa gives the four-slot degree by
composition, since the projection has odd crossing degree. In
particular the degree is unchanged if that one slot is restricted
to a subcrossing of a smaller window about the nominal abscissa.
The same argument through an actual turn equates the two endpoint
row counts if the other three passages are fixed. Constant degree
here follows by ordinary homotopy invariance on the sign-restricted
domain. The supplement $d(x)$ can be changed off the prescribed
abscissa without affecting the four-slot count.

##### Simultaneous growth of one or both sides

Start with symmetric radii $\delta w_Z$, and increase each right
or each left radius by a common nonnegative amount on that side.
At any such widths each slot can be held as above. Use the same
derivatives $\sigma_j$ and numbers $\lambda_i$ as in “Changing
the widths of the windows” in Part 5, evaluated for the rotated
configuration with unchanged $\lambda_i$. The strict inequalities
$$
                 |w_i+(\sigma_j-\sigma_i)\lambda_i|<w_j
                         \qquad(j\ne i)
$$
survive a sufficiently small rotation. They apply also to the
diagonal equations since the horizontal parts after elimination
of the common midpoint equation agree up to sign.

In more detail, take a held displacement
$z(D+\delta w_i)$, $-1\le z\le1$, with $D$ the common right
increment for $z\ge0$ and the common left increment for $z\le0$.
Along the nominal solution change the side step $C_x-A_x$
by $z\delta\lambda_i$ and prescribe the resulting horizontal
diagonal length $d$ in (6.7). The other displacements are
$$
        zD+z\delta [w_i+(\sigma_j-\sigma_i)\lambda_i]
                         +O(\delta^2/\ell)
$$
at the nominal heights, where $\ell$ is the configuration scale.
The same estimate holds with a further $O(\tau)$ error at the
actual heights by (6.7). Translation is exact even for arbitrarily
large common increments. For a right displacement the upper bound
is strictly inside the enlarged right wall and the lower bound is
strictly inside even the narrow left wall. The reversed assertion
holds for a left displacement. Thus all targets stay interior by
a fixed margin, also allowing sufficiently small independent
discrepancies in the increments.

Grow a common side along nested crossings in finitely many small
steps for each fixed curve, restricting one slot at a time. A nested family with a common
fixed left wall uses first hits of increasing right walls. The
other side is identical. For the initial passage from the master
windows to the narrow windows, choose successively nested crossings
at a sufficiently fine common mesh of radii, reducing both increments
from $H$ to zero. The same narrow choice for a given row works in
both its tests. The mesh can be chosen uniformly for the finite list
of configurations.

##### Rule 2

Let $i$ be the changing left slot on a right turn, with greatest
abscissa $S$. Increase the common right increment until the right
wall of that slot equals $S$. The other three right walls are less
than $S+100$, so use the given positive extensions, the same ones
for the two row counts. Use the two legs out to $S$ separately
as extensions of the two rows of $i$. Each count is unchanged.
The conditional prescription for slot $i$ above works through
the entire turn, equating the counts.

##### Rule 3

Now $i$ is a right slot and all four positive extensions are
available to $W-200$. Increase the common right increment to
$W-500$. We may take $W$ arbitrarily large compared with every
fixed constant including $H$. Again use the two outgoing legs
of the turn, one for each row count.

To move $i$ through the entire turn, use the preceding prescription
on the left of its nominal position. On the right, as the held
abscissa increases by $H/4$, increase $d$ continuously from its
nominal value to $D=4(E+1000)$ and then keep it fixed.
During this initial motion the other three targets have absolute
values below $H/2$ by (6.7). Indeed the correction $\kappa/(2d)$
is bounded by its near-nominal value and $D\ll H$. Afterwards
all targets are less than
$$
                         W+E-D/2+1<W-510
$$
by (6.6) and (6.7), and they are far inside the left walls.
Thus the conditional comparison through the whole turn is valid.

##### Rule 1

Here a left slot $i$ moves on a left turn and its right opposite
$j$ has a positive extension to $W-200$. Leave the other two
master windows unchanged. Extend the left radius of $i$ to
$D_i$ so that the wall is at the extreme of the turn. Extend
the right radius of $j$ to
$$
           D_j=\max\{H+\delta w_j,\ \min(D_i,W-210)\}.
$$
By (6.6) these radii differ by less than $H/10$. They can be
increased from the master radii in alternate small steps
maintaining this last bound, using the two legs of the turn
and one fixed positive extension of $j$.

At any such stage the one-slot restriction argument works for
either growing slot. On its unextended side take the master
prescription. On the extended side, for outward displacement $v$
from the nominal position give its opposite the outward displacement
$$
                            v'=\min(v,D_{\rm opp}-10)
$$
where $D_{\rm opp}$ is the current opposite radius on its extended
side. In (6.7) this means increasing $d$ by $v+v'$. The midpoint
changes by at most $H/20+5$ and $\kappa/(2d)$ remains bounded by
its near-nominal value. Thus the two unchanged master windows
contain their targets strictly. All counts agree with their
narrow counts, and the prescription for $i$ works through the
whole turn at the final radii. This proves rule 1 and completes
the obstruction.

<a id="common-reach" name="common-reach"></a>

### 6.4. Maximizing the common reach

We now return to the central horizontal traversals in Section 6.1.

#### A common scale

Take $L_i\to\infty$ sufficiently slowly. At each fixed height
$p\in(-10,10)$ there are actual traversals of $[-L_i,L_i]$ at
height $p+o(1)$. This follows by diagonalization over rational
heights. We also require that all subpaths over $[-L_i,L_i]$
in $|y|\le4$ have height oscillation $o(1)$ uniformly. For any
fixed interval this follows by fixing $P$ far to its right at
height $o(1)$, and using (6.1) with $B,C$ on
horizontal traversals at heights $q/2\pm1$, for $q$ strictly
between two different limiting heights of the subpath. Take the
two traversals long enough that all the corrected midpoint
abscissas are interior. A second diagonalization then gives the
requirement.

Use five labels
$$
                   -.4,\quad -.2,\quad 0,\quad .2,\quad .4
$$
and write $\eta=10^{-4}$. For a slope $t$ with
$|t|\le L_i^{-1/2}$ call a label $h$ available to distance $M$
on the positive side if there is a traversal of $[0,M]$ in
$$
                         |y-tx-h|\le\eta .                  \tag{6.8}
$$
Define availability on the negative side with $[-M,0]$.
Maximize $M$ for which at least three labels are available on one
side with **the same slope**. Compactness of endpoints and slopes
gives a maximum, allowing non-strict traversal walls and then
trimming the crossings. The maximum $M_i$ is at least $L_i$
on late curves. Reflect horizontally if necessary to take the
maximizing side positive, with slope $t_i$.

In fact $|t_i|L_i\le2\eta+o(1)$. Follow an available traversal
from zero to its first visit to $L_i$. It cannot first leave
$|y|\le4$ by the choice of $L_i$, and its height oscillation is
$o(1)$. Now apply (6.8) at both endpoints.

#### Extending through the central line

For use twice, suppose three labels are available to distance
$R_i\ge L_i/2$ on the positive side with a slope $t$ satisfying
$|t|=O(1/L_i)$. There is a corrected slope $t'$ with
$$
                         |t'-t|R_i\le .001                  \tag{6.9}
$$
for which every subpath in
$$
         -.79R_i\le x\le1.79R_i,\qquad |y-t'x|\le .9         \tag{6.10}
$$
has oscillation $o(1)$ in $y-t'x$, uniformly.

First rotate to the coordinates
$$
               X=(x+t y)/d,\qquad Y=(y-tx)/d,\qquad
                           d=\sqrt{1+t^2}.
$$
Notice $X=dx+tY$. There are three traversals from $X=1$ to
$X=.999R_i$ with $|Y-h|\le2\eta$. Also the original limiting
traversals are still available in every fixed central window.
Take $D_i\to\infty$ with $D_i=o(L_i)$. The central traversals
are available even in each fixed window about $X=10D_i$ since
$|t|D_i=o(1)$.

Apply Section 6.2 with origin at $X=1$. The gaps of the
labels are at least $.2$ and the strip errors are below $0.001$. We obtain a slope $k$ for which all subpaths in
$$
               D_i\le X\le1.9R_i,\qquad |Y|\le4
$$
have oscillation $o(1)$ in $Y-kX$. On an available traversal,
trimmed between $D_i$ and $.999R_i$, this implies
$|k|R_i\le 5\eta+o(1)$.

The same conclusion holds on
$$
                -.85R_i\le X\le6D_i,\qquad |Y|\le4.
$$
Indeed match any such path $A$ to a positive comparison traversal
$P$ in one of the strips by $X_A+X_P=20D_i$. The comparison
traversal may be trimmed from $12D_i$ to $.95R_i$, covering the
full target range in its interior. By the second scalar matching fact in Section 6.1, there is a
connected compact set of matches projecting onto the whole of $A$. On that connected set
$Y_A+Y_P$ is constant up to $o(1)$ by (6.1) with
central traversals about $10D_i$. Indeed $X_P-X_A\ge8D_i$.
Since $P$ has the already proved affine control, the conclusion
for $A$ follows.

Rotate once more by slope $k$, obtaining
$$
       X'=(X+kY)/\sqrt{1+k^2},\qquad
       Y'=(Y-kX)/\sqrt{1+k^2}.
$$
On the enlarged bounded-height regions under consideration
$X'-X=o(1)$. Every subpath of
$$
               -.8R_i\le X'\le1.8R_i,\qquad |Y'|\le1
$$
has $Y'$ oscillation $o(1)$. Otherwise a further sequence of such
subpaths would cross a fixed open height interval. With abscissa
$X'-5D_i$ it satisfies the hypotheses of Section 6.3 for every fixed
$K$, by the two preceding controls.
This is impossible.

The combined slope is $t'=(t+k)/(1-tk)$, which satisfies (6.9).
Since $X'=\sqrt{1+(t')^2}\,x+t'Y'$ and
$Y'=(y-t'x)/\sqrt{1+(t')^2}$, the last conclusion includes (6.10).
This proves the extension statement.

#### The two ends

Apply (6.10) with $R_i=M_i$, $t=t_i$, and write $t_1$ for the
corrected slope. Start at an actual contact with $x=0$ at height
$h+o(1)$ for each label. One can follow the curve in some direction
to a point outside the region (6.10), since there are also actual
contacts at $x=0$ tending to height 3. Up to the first exit
$y-t_1x=h+o(1)$ uniformly, so the exit must be through one of the
two walls of constant abscissa. Trim to the last zero abscissa
before this event. Thus each label is available with
slope $t_1$ either to $1.79M_i$ on the right or to $.79M_i$
on the left. Three labels on the right contradict maximality.
Hence at least three are available on the left.

Apply (6.10) in the reflected coordinates with $R_i=.79M_i$ and
initial slope corresponding to $t_1$. In the original frame the
resulting slope $t_2$ satisfies
$$
                         |t_1-t_2| M_i=o(1).
$$
Indeed by (6.9) any one of the three left traversals just obtained
is inside the second strip. It has oscillation $o(1)$ after
subtracting either slope, so use its endpoints. The two controls
therefore work with the common slope $t_1$ on their respective
abscissa intervals in $|y-t_1x|\le .8$.

Use Section 6.3 once more in coordinates
rotated by $t_1$, now centered at zero. It gives oscillation
$o(1)$ in $y-t_1x$ on every subpath with
$$
                 |x|\le1.35M_i,\qquad |y-t_1x|\le .7 .
$$
For each fixed $K$, subpaths on the right of the rotated line
of abscissa $-K$ obey the first control, and those to the left
of the rotated line of abscissa $K$ obey the second control.
The fixed margins cover the coordinate errors. This second
application avoids assuming that control on two overlapping
slabs automatically survives repeated visits to their overlap.

Following from the five initial contacts again, each reaches one
of the two abscissas $\pm1.35M_i$ in its strip (6.8) for slope $t_1$.
Three reach the same side. Since $|t_1|=O(1/L_i)$ this slope was
admissible in the maximum, a contradiction. This proves Theorem 4.

### Corollary. Uniform holes

There are absolute constants $c,\epsilon>0$ such that if
$M(\Gamma)\le c r^2$, every open disk of radius $r$ contains an open
disk of radius $\epsilon r$ disjoint from $\Gamma$.

Otherwise take failures with $c=\epsilon=1/i$ and move and rescale
the failing disks to the unit disk. This gives a collapse approaching
every point of that disk along the whole sequence, contrary to
Theorem 4.

The same assertion holds for any compact connected set $E$,
after decreasing $c$ if necessary. In fact $E$ can be approximated
in Hausdorff distance by Jordan polygons. Use a sufficiently fine
square grid in a bounded neighborhood. The closed grid squares
meeting $E$ form a connected family under edge adjacency, since
all squares at a corner are included if that corner belongs to
$E$. Equivalently, the different edge components would partition
$E$ into disjoint nonempty closed sets. Join the square centers
by a spanning tree of this graph, using straight grid steps.
The boundary of a sufficiently thin union of small squares at
the centers and narrow rectangular strips on the tree is a
Jordan polygon. This follows by adjoining one leaf at a time.
Its Hausdorff distance to $E$ tends to zero with the grid size.
By compactness, $M$ is upper semicontinuous at $E$ under such
approximation, since a convergent sequence of rhombi of area
bounded below has a nondegenerate rhombus as its limit. Apply the
assertion to approximations and pass to a limit of hole centers.

In particular every local limit in Theorem 4 is uniformly porous,
with the same constant $\epsilon$. In any fixed disk take a
subsequential limit of the centers of the holes. The limiting open
hole still misses the limit set since each of its points is eventually
strictly inside the corresponding holes.

Thus these sets have Assouad dimension at most $2-\alpha$ for an
absolute $\alpha>0$. Indeed subdivide any square of side $b$ into
$m^2$ equal squares, with $m>2\sqrt2/\epsilon$ a fixed integer.
Applying porosity to the inscribed disk gives a hole containing at
least one entire closed child square. At most $(m^2-1)^k$ squares
of side $b/m^k$ suffice after $k$ iterations. Taking $b=2R$ and
stopping at the first scale no larger than $r$ covers the portion
inside any disk of radius $R$ by $O((R/r)^{2-\alpha})$ disks of
radius $r$, for all $0<r<R$, with
$2-\alpha=\log(m^2-1)/\log m$.
