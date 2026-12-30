With both drivers switching together, the unloaded rail VR3 exceeds its limit by **1.5 mV**. Delaying U2 by half a bit gives **8.9 mV** of headroom. Check the effect on RX1 before choosing the delay.

## Open the two-driver sweep

1. In SI Lab, choose **File → Multiport PDN examples → PDN 2 · Simultaneous switching**. From the FYSA start page, choose **Try an SI Lab example…**, select the same design and click **Open**. The circuit uses the same three-port 1.8 V network as the [quiet victim design](../quiet-victim/).
2. Inspect U1 and U2. Both send the **main** 127-bit PRBS7 pattern at **500 Mb/s**. One unit interval (UI) is 2 ns. Open **Simulate → Sweeps…** to check the two saved values of **Start delay** for U2, **0 ps** and **1000 ps**.
3. Select each rail in turn. Check that **Rail noise limit** is **25 mV** and **Compare with ideal rails** is enabled. Leave the supplied values in place.
4. Set **Engine** to **Accurate** and **Corner** to **Typical**. Press **F5** to run both cases.

To use the ZIP above, extract the whole archive and choose **File → Open…**. Open `ExampleDesigns/Multiport_PDN/02_Simultaneous_Switching.whatif`. Keep `shared.s3p`, `shared.ports.json` and `switch.ibs` in the same folder. Both circuits use a synthetic IBIS driver and an analytical PDN.

## Check the supply limit

1. In **Results → Table**, locate the two **VR3 (supply rail)** rows. Scroll right to **Supply droop mV**, **Rail noise mV** and **Rail limit mV**.
2. Compare `U2.delay_ps=0` with `U2.delay_ps=1000`. The first run deliberately fails on VR1 and VR3. Both receivers pass in each run.
3. Check the full 254 ns record against these peak values. In this example the largest excursion on each rail is a drop, so **Rail noise mV** equals **Supply droop mV**.

| U2 start delay | VR1 droop | VR2 droop | VR3 droop | VR3 at 25 mV |
| --- | ---: | ---: | ---: | --- |
| 0 ps | 27.3 mV | 22.1 mV | 26.5 mV | Fail by 1.5 mV |
| 1000 ps | 16.9 mV | 14.8 mV | 16.1 mV | Pass by 8.9 mV |

![The two VR3 rows show the change from fail to pass. The capture includes all ten rows and omits unrelated columns.](pdn-switching-table.png "0.5 47.9 98.9 8.2,0.5 89.0 98.9 8.2")

## Compare the switching currents

1. Select the **VR3 (supply rail)** row for the **0 ps** run in **Table**. In **PDN → Port current**, inspect the peaks on ports 1 and 2. Both draw from the shared path at the same time. In **Contributions**, observe port **3** and compare sources **1** and **2**.
2. Select the **1000 ps** run. Zoom in near **97 ns** in **Port current** and enable **Cursors**. Compare the peak times. The two drivers still draw about 24 mA each at their peaks.
3. Change to **Supply voltage** and inspect VR3. The minimum rises from about **1.7735 V** to **1.7839 V**. Separating the edges reduces the peak drop by about **39%**.

![With U2 delayed, the port 1 current peaks at 96.57 ns and the port 2 current peaks at 97.57 ns. Port 3 remains unloaded.](pdn-switching-current.png)

The [interactive plot](#pdn-plot) shows the first **28 ns** at the original sample spacing. Select **Go to 10.5 ns** and switch from **VR3 droop** to each **Port current** view. At this instant the delay reduces the port 2 current from **23.26 mA** to **0.00 mA**. The 0 ps case crosses the red dashed limit. The full run reaches its largest VR3 drop at **252.5 ns** in both cases. The earlier peaks agree to within 0.001 mV.

## Measure the receiver eye

1. Open **Results → Eye**, set **Receiver** to **RX1.in** and enable **Compare ideal**. Select the **0 ps** case under **Run**.
2. Read the coupled eye height and width beside the ideal supply result. Change **Run** to the **1000 ps** case and repeat. Each eye is centred independently. In **Table**, read **Edge delay vs ideal rails ps** on the VR1 row to check U1's timing shift.

![At 0 ps delay the coupled eye on the left is 3.64 mV shorter than the ideal eye on the right.](pdn-switching-eye.png "0.2 5.9 62.5 11.6")

| U2 start delay | Ideal height | Coupled height | Coupled width |
| --- | ---: | ---: | ---: |
| 0 ps | 1000.0 mV | 996.4 mV | 0.9972 UI |
| 1000 ps | 1000.0 mV | 995.4 mV | 0.9980 UI |

The staggered case meets all three supply limits. RX1 loses about **1 mV** of eye height and gains about **0.0008 UI** of width compared with simultaneous switching. Check both against the receiver specification. The 25 mV limit is a teaching value for this circuit.

## Test a different switching pattern

1. Select U2 and change **Data** from **main** to **other**. Press **F5**. Repeat the supply and eye checks. With different bit patterns the drivers no longer switch together on every transition, so the benefit of a fixed delay can change.
2. Reopen the packaged design without saving to restore the original sweep. For a single [Transient Simulator](../../guide/transient-simulator/) run, set **Start delay** on U2 explicitly. The simulator uses the block value for that run.

## Apply the comparison to a board

1. In FYPA, place one probe at each device on the shared supply. Export the loaded network to retain package and die effects, or export the board alone to add those effects in SI Lab. Keep the matching `.ports.json` file with the Touchstone model.
2. In SI Lab, add **Multiport PDN**, load the file, enter the nominal voltage and select **Create supply rails**. Check port numbers and reference points. Assign each IBIS driver's **Supply rail**. Leave a mapped rail without a driver to monitor its voltage.
3. Include each local impedance and decoupling component only once. The shared network uses a common return. Model local return paths separately to assess ground bounce.
4. Set limits from the actual component specifications. Run **Accurate** and review warnings, frequency coverage and the [IBIS supply current data](../../guide/ibis-models/index.html#include-supply-noise) before comparing the results.
