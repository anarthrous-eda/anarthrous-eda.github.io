## Follow the air up the board

Fresh air reaches the bottom row first. As it rises it carries heat to the upper rows. The bottom row runs about 15 K cooler. A separate correlation on each part misses much of that pattern.

The study uses package resistances derived from single-part measurements, with 1.48 K/W added for the damaged die attachment reported in the thesis.

```case
title = "Errors across all fifteen junctions"
kind = "Published measurement"
reference = "Eveloy (2003), all parts powered at 13.2 °C ambient. The mean uses the absolute size of each error."
columns = ["Air model","Mean absolute","Worst","Bottom row"]
rows = [["Solved, 2 mm","2.6 K","+4.2 K","-2.7 to +4.1 K"],
  ["Solved, 0.5 mm","4.5 K","+7.8 K","+0.1 to +7.7 K"],
  ["Correlations","5.7 K","+13.3 K","+6.5 to +13.3 K"]]
plain = "The fine grid cuts the worst error by 5.5 K compared with correlations. The largest remaining errors cluster in one package design."
mesh = "Three rows of five parts, 45 W total."
source = "docs/validation-report.md"
weak = "The 2 mm grid happens to agree more closely. Choosing the grid by its fit to these measurements would overstate confidence on a new board."
```

## Repeat the comparison

Use the example above with every part powered. Compare the same junction in each row before averaging. Then change only the [air model](../../guide/air-models/) and see which row moves most.
