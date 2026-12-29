**Verification** assesses how closely FYSA reproduces known solutions for stated geometry and circuits. **Validation** compares its predictions with measurements on physical boards. Measured data were found for single-ended microstrip only.

## Results within 5 %

| Result | Compared with | Worst error |
| --- | --- | --- |
| [Stripline impedance](impedance/), single and coupled | Exact solution | **0.10 %** |
| [Thin microstrip impedance](impedance/) | Published formula | **0.32 %** |
| [Impedance of eight board cross-sections](impedance/) | Two independent field solvers | **0.6 %** |
| [Reflections, multi-drop and near-end crosstalk](waveforms/), 500 ps edges | ngspice | **0.12 %** of the swing |
| [Far-end crosstalk](waveforms/), 500 ps edges | ngspice | **0.8 %** of the swing |
| [Edges of 50 to 200 ps](waveforms/index.html#fast-edges-on-a-slow-pattern), both engines | ngspice | **0.33 %** of the swing |
| [Conducting IBIS clamps](waveforms/), **Accurate** engine | ngspice | **0.14 %** of the swing |
| [Conductor resistance](loss/), 1 to 10 GHz | Full-wave 2D solver | **2.4 %** |
| [Total loss](loss/), 1 to 10 GHz | Full-wave 2D solver | **4.9 % low** |
| [Loss across a plane slot or split](vias-and-planes/) to 10 GHz, fast model | openEMS, 3D | **0.3 dB** |
| [Impedance of a 3 mm microstrip](measured/), two boards | Measurement | **1.0 %** |
| [Phase through a microstrip section](measured/) to 14 GHz | Measurement | **0.6 %** |
| [Impedance of a coplanar line](measured/), one board | Measurement | **2.8 % high** |
| [First transmission minimum of a stepped line](measured/) | Measurement | **3.6 % high** |

## Results with larger errors

| Result | Compared with | Worst error |
| --- | --- | --- |
| [Via impedance](vias-and-planes/), fast model | openEMS, 3D | **5.8 % low** |
| [Via stub resonance](vias-and-planes/), fast model | openEMS, 3D | **8 % low** |
| [Capacitance of a via stub](vias-and-planes/), fast model | openEMS, 3D | **61 % high** |
| [Resonance of an open stub](measured/) on a board, surface pads off | Measurement | **6.1 % low** |
| [The same stubs](measured/) at the default settings | Measurement | **11.8 % low** |
| [Conducting IBIS clamps](waveforms/), **Live** engine | ngspice | **8.8 %** of the swing |

FYSA can solve a via or plane crossing [in 3D](vias-and-planes/index.html#solve-in-3d) where the fast model is not accurate enough. The [known limits](known-limits/) state the direction of each error.

## Types of evidence

| Evidence | Establishes | Does not establish |
| --- | --- | --- |
| **Formula** | The equations are solved correctly | That the equations represent the board |
| **Independent code** | Agreement with a separate program that shares no code with FYSA | That the inputs, such as Dk and copper width, are right |
| **Published measurement** | Agreement of the whole model with that hardware | Agreement for other structures or boards |

js-2d-fields, MMTL, openEMS and ngspice are independent programs. Their authors, and those who published the measurements, have not reviewed or endorsed FYSA. FYSA has not been compared with a commercial solver.

## Error definitions

Signed error is the FYSA result minus the reference, as a percentage of the reference. Waveform differences are the largest at any instant, as a percentage of the reference's peak-to-peak swing.

**RMS complex error** is the root mean square of |S(FYSA) − S(reference)| over the stated band. It includes magnitude and phase. A value of 0 is exact, and 1 is the size of a full reflection.

## Applicable version

The figures were run on the [FYSA source revision of {{version.date}}](https://github.com/anarthrous-eda/FYSA/tree/{{version.commit}}). Earlier builds lack the current models of vias, plane gaps, microstrip dispersion, width steps and ground copper beside a trace, and their errors are larger. Each comparison links to its source file at that revision.
