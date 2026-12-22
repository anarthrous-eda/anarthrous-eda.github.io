The procedures below compare FYPA with hand calculations, with reference values printed on two example boards and with every formula case in the test suite.

## Three readings on the Altium Sandbox

Download the [Altium Sandbox](../../../../assets/docs/fypa/examples/Sandbox.zip) or open the copy in FYPA's `ExampleDesigns` folder. You do not need Altium. Open `Sandbox.PrjPcb` and press **Run**. Every test strip is fed with 1 A, so millivolts are also milliohms.

**1. A voltage drop.** On the **Board** tab choose **Voltage**. Point at (10, 124) and then at (110, 124), the two ends of a strip 1 mm wide and 100 mm long.

- By hand: 0.47263 mΩ × 100 squares × 1 A = **47.26 mV**
- FYPA: **47.12 mV**, 0.31 % low. The small round pads shorten the strip slightly. [Subtracting the 50 mm strip](../voltage-drop/index.html#difference-between-two-strip-lengths) removes the difference.

**2. A current density.** Choose **Current Density** and point at the middle of the same strip, (60, 124).

- By hand: 1 A / (1 mm × 0.03556 mm) = **28.12 A/mm²**
- FYPA: **28.12 A/mm²**

**3. A via current.** Open the **Vias** tab and find net `P1V_VIA`. It has two vias, one after the other.

- By hand: the vias are in series, so each carries **1 A**
- FYPA: **1.0000 A** in each

The [sheet resistance tutorial](../../tutorials/sheet-resistance/) works through more of this board.

## Boards with printed reference values

Two KiCad example boards have reference values from a field solver printed on them. They include configurations in which FYPA has some of its larger errors.

- **`KiCad_HeavyCopper`** has groups of vias in 2 oz copper. The busiest via of a close group reads up to 3.5 % low.
- **`KiCad_CapMounting`** has one 0402 capacitor mounted five ways. FYPA is within 4 % on four and 5 % low on the fifth. Its [README](https://github.com/anarthrous-eda/FYPA/blob/{{version.commit}}/ExampleDesigns/KiCad_CapMounting/README.md) shows which figures to add up.

> These boards are newer than the {{version.release}} download. Until the next release, take them from [FYPA's source code](https://github.com/anarthrous-eda/FYPA), and run that version too: {{version.release}} gives different answers on them.

## Formula cases

> The `validate` command is newer than the {{version.release}} download. Until the next release, run it from [FYPA's source code](https://github.com/anarthrous-eda/FYPA).

From the source folder:

    uv run FYPA.py validate

The command builds small boards with known solutions, solves them and prints each result beside its reference. It takes about half a minute. At revision `{{version.commit}}` the last line begins:

    {{version.checks}} checks, 0 outside their pass mark

It returns an error code if any check fails.

The three outside programs are not needed to repeat the other comparisons. Their stored answers are in FYPA's `studies` folder, with the scripts that made them:

| Compared with | Command |
| --- | --- |
| FEMM | `uv run python studies/femm_cases.py` |
| Elmer | `uv run python studies/elmer_cases.py` |
| FastHenry | `uv run python studies/fasthenry_cases.py` |

Where the program is installed, each script can also solve its cases again.

## Mesh convergence procedure

1. Solve the board at **Standard** quality and record the result of interest.
2. Change only **Solve quality** to **Accurate** and solve again.
3. Compare the two results. If they differ by more than the design margin, the mesh is too coarse in that area.

[Run and check the mesh](../../guide/solve/) gives an example.

Report discrepancies as [issues on GitHub](https://github.com/anarthrous-eda/FYPA/issues). Bench measurements are of particular interest.
