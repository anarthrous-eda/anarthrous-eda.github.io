**What-if mode** has two engines. **Live** is fast enough to update the results while you edit. **Accurate** runs when you ask and uses the full IBIS tables. You can run either engine at several corners and values. To run a routed design, see [Run a board and read the results](../board-run/).

## Choose an engine

| Engine | Runs | IBIS buffers |
| --- | --- | --- |
| **Live (linearised)** | A moment after each edit | Straight-line version at the operating point |
| **Accurate** | When you click **Run** or press **F5** | Full voltage, current and switching tables |

Ideal blocks are already linear, so use **Live** for them. With IBIS models, finish with **Accurate**.

![Set the engine, Auto-run and corner in the toolbar.](ibis-toolbar.png "4.3 5.6 16.9 83.3,21.2 11.1 8.1 69.4,33.2 5.6 13.1 83.3")

Untick **Auto-run** to make several edits before a run. The linear engine then waits for **Run** too. **Run** changes to **Stop** while a simulation is running, and **Esc** also stops it.

The two engines also treat the pattern differently. **Live** shows a pattern that repeats for ever, so the ringing from the last bit appears at the start. **Accurate** starts from a settled state and runs the pattern once.

Compare them on your own circuit. The largest difference is where clamps conduct.

![Live is on the left and Accurate is on the right, for the IBIS link at three corners.](ibis-live.png "compare|ibis-accurate.png|Live|Accurate|50")

## Run corners

Set **Corner** to **All corners** to run the typical, slow-weak and fast-strong values from an IBIS file. Each corner is a row in **Table** and a trace on the plots. The list beside **Inspector** chooses the run shown on the schematic and at full strength on the plots.

## Sweep a value

1. Click **⇄** beside a value in the **Inspector**.
2. Enter a list such as `150, 300, 600`, or a range as `start:stop:points`. Add `log` for logarithmic steps.
3. Click **OK**. Open **Sweeps…** in the toolbar to change or remove a sweep.

![This sweep runs the line T1 at three lengths.](sweep-dialog.png)

Several sweeps run every combination. Three lengths, five resistors and three corners make 45 runs. **Max runs** on **Settings** limits the total.

![Each row is one run. Select a row to show it on the plots.](sweep-table.png)

## Export the results

Choose **File > Export Report…** (**Ctrl+P**) for a PDF or HTML report with the schematic, setup, table and plots. Choose **File > Export Results CSV…** for the table.
