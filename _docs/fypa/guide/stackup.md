A board thickness of 1.6 mm alone tells you very little about DC loss. In-plane resistance depends on the finished copper. A via also depends on the depth, hole diameter and thickness of its conducting wall.

## Translate the drawing

Open **Properties**. Treat the editable base values on the left as inputs. Use the design report on the right to confirm what the solver used. If you change a base property, re-run before recording the new result.

| Drawing or process value | Where it matters | Example |
| --- | --- | --- |
| Finished conductor thickness | Sheet resistance of that layer | 35 µm |
| Dielectric below a layer | Vertical separation and barrel length | 1510 µm |
| Through-hole wall plating | Conducting annulus | 0.025 mm |
| Copper temperature | Resistivity | 20 °C |

![Check the thickness and dielectric below the first layer, then read the sheet resistance at the right.](stack.png "15 63 13 35,46 63 14 24,77 63 13 35")

Use the fabricator's finished values for outer and inner layers individually. For a tolerance study, keep the nominal design as the base and enter the minimum copper in a [scenario](../what-if/).

## Check the units by hand

At 20 °C, the example uses copper resistivity close to **1.68 µΩ·cm**. Convert it to **1.68 × 10⁻⁸ Ω·m** and divide by **35 × 10⁻⁶ m**. The result is **0.00048 Ω/□**, or **0.48 mΩ/□**. The inverse is about **2080 S/□**.

The 20 mm by 0.6 mm feed has roughly 33 squares between pad centres. That suggests **16 mΩ**. The solved feed is nearer **15 mΩ** because the pads are wider than the track and the current enters over a finite area. A factor of a thousand would instead point to a unit error.

## Distinguish plating from foil

In **Copper and via plating**, check the value for the correct hole type. Through vias and plated component holes share a field. Blind, buried and microvia plating can differ. The diameter around the land is larger than the diameter of the drilled hole.

![The resistivity at 20 °C, its temperature coefficient and through plating use different units.](copper.png "39 29 22 16,39 54 22 16,39 79 22 16")

For the Sandbox, a **0.4 mm** drill and **0.025 mm** wall give a conducting area of roughly **π × 0.4 × 0.025 ≈ 0.031 mm²** in the thin-wall approximation. This is an order-of-magnitude check. The solver accounts for the annulus and connection span. A resin plug alone does not justify treating the entire hole as metal.

## Separate temperature from construction

The temperature coefficient is about **0.00393 per °C**. At **70 °C** the same copper has about **19.65%** more resistance than at 20 °C. Enter the operating temperature once. Entering hot resistivity as the 20 °C value as well would apply the correction twice.

![The 20 °C material stays fixed. Only the board temperature changes in this trial.](warm.png "32 65 19 14")

On the KiCad example this moves the feed loss from about **15 to 18 mV** at 1 A. For a known uniform temperature use this approach. For an estimate of local temperature rise from the current itself, follow [Allow for self-heating](../../tutorials/self-heating/).
