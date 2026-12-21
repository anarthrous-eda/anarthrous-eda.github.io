Heat moves sideways through a copper plane and across the board through laminate, pads and vias. To decide which detail matters, follow the path from the hot part to the next plane. Start with the foil thickness, the insulating gap and any plated holes that bridge it.

## Read the cross-section

Open the [four-layer sandbox](../sandbox-board/) and choose **Stackup** in the main window. Select the thick central ply in the drawing. The table identifies **Dielectric 2**, between the two internal planes. Thin plies have a minimum drawing height, so read thickness from the table.

![The central 1.095 mm ply accounts for 71.4% of the through-board resistance in this stack. The thickness total includes both soldermask layers.](layer-stack.png "16.9 1.7 16.5 12.5,24 50.2 69 6.7")

Add up the copper thicknesses in millimetres. Two outer layers at 0.035 and two inner layers at 0.0175 give **0.105 mm**. The three dielectric gaps add **1.495 mm**. Together they give the **1.600 mm** board in the sandbox editor. The Stackup total includes another 0.020 mm of soldermask on each face, bringing it to **1.640 mm**.

## Read the conductivity columns

- **k in-plane** describes spreading along a ply. A continuous copper plane can carry heat well beyond the part. A gap in that plane can force a detour.
- **k through** describes conduction across the thickness. Here the generic FR-4 uses **0.81 W/(m·K)** in plane and **0.29 W/(m·K)** through the board.
- **Through-board resistance** shows the share of the stack’s resistance in each ply. The 71.4% figure describes the layered stack. It does not say that 71.4% of a part’s heat passes through that ply. Vias give heat a parallel route.

## Apply fabrication data

Click a laminate material to choose a replacement. Double-click a thickness to edit it. **Auto mirror** applies subsequent changes to the matching ply on the opposite side. Leave it off for an asymmetric construction. The amber comparison marks show differences worth checking against the drawing.

Use the key below the table to select all plies of one type. Clear the selection before editing a single row. In a CAD project, use the reset arrow beside an edited thickness to recover the design value.

## Test the via plating

Switch to a working copy of the **QFN 10 W (KiCad)** download. Open **Conditions > Materials and vias**. The drill diameter describes the hole. The plating thickness describes the copper wall that carries heat between layers. Use the fabricator’s finished plating figures for each via type.

![Keep copper barrels enabled. Edit the through and component hole plating for this trial, leaving the blind and buried via settings alone.](page-materials.png "29 25.1 46 6.6,29.1 32.1 69.6 5.6")

Run U1 at **10 W** in still air at **25 °C**, horizontal, components up, radiation on, **Correlations (fast)** and **Standard** mesh. Change just the through plating and rerun. Scroll right on **Temperatures** for **Vias (W)**.

| Through plating | Heat through vias at U1 | U1 junction |
| --- | ---: | ---: |
| 0.025 mm (25 µm) | 7.31 W | 173.4 °C |
| 0.015 mm (15 µm) | 6.85 W | 181.3 °C |

The thinner wall carries less heat and costs about **7.9 °C** at the junction. Restore **0.025 mm** for the other examples. Check the via fill separately. An epoxy plug and a copper-filled bore give very different paths through the board.
