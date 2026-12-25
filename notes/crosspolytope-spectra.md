# Spectral selectors for inscribed crosspolytopes

*Filtered incidence, critical radii and the obstruction in dimension six*  
Research note · 12 December 2026

Let $\Sigma\subset\mathbb{R}^n$ be a smoothly embedded $(n-1)$-sphere, $n\ge 2$. We seek a center $c$, a radius $r>0$ and an orthonormal frame $(u_i)$ with $c\pm ru_i\in\Sigma$ for all $i$. A basic difficulty is that the transverse space of solutions has dimension $(n-1)(n-2)/2$. Even for an octahedron, an isolated generator usually requires a second variational problem.

> **Status.** This note gives a finite-dimensional filtered theory and partial existence results. The general existence question remains unresolved here, including in dimension six without additional hypotheses. The arguments presented as proofs are research arguments, without a claim of priority or independent peer review.

#### Principal conclusions

- Relative intersection theory gives a fixed space of homology classes visible on every inscription locus in the prime-power cases. An energy filtration selects genuine inscriptions even on singular loci. A second parameter, the error in the vertex equations, gives continuation across arbitrary deformations.
- On transverse families the exact selectors are locally Lipschitz. At almost every parameter their derivatives are realized by normal forces at a single selected inscription. The formula also treats a moving Gram matrix. The least energy can jump at singular data.
- For generic hypersurfaces in odd prime-power dimension $q=p^h$, a cohomological calculation gives at least

$$
1+\frac{q-1}{2}+\sum_{j=1}^{h-1}(q-p^j)
$$

distinct critical radii. In dimension three the two basic selectors have an interpretation using cyclic relabelling of an octahedron.
- A cyclic symmetry gives inscriptions in composite dimensions. In $\mathbb{R}^6$ it suffices to have one orthogonal involution with eigenspace dimensions $3+3$. A family of loops persists on open sets of unrestricted perturbations near generic such examples.
- In every non-prime-power dimension the normalized equivariant boundary data of the full incidence problem admit a zero-free extension. In dimension six a separate reduction leaves one signed equality and gives a necessary splitting of homology if it fails.

*Reading guide.* Sections 1–4 construct the invariant. Sections 5–6 prove the variation and multiplicity results. Sections 7–9 address the composite-dimensional problem. Section 10 states what is still missing.

## 1. What the planar construction supplies

### The mechanism in the three papers

For $L=\gamma\times\gamma\subset\mathbb{C}^2$, take midpoint and half-difference coordinates $m=(z+w)/2$, $v=(z-w)/2$. Rotation of $v$ by $\theta$ with $m$ fixed is Hamiltonian with generator $H=|v|^2$ for the product form and the appropriate rotation convention. Intersections of $L$ and its rotate are ordered rectangles and a clean diagonal. A rectangle can occur with several markings. The identification is with marked data throughout.

In [GL1, §§2–4], removal of the diagonal has three jobs. First, the deleted product of the curve is a cylinder whose core winds once in the difference coordinate. The inclusion into $\mathbb{C}^2\setminus\Delta\simeq S^1$ is a homotopy equivalence. Thus a chord off the diagonal has a preferred relative capping there. This fixes an absolute action and grading. Second, a strip counted by the differential must have its *closure* off the diagonal. Third, one must prevent limits of such strips from touching or breaking there. The complex divisor, positivity, reflection at analytic boundary arcs and winding in separated sectors perform that job. Exactness of the ambient form excludes nonconstant holomorphic spheres. Discs require a separate boundary and winding argument, since the torus itself is not exact.

Continuation of angle inside $(0,\pi)$ preserves this structure. At small positive angle, low action differences localize the comparison with Morse theory near $L$. The diagonal is the minimum manifold of $H|_L$. The relative group $H_*(S^1\times S^1,\Delta;\mathbb{F}_2)$ has one generator in each of degrees 1 and 2, by the long exact sequence. This gives a computable reference for the Floer group. The action is a Hamiltonian integral corrected by capping area. In particular the action of a rectangle generally differs from $\theta r^2$.

The second paper [GL2, §§2–4] replaces reflection for smooth curves by an argument using the holomorphic difference map, sectors and a boundary point lemma applied to the imaginary part of its square. It uses bifurcations for a moving curve, after area normalization and a Hamiltonian identification. It gives duality at complementary angles, a Hofer estimate and a more geometric comparison for nested curves with elegant rectangles. The polygonal approximation and restrictions on the two graphs serve that last application.

In [GL3, §§3–5 and App. A], the family with variable angle is generically one-dimensional, with binormals at the limiting angles. Along a smooth branch the stationary action has derivative $H=r^2$. At a regular angle there are locally finitely many branches. Spectrality and a subsequence argument identify the derivative of a differentiable selector with one of their derivatives. Integrating this information controls angles even for rough limits. Our analogue of the derivative step will dispense with finiteness of critical branches.

### Which features can be retained?

The indispensable ingredients for a homological selector are a class that survives, ordered sublevels, a deformation lemma away from the relevant critical objects, and control of how the sublevels move. Compactness must hold for the objects entering those steps. A Floer differential is one way to achieve this. The following checks explain why we change the model.

- $\Sigma^2\subset(\mathbb{R}^n)^2$ has dimension $2n-2$, whereas a Lagrangian would have dimension $n$. The diagonal has real codimension $n$. Its complement retracts to $S^{n-1}$, so the planar winding argument is unavailable for $n>2$. A rotation of one chord also leaves an entire choice of complementary axes.
- In $Y=(\mathbb{R}^n)^{2n}$ take the similarity orbit $P$ of a marked shape and $D=\Sigma^{2n}$. In $T^*Y$, $N^*P\cap N^*D$ lies over $P\cap D$ with fiber $(TP+TD)^\circ$. At transverse points both canonical primitives vanish, hence every such intersection has the same unperturbed action. At a nontransverse point the fiber is unbounded. Cotangent exactness excludes compact holomorphic bubbles with boundary on one exact conormal by Stokes, but supplies neither an energy filtration distinguishing radii nor compactness at infinity for this pair.
- For a free proper action on $P$, covectors annihilating orbit directions descend at zero momentum to $T^*(P/G)$ by the definition of pullback. This removes relabellings when $G$ is finite. Reducing by ambient rotations or translations would require invariance of the other incidence condition. A fixed general $\Sigma$ lacks it. The resulting dimension excess cannot simply be divided out.
- Asano and Ike [Asano–Ike, §1.1] use sheaf quantization, translation in a Tamarkin category and a separation between diagonal and other critical values. Constant sheaves on the two smooth loci above have conic conormal microsupports locally. Their unshifted conormals give the same zero primitive issue. We instead retain the actual height of a graph over the incidence set. No sheaf quantization theorem for this higher-dimensional pair is assumed.

The distinction between generators and classes in [Leclercq–Zapolsky, Oh], sublevel methods in [Weber], and robustness of zero sets in [Franek–Krčál] guide the construction below. In particular, a theorem for a monotone Lagrangian with nonzero quantum homology would require those hypotheses before it could be used here. We do not invoke it.

## 2. The configuration space and its boundary

### Shapes, markings and the energy

Put

$$
\mathcal G_n=\{G\in\operatorname{Sym}_n(\mathbb{R}):G>0, G_{ii}=1\},\qquad
 B=G^{1/2},\quad v_i=UB e_i,\quad U\in\operatorname{SO}(n).
$$

The letter $G$ denotes the Gram matrix. Write the vertices as $p_i^\pm=c\pm r v_i$ and $X=[rv_1 \cdots rv_n]$. Then $X^t X=r^2G$. Conversely any such $X$ of positive determinant has the unique factorization $rUB$. For all marked realizations one uses $O(n)$, with the second component treated separately. For the regular shape an axis sign always corrects orientation. In dimension two, $G_{12}=\cos\theta$ specifies the angle of equal diagonals bisecting each other. The sides have lengths $2r\sin(\theta/2)$ and $2r\cos(\theta/2)$. The matrix $I$ gives a square.

Let $H$ be a finite subgroup of determinant-one signed permutation matrices $P$ with $P^tGP=G$. Such matrices commute with $B$. They act freely by $U\mapsto UP$ and relabel the vertices. Set $F=\operatorname{SO}(n)/H$. We can take $H$ trivial. In a family take a common group or pass to marked frames. A general variation of $G$ destroys some symmetries.

Use the Euclidean quadratic energy of the centered vertices, normalized by their number,

$$
\tag{1}

 A=\frac{1}{2n}\sum_{i,\pm}|p_i^\pm-c|^2
   =\frac1n\operatorname{tr}(X^tX)=r^2 .
$$

It is the mean squared distance from the centroid, also the quadratic moment in the kinetic energy of dilation at unit logarithmic speed. This is a choice of geometric filtration. Its normalization agrees with the planar *derivative* observable. We do not identify it with the planar capped action. It gives a covector conjugate to variation of the Gram matrix in Section 5.

### Desingularization

Choose a smooth defining function $f$ negative inside the bounded domain $\Omega$, with $df\ne0$ on $\Sigma$, equal to signed distance near $\Sigma$ and $1$ far outside. Such a function follows by smoothly truncating collar distance to constants on the two sides. Write

$$
s_i=\tfrac12(f(p_i^+)+f(p_i^-)),\qquad
 b_i=\frac{f(p_i^+)-f(p_i^-)}{2r},\qquad m=n^{-1}\sum_i s_i .
$$

Use $b_i(c,0,U)=df_c(v_i)$, the smooth extension given by
$b_i=\tfrac12\int_{-1}^1df_{c+trv_i}(v_i)\,dt$.
Let $W=\{\xi\in\mathbb{R}^n:\sum_i\xi_i=0\}$ with the unsigned permutation action on axes. In the bundle $\underline{\mathbb{R}}^{\,n+1}\oplus W_F$ on the product of center, radius and $F$, use the section

