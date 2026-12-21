Fabrication artwork can answer a useful question even without a schematic. For example, how much voltage is lost between two accessible test points on a feed? You supply the net names, terminal positions and electrical values that the artwork lacks.

## Collect the copper and drills

Use copper Gerbers from one export, in the same coordinate system, with the matching Excellon drill data and board outline. Take layer thicknesses from the fabrication drawing. Keep plated and non-plated holes identifiable. A coloured ring around a drill location on the artwork alone does not establish a conducting barrel.

For practice, use the **KiCad Sandbox** download. The ZIP contains the native design. In KiCad 9, plot the saved **F.Cu**, **B.Cu** and **Edge.Cuts** layers from a working copy and generate the matching plated drill file. Use the same origin for both exports. Keep the original native import as a reference. If you only need the electrical exercise, use the native design and the [return path tutorial](../../tutorials/return-vias/).

## Assign the file roles

Choose **File > Import Gerber Files…** or **Ctrl+G**. Under **Files & roles**, choose **Add Files…** and select the set. Check each inferred role. A mask opening or paste layer assigned as copper can create an apparently plausible but electrically incomplete board.

![Check the roles assigned to the bottom copper, outline, top copper and drill file.](assigned.png "79 19 10 8,78 41 20 37")

In **Stackup**, put the layers in physical order. The practice board has a nominal thickness of 1.6 mm. To match its explicit layer values, use **35 µm** copper on each side and **1.51 mm** between the layers. The sum is **1.58 mm**. Review the thicknesses again after redistributing a dielectric or changing copper weight.

![Set the total to 1.580 mm and check both copper entries and the dielectric below the top layer.](fab-stack.png "31 35 67 9,49 73 49 22")

In **Review & import**, check the outline and drill positions against familiar features. On the example, two through connections should align with the two return pads. If every drill has the same offset, check the plot origin and units before proceeding.

## Name copper and add markers

1. On **Board**, press **E**. Select the supply island and use **Name copper** to assign `+5V`. Name the return `GND` and check its connectivity across layers.
2. Choose the **red triangle** and click the feed at the source end. Name the free marker, set **5 V**, check its layer and apply.
3. Choose the **blue triangle** and place a **1 A** sink at the load end. Keep the same return convention at both ends. Press **Esc** to cancel an armed marker.

![The red and blue controls place free sources and sinks at a physical point on copper.](edit-tools.png "21 14 35 68")

Use **Single net** at both ends for a feed-only check with an ideal return. Use **Two nets** only when you can identify the physical return connection for each terminal. Free markers inject current at a different contact from a full component pad. Allow for that difference when comparing the result with the native project.

## Validate before exporting

For a repeatable **single-net** check, place the 5 V source at **(100, −99) mm** and the 1 A sink at **(120, −99) mm** on **TOP**. These are the centres of the two feed pads in FYPA's coordinates with the example's plot origin. Check the marker locations on the copper. Press **F5** and read the voltage difference on **Nodes**.

| Contact model | Feed loss at 1 A |
| --- | ---: |
| Native KiCad pads | 15.04 mV |
| Gerber artwork with point markers | 16.23 mV |

The two points force current to spread across the pad area before entering the track. The native pad connection distributes the current over a larger contact. The difference is about **1.19 mV** in this run. Marker location and local mesh size matter near a point contact. Neither feed measurement includes the ground loss.

Save the `.fypa` project and keep the artwork beside it. Record the confirmed layer assignments and assumed plating. Gerber data cannot establish a capacitor model, assembly variant or via fill specification by itself.
