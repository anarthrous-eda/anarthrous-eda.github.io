Voltage drop is what most people use FYPA for. Start with a case you can check yourself, then see how it does on shapes that are harder.

## A proof you can redo with a calculator

The Altium Sandbox is an example board that comes with FYPA. Two of its copper strips are 1 mm wide. One is 100 mm long and the other 50 mm. Each carries 1 A.

![Two strips of the same width and different length. Lengths are to scale. Widths are drawn ten times too large.](fig:strips)

1. **Find the resistance of one square.** The copper is 35.56 µm thick and conducts 5.95 × 10⁷ S/m. One square is `1 / (5.95 × 10⁷ × 35.56 × 10⁻⁶)` = **0.47263 mΩ**.
2. **Count the extra squares.** The long strip has 100 squares and the short one 50. The difference is **50 squares**.
3. **Multiply.** 50 × 0.47263 mΩ × 1 A = **23.63 mV**.
4. **Compare with FYPA.** It gives 47.1183 mV and 23.4868 mV. The difference is **23.6315 mV**. By hand, with more digits, it is also 23.6315 mV.

Why subtract? The current enters each strip through a small round pad, which shorts out a little of the length. On its own the long strip reads 47.1183 mV against 47.2630 mV for a plain `R = Rs × L / W`, 0.31 % low. Both strips have the same ends, so the subtraction removes that effect.

You can read these voltages yourself: see [check it yourself](../check-it-yourself/).

## Traces and bends

```case
title = "Narrow straight trace"
figure = "strip"
alt = "A straight copper strip with a contact across each end."
kind = "Formula"
reference = "`R = Rs × L / W`. The trace is 0.15 mm wide and 18 mm long, in 1 oz copper."
rows = [["Resistance", "57.6230 mΩ", "57.6518 mΩ", "+0.05 %"]]
plain = "The worst of three straight traces is out by one part in two thousand."
mesh = "Default mesh."
source = "docs/validation.md#traces"
```

```case
title = "Right-angle bend"
figure = "bend"
alt = "A strip that turns a square corner. A dot marks the inside corner."
kind = "Formula"
reference = "A corner counts as 0.5587 squares, from conformal mapping. The trace is 1 mm wide."
rows = [["Default mesh", "11.3127 mΩ", "11.3003 mΩ", "-0.11 %"], ["0.1 mm mesh", "11.3127 mΩ", "11.3124 mΩ", "-0.00 %"]]
plain = "The corner is the hard part. Smaller triangles bring FYPA closer to the right answer, as they should."
mesh = "Two meshes, as shown."
source = "docs/validation.md#traces"
```

## Planes

```case
title = "Two pads on a round plane"
figure = "disc"
alt = "A round copper plane with two small pads. Current lines spread between them."
kind = "Formula"
reference = "The method of images, for a plane 50 mm across."
rows = [["Default mesh", "0.6132 mΩ", "0.6102 mΩ", "-0.49 %"], ["0.2 mm mesh", "0.6132 mΩ", "0.6123 mΩ", "-0.14 %"]]
plain = "You cannot count squares on a plane. FYPA still finds how the current spreads."
mesh = "Two meshes, as shown."
source = "docs/validation.md#planes-and-vias"
```

```case
title = "Trefethen's L shape"
figure = "lshape"
alt = "An L-shaped sheet with contacts on the ends of its two arms."
kind = "Published value"
reference = "L. N. Trefethen, ZAMP 35 (1984) 692-704, gives this resistance to 12 places."
rows = [["Default mesh", "4.5587 squares", "4.5442 squares", "-0.32 %"], ["0.15 mm mesh", "4.5587 squares", "4.5616 squares", "+0.06 %"]]
plain = "The answer comes from a mathematics journal. The worst of its three shapes that were tried is 0.40 % out."
mesh = "Two meshes, as shown."
source = "docs/validation.md#voltage-on-shapes-with-published-answers"
```

```case
title = "Van der Pauw's square"
figure = "vdp"
alt = "A square sheet with 1 A between its two lower corners. The voltage is read between the upper two."
kind = "Published value"
reference = "Van der Pauw's theorem (1958): the voltage is `Rs × ln 2 / π`, for a square of any size. Drawn on the Altium Sandbox."
rows = [["Voltage at 1 A", "0.10428 mV", "0.10416 mV", "-0.11 %"]]
plain = "Laboratories measure thin films this way. It is a second check for your calculator: 0.47263 × 0.6931 / 3.1416."
mesh = "Default mesh."
source = "docs/validation.md#the-sandbox-example-design"
```

