FYSA's 2D field solver calculates the capacitance and inductance of each trace cross-section by finite elements. Impedance, delay and coupling follow from these.

## Exact solutions for stripline

```case
title = "Thin stripline between two planes"
kind = "Formula"
reference = "Cohn's exact conformal-mapping solution. Strip width w, plane spacing b, gap s."
rows = [["Single, w/b = 0.5, Dk 4", "50.216 Ω", "50.186 Ω", "−0.06 %"], ["Single, w/b = 2, Dk 4", "19.290 Ω", "19.272 Ω", "−0.09 %"], ["Pair, even mode, s/b = 0.1", "75.581 Ω", "75.533 Ω", "−0.06 %"], ["Pair, odd mode, s/b = 0.1", "40.646 Ω", "40.606 Ω", "−0.10 %"]]
plain = "The error is within 0.10 % on all ten results. FYSA reads slightly low because a finite-element solution approaches the capacitance from above."
mesh = "Pair with w/b = 0.4 and Dk 3.5. Default tolerance 0.1 %."
source = "docs/validation.md"
```

## Published formulas for microstrip

```case
title = "Thin microstrip over a plane"
kind = "Formula"
reference = "Hammerstad and Jensen. Trace width w, height above the plane h."
rows = [["w/h = 0.5, Dk 4.3", "96.404 Ω", "96.300 Ω", "−0.11 %"], ["w/h = 1, Dk 4.3", "71.751 Ω", "71.654 Ω", "−0.14 %"], ["w/h = 2, Dk 4.3", "49.192 Ω", "49.083 Ω", "−0.22 %"], ["w/h = 5, Dk 10", "17.511 Ω", "17.454 Ω", "−0.32 %"]]
plain = "The last row is the largest impedance error of the twelve thin microstrip cases."
mesh = "Trace of negligible thickness."
source = "docs/validation.md"
```

```case
title = "Microstrip with copper thickness"
kind = "Formula"
reference = "Wheeler 1977, quoted to about 2 %. Copper thickness t."
rows = [["w/h = 1, t/h = 0.05", "69.970 Ω", "69.747 Ω", "−0.32 %"], ["w/h = 1, t/h = 0.2", "66.772 Ω", "66.354 Ω", "−0.63 %"], ["w/h = 0.5, t/h = 0.2", "86.762 Ω", "85.999 Ω", "−0.88 %"]]
plain = "FYSA is within 0.9 % of Wheeler on all five cases."
weak = "Hammerstad and Jensen's own thickness correction differs from FYSA by up to 3.5 % on this dielectric. The two published formulas disagree with each other. The field solvers below support FYSA's value."
mesh = "Dk 4.3."
source = "docs/validation.md"
```

## Independent field solvers

```case
title = "Board cross-sections against js-2d-fields and MMTL"
kind = "Independent code"
reference = "js-2d-fields, quasi-static finite differences, and MMTL, boundary elements. All on FR-4 with copper of normal thickness."
columns = ["Cross-section", "js-2d-fields", "MMTL", "FYSA"]
rows = [["Microstrip, 0.30 mm on 0.16 mm", "50.11 Ω", "50.00 Ω", "49.91 Ω"], ["Microstrip, 0.15 mm on 0.10 mm", "53.96 Ω", "53.95 Ω", "53.76 Ω"], ["The same under soldermask", "51.21 Ω", "Not run", "50.99 Ω"], ["Centred stripline, 0.15 mm", "52.22 Ω", "52.56 Ω", "52.26 Ω"], ["Offset stripline, two materials", "46.92 Ω", "47.19 Ω", "46.92 Ω"], ["Microstrip pair, odd mode", "46.97 Ω", "47.00 Ω", "46.96 Ω"], ["Stripline pair, odd mode", "44.59 Ω", "44.62 Ω", "44.63 Ω"]]
plain = "FYSA is within 0.5 % of js-2d-fields and 0.6 % of MMTL. The two references differ from each other by up to 0.7 %, so these differences do not show which program is nearer the true value."
weak = "Soldermask is modelled as a layer of even thickness that follows the copper. The shape on a finished board depends on the mask process. MMTL was not run with this shape."
mesh = "Default tolerance."
source = "docs/validation-crosscheck.md"
```

Effective Dk is between 0.6 % low and 0.7 % high on the same cross-sections. For the microstrip pair, the inductive coupling coefficient is 0.1688. MMTL gives 0.1690 and js-2d-fields 0.1723.

## Accuracy shown in FYSA

FYSA displays a typical accuracy beside each impedance: ±0.5 % for stripline and ±1 % for outer-layer traces, both derived from the comparisons with formulas. When the design does not state the Dk, it widens the figure by 5 %. The figure describes the solver. Etching, laminate and plating tolerances on a finished board are usually larger.

These are low-frequency values, which the **Impedance** tab also shows. Simulations add [microstrip dispersion](../measured/) and, for a single trace, the ground copper poured beside it. **Along the path** on the **Impedance** tab includes that copper too. The table does not.
