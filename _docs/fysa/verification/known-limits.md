This page lists the known errors and the configurations that have not been compared. A conservative error makes a signal look worse than the reference.

## Known errors

| Configuration | Error | Conservative |
| --- | --- | --- |
| Via stub, fast model | Resonance 25 to 29 % high | **No**, a stub may resonate inside the band |
| Via, fast model | Impedance 28 % low, or 44 % low without a return via | Mostly, reflection reads high with return vias. **No** without them, loss is left out |
| Via solved in 3D, **Normal** mesh | Reflection magnitude 2 to 6 dB low on a via with two return vias | **No**, reflection reads low |
| Trace across a slot, fast model | Loss 0.6 dB at 5 GHz where the reference has 1.5 dB | **No**, loss reads low |
| Trace across a split, fast model | Loss 3.7 dB at 5 GHz where the reference has 2.7 dB | Yes, loss reads high |
| Microstrip above 5 GHz | Phase delay 4 to 7 % short | Depends on the use |
| Ground copper beside a trace | Left out. Impedance 29 % high with 0.5 mm gaps on a 1.5 mm board | Depends on the target |
| Bare microstrip and unlike-ply stripline | Total loss 5 to 14 % high from 1 to 10 GHz | Yes, loss reads high |
| Open stubs on thin microstrip that end on component pads | Resonance 6 to 13 % low with **Model surface pads** on, 4 to 7 % low with it off | Yes, a stub reads longer than it is |
| Clamps that conduct, **Live** engine | Overshoot reads high. FYSA shows a warning | Yes |
| Edges of 100 ps or less on a slow pattern, **Accurate** engine | Up to 1.7 % of the swing | **No**, peaks read low |
| Far-end crosstalk with slow edges | Peak 2.8 % high in the case tested | Yes, in that case |

For a critical via, stub or plane crossing, use [Solve in 3D](../vias-and-planes/index.html#solve-in-3d).

## Board tolerances

Impedance varies as one over the square root of Dk. FR-4 grades span a Dk of about 3.8 to 4.8, which moves impedance by up to about 9 % from the value at 4.5. Enter the fabricator's Dk, finished copper thickness and finished trace width. Their effect usually exceeds the field solver's error.

## Configurations not compared

- **Measured stripline, differential pairs, vias and crosstalk.** No open data were found.
- **A complete product board.** The cases are test structures and synthetic circuits.
- **Commercial solvers.**
- **Measured eyes.** No eye has been compared with an instrument.
- **Noise budgets.** Supply and return-path noise have checks against formulas and FYPA, but none against a measurement.
- **Interface profiles.** The limits for USB, PCIe, DDR and others are guide values and do not replace a compliance test.

## Features without a model

- Microstrip dispersion, width steps and open ends.
- Ground copper on the trace's own layer.
- Trapezoidal etching. Traces are rectangular.
- Change of Dk with position in the glass weave.
- Radiation. FYSA does not predict emissions.
