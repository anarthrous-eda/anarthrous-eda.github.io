This tutorial uses **What-if mode**. An IBIS file describes the pins of a real part as tables of voltage, current and time. FYSA can use one for the driver, the receiver or both.

The supplied **Example_Buffers.ibs** contains made-up 1.8 V CMOS and LVDS buffers for practice. Use your part manufacturer’s file for a real design.

## Set up the line

1. Extract the ZIP. Keep **Example_Buffers.ibs** and **IBIS_Link.whatif** in the same folder.
2. On the FYSA start page, find **What-if** and choose **New… > Blank**. Place and connect a driver, a transmission line and a receiver as in [the first tutorial](../first-simulation/). You can also open **IBIS_Link.whatif**, which is the finished circuit.
3. Set T1 to **50 Ω** and **150 mm**. Set the stimulus to **step**.

## Choose the driver model

1. Double-click **U1** and set **Model** to **ibis**. Click **…** beside **IBIS file**, or right-click U1 and choose **Choose IBIS Model…**.
2. Browse to **Example_Buffers.ibs**. Type `cmos` in the search box.
3. Select **CMOS18_25OHM**. Check the voltage, capacitance and switching tables in the details pane, then click **OK**.

![The search narrows the list. The details pane shows what FYSA read from the selected model.](ibis-picker.png "0.6 9.8 83.1 8.0,61.5 22.8 37.8 68.0")

## Choose the receiver model

Select **U2** and choose **CMOS18_IN** from the same file. Its thresholds and input capacitance come from the model, so the ideal fields disappear.

![Both ends show IBIS. The Inspector gives the file, model and package used by U1.](ibis-driver.png "76.5 27.2 23.0 15.5")

## Run three corners

A corner is one set of process, voltage and temperature limits from the IBIS file. In the toolbar, set **Corner** to **All corners**. FYSA runs **Typical**, **Slow-weak** and **Fast-strong**.

![Engine, Auto-run and Corner are in the toolbar. Choose All corners to run the three sets of values.](ibis-toolbar.png "4.3 5.6 16.9 83.3,33.2 5.6 13.1 83.3")

Open **Waveforms** and tick **U2.die**. This probe is on the chip, inside the package. The fast-strong corner overshoots furthest. The list beside **Inspector** chooses which run is drawn at full strength.

The automatic step window depends on the edge time, so the driver switches at a different time in each run. Compare the heights here, and read **Flight** in **Table** for the delay.

## Compare Live with Accurate

Open **Messages**. **Live** uses a linear version of each buffer. It warns that the clamps of U2 would conduct. Clamps are the diodes that limit the input voltage.

![The warning asks for an Accurate run, because the linear model does not limit the overshoot.](ibis-messages.png)

Set **Engine** to **Accurate** and click **Run** (**F5**). This engine uses the full IBIS tables.

![Live is on the left and Accurate is on the right. The clamps limit the fast-strong corner most.](ibis-live.png "compare|ibis-accurate.png|Live|Accurate|50")

## Try a matched driver

Choose **CMOS18_50OHM** for U1 and press **F5** again. Its output is close to the 50 Ω line, so the typical overshoot nearly disappears.

![The 25 Ω buffer is on the left and the 50 Ω buffer is on the right, both with Accurate.](ibis-accurate.png "compare|ibis-50.png|25 Ω|50 Ω|50")

## Check your results

The table gives the highest voltage at **U2.die**.

| Corner | 25 Ω, Live | 25 Ω, Accurate | 50 Ω, Accurate |
| --- | ---: | ---: | ---: |
| Typical | 2.43 V | 2.41 V | 1.82 V |
| Slow-weak | 2.08 V | 2.08 V | 1.71 V |
| Fast-strong | 2.77 V | 2.53 V | 2.13 V |

Use **Live** while you change the circuit. Use **Accurate** for the final result, and whenever **Messages** reports that clamps would conduct. See [IBIS models](../../guide/ibis-models/) for differential pairs, packages and the parts of the format that FYSA does not use.
