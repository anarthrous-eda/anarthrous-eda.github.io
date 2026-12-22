## Which board was the part tested on?

Divide junction rise by dissipated power to get θJA in K/W. Heat can leave through the board, so changing the copper under a package changes this number. The comparison uses a JESD51-7 board in still air.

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
plain = "For the HTSSOP, routing the board path through all pads instead of the exposed pad changes 39.0 to 54.4 K/W. Check that path before adjusting convection."
mesh = "Selected packages from the JEDEC comparison."
source = "docs/validation.md"
weak = "The vendor may have simulated the result. The WQFN and D2PAK errors even point in opposite directions."
```

## Apply it to your board

Check the [package model](../../guide/package-models/) and exposed-pad connection first. Use the tutorial above to reproduce the PowerPAD example. For a comparison with a measured junction, try [the single-part board](../single-part/).
