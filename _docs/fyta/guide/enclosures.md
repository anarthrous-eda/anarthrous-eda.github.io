A box can trap warm air. A contact to a cool chassis can bypass much of that air path. You can test each effect on the 10 W QFN board by keeping the power, package and orientation fixed.

## Establish the open-board result

Open **QFN 10 W (KiCad)** in a working copy. Use **Correlations (fast)**, **Standard** mesh, natural convection at **25 °C**, horizontal with components up and radiation on at **0.90**. Check **Enclosure** is off and **Contacts** is empty. Run once. U1’s junction should reach about **173.4 °C**.

## Put the board in a sealed box

In **Conditions > Enclosure**, tick **The board is in a box**. Enter **200 × 150 × 60 mm** outside dimensions, **2 mm** walls, conductivity **167 W/(m·K)** and wall emissivity **0.77**. Set **Air through it** to zero for a sealed box and enter **12 mm** for **Board standoff**.

![The enclosure size sets the wall area. Standoff is the gap from the underside of the board to the facing wall and helps the Checklist assess clearance.](page-enclosure.png "29.3 19.8 39 10,39.4 30.6 59.1 10.6,29 61.9 25 20.4")

Press **F5**. The room is still at 25 °C. On **Temperatures**, look for **Enclosure** under **Model**. The calculation predicts an inside wall near **35.6 °C** and enclosure air near **45.7 °C**. The board now loses heat to warmer air and walls. U1 reaches **187.3 °C**.

The simple box model uses one internal air temperature. It cannot resolve a hot pocket above a tall part. Check **Checklist** for tight gaps. Changing standoff changes the clearance check, so do not expect a temperature change from that field alone.

## Try a chassis contact instead

Clear **The board is in a box**. This second experiment starts from the open board. Assume a cold plate maintains **35 °C** beneath U1. In **Conditions > Contacts**, press **Add Contact**.

1. Name it **Gap pad** and set **Face** to **bottom**. Leave **Part** blank to use coordinates.
2. Enter `95 -105 105 -95` for **Rectangle**. These are two opposite corners in board millimetres, in the order X0, Y0, X1, Y1. The 10 × 10 mm patch is centred beneath U1.
3. Select **resistance**. Set **Area resistance** to **1 K·cm²/W** and **Chassis** to **35 °C**. Run again.

![Check both minus signs in the Y coordinates. The rectangle, resistance and chassis temperature define the joint.](page-contacts.png "45.1 24.9 17.3 15.6,62.5 24.9 29.9 15.6,26 87.1 9 8.2")

The area is **1 cm²**, so the joint has **1 K/W** of resistance. Hover over the contact on **Board**. About **7.07 W** leaves through the pad, implying a drop of about **7.1 K** across the joint. The remaining heat leaves elsewhere. A **fixed** contact would hold the patch itself at the specified temperature and omit that drop.

## Compare the three cases

![Top layer around U1 with the sealed box on the left and the 35 °C cold plate on the right. The dashed square marks the package above the contact.](qfn-box.png "compare|qfn-pad.png|Sealed box|Cold plate|49")

| Setup | F.Cu peak | U1 junction | Margin to 125 °C |
| --- | ---: | ---: | ---: |
| Open board | 166.2 °C | 173.4 °C | −48.4 °C |
| Sealed box | 180.1 °C | 187.3 °C | −62.3 °C |
| Open board with gap pad | 102.6 °C | 109.0 °C | +16.0 °C |

The last result depends on keeping the plate at **35 °C** while it accepts the heat. Check that assumption and the compressed pad resistance on the assembly. If the plate itself warms substantially, repeat with its operating temperature.
