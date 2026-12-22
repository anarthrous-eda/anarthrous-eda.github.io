Vias side by side do not share current equally. The ones nearest the source take more. These cases check that FYPA divides it correctly.

The formulas on this page treat each copper layer as a flat sheet, as FYPA does. They test the mathematics. To see whether a flat sheet is a fair model of a real via, read [vias in true 3D](../vias-in-3d/).

## Cases you can check in your head

```case
title = "Two vias in a row"
figure = "series-vias"
alt = "Side view: a top strip, a via down to a bottom strip, and a via back up to the top."
kind = "Formula"
reference = "There is only one path, so each via carries all of the 1 A. On the Altium Sandbox."
rows = [["Each via", "1.0000 A", "1.0000 A", "0.00 %"]]
plain = "The current in the Vias table is the current that really passes."
mesh = "Default mesh."
source = "docs/validation.md#via-current"
```

```case
title = "Six vias on a ring"
figure = "ring-vias"
alt = "A round plane fed at its centre, with six vias on a circle around it."
kind = "Formula"
reference = "Symmetry: six equal vias at the same distance take one sixth each."
rows = [["Largest", "0.1667 A", "0.1667 A", "+0.02 %"], ["Smallest", "0.1667 A", "0.1666 A", "-0.02 %"]]
plain = "Equal vias in equal places get equal current."
mesh = "Default mesh."
source = "docs/validation.md#via-current"
```

## A long row of vias

Two strips overlap and eight vias join them. Current enters at one end of the top strip and leaves at the other end of the bottom strip.

![Current in each of eight vias, 1 A in total, at the default mesh.](fig:ladder-chart)

```case
title = "Ladder of eight vias"
kind = "Formula"
reference = "The strips and vias as a network of resistors, solved separately from FYPA."
rows = [["Vias 1 and 8", "0.3659 A", "0.3658 A", "-0.03 %"], ["Vias 2 and 7", "0.0983 A", "0.0984 A", "+0.05 %"], ["Vias 3 and 6", "0.0269 A", "0.0269 A", "+0.14 %"], ["Vias 4 and 5", "0.0090 A", "0.0090 A", "+0.000 A"]]
plain = "The two end vias carry almost three quarters of the current. More vias in the middle would do little."
mesh = "Default mesh. The middle vias carry too little for a percentage, so their error is in amps."
source = "docs/validation.md#via-current"
```

## Vias of different sizes

```case
title = "A small and a large via"
figure = "pair-vias"
alt = "A round plane fed around its rim, with a 0.2 mm via and a 0.5 mm via."
kind = "Formula"
reference = "Each path is the barrel plus the copper that current crosses to reach the hole."
rows = [["0.2 mm via", "0.3172 A", "0.3169 A", "-0.08 %"], ["0.5 mm via", "0.6828 A", "0.6831 A", "+0.04 %"]]
plain = "Barrel resistance alone would give 0.269 A and 0.731 A. The copper around each hole matters, and FYPA includes it."
mesh = "Default mesh."
source = "docs/validation.md#via-current"
```

## Against another program

```case
title = "Nine vias in a plane"
figure = "nine-vias"
alt = "A rectangular plane fed from its left edge, with a three by three group of vias near the right."
kind = "Independent code"
reference = "FEMM on the same plane, with the via barrels added as resistors."
rows = [["Busiest via", "0.13126 A", "0.13126 A", "+0.01 %"], ["Middle via", "0.09988 A", "0.09995 A", "+0.06 %"], ["Least loaded via", "0.09675 A", "0.09677 A", "+0.02 %"]]
plain = "All nine agree within 0.06 %. The via nearest the feed carries over a third more than the one furthest away."
mesh = "Default mesh. FEMM holds each hole at one voltage, so FYPA's vias were made solid for this case only."
source = "docs/validation.md#shapes-with-no-formula-against-femm"
```

The ring, the unequal pair and the ladder are also drawn on the Altium Sandbox and read from the Vias table. There every via is within **0.23 %** of its reference at the default mesh. For the four vias that carry under 1 % of the current, the difference is within 0.05 mA.
