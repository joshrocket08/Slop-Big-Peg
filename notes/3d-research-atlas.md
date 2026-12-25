# 3D Big Peg: research atlas

**December 2026 • investigation record and mathematical synthesis**

This atlas records the three-dimensional investigation, from TL1-inspired searches through the cylindrical counterexample and paraboloidal-shell zero-infimum argument. It separates historical reports, numerical evidence, analytical deductions, and the final proof. The companion manuscript `02_Proof/Paraboloidal_Shell_Proof.pdf` is the standalone proof; it does not depend on the experimental results here. All ratios in this atlas use **edge length**, not circumradius, unless stated otherwise.

## 0. Result, definitions, and how to use the archive

For a compact solid $P\subset\mathbb R^3$ whose boundary is an embedded sphere, let $r(P)$ be its inradius. A regular octahedron is specified by a center $c$, an orthonormal frame $U=(u_1,u_2,u_3)$ and circumradius $R>0$. Its vertices are $c\pm Ru_i$, and its edge length is $\sqrt2 R$. Define

$$M_\partial(P)=\sup\{\sqrt2R:c\pm Ru_i\in\partial P\},\qquad M_{\rm vert}(P)=\sup\{\sqrt2R:c\pm Ru_i\in P\}.$$

Only the six vertices need belong to the indicated set. In particular the filled convex hull need not be contained in the solid. Use supremum zero if the set of nondegenerate configurations is empty. Write $\eta_3=M_\partial/r$ and $\beta_3=\inf_P\eta_3$, with the infimum over embedded polyhedral spheres.

**Final working result.** The paraboloidal shell argument gives $\beta_3=0$: for every positive target ratio there exists an embedded polyhedral sphere achieving a strictly smaller ratio. It also gives smooth examples. This is an analytical existence result, not an outcome of numerical optimization. Independent proof review and literature priority remain open tasks. The manuscript supplies an additional direct PL approximation proof using a square parameter domain, avoiding dependence on qualitative inscription theorems.

**Research trajectory.** The initial target was below $\sqrt2$, then below $1$, then below every positive constant. Two stronger positive conjectures were introduced and disproved. Ultimately the successful approach was not to prevent large contained octahedra but to make the six boundary equations inconsistent throughout the thick portion of a curved shell.

**Archive map.** `02_Proof/` contains PDF and LaTeX source. `03_Examples/` contains parameterized shell examples, historical meshes and generators. `04_Numerical_Archive/` preserves the mounted Search I and II archives and the later heterogeneous scripts, inputs, and outputs. The source archives are included as they were found; cache files were omitted. `README.md` explains reproduction. Historical descriptions not backed by a saved file are identified below. No earlier result is required to validate the final proof.

### Evidence vocabulary

- **Rigorous**: a mathematical deduction with its hypotheses and proof, or an exact-arithmetic check conditional on a specified theorem. A rational calculation does not independently prove the topological theorem it invokes.
- **Numerical witness**: approximately regular boundary contacts found by optimization. A large residual-free solution is evidence of an inscription, not a formally isolated exact solution. Early-stopping searches provide no information about the maximum beyond the attained scale.
- **Upper bound**: controls every possible inscription, not just sampled ones. A containment upper bound also controls octahedra with interior vertices.
- **Historical report**: a claim from the conversation, not re-established by this archive. Some early E-family files and the full geometry of the hexagonal cap were not available in the mounted directory. Their details are preserved as motivation, not certified outputs.

## 1. Initial obstacles and the failure of direct planar lifts

The initial strategy sought a 3D counterpart of the planar TL1 construction: thin gaps, coordinated chamber boundaries, asymmetrical ports and constrained local contacts. TL1 was particularly adapted to the cyclic order and affine geometry of planar square inscriptions. It did not transfer readily.

The generic labelled configuration space of a regular crosspolytope in dimension $n$ has $n+n(n-1)/2+1$ parameters (translation, rotation and scale). Requiring $2n$ boundary contacts leaves an expected dimension $(n-1)(n-2)/2$. For squares this is zero, for octahedra one, and for four-dimensional crosspolytopes three. This is a generic dimension count, not a universal smoothness or existence assertion. At fixed scale in 3D there are six unknown translation/rotation coordinates and six constraints, so transverse fixed-scale solutions can persist under perturbations. In 2D the analogous fixed-scale problem is overdetermined generically.

For a planar square a fixed right-angle rotation converts support-line incidences into linear equations. For a 3D octahedron one can instead use $c\pm v_i$ with twelve scalar coordinates, six linear facet support equations, and five quadratic regularity equations (three orthogonality relations and two equal-length relations). Facet membership inequalities and nonconvex external exposure must also be checked. The direct exact enumeration problem becomes substantially harder.

The ordinary cube already supports large fixed-scale transverse inscriptions. A useful example rotation is $U=\frac17\begin{pmatrix}6&-2&3\\3&6&-2\\-2&3&6\end{pmatrix}$ in the unit-inradius cube, with circumradius $7/6$ and all six vertices in facet interiors. Thus simply perturbing cubical chambers or lifting a planar near-counterexample is not expected to remove all large inscriptions. Prisms also allow a planar rhombus to lift into an octahedron by assigning heights to two opposite vertex pairs. The archived prism witness scripts explore this issue.

