## Open the wind tunnel example

1. Choose **File > Open Example > Validation: PQFP in a wind tunnel**. If using the downloaded ZIP, extract it and open **SEMI_PQFP_wind_tunnel.fyta** under **ExampleDesigns > Validation_SEMI_PQFP**. Press **Ctrl+Shift+S** to save a working copy before changing the air grid.
2. Choose **Base design** in the top menu bar. Check **U1** on **Parts**. It dissipates **3 W**. On **Conditions**, check that the board is vertical, the ambient temperature is **17 °C** and the air speed is **2 m/s**.
3. Under **Conditions > Air model**, select **Solved air (CFD)** and **Standard** solve quality. Change **Smallest cell** from the supplied **0.75 mm** to **0.5 mm** for all three runs. Leave the board mesh unchanged.

## Run the three air speeds

1. Press **F5**. On **Temperatures**, find U1’s **Tj** at **2 m/s**. This is the base for both comparisons.
2. Open **Scenarios** and set **Compare part** to **U1**. Select the supplied **1 m/s** row and press **Run Scenario**. Repeat for **4 m/s**. Both inherit the 0.5 mm grid.
3. Read the **Temperature** column. In this run the slower air raises U1 by **8.9 K**, while the faster air cools it by **8.2 K**.

![The scenario names include the measured temperatures. The ΔT column compares each prediction with the 52.0 °C base result.](wind-compare.png "0.9 53.4 16.1 36.4,67 34.5 14.2 55")

## Follow the airflow with Swipe

Select **4 m/s** and click **Compare on Board**. On **F.Cu**, drag the **Swipe** handle across U1 and the copper downstream. Change to **1 m/s** in the top menu bar without leaving **Board**. The left side stays at **2 m/s**. Which run leaves a wider warm patch behind the package?

![Air flows from left to right. At 4 m/s the junction is 8.2 K cooler than at 2 m/s. Point at the copper to see how the local change differs.](wind-fast-swipe.png)

To compare **1 m/s** directly with **4 m/s**, subtract the two junction readings in **Scenarios**. Here the drop is **60.9 − 43.8 = 17.1 K**.

## Compare your predictions with the measurements

Lohan and Davies measured the junction temperatures below, published in V. Eveloy’s 2003 PhD thesis at Dublin City University, Table 3.13. The last column gives the earlier [validation study, section 6](https://github.com/anarthrous-eda/FYTA/blob/75dc908dddb7ce34f44465eb813d5f09ae7eb0d8/docs/validation-report.md#6-one-pqfp-on-the-semi-test-board-eveloy). Small differences between runs are possible even with the same 0.5 mm grid.

| Air speed | Measured junction | Tutorial run | Validation study |
| --- | ---: | ---: | ---: |
| 1 m/s | 67.3 °C | 60.9 °C | 60.8 °C |
| 2 m/s | 58.8 °C | 52.0 °C | 52.4 °C |
| 4 m/s | 48.2 °C | 43.8 °C | 43.9 °C |

1. Subtract each measurement from your prediction. At **2 m/s** this tutorial run reads **6.8 K** low, compared with **6.4 K** in the study.
2. Compare the cooling from **1 to 4 m/s** with the measured drop of **19.1 K**. A model can follow the trend while reading low throughout. FYTA’s junction-to-board resistance was fitted to the still-air measurement, and the board tracks were reconstructed from a sketch.
