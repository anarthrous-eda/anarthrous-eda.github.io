AC results come in three parts: the planes, the network of capacitors, and the inductance of each capacitor's connection to the planes. The first two are close. The third has the largest errors, though most are now small.

## A pair of planes

A power plane over a ground plane behaves like a shallow box that rings at certain frequencies. For a rectangle there is an exact formula. This one is 100 × 60 mm with 0.1 mm of FR-4 between the planes.

![Impedance between two points on the planes, 600 frequencies from 1 MHz to 2 GHz. The two curves differ by at most 3.5 %, mostly at the sharp dips.](fig:cavity-chart)

```case
title = "Where the planes ring"
kind = "Formula"
reference = "`f = c / (2√εr) × √((m/a)² + (n/b)²)`, for a plane pair of sides a and b."
rows = [["First mode", "722.86 MHz", "722.78 MHz", "-0.01 %"], ["Second", "1204.77 MHz", "1203.85 MHz", "-0.08 %"], ["Sixth", "2168.59 MHz", "2164.90 MHz", "-0.17 %"]]
plain = "FYPA finds the resonances at the right frequencies. The sixth is the worst of the first six."
mesh = "Plane level, Balanced accuracy."
source = "docs/validation.md#resonances"
```

## Current spreading between the planes

```case
title = "Inductance between two via-sized points"
kind = "Independent code"
reference = "FastHenry, which works out the inductance of 3D conductors. It shares no method or code with FYPA. Planes 30 × 20 mm, points 0.15 mm in radius."
rows = [["10 mm apart, 0.1 mm board", "186.08 pH", "180.92 pH", "-2.8 %"], ["3 mm apart, 0.1 mm board", "123.49 pH", "118.82 pH", "-3.8 %"], ["10 mm apart, 0.5 mm board", "912.23 pH", "904.60 pH", "-0.8 %"]]
plain = "All are inside the 5 % pass mark. About 1 % of each difference comes from FastHenry's own grid."
weak = "This figure is for high frequency. The Capacitors tab and the lumped level use it at every frequency. With 35 µm planes on a 0.1 mm dielectric that is 18 % low below about 1 MHz."
mesh = "The model used by the Capacitors tab."
source = "docs/validation.md#inductance-against-fasthenry"
```

## How a capacitor is mounted

A capacitor works through a loop: along its pads and traces, down its vias, and across the planes. A larger loop makes it slower to respond.

![The three parts of the mounting loop. FYPA adds them together.](fig:cap-section)

FYPA was compared with FastHenry on {{capacitor.count}} layouts, from 0201 to 1206. **{{capacitor.count_high}} of the {{capacitor.count}} read high, by up to {{capacitor.worst_high}}. {{capacitor.count_low}} read low, by up to {{capacitor.worst_low}}.** All are inside the pass mark of {{capacitor.mark}}.

![Each layout's label ends with the depth of the planes below it. The shaded band is the pass mark.](fig:cap-chart)

The filled dots are the honest test. FYPA's answer for them was written down before FastHenry was run. The mesh was made a little coarser afterwards, for speed, which moved them by up to 0.7 %.

```case
title = "Three of the layouts"
kind = "Independent code"
reference = "FastHenry, with the inductance of the capacitor itself taken off."
rows = [["Lowest: 0402, vias in the pads", "293 pH", "283 pH", "-4 %"], ["Typical: 0402, vias off the pad ends", "666 pH", "687 pH", "+3 %"], ["Highest: 0201, vias both sides", "342 pH", "389 pH", "+14 %"]]
plain = "FYPA makes most mountings look a little worse than they are, which is the safe direction. Vias in the pads can look a little better than they are."
weak = "The smallest parts and long thin traces read highest. Clearance holes wider than 0.2 mm round the vias are left out, so FYPA then reads lower: about 14 % low at 0.4 mm with vias in the pads."
mesh = "High-frequency inductance."
source = "docs/validation.md#inductance-against-fasthenry"
```

### A second reference

FastHenry's own grid is coarse on the smallest parts. The same {{capacitor.count}} layouts were solved over a single plane by a second program, written for this check. Against that, FYPA is between **2 % low and 5 % high**. FYPA now uses the same kind of method, with separate code, so FastHenry remains the more independent of the two.

### On a real board

Those layouts have copper with no thickness. The `KiCad_CapMounting` example board has one 0402 capacitor mounted five ways in ordinary 1 oz copper, and FastHenry was run again for that board.

```case
title = "One capacitor, five mountings"
kind = "Independent code"
reference = "FastHenry, with 35 µm copper and the board's own planes and holes."
rows = [["Vias in the pads", "286 pH", "271 pH", "-5.4 %"], ["Vias off the pad ends", "655 pH", "656 pH", "+0.2 %"], ["Vias beside the pads", "427 pH", "431 pH", "+1.0 %"], ["Vias on both sides of each pad", "256 pH", "259 pH", "+1.3 %"], ["1 mm of thin trace to each via", "1112 pH", "1151 pH", "+3.5 %"]]
plain = "FYPA puts all five in the right order, best to worst. The worst mounting has over four times the inductance of the best."
weak = "Do not use it to choose between two good mountings a few percent apart. Vias in the pads read low."
mesh = "Escape, capacitor vias and plane spreading. The chip's own vias are not checked."
source = "docs/validation.md#the-same-mounting-on-a-real-board"
```

You can [open this board yourself](../check-it-yourself/#two-boards-with-the-answers-printed-on-them).

## The network of capacitors

```case
title = "Fifty capacitors and a regulator"
kind = "Independent code"
reference = "scikit-rf 2.3.0, an open-source microwave library, given the same part values. 241 frequencies from 1 kHz to 1 GHz."
columns = ["", "Range of impedance", "Worst difference"]
rows = [["At the planes", "0.66 mΩ to 3.7 Ω", "7e-13"], ["Four plane points in a row", "0.67 mΩ to 3.4 Ω", "1e-9"]]
plain = "The arithmetic that joins the parts together is right. This says nothing about whether the part values are."
mesh = "Differences are fractions: 1e-9 is one part in a billion."
source = "docs/validation.md#lumped-network-against-scikit-rf"
```

## What is not covered

- No impedance has been measured with a network analyser.
- Capacitor ESR and ESL, and the loss of capacitance under DC bias, come from data you supply or accept.
- Split planes, winding traces, many holes under a part, and two capacitors close together have not been compared. Nor have the chip's own vias.
- A regulator is treated as a resistor and an inductor. Real ones are more complicated.