The earlier planar C03-S sharpness certificate, included inside Search I, concerns a repaired planar normalization with limiting ratio $\sqrt2$, not the original planar sub-$\sqrt2$ example. The planar research archive was not duplicated wholesale here.

## 2. Screening mathematics before the breakthrough

### 2.1 Incenter and annular escape

Normalize an inball to $B(0,1)$. For any octahedron all of whose vertices lie outside its open interior, some vertex satisfies

$$1\le d^2+R^2-2dR/\sqrt3,$$

where $d=|c|$. This uses $\max_i|c\cdot u_i|\ge d/\sqrt3$. If $d\le R$ then the right side is at most $R^2$, so $R\ge1$. Equality $R=1$ in this region implies $c=0$.

The earlier investigation used a relative equivariant Euler-class argument for the six contact equations on the region $|c|\le R$, with cyclic permutation of the three axes. Starting with the ball, a nonzero relative class was intended to persist unless it escaped across $|c|=R$. This is the basis of the annular filter: if a ball-to-solid contact homotopy stays within the solid and outside the open inball, then an escape configuration must have six vertices in $P\setminus B^\circ$. The contact map on a ball splits into three translation differences, the mean scale equation, and a two-dimensional cyclic permutation representation; the last contributes a mod-3 Euler class on $SO(3)/\mathbb Z_3$. A fully independent topological audit of this historical argument is not supplied here; the final proof bypasses it entirely.

The escape geometry itself is elementary. For $|c|=R$, let $x_i=|c\cdot u_i|/R$ so $\sum x_i^2=1$. The nearest vertex gives $R^2\ge1/[2(1-\max x_i)]$. The farthest has squared radius $2R^2(1+\max x_i)\ge2+\sqrt3$. Thus the historical annular threshold is $\sqrt{2+\sqrt3}\approx1.93185$. A body lying strictly inside this radius about its unit incenter cannot accommodate escape. The outward three vertices, one from each pair, have radii at least $\sqrt{(3+\sqrt3)/2}\approx1.53819$, and form an equilateral triangle with mutual angular separations between 45 and 60 degrees. This motivates a compatibility graph: distant mesh cells are joined only if these angle/distance conditions cannot be excluded; no triangle implies no escape. A pass does not prove existence of an escape configuration.

For a certified exact inball, necessary escape tests can be applied directly about its center. If the known ball is only a lower bound on the true inradius, rejecting a potential counterexample requires controlling every possible incenter. Center boxes, rational support-plane inequalities and spatial subdivision were introduced for this reason. Finding an inward vertex inside the *final* solid alone is not sufficient to block a signed-function homotopy; the fixed inball or a suitably justified deformation is needed.

### 2.2 Symmetry, width and confinement

The search also used central symmetry about the incenter and selected rotational symmetry filters. For centrally symmetric star-shaped bodies, an orthonormal equal-radial-function argument produces a centered regular octahedron; the cyclic mod-3 obstruction was invoked for more general symmetry arguments. Do not extend a filter to arbitrary non-star-shaped or non-fixed-incenter bodies without its specific proof. Earlier discussions considered tetrahedral, octahedral and icosahedral rotational groups and several 3-fold and dihedral groups. Single mirror, twofold and fourfold symmetry alone were left unresolved.

If a body lies in a slab of width $w$ in one direction, any contained octahedron has $R\le\sqrt3 w/2$ and edge length at most $\sqrt{3/2}w$. If its horizontal projection lies in a disk of radius $R_c$, averaging squared projected vertex radii gives $2R^2/3\le R_c^2$, hence edge length at most $\sqrt3R_c$. A circumscribed regular $p$-gonal prism with inradius one has $R_c=\sec(\pi/p)$; this gives many rigorous sub-2 bounds but cannot give a strict sub-$\sqrt2$ bound on vertex containment for any body containing a unit ball.

### 2.3 Numerical vs exact

The search was formulated as threshold feasibility $R\ge r$, not as proof from failure of a maximizer. Large numerical witnesses can reject candidates if above a valid inradius upper bound, subject to exact validation if a formal proof is required. The main variables are three center coordinates, a rotation vector, and radius. The final search engine uses actual exterior triangles, nearest-triangle distances and analytic contact derivatives; degenerate nearest-face changes can make derivatives nonsmooth. Manifold topology checks establish combinatorial connected spherical topology (not automatically geometric nonintersection). Fixed-scale Jacobian singular values measure persistence, not exact certification. The final paraboloid proof makes global numerical certification unnecessary.

## 3. Computational chronology and archived experiments

### 3.1 Search I and Search II

