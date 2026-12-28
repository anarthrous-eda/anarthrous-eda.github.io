FYSA adds skin effect, copper roughness and dielectric loss to each line in a simulation. The reference is the full-wave solver in js-2d-fields, which calculates the current inside the conductors. Roughness is set to zero in both programs.

## Conductor resistance

```case
title = "Resistance per metre at 10 GHz"
kind = "Independent code"
reference = "js-2d-fields, full-wave finite elements. Its two solvers differ by up to 6 % on resistance."
rows = [["Microstrip, 0.30 mm on 0.16 mm", "86.82 Ω/m", "88.25 Ω/m", "+1.6 %"], ["Microstrip, 0.15 mm on 0.10 mm", "132.19 Ω/m", "134.21 Ω/m", "+1.5 %"], ["Centred stripline", "131.29 Ω/m", "133.89 Ω/m", "+2.0 %"], ["Offset stripline", "143.67 Ω/m", "153.38 Ω/m", "+6.8 %"]]
plain = "From 1 to 10 GHz, microstrip and centred stripline are within 2.3 %. The offset stripline is 6.7 to 6.8 % high."
weak = "At 100 MHz the resistance is 2 to 9 % high, because the skin depth is then comparable with the copper thickness. For a differential pair FYSA omits the effect of one trace on the other's current. Odd-mode resistance is about 14 % high on a tight microstrip pair and 5 % high on a stripline pair above 1 GHz."
mesh = "Smooth copper."
source = "docs/validation-crosscheck.md"
```

## Total attenuation

```case
title = "Attenuation at 10 GHz"
kind = "Independent code"
reference = "js-2d-fields, full-wave finite elements. Df between 0.015 and 0.025."
rows = [["Microstrip, 0.15 mm on 0.10 mm", "37.29 dB/m", "42.22 dB/m", "+13.2 %"], ["The same under soldermask", "44.75 dB/m", "45.67 dB/m", "+2.1 %"], ["Centred stripline", "48.46 dB/m", "48.69 dB/m", "+0.5 %"], ["Offset stripline, two materials", "46.67 dB/m", "53.09 dB/m", "+13.7 %"]]
plain = "FYSA overestimates loss on these lines, which closes an eye sooner than the reference predicts."
weak = "The simulations apply the dielectric loss to the whole field, including the part in air above a microstrip. FYSA's field solver calculates the correct share within 0.1 %, but the simulations do not yet use it."
mesh = "Smooth copper, Df fitted at 1 GHz in both programs."
source = "docs/validation-crosscheck.md"
```

On the [measured microstrip](../measured/), FYSA overestimates loss by about a quarter at 1 GHz and by 5 % at 10 GHz. At 14 GHz it is 5 % low.
