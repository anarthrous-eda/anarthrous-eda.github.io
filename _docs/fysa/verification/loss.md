FYSA adds skin effect, copper roughness and dielectric loss to each line in a simulation. The reference is the full-wave solver in js-2d-fields, which calculates the current inside the conductors. Roughness is set to zero in both programs.

## Conductor resistance

```case
title = "Resistance per metre at 10 GHz"
kind = "Independent code"
reference = "js-2d-fields, full-wave finite elements. Its two solvers differ by up to 6 % on resistance."
rows = [["Microstrip, 0.30 mm on 0.16 mm", "86.82 Ω/m", "87.34 Ω/m", "+0.6 %"], ["Microstrip, 0.15 mm on 0.10 mm", "132.19 Ω/m", "132.20 Ω/m", "0.0 %"], ["Microstrip, 1.50 mm on 0.80 mm", "19.93 Ω/m", "19.46 Ω/m", "−2.4 %"], ["Centred stripline", "131.29 Ω/m", "133.17 Ω/m", "+1.4 %"], ["Offset stripline", "143.67 Ω/m", "145.56 Ω/m", "+1.3 %"], ["Microstrip pair, odd mode", "117.29 Ω/m", "118.50 Ω/m", "+1.0 %"], ["Stripline pair, odd mode", "152.73 Ω/m", "155.21 Ω/m", "+1.6 %"]]
plain = "From 1 to 10 GHz all lines and both modes of the pairs are within 2.4 %. FYSA takes the resistance from its own field solver, including the effect of one trace of a pair on the other's current."
weak = "At 100 MHz the resistance is up to 9 % high, because the skin depth is then comparable with the copper thickness."
mesh = "Smooth copper."
source = "docs/validation-crosscheck.md"
```

## Total attenuation

```case
title = "Attenuation at 10 GHz"
kind = "Independent code"
reference = "js-2d-fields, full-wave finite elements. Df between 0.015 and 0.025."
rows = [["Microstrip, 0.30 mm on 0.16 mm", "36.12 dB/m", "35.99 dB/m", "−0.4 %"], ["Microstrip, 0.15 mm on 0.10 mm", "37.29 dB/m", "37.16 dB/m", "−0.4 %"], ["The same under soldermask", "41.91 dB/m", "41.83 dB/m", "−0.2 %"], ["Microstrip, 1.50 mm on 0.80 mm", "33.45 dB/m", "31.82 dB/m", "−4.9 %"], ["Centred stripline", "48.46 dB/m", "48.63 dB/m", "+0.3 %"], ["Offset stripline, two materials", "46.67 dB/m", "46.88 dB/m", "+0.4 %"]]
plain = "From 1 GHz the total loss is within 2 % on every line except the 1.50 mm microstrip at 10 GHz. The dielectric part alone is within 0.2 % at 1 GHz. FYSA weights each material's loss by its share of the field, so the part of a microstrip's field in air adds none."
weak = "The 1.50 mm microstrip reads 4.9 % low at 10 GHz. The two solvers in js-2d-fields differ from each other by up to 7 % on that line."
mesh = "Smooth copper, Df fitted at 1 GHz in both programs."
source = "docs/validation-crosscheck.md"
```

On the [measured microstrip](../measured/), FYSA's loss is 16 % high at 1 GHz (0.005 dB/cm), 1 % low at 10 GHz and 9 % low at 14 GHz.
