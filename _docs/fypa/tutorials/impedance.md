An acceptable DC result says little about the voltage excursion when the load switches. Set a target for a **0.5 A** change in current and check the rail at U1 across a frequency band. The **1 A** DC load remains in the setup.

## Prepare a probe at U1

Open the project from [Check a capacitor mounting](../capacitor-loop/) in **AC + DC** mode. Starting from the ZIP instead? Open `KiCad_QFN_10W.kicad_pro`, press **E** and apply these two entries, each using **Two nets**, `VCC` and `GND` with all their pins.

| Component | Role | Value |
| --- | --- | ---: |
| C1 pad pair | External SOURCE connection | 1 V |
| U1 | SINK | 1 A |

Exit the editor and run. On **Capacitors**, run the capacitor check and keep **all eight** 100 nF parts included with their library models. Leave C1 fitted. Open **Impedance**, choose **VCC** and look for the automatic **U1** probe.

## Build the target

Allow **5%** of 1 V for ripple, with no allowance deducted for DC loss in this exercise. The voltage budget is **50 mV**. Divide by the transient current. **50 mV ÷ 0.5 A = 100 mΩ**.

1. Set **Ripple (%)** to `5`, **Transient current (A)** to `0.5` and **Cut-off (MHz)** to `100`. Keep U1 on the rail default. Choose **Apply & Recompute** and check that the probe displays **100 mΩ to 100 MHz**.
2. Leave **Case** on **As designed**, **Accuracy** on **Balanced** and the sweep from **1 kHz** to **1000 MHz**. Use the default source model of **1 mΩ** in series with **20 nH**, with **100 kHz** bandwidth.
3. Keep the assumed source preset for comparison. FYPA shades the low frequencies where this assumption dominates. Judge the example from **100 kHz to 100 MHz**.

![The probe and rail target should agree. The warning below identifies the assumed regulator at C1.](setupquasi.png "5 42 90 6,4 67 91 20,5 91 90 8")

## Compare two models

Choose **Lumped** first. Record the first breach and the peak in the checked band. Then select **Quasi-static** and choose **Run plane model**. Keep the same target and the U1 probe.

![The quasi-static result marks a peak near 1.23 MHz. The dashed line is the target and the verdict appears beneath the plot.](impquasi.png "52 12 13 8,0 88 76 6")

| Reading | Lumped | Quasi-static |
| --- | ---: | ---: |
| First sampled breach | 617 kHz | 603 kHz |
| Largest peak in band | 3.43 Ω | 3.72 Ω |
| Frequency of that peak | 1.26 MHz | 1.23 MHz |
| At 10 MHz | 4.16 mΩ | 5.58 mΩ |
| At 100 MHz | 223 mΩ | 210 mΩ |

Lumped puts the branches in parallel. Quasi-static adds the electrical separation between their connections on the planes. The frequency grid sets the precision of the first failing sample. Use the **Export** menu beneath the curve to inspect the points on either side.

[Download the U1 reference sweeps (CSV)](../../../../assets/docs/fypa/qfn-impedance.csv). The first column is frequency in hertz. The other columns give impedance magnitude in milliohms. Use **Quasi-static 8** and find the first row above 100 mΩ between 100 kHz and 100 MHz. Check the row immediately before it too.

## Explain the failure

At 10 MHz the capacitors are close to their mounted impedance minimum. A single reading there would miss the large peak. At a lower frequency, the inductive source path and the capacitive bank exchange energy. Their parallel combination can have a much higher impedance than either path alone.

![Sweep both models across the same frequency and impedance axes. The shaded ends lie outside the band used for this decision.](z-curves.png)

Both models fail the example target. Treat the exact peak as provisional. Replace the assumed source with regulator data before choosing damping or changing the capacitor bank. To investigate a possible plane resonance, use the **Plane** level and a fresh sweep. The quasi-static approximation omits those resonances.
