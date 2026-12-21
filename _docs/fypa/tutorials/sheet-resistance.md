A straight strip of uniform copper has resistance **R = R□ × length ÷ width**. The length divided by the width gives the number of squares. On a real board the pads disturb the current near both ends. Can you measure **R□** without guessing how much copper lies under each contact?

## Find the test tracks

Extract the Altium Sandbox ZIP. Open `ExampleDesigns/Sandbox/Sandbox.PrjPcb`. Choose the base assembly, leave the board at **20 °C** and use **Standard** quality. Run with all loads included. The schematic sets up independent 1 A tests.

Open **Sources & Sinks**. Look for **J1**, **J3**, **J5** and **J7**. Their rail names give the dimensions in millimetres. For example, `P1V_1W50L` is 1 mm wide and 50 mm long.

![The first four 1 V supplies feed the straight test tracks. Match the part to its net.](ss.png "30 17 45 38")

## Measure the feed drop

Open **Nodes** and filter **Rail** to `P1V_1W100L`. Read **Drop (V)** on **J2-1**. The sign records the change from source to load. Use its magnitude for resistance. Repeat for each of the first three rails.

![For J2 the signed change from the source is about −0.04710 V.](j2.png "23 3 17 18,88 23 11 21")

| Width | Length | Source → load | Feed loss at 1 A |
| ---: | ---: | --- | ---: |
| 1 mm | 10 mm | J5 → J6 | 4.580 mV |
| 1 mm | 50 mm | J3 → J4 | 23.477 mV |
| 1 mm | 100 mm | J1 → J2 | 47.099 mV |

Take each source pad as the reference for its own strip. The return network can shift a source pad slightly above the common ground reference. Subtracting each load voltage from exactly 1 V would include that shift.

## Cancel the ends

The two longer strips have similar ends. Subtract their drops to leave the contribution of **50 extra squares**.

**(47.099 − 23.477) mV ÷ 1 A ÷ 50 ≈ 0.4724 mΩ/□**.

Check with the other pair. **(23.477 − 4.580) ÷ 40 ≈ 0.4724 mΩ/□**. On **Properties**, find the sheet resistance for **Top Layer**. It should agree to the displayed precision, about **0.4724 mΩ/□** for **35.56 µm** copper.

![The Altium stack reports the top copper thickness and its sheet resistance.](al-stack-full.png "17 55 12 9,71 55 14 9")

## Predict the wide strip

The 100 mm by 10 mm strip contains **10 squares**. At 1 A the estimate is **4.72 mV**. Filter **Nodes** to `P1V_10W100L`. J8-1 loses about **5.27 mV**, roughly **0.55 mV** more.

![The first 15 mm of the two tracks share a scale of drop from the source pad. Move the divider across the left contact to see the spreading region.](width-1.png "compare|width-10.png|1 mm|10 mm|36")

On the wide track, the current must spread sideways before it can use the full width. The contact at the other end gathers it again. These regions account for a larger fraction of a short or wide conductor's resistance. Use the square count for a first estimate and retain the actual pad geometry for the final check.
