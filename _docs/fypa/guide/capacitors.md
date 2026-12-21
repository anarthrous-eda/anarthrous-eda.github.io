A decoupling capacitor has two current paths to the board, one to the supply and one to the return. Check those connections separately from the electrical model of the part. A good library match can still have a long mounting loop.

## Check the population

Switch to **AC + DC**. Open the saved QFN exercise or follow the [mounting tutorial](../../tutorials/capacitor-loop/) to put a 1 V source across the C1 pads and a 1 A sink at U1. The fresh KiCad ZIP contains the layout and parts. You add the FYPA electrical setup.

Select **Capacitors > Run capacitor check**. Clear **Show only flagged**, **Included only** and any rail filter. Check the designators against the fitted bill of materials. Use **Go** to verify the location of a part whose connection looks unexpected.

![The Use column controls inclusion. C1 to C8 share the same rail, capacitance and package.](cap-parts.png "7 13 27 82,44 13 24 18")

The example has eight **0402** capacitors of **0.1 µF** each, giving **0.8 µF** nominal. A different count is a reason to check the assembly, net assignments and whether the part was recognised as a capacitor between two rail nets. Check the case-size convention before accepting a package match.

## Inspect the mounted path

Follow a row from **Target** to the pins and vias. Check that the escape on each side reaches the intended plane pair. The centre spacing of the vias and the track length between pad and via describe different parts of the path.

![C1 serves U1. The row gives the pin count, escape vias, centre spacing and cavity layers.](cap-vias.png "0 1 37 22,37 1 50 22")

The QFN example uses one via per side, **2.9 mm** centre spacing and the **In2.Cu / In1.Cu** pair. **L1** is about **2.364 nH**. Hover **Rating** to see the reason for **Marginal**. If the rating indicates a missing model or plane, resolve that before comparing numerical values.

**Compute Tier 2/3** refines the estimate with the plane pair. Record which tier you used. The quasi-static and plane impedance analyses solve the plane connections themselves, so you can run those without first computing every tier.

## Review a group model

Open **Cap Models > Groups**. Inspect the package, **C eff**, part count, ESL, ESR and self-resonant frequency. Double-click the relevant field to change a group. **Library** lists the defaults and their sources. An individual part override on **Capacitors** takes precedence over the group.

![For eight matching parts, the effective capacitance and ESL refer to one capacitor.](models.png "37 3 17 83,54 3 30 83")

At this operating point the example model gives **0.09948 µF** per part, about **0.796 µF** for all eight before accounting for connection impedance. For a real ceramic, compare the estimate with the manufacturer's capacitance at the actual DC bias. Use **C eff** to include the appropriate temperature, ageing and tolerance assumptions.

## Compare replacement options

Use **Model** to retain candidate models under the same group. Identify whether a measured curve already includes the pads and vias. Keep package and mounting inductance separate unless the measurement explicitly includes both.

On **Impedance**, use **Cases…** to try a different population before changing the design. Compare the entire band at the same probe. Replacing a capacitor with a lower ESR part can reduce the minimum impedance while increasing a nearby peak. Record which frequency sets the limit.
