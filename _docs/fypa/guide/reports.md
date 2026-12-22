A reviewer needs to know which circuit ran, which limits were applied and where to measure the result. Choose one solved operating condition per report and keep the numerical tables alongside it.

## Prepare the result

Return to **Base**. Generating a report switches the viewer back to the base, even when a scenario is on screen. Tick **Include the scenarios** to add a comparison of every scenario. For a full report on a proposed construction, apply its settings to a separate working copy and solve that copy first.

Check the revision, assembly, source range, active loads, copper thickness, plating and temperature. Clear Global Focus before reviewing all rails. Resolve any **Solve unreliable** message. If you are including AC results, run the required probe and case at the intended model level before exporting.

For practice, solve the Altium Sandbox and find `P1V_PLANE_TEST`. Record the **J26-1** drop of about **22.64 mV**. This is a useful value to check in the final report.

## Choose the report content

Open **Reports > Generate Report…** or press **Ctrl+Shift+R**. Choose **HTML** for a self-contained file with links between sections or **PDF** for a paginated record. Tick **Also save the numbers as JSON** if you plan to compare revisions.

![Choose the format and numerical export at the top. Use the content and limit controls to define the review.](report.png "2 4 96 7,2 15 96 36,2 54 96 21")

Select the per-rail sections that explain the decision. For J26 include **DC voltage at loads**, **Power path**, **Heatmaps** and **Appendix**. Include vias and copper by layer when investigating the route. For AC review retain the regulator assumption, frequency band and selected probe with the impedance section.

Set the limits from the design requirements. For an illustrative 20 mV budget on a 1 V rail, the equivalent percentage is **2%**. A global percentage applies differently to rails with different nominal voltages. Use individual sink limits where the requirement is a specific operating voltage.

## Verify the saved report

Choose **Generate…** and save in the review folder. Start with the summary and follow the affected rail into its detail. Check the pin name, sign, units and the reason for any failure. A report that omits a check because no limit was supplied gives no evidence that the requirement was met.

Compare J26-1 against J26-2. With the 20 mV exercise budget the first exceeds the allowance while the second loses only about **16.10 mV**. Retain both readings to explain why a single average could mislead a reviewer.

## Export the underlying numbers

- On **Nodes** or **Vias**, use **Export table** for CSV or clipboard data. Check the row count after filtering. Keep the headers with their units.
- Under **Impedance > Export**, use CSV for the curves, Touchstone for the probe impedance matrix or a BOM change list for a case comparison.
- For field analysis choose **File > Export > ParaView…** and select a folder. FYPA writes a `.vtu` file for each copper layer. Keep files from different solves in separate folders.

![Confirm the number of rows shown before exporting the table.](export.png "29 3 70 15")

Reopen the files locally. Check that the review contains only the intended design and revision, especially if it includes the appendix, file paths, messages or board images.
