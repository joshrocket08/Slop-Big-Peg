# Weak rhombic Big Peg

[Geometric families](#geometric-families) · [Compact limits](#compact-limits) · [Matched excursions](#matched-excursions) · [Mirror axes](#mirror-axes) · [Quotient walks](#quotient-walks)

If a Jordan curve $\Gamma$ encloses a disk of radius $r$, must it inscribe a rhombus of area at least $c r^2$ for some absolute $c>0$? Write $M(\Gamma)$ for the supremum of the areas. The four vertices may occur in any order on $\Gamma$, and the sides may leave the domain.

**The general question remains open.** Even with $\operatorname{diam}(\Gamma)\le Dr$, a bound $M(\Gamma)\ge c_Dr^2$ for every fixed $D$ remains open. These are research drafts. The statements below summarize what the drafts argue under their stated hypotheses. The collection has not been independently verified as a whole.

For the original problem and earlier results, see [Chapters A–Z](../rhombic-big-peg.md), especially [P](../rhombic-big-peg.md#ch-p) on a disk centered at a star center, [Q](../rhombic-big-peg.md#ch-q) on connected parallel sections and [Z](../rhombic-big-peg.md#ch-z) on the open bounds.

**Related paper** · [The approximate rhombic Big Peg theorem with balanced diagonals](../../papers/balanced-diagonals-big-peg.pdf) (PDF, 21 pages)

## Geometric families

Start with the [polygon route](families/algebraic.md#tails) for a finite-complexity argument or the [star-shaped proof](families/star-shaped.md) for a geometric one. In both cases the diameter may be arbitrarily large compared with the disk.

| Question | Where to read |
| --- | --- |
| How does the bound depend on complexity? | [Algebraic curves and polygons](families/algebraic.md) gives a constant for each degree bound, covering every fixed semialgebraic family. Parts I–II give the shorter route for polygons with at most $N$ sides. Uniformity in $N$ remains open. |
| Can the disk be far from the star center? | [Star-shaped domains and polar arcs](families/star-shaped.md) allows different centers and gives an absolute positive constant. |
| Can the sections wind around a point? | [Connected circular sections](families/circular-sections.md) allows an arbitrary common center, even one outside the domain. |
| Can there be infinitely many radial excursions? | [Uniform polar petals](families/petals.md) allows countably many. The curve touches the enclosed circle, and on each excursion outside it the radius first increases and then decreases, allowing plateaus. [Polar comparisons](families/polar-tools.md) supplies the estimates. |
| Can the radial excursions branch? | [A bounded central part with outer excursions](families/radial-branches.md#7-a-central-part-with-several-radial-turns) treats a bounded trunk dividing into a fixed number of petals of unrestricted height. Its argument uses the earlier [two-petal](families/two-petals.md) and [finite-petal](families/finite-petals.md) proofs. |
| What if the curve keeps returning through a strip? | [Folded combs](families/folded-combs.md) gives a sufficient transverse pattern, examples with nested returns and a packing bound. |

## Compact limits

Normalize the enclosed disk to radius one. A **collapse** would have $M(\Gamma_i)\to0$. A diameter bound lets us pass to a compact Hausdorff limit $K$. A rhombus on $K$ alone need not persist on the approximating curves, so the proofs also track which parts of $K$ come from individual passages.

**Start with the [nine theorems on compact limits](compact/compact.md).** Together they require a compact counterexample sequence to have a straight segment in its limit. In the locally connected case, at least two distinct points must be approached by shrinking simple closed curves. The note also treats repeated arcs in uniform limits and the number of translated copies of a nonstraight continuum.

| Reference | Role in the arguments |
| --- | --- |
| [L · Straight segments and porosity](compact/limits.md) | Empty interior and holes of uniformly positive relative size, including for local limits of sequences with unbounded diameter. |
| [FG · Finite networks](compact/networks.md) | Compact limits that are finite topological graphs, with arbitrary Jordan arcs as edges. |
| [B · Infinitely many branches](compact/branching.md) | Finite-length limits with finitely many circuits, and a separate result allowing infinitely many circuits in the absence of straight segments. |
| [EP · Exceptional positions](compact/exceptional-positions.md) | Fixed vertices, genuine passages and the local graph arguments used in the compact proofs. |
| [C · Compact limits](compact/compact.md) | Free Lipschitz subarcs, straight traces, shrinking circuits and the [limiting walk W](compact/compact.md#nested). |
| [N · Continuation](compact/continuation.md) | From degree to connected families of placements. [Section 6](compact/continuation.md#charts) uses two midpoint charts. The [appendix](compact/continuation.md#local-order) records a partial result on local order. |
| [S · Straight traversals](compact/straight-traversals.md) | Uniqueness of interior visits on straight traversals. [Appendix G](compact/straight-traversals.md#appendix-g-generic-cuts-in-a-compact-limit) classifies families at the cuts. |
| [J · Junctions](compact/junctions.md) | Additional rays, repeated positions and countability at a split line. |

## Matched excursions

Two excursions based at the same point are matched if point reflection about that point carries one onto the other after monotone reparametrization, allowing reversal.

1. [Matching](matching/matching.md) studies this obstruction on the walk W of a locally connected limit. Read Parts I–IX before the angular argument.
2. [Sectors](matching/sectors.md) compares oscillating directions and reduces the separated case to a pair of reflected initial arcs.
3. [Reflected turns](matching/reflected-turns.md#descents) continues that argument. Return to Matching X–XIV for the cases in which the limiting directions exist.

## Mirror axes

At a cut, a positive family of rhombi can move between configurations supported on different lines. The question is whether these motions connect two boundary configurations that the degree argument requires to have opposite signs.

**Current gap.** The [one-axis result](mirrors/one-axis.md#the-one-axis-result) handles one mirror with its attachments after cutting out regions of degree zero. [Several axes](mirrors/several-axes.md) excludes [two simultaneous return excursions](mirrors/several-axes.md#exclusion-of-the-two-excursions) under the specified endpoint hypotheses and gives a [strict order along regular chains](mirrors/several-axes.md#a-strict-order-along-the-chain). The order excludes closed chains of that type. Compatibility at both ends of every allowed chain remains open.

The [roadmap](mirrors/one-axis.md#proof-roadmap) separates the proposed reductions from the arguments already written. The longer notes are divided at section boundaries and retain their original numbering.

| Citation in the text | First part | Continuation |
| --- | --- | --- |
| Steps | [Principal assignments and one mirror](mirrors/one-axis.md) | [A bounded number of axes](mirrors/several-axes.md) |
| O | [Attachments, §§1–60](mirrors/attachments.md) | [Switches and returns, §§61–126](mirrors/switches.md) |
| R | [Reflected passages, §§1–77](mirrors/passages.md) | [Endpoint comparisons, §§78–109](mirrors/endpoints.md) |
| V | [A vertical mirror at a center with two opposite rays](mirrors/vertical-center.md) | [Simultaneous lower ends, Appendix AC](mirrors/vertical-center.md#appendix-ac-a-switch-at-two-joint-lower-ends) |

## Quotient walks

For limits that fail to be locally connected, collapsing exceptional intervals can produce a better behaved space. One must still recover the actual planar positions at a collapsed visit. [Exceptional intervals and protected circuits](quotients/exceptional-intervals.md) studies individual visits. [Matched excursions in the quotient walk](quotients/matched-excursions.md) assumes the indicated matching and record hypotheses. Deriving those hypotheses in full generality remains open.

---

**Scope of this edition.** This collection brings together the main manuscripts and their longer companion arguments. A dagger (†) in a manuscript points to the title of a shorter working note cited there but omitted from this edition. Some arguments therefore require supplementary material. Section labels and equation numbers are local to each manuscript unless a companion is named.
