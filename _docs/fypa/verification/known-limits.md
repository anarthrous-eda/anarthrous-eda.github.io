Every tool has places where it is wrong. These are the ones found in FYPA so far. **None of the errors in the first table gives a warning**, so read them before you rely on a tight margin.

## Errors to allow for

| Where | What FYPA does | Safe direction? |
| --- | --- | --- |
| Component pads | Leaves out half to one square of copper per pad. At 10 A in 1 oz, 2 to 4 mV is missing | **No**, drop reads low |
| Solder and leads | Not modelled at all | **No**, drop reads low |
| Busiest via of an array, 2 oz on a thin board | Reads 1.2 to 3.5 % low | **No**, current reads low |
| Plane crossed by current passing many vias | Reads 1.4 to 6.2 % low over that area | **No**, drop reads low |
| Necks and thermal reliefs, default mesh | Read 1.3 to 1.4 % low | **No**, drop reads low |
| Hatched pour | Reads 1.07 to 1.33 % low, or 2.83 % with a 0.1 mm mesh | **No**, drop reads low |
| Report's peak current density | 4.2 % low beside a 2 mm hole, 18 % beside a 0.5 mm hole | **No**, reads low |
| One via in 2 to 4 oz copper, or a microvia | Resistance reads 1.9 to 7.2 % high | Yes, drop reads high |
| Capacitor mounting inductance | Between {{capacitor.board_low}} low and {{capacitor.worst_high}} high | Mostly, {{capacitor.count_high}} of {{capacitor.count}} read high. **No** with vias in the pads |
| Clearance holes wider than 0.2 mm round a capacitor's vias | Left out. About 14 % low at 0.4 mm, with vias in the pads | **No**, reads low |
| Plane inductance in the Capacitors tab | With 35 µm planes on a 0.1 mm dielectric, 18 % low below about 1 MHz | **No**, reads low |

A sharp inside corner has no finite current density. The number FYPA shows there depends on the mesh.

## What a real board adds

A finished board is never exactly the drawing. These changes were solved on the Sandbox, one at a time. They are larger than most errors on these pages.

| Change | Effect on the drop |
| --- | --- |
| Outer copper is really 47.9 µm, not the 35.56 µm drawn | 25.8 % lower |
| Board at 70 °C, not 20 °C | 19.7 % higher |
| A 1 mm trace etched 20 % too narrow | 25.0 % higher |
| Via plating is 20 µm, not 25 µm | 8.6 % higher, on a path of two vias |

**Enter the finished copper thickness and the working temperature.** They matter more than the mesh. With those entered and 25 µm plating, we expect a measured board to agree within about 10 % on pours and via paths. That is an estimate. It has not been tested.

## What has not been checked

- **No bench measurement** of our own, for DC or AC.
- **No comparison on a complete, real product board.** The cases are test shapes and an example board.
- **3D shapes:** filled and capped vias, a via at a plane's edge, clearance holes round other nets' vias and sloping etched edges.
- **Internal planes and drill files** against Altium's own Gerbers.
- **The newest test copper on the Sandbox** was written into the file by a script. Altium's design rule check has not been run on it.
- **AC:** split planes, crowded holes under a capacitor, neighbouring capacitors, and the chip's own vias.

## What changed after v2.8.0

The current download is {{version.release}}. These errors were found by this work and fixed afterwards, so **they are still in {{version.release}}**:

| In {{version.release}} | Effect |
| --- | --- |
| Current passing a via takes a shortcut across it | Drop across a field of vias 14 to 34 % low. Busiest via up to 6.7 % low |
| Hatched pours are meshed too coarsely | Drop 12.6 % low on the test hatch |
| Capacitor trace inductance is overestimated over deep planes | More than five times too high in the worst case |
| Pairs of vias in the capacitor loop | 20 to 91 % low |
| Planes under a capacitor are taken as deeper than they are | 10 to 14 % added to its loop on a 0.2 mm dielectric |
| Spreading under a capacitor depends on the size of the clearance holes | Up to 3.5 times too high, or 22 % low |
| Loss and current density after a self-heating solve | Too high in hot copper. Loss 6.65 % high on a test with an 82 K rise |
| Report's peak current density | Changes with the mesh. It could move by -32 % to +7 % |

The full list, with the evidence for each, is in [FYPA's validation document](https://github.com/anarthrous-eda/FYPA/blob/{{version.commit}}/docs/validation.md#known-limits).
