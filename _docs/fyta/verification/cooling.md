## Copper insert contact resistance

The bonded insert conducts 10 W through a 10 mm square copper section. The press-fit cases assess the temperature drop across the side-wall interface at two values of contact resistance.

```case
title = "Temperature drop across the heat path"
kind = "Formula"
reference = "Conduction through a bonded insert and two side-wall contact resistances in K·cm²/W."
columns = ["Contact","Exact (K)","FYTA (K)","Error"]
rows = [["Bonded","0.397668","0.397525","-0.036 %"],
  ["Press-fit 0.5","0.796178","0.809064","+1.6 %"],
  ["Press-fit 5","7.96178","8.04711","+1.1 %"]]
plain = "Increasing the contact resistance by a factor of ten increases the predicted temperature drop from 0.809 K to 8.047 K."
mesh = "30 mm square board, insulated faces and edges. The bonded case uses a conforming mesh."
source = "docs/validation.md"
```

## Heat spreading in a heatsink base

```case
title = "Spreading resistance"
kind = "Published value"
reference = "Lee's 1998 worked example uses a 25 mm source on a 100 mm plate, 1.3 mm thick."
columns = ["Reading","Published","FYTA"]
rows = [["Source centre","0.66 K/W","0.668 K/W"]]
plain = "The published comparison uses the temperature at the source centre. FYTA uses the lower, area-averaged source temperature in the heatsink model."
mesh = "Plate conductivity 200 W/(m·K)."
source = "docs/validation.md"
weak = "The benchmark covers conduction in the base. It excludes contact resistance and airflow between fins."
```

## Fan operating point

The fan pressure decreases linearly from 100 Pa at zero flow to 0 Pa at 50 m³/h. System pressure loss varies with the square of the volumetric flow rate and reaches 25 Pa at 25 m³/h.

The operating point is the intersection of the fan and system curves. With Q in m³/h, the equation **100 × (1 − Q/50) = 25 × (Q/25)²** gives **Q = 30.90 m³/h**. [FYTA’s fan test](https://github.com/anarthrous-eda/FYTA/blob/{{version.commit}}/tests/test_cooling_extras.py) checks this result. The free-air rating of 50 m³/h applies only at zero pressure loss.
