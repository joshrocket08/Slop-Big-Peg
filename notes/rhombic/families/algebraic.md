# Weak Rhombic Big Peg for algebraic curves and polygons

[Weak rhombic Big Peg](../README.md) · Geometric families · Research draft

**Theorem.** For every positive integer $d$ there is a $c_d>0$ with the following property. Let a Jordan curve lie in the zero set of a nonzero real polynomial of degree at most $d$ and enclose an open disk of radius $\rho$. Four of its points form a rhombus of area at least $c_d\rho^2$. Only the four vertices must be on the curve, in any order. Diameter, coefficients and angles are unrestricted.

This covers $N$ algebraic arcs of degrees at most $D$ by taking the product and $d=ND$. In particular it gives a constant $c_N$ for all simple polygons of at most $N$ sides. It also covers every fixed semialgebraic family of Jordan curves. In a Boolean description of a fiber take the product of the nonzero specialized polynomials. Off its zero set membership is locally constant and the curve has empty interior.

The constant is qualitative. Uniformity in $d$ would imply the unrestricted weak conjecture by polygonal approximation and compactness on each fixed Jordan curve.

## How the proof works

Suppose the supremal area $\mathcal M$ tends to zero after normalizing a largest enclosed disk to $B(0,1)$. Call this a collapse. At bounded positions the limiting boundary is a finite graph. The issue is that parts of a circuit may go arbitrarily far away.

