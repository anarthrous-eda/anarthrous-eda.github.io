## Open the wind tunnel example

1. Choose **File > Open Example > Validation: PQFP in a wind tunnel**. If using the downloaded ZIP, extract it and open **SEMI_PQFP_wind_tunnel.fyta** under **ExampleDesigns > Validation_SEMI_PQFP**. Press **Ctrl+Shift+S** to save a working copy before changing the air grid.
2. Check **U1** on **Parts**. It dissipates **3 W**. On **Conditions**, check that the board is vertical, the ambient temperature is **17 °C** and the air speed is **2 m/s**.
3. Under **Conditions > Air model**, select **Solved air (CFD)** and **Standard** solve quality. Change **Smallest cell** from the supplied **0.75 mm** to **0.5 mm** for all three runs. Leave the board mesh unchanged.

## Run the three air speeds

1. Press **Run** (**F5**). Record **Tj** for **U1** on **Temperatures**. This is your prediction at **2 m/s**.
2. On **Scenarios**, select the **1 m/s** case and press **Run Scenario**. Read U1’s **Scenario** temperature. Repeat for **4 m/s**.

> The temperatures in the scenario names are measurements. **Change** compares each prediction with the 2 m/s design.

## Compare your predictions with the measurements

Lohan and Davies measured the junction temperatures below, published in V. Eveloy’s 2003 PhD thesis at Dublin City University, Table 3.13. The last column gives FYTA’s validation results with a 0.5 mm air grid.

| Air speed | Measured junction | FYTA validation run |
| --- | --- | --- |
| 1 m/s | 67.3 °C | 60.8 °C |
| 2 m/s | 58.8 °C | 52.4 °C |
| 4 m/s | 48.2 °C | 43.9 °C |

1. Subtract each measurement from your prediction. At **2 m/s** the validation run reads **6.4 K** low.
2. Compare the cooling from **1 to 4 m/s** with the measured drop of **19.1 K**. A model can follow the trend while reading low throughout. FYTA’s junction-to-board resistance was fitted to the still-air measurement, and the board tracks were reconstructed from a sketch.
