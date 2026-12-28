FYSA has two methods for a via or a trace that crosses a gap in its reference plane. The **fast model** is a short equivalent circuit used in every run. **Solve in 3D** runs the openEMS full-wave solver on that part of the board and uses the result in later simulations.

The reference is a set of fine-mesh openEMS runs on a four-layer, 1.4 mm board. The via has a 0.3 mm barrel, 0.6 mm pads and 1.0 mm clearance holes. Three mesh sizes agree within about 3 % for the via and 0.02 dB for the slot.

![Error in the reflection of a via with two return vias, 1 to 20 GHz. The value is the magnitude of the complex difference from the reference, for the fast model and a Normal 3D solve.](fig:via-chart)

## Fast model of a via

```case
title = "Signal via through two planes"
kind = "Independent code"
reference = "openEMS, 3D finite-difference time-domain, fine mesh."
rows = [["Added delay, two return vias", "10.13 ps", "9.81 ps", "−3 %"], ["Impedance, two return vias", "56.5 Ω", "40.1 Ω", "−28 % (approx.)"], ["Impedance, no return via", "65.0 Ω", "35.2 Ω", "−44 % (approx.)"], ["Resonance of a 1.4 mm stub", "20.8 GHz", "26.0 GHz", "+25 %"]]
plain = "The fast model treats the barrel as a coaxial line. Its delay is close to the reference. The reference impedance is an equivalent value derived from delay and low-frequency reflection."
weak = "The stub resonance is unconservative: a stub that FYSA places above the signal's band may lie inside it. The fast model also omits power lost between the planes. Without a return via, the reference shows 1.42 dB of insertion loss at 10 GHz and the fast model 0.16 dB."
mesh = "Lossless materials in both programs. **Via pad capacitance** off, the default."
source = "docs/validation-crosscheck.md"
```

## Fast model of a slot and a split

```case
title = "Insertion loss of a trace across a gap in its plane"
kind = "Independent code"
reference = "openEMS. A 1 × 8 mm slot, and a 1 mm split across the whole plane."
rows = [["Slot, 1 GHz", "0.05 dB", "0.03 dB", "−0.02 dB"], ["Slot, 5 GHz", "1.50 dB", "0.62 dB", "−0.88 dB"], ["Slot, 10 GHz", "5.53 dB", "2.08 dB", "−3.45 dB"], ["Split, 1 GHz", "0.70 dB", "0.83 dB", "+0.13 dB"], ["Split, 5 GHz", "2.65 dB", "3.66 dB", "+1.01 dB"], ["Split, 10 GHz", "4.00 dB", "5.82 dB", "+1.82 dB"]]
plain = "The delay added by the slot is 11.86 ps, 3 % below the reference. Slot loss is within 0.1 dB to 2 GHz."
weak = "Above 2 GHz the fast model understates the loss of a slot because it omits radiation between the planes. It overstates the loss of a split. A longer 0.5 × 12 mm slot is worse at 5 GHz, with 0.62 dB from FYSA against 2.62 dB. A differential pair crossing a gap is flagged but not modelled."
mesh = "**Model plane gaps** on, the default."
source = "docs/validation.md"
```

## Solve in 3D

```case
title = "RMS complex error to 20 GHz, reflection / transmission"
kind = "Independent code"
reference = "The same fine-mesh openEMS runs, with a separately written geometry and mesh."
columns = ["Structure", "Fast model", "Solve in 3D, Normal", "Solve in 3D, Fine"]
rows = [["Via, two return vias", "0.188 / 0.069", "0.033 / 0.017", "0.022 / 0.022"], ["Via, no return via", "0.304 / 0.136", "0.029 / 0.011", "0.018 / 0.015"], ["Via with a stub", "0.242 / 0.133", "0.033 / 0.037", "0.015 / 0.018"], ["1 × 8 mm slot", "0.242 / 0.337", "0.020 / 0.026", "0.022 / 0.027"]]
plain = "The 3D solve reduces the error by a factor of 3 to 13. Each Normal solve took 6 to 7 s on a 20-thread Windows PC. A via on a dense 14-layer board takes longer."
weak = "On the via with two return vias, the Normal solve reads the magnitude of the reflection 2 to 6 dB low between 2 and 20 GHz. The complex error is small because the reflection itself is small. Both sides use openEMS. This verifies the way FYSA extracts, meshes and connects the structure. It does not verify openEMS, and no via result has been compared with a measurement."
mesh = "openEMS 0.37.0, lossless."
source = "docs/solver-3d.md"
```

## Limits of the comparison

One via geometry and one stackup were used. Differential vias, back-drilled vias and connector footprints have no independent reference. The 3D solve straightens the traces beside the via and leaves out neighbouring signals.
