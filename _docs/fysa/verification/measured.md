Three groups have published measurements of FR-4 test boards with enough detail to model them. All the lines are single-ended microstrip. FYSA was run on a board file of each.

## Stepped microstrip to 14 GHz

A 20 mm line, 0.88 mm wide, lies between two 2.94 mm lines on 1.6 mm FR-4. [Ziad Hatab at Graz University of Technology](https://github.com/ZiadHatab/SMA-PCB-mTRL-kit) measured it with the connectors calibrated out. Dk and Df were fitted on separate 50 Ω lines and not on this section.

![Real part of the transmission S21, measured and calculated. The two curves stay together to 14 GHz.](fig:measured-chart)

```case
title = "Phase delay through the narrow section"
kind = "Published measurement"
reference = "Rohde & Schwarz ZVA67 with multiline TRL calibration, 279 frequencies."
rows = [["1 GHz", "49.4°", "49.3°", "−0.2 %"], ["2 GHz", "90.3°", "89.8°", "−0.6 %"], ["5 GHz", "229.0°", "228.7°", "−0.1 %"], ["10 GHz", "457.5°", "456.7°", "−0.2 %"], ["14 GHz", "645.9°", "648.0°", "+0.3 %"]]
plain = "The RMS complex error of S21 is 0.006 to 5 GHz, 0.013 to 10 GHz and 0.018 to 14 GHz. For S11 it is 0.015, 0.030 and 0.034. On a published similarity scale the result is acceptable in all three bands."
weak = "This is one board and one geometry. The model that fitted Dk on the separate lines uses the same dispersion formula as FYSA, so agreement on those lines is partly circular. The narrow section was not used in any fit."
mesh = "Default settings, with **Microstrip dispersion** and **Width steps and open ends** on. Without the width steps the S21 error to 14 GHz is 0.137."
source = "docs/validation.md"
```

## Stepped line and coplanar line to 5 GHz

The [scikit-rf project](https://github.com/scikit-rf/scikit-rf) publishes measurements of milled 1.5 mm FR-4 boards. Dk and Df were fitted on the plain 3 mm line of each board.

```case
title = "Predicted values on the scikit-rf boards"
kind = "Published measurement"
reference = "scikit-rf example data, with connectors removed from the measurement."
rows = [["3 mm line, 2018 board", "48.62 Ω", "48.19 Ω", "−0.9 %"], ["3 mm line, 2017 board", "48.82 Ω", "49.33 Ω", "+1.0 %"], ["First S21 minimum, stepped line", "1.93 GHz", "2.00 GHz", "+3.6 %"], ["Coplanar line, 0.5 mm gaps", "51.43 Ω", "52.88 Ω", "+2.8 %"]]
plain = "For the stepped line, the RMS complex error is 0.023 for reflection and 0.014 for transmission to 2 GHz. To 5 GHz it is 0.058 and 0.053."
weak = "The step from 8 mm to 1 mm is outside the range of the published formula FYSA uses. Ground copper beside a trace has been compared with this one coplanar line only. Simulations and **Along the path** on the **Impedance** tab include that copper. The table on that tab does not."
mesh = "Line values are means from 0.5 to 5 GHz."
source = "docs/validation.md"
```

## Open stubs on a four-layer board

[Antmicro](https://github.com/antmicro/signal-integrity-test-board) publishes a KiCad board and its measured reflection. The line is 0.185 mm wide on 0.12 mm of dielectric. Dk 4.18 is the board file's value, and nothing is fitted.

```case
title = "Resonance of two open stubs"
kind = "Published measurement"
reference = "One-port measurement, 0.2 to 6 GHz, with the connector included. The measured port is not stated, so FYSA was run from both."
columns = ["Stub", "Measured", "FYSA, first / second port", "Error"]
rows = [["Long", "1.994 GHz", "1.994 / 1.965 GHz", "0.0 / −1.5 %"], ["Short", "5.147 GHz", "4.967 / 4.833 GHz", "−3.5 / −6.1 %"]]
plain = "The RMS error of the reflection magnitude is 0.07 to 0.09 over the full band."
weak = "These results have **Model surface pads** switched off. At the default setting the pads at the stub ends lower the resonances further, to 3 to 4 % low on the long stub and 10 to 12 % low on the short one."
mesh = "Resonance is the largest reflection near each stub's quarter wavelength."
source = "docs/validation.md"
```

## Structures without measured data

No openly licensed measurement with full geometry was found for **stripline, differential pairs, vias or crosstalk**. Results for these rest on the comparisons with formulas and independent programs.
