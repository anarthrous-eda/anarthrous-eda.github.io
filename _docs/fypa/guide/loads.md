A **SINK** draws the current you specify. Give each independently powered rail its own load entry and decide which loads can be active together. The most useful review combines the total current with a check of individual pads.

## Enter the load once

In **Sources & Sinks > Sinks**, select an existing row or add the part and choose its supply. On **Board**, the equivalent operation is **E**, select the component, then **PDN role > SINK**. If an entry is locked, choose **Unlock to edit** to replace it locally.

On the KiCad Sandbox, U2 draws **1 A**. For a stress test enter **2 A**, set **Min V** to **4.97** and leave **Max V** blank. Check the selected supply and return pins before pressing **Apply**.

![Enter amperes in Current and the allowable operating voltage in Min V.](limit.png "24 27 73 20,1 70 97 29")

A group of eight supply pins taking **1 A** in total needs a single 1 A entry. Tick all relevant pins or select a subset for an independently supplied bank. Their individual currents can differ. Eight copies of the same entry would request 8 A.

## Check the two references

Run the 2 A example with the source at exactly 5 V. On **Nodes**, the **Margin** for U2-1 is about **−0.000083 V**. Negative margin gives **FAIL**. A blank limit leaves the corresponding check unevaluated.

![The minimum and the signed pin margin explain the red status. The table gives margin in volts.](margins.png "27 20 13 30,76 20 23 30")

For a limit specified across the device, also inspect **Topology**. U2-2 is **5.40 mV** above source ground. The load therefore misses the same limit by about **5.48 mV**. Use a pair of local pads when comparing with a bench measurement.

## Allow for the supply range

Restore U2 to **1 A** and retain its **4.97 V** minimum. Select U1, leave sensing local, choose **Output range > Tolerance** and enter `1%`. Alternatively select **Min / max** and enter **4.95 V** and **5.05 V**. Apply and re-run.

![The source range can be given as a tolerance or as two explicit voltage limits.](tolerance.png "28 40 70 23")

Read across the U2-1 row. **V low** is about **4.93496 V** with the low supply and the load drawing current. **V high** is **5.05 V** for the lightly loaded upper check. The minimum margin at the positive pin is now roughly **−35 mV** despite a nominal pass.

![V low, V high and Margin expose a failure hidden by the nominal 5 V run.](low-high.png "34 20 65 31")

Even zero board resistance could only deliver **4.95 V** at the low supply setting. Fix the source allowance or revisit the requirement before widening copper.

## Record the operating case

Separate normal running, start-up and other credible combinations. Use the current at the condition under review. Document any conversion from watts to amperes and the voltage used for it. A constant-current DC solve will not automatically increase the current to maintain constant power when the voltage falls.

Keep a record of the selected loads with the result. To change load current, edit the entry and re-run the base. Reserve a [scenario](../what-if/) for a change such as copper thickness or temperature with the loads held fixed.
