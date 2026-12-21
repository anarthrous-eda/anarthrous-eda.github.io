A 1 V rail supplies a two-pin load. For this exercise, require **at least 0.980 V at every positive pad**. The difference between the two pads will decide whether the board passes. You'll use a second mesh to check the size of that difference.

## Find J25 and J26

Open `Sandbox.PrjPcb` from the Altium Sandbox ZIP. Keep the base assembly and **Standard** quality. Include the load **J26** in the run. Open **Nodes** and select `P1V_PLANE_TEST` under **Rail**.

You should see **J25-1** at 1 V and two rows for **J26**. This particular test is **single net**. It measures the outward path against an ideal return. Keep that assumption when quoting the result.

![J26 has two physical contacts on the same net. Use the pad column to distinguish them after sorting.](j26.png "23 3 17 16,26 41 8 35,76 41 12 35")

## Test each pin

Sort **Voltage (V)** in ascending order. Read the lower voltage first. Work out the margin to the exercise limit by subtracting 0.980 V from each reading.

| Pin | X position | Voltage | Margin |
| --- | ---: | ---: | ---: |
| J26-1 | 238 mm | 0.97736 V | −2.64 mV |
| J26-2 | 230 mm | 0.98390 V | +3.90 mV |

The average is about **0.98063 V**. That would pass, yet one pin is below the minimum. The data sheet's reference point determines whether a minimum, an average or a separate sense point is appropriate. Here the stated requirement applies to each pad.

## Follow the plane connection

On **Board**, isolate `P1V_PLANE_TEST`. Select **Voltage Drop** and show **Top Layer**. Follow the short track from J25 towards the plane connection. Switch to **L2**, then return to the top near J26. Look at where the two load pads sit relative to the connection.

![Select the physical layer L2 and the rail P1V_PLANE_TEST independently.](al-rails.png "6 17 85 5,6 68 85 6")

Across the plane the drop changes from about **14.37 to 15.97 mV** relative to J25. That's roughly **1.60 mV** within L2. At the load, about **6.54 mV** separates the pads. The track on the way into the load deserves attention before increasing the thickness of the entire plane.

## Refine the mesh

Under **Properties > Solve quality**, choose **Accurate**, keep the same loads and re-run. Return to **Nodes** and repeat the pin check. Use the slider to inspect the mesh around the lower plane connection.

![The same portion of L2 near the load, coloured by the magnitude of drop from J25. The finer triangles reveal the change in resolution.](mesh-normal.png "compare|mesh-fine.png|Standard|Accurate|54")

| Feed loss | Standard | Accurate |
| --- | ---: | ---: |
| J26-1 | 22.644 mV | 22.653 mV |
| J26-2 | 16.100 mV | 16.108 mV |

The worse pin moves by about **0.008 mV**. Both solutions miss the limit by more than **2.6 mV** at J26-1. That gives confidence in the decision for this model. A real layout review still needs the return path, actual current sharing between pins and minimum manufactured copper thickness.
