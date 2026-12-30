Open **Simulate > Transient Simulator…** (**Ctrl+Shift+T**) from Board mode or SI Lab. Set **Circuit**, **Via** and **Solver** in the top row. Use the example above to [play the two field recordings](../../tutorials/via-return-path/) or reproduce the comparison in FYSA.

## Select a model

| Solver | Inputs and outputs |
| --- | --- |
| **Circuit** | Use the selected routes or the SI Lab schematic. Inspect pin voltages, branch currents and receiver measurements, including on circuits without a via. |
| **Circuit + plane voltage** | Drive a rectangular pair of reference planes with the selected via current. Play the signed plane voltage map or inspect the transfer impedance at a frequency. |
| **Compare return paths** | Hold the injected current fixed and compare return via patterns or mounted capacitors. Double-click a result to solve the circuit again with that geometry. |
| **3D fields • built-in** | Solve one signal via, its returns and straight feeds on a finite four-layer coupon. The built-in finite-difference time-domain solver needs no separate installation. |
| **3D fields • openEMS coupon** | Run the external solver on the finite example geometry with a Gaussian pulse normalised to 1 V peak at the driven port. |
| **3D fields • openEMS board cutout** | In Board mode, use the original local copper with extended feeds. Coupon edits do not affect the cutout. Set up openEMS in [Solve in 3D](../board-vias/). |

In Board mode, select the signal before opening the simulator. FYSA uses the nearby reference copper on either side of the transition to estimate a rectangular overlap. A missing or ambiguous pair of planes leaves **Circuit** available. In SI Lab, review the estimated stackup on **Via** for a hand-drawn barrel.

## Configure the return path

On **Via**, check the reference nets, plane dimensions, layer separations, dielectric properties, drill, pad and antipad. X and Y are in millimetres from the lower left corner of the plane rectangle.

- **Same net.** Select a ring of return vias or choose **Custom**. Drag the green posts in the preview or enter one X,Y pair per line.
- **Different nets.** Use a mounted capacitor. Enter its position, capacitance, equivalent series resistance and equivalent series inductance. A copper via would short the nets.
- **Use finite via in circuit.** Substitute a short single-ended via with pad capacitance, outer posts and the loaded plane pair. This option requires a barrel without integral stubs. Leave it clear to retain the original circuit model.

A floating pair has no DC return. A sustained net current can charge the planes even when both carry the same ground net name.

## Drive and probe a circuit

Select a step, pulse, sine, clock, PRBS or repeating bit pattern. **Circuit stimulus** uses the schematic settings. **Apply to** can override one driver. IBIS buffers use their switching curves and the selected corner. Single-shot simulations omit IBIS-AMI equalisers.

For recorded data, select **CSV / SPICE PWL**. Supply time and voltage columns such as `Time [ns],V [mV]`, or a waveform such as `PWL(0 0 50p 0 100p 2 200p 0)`. **Expression** accepts time in seconds and frequency in hertz.

Double-click a horizontal field section to add a plane probe and rerun. Click a probe to select it and press **Delete** to remove it. Drag it to move it before a run. **Probes** lists the positions, where you can type exact values.

The scope can display voltage or current. Select traces, drag the cursor to inspect a sample and use the mouse wheel to zoom. **CSV** exports all traces in SI units. See **Measurements & model** for assumptions and available receiver measurements.

For **Circuit + plane voltage**, drag the cursor in **Impedance** to see the spatial response to a 1 A drive at the selected via. A neighbouring plane probe measures unloaded exposure. Include the quiet circuit and its termination to study receiver crosstalk. With the finite model enabled, up to 16 eligible tagged vias can load each other on one plane pair.

## Read the 3D fields

Select **E + surface current** and choose the face to inspect. Colour gives the electric field magnitude halfway between the planes. Arrows show sheet current direction on the selected face above a display threshold. The two planes have separate inner and outer faces.

- **XY + XZ** shows a horizontal section and a vertical cut along the feed. **Slice** moves the section.
- Drag to pan, hold **Shift** and drag to orbit, and scroll to zoom, as in the 3D board view.
- **Electric field** and **Magnetic field** show magnitude. **E z** shows the signed vertical component. **Power flow** uses the vector product of the electric and magnetic fields.
- **Displacement current** uses the change in electric field between stored frames. Shorten the record if a transition occupies too few frames.
- **Arrows** sets the length of the arrows. **Uniform** shows direction alone. **Proportional** follows the magnitude and **Square root** brings out the weaker arrows.
- **Pin A** holds the first result, including the colour scale. Run B with the same solver and time settings. Check that both probe positions are identical.

![The SI Lab field view with one time cursor for both runs. The upper views share a colour scale and the lower plot shows voltage between the planes.](transient-silab.png "26.4 57.7 4.1 3.0,26.4 9.5 17.4 3.6")

## Check mesh sensitivity

The built-in solver updates E and H on a staggered Yee grid. It interpolates the fields to cell centres at the same half time step for display. The mesh sets the internal time step. **Sample interval** controls the input waveform. The scope retains every solver step even when memory limits the animation frame count.

Repeat the [four-layer example](../../tutorials/via-return-path/) with **Finer 3D mesh**. Use the same 1 ns pulse record, 40 ps edges, 50 Ω source and load, 1.2 mm return radius and P1 at (21, 7.5) mm in SI Lab.

| Peak absolute voltage at P1 | Standard mesh | Finer mesh |
| --- | ---: | ---: |
| No return vias | 147 mV | 145 mV |
| Four return vias | 18.6 mV | 18.8 mV |

The two meshes agree within 3% here. These results have no measured calibration.

The mesh is fine at the edges of the traces and round the via, and coarse over the rest of the planes. Trace width, pad, antipad, drill and layer heights all count, including steps much smaller than a cell. With 0.2 mm outer dielectrics and a Dk of 4.2, the feed impedance follows the Hammerstad and Jensen closed form:

| Trace width | Standard mesh | Finer mesh | Closed form |
| --- | ---: | ---: | ---: |
| 0.2 mm | 71.4 Ω | 72.1 Ω | 72.5 Ω |
| 0.38 mm | 51.3 Ω | 51.5 Ω | 51.3 Ω |
| 0.5 mm | 43.2 Ω | 43.3 Ω | 43.2 Ω |
| 0.59 mm | 38.7 Ω | 38.8 Ω | 38.7 Ω |

> **FYSA 1.5.0 and earlier use one coarse mesh.** There, trace widths from 0.38 to 0.59 mm give identical results and a return via's drill has no effect. Use a newer build to compare trace widths or drills.

The coupon has perfect conductors, a uniform dielectric, loss approximated at 5 GHz and an absorbing region outside the board. Its plane pair is 30 × 15 mm with a 1 mm gap and 0.2 mm outer dielectrics. The signal via has a 0.3 mm drill, 0.6 mm pad and 1 mm antipad. The traces are 0.38 mm wide. Check critical amplitudes against measurements or a converged model of the actual geometry.

**Replay loaded TX from circuit** launches the loaded single-ended transmitter waveform from a matched 50 Ω source. The 3D reflection cannot feed back into the driver in this mode.
