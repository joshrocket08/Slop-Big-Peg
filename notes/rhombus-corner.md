# Rhombi big peg — the straight-angle limit and fixed side lengths

Let Γ be a Jordan curve bounding a closed region K containing the unit disk centered at O = 0. Write A for the maximum area of an inscribed rhombus. Only its four vertices have to lie on Γ. The desired bound is A ≥ 2. I do not have an unrestricted proof or counterexample.

## 1. The corner in the simultaneous visual angle argument

For the moment use generic smooth data. Given small nonnegative ε,η with positive sum, count labelled pairs of ordered chords
$$
 (p,q)=(m-P,m+P),\qquad(p',q')=(m-Q,m+Q)
$$
with the same midpoint, with directed angles about O equal to $\pi-\epsilon$ and $\pi-\eta$, and
$$
 P\cdot Q<0,\qquad P\times Q>0.
$$
Here $\times$ denotes the two-dimensional determinant. The count is odd for all sufficiently small deficits. **No global exclusion of large rhombi is needed for this local result.** The odd contribution comes entirely from pairs limiting to the same segment traversed in opposite directions.

Let $g$ be a smooth regular positive parametrization and take the ordered radial chords
$$
 R=\{(s,t):g(t)/g(s)\in\mathbb R_{<0}\},\qquad
 H(s,t)=g'(s)\times g'(t).
$$
Use $u=|g(s)|,\ v=|g(t)|$. Generically $R$ is a compact smooth one-manifold, $u=v$ is transverse there, and H has simple zeros there away from those equalities. No chord has both tangents radial. Centered chord directions are distinct up to reversal and no two distinct ones are perpendicular.

These generic conditions only involve independent evaluation and first-jet perturbations at separate parameters. For example the two radial tangency conditions together with the angle are three conditions on two parameters. The parallel-tangent condition is regular in a tangent variable. At centered chords the two components of the vector sum are transverse in the two parameters, which also gives $H\ne0$. Conditions on different centered pairs use four distinct evaluations. The assertions can be imposed by ordinary parameter transversality on separate local charts of the distinct-parameter loci. One can cover those loci by countably many such charts.

There are oddly many unoriented centered chords. Indeed use a smooth signed defining function f, negative inside and positive outside, constant in a small disk and far away. On a half turn of directions and an interval from zero to a sufficiently large radius consider
$$
 (f(re^{i\theta}),f(-re^{i\theta})).
$$
Cut away from the finitely many zero directions. The two radial edges go between opposite diagonal rays, and coordinate exchange and traversal reversal make their argument changes equal. Each change is an odd multiple of π. This gives odd winding around zero.

Restrict R to $v\ge u$. At the two ordered ends belonging to each centered chord the signs of H are opposite. The number of negative ends is therefore odd. On a circle the number of simple zeros is even, and on an interval it has the parity of the number of negative ends. Consequently the number of radial chords with $v>u$ and parallel endpoint tangents is odd.

### Noncoincident limits

At zero deficits each chord is on a line through O. Either the common midpoint is O or both chords lie on the same line. First consider two distinct centered chords. The two midpoint maps have invertible differential, hence each chord is locally parametrized by m. At zero the differential of its angle is a nonzero multiple of $dm\times P$ or $dm\times Q$, respectively. This follows by differentiating the determinant of the two endpoints, which is $2m\times P$ for the first chord. The two angle differentials are independent. Each admissible labelling thus has exactly one local continuation. There are two per unordered pair, since the sign of the dot product fixes relative orientation and then the determinant fixes the order of the two axes. Reversing both vectors preserves both tests.

For two distinct collinear chords with common nonzero midpoint put m on the positive horizontal axis. The inequalities $m\times P,m\times Q\ge0$ hold and at least one is strict for positive total deficit. The specified signs force P close to the positive horizontal direction and Q close to the negative one. Either choice of which chord goes first works, giving two contributions. Indeed the midpoint and angle conditions at four different endpoints are generically transverse. To check rank in vertex space, first take the two midpoints and the two half-chords as coordinates. After matching the midpoints, changing the transverse component of either half-chord changes its own angle to first order because $m\ne0$. With those orientations the determinant has the required strict sign on continuation, even if just one deficit is positive.

### Coincident limits

A common limiting segment with $Q=-P$ must have parallel endpoint tangents, since otherwise the midpoint map is locally injective after reversing the second chord. This also excludes coincidences at a centered chord. Orient the limiting chord from $-u$ to $v$, $v>u$, in axes with m positive horizontal. Reverse the second chord for the local calculation. On each copy of the ordered chord space use
$$
 z=\arg(q/p)-\pi,\qquad l=\text{component of the midpoint along the common tangent}.
$$
These are local coordinates. The midpoint differential has rank one and, on its kernel, the displacements of the two endpoints are opposite. If the displacement at the first endpoint has vertical component h, the angular differential on that kernel equals $h(1/u-1/v)$. This is nonzero for a nonzero kernel vector since the common tangent is not radial.

Write the midpoint in the tangent and normal axes as $(l,G(l,z))$. The determinant of its differential is a nonzero smooth factor times H. Hence $G_z(l,0)$ has a simple zero at the limiting chord. After identifying the l coordinates, the matching equation is
$$
 \frac{G(l,\eta)-G(l,-\epsilon)}{\eta+\epsilon}
 =\int_0^1G_z(l,-\epsilon+t(\eta+\epsilon))\,dt=0.
$$
The right side extends smoothly through zero deficits. The implicit function theorem gives one local branch for every sufficiently small pair of deficits. The determinant and dot product have the required signs by the same orientation check as in the collinear case.

