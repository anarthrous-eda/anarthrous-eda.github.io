This page starts in **Board mode** and finishes in **What-if mode**. FYSA copies one routed signal into a new What-if window. Your board and its results do not change.

Use it when you need a choice of pattern, model corners, a sweep or the **Accurate** engine for a signal that is already routed.

## Send the signal

1. Set the [driver, receiver and models](../board-signals/) first, because they are copied too.
2. Select the net on **Board** or in **Signals**.
3. Choose **Signals > Send to What-if…** (**Ctrl+Shift+W**).
4. For one leg of a pair, choose **Yes** to send both legs. For a single net, choose **Yes** to include its three strongest aggressors or **No** to send it alone.

![Look for What-if in the title bar and above the tabs. The routed line, its driver and its receiver are now blocks.](routed-link.png "36 0.2 32 3.6,0.4 9.2 9 4.4")

## Check what was copied

| On the board | In What-if |
| --- | --- |
| Traces | Lines, with values from the field solver |
| Vias and stubs | Short lines and open lines |
| Series and shunt parts | Resistors, capacitors and inductors |
| IBIS model of a part | The same model on the driver or receiver |
| Neighbouring aggressors, if you include them | Coupled lines, each with its own pattern |

Check the driver resistance and the receiver thresholds before you read a pass or fail.

## Work on the copy

The [What-if pages](../set-up-a-link/) now apply. You can set a [PRBS or bit pattern](../stimulus/), run [corners and sweeps](../run/) and read an [eye](../eye-diagrams/).

![The routed signal is on the left. The copy with a 33 Ω resistor is on the right.](routed-wave.png "compare|routed-33r.png|As routed|33 Ω|50")

Save the copy with **Ctrl+Shift+S**. It does not follow later changes to the board. When you reroute the signal, send it again.

If you keep a change, make it in your schematic and layout, then [run the board](../board-run/) again.
