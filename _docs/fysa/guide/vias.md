In **SI Lab**, a **Via** block stands for a plated hole that takes a signal from one layer to another. Its barrel has its own impedance. Any barrel beyond the layers in use is a stub.

## Add a via

1. Open **Blocks** and drag **Via** onto the line where the signal changes layer. Release it when the wire is highlighted. For a pair, hold **Shift** as you drop it, which inserts a via in both legs.
2. To place it part of the way along a trace, split the trace into two lines and put the via between them.
3. Double-click the via and enter its dimensions.

| Field | Meaning |
| --- | --- |
| **Length between the two layers** | The part of the barrel that carries the signal |
| **Stub beyond a** | Barrel left over past the first layer |
| **Stub beyond b** | Barrel left over past the second layer |
| **Drilled hole diameter** | Size of the hole |
| **Antipad diameter** | Clearance hole in the planes around the barrel |
| **Dk** | Dielectric constant of the board |

![V1 joins two layers 0.3 mm apart in a 1.6 mm board, which leaves a 1.3 mm stub. The link is the 33 Ω version of the first tutorial, with its line in two halves.](via.png "73.4 31.4 26.2 20.0")

If you already know the impedance of the barrel, set **Defined by** to **impedance** and enter it.

## Read the result

After a run, the bottom of **Properties** gives the impedance, the delay and the frequency at which the longer stub resonates. In this example the impedance is **32.2 Ω** and the stub resonates at **28.1 GHz**. A stub removes most of the signal near that frequency, so it should be well above the frequencies in your data.

The effect here is small. The link runs at 500 Mb/s with 500 ps edges and still passes with a margin of **800 mV**.

## Try a shorter stub

Back-drilling removes most of a stub. Click **⇄** beside **Stub beyond b** and enter a list such as `0, 0.25, 0.65, 1.3` to compare the lengths. Use **0** for no stub, or the length that your fabricator leaves.

## Know the limits of a via block

The standard block models the barrel as a lossless line. It omits the pads, the return path between planes and coupling between the two barrels of a pair.

To inspect the return current and compare stitching patterns, select the via and open the [Transient Simulator](../transient-simulator/). For a via on a finished layout, [solve it in 3D](../board-vias/index.html#solve-a-structure-in-3d) in Board mode.