These local models exhaust the count by compactness. In particular distinct collinear solutions at zero deficits cannot accumulate at a coincidence. Near such a coincidence both z values would be zero and matching l would give identical chords. At a centered pair of different directions the local inverse function calculation gives isolation. Chord lengths are bounded away from zero in the angle range used. Thus the odd number of parallel-tangent chords accounts for the entire parity.

For example a circle of radius 2 about $(1/2,0)$ has just one radial line with parallel endpoint tangents, the horizontal diameter. It also has large inscribed squares. The corner mechanism by itself therefore does not distinguish failure from success.

## 2. A length prescribed in advance

In the rest of these notes assume strict failure $A<2$. There is a single compact connected family of genuine oriented parallelograms in positive boundary order
$$
 W,\ D,\ P=D+w,\ B=W+w,\qquad
 U=D-W,\quad w=s e^{i\beta} U,\qquad s>1
$$
whose projection to $(L,\beta)=(|U|,\beta)$ covers
$$
 \sqrt2\le L\le2,\qquad 0<\beta<\pi,\qquad L^2\sin\beta\ge2. \tag{1}
$$
In the generic count, oddly many parallelograms modulo a half turn of the labels have **different winding parities** on their two shorter boundary arcs (the arcs corresponding to the shorter sides). Here each arc is closed by the corresponding straight chord. For arbitrary curves one can require these two parities to differ wherever the chords avoid O, with the limiting convention below. In particular the rectangle subproblem alone has a connected family with shorter side taking every length in $[\sqrt2,2]$.

Here is a proof. First take a smooth generic embedding with the unit disk strictly inside. Let $\gamma$ be a period-one positive parametrization, and $a$ a real lift of its polar argument, with $a(t+1)=a(t)+2\pi$. On the annulus of ordered pairs define
$$
 W=\gamma(t),\quad D=\gamma(t+h),\quad
 d=a(t+h)-a(t),\qquad 0\le h\le 1.
$$
I use mod-two degrees of contact equations. For a prescribed side angle β, use $w=s e^{i\beta}(D-W)$ and the two vector contact equations for P and B with their own two parameters. With one further real scalar base constraint there are five unknowns and five equations. Restrict to $s>1$ and cyclic boundary order. The base never collapses in the counts, and separate positive side lengths and a nonzero sine exclude any change of parameter order.

### Starting degree

At $d=\pi$ modulo $2\pi$, $\beta=\pi/2$, the degree is one. I recall the argument to specify exactly which lift and order are retained. Begin with $d=\pi/2$ modulo $2\pi$, and use axes $W=-u$, $D=-iv$ with $u,v\ge1$. First take
$$
 P=(1+t)u,\quad B=iv,\quad t>0,
$$
with cyclic parameter order and no further restriction on lifts. Ordered boundary pairs $D,B$ with $B=-D$ and lift increment π give oddly many unoriented choices. Using generic names W,D for the two entries of the pair annulus, the functions $d-\pi$ and $|D|-|W|$ are both odd under the free pair reversal involution. There is no common boundary zero. Equivariant homotopy to a once-around angle and radius $2+0.1\cos(2\pi t)$ gives one zero orbit modulo two. This uses the compact one-dimensional zero cobordism of a transverse homotopy, with perturbations made in pairs of disjoint charts interchanged by the involution.

For centered chords of nonzero lift excess $2\pi j$ over π, there are evenly many unordered pairs for each absolute value $|j|>0$. Orient the pair so $j>0$ and take the ordinary degree of the same equations with $d-\pi-2\pi j$ as first equation. The same model has no zeros and no zeros can meet the ends. For a centered pair $D,B$ with signed excess $2\pi j$, count all crossings of the ray a quarter turn after D on the arc from D to B and all crossings of the opposite ray on the complementary arc. The signed counts are $1+j$ and $1-j$ by the endpoints of the lifted arguments. The product is odd exactly for even j. Pair those crossings. The two radii cannot be equal because that would inscribe a centered rhombus of area at least two. Just one of the two orientations places the larger radius at P. The parity is therefore odd. Transversality for the extra crossings can be obtained by independent evaluation perturbations, or checked by first fixing the transverse centered chord and then taking simple angle crossings on the two arcs.

Increase the factor on B from 1 to $1+t$. Next take
$$
 P=((1+t)u,\lambda tv),\qquad B=(\lambda tu,(1+t)v),\quad 0\le\lambda\le1.
$$
All vertices remain distinct. At $t=0$ the forbidden centered rhombus would occur. At the finish $w=(1+t)(u+iv)$, and $U=u-iv$. Rotate w through the shorter angular interval to $(1+t)iU$, with its modulus fixed. The area at zero expansion along this interval is at least $2uv$. Finally turn d from $\pi/2$ to π, keeping $w=(1+t)iU$. The side length is at least $\sqrt2$ throughout, so the zero-expansion wall is still impossible. All expansions are bounded by compactness. This proves the stated degree summed over all base lifts. The sum over all lifts matters for curves with large angular reversals.


### Crossing the prescribed length

Take any pair $(L,\beta)$ in (1). With the base antipodal, the length $l=|U|$ is strictly greater than two. Rotate the translation from $iU$ times s to $s e^{i\beta}U$ at fixed s. The wall $s=1$ remains forbidden as $l^2\sin\beta\ge2$ at the finish and the sine does not go below the smaller endpoint value. Thus the antipodal count remains odd.

Now drop the angle constraint on the base and use the four vector coordinates of the P and B incidences, retaining $l\ge L$ and $s>1$. On this full domain $l^2\sin\beta\ge2$, so the same wall stays excluded. For each integer j cut by
$$
 (2j-1)\pi\le d\le(2j+1)\pi .
