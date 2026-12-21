Follow the path from a connector into the board. If the rail name changes across a fuse, ferrite bead or current shunt, FYPA needs to know how the two pieces of copper are connected at DC.

## Decide what the part represents

| Physical connection | DC model | What stays visible |
| --- | --- | --- |
| Net tie or ideal fitted link | Join the nets | One continuous rail |
| Shunt, winding or resistive link | SERIES with a positive resistance | Voltage on each side |
| Unfitted option or open switch | Leave open | Separate conductors |

Use the resistance at the current and temperature being assessed. A marking of **600 Ω at 100 MHz** on a ferrite bead describes impedance at that frequency. Look up its DC resistance before entering a value.

## Check automatic connections

Open **Bridges**. Set **Show** to **All parts**. Inspect the part, pins, nets and state. Confirm the assembly selection first. A populated zero-ohm option can bypass the device you intended to measure.

![The project threshold is expressed in ohms. The table lists parts that can connect two nets.](bridge-options.png "8 7 30 34,72 7 23 34")

FYPA can join net ties and zero-ohm links automatically. It also recognises eligible two-pad resistors on different nets up to the **Auto-SERIES** threshold, **0.1 Ω** by default. The resistance must be recognisable and an explicit electrical instruction takes precedence. Set the threshold to zero to disable automatic low-value resistor handling, or review the individual row.

Open the **Altium Sandbox** for a control measurement. Select `P1V_1W100L` on **Nodes**. J1 and J2 are already joined by a track on the same net. No series component is needed to account for its **47.10 mV** loss at 1 A.

## Enter a measured resistance

For a real two-terminal device, select its row under **Bridges** and set its resistance. Alternatively open the **Board** editor, click the component and select **SERIES**. Choose the net on each side and check the physical pads. Enter `0.01` for a **10 mΩ** shunt, then apply and solve. A free marker has no component pins to bridge.

![For a 10 mΩ part enter 0.01 in the resistance field.](resistance.png "28 3 70 92")

Estimate the consequence before changing the model. At **1 A**, a 10 mΩ shunt in series with the Sandbox track would add **10 mV** and dissipate **10 mW**. The combined feed would lose about **57.10 mV**. This is a hand calculation for a proposed part. The downloaded track has no fitted shunt.

## Check that current crosses the part

Read both terminal voltages on **Nodes**. Divide their difference by the entered resistance and compare with the expected branch current. If the drop is nearly zero, look for an alternate fitted link, an unintended copper connection or a load left out of the solve.

If FYPA reports that both sides already form one net, inspect the other bridges it names. Account for every parallel route before assigning a finite resistance to one branch. Recheck **Topology** after any change to automatic links.