$$
\tag{2}

 \mathcal S=(UB^{-1}b, m, s-m\mathbf{1}),\qquad
 W_F=\operatorname{SO}(n)\times_H W .
$$

Indeed $b$ changes by $P^t$ and $s$ by the unsigned permutation. For $r>0$ this is an invertible fiberwise transformation of the $2n$ vertex equations. At zero radius it equals $(\nabla f(c),f(c),0)$, never zero. This step separates collapse before taking any homology.

Choose $R$ so large that $f=1$ outside the ball of radius $R$. On

$$
D_0=\overline B_{4R}(0)\times[0,2R]
$$

the center side has $f(p_i^\pm)=1$. On the top face at least one endpoint of each pair is outside that ball. Here the entire section is nonzero, but the last summand need not vanish. The following adjustment is important when using a relative Euler product.

**Lemma 2.1 (Boundary normalization).** One can change the vertex function away from all inscriptions so that the section on the side and top is $(0,1,0)$ and that on the bottom is unchanged. The change is by a homotopy nonzero on the boundary. For subsequent use we may take the change to be identically zero on $r\le R$.

**Proof.** For $r>R$ use $f_r=(1-\eta(r))f+\eta(r)$, with a smooth cutoff from $0$ on $[0,R]$ to $1$ near $2R$. Interpolate by replacing $\eta$ with $t\eta$ for $0\le t\le1$. Since every pair contains an endpoint with original value $1$ there, it cannot solve both equations. No zero is introduced. Also every actual inscription has $r<R$ and $|c|<R$ by the midpoint and half-distance formulas.

∎

Let $M=D_0\times F$ and $Z=\mathcal S^{-1}(0)$, using the normalized section. Thus $Z$ is compact and lies in the interior. The construction works uniformly on compact smooth families, using a common collar after shrinking its width and a common exterior ball. For $C^1$ convergent embeddings the same noncollapse follows in local graphs. If $r_j\to0$, all vertices approach a common point and each limiting chord direction lies in its tangent hyperplane by the mean value formula. Positive definiteness makes those directions span $\mathbb{R}^n$. This argument does not apply at singular Gram matrices. At fixed $G$, distinct labels always give distinct points.

#### Dimension and regularity

Write $N=n(n-1)/2$. For transverse data the closed manifold $Z$ has dimension

$$
\tag{3}

 d=n+1+N-2n=N-n+1=(n-1)(n-2)/2 .
$$

For a fixed shape transversality holds on an open dense set of smooth embeddings. In a collar vary the defining function by disjoint bumps at the distinct vertices of any solution. Their values independently vary all equations. Compactness supplies finitely many bumps sufficient near all original zeros, and small parameters produce no zeros elsewhere. Apply ordinary Sard to projection of the universal zero manifold to the parameter ball. Surjectivity of that projection's derivative is equivalent to surjectivity of the derivative in configuration variables, by solving the linearized equation. Openness follows from compactness. The new zero level is a small normal graph and hence an embedded sphere. One can work locally on the marked cover and descend by the finite free action. The same argument with a parameter included gives transverse total spaces for generic paths, relative to already regular endpoints by supporting the bumps away from those endpoints. Regularity of a total space alone gives no submersion to the time interval.

## 3. A fixed homology space and two filtrations

### The intersection class without an ambient isotopy

Work over a field $\mathbb{k}$ orienting $W_F$, including $\mathbb{F}_2$ with no orientation assumption. Write $e=e(W_F)$, its Euler class, and $u$ for a generator of $H^{n+1}(D_0,\partial D_0;\mathbb{k})$. We use $w_{\mathrm{top}}$ for the Euler class in characteristic two.

**Proposition 3.1.** Up to the choice of sign of $u$, the relative Euler class of (2) is

$$
E(\mathcal S)=u\times e\quad\text{in }H^{2n}(M,\partial M;\mathbb{k}).
$$

Consequently if $\alpha\in H^*(F;\mathbb{k})$ satisfies $\alpha e\ne0$, its pullback to $Z$ is nonzero in Čech cohomology. The same conclusion holds for the total zero set of a family relative to the boundary of the configuration domain, with the class on each fiber.

**Proof.** The first $n+1$ components are nonzero on $\partial M$ by Lemma 2.1. Their relative class has degree $n+1$, so Künneth makes it a scalar times $u\times1$. To compute the scalar, fix one frame and normalize the boundary values to a map $\partial D_0\to S^n$. A regular equatorial value $(v,0)$ has preimages precisely at the points of $\Sigma$ whose outward normal is $v$. The transverse derivative of the last coordinate in the outward direction is positive. Up to one boundary orientation sign the degree is the degree of the outward Gauss map.

This degree is $\chi(\overline\Omega)=1$. Indeed, extend the outward normal to a vector field on the closure and perturb in the interior to isolated zeros. Boundary degree is the sum of indices, which is the Euler characteristic by the outward form of Poincaré–Hopf. Alexander duality for the compact smooth sphere in $S^n$ gives two complementary components with zero reduced homology individually. A collar identifies the homotopy type of the bounded one with that of its closure. These arguments also work for a compact smooth domain with several boundary components, with the factor $\chi$ retained. No smooth Schoenflies assertion is needed.

Pull back the product Thom class. Since the first summand is already nonzero on the boundary, the second can be homotoped to the zero section there as well as in the interior. The product is the claimed relative class. It is the image of a class supported at $Z$, obtained by the same pullback relative to $M\setminus Z$. If $\alpha$ vanished on $Z$, it would vanish on an open neighborhood by continuity of Čech cohomology in a manifold. The relative cup product with the supported class would then vanish, contradicting $u\times(\alpha e)\ne0$. The identical argument on each slice gives the family assertion.

∎

### The invariant and its spectral numbers

For a compact set $K\subset M$, define a graded subspace of frame homology

$$
V(K)=\bigcap_{O\supset K}\operatorname{im}\big(H_*(O;\mathbb{k})\xrightarrow{ \operatorname{pr}_* }H_*(F;\mathbb{k})\big)
$$

using open neighborhoods in $M$ and projection $\operatorname{pr}$ to $F$. This definition avoids any local contractibility assumption on a singular solution set. Its annihilator consists exactly of the classes restricting to zero on $K$. To see this, the images form a downward directed family in a finite-dimensional vector space. A member of minimal dimension is contained in every other member. Use field duality on that neighborhood and the direct limit definition of $\check{H}^*(K)$. When $K$ is a closed smooth submanifold the ordinary image of $H_*(K)$ suffices by tubular retraction.

Set

$$
\tag{4}

 C_e=\operatorname{im}\big(e\frown -:H_{*+n-1}(F;\mathbb{k})\longrightarrow H_*(F;\mathbb{k})\big).
$$

The annihilator of $C_e$ is $\operatorname{ann}(e)=\{\alpha:\alpha e=0\}$. Proposition 3.1 implies $C_e\subset V(Z)$. Thus $C_e$ is a fixed vector space detected by every hypersurface with the given group action. Its dimension is positive precisely when $e\ne0$. We keep the larger variable space $V(Z)$ as well.

Give the bundle in (2) a fixed invariant Euclidean metric and write $\delta=|\mathcal S|$. Define

$$
K(a,\epsilon)=\{x\in M:A(x)\le a, \delta(x)\le\epsilon\},\qquad
 V_{a,\epsilon}=V(K(a,\epsilon)),\qquad C_{a,\epsilon}=C_e\cap V_{a,\epsilon}.
$$

These homology spaces with their inclusion maps form increasing filtrations in energy $a$ and error $\epsilon\ge0$. At zero error their definition is independent of $f$, cutoff and metric, since the exact locus is. The error filtration uses the chosen normalization. For applications one can nondimensionalize both terms of $\delta$ using a common length unit.

For $0\ne z\in V(Z)$ and for $\alpha$ nonzero on $Z$, respectively, set

$$
\tag{5}

 b_z= \inf\{a:z\in V_{a,0}\},&
 c_\alpha= \inf\{a:\langle \alpha,V_{a,0}\rangle\ne0\}.
$$

Here the second condition means that at least one class pairs nontrivially. These are a homological minimax and a cohomological detection threshold. In particular $c_1=\min_Z A$. All $z\in C_e\setminus0$ and $\alpha$ with $\alpha e\ne0$ are admissible for every hypersurface in the same problem.

**Theorem 3.2 (Spectrality and continuation).** Both infima are attained as filtration levels and are energies of actual positive-radius inscriptions. Each level contains either a constrained critical point of $A$ at a regular zero or a singular zero. In a common model, if the norm of the difference of the two sections is at most $\eta$ and the energies differ by at most $\xi$ uniformly, there are natural maps

$$
V_{a,\epsilon} \longrightarrow V'_{a+\xi,\epsilon+\eta}
 \quad\text{and}\quad
 V'_{a,\epsilon} \longrightarrow V_{a+\xi,\epsilon+\eta}
$$

and the same for the fixed spaces $C_{a,\epsilon}$. The compositions are the structure maps with twice the shift. Exact thresholds are lower semicontinuous, assigning $+\infty$ when the defining set is empty.

**Proof.** For decreasing compact sets the intersection is eventually inside every prescribed open neighborhood of the limit. Hence $V$ takes their intersection to the intersection of their images. In finite dimension these nested subspaces stabilize. This proves attainment, also for the pairing condition. If there were no point of $Z$ at the threshold, there would be an empty band by compactness.

