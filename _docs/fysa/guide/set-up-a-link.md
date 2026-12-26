In **What-if mode** you draw a link as blocks joined by wires, so you can test an idea before there is a board. To analyse a design that is already routed, use [Board mode](../board-set-up/).

## Start a new link

On the FYSA start page, find **What-if** and click **New…**. The templates already contain connected blocks.

| Template | Use it for |
| --- | --- |
| **LVDS point to point** | A differential driver, a 100 Ω pair and a terminated receiver |
| **Single-ended point to point** | One driver, one line and one receiver |
| **Multi-drop bus** | One driver with several receivers along the line |
| **Crosstalk** | Coupled lines with an aggressor and a victim |
| **Blank** | Your own circuit |

![New and Open are on the What-if card. Board mode is on the left.](launcher.png "53.6 84.6 8.8 4.7")

## Add and connect blocks

Double-click a block in **Blocks**, or drag it onto the sheet. Drag from one pin to another to draw a wire. Join three or more pins at one point to make a branch.

![The palette holds drivers, receivers, lines and passive parts.](place-blocks.png "0.0 6.0 19.7 32.1")

Select a block to edit it in the **Inspector**. You can type a value with a unit, such as `2.5 in` or `1.2 ns`, and FYSA converts it.

| Action | Control |
| --- | --- |
| Fit the schematic to the window | **Home** |
| Delete a block or wire | **Delete** |
| Duplicate a block | **Ctrl+D** |
| Tidy the layout | **Edit > Re-layout Schematic** |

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

## Add passive parts and stubs

**Resistor**, **Capacitor** and **Inductor** can sit in series with a line. **Termination** connects a node to ground, a supply or a divider. For a stub, connect a second transmission line to the same node and leave its far end open.

## Save the link

Choose **File > Save As…** (**Ctrl+Shift+S**). The `.whatif` file stores the blocks, wires, stimulus, engine, corner and sweeps. It stores the location of an IBIS or Touchstone file and does not copy its contents, so keep those files with it.
