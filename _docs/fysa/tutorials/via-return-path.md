Select **Jump to 265 ps** to pause at the nearest saved frame. In A, current spreads across the inner face of the upper ground plane. In B, most of the visible current stays close to the signal via. Clear **L2 current arrows** to see the electric field between the planes. The graph shows the signed voltage at P1. The labels above the boards give the largest absolute voltage in each run.

**The example comes with FYSA.** Choose either starting point below. The ZIP is optional. Use a build with **Simulate > Transient Simulator…**. This tutorial uses the built-in solver and needs no separate openEMS installation.

## Start in Board mode

1. On the FYSA start page choose **Try an example board…**. Under **Boards**, select **Via transition** and click **Open**.
2. In **Signals**, select **VIA_TEST**. Follow the trace from U1 on the top layer, through the central via, to U2 on the bottom layer.
3. Choose **Simulate > Transient Simulator…** or press **Ctrl+Shift+T**. Check that **Circuit** shows **Selection • VIA_TEST** and that the selected via is **VIA**.
4. On **Via**, check that both references are **GND** and **Stitching** is **As drawn**. The two planes have the same net name but no copper connection between them. Continue to [Set the pulse](#set-the-pulse).

![The Board window with VIA_TEST selected and the Transient Simulator command on the Simulate menu.](transient-board.png "0.6 64.4 18.1 2.9,13.4 3.2 16.1 3.2")

If using the ZIP, extract it first. Choose **Open Design…** and open `ExampleDesigns/Via_Transition/Via_Transition.kicad_pcb`. Keep `Via_Transition.example.fysa` beside it so FYSA can read the driver and receiver settings.

## Start in SI Lab

1. On the FYSA start page choose **Try an SI Lab example…**. Under **SI Lab designs**, select **Via transition circuit** and click **Open**. For the ZIP, use **File > Open…** in SI Lab and select `Via_Transition.whatif` in the same folder as the board.
2. Follow the schematic from **TX** through **Top**, **V1** and **Bottom** to **RX**. Select **V1** and choose **Simulate > Transient Simulator…**.
3. Keep the current circuit selected. Check that **Via** shows **V1**. Under **Via**, choose **As drawn**. The signal via is at (15, 7.5) mm on a 30 × 15 mm plane pair.

For a quick run without opening a design, choose **Demo • four-layer via** in the simulator's **Circuit** list. Use the SI Lab example if you want to save edits to the schematic.

## Set the pulse

1. In the top row, set **Solver** to **3D fields • built-in**. The list is to the left of **Run transient**. In FYSA 1.5.0 it has no label.
2. On the **Stimulus** tab, leave **Replay loaded TX from circuit** and **Finer 3D mesh** clear. These boxes are at the bottom of the tab and appear only with a **3D fields** solver.
3. Set **Drive** to **Pulse**. Use the following values in both runs.

![The Solver list in the top row and the two boxes at the bottom of the Stimulus tab.](transient-solver.png "60.6 1.1 29.9 4.1,1.4 46.7 24.0 6.3")

| Setting | Value |
| --- | ---: |
| Duration / sample interval | 1 ns / 2 ps |
| Low / high | 0 V / 2 V |
| Delay | 50 ps |
| Rise / fall | 40 ps / 40 ps |
| Pulse width | 100 ps |
| Source / load | 50 Ω / 50 Ω |

4. On **Probes**, keep the first probe, **P1**, about 6 mm to the right of the via. SI Lab uses (21, 7.5) mm. Board mode derives a slightly smaller rectangle from the copper and places P1 at about (20.98, 7.49) mm.
5. Click **Run transient**. On **Field view**, select **E + surface current** and **L2 inner**. Colour shows electric field magnitude halfway between the planes. Arrows indicate current direction on the selected face.

The mouse moves the field view as it does the 3D board. Drag to pan, hold **Shift** and drag to orbit, and scroll to zoom. **Reset view** restores the starting view.

Double-clicking the field view adds a probe. Select an unwanted probe in the view or on **Probes** and press **Delete**.

## Add four return vias

1. With the first result displayed, tick **Pin A**. This holds the original result and locks the colour scale.
2. On **Via**, set **Stitching** to **4 vias** and **Radius** to **1.2 mm**. Keep the same pulse, mesh, time settings and probe position. Click **Run transient**.
3. Click **Pause** and drag the cursor to about **265 ps**. Compare the area occupied by the field in A and B. Use **Surface current** to inspect the outer and inner faces of each plane.
4. In the voltage plot, show **A · Planes 1** and **B · Planes 1**. Hide the port traces if they obscure the smaller plane voltages.

![Pin A keeps the original on the left. The right-hand run uses four return vias on a 1.2 mm radius. Both cursors are at the same time.](transient-silab.png "1.4 12.9 24.0 6.9,26.4 57.7 4.1 3.0")

## Measure peak plane voltage

Click **CSV** in the scope. In each plane voltage column, take the largest absolute value over the full record and multiply volts by 1,000 to obtain millivolts. The displayed field frames sample only part of that record. [Download the SI Lab P1 traces in mV](../../../../assets/docs/fysa/transient-p1.csv) to compare against the values below.

| Standard mesh, 1 ns | No returns | Four returns |
| --- | ---: | ---: |
| Board mode | 147.0 mV | 18.6 mV |
| SI Lab | 146.9 mV | 18.6 mV |

These values need a FYSA build newer than 1.5.0. The coarser mesh in 1.5.0 gives about 120 mV and 21 mV.

In SI Lab, P1 reaches −147 mV at about 418 ps without local returns and +19 mV at about 466 ps with four. The peak falls by about **87%** at this probe. The rising edge initially drives current along the upper reference plane. At the signal via, the return path changes planes. The added vias provide a nearby conductive path, reducing how much current spreads across the plane pair.

## Compare placement and edge rate

Clear **Pin A**. In SI Lab, change one setting at a time and rerun **3D fields • built-in**.

| Four returns | Radius | Rise and fall | Peak at P1 |
| --- | ---: | ---: | ---: |
| Baseline | 1.2 mm | 40 ps | 18.6 mV |
| Move the vias outwards | 2.4 mm | 40 ps | 43.1 mV |
| Restore the radius and slow both edges | 1.2 mm | 80 ps | 13.7 mV |

For the last run, keep the pulse width at 100 ps. The longer ramps also shorten the time spent at the high level. This comparison applies to that pulse shape.

## Compare return paths at equal current

1. Restore both edges to **40 ps**, the radius to **1.2 mm** and **Stitching** to **As drawn**.
2. Set **Solver** to **Compare return paths**. On **Stimulus**, tick **Use finite via in circuit**, set **Bandwidth** to **10 GHz** and click **Run transient**.
3. Read **Peak (mV)** in **Return paths**. For the SI Lab example, expect approximately 144 mV with no stitches, 72 mV with one, 43 mV with two and 13 mV with four. **Optimised** searches a limited set of positions and gives about 2 mV here.
4. Double-click a row to load that geometry and recalculate the circuit. Check the candidate positions against the actual copper and drill clearances.
5. In SI Lab, use **Apply via to SI Lab** only if you want to keep that geometry. Save the schematic to retain the change. Board mode leaves the PCB untouched.

![The Return paths table compares replacement patterns using the same injected current. The highlighted row has four stitches.](transient-returns.png "60.6 1.1 29.9 4.1,26.8 29.6 40.2 3.4")

The table uses a rectangular plane model driven by the same current in every case. The 3D solver recalculates fields and currents for each geometry. Compare rows within one model. For the 3D result, repeat both runs with **Finer 3D mesh** and read [mesh sensitivity and model limits](../../guide/transient-simulator/index.html#check-mesh-sensitivity).

## Check a neighbouring signal

The demo has one signal via. On a board with several transitions, select the driven signal and a quiet route sharing its plane pair. Set **Solver** to **Circuit + plane voltage** and enable **Probe neighbouring vias** on **Probes** to measure plane noise at nearby via locations. To calculate a quiet receiver's voltage, include its driver, route and termination, enable **Use finite via in circuit** and **Include other vias on this plane pair**, then inspect the receiver pin. A plane probe alone cannot give that receiver voltage.

The experiment was inspired by [Robert Feranec and Eric Bogatin's demonstration](https://www.youtube.com/watch?v=2UKfWowTvOs). FYSA uses an original example with estimated dimensions. All figures on this page are simulations of that example.
