The board tells FYPA where current can flow. The schematic can tell it which terminals drive a rail and how much each load draws. Check both before spending time on the mesh.

## Read a KiCad project

Keep `Board.kicad_pcb`, `Board.kicad_pro` and `Board.kicad_sch` together under the same base name. Include any sub-sheets. Open the board or project with **File > Open Design…**. FYPA identifies a KiCad design by the board.

On your own design, update the PCB from the schematic after changes to footprints, pins or electrical properties. Refill zones and save the PCB in KiCad before loading it again. If a board arrives on its own, inspect **Topology** for missing roles. You can add the electrical setup on **Board** even when **Sources & Sinks** has no compiled schematic netlist.

For the small KiCad example, select U2 in **Edit**. A locked **SINK · 1 A** entry means the import already supplied this load. FYPA labels it as defined in the schematic. On this particular board the `PDN_*` fields are stored on the footprints in the PCB file.

![The locked form identifies the source of the setup and gives the P and N nets.](sch-U2.png "3 28 94 32")

## Check an Altium assembly

Extract the linked Altium Sandbox and open `Sandbox.PrjPcb`. Keep `Main.SchDoc` and `Sandbox.PcbDoc` with the project. If FYPA offers several boards, choose the one whose assembly you are analysing. On a project with variants, compare **Properties > Assembly variant** with the fitted bill of materials.

This example has **26 PCB components**, **52 pads**, **five vias** and **four copper layers**. On **Sources & Sinks > Sources & regulators**, select J1. Confirm the output net `P1V_1W100L`, the **1 V** value and pad 1.

![A schematic entry is locked until you choose Override. Check the part, rail and selected output pins first.](al-sources.png "1 14 98 7,13 29 86 27")

Select **Sinks** and locate J2 on the same rail. A missing link on a variant can leave a load disconnected even if the board artwork is identical. Check **Bridges** for any fitted links before changing the electrical roles.

## Read a schematic instruction

A directive is a set of part properties. These are the essential fields for the two-net KiCad example. The names entered on a real schematic must match the nets at the pads.

| Field | U1 | U2 |
| --- | --- | --- |
| `PDN_ROLE` | `SOURCE` | `SINK` |
| `PDN_V` | `5V` | Leave unset |
| `PDN_I` | Leave unset | `1A` |
| `PDN_P_NET` | `+5V` | `+5V` |
| `PDN_N_NET` | `GND` | `GND` |

Use **Override** in the table or **Unlock to edit** in the board editor to try a different value locally. An applied override replaces that instruction for the solve. Avoid adding a second load on the same pads unless both currents are genuinely present.

## Reconcile a changed design

After a layout update, reload with **Ctrl+R**. Check the selected board and assembly, compare the pin counts with the old run, then review new warnings. If the results still reflect an earlier setup, open a separate copy with **File > Open Design (Clean)…**. This sets aside the saved setup beside the board and ignores the cached result. Save the current project before using it.