If all points at the level are regular and $A|_Z$ is a submersion there, the same holds on a small compact band. In its regular part the vector field $-\nabla_Z A/|\nabla_Z A|^2$, cut off beyond a slightly larger band, pushes an upper sublevel to a lower one. It extends to an ambient field by tubular coordinates and a cutoff, vanishing near the rest of $Z$. Its flow is homotopic to the identity on $M$. Pulling back an arbitrary neighborhood of the lower sublevel by that flow proves the upper image is contained in the lower image, a contradiction. At a singular zero there is a nonzero multiplier annihilating the equation derivative, which gives the abnormal alternative in Section 5.

The displayed maps are inclusions by the two uniform bounds, so their composites have the stated property. For converging data, if thresholds along a subsequence are at most $a$, its exact detecting classes are visible for the limit at $(a+o(1),o(1))$. Use nested upper bounds tending down to $(a,0)$ and stabilization to pass to the limit. This gives lower semicontinuity. Smooth families of Gram matrices and embeddings meet the uniform hypotheses by the integral formula for $b_i$ and a common collar. Maps for unrelated symmetry groups are not asserted.

∎

This is the direct sublevel mechanism behind interleaving stability [Bubenik–de Silva–Scott]. The supported Thom class plays a role related to the cap-product classes for robust zero sets studied in [Franek–Krčál]. We project to a fixed frame space and filter by a second geometric function. No equality with a well group is needed. There is no assertion that all singular fibers have isomorphic homology.

## 4. Computing the protected classes

### Odd prime powers

Write $q=p^h$ for an odd prime power and take $n=q$. Identify the axes with $P=(\mathbb{Z}/p)^h$, acting by translation, and use $H=P$. Every permutation in this action is even, and $\mathbb{R}^q$ is its real regular representation. In addition to $G=I$ one may use any positive definite unit-diagonal matrix invariant under the translations. Write $\kappa:F\to BP$ for the classifying map for the frame covering. All coefficients in this subsection are $\mathbb{F}_p$.

We use the index calculation of Volovikov [Volovikov, Prop. 3], also used by Karasev [K1, §3]. In explicit notation

$$
H^*(BP)=\Lambda(y_1,\ldots,y_h)\otimes R_p,\qquad
 R_p=\mathbb{F}_p[x_1,\ldots,x_h],\qquad |y_i|=1,\quad |x_i|=2,
$$

where $x_i$ is the Bockstein of $y_i$. Define the Dickson polynomials by

$$
\tag{6}

 \prod_{v\in\mathbb{F}_p^h}(T+v\cdot x)=T^q+\sum_{j=0}^{h-1}D_jT^{p^j}.
$$

The kernel of $\kappa^*$ is $(D_0,\ldots,D_{h-1})$. The hypothesis is the regular permutation action on oriented orthonormal frames. Right action versus inverse left action gives the same bundle after inversion. An invariant $G$ changes the physical frame by $B$ commuting with $P$, hence does not change the computation. For clarity, the low-degree consequence is injectivity below $2(q-q/p)$.

The reduced real regular representation $W$ splits into oriented planes indexed by pairs of nonzero opposite characters, so

$$
e=\kappa^*E,\qquad E=\prod_{[v]\in(\mathbb{F}_p^h\setminus0)/\{\pm1\}}(v\cdot x),
 \qquad D_0=\pm E^2 .
$$

The splitting follows by diagonalizing translations over $\mathbb{C}$ and pairing conjugate characters. A complex character of weight $v$ has first Chern class $v\cdot x$. Thus $e\ne0$ since $q-1<2(q-q/p)$. Proposition 3.1 recovers qualitative existence for these shapes. In particular this proves the dimension-three existence assertion.

**Lemma 4.1 (Products surviving on the zero set).** There is a sequence of

$$
L=\frac{q-1}{2}+\sum_{j=1}^{h-1}(q-p^j)
$$

positive-degree factors from $H^*(BP)$, each a generator $x_i$ or $y_i$, whose product $\beta$ satisfies $e\kappa^*\beta\ne0$. The same is true of every initial product, including the empty product.

**Proof.** Use ordinary polynomial degree for the moment. The common zero of $D_1,\ldots,D_{h-1},E$ over the algebraic closure is only the origin. Otherwise (6) would give the polynomial $T^q$ even though at least one factor has a nonzero root. Thus these $h$ homogeneous parameters form a regular sequence in a polynomial ring. Explicitly, localize at the homogeneous maximal ideal, use that a regular local ring is Cohen–Macaulay and that parameters are a regular sequence [Stacks], and observe that localization there detects homogeneous kernels. Indeed a polynomial with nonzero constant term cannot kill a nonzero homogeneous element in a graded quotient.

Modulo $(D_1,\ldots,D_{h-1})$ multiplication by $E$ is injective, so $EP$ is zero modulo $(D_1,\ldots,D_{h-1},E^2)$ precisely when $P$ is zero modulo $(D_1,\ldots,D_{h-1},E)$. The latter quotient has Hilbert series

$$
(1+t+\cdots+t^{(q-1)/2-1})
 \prod_{j=1}^{h-1}(1+t+\cdots+t^{q-p^j-1}).
$$

This follows successively by subtracting the series of each shifted copy injected by a parameter. In its highest degree $L-h$ some monomial survives. Append $y_1\cdots y_h$ to that monomial. By the full kernel calculation this gives the required product. A vanishing prefix would kill the product.

∎

### Powers of two and the small cases

For $q=2^h\ge4$ the permutation subgroup alone will not do. Its natural $q$-plane bundle over $\operatorname{SO}(q)/P$ is trivialized by $U$, so its $(q-1)$st Stiefel–Whitney class, also that of the reduced permutation bundle, vanishes. Use Karasev's larger group [K2, §4, proof of Thm. 1]. For $P=(\mathbb{Z}/2)^h$ choose an index-two subgroup $P_0$. Adjoin the sign change on the axes outside $P_0$ to the translations. It has determinant $+1$. The induced permutation map onto $P$ acts on $W$. The class computation used here from that proof is

$$
w_{q-1}(W_F)\ne0\quad\text{on }\operatorname{SO}(q)/H .
$$

This is the enlarged signed action, with $W$ inflated from the unsigned one. The group preserves $G=I$ and, more generally, a translation-invariant Gram matrix with the two coset spans orthogonal. These are precisely the additional symmetry hypotheses needed here. The distinction in the computation is that the translations and the subgroup generated by $P_0$ and the sign change both act regularly in suitable bases of the natural representation. On $W$ the second subgroup has a fixed vector, unlike the first. We import the enlarged-group class calculation, independently of any deformation argument for hypersurfaces. Proposition 3.1 then applies in characteristic two.

For $q=2$ and $G=I$ use the rotations by quarter turns. The unsigned action interchanges the axes, making $W_F$ the nontrivial real line over the circle. Its $w_1$ evaluates to one. A general nonsquare rectangle lacks this quarter-turn symmetry. Even in dimension two this particular protected group cannot replace all of Jordan Floer homology.

#### Example in dimension three

For $q=3$, $P=C_3$, the classes $1,y_1$ multiply $e$ nontrivially. The oriented three-manifold $\operatorname{SO}(3)/C_3$ has fundamental group $C_6$, since the covering $S^3\to\operatorname{SO}(3)$ lifts the rotation group about one axis to a cyclic group of order six. Field duality gives one-dimensional homology in degrees $0,1,2,3$ over $\mathbb{F}_3$. Thus $C_e$ has rank one each in degrees zero and one. On a transverse $Z$, $c_{y_1}$ (suppressing $\kappa^*$) is the infimum of the peak energies over loops whose lift cyclically relabels the axes nontrivially. Indeed on open sublevels the degree-one class detects precisely such a loop, and the open-sublevel infimum equals the closed threshold by taking arbitrarily small enlargements and using a tubular retraction. A continuous loop in an open subset decomposes into the usual singular cycles, and conversely degree-one homology there is generated by loops. On a union of circles this threshold is the smallest maximum over the circles with that monodromy.

## 5. Constrained action and the derivative formula

### A generating family on the regular locus

Work on marked configurations $x=(c,r,U)$ with $r>0$. Write $\Phi=(f(p_i^\pm))_{i,\pm}$. In a family of data $t$ consider

$$
\mathcal A(t,x,\lambda)=A(x)-\langle \lambda,\Phi_t(x)\rangle ,\qquad
 \lambda\in(\mathbb{R}^{2n})^* .
$$

The equations $\partial_{x,\lambda}\mathcal A=0$ are exactly

$$
\tag{7}

 \Phi_t=0,\qquad d_x A=D_x\Phi_t^*\lambda .
$$

If $D_x\Phi_t$ is onto, a multiplier exists precisely at constrained critical points, is unique there, and is uniformly bounded on compact sets of regular solutions by a bound for a right inverse. At a singular zero allow $dA$ to be multiplied by $\lambda_0=0$ and take a nonzero left null vector. This Fritz John alternative does not give a normalized velocity formula.

For regular data the Hessian in $(x,\lambda)$ is nonsingular exactly when the constrained Hessian of $A|_{Z_t}$ is. In coordinates $(y,z)$ with $z=\Phi_t$, the Hessian has the $yy$ block of the restriction, a $z,\lambda$ off-diagonal block $-I$ and zero $y,\lambda$ and $\lambda,\lambda$ blocks. Eliminating mixed terms leaves the restricted block plus $2n$ hyperbolic pairs. Thus each nondegenerate constrained critical point continues locally. Over a finite-dimensional parameter base its value generates the exact cotangent graph $(t,\partial_t\mathcal A)$, with primitive $A$ on the branch. The family lacks quadratic control at infinity in the multipliers. At a singular solution with a normalized multiplier, adding a left null vector produces an unbounded family. We take sublevels on $Z_t$ itself. The single-constraint adiabatic result of Schecter and Xu [Schecter–Xu] does not justify a global multiplier complex here.

