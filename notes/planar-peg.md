# Uniform near-regular peg collapse in the plane

## Status

**The planar conjecture remains unresolved.** Write $d=|u_1\cdot u_2|$ for the absolute inner product of the diagonal directions of a rectangle. The question is whether one fixed $\delta\in(0,1/2)$ works for every $\varepsilon>0$. For each $\varepsilon$ we may choose a different smooth bounded disk containing a unit disk, but every inscribed rectangle with $d\le\delta$ must have circumradius $R<\varepsilon$.

### The area law under deformation

Sections 26–29 track a continuously selected action while the boundary moves. The input used there is the spectral invariant of Greene and Lobb, cited in §26. At almost every parameter pair, the derivative with respect to the logarithm $x$ of the directed side ratio is half the area of a selected rectangle. Under an area-preserving motion of the boundary, the other derivative is the integral of the directional strain rate over that same rectangle. Together these give the transport equation (82).

A quantitative consequence in §28 allows unbounded diameters and arbitrarily narrow necks. Suppose a domain contains a disk of radius $\rho$, has area $A$, and $e=A/(\pi\rho^2)-1\le 10^{-4}$. Let $W_*$ be the angular oscillation in (93). If $(9+W_*)e\le(\arcsin\delta)/2$, some allowed rectangle has $R>0.63\rho$. A ray from the disk center meeting the boundary just once suffices for $W_*\le4\pi$. In particular collapse with $A\to\pi$ and inner radius one would force unbounded winding. Section 29 shows why scalar conservation, the triangle inequality and the affine differential identity alone leave the general question open.

### Other obstructions

Sections 14–23 and 25 give restrictions on limits of proposed examples. They assume no upper bound on the lengths of the approximating curves. Set $b=\sqrt{(1+\delta)/(1-\delta)}$, the largest allowed ratio of side lengths.

* **Two convex bodies meeting at a point cannot be the limiting geometry.** More precisely, if the boundaries converge in Hausdorff distance to the union of their boundaries, then some rectangles of side ratio at most $b$ have radii bounded below independently of the index. The bound may depend on the two bodies and on $b$. Section 15 includes tangent contacts and some trees of convex bodies.
* If the limit is a finite network of segments, every convex polygonal loop in it must have two sides on parallel lines of separation $w$ with projected overlap at least $bw$. In particular there can be no triangular loop or square loop.
* On a limiting network with smooth open edges, for all shapes in the open interval except a set of Hausdorff dimension zero, the set of radii for that shape on the network must itself have Hausdorff dimension zero. For straight edges both conclusions become finiteness statements. Equation (52) explains how varying the shape detects rectangles even when the fixed-shape equations are singular.
* The signed count in §18 rules out a convex polygonal outer boundary with any finite collection of sign changes strictly inside it, two separated or nested rectangular outlines, and any finite stack of aligned rectangular bands. Extra segments carrying no change between inside and outside are allowed. The argument keeps track of the direction of the first side as well as the radius, so that even counts can give an obstruction.
* Section 19 extends the signed count for rectangles and stacks to limits covered by countably many regular $C^1$ arcs, allowing also an exceptional set whose length and distance set are null. Neither finite total length nor local finiteness of the covering arcs is necessary.
* Section 20 removes the direction restriction in §17. An odd number of disjoint smooth or polygonal sign-changing outlines rules out collapse when the entire limit is covered by countably many smooth regular arcs. Additional arcs may carry squares of every small radius. The proof varies the angle at the cutoff in a way compatible with cyclic relabeling.
* Section 21 gives a different extension to arbitrary finite-length continua under two measurable conditions. With the same odd model, in the absence of four frequent tangent directions spaced by $\pi/4$, collapse forces the integral of chord multiplicity in (61) to be infinite at almost every sufficiently small radius.
* Section 22 proves the polygonal overlap condition in §14 for every connected limit of finite length, without any hypothesis on signs, chord multiplicities or tangent directions. A triangle, a square or a noncircular ellipse anywhere in such a limit rules out collapse. The proof gives simultaneous crossings along moving families of contacts.
* Section 23 localizes the count to one real analytic strictly convex sign-changing outline, even if the total number of outlines is even. In particular it suffices that the limit has finite length near that outline and that only finitely many points of the outline meet or accumulate other parts of the limit. The proof uses the signed areas swept by a moving right triangle. The circle has its own argument.
* Section 25 handles singular sign-changing zeros on moving families. Regardless of signs, a finite-length limit containing a noncircular analytic strictly convex curve of positive curvature would require a degenerate critical point of its width strictly above its minimum. This rules out all noncircular constant-width examples in this class and ovals with nondegenerate width extrema. Centrally symmetric strictly convex curves with no centered circular arc are excluded already at $C^1$ regularity.

Section 24 works directly with domains between graphs. It permits unbounded horizontal length, arbitrary oscillations in the middle and interior necks of arbitrarily small width. With height bound $H$ and the stated control at the two ends it gives a square of radius at least $(\sqrt{H^2+1/4}-H)/2$. The more general version (71) uses a one-sided test for acute angles at the ends and works for prescribed rectangle shapes.

The unrestricted problem still requires a way to handle arbitrary limiting signs and geometry, including sequences without any common diameter bound.

Sections 11–13 give a quantitative result for **all smooth disks** in the question. A straight crosscut is a segment with endpoints on the boundary and open interior disjoint from it. For a crosscut $J$ inside the disk let $b(J)$ be the smaller of the two separated areas. Outside, let $b(J)$ be the area of the bounded exterior piece cut off. If every square has $R<\varepsilon\le1/64$, there must be a crosscut along a square side with
$$
      0<|J|<\sqrt2\varepsilon,\qquad b(J)>\frac{|J|}{4096\varepsilon}.
$$
Thus the conjecture fails within any class having a uniform upper bound for area divided by length on short cuts in both regions, even if diameters are unbounded.

The main step uses a holomorphic boundary equation. For each angle $\theta$ between directed diagonals, the sum of the signed areas of two opposite boundary arcs can be selected modulo the enclosed area $A$ as one Lipschitz function $a(\theta)$. It goes from $0$ to $A$, stays between $\theta/1024$ and $A-(\pi-\theta)/1024$, and has derivative equal to a squared rectangle radius almost everywhere. In a collapsing sequence $a$ must change by at most $2\varepsilon^2\arcsin\delta$ over the entire interval of allowed angles. Equations (41)–(44) give the precise results and limitations.

Sections 9–10 give separate bounds in terms of outer radius under geometric assumptions. Suppose the boundary is a continuous radial graph with $1\le r(\theta)\le D$ about one center. For each prescribed rectangle shape there is an inscribed rectangle of circumradius
$$
                 R\ge\frac1{256\pi D^2}.
$$
The bound is uniform in the side ratio. If every point of the central unit disk is a star center, then $R\ge1/(40\sqrt D)$. The proof varies the two angles where the boundary is cut into arcs. It also gives a necessary condition on the boundary between the vertices of a small square in (29). These results require no estimates on the derivatives of the radial function.

The strongest collapse result here is that for all sufficiently small $\varepsilon>0$ there is a smooth disk containing a closed unit disk with

$$
             d\le \frac{389}{30\,180\,864}\,\varepsilon^2
             \quad\Longrightarrow\quad R<\varepsilon .
$$

Sections 4–6 prove this and locate the transition to large rectangles for the constructed family. Section 8 contains the exact arithmetic verification.

The matching upper bound on the tolerance in §7 requires additional hypotheses. The signed area estimate in §2 forces a rectangle of radius at least one in the class of §7, where four boundary arcs cross prescribed strips, their alternating signed areas cancel, and their heights near the ends are at most $\varepsilon$. In this class the best tolerance has order $\varepsilon^2$. The inradius condition alone has not been shown to force this geometry.

For a fixed tolerance, §3 gives a separate result. For each $0<\delta<1/3$ one can arrange that every rectangle with $d\le\delta$ has the same side in common. This controls location while leaving the radii large.

The remaining question is whether some other sequence of smooth disks admits collapse with a fixed positive tolerance. The center of the unit disk need not be a star center. Also the outer radii may grow without bound. The crosscut obstruction of §12 allows the ratio of area to length to diverge, and the estimate of §13 allows a nearly constant area on the prescribed interval.

## 1. Coordinates and smoothing

Write $J(x,y)=(-y,x)$. A rectangle in counterclockwise order is

$$
 p,\quad p+v,\quad p+v+\lambda Jv,\quad p+\lambda Jv,\qquad v\ne0,\quad\lambda>0.
$$

Its diagonal directions have absolute inner product

$$
 d=\frac{|1-\lambda^2|}{1+\lambda^2}.
$$

Indeed the two diagonal vectors can be taken as $v+\lambda Jv$ and $v-\lambda Jv$. Conversely two distinct equal diagonals bisecting each other give a rectangle. Hence $d\le\delta$ means $\lambda\in[1/b,b]$, where $b=\sqrt{(1+\delta)/(1-\delta)}$. Starting the list one vertex later replaces $\lambda$ by $1/\lambda$.

In §§3–7 I use smoothings of polygons that preserve the middle portions of straight edges. Here are details to specify precisely what is allowed in the arguments below.

Suppose a simple polygon, oriented counterclockwise, is strictly star-shaped about $z_*$ in the sense that the polar angle about that point runs once around, increasing with strictly positive derivative along every edge, including one-sided derivatives at the vertices. Parametrize by arclength, periodically, and convolve the parametrization with a smooth even nonnegative kernel of mass one supported in a small interval about zero. This leaves each straight part unchanged beyond that interval from its ends. It converges uniformly to the polygon. At a corner the new velocity is a convex combination of the two unit velocities. Its cross product with the position relative to $z_*$, taken in the order position then velocity, stays positive by the strict one-sided inequalities. Thus the angle still increases, with the same winding number. The resulting smooth disk is strictly star-shaped.

For a smooth positive radial boundary function $r(\theta)$ about $z_*$ the closed disk is smoothly diffeomorphic to the closed unit disk. For instance take $0<a<\min r$ and send the polar radius $s$ to $as+\chi(s)(r(\theta)-a)$ at the same angle, where $\chi$ is smooth, nondecreasing, zero near zero and one near one. This is linear near zero and strictly increasing radially. Closed balls strictly in the interior of the original polygon are retained for sufficiently fine smoothings, by uniform convergence and the winding number.

A vanishing sequence of rectangles cannot arise from rounding the corners of a **fixed** such polygon by this method. Around a corner the incoming and outgoing velocities have a common positive projection onto their angle bisector, and the weight of the second velocity increases monotonically. In coordinates along that bisector the rounded arc is therefore a convex or concave graph. Such a graph cannot contain all four vertices of a nondegenerate rectangle. In order of increasing abscissa four points in convex position on a convex graph follow their cyclic order, since they are on the lower hull, and likewise for a concave graph. The first and last pair of consecutive points would give parallel secants on disjoint intervals. Monotonicity of the slopes forces the graph to be affine throughout their span, which is impossible for a rectangle. At an interior point of an edge the claim is immediate. Compactness and injectivity of the original polygon ensure that no distant parameter intervals intervene locally.

## 2. A signed area estimate for four boundary arcs

This result applies to four independently chosen arcs. In particular it can force a large nearly square rectangle without assuming any derivative bounds on the arcs. An exact example at the end shows why the error is quadratic.

### Statement

Use a common origin and identify the $i$th local frame with the plane by $(X,Y)\mapsto J^i(X,Y)$ for $i=0,1,2,3$. Suppose

$$
        b>a>4h>0,\qquad 0\le\eta\le h.
$$

In each local frame let $\gamma_i$ be a smooth simple regular arc crossing the box

$$
                 [a-2h,b+2h]\times[-h,h]
$$

from the left edge to the right edge, with its other points strictly between those edges. In each of the two collars $|X-a|\le 2h$ and $|X-b|\le 2h$ require the entire intersection to be a single smooth graph with $|Y|\le\eta$. The middle of the arc may fold back. For arcs that are graphs throughout, continuity alone suffices, including in the collars.

Let $I_i$ be the integral of $Y\,dX$ along the subarc from the unique crossing at $X=a$ to the one at $X=b$. Thus $I_i=\int_a^b f_i(X)\,dX$ for the graph of $f_i$. Write

$$
                 S=I_0-I_1+I_2-I_3,\qquad D_0=b^2-a^2.
$$

**Theorem.** The four rotated arcs contain, one vertex on each in order, a rectangle of circumradius $R\ge a$ satisfying

$$
                      d\le\frac{|S|+14\eta^2}{D_0}. \tag{A}
$$

More precisely, subtract the center of the rectangle. Write the directions of its first two vertices as angles $\theta$ and $\pi/2+\phi$ in the common frame, with $|\theta|,|\phi|<\pi/4$. Then one can attain

$$
    \left|2\tan\frac{\theta-\phi}{2}-\frac{S}{D_0}\right|
                       \le\frac{14\eta^2}{D_0}. \tag{B}
$$

For example, on a boundary with these four arcs, exclusion for all $R\ge a$ and $d\le\delta$ requires

$$
            |S|+14\eta^2 >
            \frac{2\delta}{1+\sqrt{1-\delta^2}}\,D_0 .
$$

This follows from $|\sin(\theta-\phi)|=d$ and the strict increase of $q/(1+q^2/4)$ for $0\le q<2$. The estimate constrains signed area even when the middle of each arc has large total variation.

### The variational argument

Here is the elementary critical point fact used in the proof. All gradients in this subsection are Euclidean. Let $G(\sigma,w)$ be smooth on $[A,B]\times\mathbb R^N$ with

$$
 G(\sigma,w)=Q(w)+P(\sigma,w),
$$

where $Q$ is a nondegenerate quadratic form and $P$ has bounded first derivatives. Suppose that at the two ends $\sigma=A,B$ all critical points in $w$ have values within $E$ of $H_A,H_B$, respectively. Then at some point of the slab

$$
       G_w=0,\qquad
       \left|G_\sigma-\frac{H_B-H_A}{B-A}\right|
                             \le \frac{2E}{B-A}. \tag{C}
$$

To prove this, subtract the affine interpolant of the two end values, so the target slope becomes zero. Suppose the conclusion fails. All points with $G_w=0$ form a compact set, by invertibility of the Hessian of $Q$ and the derivative bound on $P$. Choose a smooth function $V$ vanishing at both ends with height greater than $E$ at the midpoint $\sigma_0$ and with $|V'|$ strictly below $|G_\sigma|$ wherever $G_w=0$. A tent of sufficiently small excess height, smoothed at the top, suffices. If the critical set were empty the derivative restriction would be vacuous.

Write $\mathbb R^N=W_-\oplus W_+$ for the negative and positive eigenspaces of the Hessian. Starting from the slab over $W_-$ flow down for $G+V$, and starting from the slab over $W_+$ flow up for $G-V$. In either flow multiply the $\sigma$ component of the gradient by $(\sigma-A)(B-\sigma)$ so that the two ends are preserved. The flows exist for all finite times by the linear growth bound. At each time the two deformed slabs intersect on the slice $\sigma=\sigma_0$.

Here are details of this last assertion. For the two initial points $(s,x)\in[A,B]\times W_-$ and $(t,y)\in[A,B]\times W_+$ denote the two images by $(s',x')$ and $(t',y')$, now with $x',y'\in\mathbb R^N$. Seek a zero of

$$
                (s'-\sigma_0,\ t'-\sigma_0,\ x'-y').
$$

At time zero this is the restriction of an invertible affine map. On the ends a zero is impossible. On sufficiently large balls in the two eigenspaces there are no zeros on their lateral boundary at any time. Indeed the positive component of the descending trajectory and the negative component of the ascending one start at zero and stay within distance $\sup|P_w|/\lambda_0$ of zero, where $\lambda_0$ is the smallest absolute eigenvalue of the Hessian of $Q$. This follows by integrating each contracting linear flow with bounded forcing. Conversely the norm of either expanding component increases whenever above that same bound. Thus the two images cannot meet if either initial norm is sufficiently large. If the final map had no zero, its normalization to the sphere would extend over the domain. On the boundary its normalization is homotopic to that of the initial affine map. The latter is a homeomorphism from the boundary of this convex domain to the unit sphere by radial projection from the interior zero. Attaching the homotopy on a collar would extend this homeomorphism to the domain with image in the sphere. Composing with its inverse gives a retraction, contradicting the no-retraction form of the Brouwer fixed point theorem [1].

For any $\xi>0$, after sufficiently long time the descending image of the chosen compact domain has $G+V\le E+\xi$ everywhere. In fact above this level the rate of decrease

$$
                   |G_w|^2+(\sigma-A)(B-\sigma)
                                     |G_\sigma+V'|^2
$$

is bounded away from zero. This follows at infinity from the quadratic part, in the interior from the choice of $V$, and at the two ends from the critical value hypothesis. Likewise the ascending image has $G-V\ge-E-\xi$. At an intersection on the middle slice this would give $V(\sigma_0)\le E+\xi$. Taking $\xi$ small yields the contradiction and proves (C).

The key feature of (C) is that critical points in the intermediate slices need not be unique or form a single continuous branch.

### Turning the critical point into a rectangle

First suppose the arcs are graphs of smooth functions $f_i$ defined on the whole real axis with $|f_i|\le h$. Constant extension and smooth approximation, justified below, suffice for the general graph case. Choose primitives $F_i$ with $F_i'=f_i$. For a folded arc we will instead use a function $F_i(X,\zeta_i)$ with auxiliary variables. It has a nondegenerate quadratic part in those variables plus a function with bounded first derivatives. The equations

$$
                    (F_i)_{\zeta_i}=0,\qquad Y=(F_i)_X
$$

describe precisely the extended arc, with a unique lift to the auxiliary variables at each point of the arc. Along that lift $dF_i=Y\,dX$. A construction is given below. The graph case has no auxiliary variables.

Set $A=a^2,\ B=b^2$ and introduce four real variables $x,y,m,z$ in addition to all the $\zeta_i$. Write $s=\sqrt{\sigma}$ and let $r=\sqrt{\sigma-m^2}$ for $|m|\le h$. Outside that range smoothly replace $m$ under the radical by a bounded function equal to $m$ on $[-h,h]$, with absolute value at most $2h$ and bounded derivative. Define

$$
 \begin{array}{ll}
 X_0=r+z+x,& X_2=r+z-x,\\
 X_1=r-z+y,& X_3=r-z-y,
 \end{array}
$$

and use

$$
               G=\sum_{i=0}^3(-1)^i F_i(X_i,\zeta_i)
                           -2xy-4mz. \tag{D}
$$

The quadratic part is the sum of the signed auxiliary quadratic forms and $-2xy-4mz$. It is nondegenerate, and the rest has bounded first derivatives. At a critical point in all variables except $\sigma$, let $Y_i=(F_i)_X$ and write

$$
             p=(Y_0+Y_2)/2,\qquad q=(Y_1+Y_3)/2,\qquad
             k=(p-q)/2 .
$$

The $x,y,z$ equations respectively give

$$
        y=(Y_0-Y_2)/2,\qquad x=(Y_3-Y_1)/2,\qquad m=(p+q)/2.
$$

Hence $|x|,|y|,|m|,|k|\le h$ and $|m|+|k|\le h$. The radical is unmodified. The $m$ equation and the remaining partial derivative give

$$
                       z=-\frac{mk}{r},\qquad G_\sigma=\frac{2k}{r}. \tag{E}
$$

In particular $r\ge\sqrt{15}\,h$, $|z|\le h^2/(4r)$ and $s-r\le h^2/(s+r)$. Thus every $X_i$ differs from $s$ by less than $2h$. All the contacts are on the original arcs.

In the common frame, subtracting $(x,y)$ from the four points gives

$$
 (r+z,p),\quad J(r-z,q),\quad -(r+z,p),\quad -J(r-z,q).
$$

The squared norms of the first two differ by $4rz+4mk=0$. Both equal $\sigma+z^2+k^2$, so $R\ge a$. In complex notation the two half-diagonals before the quarter-turn are

$$
                 (r+im)(1+ik/r),\qquad (r+im)(1-ik/r).
$$

Consequently their angular difference is $2\arctan(k/r)$. The individual angles have magnitude less than $\pi/4$ by the bounds on $r,z,p,q$. This proves the claimed interpretation of (E).

At $\sigma=a^2$ or $b^2$ let $H_\sigma$ be the alternating sum of the four primitive values on the arcs at $X=s$, using the unique lifts. We have $H_{b^2}-H_{a^2}=S$. The collar bound allows us to replace $h$ by $\eta$ in all the estimates for $x,y,m,k$ at these ends. It gives

$$
 \begin{aligned}
 |G-H_\sigma|
 &\le 4\eta\left(\eta+\frac{\eta^2}{4r}
                         +\frac{\eta^2}{s+r}\right)
                           +2\eta^2+\frac{16\eta^3}{27r}\\
 &\le 7\eta^2 .
 \end{aligned}
$$

Here the primitive differences were integrated on graphs, and the last term uses $4|mz|=4m^2|k|/r\le16\eta^3/(27r)$, since $|m|+|k|\le\eta$. Apply (C) with $E=7\eta^2$ to prove (B). Continuous graphs follow by uniform approximation and compactness, since $R\ge a$ excludes degeneration.


### Auxiliary variables for folded arcs

Here are details to avoid assuming a generating function theorem. Only the elementary fact that a simple polygon admits a triangulation [2] and the Brouwer theorem used in (C) are needed as topological inputs.

Extend the ends of each arc by graphs until they meet the horizontal axis outside the box and continue as horizontal rays. Keep the height bound. It is enough to treat smooth lines obtained by rounding simple polygonal approximations, as follows. Inscribe a sufficiently fine polygon in the given arc and use linear extensions to the axis. The inscribed arc is simple for sufficiently small mesh, by local strict monotonicity in a tangent direction and separation of nonlocal parameter intervals. Round it by convolution of the parametrization at a much smaller scale than the mesh. The rounded curves converge to the given arc with first derivatives on compact subarcs of its interior, including the two sections $X=a,b$. In particular their signed integrals converge. They keep the height bound and the graph and height conditions on the slightly smaller collars $|X-s|\le 3h/2$ for $s=a,b$. These collars suffice because

$$
                 |X_i-s|\le h+\frac{h^2}{4r}+\frac{h^2}{s+r}
                                  <\frac32h .
$$

Thus the estimate passes to the limit, by compactness of the four contacts. For the same reason the endpoint extensions for continuous graphs can be made by constant continuation and convolution.

For completeness, a rounded polygonal line of this type is joined to the horizontal axis by a smooth deformation through embedded lines stationary outside a compact set. One elementary construction is to take the finite polygonal portion between two far horizontal endpoints and join the same endpoints below it by a graph consisting of two segments descending to and rising from a sufficiently low point. The two paths bound a simple polygon. An ear is a triangle of its triangulation with two edges on the boundary. They can be deformed into one another through simple paths fixing the endpoints by sweeping one triangle at a time.

To see this, triangulate and induct on the number of triangles. An ear at a vertex other than the endpoints can be removed by sliding its tip to the midpoint of the opposite edge. This shortens one path, and the step can also be used in reverse. If all ears occur at the endpoints, the paths both have at least two edges, since the two end ears cannot be adjacent in a polygon with more than three vertices. At an endpoint $P$ with neighbors $U,V$ on the respective paths, replace $PU$ by $PVU$ across the ear, keeping the remainder of the first path. Then apply induction to the polygon beyond $VU$ and keep the common segment $PV$ fixed. In the case of a single triangle slide the intermediate vertex straight to the opposite side. For the ear assertion, the graph dual to a triangulation with no added vertices is a tree, so has at least two leaves when it has more than one vertex.

Each elementary deformation uses a fixed subdivision with nonzero lengths, allowing collinear subdivisions at the ends of a step. Parametrize by arclength from the left endpoint on the finite path and continue at unit speed on both rays. Convolution at a common small scale gives smooth embedded lines throughout the finitely many steps. Indeed around a vertex the two velocities have a common positive projection and the convolution keeps that property. Nonadjacent portions stay separated, uniformly by compactness over each step. Subdividing an edge does not affect the arclength parametrization. One may flatten the time parameter at the ends of each step. The rounded lower path is a graph and can be straightened by linear interpolation of its height to zero. If the moving arclength parametrization translates a horizontal tail, reparametrize there to make its labels stationary at infinity. This can be done by interpolating the bounded translation to zero over a sufficiently long horizontal interval with derivative of magnitude less than $1/2$. Reverse the deformation to start at the horizontal axis.

A smooth family of such embeddings $\gamma_t(u)$ can be carried by a planar area-preserving flow. Indeed, prescribe on the line a function $H_t$ with gradient $J\partial_t\gamma_t$. Its values are obtained by integrating
$(J\partial_t\gamma_t)\cdot\partial_u\gamma_t$ in $u$. Extend in short normal coordinates by adding the prescribed normal derivative times the normal coordinate and multiply by a smooth normal cutoff equal to one near zero. The normal neighborhoods can be taken uniformly over the compact time interval, using the straight ends. The primitive may have different constants at the two ends, which causes no difficulty since the function and its spatial derivatives are bounded. The vector field $((H_t)_Y,-(H_t)_X)$ equals $\partial_t\gamma_t$ on the moving line and has zero divergence. Its flow carries the initial line to the desired one and preserves area by the differential equation for the Jacobian determinant.

Subdivide time so that each successive area-preserving map $(x,y)\mapsto(X,Y)$ is uniformly close to the identity in first derivatives and has bounded displacement. The pair $(X,y)$ gives global coordinates since $\partial X/\partial x>1/2$ and the displacement is bounded. The one-form

$$
                      (Y-y)\,dX+(x-X)\,dy
$$

is closed by $dX\wedge dY=dx\wedge dy$, so has a primitive $L(X,y)$ with bounded derivatives of first order. Starting with $F=0$ for the horizontal axis, update the function for each step by introducing two new auxiliary variables $\xi,y$ and putting

$$
       F_{\rm new}(X,\zeta,\xi,y)
              =F(X+\xi,\zeta)-\xi y+L(X,y).
$$

Stationarity in $\zeta,\xi,y$ says that the old point lies on the old line, $y=F_x$ there, and $x=X+\xi=X+L_y$. Moreover $(F_{\rm new})_X=y+L_X=Y$ at that critical point. This gives exactly the new line. Each point has a unique smooth lift along the line by inverting the successive maps. The only new quadratic term is $-\xi y$ and the remainder continues to have bounded first derivatives. This proves all properties used in (D).


### A whole interval of large rectangles

There is a version forcing exact shapes. Let $a<c<b$ and impose the same single-graph and height condition at $c$ as at the two ends. Denote by $S_{ac},S_{cb}$ the two alternating integrals on the successive subintervals. For every $\ell$ satisfying

$$
       \frac{S_{cb}+14\eta^2}{b^2-c^2}<\ell<
       \frac{S_{ac}-14\eta^2}{c^2-a^2} \tag{F}
$$

there is a rectangle on the four arcs with $R\ge a$ and

$$
              2\tan\frac{\theta-\phi}{2}=\ell,\qquad
              d=\frac{|\ell|}{1+\ell^2/4}.
$$

One also has the statement with $(-S_{ac},-S_{cb},-\ell)$ substituted throughout (F). Thus a sufficiently high peak or deep trough in the alternating area as a function of squared radius gives a whole interval of exact shapes. If zero is strictly inside the interval, it gives a square and a neighborhood of its shape.

To prove this, subtract $\ell\sigma$ from $G$ and write $\widehat H_\sigma=H_\sigma-\ell\sigma$. At the middle slice $\sigma=c^2$ all critical values in $w$ are at least $\widehat H_{c^2}-7\eta^2$. By (F) this exceeds the upper bound $\max(\widehat H_{a^2},\widehat H_{b^2})+7\eta^2$ at both ends. If there is no full critical point, flow the negative slab down for the new function as in (C). It eventually lies below any fixed level strictly between the two bounds, on the compact initial domain used there. On the middle slice alone flow the positive plane up in the $w$ variables. Its compact initial part eventually lies above the same level, since on that slice no critical value lies below the upper of the two bounds. The two images must intersect by the same argument, now seeking a zero of $(s'-c^2,x'-y')$ with just the first time coordinate free. This is impossible. The trough case follows by negating the function. The uniform approximation for nonsmooth graphs and the polygonal approximation for folds preserve the strict inequalities, and compactness gives the asserted exact shape in the limit.

For an illustration, take $a=1$, $c=2$, $b=3$, $h=1/8$, and $\eta=0$. Use zero functions on three arms. On arm zero put a triangular tent of height $1/8$ on $[5/4,7/4]$ and its negative translate on $[9/4,11/4]$, and set the function equal to zero elsewhere. Then $S_{ac}=1/32$ and $S_{cb}=-1/32$. The interval in (F) is $(-1/160,1/96)$. Each shape in it is attained at radius at least one.

### The quadratic error cannot in general be removed

Fix $a=1,\ b=2,\ 0<h<1/4$. Set $c=h/2$, $C=h/9$, and in the four local frames take

$$
                 f_0(X)=CX^2,\quad f_1(X)=-c,\quad
                 f_2(X)=-CX^2,\quad f_3(X)=c.
$$

These satisfy the hypotheses with $\eta=h$ and have identically vanishing alternating sum, so $S=0$. For any rectangle with the four indicated contacts in order, vertices one and three are on the vertical line of common abscissa $c$ in the original plane. The other two have coordinates $(X_0,CX_0^2)$ and $(-X_2,CX_2^2)$. Their midpoint gives $X_0-X_2=2c$, and the slope of their diagonal is $C(X_0-X_2)=2Cc$. Consequently every such rectangle satisfies

$$
                  d=\frac{h^2/9}{\sqrt{1+h^4/81}}.
$$

This proves sharpness of the exponent in (A) for the four prescribed arcs. It makes no assertion about rectangles on other portions of a closed curve.


### References for the two topological facts

1. Allen Hatcher, [*Algebraic Topology*](https://pi.math.cornell.edu/~hatcher/AT/AT-doublepage.pdf), Corollary 2.15, on the impossibility of retracting a ball onto its boundary.
2. Jeff Erickson, [*Simple Polygons*](https://jeffe.cs.illinois.edu/teaching/comptop/2023/notes/01-simple-polygons.html), Triangulation Theorem, on decomposing a simple polygon into triangles using its own vertices.

## 3. A fixed interval with one common side

**Proposition.** Given $1<b<\sqrt2$, there is a bounded smooth strictly star-shaped disk $K$ such that its entire set of boundary rectangles of larger-to-smaller side ratio at most $b$ consists, as unordered vertex sets, of

$$
 \{(0,0),(1,0),(1,h),(0,h)\},\qquad 1/b\le h\le b. \tag{1}
$$

One may apply any similarity, in particular a dilation so the disk contains a closed unit ball. The horizontal bottom side stays fixed throughout the family. For example, $b=5/4$ gives $d\le 9/41$ and $4/5\le h\le5/4$.

**Construction.** Set $a=1/b$ and choose

$$
 b<H<2a,\qquad H-a<g<a .
$$

These intervals are nonempty precisely because $b^2<2$. For small $\rho>0$ take the polygon with the following successive vertices, where the first coordinate of the second vertex and the negative of its second coordinate are both $2\rho$.

$$
\begin{array}{rrrr}
 (-\rho,\rho), &(2\rho,-2\rho), &(1-2\rho,-2\rho), &(1+\rho,\rho),\\
 (1,g), &(1,H), &(0,H), &(0,g).
\end{array} \tag{2}
$$

The polygon has a simple boundary. For small $\rho$ the point $(1/2,H/2)$ is strictly to the left of every directed edge, by direct substitution, and the polygon winds once about it. In particular it satisfies the smoothing conditions of §1.

**Proof.** Every rectangle in (1) lies on the polygon. Suppose there are others for a sequence $\rho\downarrow0$. Extract a limit of the ordered vertices. The rectangles cannot shrink to a point. Away from the two limiting bottom corners and the two breakpoints at height $g$ this follows by the line or convex graph argument. At the breakpoints there are only two incident straight pieces. In a fixed small neighborhood of the limiting bottom left corner the successive directions go from the nearly downward direction of the long side, through $(1,-1)$, to the positive horizontal direction. This is a convex graph in bisector coordinates, uniformly for small $\rho$. The right corner is its reflection. Thus the limit is nondegenerate.

The limiting rectangle is on the boundary of $[0,1]\times[0,H]$. We need its elementary classification. If two vertices are on one supporting side, they must be adjacent, since a diagonal would put the other two on opposite sides of that line. The rectangle is then axis-parallel and spans at least one full dimension of the box. If it spans the height its ratio is at least $H>b$, so it must span the width. Otherwise all four sides of the box are used once, in cyclic order. Diagonal vectors have the form $(1,v)$ and $(u,H)$, up to signs, with $|u|\le1$, $|v|\le H$ and $v^2=H^2-1+u^2$. Hence

$$
 d\ge\frac{H\sqrt{H^2-1+u^2}-|u|}{H^2+1}
   \ge \frac{H^2-1}{H^2+1}.
$$

For the second inequality, $H\sqrt{H^2-1+x^2}\ge H^2-1+x$ on $[0,1]$, as squaring reduces it to $(H^2-1)(1-x)^2\ge0$. This case also has ratio at least $H$. We conclude that the limit spans the width and has height $h\in[a,b]$.

The limiting upper pair are at height at least $a>g$. The limiting lower pair are at height at most $H-a<g$. If the lower height is positive, for sufficiently small $\rho$ the two actual lower points are on the two sloping side segments below $g$. Their horizontal separation is strictly greater than one, whereas the upper pair have separation at most one. This contradicts the parallelogram identity.

The lower height must therefore tend to zero. The limiting upper height is then at most $b<H$, so both actual upper vertices lie on the open vertical segments at $x=0,1$. Write the actual lower pair from left to right as $(x,y)$ and $(x+1,z)$, using the equality of opposite sides. Their left-to-right vector is $(1,z-y)$. The upper pair are obtained by adding $\lambda J(1,z-y)$ for some $\lambda\in[a,b]$. Thus

$$
                         x=\lambda(z-y). \tag{3}
$$

If $x>0$, the right point is outside $x=1$, so $0<x\le\rho$ and $z\ge x$ by (2). The left point then has $y=-x$, since $x\le\rho<2\rho$ and its height tends to zero. Equation (3) gives $x\ge2ax>x$, a contradiction. Reflection rules out $x<0$. At $x=0$ the lower points must be exactly $(0,0),(1,0)$. This proves the classification for all sufficiently small $\rho$.

Fix one such $\rho$. All desired contacts are a positive distance along their edges from the vertices of the polygon, uniformly over (1). If additional rectangles appeared under arbitrarily fine smoothing, §1 excludes shrinkage. Their limit must be one of (1), and eventually all four contacts lie on unchanged parts of the four edges. This contradicts the polygonal classification. The desired rectangles themselves persist exactly. This proves the proposition.

**Sharpness for the prescribed family.** The upper endpoint $b=\sqrt2$ is a genuine restriction on (1). If $b\ge\sqrt2$, the two vertical segments at $x=0,1$ containing all heights from $1/b$ through $b$ already carry an additional admissible rectangle. Use the two levels $1/b$ and $2/b$. Their difference is $1/b$ and $2/b\le b$. This argument applies to any set that contains the displayed family.

**Why deleting the two fixed points is insufficient.** There is a useful local test in these coordinates. If the upper contacts are on the two vertical segments, the affine map

$$
                    (x,y)\longmapsto (1+x,y+x/\lambda)
$$

must send the lower left contact to the lower right contact. At the two prescribed contacts the difference between the transported slope and the target slope is $1/\lambda-2$, uniformly separated from zero. Thus a local replacement by sufficiently close graph arcs still has an intersection by the intermediate value theorem. Keeping two points fixed across the whole interval is compatible with stability of the corresponding rectangles.


## 4. A quantitative collapse theorem with a shrinking interval

For a planar curve $\Gamma$ define $M_\Gamma(d_0)$ as the supremum of circumradii of its boundary rectangles with $d\le d_0$, with value zero for an empty set. Put

$$
              \kappa_*=\frac{389}{51328}\simeq 0.00757871 .
$$

**Theorem.** There is a family of bounded smooth strictly star-shaped disks $K_t$ containing a closed unit ball, $t\downarrow0$, for which

$$
 \lim_{t\downarrow0}\frac{M_{\partial K_t}(\kappa t^2)}{t}
       =\frac{9}{1-\kappa/\kappa_*}
                      \qquad(0\le\kappa<\kappa_*), \tag{4}
$$

and the following more precise statement holds at the transition. Put

$$
                \chi=\frac{74993}{20582528},\qquad
                v_c=\chi-\frac{9\kappa_*}{4}
                    =-\frac{1103929}{82330112}.
$$

For each fixed real $v$,

$$
 \lim_{t\downarrow0}M_{\partial K_t}(\kappa_*t^2+v t^3)
 =\begin{cases}
       9\kappa_*/(\chi-v),&v<v_c,\\
       4,&v\ge v_c .
   \end{cases} \tag{5}
$$

In particular at $\kappa=\kappa_*$ the supremum tends to four. For every $\kappa>\kappa_*$ we have $\liminf_{t\downarrow0}M_{\partial K_t}(\kappa t^2)\ge4$ by monotonicity.

Taking $\kappa=\kappa_*/3$, $t=\varepsilon/14$, the right side of (4) is $27/2<14$. Thus the planar collapse conclusion holds for all sufficiently small $\varepsilon$ if the angular tolerance is

$$
                 \delta(\varepsilon)=\frac{\kappa_*}{588}\varepsilon^2 .
$$

More generally any coefficient strictly less than $4\kappa_*/2187$ is available, by taking $t$ slightly below $2\varepsilon/27$ and using monotonicity in the tolerance. This still gives a tolerance tending to zero.

### Polygonal data

This calculation uses a sixteen-edge polygon whose four lobes form a windmill. The coordinates and all verification steps are included here. Set $T=1/t$ and first use unscaled integer-polynomial coordinates. Write $J^i$ for $i$ successive quarter-turns. Define points

$$
\begin{aligned}
 J_i&=J^i(7200T,0),\\
 C_i&=J^i(3200T^2+a_iT,s_iT+g_i),\\
 B_i&=J^i(3200T^2+b_iT,3208T^2+c_iT),\\
 F_i&=J^i(3208T^2+p_iT,l_iT+h_i).
\end{aligned}
$$

Use the following rows in order.

$$
\begin{array}{c|rrrrrrrr}
i&a_i&s_i&g_i&b_i&c_i&p_i&l_i&h_i\\ \hline
0&0&0&200&-1203&-5600&4800&-2807&3300\\
1&800&1600&-3200&-2007&5600&-3200&-1203&3700\\
2&-800&3200&-8000&-2805&-5600&-800&401&-1000\\
3&2000&1600&-2600&396&5600&5600&-1203&1200
\end{array}
$$

The ordered list $A$ has block $(J_i,C_i,B_i,F_{i+1})$ at positions $4i$ through $4i+3$, with indices taken cyclically. Let $D_j=A_{j+1}-A_j$. Divide the coordinates by $800T^2$ to get the physical polygon $\Gamma_t$.

Here is a short check on the geometry. In physical coordinates use $o_t=(0,9t^2/2)$. In the $i$th rotated frame, write $y_i^*$ for the second coordinate of $J^{-i}o_t$ divided by $t^2$. Thus $y_i^*$ takes the four values $9/2,0,-9/2,0$. The lines from $J_i$ to $C_i$ and to $F_i$, extended to the abscissa of $o_t$ in that frame, have respective heights

$$
 -\frac{9s_i}{3200}t^2+O(t^3),\qquad
 -\frac{9l_i}{3208}t^2+O(t^3).
$$

Each $y_i^*$ lies strictly between the two respective coefficients in the indicated order. The two radial pieces have opposite traversal directions, so $o_t$ is strictly to the left of both. The same holds on the other eight pieces by their limiting positions. The angle about $o_t$ therefore increases along every edge. Its total increment tends to $2\pi$, since each block runs in the limit from one coordinate ray to the next through a corner of a $4$ by $4.01$ rectangle, and each radial piece has angular increment tending to zero. The increment is a multiple of $2\pi$, hence equals $2\pi$ for small $t$. This proves simplicity and strict star-shapedness. The closed unit ball about $(2,2)$ is interior by uniform convergence of the parametrized polygons to the walk around the four rotated rectangles. The limiting walk has index one there and stays at least distance two from the center.

## 5. Finite verification for the whole interval

An assignment $e=(e_0,e_1,e_2,e_3)$ puts the four consecutive vertices $p_i$ of a rectangle on the edges numbered $e_i$. We may list the vertices in counterclockwise order around the rectangle, regardless of their order along the polygon. A cyclic shift of the list preserves $d$. Thus we keep just the lexicographically first cyclic shift of each assignment.

One or two supporting edges cannot suffice. Two pairs of adjacent vertices on two lines would require parallel edges with overlapping projections. The only parallel pair is numbered $4,12$ and has disjoint projections, as checked below. Two pairs of opposite vertices would require the supporting segments to cross at both their interior midpoints, impossible by simplicity. No line contains three distinct corners.

Use $\lambda=1+u/T^2$. For every fixed bound on $u$ we have

$$
                      T^2d=|u|+O(T^{-2}) \tag{6}
$$

uniformly. Conversely $d\le\kappa/T^2$ implies $|u|\le\kappa+O(T^{-2})$ for either cyclic labeling, by solving the interval inequality in §1.

The equations in unscaled coordinates are

$$
 p_2-p_1-\lambda J(p_1-p_0)=0,\qquad
 p_3-p_0-\lambda J(p_1-p_0)=0 . \tag{7}
$$

Multiply by $T^2$, substitute $p_i=A_{e_i}+r_iD_{e_i}$, and write the four scalar equations as $M r=b$. Let $D=\det M$, and let $N_i$ replace column $i$ by $b$ in that determinant. The nine polynomials to test are

$$
                   D,\quad (N_i)_{i=0}^3,\quad(D-N_i)_{i=0}^3. \tag{8}
$$

For a solution in the closed unit cube $N_i=D r_i$, including when $D=0$, by determinant multilinearity. Thus **a strictly positive and a strictly negative entry in (8) suffice to reject an assignment**, with no assumption on nonsingularity.

Each expression $Q$ in (8) has degree at most sixteen in $T$. It has degree at most two in $u$, since the $u$ terms in the two vector equations coincide and can be eliminated in the second one by subtraction. This applies also to the replaced-column determinants. Write its leading term as

$$
                   2Q=T^m(A+B u+C u^2)+O(T^{m-1}). \tag{9}
$$

For the zero polynomial use $m=-1$ and three zero coefficients. Give a polynomial the sign of $A$ if $A\ne0$ and

$$
               |A|\ge\kappa_*|B|+\kappa_*^2|C|. \tag{10}
$$

In all other cases mark it undecided. For every fixed $k<\kappa_*$ a decided sign is strict for $|u|\le k$ and sufficiently large $T$, uniformly on that interval. The weak inequality in (10) is sufficient because $k<\kappa_*$.

Call an assignment a junction assignment if there is some $a\in\{0,1,2,3\}$ such that

$$
           e_i-4(a+i)\pmod {16}\ \in\{0,15\}\quad(0\le i<4).
$$

These use one radial edge through each of the four $J_i$. Among assignments using at least three edges, the certificate finds both signs in every case other than a junction assignment. Grouping the rejected assignments by number of edges and sign of the first entry of (8) gives

| Number of edges | Negative | Undecided | Positive |
|---|---:|---:|---:|
| 3 | 2597 | 1 | 2442 |
| 4 | 5428 | 1 | 5475 |

There are sixteen junction assignments in addition. Ten have $m=15$ and six have $m=14$ for the determinant. For each one its leading polynomial in (9) is $A+Bu$ with $A\ne0$ and $|A|\ge\kappa_*|B|$. Equality occurs only for

$$
 e_*=(0,4,7,11),\qquad
 A=3194654720000,\qquad B=421530173440000. \tag{11}
$$

The quotient $A/B$ here is exactly $\kappa_*$. The numbers of assignments sum to $15960=(16^4-16-14\binom{16}{2})/4$ since each unordered pair of letters gives $2^4-2=14$ words that use both letters. The count is by cyclic orbits of size four once at least three letters occur.


## 6. The radius law and loss of exclusion

Measure the edge parameter outward from the relevant $J_i$. Its numerator $U_i$ over $D$ is $N_i$ on a short radial edge ($e_i\equiv0\bmod4$), and $D-N_i$ on a long one ($e_i\equiv3\bmod4$). Put $w_i=4$ or $401/100$ respectively, the limiting lengths. The last coefficient check in §8 is

$$
             2U_i=T^{m-1}\frac{-9Bu}{w_i}+O(T^{m-2}). \tag{12}
$$

Here $m,A,B$ refer to the assignment determinant in (9). All estimates are uniform on compact intervals of $u$. For each $k<\kappa_*$ and $|u|\le k$, (12) gives the signed displacement along the limiting coordinate ray as

$$
 w_i\frac{U_i}{D}=\frac1T\frac{-9Bu}{A+Bu}+O(T^{-2}).
$$

The actual outward edge vector in physical coordinates is the corresponding rotated $(w_i,0)+O(T^{-1})$. The junctions are the four quarter-turns of $(9/T,0)$. Consequently the four vertices are within $O(T^{-2})$ of the quarter-turns of

$$
                 \left(\frac{9}{T}\frac{A}{A+Bu},0\right).
$$

This yields the same estimate for the circumradius. Since $|B/A|\le1/\kappa_*$, (6) proves the upper estimate of (4) for the polygon. At $\kappa=0$ the four junctions attain it. For $0<\kappa<\kappa_*$ take (11) and any fixed $u=-v$ with $0<v<\kappa$. All four outward parameters are then strictly between zero and one for large $T$ by (12). We obtain a genuine rectangle with $d\le\kappa/T^2$. Letting $v$ increase to $\kappa$ proves the lower estimate.

### The transition on the scale $t^3$

Write $\alpha=\kappa_*$ in this subsection. Repeat the sign test (10) with a strict inequality. The certificate leaves exactly one further assignment besides the junction assignments,

$$
                        e'=(0,5,7,11).
$$

All the other rejections hold on $|u|\le\alpha+O(t)$ for small $t$, because a strict leading sign stays strict on a slightly larger interval. For the fifteen junction assignments other than $e_*$, (12) still gives $R=O(t)$ on this interval.

Let $A,B$ be as in (11). For $e_*$ and $e'$ the next coefficients computed in §8 give, respectively,

$$
\begin{aligned}
 e_*\colon\quad
 \frac{2D}{B T^{14}}&=(u+\alpha)+t\,q_1(u)+O(t^2),
     & q_1(-\alpha)&=\chi,\\
 e'\colon\quad
 \frac{2N_1}{B T^{14}}&=-(u+\alpha)+t\,q_2(u)+O(t^2),
     &q_2(-\alpha)&=\frac{9\alpha}{4}-\chi .
\end{aligned} \tag{13}
$$

Here $q_1,q_2$ denote two polynomials. For $e'$ the leading term of $2D$ is $211291999436800 T^{16}$, so $N_1\ge0$ is necessary.

Suppose $d\le\alpha t^2+vt^3$. From (6) we have

$$
              -\alpha-vt+O(t^2)\le u\le\alpha+vt+O(t^2).
$$

For the upper estimate pass to a sequence of rectangles with positive limiting radius. The polygon remains bounded, so we may assume convergence of the vertices. For $e_*$ their limits lie on the four coordinate rays in cyclic order. The limiting square therefore has vertices the quarter-turns of $(r,0)$ for some $0<r\le4$. In particular the first edge parameter tends to $r/4$. By $Dr_0=N_0$, (12) and (13) we obtain $u+\alpha=O(t)$, and then

$$
           \frac{u+\alpha}{t}\longrightarrow
                         \frac{9\alpha}{r}-\chi\ \ge -v. \tag{14}
$$

This gives the upper estimate in (5) for $e_*$. For $e'$ the sign condition on $N_1$ in (13) first gives $u+\alpha=O(t)$ and then $-v\le 9\alpha/4-\chi$, so $v\ge v_c$. The limiting first two vertices now have the forms $(x,0),(-s,4)$ and the other two lie on the negative horizontal and vertical rays. In (7) with $\lambda=1$ the last two vertices must be $(-s-4,4-s-x)$ and $(x-4,-s-x)$. Thus $x=4,s=0$, and the radius tends to four. This completes the upper estimate.

To prove attainment in the limit, take any $0<r<4$. Use $e_*$ and prescribe the first vertex by its physical horizontal coordinate $r$, so $r_0(t)=(r-9t)/(4-9t)$. The equation

$$
 \frac{2}{B T^{14}}\big(D r_0(t)-N_0\big)=0
$$

has left side converging uniformly on bounded $u$ intervals to $(r/4)(u+\alpha)$. The intermediate value theorem gives roots $u_t\to-\alpha$. Indeed we can take roots on a fixed interval about $-\alpha$, where all root limits must coincide. By (12) and (13) these roots satisfy $(u_t+\alpha)/t\to9\alpha/r-\chi$, independently of the restriction on $d$.

These roots yield genuine rectangles. Up to sign $D r_0(t)-N_0$ is the augmented determinant for the three remaining unknowns. In physical coordinates the three coefficient columns at the limiting square are independent. With $p_0=(r,0)$ and $p_1=(0,r_1)$, the second component of $p_2=p_1+J(p_1-p_0)$ determines $r_1$ since it must vanish. The first component of $p_2$ and second component of $p_3$ then fix the remaining two parameters. Independence persists for small $t$, so the vanishing augmented determinant gives a solution depending continuously on the data. All limiting parameters are interior since $0<r<4$. The rectangular contacts thus satisfy

$$
           R\longrightarrow r,\qquad
           d=\alpha t^2+\left(\chi-\frac{9\alpha}{r}\right)t^3+o(t^3).
$$

Every positive $r$ strictly below the right side of (5) qualifies for the proposed tolerance when $t$ is small. Taking the supremum proves the lower estimate for the polygon, including when $v=v_c$.

### Passage to smooth disks

For (5), take any fixed positive $r$ strictly below the proposed limit. The four contacts in the proof eventually stay a fixed positive distance from the ends of their edges. For the lower estimate of (4) at any fixed $0<v<\kappa_*$ their distances from the nearer radial endpoints are asymptotic to positive multiples of $t$. Thus all these rectangles survive unchanged if the smoothing in §1 has arclength support radius at most $t^2$.

At $\kappa=0$ we keep the four junctions, which give a square of radius $9t$. Round each of the four junctions locally so the tip passes through the original $J_i$. Here are details verifying that this can be done while keeping the disk smoothly star-shaped. In coordinates relative to $J_i$, let $x$ run along the angular bisector of the two *outgoing* unit vectors of the incident edges and let $y$ run in its positive perpendicular direction. The two rays form the graph $x=m|y|$ with $m>0$. Smooth this graph by convolution in $y$ at very small scale $\alpha$, initially obtaining $f(y)$. The function is even and convex, is exactly $m|y|$ outside $[-\alpha,\alpha]$, and $f(0)\le m\alpha$. Choose an even smooth cutoff $\psi$ equal to one near zero and zero outside $[-1,1]$. Replace the graph by

$$
                  x=f(y)-f(0)\psi(y/\beta)
$$

with $0<\alpha\ll\beta$ and $\beta$ small for the fixed polygon. This retains the original tip and agrees with the arms beyond the modified neighborhood. Throughout, the derivative lies in $[-m,m]$ up to $O(m\alpha/\beta)$. At the original tip the oriented tangents of slopes $-m,m$ both have strictly positive angular derivative about $o_t$. The cross product test is affine in slope for a graph parametrized by $y$ in its traversal direction. Hence for fixed $t$, sufficiently small $\beta$ and then sufficiently small $\alpha/\beta$ ensure strict positivity for the replacement. The modification can be confined within arclength $t^2$ of the tip on each original edge. The other corners are rounded as in §1. The four junctions now give the exact square on every smoothed curve.

For the upper bound we choose smoothings sufficiently fine for each $t$. For a fixed tolerance and polygon, if the maximal radius rose by some fixed positive amount under arbitrarily fine smoothings, a converging subsequence of centers, radii and unit directions would give a forbidden configuration on the polygon. This uses only the closed inequalities at positive radius. Choose a countable dense sequence of $\kappa$ in $[0,\kappa_*)$ including zero as its first term, and another dense sequence of $v$ in $\mathbb R$. At $t$ require the upper bound by the polygonal supremum plus $t^2$ for the first $\lfloor1/t\rfloor$ entries of each sequence at the tolerances in (4) and (5), ignoring tolerances outside $[0,1)$. Impose also the support restriction given above. There are finitely many conditions for each $t$. Monotonicity in each parameter and continuity of the two proposed limits extend the upper estimates to the whole of both parameter intervals. The lower estimates have already been retained along the same smoothings. This finishes the theorem.


## 7. A sharp rate for a class of smooth disks

The estimate in §2 and the example in §4 give a two-sided conclusion for disks with independently specified geometric data. In particular, the quadratic error survives even if one asks for a bound on *all* boundary rectangles of a disk, including configurations unrelated to the four arcs.

Fix the box parameters

$$
                      a=1,\quad b=2,\quad h=1/8.
$$

For $0<\varepsilon<1/8$ let $\mathcal D_\varepsilon$ consist of all smooth bounded disks containing a closed unit disk whose boundaries contain four arcs as in §2 in some common translated and rotated frame, with

$$
                        \eta\le\varepsilon,\qquad S=0 .
$$

Here and below a smooth disk is an open domain with closure smoothly diffeomorphic to a closed disk. The widths in the interiors of the strips are fixed. Only the two collars on each arc have to be thin. The integral condition is a single equality on the four arcs together.

Define

$$
  \Delta(\varepsilon)=
    \sup_{K\in\mathcal D_\varepsilon}
    \inf\{d(Q): Q\text{ a rectangle on }\partial K,\ R(Q)\ge\varepsilon\}.
$$

The sets for the infima are nonempty by §2. For all sufficiently small $\varepsilon$,

$$
          \frac{\kappa_*}{588}\,\varepsilon^2
                \le \Delta(\varepsilon)
                \le \frac{14}{3}\,\varepsilon^2 . \tag{15}
$$

The upper bound follows immediately from (A), since the rectangle provided there has radius at least one. For the lower bound take $t=\varepsilon/14$ in §4. I check the exact equality $S=0$, since merely having $S\to0$ would not give the asserted example.

Use the four edges from $J_i$ to $C_i$. In their respective local frames they lie on the graphs

$$
 Y=m_i(X-9t),\qquad
 m_i=\frac{t(s_i+g_i t)}{3200+(a_i-7200)t}.
$$

The table gives

$$
 \sum_{i=0}^3(-1)^i m_i=\frac{t^2}{16}+O(t^3),\qquad
                      m_0-m_2=-t+O(t^2).
$$

For example, the first-order coefficients in the four slopes are $0,1/2,1,1/2$. The second-order coefficient of each is $g_i/3200-s_i(a_i-7200)/3200^2$. Shift the common origin to $(u,0)$, without rotating the axes. Then the new four local heights at $X$ are

$$
 m_0(X+u-9t),\quad m_1(X-9t)+u,\quad
 m_2(X-u-9t),\quad m_3(X-9t)-u.
$$

Consequently the signed area on $[1,2]$ vanishes exactly if we take

$$
 u=-\frac{(3/2-9t)\sum_i(-1)^i m_i}{m_0-m_2}
       =\frac{3t}{32}+O(t^2).
$$

On the whole extended interval $[3/4,9/4]$ all four heights are bounded by $3t<\varepsilon$ for small $t$. The indicated subsegments are a fixed distance from the corners and are unchanged by the smoothing. This puts the constructed disks in $\mathcal D_\varepsilon$. By (4) every rectangle with $d\le(\kappa_*/588)\varepsilon^2$ has radius strictly below $\varepsilon$ for small $\varepsilon$. This proves (15).

The same two orders hold if the condition $S=0$ is relaxed to $|S|\le C\varepsilon^2$ for a fixed $C\ge0$, with upper coefficient $(14+C)/3$. A related consequence does not require any area cancellation in advance. For a putative sequence with a fixed $\delta>0$ and these strip dimensions, if the collar heights tend to zero then every such choice of four arcs must satisfy

$$
             \liminf |S|\ \ge\ \frac{6\delta}{1+\sqrt{1-\delta^2}}.
$$

Neither the existence of these strips nor a bound on their alternating signed area follows here from the inradius assumption alone. This is the scope of the rate result.

## 8. Exact verification in Python

All arithmetic here is integer or rational. The large value of $T$ is a means of recording polynomial coefficients. It does not approximate the shape interval by sampling.

For $Q$ in (8), put $f_j=Q(T,j)$ for $j=0,1,-1$. By degree at most two in $u$, the three polynomials in $T$ given by

$$
             2f_0,\qquad f_1-f_{-1},\qquad f_1+f_{-1}-2f_0
$$

are exactly the coefficients of $1,u,u^2$ in $2Q$. Here $f_1$ and $f_{-1}$ involve $T^2+1$ and $T^2-1$ in the scaled columns of (7).

For clarity, define the norm of an integer polynomial in $T$ to be the sum of the absolute values of its coefficients. The table in §4 bounds each coordinate norm by $30000$. This bounds every edge coordinate norm by $60000$. At each interpolation value the entries of the four columns and the summed right side have norm below $10^6$, since each column component uses at most two coordinate terms multiplied by $T^2$ or $T^2+j$. Submultiplicativity and the 24 determinant terms bound each determinant by $24\cdot10^{24}$. Even after differences and interpolation the norms are less than $10^{28}$. The same bound suffices for the dot and cross products.

With $T=10^{60}$, the total contribution of all powers below $T^m$ is less than $10^{-32}T^m$ for $m\ge1$. Thus zero tests are exact and signs are eventual signs. When the three coefficient polynomials are not all zero, the largest degree $m$ is the largest integer $m\ge0$ for which $T^m$ is at most twice the largest absolute evaluated value. Rounding each value divided by $T^m$ to the nearest integer gives the three leading coefficients in (9). For any specified degree $k$ one can similarly round after division by $T^k$ and take the centered residue modulo $T$ to remove higher powers. The function `coeff` uses this for (13). The determinant formula expands in minors of the first two and last two columns.

The following script runs in standard Python 3 with assertions enabled. It prints the two rational coefficients in (13), the assignment counts and the data in (11).


```python
"""Exact integer certificate for the quadratic threshold in the planar notes."""
from bisect import bisect_right
from collections import Counter
from itertools import product
from fractions import Fraction

T = 10**60
powers = [T**k for k in range(18)]
H, L = 389, 51328
rows = [
    (   0,    0,   200, -1203, -5600,  4800, -2807,  3300),
    ( 800, 1600, -3200, -2007,  5600, -3200, -1203,  3700),
    (-800, 3200, -8000, -2805, -5600,  -800,   401, -1000),
    (2000, 1600, -2600,   396,  5600,  5600, -1203,  1200),
]

def rotate(x, y, k):
    for _ in range(k):
        x, y = -y, x
    return x, y

def sub(u, v):
    return u[0]-v[0], u[1]-v[1]

J, C, B, F = [], [], [], []
for i, (a,s,g,b,c,p,l,h) in enumerate(rows):
    J.append(rotate(7200*T, 0, i))
    C.append(rotate(3200*T*T+a*T, s*T+g, i))
    B.append(rotate(3200*T*T+b*T, 3208*T*T+c*T, i))
    F.append(rotate(3208*T*T+p*T, l*T+h, i))

A = [q for i in range(4) for q in (J[i],C[i],B[i],F[(i+1)%4])]
D = [sub(A[(j+1)%16], A[j]) for j in range(16)]

def cross(x, y):
    return x[0]*y[1]-x[1]*y[0]

def dot(x, y):
    return x[0]*y[0]+x[1]*y[1]

parallel = [(i,j) for i in range(16) for j in range(i+1,16)
            if cross(D[i], D[j]) == 0]
assert parallel == [(4,12)]
assert all(dot(D[4], sub(A[i], A[4])) < 0 for i in (12,13))

def col(i, z, v):
    x,y = z
    w = T*T
    if i == 0: return (-v*y,v*x,-w*x-v*y,v*x-w*y)
    if i == 1: return (v*y-w*x,-v*x-w*y,v*y,-v*x)
    if i == 2: return (w*x,w*y,0,0)
    return (0,0,w*x,w*y)

def pairs(a,b):
    return (a[0]*b[1]-a[1]*b[0],a[0]*b[2]-a[2]*b[0],
            a[0]*b[3]-a[3]*b[0],a[1]*b[2]-a[2]*b[1],
            a[1]*b[3]-a[3]*b[1],a[2]*b[3]-a[3]*b[2])

def det(M):
    u,w = pairs(*M[:2]),pairs(*M[2:])
    return (u[0]*w[5]-u[1]*w[4]+u[2]*w[3]
            +u[3]*w[2]-u[4]*w[1]+u[5]*w[0])

def forms(e,u):
    v = T*T+u
    M = [col(i,D[j],v) for i,j in enumerate(e)]
    rhs = tuple(-sum(r) for r in zip(*(col(i,A[j],v)
                                      for i,j in enumerate(e))))
    d = det(M)
    f = [det(M[:i]+[rhs]+M[i+1:]) for i in range(4)]
    return [d]+f+[d-q for q in f]

def leading(f0,fp,fm):
    v = (2*f0,fp-fm,fp+fm-2*f0)
    r = bisect_right(powers, 2*max(map(abs,v)))-1
    if r == -1: return (-1,0,0,0)
    assert r <= 16
    m = powers[r]
    return (r,)+tuple((x+m//2)//m for x in v)

def sign(z):
    _,a,b,c = z
    if a == 0 or abs(a)*L*L < H*(L*abs(b)+H*abs(c)): return 0
    return 1 if a>0 else -1

def strictsign(z):
    _,a,b,c = z
    if abs(a)*L*L <= H*(L*abs(b)+H*abs(c)): return 0
    return 1 if a>0 else -1

def coeff(e,i,k):
    w = powers[k]
    def digit(u):
        n = (forms(e,u)[i] + w//2)//w
        return (n + T//2)%T - T//2
    a,b,c = (digit(u) for u in (0,1,-1))
    return 2*a,b-c,b+c-2*a

def atroot(f):
    a,b,c = f
    return a-b*alpha+c*alpha**2

hits = Counter()
exceptions = []
critical = []
for e in product(range(16), repeat=4):
    k = len(set(e))
    if k < 3 or any(e > e[i:]+e[:i] for i in range(1,4)): continue
    V = [leading(*z) for z in zip(*(forms(e,u) for u in (0,1,-1)))]
    special = any(all((j-4*(a+i))%16 in (0,15) for i,j in enumerate(e))
                  for a in range(4))
    if not special:
        s = list(map(sign,V))
        assert min(s)==-1 and max(s)==1
        ss = list(map(strictsign,V))
        if min(ss) != -1 or max(ss) != 1:
            exceptions.append(e)
            assert V[0] == (16,211291999436800,0,0)
            assert V[2] == (14,-3194654720000,-421530173440000,0)
        hits[k,s[0]] += 1
        continue
    r,a,b,c = V[0]
    assert r in (14,15) and c==0 and sign(V[0])!=0
    if abs(a)*L==abs(b)*H: critical.append((e,a,b))
    for i,j in enumerate(e):
        rev = j%4==3
        m,f,g,h = V[1+i+4*rev]
        assert m < r
        if m < r-1: f,g,h = 0,0,0
        assert f==h==0 and (401 if rev else 400)*g == -900*b
    hits['J',r] += 1

assert critical == [((0,4,7,11),3194654720000,421530173440000)]
assert hits == {(3,-1):2597, (3,0):1, (3,1):2442, (4,-1):5428,
                (4,0):1, (4,1):5475, ('J',14):6, ('J',15):10}
assert exceptions == [(0,5,7,11)]
alpha = Fraction(H,L)
e0,A0,B0 = critical[0]
assert coeff(e0,0,14) == (A0,B0,0)
chi = atroot(coeff(e0,0,13))/B0
end = atroot(coeff(exceptions[0],2,13))/B0
assert chi == Fraction(74993,20582528)
assert end == 9*alpha/4 - chi > 0
print(chi,end)
print(hits)
print(critical)
```


## 9. Rotating two cuts independently

Here is a different way of using the variational idea. It gives a lower bound for each shape on a whole class of closed curves, without specifying any four contact arcs. The star center in this result matters.

**Theorem.** Let $D\ge1$. Suppose $\Gamma$ is a radial graph about the origin,

$$
       \Gamma=\{r(\theta)(\cos\theta,\sin\theta):\theta\in\mathbb R\},
       \qquad 1\le r\le D,
$$

where $r$ is continuous and $2\pi$-periodic. For every $\lambda\ge1$, the curve contains a rectangle of longer-to-shorter side ratio $\lambda$ and circumradius

$$
                        R\ \ge\ \frac{\sqrt{1+\lambda^2}}{256\pi\lambda D^2}\ \ge\ \frac1{256\pi D^2}. \tag{16}
$$

In particular the bound holds for squares. The numerical constant is chosen for convenience. No restriction on the angular derivatives or total variation of $r$ is needed. A Hausdorff limit of such graphs, with the same origin and bounds, also has this property. Thus radial segments that arise at jumps in a limit cause no exception.

The proof gives a little more. For a smooth radial function put $A=\frac12\int_0^{2\pi}r^2$. The oriented area of a sector from $p$ to $q$ on the curve is $\frac12\int_{\arg p}^{\arg q}r^2$, taken modulo $A$ when no choice of angular interval is specified. We obtain consecutive rectangle vertices $p_0,p_1,p_2,p_3$, with $p_0p_1$ a shorter side, for which the sum of the two sectors from $p_0$ to $p_1$ and from $p_2$ to $p_3$ has a representative between

$$
                 L=\frac1{256\lambda}
      \qquad\text{and}\qquad
                 A-U,\quad U=\frac1{32}. \tag{17}
$$

To deduce (16), put $q=R/\sqrt{1+\lambda^2}$. Both pairs in these two sectors have separation $2q$. If $q<1$, each pair has smaller angular separation at most $2\arcsin q\le\pi q$. Indeed if two points have radii $r_1,r_2\ge1$ and angular separation $\beta\in[0,\pi]$, their squared distance is
$$
             (r_1-r_2)^2+4r_1r_2\sin^2(\beta/2)\ge4\sin^2(\beta/2).
$$
Each sector area therefore has a representative of magnitude at most $\pi D^2 q/2$. The sum has distance at least $L$ from $A\mathbb Z$ by (17), since $U>L$. Thus $\pi D^2q\ge L$, which proves (16). For $q\ge1$ it is automatic. The factor $1/\lambda$ in (17) is offset by measuring the two shorter sides here.

Smooth periodic convolution preserves $[1,D]$. Uniform approximation and compactness of the vertices for each fixed $\lambda$ now prove the continuous version. The same compactness proves the limit assertion. In particular, consider a smooth disk star-shaped about the origin with all boundary radii in $[1,D]$. For a positively oriented arclength parametrization $p(s)$ of period $T$, lift its argument to $\theta(s)$ with $\theta(T)-\theta(0)=2\pi$. At every point the vector $-p(s)$ points into the closed interior tangent half-plane, by star-shapedness. Thus $\det(p,p')\ge0$ and $\theta'\ge0$. Replace $\theta(s)$ by
$$
          (1-t)\theta(s)+t\big(\theta(0)+2\pi s/T\big)
$$
while keeping the radii fixed. For $0<t<1$ this gives a smooth radial graph. As $t\downarrow0$ the boundaries converge uniformly, so (16) holds also for this disk.

### The reason for the two parameters

Cut the curve at two radial directions and continue each piece at both ends by the outward rays of the cuts. This gives two lines in the topological sense. A variational problem on the lines is easier to set up than one on a circle. It has an unwelcome feature, since some vertices might land on the added rays. Varying both cut angles detects these vertices. Stationarity requires cancellation of the excesses of squared radii separately on each ray. A line meets a nondegenerate rectangle in at most two of its vertices, so the required cancellation is impossible for distinct contacts on a ray.

One has to justify finding a stationary point with both angles free. The ends of the parameter space correspond to the two rays merging. The key is to keep the variational value separated from zero and from the full area $A$ in that limit. The proof below does this with two families of test points and the no-retraction argument of §2.

### The lines and their primitives

It suffices to consider smooth $r$. Rotate the frame by $\alpha$ and put

$$
 -\frac\pi2<\omega<\frac\pi2,\qquad
 \tau=\tan\omega,\qquad \sigma=\cos\omega .
$$

In that frame the right and left cuts have arguments $\omega$ and $\pi-\omega$. In the original plane their arguments are $\alpha+\omega$ and $\alpha+\pi-\omega$. The two cut rays together lie on $Y=\tau|X|$. The upper line $T$ follows the arc in the sector from the right cut counterclockwise to the left cut and uses both outward extensions. The lower line $B$ uses the complementary arc and the same extensions. Both lines are oriented from the left end to the right end. Thus their parts on the original curve are traversed clockwise on $T$ and counterclockwise on $B$. On the entire lines we have

$$
                        Y_T\ge\tau|X_T|,\qquad
                        Y_B\le\tau|X_B|. \tag{18}
$$

First restrict $|\omega|\le\omega_0<\pi/2$. We round the four junctions at a common arbitrarily small scale. As in §2 we represent each of the resulting smooth lines by a function

$$
 F_j(X,\zeta)=\tau\Phi(X)+Q_j(\zeta)+P_j(X,\zeta;\alpha,\omega),
                       \qquad j=B,T. \tag{19}
$$

Here $\Phi'$ is a smooth version of $|X|$ agreeing with it for $|X|\ge1$, $Q_j$ is a fixed nondegenerate quadratic form, and $P_j$ and its first derivatives are bounded for each fixed rounding. Dependence on $\alpha$ is periodic. On $F_{j,\zeta}=0$, the pair $(X,F_{j,X})$ runs through the line with a unique lift of each point. For $\zeta$ bounded and $X$ sufficiently far out either end, $P_j$ is a constant in $(X,\zeta)$ on that end. Constants may depend on the parameters. Details of this representation and of passage through the corners are given below.

We will use subscripts on $p_i=(X_i,Y_i)$ for the four contacts. Define

$$
 \begin{array}{ll}
 X_0=x-a+\lambda b,& X_1=x+a+\lambda b,\\
 X_2=x+a-\lambda b,& X_3=x-a-\lambda b .
 \end{array}
$$

Give each point its own auxiliary variables $\zeta_i$, with $j_i=B$ for $i=0,1$ and $j_i=T$ for $i=2,3$. The function is

$$
 S=\sum_{i=0}^3(-1)^i F_{j_i}(X_i,\zeta_i)
                         -2\lambda(a^2-b^2). \tag{20}
$$

At any point stationary in all the auxiliary variables write $Y_i=F_{j_i,X}(X_i,\zeta_i)$. The three further derivatives are

$$
 \begin{aligned}
 S_x&=Y_0-Y_1+Y_2-Y_3,\\
 S_a&=-Y_0-Y_1+Y_2+Y_3-4\lambda a,\\
 S_b&=\lambda(Y_0-Y_1-Y_2+Y_3+4b).
 \end{aligned} \tag{21}
$$

Their vanishing is equivalent to

$$
 p_1-p_0=2(a,b),\qquad p_3-p_0=2\lambda(-b,a),
                  \qquad p_2=p_1+p_3-p_0.
$$

Thus either the four points form the specified rectangle or they coincide. In the first case $R=\sqrt{1+\lambda^2}\sqrt{a^2+b^2}$. In the second case $S=0$ by uniqueness of the lift on each line.

For points stationary in these variables the value has a simple geometric form. With the integrals taken along the respective lines, in the indicated directions,

$$
 S=\frac12\int_{p_0}^{p_1}(X\,dY-Y\,dX)
            +\frac12\int_{p_2}^{p_3}(X\,dY-Y\,dX). \tag{22}
$$

Indeed $dF_j=Y\,dX$ along its lifted line. The two differences of primitives in (20) give integrals of $-Y\,dX$. Since $-Y\,dX=(X\,dY-Y\,dX)/2-d(XY)/2$, the endpoint contribution is
$$
              \frac12\sum_i(-1)^i X_iY_i=2\lambda(a^2-b^2).
$$
This cancels the quadratic term in (20). In the unrounded limit the outward rays contribute zero. We use signed angular intervals along the specified arcs, so there is no ambiguity by a multiple of $A$ in (22).

### Variations at the cuts

For the unrounded lines write $e_i=0$ at an original contact. On a ray put $e_i=(|p_i|^2-r_{\rm cut}^2)/2$, where $r_{\rm cut}$ is the radius of the point where the ray starts. Set

$$
             E_R=\sum_{p_i\text{ on right ray}}(-1)^i e_i,
 \qquad      E_L=\sum_{p_i\text{ on left ray}}(-1)^i e_i.
$$

At a limit of points stationary in the ordinary variables $x,a,b,\zeta_i$, the angular partial derivatives for the rounded functions converge to

$$
                         S_\alpha=E_R+E_L,\qquad
                         S_\omega=E_R-E_L. \tag{23}
$$

To see this, on a line parametrized by $u$ the partial derivative $F_v$ with respect to an external parameter $v$, evaluated along the lift, satisfies

$$
                   \frac{d}{du}F_v=Y_vX_u-X_vY_u.
$$

This follows by differentiating the primitive along the line and subtracting $YX_v$. On the part of the line from the original curve, changing $\alpha$ rotates the physical curve in the moving frame with velocity $(Y,-X)$, up to reparametrization. The right side is $-(|p|^2/2)_u$. Changing $\omega$ is tangential there. On the rays changing $\alpha$ is tangential, and changing $\omega$ rotates the right ray positively and the left one negatively. At an original contact the resulting $\alpha$ term is $-|p_i|^2/2$ up to an additive constant per line. At an extended contact it is $-r_{\rm cut}^2/2$ up to that same constant. The alternating sum of $|p_i|^2$ vanishes for a rectangle, and both constants cancel in pairs. This proves (23), including its signs.

Consequently a limiting stationary point of nonzero value with both angles free has only genuine contacts. On a ray a single positive excess cannot cancel. Two positive excesses could cancel only at the same radius, hence at the same point. Three distinct vertices cannot be collinear.

There is also an endpoint observation requiring only $S_\alpha=0$. As $\omega\to\pi/2$, any such limiting configurations have their values approaching the set $\{0,A,-A\}$. First, all vertices stay bounded for a fixed curve, even as the angle tends to this endpoint. Otherwise scale by the largest radius of a vertex. The limit lies on one ray including the origin, so is degenerate. All vertices would then escape to infinity together and lie on the two rays. Their union is the graph of a convex function and cannot carry a rectangle, by §1. For the bounded configurations, in the limit the two upper contacts are on the same ray, at or beyond its starting radius $r_0$. The corresponding limiting excesses are $(|p_i|^2-r_0^2)/2$ even at the starting point. If a limiting rectangle were nondegenerate, neither lower contact could be on this ray, as that would give three collinear vertices. Their excesses would therefore vanish. The equality $S_\alpha=0$ would make the two upper radii equal, also impossible. All four points must coincide. The sector integral over the shrinking arc tends to zero. On the complementary arc, coincident limiting contacts give a signed angular interval tending to zero or to a full turn in either direction. This proves the observation. At $-\pi/2$ the roles of the two arcs interchange, and the union of the rays is a concave graph. The argument is unchanged.

Choose $\omega_0$ sufficiently near $\pi/2$ that for the two endpoint angles $\pm\omega_0$ there are no such unrounded configurations with $S\in[L/2,A-U/2]$. We can and will move it still closer when required. For this fixed choice, the rounded problems have no critical points of the restrictions to the two endpoints in $[L,A-U]$ for all sufficiently fine roundings. This follows by the same compactness and (23).


### Two test families

We give the details that locate the critical value in (17). All flows below are applied to a fixed smooth rounding. Bounds on the time of a flow or the size of the auxiliary variables may depend on that rounding. The levels $L,U$ do not.

Let $W$ be the direct sum of the four auxiliary spaces, and let $W_-$ be the negative eigenspace of the signed quadratic form $\sum(-1)^i Q_{j_i}$ on $W$. The diagonal subspace
$$
             Z=\{\zeta_0=\zeta_1,\ \zeta_2=\zeta_3\}
$$
is complementary to $W_-$. Indeed it has half the dimension of $W$, the signed form vanishes on it, and the positive and negative indices are equal.

We use the following elementary flow observation. For a restriction of $S$ to free variables $w$, the vector field $\pm S_w/\sqrt{1+|S_w|^2}$ has speed at most one. In a closed interval of levels on which $|S_w|$ is bounded below by a positive constant, its flow moves the value in the chosen direction at a uniformly positive rate. In finite time it moves every starting value in that interval past the target end, provided the gradient bound holds including that end. The flows are continuous in any further fixed parameters.

**The descending family.** Start with
$$
            \omega=0,\qquad b=0,\qquad
            (\alpha,x,a,\zeta)\in\mathbb R^3\times W_- .
$$
Here $\alpha$ is lifted to the real line. On this set $S$ is bounded above by (19), since $\tau=0$. We first lower its values to at most $A-2U$, using the restricted descending flow in $x,a,\zeta$ with $\alpha$ fixed and allowing $\zeta$ to move in the full space.

For this purpose examine the unrounded restricted critical points. The $x,a$ equations at $b=0$ give
$$
       Y_3-Y_0=Y_2-Y_1=2\lambda a,\qquad
       X_3=X_0=x-a,\quad X_2=X_1=x+a .
$$
Since the top heights are nonnegative and the bottom heights nonpositive, $a\ge0$. The endpoint products again cancel the quadratic term by the two height equations, so the value equals the sum of the two signed sector areas, allowing zero contributions from the rays. A value greater than $A-1/8$ would require the two arcs used to miss total angular length less than $1/4$, since $r\ge1$. More explicitly, the bottom arguments are taken in $[\pi,2\pi]$ and the upper ones in $[0,\pi]$. Each integral is bounded by that of the entire corresponding semicircle. If either interval runs backwards, its deficit alone is at least $\pi/2$. Otherwise the bound on the total omitted area gives the claimed bound on omitted angles.

Thus both left contacts have to be within angle $1/4$ of the negative horizontal axis, and both right contacts within that angle of the positive axis. In particular $x-a<0<x+a$. Each of the two height differences is bounded above by twice the absolute abscissa times $\tan(1/4)$. Adding the inequalities yields
$$
                     4\lambda a\le4a\tan(1/4),
$$
which is impossible. Hence all restricted critical values are at most $A-1/8$.

The strict margin persists under sufficiently fine rounding, by compactness. Indeed a restricted critical point has bounded heights, so $a$ is bounded. If $|x|$ tends to infinity both pairs are on one horizontal tail and the value is zero. The gradient bound needed for the flow, including at infinity, is justified below. This produces the descending test family of values at most $A-2U$.

**The ascending family.** Put
$$
                   u=\frac1{32\lambda},\qquad
                   \sigma_*=\frac14.
$$
The unprepared family has $\alpha=0$, $\zeta\in Z$, $b\in\mathbb R$, and one parameter passing from $-\omega_0$ to $\omega_0$. Outside a pause at $\omega=0$ set
$$
                   x=-\operatorname{sgn}(\omega)\lambda b.
$$
During the pause interpolate $x$ from $\lambda b$ to $-\lambda b$. We can parametrize this interval by $s\in[-1,1]$ with $\omega$ increasing on either side of the pause, and equal to zero on the whole pause. We start with $a=0$, where (20) on $Z$ is exactly $2\lambda b^2$. We shall raise $a$ to $u$, moving the auxiliary variables. Then we apply a further ascent near the endpoint angles. Our targets are
$$
           S\ge 2L\ \text{everywhere},\qquad
           S\ge A-U/2\ \text{at both ends}. \tag{24}
$$

First consider $\omega>0$. The lower abscissae are $-a,a$ and the upper ones are $-2\lambda b\pm a$. At any auxiliary critical point of the unrounded model, the height part of $S_a$ is nonnegative by (18) and
$$
             |-2\lambda b+a|+|-2\lambda b-a|\ge 2a .
$$
Moreover for $0\le a\le\sigma/4$ the two lower heights are at most $-\sqrt{1-a^2}$. In fact the lower rays start at absolute abscissa at least $\sigma$, and a point of radius at least one with $|X|\le \sigma/4$ in the lower sector must lie below the horizontal axis. For $\omega<0$ reflection in that axis and exchange of the upper and lower lines gives the same inequalities. During the pause at $\omega=0$ the height part is nonnegative, and for $|b|\le1/(8\lambda)$ all four abscissae have magnitude at most $2\lambda|b|+u\le9/32$, so there is again a positive gap.

Consequently, for $\sigma\ge\sigma_*$, along a suitable motion of the auxiliary variables as $a$ increases from $0$ to $u$ we can arrange
$$
   \frac{dS}{da}\ge -4\lambda a-L,\qquad
   \frac{dS}{da}\ge 1-4\lambda a-L
            \quad\text{if }a\le\sigma/4,\ |b|\le1/(8\lambda). \tag{25}
$$
Here the estimates are for the rounded functions. We explain the motion, since critical points of an individual auxiliary function need not vary continuously. First restrict $b$ to a compact interval. At auxiliary critical points the estimates just proved for the unrounded model hold with room for the error $L$ after fine rounding. This follows from the uniform convergence of the parametrized lines. For the stronger estimate the unrounded height sum is strictly greater than one. The same bounds with error $L$ hold on a neighborhood where $|S_\zeta|$ is sufficiently small. The neighborhood can be taken uniformly since the invertible quadratic part bounds $\zeta$ whenever $|S_\zeta|$ is bounded. Away from this neighborhood, move by
$$
               \frac{d\zeta}{da}=
                    M\frac{S_\zeta}{\sqrt{1+|S_\zeta|^2}}.
$$
Taking $M$ large increases the total derivative enough for both inequalities. On the neighborhood this extra contribution is nonnegative.

For precision concerning uniformity, the unrounded height comparisons at auxiliary critical points pass to the rounded ones with a uniform error on the whole real $b$ axis. The lines change only on a compact set and the function $Y-\tau|X|$ is uniformly continuous there for the fixed angle range. The stronger comparison only uses $|b|\le1/(8\lambda)$. After fixing the rounding one may choose the compact $b$ interval as large as needed. Outside a sufficiently large such interval no motion is required for the lower bound on the final value. Indeed for all $\zeta$ the derivative $S_a$ is bounded below by a constant depending on the rounding, by (19) and the same absolute value inequality, since $\Phi'-|X|$ is bounded. The starting value $2\lambda b^2$ then suffices. Taper the nonnegative coefficient $M$ to zero in this last region. The motion has bounded displacement. It can be applied for every angle, even where $\sigma<\sigma_*$ and we have not required (25).

For $\sigma\ge\sigma_*$, integration yields, for $|b|\le1/(8\lambda)$,
$$
            S\ge \min(u,\sigma/4)-2\lambda u^2-Lu > 4L,
$$
using $\sigma_*/4>u$. For $|b|>1/(8\lambda)$, the starting value is at least $1/(32\lambda)=u$, so the weaker estimate gives the same bound whenever (25) is imposed. Here $2\lambda u^2=u/16$ and $4L=u/2$. Choose the large-$b$ cutoff so that beyond it the final value also exceeds $4L$.

It remains to prepare the ends. Where $0<\sigma\le\sigma_*$ and $\omega>0$, fix $x=-\lambda b$, $a=u$ and consider critical points in $b,\zeta$ on this restriction. At such a point
$$
                   Y_2-Y_3=2b.
$$
Use $H_B=(Y_0+Y_1)/2$ and $H_T=(Y_2+Y_3)/2$. Write $A_{01}$ and $A_{23}$ for the two signed sector integrals in (22), defined here even though we only imposed restricted stationarity. Integration of the primitives in (20), using $X_0=-u$, $X_1=u$ and $Y_2-Y_3=2b$, gives
$$
                S=A_{01}+A_{23}+u(H_T-H_B)-2\lambda u^2.
$$
Indeed the product contribution from the upper pair is $uH_T-2\lambda b^2$, canceling the $b^2$ term. In the unrounded model $H_T\ge \tau u\ge H_B$ by (18). The lower sector is traversed positively since the lower contacts have abscissae $-u$ and $u$. The upper one also has nonnegative signed area, because
$$
              X_2Y_3-X_3Y_2=2uH_T+4\lambda b^2>0
$$
and the upper angular interval has length less than $\pi$.

If both lower heights are nonpositive, both are at most $-\sqrt{1-u^2}$. Thus $S\ge u\sqrt{1-u^2}-2\lambda u^2>4L$. If either lower height is positive, the angle traversed from $p_0$ to $p_1$ along the lower sector is at least $\pi/2-\arcsin u$. In fact a positive-height point with abscissa $-u$ is within $\arcsin u$ of the positive vertical direction on the left, and a positive-height point with abscissa $u$ is equally close on the right. The arc between the two lower contacts goes through the negative vertical direction. Hence $A_{01}\ge(\pi/2-\arcsin u)/2$, again giving $S>4L$.

We need a higher bound at the two endpoints. For $\sigma$ sufficiently small we have $D\sigma<u$ and $\tau u>D$. If $b>0$, then $X_3=-u-2\lambda b<-D\sigma$, hence $Y_3=\tau(u+2\lambda b)$. But
$$
                  Y_2\le \max(D,\tau|u-2\lambda b|)<Y_3 ,
$$
which is impossible. The case $b<0$ exchanges the two upper heights. Thus $b=0$ and both upper contacts are on the extensions. If both lower contacts are also on the extensions, $S=A-2\lambda u^2$. Otherwise $H_B\le(\tau u+D)/2$, so
$$
                    S\ge\frac{u}{2}(\tau u-D)-2\lambda u^2.
$$
As $\sigma\to0$ this last bound tends to infinity, while $2\lambda u^2=1/(512\lambda)<U/4$. Choose $\omega_0$ close enough to $\pi/2$ that at both endpoints all these values exceed $A-U/4$. The same reasoning applies to the negative end by reflection in the horizontal axis, reversing the labels $0,1,2,3$ to $3,2,1,0$ and sending $b$ to $-b$. These estimates, with arbitrarily small losses, hold for the rounded functions by compactness.

Apply the restricted ascending flow in $b,\zeta$, updating $x$ by the given formula, for a sufficiently long time. Use full time for $\sigma\le\sigma_*$, tapering continuously to zero before $\sigma=2\sigma_*$. The value cannot decrease where the flow is tapered. On the smaller range all points start with a uniform lower bound by the bound on $S_a$ used above. The critical value estimates and the flow observation therefore give (24).


### Intersection and the free critical point

The prepared families must intersect. More precisely the intersection persists after any further bounded deformation of the descending family inside the angle range that does not increase its value. To check this, use the difference of the coordinates $(\alpha,\omega,x,a,b,\zeta)$ on the two families. Its domain has equal dimension to its target since $W_-\oplus Z=W$. During preparation the two $\omega$ coordinates cannot agree at an endpoint of the ascending family. During the further deformation an intersection there is impossible by (24) and the upper bound $A-2U$.

There is also no intersection at infinity during any of these finite bounded deformations. Indeed equality would bound the initial ascending $b$ because the descending family started with $b=0$. Hence the initial ascending $x$ is bounded. Equality then bounds the initial descending $x,a,\alpha$ and the two initial auxiliary vectors by complementarity of $W_-$ and $Z$. We may consequently use large compact balls for the unbounded parameters. Before preparation the difference map has nonzero degree at zero. To see this directly, replace $\omega(s)$ by the linear interpolation of its endpoint values and the ascending initial $x$ by zero. No boundary zero arises, and the result is an invertible linear map with its unique zero in the interior. The no-retraction argument of (C) in §2 now gives the intersection.

Suppose there is no full critical point with value in $[L,A-U]$. Use the descending gradient of (20) in all the variables, multiplying its $\omega$ component by $\omega_0^2-\omega^2$ and dividing the vector by $\sqrt{1+|\nabla S|^2}$. This keeps the angle range fixed and gives bounded speed. The rate of decrease is bounded below by a positive constant on $[L,A-U]$. On bounded sets this follows from the assumed absence of critical points and the endpoint observation, using periodicity in $\alpha$. The justification at infinity is given just below. Thus we can lower the entire descending family to $S\le L$, contradicting (24) and the intersection. This gives a full critical point. Passing to the unrounded limit by (22)–(23) gives a genuine rectangle with (17).

### Compactness details for the flows

All statements in this paragraph concern a fixed rounding and the compact angle range, with $\alpha$ taken modulo $2\pi$ for estimates. In the main descending flow put $v=(x,a,b,\zeta)$ and $M=1+|v|$. If the rate of decrease tends to zero along an unbounded sequence, then $S_v=o(M)$ since $|\nabla S|=O(M^2)$ by (19). The auxiliary equations give $\zeta=o(M)$. Take a limit after dividing $x,a,b$ by $M$. The heights divided by $M$ agree in the limit with $\tau|X_i/M|$. Equations (21) therefore give a possibly degenerate rectangle on the graph of $\tau|X|$. Such a rectangle must be degenerate by §1. Hence $a,b=o(M)$ and $|x|/M\to1$.

In this last regime all auxiliary remainders in (19) are on a common end for each repeated line. In particular the two constants per line cancel. As justified below, it suffices that $|X_i|$ dominate $1+|\zeta|$. Since $\Phi$ is a signed quadratic plus a constant on either far end, (20) there reduces to
$$
       -2\lambda(a^2-b^2)-4\lambda\,\tau\,\operatorname{sgn}(x)\,ab
                           +\sum_i(-1)^i Q_{j_i}(\zeta_i). \tag{26}
$$
The quadratic form in $a,b,\zeta$ is uniformly nondegenerate. Its ordinary gradient in these variables has norm at least a positive constant times $N=|(a,b,\zeta)|$. The full gradient has norm at most $C(N+N^2)$. Thus the normalized rate of decrease is at least $c N^2/(1+N+N^2)$. It cannot tend to zero at a positive level bounded away from zero. This proves the main flow assertion.

For the preliminary descent with $\omega=b=0$, vanishing restricted gradient at infinity requires bounded $\zeta$ and bounded $a$, since the height terms in (21) are bounded there. If $|x|\to\infty$, (26) shows that the value tends to zero. For the preliminary ascent with $x=-\lambda b$, $a=u$ and $\omega>0$, vanishing restricted gradient requires bounded $\zeta$. The difference $Y_2-Y_3$ is bounded even for large $b$, since $X_2-X_3=2u$ and the same term $\tau|X|$ governs both heights up to a bounded error. The $b$ derivative therefore requires bounded $b$. Reflection treats the other end. These are the remaining gradient bounds used above.

### Construction of (19) and the limit through corners

Here are details ensuring that the two-parameter family really has the smooth representations and limit properties used above. Parametrize the parts on the original curve on $0\le v\le1$ by linear interpolation of the arguments, from $\pi-\omega$ to $\omega$ on $T$ and from $\pi-\omega$ to $2\pi+\omega$ on $B$, with radial function $r(\alpha+\theta)$. On the tails continue the endpoint radii linearly outward at unit speed. These are piecewise smooth proper embeddings with corners at the two fixed parameter values. Convolution in $v$ with an even kernel of small support gives smooth embeddings uniformly over the compact parameter range. The one-sided tangent directions have a common strictly positive projection at each corner since an angular tangent has nonzero angular component and a ray is radial. Away from the corners use smooth convergence, local injectivity and separation on compact portions. The straight tails are unchanged away from the joins.

The same statements apply throughout a deformation that starts with the unit circle cut at $\omega=0$, changes $\omega$ and interpolates the radial function from $1$ to $r$ through positive radii. One can take the deformation parameters to be $t\omega$ and $(1-t)+tr$ for $0\le t\le1$. At each stage subtract from the vertical coordinate the graph $\tan(t\omega)\Phi'(X)$. This gives horizontal ends and is an area-preserving shear. At the beginning the two rounded semicircular lines are graphs, since their abscissae have positive derivative after rounding. They can first be reached from the horizontal axis by linear interpolation of the heights. Normalize the parametrizations far out on the horizontal ends to be stationary, as in §2. Here the speeds on those ends before normalization can also depend on the parameters. One may use $X$ itself as the new parameter there, since the abscissa is affine with uniformly positive slope on each end. For example match the constant unit speed on both far ends to a positive speed on the compact middle portion by smoothly interpolating the parameter changes with positive derivative on sufficiently long transition intervals.

This is a smooth compact family of deformations of embedded horizontal-ended lines, periodic in $\alpha$. Carry it by the area-preserving flows from §2. For the present application one can arrange that the generating Hamiltonians are constant on each far vertical half-plane, possibly with different constants on the two sides. Indeed the prescribed derivative on the stationary ends is zero. In the normal-extension construction of §2 first subtract a smooth background function of $X$ with the prescribed constant values on the ends, extend the residual value and normal derivative with compact support, and then add back the background. All choices can be made smoothly in the parameters. The resulting Hamiltonians and their first derivatives in parameters and space are bounded, and the flows are identity for $|X|$ sufficiently large.

In each small time step the primitive of $(Y-y)\,dX+(x-X)\,dy$ used in §2 has bounded first derivatives in all variables and is bounded itself. For instance, normalize it to zero on the far left. One obtains its values by integrating $Y-y$ horizontally over an interval of uniformly bounded effective length. The integrand and its parameter derivatives vanish outside a fixed strip in $X$ and are uniformly bounded. The primitive is constant in both space variables on each far end. The updates $F_{\rm new}=F(X+\xi,\zeta)-\xi y+L_{\rm step}(X,y)$ therefore give the quadratic form plus bounded remainder claimed in (19). Each evaluation of a step primitive uses an abscissa equal to $X$ plus a sum of auxiliary coordinates. Thus all step primitives are constant in the space variables at one and the same end whenever $|X|>C(1+|\zeta|)$. Undoing the final shear adds precisely $\tau\Phi(X)$. This proves (19) with the tail property required for (26).

Finally the integrals in (22) and the parameter variation formula preceding (23) pass to the piecewise smooth lines. On compact parameter intervals the position, parameter derivatives and one-sided velocities are bounded uniformly before and after convolution. Away from the two joins the derivatives converge, and the contribution of intervals of vanishing length about the joins tends to zero. Boundary terms are continuous there. For fixed $\omega_0$ the contacts of stationary rectangles with positive value stay bounded independently of fine rounding. Otherwise division by the largest radius again gives a degenerate configuration on the two-ray graph, and eventually all four points would lie on the unchanged rays. For the preliminary flows the corresponding boundedness follows from the height and abscissa comparisons in their proofs. No uniform estimate on the number of time steps or the size of auxiliary variables as the smoothing scale tends to zero is needed. This completes the proof.

### Consequence for the conjecture

Consider squares, so $\lambda=1$. There is an intrinsic consequence of (17) before using the largest radius $D$. At least one of the two pairs in (22) has a shorter angular interval whose sector area is at least $1/512$. Indeed, if both areas were smaller then the sum of the signed short-interval representatives would lie strictly between $-L$ and $L$, contradicting (17) modulo $A$. This also passes to continuous positive radial graphs by uniform approximation. Thus if all squares have radius less than $\varepsilon<1$, some angular interval of length at most $\pi\varepsilon/\sqrt2$ must carry sector area at least $1/512$. A uniform bound $\int_0^{2\pi}r^{2p}\,d\theta\le M$ with any $p>1$ already rules out collapse by Hölder's inequality. The shorter interval $I$ just found must satisfy
$$
          \frac1{256}\le\int_I r^2\,d\theta
                    \le M^{1/p}(\pi R/\sqrt2)^{1-1/p}
$$
when $R<1$. In particular some square has
$$
                 R\ge\frac{\sqrt2}{\pi}\,256^{-p/(p-1)}M^{-1/(p-1)} .
$$
For $R\ge1$ this bound holds automatically, since $M\ge2\pi$.

In the original units, if the radial graph lies between concentric circles of radii $\rho$ and $D_{\rm out}$, the guaranteed radius is at least
$$
                  \frac{\rho^3}{256\pi D_{\rm out}^2}.
$$
For example, a sequence of such domains with $\rho=1$ and every square of radius below $\varepsilon$ would require $D_{\rm out}>\big(\sqrt2/(256\pi\varepsilon)\big)^{1/2}$. The center used to measure $\rho$ must be a star center. A domain can be star-shaped about a point very close to its boundary while containing a unit disk elsewhere. The theorem also allows the radius bound to tend to zero when the outer radii grow. These two issues prevent it from settling the planar conjecture.



## 10. Subtracting the two chord triangles

The square estimate of §9 uses absolute areas of sectors. The two sectors can also be measured relative to their chords. This gives information about what a collapsing boundary would have to do between the vertices. There is a stronger estimate when the whole inner disk consists of star centers.

**Proposition.** Let a continuous radial graph satisfy $1\le r\le D$. Suppose the closed region $K$ it bounds contains the segment $[z,p]$ for every $|z|\le1$ and $p\in K$. Then for every prescribed side ratio $\lambda\ge1$ the boundary contains a rectangle with

$$
                   R\ge\frac1{40\sqrt D}. \tag{27}
$$

In particular, for collapse at radius $\varepsilon$ one needs $D>1/(1600\varepsilon^2)$ in this class. Rescaling the bound to a disk of star centers of radius $\rho$ and outer radius $D_{\rm out}$ gives $R\ge\rho^{3/2}/(40\sqrt{D_{\rm out}})$.

To see why the radial graph hypothesis is automatic for such a region, intersect each ray with the compact region and let $r$ be its last radius. All smaller positive radii are interior, since a convex combination of the endpoint with the open disk gives an open disk about each intermediate point. This also shows lower semicontinuity of $r$. Upper semicontinuity follows from compactness.

### An area identity

Use the rectangle from (17), which passes to continuous graphs by uniform approximation. In more detail, the exponential of $2\pi i$ times the sum of the two signed sector areas divided by $A$ depends continuously on the radii and endpoints under this approximation. The closed interval condition modulo $A$ therefore persists. Write
$$
               \ell=|p_1-p_0|=|p_3-p_2|
                    =\frac{2R}{\sqrt{1+\lambda^2}}.
$$
For two points $p,q$ with $|p-q|=\ell\le1/8$, take the shorter angular interval from $p$ to $q$. Let $B(p,q)$ be its signed sector area less $\det(p,q)/2$. The latter is the signed area of the triangle with third vertex at the origin. Thus $B(p,q)$ is the integral of half the difference of squared radii between the arc and the chord, using that angular interval. This formula applies even if the arc crosses the chord.

Since the two sides are oppositely directed, the sum of the two determinants is independent of the choice of origin. Translating $p_0$ to zero gives
$$
        \det(p_0,p_1)+\det(p_2,p_3)=\lambda\ell^2.
$$
Consequently (17) implies
$$
 \frac1{256\lambda}\le
    \left|\frac{\lambda\ell^2}2+B(p_0,p_1)+B(p_2,p_3)\right|. \tag{28}
$$
Only the centered inner disk and the radial graph assumption have been used so far.

### Using a disk of star centers

We claim that $|B(p,q)|\le m\ell^2$, with $m=\min(|p|,|q|)$. Interchange the two points if needed to make $p$ the nearer one. Use orthonormal coordinates in which $p=(m,0)$ and $q$ has nonnegative second coordinate. In the right half-plane, write the arc as
$$
       (X,Y)=\frac{(1,t)}{h(t)},\qquad
        0\le t\le b=\frac{Y_q}{X_q}\le\frac{\ell}{m-\ell}
                            \le \frac{8\ell}{7m}.
$$
The case $b=0$ is immediate. The two star centers $(0,1)$ and $(0,-1)$ give
$$
                        |h(t)-h(s)|\le |t-s|.
$$
Indeed from $(1,s)/h(s)$ move toward $(0,1)$ if $t>s$ and toward $(0,-1)$ otherwise. At slope $t$ the resulting line segment reaches abscissa $1/(h(s)+|t-s|)$. The radial boundary reaches at least as far. Now exchange $s$ and $t$.

The analogous function $h_c$ for the chord is the linear interpolant of $h$ at $0,b$, as one sees from the equation of a straight line. Both functions are at least $1/m-b\ge6/(7m)$, and
$$
 |h(t)-h_c(t)|\le (1-t/b)t+(t/b)(b-t)=\frac{2t(b-t)}b.
$$
In these coordinates $r^2\,d\theta=dt/h(t)^2$. Applying the mean value theorem to $x\mapsto 1/(2x^2)$ yields
$$
      |B(p,q)|\le \left(\frac{7m}{6}\right)^3\frac{b^2}{3}
                        \le \frac{56}{81}m\ell^2\le m\ell^2.
$$
For $\ell\le1/8$, (28) now gives
$$
 \begin{aligned}
     \frac1{256\lambda}&\le (2D+\lambda/2)\ell^2,\\
     R^2&\ge \frac{1+\lambda^2}{1024\lambda(2D+\lambda/2)}
                     \ge \frac1{1536D}.
 \end{aligned}
$$
The last step uses $2\lambda/(1+\lambda^2)\le1$ and $D\ge1$. If $\ell>1/8$, already $R>\sqrt2/16$. This proves (27).

### A necessary excursion of the boundary

There is a consequence of (28) even for a single star center. For the rectangle furnished by §9 suppose $R\le1/32$. Then $\lambda\ell^2/2\le 2R^2/\lambda\le1/(512\lambda)$. At least one of the two shorter sides therefore satisfies $|B(p,q)|\ge1/(1024\lambda)$. On its shorter angular interval let $H$ be the maximum absolute difference between the boundary radius and the radius on the chord in the same direction. Then
$$
                       H(3+H)\ge\frac1{2048R}. \tag{29}
$$
Indeed the angular length is at most $2\ell/m$ by the distance estimate of §9 scaled by $m$. The chord radius is at most $m+\ell$. Thus
$$
      |B(p,q)|\le \frac{\ell}m H(2m+2\ell+H)\le\ell H(3+H).
$$
Use $\lambda\ell\le2R$ to get (29). If every point in the unit disk is a star center, the bound $h\ge6/(7m)$ above shows the boundary radius on this interval is at most $(7m/6)\sqrt{1+b^2}\le3m/2$. In this case $|B(p,q)|\le3\ell H$ and hence $H\ge1/(6144R)$.

For example, if every square on a continuous radial graph with $r\ge1$ has radius below $\varepsilon\le1/32$, some chord shorter than $\sqrt2\varepsilon$ has an intervening boundary arc on which the radial deviation from the chord is at least
$$
          \frac{\sqrt{9+1/(512\varepsilon)}-3}{2}.
$$
This tends to infinity as $\varepsilon$ decreases. The short chord with the large deviation is itself a side of the square. These estimates leave open whether such excursions can yield collapse for a fixed interval of shapes.


## 11. An area bound for general smooth disks

The following area estimate holds without a star center or an outer radius bound. The arcs may fold, and their signed areas can include multiplicity. Section 12 explains how to turn the estimate into a bound on the size of a rectangle.

Orient $\Gamma=\partial K$ counterclockwise, write $A$ for the area of $K$, and put
$$
              \lambda_0=\tfrac12(X\,dY-Y\,dX).
$$
For $p,q\in\Gamma$ write $[p,q]_\Gamma$ for the integral of $\lambda_0$ from $p$ to $q$ along the curve, regarded as an element of $\mathbb R/A\mathbb Z$. Either choice of path gives the same element. The distance of an element $b$ of this circle from zero is written $\|b\|_A=\min_{j\in\mathbb Z}|\widetilde b-jA|$, using any real representative $\widetilde b$.

**Theorem.** Suppose $K$ is a smooth disk containing the open unit disk. Fix $0<\theta<\pi$, and let $\alpha=\min(\theta,\pi-\theta)$. There are $m,v\in\mathbb C$, $v\ne0$, such that
$$
  p=m+v,\qquad q=m-v,\qquad
  p'=m+e^{-i\theta}v,\qquad q'=m-e^{-i\theta}v
                                      \quad\text{belong to }\Gamma,
$$
and
$$
        \boxed{\displaystyle
        \big\|[p',p]_\Gamma+[q',q]_\Gamma\big\|_A
                         \ge \frac{\alpha}{1024}.} \tag{30}
$$
For an inner disk of radius $\rho$, multiply the right side by $\rho^2$. Translation has no effect on the sum, since $p+q=p'+q'$. One may therefore place the center of the inner disk at the origin.

For example, on the circle of radius $r$ every such rectangle has $m=0$ and $|v|=r$. Each indicated arc has angle $\theta$ and contributes $r^2\theta/2$, so the left side is $r^2\alpha$. For a general curve the two contributions need not even have the same sign.

The proof uses holomorphic functions of one variable. We prescribe a boundary equation for a loop of degree one, treating its even and odd Fourier modes separately. The two points of the loop at opposite parameters give an ordered pair. On a long strip the pair approximately follows rotation of its half-difference. Two integral conditions on the arguments of the boundary points force a definite amount of area expenditure at each end of the strip. This gives both margins in (30).

### The disk and strip coordinates

We take $f$ to be a convex combination of two translates of
$$
               f_*(s)=\tfrac12\log(1+e^{2\pi s}).
$$
Write $\vartheta=f'$, so $\vartheta(-\infty)=0$ and $\vartheta(+\infty)=\pi$. Use the variables
$$
  h=e^{\pi(s+it)},\qquad \zeta=\frac{h-i}{h+i},
                \qquad -\infty<s<\infty,\quad 0<t<1.
$$
These map the strip onto the upper half-plane and then onto the disk. For real $x\ne0$ set
$$
 \eta(x)=\frac{x-i}{\sqrt{1+x^2}},\qquad
 \beta\big(\eta(x)^2\big)=
 \frac{\exp f(\log|x|/\pi)}{\sqrt{1+x^2}} .
$$
Here $\eta(x)^2=(x-i)/(x+i)$. This gives a strictly positive real analytic function $\beta$ on the whole unit circle. Indeed a translate $f_*(s-a)$ gives the square root of $(1+e^{-2\pi a}x^2)/(1+x^2)$, and interpolation takes a weighted geometric mean. For fixed translates these weights extend holomorphically to a common annulus around the circle. For $f_*$ it is identically one.

Seek a smooth map $P:S^1\to\Gamma$ of degree one of the form
$$
         P(\eta)=M(\eta^2)+\eta\beta(\eta^2)N(\eta^2), \tag{31}
$$
where $M,N$ are holomorphic in the disk and smooth up to the boundary. In the strip put
$$
   m=M(\zeta),\qquad v=\frac{e^{f(s)}N(\zeta)}{h+i},
                  \qquad U=(z,w)=(m+v,m-v).
$$
At the two edges $t=0,1$, the values of $z,w$ are $P(\eta(x)),P(-\eta(x))$ with $x=e^{\pi s},-e^{\pi s}$, respectively. The two edges together, taking the lower one from left to right and the upper one in reverse, account for the entire loop $P$. The value of $P$ need not be injective as a function of its parameter.

The equations in the strip are
$$
    m_t=i m_s,\qquad v_t=i(v_s-\vartheta v).
$$
Use Euclidean norms on $\mathbb C^2$. We will use the identity
$$
       \int_{S^1} P^*\lambda_0
          =\int_{\mathbb R\times[0,1]}
             \big(|U_s|^2+\vartheta'(s)|v|^2\big)\,ds\,dt. \tag{32}
$$
In particular the right side is $A$ when $P$ has degree one on $\Gamma$. To verify it, the sum of the two area Jacobians is
$$
  2\det(m_s,m_t)+2\det(v_s,v_t)
    =|U_s|^2+\vartheta'|v|^2-\partial_s(\vartheta |v|^2).
$$
At a vertical slice, the sum of the two primitive integrals with $t$ increasing is
$$
 \int_0^1\big(\det(m,m_t)+\det(v,v_t)\big)\,dt
    =\int_0^1\big(\langle m,m_s\rangle+\langle v,v_s\rangle
                                 -\vartheta|v|^2\big)\,dt.
$$
The first two terms tend to zero at either end by the formulas in $h$. The last cancels the integrated total derivative in Stokes' formula. This proves (32), including for smooth loops of the form (31) with no condition on the target.

### Normalizing the boundary loop

Write $\Psi(\xi)$ for a continuous real lift of the argument of $P(e^{i\xi})$, so $\Psi(\xi+2\pi)=\Psi(\xi)+2\pi$. The bottom edge has
$$
       \xi(s)=\arg\eta(e^{\pi s})\in(-\pi/2,0),\qquad
       g(s)=\Psi(\xi(s)+\pi)-\Psi(\xi(s)).
$$
The value $g(s)$ is a real number, independent of the choice of lift. Two given disjoint closed intervals $I_-,I_+$ of positive length in the real $s$ axis, in that order, will be used. Impose
$$
        \frac1{|I_-|}\int_{I_-}g(s)\,ds
         =\frac1{|I_+|}\int_{I_+}g(s)\,ds=\pi. \tag{33}
$$

**Existence lemma.** For a real analytic embedded boundary enclosing the origin and joined to the circle by a smooth family of real analytic embeddings enclosing the origin, (31) admits a smooth solution satisfying (33). Assume the parametrizations extend holomorphically to a common complex neighborhood of the parameter circle and depend smoothly on the family parameter. The approximation at the end of this section shows that these hypotheses suffice for the theorem.

The proof is given after the estimates. The two normalizations are needed to prevent the degree of $P$ from concentrating at one parameter value.

### A definite cost in each end interval

Take $I$ of length $1/2$ satisfying (33). Suppose $0\le\vartheta\le\pi$ and $\vartheta'\ge3\alpha/4$ on $I$. Define
$$
 E_I=\int_{I\times[0,1]}(|U_s|^2+\vartheta'|v|^2),\qquad
 D_I=\int_{I\times[0,1]}(|U_s|^2+|U_t|^2+|v|^2).
$$
The strip equations give $|U_t|^2\le 2|U_s|^2+4\pi^2|v|^2$. Since $\alpha\le\pi/2$, this gives
$$
             D_I\le \frac{3\alpha+4(1+4\pi^2)/3}{\alpha}E_I
                     \le \frac{64}{\alpha}E_I .
$$
We show $D_I>1/16$.

Write $D=D_I$. There is $s_0\in I$ with $\int_0^1(|U_t|^2+|v|^2)(s_0,t)\,dt\le 2D$. Since $|v_t|^2\le |U_t|^2/2$, writing the value at zero as the mean minus the integral of $(1-t)v_t$ gives $|v(s_0,0)|\le\sqrt{3D}$ by Cauchy–Schwarz. The two points $z(s_0,0), w(s_0,0)$ have moduli at least one. Their smaller angular separation is therefore at most $\pi\sqrt{3D}$ if $D\le1/16$, by the elementary chord inequality in §9. In particular $|g(s_0)-2k\pi|\le\pi\sqrt{3D}$ for some integer $k$.

To control the real lift on the whole interval, use the one-form
$$
               a=\frac{X\,dY-Y\,dX}{\max(1,X^2+Y^2)} .
$$
It has norm at most one, equals the argument differential outside the unit disk, and satisfies $|da|\le2$ almost everywhere. Stokes' formula with these bounds follows also by smoothing the form. Choose $t_0\in[0,1]$ with $\int_I|U_s(s,t_0)|^2ds\le D$. For each component use the rectangle from $s_0$ to $s$ and from height zero to $t_0$. Stokes' formula expresses the change of the bottom argument lift in terms of the other three sides and the integral of the exterior derivative. Adding the absolute value estimates for both components gives
$$
 |g(s)-g(s_0)|\le
       \sqrt2\left[\left(\int_0^1 |U_t(s,t)|^2dt\right)^{1/2}
                          +\sqrt{2D}+\sqrt{D/2}\right]+D.
$$
The factor $\sqrt2$ bounds the sum of the two component speeds by the speed in $\mathbb C^2$ times $\sqrt2$. The two area errors together are bounded by the integral of $|U_s|^2+|U_t|^2$. Averaging in $s$ and using (33) yields
$$
             |\pi-2k\pi|\le (5+\pi\sqrt3)\sqrt D+D .
$$
For $D\le1/16$ the right side is less than $\pi$, a contradiction.

We conclude that on each such interval
$$
                 E_I>\frac{\alpha}{1024}. \tag{34}
$$

### Passing to a rectangle

For $T>3$ take
$$
      f(s)=\frac\theta\pi f_*(s)+\frac{\pi-\theta}{\pi} f_*(s-T).
$$
Use (33) on $[-1/4,1/4]$ and $[T-1/4,T+1/4]$. Since $f_*''(s)/\pi=\pi/(2\cosh^2(\pi s))$, both intervals have $\vartheta'\ge3\alpha/4$. On $[T/3,2T/3]$, $\vartheta$ tends uniformly to $\theta$. There is a slice $s_T$ in this middle interval with $\int_0^1|U_s(s_T,t)|^2dt\le 3A/T$. In particular $m$ and $e^{i\vartheta(s_T)t}v$ there differ uniformly from their values at $t=0$ by quantities tending to zero. The two pairs on the strip edges lie on $\Gamma$. Compactness gives the required limiting four points, for now allowing coincidence.

By (32) and (34) the integral of the density in (32) to the left of $s_T$ belongs to $[\alpha/1024,A-\alpha/1024]$. The same Stokes calculation at the finite slice shows that, modulo $A$, this integral is
$$
  [z(s_T,1),z(s_T,0)]_\Gamma+[w(s_T,1),w(s_T,0)]_\Gamma
              +\int_0^1 (\langle m,m_s\rangle+\langle v,v_s\rangle)(s_T,t)\,dt .
$$
The two arcs are joined at the left end, where each component is constant in $t$. The last term tends to zero by Cauchy–Schwarz and the uniform bound for $m,v$ along the chosen slices. The arc integrals modulo $A$ depend continuously on their endpoints. The limit therefore satisfies (30), and coincidence would give zero, which is impossible.


### Proof of the existence lemma

Fix the two intervals throughout this proof. Choose a positively oriented parametrization $\gamma$ of the curve, with parameter in $\mathbb R/2\pi\mathbb Z$, and add one normalization $P(1)=\gamma(0)$. Join the circle and $f_*$ to the given data by the stipulated analytic family and the interpolation of $f$. These are compact families. We first prove compactness of all normalized solutions. No estimates uniform in the separation of the two intervals will be needed.

**Fourier estimates.** Write $P=\sum_{k\in\mathbb Z} a_k\eta^k$ and let $\Pi_-$ denote projection to strictly negative Fourier modes. If $P$ satisfies (31), its negative coefficients decay exponentially, uniformly throughout this family. Indeed $\eta N(\eta^2)$ is the odd part of $P$ divided by $\beta(\eta^2)$, so its $L^2$ norm is uniformly bounded. Multiplication by $\beta(\eta^2)$ takes its nonnegative modes to negative modes through a matrix of entries $\widehat{\beta(\cdot^2)}(k-j)$ with $k<0$, $j\ge0$. These entries decay exponentially in $|k|+j$ by the common holomorphic extension of the weights. The bound follows by Cauchy–Schwarz.

The signed area formula on the circle is
$$
               \int_{S^1} P^*\lambda_0
                       =\pi\sum_{k\in\mathbb Z} k|a_k|^2 . \tag{35}
$$
It follows by integrating the Fourier series. Thus $\sum_{k>0}k|a_k|^2$ is uniformly bounded. Each sequence of solutions has a subsequence converging in $L^2$ by truncation of the Fourier series, with its negative part converging smoothly. Take the data to converge also. The limiting loop $P_\infty$ has finite $\sum|k||a_k|^2$ and still satisfies (31) in the sense of boundary values. Its signed area as defined by (35) is nonnegative, and zero implies that it is constant. To verify this last assertion, approximate the holomorphic $M,N$ of the limit by Taylor polynomials in the norm with squared weights $1+|k|$ on the Fourier coefficients. Multiplication by a smooth function is bounded in this norm, directly by convolution. Thus (35) converges, while the right hand side of (32) converges on every compact subset in the open strip by interior holomorphic convergence. Nonnegativity proves the claim, since zero would give $U_s=0$ everywhere and $v=0$ wherever $\vartheta'>0$. The strip equations would then make $U$ a constant diagonal pair.

**Boundary concentration.** The exponential bound on the negative modes means that $P_j$ has a holomorphic Laurent extension to $r_0<|\eta|<1$ for a fixed $r_0<1$. It is uniformly bounded on a slightly smaller annulus up to the outer circle. The negative part has uniformly bounded derivatives there, and the positive part is bounded by the maximum principle. The extensions are continuous up to the circle, and hence analytic across it locally by Schwarz reflection in the target curve. This reflection is ordinary conjugation in a local holomorphic coordinate straightening the analytic target arc. The inverse function theorem and compactness of the given family make the chart radii and bounds uniform.

Suppose $M_j^*=\max_{|\eta|=1}|P_j'(\eta)|$ tends to infinity, attained at $\eta_j\to\eta_*$. On the inner circle of a fixed smaller annulus the derivatives are uniformly bounded by Cauchy's estimate. The maximum principle gives $|P_j'|\le M_j^*$ throughout that annulus for large $j$. Consider
$$
                 Q_j(z)=P_j(\eta_j\exp(iz/M_j^*))
$$
on increasing half-disks in the upper half-plane. The derivatives are uniformly bounded there, and $|Q_j'(0)|=1$. Near any bounded real interval the derivative bound allows Schwarz reflection on neighborhoods of a common size, by first restricting to short subintervals mapping to one target chart each. Cauchy's estimates and a subsequence thus give a nonconstant bounded holomorphic limit $Q$ on the upper half-plane, with boundary values on the limiting curve $\Gamma_\infty$.

Let $G_j$ denote the nonnegative Fourier part on the disk. Its area integral is
$$
              \int_{\mathbb D}|G_j'|^2=\pi\sum_{k>0}k|a_{j,k}|^2.
$$
It is bounded. The negative part has bounded derivative on the fixed annulus, so on the rescaled half-disks its derivative tends uniformly to zero on compact sets. The integral $\int_{\operatorname{Im}z>0}|Q'|^2$ is consequently finite. It is at least $A_\infty$, the area inside $\Gamma_\infty$. To see this, choose radii tending to infinity on which the lengths of the images of the upper semicircles tend to zero. Such a sequence exists by Cauchy–Schwarz on each semicircle and integration against $dr/r$. Those images can be replaced by short arcs of $\Gamma_\infty$ without changing winding numbers about any fixed finite set of points off the curve, for all sufficiently large radii. The endpoints are close and the inverse parametrization of $\Gamma_\infty$ is uniformly continuous. The argument principle first excludes any exterior point from the image. By openness there is an interior point in the image. Comparing winding numbers about that point and any other interior point proves that every interior point is covered. This proves the area bound.

The contribution of this concentration adds to the area of the weak limit. Indeed integrate $|G_j'|^2$ separately on a fixed compact subdisk and on the image of a fixed rescaled half-disk. The rescaling is conformal and injective there for large $j$, so its area integral is unchanged by the substitution. These regions are eventually disjoint. Increase the regions to the full disk and half-plane after taking limits. The negative modes in (35) converge smoothly, so
$$
        A_\infty\ge \pi\sum_k k|a_{\infty,k}|^2+
                             \int_{\operatorname{Im}z>0}|Q'|^2
                        \ge 0+A_\infty .
$$
Consequently $P_\infty$ is constant. All the energy of $G_j$ concentrates at $\eta_*$, since the total tends to $A_\infty$ and the rescaling already accounts for this much. The harmonic extensions $F_j$ of the boundary loops have the same concentration of Dirichlet energy up to the factor two, since the negative modes tend smoothly to zero.

This behavior contradicts the two normalizations. In detail, for any Lipschitz function $a_0$ on the parameter circle,
$$
             \int_{S^1}a_0\,d\Psi_j \longrightarrow 2\pi a_0(\eta_*).
                                                               \tag{36}
$$
Choose a smooth one-form on the plane equal to the argument differential near all the target curves and zero near the origin, with bounded coefficients and first derivatives. Extend $a_0$ to a Lipschitz function on the closed disk. Apply Stokes' formula to the product of this extension with the pullback of the one-form by $F_j$. The term containing the derivative of the extension tends to zero by Cauchy–Schwarz, first outside a small neighborhood of $\eta_*$ by energy convergence, then inside it by the small area of that neighborhood. In the second term one can replace the extension by its value at $\eta_*$ with an error tending to zero by uniform continuity and energy concentration. The result for the constant function follows from degree one. This proves (36).

For an interval $I$ of (33) take $a_0$ to be the average over $s\in I$ of the indicator of the positively oriented semicircle from $\eta(e^{\pi s})$ to $-\eta(e^{\pi s})$. It is Lipschitz because $\xi'(s)$ is bounded away from zero on the fixed interval. The left side of (36) is the average of $g_j$ over $I$. For the right side to equal $\pi$, the point $\eta_*$ must lie in the set swept by the endpoints of the semicircles for that interval. For the two disjoint intervals these sets are disjoint, since $\xi$ is strictly increasing in $(-\pi/2,0)$. This is impossible.

The first derivatives are therefore uniformly bounded. The maximum principle on the annulus and reflection now give uniformly bounded holomorphic extensions to a common neighborhood of the circle. This proves compactness in every fixed smooth norm.

**Continuation from the circle.** We include the real dimension count and the parity argument. Write
$$
 P(e^{i\xi})=\gamma(\xi+u(\xi))
$$
where $u$ is a real periodic function in the Sobolev space $H^2(S^1)$, taken modulo addition of a constant integer multiple of $2\pi$. Here $H^2$ consists of functions whose Fourier coefficients $c_k$ satisfy $\sum (1+k^2)^2 |c_k|^2<\infty$. In particular these functions have continuous first derivatives. The Fourier equation for (31) is
$$
       \Pi_- B P=0,\qquad
       B P=P_{\rm even}+\beta(\eta^2)^{-1} P_{\rm odd},
$$
where $P_{\rm even}(\eta)=(P(\eta)+P(-\eta))/2$ and $P_{\rm odd}=P-P_{\rm even}$. Thus even and odd refer to $\eta\mapsto-\eta$. Its target is the complex negative-mode subspace of $H^2$, considered as a real space. Append (33) and the circle equation $P(1)=\gamma(0)$, using a real coordinate at $\gamma(0)$. This is a smooth system. In fact the lift of $\arg\gamma$ is the parameter plus a smooth periodic function. Composition and the needed differentiations are smooth on $H^2$ by the product rule and the continuous first-derivative bound. Any solution is analytic by the reflection argument above.

The Fourier equation linearized in $u$ takes $y$ to $\Pi_- B(a y)$, where $a=\gamma'(\xi+u(\xi))$ never vanishes. It has real Fredholm index three. We give details. Commutation of $\Pi_-$ with multiplication by an $H^2$ function has compact error, since for a trigonometric polynomial the commutator has finite rank and the approximations converge in operator norm by the $H^2$ product estimate. Parity projections commute with $\Pi_-$. Hence $\Pi_- B\Pi_-$ on the negative subspace has inverse modulo compact operators given by compression of $B^{-1}$. It has index zero by interpolation of the positive multiplier with one. For the real input split $y=y_-+\overline{y_-}+c$ with $c$ real. On $y_-$ the map $\Pi_- a$ has inverse modulo compact operators given by compression of $1/a$, and the term from $\overline{y_-}$ is compact. The coefficient $a$ has degree one by continuation from $\gamma(\xi)=e^{i\xi}$ and interpolation of $u$ to zero. At $a=i e^{i\xi}$ the compression is onto with one complex kernel dimension. This gives real index two, plus one for $c$. Appending the three real conditions gives index zero.

For clarity, the operator facts used in this count follow from a short argument. A bounded operator with inverse modulo compact errors has finite-dimensional kernel since the identity on the kernel is compact. On a closed complement it is bounded below, by applying the inverse modulo compact error to a putative sequence of unit vectors with images tending to zero. Hence its range is closed. Applying the same argument to the adjoint gives finite codimension. Splitting off the kernel and a complement of the range leaves an invertible block which remains invertible under small perturbations. Eliminating this block leaves a finite-dimensional map with the same index. This proves local constancy, and interpolation by compact errors preserves the inverse-modulo-compact property. In particular the reductions in the preceding paragraph can equally be done by first deforming $B$ to the identity.

At the starting circle, (31) states that $P$ extends holomorphically to the disk. By degree one and the maximum principle it is a disk automorphism
$$
               P(\eta)=e^{i\omega}\frac{\eta-a}{1-\bar a\eta},
                        \qquad |a|<1 .
$$
Its angular derivative is $(1-|a|^2)/|\eta-a|^2$. The increment on a semicircle is larger than $\pi$ if $a$ lies on the side of its open half-disk, smaller on the other side, and equal on the dividing diameter. This follows by pairing points by reflection in the diameter in that derivative formula. If $a\ne0$, each of (33) thus requires a diameter passing through $a$ somewhere in its interval. The two diameter ranges are disjoint. Hence $a=0$, and $P(1)=1$ forces the identity.

The initial solution is regular. The kernel of the linearized Fourier equation is precisely the three infinitesimal automorphism parameters, as is also seen from the modes $1,\cos\xi,\sin\xi$ of $y$. Differentiating the two average conditions in $a$ gives nonzero constant multiples of the two averaged unit normals $i\eta(e^{\pi s})$ to the diameters. Their directions lie in disjoint angular intervals of combined span less than $\pi/2$, so they are independent. The point condition fixes the remaining rotation.

Finally suppose the terminal problem has no solution. Compactness and the inverse function theorem give a single solution branch near the initial end and none near the terminal end. Along the remaining compact zero set choose finitely many extra target directions spanning the cokernels, with smooth cutoffs in the family parameter away from the two ends. Surjectivity after including these directions persists in a neighborhood by the splitting just proved. In a sufficiently small neighborhood of the compact solution set the augmented zeros form a finite-dimensional smooth manifold, by the implicit function theorem. One can choose a smaller neighborhood with relatively compact closure in this manifold containing the unperturbed zeros, since the latter are compact. On its relative frontier the extra parameters are bounded away from zero. Take a sufficiently small regular value of the projection to the extra parameters by the finite-dimensional Sard theorem [3]. The fiber in the neighborhood is a compact one-dimensional manifold with just one boundary point, at the initial end. The impossibility of this proves existence.

### Approximation of a smooth disk

For completeness the analytic families required above are available using the given smooth diffeomorphism $F$ of the closed disk onto $\overline K$. Precompose with a disk automorphism to arrange $F(0)=0$, and reflect the parameter disk if necessary to preserve orientation. The curves $F(t e^{i\xi})/t$ for $0<t\le1$ extend smoothly to the ellipse $DF(0)e^{i\xi}$ at $t=0$. Join its matrix to the identity through invertible matrices of positive determinant, smoothing the time joins by reparametrization. This gives a compact smooth path of embeddings enclosing zero. Truncating the Fourier series in $\xi$ at a common large order gives real analytic paths of embeddings with the same starting circle, converging smoothly to the path. Embedding persists by local monotonicity in tangent directions and compact separation of nonlocal pairs.

Apply the result to the terminal approximations with inner radii tending to one, by rescaling. The two windows in the proof of (34) require the unit inner radius only at the terminal curve. The limiting four points lie on $\Gamma$ and the arc integrals modulo the enclosed area converge by convergence of the parametrizations and their first derivatives. The gap in (30) excludes degeneration. This proves the theorem.

[3] John Milnor, *Topology from the Differentiable Viewpoint*, §§1–3, for regular values, Sard's theorem and the boundary parity of compact one-dimensional manifolds.


## 12. What a small rectangle forces in the two complementary regions

A short chord may cross the boundary many times. The following consequence of (30) counts those crossings with their actual lengths, so the estimate needs no bound on the number of crossings. No outer radius occurs in it.

A straight crosscut is an open line segment $J$ with both endpoints on $\Gamma$ whose interior misses $\Gamma$. Write $s=|J|$ for its length. Define $b(J)$ as follows.

* If $J\subset K$, take the smaller area of the two pieces of $K$ separated by the cut.
* If $J\subset\mathbb R^2\setminus\overline K$, take the area of the bounded piece cut off from this exterior region.

These descriptions also follow by closing the segment along either of the two boundary arcs. Each resulting loop is simple. For an interior cut these bound the two pieces. For an exterior cut, one bounds the finite exterior piece and the other encloses that piece together with $K$. This follows from separation by a simple closed curve, or by comparing winding numbers on the two sides of the cut.

Set
$$
           C_\Gamma(t)=\sup_{0<|J|\le t}\frac{b(J)}{|J|},
                \qquad C_\Gamma=\sup_{t>0} C_\Gamma(t), \tag{37}
$$
with an empty supremum taken as zero. These quantities involve only cuts, without any rectangle conditions. For a fixed smooth embedded circle $C_\Gamma$ is finite. Small chords lie in local graph charts and the area of the loop made with the local arc is $O(s^2)$ uniformly. For an exterior cut this small loop necessarily encloses the exterior piece once $s$ is small enough, since it cannot contain $K$. All larger cuts are controlled by the convex hull.

**Theorem.** Suppose $K$ contains a disk of radius $\rho>0$. For every prescribed rectangle shape, write $\alpha\in(0,\pi/2]$ for the smaller angle between the diagonals. There is a rectangle of that shape with circumradius $R$ and shorter side $l=2R\sin(\alpha/2)$ such that
$$
              \frac{\alpha\rho^2}{1024}
                \le R^2\sin\alpha+2l C_\Gamma(l). \tag{38}
$$
In particular the same rectangle satisfies
$$
           R\ge \sqrt{C_\Gamma^2+\rho^2/1024}-C_\Gamma . \tag{39}
$$
When $C_\Gamma=0$, interpret the right side directly as $\rho/32$. Formula (39) is uniform over all shapes.

**Proof.** For $p,q\in\Gamma$ define the signed area between the arc and the chord modulo $A$ by
$$
                 B(p,q)=[p,q]_\Gamma-\tfrac12\det(p,q).
$$
On collinear subdivisions both terms add, the second by direct expansion. We claim
$$
               \|B(p,q)\|_A\le |p-q|\, C_\Gamma(|p-q|). \tag{40}
$$
For a finite intersection with the chord, subdivide at all intersection points. On each open gap $J$, the norm of the summand is at most $b(J)$ by the simple loop description. The lengths add to at most $|p-q|$, which gives the claim.

For a general intersection let $F$ be the closed parameter set of points of the segment lying on $\Gamma$, with arclength as parameter. Include the endpoints of all complementary gaps longer than $h$, as well as the segment endpoints, in a finite $h$-net of $F$ consisting of points of $F$. Consecutive chosen points more than $3h$ apart must bound a gap. Indeed the middle portion at distance greater than $h$ from both endpoints contains no point of $F$, so it is in a gap longer than $h$ whose endpoints were included. All remaining pieces have lengths $s\le3h$. The local graph estimate gives $\|B\|_A\le C s^2$ on those pieces, whether or not they are crosscuts. Their sum is at most $3Ch|p-q|$. Letting $h\downarrow0$ proves (40).

Apply (30) with $\theta=\alpha$. Its two directed chords both have length $l$, point oppositely, and the sum of their determinant terms divided by two has absolute value half the rectangle's area, namely $R^2\sin\alpha$. The triangle inequality and (40) give (38). Divide by $\alpha$ and use $\sin\alpha\le\alpha$ and $l\le R\alpha$ to obtain (39).

**Necessary geometry for collapse.** In the unit normalization, if every inscribed square has $R<\varepsilon\le 1/64$, then
$$
                  C_\Gamma(\sqrt2\varepsilon)>
                          \frac{1}{4096\varepsilon}. \tag{41}
$$
In fact (38) gives $1/1024\le R^2+2R C_\Gamma(l)$, with $l=\sqrt2 R$. In (40) the same proof works with the supremum restricted to gaps on the given chord. Thus a segment witnessing the strict bound in (41) can be taken on one of the two sides of the square furnished by (30), even for infinitely many crossings. In particular there is an interior or exterior crosscut of length $s<\sqrt2\varepsilon$ cutting off area greater than $s/(4096\varepsilon)$ in the sense of (37). The same argument applies separately to each allowed shape if all its rectangles have $R<\varepsilon$. It yields $s\le2R\sin(\alpha/2)$. No uniform lower bound on $s$ follows here.

For example, a sequence of smooth disks with centered or off-center unit disks cannot have collapse if a constant $M$ works on all the boundaries in the following local condition. For every pair of points of separation $s\le s_0$, one of the two boundary arcs has diameter at most $M\sqrt{s}$, where $s_0>0$ is fixed. To see this, take $t_0\le s_0$ with $M\sqrt{t_0}<1$. The small arc and its chord lie in the ball of radius $M\sqrt{s}$ about one endpoint. At a crosscut this loop bounds area at most $\pi M^2s$, and it cannot enclose the inner unit disk. Consequently $C_\Gamma(t_0)\le\pi M^2$. The conclusion follows from (41). The condition does not require a uniform bound on the total length, diameter or curvature.

The same argument gives a local condition entirely in terms of the regions themselves. If for some fixed $t_0,H>0$ each straight cut of length at most $t_0$ satisfies $b(J)\le H|J|$, then every shape has a representative of radius at least
$$
             \min\{t_0/\sqrt2,\ \sqrt{H^2+\rho^2/1024}-H\}.
$$
Indeed if its shorter side exceeds $t_0$ then its radius exceeds $t_0/\sqrt2$. Otherwise use (38). For instance a cut of length $s$ can separate a long thin piece, provided its area is at most $Hs$. The conjecture imposes no such bound on either complementary region.


## 13. A single choice of area over the whole interval of shapes

We can prescribe a finite list of angles in any order. The ability to move backward in angle as well as forward will give a continuous choice of the area. We keep the directed angle $\theta\in[0,\pi]$. Write $D=\operatorname{diam}(\Gamma)/2$ in this section. The inner disk has radius $\rho$.

**Theorem.** For every smooth disk there is a nondecreasing $D^2$-Lipschitz function $a:[0,\pi]\to[0,A]$ with
$$
   a(0)=0,\qquad a(\pi)=A,\qquad
   \frac{\rho^2\theta}{1024}\le a(\theta)
       \le A-\frac{\rho^2(\pi-\theta)}{1024}. \tag{42}
$$
For every interior angle $\theta$ there is a rectangle as in §11 whose directed arc sum is $a(\theta)$ modulo $A$. Moreover, at almost every $\theta$ every rectangle with that directed arc sum has
$$
                              R^2=a'(\theta). \tag{43}
$$
The function is strictly increasing, since its derivative is positive almost everywhere in the interior. No genericity hypothesis on the boundary is needed.

On a circle of radius $r$, (42) selects precisely $a(\theta)=r^2\theta$. For a general boundary the proof does not require continuous choices of the centers or vertices.

In particular let $I=[\pi/2-\arcsin\delta,\pi/2+\arcsin\delta]$. If the largest radius allowed by the shape condition is below $\varepsilon$, then
$$
    0\le a(\sup I)-a(\inf I)\le 2\varepsilon^2\arcsin\delta . \tag{44}
$$
Thus in a putative collapsing sequence this entire interval must draw its selected areas from a single interval of vanishing length, bounded away from zero and from the full area in absolute units. The choice of that small area interval may vary with the disk.

### Allowing the angle to decrease

We first strengthen the existence lemma from §11 to any strictly positive real analytic weight $\beta$ on the circle. Linear interpolation to the constant weight stays positive and has a common holomorphic extension to an annulus. In the compactness argument the only use of convexity of $f$ was to prove that the limiting loop has nonnegative signed area, with equality only for a constant. Here are replacements for this step.

**Regularity of the limiting loop.** The $L^2$ limit in the Fourier argument still has boundary values on the limiting analytic curve almost everywhere. It is the trace of a bounded holomorphic function on an annulus just inside the circle. The negative modes decay exponentially. The nonnegative part is bounded there by the Poisson formula, since its boundary values are bounded. We claim that the values tend uniformly in distance to the target curve as the outer circle is approached.

Indeed, a function $P$ with $\sum|k||a_k|^2<\infty$ has
$$
        \iint_{S^1\times S^1}
          \frac{|P(x)-P(y)|^2}{|x-y|^2}\,|dx|\,|dy|<\infty.
$$
With angular variables this follows by first integrating in a common rotation and then using the geometric sum for $(1-e^{ik t})/(1-e^{it})$. It implies that the mean squared oscillation on every short arc tends to zero uniformly. The mean square about the arc average is half the average pairwise squared difference, bounded by half the integral just displayed over the arc squared. Use absolute continuity of the integral. For $z=r e^{it}$ take an arc about $e^{it}$ of length $2M(1-r)$, where $M$ is large and fixed. The Poisson kernel outside the arc has total mass $O(1/M)$, while on it the density is at most $C/(1-r)$. Thus the Poisson extension is close to the arc average as $r\uparrow1$ and then $M\to\infty$. The average is itself close to the target curve by the oscillation estimate. The holomorphic Laurent extension differs from this Poisson extension by a function tending uniformly to zero, by the exponential negative-mode estimate.

There is an antiholomorphic reflection on a whole thin neighborhood of the analytic target curve. In fact an analytic embedding of the circle is a holomorphic embedding on a sufficiently small annulus, by local invertibility and compactness. Conjugate $z\mapsto1/\bar z$ by this embedding. Reflect the Laurent extension across the parameter circle using this target reflection. The inside and outside functions have matching traces in $L^1$ because their almost everywhere boundary values agree and they are uniformly bounded. They glue holomorphically. For instance, the Laurent coefficients computed on circles from both sides have the same limits at radius one, hence agree and give a Laurent expansion across the circle. Thus $P_\infty$ is analytic.

**A degree calculation.** Let $P$ be any analytic loop into the analytic embedded curve $\Gamma$ satisfying (31). Its degree $d$ on $\Gamma$ is now unrestricted. We show that $P$ is constant or $d\ge1$. If $N$ is identically zero, $P$ is holomorphic on the disk, and the assertion follows from (35). Otherwise parametrize $\Gamma$ by a positive analytic embedding $\gamma:S^1\to\mathbb C$ and put $U=\gamma^{-1}P$. The secant quotient
$$
           B(z,w)=\frac{\gamma(z)-\gamma(w)}{z-w}
$$
extends to a continuous nowhere zero function on the two-torus. It has a continuous logarithm. Indeed each of its two winding numbers is zero, by deforming the parametrization through embeddings from the identity circle as in §11, including the tangent quotient on the diagonal. One may choose the logarithm symmetric since the quotient is symmetric and both lifts agree on the diagonal.

Write $U(e^{it})=e^{i\phi(t)}$ with $\phi(t+2\pi)=\phi(t)+2\pi d$. The identity
$$
       2\eta\beta(\eta^2)N(\eta^2)
           =B(U(\eta),U(-\eta))\big(U(\eta)-U(-\eta)\big)
$$
determines the direction modulo $\pi$ of the real line spanned by $N(e^{2it})$. That direction has a continuous real lift modulo $\pi$ given by
$$
  \arg B(U(e^{it}),U(-e^{it}))
        +\tfrac12\big(\phi(t)+\phi(t+\pi)\big)+\tfrac\pi2-t .
$$
It continues through isolated zeros. Its increment for $0\le t\le\pi$ is $(d-1)\pi$ by symmetry of the logarithm. On the other hand the increment of the line direction of a holomorphic function around the circle is $2\pi$ times its number of interior zeros plus $\pi$ times its number of boundary zeros, with multiplicity. Factor the zeros out to see this, using $e^{iu}-e^{iu_0}=2i e^{i(u+u_0)/2}\sin((u-u_0)/2)$ on the boundary. The function $N$ extends across the circle by (31), so the count is finite. This proves
$$
           d-1=2\#\{\text{interior zeros of }N\}
                        +\#\{\text{boundary zeros of }N\}. \tag{45}
$$
In particular $d=1$ forces $N$ to be zero-free in the closed disk. The case $N\equiv0$ cannot occur for degree one because then $P$ is even.

Applied to the limiting loop, this gives exactly the sign and equality statements needed after (35). The entire concentration and parity proof therefore works for arbitrary positive analytic weights. This is the step that allows reversals of the angle.

### Estimates for any finite list

First normalize $\rho=1$ and use an analytic boundary from §11. For $0\le\theta\le\pi$ let $\mathcal S_\theta\subset\mathbb R$ be the full set of real lifts of the arc sums in §11, including $A\mathbb Z$ from the coincident configurations. The set is closed, by compactness modulo $A$. At $0$ and $\pi$ it is exactly $A\mathbb Z$.

For any finite list $\theta_1,\ldots,\theta_n$ in $[0,\pi]$, with repetitions allowed, we claim the existence of real numbers $a_j\in\mathcal S_{\theta_j}$ such that
$$
 \begin{aligned}
    a_1&\ge \theta_1/1024,\qquad
    a_n\le A-(\pi-\theta_n)/1024,\\
    a_{j+1}&\ge a_j-D^2(\theta_j-\theta_{j+1})_+ .
 \end{aligned} \tag{46}
$$
Here $x_+=\max(x,0)$. Begin with $\theta_1>0$ and $\theta_n<\pi$. Starting at zero, raise the angle to $\theta_1$, visit the list in order, and finally raise it to $\pi$. Split each intermediate decrement into increments in magnitude at most $\nu>0$. Between all consecutive visits insert plateaus of length tending to infinity as a parameter $T$ increases. More precisely, for changes $d_j$ with sum $\pi$ use
$$
              f(s)=\sum_j (d_j/\pi) f_*(s-jT).
$$
The changes include the first and the last. Formula (31) again uses a positive analytic weight, now a product of real powers of positive analytic functions. The strip equations and the signed identity (32) remain valid. Place the normalizations at the intervals of length $1/2$ centered at the first and last change.

Here are details on bounds when the density in (32) has a negative part. Write $k=f_*''/\pi$, a positive kernel of mass one, so $\vartheta$ is the convolution of $k$ with the specified step function and stays in $[0,\pi]$. For fixed finite subdivision, $\vartheta'\ge-\nu\|k\|_\infty-o(1)$ as $T\to\infty$, since the translates have exponentially small tails. On the horizontal boundaries $|v|\le D$ by definition. On both far ends $|v|$ tends to a constant at most $D$ uniformly in $t$, by the formulas in §11. Since $\log|v|$ is a harmonic function plus $f(s)$ by (45), the maximum principle applied to
$$
       \log |v|-\tfrac12(\nu\|k\|_\infty+o(1))\, t(1-t)
$$
gives $\sup|v|\le D\exp((\nu\|k\|_\infty+o(1))/8)$. The same conclusion follows by subharmonicity in the presence of zeros. In particular the integral of $|U_s|^2$ is bounded independently of $T$, using (32) and $\int|\vartheta'|\le\sum |d_j|$.

Choose a slice with $\int_0^1|U_s|^2\to0$ in the middle third of each long plateau. The cumulative signed integrals in (32) up to these slices are bounded. Take a common subsequence along which they and the pairs of boundary values converge. Their limits give real lifts of the corresponding arc sums, exactly as in §11. For each change the increase in the integral is at least
$$
     -(-d_j)_+ D^2\exp(\nu\|k\|_\infty/4)
$$
in the limit, since all other ramps give vanishing tail errors in that portion. Summing over the subdivisions of a decrement gives this same estimate for the entire decrement.

At the first ramp, $\vartheta'\ge 3\theta_1/4$ on the specified interval of length $1/2$ for large $T$, as the strict lower bound for the single kernel there exceeds $3/4$. The identical statement at the last ramp holds with $\pi-\theta_n$. The bound (34) holds with the relevant angle in place of $\alpha$. Indeed $3\pi+4(1+4\pi^2)/3<64$. Contributions of the negative tails outside those windows but before the first selected slice and after the last are $o(1)$. This proves the two end estimates. Send $\nu$ to zero. For the original list the bounds just obtained keep all the selected lifts bounded and permit another subsequence. Finally one may perturb a zero first angle or a last angle of $\pi$ to the interior and pass to the limit. This proves (46).

For this limiting step the two endpoint bounds and the successive lower bounds give both upper and lower bounds for each entry by summing forward and backward. Thus there is no loss of compactness from choosing real lifts. The same assertion for smooth boundaries follows by the approximation at the end of §11. Restore the scale $\rho$ by multiplying the two angular margins by $\rho^2$.

### From finite lists to one function

For a finite list ending at $\theta$, take the smallest possible terminal value when imposing only the lower bound at the first entry of (46), the successive lower bounds, and membership in the lifted sets. This minimum is obtained recursively by taking at each entry the smallest member of its closed periodic set at or above the required lower bound. Every lower bound increases weakly with the preceding choice. By (46) this minimum is at most $A-\rho^2(\pi-\theta)/1024$.

Define $a(\theta)$ to be the supremum of these minima over all finite lists ending at $\theta$. It belongs to $\mathcal S_\theta$ by closedness. The one-entry list gives the lower margin. Appending $\varphi$ to each list gives
$$
       a(\varphi)\ge a(\theta)-D^2(\theta-\varphi)_+ .
$$
Interchanging the two angles gives the other inequality, proving monotonicity and the Lipschitz bound. The two endpoint sets are $A\mathbb Z$, so the two margins imply the endpoint values in (42). The strict interior margins exclude coincident configurations. This proves all the assertions except (43).

### Differentiating the selected area

We use the following elementary observation. Suppose $h$ is Lipschitz on an interval and $F(t,x)$ is smooth on an open set in $\mathbb R\times\mathbb R^k$. For almost every $t$, all points with
$$
            F(t,x)=h(t),\qquad F_x(t,x)=0
$$
satisfy $F_t(t,x)=h'(t)$.

Here are details which handle even flat degeneracies. Work at differentiability points of $h$ and induct on $k$. For $k=0$ apply the derivative test at accumulation points of the equality set. If some pure $x$ derivative of positive order is nonzero at the point, choose one of minimum order. Its order is at least two. A derivative of one order less vanishes there with a nonzero $x$ gradient. Its zero set is locally a graph eliminating one $x$ coordinate. Restrict $F$ to that graph and use induction, since all first $x$ derivatives vanish at the points in question. There are countably many derivative choices and countably many charts.

On the remaining set all positive-order pure $x$ derivatives vanish. Fix $m>k$. On a compact box Taylor expansion at fixed $t$ gives $|F(t,y)-F(t,x)|\le C|x-y|^m$ at such an $x$. Restrict to points with $|h'(t)-F_t(t,x)|\ge\eta>0$ and with the differentiability estimate for $h$ of error at most $\eta|s-t|/4$ valid for $|s-t|<1/n$. Use sufficiently small boxes so $F_t$ varies by less than $\eta/4$ and the time range is shorter than $1/n$. For two points $(t,x),(s,y)$ of this set, subtraction gives
$$
                   |s-t|\le (2C/\eta)|y-x|^m.
$$
Cover the bounded $x$ box by $O(r^{-k})$ cubes of side $r$. Their time projections on the set have total outer length $O(r^{m-k})$. This tends to zero. A countable exhaustion in the boxes, $n$ and $1/\eta$ proves the observation.

Locally along $\Gamma$ choose a real primitive of $\lambda_0$ on the arc. Extend it to a neighborhood so that its differential on the arc equals the full covector $\lambda_0$, by prescribing its normal derivative in normal coordinates. Use these primitives with signs $+,+,-,-$ at $p,q,p',q'$, adding a constant for the desired lift. On a connected product of four small arcs the required constant is fixed modulo $A$, by additivity of arc integrals. Their sum defines $F(\theta,m,v)$ near the configuration. At any actual contact configuration in the chart its differential is
$$
 \begin{aligned}
     dF&=\det(m,dm)+\det(v,dv)-\det(m,dm)
              -\det(e^{-i\theta}v,d(e^{-i\theta}v))\\
       &=|v|^2\,d\theta .
 \end{aligned}
$$
The observation applies with $x=(m,v)$ and $h=a$, using a countable collection of charts and lifts. This proves (43). Integrating gives (44).

### Scope

For the corresponding spectral invariant and the derivative formula for generic curves in Jordan Floer homology, see [4]. The proof here gives (42)–(43) by the boundary equation (31), with explicit inner-disk margins, and handles the differentiation of the selected area directly. No Floer theorem is needed as an input.

For a fixed positive tolerance, (41) and (44) give simultaneous requirements. A disk exhibiting collapse must have very short cuts separating a lot of area per unit length. Over the whole angle interval, the directed arc sums must also be selectable in an interval of length $O(\varepsilon^2)$ with the margins in (42). Neither argument proves that these two requirements are incompatible.

[4] Joshua Evan Greene and Andrew Lobb, [*Jordan curves inscribe a positive measure of rectangles*](https://arxiv.org/abs/2604.17116), §§2 and 5, for the spectral invariant and derivative property in that approach.


## 14. What a polygonal limit must contain

Here and in §15, convergence of compact sets means Hausdorff convergence. This allows the approximating boundaries to fold, to make arbitrarily many traversals, and to have unbounded length. Write
$$
                  b=\sqrt{(1+\delta)/(1-\delta)}>1.
$$
Call a sequence collapsing at $b$ if every rectangle of longer-to-shorter side ratio at most $b$ on its $j$th member has circumradius below $\varepsilon_j$, where $\varepsilon_j\to0$. The following two results give restrictions on the *limit set* even when there is no convergence of parametrizations.

**Theorem.** Suppose a collapsing sequence of compact connected plane sets converges to a finite union $G$ of line segments. If $G$ contains the boundary of a convex polygon $C$ of positive area, then $C$ has two parallel sides on lines a distance $w>0$ apart whose projections along their common direction overlap for a length at least $bw$. Equivalently, the two sides contain the two long sides of an inscribed $w$ by $bw$ rectangle. Here one merges consecutive collinear sides.

The width $w$ is necessarily the minimum width of $C$, and its direction of measurement is unique up to sign. Indeed the contained rectangle has width strictly greater than $w$ in every other direction, and $C$ lies in the strip of width $w$.

In particular, one triangular loop anywhere in the limit rules out collapse. A square loop does too. The result holds even if interiors of the polygonal loops are outside the approximating disks. In the opposite direction, the four limiting boxes of §4 are examples where one must take account of long parallel sides.

### Crossing an edge of a limit set

We give details of a persistence argument that we will use twice. Split the network at all intersections and endpoints, merging overlaps. On each open edge there is, after passage to a subsequence, at most one additional exceptional point. At every other point the approximating sets cross arbitrarily short fixed subintervals of the edge about the point in strips of thickness tending to zero.

Here is a proof also valid for compact connected sets which are not paths. Replace each set by an arbitrarily thin connected open neighborhood, such as its open $1/j$-neighborhood. These neighborhoods are path connected. Contacts obtained for a *fixed* compact set in arbitrarily thin neighborhoods pass to that set by compactness. More precisely, for a sequence failing a given closed rectangle test with $R\ge r>0$, take the neighborhoods thin enough that the same test still fails, using boundedness at each index. For a collapsing sequence use $r=\varepsilon_j$.

Identify the given edge with $[0,1]$ by a similarity. On intervals $[h_j,1-h_j]$ with $h_j\downarrow0$ sufficiently slowly, the approximating neighborhoods near the edge lie in a thin strip, miss its two long sides, and have longitudinal projections becoming dense in this interval. This follows first on each fixed compact subinterval, by isolation from the other edges, and then by a diagonal choice. From any point in this part of the strip a path to a point outside must first leave through one of the two ends. Thus the projections reached by paths from the left and from the right are intervals abutting the respective ends, with at most a vanishing gap between them. Allow an empty side interval to have length zero. Pass to a subsequence on which their inner endpoints converge. Any point strictly to the left of the limiting right extent of the left interval is crossed from the left. The corresponding assertion holds from the right. At most one interior point is missed. The argument can be applied on finitely many edges at once. It works also on a simple regular curved arc in a coordinate chart that straightens it.

For an application, prescribe four supporting lines, one for each vertex in the coordinates of §1. Suppose the four linear equations on $(p,v)$ are nonsingular at a fixed $\lambda$, and the resulting rectangle meets four available crossings in the interiors of the specified segments. Then the rectangle persists, with arbitrarily small error in position, on all sufficiently late sets in the subsequence. To see this, express the four scalar rectangle equations
$$
        x_2-x_1-\lambda J(x_1-x_0)=0,\qquad
        x_3-x_0-\lambda J(x_1-x_0)=0                         \tag{47}
$$
in the four coordinates along the supporting lines. The derivative matrix is invertible since its kernel is the same space of infinitesimal solutions as for the line equations. On four crossing paths use their path parameters in a product box. Apply the inverse derivative matrix to (47). The result is their four signed longitudinal distances from the prescribed contacts, plus uniformly vanishing errors. On the two opposite faces for each parameter these have strict opposite signs after orienting each path. The box version of the intermediate value theorem gives a zero. This version follows by applying the fixed point theorem to the identity minus a positive multiple of the resulting map, clipped coordinatewise to the box. No monotonicity of a path is needed.

### The algebra of a fixed contact

For a fixed polygon and a fixed finite set of marked boundary points, omit finitely many positive values of $\lambda$. We describe the possibilities for rectangles with a marked vertex. Start at that vertex $P$, translating it to zero. A cyclic change of starting point may invert $\lambda$, so omit the reciprocals of the exceptional values too. Denote the other vertices by
$$
             Q=v,\qquad S=\lambda Jv,\qquad H=v+\lambda Jv .
$$
Assign each to a supporting line of its incident side. If the equations on $v$ from $Q,S$ have independent rows, they give
$$
                            v=a+c/\lambda
$$
for fixed vectors $a,c$. If $n\cdot H=h$ is the remaining line equation, then
$$
         (n\cdot Ja)\lambda^2+
          (n\cdot(a+Jc)-h)\lambda+n\cdot c=0.                \tag{48}
$$
Unless this is an identity there are only finitely many values to omit. For an identity, if $a,c$ are both nonzero, $c$ and $Ja$ are parallel to the line of $H$. They are also the directions of motion of $Q$ and $S$. Thus the three lines are parallel. If one of $a,c$ vanishes, one adjacent vertex is fixed and the other two move on distinct parallel lines perpendicular to the fixed side.

If the two rows are dependent, compatibility except at a single value requires the lines of $Q,S$ to pass through $P$. They are perpendicular. This completes the list. The derivation of (48) itself uses no convexity.

For a convex polygon the parallel cases place all four vertices on two parallel supporting lines, two on each. In the fixed-side case the two moving vertices are on these supports and their translates back along the supports are the fixed vertices. In the three-parallel case there are only two possible supports, and three distinct vertices of a rectangle cannot be collinear. If the singleton among the three is $H$, the coordinates of $P,H$ normal to the supports would have to average to the value of the other support, impossible. Otherwise the parallelogram identity puts $P$ on the singleton's support.

In the perpendicular case the polygon has a right angle at $P$ and $Q,S$ lie on its two incident sides. There is a small qualification here. If either of $Q,S$ is an endpoint other than $P$ of its side, the condition on the opposite vertex $H$ for infinitely many $\lambda$ requires a supporting line parallel to one of these sides. This again gives two parallel supports containing all four contacts. Indeed with one adjacent vertex fixed, the opposite vertex traces the line through it parallel to the other adjacent side. Otherwise one can omit finitely many additional values by the same line calculation.

### Selection on an inward rounding

Let $A=|C|$. Mark the vertices of $C$, all subdivision points from $G$ and the additional exceptional points in the crossing argument that lie on $\partial C$. There is one further finite list of ratios to omit. For each assignment of four polygon sides with normals $n_0,\ldots,n_3$, the determinant of the four line equations is a polynomial of degree at most two in $\lambda$. Its constant and quadratic coefficients are up to signs
$$
           [n_0,n_3][n_1,n_2],\qquad
           [n_0,n_1][n_2,n_3],
$$
where brackets are determinants. This follows by setting $\lambda=0$ and by taking the highest terms in the last two columns. If both products vanish, at least three normals are parallel, so a feasible rectangle on $C$ again has all four vertices on two parallel supports. Omit the roots of all nonidentically zero polynomials.

Round the corners of $C$ inward as in §1, preserving the edges away from shrinking corner neighborhoods. Apply §13 to each rounding, with $\theta=2\arctan\lambda$. Pass to a uniformly convergent subsequence of the selected functions, using the uniform diameter bound. Write $a(\lambda)$ for the limit, with the change of variable already made. For each $1/b\le\lambda\le b$ it is realized modulo $A$ by a nondegenerate rectangle on $C$. Indeed the roundings contain a common disk, so the two margins in (42) are positive on this compact interval. Their parametrizations converge uniformly and their speeds are uniformly bounded, with derivatives converging away from the finitely many corners. Hence arc integrals converge even with varying endpoints, by passing to convergent parameters. Coincident vertices would give zero modulo $A$.

For each nonexceptional $\lambda$, the limiting selected rectangle must have its four vertices on two parallel supports. Otherwise an unmarked rectangle persists by (47), contradicting collapse. A marked one has only the perpendicular possibility left. Put $P$ at the origin and the two sides on the positive axes, with $Q$ on the horizontal axis and $S$ on the vertical. They are interior points of those sides. The same contacts of the rounded rectangles are therefore still on the axes. If the rounded first vertex is $(x,y)$, then $v_y=-y$ and $0=x+\lambda y$. This is impossible since $x,y\ge0$ and the rounding omits the corner. This step prevents a right triangle, for example, from contributing only rectangles based at its right angle.

### Why the full factor $b$ appears

Suppose first that $C$ is not a rectangle. For the selected contact on two parallel supports, let $Q_*$ be the rectangular area and $w$ the distance between the supports. If the two directed arcs in §11 are along those supports, the area sum is $Q_*/2=\lambda w^2/2$. Indeed each arc can be replaced by its oriented straight segment and the two determinants give half the rectangle area. If the other pair is on the supports, the sum is $A-Q_*/2=A-w^2/(2\lambda)$, by completing the boundary traversal. Here the directed arcs run counterclockwise between adjacent vertices because the polygon is convex. The angle between the two successive directed radii on either of the first pair of arcs is $2\arctan\lambda$.

At each nonexceptional parameter $Q_*<A$, with a uniform strict gap by compactness of the inscribed rectangles and convexity. Hence $a(\lambda)$ stays on one side of $A/2$ throughout the interval by continuity and density. If necessary replace it by $A-a(1/\lambda)$, which makes it the lower choice. For a dense set of $\lambda$ tending to $b$, the two parallel sides therefore contain aligned segments of length $\lambda w$. Pass to a fixed pair among the finitely many choices and take the limit. Their overlap is at least $bw$.

If $C$ itself is a rectangle of width $1$ and height $H\ge1$ after scaling, suppose $H<b$. There are transverse inscriptions with one vertex in each open side for a whole interval of allowed shapes. Use the endpoints of the two centered diagonal vectors
$$
        (1,v),\qquad (-u,H),\qquad v=\sqrt{H^2-1+u^2},
                     \quad 0<u<1 .
$$
In other words the vertices are the positive and negative halves of those vectors about the center. Their absolute normalized dot product is
$$
                   \frac{Hv-u}{H^2+u^2}.
$$
For $H>1$ this tends to $(H^2-1)/(H^2+1)<\delta$ at $u=1$ and varies on every open interval. For $H=1$ use $(u,1)$ in place of $(-u,1)$, giving $2u/(1+u^2)<\delta$ for small $u>0$. Each contact moves along its side. Avoid the finite marked set and the finitely many singular ratios, which is possible since the assignment uses only two of each normal. Persistence contradicts collapse, proving the theorem.


## 15. Two convex bodies meeting at a point

There is a stronger conclusion for two lobes. In particular, making both lobes as long and narrow as one wishes in §14 does not resolve the problem of joining them.

**Theorem.** Let $C,D$ be compact convex plane sets with nonempty interiors and $C\cap D=\{o\}$. Put $G=\partial C\cup\partial D$. Given $b>1$ and $\rho>0$, there exist $r,\eta>0$ with the following property. Every smooth disk containing a disk of radius $\rho$ and having boundary at Hausdorff distance less than $\eta$ from $G$ inscribes a rectangle of side ratio at most $b$ and circumradius at least $r$.

There is no perimeter, curvature or parametrization hypothesis. Even the approximating disk that encloses the interior of only one of the two bodies is covered.

For later use we give the extension to a tree. Let $C_1,\ldots,C_N$ be compact convex bodies with pairwise intersections empty or single points. Several bodies may meet at one point. Make a bipartite graph with one node per body and one per contact point, joining a body to its contact points. Assume this graph is a tree. The opening of a body at a boundary point is the angle of its closed tangent cone there, in $(0,\pi]$. A smooth point has opening $\pi$. Write $G=\bigcup_i\partial C_i$.

For a sequence of smooth disks with boundaries tending to $G$, pass to a subsequence so that a fixed point in each $\operatorname{int} C_i$ is either always inside or always outside. Call the former bodies filled. This convention applies to every compact subset of the same interior for all sufficiently large indices, by connectedness and positive distance from $G$. The exterior of the union is connected. Here is an elementary verification. Enlarge the bodies by small open convex parallel neighborhoods. For sufficiently small enlargements the only overlaps occur at the prescribed groups, by compactness. Working out from a root, the intersection of a newly added neighborhood with the preceding union is a union of convex sets containing the parent contact, hence path connected. The enlarged union is simply connected, by splitting crossing loops using paths in that intersection. To see directly that any fixed exterior point can reach infinity outside the original union, cover the original union by the interior of a finite union of closed grid squares contained in the enlargement, with the point outside the squares. Use all squares meeting the union and a layer of their neighbors. If the point is trapped in a bounded complementary component, orient the edges of its grid boundary. They decompose into closed walks in the enlargement, with total winding number of magnitude one about the point. This contradicts simple connectivity. A generic grid translation avoids putting the point on a grid line. The unbounded region consequently has the outside sign on each of its compact subsets eventually. A uniform inner disk forces at least one filled body, by taking a subsequential limit of the inner centers and choosing a point off $G$ in the limiting inner disk.

**Tree assertion.** Assume all openings at the contacts are at least $\pi/2$. If the union of the filled bodies has an odd number of connected components, there is no collapse at any fixed $b>1$. In particular this holds if all bodies are filled. Also, irrespective of the other openings, a filled leaf body with opening less than $\pi/2$ at its only contact rules out even collapse for squares.

In particular any finite collection of convex bodies meeting pairwise just at one common point, with all interiors filled, is excluded. An acute body is a leaf, and otherwise all openings meet the angle hypothesis. There can then be at most four bodies. In the four-body case all four angles are right angles.

We will prove both assertions. The difference between exact squares and a fixed interval of shapes arises at a specific local calculation.

### A square on rays that survives perturbation

At a contact $o$ of convex bodies the rescaled boundaries tend locally to the union of the two boundary rays of each incident tangent cone. This follows, for example, by writing each boundary along its two one-sided branches out of $o$. The directions of the secants converge by convexity, and every sufficiently small radius occurs on each branch. Repeated rays are counted only once in the union.

Suppose there is a nondegenerate square on these rays, with none of its four vertices at the origin of the rays. If the circumcircle of this square misses the origin, collapse at fixed $b>1$ is impossible. To see this, normalize the four vertices by rotation and scale to
$$
            (x,y),\quad (x+1,y),\quad (x+1,y+1),\quad(x,y+1).
$$
Write $n_i$ for $J$ applied to the respective vertices. They are normals of the four supporting lines through the origin. The matrix of their line equations in the two coordinates of $p$ and the two of $v$ is
$$
 M(\lambda)=
 \begin{pmatrix}
 n_0^T&0\\
 n_1^T&n_1^T\\
 n_2^T&n_2^T(I+\lambda J)\\
 n_3^T&n_3^T\lambda J
 \end{pmatrix}.
$$
Expansion gives
$$
       \det M(\lambda)=-(\lambda-1)
                  \big(\lambda(y^2+y)+x^2+x\big).            \tag{49}
$$
The root at $1$ is simple exactly when the circumcircle misses the origin. Thus the kernel there is one-dimensional, generated by the square, and allowing $\lambda$ to vary makes the differential surjective. Indeed, if the derivative matrix applied to that generator lay in the range of $M(1)$, the derivative of the determinant would vanish, as is seen in a basis beginning with the kernel vector.

The boundary error may be much larger than the maximum square radius on an approximant. Under the collapse assumption choose scales $s_j\downarrow0$ with both $\varepsilon_j/s_j\to0$ and $d_H(\Gamma_j,G)/s_j\to0$, and dilate about $o$ by $1/s_j$. On bounded annuli the crossing argument of §14 applies on each ray. The paths used there can leave the annulus, since the whole rescaled curve is connected and also has points outside. Dilate the model square by a common factor in $(1,2)$ to avoid the finitely many exceptional points on the relevant compact ray intervals. Hold its first vertex fixed at a nearby point of the approximating curve. Use the other three longitudinal variables and $\lambda$ in (47). Their derivative is invertible by the preceding rank calculation, since fixing the first vertex removes the scale kernel and this vertex is nonzero. On a small box of width $2h$ the inverse derivative applied to the equations gives the four signed coordinate displacements with error $O(h^2)+o_j(1)$, by Taylor expansion in the *line* coordinates and uniform closeness to the lines. The face signs therefore give a zero as in §14. First take $h$ small enough to keep $1/b<\lambda<b$. The resulting radius in the original plane is bounded below by a positive constant times $s_j$, a contradiction.

The following are useful checks on the ray test.

* For two bodies, if at least one opening is at least $\pi/2$, a square on the rays with all vertices nonzero cannot have its circumcircle through the origin. Otherwise the four rays to the vertices lie in an open semicircle, in angular order with successive gaps $\pi/4,\pi/4,\pi/4$, by the inscribed angle formula. They are all distinct. Each of the two convex sectors must use two consecutive rays in the circular order, since the interiors of the sectors are disjoint. Each opening is at most $\pi$, so both must be $\pi/4$.
* With any number of bodies and all openings at least $\pi/2$, no three ray directions can occur at successive angular spacings $\pi/4,\pi/4$. The sector with the middle direction as an edge would contain one of the other rays strictly inside it. Thus the same circumcircle exception is impossible here too.
* Four perpendicular half-axes give the simplest application. Their centered diamond has $(x+1/2,y+1/2)=(0,0)$ in (49), so the second factor at $1$ is $-1/2$. The availability of $\lambda$ replaces the missing rank in the fixed-square equations.

### Excluding a hidden scale at a tangency

A single convex boundary cannot have squares shrinking to one point. More generally a square shrinking to a contact of convex bodies gives, on rescaling, either a square with four nonzero vertices on the tangent rays, or a square with a vertex at the origin of those rays. There is an extra possibility to check when the two bodies share a tangent ray.

We give the details, also for approximating convex polygons with corresponding contact points tending to $o$ and with the boundary rays of their cones converging to the prescribed rays. The incident polygons are assumed to converge to the bodies and meet pairwise just at the corresponding contact. Translate the contact to zero. Let $s$ be the greatest norm of a vertex of a shrinking square. Any limiting directions of vertices approaching zero on one of the incident boundaries lie on its tangent rays. For varying polygons this follows from containment in their tangent cones for the outer bound, and the following inner bound. Any direction strictly inside the limiting cone has a small sector about it at some positive radius lying in the interior of the limiting body. This sector is eventually interior to the polygons, by convexity and convergence, and the open segments back to the contact are interior. Thus intermediate directions cannot occur.

If $R/s$ stays bounded below, division by $s$ gives the stated nondegenerate square. If $R/s\to0$, all four points approach the same unit vector after division by $s$. Near that vector each contributing boundary is a graph with slopes tending uniformly to zero in coordinates along this ray. One justification is to rescale by $1/s$. The convex sets converge locally to their tangent cones by the two bounds just given. Near an interior point of a boundary ray, the boundary graphs converge uniformly to a line on a fixed interval, and slopes on a smaller interval lie between the secants to the ends. No three vertices of a square lie on one such graph, since two of the pairwise directions of three vertices make an angle of at least $\pi/4$.

At most two bodies can have the limiting ray, since their sectors have disjoint interiors. Thus two bodies must contribute, two contacts on each. The two contacts on either graph have to be adjacent, since the diagonals are perpendicular. The two secants must therefore have equal slopes. This is impossible. The two bodies lie on opposite sides of a separating line through zero, by convexity. In these coordinates the lower boundary of the upper body is convex and the upper boundary of the lower one concave. They are graphs from abscissa zero up to the intervals in question, with value zero at zero. Indeed projection along the ray gives these graphs by convexity, and the separating line, of slope $m$, bounds them from below and above respectively. The separating lines have slopes tending to zero since every limiting separating line must contain the common ray. The two secant slopes are respectively at least and at most $m$. Equality would require both graphs to agree with the separating line from zero through the secants, contradicting point intersection. This proves the assertion. For one body at a point other than a marked contact the same conclusion follows directly from the two-ray argument for a fixed body. For varying convex bodies at an unmarked point there is an even simpler argument given below.

A convex inscribed square has radius bounded below in terms of the inradius alone. In fact if its vertices are $(\pm a,\pm a)$, then at the upper right vertex a supporting normal has nonnegative components, by testing the two neighboring vertices. Hence the body contains no point with both coordinates strictly greater than $a$. The three other corners give the corresponding exclusions. Consequently it is contained in the union of the two strips $|x|\le a$ and $|y|\le a$. A disk of radius $\rho$ has a point outside both strips if $\rho>\sqrt2 a$, by moving from its center in the two outward coordinate directions. Thus $R=\sqrt2 a\ge\rho$. This also gives the assertion just used for varying convex bodies.

For openings at least $\pi/2$ a tangent square with a vertex at the origin is impossible. The other three ray directions would have successive gaps $\pi/4,\pi/4$, excluded above. With one acute opening in the two-body problem we will handle the possible zero vertex separately.

### Counting squares above a positive cutoff

We describe the parity argument to make clear what is stable under Hausdorff approximation. Use a continuous signed function $f$ positive in the chosen open region, negative outside its closure and zero on its boundary, for example signed distance. The equations for a square are
$$
                         f(c+J^k v)=0,\qquad 0\le k<4.
$$
Use the parameter space $v\ne0$ modulo $v\mapsto Jv$, with $c\in\mathbb R^2$. Count zeros modulo two in a relatively compact open part of this space, assuming none on its frontier. This counts each geometric square once. The four equations permute cyclically under a change of representative, which is harmless for mod-two counting.

For clarity, the definition for nonregular zeros is to perturb the four equations slightly and count regular zeros. On each local chart choose a representative and perturb by four constants times a smooth cutoff. On other representatives permute these changes accordingly. Approximate continuous equations first by smooth ones, averaging over the four representatives to respect the permutation. Finitely many charts suffice near the compact zero set. Their parameters span the four target directions there. The regular value theorem and Sard's theorem give regular perturbations. Two sufficiently small perturbations give the same parity by joining them and using the same argument on the product with an interval, keeping regular ends fixed. A compact one-dimensional manifold has even boundary count. This also proves homotopy invariance whenever zeros avoid the frontier throughout. It proves additivity over disjoint open parts containing the zeros.

We recall the total parity for a union of $k$ pairwise disjoint simple polygonal disks with disjoint closures. For a cutoff below all their square radii, including those of mixed squares, it is $k$ modulo two. Here is a direct verification.

1. Flatten an ear of a triangulated simple polygon by moving its tip to the midpoint of its base, then remove the redundant vertex. This keeps the disks disjoint and simple and ends with a triangle. Existence of an ear follows by taking a leaf of the dual tree of the triangulation in [2]. Redundant collinear vertices can be removed first. During each compact motion there are no arbitrarily small squares. Locally the boundary lies on at most two rays at a common apex, which cannot support a square. Two vertices on each of two nonparallel rays would have to be opposite on each, but the diagonal intersection would then have to be their common endpoint. The assertion is uniform by compactness of the family of embeddings. Mixed squares are bounded below by separation. Signed functions vary continuously, as follows from uniform boundary convergence and invariance of winding off the boundary.
2. Shrink the triangles about generic interior points, chosen so no four distinct points form a square. For sufficiently small triangles there are no mixed squares by compactness. The motion through positive sizes again has a uniform lower bound on radii.
3. A triangle has total parity one. Round its corners by §1 with no shrinking squares, then interpolate its positive smooth radial function to that of a noncircular ellipse around the same interior point. A compact smooth family of regular embeddings has no shrinking squares by the local graph argument. On an ellipse every inscribed parallelogram is centered, by a linear change to the circle. For a square its two radius vectors must also be perpendicular, giving just one unordered square. It is regular. Writing the ellipse as $z^T Bz=1$ with distinct eigenvalues, subtraction of opposite equations fixes the two center coordinates transversely. The sum fixes the radius and the difference of the two remaining quadratic values has simple angular zeros, since it is a nonzero multiple of a double-angle cosine in principal coordinates.

In these homotopies the lower cutoff can always be decreased first into the common zero-free range. The upper cutoff and a bound on the centers can be chosen large throughout.

One consequence is especially useful. Suppose $G$ has no square of radius $r_0>0$. A sufficiently small closed neighborhood of $G$ has none of that radius either, by compactness. Two signed functions agreeing in sign off this neighborhood give the same parity for $R>r_0$, provided both zero sets lie in the neighborhood. Indeed the linear interpolation has zeros only in the neighborhood. A sufficiently large upper cutoff and center bound make the parameter region relatively compact. This argument uses no control on the variation of either approximating boundary.

### Joining corners of opening at least a right angle

Consider $k\ge2$ convex polygonal corners at zero with openings at least $\pi/2$, separated by strictly positive angular gaps. Assume their rays carry no nondegenerate square. Each gap has angle strictly less than $\pi$. Replace the contact by $k$ tips, one in each exterior gap. More precisely, for each gap take the unit bisector $e$ pointing into it. Move the common endpoint of its two bounding rays to $t e$, keeping their directions unchanged. Truncate these translated rays on a small fixed circle around zero and join them to the old edges in the next annulus by short linear interpolations in the longitudinal coordinate. For small $t$ the gaps are disjoint, all $2k$ interpolations are in disjoint thin strips, and the bounded regions have been joined. The new arcs cut off the gaps, leaving zero inside. This pairs the branches across the exterior sectors.

There is no square on the union of the infinite translated pairs of rays. Each pair alone is square-free. Vectors to points of different pairs from zero have strictly negative scalar product, since their directions lie strictly inside gaps separated in both directions by angles at least $\pi/2$. If no pair of rays takes more than two vertices, some two opposite square sides have their endpoints on different pairs. Indeed, otherwise there would be two adjacent sides with both endpoints on the same pair, using three vertices there. The endpoints of each of the two opposite sides have negative scalar product. This would put zero in both open disks on these sides as diameters. Their interiors are disjoint. For three vertices on one pair, two are on the same translated ray. Measure projection along this ray from its translated tip. The remaining vertex on a different pair has negative projection, since the ray direction has nonpositive scalar product with the other gap and positive scalar product with its own bisector. But two square vertices on the ray force both remaining projections to be nonnegative. For adjacent vertices the projections repeat, and for opposite vertices they are between the two endpoint projections. This proves the claim.

For a fixed configuration of polygonal bodies with such contacts, this surgery introduces no squares tending to zero as $t\to0$. At a limiting point away from the junctions the pieces either lie at a fixed polygon corner or converge locally in slope to one straight line. At a junction the infinite translated-ray argument applies on the fixed smaller disk. Surgeries can be done in disjoint disks. Joining along a tree produces one simple polygonal disk, since each join removes one small open arc from each of $k$ distinct boundary circles and connects the remaining arcs in a single cycle around the junction. The signed regions converge off the old boundaries to the expected union of interiors.

### Completing the tree argument

Suppose there is collapse. If all contact openings are at least $\pi/2$, the ray test and the zero-vertex observation show that no junction has any nondegenerate tangent square. Four bodies at one point would force the four perpendicular half-axes and are already excluded. The small-scale argument then gives a number $r_0>0$ such that $G$ has no square of radius at most $2r_0$. It also shows that sufficiently accurate convex polygonal approximations with matching contacts and converging tangent rays have no squares of radius at most $r_0$ on their combined boundaries. Otherwise a limiting square of positive radius contradicts the choice of $r_0$, and a shrinking one was just excluded.

We give a few placement details for the polygonal approximations of the filled bodies. One may arrange strict exterior gaps and openings at least $\pi/2$, even at a common tangent. First approximate each body separately by convex hulls of finer boundary nets containing the contact points, each marked in cyclic order. The two one-sided directions at each mark converge to the tangent rays. If marks or net points are collinear on a face, bend the finite row slightly outward into a strictly convex chain, keeping the two extreme points, with changes in edge angles tending to zero. This can be done by a small concave quadratic height above the segment, choosing its slopes smaller than the positive turns at the two ends of the row. Keep marks also at straight boundary points by including neighbors on both sides.

Where the resulting angle is below $\pi/2$, it tends to $\pi/2$. Increase it to $\pi/2$ by moving the tip a small distance inward on its bisector and running the two slightly widened rays from the new tip back to the old edges. They meet those edges arbitrarily close to the old tip if the inward movement is small enough, and the three turns are convex. Thus these marked corners still converge with their rays. All polygon angles can be kept strictly below $\pi$.

We explain how to obtain strict room between the approximating sectors if the original angles sum to $2\pi$. Work with the incidence forest of the filled bodies, dropping junctions used by only one of them. Root each tree at a body. At each saturated junction designate a child body with opening strictly greater than $\pi/2$ if possible. Otherwise designate the parent. In that case the parent opening must be straight, since there are at most three bodies, all children have opening $\pi/2$, and the sum is $2\pi$. Thus any one body is designated at at most one nonstraight mark and possibly several straight marks.

Require a strict angular deficit relative to the original at its designated marks. This is possible with arbitrarily accurate approximations. At a designated nonstraight mark first apply an arbitrarily small invertible linear map to the inscribed net that narrows the angle, by contracting the direction perpendicular to its bisector. Before the map the inscribed angle is at most the original. Then bend the collinear rows so little that the strict deficit is preserved. Every straight mark now has a strict deficit too. The local corrections up to $\pi/2$ preserve these requirements because the designated openings are strictly larger than $\pi/2$. Process bodies in an order in which the designated body at each saturated contact precedes the others there. Such an order exists. The directed edges from each designated body to the others at its junction form an oriented forest, obtained by contracting the edge between the junction and its designated body in the incidence forest. When choosing any later body, make the errors at earlier designated contacts less than one fourth of the respective deficits. This gives the strict sum inequality everywhere. All changes can tend to zero with the mesh.

Now place the polygons working outward from the roots. At each step rotate the children by vanishing angles and translate them to bring the corresponding marks together, putting strictly positive gaps between the sectors. Indeed the new gaps can be assigned positive sizes summing to $2\pi$ minus the sum of the approximating openings, and tending to the old gaps. The resulting cones keep the incident bodies disjoint except at the mark by convexity. Nonneighbors have positive limiting separation and the finite forest gives no further placement constraints. The tangent rays at each approximating contact are square-free for large indices. Indeed a contrary sequence of unit-maximum-norm ray squares has a nondegenerate limit unless all four directions coalesce. In the latter case, within each body at most one of its rays is used, and at most two limiting sectors share a given ray. Two rays from a common point cannot support a square.

Fix a sufficiently accurate approximation and join its touching groups as above. There are still no squares of radius at most $r_0$ for sufficiently small surgery parameter. A positive limiting radius would give a square on the fixed approximating polygons and a zero limiting radius is excluded by the translated-ray argument. We obtain as many disjoint polygonal disks as there are connected components of the filled union. Outside an arbitrarily small fixed neighborhood of $G$, their signs agree with those of all sufficiently late members of the sequence. This follows by compactness on a large disk away from $G$, since the selected interiors are exactly the filled ones.

Use the parity comparison at $r_0$. If the number of components is odd, the approximating smooth boundaries must have a square of radius above $r_0$. This contradicts collapse.

For a filled leaf with acute opening at its only contact $o$, no square on the leaf can use $o$, since the whole convex leaf lies in that acute cone. Its square radii are bounded below by its inradius. By compactness all its squares stay a positive distance from the other bodies. Count just in the open part of square space with radius greater than half that inradius and all vertices farther than $\tau$ from the remaining bodies, with the usual large bounds on centers and radii. Choose $\tau>0$ less than half that distance. On the frontier there is no square with all vertices in $G$. Within this part the signed function of the leaf gives count one, by arbitrarily close convex polygon approximation and the convex inradius bound. Compare it with the actual signed functions there. At points farther than $\tau$ from the other bodies the signs agree off a sufficiently small neighborhood of the leaf boundary. Compactness keeps the interpolation free of frontier zeros. This proves the last assertion for a leaf.

### The remaining two-body case

With two bodies at least one is filled. If both openings are at least $\pi/2$, the filled graph has one component and the tree assertion applies. A filled acute body has already been treated. Thus the only remaining possibility is a filled body $C$ of opening at least $\pi/2$ touching an unfilled acute one $D$.

A tangent square avoiding the origin is excluded by (49). If no tangent square exists at all, the same cutoff comparison works directly with a single convex polygon approximating $C$. Only the case of a tangent square with one vertex zero remains. We detail it because merely checking four distinct rays would miss this case.

The three nonzero directions are spaced by $\pi/4$ in a sector of width $\pi/2$. The two rays of the broad cone cannot be used together, since the intervening ray cannot be in its interior. Thus the acute cone uses two consecutive directions. After a reflection if needed and a similarity put its two rays at angles $0,\pi/4$ and those of $C$ at $\pi/2,\pi/2+a$ for $\pi/2\le a\le\pi$. The square has the vertices
$$
                P=0,\quad Q=(1,0),\quad H=(1,1),\quad S=(0,1).
$$
Use the dilations by $1/s_j$ from the ray test. At a fixed positive distance from the vertex, the interior direction $(-1,1)$ has the inside sign and the opposite direction the outside sign, uniformly on small closed angular and radial neighborhoods. To justify the signs at these shrinking scales, join a point in the first sector radially to a fixed nearby interior point of $C$, and similarly in the other sector to a fixed point of the exterior. The distances of the radial segments from $G$ are bounded below by a constant times $s_j$ by convergence to the tangent rays. The boundary error is $o(s_j)$.

As before, choose a common dilation of the model avoiding the exceptional crossing positions and absorb it in the coordinates. Hold $Q$ fixed at a nearby point of the rescaled curve and take paths crossing the rays of $S,H$. Use
$$
             P=t(-1,1)+u(1,1)
$$
and the four variables $u$, the two longitudinal displacements of $S,H$, and $\lambda-1$. The four equations (47) have an invertible derivative in these four variables at the model. Indeed, for the exact rays and $Q=(1,0)$, they require
$$
             P_x+\lambda P_y=0,\qquad
             H=Q+\lambda J(Q-P),\qquad H_x=H_y,
$$
with $S$ then determined. At $t=0$ the first equation determines $u$ to first order, and the last determines $\lambda$.

Use $|t|\le h$ and a box of half-width $Mh$ in the other coordinates, where $M$ is large and fixed. Apply the inverse derivative to (47). The linear terms are the four displacements plus a fixed vector times $t$, and $M$ can dominate that vector. The errors are $O_M(h^2)+o_j(1)$. Thus the four pairs of signs on the corresponding faces are strict. Moreover at any simultaneous zero of the four equations, $u=O_M(h^2)+o_j(1)$, since the first linearized scalar constraint is $2u=0$. At such zeros on $t=\pm h$ the signed function of $P$ has the sign of $t$ by the preceding sector test. This suffices for a zero of all five equations. One may add a large positive multiple of $t$ to the fifth equation temporarily and remove it by homotopy, since on the two $t$ faces it already has the correct sign wherever the first four vanish. With the added term the box face signs give degree one modulo two by interpolation to the coordinate map. All these arguments use longitudinal coordinates only for estimates on the crossing paths. On the product of path intervals the final coordinate map can equivalently be replaced by affine interval coordinates having the same face signs.

The resulting rectangle has radius bounded away from zero in rescaled coordinates and ratio in the allowed interval. This last contradiction proves the two-body theorem. Its uniform constants follow by taking distances and maximum allowed radii tending to zero if no such constants existed.

### Scope

For example, two very long rectangles touching just at a corner cannot be a limit of a collapsing sequence at a fixed tolerance, regardless of their relative rotation. If the two incident quadrants are exactly opposite, their four rays already carry the centered square. In other positions the proof can instead detect a large square by parity. Two tangent circles are covered even when only one of their interiors is filled. These conclusions do not require the approximating curves to be formed by the particular surgeries used in the proof.

The tree assertion alone leaves open, for example, chains with acute corners at internal bodies and networks in which loops share whole edges. An arbitrary limit need not consist of convex bodies, and an unbounded sequence need not have a compact global limit. Neither §14 nor §15 settles the unrestricted conjecture.


## 16. Varying the shape at a singular inscription

The rank calculation in (49) has a version for curved edges and all rectangle shapes. It gives a restriction on the radii of rectangles on a limiting network. It does not use convexity, a bound on the approximating lengths, or the area selection theorem.

Let $G$ be a finite embedded graph with regular $C^\infty$ open edges, including a simple closed curve as a special case. Assume it is the Hausdorff limit of compact connected sets collapsing at $b>1$. Subdivide loops once if necessary. Use the crossing argument of §14 and pass to a single subsequence, marking the vertices and at most one additional point in each open edge. For a curved edge apply that argument in thin curvilinear strips over compact subarcs exhausting the edge, choosing their ends to tend to the endpoints sufficiently slowly. In the following, a set of dimension zero means that for every $s>0$ it admits interval covers of arbitrarily small sum of $s$th powers of lengths. Include the empty set in this convention.

**Theorem.** Let $I=(2\arctan(1/b),2\arctan b)$. Outside a subset of $I$ of Hausdorff dimension zero, the set of radii of *all* rectangles of directed diagonal angle $\theta$ on $G$ has Hausdorff dimension zero. For a specified angle in $I$, even an exceptional one, the same radius conclusion holds after removing the following two types.

1. A rectangle with a marked vertex $P$, where the other three contacts are unmarked and their tangents have the following special directions. Rotate so the rectangle has vertices $P,P+q,P+q+\lambda Jq,P+\lambda Jq$ in cyclic order, using the reciprocal ratio if appropriate. The three tangents, in this order after $P$, are parallel to $h,(I+\lambda J)h,Jh$ for a common nonzero vector $h$.
2. A rectangle with all contacts unmarked whose four tangent lines meet at a point on its circumcircle. In the order of the four vertices with first angular step $\theta$, their line angles modulo $\pi$ are
$$
           \beta,\quad \beta+\theta/2,\quad
           \beta+\pi/2,\quad \beta+\pi/2+\theta/2 .          \tag{50}
$$

For a finite straight network the two zero-dimensional conclusions can be replaced by finiteness. In particular, for a specified angle and such a network there are only finitely many radii apart from the two displayed types. Marked points from the crossing argument may depend on the sequence.

One consequence is useful without knowing the marked points. Suppose a differentiable family of squares on four smooth edge interiors has changing radius, with all four contacts moving at nonzero speeds on some open parameter interval on which the radius derivative is nonzero. Then collapse would require concurrent tangent lines as in (50) throughout this interval. Indeed one can restrict to any open subinterval avoiding the marks, and the concurrence condition is closed there. A failing instance with nonzero speeds gives an open interval of ordinary radii. For example four perpendicular half-axes have a family of centered squares whose four tangent lines pass through the center, strictly off the circumcircle. In contrast, take a circle through the origin and four vertices of a square on that circle, all different from zero. The four rays from zero to the vertices carry all positive dilations of that square and meet the exceptional tangent condition. This last observation concerns the rank test alone.

### The differential of the contact equations

Write $U$ for rotation by $\theta$ and put
$$
 X=L_\theta(m,v)=(m+v,m+Uv,m-v,m-Uv),\qquad R=|v|>0 .
$$
Take local defining functions for the four smooth edges. Their four scalar equations on $(m,v)$ have derivative with rows
$$
       (n_0,n_0),\quad(n_1,U^{-1}n_1),\quad
       (n_2,-n_2),\quad(n_3,-U^{-1}n_3),                       \tag{51}
$$
with $n_i$ the nonzero edge normals and vectors here read as covectors. Denote the rank by $k$. If allowing $\theta$ as an extra variable gives rank four, the contact persists on the approximants. To check this precisely, use the other description by four longitudinal coordinates on the edges and the angle, imposing the two vector equations
$$
     X_0+X_2=X_1+X_3,\qquad X_1-X_3=U(X_0-X_2).
$$
The common infinitesimal solutions in either description correspond bijectively, recovering $m,v$ by half-sum and half-difference. Thus the Jacobian in this description has rank four as well. Fix one variable so that the other four columns are independent. If fixing a contact, choose a nearby fixed point of the approximating set. Use the inverse derivative and the box argument following (49) for the remaining variables. The allowed angle interval is open, so there is room for this perturbation. Consequently the augmented rank is at most three whenever all four points are unmarked.

Here is the relation between that rank and the radius. On quadruples of plane vectors define the nondegenerate alternating form
$$
               \Omega(Y,Z)=\sum_{i=0}^3(-1)^i\det(Y_i,Z_i).
$$
It vanishes both on the image $V$ of $L_\theta$ and on the product $T$ of the four tangent lines translated to zero. For $V$ this follows by adding the terms for opposite vertices and using rotation invariance of the determinant. Both subspaces have dimension four, so each is its own orthogonal complement for $\Omega$. The annihilators of $T+V$ are therefore precisely the covectors $\Omega(Y,\cdot)$ for $Y\in T\cap V$. Such $Y$ have the form $L_\theta(\dot m,\dot v)$ with $(\dot m,\dot v)$ in the kernel of (51). For the extra angular column $W=(0,JUv,0,-JUv)$ one obtains
$$
          \Omega(Y,W)=-2\langle v,\dot v\rangle
                              =-d(R^2)(\dot m,\dot v).        \tag{52}
$$
Thus allowing the angle increases the rank precisely when the fixed-angle kernel has a direction changing the radius to first order.

If $k=3$, the rank cannot increase. For fixed $\theta$ retain three independent equations and apply the implicit function theorem. On this local one-dimensional manifold the radius is critical at the contact by (52). The dimension-zero critical value fact below, and a countable chart cover, prove the desired conclusion for these contacts.

### Loss of two ranks

The rank in (51) is at least two, using the first and third rows. Suppose it is exactly two. The normals $n_0,n_2$ are independent. Otherwise their rows span all pairs of multiples of one normal, and the second row cannot belong to that space since $0<\theta<\pi$. The row space is the graph of a linear map $B$ on the plane, with
$$
 Bn_0=n_0,\quad Bn_2=-n_2,\quad
 UBn_1=n_1,\quad UBn_3=-n_3.
$$
Both $B$ and $UB$ have trace zero. Expanding $U=I\cos\theta+J\sin\theta$ gives $\operatorname{tr}(JB)=0$, so $B$ is symmetric. It is reflection in the normal line of $n_0$, and $UB$ is reflection in the line rotated from it by $\theta/2$. This proves (50). Moreover
$$
                  n_i\cdot X_i=n_i\cdot(m+B^Tv)
$$
for all four indices, so the point of concurrence is $m+B^Tv$, at distance $R$ from $m$.

The fixed-angle kernel now allows any $\dot v$ by taking $\dot m=-B^T\dot v$. Its radius differential is nonzero. By (52) the augmented rank is three. Retain three independent equations with $\theta$ variable. On their two-dimensional solution manifold, all tangent directions at the given contact have $\dot\theta=0$, since the two-dimensional fixed-angle kernel is already the full kernel. Thus $\theta$ is a critical value of a smooth scalar function on that manifold. The set of such angles has dimension zero.

### Marked contacts

At a fixed angle, two specified distinct vertices in specified slots determine the rectangle uniquely. There are only finitely many such choices of marks. For just one mark, write
$$
             P,\qquad P+q,\qquad P+q+\lambda Jq,\qquad
             P+\lambda Jq ,
$$
where $\lambda$ is either $\tan(\theta/2)$ or its reciprocal. The three edge equations in $q$ have rank at least one. At rank two the solution for fixed $\lambda$ is locally isolated, giving at most countably many radii. Rank one means exactly that a common nonzero kernel vector $h$ gives the three tangent directions in the statement.

At rank one, adjoining $\lambda$ increases the rank to two. Indeed, otherwise the first and third equations among the three would force the normal at $P+\lambda Jq$ to annihilate $Jq$, since the first equation has no angular term. The normal at $P+q+\lambda Jq$ would have to do the same. The first of these facts gives $h\parallel q$, and the second is inconsistent with that normal also annihilating $(I+\lambda J)h$. Keeping two independent equations therefore gives a smooth curve on which $\lambda$ is critical at the contact. The critical value fact applies once more, and the change to $\theta$ preserves dimension zero.

For straight edges the ranks and the directions at a fixed angle depend only on the assigned lines. In the rank-three unmarked case the solutions of the fixed-angle equations lie on an affine line in $(m,v)$. Criticality of $|v|^2$ along that line gives at most one value, including when it is constant. In the rank-two marked case the linear equations give at most one solution. There are finitely many assignments, and (50) and the three prescribed tangent directions at a single mark permit only finitely many exceptional angles.

### The critical value fact

For a smooth real-valued function on a second countable smooth manifold, the set of critical values has Hausdorff dimension zero. Here is the short argument. Work in countably many Euclidean charts and induct on the dimension $d$, starting with discrete charts. At a critical point where some higher partial derivative is nonzero, take the first such order. A derivative of one order less vanishes with nonzero gradient, giving a local smooth hypersurface. For each derivative choice, the critical points in question on that hypersurface are critical for the restriction, so induction applies using countably many local charts. At points where every positive-order derivative vanishes, Taylor's theorem on a compact box bounds the oscillation between two such points within distance $r$ by $C_m r^m$ for every integer $m$. Subdivide into $O(r^{-d})$ boxes. For any $s>0$ choose $ms>d$ to make the sum of the $s$th powers of the image lengths tend to zero. A countable exhaustion completes the proof.

This last argument concerns the limit network. For the original question, vanishing of the allowed radii on the approximants does not by itself imply vanishing of those radii on the limit. Equations (49) and (52) quantify the information gained by allowing the shape to vary when the ordinary square equations are singular.


## 17. A parity test in the presence of extra edges

The graph in §14 need not bound convex pieces. In particular one can use an entire polygonal outline even when the limit set contains additional edges on both sides of it.

**Theorem.** Let $G$ be a finite plane graph of straight segments, subdivided at all intersections, which is the Hausdorff limit of boundaries of smooth disks containing disks of a common positive radius. After passing to a subsequence label each complementary face by its eventual inside or outside sign, as in §15. Assume the following.

* At no vertex of $G$ do three outgoing rays have directions $\alpha,\alpha+\pi/4,\alpha+\pi/2$ for any $\alpha$.
* The edges across which the face sign changes form an odd number of pairwise disjoint simple polygonal curves.

Then there is no collapse for any fixed $b>1$. Nesting of the sign-changing polygons is allowed. In particular, this applies to a single polygonal outline with arbitrary additional segments satisfying the direction hypothesis and leaving the face signs unchanged.

**Proof.** A sequence of shrinking squares on $G$ must eventually approach a vertex along a subsequence, and in a small neighborhood the network is exactly a union of rays. A square with a vertex at their common endpoint would give the excluded triple of directions. A square with nonzero vertices and circumcircle through the endpoint would have four directions spaced successively by $\pi/4$, also excluded. Every other ray square persists as a near-square on the approximants by (49). The proof of that test only uses convergence on annuli and connectedness. Under collapse there must consequently be a fixed $r_0>0$ below which $G$ has no squares, including the cutoff radius.

Use the region bounded with alternating signs by just the sign-changing curves. Its sign on each face is the prescribed one. This follows by crossing the edges from infinity on a generic polygonal path. Its signed function and the actual signed functions agree in sign outside any fixed neighborhood of $G$ for all sufficiently late indices.

We record why total square parity for disjoint polygonal *curves* counts their number modulo two even when their interiors are nested. Each individual curve contributes one by §15. All squares using more than one curve have combined count zero. To see this, put a color on each curve. For a fixed cyclic word of four colors, not all equal, take its parameter space of labeled squares modulo just the cyclic shifts preserving the word. Impose the four signed equations of the prescribed colors. This gives precisely the count for that word up to cyclic shift. Near a solution, using the signed function of the whole region instead only multiplies some equations by fixed signs, provided one uses signed distances and takes neighborhoods small relative to the separations. Hence these counts add to the total.

For the mixed word the stabilizer is either trivial or is generated by a half-turn. There is a simple parity argument that does not require moving the nested curves through one another. Let $f_i$ denote the respective signed distances, positive on the bounded side of each individual curve. In the trivial-stabilizer case the four equations take values in a fixed $\mathbb R^4$. In the half-turn case the word has the form $ABAB$. We explain below how to handle the possible contribution at small radii in both cases.

Truncate each signed distance so that it is $-1$ sufficiently far outside, leaving it unchanged near zero. At $R=0$ the four entries become the four functions evaluated at $c$, repeated according to color. They are independent of direction, and never vanish simultaneously because the curves are disjoint. Select any two distinct colors among the entries. The pair of values is a map of the center disk into $\mathbb R^2\setminus\{0\}$ equal to $(-1,-1)$ near its outer boundary. Lift its argument on that disk and interpolate the angle and positive length to those of $(-1,-1)$, keeping the boundary fixed. Use the same change at every occurrence of the two colors and then deform all remaining entries to $-1$. This homotopy is fixed by the stabilizer at every step.

For precision, allow $R=0$ while keeping its angular variable as a circle of parameters modulo the stabilizer. There are no mixed zeros for small $R$ by separation. Work on a large center disk and $0\le R\le L$. Choose $L$ so large that for $R\ge L/2$ some vertex is always far enough out to give an entry $-1$, and take the center disk so large that near its boundary all entries are $-1$ for $R\le L$. First interpolate to the constant vector near the large-radius end using a radial cutoff. The entry already equal to $-1$ keeps this interpolation nonzero there. At the other end, set the radius argument of the equations to zero in a small collar, interpolating back to its original value before leaving the zero-free range. Insert the preceding homotopy there, with a cutoff in the collar. Both ends and the entire side boundary now have constant value $(-1,-1,-1,-1)$. Linear interpolation on the whole parameter space to that constant vector respects the stabilizer and fixes the boundary. The mixed count is therefore zero, by exactly the perturbation argument in §15. This proves the parity assertion for nested curves.

All squares on the sign-changing polygons have radius greater than $r_0$ because those curves are contained in $G$. Their total parity is odd, and the cutoff comparison of §15 transfers it to the approximants. This proves the theorem.

**An orthogonal network.** If every edge of $G$ is horizontal or vertical, the forbidden triple cannot occur. A four-way crossing already gives the four perpendicular rays and rules out collapse at any fixed tolerance. At all other vertices there are at most three edges, and the number of changes when reading face signs around a point is even. Hence the sign-changing edges form disjoint simple cycles. A collapsing orthogonal limit would have to be free of four-way crossings and have an even positive number of these cycles. For instance a rectangle with a dividing segment joining its top and bottom sides cannot be such a limit, even if just one of the two cells is filled. Its sign-changing edges form one cycle whenever there is a filled cell.

The parity test alone leaves open two disjoint filled polygons connected by a retraced segment. The next section treats this issue using the orientation of the equations.


## 18. A signed count at a prescribed side vector

Parity alone has a limitation in §17. For two disjoint filled regions it gives zero. In a finite straight network we can keep the signs of the zeros, because variation of the rectangle shape separates the possible motions of its vertices.

**Theorem.** Suppose the boundaries of smooth disks converge in Hausdorff distance to a finite network $G$ of line segments. As in §17, fix the eventual signs of the complementary faces by passage to a subsequence. Each of the following conditions rules out collapse at any fixed $b>1$.

1. The edges separating opposite signs form exactly two disjoint rectangular curves, of arbitrary relative orientation, size and placement. This includes one rectangle in the interior of the other.
2. After a rigid motion the edges separating opposite signs are the boundaries of any nonempty finite stack of rectangles
$$
                  [0,w]\times [a_i,b_i],\qquad
                  1\le i\le m                                     \tag{53}
$$
where $a_i<b_i$ for all indices and $b_i<a_{i+1}$ when a successor exists. The heights and gaps may be different.

There is no direction hypothesis on any extra edges of $G$. The result covers a ladder of two straight rails with any finite set of rungs, irrespective of which cells are filled, as long as at least one is. Combine consecutive filled cells in (53). In particular two disjoint rectangular lobes joined by any collection of retraced segments cannot give the limiting signs of a collapsing sequence. No bound on the number of traversals of the approximants is used.

### Isolating translations of a rectangle

Here we use ordered rectangles. Fix a direction and write it as horizontal in the chosen coordinates. Fix also $w>0$. Under the collapse assumption we can choose $\lambda$ arbitrarily in $(1/b,b)$ with finitely many omissions so that the following holds. The ordered rectangles on $G$ with first side vector $(w,0)$ and first vertex on $x=0$ form a union of entire connected components of the space of all ordered inscriptions at $\lambda$. They are isolated there from the remaining components, and the only possible motion in such a component is vertical translation.

To prove this, use §16 for a nonexceptional ratio. There are just finitely many possible radii on $G$. For each assignment of four closed segments, the set of solutions in $(p,v)$ from §1, including $v=0$, is a compact convex polytope, since the constraints are linear. If it contains a nondegenerate inscription, the side vector is constant on it. Indeed a segment between two different vectors produces infinitely many nonzero lengths by strict convexity of the squared norm. The same fact precludes a segment from zero to a nonzero vector. Only finitely many polytopes occur. In a polytope with side vector $(w,0)$, a nonzero translation requires that all four supporting lines be parallel to the direction of translation. For a common normal $n$ to those lines the difference of the offsets for the first and fourth vertices is
$$
                         \lambda w\, n\cdot (0,1).
$$
Unless the lines are vertical this fixes $\lambda$. Drop these finitely many additional ratios. Thus the abscissa of the first vertex is constant on each polytope with the specified vector and on each connected component containing one. This proves the claim. The same argument applies in any rotated frame, and independently to finitely many choices of frame and $w$.

Let $f$ be a signed function of the region given by the face signs, with zero set consisting of the sign-changing rectangles' boundaries. In coordinates $(p,v)$ use its four values in the order of §1 as a map to $\mathbb R^4$. Use a bounded open neighborhood of the isolated components just described, with closure away from $v=0$ and no other zeros for contacts on the entire graph. The integer degree at zero equals that of the actual signed function for every sufficiently late approximant. In fact the two scalar functions have the same signs off any fixed sufficiently small neighborhood of $G$, so linear interpolation gives no frontier zero, by compactness. Under collapse the degree must therefore be zero.

The integer degree used here is the signed sum at a nearby regular value, with signs given by Jacobian determinants. Homotopy invariance and additivity follow by the regular perturbation argument of §15 with oriented one-dimensional boundaries. There is no cyclic quotient in this calculation. We evaluate the degree on the face model, independently of any folding on the actual curves.

### The count for a stack

First consider the pose with horizontal side $(w,0)$ and vertical side $(0,h)$, $h=\lambda w$, and first vertex $(0,t)$. Let $F=\bigcup_i[a_i,b_i]$. On the face model the possible $t$ form exactly
$$
                           F\cap(F-h).
$$
Omit the finitely many ratios for which $h$ is a difference of two endpoints. Each nonempty interval
$$
             J_{ij}=[a_i,b_i]\cap[a_j-h,b_j-h]
$$
then has positive length and its two endpoints are determined one constraint at a time.

Up to one common sign, its contribution to the degree is
$$
 \begin{array}{c|c}
 \text{constraints active at the left and right endpoints}&
                   \text{contribution}\\ \hline
 i,\ j-h &+1\\
 j-h,\ i &-1\\
 \text{both from the same interval}&0 .
 \end{array}                                                   \tag{54}
$$
Here $i$ denotes the lower pair's interval and $j-h$ the shifted interval for the upper pair. For $i=j$ these are still distinguished.

We verify the signs and the absence of any endpoint regularity assumption. Put $p=(x,t)$ and $v=(u,s)$. Near the interval of solutions the four horizontal inward distances from the respective walls are
$$
       d_0=x,\quad d_1=w-x-u,\quad
       d_2=w-x-u+\lambda s,\quad d_3=x-\lambda s .
$$
Thus $d_0+d_1=d_2+d_3$. Use the signed functions $\min(d_k,m_k)$, where $m_k$ is the smaller vertical distance to the two ends of the corresponding band, positive inside its height interval. These give the correct signs and zeros locally, so one may interpolate from signed distance. In a sufficiently small neighborhood of the solution interval at least one whole pair has both its vertical margins strictly positive, since the two pairs never meet ends simultaneously.

Homotope these functions to $d_k-(-m_k)_+$ by linear interpolation. At a simultaneous zero the pair with positive margins has both $d_k=0$. For the other pair the equations require $d_k\ge0$. The equal sums force these distances to vanish as well, and then all margins must be nonnegative. Thus the zero set does not change. Next replace the two lower margins by the common margin at $t$ and the upper ones by that at $t+h$, interpolating the margins themselves. The same argument applies throughout, since vanishing of all four $d_k$ makes the substitutions exact.

Write
$$
   L(t)=\operatorname{dist}(t,[a_i,b_i]),\qquad
   U(t)=\operatorname{dist}(t,[a_j-h,b_j-h]).
$$
The four equations are now $d_0-L,d_1-L,d_2-U,d_3-U$. Subtract the sum of the first pair from the sum of the second to get $2(L-U)$. Keeping three independent original rows besides this one leaves a constant invertible linear system in $(x,u,s)$ for fixed $t$, with translations depending continuously on $t$. The determinant sign is independent of the two bands. The remaining one-dimensional degree is given by the signs of $L-U$ just outside the interval. It is positive at the left when the lower interval starts last and negative at the right when the shifted upper interval ends first. Reversing a single overall sign gives exactly (54).

Suppose first that every band has height at least $bw$. Choose a generic $h$ close to $w$ and strictly below $bw$. Each self interval contributes $+1$. Only neighboring bands can contribute mixed intervals, since an intermediate band alone is taller than $h$. Each neighboring gap shorter than $h$ contributes $-1$, by (54). The total is therefore, up to that common sign,
$$
        \#\{\text{bands}\}-\#\{\text{neighboring gaps shorter than }h\}
                        \ \ge\ 1.                              \tag{55}
$$
This contradicts the vanishing degree.

For example, three filled vertical rectangles of width one and height three, with gaps $1/4$ and $2$, give a signed count of magnitude $3-1=2$ for a generic $h$ close to one. For two such rectangles with gap $2$ the count also has magnitude two, although their parity vanishes. The calculation takes place on the limiting face model.

If a band has height $H<bw$, choose its two horizontal walls as the supports, using a rotated frame with first side length $H$ across them. Take a generic ratio with $1/b<\lambda<\min(b,w/H)$, possible by the strict inequality on $H$. Then $\lambda H<w$. The isolated components have to translate parallel to those walls. The only points of the face model on the two prescribed lines belong to the chosen band. Thus only its self interval contributes, and (54) gives magnitude one. This proves the stack assertion.

### Two arbitrary rectangular outlines

Call a longest pair of walls the long sides, choosing either pair in a square. Use a generic $1/b<\lambda<1$ so that the longitudinal displacement is shorter than those walls. In the nested case, use the outer rectangle's two long walls. The inner curve misses those lines, so the very same isolated count consists of one self interval.

For disjoint closed rectangles, call them $A$ and $B$. Write $S_A$ for the infinite closed strip bounded by the lines of the long sides of $A$, and define $S_B$ similarly. Use the isolated components for the short side of $A$, across its strip, with the ratio just specified. A pair of vertices across $S_A$ at a common longitudinal level that uses a point of $A$ must use two points of $A$. Indeed both long walls are present over the entire height of $A$ and the closed rectangles are disjoint. Thus unless $B$ contains a segment across $S_A$ perpendicular to its walls, the only contribution is the self interval of $A$. It has magnitude one. Interchanging the roles shows that collapse requires such a segment in each direction.

Two such segments in nonparallel strips must intersect. Let $P\subset B$ go across $S_A$ and $Q\subset A$ across $S_B$. Their supporting lines intersect at some point $z$. Along the line of $P$, its part in $S_A$ is precisely $P$. The line of $Q$ lies in $S_A$ at least on $Q$, and $P$ lies entirely in $S_B$. For an explicit verification, take unit directions $e,f$ of $P,Q$ and half-lengths $a,c$. Relative to $z$ their midpoints are $s e,t f$. Orthogonal projection of $Q$ onto the line of $P$ lies in $P$, since $Q\subset S_A$. Similarly the projection of $P$ onto the line of $Q$ lies in $Q$. Thus with $k=e\cdot f$,
$$
              |s-kt|+|k|c\le a,\qquad
              |t-ks|+|k|a\le c .
$$
Adding the first bound to $|k|$ times the second gives $(1-k^2)|s|\le(1-k^2)a$. Similarly $|t|\le c$. Hence $z\in P\cap Q$, contradicting disjointness. For parallel strips the two segment requirements imply mutual containment of the two width intervals, so the strips agree. This is the stack case and finishes the proof.


### A convex outer boundary with arbitrary interior edges

A further consequence drops both the angle condition of §17 and any restriction on how many inner outlines occur. Suppose the outside of a convex polygon $C$ is on the negative side, its boundary is a sign-changing outline, and every other sign-changing edge lies strictly inside $C$ and away from its boundary. Additional edges with no sign change may be anywhere. Then collapse is impossible.

Indeed §14 supplies two supporting walls a distance $w$ apart with overlap $[a,d]$ of length at least $bw$. In their frame choose a generic $h=\lambda w<bw$ and use the isolated components above. The only model configurations on the two prescribed lines are the translations over $[a,d-h]$. There are no contacts with any inner outline on these lines.

Here is why the single-band count still has magnitude one when the ends of $C$ are oblique. Near the two wall segments the signed equations can be taken to be minima of the wall distance $d_k$ and the two affine inward inequalities for the adjacent sides, normalized to have longitudinal coefficients $+1,-1$. Along each wall they are the distances from its longitudinal endpoints. All other distinct supporting inequalities are strict on that closed wall. Simultaneously replace the two affine inequalities in each equation by their evaluations on the wall, keeping the longitudinal coordinate fixed. Throughout this interpolation a zero requires $d_k\ge0$. Near the compact solution interval at least one whole pair has both end inequalities strict, by $0<h<d-a$. Thus that pair has both $d_k=0$, forcing the same for the other pair by the equal sums. This preserves the zero set. Now shorten the two wall intervals linearly to their common intersection $[a,d]$ in the end inequalities. Their intersection stays fixed and one pair still has strict end inequalities in a uniform neighborhood of each solution. The same argument applies. These homotopies may use a sufficiently small common neighborhood by compactness of the interval and homotopy parameters. We have reached the single-band calculation of (54), contradicting the required zero degree.

For example, the limit can contain two convex polygons sharing a side, with their filled union convex. Even if the common edge survives as a long slit and extra branches accumulate on the exterior, such a finite polygonal network cannot be the limit of a sequence with the stated signs and uniform collapse.

The use of an interval is essential in this proof. It allows a choice avoiding every accidental coincidence of support spacings in a finite network, even when that network contains many edges traversed twice in the limit. The argument does not yet treat arbitrary configurations of filled regions or limits of unbounded complexity.

## 19. The signed count on limits with infinitely many curved arcs

There is a way around both finiteness steps in §18. The key point is that the required measure-zero statements can be made in two variables at once. This also lowers the differentiability required of the edges. None of the measure-zero statements in this section assumes collapse.

**Theorem.** Let $G$ be a compact subset of the plane contained in the union of countably many regular $C^1$ arcs and a set $E$ satisfying both
$$
      \{|x-y|:x,y\in E\}\quad\text{has Lebesgue measure zero}. \tag{56}
$$
and
$$
                          \mathcal H^1(E)=0.                 \tag{57}
$$
There is no local finiteness, disjointness, or summability requirement on the arcs. The set $E$ may be empty. For instance both conditions hold if $E$ is compact and can be covered at arbitrarily small scales $r$ by $o(r^{-1/2})$ disks of radius $r$, since pairs of disks then give $o(r^{-1})$ intervals of length $4r$ and the disks themselves have total diameter tending to zero.

Fix an orthonormal frame, an origin and a number $w>0$. For almost every $\lambda>0$, the ordered rectangles on $G$ with first side $(w,0)$ and first vertex on $x=0$ can be separated from all other rectangles to arbitrary precision in the following sense. In the space of all contact solutions at that ratio with first side length between $w/2$ and $2w$, the specified subset has arbitrarily small relatively open and closed neighborhoods. In particular every connected component meeting the subset is contained in it.

Consequently the two rectangular-outline and stack conclusions of §18 hold with this $G$ in place of a finite straight network. The sign assumption now means that outside $G$ the eventual inside and outside of the approximants agree with the prescribed model on every compact subset. The same conclusion holds for a convex polygonal outer boundary with a known pair of parallel sides overlapping for a length greater than $w/b$, where $w$ is their separation, and with all remaining sign-changing boundaries a positive distance inside. This last version uses a ratio in $(1/b,b)$ with longitudinal displacement less than the overlap. No bound on the lengths of the approximants is imposed.

For example one can add to a rectangular outline an infinite sequence of curved branches accumulating on an edge, or countably many internal circles with a common point of tangency, provided the limit is covered as in the theorem and the prescribed signs off it are retained. The branches may have infinite total length. The proof below also gives the assertion simultaneously for any countable collection of prescribed frames, origins and widths, by intersecting full-measure sets of ratios.

### The radius and the shape

First the set of pairs $(\theta,R)$ realized by rectangles on $G$ has planar measure zero, where $0<\theta<\pi$ and $R>0$ are the angle and radius in §16. We may replace the exceptional set by the part of $G$ outside the covering arcs, a Borel set.

For contacts on regular arcs, use the four equations of §16 in $(m,v,\theta)$. They are $C^1$. Write $k$ for the fixed-angle rank and $l$ for the full rank. The linear calculation (52) gives the following three possibilities.

* At $l=4$ the local solutions are contained in a $C^1$ curve, whose image in $(\theta,R)$ is null.
* At $l=k=3$ retain three independent equations. Their solution surface has dimension two. Along tangent directions on this surface keeping $\theta$ fixed, the radius differential vanishes by (52). The differential of $(\theta,R)$ on this surface has rank at most one.
* At $k=2$ the reflection calculation of §16 gives $l=3$. On the corresponding solution surface the angle differential is zero at the contact, so the same rank bound holds.

In the last two cases use the elementary equal-dimensional critical-value theorem on the map of the solution surface to the $(\theta,R)$ plane. For clarity, on a compact coordinate box where its derivative is bounded and has oscillation below $\eta$ on squares of side $r$, the image of each such square containing a rank-deficient point lies in an $O(\eta r)$-neighborhood of a segment of length $O(r)$. Sum the area bounds over $O(r^{-2})$ squares and let $\eta$ decrease to zero. A countable collection of charts and arc assignments suffices. The use of the pair $(\theta,R)$ avoids taking critical values of a scalar $C^1$ function on a surface.

If two contacts lie in $E$, their distance is $2R$, $2R\sin(\theta/2)$ or $2R\cos(\theta/2)$. The assertion follows by (56) and slicing at fixed $\theta$. With exactly one exceptional contact $P$, use the variables $(P,q,\lambda)$ and the other three arc equations from the marked-contact calculation of §16. Their rank in $(q,\lambda)$ is at least two. Indeed at rank one in $q$ the extra column increases the rank, as proved there. Two equations therefore give charts parametrized by $P$ and one real variable. The product of $E$ with a bounded interval has zero two-dimensional Hausdorff measure by (57), as is seen by covering the interval by $O(1/r)$ pieces for each covering disk of radius $r$ of $E$. Locally Lipschitz maps preserve this null property. This completes the two-variable assertion. All claims involving images of null sets can equivalently be read with outer measure.

By Fubini, for almost every ratio the set of first side lengths is null, using the cyclic order starting at $m-Uv$ in §16, in which $\lambda=\tan(\theta/2)$ and the first side length is $2R\cos(\theta/2)$.

### The angle of the first side at a prescribed length

Fix $w$. Parametrize the first side by $w e^{i\phi}$ and the second by $ih e^{i\phi}$ with $h>0$. We claim that the realized pairs $(\phi,h)$ have planar measure zero.

If one contact is in $E$, its opposite contact and that contact determine $(\phi,h)$ locally smoothly, since the diagonal vector is a rotation by $\phi$ of $(\pm w,\pm h)$, with the appropriate signs. The inverse is regular for $h>0$. Here $E\times G$ has zero two-dimensional measure on the factors involving regular arcs by (57). For two opposite contacts in $E$ use (56) directly on the diagonal length. This proves the claim in the exceptional case.

For a pair of regular arcs consider chords of length $w$ between them. Where the two-variable derivative of squared distance is nonzero, those chords lie in countably many $C^1$ curves of chord parameters. For almost every $\phi$ there are at most countably many such chords in direction $\phi$, by the one-dimensional critical-value theorem for the direction on these curves and local isolation at regular values. If either horizontal pair of the rectangle is such a chord, fixing it leaves $h$ to be determined along a line perpendicular to it. At most countably many lines meet $G$ in positive length. Indeed $G$ has sigma-finite one-dimensional measure, and distinct lines meet only in null sets. Thus after omitting countably many directions the set of possible $h$ here is null for almost every $\phi$.

It remains possible that both length-$w$ chords are critical for distance. All four tangents are then perpendicular to the first side. To cover this case use the variables $(p,\phi,h)$. At the contact let $e=e^{i\phi}$. In the four linearized contact equations discard nonzero scalar factors from the normals. The first two rows are $e\cdot dp$ and the last two are $e\cdot dp-h\,d\phi$. Two independent equations give a surface on which $d\phi=0$ at the contact. Apply again the equal-dimensional critical-value argument, now to $(\phi,h)$. This proves the claim. Equivalently one may use compact subarcs in the countably many implicit-function charts when applying Fubini to the regular-chord part.

Consequently for almost every $\lambda=h/w$, the possible directions at length exactly $w$ form a null set.

### The transverse coordinate and passage to the degree

For the fixed vertical direction, almost every vertical line meets $G$ in a countable set. Apply the one-dimensional critical-value theorem to horizontal projection on each arc and omit the null projection of $E$. On any such line the possible vertical separations form a countable set. The set of pairs $(x,h)$ arising from two points of $G$ vertically separated by $h$ on abscissa $x$ is measurable, by compactness on bounded closed ranges. By Fubini, for almost every $h$ the abscissas form a null set.

Take a ratio satisfying all three null assertions. In any connected set of solutions meeting the specified subset, side length is constant by the first assertion. Direction is then constant by the second, and abscissa by the third. There is also a direct way to obtain the neighborhoods needed for the integer count. Within the exact length and direction slice choose missing abscissas on either side of zero. Compactness keeps these two cuts free of solutions for sufficiently small angular and length bands around the target. At exact length $w$ place two missing direction cuts within this angular band, one on either side of the required direction. Shrink the length band so the direction cuts remain free of solutions throughout it, again using compactness. Finally choose missing lengths within that band on either side of $w$. The resulting open boxes, with a harmless large bound on the remaining center coordinate, have no contact solution on the frontier and shrink onto the specified subset.

The signed comparisons of §18 now go through. In the stack and strip models the desired translations form finitely many intervals. Near their union the model has no other inscriptions at the chosen ratio. This follows from the local equations used to compute (54), including the equal sums of the two pairs of inward distances. For other model contacts compactness permits the boxes to be chosen small enough to omit them. In using the two-rectangle proof take the strip with no other perpendicular segment as there, or reduce to the stack. Thus a nonzero degree for the model gives an inscription of radius bounded below independently of the approximation index.

The proof isolates the count near a specified side vector. It does not imply that the available widths or directions for the entire limiting set are discrete.

## 20. Passing a square count through an occupied radius

Section 17 assumed a condition on the directions of the edges. Here we remove it. We also allow countably many smooth arcs. The new point is that one can choose a perturbation of the square test on a fixed radius even if the limiting set has squares at *every* radius near zero.

**Theorem.** Suppose $G$ is compact and covered by countably many regular $C^\infty$ arcs. Suppose smooth disk boundaries converge to $G$ in Hausdorff distance and off $G$ their signs eventually agree on compact subsets with the signs of a model region. Suppose the model boundary is contained in $G$ and consists of an odd finite number of pairwise disjoint smooth or simple polygonal Jordan curves. Nesting is allowed. Then there is no collapse at any fixed $b>1$.

Here a smooth boundary component can equivalently be parametrized by a smooth embedded circle. The model may include both kinds of component. In particular a single nonconvex polygonal outline with arbitrary additional limiting segments and smooth arcs is covered. There is no angle requirement and the extra arcs can accumulate. The assertion extends to an even number of model components if there is a positive-measure set of radii at which the model has no square and its square count above the radius is odd.

The underlying result is a comparison principle for arbitrary signed tests. It is useful even when the limit itself has no distinguished parametrization.

### Square families at a fixed radius

For $r>0$ let
$$
  Z_r=\{(m,v): |v|=r,\ m+J^i v\in G\ (0\le i\le3)\},\qquad
                  T(m,v)=(m,Jv).
$$
For almost every $r$, no connected component of $Z_r$ meets its image under $T$, $T^2$ or $T^3$. This is stronger than saying that one cannot find a continuous path relabeling a square.

We prove the assertion. Smooth arc pieces can be extended locally beyond their endpoints, or one can cover an isolated endpoint by an additional smooth line segment. Use countably many local assignments of smooth curves to the four points. The rank in (51) at $\theta=\pi/2$ is at least two. Where it is at least three the solutions are covered by countably many smooth curves and isolated points, by retaining independent equations. These contribute at most countably many points at almost every radius, by the one-dimensional critical-value theorem for the radius on the curves.

At rank two the normals at opposite vertices $0,2$ are independent by §16. Their equations solve for the center as a smooth function $m=M(v)$ in an open chart. Substitute this in the remaining two equations. Where a derivative of one of these two functions of $v$ is nonzero, use the first such order at the solution. A derivative of one order less vanishes with nonzero gradient. For each such choice, the relevant solutions are therefore covered by countably many smooth curves, and again contribute at most countably many points at almost every radius.

It remains to analyze points where both substituted equations vanish to infinite order. The calculations in this paragraph are statements about all derivatives at such a point. We say functions agree to infinite order if their difference and all its derivatives vanish there. For $i=0,1,2,3$ the map $M(v)+J^i v$ lies on its assigned smooth arc to infinite order. In coordinates straightening that arc, the normal component vanishes to infinite order. Taking determinants of the derivative, and using invertibility of the coordinate change, gives
$$
                   \det(DM+J^i)=0\quad\text{to infinite order}.
$$
For $i=0,2$ this yields $\det DM=-1$ and $\operatorname{tr}DM=0$ to infinite order. The other pair gives symmetry of $DM$. Thus, to infinite order, $DM$ is of the form
$$
                 \begin{pmatrix}a&c\\ c&-a\end{pmatrix},
                            \qquad a^2+c^2=1 .
$$
Commutation of mixed derivatives gives $a_y=c_x$ and $c_y=-a_x$ to infinite order. Differentiating the norm identity now gives
$$
                  a a_x+c c_x=0,\qquad a c_x-c a_x=0
$$
to infinite order. The coefficient matrix is invertible, so all positive derivatives of $DM$ vanish. In particular the map
$$
                        v\longmapsto (M(v)-DM(v)v,DM(v))       \tag{58}
$$
has all positive derivatives zero at every one of these points.

Consequently, apart from the countable-at-almost-every-radius part, all the square configurations lie in planes of the form
$$
                         m=A+Bv,\qquad
          B=\begin{pmatrix}a&c\\ c&-a\end{pmatrix},\quad a^2+c^2=1, \tag{59}
$$
with labels $(A,B)$ in a countable union of compact sets of upper box dimension zero. To see the last assertion, restrict to compact boxes inside the charts and to the closed set where both residual functions and all their derivatives vanish. On this set (58) has oscillation $O_N(s^N)$ in a square of side $s$, for every $N$, by Taylor's theorem. There are $O(s^{-2})$ squares in the box. Thus for every $\eta>0$ its image can be covered for sufficiently small $t$ by $O_\eta(t^{-\eta})$ balls of radius $t$. This is the asserted upper box dimension bound. We use it because it also applies to products of any two of the compact label sets, by multiplying their covering numbers.

Two different planes in (59) are disjoint if the matrices agree. If the matrices differ, they meet at just one $v$, because the difference of two distinct matrices of the displayed form is invertible. The radius at which they meet is
$$
                    \big|(B-B')^{-1}(A'-A)\big| .
$$
All such radii form a null set. Indeed this is a locally Lipschitz function off $B=B'$ on countably many products of the compact label sets. One can restrict first to matrix differences of norm at least $1/n$. Thus for almost every $r$ the different planes, restricted to that radius, are disjoint.

There is a small topological issue here. Countably many sets of labels need not have closed union. Partition the union into countably many disjoint compact sets by taking each compact label set minus the preceding finite union. The resulting relatively open part can be partitioned into countably many disjoint compact pieces. Indeed within a compact set of upper box dimension zero one can use arbitrarily small boxes with all faces missing the set, since every coordinate projection is null. These give a countable basis of relatively open and closed sets. Cover the relatively open part by such basis elements and subtract the finitely many earlier elements successively.

At a nonexceptional $r$, intersect $Z_r$ with the configurations carried by each such compact piece. These are disjoint compact sets. Add the remaining points as singletons, of which there are at most countably many. We use the fact that a compact connected metric space cannot be partitioned into more than one and at most countably many nonempty disjoint closed sets. Here is a proof. In a compact metric space a component is the intersection of its relatively open and closed neighborhoods. Indeed take the nested finite-chain classes of a point, allowing steps shorter than $1/n$. Each class is open and closed, and their intersection is connected, since otherwise the classes would eventually be trapped in two separated neighborhoods meeting both and could not be chain connected. It follows that in a continuum $K$, a component of a proper closed subset meets its relative frontier in $K$. Otherwise a relatively open and closed neighborhood of that component inside the subset could be chosen disjoint from the frontier by compactness, giving a nontrivial open and closed part of $K$.

Now start with a continuum meeting two partition members. To avoid the next closed member $F$ while retaining this property, do nothing if it is already missed. Otherwise take a point in a different member $F'$. In the current continuum cut away the open $t$-neighborhood of $F$ for $0<t<\operatorname{dist}(F,F')$. The component of the remaining closed set through the chosen point reaches distance $t$ from $F$ by the frontier fact. It therefore meets two members and misses $F$. Iterating gives nested nonempty compact sets with intersection missing every member, a contradiction.

Apply this fact to any connected component of $Z_r$. If not a singleton, it lies in one compact piece of labels. Its label varies continuously by compactness and uniqueness, and is constant since the compact piece is totally disconnected. Thus the whole component lies on one plane (59). No such plane contains both $(m,v)$ and $(m,J^k v)$ for $k=1,2,3$ and $v\ne0$, since $B$ is invertible. This proves the assertion on components.

### An angle change compatible with relabeling

Fix a radius satisfying the preceding assertion and for which the set of realized directed angles at that radius is null. Almost every radius has both properties, the latter by the two-variable conclusion of §19. We can choose a function with values $\pm1$ on $Z_r$, locally constant there and changing sign under $T$. For each component, separate it from its three translates by a relatively open and closed neighborhood disjoint from its translates, using the compact component fact above. The unions of each such neighborhood with its translates form an invariant open cover. Take a finite subcover, subtract the preceding invariant sets in order, and assign alternating signs on the four parts in each remaining set.

Extend the sign to a continuous $[-1,1]$-valued function $g$ on the ambient parameter space, still with $g(Tx)=-g(x)$, equal to the chosen constants on a neighborhood of $Z_r$. For example use disjoint small distance neighborhoods of its two compact sign sets with constant values near the sets and linear cutoffs to zero. The two sets are interchanged isometrically by $T$. If $Z_r$ is empty simply take zero.

Identify the plane with $\mathbb C$. For a small number $u>0$ put $\tau=u g(m,v)$ and take as consecutive vertices
$$
        m+e^{-i\tau/2}v,\quad m+i e^{i\tau/2}v,\quad
        m-e^{-i\tau/2}v,\quad m-i e^{i\tau/2}v.                \tag{60}
$$
These are rectangles of radius $|v|$ with directed angle $\pi/2+\tau$. The formula cycles the four vertices under $T$. For all sufficiently small $u$, every contact on $G$ at $|v|=r$ would lie where $|g|=1$, by compactness and the definition of $Z_r$. Choose $u$ arbitrarily small so that neither $\pi/2+u$ nor $\pi/2-u$ is realized at $r$, using the null angle set. Formula (60) then has no contact on $G$ at the cutoff. The same holds on a sufficiently small closed neighborhood of $G$.

### The comparison

Let two signed models have zero sets in $G$ or sufficiently close to it, and agree in sign off the small neighborhood in the last paragraph. For (60) their counts modulo two on $|v|>r$ coincide. Use the interpolation of the scalar functions and the compactness bounds of §15. The perturbed equations obey exactly the same cyclic permutation rule as the square equations. In particular no frontier contact arises during interpolation. If the reference model has no square at the cutoff, $u$ may be taken sufficiently small that deforming $u$ back to zero for this model gives no frontier contact either.

This proves the following more general implication. If there is a positive-measure set of radii $r$ at which the fixed model has no square of radius $r$ and its square parity above $r$ is odd, then for every $b>1$ the actual curves eventually have rectangles of ratio at most $b$ and radius bounded below by a fixed positive number. Choose a good $r$ in this set. Choose $u$ as above with $\sin u<(b^2-1)/(b^2+1)$, also small enough for the reference homotopy. The nonzero parity implies an actual zero above $r$, since a map with no zero on the compact test region would have zero count.

For the stated theorem the model has a positive lower bound on all its square radii, by local regularity or the two-ray test and separation of distinct components. Its total parity is odd by §§15 and 17. For smooth components the same calculation follows by fine inscribed polygonal approximation. On short arcs the tangent directions lie in a uniformly small cone, so the approximating polygons have no shrinking squares there, and nonlocal parameters stay apart. The signed interpolation at a fixed smaller cutoff therefore preserves parity. This proves the theorem.

In particular the old angle restriction in §17 can be dropped altogether, even for junctions carrying a continuum of small squares. What the comparison preserves is the parity above a cutoff on a reference model for which that cutoff is empty. The construction of (60) supplies the missing freedom when the larger limit set itself has no empty cutoff.

## 21. A test using chords of a finite-length continuum

The count can also be used without a smooth covering of the whole limit. In this section the assumptions on the extra part of the limit concern only its length, its tangent directions and the multiplicities of its chords. A set of exceptional points of length zero may have a distance set containing an interval. We will make no distance-set assumption here.

Let $G$ be compact and connected with $0<\mathcal H^1(G)<\infty$. Define
$$
 \begin{split}
 D&=\{(m,v):v\ne0,\ m+v,m-v\in G\},\\
 D_r&=\{(m,v)\in D:|v|=r\},\qquad \pi(m,v)=(m,|v|),\\
 N(m,r)&=\#\{v:(m,v)\in D_r\},\qquad
 M(r)=\int_{D_r} N(m,r)\,d\mathcal H^1(m,v).
 \end{split}                                                    \tag{61}
$$
The two orientations of each chord are counted separately. These counts are measurable. On compact radius bands away from zero the condition of having at least $k$ points in a fiber is a countable union of compact conditions obtained by prescribing a positive minimum separation. We call a line direction frequent if it is the tangent direction on a positive-length subset of $G$. Directions are taken modulo $\pi$. The precise meaning on an arbitrary continuum is given below.

**Theorem.** Use the convergence and sign hypotheses of §20, with the odd finite collection of disjoint model curves, replacing the smooth covering of $G$ by the finite-length assumption above. Suppose that

1. there is no $\beta$ for which all four directions $\beta+j\pi/4$, $0\le j\le3$, are frequent, and
2. in every sufficiently small interval $(0,s)$ there is a set of radii of positive Lebesgue measure on which $M(r)<\infty$.

Then there is no collapse for any fixed $b>1$. In the second hypothesis it suffices that the multiplicity $N(m,r)$ be essentially bounded on $D_r$ for each of the indicated radii, with bounds allowed to depend on $r$. One can replace the first hypothesis by the weaker requirement that the set of all ordered squares $(m,v)$ on $G$ has zero two-dimensional Hausdorff measure.

Thus with the model and direction hypotheses, collapse would force $M(r)=\infty$ for almost every $r$ in some interval $(0,s)$. This conclusion concerns *one* limit set, even if the approximating curves have unbounded lengths. We will also give a version of the test that needs only the absence of cyclic relabeling in square components at the chosen radii.

### Elementary length facts

We include the details needed for using derivatives on $G$. A compact connected set $L$ of finite length in any Euclidean space is the image of a Lipschitz path. To see this for a nonsingleton, take a maximal $t$-separated collection in $L$ for small $t>0$. In each open ball of radius $t/3$ about a chosen point, the distance from that point on $L$ takes every value in $[0,t/3)$, so the ball contains length at least $t/3$. The number of points is at most $3\mathcal H^1(L)/t$. Join points at distance at most $3t$. The graph is connected since otherwise the closed $t$-balls from different components separate $L$. Traverse a spanning tree twice at constant speed on $[0,1]$. The paths have uniformly bounded speeds, come within $t$ of every point of $L$, and stay within $3t$ of $L$. A uniformly convergent subsequence as $t\to0$ gives the assertion. Constant paths take care of singletons.

Except for a length-null set, a Lipschitz path image can be covered by countably many regular $C^1$ arcs. Here are some details of this familiar consequence of the one-dimensional differentiation theorem. The path is differentiable almost everywhere, and null parameter sets have length-null images. Points with zero derivative also have length-null image. Indeed for each $\eta>0$ exhaust these points by sets on which the difference quotient from the point has norm at most $\eta$ for all distances less than $1/k$. Subdivision into intervals shorter than $1/k$ bounds each image measure by $\eta$ times the parameter length. Take the increasing union and then let $\eta$ tend to zero. On the remaining set use Lusin's and Egorov's theorems to take countably many compact pieces covering almost all parameters, with continuous nonzero derivative on each piece and uniform convergence of the first-order remainders divided by distance to zero there. For the latter use the supremum of the normalized remainder over distances at most $1/k$. On each complementary gap of a compact piece interpolate the two values and the two derivatives by a cubic. After rescaling the gap to unit length and subtracting the left affine function, the derivative in the original coordinate is bounded by a constant times the changes of the two endpoint derivatives from the secant slope. This tends to zero on shrinking gaps. Linear continuation at the outside ends gives a $C^1$ extension with the specified jets. Take local regular subarcs around the compact piece.

Two $C^1$ arcs meet with different tangent lines only at countably many points, by isolation in the parameter pair. Thus the tangent direction on $G$ read from this cover is unambiguous almost everywhere and independent of the cover up to a null set. Countably many directions at most can be frequent. We also use the following fact about a Lipschitz path. Its velocity vanishes almost everywhere on the inverse image of a length-null set. In fact, where the derivative is nonzero some scalar coordinate has nonzero derivative. Group those parameters according to a positive lower bound for the absolute difference quotients from that parameter at all sufficiently short distances, then subdivide into sufficiently short intervals. On each group that coordinate has a Lipschitz inverse. Its values in the projection of a length-null set have null preimage.

We will slice sets $F$ of finite or zero $\mathcal H^2$ by levels of a Lipschitz real function. Almost every slice has respectively finite or zero $\mathcal H^1$. To check this, cover $F$ at successively smaller scales with sets of diameters $s_i$ whose sums of squares are bounded, or tend to zero in the null case. For a level $t$ sum $s_i$ over covering sets whose enclosing value intervals contain $t$. The integral of this bound is at most the Lipschitz constant times the sum of squares. Fatou's lemma gives the claim, since for every fixed scale the eventual sums dominate the covering content on that scale.

### The regular part of the chord projection

The set $D$ has finite $\mathcal H^2$ by the Lipschitz parametrization of $G\times G$ and the linear change from endpoints to $(m,v)$. Chords with an endpoint in a length-null subset have zero $\mathcal H^2$, by covering the product of the null set with a bounded parameter interval as in §19. In particular almost every chord for this measure is carried by a product of two regular arcs. Use countably many such products as ambient surfaces in $(m,v)$.

On such a surface the projection $\pi$ has rank two except when the chord is normal at both ends. Indeed its kernel requires $dm=0$ and $dv\perp v$, and then the two endpoint velocities are opposite. Precisely the same common-normal condition makes the differential of $|v|$ on the surface vanish. This exception is null in the product. For a fixed first endpoint the other must be on its normal line and have tangent perpendicular to that line. Such intersections on the second arc are transverse and countable. Fubini proves the claim in the two parameters.

The regular parts of the surfaces are covered by countably many smaller charts on which $\pi$ is bi-Lipschitz and whose images are embedded $C^1$ surfaces in $(m,r)$-space. Distinct image surfaces meet with different tangent planes on a set of zero $\mathcal H^2$, by the implicit function theorem. Discard from the image these intersections and the images of all the exceptional chords just described. The discarded set is $\mathcal H^2$-null. Its entire inverse image in $D$ is null as well by the inverse charts and the nullity of the original exceptions. Enlarge the discarded image to a Borel null set if needed. This choice makes the exceptional chords a union of whole fibers of $\pi$.

Consequently for almost every $r$, $D_r$ has finite length, its exceptional chords have length zero, and at each remaining $(m,r)$ all the projected tangent planes of its chords agree, with the radius a submersion on the common plane. This is a statement about tangents to the carrying charts at the contacts. The set $D_r$ itself need not be a manifold.

### What prevents a change of angle

Fix such an $r$ with $M(r)<\infty$. Choose $0<a<\pi/2$. Form the compact set
$$
 Y_r=\{(d_1,d_2)\in D_r^2 : d_i=(m,v_i)\text{ with common }m,\
             v_2=i e^{i\alpha}v_1,\ |\alpha|\le a\}.          \tag{62}
$$
Here $i$ denotes multiplication by the imaginary unit in the formula for $v_2$. The directed angle in excess of a right angle, $\alpha$, is a smooth single-valued function near this compact set. We claim it is constant on *every connected component* of $Y_r$.

First each component $K$ has finite length. For $t$ small compared with the diameter of $K$, take a maximal $4t$-separated set of points of $K$. The component through each point of the intersection of $K$ with its closed $t$-ball reaches the sphere by the frontier fact in §20. The components so obtained are disjoint compact connected sets. At least one of the two projections of each such set to $D_r$ has diameter at least $t/\sqrt2$, hence length at least that much. For either projection the sum of the lengths of the projected sets is at most $M(r)$. Indeed the number of projected sets containing a chord $d=(m,v)$ is bounded by $N(m,r)$, since their preimages are disjoint and a second chord must have the very same midpoint and radius. Thus the number of chosen points times $t$ is bounded by $2\sqrt2 M(r)$. Their $4t$-balls cover $K$. Letting $t$ decrease proves the finite-length assertion.

Parametrize $K$ by a Lipschitz path. At almost every parameter where one chord is exceptional both velocities vanish, since the exceptional set is a union of whole fibers and has length zero on $D_r$. At almost every remaining parameter the two velocities belong to the respective carrying tangent planes before projection. This follows by considering countably many charts and differentiating along parameters returning to each chart. Isolated parameters for each chart form a countable set.

Write the common projected velocity as $(\dot m,0)$ and choose a second vector $(\widehat m,1)$ on the common projected tangent plane. Both vectors lift uniquely to each of the two chord tangent planes. In the $v_i$ coordinate their lifts have the form
$$
             \dot v_i=\omega_i Jv_i,\qquad
             \widehat v_i=v_i/r+c_i Jv_i .
$$
On a product of endpoint curves the two velocities at either endpoint are parallel. Add the two zero determinants for the endpoints and divide by two to get
$$
       0=\det(\dot m,\widehat m)+\det(\dot v_i,\widehat v_i)
         =\det(\dot m,\widehat m)-r\omega_i .                  \tag{63}
$$
Thus $\omega_1=\omega_2$. The angle difference has derivative zero almost everywhere on the path. It is Lipschitz and therefore constant. This proves the claim without any assertion that the full set of values of $\alpha$ has measure zero.

### Square components and the tangent hypothesis

For the first hypothesis of the theorem, consider the set of all ordered squares on $G$ in $(m,v)$ coordinates. Projection to either opposite pair of vertices is the restriction of an invertible linear transformation. Hence squares using any exceptional endpoint outside the regular arc cover contribute zero $\mathcal H^2$. In the smooth coordinate calculation (51), which only needs $C^1$ here, rank at least three also contributes zero $\mathcal H^2$, by local containment in curves. At rank two, (50) prescribes perpendicular tangents at each opposite pair. For almost every pair in $G\times G$ having perpendicular tangents, both directions are frequent. Indeed fixing the first point forces the second tangent to have one specified direction, and the set where that direction is not frequent has zero length in this fiber. Apply Fubini in regular local arc coordinates in both orders. Apply this observation to each opposite pair. Formula (50) now requires a quadruple of frequent directions as in the first hypothesis, proving the asserted nullity of the square set.

Slicing, $Z_r$ of §20 has zero length at almost every $r$. A connected set of positive diameter has length at least its diameter by distance projection, so every component of $Z_r$ is a singleton at these radii. In fact what we need below is only that no component of $Z_r$ meets its image under a nonidentity cyclic shift. One can use this condition directly on a positive-measure set of the small radii with $M(r)<\infty$, in place of hypothesis 1.

### Adding the angle as an unknown

Choose a good $r$ as above below all model square radii. Choose $a$ small enough that $\sin a<(b^2-1)/(b^2+1)$ and the model has no contacts at $r$ for $|\alpha|\le a$, by compactness. The components of $Y_r$ meeting $\alpha=0$ lie there entirely by (63). They are exactly the square components, and none meets a cyclic translate. Write the order-four operation on (62) as $(v_1,v_2)\mapsto(v_2,-v_1)$, keeping $m$ fixed. It changes the sign of $\alpha$.

As in §20, cover the central slice by finitely many invariant relatively open and closed sets in $Y_r$ contained in $|\alpha|<a/4$, each the union of four disjoint cyclic translates. This is possible by first taking neighborhoods of components, since each component under consideration lies in the slice and misses its three translates. Subtract the earlier invariant sets successively and assign values $a/2,-a/2,a/2,-a/2$ cyclically on each remaining set. Assign zero on the remaining complement. The resulting continuous $g$ changes sign under a cyclic shift and satisfies $\alpha\ne g$ everywhere on $Y_r$.

Use coordinates $(m,v,\tau)$ in (60), with $v=e^{i\alpha/2}v_1$ and $\tau=\alpha$ on $Y_r$. In these coordinates the cyclic operation is $T(m,v,\tau)=(m,Jv,-\tau)$. Extend $g$ continuously, with $|g|\le a/2$ and the same sign rule, to the ambient variables. Disjoint small neighborhoods of its two nonzero compact level sets with cutoffs suffice. Test five equations on the region $|v|\ge r$, $|\tau|\le a$, with the usual large outer bounds. The first four equations are signed contact at the vertices of (60), the fifth is
$$
                         \tau-g(m,v,\tau)=0.                   \tag{64}
$$
This extra equation avoids any need to solve implicitly for a continuous choice of $\tau$ as the pose changes. There are no simultaneous zeros at the angle ends, and at $|v|=r$ there is none with the four points on $G$. Compactness again allows a small neighborhood of $G$.

The quotient count modulo two works exactly as in §15. The action is free for $v\ne0$, cycles the first four entries and negates the fifth. Perturbations in small disjoint translates of a chart are extended by this rule. Regular zeros in the quotient are counted without orientations, and the regular homotopy has a compact one-dimensional zero manifold in the quotient with even boundary count. Thus the interpolation from the model to the approximants preserves parity. On the model deform $g$ to zero. The cutoff was chosen free of all model shapes in the entire angle interval. At $g=0$ the last equation sets $\tau=0$ transversely and the count is just the ordinary model square count. For instance one can extend a regular perturbation of the four square equations constantly in the angle coordinate near zero and retain the fifth equation unchanged. The parity is odd. Hence there is a contact on every sufficiently late approximant of radius above $r$ within the allowed shape interval. This proves the theorem.

The same proof works with a model having odd square parity above the chosen cutoff and no square exactly there. It does not require that the model be free of smaller squares.

## 22. Simultaneous crossings in any connected limit of finite length

There is a second way to use finite length. This one needs no restrictions on chord multiplicities, tangent directions, exceptional sets or limiting signs.

**Theorem.** Suppose compact connected plane sets converge in Hausdorff distance to a compact set $G$ of finite one-dimensional Hausdorff measure and collapse at $b>1$. Then every convex polygonal boundary contained in $G$ has parallel supports a distance $w$ apart whose sides have projected overlap of length at least $bw$. In particular $G$ cannot contain the boundary of a triangle, a square or a noncircular ellipse.

More generally, suppose four regular embedded $C^1$ arcs in $G$ carry a $C^1$ one-parameter family of ordered inscribed rectangles of ratio strictly between $1/b$ and $b$. A different ratio is allowed at each parameter. Assume all four contacts move with nonzero speed at a parameter in the interior of the family. Then the contact equations at that parameter cannot have rank four, even with the angle as an additional variable, in the sense of §16.

The length bound is on the limit alone. One may replace it in the family assertion by finite length in an open neighborhood of each of the four initial contacts. In particular the approximants need no bound on their lengths or on the number of times they turn back. The point of this assertion is the word *simultaneous*. On a single very short arc a connected approximant can approach a point separately from two sides without ever crossing it there.

### Proof of the family assertion

Suppose the rank is four. Shorten the parameter interval to a nontrivial closed interval $I$ about the specified parameter. Parametrize the four arcs by arclength $s$, writing $s_i(t)$ for the four contact coordinates. We can require all four $|s_i'(t)|$ to be bounded below by a common $c>0$, with the arcs in disjoint small neighborhoods. Work inside slightly larger compact subarcs. In orthonormal coordinates each arc there is a graph $y=f(x)$ with $|f'|\le 1$, continuing a little past the ends. Either abscissa or arclength can serve as its local coordinate, so take $s=x$ from now on, decreasing $c$ if needed.

Use four scalar equations as in §16 on the four vertex coordinates and the angle. Keep four independent columns, uniformly invertible on $I$ after further shortening. There exists $\eta>0$ with the following property, valid for every sufficiently small $l>0$ and every $t\in I$. If the approximant has a crossing of each graph over
$$
              [s_i(t)-l,s_i(t)+l],\qquad |y-f(x)|<\eta l,
$$
then it has a rectangle within the allowed range of ratios and with radius bounded below by half the minimum family radius. To see this, take the four selected variables on intervals of half-width $l$, using the crossing paths for the vertex variables. Fix any unselected vertex on its crossing at the prescribed abscissa, or fix the angle if that is the unselected variable. The inverse of the selected derivative applied to the equation residuals gives the four selected coordinate increments plus a uniform $o(l)+O(\eta l)$ error by uniform differentiability. For small $\eta$ and then small $l$ the opposite-face signs give a zero as in (47). The angle stays strictly in range by compactness. One may work on path connected open thickenings of the approximants as in §14, chosen to preserve the absence of rectangles above that fixed lower radius. The same argument uses paths closed up to their two ends in the crossing strip.

Here is the estimate giving all four crossings at once. Choose a large fixed integer $M$. On each graph divide the abscissa range into cells of length $Ml$, retaining the cells meeting the contact range. Use the extra graph length at either end so that these are full cells. In the flattened coordinates $(x,y-f(x))$ call a cell bad if $G$ meets either horizontal side of the closed cell strip of height $2\eta l$ centered on the graph. For a bad cell take a point of $G$ on one of these sides. A ball of radius $\eta l/8$ about that point misses the graph, stays within distance $2\eta l$ of it for small $l$, and contains length of $G$ at least $\eta l/8$ by distance projection and connectedness. The balls have bounded overlap by their abscissas. Within our fixed neighborhood, the measure of the $2\eta l$-neighborhood of the compact graph with the graph removed tends to zero by finite length. Thus
$$
               l\,\#\{\text{bad cells}\}=o(1)\quad(l\to0)       \tag{65}
$$
for each fixed $M,\eta$. In this estimate use a compact graph slightly longer than the cell range to avoid any endpoint effects.

For fixed $l$ there are only finitely many good cells. All sufficiently late approximants miss both horizontal sides of each good strip, and their points in the strip have abscissas dense to within $l/4$ of every abscissa at distance at least $l/4$ from the ends, by convergence to the graph. From each such point a path to the outside of the strip must first leave at one of its vertical ends. The projected intervals reached from the left end together form an initial interval, and those reached from the right form a final interval. The gap, if any, has length at most $l$, allowing either interval to be empty. Apart from a set of abscissas of length at most $8l$ per cell, a window of half-width $l$ is strictly inside one of the two reached intervals. A subpath crosses that window, by taking first and last passage at its ends. This estimate allows the gap to depend on the approximant.

It follows that the bad abscissas for each graph have total length at most $o(1)+C/M+O(l)$, by (65) and the number of cells. Pull back to $I$ by the monotone maps $s_i$, multiplying the bounds by at most $1/c$. Choose $M$ large, then $l$ small, then the approximation index large. The union of the four exceptional parameter sets has measure strictly less than $|I|$. A single parameter gives all crossings. The resulting rectangle contradicts collapse, proving the family assertion.

### Polygonal and elliptic consequences

For the polygon repeat the selection and algebra of §14 with the vertices of the polygon as the initial marks. For each assignment of its sides with determinant polynomial not identically zero, the solution coordinates are rational functions of $\lambda$ away from the roots. Mark in addition each contact point which is constant as a function of $\lambda$ for one of these assignments. This is still a finite set. Exclude the finitely many exceptional ratios in the marked calculation of §14 and the zeros of the speeds of the nonconstant rational contacts. Each such speed can vanish only at finitely many parameters because some coordinate has nonzero rational derivative.

Now any unmarked selected rectangle off two parallel supports has nonsingular contact equations and lies in the interiors of its assigned sides. Its rational family remains on the sides on a small open interval, and all contacts move with nonzero speed. This contradicts the family assertion. Marked rectangles are handled exactly by (48) and the inward rounding argument, neither of which uses the structure of $G$ away from the polygon. The last part of §14 therefore gives the full overlap factor $b$. For the special case where the polygon is itself a rectangle of aspect ratio less than $b$, the transverse family at the end of §14 has moving contacts and gives the same contradiction directly.

For an ellipse with semiaxes $A>B>0$, take the four points
$$
                   (\pm A\cos t,\ \pm B\sin t)
$$
using all combinations of signs. For $t$ near $\arctan(A/B)$ they give allowed shapes, and all contacts move. To check rank at fixed shape, write $D=\operatorname{diag}(A^{-2},B^{-2})$ and take the two radii $v=(A\cos t,B\sin t)$ and $Uv=(-A\cos t,B\sin t)$ for a rotation $U$. The two differences of opposite quadratic equations impose the two center coordinates independently, since $Dv$ and $DUv$ are independent. The remaining equations are $v^TDv=1$ and $(Uv)^TD(Uv)=1$. In polar coordinates their radial derivatives coincide and are nonzero at the solution. Their angular derivatives are opposite and nonzero since the two polar angles are supplementary, the axes differ and neither coordinate vanishes. Thus the fixed-angle rank is four. This proves the elliptic assertion.

For example, no matter how many small loops or branches accumulate along the sides of a triangle, if the whole connected limit has finite length, that triangle alone rules out uniform collapse. The statement concerns a triangle actually present in the limit. An inscribed disk in the approximants does not imply the presence of any of these particular curves in the limit.

## 23. One analytic convex outline among arbitrarily many other components

The parity comparison of §20 is a global count. Even two disjoint circles give zero in that count. Here we can select just one outline and keep all other sign-changing components out of the count. The central geometric point is a rigidity property of right triangles sliding around a convex curve.

**Theorem.** Let $C$ be a regular real analytic strictly convex Jordan curve. Suppose the boundaries of smooth bounded disks converge in Hausdorff distance to a compact set $G$ containing $C$. In an open neighborhood $V$ of $C$ assume the following.

* The signs of the disks agree eventually on compact subsets of $V\setminus G$ with the two sides of $C$, with either choice of which side is positive. Use a thin annular neighborhood for $V$ if necessary.
* The set $G\cap V$ is covered by countably many regular $C^1$ arcs together with a set of zero length, where length means $\mathcal H^1$.
* The closed attachment set $K=C\cap\overline{G\setminus C}$ has length zero. If $C$ is a circle, assume also that the angular coordinates of points of $K$ have a difference set of measure zero, modulo $2\pi$, and that the length-null remainder in the preceding condition is contained in countably many Lipschitz path images.

Then for every $b>1$ the boundaries eventually inscribe rectangles of side ratio at most $b$ and radius bounded below by a fixed positive number. The bound need not be uniform over the possible $C$ and $G$.

For instance, take an arbitrary finite collection of disjoint nested or separated analytic strictly convex outlines, with a change of sign across one of them, and join them by arbitrary finite networks touching the chosen outline in finitely many points. More generally only a neighborhood of that one outline matters. The other pieces may have any geometry there consistent with the three hypotheses and are unrestricted farther away. Countable attachment sets meet the extra condition for circles. If the whole limit has finite length then both covering requirements are automatic by §21. No length estimate on the approximating curves is involved.

### An area identity for two diagonal directions

First suppose $C$ is a smooth strictly convex curve. Given two nonparallel directions $e,f$, there is exactly one inscribed parallelogram with diagonals in those directions. In an invertible linear coordinate system with those directions as axes, write the horizontal chord midpoint as $(X(y),y)$ and the vertical one as $(x,Y(x))$. The two continuous functions extend to the ends of the projection intervals by strict convexity. A fixed point of $x\mapsto X(Y(x))$ gives a common midpoint. No such point can be on the boundary, since a boundary midpoint would require both chords to be points and the tangent to have both directions.

At a common midpoint normalize the two half-lengths separately to one, putting the four contacts at the coordinate unit vectors and their negatives. At the right and left contacts any supporting normal satisfies $|n_x|>|n_y|$, by strict support against the upper and lower contacts. Thus the absolute values of the two derivatives $dx/dy$ there are below one. The analogous statement holds at the upper and lower contacts for $dy/dx$. Consequently $|X'Y'|<1$ at every fixed point, also in the original axis scales. Every zero of $X(Y(x))-x$ crosses downwards. There can only be one. The implicit function theorem gives smooth dependence on the directions, real analytic for analytic $C$. In particular the chord endpoint equations determining the four unknowns, the two center coordinates and the two half-lengths, are nonsingular. One can see this by first solving for the two half-lengths using transversality of the chords at their ends and then using $1-X'Y'\ne0$.

Now use Euclidean unit vectors $e=e^{i\phi}$, $f=e^{i(\phi+\theta)}$ for $0<\theta<\pi$. Write the parallelogram as $m\pm a e,m\pm d f$, with $a,d>0$. For each fixed $\theta$, each endpoint describes the curve with degree one as $\phi$ runs once around the circle. Indeed the outward normal at $m+a e$ has positive dot product with $e$ and hence winds once, and the normal map of a smooth strictly convex curve is an orientation-preserving homeomorphism. The other endpoints obey the corresponding half-plane tests. In particular all four signed area integrals agree. Adding opposite pairs cancels the terms linear in $m$ and gives
$$
             \int_0^{2\pi}(a^2-d^2)\,d\phi=0.                    \tag{66}
$$
Thus $F(\phi,\theta)=a^2-d^2$ either vanishes identically in $\phi$ or takes both signs. Its zeros are exactly the inscribed rectangles with directed angle $\theta$.

For real analytic $C$ other than a circle, the first alternative occurs for at most a discrete set of angles. Otherwise analyticity would give $F=0$ for all directions. The four vertices now depend on two independent directed angles $\phi,\psi=\phi+\theta$. The common radius $R$ is independent of $\phi$ at fixed $\theta$. To see this, take the two derivatives at fixed $\theta$ and at fixed $\phi$ in (52). Since the second of the two tangent vectors realizes variation of $\theta$ along actual contacts, (52) forces $\partial_\phi R=0$. For fixed $\theta$, the center $m(\phi)$ is $\pi$-periodic. Put
$$
        L(\phi)=\max\{s\ge0:s e^{i\phi}\in D-D\},
$$
where $D$ is the closed convex body bounded by $C$. This is the longest chord length in direction $e^{i\phi}$. In any one direction, the length of a parallel section is a strictly concave function of its transverse coordinate on its range, being the difference of a strictly concave right endpoint and a strictly convex left endpoint. Thus for $0<2R<L(\phi)$ there are exactly two such chords and their transverse coordinates straddle the unique maximum. If $2R<\min L$, a continuous choice of one of the two chords must stay on the same side of that maximum in the rotating coordinates. The shift by $\pi$ reverses the transverse coordinate and keeps $m$ fixed, an impossibility. Consequently $2R=\min L$ for every $\theta$. At fixed $\phi$ there are at most two possible centers, hence the center is independent of $\theta$ by continuity. Varying $\theta$ now puts an entire circle in $C$, a contradiction. This proves the nonidentity claim.

### A rigid right triangle cannot ordinarily slide

We claim that for a noncircular real analytic strictly convex $C$, outside a null set of directed angles $\theta$, no connected set of placements of a fixed nondegenerate right triangle with vertices
$$
                     p=m+Re,\quad q=m-Re,\quad z=m+R e^{i\theta}e
                                                                    \tag{67}
$$
on $C$ has more than one point. The radius $R>0$ is arbitrary and can depend on the angle. We can exclude the reflected and relabeled versions as well by taking the finite union of the exceptional sets. This statement makes no reference to the approximating domains.

Use $L$ as above. It is $C^1$. Indeed $D-D$ is strictly convex and has a unique supporting normal at each boundary point. For a boundary point $p-q$, any supporting normal is an outward normal of $D$ at $p$, hence unique. The radial function of such a convex body with zero in its interior is $C^1$, as is seen locally by writing the boundary as a convex graph with a unique supporting slope, using continuity of the slope by compactness, and then using radial transversality. The critical values of $L$ form a null set by the one-dimensional critical-value argument.

Fix $s=2R$. For each $\phi$ at most two chords are possible. Over $L(\phi)>s$ both chord branches are analytic, since their endpoints have nonparallel tangents. Parallel tangents occur precisely at the unique longest parallel chord, by strict concavity or the two parallel supporting lines. If the angle of $e$ varies in a connected family, its image contains an open arc.

First take $s$ a regular value of $L$. On some open arc where $L>s$ one analytic chord branch satisfies the third contact identically. Indeed on a smaller arc both branches are analytic and the two closed contact sets cover it, so one contains an interval. Continue along the entire component of $L>s$ by analyticity of the contact equation and closedness. If this component has an endpoint $\phi_0$, take the limiting longest parallel chord there.

Subtract the limiting triple from a converging sequence of triples, and normalize by the largest of the three displacements. Pass to limiting velocities $P,Q,Z$, at least one of norm one. The vectors $P,Q$ are parallel to the common tangent of the limiting chord endpoints. Also $P-Q$ is perpendicular to $e_0=e^{i\phi_0}$ since the chord length is fixed. The common tangent is parallel to the tangent of $D-D$ at $s e_0$, which has direction $L'(\phi_0)e_0+sJe_0$. Since $L'(\phi_0)\ne0$, we have $P=Q$. Formula (67) then forces $Z=P=Q$. This would give three distinct points with parallel tangents on a strictly convex smooth curve. There are at most two. Hence there is no such endpoint.

The only remaining regular case is $s<\min L$. The branch continues for a full turn and returns to itself, since it is specified by the larger or smaller transverse coordinate. The three points in (67) have degree one on $C$. For $p,q$ use the normal half-plane test above. For $z$ use the same test against the interior point $m$. Equality of their signed areas gives
$$
               \int m\cdot e\,d\phi=0,\qquad
               \int m\cdot e^{i\theta}e\,d\phi=0
$$
over a full turn. In fact the area of the path $m+R e^{i\gamma}e$ is the area integral of $m$ plus $\pi R^2+R\int m\cdot e^{i\gamma}e\,d\phi$, by integration by parts. It follows that $\int m\cdot Je\,d\phi=0$. But
$$
       \int_0^{2\pi}m\cdot Je\,d\phi
           =\int_0^\pi (m(\phi)-m(\phi+\pi))\cdot Je\,d\phi .     \tag{68}
$$
The two centers on the right belong to the two different parallel chords, since the chosen transverse order reverses after half a turn. The integrand has one strict sign. This contradiction disposes of the regular values.

Finally allow $s$ to range over the critical values. Fix a countable dense set of directions. An interval of realized directions contains one of these, say $\phi_*$. When $s=L(\phi_*)$ there is only one chord, and its circle meets $C$ in finitely many points by analyticity and noncircularity. This gives finitely many possible angles. For $s<L(\phi_*)$ use the two analytic chord branches as functions of $s$. The third-contact condition is locally a real analytic equation $H(s,\theta)=0$. At every solution some positive derivative in $\theta$ is nonzero, since otherwise an arc of the circle would lie on $C$. According to the first such order $k$, the point lies on the graph obtained by solving $\partial_\theta^{k-1}H=0$ for $\theta$ as a function of $s$. Countably many local graphs suffice, and the images of the critical values of $L$ under these locally Lipschitz functions are null. This proves the claim, including critical lengths.

### Isolating one rectangle of nonzero degree

Continue with the noncircular case. For almost every $\theta$, every self rectangle on $C$ has at most one vertex in $K$. Here are details that also address the possibility that a whole family shares one fixed vertex. Off the exceptional parameters of the nonidentity claim, the zeros of $F$ for fixed $\theta$ are finite. At each zero use the first nonvanishing derivative in $\phi$ as above to cover the zero set by countably many local analytic graphs $\phi=\phi(\theta)$. On each graph each vertex is an analytic function of $\theta$. A nonconstant one lies in $K$ only on a null set of parameters, by local inversion of a coordinate away from the isolated zeros of its velocity. Two constant vertices cannot give a continuum of rectangle parameters. For adjacent fixed vertices the others lie on fixed lines, and for an opposite pair they lie on a fixed circle. Both intersections with $C$ are finite. This last argument applies also to a graph that contains only a subset of actual zeros. Thus at most one vertex is exceptional at a generic angle.

There is one more full-measure choice. For almost every $\theta$ the radii of rectangles in $G\cap V$ with at least three contacts on $C$ form a null set. In the proof of §19 for $(\theta,R)$, assign those three contacts to regular arcs of $C$ and use the arc cover of $G\cap V$ only for the fourth. At most one contact is left in the length-null remainder. Thus (57) suffices, with no distance-set hypothesis.

Choose $\theta$ strictly in the allowed interval meeting all the preceding generic conditions. By (66) an isolated zero of $F$ changes sign. The ordered rectangle there has local degree of magnitude one for the signed model of $C$. To verify this, use variables $(m,a,d,\phi)$ with five equations, the four signed contacts of the parallelogram and $a^2-d^2=0$. The first four can be solved nonsingularly for $(m,a,d)$, so elimination reduces the degree up to one sign to the one-dimensional sign change. Alternatively the last equation eliminates $d$ transversely near $d=a>0$ and leaves the ordinary ordered rectangle equations. These eliminations follow by local changes of variables and straightening the other equations to their values on the eliminated graph. In particular a simple zero of $F$ is unnecessary.

In a small closed pose neighborhood at least three specified vertices can meet $G$ only on $C$. The radii of all solutions there form a null set, so any connected component has constant radius. By (67) the component through our rectangle consists of that point alone. Use the compact component fact of §20 to isolate it by a relatively open and closed subset of the local solution set in the interior of the neighborhood. Disjoint compact sets have positive separation, so this gives a bounded ambient open set with solution-free frontier, as small as desired. The local model has no other zero there. The signed interpolation of §18, now with all four contacts confined to $V$, transfers the nonzero degree to the approximants. This proves the noncircular case.

### Isolating the circle

Normalize $C$ to $|x|=1$ and identify the plane with $\mathbb C$. Use the ordered test (60). Let $B$ be the union of the angular coordinates of $K$ and their translates by multiples of $\pi/2$. It is closed, invariant under quarter turns and null. Choose a locally constant sign on $B$ reversing under a quarter turn, as in §20, and extend it to a continuous $[-1,1]$-valued function $g$ on the direction circle, with the same reversal and equal to the chosen constants on a neighborhood of $B$. If $B$ is empty take zero. Set $\tau=u g(\arg v)$ in (60). Every pose $m=0, |v|=1$ is still a solution on $C$.

Choose $u>0$ sufficiently small. Where $g$ is not locally constant at $+1$ or $-1$, the four contacts in a uniform neighborhood of these central poses can only be on $C$ if on $G$. This follows by compactness away from $B$ and the definition of $K$. Where the parameter is $\pm u$, choose $u$ outside the null set for which two nonopposite vertices of a central pose could both be in $K$, using the angular difference hypothesis. Thus each central pose has at least two contacts away from $K$, and in a small neighborhood the corresponding slots can meet $G$ only on $C$.

For completeness we verify a radius assertion with just two contacts constrained to $C$. For almost every constant angle the set of radii of rectangles in $G\cap V$ with two opposite contacts on $C$ is null. The same holds for three contacts on $C$ by the one-exception argument above. For regular-arc assignments or just one exceptional vertex use §19. In the application both remaining exceptional contacts, if present, are opposite, since the two possible attachments are opposite. Call these two points $P,Q$. The other two lie on the unit circle. The equations imply
$$
              |P|^2+|Q|^2=2,\qquad m=(P+Q)/2,\qquad R=|P-Q|/2 .
$$
When $m\ne0$ the other diagonal is perpendicular to $m$, so $P,Q$ determine $(\theta,R)$ locally smoothly, allowing both orders. The product of the length-null remainder with itself has zero $\mathcal H^2$ since the second factor is covered by Lipschitz path images. Use the length-null set times an interval as in §19 and map each product by the respective Lipschitz map. When $m=0$ we have $R=1$. This proves the radius assertion by slicing in the angle.

Choose $u$ also satisfying this radius assertion at both constant angles. Near the central family all solution radii are therefore contained in the union of two null sets and $\{1\}$. At radius one, even two vertices on $C$ suffice locally to force $m=0$. For opposite contacts this follows from equality in the diameter bound. For nonopposite ones the two equations $|m+v_i|^2=1$ at fixed unit directions are locally nonsingular in $m$ at zero. Compactness of the central family permits a common neighborhood. Thus each component meeting the central family stays in it. Isolate this compact union of components as above using a finite subcover. On the circle model deform $u$ to zero. The only solutions throughout have $m=0,|v|=1$, since three distinct points determine their circumcircle. Ordinary square parity on the circle is one by §15. Equation (60) and the cyclic comparison of §20 transfer this parity to the approximants, proving the assertion.

## 24. Arbitrarily long domains between two graphs, with unrestricted interior necks

Here is a direct quantitative result on the approximating domains themselves. It uses no limiting set. It controls the two sides of a strip separately, so a cut from one to the other may separate two regions of arbitrarily large area. The main hypothesis concerns the ends of the strip. There is no bound on slopes or oscillation in the middle.

Let the boundary consist of continuous graphs $f\le g$ over $[0,L]$ and the vertical segments joining their values at the two ends. We assume $f<g$ in the interior. Either vertical segment may be a point. Suppose the domain contains a unit disk and put
$$
                         H=\max g-\min f .
$$
Choose $\lambda\ge1$ as the desired aspect ratio. For squares take $\lambda=1$.

**A simple version.** Suppose $L>\lambda H$. Use the following condition at both ends. In the first $\lambda H$ units from an end, the upper graph may exceed its value at that end only within distance $\eta$ of the end and then only by $\eta$. The lower graph may go below its endpoint value only within the same distance and by at most $\eta$. Assume
$$
                   H\eta+2\eta^2<1/8.                            \tag{69}
$$
Then the boundary contains a rectangle of ratio $\lambda$ with circumradius
$$
                 R\ \ge\ \frac{\sqrt{H^2+1/4}-H}{2}.            \tag{70}
$$
In particular, for a common height bound and $\lambda=1$, uniform collapse is impossible in this entire class. The estimate remains valid with any larger height bound if the end conditions are imposed using that larger bound. There is no upper bound on $L$.

For example take height bound four and use vertical end segments running between heights $-2+\eta$ and $2-\eta$ with $\eta=1/100$. Round the end corners inside squares of side $\eta$, allowing excursions to heights at most $2$ in absolute value. Keep the upper graph at most $2-\eta$ and the lower graph at least $-2+\eta$ once the distance reaches $\eta$, within four units of either end. For a smooth implementation leave room in the $\eta$-collar for the graphs to return to the specified heights by using smaller corner roundings. The middle may have any number of wide chambers joined by passages of height tending to zero, with at least one chamber containing a unit disk. One can even make both sides of a single narrowing have area tending to infinity. The square bound is $(\sqrt{16+1/4}-4)/2>0.0155$. To ensure smoothness at a vertical join one may use a circular arc near the join with a smooth curvature cutoff to the straight vertical edge, or parametrize the turn by a tangent angle constant near its ends and varying smoothly in between.

### A less restrictive end condition

Here is a version allowing large excursions even within the end regions. It also specifies exactly where the angle restriction on a single graph enters the argument. Use each of the four frames obtained by interchanging left and right or reflecting across a horizontal line, or both. In each frame put the left end at $0$ and write the lower and upper graphs again as $f,g$. For $t\in(0,L]$ and $s>0$ set
$$
        G_*(t+s)=
        \begin{cases}
               g(t+s),&t+s<L,\\
               f(L),&t+s\ge L .
        \end{cases}
$$
Require that whenever
$$
 \begin{gathered}
    0<t\le\min(L,\lambda H),\qquad 0<s\le H/\lambda,\qquad
    g(t)>g(0),\\
            (g(t)-g(0))(g(t)-G_*(t+s))>t s,                    \tag{71}
 \end{gathered}
$$
one has $t\le\eta$ and $g(t)-g(0)\le\eta$, with (69). This implies the same conclusion (70). There is no length restriction on $L$ in this version. For $t+s<L$ the strict inequality in (71) says that the angle at the middle of the three graph points of abscissas $0,t,t+s$ is acute, by taking their dot product. Only a rise followed by a fall matters in this frame. The simple version above implies this condition. One can also allow rises of arbitrary size in the tested region if the product of the average upward slope from the end and every subsequent tested downward slope is at most one.

### A variational fact on two entire graphs

We first work with two continuous functions $F,G$ on the real line, constant on each tail, with $G\le F$ there. We use $G$ here for a height function. Assume that over $|x-x_*|<1$ they bracket the disk centered at $(x_*,y_*)$ of radius one, with $G$ above and $F$ below. We make no ordering assumption elsewhere. For $u\ge0$, consider the function
$$
 S=\int_z^{z+u}G(\xi)\,d\xi-\int_x^{x+u}F(\xi)\,d\xi
           -\frac{\lambda u^2}{2}+\frac{(x-z)^2}{2\lambda}.
                                                                    \tag{72}
$$
It has an interior stationary point with
$$
                             S\ge1/(8\lambda).                    \tag{73}
$$
At any such point, writing $v=(x-z)/\lambda$, differentiation gives
$$
 F(x+u)-F(x)=G(z+u)-G(z)=v,\qquad G(z)-F(x)=\lambda u.           \tag{74}
$$
Thus $(x,F(x)),(x+u,F(x+u)),(z+u,G(z+u)),(z,G(z))$ form a rectangle, its first side vector being $(u,v)$ and its second $\lambda(-v,u)$. In particular $u>0$ has been imposed, an important detail in what follows.

Here is the existence proof. Use coordinates
$$
                    X=(x+z+u)/2,\qquad D=x-z,\qquad u\ge0.
$$
At $X=x_*$ choose $u=U(D)$ equal to $1/(4\lambda)$ for $|D|\le1/2$, tapering continuously to zero by $|D|=1$ and zero thereafter. On $|D|\le1$ both integration intervals are within $5/8$ of $x_*$. The difference between any upper and any lower height there is at least $2\sqrt{1-(5/8)^2}>3/2$. For $|D|\le1/2$ the two integral terms together therefore give at least $3/(8\lambda)$, while the negative quadratic costs $1/(32\lambda)$. For $1/2\le |D|\le1$ the integral difference pays for the negative quadratic and $D^2/(2\lambda)\ge1/(8\lambda)$. Beyond that range only the positive quadratic remains. This gives a whole path on which (73) holds.

The complementary surface is $D=0$, with $|X-x_*|\le M$, $0\le u\le N$. Choose $N$ sufficiently large that its top has $S<0$, using the bounded heights. Then take $M$ so large that the two vertical ends use only the constant tails. On the entire boundary $S\le0$, including $u=0$.

Suppose for contradiction that there is no stationary point with (73). For smooth functions descend on this surface by the flow of
$$
             -\big(S_X,S_D,\tfrac{u}{1+u}S_u\big).
$$
The half-space is preserved, the vector field grows at most linearly and $S$ decreases. On the closed band from $1/(8\lambda)$ to the initial maximum, the rate of decrease is bounded below by a positive constant. Indeed, along a sequence violating this claim, $S_D\to0$ bounds $D$ using the bounded heights. The value bound then bounds $u$ by (72). At $u\to0$ one has $S_D=D/\lambda+o(1)$ by uniform continuity of the heights, so $D\to0$ and $S\to0$. At infinity in $X$ the two intervals lie in the same constant tail, where $S_D=D/\lambda$ and $G-F\le0$, precluding positive limiting value. A bounded subsequence away from $u=0$ gives a stationary point. This proves the rate claim.

After finite time the whole surface would have value below (73). Throughout the flow its boundary cannot meet the path just constructed. But the map of the surface parameters to
$$
                            (X-x_*,u-U(D))
$$
has degree one at zero initially, and this degree is preserved. Thus the surface keeps meeting the path, a contradiction. The same proof for continuous heights follows by smooth approximation. For precision, use convolution on both heights, keeping the tails constant outside a slightly larger fixed interval. The lower estimate for the path used a strict gap above $3/2$ and therefore persists. At stationary points (74) bounds $u,D$, the positive value excludes the common tails, and a convergent subsequence has a positive limiting $u$ by (74) and (73). This proves the fact.

### The two ends and the original boundary

Extend the lower graph to the left at the constant height $g(0)$, and the upper one at the constant height $f(0)$. Do the same at $L$, using $g(L)$ and $f(L)$, respectively. This reversal of the order on the tails ensures the boundary inequalities in the variational argument. Interpolate continuously to the original graphs on outside intervals of length $1/j$ at either end, staying within the vertical end heights. Apply (72)–(74). The unit disk is untouched. In the limit we have four contacts, which are on the original boundary or on the open horizontal extensions. Indeed the short transitions converge into the actual vertical sides. All values stay within a common vertical range of length $H$. The equations bound $u\le H/\lambda$, $|v|\le H$ and hence all abscissas, since all contacts on a common constant tail are impossible. The integrals converge to those for the extended functions with the end jumps. We keep the lower bound (73). The transition layers can be steep, so the possibility $u=0$ in the limit must be treated separately.

Suppose first $u>0$ and an open extension is used. By one of the four reflections allowed above, arrange that the leftmost lower contact lies on the open left extension of the lower graph. Any contact outside an end forces a leftmost or rightmost one there, and the reflections simply reverse one or both pairs of endpoints. They preserve $u$, $|v|$ and the value in (72). In the chosen coordinates $x<0$, $F(x)=g(0)$ and the opposite row starts at $z\ge x$. In fact $z>0$ since $G(z)=g(0)+\lambda u>g(0)$. Thus $v<0$. The lower right abscissa $x+u$ must be nonnegative, since otherwise the lower two heights would agree. Also $z\le L$, since if $z>L$ both top heights would agree. Put $t=z$, $s=u$. The upper left height $Y$ satisfies $Y=g(0)+\lambda u\le g(t)$, including when the contact is on the vertical end side. The next upper height $Y'=Y+v$ is at least $G_*(t+s)$. Consequently
$$
       (g(t)-g(0))(g(t)-G_*(t+s))
             \ge \lambda u |v|=(z-x)u>ts.
$$
Since $t<\lambda |v|\le\lambda H$, the end hypothesis implies $t\le\eta$, $\lambda u\le\eta$. Also $\lambda |v|=z-x\le t+u\le 2\eta$. Now (72) gives
$$
                       \lambda S\le H\eta+2\eta^2<1/8 ,
$$
contradicting (73).

In the remaining case $u=0$, the lower and upper pairs would each be vertical at a single abscissa, with common nonzero height increment $v$ by (73). Only the two vertical end walls can carry such a pair. The two distinct abscissas therefore must be $0,L$. All four are genuine contacts. The same height bound and formula (72) apply to this case too. 

Finally $2R=\sqrt{1+\lambda^2}\sqrt{u^2+v^2}$. The integral difference is at most $Hu$. Combining this with (73) gives $1/8\le\lambda S\le2HR+2R^2$, which is (70).

### An alternative to a common height bound

For the selected rectangle, let $B_0,B_1$ be the absolute areas between the two graph pieces used in (72) and their chords, using absolute values of the signed integrals. Include any needed vertical segments at the ends. The difference of the two linear chord integrals is $\lambda u^2$ by (74). Thus
$$
             \frac18\le\lambda S
                    \le 2R^2+\lambda(B_0+B_1).                 \tag{75}
$$
For a vertical pair take its area to be zero. In particular, if on each individual graph with its vertical end segments every chord of length $l\le l_0$ has absolute signed area at most $M l$ along that graph, then
$$
         R\ge\min\left\{l_0/\sqrt2,\ \sqrt{M^2+1/16}-M\right\}.
$$
Indeed $l=2R/\sqrt{1+\lambda^2}$, so $\lambda(B_0+B_1)\le4MR$ for short chords. This permits unbounded overall heights when the end test still holds. It concerns two specified pairs on separate graphs. No estimate on a crosscut joining the lower to the upper graph is used. For example the short-chord condition follows if on each graph the heights over intervals of length $l_0$ have oscillation at most $M$, including the end segments. A more flexible sufficient condition bounds the deviation from each chord on its own interval, allowing a large average slope.

## 25. Singular crossings and a restriction on the width of every analytic oval in a limit

This section dispenses with the sign assumption and the attachment condition of §23 for a large class of curves. In particular the curve may be traversed twice with opposite orientations in a limit of parametrizations. The approximating sets need only be connected.

**Theorem.** Suppose compact connected sets collapse at $b>1$ and converge to $G$. Suppose $C\subset G$ is a regular noncircular real analytic strictly convex Jordan curve of positive curvature and $G$ has finite length in a neighborhood of $C$. Let $w(\alpha)$ be the distance between the two supports of $C$ with normal direction $e^{i\alpha}$. Then at some direction
$$
                  w'=w''=0,\qquad w>\min w .                    \tag{76}
$$
In particular collapse is impossible if every critical point of the width is nondegenerate, if all its degenerate critical points are global minima, or if the oval has constant width. These assertions concern just one curve in the limit. Arbitrary other pieces of the limit may accumulate at every point of that curve.

A second conclusion requires only $C^1$ regularity. Under the same local length hypothesis $G$ cannot contain a centrally symmetric, strictly convex regular $C^1$ curve having no open circular subarc centered at its center of symmetry. In particular all noncircular real analytic centrally symmetric strictly convex curves are excluded, including ones of vanishing curvature at some points.

For examples write $h(\alpha)$ for a support function. The curve with outward unit normal $n=e^{i\alpha}$ is $h n+h'Jn$, with derivative $(h+h'')Jn$. Positivity of $h+h''$ gives a regular strictly convex oval. Indeed projection onto any fixed normal has just one maximum and one minimum, at the corresponding opposite normals, so these are its strict supports. The choice
$$
                   h(\alpha)=1+c\cos(3\alpha),\qquad
                            0<|c|<1/8
$$
has constant width two and is not a circle. The family $h=1+a\cos(2\alpha)+c\cos(3\alpha)$ with $3|a|+8|c|<1$, $ac\ne0$, has nondegenerate width extrema and is not centrally symmetric. Both examples are excluded, independently of the number of other curves present. A circle has support function equal to a constant plus first harmonics, and central symmetry permits only even harmonics after subtracting first harmonics.

### A crossing lemma at a singular zero

Here is the strengthening of §22 that allows an odd zero of arbitrarily high order. Think of the four longitudinal coordinates on the four assigned arcs as independent variables $s=(s_0,s_1,s_2,s_3)$. As in §22 we use local orthonormal frames and write the arcs as
$$
                    p_i(s_i)=(s_i,f_i(s_i)),\qquad |f_i'|\le1
$$
in their own frames. Write $B_t$ for the four real linear rectangle constraints on the four plane points at a given directed angle $t$, for example the two vector equations in §16. Put $F_t(s)=B_t(p_i(s_i))$.

Suppose we have a smooth family $s^*(t)$ of isolated zeros on an open interval of allowed angles. Suppose each $s_i^*$ has nonzero derivative, the local degree in $s$ is nonzero, and the rank of $D_sF_t$ is at least three. For this argument the arcs and family may be taken smooth. It suffices that after restriction to a small compact interval the zeros have a uniform isolating neighborhood in the moving coordinates, meaning there are no other zeros within a fixed positive distance of $s^*(t)$ on the assigned arcs. Then collapse is impossible under the local finite-length hypothesis of §22.

If the derivative ever has rank four, §22 applies. Otherwise shorten the interval so its rank is three, its kernel is spanned by a smooth vector $k(t)$ and each component of that vector is either identically zero or bounded away from zero. This last reduction can be done successively in each coordinate by restricting to an interval where it is nonzero if there is one. Call a coordinate active in the latter case. Choose a fixed linear projection $P$ to three coordinates of the output, or three fixed linear combinations, such that $P D_s F_t$ has rank three. Its kernel is still spanned by $k(t)$. The implicit function theorem gives a family
$$
         P F_t(q(t,z))=0,\qquad q(t,0)=s^*(t),\qquad
                         q_z(t,0)=k(t)
$$
for small $z$. The parameter is normalized by a smooth linear coordinate on the kernel. For an active $i$ the three columns other than $i$ of $P D_s F_t$ are uniformly invertible as a three by three matrix near the family.

For small $l>0$, take the coordinate box whose two ends in active coordinate $i$ are $q_i(t,-l)$ and $q_i(t,l)$, in increasing order. In an inactive coordinate use $s_i^*(t)\pm l$. Every half-width is comparable to $l$, with the original zero a comparable distance from the ends. All endpoint functions of $t$ have absolute derivative bounded below independently of small $l$, since they converge in $C^1$ to $s_i^*(t)$.

Two types of estimates on the limiting set will be needed. We give the selection details to avoid assuming that a finite-length set is locally a finite graph.

1. Given a fixed sufficiently small $\eta>0$, we can obtain crossings of these four windows in strips of thickness $\eta l$ on sufficiently late approximants, outside a set of parameters of arbitrarily small measure. Use the good-cell proof of (65) with window centers $s_i^*(t)$ and half-widths bounded above by $C l$. The end and gap losses per cell become $O(C l)$, and the derivative lower bound converts them to parameter measure. The cell size multiplier is chosen large first.
2. For any fixed $\gamma>0$ and any fixed $C_0$ we can simultaneously require at all eight reference points $p_j(q_j(t,\pm l))$ the following estimate. In the ball of radius $C_0 l$ about such a point, every point $(s,y)$ of $G$ satisfies
$$
             |y-f_j(s)|\le\gamma |s-q_j(t,\pm l)| .             \tag{77}
$$
The parameter loss tends to zero with $l$. To see this on one graph, write $p$ for a proposed base point on a slightly shortened compact arc. A violating point of $G$ at distance $r\le C_0 l$ from $p$ has distance at least $c_\gamma r$ from the graph, by the slope bound. The ball of radius $c_\gamma r/2$ there contains at least that much length of $G$ off the graph and lies in the ball of radius $2r$ about $p$. One can take $c_\gamma<1/2$. Select disjoint balls of the latter kind whose fivefold enlargements cover the violating base points. For completeness one can sort the balls into dyadic radius classes, largest first, greedily retaining a maximal disjoint collection in each class compatible with those already retained. Every omitted ball then meets one retained ball of at least half its radius. The sum of retained radii is bounded by a constant times the length of $G$ off the graph in a shrinking neighborhood of the compact arc, and tends to zero. Hence the abscissas of the violating base points have outer length tending to zero. Pull back by the maps $q_j(t,\pm l)$ using the derivative bound. This establishes (77).

Choose a compact parameter interval of positive length. Choose $\gamma$ small as needed below, $C_0$ large enough for the local boxes, $\eta$ small, the cell multiplier large and then $l$ small and fixed. For every sufficiently late index some parameter satisfies both conditions. Work with path connected thickenings if necessary. Write $d_j\to0$ for a bound on the distance from every point of the thickened approximant to $G$, now using $j$ as the approximation index. In transferring (77) to these paths the right side acquires an additive $O(d_j)$ error, by the Lipschitz bound on the graph. Take a slightly larger initial ball for (77).

On each crossing path interpolate first vertically to the graph at its current abscissa. The parameters at the two ends of each path remain on the two respective faces of its window. We show no zero of the four equations occurs on the boundary of the product of path intervals during this homotopy.

On an inactive face, $|F_t(s)|\ge c l$ for some $c>0$ in the original graph coordinates. Otherwise divide the displacement from the zero by $l$ and pass to a subsequential limit as $l$ tends to zero. The limit belongs to the kernel and has an inactive component of absolute value one. The $O(\eta l)$ vertical errors are too small to cancel this bound.

On an active face $i$, let $q=q(t,\pm l)$ be its corresponding reference, so $s_i=q_i$. Uniform invertibility of the other three columns gives
$$
                      |s-q|\le C_1 |P F_t(s)|                  \tag{78}
$$
throughout that face, since $P F_t(q)=0$. For example, compare the derivative on each segment from $q$ with its value at $q$, uniformly on the small boxes. At a zero of the vertically interpolated equations, (77) gives
$$
                    |P F_t(s)|\le C_2(\gamma|s-q|+d_j).
$$
Choose $C_1C_2\gamma<1/2$. Then $|s-q|=O(d_j)$, and the four original graph equations at $q$ would be $O(d_j)$ as well. For the fixed $l$ their norm has a strictly positive minimum on the compact parameter interval and the two choices of sign, by isolation. This excludes such a zero for large $j$. The argument permits that minimum to be much smaller than any initially prescribed power of $l$.

Finally interpolate the abscissas along the graphs to affine traversals of the windows with the same endpoints. No graph zero is on a face. The nonzero local degree on the original graph box therefore gives a zero on the four paths. Its radius stays away from zero by the initial restriction to a compact family. This proves the lemma. The estimate (78) uses the three independent equations before estimating the fourth. A direct comparison of the strip thickness with the fourth residual would not justify this argument.

### How the crossing lemma applies to analytic ovals

Apply (66) and the nonidentity proof of §23. For an open interval of allowed angles, there are sign-changing zeros in the orientation variable. There is a smaller open interval carrying an analytic branch of such zeros of a fixed odd order, uniformly isolated after restricting to a compact subinterval. Indeed cover the zeros according to their first nonzero orientation derivative by the countably many implicit graphs used in §23. For some odd order and some graph the zeros of that order occur on an uncountable set. The restrictions of the function and all its lower orientation derivatives to this graph then vanish identically by analyticity. The first nonvanishing derivative stays nonzero on a subinterval. Taylor expansion in the orientation variable gives the uniform isolation. The four rectangle vertices now depend analytically on the angle. As in §23 their ordered contact degree is nonzero. Equivalently one may compute using the longitudinal variables. In the eight vertex coordinates the map consisting of the four normal errors to the curves and the four linear rectangle constraints eliminates either the normal coordinates or four complementary coordinates to the linear rectangle space. These two eliminations identify the degrees up to sign and the kernel dimensions exactly.

At every such rectangle the rank is at least three. By (50), rank two would require four distinct tangents concurrent at a point. A point outside a strictly convex body sees at most two supporting lines through it, the two extreme directions of its cone of sight. A boundary point has only one tangent and an interior point has none. Thus if no vertex on the branch is constant, a subinterval satisfies the crossing lemma, contradicting collapse. At least one point $P$ of the oval must therefore stay a vertex over an open interval of shapes.

### A family with one fixed vertex

Put $P=0$, the tangent horizontal and the body above it. Write $r(t)>0$ for the length of the chord from $P$ in direction $e^{it}$, $0<t<\pi$. This function is analytic by strict convexity and transversality at its other endpoint. For $0<t<\pi/2$ put
$$
        Q(t)=r(t)e^{it},\qquad S(t)=r(t+\pi/2)i e^{it},
                    \qquad Z(t)=Q(t)+S(t).
$$
The angle between the two sides from $P$ is a right angle. A family of distinct rectangles with that vertex supplies an interval of parameters $t$ for which $Z(t)\in C$, since one fixed $t$ determines both adjacent vertices. In fact $Z(t)\in C$ for every $0<t<\pi/2$, by analytic continuation of local defining equations and closedness.

Write $N=iD$ with $D=r(\pi/2)$. Since $|Z|$ exceeds both adjacent lengths at every interior parameter, the maximum distance from $P$ on $C$ can be attained only at $N$. In particular $N$ has horizontal tangent. Let $\rho_P,\rho_N$ denote the radii of curvature at the two ends of this common normal. If $Z$ were always $N$, all points $Q,S$ would lie on the circle of diameter $PN$ by the right angle, giving the excluded circle.

The identity $|Z|^2=|Q|^2+|S|^2$ on this family reads
$$
 r(\pi/2+h(t))^2=r(t)^2+r(\pi/2+t)^2,
 \qquad h(t)=t-\arctan\frac{r(t)}{r(\pi/2+t)} .                \tag{79}
$$
The graph expansions at the ends of the normal give
$$
 r(t)=2\rho_P t+O(t^2),\qquad
 r(\pi/2+t)=D+\tfrac12(D-D^2/\rho_N)t^2+O(t^3).
$$
Indeed insert the rays into $y=x^2/(2\rho_P)+O(x^3)$ at the lower end and $y=D-x^2/(2\rho_N)+O(x^3)$ at the upper end. Comparing terms of order two in (79) gives
$$
     D(D-D^2/\rho_N)\big((1-2\rho_P/D)^2-1\big)=4\rho_P^2,
        \qquad\text{hence}\qquad D=\rho_P+\rho_N .             \tag{80}
$$
For a support function $h_C$ parametrized by outward normal angle, $h_C+h_C''$ is the radius of curvature by differentiating the support parametrization above. Adding the two opposite support functions gives the width. Its first derivative vanishes at the common normal since the tangential displacement between contacts is zero. Its second derivative vanishes there by (80).

There is also a strict restriction on the value of this width. The function $h(t)$ in (79) extends to zero at both ends of $[0,\pi/2]$ and is not identically zero. At an interior extremum of nonzero absolute value, $h'=0$, hence $Z'=0$. Then $Q'=-S'\ne0$, so the tangents at $Q,S$ are parallel. Differentiating $|Q-S|=|Z|$ gives $(Q-S)\cdot Q'=0$. Thus $QS$ is itself a common normal chord, and its length is a width. That length is $|Z|<D$ because $N$ is the unique farthest point and $h\ne0$. This proves (76).

### Central symmetry at lower regularity

Place the origin at the symmetry center and write $r(t)$ for the radial function, now positive, $C^1$ and $\pi$-periodic. Regularity follows because the radial lines are transverse to the boundary. The function $r(t)-r(t+\pi/2)$ changes sign under a quarter turn. If it vanishes on an interval, the ranges of $r$ over this interval and its quarter turn coincide and have nonempty interior, even after shortening it arbitrarily, by the no-circular-arc assumption. Otherwise there are arbitrarily short intervals on which the difference takes both signs. Indeed the closures of its positive and negative sets meet by connectedness and the absence of an open zero interval. For each such interval $I$ the ranges $r(I)$ and $r(I+\pi/2)$ overlap in an interval of positive length. If they had disjoint interiors the strict inequalities in both directions would be impossible.

Choose $I$ so short that every pair of directions from the two indicated intervals makes an allowed angle. Choose a common interior value that is regular on both intervals by the one-dimensional critical-value theorem. Vary the radius a little and use the two local inverses to obtain moving contacts $\pm p,\pm q$ on $C$ of equal norm. The two tangent normals at $p,q$ are independent by strict convexity and symmetry, since the unique opposite support contact to $p$ is $-p$. The full rectangle rank, allowing the angle to vary, is four. In local arc coordinates the two midpoint equations have independent differentials by these two distinct tangent directions. The squared diagonal length difference has nonzero derivative when one opposite pair moves symmetrically through a regular radial value and the other stays fixed. The remaining direction equation determines the angle transversely. Equivalently the vector equality of the two rotated diagonals resolves into these length and angle equations. Section 22 now gives a contradiction. This proves the second assertion.

## 26. A transport equation for the selected rectangle area

The question raised by (44) is whether a definite amount of the total area must occur in every fixed interval about the square. There is a useful extra variable. Move the boundary by an area-preserving flow and keep track of the entire distribution in the angle. The flux of that distribution is an average over the interior of the selected rectangle, even if some or all of that rectangle lies outside the domain.

### Which selector is used

Here we use the degree-two spectral invariant $\ell$ of Greene and Lobb. This is an additional input. We have not proved that it agrees with the particular selector of §13. The results below apply to any jointly continuous choice with the same endpoint values and spectrality modulo the area.

We use the following facts from [5, Theorem 1.1] and [4, §2]. For a smooth Jordan curve $\Gamma$ enclosing area $A$, $\ell(\Gamma,0)=0$, $\ell(\Gamma,\pi)=A$. It is continuous along smooth isotopies at fixed angle, and Lipschitz in the angle with bound $\operatorname{diam}(\Gamma)^2/4$. These give joint continuity along smooth families. For $0<\theta<\pi$ its value is the action of an inscribed rectangle. In the convention of [5, §2.2], the action, modulo $A$, is the arc sum of §11. Indeed the Hamiltonian is $|v|^2$ in midpoint and half-difference coordinates, the rotation is by $-\theta$, and the sum of the two primitive integrals along the rotation is $-\theta |v|^2$. The sector term cancels when the action is written using Stokes' theorem on the capping surface. Equivalently take the arcs back from the rotated pair to the starting pair, with the induced positive sign as in (30). Changes of lifts of the arcs add multiples of $A$. The derivative in the angle is also the derivative property of [4]. We give the joint differential argument because the extra derivative matters here.

[5] Joshua Evan Greene and Andrew Lobb, [*Square pegs between two graphs*](https://maths.dur.ac.uk/users/andrew.lobb/union_of_two_curves.pdf), Theorem 1.1 and §2.2. The reference [4] is given in §13.

### The two derivatives

Let $\Gamma_s$ move with a smooth divergence-free velocity $V_s$ in the plane. Write $V_s=(H_y,-H_x)$ with $H=H_s$, and put
$$
 S_s=\tfrac12(DV_s+DV_s^T),\qquad
 x=\log\tan(\theta/2),\quad \theta(x)=2\arctan e^x,\qquad
 F(s,x)=\ell(\Gamma_s,\theta(x)).
$$
The matrix $S_s$ is the symmetric part of the velocity gradient. In a unit direction $e$ the number $e^T S_s e$ is the instantaneous fractional rate of extension of an infinitesimal segment. We call it the directional strain rate. Trace zero makes the rates in perpendicular directions opposite. We only need fields on a neighborhood of all relevant rectangles, or smooth extensions to the plane. Rigid motions make no contribution.

Let a selected rectangle have unrotated radii $\pm v$, rotated radii $\pm w$ with $w=e^{-i\theta}v$, and center $m$. Put $e=(v+w)/|v+w|$ and $f=Je$. Then
$$
 v=a e+d f,\quad w=a e-d f,\qquad
 a=R\cos(\theta/2),\quad d=R\sin(\theta/2).
$$
Write $Q=m+[-a,a]e+[-d,d]f$ for the solid rectangle, and $|Q|=4ad=2R^2\sin\theta$ for its area. In particular $e^x=d/a$, and the longer-to-shorter side ratio is $e^{|x|}$. The following formulas hold at almost every $(s,x)$, for every rectangle giving the selected value modulo $A$:
$$
 \boxed{\quad F_x=R^2\sin\theta=\frac{|Q|}{2},\qquad
       F_s=\int_Q e^T S_s(z)e\,dz .\quad}                        \tag{81}
$$
They hold also as a total derivative along any specified smooth path of parameters, almost everywhere on that path, with the right sides multiplied by the corresponding parameter velocities and added. In particular there is no need to differentiate a choice of vertices.

To prove this, locally use primitives of $\lambda_0$ on the moving curve as in §13, fixed by measuring from a smoothly transported base point. Extend each off the curve with full spatial differential $\lambda_0$ on the curve. The derivative of a primitive evaluated at a transported point $p$ is
$$
        H_s(p)+\lambda_0(V_s(p))+\text{a common constant},
$$
by the identity $\mathcal L_{V_s}\lambda_0=d(H_s+\lambda_0(V_s))$. Thus the partial derivative at a fixed spatial argument on the curve is $H_s(p)$ plus that constant. The lift ambiguity $A\mathbb Z$ is fixed during the flow. Take the sum of the primitives with signs $+,+,-,-$ in the order $m+v,m-v,m+w,m-w$. The constant cancels. The derivatives in $m,v$ vanish at every contact and the angular derivative is $R^2$ by §13. The new derivative is
$$
  H_s(m+v)+H_s(m-v)-H_s(m+w)-H_s(m-w)
             =\int_Q \partial_e\partial_f H_s\,dz .
$$
The equality is the fundamental theorem of calculus twice. Our Hamiltonian convention gives $\partial_e\partial_f H_s=e^T S_s e$, proving the algebra in (81).

Here is a detail about continuous spectral choices. On a compact parameter interval suppose the smooth local functions $U(t,y)$ furnishing the critical values of a continuous choice $h(t)$ all obey $|U_t|\le C$ at the realizing critical points. Countably many charts and lifts suffice. Then $h$ is $C$-Lipschitz. Here is a direct proof that avoids assuming differentiability of $h$.

At a point with some nonzero pure $y$ derivative use the first nonzero order, solve for one $y$ coordinate by the implicit function theorem as in §13, and reduce dimension. In dimension zero one has a smooth function of time alone. At the residual points all positive-order pure $y$ derivatives vanish. On small compact boxes Taylor expansion gives, for any integer $k$,
$$
 |h(t)-h(t')|\le (C+\eta)|t-t'|+C_k |y-y'|^k
$$
for two such realizing points in one box. A one-dimensional argument removes the last term. For any $c>C+\eta$ select the *first* time $t_b$ after the initial time when $h(t)-ct=b$, for each level strictly between its initial and larger final values. These times increase with $b$. Whenever two selected levels are represented in one box, the estimate gives
$$
                  |b-b'|\le C_k |y-y'|^k .
$$
If $k$ exceeds the dimension of $y$, subdivision of the box shows that its selected levels have measure zero. Smooth graphs in time alone contribute at most one selected level per small box by the derivative bound. The countably many boxes cannot cover the interval of levels. Apply also to $-h$, then let $\eta$ decrease to zero. This proves the Lipschitz assertion. The argument only needs the bound on the realizing set, since continuity of each chart derivative gives the enlarged bound nearby.

Apply this fact along parameter paths, using the bounded heights of the Hamiltonians on the moving curves and the diameter bound. The differentiation observation of §13 now applies. Coordinate paths and Fubini give the joint statement. The same argument works for several deformation parameters. Bounds on compact parameter sets are uniform in unit parameter directions.

### Transport of area

Define $\rho=F_x$ and, where (81) holds, put
$$
              b(s,x)=-\frac{2}{|Q|}\int_Q e^T S_s(z)e\,dz .
$$
In this section $b(s,x)$ is a velocity in the logarithmic side ratio, different from the fixed ratio bound in §§14–25. The value of this velocity is independent of the realizing rectangle at almost every parameter. Then
$$
        \partial_s\rho+\partial_x(b\rho)=0,\qquad
                 \rho\ge0,\qquad \int_{\mathbb R}\rho\,dx=A.  \tag{82}
$$
This is a distributional identity obtained by commuting the two derivatives of $F$. The mass in an interval $[x_0,x_1]$ is exactly $F(s,x_1)-F(s,x_0)$. It is half the integral of the selected rectangle area with respect to logarithmic side ratio.

There is also a pointwise description at fixed area level $0<c<A$. Write $X_s(c)$ for the unique solution of $F(s,X_s(c))=c$. On compact $s,x$ ranges the radii of all rectangles are bounded below by a common positive constant for a smooth family of embedded curves. Otherwise shrinking rectangles on a subsequence would have all contacts on an arc with tangents in an arbitrarily small cone, incompatible with two perpendicular sides. Thus (81) gives local uniform strict increase and the inverse is locally Lipschitz. Using the locally bi-Lipschitz change of variables $(s,x)\mapsto(s,F(s,x))$ and differentiating the inverse identity gives, for almost every $c$ and almost every $s$,
$$
                 \frac{d X_s(c)}{ds}=b(s,X_s(c)).              \tag{83}
$$
The comparison inequalities below hold for all levels by continuity. A small density alone does not imply a small velocity in (83).

### The sharp estimate for linear maps

Measure cumulative strain by
$$
          B=2\int_0^1 \|S_s\|_{L^\infty(\mathrm{op})}\,ds .
$$
Here the norm is the supremum of the operator norm over the plane, or just over a set containing the rectangles. The two derivatives give $|F_s|\le 2\|S_s\|_\infty F_x$. Integration along the two paths with extremal slopes gives
$$
   F(0,x-B)\le F(1,x)\le F(0,x+B),\qquad
                  |X_1(c)-X_0(c)|\le B .                        \tag{84}
$$
One can majorize the continuous strain bound on a compact containing disk by smooth functions arbitrarily closely when applying the path formula.

For a linear change of coordinates $M$ with determinant one, polar decomposition gives $B=2\log\|M\|_{\rm op}$. Indeed use rotations and a stretch $(e^t,e^{-t})$ in the singular directions. This bound is sharp. To see the exact infinitesimal identity, allow two independent unit strains
$$
          S_1=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad
          S_2=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$
At a regular parameter, meaning a differentiability point of the spectral function where (81) holds in these parameters, the two derivatives for postcomposition by the corresponding linear flows are $2F_x\cos(2\phi)$ and $2F_x\sin(2\phi)$, where $\phi$ is the angle of $e$. In intrinsic terms, put on the space of determinant-one linear maps modulo left rotations the metric in which the tangent of $M_s$ has norm $2\|\operatorname{sym}(M'_s M_s^{-1})\|_{\rm op}$. This is well defined since an infinitesimal rotation contributes a skew matrix and rotation conjugacy preserves the norm. The norm comes from an inner product on the two-dimensional space of symmetric trace-zero matrices. The inverse area coordinate obeys the eikonal equation
$$
                    |\nabla_M X_M(c)|=1                       \tag{85}
$$
at almost every point in the joint space of maps and levels. Here $X_M$ is calculated on $M\Gamma$. To obtain this assertion use a smooth local section modulo rotations, differentiate in its two coordinates and in $x$, and use (81) for the same realizing rectangle in all three derivatives. Rotation invariance also follows along rotation paths from (81). Local invertibility in the level coordinate and the change of variables give (85). In particular no smaller constant than one in the second part of (84) can work universally for this metric.

As a check take an ellipse with semiaxes $a\ge d>0$. Every inscribed parallelogram is centered. With fixed angular difference the two possible squared radii are the reciprocals of
$$
  a^{-2}\cos^2(\theta/2)+d^{-2}\sin^2(\theta/2)
       \quad\text{and}\quad
  d^{-2}\cos^2(\theta/2)+a^{-2}\sin^2(\theta/2).
$$
Up to exchanging the two branches the selected area is
$$
             2ad\arctan\big((a/d)e^x\big)
                 \quad\text{or}\quad
             2ad\arctan\big((d/a)e^x\big).
$$
Indeed each of the two smooth rectangle branches starts at area zero modulo $\pi ad$ and integrates its squared radius in $\theta$ to the displayed value. The two values never meet in the interior for $a>d$, so continuity prevents switching. The inverse coordinates are translates of the circle formula by $\pm\log(a/d)$, giving equality in (84) for a principal stretch of a circle. The increment on a symmetric interval $[-h,h]$ is the same for both branches.

## 27. How far a flat interval must propagate

Let $I=[x_0,x_1]$ in logarithmic side ratio and denote its selected area by
$$
        M_\Gamma(I)=F_\Gamma(x_1)-F_\Gamma(x_0),\qquad
        d(I)=\theta(x_1)-\theta(x_0).
$$
This is a quantity for the whole interval of shapes. In particular some inscribed rectangle in that interval satisfies
$$
                        R^2\ge M_\Gamma(I)/d(I).                 \tag{86}
$$
Indeed this follows by integration of the angular derivative and compactness. For the conjecture use $I=[-h,h]$ with $h=\operatorname{arctanh}\delta$. Then $d(I)=2\arcsin\delta$. Throughout this section an amount of area may be subtracted from an estimate obtained by shrinking the interval. The two kinds of error have different dimensions.

### A comparison using normal flux on the curve

For any smooth area-preserving isotopy of smooth Jordan curves, take a smooth periodic parametrization $p(s,t)$ and define
$$
 D_s(t)=\det(p_s,p_t),\qquad B_s(t)=\int_0^t D_s(v)\,dv,\qquad
 W=\int_0^1\operatorname{osc}_t B_s\,ds.                         \tag{87}
$$
The curves enclose constant area, so the primitive is periodic. Its oscillation is independent of reparametrization, including time-dependent reparametrization. It is the largest absolute instantaneous signed area swept by any one boundary arc, per unit time. Tangential motion has no effect. The derivative in (81) with respect to $s$ is the alternating sum of four values of $B_s$. The proof with local primitives works unchanged, since their derivative along a moving boundary point is $B_s+\lambda_0(p_s)$ up to a common constant. Consequently
$$
       |F_1(x)-F_0(x)|\le 2W,\qquad
       |M_{\Gamma_1}(I)-M_{\Gamma_0}(I)|\le4W.                 \tag{88}
$$
For an ambient Hamiltonian $B_s$ is just its trace on the curve up to a constant. One can always use $\operatorname{osc}B_s\le\tfrac12\int |D_s|$ since the mean of $D_s$ is zero.

Combining the two controls gives a necessary condition for collapse. Apply to $\Gamma$ any finite succession of flows of total strain cost $B$ as in (84) and equal-area changes of total trace cost $W$ as in (87). Either kind of estimate may be used on any step. For the final curve $\Gamma'$,
$$
       M_{\Gamma'}([x_0+B,x_1-B])\le M_\Gamma(I)+4W             \tag{89}
$$
whenever the smaller interval is nonempty. The reversed estimate also holds on interchanging the curves. This follows by composing the two one-sided inequalities at the endpoints. In particular if every allowed rectangle on $\Gamma$ has $R<\varepsilon$, the right side is at most $d(I)\varepsilon^2+4W$. Thus collapse would force vanishing mass throughout a fixed neighborhood under bounded strain of cost strictly less than half the interval length, even with additional changes of vanishing trace cost. We claim this for the selected areas. Extra rectangles outside the selection may survive on the changed curves.

Here is a useful formulation with an ellipse as the initial curve. If the semiaxes are $a\ge d$, define
$$
     E_{a,d}(u)=2ad\left(\arctan((a/d)e^{u})-
                                    \arctan((a/d)e^{-u})\right).
$$
For any curve obtained from that ellipse at the indicated costs $B<h$ and $W$, the largest squared radius in $[-h,h]$ is at least
$$
       \frac{ E_{a,d}(h-B)-4W}{2\arcsin\delta}.                 \tag{90}
$$
One may use $E_{a,d}(u)\ge 2d^2\arcsin(\tanh u)$ since every ellipse rectangle has radius at least $d$. The resulting bound is independent of the major semiaxis. For instance the shear $(X,Y)\mapsto(X,Y+f(X))$ costs at most $\operatorname{osc}\int^X f$ in (87) by using its linear interpolation. Oscillatory shears can have arbitrarily large amplitude and slope at vanishing cost. One may keep a prescribed disk fixed by making the shear zero on its horizontal projection.

### Two intermediate estimates

There is also an estimate with finite integrability of the strain, allowing concentration in small regions. For $1<p<\infty$, put $q=1-1/p$ and
$$
                       L_p=\int_0^1\|S_s\|_{L^p(\mathrm{op})}\,ds .
$$
It is enough to integrate over a disk containing all the moving rectangles. For $d>0$ one has
$$
          F_1(x+d)\ \ge\ F_0(x)-
                     \frac{2^{p-1}q^{p-1}}{p}
                     \frac{L_p^p}{d^{p-1}} .                    \tag{91}
$$
Indeed by Hölder on the rectangle, $|F_s|\le\|S_s\|_p(2F_x)^q$. Increase $x$ at speed $d\|S_s\|_p/L_p$. Minimizing $(d/L_p)y-(2y)^q$ over $y\ge0$ and integrating gives (91), with a limiting argument for zero costs. As in (84) one may approximate the speeds by smooth positive majorants. Reverse the deformation to obtain the other side. At $p=2$ the loss is $L_2^2/(2d)$.

For a different estimate let $V_s$ be the boundary velocity induced by a Hamiltonian flow and put $L=\int_0^1\sup |V_s|\,ds$, with the supremum over the moving convex hull. In the alternating sum subtract along the shorter two parallel sides. With $y=F_\theta$ this gives
$$
       |F_s|\le4\min(\sin(\theta/2),\cos(\theta/2))\,
                    \sup |V_s|\sqrt y .
$$
Here $F_\theta$ denotes the derivative in the original angle coordinate. Thus if $0<\theta_0<\theta_1<\pi$ and
$$
         C=\int_{\theta_0}^{\theta_1}
              \frac{du}{4\min(\sin^2(u/2),\cos^2(u/2))},
$$
then
$$
            \ell(\Gamma_1,\theta_1)
                      \ge\ell(\Gamma_0,\theta_0)-L^2/C.          \tag{92}
$$
In fact let the integral coordinate defining $C$ increase at speed $C\sup|V_s|/L$ and minimize the resulting quadratic in $\sqrt y$. This estimate is useful when the velocity has small amplitude but large derivatives.

### A limitation of the scalar identities

The angular derivative, the triangle inequality of [4], monotonicity, the endpoint values, and the two-sided margins of §13 do not alone preclude arbitrarily flat middle intervals. Even the affine eikonal equation admits such a phenomenon as an abstract equation. We describe the distinction explicitly in §29.

## 28. An area-excess obstruction with no diameter bound

We now apply the transport estimate to the original planar question. The resulting condition depends on how much area lies beyond the inner disk and on how the boundary winds around its center. Thin excursions to arbitrarily large distances are permitted. Neither a uniform perimeter bound nor a lower bound on the width of a neck is imposed.

### Statement

Let $K$ be a bounded Jordan domain containing $B(p,\rho)$. Let $A$ be its interior area. For a conformal map $f$ of the unit disk onto $K$ with $f(0)=p$ and $f'(0)=a>0$, set
$$
      E=\frac{A}{\pi a^2}-1,\qquad
      \beta(z)=\operatorname{Im}\log\frac{f(z)-p}{az},\qquad
      W_*=\operatorname{osc}_{|z|=1}\beta .                     \tag{93}
$$
The logarithm is continuous on the closed disk with value zero at the origin, using the Riemann mapping and Carathéodory extension theorems [6]. The quotient has a removable singularity at zero and no zeros. The number $W_*$ measures angular backtracking in the conformal parametrization. The estimates below also have a purely geometric version. By Schwarz's lemma on the inverse map, $a\ge\rho$. The area integral of $|f'|^2$ gives $E\ge0$.

**Theorem.** Suppose $E\le 10^{-4}$. For each $0<\delta<1/2$ put $\alpha=\arcsin\delta$. Write $M$ for the supremum of the radii of boundary rectangles whose absolute diagonal cosine is at most $\delta$, taking zero for an empty set. Then
$$
     \boxed{\quad
        \frac{M^2}{a^2}\ \ge\ \left(\frac{19}{20}\right)^2
                         -\frac{(9+W_*)E}{\alpha}.\quad}         \tag{94}
$$
One may replace $W_*$ by the weighted quantity $\overline W$ in (98) below, calculated after normalizing $p=0$ and $a=1$. The result also holds on any interval of directed angles in $[\pi/3,2\pi/3]$ with $\alpha$ replaced by half its length.

In particular put $e=A/(\pi\rho^2)-1$. If $e\le10^{-4}$ and $(9+W_*)e\le\alpha/2$, then $M>0.63\rho$. If a ray from $p$ meets the boundary in just one point, $W_*\le4\pi$. In fact start the boundary parametrization there. A continuous argument of $f(e^{it})-p$ stays in a single interval of length $2\pi$ over the open turn, and $t$ ranges over an interval of the same length. Their difference has oscillation at most $4\pi$. More generally $k$ intersections give $W_*\le 2\pi(k+1)$ by counting the possible turns of a continuous argument. There is no monotonicity requirement on the polar angle between consecutive intersections.

Thus, for unit inner radius and fixed positive tolerance, a collapsing sequence whose areas approach $\pi$ would have to exhibit angular oscillation at least of order $1/(A-\pi)$. Even its minimum number of intersections with an outward ray must tend to infinity at this rate. If every ray already has infinitely many intersections the intersection bound is read in the extended sense. This conclusion does not follow by comparing area to diameter, which can be arbitrarily unfavorable here.

For example one can attach very thin passages, small end chambers and long winding strips to a disk in a single half-plane, retaining a ray on the opposite side of the center with just one boundary intersection. With the total added area within the preceding threshold, even an arbitrarily long appendage cannot cause uniform collapse. A fixed small chamber may be attached through a passage of width tending to zero. This allows the ratio of the area separated by a crosscut to its length to diverge.

### A conformal exhaustion of constant area

Translate and scale to $p=0$ and $a=1$. Write
$$
             f(z)=z+\sum_{n\ge2}a_n z^n,\qquad
                     E=\sum_{n\ge2}n|a_n|^2.
$$
The identity follows by integrating on smaller disks and increasing their radii to one. If $E=0$ the theorem is immediate. For $0<r<1$ let
$$
 Z(r,t)=f(re^{it})/r,\qquad
 A_r=\pi\Big(1+\sum_{n\ge2}n|a_n|^2 r^{2n-2}\Big),\qquad
 c(r)=\frac{A-A_r}{\pi}.
$$
Use a radial correction
$$
                  P(r,t)=\sqrt{|Z(r,t)|^2+c(r)}\,
                                         \frac{Z(r,t)}{|Z(r,t)|}.     \tag{95}
$$
For each fixed $r$ this is a smooth embedded circle, since the radial transformation is injective and locally invertible away from zero. In polar coordinates the transformation adds $c(r)$ to the squared radius, so it adds $\tfrac12 c(r)\,d\arg Z$ to the area primitive. The curve winds once around zero. Hence $P(r,\cdot)$ encloses exactly $A$ for every $r$. It converges uniformly to the prescribed boundary parametrization as $r\uparrow1$.

For a fixed $r$ write $\Omega(r)=\operatorname{osc}_t\beta(re^{it})\le W_*$, by the maximum principle. The flux of (95) is
$$
   \det(P_r,P_t)=\det(Z_r,Z_t)
                          -\frac{A'_r}{2\pi}\partial_t\arg Z.     \tag{96}
$$
Indeed apply $d(|Z|^2/2)\wedge d\arg Z$ to the two coordinate velocities. On an oriented subarc of a turn the absolute increment of $\arg Z=t+\beta(re^{it})$ is at most $2\pi+\Omega(r)$. For the zero-mean flux in (96) the integral over a subarc equals half the difference of its integrals over that arc and its complement. The difference of the two argument increments has absolute value at most $2\pi+2\Omega(r)$. It follows that the instantaneous oscillation cost in (87) is bounded by
$$
      \frac12\int_0^{2\pi}|Z_r|\,|Z_t|\,dt
                 +\frac{A'_r}{2}\left(1+\frac{\Omega(r)}{\pi}\right).
                                                                    \tag{97}
$$
Define the weighted quantity, for $r_0=1-E$, by
$$
           \overline W=\frac1{\pi E}\int_{r_0}^1\Omega(r)A'_r\,dr
                    \le W_* .                                     \tag{98}
$$
The denominator bounds the total mass of the weight. In particular excursions of the argument after almost all the area has been acquired have reduced effect.

For any $0<r_0<1$ Fourier orthogonality gives
$$
 \begin{aligned}
   \iint_{r_0}^1 |Z_r|^2\,dt\,dr
        &\le 2\pi\sum_{n\ge2}\frac{(n-1)^2}{2n-3}|a_n|^2
                                      \le\pi E,\\
   \iint_{r_0}^1 |Z_t|^2\,dt\,dr
        &\le 2\pi(1-r_0)+2\pi\sum_{n\ge2}\frac{n^2}{2n-1}|a_n|^2
                                      \le 2\pi(1-r_0)+4\pi E/3 .
 \end{aligned}
$$
In both integrals the inner range is $0\le t\le2\pi$. With $r_0=1-E$, Cauchy–Schwarz in (97) gives the bound
$$
                 W\le\frac{E}{2}
                 \left[\pi(1+\sqrt{10/3})+\overline W\right]
                     \le\frac{E}{2}(9+\overline W)                \tag{99}
$$
for the entire remaining deformation. A comparison all the way from the central circle using only Cauchy–Schwarz would have cost of order $\sqrt E$ in the first term. Starting the comparison at $1-E$ gives a linear estimate.

### Why the reference curve has large selected rectangles

At $r_0=1-E$, Cauchy–Schwarz on the power series gives
$$
 |Z-e^{it}|\le
       \sqrt{E}\left(\sum_{n\ge2}\frac{r_0^{2n-2}}{n}\right)^{1/2}
       \le\frac{\sqrt{E\log(1/E)}}{r_0}.
$$
The radial correction moves a point by at most $E/(2|Z|)$. For $0<E\le10^{-4}$ these estimates give $|P-e^{it}|<0.032$ uniformly. Also
$$
     \int_0^{2\pi}|Z_t|^2dt
         \le 2\pi\left(1+\frac{E}{1-r_0^2}\right)\le 4\pi ,
$$
since $n r_0^{2n-2}\le(1-r_0^2)^{-1}$. The operator norm of the radial map at $Z$ is at most $\sqrt{1+c/|Z|^2}<1.001$, so the length of this one reference curve is less than nine.

Let $\Gamma_0$ denote that curve. Both $\ell(\Gamma_0,\theta)$ and $A-\ell(\Gamma_0,\theta)$ are greater than $0.9$ for $\pi/3\le\theta\le2\pi/3$. Indeed $A\ge\pi$ and the angular Lipschitz bound is at most $1.032^2$, so both margins are at least $\pi-(2\pi/3)1.032^2>0.9$.

A rectangle with $R\le0.1$ cannot realize such an action. Its paired endpoints are at distance at most $0.2$, so the corresponding circle parameters admit shorter intervals of length below $0.27$, since $2\arcsin((0.2+0.064)/2)<0.27$. On any parameter interval the difference of the arc primitives of $P$ and the circle is bounded by
$$
                   \frac{0.032}{2}(9+2\pi+2)<0.277 .
$$
To see this, subtract the two determinants in the line integrals, retaining one term with $P-e^{it}$ against $P_t$ and integrating the other by parts against $e^{it}$. The last two units account for the endpoints. The sum for two intervals thus has a representative of absolute value less than $0.27+2(0.277)<0.9$, as required.

The annulus bound now strengthens $R>0.1$ to $R>0.95$. Put $\eta=0.032$. The four points $m\pm v,m\pm w$ have radii from the origin in $[1-\eta,1+\eta]$, so
$$
       |m|^2+R^2\ge(1-\eta)^2,\qquad
       |m\cdot v|,\ |m\cdot w|\le\eta .
$$
The smaller eigenvalue of $vv^T+ww^T$ is at least $R^2/2$ for the stated angles. Thus $|m|R\le2\eta$. But $y+(2\eta)^2/y<(1-\eta)^2$ on $0.1^2\le y\le0.95^2$, by convexity and checking the endpoints. Take $y=R^2$ to obtain the contradiction.

The selected area increment on the reference curve is therefore at least $2\alpha(19/20)^2$. Equations (88) and (99) bound its loss by $2E(9+\overline W)$. Apply (86) on each smooth intermediate curve and pass to the limiting four vertices by compactness when the resulting lower bound is positive. Rescaling proves (94), with $\overline W$ in place of $W_*$. This last step requires no regularity of the terminal Jordan curve.

[6] The classical Riemann mapping theorem and the Carathéodory boundary theorem for Jordan domains, as in Christian Pommerenke, *Boundary Behaviour of Conformal Maps*, Springer, 1992, for boundary correspondence.

## 29. Why the scalar conservation laws still permit a flat interval

Here is a test of what can be obtained from equations for the selected area alone. It is an abstract family of functions. There is no assertion that the functions come from plane curves.

For $0<\eta<1$ set $A=2\pi$ and let $a_\eta(0)=0$, with derivative
$$
 a'_\eta(\theta)=
 \begin{cases}
       3-\eta/2,& 0<\theta<\pi/3\ \text{or}\ 2\pi/3<\theta<\pi,\\
       \eta,&\pi/3<\theta<2\pi/3.
 \end{cases}                                                       \tag{100}
$$
Take the continuous piecewise linear primitive. This function is strictly increasing, $3$-Lipschitz, has terminal value $2\pi$, and satisfies $a_\eta(\theta)+a_\eta(\pi-\theta)=2\pi$. It even satisfies $a_\eta(\theta)\ge\theta$ and $A-a_\eta(\theta)\ge\pi-\theta$, as one sees by checking the breakpoints.

It obeys the spectral triangle inequality from [4],
$$
           a_\eta(s+t)\le a_\eta(s)+a_\eta(t)
                           \qquad(0\le s,t,\ s+t\le\pi).
$$
Indeed among intervals of length $t$ in $[0,\pi]$ the initial one maximizes the length in the outer two thirds. For $t\le\pi/3$ this is immediate. For $\pi/3\le t\le2\pi/3$ any interval visiting both outer thirds has to spend the full middle third between them, and other intervals can use at most one outer third. For $t>2\pi/3$ every interval contains the middle third. Integrating (100) proves the inequality. The derivative on a whole fixed neighborhood of the square still tends uniformly to zero.

Even the affine part of the new law has an abstract extension of this example. With $M$ of determinant one put $d(M)=2\log\|M\|_{\rm op}$ and
$$
               F_M(x)=a_\eta(\theta(x+d(M))).
$$
Its inverse level coordinate is the original inverse translated by $-d(M)$. The triangle inequality for operator norms gives (84) between any two matrices, since $\|L^{-1}\|_{\rm op}=\|L\|_{\rm op}$ for a determinant-one plane map. At a matrix with distinct singular values the differential of $d$ has norm exactly one for the metric of §26. The upper bound follows from (84) for this translation, and equality is obtained by further stretching in its major output direction and contracting in the other. Thus (85) holds almost everywhere. The angular triangle inequality persists as well. The angle substitution is $u\mapsto 2\arctan(e^{d(M)}\tan(u/2))$, an increasing concave map fixing both ends, hence subadditive. If the two substituted angles sum to more than $\pi$, use monotonicity and apply the inequality to a smaller pair summing to $\pi$.

This example explains a gap in the unrestricted argument. A quantitative lower bound needs information about how the area is realized by actual contact rectangles. In §28 that information came from the four vertices on an intermediate nearly circular curve, followed by the flux estimate for the rest of the deformation. For a general unit-disk domain neither the area excess nor its product with the winding term is controlled. No proof or counterexample for unrestricted planar collapse follows here.
