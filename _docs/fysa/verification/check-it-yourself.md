## Microstrip impedance by formula

Open FYSA's impedance calculator and enter a microstrip 1 mm wide on 1 mm of dielectric with a Dk of 4.3. Set the copper thickness to 50 µm and remove the soldermask. FYSA gives **69.7 Ω**. Wheeler's 1977 formula gives 69.97 Ω.

Online calculators based on the shorter IPC-2141 formula can differ by several ohms. That formula is an approximation, so compare with a field solver or with Wheeler's full expression.

## Reflection in FYSA and ngspice

This is the first circuit on the [waveforms page](../waveforms/). KiCad includes ngspice, and the standalone program is free.

1. In What-if mode, connect a driver, a transmission line and a receiver.
2. Set the driver to 0 to 3.3 V, 15 Ω and 500 ps rise and fall times. Set the line to 50 Ω, 150 mm and an effective Dk of 3.6 with no loss. Set the receiver to 3 pF.
3. Set the stimulus to a step with a 40 ns window and run the **Accurate** engine. The receiver peaks at **5.193 V**.
4. Save the netlist below as `reflection.cir` and run `ngspice reflection.cir`. The maximum of `v(b)` is **5.191 V**.

**Live** treats the window as a repeating pattern and gives 5.197 V. The waveforms page compares it with two repeats in ngspice, which peak at 5.195 V.

```text
FYSA reflection check
* FYSA's 500 ps is a 10-90 % time, so the full linear edge lasts 625 ps
VS s 0 PWL(0 0 10n 0 10.625n 3.3 30n 3.3 30.625n 0)
RS s a 15
T1 a 0 b 0 Z0=50 TD=949.337p
CL b 0 3p
.tran 5p 40n 0 5p
.control
run
meas tran peak max v(b)
.endc
.end
```

## Commands in the FYSA repository

[Clone the repository](https://github.com/anarthrous-eda/FYSA#running-from-source) and run `uv sync`, then run the comparisons from its folder. The reference results are stored in the repository, so the other field solvers are not needed. `validate_solve3d.py` needs openEMS, which FYSA's **Solve in 3D** window can download.

```text
uv run python scripts/validate_solver2d.py
uv run python scripts/crosscheck_2d.py
uv run python scripts/crosscheck_3d.py
uv run python scripts/validate_plane_gap.py
uv run python scripts/validate_via_fields.py
uv run python scripts/validate_steps.py
uv run python scripts/validate_solve3d.py normal
uv run python scripts/validate_stateye.py
uv run python scripts/validate_measured_microstrip.py
uv run pytest
```

Most take a few seconds. On the source code of {{version.date}}, the test suite gave 1,866 passes, no failures and 36 skipped tests. Many of the tests hold FYSA to the figures in this section.

The ngspice comparisons need the ngspice library that KiCad installs. Give its path to the script, changing the folder to match your KiCad version:

```text
uv run python scripts/crosscheck_ngspice.py --lib "C:/Program Files/KiCad/10.0/bin/ngspice.dll"
```

It repeats the comparisons on the [waveforms page](../waveforms/), including the fast edges. Add `--step-divisor 3` to run ngspice with a time step three times smaller.

## Hardware validation procedure

Measure two lengths of the same line so that the connectors can be removed from the result. Fit Dk and Df on the plain line, then predict a different structure on the same board. State the frequency range over which the two agree.
