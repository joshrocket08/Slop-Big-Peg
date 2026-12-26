# Rhombic Big Peg

**20 December 2026 · Research edition**

If a Jordan domain contains a disk of radius $r$, how large a rhombus must its boundary inscribe? Only the four vertices have to lie on the boundary. The sharp proposed area is $2r^2$. The weak conjecture asks for $cr^2$ with any absolute $c>0$.

**Both unrestricted questions remain open here.** The new arguments give the sharp bound when the disk center is a star center and a uniform $10^{-6}r^2$ bound when the domain has connected sections in one direction. Neither result needs an outer radius bound. The proofs are research drafts.

<a id="edition-contents" name="edition-contents"></a>

## Contents

[Chapters A–O and their detailed contents](#contents) preserve the original 14 December record. Its historical status statements are updated by the following chapters.

| New chapter | What it establishes or examines |
|---|---|
| [P. Star-shaped domains](#ch-p) | Sharp area at a star center |
| [Q. Connected sections in one direction](#ch-q) | Uniform area bound using two short cuts |
| [R. Further classes](#ch-r) | Bounded turning, balanced extents and logarithmic arms with circular or radial connectors |
| [S. One omitted position](#ch-s) | Stability under approximation of a Jordan loop, including backtracking |
| [T. A hidden boundary arc](#ch-t) | Vanishing harmonic measure with width at least $2/3-o(1)$ in every direction |
| [U. Moving contacts across a cut](#ch-u) | Frozen vertices and the residual term in the chamber comparison |
| [V. Ordered bisector hits](#ch-v) | A single component of chords carrying an ordered list of partners |
| [W. Displaced and obtuse chords](#ch-w) | Control of lengths, midpoints and angles in two distinct tests |
| [X. Finite straight networks](#ch-x) | Transfer through a covering tree with repeated traversals |
| [Y. Three additional tests](#ch-y) | Selected vertices, small fibers and smooth two-parameter families |
| [Z. Unrestricted questions](#ch-z) | What the degrees preserve and which implications are missing |

For the unrestricted problem, [D](#ch-d) gives the sweep, [I](#ch-i) shows why fixing a diagonal through the incenter can fail, and [Z §1](#s-z-01) compares the new counts. Use the [original notation](#contents) for the common conventions. In Chapters V and W, $M$ denotes the maximum rhombus area.

---

<a id="edition-original" name="edition-original"></a>

# Rhombic Big Peg

**Collected proofs, counterexamples to strengthenings, and the collapse problem**  
Research record · 14 December 2026 · Plane Jordan curves

> **Status.** Neither the sharp area inequality nor its unrestricted positive-constant version is settled in this record. Two stronger statements have explicit counterexamples. Chapters L and M treat the weak question by studying what would have to degenerate in a sequence of curves. Chapter N brings the exclusions together and locates the unresolved steps.

The central question is simple to state. If a disk of radius $r$ fits inside a Jordan curve, must four points of the curve be the vertices of a rhombus of area at least $2r^2$? In a circle the two diagonals of an inscribed parallelogram are diameters. Orthogonality leaves a square of precisely that area.

The difficulty arises because the two diagonals of a rhombus can have very different lengths. Passing through the center gives a lower bound on one diagonal. The transverse diagonal can still shrink to a point, as chapter I illustrates. The investigation below follows both diagonals, which boundary arcs they cut off, and the locations of the contacts as the shape varies.

## How to read this record

The early material starts with *Rhombus Corner*. The complete interior, sweep, chamber, width, fixed-length, whole-arc, bridge and opposite-chord arguments follow, with the original local equation numbers. The two parts of *Rhombus Progress* incorporate the earlier *Union* and *Barriers* manuscripts. Their later joint conclusion is included. Chapter [K](#ch-k) proves the sharp thickness bound when the given disk center is a star center and the whole boundary is within $3.60r$ of that point. No numerical search is used to certify an upper bound on all rhombi.

For a first reading, start with the statements and examples in A, then read D §§1–8 for actual rhombi, G and H for the joint counts, and I for what the continuations still allow. For the weak conjecture go directly to L and M after D. For a new proof attempt see the tests in N. A section number without a chapter letter refers to the local manuscript, including its original conventions. When G or H cites Part I or Part II, it means the two parts of G. Historical status paragraphs describe the state of each argument at that point. The table below and chapter N give the combined conclusions. The earlier reference to version 3 of the Planar Peg Notes corresponds to the version 4 sections identified in chapter N.

<a id="contents" name="contents"></a>

## Contents

| Chapter | Main arguments |
|---|---|
| [A. Statements, scales and basic cases](#ch-a) | Definitions, convex proof, ellipse and local variants |
| [B. The straight-angle limit and fixed side lengths](#ch-b) | First counts, visual angles, cuts and affine derivatives |
| [C. An interior crosscut on an inscribed rhombus](#ch-c) | Interior tests and the first four-contact continuation |
| [D. A connected sweep by inscribed rhombi](#ch-d) | Odd shifts, covering the disk and separating gaps |
| [E. Rhombi across narrow openings](#ch-e) | Artificial boundaries, chambers, sectors and folds |
| [F. Controlling the short diagonal](#ch-f) | Tangent access, exterior tests and quantitative bounds |
| [G. Winding counts at fixed length and whole arcs of parallel chords](#ch-g) | Both parts of Rhombus Progress, including the fixed-length connection |
| [H. Keeping area at or above two through a fourth hit](#ch-h) | Common components, exact area and the side discrepancy |
| [I. A diagonal through the incenter can force small area](#ch-i) | The exact 17-gon example and the off-center escape |
| [J. Opposite chords and rhombic thickness](#ch-j) | Covariogram, signed degree, radial gain and thin components |
| [K. Sharp thickness for disk-centered star-shaped domains within radius $3.60r$](#ch-k) | Angular components, the common low interval and radial limits |
| [L. A scale for each curve and the weak conjecture](#ch-l) | Side length, inverse continuity and forced degeneration |
| [M. Polygonal loops in Hausdorff limits](#ch-m) | Four moving contacts, the trapezoid and the sign test |
| [N. What the combined constraints leave open](#ch-n) | Synthesis, related work and exact stopping points |
| [O. Appendix on macroscopic branch rigidity for rectangles](#ch-o) | A counterexample to the connected-branch inference |

Quick access to the latest arguments is available in the [bounded-radius theorem](#s-k-02), [common low interval proof](#s-k-07), [treatment of radial segments](#s-k-08), [curve-dependent bound](#s-l-02), [polygonal limit theorems](#s-m-01) and [remaining implications](#s-n-07).

## Results at a glance

| Question | What is justified here | Where |
|---|---|---|
| Sharp area for arbitrary Jordan curves | Open. The target is $2r^2$. | A, N |
| Any uniform positive area factor | Open. A positive curve-dependent bound and constraints on collapse are available. | L, M |
| Side length | Some cyclically ordered inscribed rhombus has side at least $\sqrt2 r$. If the square alternative fails one side passes through $O$ and has length at least $2r$. | D, L |
| Convex domains | Sharp area, sharp thickness, and the ellipse bound. | A, E §10, J §1 |
| Localized chord domination | False even for an equilateral triangle. | A |
| Diagonal through an incenter | No positive universal area factor for this requirement. | I |
| Bounded outer radius, arbitrary Jordan boundary | Sharp area if the concentric outer radius is at most $2.9294r$. | F §§5–6, H §8 |
| Star-shaped about $O$ with outer radius at most $3.60r$ | Sharp thickness, hence sharp area. | K §§2–8 |
| Disk-centered star-shaped domains | $A\ge 8r^2/(3\sqrt3)$, plus stronger bounds under additional hypotheses. | F §§7–10, J, K |
| Family of true rhombi | A single connected sweep, fixed lengths, and winding restrictions. | C, D, G |
| Area retained to a fourth hit | Possible for a parallelogram with an unequal pair of sides. | H |
| Opposite-side degree | A signed degree congruent to one modulo four and a connected family of radial gains. | J |
| Limits of collapsing boundaries | Local transfer excludes many polygonal loops. The exceptional trapezoid is a necessary alternative in one argument. | M |
| Connected branches for prescribed rectangles | The example in chapter O rules out a general inference from existence angle by angle. | O |

## Notation and logical conventions

Fix an orientation of the plane and let $J(x,y)=(-y,x)$. Use a positive, that is, counterclockwise, parametrization of a Jordan curve $\Gamma$. Its bounded complementary component is $\Omega$. The disk is open unless a strict approximation is being used. Its center need not be an incenter. The only mandatory contacts are the four vertices. A chord, side, or disk inside the resulting quadrilateral need not stay in $\overline\Omega$.

| Symbol | Meaning in the common notation |
|---|---|
| $O,r$ | Center and radius of the prescribed disk. Usually $O=0,r=1$. |
| $A=A(\Gamma)$ | Supremum of areas of all genuine boundary rhombi, set to zero if the set is empty. |
| $a,b,p,c$ | Vertices in positive geometric order. The uppercase $P$ often denotes the fourth point. |
| $m,h,q,e$ | Center, two positive half-diagonal lengths, and a unit direction. Take $h\ge q$ when the longer diagonal is specified. |
| $L,H,\beta,S$ | Lengths of adjacent sides, angle between them, and area. A rhombus has $L=H$. |
| $M=M_\Gamma(O)$ | Shortest boundary chord containing $O$. |
| $f$ | Signed distance, negative in $\Omega$. |
| $K_{uv}(X)$ | Winding about $X$ of the positive arc $u$ to $v$ followed by the straight return. |
| $T_{cb}(a,p)$ | Relative winding at two tests, with an exterior closing path as in G. |

The expression *cyclic rhombus* in the source notes means agreement of the boundary order and the positive geometric order. It makes no assertion of concyclicity. A *marked* configuration also passes the specified side-winding tests. A *true* vertex is on $\Gamma$. A three-contact rhombus is a geometric rhombus with only three contacts imposed. An interior fourth point counts for a degree but does not count toward $A$. A clopen part is open and closed relative to the specified solution space.

A nonempty compact connected set is called a continuum. A connected family may fail to be path connected. A connected projection onto an interval does not give a continuous choice of one configuration over that interval. The stronger assertion that several tests occur on one connected component also does not mean that they hold at the same member.

---

<a id="ch-a" name="ch-a"></a>

## A. Statements, scales and basic cases

<details>
<summary>Sections in chapter A</summary>

- [1. Three equivalent descriptions of the area problem](#s-a-01)
- [2. The local proposal and an exact counterexample](#s-a-02)
- [3. Sharp thickness](#s-a-03)
- [4. Enclosed ellipses and varying the metric](#s-a-04)
  - [Convex proof, including prescribed axes](#s-a-05)
- [5. Standards for continuation arguments](#s-a-06)

</details>

<a id="s-a-01" name="s-a-01"></a>

### 1. Three equivalent descriptions of the area problem

Use either diagonal coordinates or side coordinates,
$$
 \begin{aligned}
 a&=m-he,& p&=m+he,& b&=m-qJe,& c&=m+qJe,\\
 b&=a+U,& c&=a+V,&p&=a+U+V.
 \end{aligned}
$$
In the second row one starts with a parallelogram. It is a rhombus exactly when $|U|=|V|$, or equivalently $(U+V)\cdot(V-U)=0$. Write $\beta$ for the angle from $U$ to $V$ in $(0,\pi)$. For a rhombus,
$$
 L^2=h^2+q^2,\qquad S=2hq=L^2\sin\beta,\qquad
 r_{\rm in}(Q)=\frac{hq}{\sqrt{h^2+q^2}}=\frac S{2L}.
$$
The last formula follows by dividing the rhombus into four triangles with common altitude equal to the distance of $m$ from each side.

Translation and scaling reduce the problem to $B(0,1)\subset\Omega$. A positive supremum is attained by compactness of $\Gamma^4$, because a limit of positive areas bounded away from zero has four distinct vertices. It is therefore legitimate to argue from strict failure $A<2$. In a diagram with half-diagonals $h,q$ the forbidden region is $hq\ge1$. With a fixed side $L$ it is $L^2\sin\beta\ge2$. With perpendicular chords of a common midpoint, it is the product of their full lengths at least four.

The weak question asks if $\inf A(\Gamma)/r^2>0$ over all allowed pairs of a curve and disk. It suffices to consider largest disks, since increasing $r$ makes the inequality harder. Such a disk exists by maximizing boundary distance on the compact closure. The circle bounds any possible constant above by two.

<a id="s-a-02" name="s-a-02"></a>

### 2. The local proposal and an exact counterexample

The chord minimum
$$
 M_\Gamma(O)=\min\{|x-y|:x,y\in\Gamma,\ O\in[x,y]\}
$$
exists by compactness. If the prescribed disk is centered at $O$, then $M_\Gamma(O)\ge2r$. One can also take the first exits in opposite directions along lines through $O$. This does not require a continuous radial function.

The proposed local theorem asked for $O\in Q$ and both diagonals at least $M_\Gamma(O)$. It would imply $S\ge M_\Gamma(O)^2/2$ and $r_{\rm in}(Q)\ge M_\Gamma(O)/(2\sqrt2)$.

**Counterexample.** Take an equilateral triangle of side two and its center $O$. For any chord through $O$ choose two sides containing its ends. In coordinates along those two sides based at their shared corner, write the chord ends as fractions $s,t$ of the respective full edges. The center has fractional coordinates $(1/3,1/3)$, so
$$
 \frac1s+\frac1t=3,\qquad
 |x-y|^2=4(s^2+t^2-st)=4\big((s+t)^2-(s+t)\big).
$$
Since $s+t\ge4/3$ with equality for $s=t=2/3$, we have $M=4/3$. The computation includes chords through vertices.

Two vertices of any inscribed rhombus share a side of the triangle. They are adjacent in the rhombus, since a support line cannot contain opposite vertices of a nondegenerate convex quadrilateral. The other side of the rhombus, at altitude $w>0$ from this supporting line, must then be the entire parallel section of the triangle. Thus
$$
 L=2-2w/\sqrt3,\qquad
 w\le L,\qquad w\le \frac{2\sqrt3}{2+\sqrt3}.
$$
It follows that
$$
 S=w(2-2w/\sqrt3)\le\sqrt3/2<8/9=M^2/2 .
$$
The maximal area occurs at $w=\sqrt3/2$, realized by putting the opposite side on half the base and taking the two midpoints of the other sides. Moreover the shorter diagonal has squared length
$$
 2L\big(L-\sqrt{L^2-w^2}\big)
 =\frac{2Lw^2}{L+\sqrt{L^2-w^2}}\le 2w^2 .
$$
Even its upper bound $\sqrt2\,2\sqrt3/(2+\sqrt3)$ is less than $4/3$. Also $w/2<M/(2\sqrt2)$. These failures persist without imposing $O\in Q$. The inradius of this triangle is $1/\sqrt3$, so the original area target is only $2/3$.

This deals with the chord minimum. Replacing $M$ by $2r$ gives a separate proposal. The example in I deals with a diagonal passing through $O$, which is more restrictive than $O\in Q$.

<a id="s-a-03" name="s-a-03"></a>

### 3. Sharp thickness

The proposed stronger inequality is
$$
 r_{\rm in}(Q)\ge r/\sqrt2
 \quad\Longleftrightarrow\quad
 h^{-2}+q^{-2}\le2/r^2
 \quad\Longleftrightarrow\quad S\ge\sqrt2\,rL .
$$
Since $L^2\ge2hq=S$, it implies $S\ge4r_{\rm in}(Q)^2\ge2r^2$. The rhombus contains a disk of radius $r/\sqrt2$, so each width is at least $\sqrt2 r$, as is each diagonal. The rhombus's own disk need not belong to the original domain. Failure of the area conjecture implies failure of thickness, so necessary conditions for the latter apply to the former. The converse implication between failures has not been shown.

<a id="s-a-04" name="s-a-04"></a>

### 4. Enclosed ellipses and varying the metric

The affine-uniform proposal is $A(\Gamma)\ge2ab$ for every enclosed ellipse with semiaxes $a,b$. Equivalently it asks for $A\ge(2/\pi)\mathcal E(\Omega)$, with $\mathcal E$ the supremum of areas of enclosed ellipses. Open ellipses and compactly contained ellipses give the same supremum by concentric shrinkage.

Given a symmetric positive-definite matrix $G$, take $T$ with $G=T^{\mathsf T}T$. A disk of radius $r$ maps to an ellipse of semiaxis product $|\det T|r^2$. Half-diagonals $u,v$ become Euclidean perpendicular exactly when $u^{\mathsf T}Gv=0$. The area after transformation is $2|\det T|\,|\det(u,v)|$. This proves equivalence with asking, for every such metric, for four original contacts $c\pm u,c\pm v$ with
$$
 u^{\mathsf T}Gv=0,\qquad |\det(u,v)|\ge r^2 .
$$
In the reverse direction pull the given ellipse back to a disk by an invertible affine map. Rescaling $T$ by a positive scalar has no effect on orthogonality, so determinant-one maps suffice after a possible reflection.

On the ellipse itself every inscribed parallelogram pulls back to a rectangle on a circle, of area at most twice the squared radius. The principal-axis endpoints of the ellipse give a rhombus of area $2ab$. This proves sharpness on every ellipse.

<a id="s-a-05" name="s-a-05"></a>

#### Convex proof, including prescribed axes

Let a convex body contain the axis-aligned ellipse of semiaxes $a,b$ centered at $O$. There is an inscribed rhombus with horizontal and vertical diagonals. For a proof, use the two section-midpoint functions in M §3, first on polygons. Their composite minus the identity changes sign in the interior. The corner calculation there excludes a fixed point only at a degenerate end. Approximate a general body by circumscribed polygons. The next estimate keeps the limiting rhombus nondegenerate.

Put its center at zero, its positive axial vertices at $(h,0),(0,q)$, and choose signs so $O=(x,y)$ has $x,y\ge0$. A support normal $(n_1,n_2)$ at $(h,0)$ satisfies $n_1>0$ and $q|n_2|\le hn_1$. Containment of the ellipse gives
$$
 a n_1\le\sqrt{a^2n_1^2+b^2n_2^2}
 \le n_1(h-x)-n_2y\le hn_1(1-x/h+y/q).
$$
Interchanging axes at $(0,q)$ and adding yields
$$
 \frac ah+\frac bq\le2,\qquad hq\ge ab.
$$
Consequently the area is at least $2ab$. For a disk this argument works in every frame and for **every** inscribed rhombus of a convex body. For the disk this also gives $L^2\ge2hq\ge2r^2$. The existence of a square with the required thickness is treated separately in J §1.

<a id="s-a-06" name="s-a-06"></a>

### 5. Standards for continuation arguments

A positive-area exclusion is stable under uniform convergence of boundary parametrizations to the given Jordan embedding. Otherwise take a convergent subsequence of the four contacts. To preserve cyclic order in the limit, keep their four parameters as well. At a collapsing diagonal the two limiting parameters coincide by injectivity. Cyclic order makes an intervening parameter coincide too, and the midpoint identity collapses the fourth vertex. This reasoning applies to cyclic inscriptions, not to an unrestricted sequence of quadruples.

An interior Riemann map onto the Jordan domain extends homeomorphically to the circle. Its concentric circles, with small dilations if required, give regular approximants. Strict inequalities with a uniform margin persist. At generic levels disjoint perturbations of the distinct boundary evaluations give regular equations. Degree at a nonregular level is defined by isolation and perturbation. Where a label is locally constant on the compact zero set it can be imposed by excision. These are the reasons the smooth counts may be used in the chapters below.

A different compactness problem appears when the curve itself varies in a putative counterexample sequence. Hausdorff convergence of sets alone gives none of the inverse-parametrization control just used. Chapter M gives a substitute under additional local hypotheses on the limit.

[Return to contents](#contents) · [Next chapter](#ch-b)

---

<a id="ch-b" name="ch-b"></a>

## B. The straight-angle limit and fixed side lengths

<details>
<summary>Sections in chapter B</summary>

- [1. The corner in the simultaneous visual angle argument](#s-b-01)
  - [Noncoincident limits](#s-b-02)
  - [Coincident limits](#s-b-03)
- [2. A length prescribed in advance](#s-b-04)
  - [Starting degree](#s-b-05)
  - [Crossing the prescribed length](#s-b-06)
  - [Connectedness and the endpoint convention](#s-b-07)
- [3. A family of equilateral triangles with two independent winding tests](#s-b-08)
- [4. Isosceles triangles and an identity using integer windings](#s-b-09)
  - [Calculation at the equilateral triangle](#s-b-10)
  - [Continuation](#s-b-11)
- [5. A use of the Planar Peg Notes — a genuine crosscut](#s-b-12)
  - [Both original boundary arcs of the actual sub-crosscut](#s-b-13)
  - [Version depending on the actual radial chords](#s-b-14)
- [6. Counting both short sides together](#s-b-15)
- [7. Prescribing both parallel lines relative to the disk](#s-b-16)
- [8. Moving the starting points of the two rays](#s-b-17)
- [9. Translating the deformation formula in the attachment](#s-b-18)
- [10. Status](#s-b-19)

</details>

Let Γ be a Jordan curve bounding a closed region K containing the unit disk centered at O = 0. Write A for the maximum area of an inscribed rhombus. Only its four vertices have to lie on Γ. The desired bound is A ≥ 2. I do not have an unrestricted proof or counterexample.

<a id="s-b-01" name="s-b-01"></a>

### 1. The corner in the simultaneous visual angle argument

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

<a id="s-b-02" name="s-b-02"></a>

#### Noncoincident limits

At zero deficits each chord is on a line through O. Either the common midpoint is O or both chords lie on the same line. First consider two distinct centered chords. The two midpoint maps have invertible differential, hence each chord is locally parametrized by m. At zero the differential of its angle is a nonzero multiple of $dm\times P$ or $dm\times Q$, respectively. This follows by differentiating the determinant of the two endpoints, which is $2m\times P$ for the first chord. The two angle differentials are independent. Each admissible labelling thus has exactly one local continuation. There are two per unordered pair, since the sign of the dot product fixes relative orientation and then the determinant fixes the order of the two axes. Reversing both vectors preserves both tests.

For two distinct collinear chords with common nonzero midpoint put m on the positive horizontal axis. The inequalities $m\times P,m\times Q\ge0$ hold and at least one is strict for positive total deficit. The specified signs force P close to the positive horizontal direction and Q close to the negative one. Either choice of which chord goes first works, giving two contributions. Indeed the midpoint and angle conditions at four different endpoints are generically transverse. To check rank in vertex space, first take the two midpoints and the two half-chords as coordinates. After matching the midpoints, changing the transverse component of either half-chord changes its own angle to first order because $m\ne0$. With those orientations the determinant has the required strict sign on continuation, even if just one deficit is positive.

<a id="s-b-03" name="s-b-03"></a>

#### Coincident limits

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

<a id="s-b-04" name="s-b-04"></a>

### 2. A length prescribed in advance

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

<a id="s-b-05" name="s-b-05"></a>

#### Starting degree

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

<a id="s-b-06" name="s-b-06"></a>

#### Crossing the prescribed length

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

<a id="s-b-07" name="s-b-07"></a>

#### Connectedness and the endpoint convention

For a compact connected parameter region (1) with the unit disk strictly inside, the parity-restricted incidence set is compact and any relatively clopen part has constant degree over the region. Indeed separate that part from its complement by an open neighborhood and use ordinary homotopy invariance along paths with excision. If every component missed some fiber, compactness and equality of components and quasicomponents would give a finite cover by clopen subsets missing fibers. Refine it to a disjoint clopen partition. Each part would have degree zero, contrary to the total odd degree. Thus one component covers (1). The same applies to the rectangle subinterval by itself.

In general take Hausdorff limits of these compact connected sets along the approximations. All prescribed parameters survive. The area bound on the equality wall prevents $s\to1$, and all vertices stay separated. At length exactly two a shorter side can pass through O. On such a side the winding is undefined, so the winding assertion at that endpoint is only a limiting assertion. At every configuration with neither short side through O, winding persists by uniform convergence. If just one is straight through O the endpoint convention makes no assertion about its winding.

The same proof works with an upper cutoff given by the shortest chord through O instead of 2, taking a limit at that length. For instance, if every pair of opposite radii on Γ has sum at least 2.8, the connected rectangle family must include every shorter side from $\sqrt2$ through 2.8. The shortest radial chord exists by compactness and is at least 2.

<a id="s-b-08" name="s-b-08"></a>

### 3. A family of equilateral triangles with two independent winding tests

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

<a id="s-b-09" name="s-b-09"></a>

### 4. Isosceles triangles and an identity using integer windings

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

<a id="s-b-10" name="s-b-10"></a>

#### Calculation at the equilateral triangle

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

<a id="s-b-11" name="s-b-11"></a>

#### Continuation

Use the four positions $a,b,c,p=b+c-a+t(U+V)$ with $t>0$ and cyclic order $a,b,p,c$. The variables for fixed L and β are a position in the plane, a rotation, t and four boundary parameters, against eight real contact coordinates. This gives the same mod-two counts as the outward ray calculation. Restrict to one off-diagonal parity class and to x odd. The total degree is one by (5), since each triangle contributes the parity x. The forbidden wall is $t=0$, and $|U+V|$ is bounded away from zero on (1), so t is bounded. The reflected point avoids Γ, and a variation of the closed arc cannot change x. The two leg windings are constant since the leg lengths are at most two. This proves homotopy invariance throughout the stated domain. The compact connected family argument and passage to a general Jordan curve work as in Section 2. For example at $L=2$ every apex angle from $30^\circ$ through $150^\circ$ is covered. At $30^\circ$ the apex and the fourth contact have distance strictly greater than $4\cos15^\circ$.

The odd x gives an additional separation statement for the original three-contact family. Every path from the reflected point to infinity must intersect the closed opposite arc, because its winding changes. A ray going away from the opposite side cannot intersect the closing segment and therefore meets the actual boundary arc. This argument does not put the reflected point on Γ.

<a id="s-b-12" name="s-b-12"></a>

### 5. A use of the Planar Peg Notes — a genuine crosscut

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

<a id="s-b-13" name="s-b-13"></a>

#### Both original boundary arcs of the actual sub-crosscut

The short cut just obtained also has the following property. If $w=|J|$, **both** of the boundary arcs joining its endpoints have diameter strictly greater than
$$
                 \sqrt{2+\sqrt3}\,w .
$$
This is a condition on genuine crosscuts, even when the original segment $bc$ is not one.

For the selected arc its convex hull contains z because it contains the closed region bounded by that arc and the closing segment. The projection of z to the cut line has distance at least $w/2$ from one of the endpoints. Hence the diameter of the hull, which equals the diameter of the arc, is at least $\sqrt{h^2+w^2/4}$. Divide by w and use the strict ratio in (6). For the other arc the closed loop has nonzero winding about O. If the cut avoids the open unit disk, this loop has the entire disk in its convex hull. If the cut meets the open disk, the component of the open disk minus the cut containing O contains an open half-disk bounded by a diameter parallel to the cut. This follows because the endpoints of the cut cannot be inside the open disk. Winding is constant on that component. In both cases the second arc has diameter at least two, sufficient since $w<\sqrt6-\sqrt2$.

Thus the bound also follows if for every crosscut shorter than $\sqrt6-\sqrt2$ one of its two boundary arcs has diameter at most $\sqrt{2+\sqrt3}$ times its length. The distinction from the chord condition in Chapter 20 of the earlier rhombus companion is that one only has to inspect segments whose interiors completely miss Γ.

<a id="s-b-14" name="s-b-14"></a>

#### Version depending on the actual radial chords

Let m be the minimum length of a chord through O, so $m\ge2$. All that matters for persistence of the three windings is that the three sides stay shorter than m. One may take L arbitrarily close to m from below and β arbitrarily close to $\arcsin(A/m^2)$ from above, retaining $L^2\sin\beta>A$. Start with the same equilateral count and follow the preceding path. For positive A it follows that
$$
 \sup_J\frac{H(J)}{|J|}
 \ \ge\ \frac{m^2+\sqrt{m^4-A^2}}{2A}.                      \tag{7}
$$
Indeed $h/d=\tfrac12\cot(\beta/2)$. The cuts in this limit have lengths at most $\sqrt{2m^2-2\sqrt{m^4-A^2}}+o(1)$. The argument for (6) includes $A=0$ directly.

For example if every short cut in (6) obeys $H(J)\le C|J|$, $C\ge1+\sqrt3/2$, then for $m=2$ the inequality gives $A\ge16C/(4C^2+1)$ in the strict-failure case. Indeed the limiting chord bound is strictly below the threshold in (6) when $A<2$. If $C=2$ this gives $32/17$. The cutoff value $1+\sqrt3/2$ gives the sharp conclusion $A\ge2$. An arbitrarily narrow and deep finger of a Jordan region need not obey this depth condition. For example attach the rectangle $[0,4]\times[-\epsilon,\epsilon]$ to the closed unit disk, with $0<\epsilon<1/10$. The vertical cut at abscissa one has length $2\epsilon$ and separates a piece of depth three. In fact the point $(3,0)$ lies in that piece and its reflection $(-1,0)$ is on Γ. Yet the four unit circle points with arguments $45^\circ,135^\circ,225^\circ,315^\circ$ give an area-two square. This example tests (6) and the reflection observation, not the full set of winding constraints. The subdivision by itself does not settle that case.

<a id="s-b-15" name="s-b-15"></a>

### 6. Counting both short sides together

Section 18 of the Planar Peg Notes prompted a check of the **integer** degree with prescribed shorter side length. There is an additional conclusion. For each parameter pair in (1) with $L<m$ there are at least two geometrically different parallelograms of the stated kind. One has different winding parities on the two short sides and one has equal winding parities. In particular there are two such rectangles at every $\sqrt2\le L<2$. Each of the two types separately has a connected family covering the parameter range, with the usual limiting convention if $L=m$. At a straight chord the two limiting families are not asserted to be disjoint.

Indeed in the full cyclic, positively oriented count, omit the cuts on d and take the quotient by shifting the four labels by two. A general configuration here has position W, direction angle θ of U, scale $s>1$, and four boundary parameters. Its target consists of the four vector contact equations. The involution on the variables sends
$$
 (W,\theta,s)\longmapsto(W+U+s e^{i\beta}U,\theta+\pi,s)
$$
and permutes the four boundary parameters by a double transposition. It preserves orientation, as does the corresponding permutation of the four target blocks. It is free. Thus the two representatives have the same local degree sign. The signed total on the quotient is zero. Increase L past the diameter keeping β fixed. The forbidden wall remains excluded since $L^2\sin\beta$ increases. There are no zeros at the end. One can either do the oriented homotopy count on the quotient in charts, or count on the labelled space and divide the signed sum by two at a regular level.

Thus the unweighted quotient count is even. In fact the same parity follows directly from an unoriented quotient cobordism. Its mixed-parity part is odd by Section 2, hence its equal-parity part is also odd. Order and parameter loop windings are locally constant on this latter part, up to the simultaneous exchange. The connected-set argument applies on the compact quotient. A connected family on the quotient suffices for the geometric statement. If labelled families are desired one may lift by the double cover. A component of the preimage of a compact connected set maps onto that set. Indeed if the preimage is disconnected, the images of any two complementary clopen pieces have locally constant fiber cardinalities, so both are one-sheeted.

For generic approximants both parities survive on every compact subrange $L<m$. For general curves they pass to limits because winding is unchanged for a closed loop missing O. As $L$ approaches m use a Hausdorff limit of the covering families on increasing compact parameter domains. At a parameter with $L<m$ the two limiting types cannot be the same configuration. Changing both short-side labels preserves whether their two parities agree.

<a id="s-b-16" name="s-b-16"></a>

### 7. Prescribing both parallel lines relative to the disk

Here is a different degree calculation suggested by varying the shape in the Planar Peg Notes. As throughout Sections 2–8, assume strict failure. It does not require a selector. For any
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

<a id="s-b-17" name="s-b-17"></a>

### 8. Moving the starting points of the two rays

In the last result let the frame turn through an angle $\theta$. In this frame allow two starting points $p=(u,c)$, $q=(v,d)$ in the open region with $v-u\ge\sqrt2$. They need not have the same height. Use the upper vertical rays starting at these points. In (8) replace the two positivity requirements by $y>c,z>d$.

Any loop of such choices homotopic through admissible loops to the rotating diameter pair at offsets $\pm1/\sqrt2$ has odd degree. Indeed the two new lower walls put a contact at an interior point, and the equality-of-lengths wall is still forbidden. Here the loop parameter replaces the angle variable in the degree calculation. One can also start with any odd number of traversals of the reference loop. In particular a single admissible loop on which, at every parameter, one of the rays has contact diameter at most $v-u$ would settle the problem for that region.

There is a convenient way to make such loops that permits returns of the polar angle. Let q traverse any interior loop winding once about O and staying at radii at least $1/\sqrt2$. Take the positive horizontal direction to be $q/|q|$. Set $p=(-1/\sqrt2,0)$ in this frame. This loop has the required homotopy. To see this, first shrink the part of the interior loop outside a circle of fixed radius $r_0\in(1/\sqrt2,1)$ **topologically** in the annulus between that circle and Γ. Explicitly the part of the open Jordan region at radii at least $r_0$ is homeomorphic to a half-open annulus, by the planar annulus theorem. It retracts onto its inner boundary. Points of radii below $r_0$ can first be moved to $r_0$ radially within the unit disk. A loop on the resulting circle is classified by its winding. Keep the frame tied to the direction of q throughout. This avoids moving any distant point radially across a possible gap in the actual region.

For this choice (8) forces a pair on the ray through q perpendicular to the radius, with a second pair on the opposite offset line, common length larger than $|q|+1/\sqrt2$. One may use $p=(-s,0)$ for any $1/\sqrt2\le s<1$ with the same loop. An arbitrary pair of independently selected interior points need not give an admissible loop. I have not established existence of a loop avoiding the necessary contacts for every region.

<a id="s-b-18" name="s-b-18"></a>

### 9. Translating the deformation formula in the attachment

The section references here are to the Planar Peg Notes. The corresponding subjects in version 4 are in §§26–29. This is a separate calculation using the hypotheses and normalization of (81) in Section 26 of *Planar-Peg-Notes(3).md*. No spectral assertion is necessary for Sections 1–8. For background on the invariant see Greene and Lobb, [Floer homology and square pegs](https://arxiv.org/abs/2404.05179), Sections 2.8 and 4. I use the joint derivative statement of the Planar Peg Notes as an input here.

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

<a id="s-b-19" name="s-b-19"></a>

### 10. Status

The crosscut statement is a sufficient criterion for the sharp result by contraposition. A long thin region attached to a central disk can have cuts of arbitrarily large depth compared with length. The calculation does not exclude that geometry. The two equal-length chord pairs, the kites, and the rectangles are actual contact configurations. Their lengths still need not be equal in the way required of a rhombus. Neither the unrestricted inequality nor an explicit counterexample has been obtained.

[Return to contents](#contents) · [Next chapter](#ch-c)

---

<a id="ch-c" name="ch-c"></a>

## C. An interior crosscut on an inscribed rhombus

<details>
<summary>Sections in chapter C</summary>

- [1. Keeping track of an interior point](#s-c-01)
- [2. The perpendicular line count](#s-c-02)
- [3. Carrying the count to a side through the center](#s-c-03)
- [4. Reaching a fourth contact](#s-c-04)
- [5. A connected family with all four vertices on the boundary](#s-c-05)
- [6. Inscribed rhombi containing the disk center](#s-c-06)
- [7. Locating an actual interior crosscut](#s-c-07)
- [8. Consequences and the outstanding step](#s-c-08)

</details>

*A partial result on the Rhombic Big Peg Conjecture*

Let $\Gamma$ be a positively oriented Jordan curve, $\Omega$ its bounded complementary domain, and $O=0$ the center of a closed unit disk in $\overline\Omega$. Let $A$ be the supremum of the areas of rhombi with all four vertices on $\Gamma$, allowing all boundary orders and taking zero for an empty set. Only the vertices must lie on the curve. Write $R_\theta$ for counterclockwise rotation through $\theta$.

**Theorem.** Suppose $A<2$. There is a nondegenerate inscribed rhombus $a,b,p,c$ in counterclockwise geometric order with
$$
 O\in(a,b),\qquad L=|b-a|\ge 2,\qquad
 c=a+R_\beta(b-a),\quad p=b+c-a,\quad 0<\beta<\pi/6 .
$$
Its short diagonal $[b,c]$ contains an interior crosscut $J$. This means the endpoints of $J$ belong to $\Gamma$ and the open segment lies in $\Omega$. The component of $\Omega\setminus J$ away from $O$ has $p$ on its boundary. In particular, writing $d=|b-c|$ and $h=\operatorname{dist}(p,\operatorname{line}(b,c))$, one has
$$
 |J|\le d<\sqrt6-\sqrt2,\qquad
 H(J)\ge h>\sqrt{2+\sqrt3},\qquad
 dh=L^2\sin\beta\le A.                                      \tag{1}
$$
Here $H(J)$ is the supremum of perpendicular distance to the cut line on that component. The mirror image of $p$ in the line is $a$.

**Continuation.** This rhombus belongs to a compact connected family of triples $a,b,c\in\Gamma$ with variable angle $0<\beta<\pi$, still with $O\in(a,b)$ and $c=a+R_\beta(b-a)$, whose completions $p$ lie in $\overline\Omega$. The family reaches every angle in $[\pi/6,5\pi/6]$. On that interval every completion lies strictly inside. Three exact winding numbers, specified below, hold throughout the family. A second connected family consists entirely of actual rhombi. It has a connected subfamily containing $O$ in the triangle $abc$, with the ray $aO$ attaining every fraction of the angle at $a$ from zero to one (§§5–6).

This removes the exterior alternative in §5 of chapter B and puts all four contacts on the same configuration as the short cut. The proof combines the centered chord count of §2 there with an interior membership test for two moving points. The area at the fourth contact is the remaining difficulty.

<a id="s-c-01" name="s-c-01"></a>

### 1. Keeping track of an interior point

The winding number of a closed curve about a point off it is the net change of a continuous argument around the point, divided by $2\pi$. A positively oriented simple loop has winding one inside and zero outside. The loops used here may cross themselves.

For distinct $c,b\in\Gamma$ let $K_{cb}(x)$ be the winding number about $x$ of the positive arc from $c$ to $b$ followed by the segment from $b$ to $c$. First take $x\in\Omega\setminus[b,c]$. For $x\in\Gamma\setminus[b,c]$ use its value on the interior side. This is unambiguous even for a wild Jordan curve. If $x$ misses the chosen arc, use the ordinary winding. Otherwise use the complementary arc, which misses $x$, and the identity
$$
                     K_{cb}(x)+K_{bc}(x)=1.                  \tag{2}
$$
For an interior point away from the segment, (2) follows by adding the two loops. It also proves local constancy under simultaneous motion of the endpoints and the test point, up to the boundary from inside. Indeed, one of the two closed loops stays a positive distance away. The formula applies under uniform convergence of positive parametrizations as well.

For $a,b,c\in\Gamma$ forming a positive geometric triangle, put $p=b+c-a$. We require $p\in\overline\Omega$ and
$$
            K_{cb}(O)=1,\qquad K_{cb}(a)=1,\qquad K_{cb}(p)=0. \tag{3}
$$
At the initial count $O$ belongs to $[b,c]$. Then the first test is made infinitesimally to the side containing $a$. In the continuation $a$ and $p$ lie strictly on opposite sides of the line $bc$. We never impose a parameter order on $a,b,c$.

**Centered chords.** First work with generic smooth data and the closed unit disk strictly inside. A centered pair has endpoints $c=-b$. Call the pair selected if the increase in a continuous polar argument along the positive arc $c$ to $b$ is exactly $\pi$. The complementary increase is then also $\pi$.

There are oddly many such unoriented pairs. To see this, parametrize by $\gamma(t)$ with period one, and use an argument lift $\phi(t)$ with increment $2\pi$ in a period. On the closed pair annulus $(t,s)\in(\mathbb R/\mathbb Z)\times[0,1]$ use the two equations
$$
        \phi(t+s)-\phi(t)-\pi=0,\qquad
        |\gamma(t+s)|-|\gamma(t)|=0 .
$$
Both entries change sign under $(t,s)\mapsto(t+s,1-s)$, a free involution. Interpolate the lift and the radius to $2\pi t$ and $2+\tfrac1{10}\cos(2\pi t)$. The end circles are zero-free throughout. The zero count modulo two on the quotient is invariant, and the model gives one orbit. Equivalently, perturb a zero cobordism in paired charts and count its boundary orbits.

<a id="s-c-02" name="s-c-02"></a>

### 2. The perpendicular line count

Use a rotating unit vector $e$ and write
$$
       a=-u e,\qquad b=-v R_{\pi/2}e,\qquad
       c=vR_{\pi/2}e,\qquad p=u e,\qquad u,v>0 .              \tag{4}
$$
For a centered pair $c,b$ in these coordinates, $K_{cb}$ immediately on the $a$ side of $O$ is one exactly when the pair is selected. In fact the change of argument along the closing segment tends to $+\pi$ on that side, and to $-\pi$ on the other. Hence for a selected pair the two values are $1,0$.

Fix one orientation of a selected pair. For $s>0$ take the indicator of
$$
       -se,\ se\in\Omega,\qquad K_{cb}(-se)=1,\quad K_{cb}(se)=0 .
                                                               \tag{5}
$$
It starts at one and ends at zero. It is locally constant away from hits of $\Gamma$. Simultaneous hits would give a centered rhombus with area $2sv\ge2$, which is impossible. For transverse data every change therefore counts one boundary hit while the other point is interior. Conversely a hit changes the indicator precisely when the other point is inside and the two winding tests hold, using (2) at the hit.

If the hit is at $-se$, it is already a triple as in (4) with $a,b,c$ on $\Gamma$ and $p$ inside. If the hit is at $se$, reverse the orientation of the centered pair, replacing $e$ by $-e$. This swaps $a,p$ and $b,c$, and (2) gives exactly the same tests. Thus each change contributes once among the two orientations. The selected pairs have odd total parity, so the count of triples satisfying (3) is odd.

More formally, take the three unknowns $(\arg e,u,v)$ and the three evaluations of a smooth defining function at $a,b,c$. The equations for $b,c$ are transverse in the frame angle and $v$, and the hit at $a$ is transverse in $u$. These conditions are generic. A smooth defining function vanishes regularly on the curve and is negative inside. The two centered evaluations vary independently at distinct points. For the extra ray hit all three points are distinct and their evaluations can likewise be perturbed independently. One can use disjointly supported smooth perturbations of the defining function in local charts and parameter transversality. All radii at contacts are bounded above and bounded away from zero. In particular the initial regular count computes the ordinary mod-two degree on the specified part of the zero set.

The indicator counts every change. It requires no continuous choice of a first hit on either ray.

<a id="s-c-03" name="s-c-03"></a>

### 3. Carrying the count to a side through the center

In this step the adjacent sides $b-a$ and $c-a$ always have equal length. The two variables $u,v$ may change during the count. The choice of rotation below simultaneously keeps the fourth vertex away from the boundary and controls the side on which $O$ leaves the chord.

Let $\tau$ increase from $\pi/2$ to $\pi$. Keep $a=-ue$, and set
$$
 \begin{aligned}
 b&=-vR_\tau e,\qquad U=b-a,\qquad L=|U|,\\
 \beta_*&=2\arctan(v/u),\qquad
 c=a+R_{\beta_*}U,\qquad p=b+R_{\beta_*}U .
 \end{aligned}                                                \tag{6}
$$
At the start $R_{\beta_*}U=u e+vR_{\pi/2}e$, recovering (4). At any triple of contacts $u,v\ge1$ and
$$
       L^2\sin\beta_*=(u^2+v^2-2uv\cos\tau)\frac{2uv}{u^2+v^2}
                     \ge 2uv\ge2 .
$$
Thus $p$ cannot hit $\Gamma$. The equal legs remain nonzero and the apex angle stays strictly between zero and $\pi$.

The first test in (3) requires a further check. Write $\times$ for the oriented planar determinant. Direct expansion gives
$$
 \begin{aligned}
 (c-b)\times(-b)
 &=v\big[(v-u\cos\tau)\sin\beta_*-u\sin\tau(1-\cos\beta_*)\big]\\
 &=v\sin\beta_*\big[v(1-\sin\tau)-u\cos\tau\big].
 \end{aligned}
$$
This is positive for $\tau>\pi/2$, just as $(c-b)\times(a-b)=L^2\sin\beta_*$ is positive. Consequently $O$ leaves the initial chord on precisely the side used in (3). Local constancy at the initial face follows by moving the test point a small fixed distance from $O$ toward $a$ within the disk. For nearby solutions the joining segment stays on the same side of the cut, except at the initial endpoint itself.

At $\tau=\pi$ we have $a=-ue$, $b=ve$, $L=u+v$. For any $0<\beta<\pi$ the determinant test now reads $vL\sin\beta>0$. Rotate the shift vector to angle $\pi/2$ relative to $U$, and then to any fixed angle in $[\pi/6,5\pi/6]$. The area at every intermediate stage is at least two, since the sine is bounded below by the smaller endpoint sine on each angular interval.

Throughout these motions the admissible zeros are compact and relatively open and closed in the triple zero set. The labels are locally constant, and escape through $p\in\Gamma$ is excluded by area. Excision and homotopy invariance give degree one at the end. At nonregular levels, degree means the parity of the zeros after a sufficiently small regular perturbation on an isolating open set. The unperturbed zeros need not form paths.

<a id="s-c-04" name="s-c-04"></a>

### 4. Reaching a fourth contact

Keep $a=-ue$, $b=ve$, and now allow $0<\beta\le 5\pi/6$. Use $c=a+R_\beta(b-a)$ and $p=b+c-a$. Let $Z$ denote all the triples satisfying (3) with $p\in\overline\Omega$, including hits of the fourth vertex. Write $F$ for its fiber at $5\pi/6$ and $B$ for its subset with $p\in\Gamma$.

**The collapsing end is empty.** If $\beta\to0$ along solutions, then $|b-c|\to0$, whereas the distances of $O$ and $p$ from $b$ are at least one and two respectively. Uniform continuity of the inverse boundary parametrization gives an arc joining $b,c$ of diameter tending to zero. Closed by the chord it has winding zero at both test points, including the inward convention. By (2) the other arc gives one at both points. Either possibility contradicts (3). Thus $Z$ is compact. This step also works uniformly along parametrizations converging uniformly to an embedding. Indeed, endpoints becoming close in space must then become close in the parameter circle.

**A connected set reaches $B$.** In the smooth generic case suppose no component of $Z$ meets both $F$ and $B$. A compact metric space then has a relatively open and closed subset containing $F$ and disjoint from $B$. This is the standard equality of components and quasicomponents, followed by compactness of the two closed sets. This subset is isolated even in the full triple zero set, since along it $p$ is interior and (3) is locally constant. Its degree at the top is one by §3. Its degree for small positive $\beta$ is zero. This contradicts invariance on an isolating neighborhood, so a component joins $F$ to $B$.

Every point of $B$ has $L^2\sin\beta\le A<2$. As $L\ge2$ and $\beta\le5\pi/6$, this forces $0<\beta<\pi/6$. Connectedness now gives the claimed angle coverage. In addition, the area function $L^2\sin\beta$ on this component takes every value in $(A,2]$, always at an interior completion. Indeed the component also meets the square angle, where this function is at least four.

**General Jordan curves.** Use positive smooth Jordan parametrizations converging uniformly to a positive parametrization of $\Gamma$. For example, one may use circles of radii tending to one under a Riemann map with its Carathéodory extension. Apply dilations tending to one to put the closed unit disk strictly inside and make the small generic perturbations from §2. The dilations suffice by uniform convergence and persistence of the winding about $O$. Strict failure persists with a uniform margin. Otherwise boundedness gives a limiting rhombus of area at least two, with four distinct vertices on $\Gamma$.

Take a Hausdorff limit of the compact connected sets just obtained in the variables $(e,u,v,\beta)$. The uniform exclusion of the collapsing end applies. Limits of interior completions belong to $\overline\Omega$ by winding stability. Formula (2) preserves (3) even when $p$ reaches the boundary. The limit is connected and retains a top point and a fourth contact. This proves the continuation for arbitrary Jordan curves.

<a id="s-c-05" name="s-c-05"></a>

### 5. A connected family with all four vertices on the boundary

There is a second continuation, this time of **actual rhombi**. In a single compact connected family satisfying (3), the directed polar angle from $a$ to $b$ attains every value of $[\pi/2,3\pi/2]$. Every member has $|a-b|\ge\sqrt2$ and $0<\beta<\pi/2$. In particular one member has $O$ on the side $(a,b)$, and another has $O$ on the long diagonal $(a,p)$. Section 6 proves the latter assertion.

To prove this use (6) with $\pi/2\le\tau\le3\pi/2$, but replace $\beta_*$ in the formulas for $c,p$ by $t\beta_*$, $0<t\le1$. The top $t=1$ still has area at least two since $\cos\tau\le0$. At $0<t<1$ the determinant in §3 has sign equal to that of
$$
                 v-u\cos\tau-u\sin\tau\tan(t\beta_*/2).
$$
It is positive. For $\tau\le\pi$ use $\tan(t\beta_*/2)<v/u$, and for $\tau\ge\pi$ use $\sin\tau\le0$. Thus (3) applies everywhere, with the original one-sided convention only at the initial corner. At $t\to0$ the short-arc argument of §4 applies uniformly, since $|p-b|=L\ge\sqrt2$ and $|b|\ge1$.

At $\tau=\pi$ take the compact set of triples with $p\in\overline\Omega$ and (3). For generic smooth data this is a one-manifold with boundary. Indeed in the four variables $(\arg e,u,v,t)$ the three defining-function evaluations are transverse, also on the top, and the fourth cuts their zero set transversely. The evaluations can be perturbed independently at the distinct vertices. The labels select whole relatively open and closed pieces. All the regularity conditions here and in §4 can be imposed together by the same independent perturbations as in §2. There is no end at zero. The top count is odd by §3, so the fourth-contact count is odd as well.

Now use the four evaluations in those four variables and vary $\tau$. The selected zeros are compact and isolated from the other zeros by (2) and (3). They cannot reach either end in $t$. Their degree is therefore one throughout. Some component covers the interval. Indeed otherwise each component would have a relatively open and closed neighborhood missing at least one endpoint fiber. A finite such cover refines to a disjoint partition, each part of degree zero by invariance, an impossibility. The approximation in §4 applies to these compact connected sets as well.

**How the two continuations meet.** In the joint space $(a,b,c,p)$ take the union of the sets of §4 and §5, using all selected solutions. Their common part is the fourth-contact set $B$ of §4. Indeed at $\tau=\pi$ one has $\beta<\pi/6$ on $B$ and $L^2\sin\beta_*\ge2$, so $\beta<\beta_*$. For generic data, on any relatively open and closed part of this union the parity on $B$ equals both the degree on $F$ and the degree at each end of the angle sweep in §5. This follows by counting the ends of the triple set in §4 and applying degree invariance in §5. For that count in §4 impose transversality of its three evaluations, of its top restriction and of the four evaluations at hits, as above. The partition argument therefore gives a single component meeting $F$ and both ends of the sweep. The limit argument gives the same joint connectedness in general. Passage through the union allows more than one meeting point in $B$.

<a id="s-c-06" name="s-c-06"></a>

### 6. Inscribed rhombi containing the disk center

The family of §5 has a connected subfamily of rhombi containing $O$. Within this subfamily $O$ sweeps the entire angle at $a$ in the following precise sense. For every $\lambda\in[0,1]$ a member satisfies
$$
               O\in\triangle abc,\qquad
               \angle baO=\lambda\,\angle bac .                 \tag{7}
$$
Consequently $O$ occurs on each of the two sides at $a$ and on the long diagonal, at $\lambda=0,1,1/2$ respectively. For $0<\lambda<1$ it belongs to the open triangle.

In the moving frame with $e$ horizontal, the vector $U=b-a$ has positive horizontal component $u-v\cos\tau$. Write $\theta=\arg U\in(-\pi/2,\pi/2)$. We have $\beta<\pi/2$, since $\pi/2\le\beta\le\beta_*$ would give $L^2\sin\beta\ge L^2\sin\beta_*\ge2$. The continuous function $-\theta/\beta$ is negative at $\tau=3\pi/2$. At $\tau=\pi/2$ it is strictly greater than one. Indeed there $a=(-u,0)$ and $b=(0,-v)$. Write $c=(x,y)$. Since $b\times c>0$ one has $x>0$. If $y\ge0$, the area is
$$
            v(u+x)+uy\ge 1+x+y\ge 1+|c|\ge2,
$$
a contradiction. Thus $y<0$ and $\theta+\beta<0$.

For a continuous real function on a compact connected space taking values below zero and above one, some component of the preimage of $[0,1]$ meets both end levels. Otherwise a relatively open and closed partition separating the levels, extended by the regions below zero and above one, would disconnect the space. Apply this fact to $-\theta/\beta$. On that component $O-a$ lies inside the closed angle from $U$ to $R_\beta U$. The determinant test in §5 puts $O$ strictly on the $a$ side of $bc$. Together these give (7).

**Width throughout this subfamily.** In coordinates $a=(-h,0)$, $p=(h,0)$, $b=(0,-q)$, $c=(0,q)$, put $O=(-z,y)$, where $q=d/2$ and $0<z<h$. Here $q<1$ since $h>q$ and $2qh<2$. The distance tests at $a$ and the nearer of $b,c$ give
$$
 h\ge\sqrt{1-y^2}+\sqrt{1-(q-|y|)^2}\ge1+\sqrt{1-q^2}.
$$
The last step uses concavity on $0\le |y|\le q$. Hence $q(1+\sqrt{1-q^2})<1$. Squaring after isolating the radical and canceling $1-q>0$ gives $q^3+q^2+q<1$. With $\xi$ the positive root of $x^3+x^2+x=1$, every member satisfies $d<2\xi<1.088$ and $h>1/\xi>1.839$.

<a id="s-c-07" name="s-c-07"></a>

### 7. Locating an actual interior crosscut

For either family, close the segment $[b,c]$ along the boundary and compare windings about $O$ and $p$. For an arc with the indicated closing chord use the difference
$$
                        I=K_{cb}(O)-K_{cb}(p)=1 .
$$
The value on a whole circuit of $\Gamma$ is zero, also when $p\in\Gamma$ by (2). Consequently these differences add on subdivision in straight-segment order. The chords concatenate and the boundary arcs differ from the original by whole circuits. If $p\in\Gamma$ this calculation may equivalently be made at a sufficiently nearby interior point for each finite subdivision.

Here are details for an arbitrary closed set of intersections. Both test points have positive distance from the segment. For sufficiently close endpoints of a subsegment, the smaller local boundary arc has small enough diameter to miss both test points with zero winding after closure. Its complementary choice also gives zero difference. Fix $\epsilon>0$ such that this applies to all intervals of length less than $3\epsilon$. Include in a subdivision the original ends, the endpoints of every complementary gap of length at least $\epsilon$, and a finite $\epsilon$-net in $\Gamma\cap[b,c]$. Any consecutive interval of length at least $3\epsilon$ is itself a gap. Its open middle portion more than $\epsilon$ from the ends contains no intersection, and the endpoints of the gap containing that portion have already been included.

Thus some actual gap $J$ has nonzero difference. An exterior gap cannot contribute. One closure bounds a bounded exterior piece, and its winding vanishes throughout $\Omega$, including the interior limits. The other closure gives the same zero difference. For an interior gap take the closure bounding the piece away from $O$. This simple loop must enclose $p$ if $p$ is interior. If $p$ is on $\Gamma$, it belongs to the open boundary arc of that piece, since it is off the chord and its inward winding is nonzero. In particular $H(J)\ge h$ in either case. The same proof gives an interior cut for every member of §5. It need not select a gap continuously.

For the fourth contact of §4, $d=2L\sin(\beta/2)$ and $h=L\cos(\beta/2)$. The area $S=dh$ fixes the small branch of the quadratic relation,
$$
 d^2=2L^2-2\sqrt{L^4-S^2}
     =\frac{2S^2}{L^2+\sqrt{L^4-S^2}},\qquad
 h^2=\frac{L^2+\sqrt{L^4-S^2}}2 .
$$
Using $L\ge2$ and $S<2$ proves (1). Moreover, if $m$ is the minimum length of a chord through $O$, this very same cut satisfies
$$
 \frac{H(J)}{|J|}\ge \frac{h}{d}
      \ge\frac{m^2+\sqrt{m^4-A^2}}{2A}.
$$
For all the rhombi in §5, $L^2\ge2$ and $\beta<\pi/2$ give $d^2\le4-2\sqrt{4-A^2}<4$ and $h>1$ by the same formulas. Thus the entire half turn is realized with short diagonals of length strictly below two. The existence of the fourth contact ensures $A>0$ under strict failure.

<a id="s-c-08" name="s-c-08"></a>

### 8. Consequences and the outstanding step

**A one-sided criterion.** The sharp inequality follows if all interior crosscuts of length below $\sqrt6-\sqrt2$ satisfy
$$
                H(J)\le(1+\sqrt3/2)|J|.
$$
Indeed (1) gives the strict reverse inequality for a particular interior cut. There is no condition on the bounded pieces cut off in the exterior. There is also a test using the boundary alone. Under strict failure some actual rhombus has a side through $O$ and a short diagonal containing the indicated cut. Thus excluding those configurations suffices.

For example, remove the rectangular notch $[0,4]\times[-\epsilon,\epsilon]$ from the open square $(-4,4)^2$, with $0<\epsilon<1/10$, and take $O=(-2,0)$. The vertical gap across the notch at abscissa three has length $2\epsilon$ and cuts off an exterior piece of depth three. Yet every interior crosscut below the threshold joins adjacent edges at a convex corner. Indeed the only nonincident edges within that distance are the opposite walls of the notch, and the open segment between them is exterior or on its end wall. The triangular corner piece misses $O$ and has depth at most half its hypotenuse. This illustrates why resolving the side of the cut matters.

**The loss of area.** Along the connected family the formal area of the completed rhombus passes through two, with $p$ strictly inside. The argument forces $p$ onto $\Gamma$ at some positive angle, but provides no lower bound of $\arcsin(2/L^2)$ for that angle on the acute branch. The identity controlling the loss is
$$
                    L^2\sin\beta=d\sqrt{L^2-d^2/4}.
$$
A lower bound on $L$ alone cannot compensate for an arbitrarily short diagonal $d$.

For a concrete check, take $a=(0,0)$, $b=(4,-t)$, $c=(4,t)$ and $p=(8,0)$ with $0<t<1/4$. Put $O=b/|b|$. Use the union of the closed unit disk centered at $O$, the rectangle $[1,7]\times[-t,t]$, and the triangle with vertices $(7,\pm t),(8,0)$. Its boundary is Jordan. The whole vertical section of the rectangle at abscissa one is strictly inside the disk, and the two horizontal walls emerge from the circle once each. The four given vertices lie on the boundary, $O$ belongs to the side $(a,b)$, and the diagonal $[b,c]$ is an interior crosscut with precisely (3). The rhombus area is $8t$, arbitrarily small. Meanwhile the four unit-circle points at angles $\pi/4+k\pi/2$ about $O$ are still exposed, giving an area-two square. This example tests the single rhombus and cut, not the full continuation or strict failure.

The remaining issue is to force a fourth contact at sufficient area, possibly on a different family. The interior winding calculation does not establish the unrestricted conjecture. For general radius $r$ all lengths scale by $r$ and all areas by $r^2$. On a circle every inscribed parallelogram is a rectangle, so the only rhombi are squares of area $2r^2$.

*Source note.* The starting parity is adapted from §2 of chapter B. The gap subdivision follows its §5 and §12 of `Planar-Peg-Notes(4).md`. The two-point membership count, the deformation (6), and the connected families of §§4–6 are the additional arguments here.

[Return to contents](#contents) · [Next chapter](#ch-d)

---

<a id="ch-d" name="ch-d"></a>

## D. A connected sweep by inscribed rhombi

<details>
<summary>Sections in chapter D</summary>

- [1. Arc windings and cyclic order](#s-d-01)
- [2. Counting the marked squares](#s-d-02)
- [3. Why a diagonal passes through every point](#s-d-03)
  - [3.1. A single family on the limiting curve](#s-d-04)
- [4. Selecting an interval with two square ends](#s-d-05)
- [5. How far the short diagonal stays from the center](#s-d-06)
- [6. Keeping one connected family](#s-d-07)
- [7. Segments from the acute vertex](#s-d-08)
- [8. The long diagonal and an interior cut](#s-d-09)
- [9. Separating gaps on an arbitrary Jordan curve](#s-d-10)
- [10. Making the sweep pass through the interior](#s-d-11)
- [11. Hitting a separating gap or forcing three](#s-d-12)
- [12. What happens when gaps merge](#s-d-13)
- [13. The remaining geometric problem](#s-d-14)

</details>

*Square parity and the unit disk in the Rhombic Big Peg problem*

Let $\Gamma$ be a positively oriented Jordan curve with bounded domain $\Omega$. A cyclic rhombus has four distinct vertices $a,b,p,c$ in this order both counterclockwise around the rhombus and positively along $\Gamma$. Only the vertices have to lie on $\Gamma$. Write $J$ for rotation by $\pi/2$ and put
$$
 a=m-he,\quad p=m+he,\qquad b=m-qJe,\quad c=m+qJe.
$$
Here $e$ is a unit vector, $h,q>0$, the side length is $L=\sqrt{h^2+q^2}$, and the area is $2hq$. When $h\ge q$, call $[a,p]$ the long diagonal, allowing equality.

**Theorem 1.** On every Jordan curve there is a single connected family of cyclic inscribed rhombi whose open diagonals $(a,p)$ together cover the entire domain $\Omega$. The family need not be assumed compact.

**Theorem 2.** Suppose the open unit disk $D$ about $O$ is contained in $\Omega$. Suppose also that the supremum $A$ of inscribed rhombus areas is less than two. There is a connected family $\mathcal C$ of cyclic inscribed rhombi with $h\ge q$ having all the following properties.

1. Their long diagonals cover $D$. For each $0<\rho<1$ a compact connected subfamily sweeps the disk of radius $\rho$ with the foot of the perpendicular from $O$ strictly between $a$ and $m$.
2. Every short diagonal misses the closed disk of radius $\delta=0.839286\ldots$ about $O$. Each contains an interior crosscut separating $p$ from $O$ as in §§8–9.
3. One compact connected subfamily with $L\ge\sqrt2$ sweeps the open disk of radius $1/\sqrt2$ by **each** of the segments $[a,(1-\lambda)b+\lambda c]$, $0\le\lambda\le1$. This includes both sides at $a$ and the half diagonal $[a,m]$.

Sections 10–12 impose interior path incidence and give a stronger alternative involving three actual separating cuts. The inequality $A\ge2$ remains open in this argument.

<a id="s-d-01" name="s-d-01"></a>

### 1. Arc windings and cyclic order

For $u,v\in\Gamma$, let $K_{uv}(X)$ be the winding number of the positive arc from $u$ to $v$ followed by $[v,u]$, taken about a point $X\in\Omega\setminus[u,v]$. Winding is the net change of argument around $X$ divided by $2\pi$. The identity
$$
 K_{uv}(X)+K_{vu}(X)=1
$$
extends the definition to $X\in\Gamma\setminus[u,v]$ by using the loop whose arc misses $X$ and taking the complementary value if necessary. This gives the interior limit. The integers are locally constant under simultaneous variations, including uniform convergence of positive parametrizations and convergence of the marked parameters, whenever the test point stays off the chord. At a boundary test point use the loop missing that point, which has positive clearance.

Call a cyclic rhombus **marked** if for each directed side $uv$ in cyclic order, $K_{uv}(w)=0$ at both remaining vertices $w$. Here the arc from $u$ to $v$ misses $w$ by the order assumption. This condition holds on the ellipse and is preserved under continuous motion through cyclic rhombi and cyclic relabelling. In particular,
$$
                      K_{cb}(a)=1,\qquad K_{cb}(p)=0.        \tag{1}
$$
Indeed the arc $c$ to $b$ through $a$ can be replaced in the test about $p$ by the two sides $ca,ab$. The resulting triangle misses $p$. Apply the same argument to the arc $b$ to $c$ about $a$ and take the complementary value.

**Noncollapse.** Suppose cyclic rhombi converge on uniformly converging boundary parametrizations with embedded limit. Pass to limits of all four circle parameters. If a diagonal collapses, its opposite parameters agree by injectivity. One intervening parameter must agree with them by cyclic order. The midpoint equation then makes the fourth vertex coincide as well. Thus a positive lower bound on even one diagonal or on $L$ guarantees a genuine cyclic rhombus in the limit. This implication will be crucial when the endpoint squares become small.

<a id="s-d-02" name="s-d-02"></a>

### 2. Counting the marked squares

For generic smooth embeddings the labelled cyclic rhombi form a compact smooth one-manifold without boundary, and $h=q$ cuts it transversely in finitely many points. We give the details needed for the parity calculation.

First, total collapse is impossible for a fixed smooth regular embedding, uniformly also along a compact smooth isotopy. If the four points approach the same parameter, the unoriented lines of both chords approach the tangent by the integral formula for a secant vector. This contradicts perpendicularity. Together with §1 and boundedness this gives compactness, uniformly for sufficiently small smooth perturbations.

Use the five variables $(m,e,h,q)$ and evaluate a smooth local defining function for the curve at the four vertices. At a zero one can perturb the four values independently by normal variations supported near the four distinct parameters. Equivalently, include four circle parameters and impose eight coordinate equations, with independent variations in the plane at each parameter. This argument works on the subspace $h=q$ as well. A finite covering of the compact zero sets gives a finite collection of perturbations making the universal equations submersive near all zeros. Sard's theorem applied to projection onto the perturbations gives both assertions. For a smooth isotopy of embeddings the same argument with time cutoffs gives transversality for the square count relative to regular ends.

**Parity.** The number of geometric marked squares is odd for the generic curves used below. Connect the embedding through smooth regular embeddings to an ellipse with unequal axes. The transverse marked square locus of the isotopy modulo the four cyclic relabellings is a compact one-manifold with boundary. The action is free, and the marking selects whole components. The two end counts agree modulo two.

For the ellipse $x^T Bx=1$, $B$ positive definite with distinct eigenvalues, the opposite differences in the square equations give $m^TBe=m^TBJe=0$, so $m=0$. The remaining equations determine the common radius and require $e^TBe=(Je)^TBJe$. This last equation has simple roots at the bisectors of the eigenaxes. Thus the one geometric square is regular. Convexity gives the marking, proving the count.

<a id="s-d-03" name="s-d-03"></a>

### 3. Why a diagonal passes through every point

For now take generic smooth data as in §2. Divide the full marked rhombus manifold by cyclic shifts of the four names. Its components are circles. One of these circles has an odd number of square points. Start at a nonsquare and lift a circuit of this circle to the labelled manifold.

Every square crossing reverses the sign of $h-q$. A one-step shift exchanges $h$ and $q$, and a two-step shift preserves them. Consequently the lifted path ends at an odd shift of its start. Traversing the quotient circle twice takes the starting labels to their opposites.

Fix any $X\in\Omega$. If the moving diagonal $[a,p]$ missed $X$ throughout the double circuit, $K_{ap}(X)$ would stay constant. Its final value would also be
$$
                     K_{pa}(X)=1-K_{ap}(X).
$$
An integer cannot equal its complement. This proves the smooth assertion of Theorem 1, on one and the same lifted family for every $X$.

**Approximation.** A Riemann map $f$ of the unit disk onto $\Omega$ extends homeomorphically to the boundary by the Carathéodory theorem. The curves $f(s e^{it})$ as $s\uparrow1$ converge uniformly in positive parametrizations. For each $s<1$ they are smoothly isotopic to an ellipse. Indeed $(f(u e^{it})-f(0))/u$ extends smoothly to $u=0$ with limit $f'(0)e^{it}$. Translations, positive scalings, small smooth perturbations and a linear deformation of the circle to an ellipse supply the other steps.

For each fixed interior point $X$, all sufficiently close approximants enclose $X$ by winding. This alone gives a limiting rhombus through $X$ since a diagonal covering it cannot collapse. We retain connectedness in §3.1.

For Theorem 2 dilate about $O$ by factors tending to one so that the closed unit disk is strictly inside the approximants. Strict failure persists with a uniform margin. Otherwise a limiting quadruple would have area at least two, hence give four distinct boundary vertices. The same statements hold after sufficiently small generic perturbations.

<a id="s-d-04" name="s-d-04"></a>

#### 3.1. A single family on the limiting curve

The approximations give more than pointwise incidence. For each approximant take the lifted double circuit just constructed. We may start the circuit at the minimum of $L$ on that component, since changing the start does not affect the two-step permutation. Keep the entire image in the space of four boundary parameters, a compact torus.

If the minimum has a positive lower bound along a subsequence, take a Hausdorff limit of these images. It is compact and connected, since a separation would separate every sufficiently close approximating image. Section 1 excludes every degeneration. For every fixed $X\in\Omega$ the approximating images eventually contain a configuration whose diagonal covers $X$, so a member of this same limit covers $X$.

Otherwise pass to a sequence with minimum tending to zero. Fix $X_*\in\Omega$ and thresholds $d_j\downarrow0$, strictly decreasing, with $4d_1<\operatorname{dist}(X_*,\Gamma)$. On the $n$th curve arrange the minimum below $d_n$ by taking a subsequence. Wherever $L\le d_1$, the diagonal misses $X_*$ for all sufficiently close approximations, since $|a-p|\le2L$. Its index $K_{ap}(X_*)$ has opposite parities at the circuit ends.

On the closed parameter set $L\le d_n$, these parities must differ across some complementary interval. Otherwise extend the parity constantly over every gap, giving a continuous function on the whole interval with different endpoint values. Continuity follows from uniform continuity on the closed set and equality at the two ends of each gap. Keep that gap with its endpoints. Repeat within it at $d_{n-1},\ldots,d_1$.

Take simultaneous Hausdorff limits of the nested images, retaining both endpoints at each fixed level. This gives nested compact connected sets $H_j$ with $L\ge d_j$, hence genuine rhombi. Their distinguished endpoints have $L=d_j$ and different parities at $X_*$. For any $X\in\Omega$, join $X_*$ to $X$ by a compact path inside $\Omega$. When $2d_j$ is below its distance to $\Gamma$, both endpoint diagonals miss the path. Their indices then differ in parity at $X$ too. Connectedness forces a hit of $X$ in $H_j$. The union of the $H_j$ proves Theorem 1.

<a id="s-d-05" name="s-d-05"></a>

### 4. Selecting an interval with two square ends

Work with these generic smooth approximants. Cut the marked labelled manifold at squares and retain $h\ge q$. Its components are intervals or circles. Since $q^2\le hq<1$, the segment $[b,c]$ misses $O$. Select the components on which $K_{cb}(O)$ is odd.

For a geometric marked square in positive order $v_0,v_1,v_2,v_3$, write $k_i=K_{v_i v_{i+1}}(O)$ with indices modulo four. Its circumradius is less than one. Hence $O$ lies outside its convex hull. Indeed if $O$ were a convex combination of the vertices then the weighted mean of their squared distances to $O$ would equal the squared circumradius minus the squared distance of the circumcenter to $O$, contradicting the unit disk. Adding closed arcs now gives
$$
 \sum_{i=0}^3 k_i=1,\qquad
 D_i:=K_{cb}(O)= k_{i-1}+k_i\quad\text{when }a=v_i.
$$
The second identity uses that the triangle $cab$ misses $O$.

Since $D_i+D_{i+2}=1$, exactly two labels are selected, and they are adjacent. If they are $i,i+1$, the sum of their $K_{ab}(O)$ values is $k_i+k_{i+1}=D_{i+1}$, odd. Thus the sum of $K_{ab}(O)$ over all selected ends is odd by §2. At least one selected interval $I$ has different parities of $K_{ab}(O)$ at its ends. Its geometric endpoint squares may coincide. The argument counts their labels separately.

Along $I$, $K_{cb}(O)$ is a fixed odd integer, which need not have been prescribed in advance. The endpoint indices $K_{ab}(O)$ can differ only if the side contains $O$ somewhere along the interval. In particular $I$ contains a member with $L\ge2$. The point of the count is that it also applies to other paths joining $b$ back to $a$. This will let us prescribe much more than incidence at $O$.

<a id="s-d-06" name="s-d-06"></a>

### 5. How far the short diagonal stays from the center

Let $\xi$ be the unique root in $(0,1)$ of $\xi^3+\xi^2+\xi=1$ and put $\delta=\sqrt{1-\xi^2}=1/\xi-1$. The following calculation uses only the four distances from $O$ and $hq<1$, $h\ge q$.

Use coordinates about $m$ in the basis $e,Je$ and write $O=(x,y)$. Suppose $[b,c]$ meets $D$. Since both endpoints miss $D$, we have $u=|y|<q$ and $|x|<1$. If $|x|\ge h$, the nearer of $a,p$ gives
$$
 1\le (|x|-h)^2+u^2\le (|x|-h)^2+h^2\le |x|^2<1.
$$
Thus $|x|<h$. Distances to the nearer endpoints of both diagonals imply
$$
 h\ge \sqrt{1-u^2}+|x|
 \ge \sqrt{1-u^2}+\sqrt{1-(q-u)^2}
 \ge 1+\sqrt{1-q^2}.                                  \tag{2}
$$
The last sum is concave on $[0,q]$ and takes the same value at both ends. Hence $q(1+\sqrt{1-q^2})<1$. Squaring the inequality $q\sqrt{1-q^2}<1-q$ and factoring gives $(1-q)(1-q-q^2-q^3)>0$. Therefore
$$
 q<\xi,\qquad h>1/\xi,\qquad
 \operatorname{dist}(O,[b,c])=|x|\ge\sqrt{1-q^2}>\delta .
$$
If $[b,c]$ misses $D$, the distance bound is automatic. At a square neither diagonal can meet $D$, since (2) would imply $h>1$.

The bound is sharp for the calculation on four points. For example, take $q\uparrow\xi$ from below, $y=0$, $x=-\sqrt{1-q^2}$ and $h=1+\sqrt{1-q^2}$. All four distances are at least one, $hq<1$, and the distance to the short diagonal tends to $\delta$. This example makes no assertion about other rhombi on an enclosing curve.

<a id="s-d-07" name="s-d-07"></a>

### 6. Keeping one connected family

Index changes along the smooth intervals may be counted by ordinary transverse crossings. To arrange this, move $O$ by an arbitrarily small amount preserving strict containment, then translate the whole picture back. For each of the finitely many intervals use Sard's theorem for the two maps
$$
 (t,s)\longmapsto (1-s)a(t)+s v(t),\qquad v=b\ \text{or}\ m,
 \qquad 0\le s\le 1.
$$
The center misses their parameter boundaries by the square and short diagonal estimates. At a regular value there are finitely many crossings. Each changes the corresponding closed-loop winding by one modulo two, since locally a single interior point of the returning segment crosses the test point transversely.

Put $\ell_j=2^{1-j}\sqrt2$ for $j\ge1$. On the $n$th approximant start with $I$ from §4. Choose a closed subinterval $I_n$ on which $L\ge\ell_n$, with endpoint parities of $K_{ab}(O)$ different. Its ends can be chosen at $L=\ell_n$ or at original squares. Indeed all side crossings have $L\ge2$, and there are oddly many. Group them by the components of $\{L\ge\ell_n\}$ containing them. One group is odd and determines a nontrivial interval. Repeat inside it at $\ell_{n-1}$, and so on. This gives
$$
                   I_1\subset I_2\subset\cdots\subset I_n.
$$
At each stage any inherited endpoint still above the new threshold must be a square.

For fixed $j$ pass to a Hausdorff limit $C_j$ of the images of $I_j$ in the compact space of boundary parameter quadruples, also retaining the two endpoint limits. Take one diagonal subsequence for all $j$. The limits are compact, connected and nested. Every member is nondegenerate by §1 since $L\ge\ell_j$. The marking, the odd integer test on $cb$ and the differing endpoint parities on $ab$ persist by local constancy. For the endpoints this uses $L\le\sqrt2$. We use the connected union
$$
                       \mathcal C=\bigcup_{j\ge1} C_j .
$$
No compactness at vanishing side length or path connectedness of the limit is required.

<a id="s-d-08" name="s-d-08"></a>

### 7. Segments from the acute vertex

At either endpoint of $C_1$ we have $L=\sqrt2$, since square sides are strictly smaller. The triangle $abc$ misses the open disk $D_0$ of radius $1/\sqrt2$ about $O$. To see this, its circumradius is $L^2/(2h)=1/h<1$ because $h^2+q^2=2$ and $hq<1$ imply $h>1$. Hence $O$ lies outside by the weighted mean argument. Its sides $ab,ac$ miss $D_0$, since a chord of length $\sqrt2$ with both endpoints at distance at least one has distance at least $1/\sqrt2$ from $O$. For an interior perpendicular foot, use the nearer endpoint, at most half a side away. The base $bc$ has the stronger bound in §5.

Choose any continuous functions $X\in D_0$ and $\lambda\in[0,1]$ of the configuration on $C_1$. Write $R=(1-\lambda)b+\lambda c$. Close the positive arc from $a$ to $b$ by the two segments
$$
                              b\longrightarrow R\longrightarrow a .
$$
At either distinguished endpoint its index about $X$ equals $K_{ab}(O)$. Indeed the triangle misses the entire disk $D_0$, so both the change of test point and the change of return path preserve the index. The indices differ in parity. Since $[b,R]$ misses $D_0$ everywhere, connectedness forces $X\in[a,R]$ for some member. In particular every fixed $\lambda$ gives a sweep of $D_0$.

**A consequence at the center.** Taking $X=O$ and $\lambda=0,1$ gives two distinct rhombi with a side through $O$ in the labelled family. In each case $L\ge2$. If $\beta=2\arctan(q/h)$ is the angle at $a$, then $L^2\sin\beta=2hq<2$ gives $\beta<\pi/6$. Hence
$$
 h>\sqrt{2+\sqrt3},\qquad
 2q<\sqrt6-\sqrt2 .
$$
The entire sweep uses configurations with all four vertices on the boundary.

<a id="s-d-09" name="s-d-09"></a>

### 8. The long diagonal and an interior cut

Fix $0<\rho<1$ and choose $j$ with $2\ell_j<1-\rho$. On the smooth interval $I_j$ the index of the arc $ab$ closed by $b,m,a$ has odd change. At a square $O$ misses the square, and at $L=\ell_j$ the triangle $abc$ lies within $2\ell_j$ of $a$. Thus the endpoint indices equal $K_{ab}(O)$. Since $[b,m]$ misses $O$, there are oddly many transverse hits of $O$ by $[a,m]$.

Consider the open subset of $I_j$ given in the coordinates of §5 by
$$
                   -h<x<0,\qquad |y|<\rho .
$$
It misses the ends, since the projected point on $[a,m]$ would lie within $\rho$ of $O$, impossible at the small ends or on a square diagonal. For $|y|\le\rho$, $x=-h$ would put $a$ in $D$, and $x=0$ would put the nearer of $b,c$ in $D$ since $\big|q-|y|\big|<1$. Hence the components have ends at $|y|=\rho$. One contains an odd number of hits. Its closure runs from $y=-\rho$ to $y=\rho$ in some order.

A subsequential Hausdorff limit of these closed subinterval images gives a connected compact subset of $C_j$ with the same properties, including $-h<x<0$. For any $X$ with $|X-O|<\rho$, $(X-m)\cdot Je$ takes opposite signs at the two ends. At a zero the segment $[a,p]$ contains $X$, since its line cuts $D$ and the foot from $O$ lies between its endpoints, both outside $D$. Varying $\rho$ proves the long diagonal assertion. The sign argument also works for continuous choices of $X$ inside that smaller disk.

**The cut.** Throughout $\mathcal C$, $K_{cb}(O)-K_{cb}(p)$ is odd by (1). Subdivide $[c,b]$ at boundary points. The differences for the directed subsegments add, since the closing segments concatenate and full boundary circuits contribute zero difference. The following detail handles infinitely many intersections.

<a id="s-d-10" name="s-d-10"></a>

### 9. Separating gaps on an arbitrary Jordan curve

For fixed $O,p$ off the chord, sufficiently short subsegments with boundary endpoints give zero difference. By uniform continuity of the inverse parametrization they have a small closing arc, giving zero winding at both tests. Using the other arc also gives zero difference. Choose $\epsilon>0$ so this works for lengths below $3\epsilon$. Subdivide at the endpoints of all gaps of length at least $\epsilon$ and a finite $\epsilon$-net of $\Gamma\cap[c,b]$, including $c,b$. Each consecutive interval of length at least $3\epsilon$ is itself a gap. Its middle beyond $\epsilon$ from both ends has no intersection, and the gap containing that middle has its endpoints in the subdivision.

Thus some actual gap gives nonzero difference. An exterior gap contributes zero since its closing loop has constant index on the connected domain $\Omega$, including the inward limit at $p$. An interior gap is a crosscut. Of the two components take the one missing $O$. Its boundary consists of the gap and a boundary arc. The nonzero difference places $p$ on that arc, since its inward index differs from the value at $O$. This proves the separation in Theorem 2. No continuous choice of gap has been made.

**Counting the separating gaps.** In fact there are finitely many such gaps on each chord, and their number is odd. A sufficiently short gap has zero difference by the small-arc argument. Each separating gap contributes $1$ or $-1$, since its closure along the appropriate arc is a simple loop. All other gaps contribute zero. Add the contributions to get $K_{cb}(O)-K_{cb}(p)$, which is odd. This is a count of actual complementary intervals, even if the intersection of the chord with $\Gamma$ contains a Cantor set or intervals.

The argument works on every subsegment with endpoints on $\Gamma$. The difference across the subsegment is the signed sum over the separating gaps it contains. In §12 this will detect gaps on both sides of a specified point of the short diagonal.

<a id="s-d-11" name="s-d-11"></a>

### 10. Making the sweep pass through the interior

There is a way to impose interior incidence without assuming a continuous choice of complementary gap. Denote a member of $C_1$ by $T$. Choose **any** continuous family of paths $P_T$ from $O$ to $p(T)$ lying in $\Omega$ except at the last point. For example one may use the images of radial segments under a homeomorphism from the closed unit disk onto $\overline\Omega$ taking zero to $O$.

**Path incidence.** There is a compact connected set of triples $(T,s,\lambda)$ projecting onto all of $C_1$ and satisfying
$$
                P_T(s)=R_\lambda=(1-\lambda)b+\lambda c,
                \qquad 0<s,\lambda<1 .
$$
On this set the segments $[a,R_\lambda]$ still sweep $D_0$. Thus for a prescribed $X\in D_0$ the intersection with the short diagonal can be required to lie on the chosen path and strictly inside $\Omega$.

To prove it, take the degree at zero of $P_T(s)-R_\lambda$ on the unit parameter square. There are no boundary zeros. Its parity is the difference of the windings of the closed arc $cb$ at $O$ and $p$, hence odd. For detail, first stop the path just before $p$, without altering the degree. Concatenate the segment $bc$ with the arc $cb$ to make a loop. The added parameter rectangle for the boundary arc has no zeros. On the full rectangle the two copies of the translated path cancel in the boundary winding, leaving the difference of the two loop indices up to sign. Now use (1) and stability at $p$.

Each relatively open and closed part of the compact zero set has a locally constant fiber degree over $C_1$, by isolation, excision and continuity. If every component missed a fiber, each would lie in a relatively open and closed piece missing that fiber, by the equality of components and quasicomponents in compact spaces. A finite cover refined to a disjoint partition would give total degree zero. Thus one component projects onto $C_1$. On it the index argument of §7 applies verbatim, including for test points varying continuously on the component.

<a id="s-d-12" name="s-d-12"></a>

### 11. Hitting a separating gap or forcing three

The path in §10 may visit gaps which fail to separate $O$ from $p$. The following alternative addresses that distinction. For every $X\in D_0$ there is a member of $C_1$ with $X\in[a,R]$, $R\in[b,c]$, satisfying at least one of these conclusions.

1. The point $R$ lies in an **open interior gap** of $[b,c]$ separating $O$ from $p$.
2. There are at least **three distinct interior gaps** of $[b,c]$ separating $O$ from $p$. Two of them lie on opposite sides of $R$ along the chord. Among the three, one has length at most $2q/3$.

These assertions refer to the original curve, including when $R$ is itself on the boundary in the second alternative. At $X=O$ one has $q<\xi$ and $h>1/\xi$ in both cases. Indeed $O$ lies in the triangle $abc$, so $|y|\le q$ and $-h<x<0$ in §5. The two nearest-vertex estimates in (2) apply directly. In the second case a cut therefore has length below $2\xi/3$ and separates off depth greater than $1/\xi$.

**The incidence set.** Fix $X$ and let
$$
 W=\{(T,\lambda)\in C_1\times[0,1] : X\in[a,R_\lambda]\}.
$$
Each fiber over $T$ has at most one point. The ray from $a$ through $X$ has at most one intersection with the opposite side of the nondegenerate triangle. Some component of $W$ meets both end levels of $\lambda$. Otherwise split $W$ into disjoint compact pieces containing the two end levels separately, using the compact separation argument of §10. Their projections to $C_1$ are disjoint compact sets. Choose a continuous function to $[0,1]$ equal to one on the projection of the piece containing level zero and zero on the other projection, for example by distances. Its graph misses $W$, contrary to §7. Call a spanning component $W_0$.

<a id="s-d-13" name="s-d-13"></a>

### 12. What happens when gaps merge

On the compact set of pairs $(T,\mu)$ with $R_\mu\in\Gamma$ put
$$
        B(T,\mu)=K_{b R_\mu}(O)-K_{b R_\mu}(p),\qquad B(T,0)=0 .
$$
This is a continuous integer by §1, also at zero by the small-arc argument of §9. At one its value is $-K_{cb}(O)$, which is odd. The change across an individual gap is zero unless the gap is interior and separates $O$ from $p$, in which case it is $1$ or $-1$. This follows from the subdivision and Jordan separation arguments of §§8–9.

Assume the first alternative never occurs on $W_0$. At $(T,\lambda)\in W_0$ take the last boundary parameter $l\le\lambda$ and the first $r\ge\lambda$ on the segment, allowing $l=r=\lambda$. The labels $B(T,l),B(T,r)$ agree. Call the common value $E$. It differs at the two ends of $W_0$, so this integer function must be discontinuous somewhere.

At a discontinuity take a convergent sequence in $W_0$ whose labels differ from the limiting configuration's value $I$. Pass to a subsequence with constant label $J\ne I$ and limiting bracketing parameters $u,v$. This is possible by compactness and continuity of $B$ on its closed domain. In the limiting chord,
$$
        u<l\le\lambda\le r<v,\qquad
        B(T,u)=B(T,v)=J,\qquad B(T,l)=B(T,r)=I.
$$
Indeed $u,v$ are boundary parameters bracketing $\lambda$, and equality at either inner end would give $I=J$.

The intervals $[u,l]$ and $[r,v]$ have opposite nonzero changes $I-J$ and $J-I$. Each thus contains a genuine separating gap by §9. The remaining intervals $[0,u]$ and $[v,1]$ together account for the full odd change, so contain at least one more. The three open gaps are disjoint, so their lengths total at most $2q$. This proves the second alternative. In particular even simultaneous changes of both bracketing endpoints have been accounted for.

<a id="s-d-14" name="s-d-14"></a>

### 13. The remaining geometric problem

**What is still missing.** Every member of the connected family now carries a cut of length at most $2q$ with the separated boundary reaching perpendicular distance $h$ from its line. The product that must reach two is $2qh$ for the full short diagonal and its corresponding altitude. The argument forces a sweep by long diagonals while the short diagonals avoid a large central disk. It does not yet exclude simultaneous motion of short cuts and deep boundary arcs with $qh<1$ throughout.

**A useful distinction.** Sections 10 and 11 give different controls on the intersection of the ray from $a$ through $O$ with $[b,c]$. The path theorem prescribes a continuously varying interior path, but the gap met on it could be a detour. The alternative in §11 controls separation and forces three cuts if it cannot force direct incidence. It does not prescribe the path.

For example, if the whole short chord is an interior crosscut for every member of $C_1$, the first alternative holds, and one can use any of the paths in §10. Even then the product estimate needs another argument. In coordinates centered at $m$, take $h=4$, $q=1/10$ and $O=(-2,0)$. The segment from $a$ through $O$ reaches the midpoint of $[b,c]$, and all four distances from $O$ exceed one. The area of this particular rhombus is only $4/5$. These parameters can be realized locally on the boundary of the union of the closed unit disk about $O$, the rectangle $[-3,3]\times[-q,q]$, and the triangles joining its vertical ends to $a$ and $p$. Its horizontal sides begin just outside the disk and cross the circle twice. The two sloping sides at $a$ stay outside the disk. This Jordan example also has a square of area two on the exposed circle at angles $\pi/4+k\pi/2$.

For a disk of radius $r$, the length statements scale by $r$ and area by $r^2$. On a circle every inscribed parallelogram is a rectangle, and an inscribed rhombus is therefore a square of area $2r^2$.

*Relation to the investigation.* The arc indices and the subdivision at actual complementary gaps use the ideas of chapter B and Planar Peg Notes and the preceding note on interior crosscuts. The square count, the selected interval, and the nested limiting argument here give a different continuation. No assumptions on depth, winding or diameter enter the argument.

[Return to contents](#contents) · [Next chapter](#ch-e)

---

<a id="ch-e" name="ch-e"></a>

## E. Rhombi across narrow openings

<details>
<summary>Sections in chapter E</summary>

- [1. The chamber and its artificial boundary](#s-e-01)
- [2. The connected family and its labels](#s-e-02)
- [3. The odd shift and the limiting chamber](#s-e-03)
- [4. A chamber of radius at most the square root of five](#s-e-04)
- [5. What must escape on each circle](#s-e-05)
- [6. The angular calculation and sector criteria](#s-e-06)
  - [6.1. Tangent strips and four simultaneous directions](#s-e-07)
  - [6.2. A limit of the truncation argument](#s-e-08)
- [7. The alternative in an arbitrary chamber](#s-e-09)
- [8. The cut and the size of the indentation](#s-e-10)
- [9. Applying the alternative to a forced neck](#s-e-11)
- [10. Convex chambers and a quantitative extension](#s-e-12)
  - [10.1. The lower bound on the short half-diagonal](#s-e-13)
  - [10.2. Controlling the whole chamber](#s-e-14)
  - [10.3. Why arbitrarily thin configurations do not interfere](#s-e-15)
  - [10.4. Exterior gaps must also cooperate](#s-e-16)
- [11. Mixing two transverse chords](#s-e-17)
- [12. A construction using the transition to a neck](#s-e-18)
- [13. The circular chamber with an arbitrary transition](#s-e-19)
- [14. What a single rotating neck can and cannot do](#s-e-20)
- [15. Removing the circular arc](#s-e-21)
- [16. A connected family amid the folds](#s-e-22)
- [17. Keeping the moving ends inside the chamber](#s-e-23)
- [18. A numerical chamber](#s-e-24)
- [19. Following the original continuation](#s-e-25)
- [20. Forcing a reach or a vertical separation](#s-e-26)
- [21. Connected pairs with both endpoints inside](#s-e-27)
- [22. The remaining obstruction](#s-e-28)

</details>

*Closing a chamber, tracking its contacts, and testing angular escape*

Let $\Gamma$ be a Jordan curve, $\Omega$ its bounded domain, and $O$ the center of an open unit disk in $\Omega$. Write $A$ for the largest area of a rhombus with its four vertices on $\Gamma$. Take zero for an empty set. A positive supremum is attained by compactness. Only the vertices are constrained. For an enclosed disk of radius $r$, multiply the lengths below by $r$ and areas by $r^2$.

**Main results.** The following are sufficient for $A\ge2$.

1. A Jordan chamber containing the disk has its boundary on $\Gamma$ except at one opening of diameter less than $\sqrt2$. The chamber is convex, or lies within distance $\sqrt5$ of $O$, or satisfies the quantitative condition of §10. Each option suffices. The rest of the original domain can have arbitrary shape and extent.
2. At some radius $1<R\le\sqrt5$, the part of the circle reachable through the interior from $O$ without first leaving that radius lies in one sector or two antipodal sectors, each of aperture less than $\arctan(4/3)$, about $53.13^\circ$. Sections 5–6.1 give stronger tests, including the case of the open strip between two tangents at $R=\sqrt5$.
3. Two boundary graphs spanning a chamber satisfy the chord hypotheses of §11. This construction gives a rhombus directly from two different transverse chords.

The common idea behind the first two results is that the labels of an inscribed rhombus must sometimes shift by an odd number of steps. If every large rhombus used an artificial opening, this shift would have to be possible using only simultaneous contacts with the openings.

For a general chamber the conclusion is a dichotomy in §7. Under strict failure, either the chamber itself still carries a deep separating cut with a quantitative inward indentation, or a connected family of rhombi uses its artificial boundary through a whole interval of areas up to two. Section 9 applies this to the sweep cuts. Section 10.4 gives a separate obstruction on the exterior gaps of the convex hull. Sections 12–17 exclude the two-chamber model and extend the construction to folded walls. Sections 19–21 follow the original contacts beyond the flaring example of §6.2. The unrestricted conjecture remains unresolved.

<a id="s-e-01" name="s-e-01"></a>

### 1. The chamber and its artificial boundary

Write $K$ for a closed Jordan region containing the open unit disk. In applications $K\subset\overline\Omega$. Suppose
$$
       \partial K\setminus\Gamma\ \subset\ G=\bigcup_{j=1}^N G_j,
       \qquad G_j\subset\partial K\text{ compact}.
$$
The $G_j$ are the openings, including their lips. No graph or support assumption is implicit. We may also use the actual open set of missing contacts when taking an open cover in §§5–6.

Use a **cyclic rhombus**, whose vertices occur in positive order both on the chamber boundary and around the rhombus. Up to cyclic relabelling write
$$
 a=m-he,\quad b=m-qJe,\quad p=m+he,\quad c=m+qJe,
 \qquad h\ge q>0.
$$
Here $e$ is a unit vector and $J$ rotates by $\pi/2$. The side length and area satisfy
$$
               L^2=h^2+q^2,\qquad S=2hq\le L^2.
$$
Use labels $0,1,2,3$ before making any choice of the long diagonal.

**Colour test.** Fix $0\le B<2$. Assign bits $c_j\in\{0,1\}$ to the openings. Require that in every chamber rhombus with $S>B$, simultaneous contacts of labels $i,k$ with $G_j,G_l$ satisfy
$$
                       i+c_j=k+c_l\pmod 2.                    \tag{1}
$$
Include the case of one opening and that of one vertex belonging to two sets. Adjacent vertices require different colours and opposite vertices the same colour.

One opening of diameter $w<\sqrt2$ passes with $B=w^2$, as no two adjacent vertices can then lie in it. For many openings one common colour works if every pair of points in their union has distance at most $\sqrt B$ or greater than $\operatorname{diam}(K)/\sqrt2$. Indeed the length of a side is at most this last quantity by the diagonal formula. The criterion does not constrain how the original curve travels beyond the openings.

<a id="s-e-02" name="s-e-02"></a>

### 2. The connected family and its labels

Here are details of the parity input, including the compactification needed later. Orient each boundary positively. Write $K_{uv}(X)$ for the winding of the positive boundary arc $u$ to $v$ closed by the segment back to $u$, about a point in the interior off $[u,v]$. Since $K_{uv}+K_{vu}=1$, the inward value at a boundary point off the segment is defined using whichever arc misses that point. These indices are locally constant under uniform convergence of parametrizations and motion of the marked parameters while the test point avoids the chord. At a boundary test point use the complementary loop whenever necessary.

Mark a cyclic rhombus if each directed side arc closed by its chord has winding zero about both remaining vertices. This condition is open and closed on the nondegenerate cyclic locus and invariant under cyclic shifts. In particular
$$
                        K_{cb}(p)=0,\qquad K_{cb}(a)=1.        \tag{2}
$$
For the first identity replace the arc through $a$ by the two sides in the test about $p$. Then use the other arc about $a$ for the second.

For generic smooth Jordan curves the labelled marked rhombi form a compact one-manifold and the squares cut it transversely. Before selecting $h\ge q$, use the five variables $(m,e,h,q)$ and four contact equations. At distinct contacts independent normal perturbations of the embedding make these equations submersive, also on $h=q$. One may equivalently include four boundary parameters and impose eight coordinate equations. A finite cover and Sard's theorem give the claimed regularity.

For compactness, if either diagonal collapses, its opposite parameters agree in the limit by injectivity. Cyclic order forces an intervening parameter to coincide as well, and the midpoint equation gives total collapse. Total collapse is impossible along a compact smooth isotopy of regular embeddings, since both chord lines would converge to the tangent despite being perpendicular. These arguments also justify the finite cover of the zero sets and regularity under sufficiently small smooth perturbations.

<a id="s-e-03" name="s-e-03"></a>

### 3. The odd shift and the limiting chamber

The geometric marked square count is odd on the approximants used here. Connect the embedding to an ellipse with unequal axes. Apply the preceding transversality argument to squares along the isotopy, using time cutoffs relative to regular ends. Modulo cyclic relabelling the marked square locus is a compact one-manifold with boundary. The action is free. On the ellipse $x^T Mx=1$, opposite differences in the square equations force $m=0$. The two remaining equations determine the radius and require the diagonal directions to bisect the eigenaxes. The angular equation has simple roots, giving one regular geometric square, marked by convexity.

For approximation take interior circles under a Riemann map $f$ to the chamber, using its Carathéodory extension. They converge uniformly in positive parametrizations. The normalized circles $(f(s e^{it})-f(0))/s$ extend smoothly to the round circle at $s=0$, giving the required isotopies after translations, scalings and small smooth perturbations. Dilations tending to one can put the unit disk strictly inside.

In the quotient of the marked manifold by cyclic relabelling, some circle has an odd number of squares. Lifting one circuit changes the sign of $h-q$ an odd number of times, so the ending labels differ by an odd cyclic shift. The full lift is therefore connected and invariant under all cyclic relabellings. It has an odd number of geometric squares.

Take a subsequential Hausdorff limit $H$ of these full lifts in the compact space of four boundary parameters. Then $H$ is compact, connected and shift invariant. The only possible degenerate members are totally collapsed, by §2. Set their area equal to zero. Every positive-area member is a genuine marked cyclic rhombus.

**Transfer.** Under (1),
$$
                           \min_H S\le \max(A,B).             \tag{3}
$$
Otherwise every member has a vertex in an opening. Assign it $i+c_j$ modulo two using any such contact. This is well defined by (1), and continuous by the finite closed cover by contact sets. The bit must be constant, yet a one-step cyclic shift reverses it. This argument also works with an open cover when the assigned bits agree at overlaps.

<a id="s-e-04" name="s-e-04"></a>

### 4. A chamber of radius at most the square root of five

**Theorem.** If $K\subset\overline B(O,\sqrt5)$, the family $H$ can be chosen so that every member contains $O$ in its closed rhombus and has $S\ge2$. Under (1) this implies $A\ge2$.

First let the outer radius be strictly below $\sqrt5$. No rhombus on this boundary has a side through $O$. Otherwise write the side as $[-u e,v e]$ relative to $O$, where $u,v\ge1$ and $L=u+v$. Its opposite side is a translation by a vector of length $L$. The original midpoint has norm at most $L/2-1$, so the opposite midpoint has norm at least $L/2+1$. The mean squared radius of the opposite endpoints is at least
$$
                         (L/2+1)^2+(L/2)^2\ge5 .
$$
On the approximating full lift each side index at $O$ is constant, and all four are equal by the shift. Their sum equals one minus the polygon winding at $O$. Only zero is divisible by four, so $O$ is inside every member.

Suppose $2hq<2$ in such a member. Then $q<1$. In the diagonal frame write $O=(x,y)$ relative to $m$, with $u=|y|\le q$ and $|x|\le h$. The two nearest vertices give
$$
 h\ge \sqrt{1-u^2}+|x|\ge
 \sqrt{1-u^2}+\sqrt{1-(q-u)^2}\ge 1+\sqrt{1-q^2},
$$
by concavity. It follows that $q<\xi$, where $\xi^3+\xi^2+\xi=1$. Indeed square $q\sqrt{1-q^2}<1-q$ and factor. The farther long vertex has radius at least
$$
              h+|x|\ge 1+2\sqrt{1-q^2}>2.67>\sqrt5,
$$
a contradiction. For outer radius exactly $\sqrt5$, first compress radii above $3/2$ slightly by increasing radial homeomorphisms tending to the identity. Apply the strict result and take Hausdorff limits of the invariant families. Area prevents collapse. Equation (3) finishes the proof.

<a id="s-e-05" name="s-e-05"></a>

### 5. What must escape on each circle

Fix $1<R\le\sqrt5$. Let $E_R$ be the directions of points $z\in\Omega$ on $|z-O|=R$ accessible by a path from $O$ in $\Omega$ with all preceding points strictly inside that circle. Use the smaller angle between any two directions. Put
$$
 k=R^{-2},\quad u_+=\frac{1+k+\sqrt{-1+6k-k^2}}2,\qquad
 \alpha=2\arcsin(\sqrt{u_+}/2),\quad
 \beta=2\arccos\frac{R-1}{2R}.
$$

**Angular obstruction.** If $A<2$, the connected open arcs of $E_R$ cannot be coloured by bits in such a way that

- directions separated by an angle in $[\alpha,\pi/2]$ have different colours,
- directions separated by an angle in $[\beta,\pi]$ have the same colour.

Both tests include pairs in the same arc. Equivalently there must be a finite closed walk of arcs with an odd number of different-colour requirements. The equivalence follows by propagating a bit from a base arc along finite walks in each graph component. For the whole circle use one component.

**Obtaining the family.** Use smooth interior approximations converging uniformly to $\Gamma$, contained in $\Omega$ and enclosing disks of radii $r_n\to1$ about $O$. Choose transverse radii $R_n\to R$ with $1<R_n<R$ and $R_n<\sqrt5 r_n$. Take the chamber of the intersection with the open radius-$R_n$ disk containing $O$. Its boundary is Jordan. Indeed transverse intersection gives finitely many disjoint piecewise smooth boundary circles, and the complement of the intersection is connected on the sphere as the union of two connected complements sharing infinity. Hence no component has a hole.

Apply §4 at scale $r_n$. A Hausdorff limit of the invariant families in vertex space consists of genuine rhombi of area at least two, containing $O$. Every vertex lies on $\Gamma$ or on the radius-$R$ circle in $\overline\Omega$. Under failure some vertex in each member is off $\Gamma$, hence in $\Omega$ on that circle.

<a id="s-e-06" name="s-e-06"></a>

### 6. The angular calculation and sector criteria

Each such vertex is accessible. Its approximating vertices are eventually on the truncating circle since the original approximating boundaries approach $\Gamma$. Join $O$ to them within their chambers, then join them to the limit by segments in a small ball inside $\Omega$. The final segments stay inside the radius-$R$ disk until their endpoint. Accessibility is open on the circle by the same local construction.

Consider adjacent contacts of radius $R$ at angle $\theta$. Put their side at height $z=R\cos(\theta/2)$ with length $L=2R\sin(\theta/2)$. Place its midpoint on the vertical axis, so its endpoints have abscissas $\pm L/2$. Its translation to the opposite side has components $(t,-d)$ with $t^2+d^2=L^2$ and $d\ge z$ since the rhombus contains $O$. Thus $u=L^2/R^2\ge4/5$. Also $u\le2$ by the diameter bound. The nearer opposite endpoint has squared radius
$$
 1\le(L/2-|t|)^2+(d-z)^2\le L^2/4+(L-z)^2 .
$$
Consequently $2u^2-2(1+k)u+(1-k)^2\ge0$. The quadratic at $u=2/5$ is nonpositive for $1/5\le k\le1$, and the smaller root is therefore at most $2/5$, so $u\ge u_+$. This gives $\alpha\le\theta\le\pi/2$.

For opposite contacts the midpoint has radius $z=R\cos(\theta/2)$. The other diagonal lies on the radial line if $z>0$. It straddles $O$ since $O$ is in the rhombus. Its half-length is at least $z+1$ and at most $R-z$, giving $\theta\ge\beta$. The antipodal case already satisfies the bound.

A colouring would assign a consistent bit to every member as in §3, using the open cover of contacts off $\Gamma$. The odd shift rules it out.

**Consequences.** One sector or two antipodal sectors, each narrower than $\alpha$, suffice for $A\ge2$ using one colour. Two disjoint closed sectors of widths below $\alpha$ within a sector narrower than $\beta$ also suffice, using different colours. The separation matters. One cannot change colours in the middle of a connected opening. At $R=\sqrt5$, $\alpha=\arctan(4/3)$ and $\beta>147^\circ$. For smaller radii $\alpha$ increases and $\beta$ increases.

<a id="s-e-07" name="s-e-07"></a>

#### 6.1. Tangent strips and four simultaneous directions

**Tangent strip theorem.** Suppose every accessible point at radius $\sqrt5$ lies strictly between two parallel tangent lines to the unit disk. Then $A\ge2$. In particular this holds if the entire domain lies in that strip. The local condition puts no restriction at greater radii.

In coordinates with the tangents at $y=\pm1$, the accessible directions lie in the two open sectors
$$
              |\sin\theta|<1/\sqrt5 .
$$
Each has angular width $2\arcsin(1/\sqrt5)=\arctan(4/3)$. Inside either open sector every pair has angular separation strictly below $\alpha$. Between the two sectors the separation is strictly above $\pi/2$. Thus a single colour works even at this limiting aperture.

**Four-direction test.** Define
$$
             D_R=\max\{\pi/2-\alpha,\ \pi-\beta\}.
$$
Under failure, for every angle $\psi$ at least one of the four directions $\psi+j\pi/2$, $j=0,1,2,3$, has an accessible direction within angular distance $D_R/2$. At $R=\sqrt5$ this tolerance is approximately $18.435^\circ$. It tends to zero as $R$ decreases to one.

Indeed, if the four closed angular windows were all empty, colour the four remaining open sectors alternately. Two directions in one sector are less than $\pi/2-D_R\le\alpha$ apart, and directions in opposite sectors are more than $\pi/2$ apart. Directions in adjacent sectors are less than $\pi-D_R\le\beta$ apart. This is a permitted colouring, a contradiction.

In particular if the accessible directions at some radius are covered by $N$ arcs of widths $w_j$ in radians, strict failure requires
$$
                        \sum_{j=1}^N(w_j+D_R)\ge\pi/2 .
$$
Enlarge the arcs at both ends by $D_R/2$ and project angles modulo $\pi/2$. Their projections have to cover the entire quotient circle. The inequalities apply even when the accessible parts within an arc have infinitely many components.

<a id="s-e-08" name="s-e-08"></a>

#### 6.2. A limit of the truncation argument

The single-sector aperture at $R=\sqrt5$ is optimal for an argument that must find all four contacts on the retained, noncircular part of this truncation. Here is a family of examples. The missing part of the original curve will matter in §§19–21.

Fix $0<\lambda<1/3$, set $g(x)=1+\lambda(x+1)$ and choose $b$ by
$$
                    b^2+g(b)^2=5,\qquad 1<b<2.
$$
Consider the unit disk centered at the origin. Intersect the region $x\ge-1$, $|y|\le g(x)$ with the closed disk of radius $\sqrt5$. Its boundary consists of the three straight sides
$$
 x=-1,\quad |y|\le1,\qquad y=\pm g(x),\quad -1\le x\le b,
$$
together with the right circular arc between $(b,\pm g(b))$. The sector spanned by that arc has aperture $2\arctan(g(b)/b)$, strictly greater than $\arctan(4/3)$ and tending to it as $\lambda\downarrow0$. This configuration is realized by continuing the two sloping sides to $x=3$ and joining them vertically, for instance. Every point of the open circular arc is then accessible.

**No nondegenerate parallelogram has all four vertices on those three straight sides.** Two vertices would lie on one supporting line. They must be adjacent, and the opposite side would be parallel. If the first side is vertical, its length is at most two, whereas a parallel pair to the right must have separation $2g(x)>2$. If the first side is on the upper line, the opposite pair must lie on the back and lower sides. Any nonvertical segment between distinct points of these latter sides has negative slope, whereas the upper line has positive slope. The lower line is handled by reflection. The argument includes the lips and both back corners.

Thus an arbitrarily small increase in the single-sector aperture can make every rhombus of the truncated chamber use the open circular arc. Even the example with a vertical closure at three has large rhombi by convexity. This limitation concerns what can be deduced on the truncated boundary alone.

<a id="s-e-09" name="s-e-09"></a>

### 7. The alternative in an arbitrary chamber

Suppose $A<2$ and (1) holds with $B<2$. At least one of the following occurs.

**I. A deep cut remains.** A marked cyclic chamber rhombus has $O\in(a,b)$, $S<2$, and a genuine interior crosscut in its short diagonal separating $p$ from $O$. In particular
$$
              2q<\sqrt6-\sqrt2,\qquad h>\sqrt{2+\sqrt3}.
$$
The vertex $b$ lies more than $0.30$ inside the convex hull of the unit disk and $p$, in the sense of distance to the hull boundary.

**II. The opening is used through an interval of areas.** For every $\max(A,B)<t<2$ a compact connected family of chamber rhombi takes every area in $[t,2]$ and uses an artificial contact throughout. For a single straight supporting opening of length $w<\sqrt2$, take $B=w^2$. Exactly one vertex lies on it and the other three are on $\Gamma$, with the same label at the opening throughout this family.

**Proof.** If $\max_H S\ge2$, (3) gives II. A continuous function on a compact connected space whose image contains $[t,2]$ has a component of the inverse image of that interval meeting both levels. Otherwise separate the levels there by a relatively open and closed partition, using equality of components and quasicomponents in compact spaces. Adjoining the two outside ranges gives a disconnection. With a straight supporting opening, two opposite contacts there are impossible by convexity of the rhombus and the supporting half-plane. Two adjacent ones are excluded by length.

If $\max_H S<2$, the entire selected lift on each sufficiently late approximant has $S<2$. Cut that lift at squares, keep $h\ge q$, and select intervals with $K_{cb}(O)$ odd. The short diagonal misses $O$ since $q<1$. To check the count, at a square $v_i$ write $k_i=K_{v_i v_{i+1}}(O)$. The circumradius is below one, so $O$ is outside the square by the weighted mean squared distance identity for convex combinations. Thus $\sum k_i=1$ and $K_{cb}(O)=k_{i-1}+k_i$ when $a=v_i$.

<a id="s-e-10" name="s-e-10"></a>

### 8. The cut and the size of the indentation

Exactly two adjacent square labels are selected, since opposite sums are complementary. The sum of $K_{ab}(O)$ at those two labels is odd. The lift has an odd number of geometric squares, so some selected interval has different endpoint parities on $ab$. Hence $O\in(a,b)$ somewhere. Pass to the limit using $L\ge2$ and §2. The short chord index stays odd. Writing $\gamma=2\arctan(q/h)$, we have $L^2\sin\gamma<2$, hence $\gamma<\pi/6$, giving the bounds in I.

By (2), $K_{cb}(O)-K_{cb}(p)$ is odd. Such differences add on subdividing the chord at boundary points. Small enough pieces contribute zero by closing with a small boundary arc, using uniform continuity of the inverse parametrization. If pieces shorter than $3\epsilon$ suffice, subdivide at a finite $\epsilon$-net of the boundary intersections, the ends, and endpoints of every gap of length at least $\epsilon$. Every remaining piece of length at least $3\epsilon$ is itself a gap, since its middle beyond $\epsilon$ from either end has no intersections. An exterior gap contributes zero by constancy on the chamber interior. Thus an interior gap separates $O$ from the boundary point $p$ in the sense that $p$ lies on the arc cut off from $O$.

**Indentation.** Put $m=0$ in diagonal coordinates and $O=(-\tau h,-(1-\tau)q)$ on $ab$. Then $\tau\le1-1/L$. Combining the unit disk with $p$ in weights $1,\tau$ gives a disk whose center has distance $2\tau q/(1+\tau)$ from $b$, with radius $1/(1+\tau)$. The resulting clearance at $b$ exceeds $0.30$. Indeed $qL=hq/\cos(\gamma/2)<1.04$. For $z=1/L$ we have
$$
 1-2\tau q-0.30(1+\tau)
 >0.4-1.78z+2.08z^2>0
$$
by the negative discriminant. This proves I. The indentation estimate uses the disk and a single far contact.

<a id="s-e-11" name="s-e-11"></a>

### 9. Applying the alternative to a forced neck

Start with the original curve under strict failure. With no openings, alternative II is impossible. Apply I and write $U$ for the chamber containing $O$ after cutting along the interior gap $J_0$ obtained there.

If the cut misses the open unit disk, close $U$ by the cut itself. If it meets the disk, replace the portion in the disk by the minor circular arc on the far side of the cut line. This gives a Jordan chamber containing the disk with one opening $G$ satisfying
$$
            \operatorname{diam}G\le |J_0|\le2q,
            \qquad (2q)^2<2hq\le A.                         \tag{4}
$$
The last strict inequality uses $2q/h=2\tan(\gamma/2)<1$. For the first, the diameter of the minor arc equals its chord, and the two straight tails add at most their lengths. The disk meets the cut line in precisely the open chord being replaced because neither gap endpoint lies in the open disk. The two parts of the open disk on opposite sides of its chord lie in the two different chambers by local separation across the interior cut. Thus the far circular cap belongs to the closure of the other chamber. The two chamber closures meet only on the cut, so the replacement arc misses the retained boundary arc except possibly at its ends. This also treats contact between the original boundary and the inball.

Apply §§7–8 again to this new chamber. By (4) alternative II now covers each $[t,2]$ with $A<t<2$. When the opening is a straight support segment, this is a connected family of triples on the retained original boundary whose fourth vertices lie inside the old neck. If I occurs, there must be a deep cut and the stated indentation on the retained chamber. If the artificial segment is supporting, the indented vertex is an original contact since every point of that segment has zero clearance in the chamber hull.

This reduction is applicable to every cut obtained in I on the original curve. Disjointness of successive cuts and termination of repeated removals are both unproved.

<a id="s-e-12" name="s-e-12"></a>

### 10. Convex chambers and a quantitative extension

For a convex chamber every inscribed rhombus has area at least two. Here is a stability estimate that also permits inward folds. Define
$$
 \epsilon(v)=\operatorname{dist}(v,\partial\operatorname{conv}K),
 \qquad R_G=\max_{v\in G}|v-O| .
$$
Use $R_G=0$ for an empty opening set.

**Theorem.** Under (1), $A\ge2$ if either of the following bounds holds.
$$
 (3+R_G)\max_{v\in\partial K}\epsilon(v)\le 1/200,
 \qquad\text{or}\qquad
 \max_{v\in\partial K}(3+|v-O|)\epsilon(v)\le 1/200.          \tag{5}
$$
There is no bound on the diameter or on the number of folds. The numerical tolerance is sufficient and has not been optimized.

For each boundary point $v$ take a unit vector $n$ with $n\cdot(z-v)\le\epsilon(v)$ throughout $K$. Such a vector is obtained from a supporting plane of the convex hull closest to $v$, equivalently by taking the largest disk about $v$ in that hull. In particular $n\cdot(v-O)\ge1-\epsilon(v)$.

Use coordinates centered at $m$ with the two signs chosen so $O=(x,y)$, $x,y\ge0$. Write $s=x/h$, $t=y/q$ and let $v_h=(h,0)$ and $v_q=(0,q)$ be the two vertices on these positive axes. At $v_q$, with $n=(n_x,n_y)$, put $k_q=q n_y$ and $e_q=\epsilon(v_q)$. The opposite vertex and both long vertices give
$$
                2k_q\ge-e_q,\qquad h|n_x|\le k_q+e_q .
$$
The disk therefore yields
$$
        1-e_q(1+s)\le k_q(1-t+s).                           \tag{6}
$$
Interchanging the axes gives $1-e_h(1+t)\le k_h(1-s+t)$ with $k_h=h n_x$ for the normal at $v_h$.

<a id="s-e-13" name="s-e-13"></a>

#### 10.1. The lower bound on the short half-diagonal

For convex $K$, both axial support values are positive since each is at least the smaller half-diagonal divided by $\sqrt2$. With zero errors, adding the two inequalities after division gives $1/h+1/q\le2$, whence $hq\ge1$. The argument below applies also to convex chambers and deals with possible collapse in the invariant limit.

Assume (5), put $d=1/200$ and $a_0=1-d$, and suppose $A<2$. We use (6) only in configurations with
$$
                       h\ge1,\quad q\ge 1/4
$$
and either a vertex in $G$ or $O$ on a diagonal. Then $k_q\ge\max(h|n_x|,q|n_y|)-e_q\ge q/\sqrt2-e_q>0$, and likewise $k_h>0$. If a vertex is in $G$, $s\le1+R_G$ by comparing $O$ to that vertex along the first axis. In the diagonal case $s\le1$. Also $s\le |v_q-O|$ and $s\le1+|v_h-O|$. Thus either version of (5) gives $e_q(1+s)\le d$. Equation (6) now gives $t<1+s$, so $e_h(1+t)\le d$ as well. We obtain
$$
  1-t+s\ge a_0/k_q,\qquad 1-s+t\ge a_0/k_h,
  \qquad \frac1h+\frac1q\le\frac2{a_0}.                     \tag{7}
$$
In particular $q=1/4$ is impossible in this range. The restriction on $q$ is important. For a very thin rhombus an approximate supporting normal may point in the wrong direction.

We next show that within this range $S\le2$ forces the entire chamber into radius $\sqrt5$. This uses all four approximate support inequalities and a bound on the displacement of $m$ from the disk center.

<a id="s-e-14" name="s-e-14"></a>

#### 10.2. Controlling the whole chamber

Suppose $hq\le1$. From (7), $k_h/h\ge a_0/(2h-a_0 h/q)\ge a_0^2$, since the positive denominator is at most $2h-a_0h^2\le1/a_0$. The same holds for $k_q/q$ by exchanging the variables in this estimate. Thus at the two positive vertices the ratio of the transverse to the axial normal component is at most
$$
                       \tau=\sqrt{1-a_0^4}/a_0^2 .
$$
The disk inequalities now imply $x\le h-a_0+\tau y$ and $y\le q-a_0+\tau x$. Since $h+q\le2/a_0$ by (7),
$$
  |m-O|\le x+y\le M=\frac{2/a_0-2a_0}{1-\tau},
  \qquad q\ge b_0=a_0-\tau M,\qquad h\le1/b_0 .
$$
At every vertex, including the two negative ones, its normal has outward axial component at least $c=(a_0-M)b_0$, because $n\cdot(v-m)\ge a_0-M$. For any $z\in K$ different from $m$ take the signed axis within $45^\circ$ of $z-m$. The corresponding normal has scalar product at least $(c-\sqrt{1-c^2})/\sqrt2$ with that unit direction. The support inequality at the vertex on that axis gives
$$
       |z-O|\le M+\frac{\sqrt2(1/b_0+d)}{c-\sqrt{1-c^2}}<\sqrt5 .
$$
For a numerical check with outward rounding, $\tau<0.143$, $M<0.024$, $b_0>0.991$, $c>0.962$. Substitution of these weaker bounds still gives a radius below $2.11$.

By §4 this contradicts $A<2$. Thus the tested configurations with $h\ge1$, $q\ge1/4$ must have $S>2$. It remains to justify reaching this range, and to prevent the selected family from escaping it.

<a id="s-e-15" name="s-e-15"></a>

#### 10.3. Why arbitrarily thin configurations do not interfere

The family $H$ has a member with a diagonal through $O$. Indeed, on each approximating full lift the winding $K_{ap}(O)$ would otherwise be constant but would become its complementary integer under a two-step shift. Take a limit of these hits. The covering segment has length at least two, excluding collapse.

For this member $h\ge1$. If the short diagonal contains $O$ then $q\ge1$. Otherwise, in the coordinates of §10, $O=(x,0)$ with $0\le x\le h$. Combining the unit disk and $(-h,0)$ with weights $1,x/h$ puts a disk of radius at least $1/2$ centered at $m$ in the convex hull of $K$. Thus $q\ge1/2-d$, since a short vertex lies within $d$ of that hull's boundary. By §§10.1–10.2 this member has $S>2$.

Consider the closed subset of $H$ given by
$$
                          S\ge2,\qquad q\ge1/4 .
$$
Here $q$ denotes the smaller half-diagonal without choosing a labelling. The subset is nonempty. Every member uses $G$ by $A<2$, and $h\ge1$ follows from $hq\ge1$. Neither equality on the two displayed boundaries is possible by §§10.1–10.2. The subset is therefore open as well. Connectedness makes it all of $H$, contradicting (3). This proves §10.

**Example with two openings.** Take the rectangle $[-4,4]\times[-1,1]$ and replace a central subsegment of length one on each vertical end by arbitrary outward Jordan arcs, keeping a simple boundary. Each opening has diameter one. The distance between them is at least eight, whereas the chamber diameter divided by $\sqrt2$ is $\sqrt{34}$. Equation (1) holds with one colour and $B=1$. The result survives small inward folds as in (5). In particular the chamber can be altered between the ends while the two attached regions have unlimited depth. No regularity of their boundaries is needed.

<a id="s-e-16" name="s-e-16"></a>

#### 10.4. Exterior gaps must also cooperate

There is a second application of the same argument in the opposite direction. Take $K=\operatorname{conv}\Gamma$, which need not lie inside the original domain. The openings here are the connected components of $\partial K\setminus\Gamma$. Each is a straight open segment with both endpoints on $\Gamma$ and with its interior in the exterior of the Jordan curve. Indeed extreme points of the compact convex hull belong to $\Gamma$ by the finite convex combination theorem. Every missing point is therefore in the relative interior of a straight face. The open face interiors are disjoint and relatively open on $\partial K$, so each connected missing arc stays in one face. No interior point of $\Omega$ can lie on a hull support line.

Make a graph on these gaps by recording two types of edges. An edge of weight one records two adjacent vertices in the two gaps for the same inscribed cyclic hull rhombus. An edge of weight zero records opposite vertices. Allow loops and multiple edges.

**Exterior obstruction.** Under strict failure this graph has a finite closed walk of odd total weight. Hence some single exterior gap has length greater than $\sqrt2$, or several exterior gaps must participate in a closed walk of incompatible contacts.

To prove it, if all closed walks had even weight, propagate bits from one base vertex per graph component. This colours even an infinite graph consistently. Use the family $H$ of §3 for the convex hull. As in §10.3 it has a member meeting $O$ on a diagonal. Every nondegenerate member has area at least two by convex support, so connectedness excludes any collapsed members. Every member must use a missing gap, an open condition. The bit in §3 is then locally constant and reverses under a cyclic shift, a contradiction. A weight-one loop requires two adjacent points of a single open segment at distance at least $\sqrt2$, giving the strict length bound.

This also gives a test without enumerating hull rhombi. Keep all potential weight-one edges having some pair of points at distance in $[\sqrt2,D/\sqrt2]$ and all potential weight-zero edges with a pair at distance at least $4/D$, where $D$ is the hull diameter. The latter follows from the diagonal area formula. If the enlarged graph admits a colouring, the original curve has the required rhombus, however deep the exterior indentations are.

<a id="s-e-17" name="s-e-17"></a>

### 11. Mixing two transverse chords

A second argument works within specified parts of the original boundary. Let a continuous family of vertical boundary chords have centers $(x(s),y(s))$ and lengths $L(s)$ for $0\le s\le1$. Assume
$$
 L(0)=L(1)=T\ge\sqrt2,\qquad L(s)>T\quad(0<s<1)
$$
and that the two end centers have distance at least $T$. Suppose for any two distinct parameters of common length $L$ the difference of center heights satisfies
$$
                       |\Delta y|\le\sqrt{L^2-4/L^2}.         \tag{8}
$$
Then there is an inscribed rhombus of area at least two using two members of this family.

On the triangle $0\le s\le t\le1$, write $P(s)=(x(s),y(s))$ and use the map
$$
       \left(L(s)-L(t),\ |P(s)-P(t)|^2-L(s)L(t)\right).
$$
If the end distance equals $T$, the corner $(0,1)$ already gives a zero. Otherwise the second coordinate there is positive, while on $s=t$ it is negative. The first coordinate is strictly negative on the open edge $s=0$ and positive on the open edge $t=1$. The boundary winds once up to sign, giving an interior zero. The two chords have equal length $L$ and center separation $L$. They are opposite sides of a rhombus with area $L|\Delta x|\ge2$ by (8), which excludes collinear degeneracy.

**Graph example.** Between graphs $f<g$ use $L=g-f$, $y=(f+g)/2$ and abscissa as parameter. Take the component of $L>\sqrt2$ containing the center abscissa of the disk, provided it ends at two genuine level points. The end abscissas differ by at least $\sqrt2$ by the disk. Condition (8) concerns only pairs of equal heights. It holds in particular if the center ordinate is a function of the height. There is no restriction on the other chambers or on the number of narrower intervening passages outside this component.

<a id="s-e-18" name="s-e-18"></a>

### 12. A construction using the transition to a neck

The next result needs only one family of chords and a sign test on the remaining boundary. Work in $x\le0$. Let $f$ be continuous there, with its zeros confined to $\Gamma$. Think of negative values as the chamber interior. At $x=0$ use $f<0$ on the open mouth and $f>0$ beyond its closed ends. For a chamber bounded by a true arc in $x<0$ and a vertical closing segment, take distance to the true arc with negative sign on the chamber side. Use the relative topology of the closed half-plane. The rest of $\Gamma$ may return to this half-plane.

Let vertical chords on $\Gamma$ have data $(x,y,L)$ as in §11, from an initial to a final triple, all $L\ge l>0$. For $-1\le t\le1$ put
$$
 X=x+L\sqrt{1-t^2/4},\quad Z=\min(X,0),\quad
 U=(Z,y+(t+1)L/2),\qquad V=(Z,y+(t-1)L/2).
$$
Assume the following tests.

- At the initial triple at least one of $f(U),f(V)$ is strictly negative for each $t$.
- At the final triple $X\ge0$ for every $t$. Whenever $X\ge0$ at any triple, at least one of $f(U),f(V)$ is strictly positive.
- At every triple $f(\min(x+\sqrt3 L/2,0),y)<0$.

Then the original curve has an inscribed rhombus of area at least $\sqrt3\,l^2/2$.

Indeed on the parameter rectangle the pair $(f(U),f(V))$ has winding of absolute value one on the boundary. The final edge runs from the second quadrant to the fourth through the union of the two positive half-planes. The other three edges return through the union of the two negative half-planes, since the first coordinate is negative at $t=-1$ and the second at $t=1$. Each route has a single continuous branch of argument in its indicated union. Their total change is a full turn up to sign.

<a id="s-e-19" name="s-e-19"></a>

### 13. The circular chamber with an arbitrary transition

At a zero in §12 we have $X<0$, so clipping has disappeared. Both new points lie on $\Gamma$. The translation from the first vertical chord to the second is
$$
          (L\sqrt{1-t^2/4},\ tL/2).
$$
It has length $L$, and the area is $L^2\sqrt{1-t^2/4}$. This proves the bound. The proof also works with a compact connected set of triples containing the two specified ends. Join them by polygonal chains in arbitrarily small neighbourhoods of the set. The strict tests persist by compactness, using the final positive test directly at the final triple. Apply the winding argument to the chains and take a limit of zeros. The limiting triple belongs to the original set and the positive test excludes $X\ge0$.

**Sector theorem.** Suppose the retained chamber lies on the left of a vertical mouth on $x=0$ containing the origin in its relative interior. The rest of its boundary lies in $x<0$ apart from the lips and belongs to $\Gamma$. Suppose the chamber contains the open circular sector of radius $R$ with half-angle $30^\circ$ about the negative horizontal axis, and its outer circular arc lies on $\Gamma$. If the mouth length is below $2R/\sqrt5$, then
$$
                    A\ge (\sqrt3-3/2) R^2.                    \tag{9}
$$
There is no symmetry, slope or convexity assumption on the two transitions from the arc to the lips.

Use the outer arc chords with $y=0$, $x=-\sqrt{R^2-L^2/4}$, and $L$ running from $l$ to $R$. Choose $l$ just below $l_*=R/\sqrt{2+\sqrt3}$. At the final triple $X\ge0$, and whenever $X\ge0$ one has $L\ge2R/\sqrt5$ by $x+L\ge0$. The two heights cannot both lie in the closed mouth. At the side tests, $x+\sqrt3 L/2$ runs on the central radius up to the open mouth. Thus the last two tests of §12 hold.

<a id="s-e-20" name="s-e-20"></a>

### 14. What a single rotating neck can and cannot do

At the initial length the nearer of $U,V$ to the horizontal axis has height in absolute value at most $l/2$. For $l<l_*$,
$$
       -X\ge \sqrt{R^2-l^2/4}-l>\sqrt3\,l/2 .
$$
Hence this nearer point lies strictly inside the angular sector. It is also inside the outer circle because $x<X<0$ and its height is at most $l/2$. The initial test holds. Letting $l$ increase to $l_*$ proves (9), since $\sqrt3\,l_*^2/2=(\sqrt3-3/2)R^2$. Compactness at positive area preserves four distinct contacts.

**The two-chamber example.** In polar coordinates about the neck center let a positive continuous radial boundary have radius four within $30^\circ$ of either horizontal direction and radius $\varepsilon$ within $30^\circ$ of either vertical direction, where $0<\varepsilon<1$. Interpolate on the four remaining angular intervals in any positive continuous way. The disk of radius one about $(-2,0)$ lies in the left sector. The centered rhombi with a long direction within $30^\circ$ of horizontal have half-diagonals $4,\varepsilon$ and area $8\varepsilon$. Their long diagonals sweep that disk, since the two extreme lines are tangent to it.

Nevertheless the left chamber alone gives a different inscribed rhombus, with area at least
$$
                  16\sqrt3-24>3.71 .
$$
For $\varepsilon<1/4$ this is larger than every area in the displayed small family. The construction uses both the circular arc and a second chord on the true boundary. No vertex lies on the closing segment. The same bound holds if the right side is replaced by any attachment preserving the left chamber and its boundary arc.

In particular a rotating family of long diagonals concentrated at one narrow neck is compatible with the local sweeps. The transition to a chamber can independently force the required large area. This example does not claim the full set of necessary conditions under strict failure.

<a id="s-e-21" name="s-e-21"></a>

### 15. Removing the circular arc

Here is a version with folds on both walls and along the route to the opening. We state the geometric hypotheses explicitly. Translate the vertical mouth to $x=T$ and use a closed chamber $K$ to the left of it. Its boundary consists of the mouth on $x=T$ and an arc on $\Gamma$ otherwise strictly to the left. Let $f$ be the signed distance to that arc on $x\le T$ as in §12. Write $K^\circ_-$ for the negative set, which includes the open mouth.

**Theorem.** Choose $s>\delta>0$, and define
$$
           W=\sqrt{4s^2-(s+\delta)^2},\qquad 2sW\ge2 .
$$
Suppose there are $x_0<x_1<T$ and $B\ge s$ with the following properties.

1. The closed band $[x_0,x_1]\times[-s,s]$ lies in $K^\circ_-$. At $x_0$ all true arc contacts have ordinates in $[-B,B]$.
2. The rectangle $[x_0+W,x_0+2B]\times[-B,B]$ lies in $K^\circ_-$ with $x_0+2B<T$.
3. The mouth has length less than $2s$, and $x_1+W\ge T$.
4. In the strip $x_0+W\le x\le T$, $|y|<\delta$, there is a simple arc in $K^\circ_-$ joining the two vertical sides. It meets each vertical side only at its corresponding end.

Then $\Gamma$ has an inscribed rhombus of area at least $2sW$. The two contacts forming its first vertical side can be required to lie over $[x_0,x_1]$. Its second side lies strictly to the left of the mouth, so none of the four contacts is artificial.

No upper bound is imposed on the heights over $(x_0,x_1]$. The walls may intersect a vertical line arbitrarily many times. The arc in condition 4 is allowed to return repeatedly in its horizontal coordinate. The shape beyond the mouth is irrelevant.

<a id="s-e-22" name="s-e-22"></a>

### 16. A connected family amid the folds

Take triples $(x,u,v)$ with $x_0\le x\le x_1$, $u,v\ge s$ and
$$
                      f(x,u)=f(x,-v)=0.
$$
A compact connected set $C$ of triples projects onto the full interval. Indeed choose $N$ larger than all vertical coordinates in absolute value. On the square $[s,N]^2$ the indicated pair of functions has degree one at zero by its opposite face signs, for each $x$. There are no zeros on the parameter boundary of this square. Each relatively open and closed part of the compact zero set has constant degree over the interval by excision and homotopy invariance. If every component missed a fiber, compactness and equality of components and quasicomponents would give a finite cover by such pieces missing fibers. Refine the cover to a disjoint partition. Every part would have degree zero, a contradiction.

For each triple put $L=u+v$. Move the whole vertical chord by $(w,z)$, where
$$
      -u-\delta\le z\le v+\delta,\qquad
      w=\sqrt{L^2-z^2},\qquad Z=\min(x+w,T).
$$
Parametrize this $z$ interval affinely by a common parameter in $[-1,1]$. Throughout the interval $w\ge W$. Indeed at its lower end $w^2=(v-\delta)(2u+v+\delta)$, and at its upper end interchange $u,v$. Both expressions are minimized at $u=v=s$ and $w^2$ is concave.

Evaluate the translated upper and lower contacts at
$$
                         U=(Z,u+z),\qquad V=(Z,-v+z).
$$
The bound on $w$ keeps $Z$ inside the strip in condition 4. At $x=x_0$ one has $L\le2B$, and the nearer ordinate to zero has absolute value at most $B$. Indeed for ordinates of opposite signs the smaller absolute value is at most $L/2$, and if of the same sign it is at most $\delta$. Condition 2 puts at least one translated point in $K^\circ_-$. At $x=x_1$ one has $Z=T$.

<a id="s-e-23" name="s-e-23"></a>

### 17. Keeping the moving ends inside the chamber

Let $P$ be the arc in condition 4. It separates the closed vertical strip, of unbounded height, into an upper and a lower part by Jordan separation. At the two vertical edges these parts are separated by the corresponding endpoint of $P$. Define $f_+$ to agree with $f$ on and above $P$, and below $P$ set
$$
                   f_+(Q)=-|f(Q)|-\operatorname{dist}(Q,P).
$$
Define $f_-$ by the reversed rule, changing $f$ only above $P$. Both are continuous since $f<0$ on $P$. The modified regions have no zeros. For evaluating nearby triples the functions can be extended by clamping the horizontal argument to the strip.

Use the pair $(f_+(U),f_-(V))$. At the lower $z$ end $U$ has height $-\delta$, below $P$, giving a negative first coordinate. The upper end gives a negative second coordinate. At the initial triple at least one coordinate stays negative by §16. Whenever $Z=T$, the ordinates of $U,V$ differ by more than the mouth length. Either $U$ is strictly above the closed mouth or $V$ is strictly below it. The corresponding coordinate is strictly positive and unmodified.

These are exactly the signs in §12. Use the chain argument of §13 for $C$, keeping its initial and final triples fixed. More explicitly, all four edges of the parameter rectangle have their required strict signs for sufficiently close chains by compactness. The chain zeros converge subsequentially to a zero over $C$. At the limit the positive test excludes $Z=T$. Neither coordinate can be in a modified region, so the zero gives actual contacts of $\Gamma$. The area is $Lw\ge2sW$.

The modification by $P$ is useful even when a horizontal segment to the mouth would leave the domain. It avoids having to select any graph inside a narrow winding passage.

<a id="s-e-24" name="s-e-24"></a>

### 18. A numerical chamber

For a concrete application use $O=(0,0)$ and
$$
 s=0.8,\qquad \delta=0.1,\qquad W=\sqrt7/2,
 \qquad x_0=-1.6,\quad B=0.9.
$$
Take a vertical mouth at any $T>1$ with length less than $1.6$, and put $x_1=T-W$. Suppose the chamber includes the unit disk, the band in condition 1, and a path as in condition 4, and its contacts at $x_0$ have absolute heights at most $0.9$. Condition 2 follows from the disk, since its test rectangle has horizontal coordinates between $-0.28$ and $0.20$ and vertical coordinates of magnitude at most $0.9$. The theorem gives
$$
                            A\ge0.8\sqrt7>2.11 .
$$
There is no upper bound on $T$. For example a long chamber can have walls at $\pm0.85$ near $x_0$, flare out to contain the disk, vary above and below the prescribed band with inward folds, and taper rapidly beyond $x_1$ to a small mouth. The central path may remain in the narrow strip while the domain beyond the mouth has arbitrary depth.

<a id="s-e-25" name="s-e-25"></a>

### 19. Following the original continuation

Return to the three straight sides of §6.2. Suppose they are on $\Gamma$, and all points
$$
                   -1<x\le b,\qquad |y|<g(x)
$$
belong to $\Omega$. The other arc of $\Gamma$ between the lips can be arbitrary, including returns to the left of $b$ outside the displayed region.

Choose $1\le a\le\sqrt3$, put $c=\sqrt{4-a^2}$ and use the rectangle $-1\le x\le b$, $-a\le t\le a$. Write
$$
 d(t)=\sqrt{4-t^2},\qquad X=x+d(t)g(x),\qquad
 U=(X,(1+t)g(x)),\quad V=(X,(t-1)g(x)).                       \tag{10}
$$
These are translations of the two true contacts $(x,\pm g(x))$ by a vector of length $2g(x)$. Their rhombus area is $2d(t)g(x)^2\ge2c$.

**Continuation theorem.** If $A<2c$, follow the original remaining arc starting at the upper lip. For its entire initial portion up to and including its first exit from the interior of the image of $U$ in (10), each point is $U$ for a unique pair $(x,t)$ and the corresponding $V$ lies strictly in $\Omega$. Such an exit must occur. Starting at the lower lip gives the reverse statement with $V$ on the arc and $U$ in $\Omega$.

Indeed $g(X)=(1+\lambda d(t))g(x)$. For the maps $U$ and $V$ respectively, the normalized ordinate is
$$
                  \frac{Y}{g(X)}=\frac{t\pm1}{1+\lambda d(t)}.
$$
Each expression is strictly increasing since its derivative has positive numerator $1+\lambda(4\pm t)/d(t)$. After recovering $t$, the abscissa recovers $x$ uniquely. These formulas give continuous inverses and identify the boundary of either image with the image of the rectangle boundary.

<a id="s-e-26" name="s-e-26"></a>

### 20. Forcing a reach or a vertical separation

At the upper lip, $t=2\lambda/\sqrt{1+\lambda^2}$ lies in $(0,1)$. The recovered $x$ is interior since at $x=-1$ one has $X\le1<b$, and at $x=b$ one has $X>b$. The other ordinate is strictly between $-g(b)$ and $g(b)$. The lower lip lies outside the upper image because $(1-a)/(1+\lambda c)>-1$. Along the indicated arc the partner $V$ cannot leave $\Omega$ without hitting $\Gamma$ and making an actual rhombus of area at least $2c$, even at the exit. This proves §19, with reflection giving the other statement.

Here is a consequence when the remaining arc lies in $X>b$ except at the lips. Write $H=g(b)$. Choose **any** $b<D\le b+cH$ and suppose
$$
       |Y|<\frac{(1+a)g(X)}{1+\lambda c}
       \quad\text{for }(X,Y)\in\overline\Omega,\quad b<X\le D.          \tag{11}
$$
Then either $A\ge 2c$, or on **every** vertical section $b<X\le D$ the domain closure contains a pair of points of vertical separation at least
$$
                              \frac{2g(X)}{1+2\lambda}.        \tag{12}
$$
One point can be required on the upper continuation in §19 and the other in the open domain. Independently the lower continuation has the same property.

Indeed the exit through $x=-1$ has $X\le1$ and is impossible. An exit through $x=b$ has $X\ge b+cH$. At $t=\pm a$ one of the two ordinates has magnitude exactly the bound in (11). Thus the contacts must run at least to $X=D$. At each intermediate abscissa their separation is $2g(x)=2g(X)/(1+\lambda d(t))$, proving (12). No monotonicity of the actual arc is required.

**Example.** Let $a=1$. If the portion $b<X\le D\le b+\sqrt3 H$ stays in $|Y|<2$ and just one such vertical section has diameter at most one, then $A\ge2\sqrt3$. Indeed $g(b)>1+\lambda\sqrt3$ and (12) exceeds one. The remainder beyond that section can be arbitrarily extensive, subject to the stated conditions in the tested portion. Taking $a=\sqrt3$ instead gives an area threshold of two and allows a greater vertical extent in (11).

<a id="s-e-27" name="s-e-27"></a>

### 21. Connected pairs with both endpoints inside

There is a further conclusion under the hypotheses of §20 with the remaining arc strictly to the right between the lips. Suppose $A<2c$. Without assuming (11), there is a compact connected family in (10) starting at $x=-1$ and reaching $x=b$ or $|t|=a$, with **both** points $U,V$ in $\Omega$ and at equal positive distances from $\Gamma$. Under (11) it crosses every section $b<X\le D$ and realizes (12) by two interior points.

Take the signed distance $f$ to $\Gamma$, negative inside. The zero set of $f(U)-f(V)$ where both values are negative is compact, since equality at zero is forbidden. At $x=-1$ one has $0\le X\le1$. At least one height has magnitude at most one, strictly inside. At $t=-a$ the lower point has height at most $-2$ and is exterior, and at $t=a$ the upper point is exterior since $g(X)<2$. The scalar difference goes from negative to positive. Thus this compact set carries degree one on the initial edge.

If no component joined that edge to the other three, separate the two portions of the compact set by a relatively open and closed partition. The part containing all initial zeros would avoid both $t$ edges and miss the final fiber. Its degree over $x$ would be constant by isolation and excision, contradicting the initial degree. This gives the family.

An exit at $|t|=a$ has an ordinate of magnitude $(1+a)g(x)\ge2$, impossible at $X\le b$ in the stipulated domain. The same exit calculation as in §20 now proves the last assertion.

Thus a long continuation through a thin opening cannot always be justified by allowing the translated contacts to disappear into the interior. Even when both endpoints move inside, the separation estimate persists along a connected set. This argument concerns the two endpoints. It makes no assertion that their joining segment is inside the domain.

<a id="s-e-28" name="s-e-28"></a>

### 22. The remaining obstruction

A counterexample would have to defeat the angular tests on every radius in §5 and meet the exterior obstruction of §10.4. After closing any of the short cuts in §9 it must also satisfy the alternative in §7. The area interval there can still be carried by configurations using the closing arc. The present arguments do not force those contacts back onto the true boundary. Alternatively the retained chamber may still contain a deep indentation, and there is no proved monotone quantity ensuring that repeated cutting eliminates them. Sections 11–17 give ways around these difficulties when the actual contacts and the intervening region permit the requisite translations. An arbitrary Jordan chamber need not supply the band or the strip path used there.

The example of §6.2 shows why simply enlarging the angular aperture in a proof on the circular truncation is insufficient. Sections 19–21 instead use the original continuation to detect an obstruction beyond the truncation. There is no argument here that every narrow neck supplies the initial chords for those sections, or that the two partner contacts have to reach the true boundary simultaneously when the continuation has a large vertical extent.

*Relation to the earlier work.* The square parity and winding argument is included from the preceding sweep note to make the chamber results self-contained. The treatment of genuine gaps follows the crosscut method of the supplied Planar Peg Notes and Rhombus Corner. No spectral selector is assumed. The circle gives equality because its inscribed parallelograms are rectangles and its inscribed rhombi are squares.

[Return to contents](#contents) · [Next chapter](#ch-f)

---

<a id="ch-f" name="ch-f"></a>

## F. Controlling the short diagonal

<details>
<summary>Sections in chapter F</summary>

- [1. Measuring access to a far vertex](#s-f-01)
- [2. The rhombi used in the estimates](#s-f-02)
- [3. A lower bound on the short diagonal](#s-f-03)
- [4. What the two estimates say about an actual gap](#s-f-04)
- [5. Moving the diagonal off the center](#s-f-05)
- [6. A far vertex and an obstructed approach](#s-f-06)
- [7. A quantitative theorem for paths in half-planes](#s-f-07)
- [8. Rotating the line through the far vertex](#s-f-08)
- [9. The angle inequality and its minimum](#s-f-09)
- [10. Consequences of the angle inequality](#s-f-10)
- [11. Pairing the interior and exterior cuts](#s-f-11)
- [12. Reversing a chord at a prescribed area](#s-f-12)
- [13. A connected obstruction in the exterior](#s-f-13)
- [14. Why the exterior obstruction covers a half-turn](#s-f-14)
  - [14.1. Testing the radius to the farther endpoint](#s-f-15)
  - [14.2. Prescribing the radius difference](#s-f-16)
  - [14.3. A degree with the height free](#s-f-17)
  - [14.4. The two orientations of a centered chord](#s-f-18)
  - [14.5. An explicit lower bound on the other half-diagonal](#s-f-19)
  - [14.6. The third contact stays far out](#s-f-20)
- [15. Proof of the incidence lemma](#s-f-21)
- [16. Passing to four contacts and varying the diagonal](#s-f-22)
- [17. Compactness, transversality and the cut](#s-f-23)
  - [17.1. How the width is lost on a single family](#s-f-24)
- [18. Genuine gaps and the open problem](#s-f-25)

</details>

*Transverse width, access from the inball, and a test on boundary chords*

Let $\Gamma$ be a Jordan curve with bounded domain $\Omega$ containing the open unit disk $D$ about $O=0$. Write $A$ for the largest area of an inscribed rhombus, taking zero for an empty set. A positive supremum is attained by compactness. Only the vertices have to lie on the curve. If the inball radius is $r$, divide coordinates by $r$ throughout and multiply the resulting areas by $r^2$.

Write the long and short diagonals as $2h,2q$. The target is $hq\ge1$. The following results address the possibility that $q$ decreases as $h$ grows.

1. **A direct estimate.** Under $A<2$, an actual inscribed rhombus with the long diagonal through $O$ satisfies
$$
 q\ \ge\ \frac{h-P\Delta}{\sqrt{P^2-1}},\qquad
 P\le 2h-1.
$$
Here $P$ is the radius of its far vertex $p$. The number $\Delta$ measures the smaller of two drops required to approach $p$ along the two tangents from $p$ to the unit disk. If $h$ grows unboundedly along the forced examples, the lower limit of each drop is at least $1/2$. Sections 1–4 give the definition and proof.
2. **A stronger obstruction on one tangent.** Failure forces a vertex of radius greater than $2.700$ where one tangent requires a drop greater than $0.516$. This holds for each choice of orientation, possibly at different vertices. Another test requires a drop greater than $0.384$ at radius greater than $2.9294$. All these tests permit paths that turn back.
3. **A test independent of paths.** Failure forces a connected family of pairs of boundary points whose radii differ by more than $\sqrt2$. This same family covers an entire half-turn of directed angular separations, with two prescribed perpendicular test points in the exterior at equal distance from the boundary. Sections 14.2–14.6 force genuine three-contact configurations with $hq\ge1$ for an entire rectangle of prescribed angles and radial differences.

The arguments give sharp sufficient conditions, including one using a disk of star centers of radius $0.205$. The unrestricted inequality remains open.

<a id="s-f-01" name="s-f-01"></a>

### 1. Measuring access to a far vertex

For a unit vector $N$ and a boundary point $p$, define
$$
 B_N(p)=\sup_\gamma\min_{z\in\gamma} N\cdot z .
$$
The paths $\gamma$ start at some point of the open disk $D$ and end at $p$, staying in $\Omega$ until the last point. The supremum allows approaching a limiting level. Equivalently one can use paths in $\overline\Omega$ with the same start and end. In a homeomorphism of the closed disk onto the closed Jordan region, push a path slightly inside and connect its displaced endpoint to the old one by a short radial piece in disk coordinates. Uniform continuity gives the equivalence.

Put $P=|p|>1$. For $0\le\kappa\le1$ let $N_\kappa^\pm(p)$ be the two unit normals satisfying $N\cdot p=\kappa$, labelled by the sign of $\det(N,p)$. At $\kappa=1$ the lines $N\cdot z=1$ are the two tangents to the inball through $p$. Put
$$
 D_\pm(p)=1-B_{N_1^\pm(p)}(p),\qquad \Delta(p)=\min(D_+(p),D_-(p)).
$$
For example $D_+(p)\le 1/2$ means that for every $\epsilon>0$ there is an approach above level $1/2-\epsilon$ in that projection. The drop measures the most that must be lost from level one. Neither path length nor the number of turns enters.

**Cut estimate.** Suppose a closed straight crosscut $J$ with open interior in $\Omega$ separates $p$ from $O$. This means $p$ lies on the open boundary arc on the far side. If
$$
 M=\max_{z\in J}N\cdot z < \min(1,\operatorname{dist}(O,J)),
 \qquad\text{then}\qquad B_N(p)\le M.                         \tag{1}
$$
Indeed a start in $D$ above $M$ can be connected inside that cap to $O$ if $M<0$, or to $(M+\epsilon)N$ for small $\epsilon>0$ otherwise. The latter point connects to $O$ without meeting $J$ by the distance bound. Thus the start is on the $O$ side. A path staying above $M$ cannot reach $p$. This also handles cuts that enter the inball.

<a id="s-f-02" name="s-f-02"></a>

### 2. The rhombi used in the estimates

Let $J_0$ denote counterclockwise rotation by $\pi/2$. Use the coordinates
$$
 a=m-he,\quad b=m-qJ_0 e,\quad p=m+he,\quad c=m+qJ_0 e,
 \qquad O=m-xe+yJ_0e .
$$
The vector $e$ is a unit vector. The side length $L$ and the angle $\beta$ at $a$ satisfy
$$
 L^2=h^2+q^2,\quad \beta=2\arctan(q/h),\quad S=2hq=L^2\sin\beta .
$$

**Incidence lemma.** Under $A<2$ each of the following prescriptions is realized by a genuine inscribed rhombus with $h>q>0$, $x>0$, and an interior crosscut $J\subset[b,c]$ separating $p$ from $O$.

- For every $-1\le s\le1$, one can prescribe $y=sq$, with $x<h$. A single compact connected family covers the entire $s$ interval.
- For every $0\le\delta\le\pi/2$ one can prescribe, in a positively rotated frame,
$$
                   a=(-u,0),\qquad b=(v\cos\delta,v\sin\delta),
                   \qquad u,v\ge1.                             \tag{2}
$$
Again a single compact connected family covers the interval. Reflection gives the other orientation.

One can also use the two prescriptions in succession, connecting $y=0$ to $O\in(a,b)$ by $y=-s(1-x/h)q$, $0\le s\le1$, and then using (2).

The earlier interior and sweep notes give the underlying incidence arguments. Sections 15–18 give a direct degree proof starting with $y=0$. Section 17.1 shows how the product can be lost before a fourth hit. The estimates below use actual four-contact configurations and genuine subsegments of their short diagonals. They do not require a continuous choice of the subsegment.

<a id="s-f-03" name="s-f-03"></a>

### 3. A lower bound on the short diagonal

Apply the first prescription with $y=0$. Write $P=h+x$. The three nearest distance tests give
$$
 h-x\ge1,\qquad x\ge\sqrt{1-q^2},\qquad hq<1 .
$$
In particular $q<\xi$, where $\xi=0.543689\ldots$ is the positive root of $\xi^3+\xi^2+\xi=1$. Indeed $q(1+\sqrt{1-q^2})<1$ and squaring gives the assertion. Therefore
$$
 h>1/\xi,\qquad P>P_0=1+2\sqrt{1-\xi^2}=2.678573\ldots .
$$

In coordinates centered at $O$ with $e$ horizontal, the short chord has abscissa $x$ and ordinates $[-q,q]$. The tangent normals have horizontal component $1/P$ and vertical components $\pm\sqrt{1-P^{-2}}$. The maximum projection on the chord for either normal is
$$
 M_0=1-\frac{h}{P}+q\sqrt{1-P^{-2}}.
$$
We verify $M_0<x$ before applying (1). Since $h\ge(P+1)/2$ and $q<1/h$,
$$
 1-M_0>g(P),\qquad
 g(P)=\frac{P+1}{2P}-\frac{2}{P}\sqrt{\frac{P-1}{P+1}} .        \tag{3}
$$
This function increases for $P\ge P_0$. Its derivative times $P^2$ is $2\sqrt{(P-1)/(P+1)}(1-P/(P^2-1))-1/2>0$ there. We have $g(P_0)>0.182$ and $x>0.839$, so $M_0<0.818<x$.

Consequently (1) gives $D_\pm(p)\ge1-M_0$ for both signs. In particular
$$
 \boxed{\displaystyle q\ge\frac{h-P\Delta(p)}{\sqrt{P^2-1}}.}    \tag{4}
$$
The same vertex must have $\Delta(p)>g(P)$. If every $p$ of radius $P>P_0$ admits even one tangent approach with drop at most $g(P)$, the sharp conjecture holds.

<a id="s-f-04" name="s-f-04"></a>

### 4. What the two estimates say about an actual gap

Write the endpoints of any separating gap $J$ on this chord as $(x,z_1),(x,z_2)$ with $z_1<z_2$. The two estimates (1) can be applied to the gap itself, since its maximum projections are no larger than $M_0$. Adding gives
$$
                 |J|\ge\frac{2h-P(D_+(p)+D_-(p))}{\sqrt{P^2-1}}.       \tag{5}
$$
In particular several tiny gaps cannot collectively stand in for a single gap of the necessary width when the right side is positive. Every separating gap obeys the same bound.

If $\Delta(p)\le d<1/2$, (4) and $P\le2h-1$ imply
$$
 q>\frac12-d+\frac1{4h-2},\qquad
 hq>h(1/2-d)+\frac{h}{4h-2}.                                  \tag{6}
$$
Here we used $h-Pd>0$. Thus the product grows at least linearly with $h$ for a fixed margin below a half-unit of drop. Conversely, (3) gives the necessary asymptotic inequality $\Delta(p)>1/2-3/(2P)+O(P^{-2})$.

**Example.** If $h=4$ and one tangent approach has drop at most $1/4$, then $P\le7$ and (4) gives $q\ge(4-7/4)/\sqrt{48}>0.324$. In particular $hq>1.29$, impossible in a counterexample. The crude estimate $q>0$ would not see this obstruction.

The estimate applies to the rhombus with $O$ on its long diagonal obtained in §2. It does not assert that every inscribed rhombus has this property. A very thin rhombus may occur in a domain where another rhombus attains area two.

<a id="s-f-05" name="s-f-05"></a>

### 5. Moving the diagonal off the center

There is a tradeoff. Moving the long diagonal away from $O$ gives more control in one transverse direction. Use the first prescription in §2 with $0\le s\le1$. Then
$$
 x\ge X_s(q)=\sqrt{1-(1-s)^2q^2},\qquad
 h\ge H_s(q)=X_s(q)+\sqrt{1-s^2q^2}.
$$
The two inequalities follow by testing the distances to $c$ and $a$. By concavity in $s$, $H_s(q)\ge1+\sqrt{1-q^2}$, so $q<\xi$. Since $P^2-|a|^2=4hx$,
$$
           qH_s(q)<1,\qquad P^2\ge1+4X_s(q)H_s(q).              \tag{7}
$$
The first left side increases with $q$ on $[0,\xi]$, as each term $q\sqrt{1-j^2q^2}$ does for $0\le j\le1$. The right side of the second inequality decreases.

Take $s=18/25$. Substitution gives $0.522 H_s(0.522)>1.00012$, hence $q<0.522$. The second inequality gives
$$
                  P>2.9294,qquad h>1.9159 .
$$
In particular if $\Gamma$ is contained in the closed disk of radius $2.9294$ about $O$, the sharp bound holds, with no regularity or convexity restriction.

For the same configuration take the tangent normal $N$ with positive component $n_y$ along $J_0e$. In the moving frame $p-O=(h+x,-sq)$ and $h+x>1$, so this is the normal with $\det(N,p)<0$. Its maximum on $[b,c]$ occurs at $c$. Write $w=N\cdot(p-c)$. Using $N\cdot p=1$ gives
$$
  w=\frac{h}{h+x}(1+s q n_y)-q n_y
     \ge\frac{1+s q}{2-q\sqrt{1-s^2q^2}}-q .                  \tag{8}
$$
Indeed the coefficient of $n_y$ is negative, $h-x\ge\sqrt{1-s^2q^2}$ and $1/h>q$.

<a id="s-f-06" name="s-f-06"></a>

### 6. A far vertex and an obstructed approach

For $s=18/25$ and $q<0.522$, the square root in (8) exceeds $0.926$. Thus
$$
           w\ge \frac{1+0.72q}{2-0.926q}-q>0.384 .
$$
The last inequality follows by multiplying out. The quadratic $0.926 q^2+(-1.28+0.384\cdot0.926)q+0.232$ has negative discriminant and positive leading coefficient. Since the short chord has distance at least $x>0.98$ from $O$, (1) applies with maximum at most $1-w$.

**Far-vertex theorem.** If $A<2$, there is a vertex $p$ of an inscribed rhombus with $|p|>2.9294$ and $D_-(p)>0.384$. The same conclusion holds for $D_+$, possibly at a different vertex. Equivalently, it suffices for the sharp bound to control just one fixed choice of sign on all vertices this far out. The assertion also holds with all boundary points in place of vertices.

The constants are rounded down. The obstruction comes from simultaneous conditions on one rhombus. Bounding the radial extent of one configuration and the transverse extent of an unrelated one would not give the theorem.

**An inversion of the estimate.** Before using $hq<1$ in (8), the calculation yields
$$
        q\ge \frac{h-(h+x)D_-(p)}{x+(1-s)h}                    \tag{9}
$$
whenever the chord projection test in (1) is valid and $n_y>0$. Indeed $D_-(p)\ge h/(h+x)-(1-sh/(h+x))q$. Formula (9) gives an individual width test on an off-center member of the family. The sign reverses for the reflected construction.

The next estimate improves the required drop using a different parameter on the rhombus family.

<a id="s-f-07" name="s-f-07"></a>

### 7. A quantitative theorem for paths in half-planes

Choose
$$
 \pi/4\le\delta\le\pi/2,\quad t=\delta/2,\quad
 0\le k\le 1/2,\quad 0\le w\le0.52,\quad \kappa=k+w\le1 .
$$
Set
$$
 \begin{aligned}
 P_\delta&=\sqrt{5+4\cos\delta},\\
 F(\delta,k,w)&=4\cos^2t\,
      \sin\left(t+\arcsin k-\arcsin\frac{w}{2\cos t}\right).
 \end{aligned}                                                 \tag{10}
$$

**Theorem.** Fix either sign. If every $p\in\Gamma$ of radius $P\ge P_\delta$ satisfies
$$
                     B_{N_\kappa^\pm(p)}(p)\ge k ,
$$
then $A\ge\min(2,F(\delta,k,w))$. More precisely, under $A<2$ use the rhombus (2) for the positive sign and its reflected version for the negative sign. Then
$$
       \boxed{\displaystyle
       B_{N_\kappa^\pm(p)}(p)\ge k
              \quad\Longrightarrow\quad q\ge\frac{F(\delta,k,w)}{2h}.} \tag{11}
$$
For fixed $\delta$, the point $p$ and the rhombus used in (11) work simultaneously for all the allowed $k,w$. No path has to depend continuously on $p$.

For instance, $F(55^\circ,0.484,0.516)>2.003$ and $P_{55^\circ}>2.700$. Therefore strict failure forces a point beyond radius $2.700$ with a drop greater than $0.516$ on the specified tangent. The stronger numerical drop $0.5168$ is permitted as well, since $F(55^\circ,0.4832,0.5168)>2.00004$.

The proof keeps track of the shift of a line through $p$ as its normal rotates. The short chord must remain below the entire line of access. Its two endpoints encode both the side length and the angle of the rhombus.

<a id="s-f-08" name="s-f-08"></a>

### 8. Rotating the line through the far vertex

Write $C=\cos\delta$, $s_0=\sin\delta$, and use (2). Write $T=(p-b)/L$, $n=-J_0 T$. Let $\omega$ be the angle from $b-a$ to the ray $Ob$. Then
$$
 L^2=u^2+v^2+2uvC,\quad
 \sin\omega=\frac{u s_0}{L},\qquad \cos\omega=\frac{v+u C}{L}.
$$
We have $0<\beta<2\omega$. If $2\omega\ge\pi/2$ this is immediate. Otherwise
$$
 L^2\sin(2\omega)=2u s_0(v+u C)\ge2s_0(1+C)\ge2>S .
$$
The last trigonometric inequality follows by minimizing on $[\pi/4,\pi/2]$, where the only interior critical point is a maximum. Thus
$$
 P^2=L^2+v^2+2Lv\cos(\beta-\omega)
       \ge u^2+4v^2+4uvC\ge P_\delta^2 .
$$
Also $x=v\cos(\beta/2-\omega)\ge v(v+uC)/L\ge1/L$. If $L<2$ then $x>1/2$. If $L\ge2$, then $q^2=(L^2-\sqrt{L^4-S^2})/2<2-\sqrt3$, so the distance from $O$ to $[b,c]$ exceeds $1/2$ by the unit distance tests at $b,c$. In both cases (1) applies whenever the maximum projection is below $k$.

For $N(\alpha)=n\cos\alpha+T\sin\alpha$,
$$
 \begin{aligned}
 N(\alpha)\cdot p &=v\sin(\beta-\omega+\alpha)+L\sin\alpha,\\
 N(\alpha)\cdot(p-b)&=L\sin\alpha,\\
 N(\alpha)\cdot(p-c)&=L\sin(\beta+\alpha).
 \end{aligned}                                                  \tag{12}
$$
For $0\le\alpha\le\pi/2-\beta/2$ the last line is at least the preceding one, and at the right endpoint $N=e$.

<a id="s-f-09" name="s-f-09"></a>

### 9. The angle inequality and its minimum

Put $\alpha_w=\arcsin(w/L)<\pi/2-\beta/2$. If
$$
                 \beta<\omega+\arcsin(k/v)-\alpha_w,           \tag{13}
$$
then (12) gives $N(\alpha_w)\cdot p<k+w$. The argument of the sine in its first line is above $-\pi/2$ and below $\arcsin(k/v)$. At the other end $e\cdot p=h+x>1$. At the upward crossing of level $\kappa$ we have $\det(N,p)>0$, since this determinant is the derivative of $N(\alpha)\cdot p$ and $|p|>1$. Both short vertices now have projection strictly below $\kappa-w=k$. This would contradict the access assumption by (1). We conclude that $\beta\ge\omega+\arcsin(k/v)-\alpha_w$.

The right side is positive because $u s_0>w$. It is at most $\beta<\pi/2$ in this case. Consequently
$$
 S\ge L^2\sin\big(\omega+\arcsin(k/v)-\arcsin(w/L)\big).        \tag{14}
$$
For fixed $v$, decreasing $u$ to one decreases $L$ and $\omega$, so it cannot increase the right side. To minimize over $v$ with $u=1$, set $D_0=\sqrt{L^2-w^2}$ and $B_0=\sqrt{1-k^2/v^2}$. The expression in (14) is
$$
 B_0\{s_0D_0-w(v+C)\}
        +k\{(1+C/v)D_0+s_0 w/v\}.                             \tag{15}
$$
It increases for $v\ge1$. Here are details of the estimate. The first brace is positive since $D_0>v+C$ and $s_0>w$. Its derivative is at least
$$
      s_0\cos t-w>0.65-0.52=0.13,
$$
using $(v+C)/D_0\ge(v+C)/L\ge\cos t$ and the minimum of $2\sin t\cos^2t$ for $\pi/8\le t\le\pi/4$. The factor $B_0$ is nondecreasing and is at least $\sqrt3/2$.

<a id="s-f-10" name="s-f-10"></a>

### 10. Consequences of the angle inequality

The derivative of the second brace in (15) equals
$$
 \frac{v^3+C v^2-C^2 v-C+Cw^2}{v^2 D_0}-\frac{s_0 w}{v^2}
 \ \ge\ \frac{1-C^2}{2\cos t}-s_0 w
 = s_0(\sin t-w)>-0.138 .
$$
Indeed $D_0\le2v\cos t$ and the numerator of the first fraction is at least $(1-C^2)v^3$. Combining the estimates and $k\le1/2$ proves strict increase. At $u=v=1$ we have $L=2\cos t$ and $\omega=t$. This proves (10)–(11).

**A central disk of star centers.** If every point of the open radius-$0.205$ disk can be joined to every boundary point by a straight segment in the closed region, take $\delta=60^\circ$, $k=0.205$, $w=0$. The path from $kN$ to $p$ has constant projection $k$ by taking a limit from smaller radii. In fact only the specified side of each eligible vertex is needed. The lower bound follows from
$$
    3\sin(\pi/6+\arcsin 0.205)>2 .
$$
Equivalently the sufficient radius here is $\sin(\arcsin(2/3)-\pi/6)$. The path formulation permits curved approaches even when no such disk of star centers exists.

**Visibility from the center.** For $k=w=0$, optimize $4\cos^2t\sin t$ at $\sin t=1/\sqrt3$. This gives $A\ge 8/(3\sqrt3)$ whenever all the indicated points can be approached without a negative projection. In particular it gives this lower bound under star-shapedness about $O$ alone. It does not give two under that hypothesis alone.

**Checking the decimal constants.** The sine in (10) may be evaluated as
$$
 (\sin t\sqrt{1-k^2}+k\cos t)\sqrt{1-z^2}
 -(\cos t\sqrt{1-k^2}-k\sin t)z,\qquad z=w/(2\cos t).
$$
At $t=27.5^\circ$ use $0.46174861<\sin t<0.46174862$ and $0.88701083<\cos t<0.88701084$, from the alternating Taylor series through degree eleven with the next term bound. These bounds suffice for the rounded inequalities in §7.

<a id="s-f-11" name="s-f-11"></a>

### 11. Pairing the interior and exterior cuts

The estimates give paired cuts. Take the case $\kappa=1$ from §7 under strict failure, with $F\ge2$. In this case (13) holds. Indeed, otherwise the minimization in §§9–10 would give $S\ge F$. Take the resulting tangent normal $N$ and a separating interior gap $J$ in $[b,c]$. We have
$$
                 N\cdot p=1,\qquad \max_J N\cdot z<1-w .
$$
The tangent point $X=N$ belongs to the closure of the chamber on the $O$ side of $J$. To see this, move toward it on the radius from $O$. The initial portion to a level just above $1-w$ misses the cut by the distance test in §8, and the remaining portion misses it by projection. The point $p$ belongs to the other chamber.

The whole tangent segment $[X,p]$ misses $J$. The two closed chamber traces on this segment are disjoint compact sets containing its two ends respectively. There must be a complementary open interval with endpoints on different traces. For instance stop at the first point of the second trace and go back to the last point of the first. The interval lies in the exterior of $\overline\Omega$, since the two chamber closures cover $\overline\Omega$. Its endpoints lie on $\Gamma$. This is a genuine exterior crosscut, even for infinitely many line intersections.

The endpoints of the exterior gap alternate along $\Gamma$ with the endpoints of $J$. Each of the two boundary arcs between the exterior endpoints therefore reaches below level $1-w$. In particular the bounded exterior piece has depth greater than $w$ perpendicular to its line. At $\delta=55^\circ$ one can take $w=0.5168$.

The same proof works on both tangents in §3 with $w=g(P)$. This gives **two distinct exterior gaps alternating with the same interior cut**, one on each tangent. Their open segments are disjoint because the tangents meet only at $p$. No assertion of disjointness of the two bounded exterior regions is needed.

<a id="s-f-12" name="s-f-12"></a>

### 12. Reversing a chord at a prescribed area

Here is a separate test, using arbitrary boundary chords. It can be applied without first finding the special rhombi of §2.

For $a,p\in\Gamma$ distinct, write $m=(a+p)/2$, $h=|p-a|/2$, $e=(p-a)/(2h)$. In §§12–14 the first half-diagonal $h$ need not be the longer one. Choose $\lambda>0$. Assign a continuous trial length $Q\ge\lambda/h$ to each chord in a family, invariant under exchange of the endpoints. Consider
$$
 z_\pm(q)=m\pm q J_0e,\qquad
 Z(q)=f(z_+(q))+i f(z_-(q)),
$$
where $f$ is the signed distance to $\Gamma$, negative inside. A zero at $q\ge Q$ gives a true rhombus with $hq\ge\lambda$.

**Reversal test.** Suppose a connected family of ordered chords contains a chord and its reverse, and at every chord at least one of $z_\pm(Q)$ belongs to $\overline\Omega$. Then $A\ge2\lambda$.

Suppose otherwise. The path $Z(q)$ never vanishes for $q\ge Q$. Start with its argument in the first quadrant for $q$ large and lift the argument continuously as $q$ decreases to $Q$. Subtract $\pi/4$ at the finish and call the result $\Psi(a,p)$. It depends continuously on the data by path lifting, using an initial value $q=Q+M$ with $M$ larger than twice the radius of the entire region about $O$. Exchange of endpoints interchanges the coordinates of $Z$ and negates $\Psi$. Connectedness gives a zero of $\Psi$. At that chord the two signed distances at $Q$ are equal and strictly positive, a contradiction.

In particular a rotating family only needs one of its two trial points to stay inside the closed region at each instant. The choice of which point is inside can change. With $Q=\lambda/h$ this is a direct product test. For a unit circle, take diameters and $\lambda=1$. Both trial points are on the circle and the resulting squares attain equality.

<a id="s-f-13" name="s-f-13"></a>

### 13. A connected obstruction in the exterior

Assume $A<2$ and choose $A/2<\lambda<1$. Let $\varphi$ denote the increase of a lifted polar argument on the positive boundary arc from $a$ to $p$. In particular it can be outside $[0,2\pi]$. Write $r=|p|$, $s=|a|$ for this section, and
$$
       x=|m\cdot e|,\qquad y=|m\cdot J_0e|,\qquad
       Q=\max(\lambda/h,y).
$$
**Theorem.** A compact connected set of ordered pairs covers every $\varphi\in[\pi/2,3\pi/2]$ and satisfies throughout
$$
 r-s>\sqrt2,\qquad \Psi(a,p)=0 .
$$
In particular the two trial points are exterior and have equal clearance from $\Gamma$. All the assertions concern a single connected set of pairs.

Here is the metric estimate. Put $d=r-s\ge0$, $b_0=r+s$, $z=|\sin\varphi|$, $l=2h$. Then
$$
 x=\frac{d b_0}{2l},\quad y=\frac{rsz}{l},\qquad
 l^2=b_0^2\sin^2(\varphi/2)+d^2\cos^2(\varphi/2).
$$
The nearer trial radius squared is $x^2+(\lambda/h-y)_+^2$, where $u_+=\max(u,0)$. For $0\le d\le\sqrt2$ this is at most one. Indeed $s\ge1$ and $\lambda<1$ reduce the claim to
$$
 \frac{d^2}{4}+\left(\frac{(2-(1+d)z)_+}{2+d}\right)^2
               \le\frac{1+\sqrt{1-z^2}}2 .                    \tag{16}
$$
For each $d$ the left side is convex in $z$ and the right side concave. At $z=0,1$ the left side is convex in $d$, since the fraction equals $((2+z)/(2+d)-z)_+$. Checking the four corners proves (16). Thus $\Psi=0$ is impossible for $|r-s|\le\sqrt2$.

<a id="s-f-14" name="s-f-14"></a>

### 14. Why the exterior obstruction covers a half-turn

Use a positive parametrization $\gamma$ on $\mathbb R/\mathbb Z$. Parametrize ordered pairs by $(u,v)$ with endpoints $\gamma(u),\gamma(u+v)$, $0\le v\le1$. The free involution $(u,v)\mapsto(u+v,1-v)$ swaps them. The map
$$
                    (\varphi-\pi,\Psi)
$$
is odd under this involution. For this initial count one can multiply the second coordinate by a symmetric cutoff equal to one near $\varphi=\pi$ and supported in the open half-turn of §13, extending by zero. The first coordinate is nonzero on the two ends.

The zero count modulo two on the quotient is one. Homotope linearly to $(2\pi v-\pi,\cos(2\pi u)-\cos(2\pi(u+v)))$. The end signs in the first coordinate persist. The model has a single regular orbit. For continuous data this parity is defined by a small regular perturbation in paired charts, with independence given by the compact zero cobordism of a perturbed homotopy. Each orbit of the original zero set has a unique representative with $r>s$ by (16). The quotient degree is therefore the ordinary mod-two degree isolated on $r>s$, since the two copies are separated.

Now impose $(\varphi-\theta,\Psi)=0$ on $r>s$ for $\pi/2\le\theta\le3\pi/2$, using the uncut argument lift. The equations are defined on an open neighborhood of these levels. Solutions cannot reach either end of the pair annulus or $r=s$. Compactness and homotopy invariance preserve degree one. The connected-set argument of §17 completes the proof.

<a id="s-f-15" name="s-f-15"></a>

#### 14.1. Testing the radius to the farther endpoint

For $0\le j\le1$ replace the trial rule by
$$
               Q_j=\max\left(\lambda/h,(1-j)y+j\frac{hy}{h+x}\right).
$$
The test on $r=s$ is unchanged. The same degree argument over the rectangle of $(\theta,j)$ gives one connected set covering the rectangle. For $j=0$ the stronger bound of §13 applies to every solution on that face. For all $j$ one has $r-s>1$.

Indeed assume $r>s$. The perpendicular bisector meets $[O,p]$ at $Y=x p/(h+x)$, whose distance to $m$ is $hy/(h+x)$. If $Q_j\ge y$, use (16), since the nearer radius is then $x$ or $\sqrt{x^2+(\lambda/h-y)^2}$ with $\lambda/h\ge y$. If $Q_j<y$, the nearer test point is at most as far from $O$ as $Y$. But
$$
                     |Y|=\frac{r^2-s^2}{2(r-s\cos\varphi)}
                          \le r-s .
$$
Exteriority proves the claim.

At $j=1$ there are two possibilities. The radial point $Y$ itself is exterior, or $h^2y/(h+x)<\lambda$ and the trial length is $\lambda/h$. Thus the argument can detect a genuine interruption of the radius, even if a path from $O$ to $p$ still exists elsewhere.

For example take $\varphi=\pi/2$. If $[O,p]$ lies in $\overline\Omega$, one must have
$$
             \frac{s(r^2+s^2)}{4r}<\lambda<1 .
$$
In this case $1+\sqrt2<r<2+\sqrt3$ and $s<\sqrt2$. The first inequality follows from $|Y|>1$ if $Q_j<y$. In the other case use (16) and $s\ge1$. The two upper bounds follow by $s\ge1$ and $r^2+s^2\ge2rs$. Thus even a very remote continuation cannot supply this particular right-angle obstruction by a radially accessible point of arbitrarily large radius.

<a id="s-f-16" name="s-f-16"></a>

#### 14.2. Prescribing the radius difference

The preceding obstruction can be moved all the way to actual contacts. The angular parameter $\theta$ below is the lifted polar increment from $a$ to $p$. We continue to use $r=|p|$, $s=|a|$ and $h=|p-a|/2$. Write
$$
           Z(q)=f(z_+(q))+i f(z_-(q)),\qquad
           \Psi_q=\arg Z(q)-\pi/4
$$
with the argument lifted from infinity as in §12.

**Three-contact theorem.** Under strict failure the following assertions hold.

1. For either fixed choice of which $z_\pm$ is to lie on $\Gamma$, a single compact connected family covers the full rectangle
$$
           \pi/2\le\theta\le3\pi/2,\qquad -\sqrt2\le d\le\sqrt2 .
$$
Every member has $a,p$ on $\Gamma$, $r-s=d$, $q\ge\max(1/h,y)$, the chosen perpendicular vertex on $\Gamma$ and the other strictly exterior. Thus $hq\ge1$ throughout. Here $y=|m\cdot J_0e|$.
2. On the half $\pi\le\theta\le3\pi/2$ one can prescribe in addition any $\eta\in[\pi/4,3\pi/4]$ and obtain a compact connected family covering this whole box with $\Psi_q=\eta$. At $\eta=\pi/4$ the point $z_+$ is on $\Gamma$ and $z_-$ is exterior. At $\eta=3\pi/4$ the point $z_-$ is on $\Gamma$ and $z_+$ is interior. Between these ends $z_+$ is interior and $z_-$ exterior. For $\pi/2\le\theta\le\pi$ use the negative of this argument interval and interchange the two points.
3. At $\theta=\pi$ either of the two argument intervals can be used for all $|d|\le 2\sqrt{1-\xi^2}=1.678573\ldots$.

The status of a point being strictly exterior means it lies outside the closed Jordan region. The intermediate members in part 2 have two true contacts. The two ends have three, with the identity of the third contact changing between them.

<a id="s-f-17" name="s-f-17"></a>

#### 14.3. A degree with the height free

Fix $A/2<\lambda<1$ and initially replace $1/h$ by $\lambda/h$ in the conclusion. Use the actual height $q$ as a variable from $Q=\max(\lambda/h,y)$ to $Q+M$, with $M$ greater than twice the outer radius. At the upper end $|\Psi_q|<\pi/4$, since both points are strictly exterior from there to infinity.

At every pair with $|r-s|\le\sqrt2$ in the angular range, the nearer trial point at $Q$ is strictly in $D$. Indeed (16) is strict after using $\lambda<1$ wherever the positive term in (16) is active. Where it vanishes, $x\le |r-s|/(2\sin(\theta/2))\le1$. Equality in the resulting bound at $|r-s|=\sqrt2$, $\theta=\pi/2$ or $3\pi/2$ is excluded by the extra term in $l^2$ in §13.

On $\pi\le\theta\le3\pi/2$ the nearer point is $z_-$, since $m\cdot J_0e=-rs\sin\theta/l\ge0$. Therefore $\Psi_Q$ cannot equal any $\eta\in[\pi/4,3\pi/4]$, since these angles give $f(z_-)\ge0$. On the other half the reversed assertion holds. On the full interval either single target $\eta=\pm\pi/4$ is excluded because both coordinates would be nonnegative.

At $\theta=\pi$ both trial points are strictly inside for the extended range of $|r-s|$ in part 3. Indeed their squared radius is at most
$$
       \frac{|r-s|^2}4+\frac{4\lambda^2}{(2+|r-s|)^2}<1 .
$$
The expression is convex in the absolute difference. At the upper end use $1/\xi=1+\sqrt{1-\xi^2}$.

We have therefore excluded both end faces of the height interval for the three simultaneous equations
$$
                 \varphi=\theta,\qquad r-s=d,\qquad \Psi_q=\eta .
$$
These equations use the two ordered boundary parameters and one height. We compute their initial degree at $\theta=\pi$, $d=0$.

<a id="s-f-18" name="s-f-18"></a>

#### 14.4. The two orientations of a centered chord

At the initial parameters the first two equations select centered pairs with angular increment exactly $\pi$. Their mod-two degree on the quotient by exchange is one, by the calculation in §14 with the second coordinate replaced by $r-s$. On these pairs both trial points at $Q$ are interior. Thus $|\Psi_Q|>3\pi/4$, since the two signed distances are strictly negative. Reversing the pair changes the sign of the real lift $\Psi_Q$.

For any fixed target $\pi/4\le|\eta|\le3\pi/4$, keep the representatives for which $\Psi_Q$ has the sign of $\eta$. This separates two compact sets and picks exactly one copy of every orbit. The first two equations have ordinary mod-two degree one on this part. Along each of these height intervals $\Psi_q-\eta$ has opposite signs at the ends. On the remaining part the signs agree. More explicitly, parametrize $q=Q+M t$ with $0\le t\le1$. In isolating neighborhoods of the two parts, homotope the third equation to a linear function of $t$ with the same endpoint signs, keeping the first two equations unchanged. By the product rule for degree the total count is one.

The degree persists on each of the parameter boxes in §14.2 by the exclusions of §14.3. This uses the full ordered pair space, so $d$ can pass through zero. No quotient symmetry is being imposed on the target away from the initial count. Apply the connected-set argument of §17 and let $\lambda\uparrow1$ with a uniform positive margin over $A/2$. All heights are bounded and $2h\ge\sqrt2$. The lifted angles remain continuous at the limit since the paths from infinity keep a uniform product margin over $A/2$. The coordinate signs follow by adding $\pi/4$ to the lifted angle. At a zero of one coordinate, the other cannot vanish. This proves the theorem for arbitrary Jordan curves.

One can also enlarge §13 from zero argument to the interval $[-\pi/4,\pi/4]$ at the original trial height. At $\theta=\pi$ move the target from zero, then move $\theta$. The near-point exclusion and the same compact connectedness proof apply. The two ends have opposite choices of genuine third contact, through a family with both trial points exterior between the ends.

<a id="s-f-19" name="s-f-19"></a>

#### 14.5. An explicit lower bound on the other half-diagonal

Take $\theta=3\pi/2$, $0\le d\le\sqrt2$ and $\eta=\pi/4$ in part 2. Then $z_+$ is on $\Gamma$ and $z_-$ is exterior. We have
$$
 l=\sqrt{r^2+s^2},\quad h=l/2,\quad
 x=\frac{r^2-s^2}{2l},\quad y=\frac{rs}{l},
 \qquad x^2+(h-y)^2=d^2/2 .
$$
Since $q\ge y$ and the nearer point is strictly exterior, the same configuration satisfies
$$
               q>y+\sqrt{1-x^2}\ \ge h .
$$
In particular $h$ is now the **shorter** half-diagonal. The farther true contact obeys
$$
                 |z_+|>\sqrt{x^2+(h+y)^2}
                      =\frac{r+s}{\sqrt2}\ge r .
$$
For the last step use $d\le\sqrt2$ and $s\ge1$. At $d=\sqrt2$ the product is strictly greater than $h^2=(r^2+s^2)/4\ge1+1/\sqrt2$.

At $d=0$, put $r=s=R$. In this case $x=0$ and $h=y=R/\sqrt2$. The true third point lies on the ray bisecting the smaller angle between $a$ and $p$, at radius
$$
                     h+q>\sqrt2 R+1.
$$
The missing point is on the opposite ray at radius $q-h>1$. At the other end $\eta=3\pi/4$ it is the opposite point that is genuine and the point on the bisector is interior. There $q\ge h+1$ by disk avoidance at the genuine point.

This gives configurations with considerable area to spare. They still lack a fourth boundary contact. The connecting family controls precisely which signed distances change sign, and the two distances need not vanish at the same parameter.

<a id="s-f-20" name="s-f-20"></a>

#### 14.6. The third contact stays far out

Take $z_+$ genuine as in part 1. Apply the degree argument directly on the slice $\theta=3\pi/2$ to obtain a compact connected set covering the entire signed interval $[-\sqrt2,\sqrt2]$. The calculation of §14.5 holds with $|d|$ in the bound and with $\max(r,s)$ in place of $r$. There is also the uniform estimate
$$
                           |z_+|>1+\sqrt2 .
$$
Using $x=|m\cdot e|$, first write
$$
             |z_+|^2>1+4y\big(y+\sqrt{1-x^2}\big).
$$
For fixed $d$ the last product increases with $b_0=r+s$. In fact
$$
 \begin{aligned}
 y^2&=\frac{(b_0^2-d^2)^2}{8(b_0^2+d^2)},\\
 y\sqrt{1-x^2}
 &=\frac{b_0^2-d^2}{4(b_0^2+d^2)}
                  \sqrt{(2-d^2)b_0^2+2d^2}.
 \end{aligned}
$$
Minimize by putting the lesser radius equal to one. Let the larger be $v=1+|d|$. To obtain $y(y+\sqrt{1-x^2})\ge(1+\sqrt2)/2$, it remains to check
$$
              v\sqrt{-v^4+6v^2+3}\ge(\sqrt2-1)v^2+1+\sqrt2 .
$$
After squaring, the difference factors as $(3+2\sqrt2-v^2)(v^4-1)\ge0$.

At the end $d=\sqrt2$ put $p=(r,0)$ and $a=(0,s)$. Then $z_+=(r/2+qs/l,s/2+qr/l)$. Its direction makes an angle strictly between $45^\circ$ and $67.5^\circ$ with $Op$, since $q>h=l/2$ and $1<r/s\le1+\sqrt2$. At the opposite end the farther base vertex is $a$, with the reversed angular order. Thus the same connected set of remote third contacts has two additional boundary contacts at radii at least $1+\sqrt2$, on the indicated sides at its ends. This conclusion does not require a monotone angular parametrization of any arc.

<a id="s-f-21" name="s-f-21"></a>

### 15. Proof of the incidence lemma

We give the details to isolate the parity input. First use a generic smooth positive embedding enclosing the closed disk strictly and satisfying $A<2$.

For $b,c\in\Gamma$ close the positive boundary arc $c$ to $b$ by the straight segment $bc$. Denote its winding about an interior point $Z$ off $[b,c]$ by $K_{cb}(Z)$. On the boundary off the segment, take the value from the interior. This is well defined since $K_{cb}+K_{bc}=1$ and one of the two closed loops misses the point. This also proves local constancy as the marked parameters and the test point move off the chord, including uniform convergence of positive parametrizations. We retain the three tests
$$
                 K_{cb}(O)=K_{cb}(a)=1,\qquad K_{cb}(p)=0.     \tag{17}
$$
The first test at $O\in(b,c)$ is made just on the $a$ side.

**Initial count.** At $y=0$ keep $x\ge0$, $h>x$ and $q>0$, imposing $a,b,c\in\Gamma$, $p\in\overline\Omega$ and (17). For the moment allow either ordering of $h,q$. At $x=0$ the pair $b,c$ is centered. The first test in (17) selects precisely those pairs whose polar argument increment on the positive arc $c$ to $b$ is $\pi$. Indeed the segment $bc$ adds $+\pi$ in the limit from the $a$ side and $-\pi$ from the other. There are oddly many such unordered centered pairs. Use the quotient count of §14 with the second coordinate replaced by the difference of radii of the two endpoints.

For each selected centered pair orient $e$ in one of the two ways. Run $h$ from zero to infinity and consider the condition
$$
 -he,he\in\Omega,\quad K_{cb}(-he)=1,\quad K_{cb}(he)=0.
$$
It starts true and ends false. Hits of the two boundary points cannot be simultaneous, since $h,q\ge1$ at a simultaneous hit. At transverse hits every change records exactly one triple of the required kind at $x=0$, across the two choices of orientation. If $he$ is the one hitting, reverse $e$ and use $K_{bc}=1-K_{cb}$. Thus the total triple count on this face is odd.

<a id="s-f-22" name="s-f-22"></a>

### 16. Passing to four contacts and varying the diagonal

The triples of §15 form a compact one-manifold with ends at $x=0$ or $p\in\Gamma$. Indeed $h-x=|a|\ge1$, so $h=x$ cannot occur. All variables are bounded by the contacts. As $q\to0$, the nearby $b,c$ would bound a small arc by uniform continuity of the inverse parametrization. Closing by $[b,c]$ gives winding zero about $O$ and $p$, since $|b|\ge1$ and $|p-b|\ge h\ge1$. The complementary choice gives one at both points, contradicting (17). At $x=0$ the one-sided convention is stable by testing slightly toward $a$ within $D$. Hence the count of four-contact ends is odd. At every such end $h>q$ since $h\ge1$ and $hq<1$.

Now use four contacts, in the four variables $(\arg e,x,h,q)$ with $x>0$, $h>x$, $h>q>0$. First vary $y=sq$ for $|s|\le1$. A square limit would have $q=h<1$. At such a limit the distance tests give
$$
      h\ge\sqrt{1-y^2}+\sqrt{1-(q-|y|)^2}\ge1+\sqrt{1-q^2},
$$
impossible. At $x=0$ the nearer short vertex would be inside $D$. At $h=x$ the vertex $a$ would be inside. Collapse of $q$ is excluded as above, since the displayed lower bound holds on this family. Thus the odd degree persists. The same proof applies with $y=-s(1-x/h)q$ for $0\le s\le1$.

At the latter endpoint $O\in(a,b)$, exactly (2) with $\delta=0$. The two coordinate descriptions of this face are smoothly invertible at the configurations in question. From $u,v,\beta$ and the frame, recover $h=L\cos(\beta/2)$, $q=L\sin(\beta/2)$, $x=v\cos(\beta/2)$ and $e$ by rotating the side direction by $\beta/2$. Conversely read the two radii, the frame from $a$, and the angle from the rhombus. The odd degree therefore transfers to (2).

<a id="s-f-23" name="s-f-23"></a>

### 17. Compactness, transversality and the cut

In (2) use the four variables consisting of the frame angle, $u,v,\beta$, with $0<\beta<\pi/2$. A square would have $S=L^2\ge2$. At $\beta\to0$ the small-arc argument applies since $L\ge\sqrt2$. The test at $O$ is safe since $x=v\cos(\beta/2-\omega)>0$ with $0\le\omega<\pi/2$. Thus the odd degree persists up to $\delta=\pi/2$.

**Technical details.** For smooth data use signed defining functions. At distinct contacts, disjoint normal perturbations of the embedding vary their evaluations independently. This gives regularity by parametric transversality at the initial counts and on both faces of the triple problem. For the centered pair count, the angular and radial equations are independent under endpoint perturbations. The subsequent ray hit uses a third distinct point. A finite chart cover after the compactness exclusions suffices. The exclusion of small arcs is uniform for parametrizations converging to an embedding, by compactness of the parameter circle and injectivity in the limit. At other levels use ordinary mod-two degree on an isolating open neighborhood of the retained zeros. In (17) we select relatively open and closed pieces of the zero set, so excision applies.

Over a compact interval or rectangle each relatively open and closed piece of the compact solution set has constant fiber degree, by isolation and homotopy invariance. If every component missed a fiber, equality of components and quasicomponents in compact spaces would give a finite cover by such pieces missing fibers. Refine to a disjoint partition. Each piece would have degree zero, contradicting odd total degree. This proves the connected assertions used above.

Approximate an arbitrary Jordan parametrization, up to positive reparametrization, by interior circles under a Riemann map using its Carathéodory extension. Dilations tending to one give strict disk inclusion, followed by small generic perturbations. Strict failure persists with uniform margin by compactness at positive area. Take Hausdorff limits of the connected sets in configuration and parameter space. The exclusions just proved remain valid, so the limits have four distinct contacts, retain (17), and cover the specified parameter ranges.

<a id="s-f-24" name="s-f-24"></a>

#### 17.1. How the width is lost on a single family

The proof also locates an actual four-contact rhombus on the same connected set as configurations where the product is large. Here the three points on $\Gamma$ are $a,b,c$, and $p$ is in the closed region. This is a different choice of three contacts from §14.2.

In the triple manifold of §§15–16, the odd total at $x=0$ ensures a component joining that end to a genuine fourth hit. Indeed a compact one-manifold consists of circles and intervals. If every interval touching the initial face had both ends there, the number on that face would be even. Take a connected Hausdorff limit for a general Jordan curve, preserving both hits as in §17. Every member still has $y=0$, $a,b,c\in\Gamma$ and $p\in\overline\Omega$.

Put $x_*=\sqrt{1-\xi^2}$. At any fourth hit §3 gives $x>x_*$. Thus this same connected set meets every level $0\le x\le x_*$. On that entire range,
$$
    h\ge1+x,\qquad q\ge\sqrt{1-x^2},\qquad
    hq\ge (1+x)\sqrt{1-x^2}\ge1 .
$$
The last function increases up to $x=1/2$ and then decreases to one at $x_*$. All these completions $p$ are strictly interior under strict failure. In particular at $x=1/2$,
$$
         h\ge3/2,\qquad q\ge\sqrt3/2,\qquad S\ge 3\sqrt3/2 .
$$
There is a product margin of nearly thirty percent here. The product can fall below one only with the center displaced by more than $x_*$ from the center of the inball.

More quantitatively, if the total area bound is $A<2$, let $x_A\in(x_*,1)$ be the unique root of $(1+x_A)\sqrt{1-x_A^2}=A/2$. The fourth hit must have $x\ge x_A$, including the case $x\ge1$. When $A$ is small this pushes the hit almost to the edge of the disk or beyond. This calculation makes no assumption that $x$ changes monotonically on the family.

<a id="s-f-25" name="s-f-25"></a>

### 18. Genuine gaps and the open problem

Finally $K_{cb}(O)-K_{cb}(p)=1$ is additive under subdivision of the segment at boundary points. Indeed the straight pieces concatenate and the closing arcs differ only by whole boundary circuits, which have zero index difference. For a boundary test at $p$ one can take the nearby interior value for any finite subdivision.

Sufficiently short pieces contribute zero, by closing with a small boundary arc using the inverse parametrization. If lengths below $3\epsilon$ suffice, subdivide at a finite $\epsilon$-net of the boundary intersections and the endpoints of all gaps of length at least $\epsilon$, including the ends of the chord. Every remaining piece of length at least $3\epsilon$ is itself a gap. Otherwise its middle beyond $\epsilon$ from the ends lies in a gap whose endpoints would have been included. Exterior gaps have zero contribution by constancy on the connected interior. An interior gap with nonzero contribution is a crosscut separating $p$ from $O$ by Jordan separation. This proves the incidence lemma.

**What the estimates leave open.** Inequality (4) rules out reciprocal decay of $q$ with $h$ if even one tangent approach loses less than a half-unit by a fixed margin. Formula (11) controls a second part of the family and requires a deeper drop on one side. Section 11 forces simultaneous exterior gaps. These facts alone do not supply high approaches on an arbitrary Jordan domain.

For example attach a thin horizontal rectangle $[0,P]\times[-\epsilon,\epsilon]$ to the closed unit disk, with $P>3$, and take $p=(P,0)$. On either tangent any path to $p$ from $D$ crosses $x=1$, where its height in that projection is at most $1/P+\epsilon\sqrt{1-P^{-2}}$. Both drops can be nearly one. The four diagonal points of the unit circle at arguments $\pi/4+j\pi/2$ still give a square when $\epsilon<1/2$. Thus low access at one vertex is a real possibility, even in a domain with the desired rhombus elsewhere.

To finish by these methods one must rule out simultaneous obstruction on the full families, or find a reversible family of chords that retains a nonexterior trial point. In §14.2 the interior and exterior alternatives meet different contact faces. In §17.1 the product can fall below one before the true fourth hit. I have no proof eliminating either possibility.

*Relation to the earlier notes.* The centered parity and the winding convention build on Rhombus Corner and the previous interior-crosscut note. The gap subdivision uses the method in §12 of the supplied Planar Peg Notes. The width, half-plane, exterior-pairing and chord-reversal estimates above do not use a spectral selector.

[Return to contents](#contents) · [Next chapter](#ch-g)

---

<a id="ch-g" name="ch-g"></a>

## G. Winding counts at fixed length and whole arcs of parallel chords

<details>
<summary>Sections in chapter G</summary>

- [What has changed](#s-g-01)
- [Part I. Winding counts at a fixed side length](#s-g-02)
  - [1. Geometry and notation](#s-g-03)
  - [2. Winding with a moving endpoint](#s-g-04)
  - [3. Why nonzero differences give actual cuts](#s-g-05)
  - [4. The marked count at the center](#s-g-06)
  - [5. From kites to actual rhombi through the center](#s-g-07)
  - [6. A formula for all four side windings](#s-g-08)
  - [7. Two short sides of a parallelogram](#s-g-09)
  - [8. Matching lengths and configurations](#s-g-10)
  - [9. A connected family joining the two counts](#s-g-11)
  - [10. An interior count with three actual contacts](#s-g-12)
  - [11. Prescribing the length while retaining the interior](#s-g-13)
  - [12. Prescribing all four distances in proportion](#s-g-14)
  - [13. A second simultaneous cut](#s-g-15)
  - [14. Returning to the boundary at the same length](#s-g-16)
    - [14.1. Recovering alternation on the same continuation](#s-g-17)
    - [14.2. An alternating count and two order tests](#s-g-18)
    - [14.3. Why the two branches meet the required ends](#s-g-19)
  - [15. Regularity, connectedness and limits](#s-g-20)
    - [15.1. Stability at a boundary test](#s-g-21)
    - [15.2. Keeping the argument lift on a fixed shape](#s-g-22)
    - [15.3. Both contact heights on exactly the same chord](#s-g-23)
    - [15.4. How much area is present during the exchange](#s-g-24)
  - [16. What remains](#s-g-25)
- [Part II. A whole boundary arc of parallel chords](#s-g-26)
  - [1. The comparison count](#s-g-27)
  - [2. The two upper contacts](#s-g-28)
  - [3. Bending both paths](#s-g-29)
  - [4. Changing one path at a time](#s-g-30)
  - [5. Extracting a genuine arc](#s-g-31)
  - [6. A distinct component above the whole arc](#s-g-32)
  - [7. A sufficient condition with arbitrary depth elsewhere](#s-g-33)
  - [8. Steering the longer side](#s-g-34)
  - [9. One obstruction over all offsets](#s-g-35)
  - [10. Localizing the sign change](#s-g-36)
  - [11. General boundaries and connectedness](#s-g-37)
  - [12. Retaining an entire arc on that component](#s-g-38)
  - [13. Attaching actual rhombi](#s-g-39)
  - [14. A quantitative common family](#s-g-40)
  - [15. Including the prescribed side lengths](#s-g-41)
  - [16. A direct connection at one fixed length](#s-g-42)

</details>

*Consolidated manuscript, 13 December 2026*

**Status.** The unrestricted conjecture remains unresolved. All the necessity statements below assume a counterexample with unit inball and maximum inscribed rhombus area $A<2$. Only the four vertices of an inscribed figure have to be on the boundary.

<a id="s-g-01" name="s-g-01"></a>

### What has changed

- **Actual rhombi at a prescribed length.** For each $\sqrt2\le L<M$, where $M$ is the shortest chord through the disk center, there are at least two geometrically different inscribed rhombi of side $L$. They have different parity types on their opposite sides. The counts with individual winding labels come from the same centered kites as the parallelogram counts. See Part I, §§4–9.
- **A fourth hit with two separations.** At fixed $L$ one can keep at least three true contacts and reach an actual rhombus with its diagonal endpoints alternating on the curve. The starting placement can have area two. The two separation tests survive, but the angle can decrease. See Part I, §§10–14.3.
- **A whole arc of matching chords.** For each allowed pair of offsets, in some frame a full boundary arc blocks a half-plane. Every point of that arc participates in a marked pair of parallel chords. A different component of the open half-plane intersection reaches at least as far in projection as the component reached from the disk. See Part II, §§1–7.
- **A connected family carrying both problems.** The blocked arc can be witnessed within one connected family that also contains true rhombi, via the rectangle with one side through the center. The family may change frame and shape. See Part II, §§11–15.

**Where the argument stops.** The fixed-length argument produces equality of the four side lengths, but may lose area first. The parallel-chord argument preserves the transverse separation needed for area two, but the common chord length stays strictly larger than the distance between lower endpoints. The connecting family does not preserve both requirements together. No contradiction or counterexample has been obtained.

Section and equation numbers are local to each part. Part II uses the deformations proved in Part I. The new final section records a fixed-length version of the connection.

---

<a id="s-g-02" name="s-g-02"></a>

### Part I. Winding counts at a fixed side length

*Combining inscribed rhombi, parallelograms and interior and exterior contacts*

Let $\Gamma$ be a positively oriented Jordan curve bounding $\Omega$, with $D=B(O,1)\subset\Omega$. Write $A$ for the supremum of the areas of its boundary rhombi, with no order restriction. Take zero for an empty set. Only the vertices are required to belong to $\Gamma$. The target is $A\ge2$. This note assumes $A<2$ and derives joint necessary conditions. The unrestricted conjecture remains open in this argument. For radius $r$, rescale all lengths by $r$ and all areas by $r^2$.

**Two main results.** Fix a length $\sqrt2\le L<2$. Both results use this same prescribed length.

1. There are at least two geometrically distinct inscribed rhombi of side $L$ in positive boundary order. Their four side windings satisfy a counting identity. In particular the parity of the count with any given two opposite windings agrees with the corresponding count of longer parallelograms, for every allowed angle. The link goes through actual four-point kites.
2. For a rhombus shape of side $L$ and area at least two, prescribe any proportions of the four distances to $\Gamma$, allowing zeros. There is a placement with one specified vertex inside and the others outside, with zero distance meaning a boundary contact. An interior gap in a side cuts off the designated vertex from $O$. Keeping its opposite on $\Gamma$ permits a second simultaneous cut in the acute range of §13.

For example, take $L=1.99$ and choose the acute angle giving area two. A three-contact placement has the fourth vertex strictly exterior. Two disjoint interior crosscuts separate the same true vertex from $O$. Closing the last distance without changing $L$ gives an inscribed rhombus with both separation tests still in force. Combining the two exterior continuations also forces a hit in cyclic order up to reversal, with at least three true contacts throughout. The angle can decrease during this motion.

**The quantitative gap.** These results retain the length and topological information through a fourth hit. The angle at that hit is still uncontrolled from below. Section 16 explains the remaining gap.

<a id="s-g-03" name="s-g-03"></a>

#### 1. Geometry and notation

Take $O=0$, let $J$ denote positive quarter rotation and use a unit vector $e$. Write
$$
 a=m-he,\qquad b=m-qJe,\qquad p=m+he,\qquad c=m+qJe .
$$
All the vertices in this order form a counterclockwise rhombus. Its side length, angle at $a$ and area are
$$
 L=\sqrt{h^2+q^2},\qquad \beta=2\arctan(q/h),\qquad
 S=2hq=L^2\sin\beta .
$$
A kite will have $P=m+He$ in place of $p$, with $H\ge h$. A parallelogram will have vertices $a,b,P,C$ with $U=b-a$, $P=b+sR_\beta U$, $C=a+sR_\beta U$, $s>1$. Here $R_\beta$ denotes rotation by $\beta$.

Set
$$
 M=\min\{|v-u|: u,v\in\Gamma,\ O\in[u,v]\}.
$$
The radial chord minimum exists by compactness and is at least two. Most results apply on the larger region
$$
 A<\alpha\le2,\qquad \sqrt{\alpha}\le L<M,\qquad
 \beta_\alpha(L)\le\beta\le\pi-\beta_\alpha(L),\qquad
 \beta_\alpha(L)=\arcsin(\alpha/L^2). \tag{1}
$$
Here $\alpha$ is a lower bound on area for the prescribed shapes. The marked inscribed rhombi at these lengths have $h>q$ after choosing the long diagonal, since a square would have area $L^2>A$.

The counting arguments first use generic smooth boundaries with the closed disk strictly inside. Section 15 specifies the degree and limiting conventions. A parity assertion refers to a regular count, or to its mod-two degree. For general curves we assert existence and connectedness, without assuming finite fibers.

<a id="s-g-04" name="s-g-04"></a>

#### 2. Winding with a moving endpoint

For $u,v\in\Gamma$, write $K_{uv}(X)$ for the winding of the positive arc $u$ to $v$ closed by the segment $[v,u]$. Take $X\in\overline\Omega\setminus [u,v]$. At a boundary test use the limit from inside, computed by $K_{uv}+K_{vu}=1$ using the arc missing $X$.

We will also need $u,v$ in the closed exterior and two tests $X,Y$ in the closed interior, both off $[u,v]$. Define
$$
 T_{uv}(X,Y)=\operatorname{wind}(\sigma+[v,u],X)
             -\operatorname{wind}(\sigma+[v,u],Y),               \tag{2}
$$
where $\sigma$ goes from $u$ to $v$ through the open exterior except at its ends. With both ends on $\Gamma$ this is $K_{uv}(X)-K_{uv}(Y)$.

Indeed changing the closing path adds a loop in the closed exterior with constant index on $\Omega$. For boundary tests take interior limits. When replacing the path by a boundary arc, approximate that arc from outside, or first evaluate at interior points. Existence and small local changes of the exterior paths follow from a homeomorphism of the plane straightening the Jordan curve to a circle.

The difference is locally constant under joint motion as long as the tests avoid the segment. This holds also under uniform convergence of positive boundary parametrizations to an embedding. One justification uses §3 below. An alternative is to move the tests slightly inward and join their displaced positions by an interior path. On this fixed path (2) is the signed intersection count with the returning segment, up to the convention for sign. The end displacements can be made in small neighborhoods disjoint from the segment. Section 15 gives the uniform local argument at boundary points.

In particular the exterior path need never be chosen continuously over a family. A single winding using that path could depend on its choice. Subtraction removes that ambiguity.

<a id="s-g-05" name="s-g-05"></a>

#### 3. Why nonzero differences give actual cuts

If $T_{uv}(X,Y)\ne0$, some open interval of $[u,v]\cap\Omega$ is an interior crosscut separating the two tests. For a boundary test, separation means membership in the corresponding chamber closure, away from the cut. In fact at least $|T_{uv}(X,Y)|$ distinct intervals separate them.

Here is a proof covering arbitrary closed sets of intersections. Short pieces with endpoints in the closed exterior give zero difference if they stay away from the tests. Close such pieces by small exterior paths, using uniform continuity of a straightening homeomorphism and its inverse on compact neighborhoods. The two test points have positive clearance from the whole segment.

Subdivide along the segment at $u,v$, all endpoints of interior gaps of length at least $\epsilon$, and a finite $\epsilon$-net of the closed part outside $\Omega$. Every remaining piece of length greater than $3\epsilon$ is a single gap. Otherwise its middle after removing $\epsilon$ at each end lies in a gap of length greater than $\epsilon$, whose two ends have already been inserted. The differences add, as the exterior closing paths can be concatenated. Choose $\epsilon$ small enough to discard all short pieces.

For an interior gap the two boundary arcs closing it give simple loops. The difference is zero or $\pm1$ by Jordan separation, and is nonzero exactly in the separating case. The same conclusion holds by inward limits for tests on the boundary. This proves the count. In particular the argument never credits an exterior gap with separating two interior tests.

For the geometry in §1 we will use
$$
 B=T_{ab}(O,p),\qquad D_p=T_{cb}(O,p),\qquad D_a=T_{cb}(O,a).   \tag{3}
$$
For instance $B$ odd and $D_p=1$ produce cuts in $[a,b]$ and $[b,c]$. If $b$ is strictly exterior, even the closed cuts are disjoint. The chambers away from $O$ containing $p$ are nested, since disjoint cuts separate a disk into pieces arranged in a tree.

<a id="s-g-06" name="s-g-06"></a>

#### 4. The marked count at the center

A strictly convex quadrilateral $v_0,v_1,v_2,v_3$ in counterclockwise order is marked if it has that order on $\Gamma$ and each directed side arc closed by its chord has winding zero at both other vertices. When $O$ avoids all sides let
$$
 k_i=K_{v_i v_{i+1}}(O),\qquad k=(k_0,k_1,k_2,k_3).
$$
Indices are cyclic. Adding loops gives $\sum k_i=1-\operatorname{wind}(\text{polygon},O)$. On a marked kite in the order $a,b,P,c$ one has $K_{cb}(a)=1$ and $K_{cb}(P)=0$. For the second equality replace the arc through $a$ by its two chords in the test about $P$. For the first use the other arc about $a$ and take the complement.

Count marked centered kites
$$
 a=-he,\quad b=-qJe,\quad P=He,\quad c=qJe,\qquad H>h.
$$
Let $F_r$ be their parity at $k=r$. These indices sum to zero. With $\tau$ the shift by two places, one has
$$
 F_r=F_{\tau r},\qquad F_r={\bf1}_{r=0}\ \text{if }r=\tau r,
 \qquad \sum_r F_r=1\pmod2.                                   \tag{4}
$$
To prove this, forget $H>h$ temporarily. Divide by the free exchange $(e,h,H)\mapsto(-e,H,h)$. The unordered index pair $\{r,\tau r\}$ is preserved. Deform the boundary through embeddings enclosing $O$ to a circle with a small nonzero center offset. No radius can vanish. Along the deformation $H=h$ is allowed. The circle has one orbit, marked with $r=0$. Indeed its unique chord centered at $O$ is perpendicular to the center offset, with a simple direction equation. The other two ray hits are simple.

At the original boundary equality $H=h$ would give area at least two. Each orbit therefore has a unique shorter-first representative. The off-diagonal orbit counts give the first equality in (4), and the fixed classes give the second.

<a id="s-g-07" name="s-g-07"></a>

#### 5. From kites to actual rhombi through the center

For marked rhombi with $h>q$ and $O\in(a,m)$ the count at the exact four indices $r$ is $F_r$. To see this, continue the kites by
$$
 m=xe,\qquad x\ge0,\qquad H\ge h>x,\qquad q>0.
$$
All four vertices are true contacts. The ends of this one-dimensional count are $x=0$ and $H=h$. The origin stays inside the polygon so every side index persists. The identity $h-x=|a|\ge1$ excludes one degeneracy. If $q\to0$, the circle parameters of $b,c$ coalesce. Cyclic order forces an intervening vertex to coalesce too, impossible since $H\ge h\ge1$. At $H=h$ one has $q<1/h$, hence $h>q$. This proves the count.

Move $O$ in the triangle $abc$ by imposing, in the diagonal frame,
$$
 O=m-xe+yJe,\qquad 0<x<h,\qquad
 y=t(1-x/h)q,\qquad -1\le t\le1.                             \tag{5}
$$
Use four true contacts and $h>q$. At $x=0$ the nearer of $b,c$ would be in the disk since $q<1$. At $x=h$ one has $O=a$. A square containing $O$ would have circumradius less than one, impossible by taking a convex combination of its vertices equal to $O$ and averaging their squared distances to $O$. Collapse is excluded by order and the presence of $O$ in the triangle.

At either side end take the four indices from the polygon interior. In particular at $O\in(a,b)$ the lift of the argument along the arc $ab$ is $\pi+2\pi r_0$. Formula (5) transfers $F_r$ to each of the side incidences $ab,ca$. Shifting twice transfers $F_{\tau r}=F_r$ to the other two sides. The interior values are essential here.

<a id="s-g-08" name="s-g-08"></a>

#### 6. A formula for all four side windings

Fix $L$ in (1). Count marked inscribed rhombi with this side length, labelled with $h>q$. Use coefficients in the field of two elements and let
$$
 F(X)=\sum_r F_r X^r,\qquad N(X)=\sum_k N_k X^k,\qquad
 X^r=\prod_{i=0}^3 X_i^{r_i}.
$$
Here $N_k$ is the fixed-length parity. Negative exponents are allowed. The identity is
$$
 \boxed{N(X)=(X_0+X_1+X_2+X_3)F(X).}                         \tag{6}
$$

Indeed follow the entire marked rhombus locus of side length at least $L$, keeping $h>q$. There are no squares and no collapsed limits. Cut it at all side incidences with $O$. No two sides can meet $O$ at once. These cuts have length at least $M>L$. The interior label at a crossing is $r$ and the exterior label is $r+\mathbf e_i$, where $\mathbf e_i$ increases coordinate $i$ by one. This follows from the sum of indices and continuity of all the other entries.

Count ends separately in each label. For a label of sum zero the four interior contributions cancel by §5. For a label $k$ of sum one the contributions are $F_{k-\mathbf e_i}$, proving (6). No other sum occurs. Equivalently, the zero count at the lower length face is obtained by adding all side incidences in the same region of indices.

Thus a single array governs every $L$ in (1). When $F=1$, precisely the four unit labels have odd count. In general the support of $N$ contains four affinely independent labels. For any real linear functional, the largest value on the product support is the sum of the two maxima, since the two leading polynomials have nonzero product. Hence its convex hull is the sum of the two convex hulls, including a translate of a three-dimensional simplex.

<a id="s-g-09" name="s-g-09"></a>

#### 7. Two short sides of a parallelogram

For marked parallelograms in §1 with prescribed $(L,\beta)$ in (1), let $Q_{ij}$ be the parity with $k_0=i$ and $k_2=j$. Use two labelled short sides. Then
$$
 \boxed{\sum_{i,j} Q_{ij}X^iY^j=N(X,1,Y,1)=(X+Y)F(X,1,Y,1).}   \tag{7}
$$
We verify the full marking and the second winding in the deformation. Start with §4 in a rotating frame, writing
$$
 a=(-u,0),\quad b=(0,-v),\quad P=(su,0),\quad C=(0,v),\quad s>1 .
$$
Raise $C$ to $(0,sv)$. Then move
$$
 P=(su,\lambda(s-1)v),\qquad C=(\lambda(s-1)u,sv),\quad
 0\le\lambda\le1.
$$
Successive edge determinants stay positive, as is also seen by rescaling the axes by $1/u,1/v$. The opposite segment $PC$ misses $O$. At $s=1$ the forbidden centered rhombus would occur. The final translation is $s(u,v)$.

Rotate this translation to $sJU$, $U=b-a$, along the shorter interval. At $s=1$ the area throughout is at least $2uv$. Next increase the visual angle from $a$ to $b$ from $\pi/2$ to $\pi$, retaining the radii and the translation $sJU$. The wall area is at least two. During both stages the translation has length larger than $\max(u,v)$, so $PC$ avoids $O$.

Finally at the antipodal base rotate $JU$ to $R_\beta U$. The area at $s=1$ stays above $A$ by (1) and $|U|\ge M$. The opposite side stays clear of $O$. This gives the count $[X^iY^j]F(X,1,Y,1)$ on the $ab$ cut with interior base label $i$ and opposite label $j$.

<a id="s-g-10" name="s-g-10"></a>

#### 8. Matching lengths and configurations

Increase the base length of the parallelograms from $L$ past the diameter. Count the ends for each pair of short-side indices. The $ab$ cut contributes the polynomial $(1+X)F(X,1,Y,1)$, since the two sides of this cut have consecutive first indices. The $PC$ cut contributes $(1+Y)F(X,1,Y,1)$ by half-turn symmetry. The cuts are disjoint because their lines are parallel and distinct. This proves (7).

Write $G_{ij}=[X^iY^j]F(X,1,Y,1)$. By (4), $G$ is symmetric and $G_{ii}={\bf1}_{i=0}$. Indeed the nonfixed summands on the diagonal cancel in pairs. In particular
$$
 \sum_{i\ \mathrm{even},\,j\ \mathrm{odd}} Q_{ij}
   =\sum_{i,j\ \mathrm{even}}G_{ij}+\sum_{i,j\ \mathrm{odd}}G_{ij}=1.
$$
The same holds for the true rhombi after projecting to these two indices. On the quotient by the two-step shift, the total count is even for either problem, by increasing $L$ past the diameter without any cuts. Thus both problems have an odd count of orbits of each type, equal and unequal parity. Two different geometric rhombi are required at every length. These types agree with the older parallelogram test.

**A second consequence for true rhombi.** In (6) retain $k_0+k_3=1$ and $k_0$ odd. The two increments at positions 1 and 2 cancel. Each $r$ with $r_0+r_3=0$ contributes once from positions 0 and 3 together. Their total is odd by (4), since this condition is invariant under $\tau$ on labels of sum zero. Thus we can require
$$
 K_{cb}(O)=1,\qquad B\ \text{odd},\qquad D_a=0,\qquad D_p=1.   \tag{8}
$$
Indeed the odd labels in (6) have $O$ outside the polygon, and marking gives $K_{ab}(p)=K_{cb}(p)=0$ and $K_{cb}(a)=1$.

<a id="s-g-11" name="s-g-11"></a>

#### 9. A connected family joining the two counts

Fix a compact parameter range in (1), for example all its angles over $\sqrt\alpha\le L\le L_1<M$ at fixed $\alpha$. There is a pair of integers $i$ even and $j$ odd and a compact connected set of marked quadrilaterals containing both of the following for every parameter in the range.

- A true rhombus of side $L$ with $h>q$ and opposite indices $(i,j)$.
- A parallelogram with short side $L$, angle $\beta$, $s>1$ and those same two indices.

The set may use larger lengths, side incidences, intervening kites and the deformations of §7. It is an assertion about simultaneous contact on $\Gamma$. It does not keep the two indices defined through crossings.

**Proof.** Use all the continuation spaces in §§4–8 from the centered kites onward on the fixed boundary. Include the two-step shifts of the intermediate deformations, so both opposite-side cuts of either problem are present. Take the compact union in four-point space. Choose $i,j$ with $Q_{ij}=1$ as in §8.

Call a subset clopen if it is both open and closed in the space under consideration. On any relatively clopen piece of this union the parity of the chosen true-rhombus fiber agrees with that of the parallelogram fiber. To check this, restrict all counts by membership of the ordered quadruple in the piece. For the $ab$ cut, both continuations start with the identical centered kites with the same two indices. For the opposite cut, use the identical shifted centered kites. One does not need symmetry of the piece. In the true-rhombus count, crossings at the other two sides are ignored because they never affect the chosen pair of indices. All cut endpoints occur at the same geometric configurations as the endpoints of their respective continuations.

Thus on the piece these two degrees agree and are constant over the parameter range. The clopen partition argument of §15 now gives one component meeting every required fiber. A smaller clopen part cannot lose one of the ends of a continuation without losing its parity. The approximation in §15 proves the assertion on a general Jordan curve.

<a id="s-g-12" name="s-g-12"></a>

#### 10. An interior count with three actual contacts

For the next argument no boundary order is imposed. The aim is to retain actual interior membership of $p$ while prescribing $L,\beta$. At the initial face use
$$
 a=-ue,\qquad b=-vJe,\qquad c=vJe,\qquad p=ue .
$$
There are oddly many triples $a,b,c\in\Gamma$, $p\in\Omega$, both without further tests and with the two tests
$$
 D_a=0,\qquad D_p=1,                                          \tag{9}
$$
where the test at $O$ on $bc$ uses the $a$ side.

Indeed the number of unordered pairs $b=-c$ is odd. Use the centered chord count through a deformation to an offset circle as in §4, keeping only the two opposite evaluations, or use the pair annulus argument in the supplied notes. On each pair choose an orientation. The values of $K_{cb}$ immediately on the $a,p$ sides of $O$ are $n,n-1$ for some integer $n$. The sign follows from the directed closing segment $bc$. As $u$ increases from zero follow the indicator that $a,p$ are both interior with these respective values. It starts true and ends false. At a hit of $p$, reverse the orientation of the pair and use $K_{bc}=1-K_{cb}$.

Simultaneous hits are impossible since $u,v\ge1$ there. Thus every change gives precisely one triple over the two orientations. Omitting the integer tests in the indicator proves the unrestricted version. This argument counts all changes, including returns through the same arc.

The two counts are separate. In particular one cannot infer from the odd unrestricted count that the odd contribution for every later restriction is carried by a specified class of boundary orders. We will use (9) where the moving endpoints permit it.

<a id="s-g-13" name="s-g-13"></a>

#### 11. Prescribing the length while retaining the interior

For each $L$ in (1) put $q_0=L\sin(\beta_\alpha(L)/2)$ and $h_0=L\cos(\beta_\alpha(L)/2)$. Then $q_0\le1$, $h_0\ge q_0$ and $2h_0q_0=\alpha$.

First take $a=-ue$ and $b=-vR_\theta e$ with $\theta$ increasing from $\pi/2$ to $\pi$. Set $U=b-a$, $\gamma=2\arctan(v/u)$, $c=a+R_\gamma U$, $p=b+R_\gamma U$. This starts at §10. The area is
$$
 |U|^2\sin\gamma\ge 2uv\ge2.
$$
Also $(c-b)\times(-b)=v\sin\gamma\,[v(1-\sin\theta)-u\cos\theta]$ is positive after the start. Thus $O$ stays on the $a$ side, and (9) persists. At $\theta=\pi$ rotate $\gamma$ to $2\arcsin(q_0/|U|)$ through the shorter interval in $(0,\pi)$. The final area is at least $\alpha$, because $|U|\ge M>L$. The intermediate sines are bounded below by the smaller endpoint sine. At each step $p$ cannot reach $\Gamma$.

We have obtained odd degree with $O\in(a,b)$ and $q=q_0$. Now let $h$ range from $h_0$ past the diameter at fixed $q=q_0$, with $a,b,c$ true and $p$ interior. The base $[b,c]$ misses $O$ on strict-disk data. The integer $B$ of (3) can change only at $O\in(a,b)$, and changes by one up to sign there. Every such hit was counted above, since $|a-b|\ge M>L$. Count ends where $B$ is odd.

Consequently at $(L,\beta_\alpha(L))$ the degree with $B$ odd is one, both unrestricted and with (9). This length argument is where the interior test and the short-side count combine. The value $B$ subtracts the winding about the actual interior completion.

<a id="s-g-14" name="s-g-14"></a>

#### 12. Prescribing all four distances in proportion

Let $f$ be signed distance to $\Gamma$, positive in the open exterior. Use the four points of §1, counting placements by $m$ and $e$ for a given shape. For any $(L,\beta)$ in (1) and any $w_i\ge0$ with sum one, there is a placement and a number $t>0$ with
$$
 \boxed{\big(f(a),f(b),-f(p),f(c)\big)=t(w_a,w_b,w_p,w_c),
       \qquad B\ \text{odd}.}                                 \tag{10}
$$
The order of the entries follows the polygon. This includes all faces and vertices of the simplex of weights. For instance $w_b=1$ puts only $b$ strictly outside and all other vertices on $\Gamma$.

**Proof.** Use four equations in $(m,e,t)$, with $t\ge0$. At $w_p=1$ and $\beta=\beta_\alpha(L)$, the fourth scalar variable is determined uniquely by $-f(p)$ and the remaining three equations are the unrestricted count with $B$ odd in §11. This computes degree one. Local signed distance is smooth near each true hit on a smooth boundary. At the remaining point continuity suffices by eliminating $t$.

Move the weights and angle. Since $S\ge\alpha>A$, there are no zeros at $t=0$. Since $p$ is in the closed region, the placements and $t$ are bounded. Endpoints $a,b$ remain in the closed exterior and their distance is $L<M$. A segment with these endpoints through $O$ would contain a radial boundary chord by taking the first exits in both directions, impossible by the definition of $M$. Also $p$ is off that side. Hence $B$ remains defined by §2.

Homotopy invariance gives the assertion. A single compact connected set covers every weight and every shape over any compact connected band in (1) at fixed $\alpha$, by §15. In particular the transition between an interior and an exterior missing vertex is possible while keeping the side separation test at every step. The common multiplier may become small as the curve varies.

<a id="s-g-15" name="s-g-15"></a>

#### 13. A second simultaneous cut

On the face $w_a=0$ one may strengthen (10) to
$$
        T_{cb}(a,p)=1,\qquad B\ \text{odd}.                    \tag{11}
$$
When $2q<M$ one may also require $D_p=1,D_a=0$. These give an interior cut in $[b,c]$ separating $O,p$, and a cut there separating $a,p$. Those last two cuts need not coincide.

Indeed the initial degree at $w_p=1$ with (9) is odd. For the continuation to arbitrary $\beta$, first note that at the initial shape the degree with (11) alone is also odd. In the argument of §§10–11 replace the indicator there by the sum, over integers $j$, of the indicators that both points are interior with respective values $j,j-1$. This is invariant under the orientation exchange, starts at one and ends at zero. The tests on $O$ in the chord $cb$ are now unnecessary. Throughout the weight face $a$ remains on the boundary, and $a,p$ never meet $[b,c]$, so (11) persists.

For the stronger version follow just (9), restricting the motion to $2q<M$. Begin at the acute endpoint and increase $\beta$ to the desired angle. This restriction persists since $q=L\sin(\beta/2)$ is increasing. These two applications of degree may select different components. For the continuation to actual hits below, (9) is retained.

**Geometry.** Take $w_b=1$ at $\beta=\beta_\alpha(L)$, with $2q<M$. The short cut and the cut in $[a,b]$ are disjoint, both separating $p$ from $O$. Their lengths satisfy
$$
 |J_{bc}|\le 2q-f(b),\qquad |J_{ab}|\le L-f(b).
$$
The point $p$ has distances $h$ and $L\sin\beta$ from the respective lines. These estimates follow by discarding the exterior ball about $b$. For $\alpha=2,L=1.99$ the short cut has length below $1.042$ and the perpendicular distance to $p$ exceeds $1.92$.

<a id="s-g-16" name="s-g-16"></a>

#### 14. Returning to the boundary at the same length

Fix $L$ in (1) and keep $w_a=0$. From the acute endpoint allow $0<\beta\le\beta_\alpha(L)$ and $t\ge0$ in (10), retaining (9) and $B$ odd. Here $2q\le2$ and we first work with strict disk containment. A compact connected set joins the prescribed face to $t=0$. At $t=0$ all four contacts are true, with
$$
 0<\beta\le\arcsin(A/L^2)<\beta_\alpha(L).
$$
The two separation tests survive. In particular one may start at $w_b=1$ and keep $a,c,p$ on $\Gamma$ all the way, or start at $w_p=1$ and keep $a,b,c$ on $\Gamma$ all the way.

**Proof.** Even uniformly in the weights, $\beta$ cannot approach zero. Otherwise $b,c$ coalesce in the closed exterior at distance bounded away from $O$ and $p$. The short-piece argument of §3 gives $D_p=0$, a contradiction. Thus the solution set with $t\ge0$ is compact. If no component joined the initial fiber to $t=0$, a clopen subset containing that fiber and missing $t=0$ would exist by compactness. On it the degree starting at one would have to be zero at small positive angles. This proves the claim, including for a single fixed weight.

In fact one component of the joint solution space meets all the prescribed fibers on the acute face, for all lengths in a compact band, and the true-contact face at every such length. On a clopen piece the degree on the prescribed face is constant. If the piece misses a true-contact fiber at even one length, run the preceding angle argument there to see its degree is zero. Apply §15.

This argument uses no boundary order. Independently, (8) gives the same separation tests on a marked true rhombus at every such length. The two parity calculations alone do not identify the first hit of an interior continuation with a marked hit.

<a id="s-g-17" name="s-g-17"></a>

##### 14.1. Recovering alternation on the same continuation

There is a way to put boundary order back into the continuation by combining two of its branches. For each $L$ in (1), there is a compact connected family with all the following properties.

- $a,p$ are always true. At least one of $b,c$ is true and the other is in the closed exterior. The side length is $L$ throughout.
- The family contains a placement of area $\alpha$ at the acute endpoint, and an actual inscribed rhombus on which $a,p$ alternate with $b,c$ on $\Gamma$. Alternation permits either orientation.
- Throughout, $B$ is odd, $D_a=0,D_p=1$, and $0<\beta\le\beta_\alpha(L)$. For $2q=M$ retain the limiting convention of §15.1.

There is also an exact winding normalization. Close the arc $ap$ by $[p,a]$ and take its winding $W(z)$ at $z=b,c$ from the exterior. This is well defined since $z$ stays off $[a,p]$. One may require
$$
                         W(b)=W(c)=0.                          \tag{14}
$$
At a true $z$, the outside value equals $K_{ap}(z)$ minus the indicator of $z$ on the open positive arc $ap$. This follows by using the complementary arc missing $z$, remembering that the two outside windings sum to zero. Consequently (14) is an exact restriction, and it extends across either exterior branch. For stability in a limit at a boundary point, again use the arc missing that test.

The joining set may pass through more than one true configuration, changing which of $b,c$ is in the exterior. An assertion about the first hit on a single branch would require additional information.

<a id="s-g-18" name="s-g-18"></a>

##### 14.2. An alternating count and two order tests

First count actual rhombi at fixed $L$ with alternation, (14), (9) and $B$ odd. The count is odd. Here are details since this is a different restriction from marking.

Repeat the centered kite count using alternation, (14) with $P$ in place of $p$, and $K_{cb}(O)=K_{cb}(a)=K_{cb}(P)+1$, with the test at $O$ from the $a$ side. All conditions are invariant under the centered exchange. In fact the two one-sided values differ by one, and the complementary exterior windings are negatives. On unexchanged centered pairs the condition on $K_{cb}(O)$ uses the value toward $a$, which is stable under perturbation. The model circle satisfies the tests, so the shorter-first count is odd.

Use §5 up to the $ab$ side cut, retaining these tests. Alternation still prevents collapse. The short chord misses $O$ after the centered start in the kite motion, and throughout (5). The count on the $ab$ cut is therefore odd. Increase the rhombus length from $L$ past the diameter, keeping the same tests except the parity of $B$. Since $h>q$ and $hq<1$, the short chord misses $O$. Only the $ab$ cut can change $B$. The end count proves the claim.

Now take the union of the two exterior branches of §14.1 with all the stated tests except alternation. On a true configuration put
$$
 u_b={\bf1}_{b\in(a,p)_\Gamma},\qquad
 u_c={\bf1}_{c\in(a,p)_\Gamma}.
$$
The alternating indicator is $u_b+u_c$ modulo two. On the branch with $c$ free in the exterior the bit $u_b$ stays defined. On the other branch $u_c$ stays defined. Thus on any relatively clopen part of the union the parity of the alternating true hits equals the sum of two counts on the prescribed-area end, weighted by the surviving bit of each branch.

<a id="s-g-19" name="s-g-19"></a>

##### 14.3. Why the two branches meet the required ends

For precision, on the branch with $c$ free take variables $(m,e,\beta)$ and the three true contacts $a,b,p$, with $c$ in the closed exterior. The ends are $\beta=\beta_\alpha(L)$ and the true hits of $c$. Restrict by $u_b=1$ and all the common tests. Section 14 excludes the collapsing angle. Generic transversality gives an even total number of ends, including after isolation of any clopen part of the union. Repeat with $b$ free, weighting by $u_c$. Adding proves the parity assertion of §14.2. A true configuration lying on both branches is counted with the sum of the two weights, exactly as required.

If no component met both the alternating hits and the prescribed-area end, a clopen separation of those two compact sets would contradict the odd alternating count. This proves §14.1, including after a Hausdorff limit. At a true hit $a,p$ remain distinct from $b,c$ and from each other, so the limiting alternation is genuine.

The same argument gives a connected set over a compact interval of lengths, meeting both kinds of ends at every length. On a clopen part the alternating true-hit degree is independent of $L$, by applying homotopy invariance on the actual rhombus locus. The end formula still holds there by first using regular lengths or a small perturbation in the isolated set. Use the partition argument of §15.

For example if the two true points $b,c$ both lie on the arc $ap$, the two contributions at that hit are $1+1=0$ modulo two. When only $c$ lies on the arc the second branch contributes once. This cancellation is the reason one can assert alternation without ever assigning an artificial boundary parameter to an exterior point.

<a id="s-g-20" name="s-g-20"></a>

#### 15. Regularity, connectedness and limits

For the smooth counts use independent normal perturbations of the embedding at the distinct contacts. Equivalently include a separate boundary parameter for each true point and impose two evaluation coordinates there. This gives transversality of the universal equations by independent two-coordinate variations. For a side cut or centered condition one may use the displayed constrained vertex parametrizations directly. At a side crossing the position of $O$ transverse to that side is a regular ambient coordinate. The centered pair uses two opposite evaluations in direction and radius. One may make the initial and end counts and the intervening one-dimensional counts regular simultaneously by parameter transversality, using finitely many local perturbations on each compact zero set. For quotient counts use paired charts. The exclusions in the proofs give compactness, including on sufficiently small smooth perturbations. At other levels use degree and excision on isolating neighborhoods.

For a compact solution space, every relatively clopen part has constant degree over a path connected parameter band when no zeros escape through the variable boundary. Isolate the part from its compact complement and apply homotopy invariance locally. If each component missed some required compact fiber, equality of components and quasicomponents in compact Hausdorff spaces and compactness would give a finite clopen cover by pieces missing fibers. Refining to a disjoint partition contradicts odd total degree whenever missing a fiber implies zero degree. This is the connectedness assertion used above. It gives no continuous selection.

For approximation use interior circles under a Riemann map and its Carathéodory extension, followed by dilations tending to one and small generic perturbations. With the map centered at $O$, its circles deform smoothly to a centered circle after rescaling at zero, then to an offset circle. Strict failure persists uniformly below any chosen $\alpha>A$, by compactness at positive area. The lower limit of the radial minima is at least $M$ by compactness too.

<a id="s-g-21" name="s-g-21"></a>

##### 15.1. Stability at a boundary test

Here are details for (2) in the limiting argument. For uniformly convergent parametrizations with embedded limit, pairs of boundary points tending to one point are joined by boundary arcs of diameter tending to zero. This follows from compactness of the parameter circle and injectivity of the limit. Two nearby points of a closed Jordan region can be joined locally in that region, uniformly in the approximants. Use the short straight segment between them, replacing excursions into the complementary side by small boundary arcs. For infinitely many excursions continuity follows from the same small-arc property. The statement also holds in the closed exterior.

Paths in either closed region can be perturbed to run in the corresponding open side except at prescribed ends, with arbitrarily small displacement by straightening that particular curve. In the exterior one can use a straightening to the exterior of a circle and a small radial push. This justifies the small closing paths in §3 uniformly. For (2) move each test along such short paths to a fixed nearby interior point of the limiting region, common to late approximants. Use disjoint small neighborhoods of the tests from the chord. For the two fixed interior tests, compare along a fixed interior path between them. It stays away from both segment endpoints. Equivalently close the segment using short exterior connectors to fixed exterior points and a fixed exterior path, all away from the displaced tests. Winding stability proves the claim.

Take Hausdorff limits of the compact connected families, retaining parameters. On the marked side the bounds in §§4–9 and cyclic order prevent collisions. On the distance side use §14 and the positive area wall in (10). Strict membership for positive weights follows because $t=0$ on a prescribed shape would contradict $S>A$. A prescribed pair of integers in §9 can be held fixed on a subsequence by reading it at one fixed length below $M$, where the chords stay clear of $O$ and all indices stabilize. This also works for the four labels in §6.

At $2q=M$ a chord might contain $O$, so only the limiting interpretation of (9) applies there. At actual hits in §14, $q^2\le hq\le A/2<1$, eliminating that issue. At length $M$ one may take limits from below, with no winding assertion for a side through $O$.

<a id="s-g-22" name="s-g-22"></a>

##### 15.2. Keeping the argument lift on a fixed shape

There is a refinement on the edge of (10) where $b,c$ are true. For a fixed oriented pair $c,b$ use the frame of §1, so $b=m-qJe$, $c=m+qJe$. Put
$$
 a_s=m-se,\quad p_s=m+se,\qquad
 \Psi_s=\arg\big(f(p_s)+i f(a_s)\big)-\pi/4 .
$$
Lift the argument from large $s$ in the first quadrant. This is well defined when $2qs>A$ since a zero at any greater height is forbidden. It varies continuously, including under uniform approximation with a positive area margin.

In (1), a single connected family of placements covers all shapes in a compact band and all levels
$$
             \pi/4\le\Psi_h=\eta\le3\pi/4,\qquad B\ \text{odd}.  \tag{12}
$$
At the high end $a$ is true and $p$ interior. At the low end $p$ is true and $a$ exterior. The lift is an exact real value.

**Proof.** In §10 without (9), retain only hits with $\Psi_u=3\pi/4$. On every centered pair both tests start inside at $s=1$ for strict-disk data. Thus $|\Psi_1|>3\pi/4$. Reversing the pair negates the lift. Exactly one orientation has an odd crossing count, since at large height $|\Psi_s|<\pi/4$. This counts the required true $a$ with $p$ inside. The parity over centered pairs is one.

Throughout §11 the lifted value at such triples belongs to a discrete set and is continuous, so the very same argument gives degree one with $B$ odd and that lift at the acute shape. Along the weight edge the direction of $(f(p),f(a))$ is prescribed and rotates through the indicated quadrant. Retain the indicated lift throughout by excision. This proves (12). No simultaneous restriction (9) is asserted on this edge.

<a id="s-g-23" name="s-g-23"></a>

##### 15.3. Both contact heights on exactly the same chord

The lift also gives a useful incidence result with two prescribed offsets. Use the same notation and require
$$
 m=xe-yJe,\quad 0\le x<1,\quad |y|<1,\quad q>|y|,\qquad
 (x+\sqrt{1-y^2})(|y|+\sqrt{1-x^2})\ge1.                     \tag{13}
$$
On any compact path connected subset of this offset region containing $(0,0)$, a single compact connected family of ordered pairs $c,b$ covers all the prescribed offsets. For each pair there are heights $s_1<s_2$ with
$$
 s_1\ge T=x+\sqrt{1-y^2},\qquad q\ge |y|+\sqrt{1-x^2},
$$
such that $a_{s_1},p_{s_2}$ are true contacts, $p_{s_1}$ is interior and $a_{s_2}$ exterior. On the entire open interval $a_s$ is exterior and $p_s$ interior. These are reflected segments of equal length along a single line, with $qs\ge1$ throughout. No continuous choice of the two heights is claimed.

**Proof.** The second inequality follows from disk avoidance and bracketing. At $T$ the point $a_T$ belongs to the unit circle. For strict data $f(a_T)<0$, so $\Psi_T$ lies above $3\pi/4$ or below $-\pi/4$. Keep the positive choice. At $(0,0)$ the two midpoint equations have odd parity on this choice by the centered count of §15.2. On the ordered pair annulus use the two coordinates $m\cdot e,-m\cdot Je$. Bracketing cannot fail in the indicated offset range, by the disk test, and contact collapse is excluded by the lower bound on $q$. The sign choice therefore continues with odd degree. Take a covering component as in §15.

At the limit $\Psi_T\ge3\pi/4$. Stop at the first height with lift $\pi/4$, and go back to the last with lift $3\pi/4$. Throughout the intervening interval the lift is strictly between them. This proves all assertions, including strict status at the opposite ends.

<a id="s-g-24" name="s-g-24"></a>

##### 15.4. How much area is present during the exchange

For example, follow the offsets $x=y=t$, $0\le t\le1/\sqrt2$. The left side of (13) is $1+2t\sqrt{1-t^2}$. At the last offset,
$$
                 q\ge\sqrt2,\qquad s_1\ge\sqrt2 .
$$
Both three-contact shapes have area at least four. The true remote boundary point $p_{s_2}$ is at radius greater than $\sqrt5$, since
$$
 |p_{s_2}|^2=(x+s_2)^2+y^2>(3/\sqrt2)^2+1/2=5.
$$
The mirrored intervals are not infinitesimal for a fixed curve under strict failure. With the infimum taken over all true pairs and heights with $qs\ge1$, set
$$
 \epsilon_\Gamma=\inf\max\{|f(a_s)|,|f(p_s)|\}.
$$
This number is positive. A sequence making it zero has bounded heights, since the pairs and the two nearby test points are bounded. Thus $q$ stays bounded below, and a limit would be a true rhombus of area at least two. At a height of argument lift $\pi/2$ the two signed distances are opposite with magnitude at least $\epsilon_\Gamma$. Each is 1-Lipschitz as a function of height. The two end hits therefore give
$$
                      s_2-s_1\ge2\epsilon_\Gamma .
$$
At that middle height the exterior and interior points are centers of open disks of this common radius on opposite sides of the boundary. The lower bound depends on the putative counterexample.

This identifies a precise limitation of the sign exchange. Even twice the target area along a common perpendicular line still permits the two boundary contacts to occur at different heights in the argument. The quantitative separation above is a consequence of strict failure, without an independent upper bound forcing it to vanish.

<a id="s-g-25" name="s-g-25"></a>

#### 16. What remains

The identities put several previously separate obstructions on the same configurations. The two polynomials for marked rhombi and parallelograms are projections of the same centered count. The fixed-length continuation with a true $a$ carries two integer differences right up to a four-contact rhombus. The two exterior branches together recover alternation at an actual hit. A different weight edge keeps a real argument lift and a genuine cut. Neither the full four-weight assertion nor the marked count justifies imposing every restriction simultaneously.

There are two concrete reasons the present argument stops.

1. The array $F=1$ already satisfies the symmetry and center identities. It gives $N=X_0+X_1+X_2+X_3$ and the shorter-side polynomial $X+Y$. The equal-parity quotient count can coexist with that labelled polynomial, since equal labels on the two sides occur twice in the labelled count. Thus these counting identities alone are consistent. This is a formal array, with no asserted realization by a curve.
2. In §14 the multiplier $t$ can reach zero after the angle has left the area range. For example, at $L=1.99$ the angle giving area two is about $30.33^\circ$. A hit at $20^\circ$ would have area about $1.35$. The proof gives no lower bound on the angle from the two cuts. The example illustrates the numerical gap only.

A sufficient next step would be an independent geometric estimate preventing that angle loss on even one forced continuation, or an inconsistency in the realizability of the joint winding data. I do not have either step.

**Relation to earlier work in the collection.** Sections 4–9 use the centered and parallelogram deformations of Rhombus Corner and the marking in the earlier sweep note. Sections 10–14 use the earlier interior count, the chord subdivision method of the Planar Peg Notes and the distinction between interior and exterior cuts. The lift in §§15.2–15.4 comes from the width note. The joint counting identities, relative winding continuation and fixed-length distance prescriptions are the additions developed here.

---

<a id="s-g-26" name="s-g-26"></a>

### Part II. A whole boundary arc of parallel chords

*Deforming both starting paths in the Rhombic Big Peg problem*

Let $\Gamma$ be a Jordan curve bounding $\Omega\supset B(0,1)$. Write $A$ for the supremum of areas of rhombi with all four vertices on $\Gamma$, counting all boundary orders. We assume $A<2$. The following is a further consequence of combining the two-parallel-lines argument in Rhombus Corner with the marked counts of Winding counts at a fixed side length.

**A necessary obstruction.** Choose $0<l,r<1$ with $l+r\ge\sqrt2$. In some rotated orthonormal frame there is an entire subarc of $\Gamma$ in one of the half-planes
$$
                   x\le-l,\qquad x\ge r .
$$
The ends are on its bounding line, one above the open unit disk and one below, possibly at contacts with the unit circle. The remainder of the arc is strictly in that half-plane. Every point of the arc occurs as the lower endpoint on its side in a marked boundary parallelogram
$$
 a=(u,y),\quad b=(v,z),\quad P=(v,z+H),\quad C=(u,y+H)
$$
satisfying
$$
 u\le-l,\quad v\ge r,\quad H>\sqrt{(v-u)^2+(z-y)^2}.           \tag{1}
$$
Both vertical side windings about $O$ are exactly zero. No continuity of the partner as an individual function of a point on the arc is assumed.

For example, with $l=r=1/\sqrt2$, a right-hand arc has a point at each of its abscissas with a further boundary point more than $x+1/\sqrt2$ directly above the entire arc at that abscissa. This places the further point beyond the component of $\Omega\cap\{x>r\}$ reached from the disk. Section 6 proves this assertion.

<a id="s-g-27" name="s-g-27"></a>

#### 1. The comparison count

Use a positive parametrization. For boundary points $d,f$ let $K_{df}(X)$ denote the winding of the positive arc $df$ closed by the segment back to $d$. Mark a strictly convex quadrilateral if its four vertices occur in positive order along $\Gamma$ and each side winding vanishes at the other two vertices. Write the labels as $a,b,P,C$. We impose the extra conditions
$$
                         K_{bP}(O)=K_{Ca}(O)=0 .                \tag{2}
$$
These are defined since the two vertical lines stay strictly on opposite sides of $O$. All tests are locally constant on the corresponding zero sets.

Start with generic smooth data with strict disk containment, and fix the two abscissas $-s,s$, $s=1/\sqrt2$. Rotate the frame once, taking its angle and $y,z,H$ as the four variables for the four boundary contacts in (1). Use the length inequality but initially allow all heights. Equality would give a rhombus of area $2sH\ge2$. The involution
$$
        (\theta,y,z,H)\mapsto(\theta+\pi,-z-H,-y-H,H)
$$
shifts the names by two and preserves all tests. The count on the quotient is even. Increase $s$ past the outer radius, keeping both vertical sides and (2). There is no equality wall, collision or escape to infinity.

A vertical chord straddles if its lower height is negative and its upper height positive. The count with both chords straddling is odd on the quotient. Indeed both lower heights lie strictly between $-H+s$ and $-s$ at the initial $s$, so
$$
          (2s)^2+(z-y)^2 < (2s)^2+(H-2s)^2 \le H^2 .
$$
The inequality persists for this class during a deformation of embeddings through strict disk containment to an offset circle. Marking and (2) persist. On that circle the vertical chord lengths are equal exactly when its center has zero horizontal component, giving one simple orbit. The offset is small enough that the chords straddle.

<a id="s-g-28" name="s-g-28"></a>

#### 2. The two upper contacts

The count with just one straddling chord is even on the quotient. Name that side the left one. Count with the left straddling and the right unrestricted, moving the right abscissa out past the boundary. The vertical winding conditions remain defined and the equality wall stays excluded. This labelled count is even. Both-straddling orbits have contributed twice.

Thus nonstraddling orbits have odd count. An upper and a lower chord cannot occur together since $|y-z|<H$. Choose the representative with both upper. This proves odd degree with $y,z>0$, including marking and (2). Moving the two abscissas to $-l,r$ within the stated triangular range preserves the degree. Neither lower vertex can hit height zero on its line.

For the deformation in §1 one may work with generic perturbations of dilated interior Riemann circles approaching the desired boundary. They are isotopic through curves enclosing $O$ to a circle by scaling the parameter radius to zero, using a map centered at $O$. Dilate the intermediate curves as necessary to maintain strict disk containment, and then move the center slightly. No upper bound on rhombus area is needed during this particular deformation, because the straddling estimate is strict.

In all these counts, independent perturbations at the four distinct parameters give regularity on the relevant compact zero sets. One can use four boundary parameters and eight coordinate equations. Quotient perturbations are made in disjoint pairs of charts. For the offset circle, the difference of the squared lengths is proportional to the horizontal component of the offset with nonzero coefficient, and the individual line hits are simple.

The argument applies to an odd number of turns of the frame, including a motion with returns, by homotopy of the angle loop. Offsets can vary continuously along the loop, since their parameter region is convex.

<a id="s-g-29" name="s-g-29"></a>

#### 3. Bending both paths

Choose a number $R$ exceeding twice the outer radius plus ten. In rotating coordinates take continuous paths
$$
 d_-:[0,1]\longrightarrow\{x\le-l\},\qquad
 d_+:[0,1]\longrightarrow\{x\ge r\}.
$$
Their starts are $(-l,0),(r,0)$ in the open disk and their ends $(-l,R),(r,R)$. They can depend continuously on the position round the loop of frames. The paths may cross themselves. Test the four points
$$
 a=d_-(t_-),\quad b=d_+(t_+),\quad
 P=b+(0,H),\quad C=a+(0,H)
$$
for boundary contact, retaining (1), (2) and the marking. There is odd degree for every such loop over an odd turn.

Indeed straighten the paths linearly inside their half-planes to the original vertical segments. The starts and finishes never give contacts, and the equality wall $H=|b-a|$ would give area $(v-u)|b-a|\ge2$. At zeros $H$ is bounded by the diameter, so the other end can be cut off there with slack. The degree at the straight paths is §2. This argument only requires continuity of the paths. The relative order and winding restrictions are imposed by excision on a compact open-and-closed part of the zeros.

In particular we can also use horizontal paths reaching far to the left and right and then going around the boundary in the respective half-planes to the chosen finishes. There is no requirement on an individual path to stay in $\Omega$ after it starts.

This flexibility is useful because the obstruction from a single pair of rays could be caused by isolated contacts. The ability to change either path while holding the other fixed forces a separating set.

<a id="s-g-30" name="s-g-30"></a>

#### 4. Changing one path at a time

For a fixed frame and offsets, let $B_-,B_+$ be the two projections onto $a,b$ respectively of the compact set of all marked solutions to (1), (2), with arbitrary $y,z$. Compactness follows since the strict inequality has no equality limit. Call a path on a given side free if it misses that side's projection. Such a path prevents any solution, regardless of the other path.

**Switching lemma.** Somewhere on every odd loop of frames and offsets, at least one of the two projections separates its starting point from its finish within its half-plane.

Suppose otherwise. At every parameter choose a free path on each side. Each pair remains free on a neighborhood, using the same rotating coordinates and translating horizontally by the change in offsets. This follows by compactness of possible contacts, including preservation of the marking at a limit.

Subdivide the parameter circle into short intervals each covered by one such neighborhood. Use the chosen paths there. At every change pause the rotation and offsets. Move the left path to the new left path by linear interpolation, with the old free right path fixed. Then interpolate the right paths with the new free left path fixed. Do the same at the last change back to the start. This gives a continuous loop with no solution, contradicting §3.

The argument needs independent control on the two sides. A path pair having no current solution would provide less information than a single path excluding every possible partner.

For later use this works with a compact parameter family of additional tests whenever the restricted solution set varies with closed graph, and the degree is preserved under the allowed deformations. In particular the conclusion holds on every odd loop in the steering parameters of §8 with the stated tests.

<a id="s-g-31" name="s-g-31"></a>

#### 5. Extracting a genuine arc

Suppose the right side is blocked and set $B=B_+$. This is a compact subset of $\Gamma$ in $x\ge r$. It contains a subarc with endpoints on $x=r$ on opposite sides of the disk and open part in $x>r$.

To prove the assertion reflect $B$ across $x=r$. The union with its reflection separates $(r,0)$ from the far end $(r,R)$ in the plane. Otherwise fold an avoiding path into the right half-plane. If no component of $B$ meets the line both above and below the open disk, split $B$ into disjoint compact parts containing these two line traces separately. This uses equality of components and quasicomponents in a compact space, followed by finite subcovers. Adjoin to each part its own reflection. The resulting two compacta are disjoint. One misses the upward path along the line, and the other misses the downward path followed by a detour at infinity. Neither separates the two points.

For completeness, disjoint compacta with this property cannot separate in union. Choose avoiding paths for the two sets separately. Enlarge each compactum to a union of all small closed grid squares meeting it, sufficiently fine that the enlargements are disjoint and the respective paths remain clear. If the union separates, take the finite cluster of unoccupied squares reachable by edge adjacency from the starting square. The far point is outside the grid obstruction and in the infinite cluster. The finite cluster boundary consists of edges of occupied squares and has odd winding about the start, by adding the oriented square boundaries. Take the grid offset so both tests miss grid lines. Decompose the remaining edges into closed walks. Each walk belongs to just one enlargement, so has equal windings at the two tests. Their sum cannot have unequal windings.

A component meeting both traces is a connected subset of a Jordan curve, hence contains an arc between them. Trim the arc at the last lower line hit before the first upper one. There are no intermediate line hits because the disk forbids the intervening heights. This proves the assertion, including for infinitely many contacts with the line. The left case is identical by reflection of this separation argument.

<a id="s-g-32" name="s-g-32"></a>

#### 6. A distinct component above the whole arc

Write $E$ for the right arc of §5, $X=\max_E x$ and, for $r\le x\le X$, put
$$
           Y(x)=\max\{y:(x,y)\in E\}.
$$
Then $X\ge1$ and $Y(x)\ge\sqrt{1-x^2}$ for $r\le x\le1$. Indeed the arc and the segment on $x=r$ bound a Jordan region $K$ containing the open disk cap $x>r$. The cap is connected, misses $E$ and enters the bounded side just next to $(r,0)$. For $x=1$ use a limit from below.

Let $U$ be the component of $\Omega\cap\{x>r\}$ containing that disk cap. It is confined to $K$ because it cannot cross $E$. For every $r\le x\le X$ there is a boundary point $(x,y')$ satisfying
$$
                       y'>Y(x)+x+l .                           \tag{3}
$$
Take $b=(x,Y(x))$ and its partner in (1). The other upper point $C$ has $C_x\le-l$ and $C_y>Y(x)$ since $H>|y-z|$. Both high points occur together in one marked parallelogram.

At $x=X$ the point of (3) belongs to the closure of a different component $U'$ of $\Omega\cap\{x>r\}$. Use local connectivity from the inside of a Jordan region at that point, taking a sufficiently small neighborhood in $x>r$. Its nearby interior points can be joined within that half-plane. The point lies above all of $K$ on its vertical line, so it is outside $\overline U$.

The projection of $U'$ contains $(r,X)$. Indeed $U'$ is connected, reaches arbitrarily close to $X$ in projection and approaches $x=r$ along a path in $\Omega$ toward $O$ up to first contact with that line. A single other component thus spans the horizontal range. We make no claim that this one component supplies (3) at every $x$.

<a id="s-g-33" name="s-g-33"></a>

#### 7. A sufficient condition with arbitrary depth elsewhere

For a unit normal $n$ and $0<s<1$, consider the open cap $\Omega\cap\{n\cdot z>s\}$ and its component containing the corresponding unit disk cap.

**Consequence.** If for some $1/\sqrt2\le s<1$ the open cap is connected for every direction $n$, then $A\ge2$. It even suffices that at every direction all other components stop strictly short in projection of the supremum reached by the disk component, each considered separately.

In fact §6 gives a stronger obstruction. At one direction a different component reaches at least the maximum projection $X$ of the entire separating arc, hence at least as far as the disk component. For the left arc take the outward normal pointing left and use the same vertical coordinate. The proof also works for $s<1/\sqrt2$ whenever $4s^2>A$, by starting the degree at $1/\sqrt2$ and moving the offsets to $s,s$. Thus the connected-cap condition at any $s\in(0,1)$ gives $A\ge\min(2,4s^2)$.

For example, an arbitrarily long region beyond a cap causes no difficulty if it can be reached through that same cap and no disconnected part reaches as far. One can also test visibility instead of connectivity. If for every direction and either transverse sense, at some $s<x\le1$ the top height of the entire closed region on the line of projection $x$ is at most $\sqrt{1-x^2}+x+s$, the sharp conclusion follows for $s\ge1/\sqrt2$. This is (3) applied with $l=r=s$. The tested $x$ may depend on the frame.

There is no boundary smoothness assumption in these criteria. Disconnectedness just at a limiting tangency is allowed in the necessary obstruction, since the further component need only reach $X$ in its closure.

<a id="s-g-34" name="s-g-34"></a>

#### 8. Steering the longer side

For the following extension retain the marking but drop (2). The initial quotient proof works with marking alone. Write $w=v-u$, $d=z-y$, $U=(w,d)$. Prescribe a number $\lambda\in[-1,1]$ and use the shift
$$
 P=b+\rho V,\qquad C=a+\rho V,\qquad \rho>1,
$$
$$
 V=(\lambda\sqrt{w^2-2},\ \sqrt{w^2+d^2-\lambda^2(w^2-2)}).
                                                                    \tag{4}
$$
It has length $|U|$. The case $\lambda=0$ gives the vertical construction. The whole arc conclusion persists, with these shifts replacing the vertical chords.

Indeed put $j=\lambda\sqrt{w^2-2}$ and $k=\sqrt{w^2-j^2}$. Then
$$
 \det(U,V)=w\sqrt{k^2+d^2}-dj\ \ge k^2\ge2 .
$$
For the first inequality apply Cauchy–Schwarz to $(k,j)$ and $(k,d)$. Thus no equality at $\rho=1$ is possible. At zeros $\rho$ is bounded by the diameter divided by $\sqrt2$. The positive determinant preserves strict convexity of the parallelogram, and both the path deformation and the switching proof work without change.

One can even choose $\lambda$ as a continuous function of the frame, offsets and the actual points $a,b$ in rotating coordinates. Interpolation from zero preserves the wall estimate pointwise.

For example take the constant $\lambda=1$. If the right arc is forced, then for each $(x,y)$ on it a boundary point $P$ satisfies
$$
 P_x\ge x+\sqrt{(x+l)^2-2},\qquad P_y>y+\sqrt2 .
$$
The left-arc alternative still has positive horizontal shift. Choosing $-1$ reverses that shift. The proof at one fixed steering value does not choose which side is blocked.

<a id="s-g-35" name="s-g-35"></a>

#### 9. One obstruction over all offsets

Let $Q$ be a compact convex set of allowed offsets $(l,r)$, or of triples $(l,r,\lambda)$ for (4). Use the vertical result with (2) in the first case, and marking alone in the second. In the space $\mathbb S^1\times Q$ of frames and controls, the blocked parameters have a compact connected subset projecting onto all of $Q$.

Indeed the set $B$ of parameters at which one of the path projections separates is closed. At a parameter outside it two free paths remain free nearby by the argument of §4. The complement of $B$ contains no loop with odd winding of the angle, again by §4.

Here is a proof of the connected assertion. On the complement take a continuous square root of the angle coordinate $z\in\mathbb S^1$. Choose a root in each path component and lift along paths. Independence of path follows since all loops there have even winding, and the complement is locally path connected.

If every component of $B$ missed some control fiber, compactness and clopen separation would give a finite disjoint clopen partition $B_i$ of $B$, each part missing a whole angle circle at some control. Take pairwise disjoint neighborhoods $U_i$ of these compacta, each still missing that circle. 

Section 10 gives the short parity argument that localizes the odd winding to just one part of the partition. It rules out the assumed partition even when the set of obstructed angles has intervals or infinitely many components.

<a id="s-g-36" name="s-g-36"></a>

#### 10. Localizing the sign change

For each part $B_i$ take the two open sets
$$
       U_i,\qquad (\mathbb S^1\times Q)\setminus B_i.
$$
On the first keep the usual two choices of square root of $z$. On the second use two constant sheets labelled $+1,-1$. On their overlap identify the chosen root $v$ with its ratio to the reference square root on the complement of $B$. This ratio is $+1$ or $-1$. The overlap misses every $B_j$. This constructs a two-sheeted cover.

On any angle circle, transport a sheet once around the circle. The parity of its switch is independent of the control, since circles at different controls are homotopic. It is zero for the $i$th cover by using the circle missing $U_i$.

But the sum of these parities is one. To check this, subdivide an angle circle into intervals lying in individual $U_i$ or in the complement of $B$, choosing switch points in the overlaps. On the complement use the continuous square root as reference. On a visit to $U_i$ the discrepancy on returning to this reference is exactly the switch in the $i$th cover, while all other covers have constant sheets there. Summing recovers the ordinary square-root switch around the angle circle, which is one. If the whole circle lies in one $U_i$, only that cover carries its switch. This contradiction proves §9.

Consequently either a connected subset with one fixed choice of blocked side covers the control range, or somewhere both sides are blocked at once. This follows since the left and right blocking sets are closed and cover the connected subset. The statement concerns parameters. It does not require a continuous choice of an individual arc.

<a id="s-g-37" name="s-g-37"></a>

#### 11. General boundaries and connectedness

The proof works directly with continuous degree on the original parametrization after regularizing the reference count. To spell out the stability, choose a uniform positive margin between $A$ and two, and approximate as in §2. A sequence of rhombi of area tending to two or more on the approximants would limit to four distinct contacts of at least that area on the original boundary. Thus the same wall exclusion with a slightly smaller margin holds on all sufficiently close approximants.

If an odd loop were free on the original boundary, perform the finite switching construction there. The resulting prescribed paths have no zeros satisfying the restrictions. This remains true on close approximants by compactness, since the endpoints of the paths have a uniform clearance and the contact restrictions persist at a limit. For (4) the determinant bound ensures a nondegenerate quadrilateral. The inverse boundary parameters of distinct limiting points remain distinct. For ranges with $4s^2<2$ in §7 use the strict margin over $A$ at $4s^2$. The reference odd count on the approximants is a contradiction. The extraction of the actual arcs in §5 thus applies to the original boundary.

**A single component suffices.** Take the compact configuration space of all the marked contacts in §9, recording the frame, controls and four vertices. On a relatively clopen part of this space the parity for any pair of paths over an angle loop is well defined by isolation and excision. It is unchanged when straightening the paths, varying the controls or homotoping the frame loop. In particular its value over an odd turn equals its value at the standard one-turn test. This also follows from degree invariance if the original set of solutions is infinite. Restriction to a clopen part is made on the zeros, with no regularity assumed for its boundary off the zeros.

Take a nested sequence of clopen parts of odd degree with intersection one component. To do so take refining finite clopen partitions separating all distinct components and keep an odd child at each step. Such partitions exist since a compact metric space has only countably many clopen subsets, by a countable base and compactness, and components equal quasicomponents. One may take the partitions successively generated by those subsets.

<a id="s-g-38" name="s-g-38"></a>

#### 12. Retaining an entire arc on that component

For each retained clopen part the switching lemma holds using just its possible partners. Otherwise the avoiding loop would contradict its odd degree. At a fixed parameter the two endpoint projections decrease along the nested parts. Their intersections are the projections of the limiting component by compactness. If there were two free paths for the limiting projections at a parameter, the same compact paths would already be free at some finite stage.

More generally if there were no blocking parameter for the limiting component on some odd loop, the open sets of unblocked parameters at the successive stages would form an increasing cover of that compact loop. A finite stage would suffice. Thus §9 applies to the component itself. Section 5 gives the whole arc with all partners in this one connected family. This statement allows the family to leave a given frame between different solutions. A continuous lift along the arc at one frozen frame would be stronger.

The argument still works if we attach other compact solution spaces to this one at shared four-contact configurations. Use the compact union, with common configurations identified. Take the odd component using the original contact degree and restrict each count by the inverse image of the chosen clopen part. Sections 13–15 give two applications.

In particular there is a useful distinction between being blocked at some unknown point of every trial path and having a connected family whose projection includes a full separating subarc. Here odd degree supplies the second, including a continuum of blocked parameter choices. This explains the use of switches and clopen parts together.

<a id="s-g-39" name="s-g-39"></a>

#### 13. Attaching actual rhombi

We give the connection to the preceding note explicitly. For vertical shifts one may keep (2). For general shifts (4) use marking alone. Take a control range including a vertical value. For the reference degree choose horizontal paths on the two sides, followed by detours outside the outer radius. The lower end pair is exactly
$$
                     a=(-u,0),\qquad b=(v,0),\qquad u,v\ge1 .
$$
Every such pair appears on the chosen paths in its directed frame, since $l,r<1$. The upper shift is vertical and longer than $u+v$. This is precisely the rectangle count on the $ab$ cut in §7 of the fixed-length note.

Attach the following compact sets of true quadrilaterals at common configurations, retaining the four vertex names.

1. Reverse the deformations of §7 of that note to reach the centered kites. If (2) was imposed, keep it along the motion.
2. Use the centered kite continuation of §5 to reach a rhombus whose long diagonal covers $O$, then move $O$ relatively through its triangular half to the $ab$ side. When retaining (2) use the same two nonbase side indices throughout.

All counts transfer on each clopen part, because each step is a compact one-dimensional end count or a homotopy with the same incidence equations on the shared face. For (2), check the two nonbase sides in step 1. The initial increase of the two kite legs leaves the origin strictly inside. During rotation of the translation from $(u,v)$ to $(v,u)$ both coordinates are positive, so neither side starting at $(-u,0)$ or $(0,-v)$ can pass through $O$. During the subsequent right-angle translation with visual angle in $[\pi/2,\pi]$ the perpendicular foot from $O$ onto the base is strictly between its ends. The two side lines therefore avoid $O$. In step 2, $O$ stays inside until the $ab$ endpoint.

<a id="s-g-40" name="s-g-40"></a>

#### 14. A quantitative common family

One may choose a connected family carrying the whole blocked arc in §12 and both actual rhombi of §13 by working in the enlarged union from the outset. Indeed on every odd clopen part each of these two end counts is odd. Take intersections as in §11. Alternatively choose the odd component in the union from the outset. For an arbitrary Jordan curve the same assertions follow by limits as explained below.

On the rhombus with $O$ on the side, $L\ge2$. If the half-diagonals are $h>q$ then $L^2=h^2+q^2$ and $hq<1$. Thus
$$
       h>\sqrt{2+\sqrt3},\qquad 2q<\sqrt6-\sqrt2 .
$$
The marking gives $K_{cb}(a)=1$ and $K_{cb}(p)=0$, where $p$ is the fourth vertex. The chord $cb$ misses $O$ since $q<1$. At least one of the differences between the index at $O$ and those two indices is nonzero. Thus some genuine interior gap of the short diagonal separates $O$ from at least one of the two long vertices. The perpendicular distance of either to the cut line is $h$. This assertion does not designate which vertex lies in the separated chamber.

For the transfer on arbitrary curves one can use nested clopen neighborhoods directly. Each end count identity on such a neighborhood holds by a sufficiently close generic approximation. To see this, give the clopen part and its complement disjoint open neighborhoods in the ambient compact configuration space, including parameters on each step before passage to vertex coordinates. By compactness all nearby zeros are in their union. At identified ends use the same membership test. The end counts and the initial degree are stable by excision. If an end fiber were missing on the original part, compactness would keep it missing on the approximants. This proves the required incidence on every odd part without assuming isolated true contacts on the limiting curve.

<a id="s-g-41" name="s-g-41"></a>

#### 15. Including the prescribed side lengths

For this last version drop (2) and keep marking. Let $M$ be the shortest length of a boundary chord through $O$. Fix $\sqrt2\le L\le L_1<M$ and $L^2\sin\beta\ge2$ with $0<\beta<\pi$. A single compact connected family carrying the arc conclusion with marking can be made to contain, for every such parameter, both

- an actual rhombus of side $L$ with long diagonal $ap$, and
- a parallelogram with base length $L$ and translation $\rho R_\beta(b-a)$, $\rho>1$.

In both cases $K_{ab}(O)$ is odd. The solutions at the prescribed lengths need not lie in the rotated half-planes used in the path argument.

To prove this, attach to §13 the rotations of the translation at the antipodal base and both length continuations of §§6–8 of the fixed-length note. In the parallelogram rotation the angle goes from $\pi/2$ to $\beta$, keeping the factor $\rho>1$. The base has length at least $M$, so throughout the rotation equality $\rho=1$ is forbidden by area. Now in either length continuation keep lengths at least $L$. No equality of the two side lengths of the parallelogram or equality of the two diagonals of the rhombus can occur.

On each clopen part cut just by $K_{ab}(O)$ odd. This changes only when $O$ crosses $ab$. Hence the degree at length $L$ is the antipodal degree of §13 in each problem. This argument requires no symmetry of the clopen part. Keep a nested sequence with odd degree as before. Compactness and §14 give all the stated fibers on the intersection. On the actual rhombus, marking gives $K_{ab}(p)=0$, so $[a,b]$ contains a genuine interior gap separating $p$ from $O$.

The arc assertion here retains (1) and marking in the vertical case. The additional restriction (2) is available in §§13–14. We have used separate counts for these two versions.

<a id="s-g-42" name="s-g-42"></a>

#### 16. A direct connection at one fixed length

Here is an additional consequence of the two counts. Fix $\sqrt2\le L<M$. A compact connected family of marked quadrilaterals with $|b-a|=L$ and $K_{ab}(O)$ odd contains a true rhombus of that side length and a longer parallelogram at every angle $\gamma$ with $L^2\sin\gamma\ge2$. This version allows intervening quadrilaterals that are neither rhombi nor parallelograms. It does not assert the vertical tests (2) or keep a fixed frame.

Indeed by Part I, §§7–8 the marked parallelogram count with just $K_{ab}(O)$ odd is odd. Equivalently increase the base length past the diameter and count the $ab$ cuts, as in §15. At $\beta=\arcsin(2/L^2)$ write $U=b-a$, $V=R_\beta U$. The two remaining vertices start at $C=a+(1+t)V$, $P=b+(1+t)V$, with $t>0$. Use successively the deformations
$$
 \begin{aligned}
 C&=a+(1+(1-\lambda)t)V, & P&=b+(1+t)V,\\
 C&=a+V, & P&=b+V+t(V+\lambda U),
 \end{aligned}
 \qquad 0\le\lambda\le1 .
$$
The quadrilateral is strictly convex throughout. In the positively oriented basis $U,V$, its vertices have coordinates $(0,0),(1,0),(X,Y),(0,Z)$ with $X\ge1$ and $Y,Z>0$, so all consecutive edge determinants are positive. The wall $t=0$ would give a rhombus of area two. The expansion is bounded by the height of $P$ above $ab$. Thus the degree reaches the kite with $C=a+V$ and $P=b+V+t(U+V)$.

Reduce the angle in the kite formula from $\beta$ toward zero, now allowing $t=0$. The variable $t$ remains bounded since $|U+V|\ge\sqrt2 L$. As the angle tends to zero, $b,C$ would coalesce. Cyclic order would then force either $a$ or $P$ to coalesce with them. Both are a distance at least $L$ from $b$, so this is impossible.

On any relatively clopen part of the union of these continuations, missing all $t=0$ hits makes the initial degree zero by continuation to small angle. The degree is constant over all allowed starting parallelogram angles. The partition argument in Part I, §15 gives the common component, and its uniform noncollapse gives the limit on an arbitrary Jordan curve. At a hit the area is still only $L^2\sin\gamma_{\rm hit}$, with no lower bound of two from this continuation.

*Source of this deformation.* The two displayed moves are the parallelogram-to-kite deformation of Rhombus Corner, §3. The additional step uses the marked fixed-length count and the cyclic noncollapse at the end of the angle interval.

[Return to contents](#contents) · [Next chapter](#ch-h)

---

<a id="ch-h" name="ch-h"></a>

## H. Keeping area at or above two through a fourth hit

<details>
<summary>Sections in chapter H</summary>

- [1. The result](#s-h-01)
- [2. Two degree facts and the separating cut](#s-h-02)
- [3. A connected crossing in a single frame](#s-h-03)
- [4. The common degree at the arc and length tests](#s-h-04)
- [5. The two opposite rays](#s-h-05)
- [6. A sweep with four true contacts](#s-h-06)
- [7. Prescribed lengths in the two true families](#s-h-07)
- [8. Exact area through the fourth hit](#s-h-08)
- [9. One component at exactly two](#s-h-09)
  - [9.1. Moving the radial direction](#s-h-10)
  - [9.2. A diagonal formulation on a single connected family](#s-h-11)
- [10. Connected partners for the true arcs](#s-h-12)
- [11. Putting the counts on common components](#s-h-13)
- [12. What remains](#s-h-14)

</details>

*Research supplement to Rhombus Progress, 13 December 2026*

The conjecture remains open in this argument. The new step uses opposite choices of the two starting rays from the whole-arc construction. This forces a specified side to span a disk section. One family reaches fourth contacts on both sides of the equal-length condition with area at least $3\sqrt3/2$. A second family joins the two signs at area exactly two and retains the fixed-length tests. At a hit the translation and base may differ in length.

<a id="s-h-01" name="s-h-01"></a>

### 1. The result

Let the Jordan curve $\Gamma$ bound $\Omega\supset B(O,1)$ with $O=0$. Assume the supremum $A$ of the areas of its four-contact rhombi is less than two. Write $f$ for signed distance to $\Gamma$, negative inside. Use the positively oriented parallelogram
$$
 (a,b,p,c)=(a,a+U,a+U+V,a+V),\qquad
 L=|U|,\quad H=|V|,\quad S=\det(U,V).
$$
A true vertex is a point of $\Gamma$. Write $J$ for positive quarter rotation and $R_\beta$ for rotation by $\beta$. Let $M\ge2$ be the minimum length of a boundary chord through $O$. Edges may leave the region. No cyclic order on $\Gamma$ is prescribed.

**Theorem.** There is a compact connected family $\mathcal C$ satisfying
$$
 a,b,c\in\Gamma,\qquad p\in\overline\Omega,\qquad
 S\ge2,\qquad L,H\ge\sqrt2,\qquad T_{cb}(a,p)=1.              \tag{1}
$$
The last condition gives an interior crosscut in $[b,c]$ separating $a$ from $p$. The following conclusions all hold in $\mathcal C$.

**A passage with an area margin.** A compact connected subset joins true four-contact parallelograms with $H<L$ to ones with $H>L$. Throughout this subset, in a rotating positive orthonormal frame,
$$
 \begin{aligned}
 a&=(-1/2,y), & b&=(1,z), & V&=(0,H),\\
 y&\le-\sqrt3/2, & y+H&\ge\sqrt3/2, & z&\ge0 .
 \end{aligned}                                                \tag{2}
$$
Consequently
$$
             \min(L,H)\ge\sqrt3,\qquad S=\tfrac32H
                         \ge\frac{3\sqrt3}{2}>2.              \tag{3}
$$
The subset contains equal-length configurations. At each of them $p$ is strictly interior.

**Fixed length and exact area through a fourth hit.** Fix a side length $x$ with $\sqrt2\le x<M$ and an area $2\le\alpha\le x^2$. There is a compact connected subset with this side length and exactly this area, containing a rhombus with $p$ interior and a four-contact parallelogram. It keeps the specified side, either $ab$ or $ac$, as a shortest side. For each labeling, one true component at fixed area covers all these shorter lengths. At $\alpha=2$ both signs, the equal-length crossing and the prescribed lengths can all be connected in one family of **exactly that area** (§9). Section 8 also shows that a counterexample must have a point farther than $2.929$ from $O$.

**Two families with all four contacts.** There are compact connected subfamilies $\mathcal C_+$ and $\mathcal C_-$ with all four contacts, respectively $H>L$ and $H<L$. Each meets (2). In each, every prescribed shorter length $\sqrt2\le x<M$ occurs with every prescribed angle $0<\beta<\pi$ between $U,V$ satisfying $x^2\sin\beta\ge2$. On the selected placements the shorter side from $a$ contains a genuine interior cut separating $O$ and $p$.

The family $\mathcal C_-$ also contains, for every $-1/2\le l\le1/2$, a connected set with left side at $-l$ straddling the horizontal axis and right side at
$$
               v\ge v_l=\sqrt3\sqrt{1-l^2}-l .
$$
In the moving frame the right chord goes from wholly above to wholly below the axis, with $v=v_l$ at both ends. In between there is a rectangle of width $v+l>H$ and height $H\ge2\sqrt{1-l^2}$. At $l=0$ the left side of this rectangle passes through $O$. At $l=-1/2$ the upper end gives a boundary point at distance greater than $\sqrt7$ from $O$. Section 8 improves this radius bound.

**Whole arcs and prescribed shapes.** Both four-contact families have a whole-arc obstruction with connected partners in one fixed frame, using the longer side as vertical. The equal-length locus also has a connected subfamily carrying whole arcs at area exactly two and three-contact placements at every prescribed $(x,\beta)$ above. For each prescription one can continue from an equal-length placement to a fourth contact at fixed base length and angle, keeping $H\ge L$ and $S\ge2$.

**The larger bound holds simultaneously.** For the conclusions of §§4–8 and 10 there is a connected family inside $\mathcal C$ after replacing the area threshold two by $3\sqrt3/2$ and the minimum side length $\sqrt2$ by $\sqrt3$, including in the range of prescribed shapes. The special radius estimates and the single component at exact area two in §9 use the original thresholds. The original assumption remains $A<2$. Section 11 explains why the stronger family can be chosen inside the first one.

The common family $\mathcal C$ connects these conclusions. We do not identify the individual endpoints of different subfamilies at a specified shape. Connected sets need not be paths.

**Example.** At $x=\sqrt3$ and $\beta=\arcsin(2/3)$, keeping $L=x$ gives area $2H/\sqrt3$. The fixed-length continuation starts at $H=\sqrt3$ and reaches a true parallelogram with $H>\sqrt3$. The reverse inequality is realized in the other four-contact family with $H=x$ prescribed. On (2), for comparison, $L^2=9/4+(z-y)^2\ge3$ independently of the fourth contact. This is how the larger area margin is obtained.

<a id="s-h-02" name="s-h-02"></a>

### 2. Two degree facts and the separating cut

For $b,c$ in the closed exterior and $a,p$ in the closed interior, both off $[b,c]$, close an exterior path from $c$ to $b$ by $[b,c]$. The difference of its winding numbers at $a$ and $p$ is $T_{cb}(a,p)$. Use inward limits at boundary tests. The same convention defines $B$ when $O$ is off $[a,b]$. Differences are independent of the exterior path, since a loop in the closed exterior has constant index on $\Omega$. They are locally constant on the indicated configurations. For true endpoints one can use the positive boundary arc to close the segment.

Here and below we use the justification for arbitrary Jordan curves in Part I, §§2–3 and 15–15.1 of chapter G. Briefly, subdivide the segment at exterior points including the ends of all long interior gaps. Small remaining pieces away from the tests can be closed by small exterior paths and give zero. This follows by straightening the Jordan curve by a homeomorphism. Differences add under subdivision. A single interior gap gives a nonzero contribution only if it separates the tests. This is why (1) gives an interior crosscut even when infinitely many exterior intervals occur on the line.

We use mod-two degree for compact isolated sets of zeros. A *clopen part* is a subset both open and closed relative to the solution space. It and its complement can be isolated separately. The degree on such a part is unchanged in a compact homotopy on which this separation persists.

**Antipodal count.** For $a=-\lambda e$, $b=\mu e$ with $e$ a rotating unit vector, $\lambda,\mu>0$, let $V=JU$, with $J$ positive quarter rotation. The three true contacts $a,b,c$ with $p$ interior and $T_{cb}(a,p)=1$ have odd degree. The same holds without the winding restriction.

Here is the count from Part I, §§10–13, with just the restriction needed here. First take $a=-\lambda e$, $p=\lambda e$, $b=-\mu Je$, $c=\mu Je$. On generic smooth data the number of unordered centered pairs $b=-c$ is odd. One can count on the quotient by the pair exchange, deform through embeddings enclosing $O$ to a slightly offset circle, and use its single transverse pair. No pair can collapse at $O$ during the deformation. For each pair follow the indicator that $a,p$ are both interior with $T_{cb}(a,p)=1$ as $\lambda$ increases. It starts at one by the unit index jump across the directed segment $bc$ and ends at zero. Simultaneous hits would give area $2\lambda\mu\ge2$. At a hit of $p$ exchange both pairs, which preserves the winding difference. Thus each change counts once over the two orientations. Dropping the difference test gives the other count.

Now take $b=-\mu R_\theta e$ with $\pi/2\le\theta\le\pi$ and $V=R_\gamma U$ with $\gamma=2\arctan(\mu/\lambda)$. This starts at the centered configuration. On true lower contacts $L^2\sin\gamma\ge2\lambda\mu\ge2$. At the antipodal end rotate $\gamma$ to $\pi/2$. The area stays at least two, so $p$ cannot hit and the winding restriction persists.

**Approximation.** Generic counts above and the side incidence count in §4 may be obtained by independently perturbing the boundary at the distinct true vertices. The centered exchange uses paired charts. Use smooth Jordan approximations converging as parametrized embeddings, for example interior Riemann circles followed by small dilations and generic perturbations. The approximations may be made using a Riemann map centered at $O$. Its circles, rescaled near zero, supply the deformation used in the centered pair count. Strict failure persists on sufficiently close approximants by compactness at positive area. Every fixed $L<M$ stays below the approximating chord minima. Signed distances converge uniformly on compact sets by convergence of the boundaries and stability of the inside away from them. Winding differences stabilize as well. Nearby points on the converging curves have connecting arcs of uniformly small diameter by injectivity of the limit. These arcs replace excursions to the wrong side in short connectors to interior or exterior reference points. One may then compare windings on fixed paths away from the segment ends. This permits excision on clopen parts before passing to the limit.

<a id="s-h-03" name="s-h-03"></a>

### 3. A connected crossing in a single frame

Use a circle of frames $\theta$, with lower vertices $a=(u,y)$, $b=(v,z)$ in the rotating coordinates, $u\le-s$, $v\ge s$. Denote the two faces by $F_a$ and $F_b$, where respectively $u=-s$ and $v=s$. Give each face a sign according to the ordinate $y$ or $z$. At lower contacts a face ordinate has modulus at least $s$.

**Crossing lemma.** Suppose a compact isolated zero set is given by $n-2$ continuous scalar equations in $n$ variables including these five, in a box with the circle coordinate. Its only permitted boundary faces are $F_a,F_b$, and the face signs are defined and separated from zero. If the degree on the corner $F_a^+\cap F_b^+$ is odd, a connected compact subset at one value of $\theta$ meets both signs of one face.

First use a smooth perturbation regular on every face and on the corner. The resulting compact surface has boundary with corners. Suppose each component of every frame fiber misses one sign of each face. In a given compact fiber, components equal intersections of their clopen neighborhoods. Thus each component has a clopen neighborhood missing one sign of each face. A finite disjoint clopen refinement covers the fiber. Enlarge these pieces to disjoint open neighborhoods with the same omissions. Compactness ensures that the neighborhoods cover all fibers over a sufficiently small interval about that frame.

Refine the interval cover of the circle to a finite open cover of multiplicity at most two, for instance by short overlapping intervals of a sufficiently fine subdivision. Splitting their inverse images by the disjoint neighborhoods gives a cover of the surface of multiplicity at most two. For each set choose a unit vector whose first coordinate has the sign of any $F_a$ face it meets and whose second has the sign of any $F_b$ face it meets. All conditions are open, so choose the finite list with no antipodal pair. A partition of unity now gives a nowhere zero vector field valued in the fixed plane, since at most two vectors enter each convex combination. Normalize it to a map into the circle.

The sum of its boundary degrees is zero modulo two since it extends over the surface. On each face edge the map stays in the prescribed open semicircle. At a corner it is in the intersection of the two prescribed semicircles. Homotope it on the boundary to the signed coordinate axes along edges, with a short quarter-circle turn at each corner. This is valid by convex interpolation before normalization within the prescribed half-planes. Boundary circles with no corners have degree zero. The direction $(1,1)/\sqrt2$ is crossed once at each positive-positive corner and nowhere else, a contradiction.

For continuous equations isolate the chosen zeros in a compact neighborhood with no zeros along its artificial boundary. Approximate the equations smoothly and take a small common regular value for all strata. Face signs and the corner degree persist. The perturbed compact crossing sets have a Hausdorff convergent subsequence, choosing the same crossed face and convergent frames. Their limit is connected and meets both signs on the original zero set. This also proves the lemma on each isolated clopen part. No regularity of individual frame fibers is needed.

When the lower vertices are true, the crossed projection is a connected subset of a Jordan curve contained in a closed cap. It contains an arc joining the two line contacts. Trim at the first upper line hit and the last preceding lower one. The disk excludes any other line hits in between.

<a id="s-h-04" name="s-h-04"></a>

### 4. The common degree at the arc and length tests

Write $\mathcal E$ for the compact space satisfying (1) and $H=L$. Necessarily $p$ is interior. On a clopen part of $\mathcal E$ use the degree $\nu$ of its antipodal square test in §2. The total $\nu$ is one.

Set $s=1/\sqrt2$. For vertical translation $V=(0,L)$ in a rotating frame and $u\le-s$, $v\ge s$, one has
$$
 w=v-u\ge\sqrt2,\qquad S=wL\ge2.
$$
Use the three equations $f(a)=f(b)=f(c)=0$ with $p$ interior and the winding test. The positive-positive corner degree of §3 is $\nu$ on the chosen part. Indeed the two upward vertical rays from $(-s,0),(s,0)$ may be deformed independently to the outward horizontal rays in their respective half-planes. Truncate far away and use detours outside a ball containing the curve to keep the far ends fixed. Straight interpolation in each half-plane preserves the area inequality. The starts are interior and the far ends exterior. The horizontal test is exactly the antipodal square test. Thus a part with $\nu=1$ contains the asserted frozen vertical crossing.

One can also take the acute translation
$$
 V=R_{\beta_2(L)}U,\qquad \beta_2(L)=\arcsin(2/L^2).          \tag{3a}
$$
Rotate from vertical to (3a) through the intervening angles relative to $U$, all in $(0,\pi)$. Sine is bounded below by the smaller endpoint sine. The entire rotation lies at area at least two. For (3a) the crossing lemma gives a connected crossing with area **identically two**. This works for any offsets $0<l,r<1$ with $l+r\ge\sqrt2$ by moving the two faces to $-l,r$ or by using their own starting rays.

We next compare $\nu$ with the fixed-length count. Assume $\sqrt2\le L<M$ and $0<\beta<\pi$ with $L^2\sin\beta\ge2$. Vary the base length $x$ from $L$ to past the diameter, with $V=R_\beta U$ and $|U|=x$. Use the true contacts $a,b,c$, the interior condition on $p$ and $T_{cb}(a,p)=1$. These are all in $\mathcal E$. For generic data this is a compact one-dimensional count. The parity of $B$ changes only where $O\in(a,b)$, and changes once at each transverse crossing. Every such base has length at least $M$. These crossings have degree $\nu$, since on the antipodal base the angle can be rotated to $\pi/2$ within the area bound. There is no far end. Counting ends of the portions with odd $B$ gives
$$
 \deg_2\{ |U|=L,\ V=R_\beta U,\ a,b,c\text{ true},
        \ p\in\Omega,\ T_{cb}(a,p)=1,\ B\text{ odd}\}=\nu.         \tag{4}
$$
Here length and angle specify the shape, leaving the planar position and one angle as the three variables. The cut at $O$ uses the signed transverse position of the base line, a regular ambient coordinate. The antipodal parametrization is a local chart on that cut. At fixed length $B$ is defined since $L<M$. The argument on approximants in §2 gives (4) by isolation on any clopen part for arbitrary data.

**Extending at a fixed length.** Now let $V=(H/L)R_\beta U$ with $H\ge L$ at this fixed $L,\beta$. Retain $T_{cb}(a,p)=1$, odd $B$, three true contacts and $p\in\overline\Omega$. Here
$$
                     S=LH\sin\beta\ge L^2\sin\beta\ge2 .
$$
This space is compact because $a,c$ are true. On any clopen portion missing all fourth contacts, $p$ is strictly interior. Its degree at $H=L$ must be zero by continuing $H$ past the diameter. Consequently an odd starting degree forces a component joining $H=L$ to a fourth contact. Otherwise one could separate the two compact end sets by clopen pieces and obtain degree zero at the start. This proves the fixed-length assertion on any clopen part of (1) whose restriction to $\mathcal E$ has $\nu=1$.

<a id="s-h-05" name="s-h-05"></a>

### 5. The two opposite rays

For the counts in §§5–10 assume first that the closed unit disk is strictly inside. Section 11 gives the limit, including a possible contact at $(1,0)$. In place of two upward rays in §4 take the downward ray from $(-1/2,0)$ and the upward one from $(1,0)$. Their minimum horizontal separation is $3/2$. Both starts are interior. The deformation to horizontal rays is still available in the two half-planes. Thus for $H=L$ the degree of the three true contacts, $p$ interior and $T_{cb}(a,p)=1$, on this mixed corner is $\nu$. At such a zero
$$
                       y+L>z>0,
$$
since $L>|z-y|$. In particular the left side straddles zero. The points $a,c$ are both true, so their distance is at least $\sqrt3$.

Now allow $H$ to vary, requiring $y<0<y+H$ and $z>0$. None of these three inequalities can become equality on true $a,b,c$, even as $H$ varies. They give (2) and (3). Call the compact space of such placements satisfying (1) $\mathcal F$. Its frame is determined by $V$, with upward unit vector $V/H$. Set
$$
                     \delta=H-L,\qquad t=-f(p).
$$
At $t=0$, $\delta\ne0$ by (3). The equal-length portion of $\mathcal F$ is precisely the mixed corner just counted.

**Three equal degrees.** On every clopen part of $\mathcal F$, the degrees of the following three tests coincide,
$$
 \{\delta=0,\ t>0\},\qquad
 \{t=0,\ \delta>0\},\qquad
 \{t=0,\ \delta<0\}.                                        \tag{5}
$$
Use the frame angle, $y,z,H$ as variables, the three true contacts and the fourth equation
$$
 \delta\cos\tau-t\sin\tau=0,\qquad
 \delta\sin\tau+t\cos\tau>0,\qquad
              -\pi/2\le\tau\le\pi/2 .                       \tag{6}
$$
Geometrically, $(\delta,t)$ lies on a ray rotating in the upper half-plane. In the open parameter interval $t>0$. The endpoints select the two signs at true contacts. The origin is impossible by (3), so no solution can escape through the open inequality. The true $a,c$ bound $H$. At $\tau=0$ the equation eliminates $H$ by $H=L$. At either end the fourth equation is $f(p)=0$ up to sign. This proves (5) by homotopy invariance. Only the indicated inequality and the true contacts need to be imposed near the endpoints, since (6) implies $t\ge0$ on its zeros.

There is a stronger formulation. Given any continuous $k$ on an odd clopen part of $\mathcal F$, some member of that part satisfies
$$
                       H-L=k\,\operatorname{dist}(p,\Gamma),
                         \qquad p\in\Omega.                   \tag{7}
$$
Indeed in (6) move the angle from zero to $\arctan k$ as a function of the configuration. Extend $k$ continuously to a neighborhood to form the equations. Compactness and exclusion of the origin still apply. In particular, a single component of $\mathcal F$ can be chosen to meet both true signs and every test (7) defined on the whole space, by the clopen argument in §11.

This bypasses a problem with shortening an unconstrained translation. On the two opposite rays, the entire chord $ac$ is already forced to span the disk section before we begin to shorten it. We never need to estimate a crosscut depth or to assert that the chord stays in $\overline\Omega$.

<a id="s-h-06" name="s-h-06"></a>

### 6. A sweep with four true contacts

We analyze the negative end of (5). Put $k_l=\sqrt{1-l^2}$, let $-1/2\le l\le1/2$, and use true parallelograms
$$
 \begin{gathered}
 a=(-l,y),\quad b=(v,z),\quad V=(0,H),\qquad
 y<0<y+H,\quad v\ge v_l=\sqrt3 k_l-l,\\
 H<L,\qquad T_{cb}(a,p)=1 .
 \end{gathered}                                                \tag{8}
$$
Write $w=v+l$ and $d_y=z-y$. The disk gives $H\ge2k_l$. On the entire sweep,
$$
 S=wH\ge2\sqrt3\, k_l^2\ge 3\sqrt3/2.
$$
In particular an equal-length limit is impossible. Also $L>H\ge\sqrt3$, so (8) is contained in (1).

**The end at $v=v_l$.** The right chord cannot meet the horizontal axis there, even at an endpoint. If $-H\le z\le0$, the bounds $-H+k_l\le y\le-k_l$ give $|d_y|\le H-k_l$. But
$$
 w^2=3k_l^2,\qquad
 H^2-(H-k_l)^2=2Hk_l-k_l^2\ge3k_l^2 .
$$
Thus $L^2=w^2+d_y^2\le H^2$, a contradiction. The two alternatives are $z>0$ and $z+H<0$.

At $l=1/2$, $v=1$, $z>0$ we have exactly the negative end in (5). Vary $l$ down to $-1/2$ at $v=v_l$ keeping the upper alternative. The four-contact degree stays constant by the preceding inequalities. This works on any clopen part of the true $H<L$ space in (1), since every configuration used belongs to that space.

For a fixed $l$, continue the four equations in the five variables $(\theta,y,z,H,v)$ with $v\ge v_l$. The far end is empty. The two alternatives at $v=v_l$ are the only boundary tests. An odd degree on the upper alternative forces a connected component reaching the lower one. Otherwise a clopen piece containing all upper ends and no lower ends would have odd boundary count. This is impossible by homotopy in $v$, or by regularizing on an isolating neighborhood and counting ends of compact one-manifolds.

The difference $d_y$ is positive at the upper end and negative at the lower one. At zero the configuration is a rectangle of width $w>H$. In particular at $l=0$ its width is $v>H\ge2$ and $O$ lies on the side $ac$.

At $l=-1/2$ the two vertical lines at the upper end have abscissas $1/2$ and $2$. Since $z>0$ and $H\ge\sqrt3$, the true point $p$ satisfies
$$
                  |p|^2=4+(z+H)^2>7 .
$$
The strict inequality at this end survives passage to the limit by the calculation excluding $-H\le z\le0$.

**Degree on the rectangles.** Restrict the same sweep to $d_y\ge0$. The upper end at $v=v_l$ and the rectangle slice $d_y=0$ are its only faces of zeros and do not intersect. Their degrees agree. The latter degree uses the four true contacts with $z=y$ substituted. To justify the end comparison for continuous equations, regularize in an isolating box on both faces and the interior, keeping the empty corner empty. The boundary of the resulting compact one-manifold has even cardinality. No regularity of the original rectangle family is assumed.

<a id="s-h-07" name="s-h-07"></a>

### 7. Prescribed lengths in the two true families

Let $\mathcal Y$ denote the entire compact space (1). Its true locus splits into two compact sets $\mathcal Y_+$ and $\mathcal Y_-$ according to the sign of $H-L$. For any clopen part of either set, use the degree of its corresponding end of (5) as the reference degree.

For the positive sign, on the mixed rays $H>L$ automatically gives $y+H>z>0$. Thus one may omit the straddling condition there. Bend the paths to the horizontal rays, keeping $H>L$ and all four contacts throughout. The equality wall would have area at least $(3/2)^2$. The result is the rectangle test with $O$ on the shorter base $ab$, since the translation is vertical and the lower endpoints are antipodal.

For the negative sign, §6 at $l=0$ gives exactly the rectangle test with $O$ on the shorter side $ac$. Indeed every such rectangle has $H\ge M$ and $v>H$, so the restriction $v\ge\sqrt3$ omits none. The reference degree on each clopen part therefore equals the corresponding antipodal rectangle degree for either sign.

Here is the common fixed-length calculation. Denote the short vector by $W$ and the long vector by $Z$. Use
$$
 \begin{array}{c|c|c|c}
  &W&Z& \text{test }B_W\\ \hline
 + & U & \rho R_\beta W & T_{ab}(O,p)\\
 - & V & \rho R_{-\beta} W & T_{ac}(O,p)
 \end{array}
 \qquad \rho>1 .
$$
In the negative row $Z=U$, so the order $a,b,p,c$ in the plane remains positive. Fix $\sqrt2\le x<M$ and $x^2\sin\beta\ge2$. On the antipodal short side rotate from $\pi/2$ to $\beta$ with the indicated sign. At $\rho=1$ the area would be at least $M^2\sin\beta\ge2$, so the reference degree persists.

Next increase $|W|$ from $x$ past the diameter with this angle fixed. At all contacts $S=\rho |W|^2\sin\beta\ge2$. The parity of $B_W$ changes precisely on transverse incidences of $O$ with the short side from $a$. The end count of §4 shows that the degree at $|W|=x$ with $B_W$ odd is the reference degree. At the prescribed length the side misses $O$, so this restriction is well defined. This proves the true fixed-length assertions on any clopen part with odd reference degree. The winding restriction $T_{cb}(a,p)=1$ persists through the calculation because both tested vertices are off $[b,c]$.

<a id="s-h-08" name="s-h-08"></a>

### 8. Exact area through the fourth hit

Now fix $2\le\alpha\le x^2$ and $\sqrt2\le x<M$. Take the two choices of short vector $W$ in §7. Put $W=x e$ and write
$$
 Z=d e\ \pm\ \frac{\alpha}{x}Je,\qquad
 d_0(x,\alpha)=\sqrt{x^2-\frac{\alpha^2}{x^2}},\qquad d\ge d_0 .
                                                               \tag{9}
$$
Use the plus sign for $W=U$ and the minus sign for $W=V$. Here $e$ is a unit vector and $d$ is the signed projection of the other side along the prescribed one. In either convention,
$$
 |Z|^2=d^2+\alpha^2/x^2,\qquad S=\alpha.
$$
Thus $d=d_0$ gives a rhombus and $d>d_0$ gives a longer second side. This formula simultaneously fixes one side length and the area.

**Exact-area assertion.** For each labeling there is a compact connected set of placements satisfying (1), with $|W|=x$, $S=\alpha$, $B_W$ odd and $d\ge d_0$, containing both a rhombus with $p$ interior and a true four-contact parallelogram. Moreover at each fixed $\alpha$, a single component of the true locus of that area for each labeling carries every $x$ in $[\sqrt\alpha,M)$, when that range is nonempty. All of this can be required within the common family in §1.

**The true degree.** On the antipodal short side write $W=b-a$ or $W=c-a$ as appropriate, with $|W|=h\ge M$. Keep the ratio $\rho=|Z|/h>1$ as a variable and use the following homotopy for the angle magnitude,
$$
 \beta_\lambda=\arcsin\!\left((1-\lambda)+
                        \lambda\,\frac{\alpha}{\rho h^2}\right),
                     \qquad 0\le\lambda\le1 .                 \tag{10}
$$
Formula (10) runs directly from the rectangle. Along it $S=(1-\lambda)\rho h^2+\lambda\alpha\ge\alpha$. The wall $\rho=1$ is excluded. At $\lambda=1$ the same placements are parametrized by $d>d_0(h,\alpha)$ in (9), since $\rho\mapsto\sqrt{\rho^2h^2-\alpha^2/h^2}$ is strictly increasing. Thus the antipodal short-side degree at exact area is the reference degree on the corresponding true family.

Now increase $h$ from $x$ past the diameter, using $|W|=h$ in (9) and the four true contacts. The short-side cut argument of §7 gives that same degree at $x$ with $B_W$ odd. All configurations of this last argument have exactly area $\alpha$. Restricted to any clopen part of the exact-area true space, the degree at the prescribed length equals its own antipodal degree. This proves the assertion for a common true component by the nested selection in §11. The inequalities $h\ge\sqrt\alpha$ and $|Z|>h$ may be included in this space. Even if $x=\sqrt\alpha$, true hits cannot approach $d=0$ there, as that would give the forbidden square.

**The continuation.** Fix $x,\alpha$. Use $a,b,c$ true with $p\in\overline\Omega$, the two winding tests, and $d\ge d_0$ in (9). There is no escape at large $d$ since $W,Z$ both have true ends at $a$ and either $b$ or $c$. On every clopen part, the count at $d=d_0$ equals the count of fourth contacts at $d>d_0$. Indeed on the one-dimensional count of the three contact equations, take the portion with $p$ inside. Its ends are precisely those two tests. At a fourth contact the boundary equation for $p$ gives the fourth equation in the true degree. The cut $B_W$ stays defined since $x<M$.

For continuous data the same comparison uses the three signed-distance equations regularized together with the fourth scalar function $f(p)$. Make the three equations regular also on $d=d_0$, and all four regular away from that face. The two kinds of ends are separated by compactness and the area exclusion. On the constrained compact zeros the winding labels can be imposed by disjoint isolating neighborhoods before regularizing. The end equality survives by degree stability. Therefore on a part with odd true degree some component reaches both tests. This argument does not require a monotone parameterization by $d$.

For example, at $x=\sqrt3$ and $\alpha=2$, the equal-length value is $d_0=\sqrt{5/3}$. At the true hit,
$$
          |Z|^2-x^2=d^2-\tfrac53>0,\qquad S=2 .
$$
Here the difference of the squared side lengths measures exactly what is missing. The area no longer changes during the continuation.

**An exact-area continuation of the moving chord.** For the negative labeling at $\alpha=2$ the same true component can also be made to include an upper right chord for each $l$ in §6, with the width now prescribed by $w=2/H$. To see this, at the upper end of (8) vary the width continuously from $\sqrt3\,k_l$ to $2/H$ by linear interpolation. This decreases the width since $H\ge2k_l$ and $\sqrt3\,k_l^2\ge1$. Area stays at least two, and the inequality in §6 still prevents $z=0$ at $H<L$. This gives the upper-end degree at exact area two, for every $l$.

At $l=0$, on the exact-area antipodal side $W=V$, one has $H\ge2$ and $d>d_0(H,2)$. Write $Y=-y$ and $C=y+H$. Both are at least one, so $Y\le H-1<d_0(H,2)$. Thus $z=d-Y>0$ automatically. The upper test there is exactly the antipodal test in (9). Varying $l$ with $w=2/H$ now takes place entirely at area two. Consequently its degree agrees on each clopen piece of this exact-area true space with the degree just used for all the prescribed short lengths. The component assertion follows. This also connects an exact-area branch to the moving-chord calculation without identifying any individual solution by its degree.

**A quantitative consequence.** For $0\le\xi\le1/2$ set $l=-\xi$ and $k=\sqrt{1-\xi^2}$. The upper placement just obtained has
$$
 p=(\xi+2/H,C+d),\qquad C\ge k,\quad H\ge2k,\quad
                   d>\sqrt{H^2-4/H^2}.
$$
Consequently the outer radius $R=\max_{q\in\Gamma}|q|$ satisfies
$$
 R^2>\left(\xi+\frac1k\right)^2+
                 \left(k+\sqrt{4k^2-1/k^2}\right)^2 .        \tag{11}
$$
Indeed the squared lower bound before substituting $H=2k$ expands to
$$
           1+H^2+4\xi/H+2k\sqrt{H^2-4/H^2}.
$$
This is increasing for $H\ge\sqrt3$, since $2H-4\xi/H^2>0$ and the square root increases. At $\xi=1/8$ we have $k=\sqrt{63}/8>0.9921$, $1/k>1.0079$ and $\sqrt{4k^2-1/k^2}>1.7092$ by squaring. Thus the right side of (11) exceeds $1.1329^2+2.7013^2>2.929^2$. In particular the conjecture holds for every Jordan curve enclosing the unit disk and contained in the concentric closed disk of radius $2.929$. The construction needs no upper bound on the radius.

<a id="s-h-09" name="s-h-09"></a>

### 9. One component at exactly two

The exact-area statements admit a further consolidation. Write $\mathcal X$ for (1) restricted to $S=2$ and $U\cdot V\ge0$. In fact $U\cdot V=0$ would force $L=H=\sqrt2$. We allow this possibility at a three-contact placement.

**Exact-area theorem.** Within $\mathcal C$ one can choose a single compact connected subset of $\mathcal X$ containing all the following.

- A connected set joining the two true signs $H>L$ and $H<L$ through placements with three true contacts. Throughout this set $O\in(a,c)$. Alternatively one may keep $O$ on the diagonal $ap$, as in §9.2.
- For each sign, a connected set with four true contacts covering every shorter length in $[\sqrt2,M)$. For the negative sign it also carries the upper tests in §8 at $w=2/H$.
- A connected set of rhombi with $p$ inside, carrying the whole-arc crossing at area two in §4 and placements at every $x\in[\sqrt2,M)$ with $B$ odd.
- The fixed-length, fixed-area continuations of §8 at $\alpha=2$, for either labeling.

So even the connections among these conclusions can be made at area two. As before, the individual prescribed-length continua need not be the same as a chosen subcontinuum on a face.

**First put the left chord through the center.** Use strict disk containment for the counts. In rotating coordinates set
$$
 a=(0,-Y),\quad c=(0,C),\quad H=Y+C,\qquad
 b=(2/H,z),\quad p=(2/H,z+H),\qquad Y,C,z>0 .                \tag{12}
$$
Require $a,b,c$ true, $p$ in the closed region and $T_{cb}(a,p)=1$. Then $Y,C>1$, $2/H<1$. The test $z>0$ cannot be lost at $z=0$ because $b$ would be in the disk. Also
$$
         L^2=Y^2+|b|^2+2Yz>2,\qquad S=2 .
$$
Use (6) again in the four variables $\theta,Y,C,z$. The quantities $\delta=H-L$ and $t=-f(p)$ cannot vanish together. On any clopen part of (12), the two true signs and the three-contact equality test have equal degrees. The negative true test is exactly the area-two antipodal short-side test of §8 for $W=V$, including $z>0$ as verified there. Thus the total degree is odd. At the equality test one may eliminate $z$ since $\partial L/\partial z=(Y+z)/L>0$. It is the precise three-contact rhombus test with $O\in(a,c)$ and the acute angle of area two.

<a id="s-h-10" name="s-h-10"></a>

#### 9.1. Moving the radial direction

To compare the positive true test with its short-side test, the radial direction from $a$ toward $O$ must pass from $V$ to $U$. We can do this at area two. For $0\le\lambda\le1$ use
$$
 e=\frac{(1-\lambda)V+\lambda U}{|(1-\lambda)V+\lambda U|},
 \qquad a=-Y e,\quad Y>0,\quad b\cdot e>0,\quad c\cdot e>0 .    \tag{13}
$$
Use the acute angle between $U,V$, keeping $\det(U,V)=2$. The two upper projections cannot cross zero. To see this, in the frame with upward vector $e$ write $b=(q,z_b)$ and $c=(-r,z_c)$ with $q,r\ge0$. At $z_b=0$, $z_c\ge0$, disk avoidance would give $q>1$, $Y>1$ and $r+z_c\ge|c|>1$. But then
$$
               2=q(Y+z_c)+rY>1+z_c+r>2 .
$$
The same argument applies if $z_c=0$. This calculation uses only the three true vertices. Both lengths stay strictly above $\sqrt2$ by the squared-length computation in (12). The positive true sign cannot reach equality.

For the four true equations use the direction of $U$, the two lengths and $Y$ as variables. The angle is $\arcsin(2/(LH))$, smooth near these placements. At $\lambda=1$ the positive sign has $O$ on its short side $ab$. The extra projection test on $c$ is automatic there. Indeed if the short length is $h\ge2$, the longitudinal projection of the longer side exceeds $\sqrt{h^2-4/h^2}>h-1$, whereas $Y\le h-1$. Thus all the antipodal short-side placements of §8 for the positive sign are counted. The endpoint coordinates agree by an invertible change of variables, using the positive longitudinal projection to recover the length.

Exactly the same transfer works on the equal-length test, with $p$ interior, using a single length and the three contact equations. It leads to the antipodal base test of §4 with the acute angle giving area exactly two. Conversely this antipodal acute test has odd degree by the rotation in §4. When restricting to a clopen piece of $\mathcal X$, use the acute test itself as reference, since the rotation from the square may leave $\mathcal X$.

**Restricted counts.** The whole-arc count in $\mathcal X$ uses the two bent paths directly with (3a), so its horizontal degree is the acute reference degree just obtained. For the fixed-length count (4), take the angle $\arcsin(2/h^2)$ at each running length $h$ instead of a constant angle. This stays in $\mathcal X$ and counts the same acute antipodal cuts. The two true prescribed-length counts and continuations already stay at exact area in §8 after their antipodal degrees have been established.

Consequently, on each clopen part of $\mathcal X$ the degree in (12) controls all four conclusions of the exact-area theorem. Apply the selection argument of §11 there. To obtain this inside $\mathcal C$, first restrict to each original odd clopen part of $\mathcal Y$ in §11. By (10) for the negative sign, its restriction to $\mathcal X$ has odd degree on (12). The limiting argument of §11 applies unchanged. With possible disk tangencies read the inequalities on the upper projections in (12)–(13) weakly on limiting witnesses. All lengths remain at least $\sqrt2$, and the two true signs remain distinct.

**A geometric check.** For intermediate directions in (13), $O$ lies in the triangle $abc$. The ray from $a$ is strictly between the sides and meets $[b,c]$ at positive height, after passing $O$. At $\lambda=1/2$ it points along $U+V$, so $a,p$ lie on a line through $O$. The two other vertices have opposite transverse coordinates of equal magnitude. They need not have equal heights, which would be precisely the additional equality required at a true hit.

<a id="s-h-11" name="s-h-11"></a>

#### 9.2. A diagonal formulation on a single connected family

For each fixed $\lambda$ the entire passage between the two true signs can be made subject to (13). In fact apply the rotating test (6) directly in the four variables from (13). The projection estimates work equally with $p$ interior or true. The end at either sign has odd degree on the selected clopen pieces by the radial transfer. At equality one may eliminate $H$ by $H=L$. Thus a compact connected subset with this fixed $\lambda$ joins the two true signs. Selection inside the exact-area component works separately for each $\lambda$ as in §11.

Take $\lambda=1/2$ and use coordinates with vertical direction $e$. Write
$$
 a=(0,-Y),\quad p=(0,P),\qquad
 b=(q,z_b),\quad c=(-q,z_c).
$$
The parallelogram and area equations reduce to
$$
       P=Y+z_b+z_c,\qquad q=\frac{2}{P+Y},\qquad
       H^2-L^2=(z_c-z_b)(P+Y).                              \tag{14}
$$
Thus on one connected family, $a,b,c$ are true, $p$ is in the closed region, $[a,p]$ passes through $O$, the area is exactly two, and the true placements of $p$ exhibit both strict height orders. At some placement the heights agree, necessarily with $p$ interior under strict failure.

There is a uniform bound on the transverse separation here. Let $q_*$ be the unique positive root of $q^3+q^2+q=1$, approximately $0.543689$. Then
$$
 0<q\le q_*,\qquad
 z_b,z_c\ge\sqrt{1-q_*^2},\qquad P\ge1+2\sqrt{1-q_*^2}.
$$
Indeed on strict data $Y>1$, so $q<1$ and $1/q=Y+(z_b+z_c)/2>1+\sqrt{1-q^2}$. Squaring gives $(q-1)(q^3+q^2+q-1)>0$. This excludes the isolated endpoint $q=1$ even in the limit. Positivity of the limiting $q$ follows from boundedness of the particular curve. No uniform diameter assumption is made.

For instance the inner two points in (14) are at most $2q_*<1.088$ apart in horizontal projection, while $P>2.678$. These estimates hold throughout the passage. The line and the heights can change together. This is why the opposite orders at true placements have yet to yield equality at a true placement.

<a id="s-h-12" name="s-h-12"></a>

### 10. Connected partners for the true arcs

Both antipodal rectangle tests of §7 can be bent back to the two upward rays at abscissas $-s,s$ with $s=1/\sqrt2$. For the positive sign the lower vertices are $a,b$, translation $V$ vertical. For the negative sign the lower vertices are $a,c$, translation $U$ vertical. Use a negatively oriented orthonormal frame in the latter case so the physical order $a,b,p,c$ stays positive. The winding tests always use the original orientation of the plane.

The lower horizontal separation is at least $\sqrt2$. The vertical translation is longer than the short side, hence the area is at least two and no equality is possible. There are six variables, the frame angle, four lower coordinates and the height, and four contact equations. The positive-positive corner has the reference degree. Section 3 gives a connected crossing with a frozen frame on each odd clopen part. Its lower projection contains a genuine whole boundary arc, and every point of that arc has a partner in the same connected set of true placements.

The same lemma applies to other allowed offsets in §4. The left and right alternatives may be realized at different frames for the different families.

<a id="s-h-13" name="s-h-13"></a>

### 11. Putting the counts on common components

On any clopen part $P$ of $\mathcal Y$, restrict every calculation by membership of the ordered quadruple in $P$. Section 4 assigns to it the degree $\nu$ from $\mathcal E$. The opposite-ray deformation in §5 identifies this degree with the equal-length test on $P\cap\mathcal F$. By (5) it also equals the reference degrees on $P\cap\mathcal Y_+$ and $P\cap\mathcal Y_-$. These are identities of restricted degrees because all identified ends are the same configurations. They do not require $P$ to be invariant under a relabeling.

Choose nested clopen parts of degree one whose intersection is a component $\mathcal C$. A compact metric space has only countably many clopen sets by a countable base and compactness. Refine finite partitions by those sets in succession and choose an odd child each time. Components equal quasicomponents, which proves the assertion about the intersection.

On each chosen part we can repeat this selection inside $\mathcal E$, $\mathcal F$, $\mathcal Y_+$ and $\mathcal Y_-$ using their respective degrees. For example, on the negative true set each odd piece meets (2) and by §§6–8 and 10 carries the entire sweep for each $l$, all prescribed shorter lengths and angles, and a fixed-frame crossing. A Hausdorff limit of the chosen connected crossings retains a single frame and both face signs. Likewise the limits of the connected sweeps retain the two end alternatives, which cannot meet by the inequality in §6. The true positive set has the analogous conclusions of §§7–8 and 10. On $\mathcal F$ the two true signs persist at the limit by (3). On $\mathcal E$ the crossings and all the prescribed equal-length placements persist by §4.

Taking Hausdorff limits again along the original nested parts puts all these connected subfamilies in $\mathcal C$. For each fixed $\alpha$, make the further nested selection of §8 within each odd true part by using the exact-area antipodal degree. The comparison (10) makes its total odd there. At area two in the negative labeling this also retains the upper tests of §8. On the original odd parts of $\mathcal Y$, the three-contact continuations of §§4 and 8 have odd end counts, so they pass to $\mathcal C$ in the same way. For a fixed limiting component one can check each parameter separately by a further subsequence. A single subsequence simultaneously selecting individual witnesses at uncountably many parameters is unnecessary.

**A nested family with the larger area bound.** Put $m=\sqrt3$, $\sigma=3\sqrt3/2$ and restrict (1) to $L,H\ge m$ and $S\ge\sigma$. This paragraph concerns §§4–8 and 10. All tests (2), (5) and (8) already satisfy these inequalities. The antipodal square has length at least two, so the reference degree is supported on this restricted space. The initial centered deformation is used only to compute that degree on the full antipodal test.

To pass between the opposite rays and the horizontal rays in §§5 and 7, keep $a$ in the lower left quadrant with $a_x\le-1/2$ and $b$ in the upper right with $b_x\ge1$. The remote detours and the linear deformation can both be taken there. At lower contacts,
$$
       a\cdot b\le-1/2,\qquad L^2=|a|^2+|b|^2-2a\cdot b\ge3 .
$$
Hence for $H\ge L$ the area is at least $(3/2)\sqrt3$. The negative transfer uses §6, already above this threshold.

For the arcs in §§4 and 10 use offsets $m/2,m/2$. The separation is at least $m$. For the prescribed-area crossing replace (3a) by $\arcsin(\sigma/L^2)$. For the fixed shapes use $m\le x<M$ and $x^2\sin\beta\ge\sigma$. For the exact-area continuation use $\sigma\le\alpha\le x^2$ and $h\ge\max(m,\sqrt\alpha)$ in its true space. Formula (10) remains above the new threshold. The special upper test at area two and its radius corollary are used only in the original family. The odd degree of each chosen clopen part of $\mathcal Y$ is unchanged on restriction to this smaller space because the antipodal test is unchanged. Select the nested subfamily there and take limits inside the original parts. This proves the strengthened assertion.

**The limit to a general Jordan curve.** Use the strict approximations of §2. The construction on each approximation gives the common component and the designated subcontinua. Take simultaneous Hausdorff limits for this finite list in the space of ordered quadruples, in a common compact box. Area at least two prevents collisions. In particular a true limit cannot change its indicated sign without giving the desired rhombus. The frame in (2) is recovered from $V$, and the only loss allowed in the upper condition there is $z=0$. All inequalities in (3) survive. In §6 neither end of the right chord can reach height zero at $v=v_l$, by the same length inequality for the limiting curve. For the prescribed tests $x<M$, eventually $x$ is below the approximating minima. Winding stability gives the asserted cuts. For any fixed $l$ or prescribed shape take further limits of the corresponding subcontinua within the already chosen families. This proves §1 for arbitrary Jordan curves.

<a id="s-h-14" name="s-h-14"></a>

### 12. What remains

There are two useful passages. One in (2)–(6) has a strict area margin. The other in §9 stays at area two, even through the connections to prescribed lengths. The image of a compact connected family under
$$
        (a,b,p,c)\longmapsto
                  \big(H-L,\operatorname{dist}(p,\Gamma)\big)
$$
joins the two open halves of the horizontal axis. In the first passage every configuration has area at least $3\sqrt3/2$. The desired common zero would be a rhombus. The passage keeps at least three contacts. The sweep in §6 keeps all four but has $H<L$ throughout.

Even the upper semicircle $(\cos q,\sin q)$, $0\le q\le\pi$, satisfies the formal analogue of every equation (7). For continuous $k$, the function $\cos q-k(q)\sin q$ has opposite signs at the two ends. The semicircle misses the origin. This example illustrates the limitation of the scalar test alone. It is not a geometric counterexample.

In (14) the missing coincidence is $z_b=z_c$ with $p\in\Gamma$. Equivalently on that family it is a zero height difference and zero fourth-point distance at the same placement.

For the exact-area route at $\alpha=2$, one question is whether the true-hit locus can be forced down to $d_0(x,2)$ in (9). If $x$ can vary over a compact interval, a sequence with $d-d_0(x,2)\to0$ would also suffice. Compactness would give a true rhombus of area two.

It would also suffice to join the two true signs within the four-contact locus while allowing the lines in (2) to move and keeping $S\ge2$. This connection has yet to be proved. In particular the fixed-length continuation that keeps equality of sides in Part I, §14 of chapter G is still allowed to lose angle before it hits.

For radius $r$, multiply lengths by $r$ and areas by $r^2$. The target is sharp on a circle because every rhombus inscribed in that circle is a square.

[Return to contents](#contents) · [Next chapter](#ch-i)

---

<a id="ch-i" name="ch-i"></a>

## I. A diagonal through the incenter can force small area

<details>
<summary>Sections in chapter I</summary>

- [1. Coordinates and inball](#s-i-01)
- [2. Exhausting all rhombi with a diagonal through $O$](#s-i-02)
- [3. Realizing the exact-area passage](#s-i-03)
- [4. Where the counterexample fails](#s-i-04)

</details>

*Rhombic Big Peg, 13 December 2026*

The unrestricted conjecture remains unresolved. This polygon disproves a stronger statement and tests the exact-area continuation from §9 of Rhombus Bridge.

For every $0<\varepsilon\le 1/1000$ the polygon below has a unique largest inscribed disk, the unit disk about $O$. Exactly one nondegenerate boundary rhombus has a diagonal through $O$. Its area is $7\varepsilon$. Nevertheless, the polygon realizes a connected passage at **area exactly two for every steering parameter** of the radial transfer, including the height-order reversal on the diagonal. Each such passage avoids a simultaneous fourth contact and equality of sides. A different, off-center rhombus has area greater than $3.18$.

The results are independent of any regularity or genericity assumption in the previous notes. Only boundary vertices are required, with no order restrictions.

For $\varepsilon=10^{-3}$ the same polygon gives both of the following inscriptions.

| Placement | Area | Construction |
|---|---|---|
| Diagonal through the incenter | $0.007$ | [§2](#s-i-02) |
| Off-center with $X=2.2$ | $3.180960751\ldots$ | [§4](#s-i-04) |

<a id="s-i-01" name="s-i-01"></a>

### 1. Coordinates and inball

Finite decimals in this note are exact rationals. Put
$$
 k=400/39999,\quad K=40001/39999,\quad G(x)=K-kx,\quad K^2=1+k^2.
$$
Join the following points successively along the upper boundary, then follow the reflected list in reverse along the lower boundary. Close with the vertical segment at $x=-1$.
$$
 \begin{gathered}
 (6,0),\ (5,.4),\ (3.45,.4),\ (2.5,\varepsilon),\
 (2.1,\varepsilon),\ (.74,G(.74)),\\
 (-.68,G(-.68)),\ (-.85,.8),\ (-1,.48).
 \end{gathered}
$$
The two graphs have strictly positive separation except at their common tip, so this gives a simple 17-gon. Write $g(x)$ for the upper graph. On $[.74,2.1]$ it is
$$
 g(x)=G(.74)-s(x-.74),\qquad s=\frac{G(.74)-\varepsilon}{1.36},
 \qquad .729<s<.730.
$$

On the upper boundary from $(-1,0)$ to the left end of the $G$ segment, distance from $O$ is strictly increasing. The same holds from the right end of that segment to $(6,0)$. One checks each directed segment $u$ to $v$ by $u\cdot(v-u)\ge0$, including the vertical half-edge. For example the two oblique left starts give $.0036$ and $-.85(.17)+.8(G(-.68)-.8)>0$. The long descent on the right gives $.74(1.36)-G(.74)(G(.74)-\varepsilon)>0$. The central line is tangent to the unit circle. Hence all boundary points have radius at least one and $O$ is inside.

The polygon lies in $x\ge-1$, $kx\pm y\le K$, as follows by evaluating the vertices. A disk of radius $r\ge1$ and center $(X,Y)$ in this region has $X\ge r-1$ and $kX+|Y|\le K(1-r)$. Consequently $r=1$ and $(X,Y)=(0,0)$.

<a id="s-i-02" name="s-i-02"></a>

### 2. Exhausting all rhombi with a diagonal through $O$

By reflection and relabeling we may write that diagonal as $-l e,r e$ with $e=(u,v)$, $u,v\ge0$, $u^2+v^2=1$. Write $m=(r-l)/2$. The other two vertices must be
$$
 b=m e+q(-v,u),\qquad c=m e-q(-v,u),\qquad q>0 .
$$
Thus $|b|=|c|=\rho$. The first diagonal may be either the shorter or the longer one. We make no assumption about which intervals of a line are interior.

Suppose $v>0$. Then $b_x<c_x$. The radial monotonicity just proved, together with the fact that the right endpoint of $G$ has larger radius than the left endpoint, forces $c$ to lie on $y=\pm G(x)$. Indeed if $c$ is to the left of both central endpoints the earlier radius is smaller. If it lies strictly to their right, all earlier radii are smaller, using convexity of squared radius on the central segment. Hence
$$
 |c_y|>.992,\qquad q\le\rho<1.24 .
$$
Also $\rho^2\le b_x^2+G(b_x)^2$ with equality in the analogous formula at $c$. Subtract and use $b_x<c_x$ to get
$$
                   m u=(b_x+c_x)/2\le k/K<.011.                 \tag{1}
$$

Every boundary point with nonpositive abscissa has radius less than $1.22$, by checking the left endpoint and $x=0$ on the central line and the monotone part. Thus $1\le l<1.22$, $r\ge1$ and $m>-.11$. Since $m v\le r v/2<.51$, the formula for $c$ shows $c_y<0$.

If $m<0$, then $q u>.992-.11=.882$, giving $u>.71$ and $v<.705$. But $r<l<1.22$ forces the positive endpoint to be on the central segment or its reflection, since all points strictly to its right have radius greater than $1.22$. This contradicts $rv<1.22(.705)<.992$.

If $m\ge0$, then $q u>.992$, so $u>.8$ and $v<.6$. Here $r>1.26$. Indeed if $1\le r\le1.26$ the endpoint has abscissa in $[.8,1.26]$ and
$$
       r(v+s u)\le1.26(.6+.8s)<G(.74)+.74s.
$$
The bound uses that $\sqrt{1-u^2}+su$ decreases for $u\ge.8$. This puts the point strictly below the upper graph, impossible. Now $m u>(1.26-1.22)(.8)/2=.016$, contradicting (1).

Only $v=0$ remains. The horizontal boundary points are $(-1,0),(6,0)$, whose midpoint is $(2.5,0)$. The unique perpendicular pair is $(2.5,\pm\varepsilon)$. The diagonals have lengths $7$ and $2\varepsilon$, giving the asserted area.

<a id="s-i-03" name="s-i-03"></a>

### 3. Realizing the exact-area passage

This is a construction on the actual polygon, independent of a hypothetical failure of the full conjecture. Let $0\le\lambda\le1$, $j=2\lambda-1$ and $-.4\le t\le.4$. We will have $a,b,c$ on the boundary and $p$ in the closed polygon, with $p$ true exactly at the two ends. The order in the plane is $a,b,p,c$. Use
$$
 \begin{aligned}
 a&=(-1,2n-t), & p&=(1+2m,t),\\
 b&=(m+d,n-q), & c&=(m-d,n+q),\\
 q&=G(.74)-s(m-.74), &d&=n/s.
 \end{aligned}                                                 \tag{2}
$$
The midpoint is $(m,n)$. The definitions put $b,c$ on the two sloping lines of the right-hand descent. With $U=b-a$ and $V=c-a$, impose the two scalar equations
$$
 \begin{aligned}
 D&=(1+2m)n-mt+j[(2n-t)n/s-q]=0,\\
 F&=(1+m)q+n(t-n)/s-1=0 .
 \end{aligned}                                                 \tag{3}
$$
The first equation says that $(1-\lambda)V+\lambda U$ points from $a$ toward $O$, since its first coordinate is positive. The second says $\det(U,V)=2$.

**Existence and continuity.** For $1.54\le m\le1.63$ we have $.342<q<.410$. Solve $D=0$ first in $-.26\le n\le.26$. Here $D_n\ge4.08-1.44/.729>2.10$. At $n=.26$ its minimum in $t$ occurs at $.4$ and $D\ge .26+.12m-.410>0$. The other end follows by simultaneous negation of $n,t,j$. There is a unique continuous root.

Put $A=m+jn/s$, so $1.18<A<1.99$. At the root,
$$
 n=\frac{At+jq}{1+2A},\qquad
 |2n-t|\le\frac{.4+2(.410)}{1+2(1.18)}<.364.
$$
Completing the square in the expression for $n(t-n)$ gives
$$
      -\frac{q^2}{4A(1+A)}\le n(t-n)\le t^2/4.
$$
These bounds give $F>0$ at $m=1.54$ and $F<0$ at $m=1.63$. For example, at the left end $q>.4086$ and at the right end $q<.344$. Moreover $|n_m|=|t-2n-js|/D_n<.522$, so along the root
$$
        F'(m)\le .410-2.54(.729)+.364(.522)/.729<0 .
$$
Thus (3) specifies a continuous family on the entire $(\lambda,t)$ rectangle.

**Contact and order.** The ordinate of $a$ lies strictly between $-.48$ and $.48$. Both abscissas $m\pm d$ lie in $(1.18,1.99)$, verifying the actual segments for $b,c$. Their chord is an interior crosscut because the open region between these two lines in that slab is convex. It separates $a$ and $p$, with the same $T_{cb}(a,p)=1$ convention as in Rhombus Bridge. Indeed the crosscut is a graph over its vertical coordinate, crossing the horizontal axis between the left and right tests, and the positive boundary arc from $c$ to $b$ goes around the left side. The point $p$ has abscissa in $[4.08,4.26]$, where the polygon has horizontal walls at heights $\pm.4$.

Finally
$$
             |U|^2-|V|^2=4\big[(1+m)d-(t-n)q\big].
$$
At $t=.4$ one has $D(.045)\le .045-.31(1.54)+.01395/.729+.410<0$, so $n>.045$. The bracket is at least $2.54(.045)/.730-.355(.410)>0$. At $t=-.4$ the sign reverses by symmetry. Therefore every steering parameter has both true side-length orders, with equality only where $p$ is interior. Both side lengths exceed $\sqrt2$ throughout by their horizontal components.

In particular for $\lambda=1/2$ the line $ap$ goes through $O$. This realizes the diagonal passage of §9.2 of Rhombus Bridge together with the separating cut, even though §2 excludes every large four-contact rhombus with that diagonal constraint.

<a id="s-i-04" name="s-i-04"></a>

### 4. Where the counterexample fails

An explicit off-center family survives. Take any $2.1\le X\le2.4$ and put
$$
 m=(X-1)/2,\quad q=G(m),\quad
 d=\frac{2q\varepsilon}{X+1+2kq},\quad n=kd .
$$
Use $a=(-1,2n-\varepsilon)$, $p=(X,\varepsilon)$, $b=(m+d,n-q)$ and $c=(m-d,n+q)$. Both $m\pm d$ lie in $[.54,.71]$, so $b,c$ are on the central tangent segments. The other two vertices are true as well. Their diagonals bisect and are perpendicular because $(X+1)d=2q(\varepsilon-n)$. The area is
$$
                   (X+1)q+2d(\varepsilon-n)>3.07.
$$
At $X=2.2$ it exceeds $3.18$. The line $ap$ misses $O$ by a small positive amount. This is precisely the freedom lost by requiring a diagonal through the incenter. The examples disprove the radial strengthening, and leave the original conjecture open.

[Return to contents](#contents) · [Next chapter](#ch-j)

---

<a id="ch-j" name="ch-j"></a>

## J. Opposite chords and rhombic thickness

<details>
<summary>Sections in chapter J</summary>

- [1. The covariogram](#s-j-01)
  - [1.1. The sharp inequality for convex domains](#s-j-02)
  - [1.2. A convex proof by minimizing a function of two variables](#s-j-03)
- [2. Exact cancellation in a star-shaped polygon](#s-j-04)
- [3. What counting whole segments repairs](#s-j-05)
- [4. A signed degree for two opposite sides](#s-j-06)
  - [4.1. The result](#s-j-07)
  - [4.2. Coordinates for the two chords](#s-j-08)
  - [4.3. Why the whole angle interval is available](#s-j-09)
- [5. Definition and computation of the degree](#s-j-10)
  - [5.1. A compact set of zeros](#s-j-11)
  - [5.2. The radial formula](#s-j-12)
  - [5.3. Arbitrary Jordan curves](#s-j-13)
  - [5.4. Keeping all prescriptions on one component](#s-j-14)
- [6. A connected family with a fixed direction of radial increase](#s-j-15)
  - [6.1. A crossing property of the degree](#s-j-16)
  - [6.2. From a height to a ratio](#s-j-17)
  - [6.3. The radial consequence](#s-j-18)
- [7. Consequences for star-shaped domains](#s-j-19)
  - [7.1. Two rotation tests](#s-j-20)
  - [7.2. An unbounded family that needs two different angles in (21)](#s-j-21)
- [8. A component carrying degree one far from equal side lengths](#s-j-22)
  - [8.1. The two arcs](#s-j-23)
  - [8.2. The component](#s-j-24)
  - [8.3. Orientation](#s-j-25)
- [9. Status](#s-j-26)

</details>

*Supplement to the Rhombic Big Peg notes, following Rhombus Bridge*

Let $\Gamma=\partial\Omega$ be a Jordan curve, with $B(O,r)\subseteq\Omega$.
Put $d=\sqrt{2}\,r$. For a rhombus of side length $L$ and area $S$, the target is

$$
                  \frac{S}{L}\ge d.
$$

The quotient is the altitude and equals twice the inradius. Only the four vertices have to lie on $\Gamma$. We use $J(x,y)=(-y,x)$ and measure radii from $O$.

**Main result.** If the bound fails, one sense of rotation must have the following property for every angle $\gamma$ from $\arctan(1/2)$ to $\pi/2$. There are two boundary points whose rays differ by that rotation, with the second radius longer than the first by a factor strictly greater than
$$
           \cos\gamma+\sin\gamma+\sqrt{\sin(2\gamma)}.
$$
The pairs can be found on one connected family. The proof uses a signed degree of four actual contacts (§§4–6). Section 7 uses it to prove the conjecture for a class with no bound on outer radius. Section 8 gives a limitation. The full conjecture remains open in this analysis.

<a id="s-j-01" name="s-j-01"></a>

### 1. The covariogram

Translate the entire domain through a vector $U$ and measure the area still in common. The resulting function, called the covariogram, and its restriction to a ray are

$$
  g_\Omega(U)=|\Omega\cap(\Omega+U)|,\qquad g_e(t)=g_\Omega(te),\qquad |e|=1.
$$

It is invariant under translating the domain and under reversing $U$. Rotating the domain rotates the argument. The useful scalar here is the rate of loss of overlap, $-g_e'(t)$, whenever the derivative exists.

<a id="s-j-02" name="s-j-02"></a>

#### 1.1. The sharp inequality for convex domains

Use coordinates along $e,Je$ with origin $O$. Write $w(y)$ for the length of the horizontal section at height $y$, taking it to be zero on empty sections. Convexity gives

$$
   g_e(t)=\int_{\mathbb R}(w(y)-t)_+\,dy,\qquad
   -g_e'(t)=|\{y:w(y)>t\}|\qquad (0<t<\max w).
   \tag{1}
$$

Indeed the section is an interval and $w$ is concave on the open projection interval. A level strictly below its maximum and strictly above zero has at most two points. This justifies differentiation by dominated convergence. Here and below $\max w$ means the supremum when a section of the open body does not attain it.

The disk gives $w(y)\ge 2\sqrt{r^2-y^2}$ for $|y|<r$. In particular

$$
                  -g_e'(d)\ \ge\ 2\sqrt{r^2-d^2/4}=d.
                  \tag{2}
$$

For a disk there is equality in every direction.

<a id="s-j-03" name="s-j-03"></a>

#### 1.2. A convex proof by minimizing a function of two variables

**Theorem.** A convex Jordan domain containing $B(O,r)$ has a boundary-inscribed square of side at least $d$.

First suppose the boundary is smooth and strictly convex. For $U=te$ with $0<t<\max w$, there are exactly two horizontal boundary chords of vector $U$. Write their left endpoints as $a,c$ in increasing order of height. Their right endpoints are $b=a+U$ and $p=c+U$. Then

$$
                  \nabla g_\Omega(U)=J(p-b)=J(c-a).
                  \tag{3}
$$

For the sign, the part of $\partial(\Omega+U)$ inside $\Omega$ runs from $p$ to $b$ in positive boundary orientation. Translation by a velocity $v$ changes the overlap at the rate $\int v\cdot n\,ds$ along this arc, where $n$ is the outer unit normal. The intersections are transverse since the section lengths cross the level $t$ on opposite sides of the maximum. The first variation follows by integrating the normal displacement along the arc, with endpoint errors of second order. Since $n\,ds=-J\,dz$ for positive traversal, the integral is $v\cdot J(p-b)$.

Minimize
$$
                  g_\Omega(U)+\tfrac12|U|^2
                  \qquad\text{over }|U|\ge d .
                  \tag{4}
$$
A minimum exists by coercivity. On each ray it lies strictly before the maximum section length. Indeed, as $t$ approaches that maximum from below, (1) tends to zero in absolute value by strict concavity, so (4) is increasing there and beyond. At an interior minimum the gradient vanishes. At $t=d$ the radial derivative must be nonnegative, and (2) makes it nonpositive. The tangential derivative also vanishes. Thus in either case (3) gives $c-a=JU$. The four points $a,b,p,c$ form the required square.

For general convex domains one can approximate the closed body from outside by smooth strictly convex bodies. For example, smooth its support function by convolution against nonnegative smooth approximate identities on the rotation circle, then add a positive constant tending to zero and larger than the uniform smoothing error. Averaging rotations preserves convexity, and adding the constant makes the radius of curvature strictly positive. The resulting bodies contain the original one and converge in Hausdorff distance. Their boundaries converge as well, since points strictly inside the original body are uniformly away from all the approximating boundaries. A convergent subsequence of the vertex quadruples gives a square of side at least $d$ on $\Gamma$.

<a id="s-j-04" name="s-j-04"></a>

### 2. Exact cancellation in a star-shaped polygon

Take $r=1$, $d=\sqrt2$, and $H=4d$. Define the closed polygonal region
$$
 K=[-1,1]\times[-2,2]\ \cup\
   \{(x,y):2\le |y|\le H,\quad |y|/8\le |x|\le 3|y|/8\}.
 \tag{5}
$$
Use $\Omega=\operatorname{int}K$. Four disjoint trapezoids attach to the rectangle along intervals on its top and bottom edges. The boundary is a simple polygon. A ray from the origin to a point of a trapezoid stays in it down to height $|y|=2$, then remains in the rectangle. Thus $\Omega$ is star-shaped about the center of the enclosed unit disk.

**Claim.** For $e=(1,0)$ one has $g_e'(d)=0$, even though the open overlap at $d$ is connected.

Write $s=|y|$ and let $m_s(t)$ denote the overlap length on that horizontal line. For $s<2$ its derivative at $d$ is $-1$. For $2<s<H$ the two section intervals have length $s/4<d$, so neither can meet its own translate for $t$ sufficiently close to $d$ at this fixed height. The only contribution is from the left interval translated onto the right one. It is

$$
     m_s(t)=\bigl(s/4-|t-s/2|\bigr)_+ \quad\text{locally at }t=d.
$$

It is positive at $d$ because $s/4<d<3s/4$. Its derivative is $-1$ for $2<s<2d$ and $+1$ for $2d<s<H$. All slice overlap functions are uniformly Lipschitz, by summing the at most four interval-pair contributions. Consequently

$$
            g_e'(d)=2\left(-\int_0^{2d}ds+
                           \int_{2d}^{4d}ds\right)=0.
            \tag{6}
$$

Every nonempty horizontal section of the open overlap is an interval containing $x=d/2$. This includes the joins at $s=2$, where $1/4<d/2<3/4$. The vertical segment on $x=d/2$, $-H<y<H$, connects them all.

There is a concrete square on this example. The four points $(\pm1,\pm1)$ are on the boundary. What fails is (2), including the version that keeps just the overlap component containing $U/2$. The two outer ranges of heights in (6) cancel exactly the loss on the middle range.

<a id="s-j-05" name="s-j-05"></a>

### 3. What counting whole segments repairs

Instead of testing the two ends of a segment, measure the set of starts for which the entire closed segment belongs to the open domain,
$$
 E_e(t)=|\{z:[z,z+te]\subset\Omega\}|.
$$
On a line of height $y$ write $w_j(y)$ for the lengths of the component intervals of the open section. For $t>0$ one has
$$
  E_e(t)=\int\sum_j(w_j(y)-t)_+\,dy,\qquad
  -\partial_t^+ E_e(t)=\int\#\{j:w_j(y)>t\}\,dy.
  \tag{7}
$$
Indeed, a segment stays in just one component. The right derivative follows by monotone convergence of the nonnegative loss quotients. For measurability, the sum is the length of the section of the open set of admissible starts. The count is the pointwise limit of the corresponding measurable difference quotients. Boundedness of the domain makes the integral finite for $t>0$.

The disk now implies $-\partial_t^+ E_e(d)\ge d$ for **every** Jordan domain. In (5) this derivative with its minus sign equals $4$. This repairs (2). The integral can still count several intervals at the same height, and there is no deduction of (3) from (7).

<a id="s-j-06" name="s-j-06"></a>

### 4. A signed degree for two opposite sides

The following argument counts actual parallelograms. It uses no derivatives of the boundary. Throughout §§4–7 suppose that **every** boundary-inscribed rhombus has altitude strictly below $d$. We call this strict failure. The conclusions in these sections are necessary conditions for strict failure.

Set
$$
     \alpha_0=\arctan(1/2),\qquad I=[\alpha_0,\pi/2].
$$

<a id="s-j-07" name="s-j-07"></a>

#### 4.1. The result

**Opposite-side theorem.** Prescribe $\alpha,\beta\in I$ independently. There exist four contacts $B,A,C,D$ on $\Gamma$ such that
$$
  B-A=D-C=U,\quad L=|U|>0,\quad
  V=A-C=B-D,\quad 0<|V|<L.                              \tag{8}
$$
The positive counterclockwise angles $BOA$ and $COD$ are $\alpha$ and $\beta$, respectively. The two lines parallel to $U$ lie on opposite sides of $O$. In coordinates along $U,JU$, the segment joining the midpoints of $AB,CD$ passes to the right of $O$ at height zero.

An integer degree of these configurations is independent of the two prescribed angles and is $1$ modulo $4$. A single compact connected set of them realizes every pair in $I^2$. For a continuous radial graph about $O$ the degree has an explicit winding formula in §5.2.

The order in (8) describes the geometry of the parallelogram. No order on the Jordan parametrization is used. The conclusion $|V|<L$ is strict. This is a comparison of side lengths on four genuine boundary contacts.

<a id="s-j-08" name="s-j-08"></a>

#### 4.2. Coordinates for the two chords

Translate $O$ to zero and use the positively oriented frame $e=U/L,Je$. Divide all coordinates by $L$. The vertices in (8), for now allowing either order of the two side lengths, have the form
$$
\begin{aligned}
     A&=(x-\tfrac12,h), & B&=(x+\tfrac12,h),\\
     C&=(X-\tfrac12,-k),& D&=(X+\tfrac12,-k).
\end{aligned}
$$
Here $h,k>0$ since the two positive viewing angles are less than $\pi$. Taking the dot products and determinants of the pairs of position vectors gives
$$
 x^2=\tfrac14+h\cot\alpha-h^2,\qquad
 X^2=\tfrac14+k\cot\beta-k^2.                           \tag{9}
$$
Write $q=h+k$. The squared length of $V$ in these units is
$$
                 |V|^2/L^2=(x-X)^2+q^2.                 \tag{10}
$$
The sign used to select the right side is
$$
                           xk+hX>0.                     \tag{11}
$$
Indeed the segment of midpoints crosses height zero at abscissa $(xk+hX)/q$. If this number is zero, the midpoints are on opposite rays. Each has distance at least $1/2$ from zero by (9), so $|V|\ge L$. Thus the choice (11) cannot change on $|V|<L$.

<a id="s-j-09" name="s-j-09"></a>

#### 4.3. Why the whole angle interval is available

**Geometric lemma.** If $|V|=L$ and $\alpha,\beta\in I$, one of the four normalized vertices has distance at most $q/\sqrt2$ from zero. Consequently the altitude $qL$ of the rhombus is at least $d$.

Here is a proof, including the case of unequal angles. Assume all four distances exceed $q/\sqrt2$. Interchange the rows and reflect as necessary to take $h\le k$. Then $q\le1$ and
$$
  (|x|-\tfrac12)^2+h^2>q^2/2,\qquad
  (|X|-\tfrac12)^2+k^2>q^2/2.                           \tag{12}
$$

For either row with height $u$ and midpoint abscissa $w$, if $|w|\le1/2$, then
$$
                   2u>q\sqrt{2-q^2}.                    \tag{13}
$$
For $u>1/2$ this follows from $q\sqrt{2-q^2}\le1$. Otherwise (9) gives $|w|\ge\sqrt{1/4-u^2}$. The smaller squared distance in this row is at most $1/2-\sqrt{1/4-u^2}$. Comparing with (12) and squaring gives (13).

In particular $|x|>1/2$ because $2h\le q$. Put $z=2h/q$ and $b=\sqrt{2-q^2}$. Combining (12) with $\cot\alpha\le2$ in (9) gives
$$
  |x|>\tfrac12+\tfrac q2\sqrt{2-z^2},\qquad
  2z>q+\sqrt{2-z^2}.                                    \tag{14}
$$
We claim $z>2-b$. At $z_0=2-b$ one has
$$
 (2z_0-q)^2-(2-z_0^2)
   =4[z_0(z_0-q)-(b-1)]\le0.
$$
For the inequality use $z_0-q=(b-1)(b-q)/(1+q)$ and $(2-b)b\le1$. Thus $2z_0\le q+\sqrt{2-z_0^2}$, and (14) proves the claim by monotonicity on $[0,1]$.

Now $2k=q(2-z)<qb$, so (13) forces $|X|>1/2$ too. Also $k<1/2$. The two abscissas have the same sign, since opposite signs would give $|x-X|>1$. By (9) and $0<h\le k<1/2$, both absolute values are at most $1$. Hence $\delta=|x-X|<1/2$. From (10), $q^2=1-\delta^2$. Using (12) again gives
$$
  \min(|x|,|X|)>\tfrac12+\sqrt{\tfrac14-\delta^2/2}.
$$
This is impossible, because
$$
     \delta<\tfrac12-\sqrt{\tfrac14-\delta^2/2}\le\delta
                   \qquad(0\le\delta<1/2).
$$
The last inequality follows by squaring $\sqrt{1/4-\delta^2/2}\ge1/2-\delta$. This proves the lemma, since every actual boundary radius is at least $r$.

The aperture $\alpha_0$ is sharp for this four-point calculation. In the normalized frame take $x=X>1$ and $h=k=1/2$. Both cotangents equal $2x^2$, so both angles approach $\alpha_0$ from below as $x$ decreases to $1$. All four distances exceed $1/\sqrt2$. Scaling the closest distance to $r$ gives a square of side strictly below $d$. This example concerns only the estimate from four distances.

<a id="s-j-10" name="s-j-10"></a>

### 5. Definition and computation of the degree

<a id="s-j-11" name="s-j-11"></a>

#### 5.1. A compact set of zeros

Let $f$ be any continuous defining function for $\Gamma$, negative in $\Omega$ and positive in the exterior. Signed distance works. Identify the oriented plane with $\mathbb C$. Take four radii $b,a,c,d_1$ in a common open interval $(\varepsilon,M)$ containing every boundary radius, and take $s,\tau$ on the angle circle. Set
$$
 B=b e^{is},\quad A=a e^{i(s+\alpha)},\quad
 C=c e^{i(s+\tau)},\quad D=d_1 e^{i(s+\tau+\beta)} .
$$
Use these variables in the order $(b,a,c,d_1,s,\tau)$ and take the map
$$
       \big(f(B),f(A),f(C),f(D),\,B-A+C-D\big),          \tag{15}
$$
where the last coordinate is a pair of real coordinates in positive order. Take its oriented degree at zero, restricted to $|V|<L$ and (11). This means the ordinary local Brouwer degree in an isolating neighborhood of the indicated zeros. We compute $x,h,X,k$ at zeros. The inequalities can also be extended to a neighborhood by using the same projections of the two midpoints.

No zero reaches a radial face. Since the angular gaps are in $I$, the first chord has positive length bounded away from zero. Both $h,k$ remain strictly positive by the determinants of the position vectors. There is no collision between the two rows. The geometric lemma excludes equality of side lengths under strict failure, and §4.2 excludes equality in (11) on the selected side of that comparison. Compactness therefore applies uniformly over $I^2$. Homotopy invariance gives a single integer, denoted by $\nu$. Changing the defining function by interpolation leaves the zero set on the boundary of the original domain unchanged and preserves $\nu$.

<a id="s-j-12" name="s-j-12"></a>

#### 5.2. The radial formula

First take $\alpha=\beta=\pi/2$. At a zero of the vector equation in (15) let $\omega=\arctan(a/b)$ and $\eta=\arctan(d_1/c)$. The vector directions give
$$
     \tau=\pi+\eta-\omega\quad\bmod 2\pi .
$$
The normalized midpoints are
$$
       (x,h)=\tfrac12(\cos2\omega,\sin2\omega),\qquad
       (X,-k)=-\tfrac12(\cos2\eta,\sin2\eta).
$$
Therefore (11) selects exactly $\pi<\tau<2\pi$, and on this set $|V|<L$ automatically. At $\tau=\pi$ the chords would give $C=-B,D=-A$ and hence a centered rhombus with both half-diagonals of length at least $r$. Strict failure excludes it.

If $\Gamma$ has a continuous positive radial function $\rho$ about $O$, use $f(z)=|z|-\rho(\arg z)$ on the annulus. The first four equations eliminate the radii with positive orientation. Define
$$
 W(s)=\rho(s)-\rho(s+\pi),\qquad
 Z(s)=W(s)-iW(s+\pi/2).
$$
On the lower circle $\tau=\pi$ the last vector of (15) becomes $e^{is}Z(s)$. On the upper circle $\tau=2\pi$ it becomes $2e^{is}(\rho(s)-i\rho(s+\pi/2))$. The first winding minus the second is the degree with the stated orientation. Thus
$$
         \boxed{\displaystyle \nu=\operatorname{wind}_0 Z
                                   \equiv 1\pmod 4.}      \tag{16}
$$
Indeed $Z$ never vanishes and $Z(s+\pi/2)=iZ(s)$. A continuous argument gains $\pi/2$ plus a fixed integer multiple of $2\pi$ on each quarter turn.

<a id="s-j-13" name="s-j-13"></a>

#### 5.3. Arbitrary Jordan curves

Keep the two angles equal to $\pi/2$ and the strip $\pi<\tau<2\pi$. Interpolate $f$ on the annulus to $f_*(z)=|z|-R-\epsilon\cos(\arg z)$, where $R>\epsilon>0$ and $R-\epsilon,R+\epsilon$ lie strictly between the radial faces. Choose the faces to accommodate both data sets. Write $f_u$ for the interpolation, $0\le u\le1$. At the model endpoint (16) gives $1$.

On the product of the closed strip, the four closed radial intervals and the homotopy interval, the total oriented boundary degree is zero, since (15) extends across the product. No zero can occur on a radial face or on $\tau=2\pi$. At $\tau=\pi$ the last equation eliminates $c,d_1$ by $c=b,d_1=a$, with a constant orientation sign. The only change possible in the two end degrees is therefore, up to an overall sign, the degree of
$$
      (f_u(B), f_u(A), f_u(-B), f_u(-A))                 \tag{17}
$$
in $(b,a,s,u)$. Its zeros miss all faces, including $u=0,1$. The elimination is ordinary degree reduction by an invertible linear block in the two radii, depending continuously on $s$.

The map $(b,a,s,u)\mapsto(a,b,s+\pi/2,u)$ has order four, acts freely and reverses orientation. It acts on (17) by a four-cycle, also reversing orientation. Thus its four translates contribute with equal signs. To see divisibility by four without assuming isolated zeros, approximate (17) uniformly by a smooth equivariant map, averaging a smooth approximation over the four actions. Cover the compact possible zero set by finitely many smaller charts whose four translates are disjoint for each chart. Add an independent small constant vector times a bump on each chart, equal to that vector on its smaller chart, and extend to the three translates by the action. The perturbation parameters span the target at every possible zero. A regular small choice, by Sard's theorem applied to the parameter projection of this zero manifold, makes all zeros isolated. The protected faces remain clear. The zeros now come in quadruples of equal local signs, proving the assertion for the original degree by stability.

This proves $\nu\equiv1\pmod4$ even when a ray meets the boundary many times. In particular (15) has a selected zero for every prescribed pair of angles.

<a id="s-j-14" name="s-j-14"></a>

#### 5.4. Keeping all prescriptions on one component

Let $\mathcal Z$ be the compact selected zero set including the two varying angles. On any part both open and closed relative to $\mathcal Z$ the restricted degree is constant over $I^2$. Locally in the parameter this follows by separating the two compact pieces and using degree stability. The parameter square is connected.

If every connected component missed a parameter pair, each component would have a relatively open and closed neighborhood missing that fiber. Indeed a component of a compact metric space is the intersection of its relatively open and closed neighborhoods, and the missed fiber is compact. Refine finitely many such neighborhoods to a disjoint finite partition. Each part has degree zero by its missed fiber, contrary to (16) or §5.3. This proves the connected assertion.

<a id="s-j-15" name="s-j-15"></a>

### 6. A connected family with a fixed direction of radial increase

We first separate what the two chord heights can do over the parameter square. This step will allow a choice of clockwise or counterclockwise that holds for the **whole** angle interval.

<a id="s-j-16" name="s-j-16"></a>

#### 6.1. A crossing property of the degree

Let $\mathcal Z$ be as in §5.4. Define $m_h$ to be the least possible value of $\max h$ on a compact connected subset of $\mathcal Z$ meeting both end faces of the $\alpha$ interval. Define $m_k$ in the same way using $k$ and the $\beta$ interval. These minima exist by §5.4 and compactness of the space of nonempty compact subsets in the Hausdorff metric. Connectedness and incidence with a closed face survive such limits.

**Claim.**
$$
            m_h+m_k\ \le\ \max_{\mathcal Z}(h+k)<1.      \tag{18}
$$

To prove this, we need the following fact. If two closed sets $E,F$ cover $\mathcal Z$, then either a component of $E$ meets both $\alpha$ faces, or a component of $F$ meets both $\beta$ faces.

Suppose both alternatives fail. By the compact separation argument of §5.4, split $E$ into two disjoint compact parts, one missing the upper $\alpha$ face and one missing the lower. Assign the values $-1,+1$, respectively, on these parts and prescribe $-1,+1$ on the full lower and upper $\alpha$ faces. This is consistent. Extend continuously to a function $u$ on the closed parameter and variable box. For example, use the difference of distances to the negative and positive closed sets divided by their sum. In the same manner get $v$ using $F$ and the $\beta$ faces.

Adjoin $u,v$ to (15), taking $\alpha,\beta$ as the last two variables. Interpolate these last equations to the two angle coordinates minus their respective interval midpoints. No selected zero can leave through an angle face since the corresponding sign is protected. The other boundaries are protected by §5.1, or one can work in an isolating neighborhood of $\mathcal Z$. The degree at the coordinate equations is $\nu$ by reduction, whereas $u,v$ never vanish simultaneously on $\mathcal Z$. This contradicts $\nu\ne0$.

Write $Q_*=\max_{\mathcal Z}(h+k)$. If $m_h+m_k>Q_*$, choose $Q_*-m_k<\xi<m_h$. Apply the fact just proved to the cover
$$
              E=\{h\le\xi\},\qquad F=\{k\le Q_*-\xi\}.
$$
Each alternative contradicts the definition of a minimum. Finally $Q_*<1$ follows from (10) and compactness.

<a id="s-j-17" name="s-j-17"></a>

#### 6.2. From a height to a ratio

The two radii of the upper chord have product $hL^2/\sin\alpha$ by the determinant of its position vectors. Thus for $\lambda=|B|/|A|$ the cosine law gives
$$
           h=\frac{\sin\alpha}
                   {\lambda+\lambda^{-1}-2\cos\alpha}.    \tag{19}
$$
The lower version uses $k,\beta$ and $\lambda=|D|/|C|$. The upper ratio goes clockwise from $A$ to $B$. The lower one goes counterclockwise from $C$ to $D$. Whether each ratio exceeds one is determined by the signs of $x,X$.

Here is a sign check. In the selected configurations one always has $x>-1/2$ and $X>-1/2$. For instance, if $x\le-1/2$, (10) and (11) would force $0<X<1/2$ and $k<h$, hence $k<1/2$. Then $X\ge\sqrt{1/4-k^2}$ by (9). It follows that
$$
 (x-X)^2+(h+k)^2>
 \big(\tfrac12+\sqrt{\tfrac14-k^2}\big)^2+4k^2
 =\tfrac12+\sqrt{\tfrac14-k^2}+3k^2\ge1.
$$
For the last inequality use $\sqrt{1/4-k^2}\ge1/2-2k^2$. This contradicts (10) and (8). The other sign is identical.

If $\alpha\le\pi/4$, then (9) and $0<h<1$ imply $|x|>1/2$, so $x>1/2$. The corresponding assertion holds for $X$ when $\beta\le\pi/4$.

<a id="s-j-18" name="s-j-18"></a>

#### 6.3. The radial consequence

For a sign $\sigma\in\{+1,-1\}$ and a positive angle $\gamma$, a directed pair means $P,Q\in\Gamma$ with $\arg Q=\arg P+\sigma\gamma$ modulo $2\pi$. Radii are measured from $O$.

**Theorem.** Under strict failure there is a single sign $\sigma$ and a compact connected family of directed pairs realizing every $\gamma\in I$, such that every pair in the family satisfies
$$
       \boxed{\displaystyle
       \frac{|Q|}{|P|}
         > B(\gamma):=\cos\gamma+\sin\gamma+\sqrt{\sin(2\gamma)}.}
                                                               \tag{20}
$$

Indeed, (18) gives either $m_h<1/2$ or $m_k<1/2$. In the first case use the minimizing connected subset for $m_h$. On it $x^2\ge1/4-h^2>0$, and $x>0$ at the $\alpha_0$ face. Thus $x>0$ throughout. Take $(P,Q)=(A,B)$ with $\sigma=-1$. In (19), $\lambda>1$ and $h<1/2$ imply $\lambda+\lambda^{-1}>2(\cos\alpha+\sin\alpha)$. Solving the quadratic gives (20). In the second case use $(C,D)$ and $\sigma=+1$. Taking the continuous image gives the claimed connected family.

For reference, the factors at four angles are
$$
\begin{array}{c|c}
 \gamma & B(\gamma)\\ \hline
 \arctan(1/2) & \sqrt5\\
 \pi/4 & 1+\sqrt2\\
 \pi/3 & (1+\sqrt3)/2+\sqrt{\sqrt3/2}\\
 \pi/2 & 1
\end{array}
$$

At the quarter turn the inequality is still strict. The sign in (20) is chosen once. A rotation that obstructs the clockwise family and a different rotation that obstructs the counterclockwise family suffice to rule out strict failure.

<a id="s-j-19" name="s-j-19"></a>

### 7. Consequences for star-shaped domains

<a id="s-j-20" name="s-j-20"></a>

#### 7.1. Two rotation tests

For any Jordan curve define
$$
 M_\sigma(\gamma)=
 \max_{\substack{P,Q\in\Gamma\\
      Q/|Q|=e^{i\sigma\gamma}P/|P|}}\frac{|Q|}{|P|}.
$$
All denominators are positive and every ray from $O$ meets $\Gamma$. When the curve is a continuous radial graph this is just the maximum of $\rho(\theta+\sigma\gamma)/\rho(\theta)$.

**Sufficient condition.** If there are $\gamma_+,\gamma_-\in I$ with
$$
     M_+(\gamma_+)\le B(\gamma_+),\qquad
     M_-(\gamma_-)\le B(\gamma_-),                      \tag{21}
$$
then there is an inscribed rhombus of altitude at least $d$. This is the contrapositive of (20).

There is a second test allowing a trade between the two factors. For $\alpha,\beta\in[\alpha_0,\pi/4]$, the criterion is as follows. If
$$
 \frac{\sin\alpha}
 {M_-(\alpha)+M_-(\alpha)^{-1}-2\cos\alpha}
 +
 \frac{\sin\beta}
 {M_+(\beta)+M_+(\beta)^{-1}-2\cos\beta}
 \ \ge\ 1,                                              \tag{22}
$$
the same conclusion follows. Indeed at these angles (11) and the sign check give $x,X>1/2$, so the two ratios in (19) exceed one. Replacing them by their respective maxima can only decrease the sum $h+k$, which must be strictly less than one on the parallelogram supplied by §4.1.

All these implications concern the disk center $O$. If the domain has a different star center, the definition using all boundary pairs at $O$ still applies.

<a id="s-j-21" name="s-j-21"></a>

#### 7.2. An unbounded family that needs two different angles in (21)

The following radial graphs have arbitrarily large ratio of outer radius to minimum radius. They satisfy (21), although no single angle satisfies both inequalities of (21). They have no rhombus centered at $O$.

Use angle units of $15^\circ$, so $u=12\theta/\pi$ has period $24$. On the residues modulo $24$, let $n_j$ be the fewest steps from $0$ to $j$ using the two directed steps $+3,-4$. These generate all residues. In order from $0$ to $23$ the values are
$$
 (0,5,3,1,5,4,2,6,4,3,7,5,\ 3,8,6,4,2,7,5,3,1,6,4,2).
$$
They can be checked by starting with $0$ and adjoining the two successors of every newly reached residue at each stage. Let $N(u)$ interpolate the values linearly and periodically. For $T\ge2$, take
$$
 F_T(\theta)=N(u)+T\,\operatorname{dist}(u,\mathbb Z)
                         +\tfrac1{16}\cos\theta,\qquad
 \rho_T(\theta)=2^{F_T(\theta)-\min F_T}.                 \tag{23}
$$

Adding one allowed step increases $N$ by at most one, including between knots by linear interpolation. The distance term is unchanged. Therefore
$$
       M_+(\pi/4),\ M_-(\pi/3)\le2^{9/8}
                    <\min\{B(\pi/4),B(\pi/3)\}.
$$
Hence (21) supplies a rhombus of altitude at least $\sqrt2$ in the unit normalization. The outer radius diverges as $T$ increases, by comparison of a half-integer with $u=0$.

To see why one angle would not suffice, take $\gamma\in I$ and let $j$ be a nearest integer to $v=12\gamma/\pi$, so $2\le j\le6$. At least one sign $\sigma$ has $n_{\sigma j}\ge2$, since the only one-step residues are $3$ and $-4$. Writing $\eta=|v-j|\le1/2$, we have
$$
 N(\sigma v)+T\eta\ge 2(1-\eta)+T\eta\ge2 .
$$
Starting from angle zero gives $M_\sigma(\gamma)\ge 2^{15/8}>1+\sqrt2\ge B(\gamma)$.

Finally, $n_j-n_{j+12}=\pm3$ at every knot. Consequently the unperturbed difference $N(u)-N(u+12)$ on a unit interval either stays at $\pm3$ or has absolute value $3|1-2\{u\}|$, where $\{u\}$ denotes fractional part. A zero of $F_T(\theta)-F_T(\theta+\pi)$ must occur in the latter case. If there were zeros at both $\theta$ and $\theta+\pi/2$, their fractional parts in the variable $u$ would agree. The cosine terms would force $|\cos\theta|=|\sin\theta|$, making $u$ an integer. At an integer the difference of magnitude $3$ cannot be canceled by a perturbation of size at most $1/8$. The two perpendicular antipodal pairs required by a centered rhombus are thus impossible.

<a id="s-j-22" name="s-j-22"></a>

### 8. A component carrying degree one far from equal side lengths

The following test explains why even a connected set carrying a nonzero degree can fail to reach a rhombus. It also separates the sign of the count from the size of the ratio $|V|/L$.

**Example.** For each $T\ge100$ there is a continuous radial graph with minimum radius $1$ and no centered rhombus, having an isolated component of the selected parallelogram space over $I^2$ with exactly one configuration for every pair of prescribed angles. Its local degree is $+1$ throughout, and
$$
                 |V|/L<2.02/(T-4).                     \tag{24}
$$
The curve has a large square elsewhere.

<a id="s-j-23" name="s-j-23"></a>

#### 8.1. The two arcs

Use complex coordinates. Let $u=1/100$ and $R=1+u$. Start from the circle with center $u$ and radius $R$. At polar angles $|\theta|\ge 1/5$ in $[-\pi,\pi]$ keep that radial graph. Around the positive axis use the arc
$$
                    T+2e^{i\omega},\qquad |\omega|\le1.2
$$
with angles in radians. Its polar angle increases since $T\cos\omega+2>0$, and has absolute value below $0.021$. Join the radial values linearly in the remaining angular intervals. The graph is even and decreases strictly on $[0,\pi]$, with minimum $1$. The only equal-radius antipodal directions are vertical, so there is no centered rhombus. The four points $u+R e^{i(\pi/4+j\pi/2)}$, $0\le j\le3$, lie on the retained circle and form a square of side $\sqrt2 R$.

<a id="s-j-24" name="s-j-24"></a>

#### 8.2. The component

Take $z,w$ in $[\alpha_0-0.04,\pi/2+0.04]$. Put $m=(z-w)/2$, $\ell=(z+w)/2$, $g=\sqrt{4-R^2\sin^2\ell}$ and set
$$
\begin{aligned}
 A&=u+Re^{iz}, & C&=u+Re^{-iw},\\
 B&=T+e^{im}(g+iR\sin\ell),&
 D&=T+e^{im}(g-iR\sin\ell).
\end{aligned}                                           \tag{25}
$$
The identity $B-D=A-C$ holds exactly. The two near points are on the retained circle, since their arguments differ from $z,-w$ by less than $0.011$ as estimated below. For the far arc, $|m|<0.595$ and $\arcsin(R/2)<0.53$, so the angles about $T$ lie strictly inside the retained range. Also $|A-C|\le2R$, while $L=|B-A|\ge T-2-(u+R)>T-4$, proving (24).

Write the actual viewing angles as
$$
   (\arg A-\arg B,\ \arg D-\arg C)=(z,w)+E(z,w),
$$
with principal arguments. Then $\|E\|_\infty<0.04$ and $E$ is Lipschitz with constant below $0.05$ in the maximum norm. Indeed the near errors are arguments of $1+(u/R)e^{\pm iz}$ or the corresponding expression with $w$. They have magnitude below $0.011$ and derivative of magnitude at most $u/(R-u)=0.01$. For the far terms the magnitude is below $0.021$. Their arguments about $T$ are $m\pm\arcsin(R\sin\ell/2)$, with Lipschitz constants at most $1+R/\sqrt{4-R^2}$. Passing to polar arguments about zero multiplies this bound by at most $2/(T-2)$.

For every $(\alpha,\beta)\in I^2$, the map $(z,w)\mapsto(\alpha,\beta)-E(z,w)$ is a contraction into the interior of the indicated square. Its unique fixed point depends continuously on the angles. The selection (11) holds at equal angles by symmetry and throughout by connectedness and (24).

The graph of fixed points is relatively open in the selected zero set. Locally $A,C$ must stay on the near arc, so they determine $z,w$. The vector $B-D=A-C$ determines the midpoint of $B,D$ relative to $T$ up to sign, since the midpoint is perpendicular to that vector and has length $g$. The sign in (25) is locally fixed. Thus all nearby solutions are the fixed points just constructed. Compactness also makes the graph relatively closed. It is a connected component.

<a id="s-j-25" name="s-j-25"></a>

#### 8.3. Orientation

Its local degree can be computed at $\alpha=\beta=\pi/2$, varying $u$ to zero with $R=1+u$. All estimates and local isolation persist. At $u=0$ symmetry gives $m=0$ and $\ell>\pi/2$. Take the two polar angles of $B,C$ as variables, a positive change from $(s,\tau)$. The derivatives of $B,D$ with respect to their own polar angles are respectively
$$
          \eta(-\sin\ell,g),\qquad \eta(\sin\ell,g),
          \qquad \eta=\frac{|B|^2}{Tg+4}>1 .
$$
This follows by differentiating the far circle in its own angular parameter and dividing by the polar angular speed. The inequality uses $|B|^2=T^2+2Tg+4$. After eliminating the radii, the two columns of the derivative of $B-A+C-D$ are
$$
     ((1-\eta)\sin\ell,\ \eta g-\cos\ell),\qquad
     ((1-\eta)\sin\ell,\ \cos\ell-\eta g).
$$
The determinant is positive. Hence the component contributes $+1$ at every prescription. Moreover, at the right-angle prescription this is the entire signed total from (16). Indeed the sign of $W(s)$ is the sign of $\cos s$ by strict radial decrease, so $Z(s)$ can be deformed linearly to $e^{is}$ without crossing zero. Formula (16) at that prescription requires only absence of a centered rhombus.

<a id="s-j-26" name="s-j-26"></a>

### 9. Status

The covariogram proves the sharp bound in the convex case. Under strict failure, the degree in (15) survives independent changes of the two viewing angles for arbitrary Jordan curves. Its crossing property gives the tests (21) and (22). In particular a hypothetical counterexample has to exhibit a connected family of large changes of radius with one fixed sense of rotation.

The remaining step is to force equal sides at sufficient altitude, or to derive an incompatible constraint on the rest of the boundary. Section 8 shows why continuing just the component carrying the degree need not accomplish this. The general star-shaped case and the unrestricted conjecture remain unresolved by these arguments.

[Return to contents](#contents) · [Next chapter](#ch-k)

---

<a id="ch-k" name="ch-k"></a>

## K. Sharp thickness for disk-centered star-shaped domains within radius $3.60r$

<details>
<summary>Sections in chapter K</summary>

- [1. What the existing proofs give](#s-k-01)
- [2. A degree with two component labels](#s-k-02)
- [3. Balancing the directed graph](#s-k-03)
- [4. Steering the angular gap](#s-k-04)
- [5. An odd row of large angular width](#s-k-05)
- [6. From a high row back to genuine rhombi](#s-k-06)
- [7. Excluding distinct intervals at outer radius 3.60](#s-k-07)
- [8. Radial segments and limits](#s-k-08)

</details>

<a id="s-k-01" name="s-k-01"></a>

### 1. What the existing proofs give

A disk centered at $O$ and a point $S$ of star-shapedness are separate data. In this chapter the radial reduction requires $S=O$. For example, an inball inside one end of a long tapered region need not have its center in the star kernel. In F the access tests work without a continuous radial parametrization.

For a star domain about the unit disk center, F §10 gives
$$
 A\ge\max_{t\in[\pi/8,\pi/4]}4\cos^2 t\sin t
 =\frac{8}{3\sqrt3}.
$$
In particular a sequence of this kind cannot disprove the weak conjecture. F also gives the sharp area conclusion when the prescribed kernel contains the concentric disk of radius $0.205$. The radial-gain conditions of J apply to thickness, hence also to area failure.

Here is another derivation of the first bound, useful for separating a radial obstruction from a size obstruction. First take a continuous radial graph. Set $B=b e^{i\theta}, A=a e^{i(\theta+\alpha)}$, $U=B-A$, $L=|U|$ and use $V$ of length $L$ with $\det(U,V)>0$. Let $C=A+V$ and $P=B+V$. Uppercase $A$ here is a vertex.

The unmarked antipodal count in H §2 has odd degree for $A,B,C$ on the boundary and $P$ interior. At $\alpha=\pi$ take $V=iU$ and decrease $\alpha$ to $\arccos(-1/3)$. Then turn $V$ to $Le^{i\theta}$. Throughout the first motion $L^2\ge 2(1-\cos\alpha)$, and on the second motion the least determinant occurs at an endpoint. At the radial endpoint it is
$$
 aL\sin\alpha\ \ge\ \sqrt{2(1-\cos\alpha)}\sin\alpha
 = 8/(3\sqrt3).
$$
If the maximal area were smaller, the degree could not change. But $P=(b+L)e^{i\theta}$ is outside, a contradiction. Strict continuous radial graphs suffice by the approximation below. On an arbitrary Jordan curve the same test allows a first contact $B$ and a more distant interior point $P$ on that very ray. One cannot deform to the last contact without controlling changes in the chosen branch.

<a id="s-k-02" name="s-k-02"></a>

### 2. A degree with two component labels

**Theorem.** Let $\Omega$ be star-shaped about the center of its prescribed disk of radius $r$. If $\overline\Omega\subseteq\overline B(O,3.60r)$, some inscribed rhombus has altitude at least $\sqrt2 r$, hence area at least $2r^2$. No bound on the number of turns of the parametrization of the curve enters. The proof also gives angular and measure restrictions when the outer radius is larger.

Normalize $r=1$. Sections 2–4 allow a general Jordan curve. Sections 5–7 first use a continuous radial graph. Section 8 removes strict containment and radial continuity. There are three separate ingredients in the bounded-radius proof. Balance gives an odd graph. A nonzero entry between different intervals is incompatible with the low-angle tests in §7. A remaining loop has an odd row and enough width for the actual fourth-hit argument of §6.

Angular magnitudes are expressed in degrees below. Degrees of maps are topological degrees modulo two. In trigonometric derivatives and Lipschitz estimates angles are in radians. Suppose the closed unit disk is strictly inside and the maximum rhombus altitude is less than $d=\sqrt2$. Write $K=\overline\Omega$. Let
$$
 T_0=\sqrt{2+\sqrt3},\quad T_1=\sqrt5,\quad
 \delta=\arctan(3/4)=36.869897\ldots^\circ .
$$
Keep the vertices of §1 with $V=R_\beta U$. The altitude of an equal-side parallelogram is $S/L=L\sin\beta$, so the region in which a fourth hit immediately contradicts the hypothesis is $L\sin\beta\ge d$. The mod-two degree of
$$
 f(A)=f(B)=f(C)=0,\qquad f(P)<0
$$
uses $\theta,a,b$ and compact radial ranges with lower endpoints inside and upper endpoints outside. An equal fourth contact is excluded. At $\alpha=270^\circ$ and $\beta=2\arctan(b/a)$ one has $P=-A,C=-B$. The altitude $2ab/\sqrt{a^2+b^2}$ exceeds $d$. The centered argument of chapter C §2, summed without the labels, gives odd degree. The centered exclusion used there remains valid since a centered rhombus with both half-diagonals at least one has altitude at least $d$. One may then turn $\beta$ to $90^\circ$ and vary $\alpha$ between $90^\circ$ and $270^\circ$.

Another way of seeing the centered parity is to interpolate the four evaluations to the radial model $f_*(re^{i\theta})=r-2-0.1\cos\theta$ on the annulus. The change of the count at the negative fourth axis is the mod-two degree of the four evaluations on the homotopy cylinder. The map $(\theta,a,b)\mapsto(\theta+\pi/2,b,a)$ acts freely and permutes the centered evaluations. An equivariant regular perturbation therefore gives a multiple of four. It can be constructed in disjoint translates of small charts, keeping the radial faces clear. To spell out the parity calculation, the triple of equalities is imposed on the first three coordinates in the order $A,B,C,P$. The negative fourth axis has boundary at the simultaneous fourfold zero. After regularization its preimage on the cylinder has an even number of boundary points. The two end counts therefore differ by the cardinality modulo two of those simultaneous zeros. The free order-four action makes this latter number zero modulo two. Regularization can be taken equivariant since one can perturb all four target coordinates independently on any one of the disjoint charts, transporting the perturbation to the three translates. Compactness separates the end fibers from the fourfold origin. For the model the equations at $B,C$ give $b=2$ and $\cos\theta=0$, with nonzero angular derivative of the difference. The equation at $A$ fixes $a$. The sign at $P$ requires $\sin\theta<0$, leaving precisely the regular solution $\theta=270^\circ$.

It is useful to see why the chosen starting angle produces two independent labels. In the frame of $B$ the square construction at $\alpha=135^\circ$ has
$$
 P=(b+a/\sqrt2,b+a/\sqrt2),\qquad C=(0,b+\sqrt2 a).
$$
At $\alpha=135^\circ,\beta=90^\circ$ the two far points have directions $\theta+45^\circ,\theta+90^\circ$ and radii $a+\sqrt2 b,b+\sqrt2 a$, respectively. For $T\in\{T_0,2.06,T_1\}$ split the degree by components $I,J$ of $K\cap\{|z|>T\}$ containing $P,C$. Call the resulting bits $e_{IJ}$. Relative openness of the components follows from local path connectedness of a closed Jordan region, and compactness leaves finitely many labels at this test.

A quarter turn of the equations
$$
 f(C)\cos w-f(P)\sin w=0,\qquad
 f(P)\cos w+f(C)\sin w<0
$$
exchanges the true and interior far contact. Along the exchange the two points remain in $K$. There is no simultaneous zero. This preserves the count for each ordered pair of labels.

For clarity, the degree rule used repeatedly below is the following. If one of the trial points is true or interior throughout the counted zero set, and its radius is always strictly larger than $T$, the component of that point in $K\cap\{|z|>T\}$ is a locally constant function on the zeros. This holds on the full compact set including the homotopy parameter. Compactness gives a finite partition by the values attained. On any one piece choose a neighborhood whose relative boundary misses every zero, separate from the other pieces. Homotopy invariance and excision give equal degrees on the two ends of that piece. The same reasoning applies to tuples of labels and to any extra locally constant index. The open inequalities defining the count are legitimate because equality at the fourth contact would have forbidden altitude. With a radial graph one can eliminate $a,b$ simply by using $f(re^{i\theta})=r-\rho(\theta)$ on the annulus of contacts. This reduces the degree to a scalar degree in $\theta$. Replacement of a defining function by one of the same sign is justified by interpolation and degree reduction in the two radial variables.

<a id="s-k-03" name="s-k-03"></a>

### 3. Balancing the directed graph

We prove $\sum_J e_{IJ}=\sum_J e_{JI}$ modulo two. For the first sum keep just the label of $P$. In this count $A,B,C$ are true, while $P$ is interior. The aim is to return with the two far roles interchanged while following the very same interior point label. The exchange of evaluations in §2 will then convert the result to a column sum. Increase $\alpha$ to $180^\circ$ at the square angle. For example $|P|^2=b^2+L^2+2ab\sin\alpha$, and the analogous formula holds for $C$. Both stay above radius $\sqrt5$. Turn $\beta$ down to $\arcsin(d/L)$, retaining the high $P$.

In coordinates rotated by $\theta$, prescribe
$$
 A=-a,\quad B=A+Le^{-i\psi},\quad C=A+Le^{i(\beta-\psi)},
 \qquad \psi=\tau\beta,\quad 0\le\tau\le1.
$$
Use $L$ in place of the old $b$ and retain $\max(B_x,C_x)>0$. At either end the horizontal arm has endpoint $L-a>0$. On the first half of the motion set $z=L\sin\psi$ and $q_0=\sqrt{1-z^2}$. Then
$$
 z^2\le L^2\sin^2(\beta/2)
 =\frac{1}{1+\sqrt{1-2/L^2}}\le1,\qquad
 B_x>q_0,\qquad L^2>2+2q_0.
$$
Here the axis is horizontal, $B$ is the arm nearer the axis, and the condition on the maximum selects $B_x>0$ on this half. The bound $B_x>q_0$ uses $|B|>1$. To check that the selection itself cannot be lost, at $\max(B_x,C_x)=0$ the nearer endpoint would have zero abscissa and absolute ordinate at most one, contradicting its boundary condition. Its endpoint could not have abscissa zero, and $L=d$ is excluded. In detail $L^2=(a+B_x)^2+z^2>2+2q_0$, so $L=d$ is impossible and $q_0>0$. The estimate on $z^2$ gives $q_0^2/(1-q_0^2)\ge\sqrt{q_0/(1+q_0)}$ when $q_0<1$. Squaring and simplifying gives $q_0^2+q_0\ge1$. Thus $q_0\ge(\sqrt5-1)/2$. In particular,
$$
 \begin{aligned}
 P_x&>q_0+L\cos(\beta-\psi)\\
 &\ge q_0+\sqrt{q_0(1+q_0)}+\sqrt{1-q_0}\ge\sqrt5 .
 \end{aligned}
$$
Indeed $L\cos(\beta-\psi)=\sqrt{L^2-2}\sqrt{1-z^2/L^2}+\sqrt2 z/L$ increases in $L$ for fixed $z$ on this range. The derivative of the product term is at least one because $z^2\le1<2$ and the derivative of the last term is at least $-1/\sqrt2$. Evaluate at $\sqrt{2+2q_0}$ and use concavity of the resulting expression, whose endpoint values are $\sqrt5$ and $1+\sqrt2$. The other half interchanges the arms.

At $\tau=1$ relabel $(A',B',P',C')=(C,A,B,P)$ and replace the frame by $\theta+\pi$. The angle is now $\pi-\beta$. Reverse the rotation back to the square and then return to $\alpha=135^\circ$, keeping the interior $C'$ high. At the two changes of coordinates the radial variables are related by $L=a+b$ and the exchange of the two positive radii. These are invertible changes on the end fibers. During the return to the square the radius of the retained point is at least its square value, by the cosine rule at the antipodal base. There is no escape in the other variables because $A,B,C$ are true in the arm exchange, and after relabeling the three corresponding contacts are again true. The final degree with $C'$ interior and $P'$ true is the column degree by §2, proving the identity.

The total degree is odd. By balance the finite directed graph of nonzero entries has equal in- and out-parity at each vertex and an odd number of edges. Loops count once as edges. In particular its underlying multigraph cannot be bipartite.

<a id="s-k-04" name="s-k-04"></a>

### 4. Steering the angular gap

Every nonzero entry has the $45^\circ$ jump at the starting test. The following deformations preserve each individual entry by the rule in §2. The endpoint inequalities for the far radii are needed for this assertion.

**A $60^\circ$ jump at $T_0$.** Increase $\alpha$ to $210^\circ$ at the square angle. In the frame with $\theta=0$ turn $V$ to $e^{i120^\circ}\overline U$. Then $C=e^{i60^\circ}P$ and $|P|=|C|=L>T_0$. The angle is $120^\circ-2\arg U\in[60^\circ,120^\circ]$. The altitude is at least $T_0\sin60^\circ>d$. From $135^\circ$ to $210^\circ$ the square radii squared exceed $3+2(\cos30^\circ-\sin30^\circ)=T_0^2$, using $a,b>1$. During the tilt $\arg U\in[0,30^\circ]$ and the directions of $V$ interpolate between $90^\circ+\arg U$ and $120^\circ-\arg U$. Their cosines relative to each of $A,B$ take their minima at an endpoint. A further test dilates the two far points together from factor one to a large factor. Without a simultaneous boundary hit of the two dilated points within the labels, the degree would continue to an empty set. The resulting equal-radius pair alone need not complete the original rhombus.

**The smaller jump $\delta$.** At $\alpha=90^\circ$ put $S=a^2+b^2,D=a^2-b^2,H=ab$. Move $x=\cos\beta$ from zero toward $-D/(2S)$ and use
$$
 4\det(P,C)-3P\cdot C
 =4H-3S+(4S-6H)\sqrt{1-x^2}+3Dx .
$$
The expression starts at $S-2H$ and finishes at most $S-2H-3D^2/(2S)\le0$. Parametrize $x=-\lambda D/(2S)$ for $0\le\lambda\le1$. For $D\ne0$ the displayed expression strictly decreases in $\lambda$ since $4S-6H>0$. At $D=0$ take $x=0$. The bound on $|x|$ gives continuity there. At the root the dot product is positive by the positive determinant. This root prescription thus gives a continuous turn from the square. For $D\ge0$, the squared altitude is at least $2b^2+3D/4$, and
$$
 |C|^2\ge |P|^2\ge b^2+S-D/2+2H-D/4>5.
$$
Here one uses $|x|\le D/(2S)$ and $1-\sqrt{1-x^2}\le x^2$. In particular $2H(1-\sqrt{1-x^2})\le D/4$. The bounds on the entire turn follow from $S(1-x^2)\ge S-D^2/(4S)$ and $|P|^2=b^2+S+2b^2 x+2H\sqrt{1-x^2}$ for $D\ge0$. Interchange the roles for $D<0$. Since $\det(P,C)=H+S\sqrt{1-x^2}>0$, the root is on the acute branch. This supplies the jump $\delta$.

**A jump above $57^\circ$ at $T=2.06$.** Take $\alpha=198^\circ$ and $U=b+a e^{i18^\circ}$. Turn from the square to $V=(x+i\sqrt{1-x^2})U$ with $x=(a^2-b^2)/(2L^2)$. The far radii agree. Writing $y=ab/L^2$ and $y_0=(2+2\cos18^\circ)^{-1}$, their half-gap in the $U$ direction is $L/2$ and their transverse height is $L(\sqrt{1-x^2}-y\sin18^\circ)$. Since
$$
 x^2=(1-y/y_0)(1+(2-2\cos18^\circ)y)/4,
$$
one has $x^2/2\ge(y_0-y)\sin18^\circ$. The angular gap is at least $2\arctan(1/(2-\tan9^\circ))>57^\circ$. The common squared radius is
$$
 L^2+ab\cos18^\circ+2(ab\sin18^\circ/L)^2
 -2ab\sin18^\circ\sqrt{1-x^2}
 \ge\cos^29^\circ+(2\cos9^\circ-\sin9^\circ)^2>2.06^2.
$$
At the square during the initial motion the squared radii exceed $3+2(\cos18^\circ-\sin18^\circ)$. The tilt has $|x|\le1/2$ and altitude at least $L\sqrt3/2$. Its directions are between $60^\circ$ and $138^\circ$ so again neither radius has an interior minimum. In the common-radius estimate first replace the last square root by one, then use $\cos18^\circ-2\sin18^\circ>0$ and monotonicity of $ab/L$ in both arguments. The positive angular gap lies below $90^\circ$, since its normalized height is at least $\sqrt3/2-y_0\sin18^\circ>1/2$. The margin in the lower bound is small. For example $0.1583844<\tan9^\circ<0.1583845$ and $0.54295<\tan28.5^\circ<0.54296$ give $1/(2-\tan9^\circ)>\tan28.5^\circ$. These bounds, and the elementary numerical comparisons below, can be checked by bounding sine and cosine through degree 16 with the next-term error after range reduction to $[0,\pi/2]$ using $3.14159265358979<\pi<3.14159265358980$.

A consequence of the graph is that every rotated grid of six directions meets the region of radius at least $T_0$ and every grid of eight meets the region of radius at least $\sqrt5$. Otherwise the intervals between successive omitted grid rays can be colored alternately, and the corresponding $60^\circ$ or $45^\circ$ jump would make the graph bipartite. Strict containment is removed by small dilations and limits of the finitely many point tests.

<a id="s-k-05" name="s-k-05"></a>

### 5. An odd row of large angular width

For a continuous radial graph $\rho>1$, the labels become angular components of $\{\rho>T\}$. Write $E_T$ for the directions reaching radius at least $T$, $W(E_T)$ for their angular measure, and $R$ for the maximum radius. Closed threshold sets are used in the limiting statements.

When a low direction exists the high components are proper open arcs. Angular distances between different components in a specified order are measured on a lift to the real line, taking one positive turn at most. When all directions are high the sole row is odd and the bracketing argument is immediate.

Here is the calculation at $T_0$. If $W(E_{T_0})<120^\circ-\delta$, a loop of the graph requires a component of width greater than $60^\circ$. No edges can lie between the other components because their total width is less than $60^\circ-\delta$, whereas both jumps must fit. A reversed pair between the wide component and a second one would require both directed gaps to be smaller than $\delta$. Thus each other vertex could have at most one incident edge, so balance excludes all those edges. The loop gives an odd row on the wide component.

If there is no loop, use an odd simple cycle in the underlying multigraph. Give each of its $m$ steps a sign according to the direction in which it is traversed. Independent jumps of $60^\circ$ or $\delta$ on the edges can be joined by arcs within the successive components. Their signed sum is within the total width of a multiple of $360^\circ$. Changing a single step by less than $24^\circ$ cannot change this multiple when the width is below $84^\circ$. With all jumps $60^\circ$, the distance is $60^\circ$ by oddness. Shortening any step directed toward the multiple would increase that distance to $120^\circ-\delta$. Otherwise all steps point away and $m\ge7$. Shortening all steps gives distance at least $7(60^\circ-\delta)-60^\circ>84^\circ$. Both alternatives contradict the width assumption.

<a id="s-k-06" name="s-k-06"></a>

### 6. From a high row back to genuine rhombi

Retain an odd row $I$ with width at least $60^\circ$ for $T_0$, or at least $57^\circ$ for $T=2.06$. Continue the square test from $135^\circ$ to $120^\circ$. Reduce $\beta$ from $90^\circ$ to $\omega=-\arg U$ in the frame of $B$. Then $P$ lies beyond $B$ on the same ray and is exterior. This makes the bottom count empty. Throughout this strip $|P|$ stays above $T$ by the cosine rule, since the direction of $V$ decreases from $90^\circ-\omega$ to zero. On the top and bottom there is no common zero of $(f(C),f(P))$. The upper boundary degree with $f(C)=0,f(P)<0$ and $P$ in the row $I$ is odd. Hence the mod-two degree of the common zeros with this high label in the strip is odd.

Here are details justifying the degree statement even when some hits are nonisolated. Parametrize $\beta=\omega+s(90^\circ-\omega)$ on the cylinder. The closed inverse image of the nonpositive fourth axis, meaning $f(C)=0,f(P)\le0$, is compact and has the locally constant label of $P$. Separate the part with label $I$ by an open neighborhood whose relative boundary avoids the inverse image. Perturb the two functions slightly so that zero, the open negative ray, and the end restrictions are transverse. On this piece the inverse image of the closed ray is a compact one-manifold. Its boundary consists of the two end counts and the interior inverse images of zero. Their sum vanishes modulo two. Compact separation and stability give the original degree assertion. The same argument gives a boundary-degree interpretation of the centered count in §2.

In the continuation of the four-contact equations use the restrictions
$$
 120^\circ\le\alpha\le270^\circ,\quad 0<\beta<90^\circ,\quad
 0<\xi=\arg P<\arg C<180^\circ,\quad
 P\in I,\quad\alpha\le180^\circ+\xi .
$$
The exit sought is $\alpha=180^\circ+\xi$, where $O\in AP$. Here and below angles of the points are relative to $OB$.

For clarity take $\arg U$ in $(-90^\circ,90^\circ)$, possible since $\cos\alpha\le0$ on this whole interval. At $120^\circ$ every counted true zero has $\beta>\omega$ and therefore $\arg V>0$. It satisfies all the angular tests because $0<\xi<\arg V<90^\circ$, $C$ has positive ordinate, and $\det(P,C)>0$. Conversely a true zero on that starting face with the stated tests must have $\beta>\omega$, so the degree just computed is the full starting degree.

The estimates for excluding the other exits are as follows. The positive $B$ ray cannot carry a second true point beyond $B$. At $\beta\downarrow0$ one has either $\arg V\le0$ in the limit or, for $\alpha>180^\circ$, $\xi<\alpha-180^\circ$. At the coincident axial case use the impossibility of two distinct contacts on the same ray. In the closure of the selected set $\arg V\le \arg U+90^\circ<180^\circ$, and $\xi=0$ would put $P$ farther along $OB$. Indeed $\arg V>-90^\circ$ and zero ordinate then forces $\arg V=0$. Thus $0<\xi<180^\circ$. The determinant $\det(P,C)=|P|(b\sin\xi+a\sin(\alpha-\xi))$ is positive since $0\le\alpha-\xi\le180^\circ$. For the lower inequality use $\xi<90^\circ$ when $\alpha\le180^\circ$, and $\xi<180^\circ$ otherwise. At a negative-axis contact of $C$, the positive-axis contact $B$ would give $|B-C|>2$. Thus the negative axis for $C$ is excluded by $|B-C|=2q<2$, with $q=L\sin(\beta/2)$.

For $\alpha\le180^\circ$, $L\ge\sqrt3$ and $0<\arg V\le\beta$. Thinness means $L\sin\beta<\sqrt2$, so $q^2=L^2(1-\cos\beta)/2$ and the cosine rule for $P$ give
$$
 q^2<\frac{1}{1+1/\sqrt3}<0.64,\qquad
 |P|^2\ge1+L^2+2\sqrt{L^2-2}\ge6.
$$
For $\alpha\ge180^\circ$ the angular order puts $O$ in the closed triangle $ABC$. In diagonal coordinates write $m=(x,y)$ relative to $O$, $A=m-(h,0),P=m+(h,0),B,C=m\pm(0,q)$. Then $0\le x\le h$, $|y|\le q$ and
$$
 x\ge\sqrt{1-q^2},\qquad
 h\ge\sqrt{1-y^2}+\sqrt{1-(q-|y|)^2}\ge1+\sqrt{1-q^2}.
$$
Combining with $1/h^2+1/q^2>2$ gives $x>(\sqrt5-1)/2$, $h>(1+\sqrt5)/2$, $q<0.787$, $|P|>\sqrt5$ and $P\cdot B>0$. The last inequality gives $\xi<90^\circ$ and excludes the $270^\circ$ end. In these estimates $q<1$ follows from $q\le h$ and thinness. With $t=\sqrt{1-q^2}$ the latter gives $1/(1+t)^2+1/(1-t^2)>2$, so $t^2+t>1$. Also $P\cdot B\ge x(x+h)-q^2/4>0$. At $\beta=90^\circ$ one would have a square with $L\ge\sqrt2$, excluded by the altitude bound. The estimates keep $P$ strictly above the threshold, so its component cannot change. Thus the closed solution set after imposing the two end inequalities is compact and its only parameter exits are the starting and diagonal faces. If no component met both faces, a clopen piece containing the starting fiber would miss the diagonal face. Isolate it away from that face and continue the degree in $\alpha$ to $270^\circ$, where it is zero. This contradicts the starting degree and gives the required continuum.

To locate one short vertex in the high interval, write at $\alpha=120^\circ$
$$
 C=(b-2q\sin g,2q\cos g),\quad
 g=\beta/2-\omega,\qquad
 \omega\ge30^\circ-(\sqrt3/6)(b-1).
$$
The correction term is in radians. For $a\ge1$, $\omega=\arctan(\sqrt3a/(2b+a))$ is minimized at $a=1$, where its derivative in $b$ is bounded below by $-\sqrt3/6$. Using $\beta<60^\circ$ gives $2q\cos(60^\circ-g)<b\sin60^\circ$. In fact $-60^\circ\le g\le 0.29(b-1)$, with the correction on the right in radians. Hence $\cos(60^\circ-g)\le1/2+0.29(b-1)$ by monotonicity for negative $g$ and the Lipschitz bound for positive $g$. Multiplying by $2q<1.6$ gives the stated inequality. Its content is $\det(C,e^{i60^\circ})>0$ in the frame of $B$. Since $\arg C\in(0,180^\circ)$, this is exactly $\arg C<60^\circ$. Thus $B,C$ bracket $P$ in an angle less than $60^\circ$. If the interval has width at least this large one endpoint belongs to it. At a first loss a lip has radius $T_0$ and the angle is at least $60^\circ$, giving $2q\ge T_0\sin60^\circ>1.6$, impossible. More explicitly, membership of at least one short endpoint in $I$ is open on the continuum. At a relative boundary point of this open set neither is in $I$ and at least one lies on its endpoint ray at radius $T_0$. As the oriented interval from $B$ to $C$ contains $P$ it must then cover $I$. The distance from a point of radius $T_0$ to a ray separated by at least $60^\circ$ is at least $T_0\sin60^\circ$, also for an obtuse separation. This excludes that boundary point. Connectedness proves persistence.

For the $57^\circ$ version use
$$
 g\le\tfrac12\arcsin\sqrt{2/3}-30^\circ+0.29(b-1)
 \le-2.6^\circ+0.29(b-1)
$$
with the same unit convention. Here $1.6(\cos59.6^\circ+0.29(b-1))<b\sin57^\circ$ and $2.06\sin57^\circ>1.6$. Since $g\ge-60^\circ$, the same cosine estimate gives $\det(C,e^{i57^\circ})>0$. The bracketing and persistence argument applies with $57^\circ$ and $2.06$ in place of $60^\circ$ and $T_0$.

At the diagonal exit $y=0$ and both radii $|B|=|C|$ exceed the chosen threshold. At $T_0$ one gets $x>\sqrt{T_0^2-.8^2}>1.758$, $h\ge1+x$ and then $q<.732$. Hence
$$
 |P|>1+2\sqrt{T_0^2-.732^2}>4.5755 .
$$
The angular separation of $B,C$ there is below $45^\circ$. If the higher set at $1+\sqrt2$ is connected and spans the $45^\circ$ jump, the same bracketing test gives both radii above $1+\sqrt2$. Repeating gives $q<.725$ and $|P|>5.6055$. For $T=2.06$ the first bound already gives $|P|>1+2\sqrt{2.06^2-.8^2}>4.79$.

The consequences at the lower threshold are $R>4.575$ or $W(E_{T_0})\ge120^\circ-\delta$, and $R>4.575$ if $E_{T_0}$ is connected. If both stated high sets are connected the bound becomes $R>5.605$. The eight-direction test gives $W(E_{\sqrt5})\ge45^\circ$ by projecting modulo $45^\circ$. For $R\le4.575$ the two measure estimates give
$$
 \frac{|\Omega|}{\pi}\ge
 1+(T_0^2-1)\frac{120^\circ-\delta}{360^\circ}
 +(5-T_0^2)\frac{45^\circ}{360^\circ}>1.78937 .
$$

<a id="s-k-07" name="s-k-07"></a>

### 7. Excluding distinct intervals at outer radius 3.60

We prove the result for $R\le 3.601$ and a continuous radial graph with $\rho>1$. The small extra margin will allow passage to the limit. Throughout this section $T=2.06$. Put
$$
 l=20^\circ,\qquad h_0=\arctan 2,\qquad 2h_0=90^\circ+\delta.
$$

**The two low directions belong to one gap.** For every nonzero $e_{IJ}$ we will obtain a single component $D$ of $\{\rho<T\}$ and two witnesses, one for each $\gamma=l,h_0$, with
$$
 \arg B\in D,\qquad \arg P\in I,\qquad
 \arg P-\arg B=\gamma\pmod{360^\circ}.
 \tag{K1}
$$
There is also one low component on the other side with witnesses $\arg C\in J$ and $\arg A-\arg C=\gamma$. The two choices of low component need not coincide.

First verify the estimates for the motions from the common $135^\circ$ square test. Use the frame $\theta=0$. Write $U=L e^{-i\omega}$. Steering $P$ to angle $\gamma$ on the indicated branch gives
$$
 \arg V=\gamma+\arcsin(b\sin\gamma/L),\qquad
 |P|=b\cos\gamma+\sqrt{L^2-b^2\sin^2\gamma}.
$$

**Smaller offset.** Move at the square angle to $\alpha=110^\circ$. Write $s=\sin20^\circ,k=\cos20^\circ$. On this initial motion both far radii exceed $\sqrt5$, and
$$
 |P|^2\ge2b^2+a^2+2ab(s+k)>3.601^2\quad\text{if }b\ge T .
$$
Turn $V$ to the $20^\circ$ prescription. In the frame of that ray put $D_0=\sqrt{L^2-b^2s^2}$. Then $U=(bk,-a-bs)$, $V=(D_0,bs)$ and $C=(D_0,a+bs)$. In particular $U\cdot V=b(kD_0-s(a+bs))>0$ because $D_0\ge a+bs$ and $k>s$. Thus the turn is toward smaller $\beta$. At the end
$$
 |C|^2=2a^2+b^2+4abs>T^2,\qquad
 \frac{\det(U,V)}{L}=\frac{(a+bs)D_0+kb^2s}{L}
 \ge k\left(a+bs+\frac{s b^2}{a+b}\right)
 \ge k(1+1.5s)>\sqrt2 .
$$
The last parenthesis is increasing in each variable on $a,b\ge1$. The radius of $P$ increases throughout the turn, and that of $C$ is bounded below by the smaller endpoint value since $\arg V$ stays between zero and $110^\circ$. The altitude is minimized at the end. In particular $b<T$ at every retained zero.

**Larger offset.** Keep $\alpha=135^\circ$ and turn to the $h_0$ prescription. The chosen $\beta=h_0+\omega+\arcsin(b\sin h_0/L)$ is between $90^\circ$ and $2h_0$. For the lower bound the prescription at $45^\circ$ is the square and $\beta$ increases with the prescribed angle. For the upper bound use
$$
 \sin(h_0-\omega)=\frac{b\sin h_0+a\sin(h_0-45^\circ)}L .
$$
Thus the altitude is at least $.8L\ge.8\sqrt{2+\sqrt2}>\sqrt2$. The radius of $C$ increases because $\arg V$ increases toward $135^\circ$ without reaching it. The minimum radius of $P$ is at the end and is at least
$$
 1/\sqrt5+\sqrt{2+\sqrt2-4/5}>2.06 .
$$

To prove that $B$ stays low, put $k=1/\sqrt2$, $x=(a^2-b^2)/(2L^2)$ and consider also the equalizer angle $\beta_*=\arccos x$, at which $|P|=|C|$. Indeed the difference of squared radii is $b^2-a^2+2L^2\cos\beta$. Both that angle and the tilted angles lie in $[60^\circ,2h_0]$. On this entire interval $0<\arg V=\beta-\omega<135^\circ$. So $|P|$ decreases and $|C|$ increases. Their maximum is at least the common value at the equalizer, whose square is
$$
 F(a,b)=L^2+kab+2(kab/L)^2+2kab\sqrt{1-x^2}.
$$
For instance, project onto $U$ and its normal. The two points at equality have horizontal projections $\pm L/2$ and common height $L\sqrt{1-x^2}+kab/L$.

The function $F$ increases separately in $a,b$. Indeed $ab/L$ does, and
$$
 |b\,\partial_b x|=\frac{ab(2ab+k(a^2+b^2))}{L^4}
 \le \frac{ab}{L^2}<.3
$$
with the analogous bound for $a$. As $|x|\le1/2$, logarithmically differentiating $ab\sqrt{1-x^2}$ gives a positive result in either variable. Direct substitution gives $3.60400<\sqrt{F(1,2.06)}<3.60402$. For example, insert $b=103/50$ and $0.70710678118<k<0.70710678119$ in the formula for $F$, using $L^2=1+b^2+2kb$ and bounding the square roots by squaring positive endpoints. Thus if $b\ge T$ one far point is outside the allowed radius, impossible since **both** far points are in $K$ at every retained zero.

**Localization.** At the common start $b<T$ as well. The compact part of that fiber carrying $e_{IJ}=1$ is partitioned by the component of $\{\rho<T\}$ containing $B$'s direction. These are open intervals and there are only finitely many labels on the compact fiber. Choose one with odd degree. On *each* of the two compact homotopies the estimates keep $b<T$, keep $P,C$ above $T$, and exclude a simultaneous hit. The triple of labels $(I,J,D)$ is therefore locally constant on each whole zero set. By the restriction rule in §2 the very same starting subdegree is odd at both ends. This proves (K1). It does not require the two witnesses to be connected by a path in a single fiber.

For the second assertion use complex conjugation of the curve and interchange the names $A,B$ and $C,P$. The base angle remains $135^\circ$ at the start. The new ordered components are the reflections of $J,I$ respectively. The true and interior roles of the far points have switched, so invoke the contact exchange of §2 at that start. These operations identify the mod-two entries by a change of variables and the rotation of the two evaluations. Apply (K1) to the reflected curve and undo conjugation. This gives the asserted fixed low interval after $J$.

**Eliminating the edges.** At the square test at $\alpha=90^\circ$, both $a,b<T$ since $2T^2+1+2T>3.601^2$. In this frame $P=(a+b,b)$ and $C=(a,a+b)$. They occur in that order strictly between the two low rays. Hence for a nonloop edge $I\to J$ the intervals themselves lie strictly in a common quarter turn, in that order. With $w_I,w_J$ their widths and $g_{IJ}$ the forward distance from the end of $I$ to the start of $J$, §4 gives
$$
 57^\circ<w_I+g_{IJ}+w_J<90^\circ,\qquad g_{IJ}<\delta.
 \tag{K2}
$$
Indeed an ordered pair of points from these intervals with gap below $90^\circ$ uses precisely this lift. Apply the jumps above $57^\circ$ and equal to $\delta$. The same reasoning gives $w_I>57^\circ$ for a loop. Both edge directions between any two distinct components are impossible by the quarter-turn bound.

Suppose a nonloop edge $K'\to I$ enters a vertex with an outgoing nonloop edge. Lift $I=(0,w_I)$ and $K'=(-g-w_{K'},-g)$, where $g=g_{K'I}$. In (K1) for the outgoing edge, the two low directions lift to numbers $p_l-l$ and $p_h-h_0$ with $0<p_l,p_h<w_I$. They must be negative because they are low and less than $w_I$. They belong to the same lift of $D$ in $(w_I-360^\circ,0)$, since removing $I$ cuts the circle open there. Thus they are on the same side of the whole interval $K'$. On its left the first number forces $w_{K'}+g\le l$, and on its right the second forces $w_I+g\ge h_0$. Hence
$$
 w_{K'}+g\le20^\circ\quad\text{or}\quad w_I+g\ge h_0 .
 \tag{K3}
$$
In particular $w_I>\min(57^\circ-20^\circ,h_0-\delta)>26.56^\circ$. Reflection gives the corresponding test beyond the terminal interval of any edge, using the second assertion of (K1). The test on a neighboring interval needs only its position, not another edge incident to that interval.

There cannot be two distinct nonloop edges out of $I$. Otherwise write them as $I\to J$ and $I\to K'$ with $J$ nearer. They fit on the same forward lift by (K2), and $w_J+g_{JK'}<\delta$ by the gap for $I\to K'$. The reflected form of (K3) after $J$, using $K'$ as the following interval, forces $w_{K'}+g_{JK'}\le20^\circ$. Such a narrow $K'$ cannot have a loop or an outgoing nonloop edge by the width bounds. It cannot have two incoming edges either. Among two sources, the nearer one and its gap to $K'$ have sum below $\delta$ by the farther source's gap. By (K2) this would imply $w_{K'}>57^\circ-\delta>20^\circ$. A single incoming edge and none outgoing violates balance. Applying this argument after reflection excludes two incoming nonloop edges as well.

Balance now places every nonloop edge in a directed cycle. Each vertex there has width above $26.56^\circ$, so the small alternatives of (K3) and its reflection are impossible. For any edge of that cycle we have $w_I+g\ge h_0$ and $w_J+g\ge h_0$, giving
$$
 w_I+g+w_J\ge2h_0-g>2h_0-\delta=90^\circ .
$$
This contradicts (K2). Only loops remain. A loop contributes once to the row of its sole vertex, and there is at most one loop per vertex because the entries are bits. The total odd degree gives a loop with odd row and width greater than $57^\circ$. By §6 this forces $R>4.79$, contrary to $R\le3.601$. This proves the continuous strict case.

<a id="s-k-08" name="s-k-08"></a>

### 8. Radial segments and limits

For a star-shaped Jordan domain about $O$ let $\rho(\theta)$ be the maximal radial coordinate in its compact closure. This function is upper semicontinuous and may have jumps. A useful approximation is
$$
 \rho_n(\theta)=\max\left(1+1/n,\ \sup_\phi(\rho(\phi)-n\,d_{\mathbb S^1}(\theta,\phi))\right).
$$
It is Lipschitz and majorizes $\rho$. A limit point of these graphs lies in the closed region by upper semicontinuity and cannot lie in the interior because every approximating point is outside the open region. Thus it belongs to the original boundary. This one-sided approximation is enough to transfer positive-area or positive-altitude lower bounds by compactness.

For the area assertion the open ray sections have lengths equal to $\rho(\theta)$ except in countably many directions. Indeed the open and closed star-shaped sets intersect each ray in an initial interval and its possibly longer closed counterpart. A discrepancy gives a nontrivial segment of the Jordan boundary. These segments have disjoint nontrivial parameter arcs, of which there are at most countably many. Polar integration thus gives $|\Omega|=\tfrac12\int\rho^2$ with angular measure in radians. The two terms beyond one in §6 count the disjoint radial layers from $1$ to $T_0$ and from $T_0$ to $\sqrt5$.

For finitely many nonempty closed threshold sets one can add terms $T+1/n-n\,d_{\mathbb S^1}(\theta,E_T)$ inside the maximum. These include each $E_T$ in the strict approximating high set. Any limit of directions from those high sets belongs to $E_T$. For ordered fixed distinct thresholds the lower terms cannot reach the higher thresholds for large $n$. If $E_T$ is connected, every interval contributing to its approximating high set meets $E_T$, so connectedness persists. Measures converge by outer regularity and compactness. The construction does not supply radial accessibility for curves that are star-shaped only about some other point.

If the original outer radius is at most $3.60$, the approximating radii are at most $3.601$ for all sufficiently large indices. Applying §7 and taking limits gives the claimed bound. To transfer a conditional consequence under strict failure, first note that the approximating graphs must eventually fail as well. Otherwise a subsequence of successful inscriptions gives four limiting vertices on the original boundary, with altitude at least $\sqrt2$ by continuity and noncollapse. In this limit the side is bounded below by the altitude, so a positive-area rhombus survives. For the other radius tests the strict margins $4.5755$ and $5.6055$ absorb passage to the closed thresholds in the same way.

**Arithmetic check.** The 32 numerical comparisons were checked using outward-rounded rational intervals. The calculation uses the alternating series for the arctangents in Machin's identity for $\pi$ and for sine and cosine of the reduced angles. It includes the strict $57^\circ$ inequality and the equalizer estimate of §7. The degree and connectedness arguments above are independent of these numerical checks.

[Return to contents](#contents) · [Next chapter](#ch-l)

---

<a id="ch-l" name="ch-l"></a>

## L. A scale for each curve and the weak conjecture

<details>
<summary>Sections in chapter L</summary>

- [1. An unconditional alternative](#s-l-01)
- [2. A curve-dependent area bound](#s-l-02)
- [3. What becomes singular in a collapsing sequence](#s-l-03)

</details>

<a id="s-l-01" name="s-l-01"></a>

### 1. An unconditional alternative

For every Jordan curve and every $O\in\Omega$, there is either a cyclically ordered inscribed square containing $O$ in its closed convex hull, or a cyclically ordered boundary rhombus with a side containing $O$.

For generic smooth approximants take the odd-shift circle of D §§2–3. If no side meets $O$, all four side windings about $O$ remain constant. The odd shift makes them equal. Their sum equals one minus the winding of the geometric quadrilateral. The only possibility is zero, since one is not divisible by four. In particular a square on this component contains $O$. If a side meets $O$, use the second alternative. Under approximation a side containing $O$ cannot shrink because $O$ has positive distance from the limiting boundary. Cyclic noncollapse in D §1 then gives an actual rhombus. A square containing $O$ cannot shrink either. This proves the alternative without any strict-failure hypothesis.

A square containing the center of the prescribed disk has circumradius at least $r$. Indeed express $O$ as a convex combination of its vertices. The weighted mean squared distance to $O$ equals the squared circumradius minus the squared distance of the square center to $O$, and each summand is at least $r^2$. Consequently either a square has area at least $2r^2$ or a true rhombus has side at least $M_\Gamma(O)\ge2r$. In particular a side of length at least $\sqrt2 r$ is always available, with equality on a circle.

<a id="s-l-02" name="s-l-02"></a>

### 2. A curve-dependent area bound

For $t>0$ define $\delta_\Gamma(t)$ as the infimum of $|x-y|$ among boundary pairs for which **both** complementary arcs have diameter at least $t$. An empty infimum is $+\infty$. This is positive. Otherwise two parameters on the compact parameter circle would have images tending to the same point. Injectivity makes their circular separation tend to zero, so the image of the shorter parameter interval has vanishing diameter by uniform continuity.

Set $d_0=\min(2r,\delta_\Gamma(2r))$. Then
$$
 \boxed{A(\Gamma)\ge
 \min\{2r^2,\ d_0\sqrt{4r^2-d_0^2/4}\}.}
$$
In the second alternative of §1 let $D$ be the length of the shorter diagonal. Both complementary boundary arcs between its ends contain a side's two endpoints and hence have diameter at least $L\ge2r$. Thus $D\ge d_0$. For fixed $L$ the area $D\sqrt{L^2-D^2/4}$ is increasing on $[0,\sqrt2 L]$, which contains the shorter diagonal. The bound follows.

For example, if for all pairs the smaller of the complementary arc diameters is at most $C|x-y|$ with $C\ge1$, then one can use $d_0\ge2r/C$. This yields a uniform bound on that class. No such $C$ is available for general Jordan curves. A family converging uniformly as parametrized curves to a Jordan embedding cannot have normalized areas tending to zero, by the same short-arc argument with a uniform threshold.

<a id="s-l-03" name="s-l-03"></a>

### 3. What becomes singular in a collapsing sequence

Normalize to $r=1$, let $A_n=A(\Gamma_n)\to0$ and discard finitely many terms to obtain $A_n<2$. By D there is a connected family of cyclic rhombi with long diagonal covering the unit disk and short diagonal separating the far vertex from the center by an actual interior gap. For **every** rhombus on the $h\ge q$ side,
$$
 q\le\sqrt{A_n/2},\qquad 2q\le A_n/h.
$$
On any subfamily with $L\ge L_*>0$ the second bound is at most $\sqrt2 A_n/L_*$. Thus the two short vertices coalesce uniformly in space on such a family, although the parameter arcs between them can stay macroscopic.

At a side incidence through $O$, write $D=2q$. The exact identities are
$$
 D^2=2L^2-2\sqrt{L^4-S^2},\qquad
 \frac hD=\frac{L^2+\sqrt{L^4-S^2}}{2S}.
$$
For $L\ge2$ this gives $D\le(1+o(1))A_n/2$ and $h\ge2-o(1)$ uniformly. A separating gap of length at most $D$ therefore has depth divided by length at least $(4-o(1))/A_n$. Independently take the centered long-diagonal test of F, with $y=0$. Then $x\ge\sqrt{1-q^2}$, $h\ge1+x$ and $|p|=h+x\ge3-o(1)$. Both tangent-access drops at this same $p$ are at least $h/|p|-q\ge1/2-o(1)$ by F §§3–4.

No individual crosscut is asserted to vary continuously. A fixed core $\{|z|\le1-\eta\}$ misses every short diagonal for large $n$, since the endpoints avoid the unit disk and the length is $o(1)$. This makes the labels stable throughout that core. It does not imply that the component beyond the cut is a disk, that the entire chord is interior, or that the far side has large inradius. In particular a connecting path inside the domain must encounter the cut but can run in a very narrow channel.

For every fixed smaller disk one can run the strict-failure arguments on that scale too, as soon as its squared radius exceeds $A_n/2$. Families chosen at distinct scales need not coincide. The additional degeneration of the parameter inverses is precisely why a Hausdorff-limit argument needs a new contact-transfer mechanism.

[Return to contents](#contents) · [Next chapter](#ch-m)

---

<a id="ch-m" name="ch-m"></a>

## M. Polygonal loops in Hausdorff limits

<details>
<summary>Sections in chapter M</summary>

- [1. The exclusions](#s-m-01)
- [2. Transferring four moving contacts](#s-m-02)
- [3. Convex midpoint equations](#s-m-03)
- [4. What can keep a vertex fixed?](#s-m-04)
- [5. Both endpoint orientations force the trapezoid](#s-m-05)
- [6. Testing the missing midpoint in the exceptional case](#s-m-06)
- [7. Other polygonal Jordan loops](#s-m-07)
- [8. Scope of the limit argument](#s-m-08)

</details>

<a id="s-m-01" name="s-m-01"></a>

### 1. The exclusions

Let $\Gamma_n$ be Jordan curves converging locally as closed sets to $G$. Here every point of $G$ is approached by $\Gamma_n$ and every bounded converging sequence of points of a subsequence has limit in $G$. Such limits are available after subsequence extraction, for example by compactness on the one-point compactification and then removing infinity. Centering a largest unit disk guarantees a boundary point at distance one. Escape to infinity is still possible.

The length hypothesis below means that $G$ has finite one-dimensional Hausdorff measure in a neighborhood of the indicated polygonal loop. It imposes no length or diameter restriction on $\Gamma_n$.

**Convex loop theorem.** If $G$ contains $\partial K$ for a convex polygon $K$ with nonempty interior and the length hypothesis holds, then
$$
 \liminf_n A(\Gamma_n)\ge 2r_{\rm in}(K)^2
$$
unless $K$ is similar to one of the following isosceles trapezoids,
$$
 T_R=\{(x,y):0\le y\le1,\quad
 |x|\le(R+R^{-1})/2-y/R\},\qquad R\ge\sqrt3 .
 \tag{M1}
$$
In terms of longer base $B$, shorter base $b$ and height $w$, the exception requires $B^2-b^2=4w^2$ and $b\ge B/2$. For example height one and bases $5/2,3/2$ give $R=2$. No claim of collapse on this exception is made. Section 6 further restricts which approach to the exceptional shape could work.

**Nonconvex loop theorem.** A sequence with $A(\Gamma_n)\to0$ cannot have in $G$ a polygonal Jordan loop satisfying the length hypothesis if no two of its distinct edges are parallel and no edge direction bisects two other distinct edge directions. Both angle bisectors count, and directions are unoriented. Merge consecutive collinear sides first.

In particular even a single triangle or rectangle anywhere in a locally finite-length limit precludes collapse. These statements do not require knowing which side of the limit loop was filled. The proofs use simultaneous crossings as in §22 of the Planar Peg Notes and the rhombus sweep of D. The parameter used for the linear equations below is a diagonal direction.

<a id="s-m-02" name="s-m-02"></a>

### 2. Transferring four moving contacts

Suppose a differentiable family of genuine rhombi in the loop has all four contacts in open edges, all moving with nonzero velocity at an interior parameter, and its equations at fixed diagonal direction are nonsingular in the four edge coordinates there. The equations consist of the two midpoint equalities and the two direction equalities for the diagonals. Choose disjoint neighborhoods of the contacts. Shorten the parameter interval until the inverse matrices are uniformly bounded and the longitudinal speeds bounded away from zero. The claim is that rhombi with area as close as desired to the initial area exist on all sufficiently late $\Gamma_n$.

To see this, in the coordinate system of each edge take a window of half-length $\ell$ around the moving contact. A crossing within transverse distance $\eta\ell$ is enough, for fixed small $\eta$. On the product of four crossing paths apply the inverse of the edge-coordinate matrix to the residuals. The four outputs are the four signed longitudinal displacements plus errors bounded by $C\eta\ell$. If $C\eta<1$, each has opposite strict signs on its two parameter faces after orienting the paths. The box intermediate value theorem gives an exact zero. No parametrization of an individual crossing by its longitudinal coordinate is assumed.

It remains to get all four crossings at once. On slightly enlarged edge intervals take full cells of length $M\ell$ and strips of transverse half-width $\eta\ell$. Call a cell bad if $G$ meets a long side of the strip. A ball of radius $\eta\ell/8$ at such a meeting misses the edge, stays in its $2\eta\ell$ neighborhood and contains length of $G$ at least $\eta\ell/8$. For this last assertion project by distance from the meeting point. Connectedness of the approximants, their approach to this point and to a point far outside the ball, and compactness in the ball supply every intermediate distance in the limit. The distance map is 1-Lipschitz. The balls have bounded overlap, and finite length makes the measure of the shrinking neighborhood with the edge removed tend to zero. Thus $\ell$ times the number of bad cells tends to zero for fixed $M,\eta$.

For each fixed sufficiently small $\ell$ all late curves miss the long sides of every good cell and are $\ell/4$-dense along its edge away from the ends. A path in the curve from such a nearby point to outside the cell must leave by a short end. The longitudinal intervals reached from the two short ends form an initial and a final interval, missing at most a gap of length $\ell$ apart from the end margins. By trimming these intervals, outside at most $8\ell$ per cell the window admits a crossing, obtained by first and last passage at its ends. The total exceptional longitudinal length on each edge is at most $o(1)+O(1/M)+O(\ell)$, with the first term taken for fixed $M$. Pull back by the four monotone contact coordinates. The speeds have a positive lower bound. Choose $M$ large, then $\ell$ small, and finally $n$ large. The union of the four exceptional sets cannot cover the parameter interval. This proves the claim.

<a id="s-m-03" name="s-m-03"></a>

### 3. Convex midpoint equations

Fix the frame $e,Je$ and write a rhombus as $a=m-he,p=m+he,b=m-qJe,c=m+qJe$. Use $(x,y)$ for $m$ in this frame. Let $F(y)$ be the abscissa of the midpoint of the horizontal section of $K$, and $H(x)$ the ordinate of the midpoint of the vertical section. They are continuous piecewise affine functions on the corresponding closed projection intervals. The center equations are
$$
 x=F(y),\qquad y=H(x).
 \tag{M2}
$$
A rhombus gives full sections, since the other diagonal straddles each chord line. Conversely an interior solution gives a genuine rhombus.

For existence examine $H(F(y))-y$. At the lower end of the interval it is nonnegative. If zero, the bottom is a singleton vertex which is also a horizontal extreme, with a singleton vertical section there. Indeed any nontrivial bottom side has midpoint in the interior of the horizontal projection, where the vertical section has positive length. After reflecting and translating the corner, its two emerging edge slopes are $0<m_1<m_2<\infty$. Just above the corner the composite has slope
$$
 \tfrac14(m_1+m_2)(1/m_1+1/m_2)>1.
$$
Thus the difference is positive just inside. At the upper end the reflected argument gives a negative value just inside. The intermediate value theorem gives an interior root. This is the polygonal existence argument used in A.

At a root, convexity bounds the one-sided slopes by
$$
 |F'|\le h/q,\qquad |H'|\le q/h .
$$
For instance a supporting line at the right endpoint of the horizontal chord, written as a graph of abscissa over ordinate, must have both vertical vertices in its inward half-plane. This bounds its slope in absolute value by $h/q$. The left endpoint has the same bound. Average the two slopes. The other inequality follows after exchanging axes.

Equality of the product $F'H'=1$ requires both horizontal endpoint slopes to agree and attain their extremal value. Each then supports an adjacent vertex, placing two opposite sides of the rhombus in parallel supports. Call any such placement a *strip placement*. This argument also applies to the active one-sided pieces at corners. Away from a strip placement the fixed-direction equations are nonsingular for each active line assignment. Indeed solving for the chord endpoints as functions of their levels leaves (M2) with determinant $1-F'H'$.

Near each zero the piecewise affine difference $H(F(y))-y$ is nonincreasing, and strictly decreasing close to any nonstrip zero. Its interior zero set is an interval, possibly a point. Otherwise a complementary interval between zeros would have a fixed nonzero sign inconsistent with the local behavior at one end. If the root interval has positive length, the two horizontal endpoint slopes agree on every open linear piece of it, and so do the two vertical slopes. The lengths $2h,2q$ are constant on those pieces and by continuity on the entire interval. Every interior point of the interval is a strip placement, and the property is closed.

Consequently $k(\theta)=q/h$ is single valued for each direction of $e$. It varies continuously by compactness and the positive area bound in A §4. Furthermore
$$
 k(\theta+\pi/2)=1/k(\theta).
 \tag{M3}
$$

<a id="s-m-04" name="s-m-04"></a>

### 4. What can keep a vertex fixed?

Suppose the claimed lower bound fails, and pass to a subsequence staying below it by a fixed margin. Every rhombus on $K$ has area at least $2r_{\rm in}(K)^2$ by A. Thus §2 forbids any regular interval on which all four vertices move.

On an interval without strip placements the solution is unique. There are finitely many edge assignments. With the unnormalized direction vectors $(1,z),(-z,1)$ for $z=\tan\theta$ the four contact equations at a fixed assignment are linear with polynomial coefficients. The solution is rational wherever nonsingular. The restrictions to closed edge segments are polynomial sign conditions after denominators are cleared. Thus each interval in a direction chart has a finite subdivision into open pieces and isolated transition points. Identical equalities can simply be kept. On any open piece some vertex must be fixed, since four nonconstant rational motions would have simultaneous nonzero speeds on a smaller piece. A contact fixed at an edge endpoint is allowed in this reasoning. In particular if a vertex is assigned either of two incident support lines its position is still fixed. Conversely the times when a nonconstant rational contact is at an endpoint are isolated on these pieces.

Relabel the fixed vertex as $a$, place it at zero, and rotate and scale the supporting line of the opposite point $p$ to $x=2$. That line misses $a$ by convexity and the two other vertices straddling the diagonal. Now
$$
 p=(2,2s),\quad m=(1,s),\quad
 b=(1+ks,s-k),\quad c=(1-ks,s+k).
 \tag{M4}
$$
Here $k$ is in the relabeled convention and $s$ varies with the direction. If the lines carrying $b,c$ are not parallel then $b+c=(2,2s)$ makes both affine functions of $s$. Both $k$ and $sk$ are affine, so $k$ is constant. If their lines are parallel, the sum identity forces them to be vertical. They must be opposite supports. Since $p$ also has a vertical support, the midpoint identity puts $a$ on the remaining support and this would be a strip placement.

For later use the fixed vertex lies at the end of the shorter diagonal. In (M4) the lines of $b,c$ have equations $x-ky=1+k^2$, $x+ky=1+k^2$. The half-planes containing zero must also contain $p$, so $2+2k|s|\le1+k^2$. This gives $k\ge1$ in the relabeled convention, and $k=1$ would force $s=0$ throughout, impossible.

Returning to the original labels, $k$ is locally constant on the complement of the closed strip directions, by continuity across the finite pieces. It cannot be identically one on any open nonstrip interval. If there are no strip directions, (M3) contradicts these facts.

<a id="s-m-05" name="s-m-05"></a>

### 5. Both endpoint orientations force the trapezoid

For a strip placement let the supporting strip have width $w$. The rhombus has minimum width $w$, so $K$, containing it and contained in the strip, has minimum width $w$ too. To see the fact about a rhombus, in any unit normal $n$ its width is $|U\cdot n|+|V\cdot n|$ for the equal side vectors $U,V$. On each open arc of fixed signs this is a positive linear projection and is strictly concave as a function of angle. Its minima occur only at side normals, where the two altitudes agree.

If two distinct unoriented minimum-width normals exist for $K$, a strip rhombus must attain that width at both of them. The supporting intervals of the two sets in each normal must coincide by containment and equal widths. Their intersection is exactly the rhombus. Thus $K$ itself is that rhombus and every strip rhombus must be $K$. There are only finitely many such diagonal directions. Constancy on the intervening intervals and continuity would again imply $k\equiv1$, impossible. We may therefore take a unique minimum-width strip and put it at $0\le y\le1$.

Use $\theta=0$ for a horizontal first diagonal. Neither axis orientation is a strip placement. Every strip placement satisfies $h|\sin\theta|=q|\cos\theta|=1/2$, so $k=|\tan\theta|$. The open nonstrip component containing zero has equal endpoint magnitudes $\theta_0$ because $k$ is constant there and the strip set is invariant under quarter turns. In detail there is a strip orientation on either side of zero before $\pm\pi/2$, and the endpoint tangent magnitudes agree. The component and its quarter-turn translate are disjoint, so $\theta_0\le\pi/4$. Equality gives the excluded constant one. Put
$$
 t=\tan\theta_0,\qquad R=1/t>1,\qquad
 l=(R+t)/2,\qquad u=(R-t)/2 .
$$
On a final open piece before the positive endpoint there is a stationary short-diagonal vertex. By a half-turn of the picture with simultaneous exchange of opposite labels if necessary, place this vertex $b$ at the origin on the bottom support, using its limiting position. At the positive endpoint the other vertices have coordinates
$$
 a=(-l,0),\qquad c=(-t,1),\qquad p=(u,1).
$$
For $z=\tan\theta$ just below $t$, the ray of $bc$ reaches $(-z,1)$ in the top segment between $(-t,1)$ and $(u,1)$. The line of this diagonal crosses the interior, so this is its unique second boundary point. The constant ratio gives
$$
 b=(0,0),\quad c=(-z,1),\quad
 a=\left(-\frac{R+z}2,\frac{1-Rz}2\right),\quad
 p=\left(\frac{R-z}2,\frac{1+Rz}2\right).
 \tag{M5}
$$
The moving vertices $a,p$ trace open straight portions of the convex boundary. Their lines support it, hence
$$
 K\subseteq\{0\le y\le1,\ -l+ty\le x\le l-ty\}.
 \tag{M6}
$$
At the **negative** endpoint take a limiting configuration. Its coordinates are
$$
 b=(s,0),\quad p=(s+l,0),\quad c=(s+t,1),\quad a=(s-u,1).
$$
The right inequality in (M6) at $p$ gives $s\le0$ and the left inequality at $a$ gives $s\ge0$. Thus $s=0$. The two limits supply all four corners of (M6). Convexity gives equality. Since $(-t,1)$ belongs to the top side, $t\le u$, equivalently $R\ge\sqrt3$. This proves the convex loop theorem.

<a id="s-m-06" name="s-m-06"></a>

### 6. Testing the missing midpoint in the exceptional case

Suppose $G$ is locally a finite union of segments near the trapezoid and $A(\Gamma_n)\to0$. Work in the normalization of (M1). Divide the network at intersections and ends. On any open edge, after taking a subsequence, at most one additional point can fail the crossing property at all sufficiently small fixed scales. Indeed take successively thinner strips along the edge, shortened by amounts tending to zero sufficiently slowly. Paths to the rest of the curve must escape at one of the two ends. Their longitudinal ranges from those ends are intervals with at most a vanishing intervening gap. Take limits of the two inner extremes. Every point strictly covered from one end has crossings over a fixed neighborhood in strips of vanishing thickness. This is the finite-network argument of §14 of the Planar Peg Notes.

Fix a generic $z\in(-t,t)$. All three moving contacts of (M5) avoid the finite exceptional list. Put $\lambda=(1-t^2)/2$. Keep the diagonal directions and the three supporting lines, allowing the fourth point to have height $s$ near zero. The unique solution has
$$
 b(s)=(-\lambda zs,s),\qquad
 S(s,z)=\frac{(R-ts)(1-s)(1+z^2)}2 .
 \tag{M7}
$$
Indeed $c-b=(1-s)(-z,1)$. Write $p-a=W(1,z)$. Substitution into $a_x-ta_y=-l,\ p_x+tp_y=l$ gives $W=R-ts$ and then $b_x=-\lambda zs$. This also proves nonsingularity for the three longitudinal coordinates and $b_x$ at fixed $s$.

If $b(-\epsilon)$ and $b(\epsilon)$ stay off $G$ and have opposite limiting inside/outside signs for some sufficiently small fixed $\epsilon>0$, the original curves have rhombi of area bounded below, a contradiction. To prove this use three actual crossing paths spanning the small contact ranges for $|s|\le\epsilon$, and take $b_x$ on an interval enclosing all its prescribed values with slack. Precondition the first four equations by the inverse linear matrix at fixed $z$. They differ uniformly by $o(1)$ from the three longitudinal displacements and horizontal displacement of $b$ from the exact solution at height $s$. They have opposite signs on corresponding faces. Add the signed distance of $b$ to $\Gamma_n$ as a fifth equation. On the two $s$ faces, wherever the first four equations vanish, its signs are opposite by clearance of the limiting endpoints. Homotope that fifth equation to $s$ or $-s$ according to the signs. No boundary zero occurs during the homotopy. The box theorem now gives nonzero degree. The original system therefore has a true zero. Formula (M7) and uniform closeness give a positive lower bound on area.

In particular, a filled interior just above the midpoint and an exterior just below it are incompatible with collapse whenever a generic such line sees those signs. For a network consisting of a filled convex polygonal chamber with exposed longer-base midpoint, even the trapezoidal exception is excluded. The assertion is local. If both sides carry the same sign the five-equation argument need not give a zero.

<a id="s-m-07" name="s-m-07"></a>

### 7. Other polygonal Jordan loops

Use D and E to obtain a compact connected shift-invariant family on the limiting polygon containing a nondegenerate rhombus. To recall why it has such a member, take a diagonal hit of a fixed interior point on the approximating full lifts and use cyclic noncollapse. For shift invariance take four circuits of the quotient circle in D §3. Since its one-circuit shift is odd, this uses all four labels. A Hausdorff limit of the whole lift retains invariance and connectedness. On the polygon itself genuine rhombi cannot shrink entirely to a point. Locally the curve would be a straight segment or two rays with common origin. Three vertices cannot be collinear, so on two rays the only possibility has two on each away from their common endpoint. They form two opposite sides on nonparallel lines, impossible. Thus the nondegenerate part is separated from total collapse, and connectedness keeps the whole family genuine. The diagonal-direction projection is connected and invariant under a quarter-turn, hence covers the circle.

Assume no parallel distinct edges and no edge direction bisecting two others. Write $a=m-u,p=m+u,b=m-v,c=m+v$ with $v$ a positive multiple of $Ju$. On a fixed assignment of edge lines opposite contacts cannot share a single edge, by cyclic order. Thus each opposite pair uses two nonparallel lines. Their scalar equations give
$$
 m=Tu+t_0,\qquad m=Sv+s_0,\qquad
 v=Mu+d,\qquad M=ST .
$$
For example $n_a\cdot Tu=n_a\cdot u$ and $n_p\cdot Tu=-n_p\cdot u$ for the two edge normals. Thus $T,S$ are involutions of trace zero and determinant $-1$, with eigenlines parallel to their respective edge pairs. In particular $\det M=1$. Orthogonality is
$$
 u\cdot Mu+u\cdot d=0.
$$
For $d=0$ there are only finitely many directions unless $M$ is skew-symmetric. In that case $M=\pm J$ and $S=\pm JT$. Since $\operatorname{tr} S=0$, $T$ is symmetric. Both involutions are reflections whose axes differ by $45^\circ$ modulo $90^\circ$. Their eigenlines violate the angle-bisector condition.

For $d\ne0$ put $u=he$. Away from finitely many directions,
$$
 h=-\frac{e\cdot d}{e\cdot Me}.
$$
If the denominator vanishes identically only directions with $e\cdot d=0$ are possible. Otherwise the formula gives a nonsingular fixed-direction solution. Indeed the remaining linear equation for $h$ after eliminating $m,v$ is $h(e\cdot Me)+e\cdot d=0$. In slope charts use unnormalized $e$ to obtain rational contact coordinates. The assignments and segment restrictions give finitely many intervals and points. Since all directions occur, some assignment carries an open interval.

If $a$ is fixed on such an interval, translate it to zero. The opposite point $p$ must move, since otherwise $u$ is fixed. As $b+c=p$ and their lines are nonparallel, $b,c$ depend affinely on the line coordinate of $p$. When the line of $p$ misses zero, (M4) makes $k$ constant. The velocities of $b,c$ are then mirror images in the direction of $p$'s line. A line of $p$ passing through zero would itself make the direction of $u$ constant. Thus the first case contradicts the angle-bisector condition and the second cannot carry an open interval of directions. The same proof works after a cyclic shift. All four contacts therefore move with nonzero speed on some smaller interval in open edges. Section 2 transfers a positive-area rhombus, a contradiction.

<a id="s-m-08" name="s-m-08"></a>

### 8. Scope of the limit argument

No inference here guarantees a polygonal loop in a limit, a bound on the length of that limit, or the two different signs in (M7). A limit can lose a closed outline through escape to infinity. A continuum with accumulating strands at every scale can defeat the measure estimate of §2. Even within finite networks a loop may be nonconvex with parallel or reflection-related directions. Each failure concerns a specific hypothesis of the proof.

[Return to contents](#contents) · [Next chapter](#ch-n)

---

<a id="ch-n" name="ch-n"></a>

## N. What the combined constraints leave open

<details>
<summary>Sections in chapter N</summary>

- [1. Three different conditions on a single placement](#s-n-01)
- [2. Why depth, order and whole arcs all appear](#s-n-02)
- [3. The different numerical constants](#s-n-03)
- [4. The weak question and what must degenerate](#s-n-04)
- [5. Other sources of constraints](#s-n-05)
- [6. Numerical work and how to read it](#s-n-06)
- [7. Precise stopping points](#s-n-07)

</details>

<a id="s-n-01" name="s-n-01"></a>

### 1. Three different conditions on a single placement

Return to the unit scale. In side coordinates let the contacts $a,b,c$ be true, $p=a+U+V$ be in the closed domain, and put
$$
 \Phi=(H-L,-f(p)),\quad U=b-a,\quad V=c-a,\quad
 S=\det(U,V)>0 .
$$
The target is a zero of $\Phi$ in $S\ge2$. Equivalently one can work entirely with true rhombi and maximize $hq$. The following distinctions matter even on the same component.

| Result | What is retained | What can vary |
|---|---|---|
| D, the marked sweep | All four contacts, equal sides, covering by diagonals | The short diagonal may shrink while the long one covers the disk. |
| G I, fixed side | Equality of sides, a prescribed length, two separation tests on the continuation | The angle can decrease before the fourth contact. |
| G II, the whole arc | A full boundary arc with parallel partners and a lower bound on separation | The longer side can stay longer at every true placement. |
| H §§5–7 | Both signs of the difference among genuine four-contact parallelograms | The true subsets carrying opposite signs need not meet. |
| H §§8–11 | Fixed area, fixed shorter side, connected passage to a fourth hit | The far point can be inside at equality and the other side longer at contact. |
| J | A signed count with four contacts, variable viewing directions and radial gain | A component of degree one can have a very small side ratio. |
| K | Two far components with balanced counts, plus two tests in a common low interval in the bounded radial case | Without that bound the near vertices can cross the threshold used to retain the interval. |

For example, a continuum in the closed upper half-plane can join opposite halves of the real axis along the unit semicircle. Every continuous test of the form $X-kY$ changes sign along it. Its distance from the origin is constantly one. The same issue survives if the continuum projects onto each member of an extra interval of prescribed lengths. One can take a product with that interval. These examples test the logical implication from connectedness and scalar signs. They make no claim of being configuration spaces of curves.

At a fixed shorter side $x$ the comparison is especially explicit. In G I, maintaining equality requires the fourth hit to occur in
$$
 \arcsin(2/x^2)\le\beta\le\pi-\arcsin(2/x^2).
$$
In H §8 one can instead fix area two and write the other side as $de\pm (2/x)Je$. The needed projection is $d_0=\sqrt{x^2-4/x^2}$. At a true hit the discrepancy is exactly
$$
 |Z|^2-x^2=(d-d_0)(d+d_0).
$$
A sequence of true hits on the fixed curve with $d-d_0\to0$ would suffice, even when $x$ varies over a bounded closed interval of admissible positive lengths. Compactness gives the four contacts and area two prevents collisions. Neither construction bounds that discrepancy at a hit. The signed counts can be restricted to common components because their end equations agree. They do not identify the individual members picked out by the two inequalities.

<a id="s-n-02" name="s-n-02"></a>

### 2. Why depth, order and whole arcs all appear

A chord can meet the interior in many intervals, and a Jordan arc closing it can wind more than once about a test point. A nonzero relative winding first gives a separation. A subdivision or approximation must then exhibit the actual open subsegment on the specified side of the curve. The interior and exterior assertions in B, D, F and G use different closing paths. Switching the side of the closing path without changing the winding argument can reverse the conclusion.

The short diagonal can cut off a narrow region extending very far. The example at the end of C has an actual rhombus of area $8t$ with the specified separation and an exposed square of area two elsewhere. Even a family of narrow cuts has no automatic implication for a different part of the boundary. Chapter E truncates the domain across an opening and follows the new rhombi until a contact meets the artificial boundary. At that instant the proof must either return to the old boundary or obtain information on how the region beyond the opening lies. An inscription using an artificial contact alone has no bearing on the target.

The whole-arc argument makes the obstruction more demanding. It prevents a description in terms of a single bad chord. One projection of the configuration set contains a full boundary arc with partners in the same frame. Fibers can be disconnected, their partners can turn back, and a partner in a true family need not have the height prescribed by an equal-side continuation. A statement about every point of the arc with *some* partner supplies no rule pairing that point with a prescribed partner.

Chapter I gives a geometric check at the sharp area. When $\varepsilon=10^{-3}$ the sole rhombus whose diagonal passes through the incenter has area $0.007$, while the displayed off-center example has area greater than $3.18$. The exact-area radial passage is present. Thus even complete control of that diagonal test cannot by itself prove the weak conjecture. The example does not satisfy strict area failure and does not realize all the simultaneous exclusions in this record.

<a id="s-n-03" name="s-n-03"></a>

### 3. The different numerical constants

The radius of a containing concentric disk, the radius of a disk of star centers, and the radius of a disk inside a rhombus play different roles.

- F §§5–6 give the sharp **area** bound for arbitrary Jordan curves with outer radius at most $2.9294r$ about the prescribed center. H §8 independently gives $2.929r$ through exact-area continuation.
- F §10 gives the sharp area bound with the indicated visibility from a central disk of radius $0.205r$. Visibility just from $O$ gives $8r^2/(3\sqrt3)$.
- J §7 imposes angular growth tests with no outer radius bound. A test can use different angles for the two senses of rotation.
- K §§2–8 give the sharp **altitude** bound $\sqrt2 r$ for star-shapedness about $O$ and outer radius at most $3.60r$. In particular the sharp area follows on this class.
- K §6 gives additional tests on angular widths and connected high sets under the same star-center assumption. The larger numerical radii there require the corresponding hypotheses on these sets.

The last construction keeps a component label for each high contact. One starts the two angular tests with an odd count in the same low interval. The use of the upper radius bound to keep that label is decisive. If a near contact reaches radius $2.06r$, one of the far contacts must escape the particular allowed disk during the relevant test. With the upper bound removed, such an escape need not violate any condition. For a general curve, even a radial direction at a low contact may carry a second point much farther out. Both failures have to be addressed to make the argument unrestricted.

<a id="s-n-04" name="s-n-04"></a>

### 4. The weak question and what must degenerate

A sequence disproving the weak assertion may be normalized by largest disks to $r=1$ and $A_n\to0$. At each stage one may apply the sharp-failure results. They also apply with a moving center and radius $\rho$ whenever the new disk is enclosed and $2\rho^2>A_n$. This is a simultaneous necessity with different existential witnesses. It does not give one family continuous in the chosen disk.

L forces macroscopic parameter arcs with endpoints approaching each other, small transverse chords on the long-side tests and large depth divided by opening. A bounded-turning constant therefore cannot remain bounded. M rules out a range of polygonal limit loops under a local length condition. For example a limit containing the outline of a rectangle of height two and width six, with locally finite length near that outline, has $\liminf A_n\ge2$. No sequence of boundary parametrizations and no location of the filled side are required for this example.

There is still no reason for an arbitrary limit to have such an outline. Even local boundedness of length is absent. Escape to infinity, nearby repeated strands, and failure of sign change across a limiting edge are separate issues. A proof from M would have to get a suitable four-contact transfer from hypotheses satisfied by every normalized collapsing sequence, or use the exclusions to prevent all remaining types of degeneration. Ruling out collapse would give some positive constant and would leave the optimal value as a further question.

<a id="s-n-05" name="s-n-05"></a>

### 5. Other sources of constraints

**Deformations and spectral selectors.** The Planar Peg Notes, §§12, 14, 18 and 22, are the sources for complementary cuts, finite networks, prescribed-vector counts and simultaneous crossings. Sections 26–29 discuss the selected rectangle area under deformation. Chapter B §9 gives the reparametrization of the derivative identity for the rhombus test. At a regular point one needs both stationarity in $t$ and a lower bound on the other derivative $G_k$. The scalar model with middle slope $\eta$ has predicted area $2\eta$ on the stationarity set. It shows what is lost by retaining only scalar identities. The further observation about a generic smooth curve in B §9 explains why the model itself is no geometric counterexample. An area-preserving deformation still changes angles. After pulling back a rectangle, the equality of adjacent lengths has to be proved separately.

**Small squares.** The Windmill Proof, Theorem 1, constructs sixteen-sided examples containing a closed unit disk with a unique square of side $h\sqrt2\,\delta^8$ for small positive $\delta$. Its two-scale method distinguishes contacts that approach a junction from contacts that stay away. Its exclusion is for squares. In particular a proof of weak Rhombic Big Peg cannot simply take a large square from each curve. In a limit containing rectangular loops, M applies to the unequal-diagonal problem under its length hypothesis.

**Contact moments.** The plane case of the Contact-Moment Exclusion manuscript uses a common chord length. If two unit directions in the plane have outer products summing to the identity, the matrix with those columns has product with its transpose equal to the identity, so the directions are orthogonal. With the length equality this selects a square. The unequal-length exclusion in that manuscript assumes dimension at least three. The two unequal perpendicular chords required here are not excluded by the planar theorem.

**Branch rigidity.** Chapter O gives the precise quantitative obstruction to inferring a large connected interval of rectangle shapes merely from existence for every angle. It applies even to strictly convex curves close to a circle. This is compatible with all convex rhombus bounds. A continuation using a nonzero degree on a specified common component has to establish that property from its own equations.

<a id="s-n-06" name="s-n-06"></a>

### 6. Numerical work and how to read it

The polygon searches varied the trial families and parameters to test shapes suggested by the exclusions, including narrow return passages, long extensions, folds, displaced chords and radial graphs. The affine and altitude calculations use different objectives. A small value in one column is not an upper bound for the area on the original curve.

For a simple illustration of the computational distinction, fix a vertex $a$ and three edges for $b,c,p$. Write each variable contact affinely in its edge parameter. The two scalar equations $a+p=b+c$ usually leave one parameter. Substitution into $|b-a|^2=|c-a|^2$ leaves a polynomial of degree at most two. Check the allowed edge intervals and reject zero area. A true solution gives a lower bound for the maximum. Even in exact arithmetic this anchor restriction can miss all-four-interior edge contacts. Rank loss, an identically vanishing polynomial, and extrema inside a family need separate treatment for an upper certificate. Sampling more anchors does not address those cases.

The rational coordinates and explicit proof in I do give an exhaustive statement **with the diagonal constraint**. The displayed examples were checked with rational arithmetic and the area-two passage was sampled at 6,561 numerical choices. Sampling plays no role in the proof for the continuous parameter range. None of the search outputs establishes an unrestricted counterexample.

<a id="s-n-07" name="s-n-07"></a>

### 7. Precise stopping points

One sufficient conclusion on the sharp side would be a connected subset of the true four-contact locus in $S\ge2$ meeting both signs of $H-L$. A second would be the vanishing discrepancy at the end of §1. Either gives the required equality by elementary compactness or connectedness. These are sufficient conditions, and a proof could instead find a different rhombus.

For the weak problem one could force a single member of any true family with a lower bound $hq\ge c>0$ uniform in the normalized curve. In this criterion the lower bound on the short half-diagonal may decay like $1/h$. Requiring a uniform positive short half-diagonal would ask for more. The estimates in L give upper bounds on this product under collapse, while M excludes specific ways of approaching that limit. Neither gives the uniform lower bound. The original unrestricted area question, its weak version, the unrestricted ellipse bound and the unrestricted thickness bound remain unresolved here.

[Return to contents](#contents) · [Next chapter](#ch-o)

---

<a id="ch-o" name="ch-o"></a>

## O. Appendix on macroscopic branch rigidity for rectangles

<details>
<summary>Sections in chapter O</summary>

- [1. The curve and the rectangle equation](#s-o-01)
- [2. Forbidden orientations](#s-o-02)
- [3. Every angle still occurs](#s-o-03)
- [4. Proof of the chord estimate](#s-o-04)
  - [Existence, uniqueness and the size of the midpoint](#s-o-05)
  - [The second-order term](#s-o-06)

</details>

> This appendix concerns rectangles of prescribed diagonal angle. Its counterexample concerns the angular span of a connected family. It leaves the area and thickness questions about rhombi open.

For a plane curve $\Gamma$, let $\mathcal R_\Gamma(I,s)$ consist of the triples $(c,v,\theta)$ with $\theta\in I$, $|v|\ge s$, and
$$
c\pm v,\quad c\pm\operatorname{Rot}_\theta v\in\Gamma.
$$
Here $\operatorname{Rot}_\theta$ is counterclockwise rotation by $\theta$. The vector $v$ is a half-diagonal, so $|v|$ is the circumradius.

**Theorem.** Put $I=[\pi/3,2\pi/3]$. For every odd integer $k\ge 3$ there is a real analytic, strictly convex Jordan curve $\Gamma_k$ enclosing the closed disk of radius $1/2$ about the origin with the following properties.

1. Every $\theta\in I$ occurs as the directed angle between the diagonals of an inscribed rectangle.
2. Every such nondegenerate rectangle has circumradius greater than $1/2$.
3. For every $s>0$ and every connected subset $\mathcal C$ of $\mathcal R_{\Gamma_k}(I,s)$,
   $$
   |\operatorname{pr}_\theta\mathcal C|\le \frac{2\pi+0.004}{k}<\frac{7}{k}.
   $$

The curves converge in $C^\infty$ to the unit circle. In fact, all the circumradii in the theorem converge uniformly to one.

This disproves the macroscopic connected-branch conjecture for rectangles. Given any proposed $a,b>0$, take $r=1/2$, $h=\pi/3$, and choose an odd $k>7/(bh)$ with $k\ge 3$. Property 3 applies in particular at $s=ar\sqrt h$. For example, $k=701$ bounds the angular span of every connected family by less than $0.01$ radians, whatever positive cutoff is used.

<a id="s-o-01" name="s-o-01"></a>

### 1. The curve and the rectangle equation

Write $u(\phi)=(\cos\phi,\sin\phi)$ and let $J$ be counterclockwise rotation by $\pi/2$. Set
$$
\alpha=10^{-3},\qquad \varepsilon=10^{-12}e^{-k},\qquad
A(x)=-\frac7{16}\cos(2x)-\frac1{16}\sin(4x).
$$
Define the curve by its squared polar radius,
$$
\Gamma_k=\left\{\sqrt{1+B(\phi)}\,u(\phi):\phi\in\mathbb R\right\},
\qquad
B(\phi)=2\varepsilon\sin(k\phi)
       +\frac{2k\varepsilon^2}{\alpha}A(k\phi).
\tag{1}
$$
The first perturbation changes sign at antipodal points because $k$ is odd. Thus it cancels when the two ends of a diameter are averaged. Its effect on the chord midpoint contributes at second order, where the function $A$ lets us control the sign of the rectangle equation.

For $j=0,1,2$ we have $\|B^{(j)}\|_\infty\le 3 k^j\varepsilon$, since $k^2\varepsilon<10^{-12}$ and $|A|,|A'|,|A''|\le 3$. The polar radius $\rho=\sqrt{1+B}$ is analytic and greater than $1/2$. The same bounds give $|\rho''|<1/4$, so $\rho^2+2(\rho')^2-\rho\rho''>0$. This gives strict convexity. Exponential decay of $\varepsilon$ gives $C^\infty$ convergence.

Fix $\phi$ and $\theta\in I$. Put $u_1=u(\phi)$ and $u_2=u(\phi+\theta)$. First seek two chords
$$
c\pm D_1u_1,\qquad c\pm D_2u_2
$$
with a common midpoint $c$ and positive half-lengths $D_i$. A rectangle occurs exactly when $D_1=D_2$. Use the phases
$$
x=k\phi,\qquad t=k\theta,\qquad y=x+t.
$$

**Chord estimate.** The two chords exist uniquely and depend continuously on $(\phi,\theta)$. They satisfy $|D_i-1|\le 4\varepsilon$ and
$$
\left|\frac{D_1^2-D_2^2}{2k\varepsilon^2}-F(x,t,\theta)\right|<10^{-6},
\tag{2}
$$
where
$$
F(x,t,\theta)=
\frac{A(x)-A(x+t)}{\alpha}
+\frac{1-\cos\theta\cos t}{\sin\theta}\sin(2x+t).
\tag{3}
$$
We prove the estimate in Section 4. First we show how it rules out long connected families.

<a id="s-o-02" name="s-o-02"></a>

### 2. Forbidden orientations

The strategy is to find a small periodic correction to $k\theta$ so that the corrected quantity cannot equal a multiple of $2\pi$ at an inscription. Set
$$
T=\tan(\theta/2),\qquad
d(x,\theta)=\frac{T}{1+\tfrac12\sin(2x)}.
$$
Throughout $I$ we have $1/\sqrt3\le T\le\sqrt3$ and $0<d<4$. We claim that no rectangle can satisfy
$$
t\equiv \alpha d(x,\theta)\pmod{2\pi}.
\tag{4}
$$

Indeed, write $z=\alpha d(x,\theta)$. In (3) we may replace $t$ by $z$ under (4). The choice of $A$ gives
$$
A'(x)=\bigl(1+\tfrac12\sin(2x)\bigr)
      \bigl(\sin(2x)-\tfrac14\bigr).
$$
The constant $1/4$ makes the product have mean zero, so that it has a periodic primitive. Taylor's theorem and $|A''|\le 3$ give
$$
\left|\frac{A(x)-A(x+z)}{\alpha}
     +T\bigl(\sin(2x)-\tfrac14\bigr)\right|
\le \frac{3z^2}{2\alpha}\le 24\alpha.
$$
The coefficient of $\sin(2x+z)$ in (3) differs from $T=(1-\cos\theta)/\sin\theta$ by $\cot\theta(1-\cos z)$. Its absolute difference is at most $z^2/2$. Consequently
$$
\left|\frac{1-\cos\theta\cos z}{\sin\theta}\sin(2x+z)
                 -T\sin(2x)\right|
\le z^2/2+Tz<9\alpha.
$$
Adding the two estimates gives
$$
F(x,t,\theta)\ge \frac{T}{4}-33\alpha
                 \ge\frac{1}{4\sqrt3}-0.033>0.1.
$$
By (2) the first chord is strictly longer than the second. This proves (4) is impossible.

Now let $(c,v,\theta)$ be any inscription on $\Gamma_k$ in the band $I$ with $v\ne0$. Choose $\phi$ with $u(\phi)=v/|v|$ and put
$$
P(c,v,\theta)=k\theta-\alpha d(k\phi,\theta).
$$
This is a single-valued continuous real-valued function on the inscription space. Indeed, $\sin(2k\phi)$ depends continuously on the unit vector $v/|v|$, independently of the choice of argument. By (4), $P$ omits every multiple of $2\pi$.

For any nonempty connected set $\mathcal C$ of inscriptions, $P(\mathcal C)$ therefore lies in one interval $(2\pi m,2\pi(m+1))$ for some integer $m$. It follows that
$$
2\pi m< k\theta <2\pi(m+1)+4\alpha
\qquad\text{throughout }\mathcal C.
$$
This proves property 3. Only connectedness of the image of a continuous function was used. In particular, the proof requires neither a path in $\mathcal C$ nor a continuous selection over its angular projection.

<a id="s-o-03" name="s-o-03"></a>

### 3. Every angle still occurs

For fixed $\theta$, put $w=2x+t$. Expanding the difference of the two values of $A$ in (3) gives
$$
\begin{aligned}
F &= U\sin w+V\cos(2w),\\
U &=\frac{1-\cos\theta\cos t}{\sin\theta}
                -\frac{7}{8\alpha}\sin t,\\
V &=\frac{1}{8\alpha}\sin(2t).
\end{aligned}
$$
If $|V|\ge 0.01$, the values at $w=0,\pi/2,-\pi/2$ are $V,U-V,-U-V$. The last two average to $-V$. Hence some value is at least $0.01$ and another is at most $-0.01$.

If $|V|<0.01$, then $|\sin(2t)|<0.00008$. If $|\sin t|\le1/2$, then $|\cos t|\ge\sqrt3/2$, forcing $|\sin t|<0.0001$. The first term of $U$ lies between $1/2$ and $2$. Whether $|\sin t|>1/2$ or $|\sin t|<0.0001$, this gives $|U|>0.4$, so $w=\pi/2,-\pi/2$ again give opposite signs with margins greater than $0.01$.

As $\phi$ varies, $w$ runs through all phases. Estimate (2) and continuity give an exact zero of $D_1^2-D_2^2$ for each $\theta$. The bound on $D_i$ proves property 2 and the uniform assertion about the radii.

<a id="s-o-04" name="s-o-04"></a>

### 4. Proof of the chord estimate

<a id="s-o-05" name="s-o-05"></a>

#### Existence, uniqueness and the size of the midpoint

For $p\ne0$ set $H(p)=B(\arg p)$. If $|p|,|q|\ge1/2$, their unit directions have distance at most $2|p-q|$. This follows by expanding $|p-q|^2$ in polar coordinates. The smaller angular distance is at most $\pi/2$ times the distance between unit directions. Thus
$$
|H(p)-H(q)|\le 10 k\varepsilon |p-q|.
\tag{5}
$$
We also use
$$
|a|\le 2\max_{i=1,2}|a\cdot u_i|
\quad(a\in\mathbb R^2),
\tag{6}
$$
since the smaller eigenvalue of the Gram matrix is $1-|\cos\theta|\ge1/2$.

For $p_{i,\pm}=c\pm D_i u_i$ write $H_{i,\pm}=H(p_{i,\pm})$. Subtracting and averaging the endpoint equations $|p|^2=1+H(p)$ gives the equivalent system
$$
\begin{aligned}
c\cdot u_i&=\frac{H_{i,+}-H_{i,-}}{4D_i},\\
D_i&=\sqrt{1-|c|^2+\frac{H_{i,+}+H_{i,-}}{2}}.
\end{aligned}
\tag{7}
$$
At any solution (5) gives $|c\cdot u_i|\le 5k\varepsilon$ even for arbitrarily short chords, since the factor $D_i$ cancels. By (6) and the second equation of (7),
$$
|c|\le 10k\varepsilon,\qquad |D_i-1|\le4\varepsilon.
\tag{8}
$$

For completeness, use the right sides of (7) to update $c,D_1,D_2$ simultaneously, recovering the new $c$ from its two projections. On the closed box (8) the endpoints have norms above $1/2$, and the same estimates show the update maps the box into itself.

Use the maximum of the Euclidean change in $c$ and the two absolute changes in $D_i$ as the metric. For inputs at distance $\Delta$, each endpoint moves at most $2\Delta$. By (5) each $H_{i,\pm}$ changes by at most $20k\varepsilon\Delta$. Using $D_i\ge1/2$ and $|H_{i,\pm}|\le3\varepsilon$, each updated projection changes by at most $26k\varepsilon\Delta$. By (6) the new centers differ by at most $52k\varepsilon\Delta$. The radicands change by at most $40k\varepsilon\Delta$, and the two square roots being compared sum to more than one. This is a uniform contraction. Its unique fixed point depends continuously on the directions, for instance by uniform convergence of the iterates starting at $(0,1,1)$. Every solution was already shown to lie in the box.

<a id="s-o-06" name="s-o-06"></a>

#### The second-order term

Put $\phi_1=\phi$, $\phi_2=\phi+\theta$, $x_1=x$, $x_2=y$. Define the vector $m$ by its two projections and write $b_i$ for the perpendicular projections,
$$
m\cdot u_i=\sin x_i,\qquad b_i=m\cdot Ju_i.
$$
Then $|m|\le2$. Since $k$ is odd and $A$ is $\pi$-periodic,
$$
H(u_i)-H(-u_i)=4\varepsilon\sin x_i.
$$
By (8), $|p_{i,\pm}-(\pm u_i)|\le 14k\varepsilon$. Replacing $H_{i,\pm}$ by $H(\pm u_i)$ in the first line of (7) costs at most $140k^2\varepsilon^2$ by (5). Replacing $1/D_i$ in the resulting expression by one costs at most $8\varepsilon^2$. Therefore (6) gives
$$
|c-\varepsilon m|\le 300 k^2\varepsilon^2.
\tag{9}
$$

The angular displacement of $p_{i,\pm}$ from $\pm u_i$ is
$$
\pm\varepsilon b_i+E_{i,\pm},
\qquad |E_{i,\pm}|\le500 k^2\varepsilon^2.
\tag{10}
$$
Indeed, in complex coordinates divide the endpoint by $\pm u_i$ to get $1+\zeta$ with $|\zeta|\le14k\varepsilon$ and $\operatorname{Im}\zeta=\pm c\cdot Ju_i$. The logarithm series gives $|\arg(1+\zeta)-\operatorname{Im}\zeta|\le|\zeta|^2$ for $|\zeta|\le1/2$. Apply (9).

Taylor expansion of $B$ at $\phi_i$ and $\phi_i+\pi$ now gives
$$
\frac{H_{i,+}+H_{i,-}}2
=2k\varepsilon^2\left(\frac{A(x_i)}{\alpha}+b_i\cos x_i\right)+E_i,
\qquad |E_i|\le 2000 k^3\varepsilon^3.
\tag{11}
$$
To see the bound, first drop $E_{i,\pm}$ in (10) at cost at most $1500 k^3\varepsilon^3$ by the first derivative bound. The Taylor remainders for the remaining displacements $\pm\varepsilon b_i$ are at most $6k^2\varepsilon^3$ by the second derivative bound. The constant terms from the sine cancel. Its linear terms add, and the linear terms from $A$ cancel.

Finally,
$$
b_1=\frac{\sin y-\cos\theta\sin x}{\sin\theta},
\qquad
b_2=\frac{\cos\theta\sin y-\sin x}{\sin\theta}.
$$
Hence
$$
b_1\cos x-b_2\cos y
=\frac{1-\cos\theta\cos t}{\sin\theta}\sin(2x+t).
$$
Subtract the squared second equations of (7). The term $1-|c|^2$ cancels. Substituting (11) and dividing by $2k\varepsilon^2$ yields (2), with error at most $2000 k^2\varepsilon<10^{-6}$. This completes the proof.

---

The construction separates the existence of large rectangles from their continuation in angle. It leaves the original uniform near-regular peg collapse question open.

[Return to contents](#contents)

---

<a id="edition-transition" name="edition-transition"></a>

[Edition contents](#edition-contents) · [Current questions](#ch-z)

---

<a id="ch-p" name="ch-p"></a>

## P. Sharp area at a star center without an outer radius bound

<details>
<summary>Sections in chapter P</summary>

- [1. Counting trial squares](#s-p-01)
- [2. Two graphs with odd total](#s-p-02)
- [3. Balance by widening an angle](#s-p-03)
- [4. A turn that must reach the curve](#s-p-04)
- [5. A long gap and a short interval](#s-p-05)
- [6. The longer jump and the contradiction](#s-p-06)
- [7. Radial segments and equality](#s-p-07)

</details>

**Theorem.** A Jordan curve enclosing an open disk of radius $r$ about a star center of its domain inscribes a rhombus of area at least $2r^2$. The constant is sharp on the circle.

No upper bound on the distance to the disk center is assumed. Only the four vertices need to be on the curve. The sides may leave the domain.

The proof develops the angular argument of [Chapter K](#ch-k). We count trial squares by the positions of two far vertices. The counts form a directed graph with odd total and balanced parity. Two different turns of the square force each source to have exactly one target, strictly farther along a linearly ordered list. This contradicts balance.

<a id="s-p-01" name="s-p-01"></a>

### 1. Counting trial squares

Normalize to the unit disk. First take a continuous radial graph of radius $\rho(\theta)>1$, with angles in degrees. Suppose there is no boundary rhombus of area at least two.

The proof uses only the parity of sign changes of functions of one variable. Count zeros modulo two by a small piecewise linear perturbation with only crossing zeros. This is well defined for a compact isolated set of zeros. Enclose it in finitely many disjoint intervals with zero-free ends and use the signs at those ends. Counts remain constant under continuous deformations if no zeros escape the indicated open conditions. We repeatedly use that the two counts
$$
 F=0,\ G>0\quad\text{and}\quad G=0,\ F>0
 \tag{1}
$$
are equal if $F,G$ have no common zero and $\{F\ge0,G\ge0\}$ stays compact inside the counting region. These are the two types of ends of the positive set after perturbation.

In coordinates rotated by $\theta$ put
$$
 B=b=\rho(\theta),\quad A=ae^{i\alpha},\quad a=\rho(\theta+\alpha),
$$
$$
 U=B-A,\quad V=e^{i\beta}U,\quad P=B+V,\quad C=A+V .
$$
This rhombus has area $S=L^2\sin\beta$, where $L=|U|$. Count angles $\theta$ for which $C$ is on the curve and $P$ inside. The count persists while $S\ge2$ because $P$ and $C$ cannot both be on the curve. For the sign tests one can use signed distance, positive inside.

<a id="s-p-02" name="s-p-02"></a>

### 2. Two graphs with odd total

At $\alpha=270^\circ,\ \beta=2\arctan(b/a)$ we have $C=-B,\ P=-A,\ S=2ab>2$. The radial excesses over $C,P$ are
$$
 F=\rho(\theta+180^\circ)-\rho(\theta),\qquad
 G=\rho(\theta+90^\circ)-\rho(\theta-90^\circ).
$$
They never vanish together. Under the shift $\theta\mapsto\theta+90^\circ$ the vector $(F,G)$ becomes $(-G,F)$. Its winding is $1$ modulo four. The parity of its crossings of the positive vertical ray is therefore odd. This is the first count in (1). Turn $\beta$ to $90^\circ$, then decrease $\alpha$ to $135^\circ$, keeping area above two, first by the sine formula and then because $L^2\ge a^2+b^2$.

At this starting square
$$
 P=(b+a/\sqrt2)(1+i),\qquad C=i(b+\sqrt2 a).
$$
Use two levels of open intervals on the angle circle, the components of $\{\rho>\sqrt3\}$ and $\{\rho>2\}$. At each level put an edge $i\to j$ if the count with the directions of $P,C$ in $i,j$ is odd. Both far radii exceed two, so these labels are locally constant on the compact counted set. Only finitely many edges occur. Loops are allowed. Each edge realizes a directed jump of $45^\circ$. The total is odd, and the lower bits are the sums modulo two of the upper bits under inclusion of intervals.

Reflecting the radial graph reverses every edge after reflecting the interval labels. Indeed, reflect the figure and exchange $A,B$ and $P,C$ to restore the prescription at $135^\circ$. Rule (1) exchanges which far point is inside. Both labels are protected whenever both points are in the closed domain.

<a id="s-p-03" name="s-p-03"></a>

### 3. Balance by widening an angle

We prove that every interval has the same incoming and outgoing parity. At either level fix an interval and use its angle $w$ as variable. Set
$$
 p=\rho(w),\quad x=\rho(w-45^\circ),\quad y=\rho(w+45^\circ),
 \quad u=\rho(w-90^\circ),\quad v=\rho(w+90^\circ).
$$
The outgoing count and the incoming count are respectively the zeros of
$$
 y-x-\sqrt2 v,\qquad x-y-\sqrt2 u,
$$
with $\sqrt2 p>x+y$. Indeed take $w$ first at $P$, then at $C$, using (1) to exchange the interior role. On each indicated zero the inequality is precisely the interior condition.

Apply (1) again, now exchanging each equation with $\sqrt2 p=x+y$. The relevant closed positive sets have $p\ge1+\sqrt2$, clear of interval ends. Since the two displayed expressions cannot both be positive, the sum of the two counts is the count of
$$
 \sqrt2 p=x+y,\qquad A=i(y-x)/\sqrt2\ \text{exterior}
$$
in the frame of $w$. Geometrically $A$ completes the square on the three contacts $xe^{-i45^\circ},p,ye^{i45^\circ}$.

Widen the angle $45^\circ\le\lambda\le90^\circ$, now taking $x,y$ at $w\mp\lambda$. Write $c=\cos\lambda$, $s=\sin\lambda$, $d=(y-x)/2$. Continue the count by
$$
 2cp=x+y,\qquad A=xe^{-i\lambda}+ye^{i\lambda}-p\ \text{exterior}.
$$
The equality makes the three contacts consecutive vertices of a rhombus. Indeed the difference of the squared lengths of the two sides meeting at $p$ is $(x-y)(x+y-2cp)$. Since $|d|<cp-1$,
$$
 |A|\le p(1-2c^2)+2s|d|<p(1+2c-2c^2)-2\le\tfrac32p-2 .
$$
Thus $|A|\ge1$ forces $p>2$ and preserves the interval label. The area $2cs(p^2-xy)=2cs(s^2p^2+d^2)$ then exceeds two, since for $c\ge1/2$ we have $8cs^3\ge2$, and for $c<1/2$ use $cp>1$ and $2s^3/c>2$. So $A$ cannot hit the curve. At $90^\circ$ the equation is impossible. The sum of the two counts is therefore even, proving balance at each interval.

<a id="s-p-04" name="s-p-04"></a>

### 4. A turn that must reach the curve

Put $H=\arctan 2$. For $90^\circ\le\alpha\le90^\circ+H$ turn $\beta$ down from $90^\circ$ to $\omega=-\arg U$. Thus $V=X+iY$ has $X>0,Y\ge0$. Write $\xi=\arg P,\ u=\arg C$ relative to $B$. Since $|P|^2=b^2+L^2+2bL\cos(\beta-\omega)$, the radius of $P$ increases from its square value
$$
 |P|^2=a^2+2b^2+2ab(\sin\alpha-\cos\alpha)>5 .
$$
The same square bound holds for $C$ with $a,b$ exchanged. At the radial end $P=b+L$ is exterior. Any true rhombus in this turn satisfies
$$
 aL\sin\alpha\le S<2
 \tag{2}
$$
because $\omega\le\beta\le90^\circ$. Thus $a<\sqrt3$ at every such hit. Indeed $L\ge a-\cos\alpha$. For $a=\sqrt3$, the function $(a-\cos\alpha)\sin\alpha$ is concave here. Its second derivative in radians is $-a\sin\alpha+2\sin(2\alpha)<0$. At the two ends the lower bounds for $aL\sin\alpha$ are $3$ and $3/\sqrt5+2\sqrt3/5$, both greater than two. Increasing $a$ only strengthens the resulting lower bound.

**An edge witness.** For every upper edge $i\to k$, there are directions $B,P,C$ in this order with $P$ in $i$, $C$ in $\overline k$, $B$ outside all lower intervals, and
$$
 0<\xi<u<H.
 \tag{3}
$$
Move the square to $\alpha=90^\circ$ and turn while $|C|>2$, keeping both labels. Since the radial end is empty, either $|C|=2$ is reached with $P$ inside or on the curve, or there is a true hit with $|C|\ge2$. Here $C=X+i(a+Y)$ and $X\ge a$. In the first case $b^2=4-2a(a+Y)<2$ and $u<60^\circ$. In the second case (2) gives $b<\sqrt3$ and $S=aX+bY<2$ gives $Y<1$, so $a+Y<2X$. This proves (3).

**Odd outgoing parity.** If an upper interval $i$ has odd outgoing count, there is a gap longer than $45^\circ$ in the lower set, and the lower interval $I$ containing $i$ has length below $H$.

For any fixed $\alpha$ in the given range, the odd outgoing count persists at the square with $P$ in $i$. Turning to the empty radial end must encounter a true hit, since otherwise that count would persist. By (2) such a hit has $a<\sqrt3$, so both high sets are proper.

<a id="s-p-05" name="s-p-05"></a>

### 5. A long gap and a short interval

Lift $i=(s_i,t_i)$ to the line and restrict to $\theta+\xi\in i$. The same argument gives a true hit for **any continuous choice $\alpha(\theta)$ in the range**. Indeed interpolate from $135^\circ$ to this choice at the square, then turn as before. The lifted counting region is bounded since $0\le\xi<90^\circ$, and the direction of $P$ cannot leave $i$ on a counted solution.

At $\alpha=90^\circ$, (2) gives $b<\sqrt3$, so $B$ precedes $i$ and the direction of $A$ is at most $s_i+90^\circ$. At $90^\circ+H$,
$$
 X\ge L\cos\beta>\sqrt{L^2-4/L^2}>3/2,\qquad
 X/\sqrt5+(1+2/\sqrt5)Y<2 ,
$$
using $L^2>2+4/\sqrt5$ and the expansion $S=\det(U,V)$. Thus $Y<3/4$, giving $\tan\xi<3/10$. The direction of $A$ now exceeds $s_i+90^\circ+H-\arctan(3/10)$.

For any angle $w$ strictly between the two bounds take
$$
 \alpha(\theta)=\max\{90^\circ,\ \min\{w-\theta,90^\circ+H\}\}.
$$
At the guaranteed hit neither endpoint can apply. The lower endpoint would give $\theta+\alpha\ge w$ and the upper endpoint $\theta+\alpha\le w$, both impossible by the bounds just proved. Hence $\theta+\alpha=w$, so $\rho(w)=a<\sqrt3$. This gives a gap of length $H-\arctan(3/10)>45^\circ$.

Take the intermediate angle $\alpha=180^\circ-H$ and put $c=1/\sqrt5,\ \sigma=2/\sqrt5$. By (2), $aL<\sqrt5$, whence $a<4/3$ and $b<\sqrt3$ using $L^2=a^2+b^2+2cab$. We claim
$$
 |C|<2,\qquad \tan u<6/5,\qquad \tan\xi<1/5 .
$$
Indeed $\sigma X+(1+c)Y<2$ and $X^2+Y^2>2+2c$ give $X>3/2$, $Y<1/2$. Indeed $X^2+((2-\sigma X)/(1+c))^2$ is too small on $[0,3/2]$ by convexity and evaluation at the endpoints. Thus $C_x=X-ca>7/6$ since $X^2>a^2+2ca+1-1/4>(7/6+ca)^2$. Also
$$
 C_y=\sigma a+Y<2/(1+c)-\sigma a(X/(1+c)-1)<7/5 .
$$
These give the angle bounds. For the radius, $S<2$ gives $C_x+vY<\sqrt5/a-ca$ with $v=(b/a+c)/\sigma>6/5>C_y/C_x$. Replacing $(C_x,C_y)$ by $(C_x+vY,C_y-Y)$ increases the norm. Hence
$$
 |C|^2\le(\sqrt5/a-ca)^2+(\sigma a)^2=5/a^2-2+a^2<4 .
$$
<!-- page -->

<a id="s-p-06" name="s-p-06"></a>

### 6. The longer jump and the contradiction

Let $I=(s_I,t_I)$ be the lower interval containing $i$. At the last hit $B$ precedes $I$ and $C$ follows $i$ since $b<\sqrt3$, $|C|<2$ and $0<\xi<u$. Thus $t_i-s_I<\arctan(6/5)$ and $s_i-s_I<\arctan(1/5)$. Reflection reverses the edges by interchanging the near contacts and using (1). By balance $i$ has odd incoming count too, so the reflected estimate gives $t_I-t_i<\arctan(1/5)$. The two angle bounds sum to $\arctan(35/19)<H$. Thus every lower interval containing an upper interval of odd outgoing parity is shorter than $H$.

**A larger jump.** Every lower edge also realizes a directed jump strictly between $H$ and $180^\circ$. Move the square from $\alpha=135^\circ$ to $225^\circ$, keeping both far radii above $\sqrt3$ by the square formula. At $225^\circ$ turn to $V=e^{i135^\circ}\overline U$. With $r=1/\sqrt2$ the two far points become
$$
 P=((1-r)b,a+rb),\qquad C=(-r(a+b),(1-r)a+rb).
$$
Both radii exceed their values $\sqrt3$ at $a=b=1$. Since $\det(P,C)>0$, the desired jump follows from
$$
 \det(P,C)-2P\cdot C=(3r-2)(a^2-ab+b^2)>0.
$$

Throughout the turn $0<\arg U<45^\circ$ and $45^\circ<\arg V<180^\circ$. Thus neither far radius has an interior minimum since $V$ avoids opposition to both $A$ and $B$. Also $\beta$ stays between $45^\circ$ and $135^\circ$, so $S\ge L^2/\sqrt2>2$. This preserves both labels.

**Conclusion.** Some upper interval has odd outgoing count. Cut the circle inside its gap from Section 5. Every edge between distinct intervals points forward in the resulting linear order, since a $45^\circ$ jump cannot cross the gap.

Every lower edge $I\to J$ satisfies
$$
 s_I+H\in J .
$$
Indeed, if $J$ is later than $I$, the larger jump gives $t_J>s_I+H$. By aggregation some upper edge goes from within $I$ to within $J$. Its witness (3) has $B$ before $I$ and $C$ at or after the start of $J$, giving $s_J<s_I+H$. For a loop the larger jump forces the interval itself to be longer than $H$, even if that jump wraps around the cut.

Thus each lower interval with an outgoing edge has exactly one. Its outgoing count is odd, so by aggregation it contains an upper interval of odd outgoing count. The bound above makes it shorter than $H$, excluding loops. Now the first interval with an outgoing edge has none incoming, contradicting balance.

<a id="s-p-07" name="s-p-07"></a>

### 7. Radial segments and equality

On a star-shaped Jordan domain each ray meets the boundary in a point or a segment, since the domain and its closure have initial intervals as radial sections. Hence a positive parametrization $r(t)e^{i\phi(t)}$ has nondecreasing argument lift. A decrease would give an intermediate direction met on both complementary arcs between two parameters off that ray. Approximate by radial graphs using angles $(1-1/n)\phi(t)+360^\circ t/n$ and radii $(1+1/n)r(t)$. The curves converge uniformly. Pass to a convergent subsequence of all four contact parameters. The parallelogram identity and equality of side lengths pass to the limit, and area at least two ensures four distinct vertices. Rescaling proves the theorem for every $r>0$.

In a circle any inscribed parallelogram is centered at the center of the circle, since the perpendicular bisectors of its sides meet there. Both diagonals of an inscribed rhombus are therefore perpendicular diameters. Its area is exactly $2r^2$.

**Scope.** The step that $P=b+L$ lies outside uses the radial graph assumption. With several contacts on that ray, the trial point may be inside. A second use of radiality is that a low contact excludes the entire direction from the corresponding high set. These are the places where general folds require additional arguments.

**Relation to K.** [K §§2–8](#s-k-02) also controls the altitude when the outer radius is at most $3.60r$. The two turns here remove the outer radius assumption for the area inequality. The unrestricted altitude question remains separate.

[Edition contents](#edition-contents) · [Next chapter](#ch-q)

---

<a id="ch-q" name="ch-q"></a>

## Q. A uniform bound from connected sections in one direction

<details>
<summary>Sections in chapter Q</summary>

- [1. Reduction and conventions](#s-q-01)
- [2. Two short caps](#s-q-02)
- [3. The odd count and the diagonal rule](#s-q-03)
- [4. Four boundary counts](#s-q-04)
- [5. A single-graph return](#s-q-05)
- [6. Transfer to the two exterior loops](#s-q-06)
- [7. Comparison on the exterior loops](#s-q-07)
- [8. Regularization and passage to arbitrary monotone boundaries](#s-q-08)

</details>

No diameter or slope assumption is made. We use an odd incidence count on an auxiliary Jordan polygon. Two short segments close that polygon. The main points are a return argument on a single graph and a parity comparison on two more loops made from the original exterior arcs.

**Theorem.** Suppose a Jordan domain contains an open disk of radius $r>0$ and its intersections with all lines of some parallel family are connected or empty. Then its boundary contains the four vertices of a nondegenerate rhombus of area at least
$$
                             10^{-6}r^2 .
$$
The order of the four positions on the original boundary is unrestricted.

<a id="s-q-01" name="s-q-01"></a>

### 1. Reduction and conventions

Normalize the disk to the open unit disk about zero, with the distinguished lines vertical. First let the boundary be two polygonal graphs $f<g$ on $(l,r_0)$ with common endpoints. Fix $0<h<1/100$. Suppose for a contradiction that every rhombus on the original curve has area strictly below $h^2/100$.

A rhombus in physical labels will have
$$
       U=B-A=P-C,\qquad V=C-A=P-B,\qquad |U|=|V|>0 .
       \tag{1}
$$
Its area is $|\det(U,V)|$, also half the product of its diagonal lengths. When $\det(U,V)>0$, its positive geometric order is $A,B,P,C$. Some tests below impose parameter order as well. In the exterior tests no order is imposed except that specified in each test.

All counts are modulo two. They are degrees on the indicated faces, equivalently counts after compatible arbitrarily small transverse regularizations. Section 8 specifies one common regularization and the treatment of potential degeneracies. Strict exclusions or contradictions obtained by taking limits apply to all sufficiently small regularizations.

<a id="s-q-02" name="s-q-02"></a>

### 2. Two short caps

From $1/2$ increase $u$ until the minimum Euclidean distance between the two graphs over $[1/2,u]$ is $h$. The minimum is continuous, starts above $h$ by the disk, and reaches zero at the right extreme. Choose a minimizing pair with **least sum of abscissas**. Similarly, on the left grow $[u,-1/2]$ outward and choose a minimizing pair with **greatest sum of abscissas** at the first distance $h$.

Write $X_L,X_R$ for the lower tips and $Y_L,Y_R$ for the upper. Retain the genuine graph arcs $F$ from $X_L$ to $X_R$ and $G$ from $Y_L$ to $Y_R$. Let $K_L,K_R$ be the straight caps $X_iY_i$ of length $h$, and $E_L,E_R$ the genuine exterior arcs joining the same tips through the original left and right extremes. Set
$$
            a=Y_{L,x},\qquad b=Y_{R,x},\qquad w=b-a\ge1,
            \qquad d_i=Y_{i,x}-X_{i,x}.
$$
The capped polygon $J=F\cup G\cup K_L\cup K_R$ has the following properties.

1. All cross-distances between $F,G$ are at least $h$, with equality only at the two tip pairs. Indeed a second pair in the retained part of a wing would violate the sum choice. Any pair at distance at most $h$ straddling a cut line $x=\pm1/2$ has both positions in the protected disk strip, where the vertical separation is much larger. Neither cap can meet either retained graph except at its own tips, by the distance bound. Thus $J$ is a Jordan polygon enclosing zero. Its positive direction is to the right on $F$.
2. On both caps $X_{i,y}\le Y_{i,y}$. Every point of $E_L$ has abscissa at most $a+h$ and every point of $E_R$ at least $b-h$. More particularly,
   $$
    Z\in E_L,\quad Z_y>Y_{L,y}\quad\Longrightarrow\quad Z_x<a ,
    \qquad
    Z\in E_R,\quad Z_y>Y_{R,y}\quad\Longrightarrow\quad Z_x>b .
    \tag{2}
   $$
   To check these assertions, remember that the **full** two graphs over each scanned interval were used before trimming. Over the abscissas between the two tips on a wing, the lower graph has distance at least $h$ from $Y_i$, and the upper at least $h$ from $X_i$. If the lower graph rose past $Y_{i,y}$ there, starting from $x=Y_{i,x}$ it would have to meet that level at horizontal distance less than $h$, or at the last tip with equality. The upper graph similarly stays above $X_{i,y}$. This proves the height order and (2), including the possible case of a horizontal cap. Reflection gives the corresponding assertion below $X_i$.

<a id="s-q-03" name="s-q-03"></a>

### 3. The odd count and the diagonal rule

Consider rhombi on $J$ in positive cyclic geometric and parameter order, modulo cyclic change of labels. The resulting regularized set is a compact one-manifold. The parity of the number of incidences of a generic point $O$ near zero on either diagonal is one.

Apply [S §1](#s-s-01) to the identity parameter map on the capped polygon. Counting the two-step quotient there counts each diagonal incidence exactly once here.

The following elementary restrictions hold.

* With all positions genuine on $F,G$, four on one graph are impossible by strict projection monotonicity because the two horizontal extremes would be adjacent in parameter and opposite geometrically. Two on each are impossible since both diagonals would be mixed and the area at least $h^2/2$. For three on one graph the diagonal having both ends on that graph has length less than $h/50$, because the other diagonal is mixed and at least $h$. All four abscissas lie in an interval of length less than $h/50$. Indeed the first and last of the three ordered positions on that graph form the short diagonal, and the parallelogram identity places the remaining abscissa between theirs.
* A cap can contain at most two contacts. Two on the same cap are consecutive and give side at most $h$. There cannot then be any contact on the other cap. The two remaining genuine contacts must be on a single graph. Indeed if they were mixed, the cap pair would have to be the two tips and the opposite side another minimizing pair, impossible at this small size. Moreover the farther cap contact in cap order from the common genuine graph cannot be the other graph's tip. Its adjacent genuine neighbor would be at least $h$ away, again forcing both tips and a second minimizing neighbor.
* With one cap contact and genuine positions on both graphs, the two neighbors of the cap contact are on different graphs by parameter order. With one contact on each cap, opposite contacts leave one genuine point on each graph. Adjacent contacts leave the two genuine positions on the same graph. A member spanning both caps cannot meet both at tips, since it would be all genuine with large horizontal span.

On configurations **other than adjacent contacts on different caps**, designate a diagonal by the following rule.

* With no cap contact use the diagonal through the lone contact of the minority graph.
* With one cap contact and genuine positions on both graphs use the diagonal through its two genuine neighbors. With three genuine contacts on one graph use the diagonal through the cap contact.
* With two contacts on one cap use the diagonal through the cap contact farther in cap order from the common genuine graph.
* With opposite contacts on different caps use the diagonal through the two genuine vertices.

The rules agree at transitions. For example in a genuine three-to-one placement an endpoint of the majority graph cannot be the middle of its three contacts. The only allowable exit from the two-on-one-cap case is through the nearer tip of the common graph.

For an oriented chord $XY$ let $K_{XY}(O)$ be the winding about $O$ of the positive parameter arc closed by the return chord $YX$. Name the designated diagonal $AP$ in positive order $A,B,P,C$. The parity
$$
                           K_{AP}(O)+K_{BC}(O)
$$
is independent of simultaneous reversal since $K_{YX}=1-K_{XY}$. It changes at an incidence of either diagonal and also at a switch of designated diagonal. Thus the odd incidence count forces an odd number of switches on the adjacent portions. It remains to prove their parity is zero.

<a id="s-q-04" name="s-q-04"></a>

### 4. Four boundary counts

On an adjacent portion name $A\in K_L$, $B\in K_R$, $C=A+V$, $P=B+V$. For the upper type $C,P\in G$ in positive order $A,B,P,C$. The lower type is its vertical reflection. In the upper case
$$
         |V_x|\le h,\qquad V_y>0,\qquad B_x-A_x\ge w-2h .
$$
Indeed $C_x\ge a$, $P_x\le b$ and orientation selects the positive vertical direction. In particular the other contacts are well away from the wrong tips and are not on either cap.

Let $n_{LF},n_{LG},n_{RF},n_{RG}$ count the endpoints of the upper adjacent portions according to the four possibilities $A=X_L,\ A=Y_L,\ B=X_R,\ B=Y_R$. At the first and fourth the designation just outside is $AP$, and at the second and third it is $BC$. Hence the switch contribution is
$$
             n_{LF}+n_{RG},\qquad
             n_{LF}+n_{LG}=n_{RF}+n_{RG}.
             \tag{3}
$$
The equality is the boundary count on the adjacent portions. By reflection it suffices to prove this switch contribution zero for the upper type.

<a id="s-q-05" name="s-q-05"></a>

### 5. A single-graph return

We show $n_{LG}=0$, and therefore $n_{RG}=0$ by horizontal reflection. Keep $A,C,P$ on $G$ with strictly increasing abscissas in that order. Allow $B$ on $K_R$ or on the final portion of $F$ with $B_x\ge b-1/4$, joined through $X_R$. Require (1), positive orientation, and
$$
        t=C_x-A_x=P_x-B_x>0,\qquad
        m=C_y-A_y=P_y-B_y\ge h/2 .
$$
We have $t\le h$, by the cap when used and by the small genuine span otherwise. At $A=Y_L$ these are exactly the $n_{LG}$ contacts.

On a wholly genuine portion $C$ is higher than both $A,P$ by more than $h/2$. Indeed $B_x$ is between $A_x,P_x$ and the entire upper graph there is above $B_y$ by at least $\sqrt{h^2-(h/50)^2}$, using the distance from $B$ and the order at $B_x$. Now $C_y=A_y+P_y-B_y$. A connected wholly genuine portion cannot run from $B=X_R$ to $B_x=b-1/4$. Otherwise the $C$ abscissas cover an interval of length greater than $1/5$. Minimize $g$ on that interval. At the minimizing $C$ at least one of $A,P$ is still on the interval and strictly lower, impossible. Thus this extra cut cannot be reached from the cap.

If a component from $A=Y_L$ reaches a different kind of end, the possibilities are $P=Y_R$ or $m=h/2$. The other upper-tip exits are precluded by order and $B=Y_R$ would require $P_x>b$. The side is at least $h/2$ and the three positions on $G$ are ordered, so a collision would require $B=C$. This is impossible (on the cap only $Y_R$ could coincide with an upper point). Both possible exits satisfy
$$
             A_x\ge b-4h,\qquad A_y\le Y_{R,y}+4h .
             \tag{4}
$$
At $P=Y_R$ use the small genuine diagonal $AP$, or the side $|B-P|\le h$ on the cap. At $m=h/2$ the member uses the cap and its side is at most $2h$.

Along a path from $A=Y_L$ to such an exit the $C$ abscissas sweep from at most $a+h$ to beyond the final $A_x$. Thus at each abscissa $x$ of the sweep there is a smaller abscissa $x'\in[x-h,x)$ with
$$
                           g(x)\ge g(x')+h/2 .
                           \tag{5}
$$
On $[b-0.6,b-0.4]$ one also has $g(x)\ge Y_{R,y}-h$. In fact the first sweep of this band occurs with $B$ on the cap, since transition to a genuine member at $B=X_R$ is already close to $b$. In the band $B_x-A_x>t$, so side equality and $m>0$ give $m>|B_y-A_y|$ and $C_y>B_y$.

Starting at the last $A_x$ of (4), iterate (5) backwards until the band is reached. Infinite iteration is impossible by boundedness of the fixed graph. The iteration takes at least $(0.4-4h)/h$ steps, contradicting (4) and the lower bound in the band. Thus the test has even boundary count at $A=Y_L$. This proves the assertion.

<a id="s-q-06" name="s-q-06"></a>

### 6. Transfer to the two exterior loops

Assume the upper switch contribution is odd. By (3) and §5,
$$
                    n_{LF}=n_{RF}=1,\qquad n_{LG}=n_{RG}=0.
                    \tag{6}
$$
At $A=X_L$ the two genuine upper positions are strictly interior, so $d_L<V_x<\max(0,d_R)$. At $B=X_R$ one has $\min(0,d_L)<V_x<d_R$. The two nonempty tests imply
$$
                                  d_L<d_R .
                                  \tag{7}
$$
By horizontal reflection if needed arrange $X_{L,y}\le X_{R,y}$. Reflection exchanges and negates the two offsets, preserving (7).

Use the following three four-parameter boxes, always imposing (1) and $V_y>0$. Each entry is the whole indicated arc.

| Test | $A$ | $B$ | $C$ | $P$ |
|---|---|---|---|---|
| I | $E_L$ | $K_R$ | $G$ | $G$ |
| II | $E_L$ | $K_R$ | $K_L$ | $G$ |
| III | $E_L$ | $E_R$ | $K_L$ | $G$ |

Throughout these tests $A_x\le a+h$, $C_x\ge a-h$, $B_x\ge b-h$, $P_x\le b$. Thus
$$
           -2h\le V_x\le h,\qquad U_x\ge w-2h,\qquad V_y>|U_y| .
           \tag{8}
$$
In particular $V_y=0$ cannot be reached, $C_y>B_y$, $P_y>A_y$, and both diagonals have horizontal projections at least $w-4h$. The area is at least $(w-4h)^2/2$, so all-genuine faces are excluded. The left two positions are horizontally close to $a$, the right two close to $b$. This also prevents any collision or swapped order of the two contacts on $G$ in I.

* In I the two $A$ endpoints have total count one by (6). The $B$ endpoints are genuine. At $P=Y_R$ the side $|P-B|$ is at most $h$, impossible. Therefore the face $C=Y_L$ has count one.
* In II that same face has count one. The face $C=X_L$ is impossible since $C_y>B_y\ge X_{R,y}\ge X_{L,y}$. The $A$ endpoints would give $|A-C|\le h$ and $P=Y_R$ would give $|P-B|\le h$. Thus the sum at the two $B$ tips is one.
* In III the same $B$ tips still have total count one. The $A$ tips are impossible as before, and both $C$ tips would be all genuine. Therefore $P=Y_R$ has count one.

The horizontal estimates exclude the unmentioned wrong-end tips of $G$. The last count is consequently
$$
           \#\{\,A\in E_L,\ B\in E_R,\ C\in K_L,\ P=Y_R\,\}=1 .
           \tag{9}
$$

<a id="s-q-07" name="s-q-07"></a>

### 7. Comparison on the exterior loops

Form the closed parameter loops $\Lambda_L=E_L\cup K_L$ and $\Lambda_R=E_R\cup K_R$, without needing either loop to be embedded. Put $A,C$ on $\Lambda_L$ and $B,P$ on $\Lambda_R$. Again use (1) and $V_y>0$. Since all left abscissas are at most $a+h$ and all right abscissas at least $b-h$, we have
$$
        U_x\ge |V_x|+w-2h,\qquad V_y>|U_y|,\qquad V_y\ge w-2h.
        \tag{10}
$$
Indeed for $V_x\ge0$ use $B_x-C_x$, and for $V_x\le0$ use $P_x-A_x$. Again both diagonals span the horizontal gap. Every solution must contain a cap contact since otherwise it is a large original rhombus. The two positions on the same loop cannot both lie on its cap, by their side length. The upper roles $C,P$ are strictly higher than both lower roles $A,B$.

The total count at $P=Y_R$ on these loops is even. For example vary the parameter of $P$ on the right loop from $Y_R$ to a position of minimum ordinate (or a nearby sufficiently low position after regularization). The other three parameters are on closed loops. There is no exit at a degeneracy by (10), and $P_y-B_y\ge w-2h$ excludes the final value. At $P=Y_R$ the point $B$ must be in $E_R$ and exactly one of $A,C$ is on $K_L$. Subtracting (9) from the even total gives
$$
           \#\{\,A\in K_L,\ B\in E_R,\ C\in E_L,\ P=Y_R\,\}=1 .
           \tag{11}
$$

Keep $A\in K_L$, $C\in E_L$ and allow $B,P$ in that order along $E_R$ from $X_R$ to $Y_R$. There is no exit through the order diagonal by (10), an $A$ tip would be all genuine, and a $C$ tip would give short side. Thus (11) forces
$$
           \#\{\,A\in K_L,\ B=X_R,\ C\in E_L,\ P\in E_R\,\}=1 .
           \tag{12}
$$

Finally take $A\in K_L,B\in K_R,C\in E_L,P\in E_R$. By (10) and the short caps, $C_y>Y_{L,y}$ and $P_y>Y_{R,y}$. Thus (2) gives
$$
                            C_x<a,\qquad P_x>b .
                            \tag{13}
$$
At the nonempty face (12) we get $d_R<V_x<\max(0,d_L)$. In conjunction with (7), this forces $d_L<d_R<0$.

Consequently $A=X_L$ is impossible because it would require $V_x<d_L$ from the left and $V_x>d_R$ from the right. Also $B=Y_R$ is impossible since then $V_x>0$ while $C_x<a\le A_x$. It remains to count $A=Y_L$. Keep $B\in K_R,P\in E_R$ and allow $A,C$ in that order on $E_L$ from $Y_L$ to $X_L$. The $B$ tips are genuine, the $P$ tips impossible, and no order collision occurs. The only alternative end $C=X_L$ would give $C_y>B_y\ge X_{R,y}\ge X_{L,y}$, impossible. Hence $A=Y_L$ has even count.

In the last double-cap box both $C,P$ tip faces are impossible by side length. We have just shown that among the four $A,B$ tip faces only (12) is odd. This contradicts boundary parity. The upper switch contribution is even, and the reflected proof does the same for the lower. This contradicts §3.

<a id="s-q-08" name="s-q-08"></a>

### 8. Regularization and passage to arbitrary monotone boundaries

Here are details ensuring that the comparisons of counts refer to the same tests even for polygonal data. The capped polygon has a local strictly monotone projection near every parameter. This is immediate along the graphs and the caps, and at a join the two outgoing rays make an angle at least $\pi/2$ because of the closest-pair property. A projection separating the two rays is then strictly monotone through the join. Hence on the fixed polygon there is a positive lower bound for the side of a cyclic rhombus. Otherwise a sequence would collapse to one point, placing all four parameters in a single monotone chart. A single diagonal collision at positive size is impossible by cyclic order on the embedded polygon.

Take a small positive side cutoff below the minimum on $J$ and below $h/10$. All auxiliary tests have their own strict positive side bounds. Work on compact neighborhoods of the relevant nondegenerate roots, using one abstract graph with edges $F,G,K_L,K_R,E_L,E_R$ and four tip vertices. Smoothly perturb the position maps on its individual open edges, keeping common endpoint values at each vertex. One can use the original polygon subdivisions and piecewise smooth perturbations, treating the subdivision points as additional marks. At each root the four parameter positions are distinct, so their four images vary independently under localized perturbations, including perturbations of any marked values. A finite family of such variations works by compactness. The three scalar rhombus equations are regular in the position variables at a nondegenerate geometric rhombus. Sard's theorem on the finitely many parameter strata gives transverse one-manifolds, transverse isolated roots on each singly marked face, and no roots on doubly marked faces. At each simple singly marked root there is one continuing arc on each incident parameter side, by the implicit function theorem in the other three variables. This allows any of the specified edge concatenations. Cyclic relabelling and the use of equivalent equations multiply local equations by invertible changes and preserve all mod-two counts. A generic choice of $O$ makes incidences transverse and disjoint from these faces and each other.

The cutoff itself cannot acquire roots for sufficiently small perturbations, by the compactness argument on $J$. All strict exclusions at fixed positive size used on $J$ or on the auxiliary boxes persist. In §5 the graph arcs can remain strictly horizontally monotone, by sufficiently small piecewise $C^1$ perturbations on the finite subdivisions. The two artificial cuts can be taken at nearby transverse levels. All estimates there have ample margin, for example one may replace $t\le h$ by $t\le 2h$ and the lower bound on the increment by $0.49h$, with the same contradiction. If a face is asserted nonempty by a persistent odd count, one may also take a limit along the regularizations to obtain an unperturbed witness. It cannot be a doubly marked root on any prohibited tip face, by the stated side or all-genuine exclusions. In particular (7) and the strict conclusions from (13) are statements about the original tips. No horizontal monotonicity of an exterior parameter arc was required.

For the initial reduction, a Jordan domain with connected open vertical sections is bounded by two weakly $x$-monotone arcs between a leftmost and a rightmost point. Indeed a boundary position on an interior projection line outside the closure of its open domain section must be a local extremum of the boundary projection. Otherwise there are boundary positions, hence interior positions, arbitrarily close to it on both sides of the line. By Jordan–Schoenflies there are arbitrarily small topological disk neighborhoods there whose intersection with the domain is connected. Choosing one disjoint from the closed domain section gives a contradiction. The values at local extrema of a continuous function on the parameter circle are countable (use maxima and minima on rational compact parameter subintervals). For every other interior projection value the line therefore meets the boundary in exactly the two ends of its open domain section. A reversal on either arc between chosen extreme positions would repeat an open interval of projection values on that arc, which the other arc also crosses. This proves weak monotonicity.

Choose regular projection values tending to the two extremes from inside, at which the boundary has just the two positions described above. Retain the two disjoint compact arcs between these lines. Make the horizontal parameter strictly increasing on each arc, read from left to right, by interpolating its abscissa with a strictly increasing affine function having the same endpoint values. Use sufficiently small positive weights that the arcs remain disjoint, and approximate by polygonal interpolation through fine parameter subdivisions, again retaining disjointness and exact tips. The resulting graphs are strictly ordered. At each cut join the two tips to a common point at the original extreme abscissa and halfway between their ordinates. These short-width triangular caps approach the original extreme faces in Hausdorff distance. Indeed weak monotonicity makes the omitted boundary converge to the connected vertical extreme segment (possibly a point), with the cut tips tending to its ends. Thus the whole polygons converge in Hausdorff distance to the boundary. At a fixed regular projection value sufficiently close to zero their two ordinates bracket zero, by compactness and regularity. Consequently they enclose disks about zero of radii tending to one from below, since they miss every fixed smaller closed disk for all sufficiently late indices.

Apply the polygonal result after rescaling. For fixed $h$ the four positions pass to a subsequential limit by compactness, remaining distinct by the positive area bound. Letting $h\uparrow1/100$ gives the asserted $10^{-6}$.

**What is uniform.** The proof needs no control on the parts outside the two caps. The estimates in the last two boxes use the horizontal gap, which is already present at the unit disk scale. The perturbation size, the number of polygon edges and the cutoff used in the cyclic family may depend on the polygon. They do not enter the final constant.

The next chapter treats balanced horizontal extents, where the same section hypothesis gives the sharp constant. The case of two open intervals per vertical section has extra exits in the comparison above. See [Chapter Y](#ch-y) for the distinction between that case and the stronger restriction on *all* line directions.

[Edition contents](#edition-contents) · [Next chapter](#ch-r)

---

<a id="ch-r" name="ch-r"></a>

## R. Turning constants, balanced extents and logarithmic arms

<details>
<summary>Sections in chapter R</summary>

- [1. A quantitative consequence for quasicircles](#s-r-01)
- [2. A sharp bound from a path of midpoints](#s-r-02)
- [3. Two logarithmic arms with a concentric circular connector](#s-r-03)
- [4. Two logarithmic arms with a radial segment](#s-r-04)
- [5. Where the spiral constructions stop](#s-r-05)

</details>

The first estimate here depends on a geometric parameter of the boundary. The next three results give sharp area on classes specified by a projection or by the exact equations of the boundary. In the spiral cases the disk center can be anywhere in the domain. The accumulation point of the arms belongs to the boundary.

<a id="s-r-01" name="s-r-01"></a>

### 1. A quantitative consequence for quasicircles

Use the convention that $K$ is the diameter bounded-turning constant, so the smaller diameter of the two arcs between any boundary points $X,Y$ is at most $K|X-Y|$. Here $K$ measures the geometry of boundary arcs. A quasiconformal dilatation would be a different parameter. Write $r$ for the radius of the prescribed disk.

**Consequence of Chapter L.** The estimate in [L §§1–2](#s-l-02) gives
$$
          A(\Gamma)\ \ge\ 2r^2\min\left(1,\frac{\sqrt{4K^2-1}}{K^2}\right).
$$
Indeed either a cyclic square enclosing the disk center has area at least $2r^2$, or a cyclic rhombus has a side through the center and side length $L\ge2r$. Write $h\ge k$ for its two half-diagonals. Each of the complementary arcs joining the short diagonal endpoints contains the endpoints of a side, so $2Kk\ge L$. With $M=\sqrt{4K^2-1}$ this gives $1\le h/k\le M$ and
$$
        2hk=\frac{2L^2}{h/k+k/h}\ \ge\ \frac{8r^2M}{1+M^2}.
$$
In particular the sharp area conclusion holds for $1\le K\le\sqrt{2+\sqrt3}=1.93185165\ldots$. For fixed $K$ this proves the weak conjecture and for unbounded $K$ the displayed constant tends to zero. The dependence on $K$ is essential to this argument.

Every simple polygon is a bounded-turning quasicircle for some finite constant. The assertion is local on the edge interiors and at each of the finitely many corners, and compactness treats the other parameter pairs. A bound independent of this constant on all quasicircles implies the unrestricted Jordan-curve bound by uniform simple polygonal approximation, keeping any smaller concentric disk inside and passing to the positive-area contact limit. This includes the sharp constant. The converse is immediate.

<a id="s-r-02" name="s-r-02"></a>

### 2. A sharp bound from a path of midpoints

**Proposition.** Let $L,R$ be distinct points of a Jordan curve $\Gamma$, and $\Gamma_1,\Gamma_2$ its two closed arcs between them. Let $J$ be a proper simple line in the plane through $M=(L+R)/2$. Suppose that the two sets
$$
  \{(L+X)/2:X\in\Gamma,\ X\ne R\},\qquad
  \{(R+X)/2:X\in\Gamma,\ X\ne L\}
$$
lie in opposite complementary components of $J$. Suppose further that every chord with one endpoint on each arc and midpoint on $J$ has length at least $2a>0$. Then $\Gamma$ inscribes a rhombus of area at least $2a^2$.

Parametrize both arcs from $L$ to $R$ by $s,t\in[0,1]$ and use the signed distance of their midpoint to $J$. It is negative on the two edges at $0$ and positive on the two at $1$, except for the two corners $(0,1),(1,0)$ where it vanishes. Its zero set contains a continuum joining these corners. Indeed a piecewise linear approximation preserving the strict edge signs and vanishing at the two corners has a joining path after a generic perturbation, by pairing the ends of the zero arcs. One can use a triangulation having just one triangle at each of the two corners. Let the error tend to zero and take a Hausdorff limit.

Use a coordinate on $J$ obtained from a homeomorphism to the real line. Extend this coordinate continuously off $J$ on a compact neighborhood of the midpoint set, or use an ambient homeomorphism taking the proper line to a straight one. Join the corners by paths in arbitrarily small neighborhoods of the continuum. Record on each path the extended midpoint coordinate and the angle of the unoriented chord modulo $\pi$. This gives a closed curve in a cylinder with **odd** angular winding, since the oriented chord reverses from one end to the other.

Every such curve meets its translate through $\pi/2$. For example if they were disjoint, approximate by a polygonal loop still disjoint from its translate. Split the polygonal loop into simple cycles at crossings. One cycle is essential by odd winding. An essential simple cycle separates the two ends of the cylinder, so it and its translate are strictly ordered from bottom to top. Translation preserves that order and exchanges the two cycles, which is impossible.

Take a limit of intersecting pairs. The midpoint coordinates now agree on $J$, so the midpoints themselves agree. The chords are perpendicular and have lengths at least $2a$. They are the required diagonals.

**Application.** Suppose a Jordan curve encloses the open unit disk, has unique left and right extreme points with abscissas $-d$ and $d$, and the portions in the open strip $|x|<1$ above and below the disk lie on separate arcs between those extreme points. Take the vertical axis as $J$. All chords in the proposition have abscissas $x,-x$. Their lengths are at least two when $|x|\ge1$ by projection, and otherwise by the vertical separation $2\sqrt{1-x^2}$ together with the horizontal separation $2|x|$. This proves the sharp bound even when the two arcs fold outside the strip.

For a domain with connected vertical sections and matching horizontal extents about the disk center the same conclusion holds with arbitrary vertical boundary segments. Indeed its boundary consists of two weakly monotone arcs between a chosen leftmost and rightmost point. To see this, at an interior abscissa the section is an open interval. Any boundary point above the upper end forces the entire intervening vertical segment to be boundary, by approximating with interior points and using vertical convexity. The lower end is similar. Only countably many lines carry nontrivial boundary segments, since they contain disjoint open boundary arcs. Thus densely many interior abscissas have exactly two boundary contacts. Any decrease on an arc traversed from left to right would give three distinct crossings of that arc and one more of the other arc at such a level.

Use a fine mesh of levels with exactly two boundary contacts and linearly join successive lower and upper samples, with the chosen common extreme endpoints. The two graphs are disjoint away from the endpoints. They enclose any slightly smaller disk for fine meshes by uniform continuity of the disk profile. Every point of either polygonal arc has a point on the original corresponding arc with the same ordinate and horizontal error at most the mesh, by the intermediate value theorem. Thus a limit of the polygonal rhombi gives the sharp bound. The polygonal rhombi obtained above are cyclic since the order of the two lower abscissas is reversed on the upper graph for the matched opposite endpoints. This order passes to the limit by matching the ordinates successively along each sampled arc.

<a id="s-r-03" name="s-r-03"></a>

### 3. Two logarithmic arms with a concentric circular connector

Consider two arms with a common limiting pole and an outer circular connector centered there. Up to similarity, reflection and relabeling, the domain is
$$
 \Omega=\{r e^{i(t\log r+\phi)}:0<r<1,\ -\alpha<\phi<\alpha\},
 \qquad t>0,\quad 0<\alpha<\pi .
$$
The logarithmic rates must agree, since a nonzero difference of the rates would force infinitely many intersections near the pole. The choice of either circular connector is covered by varying $\alpha$. We prove that the boundary inscribes a rhombus of area at least $2\rho^2$ for every disk of radius $\rho$ in $\Omega$. This proof uses only the circular connector, the two arm equations, and elementary estimates.

#### Two inradius bounds

Set $u=\exp(-\alpha/t)$ and write $d$ for the modulus of the disk center. The radial diameter of the disk belongs to a connected interval on a fixed ray, so
$$
 \frac{d-\rho}{d+\rho}\ge u^2,\qquad
 \rho\le\frac{1-u^2}{2}.
$$
There is also a combined bound
$$
 \rho\le\frac{\alpha}{\alpha+\sqrt{1+t^2}}.
$$
Indeed, put $q=\rho/d<1$ and divide by the disk center. The image of $|z-1|<q$ in logarithmic coordinates, translated by $-\frac12\log(1-q^2)$, is given near the origin by
$$
 \sqrt{1-q^2}\cosh x<\cos y,\qquad |y|<\pi/2.
$$
This image contains $x^2+y^2<q^2$ because
$$
 (1-q^2)\cosh^2 x\le(1-q^2)e^{x^2}
 \le\frac{1-q^2}{1-x^2}<1-y^2\le\cos^2 y.
$$
Here $\tanh x\le x$ for $x\ge0$ proves the first inequality. In log coordinates the arm strip has width $2\alpha/\sqrt{1+t^2}$, hence $q\le\alpha/\sqrt{1+t^2}$. Now $d+\rho\le1$ gives the asserted bound.

#### The two constructions

Write $c=\cos\alpha,\ s=\sin\alpha$.

If $u\ge2c-1$, choose $\delta=\arccos((1+u)/2)\le\alpha$. The three points $1,e^{i\delta},e^{-i\delta}$ on the connector together with the arm point $u$ form a rhombus. In fact $e^{i\delta},e^{-i\delta}$ are opposite, with midpoint $(1+u)/2$. Put $v=\cos\delta$. Half its area equals $\sin\delta(1-v)$, and
$$
 \rho^2\le4v^2(1-v)^2\le\sin\delta(1-v).
$$
The last comparison follows from $4v^2\tan(\delta/2)=4v^2\sin\delta/(1+v)\le 2v\sin\delta\le1$.

If $u<2c-1$, let $r=1/(2c-u)$ and $\theta=t\log r$. Then $-\alpha\le\theta<0$ since $2c-u\le2-u\le1/u$. On the two arms take points $r e^{i(\theta\pm\alpha)}$. Their midpoint $rc e^{i\theta}$ also bisects the segment joining $ru e^{i\theta}$ on an arm to $e^{i\theta}$ on the connector. These are perpendicular diagonals, so half the area is
$$
 H=\frac{s(c-u)}{(2c-u)^2}.
$$
We check $H\ge\rho^2$ below. Neither construction needs the pole as a vertex.

#### Elementary inequality in the second case

Put $p=\tan(\alpha/2)$, $a=1-p^2$, $b=1+p^2$ and $z=(a-bu)/(2p)$. Thus $0<p<1/\sqrt3$, $p<z<a/(2p)$, $c=a/b$ and $s=2p/b$. From the second disk bound,
$$
 \rho^{-2}\ \ge\
 \left(1+\sqrt{\alpha^{-2}+\log^{-2}u}\right)^2
 \ \ge\ (1+1/(2p))^2+\frac{u}{(1-u)^2}.
$$
The final step uses $\alpha\le 2p$ and $-\log u\le(1-u)/\sqrt u$, the latter from $2\sinh(x/2)\ge x$ with $x=-\log u$.

Substituting $u=(a-2pz)/b$, it therefore suffices to prove
$$
 z\left[(1+2p)^2+\frac{b(a-2pz)}{(z+p)^2}\right]-(a+2pz)^2
 =
 z[1+4p^2(1+p-z)] + \frac{bz(a-2pz)}{(z+p)^2}-a^2
 \ge0 .
$$
If $z\ge1+p$, the quadratic $z[1+4p^2(1+p-z)]$ is concave. It exceeds $a^2$ at $1+p$ and is at least $a^2$ at $a/(2p)$ because $(1-2p)^2+8p^3\ge0$.

For $z\le1+p$ bound the quadratic below by $z$. After multiplying by $(z+p)^2$, the resulting expression is
$$
 z^3-(a^2+2p^3)z^2+(p^2-2pa^2+ab)z-p^2a^2
 \ \ge\ z\left[z^2-z+p^2-3pa^2+ab\right],
$$
since $a^2+2p^3\le1$ and $z\ge p$. Finally
$$
 p^2-3pa^2+ab=1-3p+p^2+(6-p-3p^2)p^3\ge\tfrac14.
$$
For $1/2\le p\le1/\sqrt3$ replace the cubic coefficient by $4$ and use that $1-3p+p^2+4p^3$ increases from $1/4$ there. For $0\le p\le1/2$ replace the coefficient by $19/4$ and use the tangent bound for $p^3$ at $2/5$. This gives a lower bound $1/4+(p-9/25)^2+31/2500$. This proves $H\ge\rho^2$.

<a id="s-r-04" name="s-r-04"></a>

### 4. Two logarithmic arms with a radial segment

Let $a>0$, $e^{-2\pi a}<v<1$, and $f(x)=e^{-(a+i)x}$. Consider the Jordan domain
$$
 \Omega=\{s f(x): v<s<1,\ x>0\}.
$$
Its boundary consists of the two spirals $f(x),vf(x)$ for $x\ge0$, their common limiting pole $0$, and the segment $[v,1]$. These parameters cover logarithmic arms with a radial connector up to similarity and reflection. In fact unequal logarithmic rates would make the arms intersect infinitely often. Simplicity requires $v>e^{-2\pi a}$ so that neighboring turns do not overlap.

**Theorem.** If $\Omega$ contains a disk of radius $\rho$, the boundary inscribes a rhombus of area at least $2\rho^2$.

The proof has two constructions. One uses the pole and two points of the outer arm. The other uses two contacts on each spiral, and includes the inner endpoint $v$.

#### 1. Bounds on the disk

Put
$$
 R=\sqrt{1+a^2},\qquad \delta=\arctan(1/a),\qquad
 D=e^{a\delta},\qquad M=(RD)^{-1}.
$$
Write $f=X-iH$, so $H(x)=e^{-ax}\sin x$ has global maximum $M$ at $x=\delta$. We will use
$$
 2\rho\le 1-v,\qquad 2\rho\le M,\qquad
 2R\rho\le1-v\quad(a\ge2/5).
 \tag{1}
$$

Write $d$ for the modulus of the disk center and $q=\rho/d$. The domain has a single-valued polar argument with values below zero, and the lift at the disk center is at most $-\arcsin q$. The disk diameter on this ray has radial ratio at least $v$ and outer endpoint of radius at most $e^{-a\arcsin q}$. This proves the first bound and gives $\rho\le q e^{-aq}/(1+q)$. If the center angle is at least $-\pi/2$, the disk lies in $-M<\operatorname{Im} z<0$, up to boundary points. Otherwise $2\rho\le d+\rho\le e^{-a\pi/2}\le M$, since $\log R\le a\arctan a$ by differentiation.

The lifted log strip has width $-\log(v)/R$. The logarithmic image of the disk contains an open disk of radius $q$, by the argument in §3. To see this, divide by the disk center and translate logarithm coordinates by $-\tfrac12\log(1-q^2)$. The resulting inequality is $\sqrt{1-q^2}\cosh x<\cos y$ near zero. For $x^2+y^2<q^2$ we have $(1-q^2)\cosh^2 x\le(1-q^2)e^{x^2}\le(1-q^2)/(1-x^2)<1-y^2\le\cos^2 y$. Hence $v\le e^{-2Rq}$. When $a\ge2/5$, we have $R-a\le\sqrt{1.16}-0.4<\log 2$, so $\log(1+q)\ge q\log 2\ge(R-a)q$. Consequently
$$
 1-v\ge 1-e^{-2Rq}\ge 2Rq e^{-Rq}
 \ge 2Rq e^{-aq}/(1+q)\ge2R\rho .
$$

#### 2. Wide connectors

There is a unique $b_0\in(0,\pi/3)$ with $e^{a b_0}=2\cos b_0$. Set $P=e^{-2a b_0}$. Then $H(b_0)=H(2b_0)=H_0$, so $b_0<\delta<2b_0$. If $v\le P$, use the four points
$$
 0,\quad P,\quad f(b_0),\quad f(2b_0).
$$
Indeed $f(b_0)=P+f(2b_0)$ and $|f(2b_0)|=P$. Their area is $P H_0\ge H_0^2$.

We check $H_0\ge M/\sqrt2$. First $b_0\ge2\delta/3$. Equivalently,
$$
 g(\delta)=\log(2\cos(2\delta/3))-(2\delta/3)\cot\delta\ge 0 .
$$
Here $g(\pi/2)=0$ and $g'(\delta)\le0$ because $\delta\cos(2\delta/3)\le\sin\delta\cos(\delta/3)$. Putting $x=2\delta/3$, this last inequality is $3x\le2\sin x+\tan x$, which follows by integrating $3\le2\cos x+\sec^2 x$. Thus
$$
 \frac{H_0}{M}\ge\frac{\sin(2\delta/3)}{\sin\delta}\,e^{\delta\cot\delta/3}.
$$
If $\delta\le\pi/4$ this is at least $(2/3)e^{\pi/12}>1/\sqrt2$. Otherwise the sine ratio alone is at least its value $1/\sqrt2$ at $\pi/4$, by monotonicity of $x\cot x$. Bound (1) proves the theorem in this case.

#### 3. A family covering all narrower connectors

Write, for $0<x\le\pi$,
$$
 Z(x)=\frac1{e^{(a+i)x}-1}=\frac{f(x)}{1-f(x)},\qquad
 g(x)=|1-f(x)|,\qquad \chi(x)=\arg(1-f(x)).
$$
The function $\chi$ decreases from $\delta$ to $0$ with $-1/2\le\chi'(x)<0$. Indeed
$$
 \chi'(x)=-\frac12+
 \frac{\sinh(ax)-a\sin x}{2(\cosh(ax)-\cos x)} .
$$
The lower bound follows from $\sinh(ax)\ge ax\ge a\sin x$. The upper one follows by differentiating $e^{ax}(\cos x-a\sin x)$, which decreases from one.

Seek $0<\psi<\gamma\le\pi$ satisfying
$$
 |Z(\psi)-Z(\gamma)|=1.
 \tag{2}
$$
Put
$$
 \beta=\chi(\psi)-\chi(\gamma),\qquad G=g(\gamma),\qquad
 V=e^{-a\beta}g(\psi)/G,\qquad L=VG .
 \tag{3}
$$
Thus $0<\beta<\delta$, and $2\beta\le\gamma-\psi$. Consider the two parallel chords
$$
 V f(\gamma)\longrightarrow V,\qquad
 f(\beta+\psi)\longrightarrow f(\beta).
$$
Their complex differences coincide by (3). After dividing by this common difference, the two starting points are $Z(\gamma)$ and $Z(\psi)$. Hence (2) means exactly that the four positions form a rhombus of side $L$. It is genuine on our boundary when $V=v$.

Its area is at least $L^2/R$. In fact
$$
 -Z'(x)=\frac{a+i}{4\sinh^2((a+i)x/2)}.
$$
The argument of the hyperbolic sine is $x/2+\chi(x)$, increasing from $\delta$ to $\pi/2$. Thus $-Z'(x)$ lies in the convex cone of arguments $[\delta-\pi,-\delta]$. Its integral from $\psi$ to $\gamma$ also lies there. By (2) the integral has modulus one, so its absolute imaginary part is at least $\sin\delta=1/R$.

##### The endpoint $\gamma=\pi$

Every solution of (2) at $\gamma=\pi$ has $V\le P$. To prove this, the chords in (3) are now horizontal, of length $W=(1+e^{-a\pi})V$. Write $r(h)>\ell(h)$ for the two abscissas on $f([0,\pi])$ at ordinate $-h$ for $0<h<M$. The contacts have this form since $\beta+\psi\le(\gamma+\psi)/2<\pi$. On the right branch $r$ decreases and is concave. On the left $\ell$ is convex. Indeed the slope $X'/H'$ has derivative $-R^2/(\cos x-a\sin x)^2$ on each branch. At $h=0$ both slopes are $-a$, so $r-\ell$ is strictly decreasing.

At $H_0$ the width is $P$, by the wide-connector construction above. Also $\ell(h)\le\ell(H_0)$ for $0\le h\le H_0$, by convexity and $\ell(0)=-e^{-a\pi}\le P\cos(2b_0)=\ell(H_0)$. For the latter comparison one need only check $b_0>\pi/4$. Then $a<2\log 2/\pi$ by its defining equation, and $e^{-a(\pi-2b_0)}\ge1/2\ge-\cos(2b_0)$.

If $V>P$, then $W>P$, so the outer chord occurs at height $h<H_0$. Now
$$
 0\le r(h)-r(H_0)\le W-P,\qquad
 0<V-P<W-P .
$$
The distance from $V$ to $(r(h),-h)$ is at most
$$
 \sqrt{(r(H_0)-P)^2+h^2}+
 |r(h)-r(H_0)-(V-P)| < P+(W-P)=W,
$$
contradicting the side condition (2).

##### Existence for $P<v<1$

Use variables $(\gamma,\lambda)$ with $\psi=\lambda\gamma$. As $\gamma$ tends to zero, solutions of (2) have $\lambda\to1$ by $Z(x)=1/((a+i)x)-1/2+O(x)$. Then $V\to1$. Choose $\gamma_0>0$ so that on the face $\gamma=\gamma_0$ all roots of (2) have $V>v$. At $\gamma=\pi$ they have $V<v$.

On $[\gamma_0,\pi]\times[\lambda_0,1]$, take $\lambda_0>0$ sufficiently small. The function $F=|Z(\psi)-Z(\gamma)|-1$ is positive on $\lambda=\lambda_0$ and negative on $\lambda=1$. On the faces $\gamma=\gamma_0,\pi$ the second equation $V-v=0$ has the required opposite strict signs on $F=0$. To obtain signs on the entire faces, add $C(\gamma_0+\pi-2\gamma)|F|$ to $V-v$ for sufficiently large $C$. Compactness gives the signs without changing any common zeros. The box intermediate value theorem gives a simultaneous solution.

#### 4. Estimates for the family

The following verification of the metric bound uses only elementary one-variable estimates. Define
$$
 Q=1/V,\qquad T=\sqrt{2R},\qquad \tau=a/R.
$$
We claim
$$
 \begin{array}{ll}
 Q\le1+\sqrt{2/R}\,G & (0<a\le 2/5),\\[2mm]
 Q\le\max(1+TG,TDG)& (a\ge 2/5).
 \end{array}
 \tag{4}
$$
For $V=v$ the first estimate and the radial bound of (1) give $L^2/R\ge(1-v)^2/2\ge2\rho^2$. For the second, the term $1+TG$ gives $L^2/R\ge(1-v)^2/(2R^2)\ge2\rho^2$, and $TDG$ gives $L^2/R\ge M^2/2\ge2\rho^2$.

##### Two upper bounds

From $|f(\beta)-V|=L$ we obtain
$$
 Q\le e^{a\beta}\left(\cos\beta+\sqrt{G^2-\sin^2\beta}\right)
 \le\Phi(G):=e^{ab}\left(\cos b+\sqrt{G^2-\sin^2 b}\right),
 \quad b=\arcsin(\min(\tau G,1/R)).
 \tag{5}
$$
The second bound maximizes over $0\le\beta\le\delta$. The logarithmic derivative in the interior is $a-\sin\beta/\sqrt{G^2-\sin^2\beta}$. For $G\le1/a$, $b=\arcsin(\tau G)$ and $\Phi'=Re^{ab}$ is increasing and convex. Moreover $\Phi(G)/G$ decreases for all $G$. On the first branch,
$$
 G\Phi'-\Phi=e^{ab}(a^2G/R-\cos b)\le0 ,
$$
and for $G\ge 1/a$, $b=\delta$ and the same expression is $D(\sin^2\delta/\sqrt{G^2-\sin^2\delta}-\cos\delta)\le0$.

The second bound uses (2) to give
$$
 Q\le J(G):=\sqrt{(1+G)/(1-G)}\qquad (G<1).
 \tag{6}
$$
Indeed $G\,g(\psi)=|f(\psi)-f(\gamma)|\ge e^{-a\psi}-e^{-a\gamma}$. Since $g(\psi)=VGe^{a\beta}$ and $e^{-a\gamma}\ge1-G$, we get
$$
 V G^2 e^{a\beta}\ge (1-G)(e^{2a\beta}-1).
$$
By the triangle inequality $G\le g(\psi)+Gg(\psi)$, so $e^{a\beta}\ge Q/(1+G)$. Divide the preceding inequality by $e^{a\beta}$ and use the monotonicity of $x-1/x$. This gives
$$
 \frac{G^2}{Q(1-G)}\ge
 \frac{Q}{1+G}-\frac{1+G}{Q},
$$
which is precisely (6).

##### Proof of (4) for $a\le7/8$

All decimal constants below are terminating rational bounds. A reproducible elementary verification of the numerical margins is given at the end.

For $a\le 2/5$ use $0<G\le2$, convexity of $\Phi$ on $[0,2]$, and $\Phi(0)=1$. At $G=2$ the expression is increasing in $a$ because the maximizing angle is interior. At $a=2/5$ one has $\Phi(2)<3.55<1+2\sqrt{2/R}$. This proves the first line.

For $2/5\le a\le7/8$ put $G_*=1/(T(D-1))$. It suffices to check $\Phi(G_*)\le 1+TG_*=TDG_*$ with $aG_*\le1$. Convexity handles smaller $G$ and the decrease of $\Phi(G)/G$ handles larger $G$. Since $\Phi'$ is convex, the trapezoidal bound gives
$$
 \frac{\Phi(G_*)-1}{G_*}\le\frac{R}{2}\left(1+e^{a\arcsin(\tau G_*)}\right).
$$
The following inequalities ensure the right side is at most $T$.

* For $2/5\le a\le7/10$ use $\delta>0.96$, $a\delta>0.47$, $1.077<R<1.221$. Thus
$$
 \tau G_*\le\frac{1}{\sqrt2 R^{3/2}\delta(1+a\delta/2)}<0.54,
 \qquad \arcsin(\tau G_*)<0.58.
$$
Hence $aG_*=R\tau G_*<1$, and $e^{a\arcsin(\tau G_*)}<1.51<2\sqrt{2/R}-1$.
* For $7/10\le a\le7/8$, $a\delta\ge0.672>2/3$, since $a\delta$ increases. Thus $R^{3/2}\delta$ increases by differentiation and is at least $1.22^{3/2}(0.96)$. Keeping the next exponential term gives
$$
 \tau G_*\le\frac{1}{\sqrt2 R^{3/2}\delta(1+a\delta/2+(a\delta)^2/6)}<0.39 .
$$
Now $R<1.33$, so again $aG_*<1$, and $\arcsin(\tau G_*)<0.405$ gives $e^{a\arcsin(\tau G_*)}<1.43<2\sqrt{2/R}-1$.

##### Proof of (4) for $a\ge7/8$

Here $T>1.63$, and $TD$ is increasing. Bound (6) handles $G\le 0.55$, because $J$ is convex, $J(0)=1$ and $J(0.55)<1+1.63(0.55)$. Use the following cutoffs $g$.

| Range of $a$ | $g$ | Lower bound for $TD$ | Upper bound for $\max(J(0.55)/0.55,J(g)/g)$ |
|---|---:|---:|---:|
| $[7/8,1]$ | $0.70$ | $3.43$ | $3.41$ |
| $[1,\sqrt3]$ | $0.78$ | $3.68$ | $3.66$ |
| $[\sqrt3,\infty)$ | $0.89$ | $4.94$ | $4.66$ |

By convexity of $J$ this gives $Q\le TDG$ for $0.55\le G\le g$. For the remaining $G\ge g$ it suffices to prove $\Phi(g)/(gD)\le T$ by the monotonicity in (5).

If $ag\le1$, the expression to bound is
$$
 e^{-a(\delta-b)}\left(\frac{\cos b}{g}+\frac1R\right),\qquad b=\arcsin(ag/R).
$$
Both $\delta-b$ and the factor in parentheses decrease with $a$. For $g=0.70$ and $7/8\le a\le1$, the gap exceeds $0.26$ and the factor is less than $2.03$, so the product is less than $1.63$. For $g=0.78$ and $1\le a\le1.15$, the gap exceeds $0.08$ and the factor is less than $1.78$, so the product is less than $1.68<T$. For $1.15\le a\le1/g$ the factor alone is less than $1.70<T$.

If $ag\ge1$, the expression is
$$
 \frac{a}{Rg}+\sqrt{1-\frac{1}{(Rg)^2}} .
$$
For $a\le\sqrt3$ this is at most $R\le T$ by Cauchy–Schwarz applied to $(a,1)$ and the unit vector with first component $1/(Rg)$. For $a\ge\sqrt3$ use $g=0.89$. When $2\le R\le5/2$, both $a/R$ and the square root are at most $\sqrt{1-(2/5)^2}$, giving a sum less than $2\le T$. For $R\ge5/2$ use $1/g+1<\sqrt5\le T$.

This proves (4) and the theorem.

##### Checking the numerical margins

All comparisons above involve only elementary functions at specified endpoints. To verify them with rational operations, isolate each positive square root between consecutive multiples of $10^{-8}$ by squaring. An angle comparison for $\arcsin$ or $\arctan$ can be checked by moving the sine or tangent to the rational side, including the addition formulas in the two comparisons involving $\delta-b$. For $\delta$ at $7/8,1,\sqrt3$ the respective lower bounds $0.8519,0.7853,0.5235$ suffice in the table. For the bound on $\Phi(2)$ at $a=2/5$ use $b<0.84$. Evaluate sine, cosine and exponential at rational arguments in $[0,1.6]$ through degree 18 with absolute remainder at most $5(1.6)^{19}/19!< 4\cdot10^{-13}$.

<a id="s-r-05" name="s-r-05"></a>

### 5. Where the spiral constructions stop

In §3 the construction either places three vertices on the circular connector or uses a chord whose midpoint is fixed by the two equal-radius arm contacts. In §4 equality of the two parallel chord vectors follows from the multiplicative identity $f(x+y)=f(x)f(y)$. The position of the connector also enters the estimate on the disk. Arbitrary straight connectors, variable winding rates and general decay laws need separate arguments. None is a consequence of infinite winding alone.

An arbitrary joining path imposes much less geometry than either connector here. For instance, an arbitrarily small replacement of an exposed arc of a polygon can carry two logarithmic arms with a common pole, while the rest of the original boundary serves as the joining path. To see this, choose an open subsegment of a single edge, use it as the diameter of a small disk meeting the polygon only along that edge, and take two antipodal starting points on its rim. Use equal-rate logarithmic arms with phases differing by $\pi$ inside this disk. The altered curve is simple, contains any fixed smaller prescribed disk once the replacement disk is sufficiently small, and converges to the original polygon as the diameter tends to zero. The side containing the smaller disk is preserved by a homotopy of the replacement inside its small disk, or by winding.

Consequently a uniform weak bound for all such arms with completely free connectors would give the same bound for every polygon, and then for every Jordan curve. The same reduction applies to the sharp constant. This explains why specifying the connector matters.

[Edition contents](#edition-contents) · [Next chapter](#ch-s)

---

<a id="ch-s" name="ch-s"></a>

## S. Positive area near a Jordan loop with one omitted position

<details>
<summary>Sections in chapter S</summary>

- [1. The odd count at an interior point](#s-s-01)
- [2. Cutting the rhombus family at small size](#s-s-02)
- [3. Both ends have the same first passages](#s-s-03)
- [4. From Hausdorff approximation by paths](#s-s-04)

</details>

A positive-area rhombus in a limit set need not come from rhombi on the approximating curves. Here an odd count survives even when the approximating path backtracks and a small arc of the reference loop is unavailable. No smoothness or bounded turning is needed. The constant can depend on the entire reference loop.

Let $S=\mathbb R/\mathbb Z$ and let $\gamma:S\to\mathbb R^2$ be a positively oriented Jordan parametrization. Use four distinct points in geometric cyclic order $A,B,P,C$ with
$$
 A+P=B+C,\qquad (P-A)\cdot(C-B)=0.
$$
Write $L=|B-A|=|C-A|$ for their common side. No containment of the sides or the rhombus is required.

**Theorem.** Take continuous maps $z_i:S\to\mathbb R^2$, not necessarily embeddings, and $\lambda_i:S\to S$ of odd degree. Suppose
$$
 \sup_t |z_i(t)-\gamma(\lambda_i(t))|\longrightarrow0 .
$$
Let $E_i$ be sets containing all $z_i(t)$ for which $\operatorname{dist}_S(\lambda_i(t),0)>\eta_i$, where $\eta_i\to0$. Then the supremum of the areas of rhombi in $E_i$ has strictly positive lower limit. One may require the four witnessing parameters to have their $\lambda_i$ values in the same cyclic order as the geometric rhombus.

Two consequences follow.

* Every Jordan curve inscribes a rhombus avoiding a prescribed point. The conclusion also holds with some open arc about that point omitted.
* If compact connected curves $\Gamma_i$ converge in Hausdorff distance to a Jordan curve, the supremum of their rhombus areas has strictly positive lower limit. It suffices that there are **paths** in the sets converging in Hausdorff distance to the Jordan curve. There is no hypothesis on the other parts of the sets or on backtracking along the paths.

The term seam below refers to the omitted portion of the parameter circle around $0$.

<a id="s-s-01" name="s-s-01"></a>

### 1. The odd count at an interior point

Choose $O$ in the bounded complementary component of $\gamma$. For a loop of positions $z$ and a parameter map $\lambda$, take ordered quadruples of parameters such that their $\lambda$ values occur in the strict cyclic order $A,B,P,C$. Impose the three scalar rhombus equations and positive geometric orientation. On the four labelled parameters add the equation $O\in(A,P)$, a collinearity equation with an open between condition. Identify labels by the simultaneous swap $A\leftrightarrow P$, $B\leftrightarrow C$. For $z$ sufficiently close to $\gamma\circ\lambda$, the degree of this test modulo two is one, provided $\deg\lambda$ is odd.

Here and below a degree of this regularizable test means the parity of transverse zeros, locally in charts of the free quotient. A change of representatives changes the equations by invertible linear signs or factors and has no effect modulo two. Equivalently one can use the mod-two zero count of a section of the associated vector bundle. Homotopy invariance follows by a small transverse perturbation on a compact isolating neighborhood, whose zero set is a compact one-manifold with the two end counts as boundary.

For compactness observe that the incidence imposes a uniform positive lower bound on $L$, since the two ends of the diagonal through $O$ stay bounded away from $O$. In the limit on the Jordan curve, any collision of position values is a collision of the corresponding parameter images. Opposite vertices coinciding in the closure of cyclic order force an intervening vertex to coincide as well, so the common side length vanishes. Adjacent collisions give this directly. Thus all four contacts are separated, and order, orientation and the incidence test are protected. This argument by compactness applies uniformly in $\lambda$, including a homotopy of $\lambda$, whenever the position error tends to zero.

First move $z$ to $\gamma\circ\lambda$. Homotope $\lambda$ to $t\mapsto dt$ with $d=\deg\lambda$, carrying the positions with it. Deform $\gamma$ through Jordan curves enclosing $O$ to a circle with center slightly different from $O$. For example use the Riemann circles $O+(f(rw)-O)/r$ with $f(0)=O$, $|w|=1$, from $r=1$ to $0$, using the continuous Jordan extension and the derivative at zero. Adjust the parametrization by an orientation-preserving homeomorphism. On the displaced circle the only rhombi are squares. Precisely one square has a diagonal through $O$. The zero is regular since the opposite pairs on a circle force the common midpoint to be the circle center, perpendicularity fixes the other direction, and the collinearity with $O$ is transverse under rotation. Each representative lifts in $|d|^4$ ways, odd. This proves the count.

<a id="s-s-02" name="s-s-02"></a>

### 2. Cutting the rhombus family at small size

Suppose for contradiction that the area suprema tend to zero along a subsequence. Fix temporarily a small threshold $\tau>0$. At every solution with $L\ge\tau$, the four $\lambda_i$ values have a uniform positive separation and the areas have a uniform positive lower bound for all sufficiently large $i$. Otherwise compactness of the four parameter images gives a collision in a nonzero rhombus on $\gamma$ as in Section 1. Hence every such solution must have exactly one parameter image in the seam. There is a slightly enlarged open seam with radius tending to zero, containing that parameter and missing all other parameter images by a strict margin.

These conclusions, with the enlarged seam and size threshold, persist under sufficiently small perturbations for each such $i$. More explicitly, first use the compactness argument at size $\tau/2$, then use the strict margin between the actual seam and the enlarged seam. By choosing a diagonal subsequence we may let $\tau=\tau_i\downarrow0$ as slowly as necessary. Perturb $z_i$ by a uniformly vanishing amount to a smooth generic map. For $L\ge\tau_i$ the positively oriented rhombi in the stated cyclic order, modulo rotation of the four labels, form a compact one-manifold cut transversely at $L=\tau_i$. The threshold may be changed slightly within the margin just described. Incidences of either diagonal with $O$ are transverse and not simultaneous. These regularity choices follow by independent perturbations of positions at the four distinct parameters. On the nondegenerate geometric rhombus manifold the midpoint, frame and two half-lengths are free coordinates, so the additional sections are regular there. Finite local perturbations and Sard's theorem suffice on the compact test sets. A continuous $\lambda_i$ only specifies the open order region and need not be differentiated.

Now **name the seam vertex $A$** on this one-manifold, naming the other three in order. This is a continuous labelling. The sum modulo two of all incidences of $O$ with $AP$ and $BC$ is one by Section 1, since either diagonal may be the distinguished diagonal and the size cutoff misses all such incidences.

For two vertices $X,Y$ away from an incidence let $K_{XY}$ be the winding about $O$ obtained by joining $X$ to $\gamma(\lambda_X)$ by a short segment, following the positive parameter arc to $\gamma(\lambda_Y)$, returning by a short segment to $Y$, then closing by $YX$. Here and below $\lambda_X$ means the parameter image of $X$. Only the closing segment can hit $O$. Each incidence changes $K_{AP}+K_{BC}$ by one modulo two. Circle components contribute zero and there must be an interval component with distinct endpoint parities. This interval reaches a fixed positive side length independent of $i$, since it contains an incidence.

<a id="s-s-03" name="s-s-03"></a>

### 3. Both ends have the same first passages

Write $Q=\gamma(0)$. At the two ends of this interval $L=\tau_i$, and all positions tend to $Q$. Lift the three positive gaps of parameter images from the seam vertex to numbers
$$
                    0<u_B<u_P<u_C<1 .
$$
At either end each gap is close to 0 or 1. Call these alternatives $+$ and $-$ respectively. For a fixed sufficiently small $r>0$, follow the interval from each end up to the **first** time $L=r$. On both portions all three gaps stay in $(0,1/8)\cup(7/8,1)$, by uniform closeness, injectivity of $\gamma$, the seam condition and $|X-A|\le 2L$. In particular the three signs cannot change.

For $0\le d\le1/8$ put
$$
 g_\pm(d)=|\gamma(\pm d)-Q|,\qquad
 s_\pm(r)=\min\{d:g_\pm(d)=r\}.
$$
Choose $r$ as above, below both terminal values and a continuity value of both monotone first-passage functions $s_\pm$. Such choices exist arbitrarily close to zero. On the two portions, for $X=B,C$ write $d_X=\min(u_X,1-u_X)$. Uniformly,
$$
                  |g_{\operatorname{sign}(X)}(d_X)-L|=o(1).
$$
This uses the equality $|B-A|=|C-A|=L$. Along any subsequence with fixed signs, at the first visit to $L=r$ we have
$$
                 d_X\longrightarrow s_{\operatorname{sign}(X)}(r).
$$
Indeed $d_X$ starts at $o(1)$, and at that visit $g_\pm(d_X)\to r$. No earlier value of $g_\pm(d_X)$ could have exceeded $r+o(1)$. By continuity along the interval, for any small $\epsilon>0$ the terminal $d_X$ lies between $s_\pm(r-\epsilon)$ and $s_\pm(r+\epsilon)$ for large $i$. This proves the claim.

The signs of $B,C$ cannot agree. If they did, they would limit to the identical contact at $L=r$, contrary to the positive-size separation argument. Their order now forces $B$ positive and $C$ negative at both ends. Thus at both first visits their limiting positions are exactly
$$
              B_*=\gamma(s_+(r)),\qquad C_*=\gamma(-s_-(r)).
$$
In particular $P=B+C-A$ has the **same** limiting position $P_*=B_*+C_*-Q$ at the two visits. It is distinct from $Q$ by positive-size separation. Injectivity of $\gamma$ gives the same limiting parameter, so the sign of $P$ is the same as well.

Returning to the two small ends, $K_{BC}$ is one at each. The short joining and closing segments are near $Q$ and the parameter arc includes the complement of a small neighborhood of zero. Likewise $K_{AP}$ is zero for sign $+$ of $P$ and one for sign $-$. The endpoint parities therefore agree, contradicting Section 2. This proves the theorem.

<a id="s-s-04" name="s-s-04"></a>

### 4. From Hausdorff approximation by paths

Take a fixed annular collar of $\gamma$ supplied, for example, by a plane homeomorphism carrying the unit circle to $\gamma$. Use the angular coordinate in the collar. A path whose image converges to the entire Jordan loop lies uniformly close to $\gamma$ at its projected parameters. Its angular image becomes dense in the circle. The range of a real angular lift is an interval of length at least $1-o(1)$ in turns. Take a subpath between first passages of levels differing by $1-o(1)$, and close the missing angular interval by an additional path close to $\gamma$ there. One can use short connectors and the intervening arc of $\gamma$. The resulting maps have degree one in angle and only the added part requires a seam. By subsequencing, seam centers converge, so a vanishing enlargement and a fixed shift of the parametrization put the seam at zero. Section 3 applies.

This argument permits extra angular reversals of the path. The cyclic order used for the count is that of its projected angles, not necessarily its original traversal order. No cyclic requirement is needed for the four points in the problem.


The same compactness argument extends the second consequence from paths to compact connected sets. For each compact connected set take an arbitrarily fine finite net, connect it by polygonal paths in an arbitrarily small neighborhood using chain connectedness, and traverse their union. The area supremum on these approximations has upper limit at most the supremum on the given set, since a positive limiting area gives four distinct limiting vertices there. Thus for each $i$ we can choose one path with Hausdorff error at most $1/i$ and area supremum at most that for the $i$th compact set plus $1/i$.

**Why there is only one omitted position.** The same missing vertex can be named throughout each portion of the cut family. With two disjoint omitted arcs this naming can fail when a rhombus uses both. A rule for the extra label changes is necessary before repeating the argument with several arcs. [Chapter X](#ch-x) treats a different setting in which a graph lift makes one omitted position sufficient.

[Edition contents](#edition-contents) · [Next chapter](#ch-t)

---

<a id="ch-t" name="ch-t"></a>

## T. One hidden arc has large width in every direction

<details>
<summary>Sections in chapter T</summary>

- [1. The marked incidence and the choice of endpoint](#s-t-01)
- [2. From a winding difference to a short interior crosscut](#s-t-02)
- [3. Simultaneous harmonic measure of all hidden points](#s-t-03)
- [4. A single interval of odd winding](#s-t-04)
- [5. Width and a separating set in the limit](#s-t-05)
- [6. Why this does not justify deleting the arc](#s-t-06)

</details>

Suppose a sequence of boundaries encloses the unit disk while the maximum area of a boundary rhombus tends to zero. The long and short diagonals in [Chapter L](#ch-l) must then separate two widely spaced visits to a small set. This chapter locates a *single* arc behind short interior crosscuts. In smooth generic approximations that arc has harmonic measure tending to zero, but its width in **every** direction is at least $2/3-o(1)$. The crosscut witnessing this property may change along the arc.

<a id="s-t-01" name="s-t-01"></a>

### 1. The marked incidence and the choice of endpoint

First work with a generic smooth positive boundary $\Gamma=\partial\Omega$ strictly enclosing the closed unit disk centered at $O=0$. Write $A_{\max}$ for the area supremum and take regular levels satisfying
$$
  0<2b<d<s<1/4,\qquad d+2b<s,\qquad A_{\max}<2sb .
  \tag{1}
$$
Use cyclically ordered, positively oriented boundary rhombi
$$
 A=m-he,\quad P=m+he,\quad B=m-qn,\quad C=m+qn,\qquad
 n=Je,\qquad h\ge s,\quad q>0 .
$$
Every such hit has $q<b$. Use the **marks** from [Chapter D](#ch-d). Each of the four positive side arcs, closed by the returning side, has winding zero about both other vertices. The winding of the positive arc $X$ to $Y$, closed by $YX$, is denoted by $K_{XY}$. At a boundary test $Z$ away from $[X,Y]$ take the interior value. One can compute it by $1-K_{YX}(Z)$ if $Z$ belongs to the arc of the first index. With these conventions
$$
                 K_{BC}(A)=0,\qquad K_{BC}(P)=1.                 \tag{2}
$$
For the first equality replace the arcs $BP,PC$ by the two sides, using the marks. The triangle $BPC$ misses $A$ and has zero winding there. For the other equality use the complementary arc and the triangle $CAB$ at $P$.

Require in addition that $K_{BC}(O)$ be even. This is defined since a segment of length below $2$ between boundary points misses $O$. In each orbit under the simultaneous reversal of both diagonals exactly one representative has this parity, because the two indices sum to one. We call $P$ the selected endpoint.

The count modulo two with $O\in(A,P)$ is one. Indeed, before selecting the parity use the quotient incidence in [S §1](#s-s-01) with the identity parameter map. Along the Jordan isotopy the side marks cannot change, since neither of the remaining vertices of a strictly convex quadrilateral can touch the given side. The single model square is marked. The cutoff $h\ge s$ can be imposed at the original curve because every such incidence has $h>1$. At this stage simultaneous reversal selects the even label uniquely. This proof uses the odd count in the quotient before making the choice of representative.

<a id="s-t-02" name="s-t-02"></a>

### 2. From a winding difference to a short interior crosscut

Let $H=H_{2b,d}$ consist of the boundary points cut off from $O$ by an interior crosscut of length at most $2b$, at distance greater than $d$ from the crosscut. Only open straight crosscuts are used. This set is open on the boundary. If a short segment between two boundary points has distinct inward winding values at $O$ and a boundary point $Q$ of distance greater than $d$ from the segment, then $Q\in H$. For a smooth generic placement, subdivide at the intervening boundary crossings. The index differences add since extra complete boundary circuits make the same contribution at both tests. The exterior subsegments cannot account for the difference, so at least one actual interior gap separates $O$ and $Q$. In the nontransverse case join sufficiently close boundary crossings using a small boundary arc, whose loop about both tests is zero. A finite subdivision by such pairs and the finitely many long gaps gives the same argument. In particular (2) gives
$$
 K_{BC}(O)\equiv0\pmod2\quad\Longrightarrow\quad P\in H .
$$

A **mouth interval** here is the positive open boundary arc cut off by some crosscut as above with both ends outside $H$. Every component of $H$ is contained in a mouth interval. In fact, start with a witness cut for one point. If an endpoint is in $H$, a cut witnessing that fact lies at distance greater than $d-2b$ from the first cut, and cuts off the entire first cut. Its interval strictly contains the closure of the first interval. Infinite repetition is impossible, since the nested endpoints on the parameter circle converge and successive cuts stay separated. The last interval contains the component since neither of its endpoints lies in $H$.

For clarity in the subdivision argument, a subsegment inside the domain with endpoints on the boundary is a crosscut. The loop formed with its corresponding boundary arc has different interior values at two tests only if they are on opposite sides of the cut. An exterior subsegment gives the same value at both tests by an interior connecting path. At an accumulation of boundary intersections one can use uniform continuity of the inverse Jordan parametrization to replace short subsegments with nearby short-diameter arcs. The tests stay a positive distance from this replacement. Thus accumulation points do not create a separate contribution.

Let $\nu(I)$ be the parity from §1 restricted to $P\in I$, for a component of $H$ or for a mouth interval. By (2) the selected point is in $H$. Hence no labelled solution can exit through an endpoint of $I$. In particular, some **component** $I$ of $H$ has $\nu(I)=1$. A larger mouth interval containing this component can also contain other components. Its parity is their sum and need not equal one.

<a id="s-t-03" name="s-t-03"></a>

### 3. Simultaneous harmonic measure of all hidden points

Let $\mu=\omega_\Omega(O,\cdot)$ denote the interior harmonic measure. There is a universal constant $C$ such that
$$
                    \mu(H)\le C\sqrt{2b/d}.                  \tag{3}
$$
The number and total length of the potential crosscuts play no part.

To prove this, stop Brownian motion from $O$ at its first distance $\delta=2b$ from $\Gamma$, at time $T$, and then at its first boundary hit, at time $\tau$. Every short crosscut is in the closed $\delta$-neighborhood of $\Gamma$. If the endpoint at time $\tau$ is in $H$, the path must have met an associated crosscut after first entering that neighborhood. The displacement from the position at $T$ must therefore have reached at least $d/2$ between $T$ and $\tau$.

For $\delta\ge d/6$ enlarge the absolute constant. Otherwise take a closest boundary point $Z$ to the position at $T$. The connected curve $\Gamma$ runs from $Z$ to distance $d/3$ from $Z$, since its diameter is at least two. A displacement of $d/2$ requires reaching this circle. The strong Markov property and the classical planar Beurling estimate, rescaled in this circle, give an upper bound $C\sqrt{\delta/d}$ for reaching it without hitting the curve. This proves (3). The continuous estimate used here is recalled by [Lawler and Limic, *The Beurling estimate for a class of random walks*](https://arxiv.org/abs/math/0403309).

The analogous exterior statement uses exterior harmonic measure from infinity. The two measures are different. No common set of large mass on both sides follows from estimates for the two measures separately.

<a id="s-t-04" name="s-t-04"></a>

### 4. A single interval of odd winding

Take the component $I$ of odd parity in §2. Assume the right side of (3) is less than one so that $I$ is a proper boundary arc. The marked family with $h\ge s$, the even label and $P\in I$ is a compact regularized one-manifold with ends at $h=s$. Compactness follows from cyclic noncollapse at positive side length on a fixed embedded curve. The marks and the choice of component are locally constant at its members. One may work with generic smooth embeddings for which the family and incidences themselves are transverse, by the independent contact perturbations in [S §2](#s-s-02).

A circle component has even incidence count. Indeed the incidence parity of the swept segment $AP$ is the sum of the two endpoint winding parities about $O$, by taking the boundary of the sweeping cylinder. The two parameters on the Jordan circle stay distinct, so their maps have equal degree. Consequently some interval component has an odd incidence count and both its ends have $h=s$.

Put $\delta=2b$. For every placement of this interval, the positional midpoint $m$ is within $d+\delta$ of two points of $\overline I$, one in each direction from $P$ along the arc. In particular the two points differ from $P$ when $d+\delta<s$.

Indeed, take the actual separating gap $J\subset[B,C]$ above. The arc of the pocket bounded by $J$ contains $P$. Travel from $P$ towards each end of that arc, stopping at the endpoint of $J$ or at the first exit from $I$, whichever comes first. In the latter case the exit point is not hidden. If it is on the open pocket arc, its distance from $J$ is therefore at most $d$. The same bound is immediate at the ends of $J$. All points of $J$ lie within $q$ of $m$. This proves the assertion, including when the witness gap changes from placement to placement. No continuous selection of the two stopping points has been used.

Thus $P\in I$ and
$$
        \operatorname{dist}\big(A,\, 2\overline I-\overline I\big)
                                     \le 2(d+\delta) ,
 \qquad
        2\overline I-\overline I=\{2u-v:u,v\in\overline I\}.
$$
Here the same point $u$ is used twice in the dilation $2u$.

<a id="s-t-05" name="s-t-05"></a>

### 5. Width and a separating set in the limit

Take the closed walk $Z$ following the $A$ path, joining to $P$ at the terminal end, following the $P$ path backward, and joining back to the initial $A$. The two extra segments have lengths $2s$. Sweeping the segment $AP$ gives its odd winding about $O$. It stays within $2s$ of $\Gamma$, and within $\eta=\max\{2s,2(d+\delta)\}$ of $2\overline I-\overline I$, since both end segments have a $P$ endpoint. In every direction $u$ the scalar projection of $Z$ must therefore contain both a value at least $1-2s$ and one at most $-(1-2s)$. This follows by intersecting the two rays from $O$ with a walk winding oddly and missing the open disk of radius $1-2s$.

Write $\ell=\inf_{z\in I}u\cdot z$, $r_*=\sup_{z\in I}u\cdot z$. Then
$$
               2r_*-\ell\ge 1-2s-\eta,\qquad
               2\ell-r_*\le -1+2s+\eta .
$$
In particular the **same** hidden arc $I$ satisfies
$$
             \operatorname{width}_u(I)\ge
                      \frac{2-4s-2\eta}{3}
                       \qquad\text{for all unit }u .
$$

Take a collapsing sequence with $s\to0$, $d=s/3$, $\delta/d\to0$ and $A_{\max}<s\delta$. The shape conclusions apply to arbitrary Jordan curves by smooth generic approximation at each index, with area and containment margins by compactness. They assert existence of the indicated subarcs and their limits on the approximations. With uniform approximation of parametrizations one can transfer the subarcs back to the original curves with vanishing positional errors. No harmonic-measure comparison of the two curves is needed for that positional conclusion.

If the curves are uniformly bounded, pass to Hausdorff limits $G,T,W$ of the walk images $\Gamma$, the closed hidden subarcs $\overline I$, and $Z$. Then $T\subset G$ is a continuum of width at least $2/3$ in every direction, and
$$
                        W\subset G\cap(2T-T).
$$
Moreover $W$ separates the entire component of $\mathbb R^2\setminus G$ containing the disk from infinity. Indeed any path from $O$ to a sufficiently distant point avoiding $W$ would miss $Z$ at all sufficiently large indices, contradicting the odd winding. The same holds from any other point of that component by connecting it to $O$ first. This proves a single-arc obstruction with a strong requirement on its reflected positions, including when the limiting boundary is not locally connected.

The estimate does not by itself exclude a single hidden arc whose limit has large width or whose limiting image surrounds the disk many times.

For example, after strict dilation and generic approximation take $s$ close to $A_{\max}^{1/4}$, $d=s/3$ and $b=s^2$, so $\delta=2b$. Condition (1) holds eventually. Formula (3) tends to zero while the width bound tends to $2/3$.

<a id="s-t-06" name="s-t-06"></a>

### 6. Why this does not justify deleting the arc

The estimate locates the parameter of $P$ in one component, while the midpoint can approach different points of that component. Even if one closes a larger mouth interval with a single short segment, new solutions can put vertices on the closing segment. The original odd count alone does not tell which of these solutions correspond to members of the deleted class. [Chapter U](#ch-u) records two different ways to track such changes and specifies the residual test.

[Edition contents](#edition-contents) · [Next chapter](#ch-u)

---

<a id="ch-u" name="ch-u"></a>

## U. Freezing a contact and accounting for a cut

<details>
<summary>Sections in chapter U</summary>

- [1. Freezing in the marked problem](#s-u-01)
- [2. Two accessible mouth intervals cannot both carry odd parity](#s-u-02)
- [3. Unrestricted order and exact intersection labels](#s-u-03)
- [4. Cancellation on exterior intervals](#s-u-04)
- [5. A potential on the pair cylinder](#s-u-05)
- [6. Moving one endpoint across the removed chamber](#s-u-06)
- [7. The residual family and its limitation](#s-u-07)

</details>

This chapter tests whether the odd count in [Chapter T](#ch-t) survives replacement of a long excursion by the short segment that closes it. Two choices of labels give different information. The marked count keeps cyclic order and individual side windings. The unrestricted count uses intersections of paths in the domain and allows a vertex to move into the interior. The two total counts are odd. Their distributions among individual hidden arcs have not been identified.

<a id="s-u-01" name="s-u-01"></a>

### 1. Freezing in the marked problem

Keep the notation and hypotheses of [T §1](#s-t-01). Write $n=Je$ and $B(q)=m-qn$, $C(q)=m+qn$. For the placements in this section and the next, insist on the marks, cyclic boundary order, $K_{BC}(O)$ even and $h\ge s$.

For a fixed pair $A,P$ with $h\ge s$, put $B_0=m-bn$ and $C_0=m+bn$. They cannot both be on $\Gamma$, since the corresponding rhombus would have area $2hb>A_{\max}$. The two subsets of the ordered-pair annulus
$$
 \mathcal D=\{(A,P):B_0\in\Gamma,\ h\ge s\},\qquad
 \mathcal D^{\rm op}=\{(A,P):C_0\in\Gamma,\ h\ge s\}
                                                               \tag{U1}
$$
are disjoint and are carried into each other by transposition.

The frozen configurations have
$$
 B=B_0,\qquad C=m+t n,\qquad -b<t<b .
$$
Require all four points to be on $\Gamma$ with the same boundary order and side winding marks, and $K_{BC}(O)\equiv0\pmod2$. The polygon need not be convex. The index conclusions (2) of Chapter T and $P\in H$ still hold. Indeed $A$ and $P$ lie strictly to opposite sides of the line $BC$. The two triangles used to prove (2) of Chapter T remain disjoint from their respective tests even when the two upper edges are collinear. Throughout $-b<t\le b$ no vertex meets a nonincident side. At $t=0$ the straight angle is at $C$ with $C$ in the open segment $AP$.

Take any test which cuts out finitely many true placements with $h>s$, such as $O\in(A,P)$ or a fixed $A$ under the restrictions below. Suppose no boundary exits are possible at $h=s$ or at the ends of the parameter intervals used. For the linear tests below we keep the same condition on $A,P$ during freezing. Use the compact triangular region
$$
 B=m-vn,\qquad C=m+t n,\qquad 0\le v\le b,\qquad -v\le t\le v . \tag{U1a}
$$
All hits obeying the order and marks retain (2) of Chapter T and $P\in H$. At $t=-v$, injectivity and cyclic order force the intervening $P$ or the complementary $A$ to coalesce with $B$, impossible for $h\ge s$. At the corner $v=t=b$ the area bound excludes a hit. Thus the count of the true hits $t=v$ equals the count of frozen hits $v=b$ modulo two. The same argument permits imposing $P\in I$ for any mouth interval since a label exit would violate $P\in H$. One can also impose a component of $H$.

For clarity, the two equations on the ordered pair and the triangular variables are the signed distance evaluations of $B,C$ at zero. A test adds one more scalar equation in this four-dimensional space. The original side arcs and the marks are restrictions to relatively open and closed subsets of the simultaneous contact set. Generic regularity at the contacts follows by independent perturbations of the embedding near the four distinct parameters. For fixed $A$ one may use its boundary parameter as the prescribed scalar. For incidence through $O$ one may vary $O$ slightly. Equivalently the identity is the ordinary mod-two boundary-degree identity on the triangular region. It requires that the test have no additional boundary exits on this region, which is immediate for $O\in(A,P)$ since then $h>1$.

<a id="s-u-02" name="s-u-02"></a>

### 2. Two accessible mouth intervals cannot both carry odd parity

Use $\nu(I)$ for the marked count defined in [T §2](#s-t-02), which by §1 agrees with the frozen count at $O\in(A,P)$.

Call $X\in\Gamma$ *accessible on both sides away from* an interval $I$ at scale $2s$ if there are paths from $X$ to $O$ through $\Omega$ and from $X$ to infinity through the exterior staying at distance greater than $2s$ from $I$. Apart from $X$ the paths must be open-side paths.

**Proposition.** Suppose $I,J$ are two mouth intervals with
$$
 \operatorname{dist}(\overline I,\overline J)>2s .
$$
Suppose there is a point of $J$ accessible on both sides away from $I$ and a point of $I$ accessible on both sides away from $J$, at this scale. Then $\nu(I)\nu(J)=0$ in the field of two elements.

**Proof.** Work on the frozen contact set for $P\in I$. Its only possible ends are at $h=s$. At each such end $[A,P]$ lies in the closed $2s$-neighborhood of $I$. For any accessible $X\in J$ as in the proposition, we have at all these ends
$$
 K_{AP}(O)={\bf1}_{X\in(A,P)_\Gamma}.
$$
Indeed the chord misses both paths. The inward winding at $X$ therefore agrees with that at $O$ and the outward winding there is zero. Their difference is the indicator on the right by the positive boundary orientation. One may replace $X$ by an adjacent generic point since the two sides are constant locally at the finitely many ends.

Along the frozen one-manifold the left side changes modulo two precisely at a transverse incidence $O\in(A,P)$ and the right side at $A=X$ since $P\in I$. The two counts consequently agree. Thus the fixed-$A$ degree over $P\in I$ is $\nu(I)$ throughout $\overline J$, by continuation since $h>s$ in this rectangle and both ends of $I$ lie outside $H$. In the opposite order, with $P\in J$, the fixed-$A$ degree on $\overline I$ is $\nu(J)$.

If both bits are one, within $\overline J\times\overline I$ the frozen contact family has a connected set projecting onto $\overline J$ by the first coordinate, and the transpose of the other family has a connected set projecting onto $\overline I$ by the second coordinate. This follows by the usual clopen degree argument or by counting ends of the two one-manifolds. Two compact connected sets crossing a rectangle in the two directions meet, by planar separation. This contradicts (U1). $\square$

This argument also works whenever the endpoint winding equality in the proof holds for some test point of each opposite interval. The two-sided paths are one sufficient condition. The conclusion allows several distinct folds with arbitrary geometry away from the markers.

The accessibility hypotheses allow the two index computations to use opposite sides of the same boundary point. Closeness of the two ends of a mouth supplies neither path by itself.

<a id="s-u-03" name="s-u-03"></a>

### 3. Unrestricted order and exact intersection labels

Drop the order and all side marks. Keep the strict disk containment, the scales (1) of Chapter T and the notation for the two diagonals. Condition (1) already gives $4b<s$. In this section a capital $H$ in the kite equations is a length. The hidden set plays no role in those equations.

For an oriented segment $D=[B,C]$ with both endpoints on $\Gamma$ or exterior to $\Omega$, let $r_X(D)$ denote the **integer** signed intersection of a path $\eta_X$ from $O$ to $X$ in $\Omega$ with $D$. Here $X$ can be any boundary or interior point off $D$, all path points except a possible boundary endpoint are in $\Omega$, and $D$ must miss $O$. Crossings in direction $e$ against the segment directed by $n$ count positively. The value is independent of the path by simple connectivity. It is locally constant as long as the specified endpoint restrictions hold. The difference $r_P-r_A$, defined via a path from $A$ to $P$, makes sense even for $O\in D$.

If $D=[B,C]$ has true endpoints, the sign convention gives $r_X(D)=K_{BC}(X)-K_{BC}(O)$. Along an interior path the only index change comes from crossing the returning chord $CB$. This also explains why a reversal of $D$ reverses these differences when the base point is unchanged.

#### One sector carries the exact values $(r_A,r_P)=(0,1)$

Count true contacts $A,P,B(q),C(q)$, $q>0$, with $O\in(A,P)$. At these contacts $h>1$ and $q<b$. The mod-two count with $(r_A,r_P)=(0,1)$ and $O\in(A,m)$ is one. More generally the count with $r_P-r_A=1$ and $r_A$ even is one in this sector and zero in the opposite sector $O\in(m,P)$.

Here are details of the centered comparison. Begin with $A=-he$, $P=H e$, $B=-qn$, $C=qn$ and arbitrary $h,H>0$. In place of $O$ use the base point $-\kappa e$ for the two intersections, with $\kappa$ positive and strictly smaller than the distance to the curve. Swapping $A,P$ and $B,C$ also reverses $e$, and changes the ordered pair of integers to
$$
 (1-r_P,1-r_A).
$$
Indeed, the new basepoint is on the other side of the segment, and the segment reverses. In particular the value $(0,1)$ is invariant. On the class $r_P-r_A=1$ this sends $r_A$ to $-r_A$, preserving its parity.

On quotienting by this free involution the centered count with $(r_A,r_P)=(0,1)$ is one. On the class $r_P-r_A=1$ the even $r_A$ count is one and the odd count zero. To see this, deform through Jordan embeddings enclosing $O$ to a slightly off-center circle, using the argument in [S §1](#s-s-01). The four points are uniformly separated and $\kappa$ may be chosen small throughout the compact deformation. The two labels remain invariant on the solution manifold up to the indicated involution. The circle has one transverse quotient solution, with values $(0,1)$ in either labeling. On the initial curve $h=H$ is impossible, as this would be a rhombus with both half-diagonals above one. Thus one may count representatives $h<H$.

Now let $m=xe$ with $0\le x<h$, and continue the system
$$
 A=m-he,\quad P=m+He,\quad B=m-qn,\quad C=m+qn,\quad H\ge h.
$$
Keep the same basepoint $-\kappa e$. At $x>0$ the segment misses the basepoint as well as $O$, and the two choices define the same integers. All variables stay bounded, with $h-x>1$. At a limiting $q=0$ the segment shrinks to a point on $\Gamma$ away from $A,P$ and the basepoint. Both intersections must be zero there, because one can use two interior paths compactly avoiding a neighborhood of that point, with small endpoint adjustments by local Jordan charts. This excludes escape in each selected class. The boundary at $H=h$ gives the asserted first count. For the opposite sector reverse the labels of the true rhombus to make $O\in(A,m)$. With $O$ fixed the label pair becomes $(-r_P,-r_A)$, reversing the parity of $r_A$ on the class $r_P-r_A=1$. Thus the count with $r_A$ even in the second sector is zero. This does not determine the separate parity for $r_A=0$ alone in the second sector.

For the **total** true incidence, disregard which side of $m$ contains $O$. Use the quotient test on genuine rhombi with $O\in(A,P)$ and require $r_P-r_A=1$ along an arbitrary isotopy enclosing $O$. This difference is defined even at $O\in[B,C]$. Positive incidence length excludes $A=P$ and the same access argument excludes $B=C$ in the specified class. Thus the quotient count is one by the circle. In each quotient pair of the initial curve the two label pairs have the form $(j,j+1)$ and $(-j-1,-j)$. One can distinguish them by the parity of $j$. In particular the **total** labeled incidence with $r_P-r_A=1$ and $r_A$ even is one.

<a id="s-u-04" name="s-u-04"></a>

### 4. Cancellation on exterior intervals

Here is the reduction, valid with any finite family of paths to fixed or continuously varying tests $X_1,\ldots,X_k$. Use $h\ge s$ and set $B_0=B(b)$, $C_0=C(b)$. Suppose all tests and $O$ miss the short trial segment whenever there is a boundary hit at both ends or when one end is on the boundary and the other exterior. This is automatic for $A,P,O$ in the present situation. Take any mod-two weight $w(r_{X_1},\ldots,r_{X_k})$ which vanishes at the all-zero vector. Then, at any compact one-dimensional family of ordered pairs with no relevant boundary exits, the true weighted count equals
$$
 \sum_{\substack{B_0\in\Gamma\\ C_0\ \mathrm{exterior}}}
 w\big(r_{X_1}([B_0,C_0]),\ldots,r_{X_k}([B_0,C_0])\big).
 \tag{U2}
$$
One can use $O\in(A,P)$ as the family, and also impose any clopen restrictions on the pair or its labels during the deformation. For that incidence the two open sectors $O\in(A,m)$ and $O\in(m,P)$ are available, as $m=0$ precludes any trial hit.

First deform through $B=m-un$, $C=m+tn$, $0\le u\le b$, $-u\le t\le u$. As in §1, the count on $t=u$ equals the count on $u=b$ by boundary degree. On $t=-u$ the segment collapses at a boundary point away from the paths' ends, so the weight vanishes in a neighborhood by the same access argument. The corner $t=u=b$ is forbidden by the area bound. In particular there is no appeal to cyclic order to rule out a collapsed diagonal.

On the frozen end $u=b$ list all hits by $C$ in order from $B_0$ to $C_0$. Over every complementary exterior subinterval the weight has the same value at its two ends. Thus both contributions cancel. The first such interval, if it starts at $B_0$, has weight zero. If the last interval is exterior the sole remaining contribution is the weight at $C_0$. If $C_0$ is interior there is no remaining contribution. The straight test segment meets the boundary transversely here for generic data. This argument works for arbitrary functions of the integer labels, and also for any discrete label constant while $C$ slides in the exterior and zero near total collapse of the segment. One does not have to reduce first to linear combinations of path counts.

In particular, the weighted true count with $w={\bf1}_{r_P-r_A=1,\ r_A\ \mathrm{even}}$ is odd by §3. The corresponding open region of ordered pairs
$$
 E=\{B_0,C_0\text{ exterior},\ r_P-r_A=1,\ r_A\ \mathrm{even}\}
$$
has an odd count on its $B_0$ boundary face with $O\in(A,P)$. The $B_0$ and $C_0$ boundary faces cannot meet for $h\ge s$. All members of this open region and the two faces have $P$ cut off from $O$ by the short segment since $r_P$ is odd. This gives a genuine interior crosscut by the extraction argument of [T §2](#s-t-02).

<a id="s-u-05" name="s-u-05"></a>

### 5. A potential on the pair cylinder

This variant uses only the path from $A$ to $P$. One can take $b=b(h)$ varying continuously with $h>0$ provided $2h b(h)>A_{\max}$. Write $I(q)$ for the intersection of a path $A\to P$ with $[B(q),C(q)]$ whenever both ends are on or outside the boundary. For generic pairs define
$$
 F(A,P)=\sum_{\substack{q>b(h),\ B(q)\in\Gamma\\ C(q)\ \mathrm{exterior}}}
                  {\bf1}_{I(q)=1}.
$$
There are no simultaneous hits at these $q$. The value extends locally constantly wherever the lower end is not a $B$-face hit with $C$ exterior and $I=1$, by mod-two continuation on the bounded range of possible hits. Reversing the order of the pair reverses both the path and the segment and leaves $I$ unchanged. Hence off the two faces
$$
 F(A,P)+F(P,A)
 =1+{\bf1}_{\{B(b),C(b)\ \mathrm{exterior},\ I(b)=1\}} .
 \tag{U3}
$$
To prove this, follow the intervals of $q\ge b$ where both endpoints are exterior and $I=1$. The left side counts their finite boundary hits. For $q$ above the diameter the segment is a full perpendicular bisector inside the bounded domain and has signed intersection one. This proves (U3). Include the limiting faces where a terminal point is on the boundary in the exceptional region on the right. On its complement $F(A,P)$ is locally constant and the two values on reversed pairs are complementary, giving a continuous ordering.

For $b(h)=\varepsilon/h$ with $2\varepsilon>A_{\max}$ the region contains collars of both parameter diagonals and must meet every path joining some pair to its transpose. This does not by itself yield a component joining the two diagonals. An invariant component in the middle of the cylinder could obstruct a continuous ordering on the entire cylinder while admitting one on its complement.

<a id="s-u-06" name="s-u-06"></a>

### 6. Moving one endpoint across the removed chamber

For this comparison take the **parity** version with both unrestricted intersections allowed. Use the conditions
$$
 W=K_{BC}(P)-K_{BC}(A)\equiv1,\qquad
 K_{BC}(O)\equiv K_{BC}(A) \pmod2 .
 \tag{U4}
$$
They are equivalent at true hits to $r_P-r_A$ odd and $r_A$ even. In the next two sections only the parity of $W$ is required.

The total unrestricted count with (U4) and $O\in(A,P)$ is one. To see this use the quotient isotopy in §3 with the odd difference in place of the exact difference one. The two representatives have opposite parities of $r_A$ and the reference square contributes once. At a true hit $P$ is in $H$, by [T §2](#s-t-02). Write $\nu_W(I)$ for this count restricted to $P\in I$. Some component of $H$ has odd $\nu_W$, but this need not be the component found with the marked count.

Let $I$ now be a mouth interval with closing crosscut $S$ of length at most $2b$ and let $D$ be the open chamber bounded by $I$ and $S$ away from $O$. The endpoints of $S$ lie outside $H$. Write $S^\circ$ for the open segment. Use the same parallelogram and equal-side equations, keep $A,B,C$ on $\Gamma$, and let $P$ vary in $\overline D$. Here $W$ uses the interior value at $P$. Keep $W$ odd throughout. If $q$ tends to zero while $h$ is bounded below, the collapsing segment is near a boundary point away from both $A,P$. An interior path joining $A$ to $P$ can avoid a neighborhood of that point even in the limit, so this exit is impossible.

Set $\rho=\sqrt{1-b^2}$. The segment $S$ misses the open disk of radius $\rho$ by the length bound and the two endpoint radii. That disk is in the retained component, so $\overline D$ also avoids it. Take $sb<u<\rho$. Define
$$
\begin{aligned}
 L_1&=\#\{P\in S^\circ,\ O\in(A,P),\
                    K_{BC}(O)\equiv K_{BC}(A)\},\\
 L_2^\pm(u)&=\#\{P\in S^\circ,\ O\in(B,C),\
                    h>u,\ \pm m\cdot n>0\},\\
 F^\pm(u)&=\#\{P\in D,\ O\in(B,C),\
                    h=u,\ \pm m\cdot n>0\}.
\end{aligned}
$$
These are counts modulo two, with either choice of sign. The exact relation is
$$
                  \nu_W(I)=L_1+L_2^\pm(u)+F^\pm(u).             \tag{U5}
$$

To prove it, keep $O\in(A,P)$ while moving $P$ across $\overline D$. Then $h\ge\rho$. The parity test at $O$ changes precisely at the double incidence $m=O$. Count these changes by $Z$. Counting the ends of the resulting one-manifold gives $\nu_W(I)=L_1+Z$. At the tips of $S$ any solution would be a true rhombus with $q<b$. The tip could not meet the selection since it lies outside $H$. At an interior point of $S$ a hit with $q<b$ would also fail the selection. Indeed $[B,C]$ is at distance $h$ from $P$, hence misses all of $S$, and the nearer tip has distance at least $h-b>d$ from $[B,C]$. Since this tip lies outside $H$, its inward value agrees with the index at $O$. The same is true of $P$ by the segment $S$, contrary to (U4). Thus the $L_1$ placements have $q\ge b$ and area above $A_{\max}$.

Now keep $O\in(B,C)$ instead, still with $P\in\overline D$, and take $h\ge u$. This gives a second compact one-dimensional family. Its boundaries are at $P\in S^\circ$ and $h=u$. The face $P\in\overline I$, including the tips, is impossible since $q\ge1$ and $2hq\ge 2u>A_{\max}$ there. The sign of $m\cdot n$ changes precisely at the same double incidences. No such point was lost by the threshold since $m=0$ implies $h=|A|\ge1$. Counting ends in either sign gives $Z=L_2^\pm(u)+F^\pm(u)$ as claimed.

For transversality one may use the parametrization with $A,B,C$ at three distinct boundary parameters and $P=B+C-A$, imposing the equal-side condition. The free interior $P$ creates no additional boundary requirement except the indicated faces. The double incidence is the regular two-scalar test $m=O$ on these placements. Equivalently vary $O$ slightly and use the ordinary mod-two boundary formulas on both incidence families. Simultaneous occurrences at a lip and a double incidence, or at a lip and the cut, are absent at generic choices. In applying existence versions an incidence at both tests can simply be retained as a lip placement. All strict size margins allow small perturbations.

<a id="s-u-07" name="s-u-07"></a>

### 7. The residual family and its limitation

Assume $\nu_W(I)=1$. If neither of the two diagonal incidence tests has a qualifying lip placement with $h\ge u$ (including $L_1$, where $h\ge\rho$), there is a connected interval of placements
$$
     P\in D,\quad A,B,C\in\Gamma,\quad O\in(B,C),\quad
                        W\text{ odd},\quad h\ge u
$$
whose two ends have $h=u$ and opposite signs of $m\cdot n$. This follows from the second one-manifold in §6. Its double incidences have odd count, so some interval has a change in the sign. In particular this interval reaches $h\ge1$.

Write $t=m\cdot n$ on the interval and $R=\max_\Gamma |z|$. Then
$$
           |A|=|P|=\sqrt{t^2+h^2},\qquad
           q\ge 1+|t|,\qquad 1+2|t|\le R .                     \tag{U6}
$$
The path of $A$ avoids all points at radius at least $\max_{\overline D}|z|$ since $P$ is in the open chamber. It also avoids all points of radius at most $\min_{\overline D}|z|$. At the two ends the common radius is at most $\sqrt{((R-1)/2)^2+u^2}$. The chord $AP$ is tangent at its midpoint to the circle centered at $O$ of radius $|t|$.

The closed walk following the $A$ path, the terminal segment $AP$, the reversed $P$ path and the initial segment $PA$ winds oddly around $O$. Indeed use the swept-segment degree and the odd count of sign changes at $t=0$. The two short end chords have length $2u$ and distance at least $\sqrt{1-u^2}$ from $O$, by (U6) at their ends. Both chords are in the closed $2u$-neighborhood of the chamber.

For example take a boundary point $X$ not on either endpoint trajectory and with a path from $X$ to infinity avoiding $\overline D$ and $\Gamma$ except at $X$, avoiding also the two short end chords. If $X$ is outside $\overline D$ and has an interior path from $O$ remaining outside $\overline D$ and avoiding both short end chords, we have a contradiction by the odd winding. In particular this applies to any such point at radius at least $\max_{\overline D}|z|$ when both access paths stay at distance greater than $2u$ from the chamber. One must include the end-chord obstruction. An arbitrary small end chord can close a large winding return even if the $A$ path misses a chosen extreme.

At the closing segment the missing vertex is usually in the interior of the original domain. In the other alternative the last term $F^\pm(u)$ is an interior placement at a prescribed short half-diagonal. Neither alternative supplies four original boundary points.

[Edition contents](#edition-contents) · [Next chapter](#ch-v)

---

<a id="ch-v" name="ch-v"></a>

## V. Ordered bisector hits and a whole component of chords

<details>
<summary>Sections in chapter V</summary>

- [1. Reading the two rays](#s-v-01)
- [2. Interior witnesses and the empty word](#s-v-02)
- [3. Closing through a point of the disk](#s-v-03)
- [4. A persistent word and a simultaneous list of contacts](#s-v-04)
- [5. Three degree maps on the same component](#s-v-05)
- [6. Return to actual separating gaps](#s-v-06)

</details>

The potential in [U §5](#s-u-05) uses the parity of a collection of hits. The order of the hits contains more information. In §1 the extra information gives an orientation wherever a reduced word survives. In §§3–6, changing the closing path of a winding test gives two letters that each have odd multiplicity. On that restricted pair space the empty word cannot occur.

Throughout this chapter $M=A_{\max}$ is the maximum area, in contrast to the minimum chord length denoted by $M$ in some earlier chapters. Normalize the disk to the closed unit disk strictly inside the domain.

<a id="s-v-01" name="s-v-01"></a>

### 1. Reading the two rays

For $A,P\in\Gamma$ distinct, put $m=(A+P)/2$, $h=|P-A|/2$, $e=(P-A)/(2h)$ and $n=Je$. Write $\alpha$ for the positive boundary arc from $A$ to $P$ and $\beta$ for the complementary arc. Fix a positive continuous cutoff $b=b(A,P)$, symmetric in the two contacts, with $2hb>M$. Scan the two rays
$$
                  B(q)=m-qn,\qquad C(q)=m+qn
$$
in descending $q$, down to the cutoff. Record each boundary hit with its ray and its arc $\alpha$ or $\beta$. Cancel adjacent equal letters until no more can be cancelled. This is the reduced word in the free product of two-element groups. Its value is independent of the cancellation order. The empty word is allowed.

A joint hit above or at the cutoff would be a forbidden rhombus. Thus, as long as both terminal positions miss the boundary, the reduced word is locally constant. At a crossing of a single terminal face it changes only by appending or deleting a terminal letter. One can use these assertions without an assumption of finite transverse crossings. In a compact scanning interval, distinct letters have disjoint compact sets of possible times. Subdivide in order into finitely many intervals containing at most one type, with the dividing times off the contact set. Record that type once if and only if the side of the Jordan curve changes from one end of the interval to the other. The exterior side includes the starting points beyond the bounded domain. Refinement preserves the reduced word, and the same subdivisions work under small changes of the pair, including small uniform perturbations of the parametrized Jordan curve. If the terminal point is on a face, ignore any ambiguous last letter by using only conclusions independent of its presence.

Reversing $A,P$ exchanges both the rays and the arcs, preserving the order of the scan. Hence the first letter of a nonempty reduced word gives a continuous choice of one member of the unordered pair, for instance via its ray. This works also at adjacent face crossings when none of the neighboring words is empty. If the word is empty and both terminal positions are off the boundary, both are exterior, by counting the parity on each ray separately.

#### A refinement by homotopy classes

Normalize $A,P$ to $-1,1$ by complex similarity and let $X$ be a bisector hit. An isotopy of $\Gamma$ to a positively parametrized circle gives a path of the normalized image of $X$ in $\mathbb C\setminus\{-1,1\}$, always using the same three parameters for the three points. Make a loop based at zero by starting with the imaginary-axis segment to the original normalized $X$, following that path, and returning to zero by a straight segment. The last segment avoids the punctures because at the round end the third position is strictly above or below the real axis. Its half-plane is prescribed by its arc. The based homotopy class in the twice-punctured plane gives a discrete refinement of the letters. Reversal of the ordered pair acts by $z\mapsto-z$ on this label. For a fixed isotopy this is locally constant by continuity. Compactness of hits bounded away from the endpoints gives only finitely many labels locally. Independence from the choice of isotopy is not needed.

If two hits $X,Y$ on one arc have equal labels, the subarc between them closed by the bisector segment is nullhomotopic off $A,P$. Indeed during the isotopy that subarc stays off the punctures, and the round-end subarc and its straight links to zero lie in the same half-plane together with zero. The two labels therefore give exactly the class of this loop up to a change of basepoint or reversal. The analogous two integer winding labels follow by abelianization.

<a id="s-v-02" name="s-v-02"></a>

### 2. Interior witnesses and the empty word

If one of the two terminal positions is interior, its ray contributes an odd number of letters, so the word cannot be empty. If, say, $B(b)$ is interior and $C(b)$ is allowed to cross the boundary, reduce and discard any terminal run consisting only of $C$ letters. Equivalently take the right coset by the subgroup generated by the $C$ letters. This coset is locally constant throughout that open set of triples $(A,P,b)$ with $2hb>M$ and $B(b)$ interior. Its representative without the terminal run has at least one $B$ letter. The first letter works simultaneously on both open sets where at least one of $B(b),C(b)$ is interior.

In particular, under the area hypothesis there is no path carrying a pair to its transpose through these triples, even when the cutoff varies along the path, provided a witness remains interior at all times. This is stronger than requiring both terminal points interior along the path. The existence of such a path for an arbitrary domain has not been established.

A proof based only on the first letter would still have to control all components where the word is empty. Even if every path between transposed pairs meets that exceptional set, it does not follow that a component of the exceptional set joins the two ends of the ordered parameter cylinder. An invariant component in its middle can obstruct paths as well.

<a id="s-v-03" name="s-v-03"></a>

### 3. Closing through a point of the disk

Now change roles. The prescribed pair is called $B,C$, and the comparison will use genuine contacts on the line perpendicular to $BC$ through its midpoint. A signed parameter describes which side of the center this midpoint lies on.

Normalize a positive Jordan curve to contain the closed unit disk strictly inside and let $M$ be the maximum rhombus area. Fix
$$
 0<D<1,\quad c=\sqrt{1-D^2},\quad 0<b<1-D,\quad 2bc>M .
$$
For ordered distinct boundary points $B,C$ put
$$
 n=(C-B)/|C-B|,\quad e=-Jn,\quad q=|B-C|/2,\quad
 m=(B+C)/2=t e+d n,\quad Z=d n .
$$
Work on the open pair set $q>b,\ |d|<D$. Define $\phi\in(0,2\pi)$ by
$$
 t+iq=\sqrt{t^2+q^2}\exp(i\phi/2).
$$
Write $\beta=(B,C)_\Gamma,\ \alpha=(C,B)_\Gamma$. Require the change of argument along $\beta$ about $Z$ to equal $\phi$ as a real lift. This is a locally constant restriction. It persists under reversing $B,C$, which fixes $Z$, exchanges the arcs and sends $\phi$ to $2\pi-\phi$.

Close $\beta$ by the two segments $C\to Z\to B$ and $\alpha$ by the reverse two segments. Let $L_\beta,L_\alpha$ be the winding numbers, with inward values at boundary tests away from these segments. Use the two letters
$$
 X=Z+x e\in\beta,\quad x>0,\quad L_\beta(X)=1,\qquad
 Y=Z-y e\in\alpha,\quad y>0,\quad L_\alpha(Y)=1.
$$
The value at an $X$ is defined as $1-L_\alpha(X)$, and likewise for $Y$. Crucially neither ray meets the broken closure after leaving $Z$. In particular a contact crossing $m$ causes no change in these labels.

Both types have odd crossing count. For the positive ray, $L_\beta$ is one immediately after $Z$, by the exact argument lift, and is zero beyond the whole curve. For example truncate the broken closure near $Z$ on the side away from the positive ray, or compute the loop winding about $Z+\epsilon e$ directly. A transverse passage through $\beta$ changes the integer winding by one, the inward side always having the higher value. Thus the crossings between levels 1 and 0, precisely the retained $X$ letters, have odd count. The opposite arc has change $2\pi-\phi$ about $Z$, so the same argument applies to the opposite ray. This uses the full arcs without any further restriction on the individual angular sheets of $X,Y$.

<a id="s-v-04" name="s-v-04"></a>

### 4. A persistent word and a simultaneous list of contacts

Read the letters in order of decreasing value
$$
                   X:\ x-t,\qquad Y:\ y+t.
$$
Allow negative values. At a tie between types the four points would form a rhombus of area $q(x+y)>2bc$. Thus there is no such tie. Cancel equal adjacent letters as in §1. The reduced word is locally constant. For nontransverse data use compact separation into value windows and the local mod-two crossing degree in each window. Each retained contact is separated from the closure segments and the other arc. Consequently the labels are stable on the contact set and the window calculation also works for continuous Jordan parametrizations.

Both multiplicities are odd, so the reduced word is alternating of length $4j+2$, and reversal of $B,C$ interchanges its letters. Select an $X$-first component of odd degree as in §5. Write $k=2j+1$. For **every pair in that component** there is an ordered list of actual contacts with
$$
    x_1-t>y_1+t>x_2-t>y_2+t>\cdots>x_k-t>y_k+t .
$$
The partner degree for this entire list is odd. Indeed on a transverse fiber count subsequences of the unreduced word equal to the reduced word. Deleting a consecutive pair of identical letters does not change the parity. A valid subsequence cannot use both copies, and the choices using exactly one cancel in pairs. At the end there is one subsequence. The degree argument also works in value windows since adjacent slots use different letters. Strict comparisons and distinctness of contacts are protected on compact parameter subsets by the absence of ties between opposite letters.

For example, the reduced word $XY$ requires one positive-ray contact exceeding the opposite comparison. The example $XYXYXY$ requires three such inequalities on the **same** prescribed chord, with two strict comparisons in the other direction between them. Both multiplicities in this example are three. Existence of a longer alternating word is not asserted here.

<a id="s-v-05" name="s-v-05"></a>

### 5. Three degree maps on the same component

Cut at $t=d=0$. These are the antipodal equal-radius pairs about the disk center, all with $q>1$. On the exact argument lift, the count modulo transposition is odd. On ordered parameters $s<u<s+1$ modulo common integer translation let $\theta(s)$ be the real argument lift about $O$, in radians, and $R(s)$ the radial function of the parameter. The zero equations at the central fiber are
$$
 \theta(u)-\theta(s)-\pi=0,\qquad R(u)-R(s)=0 .
$$
Under $(s,u)\mapsto(u,s+1)$ they both negate. The linear homotopy to $2\pi(u-s)-\pi$ and $\cos(2\pi u)-\cos(2\pi s)$ excludes both open ends of the parameter annulus uniformly by the first equation. The model has one regular quotient zero. This proves the parity without assuming a radial graph. At the zero, $Z=O$ and the positive lift in §3 is exactly the first equation. The equations are equivalent locally to $(t,d)=0$ by a nonsingular change at each regular pair.

Each orbit has one $X$-first representative. Hence an open connected component $U$ of the restricted pair set has an $X$-first word and odd local degree at the central pair of levels. For smooth generic data use the finite transverse fiber, or use the mod-two degree on compact isolated subsets. A compact subset of the open pair set is covered by finitely many components since components are open. At each of the targets below properness follows by compactness, exclusion of $q=b$, $|d|=D$, and closedness of a component relative to the open set. Thus ordinary continuation gives the following conclusions on $U$.

* The map $(t,d)$ covers the open disk $t^2+d^2<1$ intersected with $|t|<\sqrt{1-b^2}$ and $|d|<D$, with degree one modulo two. Indeed disk avoidance on the two endpoints forces $q>|d|+\sqrt{1-t^2}$ in this range.
* The map $(\phi,d)$ has odd degree for $|d|<D$ and $(1-D)\sin(\phi/2)>b$. In fact $\sqrt{t^2+q^2}>1-D$. At $\phi=\pi$ this is the same central degree.
* On $U\cap\{t>0\}$ the map $(q,d)$ has odd degree on $(b,1)\times(-D,D)$. The same holds on $U\cap\{t<0\}$. For each fixed $d$, the end $t=0$ forces $q>1+|d|$. Use the region $t\ge0,\ q\ge q_*$ on the $d$-fiber for $b<q_*<1$. The two faces have the same degree by the boundary count, using a regular perturbation as necessary. The negative side is identical. The two halves themselves need not be connected.

These are statements about one open connected set of ordered pairs. They do not require a continuous choice of any one partner.

<a id="s-v-06" name="s-v-06"></a>

### 6. Return to actual separating gaps

If $t>0$, all selected $X_i$ lie strictly beyond the actual line $BC$ since $x_i>2t+y_i$. Every $Y_i$ is on the other side of the triangle with vertices $B,C,Z$. Replacing the broken closure by the straight chord leaves both tests unchanged. In particular
$$
            K_{BC}(X_i)=1,\quad K_{BC}(Y_i)=0,\quad K_{BC}(Z)=0.
$$
Here the last assertion follows from the exact lift and closure by the minor angle at $Z$. If $q\le b_1$ for some $b<b_1<1-D$, the chord misses the disk center and the entire segment $OZ$, so $K_{BC}(O)=0$. Its distance from $X_i$ exceeds $c$. By the subdivision in [T §2](#s-t-02) every $X_i$ is hidden by a straight interior gap of length at most $2b_1$ and depth greater than any fixed $l<c$.

Take a component of $U\cap\{t>0,\ b<q<b_1\}$ with odd $(q,d)$ degree. There is one choice of a component of this hidden set for each $X_i$ with odd simultaneous partner degree throughout that pair component. This follows by splitting the list count on one compact fiber according to its locally constant labels and continuing. Repeated labels are allowed. This recovers the short-chord localization on the same word component that also reaches both signs of $t$ and all the preceding ranges. It does not identify the hidden label through a passage at large $q$. For $t<0$ the inequality for the selected list is no longer a lower bound on distance from the chord, and one must not infer such a localization there.

**Stopping point.** The component $U$ consists of true chords. For $t>0$ a selected comparison gives a kite with four true contacts but unequal distances from its two axial contacts to the chord line. Equality of these distances is exactly the forbidden rhombus equation in this range. Extending a selected component toward a smaller cutoff could merge components, lose the chosen hidden label, or reach such equality at a smaller area. Surjectivity of the displayed degree maps is not a rule for selecting a continuous partner.

[Edition contents](#edition-contents) · [Next chapter](#ch-w)

---

<a id="ch-w" name="ch-w"></a>

## W. Displaced perpendicular chords and obtuse pairs

<details>
<summary>Sections in chapter W</summary>

- [1. Two prescribed lengths and one displaced midpoint](#s-w-01)
- [2. The two incidences in succession](#s-w-02)
- [3. Changing the ordering on short-pair components](#s-w-03)
- [4. A matrix identity for the transition](#s-w-04)
- [5. An obtuse pair with prescribed half-lengths](#s-w-05)
- [6. Comparison with the target](#s-w-06)

</details>

The first test below measures a transition between two ways of ordering chords. It allows the midpoint of the second chord to slide a positive distance along its own line. The second result shows that even changing the orientations component by component leaves an odd count. The last result places both midpoints together and allows an obtuse angle between the oriented directions. In both tests it is important to keep track of exactly which equation has been relaxed.

<a id="s-w-01" name="s-w-01"></a>

### 1. Two prescribed lengths and one displaced midpoint

Let the positive Jordan curve strictly enclose the closed unit disk about $O$, and let $M$ be its maximum rhombus area. Suppose
$$
           0<H,Q<1,\qquad 2HQ>M.
$$
For an oriented unit frame $e,n=Je$ use four true contacts
$$
 A=m-h e,\quad P=m+h e,\quad
 B=m-(q+v)n,\quad C=m+(q-v)n,\qquad v>0.                   \tag{1}
$$
Thus the line of the second chord goes through the midpoint of the first chord. We prescribe $h=H,\ q=Q$, and do not require $C$ to be on the positive side of $AP$. The following test has odd mod-two degree in $m,e,v$.

* The boundary order is $A,B,P,C$.
* All positive side-arc winding marks are zero at the respective two other vertices.
* Both $K_{AP}(O)$ and $K_{BC}(O)$ are even. Here $K$ refers to a positive boundary arc closed by its reversed straight chord.

One can keep
$$
                  K_{AP}(B)=1,\quad K_{BC}(A)=0,\quad K_{BC}(P)=1.             \tag{2}
$$
The last tests are defined even if $C=m$. The test $K_{AP}(C)$ must not be kept. It can change when $C=m$.

<a id="s-w-02" name="s-w-02"></a>

### 2. The two incidences in succession

Use generic smooth data and mod-two degree as in [Chapter T](#ch-t). First impose $O\in(B,C)$, allow $h\ge H$ and leave $q$ free. Necessarily $q>1$. The face $v=0$ would give area $2hq>M$ and is absent. All contacts stay distinct and bounded. There is no contact on a nonincident side. In particular at $C=m$ neither $A$ nor $P$ is on the side from the other to $C$. Thus the side marks and (2) are locally constant. At this stage the only moving label is $K_{AP}(O)$.

On this one-dimensional family its parity changes precisely at $m=O$, since the lines of the two chords intersect there and $O$ is already on the second chord. At $m=O$ the two opposite contacts $A,P$ have equal radii and $B,C$ are on opposite rays with $|B|>|C|$. The centered marked kite count gives one modulo two. To see this directly, first omit the length inequality between the radii of $B,C$ and take the free quotient by reversing both pairs. Isotopy about $O$ to a slightly displaced circle gives one marked orbit. Tests (2) follow from the marks by adding the two adjacent triangular pieces on the convex centered kite. On the given curve equality of those radii is forbidden, so one unique representative has the required strict order. The boundary change of $K_{AP}(O)$ now gives an odd count on $h=H,\ O\in(B,C)$ with $K_{AP}(O)$ even.

Next fix $h=H$ and let $q\ge Q$ with no incidence constraint. Again $v=0$ is impossible by area. The short chord $AP$ misses $O$, so retain $K_{AP}(O)$ even. The parity of $K_{BC}(O)$ changes exactly at the preceding odd test, all of whose members have $q>1>Q$. The boundary is at $q=Q$ and its even class is odd, as asserted.

For regularization use the four independent contact parameters, or the four local signed evaluations at the displayed positions. They are separated by the positive chord lengths and the transverse displacement $h$ from the line $BC$. Orientations, marks and winding tests can be isolated on the contact space. The point $O$ can be varied generically for incidences. All counts have compact margins at any fixed allowed $H,Q$. The sole midpoint condition we deliberately allow to change is whether $C$ passes through $m$.

For each fixed $H$, the last continuation preserves any clopen restriction on the first ordered chord $(A,P)$ at length $2H$. At a regular level with smooth generic data, its compact components form a finite clopen partition. Thus some one connected component with $K_{AP}(O)$ even contributes an odd count at every admissible $Q$. No single prescribed chord is asserted to have this property. The two-length statement also produces a connected compact family covering any compact rectangular band of allowed lengths by the clopen degree argument.

At any such hit the point $B$ is separated from $O$ by some true interior gap of $AP$ and lies at distance at least $q+v$ from that gap. Likewise $P$ is separated by an interior gap of $BC$ at distance at least $h$. This follows from (2) and the two even labels by winding subtraction. When $v$ is large the two chords can be far apart even if both prescribed lengths are small. No upper bound on $v$ or transfer of the selected component through surgery follows from this count alone.

<a id="s-w-03" name="s-w-03"></a>

### 3. Changing the ordering on short-pair components

The side marks are now dropped. We first prove that independent choices of orientation on short-pair components preserve the odd total **both with and without** the cyclic order restriction. Work on smooth generic data with a regular length cutoff. A finite clopen partition can be used in place of the components.

Let a generic smooth positive Jordan boundary strictly enclose the closed unit disk at zero. Suppose its maximum boundary rhombus area $M$ satisfies $M<2s^2$ with $0<s<1$. Use the components $i$ of the space of unordered pairs on the boundary of distance at most $2s$, **including** coincidences. Write $i_0$ for the component containing the diagonal. For a generic regular threshold there are only finitely many components and every component other than $i_0$ has a positive lower bound on its distances. One can also use any finite clopen partition with the whole diagonal in one part.

Give every ordered distinct such pair $A,P$ the bit $a=K_{AP}(O)\bmod 2$ from the positive arc closed by the reverse chord. Reversal complements the bit. A continuous alternative ordering of the short pairs selects a bit $f(i)$ on each component. For this last statement on the diagonal component, use the connected short collar off the diagonal in the unordered space.

Take a positively oriented unit frame $e,n=Je$, an intersection point $z$, and offsets $x,y$. Put
$$
 A=z+(x-h)e,\quad P=z+(x+h)e,\qquad
 B=z-(q+y)n,\quad C=z+(q-y)n.
$$
Use $0<h,q\le s$, $2hq>M$. At $x=0,\ y>0$ count four true contacts for components $i,j$ of $AP,BC$ and their bits $a,b$. Denote the mod-two count by $W_{ij}^{ab}$. Either require positive boundary order $A,B,P,C$ or use no order restriction throughout §§3–4. The side marks are omitted.

These counts are independent of $h,q$ in the indicated range. This follows by continuation to $h=q=s$, with the endpoint $x=y=0$ excluded by area, and no coincidence possible on the positive vertical ray. All offsets stay bounded by the diameter at solutions. Moreover
$$
                    \sum_{i,j}W_{ij}^{00}=1.
$$
Repeat the two continuations of §§1–2 from their start with the chosen order restriction and without any marks. The centered quotient count by isotopy is one both with and without the order restriction. No contacts coincide in the two continuations there, so either version follows.

#### Changing the ray in the offset plane

At $h=q=s$ one may replace the positive vertical ray by any other ray avoiding the four corners $(\pm s,\pm s)$, with the **same** counts for every choice of labels. Without the order restriction simply continue the ray. Interior coincidences are admissible, and all ordered pairs individually remain distinct. Equivalently the four evaluations of a signed defining function give a compact mod-two degree test along each ray, and the origin is forbidden.

With the order restriction the only possible exits occur at a corner. At $(s,s)$ they are $A=C=z$, $P=z+2se$, $B=z-2sn$. The residual order required is $z,B,P$ in the positive sense. At each other corner one likewise has a right triangle with one common endpoint, specified order, and both leg components and bits prescribed.

For generic data each compatible triangle gives just one cyclic exit. One way to see this is to use all offsets in the sector between the two rays. With the offsets fixed at the corner, the three independent contact equations in $z,e$ are regular for a generic curve. For the coincident pair the extra equation obtained by subtracting their signed defining functions has derivative in the offset directions equal, up to signs of coordinates, to the unit normal at the common contact. Thus the full solution curve is regular and the relative displacement of the coincident pair has a nonzero tangent derivative there. Their parameter difference changes sign, giving one exit if the residual order is compatible. The same argument works at the other corners.

Every such triangle count is zero separately. If $i\ne i_0$, decrease the first half-length $h$ in the right triangle, keeping the second one fixed and moving the corner as required. All three contacts remain distinct at positive lengths. The two bits and the component restrictions are preserved. There is no small-$h$ end for this component. No area restriction is needed on this **triangle** deformation. If $j\ne i_0$ apply the argument to $q$. This leaves $i=j=i_0$. The total triangle count with the prescribed order and bits, summed over components, is zero by isotopy through curves enclosing the disk to a sufficiently large circle. For such an isotopy first dilate the original curve by a common large factor. Then apply the isotopy of [S §1](#s-s-01) with that dilation throughout, using the positive minimum distance from $O$ to the curves of the compact isotopy. The two leg lengths stay below two, and the final circle can have radius greater than the triangle circumradius. Subtracting all the other component counts gives zero for $i_0,i_0$ as well.

<a id="s-w-04" name="s-w-04"></a>

### 4. A matrix identity for the transition

Quarter rotation of the labels replaces $(A,B,P,C)$ by $(B,P,C,A)$ and the frame by $(n,-e)$. The offsets become $(-y,x)$, the components $(j,i)$ and the bits $(b,1-a)$. By the ray deformation in §3,
$$
               W_{ij}^{00}=W_{ji}^{01}=W_{ij}^{11}=W_{ji}^{10}.
$$
Consequently every common componentwise change of ordering satisfies
$$
                      \sum_{i,j} W_{ij}^{\,f(i)\,f(j)}=1 .
$$
In the sum the terms with equal chosen bits are unchanged. On the remaining terms the two indices are transposed, preserving their sum.

In fact every row sum of $W^{00}$ agrees with the corresponding column sum. Keep $i,a=0$ fixed and increase $q$ from $s$ past the diameter while forgetting $j,b$. There is still no offset-zero end by area and no coincidence on the ray. This proves $\sum_j(W_{ij}^{00}+W_{ij}^{01})=0$, as required. Thus even **independent** orderings $f,g$ preserve the odd total, since
$$
 W_{ij}^{\,f(i)\,g(j)}
 =W_{ij}^{00}+(f(i)+g(j))(W_{ij}^{00}+W_{ji}^{00})
$$
and the correction has total sum zero.

This argument concerns arbitrary componentwise changes made on the **full** short-pair space up to $2s$. It need not apply to choices on separated parts of a single length level. It also does not treat the side marks, which can change at collinearities outside the corner itself. The unrestricted-order version also works with the free swap in §5 at constant radius $s$ and a common ordering. The two opposite orientations of the same chord can never both be selected.

<a id="s-w-05" name="s-w-05"></a>

### 5. An obtuse pair with prescribed half-lengths

Let the positive Jordan boundary $\Gamma$ strictly enclose the closed unit disk about $O=0$. Fix $0<b<1$ such that the largest area $M$ of an inscribed rhombus is below $2b^2$. Let $g(z,e)$ be a continuous function on plane points and unit vectors, even in $e$, with
$$
 g(z,e)\ge b,\qquad g(z,e)<|z|+1\quad\text{whenever }z\parallel e.       \tag{W3}
$$
Include $z=0$ in the second test. There is no upper bound imposed away from these directions. On a genuine chord $z\pm g(z,e)e$ the segment cannot contain zero. Such a segment would be radial and reach more than one beyond zero. Orient such chords $A=z-g e,\ P=z+g e$ by requiring $K_{AP}(O)$ even, using the positive boundary arc and its returning chord. This selects precisely one orientation.

**Conclusion.** There is a common midpoint $m$ with two such oriented chords, one of direction $e$, one of direction $f$, with the angle from $e$ to $f$ strictly between $\pi/2$ and $\pi$. Their lengths are $2g(m,e)$ and $2g(m,f)$. The ordered test has odd mod-two degree. In particular for a constant radius $b$ there is a rectangle of circumradius $b$ with these oriented diagonals.

#### Deforming the prescribed lengths

For $g=b$ use §§1–2 with $H=Q=b$ and omit the cyclic order, side marks and (2) there. Keep the two individual even labels. As proved in §3, the degree is still one by repeating the argument from its beginning. Merely forgetting restrictions on an odd set would be insufficient. At the centered face all four positions lie on distinct rays. The quotient of the unrestricted centered kites has the same odd degree by isotopy to a displaced circle. The four contacts are distinct throughout the two perpendicular displaced families, and no mark other than the parity at $O$ of each chord is needed.

In detail the initial test has first midpoint $m$, first direction $e$, second midpoint $m-vJe$ for $v>0$, second direction $Je$. Replace the two half lengths by $g(m,e)$ and $g(m-vJe,Je)$ via linear interpolation with $b$. At $v=0$ the area bound excludes contacts and $v$ is bounded above by the diameter at all possible contacts. No individual chord can cross $O$ at a solution by (W3). The two tests are thus retained separately through the homotopy.

#### Turning the second direction

Now keep the two midpoints as above and set $f=\exp(i\beta)e$ for $\pi/2\le\beta\le\pi$. Use the new second half length $g(m-vJe,f)$. There is no restriction on the order of the four parameters. A coincidence between slots on different chords in the interior of the homotopy is allowed. Use the four signed boundary evaluations, with the two even labels on their common zero set. Each chord is individually nonzero and avoids $O$, so its label is always defined locally on the zero set.

On the $\beta=\pi$ end the map
$$
              (m,e,v)\longmapsto (m-vJe,-e,v)
$$
is a free involution interchanging the two chords with their orientations retained. It preserves all labels and interchanges the two pairs of evaluations. At $v=0$ on this end the chords would be the same with opposite orientations, so both could not be selected. Thus the end has degree zero modulo two. For regularization, perturb on the free quotient in local trivializations of the bundle given by permuting the evaluations. Lift back to get the even count. The compactness and isolation margins permit extending arbitrarily small such perturbations over a collar of this end.

The only remaining boundary is $v=0$. Neither angular endpoint is available there. Its degree is one by counting the entire boundary, and its actual contacts are necessarily distinct at the strictly intermediate angle. On a nonsmooth curve take a small isolating neighborhood of the selected compact zero set before regularization. Equivalently pass first to smooth generic approximants with the same strict margins. The condition on (W3) at radial directions is uniform on the compact range of possible midpoints. Reversal still excludes the endpoint at $\pi$ on the limiting curve.

<a id="s-w-06" name="s-w-06"></a>

### 6. Comparison with the target

Forcing the two directions very close to opposite does not yield a rhombus. If one makes $g$ very large away from radial directions, the limiting chords may become collinear or coincide on a line through $O$. The even labels need not survive passage through such a line in the limit. The obstruction holds for every continuous radius prescription under (W3). It is compatible with the small-area hypothesis as far as this argument shows.

The displaced-chord test has the correct angle and a nonzero error in the common-midpoint equation. The obtuse test has a common midpoint and an error in the angle. There is no conclusion that the two errors can vanish together. Even a true rectangle of circumradius $b$ can have very small area when its two oriented diagonals are close to opposite.

[Edition contents](#edition-contents) · [Next chapter](#ch-x)

---

<a id="ch-x" name="ch-x"></a>

## X. A fixed finite straight network cannot be a collapsing limit

<details>
<summary>Sections in chapter X</summary>

- [1. A local exclusion](#s-x-01)
- [2. The lifted walk and a length test](#s-x-02)
- [3. A section avoiding the missing point](#s-x-03)
- [4. Geometry of the two-dimensional families](#s-x-04)
- [5. Selecting the section and describing the mirror pieces](#s-x-05)
- [6. No escape to zero from a cyclic placement](#s-x-06)
- [7. Transfer](#s-x-07)
- [8. Scope](#s-x-08)

</details>

A useful test of a proposed compactness argument is whether it can handle arbitrarily many repeated traversals of a finite graph. We prove a qualitative result of this kind. Its three ingredients are a shortest return in a covering tree, an equation that avoids the single artificial closing position, and a classification of motions on the finitely many supporting lines. The projection of the graph obtained in the proof may cover the same plane point many times.

**Claim.** Let $G$ be any finite graph in the plane made of straight segments. Take continuous closed plane walks $z_i$ uniformly within $o(1)$ of $G$ as sets, with nonzero winding about a fixed $D\notin G$. Then the liminf of the suprema of areas of rhombi on $z_i$ is positive. In particular, no sequence contradicting the weak conjecture has a finite straight network as its Hausdorff limit.

We use the first sentence in the sense $\sup_t\operatorname{dist}(z_i(t),G)\to0$ and may reduce to a connected graph. In the proof take a subsequence along which the area suprema tend to zero and the walk images have Hausdorff limit $G'$ contained in $G$. This is itself a finite straight graph. Indeed on the interior of any edge, components not connected to either endpoint would disconnect the limit, unless the whole limit is a subinterval. The subinterval case cannot carry the winding. Replace $G$ by $G'$ and subdivide vertices and intersections throughout.

Write the ordered vertices as
$$
 A=m-he,\quad B=m-kn,\quad P=m+he,\quad C=m+kn,\qquad
 n=Je,\quad e=(\cos\theta,\sin\theta),\quad h,k>0.
$$
The side length is $L=\sqrt{h^2+k^2}$ and the area is $2hk$. The ordering is positive in the plane. Here we also use positive order on the actual parameter circle of an auxiliary walk. A shift of labels by one rotates the frame by a right angle and interchanges $h,k$.

<a id="s-x-01" name="s-x-01"></a>

### 1. A local exclusion

The graph $G$ cannot contain small segments from the same point on three rays at angles $0,45,135$ degrees, in any rotated or reflected frame. Indeed take a sufficiently small common multiple of the four positions
$$
 A=(\sqrt3-1,0),\quad B=(\sqrt3+1,0),\quad P=(1,1),\quad C=(-1,1).
$$
The first two lie on the first ray. They give a transverse rhombus. To see this fix $P$, use the two parallelogram equations to fix the height of $C$ and the separation of $A,B$, then solve $|A-C|^2=|A-B|^2$ by varying their common translation, with nonzero derivative $2\sqrt3$ at the displayed scale. The points can be kept inside open edges. After a subsequence, at all but at most one point per open edge, a sufficiently small subsegment about the point admits approximating true traversals, in either orientation by reversal. For a fixed sequence of projecting walks onto $G$ the portions on the open edge are intervals attached at one of its ends. Their maximal reaches from the left and right have limiting intervals covering the whole edge by Hausdorff convergence. Save a single common scale avoiding their finitely many meeting endpoints, along a subsequence. Use a true value close to $P$ and the three other traversals independently. The local degree is nonzero by homotoping each traversal in its small box to a linear passage, keeping the endpoints on the two opposite end faces up to vanishing errors. This contradicts collapse.

We use a slightly more general form. The three rays at angles $0,\alpha,\beta$ with $0<\alpha<\beta<\pi$ give this exclusion if the two consecutive gaps are unequal. Reflect if necessary so $\alpha<\beta/2$. Take $P=(\cot\alpha,1), C=(\cot\beta,1)$, $w=\cot\alpha-\cot\beta>\csc\beta\ge1$, and put $A=(\cot\beta+\sqrt{w^2-1},0), B=A+(w,0)$. Both abscissas are positive and the same transverse argument works.

In particular **four rays on the four different lines of a fan at $45^\circ$ increments are impossible**, regardless of the choices of signs of the rays. For a direct verification measure circular gaps in units of $45^\circ$. The four positive integers sum to eight and no consecutive sum can be four, including a single four, since no two rays are antipodal. The partitions $(1,1,3,3)$ and $(2,2,2,2)$ thus cannot occur. The remaining possibilities $(1,1,1,5)$ and $(1,2,2,3)$ have a consecutive 1 and 2 or give three rays with gaps 1 and 2 by skipping one ray.

<a id="s-x-02" name="s-x-02"></a>

### 2. The lifted walk and a length test

#### Choosing a shortest return

Approximate $z_i$ uniformly by continuous walks $\lambda_i$ in $G$. This is possible by choosing a fine mesh of consecutive positions, replacing these by points of $G$ and connecting successive choices by small paths. The intrinsic length metric on the compact finite graph induces its original topology. We may use piecewise linear walks. The projected walks have the same winding about the fixed point for large $i$. It suffices to use a connected component of $G$ after taking a subsequence.

Let $T$ be the universal covering tree of $G$, with its intrinsic length metric and projection $\pi_T$. Lift the walks on a parameter interval to $T$. Starting lifts may be changed by deck transformations.

Consider all positive finite limits of distances
$$
 d_T(\widetilde\lambda_i(s_i),\widetilde\lambda_i(t_i)),\qquad s_i<t_i,
 \qquad d_G(\lambda_i(s_i),\lambda_i(t_i))\longrightarrow0
$$
over subsequences. The collection is nonempty. Indeed the arc in $T$ between the two lifted endpoints of a whole walk projects to a nonconstant reduced closed path by nonzero winding. It contains a subarc projecting to a simple circuit. Every point of the lifted endpoint arc is visited by the walk, in the sense that a prescribed finite list in arc order occurs at successive times. A finite graph has only finitely many simple circuits. All positive limits are bounded below by the girth of $G$. To see this, align the starting points by deck transformations in a fixed compact fundamental set. A bounded terminal distance gives a convergent subsequence of endpoint pairs in the proper tree. The limiting nonconstant arc projects to a reduced closed path containing a simple circuit. A minimum $p>0$ occurs, by diagonal choice of witnessing subsequences approaching the infimum.

Choose such a sequence, align its lifts, and let $x,y$ be the limiting endpoints. The length-$p$ arc $I=[x,y]$ projects to a simple polygon $Q$ with only its ends identified at $V$. Otherwise a proper nonconstant subarc has the same projected endpoints, and its witnesses on the approximating arcs give a smaller positive limit. Here one may use the nearest-point projections onto the approximating arcs, which converge to each chosen point and have the correct order. Fix the arclength coordinate $[0,p]$ on $I$ and reverse the walks and the choice of endpoints if needed to orient $Q$ positively.

Choose $\epsilon_i\downarrow0$ sufficiently slowly that the selected lifted walks reach the points $x_i,y_i$ of $I$ with coordinates $\epsilon_i,p-\epsilon_i$, in that order. Stop at the first visit to $y_i$ and start at the last visit to $x_i$ preceding that stop. By the separating property of points of $T$ this entire subpath lies in the band whose nearest points on $I$ have coordinates in $[\epsilon_i,p-\epsilon_i]$. The subpath covers $[x_i,y_i]$.

Let $B$ be the closed subtree of $T$ consisting of $I$ and all attached subtrees rooted strictly in its interior. Form $X$ by identifying $x$ and $y$ in $B$. This proper unicyclic graph has no extra branches at the identified point $V$. Its projection $\pi$ into $G$ is locally injective even there, by simplicity of $Q$, and is length preserving on every edge. In particular a prescribed path of $G$ has at most one lift from a given initial point, although a lift may fail to exist. Complete the selected lifted walk by the missing short arc in $Q$, obtaining $g_i$. Its image $H_i$ contains $Q$, and the retraction of the walk to $Q$ has degree one.

Extract a local Hausdorff limit $H$ of these images. For example the distance functions of $H_i$ are equicontinuous and bounded on each compact set, so may be taken to converge locally uniformly. Properness identifies the limit with the distance to its zero set. Each $H_i$ contains the full path from any of its tree points to the root on $Q$, and the same holds for $H$. This makes $H$ connected, and its intersection with each open tree edge is an initial interval from the root end, or empty. It is a locally finite graph after subdivision. It contains every simple path in $X$ joining two of its points.

We record the metric conclusion of minimality. Before identifying $x,y$, let
$$
 \widehat H=I\ \cup\ \{\text{tree points of }B\text{ corresponding to }H\setminus Q\}.
$$
Every point of $\widehat H$ is a limit of actual visits on the trimmed lifted walks. This includes both ends of $I$, approached by $x_i,y_i$. If $u,v\in\widehat H$ are distinct with the same plane projection, then
$$
                         d_T(u,v)\ \ge\ p.                 \tag{Xr}
$$
Choose visits tending to $u,v$ and order their times in either direction after subsequencing. A smaller positive limit would contradict the defining minimum.

#### The length test

Use $\pi:X\to G$ to read the four plane positions. The actual positions of the original walk on the selected subpath are within $o(1)$ of their projections. On the omitted closing interval we can linearly join the two actual endpoints, still with $o(1)$ projection error since both tend to $V$.

We repeatedly use the following consequence. Start with a cyclic rhombus on $Q$ of side $L$. Suppose two of its opposite contacts admit paths in $H$ ending at points with identical plane position, with sum of path lengths strictly less than $2L$. This is impossible. Indeed retain only the terminal portions beyond the last points $R,S$ on $Q$, of lengths $a,b$. The intrinsic distance on $Q$ between the two initial contacts is at least $2L$ since both complementary arcs contain another vertex. Hence $d_Q(R,S)>a+b$. In particular $R,S$ differ. The terminal portions lift to the cut tree, choosing an endpoint copy of $V$ if necessary. The part of the cut arc joining their roots omits a complementary arc longer than $a+b$, giving distinct coincident projections at distance less than $p$. This proves the test. In particular if both tracks lie on one straight line and their projected intervals overlap, one can use the shortest route to a common position in the overlap.

<a id="s-x-03" name="s-x-03"></a>

### 3. A section avoiding the missing point

#### The direction count on the polygon

On every positively oriented simple polygon $Q$ and for **each** $\theta$, the equations
$$
 A+P-B-C=0,\qquad (P-A)\cdot n=0,\qquad (C-B)\cdot e=0
 \tag{X0}
$$
have degree one modulo two with positive cyclic parameter order $A,B,P,C$ and the two strict signs $(P-A)\cdot e>0$, $(C-B)\cdot n>0$. Count by degree even for nonisolated sets of solutions.

First, arbitrarily small rhombi are impossible on a fixed simple polygon. At a putative limit point there are just two rays locally. Three vertices on one line are impossible. Two pairs on different lines either constitute parallel opposite sides or have a common midpoint on both rays, which is impossible for distinct points on rays with a common origin. A collinear local arc is even simpler. Also if just one diagonal shrinks and the side stays positive, the cyclic order on the simple loop forces an adjacent coincidence, again impossible.

Choose a cutoff $L\ge\tau>0$ sufficiently far below the smallest cyclic side and below the distance of an interior point $D$ to $Q$. Throughout sufficiently small uniform perturbations there is no solution in the order region at the cutoff and no exit through a parameter or geometric degeneracy above it, by compactness. Take a generic smooth perturbation of the polygon parametrization, which need not be an embedding. The positively oriented cyclic solutions of the three free-angle equations above the cutoff, modulo cyclic relabelling, form a compact one-manifold without boundary. Incidences with $D$ on either diagonal are transverse and never simultaneous. See [S §§1–2](#s-s-01) for the independent contact perturbations and the proof that this total incidence count is odd. That proof deforms the Jordan loop through Jordan loops to a displaced circle for the incidence test, where the answer is one. The incidence itself supplies the necessary separation during that deformation.

On a circle component follow a labelling once around. Between incidences, form $K_{AP}+K_{BC}$ modulo two, where $K_{XY}$ is the winding about $D$ along the positive parameter arc from $X$ to $Y$ closed by the segment back to $X$. This sum jumps once per incidence. Since $K_{XY}+K_{YX}=1$ modulo two, it also differs by one after an odd cyclic relabelling. Thus the parity of incidences on this component equals the parity of the cyclic shift on its lift. The same parity is the degree modulo two of the diagonal angle taken modulo $\pi/2$ on this component. Indeed a lifted argument of $P-A$ changes by the shift times $\pi/2$ modulo $2\pi$. The angle map has total odd degree. At a regular angle each quotient solution has exactly one representative satisfying (X0) with the required positive signs, and the four equations are transverse there. For an arbitrary angle and on returning to $Q$, the count by degree is unchanged by compactness. This proves the assertion.

#### The new scalar equation

Set $u=(m-V)\cdot e$, $v=(m-V)\cdot n$, and choose parameters $b,\lambda_1,\lambda_2$ with $0<|\lambda|<1/2$. Use the additional scalar equation
$$
 F=u^2-v^2+2buv+\rho(h,k)(\lambda_1\cos 2\theta+\lambda_2\sin 2\theta)=0,
 \qquad \rho(h,k)=\frac{h^2k^2}{h^2+k^2}.                     \tag{1}
$$
It changes sign under one shift of labels. **No positive solution contains $V$**, since at $A=V$ or $P=V$ the leading expression is $h^2$, and at $B=V$ or $C=V$ it is $-k^2$, while $\rho\le\min(h^2,k^2)$.

On the simple polygon $Q$ take the degree modulo two of the three scalar rhombus equations and (1), with positive cyclic parameter order, modulo cyclic shifts. It is odd for every choice of these parameters. Indeed all the positively cyclic rhombi on $Q$ lie in a compact nondegenerate region as just proved. We may homotope the last equation among anti-invariant sections to $\sin(2(\theta-\theta_0))=0$, whose quotient degree is one by the direction count above. The equations define the ordinary mod-two zero count of a section on the free cyclic quotient. In defining (1) slightly off the rhombus equations use the four-point average as center, the two half diagonal lengths, and the normalization of the unit direction $P-A$ minus $J$ times the unit direction $C-B$ for $e$. This preserves equivariance.

We will show that for suitable parameters every component of the positive test in the lifted graph meeting a cyclic solution on $Q$ is compact and avoids degeneracy. This is sufficient. During the deformation we retain **actual cyclic parameter order**, which cannot change at a positive-area solution, even for a noninjective walk. Thus different orders of $Q$ placements in the same lifted component would cause no problem.

<a id="s-x-04" name="s-x-04"></a>

### 4. Geometry of the two-dimensional families

#### The fixed direction calculation

For an angle outside a finite set, in the space of placements on $G$, each supporting-line assignment yields a point or part of an affine line, or gives no placements. In the case of a nonconstant line of placements, each slot moves injectively along a fixed straight line, and the possible motions are as follows.

* Translation along four parallel lines with constant $h,k$.
* Dilation of a square about a single fixed point $o$, with the slots on four lines through $o$ at successive angles of $45^\circ$ as an unordered set.

For a fixed assignment this leaves only one possible open end of a positive interval, a total collapse in the dilation case.

To see this, fix supporting lines for all four slots. Exclude directions for which $e$ or $n$ is parallel to an edge. The two lines in an opposite pair must be distinct. For parallel lines the locus of midpoints is their midline and the signed half-length is constant. For lines meeting at $o$ take the linear involution $T$ with eigenvalue $-1$ on the direction of the $A$ line and $+1$ on that of the $P$ line. Then $he=T(m-o)$, so the midpoint locus is $o+\mathbb R Te$. The other pair has the analogous expression $o'+\mathbb R SJe$.

Unless both midpoint lines agree there is at most one placement. Coincidence of a fixed line with a rotating one, or of two rotating lines based at distinct points, can occur at only finitely many angles. With the same base point, outside finitely many angles coincidence requires $Te$ and $SJe$ parallel identically, since their determinant is a trigonometric polynomial. Hence $SJ=\lambda T$ for a scalar $\lambda$, and determinants give $\lambda=\pm1$. The zero trace of $S$ gives symmetry of $T$ by writing out $\operatorname{tr}(TJ)=0$. Thus $T$ is an orthogonal reflection and so is $S$, with axes differing by $45^\circ$ modulo $90^\circ$. Positivity gives $h=k$, and $|m-o|=h$, so $o$ lies on the circumcircle of the square. No slot equals $o$ since the opposite slot would then force a forbidden edge direction. In the parallel case coincident midlines give the stated translation. Intersecting the line of placements with the four closed segments and the two strict signs gives intervals.

#### Allowing the angle to vary

Temporarily consider all positive placements on $G$ before imposing (1). The finite list of closed supporting-line assignments produces the following sets, plus a semialgebraic remainder of dimension at most one.

* Four parallel supporting lines with nonzero height differences for both opposite pairs.
* A square fan about a point $o$. The four supporting lines pass through $o$ at successive $45^\circ$ increments, in some order. The opposite pairs are on perpendicular lines and the circle through the square contains $o$.
* A mirror family, by which we mean that two opposite slots lie on a common supporting line, called the axis. The other two positions are reflections in that line. Include the case of two perpendicular axes.

Indeed on any positive-dimensional set with varying angle, generic angle fibers of a two-dimensional stratum have dimension at least one. Apply the fixed direction calculation above. Alternatively, for nonparallel assignments the midpoint equations impose two independent linear conditions on the four edge parameters, leaving an affine plane. The orthogonality condition is either identically zero there or gives dimension at most one. When the angle is constant the midpoint loci for the two pairs are each contained in a line. Unless both slots of some pair are on their common diagonal line, each signed half-length is uniquely determined by the center, giving dimension at most one. The all-parallel case follows directly by taking perpendicular coordinates to the lines. We include in the listed sets all placements satisfying that description up to edges' ends. For the axis condition we may use any full line in the finite support list.

Apart from a finite list of positive placements the parallel and fan assignments do not intersect one another. Two different assignments with two or more slot lines changing prescribe two positions. In the fan case a square is fixed by two labelled positions. For two parallel assignments with different directions all positions are fixed. With the same direction any changed slot gives disjoint lines. Three unchanged lines determine the fourth in either type. Nor can the parallel assignments meet a mirror axis except in a finite set. The axis fixes the angle and cuts the line of centers transversely, since neither diagonal can be parallel to the four lines. A fan meeting a specified mirror axis also gives only finitely many placements unless a vertex is $o$ and its opposite is on the axis through $o$. In fact at the specified angle the fan centers run along one line through $o$ and coincidence with the axis gives the assertion by $|m-o|=h=k$.

At an exceptional fan and mirror overlap, orient coordinates along the axis with the center on the positive side from $o$. In these coordinates the square has one vertex at $o$, its opposite at $o+(2r,0)$, and the other pair at $o+(r,\pm r)$ for $r>0$.

All the assertions about assignments can equally be made in bounded parts of the lifted graph. Positions are taken through $\pi$. A track lying on a fixed line has a unique lift from a given point whenever that lift exists. Its image is contained in a straight interval, with no branch along that line. A straight traversal has length at most $\operatorname{diam}G$.

<a id="s-x-05" name="s-x-05"></a>

### 5. Selecting the section and describing the mirror pieces

Choose $b$ generically, then take $|\lambda|$ small and generic, or use parameters from a sufficiently small open neighborhood of such a choice. On the one-dimensional remainder (1) has only finitely many positive roots. This follows by semialgebraicity and the nonzero derivative in the $\lambda$ parameters, since $\rho>0$. Avoid the finite intersections of Section 4 and take $\lambda_1\cos 2\theta+\lambda_2\sin 2\theta$ nonzero at every edge and perpendicular direction. These choices cost no open parameter set. Here and below one can take a bounded open interval of choices of $b$ with closure avoiding finitely many exceptional values and then a single sufficiently small bound on $|\lambda|$ there.

To see the further genericity and the geometry, fix a mirror with $A,P$ on its axis. Take coordinates based at $V$ along $e,n$, so $m=(x,c)$ and $c$ is fixed. The roles may be shifted cyclically for a mirror on $B,C$. The equation reads
$$
       x^2-c^2+2bcx + d\,\rho(h,k)=0,\qquad
       d=\lambda_1\cos2\theta+\lambda_2\sin2\theta\ne0.           \tag{2}
$$
For $c\ne0$ choose $b$ so neither of the two simple limiting roots for $x$ equals the abscissa of any graph vertex, intersection of two nonparallel support lines, or vertical support line. This is a finite exclusion since $x=0$ is not a limiting root. For $|\lambda|$ small the same avoidance holds in the small disjoint root neighborhoods. When $c=0$, (2) forces $x$ close to but different from zero. Shrinking $|\lambda|$ again avoids the other finitely many forbidden coordinates. In all cases a connected positive mirror piece has its $x$ in a single one of these intervals, choosing a sign when $c=0$. Its two reflected slots $B,C$ stay in fixed open, nonvertical edges. In particular $k$ is affine in $x$ there. There is no crossing of two different mirror-axis families. The slots $A,P$ stay in their respective lifted straight intervals, with their positions along the fixed axis.

These observations show that a connected mirror piece can meet a fan only at **one square**. At any such meeting, by Section 4 and the finite exclusions, the reflected slots are on the two lines of slopes $1,-1$ through a point $o=(x_o,c)$, which they determine uniquely. Hence $k=|x-x_o|$ throughout the piece, and the square condition is
$$
              x^2-c^2+2bcx+(d/2)(x-x_o)^2=0 .
$$
When $c\ne0$ this has at most one root near the chosen simple root for small $|\lambda|$. When $c=0$ it has at most one root of each sign, since $d<0$ is necessary and the constant term is negative unless $x_o=0$, which gives no nonzero root. The square positions are unique, including their lifts on these four straight intervals. The incident fan is unique by the finite exclusions. The slot reaching $o$ in this square is called the center slot of the attachment. If it is $A$, the varying slot $A$ of a nonconstant mirror piece supplies a germ at $o$ along the radial line of $P$. Indeed if $A$ were fixed at $o$, the whole piece would consist of squares, just excluded. This also applies to any choice of center slot.

Consequently a positive component of (1) is an isolated point, belongs to one parallel assignment, belongs to one mirror piece, or consists of a connected part of a single fan together with mirror pieces attached individually at single squares. Here and in the sequel one works in ordered positions before taking the cyclic quotient. To justify the assertion for a possibly infinite lift, start in a bounded part. The equations are semialgebraic on any finite union of edge products, hence locally path connected with finitely many pieces there. A path has compact image. Finite residual points cannot bridge disjoint positive closed assignments. The mirror description precludes passage from one fan to a different fan or from one fan component to another through a mirror. Throughout a connected part of one fan each slot is on a fixed lifted straight interval. Any excursion into an attached mirror returning to the fan must return at its attaching square. Thus every reachable slot lies at distance at most $3\operatorname{diam}G$ from its starting position by traveling first in a mirror if needed, then in the fan, then in a final mirror. This bounds the whole lifted component in a common compact part when it starts on $Q$. Local finiteness and finite semialgebraic decomposition now suffice for the assertions, including finiteness of the relevant pieces.

<a id="s-x-06" name="s-x-06"></a>

### 6. No escape to zero from a cyclic placement

Fix a cyclic solution on $Q$. The isolated and parallel cases are immediate, since in the parallel case the two nonzero opposite height differences bound both diagonals below. If the component is a single mirror piece, each slot runs on a fixed line. A pair that coalesces would give two straight segments from the two initial opposite contacts to their common limiting position. For $A,P$ on the axis these segments may point in the same direction, but as soon as their images overlap one can use the closest common position between the initial contacts. For $B,C$, use that the limiting abscissa of a putative coincidence is within $o(1)$ of the initial abscissa as $|\lambda|\to0$. More directly $k$ varies by $o(1)$ on the entire piece since it is affine on the finitely many possible edges with uniformly bounded slopes there. It is bounded below at the initial cyclic solution by compactness on $Q$. Thus only $A,P$ could coalesce and the length test in Section 2 rules this out, using $2h<2L$.

Now take a component containing a fan. It cannot run down to zero in the fan itself. The four slots would approach $o$ on its four radial lines, giving a forbidden star by Section 1. Indeed slots equal to $o$ occur at finitely many exceptional angles, and at each such angle (1) permits only finitely many positive scales since the coefficient of $r^2$ in (1) has magnitude at least $1-|\lambda|/2$ when the frame is on the radial axes. So a shrinking sequence may be taken off those angles.

An attached mirror can degenerate only by the collapse of its on-axis pair. To justify this for a piece attached at a square, its other half-length is $k=|x-x_o|$. If $k\to0$, (2) would give $x_o$ as one of the limiting roots at that axis. For $c\ne0$ this was excluded since $o$ is an intersection of support lines. For $c=0$ we would need $x_o=0$, impossible for an attached piece by the square condition. Thus $k$ stays positive.

Suppose first the cyclic solution is a square on the fan. Let $A$ be the center slot of a mirror where $h\to0$, using a cyclic relabelling. There are straight lifted traces from $A_0$ to $o$ and from $P_0$ to the opposite contact of the attaching square along their respective radial lines. In the mirror the axis is the radial line of $P$, and the two traces from $o$ and the opposite contact overlap in projection at their limiting coincidence. Hence there is a projected common point of the $A$ and $P$ traces reachable with total length at most
$$
                         |A_0-o|+|P_0-o|.
$$
For precision, the projected $P$ trace on its line is an interval containing $P_0$ and the mirror coincidence. The added axis segment from $o$ reaches that coincidence. Take a common point between $o$ and $P_0$, possibly one endpoint, and use just the required subsegments. The displayed bound is strictly less than $2L_0$ unless $o=B_0$ or $C_0$, since $o$ lies on the circumcircle of the square with diameter $A_0P_0$.

The equality case deserves separate care and is treated below. In the strict case Section 2 gives the contradiction.

Suppose next that the initial cyclic solution is in a nontrivial mirror attached to the fan, with center slot $A$ and axis the radial line of $P$. The initial positions $A_0,P_0$ are both on that axis. In the notation of Section 5,
$$
         |A_0-o|+|P_0-o|=2\max(h_0,k_0)<2L_0.
$$
If the degenerating mirror has the same center slot $A$, the same overlap argument applies, taking $A_0$ first to $o$. The $P$ track continues on its straight line during all three stages. If the degenerating center slot is $P$, then the $A$ and $P$ tracks from their initial positions both reach $o$ on the initial axis. This also contradicts Section 2. If the degenerating center slot is $B$ or $C$, its line and that of $A$ have germs at $o$ because both of these slots move between zero and nonzero positions along the fan. Each of the two nonconstant attached mirrors contributes the additional germ on the respective opposite slot line by Section 5. We obtain all four radial lines, impossible.

It remains to justify the equality case for a cyclic fan square with $o=B_0$ or $C_0$. Take $o=B_0$ for example. The projected traces contain both segments $[A_0,o]$ and $[P_0,o]$ by the same overlap argument, irrespective of the lifts. These are the perpendicular sides of the initial square at $o$. The $B$ slot also leaves $o$ along its radial line, since it is nonzero at the $A$ attachment. Its line is perpendicular to the radial line of $C$, hence perpendicular to the internal bisector of the two initial sides. Either ray on this line gives three rays with gaps $45^\circ$ and $90^\circ$ after choosing the correct order, forbidden by Section 1. The case $o=C_0$ is the same with the two neighbors interchanged. This completes the exclusion of all degenerations.

<a id="s-x-07" name="s-x-07"></a>

### 7. Transfer

The finitely many lifted components meeting cyclic solutions on $Q$ lie in a bounded part of $X^4$, are compact, and are disjoint from degeneracy by Sections 5 and 6. Choose a relatively compact isolating open neighborhood of their union in $X^4$, invariant under cyclic shift, such that every solution on its closure in $H^4$ has area bounded below and stays away from $V$ in all four plane positions. This follows by compactness, local finite semialgebraicity and (1). There is no positive root on its boundary in $H^4$, and by shrinking it no degenerate rhombus even without (1) occurs in the closure.

Use the degree of Section 3 on the open set of positively cyclic actual parameters with lifted positions in this neighborhood. First take the retraction of $g_i$ to $Q$. It can be homotoped in $Q$ to the positive parametrization, since its degree is one. Parameter order cannot change at a positive-area zero during this homotopy, and there are no boundary zeros by construction. Thus the degree is odd. Next restore the trees along $g_i$, using the lifted positions at each stage. All lifts stay in $H_i$. On the compact neighborhood the convergence of $H_i$ to $H$ excludes boundary zeros for large $i$. Finally keep the lifted positions fixed for defining the neighborhood while homotoping the plane positions by the uniformly short straight homotopy to the actual selected path closed across the missing interval. This preserves the degree by the same compactness argument. The mod-two homotopy can use a moving open condition in parameter-time space, using the compactness and boundary exclusions just proved.

The resulting positive rhombus has area bounded below independently of $i$, and none of its slots can lie on the artificial closing interval since the positions there tend to $V$. It is therefore a true rhombus on the original walk, a contradiction.

<a id="s-x-08" name="s-x-08"></a>

### 8. Scope

The contradiction argument gives a positive lower bound for each fixed network and winding test. No lower bound uniform in the number of edges or their geometry follows by this argument. In particular polygonal approximation of an arbitrary compact set at a single scale does not prove the unrestricted conjecture.

[Edition contents](#edition-contents) · [Next chapter](#ch-y)

---

<a id="ch-y" name="ch-y"></a>

## Y. Three additional tests

<details>
<summary>Sections in chapter Y</summary>

- [1. Two selected vertices on marked rhombi](#s-y-01)
- [2. A small-fiber map to the circle](#s-y-02)
- [3. Local rigidity of a smooth two-parameter family](#s-y-03)

</details>

<a id="s-y-01" name="s-y-01"></a>

### 1. Two selected vertices on marked rhombi

The openings in this test are components of the complement of a *contact set*. They need not be the mouth intervals cut off by crosscuts in [Chapter T](#ch-t). We use the letters $P,Y,X,C$ in positive geometric order in this section.

Let $\Gamma=\partial\Omega$ be a smooth regular positive Jordan curve. Let $E\subset\Omega$ be connected, contain $O$, and have clearance at least $\rho>0$ from $\Gamma$. Put
$$
 T=\{W\in\Gamma: |W-Z|=\rho \text{ for some } Z\in E\}.
$$
We may take $E$ closed by taking its closure. In the bounded domain it is then compact and $T$ is closed. Call the components of $\Gamma\setminus T$ openings. When $T$ is empty there is just one label.

Use $P=m-he$, $X=m+he$, $C=m+qJe$, $Y=m-qJe$ for a unit vector $e$ and positive quarter turn $J$. The positive order is $P,Y,X,C$. Let $K_{AB}$ be the winding of the positive arc from $A$ to $B$ closed by the chord from $B$ to $A$, using the interior value at a boundary point away from the chord. Suppose $O$ is off both diagonals.

For marked rhombi the two evaluations $K_{PX}(C),K_{PX}(Y)$ are $0,1$, respectively. The corresponding evaluations $K_{CY}(P),K_{CY}(X)$ are $1,0$. Indeed split the arc at the intermediate vertex and add the oriented triangle, or compute the opposite evaluation first and use $K_{AB}+K_{BA}=1$ inside the disk bounded by $\Gamma$. The side indices at the two remaining vertices vanish by marking. Thus exactly one end $V$ of $CY$ has $K_{PX}(O)-K_{PX}(V)$ odd. Exactly one end $U$ of $PX$ has $K_{CY}(O)-K_{CY}(U)$ odd. Reversing a diagonal does not affect selection.

If $h<\rho$, then $V\notin T$. In fact $[P,X]$ misses $E$ since every point of that chord is within $h$ of an endpoint. Hence $K_{PX}$ is constant on $E$. If $C$ touches a disk at $Z\in E$, then $|C-Z|\le |Y-Z|$, placing $Z$ on the closed $C$ side of the line $PX$. The segment $CZ$ avoids the chord and is interior apart from $C$. Therefore $K_{PX}(C)=K_{PX}(Z)=K_{PX}(O)$. The same argument applies at $Y$. Interchanging diagonals proves that $q<\rho$ implies $U\notin T$. For the single disk $E=\{O\}$ the argument needs only that $O$ miss the relevant chord, with no length hypothesis.

#### Matched parity at intermediate lengths

Suppose the maximum rhombus area $A$ is strictly less than $2\rho^2$. Work with generic smooth data as in [Chapter D](#ch-d). Choose the first diagonal to have $h\ge q$. On the part of the resulting marked family with $h<\rho$, define the locally constant data
$$
 (I,J',\sigma)=
 \big(\operatorname{opening}(U),\operatorname{opening}(V),
 \operatorname{sign}\det(U-m,V-m)\big).
$$
Here $J'$ is an opening, distinct in notation from the rotation $J$. It can equal $I$.

For any regular $s$ with $\sqrt{A/2}<s<\rho$, take the portion $q\le h\le s$ of the marked one-manifold, counting geometric placements with a designated first diagonal. Quotient out simultaneous reversal of the two axes. At squares retain both designations. This is the family cut at the transverse square section, with two ends per geometric square. Its other boundary is $h=s$. Compactness uses the cyclic order. If just one diagonal collapses, its endpoints coalesce in boundary parameter, trapping at least one of the other vertices between them on a shrinking arc. That forces total collapse. Total collapse contradicts two perpendicular secants approaching a single regular tangent. Marking is locally constant for distinct true rhombi.

Each square gives one positive end and one negative end. The latter exchanges the labels of the former. By odd marked-square parity there is a fixed pair $(I,J')$ with an odd number of positive square ends. Each label class is open and closed in the cut family, so boundary parity gives an odd number of positive ends at $h=s$ with that same pair. The class $(J',I,-)$ also has odd count at $h=s$. The choice of pair depends only on square ends and works simultaneously at every such regular $s$. The short half-diagonal there satisfies $q\le A/(2s)$.

For fixed $s$, at least one arc in each of the two classes joins a square end to the length section. This follows by pairing the boundary points of the compact one-manifold. No pairing of the two arcs through a particular common square has been proved. Nor does the count preserve labels for a limit that hits $T$ at $h=\rho$.

The two long, thin placements can therefore be distinct. One opening can carry both selected vertices. A comparison with the two-interval argument in [U §2](#s-u-02) would need additional separation and access hypotheses. Generic approximation may change the set $T$ itself.

<a id="s-y-02" name="s-y-02"></a>

### 2. A small-fiber map to the circle

Let $K$ be a compact plane set, $O\notin K$, and $r=\operatorname{dist}(O,K)>0$. Suppose there is a continuous map $\lambda:K\to S^1$ with every fiber of diameter strictly less than $r$. If closed walks $z_i$ with odd winding about $O$ stay at distances $o(1)$ from $K$, the suprema of the areas of rhombi on those walks have strictly positive lower limit. One can choose the rhombi with one diagonal passing through $O$. The bound depends on $K,\lambda,O$.

In particular collapse cannot occur on any compact circle-like limit, including non-locally-connected ones. Here circle-like means that for every positive $\epsilon$ there is a continuous map to a circle with fiber diameters below $\epsilon$. A sufficiently fine circular chain cover also suffices, by its partition-of-unity map to the circular nerve. Only one map at the stated scale is needed.

#### Margins and odd degree

The maximum fiber diameter is achieved by compactness of the closed equal-image relation. Extend $\lambda$ to a neighborhood of $K$, for example by extending both Euclidean coordinates and normalizing near $K$. Choose a compact neighborhood $N$ of $K$ and numbers $d<r_0$ so that $\operatorname{dist}(O,N)\ge r_0>0$ and all fibers on $N$ have diameter less than $d$. This follows by compactness from the strict gap on $K$. Shrink angular scales if necessary to have
$$
  \operatorname{dist}_{S^1}(\lambda X,\lambda Y)<\eta
               \quad\Longrightarrow\quad |X-Y|<d
               \qquad (X,Y\in N)
$$
for one $\eta>0$, with circle distances in turns.

On every such walk $z$ in $N$, the map $\lambda z$ has odd degree. Indeed, on a finite cover of $\lambda(N)$ by short open arcs of diameter less than $\eta$, choose for each arc a representative position over that arc. A continuous partition of unity gives a convex combination $q$ of the representatives depending on the circle parameter alone. Then $|q(\lambda X)-X|<d$ for $X\in N$. In particular $q$ avoids $O$ on $\lambda(N)$. The winding of $q\lambda z$ is that of $z$ by the short straight homotopy. If $\lambda z$ were not surjective this winding would be zero, as the image lies in a contractible proper closed arc. Therefore $q$ is defined on the full circle and the winding is the product of its winding with $\deg(\lambda z)$, proving the assertion.

#### An exchanging family of chords

Write $a(s)=(z(s)-O)/|z(s)-O|$. The space
$$
            E=\{(s,t)\in(S^1)^2:a(t)=-a(s)\}
$$
has a nonempty compact connected subset invariant under $(s,t)\leftrightarrow(t,s)$. For a smooth generic approximation of $a$ it is a compact one-manifold. Regularity follows by independent perturbation at the two different parameters, or by taking a Morse circle map with no antipodal critical values. The degree modulo two of projection onto $s$ is odd by counting the fiber over a regular value. On each component both coordinate projections have the same degree in absolute value since their compositions with $a$ differ by a rotation and $a$ has nonzero degree. Exchanged pairs of components thus contribute evenly, so one component is invariant. A Hausdorff limit of such components for uniform generic approximations proves the continuous case.

Call the corresponding positions $A=z(s),P=z(t)$. They are on opposite rays through $O$. Write
$$
 m=(A+P)/2,\qquad h=|A-P|/2\ge r_0,\qquad e=(P-A)/(2h),\qquad n=Je.
$$
The perpendicular bisector is $L=m+\mathbb R n$. The labels $\lambda A,\lambda P$ differ. Let $I$ be the open positive arc from $\lambda A$ to $\lambda P$, with $J'$ the complementary open arc. These are arcs of the label circle, not necessarily arcs traced monotonically on the walk.

#### Odd crossings on both label arcs

Test $B=z(b)$ on $L$ with $\lambda B\in I$. Its degree modulo two is odd. In detail use the scalar equation $(z(b)-m)\cdot e=0$ on the indicated open subset of the parameter circle. There are no zeros at the two end labels, since the whole fiber of $\lambda A$ lies strictly on the $A$ side and the whole fiber of $\lambda P$ strictly on the $P$ side, by $h\ge r_0>d$. Homotope this equation to a function of the label alone, negative at $\lambda A$, positive at $\lambda P$, with exactly one simple zero in $I$ and one in $J'$. Boundary signs are preserved, so the first count is $\deg(\lambda z)$ modulo two. The test for $C=z(c)$ with $\lambda C\in J'$ is also odd.

At any such pair of line contacts, the two labels have circle distance at least $2\eta$. Each is at least $\eta$ from both end labels since its position on $L$ is at distance at least $h$ from both $A,P$. They lie on different arcs. Thus $|B-C|\ge\gamma$ for a fixed $\gamma>0$ by uniform continuity of $\lambda$ on $N$.

#### Reversal

The product of the two line tests has odd degree. Write $u=(B-m)\cdot n$ and $v=(C-m)\cdot n$. If $u+v=0$ at a zero, there is a genuine rhombus with diagonals $AP,BC$ and area at least $r_0\gamma$. Otherwise the degree modulo two on the additional open region $u+v<0$ defines a binary function $f(s,t)$. If there is no such rhombus anywhere on the walk, this function is locally constant on $E$ by the strict boundary margins and compactness. Equivalently take a small isolating neighborhood at each fixed pair of parameters, using the strict signs at the end labels and at the two sides of the sum test.

Reversal of $(s,t)$ exchanges the two label arcs, exchanges the two line parameters and negates $n$. Therefore
$$
                         f(s,t)+f(t,s)=1\pmod 2.
$$
This contradicts constancy on the exchanging connected family constructed above. The area bound follows.

<a id="s-y-03" name="s-y-03"></a>

### 3. Local rigidity of a smooth two-parameter family

In [X §4](#s-x-04) the constraints on a straight network left only a short list of families in which all four positions could move. Here is the corresponding calculation when the center moves over an open disk and each contact moves on a smooth curve. No parameter order is required.

**Theorem.** Let $m$ run over an open plane disk. Suppose $h,k>0$ and a lifted angle $\theta$ are smooth functions of $m$. With $e=(\cos\theta,\sin\theta)$, $n=Je$ and $J$ the positive quarter turn, suppose each map
$$
 A=m+he,\quad P=m-he,\quad B=m+kn,\quad C=m-kn
$$
has rank at most one. Then there is a fixed translation and rotation of the plane after which, for some real $p,q$,
$$
 2xy=q\quad\text{on both }A,P,\qquad
 x^2-y^2=p\quad\text{on both }B,C.                      \tag{1}
$$
These are two rectangular hyperbolas with common center, with asymptotes rotated by $45^\circ$ between them. A zero constant allows a pair of perpendicular lines.

This includes a smooth family of two independent boundary points $A,P$ for which one can choose $B,C$ smoothly on prescribed boundary arcs, provided the $A,P$ tangents are nonparallel. The inverse function theorem makes $m$ a local coordinate. The parallel case needs separate treatment.

#### Proof

Write $x_1=h^2,\ x_2=k^2$. Taking the two determinants for $m\pm he$ shows that $D(he)$ has trace zero and determinant $-1$. In particular
$$
 d x_1\wedge d\theta=-2\,d m_1\wedge d m_2.
$$
The same formula holds with $x_2$. Locally $x_1-x_2=F(\theta)$ and $(\rho,\theta)$, with $\rho=(x_1+x_2)/2$, are coordinates. The determinant of $(m_\rho,m_\theta)$ equals $-1/2$. In this proof all derivatives indexed by $\theta$ hold $\rho$ fixed except where explicitly indicated.

Put $T=m_\rho$ and let $R=-J$. The rank equations give
$$
 m_\theta=RQT,\qquad T^tQT=1/2,\qquad Q=2\rho I+S(\theta).
 \tag{2}
$$
Here $S$ in the moving frame $(e,n)$ has entries
$$
 S_{\rm mov}=\begin{pmatrix}F&-F'/2\\-F'/2&-F\end{pmatrix}.
$$
Indeed write $T=(a,b)$ and $m_\theta=(c,d)$ in this frame. The mixed determinant terms for the two signs of $he$ give $d=-2x_1a+(F'/2)b$, and those for $kn$ give $c=2x_2b-(F'/2)a$. Taking the determinant with $T$ gives the quadratic relation. No definiteness assumption is used.

Put $T=L t$, $t=(\cos\psi,\sin\psi)$ with $L>0$, and $u=Jt$. Define
$$
 \alpha=t^t S t,\quad \beta=u^t S t,\quad
 w=2\rho+\alpha,\quad \Delta=4\rho^2-F^2-(F')^2/4 .
$$
Thus $L^2w=1/2$ and $m_\theta=L(\beta t-wu)$. Since $S$ is traceless symmetric and independent of $\rho$, we have
$$
 w_\rho=2+2\beta\psi_\rho,\qquad
 \beta_\rho=-2\alpha\psi_\rho,\qquad
 L_\rho/L=-(1+\beta\psi_\rho)/w .
$$
Differentiate $m_\theta$ in $\rho$ and compare components with $(Lt)_\theta$. The $u$ component gives
$$
 \psi_\theta= -w L_\rho/L-w_\rho+\beta\psi_\rho=-1.
$$
Consequently $\psi=\chi(\rho)-\theta$. For the $t$ component one gets
$$
 L_\theta/L =-\beta/w+(\Delta/w)\chi',
 \qquad \Delta\chi'=2\beta-\tfrac12 t^t S' t .                \tag{3}
$$
The prime on $S$ differentiates the matrix in *fixed* plane coordinates. The second formula follows by differentiating $L^2w=1/2$ and using $\psi_\theta=-1$.

In complex notation $S$ acts as $z\mapsto e^{2i\theta}(F-iF'/2)\bar z$. Hence (3) reads
$$
 (4\rho^2-D)\chi'
  =(3F-F''/4)\sin(4\theta-2\chi)-2F'\cos(4\theta-2\chi)
  =U\cos(2\chi)+V\sin(2\chi),                                \tag{4}
$$
where $D=F^2+(F')^2/4$ and $D,U,V$ depend only on $\theta$.

We claim $\chi'=0$. Otherwise restrict to a rectangle of coordinates where $\chi'\ne0$. Set $z=(\cos(2\chi),\sin(2\chi))/\chi'$. Each angle gives a linear equation $(U,V)\cdot z=4\rho^2-D$. If two of their coefficient vectors are independent, $z=a+b\rho^2$ for two constant vectors $a,b$. But $\det(z,z')^2=4|z|^2$, so comparing the fourth-degree terms forces $b=0$ and then $z=0$, impossible. If all are collinear, none is zero and comparison of the $\rho^2$ coefficients makes all equal, with $D$ constant too. Differentiating $D$ yields $F'(4F+F'')=0$. On any interval with $F'\ne0$ write $F=A\cos(2\theta)+B\sin(2\theta)$. Then $U=4A\sin(6\theta)-4B\cos(6\theta)$ is nonconstant. If $F$ is constant then $U=3F\sin(4\theta)$ forces $F=0$, leaving a zero coefficient vector. This proves the claim.

Rotate the plane so that $\chi=0$. The rotation changes the directions of $t$ and $e$ by the same angle. With $v=4\theta$, equation (4) for $F$ becomes
$$
 F_{vv}+2\cot v\,F_v-\tfrac34 F=0.
$$
Thus $G=F\sin v$ satisfies $G_{vv}+G/4=0$ and
$$
 F=p/\cos(2\theta)+q/\sin(2\theta).
$$
First use an interval avoiding the zeros of $\sin(4\theta)$. A smooth continuation across one of those zeros forces the singular coefficient to vanish, and the other coefficient agrees on the two sides.

Now $\alpha=p/\cos(2\theta)-q/\sin(2\theta)$ and $w_\theta=2\beta$. Put $r=\sqrt{w/2}$. Since $w_\rho=2$, we get $(rt)_\rho=T$ and $(rt)_\theta=L(\beta t-wu)=m_\theta$. Hence
$$
 m=m_0+r(\cos\theta,-\sin\theta),\qquad
 h^2=r^2+q/\sin(2\theta),\qquad k^2=r^2-p/\cos(2\theta).
$$
Subtract $m_0$ and substitute into the four endpoints to obtain (1). The formulas extend by continuity at the exceptional angles. On overlapping coordinate patches $\chi$ is fixed modulo $2\pi$ by the directions of $T$ and $e$ in the original frame. After a single rotation setting it to zero, $m_0$ and the two constants agree on overlaps. This proves the assertion on the disk.

#### Scope and converse

If $r>0$ and the two expressions for the squared lengths are positive on an open range avoiding the exceptional angles, the last formulas produce an actual two-parameter family satisfying (1). Thus the exception is real. When $p=q=0$ these are squares on four lines through one center. There is no assertion that a general sequence with collapsing largest area automatically produces this kind of smooth two-parameter family.

[Edition contents](#edition-contents) · [Next chapter](#ch-z)

---

<a id="ch-z" name="ch-z"></a>

## Z. What remains to be proved

<details>
<summary>Sections in chapter Z</summary>

- [1. Which degrees can be carried together?](#s-z-01)
- [2. What a sequence violating the weak bound would have to do](#s-z-02)
- [3. Concrete gaps for further work](#s-z-03)

</details>

The sharp area question asks whether every admissible boundary satisfies $A(\Gamma)\ge2r^2$. The weak question asks whether
$$
 \inf\{A(\partial\Omega): \Omega\ \text{Jordan},\ B(0,1)\subset\Omega\}>0.
$$
The disk in this expression need not be a largest disk. Similarity gives the same formulation with inradius one. The new proofs do not decide either inequality on the unrestricted class.

<a id="s-z-01" name="s-z-01"></a>

### 1. Which degrees can be carried together?

The degree arguments in these notes use a common compactness principle. Suppose a compact solution set $Z$ lies over a connected compact parameter box $B$ and a mod-two degree of its fibers is odd, invariant under continuation inside the box. Suppose the same continuation applies after restriction to any relatively clopen subset of $Z$, as it does for isolated pieces of the zero set of a continuous system on a fixed compact neighborhood with no boundary zeros. Then a connected component of $Z$ projects onto $B$.

Indeed, otherwise every component misses a fiber. In a compact Hausdorff space the component of a point is the intersection of all its clopen neighborhoods. A compact fiber disjoint from that component can therefore be excluded by one clopen neighborhood. Cover $Z$ by finitely many of the resulting neighborhoods and refine to a disjoint clopen partition. Each part misses a fiber and has zero degree everywhere by continuation. Additivity contradicts the odd total.

This principle retains exactly the labels protected during the continuation. The following distinctions matter when joining two proofs.

| Starting data | What survives | What would still have to be shown |
|---|---|---|
| [D](#ch-d) and [S §1](#s-s-01) | A true cyclic incidence with one diagonal through a specified interior point | A uniform estimate on the other diagonal at some suitable placement |
| [T §§4–5](#s-t-04) | One interval of marked solutions with a selected endpoint in a common hidden component and an odd sweeping loop | A way to remove or control that particular excursion even if it has many returns |
| [U §§1–2](#s-u-01) | The marked count after one short vertex is frozen, with a disjointness test for certain separated openings | The access paths and separation, or another comparison when openings overlap |
| [U §§3–7](#s-u-03) | An unrestricted count with exact intersection labels and a separate parity identity for an actual chamber | A transfer of the designated contribution, including the term at $h=u$ |
| [V §§4–6](#s-v-04) | Several degree maps on one connected component of genuine ordered chords, with an alternating list of genuine partners | Equality of the two axial distances at a scale where the area is still bounded below |
| [W §§1–4](#s-w-01) | Perpendicular chords at prescribed lengths with a signed displacement and an odd total after componentwise changes of orientation | Vanishing displacement without losing length |
| [W §5](#s-w-05) | Equal midpoints with a prescribed radius function and an obtuse ordered angle | Perpendicularity at a large product of half-lengths |

For example, the last two rows do not give an intermediate value argument. They solve different systems. Even a single connected family hitting both coordinate axes can miss their intersection, as [N §1](#s-n-01) illustrates. Likewise the actual counterexample in [O](#ch-o) precludes treating existence of rectangles angle by angle as a general connected-branch theorem.

<a id="s-z-02" name="s-z-02"></a>

### 2. What a sequence violating the weak bound would have to do

Normalize to the unit disk. Call the maxima along a hypothetical sequence $A_i\to0$. The following consequences need not have the same witnesses.

* By [L](#ch-l) the side length stays macroscopic in an appropriate cyclic test. In [R §1](#s-r-01) the resulting bound for diameter bounded turning $K$ tends to zero as $K$ grows. Hence no common finite $K$ can suffice for such a sequence. Curves with a prescribed star center as in P and curves satisfying Q cannot occur arbitrarily late.
* On the incidence family $O\in(A,P)$ we have $h\ge1$ and $q\le A_i/(2h)$. The short diagonal can be extremely small. Requiring a uniform lower bound on $q$ alone would be stronger than requiring a positive product. [I](#ch-i) rules out trying to prove the general bound by requiring the diagonal to pass through a chosen incenter.
* In the smooth generic reduction, [T](#ch-t) produces a single interval of interior harmonic measure tending to zero that has width at least $2/3-o(1)$ in every direction. Its reflected positions come close to a loop winding oddly about the disk. If images are uniformly bounded, the Hausdorff limit of this loop separates the disk component from infinity. The harmonic assertion pertains to the approximations on which the interval was selected. The positional assertion is stable under uniformly small perturbations.
* A fixed Jordan loop cannot be the Hausdorff limit by [S](#ch-s), even if parametrizations backtrack without a common modulus of continuity. A fixed finite straight network cannot be the limit by [X](#ch-x). A limiting set carrying the small-fiber map in [Y §2](#s-y-02) is also excluded with the indicated winding.

Fixing the inradius does not control the outer diameter. Even under a diameter bound, Hausdorff compactness alone gives neither a finite graph nor uniform convergence of parametrizations. Also, lower bounds that depend on each individual network can tend to zero as one varies its geometry. Polygonal approximation would prove the unrestricted conjecture only with a constant uniform over all the approximants.

<a id="s-z-03" name="s-z-03"></a>

### 3. Concrete gaps for further work

**Removing an excursion.** One possible route starts with $\nu(I)=1$ for the marked class in [T §2](#s-t-02). The first task is to identify a removable interval carrying odd total when the selected component sits inside a larger mouth interval. The parity of the larger interval is a sum over components. If it is odd, a second task is to account for every vertex that can meet the auxiliary closure. The unrestricted formula (U5) has a term with the moving point still in the open chamber. At that term the moving point is in the interior, where the area bound for four true vertices gives no exclusion. Proving that one of these terms vanishes would still require checking which marked or unrestricted count it controls.

**Ordering pairs.** A continuous ordering on a set of pairs rules out a path in that set joining a pair to its transpose. For the general bisector scan the empty word is the unresolved region. The disk-based closing path in V makes two retained letters odd on a restricted open set. Extending the degree outside that set would require controlling its additional boundary faces. Chapter W shows why a common replacement of the orientation on each full short-pair component does not simply cancel the transition.

**Controlling the scale.** Passing from a positive lower bound under one geometric restriction to an absolute lower bound requires an estimate that survives the loss of that restriction. Examples include removing the monotonicity assumption on the retained arcs in Q, handling limits with unrestricted intersections of the hidden and retained traces in T, and allowing diameter to diverge in a compactness argument. Domains with connected sections on concentric circles about a fixed point form a separate direction of investigation. No conclusion for that general condition is used here. The assumption differs from connected sections on rays from the point.

**Sharpness.** In side coordinates it would suffice to have one connected family of four true contacts of parallelograms in area at least two on which the signed difference of neighboring side lengths takes both signs. In diagonal coordinates one can instead obtain the sharp inequality directly at one true rhombus with $hq\ge1$. These are sufficient conditions. An absolute positive bound below the sharp threshold would leave the value of the best constant open.

[Edition contents](#edition-contents) · [Original contents](#contents)