Search I explored radial meshes and C03 prism lifts (historically reported: 240 radial cases and 36 lifts). The archive contains radial refinements, inball bounds and prism-specific exact witnesses, not necessarily every intermediate generated geometry. Search II tested 348 unions: 144 thin-gap point/chamber cases, 72 broad ports, 72 axial/edge cases and 60 shared-inball cases. The Search II README reports 164 resolved by convex-hull radius bounds and 184 by complementary center subdivisions, all floating-point witness comparisons. The later README also reports 11 rational annular exclusions among the shared-inball examples. The saved audited case 9 has witness/inball estimate 1.594007, and a lower ratio estimate using a convex-hull inradius upper bound of 1.570014. Topology was intended by design rather than proved for every union.

Historical reports of 283 cross-chamber solutions among the 348, a 204-construction further degeneration sweep, and 36 E-family escape-oriented geometries illustrate why simple chamber specialization failed. The later E records were not mounted and are not reproducibly included. In particular the reported E-family near-threshold 1.417244 was a lower estimate, not a certificate; another near-threshold case yielded a later 1.501265 witness. These are historical leads only.

### 3.2 Heterogeneous preparation and benchmark

The user explicitly requested heterogeneous 3D-specific geometry rather than increasingly specialized TL1 lifts. Eleven initial generator families were implemented: radial faceting, spikes, lobes, collars, terrains, layered/offset solids, and voxel branches, slits, terraces. Later variants included capped and interrupted prisms, overhangs, wells, rotating cross-sections, corkscrews and sheared cellular complexes. The first eight-mesh benchmark (three starts, after JIT compilation) saved in `heterogeneous_benchmark.json` reported analytic solver time 2.824 s vs 7.119 s for finite differences, with 4,199 vs 19,910 contact evaluations. The later nearest-triangle kernel benchmark reported 15.76 ms vs 93.89 ms for 1,000 queries, with approximately machine-precision distance agreement. That speedup is for the kernel, not the entire optimizer. Twenty-two initial geometry smoke tests were reported after correction of a nonmanifold terrace generator. The saved benchmark and smoke records are included.

A 2,200-construction broad survey was proposed; it was not completed as proposed. The actual two heterogeneous batches covered 476 initial cases. The archive gives the following original first-pass statuses (not final counts):

| File | Variants | Cases | Numerical reject | Hard reject | Unresolved |
|---|---:|---:|---:|---:|---:|
| diverse_initial.jsonl | 32 | 96 | 81 | 1 | 14 |
| targeted_prisms.jsonl | 8 | 96 | 93 | 0 | 3 |
| trimmed_prisms.jsonl | 8 | 128 | 123 | 5 | 0 |
| aberrant_initial.jsonl | 26 | 156 | 153 | 1 | 2 |

The first batch total was 320 cases across 48 variants. The second added 156 cases across 26 variants. Deep rechecks were recorded for 25 diverse/prism, 16 trimmed and 91 aberrant cases. A later conversation summary stated that all remaining cases were resolved by further witness or geometric tests, with 225 certified sub-2 upper bounds in batch I and 60 in batch II. The initial status fields were not rewritten to reflect all retrospective audits. Consult the supplemental records before relying on final counts.

The best trimmed recheck values include 60303 (1.569822), 60600 (1.570886), 60001 (1.573323), 60312 (1.573992), 60009 (1.574561), 60300 (1.580178) and 60004 (1.580764). The reported shortlist favored three-tooth and asymmetric-peak cases with certified unit inradius, annular passes and sub-2 containment bounds. These values are **largest detected** ratios, not global maxima. Example records and meshes are provided.

### 3.3 The lateral-wall failure

The overhanging-comb seed 80703 appeared to yield 1.494447 in a deeper search. A special orientation search instead found approximately 1.793202, close to its 1.793271 containment bound. An earlier apparent 1.417042 near miss likewise rose to 1.746755 on rechecking.

The mechanism is a balanced-axis octahedron: take $u_i=(\sqrt{2/3}\cos(2\pi i/3),\sqrt{2/3}\sin(2\pi i/3),1/\sqrt3)$. These form an orthonormal frame. In a suitable regular dodecagonal prism, its lateral-wall contacts at heights $\pm1/\sqrt2$ give $R=\sqrt{3/2}$ and edge $\sqrt3$, irrespective of the roof and floor beyond that belt. Complex caps, deep wells, mushroom and overhanging structures therefore did little if an uninterrupted lateral band survived. This is an explicit geometric explanation for many numerical failures.

### 3.4 Coordinated reductions and escape-compatible refinements

Eight saved geometries were subjected to 32 height/cap reductions. Best detected ratios, from `push_candidates.jsonl`, were approximately:

| Parent | Reduced ratio |
|---|---:|
| 80703 overhanging comb | 1.494920 |
| 80400 alternating wells | 1.522762 |
| 80001 mushroom | 1.530732 |
| 80500 crown | 1.542189 |
| 60001 asymmetric peaks | 1.551418 |
| 60009 asymmetric peaks | 1.552726 |
| 60613 three teeth | 1.557380 |
| 60600 three teeth | 1.559102 |

