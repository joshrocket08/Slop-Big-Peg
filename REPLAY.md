# Certificate replay

All ten commands below completed with exit status 0 using Python 3.12.16 with assertions enabled. The 16/17-vertex script used NumPy 2.3.5. These checks cover the named families and parameter ranges. They do not validate every argument in the archive or rerun the historical numerical searches.

Start in the repository root. Each section records the command and its standard output. The 10-vertex, 12-vertex and three C03 outputs match the supplied logs byte for byte.

### Tl1 escape10 certificate

```sh
python3 -B certificates/tl1_escape10_certificate.py
```

```text
Simple polygon, genuine corners: 10 nonadjacent pairs: 35
Exact disk: center (2,-2), radius 8/5 in actual polygon; winding +1.
Assignments: 2430 nonsingular: 2416 singular: 14
Feasible solutions/extreme-point tests: 27 actual side order <= 0: 0
Nonzero square solutions: [((1, 4, 7, 10), 2, (Fraction(-691, 2), Fraction(-665, 2)))]
10-VERTEX CERTIFICATE PASSED
```

### Tl1 escape explicit interval

```sh
python3 -B certificates/tl1_escape_explicit_interval.py
```

```text
Simple polygon, genuine corners: 10 nonadjacent pairs: 35
Exact disk: center (2,-2), radius 8/5 in actual polygon; winding +1.
Assignments: 2430 nonsingular: 2416 singular: 14
Feasible solutions/extreme-point tests: 27 actual side order <= 0: 0
Nonzero square solutions: [((1, 4, 7, 10), 2, (Fraction(-691, 2), Fraction(-665, 2)))]
Distinct polynomials recorded: 19377
T= 1/100 dominance: False
T= 1/1000 dominance: True
```

### Big peg 12 certificate

```sh
python3 -B certificates/big_peg_12_certificate.py
```

```text
Simple polygon, genuine corners: 12 nonadjacent pairs: 54
Limiting distance >= 2, winding number +1; eventual fixed disk of radius 8/5.
Assignments: 5082 nonsingular: 5044 singular: 38
Feasible solutions/extreme-point tests: 34 positive-limit squares: 0
Nonzero square solutions: [((1, 5, 8, 12), 1, (Fraction(-691, 2), Fraction(-665, 2)))]
CERTIFICATE PASSED
```

### Big peg 16 17 certificate

```sh
python3 -B certificates/big_peg_16_17_certificate.py
```

```text

A: no collapsed edges
nonzero square [ 1  5  9 17] power 1 side vector coefficient [-214. -212.] rank 4
tuples 20672 ranks 4..1 [20593, 79] feasible extreme points 35 large 0 remaining 0
unseparated [] bad adjacent []
Limiting distance >=2; winding number 1
Certificate passed.

B: same graph, other velocities
nonzero square [ 1  5  9 17] power 1 side vector coefficient [-412. -404.] rank 4
tuples 20672 ranks 4..1 [20516, 156] feasible extreme points 38 large 0 remaining 0
unseparated [] bad adjacent []
Limiting distance >=2; winding number 1
Certificate passed.

C: 16 vertices, removed inner bend and redundant subdivision
nonzero square [ 2  6 10 16] power 1 side vector coefficient [-738. -725.] rank 4
tuples 16200 ranks 4..1 [16085, 113, 2] feasible extreme points 33 large 0 remaining 0
unseparated [] bad adjacent []
Limiting distance >=2; winding number 1
Certificate passed.
```

### Near convex windmill certificate

```sh
python3 -B certificates/near_convex_windmill_certificate.py
```

```text
Simple and genuine corners
Fixed disk of radius 1 (unscaled) centered at (2,2)
Assignments 16200 singular 0 feasible 48 collapsed 32 junction squares 16
PASS on 0 < delta <= 1/1000
```

### Perimetric escape certificate

```sh
python3 -B certificates/perimetric_escape_certificate.py
```

