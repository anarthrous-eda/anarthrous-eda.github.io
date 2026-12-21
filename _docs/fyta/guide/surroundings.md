Start with the air that actually reaches the board. On an open bench this may be the room temperature. Downstream of a power supply it can be warmer. Record where you measured it, how the board was mounted and which faces the air can reach.

## Set a reference condition

Open a copy of **QFN 10 W (KiCad)**. Leave U1 at **10 W**. Set **Conditions > Air model** to **Correlations (fast)** and **Mesh > Quality** to **Standard**.

![Set Ambient to 25 °C and the board horizontal with components up. The tick below makes the radiant surroundings follow ambient.](page-surroundings.png "44 19.5 26 22.9,29.4 43 29 9.9")

On **Surroundings**, enter **25 °C** for **Ambient**. Select **Horizontal (components up)**. Under **Convection**, choose **Natural (still air)**. An upward-facing hot surface and a downward-facing one lose heat differently in still air. A vertical board uses a different calculation again.

## Separate radiation from convection

Open **Radiation**. Leave **Radiate to the surroundings** ticked with emissivity **0.90** for this example. On **Surroundings**, the tick beside **Radiate to surroundings at the ambient** sets the temperature of the surfaces the board sees. These two controls do different jobs.

![The top tick enables radiation. Solar heating and an object in view are separate inputs, both off in the QFN example.](page-radiation.png "28.6 10.8 21.1 13.6,29.3 36.9 40.7 6.2,29.5 68.9 23.4 6.2")

If a nearby panel runs hotter than the air, enter a separate radiant temperature. For an object covering part of the view, use **A hot (or cold) object in view** and its view factor. For sunlight, check the irradiance landing on the face and the solar absorptivity. A surface’s solar absorptivity can differ from its thermal emissivity.

Run with **F5**. Try each of the following changes separately, returning to the first row before the next test.

| Single change from the reference | F.Cu peak | U1 junction |
| --- | ---: | ---: |
| None | 166.2 °C | 173.4 °C |
| Set orientation to Vertical | 168.8 °C | 176.1 °C |
| Turn radiation off | 196.0 °C | 203.3 °C |
| Use 2 m/s on both faces | 149.6 °C | 156.8 °C |

Turning radiation off is a sensitivity check. Here it removes a major heat path. Restore the real surface properties before using the result.

## Describe moving air

Set **Mode** to **Forced (moving air)**. For the last row above, choose **Air speed**, enter **2 m/s**, set **Flow direction** to **0°** and tick **The bottom face sees the same air**. Zero degrees follows positive X and 90° follows positive Y.

![Enter the speed in m/s near the top. Check the bottom face separately if the board shields it from the flow.](conditions-forced.png "49 9 25 11,37 94 32 5")

For **Volume through a duct**, divide volume per second by the open cross-section as a check. A **100 × 30 mm** duct has an area of **0.003 m²**. A flow of **21.6 m³/h** is **0.006 m³/s**, giving **2 m/s**.

For **Fan curve against the system**, enter the fan’s pressure and flow points and the system pressure drop at a known flow. Their intersection sets the operating point. The free-air flow on the fan label omits the resistance of the duct and grille.

If successive rows heat the incoming air, [compare the air models](../air-models/) before extending the result to a populated board.
