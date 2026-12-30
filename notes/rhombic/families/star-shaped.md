# Weak Rhombic Big Peg for star-shaped domains and polar arcs

[Weak rhombic Big Peg](../README.md) · Geometric families · Research draft

**Theorem.** Some absolute $c>0$ works for every star-shaped Jordan domain containing an open disk of radius $r$. Four boundary points form a rhombus of area at least $cr^2$. The star center can be arbitrarily far from the disk. The conclusion also holds if only the closed domain is star-shaped.

When the disk is centered at a star center, [Chapter P](../../rhombic-big-peg.md#ch-p) gives the sharp constant $2$. Here the constant is existential. As in the [companion proof for circular sections](circular-sections.md), only the four vertices must be on the boundary.

The proof moves a test point across the disk twice. The first pass forces long radii on the opposite side of the star center. The second produces two short radii with a long one between them. From there a single arc suffices, giving a [separate result for arbitrary curves](#scale).

Write $u(\theta)=(\cos\theta,\sin\theta)$. We first consider continuous positive radial graphs about the origin and argue by contradiction with the supremum of rhombus areas $M\to0$. In a rhombus write $m$ for its midpoint, $h\ge q$ for its half-diagonals and $L$ for its side. Thus $2hq\le M$ whenever all four vertices are genuine.

## Two consequences of incidence parity

Use positively oriented rhombi in the same cyclic order on a positive Jordan loop, modulo cyclic relabelling. We use [Chapter S, §§1–2](../../rhombic-big-peg.md#s-s-01). The combined degree modulo two of incidences with a specified interior point is one, counting a rhombus with a distinguished diagonal that contains the point.

* Along any closed interior segment there is a compact connected family of incidences projecting onto the entire segment. Indeed the incidence space is compact by clearance and cyclic order. If no component met both endpoint fibers, a relatively clopen partition would separate them, since components of compact Hausdorff spaces are intersections of their clopen neighborhoods. The degree on the part containing the first fiber would change from one to zero.
* Fix a point $Z$ inside the loop $J$ and $0<\tau<\operatorname{dist}(Z,J)$. One cannot continuously choose a first vertex on $L\ge\tau$ so that at every $L=\tau$ both positive boundary arcs $1\to3$ and $2\to4$, each closed by its return chord, have winding zero about $Z$. Indeed all incidences are above the cutoff, and each changes the sum of the windings by one modulo two. On a regularized compact one-manifold the contributions of all circles and all intervals would be even.

For the second assertion the choice extends to a neighborhood by separating the four compact cyclic translates of its lift. The zero windings persist near the cutoff. Thus the small generic perturbation and regular cutoff of S §2 apply after the choice is made. Cyclic order and the positive cutoff exclude collisions in the compactness argument.

<a id="disk" name="disk"></a>
<a id="distance" name="distance"></a>

## 1. Two small radii on the full graph

Normalize the disk to radius one with center $(D,0)$, where $D\ge2$ may vary. To arrange this, first take a disk of radius $r/4$ shifted $r/2$ farther from the star center, choosing any direction if the centers coincide. This costs only a factor of $16$ in area.

Use a connected family of incidences spanning
$$
                 T_y=(D,y),\qquad |y|\le1/4 .
$$
By clearance the incident diagonal has half-length at least $3/4$, so it must be the long one for small $M$. We record the following observation whenever $|m|\ge a>0$ with $a$ fixed. The directions of the short ends are within $O(q/|m|)$ of $m$. One long end $V$ lies between them on the short angular interval by cyclic order. Both long ends are therefore within
$$
                 O(q+hq/|m|)=o(1)                              \tag{1}
$$
of the line $0m$, by reflection in $m$. Moreover $V$ is farther out than either short end. Indeed write $V$ as a positive linear combination of the short ends. At least one coefficient exceeds one, as the other long end is outside that cone. Hence the projection of $V$ onto $m/|m|$ is at least $|m|-q$, and (1) and $|V-m|=h$ give the claim.

Consequently the set of angles maximizing the radius on this short angular interval is locally constant. Both ends are strictly below the maximum, so small changes of the ends preserve the entire maximizing set. Every angle $\theta$ in the short interval satisfies
$$
                         D\tan\theta=y+o(1)                    \tag{2}
$$
uniformly even as $D\to\infty$. In fact $T_y$ is within (1) of $0m$ and $D\le |m|+h$ gives $Dq/|m|\le q+hq/|m|$.

The part with $|m|\ge1$ and $m_x>0$ is both open and closed relative to the family. At $|m|=1$ (2) would put both short ends at radii below $D$ on rays where the graph is beyond $x=D$. Also $m_x=0$ is impossible at or above the threshold by (1). This part cannot be the whole family since the fixed maximizing set would contradict (2) at opposite test ends. Thus it is empty. The same disk bound excludes positive $m_x$ with $a\le |m|\le1$ for every fixed $a>0$.

Since $T_y$ is between the long ends and $m_x\le o(1)$, their abscissas are at least $D$ and at most $-D+o(1)$ respectively. Both have scaled slopes $D\tan\theta=y+o(1)$. Indeed for $|m|$ bounded below use (1). If $m\to0$ use instead the line through zero parallel to $T_y-m$, within $o(1)$ of both ends and $T_y$. These two subsequence cases give the uniform assertions.

By connectedness the negative end covers **every** scaled slope in $[-1/5,1/5]$. Thus on both sides all these rays have boundary radii at least $D-o(1)$, using the disk on the positive side. Now use a connected incidence family on $|y|\le1/8$. The same argument makes the whole part $|m|\ge1$ clopen and impossible. The two-sided radius bound and (2) then force $m\to0$ uniformly.

Take a member at $y=0$. Its short ends tend to zero. The shorter angular arc between them has width at most $\pi$ and contains one long end by cyclic order. This end points within $o(1/D)$ of the positive or negative horizontal axis, by $m\to0$ and incidence. The protected band around that axis cannot contain either short end. Rotating by $\pi$ if needed, we have obtained a polar graph arc of width at most $\pi$ with endpoint radii tending to zero and
$$
                 f(\theta)\ge D/2\qquad (|\theta|\le 1/(10D)).  \tag{3}
$$

<a id="arc" name="arc"></a>

## 2. Cutting the arc

Only the polar arc and (3) will be needed from now on. We construct a retained graph $F$ on $[l,s]$, its straight closing cap $K$, an interior point $Z$ of the positive loop $J=F\cup K$, and a cutoff $\tau<\operatorname{dist}(Z,J)$. In both constructions a linear functional $H$ is constant on $K$ and strictly greater on the open graph. We use a normalized angular label
$$
                 t=(\theta-l)/(s-l)
$$
on $F$. Identify $0$ and $1$ and give the whole cap that common label.

**A fixed angular interval at positive radius.** Suppose on a subsequence there is such an interval, with lower bound $c_0>0$. Rotate it about its middle to be centered on angle zero. For small fixed levels $v>0$ take the component of $\{f>v\}$ containing zero. On a subsequence its endpoints converge for all $v=1/n$ sufficiently small, and the limiting endpoints tend monotonically to $l_*,s_*$ as $v\downarrow0$ along these levels. Thus one can choose $b\downarrow0$ slowly with $M=o(b^2)$, above both endpoint radii, so the component at $b$ has ends $l,s\to l_*,s_*$. On compact subintervals of $(l_*,s_*)$ the radii stay bounded below, by a fixed one of the levels. Here $0<s_*-l_*\le\pi$.

Retain this component with its endpoints. Use $H$ the projection along its middle ray, $Z=(c_0/3,0)$ and $\tau=\sqrt b$. The two tips have radius $b$, so the cap lies in the disk of radius $b$. The radial segment from the cap to the graph in direction zero contains $Z$ in its interior. The protected interval gives fixed positive clearance for $Z$, also when the limiting width is $\pi$. Two adjacent cap contacts are impossible at $L\ge\tau$ since $2b<\tau$, and two opposite ones are impossible by $H$.

**No such interval.** Now $D\to\infty$ by (3). In the right half-plane write the arc as $(g(k),kg(k))$ with $k=\tan\theta$. For $1\le v\le D/4$ let $I(v)$ be the component of $\{g>v\}$ containing zero, of length $w(v)$. Both ends are on the graph by the small endpoint radii and $g\to0$ at any infinite slope end. Uniformly $w(v)=o(1)$, since otherwise an interval from zero of fixed positive angular width would have radii at least one.

Set $\epsilon=1/1000$. Let $b$ be the supremum of the levels with $b w(b)\le\epsilon$. The nested interval length is nonincreasing and right continuous by compact exhaustion. Thus $v w(v)$ has no upward jumps. It tends to zero at any fixed $v$, while (3) gives $w(v)\ge1/(5D)$, so $v w(v)\ge1/40$ for $v\ge D/8$. Right continuity at $b$ and the lack of upward jumps give
$$
 b\to\infty,\quad b<D/8,\quad b w(b)=\epsilon,\qquad
                    v w(v)>\epsilon\quad(b<v\le D/4).
$$
Retain the graph over $\overline{I(b)}$. Use $H=x$, $Z=(b+\epsilon,(b+\epsilon)k_0)$ for the middle slope $k_0$ of $I(b)$, and $\tau=\epsilon/10$. The cap is vertical of length $\epsilon$. Since $w(b+1)/w(b)>b/(b+1)$, every retained point with $x\le b+1$ has slope within $w(b)/(b+1)$ of an end. Its label differs from an end label by $o(1)$ and its ordinate differs from the corresponding tip ordinate by at most $2\epsilon/b$. The middle half in slope is in $I(b+1)$. Thus $Z$ is interior with clearance greater than $\epsilon/4$.

Again $H$ excludes opposite cap contacts. Two adjacent ones would have an opposite vertical side of length $L\in[\tau,\epsilon]$ at abscissa $b<v\le b+\epsilon$. Its ends must be near different tip ordinates by the preceding estimates. Their slopes are outside $I(v)$ on opposite sides, forcing $L\ge v w(v)>\epsilon$.

<a id="half" name="half"></a>

## 3. A continuous first vertex

Work on $L\ge\tau$. For four graph contacts the four labels cluster in a circular interval of length $o(1)$. Indeed all radii are at least $b$, $h\ge\tau/\sqrt2$ and $q\le M/(2h)=o(b)$. The two short ends have angular separation $O(q/b)$, and one long end is angularly between them. As in (1), reflection in $m$ puts all four points within $O(q+M/b)$ of $0m$. Thus their angles agree modulo $\pi$ up to $O((q+M/b)/b)=o(s-l)$ in both constructions, using $s-l\sim\epsilon/b$ in the narrow case. Since $s-l\le\pi$, the labels agree modulo one up to $o(1)$. An angular difference near $\pi$ can only put the contacts near the two identified ends. Choose the vertex **after the largest circular gap** as first.

For a cap contact $A$ write the vertices in order $A,B,P,C$. Then
$$
      0<t_B<t_P<t_C<1,\qquad H(P)>\max(H(B),H(C))
$$
by $P=B+C-A$. As before the set of graph labels maximizing $H$ on $[t_B,t_C]$ is locally constant.

At a tip or at $L=\tau$ all three labels approach the set $\{0,1\}$. For tips this follows from the four-graph rule. At the cutoff it follows from the positive lower bounds on compact interior intervals in the first construction, or from $x\le b+2\tau$ in the second. In the second construction all three approach the same end at the cutoff, by the diameter bound $2\tau$, and at tips by actual angular clustering since $s-l\to0$.

In the first construction all limiting triples $(t_B,t_P,t_C)$ over the **whole cap family** satisfy
$$
                  2t_P=t_B+t_C
         \quad\text{or are}\quad (0,0,1),\ (0,1,1).
$$
Indeed $|A|=o(L)$ gives $P/L=u(\theta_B)+u(\theta_C)+o(1)$. Unless the limiting directions are opposite this gives the bisector. If the directions are opposite they are the two sector ends. For an interior limiting $t_P$, the radius of $P$ stays bounded below while $A\to0$. As $BC$ approaches the direction of the sector ends, $AP\perp BC$ again forces the interior bisector. The two exceptional triples are isolated from the bisector set and each other. Small disjoint neighborhoods of them therefore cut out relatively clopen parts for large indices.

At the tips and cutoff we want precisely the vertex after the largest circular gap, including the cap label. On the two exceptional parts start at $C$ and $P$ respectively, since the largest gaps there are $P\to C$ and $B\to P$. Elsewhere start at $A$ if the least maximizing label of $H$ on $[t_B,t_C]$ is at most $1/2$, and at $B$ otherwise. This locally constant rule gives exactly the desired choices when the three labels approach the left or right end respectively. The cap and four-graph rules agree at tips and their domains are closed. Hence the choice is continuous.

**Winding at the cutoff.** The two boundary arcs in the winding test omit the largest gap. In the first construction, if the short label interval contains the graph label of direction zero, it is within the protected band, and the arcs and chords project beyond $Z$. Otherwise they miss the outward ray from $Z$. Indeed for a cluster on one side the chords stay on that side. If the cluster crosses the cap, the chords are near zero since either a cap contact occurs or the two end directions are separated and the diameter is at most $2\tau\to0$.

In the second construction, four graph contacts cluster in actual slope within $o(w(b))$. If their interval contains $k_0$ the arcs and chords have $x>b+1$, and otherwise they miss the ray of slope $k_0$ from $Z$. With a cap contact the graph pieces stay near one end, and the cap and closing chords have $x\le b+2\tau$. Again both windings vanish. Incidence parity gives the contradiction.

## 4. Passing to the boundary

Suppose $\overline\Omega$ is star-shaped about $0$. On each ray let $\rho_+$ be the largest radius in the closure and $\rho_-$ the supremum of radii in the interior, taking zero if there are none. All positive radii below $\rho_-$ are interior, by contracting a small interior disk toward $0$ and using $\operatorname{int}(\overline\Omega)=\Omega$. Thus every radius in $[\rho_-,\rho_+]$ gives a boundary point, including zero if $\rho_-=0$.

By openness $\rho_-$ is lower semicontinuous, and by compactness $\rho_+$ is upper semicontinuous. Use the positive continuous majorants
$$
           f_n(t)=1/n+\max_v\{\rho_+(v)-n\,d_{\mathbb S^1}(v,t)\}.
$$
Their domains contain the given disk. If $t_n\to t$, maximizing angles tend to $t$ by boundedness. Compactness of the boundary then puts every limiting value of $f_n(t_n)$ between $\rho_-(t)$ and $\rho_+(t)$, using $f_n(t_n)\ge\rho_-(t_n)$. Thus the positive area bound passes to four distinct true boundary points. Undo the scaling.

<a id="scale" name="scale"></a>

## 5. A consequence for one arc

**Theorem.** Suppose an arc viewed from a point off it has continuous monotone argument with variation at most $\pi$, and radii at least $R$ throughout an interval of angles of width $0<\alpha<\pi$. For an absolute $\delta>0$, endpoint radii at most $\delta\alpha R$ imply an inscribed rhombus on the arc of area at least $\delta\alpha^2 R^2$.

Indeed normalize $\alpha R=8$ and take contrary arcs with vanishing endpoint radii and areas. Orient by increasing argument and make this argument strictly increasing by mixing it with a small positive fraction of its affine interpolation, keeping the radii. Vanishing area is preserved along the sequence by choosing sufficiently small perturbations of each compact arc, by compactness of quadruples. The central half of the protected interval still works. After rotation (3) holds with $D=R\ge8/\pi$, so §§2–3 give the same contradiction.
