# Weak Rhombic Big Peg for two interleaved polar petals

[Weak rhombic Big Peg](../README.md) · Geometric families · Research draft

Let a Jordan domain contain the open unit disk about $O=0$. Its boundary outside the disk consists of two pairs of continuous polar walls
$$
 F_i(t)=t e^{if_i(t)},\qquad G_i(t)=t e^{ig_i(t)}
                       \qquad(1\le t\le T_i),\quad i=U,V.
$$
The two lifts agree at the respective tips, $f_i(T_i)=g_i(T_i)$, and $0<g_i-f_i<2\pi$ below. On common open levels assume
$$
                      f_U<g_U<f_V<g_V<f_U+2\pi .
$$
The positive boundary goes up each $F_i$ and down each $G_i$, with the two unit-circle arcs across the exterior gaps. Let $M$ be the supremum of the areas of rhombi with all four vertices on this boundary, with no condition on their order or sides.

**Theorem.** There is an absolute $c>0$ such that $M\ge c$ for
every such boundary. Rescaling the unit core to radius $\rho$ gives
$c\rho^2$. This is a research proof draft. The upper radii and their ratio can be arbitrarily large.
In particular both petals may wind arbitrarily often and have
arbitrarily narrow passages.

For larger families see [the fixed finite proof](finite-petals.md)
and [the uniform theorem](petals.md). The latter
also allows countably many excursions and weak radial monotonicity.

This note uses [connected circular sections](circular-sections.md)
(CS) Parts I–II and the winding convention of Part IV §1, the
[diagonal incidence theorem](../../rhombic-big-peg.md#s-s-01),
the [two-parameter calculation](../../rhombic-big-peg.md#s-y-03),
and [two traversals of one arc](../compact/limits.md#comparison)
Part 1, Consequences. Auxiliary angular, exterior-gap and rank
arguments are included below. In particular the references to CS
are to the current two-scan proof.

Assume for contradiction $M\to0$. We work throughout with genuine
points on the original boundary or with separately designated
artificial caps and fillings. A claim that a family has odd or
even degree always uses degree modulo two. Section and formula
numbers are local to a chapter or its Roman-numbered part.

A real contact at radius $r$ in a sequence means $f_i(u)-g_i(v)\to0$ for some genuine positions with $u,v\to r$, possibly on a subsequence. The two radii need not coincide. Let $r,R$ be the first such radii on the two petals, interchanging the names and shifting the lifts cyclically as necessary. Use $+\infty$ if none exists. We take subsequences for all the indicated limiting data, including the two actual tip limits $s,T$ for $U,V$.

We also consider a physical contact, allowing the two lifts to
differ by a multiple of $2\pi$. A regular radius is one where
every limiting wall present has a singleton limiting fiber.
At an exceptional radius retain all limiting angles approached
from any side on that wall. The underlying compactness facts
are proved in the preliminary section.

## Reduction of the proof

1. [Chapter A](#A) excludes a common finite first radius.
   [Chapters D](#D) and [E](#E) exclude two infinite first radii,
   using [B.I](#B) on magnified limits of single petals.
   We can therefore take $1\le r<R\le\infty$, $r$ finite.
2. We say that the petals are separated above a fixed level
   $e$ if for some $\delta>0$ we have
   $$
        \max(|Y|,|Z|)\,|Y-Z|\ge\delta>0
        \qquad (|Y|,|Z|\ge e,\ Y,Z\text{ on different petals}).
                                                               \tag{S}
   $$
   [Appendices M, P and Q](#M) show that this holds if both exterior
   gaps have positive openings at some regular levels below
   $e$, allowing different levels. It also holds if $e$ exceeds
   the shorter actual tip limit. [Chapters B](#B) and [C](#C)
   rule out (S) for any $e<R$. Chapter C §7 also excludes the
   remaining infinite higher first radius. Thus $R<\infty$.
3. If some exterior gap has no regular opening at any finite
   level and both actual tips escape, [Chapter F](#F) excludes
   collapse. In the remaining case let $q$ be the smaller of
   the first actual tip limit and the larger of the two infima
   of regular opening levels of the exterior gaps (using infinity
   for an empty set). Then $R\le q<\infty$, one exterior gap
   is collapsed at every regular level strictly below $q$ and
   (S) holds from each fixed $e>q$.
4. All regular openings within either petal at radii strictly
   above $q$ are impossible. Indeed each petal has already had
   a physical contact. A subsequent open component ending above
   $q$ is excluded by the two scans of B.III §1 and the extension
   C §1, using any $e$ strictly between $q$ and that upper
   endpoint. A component going to infinity is excluded by
   B.I §3. To check the upper lift for these scans, the argument
   of B.II §1 excludes every opposite-lift meeting strictly
   above $q$. The lower lift may be either one, as in C §2.
   Thus both petals have a real meeting at $q$, either by
   their actual tips or by the one-sided limits from higher
   regular levels. The outgoing angles of any continuing petal
   coincide at $q$.
5. [Chapter G](#G) selects one petal $V$ whose first upper
   cut from a protected level just below $q$ misses the whole
   incoming closed sector of the other. This may interchange
   the earlier names. No separation from the terminal fibers
   at $q$ is assumed. G–H treat a selected petal that ends
   at $q$. [Chapters I–K](#I) treat an arbitrary continuation.
   They first transport a parity on nearby positions using a
   restricted parameter region. They then localize the
   remaining possible changes at a vanishing diagonal. The
   [rank lemma](#R) and a comparison of the incoming arcs
   exclude all those changes.

Together these steps contradict collapse.

## Preliminaries

Use the regular perturbations and boundary conventions of CS, taking identical perturbations on shared faces. For tests with a parameter disk one can equivalently perturb the three equations on the compact parameter domains. Winding supplies the degree over a plane disk map away from its boundary. All perturbations may be taken arbitrarily small at each fixed index after strict exclusions have been checked. A witness to a forced equation can be recovered in the unperturbed data by compactness. A parameter going to zero slowly means that one can require the index sufficiently late for each fixed stage before taking a diagonal sequence.

A compact connected family of roots across a parameter interval
exists whenever degree continues without boundary exits and is
nonzero. Otherwise separate the two end sets by a relatively
clopen partition of the compact root set, using equality of
components and quasicomponents, contradicting degree invariance
on the part carrying the first end.

### Angular tests and one-sided limits

Normalizations by a scale bounded below still have area bound
going to zero. The square test in CS I §1 bounds every connected
union of finitely many terminal angular intervals in a consistent
lift by $3\pi/2$. If the union were longer, choose the four
directions of a square inside the available intervals avoiding
all their endpoints. This works equally on different walls and
on unit-circle arcs. In particular a full turn is impossible.

We record two elementary stability tests. An open angular interval
inside a fiber supplies crossings of any closed subinterval at radii
approaching the fiber radius. For a simple zero in angular coordinates,
products of such crossings give actual rhombi by the degree argument
of CS I §1.

* Three contacts on the circle of radius $s$ at angles
  $\phi-\theta,\phi,\phi+\theta$ and a fourth at positive radius
  $t<s$ and angle $\phi$ form a stable test if
  $\cos\theta=(s+t)/(2s)$. Only the three outer angular crossings
  are needed. In coordinates $\phi=0$, the linearized midpoint
  equations give $\dot b=\dot c$ and $\dot p=2\cos\theta\,\dot b$.
  Perpendicularity gives $s\dot p=(s-t)\dot b$, so $2t\dot b=0$.
  The requirement $t>0$ is essential. In particular a single angular
  interval from $0$ to $2\pi/3$ in a fiber at $s$ excludes the angle
  $\pi/3$ at **every** smaller positive radius, on either arm.
  More precisely it excludes the open interval
  $(\theta,2\pi/3-\theta)$ at radius $t$.
* Two sufficiently close distinct radii having angular intervals
  in common of length greater than $10$ times the radial difference
  divided by the smaller radius give a stable square. To verify this,
  put its vertices at $(x,\pm h)$ and $(x+2h,\pm h)$, with $x>0$,
  and rotate the square to the center of the overlap. For radii
  $s<t$ sufficiently close, the equations
  $x^2+h^2=s^2$ and $(x+2h)^2+h^2=t^2$ give $x\sim s$ and
  $2h\sim t-s$, with all angles in the overlap. The four radius
  conditions have independent differentials on the five-dimensional
  rhombus manifold. In the usual perpendicular diagonal frame $m\pm h_{\rm diag} e,m\pm q_{\rm diag}Je$ the equalities of the
  radii in the two adjacent pairs first give $h_{\rm diag}=q_{\rm diag}$
  and alignment of the center with the side bisector, with independent
  differentials. The two remaining squared radii have nonsingular
  derivative in $(x,h)$ by the displayed formulas. Thus the three
  rhombus equations have full rank on the product of the four
  angular intervals. Fix one redundant coordinate and apply the
  crossing argument to the other three.

Consider paths of the form $r e^{if_j(r)}$ in a compact annulus $0<a\le r\le b$, possibly several paths in each set, and suppose $M_j\to0$ for the sets. Work on a fixed radius interval of a wall, with continuous argument lifts. After rotations and subsequences take limits of the closed graphs of the lifts. A radial ordering of different walls is unnecessary.

In a vanishing shell one wall's angular oscillation is at most $3\pi/2+o(1)$. Indeed a strictly larger limiting oscillation gives four disjoint angular passages in the shell and a positive-area rhombus by CS I §1. Hence lifts are bounded after normalization, by partition into short radial intervals. Every limiting fiber is a closed interval by the intermediate value theorem. Every open angular interval strictly inside a fiber supplies actual angular crossings of its compact subintervals in vanishing shells.

**Claim.** At each radius $R$ the limiting wall has a unique limit from the left and a unique limit from the right, where defined. The left limit is an endpoint of the angular fiber.

The cluster set from either side is a connected subset of the fiber. Indeed a closed graph with nonempty connected compact fibers on an interval is connected, since the projections of a separation would separate the interval. Taking nested closures of the graphs over one-sided intervals proves the assertion.

For the left limit, no angle strictly interior to a fiber at $R$ can be a cluster value from smaller radii, even on a different wall. Use the three-outer-one-inner test in the preceding tests. For a limiting position at radius $t<R$, angle $\phi$ in a compact subset of that interior, the three outer positions on the circle $R$ at angles $\phi-\theta,\phi,\phi+\theta$ give a stable rhombus when
$$
                          \cos\theta=(R+t)/(2R).
$$
For $t$ sufficiently close to $R$ these angles lie inside the fiber. Thus the connected left cluster is a singleton endpoint.

For the right limit suppose instead there were a nontrivial right cluster. About a point in its interior choose a closed interval $[-10\epsilon,10\epsilon]$ of angles within the $R$-fiber after rotation, with $0<\epsilon<1/100$. There are actual outer angular crossings of $[-\epsilon,\epsilon]$ in $[R+\delta,R+\eta]$ for all sufficiently late indices, with $\eta>0$ as small as desired and some $\delta>0$ fixed after $\eta$. Indeed take two fixed radii strictly above $R$ in this band, with limiting angles on opposite sides of that interval, then trim the corresponding crossings. Orient the crossing from $-\epsilon$ to $\epsilon$.

Call its first point $B$ and move $P$ along the crossing to the last point. Put $v=P-B$, $d=|v|$. Stop using the initial part at the last passage $d=\delta/2$. On the remainder $\delta/2\le d\le3R\epsilon$ provided $\eta$ is sufficiently small. Solve
$$
           C-A=v,\qquad |A|=|C|=R
$$
by taking the midpoint
$$
          (A+C)/2=-\sqrt{R^2-d^2/4}\,Jv/d
$$
for the positive quarter turn $J$. This is the branch tending to the nearby inner pair at the final angular endpoints as $\eta\downarrow0$. At the start $|B-A|-d\ge\delta/2$, and at the last point $|B-A|-d<0$ with a fixed margin for small $\eta$. At every zero $|B-A|=|P-C|=d$, so $A,C$ both belong to the interior of the available angular interval. For instance $|A-R e^{i\arg B}|\le3R\epsilon+\eta$, and similarly for $C$.

The three tests $C-A=v,\ |B-A|=d$ have odd degree on this branch with the two inner angles and the path parameter of $P$ free. The first two equations have a simple root in the two circle angles because $0<d<2R$. Eliminating these equations leaves the scalar change of sign just proved. One can do the elimination first on full angle circles, restricting to the indicated branch by the strict sign of the midpoint projection on $-Jv$. Then excise to the available angular intervals, since no joint root lies outside. The lower bound on $d$ also keeps the two inner angles apart. These boundary exclusions are uniform over the chosen outer crossings by compactness of the geometric data with $\epsilon,\eta,\delta$ fixed. Replace the two inner angle variables by actual crossings in vanishing shells about $R$, using independent parameters. The crossings have degree one on their angular intervals, and the vanishing radial errors preserve the count. Every resulting rhombus has nonvanishing limiting area because the two walls of the translated pair lie on circles separated radially by at least $\delta/2$, so both diagonals have length at least $\delta/2$. This contradicts collapse and proves the right-limit assertion.

Finally the two-radius test above implies that only finitely many fibers have length above any given positive threshold. In particular the ordinary single-valued parts of the limit may be viewed as a regulated function with the exceptional vertical intervals retained.

<a id="A"></a>

## A. A common finite first radius

**Theorem.** Suppose that along the sequence each petal has a real contact with radii tending to the same finite $R\ge1$, and no subsequence has a real contact at any smaller limiting radius in either petal. Then
$$
                              \liminf M>0 .
$$

1. At the common first radius, one pair of walls across an exterior gap is separated. We use this pair to make two short artificial caps. A one-sided minimum controls even the third wall that can approach a cap.
2. We count marked rhombi on the capped loop. The genuine placements have a unique highest vertex. On a cap a winding formula accounts for the diagonal incidences. It remains to compare the formulas on placements using both caps.
3. For tips at most a right angle apart in the selected lifts, the possible disagreement is counted by side windings at adjacent contacts. We show the relevant counts are even by expanding one cap into its genuine petal.
4. At the other separations we keep track of the highest petal down to small sizes. A final angular calculation handles an exact three-quarter turn.

All arguments below suppose, to get a contradiction, that $M\to0$. We pass to subsequences without further notice. A sufficiently slow choice of a vanishing parameter means choosing each fixed stage first, then taking the original indices sufficiently late for all requirements at that stage.

### 1. Separating two of the walls

Use the angular graph conventions and degree tests of the preliminaries. At $R=1$ the two real contacts and the two unit arcs would cover the whole circle by these intervals, impossible. Thus $R>1$. Each wall has a single incoming angle as the limiting graphs tend to $R$ from strictly smaller radii. Its cluster set is connected by the interval fibers and closed graph property, as proved in the preliminaries. No incoming angle can lie strictly inside **any** wall fiber at $R$. Indeed an actual limiting position at $t<R$ close to $R$ and near that angle gives a stable rhombus with three angular crossings on the larger circle by the preliminary angular tests. Hence each incoming angle is an endpoint of its own interval. Use a superscript minus for these angles.


We need the following single-pair fact. Take just one pair of
genuine polar walls $F,G$, $f<g<f+2\pi$ in their common interval,
with the genuine base arc from $G(1)$ to $F(1)$ in positive angle
across the remaining gap, using the lift from $g(1)$ to $f(1)+2\pi$.
They need not be paired at their far ends, and may stop at
different radii. A first real contact at finite limiting radius is
impossible. This is the one-cap specialization of §§2–5, independent
of the two-pair separation proved next. For precision, at radius
one the base and the contacting fibers would cover a turn. Otherwise
trim both arms at a common angle between the incoming angles, as
in §2. The local separation (2), polar cap, even count (4) for
$C$ on $G$, and the single-pair versions of §§4–5 apply directly.
The lifted angle increment is positive between distinct positions
at equal level since the opening of the two walls lies between zero
and $2\pi$ and the base closes the remaining gap. No earlier
**real** contact is all that is used in §4. The positive capped
loop winds once around zero and §5 with $\lambda=0$ would make
the odd diagonal incidence count even. When one wall stops before
the other, only the angle order at the lesser of two tested radii
is used in the cap construction. Both joins are strictly above the
base, and the two retained terminal intervals lie on the two sides
of their common chosen angle. This proves the fact from §§2–5.

Apply it to successive petals $i,k$ in the cyclic lifts with
$g_i<f_k$, using the walls with lifts $f_k,g_i+2\pi$ and the
genuine unit arc between them. Thus an approaching exterior gap
$f_k(y)-g_i(x)$ cannot tend to $2\pi$. The single-wall shell test
and comparison at the lesser radius exclude all other nonzero
multiples as well.

If both exterior pairs had physical intersections of their limiting fibers at $R$, those intersections would be in the zero-difference lifts just proved. Together with the two real contacts they would cover a full turn. Consequently at least one exterior pair has disjoint physical fibers at $R$. In particular if both gaps collapse at **every regular radius below $R$**, their common incoming angles would already yield the forbidden two intersections. This case needs no separate gap theorem.

Label the petals $U,V$ in cyclic order so that
$$
                 f_U<g_U<f_V<g_V<f_U+2\pi
$$
on common open levels and the full limiting fibers of $F_U,G_V$ are physically disjoint at $R$. Call these two the outer walls, and $G_U,F_V$ the inner walls. Write
$$
         f_U^-\le\alpha=g_U^-\le\beta=f_V^-\le g_V^-< f_U^-+2\pi .
$$
Select the least common terminal angle $\xi$ of the $U$ pair within $[f_U^-,\alpha]$ and the greatest common terminal angle $\zeta$ of the $V$ pair within $[\beta,g_V^-]$. Such choices exist by interval connectedness and the real contacts. They satisfy
$$
              \xi\le\alpha\le\beta\le\zeta,\qquad
                    0<\Delta=\zeta-\xi<2\pi.                 \tag{1}
$$
When referring to positions use $U=R e^{i\xi}, V=R e^{i\zeta}$. If both pairs are separated and we wish to interchange the names, we select the angles afresh.

If the two inner fibers intersect physically they meet in their given real lifts. Then the whole terminal union is an interval of length at most $3\pi/2$, so $\Delta\le3\pi/2$.

Take limits of the actual terminal radii in the extended positive half-line. Leave a petal entirely genuine if its terminal radius tends to $R$. Give each remaining petal a short cap as below. We distinguish one case of the construction. If both petals need caps and both exterior pairs are separated, **all** positions of different petals approaching radius $R$ are physically separated. Indeed the lower and upper endpoints of the four limiting intervals respect the original order, since every wall continues past $R$. The two genuine gaps between these intervals therefore separate the entire petals, also modulo a turn. In this separated case choose any common angles in the incoming brackets and label them in short angular order so $0<\Delta\le\pi$. We trim both walls of each petal. In every other case use the extreme choices in (1) and trim only the outer wall of each petal to be cut. A single cap will need no angular restriction.

### 2. A cap selected by the outer wall

We describe the $U$ cut. The $V$ cut is the reflection, with the order reversed. Trimming a wall means stopping at its first approach in the terminal shell to the chosen angle. If its incoming angle is the chosen one, stop at a regular level increasing to $R$ sufficiently slowly from below and use the one-sided limit across strictly lower levels, so the retained terminal fiber is a singleton. Otherwise begin after a fixed nearby lower regular radius and stop at the first visit to a shrinking neighborhood of the chosen lift. These visits exist at levels tending to $R$ by choosing the neighborhoods sufficiently slowly. By the incoming-endpoint property the retained terminal lifts then run only between the incoming and chosen angles.

Write $F=F_U$, $G=G_U$. Trim $F$ as above. In the separated case also trim $G$. In the other cases use $G$ up to a level $R_+$ tending to $R$ slowly from above, common to the two cuts when there are two. Take $R_+$ high enough that all limiting terminal positions on the original graphs are approximated through this level, possible by diagonal selection on finite nets. When one petal remains genuine include its entire radial range through $R_+$. Thus any position on an original wall approaching radius $R$ is within $o(1)$ in radius and lift of a position on that wall through $R_+$.

In the restricted testing ranges the only common limiting real angle at $R$ of $F,G$ is $\xi$. With both walls trimmed this follows from their respective bounds by $\xi$. With only $F$ trimmed it follows from its restriction to $[f_U^-,\xi]$ and the least choice. For small positive $\sigma$ minimize **only the outer radius parameter**
$$
        \mu(\sigma)=\min\{x:\ |F(x)-G(y)|\le\sigma
          \text{ for some }y,\quad |f(x)-g(y)|\le\pi\}.
$$
Here “outer” refers to the wall $F$, even when $x<y$. The set is nonempty for each fixed small $\sigma$ at sufficiently late indices. At any minimizing pair $(u,v)$ write $Q=F(u)$, $S=G(v)$. As $\sigma\downarrow0$ slowly, $u,v\to R$ and $Q,S\to U$ by first contact. We have
$$
 \begin{split}
         &|Q-S|=\sigma,\qquad f(u)\le g(v),\\
         &|F(x)-G(y)|\ge\sigma
             \qquad(x\le u,\quad |f(x)-g(y)|\le\pi).
 \end{split}                                                   \tag{2}
$$
The second line is on the testing ranges. A strict improvement permits decreasing $x$, since at a close pair the lift constraint has slack. A reversal of the join angles would give an intermediate equal angle on the longer range with strictly smaller distance, using the order at the lesser radius.

In a sufficiently small fixed neighborhood of $U$ all compared positions on $F,G$ have nearby real lifts. The same holds for $F_V$ near $U$ whenever it occurs. Indeed its terminal interval contains $\beta\ge\xi$, has length at most $3\pi/2$, and has upper endpoint no higher than that of $G_V$, strictly below $\xi+2\pi$ by physical separation and (1). The wall $G_V$ itself is absent there. In this neighborhood (2) also gives
$$
          |F_U(x)-F_V(y)|\ge\sigma
                     \qquad(x\le u,\quad y\le R_+).           \tag{3}
$$
This is needed only when $G_U$ has its full testing range. If $G_U$ between $x,y$ visits the angle $f_U(x)$, the distance to that visit is at most $|x-y|$. Otherwise $f_U(x)<g_U(y)<f_V(y)$, giving the comparison at $y$. In each case use (2).

Retain the walls through $Q,S$ and connect them by the following polar cap $K_U$. If $u\le v$, move in positive angle at radius $u$ from $f(u)$ to $g(v)$ and then radially to $S$. If $u>v$, move first radially to $v$ and then in positive angle. Every interior point of the cap is at distance strictly less than $\sigma$ from both endpoints by the cosine law. The cap misses the retained walls by (2). More precisely, when $u\le v$ the retained $G(t)$ has $g(t)>g(v)$ for $u\le t<v$ by (2), the order at $u$ and continuity. For $u>v$ one similarly has $f(t)<f(u)$ for $v\le t<u$.

The other petal is absent from this neighborhood in the separated case. Otherwise for $u\le v$ the preceding check places the cap below $F_V$ whenever that wall is present. For $u>v$ the radial part at $f(u)$ lies below $G_U(t)$ on $v<t\le u$ by (2) on the full testing range. Both parts lie above the previous translate of $G_V$ by its separation from $U$. The same facts hold for the other cap. This gives a positive Jordan loop with radial order within each petal and the original cyclic ordering of the petals. Positions on the retained true arcs, including the joins, are called genuine.

We record a filling used later when there are two caps. Name the joins in positive order by
$$
 Q=X_0,\quad S=U_T,\qquad V_T\in F_V,\quad Y_0\in G_V .
$$
The arc $T$ runs from $U_T$ through one unit gap to $V_T$, and $Z$ from $Y_0$ through the other to $X_0$. Denote the omitted genuine excursion from $X_0$ to $U_T$ by $E_U$. There is a parametrized disk $\mathcal D_U$ bounded by $E_U$ and the reversed cap. Above the larger cut level its slices are the actual closed petal sectors. Between unequal cut levels interpolate in real angle between $f(t)$ and $g(v)$ if $u<v$, or between $f(u)$ and $g(t)$ if $u>v$. This is a strip parametrization with the far edge collapsed at the genuine tip. A slice may reverse and fold, which does not affect the parameter disk. When the angles coincide at the smaller cut we also collapse that edge.

The filling has radii at least $R-o(1)$ and misses the retained arcs except at its own joins. For the retained wall on the thin strip use the strict angle bounds just proved, together with the genuine wall order. Reversed intervals have length below a full turn by the shell bound. The filling also misses the entire other genuine petal. Indeed the constant end angle in the strip is on the cap and lies between $g_V(t)-2\pi$ and $f_V(t)$, as does the genuine end. In the separated case the same claim follows from separation of the other walls from the cap and continuity starting at the smaller cut. Each filling misses the other cap as well. At common levels both genuine endpoints of a $U$ sector and the constant cap angle are below the other cap angle and above its previous translate, by the same ordering. In the separated case the $U$ filling misses a fixed neighborhood of $V$. At radii approaching $R$ neither genuine end can enter such a neighborhood, and no interval can sweep across it starting from the short cap without an end entering it. Use the same construction for $\mathcal D_V$.

### 3. The local even count

Use positive rhombi in positive cyclic order $A,B,P,C$ with $A+P=B+C$, $AP\perp BC$. The side length is $L$, and the area is $|A-P|\,|B-C|/2$. Counts of isolated configurations mean mod-two degree with the designated parameters free. We use the marks of the diagonal incidence theorem in the introduction, requiring zero winding of each positive side arc closed by the return chord at both nonincident vertices. These conditions are locally constant by injectivity and the geometry of a nondegenerate rhombus. The proof here also works without them.

For each cap we can choose $\sigma\to0$ with the following property. At any sufficiently slowly vanishing side cutoff $\tau>\sigma$ there is an even number of placements with
$$
  P\in K_U,\quad A,B\text{ in order on }F_U,\qquad
                   C\in G_U\ \text{or}\ C\in F_V.             \tag{4}
$$
The count is even for each choice of $C$. Reflection gives the statement at $V$, with the two contacts on $G_V$. We work locally at sides at most a sufficiently small fixed $l_0>0$ for which the chart and separation assertions of §2 apply, avoiding the core and the opposite cap.

Fix a small $\kappa>0$ and take $\sigma\in[\kappa,2\kappa]$. Restrict this to a nontrivial closed subinterval on which no radius $R-\sigma$ carries an interval of length at least $\kappa/(10R)$ on the **outer** limiting wall. This is possible by the finite-exception property of §1. This extra choice will be used in §7.

First select $\sigma$ so neither join of $P$ gives any root in (4) at $0<L\le l_0$. By (2)–(3),
$$
                    |B-C|,\ |A-C|\ge\sigma .
$$
At a join all contacts are genuine and $0<|P-A|\le2M/\kappa$. The strict inequality uses the order on $F_U$ or (2). Thus for late indices $P=Q$, since $|S-A|\ge\sigma$. Put $d=|Q-A|$. In any limit of such bad roots at fixed $\kappa$, the order forces $|A|,|B|,u$ to have a common limit, and $|B-Q|\ge\kappa$. In fact
$$
          u-|A|\ge d/2,\qquad
               \mu(\sigma+d)\le |A|\le\mu(\sigma)-d/2 .       \tag{5}
$$
The direction of $Q-A$ is perpendicular in the limit to the chord $B-Q$ of length $L$ at radius $u$. Its absolute radial component tends to $\sqrt{1-(L/(2u))^2}$ in these limiting coordinates, greater than $9/10$ for small $l_0$. The sign follows from $|A|<u$. For the second inequality use the candidate $(A,S)$ in the minimum.

Suppose every $\sigma$ in the selected interval were bad along a subsequence, even allowing different minimizing pairs. Take a further subsequence with the monotone functions $\mu$ converging at continuity points of their monotone limit, using the range up to $3\kappa$. At each such point the limiting radius of $Q$ carries a fixed positive angular interval on $F_U$, with lower bound depending on $\kappa,R$, since $B,Q$ lie in a vanishing radial shell at distance at least $\kappa$. Thus only finitely many limiting radii occur. The limit function has a nontrivial open interval of constancy. On a compact interval inside it the variation of $\mu$ tends to zero. Choose a still smaller interval there. Each bad $\sigma$ in it begins a subinterval of positive length $d\le 2M/\kappa$ with drop at least $d/2$ by (5). For late indices all are within the larger compact interval. Disjoint selection with fivefold enlargement bounds the measure of their union by ten times the total variation, impossible. This proves the join exclusions. Test $C$ on $F_V$ up to its whole allowed range through $R_+$, independently of the other cut.

Now vary $L$ between $\sigma/3$ and $\tau\le l_0$. The test uses the four contact parameters, the two midpoint equations, perpendicularity and the prescribed side. Its initial count is zero by $|A-C|\ge\sigma$. No endpoint of $P$ occurs by selection. At $B=Q$ or $C=S$ an open cap contact gives a side strictly less than $\sigma$. The endpoint on $F_V$ is far away, also when that petal is left genuine since its tip then belongs to $G_V$. The inner ends and other order boundaries are excluded by size or separation. Opposite coincidences are excluded by (2)–(3) and the cap disjointness. Thus the degree stays even, proving (4).

The choices at fixed scales are independent and can be combined with arbitrarily late indices. In particular take $M=o(\sigma_i^2)$ for both. When two different scales are used successively in §7, the same assertions hold at all sufficiently late indices for each fixed pair of scales.

### 4. Incidences and the genuine part

Use the marked positive cyclic rhombi modulo cyclic relabelling on the capped loop. At a sufficiently small generic regularization they form compact one-manifolds above a regular positive side cutoff. The total number of incidences of $O$ on either diagonal is odd by the diagonal incidence theorem. The cutoff keeps every incidence since the loop has radius at least $1-o(1)$. The regularization can make crossings at the cap joins transverse and avoid simultaneous joins, simultaneous incidences and incidences at joins.

Here are conventions for regularization throughout. We first prove exclusions on the original continuous parameters. At every fixed index compactness gives persistence for sufficiently small approximations in all tests bounded away from collapsed contacts. Smooth the two increasing and two decreasing chains in radius as in the diagonal incidence theorem, giving the two core gaps minima at a common level just below one and interpolating their angles inside the gaps. Give circular parts of the caps arbitrarily small radial variation with just one maximum per cap. Smooth the turns in arbitrarily small neighborhoods with the indicated angular order. This is possible by interpolation with common weights at equal levels on either side of a turn, keeping the positive angular gaps on compact sets off the turn neighborhoods. On an uncut tip use the same smoothing. Confine the high turns on cut petals to the cap parameters. Then use small generic perturbations preserving the nondegenerate turns. If the two lower minima split slightly, the short core collars remain separated from each other. The cyclic angular order at every level persists by simplicity and orientation. At a fixed index smoothness also gives a positive lower bound on sides of cyclic rhombi. Otherwise they would lie in a single chart with strictly monotone projection along the tangent, while for a generic nearby projection the two extremes of a rhombus are opposite vertices. We can thus count below the cutoff too.

Other degree comparisons use common arbitrarily small perturbations on common parameter faces. Equivalently compute degrees on the original continuous tests with a regular perturbation of the equations, using local constancy of the marks and the strict boundary exclusions at each fixed index. The incidence and join counts use the same loop regularization. All perturbations can be taken sufficiently small to retain a vanishing genuine area bound, by upper semicontinuity at the fixed index. We continue to write $M$ for such a bound.

For two labels $X,Y$ let $K_{XY}(D)$ be the winding of the positive arc from $X$ to $Y$ with the return segment, evaluated at $D$. Omit $D$ when it is $O$. Thus $K_{XY}+K_{YX}=1$ off the chord. The actual argument increment on a positive boundary arc between distinct points of the same radius lies in $(0,2\pi)$. This follows directly from the ordered openings and gaps at that radius. With just one pair at the level use the opening of the higher excursion, whose two lifts agree at its tip. Equivalently the lift change follows by continuity of the two crossings up to the radial turn, and the complementary arc gives the remaining change up to $2\pi$. At a core or cap circular piece one can subdivide the appropriate opening or gap.

Fix for now a positive lower bound on side. A genuine rhombus in cyclic order $A,B,P,C$ can be labelled with $P$ the farther end from $O$ of the long diagonal. Write
$$
      P=m+he,\quad A=m-he,\quad B=m-qJe,\quad C=m+qJe ,
               \quad h\ge q>0,\quad |e|=1,                   \tag{6}
$$
where $J$ is a positive quarter-turn. Thus $L^2=h^2+q^2$ and the area is $2hq$. Under collapse $q\to0$ and the two short contacts coalesce at a limiting radius $r$. Since
$$
             |P|^2+|A|^2-|B|^2-|C|^2=2(h^2-q^2),
$$
the limiting radius of $P$ strictly exceeds $r$, in particular $r<R$.

We claim $K_{BC}=1$. The argument change from $B$ through $P$ to $C$ tends to zero or $2\pi$. Indeed move the higher of $B,C$ down its wall to the common lower radius. Use the equal-level increment and the one-wall shell bound strictly below a turn for the adjustment. If they lie on the same wall use the shell bound on its subarc. The returning segment contributes $o(1)$.

If the change tends to zero choose the lift along this arc starting at $\theta$ and ending at $\theta+o(1)$. The arc contains a whole higher excursion of one petal reaching $P$. Its outward wall at radius $|B|$ has lift at least $\theta$ and its inward wall at $|C|$ has lift at most $\theta+o(1)$ by equal-level order. By continuity and the order within that petal, both walls have visits to $\theta+o(1)$ between these levels. This gives a real contact at $r<R$, impossible. The comparisons include a level on the unit circle, taking the actual core arcs before regularization.

Likewise if $|A|$ had limit strictly above $r$ then $K_{CB}=1$, impossible. Hence $P$ is uniquely highest with a strict limiting margin. We have $m\cdot e\ge h/3$ eventually by (6) and $|A|\le r+o(1)$. There is no incidence at a genuine placement. The short chord stays away from zero, and on an incidence with $AP$ the neighbors would have equal radii and small positive angle from $B$ to $C$, giving $K_{BC}=0$. For the smoothed loops one can alternatively argue before regularization by compact exclusion of actual incidences at each sufficiently late index. At a genuine join the cap vertex must be $P$, since its radius tends to $R$. The triangle $BPC$ misses zero by positive $e$-coordinates.

These conclusions hold above a common cutoff $\tau\downarrow0$ chosen sufficiently slowly, by first imposing them at every fixed positive lower side bound. Require the cap diameters to be $o(\tau^2)$. At most one vertex can lie on a given cap. Two adjacent ones are excluded by size, and two opposite ones would trap a neighboring vertex on the same cap by cyclic order. If both petals remain genuine we have already contradicted odd incidence.

### 5. The winding on a cap

On a portion with a vertex on cap $i$, call that vertex $P$ and retain order $A,B,P,C$, regardless of diagonal lengths. The integer
$$
                         S_P=K_{BP}+K_{PC}
$$
is constant on this portion. In fact neither neighbor can lie on the opposite ray to $P$. In a contrary limit write $P=(R,0)$ and $B=(-b,0)$ with $b\ge1$. Then $A=C-(R+b,0)$ and $|A|>|C-P|=R+b$ because $C_x\le R$, impossible. Use reflection for the other neighbor.

At any incidence on $AP$ we have $S_P=0$. Indeed $B,C$ have equal radius and their directions straddle that of $P$ in the positive order. The sum of the two principal increments through $P$ lies in $(0,2\pi)$ and must give the actual arc increment by the preceding equal-level assertion. At a genuine join $S_P=K_{BC}=1$ by §4.

For a bit $p_i$ on the genuine join use on this cap, away from incidences, the bit
$$
         K_{BC}+1+p_i+{\bf1}_{S_P=0}(K_{AP}+\lambda_i)
                       +\phi_i(S_P)\pmod2,                    \tag{7}
$$
where $\lambda_i$ is constant and $\phi_i$ vanishes at zero and one. This bit changes at each incidence and has the correct value $p_i$ at every join.

Consider the cutoff on $K_U$. All contacts are near $U$, so genuine contacts are on $F_U$ or the inner walls, with the latter always in nearby real lifts. If the two neighbors are on the same connection then $S_P=K_{BC}=1$ by the complementary subarc. The same conclusion holds for a single cap, grouping the two inner walls together. If they are on different connections then $B$ is on $F_U$, $C$ on an inner wall, and $S_P=K_{BC}=0$. Here $K_{AP}$ is zero for $A$ on $F_U$ and one for $A$ on the inner connection. These statements follow by taking the small real increments on the indicated wall pieces, since across the inner gap the prescribed lifts continue without a turn. At $V$ the two possible values of $K_{AP}$ are interchanged by reflection.

Take first
$$
                         \lambda_U=0,\qquad\lambda_V=1 .       \tag{8}
$$
Thus the exceptions at the cutoff to the bit $p_i$ are exactly the separately even counts of §3. In the single-cap case take $p_i=0$ and use zero at all genuine and small placements. The count of incidences on the one-manifolds would be even, a contradiction.

From now on both caps are present. In particular all four original walls extend past $R$ by a fixed positive amount. We record two separation facts for $T,Z$.

* Their limiting sets are disjoint at each $r<R$. In fact the limiting intervals of each petal at that level are strictly ordered by absence of earlier real contacts. Write $F_i^*,G_i^*$ for those intervals. By order at equal levels, the lifts along $T$ belong to $[\min G_U^*,\max F_V^*]$, and along $Z$ to $[\min G_V^*,\max F_U^*+2\pi]$. This includes the two base arcs at radius one. These intervals are disjoint even modulo a turn.
* At $R$ their only possible common points are $U,V$. In the separated case this follows by trimming. Otherwise the retained $F_U$ meets the full $G_U$ only at $\xi$. The limiting $F_V$ lies at or above $\xi$. Indeed if $\zeta>\beta$ its minimum is $\beta$ by the incoming-endpoint test. If $\zeta=\beta$ and $\alpha=\xi$, it cannot reach below $\xi$ since that would make an incoming angle interior to its fiber. If $\alpha>\xi$, the $G_U$ fiber cannot reach below $\xi$ by minimality when $f_U^-<\xi$ and by the incoming-endpoint test when $f_U^-=\xi$. Now use $g_U\le f_V$. The reflected upper bound $G_U\le\zeta$ follows as well. There is no full-turn ambiguity by §1.

At a double placement with the two caps in opposite positions the side is bounded below. At a double placement with adjacent positions the translation to the other two vertices cannot flatten. Otherwise the two translates by $\pm(V-U)$ would not both be in the disk of radius $R$. A fortiori such a double placement cannot have both cap vertices at joins, since that would be a genuine rhombus of positive limiting area. We now compare (7) at the two caps.

### 6. Tips separated by at most a right angle

Suppose $0<\Delta\le\pi/2$. Use the constant bit zero on the genuine and small parts, $p_U=p_V=0$, (8) and
$$
          \phi_U(k)={\bf1}_{k\notin\{0,1\}},\qquad \phi_V(k)=0 .
$$
Rotate so that
$$
            U=(c,-s),\quad V=(c,s),\qquad
                c\ge s>0,\qquad c^2+s^2=R^2 .
$$

If the caps are opposite vertices, the remaining two limits are $(c+q,0)$ on $T$ and $(c-q,0)$ on $Z$ by orientation. We have $0<q\le R-c$, since $q=0$ would give a common position of $T,Z$ below $R$. In particular $c-q>0$, so the origin is strictly exterior. Hence $S_U+S_V=1$ at these placements, by replacing the four side arcs in the positive loop by the four geometric sides. Here $S_i$ denotes $S_P$ at the vertex on cap $i$. When these integers are zero and one in some order, the active term $K_{AP}+\lambda_i$ equals one, since $K_{UV}=0$, $K_{VU}=1$. In every other case only $\phi_U$ contributes an extra one. This compensates for the switch $K_{BC}\leftrightarrow1-K_{BC}$, so (7) agrees.

At adjacent caps the only possible positive order is
$$
                              U,V,Y,X
$$
with $Y,X$ in order on $Z$. We use $U,V$ also for the actual cap positions in this calculation. In the limit $X=U+w$, $Y=V+w$, $|w|=2s$, $w_x<0$ by the disk bound. Write
$$
                  a=K_{XU},\qquad b=K_{VY}
$$
and $T_1,T_2$ for the windings of the triangles $XUV,UVY$ at zero, off incidences. Then $S_U=a$, $S_V=b$ and $K_{XV}=a+T_1$, $K_{UY}=b+T_2$.

For $c>s$ and $|Y|\ge|X|$ at the actual placement we have $b=0$ and $T_2=0$. Indeed $|X|$ is strictly below $R$ in the limit, since simultaneous equality would force $w_y=0$ and $c=s$. The triangle $UVY$ misses zero by projection in the direction $V-X$, using $|V|>|X|$ and the perpendicular diagonals. The segment $OX$ misses the genuine arc from $V$ to $Y$, whose radii stay at least $|Y|$ by order on $Z$ except for a short portion near $V$. It also misses the return chord since $\det(V,w)=cw_y-sw_x>0$ in the limit, putting $O,X$ strictly on the same side. Thus $b=K_{VY}(X)=0$ by the marks. Use reflection to get $a=T_1=0$ for $|X|\ge|Y|$.

For $c=s$ the only translation is $w=(-2s,0)$, so $X=-V$, $Y=-U$. In the lifts starting at $-\pi/4$ the two trimmed walls of $Z$ at $R$ are between $\pi/4$ and $7\pi/4$ by their incoming brackets. Thus $X,Y$ use $5\pi/4,3\pi/4$ respectively, giving $a=b=0$ even when both occur on the same wall.

The difference of (7) at the two caps is
$$
     {\bf1}_{a\ne0}\big(1+\phi_U(a)\big)
            +{\bf1}_{b\ne0}\big(1+\phi_V(b)\big)\pmod2 .        \tag{9}
$$
Indeed if both vanish the expressions are $K_{XV}+1+K_{YU}$ and $K_{UY}+K_{XV}$, equal modulo two. For $a\ne0$ use $b=T_2=0$, and for $b\ne0$ use $a=T_1=0$.

Both $a,b$ are constant on each adjacent double interval since no side through a cap meets zero. Choose one cap consistently on such intervals. Any extra changes of the bit occur on switching caps at the endpoints. The endpoint counts with either cap leaving are equal modulo two for each fixed class, by counting both ends of these intervals. Therefore it suffices to prove evenness for each fixed $a\ne0$ at the two joins of $V$ with $U$ still occupied, and the reflected assertion for $b\ne0$.

### 7. Expanding one cap

For fixed $C=V_T$ or $C=Y_0$ the needed endpoint count is that of marked positive rhombi $P,C,A,B$ with $P$ on the open $U$ cap and $A,B$ in order on $Z$, with the weight restriction
$$
                             K_{B X_0}=a\ne0.                  \tag{10}
$$
The positive arc to $X_0$ is the final part of $Z$. At these placements (10) gives the same integer as $K_{BP}$, since the cap is short and the side misses zero with a uniform margin. At a corner where $P$ too is a join a genuine rhombus could not flatten by §5.

#### The degree comparison

Keep $C$ fixed and let $P$ range over the parameter disk $\mathcal D_U$ of §2. With $A,B$ free in order this is a four-parameter test with three rhombus equations. At a $V$ join replace $K_V$ by $E_V$ for all side tests, without changing the marks by the disjointness of its filling. For $BP$ use the path to $X_0$ and a path in the disk to $P$. For $PC$ use a path in the disk to $U_T$ and the remaining path to $C$. The other two paths are unchanged. The marks are well-defined and locally constant by homotopy in the parameter disk, since the other contacts miss its image. Conversely the side paths not incident to $P$ miss $P$. The only possible extra face here is $B=X_0$, already excluded by (10) because the arc in (10) then shrinks. Closing segments cannot meet a nonincident vertex. These path choices agree with the original marks on the cap.

The weight (10) cannot change on a root. Indeed put $e=(C-B)/|C-B|$, $m=(B+C)/2$ and write $P=m-qJe$, $A=m+qJe$, $q>0$. Then
$$
                 |P|^2-|A|^2
                   =4q\,\det(B,C)/|C-B| .                    \tag{11}
$$
A visit of $B$ to the ray opposite $X_0$ gives strictly negative determinant in the limit, since $C\to V$ and $\det(U,V)>0$. Thus $q\to0$ since $|P|\ge R-o(1)$ and $|A|\le R+o(1)$. But then $P=A$ in the limit, $|P|=R$ and $B=2P-V$ with $|B|\le R$, forcing $B=P=V$ by the disk bound. This is impossible on the opposite ray.

We show the other faces give no exits, so the degree on the cap is even. At each fixed index, apart from parameter boundary faces, diagonal coincidences are excluded by disjointness and injectivity. The order face $A=B$ is excluded since it gives $P=C$.

#### The join $C=V_T$

Consider first the genuine exit $P\in E_U$. If the diagonal $P,A$ shrinks as the two cut scales go to zero, the disk argument following (11) puts all four positions near $V$. In particular $A,B$ would lie on $G_V$ and $P$ on $G_U$, since $F_U$ misses this neighborhood. In the separated case $P$ cannot approach $V$ at all. If $B,C$ coalesce, then $B$ again lies on $G_V$. These neighborhood conclusions apply for all sufficiently small fixed scales and sufficiently late indices whenever the indicated diagonal is sufficiently small, by compactness.

At such fixed scales one diagonal would vanish along a sequence of genuine exits by the area bound. But $|B-C|\ge\sigma_V$ near $V$ by (2). If $P,A$ approach one another there, the reflected (3) gives $|P-A|\ge\sigma_V$ for $P$ through $R_+$. If $P$ lies beyond $R_+$, its limiting radius would have to be $R$ since $A$ is on the retained arc. Use the $G_U$ position through $R_+$ within $o(1)$ of $P$ supplied by §2. This gives the same contradiction, proving the genuine exclusion.

At the remaining face $A=Y_0$ the side is $L=\sigma_V$. Thus $P,B$ too are near $V$, already impossible in the separated case. In the other case we need, at a fixed small scale of the $V$ cut, the following limiting bounds
$$
        |C|,|Y_0|\le R,\qquad |P|\ge R
                        \quad\text{for filling positions near }V .        \tag{12}
$$
The first two follow from the cuts through $R_+$. If $\zeta>\alpha$, the incoming $U$ sector $[f_U^-,\alpha]$ misses the direction of $V$ modulo a turn by (1). At radii strictly below $R$ sufficiently close to it the limiting wall angles are close to their incoming values. The interpolation strip has the same property of missing a fixed neighborhood of $V$, since its extra constant endpoint is near $\xi$. This proves (12).

If $\zeta=\alpha$, fix the $V$ scale first and take the $U$ scale sufficiently small afterwards. The entire $U$ filling has limiting radii at least $R$ when the second scale goes to zero with the first fixed. Thus any failure for arbitrarily small second scales would supply limits satisfying (12). There is no circular dependence since then $\xi<\beta$ and the reflected argument has the preceding direct proof of (12). Use the symmetric order if $\xi=\beta$. With both inequalities strict no hierarchy is needed.

Take limits at the fixed $V$ scale, in the specified order if needed. Write $L\in[\kappa,2\kappa]$ for the limiting side. We have $B$ on the retained $G_V$ and
$$
    |P|\ge R,\qquad b=|B|\le u=|A|\le R,\quad v=|C|\le R .
$$
Rotate to write
$$
 C=(v,0),\quad A=(a_0,d),\quad d\ge0,\qquad
            P-C=B-A=(x,y),\quad x^2+y^2=L^2 .
$$
The angle sign follows from the cut order. The squared-radius inequalities give
$$
           x\ge-L^2/(2v),\qquad a_0 x+d y\le-L^2/2 .
$$
Thus $x=O(L^2)$ since $d\le L$ and $a_0$ stays positive. Also
$$
          u^2-v^2\le -2(A-C)\cdot(x,y)\le 2L^2
$$
by $|P|\ge|B|$, so $a_0-v\le O(L^2)$. If $y>0$ then $dy\le (a_0-v)L^2/(2v)$, forcing $a_0\ge v$ and $d=O(L^3)$ since $|y|=L+O(L^3)$. This contradicts $|A-C|=L$. Hence $y<0$. By (2) we have $|B-C|\ge L$, so
$$
                  (a_0-v)x+dy\ge-L^2/2 .
$$
This gives $d\le L/2+O(L^2)$ and $B_y\le-L/3$.

On the actual $G_V$ subarc from $A$ to $B$ there is therefore a visit to the angle of $C$, using the nearby real lifts. The angle of $A$ is at least that of $C$ before taking limits as well. Write $r$ for a limiting radius of such a visit. By (2) we have $|v-r|\ge L$, and $r\le u\le v+O(L^2)$. Thus
$$
              v-L\ \ge\ r\ \ge\ b\ \ge\ |P|-L\
                            \ge\ R-L\ \ge\ v-L .
$$
All inequalities are equalities. The angular interval from $B$ to that visit is therefore a limiting interval on $G_V$ at radius $R-L$, of length at least $L/(3R)$. This contradicts the extra closed restriction on $\sigma_V$ in §3. We have proved even degree at $C=V_T$.

#### The join $C=Y_0$

First keep $P$ on the short $U$ cap and move $C$ down the true wall $G_V$, taking $A,B$ in order after $C$ on $Z$.

* If $g_V^->\zeta$, take a small fixed $\delta>0$ with $\zeta+\delta<g_V^-$. Move to the first outward visit to angle $\zeta+\delta$ after a nearby fixed regular radius below $R$. This visit occurs at a radius tending to $R$ by the incoming limit and the approach of $Y_0$ to $\zeta$. If the moving angle first reaches separation $2\pi/3$ from $\xi$, simply stop there. The endpoint count in this alternative is zero by the disk bound $L\le\sqrt2 R+o(1)$, which follows by averaging the squared radii.
* If $g_V^-=\zeta$, move to a fixed regular radius $t<R$ sufficiently close to $R$. The retained terminal fiber of $G_V$ is the singleton $\zeta$ by trimming. Thus this whole motion stays as close as desired to $V$ by choosing $t$ close enough to $R$ and then taking the scales small.

During this motion the weight is well defined by (11) and the disk argument. In the first rule the limiting $C$ has radius $R$ and angle strictly between $\xi,\xi+\pi$ with uniform margins, by trimming and the stop. In the second rule use compactness as $t$ tends up to $R$. At either join of $P$ a genuine hit would force $P=A$ or $B=C$ in the limit, giving $B=2U-C$ or $A=2C-U$ outside the disk with a fixed margin. There are no order exits by the side bound from below. The marks use the true $V$ excursion and the indicated segment to $C$.

Now expand $P$ over $\mathcal D_U$ at the indicated stop. For the first rule at $\zeta+\delta$, all $U$ filling positions stay a fixed distance from $C$. In the separated case this holds by taking $\delta$ small. Otherwise the terminal fiber of $F_V$ cannot reach above $\zeta$, since it contains $\beta$ and the fiber of $G_V$ contains $[\zeta,g_V^-]$. This uses the greatest choice of $\zeta$. The two $U$ wall fibers therefore have upper endpoints at most $\zeta$ by order, and their lower endpoints exceed $\zeta+\delta-2\pi$ by the terminal union bound. This includes the limits of the interpolation intervals as well.

In this first rule $P=A$ in the limit is impossible by the disk argument. At a genuine exit $B,C$ would coalesce on $G_V$, since $F_U$ is separated there. Then $P=2C-A$ in the limit has radius strictly greater than $R$, since $|A|\le R$ and $P$ stays away from $C$. By (11) we have $\det(B,C)>0$, forcing $B$ strictly below $C$ in the local lift. This contradicts the first outward visit chosen for $C$, since $B$ is earlier on that wall.

For the second rule $P=A$ in the limit is still impossible at every sufficiently late fixed $t$ as the scales tend to zero. Otherwise let such $t$ tend to $R$. The disk argument gives $A\to V$, requiring $A$ on $G_V$ by separation of $F_U$ from $V$. But already at any such fixed $t$ we have $|A|\le t<R\le |P|$ in the limit on that wall. At a genuine exit we would instead have $B=C$ in the limit, again on $G_V$ by separation at all $t$ near $R$. At fixed regular $t$ the order places $A$ there too, forcing $P=C$ in the limit and the same contradiction by radius.

On both expansions the weight cannot change by the same determinant test, and the order boundaries are excluded by disjointness at each fixed index. This proves the second even count. Reflection gives both even counts for $b\ne0$. Thus (9) contributes even total discrepancy. The cap bits would then give even incidence parity, the required contradiction for $\Delta\le\pi/2$.

### 8. Tips separated by more than a right angle

The remaining range is $\pi/2<\Delta\le3\pi/2$. First consider the two types of mixed placements at the cutoff, having one cap contact $P$ and contacts on both $T,Z$. In order $A,B,P,C$ the two neighbors $B,C$ must be on different connections. Write $J_Z$ for the total parity with $A$ on $Z$, and $J_T$ for the total parity with $A$ on $T$, summed over the two caps. By §3, $J_Z=0$.

When $\Delta<3\pi/2$, follow the one-manifolds above the cutoff with exactly one cap and both connections represented, without restricting $A$. There is no genuine-join exit, since at such a join $P$ must be highest and its two neighbors must coalesce strictly below $R$, impossible for different connections. At a double placement the caps must be opposite since their distance exceeds the largest possible side. The remaining two vertices then lie one on each connection. Thus every endpoint of every double interval contributes to this boundary count. Their total parity is zero. This proves $J_T+J_Z=0$, hence $J_T=0$ also.

#### A small-size label despite overlapping tips

Assume $\pi/2<\Delta<3\pi/2$. Use different bits for the two petals, $p_U=0,p_V=1$. On genuine rhombi above the cutoff use the petal of the unique highest vertex. We claim that there is a locally constant bit on all rhombi below the cutoff that agrees with this rule at genuine cutoff contacts and equals $p_i$ at every cutoff placement on the $i$ cap.

Here are the small-size rules. On every genuine placement use the highest petal. On a placement with a cap and no $Z$ contact also use the highest petal, counting the cap as belonging to its petal. If there are both a cap and a $Z$ contact use the bit of the cap. Distinct caps cannot occur at these sizes. We check the rules on the corresponding open pieces and at all transitions.

On $T$ alone a cross-petal tie is impossible. In fact, at a maximum radius $t$ reached on both petals the two extreme contacts of this subarc are $G_U(t),F_V(t)$. Their two walls run monotonically down and up, including the regularized core collar. There can be no other vertex between $F_V(t)$ and $G_U(t)$ in this cyclic order. This would give a clockwise short chord as a directed side between two highest contacts. Translating that chord to the other side of the positive rhombus increases the average squared radius, impossible. The short angular order used here holds at any possible tie. At $r<R$ a limiting coincidence can only be across the short exterior gap, by the two positive petal openings in the lift at that level. At $R$ it follows from the single interval of length at most $3\pi/2$. The argument on $Z$ alone is identical.

It remains to check the extended arc $K_U\cup T$ near $U$. We give the details because a second inner wall can approach the same point. Suppose there is a cross-petal tie at the highest radius $t$. The last contact is $B=F_V(t)$ and we use the order $P,C,A,B$ starting at the first contact of the extended arc. At least one contact is on $K_U$, so $P$ is there. Angles are in a single local chart. Every competing $U$ contact at level $t$ has smaller angle than $B$, by the angular order including the polar cap.

* If $P$ has maximal radius, use the clockwise chord $B$ to $P$ as before.
* If $C$ has maximal radius, then $P$ lies on the radial line through the midpoint of $C,B$, since $C,B$ are opposite equal-radius vertices. Its angle is strictly greater than that of $C$. But the angle along the cap is nondecreasing. And if $C$ is on $G_U$ at level $t\le v=|U_T|$, the bound $|P|\le t$ still gives $\arg P\le\arg C$. Indeed for $u\le v$ this uses $g_U(t)\ge g_U(v)$ on $[u,v]$ as in §2. For $u>v$ it requires $t=v$.
* Otherwise $A$ is the only maximal contact of the $U$ petal. Then $C$ is also on the cap, since the genuine $G_U$ part is decreasing in radius. But $C-P=A-B$ gives $\det(P,C)=\det(P,A-B)<0$ by the angular order at radius $t$ and the small chart. This again contradicts nondecreasing angle on the cap.

The reflected statement holds at $V$. Thus the highest-petal rule is locally constant on the indicated extended arcs.

At the transition $P=X_0=Q$ from $K_U\cup T$ to a placement involving $Z$, the highest petal must be $U$. If it were $V$, the last contact would be $B$ on $F_V$, with $|Q-B|\ge\sigma_U$ by (3). Hence $C$ cannot be in the open cap, whose distance from $Q$ is strictly smaller. All contacts are therefore genuine, including the case $C=U_T$. One also has $|Q-A|\ge\sigma_U$ by (2)–(3). For fixed small cut scales and arbitrarily late indices the other diagonal would have to vanish, so $C,B$ would coalesce, both approaching the maximal radius. This is impossible by
$$
             |Q|^2+|A|^2-|B|^2-|C|^2
                   = (|Q-A|^2-|B-C|^2)/2 .
$$
This proves agreement at that transition and likewise at its reflection. All other transitions on $K_U\cup T$ involve the same maximum rule or the cap alone. At a transition from $Z$ alone to a cap only its own outer wall is nearby, so there is also agreement there.

For a mixed genuine placement touching both $T$ and $Z$ at small size, all contacts are near $U$ or all near $V$. Near $U$ the $Z$ contacts are on $F_U$. Suppose the maximal radius is attained on $F_V$. In the local order $P,C,A,B$ the first point $P$ belongs to $F_U$ and the last $B$ to $F_V$. Thus the side is at least $\sigma_U$ by (3). At fixed small cut scales and arbitrarily late indices only the diagonal $P,A$ can vanish, by the same squared-radius identity and maximality of $B$. Then $A$ too is on $F_U$ by (2)–(3), so $P,C,A$ are all on $F_U$ in increasing radial order. In particular all three have the same limiting radius, strictly lower than that of $B$ by the identity. This excludes a cross-petal tie. At a transition to the $U$ cap such a maximal $B$ is impossible. Indeed the only possible join is now $A=Q$, precisely the bad genuine root excluded in §3 with the later neighbor on $F_V$. This gives agreement with the cap bit at every such transition. Use reflection at $V$.

At a cutoff placement with $P$ on $K_U$ and the others on $T$, if the highest petal were $V$ then the last contact $B$ would be on $F_V$. For each fixed small positive side in taking the sequence limit, $B,P$ would both have radius $R$. Their positions are distinct and close. The terminal lower bound on $F_V$ gives a clockwise chord from $B$ to $P$, impossible. Use reflection at $V$. This proves the claimed small-size rule.

For precision, use the smoothing of §4, retaining strictly monotone genuine wall portions and confining high radial turns to the cap parameters. Equal-level angular order persists on the genuine arcs and core collars. In the extended-arc tie checks involving a cap and $F_V$ the two highest contacts are separated at each fixed index, since $F_V$ is disjoint from the compact cap and near-terminal $G_U$. Thus the strict angular contradiction persists under sufficiently small approximations. In the limiting check where $A$ is the only highest $U$ contact before approximation, $C$ remains on the cap or its end by strict descent on $G_U$. The other exclusions involving both $Z$ and $T$ also have a positive side lower bound at the fixed cut scales. Thus the local rules hold for sufficiently small generic regularizations as needed.

#### Comparing the two choices

For $\pi/2<\Delta<3\pi/2$ and $\Delta\ne\pi$ use (7) with $\phi_U=\phi_V=0$ and
$$
         (\lambda_U,\lambda_V)=
     \begin{cases}
         (1,0),&\Delta<\pi,\\
         (0,1),&\Delta>\pi.
     \end{cases}
$$
These constants are $K_{AP}$ for $P$ on the indicated cap and $A$ on the other. Thus at every opposite double placement the parenthesized term vanishes. The change of $K_{BC}$ to its complement is compensated by the different petal bits. At the cutoff the discrepancy with the preceding small-size rule is counted by $J_T$ when $\Delta<\pi$, and by $J_Z$ when $\Delta>\pi$. Both are even.

At $\Delta=\pi$ take $(\lambda_U,\lambda_V)=(0,1)$. In every double placement the origin lies strictly inside the rhombus by the positive lower bounds on the two half-diagonals and its limiting center zero. Thus $S_U+S_V=0$. The indicators in (7) are simultaneous, and when they are active the two parenthesized terms agree modulo two since each of $K_{AP}$ and $\lambda_i$ switches to its complement. There is still agreement, and $J_Z=0$ suffices at the cutoff.

Each case would give an even incidence count, impossible.

### 9. The exact three-quarter turn

Rotate to $\xi=0$, $\zeta=3\pi/2$. The whole terminal union is now exactly $[0,3\pi/2]$ by §1. In particular $f_U^-=0$ and $g_V^-=3\pi/2$.

We first dispose of the case in which neither tip occurs in the full terminal fibers of the other petal. Here we can obtain both $J_Z=0$ and $J_T=0$ directly by a symmetric variant of the local cuts. Trim both walls on each petal. In §2 minimize $\min(x,y)$ instead of $x$, giving (2) for $x\le u,y\le v$. This suffices for the polar caps and the entire local argument since no other petal enters either neighborhood. To exclude a bad root with $P=Q$ as in §3, at fixed scale in the limiting configuration $C=2Q-B$ with $|B|=u$, hence $|C|^2=u^2+2L^2$. Thus $u<v$ for late indices and $u$ is the minimized parameter in (5). For the opposite assignment, with $A$ earlier on $G_U$ than $C$ in outward order, reflect the proof. It gives $v<u$ and the same estimate for the minimum. Bad values for either assignment again have only finitely many possible limiting radii at fixed scale, so the plateau argument excludes both and the side continuation gives the two even counts. In this case only §§4–5 and the final comparison below are needed after the cuts.

Otherwise a tip belongs to an opposite inner fiber. Then **one terminal wall covers $[0,3\pi/2]$**, since that inner wall already contains the tip of its own petal. Consequently $\alpha,\beta$ are each zero or $3\pi/2$ by the incoming-endpoint test. Keep the one-sided cuts for this case.

For a regular $t<R$ sufficiently close to $R$ put $\epsilon(t)=\arcsin((R-t)/(2R))$. We claim
$$
   g_U(t)>f_U(t)\ge\epsilon(t),\qquad
           f_V(t)<g_V(t)\le 3\pi/2-\epsilon(t).                \tag{13}
$$
The strict inequalities follow from absence of earlier real contacts. Write $\gamma=f_U(t)$, close to zero. If $\gamma<\epsilon(t)$ take $C=t e^{i\gamma}$ and the other three positions on radius $R$ at angles
$$
  \arg B=\gamma+\pi,\quad
  \arg A=\gamma+\pi/2+\epsilon(t),\quad
  \arg P=\gamma+3\pi/2-\epsilon(t).
$$
All three angles are strictly inside the full terminal interval. They form a positive rhombus $P,C,A,B$. Its zero in the three free angles is simple. Indeed $P+A=B+C$ determines the two circle contacts $P,A$ locally given $B$, since $P,A$ are neither equal nor antipodal. Perpendicularity then reduces to $\det(B,C)=0$ with nonzero angular derivative. Three crossings on the full terminal wall and a genuine approximation of $C$ give a rhombus of positive limiting area, a contradiction. Reflection proves the other half of (13).

At an adjacent double placement the limiting square has order $V,U,Y,X$ with $Y,X$ on $T$ at angles $\pi/2,\pi$. Indeed the side tends to $\sqrt2 R$, forcing equality in the sum of squared radii and both diagonal bounds. We show that the total endpoint count at each inner join of these adjacent double intervals is even.

First fix $C=U_T$ and count $P,C,A,B$ in positive order with $P$ on the $V$ cap and $A,B$ in order on $T$, using the same marks. Move $C$ down $G_U$, keeping $A,B$ after $C$ on $T$. Stop at a fixed sufficiently late regular $t<R$, or when the angle of $C$ first reaches a small fixed $\delta>0$, whichever comes first. If $\alpha=3\pi/2$ the angle stop occurs at radius tending to $R$ by the incoming limit.

The whole motion stays as close to $U$ as desired by first taking $\delta$ small, using the terminal lower bound zero and the incoming limit, and then taking $t$ near $R$. There are no order exits since the side remains large. At the far end of $T$ the side to $P$ would be small. At either join of $P$ all four contacts would be genuine and neither diagonal could flatten by the near-square disk bound. Thus the count is unchanged. This comparison takes place on the capped loop without any filling.

At the angle stop the side $|P-C|$ exceeds $\sqrt2 R$ in the limit for $t$ sufficiently close to $R$ relative to $\delta$. At the regular stop the only possible limiting radii of $A,B$ are both $R$. Indeed take $t$ so close to $R$ that all possible positions must be in small angular neighborhoods of $\pi/2,\pi$ and near radius $R$, by compactness and the square just identified. All limiting positions of $T$ at strictly smaller radii in that sufficiently narrow shell have angles near zero or $3\pi/2$ by the incoming limits. This proves the assertion. Since $P,A$ have equal radius, perpendicularity forces $C,B$ to be collinear with zero. The only branch near the square is $\arg B=\arg C+\pi$. Solving $P+A=B+C$ now gives exactly the above three angles with $\gamma=g_U(t)$. For $P$ to have angle $3\pi/2$ one must have $\gamma=\epsilon(t)$, contrary to (13).

Reflection gives the same even count at $V_T$. Hence the total endpoint count at the two outer joins is also even for adjacent double placements. In the boundary comparison of §8 the adjacent double intervals now contribute exactly those endpoints at the outer joins. Indeed the two remaining vertices are on $T$, so the departing cap vertex must join $Z$ to give a mixed placement. Thus $J_T=0$ also in this case.

Finally use zero on genuine and small sizes, and (7) as in §6 in the short angular order $V,U$. In the original names this means $\lambda_U=1,\lambda_V=0$, so the cutoff discrepancy is $J_T=0$. Opposite doubles give agreement as in §6 with $c=s$. At adjacent doubles the two side windings from the caps to the remaining vertices are zero, since the lifts $\pi/2,\pi$ on $T$ are unambiguous in $[0,3\pi/2]$. Thus (9) gives agreement as well. The odd incidence count is again contradicted, completing the proof.

<a id="B"></a>

## B. The two scans and the separated case

**Theorem.** There is no area collapse $M\to0$ with
$$
             1<r<R\le\infty,\qquad r<\infty,
$$
and with the following separation from some fixed radius $e<r$ onward. For every two true positions $Y,Z$ on different petals with $|Y|,|Z|\ge e$ we require
$$
                    \max(|Y|,|Z|)\,|Y-Z|\ \ge\ \delta>0 .
$$
If either actual tip limit is finite it suffices to assume fixed positive separation on compact annuli above $e$. This is immediate since a bounded-radius petal is then present.

In particular the theorem applies when each exterior gap has a positive opening at some regular level strictly below $r$, allowing different levels, by the exterior-gap results discussed below. It does not assume a bound on the number of turns, the presence of singletons at contact levels, or an upper bound on either actual radius.

1. Part I shows that even one true petal has no fixed relative angular opening on any scale tending to infinity. The key is to close its two lower ends artificially and count the resulting possible contributions at the first cut.
2. Part II obtains the adjacent parity on the first capped loop. It excludes an infinite higher first radius directly.
3. Part III extends the count over the lower disk, keeping track of all genuine faces. The same comparison applies to each later opening of the higher petal. Its conclusion is an odd degree on two true walls and a filled lower sector.
4. In Part IV we read this odd degree as a parity on pairs of nearby true positions. In the absence of another opening, a change of parity forces a repeated visit to a single position in a limiting circular shell.
5. Parts V and VI exclude such a change at bounded and diverging radii respectively. Part VII concludes the iteration.

#### Exterior gaps

Apply the finite and weighted gap lemmas in Appendices M, P and Q.
Use them on the exterior pairs $G_U,F_V$ and $G_V,F_U+2\pi$ with their genuine unit-circle arcs. Choose $e<r$ above the two protected regular levels. They give (S) for the two exterior pairs separately. In using the weighted proof with unequal terminal radii, stop each arm at the smaller of its available endpoint and the minimizing upper level $D$ there. Every strictly smaller scaled radius than one is common for late indices. At one all secondary cuts use the unequal-radius convention of the trimming in Appendix P. The primary cap is exactly that of Appendix Q §1 since on the short overhang of scaled length at most $d$ there, the longer arm cannot pass the shorter tip angle, since a first earlier equality violates the minimizing product. Thus the terminal sign order still holds on the available portions, and all comparisons below the primary joins use only retained genuine positions. No value of a missing extension is used as a genuine position.

For completeness the bounds for the exterior pairs imply the same bounds for arbitrary pairs of positions. If some product tends to zero, let $D$ be the larger radius and consider the thin slab between the two tested radii. Its width is $o(1/D)$. On the available products of radial intervals in this slab each exterior pair keeps its original strict angular order with gap at least a fixed multiple of $D^{-2}$, by connectedness, the common smaller radius and the two bounds. The order within each petal at its own tested level then places any position of one petal between the same bounds relative to any position of the other, contradicting the supposed product.

### I. No opening at a divergent scale

Let $F(t)=t e^{if(t)},G(t)=t e^{ig(t)}$ for $1\le t\le T$ be two continuous genuine walls, $0<g-f<2\pi$ until the common actual tip where $f=g$. Assume $M\to0$ for genuine rhombi on these two pieces alone. Use [CS](circular-sections.md), especially Parts I–II.

**Claim.** At every diverging sequence of radii $d$, after dividing by $d$ and taking local limiting graphs outside zero, the two limiting positions coincide at every regular radius in the interior of their common range. Their lifted angles agree there. In particular no relative annulus at infinity can keep a positive angular opening between these arms.

#### 1. An odd count in a high shell

Here is the geometric argument needed. Consider levels $b\to\infty$ in physical units and use $b$ as length unit within this section. Suppose that $E$ is the genuine excursion from an outward join on $F$ through the common actual tip to an inward join on $G$, both joins tending in the new units to $H=(1,0)$. Let $I$ be a portion of the inward $G$ wall below its join, with top radius at most $1+o(1)$. Let $A$ be a genuine position tending to $H$. Let $J$ be any path in the original closed unit disk joining $F(1)$ and $G(1)$, using the original arguments of these two functions. Suppose that there is odd degree in the three equations
$$
            P+A=B+C,\qquad |P-B|=|P-C|,\qquad P,C,A,B
                         \text{ in positive order},             \tag{1}
$$
with $P\in J$, $B\in I$, $C\in E$. Suppose neither endpoint of $I$ tends to $e^{i\pi/3}$ in these units, passing to a subsequence for their limits. Suppose also that the $G$ portion joining $A$ to the available $B$ positions crosses the angular interval from $0$ to $\pi/3$ in the limiting shell. More precisely, it suffices that one such $B$ giving (1) be on the inward wall at a radius at most that of $A$, with $A$ the inward join. This is the case in both applications.

We show that at a fixed **larger** scaled radius there is a protected band in which both true walls exist over an interval of positive scaled length, with their mutual cross-distance bounded below in the scaled units.

Indeed, initially $P\to0$, $|B|\le1+o(1)$ and $|C|\ge1-o(1)$, so (1) forces
$$
                     B\to e^{i\pi/3},\qquad C\to e^{-i\pi/3}.
$$
The genuine inward portion from $A$ down to a witness $B$ stays in a vanishing relative shell. Its angular lift must use the increment $+\pi/3$ in the limit, by the $3\pi/2$ shell bound. Follow $A$ on this true portion to a small fixed positive angle $\theta<\pi/6$, still with radius tending to one. The degree remains odd. The angle may be taken small enough that neither endpoint of $I$ can occur, and the endpoints of $E$ are excluded by the displayed offsets. The limiting shapes are nondegenerate, so the genuine endpoints of $P$ are excluded by collapse. The three positions other than $P$ may be on any genuine pieces in either parameter order.

Use the incoming limit of $G$ at radius one from below and the two outgoing limits above one if the limiting common terminal radius exceeds one. Such limits exist for the scaled walls by the angular tests and one-sided limits. Choose $\theta$ in the permitted small interval so that
$$
               \theta+\pi/3,\qquad \theta-\pi/3
$$
miss the incoming and outgoing positions, respectively, and the indicated ends. There is an open interval of choices with positive margins.

Extend the path $J$ at its two ends along the genuine lower walls up to radius $\kappa$ in the scaled units, for a sufficiently small fixed $\kappa>0$. These added portions contribute nothing by the area bound. Deform the entire path, keeping the new endpoints fixed, to a circular arc at that radius. Use the closed disk of scaled radius $\kappa$ in this deformation. All comparisons remain valid because $||B|-|C||\le2\kappa$ and the three scaled positions $A,B,C$ stay arbitrarily close to the specified limiting shape for small $\kappa$, by compactness. In particular the $I,E$ endpoints remain excluded and a genuine endpoint of $P$ would give macroscopic genuine area. The selection is made with the margins above first, then $\kappa$ small. Within the interval of permissible $\theta$ choose one avoiding the finitely many limiting endpoint angles of this new $P$ arc and their antipodes. One may use a regular level $\kappa$ and take subsequences at all the chosen levels.

At limiting roots **both** $B,C$ have radius exactly one. If $B$ had radius strictly lower it would be near the incoming angle by the one-sided limit and smallness of $\kappa$, impossible. Likewise for $C$ strictly higher. Thus the two possible limiting $P$ positions are $P=\pm\kappa e^{i\theta}$ by $|B|=|C|$ and $\det(P,A)=0$. In each case
$$
       B=e^{i(\theta+\gamma)},\qquad C=e^{i(\theta-\gamma)},\qquad
                       \cos\gamma=(1\pm\kappa)/2 .
$$
Both angular solutions are transverse in the three angular variables of $P,B,C$. On the equal circles for $B,C$, substituting $B+C=P+A$ in the side test is equivalent near these solutions to $\det(P,A)=0$ with nonzero factor, since $B-C$ is perpendicular to $B+C\ne0$. This determines the angle of $P$ simply. The two midpoint equations then determine those of $B,C$ simply.

If the actual terminal limit is one, or if the outgoing limiting positions coincide, the angular crossing degree on $E$ about either target for $C$ is even. Restrict to a small radial shell about one. At the lower ends the two angles tend to zero, and at the upper boundary the angles tend to the common outgoing angle as the shell is shrunk, or the true tip joins them. There is no turn ambiguity since the two limiting angular shell intervals meet at $H$ and omit a common ray by the square test, so use one chart. The upper angles therefore lie on the same side of the target in this chart for a sufficiently small fixed shell. The two crossing counts cancel.

For the degree computation restrict $B,C$ to the small shell and each of $P,B,C$ to small angular windows about the limiting targets. All roots are included for late indices. Choose the angular windows first, then the radial shell sufficiently thin. Its radial edges miss the windows for $B,C$ by the one-sided limits, and its genuine tip is not a boundary if present. The prescribed parameter ends miss the corresponding windows. We can freeze $|B|,|C|$ to one there, by transversality and the angular-edge margin. The degree factors into the angular crossing parities and is even by the preceding paragraph. This contradicts the odd degree. Thus there are distinct outgoing positions at one. A small interval strictly above one has the asserted protection by the one-sided limits. This proves the shell argument.

#### 2. The last protected band

Suppose there is a diverging radius $d_0$ where for some fixed $\epsilon_0>0$ the walls exist on $[(1-\epsilon_0)d_0,(1+\epsilon_0)d_0]$ with all cross-distances at least $\epsilon_0 d_0$. Choose $\epsilon\downarrow0$ slowly with $\epsilon^3 d_0\to\infty$ and $\epsilon<\epsilon_0$. Let $d$ be the largest center having this same protection with $\epsilon$ in place of $\epsilon_0$. This is a compact maximum for each index.

Use CS Part I §1 with middle radius $d$ and $p=\epsilon d/2$, except that the search $(*)$ above $d+p$ might require a later middle band. If such a pair exists, take the last pair there with the fixed tolerance of CS and use its middle band in physical units. In this case the protected width is a fixed positive fraction of its radius, the new middle radius exceeds $d$, and there is no pair $(*)$ on the outward scan. The shell exclusion is valid uniformly since all these radii tend to infinity, and the actual common tip supplies the final real contact. Denote the final middle data by $d',p'$. Thus $d'\ge d$ and $p'\ge c\epsilon d'$ for a fixed $c>0$.

Scan with $h=10$ in physical units. The two starting positions at the unit circle give an inward candidate and the true common tip an outward candidate. Let $a,b$ be the two retained $G$ join radii. Then
$$
               w=b-a\ge 2p',\qquad b\le d'+w,\qquad
                         w^3/(h b^2)\longrightarrow\infty .
$$
The last assertion follows directly from $\epsilon^3 d_0\to\infty$, considering $w\ge d'$ separately. All the arguments of CS through Part II §6 apply. Indeed the only required smallness of $h$ is relative to the middle protection and to $w$, both diverging here. The lower scan starts far from the upper one, $M/h^2\to0$, and the outward join lifts approach each other by the last-pair choice. The capped loop winds once about an intermediate point by the regular angular section between the two retained walls. The lower replacement lies below the section, the upper above it with the right change of argument. One can also use polygonal radial approximations at each fixed index and choose them before the band maximum, preserving the assumed protection at $d_0$ with a slight reduction of $\epsilon_0$.

In CS Part II §7 take the near arc to consist of the lower portions of the two true walls joined by any path $J$ in the closed unit disk. This obeys the same upper radius bound $a+h$. All terms in the comparison there are unchanged except that an exit with the near contact on $J$ and the far contact on the genuine far excursion can no longer be excluded by collapse. The corner $C=Y_L$ of that section is still impossible because its geometric bound $w^3\le16 h b^2$ in physical units contradicts the preceding display. Thus the exceptional exit is odd.

Mapping the labels $A,B,P,C$ of CS to our $P,C,A,B$ gives precisely the odd count in §1, with $A$ the inward upper join, $I$ the retained $G$ and $E$ the higher genuine excursion. By CS Part II (8),
$$
                       \det(Y_L,Y_R)\ge -3hb
$$
in physical units. Thus neither endpoint of $I$ can tend to $e^{i\pi/3}$ when $Y_R/b=(1,0)$. Section 1 supplies a later protected band of fixed relative width and separation strictly above $b\ge d$, contradicting the maximality of $d$. This proves that no such $d_0$ exists.

At a regular scaled level with distinct limits the band just excluded would exist by compactness. A limiting contact with lifted difference $2\pi$, even between unequal approaching levels, would likewise supply such a band by taking the last pair $(*)$ farther out. Hence all regular limits coincide in the real lifts, proving the claim.

#### 3. An outward scan escaping alone

The same comparison excludes any scan going out to $b\to\infty$ with an inward candidate at bounded radius and a fixed protected middle band, when the inward retained radius $a$ stays bounded. Use $h\to0$ slowly in physical units if the inward candidate has vanishing distance. A last-pair issue on the upper scan is absent if $b\to\infty$ by §2. Here $w/b\to1$, so the width bound again fails, and §1 would give the excluded larger protected band.

### II. The first two cuts

Use this part for $1<r<R\le\infty$, $r<\infty$, with the separation on compact annuli stated above. We will not need (S) at infinity until Part IV.

#### 1. The scans

Take the two connections through the unit gaps, from the first petal to the second and vice versa. In the notation to be used throughout they are
$$
      F:\ G_U\ \text{down},\ \text{unit gap},\ F_V\ \text{up},
 \qquad
      G:\ G_V\ \text{down},\ \text{unit gap},\ F_U\ \text{up}.
$$
Below $r$ their limiting positions are disjoint at every level. Indeed the two openings are strictly positive in the real lifts and the four walls are ordered on all common levels there. The two strictly open limiting gaps **within** the petals separate the limiting connections, including at the core by the actual unit intervals. More explicitly each of the full $F_i$ intervals lies strictly below its corresponding $G_i$ interval, and the lower and upper endpoints of the four intervals respect the cyclic order by comparison at equal levels. The same assertion for nonadjacent walls then follows immediately.

Above a fixed level $e<r$ sufficiently close to $r$ the different petals are separated on compact annuli by assumption. Thus no physical closure other than a real one is possible on either petal below its first radius. An approaching difference $2\pi$ at such a level would sweep an incoming angle of the intervening other petal if the latter is still present. In detail, if the full angular fibers contain $\theta,\theta+2\pi$, the incoming angles $f^-,g^-$ have an incoming angle $w^-$ of the intervening petal with $g^-<w^-<f^-+2\pi$ by separation. Either the second fiber or the first shifted by $2\pi$ must then contain $w^-$. This works also at the other petal's actual tip limit. Above that limit a $2\pi$ contact is impossible by CS Parts I–II. Indeed take the last pair $(*)$ of CS above a fixed radius between that limit and the approaching pair. After scaling by this last level the resulting middle band has fixed width and separation. The approaching pair is an inward scan candidate of vanishing relative distance, with the other petal strictly below it. The outward candidate is the actual tip. Thus all true near positions stay below the higher near join radius and the true far excursion has the right change of argument. The bounded-middle contradiction of CS Part II §7 applies. At divergent scales use Part I, which excludes approaching differences $2\pi$ there independently. The same argument excludes every $2\pi$ approach on $V$ above the first real contact as well.

Starting at regular levels sufficiently close below the two first radii, scan separately **outwards** on the two pairs as in CS Part I §1, at the same small threshold $h\downarrow0$ slowly, $M=o(h^3)$. For $R=\infty$ start the second scan at any fixed regular level above $r$. Use both true tips as candidates when needed. The lower joins tend to radius $r$, the higher ones to $R$ in the extended sense. Write $K_L,K_H$ for the two caps and $E_L,E_H$ for the two omitted true excursions, in the direction of the corresponding caps. The two connections retained after these scans have cross-distances at least $h$, with equality only at the choices of tips, by compact separation elsewhere and the scan rule. Indeed an escaping cross-pair can only be on the two retained $V$ walls. Both pairs of join angles have small lift difference in their respective petal lifts. Add the straight caps. This is a positive Jordan loop winding once about zero by the increments of the two lifts and the two unit gaps. Denote the cap endpoints by
$$
                 Y_L\to X_L\quad\text{and}\quad X_H\to Y_H
$$
in traversal order, so the retained $G$ goes from $Y_H$ to $Y_L$. Write $a=t(Y_L)$ and $b=t(Y_H)$ in physical units. In particular $b-a$ stays bounded below.

Use the regularizations of CS Part I §2. The genuine graphs may first be made polygonal and strictly radially increasing, preserving the core endpoints and cyclic order. The core arcs may be left circular or made arbitrarily close to them. The projections at the joins are locally strictly monotone because of the nonzero radial derivative on each adjoining polygonal wall and the tangential direction of the circular piece. At either cap this is the same closest-pair assertion as in CS.

#### 2. The lower prescribed vertex

The diagonal assignments of CS Part I §2 apply with radial order on the single retained $G$ replaced by parameter order **from $Y_L$ to $Y_H$**, and likewise for $F$. In this step the rules only choose a diagonal, with no need of a size assertion on four contacts on a single connection. The mixed separation and closest-pair checks are unchanged. In particular after reflection and reversal if necessary we obtain $S_G=1$ in that section. Its (2) gives
$$
                 n_{LF}+g_L=1,\qquad n_{LG}=g_H+m_G .         \tag{1}
$$
Here the subscript $H$ replaces the far label $R$ of CS.

We show $g_L=0$. In this count move the prescribed genuine $Q=X_L$ down its own $G_U$ wall to radius one. The other three contacts lie in order on $G$. Call the two extreme contacts $D,E$, the intervening one $N$. The diagonal $QN$ is mixed and the side $l$ is at least $h$. Thus $|DE|\le 2M/h=o(h^2)$. The radius of $N$ is at most the larger of those of $D,E$ because the profile has only a minimum along this connection. Consequently
$$
                 |Q|^2-\min(|D|^2,|E|^2)\ge2l^2-|DE|^2>0.
$$
This excludes the final core face and bounds all positions. It excludes the endpoint at $Y_H$. At $Y_L$ both extreme radii approach $r$ and $|Q|\le r+o(1)$, so $l\to0$. All three contacts are then in the same terminal portion of $F_U$ by cross-petal separation.

The total endpoint count at $Y_L$ is even. Apply the far-tip argument of CS Part II §§1–4 to the two terminal portions of $U$, reflecting and reversing as necessary. The three ordered positions are on the one wall $F_U$ with prescribed end $Y_L$, the fourth on the other wall. This is exactly its genuine family (1). All components meeting that end remain in the last local band by the short sweep of §1, so cannot reach any added boundary at the bottom of the two portions. In particular the prescribed $Q$ remains there as well by the displayed squared-radius bound. Their endpoint parity at $X_L$ is even by that result, hence so is their total at $Y_L$. There are no other order exits. Thus $g_L=0$.

#### 3. The high transfer

The genuine transfer of CS Part II §5 applies to the other end of the connection. Indeed in the last five $h$-units of radius all contacts in increasing parameter order above a given one are on the single $G_V$ wall and have increasing radii. Hence the three-family sweep and common cut arguments there apply without modification. The endpoint $X_L$ cannot appear in the first family above the cut by the same squared-radius identity. For the third family **below** the cut the only extra check is that its endpoint called $P=Y_R$ there is impossible. In the labels of CS this endpoint has $t(P)=b$, $t(A)\le b-3h$ and $t(B)\ge b-h$. Thus $|AP|\ge3h$, so $|BC|\le2M/(3h)=o(h)$ and $t(C)\ge b-h-o(h)$. This contradicts the opposite signs of
$$
           t(A)^2+t(P)^2-t(B)^2-t(C)^2=2l^2-|BC|^2 .
$$
All other endpoint checks are those of CS. Consequently the genuine transfer (6) there gives, in the labels $P,C,A,B$ of the two-petal comparison,
$$
                 n_{LG}=g_H+m_G
                    =\#\{P=Y_L,\ C\in E_H,\ A<B\text{ on }G\}.
$$
Consequently, in positive geometric order $P,C,A,B$ with $A<B$ meaning parameter order on $G$ **from $Y_H$ to $Y_L$**, the adjacent boundary parity gives
$$
\begin{aligned}
 D(X_H)+D(Y_H)&=1+N,\\
 D(C)&=\#\{P\in K_L,\ A<B\text{ on }G\},\\
 N&=\#\{P=Y_L,\ C\in E_H,\ A<B\text{ on }G\}.              \tag{2}
\end{aligned}
$$
Indeed the left side is $n_{HF}+n_{HG}=n_{LF}+n_{LG}$ by CS Part I §2.

#### 4. An infinite higher first radius

Suppose $b\to\infty$. For either $P=X_L$ or $P=Y_L$ a genuine placement with $C\in E_H$ and $A<B$ on $G$ is impossible. Indeed $P$ is bounded. A short $CB$ is impossible since $|A|\le b+o(1)$ whereas $|C|\ge b-o(1)$. A short $PA$ puts $A$ and therefore also $B$ at bounded radii by the profile of $G$, again impossible. The genuine count on the right above is therefore zero.

Using the resulting odd sum of the degrees at $C=X_H,Y_H$, move $C$ along $E_H$ keeping $P$ on $K_L$ and $A<B$ on $G$. Now $|P-C|\to\infty$, ruling out $B=Y_L$ and $A=B$. The order also excludes diagonal coincidences. There remains odd degree with
$$
                         A=Y_H,\quad B\in G,\quad
                         C\in E_H,\quad P\in K_L .
$$
Every such placement has $|B|/b\to1$, so one may restrict $B$ just to the inward $V$ wall. Apply Part I §1. Its low path now has bounded physical radius and both its endpoints on true $U$ walls. For the extension of this path to radius $\kappa b$, follow those true walls. If the genuine $U$ tip comes earlier, simply deform the low path to the genuine connection through that tip inside the disk of radius $\kappa b$, obtaining zero degree. Otherwise extend as there and close at $\kappa b$ by a circular arc. The argument gives the same forbidden high protected band on $V$. This excludes $R=\infty$.

### III. The two disk comparisons

#### 1. The two kinds of loop

For the initial loop of Part II we now have $a\to r,b\to R<\infty$. In this part use $a,b$ also for the limiting cut radii. Retain the notation
$$
          Y_L\xrightarrow{K_L}X_L\xrightarrow{F}X_H
                 \xrightarrow{K_H}Y_H\xrightarrow{G}Y_L .
$$
Write $L,H$ for the limiting positions at the two cuts. The inward $G$ goes from $Y_H$ to $Y_L$. The omitted genuine arcs $E_L,E_H$ have the directions of the corresponding caps.

We also use a subsequent loop built on any bounded component $(a,b)$ of the open set
$$
  \mathcal O=\{t\in(R,T): \text{the two full limiting physical fibers of }V
                                \text{ are disjoint at }t\}.
$$
At both ends the two fibers meet, including at $R$ or a finite actual tip level if present. All physical contacts are in the zero-difference lift by Part II §1. Choose a small protected middle band and apply both distance scans of CS Part I §1 to the true $V$ walls. The close candidates at both levels and cross-separation on compact interior intervals give the cuts at the required limiting levels. Take a subsequence for the limiting positions. The circuit is positive by its winding at a middle point between the retained arms. The retained $F,G$ are now just the two walls of $V$. The omitted $E_L$ runs through the lower portions of $V$, the core gaps and the whole true $U$.

For either kind of loop take $h\to0$ slowly with $M=o(h^3)$. The upper joins satisfy
$$
 \arg X_H\le\arg Y_H,\qquad
      |X_H-Y_H|=h,\qquad
               |X_H-B|\ge h
$$
for retained $B$ on $G$. A reversal of the angles in their actual petal lifts would give an equal-angle visit between their radii at smaller distance by equal-level order. For any sufficiently small **fixed** upper scale both upper join radii are at most $b+o(1)$ as the indices tend to infinity, by the upper scan candidates.

#### 2. Initial parity and the lower disk

Use the mod-two counts of Part II (2) in positive geometric order $P,C,A,B$, with $P+A=B+C$ and $|A-C|=|A-B|$. We have
$$
                         D(X_H)+D(Y_H)=1+N.                  \tag{1}
$$
For the initial loop this was proved in Part II. For the subsequent loop use CS through Part II §5 with $S_G$ odd after reflection if necessary. These arguments require just the retained arms and the far continuation. In the correspondence of labels $A,B,P,C$ there to $P,C,A,B$ here, we obtain $n_{LF}=1$, $n_{LG}=N$ by the near-tip and far-tip arguments. This gives (1) by the adjacent boundary parity. For both loops the genuine face at $P=X_L$, corresponding to the one at $P=Y_L$ counted by $N$, is empty. Indeed $PA$ is mixed of length at least $h$, so $C,B$ would coalesce, impossible by $|P|\to a$, $|A|\le b+o(1)$ and $|C|\ge b-o(1)$ in $P+A=B+C$.

Use a parameter disk $D_L$ bounded by $E_L$ and the reversed $K_L$. In the initial case take the actual closed $U$ sector above the larger join radius, and fill the remaining boundary loop by radial contraction to zero. This remaining loop uses the small cap, the genuine overhang between the two join radii and the base arc of that sector. In the subsequent case replace the entire $U$ excursion in $E_L$ by its unit base arc, fill the resulting loop by radial contraction and attach the closed $U$ sector along that arc. Thus the part of the disk at any fixed positive gap above $a$ lies entirely in the actual closed $U$ sector, which occurs there just once.

On compact annuli the disk remains a fixed positive distance from the genuine $E_H$. For the part of high radius use the cross-petal separation, which extends to the closed $U$ sector against a true $V$ wall. Indeed, if a nearby position at a slightly different radius lies in the sector, continue its angle to the radius of the tested wall position. A bounding wall must be met by equal-level order, even if the $U$ sector ends first by narrowing to its tip. This would give a forbidden pair of approaching true positions. All other parts of the disk are separated from $E_H$ by the radial gap.

In particular the winding of its boundary at every point of $G$ off $Y_L$ is zero. This arc misses the boundary by the cap properties and by injectivity and connects to $Y_H$ outside the disk. Consequently a zero diagonal $PA$ in an interior disk comparison with $A$ on $G$ contributes evenly, exactly as in CS Part IV §1. Indeed at $P=A$ the remaining equations are $B+C=2A$ and the number of disk preimages of $A$ modulo two is this winding. The case $A=Y_L$ will always be excluded by the side bound and order. Use compatible generic perturbations of the degree conditions at each fixed index as in CS, or the degree of the coupled system $P-A=0,\ B+C-2A=0$ at this zero-orientation face.

#### 3. A high genuine hit cannot occur at a fixed upper join

Fix $C=X_H$ or $Y_H$ and consider true placements with
$$
                       P\in E_L,\qquad A<B\text{ on }G.
$$
We claim that **only** placements with $|P|\le a+o(1)$ and $P,A$ coalescing can occur. In general the side $|P-C|$ is bounded below by the disk separation. All positions are bounded by the midpoint equation. If $P,A$ coalesce then the assertion follows from cross-petal separation and the description of $E_L$. In fact $G$ above $a+o(1)$ is entirely on $V$, whereas $E_L$ there is on $U$.

Suppose instead that $C,B$ coalesce. Then $B,A,C$ have radii tending to $b$ since $G$ starts on the true inward $V$ wall and $A$ lies between the upper join and $B$. Hence $|P|^2=b^2+2l^2+o(1)$ for side $l$ bounded below. At $C=X_H$ the retained distance bound rules out $|C-B|=O(M)$. At $C=Y_H$ write $Y=Y_H$, $X=X_H$, $y=|Y|$, $x=|X|$. The determinant identity gives
$$
                  \det(B,Y)>0,\qquad
           \arg B<\arg Y,\qquad |B|<y
$$
in the true local lifts. Indeed $|P|>|A|$, and $B$ and $Y$ have coalescing angles in the lift by the shell bound.

We spell out the scale choice. For all sufficiently small fixed cut scales, any such bad placements at arbitrarily late indices have $y\to b$. Otherwise at scales decreasing to zero we could find limiting radii different from $b$ tending to $b$. At each such radius the full inward $V$ fiber has a nontrivial angular interval of length bounded below independently of scale since the positions $B,Y$ coalesce at fixed scale as the index increases, while the intervening $A$ stays a fixed distance away. Only finitely many such radii occur on a compact annulus by the two-radius test of the preliminary angular tests. The side margin and the inequalities just used may all be taken uniform by the preceding compactness argument. Thus, since $x\le b+o(1)$ at that fixed scale,
$$
                 y-x\cos(\arg Y-\arg X)
                  =\frac{y^2-x^2+h^2}{2y}
                  \ge \frac{h^2}{3b}
$$
for late indices. Choose the final diagonal sequence of scales slowly enough to preserve these strict tests.

If $\arg B\ge\arg X$, decreasing radius from $y$ to $|B|=y-o(1)$ at fixed scale and decreasing the angular difference give $|B-X|<h$. Otherwise $\arg X-\arg B>0$ and $\arg Y-\arg X=o(1)$ at fixed scale, so $y-x$ is positive bounded away from zero there. In particular $x<|B|$. The true inward $V$ wall at radius $x$ has angle above $\arg X$ and hence visits that angle between $x$ and $|B|$. Its distance to $X$ is strictly less than $h$. Both cases contradict cut separation. This proves the claim.

#### 4. Cancellation of the genuine lower faces

At each fixed $C=X_H,Y_H$ extend $P$ over $D_L$ with $A<B$ on $G$. We obtain
$$
  D(C)=J(C)+I(C),\qquad
  J(C)=\#\{P\in D_L,\ B=Y_L,\ A\in G\},\qquad
  I(C)=\#\{P\in E_L,\ A<B\text{ on }G\}.                     \tag{2}
$$
Indeed $|P-C|$ is bounded below, so $A=B$ and $A=Y_H$ are impossible. A zero $CB$ is excluded by order or cap separation. A zero $PA$ contributes evenly by §2.

Next keep $B=Y_L$ and move $C$ over $E_H$ with $P\in D_L$, $A\in G$. The diagonal $BC$ spans the radial gap. The short-cap face of $P$ and $A=Y_L$ are impossible by the side bound. Again a zero $PA$ contributes evenly. Thus
$$
 \begin{aligned}
   J(X_H)+J(Y_H)&=Q+W,\\
        Q&=\#\{P\in D_L,\ C\in E_H,\ A=Y_H,\ B=Y_L\},\\
        W&=\#\{P\in E_L,\ C\in E_H,\ A\in G,\ B=Y_L\}.       \tag{3}
 \end{aligned}
$$
Every placement counted in $W$ has $P,A$ coalescing by the genuine area bound and the length of $BC$. It follows once again that $|P|\le a+o(1)$. All these comparisons have bounded positions by the midpoint equation, even for an unbounded upper or lower excursion.

Finally move $C$ over $E_H$ with $P\in E_L$, $A<B$ on $G$ and impose the extra condition
$$
                             |P|\le(a+b)/2 .
$$
Here all positions are bounded, the side is bounded below and all placements are genuine. A short $CB$ is impossible, since $2b\le |P|+|A|+o(1)$ would contradict the restriction. Thus $P,A$ coalesce and $|P|\le a+o(1)$. There is no face on the extra cut, nor at $A=Y_H$. At $C=X_H,Y_H$ the full counts $I(C)$ are included by §3, and at $B=Y_L$ the full count $W$ is included by (3). At $P=X_L$ there are no hits by §2. At $P=Y_L$ the count is $N$. Both diagonal coincidences are excluded by order and injectivity. Consequently
$$
                          I(X_H)+I(Y_H)=W+N.                 \tag{4}
$$
All equalities concern the same faces of the common equations, with the same regularization on shared faces. Equations (1)–(4) give
$$
                                 Q=1 .                      \tag{5}
$$
This cancellation uses neither singleton end fibers nor side windings.

#### 5. Subsequent loops have separated limiting tips

For every subsequent bounded component there is a uniform lower bound on $d=|H-L|$ in a compact radial range. Indeed CS Part II §6 through (8) applies to this component exactly as in §2 above. Returning to physical units and passing to the limit gives $\det(L,H)\ge0$. At a limit of (5) write
$$
    L=(c,-u),\quad H=(c,v),\qquad c=\det(L,H)/d\ge0,\qquad
                 u+v=d,\quad v>|u| ,
$$
so $P=L+\alpha$, $C=H+\alpha$, $|\alpha|=d$, $\alpha_x\ge0$ and $|C|\ge b$. For $u\ge0$ we have
$$
                   |P|^2-b^2=2c\alpha_x+2u(d-\alpha_y)\ge0.
$$
For $u<0$ we have $2v\alpha_y\ge-d^2-2c\alpha_x$, so
$$
            |P|^2-a^2\ge(d^2+2c\alpha_x)d/v>0.
$$
In both cases $|P|>a$. This remains true when $c=0$. Hence $P$ belongs to the limiting closed sector of $U$, and the separation of that sector from $L$ on $V$ gives $d\ge\epsilon>0$ on compact radial ranges.

#### 6. Lowering the prescribed vertex at high components

There is also a useful consequence for **bounded** components whose endpoint levels are successively tending to infinity. By §5, every subsequent component gives limiting positions $L,H$ with $\det(L,H)\ge0$ and an odd count
$$
                  P\in D_L,\quad B=Y_L,\quad A=Y_H,\quad C\in E_H.
$$
We claim that at all sufficiently high such components the following count is also odd.
$$
                  P\in D_U,\quad B=G_V(1),\quad A=Y_H,\quad C\in E_H .
$$
Here $D_U$ is the true closed $U$ sector above the unit circle including its unit base arc, using the orientation of each selected loop. The limits along the original family are taken for each component separately before increasing its height.

Indeed all roots of the first count have limiting $|P|>a$ for each component by the geometric estimate of §5. Thus the count is unchanged on restriction to the $U$ sector, since the remaining part of $D_L$ has radii $\le a+o(1)$ and the sector occurs just once. Keep $A=Y_H$ and move $B$ from $Y_L$ down the genuine inward $V$ wall to radius one. At each fixed component the diagonal $BC$ spans the positive radial gap. The $C$ endpoints give short sides. A true boundary hit of $P$ is impossible by the cross-petal separation at the fixed height of $A$, and the sector stays away from this $A$. The only possible exit is $P$ on its unit base arc. If this occurs with odd degree along a sequence of components with $b\to\infty$, use Part I §1 with that arc as $J$ and this lower portion of $G_V$ as $I$. Its upper endpoint cannot tend to the forbidden angular position by $\det(L,H)\ge0$, and the lower endpoint tends to zero in the new units. The witness $B$ and $A$ are joined along the true inward wall as required. The resulting protected band again contradicts Part I §2.

### IV. Matching positions on the two walls

#### 1. The parity on close pairs

In what follows $B=B_0$ is fixed initially, $P$ is in the lower disk and the equations are
$$
        P=B+C-A,\qquad |A-C|=|A-B|,\qquad
                      P,C,A,B\text{ in positive order}.       \tag{1}
$$
Here $C,A$ vary independently on the entire upper excursion $E_H$. We impose no parameter order. There are two situations to exclude.

* **Fixed cut.** Use any one loop of Part III at fixed finite $a<b$. The lower disk is $D_L$ and $B_0=Y_L$. Suppose there is no member of $\mathcal O$ higher than $b$.
* **Cuts going to infinity.** Use Part III §6 with $b\to\infty$, lower disk $D_U$ and $B_0=G_V(1)$. Choose the original indices sufficiently late for all its strict tests and for the two upper joins to coalesce even in physical units. There is no condition on $\mathcal O$.

At fixed $A=Y_H$ the degree of (1) with $C$ free on $E_H$ is odd in both situations. The diagonal $BC$ stays bounded below and so does the side $|A-B|$. In a bounded region $P=A$ is impossible by disk separation and a genuine exit of $P$ is excluded by collapse. A cap hit of $P$ in the fixed case would give $|P-B|$ too small. A unit-base hit at a high cut is similarly impossible.

Here is the check for escaping positions. If $|A|$ diverges, then $|P|/|A|\to1$ by $|P-B|=|A-B|$. At a genuine $P$ exit, the diagonal $BC$ stays bounded below and $PA$ must tend to zero. Thus $C=2A-B+o(1)$ and $|BC|\sim2|A|$, contradicting collapse by (S). If $|A|$ is bounded all positions are bounded. A zero $PA$ in the disk itself is impossible since the high disk there consists of actual closed $U$ sectors, disjoint from the $V$ walls. Thus the parity stays well defined even when the whole parameter square over the actual excursion is used.

Call a pair close if $|A-C|\le\eta\max(|A|,|C|)$ for a small fixed $\eta>0$. No such pair can be a root. Color it by the mod-two degree of (1) along a path in the true parameter square from $(A,C)=(Y_H,X_H)$ to this pair, with $P$ free in the lower disk. Independence of the path follows by homotopy with fixed endpoints since the square is contractible and the preceding boundary exclusions hold. The color is constant on any path of close pairs. The initial pair has color zero and the pair at the true tip has color one. Indeed move $C$ to $Y_H$ first, using the given odd count, and then move both points together.

#### 2. A repeated visit

For each genuine level $v$ between the larger join radius and the actual tip radius set
$$
 d_i(v)=\min\frac{||A|-v|+||C|-v|+|A-C|}{v},\qquad i=0,1 ,
$$
minimizing over the close pairs of color $i$ with $A$ on the inward wall and $C$ on the outward wall. These two minima are continuous in $v$, by compactness. Uniformly on this interval $\min(d_0,d_1)\to0$. Otherwise choose offending levels, taking a limiting graph about each such level, rescaling by the level itself when it diverges. At an interior radius in these limits the two fibers have a common position by the condition on $\mathcal O$ in the bounded case, and by Part I and one-sided limits in the unbounded case. If the level limits to one of the two extreme radii in the chosen units, use the joined ends or the actual tip. This gives a pair contradicting the lower bound.

Since $d_0$ at the lower end and $d_1$ at the upper end tend to zero, there are levels $v$ at which both tend to zero by continuity. Pass to limits in units of $v$. The two limiting fibers at one meet in a connected angular interval, by the angular square test. This is true also for the restricted arms at an extreme level. Take compact limits of the two colored pair sets near this shell. Their diagonal sets at radius one are both nonempty and cover this interval. They meet. Consequently at each late index there are pairs of different colors whose four positions tend, in the chosen units, to the same point $X_0$ on the limiting circle. The mixed pairs are close too. Two pairs differing in just one parameter therefore have different colors. Denote their common point by $X$, and let $Z$ be the changing point, so $X,Z$ stand for $A,C$ in one order. On the other true arm the portion $J$ between the two visits of $Z$ lies in a shrinking shell about the common circle, by radial monotonicity. Both ends of $J$ tend to $X_0$. We have odd degree with
$$
                  Z\in J,\qquad P\text{ in the lower disk},
                       \quad X,B\text{ fixed}.               \tag{2}
$$
In particular the limiting arc of $J$ has positive angular length. The limiting true set $E$ of the boundary of the disk away from its cap or unit base consists of portions of finitely many radial graphs, with unit arcs allowed as isolated exceptional levels. For divergent $v$ only the true $U$ walls occur away from scaled radius zero.

#### 3. A line forced by (2)

Use physical units and $t=\lim v$ at a bounded discrepancy, and units of $v$ and $t=1$ at a divergent one. In either case $|X_0|=t$.

At $X=X_0$, $|B|<t$, the positive completion by the circular point $Z$ on $|Z|=t$ is unique and transverse. When $Z=C$ the displacements from $A$ are $\pm2\arcsin(|A-B|/(2t))$. The vector $B-A$ is strictly between the two candidate directions of $C-A$ on their inward side. The condition $\det(B-A,C-A)>0$ selects the negative displacement. When $Z=A$ the perpendicular bisector of $BC$ crosses the circle transversely, since the midpoint is strictly inside it. Take the intersection to the left of $BC$. In both cases $Z\ne X_0$.

Restrict to a small chart of $(X,B)$ on which this completion is analytic and stays in a fixed short angular window off $X_0$, the only positive branch there. The true lower arc may be shortened to a subarc with nontrivial connected limit. In (2) restrict $J$ to that window. This loses no roots at the starting positions for late indices. The angular edges cannot carry roots. The degree stays odd on true paths of $X$ in the chart starting at the fixed position in §2 when the disk and endpoint exclusions hold, also as $B$ moves on its true arc. These checks will be made in each application.

Here and below, whenever such a branch count is odd, its completed position
$$
                             \Psi(X,B)=B+C-A
$$
belongs at every limiting input to the limiting true set $E$ of the lower disk boundary. Indeed without the disk test the scalar count for the branch is even. One may freeze the radius of $Z$ to $t$ in the window and count crossings of its target angle. In the present setting the two endpoint lifts of $J$ agree in the limit since if they differed by a nonzero full turn, the path would limit to the entire circle, contrary to the angular square test. Hence this crossing parity is zero. Equivalently choose a cut outside the entire limiting arc and lift there. At angular edges the scalar signs are strict, so this argument uses no regularity of the true angular function. If the completed position missed $E$, it would miss the entire limiting disk boundary by the short-cap exclusion. All roots of the scalar test would then prescribe disk positions near this same completion with the same disk degree. This would multiply the even scalar count by a constant, contrary to oddness. One can implement this multiplication with a small regular scalar perturbation and the ordinary winding formula at its roots.

Whenever $X$ and $B$ vary independently on true arcs with nontrivial compact connected limits and (2) stays odd in such a chart, Chapter R therefore gives these alternatives.

* For $Z=C$ all ordinary positions $X=A$ are on a fixed line $\ell$, with $B,C$ reflections across it.
* For $Z=A$ all ordinary positions $X=C$ and all lower positions $B$ lie on a common line $\ell$.

In each case $\ell$ is uniquely determined by any nontrivial subcontinuum of the lower limit. We will also use uniqueness given a nontrivial part of the ordinary limit.

### V. A bounded discrepancy

Suppose $v$ is bounded, $t=\lim v\ge b>a$. Move $B$ on a small true arc starting at $Y_L$ until a small fixed displacement. For $X$ near $X_0$ on the true $V$ walls, all the exclusions of Part IV persist with a fixed margin. In particular these $X$ may also be taken slightly below $b$, since the disk stays away from the true $V$ walls there. Use Part IV §3 whenever $X$ makes a small fixed displacement as well, keeping (2) of that part odd.

#### 1. When $Z=C$

The reflection line $\ell$ from Part IV §3 contains $X_0$ and is determined by a nontrivial initial lower arc through $B_0\to L$. In particular $L$ is **not** on $\ell$ since its reflection has radius $t>|L|$. Move the ordinary $X=A$ a small fixed displacement down its own wall. This is possible by radial access from the lower end. The rank test puts this initial limit on $\ell$. Alternatively, move toward the tip and if necessary through it toward the nontrivial angular motion on $J$. The accessible lower path from $B_0$ runs through the core to $G_V$ in the initial loop and directly up $G_V$ in a subsequent loop. We claim that for each $\kappa$ with $\max(a,1)<\kappa<t$ it keeps the odd count all the way to radius $\kappa$ on $G_V$, for all $X$ sufficiently close to $X_0$ on the indicated motion.

Indeed in these bounded comparisons the true $P$ exit is impossible by disk separation from the true $X$ on the excursion and the genuine area bound. At $X\to X_0$ a zero $PA$ and the $J$ endpoints are impossible by $|B|\le\kappa+o(1)<t$. The only possible issue would be the small cap of $P$ at $L$. Here are details excluding it. In a first offending sequence with $X\to X_0$, stop the lower motion at its first cap event for these fixed $X$. Equivalently, for a limiting-event argument stop when the distance of the analytic completion at $X_0$ from $L$ first reaches an arbitrarily small fixed margin. The initial completed point is a fixed positive distance from $L$ since it lies on $\ell$. On every initial portion before such a stop with fixed positive clearance, the odd comparison is uniform in a small neighborhood of $X_0$. By the same local rank argument at every lower position, its nontrivial subcontinua satisfy the reflection law in $\ell$, determined by the fixed initial motion of $X$. Consequently the completion lies on $\ell$ throughout, whose distance to $L$ is positive. A first margin less than half that distance is impossible. This proves the continuation claim by compactness. In this reasoning the positive circular completion of $C$ at $X=X_0$ is unique and analytic for all $|B|\le\kappa+o(1)$, so the chosen stopping test is continuous along the whole path.

Now also move $X=A$ a small fixed displacement **downwards** on $G_V$. All local comparisons still apply, since $X$ stays near $X_0$ and hence is separated from the lower disk by compact cross-petal separation and the lower radial gap. Its limiting initial portion lies on the same line $\ell$, and so includes a nontrivial subportion of radii strictly below $t$. For $\kappa$ sufficiently close to $t$ this is also a portion of the lower path whose reflection in $\ell$ must lie on the circle of radius $t$. This is impossible. This excludes the first alternative of Part IV §3 in the bounded case.

#### 2. When $Z=A$

Here $X=C$. Follow $X$ along $E_H$ toward the actual tip and down the other arm through $J$. This motion has radii at least $t-o(1)$ and must eventually make a small fixed displacement because $J$ has nontrivial limiting angular length. If the tip escapes, stop instead at a sufficiently large fixed radius where (2) of Part IV is impossible by $|A-C|=|A-B|$ and boundedness of $A,B$. By the initial comparison the small limiting motion and the lower continuum lie on the line $\ell$.

Choose $\ell$ horizontal so
$$
             X_0=(x_0,k),\qquad B=(x_B,k),\qquad x_0>|x_B|,
$$
where the direction of $C-B$ is rightward. Consider the compact ray portion $X=(x,k)$ with $x\ge x_0$ and all relevant radii. A circular completion $A=X_0$ would require $x_0=(x+x_B)/2$ by the bisector equation, giving $P=A$, impossible by disk separation. Thus in a small neighborhood of the whole compact ray portion the **total** count of Part IV (2), with all of $J$ and no angular restriction, continues without boundary hits. Indeed any hit of an endpoint of $J$ in arbitrarily small tubes would limit to that excluded case. Keep the same lower arc throughout.

At each point of this ray portion restrict to a smaller true lower arc with nontrivial limiting continuum avoiding the finitely many values
$$
                         (x+x_B)/2\in\{x_0,t,-t\}.
$$
Close to this pair of input sets the candidate angular completions are transverse in disjoint windows away from $X_0$, or none exist. Completions with zero orientation cannot contribute by disk separation. Hence in this neighborhood the total count is the sum of individual positive branch counts, each locally constant on true paths. On a true subportion with odd total count and nontrivial compact connected limit here, one such branch remains odd after subsequence extraction. The even scalar comparison and the rank lemma of Part IV §3 apply to that branch and again put the entire limiting subportion on the same line $\ell$.

A finite cover by these neighborhoods contains a tube of fixed positive radius about the compact ray portion. Follow $X$ up to a first small fixed displacement from the segment in this tube, if any. Any limiting position off the line along this path would be in one of the neighborhoods. Taking an actual subpath from near that position back toward the initial one to the first small fixed displacement inside the neighborhood yields a nontrivial connected limiting portion there. This contradicts the local conclusion. The radius bounds then rule out a first displacement from the segment, and the same argument puts the entire limiting motion on the line. This is impossible at the high cutoff or on reaching the nontrivial angular interval of $J$.

### VI. A discrepancy going to infinity

#### 1. Varying the lower input

Work in units of $v$ with $X_0=(1,0)$. The upper-petal labels are $F_V$ outward and $G_V$ inward. The single lower position $B_0$ tends to zero. In both settings of Part IV §1 it can move through true positions on $G_V$ and $F_U$ from the unit core outward, connected by the genuine gap between them. The path from $B_0$ to the core is bounded in physical units, or starts at the core. Each ray of motion is available for as long as the corresponding arm exists.

For any fixed $\kappa<1$ the odd degree of Part IV with $Z\in J$ and $X$ in a sufficiently small neighborhood of $X_0$ persists throughout these lower motions up to scaled radius $\kappa$. Indeed $|A|,|C|$ are near one and $|B|\le\kappa+o(1)$, so $|BC|$ and $|PA|$ have positive margins in scaled units, the latter by $P-A=B+C-2A$. The $P$ cap or $U$ base tends to zero, impossible by $|C|\le|B|+2|P|$. The $J$ endpoints give a small side. Genuine $P$ faces are excluded by collapse. All this continues to hold if $X$ moves on its own genuine wall slightly below the upper cut. We impose no true parameter order.

Use Part IV §3 locally. For every nontrivial connected limit of a lower motion within a small chart, and every connected limit of the motion of $X$ from its starting position to a small fixed displacement, the completed point belongs to the scaled limiting true $U$ walls. Indeed the arc $J$ has endpoint lifts agreeing in the limit, so the unweighted angular count is even and the disk multiplier would be constant if this completion missed the true boundary. At these roots its limiting position is nonzero. This applies also when a disk varies with the sequence. The rank lemma therefore holds for these two input continua.

First use one small nontrivial lower arc on $G_V$. The limit of the initial motion of $X$ **toward lower radii** is on a line $\ell$ through $X_0$. This motion can be made even when the join levels divided by $v$ tend to one. Since the intersection of a line with the unit circle is finite, no nontrivial angular excursion is possible in the portion followed. The path must consequently reach positions of radii strictly below one along the line. For detail, follow to a first small fixed displacement inside a ball where the line meets the unit circle only at $X_0$, decreasing the ball if necessary once the line is determined. Its limit is connected, lies on the line, and has other positions of radius at most one. The same line holds in every smaller such comparison, by the initial rank conclusion and by using nontrivial limiting portions common to the motions. In particular we may use a small interval of regular radii immediately below one on this portion, in the sense of taking all regular radii there.

If $Z=C$, then $X=A$ lies on $G_V$ itself. Every smaller chart of lower inputs on this same wall at a fixed positive radial gap below one forces that lower subcontinuum to lie on a circle reflected across $\ell$, since the nontrivial initial motion of $X$ still uses this line. But a nontrivial portion of this lower wall already lies on $\ell$. This is impossible.

Thus $Z=A$ and $X=C$ is on $F_V$. Now every accessible limiting lower portion of $G_V$ and $F_U$ at scaled radii strictly between zero and one lies on $\ell$. Indeed use any fixed smaller radial gap, the continuation in $B$ just proved and the same nontrivial initial interval of $X$ on $\ell$. Local true subarcs with nontrivial connected limit can be taken about any lower position by following to a first small displacement. These fixed-interval conclusions include all singular fibers there. The line must pass through zero since the radii on $G_V$ reach arbitrarily close to zero. Thus $\ell$ is horizontal. By Part I the limits of $G_V$ agree with the positions of $F_V$ at regular levels. Hence $G_V$ is on the positive ray below one. The accessible $F_U$ has one fixed choice of ray on its entire range below one. The $U$ arms reach at least one in the limit since already at $X=X_0$ the rank conclusion with any small nonzero lower continuum forces $P$ on them at radius one by the reflection in $\ell$.

#### 2. The angular intervals at the high discrepancy

For $X=C=X_0$ and lower positions $B=(q,0)$ with $0<q<1$ the preceding rank and oddness statements give
$$
            A=e^{i\alpha},\qquad P=e^{-i\alpha},\qquad
                       \cos\alpha=(1+q)/2 .                   \tag{2}
$$
Here $A$ belongs to the limiting angular interval of $J$ and $P$ to the limiting true $U$ walls, both at radius one in the new units. Thus $J$ includes $[0,\pi/3]$ in its limiting lift and $U$ includes $[-\pi/3,0]$ in physical angle by closedness.

We need that the full limiting $G_V$ interval at one contains **no negative angles** in the lift through zero. Indeed its incoming direction is zero. A genuine angular interval crossing both sides of that incoming angle is impossible by the three-outer-contact test of the preliminary angular tests. For example a true limiting position just below that radius and near the incoming angle supplies the fourth point, with three outer angles in the interval. Equivalently use the endpoint property in the preliminaries. We also need that $V$ continues strictly above this scaled level. Otherwise follow $X=C$ from the matched position through the true tip to $J$, until a small fixed displacement. The initial rank comparison of §1 with a small fixed lower arc puts its connected limit on $\ell$, impossible in a vanishing shell.

First suppose the lower $F_U$ ray is negative. For $B=(-q,0)$ with $q\uparrow1$, (2) with $-q$ in place of $q$ gives an interval of angles up to $\pi/2$ in $J$. In fact $J$ reaches strictly farther. Take $C=(x,0)$ on the limiting initial lower portion of the ordinary motion with $x<1$ close to one. For $B$ moving along the negative ray up to any fixed $q<1$ the odd degree continues at these $C$, all the way to $q>x$. To make this precise, start at the chosen $C$ with the original $B_0$, then move $B$ along the true $F_U$ from its base to radius $q$ together with its genuine connection to $B_0$. The limiting paths have $B$ between $0$ and $(-q,0)$. The $J$ endpoints cannot occur since $|X_0-B|\ge1>|X_0-C|$. A cap with $P=0$ is impossible by $|B+C|<1$, and $|B-C|$ is bounded below while the bisector completion has $A$ strictly above the line. All these tests have strict margins for fixed $x,q$. Now $\cos\alpha=(x-q)/2<0$, as claimed.

The full $U$ interval on $F_U$ contains the negative ray. Its companion wall has the same incoming ray by Part I, so their limiting angular union is connected. By (2) with both signs it contains all the angles $[-\pi/2,0]$ as well. The $U$ upper fiber in the negative-ray case must start on the negative ray and approach the nontrivial arc of (2) on at least one wall. In particular on that wall it has an angular interval issuing from $\pi$. If this is the accessible $F_U$, take the fixed $X_0$ and move $B$ through the first small displacement of this interval. Throughout $|B+C|<1$ on this last portion, the $J$ ends are excluded, and the positive completion is transverse in angle with a fixed margin. A nontrivial angular continuum of $B$ contradicts the rank lemma. If the excursion is only on $G_U$ and goes on the positive side from $\pi$ toward $0$ (i.e. along the semicircle through $\pi/2$), then in the actual upper shell it would have to **decrease** from $\pi$, while $F_U$ remains there. The equal-level order $f_U<g_U<f_U+2\pi$ with incoming difference zero rules this out. Consequently $U$ includes the arc from $\pi$ to $2\pi$ in increasing angle, and its union with $J$ contradicts the square test.

It remains that the $F_U$ ray is positive. On a small fixed interval just below one where the initial $F_V$ motion is on the positive ray, the actual lifted angles of $F_U$ are strictly **below** those of $F_V$, with both near zero. To see this, take any regular level in the interval. Both petal widths there tend to zero in real lifts by Part I. If $F_U$ were above $F_V$, the order would place both $U$ walls above $G_V$ in the chart near zero. Continue the order to the true ends at which $U$ approaches $-\pi/3$ by (2). Such levels are common since $V$ continues beyond one. The $U$ wall cannot use the representative $5\pi/3$ by the shell bound from its incoming ray. Hence $G_V$ would have a negative limiting angle, already excluded. The order extends over the stated interval because the two true lower walls cannot cross there and both limiting lower portions are on the ray.

#### 3. A tilted extremum on the ordinary ray

Choose $x$ in a small open interval of the initial lower $F_V$ ray with $0<x<1$ uniformly close to one. Write angular lifts on the two lower walls near this interval as real numbers near zero. Choose a small $\sigma>0$ within the interval and a sufficiently small fixed $m>0$. On $[x-\sigma,x]$ choose a maximizing position $C$ of
$$
                          f_V(t)+m t .
$$
Its radius $c$ tends to $x$ by uniform convergence of the angles to zero. The original odd degree at $B_0$ holds here by the initial motion of $X=C$. Move $B$ from $B_0$ down to the core and then up the true $F_U$ to radius $c$, possibly stopping earlier. Until $x-\sigma$ all limiting positions of $B$ are on the positive ray strictly to the left of $C$. For $s=|B|\in[x-\sigma,c]$ we have
$$
                  f_U(s)-f_V(c)<m(c-s).
$$
Thus the direction of $C-B$ in the frame toward $C$ cannot go below $-2m$. Its radial component is at least $c-s$ and the downward component is at most $s m(c-s)$. At the equal-radius end the direction tends to $+\pi/2$ because the two angles are distinct and $f_U(c)<f_V(c)$.

Fix any sufficiently small positive angle $\omega$. Stop at first attainment of this direction in the frame toward $C$. The limiting $B$ there is $(x,0)$, since all available lower positions before the equal-radius end tend to points of the same ray. The direction of $C-B$ in the limit is $\omega$. We verify that the degree stays odd throughout.

Let $n=(C-B)/|C-B|$ and $m_0=(C+B)/2$. The equation for $A$ is the bisector equation
$$
                         n\cdot A=n\cdot m_0,
$$
and positivity selects the position on the left of $BC$. Away from limiting $B=C$ the direction is horizontal and the unique limiting circular target has cosine $(x+|B|)/2$. At a coalescence the direction angle $\gamma$ is in $[-2m,\omega]$, and the selected circular target has angle
$$
                         \gamma+\arccos(x\cos\gamma).
$$
For the whole chosen interval of $x$ with upper endpoint strictly below one, $m,\omega$ can be chosen small enough that these targets stay strictly above zero. They are transverse since $|m_0|$ stays below one with a margin. The midpoint condition gives $P=2m_0-A$. Thus $|P-A|$ is bounded below uniformly in scaled units. The point $P$ also stays away from zero by the positive vertical component of $A$. Consequently no $J$ end, lower cap or zero orientation is encountered. Even when $B,C$ approach each other, every true $P$ face would give genuine area bounded below in physical units since the other diagonal is bounded below in scaled units, and the genuine $B,C$ on different petals have physical distance at least a fixed multiple of $1/v$ by (S). These arguments may use the normalized scalar equation above, with $B\ne C$ at every actual parameter.

At the final direction, the closed arc test of §1 forces the completed $P$ into the limiting true $U$ set. Indeed the limiting angular target is unique and transverse and misses the ends. Thus for **every** $x$ in the chosen interval and all small fixed $\omega>0$ the same limiting true set contains
$$
         (2x,0)-e^{i(\omega+\arccos(x\cos\omega))}.
$$
The angle increases strictly with $\omega$, and its cosine is positive for these choices. This map has rank two, which is impossible in a finite union of radial graphs with singleton fibers at regular levels. This finishes the proof of the divergent discrepancy exclusion.

### VII. Conclusion

For the initial comparison of Parts II–III, if there were no member of $\mathcal O$ above $R$ the first alternative of Part IV would apply, contradicted by Parts V–VI. Take a component containing such a new member. For each bounded component use Part III again. It forces a strictly higher open component by the same argument.

An unbounded component $(a,\infty)$ is impossible. Use the two distance scans on $V$ from a fixed protected band strictly inside that component. The inward scan has close candidates at $a$ and the outward scan has the actual tip. By compact separation within the component the inward cut tends to $a$, the outward radius escapes, and Part I §3 applies.

Thus there would be infinitely many successive disjoint bounded components. If their endpoints stay bounded they tend to a common level from below. By the unique incoming limit of either wall the two selected tips then have distances tending to zero, contrary to Part III §5. If the endpoints are unbounded, Part III §6 gives the second alternative of Part IV, again impossible. This proves the theorem.

<a id="C"></a>

## C. Late separation and a choice of the lower cut

Use the Roman-numbered parts and notation of Chapter B. We extend its result to
$$
                         1\le r<R\le\infty,\qquad r<\infty,
$$
assuming (S) from *some* fixed level $e<R$, possibly above $r$. We can take $e>r$. This includes the case $s<R$ of the shorter actual tip below the higher first contact. It includes also the case when both exterior gaps have a positive opening at some regular level below $R$, independently on the two gaps. As before (S) for these last cases follows by the exterior-gap results of Chapter B.

### 1. Where separation is used in the disk argument

The following extension of B.III applies to either of its loops, with lower and upper limiting cut levels $a<b<\infty$. Assume (S) above a level $e<b$, and put
$$
                     \max(a,e)<e'<b .
$$
Suppose the given two-cut loop satisfies the initial parity (1) of Part III, the same position rules near $b$ and the same mixed separation of the retained connections. The lower disk has its Chapter B description above $a+o(1)$, with the genuine other petal sector occurring exactly once there. Then the conclusion $Q=1$ of Part III still holds.

Indeed the lower disk is separated from the higher excursion on compact annuli exactly as there, since that excursion begins at radii tending to $b$. The winding at retained $G$ positions off the lower join is zero for the same reason. In §3 of Part III replace the conclusion $|P|\le a+o(1)$ for genuine lower hits by $|P|\le\max(a,e)+o(1)$. A coalescence of $A,P$ above both levels with a fixed margin contradicts (S). The exclusion of short $CB$ there is unchanged. Make the same replacement for $W$ in §4. In the final genuine comparison of that section use the restriction $|P|\le e'$ instead of the halfway level. A short $CB$ is still impossible because $2b>e'+b$. This gives all the same boundary terms and hence the asserted odd count.

For such a first loop one need not prove a uniform lower bound for the separation of its two tips. Parts IV–VI in the absence of a later open interval use (S) only at heights at least $b$ or slightly below, and at heights tending to infinity. In particular the motion of the genuine lower point $B$ may take place below $e$ since all genuine disk exits are tested against the higher position $A$. Once there is a higher open interval, *all subsequent* components used in Chapter B lie entirely above $e$, so all the proofs of Part III §§5–6 and Part VII apply without change. The lower path used in Part V can start at level one or directly on a monotone $V$ wall. In the latter case its access to every height below $b$ and above $a$ is direct.

### 2. Physical separation within the higher petal

By (S) and B.II §1 no opposite-lift approach on $V$ is possible from just above $e$ onward, including after its first real contact. In fact there is no *physical* contact within $V$ at any finite radius below $R$.

Suppose otherwise. The open set of levels of disjoint physical fibers contains all levels between $e$ and $R$. Use the component containing that interval, say $(a,R)$ with $a$ finite, $a\ge1$ and physical coalescence at $a$ by the earlier contact. Make the two scans of B.III §1 on $V$ from an interior protected level above $e$. If $R=\infty$, B.I §3 excludes the escaping upper cut as there. Otherwise we are in the subsequent-loop calculation of Part III with $b=R$. A meeting in the $2\pi$ lift at the *lower* end causes no difficulty. The scanned lower cap is short, the retained loop is positive about an intermediate point of the $V$ sector by the upper lift and the lower radial bound, and the lower parameter disk is filled by radial contraction after replacing the $U$ excursion by its unit base. The lower lift is not used in §1 above. The higher lift is the real one by assumption. Consequently §1 and the subsequent iteration rule out this component, a contradiction.

Thus below $R$ the full lifted $F_V$ interval is strictly below the full $G_V$ interval, which is strictly below the $2\pi$ translate of the former at every fixed finite level. In particular these disjointness statements hold at $r$.

### 3. The choice near $r>1$

Use the same scan on $V$ near $R$ as in B.II. The two retained $V$ walls are separated by at least $h$, uniquely attaining equality at the two far joins. At heights below $r$ the full connections through the two unit gaps are separated from one another on compact sets as in Chapter B. At radius $r$ there are two additional possible interferences with the lower cut, namely a physical contact $F_U,F_V$ or a physical contact $G_U,G_V$. Here $F_i,G_i$ denote full fibers.

If neither occurs, use the usual first-distance outward cut on $U$. All mixed separation and lower prescribed-vertex arguments at this cut are valid as in B.II. Indeed every limiting point common to the two $U$ walls lies off both $V$ fibers, and an opposite-lift approach within $U$ is impossible since the two intervening $V$ intervals are separated. The only other cross-connection pairs at this height are the two just excluded and the pair within $V$.

If a contact of one of the additional types occurs, reflect and interchange wall names if necessary so that $F_U,F_V$ have a common position at $r$. We will use a different lower cap. The old $G_U$ wall is *entirely omitted* from the loop, though it remains genuine in the exterior comparisons. Retain
$$
 F_V\ \text{from the new lower cap up to the higher cap},
 \qquad
 G_V\ \text{down, second unit gap, } F_U\ \text{up to the lower cap}.
$$
The new cap goes from $F_U$ to $F_V$. To choose it, scan outward on $F_U$ from below $r$ until its distance to the entire available $F_V$ first reaches $h$. Take the nearest position on $F_V$. Both radii tend to $r$ by the common limiting position and separation below. At this contact the angular difference in the lifts $f_U,f_V$ tends to **zero**, since equal-level order and separation within $V$ exclude every other multiple. In particular $\min F_U\ge\min G_V-2\pi>\max F_V-2\pi$ in the limiting angular intervals. Therefore the straight cap has the same argument increment as the omitted excursion.

Every retained opposite pair is now at distance at least $h$, with equality only at the two selected pairs. This includes the entire $F_V$ wall *below* its new cap in comparison with $F_U$ up to its cap. Other comparisons there with the return connection use the separation within $V$ and compact separation at the core. One may use generic strict polygonal approximations before scanning and generic $h$ so that the nearest pair involving the lower cap is unique also on this full scanned set. Explicitly, for two fixed disjoint polygonal arcs the distances from a moving point of the first to the edges or vertices of the second are piecewise square roots of quadratics. Ties with distinct nearest positions are finite after excluding coincidences of these polynomials on edge intervals by arbitrarily small generic perturbations. Collinear overlapping supporting lines and edges lying on angle bisectors are among the avoidable cases. Thus only finitely many positive first-contact distances need be excluded at a fixed index. The same argument works with the retained unit arcs in §5 below, by polygonal approximation or by using the corresponding analytic distances along the circle. All approximations are taken arbitrarily small at each index as in CS.

Both loops are positive by their caps and the argument increments, and the diagonal assignments of B.II §2 apply. The lower cap endpoints are denoted by $X_L,Y_L$ according to the convention there, permitting reflection and reversal for the odd contribution. The upper genuine transfer takes place away from these changes. We check the two possible lower prescribed vertices for the new cap next.

### 4. The lower degree for the changed cap

Write $u$ for the join radius on $F_U$, $v$ for that on $F_V$.

* If the prescribed point is on $F_U$, the three ordered contacts lie on $F_V$ from $v$ up. This is the near-tip count of CS Part I §§3–6, with lower angular wall $F_U$ and upper $F_V$. If $u\le v$ the squared-radius inequality already excludes it. Otherwise the only required motion on $F_U$ from the prescribed end is over $[v,u]$, and the full distance comparison there with $F_V$ holds by the choice of cut. The angular order in that calculation is exactly $f_U<f_V$, and the short-shell estimates use just these two walls. The fact that the rest of $F_U$ is retained below the proposed end does not affect the proof. Thus the count is even.
* If the prescribed point is on $F_V$, move it down that genuine wall to radius one. Write $Q$ for it. The three contacts are on the other connection from $G_V$ to $F_U$. The mixed distance is at least $h$ by the full separation above, including on the part of $F_V$ used for the motion. The extreme short pair and radius inequality of B.II §2 apply. The final face and the remote end on $G_V$ are excluded. At the nearer end on $F_U$ the three contacts are on its one terminal portion since the extreme pair is short, the side tends to zero by the radius inequality there, and the common limiting position of $F_U,F_V$ misses the full $G_V$ fiber. The genuine comparisons of CS Part II §§1–4 therefore apply on those terminal portions, using distances on $F_U$ up to $u$ and on $F_V$ up to $v$. These are precisely the two scanned pieces, with the required uniqueness and with the angular order reflected if necessary. The components attached to the terminal face stay there by the short sweep in that proof. The count is again even.

This gives $g_L=0$ in both cases.

### 5. The case $r=1$

Take two true approaching positions at the first real contact of $U$. Define two preliminary paths up to these positions,
$$
 \begin{aligned}
 P_1 &: G_V(1)\ \text{along the second unit gap to }F_U(1),
                              \ \text{then up }F_U,\\
 P_2 &: F_V(1)\ \text{back along the first gap to }G_U(1),
                              \ \text{then up }G_U .
 \end{aligned}
$$
Both have radii $1+o(1)$ uniformly, and their ends coalesce in the prescribed lift. They are traversed toward one another for the cut selection. Each is angularly ordered relative to the opposite $V$ wall by the genuine core order. All arguments on the unit arcs concern approximate labelled positions as well, with vanishing errors as small as desired at each index.

First suppose neither preliminary path has a limiting position on the opposite $V$ fiber at one. Select initial portions of the two preliminary paths with minimum distance $h$ by first arrival in their parameter rectangles and least sum, as in CS. The $V$ walls descend to the starts of these retained portions, and the straight cap completes the loop. The limiting joins have the same lift, as the full $V$ interval gap rules out the opposite wrap. Both end radii differ from one by $o(1)$ even at each fixed small $h$. On taking the diagonal sequence slowly enough, the difference from one is $o(h^2)$. The radial profiles of the two connections have just one minimum, allowing a flat unit interval. For either prescribed endpoint the squared-radius inequality rules out $g_L$ since the side is at least $h$.

Otherwise, after reflection and interchange, $P_1$ has a limiting position on the $F_V$ fiber at one. Use the altered cut of §3, scanning $P_1$ from its start toward its end against the full $F_V$ wall, which is separated at the start by §2. Omit the whole of $P_2$ and retain only $F_V$ upward from the chosen end, with the other connection through $G_V$ and the retained prefix of $P_1$. All separation and lift checks remain valid. In particular the unit arc of $P_1$ is in the scan. Its angular values in the chart from $G_V(1)-2\pi$ to $F_V(1)$ cannot be one full turn below the opposite $F_V$ positions, by §2. Equality only at the two selected pairs and the closest-pair local projection convention can be imposed as in §3. A junction at the initial level of $F_V$ poses no issue, since only its retained forward direction is needed.

Write $u$ for the end radius on $P_1$ and $v$ for the one on $F_V$. We have $u=1+o(h^2)$ along a sufficiently slow choice. Prescribing the first of these positions again gives zero immediately. Consider the second prescription $Q$ on $F_V$, with the three free contacts on the other connection. These have extreme diagonal length at most $2M/h$ and
$$
     |Q|^2-\min(|D|^2,|E|^2)\ge 2l^2-|DE|^2,
             \qquad l\ge h ,
$$
where $D,E$ are the two extremes, by the same radial profile. Thus if the count is nonempty we can assume $v^2\ge1+h^2$. All its contacts approach the common position of the chosen joins as $h\downarrow0$, since $v\le1+h+o(h^2)$ and the side tends to zero. They avoid the $G_V$ portion entirely by §2. They therefore belong to $P_1$.

Here the near-unit version of the winding comparison in CS Part II §2 is short. Use the notation there with $S,T$ in order on $P_1$ and $Z=Q$. Reflect the whole picture if needed so that $S,Z,T,N$ is the positive order. Take
$$
 |S-Z|=|T-Z|=l\le1/10,\qquad
        \det(Z-S,T-Z)>0,\qquad N=S+T-Z .
$$
Use as $H$ the winding modulo two about $N$ of the subarc from $S$ to $T$ closed by the chord. Its changes are exactly the desired genuine roots, by the same winding or degree argument as there. At $H=1$ or a true root one has
$$
                            |N|=1+o(h^2).
$$
The upper bound follows from the disk bound on $P_1$. For the lower bound, $|Z|>|N|$ gives $\det(S,T)>0$ by the quadrilateral formulas. Thus zero and $N$ are on the same side of the chord. The subarc and chord have winding zero at the origin by the shell bound (use $l\le1/10$ to compare the chord and subarc increments). If $|N|$ were below the least radius of $P_1$ it would connect to zero without meeting either, impossible. This proves the lower bound, including under negligible perturbations.

The side cutoff does not contribute. Indeed
$$
            2(S-Z)\cdot(T-Z)
              = |N|^2-|S|^2-|T|^2+|Z|^2=O(h) .
$$
If $l/\sqrt h$ tends to infinity, the radial component of each vector in axes toward $Z$ has absolute value less than $0.1l$, since $l\le1/10$ and their squared radial differences are $O(h)$. Their dot product then has absolute value at least $l^2/2$, impossible. Thus $l=O(\sqrt h)$. There is no endpoint at the start $G_V(1)$ by its separation from the $F_V$ fiber, none at the cut end by uniqueness of the nearest pair, no antipodality about $Z$ by convexity since $|Z|$ exceeds the maximum radius of $P_1$, and near $S=T$ the winding vanishes by uniform continuity at each index and $l\ge h$. Hence the genuine count is even, proving $g_L=0$ also here.

### 6. Completion

For all these cuts the upper genuine transfer in B.II §3 applies unchanged. In a fixed neighborhood of the upper level there are only the two retained $V$ walls, and the same parameter order and squared-radius checks apply from the lower end. In particular we get the adjacent parity (2) of that part.

For finite $R$ use §1 with $a=r,b=R$. For the lower disk of the changed cap, attach the $U$ sector above its cut level on $F_U$ (above one if the cut is on the unit gap). Fill the remaining loop by radial contraction. It uses the cap, the relevant unit arcs, any remaining lower portions of $G_U$ and $F_V$ and the base of the attached sector. All of these have radius at most $r+o(1)$. The same construction works if both lower cuts of §5 are on the preliminary paths, using the larger $U$ cut level or one for the sector base. The accessible lower arc in B.V is either the usual connection from $Y_L$ through the core to the inward higher wall, or directly that higher wall. This supplies all hypotheses used in §1 and proves the contradiction.

For $R=\infty$ use B.II §4. In the added comparisons of B.I §1 the low path can still be extended along the two sides of the omitted true excursion up to the small scaled radius $\kappa$. With the changed cap this first follows any retained-in-the-excursion lower $F_V$ portion down to its unit gap and then up $G_U$. The opposite side follows $F_U$, including a unit piece if needed. All these added positions are genuine, so they contribute nothing. If the true $U$ tip comes before the extension level, the entire low path instead deforms to the genuine excursion in the disk of scaled radius $\kappa$. The same forbidden protected band follows. This concludes the late-separation result.

### 7. Infinite higher first radius needs no separation assumption

In fact the result for $r<\infty=R$ is unconditional. If $s<\infty$ take $e>s$ above. When both true tips escape and both exterior gaps open at some regular finite levels, §6 likewise applies. Otherwise, after reflection, we have
$$
                     g_U(t)=f_V(t)
$$
at every common regular finite level in limiting lifts. Here the equality is in the real lifts by the initial exterior-gap obstruction of Chapter A §1. We reduce to Chapter E with $V$ as its main petal.

There is a fixed sufficiently large level beyond which $V$ has no physical contact at any finite radius. Indeed an unbounded sequence of finite opposite-lift contacts contradicts B.I by a diagonal choice, while finite real contacts were excluded by hypothesis. Make a first-distance cut on $V$ starting above that level. It escapes, and the conclusions of §§1–2 of Chapter E hold on the retained $V$ walls.

Choose $T_j\to\infty$ slowly, with the $U$ tip and the $V$ cut above $20T_j$, so that on the scale $T_j$ the two walls $G_U,F_V$ agree in limiting position on every regular interior scaled radius. For example at stage $n$ take $T_j=n$ and for each of the first $n$ of a countable dense list of positive scaled radii select a regular original radius giving that scaled radius within $1/n$. Require the two angular positions there to differ by less than $1/n$ before advancing the stage. All these are fixed finite choices at that stage. In every subsequential scaled limit closedness and the regular singleton property imply the required agreement. By B.I both $U$ walls therefore tend to the rightward ray of $V$ on regular levels.

In fact convergence on the left band $[0.2,0.8]$ of the comparison is uniform, including exceptional levels. Use (2) of Chapter E with $L=G_V,K=F_V$. The movement of $P$ through the unit arc up $G_U$ is valid to radius $0.8$ irrespective of its direction. Indeed in the limiting formula there
$$
                P_x+|P-B|\ge B_x\ge0.95,\qquad |P_y|\le0.8,
$$
and $|P-B|\ge0.15$ on this portion. The upper positions stay in the horizontal chart on a fixed compact annulus. The genuine exclusions use only the terminally retained $V$ pair for the short diagonal. It follows that the positive part of the ordinate of $G_U$ tends to zero uniformly on this band, since a contrary limit forces all $Z$ strictly above the horizontal axis. The reflected comparison gives the same bound for the negative part on $F_U$. At one regular level both angles tend to zero in a common local chart. The inequalities just obtained and $f_U<g_U$ keep both angles uniformly near zero throughout the band. Indeed at a first departure by any sufficiently small fixed angle the larger angle would be positive or the smaller negative by that margin.

The entire marker and descent argument of §3 of Chapter E now applies. Its use of the other petal on the left requires only the genuine paths and their strict radial angular order. Every length lower bound in the genuine exclusions and the final strict decrease uses the retained main petal $V$. This gives the same contradiction.

<a id="D"></a>

## D. A ray before a first cut escaping to infinity

### Result

Use Chapter B.I and the preliminary limiting conventions. Work on just one petal in a collapsing sequence and suppose that on any compact subannulus of the normalized interval $0<t<1$ the two genuine retained walls $F_j,G_j$ have **no rhombus with two adjacent vertices on each**. Assume the retained portions cover this interval and the normalization divides by a sequence tending to infinity. For example take the first outward separation cut at distance $h_j$ from a fixed regular level, where $M_j=o(h_j^2)$ and the cut escapes to infinity. Both diagonals of the forbidden rhombus cross between the two walls, proving the hypothesis. We use below the absence of such rhombi on each whole compact subannulus for all sufficiently late indices.

**Claim.** On compact subannuli of $0<t<1$ both genuine walls converge to a common ray, after rotation and passage to subsequences. This includes *all* singular angular fibers. If there is a genuine end on each wall at radius tending to one, with the two ends approaching each other, and the no-mixed-rhombus hypothesis continues up to these ends, their common position is on the same ray. This last assertion allows one-sided angular excursions on that terminal shell.

In addition to Chapter B.I we use the consequence of
[the two-traversal comparison](../compact/limits.md#comparison),
Part 1, Consequences. Two disjoint paths approaching the same
nonstraight Jordan arc have a mixed rhombus with adjacent pairs
on the two paths.

### 1. The common graph and the local degrees

On every regular level the two limiting positions agree by B.I. On any other interior level the common part of the two limiting angular intervals is a singleton. Indeed they contain the common incoming angle by closure. Overlap in a nontrivial angular interval would give two disjoint traversals tending to a fixed short arc of that circle, by trimming between two interior angles. The two-traversal comparison forces the circular arc to be straight. Use the shell chart from the angular test, which is possible since the intervals meet and their connected union has length at most $3\pi/2$.

The unique common point $Y(t)=t e^{i\alpha(t)}$ is therefore continuous by closedness of the limiting graphs. Its angle can be lifted continuously. Each $F$ fiber consists of $Y(t)$ and possibly an angular excursion in the negative direction, each $G$ fiber of $Y(t)$ and possibly an excursion in the positive direction. To see the directions, take true visits to a supposed positive $F$ excursion and compare with the simultaneous $G$ positions, using the common lifts from the regular levels and the strict order. This would force overlap. The argument for $G$ is identical. The set of exceptional levels is countable.

Fix a regular interior radius $q$. Choose a closed interval $I$ about $q$ in the interior and a smaller closed neighborhood $J$ of $q$ inside $I$, shrinking as needed. For true contacts $B\in F_j$, $P\in G_j$ at levels in $J$ put
$$
 v=P-B,\qquad S(A)=|A-B|^2-|v|^2,\qquad Z(A)=P+A-B .
$$
The variable $A$ runs along $F_j$ over $I$. At $S=0$ these positions and $Z$ are close to $Y(q)$, as close as desired by first fixing $I$ and then shrinking $J$, for late indices. In particular the radii of $A,Z$ are interior to $I$. Compare $Z$ with $G_j$ by the sign
$$
                       \arg Z-g_j(|Z|) .                        \tag{1}
$$
Use the chart at the common position, taking $I$ sufficiently small. A tie is impossible. It would give a rhombus $A,B,P,Z$ with adjacent pairs on the two walls, and neither opposite coincidence is possible by disjointness.

Define $d_-$ and $d_+$ modulo two by counting $S=0$ where (1) is positive, respectively before and after the label of $B$ in increasing radial order. There is no root at $B$, and the endpoint exclusions and absence of ties make these two degrees constant as $B,P$ run over this product, for each late index. The same construction is available after exchanging the walls and reflecting. In this argument each degree is the ordinary degree on an open set selected by strict inequalities around the zeros. Equivalently perturb the scalar test slightly at a fixed index after checking the strict exclusions.

### 2. The sum is odd

We prove
$$
                              d_-+d_+=1 .                       \tag{2}
$$
For fixed $B,P$ the left side is also the mod-two degree of the two equations
$$
                  C-A-P+B=0,\qquad |A-B|<|P-B|,              \tag{3}
$$
in $A\in F_j,C\in G_j$ on $I$. Indeed the radial equality uniquely determines the parameter of $C$ and the other equation is (1) equal to zero. In the region $S<0$ its crossings modulo two are counted at the boundary $S=0$ where (1) is positive. This follows by the interval crossing rule, or by a small regular perturbation and compactness.

We will use shorter subintervals $[a,b]\subset I$ and the four equations
$$
 (1-u)\psi(B)+u\psi(A)=\lambda,\qquad
 (1-u)\psi(P)+u\psi(C)=\lambda,\qquad
 C-A-P+B=0,\qquad |A-B|<|P-B| ,                            \tag{4}
$$
for $0\le u\le 1/2$. Here $\psi$ is either a linear projection or the squared radius. The four parameters range over the two true walls on $[a,b]$. The limiting sets are allowed to have additional angular excursions. At true equalities the boundary of the strict inequality is excluded. Once the four parameter ends are excluded throughout, and the two scalar targets separate their respective ends, the degree is odd.

For clarity, at $u=1/2$ use the following symmetry. The exchange $(A,C)\leftrightarrow(B,P)$ preserves the equations up to signs and the inequality at the zeros. Its fixed points are the pairs of crossings of the target on the two walls, giving odd parity. After arbitrarily small smooth or polygonal perturbations at the fixed index these crossings are transverse, with the tangent directions of the two walls nonparallel at every such pair. Thus the fixed zeros are regular, by using midpoint and difference parameters. The remaining compact zero set contributes even parity by the free involution. Indeed on the complement of small neighborhoods of the transverse fixed zeros take an invariant compact isolating neighborhood for the remaining zeros, replacing $|P-B|$ in the inequality by $|(P-B+C-A)/2|$ without changing any tested zero. The exchange acts freely there. Cover the compact set by pairs of exchanged small patches, disjoint within each pair, and perturb the equations on each patch with the corresponding sign-adjusted perturbation on its mate. Sard transversality now gives paired regular zeros. The strict exclusions persist under small perturbation by compactness.

Two ways of choosing (4) suffice.

#### 2a. An interval of monotonicity

Suppose $\alpha$ is monotone on some nontrivial subinterval of the interior of $J$. Restrict to a compact subinterval with this property. Write $d(t)$ for the largest angular size of a single excursion at $t$, zero if there is none. Then
$$
                            \sum_t d(t)^2<\infty .                \tag{5}
$$
Here are details. For two nearby radii $x<y$ the overlap of their angular excursions has length at most $K(y-x)$ for a fixed $K$ on the chosen interval. Otherwise use the two-radius test. In coordinates about a central direction of the overlap, place one vertical chord on each circle, with common half-height $z$ such that
$$
                   2z=\sqrt{y^2-z^2}-\sqrt{x^2-z^2}.
$$
For $y-x$ sufficiently small there is a solution with $0<z<y-x$, giving all four contacts in the interiors of the angular intervals. The scalar equation has nonzero derivative near these values. The common angular direction, the common chord half-height and the two angular centers give the usual transverse test, as in the preliminary angular tests. Thus the overlap would give a genuine rhombus of positive normalized area. For excursions of the same sign and size at least $\delta$, the difference of the two common angles plus $K|y-x|$ is consequently at least $\delta$, enlarging $K$ for separated radii. Since $\alpha$ is monotone, the number of such levels is $O(1/\delta)$ for either sign. Dyadic grouping proves (5).

At almost every $t$ on this subinterval the whole limiting fiber at $s$ satisfies
$$
                |W-Y(t)|=o(\sqrt{|s-t|})\qquad(s\to t).       \tag{6}
$$
Indeed $\alpha$ has finite derivative almost everywhere. For every $\epsilon>0$ the intervals about exceptional $s$ of radius $d(s)^2/\epsilon^2$ have finite total length by (5), and almost every $t$ lies in only finitely many of them. Use a sequence $\epsilon\downarrow0$ and omit also the exceptional levels themselves.

Take regular $a<b$ arbitrarily close at which the estimate (6) holds with a sufficiently small fixed coefficient on one common fixed scale. For example among the full-measure choices of $t$, one of the countably many uniform scales for this fixed coefficient occurs on a set of positive measure. Take $\psi(W)=|W|^2$ and $\lambda=t^2$ for a regular $a<t<b$. At any limiting exit through $A$ or $C$, the equations give
$$
 \left||C|^2-|A|^2\right|
             =2(1-u)|v\cdot(A-B)|\le 2|v|^2 .
$$
The same bound for $P,B$ holds with $u$ replacing $1-u$. At either parameter end the other member of that pair is at distance $|v|$ from the unique regular end position, contrary to (6) with sufficiently small coefficient, unless $v=0$. In that case the closed inequality gives coincidence of all positions, contrary to the target. These exclusions apply for all late indices.

At $u=0$ the first two equations prescribe $B,P$ at the regular level $t$. Their positions approach one another, so all roots of (3) on $I$ lie in the interior of the shorter interval $[a,b]$. This gives (2).

#### 2b. No interval of monotonicity

If no such interval exists, take regular levels $a'<b$ arbitrarily near $q$ with $\alpha(a')=\alpha(b)$. Indeed every neighborhood contains a strict variation up and down or down and up, and a repeated angle may be chosen avoiding all the countably many angles at exceptional levels. Take $a$ fixed below $q$ in $I$, and use projection $x$ in the direction of $Y(b)$ with $\lambda=a'$ in (4).

At any limiting upper exit the other member of the displacement pair has the same projection, since $v_x=0$. Both members have radius at most $b$, and the exiting position is $(b,0)$, so $v=0$ and all points coincide there, impossible. Lower exits are excluded for $a',b$ sufficiently close to $q$. Indeed $x_B=x_P\ge 2a'-b$ in the limiting equations, so as the levels are chosen closer to $q$ both members converge to $Y(q)$ and the closed inequality forces $A,C$ there too. The target separates the ends in each wall.

At $u=0$, keep $x_P-x_B=0$ and replace $x_B=a'$ by $\max(|B|,|P|)=a'$ through linear interpolation. At upper exits the same argument gives coincidence at $(b,0)$ with both residuals positive. At lower exits at least one of $|B|,|P|$ must be at least $a'$, so by regularity at $q$ and equality of projections both $B,P$ are again arbitrarily close to $Y(q)$ and all four positions stay away from the lower end. Finally keep this maximum fixed and replace the difference of projections by $|P|-|B|$. In the limiting equations one member is at the regular position $(a',0)$ and the differences have the same strict sign if the other radius is smaller. Thus both radii equal $a'$ and no exits are possible. For these final label equations the parameter degree is one modulo two, since maximum and difference form a homeomorphism on a neighborhood of $(a',a')$. Equation (3) is again localized strictly inside $[a,b]$ since the true prescribed positions approach each other. This proves (2) also in this case.

### 3. Opposite contacts and regular neighborhoods

For two levels in $J$, prescribe $P=G_j(y)$ and a point $X=F_j(x)$. Assume $y$ is regular and $x$ stays away from $y$ in the limit. When $x<y$, the degree $d_-$ at $B=F_j(y)$ can be read on the segment of the $F_j$ parameter from $x$ to $y$. Indeed $|P-B|\to0$ excludes all earlier roots. On the triangle $x\le t_A\le t_B\le y$, count the boundary zeros of $S(A)$ selected by (1). Here the sign chart and exclusions apply also to $Z$ at these zeros by the same choice of $J$. No root lies on $t_A=t_B$. Therefore $d_-$ equals the selected degree on the other edge $A=X$, namely
$$
          |X-B|=|P-B|,\qquad \arg(X+P-B)>g_j(|X+P-B|) .     \tag{7}
$$
The unselected degree there is one because the squared difference has opposite signs at the two ends. The same assertions hold when $x>y$ with $d_+$ and reversed order. This is just the parity of the boundary of a scalar zero set on a triangle, and all corner and sign exclusions are strict at each late index. The statement applies to $j$-dependent $x$ with a limit distinct from $y$.

There is no negative excursion of $F$ at an interior level $r$ of $J$. Suppose otherwise. Rotate so $Y(r)=(r,0)$ and choose a small $\theta>0$ strictly inside the size of this excursion. Take a fixed regular $y>r$ tending toward $r$ and let $X$ be the first $F_j$ position of angle $-\theta$ from the $y$ end toward this excursion. Its radius tends to $r$ provided $y$ was sufficiently close, since excursions of fixed size are locally finite and the common graph is continuous. In taking limits one first holds $y$ fixed as $j\to\infty$, then lets $y\to r$.

At roots of (7) the limiting $B$ is on the radius-$r$ circle between angles $-\theta$ and $0$, using this first crossing and the full $F$ fiber. Thus $B$ and $X+P-B$ both tend to $r e^{-i\theta/2}$ by the bisector equation. This point is strictly on the negative side of the full $G$ fiber in the chart. It follows that $d_-=0$ for every sufficiently close fixed $y>r$ and every sufficiently late index. Choosing $y<r$ gives $d_+=0$, contradicting (2). Exchanging and reflecting proves the assertion for $G$ also. In particular every regular level has a neighborhood consisting entirely of regular levels.

On such a neighborhood the common angle is locally monotone. If not, there would be two arbitrarily close radii $x<y$ with the same angle and a strict excursion to one side of that angle on $(x,y)$. This follows by taking a component strictly above or below a horizontal level in a nonmonotone variation. Rotate this angle to zero and use (7) in both orders. In the limit the bisector has abscissa $(x+y)/2$, the contact $B$ has radius strictly between $x$ and $y$, and $X+P-B$ is its reflection across the horizontal axis. This has the same radius as $B$ and is strictly on the same prescribed side of $G$ for both orders, opposite to the excursion. The selected degrees in both orders are thus both zero or both one by compactness and the unselected counts. This contradicts (2).

Consequently on the open set of regular levels the graph is locally rectifiable, by monotonicity of radius and local monotonicity of angle. On every component it is a straight interval by the two-traversal comparison, since on compact subintervals both genuine walls converge in Hausdorff distance to that same arc. The no-mixed-rhombus hypothesis is exactly what that result requires.

### 4. Passing an isolated exceptional level

The remaining exceptional set is relatively closed and countable in $(0,1)$. If nonempty it has an isolated point $r$. Indeed a nonempty perfect part with no isolated point would give uncountably many points by nested disjoint intervals. Take $r$ isolated. Divide locally by $r$ and rotate, so $Y(r)=1$ in complex coordinates. The graph on the two neighboring open intervals runs along two fixed lines through $1$, possibly the same line. After reflecting and exchanging assume there is a negative $F$ excursion.

Use a fixed compact interval $I$ about this exceptional level with no others. The limiting angular intervals at radius one still lie in a single chart omitting a ray. Shrink $I$ so this remains true for the true arms, with a positive margin. The tests $d_\pm$ on $I$ are well defined and constant as $B,P$ follow any continuous parameter paths whose **positions** remain sufficiently close to $1$. This only needs the local exclusions at $S=0$, since $|P-B|$ is then small and $A,Z$ stay close to $1$. On either side at a fixed regular level sufficiently close to one they agree with the local degrees from §1 by localization at that regular position. Hence their sum is odd on both sides. The test (7) with $X$ at a sufficiently small negative excursion angle and $y$ approaching from either side gives
$$
                   d_+=0\ \text{on the left},\qquad
                   d_-=0\ \text{on the right}.                \tag{8}
$$
In that test although the arc $F_j$ over all of $I$ can go far from $1$, the first crossing portions from $y$ stay as close to $1$ as needed. This follows by taking limits at radius one, since between the first crossing and $y$ the angles are above the crossing angle and the limiting $F$ excursion only goes downward. Thus all comparisons on the triangle are still local.

We will transport **both** degrees unchanged from left to right. We first give the geometric noncoincidence needed to jump between visits to the same angular position. Choose small angles strictly inside the nontrivial excursion intervals and put
$$
                  X=e^{-i\theta},\qquad Y=e^{i\phi},
$$
using $\phi=0$ if $G$ has no excursion. They can be chosen so that for $B=X,P=Y$ there is no solution
$$
           C-A=P-B,\qquad |A-B|=|P-B|                         \tag{9}
$$
with $A$ on the limiting $F$ trace over $I$, $C$ on the limiting $G$ trace there. Only the two straight lines and the arcs on the unit circle can occur.

* If $P=1$ and $C$ is on a line through $1$, then $C=1+l d$ and $A=B+l d$, where $l=|1-B|$ and $d$ is one of finitely many unit directions. The condition that $A$ lie on a fixed line through $1$ is that $(B-1)/l+d$ be parallel to it, including zero, which fails for generic $\theta$ since $(B-1)/l$ moves around a circle. For $A$ on the unit circle the equation $2 B\cdot d+l=0$ also fails generically, since $l=2\sin(\theta/2)$ and the first term is a linear combination of $\cos\theta,\sin\theta$. This proves the claim in the absence of a $G$ excursion. It also handles all choices of lines in this calculation in the next case.
* If both angles are variable and $A,C$ are on lines, parallel lines through $1$ require $P-B$ parallel to that line, which fails generically. For two distinct nonparallel lines the two positions are determined affinely by $P-B$. The squared length test is real analytic in $\theta,\phi$ and is not identical, by setting $\phi=0$ in the preceding calculation.
* If $A$ is on the circle, the length test forces $A=P$ or $A=e^{-i(2\theta+\phi)}$. The first is excluded because $P$ is strictly inside the positive excursion away from the $F$ fiber. In the second case $C=(2\cos(\theta+\phi)-1)B$ is off the circle. For fixed small positive $\theta$ it varies on a radial line different from either line through $1$, so it misses both generically. The case of $C$ on the circle follows by interchanging the walls and the roles of $B,P$.

Only finitely many proper analytic equations have to be avoided, so arbitrarily small choices suffice.

From a regular level on the left move $B\in F_j,P\in G_j$ along their arms to the first visits to the chosen angles, which have radii tending to one. When $G$ has no excursion, take $P$ to its level one. Use the same first visits from the right, with this same $P$ in the singleton case. For fixed small angles and sufficiently close fixed regular levels, all these movements stay in the prescribed neighborhood of $1$, by the same first crossing argument as for (8). Thus it suffices to compare the two pairs of visits. First change the visit of $B$, then that of $P$.

At either change, interpolate the two nearly coincident positions of the variable being changed by their short segment, holding the other position fixed. The scalar roots stay away from ties in (1) for all sufficiently late indices, since a limiting tie would solve (9). When changing $P$ the domains for $A$ are unchanged, giving equality of the degrees. When changing $B$, use separately the portions of $F_j$ preceding both visits and following both visits. Their inner endpoints stay strictly at $S<0$ by the fixed positive limiting distance $|Y-X|$. Thus the degrees on these common portions do not change.

The remaining portion of $F_j$ between the visits contributes zero. It lies in a shell tending to radius one with angular values in the limiting $F$ interval up to vanishing errors, and its two ends approach $X$. Contract its positions to $X$ by interpolating their angles in the chart and their radii to one. The limiting positions throughout lie in that same $F$ interval, so (9) still excludes all sign ties. There are no endpoint roots, and the final constant path has none. This proves the zero contribution on either side of the change of visit. All uses of (1) here are local near the scalar roots, so no comparison is needed away from them.

This proves equality of both degrees across the exceptional level, contradicting (8) and oddness. The exceptional set is empty.

### 5. The ray and its terminal position

The common graph is now straight throughout $(0,1)$ and approaches zero at the lower end, so it is a ray. If the two terminal joins tend to the same position on the unit circle, their limiting angular intervals there contain both the ray angle from below and that position. They meet in a common shell chart. Distinct positions would therefore give overlap in a nontrivial interval, impossible by the same two-traversal argument as in §1, using the hypothesis up to the ends. The common terminal position is on the ray.

### 6. The first-distance endpoint has no excursion either

Suppose the two chosen true ends $B_*=F_j(b_F)$ and $H=G_j(b_G)$ are a closest pair of their retained portions, with distance $\eta>0$ tending to zero in the scaled units. Assume the no-mixed-rhombus condition includes the two ends. This applies at the first outward distance scan when its preassigned lower starting level is bounded and the common cut level tends to infinity.

There is in fact no terminal excursion on either retained wall. If there is one, rotate the limiting ray to the positive horizontal axis and exchange and reflect if necessary so $F$ has a negative excursion on the unit shell. The directions of excursions at the terminal shell follow as in §1 using the retained portions. On an overhang beyond the shorter end, which has radial size at most $\eta$, the longer wall cannot cross the shorter end angle by closest separation. The same conclusion at an end itself uses the common end limit.

We use $d_-$ with $A$ on the portion of $F_j$ from a fixed lower radius near one up through $B$, and the test (1) extended above $b_G$ by the radial ray from $H$. Keep $B,P$ close enough to $1$ that all roots stay away from the fixed lower cut, and choose the shell chart as before. For actual positions the only new possible sign tie is with this added ray. Write $e=H/|H|$ and suppose $Z=H+s e$ with $s\ge0$. At a scalar root put $l=|P-B|=|A-B|$. The identity
$$
 \begin{aligned}
 |A|^2-|B|^2
 &=|Z|^2-|P|^2+2l^2-|B-Z|^2\\
 &\ge |H|^2-|P|^2+2l^2-|B-H|^2                              \tag{10}
 \end{aligned}
$$
uses $B\cdot e>0$. Its left side must be negative. In particular no added-ray tie is possible at $B=B_*$ by $l\ge\eta$, or at $P=H$ by $l=|B-H|$.

At $(B,P)=(B_*,H)$ one has $d_-=0$. Indeed each root $A$ starts on the negative side of the extended chart. This follows from angular order up to the shorter end and the preceding overhang check, since $A$ is strictly earlier than $B_*$. The segment from $A$ to $Z=A+H-B_*$ misses true $G_j$ by closest separation and the absence of ties at $Z$. It cannot cross the added ray either. To check this rotate $H$ to the positive horizontal axis. At such a crossing
$$
                   A=H+t(B_*-H)+s e,\qquad 0<t\le1,\ s\ge0 .
$$
Writing $(a,c)=B_*-H$ gives
$$
          s=(1-t)a+\sqrt{\eta^2-(1-t)^2c^2}
$$
from $|A-B_*|=\eta$, since the other root is negative. Thus $A_x>(B_*)_x$. Together with $|A-H|\ge\eta$ this implies $|A|>|B_*|$, impossible. Consequently every selected root is excluded.

We transport this value of $d_-$ from the end to a fixed regular pair at level $1-\epsilon$, with $\epsilon>0$ small. Equivalently move that pair forward to the end. We give details because the added ray is not a genuine piece.

* If only $F$ has an excursion, move $P$ to $H$ first with $B$ fixed at $1-\epsilon$. There is no added-ray tie. In a limiting tie the lower bound in (10) becomes
$$
                   1-u^2+2(u-1+\epsilon)^2-\epsilon^2
$$
for $1-\epsilon\le u\le 1$, which is at least $\epsilon^2$ for small $\epsilon$. Now hold $P=H$ and jump between the first visits of $B$ from the two ends to a generic small interior angle $-\theta$ of its excursion as in §4. The noncoincidence argument there applies with limiting $P=1$, using just the one straight line below and the shell interval. The added-ray exclusion at $P=H$ is strict also in the limit on the jump, since $l$ stays positive and $|A|\le |B|$ in the limit. In the contraction of the omitted piece both limiting radii are one. This completes the transport.
* If both walls have excursions, choose the two generic interior angles $-\theta,\phi$ of §4 sufficiently small compared to $\epsilon$. Move $B$ to its first negative crossing at fixed $P$ of level $1-\epsilon$. In the limit $|B-H|\le\epsilon$ if $\theta<\epsilon$, and (10) is strictly positive. Then move $P$ to its first positive crossing at fixed negative $B$ angle. Jump $B$ and then $P$ to their visits from the terminal side as in §4. Move $B$ from its second visit to $B_*$ at fixed positive $P$ angle. In these steps the added ray cannot be met. Indeed in the limit $B$ is on the unit circle at a small nonpositive angle, $P$ on the ray below one or on the unit circle at a small nonnegative angle, and they stay distinct since one angle is fixed strictly inside an excursion. Then $B\cdot(Z-P)\ge0$ for $Z$ on the added ray. Hence $|A|^2-|B|^2=2B\cdot(Z-P)+l^2>0$, impossible. The same limiting check applies to the short interpolation positions and the contraction of the skipped $A$ segment, whose limiting radius is one. For the genuine trace ties at the jumps use §4. Finally move $P$ to $H$ with $B=B_*$ by (10).

The regular pair at $1-\epsilon$ thus has $d_-=0$. This holds for every fixed sufficiently small $\epsilon$. The opposite-contact test (7) with $X$ at a fixed small negative angular crossing on the terminal shell now gives $d_+=0$ at a sufficiently close regular pair. In this last test take the ordinary local degree near that regular pair. Its $d_-$ agrees with the transported one since at the prescribed level the two positions converge to the same point. For $d_+$ use $A$ on $F_j$ up to its first negative crossing from the regular level, and the same extended angular test on the triangle. Here $A$ is **after** $B$, so (10) alone does not exclude a tie at the added ray.

At such a limiting tie $Z-P$ is horizontal with length at least $\epsilon$ and points to the right, since the limiting $P$ is $1-\epsilon$. If $B$ is on the shell then $|A|>|B|=1$, impossible. If $B$ is on the horizontal ray between $1-\epsilon$ and $1$, then $A=B+Z-P$ and $|A|\le1$ force $B=1-\epsilon=P$, contradicting $|A-B|=|P-B|$. This excludes the added ray on the whole triangle for each fixed $\epsilon$. As $\epsilon\downarrow0$ the bisector computation of §3 gives the strict negative sign at the intermediate angular point, also for the extended wall whose added ray tends to angle zero. We have proved $d_+=0$, contrary to (2). This proves the terminal assertion.

<a id="E"></a>

## E. Excluding two infinite first radii

Suppose neither petal has a first real contact at any finite radius. No separation assumption (S) is imposed. We prove this case impossible under area collapse.

### 1. The two escaping scans

Start the outward first-distance scan of each petal at a fixed regular radius above one. Choose $h\downarrow0$ slowly with $M=o(h^3)$ and use the least-sum convention of CS Part I §1. Both cuts escape to infinity. In fact the full lifted $F_i$ interval is strictly below the full $G_i$ interval at every finite level, by disjointness in the real lifts and equal-level order. The minima of the four intervals respect the cyclic order, and the maxima do too. In particular the intervals of $F_U$ and $F_V$ are physically disjoint, separated in each angular direction by one of the strictly open petal intervals. The same holds for $G_U,G_V$, and each petal's two intervals are physically disjoint also across the opposite lift. For the latter assertion, for example, the maximum of $G_U$ is at most the maximum of $F_V$, strictly below the minimum of $G_V$, at most the minimum of $F_U$ plus $2\pi$. This includes the core. The two connections
$$
    G_U\text{ down, unit gap, } F_V\text{ up},\qquad
    G_V\text{ down, unit gap, } F_U\text{ up}
$$
are consequently separated on compact annuli. At the unit level use the two genuine arcs, between the same respective intervals.

Each retained petal has no mixed rhombus on its two walls since both diagonals would have length at least $h$. Thus Chapter D applies, including its §6 at both first-distance endpoints. On the scale of its cut each petal converges to a straight ray from zero up to and including both cut ends. The same statement holds on every scale tending to infinity below its cut, by applying the interior ray assertion to compact subannuli.

We need the direction of the two local degrees of that argument. Before either cut, at any divergent scale well below it, on the lower wall with the upper wall as second path, they are
$$
                               d_-=0,\quad d_+=1.               \tag{1}
$$
The same holds with walls exchanged and the sign test reflected. Indeed §6 at the closest pair gives $d_-=0$, and transports this value to the regular pair at a fixed small relative distance below the cut (the simpler no-excursion case of its first bullet). Equation (2) there gives the other value. These values persist down to any tested scale diverging below the cut. To see this, take the equal-radius input pair $B,P$ along the retained walls. Uniformly from that scale up to a fixed relative distance below the cut,
$$
                      |B-P|=o(|B|)
$$
and all true positions in an $o(|B|)$ radial neighborhood of this level converge relatively to the same position. Failure would give a contrary subsequence of the ray assertion using just the failing scale. Therefore at $S=0$ the positions $A,Z$ in that argument stay in overlapping local charts away from all ends, and both selected degrees are locally constant on the interval of levels. This comparison permits arbitrarily many turns over the full interval.

### 2. A comparison across the core

Take any scale $T\to\infty$ with both cuts at least $20 T$. Pass to limits on fixed multiples and rotate the $U$ ray to the right. Use $T$ as length unit in §§2–3. The other ray makes angle $\beta$ with it. We first show $\sin\beta=0$.

Write $L=G_U$ for the **upper** wall of $U$ near $(1,0)$ and $K=F_U$ for its lower one. Denote by $B$ any position on $L$ at radius in $[0.95,1.05]$. For $P$ on $K$ at radius $1/2$, count the scalar roots on $L$
$$
          |A-B|=|P-B|,\qquad |A|>|B|,\qquad
                    Z=A+P-B\text{ below }K .                  \tag{2}
$$
The last comparison uses the local angular chart at the radius of $Z$. This count is odd by (1), with the two walls exchanged. Indeed move $P$ down from the common input radius to $1/2$. At any root $A$ and $Z$ stay away from the ends since all the retained positions on these multiples of $T$ tend to a horizontal ray. In particular the limiting positions have abscissas $2B_x-P_x$ and $B_x$, respectively. A tie is excluded by the area bound, since $A,P$ and $B,Z$ are across the petal walls.

Now move $P$ farther down $K$, across its true unit arc and up $G_V$ to radius $1/10$. On the bounded segment of the original core use the actual arc in the connection. At scalar roots $A$ stays in a fixed compact band of the horizontal ray and $Z$ has abscissa bounded below and stays in the local angular chart. In limiting coordinates, with $B=(b,0)$ and $P$ anywhere on the indicated two segments,
$$
         A=(b+|P-B|,0),\qquad Z=(P_x+|P-B|,P_y).
$$
Here $b\ge0.95$ and $P_x+|P-B|\ge b$. Thus the diagonal $AP$ has length bounded below in scaled units and a tie with the true wall $K$ gives the diagonal $BZ$ of physical length at least $h$. Both exclusions are strict at each late index. The degree remains odd. If $\sin\beta>0$ the final $Z$ always lies strictly above $K$ in the limit, impossible. Reflecting and exchanging the walls uses the other true connection, excluding $\sin\beta<0$.

If $\beta=0$ we may carry $P$ through the core all the way to **any** true position of $G_V$ with radius in $[0.2,0.8]$. Every such position gives odd (2) by the same comparison. Reflecting and exchanging the two $U$ walls likewise gives odd
$$
   |D-C|=|Q-C|,\qquad |D|>|C|,\qquad D+Q-C\text{ above }L,    \tag{3}
$$
for a fixed $C\in K$ near radius one, $D$ on $K$, $Q$ on $F_V$ at any radius in that left interval.

### 3. The rays cannot agree

Suppose $\beta=0$. Without loss of generality put $V$ above $U$ at the tested levels, interchanging their names if needed. In fact our argument uses only that $G_V$ lies above $F_V$ there. In the scaled horizontal coordinates all true positions at radii from $0.1$ to $3$ are at height $o(1)$, with abscissa differing from radius by $o(1)$. Every $o(1)$ estimate in this section is uniform on those compact bands.

Choose $P$ maximizing
$$
                        Y-(X-1/2)^2
$$
on $G_V$ between radii $0.3$ and $0.7$, using $(X,Y)$ for plane coordinates. Then $P_x=1/2+o(1)$. For any center $C$ with $C_x\in[0.94,1.06]$, $C_y=o(1)$, every $Q$ on $F_V$ in this left band with $|Q-C|=|P-C|$ satisfies
$$
                     Q_y<P_y,\quad
                     |Q_x-P_x|=o(1)|Q_y-P_y|.                \tag{4}
$$
Indeed on this left part of the circle the absolute slope of $X$ as a function of $Y$ is $o(1)$. The same is true on any circle about zero in this band. Thus at the same radius about zero the corresponding point on $G_V$ has strictly higher value of the displayed function than $Q$, by angular order. By maximality so does $P$. The same slope estimate on the left part of the circle about $C$ now gives (4).

We need a restricted form of (3). Fix $C\in K$ with $C_x\in[0.94,1.06]$. Let $A_0\in L$ be a right-hand position with $A_{0x}\in[1.3,1.7]$ and $l=|A_0-C|$ in $[0.4,0.6]$. One may find $D\in K$ on the right and $Q\in F_V$ on the left with
$$
  |D-C|=|Q-C|=l,\qquad D_y<(A_0)_y,\qquad D+Q-C\text{ above }L .
                                                                  \tag{5}
$$
For this claim use the right and left bands $[1.1,1.9]$ and $[0.2,0.8]$ in radius. Shrinking or slightly enlarging the middle-input band of (3) as needed is harmless by the margins in §2.

Indeed the two equations with the last sign in (5), *without* $D_y<(A_0)_y$, have odd degree. First take the scalar crossings of $|Q-C|=l$ on the left, of odd parity, and use (3) at each. The same is true throughout the slightly larger range $[0.35,0.65]$ of $l$. A sign tie is excluded by the same diagonal bounds. The extra inequality restricts to another well-defined degree as $A_0$ moves along $L$ with $l=|A_0-C|$ in this larger range. A tie at this inequality would give $D=A_0$ since both points are on the right-hand side of the same circle, impossible. At any fixed $l\in[0.4,0.6]$ all visits of $A_0$ to that right circle belong to one parameter interval throughout which $|A_0-C|\in[0.35,0.65]$. This follows from uniform horizontal approximation and radial order. The restricted degree is therefore the same at every such visit.

Sum this common degree over the crossings of $|A_0-C|=l$ on $L$. They have odd parity. Interchanging the order of summation, for each fixed $D$ on the right circle the number of such $A_0$ **above** $D$ is odd. Indeed $D$ lies strictly below $L$ in the radial chart. Following that circle upward to a small fixed positive height, still in the local radial band, crosses $L$ with odd parity by the side change. Equivalently this is the intersection degree of the two arcs. Thus the sum is the unrestricted odd degree, proving (5). All compositions here are identities of mod-two degrees. They may be checked at regular scalar targets on polygonal approximations, using the strict exclusions on the compact bands to return to the specified targets. The intervals stated above have fixed slack, including for the regularizations.

Start with a genuine $B\in L$ at radius one. We construct a new $B'\in L$ at strictly smaller height, with
$$
                     |B'_x-B_x|\le o(1)(B_y-B'_y).             \tag{6}
$$
This is possible whenever $B$ stays at radius in $[0.95,1.05]$. Use (2) at the chosen fixed $P$, obtaining $A\in L$ on the right and $Z=A+P-B$ strictly below $K$. Follow the perpendicular bisector of $AP$ *upward* from $Z$ to a point $C\in K$. Such a point exists by the side change at a small fixed positive height. The whole line has absolute slope $o(1)$ in $X$ as a function of $Y$, since the endpoints $A,P$ are well separated horizontally and at height $o(1)$. Both $B$ and $Z$ lie on this line. Hence $C_x=B_x+o(1)$ and $|A-C|=|P-C|\in[0.4,0.6]$. Apply (5) with $A_0=A$. It gives $D,Q$ with $D_y<A_y$ and $Z'=D+Q-C$ strictly above $L$. The point $Q$ lies in the left band of (4) by its equal distance to $P$ from $C$ and the horizontal approximation. Follow the perpendicular bisector of $DQ$ *downward* from $Z'$ to a genuine $B'\in L$.

Now use the exact identity
$$
                   B'-B=(B'-Z')+(D-A)+(Q-P)+(Z-C).             \tag{7}
$$
All four summands have strictly negative ordinate. For each the absolute abscissa is bounded by $o(1)$ times the absolute ordinate. For the outer two terms this is the bisector slope, and for the inner two it is the slope on a right or left part of the same circle centered at $C$. This gives (6). At each fixed late index the decrease in height is bounded below by half the scaled distance between the two $U$ walls, using $D-A$. That distance is positive. By summing (6), all iterations remain within $o(1)$ of the initial abscissa since the heights are uniformly bounded. Hence they stay in the available band and may be repeated indefinitely, contradicting the strict fixed decrease. This excludes $\beta=0$.

### 4. The remaining opposite rays

Thus at any divergent scale below one twentieth of both cuts the two rays are opposite. This remains true on the entire overlap up to the shorter cut. Indeed test the scale of that cut itself and compare at a fixed small fraction of it. The ray conclusion on the shorter petal includes its endpoints by §6 of Chapter D. The longer either has comparable cut, in which case the same conclusion applies, or the whole overlap lies in its regular interior limit at this scale.

Return to physical units. The connections of §1, retained up to their true joins, now have cross-distances at least $h$, with equality only at the two selected pairs. This follows on each petal by the scan, on compact annuli by §1, and for different petals at divergent comparable radii by the opposite directions just proved. Radii of different orders give the assertion directly. Complete the positive Jordan loop by the two straight caps. The final lift differences in each petal tend to zero in the real lifts, by Part I of the two-petal proof on this divergent scale. Thus the loop winds once about zero. The caps are separated by a distance tending to infinity.

Use CS Part I §2 with parameter order on each connection, exactly as in B.II §2. Put the cut of smaller maximum radius first, interchanging the petal names if needed. Following the same reflection convention, one has
$$
                                 n_{LF}+g_L=1.                 \tag{8}
$$
The definitions and choice of the two connections allow this reflection. For clarity $g_L$ prescribes the first cap's $F$ endpoint $Q=X_L$ and has the other three genuine positions on $G$ in order. The count $n_{LF}$ has successive contacts $P=X_L$ and $C$ on the other cap, and the two remaining positions on $G$.

Here $g_L=0$ by the same transfer as in Part II §2 there. The changes for the unbounded first cut are as follows. Move $Q$ along its own wall down to radius one. The first and last of the other three, denoted by $D,E$, satisfy $|DE|\le 2M/h=o(h^2)$ since the other diagonal is mixed. The intervening contact $N$ has radius at most the larger of theirs, by the single minimum on the connection. Thus for side $l\ge h$
$$
              |Q|^2-\min(|D|^2,|E|^2)\ \ge\ 2l^2-|DE|^2>0 .
$$
The final face is excluded. If $D$ or $E$ reaches the other petal's cut, both lie on that same terminal wall by opposite directions, and $N$ is between them there. They all converge relatively to its one end position, so $Q$ does too, impossible. At the first petal's own cut the same check localizes $D,N,E$ on its one terminal wall, and $Q$ on the other wall by construction. These endpoint contributions are even by the genuine far-tip result CS Part II §§1–4, applied after reflection if needed. The sweep in its §1 keeps every attached component on the terminal portions in the last two $h$-units, with $Q$ there by the same squared-radius estimate, so there is no other added exit. There is no order exit by mixed separation. This proves the asserted parity.

Finally $n_{LF}$ is impossible. Rescale by the larger maximum cut radius. In the limit the two caps are the two distinct extreme points of a line segment containing the entire retained loop. This is immediate for comparable radii by the opposite ray conclusions. For incomparable ones the smaller cap and its whole petal converge to zero and the other to the unit end of its ray. An adjacent pair at the two extremes has side equal to the length of this segment, hence the next contact must be the first extreme and the fourth the second extreme by the side equalities. This violates the equality of diagonal midpoints. This contradicts (8) and finishes the exclusion of two infinite first radii.

<a id="F"></a>

## F. An exterior gap remaining closed at every finite level

Assume both actual petal tips escape to infinity. Suppose some exterior gap never has a positive opening at any finite regular level. After reflection take that gap to be the one from $G_U$ to $F_V$. At each regular original radius the limiting lifts thus satisfy $g_U=f_V$. We exclude area collapse, without any first-contact hypothesis.

We first state a useful observation about one arm whose tail has no physical meeting.

### 1. A tail avoiding all finite contacts

Suppose either petal has no real limiting meeting between its walls above some fixed finite level. Opposite-lift meetings arbitrarily high are impossible by a diagonal selection and B.I. Starting above all these contacts, make a first-distance cut outward as in Chapter E. It escapes. Use §7 of Chapter C with this petal in the role of the main petal, swapping names and reflecting if needed. The proof of that section uses no separation within its walls below the starting level. In particular its passage of the prescribed point through the core in Chapter E §2 has a long diagonal by size and uses the mixed separation only at the two high middle positions. The single folded exterior connection suffices. This gives a contradiction.

We may consequently assume there are arbitrarily high finite real meetings on **each** petal.

### 2. The two outer walls

Write
$$
                      K=F_U,\qquad L=G_V.
$$
These are joined through the other genuine unit gap, from $G_V$ to $F_U+2\pi$. They never meet in the real lift $f_U=g_V$ at a finite level, by the initial exterior-gap obstruction of Chapter M, applied to the complementary gap.

The other gap must have a positive opening at some regular finite level. Otherwise both exterior gaps are zero in limiting lifts at every such level, and the two petal widths sum to $2\pi$. This is impossible on rescaling at a sequence of large radii. More explicitly at each successive fixed scale $T\to\infty$ take the original indices late enough to realize the equalities up to vanishing errors on approximations to a dense list of scaled levels, as in §7 of the late-separation proof. On the limiting scaled annulus both widths at every regular level are zero by B.I. The same dense approximations force their sum there to be $2\pi$.

Thus at every sufficiently high *fixed* level the full physical fibers of $K,L$ are disjoint, by the gap proof. On every fixed compact annulus of those levels the two genuine walls have a positive uniform separation for late indices. Use a second, larger scale $T$, taking limits first along the original sequence and then as $T\to\infty$. In units of $T$, on compact subannuli of $0<t<\infty$ the two walls approach the same straight ray after rotations. Indeed at regular levels of a diagonal limit the two normalized petal openings vanish by B.I, and the intervening exterior gap vanishes by the dense regular-level approximation just described. This gives the common lifted position of $K,L$. There is no mixed rhombus on the two walls on each such compact annulus by taking the original indices sufficiently late for the fixed scale. Chapter D §§1–5 apply verbatim on this open range, since only the common positions at regular levels and absence of mixed rhombi are used in those sections. The straight trace approaches zero at the lower end. Every intermediate wall position is then close to this ray by the equal-level lift order.

In particular, in a frame adapted to any sufficiently large fixed scale $T$, over radii between $0.1T$ and $3T$ the four walls are as close to horizontal as desired in units of $T$, for all sufficiently late original indices. The same holds in position down to the unit circle by first including any sufficiently small positive lower multiple and then bounding all smaller radii by that multiple. These uniform assertions follow by contradiction and diagonal selection. The frame can use the direction of any $K$ contact at radius $T$. Regularity in the original limiting graphs is not needed at that particular radius. The outer pair therefore has complementary local degrees $d_-,d_+$ of Chapter D at all sufficiently high fixed scales, for late original indices. At a putative sequence of failures take the same diagonal limit and apply Chapter D (2) at its ordinary central radius.

### 3. A sign for a right-hand position

In this and the next section use units of a sufficiently large fixed $T$ and the horizontal frame just chosen. All error margins in this section can be taken below $10^{-3}$ by the choice of $T$ and of sufficiently late original indices. Write $A$ for a genuine position on any wall with radius in $[1.49,1.51]$. Let $P$ be on the portion of $K$ or $L$ below radius $0.52$ or on their genuine connecting unit arc. Set $m=(A+P)/2$ and $n=(A-P)/|A-P|$. Count the roots on $B\in L,C\in K$, at radii in $[0.6,1.25]$, of
$$
                (B-m)\cdot n=(C-m)\cdot n=0                  \tag{1}
$$
subject to
$$
                         (A+P-B-C)_y>0 .
$$
The unrestricted count is one modulo two by the two left-to-right crossings. A sign tie would give a genuine rhombus since $B,C$ lie on the bisector, $AP$ is bounded below in scaled units and $BC$ is separated at this fixed scale. The same horizontal approximation gives all endpoint exclusions. This defines a mod-two number $E(A)$ independent of $P$ by the connecting arc, and locally constant as $A$ moves over any of the indicated true portions.

On the two outer walls the values of this number are different. Here are details. When $A$ is on $L$ and $P$ on $K$ at radius $1/2$, fix $A,P$ and use the opposite test Chapter D (7) with $L$ as first wall and sign chosen below $K$. It gives $d_+$ for a right $L$ endpoint. When $A$ is on $K$ and $P$ on $L$, use $P$ as the left $L$ endpoint instead. It gives $d_-$ for the same choice of first wall and sign. In both cases the test counts $B$ with $A+P-B$ below $K$, equivalently the complement of the selected degree in (1). For the latter equivalence follow the nearly vertical bisector of $AP$ from its lower end through $K$ to the translated point. It is above $K$ exactly when the crossing parity below it is one. The same triangle as in Chapter D applies on this larger interval of radii. At its variable roots $|X-B|=|Y-B|$ with the prescribed endpoints $X,Y$ the middle position lies between their radii up to an arbitrarily small error. On the whole triangle the translated point at a root remains on a compact radial band by the horizontal approximation. The small endpoint-distance exclusions at the starting edge of the opposite test likewise hold by that approximation. Use the local constancy of the degrees through this compact range, where the distance between the two equal-radius positions is uniformly small and the translated tests stay in the interior. This proves the assertion by complementarity.

We also use that the values on any one wall at different sufficiently high fixed levels agree, for sufficiently late indices depending on the levels. The target window $[1.49,1.51]$ may move by continuously changing $T$ and rotating the frame with the actual $K$ direction at $T$. All exclusions on any compact range of such levels hold simultaneously by compact separation and the uniform estimates of §2. The frame merely chooses the positive side of a nearly vertical bisector. Thus the count continues as claimed.

### 4. A comparison at two close right-hand positions

We show that at any such fixed scale two genuine positions $A_1,A_2$ tending to the same point have the **same** $E$ for all late indices. The separation of the outer pair on the *left* band is important here. We give the argument in detail since the walls can oscillate arbitrarily often and one cannot use pointwise order of intersections with a tilted line.

First read $E(A)$ on centered circles. Let $J_0$ be either $K$ or $L$ on the left radial band $[0.2,0.8]$. At $d=1/2$ count on the middle walls
$$
                      |B-A|=|C-A|=d                         \tag{2}
$$
with
$$
                 P^*=B+C-A\text{ strictly below }J_0
$$
in the radial chart. The result is $E(A)$. To verify this, allow $P$ on $J_0$ as a third variable. Start with its radius prescribed as $1/2$ and use (1) with the same sign. The target on $P$ may be replaced by $|B-A|=1/2$. Then replace the bisector equations by the equality of the distances in (2) and the horizontal midpoint equality $P_x=(B+C-A)_x$, retaining the same sign. At the end, the scalar crossing count on $P$ above $P^*$ gives the indicated side test.

For the homotopies just used the following explicit check also fixes all margins. Use the two bisector equations in their form
$$
       (B-C)\cdot n=0,\qquad (B+C-A-P)\cdot n=0 .
$$
First change the supplementary scalar target, retaining the bisectors. With $p=|P|$ the limiting horizontal coordinates for flat traces have $B_x=C_x=(A_x+p)/2$, so the target change interpolates $p-1/2$ with $1/2-|B-A|$, two increasing affine functions with roots near $1/2$. Next interpolate the first equation linearly with $(B-C)\cdot(2A-B-C)/|A-P|=0$ and the second with its horizontal projection. At a sign tie the interpolated equations still imply the true midpoint equality since $n_x>0$ and the vertical midpoint equality holds. The first vector factor then reduces to $n$, giving a forbidden rhombus. In the horizontal model the first scalar equation remains a positive multiple of $B_x-C_x$, and all tests remain in the interior. If necessary use middle radial limits $[0.55,1.35]$ for this verification since all roots at the actual prescribed targets stay near one. The estimates persist by uniform closeness to the horizontal model and the strict endpoint margins.

Now trim each of $B,C$ on its middle wall between levels
$$
       d_0\in(0.40,0.45),\qquad d_1=0.58
$$
of its distance from $A$. Travel from larger to smaller radius, from the last visit to $d_0$ to the first subsequent visit to $d_1$. Between those visits the distance stays strictly between them. All roots of (2) at $d=1/2$ are included, by the uniform horizontal approximation and the fixed gaps in the three levels. At equal distances anywhere on the trimmed intervals, $P^*$ is strictly in the radial band of $J_0$. Its side cannot change there, since it is off the genuine $J_0$ by the same area bounds. Consequently the degree of (2) selected by the side test stays the same as $d$ decreases to $d_0$ from above. Near $d_0$ both positions converge to the corresponding initial endpoints by uniqueness of their minimum. The unrestricted degree is one. Hence $E(A)$ equals the indicator that the single translated endpoint
$$
                    B(d_0)+C(d_0)-A
$$
is below $J_0$. This holds simultaneously for both choices of $J_0$ and every $d_0$ in the stated interval.

For the approaching positions $A_1,A_2$, take subsequences so that on both walls the endpoint radii of the last visits to $d_0$ converge at continuity points of their limiting monotone functions of $d_0$. These functions are monotone since the last visit is the smallest radius where the distance is at most $d_0$. The limits agree between the two choices of $A$, by squeezing between $d_0\pm |A_1-A_2|$. Choose $d_0$ regular for these monotone limits, avoiding their countably many discontinuities.

The positions at these two last visits on each wall also converge to the same point. Otherwise the two limiting positions at the common radius with distance $d_0$ from the limiting $A$ must be at nonzero opposite angular offsets from its ray. Between the two visits the true wall therefore has a position on that ray, in a radial interval of vanishing width. Its distance to either $A$ is strictly less than $d_0$ by a fixed margin for late indices. This contradicts the last-visit property of whichever of the two visits came first in the indicated direction. The two translated endpoints consequently approach each other. If the indicators differed these two nearby positions would be on opposite sides of **both** outer walls in the left band. Joining them by a short segment there would give a physical approach between those walls, contrary to their fixed-scale separation. This proves the comparison.

### 5. Conclusion

At arbitrarily high fixed radii the gap $G_U,F_V$ is collapsed at regular levels. By §1 we also have arbitrarily high finite real meetings $F_U,G_U$ and $F_V,G_V$. Choose one meeting of each type and one regular collapsed gap level, all sufficiently high for §§2–4. The corresponding pairs of positions have equal $E$ by §4, using scales with the indicated level at $1.5T$. Each separate wall has the same value between these levels by §3. This identifies the two outer values, contrary to their difference in §3.

<a id="G"></a>

## G. The common terminal shell with an earlier pinch

Suppose both actual terminal
radii tend to the same finite value $q$ and at every regular level
$1<t<q$ one exterior gap is collapsed, always the same gap.
Then $M\to0$ is impossible. No protection assumption below the shell
and no agreement of the two first pinch radii is needed.

### 1. Selection of the component

The selection in this section works also when one or both actual
tips extend beyond $q$ but both limiting pairs have real meetings
at $q$. In that case use those meetings in place of the two tip
positions to see connectedness of the terminal intervals. The
disk radius bound and the degree argument of §§2–3 are for the
common actual endpoint case. Chapters H–K supply the replacements
when the genuine continuations go farther.

Take a contradiction sequence and limiting angular graphs on
compact annuli as in Chapter A §1.
The case $q=1$ is already excluded there, so $q>1$.
Write $K=F_U,I=G_U,J=F_V,L=G_V$ with the prescribed lifts in that order
and the middle gap $I,J$ collapsed. Their incoming angles at $q$ are
$m,\alpha,\alpha,n$ in nondecreasing order.
The full terminal angular intervals of the four walls form a single
interval of length at most $3\pi/2$. They connect by the two actual
tips and the middle incoming angle, and the angular square test gives
the bound. The full $K,L$ intervals are disjoint by the single-pair
first-contact obstruction of A §1 in the complementary lifts.
Since $m\le n$, we have $\max K<\min L$. Necessarily $\max K<\alpha$
or $\alpha<\min L$. By reflection and interchange choose the latter.

There is a component of physical separation within $V$ reaching $q$
from below, by the distinct incoming angles $\alpha<n$. Use the
two-cut loop of B.III §1 on this component if it begins at a
physical contact, allowing the lower $2\pi$ contact as in Chapter C §2.
Otherwise $V$ has no physical contact below $q$ and, unless the first
pinches are simultaneous (already excluded), the first real $U$
contact is below $q$. Use the initial loop of Chapter C §§3–5. These
constructions and the initial parity of B.III (1) need no cross-petal
separation at $q$. The lower cut arguments of Chapter C use just the
separation within $V$ at and below the earlier contact. At the upper
cut the lift is real by the terminal angular bound. All the retained
opposite connections are separated by at least $h$ and at the upper
end they are just the two $V$ walls.

Use the orientation with odd parity in Chapter B, reflecting if needed.
In these coordinates the retained return connection $G$ runs
from $Y_H$ to $Y_L$ and starts with a true $V$ wall. Both upper joins
tend to $H$ of radius $q$, and both lower joins to $D$ of radius $a<q$.
In the original lifts $H$ belongs to $L$, so it is strictly above
$\alpha$. In particular it misses the entire incoming closed
sector of $U$, also modulo a turn. Use the lower disk $\mathcal D$
of B.III §2. It is supported in radii $\le q+o(1)$ and satisfies
the following condition.

> There is a fixed neighborhood of $H$ in which every limiting
> position of $\mathcal D$ has radius exactly $q$.

Indeed above $a+o(1)$ the only contributing part of the disk is the
genuine closed $U$ sector. At strictly smaller radii tending to $q$
its limits lie arbitrarily close to the incoming sector. The condition
follows. No separation at radius $q$ itself is asserted.

### 2. A one-dimensional count

Use positive geometric order $P,C,A,B$ and the equations
$$
        P=B+C-A,\qquad |C-A|=|B-A|=\ell .
$$
We first obtain
$$
 \#\{P\in K_L,\ C\in E_H,\ A=Y_H,\ B\in G\}=1 .                \tag{1}
$$
In fact move $C$ on $E_H$ with $P$ on $K_L$ and $A<B$ on $G$.
The side spans the radial gap, so $B=Y_L$ and $A=B$ are impossible.
A zero diagonal is excluded by disjointness and order. At $P=X_L$
the diagonal $PA$ is mixed, forcing $CB$ short by collapse,
impossible by the midpoint equation and the radial gap. At $P=Y_L$
we get $N$ of Chapter B, hence (1) by the two end counts (III.1).

Consider also
$$
 Q=\#\{P\in\mathcal D,\ C\in E_H,\ A=Y_H,\ B=Y_L\}.            \tag{2}
$$
We claim $Q=0$. In fact the color argument of B.IV applies
without its separation assumption here. In the whole parameter
square $A,C\in E_H$ both radii tend to $q$, whereas $B=Y_L\to D$
has radius $a<q$. At a hit the side is bounded below. A zero or
vanishing $PA$ would require $C=2A-D$ in the limit with $|C|=q$,
impossible since $|D|<q$. A short $CB$ is also impossible.
Consequently a genuine boundary exit of the disk is excluded by
collapse and the small cap exit by size. All these exclusions hold
also on a small true arc of $B$ starting at $Y_L$.

If $Q$ were odd, the close-pair argument of B.IV §§1–2 gives the
repeated visit and an odd count on $J$ in (IV.2). Here everything
is at one bounded circle, with the true common tip giving the
final color. The restricted limiting angular arcs have connected
intersection by the same square test. Vary the ordinary input $X$
on the entire true upper excursion to a first small fixed
displacement. This is possible since $J$ itself has positive limiting
angular length. Vary $B$ independently on a small true arc starting
at $Y_L$ to a first small fixed displacement. The above exclusions
persist and the window argument of B.IV §3 applies to both motions.
The rank lemma of Chapter R puts the nontrivial connected
limiting motion of $X$ on a line, impossible since it lies on the
circle of radius $q$. This proves the claim.

Fill $P$ over $\mathcal D$ in (1), retaining $A=Y_H$ and keeping only
sides $\ell\ge\delta$ for any sufficiently small fixed $\delta>0$.
A limiting rhombus here cannot flatten. Indeed $A,C$ have radius $q$
and are distinct, whereas $P,B$ have radii at most $q$. A vanishing
diagonal would put $2A-C$ or $2C-A$ in that disk. Thus true disk exits
are impossible. At $B=Y_L$ the count is (2), at $B=Y_H$ and at either
$C$ endpoint the side is too small. Consequently
$$
 R(\delta)=
 \#\{P\in\mathcal D,\ C\in E_H,\ A=Y_H,\ B\in G,\
                                       \ell=\delta\}=1 .      \tag{3}
$$
All counts mean mod-two degree, using compatible small perturbations
at each index as in Chapter B. In particular (3) gives a limiting solution
for every sufficiently small fixed positive $\delta$. Also for
each such $\delta$ the count stays odd on moving $A$ a sufficiently
small distance on the initial true portion of $G$. The same
nonflattening argument applies by compactness for a small enough
motion, the $P$ cap cannot be reached by size, and $B,C$ cannot be
at endpoints. No order condition on $B$ relative to the moving $A$
is imposed.

### 3. The forced incoming graph

Use units and a rotation so that $q=H=1$. Choose any sufficiently
small $0<\beta<\pi/6$ and take $\delta=2\sin(\beta/2)$. At a limiting
solution of (3), $|A|=|C|=1$ and also $|P|=1$ by the neighborhood
condition in §1. As $|C-P|=|C-A|=\delta$, the order and the exclusion
of $P=A$ give
$$
 z=e^{-i\beta},\qquad C=z,\quad P=z^2,\quad
                    B=1+z^2-z=(2\cos\beta-1)e^{-i\beta}.
$$
In particular $|B|<1$ and $B$ belongs to the first true wall of
$G$ below the cut. This holds for every sufficiently small $\beta$.
At every regular radius sufficiently near one from below this
specifies its only possible position, since $2\cos\beta-1$ is
strictly decreasing. Write
$$
         G_0(s)=1+e^{-2is}-e^{-is}
                       =(2\cos s-1)e^{-is}.
$$

Fix $\beta$ now so that $2\cos\beta-1$ is regular. Move $A$ as
permitted after (3). For any limiting position of this motion
sufficiently close to $1$, all solutions have $C,P,B$ close to
the three specified positions by compactness. The two unit-circle
conditions on $C,P$ persist. Thus if $A$ itself is on the unit
circle we must have
$$
                    C=Az,\quad P=Az^2,\quad B=A G_0(\beta).
$$
The regularity just chosen forces $A=1$.

It follows that we can reach $A=G_0(s)$ in the limit at every
sufficiently small positive $s$ for which $2\cos s-1$ is regular.
Indeed, follow the true wall from the join down to such a level
or a first small fixed displacement. If earlier displacements
occurred for arbitrarily small $s$, taking $s\downarrow0$ would
give just such a displaced $A$ of radius one. This also treats
possible terminal angular turns before arriving at the prescribed
levels.

For these $s$ write the unique nearby circular completion as
$$
        C=e^{-ic(s)},\qquad P=zC,\qquad
        B=G_0(s)+(z-1)e^{-ic(s)} .
$$
Here $c(0)=\beta$ and $c(s)$ is analytic near zero by
$|G_0(s)-e^{-ic(s)}|=\delta$ with its transverse angular derivative.
The radius of the displayed $B(s)$ is analytic and either constant
with the chosen regular value, or takes each exceptional value at
most countably often. For a dense set of small positive $s$, we
must therefore have $B(s)=G_0(t(s))$ with analytic $t(0)=\beta$
defined by $2\cos t(s)-1=|B(s)|$. By continuity this identity
holds throughout that interval.

Differentiate at zero. The equations $|A-C|=\delta$ and
$|A-B|=\delta$ give
$$
                  c'(0)=1,\qquad
           t'(0)=\frac{\cos(3\beta/2)}{\cos(\beta/2)}
                                         =2\cos\beta-1 .
$$
Indeed $A'(0)=-i$, $C'(0)=-iz c'(0)$ and
$B'(0)=i(z-2z^2)t'(0)$, while $A-C=1-z$ and
$A-B=z(1-z)$ at zero. Consequently $P=B+C-A$ would satisfy
$$
 \operatorname{Re}(\overline{z}^2 P'(0))
    =(1-t'(0))\sin\beta-\sin(2\beta)
    =(2-4\cos\beta)\sin\beta\ne0 ,
$$
contradicting $|P|=1$. This proves the claimed exclusion.

<a id="H"></a>

## H. The high genuine exit in the direct transfer

The following lemma removes the requirement in Chapter G that the
opposite petal $U$ have actual limiting tip $q$. The lemma itself
does not require an upper bound on either genuine continuation.

### 1. The high exit lemma

Use the initial or subsequent two-cut loop of Chapter B or Chapter C, with
$a<q$ the lower and upper limiting cut radii. Let $X=X_H$ on the
outward wall $F$ and $Y=Y_H$ on the return wall $G$, with both
joins tending to $H$. Near $q$ these are just the two walls of $V$,
in lifts $f<g$. The full angular intervals of these walls at $q$
form a connected interval of length at most $3\pi/2$.
Use the ordinary common-window upper scan of CS at distance $h$
with $M=o(h^3)$. Write $x=|X|,y=|Y|$, so
$$
              |X-Y|=h,\qquad \arg X\le\arg Y .
$$
At each fixed sufficiently small scale the two join radii are
$\le q+o(1)$ by a close-pair candidate at $q$.

In geometric order $P,C,A,B$ use the equations of Chapter G §2. Take
$A=Y$, $P\in E_L$, $C\in E_H$, $B\in G$, a fixed small side
threshold $\ell\ge\delta>0$ and only the genuine hits with vanishing
diagonal $CB$, equivalently restrict also to $|P-A|\ge\delta/2$.
Then the total degree is even.

#### A direction at the upper join

At any such hit, in the limit $B,C$ coalesce since
$|C-B|\le4M/\delta$. They have radius $q$ and $B$ is on the initial
$V$ portion of $G$. In fact at the true hit $|C|>|B|$ for late indices,
apart from an excluded order coincidence. This holds automatically
if $C$ is on $G$ beyond $Y$. If $C$ is on $F$ beyond $X$, the part
of that wall through radius $y$ when $x<y$ was included in the
full scan, so its distance from $B$ is at least $h$.
Moreover in the positive orientation $C-B=\lambda J(P-A)$ with
$\lambda>0$. This implies
$$
                 |C|^2-|B|^2=-2\lambda\det(A,C+B).
$$
Thus the limiting direction of $B$ obeys $\det(H,B)\le0$.

In the local terminal lifts the limiting angle of $B$ cannot be
below that of $H$. Here are details on the scale choice, since
the $h$ margin in the scan matters. Fix a small $h$ first and
take limits of a sequence of bad hits with the angle of $B$
below that of $Y$ by a fixed positive margin. At fixed $h$, the
radii of $B,C,Y$ have the same limit by the full scan and the
preceding order comparison. If the angle difference from $X$ to
$Y$ has positive limit, the segment on $G$ from $B$ to $Y$ must
pass through a strictly intermediate angle sufficiently close to
that of $Y$ at radius tending to $y$. Its distance to $X$ would
be strictly less than $h$ by the cosine law. Otherwise the angular
difference tends to zero, so $y-x$ tends to $h$ or $-h$.

* In the first case $G(x)$ lies strictly above the angle of $X$.
  Between $x$ and $|B|<y$ the wall has a visit to that angle at
  distance strictly less than $h$.
* In the second case $C$ must lie on $G$ beyond $Y$ and before
  radius $x$, at an angle below that of $X$. Between $|C|>y$ and
  $x$ this again supplies a closer visit.

The strict inequalities also apply when the indicated contact lies
at a join, since its angular difference from $Y$ then contradicts
the margin or it is at distance at least $h$ from the opposite
wall. The compared lifts are consistent by the terminal interval
bound. This proves the direction exclusion at fixed $h$ for late
indices, hence along a sufficiently slow choice of $h\to0$. One
can impose it for all fixed positive angular margins and all fixed
positive lower side bounds by diagonal selection.

Together with the determinant sign and the positive lower side
bound, the only possible limiting angles of these hits are therefore
$$
             \arg B\ \ge\ \arg H+\pi .                         \tag{1}
$$

#### Motion on the true return wall

If any such hits occur, the common limiting angular interval lies
inside $[\arg H-\pi/2,\arg H+3\pi/2]$ by (1).
The retained $G$ from $Y$ to the indicated $B$ reaches the angle
$\arg H+2\pi/3$ in a shell of radii tending to $q$. Move $A$ from
$Y$ to its first such visit there. Keep $P,C,B$ as above but in
place of the size restrictions take
$$
 |P|>3q/2,\qquad
        \arg B-\arg A>\pi/2,\qquad
        \arg B-\arg H>\pi/4,                                  \tag{2}
$$
using only $B$ on the initial $V$ wall down to a fixed nearby
radius below $q$. The initial count is unchanged. In fact (1)
gives all three inequalities with margins by $P=2B-H$ in the
limit and the terminal interval bound. Conversely (2) gives fixed
positive margins on $|P-A|$ and the side for a small enough
original $\delta$.

All placements here are genuine, with $CB$ short by collapse since
$|P-A|$ is bounded below. Thus $B,C$ limit to the terminal circle
and the same determinant sign applies throughout. The middle test
in (2) then forces $\arg B-\arg A\ge\pi$ in any limit on the closed
range, so the third inequality has a margin as well. The squared
radius of $P=2B-A$ in the limit is at least $5q^2$, giving a margin
on the first test. At a $C$ endpoint or at $B=Y$ the last angular
test fails. Lower endpoints of $P$ or $B$ are excluded by radius.
A zero $CB$ at an actual index can occur only at $B=C=Y$ by
injectivity and is excluded. There is no exit, and at the final
angle of $A$ the required difference of at least $\pi$ would
contradict the terminal interval bound. This proves evenness.

The same proof gives evenness when the initial prescribed $A$ is
moved by a sufficiently small true path off $Y$ with radii near
$q$ and displacement sufficiently small relative to $\delta$.
In using the restriction $|P-A|\ge\delta/2$ take the displacement
small enough that the positive and negative angular alternatives
near $H$ are still excluded at the initial count, by the same
fixed-margin test for $B$ and the determinant sign. The argument
for (2) then first returns along this path and continues as above.

### 2. The extension of Chapter G

In Chapter G suppose the actual $V$ tip tends to $q$ but the opposite
$U$ may continue higher, with a common outgoing angle of its two
walls at $q$. This outgoing condition holds if all regular $U$
widths above $q$ vanish, and in fact we need just the one-sided
limits. Assume both limiting fibers of $U$ meet at $q$ and maintain
the collapsed middle incoming gap and the original choice
$\alpha<\min L$ of Chapter G. Then $M\to0$ is impossible.

In Chapter G §1 the outgoing common angle of $U$ belongs to $K$ and
therefore misses $H$. Thus the neighborhood condition on the
lower disk still holds, using the outgoing sector for limits
strictly above $q$ as well as the incoming one below. In Chapter G §2
the proof of (1) is unchanged. In (2) the exclusion of $PA$
uses only $A,C,D$, and $P$ is bounded by the equations, so the
color and rank argument still gives zero. When filling over
$\mathcal D$ at sides $\ell\ge\delta$, $PA$ again cannot shrink
since $A,C$ have distinct limits of radius $q$ and $|B|\le q+o(1)$.
The genuine $CB$ exits, now possible, have even degree by §1.
An exact zero $CB$ in the disk is excluded by disjointness of the
true parameter arcs except at $C=B=Y$ where the side is zero.
Thus (3) in Chapter G is unchanged.

At the small fixed side in (3), $P$ in the disk necessarily has
limiting radius $q$ by the neighborhood condition. Hence neither
diagonal can flatten and the same small motion of $A$ is allowed.
The entire argument of Chapter G §3 applies without change.

<a id="I"></a>

## I. The color on a restricted parameter square

Use the two-cut notation of Chapter G, now allowing
arbitrary genuine extensions of either petal above $q$. The selected
petal $V$ has distinct incoming angles, with upper cap $H$ strictly
separated from the incoming and outgoing sectors of $U$ as in Chapter G
and Chapter H. Assume on every
fixed level above $q$ the limiting walls of $V$ have a common position,
and (S) holds from every fixed level strictly above $q$. Use the
protected-band exclusion B.I at infinity. Let $B_0=Y_L\to D$,
$|D|=a<q$. Denote the two incoming angles of $V$ **in the chosen
orientation** by $f^-<g^-$. At $q$ the limiting full angular intervals
of $V$ form an interval of length at most $3\pi/2$.

Suppose $V$ continues past $q$ by a fixed amount. Choose
$\eta>0$ so small that $10\eta<q-a$ and the true $V$ wall $G$
goes beyond radius $q+3\eta$. Write $A_*=G(q+2\eta)$.
Use Chapter B (IV.1) with $B=B_0$ and $P\in\mathcal D$. We claim the
total degree on the following path in $(A,C)$ is even.

1. Move $A$ from $Y_H$ to $A_*$ on $G$, with $C=X_H$.
2. Move $C$ over all of $E_H$, keeping $A=A_*$.
3. Return $A$ to $Y_H$ on the same wall, with $C=Y_H$.

The point of this formulation is that no separation between petals
at $q$ is required, even when $E_H$ is unbounded.

### 1. The domain

Use the parameter rectangle with $A$ on the inward $V$ wall above
$Y_H$ and $C$ on all of $E_H$. Retain only the subset
$$
        |C|\le |A|+\eta\quad \text{or}\quad |A|\ge q+\eta .
$$
Here $|A|$ means distance to the original polar center. This subset
is contractible by first sliding $A$ up to the true tip. All boundary
exclusions for the color of B.IV hold here. For $|A|\ge q+\eta$
use (S) as there, including on diverging scales. For $|A|\le q+\eta$
a disappearing diagonal $PA$ would give
$|C|\ge 2|A|-a-o(1)>|A|+\eta$ by the radial gap. A disappearing $CB$
is impossible throughout. The lower cap of $P$ is excluded by size.

If the displayed path had odd degree, the two colors of close
pairs in B.IV §1 would differ at $(Y_H,X_H)$ and the true tip.
Indeed after the path continue on the diagonal $(A,A)$. All
sufficiently close pairs in this rectangle lie in the retained
domain, with a fixed relative-neighborhood margin. The matching
argument of B.IV §2 therefore gives the repeated visit $J$ and
odd degree Chapter B (IV.2) at some limiting radius $t\ge q$ or at
infinity. One uses here only that there is no further physically
disjoint level above $q$ and that there are no open bands at
diverging scales.

For a discrepancy above $q$ the proofs of B.V–VI apply.
All uses of (S) with an upper input at the discrepancy height occur
strictly above $q$. In B.V §1, an initial displacement of $X=A$
can always be made down its wall, or past its true tip toward the
nontrivial angular excursion on $J$. Choose the motion inside the
protected band on the compact scale. We discuss $t=q$ next.

### 2. A discrepancy on the lower edge of the protected region

In the notation of B.IV §3 the repeated arc $J$ has radius $q$
in the limit, with both ends limiting to $X_0$, $|X_0|=q$.
Move the ordinary input $X$ down its wall from its position at this
discrepancy. Move $B$ independently from $B_0$ along the genuine
return connection leading to $G$ at high levels. Initially both
motions can make a small fixed displacement and all the rank tests
of B.IV §3 apply. Indeed the moving inputs are genuine, and
$P=A$ would require $C=2A-B$ with both $A,C$ arbitrarily close
in radius to $q$ and $B$ near $D$, impossible by the radial gap.

If $Z=C$, use B.V §1. All local exclusions needed for its
continuation along $B$ through any radius $\kappa<q$ hold by the
same radial comparison, taking $X$ sufficiently close to $X_0$
for each $\kappa$. If the downward motion of $X=A$ had a
nontrivial angular limit on the circle of radius $q$, the rank
lemma would already contradict it. Otherwise its line segment
below $q$ is part of the lower path as in B.V §1, giving the
same contradiction. Thus it remains to treat $Z=A$.

### 3. The moving input $X=C$

The ordinary input is on the outward $V$ wall $F$. A sufficiently
short downward motion of $X$ and an initial lower motion of $B$
must lie on a common line $\ell$ by B.IV §3. In particular
$$
                     X_0=H,\qquad f^-=\arg H .
$$
Indeed the downward path passes through $X_H$ and approaches the
incoming angle. If either of these equalities failed, a first radial
shell displacement would give a nontrivial circular arc in $\ell$.
Here the incoming angles are distinct. In this orientation $F$ must
be the outer wall of the original Chapter G selection since $H$ is strictly
separated from the selected middle incoming angle. In particular
$g^-\ne\arg H$.

For $C=H$ vary the lower point $B$ along the return connection,
first through all the levels $\kappa<q$ up to the incoming point
$G^-=q e^{ig^-}$. We claim the motion is on $\ell$ throughout.
At any $B$ strictly inside the circle of radius $q$, the positive
completion $A$ on this circle is unique and transverse, as in
B.IV §3. It is on the left of $BH$. A zero $PA$ would require
$2A=B+H$, impossible. Also $A\ne H$, so the endpoints of $J$
cannot be met. These exclusions remain valid on compact parts of
the motion for $C$ sufficiently close to $H$. A genuine $P$ exit
would require collapse and the same impossible equality. Thus
the only issue for continuing the odd count is a $P$ hit on the
short cap at $D$.

Before any such obstruction the same local rank argument puts
every nontrivial limiting displacement of $B$ on the same line
$\ell$, determined by the fixed small true $C$ motion. For $B$ on
this line the completion $P$ is the reflection of $A$ in $\ell$.
It stays off $\ell$, since the midpoint of $BH$ lies strictly
inside the circle. As $D\in\ell$, the possible obstruction at $D$
is excluded with a uniform margin on the compact line portion
corresponding to $|B|\le\kappa$ for each $\kappa<q$. The same
first-exit argument as in B.V §1 therefore proves the claim.
One may take any smaller initial true $C$ motion in this argument.

The continuation still works at $B=G^-$ and for small displacements
of $B$ from there. The midpoint of $BH$ is still strictly inside
the circle because $G^-\ne H$. The positive perpendicular-bisector
intersection is unique, transverse and different from $H$. It remains
off $\ell$ and its reflected point stays off $D$. The two
disappearing-diagonal alternatives are impossible even on this
circle, by strict convexity and $G^-\ne H$. Thus the same local
rank argument puts every small further motion of $B$ on $\ell$.

But the retained $G$ goes from its incoming position $G^-$ to
$Y_H\to H$ in the terminal shell. Follow it from a slowly chosen
regular radius below $q$ to a first small displacement from $G^-$.
This supplies a nontrivial angular arc in $\ell$, a contradiction.
This proves the claim about the three-part path.

<a id="J"></a>

## J. Removing the separation assumption at the upper shell

Use Chapter G, Chapter H
and Chapter I. This is the case
where $V$ continues past $q$ and (S) holds from every level strictly
above $q$. Both petals have common limiting positions at $q$ in the
real lifts, and every regular level above $q$ has zero opening in
each petal that continues. The middle exterior gap is collapsed on
all regular levels below $q$. The selected $V$ and the upper join
position $H$ are those of Chapter G. In particular the lower parameter disk
$\mathcal D$ meets a neighborhood of $H$ only on the circle of
radius $q$ in the limit. We allow unbounded upper continuations as
in Chapter B and use (S) also in its weighted form at infinity.

Write $v$ for the outgoing position on the circle of radius $q$ of
$V$, and $u$ for that of $U$ if present. Each is the common one-sided
limit of both true walls, by the regular levels. In the original
orientation $v$ belongs to $L$ and $u$ to $K$, so these are distinct.
Use the orientation given by the odd parity in Chapter B from now on, including
in all angular calculations. The names $U,V$ remain fixed. The first
part of the retained return connection $G$ is a true $V$ wall. Write
$G^-$ for its incoming position on the circle at $q$.

### 1. Set-up

Use $P,C,A,B$ in positive order as in Chapter G, with
$$
              P=B+C-A,\qquad |C-A|=|B-A|.
$$
Let $A_0$ be a prescribed genuine point on the initial part of $G$
a small fixed displacement from $Y_H$. Use a sequence of such points
with one of these two limiting properties.

* **Interior angular position.** Its limit is on the circle $|A_0|=q$
  and is interior to a true angular interval supplied by the retained
  $G$ there.
* **Lower position.** Its limit is strictly below $q$, and from
  $Y_H$ down to $A_0$ the only limiting position at $q$ is $H$.

In both cases take the whole path $Y_H$ to $A_0$ as close as necessary
to $H$, so it stays in the neighborhood specified above. Write
$B_0=Y_L\to D$, $|D|=a<q$.

For sufficiently small generic fixed $\epsilon>0$ we claim
$$
 \#\{P\in\mathcal D,\ C\in E_H,\ A=A_0,\ B=B_0,\
                                      |P-A|\ge\epsilon\}=0.   \tag{1}
$$
All equalities of counts are modulo two. Here and below “generic”
permits deleting a countable set of values independent of the original
index. For fixed scales all counts concern sufficiently late indices.
The inequality at a compact test boundary may be made strict or weak
when roots there are excluded.

Let $\Pi$ be the true $G$ arc in the outward direction from $A_0$
through $Y_H$ to $A_*=G(q+2\eta)$ of Chapter I.
That proof gives even total degree along the top and two side edges
of the rectangle $A\in\Pi,\ C\in E_H$ with $P$ free in $\mathcal D$,
$B=B_0$. On the added segments with $C$ a join and $A$ between
$A_0$ and $Y_H$, $|C-A|$ is too small. At $A=A_*$ the restriction
$|P-A|\ge\epsilon$ loses nothing by separation above $q$, and at
$C$ a join a short $PA$ is impossible by $C=2A-B+o(1)$ and the
radial gap, since $A_0$ is close to $H$.

Fill this rectangle keeping $|P-A|\ge\epsilon$. The diagonal $CB$
has a uniform lower bound. A true $P$ boundary hit is impossible by
collapse. A $P$ cap hit is impossible since $|P-B|=|A-B|$ spans
the radial gap. Thus (1) is the degree on the additional face
$$
 A\in\Pi,\qquad C\in E_H,\quad P\in\mathcal D,\quad B=B_0,
                    \qquad |P-A|=\epsilon .                 \tag{2}
$$
In all of (2) the positions are bounded independently of the
unrestricted upper extensions. The parameter $B$ will be allowed
to move on other true arcs in this test.

### 2. Angular crossings and localization

We record the angular exclusion used throughout this argument.
For any limiting genuine point at a positive radius in a compact
annulus, its direction gives genuine angular crossings in every
neighborhood of that point, except possibly at a countable set of
directions. In fact for a singleton fiber on a graph this follows
unless the value is a local maximum or minimum of the limiting
set of angles in some open radial interval. Those values are
countable by using rational intervals in a lift. At a nonsingleton
fiber use the interval interior, with just the two end directions
excepted. Include the true terminal endpoints as needed. This
argument applies along any subsequence giving the fixed limiting
graphs, using slightly larger annuli and taking their countable
union.

If $P,A$ are distinct, nonantipodal positions on $|z|=q$, the
midpoint and perpendicularity equations put $B,C$ on their
radial bisector. If $P,A$ both have genuine angular crossings
at $q$ and $C$ has a genuine crossing of this radial line
near its limiting position, a nondegenerate solution is
impossible. Keep a true approximation to $B$ fixed. At the
limiting circles the two angular parameters of $P,A$ solve
the two midpoint equations with nonsingular derivative. After
this elimination perpendicularity reduces, with a nonzero
factor, to $\det(B,C)=0$. Thus an angular crossing of $C$
gives nonzero degree, persisting on the three genuine passages
by the usual compact boundary comparison. To see this directly,
choose a small neighborhood in which the angular elimination
works for the limiting circle parameters for every position of
$C$. Take a $C$ subpath crossing a small angular interval there
with strict signs at its ends. Use true $P,A$ passages through
angular intervals containing all the resulting solutions
strictly inside. The two midpoint faces remain excluded when
the small radial errors on these passages are flattened, and
the other faces have the strict determinant signs after the
elimination. The degree is the product of the two unit angular
passage degrees and the odd crossing count on the remaining
path. The same exclusion applies if $C$ itself is on a terminal
angular interval and $B$ is lower.

At $q$ every limiting angular position of $\mathcal D$ is
in the union of the two true $U$ intervals, by their common
point and the genuine sector description. This includes the
possible limits of the sector at the incoming and outgoing
sides. Thus every such angle except the finitely many endpoints
has genuine angular crossings. For $A$ in the first case of §1
the angular exclusion shows that (2) has no endpoint at $A_0$
for generic small $\epsilon$. Indeed the neighborhood condition
makes $P$ have limiting radius $q$. Its angle and the radial
bisector direction are prescribed by the angle of $A_0$ and
$\epsilon$ up to two choices. Avoid the finite endpoint angles
for $P$ and the countable exceptional directions for $C$. In
the lower-position case use the fixed radial gap to the disk
in this neighborhood. The same statements hold for moving
$B$ as long as it is genuine and the other diagonal and the
side are bounded below.

As $\epsilon\downarrow0$, possible limiting positions of $P=A$
in (2) are on the circle at $q$. Below $q$ use the neighborhood
condition on the small initial part of $\Pi$. Above it use (S)
on all compact annuli. The possible positions belong to the finite list
$$
          v,\quad u\ \text{if present},\quad G^-,\quad
                  \pm q D/|D| .                              \tag{3}
$$
Indeed off the first three positions, for small enough fixed
$\epsilon$ all such nearby limiting hits have $A,P$ both on
the circle exactly. For $A$ this follows by one-sided limits
of the wall. For $P$ use the one-sided limits of the closed
$U$ sector. Its incoming sector can meet the $G$ interval at
$q$ only at the incoming point of the inner wall. In the
original Chapter G lifts the outer $L$ interval is strictly above
$\alpha$, and the inner $J$ interval begins at $\alpha$ since
it contains $H$ and cannot have $\alpha$ interior. The $U$
incoming sector ends at $\alpha$. This proves the assertion
also after reflection. With $A,P$ on the circle their radial
bisector then contains $D$, giving the last two positions.

### 3. Transporting a localized degree

If (1) fails for arbitrarily small generic $\epsilon$, some $w$
in (3) has odd degree in (2) with $A$ restricted to a short angular
interval about $w$, along a sequence of such $\epsilon$. For any
smaller fixed interval about $w$ the same holds on a tail. This
uses (3) at $B_0$. At the two angular ends choose directions different
from (3) and from the finitely many terminal angular endpoints.
At these ends $A,P$ in the limit both have radius exactly $q$,
as in §2. The angle of $P$ and the line direction for $C$ are
then given up to two choices, so the same angular exclusion applies
for generic $\epsilon$. Choose a countable nested sequence of
such intervals shrinking to $w$ and impose the generic exclusions
for all endpoints at the outset.

Follow $B$ along genuine pieces from $B_0$. We allow paths of
limiting radii at most $q$ that stay a fixed positive distance
from $w$. For a sufficiently narrow interval about $w$ relative
to that distance, the localized degree remains odd. In fact
$P=A=w$ in the limit of shrinking intervals and $\epsilon$
would imply
$$
                       C=2w-B,\qquad |C|>q .                 \tag{4}
$$
The strict inequality and the separation of $B,C$ are uniform
with the stated distance bound. Thus $C$ cannot reach its
endpoints, the side and $CB$ have lower bounds, the $P$ cap is
excluded by radius and the genuine $P$ boundary by collapse.
The angular ends are excluded as above and the $A_0$ end was checked in §2. The upper $A$
end is excluded by (S). Therefore (4) puts the displayed $C$
in the limiting genuine upper set of $V$ for every such
limiting $B$. One can first fix the path and its margin, then
take nested angular intervals and sufficiently small allowed
$\epsilon$ at each stage. This reasoning applies to subpaths
and to small neighborhoods with positive clearance from $w$.

There is access from $B_0$ to the lower $G$ wall on $V$, to its
unit endpoint and through its unit arc to the corresponding $U$
wall. This follows directly for a subsequent cut and by following
the indicated return connection for the initial or modified cut.
Use the true walls also beyond any lower artificial cut. Thus
$B$ has access to each of those two full walls up to level $q$
from below, and to their terminal intervals at $q$ up to first
approach to $w$. More precisely one may follow a wall to its
first small fixed distance from $w$ whenever the wall has
positions tending to $w$ at $q$. At a fixed earlier regular
radius the selected path has limiting radii strictly smaller
than $q$. Up to the first small distance the remaining shell
has limiting radii at most $q$, by the available positions at
$q$. Taking distances to zero gives the asserted approach.
One never needs to pass through $w$.

We must have $w=v$. Indeed $w$ belongs to the terminal interval
of the very wall $G$ used for $\Pi$, by the hits in narrowing
intervals. Let $B$ approach $w$ along this same wall as just
described. Equation (4) supplies limiting $V$ positions at
strictly larger radii tending to $q$ with limit $w$. Their
one-sided limit is $v$.

### 4. Rank at the outgoing position

In a fixed neighborhood of $v$ every limiting position of
$\mathcal D$ has radius exactly $q$. The proof is the same as at
$H$, since $v$ belongs to $L$ in the original Chapter G lifts.

Take any accessible small genuine subarc of $B$ with a nontrivial
connected limit strictly off the line $Ov$. Work in a still smaller
angular chart about $v$ if needed. In such a chart $|P|=q$ in
the limit and
$$
                   |P-B|=|A-B| .                            \tag{5}
$$
The short solution near $v$ is unique and analytic as a function
of $(A,B)$, since $(v-B)\cdot Jv\ne0$. Denote it by $P(A,B)$.
For $|A|=q$ it equals $A$ itself, and on a compact chart
$$
          \big||A|-q\big|\le |P(A,B)-A|
                            \le K\big||A|-q\big| .           \tag{6}
$$
The last estimate follows by comparison with the radial projection
of $A$ and smoothness. The orientation test on the additional face
(2) fixes the side of $q$ on which $A$ lies. Indeed
$$
     |P|^2-|A|^2=2\lambda\det(B,C),\quad \lambda=|P-A|/|C-B|>0,
$$
and $C$ is close to $2v-B$. Thus in the chart $|A|-q$ has the
same nonzero sign as $\det(v,B)$.

If $G^-\ne v$, access to the angular arc from $G^-$ toward $v$
gives a nontrivial circular subarc of $B$ away from $Ov$. An
initial part of that motion suffices. Otherwise use lower
subarcs away from $Ov$ and of limiting radii strictly below $q$.
The latter exist when $G^-=v$, since $G$ must then be the outer
wall in the Chapter G orientation. Its lower connection through the
genuine unit gap leads to the other outer wall, and their incoming
positions are distinct. A connected lower set confined to the
line $Ov$ would have to stay on one ray throughout, impossible.
Any small nonzero displacement within the off-line region gives
the required true subarc.

We now explain precisely what the odd degree implies for these
subarcs. Keep the indicated sign and, in place of the face
$|P-A|=\epsilon$, use the prescribed $A$ on the genuine wall at
radius $q\pm s$ for a fixed sufficiently small $s>0$ on that side.
Here the minus side is available only if $\Pi$ extends a fixed
distance below $q$ through the neighborhood of $v$, which already
requires $G^-=v$ and the lower-position case of §1. Otherwise
the negative sign is itself impossible. For the plus side the
wall is always available above $q$.

To justify the replacement, use the part of the angular chart with
$$
  0\le\pm(|A|-q)\le s,\qquad
                     \epsilon\le |P-A|\le\epsilon_0
$$
where $\epsilon_0$ is small enough to use (5)–(6), $Ks<\epsilon_0/2$
and $\epsilon\ll s$. All hits of (2) in the chart are included by
(6) and the sign. For any small fixed $s$ one may first choose
such an $\epsilon$ carrying the odd count of §3. At radius $q$
or at the outer $|P-A|$ cutoff the faces are empty by (6). At
the angular ends only radius $q$ can occur for the displayed
range if $s$ is sufficiently small since off that circle the one-sided
limit on the chosen side is $v$. The order and disk exclusions
of §3 apply since $|P-A|$ is bounded away from zero. The segment
of $\Pi$ in this chart has no terminal face here except the
indicated radial cut. If $A_0$ is an interior circle position
use (6), and otherwise take $s$ smaller than its radial gap.
Thus the degree at the prescribed $A$ is odd.

Consequently at every such $s$ and throughout a small independent
true motion of $B$ there are limiting positions with
$$
               A+P(A,B)-B=C
$$
in the limiting $V$ graph. This holds on a nontrivial upper or
lower true motion of $A$ as well, for instance on the true wall
between radial displacements $s/2$ and $s$. For each such pair
of cuts the whole intervening connected graph is meant, including
angular intervals. This follows by the same fixed-$A$ degree
comparison along the true wall, since (6) excludes both short
cutoffs throughout and the chart has fixed margins there.

Apply the rank lemma of Chapter R §2 with $P$ as the prescribed
circle vertex, $A$ its opposite and $B$ the ordinary adjacent input.
The output is $C$. In the notation of that lemma these are,
respectively, its circular $C$, opposite $B$, ordinary $A$ and
output $P$. The partial determinant exclusions there hold with
$|A|>q$ as well as with $|A|<q$ in the present notation. The
angular transversality follows from (5), and the two reflected
circles used for uniqueness are distinct since $|A|\ne q$.
We conclude that the lower motion of $B$ lies in a straight
line $\ell$, and the motion of $A$ lies in the circle reflected
from $|P|=q$ across $\ell$. The line is fixed by any nontrivial
portion of the lower input, hence the same for all sufficiently
small $s$. Its reflection fixes $v$ by letting $s\downarrow0$,
so $v\in\ell$.

In particular the circular lower motion when $G^-\ne v$ is
impossible. Suppose therefore $G^-=v$. Take the lower connected
set from the two outer walls and their true unit gap, over all
radii strictly below $q$. It contains off-line points as shown
above. Each off-line part lies on a line through $v$, the same
for all subarcs giving the same sign in (6), since the prescribed
$A$ motions on that side are identical and determine their
reflection line uniquely. By continuity no off-line portion
can run into $Ov$ at a radius strictly below $q$. Indeed the
at most two resulting lines meet $Ov$ only at $v$. The full
lower connected set is therefore on one such line, with a
constant sign off $Ov$. This includes its limit at $v$.

For the minus sign the prescribed $A$ lies on this very lower
line and also on its reflected circle, impossible for a
nontrivial motion. For the plus sign use (4) with lower $B$
tending to $v$. The resulting $C=2v-B$ belong to the same
line $\ell$ and lie strictly above $q$ with radii tending to
$q$. We may take regular radii for these $C$, since a
nontrivial lower line interval ending at $v$ yields a whole
interval of reflected radii. At those regular radii the genuine
$V$ limiting positions on both walls coincide, hence belong
also to the upper motion of $A$ on the reflected circle, again
impossible. This proves (1).

<a id="K"></a>

## K. End of the two-petal argument

Use Chapter J, which includes
the standing assumptions for this remaining case. Keep the orientation
given by the odd count. Scale and rotate so that $q=1$, $H=1$ in
complex coordinates. The point $1$ here is the upper limiting
position. The core circle has smaller radius in these units.
All arguments with angles close to zero use the local lift there.
The disk $\mathcal D$ has limiting positions of radius exactly one
in a fixed neighborhood of $1$. Its boundary away from the lower
cap is genuine.

For $A_0$ as in §1 of Chapter J and the same equations
as there we have
$$
     \#\{P\in K_L,\ C\in E_H,\ A=A_0,\ B\in G\}=1 .             \tag{1}
$$
Indeed start with Chapter G (1) and move $A$ on the genuine retained
connection to $A_0$, staying sufficiently close to $1$. The side
is bounded below by $|P-C|$ spanning the radial gap. The $C$
endpoints and the $B$ endpoints are impossible by the small
upper displacement or the short lower cap. At a $P$ endpoint
a true hit cannot have $P=A$ in the limit by the radial gap.
If $C=B$ in the limit, $|C|=|B|=1$ and $P=2C-A$ has radius
at least $2-|A|\ge1$, impossible. There are no order or zero
diagonal exits.

### 1. The retained return wall has no terminal angular motion

Suppose first the retained $G$ has just the position $1$ at the
limiting upper radius. Take any sufficiently close limiting
position $A_0$ on the initial wall of $G$ at radius strictly
below one. It is a lower position in Chapter J. The
motion to such a point stays near $1$ by the singleton assumption,
including when a position is in an exceptional fiber.

Keep $B$ after the prescribed $A_0$ on $G$ in (1). This loses
nothing, since earlier contacts are too close to $A_0$.
Fill $P$ over $\mathcal D$. The radius of $C$ is at least
$1-o(1)$ and that of any such $B$ is at most $|A_0|+o(1)<1$
in the limit. Thus $CB$ cannot vanish, and $PA$ is bounded
below by the local disk condition. Genuine $P$ exits are
impossible. At $B=Y_L$ the degree is even by (1) of the
terminal barrier. At $B=A_0$ the side is zero, impossible.
There must therefore be a limiting solution at a $C$ endpoint,
so $C=1$ and $P$ is on the unit circle near $1$.

Write $A_0=1+x+iy$, $d=|A_0-1|$ and $c=\sqrt{1-d^2/4}$.
Then $x<-d^2/2$. By positive orientation,
$$
              P-1=-d^2/2-i d c,\qquad B=A_0+P-1 .           \tag{2}
$$
Indeed $A_0$ is to the left of the directed line from
$P$ to $C$, so $\det(C-P,A_0-C)>0$.
For the displayed choice this determinant is $d^2y/2-dcx>0$
since $|y|<dc$, whereas the other choice gives a negative
value. The order condition on $B$ implies
$$
        0\ge |B|^2-|A_0|^2=-x d^2-2ydc ,
$$
so $y>0$. But now $B$ is another limiting point on this
same initial wall at radius strictly below one, arbitrarily
near $1$ as $A_0$ is taken close to $1$, and its imaginary
part $y-dc$ is negative. Applying the same conclusion to $B$
gives a contradiction.

### 2. A nontrivial retained terminal interval

Suppose now that the retained $G$ has a nontrivial limiting
terminal interval at one. We shall take $A_0$ in the interior
of a small angular passage on this wall adjacent to the angle
zero. Its angular displacement can be made as small as needed
relative to any fixed small $\delta>0$. We can reach it from
$Y_H$ on a genuine path with arbitrarily small displacement
as $\delta\downarrow0$. Indeed follow the retained $G$ to a
first displacement on the terminal arc and use a crossing
of an intermediate angular interval. One can first fix a small
terminal angular displacement in a limiting passage, then
extract the corresponding true passage in a vanishing shell.
When a fixed sign of this motion is needed below, the entire
limiting interval lies on that side of zero.

Take $\epsilon\ll\delta$ as in Chapter J. In (1) fill
$P$ over $\mathcal D$ and impose
$$
          |C-A_0|\ge\delta,\qquad |P-A_0|\ge\epsilon .
$$
At the lower cap both restrictions hold with margins. At
$B=Y_L$ the degree is even by Chapter J. Neither
a $C$ endpoint nor $B=Y_H$ can occur. The genuine $P$ exits
have even degree by Chapter H §1. Indeed a disappearing
$PA$ is excluded here and a disappearing $CB$ would keep
$|P-A|$ at least $2\delta-o(1)$. An exact $CB$ coincidence
could occur only at $B=C=Y_H$ which fails the side test.

On the extra face $|P-A_0|=\epsilon$ the limiting $P$ has
radius one by the neighborhood condition. Thus $B,C$ are on
its radial bisector with $A_0$. The angular exclusion of the
terminal barrier applies for generic $\epsilon$ since $A_0$
is interior to a true angular passage, $P$ avoids finitely many
angular endpoints and $C$ avoids the countably many exceptional
directions. It applies for all sides bounded below by $\delta$
at once, and indeed for any fixed positive lower bound much
larger than $\epsilon$. We obtain odd degree
$$
       \#\{P\in\mathcal D,\ C\in E_H,\ A=A_0,\ B\in G,\
                |C-A|=\delta,\ |P-A|\ge\epsilon\}=1 .        \tag{3}
$$
The small side implies $P$ has limiting radius one. A short
$CB$ is impossible here since it would give $|B|=|C|=1$,
$P=2C-A$ with $|P|=|A|=1$ and $|C-A|=\delta$, a
contradiction. This observation will also apply for genuine
small displacements of $A$ within the terminal interval.

If $G^-\ne1$, then for all small $\delta$ the limiting $B$
also has radius one by the incoming angle. Since $A,P$ are
opposite vertices on that circle near $1$ and distinct,
their radial bisector puts $C$ strictly inside it, impossible.
If $v\ne1$, then instead $C$ must have limiting radius one
by the outgoing angle. In this case (3) remains odd with
$A=Y_H$ and the last restriction removed. Indeed first
$|P-A|$ is bounded below at the prescribed positive side
since $A,C$ have distinct limiting positions on the circle
and $|B|\le1+o(1)$. The same condition holds as $A$ moves
back to $Y_H$, choosing its path sufficiently small relative
to $\delta$. No endpoint can occur. Hence we have Chapter G (3) for
every sufficiently small $\delta$, with the small motion of
$A$ there also available by the same compact exclusions.
The forced incoming graph and derivative contradiction of Chapter G
§3 apply.

It remains that
$$
                          G^-=v=1 .
$$
In particular $G$ is the outer wall in the original Chapter G lifts,
since $H$ belongs to $L$ and is strictly above $\alpha$. There
was no reflection of $V$ in the odd-count selection. The
limiting retained interval of $G$ is on one side of zero
because its incoming angle cannot be interior to a fiber.
The limiting positions of $\mathcal D$ near $1$ have angles
at most zero. Indeed the terminal $K$ interval misses $1$,
and the terminal $I$ interval contains $\alpha<0$ in these
local lifts and cannot have the incoming angle zero in its
interior. Here choose a global rotation of the lifts so that
$H$ has angle zero and the connected terminal union has
length at most $3\pi/2$.

### 3. Return motion below zero

If the retained interval extends to the negative side, use
$A_0$ at a fixed angle $-d<0$, $d\ll\delta$. Lower the
prescribed side in (3) to a sufficiently small fixed
$\delta'\ll d$, choosing $\epsilon\ll\delta'$ generically.
The extra face $|P-A|=\epsilon$ remains excluded by the same
angular test. A $B=Y_H$ exit is impossible because a limiting
$B$ on the unit circle would put $C$ strictly inside. A $C$
endpoint would require a limiting contact $C=1$. The order
$P,C,A,B$ for these three nearby contacts on the unit circle
requires the angle of $A$ to be strictly greater than zero,
impossible. All genuine exits remain excluded by collapse and
the two diagonal bounds.

At side $\delta'$ both $B,C$ must have limiting radius one,
since strictly lower or higher positions near the terminal
circle have angles close to zero by $G^-=v=1$, whereas all
contacts here are arbitrarily close to a fixed position
of angle $-d$. Four positions on the same unit circle cannot
make a small positive rhombus. This contradicts (3).

### 4. Return motion above zero

Finally assume the retained terminal interval extends to
the positive side. Fix $\delta$ sufficiently small relative
to this interval and take $0<d\ll\delta$. Use a genuine
angular passage in the terminal shell from angle $d$ to
$3\delta$ staying between those values, with the initial
position $A_0$ at $d$. Such a passage occurs between the
last crossing of $d$ before a first visit to $3\delta$
and that visit. Before $A_0$ the path from $Y_H$ stays
within angular displacement $3\delta+o(1)$ by the one-sided
limiting interval and the first visit. This suffices in (1),
since the displacement required there depends just on the
fixed radial gap. The high-exit comparison in §2 needs only
the initial displacement $d$ of the prescribed point relative
to $\delta$. In returning to $Y_H$ for (2) of the high-exit
lemma, this larger motion is harmless since it uses fixed
angular and radial margins there.

Keep side $\delta$ and move $A$ along this genuine angular
passage. Since every limiting $P$ here has angle at most
zero we may omit the last restriction in (3) throughout.
At the end there is no possible $P$ since $|P-A|\le2\delta$.
A $B=Y_H$ exit is again impossible, and genuine exits are
excluded as before. Thus the two $C$ endpoints have odd
total degree.

In fact each has even degree. At one of these endpoints keep
$A$ variable on the prescribed passage, with $B\in G$ and
$P\in\mathcal D$, and keep side $\delta$. Move $C$ on its
own genuine wall from that endpoint to a first visit to
a much smaller angular displacement $\gamma$, where
$0<|\gamma|\ll d$. For $C=Y_H$ use the positive displacement
on the retained return wall. For $C=X_H$ use the negative
one on the retained outward wall. This latter passage exists
since its incoming angle is $\alpha<0$, and the limit of
the path from $X_H$ toward that incoming angle cannot pass
above zero, by the incoming-angle test at zero. Both motions
are thus in the terminal shell and stay as close to angle
zero as desired.

Throughout this comparison $P,C,A$ have limiting radius one,
with $C$ strictly between $P$ and $A$ in positive order.
There is no degeneracy, since $|C-A|=\delta$, $|B|\le1+o(1)$
and the same circle bounds apply. The $A$ endpoints are
excluded by size and the $B$ endpoints by the radial
bisector relation and the lower radial gap. Genuine exits
of $P$ are impossible. Yet at the displaced angle the limiting
positions would be
$$
 \arg A=\gamma+\beta,\qquad \arg P=\gamma-\beta,\qquad
        B=(2\cos\beta-1)e^{i\gamma},\quad
                  \beta=2\arcsin(\delta/2).
$$
The $A$ and $C$ positions are interior to genuine angular
intervals. Choose $\gamma$ to avoid the finitely many angular
endpoints for $P$. If this position of $P$ occurs, it too
has a genuine angular crossing by the terminal sector
description. The angular exclusion of Chapter J
now gives a genuine rhombus of positive limiting area,
impossible. Hence the displaced endpoint has zero degree
in each comparison. This contradicts the odd sum, completing
the argument.

<a id="M"></a>

## M. Separation across an exterior gap

Let two genuine polar walls $F(t)=te^{if(t)},G(t)=te^{ig(t)}$
start at radius one, ordered by $0<g-f<2\pi$ on their common
open range. Their terminal levels may differ. They have the
genuine positive unit arc from $F(1)$ to $G(1)$ across this gap.
In a collapse suppose some fixed regular level $b>1$ has distinct
limiting positions. We prove the full physical fibers of the walls
are disjoint at all finite levels above $b$, irrespective of any
gaps or contacts below $b$.

No finite approach in the lift $g-f\to2\pi$ is possible, by
Chapter A §1 applied to the complementary lifts $g,f+2\pi$.
Other nonzero multiples are excluded by comparing the longer
arm to the lesser radius and using the one-arm angular bound.
Suppose then that the two walls have a real contact at some
finite $R>b$. Take graph limits up to the approaching pair
or a common larger level. Set
$$
      a=\inf\{t\in(1,R):t\text{ regular and } f(t)<g(t)\}.
$$
There are separated regular levels $b_n\downarrow a$.
The walls agree in the limiting lifts at every regular level
between one and $a$.

### 1. A genuine lower count

Fix one $b_n$. There is a first physical meeting of the limiting
graphs after it, at a level $R'\le R$ strictly above $b_n$.
This is a real meeting by the preceding exclusion. Make just
one cap there using Chapter A §§2–3 with the symmetric rule
in A §9, on the two terminal wall portions from a fixed level
just below $b_n$. To recall, trim both walls to a common
angle between their incoming values. Minimize the smaller
of the two radii at separation $\sigma$, retain the walls
to the joins and use the short polar cap there. The plateau
selection of A §3 works for both assignments by the two
squared-radius inequalities in the first paragraph of A §9.
We obtain evenness separately at each small side cutoff in
positive order $P,C,A,B$ with $P$ on the cap, $B$ on $F$,
$C$ on $G$ and $A$ earlier on either wall in outward order.
We use no marks. The proof and the construction use angle
order only up to the lesser radius of a tested pair. The
genuine portions below the local test remain unaltered.

With the given unit base this is a positive Jordan loop
containing a point $D$ of uniform clearance in the open sector
at a regular level strictly between $b_n$ and $R'$. Indeed the
limiting positions are distinct and single at that level.
Take the odd diagonal incidence count about $D$ on positive
cyclic rhombi above a slowly vanishing side cutoff much larger
than the cap. The regularizations and boundary conventions are
as in Chapter A and the incidence theorem.

For any fixed positive lower bound on side, label a genuine
placement $P,C,A,B$ with $P$ the farther end of the longer
diagonal. Then $B,C$ coalesce at some limiting radius $r$,
and $P$ is strictly higher by the squared-radius identity.
The arc from $C$ through $A$ to $B$ stays at radii at most
$r+o(1)$ since the other arc contains the single higher
excursion of the radial profile. Thus $P$ is uniquely highest.
There is no limiting solution at $r=b_n$ since the two lower
neighbors would be on a single wall with the intervening
arc trapped at its singleton position. Divide the family at
$(|B|+|C|)/2=b_n$ without an interface. Above this level the
arc through $A$ is on a single wall by compact separation at
all $b_n\le r<R'$. Give it the bit $H=0$ on $F$ and $H=1$
on $G$. Below it assign instead $H=0$ if $P$ is on $F$ and
one if $P$ is on $G$. All assertions persist above a common
slow cutoff.

On a cap placement name the cap vertex $P$. It is unique by
the cutoff and agrees with the genuine label at a join. Use
$x(z)$ for its scalar projection in the direction of the
limiting cap point. Both neighbors have smaller projections
than $P$ since the whole loop lies in the disk of radius
$R'+o(1)$, with the test first made at any positive fixed
side. Thus $x(A)<x(B),x(C)$ by the midpoint identity. The
set of parameters minimizing $x$ on the arc $C$ through $A$
to $B$ is locally constant since endpoint changes affect
only neighborhoods strictly above that minimum. Give the
cap bit value one if all these minimizers lie on $G$ above
$b_n$ and zero otherwise. This agrees at each upper join.
At a lower join the cap bit is zero, so exactly the lower
joins on $G$ change the bit.

For a positive arc from $X$ to $Y$ let $K_{XY}$ denote its
winding at $D$ with the return segment. At each cutoff end
$$
                         K_{AP}+K_{BC}=1+H\pmod2
$$
apart from separately even classes. Here are the checks.

* At low genuine ends the whole arc $C$ through $A$ to $B$
  lies below $D$ by a radial gap, giving $K_{BC}=1$. For
  $P$ on $F$ the arc $A$ to $P$ likewise lies below $D$ by
  the radial profile. For $P$ on $G$ use its complement.
* At high genuine ends the arc $C$ through $A$ to $B$ is
  on one wall in a vanishing shell. With its short return
  it has zero winding by the angular bound and clearance
  at $D$. For $A$ on $F$ the same proof gives $K_{AP}=0$,
  using the shell through the cap if $P$ is on $G$ since that
  approach between walls is possible only at $R'$. Reflect
  for $A$ on $G$. The whole shell through the cap is still
  close to a proper circular arc by the angular test.
* At cap ends with both neighbors on one wall the same shell
  proof applies. At mixed ends $B$ is on $F$, $C$ on $G$,
  $K_{BC}=0$ and $K_{AP}$ depends just on the wall of $A$.
  Each assignment has even count also after fixing $H$.
  Indeed throughout the small-side homotopy of A §3 the
  complementary arc contains the base, while the endpoints
  near the cap have projection tending to $R'>1$. The
  minimizing parameter set stays locally constant.

The sum $K_{AP}+K_{BC}$ changes at incidences, so the lower
join count on $G$ is odd. Using instead the cap bit zero
when all minimizers lie on $F$ above $b_n$ and one otherwise
shows the same for the other lower join.

Thus for every prescribed genuine $P$ at a fixed limiting
radius strictly above $b_n$ there is odd unmarked degree of
positive rhombi $P,C,A,B$ with $C,A,B$ in order on the lower
arc $L$ from $G(b_n)$ through the base to $F(b_n)$. Indeed
at the join all lower hits and precisely those hits give this
count, by the absence of the interface. Move $P$ up or down
its own genuine wall with a fixed radial gap above $b_n$,
including beyond the auxiliary cut. The side stays positive,
and $B,C$ coalescing at a lower endpoint would trap $A$ at
the same position by singleton separation there. This proves
the assertion for each $b_n$, even when there are arbitrarily
many intervening meetings above it.

### 2. The case $a=1$

Suppose $a=1$ and use $b=b_n\downarrow1$ and take a slow diagonal sequence so the whole lower arc lies in a vanishing shell. More precisely one can first prescribe the limiting outer position, then take the indices sufficiently late at each fixed level for the preceding comparisons. Extract the limits
$$
                   f(b)\to f_0,\qquad g(b)\to g_0,
         \qquad 0\le w=g_0-f_0\le2\pi
$$
of the upper wall lifts. Use common subsequences of levels independent of the chosen outer position. The real angular range along the true lower path $L$ tends to a closed interval $I$ of length at most $3\pi/2$ by the four-angle test. Use a continuous lift on the path itself, so a choice of base may shift one of its end angles by a full turn relative to the upper lifts. Every closed interval strictly inside $I$ gives genuine angular passages near radius one. These limits can all be fixed before the slow choice of indices by first extracting the lower arc ranges at each of the countably many levels.



For $p>1$ the fixed-position count gives limiting positions
$$
              A\to X,\qquad B,C\to Y,\qquad
              |X|=|Y|=1,\qquad P=2Y-X.
$$
In particular $R\le3$. For $1<p<3$, write $\gamma=\arg P$. We prove
$$
  \gamma\equiv f_0+\zeta(p)\ \text{or}\ g_0-\zeta(p)\pmod{2\pi},
         \qquad \cos\zeta(p)=\frac{p^2+3}{4p},
         \qquad 0<\zeta(p)\le\pi/6.                           \tag{1}
$$

There are two possible angles of $Y$, namely $\gamma\pm\zeta(p)$. Consider the minus choice, with angle $\beta$ in the lifted interval $I$. If this lift does not exist there are no roots of this type. The target $\alpha$ of $X=2Y-P$ is likewise unique in $I$ if present, and $\alpha\ne\beta$. Positivity here is equivalent to $|B|>|C|$. Indeed for $e=(P-A)/|P-A|$, $m=(P+A)/2$, the sign of $\det(e,m)$ tends to the sign of $\det(P,Y)$, which is negative. Thus $B=m-qJe$ and $C=m+qJe$ for $q>0$ exactly when $|B|>|C|$. In particular $B$ is on the outward $F$ wall.

Suppose $\beta\not\equiv f_0$ modulo $2\pi$. Use the equations
$$
        A+P=B+C,\qquad |P-B|^2=|P-C|^2                         \tag{2}
$$
on small angular neighborhoods of the three targets, with $C,A,B$ in order and $|C|<|B|$ on the **original parameters**. Freeze all three lower radii to one by linear interpolation. This is a degree homotopy. At the limiting frozen targets the three-angle derivative is invertible. Its first two rows have columns $JX,-JY,-JY$, and the last row has zero followed by nonzero opposite entries, since $P,Y$ are noncollinear. Thus small angular windows isolate the target and their faces remain free. The order faces are excluded by the distinct angles of $X,Y$. At the equal-radii face the moving radii are equal too, so the distance equation implies equal angles near $\beta$ by strict angular monotonicity of distance to $P$ there. This violates injectivity of the original positions at equal original radii unless $B,C$ coincide in parameter, which would trap $A$. The end $B=F(b)$ is excluded by the hypothesis on $\beta$, and the end $C=G(b)$ by the radius inequality.

At the frozen test one can shift the two target angles arbitrarily slightly to regular values, keeping the same target for $B,C$. Equivalently use the local inverse of the three-angle map to compute the degree by the angles themselves. Take ordinary transverse angular crossings after arbitrarily small polygonal approximation of the lifts preserving their order at equal radii. This is allowed by the strict boundary exclusions at each fixed index.

For each crossing by $B$ at $\beta$, the permitted earlier portion for $C$ goes from $G(|B|)$ through the base to $B$. The point $A$ must also be in this portion because it occurs between $C$ and $B$. The angular lift starts at some $s\ne\beta$ by disjointness at level $|B|$, and ends at $\beta$. At every crossing of $\alpha$ by $A$ the number of preceding $\beta$ crossings by $C$ is odd if and only if $\beta$ is strictly between $s$ and $\alpha$. But the number of $A$ crossings is odd only if $\alpha$ is strictly between $s$ and $\beta$. These two conditions are incompatible. Here one can avoid any equality $s=\alpha$ in the regular choice of the two targets. Thus the total contribution for each $B$ is even.

This proves that the minus choice cannot contribute oddly unless $\gamma\equiv f_0+\zeta(p)$. Reflection with reversal of order gives the plus choice in (1). This derivation treats both possible base orientations identically.

### 3. The forced circles

The two upper angular fibers are singletons at every radius in $(1,R)$, since each is an interval satisfying (1). They are continuous there by closed-graph compactness, with uniform convergence of the genuine lifts on compact subintervals. The same argument applies at $R$ if $R<3$, using the genuine upper positions in the approaching pair. Their limiting initial angles at one are $f_0,g_0$.

If $w=0$ or $2\pi$, the two alternatives are distinct modulo $2\pi$ throughout $(1,3)$. The two walls must use different ones since separated regular levels occur arbitrarily close to one and the alternatives never meet in that interval. This forces $R=3$ and together they run around the circle of radius one centered at $2e^{if_0}$, apart from its two radial extremes. This follows directly from (1). A square on that circle avoiding the two extremes persists as a rhombus on the actual paths by the four-angular-crossing argument about its center, using sufficiently small disjoint angular windows around that square.

If $0<w<2\pi$, until the first meeting of the alternatives the two upper lifts must be
$$
                        f_0+\zeta(p),\qquad g_0-\zeta(p).
$$
There must be a meeting at some $1<p<3$ at or below $R$. This is immediate when $R<3$. Otherwise suppose $R=3$ and there is no such meeting. The upper terminal fiber union contains the whole lifted interval $[f_0,g_0]$, because the two limiting branches approach those two angles and their angular intervals at the top meet in these real lifts. Every angle there is approached by genuine positions. At $p=3$ the fixed-position count forces $Y=e^{i\gamma}$ and $X=-Y$ for each such $\gamma$. Thus the physical projection of $I$ contains that interval and all its antipodes. Since $I$ has length less than $2\pi$, after translating it by a full-turn multiple it contains either $[f_0-\pi,g_0]$ or $[f_0,g_0+\pi]$. Indeed a connected angular interval has a unique continuous lift into $I$ whenever it fits there, and the two lifts differ by an odd multiple of $\pi$.

In the first case take $p<3$ close to three and $\gamma=f_0+\zeta(p)$. Then
$$
         \gamma-\pi,\quad\gamma-\theta,\quad\gamma+\theta,
                  \qquad \cos\theta=(p-1)/2
$$
lie strictly inside $I$. These three unit positions and $p e^{i\gamma}$ form a stable rhombus. The derivative of (2) in the three lower angles is invertible, as is seen after rotating $\gamma$ to zero using $\sin\theta\ne0$. The three actual angular passages in the vanishing lower shell have odd degree in those windows, a contradiction. Reflect in the second case.

Finally at a first meeting $0<w\le\pi/3$. The lower interval $I$ contains the short arc between $f_0$ and $g_0$ modulo full turns, since the complementary arc has length at least $5\pi/3$. Rotate the midpoint of these angles to zero and set $\eta=w/2$. The two upper positions $(x,\pm y)$ up to this meeting satisfy
$$
        x=2\cos\eta-\cos(\eta+\omega),\qquad
        y=2\sin\eta-\sin(\eta+\omega),
$$
where $\omega$ increases from zero to the first value with $y=0$. Their common radius increases in the open interval since its square is $5-4\cos\omega$. Also $x$ increases and $y$ decreases there. The two lower unit positions $(x_0,\pm y)$, $x_0=\sqrt{1-y^2}$, lie strictly inside the available lower angular interval. These four positions form a square when $x-x_0-2y=0$. The expression starts negative and ends positive, with derivative $x'+(y/x_0-2)y'>0$ in the interior. Equality of the two vertical side vectors has invertible derivative in the two independent lower angles, because the two lower tangents are nonparallel. After eliminating those two equations the side-length test is the preceding transverse one in $\omega$. The upper walls converge uniformly near this level, and the two lower angular passages have odd degree. Thus the square persists as genuine rhombi of positive limiting area, the final contradiction.

### 4. Continuing the two short contacts when $a>1$

At all regular levels below $a$ the two limiting angles coincide,
so there is a common incoming angle at $a$. At each radius
strictly between one and $a$ their two angular intervals overlap
by their common one-sided values. Let $I(t)$ be the union of these
two lifted intervals at $t$ and $J(t)$ their intersection. Denote by $E$ the closed
limiting union of the wall images and by $E_0$ its part of
radius at most $a$. Near $a$ all relevant lifts are in one
chart, since the terminal intervals contain the same incoming
angle and have total length at most $3\pi/2$. At any $t<a$
near that level only one boundary position occurs if $t$ is
regular. No openness of the interval immediately above $a$
is assumed. We use the separated regular levels $b_n\downarrow a$
of §1 and write $f_0,g_0$ for the one-sided limits from above.
For later use define
$$
                  \cos\zeta_a(p)=\frac{p^2+3a^2}{4ap},
                      \qquad 0<\zeta_a(p)\le\pi/6
                       \quad(a<p<3a).
$$

At a genuine upper position $P$ with a fixed radial gap above
$a$, use the true lower arc $L$ from §1 at $b_n$. Write $C<B$
for two parameters in its order. Put
$$
 \begin{split}
   &\Phi=|P-B|^2-|P-C|^2,\quad q=|B-C|/2,\quad X=B+C-P,\\
   &W=\operatorname{wind}((C\text{ to }B\text{ on }L)\cup[B,C],X).
 \end{split}                                                 \tag{10}
$$
Write $p=|P|$, $u=|B|$, $v=|C|$. On $\Phi=0$ use
$m=(B+C)/2$, $h=|P-m|$, $e=(P-m)/h$, $m=xe+yJe$, with
$J$ a positive quarter-turn. Select positive orientation
$B=m-qJe,\ C=m+qJe$. The chord misses $X$ by $h$, bounded
below by the radial gap. Whenever $W\ne0$ or $X$ is on the
ordered subarc,
$$
 \begin{split}
    & |X|\le\max(u,v),\quad x=(p^2-|X|^2)/(4h)\ge c>0,\\
    & v^2-u^2=4qy,\quad \det(B,C)=2qx,\\
    & \det(B,P)=q(x+h)-hy,\quad\det(C,P)=-q(x+h)-hy,\\
    & 2P\cdot B=p^2+P\cdot X+(u^2-v^2)/2 .
 \end{split}                                                   \tag{11}
$$
The first bound is the disk bound by radial order. The
larger-radius contact has strictly positive dot product
with $P$. In what follows use only the condition that $W$
is odd, without any further status relative to an interior
domain.

Choose $q_j\to0$ with $M_j=o(q_j^3)$. At each stage $b_n$
first choose the range of small positive levels $q_j$, then
take indices sufficiently late for this estimate and for errors
$o(q_j^3)$ in graph approximation on each
relevant compact positive annulus. We exclude exits at the endpoints
of $L$ for $q\le q_j$ with $W\ne0$ or an ordered-subarc
crossing. At every fixed sufficiently late $b_n$ the two arms
are physically separated there, and a same-arm pair approaching
an endpoint traps the intervening arc at that singleton, away
from $X$. All these requirements can be combined with any
further finite accuracy requirements at a stage.

The degree of $(\Phi,q)$ at $(0,q_j)$ with $W$ odd is odd.
Indeed along $\Phi=0$ up to this level, the winding changes
by one modulo two at each transverse crossing of $X$ with
the ordered subarc, exactly the count of §1. Near the parameter
diagonal at a fixed index the ordered arc shrinks and the winding
is zero. All claims can be read as boundary parity on the
compact test away from this diagonal, varying the two genuine
contacts and $P$ for regularity and the third lower contact
independently at a crossing. On $q\ge q_j$ no meeting of $X$
with the genuine boundary is possible, since $2hq>M_j$.
Thus $W$ persists there. Continuing the odd degree past the
diameter forces an endpoint exit for every outer position.
At a $B$ exit use $u=b_n\ge v$ to obtain $\det(B,P)\ge cq$
by (11), and at a $C$ exit similarly $\det(C,P)\le-cq$.

**Localization from winding.** At a limit with $q\to0$,
$B,C\to Y$ of radius $s$ near $a$, we have
$|X_*|\le s$ and, whenever $|X_*|$ is near $a$, $X_*\in E_0$.
In fact for $|X_*|=s$ the outward ray from $X$ has to hit
the subarc since it misses the short chord near $Y$ by the
fixed radial gap. This supplies the limiting position. If
$|X_*|<s$ and both contacts are on one wall, its subarc and
the short chord stay in a vanishing radial shell with zero
winding at zero and hence at $X$. Thus they are on different
walls and their lifts are close by the exclusion of the
$2\pi$ gap.

More generally in this last situation, if
$|X|<\min(u,v)$ and $x>0$, nonzero winding places $X$ in the
actual sector between the two walls at its radius whenever
that radius is above one. Complete the lower portion at a
higher radius by an increasing circular arc from $F$ to $G$.
The complementary arc $B$ to $C$ with its return chord has
zero winding at zero by the lifts. The arc misses the segment
from zero to $X$ by radius, and its chord misses the segment
by projection on $e$, since the chord has projection $x$
and $X$ has projection $x-h$. Thus the full loop has nonzero
winding at $X$. At strictly lower limiting radii near $a$
every position of this sector belongs to $E_0$, since the
two intervals overlap. This proves the localization and
applies also at fixed positive $q$. For a same-wall pair
with close lifts and $|X|<\min(u,v)$ the analogous ray and
chord comparison on its own subarc gives zero winding.

Two uses when $|X|$ need not be below both radii are worth
making explicit. Near a terminal angle separated from the
incoming angle, if $B,C$ are in a small angular neighborhood
there and $X$ is also near that same position, $|X|$ cannot
be strictly below $a$ in a limit unless it lies in $E_0$.
More precisely, with the graph errors $o(\varepsilon)$ and
the neighbors at levels $\le a+\varepsilon$, all three
radii in that neighborhood are at least $a-o(\varepsilon)$.
For the neighbors this follows by the incoming limit and graph
approximation. If $X$ lay lower by a fixed multiple of
$\varepsilon$, use the preceding sector comparison and
the same incoming limit. Every intervening level near that
angle is excluded below $a$ by the same graph accuracy.

Second, when both one-sided limits on both walls at $a$ agree
in angle, allow the lower path to extend to a fixed radius
slightly above $a$. In a small neighborhood of an angular
position at $a$ separated from this common angle, a limiting
$X$ with $B,C$ near the common angle must have radius exactly
$a$. For a larger limiting radius the outward radial ray misses
the chord and subarc by the outgoing limit. For a smaller
radius the ray segment from zero to $X$ misses the high
portion above the smaller neighboring radius, and the chord
near the common angle. If the neighbors are on the same wall
use its shell near $a$. Otherwise use the complementary arc
above the lower neighbor, its zero winding and the sector
description, impossible at this angular distance by the
incoming limit. Here one first takes all neighborhoods and
the extra extension small relative to the angular separation.

### 5. An outer position whose count comes from below $a$

Rotate the common incoming angle at $a$ to zero and put $Z=(a,0)$.
The goal is a limiting position $P_*=p_* e^{i\gamma_*}$ on
either arm with $p_*>a$ arbitrarily close to $a$ and
$\gamma_*>0$, after reflection if needed, having these properties.

1. Over genuine positions approximating $P_*$ the degree of §4
   restricted to the shorter lower arc from $G(t_G)$ to $F(t_F)$
   is odd at $q_j$ whenever the two cut radii approach the same
   fixed $t<a$ sufficiently close to $a$.
2. At such a fixed cut there is no endpoint exit over $P_*$
   for $q_j\le q\le q_0$, with $q_0>0$ sufficiently small.

The lower arc in these statements always goes through the genuine
base. The choice of late indices can depend on the cuts.
For $q\to0$ at the upper levels under discussion we have $B,C\to Y$ and
$$
               X_*=2Y-P_*\in E_0,\qquad |X_*|\le |Y|.         \tag{13}
$$
We will exclude $|Y|<a$ sufficiently close to $a$, giving the
second property, and show that the localized degree at $|Y|=a$
is even. This gives the first by excision.

**An outgoing angle differs from zero.** By reflection we may
assume $g_0=\xi>0$. Take a regular upper position on $G$ with
$p_*$ close to $a$, so $P_*$ is near $Z_G=a e^{i\xi}$.
Then $|2Z-P_*|>a$ with a fixed margin, excluding (13) at
radii strictly below $a$ close to it by the incoming limit.
If $|Y|=a$, both $Y$ and $X_*$ are near $Z_G$ by strict
convexity of the disk. Hence $|X_*|=a$ too by the incoming
limit. Isolate these roots by requiring all three lower
positions near $Z_G$. For sufficiently small $q\ge q_j$
there are no boundary roots of the localization by compactness
as $q\to0$. At any sufficiently small **fixed** positive $q$
there are no limiting roots there. All three lower radii
would be $a$, forcing $y=0$ and
$|X_*|=|2\sqrt{a^2-q^2}-p_*|<a$.

If the localized degree is odd, it therefore has an endpoint
exit at $q\to0$. For $f_0<g_0$, only $C=G(b_n)$ is possible,
giving $\gamma_*=\xi-\zeta_a(p_*)$ by (11) and (13). For
$f_0=g_0$, either sign $\gamma_*=\xi\pm\zeta_a(p_*)$ is
possible. If arbitrarily close regular upper targets avoid
the indicated alternatives, use one. Otherwise every sufficiently
close such target satisfies them. In the equal-angle case take
the targets on either arm in this dichotomy. It follows that
the angular departure of the exiting endpoint at a regular
$b_n$ has magnitude $\zeta_a(b_n)$ up to $o(b_n-a)$.

Put $\epsilon=b_n-a$ and require errors $o(\epsilon)$ in all
approximations. The other contact and $X$ have radii at least
$a-o(\epsilon)$ by the quantitative localization in §4.
The limiting $y$ is nonzero for the fixed target, so
$q=O(\epsilon)$ by (11). With $T$ the exiting endpoint,
$$
 \begin{split}
          |X|^2&=|2T-P_*|^2+O(\epsilon)\\
               &=a^2\pm4ap_*\sin(\zeta_a(p_*))\,\zeta_a(b_n)
                             +O(\epsilon).
 \end{split}
$$
Either sign is impossible since $|X|\le b_n$ and
$\zeta_a(b_n)\asymp\sqrt\epsilon$. This proves the goal in
this case.

**All three angles are zero.** Now $f_0=g_0=0$. Use either of
the following kinds of targets, after reflection.

* $2Z-P_*\notin E_0$, with $\gamma_*>0$.
* $|2Z-P_*|=a$ on a whole positive branch of that circle near
  $Z$, with physically disjoint upper arms in an open radial
  interval just above $a$.

Indeed take the first kind if any such nonreflected positions
occur arbitrarily close to $Z$. Their angles are nonzero by
the endpoint test of §4, since both endpoint angles tend to
zero. Otherwise reflect each short connected upper arm through
$Z$. Its image, apart from $Z$, lies in $E_0$ and is confined
to the part below radius $a$ or to one of the two angular sides
at radius $a$. These parts are relatively open and closed near
$Z$ off $Z$ by the incoming limit.

If both reflect below $a$, the two reflected sets share a
connected subset from $Z$ to some regular radius $t_0<a$ above
both minima. Indeed each contains the unique positions at every
regular level between, and hence both one-sided values at every
jump. The angular segment at a jump between these values is
also forced. Removing an interior point of that segment separates
the smaller and larger radii in $E_0$, assigning the two parts
of the jump interval according to their sides of the removed
point. This is a relatively clopen separation by the one-sided
limits and the length bound on $I(t)$. The resulting completed
graph is connected, for example by inserting summable parameter
intervals to traverse the jumps linearly, using the one-sided
limits for continuity. Reflection back gives a common connected
subset of the upper arms reaching a radius greater than $a$.
At every regular upper level in between the two lifts must then
agree. This contradicts the separated regular levels $b_n$ approaching
$a$.
The two arms likewise cannot reflect to the same side on the
circle, by the two angles $\pm\zeta_a(p)$ there. Thus one arm
uses a circle branch and the other either the opposite branch
or positions reflecting strictly below $a$. This proves the
claimed alternatives.

For either kind, (13) is impossible at $|Y|<a$ sufficiently
close to $a$. In the second kind $X_*$ would approach a point
of radius $a$ at a nonzero angle from strictly below that
radius. It remains to prove evenness at $|Y|=a$.

### 6. The count at radius $a$ when all three angles agree

At $q_j$ and $|Y|=a$, writing $\gamma=\arg P$, we have only
$$
                  Y=Z\quad\text{or}\quad Y=a e^{i\gamma}.     \tag{14}
$$
Indeed if $y$ stays away from zero the two short radii differ
by at least a positive multiple of $q_j$. One contact therefore
approaches $a$ on a specified side of a limiting graph, giving
angle zero by §4. If $y\to0$, use $x>0$ with a fixed margin.

**The second alternative.** Start on the actual upper arm at
a fixed regular radius above $a$ with angle below some fixed
$0<\alpha<\gamma_*$. Take its last visit to $\alpha$ on the
way to $P_*$. The remaining angles stay at least $\alpha$ and
close to zero by the right limits, with a fixed gap in radius
from $a$. The second alternative is isolated on this path by
(14) and the left limit. Use a neighborhood of $B,C$ near
radius $a$ and the variable angle $\gamma$, away from zero.
If its degree were odd it would remain odd along the path.
At every limiting position continue to each sufficiently small
fixed $q>0$. The endpoints tend to $Z$, and no other boundary
of this localization is met for small $q$ by compactness at
$q\to0$. The limiting $B,C$ have radius $a$ since their angles
are away from zero. Thus $y=0$ and
$$
                  (2\sqrt{a^2-q^2}-p)e^{i\gamma}\in E_0 .
$$
This gives a radial interval at each angle between $\alpha$
and $\gamma_*$. Only countably many angles can have one,
since the open radial ranges at distinct angles are disjoint
by dense regular levels below $a$. Thus the degree is even.

**The first alternative.** It is absent for the first kind of
target in §5. For the second, rescale $a=1$ and write
$$
             Z=(1,0),\quad X_0=(\cos\omega,-\sin\omega),
                                  \quad P=2Z-X_0 .
$$
Take a compact subarc of small positive $\omega$ bounded away
from zero. The alternative $Y=Z$, $X=X_0$ is uniformly isolated.
Near $X_0$, limiting $X$ positions in this calculation up to a fixed
$r>1$ sufficiently close to one can only have radius one,
by the second localization at the end of §4. Thus for (13) near these positions
$|Y|=1$, and (14) applies. An odd localized degree persists
over the subarc, since the upper branch has singleton fibers
and the actual positions approximate it uniformly.

Enlarge $L$ to a fixed regular level $r$ as above, strictly
below this subarc. The localized count at $q_j$ stays the same.
At each fixed $b_n$ require $q_j$ sufficiently small that there
are no new roots. Indeed an opposite-arm pair coalescing at
radius in $[b_n,r]$ is impossible by the disjoint upper graphs.
For a same-arm pair odd winding forces $|X|$ to tend to the
common radius by the shell argument of §4, also impossible
since that radius would exceed one. This extra scale choice
is imposed from the outset for the preassigned compact subarc.

The enlarged localized count continues to small fixed $q>0$
without exits. At any limit with $q\to0$ in the neighborhood,
$|X|=1$ and $|Y|\ge1$. A larger $|Y|$ is excluded exactly as
above. On the unit circle $|2Y-P|=1$ has just the angles zero
and $2\arg P$, so only $Y=Z$ is in the small neighborhood.
This gives the boundary exclusions by compactness, including
at the enlarged endpoints.

We use the elementary connectedness consequence of degree.
A nonzero degree continuing over a compact parameter interval
without exits gives a compact connected set of roots meeting
both ends. Otherwise separate the two end sets by a relatively
clopen partition of the compact root set, using equality of
components and quasicomponents. The degree on the part carrying
the first end could not persist to the second. One can pass
to Hausdorff limits in positions and the indicated parameter.

Thus for each fixed $\omega$ an odd localized degree gives a
connected limit over $[q_j,q_0]$ containing $B=C=Z$ at $q=0$,
with $q_0>0$ sufficiently small. Throughout it
$$
       |X|=1,\qquad |B-X|=|P-B|,\qquad C=P+X-B.                \tag{15}
$$
Also $y<0$ uniformly, so $u>v$ at $q>0$ and $B$ is on the
limiting $F$ arm with $u\ge1$. Equations (15) define
$X(B,\omega),C(B,\omega)$ analytically near $B=Z$ by the
implicit function theorem since $Z,X_0$ are nonparallel.
Thus $B$ varies, since $B=Z$ gives only $X=X_0,C=Z$ there.

On some open interval of $\omega$ there are **uncountably many
common positions $B$ arbitrarily near $Z$** for which
$C(B,\omega)\in E$ throughout the interval. Indeed for each
$\omega$ either the projection to $u$ contains a nontrivial
interval starting at one, or $u=1$ throughout and the angles of
$B$ contain a one-sided interval at zero. In the first case use
the unique $F$ positions at all regular radii in the interval.
In the second use the unit circle. For countably many candidate
intervals of rational length, with the two directions as needed,
impose $C(B,\omega)\in E$ at all indicated positions. This is
a closed condition in $\omega$. These conditions cover the
compact subarc, so Baire's theorem gives the assertion.

**A local calculation.**

The assertion just obtained is impossible. In fact,
for any fixed open interval of the indicated angles,
only countably many $B\ne Z$ sufficiently close to $Z$
can have $C(B,\omega)\in E$ for all angles of that
interval. The proof uses just that $E$ has finite
sections at a dense set of radii.

Put $b=B-Z$. Differentiating (15) at $Z$ gives
$$
 \begin{split}
        C(B,\omega)&=Z+M(\omega)b+O(|b|^2),\\
        M&=-I+2
           \binom{\sin\omega}{\cos\omega}
                           (\tan(\omega/2),1).
 \end{split}                                                   \tag{16}
$$
Indeed $dX$ is along $JX_0$ and
$(Z-X_0)\cdot dX=2(Z-X_0)\cdot b$ for input $b$.
The remainder estimate holds with angle derivatives
on compact subintervals. We have $M^2=I$ and
$\det M=-1$.

For every nonzero real vector $b$, the vectors
$M M' b$ span the plane as $\omega$ varies on any
open subinterval of $(0,\pi)$. By analyticity it is
enough to verify this over the entire range.
For $b=(x,y)$ the limiting vector at zero is
$(-2y,x)$. As $s=\pi-\omega\downarrow0$ the matrix
$M M'$ has entries of the indicated orders
$$
                 \begin{pmatrix}
                    O(1/s)&O(1)\\
                    12/s^2+O(1)&O(1/s)
                 \end{pmatrix}.
$$
Thus for $x\ne0$ the limiting direction there is
vertical. If also $y\ne0$ this proves the assertion.
At $\pi/2$ the vector is $(-2x-4y,2x+2y)$, treating
both coordinate directions.

Consequently for each unit direction $b$ we can choose
two angles at which the row vectors on the input $v$
$$
                v\longmapsto \det(M'b,Mv)
$$
are independent. We can also require the radial
derivative of the leading term of (16) to be nonzero
at each, since the first coordinate of $M'b$ is
$2x\sin\omega+2y\cos\omega$. The choices persist for
nearby directions. A finite cover of the unit directions
and (16) now show that at every sufficiently close
$B\ne Z$ there are two angles with nonzero radial
derivative and independent rows
$$
              v\longmapsto
                 \det(C_\omega,(\partial_B C)v).
$$

Suppose this $B$ has the stated property. Move each
angle slightly to make the radius of $C$ a regular one,
keeping the strict tests. Near $B$ adjust the two angles
smoothly to keep these two radii fixed. The two resulting
angular positions of $C$ have independent derivatives in
the two coordinates of $B$. Indeed the adjustment
subtracts an appropriate multiple of $C_\omega$ from
each input derivative, so the row on the circle is
a nonzero multiple of the determinant row above.
The inverse function theorem shows that the original
$B$ is isolated among those with the stated property,
since on each fixed regular circle there are at most
two positions in $E$. There are only countably many
such isolated $B$. This contradiction proves evenness
of the first alternative in (14), completing §5.

### 7. Motion from a lower cut

Fix a sequence of targets as in §5 tending in radius to $a$,
using a single reflection and a subsequence so that $\gamma_*>0$.
Take one such target. Cut the lower arc at
$F(t_F),G(t_G)$ approaching a common radius $t<a$ sufficiently
close to $a$ and a common angle $\alpha$ near zero. All positions
of limiting radius $t$ have angles near zero by the incoming
limit. Use radial errors $o(q_j^2)$ and angular errors $o(q_j^3)$
at both cuts, taking the indices late as in §4. At the target
continuation past the diameter gives an endpoint exit by §5.
Since the exiting neighbor is the larger in radius up to
$o(q_j^2)$, its dot product with the target is positive
with a fixed margin for this target by (11). In particular
the principal target angle after the chosen reflection
lies in $(0,\pi/2)$, possibly tending to $\pi/2$ as the
target changes. Here and below use the target angle modulo
a turn and start an angular passage after its last visit
to the prescribed starting direction or its opposite.
Reflection with reversal of parameter order preserves all
the preceding odd degrees. Thus $0<\gamma_*-\alpha<\pi$
for sufficiently late cuts.

Move $P$ from the cut on the arm carrying $P_*$ outwards to the
target. Use (10) with $W$ odd on $q\ge q_j$. The fixed outer gap is lost, but
$$
 \begin{split}
       p^2-|m|^2&=p^2-(u^2+v^2)/2+q^2\ge q^2-o(q_j^2),\\
        h&\ge c q^2,\qquad x+h\ge h/2,\qquad
        x=(p^2-|X|^2)/(4h)\ge-o(1).                           \tag{17}
 \end{split}
$$
The last inequality uses $|X|\le\max(u,v)$ from winding.
Even without this winding the first inequality excludes a
boundary meeting by $X$ since $2hq>M_j$. The closing chord
misses $X$ by $h>0$.

At a $B$ exit we have $y\le o(q)$, and at a $C$ exit
$y\ge-o(q)$. Consequently
$$
           \det(B,P)\ge qh/3\quad\text{or respectively}\quad
           \det(C,P)\le-qh/3 .                               \tag{18}
$$
The margins dominate the angular errors. Take the terminal
motion starting at the last visit to the actual starting cut
angle or that angle plus $\pi$. This includes the cut itself
as a possible start. At the start neither endpoint can be an
exit by (18), so the degree at $q_j$ is even by continuation
past the diameter. Throughout this motion $C$ cannot exit
by the same sign. At the target the degree is odd.

Hence the degree at $B=F(t_F)$ over the motion at level $q_j$
is odd. This is boundary parity on the ordered parameter triangle
times the path, now counting $(\Phi,q)$ in $C$ and the outer
parameter. It continues to a fixed sufficiently small $q_0>0$
without exits. The start, the other cut and all winding changes
are excluded above, and the target by §5. By the connectedness
argument of §6 there is a compact connected limit of $B$ exits
projecting onto $[0,q_0]$ in $q$. At $q=0$ we have $v=t$.

**Strict decrease.** Write $\theta(t)$ for the common angle at
a regular level below $a$, $\lambda(t),\mu(t)$ for the common
one-sided limits, and $J(t)$ for the intersection of the two
fibers. Both one-sided limits belong to $J(t)$.

At every sufficiently late $t<a$, $\max J(t)\le\lambda(t)$.
Otherwise choose a strictly intermediate $\alpha$, and cut
both arms at the first visits to this angle after a sufficiently
close regular $r_0<t$. Both cut radii tend to $t$ by the
left limit and the common fiber. At a $B$ exit at $q_j$ the
angle of $C$ also tends to $\alpha$, so $|v-t|=o(q_j)$.
Indeed positions at radial distance at least $c q_j$ below $t$
have angles approaching $\lambda(t)$ by graph approximation.
Thus $y=o(1)$ and $x\to t$ by (17). Since $\det(B,C)=2qx$,
the angle of $C$ exceeds $\alpha$ by at least a positive
multiple of $q_j$, impossible by the first visits.

No two sufficiently late regular $r_0<r_1<a$ can have
$\theta(r_0)<\theta(r_1)$. Choose an intermediate $\alpha$
avoiding the countably many one-sided values at exceptional
levels. The infimum of regular levels in this interval above
the target angle is a regular $t\in(r_0,r_1)$ with angle
$\alpha$. Otherwise the two one-sided limits straddle $\alpha$
strictly from below to above, contrary to the preceding
paragraph. Cut there and take the connected limit of $B$ exits
with $q_0$ sufficiently small. At $q>0$ we have $r_0<v<t$
by regularity of $t$, and $p>t$ since otherwise $P$ and $B$
coincide at its unique position. Thus $x>0$ and $\arg C>\alpha$
in a common small angular chart. This requires $v$ exceptional
by the choice of $t$. The connected range of $v$ includes $t$
and cannot be countable. This excludes the increase. The same
argument with any regular $t$ inside an interval of constant
regular angles excludes such an interval. Thus the regular
values decrease strictly to zero and are positive on a final
interval below $a$.

### 8. Excursions and the last cut

**Common angular intervals.** Renew the target with $p_*$
sufficiently close to $a$ for the following comparisons to
stay inside the interval of strict decrease. Suppose $J(t)$
has positive length for a sufficiently late $t<a$. Take an
open interval of positive angles $\alpha$ with compact closure
in its interior below $\lambda(t)$, and cut both arms at
angle $\alpha$ approaching $t$. At each sufficiently small
fixed $q>0$ we have a limiting $B$ exit by §7, and $v=t$
by the left limit separated from $\alpha$. Thus $y=0$ and
$$
    \gamma=\alpha+\arcsin(q/t),\qquad X=w e^{i\gamma},\qquad
                    w=2\sqrt{t^2-q^2}-p<t .
$$
Here $x>0$ follows from (17) and $|m|$ near $t$. By taking $t$
near $a$ and $q$ small, $w\ge2\sqrt{t^2-q^2}-p_*$ lies in the
interval of strict decrease. It must be exceptional since
$\gamma<\lambda(t)$. All estimates are uniform on the chosen
angle interval, including the small-$q$ exclusion over $P_*$
from (13) at this fixed $t$. The countable family of maps
$$
      (\alpha,q)\mapsto
               (2\sqrt{t^2-q^2}-w)e^{i(\alpha+\arcsin(q/t))}
$$
would cover an open rectangle by the preimages of $E$. This
contradicts Baire's theorem since the maps are local
diffeomorphisms and $E$ is closed with empty interior by dense
regular levels. Hence $J(t)$ is a singleton for all sufficiently
late $t<a$. The regular values now extend continuously and
strictly decreasingly to this interval. The fibers there are
$$
        [\theta(t)-d(t),\theta(t)],\qquad
        [\theta(t),\theta(t)+e(t)],\qquad d(t),e(t)\ge0,       \tag{19}
$$
by order at equal radii.

**A downward excursion on $F$.** Renew the target so that the
following lower positions stay in the interval of (19). Suppose
$d(t)>0$ at a sufficiently late $t<a$, with
$0<\alpha=\theta(t)<\gamma_*<\alpha+\pi$. Start the outer motion
at a regular level $r$ strictly between $t$ and $a$ on the arm
carrying the target, where $\theta(r)<\alpha$. Use the last
visit to $\alpha$ or $\alpha+\pi$ before the target. The motion
has radii in $[r,p_*]$ up to vanishing errors, so $h,x$ have
fixed positive lower bounds.

Cut $G$ at a regular radius approaching $t$ slowly from below
so all retained $G$ positions tending to $t$ have limiting
angle $\alpha$. Use regular levels tending to $t$ and late
indices as in the trimming of Chapter A §2. The radial
and angular errors can be $o(q_j^2)$ and $o(q_j^3)$ by taking
the levels after fixing the range of $q_j$. On $F$ cut in the
excursion at angle $\alpha-\delta$ for a compact interval of
small positive deficits. Move this cut along an actual crossing
of that angular interval with radius error $o(q_j^2)$, keeping
its actual order even if the angle reverses.

The $C$ exit is excluded by (18). At a $B$ exit at $q_j$ both
short lifts would approach $\alpha-\delta$. The positive dot product at the larger neighbor
and the target-angle range put $\gamma-(\alpha-\delta)$ between $\delta$
and $\pi/2+o(1)$ up to vanishing errors. Thus $\det(B,P)$
stays positive with a margin, $y$ is strictly negative with
a margin and $u-v\ge c q_j$ by (11). This puts $C$ at limiting
angle $\alpha$ by the left limit and graph approximation,
a contradiction. So the degree at $q_j$ is odd throughout
the motion by §5. If the initial angle is $\alpha+\pi$,
(18) excludes the $B$ exit there at every $q\ge q_j$, impossible.
The initial limiting position therefore has the form
$P_0=p e^{i\alpha}$ with $t<r\le p\le p_*$. Fix it by extraction.

At this start the degree on $B$ exits for $q\ge q_j$ is odd
by boundary parity, now in $C$ alone for $\Phi=0$. It persists
over the moving cut on $F$. Thus there is a connected limiting
set of such exits covering the specified interval of deficits.
Use the actual traversing parameter first, then project to
positions and deficit. No limit over a fixed compact interval
has $q=0$, by the same estimate $u-v\ge c q$ and one-sided
comparison as above. The choices of accuracy can be made by
diagonal selection over compact intervals increasing to an
interval open at zero.

Rotate locally to $\alpha=0$ and write
$$
       B=t e^{-i\delta},\qquad P_0=p,\qquad C=v e^{ic},
              \qquad X=B+C-P_0,\qquad H=p-t>0 .
$$
We have $v\le t$ and $q\to0$ uniformly as $\delta\downarrow0$
by (18) and the gap in $h$. Hence $C\to t$ and
$X\to w_0=2t-p>0$. For sufficiently small deficits $C$ is on
$G$. Otherwise the winding path on $F$ and its chord stay
in a vanishing shell as $\delta\downarrow0$, with zero winding
at the origin and hence at $X$ near the strictly smaller radius
$w_0$. This contradicts odd winding. Formally take a diagonal
sequence of actual positions in such putative limits to apply
the shell bound. On $G$, $c\ge0$ by (19), strict decrease and
the retained angles when $v=t$.

Put $D=t-v$, $b=t(1-\cos\delta)$, $z=v(1-\cos c)$.
The two distances to $P_0$ give
$$
                    b-z=\frac{D(2H+D)}{2p}\ge0 .
$$
Thus $t\sin\delta>v\sin c$ by comparing the squares
$2tb-b^2$ and $2vz-z^2$. Equality would require $D=0$,
$c=\delta$, impossible since $v=t$ forces $c=0$. Therefore
$\arg X<0$. Moreover
$$
 \begin{split}
      (\operatorname{Im}X)^2
          &\le 2tb-b^2-2vz+z^2
           \le D\big(t(2H+D)/p+2z\big),\\
      \operatorname{Re}X&=w_0-(D+b+z).
 \end{split}
$$
Since $H/t<1/2$ by our choices, $2tH/p<2w_0$. For small
deficits the bracket is strictly below $2w_0-(D+b+z)$.
Thus $|X|<w_0$.

Every such $|X|$ is exceptional, since the regular angle at
a smaller radius would be above $\alpha$ in the original
coordinates. On each connected set above $|X|$ is therefore
constant. Fix a small upper deficit $\delta_0>0$ and take the
sets on $[\delta_1,\delta_0]$ as $\delta_1\downarrow0$.
Their constant radii tend to $w_0$ by the lower end. At the
upper end take a compact limit. The strict calculation still
applies there since the retained angles on $G$ have the same
limit at $v=t$. This contradiction excludes downward excursions
sufficiently near $a$.

**The last cut.** Now every position at sufficiently late
$s<a$ has angle at least $\theta(s)$. Renew the target with
$p_*$ sufficiently close to $a$, and cut at a regular $t<a$
sufficiently close to $a$, with $\alpha=\theta(t)$. Use the
motion starting after a regular $r$ between $t$ and $a$ as in
the preceding calculation. The degree at the start is even by
(18), and at the target odd. Thus there is a $B$ exit at $q_j$.
Taking limits gives
$$
       B=C=t e^{i\alpha},\qquad X=2B-P\in E_0,\qquad
                   2t-p_*\le |X|\le t .
$$
Equality at the top is impossible since $t$ is regular and
$p\ge r>t$. The lower bound puts $X$ in the final interval
of strict decrease. Its angle must therefore be strictly above
$\alpha$. But $\gamma\in[\alpha,\alpha+\pi]$ gives
$\det(B,X)=-\det(B,P)\le0$, impossible in the small common
angular chart. This proves the theorem.

<a id="P"></a>

## P. Weighted separation across an exterior gap

### 1. Claim and choice of scale

Consider two genuine radial walls $t e^{if(t)},t e^{ig(t)}$ for $1\le t\le T$, $0<g-f<2\pi$ in the interior, joined at their lower ends by either genuine simple circular arc. The choice of arc can change along the sequence. Suppose $M\to0$ on the union, where $M$ is the supremum of rhombus areas. Choose a fixed $b>1$ with distinct singleton limiting fibers there. Assume there is **no** physical approach of the walls at any finite limiting radius in $[b,\infty)$. Here and below the two radii in an approach need not be identical.

Then for some $\epsilon>0$, eventually
$$
        \max(u,v)\, |F(u)-G(v)|\ \ge\ \epsilon
                         \qquad (b\le u,v\le T).              \tag{1}
$$

Indeed if this fails pass to a subsequence and choose $\eta\downarrow0$ so slowly that $M=o(\eta)$ and the product reaches $\eta$. Take the first such pair in order of $D=\max(u,v)$, so $D\to\infty$. The minimum gives equality and all pairs in $[b,D]$ have product at least $\eta$. The metric test is used with **no lift restriction**.

Rescale by $D$ and set $d=\eta/D^2$. Thus genuine areas are $o(d)$. After exchange of the walls if necessary, normalize the ordered lifts so the first pair approaches angle zero in real lifts. This is possible because the oscillation on one arm in any vanishing shell at a positive scaled radius is at most $3\pi/2+o(1)$. We use the preliminary angular tests and one-sided limits throughout. Compact subannuli are always bounded away from scaled radius zero.

Take the full walls through scaled radius one. At a shared position, meaning a common **real** angle $\xi$ in the two limiting fibers at $s\in(0,1]$, use the secondary cuts below. In particular trim a wall from below when its incoming angle is $\xi$, and otherwise use its first approach in the terminal shell. Also use the primary cut of Appendix Q §1 at the original minimizing pair, without trimming. Its cap lies in a polar rectangle of diameter $(1+o(1))d$, since the argument there needs only the product bound at the retained upper levels. At any cut the cap is short, joins the walls at angles tending to $\xi$, and the loop with its original near arc is simple and positive. The circular section at an intermediate radius goes in increasing angle from $F$ to $G$. We write $V=s e^{i\xi}$ in scaled units.

To join the tips as strict radial arms, extend the shorter arm at
constant argument and interpolate the final small angle to zero
separation at a slightly larger radius. If the longer arm would
cross the constant extension, stop it just before the first crossing.
This shortens its retained part within the same shell and keeps its
angle close to the chosen one. A crossing on the other side of the
angular lift is excluded by the shell oscillation bound. This produces
a positive simple loop. For the original primary cut, without
trimming from below, the cap can be kept within
$O(\eta_j/D_j)$ of the original tips in **unscaled** positions by
the same construction. All the generic regularizations in Chapter A §4 are made sufficiently small at each fixed index.
Genuine labels stay uniformly close to their original labelled
positions, with errors as small as needed compared with $\eta_j/D_j$.

The goal is a pair of traces on the cap starting with $B$ on $F$, $C$ on $G$, and $A$ on different walls at the two starts, in order $A,B,P,C$ with $P$ on the cap. We first produce a parity which isolates the mixed ends.

### 2. A variable cutoff

For this section use original units unless specified. Choose an incidence point $Z$ of fixed radius strictly above $b$ and with uniform positive clearance. This is possible at a singleton level of both original limits, using their separation. The point is interior for every sufficiently late capped loop of the given cut. Fix positive cyclic order on both curve and rhombus. Use the odd **unmarked** incidence count of $Z$ on either diagonal, and the usual regularization into compact one-manifolds, as in [S §§1–2](../../rhombic-big-peg.md#s-s-01). Take the cutoff
$$
             L\ge \tau \rho,\qquad
        \rho^2=(|A|^2+|B|^2+|C|^2+|P|^2)/4 ,
$$
where $L$ is side length and $\tau\downarrow0$ sufficiently slowly, in particular $\tau\gg M/\eta$. All incidences are counted. Indeed $\rho$ is comparable to the largest radius $R'$ in the placement. At bounded radii use the fixed clearance, and at unbounded radii any incident side is at least $(R'-|Z|)/2$. Write $K_{XY}$ for the winding at $Z$ of the positive arc $XY$ closed by the returning chord.

First take any fixed positive lower bound for $L/\rho$. On a genuine rhombus label the farther end of the long diagonal $P$, as in Appendix M §1. After scaling by $R'$, the short ends $B,C$ coalesce at some radius $r$, the farther end $P$ has strictly larger radius, and $|A|$ in these units is at most $r+o(1)$ by radial order. Indeed the arc through the larger $P$ contains the upper excursion of the radial profile, and the other arc stays at radii at most the larger of the two neighboring radii. This gives $r\ge1/3$, and $P$ is the unique largest. The same strict conclusions hold above the slowly decreasing cutoff. The cutoff may be taken by diagonal selection first at fixed positive relative lengths. Any generic errors may be taken arbitrarily small at each index.

Divide the genuine family at $(|B|+|C|)/2=b$. No such interface occurs by the singleton separation there. In fact $B,C$ would have to be close on one wall and the intervening $A$ would coalesce with them, impossible at a fixed positive relative side. Above $b$, $B,C$ must be on the same wall. For opposite walls the product is $O(M/\tau)=o(\eta)$, since
$$
                  |B-C|=O(M/L).
$$
If one radius is below $b$ despite the average, both are near $b$, already excluded. The arc from $C$ through $A$ to $B$ is therefore confined to one high wall. Assign a bit $H=0$ on $F$, $H=1$ on $G$, according to this arc. Below $b$ assign the bit instead by the wall of $P$. There is no low join to a cap since the largest radius is at most three times the limiting short radius up to vanishing relative errors.

On a cap rhombus name the cap vertex $P$, which is unique since the cap diameter in scaled units is $o(\tau^2)$ and the cap approaches the maximum radius. Two opposite cap vertices would force both other vertices within $o(\tau)$ in scaled units by the sum of squared radii. At a join the rules agree by the unique largest radius. Put $x(z)=z\cdot e^{i\xi}$ and assign $H=1$ if all minimizers of $x$ on the arc $C$ through $A$ to $B$ are on the high $G$ wall, $H=0$ otherwise. As in Appendix M §1, $x(A)<x(B),x(C)$ because $P$ has strictly larger projection than its neighbors. Thus this whole set of minimizers is locally constant as a set of parameters. The bit agrees at the high joins and is locally constant on the entire labelled family.

### 3. The endpoint table

At the low genuine cutoff $K_{BC}=1$ and $K_{AP}=H$ modulo two, since the shorter radial excursions stay inside the disk of radius $b+o(1)$ below $Z$. More explicitly the arc $C$ through $A$ to $B$ stays there, as does $A$ to $P$ for $P$ on $F$ or $P$ to $A$ for $P$ on $G$.

At the high genuine cutoff $K_{BC}=1$ as well. The subarc from $C$ to $B$ along its wall is in a vanishing relative shell and its endpoint lift difference tends to zero. At bounded radii use the clearance from $Z$ and the shell bound as in the finite argument. At unbounded radii the winding with its short chord equals the winding at zero since the shell is far above $Z$. If $P$ is on that same wall, the same argument gives $K_{AP}=H$. The same conclusion holds when $P$ is on the opposite wall and the real lift difference tends to zero. This case can occur only at unbounded radii, and the arc from the $F$ position to the $G$ position through the cap stays at radii above $Z$ by a large margin, with argument change tending to zero.

There is one other case. If $P$ lies on the opposite wall and the lift difference of the $G$ and $F$ positions tends to $2\pi$, the latter argument gives $K_{AP}=1+H$ modulo two. The number of these exceptions is **even**. To see this, continue downwards from the relative cutoff with the fixed assignment of three vertices on one wall and one on the other, all above $b$, requiring the lift difference for each cross pair to exceed $\pi$ in the indicated direction. At relative sizes below the cutoff all positions are close relative to their radii, so the lift threshold cannot be attained. The low radius face is excluded by the separated singleton at $b$. Neither wall assignment can reach the cap, since close to the chosen upper positions both walls have the same limiting real lift by the shell test applied from the joins. All assignments are by curve parameters, and there are no order collisions at positive side. At a sufficiently small positive relative length for the fixed index the count vanishes by disjointness of the two closed retained walls above $b$. The parity assertion follows by the compact family between the two cutoffs. It does not require naming a longer diagonal in the continuation. This uses the quotient by cyclic relabelling just as for the incidence count.

Finally, on cap cutoffs all positions approach $V$ in scaled units and the same shell computation applies. If $B,C$ belong to one wall, $K_{BC}=1$ and $K_{AP}=H$. Otherwise $B$ is on $F$, $C$ on $G$. We call this a mixed end. Here $K_{BC}=0$ and $K_{AP}=a$, where $a=0$ for $A$ on $F$ and $a=1$ for $A$ on $G$.

Thus, modulo two, $K_{AP}+K_{BC}=1+H$ except for the even class above and the mixed ends, where the discrepancy is $1+H+a$. This sum of windings changes precisely at incidences. The globally consistent labelling and bit, and odd incidence, therefore give
$$
               \sum_{\text{mixed ends}} (1+H+a)=1\pmod2 .     \tag{2}
$$
Regularizations here may be made arbitrarily small simultaneously for the cutoff comparison and the continuation of the exceptional class. Transversality of the relative cutoff can equally be obtained by an arbitrarily small change of $\tau$.

### 4. Pairing the mixed ends for the secondary cuts

Return to scaled units. We claim that a cap interval with a mixed end has another mixed end. We give a separate verification at the primary cut after the shape has been identified. The near arc may pass the wrong way around the origin.

For $B$ on a wall at a positive scaled radius let $k_B$ be the integer obtained by subtracting the principal argument change from $B$ to $P$ from
$$
    \begin{cases}
            \arg P-f(B),        &B\text{ on }F,\\
            \arg P+2\pi-g(B),   &B\text{ on }G
    \end{cases}
$$
and dividing by $2\pi$. Here $f(B)$ denotes the lift at $|B|$, analogously for $g$, and $\arg P$ is the continuous choice close to $\xi$. Define $k_C$ for the change from $P$ to $C$ by the analogous numerators before subtraction
$$
    \begin{cases}
            g(C)-\arg P,        &C\text{ on }G,\\
            2\pi+f(C)-\arg P,   &C\text{ on }F .
    \end{cases}
$$
For regularizations use the continuously perturbed lifts. We compare $S=k_B+k_C$ only at the two sorts of cap endpoints. At all endpoints both neighboring radii are at least $s/3-o(1)$. At a mixed end $S=0$, while at a same-wall cutoff $S=1$. At a genuine join $B,C$ are on the same wall with a common limiting position, so $S=1$ there too. For this assertion no positive-radius neighbor at a cap can be opposite $P$ in the limit. For instance on making $s=1$, $P=(1,0)$, if $B=(-b',0)$ with $b'>0$, then $|P-C|=1+b'$ and $A=C-(1+b',0)$ has length greater than one since $C_x\le1$.

It remains to compare each integer when the neighbor can pass close to scaled radius zero or switch walls there. Use the displayed lift formulas directly. Normalize $s=1,\xi=0$. A limit with $B=0$ forces
$$
             C=e^{i\pi/3},\qquad A=e^{2i\pi/3}.
$$
Indeed $|A|=|C-P|=1$ and $|A|\le\max(|B|,|C|)$ gives $|C|=1$. The orientation selects the signs. Both $C,A$ are on $G$ in the terminal shell and the angles indicated are the actual lifts by the shell bound. The three-outer-contact test using $(0,2\pi/3)$ excludes $\pi/3$ on every inner compact subannulus. For a secondary cut with the incoming limits bracketing zero, this implies
$$
                      f(t)<\pi/3<g(t)\quad (0<t<1)             \tag{3}
$$
in the limit, including the interval fibers. Indeed $F$ enters from the lower side. If $G$ were also below $\pi/3$, the same three-contact test would put its incoming angle at most zero. The incoming angle would then be zero, and the trimming from below would exclude the terminal excursion. Connectivity propagates the inequalities. Such a bracketed angle exists whenever the fibers overlap, by their order and closedness. At a shared cut angle within $\pi/6$ of a common incoming angle no $B=0$ event is possible. If $G$ enters from the lower side, the first approach to zero prevents a preceding positive excursion to $2\pi/3$. If it enters from the upper side of the forbidden interval, its incoming angle is at least $2\pi/3$. The same comments apply to $C$ after reflection.

When (3) holds, use a sufficiently small fixed positive regular level $\ell$ for both walls. The following calculation places the limiting angle of $B$ modulo a turn when $|B|=\ell$ in
$$
       [-5\pi/6,\arccos((1+\ell)/2)]\subset(-\pi,\pi/3).
$$
Here is a verification. As $\ell\downarrow0$, $C,A$ tend uniformly
to the positions just computed, and in particular $|A|\le |C|$
since $A,C$ are on $G$ in this order of increasing radius. Write
$P=(1,0)$, $L=|P-B|$, $C=P+L(\cos\psi,\sin\psi)$ and
$A=B+L(\cos\psi,\sin\psi)$. Then $\psi$ is near $2\pi/3$.
The condition $|C|\le1$ gives $\psi\ge\arccos(-L/2)$.
The difference $|A|^2-|C|^2$ is increasing in $\psi$ here. At
$\psi=\arccos(-L/2)$ it equals
$$
 \ell^2-1+L^2(1-\ell\cos\phi)
           +2\ell L\sin\phi\sqrt{1-L^2/4}.
$$
After division by $\ell$ the expression tends in $C^1$ to
$-3\cos\phi+\sqrt3\sin\phi$. Nonpositivity restricts $\phi$ to a
small enlargement of $[-2\pi/3,\pi/3]$. At the upper end its exact
zero is $\arccos((1+\ell)/2)$, as is also seen by placing $P,C,A$ on
the unit circle and $B$ at the inner vertex of the three-contact
test. This proves the interval bound.

On any excursion below this level, if the two endpoints are on the same wall their $k_B$ agree by regularity and the angle margin. If they are on different walls, (3) and $0\le g-f\le2\pi$ put the $F$ lift in the displayed interval and the $G$ lift in its $2\pi$ translate. Thus both have $k_B=0$ by definition. This argument applies uniformly by compactness and permits a tiny transverse change of level at each fixed index. Away from the low excursions the integer cannot change since an opposite ray is impossible. If no limiting $B=0$ event exists there is no need for the comparison below $\ell$. Reflection treats $k_C$.

This proves the pairing. By (2) and constancy of $H$, some cap interval has mixed ends with $A$ on opposite walls. Take the traces from these two ends. They reach $L\ge s/2-o(1)$ in scaled units, because $A$ changes walls only through the near arc at radius tending to zero. The neighbors also cannot switch walls until the near arc and cannot reach a cap join on the interval. Consequently the required assignments persist up to first passage at each fixed $L<s/2$.



### 5. The continuous common trace

Use the secondary cuts with incoming angles bracketing $\xi$,
or with $\xi$ near a common incoming angle, as in §4. We explain
the first-passage comparison on the two traces. Rotate and write
$V=(s,0)$. Fix $\Delta>0$ sufficiently small. On each arm
whose incoming angle differs from the cut angle, some limiting
positions at fixed radii arbitrarily close to $s$ from below
have distance greater than $3\Delta$ from $V$. When the incoming
angle coincides, all retained positions in the terminal shell
approach $V$ by the trimming from below. Start from each of the
two mixed ends and follow to first side $\Delta$. All contacts
stay in a small common angular sector.

For either arm traversed from its join inwards, let $b_j(l)$ be the
radius at its first visit to distance $l$ from $V$. For each fixed
$0<l<2\Delta$ this is defined for large $j$, and is nonincreasing
in $l$. Pass to a subsequence so both functions have monotone limits
at their continuity points, by diagonal selection on rational values.
Fix a common continuity point $\Delta/2<l<\Delta$.
Follow each end up to its first visit to $L=l$. At that visit, or
at any earlier sequence of times with $L=l+o(1)$, each adjacent
vertex $X=B,C$ has limiting radius equal to the limit of $b_j(l)$
on its arm. Indeed its distance to $V$ is $L+o(1)$. On a wall trimmed slowly from below all positions on the interval from the join to
the cutoff start tend uniformly to $V$. The radius is bounded above
by $b_j(l-\eta)$ and below by $b_j(l+\eta)$ for fixed small $\eta>0$,
since the continuous trace cannot cross the first arm visit to
$l+\eta$. Now let $\eta\downarrow0$. When the incoming angle differs,
each of the limiting positions at distance greater than $3\Delta$
blocks the trace from reaching smaller radii before the level in
question. These positions have fixed radii arbitrarily close to $s$,
so both the first-passage radius and the traced radius tend to $s$.

Write the limiting positions at first passage as
$$
         B=(s-u_B,v_B),\qquad C=(s-u_C,v_C),\qquad
         u_X^2+v_X^2=l^2,\quad u_X\ge l^2/(2s).
$$
Each $u_X$ and $|v_X|$ is determined by the corresponding limiting
radius, hence is the same at the two passages, also at any earlier
times with $L=l+o(1)$. Orientation gives $v_B\le v_C$, since the
determinant condition is $u_Bv_C-u_Cv_B\ge0$ and
$v/\sqrt{l^2-v^2}$ is strictly increasing. If $|v_B|>|v_C|$ then
$v_B$ is forced negative, and if $|v_B|<|v_C|$ then $v_C$ is forced
positive. In the equal case, if $B=C$ in the limit at a radius below
$s$, that position already gives the desired shared position.
At radius $s$ it would imply $|2B-V|>s$, impossible.
Thus at least one
adjacent contact is uniquely determined, and any still ambiguous one
has limiting radius strictly less than $s$ since the smaller absolute
ordinate gives the smaller radius.

If necessary compare the two terminal positions on that ambiguous
arm. Choose the one earlier in the inward order. The trace from the
other end must pass exactly this point on its way to its own terminal
position, since both terminal radii are bounded away from $s$. At
that time $L=l+o(1)$, so the uniquely determined partner has the
same limit. Passing to subsequences as needed, this gives matched
visits on the two traces with identical limiting $B,C$, hence also
identical limiting $A=B+C-V$.

At these visits $A$ lies on opposite arms. On $F$ its radius is
at most $|B|$, on $G$ it is at most $|C|$ by cyclic order. Their
common limiting radius is strictly less than $s$, since otherwise
all four points would be on one circle at a small positive side.
The lifted angles of $A$ are in the small sector about the cap
lift. Thus every shared position used for the cut supplies shared
positions at smaller radii arbitrarily close to its radius.

The set of radii having a shared position is relatively closed on
$(0,1]$, contains one and has left accumulation at every member,
by the choice of angle in §4. It is therefore the entire interval.
At each $s<1$ choose a cluster value $y$ of shared angles as $t$
increases to $s$. Suppose the common fiber at $s$ is nontrivial.
Choose a small open interval of common angles $\xi$ near $y$
but a positive distance from $y$. At each such cut the count works
by §4. For all sufficiently small $l>0$ the first-passage radii of
both adjacent contacts tend to $s$. Indeed the retained arms have
points approaching $y$ at fixed radii below $s$ arbitrarily close
to $s$. The contact paths start at radius tending to $s$ and cannot
pass those positions before reaching $l$. Hence $B,C$ are the two
opposite angular choices on the same circle, since a common position
would put $A$ outside that circle. At both visits
$$
                         A=(s-l^2/s)e^{i\xi}.
$$
This yields a common angular interval at each radius just below $s$,
contrary to the two-radius test. Consequently the common angle
$\alpha(t)$ is unique and continuous by closedness. The fibers must
be $[\alpha(t)-d(t),\alpha(t)]$ and
$[\alpha(t),\alpha(t)+e(t)]$. Write $Y(t)=t e^{i\alpha(t)}$.


### 6. One-sided excursions are impossible

Suppose $d(r)>0$ and $e(r)=0$. Rotate to $Y(r)=(r,0)$. Use cuts
at singleton radii $s>r$ tending to $r$. The following limiting
argument can be taken in order, first at each fixed $s$ along the
original sequence and then as $s\downarrow r$. This ensures that
both traces start outside the excursion at $r$.

Choose a small fixed $\delta>0$ well below the distance reached
by the excursion of $F(r)$. Until $L=\delta$, the $B$ trace cannot
pass this excursion, so its limiting radius as $s\downarrow r$ is
$r$. At first $L=\delta$, the $C$ trace has radius below $r-\kappa$
for some $\kappa>0$, by the singleton upper fiber at $r$. Therefore
for every $t<r$ sufficiently close to $r$, both $C$ traces visit
points tending to $Y(t)$ before reaching this level. This uses
ordinary radial order and the fact that $Y(t)$ is in the upper fiber,
even if other upper positions are present. Put $C=Y(t)$ and
$l=|C-(r,0)|$. On both traces the limiting $B$ is forced to be
$$
               B=(r-u,-w),\qquad
               u=l^2/(2r),\qquad w=\sqrt{l^2-u^2}>0 .
$$
The common limiting $A=C-(u,w)$ is on the common graph and satisfies
$|A|\le |C|$ by the trace with $A$ on $G$. Writing
$C=(r-v,z)$ yields
$$
                        2uv-2wz\le0 .
$$
Thus $z>0$, whereas $z<w$ since $v>u$. The ordinate of $A$ is
strictly negative. Its radius tends to $r$ from below as $t\uparrow r$.
Applying the same conclusion to $C=Y(|A|)=A$ gives a contradiction.
Reflection treats a sole upper excursion.

If both excursions are present at $r$, use the same cuts and a
small fixed $l$ below both excursion distances. For all singleton
$s>r$ sufficiently close to $r$, the first-passage radii are exactly
$r$ in the limit. Indeed above $r$ the graph tends uniformly to
$Y(r)$ as $s\downarrow r$, by continuity of the common angle and
the finiteness of excursions of any fixed size. The two choices
on the circle are opposite and forced by the angular signs. Thus
$$
                      A=\frac{r^2-l^2}{s}\, e^{i\alpha(s)}
$$
is on the common graph. Letting $s\downarrow r$ for all such $l$
shows the angle is constant just below $r$. Taking a fixed $l$
and then all sufficiently close singleton $s$ shows constancy also
just above $r$. Every excursion therefore lies in an open interval
of constant common angle.


### 7. A constant interval cannot end

We give the algebra used at the ends of an interval. Fix a point
$P=(x,y)$ off the positive horizontal ray, with $y\ne0$, in a
small sector about that ray. Suppose $A,B,C$ each lie on the ray
or on one of countably many circles about $O$. We use the following
cases in which there are at most countably many choices of $L$.

* If $B,C$ lie on the ray, their equal distances from $P$ and
  abscissas strictly below $x$ give $B=C$. Then $A=2B-P$ is off
  the ray and its prescribed radius gives finitely many choices.
* If only $B$ of the adjacent contacts lies on the ray, write
  $B=(b,0)$ and $|C|=c$. For $A$ on the ray one has $C_y=y$.
  Otherwise prescribe $|A|=a$. Then $2P\cdot C=c^2-b^2+2xb$
  and $2B\cdot C=a^2-|B-P|^2-c^2+2P\cdot C$. The coordinates of
  $C$ are rational functions of $b$, and $|C|^2=c^2$ is not an
  identity since $C_y$ grows quadratically. Interchange $B,C$ if
  required.
* If both adjacent radii $b,c$ are prescribed and $A=(a,0)$,
  using the perpendicular diagonal frame with half-lengths $h,q$ gives
  $$
    (b^2-c^2)^2((x-a)^2+y^2)
        =16a^2 y^2\left(\frac{b^2+c^2}{2}
                         -\frac{(x+a)^2+y^2}{4}\right).
  $$
  This is a nontrivial quartic. If instead all four radii are
  prescribed, $h^2-q^2$ is fixed by the squared-radius sums and
  $$
       \frac{(|P|^2-|A|^2)^2}{16h^2}
         +\frac{(c^2-b^2)^2}{16q^2}+h^2
                       =\frac{|P|^2+|A|^2}{2}.
  $$
  This is a nonconstant rational equation in $h^2$. If one
  diagonal vanishes, the squared-radius sums fix $L$ directly.

Suppose a maximal interval of constant angle has upper endpoint
$b<1$. Rotate the constant angle to zero. Both fibers at $b$ are
singletons by §6. Use a singleton cut $s>b$ arbitrarily close with
$P=Y(s)$ off the ray. Choose a small fixed interval of first lengths
bounded away from zero and so small that all other vertices remain
above the lower endpoint of the constant interval. For $s$ sufficiently
close to $b$ both adjacent radii are bounded strictly below $b$,
by the singleton fibers there, and so is $|A|$ by radial order.
All three contacts are on the ray or at countably many exceptional
radii. In the case of both adjacent vertices on the ray they have
abscissas strictly below $P_x$ by the same margin. The countability
just proved contradicts the interval of lengths. Hence constancy
extends up to one.

Suppose the lower endpoint is $a>0$. Both fibers at $a$ are singletons.
Take $d>0$ small and $s\in[a+d,a+2d]$. Again use a singleton
cut. The two traces continue at least to a fixed small side level
independent of $d$. Until either adjacent radius has reached $a$,
such a level cannot be reached for sufficiently small $d$, since
the fibers on $[a,a+2d]$ converge uniformly to $Y(a)$ as $d\downarrow0$.
On this part $A$ is away from the inner tip and $B,C$ stay on
their original arms.

We can choose uncountably many such cuts for which at the first
adjacent visit to $a$ the other adjacent radius is at most
$s-\epsilon d$, with fixed small $\epsilon>0$. Here are the details.
In the limit the first contact is $(a,0)$, so $L=s-a\ge d$.
Any partner with radius in $(s-\epsilon d,s]$ requires an angular
excursion of length at least $d/(3a)$ for $d$ sufficiently small.
The radii in $[a,a+2d]$ with such excursions are bounded in number
by an absolute constant, since on each side the angular intervals
have a common end and the two-radius test separates these radii by
at least $d/40$. Delete intervals of length $2\epsilon d$ around
these finitely many radii, choosing $\epsilon$ small enough to leave
positive length, and omit all nonsingleton cut radii. This proves
the assertion.

Write the other adjacent point as $(s-u,v)$ with
$u^2+v^2=(s-a)^2$. The radius bound gives $u\ge\epsilon d/2$ for
small $d$. Consequently
$$
             |A|^2= a^2-2au+(s-a)^2 < a^2-a\epsilon d/2 .
$$
Choose a singleton radius $t$ just below $a$ within this margin
with $Y(t)$ off the ray. On each such trace $A$ passes this
radius while the two adjacent contacts are in $[a,s]$. This fixes
$A=Y(t)$ off the ray and allows $P=(s,0)$ to vary over uncountably
many choices. With $A,P$ interchanged, the algebra above gives only
countably many possibilities for $s$. In the two-ray case
$B+C=A+P$ is already impossible by the ordinate. In the single-ray
case the other adjacent ordinate is fixed, hence that vertex is
fixed for each prescribed radius, and the length condition gives
at most two values of $s$. The remaining case uses the quartic.
This contradiction proves that a constant interval extends all the
way down to zero.


### 8. The case with no excursions

If there are no excursions at any interior radius, the common curve
is a continuous graph $Y(s)$ with $|Y(s)|=s$. For a cut at $X=Y(s)$
and any $0<l<s/4$ take the first inward point $Z=Y(b)$ at distance
$l$ from $X$. The two adjacent limit contacts at first passage
coincide at $Z$, so
$$
                          2Z-X=Y(t),\qquad t\le b .
                          \tag{5}
$$
For a discontinuity of the first-passage radius as a function of
$l$, approach from below. Continuity of $Y$ shows that the resulting
point is the first visit. This extends (5) to all these lengths.
The cutoff traces reach the required levels since at a cap incidence
$L\ge s/2-o(1)$, and up to first $L=l$ the vertices stay within
$2l+o(1)$ of $X$.

At fixed $l$ advance from $X$ to $Z$ and repeat, until the current
radius is at most $4l$. This takes finitely many steps since
$t^2=2b^2-s^2+2l^2$ and $t\le b$ give $s^2-b^2\ge2l^2$.
The distance of $O$ to the line through the two contacts cannot
decrease. Indeed the next first contact from $Z$ has radius at
least $t$ since $2Z-X$ is available. For fixed starting radius $b$
and length $l$ the squared line distance
$$
                   b^2-\left(\frac{b^2+l^2-t^2}{2l}\right)^2
$$
is increasing in the terminal radius up to $b$. The comparison
chord from $Z$ to $2Z-X$ has the previous line distance. Therefore
each first chord of length $l$ has line distance at most $4l$.

On any compact inner interval and for $l$ small, the radial decrement
of each step is at least $l/2$ by the line-distance bound and the
fact that both endpoints are on the same side of the foot. The
absolute angular increment is $O(l^2)$ by the determinant formula
and continuity of the graph. To pass between any two fixed positive
radii takes $O(1/l)$ steps with an overshoot of at most $l$. Sending
$l$ to zero proves that the two angles agree. Together with §§6–7
this proves constancy of the common angle.


### 9. The primary traces

In the absence of excursions the first-chord argument used just $L<s/4$. The same uniqueness argument in §5 also works at $s=1$ now that we have a common incoming angle. Thus in our rotated coordinates
$$
      \mathcal F(t)=[-d_1(t),0],\qquad
      \mathcal G(t)=[0,d_2(t)], \qquad 0<t\le1,
$$
where only countably many positive radii have nontrivial fibers. The primary cut has retained terminal fibers contained in the indicated full ones.

For the primary cut, trimming no longer suffices because the cap diameter must be at most $(1+o(1))d$. However **no cap component meeting a mixed cutoff can have a neighbor tending to zero**, even when the retained terminal fibers contain long excursions.

Suppose for instance $B\to0$ somewhere on components from such ends. Then $A,C$ are again on the retained $G$ at limiting angles $2\pi/3,\pi/3$ and radius one. Follow the path of $A$ from the mixed end to this event. For every $\theta$ strictly between $0$ and $2\pi/3$ there is a limiting placement on this path with $A=e^{i\theta}$ on $G$. Indeed $A$ starts with angle tending to zero. If it comes up $G$ from smaller radii, take a last visit to any fixed regular radius smaller than one and sufficiently close to one, where its angle tends to zero. If no such visit occurs then $A$ stays on $G$ near the top from its starting position. In both cases every intermediate angle occurs in the limit on $G$. Taking the regular radii to one shows it occurs at radius one. This argument may equivalently be made first at each fixed regular level, then by a diagonal selection, using the same limiting walls.

At such a placement $C$ is on $G$ between $P$ and $A$, so $|C|=1$ by radial order. Equal distances from $C$ to $P,A$ give $C=e^{i\theta/2}$ or $C=-e^{i\theta/2}$. The latter puts $B=P+A-C$ outside the disk. The former gives
$$
                B=(2\cos(\theta/2)-1)e^{i\theta/2}.
$$
This is an off-ray position at a strictly positive radius below one. Its radius varies strictly with $\theta$, contrary to countability of the exceptional radii. Reflection excludes $C\to0$ as well.

Thus $S$ is constant on all cap components meeting a mixed end at the primary cut. Pairing and (2) again give the two requisite traces.

<a id="Q"></a>

## Q. Contradiction at the first small product

### 1. The first small product

Use the primary pair and notation of Appendix P §1, so that
in the scaled units $d=\eta/D^2\to0$ and at any two opposite
positions retained at radii between $b/D$ and one we have
$$
                     \max(|U|,|W|)|U-W|\ge d .              \tag{1}
$$
Here $b$ is the original fixed regular starting radius of the
scan. It is independent of local names for radii below. All
comparisons in this appendix use only those positions. In §5
the terminal lengths tend slowly to $1/2$ from below. In
particular the two opposite $A$ radii and the matched earlier
visits can still be taken above $b/D$, since they are at
least $1-2L-o(1)$ before first passage to a fixed side
$L<1/2$.

For the cap count we use the primary cut, with the following
precision. If necessary perturb or shorten its tips by $o(d)$, keeping
their lifts strictly ordered. Indeed if the radius of the first tip
is larger, then on the interval of unequal radii its lift cannot pass
the lift of the second. A first equality earlier would violate (1)
since the radial distance alone is at most $d$. The case of the second
tip larger is identical. An equality at the terminal radius can be
approached from the strict side. Extend the shorter arm at constant
angle, then join to a common angle at a radius only $o(d)$ farther.
The resulting cap is in a polar rectangle with radial and transverse
widths those of the two original tips up to $o(d)$. Its diameter
is at most $(1+o(1))d$. All generic approximations are made with
position error $o(d)$, preserving (1) with right side $(1-o(1))d$
when the lift condition holds with a margin. In particular one can
always transfer genuine labels back to their original positions.
Let $V=p(1,0)$ be the lower join, with $p\to1$, using a further
rotation tending to zero. For any cap vertex $P$,
$$
               |P-V|\le (1+o(1))d .                           \tag{2}
$$


### 2. A comparison at fixed side

We give a calculation used twice below. Suppose two rhombi have
cap vertices $P_1,P_2$ and the same side $l$, with $l$ tending to
a fixed positive number. Suppose the adjacent radii have common
limit $b>0$ and satisfy
$$
       \big||B_1|-|B_2|\big|+\big||C_1|-|C_2|\big|=o(d).
                                                               \tag{3}
$$
Assume the two limiting adjacent positions are distinct, the lower
one at negative and the upper one at positive ordinate, with
$t=b^2-l^2>0$. For a given $P$, adjacent radius and side, the two
circle intersections are smooth functions of the data here, and
the indicated signs select the branches. For equal adjacent radii
$b$ their sum minus $P$ is
$$
                          (b^2-l^2)\frac{P}{|P|^2}.
$$
The derivative in $P$ has operator norm $t$ at $|P|=1$ for the
limiting data. Smoothness and the bound on the cap diameter give
$$
                         |A_1-A_2|\le (t+o(1))d .              \tag{4}
$$
If $0<t<1$ and the two $A$ positions lie on opposite retained arms
with lifts near zero, this contradicts (1). The same conclusion holds
if the short segment between the two $A$ positions meets both arms
there.

We will use first distances to $V$ along an arm, read inward from a
specified starting point. The radius at the first visit to distance
$l$ is nonincreasing in $l$. Suppose for each of two such functions
the variation on a fixed interval tends to zero. On any fixed
compact subinterval of positive length in its interior we may select
a common $l=l_j$ where the variation of both functions on
$[l-3d,l+3d]$ is $o(d)$. Indeed the integral of either variation is
bounded by $6d$ times its total variation, by monotonicity.


### 3. Both arms have angular excursions at the top

First suppose both limit fibers at one on the **retained** parts
from the primary joins inwards have positive length. These fibers
are intervals after a subsequence, are contained in the full
fibers at one, and contain zero. A loss of either excursion on
the short interval between the original tip radii puts us in §4.
We give a direct degree argument using genuine positions. Choose
a small $\theta>0$ strictly below both angular spans and put
$$
             l_0=2\sin(\theta/2),\qquad t_0=1-l_0^2>0 .
$$
Take $t_0$ with singleton fibers on both arms, possible since the
exceptional radii are countable.

On the lower and upper arms respectively take angular passages in
vanishing shells about one across small intervals around $-\theta$
and $\theta$, read inwards from their joins. They can be chosen
entirely in the indicated angular intervals, starting at smaller and
ending at larger distance to $V$ than $l_0$, with fixed margins.
For instance stop at the first more distant angular level and start
at the last preceding closer level. Use for $P$ the genuine part
of either arm from its join up to the first visit to a much smaller
fixed angle $-\sigma$ or $\sigma$ respectively. The two $P$ paths
stay in the vanishing shell and do not reach the two chosen adjacent
passages.

Let $l$ vary in a sufficiently small fixed interval about $l_0$.
The first-distance functions on the two adjacent passages have
variation tending to zero. Select $l=l_j$ as in §2. On each adjacent
passage retain the interval from its start to its **first** visit to
distance $l+3d$ from $V$. On the product of these two intervals test
$$
       |B-P|=|C-P|=l-2\max(0,|P-V|-2d) .                    \tag{5}
$$
At both starts the distances are strictly too small, by choosing
$\sigma$ small compared to the margins, and at both stops they
are strictly too large by the triangle inequality. This last point
explains the moving level in (5). The degree is odd, as the two
scalar tests have opposite signs on their respective ends.

Set $A=B+C-P$. For every root, $A$ is close to the radial position
of angle $\arg P$ and radius one minus the squared right side of (5).
Indeed in the limiting unit shell the two adjacent positions are
the two opposite angular choices relative to $P$. All these are
positive-area rhombi with area bounded away from zero. Therefore
$A$ never hits a genuine arm along either of the $P$ paths. The
angle of $A$ can be classified as below the lower arm, between
the arms, or above the upper arm at its actual radius. These are
open and closed alternatives on the compact root set. At the outer
angular ends $\arg P=\pm\sigma$ we require the lower and upper
alternatives respectively. To ensure both, first fix the angular
passages. The limiting value at the end of (5) for $l=l_0$ is
$l_0-4\sin(\sigma/2)$. Choose $\sigma$ so that one minus the square
of this number has singleton fibers, avoiding the countable exceptional
set. Then take the interval of $l$ sufficiently small, using
upper semicontinuity of the limiting fibers. This works at both
angular ends.

By degree continuation restricted to each indicated alternative
there is a root at each join with the corresponding classification.
At both joins the level is exactly $l$. Each contact on a selected
adjacent passage has radius between its two first-passage radii at
$l-3d$ and $l+3d$, by (2) and the chosen first stop. This gives
(3). The two $A$ positions tend to the same inner point on the ray,
one below and the other above the true arms in polar order.
Their joining segment meets both arms by continuity of the angular
functions at the varying radius. Equation (4) contradicts (1).


### 4. Starting below the top when one arm is regular there

In the remaining case suppose the retained $G$ fiber at one is
the singleton zero, interchanging the arms by reflection if needed.
Use the cap component with opposite cutoff ends given by the
count in Appendix P §§4 and 9,
using the original primary cut. From either end follow the component up to
its change of wall at $A$. It reaches $L\ge1/2-o(1)$, and before the
first attainment of any fixed $L<1/2$ the three other contacts cannot
switch arms, since they lie within $2L+o(1)$ of $V$. Here and below
the bound up to first attainment uses the terminal value of $L$.
The adjacent vertices are $B$ on $F$ and $C$ on $G$, and $A$ is
on opposite arms on the two traces.

At first attainment of a fixed small side $\delta$, the radius
of $C$ is bounded away from one by the singleton hypothesis. Take
a singleton radius $z<1$ sufficiently close to one. On each trace
stop at a visit of $C$ to radius $z$ before that side. In the
limit $C=(z,0)$ and $L=1-z$. We can choose $z$ so that necessarily
$$
                 B=C=(z,0),\qquad A=(2z-1,0)
                 \quad\hbox{in the limit}.                    \tag{6}
$$
Indeed an off-ray $B$ would be at one of countably many radii $b$,
possibly one, and $A$ would have the same nonzero ordinate, hence
also one of countably many radii $a$. Writing $B=(1-u,v)$ yields
$$
     2u=1-b^2+(1-z)^2,\qquad
     a^2=z^2-z(1-b^2)+(1-z)^3 .
$$
Each pair of radii therefore rules out only finitely many choices.
The other on-axis solution for $B$ would lie beyond radius one.
Choose $z>9/10$ sufficiently close to one that every limiting
position at a radius in $[z,1)$ has distance less than $1/10$
from $(1,0)$. This is possible by the finiteness of excursions of
each fixed size up to radius one, from the two-radius test.

We now start both traces at (6), so no angular excursion at radius
one can be skipped in the inward direction. We must also rule out
a reversal to such an excursion. For any limiting placement on
these traces with $0<l<1/2$ and $|B|=1$, the top singleton condition
gives $|C|<1$. The absolute ordinate of $B$ is strictly larger
than that of $C$, since the side is fixed. Thus $A$ is off-axis,
with a radius in the countable exceptional set augmented by one.
If $C$ is on the ray, the formula above with $b=1$ gives
$|A|^2=(1-l)^2+l^3$. Otherwise the radius of $C$ is also in the
countable set, and the four-radii calculation of Appendix P §7 gives at most countably many values of $l$.

Consequently neither adjacent trace after (6) can visit the outward
part at radius at least $z$ with distance to $V$ above $1/4$ before
the first levels under consideration. For $C$ this follows directly
from the singleton condition. For $B$, such visits would force,
between the last visit to radius $z$ and the indicated position,
limiting placements at every distance in $(1/8,1/4)$. These would
all have $|B|=1$ by the choice of $z$, contradicting countability.
This argument works also when the terminal levels tend slowly to
$1/2$ from below.

For later distances $1/3<l<1/2$, take first-distance functions on each arm inward
from radius $z$. We only need the range of distances below $1/2$,
all attained before the nearest tip. Pass to monotone limits at
common continuity points. At first attainment of $L=l$, each
adjacent radius tends to the corresponding first-passage radius.
This follows as in Appendix P §5. The two starting
positions may differ slightly from the chosen starts, but on the
tiny radial intervals between them the distances are near $1-z$
by the singleton fibers at $z$.

For a fixed such $l$, the signs of the limiting ordinates $v_B,v_C$
are respectively nonpositive and nonnegative, by the shape in Appendix P §9 and the small sector about $V$. Thus the limiting $B,C$ are
uniquely determined by their radii and $l$, and agree across the
two traces. Their common reflected position $A$ is on both arms,
hence on the ray. This gives $v_B+v_C=0$ and the two adjacent
radii are equal. If the ordinates are nonzero, these positions
are on angular excursions at a common radius $b$. In this case
there is an open interval of lengths for which both first-passage
radius functions are constant at the same such radius. To see
this, take a small neighborhood of the continuity level where
the ordinates stay bounded away from zero, using continuity there
and the distance formula. Only finitely many excursion radii are
available in the compact subannulus with that angular span. On the
dense common continuity set the two monotone functions agree and
take just these finitely many values. Restrict to an open interval
where they are constant.

Apply §2 on a compact subinterval of this interval. For the selected
$l_j$, the first visits to $L=l_j$ have adjacent radii satisfying
(3), by the first-distance trapping between $l_j-3d$ and $l_j+3d$.
The cap positions satisfy (2), and $0<b^2-l^2<1$ since
$b\ge1-l$ and $l<1/2$. This contradicts (1) by (4).


### 5. The radial first passages

It remains that on $1/3<l<1/2$ the limiting first-distance functions
both equal $1-l$. The equality at their continuity levels suffices
by monotonicity. We will compare visits where both adjacent positions
approach the ray. A distance-squared test avoids a loss from the
small angle of intersection of two circles.

Put $D_X=|X-V|^2$ for $X=B,C$. Let $b_X(\lambda)$ denote the
radius at the first visit of its arm to $D_X=\lambda$, inward from
the start at radius $z$, in the current member of the sequence.
On compact subintervals of $(1/9,1/4)$ these monotone functions
converge uniformly to $1-\sqrt\lambda$.
Choose $\lambda=\lambda_j\uparrow1/4$ in the sense of convergence
from below, slowly enough that the following properties hold.

1. The traces reach $\max(D_B,D_C)=\lambda$ and up to its first
   visit the three other vertices remain on their designated arms
   with angles in $(-\pi/2,\pi/2)$ relative to $V$.
2. There is an absolute $K$ such that for both functions
   $$
           |b_X(s)-b_X(\lambda)|\le K|s-\lambda|              \tag{7}
   $$
   for $s$ in a neighborhood about $\lambda$ of width much larger
   than $d$.

For clarity, take intervals
$(1/4-2/k,1/4-1/k)$ and work on slightly larger intervals where
the variation of either function is at most $10/k$ for all late
indices. On the middle interval the set failing (7) on the larger
interval has length at most a fixed multiple of $1/(kK)$, by the
elementary maximal inequality for a monotone function. Indeed
each failure gives an interval with variation greater than $K$
times its length. Disjoint selection with fivefold enlargement
covers the failing points and the disjoint variations sum to at
most the total variation. Take $K$ sufficiently large, then
increase $k$ by diagonal selection. For fixed $k$, property 1
follows from the incidence and $2\sqrt\lambda<1$. We may make
all positional errors and $d$ arbitrarily small compared with the
distance to $1/4$ and the angular margins at each stage.

At the first visits to $\max(D_B,D_C)=\lambda$, write
$$
                     X=(p-u_X,v_X),\qquad X=B,C .
$$
Both adjacent positions tend to $(1/2,0)$ by the first-passage
comparison. Denote by $\widehat u_X,\widehat v_X$ the corresponding
coordinates at the *arm's own* first visit to $D_X=\lambda$, taking
the absolute value for $\widehat v_X$. These are fixed across the
two traces. Put $H=\max(\widehat v_B,\widehat v_C)=o(1)$.
The following bounds use constants independent of $k$.

At either terminal visit,
$$
                     |D_B-D_C|\le 3d\,|B-C|                 \tag{8}
$$
by equal distances to $P$ and (2). Each radius is trapped between
$b_X(\lambda)$ and $b_X(D_X)$, since neither trace has yet passed
the first visit of its arm to $\lambda$. If an arm first attains
$\lambda$ and continues at exactly that value on a parameter
interval, take the first time of attainment as stipulated. The
initial discrepancies near $z$ are irrelevant since the levels
are far from the starting values. Hence, using
$2p u_X=p^2+D_X-|X|^2$,
$$
 |u_X-\widehat u_X|+
             |v_X^2-\widehat v_X^2| \le C d\,|B-C| .           \tag{9}
$$
Here and below $C$ in an inequality denotes a fixed numerical bound.

By (8), $u_B+u_C\to1$ and $v_B,v_C\to0$,
$|u_B-u_C|=o(|B-C|)$. Thus $g=v_C-v_B$ satisfies
$|g|=(1+o(1))|B-C|$. Orientation gives
$$
      0<\det(P-B,C-P)
        = u_Bv_C-u_Cv_B+O(d|B-C|)
        = (1/2+o(1))g+o(|B-C|),
$$
so $g>0$ and $|B-C|\le2g$.
It follows from (9) that
$$
       \max(|v_B|,|v_C|)\le H+O(d).
$$
If $H=O(d)$ along a subsequence, then the two $A$ positions differ
by $O(d)$ immediately from (9), (2) and $A=B+C-P$. Since their
radii tend to zero, this contradicts (1).

We can therefore take $H/d\to\infty$. By reflection assume
$\widehat v_B=H$. Then $|v_B|=H+O(d)$ and in fact
$$
                             v_B=-H+O(d)                      \tag{10}
$$
at both terminal visits. Otherwise $0<v_B<v_C$ and
$g(v_C+v_B)=v_C^2-v_B^2\le Cdg$ by (9), which is impossible.

We compare the two terminal $C$ positions on their common arm.
Choose the earlier one in inward order. The trace to the other one
must visit this exact position before or at its terminal time.
There $D_C=\lambda+O(dH)$ and $D_B\le\lambda$. From (8),
$D_B\ge\lambda-O(dH)-3d|B-C|$. The radial trapping and (7) again
apply, so (9) holds there with right side $C d(H+|B-C|)$.
The adjacent positions still tend to $(1/2,0)$. As before,
$|B-C|\le2(v_C-v_B)$, whence
$$
          |B-C|=O(H),\qquad
          |v_B|=H+O(d),\qquad |u_B-\widehat u_B|=O(dH).
$$
If $v_B$ has the negative sign, the matched $C$ and (10) give
two positions of $A$ differing by $O(d)$, again impossible.
If it has positive sign, the matched $C$ has $v_C=H+O(d)$.
Thus $\widehat v_C=H+O(d)$ and the other terminal $C$ has
absolute ordinate $H+O(d)$. If that ordinate is positive the
two original terminals already give the desired $O(d)$ bound.

The last possibility has opposite signs of the two terminal
$C$ ordinates, and also opposite signs of the matched and terminal
$B$ ordinates. All four of these positions have radii differing by
$O(dH)$, by (7)–(9) and
$|\widehat v_B^2-\widehat v_C^2|=O(dH)$. On **each** arm the
interval between the opposite signs stays in this same radial
shell by monotonicity. Its angular lift crosses zero, since the
comparison traces have stayed in the principal sector. The two
zero-angle visits give a gap $O(dH)=o(d)$ at radii tending to
$1/2$, contrary to (1).

This exhausts the possible first passages. Thus the escape required
by a collapsing sequence is impossible, proving the theorem.

<a id="R"></a>

## R. The rank lemma with a circular contact

Consider a smooth two-parameter family of nondegenerate rhombi
with each vertex map of differential rank at most one. If one
vertex $C$ lies on a fixed circle, $B$ and $C$ at opposite
vertices cannot move independently. Otherwise on a small patch
use the regular arc parameters of $B,C$ as coordinates. Their
tangents are nonparallel somewhere since $C$ varies on a circle.
There the center is a coordinate by the inverse function theorem.
The [calculation of Y §3](../../rhombic-big-peg.md#s-y-03)
puts the $C$ arc in a rectangular hyperbola or a pair of lines,
impossible. The same argument works with the diagonals exchanged.

If instead adjacent $A,B$ vary independently on regular arcs with
$C$ opposite $B$ on the circle, $C$ must be locally independent
of $A$ by this observation. Thus for each $B$ the whole $A$ arc
lies in the perpendicular bisector of $BC$. All these lines must
coincide, so $A,P$ lie on one line and $B,C$ are mirror positions
across that line.

### 1. Allowing arbitrary continua of positions

Here is a useful transfer of the calculation. Let $X,Y$ vary independently in nontrivial compact connected plane sets $K_1,K_2$. Suppose an analytic function $\Psi(X,Y)$ has image there in a compact set $E$ consisting of finitely many closed radial graphs with singleton fibers except at countably many radii. The graphs may have different compact radial domains. Use this condition only away from the polar origin, and assume the images under consideration avoid it. Suppose also that, for each of the two determinants of partial derivatives $\det\Psi_X$ and $\det\Psi_Y$, its zero set is contained in a polynomial equation defining a proper algebraic set in each input separately with the other fixed.

Then each $K_i$ contains nonconstant regular analytic arcs in every relatively open patch. The analytic arcs here can be made arbitrarily short. For localizing to small patches, use the elementary fact that every open neighborhood meeting a nontrivial compact connected set contains a nontrivial compact connected subset. Indeed the component of a point in the intersection with a sufficiently small closed ball must meet the ball's boundary. Otherwise compactness and the characterization of components as intersections of relatively clopen sets give a relatively clopen neighborhood missing the sphere, contradicting connectedness in the original set.

First, if one determinant vanishes on an entire product patch, fix one input. A nontrivial continuum on a proper plane algebraic set contains an analytic arc. For example take a polynomial of minimum degree vanishing on that continuum. Some derivative is nonzero somewhere on the continuum by minimality. The implicit curve there contains a nontrivial subcontinuum, hence an arc. Apply this in both inputs.

Otherwise, after shrinking patches when necessary, both partials are invertible. We prove the assertion for the first input by contradiction, assuming no analytic arc in its patch. Restrict to a small nontrivial subcontinuum of each input and fix $Y_0$ in the second. The map
$$
                           g_Y(X)=\Psi(X,Y)
$$
is a local analytic diffeomorphism, taken injective on a common small neighborhood. The radial image of $g_{Y_0}(K_1)$ contains a nontrivial interval. If constant it would give an analytic arc by inversion of a circular arc.

After shortening this radial interval choose an angular chart on which $E$ has a single position $p(t)$ at all regular radii $t$ in an open subinterval $I$, with $p(t)\in g_{Y_0}(K_1)$. Here a regular radius excludes all the exceptional levels and the finitely many radial endpoints. To justify the choice first avoid the endpoints, then take a regular radius with maximal number of distinct positions. Near that radius the positions separate into disjoint small closed angular charts each containing just one position at every regular level, by compactness of the individual graphs and maximality. At least one chart meets the image at all radii of a smaller open interval since the projections of its compact pieces are closed and cover the interval. Take the charts small and their neighborhoods disjoint. The map $p(t)$ is continuous at the regular levels relative to that set of levels by closedness and uniqueness.

Let $E_0$ be the closure of these regular positions within the chart. For $Y_j\to Y_0$ distinct from $Y_0$ in $K_2$, take
$$
                   T_j=g_{Y_j}\circ g_{Y_0}^{-1}.
$$
On compact subintervals of $I$ these maps carry $E_0$ into $E_0$ for all sufficiently large $j$. Indeed the images lie in $E$ in the same chart. The regular inputs with regular output radius are dense among regular inputs. Otherwise on an open interval of regular inputs the output radii would belong to a countable set. The Baire theorem on the interval with the countably many exceptional radii removed gives a smaller open interval on whose regular inputs the output radius is constant. Thus $p(t)$ lies on a fixed analytic curve, the preimage of a circle by $T_j$. The radial projection of such a curve has only countably many critical values, by analyticity in curve charts. Choose a regular input away from those values. Near it the curve is an analytic graph in radius and $p(t)$ belongs to this same branch by continuity at the chosen regular input. Closure of $g_{Y_0}(K_1)$ gives an entire analytic subarc there, impossible. This proves the density, and the stated preservation follows by closure.

Pass to a subsequence with $(Y_j-Y_0)/|Y_j-Y_0|\to v$. Then $T_j$ is a uniform Euler step of length $|Y_j-Y_0|$ for the analytic nonzero vector field
$$
               W(Z)=\Psi_Y(g_{Y_0}^{-1}(Z),Y_0)v .
$$
Starting at a regular position interior to the chosen interval, the iterates for sufficiently small bounded positive times stay in the chart and have radii in a fixed compact subinterval. They converge to the local integral curve since the vector field is Lipschitz there and the one-step error is $o(|Y_j-Y_0|)$ uniformly. Thus this analytic arc belongs to $E_0\subset g_{Y_0}(K_1)$, again impossible. This proves the first assertion, and the other input has the same proof.

### 2. Fixed-radius completion of a rhombus

In the preceding lemma take the positive geometric order $P,C,A,B$, with $B$ a lower point, $|B|<t$. Let one of $A,C$ be constrained to the circle $|Z|=t$ about zero. For the other point $X$ and $B$ in independent continua, complete the rhombus by the given circle and set $\Psi=P=B+C-A$. Work locally near a nondegenerate configuration with $|A|=|C|=t$ at the center of the charts. The following conclusions also hold in any chart where the indicated completion is analytic and nondegenerate.

* If $C$ is on the circle, then $A$ runs on a fixed straight line $\ell$ and $B,C$ are mirror positions across $\ell$.
* If $A$ is on the circle, then $B,C$ run on a common fixed straight line $\ell$ and $P,A$ are mirror positions across $\ell$.

These conclusions assume $\Psi$ has image in a finite union of limiting graphs as in §1. Here are the checks.

For $C$ on the circle solve
$$
           |A-C|^2=|A-B|^2 .
$$
The angular derivative is nonzero when $A,C$ have common radius $t$, since $0<|A-B|<2t$. In any chart with nonzero derivative,
$$
 dC=JC\,\frac{(B-C)\cdot dA+(A-B)\cdot dB}{A\cdot JC}.
$$
The two partial determinants of $P$ can vanish only for $(A-B)\cdot JC=0$ or $(2A-B)\cdot JC=0$. For either $Z=A-B$ or $Z=2A-B$ the resulting polynomial equation is
$$
       (|A|^2+t^2-|A-B|^2)^2 |Z|^2=4t^2(A\cdot Z)^2 .
$$
This is proper in $B$ by degree and in $A$ by the leading term in a direction perpendicular to $B$. Apply §1. The product of any two regular analytic subarcs gives the smooth rank situation, since an image in $E$ has empty interior. Thus the smooth observation above applies. The line of reflection is determined by any nontrivial $B$ arc, which lies on the circle reflected from $|Z|=t$. These circles differ by $|B|<t$, so the line is the perpendicular bisector of their centers. Keeping one input arc fixed and varying the other, density extends the same line and reflection to the full sets.

For $A$ on the circle use
$$
 (C-B)\cdot A=(|C|^2-|B|^2)/2,\qquad
 dA=JA\,\frac{(C-A)\cdot dC+(A-B)\cdot dB}{(C-B)\cdot JA}.
$$
At $|C|=t$ the bisector cuts the circle transversely since its distance to zero is at most $(t+|B|)/2<t$. The partial determinant exclusions are $B\cdot JA=0$ and $C\cdot JA=0$. The corresponding polynomial for $Z=B$ or $Z=C$ is
$$
             (|C|^2-|B|^2)^2|Z|^2=4t^2((C-B)\cdot Z)^2 ,
$$
proper in either variable for nonzero inputs. On a product of analytic arcs of $B,C$, the smooth observation with the diagonals interchanged excludes independence of $A,P$. The joint map to $A,P$ has rank exactly one somewhere, since otherwise $B+C$ would be constant. On a smaller patch its level curves therefore have one free parameter. Along any one of them $B$ and $C$ vary on the perpendicular bisector of $AP$ since $B+C$ is constant and the two distances to $A,P$ are equal. Thus both analytic arcs lie on this one line, by analyticity. In particular $A,P$ are mirror positions across it. Again one fixed nontrivial input arc determines the line, so density gives the conclusion on the continua.
