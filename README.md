# Slop Big Peg

Private research archive for agents working on the Big Peg disproof and its extensions. Choose the row that matches your question. For a new search, check the earlier failure records before generating examples.

## Choose a source

| Task | Read first | What to extract |
| --- | --- | --- |
| Establish the polygonal disproof | [Master paper, 32 pages](papers/squares-crosspolytopes-master-32p.pdf), §2 and Appendix A | A simple 16-gon enclosing a unit disk has one boundary square of side $160\sqrt{2}/T$ for $T \ge 100$. The side tends to zero. Only the vertices must lie on the boundary. |
| Reproduce a small polygon | [10 vertices](certificates/10-vertices.zip) or [12 vertices](certificates/12-vertices.zip) | Both give a shrinking square with a fixed disk of radius $8/5$. Two vertices escape in the decagon. The dodecagon stays bounded. Read the local README for the unscaled coordinates. |
| Vary the geometry | [Windmill proof](papers/windmill-proof.pdf), Theorem 1 · [19-sided proof](notes/19-sided-proof-corrected.md), §§3–6 | The windmill uses a two-scale argument at four junctions. The 19-sided proof excludes limiting squares using profiles and corner fans. Each has its own parameters. |
| Count squares by side length | [Multiplicity theorem, 33 pages](papers/square-multiplicities-33p.pdf), §§1, 10–11 | Conditions for finite, countably infinite and continuum counts on smooth Jordan curves. See §11 for insertion on a square-free arc and pp. 32–33 for the obstruction in higher dimensions. |
| Compose or symmetrize families | [Grafting, Composition, and Symmetry](papers/grafting-composition-symmetry.pdf) | Read the argument for interactions between modules before reusing a local bound. The PDF embeds 13 ZIPs and a windmill script. |
| Investigate near-square rectangles | [Planar notes](notes/planar-peg.md), Status and §§26–29 · [uniform notes](notes/uniform-peg.md), §11 | The planar fixed-tolerance question remains open in these notes. The higher-dimensional construction allows an angular error on the order of $1/n^2$ for $n\ge3$. |
| Investigate rhombi or junctions | [Rhombic Big Peg](notes/rhombic-big-peg.md), K–O · [NP5](notes/np5-singular-junction.md), “What is still missing” and XI | Chapter N collects remaining rhombus cases. NP5 tracks anchor counts, two-disk obstructions and simultaneous projections. The general singular-junction problem remains open here. |
| Study 3D or 4D | [3D shell proof](papers/3d-paraboloidal-shell.pdf) · [4D results](papers/master-4d-results.pdf) · [4D companion](papers/4d-research-companion.pdf) | In 3D, see p. 5 for the polyhedral realization. For 4D, use the companion for failed designs and the results volume for reductions. Distinguish the history of specific searches from the general smooth theorem in the Master paper. |
| Change the contact conditions | [Contact moments](papers/contact-moment-exclusion.pdf), Theorem 1.1 · [isotropy](notes/contact-isotropy.md), Theorem 1.1 · [spectral selectors](notes/crosspolytope-spectra.md) | Separate projected Parseval identities, weighted antipodal contacts and existence of an inscription. The selector note gives partial results in dimension six. |

## Find a file without unpacking everything

Run these commands from the repository root. [peg.py](peg.py) searches paths, original filenames and indexed metadata, including PDF bookmarks, Markdown headings and Python symbols where available. Use a literal `!` to enter a ZIP or PDF attachment. Quote the entire path.

```sh
python3 peg.py find nonagon failure_audit
python3 peg.py find --all tl1_escape10_certificate.py
python3 peg.py find --json 'square-multiplicities-33p.pdf'
python3 peg.py get 'archives/planar-complete.zip!Big_Peg_Selective_Research_Atlas(4)/START_HERE.md'
python3 peg.py get 'dimensions/4d-companion.zip!README.md'
python3 peg.py get 'papers/grafting-composition-symmetry.pdf!junction_networks.zip' -o junctions.zip
```

Search matches every term, ignoring case. It shows one path per distinct file by default. Use `--all` to trace copies. Metadata search covers selected headings and symbols. For full text, use `rg` on the notes or `pdftotext -layout` on a paper. Reading PDF attachments and running `verify --deep` require PyMuPDF. Other archive operations use the Python standard library.

## Check a claim

1. State the class of curves or domains and the normalization. In the plane, $M$ usually denotes the largest square side and $r$ the inradius. The edge length of a regular crosspolytope with circumradius $R$ is $\sqrt{2}R$. Check which quantity the source bounds.
2. Identify the evidence. One large witness can reject a proposed counterexample. To bound every inscription, look for a geometric exclusion or a complete certificate covering singular assignments. Keep unsuccessful searches and proof attempts labeled as such.
3. Cite the path, theorem or section, parameter range and assumptions. If running code, record the command, environment and decisive output. Compare against [the replay log](REPLAY.md). Keep the supplied sources intact when deriving a new example.

### Certificates

Run with assertions enabled. The seven scripts in [certificates](certificates/) are directly executable. Only the 16/17-vertex script requires NumPy. The C03 archive has three additional checks with local imports.

