A power spreadsheet is useful when several people supply losses or when the same board has multiple operating modes. Match each row to a designator and review the differences before changing the setup.

## Prepare the sheet

Open a fresh **Sandbox board (4-layer)** and save a working copy. The [sample CSV](../../../../assets/docs/fyta/sandbox-losses.csv) describes the lower-loss operating point from the regulator exercise. Save the CSV locally or copy this table, including its heading row, into a spreadsheet.

| Designator | Power (mW) |
| --- | ---: |
| U1 | 5000 |
| U2 | 600 |
| Q1 | 1000 |

The sheet expresses power in **mW**. FYTA should read the middle entry as **0.6 W**. A value without a unit depends on the column setting, so include units in the heading when exchanging sheets.

## Match the columns

Choose **File > Import > Part Data** and open the CSV, a tab-separated file or an Excel workbook. Alternatively, select the cells with their headings in the spreadsheet and paste into **Parts** with **Ctrl+V**. A block without headings can follow the visible row and column order, which changes when you sort or filter.

![For the pasted table, choose One row per part. Check the two assignments under Holds and the small m in the power unit.](parts-columns.png "27.5 23.2 27.4 9.2,77.5 32.8 12.5 26.5,89.9 48.5 9 10.3")

Check **Headings on row** and **Layout**. A sheet with a separate row for every supply rail needs voltage and current or power for each rail. Check the net names and mark outputs. If both rails and a total are present, inspect any difference between them before choosing which to use.

## Review what will change

Press **Review**. Find the row marked **1.2 → 0.6**. Only U2 needs an update. U1 and Q1 match the design.

![Check the change in watts at U2. The summary shows one change and two matches. Leave Blank cells clear my values unticked.](parts-review.png "4 25.2 14.6 7.6,0.7 79.7 19.6 8.5,48.6 88.9 40.7 9.2")

- A grey value already matches. A red entry needs investigation. Double-click a value to correct it or untick the part to leave it alone.
- Check unmatched designators, especially after a board revision. Keep blanks from clearing existing values unless removal is intentional.
- Review the small-parts threshold. A part below it can move into **Spread power** and lose its individual heat load. A row named **OTHER** can also add to the spread.

Press **Apply**. Confirm U2 is **0.6 W** and the total is **6.6 W**. At 25 °C with still air, components up, radiation on, **Correlations (fast)** and **Standard** mesh, U2 should reach about **73.1 °C**.

## Bring in a power analysis

For a solved FYPA design, use **File > Import > FYPA Results** with the `.fyheat` file. Review part powers and copper heating separately. Copper heating places the electrical losses in the traces, planes and vias. If you previously allowed for those losses under **Spread power**, remove that allowance before adding them again.

Check any board revision warning. The imported copper losses correspond to the copper temperature used for the electrical analysis. They stay fixed as the FYTA board warms.