When $A|_Z$ is Morse, ordinary sublevel theory gives one handle per critical point, with index the constrained Morse index. Equivalently use a Morse–Smale metric on compact $Z$ and the Morse complex with orientations of unstable manifolds. The finite-dimensional Morse handle theorem applies because $Z$ is closed and the Hessians are nonsingular. Its filtered image in $H_*(F)$ gives the thresholds using regular levels just above them. In the Morse–Bott case below the sublevel definition needs no auxiliary chain choices. There are no holomorphic curves, cappings or bubbling in this construction.

### Continuation at zero error

Suppose all fibers of a smooth path are transverse. Compactness bounds the smallest singular value of $D_x\Phi_t$ away from zero on its zero set. Lift time by $\partial_t+Y_t$ with

$$
Y_t=-D_x\Phi_t^*(D_x\Phi_tD_x\Phi_t^*)^{-1}\partial_t\Phi_t
 \quad\text{on }\Phi_t=0.
$$

Choose invariant metrics, so this descends. Integration on the compact total zero set identifies the fibers. The projected maps to the frame space are homotopic, so the image in frame homology is unchanged. For two times $s,t$ the energy shift in either direction is bounded by

$$
\left|\int_s^t\max_{Z_\tau}|dA(Y_\tau)|\,d\tau\right|.
$$

Every point moves by at most that amount in energy. Extend the field to ambient tubular neighborhoods with a cutoff and use the neighborhood definition of $V$ to get the same bound for the exact thresholds. In particular they are locally Lipschitz. No Morse assumption is needed.

**Lemma 5.1 (Differentiating a spectral value).** Let $g:I\times N\to\mathbb{R}$ be smooth on a second-countable finite-dimensional manifold $N$, and $l:I\to\mathbb{R}$ locally Lipschitz. Outside a null set of times, every $x$ satisfying $g(t,x)=l(t)$ and $d_x g=0$ satisfies $\partial_t g(t,x)=l'(t)$.

**Proof.** Discard the null set of nondifferentiability. We prove that the projections of all mismatching pairs have measure zero in time, working in countably many charts and inducting on $m=\dim N$. For $m=0$, a zero of $g(t,x)-l(t)$ with nonzero derivative is isolated. Apply this to each point of the countable manifold.

At a spatial critical point where the first nonzero spatial derivative has order $j\ge2$, a derivative $D_x^\alpha g$ of order $j-1$ vanishes with nonzero spatial gradient. For each multi-index, the locus of that equation with this nonvanishing condition is covered by countably many graphs solving for one spatial variable, retaining $t$. On each graph the original critical pairs stay critical for the restriction and the time partial is unchanged because $d_xg=0$. Apply the induction hypothesis.

It remains to handle pairs where every positive spatial derivative vanishes. Use compact coordinate rectangles and countably many rational $\epsilon>0$ and integers $b$ so that on each subset being considered

$$
|l'(t)-\partial_tg(t,x)|\ge3\epsilon,\qquad
 |l(s)-l(t)-l'(t)(s-t)|\le\epsilon |s-t|
 \quad(0<|s-t|<1/b).
$$

Subdivide into rectangles of time length less than $1/b$ on which $\partial_tg$ oscillates by less than $\epsilon$. For two such pairs $(t,x),(s,y)$ compare $g(s,y)-g(t,y)$ with $\partial_tg(t,x)(s-t)$. The estimates imply

$$
\epsilon |s-t|\le |g(t,y)-g(t,x)|\le C_k |x-y|^k
$$

for every fixed integer $k$, by Taylor expansion at the spatially flat point. Choose $k>m$. Cover the bounded spatial box by $O(\rho^{-m})$ cubes of side $\rho$. The times above each cube have diameter $O(\rho^k)$, so their union has outer measure zero as $\rho\to0$.

∎

**Theorem 5.2 (Variation by normal forces and shape).** On a smooth transverse path let $l$ be one of (5). At almost every time there is an inscription of energy $l$ with multipliers as in (7). Normalize $df$ at the vertices to the outward unit covectors $\nu_i^\pm$. Let $h_i^\pm$ be the outward normal velocities of the hypersurface there. Identify vectors with covectors and set

$$
T_i=\lambda_i^+\nu_i^+-\lambda_i^-\nu_i^- ,\qquad
 T=[T_1 \cdots T_n],\qquad B_*=X^{-1}T .
$$

Then $B_*$ is symmetric and

$$
\tag{8}

 \boxed{\displaystyle\quad l'=\sum_{i,\pm}\lambda_i^\pm h_i^\pm
              -\frac{l}{2}\operatorname{tr}(B_*\dot G).\quad}
$$

At these times every constrained critical carrier of the level gives the same directional derivative.

**Proof.** Trivialize the fiber and apply Lemma 5.1 to its transported energy, using Theorem 3.2. A carrier need not continue as a critical point. Follow it as a solution by the time lift. At the given time the multiplier identity for translations, rotations and dilation gives, respectively,

$$
\sum_{i,\pm}\lambda_i^\pm\nu_i^\pm=0,\qquad
 TX^t=XT^t,\qquad \operatorname{tr}(T^t X)=2A .
$$

For rotations use orthogonality of $TX^t$ to every skew matrix. Consequently $B_*$ is symmetric and $\operatorname{tr}(B_*G)=2$. Differentiating each moving vertex constraint gives $\nu_i^\pm\cdot(\dot c\pm\dot X_i)=h_i^\pm$. Multiply by $\lambda_i^\pm$ and sum. Translation cancels, leaving

$$
\sum_{i,\pm}\lambda_i^\pm h_i^\pm=\operatorname{tr}(T^t\dot X)
   =\tfrac12\operatorname{tr}\big(B_*\tfrac{d}{dt}(X^tX)\big)
   =\dot A+\tfrac{A}{2}\operatorname{tr}(B_*\dot G).
$$

Lemma 5.1 identifies $\dot A$ with $l'$. Rescaling a defining equation rescales its multiplier inversely.

∎

#### Checks

A translation contributes zero. Dilation with instantaneous rate $a$ gives $2a l$. There is no presumption that all multipliers have one sign. On the unit round sphere, subtracting opposite squared norms forces $c=0$ and $r=1$ for every shape. Thus the energy cannot obey the planar angle derivative law. The round sphere is itself a singular fiber.

### A jump for genuine hypersurfaces

**Proposition 5.3.** In every $n\ge3$ a smooth path of embedded spheres with $G=I$ and nonempty inscription loci has a discontinuity of $c_1$.

**Proof.** Start with the unit sphere. In a small cap at $a=e_n$ use the upper graph over $a^\perp$. Choose an orthonormal basis $u_i$ with $a\cdot u_i=1/\sqrt n$ for all $i$, by completing the constant unit row to an orthogonal matrix. The projections of the $2n$ vectors $\pm u_i$ to $a^\perp$ are distinct. Otherwise $a$ would lie in the span of at most two basis vectors. For small $\rho>0$ prescribe the graph at the projections of $a\pm\rho u_i$ to hit these points. Disjoint smooth bumps of height $O(\rho)$ supported in the cap achieve this. Interpolate these heights linearly in time, supported strictly inside a fixed graph chart. The surfaces stay embedded and lie in a shell $1-\delta\le |x|\le1+\delta$ for arbitrarily small fixed $\delta$. A fixed unit inscription avoiding the cap remains throughout.

For any regular crosspolytope in that shell, averaging squares and subtracting opposite squared lengths gives

$$
\big||c|^2+r^2-1\big|\le 2\delta+\delta^2,\qquad
 r\,|c\cdot u_i|\le\delta .
$$

Thus $r|c|\le\sqrt n\,\delta$, excluding $1/4\le r\le3/4$ for sufficiently small $\delta$. At time zero only $r=1$ occurs. At time one $r=\rho<1/4$ occurs. By compactness and uniform noncollapse there is a first time with $r\le1/4$, strictly after zero. The least energy at that time is separated from every preceding least energy.

∎

This example rules out global continuity for the specified minimum. It leaves open the possibility of other continuous selectors.

## 6. Critical sets and distinct spectral levels

The main issue with multiplicity is that a critical configuration can have zero multipliers on some vertices. Rotations of the remaining vertices can then leave the energy stationary along an entire manifold. We resolve this by using every subconfiguration as a separate incidence problem.

**Theorem 6.1 (Generic structure at a fixed shape).** For any fixed $G\in\mathcal G_n$, on an open dense set of smooth embeddings, the marked $Z$ is transverse and $A|_Z$ is Morse–Bott. On each connected component of its critical set the support $S$ of the unique multiplier is constant. Every vertex with label in $S$ is fixed in physical space on that component. Here Morse–Bott means a smooth critical locus with Hessian kernel precisely its tangent space.

**Proof.** Use the marked configuration manifold $P=\mathbb{R}^n\times\mathbb{R}_{>0}\times\operatorname{SO}(n)$. For a label set $S$ of size $s\ge2$, consider the map $\pi_S$ retaining just the physical vertices with those labels. Its image $P_S$ is the positive similarity orbit of the corresponding subconfiguration. The action has a closed stabilizer, and the map to the orbit is a submersion. Concretely two distinct vertices recover scale from their distance and their midpoint then recovers translation once rotation is known. The possible centered, rescaled differences form a compact rotation orbit, a smooth embedded homogeneous space. This gives the smooth orbit structure inside $(\mathbb{R}^n)^s$ and a smooth energy $A_S$ with $A=A_S\circ\pi_S$.

