Start with the first unexpected observation. Keep a copy of the project and note the last change. An empty tab, an excluded rail and a failed numerical solve need different remedies.

## The board opens with no results

1. Open **Design issues** at the bottom of the window. Read the first error and expand the related warnings. Use **Messages** for the sequence of events.
2. Check **Topology** for a supply and a load on the intended rail. Check the return connection at both ends. Apply any pending editor changes and press **F5**.
3. If a load chooser appears, include the failing load. A run of an unrelated rail cannot populate its pin voltages.

![Topology shows the source, load and rail together. In this solved reference the U2 card reads about 4.982 V.](loop.png "4 26 31 50,62 26 31 50")

A KiCad board without its matching schematic can still show copper. Inspect the assignments rather than assuming the design has no loads. A Gerber import needs named copper and free markers. On either route, check that source and load are on connected conductors, including vias where the path changes layers.

## A rail or a return is missing

Clear **Global Focus** in the menu bar, then clear the rail and role filters on the active tab. On **Board**, check the first eye beside both the layer and the rail. **Show only warnings** can hide every via in a perfectly usable result.

![Global Focus applies across tabs. The adjacent mode control determines whether AC tools are available.](focus.png "9 4 34 27,44 4 23 28")

If FYPA says a load has an ideal return on a rail supplied through copper, select **Two nets** and choose the correct return at the load. If two supposedly separate nets have already been joined, inspect **Bridges** for a parallel zero-ohm option or net tie. Check the selected assembly before changing any link.

## The voltage looks wrong

| Observation | First check |
| --- | --- |
| Every pad reads the setpoint | Load value, units, exclusions and selected result |
| The positive pin passes but the component fails | Local ground rise and the limit reference |
| An unexpected FAIL at nominal current | Source tolerance, V low and V high |
| A very large change after an import | Copper units, layer order, filled pours and plated holes |
| The board map shows changes instead of values | Choose **Scenario** instead of **Change** in the **Scenarios** panel |
| Every results tab differs from the base | A scenario is active. Click **×** beside its name in the menu bar |

Open a fresh **KiCad Sandbox** and run at 1 A. Check for **U2-1 ≈ 4.985 V**, **U2-2 ≈ 0.00270 V** and **two GND vias**. A source ground displayed as a tiny value such as `1e-15 V` is effectively zero at this scale.

![Restore All roles and All rails to compare the four reference readings.](pins.png "5 3 31 15,74 34 14 59")

If the problem follows a PCB edit, save the existing analysis and reload the layout with **Ctrl+R**. Check for a remembered local override or a scenario marked out of date. Use a separate working folder for a clean comparison.

## The capacitor table or probe is empty

Switch to **AC + DC**, clear the filters and run the capacitor check. Confirm a fitted capacitor spans the supply and return nets and has a recognised value. Check for a sink on the selected rail if there is no automatic probe. The small KiCad Sandbox contains no capacitor bank. Use the [QFN exercise](../../tutorials/capacitor-loop/) to test these controls.

## The solve is unreliable

Treat a failed mesh or convergence warning as a reason to withhold the result. Locate the reported copper or terminal, inspect small isolated islands and check the return. For a coupled run, repeat the same electrical case at fixed temperature to separate a connection problem from thermal feedback.

Once the issue is corrected, re-run and compare the limiting pad at two [mesh settings](../solve/). Keep the application version, input revision, active loads and relevant messages with the review. Avoid including unrelated board data.
