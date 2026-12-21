Impedance describes how much voltage change a changing load current can produce at a particular point and frequency. A useful check defines a probe, a target, a frequency range and a model for the upstream supply.

## Choose the measurement point

Open the solved QFN exercise in **AC + DC** mode and run the capacitor check. Select **Impedance > VCC**. FYPA makes a probe for each sink on the rail. Tick **U1**. Use **Add…** for a separate pin group, pin pair or location on a plane. Record the pins or coordinates with the curve.

For a device with several supply banks, assign separate probes if their paths differ. A lumped analysis shows the same curve everywhere. Use a model with plane connections to see a positional difference.

![The level selector controls the model. Select U1 in the probe list and check the target beside it.](setupquasi.png "31 11 63 5,6 43 87 4,65 59 28 5")

## Spend the ripple budget once

The rail default is **Z target = supply voltage × fractional ripple ÷ transient current**. For 1 V with 5% ripple and a 0.5 A step, it is **0.10 Ω**. If the system budget also includes 10 mV of DC drop, only 40 mV remains for the transient. That gives **80 mΩ** for the same current step.

Use **Target…** for a probe-specific value, frequency bands or points from a CSV file. Check any current factor and DC allocation. Apply the settings and read the displayed target back. A target of 50 mΩ in the first example would suggest the full 1 A DC current was used for the transient.

## Choose the analysis level

| Level | Useful for | Main limitation |
| --- | --- | --- |
| Lumped | Comparing capacitor combinations quickly | No spatial separation |
| Quasi-static | Comparing probe locations and mounting paths | Omits plane resonances |
| Plane solve | Inspecting the map and plane resonances | Needs a usable plane pair and its geometry |

Select **Run plane model** for either plane level. The QFN exercise spans two plane pairs. At U1, both plane analyses give a first breach near **603 kHz** and about **210 mΩ** at the **100 MHz** cut-off. Agreement here does not establish that the models coincide at higher frequencies.

Keep the **sweep end** separate from the **target cut-off**. The displayed curve can extend to 1 GHz even when your pass criterion ends at 100 MHz. Check the regulator description too. With the example's assumed source preset, the region below **100 kHz** is excluded from the verdict. Replace the assumed R, L and bandwidth with supported values for a design decision.

## Compare a population change

Start with the tutorial's **100 mΩ** target, **Balanced** accuracy and **Quasi-static** level. Under **Cases…**, create a case called `Four parts`. Choose the capacitors in the case and leave off **C2, C4, C6 and C8**. Keep the same U1 probe and regulator. Compare the case with **As designed**.

![Move the divider over the main peak to compare the two fitted populations. Both axes are logarithmic. The dashed line is 100 mΩ.](case-quasi.png "compare|case-fourq.png|8 fitted|4 fitted|53")

| U1 result | Eight parts | Four parts |
| --- | ---: | ---: |
| First sampled breach | 603 kHz | 661 kHz |
| Peak in checked band | 3.72 Ω at 1.23 MHz | 4.31 Ω at 1.74 MHz |
| At 10 MHz | 5.58 mΩ | 11.18 mΩ |
| At 100 MHz | 210 mΩ | 631 mΩ |

The first breach moves higher, but the peak gets worse. Neither population meets the target. Use **Compare cases on the plot…** to inspect both curves together. Export the curves and the **BOM change list** so another engineer can repeat the comparison.

For a numerical check, open the [U1 reference sweeps (CSV)](../../../../assets/docs/fypa/qfn-impedance.csv). Compare **Quasi-static 8** with **Quasi-static 4** at the same frequency. The **Plane 8** column gives the separate plane solve with all eight components fitted.