Put $\Phi_S(y)=(f(y_i))_{i\in S}$ on $P_S$. In local coordinates on $P_S$ consider the square system on $P_S\times(\mathbb{R}\setminus0)^s$

$$
\tag{9}

 E_S(y,\mu)=\big(\Phi_S(y), dA_S(y)-D\Phi_S(y)^*\mu\big)=0.
$$

It has $s+\dim P_S$ equations. We impose regularity at zero for this system and for the combined system on $P\times(\mathbb{R}\setminus0)^s$

$$
\tag{10}

 \left(E_S(\pi_S x,\mu), (f(p_j(x)))_{j\notin S}\right)=0,
$$

where $\pi_S x$ in (10) is the ordered tuple of retained points. Use local cotangent frames for the covector equations. At zeros regularity is independent of the chosen frame.

Here is a simultaneous finite-dimensional perturbation proof. In a fixed collar add to $f$ a polynomial of degree at most $4n-1$ times a smooth cutoff identically one on a smaller collar. For sufficiently small coefficients all new zeros lie in the smaller collar. Polynomials of this degree prescribe arbitrary first jets at any $k\le2n$ distinct points. For the $i$th point multiply an affine polynomial by the product of squares of $k-1$ affine functions each vanishing at its own other point and equal to one at point $i$. Adjust the affine factor for the desired value and derivative, then sum over $i$. This uses degree $2k-1$.

The values vary the scalar equations freely. With values held fixed, the gradients at $S$ vary the covector equation by restrictions of arbitrary ambient covectors, since every $\mu_i$ is nonzero and $P_S$ is immersed in the tuple space. These restrictions span $T_y^*P_S$. The remaining scalar equations in (10) use disjoint points. Thus each universal system is transverse, as is the full vertex system. Sard applied to the finitely many parameter projections gives simultaneous regularity for a dense set of perturbations. Noncompact domains pose no problem for Sard, by a countable chart exhaustion. This proves density in every smooth neighborhood.

At any full constrained critical point, the support cannot be empty because $dA\ne0$ on $P$, and cannot be a singleton by translation balance. For its actual support $S$, submersivity of $\pi_S$ identifies the critical equation with (9). Its square linearization is invertible. In particular $D\Phi_S$ is onto and the restricted Hessian on $\Phi_S^{-1}(0)$ is nonsingular by the block calculation of Section 5.

Since the first block of (10) is already regular with kernel $\ker D\pi_S\times\{0\}$, the other vertex equations have surjective derivative on $\ker D\pi_S$. Therefore

$$
\pi_S:Z \longrightarrow \Phi_S^{-1}(0)
$$

is a submersion locally at this completion. To lift a tangent vector, first lift it arbitrarily and then correct the remaining equations by a vertical vector. In local product coordinates the energy is the pullback of a function with a nondegenerate critical point. Its critical set near the given point is exactly the local fiber. Along it the multiplier is the same $\mu$ extended by zeros, by uniqueness. This proves all assertions for a dense set.

For openness, retain finitely many such product neighborhoods covering the compact critical set, shrinking their cores first. Surjectivity of the vertical derivatives is open there. Each retained nondegenerate partial critical point persists uniquely in a smaller chart by the implicit function theorem, with all active multipliers still nonzero. The same local description therefore holds for nearby data on the shrunken neighborhoods. Any sequence of new critical points outside them would limit to an old one by compactness and full regularity, which bounds the multipliers. This proves openness of the asserted local description.

∎

**Example 6.2 (Why the Morse–Bott qualification matters).** Fixing one opposite pair fixes the center, scale and one axis. A critical pair is a binormal, a chord normal at both ends. Its completions have expected dimension $(n-1)(n-2)/2-2(n-1)=(n-1)(n-6)/2$. This is positive for $n>6$ when such regular completions exist. In dimension three every support of two vertices has a one-dimensional rotation stabilizer and four missing equations, so no such critical completions are generic. Any three distinct vertices span an affine plane or more, with zero-dimensional rotation stabilizer in dimension three. Thus generic critical octahedra have full support and are isolated.

**Lemma 6.3 (Strictness by cup product).** Suppose $Z$ is transverse. If $\alpha\beta$ is visible on $Z$ and $\beta$ vanishes on a neighborhood in $Z$ of the critical set at $c_\alpha$, then $c_{\alpha\beta}>c_\alpha$.

**Proof.** Pull all classes back from $F$. If $\alpha$ vanishes on a sublevel, so does $\alpha\beta$. Put $c=c_\alpha$ and choose an open neighborhood $U$ on which $\beta$ vanishes. A downward flow sends $\{A\le c+\epsilon\}$ into the union of $U$ and $\{A<c-\epsilon\}$ for small $\epsilon>0$. For detail, use the negative gradient on compact $Z$, choose a smaller neighborhood of the critical set with closure in $U$, and a fixed short time such that trajectories entering the smaller neighborhood stay in $U$ for the remaining time. Off the smaller neighborhood in a sufficiently narrow closed band the gradient norm has a positive minimum, unless that complement is empty. Choose $2\epsilon$ smaller than the time times the square of this minimum. A trajectory staying outside and in the band must drop by at least $2\epsilon$. The empty complement is immediate.

The lower open set has zero restriction of $\alpha$ since it lies in a closed sublevel strictly below $c$. On the union the product vanishes by the relative cup product for the two open sets. The flow is homotopic to the identity, so the product vanishes on the upper sublevel. For compact subsets vanishing is understood on neighborhoods, which follows here by the open target of the flow. This gives strictness.

∎

**Theorem 6.4 (Distinct critical radii).** For $q=p^h$ odd and a fixed translation-invariant shape as in Section 4, a generic smooth embedded sphere has at least $1+L$ distinct positive critical radii, with $L$ as in Lemma 4.1. The levels are cohomological selectors of actual inscriptions.

**Proof.** In the marked cover, the critical manifold is compact and has finitely many components. No nonidentity translation of the axis labels can preserve a component. Indeed it would preserve the support and permute its fixed physical vertices, impossible because the points are distinct and the translation has no fixed label. Hence over each critical component in the quotient the covering is trivial. For instance choose one component of its inverse image. It maps bijectively and locally diffeomorphically to the component below. The same holds on a small tubular neighborhood by retraction. Every positive-degree class from $BP$ therefore restricts to zero on such a neighborhood.

Take the successive prefixes in Lemma 4.1 starting with $1$. Proposition 3.1 makes them all visible. Apply Lemma 6.3 to each next factor. The $1+L$ strictly increasing energies give distinct radii, irrespective of repeated markings.

∎

For $q=3,5,9$ this gives respectively $2,3,11$ levels. The round sphere explains why genericity matters. More generally, the same strictness proof works for any label group acting freely on the labels whenever one has a visible product of classes from its classifying space. Nonzero Euler class is one sufficient way of supplying that product.

## 7. Cyclic symmetry in composite dimensions

### A fixed slice of Euler characteristic one

**Lemma 7.1.** Suppose an orthogonal transformation $J$ of finite order preserves the embedded sphere and has fixed subspace $V$ of positive dimension. Then $\overline\Omega\cap V$ is a compact smooth domain in $V$, possibly disconnected, of Euler characteristic one.

**Proof.** The bounded side is invariant. At a fixed boundary point the outward unit normal is fixed, hence lies in $V$. This proves regularity of the slice. We give a degree argument for its Euler characteristic.

The closure of the bounded side is contractible. Indeed it is acyclic by Alexander duality. For $n\ge3$, apply van Kampen to the two collar-enlarged sides in $S^n$ with simply connected intersection homotopy equivalent to $S^{n-1}$. Their fundamental groups have trivial free product, so each is trivial. A simply connected acyclic CW space is contractible by Hurewicz and Whitehead, and compact smooth manifolds have CW type. In the plane use the Jordan–Schoenflies theorem. Pushing a collar inwards also gives contractibility of the interior.

Take a smooth field $Y$ on $\overline\Omega$ equal to the outward normal on the boundary and zero off an invariant small collar, using the nearest-point normal times a distance cutoff. It is $J$-equivariant. For small $\tau>0$, $z\mapsto Jz-\tau Y(Jz)$ maps the closure into the interior, by collar coordinates. Its displacement

$$
D_\tau(z)=(I-J)z+\tau Y(Jz)
$$

has degree one at zero on $\Omega$, by contracting the image map in the interior to a point. Write $z=v+w$ in $V\oplus V^\perp$. The first term is invertible on $V^\perp$ with positive determinant, since nonreal eigenvalues pair and the other eigenvalue there is $-1$.

To compute this degree, extend $Y$ smoothly and equivariantly to a neighborhood of the closure and then globally with compact support. For $v\in V$ the perpendicular part of $Y(v)$ vanishes. A uniform derivative bound gives $|Y(Jz)_{V^\perp}|\le C|w|$. Thus for small $\tau$ the perpendicular equation forces $w=0$, also during interpolation of $Y(Jz)$ to $Y(v)$. No boundary zeros arise. Excision to a small product neighborhood of the compact zero set in the interior and the product rule for degree give

$$
1=\deg(Y|_V,\Omega\cap V,0)=\chi(\overline\Omega\cap V)
$$

by Poincaré–Hopf. For excision one may take a relatively compact open neighborhood in the slice of all its zeros and a sufficiently small normal ball. This proof uses contractibility only for a fixed-point degree and imposes no smooth ball parametrization.

∎

**Theorem 7.2 (Cyclic symmetry).** Let $n=kq$, and identify $\mathbb{R}^n$ orthogonally with $k$ copies of $\mathbb{R}^q$. Suppose $\Sigma$ is invariant under cycling the copies. If $q$ is a prime power or $q=1$, there is a regular inscribed crosspolytope with center in the diagonal subspace and the same orthonormal basis used in all $k$ copies. The coordinates may be translated before making the identification.

