In **Board mode**, FYSA models each via, surface pad and gap in a reference plane from the copper of your design. This page explains the settings that affect them, and how to solve one in 3D when the fast model is not enough.

To compare return via positions over time, select the signal and open the [Transient Simulator](../transient-simulator/). The [four-layer tutorial](../../tutorials/via-return-path/) shows how to measure the voltage between the reference planes.

## Check the via and plane settings

Open **Simulation > Settings** and find **Channel**. The defaults suit most boards.

| Setting | Effect | Default value |
| --- | --- | --- |
| **Model surface pads** | A pad is wider than its trace, so it causes a brief dip in impedance | On |
| **Via antipads from the copper** | Uses the clearance in the real planes for the impedance of a barrel | On |
| **Vias from their fields** | Solves the capacitance of a via and the path of its return current through nearby vias. Off: a coaxial line | On |
| **Via pad capacitance** | Adds the capacitance of each via pad to the planes around it. Only used with **Vias from their fields** off | Off |
| **Model plane gaps** | Adds the effect of a slot, void or split under a trace, including coupling between traces that cross it | On |
| **Width steps and open ends** | Adds the capacitance and inductance where an outer trace changes width or ends open | On |
| **Ground copper beside traces** | Solves a single trace with the ground or supply copper poured close beside it | On |
| **Use 3D results** | Uses the results of **Solve in 3D** in place of the fast models | On |

## Set back-drilled vias

Back-drilling removes the unused end of a via barrel. FYSA reads it from a KiCad 10 design. For other designs, tell FYSA which nets are back-drilled.

1. Type the nets in **Back-drilled nets**, separated by commas. You can use `*` for any text, such as `PCIE_*`.
2. Enter your fabricator’s figure in **Stub left by back-drilling**. The default of **0.25 mm** is a placeholder.
3. Click **Run**. Check the remaining stubs on **Signal Integrity > Via stubs**.

## Solve a structure in 3D

**Solve in 3D** cuts a small piece out of the board and solves its fields fully. It can solve a via, the two vias of a pair, a trace crossing a plane gap or the footprint of a part. It uses openEMS, a separate free program that FYSA downloads when you ask for it.

1. On **Board**, select a signal. This example uses **SPI_CS** on the demo board.
2. Choose **Simulate > Solve in 3D…**.
3. The first time, click **Download openEMS…**. This needs 64-bit Windows and is a 65 MB download. If you already have the program, click **Choose Program…**.
4. Select a structure in the list. Check the copper and the numbered ports in the preview.
5. Read the estimated time beside **Check with a coarser mesh**, then click **Solve**. You can carry on working while it runs.

![The first via of SPI_CS is solved. The solid traces are the 3D result and the dashed traces are the fast model.](solve3d.png "0.4 3.9 38.5 21.5,83.3 45.1 6.2 3.7")

Read the sentence below the settings. It says how closely the fast model agrees. Here it does not describe the via well, because no ground via is nearby to carry the return current. **S-parameters** and **TDR** show the two results together.

## Use the 3D result

A result for a via or a plane gap replaces the fast model in later simulations. Click **Run** to update them. A result for a footprint is only for viewing and export.

If you change the copper or stackup near the structure, FYSA marks the result **Out of date** and stops using it. **Remove Result** returns to the fast model. **Export Touchstone…** saves the result for another tool.

## Know the limits of a 3D result

Tick **Check with a coarser mesh** to see how much the result depends on the mesh. The solver has been compared with finer runs of the same program and not with measurements. FYSA cannot yet solve a via that sits in a component pad. It also leaves out copper roughness and nearby vias of other signals.
