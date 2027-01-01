# Slop Big Peg

A reading guide to the Big Peg disproof, its extensions and the investigations behind them. The original question concerns **size**. A polygon can enclose a unit disk while its largest inscribed square becomes arbitrarily small. Throughout the planar work, inscription means that all four vertices lie on the boundary. The sides may leave the enclosed region.

## Papers and versions

| Subject | Location and scope |
| --- | --- |
| Big Peg disproof | [Master version, 32 pages](papers/squares-crosspolytopes-master-32p.pdf), §2 and Appendix A. A simple 16-gon enclosing a unit disk has exactly one square, of side $160\sqrt{2}/T$ for $T\ge100$. The paper also covers analytic boundaries and higher-dimensional crosspolytopes. |
| Earlier version | The [18-page paper](papers/squares-crosspolytopes-18p.pdf) labels the near-square rectangle question 2.2. The Master version adds the grid polygon result as Corollary 2.2 and moves the question to 2.3. |
| Square multiplicities | [Inscribed square multiplicities by side length and cyclic order, 33 pages](papers/inscribed-squares-by-length-and-cyclic-order.pdf). Theorem 1.1 characterizes which counts a smooth Jordan curve can realize simultaneously for all three cyclic orders at each side length. Corollary 10.1 recovers the total count by length. Sections 11 and 12 cover insertion on a free arc and an obstruction for regular crosspolytopes. |
| Locally Lipschitz curves | [Square multiplicities on locally Lipschitz Jordan curves, 23 pages](papers/locally-lipschitz-square-multiplicities.pdf). Theorem 1.1 characterizes multiplicities when side lengths can tend to zero. The additional condition is a uniform bound on $b/a$ over all intervals $[a,b]$ of multiplicity one. Lemma 2.1 gives the sharp bound $(L^2-1)/(2L)$ for a connected family on an $L$-Lipschitz graph. |
| Chord–arc curves | [Square multiplicities on chord-arc Jordan curves, 24 pages](papers/chord-arc-square-multiplicities.pdf). Theorem 1.1 gives the chord–arc criterion. Under the compactness and descriptive set conditions, the sole exception is one square of each side in $(0,b]$ and no others. Corollary 4.2 shows that adding one square at the maximum suffices. |
| Rectifiable curves | [Square multiplicities on rectifiable Jordan curves, 5 pages](papers/rectifiable-square-multiplicities.pdf). Theorem 1.1 gives the same criterion as for chord–arc curves. Proposition 4.1 proves that the action is constant along any continuous arc of distinct inscribed squares, even when the vertices reverse direction infinitely often. |
| Topological realization | [Topological realization of inscribed squares, 15 pages](papers/topological-realization-of-inscribed-squares.pdf). Theorem A gives sufficient conditions for prescribing the topology of the square space together with side lengths and the cyclic order of the vertices. Section 5 covers zero-dimensional spaces and prescribed fibers. Section 8 asks whether the summability hypothesis can be removed. |
| Grafting and symmetry | [Grafting, Composition, and Symmetry](papers/grafting-composition-symmetry.pdf) develops polygonal building blocks, junctions, infinite assemblies and Hausdorff limits. Its 14 attachments include the TL collection, junction networks, symmetry experiments and windmill code. |

## Polygon families and certificates

Here $M$ is the largest inscribed square side and $r$ is the inradius. The [replay log](REPLAY.md) records ten certificate runs. The two sharpness examples concern different denominators.

| Family | Source and result |
| --- | --- |
| 10 vertices | [Coordinates and logs](certificates/10-vertices.zip) · [certificate](certificates/tl1_escape10_certificate.py) · [interval](certificates/tl1_escape_explicit_interval.py). Two vertices diverge while a radius-$8/5$ disk stays inside. The certificate scales coordinates by $t$ and covers $0<t\le1/1000$. |
| 12 vertices | [Coordinates and logs](certificates/12-vertices.zip) · [certificate](certificates/big_peg_12_certificate.py). All three lobes stay bounded. The same disk fits for sufficiently small positive $t$. |
| 16 and 17 vertices | [Three families](certificates/big_peg_16_17_certificate.py). A and B give different velocities on the same 17-vertex graph. C removes an inner bend. |
| Near-convex windmill | [Structural proof](papers/windmill-proof.pdf), Theorem 1 · [specific certificate](certificates/near_convex_windmill_certificate.py). The script scales coordinates by six. Its 16 surviving edge assignments describe a single square at the junctions for $0<\delta\le1/1000$. |
| 19 vertices | [Corrected proof](notes/19-sided-proof-corrected.md), §§3–6. A geometric classification of limiting squares is followed by exclusions using wall profiles and corner fans. |
| Perimetric escape | [TL1-11 script](certificates/perimetric_escape_certificate.py). Vertex 3 escapes at different rates. The recorded cases have $k=1,\ldots,5$. |
| Monotone sharpness | [Ten-vertex certificate](certificates/monotone_sharpness_certificate.py). The limiting ratio $M/r$ is $\sqrt{2}$. |
| Macroscopic separation | [C03 archive](certificates/c03-sharpness.zip). The 17-vertex family has $M/b_P(r/10)\to\sqrt{2}$ from above. The denominator measures separation of boundary pairs whose two connecting arcs each have diameter at least $r/10$. |

## Planar investigations

