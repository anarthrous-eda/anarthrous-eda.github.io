Every other feature that changes a DC result has one small check. Each board goes through the same steps as a real design where the feature allows it.

These are lighter evidence than the rest of this section. They show that a feature does what it says. They do not show that a real regulator, diode or fan behaves as you described it.

## Regulators and diodes

| Check | By hand | FYPA |
| --- | --- | --- |
| Buck, 12 V to 5 V at 85 %, input current | 5 × 1.505 / (12 × 0.85) = 0.7377 A | 0.7377 A |
| LDO input current, 5 mA used by the part | 0.5 + 0.005 = 0.5050 A | 0.5050 A |
| Inverter, 5 V to -15 V, input current | 15 × 0.2 / (5 × 0.85) = 0.7059 A | 0.7059 A |
| Two-phase buck at 10 A, each inductor | 10 / 2 = 5 A | 5.0000 A |
| 0.1 Ω series part at 2 A | 0.1 × 2 = 0.2000 V | 0.2000 V |
| Diode, 0.45 V and 0.05 Ω at 2 A | 0.45 + 0.05 × 2 = 0.5500 V | 0.5500 V |

All of these agree to better than one part in a million. You can redo each one with a calculator.

## Remote sense

| Check | By hand | FYPA |
| --- | --- | --- |
| Voltage at the sensed load | 5 V | 5.0000 V |
| Extra voltage at the source to make up the drop | 34.574 mV | 34.576 mV |

## Self-heating

```case
title = "A strip warmed by its own current"
kind = "Formula"
reference = "Heat made equals heat lost. A 2 A strip with cooling of 20 W/(m² K)."
rows = [["Temperature rise", "26.51 K", "26.62 K", "+0.43 %"], ["Resistance when hot", "26.246 mΩ", "26.246 mΩ", "0.00 %"]]
plain = "Hot copper resists more, which makes more heat. FYPA finds where the two settle. The cooling figure is yours to choose, and matters more than this error."
mesh = "Default mesh. This tests local cooling, not heat spreading through the board."
source = "docs/validation.md#the-rest-of-fypa-one-check-each"
```

## What-If and worst case

| Check | By hand | FYPA |
| --- | --- | --- |
| Top copper from 1 oz to 2 oz, drop in a strip | × 0.5 | × 0.5000 |
| Board at 85 °C instead of 20 °C, drop in a strip | 1 + 0.00393 × 65 = × 1.2554 | × 1.2554 |
| Via plating from 25 to 35 µm, barrel resistance | × 0.7576 | × 0.7576 |
| Lowest voltage with a 5 V ± 5 % supply | 4.5812 V, lowest of four full solves | 4.5812 V |

The [source table](https://github.com/anarthrous-eda/FYPA/blob/{{version.commit}}/docs/validation.md#the-rest-of-fypa-one-check-each) lists every row. It does not cover gate drivers, motor inverters, buck-boost stages, multi-channel regulators or heat spreading through the board.
