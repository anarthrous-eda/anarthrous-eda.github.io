FYSA has two methods for a via or a trace that crosses a gap in its reference plane. The **fast model** is calculated from the board's copper in every run. **Solve in 3D** runs the openEMS full-wave solver on that part of the board and uses the result in later simulations.

The reference is a set of fine-mesh openEMS runs on a four-layer, 1.4 mm board. The via has a 0.3 mm barrel, 0.6 mm pads and 1.0 mm clearance holes. Three mesh sizes agree within about 3 % for the via and 0.02 dB for the slot.

![Error in the reflection of a via with two return vias, 1 to 20 GHz. The value is the magnitude of the complex difference from the reference, for the fast model and a Normal 3D solve.](fig:via-chart)

## Fast model of a via

```case
title = "Signal via through two planes"
kind = "Independent code"
reference = "openEMS, 3D finite-difference time-domain, fine mesh."
rows = [["Added delay, two return vias", "10.13 ps", "9.58 ps", "−5 %"], ["Impedance, two return vias", "56.5 Ω", "53.2 Ω", "−6 % (approx.)"], ["Impedance, no return via", "65.0 Ω", "62.2 Ω", "−4 % (approx.)"], ["Insertion loss at 10 GHz, no return via", "1.42 dB", "1.59 dB", "+0.17 dB"], ["Resonance of a 1.4 mm stub", "20.8 GHz", "19.1 GHz", "−8 %"], ["Capacitance of the stub", "133 fF", "214 fF", "+61 %"]]
plain = "The fast model solves the capacitance of the barrel, its pads and the holes in the planes, and the impedance of the space between the planes. It includes the return current through nearby ground vias and the power lost between the planes. The reference impedance is an equivalent value derived from delay and low-frequency reflection."
weak = "The stub resonance is 5 to 8 % low against the three reference meshes. The stub's reflection below resonance is 2 to 4 dB high, so a stub reads worse than it is. The reflection of a via with return vias reads 4 to 6 dB low up to 5 GHz, where both results are below −26 dB. At 20 GHz the insertion loss reads 0.3 dB high with return vias and 0.9 dB high without. One constant in the model, the distance a trace reaches over the clearance hole, was chosen by comparison with 3D runs."
mesh = "Lossless materials in both programs. **Vias from their fields** on, the default."
source = "docs/validation-crosscheck.md"
```

## Fast model of a slot and a split

```case
title = "Insertion loss of a trace across a gap in its plane"
kind = "Independent code"
reference = "openEMS. A 1 × 8 mm slot, and a 1 mm split across the whole plane."
rows = [["Slot, 1 GHz", "0.05 dB", "0.03 dB", "−0.02 dB"], ["Slot, 5 GHz", "1.50 dB", "1.50 dB", "0.00 dB"], ["Slot, 10 GHz", "5.53 dB", "5.71 dB", "+0.18 dB"], ["Split, 1 GHz", "0.70 dB", "0.69 dB", "−0.01 dB"], ["Split, 5 GHz", "2.65 dB", "2.64 dB", "−0.01 dB"], ["Split, 10 GHz", "4.00 dB", "4.05 dB", "+0.05 dB"]]
plain = "The delay added by the slot is 12.31 ps, against 12.24 ps in the reference. FYSA solves the opening as a slot line, including its resonance and the power it radiates. Two other slots, 1 × 4 mm and 0.5 × 12 mm, are within 0.05 dB to 5 GHz and 0.3 dB at 10 GHz."
weak = "The planes are endless in both programs, so the resonances of a real plane are not included. A split with capacitors across it has not been compared. A slot reads up to 0.35 dB low in loss between 10 and 20 GHz."
mesh = "**Model plane gaps** on, the default."
source = "docs/validation.md"
```

## Differential pair across a gap

```case
title = "Differential insertion loss of a pair at 10 GHz"
kind = "Independent code"
reference = "FYSA's own 3D solve at the Fine setting, which uses openEMS. Two 0.2 mm traces, 1.2 mm between centres."
rows = [["1 × 8 mm slot", "0.28 dB", "0.33 dB", "+0.05 dB"], ["1 mm split", "0.48 dB", "0.53 dB", "+0.05 dB"]]
plain = "The RMS difference of all S-parameters to 20 GHz is 0.019 for the slot and 0.020 for the split. The fast model couples the two traces through the opening."
weak = "FYSA built the geometry for both results, so this check is less independent than the ones above. In What-if mode the two traces do not couple through the opening."
mesh = "**Model plane gaps** on, the default. Lossless."
source = "docs/validation.md"
```

## Solve in 3D

```case
title = "RMS complex error to 20 GHz, reflection / transmission"
kind = "Independent code"
reference = "The same fine-mesh openEMS runs, with a separately written geometry and mesh."
columns = ["Structure", "Fast model", "Solve in 3D, Normal", "Solve in 3D, Fine"]
rows = [["Via, two return vias", "0.035 / 0.026", "0.008 / 0.016", "0.011 / 0.016"], ["Via, no return via", "0.029 / 0.045", "0.007 / 0.013", "0.008 / 0.011"], ["Via with a stub", "0.098 / 0.108", "0.031 / 0.039", "0.011 / 0.018"], ["1 × 8 mm slot", "0.022 / 0.026", "0.015 / 0.015", "0.017 / 0.016"]]
plain = "A 3D solve gains most on a via with a stub, where **Normal** reduces the error by about a factor of 3. A plain via or a straight slot gains less, because the fast model is already close. Each Normal solve took 6 to 7 s on a 20-thread Windows PC. A via on a dense 14-layer board takes longer."
weak = "Both sides use openEMS. This verifies the way FYSA extracts, meshes and connects the structure. It does not verify openEMS, and no via result has been compared with a measurement."
mesh = "openEMS 0.37.0, lossless."
source = "docs/solver-3d.md"
```

## Limits of the comparison

The tables above use one via geometry and one stackup. Six further via shapes and two differential vias were compared with FYSA's own 3D solves only. Back-drilled vias and connector footprints have no independent reference. The 3D solve straightens the traces beside the via and leaves out neighbouring signals.