$$
The length face cannot meet a cut face since every antipodal pair has length strictly greater than two in this strict-disk calculation. For transverse data the resulting compact one-manifold has evenly many ends. If $a_j$ counts the antipodal solutions with $d=(2j+1)\pi$ and $b_j$ counts the solutions with $l=L$ in this strip, then
$$
 b_j=a_{j-1}+a_j\pmod 2.
$$
All counts have finite support. Thus $\sum_{j\text{ even}}b_j=\sum_{j\text{ odd}}b_j=1$ modulo two. These counts are degrees in the indicated open regions. The same calculation with an arbitrarily small generic perturbation proves it without regular-value assumptions. In vertex space the translation equations are independent, and adding a regular base condition on W and D keeps full rank. Independent evaluation perturbations apply because all four vertices are distinct.

At $l=L$ the integer j is the winding of the arc from W to D closed by its straight chord. The chord's own increment from W to D is the principal argument of $D/W$, since it avoids O. Interchanging the two shorter sides by $(W,D,P,B)\mapsto(P,B,W,D)$ preserves all the incidence conditions, including orientation and cyclic order. It acts freely. Orbits with two even labels contribute twice to the even count, orbits with two odd labels contribute zero, and orbits with different parities contribute once. Hence one can restrict to an even first winding and an odd second winding and still have degree one.

For arbitrary Jordan curves use uniform smooth Jordan approximation and if necessary small dilations tending to the identity, ensuring the unit disk is strictly inside. Strict failure persists by compactness. The length faces remain disjoint from antipodal cuts on returning to the original curve except possibly at $L=2$ and two opposite unit points. For this last case use the closed limiting version explained below. For $L<2$ a sufficiently small homotopy preserves all exclusions by compactness, so degrees carry over in the boundary parameter variables.

### Connectedness and the endpoint convention

For a compact connected parameter region (1) with the unit disk strictly inside, the parity-restricted incidence set is compact and any relatively clopen part has constant degree over the region. Indeed separate that part from its complement by an open neighborhood and use ordinary homotopy invariance along paths with excision. If every component missed some fiber, compactness and equality of components and quasicomponents would give a finite cover by clopen subsets missing fibers. Refine it to a disjoint clopen partition. Each part would have degree zero, contrary to the total odd degree. Thus one component covers (1). The same applies to the rectangle subinterval by itself.

In general take Hausdorff limits of these compact connected sets along the approximations. All prescribed parameters survive. The area bound on the equality wall prevents $s\to1$, and all vertices stay separated. At length exactly two a shorter side can pass through O. On such a side the winding is undefined, so the winding assertion at that endpoint is only a limiting assertion. At every configuration with neither short side through O, winding persists by uniform convergence. If just one is straight through O the endpoint convention makes no assertion about its winding.

The same proof works with an upper cutoff given by the shortest chord through O instead of 2, taking a limit at that length. For instance, if every pair of opposite radii on Γ has sum at least 2.8, the connected rectangle family must include every shorter side from $\sqrt2$ through 2.8. The shortest radial chord exists by compactness and is at least 2.

## 3. A family of equilateral triangles with two independent winding tests

Put $L_0=\sqrt{4/\sqrt3}=1.51967\ldots$. Again assume $A<2$. Consider counterclockwise equilateral triangles $V_0,V_1,V_2$ inscribed in the positive parameter order with side L. Indices below are modulo 3. Let $e_i$ be the oriented edge from $V_i$ to $V_{i+1}$, and let $C_i$ be the corresponding positive boundary arc closed by the reverse straight edge. Define
$$
 k_i=\operatorname{wind}(C_i,O)\pmod2,\qquad
 R_i=V_{i+1}+V_{i+2}-V_i,\qquad
 x_i=\operatorname{wind}(C_{i+1},R_i)\pmod2 .
$$
Thus $R_i$ is the reflection of $V_i$ in the opposite side. Each x tests the arc opposite the vertex being reflected. The four points of the completed rhombus would have area $\sqrt3 L^2/2$, so $R_i$ is off Γ whenever $L\ge L_0$. It is also off the opposite edge. Hence x is always well defined on this range. These bits use winding of the specified closed arcs. They need not be the interior indicators of the full Jordan region.

**Conclusion.** There is a single compact connected family of such triangles taking every $L_0\le L\le2$, with the labels chosen so that
$$
             (k_0,k_1,k_2)=(0,0,1),\qquad x_0\ne x_1.       \tag{2}
$$
The three x bits are constant on the family. The k convention at a chord through O is the limiting convention from Section 2. Even the integer windings in the definition of x remain constant. For generic smooth data with the unit disk strictly inside the mod-two count in (2) is one at a regular prescribed length. There is one choice of starting vertex once the k bits have the displayed pattern.

**Proof.** Start with the fixed-L count of Section 2 at $\beta=\pi/3$, using only the even first k restriction. In complex notation put $U=D-W$, $V=e^{i\pi/3}U$. The two new points start as $B=W+(1+t)V$, $P=D+(1+t)V$ with $t>0$. Make the two deformations
$$
 \begin{array}{ll}
 B=W+(1+(1-\lambda)t)V,& P=D+(1+t)V,\\
 B=W+V,& P=D+V+t(V+\lambda U),\qquad 0\le\lambda\le1 .
 \end{array}
$$
The two vertices remain distinct from the base because their signed heights are positive, and $P-B$ has positive component along U. At $t=0$ the same forbidden rhombus would occur. Uniform boundedness of t follows from the height of P. Thus the endpoint degree is odd.

Now $W,D,B$ form an equilateral triangle in positive parameter order. The remaining vertex P runs outward from $D+V=D+B-W$ perpendicularly away from the opposite edge DB. Cyclic order of the four parameters puts P on the arc D to B avoiding W. The parity of intersections of that arc with this outward ray is exactly $x_0$ for $(V_0,V_1,V_2)=(W,D,B)$. Indeed the closing segment cannot intersect the ray and the ray starts at the reflected point. Counting intersections with a half-line gives the winding modulo two. This equality also follows by perturbing the direction slightly if needed.