**Proof.** Write $\iota_j:\mathbb{R}^q\to\mathbb{R}^n$ for inclusion into copy $j$ and $D v=(v,\ldots,v)/\sqrt k$ for the diagonal isometry. For $c=Da$ and $U\in\operatorname{SO}(q)$ impose just

$$
\tag{11}

 f(Da\pm r\iota_1 U e_i)=0,\qquad 1\le i\le q ,
$$

using an invariant defining function. The other copies follow by the given symmetry. For $q>1$ take exactly the label group from Section 4 for $q$, with its simultaneous action on the copies. For $q=1$ the frame group is trivial and $W=0$.

The divided differences at $r=0$, multiplied by $U$, now equal $k^{-1/2}\nabla_a(f\circ D)(a)$. This holds because the gradient of $f$ at a diagonal point is fixed and its projection on the first copy is $1/\sqrt k$ times its diagonal coordinates. The mean is $(f\circ D)(a)$. The positive factor has no effect on boundary degree. The large-radius cutoff in Lemma 2.1 still works because each representative pair has separation $2r$. The bottom degree is one up to orientation by Lemma 7.1 and the Gauss map argument of Proposition 3.1. The remainder of the Euler product is exactly the class for $q$ and is nonzero, with $e(0)=1$ for $q=1$. This proves existence. It also gives the fixed filtered space $C_e$ for this restricted configuration problem. The proof allows the same skew shape in each copy when the smaller Gram matrix has the required group symmetry, since multiplication by its inverse square root cancels in the bottom differences.

∎

#### Dimension six

Every orthogonal involution with three-dimensional eigenspaces of each sign is orthogonally conjugate to $(x,y)\mapsto(y,x)$ on $\mathbb{R}^3\oplus\mathbb{R}^3$. Take $q=3$, $k=2$. There is no convexity, central symmetry or star-shapedness assumption. For example any positive smooth radial function on the unit sphere symmetric in $x,y$ gives such a surface, even if it changes under $(x,y)\mapsto(-x,-y)$. The cyclic case $k=3,q=2$ gives another class in dimension six.

### A loop surviving the loss of symmetry

**Theorem 7.3.** Fix the $3+3$ involution. For an open dense set of its invariant smooth spheres, there is a neighborhood among *unrestricted* smooth spheres in which every member inscribes a regular crosspolytope. In this neighborhood $V(Z)$ for the simultaneous cyclic permutation of the two triples detects a nonzero class from $H^1(BC_3;\mathbb{F}_3)$. Generic members have two distinct selected critical radii. With markings retained, a compact family of inscriptions also survives arbitrary sufficiently small Gram changes.

**Proof.** First make the restricted problem (11) transverse within invariant surfaces. The representative vertices have disjoint free two-point orbits under the involution because $r>0$ and the two physical frames are orthogonal. Values and first jets of invariant perturbations can be prescribed independently at the representatives by choosing bumps there and copying them to their partners. The compactness and Sard argument of Section 2 gives a smooth compact one-manifold. The calculation for $q=3$ makes the cyclic covering nontrivial on some quotient circle. Its lift is a connected threefold cover, a circle of marked inscriptions.

We check full transversality at *every* restricted solution for generic invariant surfaces. Use eigenspace coordinates $V\oplus W_-$, with bases $v_i,w_i$ obtained from the identical frames. The directions are $(v_i,\pm w_i)/\sqrt2$. The involution acts on configurations by the ambient involution combined with interchange of the two triples. Invariant tangent directions consist of translations in $V$, scaling and independent rotations of the two eigenspaces. They contain the tangent directions of (11), so they already map onto the invariant equation subspace. Anti-invariant tangent directions are $y\in W_-$ and skew rotations with off-diagonal block $K:V\to W_-$ and opposite block $-K^t$. At the representatives write the two gradients as $(a_i^\pm,b_i^\pm)$. Up to identifying anti-invariant equation coordinates with the values at the representatives the rows are

$$
\tag{12}

 b_i^\pm\cdot y \pm \frac{r}{\sqrt2}
 \big(b_i^\pm\cdot K v_i-a_i^\pm\cdot K^t w_i\big).
$$

Here is a dimension check for failure of row independence. Fix nonzero projective dependence coefficients on a specified support of $s$ rows meeting $m$ axes. Just the coefficient of $K$ in that dependence takes values in the matrices supported on the union of those $m$ rows and $m$ columns in the chosen bases. It varies onto this space of dimension $d_m=9-(3-m)^2$. Indeed for each active axis choose one row with nonzero coefficient and vary its two gradient vectors freely. One supplies its matrix column and one its row. Along with the six independent value equations this gives a submersion onto $6+d_m$ coordinates in the universal problem. We need not impose the coefficient of $y$ to get an upper bound.

The restricted domain has dimension seven. Including the $s-1$ coefficient parameters gives expected dimension

$$
7+s-1-6-d_m=s-d_m<0
$$

since $s\le 2m$ and $d_m=5,8,9$. By Sard no such dependence occurs generically. To use a finite parameter family for all supports, prescribe first jets on the twelve points by the polynomials in Section 6 and average over the involution with compatible assigned jets. Local matrix frames and projective charts suffice. Absence of rank failure on the compact restricted locus is open. This proves full transversality along the lifted circle.

For clarity, continuation of this circle needs only a neighborhood of it. In the full marked domain take the orthogonal complement of $\ker D\Phi$ along the circle, a rank-twelve bundle with derivative isomorphic to the equation space. It is perpendicular to the circle's tangent. Exponentiate a small disk bundle there. The fiberwise implicit function theorem, compactness and uniqueness give a small graph of solutions over the whole circle for every sufficiently small change of the hypersurface and shape. The graph is embedded by the tubular neighborhood theorem. Choose metrics invariant under the simultaneous $C_3$. At $G=I$ the graph is equivariant by uniqueness even after the physical involution is lost. Its quotient still has a connected cyclic lift, detecting the stated class. For general nearby $G$ only the marked circle is asserted. On each continued circle one may filter its ordinary homology by $A$ and transport by the graph identification. Its extrema need not be full constrained extrema.

Finally the simultaneous cyclic permutation acts freely on labels. For generic unrestricted hypersurfaces Theorem 6.1 and Lemma 6.3 separate $c_1$ from the degree-one selector on the full quotient. This uses the visible class supplied by the loop, even though the ambient prime-power argument for six axes is unavailable.

∎

## 8. Unrestricted data in dimension six

### Two triples and one residual equation

Fix any orthogonal decomposition $\mathbb{R}^6=E_1\oplus E_2$ into three-planes. Use oriented orthonormal bases in the planes separately. Take the quotient by $C_3$ cyclically permuting each triple independently. Thus the frame factor is $F_1\times F_2$, each $F_j=\operatorname{SO}(3)/C_3$. A choice of reference isometries identifies the factors. We use $\mathbb{F}_3$ coefficients.

Use the first seven equations of (2), namely the spatial divided differences and the common mean. Replace its last five equations by the deviations of the three $s_i$ in each block from their own block mean. There are four independent deviations. Let $\Psi$ denote these eleven equations and $Y=\Psi^{-1}(0)$ in $D_0\times F_1\times F_2$. Write

$$
\Delta=\tfrac12(\text{first block mean}-\text{second block mean}).
$$

At a point of $Y$ all six vertex values of $f$ in the first triple of pairs equal $\Delta$, and the six in the other triple equal $-\Delta$. In particular $\Delta=0$ is precisely the missing equation. All zeros of $\Psi$ have $0<r<R$, since above that range at least one endpoint of each pair has value one, forcing the other to have value one if the differences vanish. The bottom face was already excluded. Write $y_j\in H^1(F_j)$ for a class detecting the cyclic covering and $e_j$ for the corresponding Euler class in degree two.

**Theorem 8.1 (A necessary splitting for a counterexample).** For every splitting, $Y$ is compact and $y_1y_2$ restricts nontrivially to $Y$. If $\Sigma$ has no regular inscribed crosspolytope, then for *every* splitting both $Y^+=Y\cap\{\Delta>0\}$ and $Y^-=Y\cap\{\Delta<0\}$ are compact and each detects $y_1y_2$. More precisely their localized Euler numbers paired with $y_1y_2$ are each half the total number in $\mathbb{F}_3$. If $\Psi$ is transverse, each sign then contains a closed orientable surface component of positive genus.

**Proof.** The domain has dimension $7+3+3=13$. The relative class is $u\times e_1 e_2$ by the boundary calculation. Its pairing after multiplication by $y_1y_2$ is nonzero by the dimension-three calculation in both factors. This proves the first assertion by support.

Assume there is no inscription. Then $\Delta$ has no zero on $Y$ and compactness separates the two signs. Pull back the Thom class relative to the complement of $Y$ and split by excision on disjoint neighborhoods of the two compact subsets. Denote the images in relative cohomology by $\eta_\pm$ and the pairings of $\eta_\pm y_1y_2$ with the relative fundamental class by $I_\pm$. These add to the nonzero total.

Move the reference planes and bases by a continuous path in $\operatorname{SO}(6)$ from the identity to the rotation $(v,w)\mapsto(-w,v)$ in the reference coordinates. Keep the centers in physical coordinates. On the common product of the domain and the interval there is still no zero with $\Delta=0$. Excision over this compact family defines two relative classes restricting to the endpoint classes, so the two numbers are unchanged separately. At the final splitting the physical axes are the original ones with the blocks exchanged and one entire block negated, after interchanging the two frame variables. Negation of an axis changes both its direction and its divided difference in the spatial sum, so has no effect. The block interchange preserves the orientation of the two rank-two equation summands, since $(-1)^{2\cdot 2}=1$. It exchanges the signs of $\Delta$. Swapping the frame factors changes orientation by $(-1)^{3\cdot3}=-1$ and changes $y_1y_2$ by another minus sign. Therefore $I_+=I_-$, as asserted. Since two is invertible modulo three, both are nonzero. The supported cup argument applies on each side.

