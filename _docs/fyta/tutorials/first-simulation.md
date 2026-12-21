The square package at the centre of this four-layer board is **U1**. It dissipates **10 W** and its junction limit is **125 °C**. You'll find its temperature in still air, then repeat the run with air moving across the board. Keep a note of U1's **Tj** after each run.

## Open the QFN example

1. [Download FYTA for Windows](https://github.com/anarthrous-eda/FYTA/releases/tag/v1.5.0), extract the application ZIP and open **FYTA.exe** if you haven't already installed it.
2. Under **Design**, choose **Try an example board…** and select **QFN 10 W (KiCad)**. If a design is already open, use **File > Open Example**. You don't need KiCad installed.
3. Press **Ctrl+Shift+S** and save a working copy in a folder you can write to. FYTA saves changes as you make them.

![On the launcher, open the examples from the Design card.](launcher.png "26 85 13 5")

> **Already experimented with this board?** Extract a fresh copy from the example ZIP above. Use **File > Open Design** to open `KiCad_QFN_10W.kicad_pcb` inside `ExampleDesigns/KiCad_QFN_10W`. Keep its neighbouring files together.

## Check the heat load

Open **Parts** and tick **Parts with power only**. There should be one row. U1's **Power** is **10 W** and **Tj max** is **125 °C**. These values come from the design. Leave the package values as supplied.

![The highlighted cells give U1's heat load and junction limit.](parts.png "33 80 6 13,66 80 6 13")

Open **Checklist**. The board uses assumed material and via properties. Keep them unchanged for both runs so that airflow is the only difference. On your own board, confirm these values against the fabrication details.

## Run in still air

1. On **Conditions > Surroundings**, check for **25 °C** and a horizontal board with components facing up. Leave radiation on.
2. Under **Air model**, use **Correlations (fast)**. Under **Mesh**, use **Standard** quality. Under **Convection**, select **Natural (still air)**.
3. Press **Run** or **F5**. When the run finishes, open **Board** and display the top copper layer, **F.Cu**, in 2D. The flame marks the hottest point on this layer, near U1.
4. Switch to **Temperatures**. Find **U1** and read its **Tj** and **Tj max** in the same row.

![U1 is over its limit. Compare the 173.4 °C junction with the 125 °C limit.](temperatures-still.png "36 76 24 16")

The peak on the top copper is about **166.2 °C**. The chip inside U1 is hotter, at **173.4 °C**. Heat has to pass through the package to reach the board. That temperature difference is why the junction reading matters.

## Change only the airflow

1. Return to **Conditions > Convection**. Set **Mode** to **Forced (moving air)**.
2. Under **Moving air**, set **Air given as** to **Air speed**. Enter **2 m/s** in **Air speed** near the top of the page.
3. Keep **Flow direction** at **0°** along the positive X axis. Tick **The bottom face sees the same air**. Keep the ambient temperature at **25 °C**.

![Use the same 2 m/s air speed on both faces of the board.](conditions-forced.png "49 9 25 11,37 94 32 5")

Press **F5** again. Wait for the new result before reading **Temperatures**. If you see *out of date*, you're still looking at the previous run.

![With moving air, U1's junction falls to 156.8 °C and its status is still Fail.](temperatures-forced.png "36 76 24 16")

## Compare the two runs

Drag the divider to compare the top copper on a fixed **25–175 °C** scale. Watch the area around U1 as well as the hot centre. The flame identifies the peak on the copper.

![Top copper temperature in still air on the left and at 2 m/s on the right.](qfn-still.png "compare|qfn-moving.png|Still air|2 m/s")

| Reading | Still air | 2 m/s |
| --- | ---: | ---: |
| Top copper peak | 166.2 °C | 149.6 °C |
| U1 junction | 173.4 °C | 156.8 °C |
| Margin to 125 °C | −48.4 °C | −31.8 °C |
| Budget used | 148% | 132% |

**Is the airflow enough?** U1 cools by about **16.5 °C** using the unrounded readings, but it still exceeds its limit by **31.8 °C**. A cooler board can still have an overheated chip. These are model predictions for this example. Small differences in your last decimal place are normal.

## Try a change yourself

Keep the airflow at 2 m/s. On **Parts**, change U1's **Power** to **7 W** and rerun. Before you check the result, predict whether the junction will fall below 125 °C. What happened to the margin? Clear the edited power cell to restore the design value of **10 W** when you finish.

> **Check your prediction.** At 7 W the junction is about **117.7 °C**. That leaves **7.3 °C** of margin. The warning remains because U1 uses about **93%** of its thermal budget.

For another way to remove heat, try [comparing a copper pour with thermal vias](../copper-or-vias/).