Hence at a regular level we have the identity
$$
             \sum_{\text{unlabelled positive triangles}}
             \sum_{i:k_i=0} x_i=1\pmod2.                    \tag{3}
$$
The word positive includes both the geometric and the boundary order requirements. For $L<2$ none of the triangle edges passes through O, so each k is locally constant. For $L\le\sqrt3$ with the unit disk strictly inside, O is outside the triangle. Its circumradius is $L/\sqrt3\le1$, and if O were a convex combination of its vertices, the corresponding weighted mean squared distance to O would be at most the squared circumradius. This contradicts strict disk avoidance. Summing the three closed-arc windings gives the winding of Γ minus that of the triangle. Thus $k_0+k_1+k_2=1$ modulo two. Three odd bits give no contribution to (3). With just one odd bit there is a unique cyclic labelling as in (2), and its contribution is $x_0+x_1$ modulo two. This proves the odd count at the initial length $L_0$.

To continue, impose the three vertex equations of an equilateral triangle with prescribed side L using position, frame angle and the three boundary parameters as variables. There are six real equations in six variables. A generic perturbation of the three evaluations makes the prescribed initial level regular. The fourth evaluation on the ray at hits above is distinct from these three and likewise gives transverse hits. Equivalently use the triangular system of equations for the triangle followed by the two ray-contact coordinates. In the open set with the fixed k pattern and $x_0\ne x_1$, the degree cannot disappear as L increases up to 2. No k can change because an opposite-ray chord is longer than two, and no x can change because the completion rhombus is too large. No vertices can collide, and order persists. This argument uses the triangle containment estimate only at the initial level. The clopen separation argument from Section 2 now gives the connected family. Take limits for arbitrary Jordan curves as before. In particular at every $L<2$ of this family the origin is outside the triangle, since the sum of the k bits is odd. All the other parity conclusions follow by persistence away from the forbidden contacts.

For example if the x bits on the selected family are $(1,0,0)$, the arc $V_1$ to $V_2$ crosses the outward perpendicular ray starting at $R_0$ oddly, whereas the arc $V_2$ to $V_0$ crosses the analogous ray from $R_1$ evenly. The first ray gives a fourth contact with distance strictly greater than $\sqrt3 L$ from $V_0$. This forms a kite, with one half of its symmetry diagonal extending beyond the length needed for a rhombus.

A curve on which every eligible equilateral triangle at some prescribed $L\in[L_0,2)$ fails (2) therefore satisfies the sharp rhombus inequality. The statement allows folds of the polar angle and arbitrary diameter.


## 4. Isosceles triangles and an identity using integer windings

The distinction between integer and mod-two windings gives more. Let $A_0,B_0,C_0$ be a positively ordered isosceles triangle in the plane and on Γ, with
$$
 U=B_0-A_0,\quad V=C_0-A_0=e^{i\beta}U,\quad |U|=L.
$$
Temporarily abbreviate the three vertices by $a,b,c$. Write $[p,q]_{\Gamma}$ for the positive boundary arc from p to q closed by the straight chord from q to p. Define the **integers**
$$
 i=\operatorname{wind}([a,b]_{\Gamma},O),\qquad
 j=\operatorname{wind}([c,a]_{\Gamma},O),\qquad
 x=\operatorname{wind}([b,c]_{\Gamma},b+c-a).
$$
The reflected point $b+c-a$ is off Γ on (1), since it completes a rhombus of area $L^2\sin\beta$. This also puts it off the closing segment. For the parity calculation first suppose the centered unit disk is strictly inside.

**Theorem.** Under strict failure, one connected family of these triangles covers all of (1) with i even, j odd and x odd. There is also one with i odd, j even and x odd. In fact i,j,x themselves are constant on each family. As before, a limiting family is available if the disk touches the boundary, using the convention at straight chords. One can simultaneously track a fourth contact on the arc from b to c on the outward perpendicular ray from $b+c-a$ away from the line bc. Thus there is a family of genuine kites in each case.

### Calculation at the equilateral triangle

At $L=L_0$ and $\beta=\pi/3$ let $n_{ij}$ be the number modulo two of the labelled triangles with those two exact integers and x odd. For now take generic smooth data. Write $b_i$ for the fixed-side degree in strip i in Section 2. Then
$$
 \sum_j n_{ij}=b_i,\qquad
 \sum_i n_{ij}=b_j,\qquad
 \sum_{i+j=q} n_{ij}=0\quad(q\in\mathbb Z).                 \tag{4}
$$
The first identity follows exactly from the two deformations in Section 3, retaining each integer separately. For the second use the base $c,a$ and the angle $\pi-\beta$. The translated points are initially $b+tU$ and $b+c-a+tU$. Reduce the expansion at b to zero keeping the expansion of the reflected point, then replace the latter expansion vector $tU$ by $t(U+\lambda V)$. Use the linearly independent U,V as coordinates. The coefficient of U of each moving point relative to a is at least one. The coefficient of V in their difference is at least one in absolute value. Thus all contacts stay distinct. The order is $c,a,b,p$ where p is the fourth point. The same cyclic restriction and outward ray occur at the finish. The strip degree for a fixed L is independent of β in the allowed angular interval at that L, giving the same $b_j$.

For the last identity the third winding about O, for $[b,c]_{\Gamma}$, is exactly $1-i-j$. Indeed the initial triangle misses O by the circumradius test. Fix the opposite base $b,c$ of length $L_0$ and this third winding. In the moving frame of that directed base, let m be the midpoint and n the positive unit normal. Use
$$
            a=m+h n,\qquad p=m-(h+t)n,\quad t>0.
