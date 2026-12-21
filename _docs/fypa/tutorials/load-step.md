Suppose the load must see at least **4.970 V**. A regulated 5 V supply leaves **30 mV** for the board. For this exercise the supply is exact and copper stays at 20 °C. You'll change the steady current between runs. This test measures DC loss, so it won't capture a switching transient.

## Predict the limit

Open a fresh copy of `KiCad_Sandbox.kicad_pro` from the ZIP. Run at **1 A** with **Standard** quality and self-heating off. The [first simulation](../first-simulation/) gives about **17.74 mΩ** around the loop.

Divide the available voltage by that resistance. **30 mV ÷ 17.74 mΩ ≈ 1.69 A**. A 2 A load should therefore fail. Write down your prediction before changing the setup.

## Override U2

1. On **Board**, press **E** to enter the editor. Click the component at the right-hand end of the feed, **U2**. Check the name at the top of the panel.
2. Choose **Unlock to edit**. A fresh copy of the KiCad board still contains the original 1 A setting.

![Unlock U2 to override its imported current in the FYPA setup.](sch-U2.png "3 79 94 15")

3. Set **Current (A)** to `2` and **Min V (V)** to `4.97`. Keep **Two nets**, `+5V` and `GND`. Leave **Max V** blank.
4. Choose **Apply**, leave the editor with **E** and press **F5**. Include U2 if prompted.

![Set the current and minimum voltage together. Keep the return in the model.](limit.png "24 27 73 20,2 70 88 10")

## Check the voltage at the load

**Topology** shows about **4.965 V** at U2. The small bar shows a shortfall of about **5.48 mV**. Use the unrounded pad readings to check it.

![The marker falls to the left of the 4.97 V minimum on the U2 card.](high-loop.png "45 44 11 12,57 49 26 24")

In **Nodes**, read the two U2 voltages. The positive pin sits near **4.96992 V** and the return near **0.00540 V**. Their difference is **4.96452 V**.

![The two pad voltages on the 2 A run use the same reference.](high-nodes.png "74 35 14 32")

Scroll right. The positive pin's own **Margin** is only about **−0.08 mV**. That column checks the pad voltage. The load also loses the **5.40 mV** rise of its return. This distinction matters whenever a data sheet specifies voltage between two device pins.

## Check the scaling

Drag across the same bottom copper at 1 A and 2 A. Both maps use the same voltage scale. The circles mark the vias.

![Ground potential doubles at each point when the current doubles and the copper temperature stays fixed.](ground-one.png "compare|ground-two.png|1 A|2 A|50")

Repeat with **0.5 A**. The current changes by a factor of four between the first and last rows below. The resistive power changes by a factor of sixteen.

| Current | Voltage across U2 | Loop loss, I × ΔV |
| ---: | ---: | ---: |
| 0.5 A | 4.99113 V | 4.44 mW |
| 1 A | 4.98226 V | 17.74 mW |
| 2 A | 4.96452 V | 70.96 mW |

The 1.69 A estimate leaves no allowance for source tolerance or heating. Restore **1 A** or use a fresh extraction for the next exercise. FYPA remembers overrides beside the board.
