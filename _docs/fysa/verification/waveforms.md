ngspice is an open-source circuit simulator. It solves each circuit step by step in time. FYSA's **Live** engine solves in the frequency domain, and the two programs share no code. Each circuit was described separately to both programs with the same component values, and the waveforms were compared at every FYSA sample.

![Voltage at the second receiver of a two-receiver net, PRBS7 at 1 Gb/s. The FYSA and ngspice curves coincide within 8.3 mV on a 7.1 V swing.](fig:waveform-chart)

## Reflections and multi-drop nets

```case
title = "Largest difference at any instant"
kind = "Independent code"
reference = "ngspice, as supplied with KiCad 10. Driver 3.3 V with 500 ps edges, 50 Ω lines at an effective Dk of 3.6."
columns = ["Circuit", "ngspice peak", "FYSA peak", "Largest difference"]
rows = [["150 mm unterminated line, single pulse", "5.195 V", "5.197 V", "0.10 %"], ["The same line, PRBS7 at 1 Gb/s", "6.950 V", "6.951 V", "0.10 %"], ["Two receivers, 22 Ω resistor and a stub", "5.468 V", "5.474 V", "0.12 %"], ["300 mm line with 6 Ω of resistance", "6.119 V", "6.128 V", "0.10 %"]]
plain = "The difference is a percentage of the waveform's peak-to-peak swing. **Live** and **Accurate** give the same percentages on these four circuits."
mesh = "Live engine, default settings. The lines have no skin effect or dielectric loss."
```

## Crosstalk

```case
title = "Noise on a quiet line beside a switching line"
kind = "Independent code"
reference = "ngspice, with the coupled pair represented by its exact even and odd modes. 100 mm of coupled line, 50 Ω at each end."
columns = ["Position on the quiet line", "ngspice peak", "FYSA peak", "Largest difference"]
rows = [["Near end", "113.8 mV", "114.0 mV", "0.20 %"], ["Far end", "77.9 mV", "80.1 mV", "3.94 %"]]
plain = "FYSA's far-end peak is 2.8 % high."
weak = "The far-end pulse has edges of about 60 ps, set by the difference in delay between the modes. FYSA's default step for a 500 ps driver is 42 ps. With a step four times smaller, the largest difference falls from 6.1 mV to 1.3 mV."
mesh = "Both engines give the same result."
```

## Nonlinear IBIS buffers

```case
title = "IBIS clamps that conduct"
kind = "Independent code"
reference = "ngspice, with the buffer that the test IBIS file was generated from. The clamps have a 0.3 V knee and 5 Ω."
columns = ["Circuit", "ngspice peak", "FYSA peak", "Largest difference"]
rows = [["10 Ω driver, IBIS receiver, **Accurate**", "2.204 V", "2.204 V", "0.14 %"], ["IBIS driver and receiver, **Accurate**", "2.118 V", "2.118 V", "0.12 %"], ["IBIS driver and receiver, **Live**", "2.118 V", "2.329 V", "8.77 %"]]
plain = "**Accurate** recovers the driver's switching from its IBIS voltage-time tables."
weak = "**Live** replaces each buffer with a linear model, so it overstates overshoot when a clamp conducts. Use **Accurate** for those nets."
mesh = "Supply 1.8 V, 100 mm lines, no package."
```

## Fast edges on a slow pattern

```case
title = "Two-receiver net with faster edges"
kind = "Independent code"
reference = "ngspice, on the same two-receiver net. A time step three times smaller did not change the reference."
columns = ["Edge and bit rate, PRBS7", "Live", "Accurate"]
rows = [["500 ps at 1 Gb/s", "0.12 %", "0.12 %"], ["200 ps at 1 Gb/s", "0.04 %", "0.04 %"], ["100 ps at 1 Gb/s", "0.02 %", "0.47 %"], ["50 ps at 1 Gb/s", "0.01 %", "1.70 %"], ["50 ps at 4 Gb/s", "0.33 %", "0.28 %"]]
plain = "Each value is the largest difference as a percentage of the swing. **Accurate** loses accuracy when the edge is a small fraction of the bit and the net has narrow resonances."
weak = "On the 50 ps, 1 Gb/s case **Accurate** reads the peak 0.1 V low on 5.9 V, which is unconservative. The cause is the fixed set of frequencies at which **Accurate** samples the net: over a long pattern it steps past narrow resonances. For linear buffers with edges this fast, use **Live**."
mesh = "The net is unterminated, so reflections persist and the effect is pronounced."
```

The [reproduction procedure](../check-it-yourself/) gives the netlist for the first circuit.
