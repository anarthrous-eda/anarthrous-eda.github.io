A useful design review records the operating point, the part that limits the design and the evidence behind any proposed change. A colour map alone cannot tell the next reader how many watts you applied or which junction limit you checked.

## Prepare a reproducible run

Open a fresh copy of **Sandbox board (4-layer)**. Keep the supplied parts and two saved scenarios. Set **Correlations (fast)** and **Standard** board mesh. Run in 25 °C still air, horizontal with radiation on. Confirm **7.2 W** at the top of **Parts** and **191.8 °C** at U1 on **Temperatures**.

Run **Top layer poured** and **Vias under U2** on [Scenarios](../scenarios/). Set **Compare part** to **U2**. Choose **Compare on Board** and use **Swipe** to check how far the cooling extends. Switch between the two trials in the top menu bar. Both share the original board as the reference.

Record why the default material and plating assumptions are acceptable for this comparison or what data you still need to confirm.

## Choose the report contents

Choose **Base design** in the top menu bar, then open **Reports > Generate Report**. Enter the preparer and a revision that matches the design. Choose **HTML page** to review in a browser, **PDF document** for a fixed record, or both. For this exercise choose HTML and revision **A**.

![Select the layer maps, scenarios and JSON numbers. Next opens the file chooser so you can keep the report with your working copy.](report-options.png "17.8 13.3 80.7 22.3,18 36.2 57.3 28.9,57 82.2 19.8 11.7")

- **Temperature maps of every copper layer** gives you one map per layer. Read the common colour scale before comparing them.
- **Include the scenarios** uses current results when available. Allow time for a solve if any saved scenarios still need results.
- **Also write the numbers (JSON)** adds a file for numerical comparisons. Keep it alongside the report so that the settings and values stay together.

Press **Next**, choose a local folder and check the filename before saving. If your design changed after the last solve, FYTA can recalculate it while building the report. Check the finished values against the intended operating point.

## Review the decision

Start with **Summary**. This design has one part over its limit. In **Part temperatures and margins**, find U1 and confirm its **85 °C** limit. Then read **Scenarios**.

![The pour reduces U1 by 55.6 K but its status remains fail. The vias cool U2 by 13.3 K while leaving U1 almost unchanged.](report-scenarios.png "49.3 40.8 37.8 5.2,49.3 91.5 37.8 5.4")

A useful review note would say that the top pour lowers U1 from **191.8 °C** to **136.2 °C**, still **51.2 °C over** its limit. The change helps, but U1 still needs a lower loss or another cooling path. The via array principally benefits U2.

Check **Conditions and stackup**, **Checklist** and **Accuracy, assumptions and limits** before filing the result. Keep any proposed change separate from the configuration actually analysed.

## Compare revisions

In the JSON, check `total_power_w` and `ambient_c` before comparing the entries in `parts`. Match on `designator`. For U2, `t_junction_c` is about **105.61** and `budget_used` is about **0.806**, displayed as **81%**. Comparing by row number can silently pair different components after a sort.

For one run, select the design or scenario in the top menu bar and use **Export table** on **Temperatures**. For a comparison by part, select the scenario in **Scenarios** and export its lower table. Include the scenario name in each filename. To preserve the design and setup together use **File > Save Package**. A package can contain board files and reports. Keep it in an appropriate local project folder.