| Subject | Location and status in the archive |
| --- | --- |
| Near-square rectangles | [Planar notes](notes/planar-peg.md), §§14–25 on limits and §§26–29 on area transport. Collapse for a fixed interval of shapes remains open in these notes. |
| Rhombi | [Rhombus Corner](notes/rhombus-corner.md) develops the fixed-side argument. [Rhombic Big Peg](notes/rhombic-big-peg.md) includes Chapters A–Z. The 20 December 2026 edition gives proof drafts for the sharp bound at a star center (P) and a uniform bound for connected sections in one direction (Q). Chapter Z reviews the open unrestricted bounds. [Matching ZIP](investigations/rhombic-big-peg.zip). |
| Approximate rhombic Big Peg | [The approximate rhombic Big Peg theorem with balanced diagonals](papers/balanced-diagonals-big-peg.pdf) (21 pages). |
| Weak rhombic Big Peg | [Research notes and reading guide](notes/rhombic/README.md). Bounds for [polygons and algebraic curves](notes/rhombic/families/algebraic.md), [star-shaped domains](notes/rhombic/families/star-shaped.md), [circular sections](notes/rhombic/families/circular-sections.md) and [polar petals](notes/rhombic/families/petals.md), followed by [compact limits](notes/rhombic/compact/compact.md) and [mirror axes](notes/rhombic/README.md#mirror-axes). The bounded-diameter and unrestricted questions remain open. |
| Singular junctions | [NP5](notes/np5-singular-junction.md), especially “What is still missing” and XI. Anchor counts, torus arguments and simultaneous projections give partial exclusions. The general junction conjecture remains open here. [Original ZIP](investigations/np5-singular-junction.zip). |
| Edge and angle constraints | [Angle regularity](investigations/angle-regular.zip) treats Windmill32 and TL1-14 with different cutoffs. [Equilateral](investigations/equilateral.zip) develops an equal-edge refinement, compressed coordinates and kernel checks. |
| Inradius and symmetry | [Inradial](investigations/inradial.zip) separates equality of polygon and hull inradii from the unresolved limiting ratio. [Symmetric](investigations/symmetric.zip) contains the two-port module, two 32-vertex constructions and a 68-vertex construction with both symmetries. |

## Higher dimensions

A regular crosspolytope of circumradius $R$ has edge length $\sqrt{2}R$. The 3D atlas usually reports edge lengths. The 4D results volume usually reports radii.

- [3D shell proof](papers/3d-paraboloidal-shell.pdf), p. 5, gives the polyhedral realization for octahedra. The [3D atlas](notes/3d-research-atlas.md) records the earlier searches. The [3D archive](dimensions/3d-atlas-and-proof.zip) includes LaTeX, OBJ meshes and numerical records.
- [4D results](papers/master-4d-results.pdf) collects reductions and obstructions. The [4D companion](papers/4d-research-companion.pdf) documents persistence counterexamples, unsuccessful designs and computational methods. The [optimized engine](dimensions/4d-optimized-engine.zip) covers witness verification and inradius bounds. The full companion archive spans [part 1](dimensions/4d-companion.zip.part1) and [part 2](dimensions/4d-companion.zip.part2). It also contains the global exclusion engine and replay logs.
- [Uniform notes](notes/uniform-peg.md), §11, concern angular tolerance of order $1/n^2$ in dimensions $n\ge3$. [Contact moments](papers/contact-moment-exclusion.pdf) concerns projected Parseval identities. [Contact isotropy](notes/contact-isotropy.md) treats weighted antipodal contacts. [Spectral selectors](notes/crosspolytope-spectra.md) discusses existence and partial results in dimension six.
- [Research companions](dimensions/research-companions.zip) contains four earlier papers on normal shells, anisotropy, localization and compactness, plus the angle, equilateral and inradial investigations.

## Collections and indexes

[Planar Complete](archives/planar-complete.zip) includes TL constructions, the nonagon searches, the selective atlas, Atlas III and successive monotone proof attempts. The nine-vertex failure records are in `06_Nonagon_Research/03_Failure_Audit` and `07_Exact_Merger`. These searches leave minimality unresolved.

[Collection](archives/collection.zip) contains Planar Complete, the 3D archive and related windmill, contact and higher-dimensional material. The [Master snapshot](archives/master-big-peg.zip) preserves all 15 files from [Master-Big-Peg at commit 063b0cd](https://github.com/joshrocket08/Master-Big-Peg/tree/063b0cd7b64f26f40eec85af45c3e8bf749805ff).

The [source manifest](sources.json) maps 79 source names to 76 distinct entries. Collection, Planar Peg Notes and Macroscopic Contact Isotropy each arrived twice. The [search index](index.jsonl) includes nested ZIP members and PDF attachments. The [lookup reference](REFERENCE.md) describes the index format and [archive utility](peg.py).

### Example lookups

These read-only examples show the nine-vertex failure records, every copy of the decagon script, the selective atlas introduction and the 4D companion overview. Each `!` separates an archive from a file inside it.

```sh
python3 peg.py find nonagon failure_audit
python3 peg.py find --all tl1_escape10_certificate.py
python3 peg.py get 'archives/planar-complete.zip!Big_Peg_Selective_Research_Atlas(4)/START_HERE.md'
python3 peg.py get 'dimensions/4d-companion.zip!README.md'
```