$$
Initially $h=\sqrt3 L_0/2$ and this counts precisely the x contributions for that third winding. Now increase h beyond the diameter. At $t=0$ the area of the rhombus would be $L_0h\ge2$. Contact order is retained and the winding on $b,c$ remains defined. There are no solutions at the finish. This gives the last identity. It is important that neither individual i nor individual j is retained during this last motion.

All sums are finite. In the anti-diagonal identity use the weight $\binom q2=q(q-1)/2$, also for negative q. The identity
$$
 \binom{i+j}2=\binom i2+\binom j2+ij
$$
and equality of the two marginals cancel the first two terms modulo two. Thus
$$
           \sum_{i,j\ {\rm odd}} n_{ij}=0\pmod2.
$$
By Section 2 each marginal has odd total in both parity classes. The resulting parity table, with rows for i and columns for j in the order even, odd, is
$$
                         \begin{pmatrix}0&1\\1&0\end{pmatrix}.      \tag{5}
$$
Working with windings reduced modulo two from the outset would also allow the identity matrix and would miss the conclusion.

### Continuation

Use the four positions $a,b,c,p=b+c-a+t(U+V)$ with $t>0$ and cyclic order $a,b,p,c$. The variables for fixed L and β are a position in the plane, a rotation, t and four boundary parameters, against eight real contact coordinates. This gives the same mod-two counts as the outward ray calculation. Restrict to one off-diagonal parity class and to x odd. The total degree is one by (5), since each triangle contributes the parity x. The forbidden wall is $t=0$, and $|U+V|$ is bounded away from zero on (1), so t is bounded. The reflected point avoids Γ, and a variation of the closed arc cannot change x. The two leg windings are constant since the leg lengths are at most two. This proves homotopy invariance throughout the stated domain. The compact connected family argument and passage to a general Jordan curve work as in Section 2. For example at $L=2$ every apex angle from $30^\circ$ through $150^\circ$ is covered. At $30^\circ$ the apex and the fourth contact have distance strictly greater than $4\cos15^\circ$.

The odd x gives an additional separation statement for the original three-contact family. Every path from the reflected point to infinity must intersect the closed opposite arc, because its winding changes. A ray going away from the opposite side cannot intersect the closing segment and therefore meets the actual boundary arc. This argument does not put the reflected point on Γ.


## 5. A use of the attached planar peg notes — a genuine crosscut

The useful step in Section 12 of *Planar-Peg-Notes(3).md* is to split a chord at the intervening intersections with Γ. In those notes the quantity being added is area modulo the total area. Here the quantity will be a difference of two winding numbers, so that a single component of the complement of the intersections has to do the separating. No boundary length estimate is needed.

Call a segment J a crosscut if its endpoints lie on Γ and its open segment misses Γ. For an interior crosscut avoiding O, use the piece of the interior cut off **away from O**. For an exterior crosscut use the **bounded exterior piece**. Denote the selected open piece by $D_J$. It has boundary consisting of J together with one of the two arcs between its endpoints. Write
$$
 H(J)=\sup_{z\in D_J}\operatorname{dist}(z,\operatorname{line}(J)).
$$
This measures depth perpendicular to the cut and allows the region to bend back.

**Theorem.** If $A<2$, there is a crosscut J avoiding O such that
$$
 |J|<\sqrt6-\sqrt2=1.035276\ldots,\qquad
 H(J)>\sqrt{2+\sqrt3}=1.931851\ldots.                  \tag{6}
$$
In fact a specific point in $D_J$ has the stated depth, and its mirror image in the cut line lies on Γ. Thus for the sharp inequality it suffices that all the indicated short crosscuts have depth at most $(1+\sqrt3/2)|J|$. This includes a test on both sides of the boundary and does not restrict the diameter.

**Proof.** Choose $L<2$ sufficiently close to two and $\beta<\pi/6$ sufficiently close to $\pi/6$ such that
$$
 L^2\sin\beta>A,\quad d=2L\sin(\beta/2)<\sqrt6-\sqrt2,\qquad
 h=L\cos(\beta/2)>\sqrt{2+\sqrt3}.
$$
Such a choice is possible by decreasing the angle first and then the length. Start at the equilateral count from Section 4. Retain the two opposite leg parities, x odd, and **also** the base winding about O even. The last test is automatic initially, by the integer sum of the windings. Increase the equal leg length at angle $\pi/3$ to the chosen L, then decrease the angle at this fixed L. Both legs and the base stay below two, so all three windings about O persist. The area on the wall stays above A. This permits the extra small change of angle beyond (1). This proof works for a disk touching Γ as all lengths for this motion are strictly less than two.

With $a,b,c$ as in Section 4, put $z=b+c-a$. We have $|b-c|=d$, and z and a are on opposite sides of the line bc at equal distance h from it. Also
$$
 \operatorname{wind}([b,c]_{\Gamma},z)\text{ is odd},\qquad
 \operatorname{wind}([b,c]_{\Gamma},O)\text{ is even}.
$$
Neither test point is on the chord or on Γ. For an oriented loop T consider the additive integer
$$
 I(T)=\operatorname{wind}(T,z)
              -\operatorname{wind}(\Gamma,z)\operatorname{wind}(T,O).
$$
It vanishes on Γ and is odd on $[b,c]_{\Gamma}$.

Subdivide the chord bc at finitely many points of its intersection with Γ, in order **on the chord**. The I values of the corresponding closed arcs add to the original I. Chord segments add directly, and the concatenation of the chosen positive boundary arcs can differ from the original one by whole extra circuits of Γ, on which I vanishes.