## Shapes with no formula

For these, the same copper was solved in FEMM, a separate finite element program. FEMM uses the same type of triangle and the same mesh generator as FYPA. It is an independent program, but not an independent method.

```case
title = "Neck in a wide strip"
figure = "neck"
alt = "A 10 mm strip that narrows to 2 mm for 5 mm. Dots mark the four sharp inside corners."
kind = "Independent code"
reference = "FEMM on the same outline."
rows = [["Default mesh", "5.28507 squares", "5.21615 squares", "-1.30 %"], ["0.15 mm mesh", "5.28507 squares", "5.27964 squares", "-0.10 %"]]
plain = "FYPA shows slightly too little drop. The error is at the four sharp corners, and a finer mesh removes most of it."
mesh = "Two meshes, as shown."
source = "docs/validation.md#shapes-with-no-formula-against-femm"
```

```case
title = "Thermal relief"
figure = "relief"
alt = "A pad joined to a plane by four narrow spokes across a gap."
kind = "Independent code"
reference = "FEMM on the same outline: a 2 mm pad, four 0.5 mm spokes and a 0.5 mm gap."
rows = [["Default mesh", "1.77833 squares", "1.75349 squares", "-1.40 %"], ["0.15 mm mesh", "1.77833 squares", "1.76666 squares", "-0.66 %"]]
plain = "Again a little low. The current in each spoke is within 0.67 % at the default mesh."
mesh = "Two meshes, as shown."
source = "docs/validation.md#shapes-with-no-formula-against-femm"
```

```case
title = "Hatched pour"
figure = "hatch"
alt = "A strip of square copper hatch between two solid ends."
kind = "Independent code"
reference = "FEMM on the same outline."
rows = [["Default mesh", "5.25845 squares", "5.20228 squares", "-1.07 %"], ["0.15 mm mesh", "5.25845 squares", "5.18856 squares", "-1.33 %"]]
plain = "This comparison found a fault. FYPA once read this shape 12.6 % low, because its triangles were too large for the thin tracks. It now refines them."
weak = "A mesh set by hand to 0.1 mm still reads 2.83 % low."
mesh = "Two meshes, as shown."
source = "docs/validation.md#shapes-with-no-formula-against-femm"
```

## Where voltage is weakest

```case
title = "Two pads 1 mm apart"
figure = "twopads"
alt = "Two round pads with a gap between them that is less than two triangles wide."
kind = "Formula"
reference = "Exact for two round pads on a wide plane. Half-ounce copper, centres 70 mil apart."
rows = [["Default mesh", "0.5234 mΩ", "0.5113 mΩ", "-2.30 %"], ["0.15 mm mesh", "0.5234 mΩ", "0.5221 mΩ", "-0.24 %"]]
plain = "The gap is narrower than two triangles, so the mesh is too coarse there. Use a finer mesh if a small gap matters."
weak = "Outside the 1 % that other planes reach. It has a 3 % pass mark at the default mesh."
mesh = "Two meshes, as shown."
source = "docs/validation.md#voltage-on-shapes-with-published-answers"
```

```case
title = "The same pads, measured"
kind = "Published measurement"
reference = "I. Novak, DesignCon 2000, measured this plane at 0.52 mΩ with a network analyser. The plane's size is not given, so the pass mark is 5 %."
rows = [["Default mesh", "0.5200 mΩ", "0.5113 mΩ", "-1.67 %"], ["0.15 mm mesh", "0.5200 mΩ", "0.5221 mΩ", "+0.41 %"]]
plain = "This is the only measured value on these pages. It is one resistance, from someone else's bench."
mesh = "Two meshes, as shown."
source = "docs/validation.md#voltage-on-shapes-with-published-answers"
```

```case
title = "Beside the edge of a contact"
figure = "motz"
alt = "A rectangle with half of its lower edge held at 0 and its right side at 500. A dot marks the end of the contact."
kind = "Published value"
reference = "The Motz problem, a standard test for this type of solver. The potential is read 0.05 units from the end of the contact."
rows = [["Default mesh", "92.1298", "88.4311", "-4.01 %"], ["0.15 mm mesh", "92.1298", "90.3431", "-1.94 %"]]
plain = "Right beside the end of a pad the voltage changes very quickly. The error is much smaller further away: 0.88 % at 0.25 units."
weak = "The largest voltage error found against a formula or a published value."
mesh = "Two meshes, as shown."
source = "docs/validation.md#voltage-on-shapes-with-published-answers"
```
