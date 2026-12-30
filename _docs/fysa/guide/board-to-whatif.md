This page starts in **Board mode** and finishes in **What-if mode**. FYSA copies a routed signal into a new What-if window. Your board and its results do not change.

Use it when you need a choice of pattern, all the model corners together or a sweep for a signal that is already routed.

## Choose what to copy

1. Set the [driver, receiver and models](../board-signals/) first, because they are copied too.
2. Select the net on **Board** or in **Signals**.
3. Choose **Signals > Create What-if Schematic…** (**Ctrl+Shift+W**). The same command is on the right-click menu of the board.
4. Check **Main signal**, then set **Include**.

| Include | Copies |
| --- | --- |
| **Whole circuit** | The drivers, loads, series parts, branches and stubs of the signal |
| **Picked segments only** | The tracks that you picked, with an ideal source and load |
| **Between two pins** | The shortest route between two selected pins, without its branches |

To pick tracks, **Shift-click** them on the board before you open the dialog.

![The defaults copy the whole of one signal. Tick a net in the list to bring it as well.](extract.png)

The other options add detail. Start without them, because each one adds blocks to the schematic.

| Option | Effect |
| --- | --- |
| **Model surface pads** | Adds the change of width under each pad and the spare pad copper |
| **Keep every track and arc separate** | Makes one block for each piece of the route, so that you can edit them singly |
| **Include both legs of recognised differential pairs** | Brings the other leg of a pair |
| **Also include strongest aggressors** | Adds up to the number of neighbours that you choose |

## Review and open the copy

Click **Review circuit**. Check that the drivers and receivers are the ones you expect, and read any assumptions below them. Click **Back** to change the choice, or **Open in What-if** to continue.

![This copy has one line, one driver and one receiver. Nothing opens until you accept it.](extract-review.png)

![Look for What-if in the title bar and above the tabs. The routed line, its driver and its receiver are now blocks.](routed-link.png "36 0.2 28 3.6,0.4 8.4 7.4 5.6")

## Check what was copied

| On the board | In What-if |
| --- | --- |
| Traces | Lines, with values from the field solver |
| Vias and their stubs | **Via** blocks |
| Series and shunt parts | Resistors, capacitors and inductors |
| IBIS model or **Driver setup** | The same values on the driver or receiver |
| Frequency and pattern set on the driver | The stimulus of the schematic |
| Neighbouring aggressors, if you include them | Coupled lines, each with its own pattern |

Click a block to highlight its copper on the open board. Right-click it and choose **Show on Board** to go there.

A What-if schematic has one bit rate or clock frequency. Neighbours that run at another frequency on the board therefore run at the rate of the copied signal, and a message says so. Use **Noise** in Board mode to run them at their own frequencies.

Check the driver resistance and the receiver thresholds before you read a pass or fail.

## Work on the copy

The [What-if pages](../set-up-a-link/) now apply. You can set a [PRBS or bit pattern](../stimulus/), run [corners and sweeps](../run/) and read an [eye](../eye-diagrams/).

![The routed signal is on the left. The copy with a 33 Ω resistor is on the right.](routed-wave.png "compare|routed-33r.png|As routed|33 Ω|50")

Choose **Simulate > Compare with Original Board** at any time to see your version beside the circuit as it was copied. See [Compare two versions](../compare/).

Save the copy with **Ctrl+Shift+S**. It does not follow later changes to the board. When you reroute the signal, make a new copy.

If you keep a change, make it in your schematic and layout, then [run the board](../board-run/) again.