In the transverse case $Y$ is a closed oriented surface, since the domain and equation bundle are oriented. The pairing on each side equals integration of $y_1y_2$ over its zero surface by the Thom construction. A component with nonzero integral must have positive genus, because $H^1(S^2;\mathbb{F}_3)=0$.

∎

#### An exact conditional criterion

If a single splitting has a connected $Y$, or a transverse $Y$ with at most one component carrying nonzero integral of $y_1y_2$, the target theorem holds for that hypersurface. For a transverse splitting, filter the sign components by $A$ as in Section 3. Under the counterexample hypothesis each sign has all three detection levels associated with $1,y_1,y_1y_2$, allowing coincidences. One can instead filter $Y$ by $\Delta$. On a connected $Y$ carrying both signs, continuity would force zero. The equality $I_+=I_-$ does *not* force this connectedness. In particular $2+2=1$ in $\mathbb{F}_3$, so a total count normalized to one is consistent with both signs.

### A geometric obstruction to the two signs

The preceding splitting argument also works for $n=2q$ with $q$ any odd prime power. Use two $q$-planes and two copies of the translation group from Section 4. Let $d=(q-1)(q-2)/2$, and choose $\gamma\in H^d(\operatorname{SO}(q)/P;\mathbb{F}_p)$ with $\int e\gamma\ne0$, possible by Poincaré duality. In place of $y_1y_2$ use $\gamma_1\gamma_2$. The block-reduced equations have rank $2q+1+2(q-1)$ on a domain of dimension $2q+1+2N_q$, where $N_q=q(q-1)/2$. Their difference is $2d$. The exchange sign of the frame factors is $(-1)^{N_q}$ and that of the test classes is $(-1)^d$. They agree because $q-1$ is even. The deviation summands have even rank. All other steps of Theorem 8.1 are unchanged. In particular half the nonzero total pairing would occur on each sign.

**Theorem 8.2 (An existence criterion with no symmetry hypothesis).** Suppose $n=2q$ for an odd prime power $q$. Fix just one orthogonal splitting $E_1\oplus E_2$ into $q$-planes. If no regular crosspolytope with axes grouped along that splitting can have every vertex of its first block strictly inside $\Omega$ and every vertex of its second block strictly outside $\overline\Omega$, then $\Sigma$ inscribes a regular crosspolytope. The conclusion allows any orientation of the frame.

In particular it suffices that some function $g$ with the signs of $\Sigma$ (negative inside, positive outside, zero on the surface) satisfy

$$
\sum_{i=1}^q\big(g(c+ru_i)+g(c-ru_i)\big)
  \ge\
 \sum_{i=1}^q\big(g(c+rw_i)+g(c-rw_i)\big)
$$

for all $c\in\mathbb{R}^{2q}$, $r>0$, and all orthonormal bases $u_i$ of $E_1$ and $w_i$ of $E_2$.

**Proof.** If there were no inscription, the negative sign in the two-block computation would provide exactly the prohibited configuration, since all the first block values are negative and all the others positive. The displayed inequality rules out this sign pattern independently of which defining function was used for the section.

∎

#### A sufficient condition on second derivatives

It suffices that for some real $a$, the function $g(z)-a|z|^2$ be convex along the first summand and concave along the second. Indeed each first pair contributes at least twice the central value after subtracting the quadratic and each second pair contributes at most twice that value. The quadratic contributions cancel. For $C^2$ data the condition reads $D^2_{11}g\ge 2a I$ and $D^2_{22}g\le 2a I$ as quadratic forms, with no mixed derivative condition. One may use

$$
g(x,y)=a(|x|^2+|y|^2)+x^t B y+\ell(x,y)+b(x)-h(y)
$$

for convex $b,h$ and affine $\ell$, provided its negative domain has the required smooth sphere boundary. This permits asymmetric functions of the individual coordinates.

**Example 8.3 (A nonconvex family).** In dimension six use $g(x,y)=|x|^2+|y|^2-1-\tfrac1{100}\log\cosh(20y_1)$. Along each unit ray it is negative for radius less than one, has derivative at least $2r-1/5$ for $r\ge1$, and tends to infinity. Its boundary is a smooth radial sphere. At a point with $y=0$ and $|x|=1$ the tangent second derivative in direction $y_1$ is $2-4=-2$, precluding convexity of the domain. This example satisfies the criterion, as do perturbations adding a small affine function and small terms of the prescribed convex and concave types with sufficiently small first derivatives. To justify the last statement, on $r\le 3/4$ there is a fixed negative margin. On larger radii the radial derivative is at least $13/10$ before perturbation. Small values at the origin and uniformly small first derivatives thus preserve a unique transverse crossing on each ray. Small second derivatives near the displayed point preserve a negative tangent direction at nearby boundary points.

### Two genuine radii on a convex surface

For convex hypersurfaces one can run the splitting argument with every vertex on the actual surface, allowing the two radii to vary. This gives a different filtration with geometric meaning.

**Theorem 8.4 (Two radii and their order).** Let $n=2q$ for an odd prime power $q$ and let $\Sigma$ be the smooth boundary of a convex body. In every prescribed orthogonal $q+q$ splitting there are simultaneous inscriptions with one common center, one positive radius $r_1$ on the first orthonormal basis and one positive radius $r_2$ on the second. The solution set detects $\gamma_1\gamma_2$. If there is no regular inscription in the full space, then for every splitting each of the orders $r_1<r_2$ and $r_1>r_2$ occurs on a compact subset detecting this product.

**Proof.** Place the origin in the interior. For the convex body $K$ use $f(z)=p_K(z)^2-1$ where $p_K(z)=\inf\{t>0:z\in tK\}$ is its gauge. The gauge is convex by convexity of $K$, positive away from zero, and smooth off the origin by transversality of rays to supporting tangent planes. Its square is $C^1$ also at zero, by homogeneity and bounded first derivatives of the gauge on the unit sphere. This regularity suffices for continuous divided differences.

Use variables $c,r_1,r_2$, both radii nonnegative, and the same two frame factors. Evaluate each block at its own radius. Take all $2q$ divided differences expressed in physical coordinates, the two block means and the two mean-zero deviation vectors. Consider the first $2q+2$ components, before the deviations. They cannot vanish simultaneously on any face of a sufficiently large compact center ball times a square of radii. Indeed $f(z)\ge b|z|^2-1$ for some $b>0$, so each mean is at least $b(|c|^2+r_j^2)-1$. If $r_1=0$ and both means are zero, $f(c)=0$ and every pair of the other block attains equality in the supporting-plane inequality at $c$, since the separate tangent-plane errors are nonnegative and sum to zero. The other block's differences therefore give the components of $\nabla f(c)$ on $E_2$, while the collapsed block gives its components on $E_1$. This contradicts $\nabla f(c)\ne0$. The same reasoning treats either face and their corner.

Interpolate $f$ linearly to $|z|^2-1$. Convexity, a uniform quadratic lower bound and the value $-1$ at zero persist. The gradient at level zero cannot vanish, since a critical point of a differentiable convex function is a global minimum. The boundary argument thus holds for the whole homotopy. For the round model the first components are $2c,|c|^2+r_1^2-1,|c|^2+r_2^2-1$, with a unique regular zero at $(0,1,1)$. The relative Euler class is therefore the base generator times $e_1e_2$. The product detection follows as before.

If the radii never agree, separate the supports by the sign of $r_1-r_2$ and move the splitting to its interchange as above. The additional swap of the radius coordinates reverses domain orientation, and the swap of the two means reverses target orientation. The two new signs cancel. The two localized pairings are again equal and nonzero.

∎

The natural shape coordinate here is $\tau=\log(r_1/r_2)$. Its zero level is the requested shape. Filter the two-radius locus by $\tau$ and use $\gamma_1\gamma_2$ for detection. Under the counterexample hypothesis the detection threshold for $\tau$ is strictly negative, as is the threshold for $-\tau$. Compactness gives a gap about zero. Two thresholds on opposite sides do not imply an intermediate level on a disconnected set. This is a concrete point where a stronger continuation principle would have to enter.

### An unrestricted open class in every dimension

**Proposition 8.5.** Every nonspherical ellipsoid in $\mathbb{R}^n$ has a regular crosspolytope inscription transverse for the full vertex equations. All sufficiently small $C^1$ perturbations of the surface and small arbitrary Gram perturbations have inscriptions. This includes $n=6$.

**Proof.** Translate the center to zero and write $f(x)=x^t Qx-1$ with $Q$ positive definite and nonscalar. Subtracting opposite equations gives $c=0$. The remaining equations require $\operatorname{diag}(U^tQU)=\mu\mathbf{1}$, where $\mu=\operatorname{tr}(Q)/n$ and $r^2=1/\mu$. Such a basis exists by induction. Choose a unit vector of Rayleigh quotient $\mu$ by interpolation between extreme eigenvectors, then compress to its perpendicular complement, whose average eigenvalue is still $\mu$.

Join indices $i,j$ when $(U^tQU)_{ij}\ne0$, $i\ne j$. There is at least one edge. If disconnected, mix an index in a component having an edge with an index in another component by a rotation with both sine and cosine nonzero. Their two-by-two block is scalar, so both diagonal entries remain fixed. Old incidences to outside neighbors are retained and copied to the other index, because no outside neighbor was shared. The components merge. Iteration gives a connected graph.