The historical escape audit claimed 28/32 directly excluded by angular clustering and the final four by a triangle compatibility graph. This means the approach was minimizing away the very escape geometry necessary for a potential counterexample. The saved `push_escape_audit.json` distinguishes pairwise angle certification and triangle exclusion. The logical implication is conditional on the annular escape argument. Earlier assertions about strict inequality throughout continuous deformation intervals additionally require nesting and inball tangency hypotheses, and are not independently established here.

A further 80 variants were designed to preserve full escape geometry: 32 direct constructions, 32 LP height refinements, and 16 contact-targeted modifications. Eight were deeply rechecked. The best was 80703 with a detected ratio 1.500826538, a prescribed escape radius 1.11, and historical certified unit inradius. Its rational orthogonality/interior checks are recorded in `push_escape_deep.jsonl`. Other deep values: 1.505348, 1.510458, 1.520608, 1.537713, 1.538496, 1.541271 and 1.550877. Targeted contact changes instead produced minimum detected ratio 1.535187. A narrow protrusion often forced neighboring roof or floor regions outward; solutions shifted to those ordinary patches.

The user correctly objected that 1.500827 is **higher** than 1.494920. Escape compatibility is structural progress, not numerical improvement. The rigorous containment bound remained about 1.793271. Do not equate passing a necessary condition with minimizing the objective.

## 4. Why the near-sharp families converged to sqrt(2)

The strongest earlier analytical convergence constructions all used antipodal confinement, i.e. bounding one pair of opposite vertices for every possible orthonormal frame. A nearly spherical body with small satellite chambers was rejected as architecturally uninteresting by the user. An asymmetric continuous stepped junction used the set

$$K=\{x^2+z^2\le1,\ y^2+z^2\le1,\ xy\ge0\text{ or }x^2+y^2+z^2\le1\}.$$

In coordinates $s=(x+y)/\sqrt2$, $t=(x-y)/\sqrt2$, use different truncations on the two halves, e.g. $t\ge0,s\le1$ and $t\le0,s\ge-6/5$. The common mechanism is that every orthonormal frame has some $u_{ix}u_{iy}\le0$, since $\sum_i u_{ix}u_{iy}=0$. The corresponding axis is confined by the unit slabs/cylinders in those directions. The unit axis contacts remain, giving equality in the continuous model. Polygonal approximations yield a bound approaching $\sqrt2$. This construction is nonspherical overall but has spherical boundary patches.

More generally, let $N\subset S^2$ meet every orthonormal frame, and let $K_N=\bigcap_{n\in N}\{|n\cdot x|\le1\}$. If an octahedron's vertices are in $K_N$, take an axis $u_i\in N$ and subtract the projections of its antipodes. This gives $2R\le2$. The sets $N=\{u:u_xu_y\le0\}$ and $N=\{u:|u_z|\le|u_x|\}$ have this property by orthogonal row identities. The second set drove the sixteen directional clipping families (eight refinements and eight escape-compatible variants). With rational grid normals and outward-rounded support constants the archived `push_sharp_clip.py` uses the bound

$$\eta_3\le\frac{\sqrt2(1+10^{-8}/m)}{\sqrt{1-1/(2m^2)}}.$$

At $m=4,8,16,32$ this gives approximately 1.436842, 1.419770, 1.415597, 1.414559. The saved witnesses show surviving directional width excesses of 8 to 20.5 percent and six nonconvexity midpoint witnesses. The clipping destroys escape compatibility and introduces increasing facet count and curved limiting boundary patches. `push_sharp_clip_results.json` stores rational witnesses and axes; finite clips are described by halfspaces, not all materialized meshes. The lower bound $\sqrt2$ in these constructions was historically derived from the annular argument, not from their numerical maxima.

### 4.1 Contact-area obstruction

If a closed bounded solid contains the unit ball and has no vertex-contained octahedron with $R>1$, let $N=\{u:u,-u\in\partial P\}$. It must meet every orthonormal frame: otherwise each pair has at most one boundary contact. Choose a small translation with inward components along the contacting axes while increasing radius slightly. Each contacted vertex moves inside the ball (choose a strict first-order inward displacement), and the others remain interior by openness. This contradicts the assumed containment maximum. A uniformly random orthonormal frame has each axis uniform on the sphere; the union bound gives $1\le3\,\operatorname{area}(N)/(4\pi)$. Thus at least one-third of the unit sphere must be boundary contacts. The directional constructions retain roughly half the sphere in their limits. This explains why containment-based exact sharpness constructions tend to contain spherical patches.

If $N$ meets every orthonormal frame, then $K_N\subset B(0,\sqrt3)$: for any direction $v$ choose a frame with all $|v\cdot u_i|=1/\sqrt3$. One axis belongs to $N$. The corresponding slab bounds the radius along $v$ by $\sqrt3$. Hence exact directional confinement is incompatible with the earlier escape threshold $1.93185$. The convergence to $\sqrt2$ is largely built into the method, not independent evidence for a universal sharp bound.

### 4.2 Distinguishing the two maxima