```text
k= 1 slope preserved= True
Simple polygon, genuine corners: 11 nonadjacent pairs: 44
Exact disk: center (2,-2), radius 8/5 in actual polygon; winding +1.
Assignments: 3575 nonsingular: 3537 singular: 38
Feasible solutions/extreme-point tests: 32 actual side order <= 0: 0
Nonzero square solutions: [((1, 4, 7, 11), 2, (Fraction(-691, 2), Fraction(-665, 2)))]
Dominance interval: 0<t<=1/1000
Recorded polynomials: 26902
PASS
k= 2 slope preserved= True
Simple polygon, genuine corners: 11 nonadjacent pairs: 44
Exact disk: center (2,-2), radius 8/5 in actual polygon; winding +1.
Assignments: 3575 nonsingular: 3537 singular: 38
Feasible solutions/extreme-point tests: 32 actual side order <= 0: 0
Nonzero square solutions: [((1, 4, 7, 11), 3, (Fraction(-691, 2), Fraction(-665, 2)))]
Dominance interval: 0<t<=1/1000
Recorded polynomials: 26940
PASS
k= 3 slope preserved= True
Simple polygon, genuine corners: 11 nonadjacent pairs: 44
Exact disk: center (2,-2), radius 8/5 in actual polygon; winding +1.
Assignments: 3575 nonsingular: 3537 singular: 38
Feasible solutions/extreme-point tests: 32 actual side order <= 0: 0
Nonzero square solutions: [((1, 4, 7, 11), 4, (Fraction(-691, 2), Fraction(-665, 2)))]
Dominance interval: 0<t<=1/1000
Recorded polynomials: 26941
PASS
k= 4 slope preserved= True
Simple polygon, genuine corners: 11 nonadjacent pairs: 44
Exact disk: center (2,-2), radius 8/5 in actual polygon; winding +1.
Assignments: 3575 nonsingular: 3537 singular: 38
Feasible solutions/extreme-point tests: 32 actual side order <= 0: 0
Nonzero square solutions: [((1, 4, 7, 11), 5, (Fraction(-691, 2), Fraction(-665, 2)))]
Dominance interval: 0<t<=1/1000
Recorded polynomials: 26941
PASS
k= 5 slope preserved= True
Simple polygon, genuine corners: 11 nonadjacent pairs: 44
Exact disk: center (2,-2), radius 8/5 in actual polygon; winding +1.
Assignments: 3575 nonsingular: 3537 singular: 38
Feasible solutions/extreme-point tests: 32 actual side order <= 0: 0
Nonzero square solutions: [((1, 4, 7, 11), 6, (Fraction(-691, 2), Fraction(-665, 2)))]
Dominance interval: 0<t<=1/1000
Recorded polynomials: 26941
PASS
```

### Monotone sharpness certificate

```sh
python3 -B certificates/monotone_sharpness_certificate.py
```

```text
Simple and genuine corners
Strict horizontal monotonicity, nonconvexity, 4-70t <= r <= 4+20t
square (1, 3, 7, 9) limit squared 16 Q limit [['4', '0'], ['8', '0'], ['8', '4'], ['4', '4']]
square (1, 9, 9, 10) limit squared 16 Q limit [['4', '0'], ['4', '4'], ['0', '4'], ['0', '0']]
square (4, 5, 6, 8) limit squared 32 Q limit [['12', '-2'], ['16', '2'], ['12', '6'], ['8', '2']]
total 2430 singular 0 feasible 23 collapsed 20 limits {Fraction(16, 1): 2, Fraction(32, 1): 1}
M^2=32-68t+O(t^2); M/r -> sqrt(2). PASS on 0<t<=1/10000
```

## C03 archive

In a fresh temporary directory, extract `certificates/c03-sharpness.zip` and change into its `C03_sharpness` folder. Run the last three commands there so their local modules and family data are available.

### Verify family

```sh
python3 -B verify_family.py
```

```text
Simple polygon, genuine corners: 17 nonadjacent pairs: 119
Limiting separation >= 1 at threshold 1.3; boxes: 151
Qualifying chord of limiting length 1; both arc diameters >5
Assignment count, singular, feasible extremes: [20672, 0, 39]
(1, 7, 12, 17) (Fraction(-1, 1), Fraction(-1, 1)) 2
(5, 5, 8, 7) (Fraction(-1, 1), Fraction(0, 1)) 1
(5, 7, 7, 6) (Fraction(0, 1), Fraction(-1, 1)) 1
(10, 13, 13, 11) (Fraction(1, 1), Fraction(0, 1)) 1
(11, 13, 13, 12) (Fraction(1, 1), Fraction(0, 1)) 1
Exact limit M^2: 2
CERTIFIED: lim M/b = sqrt(2).
```

### Independent edge check

```sh
python3 -B independent_edge_check.py
```

```text
Assignments, feasible, identically zero, positive size: [20672, 39, 34, 5]
((1, 7, 12, 17), (Fraction(-1, 1), Fraction(-1, 1)), Fraction(2, 1))
((5, 5, 8, 7), (Fraction(-1, 1), Fraction(0, 1)), Fraction(1, 1))
((5, 7, 7, 6), (Fraction(0, 1), Fraction(-1, 1)), Fraction(1, 1))
((10, 13, 13, 11), (Fraction(1, 1), Fraction(0, 1)), Fraction(1, 1))
((11, 13, 13, 12), (Fraction(1, 1), Fraction(0, 1)), Fraction(1, 1))
Maximum limiting squared side length: 2
Independent edge-parameter audit PASSED
```

### Verify one sided

```sh
python3 -B verify_one_sided.py
```

```text
M^2 - 2 chord^2: positive leading coefficient of order 1. Ratio > sqrt(2) eventually.
A itself has a square of side > 27; exact squared side: 16999140610529307742453456035563933969/22771823274592134760000000000000000
One-sided convergence and endpoint discontinuity checks PASSED.
```