* [I](#tails) proves a strip test. On each large transverse section, branches at mutual distance tending to zero have even total multiplicity. We prove more about the true nearby rows to use on thin turns.
* [II](#clip) cuts off the ends and extracts a simple circuit with trees. Its degree is odd. We give the short finish when all edges are straight.
* [III](#sa-tips) closes each curved turn far out. Local comparisons show that the degree contributed near these turns is even.
* [IV](#sa-horizon) handles configurations whose size is comparable with their distance to the origin.
* [V](#sa-section) isolates the bounded positive degree on the graph and returns it to genuine positions.

**Polygon route.** Read I using its affine shortcuts, then II. This route works directly with a sequence of polygons and [Chapter X](../../rhombic-big-peg.md#ch-x), with no choice of an algebraic one-parameter family. In particular the strip comparison and the closing argument for straight networks can be used independently. We give all references to Chapters [X](../../rhombic-big-peg.md#ch-x) and [Y](../../rhombic-big-peg.md#ch-y) by section.

For the general proof use semialgebraic decomposition, choice, dimension and one-variable monotonicity throughout. See [Tạ Lê Lợi, *O-minimal structures*, §2](https://maths.anu.edu.au/files/CMAProc43_Loi1.pdf) for the underlying definable results. The coefficient vectors and choices of Jordan subgraphs form a semialgebraic family. Indeed decompose the zero sets uniformly into a finite list of points and smooth open edges. A Jordan subcurve uses whole open edges by local openness and closedness there. Select the bounded connected subgraphs of degree two with all ends included, using the finite incidence lists. Disk containment is definable, for example by generic ray counting and clearance. Hence so is normalization. The inequality $\mathcal M<\epsilon$ is also definable by quantifying the vertices and an upper bound strictly below $\epsilon$. We may therefore take a one-parameter semialgebraic collapse $\Gamma_\epsilon$ with this inequality as $\epsilon\downarrow0$.

After any recentering and division of lengths by factors bounded below we still have collapse of the areas and bounded inradii. We use the local limit of boundaries on bounded windows, taking subsequences as needed. For a one-parameter family this is the zero set of the limiting distance function, truncated at one, by monotonicity and uniform convergence on compact sets. It is semialgebraic of dimension at most one, since we can normalize polynomial coefficients and take a nonzero limiting polynomial. For bounded side count simply take limits of each side, obtaining segments, rays, lines, points or empty sets. In a nontrivial limit there are no isolated points by connectedness.

Subdivide the curves into uniformly finitely many pieces monotone in both coordinates and in radius, cutting at all isolated radial critical points. On bounded windows these have convergent parametrizations after extraction, using the sum of the two directed coordinate increments as parameter. The moving parts of each limit are injective arcs. Add vertices at finite limiting ends and at intersections and ends of overlaps. Thus every compact inner interval of a resulting edge has a traversal by true paths up to uniformly vanishing errors. Nonzero local degree on any such intervals persists by interpolation, using a nearby true point for a fixed slot. In particular by X §1 three rays in an open semicircle with unequal successive gaps are impossible, as are four rays on four lines at successive $45^\circ$ angles. This applies also to the directions of the ends at infinity, by one more sufficiently slow dilation and avoidance of finitely many subdivisions.

At fixed sufficiently large circles, outside the last bounded turns, each end has a fixed traversal multiplicity. Indeed the radial endpoints of the pieces are bounded or tend to infinity. Each limiting terminal piece is a single graph in radius there by semialgebraicity, so the true radii parametrize convergent traversals on compact outer annuli. The intervening sectors have exterior sign. In the complement of the limiting graph they connect to arbitrarily large disks, so use a fixed compact path to a disk larger than the inradius bound. In particular the total number of exits in each direction is even. Signs throughout refer to eventual true interior or exterior off the limiting graph.

<a id="tails" name="tails"></a>
<a id="sa-strips" name="sa-strips"></a>

## I. Growing strips

Fix a direction and turn it to the right. The corresponding limiting ends are sublinear graphs with slopes tending to zero. Group them into **classes** by height difference tending to zero. We will prove that each class has even multiplicity. The proof rules out certain pairs on the true curves, at scales where one can still see their slopes.

### 1. Rows and curvature

Cut the abscissa axis in boundedly many places, depending on the curve, so that between cuts the boundary consists of ordered disjoint smooth graphs, called rows. Include the projections of vertical pieces as cuts. For polygons use all vertex abscissas. Write $D$ for distance to the ends of an interval. We use
$$
                       |f'|D\le C|f|                         \tag{1}
$$
with constant signs for height differences, slopes, slope differences and second derivatives $f$. This is immediate for affine rows.

For the general assertion each nonzero function on the list satisfies a polynomial equation of bounded degree in $x,f$ by semialgebraic decomposition. In the expansion in powers of $f$ the two largest terms have comparable absolute values by cancellation. Subdivide to fix their indices, make $f'$ monotone, and cut at real parts of all complex roots of nonzero coefficient polynomials in $x$. Then $|f|$ is comparable to a fixed power of a coefficient ratio in absolute value. On the interval of radius $D/2$ this varies by bounded factors by factorization. A difference quotient on one side gives (1).

Two consequences will be useful. Nonzero magnitudes in (1) remain comparable on compact relative subintervals, and vary by a relative $o(1)$ on distances $o(D)$ by integration. Also a function $s$ of bounded semialgebraic complexity with $|s'|D=o(1)$ uniformly on a subinterval has oscillation $o(1)$ there. Otherwise invert on a monotone piece of nonvanishing range on one half of the original interval. The distance $g$ of the inverse to the nearer end satisfies (1) after boundedly many cuts in that range. At the midpoint of a subinterval of length bounded below, $|g'|/g$ is bounded, impossible by the inverse derivative.

For two rows $a>c$ put
$$
                  w=a-c,\quad v=w',\quad H=\max(|a''|,|c''|).
$$
Call a sequence of tests regular if $w$ stays bounded below, $w/D\to0$ and both slopes tend to zero. Then
$$
                         v\ne0,\qquad DH=O(|v|).               \tag{2}
$$
For affine rows use the square on parallel segments. In general this also covers $H=v=0$ by the cuts. If (2) fails, pass to $|v|=o(DH)$ and arrange $|c''|=H$ by reflection. We can choose
$$
             w=o(d),\quad |v|=o(dH),\quad d=o(D),\quad Hd^2=o(w),
$$
since (1) gives $DH=o(1)$, $D|v|=O(w)$ and hence $Hw=o(1)$, $v^2=o(Hw)$.

Use upper abscissas $x\pm d'/2$ and lower abscissas shifted by $t=\zeta d'$, for $w/3\le d'\le d$, $|\zeta|\le2$. Compare the squared upper chord length with the squared distance between the first upper and first lower points, and the two directed vertical increments. A common equality gives a rhombus of area bounded below. The perpendicular gap is $(1+o(1))w$ by Taylor expansion using $d|v|+Hd^2=o(w)$. The first difference is negative on three faces and has two simple zeros at $\zeta=\pm(1+o(1))$ on $d'=d$ by small slopes. Thus the second difference has the same sign at these two zeros by degree on the rectangle. Yet there it equals $d(v-tc''(x)+o(dH))$, with opposite signs. This proves (2).

### 2. Active pairs and the missing height

At regular tests, after extraction for ratios, group with $a$ exactly the rows $b$ with
$$
                           |b-a|=O(w|v|),                    \tag{3}
$$
and similarly for $c$. The slope differences within a group are $o(|v|)$ by (1), so replacing either member preserves both groups. Their products partition the regular pairs. Call a pair **active** if both groups have odd size.

Here and throughout use letters $A,B,P,C$ in positive geometric order for a rhombus, allowing an orientation reversal in the auxiliary tests. A convenient way to test a missing ordinate at $X_P=x$ is to put $X_A=2s-x$, $X_B=s+\xi$, $X_C=s-\xi$ and solve
$$
  4(x-s)\xi+(y_B-y_C)(y_B+y_C-2y_A)=0,\qquad
  Y_P=y_B+y_C-y_A .                                           \tag{4}
$$
These are just perpendicularity and the remaining midpoint equation. We call $Y_P$ a marker. At $s=x\pm Kw$ for large fixed $K$ take $A,B$ on $c$ and $C$ on $a$. There is a unique root with $|\xi|\le2w/K$ since the product term is bounded by $4w^2$ there with derivative $o(w)$. Both diagonals stay bounded below. Thus $Y_P$ is forbidden to the true boundary, and by (2)
$$
                  Y_P=a(x)+(s-x-\xi)v+o(w|v|).                \tag{5}
$$
By varying $K$ this excludes all heights $a(x)\pm K w|v|$ over compact ranges of sufficiently large fixed multipliers. Reflect for the lower marker.

Consequently group membership is unchanged during any continuous motion through regular sections, using a fixed multiplier larger than the initial bounds in (3). This assertion assumes regularity at every sequence of intermediate tests. Also, if even one group is odd then
$$
                              w|v|=o(1).                      \tag{6}
$$
Otherwise every other row is infinitely far vertically from that group by (3). Just beyond the two extremes one can fit disks larger than the inradius bound missing the boundary. Indeed on fixed neighborhoods the group slopes tend to zero and larger distances to other rows stay relatively unchanged by (1). Both signs must be exterior, impossible for an odd group.

### 3. A maximal transition

Here is the precise version we need. For a semialgebraic collapse there is **no active pair at regular tests with $D\ge 2\tau w$**, where $\tau=\log(1/\epsilon)$. For polygons alone there is no regular active pair. We use subsequences freely when applying these statements.

Either assertion implies the claimed even multiplicities. Otherwise choose two successive odd classes bracketing interior sign, using even total multiplicity in the direction. The gap is bounded above since every intervening gap between classes has interior sign, and a diverging one would contain a disk larger than the inradius bound. On going slowly to infinity along the actual rows, all pairs across these lists are regular and their groups stay in the lists by (3). Some product of groups is odd. In detail one can take $x=\exp\sqrt{|\log\epsilon|}$ in the general case. All semialgebraic limit tests then agree with the iterated limits first in $\epsilon$, then in $x$, since polynomial signs are determined by their leading terms. Beyond the bounded cuts all other cuts are farther than any fixed power of $x$. The slopes on these sections tend to zero by monotone difference quotients from either side on the sublinear tails. This gives $D\ge2\tau w$. For a sequence of polygons take the abscissa to infinity sufficiently slowly compared to every diverging cut and reciprocal small slope.

We first describe what will be obtained from any active pair. Translate a cut to zero, orient the axis and divide lengths by a factor bounded below. On each of the two tails use large fixed sections $\pm M$, passing first to late curves, then to large $M$. We have the following conditions.

* On the left are incoming active rows $a,c$ with $v>0$, $a(-M)\to1$, $c(-M)\to0$ in this order of limits. Their width at $-M$ is at least one for every sufficiently large fixed $M$ and late curves.
* On either tail use all ends of the horizontal direction. They are rows of heights $o(M)$ with slopes $o(1)$. For pairs with gap bounded below, (1)–(6) apply with $D\sim M$. Thus
$$
                     |v|\le Cw/M,\qquad H\le C|v|/M .        \tag{7}
$$
All these estimates apply at fixed positive multiples of $M$, with comparable nonzero magnitudes in (1).
* No such active pair widening outwards can have width **strictly greater than one** for every sufficiently large fixed section and late curves, however small the margin.

**Affine construction.** After extraction take a maximal simultaneous list of interval pairs admitting regular active sections, directing each so $v>0$. Finiteness means no further pair can qualify along a subsequence. On its interval the maximum width is negligible compared with interval length $J$, since slopes tend to zero. Normalize all lengths by the largest such maximum. Keep intervals whose normalized maximum tends to one. Trim distance $T\to\infty$ at both ends so slowly that $T$ is negligible compared with each diverging normalized cut difference and $T$ times every small slope tends to zero. Divide once more by the largest remaining width $1+o(1)$ and use that maximizing interval with its right cut at zero and $c(0)=0$. The active groups persist up to the trimmed maximum and then to the left-tail tests at $-M$ by §2, since throughout the motion widths are bounded below in original units, the slopes tend to zero and the width-to-cut ratios tend to zero. For the approach to the tail take $M\to\infty$ sufficiently slowly with $M=o(T)$. This gives the first two conditions by affinity. A pair as in the last condition would be active in the original units at such a slowly diverging test. At twice the trim distance outward it is still active and even wider. Its normalized untrimmed maximum must tend to one, contradicting the trimmed maximum. This proves the construction for polygons. Continue at [§4](#comparison).

**General construction.** We call any parameter tending to infinity more slowly than every positive power of $1/\epsilon$ slow. For semialgebraic expressions in $\epsilon,\tau$, limits with $\tau$ slow agree with the iterated limits first in $\epsilon$, then in $\tau$, by testing against constants. Use the same convention for choices such as $2\tau$.

Direct the active pair on $(l,r)$ so $v>0$. Starting at the given section $x_0$, move right to the unique solution of
$$
                           r-x=\tau w(x).                     \tag{8}
$$
The pair stays regular and active. To verify this, as long as $w/D,|a'|,|c'|$ stay below a sufficiently small fixed $\eta$, the estimates $DH\le C'|v|$ and the marker exclusion for multipliers $[K,3K]$ hold for late curves, with $K$ fixed large enough for the initial groups. Otherwise tests with $\eta\downarrow0$ contradict (2) or (5). Up to a first stop the lists within $2Kw|v|$ stay fixed. In particular $w|v|=O(1)$ uniformly, since at a diverging value disks larger than the inradius bound centered at the two band edges would miss the boundary by (1), as in (6). Here $D\ge\tau w(x_0)$ and fixed small slopes suffice. Now $D v^2=O(w|v|)$ implies $v=o(1)$. On the right half $w/D\le1/\tau$, and on the left half
$$
                \frac{w(x)}{x-l}\le\frac{w(x_0)}{x_0-l}
                                       +\sup_{[x_0,x]}v .
$$
Both slopes remain $o(1)$ by the oscillation estimate of §1 applied with $DH=O(|v|)$. This rules out a stop and proves the assertion.

At (8) the distance to the other cut is also at least $\tau w$. Indeed $J=r-l\ge4\tau w(x_0)$, so $J/\tau^2\to\infty$ since $J$ depends semialgebraically on $\epsilon$ alone. Integrating $(w^2)'=2wv=O(1)$ gives $w^2\le J^2/(16\tau^2)+O(J)$, as needed.

Among all regular active pairs in either orientation with $v>0$ satisfying (8) and the other distance bound there, choose the largest width $W$. The list is finite. Work in its orientation. Before changing units,
$$
                          W\sim c\epsilon^{-\alpha},
             \qquad c>0,\quad\alpha\ge0 .                    \tag{9}
$$
Indeed $W$ is semialgebraic in $\epsilon,\tau$ after fixing the choice. Comparing its two largest polynomial terms as in §1 gives comparability with $\epsilon^{-\alpha}\tau^\beta$ for rational exponents, and the quotient has a nonzero limit by the slow convention. The candidate width decreases with $\tau$, so $\beta\le0$. When $\alpha=0$ use the positive lower bound. When $\alpha>0$ compare the widths for $\tau$ and $2\tau$. All regularity and group estimates hold uniformly in between, since any intermediate choice is slow. The distance traveled is at most $2\tau W=o(W^2)$, so integrating $(w^2)'=o(1)$ by (6) gives asymptotically equal widths, proving $\beta=0$.

Translate the right cut to zero and divide by $W$. Every other cut is at bounded distance or farther than every power of $\tau$ by (9). The maximum is attained at $-\tau$. Between there and any $-u$ with $u\to\infty$, $u\le\tau$, the width tends uniformly to one with the same positive slope difference and regular active groups. Indeed $-u$ lies between the tests (8) with slow parameters $u/2$ and $2u$, and its own parameter is slow. Use the intercept of the tangent to $c$ at $-\tau$ as vertical origin. Its slope tends to zero, and the Taylor remainder at $-M$ is bounded by $C(w(-M)-1)$ using $D(x)=|x|$ and (2) in the integral. This gives the first condition in iterated limits, by taking $M\to\infty$ arbitrarily slowly.

The local-limit facts in the introduction hold also in these coordinates. The limiting distance functions are semialgebraic by the iterated limit formula, and the finite radial and coordinate subdivisions can be made after changing origin. On fixed large annuli the horizontal ends are rows across the corresponding sections since no cut intervenes. The second condition follows as before by sublinear growth and monotone difference quotients.

Finally suppose a pair violates the third condition. Start at $M\to\infty$ so slowly that $M=o(\tau)$ and all tests hold, including the strict inequality. Move outward to $\tau^4$ on that cut interval. The preceding stopping argument applies again, using only its left-half estimate since the next cut is farther than every power of $\tau$. At $\tau^4$ the width is $O(\tau^2)$ by integrating $(w^2)'=O(1)$ in the new units from an initial value $w=o(M)$. Both cut distances are now at least $2\tau w$. Apply the motion to (8) in the outward direction, contradicting maximality. Grouping and regularity do not change under restoring the original units, since all these widths are bounded below in those units.

<a id="comparison" name="comparison"></a>

### 4. Comparing two lists of paths

We now use only the three conditions in §3 and the local-limit facts. From the incoming rows construct the marker $\alpha$ from (4) with $s=\min(x,0)-K$ and $K$ large fixed. For the lower marker $\gamma$ interchange $a,c$. In each fixed box they miss the boundary for late curves and are arbitrarily close to one and zero respectively on increasing $K$. Indeed all defining positions have abscissas $\le-K+1$, the ordinates are uniformly close to one or zero there, and (4) has its simple small root $|\xi|\le2/(x-s)$. The same works for all $s\le\min(x,0)-K$ on fixed compact ranges. By continuity the choices of ends above $\alpha$ and below $\gamma$ are unchanged as $s$ varies. Call them selected upper and lower ends. By (5) they include the incoming groups.

Clip on a large circle and join successive exits in pairs in each nonhorizontal direction by short circular arcs. They have even multiplicity, and the joins are far from the markers. Paths pair selected upper ends to one another and lower ends to one another, with any closed pieces discarded. We have through paths from left to right and returns to one side. They stay respectively above $.9$ or below $.1$ according to list. The pairing stabilizes along a subsequence by the annular description. Use large fixed sections first, then sufficiently large fixed truncation, then late curves.

**Signed comparison.** Take an oriented path in each slot, upper for $P,C$ and lower for $A,B$, with repetitions allowed. Give each horizontal end the sign of travel in increasing abscissa. Fix a generic large $p>0$, put $q=1/(4p)$ and use the four equations
$$
 \begin{array}{ll}
 X_P=x+p(y_P-y_A), & X_A=x-p(y_P-y_A),\\
 X_C=x-q(y_C-y_B), & X_B=x+q(y_C-y_B).
 \end{array}                                                   \tag{10}
$$
They prescribe the common midpoint abscissa $x$ and perpendicular directions. At $x=\pm M$ solve on one end per slot on that side and take the sign of $y_P+y_A-y_C-y_B$, weighted by the product of their passage signs. The sums on the two sides are equal.

Here is a direct degree proof. On the rays through zero in the limiting directions, (10) at $x=0$ forces each opposite pair to be zero under the weak height signs $y_P,y_C\ge0\ge y_A,y_B$. Indeed for opposite nonzero abscissas the slopes would fix $p$ or $q$, and at zero abscissas the ordinates must agree. Also, for any $x$, on adding the last height equality all four positions must coincide. A solution with both diagonals nonzero would dilate, so X §4 for generic direction requires the forbidden four lines. If just one vanishes, the two long ends must be on different lines with midpoint on a third, excluding directions along the lines. One linear relation fixes their ratio and hence excludes only finitely many more directions.

Count the degree of (10), written with the abscissas first, on the path product in the open set $y_P+y_A>y_C+y_B$. It is constant from $-M$ to $M$. Indeed division by the truncation radius excludes endpoints and artificial joins by the $x=0$ calculation, and hitting equality would give a true rhombus of area bounded below by vertical separation. At either fixed section keep both horizontal tails of each path frozen past a fixed large distance. Contract its remaining middle by linear interpolation to a bounded path with the same ends and height bound. No boundary solution occurs for $M$ sufficiently large. To see this, every unbounded position during the homotopy is asymptotic to a listed ray since the new middle is bounded. Thus all contacts are $O(M)$ by the $x=0$ calculation, which excludes any larger scale. At a height equality divide by $M$ to obtain a common position on a ray with abscissa $\pm1$. Its ordinate is zero by the height signs. All contacts would then be on frozen horizontal tails, already excluded. These arguments pass to late curves at each fixed truncation before taking larger truncations and sections.

In the contracted model all roots are on the indicated horizontal ends at abscissas $x+o(M)$ by sublinear growth. There is one root per end tuple with positive coordinate Jacobian in increasing abscissas, by contraction using the small slopes. Hence the weighted sums of positive indicators agree. This gives the sign identity too since every path has the same algebraic count of horizontal ends on each side.

For upper rows $u,b$ in $P,C$ and a lower row $l$ in both other slots put $w_u=u-l$, $v_u=u'-l'$. The unweighted entry is
$$
 J(u,b\mid l)=
 \begin{cases}
   \operatorname{sgn}v_u &\text{in the same group relative to }l,\\
   \operatorname{sgn}(u-b)&\text{otherwise}.
 \end{cases}                                                   \tag{11}
$$
Indeed the first sum is $u+l+p w_u v_u+o(w_u|v_u|)$ by (7), with $-q$ in place of $p$ for the second. Within a group take $p$ large enough to dominate all bounded offsets in (3), before taking $M$ large. In different groups separation dominates both error scales $w_u|v_u|,w_b|v_b|$ by symmetry of grouping. The same reasoning works with the two lists interchanged by reflection.

Consequently two through paths preserve the sign of their slope difference. With a fixed lower through path, two upper through paths preserve grouping, which is equivalent to agreement of (11) in the two orders. And a return touching a through group stays in it. Insert the return in either upper slot with a through path in the other. Each sign is unchanged between the return ends because their passage signs are opposite and their other side contributes nothing.

### 5. An outgoing group cannot be split

Suppose both incoming groups have through ends $u,l$, leading to $U,L$ on the right. By §4 the outgoing groups have odd selected size and $v_+=U'-L'>0$. Write $w_+=U-L$ at $M$. If an upper member $V$ was omitted, the upper marker separates it from $U$, so $U(M)=1+o(1)+O(w_+v_+)$ using $s=-M$ in (4). If the lower group is also split we likewise have $L(M)=o(1)+O(w_+v_+)$, hence bounded width. Otherwise its full size is odd and (6) applies. Either way
$$
                     w_+v_+=o(1),\qquad U(M),V(M)\to1 .       \tag{12}
$$
All these estimates hold at fixed positive multiples as well.

**Changing the marker.** We may use $u,l$ in place of $a,c$ to separate $U,V$. At $x=tM$, $s=-rM$ for fixed $t,r>0$ the original marker is
$$
                  a(s)+c(s)-c(2s-x)+O(v_-/M),                \tag{13}
$$
where $v_-=v(-M)>0$. Indeed $|\xi|=O(1/M)$ and (7) controls the sum displacement by the slope difference. Changing the rows costs $O(v_-)$ by (1),(3). If separation failed, the two ranges of markers as $s$ varies would be disjoint for every such $x$ by continuity and exclusion. Thus the displayed sum would vary by only $O(v_-)$ between any two fixed $r$'s.

This is impossible. Write $F(r)=a(-rM)$, $G(r)=c(-rM)$. From the near constancy in $r$ of $F(r)+G(r)-G(2r+t)$ we obtain
$$
               F'(r)+G'(r)-2G'(2r+t)=o(Mv_-).               \tag{14}
$$
Indeed each second derivative is $O(Mv_-)$ on compact subintervals by (7). Take a fixed difference quotient, pass to the limits, then decrease the step. Comparing $r=1/3$ with targets $2r+t=1,3$ gives $G'(1)=G'(3)+o(Mv_-)$. At $r=t=1$ this contradicts $|F'(1)-G'(1)|=Mv_-$.

**Moving the bisector.** Fix generic $t>2r>0$. At $X_P=tM$ vary $y_P$ from $V(tM)$ to $U(tM)$. Put $A$ on $l$ at $2s-tM$. Vary $B,C$ on the lower and upper through paths and impose (4) and $X_B+X_C=2s$. The degree modulo two in these three variables is unchanged from $s=-M$ to $s=rM$. At the two ordinate endpoints we would have genuine rhombi of area bounded below. Indeed $y_P-y_A=1+o(1)$ uniformly here, and the bisector
$$
       X=s-k(Y-m),\qquad
       m=(y_A+y_P)/2,\qquad k=(y_P-y_A)/(2(tM-s))             \tag{15}
$$
misses endpoints and artificial joins for sufficiently large truncation. Its direction avoids every ray direction, since $k$ is between positive multiples of $1/M$.

We verify below that at both sections only horizontal ends can contribute. Their abscissas are $s+o(M)$ by (15), and each through path has just one such end there. At $-M$ the unique candidate is the changed marker, so the count is odd. Indeed eliminate $y_P$ and the abscissa sum, leaving the simple small root of (4). At $rM$ there must therefore be a root as well. Now $|\xi|=O(w_+/M)$ by (15) and (12), so (7) and the group bound give
$$
         U(rM)+L(rM)-U(tM)-l((2r-t)M)=O(w_+v_+).              \tag{16}
$$
For fixed $t-2r>0$ the last row value cancels on differencing. Since $w_+=o(M)$ we obtain (14) with $F(r)=L(rM)$, $G(r)=U(rM)$, $v_+$ in place of $v_-$, and $t-2r$ in place of $t$. Generic parameters suffice by the same second derivative bound and approximation. This gives exactly the same contradiction. Reflection excludes splitting on the other side.

**The other ends in (15).** Use the limiting ends at fixed $M$ and then let $M$ grow. At $s=jM$, $j=-1,r$, we have $m\to1/2$ and $Mk\to1/(2(t-j))$. No bounded point can occur. A nonvertical end $Y=f(X)$ with limiting slope $d$ has $X=jM+O(1)$ and
$$
                      Y=f(jM)-d^2jMk+o(1)
$$
by (15). Two such ends must have opposite slopes by their ordinate sum. If nonzero, the limit of the sum of the two $f(jM)$ then fixes at most one value of $j/(t-j)$. A vertical end needs another vertical one, since its absolute height grows faster than $M$. Write their heights as $y\to\infty,2m-y$, their abscissas as $f(y),g(y-2m)$ with $f',g'\to0$. Then
$$
              (f(y)+g(y))/2=jM+o(1),\qquad
              (g(y)-f(y))/(2y)=k(1+o(1)).
$$
The product on the left has an extended limit by semialgebraicity and fixes $j/(2(t-j))$. These are only finitely many exceptions, including along a fixed positive $t-2r$.

If both initial groups have through paths we can now finish. The original two markers at $M$, using $s=-M$, have difference $w(-3M)+O(v_-/M)$ by (13). This exceeds one by the gain over $[-4M,-3M]$, at least a positive multiple of $Mv_-$ by (1). Thus $U,L$ give an active pair widening outwards above one, contrary to §3.

### 6. The remaining returns

Take an upper return between left ends $u<b$ in different groups relative to an incoming lower end $l$. Then
$$
                              u'>l'>b'                        \tag{17a}
$$
and no third group intervenes. Indeed at $x=-M$ use the marker made by $u,l$ with $s=x-Kw_u$. Continue it along the return with $s$ fixed for $x\ge-M$. In (4) the first two tested heights differ by order $w_u$ near $s$, and the lower height at $2s-x$ differs from its value at $s$ by $o(1)(x-s)$ by small slopes. This gives the simple root $|\xi|=O(w_u/K)+o(w_u)$ by substitution and differentiation. The marker height is $o(M+|x|)$, so it misses the nonhorizontal joins. Portions beyond the left wall apart from the initial and final horizontal strands can be cut off and joined on the wall above the marker. Indeed past the section there are only the monotone ends on the outer annuli, and nonhorizontal exits to the left on these paths have height $\gtrsim M$ there. All estimates are on fixed large truncations before passing to late curves.

Thus the marker has the same comparison at both ends. Equations (3),(5) give $u'>l'$, since the $b$ end is above it. Using $b,l$ gives $b'<l'$ and using any intermediate third group gives a contradiction. In particular a group can join only one other group. Reflect for lower returns.

We need one refinement when $u,l$ are in the original groups. No selected lower $d$ outside the group of $l$ relative to $u$ can enter its group relative to $b$. This holds also for unselected $d$ with $|d-l|=o(1)$. Indeed otherwise
$$
         g=|d-l|,\qquad |v_u|=o(g),\qquad
         g=O(w_b|v_b|)=o(b-u).
$$
Use the $u,l$ marker with $s=-M-K(1+g)$, replacing $A$ by a position on $d$ if below $l$, and $B$ if above. In the latter case $d$ remains separated from $u$ by selection or proximity to $l$. The same continuation works with horizontal correction $O((1+g)/K)+o(1+g)$, since $g=o(M)$ and (1) preserves the gap up to relative $o(1)$ over these offsets. At the $u$ end the difference $y_P+y_A-y_B-y_C$ is
$$
                      O(K(1+g)|v_u|)-(1+o(1))g<0
$$
by (7) applied before the replacement at the actual $\xi$. At $b$ it is positive, proving the refinement.

If §5 does not finish the proof, oddness gives a return leaving one of the initial groups, say upper. Write its ends as $u,b$ with $u$ in that group. For every $l$ in the initial lower group we have $u<b$ and (17a). A lower return leaving that group for $d$ would give $d<l$, $d'>u'$. Testing the upper return against $d$ and the lower against $b$ forces grouping in both, so
$$
                   u'-b'=o(d'-u'),\qquad d'-l'=o(l'-b'),
$$
impossible.

Partition the initial lower group by grouping relative to $b$. No selected outsiders enter by the refinement. Each lower return stays within one group by (17a), since all its members have slope greater than $b'$. An odd group thus has a through end $l$. Holding this path twice in (11) shows that neither upper group of $u,b$ can have a through end, by the return between them. They can return only internally or to one another, so the higher group is odd too. All its members are selected since $b-u$ dominates both group scales and $u$ is above the marker. Now $w_b|v_b|=o(1)$ by (6), so even an unselected lower member grouped with $l$ relative to $b$ would be at distance $o(1)$ and is excluded by the refinement. Thus $b,l$ are active. Their width exceeds $u-l=w(-M)+O(v_-)>1$ by the gain from $-2M$, and widens to the left. This contradicts §3 in the remaining case and completes the strip proof.

<a id="clip" name="clip"></a>
<a id="sa-finite" name="sa-finite"></a>

## II. The circuit and its degree

### 1. Closing a finite graph across infinity

Give every class of ends its own ideal vertex in the limiting graph. On a fixed large circle the limiting branches are transverse and cut it once each. The true interior intervals on these circles have lengths tending to zero, first going to late curves and then to large radii. Indeed the sectors are exterior and each class has even multiplicity by I. The small slopes give the same conclusion on transverse sections in each direction.

Clip the domain on circles of radii tending to infinity sufficiently slowly, taking the positively oriented boundary of the component containing $B(0,1)$. Transverse cuts give Jordan boundaries, without holes since the two complements have connected union. This loop consists of true passages and circular connectors of length $o(1)$. The connectors run counterclockwise and occur in circle order by planarity. Each goes to one ideal vertex, and the visits to each such vertex occur in one consecutive block in the list of connectors.

We obtain a fixed finite closed walk $w$ in the graph after extraction. At the cutoffs it approximates the clipped loop uniformly up to $o(1)$ after parametrization and pauses. Indeed take the finite monotone pieces of the introduction, adding vertices at their bounded limiting ends. At every fixed large cutoff the bounded pieces have convergent parametrizations, and the outer annuli just continue the same ordered list of limiting ends. Take a diagonal choice. At each ideal identify the points on the circle by linear interpolation of errors $o(1)$ on final portions of the terminal edges. This leaves all bounded pieces unchanged. The winding about the origin is one, so the walk has nonempty cyclic reduction.

Call a closed vertex-to-vertex interval **essential** if its reduced edge word is nonempty. We give the selection details, including one useful way to arrange competition between the two sides when the ends point in opposite directions.

* A minimal essential interval traces a simple circuit $Q$ with trees attached, with no tree at the closing vertex. Indeed in the universal covering tree of the graph, two distinct vertices of the lifted image projecting to the same vertex would give a shorter essential interval unless they are the endpoints. No other visit to either endpoint is possible for the same reason. They are leaves, and identifying them gives the assertion. Reverse the walk if necessary to orient $Q$ positively.
* If an essential interval occurs between visits of an ideal within its block, take a minimal one there. This uses at most one ideal and ends the selection. Otherwise replace the portion from first to last visit in **each** block by one connector at that ideal. These portions reduce to the empty word, so the winding is unchanged. Each replacement costs only $o(1)$ at the cutoff. Every ideal now occurs just once. The same shortening is available within the preceding minimal choice when needed, since any proper intervening return there reduces to the empty word.
* If there are two disjoint essential intervals, allowing shared endpoints, take a minimal one in each. Their terminal lists are disjoint blocks in circular order, with total unwrapped angular span at most $2\pi$ in the limit. Take a choice of smaller span, allowing zero for an empty list. In a tie at $\pi$ the two blocks run between the same opposite directions on complementary semicircles. **Prefer a choice whose circuit has no straight terminal ray in these two directions**, if available. In the tie both choices have finite closing vertices, since an interval returning to a unique ideal visit would use the whole walk.
* If there are no two disjoint essential intervals, use the whole walk. Its image is unicyclic. Indeed the walk complementary to a minimal essential interval reduces to the empty word and traces a tree, since otherwise two distinct vertices of its lift project to the same vertex. If the tree adds a cycle, take a path in it from the common base to a vertex of the first graph using an extra edge. Cut at that vertex in both walks. Both resulting intervals are essential, since their tree parts reduce to that same path up to direction and the other parts contain no such extra edge. This contradicts the choice. The reduced circuit is traversed once by winding.

Write $H$ for the selected graph and $Q$ for its circuit. When an interval was selected at a finite vertex $V$, close the true subpath by a segment tending to $V$. This is the **seam**. A cut at an ideal costs only a short connector at infinity and has no finite seam. With a seam, at every other finite vertex all incident germs are equivalent under the relation generated by consecutive visits. Indeed splitting that vertex into two or more classes would disconnect the tree obtained by opening $Q$ at $V$, yet the walk would still visit it all. Consequently a smooth scalar with nonzero derivatives along every incident ray and opposite signs on two of them has a genuine crossing on some passage there, on arbitrarily small fixed scales. This holds also after subdivision.

A finite path in $H$ joining two opposite cyclic contacts of a rhombus of side $L$ on $Q$ has length at least $2L$. In fact it contains a circuit arc through another contact. We will use this **length test** also for limiting tracks in fixed closed straight or curved intervals.

### 2. A degree that ignores all closing pieces

Use positive geometric order
$$
   A=m-he,\quad P=m+he,\quad B=m-kn,\quad C=m+kn,\qquad
   n=Je,\quad e=(\cos\theta,\sin\theta),\quad h,k>0 ,
$$
where $J$ rotates through $90^\circ$. Put $L^2=h^2+k^2$. A **section** is a continuous scalar negating under a cyclic shift of one slot. Its zero equation joins
$$
                 A+P-B-C=0,\qquad (P-A)\cdot(C-B)=0 .        \tag{17b}
$$
Use the average center, half diagonal lengths and normalized difference of the unit direction of $P-A$ and $J$ times that of $C-B$ to extend the frame slightly off these equations. At a seam prescribe positive sign if $A$ or $P$ equals $V$, negative if $B$ or $C$ does.

Count in positive cyclic parameter order on a positive Jordan circuit, modulo the free cyclic action. On a simple polygon (17b) with any section has degree one modulo two by X §3. We need the following extension to semialgebraic circuits, including those obtained by tapering turns at infinity.

**Curved circuits.** A cyclic placement on a fixed such circuit can degenerate only by shrinking to a cusp where both outward rays agree. A single vanishing diagonal at positive side is impossible by injectivity and order. Elsewhere one has a local strictly monotone projection, which precludes a cyclic parallelogram since its extreme vertices are opposite.

At a cusp take graphs $f<g$ over $x>0$, with slopes tending to zero. The gap $s=g-f$ has $s'\ge s/x$ near zero since $s'$ tends monotonically to zero at that end and $s>0$. Also $xf'',xg''\to0$ by monotonicity and integration. These estimates hold uniformly when opening the cusp by $f-tx,g+tx$ for small $t\ge0$, tapering that change off farther away. At cyclic placements shrinking there as $t\to0$ the long diagonal tends in direction to the tangent line, with vanishing short-to-long ratio. This follows from successive side directions for three contacts on one graph. For two per graph we have translated chords. If the ratio stays bounded below then the translating side has vertical component comparable to $L$. Hence the modified gap at one chord end of abscissa $x$ is comparable to $L$, so $L=o(x)$. On the span of the four positions the slopes on each graph vary by $o(L/x)$, yet the two slopes at $x$ differ by at least a positive multiple of $L/x$, contradicting equal chord slopes. Once the ratio tends to zero the chord directions give the long direction as well.

Take a generic angular section $\sin(2(\theta-\theta_*))$ nonzero on all cusp tangents and perpendiculars. At a cusp seam choose its overall sign positive along the tangent. This gives the seam sign at small cyclic placements using the cusp, since the cusp is extreme in tangent projection and both short ends project strictly between the long ends. This section has odd degree. Open the cusps slightly as above, losing no roots to zero, then approximate by inscribed polygons through all corners. With cusps open, strictly monotone projections persist in local charts during interpolation to sufficiently fine polygons, so no tiny placement occurs. Compactness and injectivity at the limiting embedded loops exclude other degeneracy. Thus X §3 applies by homotopy above a small cutoff. Every section of these same strict signs on sufficiently small cyclic placements has the same degree.

**Isolation and transfer.** At a turn of $Q$ through infinity use a simple tapered circuit $Q_R$ agreeing on larger and larger bounded sets, as specified in III. Suppose the section has only even extra degree on the modified circuits outside a fixed bounded window, and no cyclic roots on the unmodified $Q$ outside that window. In the absence of turns take $Q_R=Q$. Suppose also the union of positive root components in $H^4$ meeting cyclic roots on $Q$ is compact, bounded away from degeneracy and the seam. Here we use finite positions, without imposing cyclic order in $H$.

For a semialgebraic section there are finitely many components. Take an invariant isolating neighborhood of the indicated union with compact closure avoiding all other positive roots, degeneracy and the seam. It carries odd degree on $Q_R$ by subtraction. This is the same restricted degree on the cutoff realization of $Q$ from §1 since all relevant positions are bounded. Homotope in the cutoff graph to the selected walk, which retracts onto $Q$ with degree one. A root in the restriction cannot change parameter order because its positions are distinct. Now retain graph positions for the restriction and interpolate to the true pieces with the stated closures. Uniform closeness preserves boundary avoidance and a positive area lower bound by compactness. The order restriction can be used throughout as an open condition in parameter-time space. We obtain a rhombus missing all closures, since they escape or tend to $V$. This contradicts collapse.

### 3. Assignments on which roots can move

Throughout we prescribe signs, sometimes including zeros, on relatively closed semialgebraic parts of the positive placements. Write $D_\pm$ for the prescribed nonnegative and nonpositive sets, $D=D_+\cup D_-$. Extend by
$$
    \operatorname{dist}(\cdot,D_-)-\operatorname{dist}(\cdot,D_+)
        +\operatorname{dist}(\cdot,D)
                 (\lambda_1\cos2\theta+\lambda_2\sin2\theta) . \tag{18}
$$
Use ordered plane positions for distance, and just the parenthesis for empty $D$. Include all translates with alternating signs. This realizes exactly the requested signs and zeros on $D$. Generic parameters leave just finitely many roots on any prescribed finite list of parts of dimension at most one outside $D$. The parameter derivative never vanishes there, so the incidence has dimension at most two and its generic fibers are finite by semialgebraic dimension.

Apart from a remainder of dimension at most one, all positive placements in $H$ belong to the following finite closed assignments, with open-edge supports taken up to their ends.

1. **Parallel.** Four parallel lines, with nonzero level differences in both opposite pairs.
2. **Mirror.** One opposite pair lies on a common supporting line, the axis. Its other two contacts are reflections in it. Include any positions of $H$ on the prescribed axis.
3. **Conics.** In translated and rotated coordinates about $o$, with $\theta$ measured in those coordinates,
$$
 \begin{split}
  2xy=q\ \text{ on }A,P,&\qquad x^2-y^2=p\ \text{ on }B,C,\\
  m=r(\cos\theta,-\sin\theta),&\qquad
  h^2=r^2+q/\sin 2\theta,\qquad k^2=r^2-p/\cos 2\theta .
 \end{split}                                                  \tag{19}
$$
Here $r$ may be signed and a zero numerator means the term is identically zero by continuation. A zero constant assigns the corresponding slots to two **different** lines through $o$. One zero gives a **mixed** assignment. Two give a **fan** of squares on four lines at successive $45^\circ$ angles with $o$ on the circumcircle.

For straight edges this is X §4. In general take a finite smooth semialgebraic decomposition of the solutions with edge supports fixed. No two-dimensional patch can have a fixed slot, since independent variation of its two neighbors would put them on circles about that slot, with sums filling an open set. For center rank two apply Y §3 on a $C^{10}$ slice parametrized by the center. Opposite tangents are nonparallel there on open patches since the center has rank two, so the pairs are locally determined and there is no higher dimension. At center rank one, if a pair has rank two its tangents are parallel for independent choices, giving parallel supports. If both do, the midlines agree and we obtain case 1 or 2. Otherwise on a fiber one pair stays fixed while the other varies along its diagonal, giving a mirror. At rank zero independent motion of both pairs forces fixed perpendicular directions, again mirrors. These rank arguments apply on open patches of constant ranks, leaving lower-dimensional strata. The supports in the list are finite by polynomial factorization. One nonlinear support in (19) determines the center and axes up to finite choices.

**Intersections.** Different assignments meet only in finitely many positive placements, with two exceptions. Mirrors may have perpendicular axes at a common center. A mirror may also attach to (19), with one axis slot at $o$, the other on the assigned line through $o$. In axis coordinates the positions are
$$
           (0,0),\ (2a,0),\ (a,\pm k),\qquad
                 h=|a|,\quad k^2=a^2-p .                     \tag{20}
$$
Indeed in (19) two fixed slots leave only finitely many placements. With adjacent slots fixed use circles of the given side, and with opposite slots fixed the other pair cannot run on one line. Two conic descriptions with a continuum in common must thus share at least three supports, which determine the fourth and the assignment. Here we retain the line of each slot on a line pair. The same argument separates nonlinear and parallel assignments. For mirrors the axial slots would both be fixed on a conic assignment unless one assigned line equals the axis, giving (20). The line comparisons are those of X §4.

We prescribe nonzero signs at all ordinary finite intersections. Isolated residual roots cannot bridge disjoint relatively closed assignments. For parallel assignments split further by the connected closed intervals of the four slots and their order on the same line. A nontrivial cyclic shift cannot preserve their levels. We call the maximum distance of the four positions to the origin their norm.

### 4. Choosing mirror signs

We give the construction once for both routes. State signs in the convention that $A,P$ are on the axis, negating on interchange. At perpendicular intersections the two axial signs must be opposite. Without a seam simply use one generic angular sign on the mirrors, avoiding every axis and perpendicular.

With a seam the end directions lie in a closed semicircle. If both horizontal directions are present in this frame call every horizontal axis critical. Otherwise no axis is critical. Measure the center abscissa $x$ along an axis from the foot of $V$.

* On critical lines take positive sign through $V$, negative otherwise.
* Through $V$ mark exactly one noncritical line in each perpendicular pair. In the critical case mark a vertical line through $V$ even without a horizontal partner. On marked lines use the sign, including zeros, of
$$
                           |x|-\eta\min(1,h)                  \tag{21}
$$
for small $\eta>0$. Use positive on other lines through $V$.
* On remaining lines take negative sign at $x=0$, positive near both infinities. Choose opposite signs at perpendicular intersections respecting previous choices. In the critical case require positive sign on vertical lines also at any finite asymptotic height of a horizontal end different from $V_y$. This agrees with the horizontal choices. Interpolate with simple zeros at finitely many generic fixed abscissas.

In V we allow designated compact semialgebraic sets of centers on noncritical lines in the absence of critical lines. No two may coincide on perpendicular lines. Require negative sign on them on lines missing $V$, and avoid marking any through-$V$ line with $V$ designated. This is consistent since the perpendicular at a foot passes through $V$, and away from $V$ a through-$V$ line has positive sign at all perpendicular intersections. Take these sets empty for straight networks.

The seam signs hold since $|x|=h$ at an axial seam and $x=0$ at a reflected seam on a line missing $V$. There are no double-mirror zeros. Choose constant zeros away from projections of vertices, support intersections, conic centers and vertices, ordinary exceptional placements, critical values of projection on remaining open edges, perpendicular supports, isolated reflected intersections and all limiting finite projection values of ends. These are finite after subdivision into strictly monotone or constant projection pieces. Make the same exclusions on $0<|x|\le\eta$ in (21).

Consequently a connected mirror root piece has its reflected positions on fixed open arcs, at fixed positions for a constant zero, with one-sided limits in (21). Its axis is noncritical, so $h$ is bounded since otherwise the line supplies both rays at bounded center abscissas. An unbounded $k$ would require two opposite directions and hence a vertical axis in the critical case. Then (21) applies with $x\to0$, $h\to0$. Such a piece cannot contain cyclic starts, since the on-axis intervals of its two slots would meet, contrary to the length test. It has no attachments either. Indeed on any projected arcs diverging at zero take $\eta$ so small that $k$ is uniformly too large for (20), with $h$ bounded.

At an attachment the reflected arcs determine a single fan or mixed scheme by the exclusions. Each piece meets at most one attaching placement. Indeed $h=|x-x_o|$ where $x_o$ is the abscissa of $o$ on the axis, and for (21)
$$
                       |x|=\eta\min(1,|x-x_o|)
$$
has at most one solution on each side by contraction, none when $x_o=0$. The slots cannot exchange order. Thus no passage between different conic schemes is possible via a mirror. For an attached fan $k=|x-x_o|$ stays positive up to the ends of the piece. A nonconstant such attachment supplies a germ on the axis from $o$, since keeping the center slot fixed there would give only attaching squares.

**Mirror and fan compactness at bounded positions.** A mirror by itself cannot degenerate from a cyclic start. Collapse of the axial pair contradicts the length test. Collapse of the reflected pair could occur only in (21) with $x,h\to0$, already excluded. A fan with its mirror pieces cannot degenerate from a cyclic start either, by X §6. We recall the argument to specify exactly what enters. A shrinking fan would give the forbidden four rays at $o$, since a slot fixed at $o$ occurs at only finitely many attaching root scales. Only an axial collapse on an attached mirror remains. From a cyclic fan square the resulting tracks connect the initial axial pair via $o$ with total length at most $|A_0-o|+|P_0-o|\le2L_0$ by the circumcircle. Equality requires $o=B_0$ or $C_0$. Both perpendicular side segments to $o$ then occur, and the slot leaving $o$ in the fan gives a ray perpendicular to their internal bisector, forbidden by X §1. Starting on an attached mirror, escape of the same pair gives the strict bound $2\max(h_0,k_0)<2L_0$ by $k_0=|x-x_o|$. Escape of the other pair would give two moving center slots in the fan and two additional germs from their nonconstant attachments, again all four lines.

### 5. Straight networks, including the polygon conclusion

Suppose all limiting edges are straight. An ideal vertex is then a leaf because distinct straight rays in one direction have nonvanishing separation. Thus $Q$ is a finite polygon. We only need §2 on a polygon and §§3–4 for lines.

With a seam $H$ contains no full straight line through $V$. Such a line would contain a side of $Q$ since there are no other germs at $V$. Put the line at height zero with the interior above this side. At small $y>0$ the interior interval above the side has endpoints $a(y),b(y)$ on two fixed nonhorizontal edges. The width $d=b-a$ is affine with $d(0)>0$. Translate these points by $(\sqrt{d(y)^2-y^2},-y)$ onto the full line. Both translated abscissas vary since the square root cannot be affine. Avoid all subdivisions. This is a transverse test. Fix one upper position, impose equal upper heights and the horizontal parallelogram equation, then equal side lengths by joint lower translation with squared-length derivative of magnitude $2\sqrt{d(y)^2-y^2}$.

On each ordered parallel assignment take a constant nonzero sign at large norm. At most one slot can give arbitrarily large seams there. Indeed two such slots would be adjacent on the same interval through $V$, since opposite levels differ. Their separation would tend to infinity so their fixed order requires a full line through $V$. Thus one sign works.

On fans at large norm without a seam take the same angular sign as on mirrors. With a seam give positive sign for the pair containing the bounded slot. In detail, on an escaping sequence at least one slot stays bounded after extraction, since four escaping slots would supply the forbidden four lines at infinity. Then the other three escape, the axial direction tends to a listed line, and the sign of
$$
                    ((m-V)\cdot e)^2-((m-V)\cdot n)^2
$$
gives the stated choice, since after division by $h^2$ it tends to $1$ or $-1$ according to the bounded slot. On unbounded attachments the bounded slot is axial and the axis is noncritical. A critical axis would supply both its rays together with the two neighboring $45^\circ$ rays on one side, which do not fit in the semicircle. Thus the signs agree with §4.

Use (18) with these prescriptions, including ordinary intersections and all seams. All roots are bounded. Parallel placements have fixed nonzero opposite level differences, isolated roots are finite, and §4 gives nondegeneration on the remaining components meeting cyclic starts. The transfer in §2 proves the contradiction. This finishes the polygon route.

<a id="sa-tips" name="sa-tips"></a>

## III. Thin turns at infinity

### 1. Tips and exterior markers

Use the coordinates of an end, directed to the right. Each ideal of $Q$ joins two distinct end graphs $f_i<g_i$ with width $w_i=g_i-f_i\to0$. Call this a tip. Replace the upper graph past $R$ by
$$
                        f_i(x)+w_i(x)(3-2x/R),
                       \qquad R\le x\le 3R/2 ,
$$
ending both at their common point. For large $R$ this gives a simple circuit $Q_R$ with distinct rays at the new corners. In positive orientation it goes out on the lower graph and returns on the upper one. Tips in one direction occur in bottom-to-top order by cutting on a large circle.

After the block shortening in II §1 every tip has genuine **interior sign** between its walls off the limiting boundary. Between successive visits a null walk returns on the same branch it left, since it has no intermediate visit to that ideal. The true connectors in their order thus cover the range between the surviving entrance and departure, except for gaps between copies of the same graph. Between different limiting branches the order and signs persist on high transverse sections. All such gaps inside the tip therefore have interior sign. This applies to both choices in the tie of II §1, even if only one of their terminal visits lies on the circuit. The preliminary selection entirely inside one block may be excepted, since it uses at most one ideal and all subsequent tests requiring this sign involve several ideals.

We use (4) also on original limiting end graphs. Take $A$ on $a$ at $2s-x$, $B,C$ on distinct graphs $b,c$ at $s+\xi,s-\xi$. In the following situations, for sufficiently large $s$, the marker
$$
                     Y(x,s)=b(s+\xi)+c(s-\xi)-a(2s-x)
$$
has **exterior sign whenever off the limiting boundary**, provided $b+c$ is nonconstant.

* All three graphs have finite asymptotes, $x\le s-K$ with $K$ large fixed.
* The graph $a$ has finite asymptote, $x\le s/2$.
* The graph $a$ is a straight ray in the opposite direction, $2s-x$ on that ray and $x-s\ge s/2$.

Indeed in the first case (4) has a simple small root $|\xi|\le C/(s-x)$ by bounded heights and small slopes. In the other two, sublinear growth gives the same contraction with $|\xi|=o(s)$, since the product term is $o(s^2)$ with derivative $o(s)$ there. In all cases $B,C$ remain distinct. If a marker were interior at $x_0$, vary $s$ on a small interval of such markers. Continue to the left in the first two cases, to the right in the last. On each fixed compact rectangle the same formulas on true rows stay interior for late curves. The slopes are small by the subdivisions of I and a contact would give a genuine rhombus of area bounded below there. As $x$ goes to the indicated infinity the limiting markers converge uniformly to $b(s)+c(s)-a_\infty$. This contains an interval by eventual strict monotonicity, so a smaller fixed interval must have interior sign off the boundary at every sufficiently distant section. That contradicts I, since there are only finitely many interior gaps there and their total width tends to zero.

A useful consequence is the **straight-wall restriction**. If an interior-sign tip has a straight wall at height $\lambda$ then no other straight ray of a different level in that direction occurs anywhere in the original graph. Use the other wall as $b$ and the other ray as $a=c$. At fixed large $x$ the marker lies strictly inside the tip, varying toward $\lambda$, impossible by the exterior test and finiteness of the rows there. Moreover every end of a different finite level approaches it from the same strict side. Indeed use the straight wall as $b$ and that end as $a=c$. Then $Y-\lambda=c(s-\xi)-c(2s-x)$ tends to zero strictly on the side from which $c$ approaches its level. Only the side outside the tip is possible.

### 2. Two tips cannot approach parallelism too fast

Take two interior-sign tips in one direction, $i$ below $j$. Write $l=f_i$, $u=g_j$, $G=u-l$, $v=G'$. We claim it is impossible that
$$
                  v\ge0,\qquad Gv=o(\min(w_i,w_j)).           \tag{22}
$$
All tests in this section are at large $x$ on the original limiting rows. Nonzero semialgebraic germs there have power leading terms by comparing two polynomial terms and using monotonicity as in I. For a nonconstant leading power the derivative has the differentiated asymptotic by monotone difference quotients on $[x,(1+\delta)x]$ and then $\delta\downarrow0$. We can use (1),(2) on limiting rows by the iterated limits. Indeed on each compact tail interval first and second derivatives converge by monotone difference quotients, using the subdivisions of I. Any failure farther out would therefore give a failing sequence of regular tests on the true curves. In particular $|u''|+|l''|=O(|v|/x)$. When $G$ has finite limit both rows have finite limits. For $v=0$ they are horizontal. Otherwise integrate from infinity using the power of $G-G_\infty$ to get both slopes $O(|v|)$.

Here is a parity consequence of I. Suppose two height intervals of size $O(d)$ within $O(d)$ of $l,u$, respectively, have different signs at their two ends and those endpoints are at distance $\gtrsim d$ from every limiting row, where $d\to0$. Then $G|v|=o(d)$ is impossible. Indeed go slowly to infinity on the true rows as in I §3. The two lists have odd size. Across them the slope differences are $O(|v|+d/x)$ by (1). Hence the groups have vertical sizes $o(d)$ and none leaves its list, giving an active product. The choices can be made semialgebraically or at fixed fractions in the limiting ratios of the finitely many gaps.

If $G$ diverges, $G\sim c x^\alpha$ with $0<\alpha<1$, so $v\sim\alpha G/x$. In each class there is exterior sign above and below by I. The tip gives an odd list below a generic interior height at distance $\gtrsim w_i$ or $\gtrsim w_j$ from the class rows. All slope differences across the lists are asymptotic to $v$ since offsets inside the classes are $o(1)$ with derivatives $o(1/x)$. Thus (22) again keeps groups within the odd lists.

Take $G$ with finite positive limit. If $u+l$ is nonconstant we have $v>0$. In §1 take $b=l,c=u$, with $a=u$ for a lower marker and $a=l$ for an upper one. At $s=x+K$ these are
$$
                  l(x)-Kv+O(v/K)+o(v),\qquad
                  u(x)+Kv+O(v/K)+o(v)
$$
by the curvature bound and $|\xi|=O(1/K)$. Varying large fixed $K$ gives exterior intervals on the outer sides, with interior intervals on the other sides by (22). The parity consequence applies with some $d$ satisfying $v=o(d)$ and $d=o(\min(w_i,w_j))$ if we let $K$ grow slowly. Indeed one can use $K=d/v\to\infty$ with $K=o(x)$ and vary it by a fixed factor. The same Taylor estimate gives errors $O(v/K)+o(Kv)$, and one can choose heights away from the finite rows.

It remains to treat $u+l$ constant, including $v=0$. Here $u'=v/2$, $l'=-v/2$. The tip widths must be comparable. Otherwise take $w_j=o(w_i)$ by reflection and use $b=g_i,c=f_j,a=u$. Their first sum $b+c$ is nonconstant since $w_i-w_j$ tends to zero without vanishing. At $s=x+K$,
$$
     Y-g_i(x)=-w_j(x)-(K+O(1/K))(v+|w_i'|)+o(v+|w_i'|),
$$
using $w_j'=o(|w_i'|)$. Varying $K$ gives a nontrivial interval strictly inside the lower tip by (22), impossible.

Put $d=w_j\asymp w_i$. Use $b=l,c=f_j,a=u$, again with nonconstant sum. We get
$$
 Y-l(x)=-w_j(s)-(u(2s-x)-u(x))
                         +O((v(s)+d(s)/s)/(s-x)).
$$
If $d=o(xv)$ take $s=x+td/v$, $1\le t\le2$. Dividing by $d$ gives limit $-1-t$. If $xv=O(d)$ take $s=tx$, $2\le t\le3$. Using the powers of $w_j$ and $u_\infty-u$ the limit is
$$
                    -t^{-q}-b_1(1-(2t-1)^{-p})
$$
for $q,p>0$, $b_1\ge0$, taking $b_1=0$ for constant $u$. It is nonconstant by differentiation. Thus there is a whole interval of exterior signs of size comparable to $d$ within $O(d)$ below $l$. Reflect for the interval above $u$. Use the tips for interior signs and choose heights away from all limiting rows. The parity consequence at scale $d$ contradicts (22), proving the claim.

### 3. Degree of the modified turns

Near a far tip in a fixed direction, on placements with small side relative to norm, use a signed angular section with simple zero at a generic small positive angle $\theta$ relative to that direction modulo $\pi/2$. Use the representative with $P-A$ at angle $\theta$. At a zero the equations are (10) and the final height equality with $p=\tfrac12\cot\theta$ large, $q=1/(4p)$. We show that escaping cyclic roots in this regime use the modification and contribute even degree.

On a single tip no such roots occur. Three positions on one graph force the long diagonal toward the horizontal by successive side directions. With two on each, translated near-horizontal chords and the fixed angle rule out a vanishing diagonal ratio. The vertical component of translation is then comparable to the side $L$, hence so is the width over the $O(L)$ range of the contacts by small slopes. Its derivative on each smooth piece is negative with magnitude at least a constant times $L/x$ by the power asymptotic and the decreasing taper. Yet $f_i'$ varies by $o(L/x)$ there since $xf_i''\to0$. Thus chord slopes cannot agree. The joining point can be put on either graph.

With several tips the side stays bounded below by class separation. At the center abscissa $x$, up to $o(L)$ the heights are those of the corresponding original lower graphs, cyclically nondecreasing. Normalize relative heights by $L$. Four cyclically nondecreasing values with alternating sum zero are two adjacent equal pairs. They cannot all agree by (10). The lower pair must be $A,B$, the upper $P,C$, by the diagonal signs. Thus
$$
                   X_B-X_A=X_P-X_C=(p+q+o(1))G
$$
where $G$ is the gap at $x$ between reference graphs for the $A,C$ classes and $G\asymp L$.

If at least three classes occur, let $\delta$ be the sum of the two within-pair gaps at $x$ using one reference per class. Then $\delta$ is bounded below, $\delta=o(G)$, and the $A$ class is no higher than the $B$ class, the $P$ class no higher than the $C$ class. Consequently
$$
         0=y_A+y_P-y_B-y_C
             =-\delta+(p+q)GG'+o(\delta+G|G'|).               \tag{23}
$$
Indeed the slopes on the two reference graphs vary by $o(|G'|)$ over the relevant $O(G)$ span by (2), with zero variation when $G'=0$. The displacements within the pairs have error $o(\delta)$ by (1). Tapering costs $o(1)$. Each class choice excludes at most one value of $p+q$ by the limiting ratio in (23), so avoid this finite list.

On just two tips $i,j$ use $l,u,G,v$ of §2. The order and abscissas require $A$ on $l$ and $C$ on the upper wall of $j$. Before tapering, $B$ can be on $l$ or $g_i$, $P$ on $u$ or $f_j$. Put $\sigma,\tau$ equal to zero for the first choices and one for the second. For each sufficiently large center abscissa $x$ solve (10) on the four graphs. There is one solution per choice, with positive coordinate Jacobian in increasing abscissas by small slopes and contraction on offsets $O(G)$. As in (23),
$$
       y_A+y_P-y_B-y_C=(p+q)Gv-\sigma w_i-\tau w_j
                          +o(G|v|+\sigma w_i+\tau w_j).        \tag{24}
$$
Here $v$ cannot vanish identically by §2. Choose $p$ large enough to dominate every finite limiting ratio of a width to $G|v|$. Then no such zeros occur on the original tails. The number of positive signs in (24) is even. If $v<0$ there are none. If $v>0$ at least one width has bounded ratio by §2, so changing that bit has no effect.

Count now with $R/2\le x\le3R$ on the two tapered turns cut below at $R/4$, with $A,B$ in order on the lower one and $P,C$ in order on the upper. Any solution of (10) has abscissas $x+o(R)$ by sublinear growth, then vertical gaps $(1+o(1))G$ by the same equations and small slopes. It cannot use a lower endpoint, exchange order through collision or attain $x=3R$. At $R/2$ the count with positive final comparison is even by (24). Adjoining that comparison as a fifth equation gives even degree by boundary parity on the common zero set of (10), using small regularization if necessary. Eliminating $x$ gives precisely (17b) and the simple angular test locally at a positive solution. This proves the assertion.

<a id="sa-horizon" name="sa-horizon"></a>

## IV. Placements at the scale of the distance to infinity

### 1. The possible directions

Divide an escaping cyclic placement on $Q_R$ or on the unmodified circuit by its norm. The positions lie in the limit on the finite set of rays of $H$. For noncoincident limits there are only finitely many diagonal directions, retaining the long direction when one diagonal vanishes, by the homogeneous calculation in I §4. At sufficiently small positive side-to-norm ratios the only noncoincident limits are on one ray with a single nonzero diagonal. Indeed otherwise take a sequence of normalized patterns shrinking to a common nonzero position, where only one line is available.

Recall that three rays in an open semicircle must have equal consecutive gaps $\alpha$. Moreover $\alpha\ge\pi/4$. At angles $0,\alpha,2\alpha$, the two upper positions at height one have width $\cot\alpha-\cot2\alpha=\csc2\alpha$. For smaller $\alpha$ the horizontal shift $\cot2\alpha>0$ onto the first ray gives a transverse rhombus as in II §5. If a full line is present, on each side of it at most one further direction occurs. Two would have to make angles $\pi/3,2\pi/3$ by the three-ray test using both ends, again giving width greater than one and a transverse rhombus on the line.

Without a seam use the sign of a global generic angular section on the noncoincident patterns. With a seam distinguish the following cases.

* In an open semicircle there are at most three rays. A positive pattern needs three, with one opposite pair on the middle axis at $r\pm h$, $0<h\le r$, and the others at $(r,\pm r\tan\alpha)$ in axis coordinates. Indeed two on a common ray either are opposite, forcing reflection, or are adjacent on an extreme ray. In the latter case the width calculation just given leaves one position at the origin and gives the same pattern. With one diagonal vanishing the remaining endpoints are on one ray, or are on the two extremes with midpoint on the middle ray, giving the $h=0$ limit. Use positive sign for the middle axial pair throughout its family, and for the long pair in the one-ray case, negating on interchange.
* With both horizontal directions in the semicircle there is at most one other ray. There is no positive pattern. At a single collapse the remaining diagonal lies on the horizontal line or on the extra ray, by the midpoint condition. Give positive sign for the long pair on the extra ray. We treat the horizontal line below.

These prescriptions agree with the seam sign whenever a bounded slot is possible. Near coincidence use the angular equation of III §3 with the overall sign for each cone chosen to match the one-ray signs. The choices are compatible across a fixed small positive side-to-norm ratio by the first paragraph and compactness. More precisely take the angular prescription below that threshold, and at and above it the indicated signs near the corresponding noncoincident limits. In a small overlap band the signs agree on all sufficiently large cyclic placements. Any zeros escaping below the threshold have side-to-norm ratio tending to zero by the generic direction choice. Their degree is even by III.

### 2. Opposite horizontal ends and a finite seam

Suppose both horizontal directions occur in $H$. At a noncoincident horizontal limit write $A,P$ for the long pair with $P$ to the right. Thus $B$ is the lower short slot. Use an overall sign change for a cyclic shift. A tip has a **level** when its common limiting height is finite.

On the cyclic placements of $Q_R$ give positive sign for this long pair except in the following situation. Cut all horizontal tips at fixed large transverse sections beyond $V$. If $A$ lies beyond a left section and $P$ beyond a right section give **negative** sign, retaining positive when both tips have level $V_y$. This rule matches the preceding angular convention when all slots are far in one direction. It works also at a bounded seam on a short slot. Indeed such a seam requires the long pair escaping in opposite directions. In the exception both short slots would then tend to $V$ by midpoint and perpendicularity, impossible since they are separated on both sides in circuit order by escaping positions.

A change of sign is indicated only across a cut, say $X_A=-M$ on a leftward tip with $P$ escaping to the right. We show that no roots escape there on the original circuit and the transition has even degree on the modification. The tie choice in II §1 is useful here.

**When a cut can matter.** For bounded $X_A=X$, the abscissas of $B,P,C$ are $t+\xi,2t-X,t-\xi$ with $t\to\infty$, $\xi=o(t)$. The short slots are unmodified, since $P$ stops at $3R/2$. They are on distinct graphs $b<c$ of rightward tips. Indeed (4), with the left ordinate missing, gives
$$
        4(X-t)\xi+(y_B-y_C)(y_B+y_C-2y_P)=0 .                \tag{25}
$$
It has a unique small solution by sublinear heights and slopes $o(1)$, with $|\xi|=o(|y_B-y_C|)$. Thus the order is strict even at equal abscissas used for comparison of the graphs. The tip of $P$ is between their turns inclusively by cyclic order. Both walls of that tip can be used in this order. If $B$ is on its turn then $B$ is on the outgoing wall, and if $C$ is there it is on the returning wall.

For each such choice the missing ordinate $y_B+y_C-y_P$ has a fixed extended limit $\lambda$ independent of bounded $X$. Use the original walls first. The limit exists by semialgebraicity and its independence follows by differentiating (25), which gives derivative $o(1)$ for the ordinate in $X$. Changing the wall of $P$ or modifying it costs $o(1)$ by its vanishing width and the same implicit estimate. Consequently at generic large $M$ only a straight ray of height exactly $\lambda$ can meet the cut in escaping solutions. All other graphs meet each of the finitely many possible finite levels only finitely often in their tails.

**Competition at a straight cut.** If this ray occurs, the selected interval has angular span $\pi$. The other candidate in II §1 also has a straight horizontal tip ray by the preference there. It must go to the right by the straight-wall restriction in III §1, since the candidates have disjoint ideal lists. Its tip has interior sign by the same block argument. Thus every rightward branch of the selected circuit with finite level approaches its level strictly from the same side. And all divergent rightward branches of this circuit diverge to the same side, since its horizontal list is on one side of the competing tip in circular order. It follows that on our two short graphs
$$
                     |b'|+|c'|=O(|b'+c'|),\qquad b'+c'\ne0 . \tag{26}
$$
Indeed derivatives have eventual fixed signs. If only one graph diverges, its derivative dominates by the power asymptotics.

At $X=-M$ on the straight left ray set $y_A=\lambda$, and solve (4) with $x=2t-X$, $s=t$ for the missing height of $P$. For every sufficiently large $t$ it lies **strictly outside** the two original walls of the indicated turn of $P$. To see this hold $x$ fixed and vary $t$ slightly, using the same straight ray at $2t-x$. Implicit differentiation gives $\partial_t\xi=o(1)$ since $x-t\asymp t$, the heights are $o(t)$ and the slopes $o(1)$. Hence
$$
          \partial_t Y_P=(1+o(1))(b'(t)+c'(t))\ne0
$$
by (26) and relative stability of each nonzero derivative on offsets $o(t)$. If the height were on or between the walls we could therefore move strictly inside, off the finitely many other limiting rows. This contradicts the third exterior test of III §1 since $b+c$ is nonconstant.

**Counting.** Interpolate the sign change with a simple zero at the cut. For the count there take $R/3\le t\le9R/10$, $P$ on the entire tapered turn above $R/4$. At any candidate $t\le3R/4+O(1)$, so both short contacts use the unmodified graphs. The abscissa of $P$ fixes $t$ and the offset in (4) is unique and simple. The remaining height test on the single turn interval above $2R/3-X$ has equal strict signs at both ends by the preceding paragraph, hence even degree. The simple cut equation gives exactly this count and the ordering holds throughout at solutions. Different choices of turns and short graphs are disjoint for this test. Rotate for the other direction.

For clarity, the negative prescription requires **both** long slots on the indicated terminal pieces. A transition on their boundary has one bounded long slot and hence all three other slots far along the opposite direction as in (25). There is no transition on an extra nonhorizontal end. Thus where no placement meets a cut the two sign sets have disjoint neighborhoods locally on the placement space. At actual cut zeros use a simple signed abscissa difference. These prescriptions are relatively closed on the large positive cyclic placements and strict on the original circuit there.

### 3. A reflection restriction in the critical case

We record a consequence needed to compare these signs with mirror signs. With a finite seam and both horizontal directions in $H$, no cyclic horizontal mirror on the original $Q$ can have both reflected slots tending to the right. Indeed take their common large abscissa $t$. A long axial slot must escape to the right on a straight tip of height $\lambda$. If the reflected graphs $b<c$ at $t$ satisfy $b+c=2\lambda$ along a sequence, the identity holds on a tail. They cannot be on one turn, since it would be the tip at level $\lambda$ with one wall already straight. Thus there are distinct turns below and above that tip.

Replace $b$ by the other wall $\widetilde b$ of its turn and put $\delta=\widetilde b-b$. In (25) use those new short graphs and take $P$ on the straight ray. For bounded $X$ the marker for $A$ equals
$$
                             \lambda+(1+o(1))\delta(t) .
$$
Indeed $|\xi|=o(|\delta|)$ by (25), using $|y_B-y_C|=o(t)$ and small slopes. The sum $\widetilde b+c$ is nonconstant.

At every fixed sufficiently large $M$ this marker must lie between the walls of the straight tip at $X=M$ for all sufficiently large $t$. Here we use the consecutive order in the actual terminal block. The nearest preceding and following classes there, possibly on trees, have heights strictly below and above $\lambda$ at $M$. Between consecutive classes, from the last departure to the next first arrival, the intervening true path stopped at section $M$ stays bounded in the limit. Indeed there is no connector in between and outside the last bounded turns we have only monotone ends. Along that whole bounded path the marker stays uniformly close to $\lambda$ for large $t$. It cannot switch comparison signs between the ends, since a crossing with the true row construction at fixed $t$ would force a genuine rhombus of area bounded below. Thus the incoming wall of the straight tip is at most the marker at $M$ and its outgoing wall in the return direction is at least that marker. The block is not split at the seam since the two opposite horizontal directions bound the selected semicircle.

But the displayed height at $M$ varies strictly on a sufficiently late tail toward $\lambda$ and never equals it there. It must take values strictly inside the tip off the boundary, contrary to the second exterior test of III §1. This proves the restriction, equally to the left.

### 4. Parallel assignments with a seam

On an ordered tuple of intervals in a parallel assignment which admits a cyclic placement, all arbitrarily large seams demand the same sign. As in II §5 the only issue is a full line through $V$, with two adjacent slots on that line. The other adjacent slots lie on a common parallel support by the midpoint condition.

Put $V$ at zero on the full line and take the interior side of the circuit near $V$ to be $y>0$. On small positive sections the interior interval above that side has endpoints $a(y)<b(y)$ smooth after restriction, with $d=b-a$ bounded below. Indeed one can use the tapered circuits with arbitrarily distant cutoffs, as each sufficiently small positive level misses all finite limiting heights of horizontal ends and hence has finite intersections stable under remote tapering. Put $\delta=\sqrt{d^2-y^2}$.

As in II §5 translate the two endpoints by $(\pm\delta,-y)$ onto the full line. If both abscissas vary for either choice, avoid finite subdivisions to get the same transverse test. Thus for each shift one of them is fixed. If the fixed translations use different endpoints, write them $a+t\delta,b-t\delta$, $t=\pm1$. They are distinct since $d-2t\delta$ cannot vanish identically near zero. Interchange left and right if necessary so the first is not $V$. Since $d-2t\delta$ is constant, $d$ has a positive finite limit and $b'=y/(2d-t\delta)$.

Hold $A=(a,y)$ fixed. Near $D=(a+t\delta,0)$ use $B=(b(y-D_y),y-D_y)$, $C=D+B-A$ on the other lower interval. The gradient in $D$ of $|B-A|^2-|D-A|^2$ at the candidate is
$$
                        2(-t\delta,\ y-db') .
$$
The second coordinate is nonzero and the ratio to the first tends to zero. Choose $y$ so that the derivative is nonzero on all incident rays and the varying $C$ avoids vertices. The line supplies both derivative signs, so II §1 gives a true crossing. The two parallelogram equations first solve simply for $B,C$ given $D$ and the remaining test is strict and opposite at the two ends of this crossing. Thus the degree on the three intervals is nonzero, again impossible.

It follows that the same endpoint is constant in both shifts, so one of $a,b$ is constant and $d(y)=\sqrt{d_0^2+y^2}$ with $0<d_0<\infty$. The circuit meets the line only in $[a(0),b(0)]$. Indeed between two circuit positions on the line the intervening segment belongs to the circuit by the unicyclic property. All inward translates of compact inner portions must be in the chosen interval for small $y$. The remaining circuit stays on the interior side, since even a change of sides at an ideal of height zero would use the terminal vertex of a full ray and extend this segment to infinity.

Now a cyclic placement with its two upper contacts on one unbounded interval of height $c>0$ in $H$ is impossible. Take that interval to extend rightward. The lower separation is $c\le L\le d_0$, so the left upper abscissa is at most
$$
             b(0)-L+\sqrt{L^2-c^2}\le a(0)+\sqrt{d_0^2-c^2}.
$$
Translate $(a(y),y),(b(y),y)$ instead to height $c$ by the rightward shift $\sqrt{d_0^2-c^2+2cy}$. Both translated points are in the open ray for small $y>0$, even at equality above since $a(y)=a(0)+O(y^2)$. Both vary, giving the transverse test.

Finally, with the left lower contact at $V$ the upper abscissas in increasing order are $s,L+s$, $s=\pm\sqrt{L^2-c^2}$. With the right lower one there they are $s-L,s$. If both large-seam possibilities occur on the tuple, both upper intervals contain rays in the same direction, or $L+s\to0$ in the first and $s-L\to0$ in the second. Then both closed intervals contain zero and again coincide. This is precisely the cyclic placement just excluded, proving the sign assertion.

<a id="sa-section" name="sa-section"></a>

## V. Bounded components on the limiting graph

### 1. Ends, intervals and line assignments

Work on the finite positions of $H$, using the prescriptions on all seams, on sufficiently large cyclic placements of the original $Q$ from IV, and on small cyclic placements at the finite cusps from II §2. All thresholds may be taken closed. Use the assignments of II §3 with connected closed support intervals in $H$ retained separately. On line or hyperbola supports use maximal intervals without introducing breaks at subdivisions. In (19) with both constants nonzero also split by the open angular sectors between consecutive exceptional angles. These are closed relative to positive placements, by the formulas.

On bounded windows, cyclic placements on $Q$ in these assignments have both diagonals bounded below. By II §2 the only issue is shrinkage at a cusp. Parallel assignments have nonzero opposite level differences and fans are square. The two nonlinear conics meet with perpendicular tangents. In a mixed assignment the nonzero constant in (19) precludes total collapse. Finally at a mirror the cusp would need a straight germ on the axis by semialgebraicity. Its other germ is a graph over that axis, unable to supply a reflected pair. Thus the small cyclic prescriptions are separate from the assignments.

For **parallel placements** take one constant nonzero sign at large norm on each ordered tuple admitting cyclic starts. Compatibility with arbitrarily large seams follows from IV §4. For the cyclic signs at infinity observe that a straight ray on a tip of $Q$ excludes any other straight ray of $Q$ on a different level in the same direction, by III §1, or directly if there is only one turn. In an escaping cyclic tuple the large positions go out on rays parallel to the assignment. The center cannot escape with both diagonals bounded, since that would put distinct levels on the same escaping side. Thus one diagonal grows and the other stays bounded by the nonzero fixed level differences and perpendicularity. The short pair cannot escape, since both would give straight rays at distinct levels in the same direction. Thus the long pair escapes in opposite directions. It cannot be the other pair on the same tuple in another sequence. The same leftward and rightward levels would be needed, reversing the specified order of two slots at one level.

Without a seam use the limiting angular sign when applicable. With a seam IV gives negative for long $AP$ since their levels differ. A seam on that pair on the same tuple at arbitrarily large norm is impossible even in noncyclic placements. Indeed if it remains long the two short slots escape together on distinct levels. If it becomes short the two other slots would have to escape in opposite senses, reversing a specified order or giving a different ray on a level already excluded. In both arguments each direction has a genuine straight tip ray on $Q$, so III §1 applies to the **whole** graph. Tuples without cyclic starts need no large prescription.

Use the **mirror signs** of II §4, with the designated sets specified in §3 below. With no seam they agree with IV by the angular choices, including near coincidence on the direction of a straight end. With a seam and an open semicircle, an escaping mirror has unbounded center abscissa on its axis. The axis supplies a ray, and in the noncoincident limits it is either the single ray or the middle axis from IV §1. This gives positive axial sign also near coincidence. The same applies to the extra nonhorizontal ray in the critical case.

In the critical case, on a horizontal mirror the two reflected slots cannot go out together by IV §3. Thus in an unbounded cyclic placement the center abscissa stays bounded and the two axial slots escape in opposite directions, with positive sign exactly at level $V_y$ as required. On a vertical mirror with reflected slots escaping horizontally on opposite sides, their common height diverges or tends to a level common to their two tips. The axial sign is positive except on approaching $V_y$, matching IV after interchange. Indeed on a vertical line through $V$, (21) has negative sign there eventually since its axial half-length cannot tend to zero on such cyclic placements. Otherwise two slots approach $V$ despite separation on both sides by escaping slots. These are all the possibilities since on a fixed mirror the directions are fixed.

### 2. Conic ends and the shorter pair

An interval on a single branch of a rectangular hyperbola has length strictly less than $\sqrt2$ times its chord. In coordinates along the asymptotes both coordinates are strictly monotone, so use the sum of their variations. By the length test, opposite cyclic contacts on one connected interval of that branch must therefore give the **strictly longer** diagonal.

We need just two geometries of escape in (19), up to interchanging opposite pairs. At least one of the four support or asymptote directions is unavailable by the four-ray exclusion. In an escaping sequence the side is comparable to the norm, since if $|r|$ is large at least one denominator stays away from zero along a subsequence.

* For $|r|\to\infty$ the angle tends, after extraction, to a multiple of $\pi/4$. Otherwise $h/|r|,k/|r|\to1$ and all four slots escape on four distinct lines. Rotate and relabel to make $AP$ horizontal in the limit and $m$ point to the right. Then $k/|r|\to1$ and $B,C$ escape on $(1,\pm1)$. At least one axial slot escapes to the right. No vertical end is possible by the four-line exclusion. The only possible bounded slot is axial. In the finite-seam case the semicircle condition precludes a negative horizontal ray as well, so $\limsup h/|r|\le1$ in that case.
* For bounded $r$, say $h\to\infty$. Then $AP$ must be on a nonlinear support and escape on both opposite horizontal rays in the corresponding frame, at the limiting height of the conic center. The other pair stays bounded. This does not occur at an attachment by (20).

At sufficiently large norm use the global angular sign without a seam. In the finite-seam case the two types have disjoint compact limiting patterns after division by the norm, so their sign choices extend over separate neighborhoods. With a seam, the first case requires an open semicircle and we use positive for the middle axial pair. This agrees with unbounded attachments by II §4. The second case requires the critical direction. Use positive for the escaping horizontal pair at limiting height $V_y$, negative otherwise. These agree with IV. At the exceptional height a seam on the bounded pair would force its collapse in the limit by perpendicularity. For a mixed assignment the bounded pair lies on two different lines. Thus $V$ would have to be their intersection, but a slot fixed there gives a bounded attachment. For two nonlinear supports the following rule handles the exception.

**Shorter-pair rule.** In a two-nonlinear tuple where $A,P$ are on one connected branch interval, prescribe a nonzero sign on the whole part $h\le k$. Take positive if $V$ lies on that branch, negative otherwise, or choose freely without a seam. Use the shifted rule for $B,C$. A tuple with both pairs so connected cannot have cyclic starts at all and needs neither rule nor an escape sign. Choose equivariantly throughout.

This always respects the seam. Indeed if $m=(a,b)$ on such a tuple, the $A,P$ coordinates are $(a(1\pm h/r),b(1\mp h/r))$ up to the sign choice, so $h<|r|$. Neither other slot can belong to that same branch when $h\le k$. Reflect coordinates so $a,b>0$. The other slots add and subtract $(b,a)k/|r|$ from $(a,b)$. The outward slot has too large a product of coordinates. For the inward slot to be positive requires $k<|r|$, and equality of its product with $ab(1-h^2/r^2)$ would give
$$
                       2k|r|=|\sin2\theta|(h^2+k^2),
$$
impossible since $h\le k<|r|$.

The shorter-pair sign takes priority at infinity. It can do so since there is no cyclic start there, and $h=k$ on two nonlinear supports requires an angle away from the exceptional directions by (19), hence bounded positions. The exceptional escaping seam above is covered because a bounded collision puts both slots on one connected closed branch interval. Finally any finite collision within the tuple would bring one pair together on such an interval. A single collision is excluded by the rule and a total one would require both pairs connected. Thus no relevant component here can degenerate.

### 3. One conic and two lines

In a mixed assignment make $q=0$ in (19), and write $m=(a,b)$. A positive sector cannot cross $a^2=b^2$. Choose axes to have $a>|b|$. In one slot order we have
$$
    A=(2a,0),\quad P=(0,2b),\qquad h^2=a^2+b^2,\qquad
               k^2=h^2\left(1-\frac{p}{a^2-b^2}\right).        \tag{27}
$$
The other order works identically. Attachments are only to the horizontal axis in this frame, always with the same slot at $o$. Along a connected piece with these attachments the $A$ track is horizontal, $P$ changes lines only at $o$, and $B,C$ stay on the prescribed hyperbola, by II §4. Any retraced portions can be erased.

For $p<0$, $k$ is bounded below and $k>h$ on the conic part. A collapse of $h$ from a cyclic conic start would join the initial pair on the two axes with total length at most $2(|a_0|+|b_0|)\le2\sqrt2h_0<2L_0$. From any cyclic mirror start such a collapse gives a connection on the horizontal axis itself, whatever the sign of $p$, since any excursion of $P$ off that axis starts and ends at $o$ or tends there. Both contradict the length test. On the attached mirror pieces $k^2=(x-x_o)^2-p$ stays positive too.

Take $p=z^2>0$ and put $Z=(z,0)$. Then $a^2>b^2+z^2$, $h>k$, and $B,C$ lie on the positive branch of $x^2-y^2=z^2$. On the conic part a $k$ collapse from a cyclic conic start is impossible by the shorter-pair length test. An $h$ collapse must use a mirror. The only issues thus involve attachments. In particular we need no further prescriptions without a seam or on a critical attachment axis. On a noncritical axis with a seam the two directions of travel between the conic and a mirror require different local behavior of $Q$ at $Z$.

**From a mirror to a conic.** A collapse of $k$ from a cyclic mirror start requires the branch interval joining its two reflected slots. It must contain a circuit arc between them and hence itself lie on $Q$. Thus $Q$ follows the nonlinear branch through a two-sided neighborhood of $Z$, since the two positions are on opposite sides of $Z$. If $V=Z$ no such mirror start is possible for small enough $\eta$ in (21). The centers at a mirror root then approach $Z$, $k\to0$ and $h$ stays bounded since the axis is noncritical, contrary to §1. Other constant mirror zeros avoid $Z$. A reflected approach to $k=0$ on a mirror would likewise require its center to approach $Z$, so only degeneration in the conic part still needs attention.

When $Q$ follows this branch and $V\ne Z$, prescribe for sufficiently small $k$ on the conic part the sign
$$
    +\ \text{if } V\text{ is on either coordinate axis and }V\ne Z,
       \qquad -\ \text{otherwise}.                           \tag{28}
$$
In fact (28) agrees with every conic seam in this sector. The only point of the branch on either axis is $Z$, and neither line slot can equal $Z$.

Call a sector restricted if its end directions in $H$ include
$$
                 (1,0),\quad (0,\sigma),\quad (1,\sigma),
                         \qquad \sigma=\pm1 .                 \tag{29}
$$
Such a triple requires the open semicircle case by IV §1. An escape with $k\to0$ requires $a\to\infty$, $b/a\to\pm1$, hence (29). On tuples allowing such escape use (28) also at large norm. This is allowed since $B,C$ then belong to one connected branch interval, so the tuple admits no cyclic conic start. The scheme with (29) has no unbounded attachments, which would need the missing fourth line. For every other tuple the small-$k$ region and large prescriptions can be made disjoint by finiteness and shrinking the threshold.

Near the attachment with $k\to0$ this sign may differ from the old mirror sign. In that case $V$ is off the horizontal axis and distinct from $Z$, since a through-$V$ axis has positive sign near this attachment. On the indicated pair of nonlinear arcs use (28) for $k<\delta$ on the mirror too, prescribing zero at a small generic $k=\delta$ and retaining the old sign for $k>\delta$. Do this only when both reflected slots have these arcs down to the limit. The abscissas are $\sqrt{z^2+k^2}$ relative to $o$. On $0<k\le2\delta$ avoid all exceptional abscissas of II §4, allowing the omitted point $k=0$. Thus these parts are relatively isolated on the mirror, away from any seam, double mirror and any other attachment type. The old sign is constant there. These new fixed-$k$ zeros have bounded $h$ and cannot be cyclic starts by §1 for small enough $\delta$. Use the small-$k$ prescription on the conic part only below a still smaller threshold.

**From a conic to a mirror.** Collapse of the axial length on an attachment, starting on the conic, joins $A_0$ to $P_0$ by the two axes via $o$. This simple path must lie on $Q$ and contain $B_0$ or $C_0$. That slot must equal $Z$, strictly inside its horizontal segment. Thus $Q$ follows a two-sided straight interval at $Z$. This is incompatible with the preceding branch condition. For sectors without (29) prescribe (28) on all cyclic conic starts using $Z$, excluding those roots. This is bounded since (27) gives
$$
                             b^2=a(a-z)
$$
by the other nonlinear slot $(2a-z,2b)$, so escape would give (29). There is no positive attachment on this set since $b=0$ would give $k=0$.

For a sector with (29) designate the following centers on its horizontal axis for the rule of II §4. Use all $(a,0)$ with $a\ge z$ such that

* the full segment from $o$ to $(2a,0)$ belongs to $H$,
* the two positions $(a,\pm\sqrt{a^2-z^2})$ belong to closed nontrivial intervals of the prescribed hyperbola in $H$.

This is compact since escape would add the fourth forbidden direction to (29). At an ordinary attaching mirror root a coming together of the axial pair would require this whole segment, and the reflected slots run on the indicated supports by II §4. Thus such a collapse is excluded by the designated-center sign. A changed mirror piece from the preceding rule would require the incompatible nonlinear neighborhood at $Z$.

We verify the perpendicular exclusion needed in II §4. If two designated centers coincide on perpendicular axes, take the shorter of the two segment half-lengths, say $a$ horizontally. Translate the common center to zero. Both segments run at least from $-a$ to $a$, and an arc approaches $(0,\pm k)$ on
$$
                 y^2-x^2=k^2+2ax,\qquad k^2=a^2-z^2 .
$$
Take nearby $y>0$ by reflection. For $x\ne0$ sufficiently small, put $d=\sqrt{y^2-x^2}$. The other three positions
$$
                        (x,0),\quad(0,-d),\quad(0,y-d)
$$
are strictly inside the two segments and give a positive rhombus with $(x,y)$. Their coordinates on the segments vary even for $k=0$, since $d$ varies and $y-d$ tends to zero through positive values. Avoid all subdivisions. With $(x,y)$ fixed the midpoint equations determine the horizontal position and the vertical difference, and the squared-length equation has nonzero derivative in the lower ordinate. This contradicts collapse by true traversals.

### 4. Assembling the section

All prescriptions are on relatively closed sets of positive placements. Use (18) on the whole ordered plane space near the rhombus equations. For precision we describe how to handle the finitely many ordinary intersections. At any such point keep a nonzero sign, respecting the seam or the mirror prescription there when applicable. If an extra sign from the shorter-pair rule or from the cyclic positions using $Z$ conflicts at that point, keep that rule on its assignment outside a small ball and impose its requested sign on the relative sphere in that assignment. The sphere misses the other assignments since the relevant intersections of this assignment are isolated and are not attachments on it. It respects all seams since the center either already respects them or has positive distance from them. Use disjoint small closed balls bounded away from degeneracy and choose equivariantly. Any root component on the omitted part is confined to the ball by the sphere and cannot switch at the center. This costs no compactness.

The remaining positive components meeting cyclic roots on $Q$ stay bounded by the large prescriptions. Indeed the lower-dimensional remainder contributes only finitely many roots. Different assignments can communicate only at a stated attachment, and a mirror piece meets only one such placement. The only potentially unbounded mirror pieces were excluded from all relevant components in II §4. The same section excludes degeneration on mirrors and fans, and §§1–3 do so on parallel and conic assignments including attachments. Semialgebraic finiteness and curve selection now give the required compact union, avoiding every seam.

Finally use the section on bounded positions of $Q_R$, with the cyclic prescriptions of III–IV on the modifications. Glue across a fixed large annulus in placement norm above all original cyclic roots. The circuit is unchanged there for large $R$ and the signs agree. The specified signed angular or cut formulas can be retained near their zero sets, interpolating on overlapping regions of equal signs. For each large $R$ these extra zero regions are disjoint by the pattern separations above and stay away from degeneracy. Continuous extensions to a neighborhood for degree are available by ordinary extension and averaging with alternating signs under cyclic shifts. The extra degrees are even by III §3 and IV §2. Transfer by II §2 contradicts collapse and proves the theorem.