Always $M_\partial\le M_{\rm vert}$ and $M_{\rm vert}\ge\sqrt2r$. Therefore every genuine counterexample must exploit a difference between vertex containment and boundary inscription. The revised intermediate target was $M_\partial/r\to\sqrt2$ with $M_{\rm vert}/r\ge\sqrt2+\delta$ for a fixed $\delta>0$.

A historical hexagonal-cap proposal used a nearly spherical central polyhedron, a narrow square stem of side 0.2, a regular hexagonal prism of circumradius 0.96 at heights 1.23 to 1.28, and a narrow lower pyramid extending to -2.1. Three alternating cap vertices at height 1.255 form an octahedral face of circumradius 0.96 and edge $0.96\sqrt3\approx1.662769$. Its opposite face has height $1.255-0.96\sqrt2\approx-0.102645$ and all three points lie strictly in the unit ball. The proposal excluded large boundary inscriptions by forcing three exterior vertices into the cap, then bounding the average squared radius of the opposite face below one. The key face identity is $c_{\rm opp}=b\pm 2Rn/\sqrt3$, with $b$ the cap-face centroid and $n$ its unit normal. The reported bound was $\sqrt2 R_m$ with $R_m\to1$ and a retained containment gap about 17.6%. The exact lower-pyramid geometry and complete mixed-chamber exclusion are not present in the saved artifacts, so the full claimed bound is provisional. The explicit cap octahedron computation is valid on its own. The successful conceptual change was to conceal some vertices in the interior, not to exclude large contained configurations. The later curved-shell proof supersedes this route entirely.

## 5. The two positive conjectures and their failures

### 5.1 Incenter–Circumball Conjecture

After repeated convergence to the sharp threshold, the assistant proposed that every embedded polyhedral sphere admits an inscribed regular octahedron whose circumball contains an incenter. The inequality in §2.1 would imply the sharp bound. The user supplied two counterexamples. Both are important, because they eliminate large configurations by incompatibility of equations rather than proximity or size bounds.

