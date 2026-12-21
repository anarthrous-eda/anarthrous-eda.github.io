Imagine putting a voltmeter across U2. Its red lead touches pad 1 and its black lead touches pad 2. Would the reading change if you moved just the black lead back to the power supply?

You'll make both measurements on a two-layer board. The feed is a narrow track on the front. The current returns through two vias and a sheet of copper on the back.

## Open the two-layer board

1. Extract the example ZIP above to a new folder you can write to. Keep the three KiCad files together.
2. Start **FYPA**. On **Home**, choose **Open Design…** under **FYPA DC** or **FYPA AC + DC**. Both modes can run this example.
3. Browse to `ExampleDesigns/KiCad_Sandbox` and open `KiCad_Sandbox.kicad_pro`. You can also use **Ctrl+O** from an open board.

![Open Design on the AC + DC card also gives access to the DC solver.](home.png "53 56 18 12")

Open **Properties**. The design report should list four pads, two vias and two copper layers. Both layers are **35 µm** thick. Leave the board at **20 °C** with **Standard** solve quality and self-heating off.

![The report gives the number of vias and the copper thickness used for each layer.](stack.png "44 12 25 11,15 63 13 35")

## Follow the current

Open **Topology**. The electrical properties on the KiCad footprints give **U1** the role `SOURCE` at **5 V** and **U2** the role `SINK` at **1 A**. They share `+5V` and `GND`. Leave both entries in place.

Press **Run** or **F5**. If FYPA asks which loads to solve, include U2. If the design has already solved on opening, go straight to the result.

![The solved network shows the regulated voltage at U1 and the voltage across U2.](loop.png "34 55 8 14,51 55 11 14")

The load receives about **4.982 V**. To find the lost voltage, separate the feed from the return.

## Move the black lead

Open **Nodes**. Leave **Role** and **Rail** on **All** so the return pins remain visible. Read **Voltage (V)** for the two U2 rows. Match the pad names because the sort order can change.

![U2-1 is the supply pad. U2-2 is the return pad beside it. Read both voltages.](pins.png "28 34 8 30,74 34 14 30")

| Voltmeter leads | Reading |
| --- | ---: |
| U1-1 to U1-2 | 5.00000 V |
| U2-1 to U1-2 | 4.98496 V |
| U2-2 to U1-2 | 0.00270 V |
| U2-1 to U2-2 | 4.98226 V |

Subtract the local return from the supply pin. **4.98496 − 0.00270 = 4.98226 V**. Moving the black lead to U1 makes the rail look **2.70 mV** better than it is at U2.

## Account for the loss

On **Board**, select **Voltage**, show `GND` and isolate `B.Cu`. Follow the two via positions in the return plane. Current enters near U2 on the right and leaves near U1 on the left. The voltage falls along that route.

The feed loses about **15.04 mV** and the return adds **2.70 mV**. At 1 A, the complete loop therefore has about **17.74 mΩ** of resistance. Keep that value for the [2 A test](../load-step/).

> **Only two rows visible?** Clear Global Focus as well as the rail filter. If there is no solved voltage, check that the schematic was extracted beside the board and that U2 was included in the run.
