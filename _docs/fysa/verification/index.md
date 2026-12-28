**Verification** assesses how closely FYSA reproduces known solutions for stated geometry and circuits. **Validation** compares its predictions with measurements on physical boards. Measured data were found for single-ended microstrip only.

## Results within 5 %

| Result | Compared with | Worst error |
| --- | --- | --- |
| [Stripline impedance](impedance/), single and coupled | Exact solution | **0.10 %** |
| [Thin microstrip impedance](impedance/) | Published formula | **0.32 %** |
| [Impedance of eight board cross-sections](impedance/) | Two independent field solvers | **0.6 %** |
| [Reflections, multi-drop and near-end crosstalk](waveforms/), 500 ps edges | ngspice | **0.2 %** of the swing |
| [Conducting IBIS clamps](waveforms/), **Accurate** engine | ngspice | **0.14 %** of the swing |
| [Conductor resistance](loss/), 1 to 10 GHz, microstrip and centred stripline | Full-wave 2D solver | **2.3 %** |
| [Impedance of a 3 mm microstrip](measured/), two boards | Measurement | **2.0 % low** |

## Results with larger or unconservative errors

| Result | Compared with | Worst error |
| --- | --- | --- |
| [Total loss](loss/) of bare microstrip and unlike-ply stripline, 1 to 10 GHz | Full-wave 2D solver | **13.7 % high** |
| [Far-end crosstalk](waveforms/), 500 ps edges | ngspice | **3.9 %** of the swing |
| [Fast edges on a slow pattern](waveforms/index.html#fast-edges-on-a-slow-pattern), 50 ps at 1 Gb/s, **Accurate** engine | ngspice | **1.7 %** of the swing |
| [Resonance of an open stub](measured/) on a board | Measurement | **7.3 % low** |
| [Via impedance](vias-and-planes/), fast model | openEMS, 3D | **28 to 44 % low** |
| [Via stub resonance](vias-and-planes/), fast model | openEMS, 3D | **25 to 29 % high** |
| [Loss across a plane slot](vias-and-planes/) at 10 GHz, fast model | openEMS, 3D | **2.1 dB, reference 5.5 dB** |
| [Microstrip phase above 5 GHz](measured/) | Measurement | **6.8 % short** at 14 GHz |
| [Line with ground copper beside it](measured/) | Measurement | **Impedance 29 % high** |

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

The figures were run on FYSA's source code of **{{version.date}}**. An earlier build may lack the plane-gap model, the statistical eye and **Solve in 3D**. Source files named below each comparison are in the FYSA repository, which is [open on request](../../index.html#start).
