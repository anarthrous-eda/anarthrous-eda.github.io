## JEDEC test board and boundary conditions

Junction-to-ambient thermal resistance (θJA) is the junction temperature rise above ambient divided by dissipated power. The copper layout beneath the package affects heat flow into the board and therefore θJA. This comparison uses a JESD51-7 board in still air.

```case
title = "Leads, exposed pads and vias"
kind = "Published value"
reference = "Data-sheet θJA and FYTA's two-resistor package model."
columns = ["Package","Vendor (K/W)","FYTA (K/W)","Error"]
rows = [["SOT-23-5","181.9","170.5","-6.2 %"],
  ["SOIC-8","124.7","116.1","-6.9 %"],
  ["TSSOP-20","99.7","83.0","-16.7 %"],
  ["HTSSOP-16 + vias","40.5","39.0","-3.6 %"],
  ["WQFN-16 + vias","37.2","48.5","+30.5 %"],
  ["DPAK, no vias","45.1","53.5","+18.7 %"],
  ["D2PAK, no vias","41.3","30.9","-25.1 %"]]
plain = "For the HTSSOP-16, distributing the junction-to-board thermal path across all pads increases the predicted θJA from 39.0 to 54.4 K/W relative to the exposed-pad model."
mesh = "Selected packages from the JEDEC comparison."
source = "docs/validation.md"
weak = "Manufacturer values may be simulation results. The WQFN-16 prediction exceeds the reference by 30.5 %, while the D2PAK prediction falls below it by 25.1 %."
```

## Applicability to other layouts

Before applying these results to another layout, verify the [package model](../../guide/package-models/), exposed-pad connection and thermal via arrangement. The [single-PQFP study](../single-part/) provides a separate comparison with measured junction temperatures.
