## Find the hot part

Open **Temperatures** after a run. Look for parts marked **Fail**, then check the parts using at least **85%** of their budget. The row with the highest budget use can be different from the part with the highest temperature because each part can have its own limit.

| Reading | What it tells you |
| --- | --- |
| Flame on the 2D board | Hottest point on the displayed layer |
| T board | Board temperature under the part |
| T case | Estimated case temperature |
| Tj | Estimated junction temperature inside the part |
| Tj max | Junction limit supplied for that part |

To compare with a thermocouple, [estimate Tj from the case top or a lead pad](../../tutorials/estimate-junction/). Hover over **ΨJB** for the pad or board position used in the calculation.

## Work out the margin

Subtract **Tj** from **Tj max**. A negative result tells you how far the part is over its limit. On the [QFN example](../../tutorials/first-simulation/) the junction reaches 156.8 °C with air moving at 2 m/s. With a 125 °C limit the margin is **−31.8 °C**.

![After the airflow change, the U1 row still shows a failure.](temperatures-forced.png "10 76 26 16")

## Understand budget used

FYTA compares the junction's rise above ambient with the rise the part can tolerate. At 25 °C ambient the QFN can rise by 100 °C before reaching 125 °C. Its predicted rise is 131.8 °C, so **Budget used** rounds to **132%**.

A part above 100% exceeds its limit. A reading of 85–100% is a warning. Check the assumed power, ambient temperature, cooler and package data before making a design decision.

## Check the model

On **Temperatures**, look at **Where the heat goes**. Compare the total heat leaving the assembly with the losses you entered. Review any remaining assumptions on **Checklist**. Agreement on total power alone cannot establish that a junction prediction is accurate.

Use the [wind tunnel exercise](../../tutorials/wind-tunnel/) to see how a model compares with measurements. Confirm important design decisions with measurements on your own hardware.
