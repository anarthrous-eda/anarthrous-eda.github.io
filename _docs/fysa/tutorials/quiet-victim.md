At 4.5 ns the voltage on VR3 falls to **1.78391 V**. No driver draws current there. The three supply rails share part of the same power distribution network (PDN), so current at one port can change the voltage at another.

## Open the quiet victim design

1. On the FYSA start page, choose **Try an SI Lab example…**. Select **PDN 1 · Quiet victim** and click **Open**. If SI Lab is already open, choose **File → Multiport PDN examples → PDN 1 · Quiet victim**.
2. Select **PDN1** in **Draft**. Check that **PDN Touchstone** is `shared.s3p` and **Nominal voltage (V)** is **1.8**. Under **Port assignments**, check that ports 1, 2 and 3 map to VR1, VR2 and VR3 respectively.
3. Select each rail and check **Shared PDN** and **PDN port**. Select U1 and U2 in turn. Their **Supply rail** fields should read `VR1` and `VR2`. Leave VR3 unloaded.

![PDN1 lists three locations on one supply. Drivers U1 and U2 use VR1 and VR2. VR3 monitors the voltage at the U3 location.](pdn-quiet-setup.png "66.5 42.4 32.6 20.0")

Both designs ship with FYSA. To use the optional ZIP above, extract the archive, choose **File → Open…** and open `ExampleDesigns/Multiport_PDN/01_Quiet_Victim.whatif`. Keep `switch.ibs`, `shared.s3p` and `shared.ports.json` beside the circuit. The synthetic IBIS model and analytical PDN run offline without a PCB layout or FYPA.

## Measure the voltage dip

1. Set **Engine** to **Accurate** and **Corner** to **Typical**. Press **F5**. **Live** keeps the supplies ideal.
2. In **Results → PDN**, select **PDN1** and set **View** to **Supply voltage**. Set **Observe** to port **3**. Enable **Cursors** and place a cursor at the first minimum, near **4.5 ns**.
3. Read the minimum in the voltage range above the table. The cursor rounds it to 1.784 V. Subtract the minimum from the nominal voltage. The difference is 1.80000 V − 1.78391 V = **16.09 mV**. Check the **Droop mV** column for each rail.

![VR3 reaches its minimum at 4.5 ns. The positive excursion at 12.7 ns appears as a rise in the table.](pdn-quiet-voltage.png)

| Port | Load during the step | Peak droop | Minimum voltage |
| --- | --- | ---: | ---: |
| 1 · VR1 | U1 switches into RX1 | 16.91 mV | 1.78309 V |
| 2 · VR2 | U2 holds RX2 low | 10.58 mV | 1.78942 V |
| 3 · VR3 | Unloaded observation point | 16.09 mV | 1.78391 V |

## Identify the source current

1. Change **View** to **Port current**. In the **Peak |mA|** column, expect **23.94 mA** at port 1 and approximately zero at ports 2 and 3. Positive current flows into the load.
2. In the [interactive plot](#pdn-plot), switch between **Rail droop** and **Port current** at the same time. The steep rise in port 1 current coincides with the dip on all three rails. The current reaches its peak slightly later, at about **4.57 ns**.
3. Set **View** in SI Lab to **Contributions**. Keep **Observe** on port **3** and compare **Source** ports **1** and **2**. Source 1 accounts for nearly all of the drop. A connection to the shared path alone does not make port 2 a significant source.

## Read the transfer matrix

1. Choose **Transfer matrix**, enter **100** in the **MHz** field and select **row 3, column 1**. The row sets the observed voltage and the column sets the source current. The entry Z31 gives the voltage drop at port 3 per ampere drawn at port 1.
2. Select **row 3, column 2** to read Z32. Compare both curves under **Transfer impedance** in the [plot](#pdn-plot). Select **100 MHz** to return to the reference frequency.

![At 100 MHz the selected transfer from port 1 to port 3 measures 376.29 mΩ at +56.36°. The row shows both source paths.](pdn-quiet-matrix.png "0.3 33.0 32.4 5.5")

| Transfer at 100 MHz | Magnitude | Phase | Drop for a 10 mA tone |
| --- | ---: | ---: | ---: |
| Z31 · port 1 to port 3 | 376.29 mΩ | +56.36° | 3.76 mV |
| Z32 · port 2 to port 3 | 268.08 mΩ | +53.05° | 2.68 mV |

Ports 1 and 3 share an extra section of the supply path. At 100 MHz the same sinusoidal current therefore produces a larger drop through Z31. The step contains many frequencies. Use the time trace to measure its peak.

At each frequency, SI Lab multiplies each complex impedance in row 3 by the corresponding current and adds the products with their phases. Adding their magnitudes alone can overestimate the drop. **Contributions** treats the record as periodic and uses the nearest frequency bin. Check the displayed frequency before comparing it with a matrix sample. **Export CSV** saves the active view.

## Check the result in the Transient Simulator

1. Choose **Simulate → Transient Simulator**. Select **Circuit** and on **Stimulus** set **Drive** to **Circuit stimulus** to use the saved step.
2. Set **Duration** to **16 ns** and **Sample interval** to **20 ps**. Select **Run transient**.
3. Inspect `VR3.supply`, `PDN1.p1` and `PDN1.p3`. Expect a minimum near **1.784 V** while port 1 supplies the switching current and port 3 remains unloaded.

The [second tutorial](../simultaneous-switching/) uses the same PDN with both drivers switching. It compares the supply limit and receiver eye for two start delays.
