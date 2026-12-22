FYPA reads the board file directly. Its copper was compared with the Gerber files that the CAD tool writes for the same board.

![The Top copper of the Altium Sandbox as FYPA builds it, on the board revision used for this comparison.](fig:copper)

## Copper outlines against Altium and KiCad

```case
title = "Area difference on the Altium Sandbox"
kind = "Altium's own output"
reference = "Gerbers written by Altium for the Sandbox. Areas of every pour, track and pad on the layer."
columns = ["", "Altium", "FYPA", "Difference"]
rows = [["Top", "3325.9635 mm²", "3325.9948 mm²", "0.0031 %"], ["Bottom", "31192.0246 mm²", "31192.0250 mm²", "0.0000 %"]]
plain = "The difference is the area covered by one but not the other, so errors cannot cancel."
mesh = "Curves drawn finely on both sides, so that only real differences are left."
source = "docs/validation.md#geometry-against-altiums-gerbers"
```

![Largest displacement of any copper edge. The last bar confirms that a deliberate 15 µm shift is detected.](fig:edges)

The same comparison on the KiCad Sandbox, against the Gerbers KiCad writes, gives 0.0073 % on the front and 0.0000 % on the back. No edge is out by more than 0.5 µm.

At FYPA's normal settings a curve is drawn as short straight lines. That can move an edge by up to 20 µm and costs 0.1 % of the Top layer's area. It changes the resistance of a route made mostly of arcs by about 0.2 %.

## Altium and Gerber import

FYPA can open the Altium project or its Gerber files. The table compares the resistances solved from each.

| Test copper | From Altium | From Gerber | Difference |
| --- | --- | --- | --- |
| Strip, 1 mm × 100 mm | 47.1166 mΩ | 47.1166 mΩ | 0.000 % |
| Strip, 10 mm × 100 mm | 5.2718 mΩ | 5.2718 mΩ | +0.001 % |
| Two layers and two vias | 15.0173 mΩ | 15.0173 mΩ | 0.000 % |
| Chain of arcs | 97.5691 mΩ | 97.5743 mΩ | +0.005 % |
| GND pour, furthest pads | 1.6362 mΩ | 1.6362 mΩ | 0.000 % |

This verifies the agreement of the two importers. Both use the same solver, so it does not verify the solver.

## Configurations not compared

- **Two boards, outer layers only.** The Altium Gerbers are of an earlier revision, made before the Sandbox had internal planes and its extra test copper. The planes and the drill files have not been compared.
- **Negative plane Gerbers** import with an outline that is slightly too large. Altium and KiCad projects are not affected.
