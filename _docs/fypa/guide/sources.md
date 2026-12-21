A **SOURCE** holds a voltage between two reference points. Current depends on what the loads draw and on how they are connected. Establish both ends of the electrical measurement before entering a number.

## Choose where to work

On a board with a schematic netlist, open **Sources & Sinks > Sources & regulators**. Select the part and check the output net. Choose **Add** to create an entry or override an existing schematic instruction. **Topology** is useful when you need to follow a rail through several parts.

To work directly from a footprint, select **Board**, press **E** and click the part. Use the component name at the top of the editor to verify the selection. If you only have copper, follow the [free marker procedure](../gerber/).

![Board gives access to Edit. Topology and Sources & Sinks provide two other views of the same setup.](nav.png "21 12 44 34,67 61 9 37")

For a large design, **Auto setup…** can propose sources, loads and regulators. Review the proposed net names and roles against the circuit. Confirm the values at the operating point before applying them. A connector on a supply net could be feeding another board or receiving power from it.

## Define the return

Open the KiCad Sandbox and select U1 in the editor. Choose **Unlock to edit** to inspect the fields. **Voltage** is 5 V, **P net** is `+5V` and **N net** is `GND`. Check that pad 1 sources the current and pad 2 takes the return. Apply only the changes you intend to keep.

![In Two nets mode the supply and return each have a physical connection to U1.](source.png "28 15 70 17,2 55 96 26")

- **Single net** uses an ideal return. It is useful for a test strip when you only want the loss on the conductor between two contacts.
- **Two nets** includes the return copper. Use it when the voltage at a connector, amplifier or processor depends on the local ground.

Keep the return convention consistent across the circuit. An ideal-return source cannot collect current from an isolated physical ground plane. If the positive and negative connections are on different connectors, use the P and N designator fields to identify their respective parts.

## Move the sense point

Run the 1 A example once with **Sense DES** and **Sense N DES** blank. A blank field keeps regulation at the source. The source holds **5.000 V** locally and U2 sees about **4.98226 V**.

On a separate copy, select U1. Enter `U2` in **both** sense designator fields. Select its supply and return pads if prompted. Keep the current-carrying P and N connections on U1. Apply and re-run.

![The two sense entries choose the measurement points independently of the supply terminals.](sense.png "2 35 96 30")

| Sense points | Across U1 | Across U2 |
| --- | ---: | ---: |
| Local at U1 | 5.00000 V | 4.98226 V |
| Remote at U2 | 5.01774 V | 5.00000 V |

![The U2 positive pad now sits above 5 V relative to U1 ground. Subtract the U2 return to recover exactly 5 V.](sense-pads.png "74 35 14 29,74 64 14 15")

The supply compensates for the lost voltage. The same 1 A still heats the copper. Use remote sensing only if the real supply has that feedback connection, and check that the required output is attainable. Loads near U1 may now see a higher voltage.