| Entry point | Scope |
| --- | --- |
| [Decagon](certificates/tl1_escape10_certificate.py) · [interval](certificates/tl1_escape_explicit_interval.py) | TL1-10 uses coordinates scaled by $t$. The interval check establishes $0<t\le 1/1000$. |
| [Dodecagon](certificates/big_peg_12_certificate.py) | TL1 works for all sufficiently small positive $t$. Its certificate uses eventual polynomial signs. |
| [16/17 vertices](certificates/big_peg_16_17_certificate.py) | A and B vary velocities on a 17-vertex graph. C removes a bend and uses 16 vertices. |
| [Near-convex windmill](certificates/near_convex_windmill_certificate.py) | Coordinates are multiplied by six. The 16 surviving edge assignments describe one junction square. The check covers $0<\delta\le 1/1000$. |
| [Perimetric escape](certificates/perimetric_escape_certificate.py) | TL1-11 changes the escape rate of vertex 3. Default tests cover $k=1,\ldots,5$. |
| [Monotone sharpness](certificates/monotone_sharpness_certificate.py) | The ten-vertex family has $M/r\to\sqrt{2}$. See the limiting squared sides and first-order coefficient in the log. |
| [C03 sharpness](certificates/c03-sharpness.zip) | The 17-vertex family approaches $\sqrt{2}$ from above for $M/b_P(r/10)$. Here $b_P(s)$ measures separation of boundary pairs whose two arcs each have diameter at least $s$. This example gives an upper bound on the infimum. |

### Construction variants

| Package | Contents and limits |
| --- | --- |
| [Angle regularity](investigations/angle-regular.zip) | Windmill32 and TL1-14. Check the different angle ranges, scale conventions and parameter cutoffs. |
| [Equilateral](investigations/equilateral.zip) | Equal-edge refinement of the windmill, compressed coordinates, kernel checks and a square-size bound. |
| [Inradial](investigations/inradial.zip) | Radial crossing argument, catalogue, search logs and candidate arrays. Equality of polygon and hull inradii is obstructed. The limiting ratio question remains open in this investigation. |
| [Symmetric](investigations/symmetric.zip) | Two-port module, 32-vertex reflection and central examples, and a 68-vertex example with both symmetries. Read the seam argument alongside the coordinate checks. |
| [NP5 original](investigations/np5-singular-junction.zip) · [rhombic original](investigations/rhombic-big-peg.zip) | Single-file archives. Their Markdown is directly searchable in [notes](notes/). [Rhombus Corner](notes/rhombus-corner.md) preserves the earlier fixed-side argument. |

## Archive map and version choices

- [Planar Complete](archives/planar-complete.zip) contains the organized TL and nonagon research, the selective atlas, Atlas III, macroscopic monographs and successive monotone proof attempts. For failed nine-vertex searches, inspect `06_Nonagon_Research/03_Failure_Audit` and `07_Exact_Merger`. These records do not establish minimality.
- [Collection](archives/collection.zip) bundles Planar Complete, the 3D atlas, windmill, contact and higher-dimensional work. [3D archive](dimensions/3d-atlas-and-proof.zip) contains the [atlas](notes/3d-research-atlas.md), proof source, OBJ meshes and numerical history. [Research companions](dimensions/research-companions.zip) groups four earlier papers with the angle, equilateral and inradial studies.
- [4D engine](dimensions/4d-optimized-engine.zip) contains witness verification, inradius bounds and numerical sweeps. The larger companion also has the global exclusion engine under `01_Engines/peg4_certifier_v2`, experiments under `02_Experiments` and replay records under `04_Source_and_Audits`. Its original ZIP is stored in [part 1](dimensions/4d-companion.zip.part1) and [part 2](dimensions/4d-companion.zip.part2). The helper joins them automatically.
- The [18-page paper](papers/squares-crosspolytopes-18p.pdf) numbers the rectangle question 2.2. The [32-page Master version](papers/squares-crosspolytopes-master-32p.pdf) adds the grid polygon result in Corollary 2.2 and renumbers that question 2.3. The [Master archive](archives/master-big-peg.zip) preserves the full [public file tree](https://github.com/joshrocket08/Master-Big-Peg/tree/063b0cd7b64f26f40eec85af45c3e8bf749805ff) at that commit.
- The [32-page multiplicities file labeled “extended”](papers/square-multiplicities-extended-32p.pdf) ends after the relative realization discussion and references. Use the 33-page version for the additional crosspolytope argument.

## Integrity and provenance

[sources.json](sources.json) maps all 30 original upload names to 27 distinct contents, plus the Master snapshot and selected extracted files. The duplicate uploads were the Collection, Planar Peg Notes and Macroscopic Contact Isotropy. [index.jsonl](index.jsonl) records 5,746 paths across the 42 logical entries, including archive members and PDF attachments. Compare SHA-256 values to identify identical copies. Repeated copies carry no additional evidentiary weight.

```sh
python3 peg.py verify
python3 peg.py verify --deep
python3 peg.py get dimensions/4d-companion.zip -o 4d-companion.zip
```

The last command restores the original 29,967,553-byte ZIP in a new file. Keep private research and derived material in this repository unless explicitly authorized to publish it.