**Nonconvex bent slab (user's proof).** On $[-5,5]$ let

$$g(t)=\max_{a\in (\mathbb Z/4)\cap[-5,5]}(2at-a^2),\quad F(x,y)=g(x)+2g(y),\quad Q(x,y)=x^2+2y^2.$$

The notation $\mathbb Z/4$ here means quarter-integers, not a quotient group. Since $t^2-g(t)$ is squared distance to the nearest such grid point, $0\le Q-F\le3/64$. The solid is $|z-10^{-3}F(x,y)|\le1$ over $[-5,5]^2$. The vertical graph shear is a PL homeomorphism from a box. Its inradius is one: vertical thickness bounds it above, and the unit ball fits at the origin because $10^{-3}F\le0.002(x^2+y^2)\le1-\sqrt{1-x^2-y^2}$ on the unit disk. All incenters lie at height zero with both horizontal coordinates in $[-1/8,1/8]$. Indeed the center of a unit ball must be midway between the two sheets vertically; any nonzero active slope of the lower convex graph supplies a supporting plane at perpendicular distance strictly less than one.

Suppose the circumball contains an incenter. Write its half-diagonals $d_i=(a_i,b_i,t_i)$ and radius $R$. Vertical span gives $R<2$, so all six vertices are within distance $2R<4$ of the incenter and cannot touch side walls. Also $R\ge1/2$, because boundary vertices are at least one unit from the incenter. At least one antipodal pair has vertical span greater than the variation of either individual sheet, so it meets both sheets. Its midpoint then forces all three pairs to meet both sheets. Choose signs so $0.95<t_i<1.05$. Averaging the pair's heights at horizontal center $p$ gives the same $[F(p+v_i)+F(p-v_i)]/2$ for each $i$, with $v_i=(a_i,b_i)$. The corresponding quadratic mean is $Q(p)+Q(v_i)$; the three $Q(v_i)$ differ by less than 0.05. Their mean is $R^2$ by orthogonal row norms. Hence $|b_i^2-t_i^2|<0.05$. Each $|b_it_i|$ lies between 0.8 and 1.2, contradicting $\sum_i b_it_i=0$ (three nonzero numbers summing to zero require one absolute value to equal the sum of the other two). The same proof excludes every $R\ge1/2$ inscription having no side-wall contacts, even without the incenter hypothesis. This shows that arbitrarily small coordinated nontransverse deformations can destroy macroscopic inscription families.

**Convex expanding ellipses (user's proof).** Define

$$K=\{-5\le z\le5,\quad x^2/(10+z)+y^2\le1\}.$$

Convexity follows because $x^2/(10+z)=\sup_s[2sx-(10+z)s^2]$. It contains the unit ball and lies in $|y|\le1$. An octahedron all of whose vertices lie on the lateral surface would have half-diagonals $(u_i,v_i,w_i)$ with $w_i\ge0$ and $R\le\sqrt3$ by $\sum v_i^2=R^2$. At center $(a,b,h)$ put $q_h=x^2/(10+h)+y^2$ and $p_i^\pm=(a\pm u_i,b\pm v_i)$. Monotonic widening implies $q_h(p_i^+)\ge1\ge q_h(p_i^-)$, but row orthogonality gives

$$\sum_i w_i[q_h(p_i^+)-q_h(p_i^-)]=4\sum_i w_i(au_i/(10+h)+bv_i)=0.$$

Every positively weighted summand must vanish. For $w_i>0$, equality forces the two projections to be the common endpoints $(0,\pm1)$ of ellipses at distinct heights, with opposite signs (the full-dimensional octahedron center is strictly inside $|y|<1$). Thus $a=b=0$ and each nonhorizontal diagonal lies in $x=0$ and is nonvertical. There must be at least two nonhorizontal diagonals, since one alone would be perpendicular to two horizontal diagonals and hence vertical. The third must be parallel to $x$, yielding $R=\sqrt{10+h}\ge\sqrt5>\sqrt3$. Contradiction. All octahedra must touch an end face.

Let $Q_n\downarrow K$ be outer support polytopes using integer-vector normal directions of norm at most $n$, including coordinate directions, and cut them with $|y+z/n|\le\sqrt{1+n^{-2}}$. These $P_n$ contain the unit ball and have inradius one. The two width-two slabs pin every incenter to $y=z=0$. If infinitely many had an inscription with circumball containing an incenter, $1/2\le R\le\sqrt3$ and every vertex would have $|z|\le2\sqrt3<5$. Compactness gives a nondegenerate lateral-only inscription on $K$, impossible. Interior points of $K$ stay strictly interior to the tilted slab in the limit, justifying boundary convergence for the vertices. Thus sufficiently large $n$ give convex polyhedral counterexamples. The qualitative existence of octahedra in simple convex polytopes does not imply this location condition.

**Lesson:** an inball need not control where inscriptions are supported. Algebraic orthogonality can drive all inscriptions toward a terminal region of a solid. This became the central strategy for the negative direction.

### 5.2 Essential-Scale Conjecture

The second proposed positive conjecture concerned the configuration space of labelled octahedra on a smooth embedded sphere. A path component is essential if it contains a configuration and the same octahedron with its three positively oriented axes cyclically relabelled. The assertion was that some essential component reaches circumradius at least the inradius. The conjecture was initially presented for smooth, or generic smooth, spheres to allow approximation. It was motivated by mod-3 equivariant inscription classes rather than spatial localization. The precise existence and identification of such classes in all regularity settings were not independently checked; the final negative result does not require them.

The user requested a concise independent-agent formulation without mentioning Big Peg. The other proof returned a construction eliminating every inscription at the required scale, not merely those on essential components. This disproves the conjecture even before the path condition is imposed. The argument also gives a strict gap stable on an open set of smooth embeddings, so the failure is not a nongeneric exceptional case.

## 6. The cylindrical-shell breakthrough (user-supplied argument)

Start with the unit cylinder, in unrolled coordinates $(\theta,z)$, and use the compact patch $d=\sqrt{\theta^2+z^2}\le9/4$. Set

$$h(d)=\exp[(0.1-\sqrt{0.01+d^2})/3].$$

Round the parameter cylinder $|t|\le1,d\le9/4$ inward only in $d\ge2$. Embed it by $((1+\varepsilon t h)\cos\theta,(1+\varepsilon t h)\sin\theta,z)$. For small $\varepsilon$ it is a smooth ball with a unit-scale central thickness factor. It contains a ball of radius $0.99\varepsilon$ at $(1,0,0)$: the radial displacement is at most the ball radius and $h\to1$ uniformly over that shrinking ball.

**Step 1: rule out positive limiting scale.** If a nondegenerate regular octahedron lies on the underlying unit cylinder, subtract each antipodal cylinder equation. Its center has horizontal projection perpendicular to all projected half-diagonals, hence zero. Each projected diagonal has norm one. Their squared norms sum to $2R^2$, giving $R^2=3/2$. The vertical components have absolute value $1/\sqrt2$; choosing them positive makes the projected half-diagonals have mutual dot product $-1/2$. The six horizontal projections are a regular hexagon, requiring angular width at least $5\pi/3>9/2$. Thus any inscriptions on shells with $\varepsilon\to0$ must shrink to a single point $p$ after taking a subsequence.

**Step 2: thickness-scale estimate.** The radial unit normal has component at least $1/\sqrt3$ along some axis. Taylor expansion of $\rho$ at the center gives $R/\sqrt3\le\varepsilon(h(p)+o(1))+O(R^2)$. Since $R\to0$, absorb the quadratic term to obtain $R=O(\varepsilon)$ and $\limsup R/\varepsilon\le\sqrt3h(p)$. For $d\ge2$, $\sqrt3 h<0.92$. A putative sequence $R\ge0.95\varepsilon$ must therefore approach an unrounded point.

**Step 3: first-order parallel planes.** After scaling by $1/\varepsilon$, all three pairs have one point on each plane: at least one pair must cross, and its midpoint forces all pairs to cross. Orient toward the outer sheet. The normal components of the limiting diagonals equal $h(p)$, their common norm is $\sqrt3h(p)$, and their tangential projections $w_i$ have norm $a=\sqrt2h(p)$ and mutual angle 120 degrees.

**Step 4: incompatible second-order slopes.** Averaging the two radial sheet equations gives a common center term plus the radial Hessian term, equal to the difference of the thickness evaluations. Subtract indices to eliminate the unknown common center correction. The quantities $\nabla h(p)\cdot w_i-\tfrac12w_{i,\theta}^2$ must be equal. Write $w_i=a(\cos\phi_i,\sin\phi_i)$, $\phi_i=\phi+2\pi i/3$. Then $2\phi_i\equiv3\phi-\phi_i\pmod{2\pi}$. Therefore the equality forces $\nabla h=(a/4)(\cos3\phi,\sin3\phi)$, i.e. $|\nabla\log h|=1/(2\sqrt2)$. But the chosen thickness has gradient magnitude at most $1/3$, a contradiction. For sufficiently small $\varepsilon$, all radii are less than $0.95\varepsilon$ and $M_\partial/r<95\sqrt2/99\approx1.357$.

**Step 5: stability.** Under Hausdorff convergence of compact boundaries, a sequence of octahedra with radii bounded away from zero has a nondegenerate limiting inscription. The maximum radius is upper semicontinuous (with zero convention). An interior ball of slightly smaller radius survives sufficiently small smooth embedding perturbations. Thus the strict gap holds on a nonempty open set of smooth embeddings. It also transfers to fine embedded polyhedral approximations.

The cylindrical parameters can be improved: take $h=\exp[k(\delta-\sqrt{\delta^2+d^2})]$ with $k<1/(2\sqrt2)$ and patch radius approaching $5\pi/6$ from below. Round at a radius tending to the same value, and let $\delta\to0$. The same proof gives the infimum upper bound $\sqrt6\exp[-5\pi/(12\sqrt2)]\approx0.9707$. For example $k=0.35,\delta=0.001$, rounding beginning at 2.60 and patch radius 2.61, yields a limiting edge ratio bound about 0.9863. These are asymptotic upper bounds, not finite-mesh measurements. The cylinder cannot be extended arbitrarily in angle without introducing an underlying octahedron, so this tapering budget is finite.

## 7. The final mechanism: the paraboloid and the zero infimum

The next requested conjecture was a concealed formulation implying the zero version. The assistant formulated the Paraboloidal Shell Localization Conjecture: for thin normal shells over a circular disk of the paraboloid $z=(x^2+y^2)/2$, with thickness $h$ satisfying $|\nabla_\Sigma\log h|<|k_1-k_2|/(2\sqrt2)$ at all nonumbilic points, any sequence of thickness-scale boundary-inscribed octahedra must approach the vertex or the rounded rim. This statement does not explicitly mention an inradius extremal problem. The subsequent derivation proves it and provides the requisite thickness profile.

The decisive improvements over the cylinder are two global properties of the paraboloid:

1. It contains no nondegenerate regular octahedron at all. If $(p,z_0)\pm(v_i,t_i)$ lie on it, subtract the two quadratic graph equations to get $t_i=p\cdot v_i$. All three orthogonal half-diagonals would lie in a two-dimensional linear plane. No restriction on patch size is needed.
2. The principal curvature difference $\Delta(s)=s^2/(1+s^2)^{3/2}$ has divergent integral along an infinite radial meridian: $\int_0^L\Delta\,d\ell=L-\arctan L$. Thus thickness may change by arbitrarily large factors while the logarithmic gradient stays strictly below the curvature obstruction.

The signed-distance version of the local calculation uses a tubular function $f$ with $|\nabla f|=1$, and extends $h$ normally. The sheets are $f=\pm\varepsilon h$. The normal scale estimate is unchanged. At an unrounded point supporting a thickness-scale inscription, the limiting three tangential diagonals have norm $a=\sqrt2h$ and form a 120-degree triple. Subtracting the averaged exact sheet equations after second-order expansion gives

$$\nabla_\Sigma h\cdot w_i-\tfrac12 D^2f[w_i,w_i]=\text{constant in }i.$$

In principal coordinates, the quadratic term is $a^2(k_1+k_2)/4+a^2(k_1-k_2)\cos2\phi_i/4$, up to a common sign of the curvatures. The same triple-angle identity forces

$$|\nabla_\Sigma\log h|=|k_1-k_2|/(2\sqrt2).$$

This equality is necessary, not sufficient. Any strict inequality in either direction excludes those local limiting configurations. The chosen below-threshold gradient is useful because it can vary thickness gradually while avoiding equality. At umbilics the argument forces zero gradient, which is why the paraboloid vertex must be made thin rather than excluded by the chosen radial profile.

Choose

$$T(s)=\sqrt{1+s^2}+1/\sqrt{1+s^2},\qquad h_L(s)=\exp[(1-\sqrt{1+(T(s)-T(L))^2})/3].$$

The thickness is one at the annulus $s=L$ and at most one everywhere. Since $|\nabla_\Sigma T|=s^3/(1+s^2)^2\le\Delta(s)$, the log-gradient is at most $\Delta/3<\Delta/(2\sqrt2)$ for $s>0$. The profile is smooth at the vertex (a function of $s^2$). Use a circular disk extending to $2L+1$ with rounding only beyond $2L$, or the square parameter domain $[-2L,2L]^2$ with unrounded rim. At every exceptional point the thickness factor is at most $H_L=\max(h_L(0),h_L(2L))\le e^{-(L-3)/3}$ for $L\ge3$.

For fixed $L$, all inscribed octahedra satisfy asymptotically $\limsup_{\varepsilon\to0}M_\partial/\varepsilon\le\sqrt6 H_L$. Indeed if a sequence exceeded it, it would be of thickness scale, converge to the vertex/rim, and contradict the local scale bound $R/\varepsilon\le\sqrt3h(p)+o(1)$. At the annulus the shell contains a ball of radius $(1-o(1))\varepsilon$. Therefore

$$\limsup_{\varepsilon\to0}\frac{M_\partial(P_{L,\varepsilon})}{r(P_{L,\varepsilon})}\le\sqrt6 H_L\longrightarrow0.$$

Choose $L$ first, then choose $\varepsilon$ small at fixed $L$. The order of limits matters; there is no claimed uniform estimate for the entire unbounded paraboloid. The companion manuscript gives the full quantifier argument, normal tube embedding, Taylor estimates and direct piecewise-affine approximation of a parameter box by shape-regular tetrahedra. The latter gives a fully explicit existence route to embedded polyhedral spheres: affine interpolants converge in Lipschitz norm to an embedding with a positive lower Lipschitz constant, preserving global injectivity; inradius lower semicontinuity and inscription upper semicontinuity preserve strict ratios. No assumption about the shape of the medial axis, annular escape, or homology of inscription spaces is required.

This mechanism is entirely different from our directional clipping. A thickness maximum still accommodates the inball (and hence a large vertex-contained octahedron), but every thickness-scale boundary inscription must migrate to an asymptotically thin region. The gap $M_\partial/M_{\rm vert}$ can go to zero as well, since $M_{\rm vert}\ge\sqrt2 r$.

## 8. Synthesis, limitations, and research directions

| Route | What it accomplished | Why it did not itself yield zero |
|---|---|---|
| TL1 planar lifts / chambers | Broad geometric exploration; support-contact witnesses | Persistent cross-chamber and prismatic octahedra |
| Heterogeneous and aberrant generators | 476 cases with reproducible meshes and improved solvers | Complexity did not target the actual six contact equations |
| Escape-preserving optimization | Tested a necessary condition without destroying it | Larger numerical witnesses remained; no global exclusion |
| Directional clipping | Explicit convergence to sqrt(2) | Bounds vertex containment, not just boundary inscription |
| Hexagonal cap | Opposite-face interior concealment | Earlier bound provisional; fixed-scale central body remains |
| Bent slab | Eliminates macroscopic top/bottom-only inscriptions | Side walls not controlled in size |
| Expanding ellipses | Eliminates lateral-only inscriptions | End faces not controlled in size |
| Cylindrical shell | Strict sub-sqrt(2), and optimized sub-1 asymptotic ratios | Finite angular patch before underlying hexagon can occur |
| Paraboloidal shell | Arbitrarily small asymptotic ratios, analytic proof | Effective finite parameters and mesh certificates remain to be developed |

The original expectation of a possible dimensional phase transition $\beta_2=0,\beta_3=\sqrt2$ was disproved by the cylindrical construction and the stronger zero-infimum result. These proofs do not settle a corresponding quantitative problem for convex bodies, nor do they prove a higher-dimensional analogue. In dimension three the triple-angle identity is special: a 120-degree equilateral triple aliases the quadratic angular harmonic to a linear one. Extending the mechanism requires new algebraic analysis of the tangent simplex and curvature tensor. That is separate work, deliberately not assumed here.

**Remaining verification.** The manuscript is a complete working derivation, not a peer-reviewed publication. Check the signed-distance Hessian sign convention (only the difference in magnitude matters), the compactness arguments at the rounded rim, and the affine interpolation proof. No effective $\varepsilon_0(L,\eta)$ is currently supplied. Sample meshes illustrate geometry, not certified counterexamples for their particular discretizations. Independent literature review is needed before claiming novelty. Historical qualitative literature pointers from the discussion include Karasev, arXiv:0905.2671, and Akopyan/Karasev, arXiv:1107.4428; their exact scope and priority were not checked while assembling this atlas. The proof does not cite or depend on them.

**Attribution.** The two incenter–circumball counterexamples and the cylindrical-shell calculation were supplied by the user in this conversation (the user indicated independent-agent investigation). The extension to the paraboloid and the explicit annular thickness function were developed in the assistant's subsequent response. The archive's standalone proof adds a direct PL realization argument. This records contribution provenance without asserting individual authorship or novelty beyond the conversation.
