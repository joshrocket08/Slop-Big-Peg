# NP5 · The singular junction and the big peg

*A collection of arguments, examples, partial theorems and unsuccessful approaches*

All four vertices of a square can converge to the same point of the plane while the boundary arc from one vertex to the next still travels around an entire lobe. Much of this investigation consists of finding ways to measure that journey.

This volume follows three examples in particular. A coloring explains why nine anchors are too few. A torus rules out two specific configurations with ten anchors even when their remote arcs can wander. Finally, two simultaneous projections force eight of ten exterior paths to return with zero signed area, however many anchors there are.

**Status.** The general singular-junction conjecture and the unrestricted angular four-lobe case remain open in this work. An exclusion is a proof for the stated hypotheses. A surviving table, a possible pairing or a consistent system of equations is only necessary data for a hypothetical collapse.

## Reading routes

| If you are interested in… | Start here | Then read |
|---|---|---|
| Coloring and parity | [A coloring you can check by hand](#coloring-the-contact-words) | [The incidence graph and the 94 supports](#viii62-changing-the-triples) |
| Why the torus works | [Two families forced to meet](#the-torus-argument) | [The two-disk proof](#vii3-the-intersection-obstruction-for-two-disjoint-disks) and [the two original tables](#vii5-applying-the-obstruction) |
| What to do when the paths have ends | [Cutting the torus](#cutting-the-torus) | [Crossing words](#viii32-an-obstruction-from-the-order-of-crossings-alone), [heights](#viii33-when-one-family-closes) and [closing combinations of words](#ix8-closing-different-words-together) |
| How the last finite cases failed | [The surviving table](#how-a-surviving-table-failed) | [The 68 certificates](#ix4-a-short-certificate-for-the-68-tables) and [the last 32 in each model](#ix-the-last-32-in-each-column) |
| Geometry without an anchor count | [The moving leg](#sweeping-the-filling-with-a-moving-leg) | [Four rays](#x3-the-four-rays-seen-from-an-interior-point), [the angle torus](#x62-a-winding-on-a-torus-of-two-boundary-contacts) and [continuous variation of angle](#x7-one-path-over-an-interval-of-angles) |
| The latest four-lobe argument | [The two drawings](#the-simultaneous-projections) | [Original exterior arcs](#xi51-keeping-every-exterior-path-intact), [signed counts](#xi8-signed-counts-including-all-circles) and [remote intervals](#xi-which-remote-pairs-can-carry-these-returns) |
| Actions, area and several junctions | [The three area arguments](#three-arguments-about-area) | [The proposed Floer comparison](#vi3-keeping-the-old-test-on-long-chords), [rank and matching](#vi7-several-junctions-and-a-test-without-a-valence-bound) and [the elementary integral](#vii7-the-area-carried-by-the-same-integer) |
| What went wrong with plausible shortcuts | [Trials and limits](#trials-and-limits) | [The outstanding difficulty](#what-is-still-missing) |
| Full derivations and computations | [Directory of proofs](#directory-of-proofs) | [Nine reproducible calculations](#computational-certificates) |

The first part explains the ideas in a common notation. The second part gives the detailed proofs, including earlier hypotheses that later arguments removed. The final part collects the computational certificates inside this document. Each proof chapter retains its own equation numbering. For example, IX (6) belongs to the chapter on cross-lobe winding.

The surviving full texts of the investigation begin with VI. Earlier arguments are reconstructed here from their later uses, the examples and the retained calculations. References to the earlier constructions identify the data being tested. In particular the signed tables and the conditions used to exclude the annular examples are given explicitly. The original design of every intermediate drawing is not recoverable from these records. The nine-anchor argument below gives a direct proof of the first exclusion in the incidence-parity calculation.

## The question

Let $G$ be a fixed polygonal walk. A **resolution** $P$ is a simple polygon obtained by perturbing its ordered vertex occurrences. A point visited four times gives four parameters that can move separately. Keep the number and order of the vertices fixed. Define

$$
 M(P)=\max\{\,\text{side length of }Q:\text{ all four vertices of the square }Q\text{ lie on }P\,\}.
$$

The sides of $Q$ may go outside the filling. The goal for this particular $G$ is to find some $\epsilon(G)>0$ such that $M(P)\ge\epsilon(G)$ for every sufficiently close simple resolution. Call this **persistence**. The contradictory hypothesis, **collapse**, is a sequence $P_n\to G$ with $M(P_n)\to0$. A construction that destroys a few specified squares has to contend with *every other square on the same resolution*.

Use the fixed-edge assumptions throughout the numerical work. Edges have positive length, ordinary corners are genuine, edges do not overlap, and distinct limiting edges are neither parallel nor perpendicular. The four-lobe models have positively oriented Jordan lobes whose closed disks meet only at $O$. Some individual lemmas have wider hypotheses. The graph calculation uses vertex-only meetings. The chapters on disjoint disks refer to the separated comparison curves until a limit is explicitly taken.

### The square and the three contacts

Write $J(a,b)=(-b,a)$. For a nonzero vector $u$, label a counterclockwise square

$$
 p,\quad x=p+u,\quad y=p+(I+J)u,\quad z=p+Ju .
$$

Three boundary contacts $p,x,z$ give a right angle at $p$. Its completion $y=x+z-p$ is free to be inside or outside. A full square occurs at a boundary hit of $y$. When studying a square at the junction we also use the complementary parametrization in which $p=O$ is the missing contact, and $x,y,z$ are prescribed. The role of the missing mark will always matter.

For instance, if $p=(0,0)$ and $x=(3,1)$, the two remaining points are $z=(-1,3)$ and $y=(2,4)$. Thus an ordered adjacent pair fixes the remaining two points. An ordered diagonal does too, once its slots have been specified. These elementary uniqueness facts explain why two different assignments to the remaining slots can yield disjoint curves on a torus.

### Two fans and three uses of an index

At visit $i$ the walk arrives along $U_i$ and leaves along $V_i$. The directions in the table point **outward** even for an incoming edge. Lobe $i$ goes from $V_i$ to $U_{i+1}$. Its local interior sector is $S_i$, its open interior is $D_i$, and $A_i$ is its area. Indices here are modulo four.

| Visit | Angular $U_i,V_i$ in degrees | Integer $U_i,V_i$ as vectors |
|---|---|---|
| 0 | $354,4$ | $(100,-10),(103,7)$ |
| 1 | $83,95$ | $(12,100),(3,107)$ |
| 2 | $172,186$ | $(-100,14),(-97,7)$ |
| 3 | $261,277$ | $(-16,-100),(3,-93)$ |

For example, the angular gap at visit 0 runs from $354^\circ$ through zero to $4^\circ$. The interior of lobe 0 starts at $4^\circ$ and continues to $83^\circ$. The latter interval has width $79^\circ$. This distinction explains the reversal of signs when a cap that closes a single lobe is replaced by a connector crossing an omitted sector.

Use **slot** for position in geometric square order, **visit** for parameter occurrence at the junction, and **label** for the lobe containing a contact. A bit string describing the choice of $U$ or $V$ on four specified passages is yet another notation. The bits $0011$ in the tip model mean two incoming and two outgoing rays. The lobe word $0011$ means two contacts of lobe 0 followed by two of lobe 1. The calculations based on those strings have different meanings.

| Object | What it records | What can be lost by forgetting it |
|---|---|---|
| Anchor $Q$ | A positive square of $G$ through $O$ | Different squares can have the same three labels. |
| Triple $t$ | The labels of $x,y,z$ when $p=O$ | The order on each boundary and the shape of each corner. |
| Completion germ | A half-branch of possible fourth points near $O$ | Several half-branches can come from a single anchor. |
| $n_{Q,i}$ | Signed count on the cap of lobe $i$ near this particular anchor | Opposite signs can cancel at one limit. |
| $n_{t,i}$ | Sum of these counts over all anchors of triple $t$ | Equal and opposite contributions at distinct limits can cancel numerically while paths still have ends. |
| $K_i(t)$ | Signed number of moving triangles through a cut, with the indicated labels | The endpoint data alone generally leave the absolute winding undetermined. |

An anchor is active over the integers when its vector has a nonzero entry. It is active modulo two when some entry is odd. The strongest finite lower bound here is **at least twelve integer-active anchors, at least eleven of them active modulo two**, in either displayed fan under collapse. The distinction will be essential in the final finite calculation.

## From a junction to a finite question

### Why square parity alone can fail

On a generic smooth curve the ordered zero set of the square equations during a generic embedded deformation is a compact one-manifold. Count its ends modulo two after identifying the four cyclic markings. One can calibrate on an ellipse with its single square. For polygons, flatten ears to reach a near-equilateral triangle with three squares. Both give odd parity. A separate parity survives for positive geometric order, since a change of circular order would require two contacts to collide.

Why is compactness safe in the calibration? Near one smooth regular point all small chords lie in a narrow double cone, which excludes perpendicular sides. A single polygonal corner consists of two rays. To put two pairs of adjacent square vertices on them would require parallel lines. To put the two pairs of opposite vertices on them would require both halves of each diagonal through the common tip. Fine convex or concave rounding also works. The extreme projections of four points in convex position on such a graph are adjacent in the hull, while the extreme projections of a square with distinct projections are opposite.

At a junction, distinct parameters can converge to the same point. An odd number of small squares supported there is consistent with global parity. The next question is which *assignments of the four contacts* can carry that parity.

### Algebra on the supporting lines

The square equation can be written as a real four-component residual

$$
 \mathcal L(p,x,y,z)=(p-x+y-z,\ Jp-x-Jy+z)=0.
$$

Substitution of $q_i=a_i+s_i v_i$ gives a linear system in the four real parameters $s_i$. When the matrix is invertible, Cramer's rule and the parameter intervals decide existence. An interior solution with nonzero determinant persists under small movements of the four lines. Thus a collapsing sequence cannot have such a limiting square away from the junction. Corner hits, singular matrices and coincident planar visits need additional work.

There is a useful dual way to exclude an entire family. Write the four columns as $\mathcal L_i v_i$. If one covector is strictly positive on every generator column, a nonzero nonnegative combination cannot vanish. For example, in the four cones generated by $J^i(5,\pm 1)$, the word $0011$ is excluded by the covector $(-1,1,0,2)$. Test both generators of each selected cone. Linearity then tests every ray in that cone at once. The complete short list of covectors appears in [calculation 1](#calculation-1-tip-models-and-separating-covectors).

There are three scales to distinguish when the tip has moved by $h$. At bounded multiples of $h$, rescale to the translated tips. At distances much larger than $h$ but still going to zero, rescale to the common rays. At a positive limiting side, a square newly introduced by the surgery must contain a changed mark. Only one mark can tend to $O$, since distinct vertices of a positive square are separated. This last observation is the origin of the three-letter anchor table.

### The moving family that defeats a determinant test

The angular common rays support no positive square. The integer rays support a whole family $s(V_0,V_1,V_2,V_3)$ for $s>0$. For example, at $s=1$ the first two side vectors are $(-100,100)$ and $(-100,-100)$. The second is the quarter-turn of the first. A determinant equal to zero here has genuine geometric content.

The four outgoing columns have rank three. Eliminate three parameters and evaluate the remaining residual with a covector approaching $(7,-3,100,0)$. On a fixed interval within the straight pieces the result is affine in $s$. A change of sign gives an actual positive square. Under collapse the sign is fixed there. A small tilt of the fourth support in the corresponding direction changes the residual at rate approaching $93s$. It preserves the count on the boundary of the chosen scale range and replaces the singular calculation by one with a definite answer. This device is used twice, for the parity of the model square and for the mixed word $0123$ on the separate caps.

The distinction between these operations is worth retaining. One compares openings of the actual passages. The other closes the lobes separately, so different label assignments are available. See [VI §4](#vi4-tip-models-and-the-sign-of-the-moving-family) and [IX on the integer collar](#ix-the-integer-collar).

### How an opening can hide an anchor

For an anchor at the origin, the three remote marks obey

$$
 Jx-(I+J)y+z=0,\qquad p=x+z-y.
$$

On a choice of one incident half-edge at each remote corner the first equation usually leaves one real parameter. The nonnegative part of that line gives a half-branch or nothing. Its image under the second equation gives a possible direction of the missing mark. An opening that avoids the direction can remove that local realization. If the remote marks sit at corners there may be several branches. Each choice of incident edges must be checked.

In the strict case, sweeping a small arc across the possible directions gives signed counts of crossings. A gap followed by the actual resolution contributes zero in total under collapse. The remaining sector counts sum to zero at each anchor. In the version allowing wall directions, measure the same integers by taking differences of the remote counts at consecutive cuts on the approximants. A telescoping sum gives the identical balance. This replacement is what permits the twelve-anchor result to cover tangencies in the limiting fan.

In the early examples ten local configurations were arranged so that their assigned signs passed the balance tests. An opening could eliminate them in their respective neighborhoods. The whole investigation turns on whether a large square is then forced somewhere else. [The annular argument](#vi81-the-annular-examples-without-floer-theory), [the action comparisons](#vi83-closing-just-some-of-the-lobes) and [the torus proof](#vii5-applying-the-obstruction) answer this question under three different sets of assumptions.

## Coloring the contact words

### How to get a parity equation

Close each lobe separately by a tiny translated tip in its local sector. These four disks are disjoint. Color a mark by its lobe and read the colors in counterclockwise **square** order. A word such as $0123$ is read up to cyclic shift. Reflection reverses that order and generally changes the problem.

For a mixed word, the four boundary parameters range over a product of four circles. The residual $\mathcal L$ takes values in $\mathbb R^4$. Its signed count at a regular zero is zero in total. To see this, compare with a target point outside its compact image. Along a generic path of target points the oriented preimage has the two endpoint counts as its boundary. A collapsed square of side zero cannot interfere because at least two of the disks are disjoint.

Write $L_w$ for the signed count of local shrinking squares of word $w$. If slot $k$ is the contact tending to $O$, its remote triple, starting just after it, is

$$
 t_k=w_{k+1}w_{k+2}w_{k+3}.
$$

Advancing the marking reverses the determinant sign. Under collapse the signed count splits into

$$
 L_w+\sum_{k=0}^3(-1)^k n_{t_k,w_k}=0,\qquad
 \sum_i n_{Q,i}=0.
$$

The first equation is conservation at a word. The second is conservation at an anchor. A pure word $iiii$ instead has odd parity by closing that lobe alone. For a mixed periodic word such as $0202$, the signed equation counts each cyclic deletion twice with equal sign. Divide the integer equation by the repetition number **before** reducing modulo two. The mixed periodic local terms vanish in these fans.

Here are the prescribed odd words after the local calculation. Each list also has the four pure words. A word with two opposite local contributions, as happens for angular $0013$, is even.

| Model | Four words with two copies of each of two labels | Four different labels | Three words with one adjacent double |
|---|---|---|---|
| Angular | $0011,1122,2233,0033$ | $0123$ | $0112,1223,0233$ |
| Integer | $0011,1122,2233,0033$ | $0123$ | $0013,1223,0233$ |

One can think of the odd entries of the sector table as edges between two kinds of vertices. On the left put the possible triples. On the right put cyclic classes of words. Entry $(t,i)$ joins $t$ to the class of $it$. Color this edge red if the entry is odd and leave it uncolored if it is even. If several anchors have the same triple one can use separate rows or add their entries modulo two for this particular test.

Every triple sees an even red degree. Each word sees its prescribed parity. Consequently **each connected component of the graph of available incidences must contain an even number of prescribed odd words**. Indeed the sum of all red degrees on the triple side counts every red edge once, as does the sum on the word side. Equivalently, color any union of available components black. The black word vertices must contain an even number of prescribed odd demands. This is a way of detecting an inconsistency without ever assigning individual edge colors.

For example, $011$ can feed exactly $0011,0111,0112,0113$. If only the first and third entries are odd, this row meets two demands. A third odd entry by itself would violate the row balance. In the angular signed construction the positive sector is 2 and the negative sector is 1, so the two red words are actually $0112$ and $0111$. The three-to-one word $0111$ has to receive a second red contribution. Row $111$ supplies it in sector 0.

### One coloring you can check at a glance

Take the angular fan and try the nine triples $000,111,222,333,011,122,233,300,012$. Every odd word in the table has at least one potential supplier. Mere coverage would allow this list. Consider just the following connected component of the incidence graph. Each edge label gives the sector inserted before its three-letter row. The three shaded demands with odd parity are also marked in words.

```mermaid
flowchart TD
    R["Row 111"] ---|1| W["1111 · odd"]
    R ---|2| A["1112 · even"]
    R ---|3| B["1113 · even"]
    R ---|0| C["0111 · even"]
    C ---|1| S["Row 011"]
    S ---|0| D["0011 · odd"]
    S ---|2| F["0112 · odd"]
    S ---|3| G["0113 · even"]
    classDef demand fill:#FAD7CF,stroke:#AD422F,color:#502219,stroke-width:2px
    classDef row fill:#DBEAF7,stroke:#21567D,color:#103A5A,stroke-width:2px
    classDef even fill:#F4F6F8,stroke:#667787,color:#233547
    class W,D,F demand
    class R,S row
    class A,B,C,G even
```

The whole contradiction can be read from this one component. Word $1111$ must use its sole edge. Words $1112$ and $1113$ cannot use theirs. To have even degree, row $111$ must therefore send a red edge to $0111$. That word needs even degree, so its edge to row $011$ is red too. But row $011$ already has two other forced red edges, at $0011$ and $0112$. Its remaining edge goes to $0113$, which must be uncolored. We have forced three red edges at a row requiring an even number.

The component contains three odd demands. The contradiction is the same if the diagram is read from the bottom up. The next proof removes the need to choose the nine triples in advance.

### A hand proof that nine cannot suffice

This is a way of doing the first incidence exclusion without searching the 94 later supports. Work over $\mathbb F_2$, the integers modulo two. Ignore even rows.

**Step 1. Four pure rows and five disjoint choices.** Each pure demand forces a row $iii$. Each of the following five demands needs one of the displayed triples. To form the list, remove any one letter and start reading immediately after the removed letter.

| Demand | All possible supplying triples |
|---|---|
| $0011$ | $011,110,100,001$ |
| $1122$ | $122,221,211,112$ |
| $2233$ | $233,332,322,223$ |
| $0033$ | $033,330,300,003$ |
| $0123$ | $123,230,301,012$ |

These sets are pairwise disjoint and exclude the pure triples. Nine is the first conceivable total. If there are exactly nine, each choice is unique. Call the first four chosen triples the pair rows and the last the distinct row. Each pair row has a doubled label.

**Step 2. Every label must be doubled once.** The pure row $iii$ already uses its own sector with odd parity. Its other entries must include an odd one. Each such entry goes to a three-to-one word $jiii$, whose prescribed parity is even. To balance this at least one pair row doubles $i$. Indeed every other deletion of $jiii$ has two copies of $i$ and one of $j$. There are only four pair rows, so exactly one doubles each label. The pure row and this pair row must match at their common three-to-one word.

**Step 3. Three pair rows need a fourth red edge.** Each pair row now has two forced red edges, one for its two-to-two demand and one for the three-to-one balance. Its last two entries are therefore both red or both uncolored. In either of the models the three extra odd demands in the rightmost column above have three different doubled labels. Each double is adjacent in the cyclic word. The other two letters are the two cyclic neighbors of that doubled label.

The distinct row cannot supply any of these three demands. Its letters are consecutive around the four-cycle. Inserting a copy of its middle letter at the front puts the two copies opposite each other. Inserting a copy of either end makes an adjacent double, but the other two letters then include the opposite label. For example the distinct row $123$ can give $0123,1123,1232,1233$. None is among either model's three extra demands.

So each extra demand must use the unique pair row doubling its label. That row must use **both** of its remaining entries. The second one goes to a word with an adjacent double of the same label and one of the other letters opposite that label. This new word has even prescribed parity. No other pair row can supply it, since it would have to double the very same label. No pure row can supply it either.

**Step 4. There are only two places to repair three deficits.** The single distinct row must therefore supply three different words, each with an adjacent double. It has only two such insertions, at its two ends. That is impossible.

Thus at least ten anchors must have a nonzero entry modulo two. The later cross-lobe calculation increases this to eleven modulo two and twelve over the integers. The hand proof explains the earlier obstruction in terms of repeated colors alone.

### What the signs add

Modulo two, $+1$ and $-1$ are identical. A row with two positive and two negative germs can therefore look innocuous. Retain signs and the actual sectors. In the original angular construction, for example, $122$ has vector $(-1,-1,1,1)$. For $0123$ the only deletion present in that construction is $012$ at slot 3. Its charge in sector 3 is $+1$. The signed equation reads $1-1=0$.

One can now ask the more forgiving question of what happens if the ten triples are fixed but the signs may change. Solving the signed equations leaves two free parameters in each model. The opposite-lobe intersection conditions then force $n_{011,0}=-2$ in the angular case. In the integer case they force $n_{012,2}=n_{122,0}=-2$. A signed entry of magnitude two needs at least two germs in that sector, and balancing the row needs at least two more. This is why the number of exceptional corners once seemed central.

There are three different counting problems here. Keeping them separate explains the successive bounds.

| Assumptions | Objects counted in **each** model | What became of them |
|---|---|---|
| At most ten distinct triples, incidence parity | 94 supports of size ten | All admit the later cross-lobe obstruction. |
| Ten anchors, at most one with four germs, the others at most two | 96 signed tables, then 36 after the opposite pairs, then 34 after all applicable pairs | All 34 are excluded by the next comparison. |
| Eleven integer-active anchors, including corners | 7,371 candidate multisets, eventually 32 signed possibilities after several changes of counting unit | The same final pair of words excludes all 32 in each model. |

The details of the second line are retained because they show precisely what a two-lobe argument misses. A change in one of the four sectors can alter the absolute winding even when every prescribed parity remains unchanged.

## The torus argument

### Why a dimension disappears

Fix three marks of a square on three prescribed boundary curves. In three real parameters the right-angle equation gives two real conditions. Generically this leaves curves of solutions. The fourth mark can move through a filled disk. When it reaches the boundary of that disk the curve of solutions acquires an endpoint. A compact one-manifold is a union of intervals and circles. Parity sees the interval ends. A circle of solutions has no ends and can carry a whole winding.

Let $A,B$ be disjoint closed Jordan disks. Follow one mark on each boundary. Their parameter space is $\partial A\times\partial B$, a torus. A loop has a pair $(m,n)$ of signed turn counts. Cutting the torus along its two generating circles shows that two loops with counts $(m,n)$ and $(r,s)$ have algebraic intersection

$$
                         ms-nr.
$$

Indeed a horizontal generator crosses a vertical one once positively, a vertical crosses a horizontal once negatively, and two parallel generators can be moved apart. Bilinearity gives the formula. For example $(2,-1)$ and $(1,1)$ give three. Any representatives of these two classes must meet.

### The six difference vectors

A moving square has six unordered pairs of vertices. With consistent directions every difference vector is a fixed nonzero complex multiple of $x-p$. Thus they all have the same winding on a closed path. A vector joining two disjoint disks has winding zero, since we can contract its ends inside the disks without making the vector zero.

Now suppose a boundary mark on $A$ occurs with a second mark of $A$. Push the second mark slightly inside if necessary and contract it to a fixed interior point. The vector from it to the first mark winds exactly as often as that first mark traverses $\partial A$. This number has to be the zero already computed from a cross-disk vector. **Repetition of a color kills the winding in that boundary coordinate.**

Thus the word $ABBB$ can contribute a degree to the singleton $A$ coordinate, while the repeated $B$ coordinate has degree zero. For $BAAA$ the roles reverse. Align the two systems so that the retained positions are the same ordered $A,B$ pair. A meeting on this torus would determine the same completed square. One remaining point would have to lie in both disjoint disks. The projections are therefore disjoint. If both systems close, their vectors are $(m,0)$ and $(0,n)$, and their determinant gives $mn=0$.

### The two ten-row constructions

Here is the quickest numerical use of this idea. In the angular model keep lobes 1 and 3. Only $111$ and $333$ from the original list remain on that pair. Their sector vectors are $(-1,1,0,0)$ and $(1,0,0,-1)$. Each is positively ordered on its own lobe.

For a single such pure anchor of label $j$, measure the winding on the terminal cut of lobe $i$ by

$$
 M_{i,j}=\frac{1-n_{jjj,j}}2-
          \sum_{i<_{\rm cyc} k<_{\rm cyc}j} n_{jjj,k}.
$$

Read the interval forward, excluding its endpoints. The half-integer-looking term is an integer by pure parity. Its origin is the omitted zero triangle in the boundary count, calibrated on an ellipse. The sum records the directions crossed when moving the cut to the other lobe. [The single-lobe proof](#viii4-computing-the-winding-from-a-single-lobe) gives the version with multiple pure anchors and different orders.

For $i=3,j=1$ the intermediate sector is 0. For $i=1,j=3$ it is 2. Substitution gives

$$
 M_{3,1}=(1-1)/2-(-1)=1,\qquad M_{1,3}=(1+1)/2-0=1.
$$

There are no uncancelled ends in the two relevant systems. The torus would have to contain disjoint representatives of a meridian and a longitude. The same calculation for the integer pair $0,2$ gives $M_{2,0}=M_{0,2}=1$.

The earlier proof [compared separate and joint closures](#vii4-comparing-separate-closures-with-a-joint-closure). It used the change of a boundary function contributed by the small connector square and the other lobe's square. The later calculation gets the same obstruction from a single closed lobe at a time. It also permits arbitrary two-to-two squares, which the earlier comparison excluded. Both proofs remain useful, since the first one handles other choices of connector data.

### Local cancellation has a location

A positive endpoint with sign $+1$ and one with sign $-1$ near the very same ordered limiting square can be joined in a tiny neighborhood. The added arc changes no passage count at distant cuts. Another family differing in both remaining labels cannot approach this join. A meeting would put two distinct limiting square vertices at the one common junction.

If those two ends converge to different squares, a joining arc might have to cross another family. A zero sum of endpoint coefficients over the entire word cannot justify the same step. That distinction explains much of the gap between ten anchors and arbitrarily many.

## Cutting the torus

A closed path has a homology class. An open path has a start, a finish and a signed number of crossings of any fixed cut. Those quantities depend on the cut. Four ways of using that dependence survived the investigation.

### The correction for closing paths

Cut the torus into a square. Write $h(\alpha)$ for the two signed passage counts of an open system. Join its ends inside the cut square by a chain $L_\alpha$, and do the same for $\beta$. Since the actual paths are disjoint,

$$
 \det(h(\alpha),h(\beta))=
 I(\alpha,L_\beta)+I(L_\alpha,\beta)+I(L_\alpha,L_\beta).
$$

The three terms count crossings introduced by the joins. This follows by expanding the intersection of the two closed chains. It is a way to find the exact error in an attempted extension of the closed-path proof. The individual terms can change with the chosen joins while their sum remains fixed. If each set of ends can be joined in a separate empty strip and the other coordinate does not wind, the original product obstruction returns. [VIII §3.4](#viii34-a-case-with-arbitrarily-many-uncancelled-ends) translates those strips into conditions on a pair of polygonal contours.

### A coloring of the boundary of the cut square

Color one family $a$ and the other $b$. Use inverse letters for negative crossings of an oriented side of the square. If the bottom and left words are $U,V$ in their increasing directions, the oriented boundary word is

$$
                         UVU^{-1}V^{-1}.
$$

A path entirely between two boundary crossings pairs opposite letters of the same color. Two disjoint paths cannot pair alternating boundary points. An innermost pair can therefore be erased, and erasing repeatedly must finish the word unless some crossings run to interior endpoints.

Take $U=a^3$ and $V=b^2$. Every possible surviving $a$ pair would interleave every possible surviving $b$ pair. One family must send all its letters to ends. This costs at least six $a$ ends or four $b$ ends. A supply of two of each fails, although it is easy to balance their signs.

There is a second reason to keep this version. The words $U=aba^{-1}b^{-1}$ and $V=a$ have zero determinant of total signed counts. The commutator is still nontrivial after free cancellation. This detects the **order** of the crossings which the two integers discarded. [Calculation 5](#calculation-5-noninterleaving-crossing-words) allows any number of colors and computes the minimal numbers of endpoints by recursion on subwords.

### A height on the cylinder

If just one family closes, unwrap the first parameter. The lifts of a closed family of class $(0,n)$ define an integer height $H$ by signed intersection from a basepoint. Going once around the unwrapped direction adds $n$. An arc of the other family cannot change height. For endpoints represented in one period its net travel $w$ must satisfy

$$
                        H(f)-H(e)=-nw .
$$

For instance, at $n=3$ an endpoint at height 1 can reach one at height 7 only with $w=-2$. It cannot reach one at height 6. This also works in two different projections of the same path. Since $w$ agrees, the difference between the two heights must be the same at both ends. This was an early form of the simultaneous projection idea.

### Closing several words together

Sometimes every word one cares about has unpaired ends. On one common torus make a matrix $E$ of signed endpoints, one row per actual limiting configuration and one column per word. A second matrix $W$ records the two passage counts. If $Eu=0$, the linear combination $u$ can be closed locally and has class $Wu$.

Use two collections of words whose two unretained labels differ across collections. Then every vector in $W_1(\ker E_1)$ must have zero determinant with every vector in $W_2(\ker E_2)$. If one image fills the plane, the other vanishes. Even when both images are one-dimensional, they must be the same line. The [example in IX §8](#ix8-closing-different-words-together) combines $2300$ with $2320$ and $2311$ with $2313$. All four systems can be open. Their sums would have classes $(-1,*)$ and $(0,1)$. Whatever integer replaces the star, the determinant is $-1$.

## How a surviving table failed

One angular modification replaced $033$ by $330$ with positive sector 0 and negative sector 3, and reversed the signs at $333$. All other rows stayed fixed. It survived the first two-lobe tests. In particular $M_{1,3}=0$ and $M_{3,1}=1$. The old product is now zero, exactly as required. What information is still available?

### Change the base lobe and hold the remote triple fixed

Write $K_i(t)$ for a cut count on lobe $i$ with remote assignment $t$, and $\ell_i(t)$ for its local ray contribution. Each remote triple has an unknown initial count $R_t$. As one moves around the junction, the difference of two consecutive remote counts is the signed amount crossing the intervening cap. With a fixed choice of origin,

$$
               K_i(t)=R_t+\ell_i(t)+\sum_{k=0}^i n_{t,k}.
$$

In particular, if $t$ is absent, two cuts using that same triple have difference $\ell_i(t)-\ell_j(t)$. The unknown disappears. If one of the cuts is on a repeated label and its path system closes, the difference determines the other count absolutely.

Consider $t=223$. The local values on lobes 0 and 2 are $-1$ and $0$. The triple is absent. In $2223$ the first label repeats, and its only possible contribution comes from the single pure anchor $222$. There is no shrinking end. A total signed count of zero at this sole candidate permits local closure. So $K_2(223)=0$, which forces $K_0(223)=-1$. The same comparison of $2300$ with $0300$ forces $K_2(300)=-1$.

Now align $0223$ and the cyclic rotation $0230$ of $2300$. Keep slots 0 and 1 on the common torus $C_0\times C_2$. The remaining assignments are $(2,3)$ and $(3,0)$. They differ in both slots. Each system has one repeated retained label. Up to the choice of orientations the classes are $(-1,0)$ and $(0,-1)$. Their intersection is nonzero.

This is the advantage of using four colors on a two-dimensional torus. The two retained labels choose the torus. The others make a meeting impossible. A *different* occurrence of those labels fixes a winding that was unknown in the first calculation.

### The last eleven-anchor cases

For two equal labels at slots $k<l$, cut that boundary circle at a regular point. Let $I_{kl}$ record whether $l$ occurs before $k$ in the resulting interval. Two distinct square vertices cannot pass through each other on that circle. The indicator changes only when one of them passes through the cut. Summing the changes along all paths therefore gives

$$
                   h_l-h_k=\sum_e S(e)I_{kl}(e).
$$

Here $h_j$ is the oriented count in slot $j$, including the marking sign. This determines differences even for paths which cannot be closed. The same ordered anchor must give consistent comparisons in every word in which it occurs.

The eleven-anchor proof first reduces the equations modulo two, then lifts to bounded signed integers, solves the order equations and **reduces those very integers again modulo two**. Why go back? In the last 32 cases the relevant endpoint coefficients have magnitude two. They can block oriented closure over the integers while permitting closure over $\mathbb F_2$. The signed equations have already fixed the missing information. For $2300$ and $2311$ on $C_2\times C_3$, reduction gives $(1,0)$ and $(0,1)$. The determinant is one modulo two. Running two unrelated feasibility tests would let the same physical family choose different windings.

The table in [IX §6](#ix6-eleven-anchors-and-reduction-modulo-two) follows the changes from supports to parities to signed lifts. [IX §7](#ix7-a-version-with-arbitrarily-many-active-anchors) keeps the order correction as a sum of inversions over arbitrarily many anchors. The answer for $0223$ and $2300$ then depends on whether either of two specified sums attains an exceptional value. Repeating positively ordered pure anchors cannot produce that value.

## Three arguments about area

The same area difference appears in three different calculations. Their hypotheses and logical roles are distinct.

### Diagonals as a rotation problem

An inscribed square is a pair of points on $C$ whose diagonal rotates through a quarter-turn about its midpoint to a second pair on $C$. Thus the problem can be placed on a product $C\times C$ in four-dimensional space. Here the product is a Lagrangian torus, meaning that the symplectic area form restricts to zero on its tangent planes. The earlier torus intersection argument lived *on* a two-dimensional surface. This version studies a torus and its rotated image inside a larger space.

The proposed argument in VI uses the homology of a chain complex associated with that rotation. For one geometric square there are four ordered choices of a diagonal. A complex of dimension four with homology of dimension two has differential of rank one, since $\dim H=\dim C-2\operatorname{rank}\partial$. The differential decreases a quantity called the action. A grading computation then specifies which two of the four choices must have larger action. With the appropriate closing paths the actions reduce to complementary sums of ordinary oriented areas.

The delicate part is the comparison operation. Changing the tip can create distant squares. The proposal makes that change on short chords and undoes it on long chords by conjugating the rotation with an area-preserving motion cut off according to chord length. It also transfers area between the two halves of an individual passage, keeping its total fixed. This is how the equality case enters.

Write $E=A_0+A_2$ and $B=A_1+A_3$. The proposed necessary inequalities for collapse are $E>B$ in the angular model and $E<B$ in the integer model. They are recorded with the status of the original argument. The elementary torus exclusions use neither inequality. For example $(5,3,2,1)$ satisfies the proposed angular inequality. It still fails the torus test **when the specified pair data are present**.

For several separated junctions, the corresponding list of favored actions must admit a matching to complementary actions. The example $7,6,3$ with total area 10 fails the strict version because the largest and smallest sum to exactly 10. The [multi-junction calculation](#vi7-several-junctions-and-a-test-without-a-valence-bound) distinguishes the cases where strictness was established in that proposal from those retaining only the weak inequality.

### Integrating a pointwise count

Fix a cut $p$. A signed count $K_D(p)$ of the neighboring boundary pairs with the fourth vertex inside changes by $-S$ when the cut passes a square mark of sign $S$. Place a constant value on each of the four boundary arcs of a square, jumping by $2S$ at a mark and normalizing the four values to have sum zero. Denote this function by $b_Q$. Calibration on an ellipse fixes the additive constant in

$$
                    -1-2K_D(p)=\sum_Q b_Q(p).
$$

For a single positively ordered square the arc colors alternate between $+1$ and $-1$. Integrating against $\lambda=(u\,dv-v\,du)/2$ gives the signed area difference. Keeping the entire function distinguishes a change of coefficient on one lobe from a change on another. This is why a scalar area comparison can leave a range of proportions while a torus argument excludes all of them. [VII §7](#vii7-the-area-carried-by-the-same-integer) also expresses the area by integrating a tangent dot product over pairs of opposite contacts, with a half contribution from the diagonal in the regularization.

### Area of the moving fourth vertex

A moving square satisfies the identity of one-forms

$$
                    \lambda(p)+\lambda(y)=\lambda(x)+\lambda(z).
$$

Write the two opposite pairs as the center plus and minus a vector. Passing to the other diagonal rotates that vector without changing its radial area form. This proves the identity immediately. Integrating along a path computes the signed area of the missing vertex from the three contacts.

If the contact windings are one traversal of lobes $i,i+1,i-1$ respectively, the missing track has signed area $A_{i+1}+A_{i-1}-A_i$. For the exterior paths in XI its winding on the lobe interiors is concentrated on $D_{i+2}$ with value one. Hence the area outside the lobes is $B-E$ for an even start and $E-B$ for an odd start. In the numerical example above those numbers are $-3$ and $+3$. The sign records multiplicity and orientation. It is quite possible for a plane loop to enclose a positively wound region and still have negative total signed area.

## Sweeping the filling with a moving leg

Color each triangle by the side of the boundary occupied by its missing point. On a square-free portion of the triangle locus this color cannot change. Apply the following argument to each side separately.

### Counting descents instead of squares

Move a triangle $p,x,z$ and sweep the straight segment from $p$ to $x$. An arc of triangles gives a rectangle of parameters. Its boundary is the two contact tracks and the two end segments. When we sum over the marked arcs, the end segments go once around each geometric square. To understand the remaining two tracks, sweep the *forward interval of the parameter circle* from $p$ to $x$.

At a full square, read the ranks of its vertices along the curve in geometric square order. The number of times the four forward intervals pass a fixed cut is the number of descents, including the wrap back to the first rank. The orders $0123,0321,0213$ have respectively one, three and two descents. Positive order occurs with odd parity and reversed order with even parity. The summed boundary travel is therefore odd.

About a test point $a$ off all relevant boundaries this gives a parity of coverage

$$
 \#\{\text{leg sweeps through }a\}
 \equiv \mathbf1_D(a)+\sum_Q\mathbf1_Q(a)\pmod 2.
$$

Replace the segment by any continuous path from 0 to 1 in the model square, transported by $w\mapsto p+w(x-p)$. The corresponding four end paths replace the four straight sides of each square. In particular, use a quarter of the circumcircle. The four arcs then go around its circumdisk.

### A lower bound with arbitrarily long protrusions

Put $r=\operatorname{dist}(a,\partial D)$ for an interior point $a$. Suppose the greatest square side is below $\sqrt2\,r$. No full-square circumdisk can contain $a$. The preceding parity forces a short circumarc of a moving triangle through $a$. Looking from $a$, the four marks $x,y,z,p$ have successive bearings $45^\circ$ apart. If the first and last distances are $s,t\ge r$, the two middle distances are

$$
                       \sqrt2s+t,\qquad s+\sqrt2t .
$$

Both are at least $(1+\sqrt2)r$. In the interior version both lie in the closed filling. For example, let the unit disk be contained in a polygon. Suppose beyond radius $2.4$ the polygon's filling lies within $10^\circ$ of the four coordinate axes. No two such directions are $45^\circ$ apart. A square of side at least $\sqrt2$ follows, however far the arms extend.

The straight leg gives a different condition, a segment of length at least $2r$ passing through $a$. The argument also yields a connected family on the angle torus. The two distant contacts can be required to be boundary points while two signed distances of the near contacts wind around zero. Still another version follows an angle continuously from $90^\circ$ to $135^\circ$. An example in [X §7](#x7-one-path-over-an-interval-of-angles) allows directions near $0^\circ,45^\circ,180^\circ,217^\circ$. Both endpoint tests can pass separately, yet no one pair of distant components can carry both ends of the deformation.

### The two colors on the graph of triangles

An affine solve on each triple of polygonal edges gives a finite graph of possible moving triangles. Keep the starting parameter and the two lifted forward separations. Zero and one full turn have different meanings. At a junction this preserves which occurrence of the same planar point a contact is using.

On a regular edge of the graph, a strict interior witness forces the interior color throughout, and a strict exterior witness forces the exterior color. If both appear, the intermediate value theorem already supplies a persistent square on nearby curves. When the whole completion rides on the trace, allow both choices. At a singular vertex one must also allow the extra branches created by perturbation.

For a vanishing endpoint $e$ let $m(e)$ mark the edges traversed by its forward subwalk. For example, on a six-edge walk starting at visit 4 and advancing three edges, this is $(1,0,0,0,1,1)$ in order $0,\ldots,5$. Each color must be able to express the all-ones vector as a sum of $m(e)+m(f)$ with $e,f$ connected on that side. This is stronger than finding a separate partner for each edge.

The next step uses **one binary variable per square type shared by both colors**. Each geometric square contributes its four rotations to both systems. Conservation at every graph vertex is a linear equation over $\mathbb F_2$. Two independently consistent colorings may therefore be jointly inconsistent. At the geometric level, a single connected component for each face and side must also sweep that face for *every* fixed model path. [X §§4–5](#x4-limiting-paths-retain-the-visits) prove these statements for more than one junction.

## The simultaneous projections

### Why the old determinant vanished

On one resolved curve both boundary marks lie on the same parameter circle $S$. Ordered distinct pairs form $(S\times S)\setminus\Delta$, where $\Delta$ is equality of the two parameters. Write a pair as its first coordinate and its positive forward separation. The first is circular, the second lies in an open interval. The result is an annulus. Every closed path has equal winding in the two original coordinates. The determinant of $(m,m)$ and $(n,n)$ always vanishes.

The useful information survives at the ends of the *open* paths. Remove small neighborhoods of the pairs of visits where the contacts can shrink. On the first annulus draw $(p,x)$ and $(z,p)$ for each triangle. On a second one draw $(x,z)$ and $(z,x)$. A pair of a fixed type determines the triple. An intersection between the two types in the same drawing forces the fourth contact. Under collapse neither drawing can have such a crossing on the retained portions.

A proposed pairing of ends now makes four copies of each path. They all have to pair the same two underlying ends. Only the cyclic order in which the ends appear at each small deleted disk differs between the drawings.

### Turning circular order into an intersection number

Shrink each deleted disk at a distinct visit pair to a vertex. Keep the order of the strands around it. If $\rho$ advances by one place at a vertex and $\tau$ exchanges the ends of each edge, the cycles of $\rho\tau$ trace the boundary curves of a thickening of the graph. Write their number as $f$. With $v$ vertices, $e$ edges and $c$ components,

$$
                         2g=2c-v+e-f.
$$

The right side computes twice the sum of the genera after capping the boundary curves of the thickening. A crossing-free drawing in an annulus also sits on a sphere after its two ends are capped. A positive genus in either drawing is impossible. For example, the reduced adjacent drawing with $c=1,v=4,e=8,f=4$ requires $g=1$. Changing the relative pairing so there are six faces gives $g=0$. This is an obstruction that can tell two graphs apart even when their lists of whole-curve winding numbers coincide.

In the angular fan the positive-order exterior ends consist of six of each sign. There are $6!=720$ ways to pair them. Of these, 29 pass the adjacent drawing, 146 pass the opposite drawing, and 16 pass both. Keeping the interior constraints while preserving every exterior arc leaves 12 exterior matchings. Twenty joint matchings give those twelve exterior matchings. The 12, 20 and the two patterns below count different objects.

### Why the paths cannot acquire another turn

After 56 compatible joins the 120 local ends have become eight. Each join was required to respect the color, the ordered visit data and the adjacency of ends in all four copies. An interior join can concatenate original arcs. A second computation performs 46 interior joins and leaves every exterior arc intact.

In the eight-end computation the four advancing paths have first-parameter increments $d_j=1+4n_j$, since one lap has length four. Following the boundary curves of the adjacent drawing gives four times their windings, up to a common sign,

$$
 2(d_1+d_2),\quad -2(d_3+d_4),\quad
 d_3-d_1,\quad d_4-d_1,\quad d_3-d_2,\quad d_4-d_2 .
$$

A simple closed curve in an annulus winds zero or once in either direction. For a connected thickening at most two of its boundary curves can wind nontrivially, since only two complementary disks can contain the two capped ends of the annulus. The first two expressions are both $4$ modulo eight, so both are nonzero. The remaining four must vanish. Consequently all four increments are equal and have absolute value one. Their congruence forces $+1$.

| Type of travel | Exterior | Interior after joins |
|---|---|---|
| Even exterior | $0\to1,\ 2\to3$ | $1\to2,\ 3\to0$ |
| Odd exterior | $1\to2,\ 3\to0$ | $0\to1,\ 2\to3$ |

The unjoined exterior computation recovers the two long paths individually. Eight other exterior paths return with zero net travel. This concerns the ten arcs meeting the cuts. Extra closed components may be present. In the even-exterior case an actual exterior circle of degree $-1$ must occur.

### Consequences in the plane

The full signed counts including circles agree in both patterns. For example, at a regular cut on an odd lobe the exterior counts in roles $(p,x,z)$ are $(-1,0,0)$ and the interior counts are $(0,-1,-1)$. In the even-exterior pattern the long exterior paths give $(0,1,1)$ at this cut, and the extra circles supply $(-1,-1,-1)$. In the odd-exterior pattern the long paths already give the required values.

At any convex corner of an odd lobe, the two interior neighbor counts force two nonshrinking configurations in the limit, one with $x$ at that corner and one with $z$ there. One proves nonshrinking by approaching on the arm forbidden to a local interior completion. If the whole walk lies in a cone there of opening less than $90^\circ$, it cannot accommodate the two perpendicular sides from the corner to the other points in the closed filling. Even the borderline local angle $45^\circ$ is covered by this argument.

There are further restrictions involving the junction itself. At each visit one returning path changes the incoming choice of $p$ to the outgoing choice. It crosses the visit at positive size. With $O=0$ this gives a remote pair $x,z=Jx$ with $x+z$ in the closed exterior. The forward interval from $x$ to $z$ must have real angle change $90^\circ$ after adding the appropriate tip gaps. These intervals must cover the four visits, and another interval must miss visit 0. The [proof of the angle lift](#xi-which-remote-pairs-can-carry-these-returns) explains why an extra revolution is disallowed.

Finally, when the twenty local exterior image directions are unshared by remote positive-size branches, the windings of ten paths on the exterior cells are independent as vectors. A tiny transverse test segment at a private ray detects a single winding jump. The ten signed areas are all integer multiples of the one number $E-B$, yielding at least nine independent relations on the cell areas. Each of the eight returning tracks then has to wind with both signs somewhere outside the lobes. A vector relation on areas need not be an independent condition on the polygon's vertex coordinates. This is one of the reasons the last deduction does not settle the case.

## Trials and limits

This section records approaches that were useful in finding the arguments, including those which never became proofs. A failed implication can sometimes be demonstrated on a much smaller example than the construction it was meant to exclude.

### Weighting a signed square count by size

For two disjoint disks a mixed word has total signed count zero. Would large and small squares contribute with a predictable bias if we multiplied each determinant sign by its side length, its logarithm or its square? Searching over pairs of polygons was one early way to test the idea. The following small exact examples were prepared for this collection to isolate the failure. They are tests of this proposed weighting rule.

Use the word $AABB$ with four slots in positive geometric order. Traverse each triangle below in the given positive order. Let $s_1<s_2$ be the two side lengths in that marking. The triangles are separated in the horizontal direction.

| Pair | Triangle $A$ | Triangle $B$ | Signs in order of increasing size |
|---|---|---|---|
| First | $(-6,-2),(0,-9),(3,14)$ | $(10,-4),(10,5),(5,-1)$ | $+,-$ |
| Second | $(3,-14),(-2,20),(-3,5)$ | $(4,-5),(12,-1),(7,3)$ | $-,+$ |

There are $3^4=81$ edge assignments per pair. Substituting the four lines in the residual, testing each determinant and retaining solutions with all four parameters in $[0,1]$ gives the following complete lists. No retained parameter is an endpoint. Edge numbers run from 0 to 2, beginning with the edge from the first vertex to the second.

| Pair | Four edge indices | Squared side | Sign |
|---|---|---:|:---:|
| First | $1,1,2,1$ | $4510867725/74200562$ | $+$ |
| First | $1,1,2,0$ | $310863125/4687922$ | $-$ |
| Second | $0,2,0,2$ | $262798226/7017201$ | $-$ |
| Second | $0,2,0,1$ | $8213024450/177342489$ | $+$ |

In the first pair the weighted sum is $f(s_1)-f(s_2)<0$ for every strictly increasing $f$. The second gives the opposite inequality. Thus no universal sign law of this form holds even for two triangles. [Calculation 9](#calculation-9-two-tests-of-the-signed-size-weights) checks the rational data. The later action argument uses the positions of the selected arcs along the boundary, information the size alone omits.

### Local clearance and the annular examples

The first geometric way past a compatible signed table was to force one triangle family to traverse a prescribed size. On separate closures the small four-color square of word $0123$ has odd count. The only remote candidate of that word in each of the two constructions has side $s_*$. If the four assigned closed disks cannot even accommodate the four vertices at an intermediate size $R$, cut the triple system off there. The small odd collection of ends is left with no partners.

In the angular example $R=100$ and $s_*=1000$. One mark has radius below 3. Its two neighbors must be separated in bearing by less than $94^\circ$, but the allowed intervals force at least $101^\circ$. In the integer example the corresponding bounds are below $91^\circ$ and at least $92^\circ$. These contradictions were unconditional for the described routings. Other routings may put points at all the required radii.

An independent variant follows the homotopy class of the boundary arcs between consecutive square contacts in the plane punctured by the two other contacts. A full twist changes a lifted polar increment by $2\pi$. An angle test modulo $2\pi$ loses that information. [VI §8.1](#vi81-the-annular-examples-without-floer-theory) explains how the ordered-square parity in that class survives an ear deformation.

### Further branches of the search

| Attempt | What can be used | Limitation or successor |
|---|---|---|
| Sample local openings and compare signed lists | Guess a translated tip model with very few squares. | Sampling cannot exclude an assignment on a singular support. The determinant and separating-covector certificates replace it in the stated fans. |
| Vary the six incident directions at the three remote marks | Check the eight choices of half-edges and see how several branches can enter one sector. | A sampled maximum of the net count would be unsafe. Cutting a small circle gives the uniform bound $\sum_i\lvert n_{Q,i}\rvert\le8$ even at corners. |
| Remove both local contributions of one row | Opposite signs suggest that a row might be removable by moving the three remote supports. | Localized translations with an actual clearance calculation were needed for the angular row $122$. The translation and its scope are preserved in [VI §8.4](#vi84-removing-both-contributions-at-row-122). |
| Compare all subsets of the lobes | Deleting a lobe kills triples that use it. Joining others changes the intervening gaps. Alternating subset sums can isolate terms involving every chosen label. | The connector squares and their signs also change. A joined disk needs a fresh winding calculation. A sum of the separate windings can give the wrong answer. |
| Group two or three lobes into a single color | A pair obstruction can be tried on the newly formed disks. | Disjointness, local ends and winding must be recomputed. No additional table exclusions from this regrouping enter the certified counts. |
| Compute the signed count on a grid in the plane | Locate its jumps and test the ellipse normalization on examples. | A grid can miss a narrow cell. The isotopy and boundary-degree argument gives the exact constant. |
| Test only the support of a signed solution | Very fast elimination by a repeated label or a forbidden pair of words. | A free variable or zero aggregate can hide nonzero coefficients at separate limits. |
| Solve for order bits, relax products and try congruences modulo four | A zero product branches into two linear cases. A parity solution may fail to lift. | The final argument solves over the integers inside the geometric bounds and then reduces the actual windings modulo two. |
| Cancel adjacent inverse letters separately in each drawing | Identify many redundant local ends. | A cancellation made independently can change the underlying pairing. The simultaneous procedure tests both copies in each drawing. |
| Add one interior path at a time to the exterior matching | Prune candidates by the genus of the partial drawing. | Pairwise compatibility need not extend to a full matching. The two certified reductions keep one common matching at every step. |
| Try different orders of local joins | Discover small collections of residual ends. | A first small residual list gives no claim of uniqueness. The proofs use specified deterministic joins and a second reduction with all exterior ends kept. |
| Compare turning angles in the projected drawings | The tangent to the three-contact solution is obtained from the two-by-two minors of the three tangent columns of its residual. Pairs of its coordinates give projected tangent directions. | Endpoint tangents alone do not determine the full turns along a path. Interpolated tangent tests were exploratory. The final face proof uses integer increments forced by the embedding. |
| Pass to a limit of the drawn paths | Compact connected limits preserve incidence and the sweep condition. | Uniform or Hausdorff convergence alone does not control line integrals. The finite graph retraction in [XI §6.2](#xi62-exact-limiting-paths) preserves the windings before taking areas. |

For the subset calculation, if $F(S)$ is an observable at a fixed retained lobe $i$ when the additional labels are $S$, the alternating sum $\sum_{S\subseteq R}(-1)^{|R|-|S|}F(S)$ cancels any term insensitive to one of the labels in $R$. For two extra labels the combination is $F(\{a,b\})-F(\{a\})-F(\{b\})+F(\varnothing)$. This is the elementary inclusion-exclusion calculation behind the trial. Applying it to closures demands a common base arc and control over every change of connector.

## What is still missing

The two most successful torus arguments keep complementary information. Separating lobes gives independent winding directions and a strong intersection determinant. Once the curves have been separated one must account for all the endpoints created by the separation. Keeping the whole curve avoids that bookkeeping, at the cost of having a single winding direction. The circular order of ends and the faces of a thickened graph restore some of what was lost.

It is worth isolating the exact logical gap. The projections $(p,x),(z,p)$ and $(x,z),(z,x)$ on the two annuli are embedded away from full squares. The map to $y=x+z-p$ is a different projection. Two different triples may have the same missing point. The two annuli provide no immediate contradiction at such a coincidence.

For example, take a closed planar path consisting of two equal-area loops traced with opposite orientations and joined at a point. Its signed area vanishes and its winding is nonzero on both lobes. This elementary example explains the limitation of a signed-area argument. No assertion is made that this particular path is the missing vertex of a legal family of squares.

In the angular case a collapse would have to realize one of the two patterns on a single walk, obey the signed counts on *every* edge, carry the required remote intervals and satisfy the area identities simultaneously. The additional independence argument assumes unshared image rays. The general case must also handle overlapping image segments, anchors at corners, and additional components. No argument below silently assumes simplicity of the missing track or discards a closing correction.

---

## Directory of proofs

The chapter numbers preserve the numbering used when the results were developed. The earlier constructions are described where their data enter a proof. A conclusion in one chapter should be read with its own hypotheses. A later test may eliminate all of its examples by a different route.

**[VI. Signed areas and diagonal actions](#vi-signed-areas-and-diagonal-actions)**

[1. Result and limitations](#vi1-result-and-limitations) · [2. The four-generator calculation](#vi2-the-four-generator-calculation) · [3. Keeping the old test on long chords](#vi3-keeping-the-old-test-on-long-chords) · [4. Tip models and the sign of the moving family](#vi4-tip-models-and-the-sign-of-the-moving-family) · [5. Constructing the comparison arcs with controlled area](#vi5-constructing-the-comparison-arcs-with-controlled-area) · [6. Conclusion for the two four-visit junctions](#vi6-conclusion-for-the-two-four-visit-junctions) · [7. Several junctions, and a test without a valence bound](#vi7-several-junctions-and-a-test-without-a-valence-bound) · [8. Applying the arguments to the ten-square constructions](#vi8-applying-the-arguments-to-the-ten-square-constructions) · [9. Exact checks](#vi9-exact-checks).

**[VII. A boundary count and the two-disk torus](#vii-a-boundary-count-and-the-two-disk-torus)**

[1. What this proves](#vii1-what-this-proves) · [2. An integer at a marked boundary point](#vii2-an-integer-at-a-marked-boundary-point) · [3. The intersection obstruction for two disjoint disks](#vii3-the-intersection-obstruction-for-two-disjoint-disks) · [4. Comparing separate closures with a joint closure](#vii4-comparing-separate-closures-with-a-joint-closure) · [5. Applying the obstruction](#vii5-applying-the-obstruction) · [6. A general test and the scope of the conclusion](#vii6-a-general-test-and-the-scope-of-the-conclusion) · [7. The area carried by the same integer](#vii7-the-area-carried-by-the-same-integer) · [8. Reproducible checks for the two caps](#vii8-reproducible-checks-for-the-two-caps).

**[VIII. Open paths and crossing order](#viii-open-paths-and-crossing-order)**

[1. Results](#viii1-results) · [2. Keeping only the two three-to-one words](#viii2-keeping-only-the-two-three-to-one-words) · [3. Open paths with different endpoints](#viii3-open-paths-with-different-endpoints) · [4. Computing the winding from a single lobe](#viii4-computing-the-winding-from-a-single-lobe) · [5. What extra anchors must do](#viii5-what-extra-anchors-must-do) · [6. Varying the signs and even the triples](#viii6-varying-the-signs-and-even-the-triples) · [7. Local counts and verification](#viii7-local-counts-and-verification).

**[IX. Cross-lobe comparisons and the twelve-anchor bound](#ix-cross-lobe-comparisons-and-the-twelve-anchor-bound)**

[1. Result](#ix1-result) · [2. A common unknown for four slices](#ix2-a-common-unknown-for-four-slices) · [3. From the counts to the torus](#ix3-from-the-counts-to-the-torus) · [4. A short certificate for the 68 tables](#ix4-a-short-certificate-for-the-68-tables) · [5. Order on an open path](#ix5-order-on-an-open-path) · [6. Eleven anchors and reduction modulo two](#ix6-eleven-anchors-and-reduction-modulo-two) · [7. A version with arbitrarily many active anchors](#ix7-a-version-with-arbitrarily-many-active-anchors) · [8. Closing different words together](#ix8-closing-different-words-together) · [9. Exact verification and scope](#ix9-exact-verification-and-scope).

**[X. Whole-curve sweeps and the graph of triangles](#x-whole-curve-sweeps-and-the-graph-of-triangles)**

[1. Main result and remaining question](#x1-main-result-and-remaining-question) · [2. Proof of the identity](#x2-proof-of-the-identity) · [3. The four rays seen from an interior point](#x3-the-four-rays-seen-from-an-interior-point) · [4. Limiting paths retain the visits](#x4-limiting-paths-retain-the-visits) · [5. Finite tests on the lifted graph](#x5-finite-tests-on-the-lifted-graph) · [6. Moving the two distant contacts together](#x6-moving-the-two-distant-contacts-together) · [7. One path over an interval of angles](#x7-one-path-over-an-interval-of-angles) · [8. Area calculation and scope of the additional ray checks](#x8-area-calculation-and-scope-of-the-additional-ray-checks).

**[XI. Simultaneous intersections in two annuli](#xi-simultaneous-intersections-in-two-annuli)**

[1. Result](#xi1-result) · [2. Why two projections retain information](#xi2-why-two-projections-retain-information) · [3. The finite radial data](#xi3-the-finite-radial-data) · [4. The simultaneous intersection test](#xi4-the-simultaneous-intersection-test) · [5. An integer obstruction from the faces](#xi5-an-integer-obstruction-from-the-faces) · [6. The exterior track and signed area](#xi6-the-exterior-track-and-signed-area) · [7. Tests that use the actual shape](#xi7-tests-that-use-the-actual-shape) · [8. Signed counts including all circles](#xi8-signed-counts-including-all-circles) · [9. How much exterior cancellation is actually necessary?](#xi9-how-much-exterior-cancellation-is-actually-necessary) · [10. Verification and remaining issue](#xi10-verification-and-remaining-issue).

[Back to the reading routes](#reading-routes)

---

## VI. Signed areas and diagonal actions

> The area and grading comparison is a research proposal. The annular and twist arguments in §8.1 stand separately. In particular the later elementary exclusions of the ten-row data do not require the Floer comparison. The two papers cited in §2.1 supply the stated smooth input. The local change of curve and the cutoff construction are the additional arguments under study.

### VI.1 Result and limitations

The external input for the area argument is the Jordan Floer complex of Greene and Lobb. The construction that changes the curve near a junction and undoes the change only for sufficiently long chords is the principal new step.

Let $G$ be a fixed polygonal walk, positively oriented, with no overlaps and with the NP5 exclusion of parallel or perpendicular distinct nonzero edges. Assume genuine corners at the visits under discussion. A resolution is a simple polygon with the same ordered vertex occurrences perturbed slightly. Let $M(P)$ be the largest side of a square whose four vertices lie on the boundary. The square need not be contained in the polygon. Collapse means some resolutions $P_j\to G$ have $M(P_j)\to0$. Persistence is its negation, equivalently a uniform positive lower bound on $M(P)$ for all sufficiently near resolutions of this fixed $G$.

First take four positively oriented polygonal Jordan lobes with closed regions meeting only at $O$. In the following table both directions are measured away from $O$. In a passage $(U_i,V_i)$ the traversal comes in along $U_i$ and goes out along $V_i$. Lobe $i$ goes from $V_i$ to $U_{i+1}$, with indices modulo four. Its area is $A_i$. Write
$$
 A=\sum_{i=0}^3 A_i,\qquad E=A_0+A_2,\qquad B=A_1+A_3 .
$$

| $i$ | Angular $(U_i,V_i)$ in degrees | Integer $(U_i,V_i)$ |
|---|---|---|
| 0 | $(354,4)$ | $((100,-10),(103,7))$ |
| 1 | $(83,95)$ | $((12,100),(3,107))$ |
| 2 | $(172,186)$ | $((-100,14),(-97,7))$ |
| 3 | $(261,277)$ | $((-16,-100),(3,-93))$ |

**Proposed theorem within the Floer comparison.** The following inequalities suffice for persistence.

| Junction | Persistence if | Necessary for collapse |
|---|---|---|
| Angular | $E\le B$ | $E>B$ |
| Integer | $E\ge B$ | $E<B$ |

For example areas $(1,5,2,4)$ are excluded from collapse in the angular case, and $(5,1,4,2)$ in the integer case. The difference may be large. The obvious cyclic shift of the data must also shift the labeling of the areas. The conclusion is independent of the number of positive squares through $O$, corner coincidences away from $O$ and continuations of the family of squares on the integer rays. No hypothesis is made that the remote arcs stay in sectors.

Section 7 gives a simultaneous version for many junctions and an obstruction for more general local models. For the ten marked rows in the earlier constructions, reproduced in §8.2, Section 8 also gives the necessary strict inequalities $A_0-A_3>A_1-A_2>0$ in the angular case and $A_1-A_2>A_0-A_3>0$ in the integer case, with the precise corner hypotheses there. Section 8 gives an independent argument covering the two annular examples described in §8.1 for **both** signs of the imbalance. Arbitrary reroutings of the marked arcs outside the junction are a different question.

### VI.2 The four-generator calculation

#### VI.2.1 Input and conventions

Use $\mathbb C$ for the plane, $Jz=iz$, and $\lambda=(x\,dy-y\,dx)/2$. In $\mathbb C^2$ use the product form and put
$$
 H(z,w)=\frac14|z-w|^2,\qquad
 R_\theta(z,w)=(m+e^{i\theta}d,m-e^{i\theta}d),
 \qquad m=\frac{z+w}2,\quad d=\frac{z-w}2 .
$$
Here positive rotation is counterclockwise and $R=R_{\pi/2}$. With a clockwise convention one can conjugate the coordinates and reverse the marking of the square. We use one convention throughout.

The smooth input is [Greene and Lobb, *Floer homology and square pegs*](https://arxiv.org/abs/2404.05179), especially Definitions 2.3, 2.6 and 2.14, Lemma 2.5, Proposition 2.9, Theorem 2.23 and Sections 3–4, together with the smooth extension in [*Square pegs between two graphs*](https://arxiv.org/abs/2407.07798), Section 2. The following is what is needed.

* Start with a smooth Jordan curve $C$, $T=C\times C$. Use the quarter-turn Hamiltonian with time cutoff, allowing Hamiltonian perturbations off a neighborhood of the diagonal. For admissibility the perturbation must vanish when $|z-w|\le\mathrm{Width}(C)/2$ and near the time endpoints. Width here is the infimum of the diagonal lengths of inscribed nondegenerate rectangles. Require transversality away from the clean diagonal. This condition does not demand a small perturbation everywhere else.
* The complex over $\mathbb F_2$ has one generator for each nonconstant trajectory from $T$ back to $T$. Cappings are taken disjoint from the complex diagonal. Its homology has one generator in degree 1 and one in degree 2. The boundary operator lowers homological grading by one and strictly lowers action on nonzero entries, by the strip energy identity. The proof below only needs the relative Maslov grading and the fact that the two homology degrees are consecutive.
* The action of a pure rotation chord is the integral of $H$ with the angular time factor minus the symplectic area of its preferred capping. The same formula is unchanged by a perturbation identically zero along the chord in a neighborhood throughout the motion.

In applying this input the curve will vary with $j$, and we use the theorem separately for each smooth curve. No compactness theorem for Floer strips on a singular walk is assumed.

#### VI.2.2 Which diagonal has to carry the larger action?

Suppose the only generators are the four ordered diagonal choices of a single transverse counterclockwise square $q=(q_0,q_1,q_2,q_3)$, with the perturbations vanishing in neighborhoods of these trajectories. Assume the curve encounters the contacts in that cyclic order. The two choices $(q_0,q_2)$ and $(q_2,q_0)$ have identical action and degree by the coordinate exchange on the chord and capping. So do the choices based on the other diagonal.

The complex has dimension four, and its homology has dimension two. Hence the differential has rank one. Its nonzero entry has to go between the two pairs. The pair of higher action has higher homological grading. This is a strict inequality. We will use a direct test for which pair is higher.

For positive traversal let $T_i$ be the unit tangent at $q_i$. Define
$$
 \mathcal L(q)=(q_0-q_1+q_2-q_3,\ Jq_0-q_1-Jq_2+q_3),\qquad
 S(q)=\operatorname{sign}\det[\mathcal L_0 T_0,\ldots,\mathcal L_3 T_3],
$$
where $\mathcal L_i$ is the $i$th two-dimensional column block. Advancing one slot reverses $S$. In the two tip models below **the marking of sign $+$ has higher action**.

Here are details of the index comparison, since parity without an index convention could give the opposite conclusion. Let $\tau_i$ be tangent angles lifted along the oriented curve, with $\tau_4=\tau_0+2\pi$. Suppose the forward arcs $q_0\to q_1$ and $q_2\to q_3$ together give the preferred capping. This means that the ordered difference vector along the paired arcs turns by $\pi/2$ as a real increment. Take
$$
 D=\operatorname{diag}(e^{-i\tau_1},e^{-i\tau_3})\,
 \frac12\begin{pmatrix}1+i&1-i\\1-i&1+i\end{pmatrix}
 \operatorname{diag}(e^{i\tau_0},e^{i\tau_2}),\qquad
 \Psi=\pi/2+\tau_0+\tau_2-\tau_1-\tau_3.
$$
The two principal angles $\alpha_1,\alpha_2$ of $D\mathbb R^2$ relative to $\mathbb R^2$ are measured in $(0,\pi)$, reducing each line angle modulo $\pi$. The integer
$$
 h=\frac{\alpha_1+\alpha_2-\Psi}{\pi} \tag{1}
$$
records the relative grading up to the usual fixed convention for origin and sign. To see this, use the tangent frames along the capping arcs to trivialize the reference planes. The linearized rotation starts at the real plane and ends at $D\mathbb R^2$. The lift of its determinant angle is $\Psi$. Close up by rotating the two final lines back through $-\alpha_i$. The winding of the squared determinant of the loop is $-h$. Differences of these windings give the relative Maslov indices, with the same choice of sign for all chords. Equivalently this is the standard definition using a transverse end rotation. A change of capping with zero diagonal winding introduces no extra term. The two factors of the tangent frame are tracked in the order of the input pair.

In orthogonal real bases the unitary matrix has form $O_1\operatorname{diag}(e^{i\alpha_1},e^{i\alpha_2})O_2$. This follows by diagonalizing the symmetric unitary $DD^{\mathsf T}$ in a real orthogonal basis. Thus
$$
 (-1)^h=\operatorname{sign}\det(\operatorname{Im}D)=S(q).
$$
The second equality follows by substituting the four unit tangents into $\mathcal L$, giving $\det[\mathcal L_iT_i]=4\det(\operatorname{Im}D)$.

One can fix the common sign convention for the ordering of $h$ using the ellipse $(2\cos t,\sin t)$. Its only geometric square has contacts proportional to $(1,1),(-1,1),(-1,-1),(1,-1)$. In fact a parallelogram on the ellipse is centered by applying the inverse linear map to a circle, and the equal-length perpendicular diagonals then give these four directions. The displayed marking has $\tau_0=\pi-\arctan(1/4)$, $\tau_1=\pi+\arctan(1/4)$, with the next angles increased by $\pi$. The determinant sign is negative. Its $\Psi$ lies in $(0,\pi)$ and (1) gives $h=1$. The shifted marking has $\Psi\in(-2\pi,-\pi)$ and positive sign, giving $h=2$. The forward arcs for the first marking are the top and bottom arcs. Their total area integral is less than half the ellipse area, since the parameter interval on each is $\pi-2\arctan 2<\pi/2$ and $\lambda$ pulls back to $dt$. By the four-generator rank argument $h=2$ therefore has the higher action and higher homological grading. This calibration uses only the relative grading convention, which comes from the same determinant loop for all these curves.

In the tip models we verify $-\pi<\Psi<0$ for both markings. Then (1) permits only $1,2$, so the positive sign is the higher one. The index calculation is restricted to these models. We do not infer the direction of a differential from the determinant sign alone in a complex with arbitrary gradings.

#### VI.2.3 Evaluating the action

For the preferred forward arcs just described the action is
$$
 \mathcal A_0=\int_{q_0}^{q_1}\lambda+\int_{q_2}^{q_3}\lambda,\qquad
 \mathcal A_1=\operatorname{Area}(C)-\mathcal A_0. \tag{2}
$$
Indeed the rotation contribution to the Hamiltonian integral is the integral of the radial primitive along the rotation chord. It cancels the chord part of the capping by Stokes' theorem. The boundary on $T$ supplies the two integrals in (2). The diagonal complement retracts to the argument circle of $z-w$, so the real increment criterion checks the capping directly.

### VI.3 Keeping the old test on long chords

Assume collapse and fix a small length $d_*>0$ such that in the disk of radius $20d_*$ about $O$ there are just the straight incident walls. Smooth $P_j$ at a scale as small as desired to obtain a Jordan curve $P_j^s$. We may keep the open straight portions fixed, with $M(P_j^s)\to0$. For each fixed $j$ this follows by compactness of squares of side above any fixed positive threshold under uniform convergence. One can round a genuine corner by a graph of a convex or concave smooth function agreeing with the two rays off a small interval. Below the choice of smoothing at the tips is made along with the modifications.

We use a smooth comparison curve $C_j$, obtained by changing only the passages inside a much smaller disk $D$ centered at $O$ of radius below $d_*/100$. Assume the following properties, proved in Sections 4–5.

1. There is a smooth ambient Hamiltonian isotopy supported in $D$ with time-one map $\psi_j$ sending $C_j$ to $P_j^s$. A generating Hamiltonian $f_{j,t}$ vanishing outside $D$ satisfies $\int_0^1\|f_{j,t}\|_\infty\,dt=o(1)$.
2. At sufficiently small scales near $O$ the comparison curve has exactly the specified model square, of side tending to zero, transverse and off all bends. More precisely every square of $C_j$ having some contact in $D$ and diagonal length below $d_*$ is that one. There may be large squares of $C_j$ elsewhere or using the changed walls.

Let $\chi$ on $[0,\infty)$ be smooth, zero up to $d_*$, one from $2d_*$ on, and valued in $[0,1]$. On pairs use the time-one map $\Phi_j$ of
$$
 K_{j,t}(z,w)=\chi(|z-w|)\big(f_{j,t}(z)+f_{j,t}(w)\big).
$$
One may cut off each summand in the other coordinate beyond a fixed large ball, equal to one throughout the bounded region of interest. Indeed a moving coordinate that starts in $D$ stays in its closure unless moved by a derivative of the cutoff on the other summand, and this latter motion is $o(1)$. In the transition band at most one coordinate can be in $D$. The coordinate outside it moves by at most $\|\chi'\|_\infty\int\|f_{j,t}\|_\infty dt=o(1)$ from the length cutoff. These estimates also apply to the inverse flow.

Use the Hamiltonian path that acts first by $\Phi_j$, then by $R$, then by $\Phi_j^{-1}$, on the product $C_j^2$. Insert the first and last stages in intervals on which the angular time cutoff vanishes, leaving the prescribed time endpoints stationary. The perturbations are zero for pair distances up to $d_*$. The width hypothesis in Section 2 holds because $C_j$ has the model square of vanishing diagonal length. The trajectory equation is equivalently intersection of $\Phi_j(C_j^2)$ with its quarter-turn rotation. The rotation preserves pair distance.

* For distance at most $d_*$ the product is unchanged. A square missing $D$ is an actual square of $P_j^s$, and all such squares disappear for large $j$ in the single-junction case. Indeed any shrinking square away from the junction would be confined to a single straight wall or one rounded corner. A graph of a convex or concave function cannot contain four square vertices. The first and last points in the graph coordinate would have to be adjacent on the convex hull of the four points, whereas a square with four distinct projections has opposite extrema.
* For distance at least $3d_*$ the product agrees with $(P_j^s)^2$. To see this, use the inverse flow from a pair in that range. The distance remains above $2d_*$ because the modified disk has diameter below $d_*/50$. There is no square there by collapse.
* A distance in $[d_*,3d_*]$ is the only possible difficulty. If no contact is affected then the actual test already excludes the square. If one is affected, a sequence of such squares limits to a positive square on the original straight walls, with all contacts on the common supports. Here the comparison curves converge uniformly to $G$, and in our construction $f_{j,t}$ has support on strips of vanishing thickness about the incident walls. The active coordinate stays in such a strip, moving with vanishing normal displacement, or near the tip. Even the weaker fact that its limit belongs to the union of the walls inside $\overline D$ suffices. More explicitly, if one coordinate is outside $\overline D$ at the end and was moved only by a cutoff derivative, its partner must be in $\overline D$ at some time, hence in $\overline D$ in the limit. The only possible positive ray square in either model is the integer family $s(V_0,V_1,V_2,V_3)$. Its four contact radii are all greater than $0.4$ times its diagonal length. None can be in $\overline D$ for a diagonal of length at least $d_*$. This excludes the entire transition band.

For the support assertion in the third item, the Hamiltonian constructed below can be taken supported in an arbitrarily thin neighborhood of the moving arcs at each time. All these arcs converge into the fixed closed walls. A coordinate moved by the main term of the Hamiltonian is on this shrinking neighborhood up to the last instant of nonzero main velocity. The other velocity terms have integrated norm $o(1)$. This argument avoids a uniform derivative estimate on the smoothed corners.

Thus, under collapse, the perturbed problem on $C_j$ has only the four ordered generators from its model square. Neither extra intersections of $C_j$ far from $O$ nor original small squares of $P_j^s$ elsewhere in $D$ are counted. The short-chord generators and their linearizations are exact rotation chords. All off-diagonal intersections are transverse. The diagonal remains the ordinary clean one. This proves the claimed admissibility and the reduction to Section 2.

### VI.4 Tip models and the sign of the moving family

Write $U_i,V_i$ as unit vectors in the angular example and keep the displayed scalings in the integer one. All directions at passage $i$ lie strictly inside the cone
$$
 J^i\{(x,y):x\ge5|y|\}.
$$
The certificate in Section 9 establishes the following elementary facts.

1. A nonzero counterclockwise square in the four cones, using more than one label, must have passage order $0123$ up to cyclic shift. A single pair of rays with common tip cannot carry a positive square. In the common-tip model the angular directions give no positive square at all. For the integer directions the only positive family is $s(V_i)_{i=0}^3$, $s>0$.
2. Place the pair of rays of passage $i$ at tip $p_i$. The following infinite models have exactly one positive square, with the indicated ray choices in passage order. The bit 0 means $U_i$ and 1 means $V_i$.

| Data | Tips in order | Bits | $S$ in passage order |
|---|---|---|---:|
| Angular | $(2,0),(0,1),(-1,0),(0,-1)$ | $0011$ | $+1$ |
| Integer | $(203,-3),(15,207),(-394,42),(-13,-193)$ | $0110$ | $-1$ |

All tips lie strictly inside their own exterior angular gaps. The solutions are transverse with all ray parameters strictly positive. In the integer computation the singular four-outgoing assignment is inconsistent with these tips. The case of a single translated passage again uses just two rays. For mixed assignments the full translated wedges stay in their own cones, so the cone test still applies.

For the integer model put $\eta=(7,-3,100,0)$, acting on the four residual coordinates. Then
$$
 \eta\mathcal L_iV_i=0,\quad
 \big(\eta\mathcal L_i U_i\big)_{i=0}^3=(1730,-984,658,-1788),
 \quad \eta\mathcal L(p)=274 .
$$
The negative reference model $p_i^-=k_i(U_i+V_i)$, $(k_0,k_1,k_2,k_3)=(1,1,2,2)$, has $\eta\mathcal L(p^-)=-1514$ and exactly two positive squares.

#### VI.4.1 Which side can the actual resolution take?

This paragraph concerns the integer example with one junction. Use a fixed small interval of positive values of $s$ on the common outgoing family inside the straight walls of $G$. On the four outgoing supports of $P_j$ write
$$
 q_i=A_{i,j}+s_i V_{i,j}
$$
with tips $A_{i,j}\to0$ and directions tending to the specified $V_i$. The first three outgoing residual columns are independent, since the full matrix has rank three with kernel spanned by $(1,1,1,1)$. Use a covector $\eta_j\to\eta$ annihilating these three perturbed columns. Eliminating their parameters with $s_3=s$ leaves the scalar
$$
 h_j(s)=\eta_j\mathcal L(A_j)+s\,\eta_j\mathcal L_3 V_{3,j}. \tag{3}
$$
The eliminated parameters tend uniformly to $s$ on every such fixed interval. A zero would be an actual square there. Consequently on any fixed compact subinterval of the straight family $h_j$ has one strict sign for all sufficiently large $j$. Pass to a subsequence for the sign. On overlapping fixed intervals it must be the same.

Under collapse this sign must be **positive**. Here is a parity justification that does not assume a regular continuation at the terminal bend of the family. Take the modified local arc system constructed in Section 5 with the reference tips of the same sign as (3), using $p^-$ if the sign is negative. That construction and the absence of extra squares at intermediate scales use only agreement of these signs. At the negative sign, the local modified system has two squares. At the positive sign it has one. The original and modified local systems have the same geometric parity inside a fixed counting disk whose boundary lies in the straight portion, well beyond the support $D$. Indeed deform along the embedded arc isotopy of Section 5. No square crosses a counting collar around that boundary. If a changed wall were used there, compactness would give a common-tip square with one contact much nearer the junction than the others, excluded by item 1. On the unchanged portions there is no such square by collapse. For each fixed $j$ smoothed arc isotopies have no vanishing square along the isotopy, by the uniform local graph property of compact smooth embedded families. Mod-two continuation of the square residual on the quotient by cyclic marking gives equal counts inside. A small generic perturbation preserving the collar is sufficient for this argument.

For completeness, total geometric parity on the original generic simple polygon is odd. Flatten successive polygon ears, retaining subdivisions, until a triangle remains and deform the triangle to one near equilateral. A shrinking square would be confined to one or two incident segments, impossible for a square on two rays from their common tip. The near-equilateral triangle has three transverse squares. Cyclic marking acts freely on the positive zero set, and the residual transforms by an invertible linear map, so the mod-two section count is unchanged. Generic small perturbation of each original polygon is harmless by compactness above each fixed positive side threshold. Rounding sufficiently little preserves the transverse squares and adds no vanishing squares by the convex graph argument of Section 3. All original squares are local by collapse. The count two is therefore impossible.

#### VI.4.2 The capping paths and the lifted tangent angles

For any of the model squares, the part of the comparison curve from one marked passage to the next goes out through the corresponding lobe. Outside a small circle cutting the walls its long arc can be homotoped to the short circular interval between its two walls. The disk between this interval and the long arc is on the lobe side and disjoint from the disk for the opposite arc. For a bouquet this follows by cutting off the initial sectors from the disjoint Jordan disks. It remains true for sufficiently close resolutions by simplicity and the pairing of consecutive wall ends. Thus during the paired contraction the difference vector never vanishes.

The remaining paths for $0\to1$ and $2\to3$ lie in opposite angular sectors, each of width strictly less than $\pi$, centered near $45^\circ$ and $225^\circ$. More precisely one may use the cones about these two directions of half-angle $60^\circ$. All short wall pieces and the small interpolations in Section 5 lie in these cones for the indicated paths. The difference vector lies in one open half-plane. Being a square diagonal rotated counterclockwise by a quarter-turn, its real increment must be $\pi/2$. The same argument after a cyclic shift gives the preferred complementary capping.

Let $u_i,v_i$ be the ray angles with the representative near $90i$ degrees, allowing $u_0<0$. In the tangent lift, an incoming contact uses $u_i+180^\circ$ and an outgoing one $v_i$, up to the small direction errors. In fact the turn from the outgoing ray of lobe $i$ to its terminal incoming tangent is $180^\circ+u_{i+1}-v_i$. This follows by completing that arc to the positive simple lobe with its corner at zero and subtracting the turn there from $360^\circ$. Equivalently close the actual remote arc at the intersection of its two supports. The short turn through passage $i$ is $v_i-u_i-180^\circ$. The interpolations have small slope and introduce no extra turn. For the final passage back to zero add $360^\circ$ to the initial angle.

For $0011$ the tangent angles in degrees tend to $(174,263,186,277)$. For $0110$ they are within one degree of $(174,88,176,441)$. Hence $\Psi$ and its cyclic successor both lie strictly between $-180^\circ$ and zero. This verifies the grading assumptions. In particular the relevant action is $\mathcal A_0$ for the angular case and $\mathcal A_1$ for the integer case.

### VI.5 Constructing the comparison arcs with controlled area

The construction has two jobs. The small model must join to the original walls without creating intermediate squares. Also the area integral along **each passage** between its two fixed outer endpoints must stay unchanged so the arc motion is Hamiltonian. There remains freedom to move area from the outgoing half to the incoming half of a passage. This will treat equality of the opposite totals.

Write $U_{i,j},V_{i,j}$ for the actual directions on the two walls, scaled to tend to $U_i,V_i$ respectively. Use the actual tip $A_{i,j}$ as origin of each ray parameter. Take $\varepsilon_j\downarrow0$ bounding all tip and direction errors and the errors of the area integrals on the finitely many unmodified straight pieces. Choose $a=a_j\downarrow0$ with $\varepsilon_j=o(a)$, and smooth the original tips at much smaller scales, with area errors $o(a^2)$. We may take the smoothing so small that the original comparison with the polygon at fixed $j$ is valid. In the formulas $r>0$ is fixed and small enough that parameters up to $5r$ on all the rays lie well inside $D$.

Use a smooth cutoff $\xi(s)$ equal to one up to $r$ and zero from $2r$ on, with values in $[0,1]$. Take $g\ge0$ smooth, supported in $(r/2,3r)$, strictly positive on $[r,2r]$. For an isotopy variable $0\le t\le1$, put on the outgoing walls, beyond the tiny tip rounding,
$$
 q_i^+(s)=A_{i,j}+s V_{i,j}
      +ta\,p_i\,\xi(s)+ta\,\mathbf 1_{i=0}\,N g(s). \tag{4}
$$
Here $p$ is the appropriate translated-tip model and $N$ is fixed below. On the incoming walls take
$$
 q_i^-(s)=A_{i,j}+s U_{i,j}+ta\,p_i\,\xi(s)+c_i(t)\,N_i k(s), \tag{5}
$$
where $k$ is a nonzero nonnegative smooth bump supported in $(3r,4r)$ and $\det(N_i,U_i)\ne0$. The rounding at the tip translates rigidly by $ta p_i$. Use forward traversal in (4) and reverse traversal in (5).

For each passage impose constant integral of $\lambda$ between the fixed endpoints. With $c_i=0$ the change and its $t$ derivative are $O(a)$. The contribution of the last bump in (5) is exactly linear in $c_i$, with nonzero coefficient $-\det(N_i,U_{i,j})\int k$. Indeed the variation of $\int\lambda$ for a fixed-endpoint perturbation is the integral of the determinant of the displacement and the path velocity, and the quadratic term for a fixed-direction bump vanishes. This gives smooth $c_i(0)=0$ and $|c_i|+|c_i'|=O(a)$.

These are embedded disjoint arcs. To check this at the tips, the original infinite wedges with their actual directions and actual tips have disjoint boundaries for large $j$. An intersection of two supporting lines from distinct passages is near zero by their limiting nonparallelism, and any ray intersection there is forbidden by simplicity. The filled exterior wedges are disjoint as well. Their direction intervals at infinity are disjoint, so that intersection without boundary meeting would require containment, which is impossible. Translating the tips along $p_i$, strictly interior to the respective actual wedges, moves the filled wedges into themselves. At the fixed transition radii disjointness follows from positive angular separation and $C^1$ smallness. Roundings can be taken on the wedge side, small enough for all $t$. On each open wall the perturbations at fixed radii are graphs of small slope. Nothing changes outside $D$.

For the Hamiltonian extension, on a moving parametrized arc $c(s,t)$ prescribe the Hamiltonian by integrating the normal velocity form $\omega(\partial_t c,\partial_s c)\,ds$ from one fixed end, with the sign for the chosen flow convention. The integral ends at zero by the area condition, and the prescribed function vanishes near both ends. Its absolute value is $O(a)$ by the uniform speed and length bounds. Extend it on disjoint thin normal neighborhoods by a cutoff equal to one at the arc. Its Hamiltonian velocity has the required normal component, so it moves each arc as a set. Use smooth tubular neighborhoods for each fixed $j$, with widths tending to zero. Their derivatives need no uniform bound. The inverse isotopy also has a generator of integrated supremum $O(a)$, for example by running the arc isotopy backward. This is the isotopy of Section 3.

#### VI.5.1 Checking the intermediate scales

We now use $t=1$. At the scale $a$ the rescaled arcs tend to the translated-tip model on every bounded set. All its positive zeros are transverse and off the tips. The actual straight support solutions near them persist uniquely. A rescaled collapse at any single wall is excluded by straightness or the small-slope graph property. At one tip the two rays and their rounding form a graph of a convex or concave function. Distinct tips of the translated model have disjoint wedge neighborhoods. These observations exclude additional squares at or below bounded multiples of $a$.

For a square at a scale much larger than $a$ use the maximum contact radius from $O$ as scale. A normalized collapse would force all contacts near a common nonzero point of one wall, on a graph of small slope, impossible for perpendicular sides. For any scale up to the fixed local range the limiting normalized square must be on the common-tip rays. In the angular case there is no such square, and we may take any fixed $N$ in (4).

In the integer case the only remaining possibility is a square close to $s(V_0,V_1,V_2,V_3)$, with parameters $s_i$ on the four outgoing walls. We give the details because a cutoff can produce extra squares if its sign is ignored. Let $\sigma=+1$ for the positive model and $\sigma=-1$ for the negative reference. Take $N$ with
$$
 \sigma\,\eta\mathcal L_0N>0 .
$$
Its norm can be any sufficiently large fixed constant. The actual residual (3) has sign $\sigma$ on every fixed positive interval under consideration. On the actual perturbed supports $\eta_j$ annihilates the first three linear columns exactly. A zero of the full new residual therefore requires
$$
 0=h_j(s_3)+a\sum_i\eta_j\mathcal L_i p_i\,\xi(s_i)
                   +a\,\eta_j\mathcal L_0 N\,g(s_0). \tag{6}
$$
For scales tending to zero with scale divided by $a$ tending to infinity the cutoffs are one and the bump zero, while $h_j=O(\varepsilon_j)=o(a)$. The sum approaches the nonzero signed constant of the chosen model. At a positive limiting parameter $s$, all $s_i$ tend to $s$. If $\xi(s)>0$ or $g(s)>0$, division by $a$ gives two contributions of the same weak sign with at least one strict. If both vanish, $s>2r$, because $g$ stays positive at $2r$. All $\xi(s_i)$ then vanish exactly. The first term has strict sign $\sigma$ and the last term has the same weak sign. This proves absence of intermediate squares, including where the residual of the original four supports is arbitrarily small. The same argument works for the parity comparison with the negative model.

#### VI.5.2 Forcing the direction at equality

Let $B_i^{\rm arc}$ denote the area integral along $C_j$ from its model contact $q_i$ to $q_{i+1}$. This includes the entire intervening remote lobe. The primitive accumulated from the fixed incoming end of passage $i$ to the contact changes by minus the change on the outgoing part, up to $o(a)$, since the full passage integral is fixed. The small pieces from the tip to the actual contact are $O(a^2)$ in radial gauge. Thus, writing $\delta_i$ for the first-order change of the outgoing arc integral divided by $a$, we have
$$
 \begin{aligned}
 \delta_i &= \det(p_i,V_i)\int\xi
        +\mathbf1_{i=0}\det(N,V_0)\int g,\\
 B_i^{\rm arc}&=A_i+a(\delta_i-\delta_{i+1})+o(a),\\
 \mathcal A_0-\mathcal A_1
       &=E-B+2a\sum_i(-1)^i\delta_i+o(a). \tag{7}
 \end{aligned}
$$
Here the integrals are over the outward parameter and $p_i$ are model tips. The formula follows directly by varying the radial primitive, whose endpoint correction at the old tip is $O(a\varepsilon_j)$. The total area is unchanged from $P_j^s$. The errors in the unmodified arcs are $o(a)$ by choice of the scales.

For the angular model choose $\det(N,V_0)$ sufficiently negative so that the coefficient of $a$ in (7) is negative. For the integer positive model $\eta\mathcal L_0N=\det(N,V_0)$, so making this sufficiently positive simultaneously preserves (6) and makes that coefficient positive. The adjustment need only be fixed before sending $a$ to zero.

### VI.6 Conclusion for the two four-visit junctions

Assume collapse. For the angular case Sections 3–5 produce exactly four ordered generators based on the $0011$ tip square. Its positive marking starts at passage zero. Section 2 requires $\mathcal A_0>\mathcal A_1$. If $E<B$ the limiting difference in (7) is negative, and if $E=B$ the chosen first-order term is negative. Both are impossible.

For the integer case Section 4.1 selects the positive outgoing residual in (3). The unique $0110$ tip square has negative determinant in passage order, so now $\mathcal A_1>\mathcal A_0$. The opposite choice of the first-order term in (7) excludes all $E\ge B$.

The deformation used for this contradiction does not physically replace the original polygon by a new resolution free of macroscopic squares. In particular a changed wall can make arbitrarily many such squares. The long-chord Hamiltonian comparison in Section 3 removes exactly that difficulty in the auxiliary Floer problem.

### VI.7 Several junctions, and a test without a valence bound

#### VI.7.1 Ordering the area sums

Suppose there are $m$ angular junctions, up to similarities and consistent relabeling, and no other multiple points. More generally one may include integer junctions if the sign in (3) is positive at each of them along the candidate sequence. In this statement the four portions at a junction are assumed positively arranged and separating, as for a bouquet with further positive lobes attached to its branches. More precisely, cutting out a small disk leaves the four resolved long arcs paired from $V_i$ to $U_{i+1}$, each cutting off a disk on its lobe side, with the four disks disjoint. Each portion can contain other junctions. Measure its area by the signed primitive on the portion from one visit to the next, with the chosen junction as origin. These four positive areas add to the same total area $A$ at each junction.

Let $g_v$ be the even total at an angular junction $v$, and the odd total at a positive-residual integer junction. Write the resulting $m$ numbers in decreasing order $g_{[1]}\ge\cdots\ge g_{[m]}$.

**Necessary conditions for collapse in this setting** are that $m$ is odd and
$$
             g_{[k]}+g_{[m+1-k]}>A\quad (1\le k\le m). \tag{8}
$$
In particular an excess at one junction may be insufficient to compensate a deficit at another. For example, if $A=10$ and the three favored totals are $7,6,3$, the first and last add to exactly $10$, which fails the strict test.

Choose disjoint modifications as in Sections 3–5 with a common small scale $a$ and a common cutoff length below all separation lengths. The Hamiltonian is the sum of the local plane Hamiltonians in the cutoff formula. On the transition band, affected contacts must be near one junction, and two affected coordinates near different junctions cannot occur there. A sequence of shrinking squares elsewhere would have to limit to another multiple point, already treated, or a regular wall or a rounded corner. Thus we get $4m$ generators. The local geometric parity at each of these junctions is one by the embedded arc comparison of Section 4.1, proving oddness of $m$. The sign of the integer residual cannot be inferred separately from total parity when several junctions are present. This is why it is a hypothesis here.

At each junction the forward arcs still give the preferred capping. The proof using disjoint disks in Section 4.2 works on the actual smooth long portions. The tangent computation uses the total turn of the closed simple portion, also unaffected by the further attachments. The determinant grading uses the same index origin throughout the one complex. There are $2m$ higher generators and $2m$ lower ones. They have only the two consecutive gradings of (1). The differential has rank $2m-1$ from higher to lower. Therefore a nonzero minor matches $2m-1$ distinct higher generators to as many distinct lower ones, decreasing action strictly.

Let $g'_v$ be the actual higher action at the modified junction and $A'$ the area of the comparison curve. Each number $g'_v$ occurs twice in the higher list and $A'-g'_v$ twice in the lower list. Even allowing one unmatched entry on each side, the $(2k-1)$st largest higher action must exceed the $2k$th largest lower action. Indeed at least $2k-1$ among the largest $2k$ lower generators are matched. This gives
$$
 g'_{[k]}+g'_{[m+1-k]}>A'.
$$
At every junction choose the first-order transfer of Section 5.2 to **decrease** its higher action by a strictly positive multiple of $a$. These choices are independent. A complete passage at any other junction keeps exactly the same area integral and so does not change the action at this one. The original errors can all be made $o(a)$, and $A'=A+o(a)$. Each ordered higher action therefore decreases by at least a common positive multiple of $a$ up to $o(a)$, even with ties. This proves (8).

#### VI.7.2 An algorithmic obstruction for arbitrary finite valence

There is a general use of the comparison that does not assume four visits. Here is one form where the local data can be calculated without a global Floer differential. Assume at every junction that the visit pairs cut off disjoint exterior wedges of aperture below $\pi$ and that the common-tip rays support no positive square. Choose translated tips strictly inside the respective wedges so all positive squares of the infinite local models are transverse and off the tips. If a full supporting matrix is singular, verify inconsistency or strict exclusion on the selected rays. There are finitely many squares. Indeed escape to infinity would give a common-tip ray square or a collapsed configuration on a nonzero straight wall. Use this test for any choice of models meeting these conditions.

Do the same comparison at all junctions. There is no exceptional family in the transition bands. For the original walk to admit collapse, the following finite test must succeed.

1. List all ordered rotation chords of the model squares, retaining their visit parameters and the order along each visit. Read the preferred closing path on the **same resolved parameter circle**. The space of pairs of distinct points of a circle is a cylinder. Choose any path of distinct ordered pairs from the initial to the final ordered diagonal along that cylinder. Add or subtract complete turns around the cylinder so the spatial difference vector turns through $\pi/2$ as a real increment. This uniquely specifies the winding correction, since the generator winds once about the diagonal on a positive simple curve. For instance slide a very short chord once around a smooth positive curve and use the turning number of its tangent.
2. Compute the action by the sum of the two primitive increments on these closing paths, and the grading differences by (1), using their lifted tangent turns. The capping paths need not be short or in forward order in this general rule. Turning numbers and the choice of winding correction can be computed on the comparison curves. They stay constant under small deformations through embedded curves carrying these distinct endpoint pairs. In a connected component of choices of resolutions one can keep the same correction. If different choices are possible they all have to be allowed before concluding impossibility. At leading order each action is a sum of differences of visit primitives with the full-turn correction. One full extra turn of the ordered-pair cylinder adds $2A$ to this sum. At equal leading actions one may use the first-order transfers on the outgoing walls to distinguish them, or keep a weak inequality in the limiting test.
3. If the list has $N$ generators, all but two must be matchable in disjoint pairs. Each pair goes from one grading to the next lower grading with strictly decreasing actual action, hence weakly decreasing limiting action. The two unmatched generators must have consecutive gradings in the homology degrees. This follows by filtered elimination. In each grading, take a basis of the incoming boundary space, extend to cycles and then to the total chain group, respecting the action filtration. Equivalently, reduce the differential matrix in order of increasing action by adding earlier columns of the same degree. A nonzero reduced column pairs to its last nonzero row. These rows are distinct, their columns reduce to zero since the differential squares to zero, and the remaining unpaired columns represent homology. The paired row has strictly smaller action than the original column. Consequently a failed matching disproves collapse even though an abstract matching would not establish existence of a Floer differential.

This tests any number of junctions and visits subject to the indicated ray assumptions. It does not supply an obstruction when a matching succeeds. Nor does it remove arbitrary moving ray families. Section 4 treats a specific such family separately.

#### VI.7.3 Both signs of the integer residual in a system of many junctions

The negative tip model in Section 4 was chosen to have **two** squares, both of negative sign in passage order. Their bits are $0110$ and $1101$. For the latter, the lifted tangent angles of passage order are approximately $(3.89,88.39,352.03,271.85)$ degrees, so $0<\Psi<\pi$. Equation (1) and the negative sign give $h=1$. The complementary marking has $h=2$ by the complementary-angle calculation of Section 8.5. Thus both squares give precisely the same grading assignment. The capping and tangent arguments still apply since every marked point stays in the corresponding cone.

Allow the sign at each integer junction to be selected by the candidate sequence. Keep the separation and arrangement of Section 7.1. Make a list with multiplicities as follows.

* An angular junction contributes its even total once.
* An integer junction with positive residual contributes its odd total once.
* An integer junction with negative residual contributes its odd total **twice**.

If there is collapse, some such list has odd length $m$ and after sorting downwards satisfies
$$
 g_{[k]}+g_{[m+1-k]}\ge A\qquad(1\le k\le m).
$$
Indeed (3) has a definite sign on the fixed interval at each junction, by passing to one common subsequence. Use the model with matching sign there. The global parity, generator, and rank arguments of Section 7.1 apply with the stated multiplicities. Take limits in the strict comparisons of the approximating actions. Here we keep the weak inequality because the first-order transfer in Section 5.2 was chosen for the positive integer residual. With even one negative residual it has not been shown that every favored entry can be decreased at once. When all are positive the strict test (8) still holds. In particular at a single integer junction the double entry fails parity, as required.

#### VI.7.4 A general necessary test using the actual local edges

There is also a version that needs neither a common-tip exclusion nor any special number of visits. It is weaker in that it retains all locally feasible patterns. For a fixed finite polygonal walk with only finitely many multiple points, no overlaps, nonzero limiting edges and genuine ordinary corners, one can perform the following finite test. A repeated point in the interior of a straight edge is carried on the original support.

Choose disjoint small disks about the junctions containing only incident pieces. Under collapse, after taking the polygons generic, all squares eventually lie in these disks. This follows from the one- or two-segment argument at any other possible limiting point. Take a union over **simultaneous** choices of infinitesimal changes of the vertex coordinates, keeping simplicity. In each choice list all positive squares supported in the disks, on open edges with nonsingular full matrix. For a generic polygon this is an exhaustive finite computation. Indeed prescribing a square has four degrees of freedom. A line through one specified contact imposes one scalar incidence, and through two distinct contacts it imposes two. The free supporting lines of a polygon can be varied independently by taking consecutive intersections. This gives transversality by the incidence parameterization, and an additional vertex incidence is generically avoided. A further perturbation as small as necessary at each fixed polygon preserves the upper bound on the largest side with arbitrarily small slack.

Use the ordered generators of the **entire local list** in the matching test of Section 7.2. Here no surgery is required. Round the generic polygon so finely that its full square list persists on unchanged edges, with no new squares. A hypothetical collapse leaves no nonlocal generators. Thus the action, grading and matching restrictions apply. This is a necessary test based on the tip supports, signed areas and order along the walk. No intersections away from the disks have to be computed to reject an inconsistent list.

For precision about finiteness, with exact real algebraic vertex data these choices can be encoded over the real closed field, even if no single order of smallness of the errors is prescribed.

* For each of finitely many marked four-edge assignments the square parameters are rational functions of the perturbed vertices where the determinant is nonzero. Use determinant signs, parameter bounds and disk membership to specify the local list. For a nominated pattern require realizability in arbitrarily small vertex neighborhoods and with all listed sides arbitrarily small. These are quantified polynomial conditions. The disk test does not impose the absence of other squares outside the disks.
* For the capping correction take increasing lifts of the two ordered endpoint pairs, each with parameter separation in $(0,1)$, and linearly interpolate their lifted parameters. The paired spatial path is piecewise linear with a bounded number of pieces. Its difference vector never vanishes. Count crossings of a generic ray to compare its argument increment with the quarter-turn. This is a finite sign calculation. The number of added full turns is bounded by the number of pieces plus a constant. The action on the polygon is now a sum of signed triangle areas, with the indicated full-turn correction. Fine smoothings tend to this value. The contact tangents stay fixed since the solutions are on open segments.
* Lift the tangent arguments by the signed exterior turns in $(-\pi,\pi)$ at ordinary vertices. Their whole-turn corrections can likewise be computed by crossings of a reference direction. For (1) the two eigenvalues of $DD^{\mathsf T}$ are $e^{2i\alpha_k}$ with the representatives $\alpha_k\in(0,\pi)$. Their half-angle sines and cosines are algebraic over the input directions. The lift of a sum of finitely many such angles can be tracked by multiplying the unit complex numbers while recording crossings of the argument cut. Subdivide any factor of angle $\pi$ explicitly. This determines the integer $h$ by sign tests without a transcendental comparison. All full-turn choices are bounded in terms of the edge count.
* Use the limiting action inequalities or allow equality for diagrams on the perturbed polygons. At a fixed generic polygon exhibiting only the local list, take a sequence of increasingly fine smoothings. Some matching recurs since there are only finitely many possibilities. Its strict smooth action comparisons imply weak comparisons for that polygon. Thus retaining all weakly feasible matchings is safe.

If every pattern fails, persistence follows. A successful pattern alone says nothing about realizability without large squares. In particular this argument is a reduction with arbitrary valence. I have no proof that it rejects every candidate for collapse.


### VI.8 Applying the arguments to the ten-square constructions

Two distinctions matter. The two constructions with prescribed annular routing have an unconditional persistence proof below. There is also a much larger class of possible ways of joining the thirty remote marks in the two ten-row constructions. For those we can test the areas without controlling the shape in an annulus. The test is stronger than Section 1 for the prescribed corner data but is still necessary only.

#### VI.8.1 The annular examples, without Floer theory

In both examples the only possible square through $O$ in cyclic lobe order $0123$ has the three remaining contacts on $0,1,2$ in that order. Denote its side by $s_*$. The fact used here is that the list of triples through $O$ is exhaustive and only $012$ has three different labels. The order of the four marks is then $(x,y,z,O)$.

For clarity, this is the exact intermediate-size obstruction. If there is $R$ with $0<R<s_*$ and **no** square of side $R$ with marks in the four closed lobe disks $D_0,D_1,D_2,D_3$, respectively, then collapse is impossible for these examples.

Suppose otherwise. Close the long lobe portions of the collapsing resolutions separately by small translated tips in the interior sectors, interpolating back to the actual walls in a shrinking disk. Use tips proportional to $(13,14),(-5,12),(-14,-13),(5,-7)$. The count of local marked squares of word $0123$ is odd. For the angular case this is the transverse translated ray count. For the integer case it follows from the common-collar comparison in Section 4.1 here. With the positive residual (3), slightly increase the first coordinate of $V_3$ on both systems in the local region, using the same straight walls near the counting boundary. On the four outgoing supports the residual increases by a positive multiple of the tilt times $s_3$, since $\eta\mathcal L_3(1,0)=93$. For perturbed directions use $\eta_j$. Hence there is no collar crossing. At fixed small positive tilt rescale the separate caps to obtain the positive translated model count checked in Section 9 below.

All local full endpoints tend to the root. In fact the separate curves agree with the actual resolutions away from the shrinking disk. A positive limiting square coming from one changed contact must have $O$ as a contact, and the incident rays at $O$ cannot give such a square in the fixed small counting disk. There are no other positive full endpoints of side at most $R$, by collapse and the definition of $s_*$. The separate disks converge in the sense that limits of points in them are in the corresponding closed lobe disks, by winding number off the boundary. Thus the asserted failure at side $R$ holds for all sufficiently near separate closures as well.

Now take the locus of triples on the first three separate boundaries satisfying the right-isosceles condition for the three successive square slots. It is a compact one-manifold for generic choices, with no degeneracy because the curves are disjoint. Keep its points whose completion is inside the fourth closed disk and whose side is at most $R$. This gives a compact one-manifold with boundary. There are no endpoints at side $R$, so the odd number of full marked endpoints is impossible. For genericity one can take small transverse perturbations of the two triple equations on the compact parameter product, leaving the full transverse endpoints and the clearance at $R$ intact in the count. This is the intermediate-size condition used for the earlier constructions.

| Example | $s_*$ | $R$ | Bound on $\lvert q_3\rvert$ | Angular intervals for $q_0,q_2$ near radius $R$ |
|---|---:|---:|---:|---|
| Angular | $1000$ | $100$ | $<3$ | $[3,84]$, $[185,262]$ degrees |
| Integer | $10000$ | $1000$ | $<3$ | $[3,83.5]$, $[175.5,262]$ degrees |

The intervals apply throughout $R-4\le |q|\le R+4$. They come from routing the three long arms in the original sectors until well past this annulus and keeping the fourth disk small. In a square of side $R$, the two neighbors of $q_3$ have radii between $R-3$ and $R+3$. Their arguments about $O$ have circular separation at most $90^\circ+2\arcsin(3/R)$, using degrees. This is below $94^\circ$ and $91^\circ$, respectively, whereas the intervals require at least $101^\circ$ and $92^\circ$. Thus **both annular examples have persistence whatever their area totals**. This proof allows the integer moving family. For any particular openings removing all ten configurations in their respective neighborhoods, a positive limiting square must therefore occur away from $O$.

The earlier full-twist variant is also covered independently. A single lobe closure has odd parity in the class of ordered squares for which each arc between successive contacts is homotopic to the corresponding straight side relative to the other two punctures. This class is isolated on the compact zero set during an ear-flattening isotopy and contains all three squares of a near-equilateral triangle. In a collapsing sequence the selected square limits to one through $O$ on that lobe. Its polar increments on $xy$ and $yz$ about $O$ must both be $\pi/4$ as real numbers, by the arc homotopies. The only homogeneous triple on the twisted lobe has an extra full turn, excluding collapse.

#### VI.8.2 More general routings of the same ten rows

Here is a further obstruction for the two original signed tables below. It uses the actual four-germ directions in the angular construction, allowing sufficiently small perturbations of those directions. Other parts of the lobes may be arbitrarily routed. Assume the ten rows exhaust the anchored squares and have exactly the prescribed strict germs of those constructions. For a triple $t=(x,y,z)$ the notation in the table gives the lobe labels of the three contacts and the sets of sectors hit by its positive and negative completion germs, with the inward sign convention. A digit string in a sign column denotes the individual sectors. The determinant for this convention uses the missing point first, crossing into a separately closed lobe.

| Angular $t$ | $+$ | $-$ | Integer $t$ | $+$ | $-$ |
|---|---|---|---|---|---|
| $000$ | 0 | 1 | $000$ | 1 | 0 |
| $001$ | 1 | 0 | $001$ | 01 | 23 |
| $011$ | 2 | 1 | $012$ | 3 | 0 |
| $012$ | 3 | 2 | $033$ | 3 | 0 |
| $033$ | 3 | 0 | $111$ | 1 | 2 |
| $111$ | 1 | 0 | $112$ | 2 | 1 |
| $122$ | 23 | 01 | $122$ | 3 | 2 |
| $222$ | 1 | 2 | $222$ | 2 | 1 |
| $233$ | 0 | 2 | $233$ | 0 | 2 |
| $333$ | 0 | 3 | $333$ | 0 | 3 |

Put $X=A_0-A_3$ and $Y=A_1-A_2$. The strengthened necessary conditions for collapse are
$$
 \begin{array}{ll}
 \text{angular construction} & X>Y>0,\\
 \text{integer construction} & Y>X>0.
 \end{array} \tag{9}
$$
In particular the remaining sign in Section 1 does not suffice on its own. The proofs below concern a hypothetical collapsing sequence, without assuming it is the particular simultaneous opening used in the earlier local compatibility test.

#### VI.8.3 Closing just some of the lobes

Work at scale $h\to0$ much larger than the actual vertex errors. Retain a subset of lobes. In their cyclic order connect the incoming ray of each retained one to the outgoing ray of the next by a two-ray passage at a translated tip of order $h$. Interpolate back to the original arcs at distances comparable to $b=h^{1/4}$. The two rays of a connector are measured outward as before. If the connector skips any lobes, its gap runs in positive angular order from the incoming ray to the outgoing ray of the new passage.

Here are three choices. The actual tips are multiplied by $h$. The indicated tests for disjointness and absence of local squares are verified in Section 9.

| Retained lobes | Passage pairs and tips |
|---|---|
| Angular $1,2$ | $(U_2,V_2)$ at $(-100,0)$ and $(U_3,V_1)$ at $(1,0)$ |
| Integer $0,3$ | $(U_1,V_3)$ at $(-1,0)$ and $(U_0,V_0)$ at $(1,0)$ |
| Angular $0,1$ | $(U_1,V_1)$ at $(0,1)$ and $(U_2,V_0)$ at $(0,-1)$ |

The angular $0,1,3$ comparison later uses $(U_1,V_1)$ at $(0,10)$, $(U_2,V_3)$ at $(-1,-1)$ and $(U_0,V_0)$ at $(10,0)$. The integer $0,3$ comparison omits an outgoing ray of the exceptional family, so it has no common-tip ray square. The angular subsets inherit the same exclusion. As in Section 5, these facts and the graph property on a single wall exclude all intermediate shrinking squares. The long arcs of the original resolution are simple and disjoint, and the new arcs join in one positive simple curve. A single retained lobe can instead be closed at a tip strictly inside its own sector on rays parallel to its walls.

For each multi-lobe connector, a radial half-line pointing into the open skipped gap hits that connector once, with the outward traversal of the half-line leaving the bounded region. This is true also for the gaps slightly wider than $180^\circ$. Indeed $\det(U,p)>0$ and $\det(p,V)>0$ at each indicated tip $p$, so the direction of the incoming wall moves monotonically from $U$ to $p$ and the outgoing one from $p$ to $V$ as one traverses the curve. The gap is their combined polar interval. A retained sector does not meet any such polar interval. One can perturb the tips slightly to miss the finitely many completion directions, preserving all the strict checks.

Every nonlocal square of this auxiliary curve must use a changed contact by collapse. Its limit is a positive square through $O$ with the other three contacts in the retained set. A germ pointing into an omitted sector produces exactly one such square with sign **opposite** to the table. A germ pointing into a retained sector produces none. For a single closed lobe the role is reversed and the sign is the one in the table.

Here are the details of this use of the limiting germs. In fixed nonlocal configurations the three unchanged contacts satisfy
$$
 Jx-(I+J)y+z=0,\qquad d=x+z-y
$$
for the missing point $d$. On any fixed triple of supporting lines the map of their three scalar parameters to these two vector expressions has rank three. A nonzero displacement with $d$ fixed would require perpendicular neighbor displacements on nonperpendicular supports. Hence the errors in the other contact parameters are $O(|d|)+o(h)$. A limit with $|d|/h\to\infty$ would give a completion direction on a wall, excluded by strictness of the tables. At scale $h$ the limiting equation on each incident choice is exactly the linear germ equation. Each prescribed intersection is away from all endpoints, has nonzero constituent speeds and is transverse. All the strict solutions therefore survive uniquely, and compactness after rescaling excludes further solutions. For the sign, the determinant as a function of the missing tangent vanishes only on the line of the completion velocity. Leaving the region gives the opposite sign to entering. Smoothing on sufficiently small scales does not alter these counts.

In the integer $0,3$ case this leaves exactly the $000$ row with its sector-1 germ, now of negative sign. In the angular $1,2$ case there is the $111$ row with its sector-0 germ, now of positive sign, and **two** contributions of $122$, with opposite signs. These last two must actually be dealt with before using a four-generator argument.

#### VI.8.4 Removing both contributions at row 122

For the angular construction the incident rays at $x,y,z$ of that row, before any sufficiently small generic adjustment, are
$$
 ((30,8),(7,-22)),\quad ((23,24),(28,10)),\quad ((-13,38),(21,4)).
$$
In the rescaled configuration translate these three pairs, in order, by
$$
 (35,36),\qquad (59,78),\qquad (15,-41).
$$
Do not translate the connector. For **every** choice of one half-edge at each corner and one wall of the two connectors, the four-contact linear system has nonzero determinant and at least one ray parameter strictly negative. Section 9 checks these translated systems explicitly. All signs needed for exclusion persist for sufficiently small angular changes, including the earlier generic choices.

To localize these translations, put disjoint small balls in pair space about the four ordered diagonals of the limiting $122$ square. On smaller concentric balls translate each ordered pair by $h$ times the corresponding pair of the displayed shifts, with zero shift at $O$. Each translation is Hamiltonian, generated by a linear function multiplied by a smooth cutoff supported in the larger ball. Choose fixed balls small enough to miss the rotation trajectories of the $111$ square at their **endpoints** and to be disjoint from the diagonal. Only the endpoints matter since the translations occur before and after rotation. If necessary choose the rotation time cutoff to have flat time intervals before and after its active part. Use the conjugated rotation as in Section 3.

Here is why this inserts no unintended generators. Any limiting square involving one of these pair neighborhoods has its other pair given by rotation. At the exact center it must be the $122$ square. That square is isolated on the limiting auxiliary walk because none of its completion germs is on a wall. By compactness the balls can be chosen so the cutoff annuli have no limiting intersections. A new intersection near the centers would have displacements $O(h)$. Otherwise dividing by their maximum gives a nonzero homogeneous four-wall solution at that anchored square, again impossible by strictness. At scale $h$ the exact check excludes every solution, including solutions approaching a corner. The translations can be made after arbitrarily fine smoothing. Since the unperturbed curve has the two squares near $122$, its width is no greater than their diagonal lengths. Shrink the fixed balls so these perturbations are supported outside the half-width region. We now have just the four generators at $111$, with the unmodified actions, tangents and preferred caps there. This argument is stronger than cancellation in a signed table.

#### VI.8.5 Reading the areas

We give two details that are useful for the area comparisons.

First, on an ordinary smooth simple curve with exactly one transverse geometric square the two ordered actions are both in $[0,\operatorname{Area}(C)]$. Each pair of generators supplies one of the two homology classes by the rank argument. Apply the area bound of Greene and Lobb, *Square pegs between two graphs*, Theorem 1.1, to this **unperturbed** complex. We do not use that bound on a complex with an arbitrary Hamiltonian perturbation. For four generators with preferred forward caps the positive sign is the higher-action marking even without the small-angle bounds of Section 4.2. In fact the two complementary values of $\Psi$ sum to $-\pi$ by the full turn of the tangent. The two complementary matrices $D$ are inverses up to left multiplication by the real permutation interchanging the two factors, since $R^2$ is this permutation. Consequently the complementary principal angles are $\pi-\alpha_1,\pi-\alpha_2$ up to order. The two values of $h$ in (1) sum to three. By the rank-one differential they differ by one, so they are exactly 1 and 2. The ellipse calibration applies.

Second, in the single-lobe comparisons the forward arcs for the unique square give the preferred capping. The arc homotopy parity from Section 8.1 applies to a unique transverse square, with the same conclusion for arbitrary fine smoothings by continuation. Holding $q_2$ fixed while moving $q_0\to q_1$, and then $q_1$ fixed while moving $q_2\to q_3$, the two real changes of argument are each $\pi/4$. This follows by shortening the corresponding arcs in the complement of the other marked contacts. The paired path therefore has the required increment $\pi/2$. For the same anchored row in the enlarged curve, inserting a complete other lobe into one of these paths adds zero winding about the stationary remote mark, since the other lobe is disjoint from that mark and does not enclose it. Small changes near the endpoints preserve the choice of capping. This also applies to the remaining $111$ square after the localized translation in Section 8.4. The degree argument uses transversality on the actual auxiliary systems, without requiring the limiting marked corners to be smooth.

**Angular.** Close just lobe 1. Its only square under the collapse hypothesis comes from $111$ with its sector-1 germ. Let $r$ be the limiting action of the marking starting at the cap. Then $r\le A_1$. In the $1,2$ closure the $111$ marking starts on the connector after lobe 2 and before lobe 1. Its forward action tends to the *same* $r$ and the sign is positive. After Section 8.4 the rank argument requires $r\ge(A_1+A_2)/2$ in the limit. Hence $A_1\ge A_2$.

**Integer.** Close just lobe 0, obtaining only the $000$ square and a limiting cap-first action $r\ge0$. In the $0,3$ closure the surviving square starts on the connector after lobe 0 and before lobe 3, so its forward action tends to $r+A_3$. Its sign is negative. Therefore $r+A_3\le(A_0+A_3)/2$ and $A_0\ge A_3$.

Both comparisons can be made strict. On an outgoing wall of the newly added lobe, at distance a fixed large multiple of $b=h^{1/4}$ beyond the interpolation, insert a smooth outward bump of length comparable to $b$ and height $b^2$, with area $c b^3$ for a fixed $c>0$. All primary interpolation errors in area are $O(h)$ or smaller, and all endpoint displacements of the transverse scaled solutions are $O(h)$. The bump dominates these because $h=o(b^3)$. It introduces no local square since at its scale it is a vanishing relative perturbation of the common-tip rays and has slope $O(b)$. Any new positive limiting square using the bump would be anchored with completion direction along a wall, which is excluded. This last assertion follows by dividing the three-contact equations by the distance of the bumped contact to $O$, as in Section 8.3. In the perturbed $122$ test the additional translations are still $O(h)=o(b)$. The bump changes no small neighborhood in which a cap intersection was solved.

In the angular comparison the bump increases total area while leaving the two selected arcs for $r$ unchanged up to $O(h)$. Thus $r\ge(A_1+A_2)/2$ must be strict. In the integer comparison the bump increases the selected action by its full area while increasing half the total by half that amount. Thus the upper bound for $r+A_3$ must also be strict. We obtain $A_1>A_2$ in the angular case and $A_0>A_3$ in the integer case. Combining with Section 6 gives (9).

As another check, the angular $0,1$ and $0,1,3$ closures each single out $011$ with negative sign. Its first action is nonnegative, while adding lobe 3 increases that action by $A_3$ in the limit. This gives $A_3<A_0+A_1$ by the same bump argument. It is weaker than (9).

For illustration the angular inequalities allow $(A_0,A_1,A_2,A_3)=(5,3,2,1)$, while the integer ones allow $(3,5,1,2)$. These are numerical examples of the remaining inequalities only. They give no evidence of realizability under collapse. The annular exclusion of Section 8.1 still applies in either range when its geometric conditions hold.

### VI.9 Exact checks

[Calculation 1](#calculation-1-tip-models-and-separating-covectors) uses integer determinants. For the angular directions it brackets each slope by two rational values using the alternating Taylor bounds for sine and cosine and the indicated rational enclosure of $\pi$. The determinants and their Cramer numerators are separately affine in each column, so endpoint checks suffice. For the homogeneous computation the cone words are reduced by cyclic shifts of the square, simultaneous quarter-turns in the plane, and simultaneous reflection and reversal. Each excluded representative has a covector strictly positive on all its generator columns. For a translated system both strict signs among the determinant and the four Cramer numerators exclude even a nonnegative solution, including a singular consistent linear system, which would have all four numerators zero.

The test with two rays at each passage first treats the angular data, then the two signs of the integer data. The separate-closure tests only consider assignments on more than one passage, because a single pair of rays cannot carry a positive square. The last marked computation tilts $V_3$ through the one-sided interval in Section 8.1 with all other directions fixed. The special determinant is zero at the left endpoint and positive immediately to its right.

[Open the complete calculation](#calculation-1-tip-models-and-separating-covectors).

[Proof directory](#directory-of-proofs) · [Reading routes](#reading-routes) · [Calculations](#computational-certificates)

---

## VII. A boundary count and the two-disk torus

> This proof gives the first intersection obstruction for the prescribed ten-row constructions. Read §§2–3 for the normalization and the topological argument, §§4–5 for the concrete contradiction, and §7 for the relation to area. The later three-to-one test removes a restriction on two-to-two squares.

### VII.1 What this proves

Consider the two signed ten-square constructions in the singular-junction investigation. Keep the incident rays and the indicated signed germs, and allow arbitrary routing of the remote arcs. Under the strict-germ hypotheses below, **both tables force persistence**. Neither the annular routing nor an area inequality is needed. In fact only two of the ten rows matter in each case.

The proof combines the signed square count, cyclic order, separate and joint closures of selected lobes, and paths of three contacts with a fourth vertex in a filled disk. A winding number links those tests. Its boundary integral also recovers the signed area difference from the action calculation. The contradiction comes from the intersection of two curves in a product of circles. It is elementary and independent of the Floer arguments in VI.

The criterion allows arbitrarily many other anchored squares. It does not prove persistence for all possible transfer data at a singular junction.

#### VII. Setting

Use a positively traversed polygonal walk $G$ with fixed ordered vertex occurrences, no positive edge overlaps, genuine corners and the NP5 exclusion of parallel or perpendicular distinct nonzero edges. A resolution $P$ is simple and perturbs these occurrences. Write $M(P)$ for the largest side of a square with four boundary vertices. There is no condition on the rest of the square. Collapse means that some $P_n\to G$ have $M(P_n)\to0$. Persistence is its negation, equivalently a uniform positive lower bound in a neighborhood of this fixed $G$.

At a positive four-lobe bouquet use $O=0$ and outward rays $U_i,V_i$. The walk arrives on $U_i$ and leaves on $V_i$. Lobe $i$ runs from $V_i$ to $U_{i+1}$. Let $C_i$ be its boundary, $D_i$ its disk, $A_i$ its area, and $S_i$ its open sector at $O$. The closed disks meet only at $O$.

| $i$ | Angular $U_i,V_i$ in degrees | Integer $U_i,V_i$ |
|---|---|---|
| 0 | $354,4$ | $(100,-10),(103,7)$ |
| 1 | $83,95$ | $(12,100),(3,107)$ |
| 2 | $172,186$ | $(-100,14),(-97,7)$ |
| 3 | $261,277$ | $(-16,-100),(3,-93)$ |

Use $Jv=iv$ in the complex plane. For a counterclockwise square write
$$
 (p,x,y,z)=(p,p+u,p+(1+J)u,p+Ju).
$$
The sign $S$ at the marking $p$ is the sign of the real determinant of the square residual with the four curve parameters in the displayed order, increasing along the positive curves. We use
$$
 \mathcal L=(p-x+y-z,\ Jp-x-Jy+z).
$$
Advancing one mark changes the sign. A square through $O$ is called anchored, with $p=O$ and $t$ the three lobe labels of $x,y,z$ in that order.

#### VII. The two pair hypotheses

| Model | Lobes retained | Pure row $t$ | Positive germ goes to | Negative germ goes to |
|---|---|---|---|---|
| Angular | $1,3$ | $111$ | $S_1$ | $S_0$ |
| Angular | $1,3$ | $333$ | $S_0$ | $S_3$ |
| Integer | $0,2$ | $000$ | $S_1$ | $S_0$ |
| Integer | $0,2$ | $222$ | $S_2$ | $S_1$ |

First assume just the two specified anchored squares have all three remote marks on the retained pair. Each has the two strict completion germs in the table. The remote parameters have order $x,y,z$ from the initial end of the lobe. This last condition also follows under collapse from separate closure when its unique geometric square is transverse, by ordered-square parity.

A completion germ is an incident half-branch of
$$
 Jx-(I+J)y+z=0,\qquad p=x+z-y
$$
at the anchored triple. It points away from $O$ in the missing coordinate. The sign in the table is $S$ when this branch crosses into a separately closed lobe. We use the strict model of the constructions, with rank two on the incident triple pieces, nonzero relevant speeds and completion directions off the walls. The germ rays hit the scaled caps transversely off their corners, after an arbitrarily small generic tip adjustment if necessary. Section 6 gives a more general test.

The full lists of triples previously constructed are

* angular $000,001,011,012,033,111,122,222,233,333$,
* integer $000,001,012,033,111,112,122,222,233,333$.

Deleting each triple with a letter outside the indicated pair leaves exactly the two rows in the table. No additional hypotheses on the other eight rows are used. In particular all possible simultaneous local openings, and arbitrary changes outside the selected lobes preserving the pair hypotheses, are covered.

### VII.2 An integer at a marked boundary point

Let $C$ be a positively oriented simple closed curve bounding $D$. Begin with a generic smooth curve, or a generic polygon with marks on open edges. Choose a regular point $p$ away from the square vertices. Define
$$
 K_D(p)=\sum_{\substack{x,z\in C,\ z-p=J(x-p),\ x\ne p\\
                         y=x+z-p\in{\rm int}\,D}}
             \operatorname{sgn}\det(-JT_x,T_z).
 \tag{1}
$$
Here $T$ denotes a positive tangent. The sign is the sign of $T_x\cdot T_z$. Tangencies can be treated by local degree. The solution $x=z=p$ is omitted. It is isolated uniformly in a smooth embedded family since both chords to $p$ cannot lie in a narrow double cone about a common tangent and be perpendicular.

For a square $Q$ on $C$, list the four open arcs between successive marks **in curve order**. Define $b_Q$ to be constant on each, jumping by $2S$ at each mark and having mean zero over the four arc values, each arc weighted once regardless of length. This is well-defined because the signs sum to zero. For a square met in geometric counterclockwise order, the value on the arc following a mark is just $S$ at that mark.

The identity is
$$
             -1-2K_D(p)=\sum_Q b_Q(p).                 \tag{2}
$$
The sum counts geometric squares once. For example, when a single positively ordered transverse square survives, $K=-1$ on the two arcs following positive marks and $K=0$ on the other two.

#### VII. Proof of (2)

First check the jump. At a transverse neighbor pair solve $z-p-J(x-p)=0$ for the parameters of $x,z$ while $p$ advances. Let $y_*(p)=x+z-p$. The determinant of this first solve has sign $\sigma=\operatorname{sgn}\det(-JT_x,T_z)$. The two complex residuals
$$
 z-p-J(x-p),\qquad y-p-(1+J)(x-p)
$$
are related to $\mathcal L$ by an invertible complex-linear change of target, of positive real determinant. Putting the columns in order $x,z,p,y$ costs a minus sign. The last determinant in this elimination is $\det(-y_*',T_y)=\det(T_y,y_*')$. Consequently an entry into $D$ gives $S=-\sigma$ and an exit gives $S=\sigma$. In either case the jump of $K$ is $-S$.

The constant in (2) is important. Here are details of its normalization. Use a smooth embedded isotopy with a marked basepoint, and perturb generically relative to the ends. Compactness excludes vanishing squares by uniform regularity of the family. Independent variations of the four distinct contacts make the square equation transverse in the five variables of time and four parameters. Its marked zero set is a compact one-manifold. The cut where a specified square mark equals the basepoint is transverse, and the two neighbor tangents at such a cut can be taken nonperpendicular. These genericity assertions follow by varying values in disjoint parameter intervals at the contacts, and then their first derivatives independently. There are finitely many cuts.

Here is a way to do the continuation without assumptions about births in the time projection. In each chamber of four distinct parameters cut at the basepoint, $b_Q$ is a fixed multiple of the determinant sign for a chosen marking. Weighted oriented boundary counting on the one-manifold therefore leaves only its intersections with the cut and the two ends of the isotopy. One may count all four markings and divide by four. At a cut write $r$ for the signed displacement in the parameter of the indicated mark from the moving basepoint, positive in the forward direction. Write $t$ for time. Eliminate the two neighbors as above, and let $g(t,r)$ be the inward signed distance of the resulting fourth point from its boundary. The cut has $g_t\ne0$ at $r=0$. The change in (1) is $\sigma\operatorname{sgn} g_t$. If $g_r\ne0$, the mark moves through the cut at velocity $-g_t/g_r$ and has sign $-\sigma\operatorname{sgn} g_r$. Hence the change in $\frac12\sum b_Q$ is $-\sigma\operatorname{sgn}g_t$. One can ensure $g_r\ne0$ at the cuts by the same first-derivative perturbation. Indeed, with the neighbors fixed and their solve invertible, the map from the moving point to the completed point on the two neighbor lines is nonsingular when the lines are nonperpendicular, by the inverse neighbor solve. Away from the cut, (1) is conserved by degree. This proves that $K+\frac12\sum b_Q$ is constant through the isotopy.

For calibration use the ellipse $(a\cos t,\sin t)$, $a>1$, and $p=(a,0)$. Every inscribed parallelogram is centered, as follows by mapping the ellipse linearly to a circle. Equal perpendicular diagonals then fix the unique square. The mark preceding $p$ is the lower right corner with $S=+1$ by substitution. The only nonzero neighbor pair has $u=(-c,c)$ with $c=2a/(1+a^2)$, obtained by subtracting the two ellipse equations. Its fourth point $(a-2c,0)$ is interior. The pair has sign $-1$, either by direct substitution or by the opposite sign of the trivial intersection in the total plane degree. Hence the constant is $-1/2$. The smooth isotopy of positive Jordan curves gives (2).

For a generic polygon use fine rounding that keeps all relevant transverse contacts unchanged. At a fixed regular basepoint compactness gives the same degree. A square shrinking to a single corner in the rounding is excluded by taking a convex or concave graph in suitable coordinates. On a graph all four projections would be distinct, and the two extremes on a convex or concave graph are adjacent in the hull of four points in convex position. For a square they are opposite. This also handles the straight portions. Thus (2) applies to the auxiliary polygons used below.

Only the ordered version is needed for the two tables. Ordered-square parity itself follows by counting the components of the marked zero set in positive parameter order modulo cyclic marking, modulo two, starting with the ellipse. The order cannot change without a collision.

### VII.3 The intersection obstruction for two disjoint disks

Take two disjoint closed Jordan disks $A,B$ with positive smooth or polygonal boundaries. For $p\in\partial A$ compute the same count (1) on their union, allowing $x,y,z$ to have either label. Subtract the count using $A$ alone. Define
$$
 d_A(p)=K_{A\cup B}(p)-K_A(p),\qquad
 d_B(q)=K_{A\cup B}(q)-K_B(q)\quad(q\in\partial B).
$$
Each difference involves only mixed assignments. A mixed full square has its four points on these boundaries and uses both labels.

**Two-disk lemma.** If there is no mixed full square, the two differences are constant on their respective circles and
$$
                           d_A d_B=0 .                 \tag{3}
$$
The lemma is valid when either disk has its own inscribed squares. The mixed sums extend over their marks.

#### VII. Proof

For each word $w$ with $w_0=A$ retain $q_0=p,q_1=x,q_3=z$ on their assigned boundaries, impose $z-p=J(x-p)$, and require $q_2=y=x+z-p$ to be in the assigned closed disk. Since the word is mixed, zero side is impossible. Since there is no mixed full square, $y$ is interior. Generically the locus is a union of oriented circles, with no endpoints. Orient the two-equation preimage so the signed number over a regular $p$ is the determinant sign in (1). The signed sum of degrees of projection onto the first boundary is exactly that word's contribution to $d_A$. This proves constancy.

For the genericity statement, the three retained points are distinct and their values can be varied independently in the two equations. Use small smooth generic perturbations of the two curves, or piecewise linear transversality followed by rounding. The disjointness and absence of a mixed square are open by compactness. The mixed slice counts persist by degree. In the polygonal application one can work with common generic perturbations before making the comparisons.

Here is the restriction provided by the winding of a **difference vector**. On a closed path of positive squares all six directed differences, with a fixed choice of direction, wind equally about zero. They are fixed nonzero complex multiples of the side vector. A difference between points in disjoint disks has winding zero, by contracting the two paths inside those disks. If the label $A$ occurs again besides $p$, the vector from that other $A$ point to $p$ winds exactly as many times as $p$ goes around $\partial A$. For an interior point this follows by contracting its path in the interior. For a second boundary point, first push it slightly inside in a collar. It stays distinct from $p$. Thus every such loop has degree zero in $p$.

It follows that the whole difference $d_A$ comes from the word $ABBB$. Similarly $d_B$ comes from $BAAA$. Use the same torus
$$
                         T=\partial A\times\partial B
$$
for the two families. Project the first family by $(q_0,q_1)$. For the second cyclically remark the squares so the singleton $B$ lies at $q_1$, and again project by $(q_0,q_1)$. The conditions are now

| Family | $q_0$ | $q_1$ | $q_2$ | $q_3$ |
|---|---|---|---|---|
| first | $\partial A$ | $\partial B$ | $\operatorname{int} B$ | $\partial B$ |
| second | $\partial A$ | $\partial B$ | $\partial A$ | $\operatorname{int} A$ |

The two projected cycles have respective homology vectors $(d_A,0)$ and $(0,d_B)$, with orientations transported from their original markings. The zero coordinates follow from the repeated-label argument. The cycles are disjoint. Indeed the same ordered neighboring pair determines the entire counterclockwise square, and its $q_2$ cannot be in both disks. Their algebraic intersection is the determinant $d_A d_B$ in the basis of the two circle factors. Disjoint cycles have intersection zero. This proves (3).

This last step imposes a joint constraint even when all endpoint parity and connectivity tests for those two words are vacuous. The relevant paths can have **no endpoints at all**.

### VII.4 Comparing separate closures with a joint closure

Assume collapse. Denote the retained lobes in cyclic order by $a,b$ with $b=a+2$ modulo four. The separate closures give disjoint disks $A,B$. The joint closure gives a disk $D$. Keep the three curves identical along the retained portions of the actual resolution outside a shrinking neighborhood of $O$.

For a marked point on either retained boundary choose a regular limiting position away from $O$ and all the remote marks of squares through $O$ on this pair. At nearby common generic marks,
$$
                        K_D(p)=K_{A\cup B}(p) .          \tag{4}
$$
In fact the regions agree outside the changed neighborhood by winding number, and so do the positively oriented boundary pieces there. A termwise discrepancy in (1) requires $x$ or $z$ on a changed part, or $y$ in the symmetric difference. In the first case $y$ may be an interior point. One must therefore justify (4) by continuation, since a pair counted with a changed neighbor need not itself be a full square.

Use the following degree argument. In the plane of $u$ put the three sets of conditions $p+u\in D$, $p+Ju\in D$, $p+(1+J)u\in D$. In this plane the possible changes lie in three small neighborhoods of the preimages of $O$. Their centers $-p,Jp,-p/(1+J)$ are distinct and away from zero. Only one condition changes in each neighborhood. Where the last condition changes, the two neighbor boundaries cannot meet in that neighborhood for all sufficiently large indices, by the choice of $p$. Where a neighbor changes, the other neighbor boundary and the boundary of the last condition cannot meet there, for the same reason. The signed intersection with that other boundary, restricted to where the last condition holds, is therefore unchanged. Indeed the difference of the two changed oriented boundaries is a closed one-cycle supported in the small neighborhood. Its intersection with the restricted other boundary is zero since the latter has no ends there. One can use slightly larger round disks as neighborhoods, with all changes supported strictly inside. This proves (4) even when the two closures have different numbers of components. It does not require the absence of remote limiting squares away from $O$.

#### VII. Caps and signs

Put $e_0=(1,1), e_1=(-1,1), e_2=(-1,-1), e_3=(1,-1)$. At each $k=a,b$ use the following tip and rays, with all tips multiplied by a common $h$.

| Closure | Tip before multiplying | Incident rays in traversal order |
|---|---|---|
| Separate lobe $k$ | $e_k$ | $U_{k+1},V_k$ |
| Joint, after $k$ | $e_{k+1}$ | $U_{k+1},V_{k+2}$ |

Take $h\to0$ much larger than the vertex errors of the chosen resolutions. Interpolate the translated rays back to the unchanged walls at radius comparable to $\sqrt h$, by short straight interpolations of slope error tending to zero. The separate tips are in the retained sectors. The joint tips are in the two gaps between those sectors. In each system the two cap arcs are disjoint. At larger radii angular separation gives disjointness. Traversing a retained lobe follows its original positive orientation.

The exact checks in Section 8 give the following facts for each retained pair.

* The unshifted rays of this pair carry no positive square.
* The two separate translated caps have no square on their infinite rays.
* The joint pair of translated caps has precisely one geometric square. Its contacts in traversal order lie on incoming, outgoing, incoming, outgoing rays of the two consecutive connectors. Starting with the first incoming mark its sign is positive.

In particular the two long portions both lie on **negative** arcs of this last square. The integer four-outgoing ray family cannot occur in the selected pair, which omits two of those rays. This deletion avoids the need for any sign assumption at the far end of the moving family.

Here are the scale details. A square tending to the junction with maximum radius much greater than $h$ would, on dividing by that radius, either give a positive common-ray square or concentrate at a nonzero point of one wall. In the latter case all contacts are on a graph with arbitrarily small slope, impossible for perpendicular sides. At bounded rescaled radii one sees the translated caps. Concentration to a point there is excluded by the single-wall or two-ray test, also at a corner. The transverse solutions on the translated caps persist. A shrinking square away from the junction is likewise excluded by the ordinary corner or wall test.

Any square with positive limiting side on the auxiliary boundaries must have a changed contact by collapse. Exactly one contact can tend to $O$. The other three converge to the marks of a retained anchored square. On each fixed incident choice the two triple equations and the two missing-point coordinates have rank three in the three remote parameters. Indeed a nonzero displacement with the missing point fixed would require perpendicular movements of its two neighbors. Hence the remote displacements are $O(|p|)+o(h)$ when $p$ denotes the changed contact. A ratio $|p|/h\to\infty$ would put a strict completion direction on a wall. At the bounded scale the linear germs give exactly the transverse intersections with the translated rays. The separate connectors are crossed inward by the germs entering their sectors, with the tabulated signs. The joint connectors are crossed outward by germs in their gaps, giving the opposite signs. These crossings follow also from the monotone polar sweep of each translated pair of rays between its two directions. Generic perturbations much smaller than the strict clearances can be made jointly on the shared arcs.

### VII.5 Applying the obstruction

For either model the separate system has one pure square on each lobe and **no mixed square**. The joint curve has the small connector square and the two pure anchored squares, each now appearing on the connector in its omitted sector. The sign at the missing point of each pure square is unchanged between its separate and joint realizations. The omitted germ had the opposite table sign, and the crossing direction reversed on joining.

In the angular case both remote squares use the gap from lobe 3 to lobe 1. The $111$ marking at this gap is positive, and the $333$ marking is negative. In the integer case both use the gap from lobe 0 to lobe 2. The $000$ marking is negative, and the $222$ marking is positive.

In either case call the lobe **after** that common connector $F$ and the lobe **before** it $L$. Thus $(F,L)=(1,3)$ or $(2,0)$. The cap-first sign is positive on the square of $F$ and negative on the square of $L$. At a common regular basepoint on a lobe, its own square gives exactly the same $b_Q$ on the separate and joint closures. For the other two contributions on the joint closure one obtains

| Basepoint | Contribution of the other lobe's square | Small connector square | Change in $\sum b_Q$ |
|---|---:|---:|---:|
| On $F$ | $-1$ from the cap to $x_L$ | $-1$ | $-2$ |
| On $L$ | $-1$ from $z_F$ to the cap | $-1$ | $-2$ |

For example in the angular case a point on lobe 1 occurs after the negative cap mark of $333$ and before its next contact on lobe 3. A point on lobe 3 occurs after the last remote mark of $111$ and before its positive cap mark. Both values are $-1$.

By (2) and (4) this forces
$$
                        d_A=1,\qquad d_B=1 .
$$
Equation (3) now says $1=0$. This contradicts collapse for either model. In particular the area ranges left in VI, including the numerical examples $(5,3,2,1)$ and $(3,5,1,2)$, no longer survive **with these pair data**. A resolution that removes the ten squares in their respective neighborhoods must produce macroscopic squares elsewhere.

### VII.6 A general test and the scope of the conclusion

#### VII.6.1 Comparing two closures

For any pair of separate disks and a joint disk as in (4), use basepoints $p,q$ on their respective unchanged arcs. Write $B_C(r)=\sum_Q b_Q(r)$ for the square list of the indicated boundary. If the separate system has no mixed full square, a necessary condition is
$$
       (B_{\partial D}(p)-B_{\partial A}(p))
       (B_{\partial D}(q)-B_{\partial B}(q))=0 .       \tag{5}
$$
At least one comparison must leave the sum unchanged. The proof allows multiple local squares, multiple remote rows, and other cyclic orders if $b_Q$ is computed by its jump rule. For changed arcs at several junctions, (4) applies whenever the small regions of change in the $u$-plane are separated and the same no-endpoint condition holds. For a fixed finite set of junctions the coincidences of centers for different slots exclude only finitely many choices of basepoint. One must use common approximants for both comparisons.

Here is a useful formula with many pure anchors. Suppose the separate systems have no mixed squares and the only remote rows on the pair are pure, ordered $x,y,z$ on their lobes. Suppose each such row has the same total signed cap-first count in its joint and separate appearances. Suppose also that the only small joint square is the positive incoming-first one above and the separate systems have none. For each lobe $i$ let
$$
 c_i=\sum_{\text{pure }i\text{ germs in gap before }i} S_{\rm germ}
     -\sum_{\text{pure }i\text{ germs in gap after }i} S_{\rm germ}.
$$
Here a gap is taken between the two retained lobes and $S_{\rm germ}$ is the inward sign. On the other lobe, a germ before $i$ contributes $+S_{\rm germ}$, and one after $i$ contributes $-S_{\rm germ}$. The reversal at the joint cap accounts for these signs. Thus (5) requires
$$
                         (1-c_a)(1-c_b)=0 .            \tag{6}
$$
The two displayed tables have $c_a=c_b=-1$. Extra pure rows can be tested by adding their contributions. Any number of additional anchored squares having at least one of the other three marks outside the retained pair are irrelevant, since those squares cannot occur on either auxiliary system.

#### VII.6.2 Cancellable endpoints in the separate system

A further extension permits mixed full squares. For each mixed marked word consider its oriented triple locus with $q_2$ in the assigned disk as in Section 3. Suppose its boundary points come in groups converging to the **same ordered positive square within each group**, with total oriented endpoint number zero in each group. Require this for both choices of first label and every mixed word used in (1). A sufficient check is a vanishing signed full count per marked word per isolated limiting square, since the local entry or exit sign agrees up to a common convention with the full determinant. The condition here concerns macroscopic limits. For this version assume there are no mixed endpoints tending to side zero.

Close each group by short abstract arcs in the product of the three retained parameter circles joining opposite endpoints. The parameter distances tend to zero since each separate limiting boundary is Jordan. The arcs need not consist of exact squares. Their completed points, obtained by the parallelogram formula, stay arbitrarily close to the corresponding fourth limit. Choose basepoints away from the groups so these arcs do not change the slice counts.

For clarity, one needs care with the argument of a difference on a closing arc. Between distinct disks the continuous lift of argument on the product of the two disks may vary fast near the common junction in the limit. A positive limiting square has at most one point at that junction. Join missing interior positions by paths in their disks staying close to the same limiting point. Such paths are available in the stated separate caps by the local wedge description and at regular points by Jordan collars. Use the actual boundary or disk paths on the new arcs. All the pairwise differences stay close to the corresponding nonzero differences. The ratios of each difference to its fixed complex multiple of a chosen side are then uniformly close to one on the new arcs and identically one elsewhere. Their winding numbers still agree. The repeated-label proof goes through.

The two singleton families still give disjoint projected cycles for large indices. If an added arc met the other projection along a sequence, a common limiting ordered pair would determine a positive square whose $q_2$ and $q_3$ both belong to the intersection of the two limiting disks. This intersection is $\{O\}$, impossible for distinct contacts. Away from added arcs the original disjointness is exact. Thus (3) and (5) still apply at the chosen basepoints. Cancellation merely in the total count of a word at **different** limiting squares does not justify this extension.

#### VII.6.3 A local obstruction to using a junction as a counterexample

Nothing in the proof requires a bound on the number of discarded lobes. At a junction of higher valence one can retain two isolated positive Jordan lobes, check the ray systems for those four retained walls, and check the projected rows using only their labels. If the same hypotheses hold, the rest of the walk can contain further junctions, provided the two retained arcs on the resolutions are disjoint, unchanged off the caps and have the simple limiting disks required above. A proposed collapse would still give the impossible pair of windings. This is a sufficient obstruction with no global valence bound.

The remaining issue is genuine. Mixed paths with uncancelled ends at different limits need not be closed cycles. Also, one factor in (5) can vanish. I have no proof that an obstructing pair or some replacement for it must exist for every transfer pattern.

### VII.7 The area carried by the same integer

The pointwise version of the invariant is essential. It has a useful integral form, which explains how it meets the action obstruction. Write $\lambda=(x\,dy-y\,dx)/2$ using real plane coordinates. Define
$$
 H(D)=\int_{\partial D}(-1-2K_D(p))\,\lambda(p).
$$
For a generic positive simple polygon, (2) gives
$$
 H(D)=\sum_Q\int_{\partial D} b_Q\,\lambda .            \tag{7}
$$
For an ordered square put $r_Q$ equal to the sum of the two forward integrals starting at the two positive marks. Its contribution is $2r_Q-\operatorname{Area}(D)$. In the preferred forward capping case this is precisely the signed action difference. No assertion about the sign of this gap for an individual square in a long list is used here.

#### VII.7.1 Computing the number without enumerating full squares

For $x,z$ on the boundary set
$$
 d(x,z)=\tfrac12((1-J)x+(1+J)z),\qquad
 y(x,z)=\tfrac12((1+J)x+(1-J)z).
$$
Use arclength and unit tangents in the following formula.
$$
 H(D)=-\frac14\int_{\partial D\times\partial D}
    (T_x\cdot T_z)\,{\bf1}_{D}(d(x,z))\,{\bf1}_{D}(y(x,z))\,
    ds_x\,ds_z .                                      \tag{8}
$$
The formula weights each pair of opposite contacts by the cosine of their tangent angle, requiring both remaining points in the filled region. On a polygon each pair of edges gives a constant weight times an area cut out by linear conditions after triangulating the region.

Here is a derivation, including the diagonal term. For compactly supported smooth functions $f_i$ replace the three-boundary count at $p$ by
$$
 K_{123}(p)=-\int f_2(p+(1+J)u)\,
       d_u f_1(p+u)\wedge d_u f_3(p+Ju).
$$
With $F=\int f_0 K_{123}\,d^2p$, changing variables to $x=p+u,z=p+Ju$ gives
$$
 F=\tfrac12\int (\nabla f_1(x)\cdot\nabla f_3(z))\,
                     f_0(d(x,z)) f_2(y(x,z))\,d^2x\,d^2z .
$$
This expression is invariant under cyclic permutation of the four functions. Integrate by parts in $x$ and $z$. The pure second derivative terms vanish by skew symmetry of $(I-J)(I+J)^{\mathsf T}$. The cross terms add to $\nabla f_0(d)\cdot\nabla f_2(y)$. The change of variables to the two other opposite contacts is unitary.

Take all four functions equal to a smooth mollification $f$ of the indicator of $D$. Replacing $f(p)$ by $f(p/t)$ multiplies $F$ by $t^2$. Differentiating at one and using cyclic symmetry gives
$$
       2F=4\int (-p\cdot\nabla f(p)) K_{fff}(p)\,d^2p .
$$
The outer measure tends to $2\lambda$ on the boundary. For an ordinary edge point away from the finite exceptional slices, the nonzero transverse intersections in the inner integral give (1). The trivial intersection at $u=0$ needs separate treatment. In coordinates with the interior above the edge, let $g$ be the increasing smoothed step in the inward distance $r$. Writing $u=(a,b)$, the local integral is
$$
  \int g'(r+b)g'(r+a)g(r+a+b)\,da\,db .
$$
Average this against $g'(r)\,dr$ from the outer derivative. The result is $1/2$, since it is the probability that the sum of two independent draws from the density $g'$ exceeds the sum of two more independent draws from the same density. Equality has probability zero.

For the limiting argument, decompose the gradient of the smoothed indicator as the sum of the mollified normal measures on its finitely many edges. For a pair of edges in the inner integral the absolute determinant factor is exactly the Jacobian of the two normal coordinates in the $u$-plane. Bounding the segment densities by the densities of their full lines gives an integral at most one per pair, or zero when this Jacobian vanishes. This bounds the inner integral uniformly and handles the negligible outer mass at vertices and exceptional slices. In the opposite-contact formula the mollified edge integrals converge to the displayed boundary integral. For a pair with nonzero tangent dot product, each of $d,y$ is a rank-two affine map of the two edge parameters, so its preimage of the boundary has area zero. A perpendicular pair has zero weight.

We obtain $F=4\int_{\partial D}(K_D+1/2)\lambda$ in the limit, which is (8) because $H=-F/2$. This proof is for generic polygons. The right side of (8) has a continuous limit for a fixed finite polygonal walk with no overlaps under the approximations here, using convergence of winding off its boundary and the same edge-pair argument. Additional cap segments of total length tending to zero contribute vanishingly. This gives an integrated test even when the limiting square set contains a continuum.

#### VII.7.2 Applications to the comparison

For example, an ordered microscopic square whose positive marks precede lobes 0 and 2 contributes $A_0+A_2-A_1-A_3$ in the limit. The opposite marking contributes its negative. In a many-junction calculation add the contributions with the actual signed multiplicities. Whenever the surviving ordered list and cappings of VI apply, the geometric number on the left of (8) can thus be compared with the same candidate action list that has to pass the grading and matching test. Equation (7) uses the ordinary square list of an actual curve, so one must justify any replacement of that list by a model. A Hamiltonian modification of a pair alone does not give (7) for the modified generators.

For the two-disk comparison with no mixed full squares, the differences in (3) are constant. If the comparison (4) holds on the common arcs off finitely many limiting marks and the auxiliary lists stay bounded as in Section 5, integration gives in the limit
$$
 H(D_a\cup D_b)-H(D_a)-H(D_b)
                =-2(d_A A_a+d_B A_b),\qquad d_A d_B=0.       \tag{9}
$$
Here $H$ on the left is evaluated by (8) on the limiting union. The two integers can be taken on a fixed subsequence. In our two cases the comparison demands $-2A_a-2A_b$ with coefficient one on each lobe. The individual coefficients, recovered before integration, violate (3) for **every** area ratio. A scalar identity alone would lose that distinction.

### VII.8 Reproducible checks for the two caps

[Calculation 2](#calculation-2-separate-and-joint-caps) uses rational arithmetic. For the angular data the tangent of each small deviation from a coordinate axis is enclosed by alternating Taylor bounds using $3.141592653589793<\pi<3.141592653589794$. Directions can be rescaled by any positive factor. Every determinant and every Cramer numerator is separately affine in the four chosen columns, so sign bounds at all endpoints of their intervals suffice. Repeated choices can even be varied independently. Opposite strict signs among a determinant and its four Cramer numerators exclude a solution with all parameters nonnegative, including the singular case. A nonzero square cannot use a single pair of rays from one tip. Indeed the only lines which could each contain two corners would be parallel sides or the two diagonals, and the diagonals require opposite half-rays.

For the unshifted check the four-column matrix is tested on the retained walls. If a wall is repeated we include that assignment as well. Here all assignments using at least two different walls have nonsingular matrices. Putting every contact on one line cannot give a square. In the translated check the bits 1 and 2 denote the first and second rays respectively. The sign incorporates the reversal of the incoming tangents.

[Open the complete calculation](#calculation-2-separate-and-joint-caps).

[Proof directory](#directory-of-proofs) · [Reading routes](#reading-routes) · [Calculations](#computational-certificates)

---

## VIII. Open paths and crossing order

> This chapter asks how many of the assumptions about the two disks can be removed. The figures 96, 36 and 34 are intermediate counts of formal signed tables for each fan. Chapter IX excludes all of them. The open-path corrections in §3 remain useful when there are many more anchors.

### VIII.1 Results

The intersection argument from VII can be run on the two three-to-one words alone. This removes any restriction on squares with two contacts on each of the two lobes. There is also an obstruction for paths with endpoints at different squares. It retains the order of crossings along a cut of the torus.

Here are applications to the two junctions of VI and VII.

* Keeping either original signed ten-row table, a single extra isolated strict anchored square cannot yield collapse. In fact some three-to-one word with a specified majority label must receive nonzero signed contributions from at least two different extra anchors.
* Keeping just the ten triples of labels, one can discard the original signs. In the angular list collapse requires a net $-2$ in sector 0 of row $011$. In the integer list it requires a net $-2$ in sector 2 of $012$ and in sector 0 of $122$. In particular the two lists are excluded whenever each sector receives net magnitude at most one from each row. They are also excluded with arbitrary signs when at most one row has more than two germs.
* Even the ten triples can be varied. Within the class with ten anchors, at most one row with up to four germs and all others with up to two, the signed linear tests below leave 96 formal tables for each model. The pair test reduces that to 34 in each. These are counts of integer tables, with no claim of realizability.

The general open-path obstruction in Section 3 does not require these numerical bounds. It gives necessary tests. There is still no proof that all singular junctions fail them. The numerical counts do not apply to arbitrary valences. The path and crossing tests apply whenever the designated disks exist, independently of how many further lobes or junctions there are.

#### VIII. Notation and scope

A big peg is measured by side length, with just the four vertices required on the curve. Collapse means that there is a sequence of simple resolutions of the fixed limiting polygonal walk, in the prescribed order, for which the greatest such length tends to zero. We use the NP5 assumptions of genuine corners, no overlaps and no parallel or perpendicular distinct nonzero limiting edges. The numerical applications concern positive Jordan lobes with closed disks meeting only at $O$. The two-disk results themselves apply to arbitrary disjoint Jordan disks in the generic smooth or polygonal setting.

At $O$, the passage indexed $i$ arrives on the outward ray $U_i$ and leaves on $V_i$. Lobe $i$ goes from $V_i$ to $U_{i+1}$, with open sector $S_i$. Indices are cyclic. The four-lobe data are

| $i$ | Angular $(U_i,V_i)$ in degrees | Integer $(U_i,V_i)$ |
|---|---|---|
| 0 | $(354,4)$ | $((100,-10),(103,7))$ |
| 1 | $(83,95)$ | $((12,100),(3,107))$ |
| 2 | $(172,186)$ | $((-100,14),(-97,7))$ |
| 3 | $(261,277)$ | $((-16,-100),(3,-93))$ |

Use $Jv=iv$ and order each geometric square counterclockwise as
$$
 (p,x,y,z)=(p,p+u,p+(1+J)u,p+Ju).
$$
The determinant sign $S$ is that of the residual
$$
 \mathcal L=(p-x+y-z,\ Jp-x-Jy+z)
$$
in the four positive boundary parameters. A cyclic advance reverses the sign. An anchored square has $p=O$, with triple $t$ giving the labels of $x,y,z$ in that order. Each anchored square counts once, even at a corner. An anchor's signed number $n_{t,k}$ in sector $k$ counts the outgoing completion germs entering $S_k$, with the sign at $p$ for the crossing **into** a separately closed lobe. When several anchors have the same triple, sum over them only where an aggregate is indicated.

The applications use the strict-germ setting. On the incident remote half-edges the linear triple condition $Jx-(I+J)y+z=0$ has rank two, and $p=x+z-y$ has nonzero speed along each relevant branch. We require isolated positive anchors, strict directions off the incident walls, and transverse off-corner cap intersections on strict pieces. Vanishing net counts are permitted. The statements about added anchors keep the old rows and their germs fixed. The extension to arbitrary eleven-anchor data is treated separately in IX.

### VIII.2 Keeping only the two three-to-one words

For a positive Jordan disk $B$ and a point $p$ on or off its boundary define
$$
 K_B(p)=\sum_{\substack{x,z\in\partial B,\ z-p=J(x-p),\ x\ne p\\
                          x+z-p\in\operatorname{int}B}}
             \operatorname{sgn}\det(-JT_x,T_z).
 \tag{1}
$$
The tangents are positive. Use regular slices, or the degree when there is a clearance from a full endpoint. In particular this definition makes sense with $p$ on a different disk $A$. On $\partial B$ itself omit the trivial neighbor pair and use the normalization proved in VII,
$$
 -1-2K_B(p)=\sum_Q b_Q(p).
 \tag{2}
$$
Here the function of a geometric square jumps by $2S$ at each mark and its four arc values in parameter order have mean zero with equal weights. For a positively ordered square it is the sign at the previous mark. For context, eliminating the neighbor parameters in the square determinant gives a jump $-S$ of (1) when the fourth point crosses its boundary. The absolute constant in (2) follows by conservation of the signed counts in the parameter-order chambers during an embedded isotopy, calibrated at the major-axis end of an ellipse with one square. At that point $K=-1$ and $b=+1$. Section 2 of VII gives the degree proof. The new two-disk test below needs (2) only to evaluate a particular near-junction slice.

Let $A,B$ now be **disjoint closed disks**. On the common oriented torus $T=\partial A\times\partial B$ use coordinates $p,q$. Put
$$
       r=q+J(q-p),\qquad s=p+J(q-p).
$$
Define two compact oriented path systems

| System | $p$ | $q$ | $r$ | $s$ |
|---|---|---|---|---|
| $\alpha$ | $\partial A$ | $\partial B$ | $B$ | $\partial B$ |
| $\beta$ | $\partial A$ | $\partial B$ | $\partial A$ | $A$ |

For $\alpha$ use the orientation of the triple preimage for which the degree over a fixed $p$ equals $K_B(p)$. In detail, use variables $(p,q,s)$ in positive boundary coordinates and the two-equation residual $s-p-J(q-p)$. Its determinant in the last two variables gives (1). For $\beta$ start with the cyclic marking $(q,r,s,p)$ and use the same convention, so the degree over a fixed $q$ equals $K_A(q)$. The orientations extend over folds by the oriented preimage rule. The projection to $T$ is an embedding for each system since the ordered pair determines all four points. The two images are disjoint since their $r$ and $s$ belong to disjoint disks. Endpoints correspond exactly to the full squares of the two respective words, including their signs as oriented ends. For example the jump in the first slice count is $-S$, so the boundary coefficient is $S$ at the singleton marking.

Genericity follows by varying three distinct boundary contacts independently for the triple equations, and four for the full endpoints. Zero side is impossible by disjointness. For polygons one may use small generic variations and fine rounding with unchanged transverse data. Closed paths in either system have zero winding in their **repeated** coordinate. All side and diagonal differences have the same winding because they are fixed complex multiples of a common vector. A difference across two disjoint disks has winding zero. A difference from a second point of one disk to a boundary point of that disk winds as many times as the boundary point goes around, by pushing the second point inside and contracting its path there.

**Pair test.** If the two three-to-one systems have no endpoints, write $m=K_B(p)$ on $\partial A$ and $n=K_A(q)$ on $\partial B$. Then
$$
                              mn=0.                    \tag{3}
$$
Indeed the homology vectors on $T$ are $(m,0)$ and $(0,n)$. Their algebraic intersection must vanish. Two-to-two squares play no role.

The conclusion persists for bounded lists of ends with vanishing total boundary coefficient at each limiting ordered square of positive side, separately in each system. Join opposite ends in shrinking parameter neighborhoods. Use cuts away from the joins to compute $m,n$. In the limiting bouquet the two disks meet just at $O$. No opposite family can approach a joining point, since that would put **both** $r,s$ of a positive square at $O$. The short joins can also be made on the other coordinates in the corresponding disks, staying close to their positive limiting configuration. The ratios of the side and diagonal differences to the prescribed complex multiples of a chosen side remain close to one, so winding equality survives. This is the cancellation argument of VII applied solely to the two systems. The stated use assumes no ends at zero side, verified for the three-to-one words here.

### VIII.3 Open paths with different endpoints

#### VIII.3.1 An exact correction

Cut the torus at a generic $p_*$ and $q_*$ missing every endpoint and with their crossing off both systems. Identify the cut surface with a unit square, increasing $p$ horizontally and $q$ vertically. For any oriented chain $C$ write $h(C)$ for its two signed passage counts through the cuts, positive in the direction of increasing coordinate. This definition also applies to relative chains.

In the open unit square choose oriented chains $L_\alpha,L_\beta$ with $\partial L_\alpha=-\partial\alpha$ and $\partial L_\beta=-\partial\beta$. These exist since each system has equally many starts and ends. One can use polygonal arcs joining opposite ends, in general position, with all intersections counted away from endpoints. Since the joins miss both cuts,
$$
 \det\big(h(\alpha),h(\beta)\big)=
 I(\alpha,L_\beta)+I(L_\alpha,\beta)+I(L_\alpha,L_\beta).
 \tag{4}
$$
Here $I$ is the sum of oriented transverse intersections, first argument followed by second. This follows by intersecting the two closed chains and using $I(\alpha,\beta)=0$. The right side is independent of the joins in the cut square. The first coordinate of $h(\alpha)$ is $K_B(p_*)$ and the second coordinate of $h(\beta)$ is $K_A(q_*)$. The other coordinates **must be retained** for open paths.

This is a usable obstruction if one knows the winding requirements and can certify clear corridors or bound the crossings of the added arcs. For example, for polygonal contours, on a horizontal or vertical segment in a boundary-parameter chart the two remaining square positions are piecewise affine. Testing the opposite family's boundary and disk conditions along the segment computes the correction without tracing that family's components. A calculation at the limit needs clearance, or must retain all possible resolutions of a tie.

#### VIII.3.2 An obstruction from the order of crossings alone

Read crossing letters along the bottom edge left to right and the left edge bottom to top. Use letters $a,b$ for the two systems and inverse letters for negative oriented intersections, using the direction of the edge followed by the direction of the path. Call the words $U,V$. The positive boundary of the rectangle reads
$$
                              U V U^{-1} V^{-1}.          \tag{5}
$$
The opposite sides have the same crossings in reverse order and with opposite signs.

If there are no ends, (5) must freely reduce to the empty word. In fact the arcs in the rectangle pair boundary crossings by noninterleaving pairs of opposite letters of the same type. The innermost such pair cancels, and induction removes the rest. Closed interior components cause no problem.

With ends, delete from (5) the crossings that run to interior ends. What remains must admit the same noninterleaving cancellation. In particular, if $e_a,e_b$ count interior ends of the two types, there must exist a deletion with at most $e_a$ letters of type $a$ and $e_b$ of type $b$. End-to-end arcs can only decrease the available budget. Oppositely charged ends of the same type that have been joined in an isolated disk may first be removed. If the short joins have self-intersections, resolve crossings of the same type preserving orientation inside the disk. This argument requires the disk to miss all other types and both cuts.

The test is finite. For an interval of the word, either leave the first letter unmatched and charge one end, or pair it with any later inverse and add the costs on the inside and the remaining suffix. The empty interval costs zero. Keep all componentwise minimal cost vectors. This is precisely the recursion in [calculation 5](#calculation-5-noninterleaving-crossing-words).

For example, if the two cut words reduce to $a^3$ and $b^2$, the boundary word is $a^3b^2a^{-3}b^{-2}$. Any surviving pair of $a$ letters would cross any surviving pair of $b$ letters. At least six ends of type $a$ or at least four ends of type $b$ are needed. Two of each cannot suffice. Free reduction before testing gives a safe lower bound. Removing adjacent inverses cannot increase the deletion cost, since their former partners can be paired together if both had partners, or the unmatched charge transferred to the remaining partner if just one did.

This test sees information that the determinant loses. For instance $U=aba^{-1}b^{-1}$ and $V=a$ give a zero determinant in abelianized counts but have nontrivial commutator. Two disjoint closed systems cannot have those cut words.

On a fixed torus of two retained labels one can add more letters. Assign a disk to each remaining slot and choose one of those two slots to be on its assigned boundary, the other in its disk. Use at most one such choice for each ordered assignment of the two labels. Different assignments give disjoint families because at least one slot has to lie in disjoint disks. Thus (5) and the componentwise deletion test apply simultaneously to an arbitrary finite alphabet. One can also use opposite retained positions, since they too determine a unique counterclockwise completion. This extends the obstruction to words involving three or four different lobes.

#### VIII.3.3 When one family closes

Suppose $\beta$ is closed with homology $(0,n)$, but $\alpha$ may have arbitrarily many ends. Unwrap just the $p$ coordinate to form a cylinder and lift $\beta$ periodically. On its complement define an integer $H$ by signed intersection of a path from a fixed point to the argument with the lifted $\beta$. It is single-valued. A closed curve on the cylinder has vertical homology on the torus and therefore zero intersection with $(0,n)$. The convention gives $H(p+1,q)=H(p,q)+n$.

Use representatives of the ends in the cut $p$ interval. An oriented component of $\alpha$ from $e$ to $f$ with net $p$ passages $w$ avoids $\beta$. Its lift has constant height. Hence
$$
                   H(f)-H(e)=-nw .
$$
For $n\ne0$ possible partners must have equal heights modulo $|n|$. Closed components of $\alpha$ then have zero $p$ winding. Adding the equations gives the exact constraint
$$
            \sum_{e\in\partial\alpha}\epsilon_e H(e)
                         =-n K_B(p_*),                  \tag{6}
$$
where $\epsilon_e=+1$ at an end and $-1$ at a start. In particular if all endpoints lie in the same component of the cut cylinder's complement of $\beta$, a nonzero $K_B(p_*)$ rules out that configuration. More generally the range of the heights times the number of positive ends bounds $|nK_B(p_*)|$.

There is a second independent check on the same pairing. Use a second drawing, projecting $\alpha$ by $(p,s)$ and $\beta$ by $(r,q)$. Each ordered pair here records an $A$ mark and the immediately preceding $B$ mark, so the two images still cannot meet. The second coordinate of $\beta$ still has degree $n$ and its first has degree zero. Use the same $p$ cut in the new first coordinate. The same path of $\alpha$ has the same $w$. Thus its two endpoints must agree **exactly** in the difference of the two heights evaluated at the two projections. No knowledge of the actual pairing is needed to reject a group with unequal numbers of starts and ends with those invariants.

#### VIII.3.4 A case with arbitrarily many uncancelled ends

Here is a direct specialization independent of the pairing. Suppose $\partial\alpha$ lies in a thin vertical strip $P$ and $\partial\beta$ in a thin horizontal strip $Q$, and
$$
                         \alpha\cap Q=\beta\cap P=\varnothing .
$$
Take the $p$ cut outside $P$ and the $q$ cut outside $Q$. Close the two systems in the disjoint rectangles $P\setminus Q$ and $Q\setminus P$. The first closure keeps the $p$ count and has zero $q$ count by the unused horizontal strip. The second keeps the $q$ count and has zero $p$ count. Thus (3) holds with the given cuts even though no cancellation at a common limiting square was assumed.

For either opposite pair in VII this has a simple geometric test. Suppose the singleton marks of all three-to-one endpoints tend to $O$. In the notation of Section 2 it suffices to exclude the following positive configurations on the limiting disks. Write $C_A,C_B$ for the two limiting boundaries.

* With $q=O$, exclude $p\in C_A\setminus\{O\}$ with $-Jp\in B$ and $(1-J)p\in C_B$.
* With $p=O$, exclude $q\in C_B\setminus\{O\}$ with $(1+J)q\in C_A$ and $Jq\in A$.

These are one-dimensional checks along the two contours. There is also a possible shrinking limit in the strip test. For these opposite pairs the sector of $A$ and the negative of the sector of $B$ fit in a common cone of aperture strictly less than $90^\circ$. Use the separate caps of Section 7, which lie in the respective cones, allowing an arbitrarily small expansion at interpolation. At the singleton point the two vectors to the neighboring contacts in the other disk would then belong to a common acute cone, impossible. Compactness now gives the two empty strips for sufficiently near separate closures. This is one way the intermediate-scale geometry can be used together with the open-path test.

### VIII.4 Computing the winding from a single lobe

The following calculation eliminates the joint closure from the numerical pair test. It uses only the germ directions of homogeneous triples, meaning triples $jjj$. Let the angle of lobe $j$ be strictly between $45^\circ$ and $90^\circ$, as in both four-lobe models. Close the lobe separately by translating its tip a distance of order $h$ into its sector, much larger than the resolution errors. Interpolate to the original walls at a radius tending to zero but much larger than $h$. Take a cut $p_*$ on the terminal wall of lobe $i$ at a sufficiently small fixed radius $\rho$ about $O$. Work first at fixed $\rho$ and then with sufficiently small errors and $h$.

For each pure anchor $Q$ on $j$, write $n_{Q,k}$ for its signed germ count. Let $\kappa_Q$ be the value of $b_Q$ just after the cap divided by the sign at the cap, using the ordering of the three remote contacts. It equals 1 for positive geometric order. Put
$$
 M_{i,j}=K_{D_j}(p_*),\qquad
 M_{i,j}=\frac{1-\sum_{Q\text{ pure on }j}\kappa_Q n_{Q,j}}{2}
           -\sum_{Q\text{ pure on }j}
              \sum_{i<_{\rm cyc} k<_{\rm cyc}j} n_{Q,k}.              \tag{7}
$$
The open cyclic interval runs forward from $i$ to $j$. The disk in the first expression is the separately closed disk of the approximant. The formula holds under collapse and the stated strictness assumptions. If the interval used for the move contains directions in the gaps, their signed sums vanish as explained below.

#### VIII. Proof

A positive square on the closed lobe must use its changed part under collapse. Its limit has $O$ as one mark and all three other marks on $j$. The two-ray tip cannot support a small square. At intermediate scales this follows by dividing by the greatest distance to $O$, using the two unshifted rays or a single wall of vanishing relative slope error. At scale $h$ it follows from the translated rays. A nonzero limiting contact displacement at an anchor has order $O(h)$, since otherwise rescaling by the displacement gives a completion direction on a wall. The triple solve has injective displacement map when the fourth point is fixed, by the nonperpendicularity of its neighbors. This justifies the rescaling. Each strict germ entering the sector supplies one transverse cap crossing. The polar direction along the separate cap decreases from the terminal wall to the outgoing one.

On the outgoing wall of $j$ at radius $\rho$, formula (2) gives $K=(-1-\sum\kappa_Q n_{Q,j})/2$. Moving the basepoint just outside adds one. In coordinates with the interior above a horizontal edge, at $p=(0,-\delta)$ the formerly trivial pair has $u=(\delta,\delta)$, fourth point $(0,\delta)$, and sign $+1$. All other changes require a full endpoint, avoided at this cut.

Now move the basepoint clockwise in the exterior on the circle of radius $\rho$ until the terminal wall of $i$. A full crossing with three remote marks has jump $-S_{\rm germ}$, since this sweep has the same angular orientation as the inward cap crossing. These are exactly the strict remote germs in the swept directions. To see exhaustiveness let $\rho$ decrease. A positive limiting square must be one of the pure anchors. If all other marks shrink, divide by $\rho$. Escape of the other marks to a much larger scale would give an anchored square on two rays, impossible. At comparable scale a square with three marks on the rays cannot have its fourth strictly outside this wedge. Indeed two marks must share a ray. If they are opposite, the angle of the opposite-ray mark to that ray is at most $45^\circ$. If adjacent, take the common ray horizontal. The other-ray mark has coordinates $(a,h')$ with $h'=a\tan\theta>a$. The candidate $a-h'$ is negative, so the other endpoint on the horizontal ray must be $a+h'$. The fourth vertex is then inside the wedge. Reflection handles the other wall. Concentration at a nonzero point of one ray is excluded by the straight wall. The starting position on the outgoing wall can be taken just outside, including an arbitrarily short radial adjustment. This proves (7).

Two conservation rules used here hold anchor by anchor. The signed sum over all outgoing germs is zero by the orientation of the one-dimensional triple locus. One can see it by cutting that locus at a small circle in the missing coordinate and perturbing transversely inside. Each actual passage through a gap has no full intersection near this anchor under collapse. Its signed intersection equals that of a reference passage sweeping the same gap, by local degree with fixed outer ends. Indeed one can move the passage in a small ball in the missing plane. The other parameters stay in an isolating neighborhood of the remote triple, with no intersections on its boundary when the ball is small. At the two passage ends strictness gives clearance. A reference arc sweeping the gap counts precisely its germs with a common reversal of the inward convention. Thus the sum in each gap is zero. In particular
$$
                         \sum_k n_{Q,k}=0.                 \tag{8}
$$

If there is just one pure anchor on $j$, the positive-order parity of a simple lobe forces $\kappa_Q=1$ and $n_{Q,j}$ odd. For the parity, continue the odd count of positively ordered geometric squares on an ellipse along an embedded smooth isotopy. The order cannot change without a collision and no square can shrink in a compact family of regular embeddings. Fine rounding gives the polygon case. Since all transverse cap realizations converge to the same distinct remote marks, they have the same order.

#### VIII. Use of the formula

Whenever both three-to-one words have no ends, or have cancelled as in Section 2, the necessary condition is
$$
                              M_{i,j} M_{j,i}=0.             \tag{9}
$$
For the opposite pair of the angular table, $n_{111,1}=1$, $n_{111,0}=-1$, $n_{333,3}=-1$, $n_{333,0}=1$. Hence $M_{3,1}=M_{1,3}=1$. For the integer table $n_{000,0}=-1$, $n_{000,1}=1$, $n_{222,2}=1$, $n_{222,1}=-1$, giving $M_{2,0}=M_{0,2}=1$. This recovers VII while ignoring every two-to-two contribution.

### VIII.5 What extra anchors must do

For a mixed marked word $w=w_0w_1w_2w_3$ define $t_k=w_{k+1}w_{k+2}w_{k+3}$, cyclically. Write $L_w$ for the signed local count at the separate caps. The global mixed count on the four separate boundary factors is zero, since it is the degree of a map from a compact oriented four-manifold to $\mathbb R^4$ and mixed words exclude side zero. Under collapse this becomes
$$
       L_w+\sum_{k=0}^3 (-1)^k n_{t_k,w_k}=0 .          \tag{10}
$$
Here $n$ sums the signed contributions of all anchors of the indicated triple. The cyclic sign records the change of determinant under remarking. The labels on the actual walk stay fixed. Each mixed three-to-one word has $L_w=0$ for both models by Section 7.

For reference the old signed rows are as follows. A digit string in one sign column gives the sectors of its individual germs.

| Angular $t$ | $+$ | $-$ | Integer $t$ | $+$ | $-$ |
|---|---|---|---|---|---|
| $000$ | 0 | 1 | $000$ | 1 | 0 |
| $001$ | 1 | 0 | $001$ | 01 | 23 |
| $011$ | 2 | 1 | $012$ | 3 | 0 |
| $012$ | 3 | 2 | $033$ | 3 | 0 |
| $033$ | 3 | 0 | $111$ | 1 | 2 |
| $111$ | 1 | 0 | $112$ | 2 | 1 |
| $122$ | 23 | 01 | $122$ | 3 | 2 |
| $222$ | 1 | 2 | $222$ | 2 | 1 |
| $233$ | 0 | 2 | $233$ | 0 | 2 |
| $333$ | 0 | 3 | $333$ | 0 | 3 |

The original three-to-one sums in (10) vanish, as is checked by direct substitution. Fix the pair $1,3$ for angular or $0,2$ for integer. For **each** majority label $j$ in that pair and every $i\ne j$, the net added charge in the word $ijjj$ must therefore vanish.

Suppose each such word receives nonzero charge from at most one extra anchor. Its contribution is then zero individually. A single anchor can enter the marked word in just one slot since the four cyclic deletions of $ijjj$ are distinct. For any extra homogeneous $jjj$ anchor this proves $n_{Q,i}=0$ for every $i\ne j$, so (8) gives $n_{Q,j}=0$ as well. Even if the order of its remote marks is unusual, (7) is unchanged. Any added ends in the two three-to-one systems for that pair cancel within individual limiting squares. Thus (9) still reduces to $1=0$.

This proves the stated necessary condition on extra anchors. For example, adding an eleventh anchor $131$ to the angular table, or any number of rows that affect only two-to-two words of the selected pair and no relevant homogeneous row or three-to-one charge, cannot repair the obstruction. Even two added anchors do not suffice if they charge different relevant three-to-one words and neither word receives a second charge.

### VIII.6 Varying the signs and even the triples

#### VIII.6.1 Keeping only the original ten triples

Assume exactly one anchored square for each triple in the corresponding list in Section 5, and no others. Do **not** prescribe its germs apart from the strictness assumptions. For each row write its four signed entries as a vector in order $0,1,2,3$. The signed linear system (8), (10) with the local counts of Section 7 has the following solutions over the rationals. Actual entries are integral. The two variables $u,v$ are independent parameters in each column.

| Angular | Vector | Integer | Vector |
|---|---|---|---|
| $000$ | $(u-v-1,-u+v+1,0,0)$ | $000$ | $(u-v,-u+v,0,0)$ |
| $001$ | $(-u+v+1,u,-v-1,0)$ | $001$ | $(-u+v,1,u-v,-1)$ |
| $011$ | $(u-1,-u,1,0)$ | $012$ | $(u-v,0,-u+v-1,1)$ |
| $012$ | $(-v-1,0,v,1)$ | $033$ | $(-1,0,0,1)$ |
| $033$ | $(-1,0,0,1)$ | $111$ | $(0,u+1,-u-1,0)$ |
| $111$ | $(-u,u,0,0)$ | $112$ | $(0,-u-1,u+1,0)$ |
| $122$ | $(v,-1,-v,1)$ | $122$ | $(-u+v-1,u,-v,1)$ |
| $222$ | $(0,-v,v,0)$ | $222$ | $(0,-v,v,0)$ |
| $233$ | $(1,0,-1,0)$ | $233$ | $(1,0,-1,0)$ |
| $333$ | $(1,0,0,-1)$ | $333$ | $(1,0,0,-1)$ |

There is no mixed triple supported on just $0,2$ or just $1,3$. Each pure row sends zero net charge into the opposite sector. Any resulting opposite three-to-one ends therefore cancel at the individual limiting anchor. Apply (9) to **both** opposite pairs. With $c_j=n_{jjj,j-1}-n_{jjj,j+1}$, (7) and (8) give $M_{j+2,j}=(1-c_j)/2$. Hence at least one $c_j$ in each opposite pair is 1.

* Angular gives $c=(u-v-1,-u,-v,-1)$. Thus $u=-1$, and $v=-1$ or $v=-3$. In both cases $n_{011,0}=-2$. Row $011$ needs at least four germs and row $122$ needs at least $2|v|+2\ge4$.
* Integer gives $c=(u-v,u+1,-v,-1)$. Thus $u=0$ and $v=-1$. Rows $012$ and $122$ require respective vectors $(1,0,-2,1)$ and $(-2,0,1,1)$. Row $001$ also needs four germs, with vector $(-1,1,1,-1)$.

Thus the angular list needs at least two rows with at least four germs. The integer list needs at least three. This is a lower bound on the sum of the absolute values of the signed entries of each indicated row, hence also on the actual count. These deductions leave open more singular corners with several germs entering the same sector with the same sign.

#### VIII.6.2 Changing the triples

Here count distinct tables of net signed entries indexed by the actual labels, without quotienting by symmetries. As in Section 1, assume ten anchors, at most one with up to four germs and the others with up to two. We first filter supports without that germ bound.

Each of $000,111,222,333$ is required by pure-lobe parity. Each of the five words $0011,1122,2233,0033,0123$ needs a triple from its four cyclic deletions by (10). The five lists of possible triples are disjoint and contain no pure triple. Thus we need only try one choice from each list and at most one further mixed triple. For a necessary parity check, form the bipartite incidence graph between the chosen triples $t$ and the cyclic classes of $kt$ as $k$ runs through the labels. Each triple has even total by (8). Each word has prescribed parity by (10) or pure-lobe parity. For a periodic nonconstant word divide its repeated equation by its repetition number before taking parity. Its local count is zero. Each component must contain an even number of prescribed odd words.

The certificate gives 94 candidate supports per model, all of size ten and none containing a mixed triple on two opposite labels alone. This also rules out nine distinct triples, so repeated anchors with the same triple and entire rows with zero charge cannot occur here. For each support solve the signed equations. The sizes $\sum_k|n_{t,k}|$ are positive even integers. The permitted lists are ten twos or nine twos and one four. Every entry is between $-2$ and $2$ since the row sum vanishes. The certificate exhausts that range in the free coordinates of the exact linear solve.

For each pair use (9) when both words have **individual** zero charge at every possible endpoint. Since each triple occurs only once, a zero entry for a particular sector and triple suffices for cancellation there. No geometric restriction is used on the two-to-two words.

| Filter | Angular | Integer |
|---|---:|---:|
| Distinct signed tables after the linear and germ tests | 96 | 96 |
| After opposite-pair tests | 36 | 36 |
| After all applicable pair tests | 34 | 34 |

The last line precedes application of the new open-path order and height tests to any particular remote geometry. No realizability is asserted.

For example, in the angular table of Section 5 remove $033$, insert $330$ with positive sector 0 and negative sector 3, and reverse the two signs at $333$. Keep the other eight rows. This alternative survives the last line of the table. At the pair $1,3$ one now gets $M_{1,3}=0$ and $M_{3,1}=1$. The product obstruction disappears. This example changes the label list, so the stronger conclusion in Section 6.1 is unaffected. In contrast to the original two constructions, this is only a formal assignment.

The two-disk lemma can also be used when one disk consists of two lobes joined near the junction and the other consists of a separately closed third lobe. The joined disk needs its own slice calculation, and the three-to-one words must be counted with respect to the two new disks. Merely adding the individual winding numbers is not justified. No extra exclusion from that grouping is included in the counts here.

### VIII.7 Local counts and verification

Use separate caps with tips proportional to $(13,14),(-5,12),(-14,-13),(5,-7)$, translated inside their respective sectors and joined back as in Section 4. Only mixed words enter (10). In lexicographically least cyclic markings, their nonzero local signed counts are

| Model | $+1$ | $-1$ |
|---|---|---|
| Angular | $0011,0033,0112,0123,1122,1223,2233$ | $0233$ |
| Integer | $0011,0033,0123,1122,1223,2233$ | $0013,0233$ |

Here the integer $0123$ entry uses collapse. For the angular $0013$ word a local pair with opposite signs has sum zero. All three-to-one words have no local solutions at all.

For the certificate take the translated infinite caps first. Each cap uses $V_i$ outward and $U_{i+1}$ inward. Negative tangents on the second choices account for the sign factor in the code. Opposite strict signs among the determinant and Cramer numerators exclude a nonnegative solution. They also exclude a positive common-tip solution on the same four directions. Indeed, if the determinant vanishes, opposite nonzero Cramer numerators give a mixed-sign vector spanning the kernel by the adjugate identity. The continuous angular inputs are enclosed by Taylor bounds at rational bounds for $\pi$, with each column tested independently at interval endpoints by multilinearity.

There is one exception, the integer all-outgoing assignment of $0123$. Its common-tip kernel is generated by the positive equal parameters and the rank is three. For clarity on the residual, eliminate the first three coordinates on the actual outgoing supports using the last outgoing parameter $s$. Use a continuously chosen annihilator of the first three columns tending to $(7,-3,100,0)$. On a compact positive interval of the straight family the eliminated parameters approach $s$. The scalar residual is affine in $s$ and has constant strict sign on the interval under collapse. On a fixed counting collar inside that interval tilt $V_3$ by $\delta(1,0)$ with the sign of the residual. The derivative of the residual in the tilt is close to $93s>0$. Thus there is no collar crossing throughout the tilt. More explicitly choose a fixed small positive side as counting boundary in the straight portions. The only possible common-ray solution there is this family, with all contacts away from the caps. The trace of the actual supports is unchanged by the original separate closure near that boundary. Tilt the fourth outgoing support from its cap through the collar, interpolating back outside the counting region. For small fixed tilt the sectors remain disjoint. Other assignments are excluded on the collar by compactness. Mixed degree inside is preserved, with no zero-side boundary on the disjoint curves.

At this fixed tilt and then in the rescaled caps the exceptional assignment has all Cramer numerators positive. The determinant has the sign of the tilt, by the check below. Hence it contributes either $+1$ or zero. The zero case is impossible by parity. Sum the row balances (8) modulo two. Four pure words are odd. With zero in $0123$ there would be seven more odd mixed words. All other words are even after the periodic-word convention above. This contradicts even total. Thus the displayed integer local count is forced. This argument needs no regularity at the remote termination of the ray family.

At intermediate scales in the other assignments there are no further solutions by rescaling to the common rays. If the limiting side is zero at a nonzero point of one wall the contacts cannot have mixed lobe labels. For nonlocal endpoints of the comparison curves the strict-germ argument of Section 4 applies with the three labels allowed to differ. An unchanged positive square would contradict collapse. These facts justify (10) for the numerical applications.

The three calculations used in this chapter are [the local mixed words](#calculation-3-the-local-mixed-words), [the ten-row enumeration](#calculation-4-the-ten-row-enumeration) and [the crossing-word recurrence](#calculation-5-noninterleaving-crossing-words).

[Proof directory](#directory-of-proofs) · [Reading routes](#reading-routes) · [Calculations](#computational-certificates)

---

## IX. Cross-lobe comparisons and the twelve-anchor bound

> The central example compares 0223 with 2223, then changes the roles of the opposite lobes. The proof through eleven active anchors uses a finite exact calculation. Sections 7 and 8 retain unbounded multiplicities under explicit support or cancellation hypotheses.

### IX.1 Result

**Theorem.** In either four-lobe model below, collapse requires **at least twelve positive anchored squares with nonzero signed sector vectors**. At least eleven vectors must have an odd entry. This excludes all 34 surviving tables in each column of VIII, Section 6.2, and all eleven-anchor configurations in both models.

This is a finite, computer-assisted obstruction under the polygonal hypotheses below. There is no bound on the number of inactive anchors. The remote arcs need not stay in sectors. There is no requirement of strict completion directions at the anchors. Section 2 defines the vectors directly on a putative collapsing sequence, including when the limiting completion direction is on a wall. They agree with the strict counts of VIII when those apply.

Sections 2–4 give the short argument for the 68 tables. Sections 5–6 use the order of contacts on open paths, first over the integers and then modulo two. Section 7 gives an obstruction for arbitrarily many anchors on certain supports. Section 8 gives a matrix test for combining open words. Section 9 describes the exact verification. The result leaves the unrestricted junction problem open.

#### IX. Setting

The limiting polygonal walk consists of four positively oriented Jordan lobes with closed disks meeting only at $O$. Use the fixed polygonal edge model of VIII, with nonzero edges, genuine corners, no overlaps and no parallel or perpendicular distinct limiting edges. The resolution perturbs the given vertex occurrences without inserting additional edges. Collapse means a sequence of simple resolutions in the prescribed vertex order converges to this walk and the largest side length of a square with all four vertices on the resolution tends to zero. The square itself need not be contained in the disk.

Each passage comes in along $U_i$ and goes out along $V_i$, both directions specified outward from $O$. Lobe $i$ starts at $V_i$ and ends at $U_{i+1}$, with open sector $S_i$ between them counterclockwise. Indices are taken modulo four.

| $i$ | Angular $(U_i,V_i)$ in degrees | Integer $(U_i,V_i)$ |
|---|---|---|
| 0 | $(354,4)$ | $((100,-10),(103,7))$ |
| 1 | $(83,95)$ | $((12,100),(3,107))$ |
| 2 | $(172,186)$ | $((-100,14),(-97,7))$ |
| 3 | $(261,277)$ | $((-16,-100),(3,-93))$ |

Write $J$ for rotation by a positive right angle. Order a square counterclockwise as
$$
 (q_0,q_1,q_2,q_3)=(p,x,y,z)=(p,p+u,p+(I+J)u,p+Ju).
$$
A positive square has nonzero side length. An anchor $Q$ is a positive square with $p=O$ and $x,y,z$ on the limiting walk. Its triple $t$ gives the three remote labels in that order. Count each geometric square once. In this setting there are only finitely many anchors. In fact for each choice of the edges containing $x,z$, the equations $z=Jx$ at $p=O$ have at most one solution. The two directions in this linear solve are independent by nonperpendicularity, including when both contacts are on the same edge. Then $y=x+z$ is fixed.

#### IX. Input from VIII

For clarity these are the precise facts from the previous calculation used in the proof. Close each lobe of a putative collapsing sequence separately, with tip $hP_i$ where
$$
 (P_0,P_1,P_2,P_3)=((13,14),(-5,12),(-14,-13),(5,-7)).
$$
Here $h$ tends to zero more slowly than the errors of resolution. Use translated walls and interpolate back to the actual walls at a radius tending to zero much more slowly than $h$. Denote the resulting disjoint closed disks and their positive boundaries by $D_i,C_i$. Use common arbitrarily small generic perturbations for all the finite comparisons.

A word $w$ prescribes one lobe for each of the four slots. Use signs $S$ of the four-parameter determinant of
$$
 (p-x+y-z,\ Jp-x-Jy+z)
$$
in positive boundary coordinates. Advancing one slot flips the sign. For a mixed word (at least two labels) the algebraic count is zero by degree on the compact product of the four boundary circles. Side zero is excluded. Every endpoint of positive limiting size must use a changed part since the original sequence collapses. Thus exactly one limiting slot is $O$. If this is slot $k$, its remote triple is
$$
 t_k(w)=w_{k+1}w_{k+2}w_{k+3}.
$$
Write $n_{Q,i}$ for the signed number of full squares converging to $Q$ with the changed slot on the separate cap of $i$, marked first. Here the cap includes the interpolation and any changed wall portion. The other three slots have the labels of the three remote marks. Work on a sufficiently near approximant, grouping endpoints in fixed small disjoint neighborhoods of the limiting configurations. Write $n_{t,i}$ for the sum over anchors of triple $t$. Only finitely many limiting configurations need to be tracked. The bounds below also allow passage to a subsequence with every net entry fixed.

The balances from VIII extend to these counts,
$$
 \sum_i n_{Q,i}=0,\qquad
 L_w+\sum_{k=0}^3(-1)^k n_{t_k(w),w_k}=0.                 \tag{1}
$$
Section 2 proves the first directly. The second separates the mixed degree into shrinking and positive limits. The pure count $n_{jjj,j}$ is odd by total square parity on the separate lobe. The positively ordered geometric squares also have odd parity. Fine rounding preserves these counts and a smooth embedded isotopy to an ellipse preserves them modulo two. For the second count restrict to the cyclic order chamber. In a compact smooth family of regular embeddings no positive square can shrink, by the common tangent cone estimate. For the polygonal approximation, a square cannot shrink on a single straight wall or a two-ray tip. A sufficiently small rounding at a fixed corner is a convex or concave graph, where the two extremes of any four points in convex position are adjacent in the hull, whereas in a square with distinct projections they are opposite. On the separate closures a shrinking square at the modified tip is also excluded by rescaling to either the two translated rays or the unshifted rays. At a nonzero point of one ray the interpolated portion has slopes uniformly close to that ray, excluding a square.

Consequently, if at most two pure anchors on a lobe have an odd sector vector, the unique one with an odd entry in its own sector is positively ordered, meaning that $x,y,z$ occur in that order after the tip on the lobe. Indeed every cap realization near a fixed pure anchor has the same remote order, and all even entries contribute zero to order parity.

Write $L_w$ for the net shrinking count. Here is the entire mixed shrinking list in least cyclic markings. An empty entry means there is no endpoint of that word near side zero. The two opposite signs in one cell must both be retained when testing absence.

| Word | Angular | Integer |
|---|---|---|
| $0011$ | $+$ | $+$ |
| $0013$ | $-,+$ | $-$ |
| $0033$ | $+$ | $+$ |
| $0112$ | $+$ | |
| $0123$ | $+$ | $+$ by the collar comparison |
| $0233$ | $-$ | $-$ |
| $1122$ | $+$ | $+$ |
| $1223$ | $+$ | $+$ |
| $2233$ | $+$ | $+$ |

The integer $0123$ cell means a net degree. The all-outgoing rays have a moving family. The small fixed tilt of VIII, Section 7, preserves degree across the counting collar and gives either $+1$ or zero. Zero would give seven odd mixed words and four odd pure words, contrary to (1) modulo two after dividing repeated equations by their repetition number. We never use this cell as an empty word. [Calculation 6](#calculation-6-cross-lobe-and-eleven-anchor-checks) repeats the determinant checks for the other cells.

### IX.2 A common unknown for four slices

Choose a cut $p_i$ on the terminal wall of each lobe at distance $\rho$ from $O$, before the cap in boundary order. Take $\rho$ smaller than the distances of all remote anchor marks, and then pass sufficiently far down the sequence. Regular cuts arbitrarily close to these suffice. For $t=bcd$ put
$$
 K_i(t)=\sum_{\substack{x\in C_b,\ z\in C_d,\ z-p_i=J(x-p_i)\\
                        y=x+z-p_i\in\mathrm{int}\,D_c}}
             \operatorname{sgn}\det(-JT_x,T_z).                          \tag{2}
$$
Tangents are positive. Use signed intersection degree if a remote slice is singular. We use mixed words $it$ only.

Define $\ell_i(t)$ by the same formula on the unshifted infinite walls, with $p_i=U_{i+1}$ and the sector $S_c$ in place of the disk. Positive scaling of $p_i$ changes no sign. The comparison is
$$
 K_i(t)=R_t+\ell_i(t)+\sum_{k=0}^{i}n_{t,k}.              \tag{3}
$$
The same integer $R_t$ works for every $i$. In the pure self-slice omit the trivial pair $x=z=p_i$ on the same straight wall. In particular, **if $t$ is absent the difference of two global counts is the difference of the two ray counts**. The same holds if all its entries vanish.

#### IX. Proof by following the actual passages

Use the $u$-plane. The three disk conditions on $x,y,z$ are inverse images by orientation-preserving similarities. The ordered intersection of the $z$ and $x$ boundaries inside the $y$ disk gives (2), since $\det(-JT_z,T_x)=\det(-JT_x,T_z)$. Separate the count into a small part and a remote part. When $p=O$, the equations $x$ on a wall and $z=Jx$ on another wall have no nonzero solution. Consequently there is a fixed small annulus in $u$ free of neighbor intersections for all small $p$ and sufficiently near approximants. At a cut, the small count is precisely $\ell_i(t)$. The ray solve is invertible and the relevant inequalities are strict, as checked in Section 9. An extra solution at the scale of a cap would require a nonnegative limiting ray solution with at least one zero parameter or a sector boundary equality. The strict exclusions rule these out, except for the trivial self-pair on a straight wall, which stays trivial.

At $p=O$ the remote neighbor pairs are finite by the same two-line solve used to prove finiteness of anchors. Isolate each in its own small neighborhood in the $u$-plane. For all sufficiently small $p$ no pair can cross the boundary of such a neighborhood, by compactness. Outside the anchor neighborhoods the remote degree stays constant, since the $y$ membership cannot change at a neighbor pair. In an anchor neighborhood write $F_Q(p)$ for the local count with the indicated three remote labels. All three remote positions stay on unchanged parts of the separate curves or near those parts. This count can change only at a full square. When $p$ travels on an oriented arc the jump is $-S$ with $p$ first. Indeed elimination of the $x,z$ parameters gives determinant sign $\sigma=\operatorname{sgn}\det(-JT_x,T_z)$. At an entry of the completed point into the $y$ disk the full determinant has sign $-\sigma$, and at an exit it has sign $\sigma$. Equivalently use the orientation computation in Section 3.

Let $T_i$ be the terminal cut $p_i$ and $B_i$ a corresponding cut on the outgoing wall of lobe $i$. On the **actual resolution** the short passage runs from $T_{i-1}$ to $B_i$. There is no full remote square on it under collapse, so
$$
 F_Q(T_{i-1})=F_Q(B_i).
$$
On the **separate closure** the tip runs from $T_i$ to $B_i$. The jump rule gives
$$
 F_Q(T_i)-F_Q(B_i)=n_{Q,i}.
$$
Subtracting yields $n_{Q,i}=F_Q(T_i)-F_Q(T_{i-1})$. This telescopes to (1) at each anchor. Adding over anchors and restoring the ray term proves (3). These identities take place on the approximants and need no clearance at a limiting wall. For strict completion germs one may also sweep counterclockwise between successive terminal cuts. The gap has zero net crossing by comparison with the actual passage. The sweep through the sector reverses the inward cap, giving precisely the convention of VIII.

#### IX. A bound that includes corners

For every anchor,
$$
 \sum_i |n_{Q,i}|\le 8,\qquad |n_{Q,i}|\le 4.
$$
Choose the terminal cuts on a common small circle about $O$. Follow $F_Q$ around this circle, independently of the two tip constructions. The sum of the absolute successive differences at the cuts is at most the number of full crossings with the three remote contacts near $Q$.

On a choice of three incident remote edges, use the signed parameter on the $y$ edge. The equation $Jx-(I+J)y+z=0$ solves for $x,z$ affinely by the invertible neighbor solve. The resulting $p=x+z-y$ is affine with nonzero speed. Otherwise $z'=Jx'$ with the two velocities constrained to the $x,z$ lines, forcing both zero and hence $y'=0$. Thus an edge choice gives at most two crossings of the circle. If any mark is in an edge interior there are at most four choices. If all three are at corners there are up to eight choices. For each, extend the two neighbor supports and start the parameter at the approximating $y$ vertex. The corresponding $p$ tends to $O$ by the limiting solve and is strictly inside the fixed circle. The half-line out of that vertex meets the circle only once. Restricting the other two positions to their edges can only remove crossings. A generic radius and generic arbitrarily near approximants avoid ties. This proves the first bound. The second follows from the zero row sum.

Generic choices can be made first on the actual polygons, since the absence of squares above a fixed positive threshold is open by compactness. Consecutive supporting lines are local coordinates for genuine polygon corners. Equivalently, each line with one contact has one incidence condition and one with two distinct contacts has two independent incidence conditions. One may therefore use generic lines, with square incidences transverse and vertex incidences avoided. On the separate curves choose any further generic adjustments on changed portions small enough to preserve all strict local tests. A further perturbation for the path systems can be made after the full counts are fixed, arbitrarily small compared with the clearances at the cuts and the transverse full data. The counts just computed are unchanged.

For example, with $t=223$, the two ray counts at $0$ and $2$ are $-1$ and $0$ in both models. If there is no $223$ anchor then $K_0(223)=K_2(223)-1$. No shape information about any remote arc occurs in this difference.

### IX.3 From the counts to the torus

For a mixed word choose one slot to be in its assigned closed disk and the other three on their assigned boundaries. The oriented solution set is a compact path system with full square endpoints. As in VIII one may use generic perturbations. The three boundary evaluations at distinct points vary independently, full endpoints use four distinct points, and compactness excludes zero side on the separate disks. There are only finitely many systems to make generic simultaneously.

The following observations apply with integers, or with counts reduced modulo two.

1. The endpoint coefficient can be taken to be the full determinant sign $S$ at marking zero. Relative to this orientation, the signed passage count through the cut of any retained slot $k$ is
   $$
        h_k=(-1)^k K_{w_k}(t_k(w)).                       \tag{4}
   $$
   To see why one can change the interior slot, fix the retained point first. In its $u$-plane call the three inverse images $X,Y,Z$ in cyclic square order. The signed count of $\partial Z\cap\partial X$ in $Y$ equals that of $\partial X\cap\partial Y$ in $Z$ and that of $\partial Y\cap\partial Z$ in $X$. For example, entries and exits of $Y\cap Z$ along $\partial X$ sum to zero. This proves the first equality and cycling gives the other. For the orientations, the jump of each of these counts at a full endpoint is minus the marking-first determinant. Equivalently orient the boundary intersection in the four-dimensional square space by listing the three retained boundary normals with the sign of the permutation moving the interior slot to the end, up to the common orientation fixed by (2). Appending its last normal then gives the same full determinant for every interior choice. Moving slot $k$ to the front gives the factor $(-1)^k$.

2. Suppose there are no shrinking endpoints and the total boundary coefficient vanishes **at each limiting ordered square separately**. Join opposite ends near each such limit, or pair the ends arbitrarily in the modulo two version. All four coordinates can be joined within their respective circles or disks, staying close to their limiting values. This follows from the Jordan collars and the separate local caps. None of the joins meets a cut. If a retained label occurs at least twice in the word then its winding vanishes. Indeed all six difference vectors wind equally on a closed component. On exact configurations they are fixed complex multiples of a side, and on the short joins the ratios to these multiples stay arbitrarily close to one since the limiting side is positive. A difference across disjoint disks has winding zero. A difference from another point of the repeated disk to the retained boundary point winds as often as that boundary point. Push the other point slightly inside and contract its path there. In the modulo two version orient each resulting loop arbitrarily before reducing its degrees.

3. Retain any two positions $k,l$ with two distinct labels. Their ordered points determine the whole counterclockwise square, even when the positions are opposite. Consider another system with the same labels at those positions and different labels at **both** other positions. The projected cycles on the common torus $C_{w_k}\times C_{w_l}$ are disjoint. This holds on the true paths by disjointness of the disks. A meeting involving a short join would give a positive limiting square whose two other positions both belong to intersections of distinct limiting disks. Both would have to be $O$, which is impossible. Thus the determinant of the two pairs of passage counts must be zero in the chosen coefficient ring, by intersection on the torus.

A convenient sufficient condition for the second observation is that the word is aperiodic, has no shrinking endpoints, and the four cyclic deletions account for at most one anchor in total. Indeed the four deletions are distinct, the limiting ordered square is unique if present, and the total mixed degree is zero. Below, call such a word *simple for the count*. This condition is about the list of positive anchors, with multiplicity.

### IX.4 A short certificate for the 68 tables

Write $a,b,c,d$ for four successive labels, starting at any label $a$. Try two choices in each direction,
$$
 w\in\{accd,\ abcc\},\qquad v\in\{cdaa,\ caab\}.               \tag{5}
$$
For a choice $w=at$ require that $t$ is absent and that both $at$ and $ct$ are simple for the count. For $v=ct'$ interchange $a,c$. All these words are aperiodic and none is on the shrinking list. The ray computation gives the following pairs, with the singleton first and the repeated-label comparison second.

| $at$ | $ct$ | Angular $(\ell_a,\ell_c)$ | Integer $(\ell_a,\ell_c)$ |
|---|---|---|---|
| $0223$ | $2223$ | $(-1,0)$ | $(-1,0)$ |
| $0122$ | $2122$ | $(0,1)$ | $(0,1)$ |
| $1330$ | $3330$ | $(0,1)$ | $(-1,0)$ |
| $1233$ | $3233$ | $(-1,0)$ | $(-1,0)$ |
| $2001$ | $0001$ | $(-1,0)$ | $(0,1)$ |
| $2300$ | $0300$ | $(0,1)$ | $(0,1)$ |
| $3112$ | $1112$ | $(-1,0)$ | $(0,1)$ |
| $3011$ | $1011$ | $(0,1)$ | $(0,1)$ |

The comparison word has zero winding in its repeated first label. Equation (3) now forces $K_a(t)=-1$. In $w$ the $c$ coordinate has zero winding by repetition. The reverse choice forces $K_c(t')=-1$ and zero winding in $a$. Thus **one successful choice in each direction suffices for a contradiction**. Here are the exact projections, with words rotated to put the common positions in the same slots. Slots are numbered from zero.

| $w$ | $v$ | Aligned words | Retained slots |
|---|---|---|---|
| $accd$ | $cdaa$ | $accd,\ acda$ | $0,1$ |
| $accd$ | $caab$ | $accd,\ abca$ | $0,2$ |
| $abcc$ | $cdaa$ | $abcc,\ aacd$ | $0,2$ |
| $abcc$ | $caab$ | $cabc,\ caab$ | $0,1$ |

In every row the two projections have intersection number of absolute value one on $C_a\times C_c$, contradicting Section 3.

For example take the angular survivor singled out in VIII, obtained by replacing $033$ by $330$ and reversing the signs on $333$. The triple $223$ is absent. The deletions of $0223$ give no anchor and the only anchor among the deletions of $2223$ is $222$. Likewise $300$ is absent, $2300$ has no candidate and $0300$ has just $000$. Hence $0223$ and $2300$ work. Align them as $0223$ and $0230$ and project onto slots $0,1$. The two remaining assignments are $2,3$ and $3,0$, so neither remaining point can coincide across the two systems.

Here is the complete distribution for the 34 signed tables per model of VIII. Each has just one successful pair when $a$ ranges over $0,1$.

| Witness pair | Angular | Integer |
|---|---:|---:|
| $0223,\ 2300$ | 11 | 5 |
| $0223,\ 2001$ | 2 | 6 |
| $0122,\ 2300$ | 4 | 0 |
| $0122,\ 2001$ | 6 | 0 |
| $1330,\ 3112$ | 0 | 4 |
| $1330,\ 3011$ | 0 | 6 |
| $1233,\ 3112$ | 5 | 11 |
| $1233,\ 3011$ | 6 | 2 |
| Total | 34 | 34 |

#### IX. Removing the bound on germs

Use (1) modulo two. A nonconstant periodic word has repetition number two. Divide its integer equation by two first, since its two copies have equal signs and its local term is zero. The four pure triples are necessary. The five words $0011,1122,2233,0033,0123$ have disjoint deletion sets containing no pure triple. Choose one triple from each, then allow at most one more mixed triple. Join each chosen triple $t$ to the four cyclic classes of $kt$. At every triple the sum of incidences must be even, and each word has its prescribed parity by (1) and the pure counts. Thus each component has an even number of prescribed odd words, and every odd word must be covered.

In each model this leaves 94 possible sets, all with ten distinct triples. In 78 sets (5) works in one way, and in 16 it works in two ways. Thus ten or fewer anchors are impossible without ever choosing the signs. This part of the proof also handles any number of further anchors if they preserve one successful pair. For example, in the worked example above one may add arbitrary anchors whose triples avoid the deletions of $0223,2223,2300,0300$.

For more lobes the same proof works on any selected four disjoint separate closures meeting only at the one limiting junction, provided the local endpoint exclusions, slice comparisons and cancellation conditions in Sections 2–3 hold for the selected words. The numerical parity census is specific to the two four-lobe junctions.

### IX.5 Order on an open path

Use the positive interval coordinate $s$ on each boundary starting at the terminal cut. For two slots $k<l$ of the same label define $I_{kl}(e)=1$ if slot $l$ precedes slot $k$ in this interval at a full endpoint $e$, and zero otherwise. Retain both positions in the path system. They never collide.

**Order identity.** Even when the paths do not close,
$$
 (-1)^l K_{w_l}(t_l)-(-1)^k K_{w_k}(t_k)
             =\sum_e S(e)\, I_{kl}(e).                         \tag{6}
$$
Indeed a positive passage by $l$ increases the indicator by one and a positive passage by $k$ decreases it by one. Negative passages reverse these changes. Its only other possible discontinuity would require a collision. Sum the final value minus the initial value on each oriented arc and use (4). For example if the left cut is passed twice by $l$ and once by $k$, with no negative crossings, the net endpoint contribution must be one.

Here is an explicit orientation check for (4) and (6). In square space with complex coordinates $(p,u)$ let $g_j$ be a defining function for the disk at position $j$, positive inside. For interior slot 2 order the three normal forms as $dg_0,dg_1,dg_3$. Orient the remaining tangent so appending a positive tangent covector gives positive volume. With $p$ in positive tangent and inward normal coordinates, appending the positive boundary parameter differential at slot 0 gives the sign of the $Z,X$ intersection, namely (2). Appending $dg_2$ gives minus the sign of the four normals in slot order. An increasing $g_2$ starts the retained interval, hence the endpoint coefficient is the sign of the four normals in slot order, equal to $S$ by the neighbor elimination. The same construction with the permutation sign for another interior slot preserves this endpoint convention. A cyclic shift of square coordinates preserves the complex orientation of square space and changes the sign of the ordered normals. This proves the alternating signs, including on components with no endpoints.

For a positive endpoint with slot $h$ tending to $O$, slot $h$ comes first among all occurrences of its label in the cut interval. All comparisons between the other three positions depend solely on the order of the distinct remote marks of that anchor. Thus the entire contribution of that anchor in slot $h$ is $(-1)^h n_{Q,w_h}$ times the corresponding indicator. One order must be used for the same anchor in every word. At each shrinking endpoint in the least cyclic markings of Section 1, every repeated pair has $I_{kl}=1$ by the cap calculation. The exceptional integer cell has no repeated pair.

When three slots $k<l<j$ have the same label, the reversed circular order has indicator $I_{kl}+I_{lj}-I_{kj}$. Retain these three positions. Their circular order cannot change, so the signed sum of this indicator over the full endpoints is zero. This condition can also be obtained by combining three instances of (6).

#### IX. Pure triples

For a pure triple $jjj$ the external counts for $i\ne j$ take the form
$$
 K_i(jjj)=H_j-\sum_{i<_{\rm cyc}k<_{\rm cyc}j}n_{jjj,k}.           \tag{7}
$$
The interval runs forward from $i$ to $j$, excluding both ends. In fact (3) and the ray counts $\ell_i(jjj)=0$ for $i\ne j$, $\ell_j(jjj)=-1$ give this with a common integer $H_j$. At the parity stage leave $H_j$ arbitrary.

When only one pure anchor on $j$ has a nonzero signed vector, it is positively ordered and
$$
                         H_j=\frac{1-n_{jjj,j}}{2}.              \tag{8}
$$
For completeness, the normalization of VII gives $-1-2K_j(jjj)=\sum_Q b_Q(T_j)$ on the separate boundary. For each geometric square $b_Q$ jumps by $2S$ at its four marks and has mean zero with one weight for each intervening arc. This rule determines it uniquely. For a positively ordered square $b_Q$ is the sign at the preceding mark. At our terminal cut the value is therefore minus the sign at the changed mark. Every other group with zero net charge in its own sector contributes zero, since the order at a given positive limit is fixed. Thus $K_j(jjj)=(-1+n_{jjj,j})/2$. Remove the local $-1$ and go backwards across sector $j$ to get (8).

One way to verify the normalization is to vary the marked embedding generically from an ellipse. In a chamber of fixed order relative to the mark, $b_Q$ is a fixed multiple of the determinant sign. The oriented one-dimensional family of solutions conserves the signed sum within those chambers except at the marked cut. At a transverse cut the jump of the slice count is the opposite of the jump in $\sum b_Q/2$. More explicitly, after eliminating the neighbors write the inward distance of the fourth point as $g(t,r)$, with $t$ the deformation and $r$ the boundary displacement from the mark. The slice changes by $\sigma\operatorname{sgn}g_t$. The mark of the full square moves at $-g_t/g_r$ and has sign $-\sigma\operatorname{sgn}g_r$. This gives the claimed cancellation. Compactness off degeneracies follows as in Section 1. On the ellipse $(2\cos t,\sin t)$ at its positive major-axis end the unique geometric square has preceding sign $+1$. The nontrivial neighbor solution has $u=(-4/5,4/5)$ and sign $-1$, giving the constant $-1$ in the formula.

### IX.6 Eleven anchors and reduction modulo two

Call an anchor active over a coefficient ring if at least one of its four entries is nonzero in that ring. An inactive anchor drops out of the sector and order equations and all its positive endpoints can be joined locally for the torus tests. In particular in Section 4 one can count just the active anchors over $\mathbb F_2$. The same argument gives at least eleven such anchors, since a unit winding stays nonzero modulo two.

Now suppose there are at most eleven active anchors over $\mathbb Z$. There must be exactly eleven, each active modulo two. We use the following checks in order. For the parity checks alone any number of further even vectors is harmless.

| Necessary condition | Angular | Integer |
|---|---:|---:|
| Eleven-element multisets after incidence parity | 7,371 | 7,371 |
| Multisets escaping the direct test (5) | 820 | 820 |
| Assignments modulo two from (1) on these multisets | 2,960 | 2,960 |
| After the order and torus tests modulo two | 72 | 72 |
| Different supports in the preceding row | 20 | 20 |
| Signed lifts with the allowed remote orders and the Section 2 bound | 4,724 | 4,724 |
| After the first integer intersection tests | 420 | 420 |
| After solving the signed order equations and testing the resulting windings | 32 | 32 |
| After using those same windings modulo two | 0 | 0 |

The units being counted change between some lines. Here are the details.

1. At most eleven triples with repetition give either eleven distinct triples or one of the ten-element supports with a repeated triple. The nine-element and smaller cases are already excluded by incidence parity. For each eleven-element multiset use one variable per sector **per anchor**. In particular the two copies of any repeated triple are separate variables, even if their entries cancel in the word equations.
2. For a parity assignment use (3), (6), (7) over $\mathbb F_2$. Each unknown remote order comparison is one bit used across all appearances of its anchor. For a pure anchor with odd own-sector charge the positive order is forced, since there are at most two parity-active copies of a pure triple. Leave all other order bits free at this stage. This relaxation can only keep extra possibilities.
3. For every word with no shrinking endpoints and even charge at each individual positive endpoint group, impose zero on all repeated coordinates. For each pair with common retained positions and both other labels different, impose the determinant obstruction whenever one diagonal product vanishes by repetition. This is a product of two affine forms required to be zero. Branch on either factor being zero and perform linear elimination. The first parity pass leaves 72 assignments, all on distinct triples, each row with exactly two odd entries. In particular this stage alone proves that if there are exactly eleven anchors active modulo two, their triples must be distinct and lie on one of 20 supports, even in the presence of arbitrary further even rows.
4. The remaining supports have one pure row per lobe. A nonpure triple with a repeated pair has only one relevant order comparison. Try both choices consistently. Solve (1) over the rationals with the prescribed integer parities. Every free variable is an actual entry, hence lies between $-4$ and $4$. Discard fractional entries and rows whose absolute sum exceeds eight. Keep the allowed order choices from the parity test. For this step all other rows are assumed zero over the integers.
5. Use (8) and all zero repeated coordinates of individually cancellable words to determine as many counts as possible. The first products exclude 4,304 lifts. Solve (6) over the rationals for the remaining offsets, rejecting contradictions and forced fractional counts. Impose the integer intersection tests again, also using a vanishing off-diagonal factor when it is known from the equations. This excludes another 388. A count left genuinely undetermined is never assigned an arbitrary numerical value to reject a table.

#### IX. The last 32 in each column

There is one common certificate. Use the two words
$$
                              2300,\qquad 2311 .
$$
Retain their first two positions on $C_2\times C_3$. Their other two positions are assigned to $0,0$ and $1,1$ respectively. Neither word has a shrinking endpoint. In the angular calculation only $2311$ has nonzero endpoint groups, and in the integer calculation only $2300$ does. In either case the two nonzero coefficients have absolute value two.

| Model | $K_2(300)$ | $K_3(002)$ | $K_2(311)$ | $K_3(112)$ |
|---|---:|---:|---:|---:|
| Angular | $-1$ | $0$ | $0$ | $1$ |
| Integer | $-1$ | $0$ | $0$ | $-1$ |

These are forced **integers**. At each endpoint group the number of ends is even, so the paths can be closed modulo two. Their homology vectors reduce to $(1,0)$ and $(0,1)$. The determinant is one in $\mathbb F_2$, whereas disjointness requires zero. This finishes the theorem.

The last step illustrates why two independent feasibility tests would miss information. Solving the parity equations first can leave several possible offsets. The integer order equations determine offsets whose reductions must be used on the very same path systems.

### IX.7 A version with arbitrarily many active anchors

Here is a use of (6) where the calibration paths themselves can have arbitrarily many uncancelled ends. Continue with $a,b,c,d$ in cyclic order. Take $w=accd$ or $w=abcc$ and write $e=d$ in the first case and $e=b$ in the second. Put $t=w_1w_2w_3$. Assume the following conditions on the set of active triples.

* No deletion of $w$ is present.
* The only possible deletion of $ct$ present is $ccc$.
* Neither $cec$ nor $ece$ is present.

All the words used below have no shrinking endpoints. The alternating word $ecec$ has no active endpoint and its first coordinate is repeated. Thus $K_e(cec)=0$. The ray calculation gives $\ell_c(cec)=\ell_e(cec)=0$. Since $cec$ is absent, (3) gives $K_c(cec)=0$. This determines the winding at the middle one of the three equal labels in the comparison word, even when the other two windings are unknown.

For a pure anchor $Q$ on $c$, write $x,y,z$ for its three remote positions in geometric order and $\prec$ for precedence on the lobe starting from its outgoing side. Define
$$
 A_{c,d}=\sum_{Q\text{ pure on }c} n_{Q,d}\,[y\prec x],
 \qquad
 B_{c,b}=\sum_{Q\text{ pure on }c} n_{Q,b}\,[z\prec y].
$$
A bracket equals one when its condition holds and zero otherwise. The two formulas are
$$
 K_a(ccd)=-1+A_{c,d},\qquad
 K_a(bcc)=-1-B_{c,b}.                                     \tag{9}
$$
Each requires only its own hypotheses.

For the first, use $cccd$ and slots $0,1$ in (6). The right side is $-A_{c,d}$ because the changed slot is 3. Slot 1 has count zero by the alternating word. Therefore $K_c(ccd)=A_{c,d}$. For the second use $cbcc$ and slots $0,3$. Their respective remote marks are $z,y$ and the changed slot is 1. The right side is $-\sum_Q n_{Q,b}[y\prec z]$. The sum of the $n_{Q,b}$ is zero by the degree of $cbcc$, so the right side equals $B_{c,b}$. Slot 3 has count zero. This gives $K_c(bcc)=-B_{c,b}$. Subtract one by (3) and the table in Section 4 in both cases.

Use (9) also with $a,c$ interchanged and $b,d$ interchanged. If one choice exists in each direction then the two resulting expressions have product zero. For example the pair $0223,2300$ now requires
$$
                        (A_{2,3}-1)(-1-B_{0,3})=0.
$$
Thus an escape requires $A_{2,3}=1$ or $B_{0,3}=-1$, allowing both. Adding many positively ordered pure anchors makes both sums zero and cannot supply the required value. More generally, if the compared pair has the same order at every contributing anchor, its sum vanishes by the calibration word's degree.

In each model, **82 of the 94** ten-triple supports admit a pair satisfying these hypotheses with arbitrary multiplicities. They are excluded whenever the indicated inversion sums vanish, in particular if all the pure anchors are positively ordered. The other 12 supports do not have this particular certificate with unbounded repetitions. The ten- and eleven-anchor proofs above include them without this order assumption. The argument of (9) also allows additional triples outside the specified deletion sets.

### IX.8 Closing different words together

The preceding tests need not be confined to one word at a time. This gives a second extension with no bound on the number of anchors. It allows every main word on both sides of the intersection test to have uncancelled endpoints.

Fix a torus of two retained slots with distinct labels. In the two other slots let one family of assignments be $\mathcal A$ and another be $\mathcal B$. Require that a word from one family differs from every word of the other in **both** unretained slots. Exclude shrinking endpoints for the words used. Form a matrix $E_{\mathcal A}$ with columns the words, and rows the limiting ordered positive squares, including the slot at $O$. The entry is the endpoint coefficient at this square, summed over its nearby realizations. Crucially the row does **not** distinguish two labels assigned to the slot at $O$ if its limiting ordered positions are the same. Form $W_{\mathcal A}$ with two rows giving the passage counts (4) at the two retained slots. Use the same conventions on $\mathcal B$.

For $u\in\ker E_{\mathcal A}$ and $v\in\ker E_{\mathcal B}$ the necessary condition is
$$
            \det(W_{\mathcal A}u,W_{\mathcal B}v)=0.                  \tag{10}
$$
Indeed take the indicated linear combinations of paths on the torus. Reverse orientations for negative multiplicities. Every endpoint can be matched in a shrinking neighborhood of its projected limiting point, so the two combinations close. For this argument the joins take place only on the two retained circles. The proof of disjointness in Section 3 still applies, even if an unretained slot changes label at a join. The passage numbers add. This proves (10) for integral coefficients and over $\mathbb F_2$. Clearing denominators gives the rational case as well. In particular, over a field, if one image of the kernel spans the two-dimensional space the other must vanish. If both are nonzero, they must lie on the same line.

#### IX. An example with both sides open

Retain slots $0,1$ with labels $2,3$. Take
$$
          \mathcal A=\{2300,2320\},\qquad
          \mathcal B=\{2311,2313\}.
$$
The two sets of possible labels in slot 2 are $\{0,2\}$ and $\{1\}$. In slot 3 they are $\{0\}$ and $\{1,3\}$. All four words have empty local lists. Make these assumptions, allowing arbitrary numbers of endpoints.

* On the first side the only nonzero endpoint coefficients occur at slot 2, so their triple is $023$. For each such anchor $n_{Q,0}+n_{Q,2}=0$.
* On the second side the only nonzero endpoint coefficients occur at slot 3, so their triple is $231$. For each such anchor $n_{Q,1}+n_{Q,3}=0$.
* The six triples $300,320,311,313,112,132$ have zero aggregate vector. In each of the six comparison words in the next table every positive endpoint group has zero coefficient separately.

Now $(1,1)$ lies in the kernel on each side. None of the comparison words has local endpoints, and each of their first labels is repeated. Thus each comparison winding is zero. Equation (3) gives the following values in both models.

| Slice | Comparison | Difference of ray counts, hence slice value |
|---|---|---:|
| $K_2(300)$ | $0300$ | $-1$ |
| $K_2(320)$ | $0320$ | $0$ |
| $K_2(311)$ | $1311$ | $0$ |
| $K_2(313)$ | $3313$ | $0$ |
| $K_3(112)$ | $1112$ | $-1$ |
| $K_3(132)$ | $1132$ | $0$ |

By (4) the two aggregate vectors are $(-1,*)$ and $(0,1)$. Their determinant is $-1$ for every value of the unused entry. This contradicts (10).

For a concrete formal application start with the angular survivor in Section 4. Add any positive number of pairs of $023$ anchors with opposite vectors $\pm(1,0,-1,0)$, and any positive number of pairs of $231$ anchors with opposite vectors $\pm(0,1,0,-1)$. Each copy is a distinct limiting square. These additions preserve (1) and create uncancelled endpoints for **each** of the four main words at distinct limits. The aggregate test excludes the whole family. This is a statement about necessary data and makes no assertion that the added anchors are realizable. The original table may also be varied as long as the three conditions hold.

### IX.9 Exact verification and scope

[Calculation 6](#calculation-6-cross-lobe-and-eleven-anchor-checks) uses the Python standard library. Run it with Python 3.10 or later with assertions enabled. It recomputes the translated cap determinants, the local slices, the distributions in Sections 4 and 6, the last common certificate, the 82 supports in Section 7 and the six slice differences in Section 8. It uses the collar argument below for the integer family. It does not sample any remote polygons.

#### IX. Ray arithmetic

For a terminal direction $P$ and chosen neighbor rays $X,Z$, put $x=sX$, $z=rZ$ and $H=P-JP$. With $[v,w]=\det(v,w)$ set
$$
 D=[-JX,Z],\quad M=[H,Z],\quad N=[-JX,H],
 \qquad Y=MX+NZ-DP.
$$
Then $s=M/D$, $r=N/D$ and $y=Y/D$. For the two bounding rays $f,g$ of the required sector test
$$
                  D,\quad M,\quad N,\quad [f,Y],\quad [Y,g].
$$
Uniform agreement of all five strict signs gives a contribution of $\operatorname{sgn}D$ times $-1$ for each incoming choice. Two opposite strict signs exclude the assignment, even on the boundary. The self-pair of two terminal rays on the marked lobe is omitted for the pure self-slice. A determinant or numerator that would obstruct these decisions triggers an assertion.

For the angular inputs the computation encloses each tangent using alternating Taylor bounds on offsets of at most nine degrees with
$3.141592653589793<\pi<3.141592653589794$. Each test is separately affine in independent copies of the ray vectors. For example $M$ is independent of $X$ and $N$ is independent of $Z$. Thus endpoint tests enclose every value, even when the same geometric ray occurs several times. Integer inputs use the exact vectors.

For full local squares the program uses the four determinant columns of the residual in Section 1 and their four Cramer replacements. A uniform strict sign common to all five gives an interior solution. Opposite signs exclude one. In a singular system nonzero replacement determinants already exclude the affine solution. They also give a kernel vector with mixed signs when the determinant vanishes and there are two opposite replacement signs. This excludes extra intermediate scales by rescaling to the common tip. In the one exceptional integer assignment the positive kernel is handled by the collar argument. The repeated-label order comparisons use incoming before outgoing, reversed distance on a common incoming ray and increasing distance on a common outgoing ray.

#### IX. The integer collar

Here are the details of the exceptional step from VIII. The four outgoing vectors, in slot order, satisfy the square equations with equal positive parameters. For their four columns the rank is three. The nonzero Cramer replacements verified in the program certify rank at least three. A left annihilator is $(7,-3,100,0)$. Choose the side-length boundary of the local count small and fixed inside the straight portions. The only common-ray solution on this boundary is the outgoing family at the prescribed scale. In particular none of the four contacts is at the tip.

On the actual nearby supporting lines eliminate the first three parameters using the fourth parameter $s$. Use a continuously chosen annihilator of the first three columns approaching the one above. The remaining scalar residual is affine in $s$. On a compact interval of positive $s$ surrounding the counting boundary the three eliminated parameters tend uniformly to $s$. Collapse forbids a zero there because all four marks would be on actual unchanged segments. Thus the residual has one strict sign on this interval.

Tilt the last outgoing support in direction $(1,0)$ with the sign of this residual. Take the tilt about its nearby tip, extending the tilt across the counting collar and interpolating back beyond it. The derivative of the residual tends to $93s$, since the last column block sends $(1,0)$ to $(-1,0,1,0)$. So for small fixed tilt there is no crossing throughout the deformation on the counting boundary. Other assignments are excluded there by compactness. The local mixed degree is unchanged, since the separate disks stay disjoint. At fixed nonzero tilt the former common-tip kernel disappears. On rescaling at the cap all four replacement determinants remain positive, while the column determinant has the sign of the tilt. Thus the exceptional assignment contributes $+1$ or zero. The parity argument in Section 1 forces $+1$. Only its net degree is used. No order test involves this all-distinct word and it is excluded from every closed projection in the computation.

#### IX. What the obstruction leaves open

The count measures nonzero entries on individual anchors. Two different anchors of the same triple with opposite charges cannot simply be discarded. In a denser support both words of a proposed pair may have odd endpoints at distinct limiting squares. Even combinations as in (10) can then lack a useful closed projection on the torus. Equation (6) still controls the difference of their passage counts, but it does not determine all intersections of any added joining arcs. This is the remaining difficulty even for the two ray models. For arbitrary valence or several junctions, a further issue is producing the required local slice differences and identifying separate disks for the projections. No general exclusion or counterexample is claimed.

[Proof directory](#directory-of-proofs) · [Reading routes](#reading-routes) · [Calculations](#computational-certificates)

---

## X. Whole-curve sweeps and the graph of triangles

> This chapter works with the original parameter order. The parity and component arguments allow arbitrary numbers of visits under the stated geometric hypotheses. The three explicit graph examples verify computations on fixed walks. They do not exhaust the possible walks.

### X.1 Main result and remaining question

A square is inscribed if its four vertices are on the curve. Its sides may leave the region. Call the largest side $M(P)$. Collapse of a fixed limiting polygonal walk $G$ means that a sequence of simple resolutions $P_n$ in the given vertex order converges to $G$ with $M(P_n)\to0$.

The new argument keeps the contacts on the whole resolved curve. It gives necessary conditions for collapse at arbitrarily many junctions and of arbitrary valence. Whether every singular configuration must violate these conditions remains open.

**Sweep theorem.** Consider a generic smooth Jordan curve $C$ bounding $D$. Move a right-isosceles triangle with vertices $p,x,z$ on $C$, where $z-p=J(x-p)$ and $J$ is counterclockwise rotation through $90^\circ$. Its completion is $y=x+z-p$. Take just the paths with $y$ inside, or just those with $y$ outside. Retain only paths with full-square endpoints. In either case the number of times the moving leg $[p,x]$ sweeps a generic point $a$, modulo two, equals
$$
 {\bf1}_D(a)+\sum_{\text{geometric inscribed squares }Q}{\bf1}_{Q}(a)
 \pmod 2 .                                                    \tag{1}
$$
Here $Q$ in the indicator is the filled square. Each square occurs once, even though there are four possible starting vertices. The same identity holds for a bent leg given by a fixed path in the square template, with the indicators of the squares replaced by the winding parities of the corresponding four bent legs.

Three consequences are particularly useful.

* Under collapse, every filled face of $G$ must be swept by a single connected set of triples issuing from vanishing configurations, separately for the inside and outside choices. The same set must work for every fixed template path between the first two vertices.
* At every interior point $a$, collapse forces a specific configuration on four rays from $a$ spaced by $45^\circ$. Two of its marks must be at distance at least $(1+\sqrt2)\operatorname{dist}(a,G)$. This gives a size theorem even for some arbitrarily long regions.
* There is a finite graph on the parameter triples of $G$ and a binary linear obstruction. A contact must follow the actual visit through a junction. Matching two copies of a point solely because their planar coordinates agree would lose this condition.

### X.2 Proof of the identity

Parameterize $C$ positively by a circle $S$. Use counterclockwise square coordinates
$$
             (p,x,y,z)=(p,p+u,p+(1+J)u,p+Ju).
$$
Identify vectors with complex numbers when using the template. Discard $u=0$.

#### X. The path system

In $S^3$ the equation $z-p=J(x-p)$ gives a compact one-manifold for a generic smooth embedding. Positive solutions stay away from zero side, since in a sufficiently short regular arc the two chords at $p$ cannot be perpendicular. The three evaluation points are distinct and can be varied independently for transversality. Requiring $y\in C$ is the transverse full-square cut, using a fourth distinct evaluation. The two choices $y\in\overline D$ and $y\notin D$ each give paths whose boundary consists of the same marked squares. In formulas, $D$ denotes the open filling. At an endpoint, exactly one arc lies on each side. The projection to the parameter pair $(p,x)$ embeds the path system in the two-contact torus since the pair determines $z$.

Take either choice. Discard every circle component. Work with coefficients modulo two. Form the sum of the two endpoint tracks of the moving leg, one track in $S$ for $p$ and one for $x$, for each remaining path. Denote their sum by $Z$. This is a cycle. At each geometric square, each of its four parameters occurs once as a $p$ and once as an $x$.

#### X. Why the two contact tracks together go once around the circle modulo two

For distinct parameters $p,x$ write $[p,x]_S$ for the forward interval in the parameter circle. Along a connected triple arc these intervals vary continuously since $p$ and $x$ cannot collide. Sweep the intervals over that arc. The boundary consists of the two parameter tracks and the two forward intervals at its ends. Hence in homology $Z$ equals the sum of the four forward intervals at every full square, summed over geometric squares.

At a square number the geometric vertices $0,1,2,3$ counterclockwise. Write $r_k$ for the rank on $S$ of slot $k$, measured from a cut off the marks. The number of times the four forward intervals in sequence go around $S$ is the number of descents $r_{k+1}<r_k$, including the wrap from slot 3 to 0. That number is one for positive order, three for reversed order and two for the other orders.

There are oddly many squares of positive order and evenly many of reversed order. For clarity, this uses the elementary smooth parity argument. Join the embedding to a noncircular ellipse by a smooth embedded isotopy. In this compact family no square can shrink. After generic perturbation relative to the ends, independent evaluation at the four marks makes the marked solution set a compact one-manifold. Divide by the free cyclic marking action. Parameter order cannot change without a collision. Parity in each cyclic-order class is therefore invariant. The ellipse has just one geometric square and its order is positive. Indeed mapping the ellipse to the circle shows that every inscribed parallelogram is centered, and the square requirement fixes the two perpendicular equal diagonals.

It follows that
$$
                              [Z]=[S]\quad\text{over }\mathbb F_2.      \tag{2}
$$
This is the global information used below. Discarding circles was harmless, since on a circle component the two contact maps are homotopic by the same forward-interval construction.

#### X. Sweeping in the plane

For one path put $L(t,s)=p(t)+s(x(t)-p(t))$ with $0\le s\le1$. The boundary of this parameter rectangle maps to the two tracks and the two endpoint legs. Add these rectangles over all the retained paths. The tracks form $Z$, now on $C$. The endpoint legs form precisely one circuit of each geometric square. The winding parity of this combined boundary about $a$ is the parity of the covering count at a regular value. Equations (1) and (2) follow. If the boundary winding is odd the image must contain $a$, without any regular-value requirement.

More generally replace $s$ by any fixed continuous complex-valued path $\alpha(s)$ from 0 to 1, so that
$$
                L_\alpha(t,s)=p(t)+\alpha(s)(x(t)-p(t)).            \tag{3}
$$
Use the winding parity of the four endpoint paths around each square. In particular the quarter-circle from 0 to 1 along the circumcircle of $0,1,1+i,i$, avoiding the other two marks, gives one circumcircle per full square. The formula then counts filled circumdisks. All statements concerning winding about a point assume it misses the boundary paths in question.

There is a pointwise strengthening. In any connected set avoiding $C$ and all endpoint legs, each individual path rectangle has constant boundary winding parity. If the sum is one there, **one and the same triple path sweeps the entire set**. There is no need to assemble a different path for each point.

### X.3 The four rays seen from an interior point

Let a simple polygon bound $D$, let $a\in D$, and put $r=\operatorname{dist}(a,\partial D)$. For a unit complex number $v$, write $v_j=e^{ij\pi/4}v$.

**Four-ray alternative.** Either $M(P)\ge\sqrt2\,r$ or, for each of the two fourth-point choices, there are $v$ and $s,t\ge r$ such that
$$
\begin{aligned}
 x &= a+s v_0,\\
 y &= a+(\sqrt2 s+t)v_1,\\
 z &= a+(s+\sqrt2 t)v_2,\\
 p &= a+t v_3.                                                \tag{4}
\end{aligned}
$$
The three points $p,x,z$ belong to the boundary. For the first choice $y\in\overline D$ and for the second $y\notin D$. At a nongeneric limit the two witnesses could coincide on the boundary. The formulas are also necessary in each filled face of a collapsing walk, with membership interpreted as in Section 4.

To prove this, first suppose the curve is generic smooth and $M<\sqrt2 r$. A point in the closed circumdisk of an inscribed square of side $b$ is within $b/\sqrt2$ of at least one vertex. Indeed the vertex making angle at most $45^\circ$ with its radius from the center has this property by the cosine rule. Thus $a$ lies outside all the inscribed circumdisks. The quarter-circle version of (1) forces $a$ to lie on a moving circumarc between $p$ and $x$ for each choice of side. Looking from $a$ the rays to $x,y,z,p$ are successive at spacing $45^\circ$ by the inscribed angle theorem. Take their first and last distances to be $s,t$. Substitution into $z=p+J(x-p)$ and $y=x+z-p$ gives (4). Both distances are at least $r$.

For a polygon take smooth generic embedded approximations in the fixed parameter order. These are obtained by rounding the finitely many corners and then making arbitrarily small generic smooth perturbations. If $M(P)<\sqrt2 r$, the strict inequality persists sufficiently far down this sequence. Otherwise compactness of the four marks gives a square at least that large on $P$. The distance to the approximating boundary tends to $r$ and membership away from the boundary is preserved by winding. Pass to the limit in (4). Its lower bounds keep the square nondegenerate. The same limit proof works for a collapsing sequence with $a$ in a filled face.

#### X. A size obstruction with no bound on the outer radius

The two far points $y,z$ in the inside witness are in the closed filling and obey
$$
 \angle yaz=45^\circ,\qquad
 \min\{|y-a|,|z-a|\}\ge(1+\sqrt2)r,\qquad
 \frac1{\sqrt2}<\frac{|y-a|}{|z-a|}<\sqrt2.                   \tag{5}
$$
In fact $z$ must be a boundary point and $p,x$ must also be boundary points at the exact radii in (4).

Consequently if the part of the closed filling at radii at least $(1+\sqrt2)r$ contains no such pair, there is a square of side at least $\sqrt2 r$. In particular, the far part may extend arbitrarily far within a cone of aperture less than $45^\circ$. It may also extend along several thin cones whose bearing sets avoid differences of $45^\circ$.

For example, take a polygon containing the unit disk centered at the origin, with all portions outside the disk of radius $2.4$ confined to the four angular intervals of half-width $10^\circ$ about the coordinate axes. Any two such directions have circular separation at most $20^\circ$ or at least $70^\circ$. This excludes (5) and gives a square of side at least $\sqrt2$, independent of the lengths and detailed shapes of the four extensions. One may use any guaranteed inner radius in place of the true distance $r$ for this exclusion.

The special bound for a concentric annulus is already known. See Benjamin Matschke, [*On the Square Peg Problem and Its Relatives*](https://www.math.u-bordeaux.fr/~bmatschke/SquarePegAndRelatives2_05.pdf), Theorem 1.3. That result includes equality at the outer radius and a more general class of curves. Here the extra test is the simultaneous requirement on separated directions, radii, contacts and positions of the fourth point.

#### X. The straight leg

The straight version has a different consequence. Under collapse, through every $a$ in a filled face there must be a segment $[p,x]$ of each type with $p,x,z$ on the walk and $y$ on the specified side. Its length is at least $2r$. Indeed $a$ is between $p,x$, both at distance at least $r$. For an inside witness the diameter of the closed filling is at least $2\sqrt2 r$. A single family of triples must meet both the straight and the circumarc test in the sense made precise next.

### X.4 Limiting paths retain the visits

Let $G:S\to\mathbb C$ be a fixed polygonal walk parameterized in vertex order, where $S=\mathbb R/N\mathbb Z$ and each edge has unit parameter length. Put
$$
 D_G=\{a\notin G(S):|\operatorname{wind}(G,a)|=1\},\qquad
 F_G=D_G\cup G(S).
$$
A limiting simple resolution has absolute winding 0 or 1 off the trace. A filled face is a connected component of $D_G$. For the moment assume nonzero edges and that distinct edges meet only at shared endpoints. The visit indices over any multiple point are retained separately.

A triple of parameters is recorded by $(b,h,k,\epsilon)$, where $b$ is the parameter for $p$, $h$ the forward parameter distance to $x$, $k$ the forward distance to $z$, and $\epsilon$ records $h<k$ or $h>k$. Keep the **closed** ranges $0\le h,k\le N$ in the limit, with separate copies for the two orders. For example $h=0$ and $h=N$ both give $x=p$ at a single visit, but one records a short forward arc and the other an entire turn.

For a choice of inside or outside, take the space of positive solutions
$$
 p=G(b),\quad x=G(b+h),\quad z=G(b+k),\quad z-p=J(x-p),
 \qquad y=x+z-p .                                            \tag{6}
$$
Require $y\in F_G$ for the inside space, $y\notin D_G$ for the outside space. Close each space in the parameter lift just described. Include also the isolated possible vanishing triples over vertex visits in the appropriate order copies. A vanishing configuration over a repeated vertex will be called a junction node.

**Component condition.** For each filled face $U$ and each choice of side, one connected component must contain two junction nodes $e,f$ with the following property. At a node $e$, let $A_e$ be the image of the forward interval of length $h$ from its first mark to its second. This is a closed subwalk since the two planar endpoints coincide. Then
$$
 \operatorname{wind}(A_e,a)-\operatorname{wind}(A_f,a)
                  \equiv 1\pmod 2 \quad (a\in U).             \tag{7}
$$
Moreover that component must sweep all of $U$ by (3) for every fixed continuous template $\alpha$ from 0 to 1.

Here and in the finite test a junction may have arbitrarily many visits. The two nodes need not lie over the same junction.

#### X. Proof

Smooth the collapsing resolutions generically, with errors chosen separately at each index so the largest square still tends to zero. This is possible by compactness above any fixed positive threshold. Arrange convergence in the fixed parameter order, with $C^1$ convergence on compact subintervals of open edges. The full-square endpoints can only shrink to repeated sites. Indeed the original polygons admit no square confined to one line or to the two rays at one corner. A square has at most two vertices on a line. Two pairs of adjacent vertices would require parallel lines, while two pairs of opposite vertices would require both directions along each diagonal from their intersection. For fixed polygons, sufficiently fine smoothing by convex or concave corner graphs introduces no arbitrarily small squares at ordinary corners. Four points in convex position on such a graph have adjacent extreme points in the graph coordinate, whereas distinct projections of square vertices have opposite extreme points. Generic perturbation may then be taken sufficiently small in the smooth topology to preserve the needed exclusions.

Fix $a_0\in U$. By (1) choose on each approximant a retained triple arc with odd rectangle winding about $a_0$. Pass to a subsequence on which the two ends converge in the lift. The two limiting full squares give junction nodes $e,f$. Along the arc the forward intervals from $p$ to $x$ vary continuously. Their whole sweep in the boundary circle shows that the winding of the two contact tracks joined by the short endpoint legs equals, modulo two, the sum of the windings of the two end intervals closed by those legs. The limiting legs shrink away from $a_0$. This gives (7).

The compact connected arc images in the lifted parameter space have a Hausdorff-convergent subsequence. Its limit is connected, contains $e,f$, and satisfies the stated membership and contact conditions wherever the side is positive. It cannot contain a zero-side point over an open edge. There a triple near one regular parameter would have both chords in a narrow double cone about a line, and distinct open edge parameters cannot represent the same planar point under the hypotheses. Thus the connected limit lies in the stated component.

For any $a\in U$, (7) has the same value as at $a_0$. For a given $\alpha$ the two endpoint template paths shrink uniformly to their respective junctions, since the image of $\alpha$ is bounded. The winding of the rectangle about $a$ is consequently odd for all sufficiently large indices. There is a triple on the chosen arc whose template path passes through $a$. Passing to the same compact limit gives the assertion, since an interior point cannot be reached by a zero-side configuration. This argument applies to every $a,\alpha$ after the connected limit was fixed. It does not require simultaneous convergence of a choice of witness for each pair.

This explains the difference between a local test at each scale and (7). It is insufficient to place a large right triangle somewhere on the walk. The triangle must belong to a family reachable from the designated visits, on the designated side, without changing the order of the three parameters.


### X.5 Finite tests on the lifted graph

Assume in addition that distinct edges of $G$ are neither parallel nor perpendicular. [Calculation 7](#calculation-7-the-lifted-graph-and-the-two-colors) works over the rationals. It has no bound on the number of visits or junctions. It tests fixed limiting walks with vertex-only meetings. The walk itself can have a continuum of squares.

#### X. Building the graph

For three edge supports write
$$
 p=A+\sigma U,\quad x=B+\tau V,\quad z=C+\rho W.
$$
Solving
$$
             -JV\,\tau+W\,\rho=p-Jp+JB-C
$$
gives affine functions of $\sigma$. The determinant is nonzero even if the last two edges coincide. Clip the three edge parameters to $[0,1]$. The result is an interval, a point or the empty set. The completion $y$ is affine on an interval. Split wherever its status relative to the walk changes, allowing overlap with the walk. Inside and outside both allow the trace itself at the limit. Lift the interval by its strict parameter order on the open part. The two possible limits of a forward separation at a collision must be kept distinct.

Isolated points add no connections. A segment with one end contact fixed at an edge vertex can be represented twice on the two incident supports. Such coincident pieces can be merged, or retained in parallel with free total multiplicity. Indeed on a positive open interval the first parameter varies in an open edge. If another parameter is a vertex throughout, its value fixes the other contact by the equation. The two support descriptions agree on the interval where this holds. There is no other way for open pieces to meet in the lifted parameter space. Isolated zero triples over visits are added as needed.

Call an interval **regular** here if all three parameters are in open edges on its relative interior. There is an additional pruning rule for such an interval. On every compact subinterval in its interior, nearby resolutions followed by sufficiently fine smoothings have a single nearby arc of solutions, by the invertible two-variable solve. In particular there can be no change from a strictly interior to a strictly exterior completion anywhere along the interval under collapse. Two strict witnesses of opposite sides already force a persistent square, by the intermediate value theorem. One strict witness fixes the side on every compact subinterval, including stretches where the limiting completion rides along the trace. If the whole completion segment is on the trace, allow one common undetermined side. For an interval with a contact fixed at a vertex we retain both possible sides where allowed and impose no uniqueness.

The side and uniqueness statements on open pieces are local in the parameter lift. They do not exclude additional branches approaching either endpoint.

#### X. The full vector of edge visits

For a vanishing triple $e$ write $m(e)\in\mathbb F_2^N$ for the indicator of the occurrence edges of the forward subwalk $A_e$ of Section 4. For example, with $N=6$ the pair $b=4,h=3$ gives ones at edges $4,5,0$. An entire turn gives all ones. Let $E$ consist of the possible limiting marked full-square endpoints.

For **each** side the following must hold, after the pruning above if desired,
$$
 {\bf 1}\in \operatorname{span}_{\mathbb F_2}
       \{m(e)+m(f): e,f\in E \text{ in a common component}\}.        \tag{8}
$$
The vector on the left has $N$ ones. To prove (8), choose one cut in each open edge. For sufficiently close approximants every endpoint interval covers precisely the cuts in its limiting mask, with the visits and order interpreted before passing to the limit. Under collapse the cut locations are uniformly separated from the shrinking marks. Any actual arc has its two endpoint types in one component. Otherwise take a subsequential connected limit as in Section 4, using the finite set of types and the pruning rule. Finally sum over the actual arcs. The descent calculation in Section 2 gives one modulo two at every cut. This is a simultaneous statement about the whole vector. Testing a different pairing of endpoints separately at each cut would weaken it.

#### X. A simultaneous parity test

A full square shrinking to a repeated site has four limiting visit indices, possibly repeated. Use a parameter cut just before visit zero. Sort the visits with multiplicity and retain the ordering of all four actual marks, including those tending to the same visit. Start the geometric slots at the earliest actual mark. The remaining three ranks have six permutations. At least two visits are needed, by the one-corner exclusion. These possibilities overestimate the feasible list. Associate one binary unknown to each type, the parity of the number of geometric squares of that type. Use the **same** unknown on both sides and insert all four rotations as endpoint incidences in each. The total parities required for positive, reversed and all other orders are respectively $1,0,0$ by the isotopy argument.

On each regular graph edge impose multiplicity one on its selected side and zero on the other. For a regular edge of unknown side the two multiplicities sum to one. Other graph edges have free multiplicities on the allowed sides. At every node, on each side, impose
$$
 \sum_{\text{incident edge ends}}\text{multiplicity}
   =\sum_{\text{full-square types}}\!
       (\text{number of rotations ending here})\,
       (\text{type parity}) \pmod2 .                         \tag{9}
$$

Here is why a collapsing sequence gives these equations even at singular graph vertices. Include closed triple components for (9). Choose disjoint small neighborhoods of the nodes and disjoint thin tubes around the remaining compact edge pieces in the lift. All actual triples lie in their union eventually by compactness. A zero-side limit at an ordinary corner may be included as an extra node with no full endpoints. Away from these neighborhoods count crossings of a transverse section of a tube modulo two. The parity is constant along the tube, since the only ends of the actual systems are shrinking marked squares and none can occur on these compact portions. If a single geometric tube was recorded twice its combined parity may be assigned to just one copy. The pruning argument prescribes exactly the asserted multiplicities where all marks are in open edges. Cutting the actual one-manifolds at the tube sections gives (9), since the total number of ends in the portion at each node is even. This argument uses no differentiability or transversality of the limiting graph at a node.

#### X. Reproducing the checks

Run the program with Python 3.10 or later. With no argument it uses the two-lobe example below. A file argument gives a JSON list of planar vertices, omitting the final repetition of the starting vertex. Equal vertex coordinates at separate visits must be repeated. Use integers, decimals or rational numbers in quotation marks. The program checks the edge assumptions. Existence of a simple resolution is a hypothesis of the mathematical implication.

| Walk | Vertex visits | Candidate types | Interval records | Inside span | Outside span | Joint system |
|---|---:|---:|---:|---|---|---|
| Two triangular lobes | 6 | 18 | 52 | Fails | Passes | Inconsistent |
| Integer fan with triangular lobes | 12 | 186 | 486 | Fails | Fails | Inconsistent |
| Two junctions | 9 | 36 | 85 | Fails | Passes | Inconsistent |

For the first example use $(0,0),(7,1),(2,5),(0,0),(-6,2),(-2,-7)$. For the second concatenate the four lists $O,(i+1)V_i,(i+2)U_{i+1}$, starting at $i=0$ with cyclic subscripts, where
$$
 V=((103,7),(3,107),(-97,7),(3,-93)),\qquad
 U=((100,-10),(12,100),(-100,14),(-16,-100)).
$$
For the third use $(0,0),(-5,3),(-4,-6),(0,0),(12,1),(19,-3),(20,6),(12,1),(5,9)$.

All three also exhibit a strict change of side on an open interval. For reporting the remaining checks the program allows both sides on any already contradictory interval and leaves its multiplicities free. These examples check implementation and indexing. They give no evidence that (8) or (9) must fail on the unresolved configurations. A consistent test result is inconclusive.


### X.6 Moving the two distant contacts together

There is a stronger angular obstruction. Both of the distant points can be required to be on the boundary. The nearer points, determined by the distant pair, have to move continuously through prescribed positions relative to the boundary.

#### X.6.1 Sweeping a leg incident to the missing point

For the exterior choice all four vertices stay out of the open filling. The sweep formula (1) about an **interior** point also holds for the legs $[x,y]$ and $[y,z]$, and for their corresponding short circumarcs. In particular, the free exterior point may be either of the two nearer points in (4).

To check this take the full exterior path system, now including circles, and write $P,X,Y,Z$ for its four projected tracks in the plane modulo two. Each pair of distinct tracks sums to a cycle, by permutation of the endpoint marks. About an interior point,
$$
 \operatorname{wind}(P+X)=\operatorname{wind}(P+Z)=1,
 \qquad \operatorname{wind}(P+Y)=0\pmod2.                       \tag{10}
$$
The first two equations follow from Section 2, using the two complementary descent counts. For the third, join the curve by an embedded isotopy to an ellipse sufficiently close to the unit circle. Carry the test point continuously in the open interior, ending at the center. Perturb the isotopy generically relative to the ends. The exterior triple systems trace a compact surface cut out by the triple equation and the exterior condition. This is the same transversality argument with an extra parameter as in Section 2. Its extra boundary consists of moving full squares. Map this surface twice to the unit circle by taking the directions from the moving test point to $p$ and to $y$. These directions are always defined. On the full-square boundary the two maps agree after shifting the marking by two. Their boundary contributions cancel modulo two, which proves invariance of the last quantity.

For the unit circle each $p$ gives just one nonzero transverse triple, $x=ip,z=-ip,y=-p$. The same uniqueness holds on a sufficiently close ellipse by compactness away from the zero solution and the implicit function theorem. The ellipse is centrally symmetric, so its exterior triple subset is invariant under negation. Deform $y$ to $-p$ by the short straight segment, avoiding the center. At a full square $y=-p$ already, since an inscribed parallelogram on the ellipse is centered. After the deformation the two tracks are identical as chains modulo two. This gives the last equation of (10). A noncircular ellipse gives a transverse full-square cut. For instance, the two opposite-pair equations force the center to vanish transversely, and the equality of the ellipse quadratic form on perpendicular directions has simple zeros.

Each discarded exterior circle separately contributes zero to the winding of any pair of tracks. The side $x-p$ winds as often as $p$ around an interior point. To see this, slide $x$ toward $p$ along the parameter circle and use the positive unit tangent at the limit, whose degree is one. The vector $y-p$ is a fixed complex multiple of this side. On the other hand $y-p$ turns as often as $y$ about the interior point, by pushing $p$ inward and contracting in the open filling while $y$ stays outside. The same argument applies to $z$. Thus (10) holds also for just the arcs. Adding the equations in (10) gives odd parity for $X+Y$ and $Y+Z$. The rectangle argument of Section 2 proves the asserted sweep.

#### X.6.2 A winding on a torus of two boundary contacts

Let $a$ be interior, $r=\operatorname{dist}(a,C)$ and $M<\sqrt2 r$. Use the slot names of (4) again, regardless of which point is free. On the parameter torus of the two boundary points $y,z$, take the locus
$$
 \Gamma_a=\left\{(y,z):
 \frac{z-a}{|z-a|}=e^{i\pi/4}\frac{y-a}{|y-a|}\right\}.
$$
For a generic smooth curve and generic interior $a$ this is a compact one-manifold. Indeed the differential in $a$ of the difference of the two arguments is nonzero at this angle, and regular values of projection from the incidence manifold suffice.

Write $R=|y-a|,\ T=|z-a|,\ v=e^{-i\pi/4}(y-a)/R$, and let $v_j$ be as in (4). The inverse of the radial equations is
$$
                  s=\sqrt2 R-T,\qquad t=\sqrt2 T-R.
$$
Let $\delta$ be signed distance to the boundary, positive outside and negative inside, and write $b_+=\max(b,0)$. On $\Gamma_a$ consider
$$
 F_a(y,z)=\big(\delta(a+s_+v_0),\ \delta(a+t_+v_3)\big).         \tag{11}
$$
Clipping at zero puts a nonpositive radius at the interior point $a$. In particular both entries can vanish only at a genuine inscribed square with $a$ on its circumcircle. This is impossible by the bound on $M$.

**Winding assertion.** The sum of the winding numbers of (11) about zero over the components of $\Gamma_a$ is odd, with either orientation allowed on each component.

Indeed a hit on the open positive vertical axis means that $x$ is on the boundary and $p$ strictly outside. Then $s,t>0$ and the four-ray formulas describe an actual square with the point $a$ on its short circumarc from $p$ to $x$. Conversely every such hit in the exterior sweep gives exactly one pair $(y,z)$ on this axis preimage. This is the leg $[y,z]$ of Section 6.1 after cyclic renaming so that its missing point is now $p$. Equation (10) gives odd parity, since $a$ lies outside all inscribed circumdisks.

For precision one may choose $a$ regular for the circumarc sweep as well as for $\Gamma_a$. Axis crossings are then transverse. In the incidence space with variables $a,y,z$, imposing the angle equation and the condition $x\in C$ with $p$ outside gives the same smooth parameter space as exterior triples and an open circumarc parameter. In one direction this is the circle construction, in the other it is (4) and its inverse. Equivalently before imposing any boundary conditions both descriptions are smooth coordinates on squares with a point in the open short arc. The three independent boundary tests and regularity of projection give the asserted transversality. Clipping introduces no issue at these hits.

One component therefore attains **every direction** of the two signed distances. In particular it contains an arc on which both entries are nonnegative, joining the two different positive axes. To see this lift the argument along a circuit of nonzero winding, reversing the circuit if necessary. Between a last visit to angle zero and a subsequent first visit to $\pi/2$ in the lift, the image stays in the first quadrant.

#### X.6.3 The version stable under collapse

The following necessary condition works directly on a polygon with $M<\sqrt2 r$, or on a limiting walk $G$ under collapse, using $r=\operatorname{dist}(a,G)$ in the latter case. Use $D$ or $D_G$ respectively as the open filling.

There is a compact connected set $K$ of **ordered parameter pairs** $(y,z)$ on the angle locus above such that

* $s=\sqrt2 R-T\ge r$ and $t=\sqrt2 T-R\ge r$ everywhere on $K$.
* Both $x=a+sv_0$ and $p=a+tv_3$ are outside the open filling on $K$.
* At some pair in $K$ the point $x$ belongs to the boundary trace. At some pair in the **same** $K$ the point $p$ belongs to that trace.

In particular both distant points lie on the trace with $R,T\ge(1+\sqrt2)r$. The set $K$ can be taken path connected for polygonal data. The allowed locus is semialgebraic in the two edge parameters, so its connected components are path connected. One uses the component containing $K$.

Take generic smooth approximations and generic interior test points tending to $a$. The first-quadrant arcs have a Hausdorff-convergent subsequence in the compact parameter torus. Membership and the two endpoint tests pass to this limit by winding away from the trace and uniform convergence. The near radii are at least the corresponding distances to the boundary, which tend to $r$. This gives the claim. It does not assume isolated limiting squares. If $a$ is on a limiting square's short circumarc then the two endpoint tests may hold at a single pair. This possibility must be retained. If no such square exists, (11) is nonvanishing on the limiting angle locus and the connected set must meet the two axes at distinct pairs.

A useful equivalent way to reject a candidate is to delete every far pair failing either radius inequality or sending either nearer point strictly inside. If on each remaining component one of the two boundary contacts is missing, collapse is impossible. For example, suppose two far directions are at separation $45^\circ$, both radii are at most $2.6r$, and the region contains the rays up to distance $1.2r$ in **both** corresponding near directions. Then
$$
 \min(s,t)\le (s+t)/2\le 2.6(\sqrt2-1)r < 1.2r.
$$
This excludes that pair, even if both remote radii pass the simpler lower bound. It suffices for this exclusion to hold on the candidate pairs only. Portions of the polygon in other directions need satisfy no diameter bound.


### X.7 One path over an interval of angles

A different strengthening uses the original triple with $p,x,z$ on the boundary and $y$ in the filling. It requires no transversality for the angular projection. Let $a,r$ be as above.

**Angular continuation.** Suppose a simple polygon has $M<\sqrt2 r$. There is a compact connected set of triples as above, with $y$ in the closed filling, on which the clockwise angle $\phi$ from $p-a$ to $x-a$ stays in $[90^\circ,135^\circ]$ and attains both ends. The same holds on the lifted graph of a collapsing walk. In fact under collapse any fixed closed subinterval of $(0,360^\circ)$ can be used in place of this interval.

First take a generic smooth curve. Choose one arc with odd straight-leg sweep about $a$ from Section 2. On it the map
$$
        t\longmapsto
       \frac{x(t)-a}{|x(t)-a|}\frac{|p(t)-a|}{p(t)-a}
$$
has an argument lift. At each end the signed principal argument has absolute value less than $90^\circ$. Indeed a side shorter than $\sqrt2 r$ cannot subtend a right or obtuse angle between two radii at least $r$. Close the angle path to 1 by the short angular paths at both ends. Its winding is odd. This winding is the difference of the increments of the arguments along the two contact tracks, corrected by the two endpoint legs, divided by $2\pi$. It agrees up to sign with the winding of the leg rectangle's boundary. Thus the lifted angle traverses at least one intervening copy of the requested band. Taking the part between a last crossing of one end and the next first crossing of the other keeps the angle within the band. Under collapse the principal endpoint arguments tend to zero, giving the larger choice of bands.

Pass to a Hausdorff limit of these subarcs as before. On a closed band away from zero the chord length has a positive lower bound. Consequently the whole subarc limit has positive side, lies in the specified lifted graph when working on $G$, and reaches both ends of the band. The statement also holds for the exterior side by the same argument.

#### X. What the two distant marks must do

Translate $a$ to zero and rotate coordinates so $p=R$ and $x=T e^{-i\phi}$ with $R,T\ge r$. The rotation may vary along the path. The other points are $z=p+i(x-p)$ and $y=x+i(x-p)$. Then
$$
 \begin{aligned}
 |z|^2 &=2R^2+T^2+2RT(\sin\phi-\cos\phi),\\
 |y|^2 &=R^2+2T^2+2RT(\sin\phi-\cos\phi).
 \end{aligned}                                               \tag{12}
$$
On $[90^\circ,135^\circ]$ both are at least $5r^2$. Therefore, throughout this band each of the two distant points stays in a **single connected component** of the part of the closed filling at radii at least $\sqrt5 r$. For $z$ the boundary trace alone may be used. Components are understood separately for the two marks.

At $135^\circ$ their bearings are $45^\circ$ apart by (4). At $90^\circ$ the two points are $(R+T,-R)$ and $(T,-R-T)$. Their angular separation $\beta$ is acute and
$$
                   \tan\beta=1-\frac{RT}{(R+T)^2}.            \tag{13}
$$
In particular $36^\circ<\beta<45^\circ$. When $\max(R,T)\le\sqrt5 r$ the upper bound improves to
$$
             \beta\le\arctan\!\left(1-
                 \frac{\sqrt5}{(1+\sqrt5)^2}\right)<39^\circ.    \tag{14}
$$
If instead $R\ge T$ and $R\ge\sqrt5 r$, the point $p$ is also in the distant part. Its separation from $z$ is between $\arctan(1/2)$ and $45^\circ$, and from $y$ it is between $\arctan(2)$ and $90^\circ$. For $T\ge R$ with $T\ge\sqrt5 r$ the same statement holds with $x$ and the two distances interchanged. Thus extreme ratios of radii require a third distant direction. The strict numerical inequalities here have margin. For instance the maximum tangent in (14) is below $0.787$ and $\tan(39^\circ)>0.80$.

#### X. An application with arbitrarily long extensions

Suppose the part of the closed filling at radii at least $\sqrt5 r$ is confined to disjoint angular intervals of half-width $2^\circ$ about the following bearings, allowing any selection of the intervals,
$$
                    0^\circ,\ 45^\circ,\ 120^\circ,\ 165^\circ,\
                    240^\circ,\ 285^\circ .
$$
Then $M\ge\sqrt2 r$ for a simple polygon, and collapse is impossible for a fixed limiting walk. There is no upper bound on the lengths of the extensions or the number of visits inside them.

Indeed at $90^\circ$ the two distant directions cannot belong to a single interval, since $\beta>36^\circ$. They must be in the same pair of intervals, since the least separation across pairs is $71^\circ$. Therefore $\beta\ge41^\circ$, impossible in (14). In the remaining case the third distant direction has separation between $\arctan(1/2)$ and $45^\circ$ from one of the pair. It too must be in this same pair of intervals. Its separation from the other is at least $\arctan(2)>63^\circ$, whereas the whole pair has span $49^\circ$. This contradiction finishes the proof. The argument also works with a guaranteed inner radius in place of $r$.

The continuous part of the test can be needed even with a few intervals. For example, allow the four directions $0^\circ,45^\circ,180^\circ,217^\circ$, each within $1^\circ$. The last two can supply the angular separation in (14), and the first two exactly the separation at $135^\circ$. However each remote point must stay in its interval. The only possible pair at $135^\circ$ is the first two. At $90^\circ$ their separation is at least $43^\circ$, and the third direction required to escape (14) does not exist. The other pair is too far away to supply it. This excludes all walks with those angular bounds, even though testing the two endpoint separations independently would leave both values available.


### X.8 Area calculation and scope of the additional ray checks

For an oriented piecewise linear path of triples in the lifted graph use $\lambda=(x\,dy-y\,dx)/2$ in real coordinates. Write $I(c)$ for the integral on a track $c$. For a node $e$ let $L(e)$ be the sum of the integrals of $\lambda$ on the two forward subwalks from $p$ to $x$ and from $p$ to $z$, taking their actual limiting lengths in the lift. For a path from a vanishing node $e$ to another $f$,
$$
                    I(y)-I(p)=L(f)-L(e).
$$
Indeed $\lambda(p)+\lambda(y)=\lambda(x)+\lambda(z)$ on square space. The equality follows by writing each opposite pair as the center plus and minus a vector and rotating that vector by a quarter turn. The difference $I(x)-I(p)$ is the change in the first forward integral by taking a primitive on the universal cover of the parameter circle. The same holds for $z$. Adding gives the formula. Even on the exterior system a signed area identity does not prescribe the direction of every loop of $y$.

The additional check in the program run with the option `--self-test` enumerates the local exterior triple directions in the four-passage models of NP5 IX. The angular pairs of outward bearings in degrees are $(354,4),(83,95),(172,186),(261,277)$. The integer directions are those in Section 5. In each gap a $U$ ray is incoming and a $V$ ray outgoing. In the positive list the three slots $p,x,z$ use passages $i,i+1,i-1$, and the completion is in gap $i+2$. In the reverse list all use passage $i$ and the completion is in gap $i$. The signs are the signs of the two-variable neighbor determinant times $-1$ for every incoming slot.

The angular model has 12 strict positive-order exterior directions and 8 reverse ones. The integer model has 10 and 8 respectively, with 4 additional positive-order completions lying on a wall. The check fixes $p$ on a ray, solves the linear system of Section 5 and tests positive ray parameters and the two determinants for gap membership. For the angular data alternating Taylor bounds enclose the tangents of the offsets from the coordinate axes. The determinant tests after clearing the shared denominator are affine separately in independent copies of each ray. The program also verifies distinctness of the strict image rays within each gap. The wall cases have not been assigned to a side by this enumeration.

These are local calculations. A proof still needs to exclude simultaneous global continuations with the required windings and signed areas. In particular self-intersections of the missing point's path can cause cancellation, and an entire family of limiting squares can collapse two different contact tests to the same limiting pair. The unrestricted assertion is unresolved here.

[Proof directory](#directory-of-proofs) · [Reading routes](#reading-routes) · [Calculations](#computational-certificates)

---

## XI. Simultaneous intersections in two annuli

> This chapter uses the angular fan. Read §5.1 to distinguish a genuine exterior path from one obtained by concatenation. The two patterns classify net travel. They leave open the realization problem on the actual curve. The unshared-ray hypothesis is used only for the additional independence and sign-change assertions in §9.

### XI.1 Result

Suppose a polygonal walk consists of four positively oriented Jordan lobes whose closed disks meet only at $O$. The walk comes in at passage $i$ on $U_i$ and goes out on $V_i$, with both rays specified outward from $O$.

| Passage | $U_i$ | $V_i$ |
|---|---:|---:|
| 0 | $354^\circ$ | $4^\circ$ |
| 1 | $83^\circ$ | $95^\circ$ |
| 2 | $172^\circ$ | $186^\circ$ |
| 3 | $261^\circ$ | $277^\circ$ |

Indices are modulo four. Lobe $i$ goes from passage $i$ to passage $i+1$. Write $D_i$ for its open disk and $A_i$ for its area. The polygonal walk $G$ has no overlaps, nonzero edges and genuine corners. As in NP5, distinct edges are neither parallel nor perpendicular. Resolutions are simple polygons approaching these ordered vertex occurrences. A square is counted if all four vertices belong to the curve. Collapse means that the largest side of any such square tends to zero on some sequence of resolutions.

This chapter proves the following **necessary conditions** for collapse. They impose no bound on the number of positive squares through $O$ (anchors), no general-position condition on their remote marks, and no sector restriction on the remote lobes.

1. Of $6!=720$ pairings of the twelve positive-order exterior ends, sixteen pass the two projection tests in isolation. **Only twelve survive** when the interior paths are included as in Section 5.1. In all of them the ends $0U1V3U$ and $0V1V3U$ must be paired to each other, before any joining operations. The notation lists the rays of $p,x,z$, in that order.
2. A fixed sequence of 56 local joins in both projections reduces the full system of 120 ends to eight. There are only **two possible reduced patterns**. Orient the resulting paths of triples in the forward direction of the table, irrespective of their original signs.

| Reduced pattern | Exterior paths between passage indices | Interior paths between passage indices |
|---|---|---|
| Even exterior | $0\to1,\ 2\to3$ | $1\to2,\ 3\to0$ |
| Odd exterior | $1\to2,\ 3\to0$ | $0\to1,\ 2\to3$ |

3. **No extra turns are possible.** On the reduced path starting at $i$, the three contacts $p,x,z$ make one net traversal of lobes $i,i+1,i-1$, respectively. This concerns algebraic travel. They may backtrack and visit other lobes. In fact the ten **original exterior paths** consist of two paths with this travel, as in one row of the table, and eight returns with zero net travel in each parameter.
4. The signed area of the track of the missing point on that path is $A_{i+1}+A_{i-1}-A_i$. On an exterior path it winds once around lobe $i+2$ and zero times around the other lobes. Consequently its signed area *outside* the lobes must equal $A_{i+1}+A_{i-1}-A_i-A_{i+2}$.

5. Including all closed paths gives the **same signed slice counts in either pattern**. For example, on an odd lobe the exterior right-angle count is $-1$ and the two interior neighbor counts are both $-1$. At every ordinary convex corner of an odd lobe both neighbor roles must consequently admit nonshrinking triangles with completion in the closed filling. In particular, **if the whole trace fits in a cone of aperture less than $90^\circ$ based at one corner of an odd lobe, collapse is impossible**.

The joins can concatenate several original components. The stronger exterior assertion follows by a separate calculation that makes joins only on the interior side. Sections 2–5 prove the projection results. Section 6 addresses the area conclusions. Sections 7–8 give geometric exclusions and include the circles set aside during the joins. Section 9 returns to the original exterior paths and obtains a separate cancellation test. The unrestricted angular case remains open.

### XI.2 Why two projections retain information

Let $C$ be a nearby simple closed curve with positively oriented parameter circle $S=\mathbb R/4\mathbb Z$. Write $J$ for counterclockwise rotation through $90^\circ$. Use
$$
        z=p+J(x-p),\qquad y=x+z-p,\qquad p,x,z\in C .
$$
The geometric square is ordered $p,x,y,z$. We only use $p\ne x$. A triple is exterior or interior according to the position of $y$ relative to $C$. Its parameter order is positive if the forward order is $p,x,z$, negative otherwise.

Take two separate copies of the ordered pair space
$$
             B=(S\times S)\setminus\Delta.
$$
Each is an open annulus. On the first draw **both** adjacent projections of every path, and on the second draw **both** opposite projections.

| Drawing | First copy of a path | Second copy of that same path |
|---|---|---|
| Adjacent | $(p,x)$ | $(z,p)$ |
| Opposite | $(x,z)$ | $(z,x)$ |

The symbols in a pair refer to boundary parameters. For example $(z,p)$ is an adjacent directed leg in the positive square order. Within a drawing, two distinct projected points of a fixed projection type cannot coincide, since the pair determines the triangle. A coincidence of the first and second types gives all four contacts on $C$. To see this for the opposite drawing, swapping the ordered diagonal exchanges its two possible completions. For the adjacent drawing the two types require the two different remaining contacts. Thus on portions free of full squares the projected paths are embedded and disjoint, in both drawings simultaneously.

Ordinary homology of a closed curve in $B$ only gives equal winding numbers in its two coordinates. The extra information used here is the circular order of the ends of **open** paths at each deleted neighborhood, together with the fact that all four copies have the same underlying pairing.

#### XI. Preparing the cuts

Choose a small length $\delta$ compared with the nearest nonincident edges, the lengths of the incident segments and the separations of disjoint pieces of the limiting polygon. We take successive sufficiently small choices with $\delta\to0$, then resolutions so close that all full squares have side $o(\delta)$ and the vertex errors are $o(\delta)$. Smooth generically, preserving these inequalities. The exclusion above any fixed positive length is open by compactness. The smoothings can be arbitrarily accurate in the fixed parameter order and $C^1$-close on compact open edge pieces. Near the interior of each straight piece in the collar we can keep the piece straight.

For a generic smooth curve the nonzero triples form a compact one-manifold. Near a single regular parameter both chords lie close to a common line, excluding a right angle. Away from collisions the three evaluations vary independently, giving transversality. All subsequent uses of the system are away from full squares except in the discarded small region. Equivalently the generic perturbation can be carried out off the collar, where the homogeneous solutions in Section 3 are already regular and transverse to the cuts. At a fixed ordinary corner the smoothing may be chosen a convex or concave graph with slope bounded in some local coordinates. The entire small region at each ordinary corner contains no inscribed square. Indeed distinct projections of the vertices of a square have opposite extreme vertices, whereas four points in convex position on such a graph have adjacent extremes. The same exclusion is open under a sufficiently small smooth perturbation of that fixed rounding, by the small regular arc bound. At open edges use the common double cone about the tangent. Thus shrinking full squares can be confined to the neighborhood of $O$.

Remove just the near-$O$ ends by a cut at side length $\delta$ on the local straight pieces. Keep the portions away from this region, including passages through ordinary rounded corners, and omit closed components if desired. These portions pair the ends, preserving side and parameter order. At the two ends of a paired path the signs of outward travel for the oriented triple equation are opposite. We only need regularity and the absence of full squares on the retained portions.

Here are details about realizing these cuts in the two parameter annuli. Set the visits at $0,1,2,3$. Use signed parameter offsets from each visit, negative on the incoming ray and positive on the outgoing ray. Choose the parameter speeds on these short pieces as in Section 3. In each drawing take a small disk around each ordered pair of distinct visits, and a half-disk on the appropriate boundary of the compactified annulus at a repeated visit. Forward separations zero and four are different boundary circles. The drawing of any local end is asymptotically a straight radial segment with nonzero velocity in each of its two coordinates. The cut positions can be slid along the local segments to common disk boundaries independently in the drawings.

In fact on the common-tip rays every nonzero solution has all three radii comparable to its side by the finite strict calculation below. With two marks near $O$ the third must also be near $O$. On a fixed collar about the cut, rescaling and compactness therefore force the listed supports, away from the smoothed tips. On those supports the affine solves converge with their derivatives to the radial solutions. No additional segment can enter the small pair disks on the retained side of the cuts. For example one can first use side cuts at $\delta$, then extend their ends back to pair circles of radius $c\delta$ with a fixed sufficiently small $c>0$. The extension stays above a fixed positive multiple of $\delta$, and may use different multiples in different copies. This preserves both the pairing and its lifted winding. This construction uses no correspondence between remote anchors or any separation of their different projections.

### XI.3 The finite radial data

Let $P,X,Z$ be the chosen outward vectors for the three contacts, in the order $p,x,z$. Scale each vector to have the magnitude of its cardinal coordinate equal to one, or use a common multiple. Set $p=P$, $x=tX$, $z=rZ$. With $[a,b]=\det(a,b)$ put
$$
 H=P-JP,\quad D=[-JX,Z],\quad M=[H,Z],\quad N=[-JX,H].
$$
Then
$$
       t=M/D,\qquad r=N/D,\qquad D y=MX+NZ-DP .
$$
Keep $t,r>0$. Exclude the three equal rays, which give the trivial solution. There is no positive solution with one contact at $O$. If $p=O$, this follows by nonperpendicularity. For $x=O$ or $z=O$ it would require two directions at $45^\circ$ separation, absent here. The exterior sectors are the four gaps from $U_i$ to $V_i$. All retained side tests are strict. A passage sign is $-1$ for $U$, $+1$ for $V$. The oriented outward sign is $\operatorname{sign}D$ times the three passage signs. Indeed the determinant in the two neighbor variables contributes the last two passage signs, and increasing the radius contributes the first.

The three signed parameter offsets are proportional to $(\pm1,\pm t,\pm r)$ with the passage signs. They determine the order at a repeated visit and the order of projected rays at the pair disks. The exact calculation gives

| Parameter order | Exterior | Interior |
|---|---:|---:|
| Positive | 12 | 76 |
| Negative | 8 | 24 |

The exterior positive list in the enumeration order is

| Index | Rays | Sign | Index | Rays | Sign |
|---:|---|:---:|---:|---|:---:|
| 0 | $0U1V3U$ | $-$ | 6 | $1V2V0U$ | $+$ |
| 1 | $0V1U3V$ | $+$ | 7 | $1V2V0V$ | $-$ |
| 2 | $0V1V3U$ | $+$ | 8 | $2V3V1U$ | $+$ |
| 3 | $1U2U0U$ | $+$ | 9 | $3U0U2U$ | $+$ |
| 4 | $1U2U0V$ | $-$ | 10 | $3U0V2U$ | $-$ |
| 5 | $1U2V0U$ | $-$ | 11 | $3V0V2V$ | $-$ |

[Calculation 8](#calculation-8-the-simultaneous-projections) uses rational endpoints for the small tangent offsets from cardinal directions. Alternating sine and cosine series, with $3.141592653589793<\pi<3.141592653589794$, give the enclosures. $D,M,N,Dy$ are separately affine in each of $P,X,Z$. Tests with gap rays and comparisons of projected directions by determinants are also separately affine when independent copies of repeated input vectors are used. The code tests the vertices of these boxes, with a common positive denominator for each triple's offsets. No angle sorting by floating point numbers is needed.


### XI.4 The simultaneous intersection test

For one drawing, contract the deleted disks at distinct visit pairs to vertices, keeping the counterclockwise order of the incident ends. If the resulting graph has $v$ vertices, $e$ edges and $c$ connected components, compute $f$ as follows. Number the directed half-edges. Let $\rho$ be the permutation sending each half-edge to the next one counterclockwise at its vertex. Let $\tau$ exchange the ends of an edge. Then $f$ is the number of cycles of $\rho\tau$. Define
$$
                g=\frac{2c-v+e-f}{2}.
$$
This is the sum of the genera of the surfaces obtained by thickening the graphs with those cyclic orders and capping the resulting boundary curves. To see the formula, each disk at a vertex contributes one to Euler characteristic, each band joining two half-edges subtracts one, and the boundary walks follow the cycles of $\rho\tau$. Capping adds $f$ disks.

A graph drawn without crossings in an annulus lies on a sphere after capping the annulus. Thus $g=0$ is necessary. This is an intersection obstruction. A positive genus would require closed curves with nonzero intersection on the thickened graph, which cannot occur on a sphere. We use the **pair** of genera for the adjacent and opposite drawings computed from the **same** matching. We only evaluate this formula for systems with distinct visit pairs at the vertices.

#### XI. Before making any joins

Keep just the twelve exterior positive ends. Each of the six positive signs must be paired to a negative sign. A pair $(a,b)$ in the list induces two edges $(2a,2b)$ and $(2a+1,2b+1)$ in each drawing. The numbering uses the first and second columns of Section 2. Here are the orders, written up to cyclic shift. They allow this calculation to be checked without the other 108 ends.

| Adjacent vertex | Order | Opposite vertex | Order |
|---|---|---|---|
| $(0,1)$ | $11,7,9,2,15,4,0,13$ | $(1,3)$ | $0,4,17,2$ |
| $(1,2)$ | $8,6,14,12,10,17$ | $(2,0)$ | $19,6,10,12,14,23,8,21$ |
| $(2,3)$ | $21,19,23,16$ | $(3,1)$ | $3,16,5,1$ |
| $(3,0)$ | $1,18,22,3,20,5$ | $(0,2)$ | $7,18,20,9,22,15,13,11$ |

| Adjacent genus | Opposite genus | Pairings |
|---|---|---:|
| Positive | Positive | 561 |
| Positive | Zero | 130 |
| Zero | Positive | 13 |
| Zero | Zero | 16 |

All sixteen contain the pair $(0,2)$. No other pair is common to them. These are necessary tests on the original matching. In particular the first assertion does not rely on any choice of local joins.

#### XI. Joining ends in all four copies

Now use the full drawings, starting again with all 120 ends. Choose two ends having the same three visit indices, the same order of the three parameters near the visits, the same side, and opposite outward signs. Require that their **corresponding** ends be neighbors in each copy in each drawing. At a half-disk use the linear order, without joining across the gap in that order.

Join the two by a short arc in the deleted disk in each copy. Successive joins are nested without crossings by taking each new join closer to the center. At a half-disk the join stays in the open annulus. The order requirement ensures that the four joins implement the same splice of the paths. If the two ends already belong to one path, the splice gives a closed component that may be omitted. Otherwise it concatenates two paths. The short joins can be chosen independently in the four projected drawings. No assertion that they are projections of one exact geometric triangle is needed. All four have the same change of lifted visits, namely zero. For tracking the actual three parameters separately one can join them in their common small ordered parameter neighborhood.

A deterministic reduction scans the remaining ends in the lexicographic order on the three ray indices, $0U,0V,1U,1V,\ldots,3V$. It uses the first eligible pair, breaking ties by the second index, and repeats. The verifier makes 56 joins and leaves the following list, renumbered for this calculation.

| Index | Rays | Side | Sign |
|---:|---|---|:---:|
| 0 | $0V1U3V$ | Exterior | $+$ |
| 1 | $1V2V0V$ | Exterior | $-$ |
| 2 | $2V3V1U$ | Exterior | $+$ |
| 3 | $3V0V2V$ | Exterior | $-$ |
| 4 | $0V1V3V$ | Interior | $-$ |
| 5 | $1U2V0V$ | Interior | $+$ |
| 6 | $2V3V1V$ | Interior | $-$ |
| 7 | $3V0V2U$ | Interior | $+$ |

In each block of four, index $i$ modulo four has visit triple $(i,i+1,i-1)$. The two possible matchings of each block pair consecutive indices. Direct each pair forward, independently of the signs. Let $a=0$ or $1$ be the parity of the initial indices for the exterior block, and $b$ the corresponding parity for the interior block.

The reduced rotations are

| Adjacent vertex | Order | Opposite vertex | Order |
|---|---|---|---|
| $(0,1)$ | $8,3,0,11$ | $(1,3)$ | $13,8,5,0$ |
| $(1,2)$ | $13,2,5,10$ | $(2,0)$ | $2,7,10,15$ |
| $(2,3)$ | $12,7,4,15$ | $(3,1)$ | $9,12,1,4$ |
| $(3,0)$ | $9,6,1,14$ | $(0,2)$ | $11,6,3,14$ |

For $a=b$ the adjacent graph is connected with four vertices, eight edges and four boundary walks. Its genus is one. For $a\ne b$ both drawings are connected, each with four vertices, eight edges and six boundary walks. Both genera are zero. This proves the two alternatives of Section 1.

### XI.5 An integer obstruction from the faces

For a remaining path starting at $i$ orient it toward $i+1$. Lift its first contact parameter to the real line. In the limit the increment has the form $d=1+4n$ with $n$ integral. At the initial and final ends the other two contacts are respectively one and three visit intervals ahead of $p$. These offsets can be followed continuously in $(0,4)$, since the order is positive and the contacts cannot collide. The splices preserve that order. Therefore the other two contacts have **the same** increment $d$. In the drawings one can join the ends radially to the centers of the disks. The changes at these small joins only correct the small endpoint offsets. For the resulting graph edges the increments between the integer visits are exact. Both copies of the same edge have increment $d$ in their first parameter.

Write $d_1,d_2$ for the two exterior increments, $d_3,d_4$ for the interior ones, ordered by increasing starting index in each pair. A boundary curve of a thin neighborhood of the graph has winding equal to the sum of the signed increments of its edge traversals divided by four. Small pieces at the vertices introduce no winding.

For $a\ne b$ the rotations above give four times the adjacent boundary windings as follows, up to a simultaneous sign.
$$
 2(d_1+d_2),\quad -2(d_3+d_4),\quad
 d_3-d_1,\quad d_4-d_1,\quad d_3-d_2,\quad d_4-d_2.
$$
Every such curve is simple in an annulus, hence has winding $0$ or $\pm1$. At most two can have nonzero winding. Indeed a connected thin neighborhood in the capped sphere has one complementary disk per boundary curve, and each essential boundary separates the two capped ends of the annulus. Only the disks containing those ends can contribute.

Since every $d_j$ is $1$ modulo four, the first two displayed quantities are $4$ modulo eight. Both are nonzero, so the other four vanish. All increments are equal and have absolute value one. The congruence gives
$$
                              d_1=d_2=d_3=d_4=1 .
$$
In the opposite drawing the six sums are the two signs of each of $d_1-d_2,d_3-d_4,d_1+d_2+d_3+d_4$. These agree with the same conclusion.

This step explains the gain over taking the determinant of two whole-curve windings. The annulus permits only one homology direction, yet its **different complementary disks** cannot all contain a capped end. This restricts individual open paths and recovers the integer lifts.

#### XI.5.1 Keeping every exterior path intact

There is a stronger version. Of the **ten original exterior arcs** after the side cuts, eight return to the same visit triple with zero net parameter travel. The other two are positive-order arcs and individually make the one-lobe advances in one of the rows of Section 1. No exterior splicing is needed for this statement.

First handle the eight negative-order exterior ends. On each passage the ends are $UUV$ and $VUV$ in slot order, with $x,p,z$ in increasing local parameter order. Both adjacent projections arrive at the same boundary circle of the compactified annulus. Write $A,B$ for the two ends in the order just given and use subscripts 1 and 2 for the two adjacent projections. The linear order at each half-disk is
$$
                        A_1,B_1,A_2,B_2.
$$
This is checked by the same exact determinants. Pairing an end at one passage with an end at another would force the two copies to have alternating endpoints along this boundary. Cap the other boundary to get a disk. Such arcs must cross. Thus these are four compulsory same-passage returns.

Each has zero net travel. Indeed close the two copies by the disjoint short intervals of the boundary between $A_1,B_1$ and $A_2,B_2$. In the disk just used, the two subdisks cut off on these short intervals have disjoint interiors, so at most one can contain the other cap. The winding in the annulus is zero for at least one copy. The two copies have equal winding, since the lifted end separations of $x,z$ from $p$ are respectively four and zero at both ends in the limit. This proves the assertion for both.

For the rest, run the deterministic joins of Section 4 with the additional restriction that **only interior ends may be joined**. The code makes 46 joins. Set aside the four negative-order exterior returns. We now have the twelve original positive-order exterior ends of Section 3 and eight interior ends in the following order.

| Index | Interior rays | Sign | Index | Interior rays | Sign |
|---:|---|:---:|---:|---|:---:|
| 12 | $0U1U3U$ | $+$ | 16 | $2U3U1U$ | $+$ |
| 13 | $0V1U3U$ | $-$ | 17 | $2U3V1U$ | $-$ |
| 14 | $0V1V3V$ | $-$ | 18 | $2V3V1V$ | $-$ |
| 15 | $1U2V0V$ | $+$ | 19 | $3V0V2U$ | $+$ |

All twenty ends have visit triples $(h,h+1,h-1)$. Try the sixteen exterior pairings with the $4!$ signed interior pairings. Exactly twenty joint choices have both genera zero, representing twelve distinct exterior pairings. The adjacent drawing is connected in all twenty, with four vertices, twenty edges and eighteen faces.

Here is the integer test used by the verifier. Direct each matched edge from the smaller numbered end to the larger one. Form the $18$ by $10$ matrix $H$ whose rows record the signed edge occurrences on a face, summing both copies into one column. Let $d$ be the ten lifted increments. For a pair from passage $h$ to passage $k$ its increment is $k-h$ modulo four. The face condition proved above is
$$
                   Hd\in\{0\}\cup\{4(e_r-e_s):r\ne s\},
$$
where $e_r$ is the unit coordinate of face $r$. In each case the verifier finds an integer matrix $R$ and a positive integer $l$ with $RH=lI$. Thus each displayed right side $b$ gives at most the candidate $Rb/l$. The program tests the congruences and the original equation exactly.

Every one of the twenty matchings has just one increment vector passing this test. Its entries have absolute value at most one. Four exterior and two interior entries vanish. Reorient the other four to increment $+1$. The two rows of Section 1 occur ten times each, with the same starting signs as in the eight-end calculation. This proves the stronger assertion. These are upper bounds on the geometric possibilities. The computation does not assert the existence of a polygon realizing either row.


### XI.6 The exterior track and signed area

#### XI.6.1 The fourth winding

For each reduced exterior path starting at $i$, the winding of the missing point $y$ about a test point of $D_j$ is one if $j=i+2$ and zero otherwise. The endpoints of the limiting path coincide at $O$. In the approximations close the track near $O$ for this winding calculation. This closing piece is allowed to cross the curve. We justify the statement first on individual exterior positive arcs before splicing.

Fix a test point $b$ in a lobe interior. At either cut end let $h$ be the index of the first passage. The three marks are on the arms of passages $h,h+1,h-1$. The missing point lies strictly in gap $h+2$, by the ray calculation. Choose a boundary point $q$ on the arm $U_{h+2}$ at comparable radius. Join $y$ to $q$ inside the closed exterior in the collar. For example follow a short circular interval toward the incoming wall at the radius of $y$. The curve encountered in positive order has marks $p,x,q,z$. During the joining piece keep $p,x$ fixed.

The direction ratio $(q-p)/(x-p)$ for three cyclically ordered distinct boundary points has a canonical real argument. Start the last point at $x$ with argument zero and slide it forward to $q$ on the arc missing $p$. This defines a continuous lift over the ordered triples. At our two ends, extend the lift back along the short join from $q$ to $y$. It takes value exactly $\pi/4$ there, with no full-turn ambiguity. Here are details particular to the angular fan.

The track from $x$ to $q$ goes through the long part of lobe $h+1$. Replace this long excursion by a short circular arc between the two bounding rays of that lobe, for the purpose of measuring argument around $p$. Indeed the disk between the long excursion and the short arc misses $p$. One may cut on a fixed small circle outside the end marks. The limiting truncated disk stays away from $O$ and the replacement preserves winding for all sufficiently close resolutions. Any remaining short passage near $h+1$ stays in the small junction neighborhood. The replacement and the joins to $y$ now lie in the union of that neighborhood and the angular range from $U_{h+1}$ through gap $h+2$. All vectors from $p$ to these points lie in an open half-plane. For example rotate by $-90h^\circ$ and take scalar product with a unit vector at angle $-30^\circ$. The direction of $p$ has positive scalar product, bounded away from zero, whereas the other directions range from at least $81^\circ$ to at most $187^\circ$ and have negative scalar product. The part at scale $o(\delta)$ is harmless after subtracting $p$. This proves the lift assertion since $(y-p)/(x-p)=1+i$ on exact triples.

For the argument comparison, close the arc in a different way. At the final end move $y$ to $q$, return to the initial ordered triple $(p,x,q)$ along any path of cyclically ordered distinct boundary marks, and undo the initial short join. Such a return exists by interpolating lifted parameters in order. Along this auxiliary loop the directions $y-p$ and $x-p$ have the same winding, by the lift just computed. The first winds as often as $y$ about $b$, by pushing $p$ into the disk and contracting it to $b$ with $y$ in the closed exterior. The second winds as often as $p$ about $b$, by sliding $x$ forward from a point very near $p$ and using the tangent of the positively oriented smooth curve, whose degree is one. Hence $y$ and $p$ have equal winding on the auxiliary loop.

Subtract the return path. More explicitly, the difference between the argument increments of $q-b$ and $p-b$ along the return is the change of the argument increment along the forward boundary interval from $p$ to $q$. At a cut end of initial index $h$ this forward interval tends to the two successive lobes $h,h+1$. The short joins contribute vanishing increments. Thus for an original exterior positive arc from $h$ to $k$, writing $e_h$ for the unit vector of winding about lobe $h$, one has
$$
     \operatorname{wind}(y)-\operatorname{wind}(p)
                 =(e_k+e_{k+1})-(e_h+e_{h+1}).
$$
Windings here use closure near $O$. The statement holds simultaneously for any fixed finite choice of interior test points once the approximations are sufficiently close. All exterior positive splices retain the same passage triple, so the right sides telescope. For the reduced path $i\to i+1$ the first contact winds by $e_i$ by Section 5. This yields $\operatorname{wind}(y)=e_{i+2}$.

#### XI.6.2 Exact limiting paths

The winding and area statements can be made on finite polygonal paths of exact limiting triples. We give the limiting argument to avoid assuming convergence of line integrals under uniform or Hausdorff convergence alone.

Use the parameter lift $(s,h,k)$ consisting of the first contact parameter in $S$ and the two forward separations in $[0,4]$, keeping separate copies for $h\le k$ and $k\le h$. Use one graph for each choice of side. Retain positive triples on $G$ with $y$ in the closed filling for the interior choice, or outside all open lobes for the exterior choice. Take closures and add the possible zero triples over vertex visits. For the vanishing triples the different limits of zero and four remain distinct. This is a finite polyhedral graph. On any three edges $p=P+s'U,\ x=X+tV,\ z=Z+rW$, the equation
$$
              -JV\,t+W\,r=p-Jp+JX-Z
$$
has an invertible two-variable solve. Clip the resulting affine solution to the three segments, subdivide for changes of order and for the side of the affine completion, and include isolated points. A zero triple over a common open edge is unnecessary. A small triangle there is excluded by the narrow tangent cone estimate.

All actual retained paths together with the short parameter joins approach these graphs in the sense of containment in every fixed neighborhood. Otherwise a convergent sequence of offending triples contradicts the limiting equation, the side by winding off the trace, or the zero-triple description. The short joins approach a single allowed node. Endpoints may be connected to their limiting nodes inside the neighborhood.

For any sufficiently small tolerance there is a neighborhood retraction moving points less than that tolerance. For example triangulate with the graph as a subcomplex, take a fine barycentric subdivision and on its open star normalize the barycentric weights on the graph vertices. The subdivision makes the graph a full subcomplex, so this is a retraction. Retract one sufficiently close approximating path with its endpoints fixed at the nodes, then replace it by a finite edge path in the same relative homotopy class in the graph. Small retraction errors preserve the integer parameter lifts. They also preserve the exterior $y$ windings about one chosen point per lobe, by positive distance from the closed exterior. The graph homotopy preserves them as well. Winding is constant on each open lobe for the resulting exterior track. This argument gives exact paths with the required data, without asserting that the retracted drawings remain embedded. Embeddedness was used before retraction.

#### XI.6.3 Computing the area

For the radial primitive $\lambda=(u\,dv-v\,du)/2$ in plane coordinates write $I(q)=\int_q\lambda$. The square identity
$$
                  \lambda(p)+\lambda(y)=\lambda(x)+\lambda(z)
$$
holds along every moving square, by using the center and the two perpendicular half-diagonals. By Section 5, the three contact tracks have integrals $A_i,A_{i+1},A_{i-1}$. This proves
$$
                     I(y)=A_{i+1}+A_{i-1}-A_i .
$$
For an exterior path the winding calculation removes exactly $A_{i+2}$ from this amount when integrating the winding only over the exterior of the lobes. With $E=A_0+A_2$ and $B=A_1+A_3$ the two exterior paths must therefore each have exterior signed area
$$
 \begin{cases}
 B-E &\text{for even exterior starts},\\
 E-B &\text{for odd exterior starts}.
 \end{cases}
$$
For example, if the areas are $(5,3,2,1)$ the required exterior signed areas are both $-3$ in the even case, both $+3$ in the odd case. The first alternative requires negative winding somewhere outside although each path winds positively around a lobe. It would be invalid to remove that alternative on the ground that each projected triangle path is embedded. The planar map to the missing point need not be one-to-one.


### XI.7 Tests that use the actual shape

#### XI.7.1 Every edge has three prescribed roles

For a regular point $b$ in an open edge of lobe $j$, ask for the following three types of limiting triples.

* The right-angle contact $p$ equals $b$. Its completion must have the side assigned to $j$.
* The contact $x$ equals $b$. Its completion must have the side assigned to $j-1$.
* The contact $z$ equals $b$. Its completion must have the side assigned to $j+1$.

Here the side assigned to index $i$ is the side of the reduced path starting at $i$. Use the closed side conditions of Section 6.2. The second and third sides are equal and opposite to the first. One common parity assignment must work at **every** open edge point. Indeed the corresponding parameter track goes from one end of the lobe to the next in the lift, so the intermediate value theorem gives the specified contact. At an open edge it cannot be a zero triple.

Each test is a finite union of intervals on an edge. The solve of Section 6.2, splitting the affine completion at the trace and projecting the allowed intervals to the indicated contact, gives those intervals. One may also require the triples to be on the component connecting the appropriate two nodes. This only strengthens the test.

#### XI.7.2 An unconditional geometric exclusion

Suppose a nonjunction corner $b$ of lobe $j$ has the following properties.

* The whole limiting trace lies in some closed cone based at $b$ with aperture strictly less than $90^\circ$.
* Its own interior angle $\alpha$ is strictly between $45^\circ$ and $90^\circ$.

Then $j$ must be an **interior** starting index under collapse. To prove this, let $p$ approach $b$ on the outgoing ray. Any triple there has to shrink. A positive limiting triangle with right angle at $b$ would put two nonzero perpendicular directions in the cone. Thus near $b$ all three contacts are on its two straight arms.

Put the outgoing arm on the positive real axis and the other at angle $\alpha$, scaling to $p=(1,0)$. Since both other contacts have nonnegative second coordinate, $x=(a,c)$ satisfies $a\ge1$, $c\ge0$ and $z=(1-c,a-1)$. If $x$ is on the outgoing arm, the nontrivial solution has $z=(1,\tan\alpha)$ and $x=(1+\tan\alpha,0)$. The completion $(1+\tan\alpha,\tan\alpha)$ is strictly inside the wedge. If $x$ is on the other arm then $c=a\tan\alpha>1$, so $z$ has negative first coordinate, impossible. This proves the assertion.

There is also a narrow-cone test. If the entire trace fits in a cone at $b$ of aperture strictly below $45^\circ$, every triangle with **any** one of its contacts approaching $b$ shrinks, since its least angle is $45^\circ$. Now $0<\alpha<45^\circ$. In a local interior-completion triangle $x$ must be on the outgoing arm. Indeed for $p$ on the outgoing arm the only possible extra case is $x$ on the upper arm. Then $x=(a,a\tan\alpha)$ with $a\ge1$. The completion has coordinates $(a-a\tan\alpha,a\tan\alpha+a-1)$, strictly above the upper arm. If $p$ is on the upper arm, reflect the same analysis across the bisector and interchange $x,z$. In the interior case the contact $z$ of the original outgoing calculation was on the upper arm, so again $x$ must be outgoing. No mark at the vertex is possible in these local positive triangles, since the arms are separated by less than $45^\circ$. Taking $x$ on the incoming arm near $b$ excludes an interior starting index at $j-1$. Hence $j$ must again be an interior starting index.

In particular, if an even and an odd lobe each have a corner of either of these two types, collapse is impossible, without any upper bound on the number of anchors. The two corners can be of different types. The calculation below gives a stronger result using the signs of all paths.


### XI.8 Signed counts including all circles

#### XI.8.1 The degrees of the extra circles

The signs of discarded circles have a further consequence. In the even-exterior pattern there must be at least one essential closed projected path of each side after the splices. In particular every open edge point must occur in **each of the three roles on both sides** in the limiting system. In the odd-exterior pattern the signed total of the extra circle degrees is zero on each side.

To prove this, use the same orientation of the triple equation as in Section 3. Fix a generic parameter $b$ on an unchanged open part of one lobe. For one side, write $h_p$ and $h_x$ for the signed number of passages through this cut in the indicated slots. On the entire smooth curve, including all circle components,
$$
                          h_p+h_x=-1
$$
for each side. Here the signs are the degrees of the corresponding contact tracks through the cut. We verify the constant, which is important in this application.

Write $q=C(b)$ and, in a complex $u$-plane, use the open sets
$$
 X=\{u:q+u\in D\},\quad Y=\{u:q+(1+i)u\in D\},\quad Z=\{u:q+iu\in D\}
$$
with $D$ the smooth filling. Give each boundary its positive orientation. In this paragraph write $[Z,X]_Y$ for the signed intersections of $\partial Z,\partial X$ in $Y$, omitting the origin. For the interior path system
$$
                 h_p=[Z,X]_Y,\qquad h_x=-[Y,Z]_X .
$$
The first is the neighbor determinant. For the second put the fixed $x$ first in cyclic order. The two other boundary marks are now the opposite and the preceding ones, and the free point is the next one. The ordered determinant on the contact columns for $x$ fixed is $\det(T_z,(i-1)T_p)$ for the original positive boundary tangents. This has the opposite sign to $\det(T_z/(1+i),T_p/i)$, as asserted. Regular cuts suffice.

Travel along $\partial Z$ from just after zero to just before zero. The sum of the two counts is the number of departures from $X\cap Y$ minus entries. In coordinates with positive tangent to $C$ at $q$ along the real axis, $\partial Z$ points downward at zero and the two sets $X,Y$ are locally entered along the upward imaginary direction. Hence the starting point is outside and the final point inside. The sum is $-1$. To get the exterior version, the unrestricted $p$ count and unrestricted $x$ count are each $-1$. Indeed the algebraic intersection of two closed plane curves is zero, and in both signed conventions the omitted origin contributes $+1$. Subtract the interior counts. A cut on an open part of a lobe misses all full-square marks when collapse is assumed and the index is sufficiently large.

The small omitted portions and the joining arcs miss this cut. Keep every circle when computing the totals, even those removed from the drawing in Section 4. Each has equal degrees in $p$ and $x$ because these parameters stay distinct and the joins preserve their cyclic order. For the reduced paths, take the orientations of the triple equation. In the even-exterior pattern both forward exterior paths have sign $+1$ at their starting ends and both forward interior paths have sign $+1$ as well. On either side the $p$ and $x$ tracks together cover each lobe once, by Section 5. In the odd-exterior pattern these same four signs are negative. If $m$ is the sum of the circle degrees on the chosen side, we obtain
$$
   1+2m=-1\quad\text{in the even-exterior pattern},\qquad
  -1+2m=-1\quad\text{in the odd-exterior pattern}.
$$
Thus $m=-1$ on each side in the first case, $m=0$ in the second. All three contact degrees of each circle agree. A nonzero degree forces a visit to every open edge parameter, and Section 6.2 gives the limiting statement.

Use instead the matching of Section 5.1 to read the exterior conclusion before any exterior joins. The extra returns have zero degree through the chosen cut and the two long paths have the same starting signs as above. In the even-exterior row the exterior side therefore contains an actual closed triple component of degree $-1$ on the smooth approximant. Indeed the degrees sum to $-1$ and each is $0$ or $\pm1$ since its projection is a simple circle in the annulus. No corresponding claim about an original interior circle is required.

#### XI.8.2 Both patterns give identical counts

Write $h_z$ for the third signed count. The complete table on a regular cut away from $O$ is

| Lobe of the cut | Exterior $(h_p,h_x,h_z)$ | Interior $(h_p,h_x,h_z)$ |
|---|---|---|
| Even | $(0,-1,-1)$ | $(-1,0,0)$ |
| Odd | $(-1,0,0)$ | $(0,-1,-1)$ |

For example, at a cut on lobe 1 the even-exterior paths contribute $(0,1,1)$ on the exterior side. The exterior circles add $(-1,-1,-1)$. In the odd-exterior pattern the exterior paths give $(-1,0,0)$ directly and the circles add zero. The other entries follow by the same rule since both neighbor contacts traverse lobes of the parity opposite to that of $p$.

These counts are on the smooth approximants. Each nonzero entry ensures existence in the limit with the indicated closed side, by taking regular cuts converging to a chosen open edge point. This does not require any convention for the sign of a singular limiting solution.

#### XI.8.3 A test at every convex corner of an odd lobe

Let $b\ne O$ be an ordinary convex corner on an odd lobe. Let $K$ be the union of the four closed disks. Then **both** of the following limiting configurations must exist, of strictly positive side length.

* $x=b$, with $p,z$ on the trace and $y\in K$.
* $z=b$, with $p,x$ on the trace and $y\in K$.

The two configurations can be different. For the first, take $x$ approaching $b$ along the incoming edge. For the second, take $z$ approaching along the outgoing edge. Section 8.2 gives limiting triples on these open edges, with completion in $K$. We have to exclude their shrinking into $b$.

Place the outgoing ray at angle zero and the incoming ray at the convex angle $\alpha$. If $\alpha>90^\circ$, no positive triple is supported on the two rays. For $p=(1,0)$, the condition $z=(1-c,a-1)$ for $x=(a,c)$ gives $a\ge1$. Thus $x$ is on the lower ray, and the vertical through $p$ cannot meet the other ray. Reflection across the bisector interchanging $x,z$ handles $p$ on the upper ray. The case $p=b$ requires perpendicular rays, which are excluded by hypothesis.

For $0<\alpha<90^\circ$ consider again $p=(1,0)$. If $x$ is on the lower ray the interior case has $x$ lower and $z$ upper, as in Section 7.2. If $x=(a,a\tan\alpha)$ is upper, put $t=\tan\alpha>0$. The completion is above the line of the upper ray, since
$$
                 y_2-t y_1=a-1+a t^2>0.
$$
This even handles $t=1$ and the possibility $z=b$. Reflection and exchange of $x,z$ give the same rule for $p$ upper. Thus a local triangle with completion in the closed wedge must have $x$ on the outgoing ray and $z$ on the incoming ray. This excludes shrinking for each of the two chosen approaches. Compactness gives the two claimed positive triangles.

An equivalent finite test uses the right angle at the fixed corner of the completed square. For instance, in the first case put $v=p-b$. Then
$$
       b+v\in G,\qquad b+(1-J)v\in G,\qquad b-Jv\in K,\qquad v\ne0 .
$$
For the second case replace $J$ by $-J$. The two original contact equations can be checked on every pair of edges even if the resulting linear solve is singular, by clipping the affine solution set. If either test fails at one such vertex, persistence follows.

In particular, if the whole walk fits in a cone at $b$ of aperture strictly less than $90^\circ$, the closed filling does too by convexity. Such a corner is convex. The nonzero perpendicular vectors $v,-Jv$ cannot both fit. **One such corner on an odd lobe suffices to exclude collapse.** There is no additional restriction on its local convex angle. For example, a hull vertex on lobe 3 with hull angle $80^\circ$ and local angle $45^\circ$ suffices irrespective of the other corners.

There is a counterpart at a reflex corner of an even lobe. The exterior counts force positive configurations with $x=b$ and with $z=b$, with completion outside the open lobes. Apply the same local calculation to the exterior wedge. Its lower ray is incoming and its upper ray outgoing, so approach with $x$ on the outgoing edge and $z$ on the incoming edge in the respective tests.


### XI.9 How much exterior cancellation is actually necessary?

Here is a separate consequence of the original twelve-end calculation, together with the eight negative-order exterior ends. In this section we work before the joins of Section 4.

#### XI. The forced return

In every one of the sixteen matches the adjacent drawing is connected. For the compulsory match $(0,2)$ the two copies of the edge give one-edge face walks, both traversed from the end numbered 0 to the end numbered 2. Indeed in the adjacent rotations the successor of half-edge 4 is 0 and that of 5 is 1. These two face walks have the same integer winding by the equal travel of all three contacts. Nonzero facial windings for a connected graph in the annulus occur in an opposite pair. Hence both are zero. The forced return has **zero net turn** in all three parameter coordinates. By Section 6 the missing point also has zero winding around every lobe and zero signed area.

#### XI. Which remote pairs can carry these returns?

Take $O$ as origin. List the pairs of remote boundary points $x,z$ with
$$
              x\ne O,\qquad z=Jx,\qquad x+z\notin\bigcup_j D_j.
$$
The list is finite by the two-edge solve. A point of the trace is allowed as $x+z$, so no anchor is discarded just because of equality in this test. For each pair take the **forward interval from $x$ to $z$** in the walk. Measure the real change of polar angle about $O$ on its ordinary pieces. At an intervening visit $i$ add the positive gap angle from $U_i$ to $V_i$. Retain the pair only if this total change is exactly $90^\circ$, without extra turns.

**These retained intervals must cover all four visits. There must also be a retained interval missing visit 0.** An interval can cover several visits. For example, if every retained pair lies on one lobe with $x$ preceding $z$ in that lobe, none of the four visits is covered and collapse is impossible.

Here is the proof. For each of the four negative-order returns, $p$ starts on $U_h$ and finishes on $V_h$, or conversely. Since the net travel is zero in the limit with no full turns, the lifted parameter crosses the actual visit $h$ on the approximant. Choose that parameter at the smoothed tip, at distance $o(\delta)$ from $O$. The same argument applies at visit 0 to the compulsory positive-order return. At each crossing the side stays bounded away from zero along the sequence. Otherwise divide the coordinates by the shrinking side, which is at least $\delta$ on the retained local pieces. The limiting rays would support a positive triangle with $p=O$, excluded in Section 3. A subsequence therefore yields one of the remote pairs on the list. For negative order the forward interval from $x$ to $z$ contains the passage of $p$. For positive order it misses it.

To verify the angle restriction on a smooth approximant, take the boundary arc between the two neighbors that avoids $p$, in positive boundary direction. Its argument change about $p$ is continuous along the given triple arc. It is constant since the final and initial directions differ by a fixed quarter-turn modulo full turns. On the positive-order return the boundary arc goes from $x$ to $z$. At its $0U1V3U$ cut end, replace the long excursions through lobes 1 and 2 by short circular arcs as in Section 6.1. The directions of the replaced pieces from $O$ range from $95^\circ$ to $261^\circ$, with a small connecting piece near passage 2. After subtracting $p$ everything is in the open left half-plane, so the change is $90^\circ$.

On a negative-order return the arc goes from $z$ to $x$. Compute at the $UUV$ end. The full boundary from just after $p$ to just before $p$ has argument change $\pi$ about $p$. This follows by cutting off a tiny neighborhood on the straight wall with a semicircle in the filling, which contributes $-\pi$ on the truncated disk excluding $p$. The short initial piece from $p$ to $z$ has change tending to $-\pi/2$. Indeed $x-p$ points outward along $U_h$, and from the inward tangent $-U_h$ the vector to the point on $V_h$ turns clockwise to $JU_h$ via the tip. The piece $x$ to $p$ is straight. The change from $z$ to $x$ is therefore $3\pi/2$ by discreteness.

At a remote crossing these changes on arcs avoiding the chosen visit converge to the corrected polar changes just defined. For another visit cut on a fixed small circle. Its short connecting arc can be replaced by the circular interval in its gap without changing the argument about $p$. The disk between them excludes $p$, since the other visit arcs are disjoint and their ends on that circle lie outside the gap. The rest follows by convergence away from $O$. The corrected polar change of the full walk is $2\pi$. Indeed each positive Jordan lobe contributes its interior sector angle, by closing off the tip with the reverse circular arc, and the four gaps supply the rest. Thus in the negative case the complementary forward interval from $x$ to $z$ has change $2\pi-3\pi/2=\pi/2$ as required.

#### XI. An exterior area test

Form the finite planar set $Y$ consisting of the trace of $G$ and all missing points $y$ from the limiting exterior graph in Section 6.2, using both orders. It is a finite union of segments and points. Write $W_1,\ldots,W_m$ for the bounded complementary regions lying outside the four closed lobes, and $b_l$ for their areas.

The six positive-order exterior paths and four negative-order exterior paths give ten integer vectors $v_r\in\mathbb Z^m$. Their entries are the windings on these regions, closing the limiting paths at $O$. They satisfy
$$
               \sum_l v_{r,l} b_l = c_r(E-B),\qquad
                         c_r\in\{-1,0,1\}.                   \tag{1}
$$
All eight returns of Section 5.1 have $c_r=0$. For a positive path from $h$ to $k$, the left side is
$$
                    A_{h-1}+A_{h+1}-A_{k-1}-A_{k+1}.
$$
Indeed the increments of the $x,z$ windings relative to $p$ are respectively the changes of the intervals from $p$ to $x,z$. At an end $h$ these intervals contain lobe $h$ and all lobes except $h-1$, respectively. Combine with Section 6.1 and the square area identity. All unknown complete turns cancel.

For negative-order ends the ray choices on passage $h$ are $UUV$ and $VUV$, always in parameter order $x,p,z$. The forward intervals from $p$ to $x,z$ now tend respectively to one full turn and zero. At a cut join the exterior $y$ to $x$ along the gap. The line segment stays exterior except at $x$ by the strict gap condition and straightness in the collar. The direction of $y-p$ turns through $-\pi/4$ to $x-p$ on this join. For the auxiliary return use distinct boundary points $p,x$ with $y=x$. The comparison of the two directions as in Section 6.1 gives equal winding of $y$ and $p$ on the auxiliary loop. Since the two forward intervals from $p$ to $x$ at the original ends both tend to an entire turn, the original $y,p$ windings agree on all four lobes too. This proves (1). For the graph retraction in this argument include one test point in every $W_l$. The approximating tracks lie uniformly near $Y$, so the integer windings at these additional points are preserved.

There is a useful condition that makes (1) stronger. Call a local exterior image ray **unshared** if no branch of positive limiting size gives the same ray segment of the missing point issuing from $O$. This is an exact collinearity and overlap test on the finitely many affine pieces. Only a branch through a positive anchored square can cause such an overlap. All twenty local exterior rays are distinct, as checked by the verifier.

If all twenty are unshared, the ten vectors in (1) are linearly independent over $\mathbb Q$. In fact it suffices to have one unshared end in each of the ten matched pairs. For such an end take a short transverse segment crossing just its image ray at small positive radius in its gap. This can be chosen to miss all other pieces by finiteness and the hypothesis. The unique local branch runs once across the segment. On the approximants this follows on the fixed small collar by the invertible affine solve. Extra crossings approaching the same point would limit to another preimage, which can be excluded by avoiding isolated intersections as well. Thus the difference of winding values at the two ends of the segment is $\pm1$ for this path and zero for the other nine. The unbounded region has winding zero. These ten linear functionals give independence.

It follows that under the unshared hypothesis there must be **at least nine independent integer relations** among the exterior areas $b_l$. Indeed the right sides of (1) span at most one rational dimension. These are relations between the numbers for this particular polygon. They need not constitute nine independent constraints on the original vertex coordinates. In rational input examples area dependence alone can be a very weak test.

Every one of the eight returns with at least one unshared ray has a nonzero vector and area sum zero. It must wind both positively and negatively in the exterior. Thus if all twenty rays are unshared, **eight distinct exterior paths must each exhibit both winding signs**. Even one unshared ray at the compulsory pair suffices for this conclusion about that pair alone. This conclusion does not follow merely from the genus calculation without the extra hypothesis.

### XI.10 Verification and remaining issue

Run [calculation 8](#calculation-8-the-simultaneous-projections) under Python 3.10 or later with assertions enabled. It checks the ray inequalities and order, distinct exterior image directions, the two drawings of the original exterior system, the compulsory return, both sequences of joins, the final rotations, genera and integer face equations. It does not test a remote polygon, use Floer theory or enumerate anchors.

The resulting obstruction is uniform in the number of anchors. The local signs, the two projection surfaces and the order of the contacts have to be realized by the same paths. Both reduced patterns still pass the genus and facial winding tests. In particular the odd-exterior pattern requires no extra net degree from circles. Simplicity of the parameter drawings does not control the multiplicity of the planar completion $y$. A proof of the full angular case still has to show why the remaining paths cannot be realized by the same polygonal walk, or exhibit a realization that actually admits collapse.

[Proof directory](#directory-of-proofs) · [Reading routes](#reading-routes) · [Calculations](#computational-certificates)

---

## Computational certificates

Each block is a complete, independent Python program. The first eight preserve the checks used in the detailed chapters. The last one checks the short examples on signed weights. Python 3.10 or later with assertions enabled is sufficient, with SymPy also required for calculation 4. The seventh block has a self-test option. No numerical sampling is required to reproduce the finite counts.

The checks certify finite statements such as determinant signs, endpoint orders, numbers of feasible tables and solutions of the face equations. The limiting arguments, isotopies, orientation rules and Floer comparison are mathematical arguments outside the scope of those checks. A successful run should be read with those limits in mind.

1. [Tip models and separating covectors](#calculation-1-tip-models-and-separating-covectors) · [Argument](#vi-signed-areas-and-diagonal-actions)
2. [Separate and joint caps](#calculation-2-separate-and-joint-caps) · [Argument](#vii-a-boundary-count-and-the-two-disk-torus)
3. [The local mixed words](#calculation-3-the-local-mixed-words) · [Argument](#viii-open-paths-and-crossing-order)
4. [The ten-row enumeration](#calculation-4-the-ten-row-enumeration) · [Argument](#viii-open-paths-and-crossing-order)
5. [Noninterleaving crossing words](#calculation-5-noninterleaving-crossing-words) · [Argument](#viii-open-paths-and-crossing-order)
6. [Cross-lobe and eleven-anchor checks](#calculation-6-cross-lobe-and-eleven-anchor-checks) · [Argument](#ix-cross-lobe-comparisons-and-the-twelve-anchor-bound)
7. [The lifted graph and the two colors](#calculation-7-the-lifted-graph-and-the-two-colors) · [Argument](#x-whole-curve-sweeps-and-the-graph-of-triangles)
8. [The simultaneous projections](#calculation-8-the-simultaneous-projections) · [Argument](#xi-simultaneous-intersections-in-two-annuli)
9. [Two tests of the signed size weights](#calculation-9-two-tests-of-the-signed-size-weights) · [Argument](#trials-and-limits)

### Calculation 1. Tip models and separating covectors

The cone and translated-tip calculations, both signs of the moving family, selected connectors and the local translations at row 122.

```python
from itertools import permutations,product
from math import prod,factorial
from fractions import Fraction as Q

def J(v):return (-v[1],v[0])
def neg(v):return (-v[0],-v[1])
def turn(i,v):
    for _ in range(i%4):v=J(v)
    return v
def L(i,v):return [v+J(v),neg(v)+neg(v),v+neg(J(v)),neg(v)+v][i]
def cr(a,b):return a[0]*b[1]-a[1]*b[0]
terms=[((-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4)),p)
       for p in permutations(range(4))]
def det(m):return sum(s*prod(m[i][p[i]] for i in range(4)) for s,p in terms)

def canon(w):
    f=[]
    for j in range(4):
        v=w[j:]+w[:j]
        f.append(tuple((a-v[0])%4 for a in v))
        f.append(tuple((v[0]-a)%4 for a in v[:1]+v[:0:-1]))
    return ''.join(map(str,min(f)))
duals={}
for words,nu in [
    ('0001 0002',(1,-2,-2,0)),
    ('0011',(-1,1,0,2)),
    ('0012 0013',(0,2,-1,1)),
    ('0021 0022 0031',(0,-1,-1,1)),
    ('0101 0102 0132',(1,-1,-1,0)),
    ('0103',(2,0,-2,-1)),
    ('0202',(1,-1,0,0)),
    ('0321',(0,0,-1,1))]:
    for word in words.split():duals[word]=nu
assert {canon(w) for w in product(range(4),repeat=4)}==set(duals)|{'0000','0123'}
for w,nu in duals.items():
    for i,c in enumerate(w):
        for y in (-1,1):
            v=L(i,turn(int(c),(5,y)))
            assert sum(a*b for a,b in zip(v,nu))>0,(w,i,y)

def T(x,d,n):
    return sum((-1)**r*x**(2*r+d)/factorial(2*r+d) for r in range(n))
def ray(i,d):
    x=Q(abs(d)*3141592653589793,180*10**15)
    y=x+Q(abs(d),180*10**15)
    lo=T(x,1,6)/T(x,0,7)
    hi=T(y,1,7)/T(y,0,6)
    if d<0:lo,hi=-hi,-lo
    m=10**9
    return [turn(i,(m,k)) for k in [int(lo*m)-1,int(hi*m)+1]]
A=[[ray(i,x),ray(i,y)] for i,(x,y) in enumerate(
    [(-6,4),(-7,5),(-8,6),(-9,7)])]
U=[(100,-10),(12,100),(-100,14),(-16,-100)]
V=[(103,7),(3,107),(-97,7),(3,-93)]
B=[[[a],[b]] for a,b in zip(U,V)]
def coeff(b):return [tuple(b*(x+y) for x,y in zip(a,c)) for a,c in zip(U,V)]
a=[(2,0),(0,1),(-1,0),(0,-1)]
b=[(k*x,k*y) for k,(x,y) in zip([1,1,2,1],coeff(1))]
c=[(k*x,k*y) for k,(x,y) in zip([1,1,2,2],coeff(1))]
def eta(x):return 7*x[0]-3*x[1]+100*x[2]
assert all(eta(L(i,v))==0 for i,v in enumerate(V))
assert all(sum(L(i,v)[j] for i,v in enumerate(V))==0 for j in range(4))
def test(rays,tips):
    for i,(P,Q1) in enumerate(rays):
        for u,v in product(P,Q1):
            assert cr(u,tips[i])>0 and cr(tips[i],v)>0
            for r in (u,v):
                x,y=turn(-i,r)
                assert x>5*abs(y)
    t=tuple(-sum(x) for x in zip(*(L(i,p) for i,p in enumerate(tips))))
    found=[]
    for w in product([0,1],repeat=4):
        values=[]
        for vs in product(*(rays[i][j] for i,j in enumerate(w))):
            m=[L(i,p) for i,p in enumerate(vs)]
            values.append([det(m)]+[det(m[:i]+[t]+m[i+1:]) for i in range(4)])
        if rays==B and sum(w)==4:
            assert values[0][0]==0 and all(values[0][1:]) and eta(t)!=0
            continue
        pos=[min(v)>0 for v in zip(*values)]
        negs=[max(v)<0 for v in zip(*values)]
        assert pos[0] or negs[0]
        if all(pos) or all(negs):
            found.append((w,(-1)**sum(w)*(1 if pos[0] else -1)))
        else:
            assert any(pos) and any(negs),w
    print(tips,found)
    return found
assert test(A,a)==[((0,0,1,1),1)]
assert test(B,b)==[((0,1,1,0),-1)]
assert sum(eta(L(i,v)) for i,v in enumerate(b))==274
assert sum(eta(L(i,v)) for i,v in enumerate(c))<0
assert test(B,c)==[((0,1,1,0),-1),((1,1,0,1),-1)]
def free(arcs):
    # Each arc consists of two rays from a common point.
    for p,u,v in arcs:
        assert all(cr(x,p)>0 and cr(p,y)>0 for x,y in product(u,v))
    for i,(p,u,v) in enumerate(arcs):
        for q,r,s in arcs[:i]:
            diff=tuple(b-a for a,b in zip(p,q))
            for a,b in product(u+v,r+s):
                # p+ta=q+sb
                D=cr(a,b)
                assert D!=0 and (D*cr(diff,b)<0 or D*cr(diff,a)<0)
    for w in product(range(len(arcs)),repeat=4):
        if len(set(w))<2:continue
        t=tuple(-sum(x) for x in zip(*(L(i,arcs[k][0]) for i,k in enumerate(w))))
        for bits in product((1,2),repeat=4):
            values=[]
            for vs in product(*(arcs[k][h] for k,h in zip(w,bits))):
                m=[L(i,x) for i,x in enumerate(vs)]
                values.append([det(m)]+[det(m[:i]+[t]+m[i+1:]) for i in range(4)])
            assert any(min(z)>0 for z in zip(*values)) and any(
                   max(z)<0 for z in zip(*values)),(w,bits,values[:2])
    print('No local squares.')
free([((0,1),*A[1]),((0,-1),A[2][0],A[0][1])])
free([((0,10),*A[1]),((-1,-1),A[2][0],A[3][1]),((10,0),*A[0])])
free([((-1,0),B[1][0],B[3][1]),((1,0),*B[0])])
free([((-100,0),*A[2]),((1,0),A[3][0],A[1][1])])
remote=[[(30,8),(7,-22)],[(23,24),(28,10)],[(-13,38),(21,4)]]
shifts=[(35,36),(59,78),(15,-41)]
for p,dirs in [((-100,0),A[2]),((1,0),(A[3][0],A[1][1]))]:
    t=tuple(-sum(x) for x in zip(*(L(i,e) for i,e in enumerate([p]+shifts))))
    for u in dirs:
        for xyz in product(*remote):
            data=[]
            for d in u:
                m=[L(i,e) for i,e in enumerate([d]+list(xyz))]
                data.append([det(m)]+[det(m[:i]+[t]+m[i+1:]) for i in range(4)])
            assert min(data[0][0],data[1][0])*max(data[0][0],data[1][0])>0
            assert any(min(z)>0 for z in zip(*data)) and any(max(z)<0 for z in zip(*data)),(p,xyz,data)
print('No local solution at row 122.')
def marked(rows,tilt):
    chosen=[]
    tips=[(13,14),(-5,12),(-14,-13),(5,-7)]
    t=tuple(-sum(x) for x in zip(*(L(i,a) for i,a in enumerate(tips))))
    for w in product([0,1],repeat=4):
        vals=[]
        for vs in product(*(rows[i][b] for i,b in enumerate(w))):
            m=[L(i,p) for i,p in enumerate(vs)]
            vals.append([det(m)]+[det(m[:i]+[t]+m[i+1:]) for i in range(4)])
        pos=[min(r)>0 for r in zip(*vals)]
        negs=[max(r)<0 for r in zip(*vals)]
        if tilt and not any(w):
            assert vals[0][0]==0 and vals[1][0]>0 and all(pos[1:])
            chosen.append(w)
        elif all(pos) or all(negs):
            chosen.append(w)
        else:
            assert any(pos) and any(negs),w
    assert chosen==[(0,0,0,0)]
for R1 in [A,B]:
    rows=[[R1[i][1],R1[(i+1)%4][0]] for i in range(4)]
    if R1==B: rows[3][0]=[(300,-9300),(301,-9300)]
    marked(rows,R1==B)
print('Both marked counts are one.')
```

[Return to the argument](#vi-signed-areas-and-diagonal-actions) · [Calculation index](#computational-certificates) · [Reading routes](#reading-routes)

### Calculation 2. Separate and joint caps

Both models give an empty list for the separate caps and one positive incoming-first square for the joint caps. The program also checks the unshifted retained rays.

```python
from itertools import permutations,product
from math import prod,factorial
from fractions import Fraction as Q
def J(v):return (-v[1],v[0])
def neg(v):return (-v[0],-v[1])
def turn(i,v):
    for _ in range(i%4):v=J(v)
    return v
def L(i,v):return [v+J(v),neg(v)+neg(v),v+neg(J(v)),neg(v)+v][i]
def cr(a,b):return a[0]*b[1]-a[1]*b[0]
terms=[((-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4)),p)
       for p in permutations(range(4))]
def det(m):return sum(s*prod(m[i][p[i]] for i in range(4)) for s,p in terms)

def T(x,d,n):
    return sum((-1)**r*x**(2*r+d)/factorial(2*r+d) for r in range(n))
def ray(i,d):
    x=Q(abs(d)*3141592653589793,180*10**15)
    y=x+Q(abs(d),180*10**15)
    lo=T(x,1,6)/T(x,0,7)
    hi=T(y,1,7)/T(y,0,6)
    if d<0:lo,hi=-hi,-lo
    m=10**9
    return [turn(i,(m,k)) for k in [int(lo*m)-1,int(hi*m)+1]]
A=[[ray(i,x),ray(i,y)] for i,(x,y) in enumerate(
    [(-6,4),(-7,5),(-8,6),(-9,7)])]
U=[(100,-10),(12,100),(-100,14),(-16,-100)]
V=[(103,7),(3,107),(-97,7),(3,-93)]
B=[[[a],[b]] for a,b in zip(U,V)]
def verify(arcs,joint):
    for p,u,v in arcs:
        assert all(cr(x,p)>0 and cr(p,y)>0 for x,y in product(u,v))
    d=tuple(q-p for p,q in zip(arcs[0][0],arcs[1][0]))
    for x,y in product(arcs[0][1]+arcs[0][2],arcs[1][1]+arcs[1][2]):
        assert cr(x,y) and (cr(x,y)*cr(d,x)<0 or cr(x,y)*cr(d,y)<0)
    found=[]
    for w in product((0,1),repeat=4):
        if len(set(w))<2 or min(w[i:]+w[:i] for i in range(4))!=w:continue
        t=tuple(-sum(a) for a in zip(*(L(i,arcs[k][0]) for i,k in enumerate(w))))
        for bits in product((1,2),repeat=4):
            data=[]
            for vs in product(*(arcs[k][b] for k,b in zip(w,bits))):
                m=[L(i,v) for i,v in enumerate(vs)]
                data.append([det(m)]+[det(m[:i]+[t]+m[i+1:]) for i in range(4)])
            pos=[(min(col)>0,max(col)<0) for col in zip(*data)]
            if all(a for a,b in pos) or all(b for a,b in pos):
                found.append((w,bits,(-1)**sum(bits)*(1 if pos[0][0] else -1)))
            else:
                assert any(a for a,b in pos) and any(b for a,b in pos),(w,bits)
    print(joint,found)
    assert found==([((0,0,1,1),(1,2,1,2),1)] if joint else [])
for R,i in ((A,1),(B,0)):
    j=i+2
    X=[(1,1),(-1,1),(-1,-1),(1,-1)]
    verify([(X[k],R[k][1],R[(k+1)%4][0]) for k in (i,j)],False)
    verify([(X[(k+1)%4],R[(k+1)%4][0],R[(k+2)%4][1]) for k in (i,j)],True)
    walls=[r for k in (i,j) for r in (R[k][1],R[(k+1)%4][0])]
    for w in product(range(4),repeat=4):
        if len(set(w))==1:continue
        ds=[det([L(k,x) for k,x in enumerate(vs)]) for vs in product(*(walls[c] for c in w))]
        assert min(ds)>0 or max(ds)<0, w
```

[Return to the argument](#vii-a-boundary-count-and-the-two-disk-torus) · [Calculation index](#computational-certificates) · [Reading routes](#reading-routes)

### Calculation 3. The local mixed words

The integer all-outgoing assignment is singular. The code checks its special determinant signs and leaves it out of the printed dictionary. The collar argument supplies its net count.

```python
from itertools import permutations,product
from math import prod,factorial
from fractions import Fraction as Q
def J(v):return (-v[1],v[0])
def neg(v):return (-v[0],-v[1])
def turn(i,v):
    for _ in range(i%4):v=J(v)
    return v
def L(i,v):return [v+J(v),neg(v)+neg(v),v+neg(J(v)),neg(v)+v][i]
def cr(a,b):return a[0]*b[1]-a[1]*b[0]
terms=[((-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4)),p)
       for p in permutations(range(4))]
def det(m):return sum(s*prod(m[i][p[i]] for i in range(4)) for s,p in terms)

def T(x,d,n):
    return sum((-1)**r*x**(2*r+d)/factorial(2*r+d) for r in range(n))
def ray(i,d):
    x=Q(abs(d)*3141592653589793,180*10**15)
    y=x+Q(abs(d),180*10**15)
    lo=T(x,1,6)/T(x,0,7)
    hi=T(y,1,7)/T(y,0,6)
    if d<0:lo,hi=-hi,-lo
    m=10**9
    return [turn(i,(m,k)) for k in [int(lo*m)-1,int(hi*m)+1]]
A=[[ray(i,x),ray(i,y)] for i,(x,y) in enumerate(
    [(-6,4),(-7,5),(-8,6),(-9,7)])]
U=[(100,-10),(12,100),(-100,14),(-16,-100)]
V=[(103,7),(3,107),(-97,7),(3,-93)]
B=[[[a],[b]] for a,b in zip(U,V)]
for R in (A,B):
    P=[(13,14),(-5,12),(-14,-13),(5,-7)]
    cap=[(P[k],R[k][1],R[(k+1)%4][0]) for k in range(4)]
    for p,u,v in cap:
        assert all(cr(x,p)>0 and cr(p,y)>0 for x,y in product(u,v))
    out={}
    for w in product(range(4),repeat=4):
        if len(set(w))==1 or w!=min(w[k:]+w[:k] for k in range(4)):continue
        t=tuple(-sum(a) for a in zip(*(L(k,cap[h][0]) for k,h in enumerate(w))))
        for bits in product((1,2),repeat=4):
            ds=[]
            for vs in product(*(cap[h][b] for h,b in zip(w,bits))):
                m=[L(k,v) for k,v in enumerate(vs)]
                ds.append([det(m)]+[det(m[:k]+[t]+m[k+1:]) for k in range(4)])
            if R==B and w==(0,1,2,3) and bits==(1,)*4:
                assert ds[0][0]==0 and min(ds[0][1:])>0
                assert det(m[:3]+[L(3,(1,0))])>0
                continue
            pos=[min(c)>0 for c in zip(*ds)]
            ng=[max(c)<0 for c in zip(*ds)]
            if all(pos) or all(ng):
                u=''.join(map(str,w))
                out.setdefault(u,[]).append((-1)**sum(bits)*(1 if pos[0] else -1))
            else:assert any(pos) and any(ng)
    print(out)
```

[Return to the argument](#viii-open-paths-and-crossing-order) · [Calculation index](#computational-certificates) · [Reading routes](#reading-routes)

### Calculation 4. The ten-row enumeration

This calculation also requires SymPy. It produces 94, 96, 36 and 34 for each fan and the two-parameter signed solutions. The printed parameters tau0 and tau1 are the variables called $u,v$ in VIII §6.1.

```python
from itertools import product, combinations
from sympy import Matrix, linsolve

abc='0123'
def key(w):
    return min(w[i:]+w[:i] for i in range(4))
def triples(w):
    return [w[i+1:]+w[:i] for i in range(4)]
def candidates(rhs):
    forced=['0011','1122','2233','0033','0123']
    pure={a*3 for a in abc}
    odd=set(rhs)|{a*4 for a in abc}
    all3={''.join(w) for w in product(abc,repeat=3)}
    graph={t:{key(a+t) for a in abc} for t in all3}
    seen=set()
    for choice in product(*(triples(w) for w in forced)):
        for extra in all3-pure:
            X=frozenset(choice)|pure|{extra}
            if X in seen:continue
            seen.add(X)
            if any(not X.intersection(triples(w)) for w in rhs):continue
            left=set(X)
            while left:
                V={left.pop()}
                while True:
                    W=set.union(*(graph[t] for t in V))
                    add={t for t in left if W&graph[t]}
                    if not add:break
                    left-=add
                    V|=add
                if len(W&odd)%2:break
            else:yield sorted(X)
def solve(X,rhs):
    N=4*len(X)
    M=[]
    def col(t,a):return 4*X.index(t)+int(a)
    for t in X:
        row=[0]*(N+1)
        for a in abc:row[col(t,a)]=1
        M.append(row)
    for w in sorted({key(a+t) for a in abc for t in X}):
        if len(set(w))==1:continue
        row=[0]*(N+1)
        for k,t in enumerate(triples(w)):
            if t in X:row[col(t,w[k])]+=(-1)**k
        row[-1]=-rhs.get(w,0)
        M.append(row)
    yield from linsolve(Matrix(M))
def tables(X,rhs):
    for sol in solve(X,rhs):
        syms=sorted(set().union(*(v.free_symbols for v in sol)),key=str)
        assert all(s in sol for s in syms)
        for values in product(range(-2,3),repeat=len(syms)):
            var=dict(zip(syms,values))
            n=[e.xreplace(var) for e in sol]
            if any(not v.is_integer for v in n):continue
            f={t:tuple(map(int,n[4*k:4*k+4])) for k,t in enumerate(X)}
            if not all(f[a*3][int(a)]%2 for a in abc):continue
            sizes=sorted(sum(map(abs,v)) for v in f.values())
            if sizes not in ([2]*10,[2]*9+[4]):continue
            yield f
def absent(f,a,b):
    w=a+b*3
    return all(f.get(t,(0,)*4)[int(w[k])]==0 for k,t in enumerate(triples(w)))
def winding(f,a,b):
    v=f[b*3]
    return (1-v[int(b)])//2-sum(v[(int(a)+k)%4]
                      for k in range(1,(int(b)-int(a))%4))
def blocked(f,a,b):
    return (absent(f,a,b) and absent(f,b,a) and
            winding(f,a,b)*winding(f,b,a)!=0)
for mode in (0,1):
    rhs={w:1 for w in '0011 1122 2233 0033 0123 1223'.split()}
    rhs['0233']=-1
    rhs[('0112','0013')[mode]]=(1,-1)[mode]
    L=list(candidates(rhs))
    assert all(len(X)==10 for X in L)
    assert all(not any(set(t) in (set('02'),set('13')) for t in X) for X in L)
    F=[f for X in L for f in tables(X,rhs)]
    opposites=[f for f in F if not (blocked(f,'0','2') or blocked(f,'1','3'))]
    remain=[f for f in F if not any(blocked(f,a,b) for a,b in combinations(abc,2))]
    print(len(L),len(F),len(opposites),len(remain))
    assert (len(L),len(F),len(opposites),len(remain))==(94,96,36,34)
    old=('000 001 011 012 033 111 122 222 233 333',
         '000 001 012 033 111 112 122 222 233 333')[mode].split()
    assert not any(set(f)==set(old) for f in remain)
    print(next(solve(old,rhs)))
    if mode==0:
        example={'000':(1,-1,0,0),'001':(-1,1,0,0),'011':(0,-1,1,0),
                 '012':(0,0,-1,1),'111':(-1,1,0,0),'122':(-1,-1,1,1),
                 '222':(0,1,-1,0),'233':(1,0,-1,0),'330':(1,0,0,-1),
                 '333':(-1,0,0,1)}
        assert example in remain
        assert (winding(example,'1','3'),winding(example,'3','1'))==(0,1)
```

[Return to the argument](#viii-open-paths-and-crossing-order) · [Calculation index](#computational-certificates) · [Reading routes](#reading-routes)

### Calculation 5. Noninterleaving crossing words

The first assertion gives the two minimal costs $(6,0)$ and $(0,4)$. The second is the commutator whose abelian determinant vanishes.

```python
from functools import lru_cache
def budget(U,V,k):
    # Signed integers ±1,...,±k are the crossing letters.
    inv=lambda w: tuple(-a for a in reversed(w))
    w=tuple(U)+tuple(V)+inv(U)+inv(V)
    @lru_cache(None)
    def rec(i,j):
        if i==j:return {(0,)*k}
        costs={tuple(x+(a==abs(w[i])) for a,x in enumerate(v,1))
               for v in rec(i+1,j)}
        for h in range(i+1,j):
            if w[h]!=-w[i]:continue
            for x in rec(i+1,h):
                for y in rec(h+1,j):
                    costs.add(tuple(a+b for a,b in zip(x,y)))
        return {v for v in costs if not any(
            t!=v and all(a<=b for a,b in zip(t,v)) for t in costs)}
    return rec(0,len(w))
assert budget([1]*3,[2]*2,2)=={(6,0),(0,4)}
assert (0,0) not in budget([1,2,-1,-2],[1],2)
print("Both word examples checked.")
```

[Return to the argument](#viii-open-paths-and-crossing-order) · [Calculation index](#computational-certificates) · [Reading routes](#reading-routes)

### Calculation 6. Cross-lobe and eleven-anchor checks

This is the full torus calculation. It checks the support and witness counts and the final obstruction at 2300 and 2311 in both models. It needs no remote polygon as input.

```python
"""Verification for NP5 IX. Python 3.10 or higher, standard library only.
Do not disable assertions.
"""
from collections import Counter, defaultdict
from itertools import combinations
from functools import lru_cache

from itertools import permutations,product
from math import prod,factorial
from fractions import Fraction as Q
def J(v):return (-v[1],v[0])
def neg(v):return (-v[0],-v[1])
def turn(i,v):
    for _ in range(i%4):v=J(v)
    return v
def L(i,v):return [v+J(v),neg(v)+neg(v),v+neg(J(v)),neg(v)+v][i]
def cr(a,b):return a[0]*b[1]-a[1]*b[0]
terms=[((-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4)),p)
       for p in permutations(range(4))]
def det(m):return sum(s*prod(m[i][p[i]] for i in range(4)) for s,p in terms)

def T(x,d,n):
    return sum((-1)**r*x**(2*r+d)/factorial(2*r+d) for r in range(n))
def ray(i,d):
    x=Q(abs(d)*3141592653589793,180*10**15)
    y=x+Q(abs(d),180*10**15)
    lo=T(x,1,6)/T(x,0,7)
    hi=T(y,1,7)/T(y,0,6)
    if d<0:lo,hi=-hi,-lo
    m=10**9
    return [turn(i,(m,k)) for k in [int(lo*m)-1,int(hi*m)+1]]
A=[[ray(i,x),ray(i,y)] for i,(x,y) in enumerate(
    [(-6,4),(-7,5),(-8,6),(-9,7)])]
U=[(100,-10),(12,100),(-100,14),(-16,-100)]
V=[(103,7),(3,107),(-97,7),(3,-93)]
B=[[[a],[b]] for a,b in zip(U,V)]
fan=[]
for R in (A,B):
    P=[(13,14),(-5,12),(-14,-13),(5,-7)]
    cap=[(P[k],R[k][1],R[(k+1)%4][0]) for k in range(4)]
    for p,u,v in cap:
        assert all(cr(x,p)>0 and cr(p,y)>0 for x,y in product(u,v))
    out={}
    for w in product(range(4),repeat=4):
        if len(set(w))==1 or w!=min(w[k:]+w[:k] for k in range(4)):continue
        t=tuple(-sum(a) for a in zip(*(L(k,cap[h][0]) for k,h in enumerate(w))))
        for bits in product((1,2),repeat=4):
            ds=[]
            for vs in product(*(cap[h][b] for h,b in zip(w,bits))):
                m=[L(k,v) for k,v in enumerate(vs)]
                ds.append([det(m)]+[det(m[:k]+[t]+m[k+1:]) for k in range(4)])
            if R==B and w==(0,1,2,3) and bits==(1,)*4:
                assert ds[0][0]==0 and min(ds[0][1:])>0
                assert det(m[:3]+[L(3,(1,0))])>0
                continue
            pos=[min(c)>0 for c in zip(*ds)]
            ng=[max(c)<0 for c in zip(*ds)]
            if all(pos) or all(ng):
                u=''.join(map(str,w))
                # Every repeated pair in the local list is adjacent.
                # Its second occurrence precedes its first on the cut boundary.
                for i,j in combinations(range(4),2):
                    if w[i]!=w[j]:continue
                    assert j==i+1
                    if bits[i]!=bits[j]:
                        assert bits[j]==2
                    else:
                        for row in ds:
                            assert (-1)**bits[i]*(row[j+1]-row[i+1])*row[0]>0
                out.setdefault(u,[]).append((-1)**sum(bits)*(1 if pos[0] else -1))
            else:assert any(pos) and any(ng)
    if R==B:
        out['0123']=[1]  # VIII, Section 7 (degree in a collar)
    fan.append(out)
assert fan[0]==dict(zip('0011 0013 0033 0112 0123 0233 1122 1223 2233'.split(),
                        [[1],[-1,1],[1],[1],[1],[-1],[1],[1],[1]]))
assert fan[1]=={w:([-1] if w=='0013' else q)
                for w,q in fan[0].items() if w!='0112'}

def slice(R,w):
    i,b,c,d=map(int,w)
    walls=[(R[k][1],R[(k+1)%4][0]) for k in range(4)]
    ans=0
    for h,k in product(range(2),repeat=2):
        if i==b==c==d and h==k==1:continue  # trivial neighbor at p
        tests=[]
        for p,x,z,f,g in product(walls[i][1],walls[b][h],walls[d][k],*walls[c]):
            H=(p[0]+p[1],p[1]-p[0])
            D=cr(neg(J(x)),z)
            M=cr(H,z)
            N=cr(neg(J(x)),H)
            Y=tuple(M*u+N*v-D*r for u,v,r in zip(x,z,p))
            tests.append([D,M,N,cr(f,Y),cr(Y,g)])
        pos=[min(r)>0 for r in zip(*tests)]
        ng=[max(r)<0 for r in zip(*tests)]
        assert pos[0] or ng[0]
        if all(pos) or all(ng):ans+=(-1)**(h+k)*(1 if pos[0] else -1)
        else:assert any(pos) and any(ng),(w,h,k)
    return ans

abc='0123'
ts=[''.join(t) for t in product(abc,repeat=3)]
def rot(w,k):
    return w[k:]+w[:k]
def key(w):
    return min(rot(w,k) for k in range(4))
def triples(w):
    return [rot(w,k)[1:] for k in range(4)]
ws=sorted({key(i+t) for i in abc for t in ts if len(set(i+t))>1})
def rhs(m):
    return {w:sum(q) for w,q in fan[m].items() if sum(q)}
ell=[{i+t:slice(R,i+t) for t in ts if len(set(t))>1 for i in abc}
     for R in (A,B)]
for R in (A,B):
    for i,j in product(abc,repeat=2):
        assert slice(R,i+j*3)==-int(i==j)
for i in range(4):
    a,b,c,d=[str((i+k)%4) for k in range(4)]
    for t in (c+c+d,b+c+c):
        assert all(e[a+t]-e[c+t]==-1 for e in ell)

# Section 8, the two aggregate paths and their comparison words.
comparisons=[('2300','0300',-1),('2320','0320',0),('2311','1311',0),
             ('2313','3313',0),('3112','1112',-1),('3132','1132',0)]
base=set('000 001 011 012 111 122 222 233 330 333'.split())
for word,ref,value in comparisons:
    assert word[1:]==ref[1:] and ref[0] in ref[1:]
    assert all(e[word]-e[ref]==value for e in ell)
    assert all(key(word) not in roots and key(ref) not in roots for roots in fan)
    assert ref[1:] not in base|{'023','231'}
    assert not set(triples(word))&base
    assert len(set(triples(ref))&base)<=1
    assert not set(triples(ref))&{'023','231'}
for word,k,t in [('2300',2,'023'),('2320',2,'023'),('2311',3,'231'),('2313',3,'231')]:
    assert [(h,x) for h,x in enumerate(triples(word)) if x in {'023','231'}]==[(k,t)]

def candidates(rhs):
    forced=['0011','1122','2233','0033','0123']
    pure={a*3 for a in abc}
    odd=set(rhs)|{a*4 for a in abc}
    all3={''.join(w) for w in product(abc,repeat=3)}
    graph={t:{key(a+t) for a in abc} for t in all3}
    seen=set()
    for choice in product(*(triples(w) for w in forced)):
        for extra in all3-pure:
            X=frozenset(choice)|pure|{extra}
            if X in seen:continue
            seen.add(X)
            if any(not X.intersection(triples(w)) for w in rhs):continue
            left=set(X)
            while left:
                V={left.pop()}
                while True:
                    W=set.union(*(graph[t] for t in V))
                    add={t for t in left if W&graph[t]}
                    if not add:break
                    left-=add
                    V|=add
                if len(W&odd)%2:break
            else:yield sorted(X)

def witnesses(X):
    def hot(w):
        a,t=w[0],w[1:]
        c=next(x for x in t if t.count(x)==2)
        return t not in X and all(len(X.intersection(triples(v)))<=1 for v in (w,c+t))
    pairs=[]
    for i in range(2):
        a,b,c,d=[str((i+l)%4) for l in range(4)]
        for w in (a+c+c+d,a+b+c+c):
            for v in (c+d+a+a,c+a+a+b):
                if hot(w) and hot(v):pairs.append((w,v))
    return pairs

def sets(m,distinct=10):
    L=rhs(m)
    primes={a*3 for a in abc}
    g0=['0011','1122','2233','0033','0123']
    g1=[w for w in L if w not in g0]
    all3=sorted({''.join(t) for t in product(abc,repeat=3)}-primes)
    G={t:{key(a+t) for a in abc} for t in primes|set(all3)}
    R=set(L)|{a*4 for a in abc}
    seen=set()
    mand=[set(triples(w)) for w in g1]
    def grow(X):
        if len(X)>distinct:return
        for M in mand:
            if not M&X:
                for t in M:
                    yield from grow(X|{t})
                return
        for rest in combinations(all3,distinct-len(X)):
            Y=frozenset(X)|set(rest)
            if len(Y)!=distinct or Y in seen:continue
            seen.add(Y)
            Q=set(Y)
            while Q:
                H=G[Q.pop()]
                while 1:
                    S={t for t in Q if H&G[t]}
                    if not S:break
                    H=H.union(*(G[t] for t in S))
                    Q-=S
                if len(H&R)%2:break
            else:yield tuple(sorted(Y))
    for z in product(*(triples(w) for w in g0)):
        yield from grow(set(z)|primes)
def multi(m):
 for s in sets(m,11):yield s
 for s in sets(m,10):
    for a in s:yield tuple(sorted(s+(a,)))
def robust(X):
    X=Counter(X)
    def hot(w):
        a,t=w[0],w[1:]
        c=next(x for x in t if t.count(x)==2)
        return X[t]==0 and all(sum(X[k] for k in triples(v))<=1 for v in (w,c+t))
    for i in range(2):
        a,b,c,d=[str((i+l)%4) for l in range(4)]
        if (hot(a+c+c+d) or hot(a+b+c+c)) and (hot(c+d+a+a) or hot(c+a+a+b)):return True
    return False

@lru_cache(None)
def pairs2():
    W=defaultdict(list)
    for w in ws:
        for k,l in combinations(range(4),2):
            a,b=w[k],w[l]
            if a==b:continue
            r=rot(w,k if a<b else l)
            diff=(l-k if a<b else k-l)%4
            W[(min(a,b),max(a,b),diff)].append((r,rot(r,diff)))
    ps=[]
    for (a,b,diff),vs in W.items():
        for (w,x),(v,y) in combinations(vs,2):
            if sum(m!=n for m,n in zip(w,v))==2:ps.append((w,x,v,y))
    return ps

# A pair of words with two common retained positions and both other
# positions different. For the first pass take products
# with a zero on the other diagonal forced by repetition.
pairs=[]
for w,x,v,y in pairs2():
    for a,b,c,d in [(w,y,x,v),(x,v,w,y)]:
        if a[0] in a[1:] or b[0] in b[1:]:continue
        if c[0] in c[1:] or d[0] in d[1:]:
            pairs.append((key(w),key(v),a,b))

# A bit mask represents an affine form over F2. Bit zero is constant.

def reduce(f,r):
    while r>1 and r.bit_length() in f:r^=f[r.bit_length()]
    return r
def extend(f,eqs):
    for r in eqs:
        r=reduce(f,r)
        if r==1:return False
        if r:f[r.bit_length()]=r
    return True
def null(f,n):
    V=[0]
    for j in range(1,n+1):
        x=1<<j
        if j+1 in f:
            for k,b in enumerate(V):
                if ((f[j+1]&(1|b)).bit_count()%2):V[k]|=x
        else:V+=[x|b for b in V]
    return V
def rows(X,m):
    F={}
    for j,t in enumerate(X):
        r=0
        for i,a in enumerate(abc):
            w=key(a+t)
            v=2<<(4*j+i)
            r^=v
            F[w]=F.get(w,int(w in rhs(m) or len(set(w))==1))^v
        F[j]=r
    f={}
    if not extend(f,F.values()):return
    for r in null(f,4*len(X)):
        yield [tuple((r>>(4*i+k+1))&1 for k in range(4)) for i in range(len(X))]

def data(X,n,m):
    # An endpoint is (sign, row number, slot at O). Row -1 is local.
    ends=defaultdict(list)
    F={t:[0]*4 for t in ts}
    for w,L0 in fan[m].items():
        for s in L0:ends[w].append((s,-1,-1))
    for j,(t,row) in enumerate(zip(X,n)):
        for k,s in enumerate(row):
            if not s:continue
            F[t][k]+=s
            w=key(str(k)+t)
            for h in range(4):
                if rot(w,h)==str(k)+t:
                    ends[w].append((s*(-1)**h,j,h))
    P={w:r+sum(F[w[1:]][:int(w[0])+1]) for w,r in ell[m].items()}
    for j,c in enumerate(abc):
        for i,a in enumerate(abc):
            if i!=j:
                P[a+c*3]=-sum(F[c*3][(i+h)%4] for h in range(1,(j-i)%4))
    return P,ends

RF={t:2<<j for j,t in enumerate(ts)}
def parity(X,n,m,D=None):
    P,C=data(X,n,m)
    K={w:(v%2)^RF[w[1:]] for w,v in P.items()}
    # In the first pass relax all unknown pair orders to independent
    # bits shared by every occurrence of the same anchor and pair.
    def rev(i,a,b):
        if D is not None:return int(D[i][b]<D[i][a])
        if a>b:return 1^rev(i,b,a)
        t=X[i]
        if len(set(t))==1 and n[i][int(t[0])]:return 0
        return 2<<(64+9*i+3*a+b)
    E=[]
    for w in ws:
        for k,l in combinations(range(4),2):
            if w[k]!=w[l]:continue
            x,y=rot(w,k),rot(w,l)
            if w not in C:
                E.extend([K[x],K[y]])
                continue
            r=0
            for s,j,h in C[w]:
                if j<0 or l==h:r^=1
                elif k!=h:r^=rev(j,(k-h-1)%4,(l-h-1)%4)
            E.append(K[x]^K[y]^r)
    B=[(K[a],K[b]) for w,v,a,b in pairs if w not in C and v not in C]

    def do(F,B):
        while True:
            e=[];Q=[]
            for x,y in B:
                a=reduce(F,x);b=reduce(F,y)
                if not a or not b:continue
                if a==1 or a==b:e.append(b)
                elif b==1:e.append(a)
                elif a^b!=1:Q.append((a,b))
            if not e:break
            if not extend(F,e):return False
            B=Q
        if not Q:
            return True
        a,b=Q.pop()
        return do(F|{a.bit_length():a},Q) or do(F|{b.bit_length():b},Q)
    f={}
    if not extend(f,E):return False
    return do(f,B)

def gen(m,X):
    charges=defaultdict(list)
    for j,t in enumerate(X):
        for h,a in enumerate(abc):
            w=key(a+t)
            k=next(k for k in range(4) if rot(w,k)==a+t)
            charges[w].append((4*j+h,(-1)**k))
    r=[]
    for w,V in charges.items():
        if len(set(w))==1:continue
        r.append({k:c for k,c in V}|{-1:(rhs(m).get(w,0))})
    for j,t in enumerate(X):
        r.append({4*j+h:1 for h in range(4)})
    return r
def elim(A):
    piv={}
    for r in A:
        r={k:v for k,v in r.items() if v}
        while r:
            k=max(r)
            if k==-1:return
            if k not in piv:break
            a=r[k]
            for j,b in piv[k].items():
                y=r.get(j,0)-a*b
                if y:r[j]=y
                elif j in r:del r[j]
        if r:
            a=r[k]
            piv[k]={j:Q(b,a) for j,b in r.items()}
    for k in sorted(piv):
        r=piv[k]
        for j in list(r.keys()):
            if j>=k or j not in piv:continue
            a=r.pop(j)
            for h,v in piv[j].items():
                if h==j:continue
                y=r.get(h,0)-a*v
                if y:r[h]=y
                elif h in r:del r[h]
    return piv

def absent(f,a,b):
    w=a+b*3
    return all(f.get(t,(0,)*4)[int(w[k])]==0 for k,t in enumerate(triples(w)))
def winding(f,a,b):
    v=f[b*3]
    return (1-v[int(b)])//2-sum(v[(int(a)+k)%4]
                      for k in range(1,(int(b)-int(a))%4))
def blocked(f,a,b):
    return (absent(f,a,b) and absent(f,b,a) and
            winding(f,a,b)*winding(f,b,a)!=0)

# Solve (1) with exact elimination. Every free coordinate is an actual
# entry, so enumerating it in [-limit, limit] loses no solutions.
@lru_cache(None)
def param(m,X):
    p=elim(gen(m,X))
    if p is None:return
    free=[k for k in range(4*len(X)) if k not in p]
    mat=[]
    for k in range(4*len(X)):
        a=[-p[k].get(j,0) if k in p else int(k==j) for j in free+[-1]]
        assert all(2*v==int(2*v) for v in a)
        mat.append([(i,int(v*2)) for i,v in enumerate(a) if v])
    return free,mat
def tables(m,X,N=None,limit=4):
    info=param(m,X)
    if info is None:return
    free,mat=info
    ranges=[range(-limit,limit+1) if N is None else
            range(-limit+(N[k//4][k%4]+limit)%2,limit+1,2) for k in free]
    for q in product(*ranges):
        q=q+(1,)
        n=[];row=[]
        for k,r in enumerate(mat):
            y=sum(q[i]*v for i,v in r)
            if y%2:break
            if N is not None and (y//2)%2!=N[k//4][k%4]:break
            row.append(y//2)
            if k%4==3:
                if sum(map(abs,row))>2*limit:break
                n.append(tuple(row))
                row=[]
        else:yield n

# Compare the ordered endpoints. The unknowns in this step are R_t.
# Store signed linear equations as integer or rational dictionaries.
def signed(m,X,n,D):
    P,C=data(X,n,m)
    for j,t in enumerate(X):
        if len(set(t))==1:
            i=int(t[0])
            assert n[j][i]%2
            for a in abc:
                if a!=t[0]:P[a+t]+=(1-n[j][i])//2
    # Early tests. A zero in a repeated coordinate determines its offset.
    offs={}
    for w in P:
        if w[0] in w[1:] and key(w) not in C:offs[w[1:]]=-P[w]
    T={w:y+offs.get(w[1:],0) for w,y in P.items()
       if w[1:] in offs or len(set(w[1:]))==1}
    if any(w not in C and v not in C and T.get(a) and T.get(b)
           for w,v,a,b in pairs):return 0
    idx={t:i for i,t in enumerate(ts)}
    eq=[{idx[t]:1,-1:-y} for t,y in offs.items()]
    for w in ws:
        triple=[]
        for k,l in combinations(range(4),2):
            if w[k]!=w[l]:continue
            x,y=rot(w,k),rot(w,l)
            r=0
            for s,j,h in C.get(w,()):
                if j<0 or l==h:r+=s
                elif k!=h and D[j][(l-h-1)%4]<D[j][(k-h-1)%4]:r+=s
            triple.append(r)
            a,b=(-1)**l,(-1)**k
            row=defaultdict(int)
            row[idx[y[1:]]]+=a
            row[idx[x[1:]]]-=b
            row[-1]=a*P[y]-b*P[x]-r
            eq.append(row)
        # With three equal labels in slots k<l<j, the reversed
        # circular order has indicator I_kl + I_lj - I_kj.
        if len(triple)==3 and triple[0]+triple[2]!=triple[1]:return 1
    sol=elim(eq)
    if sol is None:return 1
    K={}
    for w,h in P.items():
        t=w[1:]
        if len(set(t))==1:
            K[w]=h
            continue
        j=idx[t]
        if j not in sol or set(sol[j])-{j,-1}:continue
        z=h-sol[j].get(-1,0)
        if z!=int(z):return 1
        K[w]=int(z)
    if any(w not in C and v not in C and K.get(a) and K.get(b)
           for w,v,a,b in pairs):return 1
    for w,x,v,y in pairs2():
        if key(w) in C or key(v) in C:continue
        if K.get(w) and K.get(y) and (K.get(x)==0 or K.get(v)==0):return 1
        if K.get(x) and K.get(v) and (K.get(w)==0 or K.get(y)==0):return 1
    # The identical integers must work on reduction modulo two.
    B={w for w,ends in C.items() if any(j<0 or s%2 for s,j,h in ends)}
    if any(key(w) not in B and w[0] in w[1:] and k%2 for w,k in K.items()):return 2
    for w,v,a,b in pairs:
        if w not in B and v not in B and K.get(a,0)%2 and K.get(b,0)%2:
            return (a,b)
    for w,x,v,y in pairs2():
        if key(w) in B or key(v) in B:continue
        if all(k in K for k in (w,x,v,y)) and (K[w]*K[y]-K[x]*K[v])%2:
            return (w,v)
    return 'survivor'

def ten(m):
    C=list(candidates(rhs(m)))
    assert len(C)==94 and all(len(X)==10 for X in C)
    assert Counter(len(witnesses(set(X))) for X in C)=={1:78,2:16}
    # Drop the multiplicity bound when the inversion sums vanish.
    unlimited=0
    for X in C:
        S=set(X)
        def unbounded(w):
            if set(triples(w))&S:return False
            c=next(a for a in w[1:] if w.count(a)==2)
            e=next(a for a in w[1:] if a!=c)
            if set(triples(c+w[1:]))&S!={c*3}:return False
            if set(triples(e+c+e+c))&S:return False
            assert ell[m][e+c+e+c]==ell[m][c+c+e+c]==0
            return True
        if any(unbounded(w) and unbounded(v) for w,v in witnesses(S)):
            unlimited+=1
    assert unlimited==82
    # Recover the final column of VIII for comparison.
    found=Counter()
    for X in C:
        X=tuple(X)
        for n in tables(m,X,limit=2):
            f=dict(zip(X,n))
            if not all(f[a*3][int(a)]%2 for a in abc):continue
            size=sorted(sum(map(abs,v)) for v in n)
            if size not in ([2]*10,[2]*9+[4]):continue
            if any(blocked(f,a,b) for a,b in combinations(abc,2)):continue
            pair,=witnesses(set(X))
            found[pair]+=1
    assert sum(found.values())==34
    print("Ten anchors, witnesses for the 34 tables", sorted(found.items()))

def eleven(m):
    S=list(multi(m))
    assert len(S)==len(set(S))==7371
    L=[X for X in S if not robust(X)]
    assert len(L)==820
    M=[]
    tot=0
    for X in L:
        for N in rows(X,m):
            tot+=1
            if parity(X,N,m):M.append((X,N))
    assert (tot,len(M))==(2960,72)
    assert len({X for X,N in M})==20
    print("Different supports at parity stage",len({X for X,N in M}))
    print("Eleven anchors, multisets and parities",len(S),len(L),tot,len(M))
    counts=Counter()
    for X,N in M:
        assert len(set(X))==11 and all(sum(x)==2 for x in N)
        # If a triple has just one repeated pair only its order matters.
        choices=[[(0,1,2),(2,1,0)] if len(set(t))==2 else [(0,1,2)] for t in X]
        Ds=[D for D in product(*choices) if parity(X,N,m,D)]
        counts['orders']+=len(Ds)
        for n in tables(m,X,N):
            for D in Ds:
                res=signed(m,X,n,D)
                counts[res]+=1
    print("Signed exclusions",counts)
    assert counts=={'orders':72,0:4304,1:388,('2300','2311'):32}

for m in range(2):
    print(('Angular','Integer')[m])
    ten(m)
    eleven(m)
```

[Return to the argument](#ix-cross-lobe-comparisons-and-the-twelve-anchor-bound) · [Calculation index](#computational-certificates) · [Reading routes](#reading-routes)

### Calculation 7. The lifted graph and the two colors

Use the command-line option `--self-test` for the three examples and the ray lists. Without an argument it runs one example. The optional input format is given in X §5.

```python
"""NP5 X. Exact necessary conditions for collapse of a polygonal walk.

Python 3.10+ with the standard library. Supply a JSON list of [x,y] vertices
in walk order, omitting the final repetition of the initial point. Integers,
decimal numbers and quoted fractions are accepted. With no file, run the demo.

Use --self-test for the exact ray lists and example checks in the note.
The test assumes a fixed vertex order, a simple resolution sequence, nonzero
edges, vertex-only meetings, and no parallel or perpendicular distinct edges.
It does not decide whether such a resolution exists. A consistent system is
inconclusive. The routine check() also accepts a Python list of rational pairs.
"""
import json
import sys
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, permutations, product


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def sub(a, b):
    return a[0]-b[0], a[1]-b[1]


def scale(t, a):
    return t*a[0], t*a[1]


def J(a):
    return -a[1], a[0]


def cr(a, b):
    return a[0]*b[1]-a[1]*b[0]


def at(a, v, s):
    return add(a, scale(s, v))


def on(q, a, v):
    u = sub(q, a)
    return not cr(u, v) and u[0]*(u[0]-v[0])+u[1]*(u[1]-v[1]) <= 0


def edges_of(vertices):
    e = [(p, sub(q, p)) for p, q in zip(vertices, vertices[1:]+vertices[:1])]
    if any(v == (0, 0) for p, v in e):
        raise ValueError("zero edge")
    for (a, v), (b, w) in combinations(e, 2):
        d = cr(v, w)
        if not d or not cr(J(v), w):
            raise ValueError("parallel or perpendicular limiting edges")
        s, t = cr(sub(b, a), w)/d, cr(sub(b, a), v)/d
        if 0 <= s <= 1 and 0 <= t <= 1 and (0 < s < 1 or 0 < t < 1):
            raise ValueError("edges meet away from a shared endpoint")
    return e


def side(q, edges):
    """Return 0 on the walk, 1 in its filling, -1 in the exterior."""
    index = 0
    for a, v in edges:
        if on(q, a, v):
            return 0
        b = add(a, v)
        if a[1] <= q[1] < b[1] and cr(v, sub(q, a)) > 0:
            index += 1
        if b[1] <= q[1] < a[1] and cr(v, sub(q, a)) < 0:
            index -= 1
    if abs(index) > 1:
        raise ValueError("index incompatible with a simple resolution")
    return 1 if index else -1


def cut(a, v, edges):
    """Split a segment at boundary hits, including overlaps."""
    c = {F(0), F(1)}
    if v != (0, 0):
        for b, w in edges:
            d = cr(v, w)
            if d:
                s, t = cr(sub(b, a), w)/d, cr(sub(b, a), v)/d
                if 0 < s < 1 and 0 <= t <= 1:
                    c.add(s)
            elif not cr(sub(b, a), v):
                h = 0 if v[0] else 1
                for q in (b, add(b, w)):
                    s = (q[h]-a[h])/v[h]
                    if 0 < s < 1:
                        c.add(s)
    c = sorted(c)
    return [(l, r, side(at(a, v, (l+r)/2), edges)) for l, r in zip(c, c[1:])]


def node(n, p, x, z, shift_x, shift_z, order):
    return p % n, x-p+shift_x, z-p+shift_z, order


def pieces(edges):
    """One record per nonconstant contact segment in the parameter lift."""
    n = len(edges)
    for i, j, k in product(range(n), repeat=3):
        if i == j == k:
            continue
        a, u = edges[i]
        b, v = edges[j]
        c, w = edges[k]
        X = scale(-1, J(v))
        det = cr(X, w)
        # x=b+t v, z=c+r w.  Solve -Jv t + w r = p-Jp + Jb-c.
        h = add(sub(a, J(a)), sub(J(b), c))
        dh = sub(u, J(u))
        ts = (cr(h, w)/det, cr(dh, w)/det)
        rs = (cr(X, h)/det, cr(X, dh)/det)
        lo, hi = F(0), F(1)
        forced = True
        for q, dq in (ts, rs):
            if dq:
                f, g = sorted((-q/dq, (1-q)/dq))
                lo, hi = max(lo, f), min(hi, g)
            elif q < 0 or q > 1:
                hi = F(-1)
            elif q == 0 or q == 1:
                forced = False
        if lo >= hi:
            continue
        m = (lo+hi)/2
        P, T, R = i+m, j+ts[0]+m*ts[1], k+rs[0]+m*rs[1]
        if len({P % n, T % n, R % n}) != 3:
            raise ArithmeticError("unexpected zero side on an open edge interval")
        sx = n if T < P else 0
        sz = n if R < P else 0
        positive = T+sx < R+sz

        def data(q):
            s = lo+(hi-lo)*q
            t, r = ts[0]+s*ts[1], rs[0]+s*rs[1]
            y = sub(add(at(b, v, t), at(c, w, r)), at(a, u, s))
            return node(n, i+s, j+t, k+r, sx, sz, positive), y

        start, y0 = data(0)
        end, y1 = data(1)
        split = cut(y0, sub(y1, y0), edges)
        if forced:
            # A path on open edges cannot change its fourth-point status.
            yield start, end, True, {q for _, _, q in split}-{0}, (i, j, k)
        else:
            # At a limiting vertex use just connectivity and retain either
            # allowed color, without prescribing a multiplicity.
            for f, g, q in split:
                yield data(f)[0], data(g)[0], False, {q}-{0}, (i, j, k)


def orders(vertices):
    """Overestimate the possible microscopic square types at repeated sites."""
    n = len(vertices)
    visits = defaultdict(list)
    for i, a in enumerate(vertices):
        visits[a].append(i)
    for group in visits.values():
        if len(group) < 2:
            continue
        for V in combinations_with_replacement(group, 4):
            if V[0] == V[3]:
                continue
            # Geometric slot zero occurs first in the cut order of visits.
            for perm in permutations((1, 2, 3)):
                r = (0,)+perm
                marks = [V[q] for q in r]
                N = []
                for l in range(4):
                    a, b, d = l, (l+1) % 4, (l+3) % 4
                    sx = n if r[b] < r[a] else 0
                    sz = n if r[d] < r[a] else 0
                    N.append(node(n, marks[a], marks[b], marks[d], sx, sz,
                                  (r[b]-r[a]) % 4 < (r[d]-r[a]) % 4))
                kind = 'positive' if r == (0, 1, 2, 3) else (
                       'reverse' if r == (0, 3, 2, 1) else 'mixed')
                yield kind, N


def consistent(rows):
    """Sparse binary elimination, bit zero is the affine constant."""
    pivots = {}
    for r in rows:
        while r and r.bit_length() in pivots:
            r ^= pivots[r.bit_length()]
        if r == 1:
            return False
        if r:
            pivots[r.bit_length()] = r
    return True


def mask(n, q):
    """Edges of the parameter circle covered from p forward to x."""
    p, d = q[:2]
    if p != int(p) or d != int(d):
        raise ValueError("a sweep endpoint must be a vertex visit")
    return sum(1 << ((int(p)+h) % n) for h in range(int(d)))


def components(graph, root_nodes, n):
    """Differences of endpoint arc masks in each connected component."""
    seen = set()
    vecs = []
    for a in root_nodes:
        if a in seen:
            continue
        todo = [a]
        seen.add(a)
        while todo:
            b = todo.pop()
            if b in root_nodes:
                vecs.append(mask(n, a) ^ mask(n, b))
            for c in graph.get(b, ()):
                if c not in seen:
                    todo.append(c)
                    seen.add(c)
    rows = [1]*n
    for j, v in enumerate(vecs, 1):
        for h in range(n):
            if (v >> h) & 1:
                rows[h] ^= 1 << j
    return consistent(rows)


def check(vertices):
    V = [(F(x), F(y)) for x, y in vertices]
    E = edges_of(V)
    n = len(E)
    parity = dict(positive=1, reverse=0, mixed=0)
    graph = {s: defaultdict(set) for s in (-1, 1)}
    incident = defaultdict(int)
    roots = set()
    types = 0
    for kind, ends in orders(V):
        types += 1
        var = 1 << types
        parity[kind] ^= var
        for a in ends:
            roots.add(a)
            for s in (-1, 1):
                incident[s, a] ^= var
    variables = types
    cells = 0
    forced_crossing = None
    for a, b, forced, signs, labels in pieces(E):
        cells += 1
        if forced and len(signs) == 2:
            forced_crossing = labels
            # Keep an overestimate of connectivity for the other checks.
            forced, signs = False, set()
        if forced and not signs:
            variables += 1
            inside = 1 << variables
        for s in (-1, 1):
            if signs and s not in signs:
                continue
            graph[s][a].add(b)
            graph[s][b].add(a)
            if not forced:
                variables += 1
                value = 1 << variables
            elif signs:
                value = 1
            else:
                value = inside if s == 1 else inside ^ 1
            incident[s, a] ^= value
            incident[s, b] ^= value
    sweep = {s: components(graph[s], roots, n) for s in (1, -1)}
    balance = consistent(list(parity.values())+list(incident.values()))
    obstruction = forced_crossing is not None or not all(sweep.values()) or not balance
    return dict(vertices=n, candidate_types=types, interval_records=cells,
                inside_span_contains_full_walk=sweep[1],
                outside_span_contains_full_walk=sweep[-1],
                joint_parity_consistent=balance,
                forced_crossing_edges=forced_crossing,
                conclusion="collapse excluded" if obstruction else "inconclusive")


def fan_certificate():
    """Verify the exterior triple lists in Section 8 with rational bounds."""
    from math import factorial
    def trigonometric(q, d, n):
        return sum((-1)**j*q**(2*j+d)/factorial(2*j+d) for j in range(n))

    def direction(i, deg):
        lo = F(abs(deg)*3141592653589793, 180*10**15)
        hi = lo + F(abs(deg), 180*10**15)
        a = trigonometric(lo, 1, 6) / trigonometric(lo, 0, 7)
        b = trigonometric(hi, 1, 7) / trigonometric(hi, 0, 6)
        if deg < 0:
            a, b = -b, -a
        m = 10**10
        rays = [(m, int(m*a)-1), (m, int(m*b)+1)]
        for j in range(i):
            rays = list(map(J, rays))
        return rays

    angular = [direction(i, e) for i, pair in enumerate(
        [(-6, 4), (-7, 5), (-8, 6), (-9, 7)]) for e in pair]
    integer = [[u] for u in [(100, -10), (103, 7), (12, 100), (3, 107),
                            (-100, 14), (-97, 7), (-16, -100), (3, -93)]]
    out = {}
    for name, fan in [('angular', angular), ('integer', integer)]:
        net = [0]*4
        strict = []
        wall = []
        directions = []
        reverse = []
        for i, j, k in product(range(8), repeat=3):
            if i == j == k:
                continue
            samples = []
            for P, X, Z in product(fan[i], fan[j], fan[k]):
                H = sub(P, J(P))
                col = scale(-1, J(X))
                d = cr(col, Z)
                m, n = cr(H, Z), cr(col, H)
                # d*y is affine separately in P,X,Z.
                dy = sub(add(scale(m, X), scale(n, Z)), scale(d, P))
                samples.append((d, m, n, dy))
            assert min(d for d, m, n, dy in samples) > 0 or max(
                d for d, m, n, dy in samples) < 0
            sign = 1 if samples[0][0] > 0 else -1
            if any(max(sign*r[t] for r in samples) < 0 for t in (1, 2)):
                continue
            assert min(min(sign*m, sign*n) for d, m, n, dy in samples) > 0
            Y = [scale(sign, r[3]) for r in samples]
            for gap in range(4):
                a, b = fan[2*gap:2*gap+2]
                left = [cr(u, y) for u, y in product(a, Y)]
                right = [cr(y, v) for y, v in product(Y, b)]
                if max(left) < 0 or max(right) < 0:
                    continue
                assert min(left) >= 0 and min(right) >= 0
                h = i//2
                bits = ''.join('V' if v % 2 else 'U' for v in (i, j, k))
                coeff = sign*(-1)**bits.count('U')
                label = str(h)+bits+('+' if coeff == 1 else '-')
                if min(left+right) == 0:
                    assert name == 'integer' and bits == 'VVV'
                    assert min(right) == 0 and min(left) > 0
                    assert gap == (h+2)%4 and coeff == -1
                    assert (j//2, k//2) == ((h+1)%4, (h+3)%4)
                    wall.append(label)
                    continue
                # The image ray is distinct from every other strict image ray
                # in this gap. Different gaps cannot intersect off their tips.
                for old_gap, other in directions:
                    if old_gap == gap:
                        tests = [cr(y, z) for y, z in product(Y, other)]
                        assert min(tests) > 0 or max(tests) < 0
                directions.append((gap, Y))
                if gap == h:
                    assert (j//2, k//2) == (h, h) and bits in ('UUV', 'VUV')
                    reverse.append(label)
                else:
                    assert gap == (h+2)%4
                    assert (j//2, k//2) == ((h+1)%4, (h+3)%4)
                    strict.append(label)
                    net[h] += coeff
        assert len(reverse) == 8
        assert (len(strict), len(wall), net) == (
            (12, 0, [1, -1, 1, -1]) if name == 'angular' else
            (10, 4, [-1, 2, -1, 2]))
        out[name] = dict(strict_positive=strict, strict_reverse=reverse,
                         outgoing_on_wall=wall, strict_net=net)
    return out


def self_test():
    U = [(100, -10), (12, 100), (-100, 14), (-16, -100)]
    V = [(103, 7), (3, 107), (-97, 7), (3, -93)]
    fan = sum([[(0, 0), scale(i+1, V[i]), scale(i+2, U[(i+1)%4])]
               for i in range(4)], [])
    double = [(0, 0), (-5, 3), (-4, -6), (0, 0), (12, 1), (19, -3),
              (20, 6), (12, 1), (5, 9)]
    reports = []
    for walk, types, records, outside in [
            (DEMO, 18, 52, True), (fan, 186, 486, False), (double, 36, 85, True)]:
        base = check(walk)
        assert base['candidate_types'] == types and base['interval_records'] == records
        assert not base['inside_span_contains_full_walk']
        assert base['outside_span_contains_full_walk'] == outside
        assert not base['joint_parity_consistent'] and base['forced_crossing_edges']
        for w in (walk[2:]+walk[:2], list(reversed(walk)),
                  [(-3*y+7, 3*x-1) for x, y in walk]):
            trial = check(w)
            for key in base:
                if key != 'forced_crossing_edges':
                    assert trial[key] == base[key]
        reports.append(base)
    return dict(exterior_lists=fan_certificate(), examples=reports)


DEMO = [(0, 0), (7, 1), (2, 5), (0, 0), (-6, 2), (-2, -7)]

if __name__ == '__main__':
    if sys.argv[1:] == ['--self-test']:
        if not __debug__:
            raise SystemExit("Run without -O to verify the assertions.")
        result = self_test()
    elif sys.argv[1:]:
        with open(sys.argv[1], encoding="utf-8") as f:
            result = check(json.load(f, parse_float=F))
    else:
        result = check(DEMO)
    print(json.dumps(result, indent=2))
```

[Return to the argument](#x-whole-curve-sweeps-and-the-graph-of-triangles) · [Calculation index](#computational-certificates) · [Reading routes](#reading-routes)

### Calculation 8. The simultaneous projections

The two reductions are evaluated separately. One leaves all exterior paths intact. The other joins 56 pairs. The integer lift test uses an exact left inverse and an exhaustive list of possible face windings.

```python
"""NP5 XI, paired projections at the angular junction.

Python 3.10+, standard library. Run with assertions enabled. All comparisons
use rational inequalities, including ray order. No remote polygon is sampled.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import factorial, lcm
from typing import NamedTuple


def J(u):
    return -u[1], u[0]


def cross(a, b):
    return a[0]*b[1]-a[1]*b[0]


def minus(a, b):
    return a[0]-b[0], a[1]-b[1]


def trig(x, k, n):
    return sum((-1)**i*x**(2*i+k)/factorial(2*i+k) for i in range(n))


def ray(i, deg):
    # Enclose the tangent of the small offset from a cardinal direction.
    a = F(abs(deg)*3141592653589793, 180*10**15)
    b = a + F(abs(deg), 180*10**15)
    lo = trig(a, 1, 6)/trig(a, 0, 7)
    hi = trig(b, 1, 7)/trig(b, 0, 6)
    if deg < 0:
        lo, hi = -hi, -lo
    m = 10**12
    R = [(m, int(m*lo)-1), (m, int(m*hi)+1)]
    for _ in range(i):
        R = list(map(J, R))
    return R


RAYS = [ray(i, a) for i, pair in enumerate(
         [(-6, 4), (-7, 5), (-8, 6), (-9, 7)]) for a in pair]


class End(NamedTuple):
    name: str
    visits: tuple
    order: tuple
    positive: bool
    exterior: bool
    sign: int
    bounds: tuple


def ends():
    images = []
    for i, j, k in product(range(8), repeat=3):
        if i == j == k:
            continue
        rows = []
        for p, x, z in product(RAYS[i], RAYS[j], RAYS[k]):
            c = minus((0, 0), J(x))
            h = minus(p, J(p))
            d, m, n = cross(c, z), cross(h, z), cross(c, h)
            y = tuple(m*v+n*w-d*u for u, v, w in zip(p, x, z))
            rows.append((d, m, n, y))
        sign = 1 if rows[0][0] > 0 else -1
        assert all(sign*d > 0 for d, m, n, y in rows)
        if any(max(sign*r[t] for r in rows) < 0 for t in (1, 2)):
            continue
        assert all(min(sign*m, sign*n) > 0 for d, m, n, y in rows)
        gaps = []
        for g in range(4):
            left = [sign*cross(a, r[3]) for r, a in product(rows, RAYS[2*g])]
            right = [sign*cross(r[3], b) for r, b in product(rows, RAYS[2*g+1])]
            if max(left) < 0 or max(right) < 0:
                continue
            assert min(left+right) > 0
            gaps.append(g)
        assert len(gaps) <= 1
        # All three signed parameter coordinates share a positive denominator.
        v = (i, j, k)
        vs = tuple(a//2 for a in v)
        co = tuple(1 if a % 2 else -1 for a in v)
        bounds = tuple(tuple(sign*u*c for u, c in zip(r[:3], co)) for r in rows)
        for h, l in combinations(range(3), 2):
            if vs[h] == vs[l]:
                dif = [u[h]-u[l] for u in bounds]
                assert min(dif) > 0 or max(dif) < 0
        order = tuple(sorted(range(3), key=lambda h: (vs[h], bounds[0][h])))
        positive = (order[1]-order[0]) % 3 == 1
        name = ''.join(str(a//2)+'UV'[a % 2] for a in v)
        if gaps:
            g = gaps[0]
            t = vs[0]
            if positive:
                assert vs == (t, (t+1) % 4, (t+3) % 4) and g == (t+2) % 4
            else:
                assert vs == (t, t, t) and g == t and order == (1, 0, 2)
                assert (i % 2, j % 2, k % 2) in ((0, 0, 1), (1, 0, 1))
            box = [tuple(sign*a for a in r[3]) for r in rows]
            for h, B in images:
                if h == g:
                    w = [cross(x, y) for x, y in product(box, B)]
                    assert min(w) > 0 or max(w) < 0
            images.append((g, box))
        yield End(name, vs, order, positive, bool(gaps), sign*co[0]*co[1]*co[2], bounds)


def drawing(E, opposite):
    # CCW order starts just after the positive horizontal axis in full disks.
    # For a half-disk start at the CCW beginning of the appropriate half.
    groups = defaultdict(list)
    for h, e in enumerate(E):
        for strand, (a, b) in enumerate(
                [(1, 2), (2, 1)] if opposite else [(0, 1), (2, 0)]):
            i, j = e.visits[a], e.visits[b]
            box = [(u[a], u[b]) for u in e.bounds]
            side = 0
            if i == j:
                side = 1 if e.order.index(a) < e.order.index(b) else -1
            groups[i, j, side].append((2*h+strand, box))
    out = {}
    for node, darts in groups.items():
        rank = {a: 0 for a, _ in darts}
        for (a, A), (b, B) in combinations(darts, 2):
            if not node[2] and A[0][1]*B[0][1] < 0:
                first = A[0][1] > 0
            else:
                values = [cross(x, y) for x, y in product(A, B)]
                assert min(values) > 0 or max(values) < 0
                first = min(values) > 0
            rank[b if first else a] += 1
        assert sorted(rank.values()) == list(range(len(rank)))
        out[node] = sorted(rank, key=rank.get)
    return out


def simultaneous_reduction(E, keep_exterior=False):
    diagrams = [drawing(E, m) for m in (0, 1)]
    live = set(range(len(E)))
    pairs = []
    while True:
        neighbors = []
        for G in diagrams:
            D = defaultdict(set)
            for k, L in G.items():
                for a, b in zip(L, L[1:]+([] if k[2] else L[:1])):
                    D[a].add(b)
                    D[b].add(a)
            neighbors.append(D)
        def find():
            for a in sorted(live):
                if keep_exterior and E[a].exterior:
                    continue
                for b in sorted({v//2 for v in neighbors[0][2*a] if v % 2 == 0}):
                    if b == a or E[a][1:5] != E[b][1:5] or E[a].sign == E[b].sign:
                        continue
                    if all(2*b+j in D[2*a+j] for D in neighbors for j in (0, 1)):
                        return a, b
        hit = find()
        if hit is None:
            break
        pairs.append(hit)
        live -= set(hit)
        for G in diagrams:
            for key, L in G.items():
                G[key] = [v for v in L if v//2 in live]
    return sorted(live), pairs


def cycles(s):
    seen = set()
    out = []
    for i in range(len(s)):
        row = []
        while i not in seen:
            row.append(i)
            seen.add(i)
            i = s[i]
        if row:
            out.append(row)
    return out


def inspect(E, pairs, opposite):
    G = drawing(E, opposite)
    assert all(not k[2] for k in G)
    N = 2*len(E)
    t, q, u = [None]*N, [None]*N, [None]*N
    for L in G.values():
        for a, b in zip(L, L[1:]+L[:1]):
            t[a] = b
    for k, (i, j) in enumerate(pairs):
        for s in (0, 1):
            a, b = 2*i+s, 2*j+s
            q[a], q[b] = b, a
            u[a], u[b] = (k, 1), (k, -1)
    seen = set()
    comps = 0
    for i in range(N):
        if i in seen:
            continue
        comps += 1
        todo = [i]
        while todo:
            j = todo.pop()
            if j not in seen:
                seen.add(j)
                todo.extend((q[j], t[j]))
    faces = cycles([t[i] for i in q])
    twice_genus = 2*comps-len(G)+len(E)-len(faces)
    assert twice_genus >= 0 and twice_genus % 2 == 0
    matrix = []
    for face in faces:
        v = [0]*len(pairs)
        for a in face:
            i, sign = u[a]
            v[i] += sign
        matrix.append(tuple(v))
    return twice_genus//2, comps, matrix


def exterior(E):
    T = [r for r in E if r.exterior and r.positive]
    pos, neg = ([i for i, r in enumerate(T) if r.sign == k] for k in (1, -1))
    assert len(pos) == len(neg) == 6
    C = Counter()
    forced = None
    for seq in permutations(neg):
        pairs = list(zip(pos, seq))
        g, h = [inspect(T, pairs, m)[0] for m in (0, 1)]
        C[bool(g), bool(h)] += 1
        if g == h == 0:
            assert inspect(T, pairs, False)[1] == 1
            assert (2, 0) in pairs
            adj = drawing(T, False)
            for x, y in [(4, 0), (5, 1)]:
                assert any((x, y) in zip(v, v[1:]+v[:1]) for v in adj.values())
            F0 = {tuple(sorted((T[i].name, T[j].name))) for i, j in pairs}
            forced = F0 if forced is None else forced & F0
    assert C[False, False] == 16
    assert forced == {('0U1V3U', '0V1V3U')}
    print('Exterior (fails adjacent, fails opposite)', dict(C))
    print('Mandatory pair before splicing', sorted(forced))


def possible_lifts(H, residues):
    """Solve H*d = b with b zero or 4 times a difference of unit vectors."""
    n, m = len(residues), len(H)
    A = [[F(x) for x in row]+[F(i == j) for j in range(m)]
         for i, row in enumerate(H)]
    for j in range(n):
        k = next(i for i in range(j, m) if A[i][j])
        A[j], A[k] = A[k], A[j]
        A[j] = [z/A[j][j] for z in A[j]]
        for i in range(m):
            if i != j and A[i][j]:
                A[i] = [x-A[i][j]*y for x, y in zip(A[i], A[j])]
    # Integer left inverse R up to a common denominator.
    den = lcm(*(v.denominator for row in A[:n] for v in row[n:]))
    R = [[int(den*v) for v in row[n:]] for row in A[:n]]
    assert all(sum(r[k]*H[k][j] for k in range(m)) == den*(i == j)
               for i, r in enumerate(R) for j in range(n))
    for i, j in [(0, 0)]+list(permutations(range(m), 2)):
        t = [4*(r[i]-r[j]) for r in R]
        if any((x-den*y) % (4*den) for x, y in zip(t, residues)):
            continue
        d = tuple(x//den for x in t)
        if all(sum(x*y for x, y in zip(row, d)) == 4*((k == i)-(k == j))
               for k, row in enumerate(H)):
            yield d


def keep_all_exterior(E):
    live, splices = simultaneous_reduction(E, keep_exterior=True)
    assert len(splices) == 46 and all(not E[i].exterior for i, j in splices)
    U = [E[i] for i in live if E[i].exterior and not E[i].positive]
    assert len(U) == 8
    assert drawing(U, False) == {
        (i, i, -1): [4*i, 4*i+2, 4*i+1, 4*i+3] for i in range(4)}
    T = [E[i] for i in live if E[i].exterior and E[i].positive]
    T += [E[i] for i in live if not E[i].exterior]
    assert len(T) == 20 and all(e.positive for e in T)
    assert [e.name for e in T[12:]] == [
        '0U1U3U', '0V1U3U', '0V1V3V', '1U2V0V',
        '2U3U1U', '2U3V1U', '2V3V1V', '3V0V2U']
    assert all(e.visits[1:] == ((e.visits[0]+1) % 4, (e.visits[0]-1) % 4)
               for e in T)

    def choices(a, b):
        pos, neg = ([k for k in range(a, b) if T[k].sign == j] for j in (1, -1))
        assert len(pos) == len(neg)
        for order in permutations(neg):
            yield tuple(sorted(tuple(sorted(p)) for p in zip(pos, order)))

    total, seen = Counter(), set()
    for P in choices(0, 12):
        if any(inspect(T[:12], P, k)[0] for k in range(2)):
            continue
        for Q in choices(12, 20):
            pairs = P+Q
            g, c, H = inspect(T, pairs, False)
            if g or inspect(T, pairs, True)[0]:
                continue
            assert c == 1 and len(H) == 18
            u = [T[j].visits[0]-T[i].visits[0] for i, j in pairs]
            d, = list(possible_lifts(H, u))
            assert max(map(abs, d)) == 1
            starts = [[], []]
            for k, ((i, j), w) in enumerate(zip(pairs, d)):
                if w:
                    r = T[i if w > 0 else j]
                    s = r.visits[0]
                    starts[int(k >= 6)].append(s)
                    assert r.sign == (-1)**(s+int(k >= 6))
            a = min(starts[0])
            assert a in (0, 1)
            assert sorted(starts[0]) == [a, a+2]
            assert sorted(starts[1]) == [1-a, 3-a]
            seen.add(P)
            total[a] += 1
    print('Keeping all original exterior paths', len(seen), 'exterior matchings,',
          dict(total), 'joint matchings by starting parity')
    assert len(seen) == 12 and total == {0: 10, 1: 10}


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O.')
    E = list(ends())
    print('Ray ends', len(E))
    assert len(E) == 120
    assert Counter((r.positive, r.exterior) for r in E) == {
        (True, True): 12, (True, False): 76, (False, True): 8, (False, False): 24}
    exterior(E)
    keep_all_exterior(E)
    live, splices = simultaneous_reduction(E)
    print('Splices', len(splices))
    print('Remaining', [(i, E[i].name, E[i].exterior, E[i].sign) for i in live])
    assert live == [22, 25, 41, 56, 88, 89, 109, 110]
    T = [E[i] for i in (22, 56, 88, 110, 25, 41, 89, 109)]
    for n, r in enumerate(T):
        i = n % 4
        assert r.visits == (i, (i+1) % 4, (i+3) % 4)
        assert r.positive and r.exterior == (n < 4)
        assert r.sign == (-1)**(i+n//4)
    for m in (0, 1):
        print(('Adjacent', 'Opposite')[m], drawing(T, m))
    for a, b in product((0, 1), repeat=2):
        pairs = [(base+i, base+(i+1) % 4)
                 for base, v in ((0, a), (4, b)) for i in (v, v+2)]
        g, c, H = inspect(T, pairs, False)
        h, d, K = inspect(T, pairs, True)
        print('Forward starts, genera', (a, b), (g, h))
        assert c == 1 and g == int(a == b) and h == 0
        if a != b:
            assert d == 1
            A = [(2, 2, 0, 0), (0, 0, -2, -2),
                 (-1, 0, 1, 0), (-1, 0, 0, 1), (0, -1, 1, 0), (0, -1, 0, 1)]
            assert Counter(H) == Counter(tuple((-1)**a*x for x in row) for row in A)
            B = [(1, -1, 0, 0), (0, 0, 1, -1), (1, 1, 1, 1)]
            assert Counter(K) == Counter(tuple(t*x for x in row) for row in B for t in (1, -1))
    print("All checks passed.")
```

[Return to the argument](#xi-simultaneous-intersections-in-two-annuli) · [Calculation index](#computational-certificates) · [Reading routes](#reading-routes)

### Calculation 9. Two tests of the signed size weights

An additional illustration prepared for this collection. The two rows of each output give squared side, sign and four supporting edge indices. The code uses exact rational arithmetic.

```python
from fractions import Fraction as F
from itertools import product, permutations

trials = [
   ([(-6,-2),(0,-9),(3,14)],[(10,-4),(10,5),(5,-1)]),
   ([(3,-14),(-2,20),(-3,5)],[(4,-5),(12,-1),(7,3)])]

def column(i,v):
    a,b=v
    return [(a,b,-b,a),(-a,-b,-a,-b),(a,b,b,-a),(-a,-b,a,b)][i]

def det(C):
    result=0
    for p in permutations(range(4)):
        w=(-1)**sum(x>y for k,x in enumerate(p) for y in p[k+1:])
        for j in range(4):
            w*=C[j][p[j]]
        result+=w
    return result

def sub(u,v):
    return tuple(a-b for a,b in zip(u,v))

for A,B in trials:
    rows=[]
    for inds in product(range(3),repeat=4):
        lines=list(zip([A,A,B,B],inds))
        a=[T[j] for T,j in lines]
        v=[sub(T[(j+1)%3],T[j]) for T,j in lines]
        C=[column(i,w) for i,w in enumerate(v)]
        r=[-sum(t) for t in zip(*(column(i,w) for i,w in enumerate(a)))]
        d=det(C)
        assert d
        t=[F(det(C[:i]+[r]+C[i+1:]),d) for i in range(4)]
        if min(t)<0 or max(t)>1:
            continue
        assert min(t)>0 and max(t)<1
        q=[tuple(x+c*y for x,y in zip(b,z)) for b,c,z in zip(a,t,v)]
        rows.append((sum(x*x for x in sub(q[0],q[1])),1 if d>0 else -1,inds))
    print(sorted(rows))
```

[Return to the argument](#trials-and-limits) · [Calculation index](#computational-certificates) · [Reading routes](#reading-routes)
