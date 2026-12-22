FYPA treats a copper layer as a flat sheet and a via as a resistor between two sheets. Real copper has thickness and a via is a hollow tube. These cases solve the full 3D shape and give the error of the simplified model.

![Side view of a via. FYPA counts half of each layer's thickness as barrel and does not cut the hole out of the sheet.](fig:via-section)

Two other programs were used. **FEMM** solves a single round via in 3D. **Elmer** solves any shape in full 3D. It uses a different mesh and a different type of element from FYPA. Making Elmer's mesh finer moves its resistances by no more than 0.05 % and its via currents by no more than 0.19 %, so larger differences are FYPA's.

## Resistance of one via

![Resistance of one via with a 0.3 mm drill, 25 µm plating and 1.5 mm between layers.](fig:via-weight)

```case
title = "Via resistance by copper weight and drill size"
kind = "Independent code"
reference = "FEMM, solving the via as a solid of revolution. 25 µm plating, except the microvia, which has 12 µm."
rows = [["1 oz, 0.3 mm drill", "1.7246 mΩ", "1.7304 mΩ", "+0.34 %"], ["2 oz, thin 0.2 mm board", "0.4508 mΩ", "0.4781 mΩ", "+6.04 %"], ["1 oz, 0.1 mm microvia", "1.2951 mΩ", "1.3878 mΩ", "+7.16 %"]]
plain = "In half-ounce and one-ounce copper every via tried is within 0.9 %, except the microvia. Thick copper, thin boards and microvias read high, so FYPA overestimates the drop."
weak = "Resistance reads 1.9 to 7.2 % high in copper of 2 oz and above, and in the microvia."
mesh = "FYPA's via formula, which its solve reproduces to under 1 %. The mesh plays no part."
source = "docs/validation.md#one-via-in-true-3d"
```

## Current division in via arrays

The busiest via determines whether an array is adequate. Twelve arrays were solved.

![Current in the busiest via of twelve arrays. The last figure in each label is the distance between layers.](fig:via-array)

- **1 oz copper:** the busiest via is within 0.4 % and every via is within 2 %.
- **2 oz copper:** the busiest via reads **1.2 to 3.5 % low**. Allow for this where a via in 2 oz copper is close to its limit.
- **Middle vias in 2 oz** read high, by up to 22 % of their own small current. That is under 0.6 % of the whole group's current.
- **Resistance of the group** reads 0.4 to 2.5 % high. Part of that is the mesh round each hole.

The [source tables](https://github.com/anarthrous-eda/FYPA/blob/{{version.commit}}/docs/validation.md#copper-that-is-truly-three-dimensional-against-elmer) list every array.

## Plane current through a via field

```case
title = "Plane resistance with a grid of vias"
figure = "via-field"
alt = "Current crosses a plane from left to right past a grid of vias."
kind = "Independent code"
reference = "Elmer in full 3D. Two planes joined by a grid of 0.3 mm vias that carry no current."
rows = [["1 oz, 1 mm pitch", "2.4347 mΩ", "2.3998 mΩ", "-1.43 %"], ["1 oz, 0.6 mm pitch", "2.4960 mΩ", "2.4054 mΩ", "-3.63 %"], ["2 oz, 1 mm pitch", "1.2787 mΩ", "1.1999 mΩ", "-6.16 %"]]
plain = "The holes obstruct the current. FYPA does not cut them out of the plane, so it underestimates the drop across that area."
weak = "The 2 oz case is outside the 5 % pass mark. A finer mesh does not reduce the error."
mesh = "Default mesh."
source = "docs/validation.md#copper-that-is-truly-three-dimensional-against-elmer"
```

## Copper inside a component pad

```case
title = "Trace to a soldered gull-wing lead"
figure = "lead-pad"
alt = "Plan of a trace meeting a pad. The strip of pad copper before the lead is marked as left out."
kind = "Independent code"
reference = "Elmer in full 3D, with the pad, solder and lead. Compared with the board copper's share only. The trace is 2 mm long."
rows = [["0.3 mm trace, solder fillets", "3.4673 mΩ", "3.2180 mΩ", "-7.19 %"], ["Same, solder only under the foot", "3.6055 mΩ", "3.2180 mΩ", "-10.75 %"], ["0.3 mm trace, 4 oz copper", "0.9157 mΩ", "0.8045 mΩ", "-12.14 %"]]
plain = "FYPA gives the whole pad one voltage, so the copper between the pad's edge and the lead has no resistance. At 10 A in 1 oz copper this omits 2 to 4 mV."
weak = "Outside the 5 % pass mark. The missing part is half to one square per pad, or 1.6 squares if current crosses the pad to another trace. It is a fixed resistance, so the percentage is smaller on a longer trace."
mesh = "Default mesh. 1 oz copper unless shown."
source = "docs/validation.md#copper-that-is-truly-three-dimensional-against-elmer"
```

## Layer change through one via

```case
title = "Two traces joined by one via"
figure = "layer-change"
alt = "Side view of a trace on the top layer joined by a via to a trace on the bottom."
kind = "Independent code"
reference = "Elmer in full 3D. A 0.3 mm trace with 1.5 mm between layers."
rows = [["1 oz", "7.2418 mΩ", "7.2431 mΩ", "+0.02 %"], ["2 oz", "4.2412 mΩ", "4.2460 mΩ", "+0.11 %"], ["4 oz", "2.7347 mΩ", "2.7883 mΩ", "+1.96 %"]]
plain = "Errors are within 0.2 % in 1 and 2 oz copper. The worst 4 oz case reads 2.95 % high."
mesh = "Default mesh."
source = "docs/validation.md#copper-that-is-truly-three-dimensional-against-elmer"
```

## Correction to the via model

The first comparison identified a fault. FYPA held the rim of every via hole at one voltage, which let passing current cross the hole without loss. Since 22 December 2026 FYPA feeds the current in evenly round the hole.

| Case | Before | Now |
| --- | --- | --- |
| Busiest via of an array, 1 oz | 0.6 to 3.5 % low | 0.1 to 0.4 % low |
| Busiest via of an array, 2 oz | 2.4 to 6.7 % low | 1.2 to 3.5 % low |
| Plane crossed by a field of vias | 14 to 34 % low | 1.4 to 6.2 % low |
| Resistance of an array | -0.5 to +1.5 % | +0.4 to +2.5 % |
| Layer change in 4 oz copper | +0.7 to +1.5 % | +1.5 to +3.0 % |

The errors in the last two rows increased. Two errors previously cancelled there, and one has been removed.

## Configurations not compared

Filled and capped vias, a via at the edge of a plane, clearance holes round other nets' vias, sloping etched edges and gaps in the solder have not been solved in 3D.
