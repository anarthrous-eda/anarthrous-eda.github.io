## JEDEC test board and boundary conditions

Junction-to-ambient thermal resistance (θJA) is the junction temperature rise above ambient divided by dissipated power. Heat escapes through the board, so two boards following the same standard can give different results. The [WQFN-16 example](#wqfn-16-sensitivity-to-thermal-vias) shows how the copper beneath the package affects the comparison.

FYTA models one part at a time on a nominal JESD51-7 board, horizontal in still air at 25 °C. Each part dissipates the power that would give a 40 K rise at its data-sheet θJA.

```case
title = "Leads, exposed pads and vias"
kind = "Published value"
reference = "Texas Instruments (TI) data sheets. Via counts describe the FYTA board."
columns = ["Package and device","TI (K/W)","FYTA (K/W)","Difference"]
rows = [["SOT-23-5 · [TPS7A02](https://www.ti.com/lit/ds/symlink/tps7a02.pdf#page=5)","181.9","170.5","-6.2 %"],
  ["SOIC-8 · [LM358B](https://www.ti.com/lit/ds/symlink/lm358b.pdf#page=5)","124.7","116.1","-6.9 %"],
  ["TSSOP-20 · [SN74HC245](https://www.ti.com/lit/ds/symlink/sn74hc245.pdf#page=5)","99.7","83.0","-16.7 %"],
  ["HTSSOP-16, 9 vias · [DRV8833](https://www.ti.com/lit/ds/symlink/drv8833.pdf#page=5)","40.5","39.0","-3.6 %"],
  ["WQFN-16, 4 vias · [DRV8833](https://www.ti.com/lit/ds/symlink/drv8833.pdf#page=5)","37.2","48.5","+30.5 %"],
  ["DPAK, no vias · [LM1117](https://www.ti.com/lit/ds/symlink/lm1117.pdf#page=4)","45.1","53.5","+18.7 %"],
  ["D2PAK, no vias · [LM1117](https://www.ti.com/lit/ds/symlink/lm1117.pdf#page=4)","41.3","30.9","-25.1 %"]]
plain = "Against the 40 K reference rise, FYTA predicts **52.2 K for the WQFN-16**, **47.5 K for the DPAK** and **30.0 K for the D2PAK**. The [LM1117 tab comparison](#dpak-and-d2pak-tab-copper) shows why the two tab packages differ in opposite directions."
mesh = "Selected packages, Standard mesh, natural convection and radiation."
source = "docs/validation.md"
weak = "TI does not specify the via pattern behind the WQFN-16 value. Changing the assumed copper land and vias in FYTA shifts θJA by 11.5 K/W, about the size of the gap. The percentages compare the complete setups and cannot isolate numerical error in the solver."
```

## WQFN-16 sensitivity to thermal vias

For the 4 × 4 mm DRV8833 (RTY), [TI’s layout guidance](https://www.ti.com/lit/ds/symlink/drv8833.pdf#page=15) describes using vias to connect the exposed pad to a ground plane. The [thermal table](https://www.ti.com/lit/ds/symlink/drv8833.pdf#page=5) gives θJA and ΨJB without identifying the exact board used to obtain them.

| Input | TI thermal table | FYTA baseline |
| --- | --- | --- |
| Package | θJC top 34.3 K/W and θJC bottom 3.5 K/W | Both values, with the bottom path connected to the exposed pad |
| Copper land | Size and via pattern unspecified | 2.6 mm square with four 0.3 mm holes at 1.2 mm pitch. Vias connect to the upper internal plane |
| Board | Routing, plane depths and laminate properties unspecified | Straight traces to 25 mm beyond the package, planes 0.525 mm below each face and generic FR-4 |
| Power | Test power and temperature rise unspecified | 40 K ÷ 37.2 K/W ≈ 1.075 W in 25 °C still air |

FYTA’s [test board generator](https://github.com/anarthrous-eda/FYTA/blob/{{version.commit}}/tests/jedec_board.py) fits as many holes as the land allows. Three holes in a row span 2 × 1.2 + 0.3 = **2.7 mm**. A 2.6 mm square land therefore fits four vias. A 2.8 mm square fits nine at the same pitch. Both sizes are assumptions for this comparison.

## Junction and lead pad temperatures

θJA uses the rise above ambient air. [ΨJB](https://www.ti.com/lit/an/spra953d/spra953d.pdf#page=11) uses the difference between the junction and a central package pin, divided by the same total power. For this square package, FYTA averages the temperatures of [four lead pads, one near the middle of each side](../../tutorials/estimate-junction/index.html#find-the-board-reference). The exposed pad carries heat into the board and is excluded from that average.

The four FYTA runs hold the package model, power and cooling fixed. The 2.8 mm run with four vias isolates the effect of the larger land.

| Source or setup | Vias | θJA (K/W) | ΨJB (K/W) |
| --- | --- | ---: | ---: |
| TI data sheet | Unknown | 37.2 | 15.4 |
| 2.6 mm, Standard | 2 × 2 | 48.54 | 28.73 |
| 2.6 mm, Fine | 2 × 2 | 48.75 | 28.96 |
| 2.8 mm, Standard | 2 × 2 | 46.93 | 25.93 |
| 2.8 mm, Standard | 3 × 3 | 37.01 | 17.60 |

Refining the original mesh changes θJA by 0.21 K/W. On the Standard mesh, increasing the land alone reduces θJA by 1.6 K/W. The extra vias provide more copper paths to the plane and reduce θJA by another **9.9 K/W**.

Moving from the baseline to nine vias cools the junction by 12.4 °C and the lead pads by only 0.4 °C. **θJA moves from 30.5 % above TI’s value to 0.5 % below it. ΨJB falls from 86.6 % above TI’s value to 14.3 % above it.** The four-via layout remains the baseline. The closer match shows how much the layout matters, without telling us which layout TI used.

The [reproduction procedure](../check-it-yourself/index.html#wqfn-16-via-and-mesh-check) explains why rerunning the baseline gives ΨJB of 28.73 K/W even though the FYTA report still lists 25.4 K/W.

## Effect of the package model

FYTA’s two-resistor model gives the junction one path to the case top and one to the board. In the WQFN-16 baseline, all heat entering the board from the junction goes through the exposed pad. The lead pads warm as heat spreads through the board. If the real package also conducts heat directly through its leads, the pads can run warmer and ΨJB can be lower.

On the same four-via board, switching the board path from the exposed pad (θJC bottom) to all pads (θJB) raises the lead pad temperature from **46.3 to 57.0 °C**. ΨJB falls from **28.73 to 17.12 K/W**, while θJA changes from 48.54 to 46.90 K/W. Both configurations use a single board path, so the split between the exposed pad and the leads remains unknown.

## DPAK and D2PAK tab copper

For the LM1117, [TI’s thermal table](https://www.ti.com/lit/ds/symlink/lm1117.pdf#page=4) puts the DPAK and D2PAK only **3.8 K/W apart**. FYTA puts them **22.6 K/W apart**. The DPAK prediction exceeds TI’s θJA by 8.4 K/W (+18.7 %). The D2PAK prediction falls short by 10.4 K/W (−25.1 %).

FYTA’s [test board](https://github.com/anarthrous-eda/FYTA/blob/{{version.commit}}/tests/jedec_board.py) routes two narrow traces from the leads. The [output tab](https://www.ti.com/lit/ds/symlink/lm1117.pdf#page=3) has no trace, surrounding copper pour or vias in the baseline. Heat must spread through the laminate to reach the internal planes. The D2PAK has **2.7 times as much tab copper** to spread that heat.

![LM1117 tab lands at the same scale. TI’s example D2PAK land has a step where FYTA assumes a full rectangle.](lm1117-tab-lands.svg)

Both packages have the same junction-to-tab resistance of 1.3 K/W. In the no-via runs, 96–97 % of the heat leaves through the tab. For each watt dissipated, the junction sits about 1.25 K above the tab in both packages. Almost the entire difference comes from **the tab’s rise above ambient**. It is 52.3 K/W for the DPAK and 29.7 K/W for the D2PAK.

TI publishes example footprints for the [DPAK (NDP)](https://www.ti.com/lit/ds/symlink/lm1117.pdf#page=42) and [D2PAK (KTT)](https://www.ti.com/lit/ds/symlink/lm1117.pdf#page=36). Both leave vias optional. The thermal table in section 7.4 gives no specific tab outline, connected copper area or via pattern.

### Effect of land shape, vias and heat path

Each [sensitivity test](../check-it-yourself/index.html#lm1117-tab-check) changes one feature of the FYTA baseline. The outline test substitutes only the tab shape from each drawing. The via tests retain FYTA’s original lands and connect to the upper internal plane.

| Setup | DPAK θJA (K/W) | D2PAK θJA (K/W) |
| --- | ---: | ---: |
| TI thermal table | 45.1 | 41.3 |
| FYTA baseline, no vias | 53.53 | 30.95 |
| Fine mesh | 53.56 | 30.96 |
| TI example tab outline | 57.93 | 37.84 |
| One central via | 46.89 | 29.89 |
| Full array (DPAK 25, D2PAK 72) | 26.00 | 19.50 |
| All pads through θJB | 71.41 | 49.44 |

**DPAK.** The smaller example land makes the overestimate larger. One via gives heat a direct copper path to the plane and reduces the difference to +4.0 %. [TI’s separate copper-area study](https://www.ti.com/lit/ds/symlink/lm1117.pdf#page=18) also shows how much the layout matters. In Table 9-2, increasing the top copper from 0.066 to 1 in² reduces DPAK θJA from 87 to 47 K/W. Those results apply to the study’s own boards.

**D2PAK.** FYTA already predicts too much cooling without vias. Every via arrangement tested makes the shortfall larger. Using TI’s smaller stepped outline reduces the shortfall from **25.1 % to 8.4 %**. It also raises ΨJB from 19.40 to 27.12 K/W, crossing TI’s 23.2 K/W.

**Equal copper area.** Adding a surface pour around the original DPAK pad brings its connected copper area to 97.2 mm², the same as the D2PAK. With no vias, DPAK θJA falls to **33.00 K/W**. The gap between packages falls from 22.6 to **2.1 K/W**.

Refining the mesh shifts the baseline predictions by at most 0.03 K/W. Switching to all pads through θJB raises both by about 18 K/W. The copper area explains most of the separation within FYTA. **The thermal figures alone cannot tell us which setup TI used**, so the comparison retains both original no-via results.

## Other package differences

**HTSSOP-16.** Switching to the all-pads path has the opposite effect on θJA for the same device in this package. The prediction rises from 39.0 to 54.4 K/W, further from TI’s 40.5 K/W.

**Leaded packages.** The first three devices transfer heat into the board through their leads. FYTA assumes nominal pads, straight traces, internal planes 0.525 mm below each face and default FR-4 properties. The comparison cannot separate the effects of these assumptions, the package model and natural convection on the 16.7 % shortfall for the TSSOP-20.

## Applicability to other layouts

Check the [package model](../../guide/package-models/), copper land, via count and plane connections against the actual layout. Where the junction margin is small, [check temperatures on hardware](../known-limits/index.html#hardware-validation-procedure). The [single-PQFP study](../single-part/) compares FYTA with measured junction temperatures.
