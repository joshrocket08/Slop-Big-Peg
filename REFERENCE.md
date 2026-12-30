# Archive lookup reference

[peg.py](peg.py) is a local utility for the original research files. Paths are relative to this repository. A literal `!` marks an archive boundary or an embedded PDF attachment. Quotation marks protect spaces and special characters in shell examples.

## Search and retrieval

`find` matches every term against names and metadata, ignoring case. Default output contains one matching path per file digest. The `--all` option includes repeated copies. The `--json` option includes metadata such as section bookmarks, Markdown headings and Python symbols where available. The index covers selected metadata rather than full document text.

`get` reads a single indexed path and verifies the bytes. Its default destination is standard output. The `-o` option writes to a new file and refuses to overwrite an existing one.

```sh
python3 peg.py find nonagon failure_audit
python3 peg.py find 'notes/rhombic/'
python3 peg.py get notes/rhombic/README.md
python3 peg.py find --all tl1_escape10_certificate.py
python3 peg.py find --json 'inscribed-squares-by-length-and-cyclic-order.pdf'
python3 peg.py find --json 'locally-lipschitz-square-multiplicities.pdf'
python3 peg.py find --json 'chord-arc-square-multiplicities.pdf'
python3 peg.py find --json 'rectifiable-square-multiplicities.pdf'
python3 peg.py get 'archives/planar-complete.zip!Big_Peg_Selective_Research_Atlas(4)/START_HERE.md'
python3 peg.py get 'dimensions/4d-companion.zip!README.md'
python3 peg.py get 'papers/grafting-composition-symmetry.pdf!junction_networks.zip' -o junctions.zip
```

## Integrity and split files

`verify` checks all 75 source entries against the stored digests. The deeper check includes ZIP contents and PDF attachments. Only the PDF attachment feature and the deeper check need PyMuPDF. Other lookups use the Python standard library.

```sh
python3 peg.py verify
python3 peg.py verify --deep
python3 peg.py get dimensions/4d-companion.zip -o 4d-companion.zip
```

The logical path `dimensions/4d-companion.zip` resolves to the two parts in manifest order. The reconstructed archive contains 29,967,553 bytes. [SHA256SUMS](SHA256SUMS) covers physical repository files other than itself.