For clarity this works even for a Cantor set of intersections. By uniform continuity of the inverse parametrization, two sufficiently close boundary points are joined by a boundary arc of diameter less than half the smaller distance of O and z to Γ. Closing that small arc gives zero winding at both points. The other choice of arc therefore also has I zero, up to reversal and a circuit of Γ. Choose $\epsilon>0$ so that chord intervals shorter than $3\epsilon$ have this property. Include the endpoints of all complementary gaps of length at least $\epsilon$, both original endpoints, and a finite $\epsilon$-net of the intersection set in the subdivision. Any consecutive interval of length at least $3\epsilon$ must itself be a gap. Otherwise the middle portion at distance greater than $\epsilon$ from either end lies in a gap of length at least $\epsilon$, whose ends have already been included. Hence all nonzero contributions come from actual crosscuts.

At least one crosscut J has nonzero I. Close it by the arc bounding $D_J$, changing orientation if necessary. Since O is outside that piece its winding about O is zero. The loop is simple, so its nonzero I means $z\in D_J$. Its line is the original line bc, so $H(J)\ge h$ and $|J|\le d$. This proves (6).

This construction allows a connected set of **witnesses** with the same type of cut. For example first choose the strict inequalities on d and h in (6), then take a sufficiently small closed rectangle of $(L,\beta)$ about that choice. The degree restricted by all three side windings and the odd x persists throughout. Take a covering component as in Section 2. The point z is continuous and avoids Γ on this component, hence is always interior or always exterior. The selected gap on bc can change. This does not prove a continuous choice of sub-crosscut.

The alternative between interior and exterior is real in the argument. If z belongs to the region, the cut separates z from O. If z is outside, the cut separates z from infinity in the exterior. Treating an exterior cut as an interior neck would leave a gap.

### Both original boundary arcs of the actual sub-crosscut

The short cut just obtained also has the following property. If $w=|J|$, **both** of the boundary arcs joining its endpoints have diameter strictly greater than
$$
                 \sqrt{2+\sqrt3}\,w .
$$
This is a condition on genuine crosscuts, even when the original segment $bc$ is not one.

For the selected arc its convex hull contains z because it contains the closed region bounded by that arc and the closing segment. The projection of z to the cut line has distance at least $w/2$ from one of the endpoints. Hence the diameter of the hull, which equals the diameter of the arc, is at least $\sqrt{h^2+w^2/4}$. Divide by w and use the strict ratio in (6). For the other arc the closed loop has nonzero winding about O. If the cut avoids the open unit disk, this loop has the entire disk in its convex hull. If the cut meets the open disk, the component of the open disk minus the cut containing O contains an open half-disk bounded by a diameter parallel to the cut. This follows because the endpoints of the cut cannot be inside the open disk. Winding is constant on that component. In both cases the second arc has diameter at least two, sufficient since $w<\sqrt6-\sqrt2$.

Thus the bound also follows if for every crosscut shorter than $\sqrt6-\sqrt2$ one of its two boundary arcs has diameter at most $\sqrt{2+\sqrt3}$ times its length. The distinction from the chord condition in Chapter 20 of the earlier rhombus companion is that one only has to inspect segments whose interiors completely miss Γ.

### Version depending on the actual radial chords

Let m be the minimum length of a chord through O, so $m\ge2$. All that matters for persistence of the three windings is that the three sides stay shorter than m. One may take L arbitrarily close to m from below and β arbitrarily close to $\arcsin(A/m^2)$ from above, retaining $L^2\sin\beta>A$. Start with the same equilateral count and follow the preceding path. For positive A it follows that
$$
 \sup_J\frac{H(J)}{|J|}
 \ \ge\ \frac{m^2+\sqrt{m^4-A^2}}{2A}.                      \tag{7}
$$
Indeed $h/d=\tfrac12\cot(\beta/2)$. The cuts in this limit have lengths at most $\sqrt{2m^2-2\sqrt{m^4-A^2}}+o(1)$. The argument for (6) includes $A=0$ directly.

For example if every short cut in (6) obeys $H(J)\le C|J|$, $C\ge1+\sqrt3/2$, then for $m=2$ the inequality gives $A\ge16C/(4C^2+1)$ in the strict-failure case. Indeed the limiting chord bound is strictly below the threshold in (6) when $A<2$. If $C=2$ this gives $32/17$. The cutoff value $1+\sqrt3/2$ gives the sharp conclusion $A\ge2$. An arbitrarily narrow and deep finger of a Jordan region need not obey this depth condition. For example attach the rectangle $[0,4]\times[-\epsilon,\epsilon]$ to the closed unit disk, with $0<\epsilon<1/10$. The vertical cut at abscissa one has length $2\epsilon$ and separates a piece of depth three. In fact the point $(3,0)$ lies in that piece and its reflection $(-1,0)$ is on Γ. Yet the four unit circle points with arguments $45^\circ,135^\circ,225^\circ,315^\circ$ give an area-two square. This example tests (6) and the reflection observation, not the full set of winding constraints. The subdivision by itself does not settle that case.

## 6. Counting both short sides together

Section 18 of the attached notes prompted a check of the **integer** degree with prescribed shorter side length. There is an additional conclusion. For each parameter pair in (1) with $L<m$ there are at least two geometrically different parallelograms of the stated kind. One has different winding parities on the two short sides and one has equal winding parities. In particular there are two such rectangles at every $\sqrt2\le L<2$. Each of the two types separately has a connected family covering the parameter range, with the usual limiting convention if $L=m$. At a straight chord the two limiting families are not asserted to be disjoint.

Indeed in the full cyclic, positively oriented count, omit the cuts on d and take the quotient by shifting the four labels by two. A general configuration here has position W, direction angle θ of U, scale $s>1$, and four boundary parameters. Its target consists of the four vector contact equations. The involution on the variables sends
$$
 (W,\theta,s)\longmapsto(W+U+s e^{i\beta}U,\theta+\pi,s)
