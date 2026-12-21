All fifteen packages on this vertical board dissipate the same power. The bottom row meets fresh air first. Can a quick calculation tell you how much cooler that row runs? Compare **Correlations (fast)** and **Solved air (CFD)** against the same measurements.

## Identify the three rows

1. Choose **File > Open Example > Validation: fifteen PQFPs**. From the download, extract the ZIP and open `Populated_15PQFP.kicad_pcb` in **ExampleDesigns > Validation_Populated_15PQFP**. Keep the matching `.fyta` alongside it. Save a copy with **Ctrl+Shift+S**.
2. Check **Parts** for fifteen loads of **3 W** each, **45 W** in total. Leave all fifteen powered. The **H alone** scenario uses a different ambient temperature.
3. On **Conditions**, check for a vertical board in still air at **13.2 °C**. Leave the supplied air region and **Standard** board mesh unchanged.
4. Locate the centre column on **Board**. From top to bottom the parts are **C**, **H** and **M**. Write those letters across your results sheet.

## Predict the pattern with correlations

Choose **Conditions > Air model > Correlations (fast)**. Press **F5**. On **Temperatures**, record the three **Tj** readings by part letter. Use **Export table** to keep the full list for later.

Subtract M from C. The model predicts **91.2 − 90.0 = 1.2 °C** between the top and bottom of the centre column. Keep this difference for comparison.

## Solve the air around the parts

Switch to **Solved air (CFD)**. Choose **Standard** solve quality and confirm **Smallest cell** is **1 mm**, **Largest cell** is **8 mm** and **Turbulence** is **Laminar**. Keep **Fine grid only round the board** ticked.

![Use Standard solve quality with the example’s 1 mm grid near the board. Mesh quality controls the solid board separately.](pq-air.png "41.5 19.4 56.5 6.9,41.5 34.3 56.5 11.9")

Press **F5** again. Check **Messages** for any grid or iteration warning and confirm the result says **Solved air**. Record C, H and M again. An unchecked limit means you can compare temperatures but cannot claim a pass.

![Top copper from the two air models on a common 10–85 °C scale. Watch the bottom row, O through K. Use Temperatures for the junction values.](pq-correlations.png "compare|pq-solved.png|Correlations|Solved air|41")

## Compare the centre column

Lohan and Davies measured the junctions on this board. The example README reproduces the all-powered readings from V. Eveloy’s 2003 thesis, Table 3.4. The two prediction columns below use FYTA v1.5.0 with the settings above.

| Position | Measured | Correlations | Solved air |
| --- | ---: | ---: | ---: |
| C · top | 87.9 °C | 91.2 °C | 95.3 °C |
| H · middle | 95.1 °C | 99.0 °C | 97.3 °C |
| M · bottom | 76.7 °C | 90.0 °C | 83.8 °C |
| C minus M | 11.2 K | 1.2 K | 11.5 K |

**Which model would you use to choose a row for another hot part?** Solved air reproduces the vertical difference to within about 0.3 K. Yet it reads roughly 7 K high at both C and M. Those errors nearly cancel in the subtraction.

## Check all fifteen parts

Average the five junctions in each row of your exported tables. Match the letters below to the measurements in the ZIP. Use the part labels because the results table can change order between runs.

| Row | Measured mean | Correlations | Solved air |
| --- | ---: | ---: | ---: |
| A to E | 88.6 °C | 90.8 °C | 94.5 °C |
| F to J | 93.9 °C | 97.4 °C | 95.8 °C |
| K to O | 78.9 °C | 89.7 °C | 83.5 °C |

The correlations use one convection coefficient over the vertical face. Solved air follows the warmer air rising past successive rows. It captures the cooler bottom row, but overpredicts the top row mean here. Check both the pattern and the individual errors before using a prediction to set a margin.
