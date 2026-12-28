Three groups have published measurements of FR-4 test boards with enough detail to model them. All the lines are single-ended microstrip. FYSA was run on a board file of each.

## Stepped microstrip to 14 GHz

A 20 mm line, 0.88 mm wide, lies between two 2.94 mm lines on 1.6 mm FR-4. [Ziad Hatab at Graz University of Technology](https://github.com/ZiadHatab/SMA-PCB-mTRL-kit) measured it with the connectors calibrated out. Dk and Df were fitted on separate 50 Ω lines and not on this section.

![Real part of the transmission S21, measured and calculated. The curves separate above 5 GHz because the calculated line is electrically short.](fig:measured-chart)

```case
title = "Phase delay through the narrow section"
kind = "Published measurement"
reference = "Rohde & Schwarz ZVA67 with multiline TRL calibration, 279 frequencies."
rows = [["1 GHz", "49.4°", "48.1°", "−2.6 %"], ["5 GHz", "229.0°", "219.5°", "−4.1 %"], ["10 GHz", "457.5°", "431.2°", "−5.7 %"], ["14 GHz", "645.9°", "601.9°", "−6.8 %"]]
plain = "The RMS complex error of S21 is 0.077 to 5 GHz, 0.207 to 10 GHz and 0.337 to 14 GHz. Most of it is phase: the magnitude of S21 differs by 0.005, 0.016 and 0.023 rms."
weak = "FYSA does not model microstrip dispersion, the rise of effective Dk with frequency. On a published similarity scale the result is acceptable to 5 GHz, inconclusive to 10 GHz and fails to 14 GHz. A closed-form model with dispersion is closer in every band."
mesh = "Default settings. The two width steps are not modelled."
source = "docs/validation.md"
```

## Stepped line and coplanar line to 5 GHz

The [scikit-rf project](https://github.com/scikit-rf/scikit-rf) publishes measurements of milled 1.5 mm FR-4 boards. Dk and Df were fitted on the plain 3 mm line of each board.

```case
title = "Predicted values on the scikit-rf boards"
kind = "Published measurement"
reference = "scikit-rf example data, with connectors removed from the measurement."
rows = [["3 mm line, 2018 board", "48.62 Ω", "47.66 Ω", "−2.0 %"], ["3 mm line, 2017 board", "48.82 Ω", "48.77 Ω", "−0.1 %"], ["First S21 minimum, stepped line", "1.93 GHz", "2.03 GHz", "+5.2 %"], ["Coplanar line, 0.5 mm gaps", "51.43 Ω", "66.30 Ω", "+28.9 %"]]
plain = "For the stepped line, the RMS complex error is 0.023 for reflection and 0.011 for transmission to 2 GHz. To 5 GHz it is 0.067 and 0.064."
weak = "FYSA does not model ground copper on the same layer as the trace. It solves the coplanar line as plain microstrip, which gives an impedance 29 % too high."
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
rows = [["Long", "1.994 GHz", "1.924 / 1.913 GHz", "−3.5 / −4.1 %"], ["Short", "5.147 GHz", "4.850 / 4.769 GHz", "−5.8 / −7.3 %"]]
plain = "The RMS error of the reflection magnitude is 0.07 to 0.08 over the full band."
weak = "These results have **Model surface pads** switched off. At the default setting reflection below 0.5 GHz stays close to the measurement (0.05 and 0.14 where 0.06 and 0.13 were measured) and the magnitude error is 0.08 to 0.09, but the pads at the stub ends lower the resonances further, to 6 % low on the long stub and 11 to 13 % low on the short one. An earlier version of this page reported much higher reflection at the default setting. That comparison had been run without the board's copper, so FYSA could not see that the plane is cut away under the connectors."
mesh = "Resonance is the largest reflection near each stub's quarter wavelength."
source = "docs/validation.md"
```

## Structures without measured data

No openly licensed measurement with full geometry was found for **stripline, differential pairs, vias or crosstalk**. Results for these rest on the comparisons with formulas and independent programs.