$$
and permutes the four boundary parameters by a double transposition. It preserves orientation, as does the corresponding permutation of the four target blocks. It is free. Thus the two representatives have the same local degree sign. The signed total on the quotient is zero. Increase L past the diameter keeping β fixed. The forbidden wall remains excluded since $L^2\sin\beta$ increases. There are no zeros at the end. One can either do the oriented homotopy count on the quotient in charts, or count on the labelled space and divide the signed sum by two at a regular level.

Thus the unweighted quotient count is even. In fact the same parity follows directly from an unoriented quotient cobordism. Its mixed-parity part is odd by Section 2, hence its equal-parity part is also odd. Order and parameter loop windings are locally constant on this latter part, up to the simultaneous exchange. The connected-set argument applies on the compact quotient. A connected family on the quotient suffices for the geometric statement. If labelled families are desired one may lift by the double cover. A component of the preimage of a compact connected set maps onto that set. Indeed if the preimage is disconnected, the images of any two complementary clopen pieces have locally constant fiber cardinalities, so both are one-sheeted.

For generic approximants both parities survive on every compact subrange $L<m$. For general curves they pass to limits because winding is unchanged for a closed loop missing O. As $L$ approaches m use a Hausdorff limit of the covering families on increasing compact parameter domains. At a parameter with $L<m$ the two limiting types cannot be the same configuration. Changing both short-side labels preserves whether their two parities agree.


## 7. Prescribing both parallel lines relative to the disk

Here is a different degree calculation suggested by varying the shape in the attached notes. As throughout Sections 2–8, assume strict failure. It does not require a selector. For any
$$
        -1<u<v<1,\qquad v-u\ge\sqrt2,
$$
there is a rotation of the coordinate frame about O and a quadruple of boundary contacts
$$
 (u,y),\quad (v,z),\quad (v,z+L),\quad (u,y+L),\qquad
 y,z>0,\quad L^2>(v-u)^2+(z-y)^2.                            \tag{8}
$$
The parameters u,v are prescribed, the frame angle is free. There is no order restriction on the boundary. In particular both parallel chords lie in the upper half-plane of this frame and their height intervals overlap. Their common length is strictly larger than the distance between their lower endpoints. At $u=-1/\sqrt2,v=1/\sqrt2$ both lower heights are at least $1/\sqrt2$ and both upper heights exceed $3/\sqrt2$. The conclusion persists as an odd degree over the full domain of offsets, and a single connected family covers each compact convex subdomain.

**Proof.** Start at $u=-s,v=s$ with $s=1/\sqrt2$. In the four unknowns (frame angle, y, z, L) use the four evaluations of a signed defining function. Impose $L>d$, where $d^2=4s^2+(z-y)^2$. The wall $L=d$ would inscribe a rhombus of area $2sL\ge2$. At a contact neither vertical chord has an endpoint on the horizontal axis, since both axis points are inside the unit disk. Classify a chord as upper, lower or straddling, according as its two ordinates are positive, negative or on opposite sides of zero. An upper and a lower chord cannot occur together since $|y-z|<L$.

Ignore these classes for a moment. The free involution
$$
 (\theta,y,z,L)\longmapsto(\theta+\pi,-z-L,-y-L,L)
$$
describes the same contacts. Modulo this involution the total count is even. Indeed increase s beyond the radius of the whole curve. The wall stays excluded and all variables at zeros are bounded. This is a mod-two homotopy count on the quotient, since the four evaluations are just permuted.

The quotient count with *both chords straddling* is odd. To see this, if the left lower height is y, then $-L+s\le y\le-s$, and the same holds for z. Therefore
$$
 |y-z|\le L-2s,\qquad d^2\le4s^2+(L-2s)^2\le L^2.
$$
Work first with the unit disk strictly inside. Then $L>2s$ and the final inequality is strict. For this straddling count alone interpolate the signed function to one for a circle containing the unit disk strictly and with a nonzero, sufficiently small center displacement. All zeros remain outside the unit disk, hence the strict inequalities hold throughout this comparison. On the test circle the vertical chords have the same length exactly when the horizontal component of the center is zero. This happens twice per turn, giving one orbit. These solutions are simple, since the difference of squared vertical chord lengths is a nonzero constant times the horizontal center coordinate, and the individual circle contacts are transverse on the lines.

Orbits with just one straddling chord give an even count. Choose the representative for which the left side straddles. The full labelled count with left side straddling and right side unrestricted is zero modulo two. Keep $u=-s$ and move v to the right past the whole curve. The straddling restriction at the left stays valid, and the width remains at least $\sqrt2$. Both-straddling solutions contribute twice to this labelled count. This proves the assertion for the mixed orbits.

Consequently the remaining quotient count is odd. The only possibilities are two upper chords or two lower chords, and the involution exchanges them. Choosing the upper representative proves (8) with odd degree. Now move u,v in the displayed convex domain. The strict wall $L=d$ remains excluded by the area test and neither lower endpoint can pass through ordinate zero. This proves the continuation and the claimed connected-family statement by the same compactness argument as before.

For the generic degree calculation, four distinct point evaluations can be perturbed separately at each quadruple. The homotopies on the quotient preserve the free symmetry by using the same perturbed defining function on all four slots or by perturbing in disjoint paired charts. If the disk touches the boundary, approximate with the strict disk condition, as before. Inequality (8) persists because equality would give a forbidden rhombus. The two lower ordinates stay positive for the strict offset inequalities.

For a concrete application, suppose for **one** pair $u,v$ in the displayed range that for every rotation, at least one of the two upper half-lines meets Γ in a set of diameter at most $v-u$. The desired sharp area theorem follows. This is a test on the actual contacts of both upper half-lines. Outside those half-lines, no bound is put on the curve.


