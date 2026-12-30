# Exceptional intervals and protected circuits in compact collapse limits

[Weak rhombic Big Peg](../README.md) · Quotient walks · Partial results · [† Supplementary references](#supplementary-references)

Use C A10, Appendix A10 of [compact limits](../compact/compact.md), and EP I, Part I of [exceptional positions](../compact/exceptional-positions.md). Let $K$ be a compact Hausdorff limit of Jordan curves whose maximal inscribed rhombus areas tend to zero. A protected disk means a fixed open disk contained in the bounded complementary domains of all sufficiently late curves.

## 1. Local connectedness can fail without a protected disk

Choose $0<h_1<1/8$ and $0<2h_{n+1}<h_n^2/4$. On $0<y\le 1$ define the continuous $x(y)\in[0,1]$ by alternating affine traversals of $[0,1]$ on each $[h_n,2h_n]$ and constant values on the gaps, including above the first traversal. Set
$$
 K=([0,1]\times\{0\})\ \cup\ \{(x(y),y):0<y\le 1\}.
$$
This compact continuum fails local connectedness at every point of its bottom interval. In any narrow strip through such a point that misses one lateral wall, arbitrarily low positive levels are absent, so no connected neighborhood restricted to that strip can include any positive height.

There is **no nondegenerate rhombus** in $K$. Sort its putative heights as $t,t+r,t+s,t+r+s$, where the extremal heights are opposite by the parallelogram identity. Uniqueness at positive heights forces $0<r<s$. Equal sides at the top require
$$
 (x(t+r+s)-x(t+s))^2+r^2=(x(t+r+s)-x(t+r))^2+s^2.
$$
Thus $[t+s,t+r+s]$ meets a ramp $[h,2h]$ in positive length. It meets only one since the upper endpoint is at most twice the lower. In particular $t+s\ge h/2$ and $t+r+s\le4h$. If $t+r\ge h^2/4$, then $x$ is monotone on $[t+r,t+r+s]$, contradicting the equality. Otherwise $r<h^2/4$ and $s>h/2-h^2/4$. The first horizontal increment is at most $r/h<h/4$, again impossible.

The polygonal graphs cut off at $y=h_n$ converge in the Hausdorff metric to $K$. Two sufficiently small opposite horizontal translates joined at both ends give Jordan polygons converging to $K$. Their maximal rhombus areas tend to zero by compactness. Consequently an argument proving local connectedness must use an additional hypothesis such as a protected disk.

The example also occurs in the Warsaw example[†](#ref-warsaw), with a variant allowing a longer horizontal base.

## 2. A moving pin near a horizontal trace

The following lemma is independent of how a family of roots is obtained. Use C A10 and the **single-gate** result in [Appendix G](../compact/straight-traversals.md#appendix-g-generic-cuts-in-a-compact-limit) §§1–5, denoted G. In particular choose the finite set of gates once and for all, on listed arcs or straight traces, subject to G's exclusions.

Suppose for each $j$ there is a compact connected family $H_j$ of positive ordered placements $A,B,P,C$ in $K$. All slot projections of compact connected subsets have G's finite-trace property. Every placement uses a gate in $B,P$ or $C$. Suppose further that
$$
              0< y_A\le \epsilon_j\longrightarrow 0,
              \qquad \operatorname{diam}(x_A(H_j))\ge d>0 .
$$
Here and below the height minimum and the lower bounds for both diagonal lengths need only be positive at fixed $j$. Require a bound independent of $j$ on the number of traces covering each pin projection. In the application the pin projection is one genuine trace.

**Lemma.** On some subsequence, a Hausdorff limit of the $P$-projections of connected subfamilies is a nontrivial interval contained in one nontrivial C A10 fiber. In fact this conclusion holds on any fixed inner pin window after shrinking it to avoid the finite exceptional positions below. A further limit uses a single fixed adjacent gate, $B$ or $C$.

**Shrinking the window.** Pass to a common compact inner interval of the limiting abscissa span of $A$. Two fixed other slots force $A$ on a bisector (if opposite) or on a fixed circle (if adjacent). Avoid all their intersections with the horizontal axis, except that the axis itself poses no problem because $y_A>0$. Also avoid the abscissas of all gates, and all isolated axis intersections with the supporting lines or conics of gates. At a gate G allows at most one such support. On any remaining compact inner interval $I$ of positive length, take connected crossings by $x_A$ in $I$. For clarity, a continuous real function on a continuum spanning an interval has a subcontinuum in the closed band joining its two levels. Otherwise clopen separation of the levels in the band extends to a separation of the original continuum by attaching the two tails.

Thus for late $j$ no two gates occur on this crossing. By the finite closed cover a single slot is fixed at a gate throughout, the same after passage to a subsequence. In what follows retain the notation $H_j$ for these restricted continua.

**Opposite gate.** If $P$ is fixed, the gate's opposite $A$ cannot meet its supporting line, by the choices of $I$ and the strict positivity of height. Use G §5 in the transverse case. The opposite slot moves, so it is on the gate conic or on a line parallel or perpendicular to the gate line. This includes the finitely many mirror attachments, at each of which the opposite slot is fixed at its attachment value. A fixed nonlinear conic cannot contain the limiting interval. A line of a fixed nonhorizontal direction cannot span the prescribed width at vanishing heights. The horizontal alternative is excluded by EP I §1 since the slot is a union of at most a fixed number of traces. Here one needs the uniform bound in G's finite-trace property as $j$ varies, or simply that the pin is always one genuine passage.

**Adjacent gate.** Interchange $B,C$ if necessary, so $B$ is fixed. Since
$$
                          |P-B|=|A-B|
$$
and $I$ avoids the abscissa of $B$, every Hausdorff limit $D$ of the $P$-projections has nonzero radial variation about $B$. Suppose $D$ contains a Lipschitz graph interval free in $K$. No open arc is circular about $B$, by G. Thus every open subinterval has nonzero radial variation.

When $B$ is on a listed straight support $S$, choose a compact subarc in the relative interior either entirely on the reflection of the horizontal axis in $S$ or at positive distance from that reflected line. With $P$ on this subarc, $C$ cannot lie on $S$ for large $j$. Otherwise $A,P$ would be reflected across $S$, contradicting $0<y_A\le\epsilon_j$. Shrink the arc further so it lies on a line or listed nonlinear conic, or has no open subinterval on either kind of support. This needs only restriction to any available supported subinterval. We can also work away from the finitely many cuts of a genuine subarc if necessary.

Take subcontinua of $H_j$ with $P$ confined to this free arc and spanning a fixed smaller open subarc. Indeed choose a point near the middle in the $P$-projection. If necessary take the component through its preimage in the inverse image of a smaller closed arc. By freeness and boundary bumping the component reaches one end, and we may fix the end by subsequencing. The radial variation gives a fixed positive lower bound on the $A$ width on these subcontinua.

Apply G §5, again in the transverse case whenever the gate has a straight support. If $C$ stays fixed, the whole moving pair $A,P$ belongs to the same line. The $P$ arc fixes this line, an impossibility as before. Otherwise the principal part moves all three slots. It follows that the chosen $P$ arc is on a line or nonlinear conic. In the nonlinear case the $A$ slot is on the very same conic. No mirror interval is possible there since $P$ would move along a line. In the straight case the direction of the $P$ support is fixed, and $A$ is on a line parallel or perpendicular to this support. In a nonconstant mirror attachment $P$ and $A$ move along the same line, which is again fixed by the $P$ arc. The additional line is unnecessary after shrinking around a point avoiding the isolated intersection of that line with the axis. More directly, the $A$ width of every nonhorizontal piece vanishes by the fixed directions, and that of the horizontal pieces tends to zero by EP I §1. For the latter, the pin is covered by uniformly finitely many traces in the union of the two lines. A horizontal subinterval away from their possible intersection gives a horizontal passage by trimming before the intersection. One can also use the following direct argument. A large horizontal width at vanishing heights contains a fixed inner abscissa window away from the vanishing abscissa span of the nonhorizontal line after subsequencing. A bounded trace cover gives a trace crossing a window of fixed positive width there, and trimming gives the excluded horizontal trace. If both lines are horizontal the connected projection uses just one.

This contradiction excludes every such free arc in $D$. Theorem 6 and C A10 put $D$ in a single nontrivial fiber, proving the lemma.

## 3. Exclusion of an isolated Warsaw visit

Here is a case of the reduction in which both the exterior and the fixed-stage argument are manageable. Use the free-gate version of W in the nested walk[†](#ref-compact-walk). It suffices to assume the corresponding ordered two-stage approximations by Jordan polygons with finitely many generic shrinking joins at each fixed stage. Use common subsequences with all genuine trace selections. Let $f$ be the limiting map to the C A10 quotient, with the two-stage graph convergence convention of the extra cuts[†](#ref-horizontal-cuts) §4. This graph convention works with free gates only.

**Proposition.** Suppose the only nontrivial fiber of $K$ is $J=[0,1]\times\{0\}$ and $f$ is simple. One side of the visit to $J$ cannot have cluster set all of $J$ from above, while the other leaves through the right endpoint along the horizontal axis.

Coordinates and orientation of parametrization may be changed before applying this statement. We take the outgoing arm to travel to the right, the incoming arm to approach $J$ from above. Choose the ordinary time interval after and before this visit by cutting the parameter circle there. On the open interval the walk lifts continuously and injectively to plane positions. A subinterval away from the ends is approximated uniformly there. The incoming approach supplies a positive portal in the sense of the portal argument[†](#ref-portals), by the cluster description[†](#ref-cluster-sets) §§1–4, which also apply to free gates alone. In particular we have genuinely positive crossings approaching every inner subinterval.

Only three consequences of the hypotheses are used.

1. All positions of $K$ in a sufficiently small neighborhood of each point of $(1,2)\times\{0\}$ belonging to $K$ are on the axis. Indeed these positions are flat by EP I §5, and connectedness in the small follows from C A10. In particular the outgoing arm continues along the axis through all of $(1,2)$, since it cannot stop, reverse or turn there. This uses simplicity. On a whole neighborhood of $[.1,1.9]\times\{0\}$ the set $K$ has no negative heights. Here one uses EP I §4 in $J^\circ$. At $1$ itself, negative accumulation would give a negative interval through $1$ by the strip argument of EP I §5, hence another nontrivial fiber or an overlap of opposite approaches. Both are excluded.
2. There are genuine horizontal crossings through every point of $(0,2)$. On $J^\circ$ use the incoming positive approaches. On $(1,2)$ use a sufficiently late stage bracketing the point in a free horizontal interval. All limits on this portion are on the line locally, and at a join we have the required traversal by gate eligibility. Otherwise some one of the finitely many genuine pieces brackets the point. At $1$ take a flat rectangle at this endpoint with top and bottom missed by $K$. Use a sufficiently short time interval around the visit, whose physical fibers stay in the required thin horizontal band and range from the interior of $J$ to the outgoing free part. A crossing between inner vertical walls about $1$ exists by graph convergence. Its limiting support lies on the axis since it is connected in the rectangle and reaches an ordinary free position on the right wall. Again the finite joins suffice. In particular every compact inner horizontal interval can be covered by a finite chain of genuine crossings with joining abscissas chosen generically. All new joins can be chosen after the old ones by retaining residual sections as in W.
3. At every positive height outside a countable list, **every** point of $K$ at that height has genuine crossings in arbitrarily small neighborhoods. Exclude all values of local extrema, countably many by a countable base, and C A7's exceptions. Such a point is ordinary and has arbitrarily small connected neighborhoods containing points strictly on both sides. Apply A7 to their closures.

### 3a. The two markers and the truncation

Take the proposed starting vertex $A=(p,0)$ with $p$ in a small interval about $.41$ or $.59$. We will choose between these after fixing an orientation. The new path starts along the axis from $p$ to an abscissa $w$ very near $1.8$, then takes the retained stage path around the long way to the incoming approach. Treat the time at $w$ as a marker $T$. For this splice, take the last local crossing of the line $x=w$ on the outgoing stage path. Use a vanishing vertical join there and choose $w$ generically so the limiting join is at an eligible gate. By the ordinary free passage, that last crossing may be taken in an interval bracketing $w$ on the outgoing arm. The subsequent path stays to its right until leaving this local neighborhood. The rest of the retained path away from the incoming approach stays away from the inserted horizontal segment by simplicity and compactness. In particular it cannot intersect the new join. The outgoing part may have other joins away from $T$.

Choose two ordinary times on the incoming approach with positions respectively very close to the right and left ends of $J$. These lie at positive heights. Choose them far enough down the approach so that from either time onward the supports are in
$$
            [-\lambda,1+\lambda]\times[0,\lambda],
            \qquad \lambda<10^{-3}.
$$
Indeed we can use strict margins before passing to late approximants. We may decrease $\lambda$ arbitrarily. The time near the right end will be $W$ when $p$ is near $.41$ and the other when $p$ is near $.59$. Corresponding marks on all sufficiently late stages have the same strict inequalities with this tolerance. The times are fixed before choosing the stage. Simplicity gives positive separation of the retained arc from $T$ to either mark from $[.05,1.7]\times\{0\}$. For $x>1$ use uniqueness of the earlier outgoing visits.

Keep a sufficiently late fixed stage, with the original index still free. From each $W$ there is an incoming descent to heights tending to zero, before the discarded part on the outgoing arm, with strictly positive heights up to this descent. More precisely, take a point tending to the fiber as the stage tends to infinity. At each fixed late stage one can require an actual visit to heights tending to zero: on the outgoing free part just beyond $1$ a transverse wall is crossed at heights tending to zero, by compactness and freeness. From $W$ up to the first such right wall near $1$ the path is in the slightly enlarged strip around $J$ by two-stage convergence. The wall can be taken arbitrarily close to $1$ before choosing the stage. Stop instead at first hits of positive levels tending to zero sufficiently slowly. Both choices of $W$ are before all these hits, by uniform positive clearance on the compact incoming time interval between the chosen marks.

At the fixed stage choose a small $H_*>0$ so low that the strip around $J$ at heights $0<y\le 4H_*$ contains no join positions. The stage has finitely many joins, and the free-gate version has none on $J$. In particular the part from a hit of $2H_*$ down to a fixed smaller positive height without leaving this band is a genuine passage. We can arrange one more property, by first taking the stages sufficiently late. On the retained path after $T$, if a position has $x\in[.3,1.1]$ and $|y|\le 2H_*$, every later position in the retained incoming piece is close enough to $J$ that
$$
          -.01<x<1.01,\qquad |y|<\eta ,
$$
where $3\eta$ is smaller than the clearance of the $T$ to $W$ prefix from the axis segment above. Here and below the closeness is required up to truncation, before the new horizontal connection to $A$. To check this uniformly, use a fixed short incoming time interval before the visit and a very short outgoing time interval up to the first right wall, with the graph of positions there strictly within the indicated margins. The intervening compact time interval from $T$ before this incoming neighborhood has positive clearance from $[.3,1.1]\times\{0\}$. This proves the assertion for sufficiently late stages and all sufficiently small choices of $H_*$, irrespective of intervening excursions. We also have the corresponding assertion for $[.3,1.15]$ and may require that all the incoming positions so close to the axis have $x<1.01$.

Choose a regular positive level $H<H_*$ absent in $K$ over $[.36,.63]$. This is possible by EP I §3: use an arbitrarily low strict crossing near $.33$, so that the two targets $.33$ and $.66-x$ are interior with clearance. Its exclusion gives an open band by compactness. We take $H$ smaller as needed.

**Choice of the final cut.** Use a generic $d$ very near $.25$. Take diminishing positive levels $s$ below $H$ such that every position of $K$ at that height in $[-.01,.46]$ has abscissa tending uniformly to $d$. Indeed take strict genuine crossings at heights $s$ in shrinking abscissa windows about $d$ on low approaches. The ordinary EP I §3 test with targets near $d,2d-x$ excludes every separated abscissa in that window of possible positions. The levels may avoid all polygon vertex heights and horizontal edges.

Choose these crossings on genuine traversals spanning, for instance, $[.2,.7]$, and follow the descent from the later of the two proposed markers down to the first level below the minimum height of this particular traversal. The signed number of crossings of $s$ with $x<.46$, downward counted positively, is one. This is the calculation of the traversal order[†](#ref-portal-order) §1. In that calculation the traversal needs a left end below $1/2$ and a right end above it. Along the traversal count the signed crossings of the descent at the current height in a small moving window about the current abscissa. The two outside counts cannot change since a crossing at a divider contradicts the two horizontal targets test. At the left end the left outside count vanishes, and likewise on the right. At the designated crossing near $d$ the moving window contains all hits to the left of $.46$, and no others. For a shrinking window take the traversals sufficiently low at each step. Only concentrated crossings of the descent in compact positive bands below $H_*$ are used for this calculation. They are genuine here because there are no joins in the bands. Thus the same proof applies to the whole descent including any earlier excursions.

In the ordered list of hits of $s$ left of $.46$, some odd-numbered hit is downward. Otherwise the signed sum could not be one. Truncate there, at a point $D=(d_i,s)$, and return vertically to the axis and horizontally to $A$. Let $s\to0$ sufficiently slowly with the original index $i$, so $d_i\to d$. The earlier incoming path has still strictly positive height. The order condition will make the last vertical segment contribute zero modulo two.

Use the genericity conditions G for the additional joins $w,d$ and any subdivisions of the horizontal portion. For the latter the only interior subdivisions needed between $p$ and $w$ can be chosen to the right of $.9$ by the genuine traversal on $J$. The final position at $p$ will be an endpoint, not a gate used in a positive family.

### 3b. A degree with two restrictions

The only possible self-intersections of the constructed paths are on the last vertical segment against the earlier incoming passage. They all occur after both proposed markers, since the prefix ending at either marker has positive clearance from the bottom interval away from the inserted horizontal line. The erasure from the earliest such intersection directly down the rest of the vertical segment gives a Jordan polygon. Pass to a fixed orientation. Use $p$ near $.41$ in positive orientation, $p$ near $.59$ in negative orientation. The polygon as a geometric loop is independent of the choice of starting point $p$ on the inserted segment.

Write the three positions in parameter order as $B,P,C$ after $A$, with parameters $b,u,c$. In their three parameters use the degree modulo two of
$$
               B+C-P-A=0,\qquad |B-A|^2-|C-A|^2=0,       \tag{1}
$$
on the side where $\det(B-A,C-A)$ has the fixed orientation. We claim odd degree subject to
$$
                          b<W,\qquad u>T.                 \tag{2}
$$
The marker at $T$ can be taken at the end of the exact inserted horizontal segment. All statements about this initial degree are at the finite polygon.

First, the unrestricted count on the Jordan polygon is odd. Keep the straight segment in a sufficiently small disk about $A$. In the exterior disk on the sphere the remaining arc can be taken to a model with the same orientation by an ambient isotopy fixing the boundary and infinity. Indeed apply Jordan–Schoenflies on the two complementary disks, carrying infinity to itself on its prescribed side, then use the Alexander trick in coordinates taking infinity to the disk center. As model use a circle tangent to the horizontal at $A$ with a small smooth flattening to that same segment near $A$. Remove the flattening with uniform tangent control. The only possible boundary limits of ordered solutions would have one diagonal zero, which by injectivity and order forces a total collision. The straight collar and then the uniform tangents exclude it by perpendicularity. On the circle exactly the square occurs and is transverse. For example the midpoint at $A$ and the opposite contact must be the circle center, and in local angular coordinates the two midpoint equations have ranks along the common tangent of the adjacent contacts and the transverse tangent at the opposite contact. The remaining equal-radius equation varies with the rotating diameter of the adjacent contacts.

The count with $b>W$ alone is zero on the Jordan polygon. On the suffix from $W$ to the end the radius about $A$ is at most $1.2$ times that at $W$, and all positions of radius at least the radius of $W$ lie in an arbitrarily narrow sector about its direction by the unequal distances to the ends of $J$. Choose the sector of angular width less than $\pi/3$. More explicitly, at $p=.41$ the endpoint distances are $.41,.59$, and the choice of $W$ near $1$ gives radius at least $.59-O(\lambda)$. The reverse inequalities hold at $.59$. Thus $b=W$ cannot occur: equal radii would give $|P-A|>1.2 |W-A|$ by the angle bound.

For the vanishing count straighten this suffix in angle-radius coordinates to a curve with strictly decreasing radius. These coordinates on the original suffix have angles in $[0,\pi]$ since its positions are above the axis or on the final horizontal segment. Keep the final radial collar fixed and take the rest in a rectangle of angles slightly larger than $[0,\pi]$ and of radial range starting at the outer radius of this collar. Take the collar short enough that all other points are above that radius. Give the rectangle a continuous upper graph strictly above the suffix, below $1.2|W-A|$, and below $|W-A|$ outside the indicated sector. Such a graph exists by compactness, using a slightly smaller closed sector for the original high positions. The remaining arc joins a bottom boundary point to the interior point $W$. It can be straightened to any simple strictly radius-monotone such arc in this disk by an ambient isotopy fixing the boundary and $W$. For this version of the disk fact extend the embedded arc to a crosscut, use Jordan–Schoenflies and then the Alexander trick centered at $W$. The total angular width is less than $2\pi$, so the suffix remains embedded. There is no contact with $b=W$, or any collapse by the radial collar. The terminal model has no equal radii for $B,C$. This proves vanishing and hence odd degree for $b<W$.

The same restricted degree holds before erasing the last self-intersections. The erased loop is contained strictly above the axis in the narrow strip, after both markers, and disjoint from the prefix up to $W$. Its bounded complementary regions are also disjoint from the prefix since that prefix is connected and reaches the axis. Contract the loop keeping its base point fixed in its union with these regions. For a polygonal loop this follows by successively killing the simple cycles of its finite planar graph. The filled regions stay in the convex hull and satisfy the same angular estimate for $b=W$. During the contraction $B=C$ cannot occur at distinct ordered parameters since $B$ belongs to the prefix, and $P=A$ is excluded. The two ends near $A$ are kept straight. Finally $u\le T$ at a root would put $A,B,P$ on the horizontal axis, impossible for a nondegenerate rhombus. At $u=T$ even a limiting zero with vanishing determinant is excluded in the later comparisons: $B=C$ would require the position $(p+w)/2$ to be visited after $T$, contrary to the free axial passage and simplicity. This proves the claim.

### 3c. Removing the small roots

Use a box in the $P$ position. In positive orientation use
$$
                  .36<x_P<1.1,\qquad |y_P|<H .             \tag{3}
$$
In negative orientation use $.53<x_P<1.1$ and the same height bound. The orientation choice matters only in this localization. At first the pin $A=(p,0)$ is fixed at the nominal abscissa. There is no boundary root even in the fixed-stage limit of the unperturbed comparisons.

Indeed, for a position in the closed box occurring after $T$ the remaining positions through $C$ are close to $J$ as in §3a. In particular $0\le y_P,y_C<\eta$ in the limit. When $y_P>0$, perpendicularity and orientation give
$$
                 x_B\ \ge\ (p+x_P)/2
$$
in positive orientation and the reverse inequality in negative orientation. Combine these bounds with $x_B=p+x_P-x_C$ to put $x_B$ strictly between $.05$ and $1.7$. As $|y_B|<2\eta$, this forces $B$ onto the outgoing horizontal segment. These same bounds hold in limits from positive $y_P$, including at zero. If $P$ is on the final horizontal segment, then $C$ is there too. A nondegenerate solution is impossible, and $P$ lies on the incoming horizontal part only at $x_P\le p$. A possible collinear limit on a box wall there would have $B=C=(A+P)/2$ strictly to the left of $p$, impossible on the prefix. The low part of the vertical connector has $x_P$ below the box.

On the horizontal prefix put $r=x_B-p\ge0$. At a nondegenerate root we have
$$
              y_P=y_C=z>0,\qquad
       r^2=(x_C-p)^2+z^2,\qquad x_P=x_C+r .                 \tag{4}
$$
Thus the negative orientation contributes no such roots and cannot approach the box walls from the original fixed horizontal comparison. In positive orientation $x_P\ge p$, excluding the left wall. The right wall is outside the available late positions. At height $H$ the chosen absence over $[.36,.63]$ leaves $x_P>.63$. Then $x_C$ is arbitrarily close to $(x_P+p)/2$ for small $H$. The limiting equal-height contacts $P,C$ would be separated, and both horizontal targets $A,B$ are strictly inside $J$. Use the genuine crossings at either upper contact given by the choice of $H$. The exact radical of EP I §3 with a shift to the left gives a genuine rhombus by degree. Thus no root can reach this face.

For later use observe that in (4) throughout (3) one has $x_B<.9$ with slack. Indeed if $x_C\le p$, then $x_P-p\le z$ and $x_B=p+x_P-x_C\le 2p+H+.01$. If $x_C>p$ then $r-(x_C-p)\le z$, so $x_B\le(p+x_P+H)/2$. In this calculation $x_P<1.01$ on the incoming support.

The wall exclusion persists for all sufficiently small perturbations of the independent pin, and under replacement of horizontal portions by arbitrary projected traversals in the same abscissa intervals. For precision, in a limiting wall test when both pin and $P$ heights vanish one has $x_P\ne p$. Perpendicularity then gives $x_B=x_C=(p+x_P)/2$ irrespective of orientation. On the left wall this is to the left of $p$, and the right wall is outside the available positions.

The contribution of (3) to (2) at the original horizontal pin is zero. Only the positive orientation requires a count. For this calculation take the original index late at **fixed $s$** first. The incoming path before the cut is bounded away from height zero by a fixed number, since we stopped before the first level below the strictly positive minimum on the selected traversal. All roots have $P$ on the incoming passage and $C$ on it or the vertical connector. At their boundary, $C=D$ would give $z=s$ and $x_P$ close to $p$, excluded by the level clearance near $d$. Both counts can therefore be taken separately.

When $C$ is still on the incoming passage, $P,C$ at the relevant positive heights are genuine. Replace $A$ by a true position tending to it and the horizontal $B$ variation by a genuine passage on $J$ across its required range, using (4) and the upper bound $.9$. The lower end may be taken strictly above $p$ because $z$ has a fixed positive lower bound. First reparametrize the horizontal crossing by the projected abscissa of the genuine passage using linear interpolation of the abscissas with fixed ends. Then use the actual passage with vanishing errors. All boundary clearances remain, including parameter order since $B$ is on the outgoing part and $P,C$ are on the incoming part. The equal-height constraints give a positive area lower bound at this fixed comparison. Hence no zero survives and this degree is zero.

For $C$ on the connector, substitute $x_C=d_i$, $z=y_P=y_C$ in (4). Since $x_B>p$, the only root in the box satisfies
$$
                  x_P=d_i+\sqrt{(p-d_i)^2+y_P^2}.
$$
The two eliminated coordinates have nonzero degree one in absolute value: solve the two midpoint equations for $x_B,y_C$ and then use the simple positive square root. Consequently the count is the parity of crossings of this last graph by the earlier incoming path below $s$. The abscissa of the graph differs from $p$ by $O(s^2)$. At level $s$ the division into its two sides is exactly the division at $.46$, by the clearance of §3a. Each excursion below $s$ before the cut contributes one precisely if its two ends are on opposite sides. There are an even number of left ends in total, since the cut was an odd-numbered left hit and was downward. This degree is zero too. The two counts prove that the exterior of the closed box carries odd degree, taking $s$ down sufficiently slowly.

### 3d. Continuation to a genuine pin

Keep $p$ as the fixed seam of the parametrized path. In (1) now allow $A$ to move independently near $(p,0)$, with $y_A\ge0$. On the exterior the marker and order conditions persist. Here are the details that are useful in the singular limits.

* The $P$ position stays a positive distance from $A$, so no side can shrink to zero. Collisions of neighboring ordered parameters are excluded. The two end parameters of the path are also excluded by their proximity to $A$.
* At $b=W$ the unequal radii argument of §3b persists for a sufficiently small displacement of $A$. At $u=T$ the possible limiting contact at $(p+w)/2$ after $T$ was excluded there. Thus (2) has boundary clearance, including in sufficiently late stage limits.
* In a determinant-zero solution necessarily $B=C$. On the ideal path while moving the pin this is impossible for the exterior roots. The retained path was simple before adding the last connector. Its extra self-intersections involve only times after $W$. Horizontal pieces do not meet the retained path except at their designated endpoints.

For later use we record a uniform localization of any **limiting** coincidence $B=C$. Include the future modification replacing the inserted horizontal segments by arbitrarily parametrized true traversals between their prescribed abscissas. At the first limit these stay on the same horizontal intervals, possibly backtracking. As long as the $P$ box has been removed, $|P-A|$ is bounded below at the chosen stage, but its lower bound $H$ can decrease as the stage increases. Thus it is useful to distinguish two situations.

First, if $P$ tends to $(p,0)$ in a sequence of later stages, its occurrence after $T$ puts it in the incoming neighborhood by simplicity. All later positions, including $C$, limit into $J$. When $B=C$ at each stage the prefix before $W$ and the clearance from $T$ to $W$ then put $B$ on the inserted outgoing horizontal portion and $y_B=0$ at the fixed stage. This forces $y_P=-y_A$. For $y_A>0$ this is impossible by the absence of negative positions. For $y_A=0$ it puts $P$ inside the box at that stage once $x_P$ is near $p$.

Otherwise $|P-A|$ stays bounded below along a subsequence. Project to the quotient in the second limit. Along the path starting and ending at the seam it first stays at $q=\pi(J)$, then moves injectively along the ordinary walk, finally returning to $q$. The initial horizontal portion outside $J$ may backtrack during replacement. Its positions occur before $T$, so they cannot themselves contain $P$. None of these ordinary outgoing positions can be revisited after $T$, except possibly $w$ itself at $T$. If $B=C$ at an ordinary later position, the intervening $P$ has the same ordinary position by simplicity, contradicting $|P-A|>0$ and the midpoint equation. Thus $B=C\in J$ in this second limit. Since $B$ is before $W$, it must again be on the inserted outgoing horizontal portion at the fixed stages. It follows that $y_P=-y_A$, with $x_P$ in a small neighborhood of $[p,2-p]$. This again excludes all coincidences for $y_A>0$.

These conclusions hold at all sufficiently late fixed stages for all sufficiently close pins with $y_A>0$ in the first limit. Otherwise take a violating sequence with stages increasing and pins approaching $(p,0)$, and apply the preceding alternatives. We will need the related statement for pins tending to $(p,0)$ **after** taking the fixed-stage limit. In that further limit a coincidence $B=C$ could have $y_A=0$. If $P$ belongs to $J$, it follows, for sufficiently late stages, that $B$ belongs to the inserted horizontal interval before $T$, with
$$
                 p\le x_B\le (p+1)/2
$$
up to any prescribed small slack. This follows directly from $x_B=(x_A+x_P)/2$ and prefix clearance, without a lower size bound.

Fix such a stage and choose a sufficiently small pin window about $p$. Take any sequence of genuine traversals $R_j$ of this window strictly above the axis, with maximum heights tending to zero. At each fixed $j$ the true approximating paths lie strictly above the axis at sufficiently late indices. First transport the degree from the seam to a pin on that traversal, keeping the other three slots as in §3b. Use the straight displacement. The only boundary checks are those just made and the box walls of §3c.

Next replace the inserted horizontal portions with the genuine traversals and finitely many shrinking joins of §3a. Keep each prescribed subinterval in its own parameter interval. Reparametrize on the horizontal line by interpolation to the abscissa of the actual crossing, then interpolate to the crossing. In taking the first limit the end joins have the designated positions, and intermediate traversals stay in the designated intervals. For the very short final vertical connector its lower endpoint can be attached by a shrinking join to the first genuine axis passage. The boundary checks for the exterior apply throughout by compactness. In particular $y_A>0$ at this first limit now excludes a $B=C$ solution, even during arbitrary backtracking of the inserted segments. This proves odd degree on the modified path. Continue it in the parameter of the whole independent true traversal realizing $R_j$.

At a fixed $j$ take a compact connected set of roots meeting both ends of that traversal by clopen separation and degree. Pass to a first limit with the records of EP III §§2–3 on each slot. Both diagonals have a positive lower bound at this fixed $j$ by the exclusion of $B=C$ and by the removed box. No such lower bound uniform in $j$ is needed. Every root therefore uses a gate, since all other positions are genuine. The only nonoriginal extra gate positions are the ones specified in §3a. The seam endpoints are excluded by side length. The connected families satisfy the hypotheses of §2, including the finite-trace condition. In particular the $A$ projection of each connected subfamily is one true trace.

By §2, after passing to a subsequence and restricting the connected families, an adjacent slot is fixed at one gate and the $P$ projection tends to a nontrivial interval in $J$, the only nontrivial fiber. At this limit $P$ cannot coincide with $A$ by the excluded box. Hence $x_B=x_C=(x_A+x_P)/2$ by perpendicularity, in the interior of $J$ with slack. Since $P$ is after $T$ and in $J$, $C$ is in the thin neighborhood of $J$ from §3a. For $x_P<.3$ the same assertion follows from simplicity by taking the initial clearance on $[0,1.15]$ instead of $[.3,1.15]$, which is permissible since the long way from $T$ avoids $J$ until the incoming approach. Thus $|y_B|=|y_C|<\eta$ and the prefix forces $B$ onto the outgoing horizontal segment. Consequently $B=C$, with $x_B$ between $p$ and $(p+1)/2$ up to small pin-window errors. Neither adjacent slot can be a gate there. All original gates were on free arcs, the connector gate is near $.25$, and every outgoing subdivision is to the right of $.9$. This is the contradiction.

The proof used the single-fiber hypothesis twice in a substantial way. A distinct nontrivial fiber can absorb a coincidence of the two ordered positions $B,C$ while carrying their intermediate position $P$ away from them, and it can also carry the nontrivial interval of §2. The second possibility will require control of two different approaching intervals.

## 4. Removing a visit using the same portal twice

There is a useful extra exhaustion step for W. In this section it suffices to consider a fiber $J$ consisting of one positive portal and a visit covering both its sides by positive oscillations. Use the common trace family, W, and the paired portal argument[†](#ref-paired-portals) §§1–5, in particular the prohibition of two rises with no common free graph arc. Assume $f^{-1}(\pi J)$ is one time $t$. We can prescribe W so that this case never occurs.

Indeed interleave, for each nontrivial fiber in turn and infinitely often, the following optional gate. If by one free gate as in W a retained winding-one circuit can be obtained whose limiting support misses this fiber, do so. Require clearance from the entire compact fiber on the resulting subsequence. All previous removals are permanent, since later positions limit into the earlier supports by the monotone contractions. We allow a finite arbitrary succession of gates at any step before the next finite cover and exhaustion at the next scale. The size bounds and their proofs are unaffected. When choosing positions in the original sequence avoid all the additional countably preassigned forbidden coincidences, using the same retained residual section rules for every future free-arc choice. A successful minimal stage need not be found algorithmically.

If the asserted case occurs, fix a short time interval about $t$ with two positive ordinary positions as ends and all positions on that interval in a narrow convex rectangle about $J$ missing the protected point. All visits to $J$ occur in its interior, and the complementary closed interval is separated from $J$. The two-stage convergence gives these properties with slack at every sufficiently late fixed stage, allowing the endpoints to move slightly. The limiting support of each such stage meets $J$: otherwise all later stages would still miss $J$ by compactness and nesting. Along the small interval take a first and last limiting approach to height zero. More precisely choose positive thresholds tending to zero sufficiently slowly to include all gate contacts limiting to height zero and at least one position approaching $J$. In chronological order from the two ends take the first contacts with the thresholds. Before them the paths have heights above the thresholds. The rectangle may be taken with walls missing $K$ at all sufficiently low strictly positive heights and with all axis positions flat, as in the portal construction. There are no other portals in this strip after decreasing the width outside $J$.

Take a fixed positive upper height below both end heights, below every positive height of a gate of this stage, and below the clearances at the walls. Keep the passages from the threshold contacts up to this height, staying in the band. These are genuine for late original indices. Their limiting contacts at height zero belong to $J$ by the clearance at the strip walls and the portal extraction, since strictly positive positions approach them. Apply paired-portals §5 on the two passages. We obtain two genuine subpassage limits rising from the same portal, each admitting arbitrarily low positive full traversals. By §§1–4 there is a common open free Lipschitz graph arc at strictly positive height. Choose a gate there, interior to genuine crossings on both sides. Such choices are available: use first exit on either side of an interior position in the local free arc, avoiding endpoints. Equivalently the limiting connected support of each rise meets both ends of a smaller free open interval and contains it, and one may restrict to a common smaller interval avoiding the at most two one-sided end cuts. Indeed at each of three ordered eligible positions first exit through one wall-side of a narrow free rectangle gives a crossing of at least two of the three positions, as in H §2. One may first keep a shorter central interval disjoint from all old gate positions.

For the required clearance keep the following order of limits in the construction. First choose a decreasing sequence of fixed thresholds $s_n\downarrow0$, smaller than the upper height. At each $s_n$ take the first hits from the two ends and the entire prefixes up to these hits. Their heights are at least $s_n$. Save the limiting compact images for each $n$ on a common subsequence. These images increase with $n$ on either side. Take the last pieces since the last upper-height hits on the two prefixes and pass to a Hausdorff limit as $n\to\infty$. The resulting rises are genuine, by taking the original indices late at fixed $n$ first. They are the rises used in the preceding paragraph. Each lies in the closure of the union of the corresponding limiting prefix images.

Consequently there is a common gate already crossed on both prefixes at one fixed $s_n$. Indeed in the common free interval take three distinct eligible positions, suitably separated. For all large $n$ both limiting prefixes come arbitrarily close to some position strictly between each pair. First exit along the actual prefix toward its upper end in the free rectangle then brackets at least one of the two positions with slack, since the two lateral walls and all old gates are missed inside the rectangle. Fix the choices on a subsequence at this $n$. Both prefixes cross at least two of the three positions and share one. They give contacts on that shrinking gate.

All hits on the retained stage are in the small time interval if the upper height and the initial width outside $J$ are sufficiently small, by separation of the complementary closed interval from $J$. Use the first and last contacts of this gate in that interval to close the complementary passage. The discarded middle and its closing segment lie in the indicated convex rectangle, so the retained circuit still has winding one. It is Jordan by the consecutive-contact condition in the complementary cyclic direction. Both retained end portions have heights at least $s_n$, and the complementary closed interval has fixed clearance. Thus the retained circuit misses $J$ with limiting clearance. This is an available operation at all sufficiently late opportunities for the chosen fiber, proving the assertion.

## 5. The possible supporting lines of a second interval

The one-gate argument gives substantially more than §2. Call the supporting line of the low pin $L_0$ and that of the limiting nonfree $P$ interval $L_1$. Then at least one of the following holds.

* $L_1=L_0$.
* $L_1$ is perpendicular to $L_0$.
* $L_1$ is the reflection of $L_0$ in a line carrying a straight trace.

More precisely the reflection line in the third case is the gate support. In the second case, unless there is such a reflection, a gate on a complementary principal support is needed, with a rectangular hyperbola having $L_0,L_1$ as asymptotes on the pin pair in the limiting frame.

Here is a verification. The projections used in §2 may be taken successively on further common subsequences. Suppose $L_1\ne L_0$. Work after making $B$ the fixed gate, and suppose the reflected-line alternative does not hold. If $B$ is on a listed line $S$, avoid the at most one pin position whose reflection in $S$ lies on $L_1$. Shrink the pin interval accordingly. For all further late families $C$ avoids $S$, since otherwise $P$ would be the reflection of $A$ in $S$. This is the transverse case of G §5.

A pure mirror with $C$ fixed is impossible for infinitely many $j$. Indeed $A,P$ move on a common line. The $A$ abscissa range forces these lines to approach $L_0$, contradicting the nontrivial limiting $P$ interval on $L_1$. Thus we have principal motion, possibly with finitely many mirror intervals attached as in G §5. For line supports at the gate, the principal alternatives having straight lines also on $A,P$ use only directions from a fixed finite list: those parallel to the gate line or making angles $\pm\pi/4$ with it. At any corresponding mirror attachment the moving line on $A,P$ is also one of the two lines of their zero level. There are at most two such lines. Their projections cannot span the width, by the thinness and the horizontal trace bound of §2. A gate on a nonlinear support has a fixed frame and the same finite-direction argument applies if the $A,P$ level vanishes.

It remains that the $A,P$ pair is on a nonlinear rectangular hyperbola for every $j$ in a subsequence. There is no attached mirror interval on this pair. For a nonlinear gate the quadratic frame is fixed. For a straight gate support the origin of the frame is the intersection of that line with the perpendicular parallel through the opposite slot $C$ (the two zero lines of the gate pair). Thus these origins stay bounded as well, since $C\in K$. Pass to a limiting frame. The levels are bounded since the positions are bounded. The limiting level contains a horizontal interval, hence is the union of two perpendicular lines with one equal to $L_0$. It also contains a nontrivial interval of $L_1$. This proves the alternatives.

In particular no condition on the *number* of other nontrivial fibers is needed if their supporting lines avoid these relations. Here is one version of the conclusion.

**Corollary.** In §3 it suffices that the visit and its two sides be as there, $f$ be simple in the quotient, and no other nontrivial fiber have support equal to $L_0$, perpendicular to it or obtained by reflecting $L_0$ in a line carrying a trace.

To see this, assume as before that the one fiber under test is one full positive portal with an outgoing axial side. In §3 items 1–2 nothing changes. Any nontrivial fiber touching the horizontal extension in $(1,2)$ would be horizontal *on the same line* by flatness. Negative positions about $1$ are still excluded for the same reason as before. In item 3 exclude also the heights of horizontal fibers and of the finitely many straight traversal divisions and ends on each of the countably many other fibers, by C Theorem 5. All remaining points in nontrivial fibers already have the required genuine height crossings.

The open arc assertions are now used away from this visit only in weaker forms. On the outgoing free axial interval there is an ordinary traversal, and the closed graph over a time interval disjoint from the visit stays uniformly away from $J$. On the incoming side choose positions of the closed graph near the two extreme abscissas, at times strictly before the visit. These times need not have singleton fibers. Take corresponding representatives on the fixed-stage paths by two-stage convergence. The compact intervening time interval stays uniformly above the axis, and the retained prefix still has the required clearance. Indeed the markers are fixed in a short interval on the incoming side, and moving their parameters slightly inside that same side is harmless. The estimates at the markers use their chosen physical positions, not other contacts at the same quotient time.

For each orientation choose the initial seam abscissa $p$ sufficiently close to the indicated nominal value and outside the intersection of $L_0$ with every other fiber line, a countable exclusion. All inequalities in §3 have slack. In §3d, an additional limiting coincidence at a different singular time would put $B=C$ and the intervening $P$ in the same straight fiber by simplicity in the quotient. Then $A=2B-P$ would lie on its supporting line, contrary to the choice of $p$. This argument concerns only the stage choice, with pins tending to $p$. At the selected fixed stage a small open pin window still suffices by compactness. In the final step use the supporting-line alternatives just proved to put the nontrivial $P$ interval of §2 back on $L_0$, hence in $J$. This proves the corollary.

## 6. Using both orders of a rise

The perpendicular alternative can be sharpened. Suppose again that $J=[0,1]$ is the full fiber of the visit, with an outgoing axial side, and that **no other nontrivial fiber is on this same line**. The horizontal crossings of every point of $(0,2)$ from §3 are then available.

**Both orders.** In every inner abscissa window of $J$ there are genuine passages strictly above the axis with heights tending uniformly to zero, abscissa spans bounded below, and increasing abscissa between the two ends, for which the final height is at least the initial height. There are also such passages with the reverse weak height inequality.

We first give a same-level observation. Fix $0<a<b<1$ and $\tau>0$ sufficiently small. For arbitrarily low positive levels at which a genuine passage in $[-\tau,1+\tau]$ strictly crosses the level, all positions at this level in that strip are within $o(1)$ in abscissa of one another **if one of them is over $[a,b]$**. This is uniform as the levels decrease. Indeed by shrinking the crossing band and using EP I §1 one can localize a crossing in arbitrarily small prescribed abscissa width for all sufficiently low levels, taking the original index late at each fixed comparison. If the crossing and a held position have separated limiting abscissas $x,u$, one in $[a,b]$, the targets for a horizontal shift are available with strict slack. Use $x,2x-u$ if $x$ is the interior abscissa and $x>u$, and $u,2u-x$ if $x$ is interior and $x<u$. They are strictly inside $(0,2)$ for small $\tau$. The same works with the two roles reversed. Thus a localized crossing separated from the central position contradicts EP I §3. If it is close to the central position use it against the other position. This proves the observation. The same test against a genuine crossing on a small low traversal supplies levels at which **every** position in the strip is arbitrarily close to a preselected interior abscissa.

In this use of EP I §3 one may put the moving position in either of the two roles. In formula (4), taking the other sign of the radical gives horizontal targets near $2x_B-x_A,x_B$ instead of $x_A,2x_A-x_B$. Each horizontal slot is varied on its own genuine passage.

Now choose four interior abscissas $a<l<m<b$, with $[l,m]$ in the desired window. Choose very small positive levels $h_a,h_b$ at which all positions in the slightly enlarged strip are very close to $a,b$, respectively. We may require either strict order of the levels. In that strip take an actual passage strictly crossing the whole band, trim to a passage in the closed band, and orient from $h_a$ to $h_b$. These passages are available on the genuine terminal rise of the fixed stage in §3a, choosing the wall near $1$ sufficiently close. Within such a passage on the actual path take the first hit of $x=m$, at height $z_i$. Then take the **first hit of the height $z_i$**, and trim from the last hit of $x=l$ before this earlier hit.

To justify this last operation take limits at fixed $h_a,h_b$ first. Every limiting height of $z_i$ is strictly between $h_a,h_b$ since the two prescribed levels have no positions at $m$. The limiting abscissa of the first hit of $z_i$ is $\le m$ and within $o(1)$ of $m$ as the band shrinks, by the same-level observation applied to the full crossing of the band. Thus it exceeds $l$ with slack. The trimmed passage stays in $[l,m]$, has width bounded below, and has the required weak height inequality at its ends, since its start precedes the first hit of $z_i$. Limits give both orders as claimed.

**Refinement.** In the corollary of §5 one can allow perpendicular supports of other nontrivial fibers provided they do not occur on both sides of the selected seam $p$. More precisely, in the absence of another collinear support and of any other fiber on a line reflected from $L_0$ by a straight trace, every generic seam $p$ in the stated orientation window requires two perpendicular supports whose intersections with $L_0$ lie strictly to either side of $p$.

Fix a sufficiently late stage as in §§3 and 5, and take a pin window on the left of $p$ avoiding all the finitely many exceptions in §2, including the two-gate conditions. It can be arbitrarily close to $p$. Choose the passages of the preceding paragraph in this window with final height at most initial height. The exterior degree gives connected positive families $H_j$ as in §3d whose projections include **both ends** of each pin passage and remain in the window. Do not trim the families again in §2. The entire $P$ projection has a nontrivial limit on a fiber line $L_1$, by the single fixed gate and §2. The §3d contradiction rules out $L_1=L_0$.

The fixed gate is on a nonlinear conic. Indeed it is adjacent to the pin by §2. If its support is a line, repeat §5 on a smaller subfamily, avoiding the possible single tangency abscissa. The limiting level uses $L_0,L_1$ as its two perpendicular lines, still with nontrivial intervals on both since the gate is fixed and we keep a fixed smaller abscissa width. The gate line has to be one of the bisectors of these lines. This is the excluded reflection. If the gate is on no listed support the motion is a pure mirror, also already excluded.

Thus on the whole $H_j$, after passing to a subsequence, the pin pair uses a nonzero level in a fixed frame with zero lines exactly $L_0,L_1$. Indeed the nonlinear gate is fixed throughout, so the transverse classification applies on the whole family, and §5 excludes other assignments on an infinite subsequence. Write $L_1=\{x=c\}$. In particular the pin satisfies
$$
                              (x_A-c)y_A=t_j\ne0 .
$$
Its height is strictly increasing in abscissa to the left of $c$, strictly decreasing to the right. Thus $c$ must lie strictly to the left of the abscissa span of this passage, hence to the left of $p$. Choosing the opposite height inequality on a pin interval to the right of $p$ gives the other necessary perpendicular support. This proves the refinement. In particular a single perpendicular supporting line is harmless, no matter how many exceptional fibers it carries.

## 7. A passage turning near the axial end

There is a stronger way to use both orders. The turn itself may be used as one connected parameter interval. This removes *all* purely perpendicular obstructions subject to one condition on a remote collapse at the axial end.

**Proposition.** In §3 let $J$ be a full positive portal equal to its fiber and let $f$ be simple in the quotient. Write $E=(1,0)$ for the end with axial departure. One obtains a contradiction under the following assumptions.

* No other nontrivial fiber has the same supporting line as $J$, or a supporting line obtained by reflection of this line in the support of a straight trace.
* There is no position $X$ on another nontrivial fiber such that $2X-E$ lies in that same fiber.

The last condition concerns only the instant $E$. One can restrict it to pairs in the same physical time fiber of the graph of the walk. In particular if no other fiber line passes through $E$, there is no such condition to check.

### 7a. A common seam for both orientations

Use the construction of §3 with the marker $W$ near the left end of $J$ and the initial seam $p=.59$ **in either orientation**. The suffix test uses just the inequalities for this end and remains valid if the seam subsequently moves to the right, up to $1$. Use the box
$$
                   .53<x_P<1.1,\qquad |y_P|<H.
$$
Choose $H$ as in §6 at a height so low that every position in the narrow strip round $J$ at this level has abscissa near $.33$. We take all height thresholds as small as needed at the fixed stage. Use the same cut at $d$ as before. In the application of §3a the odd hit count can now be taken directly from a level at which the entire strip is localized near $d$ by §6. The first descent to this fixed level works, followed by taking these levels to zero sufficiently slowly. This also makes the entire part before the cut in the incoming strip strictly above its level.

For this seam a possible limiting $P$ in the closed box and the ensuing $C$ are in the incoming strip or on the closing segments. The bounds in §3c give
$$
  .05<x_B<1.7
$$
also in the positive orientation. Indeed the lower bound follows from $p+x_P-1.01$, the upper from $p+x_P+.01$ using $x_P<1.01$ at the late near-axis positions. Thus $B$ is on the horizontal prefix. The walls are excluded as before, with the upper face now excluded by the choice of $H$ itself. In particular the initial degree of §3b applies.

For the local count at fixed cut level $s$, no $C$ on the connector can contribute. Equations (4) would force height $z\le s$ on the earlier incoming piece, impossible except at its end, whose abscissa is close to $d$. In the positive orientation, with both $P,C$ on the incoming piece at height $0<z\le H$, the same-level observation in §6 implies
$$
                          x_B=p+x_P-x_C < .9
$$
for sufficiently small $H$. To see this even for positions with $x_P$ tending to $1$, note that a violation would give $x_C\le 1.01-.31=.70$. If $x_C$ is bounded away from zero then use it as the central position of §6. If $x_C\to0$ then (4) gives $x_P\to p$, which is central. A limiting negative abscissa is impossible by the clearance at low heights to the left of $J$. Each fixed positive level used in this limiting argument has a strict crossing in the strip given by the genuine terminal rise. Hence the genuine replacement of $B$ for the local count stays in $J$, exactly as required in §3c. We have odd exterior degree.

### 7b. Move the seam to $E$ and open its ends

First move the seam and pin together from $.59$ to $1$ on the same horizontal portions of the ideal path. The order and marker conditions of §3d persist. The suffix keeps its high-radius sector about the left end and $(x_A+w)/2$ stays in the ordinary outgoing interval. The box still excludes all collisions at the seam. On its left wall, $P$ at a late incoming position forces $C$ into the narrow strip or the final horizontal part. The bounds
$$
 x_A+.53-1.01\ \le\ x_B\ \le\ x_A+.53+.01
$$
put $B$ on the horizontal prefix since its height is small. At sufficiently small $H$ one has $x_B$ close to $(x_A+.53)/2<x_A$ with strict slack. This follows by compactness and perpendicularity, since the vertical difference of $P,A$ tends to zero with their abscissas separated. It contradicts the horizontal prefix. A $P$ on the final horizontal portion has the same exclusion. The other walls are still missed. There is no need to count roots **inside** the box during this motion. In particular no restriction on near-axis positions around abscissa $2$ is used.

Fix a small $\delta>0$. In positive orientation let the initial endpoint for the three ordered parameters be $(1-3\delta,0)$, and the terminal endpoint $(1+3\delta,0)$. In negative orientation interchange these endpoints. Reach these choices by linear interpolation along the axis, keeping $A=E$. At either end a possible root has $|P-E|\le6\delta$, with all four positions near $E$. In any fixed-stage limit where the adjacent endpoint itself is used, all three of $B,C,P$ are on the axis or on its upper side, for sufficiently small $\delta$ by the one-sided neighborhood. With $A$ and that endpoint on the axis, the orientation with these endpoint choices excludes $y_P>0$. More explicitly the initial endpoint is $B$ and $\det(B-A,P-A)=(x_B-x_A)y_P$. At the terminal endpoint use $C$ and the opposite sign. If $y_P=0$ the box removes the root. At interpolation distance zero use the side length.

The left-wall argument and marker clearances are unchanged. A coincidence $B=C$ newly created by overlap of the two horizontal segments requires $P$ on the axis in the box, since $|x_B-1|\le 3\delta$. The terminal extension beyond $1$ stays a positive distance from the retained path after $T$ except for its horizontal closing part. To check this, the free axial interval has no return away from the starting seam, and the incoming part before truncation stays strictly positive. At late indices use the fixed positive cut levels first and the prefix clearances on the ordinary outgoing interval away from $1$. The one point at $T$ itself cannot give such a coincidence as $P$ is after $T$. This suffices throughout the interpolation.

Now allow an independent pin $A$ with $|x_A-1|\le\delta$ and $y_A$ positive and sufficiently small. Use the same independent horizontal replacements as in §3d, with generic subdivisions also for the possible short extension of the closing part beyond $1$. Choose them all outside a fixed open interval about $1$ by the genuine crossing at $1$. On the two end faces the same sign computation applies in the limit as $y_A\downarrow0$, since the abscissa gaps at the prescribed endpoints are at least $2\delta$ and the box is fixed. The other face checks are unchanged.

For clarity we specify the order of choices in the determinant-zero check of §3d. Choose $\delta$ small enough and all stages sufficiently late, then take sufficiently low positive pins at any such fixed stage. Otherwise take a sequence with $\delta\to0$, stages increasing and pins tending to $E$. At each stage a coincidence $B=C$ at the first limit gives $y_P=-y_A$ if $B$ is on the outgoing horizontal prefix. When the coincidence tends to $J$, this is forced by the prefix clearance as in §3d. Then $x_P$ has limit $2x_B-1$ with $x_B\ge1$, $x_B\in J$, so $P\to E$. This is impossible by the one-sided neighborhood and $y_A>0$.

At any other coincidence the ordered quotient path forces the intervening $P$ into the same time fiber as $B,C$. This uses that the initial and final segments outside $J$ have no repeated quotient positions after $T$, apart from backtracking near $T$ at the splice, or the vanishing extension near $E$. A singleton time fiber gives $P=B=C=E$, already treated. Otherwise the second hypothesis of the proposition excludes the pair $B,2B-E$. This proves the claimed clearance. During the initial pin motion with the ideal curve at an actual finite index, any coincidence of the two horizontal end segments likewise forces $P$ near $E$ with $y_P=-y_A$ and hence either in the box or excluded by the one-sided neighborhood. Use $y_A>0$ at the fixed first limit for the horizontal replacement, as in §3d.

One point in choosing the generic horizontal subdivisions deserves attention. If a coincidence with $P$ in $J$ occurs in the further limit as $y_A\to0$ at a fixed sufficiently late stage, the $B$ position on the horizontal prefix is near $1$ and $B=C$ has abscissa between $1-3\delta$ and $1+\delta$, by $x_P\le1$ and the midpoint equation. We need this interval to have no horizontal gate. Fix a genuine horizontal crossing about $1$ before choosing $\delta$ and use it to cover both end parts with slack. All other horizontal subdivisions can be kept outside that interval, including the connector at $d$. The initial horizontal passage can start at its prescribed endpoint without a gate. That endpoint face has already been excluded. All original gates are free gates. Thus the final gate contradiction of §3d still applies to these $P$ positions. In applying it choose the clearance of the prefix near $J$ as in the last paragraph of §3d, and the incoming neighborhood narrow enough at the outset that time after an incoming near-axis $P$ through $C$ keeps $B$ near the axis. The short horizontal extension makes no change to the height estimate.

### 7c. A single turn

Choose an abscissa $l$ with $1-\delta<l<1$, and two very small positive levels with all positions in the strip localized strictly to the left of $l$. Between them require a third level $z$ with every position strictly to the right of $l$ by a fixed margin. This is possible by the last assertion of the same-level observation in §6, choosing the levels successively from high to low. Use the fixed stage genuine rise in a sufficiently narrow strip as in §6. At low positive heights all its positions are in $x<1+\delta$ by absence of any other approaching interval at the ordinary axial positions to the right.

On an actual passage from the lower to the higher level staying in the band, a component with $x>l$ carries a crossing of $z$ from below to above. Indeed all hits of $z$ have $x>l$ with slack and the signed counts sum to one. At its two ends the abscissas are $l$, and the two heights remain strictly on opposite sides of $z$ in the limit by compactness. Take the compact limiting passage, and repeat with the three levels tending to zero, retaining the horizontal margins. These are strictly positive genuine pin passages in the allowed window. By §§7a–b, §3d gives connected positive root families $H_j$ spanning each whole passage, with both designated pin ends in the projection. Each has the finite-trace property of G, with the gate list fixed.

Apply §2 on a smaller fixed inner pin window and pass to a subsequence. As explained in §7b, the limiting $P$ interval there cannot lie in $J$. By hypothesis it cannot lie on the same line or a reflected line of §5. Thus §§5–6 give a principal part on **two nonzero complementary levels** with the pin on $(x_A-c)y_A=t_j\ne0$, in a fixed frame. This part is a connected subset of the original $H_j$.

By G §6 the whole $H_j$ has the same assignment. Indeed a principal part on two nonzero levels admits no mirror attachment, and all principal parts incident through a common two-gate tuple use the same assignment. The compact relation argument of G §6 applies to the continuum before the restriction in §2. It either gives a common principal assignment or connects each principal part through that assignment to a mirror attachment, the latter impossible here. In particular the two different heights at $x_A=l$ would both solve $(l-c)y_A=t_j\ne0$. This contradiction proves the proposition.

## 8. The remote collapsed adjacent pair need not be excluded

The second hypothesis in §7 can be dropped. Here and below we still assume the first hypothesis. The issue is that a connected family of positive placements at the finite polygons could acquire positions with $B=C$ at its first limit. It is incorrect simply to use G on this entire family. Instead continue the assignment up to a first contact with $B=C$ and take advantage of the shape at that contact.

### 8a. Obtaining a positive subfamily

The finite-index degree calculation in §7 still works. Throughout the ideal-path calculation the retained stage path is simple. During horizontal replacement this same exact part remains simple. A coincidence of two different parameters must use either a new horizontal or connector portion, including its vanishing joins, or a second visit to the splice at $T$. At a first limit such a coincidence is excluded on the exterior by the arguments of §7b with positive pin, independently of remote collapse. For clarity, at the splice or on the ordinary outgoing part outside a neighborhood of $E$, the arc after $T$ has no later return in the second limit except for $w$ itself at $T$. Coincidence there forces the intervening $P$ there as well, impossible by midpoint. At the remaining new positions on the axial portion near $E$ or in $J$, the prefix forces $y_B=0$ at the first limit. In particular $y_P=-y_A$ is impossible by the one-sided neighborhood when $X=B=C$ is a limiting position in $J$. Here $x_B\ge 1-3\delta$ and $x_P$ is within $7\delta$ of $1$ in the further limit. Positions on the short terminal extension obey the same estimate. Take $\delta$ small with respect to that neighborhood. The connector away from those positions is separated from the prefix. These exclusions are uniform by taking sufficiently late stages and sufficiently low pins. At the ideal seam displacement before horizontal replacement, use the finite-index checks with the box as before.

At the finite index take a connected root family covering the turn as before. Now allow the first-limit family $H_j$ to have $B=C$. Keep the full EP records so that every compact connected subset bounded away from this degeneracy has the finite-trace and gate properties for G. The other diagonal is bounded below by the exterior box at each fixed stage. The preceding paragraph excluded collisions of the **finite-index** path during replacement. It does not assert any clearance between two remote slots in the first limit.

Choose $l$ and the rightward turn margin once as in §7c. Inside their common abscissa range, strictly below $1$, take $a_0$ avoiding every other fiber line. The exclusions are countable by the noncollinearity hypothesis. There is a fixed closed window of positive width about $a_0$ and there are arbitrarily late fixed stages at which all sufficiently low pins in this window have no $B=C$ in the first-limit root family. Indeed failure would give a sequence of such coincidences with stages increasing and pins tending to $(a_0,0)$. A coincidence tending to $J$ is excluded by the prefix and one-sided neighborhood exactly as in §8a's first paragraph. Any other position forces $B,C,P$ into one time fiber in the second limit, by quotient simplicity, the fixed order of the parameters and the splice checks. The time fiber is not a singleton, since that would give $X=(a_0,0)$. Consequently $2B-P=(a_0,0)$ would be on another fiber line. This proves the assertion, in fact for all sufficiently late stages.

Fix such a stage. Take connected crossings of the chosen window in $H_j$. They are positive continua, with the lower bound on $|B-C|$ required only for each individual continuum. The arguments of §§2, 5 and 7c now supply, on a subsequence, a positive subcontinuum $V_j$ with an assignment on two nonlinear complementary levels. The frame is fixed at this stage by the single nonlinear gate. It has one horizontal and one vertical asymptote for the pin level, as in §6.

### 8b. Continuing to a degeneration

By G §6 every positive compact connected subset of $H_j$ containing $V_j$ has that same assignment. If $H_j$ is positive this contradicts the two heights at the same abscissa on the turn. Otherwise take the components containing $V_j$ in the closed sets $|B-C|\ge\epsilon$ as $\epsilon$ decreases to zero from below the minimum on $V_j$. Each component reaches its boundary level by boundary bumping. The closure of their increasing union is a continuum $U_j$ through $V_j$ reaching $B=C$, with the same two support equations throughout by closedness.

In stage $k$ write the assignments
$$
 (x-c_k)y=t_{k,j}\quad(A,P),\qquad
 (x-c_k)^2-y^2=d_k\quad(B,C).
$$
Here $t_{k,j}\to0$ at fixed $k$ by thinness of the pin. The numbers $c_k$ are bounded since the vertical line carries a nontrivial interval of $K$ by §5. Hence the $d_k$ are bounded as well. Pass to $c_k\to c$, $d_k\to d$ and compact connected limits of the plane tuples in $U_j$, first in $j$ then in $k$, retaining one marked degenerate tuple from each continuum. Call the resulting continuum $U$. It contains a tuple with
$$
              A=(a,0),\quad B=C=X,\quad P=2X-A .
$$
Here $X\notin J$ by the prefix argument using the degenerations at **positive** pin heights. The ordered quotient therefore puts $X,P$ on the same nontrivial fiber line $L$. This line is not horizontal, since it contains $A$ and does not coincide with the pin axis. In particular $P$ is off the pin axis, so $x_P=c$. The continuum $U$ contains another tuple, since $V_j$ had pin abscissa in the closed window about $a_0$ and the window may be chosen with slack excluding all such degenerations. Explicitly, otherwise take degenerate tuples in successively smaller windows in the argument of §8a, approaching $a_0$ diagonally.

All three positions $B,C,P$ of the marked tuple are flat on $L$. On a sufficiently small component of $U$ in a closed ball about this tuple, containing the tuple, each of the three slots is therefore confined to $L$. Meanwhile $B,C$ lie on
$$
                  (x-c)^2-y^2=d .
$$
At $X$ the gradient of this quadratic is
$$
              (2(x_X-c),-2y_X)=A-P ,
$$
nonzero and parallel to $L$. Thus its level meets $L$ at $X$ in an isolated point, even if $d=0$. Both $B,C$ are fixed. Then $A$ lies on $L$ by midpoint and is fixed by its horizontal condition, so $P$ is fixed as well. This contradicts boundary bumping in the nontrivial continuum $U$, proving the assertion.

## 9. A turn comparison not requiring a parametrized matching

This section is independent of the reductions above. Use coordinates with a proposed mirror line $x=0$ and write $R(x,y)=(-x,y)$. Fix a height $v$. Assume $(u,v)\in K$ for a sequence of nonzero $u$ tending to zero. This is in particular true inside a vertical approached interval. Work on a compact rectangle in $x>0$ where $y-v$ has fixed strict sign and every sum of two ordinates minus $v$ is strictly inside the same genuine vertical traversal on $x=0$.

Put
$$
                J_v(x,y)=x^2-(y-v)^2,\qquad
                \Phi(x,y)=(x,g(x,y)),\quad g=\pm J_v .
$$
This is a homeomorphism on the rectangle. Suppose a genuine passage $A$ there has a marked high position and both ends strictly low for $g$. More precisely take $h_0<h_1$ such that in the limit its ends have $g<h_0$ and its mark has $g>h_1$. Suppose also that throughout some compact band of intermediate levels of positive width, the limiting positions on the passage before and after the mark at each common level have disjoint, strictly ordered abscissa ranges. The order is fixed on the band.

For every subpassage trimmed at an intermediate level on both sides of the mark, require that its limiting image after reflection by $R$ be realizable as a genuine trace. This applies after passing to further subsequences of the first passage. It is enough to have such reflected traces on a countable dense list of trimming levels on a common subsequence. In particular no order of visiting the positions on the reflected trace is assumed.

**Turn lemma.** These conditions are impossible.

**Proof.** Split the intermediate band into two open subbands, the first strictly below the second. On the actual paths, for a countable dense set of levels $s$ in the first, trim at the last and first hits of $g=s$ about the mark. Save simultaneous Hausdorff limits $T_s$ of the images in $\Phi$ coordinates, with ends recorded. The $T_s$ decrease with $s$. Choose an interior level $h$ of this first subband where the upper and lower Hausdorff limits agree, and write $T$ for their common value. This can be done by testing distance from a countable dense set of points and using continuity of monotone real functions except at countably many levels.

Choose a level $h'$ in the second subband. At $h'$ the set $T$ has positions on each of two disjoint compact ranges, the left and the right, and no other positions. Indeed the two parts of every trimmed passage cross $h'$ on the way to the mark or back. All limiting positions there are in the stipulated ranges. Moreover there is an open interval between these ranges about a divider $\xi$ avoided by the full passage within some fixed small band about $h'$. The avoidance and the two separate sides there follow by compactness from the original before and after ranges.

Fix a sufficiently small available $u\ne0$, taking $u>0$ first. At height $h'$ take the **rightmost** position of $T$ in each range and translate both by $(u,0)$. The first translated position can be connected horizontally to $(\xi,h')$ without meeting $T$. The second has an unobstructed rightward segment to outside a large disk. These two segments have positive clearance. Choose dense-list levels $s<h<t$ sufficiently close to $h$ that the first, larger trace $T_s$ still misses both segments with clearance, and the second, smaller trace $T_t+(u,0)$ has a witness very close to each of the two translated positions. We can connect these witnesses to the same destinations with the same exclusions. For $u<0$ take leftmost positions, with escape to the left from the left range and to the divider from the right.

On the actual curves use the passage for $T_s$, closed in $\Phi$ coordinates by its horizontal chord at $s$. Its winding modulo two about the divider at $h'$ is one. Indeed the horizontal ray to the right counts the crossings on just one part of the passage, from below $h'$ to above or conversely. This argument uses the fixed clearance about $\xi$ and remains valid by perturbing for a regular count. The winding at the distant destination is zero.

Use the actual passage supplied by the reflected-trace hypothesis for $T_t$, reflect it back, map by $\Phi$ and translate by $(u,0)$. Trim it between the two witnesses. This path is above $s$ with uniform clearance, and the windings of the first closed path about its two ends differ. Consequently the planar difference of the two paths has odd degree at zero in the product of their two parameters. One can see this by including the closing chord, whose product has no zero, and using the two end windings on the boundary of the resulting rectangle of parameters. All boundary exclusions have fixed margins at the comparison.

Finally use an actual point tending to $D=(u,v)$ as fourth slot and use the genuine vertical passage for the remaining slot $B$. In notation $A=(x_1,y_1)$ and $P=(-x_2,y_2)$ the three tests are
$$
                  x_1-x_2=u,\qquad J_v(A)=J_v(RP),
                 \qquad y_B=y_1+y_2-v .
$$
At the exact vertical they give a rhombus, since on the midpoint equations perpendicularity is exactly
$$
                (x_1+x_2)u+(y_1-y_2)(2v-y_1-y_2)=0 .
$$
The last test has strict end signs independently of the other two. The resulting odd degree persists under the vanishing errors from the vertical and held position, using midpoint and perpendicularity in these equivalent forms. Both diagonal lengths have fixed positive lower bounds. The resulting true rhombus contradicts collapse.

### 9a. A transverse separating level in place of a mark

The same argument works in a more useful form. Assume the ends of a genuine passage have $g<h_0$, and let $w$ be a continuous scalar on the rectangle. The signs of $w$ at the ends are opposite and every zero on the limiting passage satisfies $g>h_1$. At each of a band of intermediate levels of $g$ the positions of the two signs of $w$ have separated strictly ordered abscissa ranges as before. Require reflected trace realizations for trims of the passage as above, allowing the high mark to be chosen in the trims. Then again a contradiction follows.

To verify it, choose the levels of the countable list in the lower subband. For the first $n$ sorted increasingly, take successively nested subpassages in $g\ge s$, with ends at level $s$ having opposite $w$ signs. This is possible on the actual paths because all their $w$ zeros are above every such level with slack. Among the components of $g>s$ some component must have ends of opposite $w$ signs. For instance only finitely many components reach the closed zero set, by uniform continuity at each fixed index and the level gap. Repeat inside the chosen component. Use $n\to\infty$ and take simultaneous limits at the countably many levels. The Hausdorff-continuity argument and the two escaping segments are unchanged.

At height $h'$ in the upper subband the divider still has odd winding. Indeed the trimmed passage has opposite $w$ signs at the two ends of level $s<h'$ and all zeros of $w$ are above $h'$. On $g=h'$ the two signs occupy different sides of the divider. The crossing count on either side is odd. To see this, partition at finitely many excursions above $h'$ that reach $w=0$. Each such excursion contributes one modulo two on the chosen side when its end signs differ, and zero otherwise. All remaining intervals keep a strict sign and have zero net contribution with the appropriate endpoint convention. Equivalently perturb to transverse levels in a small band preserving the clearances, then each component above the perturbed level contributes exactly its sign change modulo two. This proves the variant.

### 9b. Application to reflected copies of the turns in §7

Suppose the turn passages of §7c are taken with the hits of $z$ tending to $E$. This is possible by localizing $z$ closer and closer to $1$ while keeping the two levels on either side localized to the left of $l$. Let $S$ be a fixed reflecting line not containing $E$. Assume every trim of every sufficiently late one of these turns has a reflected trace across $S$, after further restriction to a shorter turn at $E$ if desired. Take coordinates with $S$ vertical and $E=(x_E,y_E)$, $x_E>0$. There cannot be an open interval of vertical approach containing $v$ with
$$
                 v\ne y_E,\qquad 2y_E-v
               \text{ inside a genuine vertical traversal}.
$$

Indeed vary $v$ slightly to ensure that $J_v$ has nonzero derivative along the original pin line at $E$. The derivative is affine in $v$, and if the coefficient vanishes the derivative is nonzero by $x_E>0$. Choose the sign $g$ so it increases toward $E$. Take the turn in a sufficiently small window at $E$ for §9. Use $w=$ original pin height minus $z$. Its end signs differ. Every zero has original abscissa close to $1$. At a common intermediate level of $g$, the two signs have separated abscissa ranges in the coordinates of §9. Indeed at fixed $g$ the first coordinate of $\Phi$ is strictly monotone in the original pin height in a small neighborhood, by the inverse function theorem and the nonzero derivative along the original pin line. The zero height difference is excluded on the chosen level band with slack at each fixed turn. Thus §9a applies.

The reflected-trace hypothesis is automatic if, on a compact connected full family of roots spanning the pin passage in the first limit, $P=R(A)$ holds everywhere and the $P$ slot misses the finite gate list. Take a connected crossing of the desired trimmed pin parameter interval in each actual family before passing to the limit. The $P$ projection is a contiguous parameter interval and uses no shrinking joins for late indices by clearance. Its limiting trace is exactly the reflection of the trimmed pin image. This argument applies on any further subsequence and simultaneously for countably many trims.

## 10. The entire partner interval in the presence of reflections

Assume the hypotheses of §7 except that **only collinearity** is excluded. Thus no nontrivial fiber other than $J$ is on its supporting line $L_0$. We give more detail on what the turn argument forces when there may be reflected partner lines.

### 10a. A strengthened partner lemma

At fixed stage, take any sequence of positive compact connected families or closures of increasing unions of such families as in §8b. Require every tuple to use one of the finitely many fixed gates in $B,P,C$, the pin to stay strictly above $L_0$ with maximum height tending to zero, and its abscissa to span a width bounded below. Here and below closures are taken in the EP records. Every compact connected subset bounded away from zero area satisfies the G property as a subset of the original limiting family.

Let $U$ be a Hausdorff limit in plane tuples and $D$ its $P$ projection. Then $D$ is a **single nontrivial interval** in a nontrivial fiber. In §8b this is true even for the whole continuum carried up to the singular contact, at the fixed stage before taking $k$ to infinity.

To see nontriviality, note that some inner pin window of fixed width separates all two-gate positions as in §2. If $P$ is fixed there at a gate, use G §5 as in §2 on any positive crossing of a smaller window. In the application the family already includes $V_j$ on a positive inner window, so this argument is needed only when the starting family is positive. For the general statement require also that the families contain positive continua spanning a common fixed pin width, as is always the case below. An adjacent gate forces radial variation of $P$ on a further crossing by §2.

If $D$ contains a free graph arc of $K$, choose a smaller compact inner arc away from all gate positions, and either away from or contained in each horizontal line $y=2y_b$ for adjacent gates $b$. There are only finitely many to consider. In both cases any occurrence over this arc at the actual fixed-stage first limit has $B\ne C$, since equality at an adjacent gate $b$ gives $y_P=2y_b-y_A$ with strictly positive $y_A$ tending to zero. Use also the exterior box keeping $A\ne P$ throughout. Thus one may restrict to positive connected subcontinua by boundary bumping over this free arc, as in §2.

For clarity the remaining restrictions may be imposed before applying §2. Two-gate positions with $P$ on the arc require two adjacent-to-the-pin gates simultaneously, making $P=B+C-A$ with $A$ on their bisector. Near $L_0$ the limiting possibilities for $A$ are finite, except on a bisector equal to $L_0$, which the actual pin cannot meet. Hence avoid finitely many more positions of $P$. A crossing of the remaining free arc uses just one adjacent gate. Nonconstant radial variation on the chosen arc now gives a fixed lower bound on the pin width. The proof in §2 applies to this crossing and gives the contradiction. Consequently $D$ contains no free graph interval and the assertion follows by C Theorem 6 and A10.

### 10b. Mirror or square throughout a fixed-stage limit

In applying §10a use positive continua $V_{k,j}$, for each fixed $k$, retaining the positive subwindow of §8a. If the initial family has a singular member, proceed as in §8b but stop on one of the positive components just before closure. Choose this component large enough to retain a point within $1/j$ in all four positions of a designated actual singular tuple of the closure, at that same stage and pin comparison. Otherwise take the whole original family. Pass to a plane limit $U_k$ in $j$, writing $L_1$ for the line of its nonfree $P$ interval.

By the last paragraph of §7b, $L_1\ne L_0$. To recall why, a nontrivial $P$ interval in $J$ forces $B=C$ on the horizontal prefix with no available adjacent gate there. The $P$ slot after $T$ in $J$ has no gate either. If $L_1\ne L_0$ there is still **no $P$ gate** on $U_k$, since all original gates are free, and all additional gates are on the inserted axial interval. No other nonfree fiber can meet that interval in $J$ or in the ordinary free extension. At $d$ the same exclusion holds.

The pin abscissa has finite fibers on $U_k$. Indeed at each pin one adjacent gate $b$ is fixed, and
$$
                P\in L_1,\qquad |P-b|=|A-b|
$$
give at most two choices for $P$ per gate occurrence, and determine the remaining slot. In particular every nonempty relatively open subset of $U_k$ has points outside the finitely many exceptional pin abscissas of §2. Otherwise it would consist of isolated points in a nontrivial continuum.

We can discard the possibility of a principal part with two nonzero levels anywhere in these positive continua, for all sufficiently late $k$ followed by sufficiently late $j$. Indeed G §6 then puts the entire positive continuum, including the chosen positive subwindow, in that proper assignment. On a single-gate crossing in the subwindow the gate must be on a nonlinear conic, so §5 gives the fixed frame as in §8b. If the family spans the turn this is already impossible. Otherwise the same positive component reaches arbitrarily near its assigned singular tuple. The proof of §8b in the limit $k\to\infty$ applies without any exclusion of reflections in this case. The finite width of the smaller single-gate crossing can depend on $k$, since the whole positive continuum contains the crossing of the original common subwindow.

For the remaining continua every point of $U_k$ is either a square or has $P$ equal to the reflection of $A$ across a line $S$ supporting both $B,C$ and reflecting $L_0$ onto $L_1$. Here the squares are allowed either orientation, subject of course to the actual limiting order. To verify this statement, consider a point at a nonexceptional pin abscissa. It has a single adjacent gate $b$, say $B=b$. In a small closed ball about the point no other gate is possible, also for the approximating first-limit continua. The horizontal-bisector exception of §2 cannot give a two-gate limit since the actual pin is strictly above the axis. Take the component in the ball about nearby approximating points. Its plane diameter is bounded below by boundary bumping. Every connected limit in the ball is in $U_k$, so the finite fibers imply a fixed positive pin width after passage to a subsequence. The $P$ projections also have nonzero limiting width by the radius identity.

If $b$ has a straight gate line $S$ and the chosen point has $C\in S$, at $B\ne C$ it is a reflection in $S$ by the midpoint and perpendicularity equations. At $B=C$ the equations alone do not give the reflecting direction. We therefore first verify the description at points with $B\ne C$ and then address any singular open portion. At a nonsingular reflection, avoid the possible one isolated coincidence where reflection of a position of $L_0$ in $S$ lies on $L_1$ without the entire line going to $L_1$. These extra exceptional abscissas are finite.

In every other case apply G §5 transversely in the ball, taking it small enough that $C$ avoids the straight gate line when present. The proof of §5 above leaves only the mixed assignment with a nonlinear pin level tending to the union of $L_0$ and the perpendicular $L_1$, with $B,C$ on perpendicular lines bisecting this pair of directions. This gives a square in the limit. Indeed in coordinates with origin at the intersection and $A=(a,0),P=(0,u)$ the adjacent slots must be
$$
                     ((a+u)/2,(a+u)/2),\qquad
                     ((a-u)/2,(u-a)/2)
$$
up to the choice of the two lines. We are using the transverse case with the opposite gate slot $C$ off $S$, so these are truly distinct lines. Shrinking the ball gives this conclusion at the specified tuple.

To rule out a relatively open portion with $B=C$, use the same ball argument in such a portion. The only case not already disposed of has $C=b$ on its gate line $S$. All gates on straight lines can be taken flat on them. If the connected $C$ projections avoid $S$ along a subsequence, each is transverse at its own positive margin, so the argument of §5 gives a limiting square, impossible with $B=C$ and $A\ne P$. Otherwise take the ball inside a flat rectangle about $b$ and use connectedness to get $C\in S$ throughout the approximating continua. Their positive tuples are reflected across $S$. Taking limits over the width supplied by the ball, the relation $C=2\operatorname{proj}_S A-b=b$ forces $S$ vertical. But then $L_1=L_0$ by reflection, again impossible. Thus nonsingular tuples are dense. The complete description follows by closedness, using the finitely many gate lines.

### 10c. No degeneration of the positive component

If the family had to be stopped just before a singular member for arbitrarily late $k$ and arbitrarily late $j$ at each, pass as in §8b to a nontrivial connected limit $U$ of the $U_k$ with a marked tuple
$$
                 A=(a,0),\quad B=C=X,\quad P=2X-A
$$
and $X,P$ on the same other nontrivial fiber line $L$. Again the marked tuple comes from actual singular tuples in the first-limit closures, and the original positive crossing window can be chosen with slack excluding degeneration. In particular $X\ne A$.

For each $k$ at most two different lines $S$ send $L_0$ to $L_1$ by reflection, since $L_1\ne L_0$. Pass to limits of those actually used, which meet $K$. The continuum $U$ therefore consists of squares and reflections in at most two fixed lines. Near its marked tuple no square is possible since $|A-P|$ stays positive while $|B-C|$ is small. Just one limiting line $S$ can give the reflection near this tuple: it has to be the perpendicular bisector of $A,P$ there. The other possibility, if distinct, is excluded by closedness.

Take a small component through the marked tuple as at the end of §8b. By flatness $B,C,P$ are on $L$ there. But $B,C$ are on $S$ perpendicular to $L$, so both are fixed at $X$. Midpoint and $A\in L_0$ then fix everything. This contradicts boundary bumping. Consequently for sufficiently late stages the full turn families used in §10b can be taken positive for all sufficiently late $j$, with the stated mirror-or-square description in their limit.

### 10d. Exact reflection on a shorter turn

Choose the gates generically also with respect to $E$. These are residual conditions with only countably many possible $E$'s, so they may be imposed in W. Require no two gates, at least one on a straight support, to have the same distance from $E$. For each straight gate $b$ on $S$, require $b\ne\operatorname{proj}_S E$. The point
$$
                       c_* = 2\operatorname{proj}_S E-b
$$
may be required to avoid all ends of nontrivial components of $K\cap S$, their nonflat positions and exceptions to genuine interior traversal, a countable exclusion by C Theorem 5. It may also be required to avoid the intersection $S\cap L_0$ when unique. Use the same choices for the additional horizontal gates.

At a fixed sufficiently late stage take the turn passages with all their $z$ hits tending to $E$, and keep the limit $U_k$ of §10b. At $A=E$ in $U_k$ only one gate occurs. Indeed on all limiting tuples some adjacent gate is supported on a straight line by the proof of §10b. The choices at $E$ exclude a second one. In particular any limiting square of the transverse type there, with $B=b$ on $S$ say, has $C$ off $S$. Otherwise $C$ is the origin of the mixed frame and equals $c_*$ at $S\cap L_0$, excluded. A tangent mirror tuple there has $B\ne C$. Each of these statements persists in a neighborhood in the indicated branch, using the finite list and closedness. For this observation a transverse square through a fixed gate has its frame fixed by $S$ and the prescribed horizontal asymptote. Only lines at angles $\pm\pi/4$ with $L_0$ can occur as its gate line.

At any tangent tuple there, $C=c_*$ lies on a genuine crossing inside a flat portion of $S$. Indeed a small neighborhood in $U_k$ uses the same gate and only the tangent description, as just proved. It contains a connected subset through the tuple with nonzero pin width by boundary bumping and the finite fibers. Projection onto $S$ varies on this pin interval since $S$ cannot be vertical, which would give $L_1=L_0$. Thus $c_*$ belongs to a nontrivial interval on $S$, and the extra generic choices apply.

Now in a sufficiently short window near $E$ take a shorter pin turn still crossing $z$, with both ends at the same abscissa just below $1$ and with their heights on opposite sides of $z$. The same signed count as in §7c works inside the earlier turn. Take connected crossings of its parameter interval in the actual root sets before forming the first-limit families. Their limits are positive subcontinua of the original $H_j$. Since there are just finitely many tuples over $E$ in $U_k$, all the new continua can be confined to a single one of the preceding neighborhoods by shortening the window, taking $j$ large and passing to a subsequence. Indeed the neighborhoods can have disjoint closures, and all limiting tuples with $A$ sufficiently close to $E$ lie inside their union.

Each such subcontinuum uses the single gate there. If it is transverse throughout, the argument of §5 again leaves only a mixed assignment on a nonlinear pin level. Its asymptotes have fixed directions since the gate is on a straight line, and one direction is horizontal by the limiting pin width. Thus the pin satisfies $(x-c)y=t\ne0$ throughout in the original coordinates, with constants allowed to depend on $j$. This is impossible at the two ends having distinct heights at the same abscissa. This excludes the transverse neighborhoods and also an entirely transverse subcontinuum in a tangent neighborhood. In the remaining case the $C$ projection in the flat rectangle meets $S$, so it stays on $S$. The entire subcontinuum consists of exact reflections across this same $S$.

### 10e. Ordinary neighboring positions

The two adjacent slots $b,c_*$ at the end of §10d lie in ordinary free portions of $S$. Indeed each has a true crossing along $S$ and is flat there. If either belongs to a nontrivial fiber, some open portion of a portal on $S$ is arbitrarily near, with all its positions reflected about $\operatorname{proj}_S E$ into the other crossing. This contradicts §9b. A flat singleton fiber is locally pure on its line by local connectedness there. The same reasoning applies to any interior pair of genuine $S$ intervals adding to $2\operatorname{proj}_S E$, regardless of whether either is a gate. Specifically every such pair avoids the interior of any nonfree straight interval on $S$, by §9b at any nearby eligible noncentral ordinate. The original pin and its reflected partner at $E$ are distinct by the exterior box.

## 11. The line of reflection must be diagonal

We keep §10 and use extra free gates in W. The point of the next argument is that an end of a straight interval might just be a dead end of $K$. In that case one cannot test a departure there, but a generic cut *before* the end removes the entire terminal portion.

### 11a. Eligible positions on the mirror line

Use $S$ as vertical, with $x_E>0$. Choose the positive direction of $y$ so the projection onto $S$ of the original pin abscissa increases with that abscissa. This is possible because a mirror line perpendicular to $L_0$ would give collinearity. Write $m=y_E$. Let
$$
                       F=\{v:(0,v)\in K\}.
$$
A position $(0,v)$ in $K$ is called active here if $K\setminus S$ accumulates there. An interval of $F$ is called pure when none of its positions is active. Suppose the line $S$ furnishes the exact reflected turns at $E$ of §10d. All comparisons in this section are then properties of $K$ and $S$, independent of the stage.

If $v\in F$ and, for all abscissas $a$ just below $1$, twice the ordinate of $(a,0)$ in the new coordinates minus $v$ lies in the interior of $F$, then every active **singleton-fiber** position $(0,v)$ requires that $L_0$ have equation $y=v\pm x$ in these coordinates. Thus $S$ makes angle $\pi/4$ with $L_0$ and $v$ is the ordinate of $S\cap L_0$. We call this the null exception.

Here are details of the test. Use an inner portion of the pin line just short of $E$, where $x>0$, $y-v$ has a strict sign, and the target ordinates are interior to one genuine vertical crossing. The projection varies, so one can avoid the finitely many divisions inside a compact interval by C Theorem 5. If $L_0$ is not a null line, shrink to where $J_v$ has nonzero derivative along it.

There is a genuine short passage $D=(u,w)$ from the vertical to a point off it, as near $(0,v)$ as desired. Indeed an active position with singleton fiber cannot be flat on $S$, and here we use the test only at positions in a nontrivial interval of $F$. Flatness elsewhere would contradict that interval. Use finite chains of traces between the position and nearby positions off $S$ in an arbitrarily small disk, as for nonflat positions in C A7. Take a subpassage of the first trace leaving $S$ with one end on $S$ and the other off. In making comparisons either sign of its final $u$ can be used: reflect the test, interchanging the two genuine approaches to the reflected pin lines.

If $L_0$ is $y=sx+d$, hold $P=(-x_0,y_0)$ the reflection of an inner point on it. Use $A=(x,sx+d+r)$ on a low sweep of the pin interval with $r$ of fixed strict sign. This is available from §10d, as is its reflection. At the first two midpoint equations, with the fourth position on the vertical, the remaining test is
$$
     x=x_0+u,\qquad J_w(A)-J_w(x_0,y_0)=0 .
$$
The vertical position is determined by $y_A+y_0-w$. At the start of $D$ the scalar is $-2(y_0-w)r-r^2$ with fixed strict sign. At its end, with $r$ set to zero for the moment, it is
$$
             2(x_0-s(y_0-w))u+(1-s^2)u^2 .
$$
Choose the terminal sign opposite the starting comparison. For a short enough $D$ the linear coefficient has fixed nonzero sign. Fix $D$ first, then choose the sweep close enough to retain the terminal sign and both midpoint margins. If $L_0$ is $x=x_0$, the first midpoint equation now equates the sweep offset $r$ to $u$. It has strict opposite signs at the $D$ ends with the appropriate reflection. The difference of $J_w$ has strict opposite signs at the ends of the sweep in ordinate.

These are three independent degree signs, imposing the scalar sign on the midpoint roots on its two end faces in the first case. Equivalently interpolate the scalar to a signed affine function of the departure parameter there. Both diagonal lengths stay bounded below by the strict margins. Approximating the held position and the three genuine passages gives a true positive rhombus, the contradiction. This proves the ordinary test. It is the local calculation in ordinary turn[†](#ref-ordinary-turn) §1, with the departure justified at points of $K$ rather than just along a prescribed walk.

### 11b. Overlap of two intervals on the line

For the moment suppose there is **no null exception**. Let $I=[a,b]$ and $I'=[c,d]$ be components of $F$ such that
$$
                       V=I\cap(2m-I')
$$
is a nontrivial interval $[p,q]$. On $V^\circ$ and its reflection, no position is active. Indeed a nonfree position there puts a subinterval of a portal inside the open overlap, contradicting §9b. The remaining active positions are excluded by §11a. This argument also applies at $m$ in the overlap: the ordinary test uses pin abscissas strictly below $1$.

At the left end $p$ one of the two positions is an **inactive terminal point** of its component. If $p=a>2m-d$, test $a$ by §11a, the counterpart being interior. A nonfree contact there would give an open portal in the overlap, again impossible. Thus $a$ is inactive. If $p=2m-d>a$, the same reasoning applies to $d$. In the equality case $a=2m-d$, test $a$. The counterpart is in the interior of $I'$ at pin abscissas just below $1$, so exactly the same argument applies. Nonfree contact is still impossible because a portal at a terminal point of $I$ extends into the overlap. At the other end $q$ make the same argument with the two intervals interchanged. Thus if $q=b<2m-c$ the inactive terminal point is $b$, and if $q=2m-c\le b$ it is $c$.

If the two identified terminal points are on the same copy of the interval, say $a,b$, then $V=I$ and the entire interval $I$ is pure, which is impossible by connectedness of $K$. To justify the endpoint issue, a point of $K$ locally confined to a line has locally just a point or an interval there, by boundary bumping or local connectedness since no nontrivial fiber can be locally so confined. At a terminal point lying on an interval there is therefore a gap beyond it. This proves that a pure compact component would be open as well as closed in $K$.

Consequently one of two descriptions applies.

* The two lower ends $a,c$ are inactive terminal points. The portions from them into the open overlap on both copies are pure.
* The two upper ends $b,d$ are inactive terminal points, again with the corresponding portions pure.

These statements include $I=I'$, interpreting the two copies separately. In the first case choose generic cuts at $r\in V^\circ$ and $r'\in 2m-V^\circ$ with $r+r'>2m$. In the second case choose them with $r+r'<2m$. For $I=I'$ a single cut with $r=r'$ works. They are free gates. After both cuts there cannot remain a pair of positions in $I,I'$ adding to $2m$ on the limiting support of the retained circuit. In the first case the two remaining ordinates would be at least $r,r'$, in the second case they would be at most $r,r'$.

Here is the removal detail. An inactive terminal portion through such an interior cut, with a little slack on the inside, is isolated from the rest of $K$ except through the cutting cross-section. One may use a thin rectangle about it, closing just beyond the terminal point in the gap. On late paths the only entrance or exit is through the gate. After the W operation a circuit of winding one cannot use the part strictly beyond the gate. A portion between consecutive hits entering there stays in the thin rectangle and has zero winding on closure. The complementary retained parts do not enter it. The same holds if the gate is missed or hit only once. The rectangle misses the protected point, and subsequent operations cannot restore the discarded part in the limit.

### 11c. Incorporation in W

Dedicate infinitely many stages of W to each potential endpoint $E$ with its prescribed pin line and side, a countable list. At the end of a dedicated stage use the current finite gate list. For each straight gate on a line $S$ of the above kind, inspect its own component $I$ in $F$ and the component $I'$ at its reflected ordinate $2m-y_b$, if present. Whenever the original position and its partner are interior to these intervals and the pure terminal description of §11b applies, make the stated cuts. The cuts can be imposed just from the geometric condition on these intervals, without prior knowledge of which line will be used. All later fixed-stage limits are subsets of the earlier limiting supports. Thus for this finite list of component pairs no required matched pair at the end remains.

There is no recursive enlargement of the list for the same task. Every new gate comes from one of these very pairs and has its reflected ordinate in the same pair, hence missing on the final retained circuit. All additional gates are on the original support lines. We may keep inactive cuts on the list for genericity but discard their conditions in the incidence argument. In W do this finite extra step after the cover and exhaustion, or use the resulting dedicated stages as a cofinal selection of intermediate stages. All choices are on free arcs. The added finitely many gates at any step are allowed by the same estimates as in §4.

In applying §10d at these dedicated stages, the horizontal gates introduced in the ideal-path modification cannot be on the required mirror line. Their support would be $L_0$ itself. Nor can a required ordinary pure partner on $S$ be restored by that modification, since it cannot lie on the horizontal line segment of $K$ used for it. Thus the matched pair there is subject to the removal just proved. This rules out every line $S$ making an angle different from $\pi/4$ with $L_0$, and it rules out the diagonal cases with the same pure terminal description. In particular a **perpendicular nonfree partner line** is necessary after these cuts, with a mirror bisecting the two directions and a genuine horizontal departure from it in the mirror coordinates required at the null exception.

For the last assertion, the only failure of the inactive-terminal conclusions or the purity assertion in §11b is an ordinary active position at the null ordinate. In the calculation of §11a, when $L_0$ has equation $y=v\pm x$ the terminal expression with zero sweep offset is $\pm 2(w-v)u$. The sign selection still works whenever the departure has an endpoint off both axes through the null position. Hence arbitrarily small genuine departures through the indicated neighborhood may use only the union of the vertical and the horizontal through that position. A departure exists by the same finite-chain argument. Its connectedness yields the horizontal interval. C Theorem 5 supplies a genuine germ.

## 12. The exceptional horizontal germ

Use §11 with $S$ vertical, its null position as origin, $E=(x_E,m)$ with $x_E>0$ and $m=\pm x_E$. We have a genuine horizontal germ in at least one direction from the origin. There cannot be a vertical approached interval having $(2m-\delta,2m)$ in its interior for some $\delta>0$, where the upper endpoint $2m$ itself need not be interior or eligible.

Write
$$
             J(x,y)=x^2-y^2,\qquad R_2(x,y)=x^2+y^2 .
$$
Use $A=(x_1,y_1)$ and $P=(-x_2,y_2)$ near the reflected ends, with $x_1,x_2>0$, and the two germs
$$
                      B=(u,0),\qquad C=(v,w).
$$
At the midpoint and perpendicularity equations we have
$$
 \begin{aligned}
          J(x_1,y_1)-J(x_2,y_2)&=2v(x_1+x_2),\\
          R_2(x_1,y_1)-R_2(x_2,y_2)&=2u(x_1+x_2).
 \end{aligned}                                                   \tag{5}
$$
Indeed $w=y_1+y_2$, $u+v=x_1-x_2$, and either scalar equation is then equivalent to perpendicularity. The first equation tests the side of approach of the vertical, and the second the usable side of the horizontal germ.

Take an exact mirrored turn from §10d in a sufficiently small window at $E$. Use $g=R_2$ or $g=-R_2$ so its derivative is strictly positive along the original pin line toward $E$. Use $g$ levels in a compact intermediate band strictly below the endpoint value $g(E)$. All contacts in this band have $y<m-\eta$ for some $\eta>0$ since the turns approach the original pin line and are chosen after the band. On the entire turn $y\le m+o(1)$ and $y>m-\delta/3$. In particular the sum of an ordinate from the band with any other one is strictly inside $(2m-\delta,2m)$ with slack at a fixed sufficiently late comparison.

As in §9a, for a countable dense list of levels $s$ in the band use nested subturns $T_s$ in $g\ge s$ with ends at level $s$ on opposite sides of the separating original height $z$. Every such trim and its reflection are genuine traces. Take a level $h$ of Hausdorff continuity of this decreasing family. In the common limit there are two contacts $Q_1,Q_2$ at $g=h$ on the two different sides of this height. Their $J$ values differ: the pair $(R_2,J)$ determines the position when $x>0$ and $y$ has fixed strict sign. Both contacts are available as true positions in either copy.

Hold one of these positions in one slot and use $T_s$ with $s>h$ close for the other, applying the reflection to the $P$ slot as usual. Choose which slot to hold according to the sign of the horizontal germ. This makes the necessary value of $u$ in (5) of the allowed strict sign throughout $T_s$. Its magnitude is smaller than the length of a genuine horizontal crossing from the origin by the small turn window. Such a crossing with an endpoint at zero is obtained by compactness from the genuine germ. The actual tests need only its strict interior.

Choose the held contact so that at the *other* contact the difference on the left of the first equation of (5) has the sign of $v$ on the vertical approach. Now choose a sufficiently close approach traversing a fixed compact interval containing all required sums of ordinates with room. Its $v$ is of fixed strict sign and small enough to preserve this comparison. After fixing it choose $s>h$ close enough that $T_s$ contains positions near both contacts. At the one near the held position the residual of the first equation now has the opposite strict sign, by the positive minimum of $|v|$. Trim between these two positions on the moving passage. These choices keep $s-h$ fixed and positive for the test on the actual polygons.

Use (5) and $w=y_1+y_2$ as the three face tests. They have the required strict signs on the moving slot, horizontal passage and vertical approach, respectively. Their sum relation recovers the remaining midpoint equation since $x_1+x_2>0$. The degree persists under the errors in the horizontal slot, for instance by using the two midpoint equations and perpendicularity in the equivalent forms (5) with terms tending uniformly to zero. Diagonal lengths are bounded below. This proves the claimed impossibility.

## 13. Mirror coverage on the whole pin interval

We continue the case left by §11. There are arbitrarily late stages with the necessary generic and terminal cuts. At each, let $U_k$ be the fixed-stage limiting continuum of §10, with the turn reaching $E$ and returning to the abscissa $l$, chosen independently of $k$. It uses the diagonal mirror $S$ of §11 near $E$. Write $O=S\cap L_0$. In the original coordinates $O=(c,0)$ and the partner line $L_1$ is vertical, $x=c$. Since $O$ belongs to $K$ and has two perpendicular germs by §11, it is nonflat. In particular $c$ is outside the open concentric triple of $J$. The nonfree interval of the $P$ projection cannot contain $O$ either.

**Claim.** For every $l<a<1$ some tuple of $U_k$ with $A=(a,0)$ is a mirror tuple on this same $S$, with $B,C$ both on $S$ and $P$ the reflection of $A$. No actual pin height monotonicity is assumed.

There can be no mirror on the other bisector. Its reflected ordinate in the original coordinates would have the opposite sign from that of the partner at $E$, whereas the connected partner interval avoids $O$. At a mirror tuple the corresponding two positions on $S$ may of course also form a square. By §10b, failure of the claim on an open abscissa interval means there are only squares there, with $B,C$ on the two distinct bisectors. Indeed tangency at one gate gives a mirror, and each transverse limit is a square with these lines, including any limiting zero slot. If one position is at $O$ and the tuple is a square, its other position must be on $S$ because the sign of the partner ordinate has already been fixed. It is therefore a mirror on $S$, also excluded on this interval.

Choose a smaller closed interval $[L,N]$ in the open failure set, avoiding all of the finitely many exceptional abscissas in §2. For any connected actual pin subpassage staying in these bounds and having abscissa span bounded below, use connected crossings of its parameter interval in the actual root families before taking first limits. The entire first-limit subpassage is on a level
$$
                        (x-c')y=t\ne0,\qquad c'\longrightarrow c
                                                               \tag{6}
$$
as $j$ increases. Indeed these connected families use just one gate, always adjacent, and are transverse at their gate line by the square description on this closed interval. A nongate support or a nonlinear gate cannot occur by §5 and §10b. Exactly as in §10d, G §5 leaves only the nonlinear pin level, with a fixed list of directions. Its limiting asymptotes are $L_0,L_1$. This proof by subsequences works for every choice of subpassages of the stated width. Thus for all sufficiently late $j$ the abscissa direction of increasing height in (6) is fixed, independently of the subpassage, since $c$ is outside the pin interval. In particular a return to the same abscissa is a return to precisely the same height.

Suppose first that the height in (6) decreases as abscissa increases. The pin turn is oriented with the first end below $z$ and the last end above $z$. Before the first hit of $z$ take the **last** hit of $x=L$, and then the first subsequent hit of $x=N$. All hits of $z$ are to the right of $N$ with slack. Use limits of these cuts at fixed $j$. The crossing goes down by (6). Choose a level $h$ strictly between the two end heights by taking the value at the midpoint abscissa $(L+N)/2$. Then $h<z$. Every position on the turn at height $h$ is strictly inside the abscissa window, with fixed horizontal margins for sufficiently late $j$, by §6 using the crossing just found. In particular this holds on the actual paths at sufficiently late indices for the fixed $j,h$.

From the first subsequent hit of $N$ just selected to the first hit of $z$ the passage now has to cross $h$ upward. It stays strictly right of $L$ by the last-hit rule. Some excursion from $N$ back to $N$ in $[L,N]$ has ends on opposite sides of $h$. To see this, use the finitely many components left of $N$ that contain a hit of $h$, finite by uniform continuity at the fixed index and the horizontal clearance. There must be an end-sign change among them. The limiting excursion still has the fixed horizontal margin in its width, and the two end heights are strictly separated by $h$ at this fixed $j$, by compactness and absence of any such level position at $N$. This contradicts (6). If height increases with abscissa, start instead at the end above $z$ and use the same argument with decreasing heights required on the return. This proves the claim.

Consequently the partner interval has length at least $1-l$ uniformly. By C Theorem 5 and EP I §1 only finitely many vertical lines can carry such intervals. We can keep $c$ and the choice of $S$ fixed in passing to the subsequent stage limit.

## 14. At most one surviving axis track

Keep a subsequence of dedicated stages with $S$ fixed. Pass to a compact connected limiting tuple set $U$ of §13 in the stage index. The whole $P$ projection lies in a single nontrivial fiber $Y$ by the closed fiber relation and the width bound. Its supporting line meets $L_0$ at $O$, so it misses the nonflat $O$. All positions of the $B,C$ projections are on $S\cup S^\perp_O$, where $S^\perp_O$ is the horizontal through $O$ in the mirror coordinates. Indeed this follows from the mirror and square formulas. Their intersections with $S$ are compact intervals, possibly singletons, by connectedness. Both are nonempty by the mirror coverage. These two intervals use disjoint portions of the quotient walk.

For that last assertion, the inserted axial line in §3 cannot contain any of the indicated positions, since both lines meet $L_0$ only at the nonflat $O$, outside the inserted intervals. The visits are away from the seam time by the same reason. Likewise they are away from the single time of $Y$, since the vertical partner line in original coordinates meets both lines only at $O$. Thus one projection is visited on the open walk arc before $Y$ and the other on the open arc after $Y$. The portions of $S$ visited on these two arcs are compact and disjoint by quotient simplicity and closed graph, including the physical time fibers. Write $F_f$ for all the visited ordinates on $S$, and $I_1,I_2$ for the components containing the two projection intervals. These are disjoint compact intervals. In the notation of §11, they satisfy
$$
                   [2m-\eta,2m]\subset I_1+I_2               \tag{7}
$$
for some $\eta>0$, by §13.

The endpoints of $I_i$ are active. Otherwise every sufficiently close position of $K$ is on $S$, the point is ordinary, and the walk near its single time lifts injectively to the line. Its range extends to both sides there. In a nontrivial $I_i$ any nonfree endpoint belongs to a nonfree interval extending **into** $I_i$, so there is a vertical approach to a short interval on that inside. Indeed the time fiber at an actual visit to a nontrivial quotient fiber cannot be a singleton here. Its two one-sided clusters would both be singleton axial ends by the cluster description. They would use the same one-sided free extension twice, contradicting simplicity. The time fiber is a connected interval on the nonfree line, which is necessarily $S$ by flatness at the endpoint in $I_i$. The finite partition into portals gives the claimed one-sided approach.

**Claim.** One of $I_1,I_2$ is the singleton $\{0\}$ in mirror coordinates, and the other contains a genuine vertical interval just below $2m$.

Suppose both have positive length. If $2m$ is interior to their sum, apply the overlap reasoning of §11b to $I_1,I_2$. At each end of the overlap the designated endpoint is active. A nonfree contact there is impossible by the inside approach and §9b. The ordinary test therefore requires the null exception at each end, including simultaneous alignments by testing the lower endpoint as in §11b. The two positions are distinct since the overlap is nontrivial and the intervals disjoint. This is impossible.

Otherwise $2m$ is the sum of the two upper ends by (7). Each ordinary upper end requires the null exception, since its partner extends below the required height. If one upper end is ordinary, it is $0$ and the other is $2m$. The other cannot be nonfree by §12, a contradiction. If both are nonfree, they have nonfree intervals immediately below. At the finite stages take the exact end matches of §10d. Their two ordinates sum to $2m$, each is ordinary by §10e, and they approach the two upper ends by compactness and the sum. This is impossible as at least one of them must be at or below its limiting end.

A singleton partner $b$ in (7) is active and the other interval extends below $2m-b$. It must be the null position. To include the possibility of a singleton component on $S$ itself, note that at any nonflat point the finite-chain argument of §11a supplies the same genuine departures. At a flat point there is a genuine line germ through it by first exit on realizing curves in a flat rectangle. A transverse germ is itself a genuine departure. Flatness on $S$ with a singleton quotient fiber would give the excluded pure case. Flatness on $S$ with a nonsingleton quotient fiber gives an interval of visited positions on $S$, again excluded. Thus the test in §11a applies in all remaining cases and gives $b=0$. The other interval contains $[2m-\eta,2m]$ as claimed.

**The passage at zero.** The position $O$ is nonflat by §11. The walk through $O$ uses both directions of the horizontal in these coordinates. To see this, take a short enough time interval on either side, with all its physical positions near $O$. At a singleton fiber W §7 supplies arbitrarily short one-sided passages on genuine traces starting at $O$ and containing the walk on a sufficiently short side interval. For instance omit the finitely many projected marks of a suitable ancestor except the initial time, lift closed intervals approaching it into one genuine edge, and use compactness. As in the last paragraph of §11c no such short passage starting at $O$ can reach a point off both axes. Indeed the partner ordinates just below $2m$ are available and the terminal sign calculation uses only a fixed departure to such a point. This puts the walk on the two axes near $O$. Its two sides cannot use the vertical since $b$ was a singleton component of $F_f$. They therefore lie on the horizontal and by simplicity leave in opposite directions. In particular both horizontal germs are genuine by C Theorem 5.

## 15. Two initial choices in the free-gate construction

We give two general additions to W. They concern the *first* time a specified open free interval is used. The choices must be made before forming $f$. Only ordinary free gates are involved. Both additions use the following elementary observation.

Suppose a closed thin neighborhood of a tree meets $K$ on its boundary only through two small transverse sections in ordinary free straight intervals. The neighborhood misses the protected point and is contractible there. At a finite stage suppose all prior joins miss the neighborhood. If we cut at both sections then a subsequent visit to the interior with limiting clearance from the two sections requires a genuine traversal from one section to the other. Indeed on late paths the only entrances and exits are through those sections. On a retained circuit each section has at most one visit, after contracting its own shrinking join. A portion between successive visits of the same section inside the neighborhood cannot be retained since it closes there with winding zero. A circuit wholly inside is likewise impossible. Thus a surviving visit in the interior requires a portion between the two sections. Apart from the end joins this is an original subpassage. The same argument works with earlier joins, as long as their positions are outside the closed neighborhood. Its conclusion at an earlier stage is still necessary for any visit of the final walk, by nesting of the limiting supports.

### 15a. Maximal free straight intervals

Take a maximal open interval of a line on which $K$ is locally that line, with coordinate range $(p,q)$. Here its inner points are two-sided line positions. There are only countably many such intervals by C. Any one met by a simple walk must be used throughout, including the two ends in its physical graph. Indeed the visited set there is relatively closed by compactness and relatively open by local injectivity on the line. An interval with an inactive terminal end of $K$ cannot be used by such a walk, by the same local argument at the outgoing end.

**Rule.** For intervals without such a terminal end, the following choices can be made in W so that whenever the simple walk uses one of them,

1. the whole $[p,q]$ is a single genuine trace;
2. if $p$ lies on a nontrivial fiber, some $[p-\rho,q]$, $\rho>0$, is a single genuine trace. There is the corresponding statement at a nonfree upper end.

To enforce 1 if it fails, choose two generic sections strictly inside the interval such that there is no genuine line trace between them. Such a pair exists by exhaustion from the inside and compactness, and the sections may be moved slightly further apart. Before any other gate on the open interval, process this pair. A thin rectangle with the two sections as ends misses the finitely many earlier gate positions, and near the compact subinterval $K$ is just the line. The initial observation shows that the walk cannot use the interval.

If 1 holds but 2 fails, it suffices to select **one** failed instance, since its purpose is to rule out all use of this interval. Suppose it fails at the lower end $p$. Just below $p$ there is a short axis interval since a nonfree fiber through $p$ is flat and cannot overlap the free interior. First choose $\rho>0$ so small that a flat rectangle at $p$ covers $[p-\rho,p]$ and continues a little past it, missing all earlier gates. At this **fixed** $\rho$ some $r<q$ has $[p-\rho,r]$ not a genuine trace, by exhaustion and compactness. Now take the first gate on this open interval at a generic $\beta$ with $r<\beta<q$. Extend the flat rectangle up to this gate by a thin tube in the pure interval. The walls of the extension may be narrowed in a pure section so the sides miss $K$ and all older gates are still excluded. A small generic tilt at the section itself is harmless.

A visit after this cut strictly between $r$ and $\beta$ in the rectangle has to reach $p-\rho$ in one direction before leaving: a return to the sole $\beta$ gate without this event would close a zero-winding circuit. The limiting connecting portion stays on the axis by flatness near $p$ and purity on the rest. It is a genuine passage, giving the excluded $[p-\rho,r]$ by trimming. Thus this case also precludes use of the interval.

These are first-encounter choices. When an impending new gate requires a preliminary operation on the same open interval, choose the preliminary gate or pair before the requested one, using residual sections throughout. Also include the countable list of intervals successively so no required choice is omitted.

### 15b. Two horizontal exits and terminal branches

Use temporary horizontal and vertical coordinates. Suppose the horizontal line through $O=0$ has ordinary pure open intervals on both sides, neither a terminal portion. Suppose $K$ has a vertical segment $[a,b]$ through $O$, $a\le0\le b$, $a<b$, with each side away from $O$ a pure terminal portion, **including** its outer endpoint when present. In a neighborhood of $O$ suppose $K$ is contained in the two axes.

We can impose the following property. If the walk uses $O$, there is a genuine passage from a short distance to the left on the horizontal to a short distance to the right, contained in the union of the intervening horizontal segment and the whole vertical interval. The distances may be unequal.

Before the first cut on any open terminal portion of this vertical segment, place a section on each horizontal exit, sufficiently close that all previous joins are missed. The vertical terminal portions and $O$ have no previous gates. The required thin neighborhood of this tree exists by purity, the gaps beyond terminal ends and the hypothesis at $O$. Use the initial observation. The choices in §15a at the two exit intervals can be made first and the two sections then taken closer to $O$. The same countable exhaustion convention applies. There are only countably many possible such centers, since they are intersections of lines carrying straight traces.

There is no infinite recursion in either instruction. A maximal pure open interval leading directly to an inactive terminal end cannot be one of the nonterminal intervals used for preliminary cuts. Conversely a cut on the open part of a pure terminal arm can trigger the two-exit rule only at its attachment, the unique other end of that maximal pure interval. In particular the possible extra preliminary cuts during §11c are on nonterminal intervals and do not create an eligible case with both matched positions on pure terminal portions. Both choices are compatible with dedication of stages as in §11c.

## 16. The two genuine passages at a null alignment

Continue §14 in the mirror coordinates. The component $I=[a,b]$ of $F$ at $O$ is nontrivial by §11. Write $[c,d]$ for the component of $F_f$ at $2m$, so
$$
                c<2m\le d,\qquad 0\notin[c,d].
$$

We claim
$$
                     c<2m-b,\qquad d\ge 2m-a.             \tag{8}
$$
Indeed if $b\ge 2m-c$, the active endpoint $c$ is excluded by §11a, since it is nonzero and the target ordinates just below $2m-c$ are interior to $I$. If $c$ is nonfree, its inside approach gives the contradiction by §9b, using positions just above $c$. If $a<2m-d$, the active endpoint $d$ is excluded in exactly the same way when $d>2m$. When $d=2m$, use the ordinary test with targets just below zero, which are still inside $I$. This position cannot be nonfree by §12. This proves (8).

Every position of $I$ other than zero is inactive. For an inner position use §§9b and 11a, since the opposite position is in $(c,d)$. At an outer end other than zero use the same tests, using the inside approach for a nonfree end. For the possible equality $2m-a=d$ with $a<0$, one tests $a$ using the targets just **below** $d$. Consequently $I$ and $[c,d]$ are disjoint: any intersection would include one of the two active endpoints $c,d$ in $I\setminus\{0\}$. This also shows that every present vertical side of $I$ is a pure terminal portion.

Near $O$ the set $K$ is contained in the two axes. Indeed on the two horizontal rays from §14, sufficiently short punctured intervals are pure. Besides C Theorem 5, use finiteness of the portals on a fixed straight segment as in [the compact reduction](matched-excursions.md#reduction) §1, item 2. No nonfree interval on these rays reaches $O$ since $O$ is nonflat. The vertical arms are already pure. If positions outside this cross accumulate at $O$, use finite chains of traces from $O$ to them in a small neighborhood, by nonflatness as in §11a. The first trace leaving the cross must contain $O$, by purity elsewhere on the cross. It must contain a position off both axes, by connectedness and maximality of $I$. This would be a genuine departure of the excluded kind in §11c. Hence §15b applies. The horizontal intervals are nonterminal because the simple walk uses them. We obtain a genuine passage $B$ between the two horizontal sides, with any vertical detours contained in $I$.

Put
$$
                       r=2m-b,\qquad s=2m-a .
$$
The whole open interval $(r,s)$ is pure by §§9b and 11a, using the open counterpart interval $(a,b)$, with the nonzero positions there pure. A nonfree interval there is impossible even at a position opposite $O$, by testing sufficiently nearby levels instead. The point $r$ cannot be active with singleton quotient fiber, by §11a using targets just below $b$ and $r\ne0$. Thus either $r$ is also pure or it is the nonfree lower end of the pure interval. In the latter case it is flat and its nonfree line extends to the left, meaning toward smaller ordinates. The open interval $(r,s)$ is used by the walk since it lies in $(c,d)$.

It follows from §15a that a **single genuine vertical passage** $C$ is available on $[r-\rho,s]$ for some $\rho>0$. Apply the rule to the maximal pure open interval containing $(r,s)$. If $r$ is pure it is in the interior of that interval. If $r$ is nonfree use the lower-end extension. Decrease $\rho$ so this range stays inside $[c,d]$ and disjoint from $I$. The passage can be taken traversing the indicated closed interval, trimming a true trace by its realizing paths.

## 17. The last three comparisons

Use $B,C$ from §16. In the vertical-mirror coordinates use a sufficiently small exact matched turn from §10d about $E$, shorter if necessary as in §9b. Its reflected copies are genuine traces. Write $(x_1,y_1)$ for a pin on this turn and $(-x_2,y_2)$ for a position on the reflected copy. Choose the turn window so small that the whole range of possible $x_1-x_2$ is strictly between the two end abscissas of $B$, and so that $y>m-\rho/3$ on the turn. We will choose the pin in an inner abscissa interval in the **original** coordinates, strictly below $1$, with all its ordinates $y_1<m-\eta$ for some $\eta>0$ in mirror coordinates. For sufficiently late turns $y_2<m+\eta/2$ throughout the whole turn, since all positions approach the original pin line and stay on it up to $E$ in the limit. Consequently
$$
                        r-\rho< y_1+y_2-y_B<s
$$
with slack on the whole of the $B$ passage, including all vertical detours.

There exist a turn, a pin $A$ there, and two positions $Z_-,Z_+$ on that same turn such that
$$
      J(Z_-)<J(A)<J(Z_+),\qquad x(Z_-)\ne x(A)\ne x(Z_+).
                                                               \tag{9}
$$
One can require all three positions in a prescribed fixed original inner abscissa interval with nonempty interior. Indeed on the closed portion of the turn over that interval choose any minimizer and maximizer of $J$. If (9) is impossible, every position having a strictly intermediate value must lie on one of the two verticals in mirror coordinates through the chosen extremes. Otherwise the two extremes and that position work. If this happens on an infinite subsequence, keep limits of the two verticals. Neither is parallel to the original pin line. On a smaller fixed abscissa window avoiding both, every connected subpassage consequently has constant $J$, since it uses only the two extreme values. But $J$ in the original coordinates is a nonzero constant multiple of $(x-c_0)y$, with $c_0$ the original abscissa of $O$, outside the open triple of the original pin line segment. The exact last-crossing and return argument in §13 applied to this window contradicts constancy on the subpassages. This proves (9).

Hold the pin at $A$ and on the reflected genuine trace take a passage between the reflections of $Z_-,Z_+$ for the position $P$. As always these data mean actual positions and passages taken sufficiently late, with the comparisons fixed first. On the $B$ ends the abscissa midpoint equation has opposite signs. On the $C$ ends the ordinate equation has opposite signs by the displayed bound. At their simultaneous zeros on the two $P$ ends one has $x_B\ne0$ by (9), so that $y_B=0$ in the limiting test. Indeed every position of that passage with nonzero abscissa is horizontal. Perpendicularity there is precisely
$$
                            J(A)-J(RP)=0 .
$$
It has strict opposite signs on the two ends.

The degree is odd by interpolating the last test to a signed affine comparison in the $P$ parameter, using the strict signs on midpoint solutions at the $P$ ends. The other two tests have their own independent face signs. Compactness preserves these exclusions and both diagonal bounds, since $A,P$ stay strictly on opposite sides of the mirror and the ordinate ranges of $B,C$ are disjoint. This genuine positive rhombus contradicts collapse.

**Conclusion of §§3–17.** With the free-gate choices in §§11 and 15, suppose the protected limiting walk in the locally connected quotient is simple and a nontrivial fiber is a single portal $J$ with no other nontrivial fiber on its supporting line. It cannot have one Warsaw side through $J$ and an axial side at the other end of the visit. By §4 the two-Warsaw-side case at that portal can also be excluded with the indicated extra choices. These statements concern walks selected by this construction. Simplicity, the single-portal hypothesis and the absence of other collinear fibers have **not** been established here in general.

## Supplementary references

A dagger marks a citation to a separate working note omitted from this collection. The titles below identify the arguments cited in the text.

- <a id="ref-warsaw"></a>Oscillation onto a flat interval in a compact collapse
- <a id="ref-compact-walk"></a>Nested cuts and a limiting walk
- <a id="ref-horizontal-cuts"></a>Additional cuts inside nonfree straight traces
- <a id="ref-portals"></a>Intervals approached by oscillatory passages
- <a id="ref-cluster-sets"></a>One-sided positions at the endpoints of a visit
- <a id="ref-portal-order"></a>Some low traversals have the opposite order
- <a id="ref-paired-portals"></a>Two rising passages with no common free subarc
- <a id="ref-ordinary-turn"></a>Mirror turns at ordinary axis contacts in the compact case
