In **SI Lab** you draw a link as blocks joined by wires, so you can test an idea before there is a board. To analyse a design that is already routed, use [Board mode](../board-set-up/). FYSA v1.4.0 and earlier call this mode **What-if**.

## Start a new link

On the FYSA start page, find **SI Lab** and click **New…**. The templates already contain connected blocks.

| Template | Use it for |
| --- | --- |
| **LVDS point to point** | A differential driver, a 100 Ω pair and a terminated receiver |
| **LVDS with breakouts** | A differential pair with separate 50 Ω lines on P and N at each end |
| **Single-ended point to point** | One driver, one line and one receiver |
| **Multi-drop bus** | One driver with several receivers along the line |
| **Crosstalk** | Coupled lines with an aggressor and a victim |
| **Blank** | Your own circuit |

![New and Open are on the SI Lab card. Board mode is on the left.](launcher.png "53.6 81.2 8.8 4.2")

## Add and connect blocks

Click **Blocks** above the sheet to show the palette. Double-click a block, or drag it onto the sheet. Drag from one pin to another to draw a wire. Join three or more pins at one point to make a branch.

![The palette holds drivers, receivers, lines, vias and passive parts.](place-blocks.png "42.8 15.1 6.8 5.2,0.0 16.6 14.0 80.3")

To insert a series part, line or via, drag it onto an existing wire and release it when the wire is highlighted. You do not need to delete the wire first.

Double-click a block to open its **Properties** in the **Inspector**. The main values of the selected block are also above the sheet. You can type a value with a unit, such as `2.5 in` or `1.2 ns`, and FYSA converts it.

| Action | Control |
| --- | --- |
| Fit the schematic to the window | **Home** |
| Move around the sheet | **Pan**, at the bottom right |
| Choose which names and values are shown | **Display**, at the bottom right |
| Delete a block or wire | **Delete** |
| Duplicate a block | **Ctrl+D** |
| Tidy the layout | **Edit > Re-layout Schematic** |

## Choose a view

The buttons above the sheet change what surrounds the circuit. They do not change the circuit.

| View | Shows |
| --- | --- |
| **Draft** | The drawing alone, for editing |
| **Probe** | The circuit with its results below. The first run opens this view |
| **Compare** | Two results together. See [Compare two versions](../compare/) |

A badge under each receiver shows **PASS** or **FAIL** and its smallest margin.

## Describe the line

Select the line and set **Defined by**. Start with **simple** if you know the impedance and length.

| Defined by | Values needed |
| --- | --- |
| **simple** | Impedance, length, effective Dk and loss |
| **stackup** | Trace width, copper and dielectric. The field solver finds the impedance |
| **rlgc** | Inductance, capacitance and loss per millimetre |
| **touchstone** | An S-parameter file, for a measured or simulated line |

The effective Dk sets the speed. The default of **3.6** gives a delay of **6.33 ps/mm**. The default **Loss** is zero, so enter a loss for a long or fast link.

Tick **Differential pair** for two coupled legs. The line then needs a **Differential impedance** and a **Common-mode impedance**.

## Wire a differential pair

Add a **Driver**, a **Transmission line** and a **Receiver** from **Blocks**. Tick **Differential** in the **Properties** of the driver and the receiver, and **Differential pair** in those of the line. Each block then has a **P** pin above an **N** pin. Hold **Shift** and drag from P to P to wire both legs together. Drag without **Shift** to wire one leg. To insert a line into both legs of an existing pair, hold **Shift** as you drop it on either wire.

To give the legs different lengths, connect each one to its own **Transmission line**. The **LVDS with breakouts** template shows this. Use **Coupled lines** when you want to include the coupling between separate conductors.

![Each leg has its own 8 mm line at both ends of the pair. Change one length to add skew.](split.png)

## Add passive parts and stubs

**Resistor**, **Capacitor** and **Inductor** can sit in series with a line. **Termination** connects a node to ground, a supply or a divider. For a change of layer, use a [**Via**](../vias/). For a stub, connect a second transmission line to the same node and leave its far end open.

## Save the link

Choose **File > Save As…** (**Ctrl+Shift+S**). The `.whatif` file stores the blocks, wires, stimulus, engine, corner and sweeps. It stores the location of an IBIS or Touchstone file and does not copy its contents, so keep those files with it.