## 8. Moving the starting points of the two rays

In the last result let the frame turn through an angle $\theta$. In this frame allow two starting points $p=(u,c)$, $q=(v,d)$ in the open region with $v-u\ge\sqrt2$. They need not have the same height. Use the upper vertical rays starting at these points. In (8) replace the two positivity requirements by $y>c,z>d$.

Any loop of such choices homotopic through admissible loops to the rotating diameter pair at offsets $\pm1/\sqrt2$ has odd degree. Indeed the two new lower walls put a contact at an interior point, and the equality-of-lengths wall is still forbidden. Here the loop parameter replaces the angle variable in the degree calculation. One can also start with any odd number of traversals of the reference loop. In particular a single admissible loop on which, at every parameter, one of the rays has contact diameter at most $v-u$ would settle the problem for that region.

There is a convenient way to make such loops that permits returns of the polar angle. Let q traverse any interior loop winding once about O and staying at radii at least $1/\sqrt2$. Take the positive horizontal direction to be $q/|q|$. Set $p=(-1/\sqrt2,0)$ in this frame. This loop has the required homotopy. To see this, first shrink the part of the interior loop outside a circle of fixed radius $r_0\in(1/\sqrt2,1)$ **topologically** in the annulus between that circle and Γ. Explicitly the part of the open Jordan region at radii at least $r_0$ is homeomorphic to a half-open annulus, by the planar annulus theorem. It retracts onto its inner boundary. Points of radii below $r_0$ can first be moved to $r_0$ radially within the unit disk. A loop on the resulting circle is classified by its winding. Keep the frame tied to the direction of q throughout. This avoids moving any distant point radially across a possible gap in the actual region.

For this choice (8) forces a pair on the ray through q perpendicular to the radius, with a second pair on the opposite offset line, common length larger than $|q|+1/\sqrt2$. One may use $p=(-s,0)$ for any $1/\sqrt2\le s<1$ with the same loop. An arbitrary pair of independently selected interior points need not give an admissible loop. I have not established existence of a loop avoiding the necessary contacts for every region.

## 9. Translating the deformation formula in the attachment

This is a separate calculation using the hypotheses and normalization of (81) in Section 26 of *Planar-Peg-Notes(3).md*. No spectral assertion is necessary for Sections 1–8. For background on the invariant see Greene and Lobb, [Floer homology and square pegs](https://arxiv.org/abs/2404.05179), Sections 2.8 and 4. I use the joint derivative statement of the attached notes as an input here.

Use $M_t=\operatorname{diag}(e^{t/2},e^{-t/2})$, $t>0$, in any fixed rotated frame. Let $F(t,x)$ be the selected action for rectangles on $M_t\Gamma$, with $x$ the logarithm of the ratio of the second side length to the first. At a point with the simultaneous derivative identities, write the rectangle sides as $l e$ and $l e^x Je$, with e a unit vector at angle φ to the expanding axis. Its area $S=l^2e^x$ is unchanged on pulling it back to Γ. The identities give
$$
 F_x=S/2,\qquad F_t=F_x\cos(2\phi).
$$
In fact the strain is the diagonal matrix with entries $1/2,-1/2$. Let U,V be the pulled-back sides. Then
$$
 |U|^2-|V|^2=-2S\left(\sinh x\cosh t+\cosh x\sinh t\cos(2\phi)\right).
$$
Set $x=\operatorname{arsinh}(k\sinh t)$ and $G(t,k)=F(t,x)$. The path at fixed k has $x_t=\tanh x\coth t$, giving the exact tests
$$
 |U|^2-|V|^2=-4\cosh x\sinh t\,G_t,\qquad
 S=\frac{2\cosh x}{\sinh t}G_k.                              \tag{9}
$$
Thus at such a regular point the desired conclusion is exactly
$$
              G_t=0,\qquad G_k\ge\frac{\sinh t}{\cosh x}.
$$
Necessarily $|k|\le1$ at a stationary point. For example $k=0$ tests squares on the stretched curve and $G_t=0$ asks that their sides make angles of $45^\circ$ with the stretch axes.

The abstract test in Section 29 of the attachment illustrates the difficulty even with this change of coordinates. Put $F(t,x)=a_\eta(2\arctan(e^{x+t}))$ with the slopes in (100). At smooth points $F_t=F_x>0$. The first test forces $x=-t$, or $k=-1$. There $F_x=\eta$, so the area predicted at every such point is $2\eta$. This example does not realize the geometry merely by solving the scalar equations. In fact the full two-axis version in those notes cannot describe a generic smooth curve. In every expanding direction it would require, by (81), the first edge parallel to that direction at regular points. Taking regular points tending to $x=-t$ would give an inscribed square of area $2\eta$ on the original curve in each such direction. To justify the limit for an individual direction use the derivative identity in that fixed one-parameter stretch and x, taking points in the open middle slope interval. The pullback sides approach equal lengths and remain perpendicular, and compactness supplies the square. Even a countable dense choice of directions followed by compactness would suffice. A generic smooth curve has only finitely many squares, by transversality at four separate contacts and exclusion of tiny squares by local regularity. This identifies geometric information lost by the scalar example. I have no quantitative estimate excluding approximate versions, or forcing the two tests in (9) simultaneously for an arbitrary curve.

## 10. Status

The crosscut statement is a sufficient criterion for the sharp result by contraposition. A long thin region attached to a central disk can have cuts of arbitrarily large depth compared with length. The calculation does not exclude that geometry. The two equal-length chord pairs, the kites, and the rectangles are actual contact configurations. Their lengths still need not be equal in the way required of a rhombus. Neither the unrestricted inequality nor an explicit counterexample has been obtained.
