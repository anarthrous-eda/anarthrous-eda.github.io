This page lists the known errors and the configurations that have not been compared. A conservative error makes a signal look worse than the reference.

## Known errors

| Configuration | Error | Conservative |
| --- | --- | --- |
| Via stub, fast model | Resonance 5 to 8 % low and capacitance 61 % high | Yes, a stub reads worse than it is |
| Via, fast model | Impedance 4 to 6 % low | Depends on the use |
| Via with return vias to 5 GHz, fast model | Reflection 4 to 6 dB low, where it is below −26 dB | **No**, reflection reads low |
| Via at 20 GHz, fast model | Insertion loss 0.3 dB high, or 0.9 dB high without a return via | Yes, loss reads high |
| Trace across a slot, fast model | Loss up to 0.35 dB low between 10 and 20 GHz | **No**, loss reads low |
| Wide microstrip, 1.5 mm on 0.8 mm | Total loss 4.9 % low at 10 GHz | **No**, loss reads low |
| Ground copper beside a trace | Impedance 2.8 % high on the one line compared | Depends on the target |
| Ground copper beside a trace, **Impedance** tab | Left out. About 30 % high on the same line | Depends on the target |
| Large step in trace width, 8 mm to 1 mm | First transmission minimum 3.6 % high | Depends on the use |
| Open stubs on thin microstrip that end on component pads | Resonance 3 to 12 % low with **Model surface pads** on, 0 to 6 % low with it off | Yes, a stub reads longer than it is |
| Clamps that conduct, **Live** engine | Overshoot reads high. FYSA shows a warning | Yes |
| Far-end crosstalk with slow edges | Peak 1.5 % high in the case tested | Yes, in that case |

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

- Dispersion of coupled microstrip. Single traces have it.
- Width steps of coupled traces, inner layers and What-if lines.
- Tees and bends as discontinuities.
- Ground copper beside a differential pair. Beside a single trace it is taken as connected to its plane.
- The edges and resonances of finite planes, and coupling through a gap between the traces of a pair in What-if mode.
- Trapezoidal etching. Traces are rectangular.
- Change of Dk with position in the glass weave.
- Radiation. FYSA does not predict emissions.
