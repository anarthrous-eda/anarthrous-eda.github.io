FYSA takes each **Dk** (relative permittivity) and **Df** (loss tangent) as the value at **1 GHz**. It calculates the values at other frequencies from that pair, so you enter one Dk and one Df for each material.

This applies to the **Stackup** and **Scenarios** tabs in Board mode, and to a line defined by **stackup** in What-if mode.

A What-if line defined by **simple** has no Df. Enter its loss, and the frequency of that loss in **Loss quoted at**.

![Point at the icon beside Dk or Df on Stackup to see the frequency.](board-stackup.png "33.7 22.3 8.5 2.8")

## Change with frequency

FYSA uses the Djordjevic-Sarkar model, a standard wideband model for laminates such as FR-4. In this model the loss and the fall of Dk are linked. A material with a higher Df also has a Dk that falls faster.

| Entered at 1 GHz | 100 MHz | 1 GHz | 5 GHz | 10 GHz | 20 GHz |
| --- | --- | --- | --- | --- | --- |
| Dk 4.20 | 4.32 | 4.20 | 4.11 | 4.08 | 4.04 |
| Df 0.020 | 0.0194 | 0.0200 | 0.0204 | 0.0205 | 0.0205 |
| Dk 3.50 | 3.52 | 3.50 | 3.49 | 3.48 | 3.47 |
| Df 0.004 | 0.0040 | 0.0040 | 0.0040 | 0.0040 | 0.0040 |

Df stays almost constant, so the dielectric loss in dB rises roughly in proportion to frequency. A stripline in the first material loses 0.037 dB/cm in the dielectric at 1 GHz and 0.38 dB/cm at 10 GHz. Conductor loss is separate and rises more slowly.

## Convert a value quoted at another frequency

Laminate datasheets often quote Dk and Df at 2, 5 or 10 GHz. Enter the Df as it is, because it changes by about 2 % between 1 and 10 GHz. Raise the Dk with this formula, where *f* is the quoted frequency in GHz:

Dk at 1 GHz = quoted Dk × (1 + 1.47 × Df × log₁₀ *f*)

| Datasheet | Enter as Dk | Enter as Df |
| --- | --- | --- |
| Dk 4.00, Df 0.020 at 10 GHz | 4.12 | 0.020 |
| Dk 4.00, Df 0.020 at 5 GHz | 4.08 | 0.020 |
| Dk 3.50, Df 0.004 at 10 GHz | 3.52 | 0.004 |

Impedance varies as one over the square root of Dk. Entering the 10 GHz value of the first material without the conversion makes the impedance about 1.5 % high.

If the datasheet gives values at several frequencies, use those at or nearest 1 GHz. FYSA does not fit a table of values. Where the datasheet shows a Df that rises strongly with frequency, FYSA reads the loss low at the high end.

## Where the entered values are used directly

- **Impedance and delay in tables.** The **Impedance** tab, the **50 Ω width** and the **Delay** on **Stackup** use the Dk as entered, without a change with frequency.
- **Solve in 3D.** The 3D solver uses the entered Dk at every frequency. It takes the entered Df as the value at **5 GHz**, and its loss tangent falls as frequency rises.
- **Simulations without losses.** With **Model losses** off in **Simulation > Settings**, there is no dielectric loss and the Dk of the material is constant.

A single trace on an outer layer also has **Microstrip dispersion**. This raises its *effective* Dk with frequency as more of the field moves into the board. It is a property of the trace and is added to the change of the material.

For comparisons with other solvers, see [Conductor and dielectric loss](../../verification/loss/).