At this basis, infinitesimal coordinate rotations change the diagonal by multiples of $e_i-e_j$ with coefficients twice the corresponding off-diagonal entries. Connectedness gives all mean-zero directions. The center derivative of the differences is invertible by $Q>0$ and the basis condition. The radius derivative supplies the constant mean direction. These give full rank. Restrict to a complementary disk to the kernel and apply the implicit function theorem, or use the nonzero local degree on that disk for small continuous perturbations of the equations retaining the boundary gap.

∎

The exact spectrum for the unperturbed ellipsoid at $G=I$ consists of the single level $n/\operatorname{tr} Q$ in energy. As another check on (8), for a path $Q_t$ of nonscalar matrices the energy derivative is $-n\operatorname{tr}(\dot Q_t)/(\operatorname{tr} Q_t)^2$. The transverse inscription above admits a local continuation even if there are also singular frames. This illustrates why the generic multiplicity conclusion cannot be made for all ellipsoids.

## 9. A zero-free extension in non-prime-power dimensions

It is tempting to seek a more sophisticated obstruction to extending the same boundary values. In this model even the full equivariant extension problem admits a solution. The trivial spatial summand of the divided-difference equations is essential to the argument. The degree method is adapted from Avvakumov and Kudrya [Avvakumov–Kudrya]. Their theorem for the reduced permutation sphere alone has an exception for twice a prime power. We use a larger sphere and keep an entire subsphere fixed.

**Theorem 9.1 (Relative extension).** Let $n$ not be a prime power, $G=I$, and let $H$ be the full orientation-preserving signed permutation group. In the normalized formulation (2), $\mathcal S$ can be deformed through sections, fixed on the boundary, to a nowhere-zero section. This is true for every $\Sigma$. In particular no obstruction depending only on this free equivariant domain, target and boundary map can force a zero.

**Proof.** On the marked cover $\widehat M=D_0\times\operatorname{SO}(n)$ the bundle is the representation

$$
L=\mathbb{R}^{n+1}\oplus W .
$$

The spatial component is invariant under relabelling and $W$ has the unsigned permutation action. This action factors onto the full symmetric group since a sign can correct any permutation determinant. On $\partial\widehat M$ the section has nonzero values in the trivial summand by Lemma 2.1. Normalize to a map into the equator $A_0=S(\mathbb{R}^{n+1})\subset S(L)$.

#### Step 1. A self-map of degree zero fixing $A_0$

For each $1\le j<n$, take the unit vector $w_J$ in the direction $\mathbf{1}_J-(j/n)\mathbf{1}$ for a $j$-element subset $J$ of the labels. Its orbit has size $\binom nj$. The greatest common divisor of these binomial coefficients is one. Indeed if a prime $\ell$ divided all of them, $(1+t)^n=1+t^n$ modulo $\ell$. Writing $n=\ell^a m$ with $\ell\nmid m$, the coefficient of $t^{\ell^a}$ in $(1+t^{\ell^a})^m$ is nonzero, forcing $m=1$. This contradicts the hypothesis.

Choose integers $d_j$ with $1+\sum_j d_j\binom nj=0$. For each of $|d_j|$ copies, take a distinct orbit through a point

$$
p=(s e,\sqrt{1-s^2}\, w_J),\qquad 0<s<1,
$$

using a fixed unit $e$ in the trivial summand and distinct heights. All points are off $A_0$. Choose disjoint small round balls about the orbit points, disjoint from $A_0$ and permuted by the action. At each point the stabilizer fixes a tangent line, obtained by varying $s$.

Start with the identity map of $S(L)$. In exponential coordinates about each $p$, radially pinch the inner half of the ball to $p$, keeping its outer boundary fixed. This equivariant modification is homotopic to the identity. On the inner ball insert a based sphere map taking its boundary to $p$ and of degree $\operatorname{sign}(d_j)$ after collapsing that boundary. Explicitly the open ball is radially diffeomorphic to $T_pS(L)$ and inverse stereographic projection from $p$ identifies the one-point compactification with $S(L)$. This is equivariant for the stabilizer. Precompose with reflection in the hyperplane perpendicular to the fixed tangent line to choose either degree. Extend to translates by conjugation, so both source and target orientation changes cancel. The degree changes by one signed unit per ball, by the relative fundamental class of each inserted sphere. The resulting equivariant $h:S(L)\to S(L)$ fixes $A_0$ pointwise and has degree zero. For $n=6$ the orbit sizes $6,15,20$ already suffice, since $1-6-15+20=0$.

#### Step 2. Relative extension over free cells

Use a finite CW pair for $M$ and its boundary, lifted to the marked cover. For example triangulate the compact smooth quotient frame manifold and use a product CW structure with the disk pair. Cells are free in the cover. Start with the given boundary map and add vertices by choosing one image per orbit of new vertices. At each successive dimension postcompose the map already defined with $h$. This fixes all prescribed boundary values. Since a sphere self-map of degree zero is nullhomotopic as an ordinary map, the attaching map of every new cell now extends. Choose extensions for orbit representatives and translate. The resulting map is continuous by the CW gluing property. Finitely many steps suffice.

Finally rescale the map to have precisely the original boundary norm, for example extending the positive boundary norm using a collar and interpolating to one. Descend to the quotient. Linear interpolation of sections is a homotopy relative to the boundary from $\mathcal S$ to this zero-free section. Only the final section is required to be zero-free.

∎

For comparison, at the primary level each Sylow subgroup has more than one orbit on the axes, since a transitive $p$-group action would have prime-power degree. Hence $W$ has a nonzero fixed vector on restriction to each Sylow subgroup. Transfer kills the integral Euler class, using its orientation local system if necessary, because the subgroup indices have greatest common divisor one. Theorem 9.1 avoids any inference from primary vanishing to unstable vanishing. It constructs the extension itself.

#### Scope of the obstruction

The extension need not come from any one defining function. For example, after undoing (2) on $r>0$, vertex evaluations of an actual surface must agree whenever two configurations use the same physical point. Arbitrary equivariant extensions lack this compatibility. The proof also does not hold the seven spatial and mean equations fixed throughout the interior in dimension six. Thus it does not settle the scalar problem of Section 8 and gives no counterexample hypersurface.



## 10. What remains unresolved

For arbitrary smooth spheres in dimension six, the two-block argument would close if one could preclude the two disjoint sign contributions for at least one splitting. Even for convex bodies, neither equality of the localized pairings nor spectrality of the two radius-ratio thresholds gives a connected component joining them. The jump example prevents inferring continuity of the minimum from compactness. These are gaps in this route. There is no counterexample to the target theorem here.

The theory has no claimed isomorphism with Jordan Floer homology. A further goal is a selector retaining exact spectrality across singular times and incorporating the consistency of vertex evaluations across configurations. The equivariant extension in Section 9 is free to violate that consistency.

## References

- GL1. Greene and Lobb, [Floer Homology and Square Pegs](https://arxiv.org/abs/2404.05179).
- GL2. Greene and Lobb, [Square Pegs Between Two Graphs](https://arxiv.org/abs/2407.07798).
- GL3. Greene and Lobb, [Jordan Curves Inscribe a Positive Measure of Rectangles](https://arxiv.org/abs/2604.17116).
- K1. Karasev, [Inscribing a Regular Crosspolytope](https://arxiv.org/abs/0905.2671).
- K2. Karasev, [Knaster’s Problem for $(\mathbb Z_2)^k$-Symmetric Subsets of the Sphere](https://arxiv.org/abs/0908.3097).
- Volovikov, [A theorem of Bourgin–Yang type for $\mathbb Z_p^n$-action](https://www.mathnet.ru/eng/sm1059), Russian Acad. Sci. Sb. Math. 76 (1993), 361–387, Proposition 3.
- [The Stacks Project, Lemma 10.104.2](https://stacks.math.columbia.edu/tag/02JN), parameters and regular sequences.
- Leclercq and Zapolsky, [Spectral invariants for monotone Lagrangians](https://arxiv.org/abs/1505.07430).
- Oh, [Geometry of generating functions and Lagrangian spectral invariants](https://arxiv.org/abs/1206.4788).
- Asano and Ike, [The Rectifiable Rectangular Peg Problem](https://arxiv.org/abs/2412.21057).
- Schecter and Xu, [Morse theory for Lagrange multipliers and adiabatic limits](https://arxiv.org/abs/1211.3028).
- Weber, [Conley pairs in geometry – Lusternik–Schnirelmann theory and more](https://arxiv.org/abs/1709.05010).
- Franek and Krčál, [On Computability and Triviality of Well Groups](https://arxiv.org/abs/1501.03641).
- Bubenik, de Silva and Scott, [Metrics for generalized persistence modules](https://arxiv.org/abs/1312.3829).
- Avvakumov and Kudrya, [Vanishing of all equivariant obstructions and the mapping degree](https://arxiv.org/abs/1910.12628), especially Lemma 1.3 and Theorem 1.4.
- Yamabe and Yujobo, [On the Continuous Function Defined on a Sphere](https://doi.org/10.18910/4429). Their orthogonal-basis theorem applies to radial data for centrally symmetric star bodies. A variable center couples the directions.
- Matschke, [On the Square Peg Problem and Its Relatives](https://arxiv.org/abs/1001.0186), §5. His edge-length test differs from the frame section studied here.
- Akopyan, Avvakumov and Karasev, [Convex fair partitions into an arbitrary number of pieces](https://arxiv.org/abs/1804.03057). Independent refinement of pieces is unavailable for orthogonal blocks constrained to have a common center.
