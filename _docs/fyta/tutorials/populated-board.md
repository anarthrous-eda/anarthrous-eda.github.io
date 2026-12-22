All fifteen packages on this vertical board dissipate the same power. The bottom row meets fresh air first. Can a quick calculation tell you how much cooler that row runs? Compare **Correlations (fast)** and **Solved air (CFD)** against the same measurements.

## Identify the three rows

1. Choose **File > Open Example > Validation: fifteen PQFPs**. From the download, extract the ZIP and open `Populated_15PQFP.kicad_pcb` in **ExampleDesigns > Validation_Populated_15PQFP**. Keep the matching `.fyta` alongside it. Save a copy with **Ctrl+Shift+S**.
2. Check **Parts** for fifteen loads of **3 W** each, **45 W** in total. Leave all fifteen powered. The **H alone** scenario uses a different ambient temperature.
3. On **Conditions**, check for a vertical board in still air at **13.2 °C**. Leave the supplied air region and **Standard** board mesh unchanged.
4. Locate the centre column on **Board**. From top to bottom the parts are **C**, **H** and **M**. These three parts let you follow the path of rising air.

## Predict the pattern with correlations

With **Base design** selected, choose **Conditions > Air model > Correlations (fast)**. Press **F5**. In **Temperatures**, find C and M by letter. The predicted top-to-bottom difference is **91.2 − 90.0 = 1.2 K**.

## Solve the air around the parts

1. In **Scenarios**, choose **New scenario…** and name it **Solved air**. The saved **H alone** trial switches off fourteen parts, so leave that row alone.
2. In **Conditions > Air model**, switch to **Solved air (CFD)**. Choose **Standard** solve quality. Confirm **Smallest cell** is **1 mm**, **Largest cell** is **8 mm** and **Turbulence** is **Laminar**. Keep **Fine grid only round the board** ticked.
3. Check **Changes from base**. Only the air model should differ. Press **F5**. Check **Messages** for grid or iteration warnings.

![The scenario changes the air model. The board mesh and the supplied air grid stay the same.](pop-air.png "25.2 34.3 21.2 11.4,25.2 52.5 18 12,81.4 32.1 17.5 10.4")

## Follow the cooling up the board

In **Scenarios**, set **Compare part** to **M**, select **Solved air** and click **Compare on Board**. On **F.Cu**, drag the **Swipe** handle across the centre column. The left side uses correlations and the right solves the air. Which end of the board gets cooler?

![The bottom row meets fresh air first. Select M in the Parts bar to see its predicted junction fall from 90.0 to 83.8 °C.](pop-solved-swipe.png)

In the **Swipe** menu, choose **Change from design**. Look for cooling near M and warming near C. Switch to **Air temperature** to inspect the air alongside the selected board.

## Compare the centre column

Lohan and Davies measured the junctions on this board. The example README reproduces the all-powered readings from V. Eveloy’s 2003 thesis, Table 3.4. In **Scenarios**, change **Compare part** from **M** to **H**, then **C**. Read both junctions for each part. **ΔT** compares the two models at one part. For the vertical difference, subtract M from C within each model. **Unchecked** means the table gives no pass or fail decision.

| Position | Measured | Correlations | Solved air |
| --- | ---: | ---: | ---: |
| C · top | 87.9 °C | 91.2 °C | 95.3 °C |
| H · middle | 95.1 °C | 99.0 °C | 97.3 °C |
| M · bottom | 76.7 °C | 90.0 °C | 83.8 °C |
| C minus M | 11.2 K | 1.2 K | 11.5 K |

**Which model would you use to choose a row for another hot part?** Solved air reproduces the vertical difference to within about 0.3 K. Yet it reads roughly 7 K high at both C and M. Those errors nearly cancel in the subtraction.

## Check all fifteen parts

On **Temperatures**, choose **Export table** for **Solved air**. Switch to **Base design** in the top menu bar and export a second file. Average the five junctions in each row of each file. Match the letters below to the measurements in the ZIP. Use the part labels because the results table can change order between runs.

| Row | Measured mean | Correlations | Solved air |
| --- | ---: | ---: | ---: |
| A to E | 88.6 °C | 90.8 °C | 94.6 °C |
| F to J | 93.9 °C | 97.4 °C | 95.8 °C |
| K to O | 78.9 °C | 89.7 °C | 83.5 °C |

The correlations use one convection coefficient over the vertical face. Solved air follows the warmer air rising past successive rows. It captures the cooler bottom row, but overpredicts the top row mean here. Check both the pattern and the individual errors before using a prediction to set a margin.
