The statistical eye gives the eye opening for random data at a bit error ratio (BER). It is calculated from the channel's response to one bit, without simulating every bit.

## Gaussian noise

```case
title = "Eye height with 30 mV of noise"
kind = "Formula"
reference = "Gaussian error function. A 1 V signal with no intersymbol interference."
rows = [["BER 1e-6", "723.32 mV", "723.28 mV", "−0.03 mV"], ["BER 1e-12", "583.77 mV", "583.72 mV", "−0.05 mV"], ["BER 1e-15", "528.70 mV", "528.65 mV", "−0.06 mV"]]
plain = "The eye closes as the BER falls, at the rate the formula predicts."
mesh = "Noise stated as rms."
source = "docs/validation.md"
```

## Counted bit errors

```case
title = "Errors in 1.2 million PRBS23 bits"
kind = "Independent code"
reference = "A bit-by-bit count on an RC channel with a time constant of 0.8 of a bit and 50 mV of noise. The count is a separate calculation written for this test. It is not an outside program."
columns = ["Sampling point", "Errors expected", "Errors counted", "Difference"]
rows = [["0.250 bit early", "2337", "2374", "+0.8 σ"], ["0.125 bit early", "69", "70", "+0.2 σ"], ["0.125 bit late", "1387", "1380", "−0.2 σ"], ["0.1875 bit late", "12023", "12277", "+2.3 σ"], ["Centre, threshold −120 mV", "2933", "2827", "−2.0 σ"], ["Centre, threshold +140 mV", "7267", "7329", "+0.7 σ"]]
plain = "σ is the standard deviation expected from counting. The seven points tested lie within 2.3 σ."
weak = "This tests BER down to about 6e-5. Lower values rest on the formula above and the worst-case limit below."
mesh = "The seventh point is +0.3 σ."
source = "docs/validation.md"
```

## Worst-case limit

At a very low BER the statistical eye must approach the worst-case eye from peak distortion. On a pulse with twelve random reflections the two heights are 647.79 and 647.80 mV at a BER of 1e-15. On an RC channel they are 620.78 and 622.25 mV.

## Limits of the comparison

- No eye has been compared with an oscilloscope or a bit error ratio tester.
- The method applies to two-level (NRZ) signals.
- An eye inherits the errors of its channel. See [loss](../loss/), [vias](../vias-and-planes/) and [microstrip phase](../measured/).
