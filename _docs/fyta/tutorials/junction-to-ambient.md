The data sheet gives **40.5 °C/W** for this HTSSOP-16 PowerPAD on a JEDEC test board. That figure, **θJA**, tells you how many degrees the junction rises above the surrounding air for each watt the part dissipates. Use the example to find out how closely FYTA reproduces it.

## Predict the temperature

The example uses **988 mW** in still air at **25 °C**. Convert milliwatts to watts before multiplying.

- Expected rise = 0.988 W × 40.5 °C/W = **40.0 °C**.
- Expected junction temperature = 25 + 40.0 = **65.0 °C**.

Write down your prediction for half the power too. Which part of that calculation should halve?

## Open the test board

1. Choose **File > Open Example > Validation: JEDEC test board**. For the download, extract the ZIP and open `JEDEC_PowerPAD.kicad_pcb` in **ExampleDesigns > Validation_JEDEC_PowerPAD**. Keep the matching `.fyta` beside it.
2. Save a working copy with **Ctrl+Shift+S**. On **Parts**, check that U1 is **HTSSOP-16 PowerPAD** and **Power** is **0.988 W**. Leave the package values as supplied.
3. On **Conditions**, check for a horizontal board in still air at **25 °C**, radiation on, **Correlations (fast)** and **Standard** mesh quality. Press **F5**.

The two internal planes and the vias beneath the exposed pad help carry heat away. FYTA models that path. Entering 40.5 in a package resistance column would count some of it twice.

## Calculate θJA from the result

On **Temperatures**, read **Tj** and **Power** from the U1 row. The top copper peaks at about **59.3 °C**, several degrees below the junction.

![Read U1’s junction temperature and its power from the same row.](jedec-tab.png "24.8 67 7.2 29,90.2 67 9.6 29")

Subtract the ambient temperature from Tj, then divide by the power.

**(63.5 − 25) ÷ 0.988 ≈ 39.0 °C/W**.

That is about **4% below** the data sheet figure. The example uses a nominal JEDEC layout. The precise land pattern and plane depths can differ from the vendor’s model.

## Try half power

On **Parts**, type `494mW` in U1’s **Power** cell and press **Enter**. Confirm the value is **0.494 W**, run again and repeat the calculation.

![Top copper around the exposed pad at full and half power. The white outline marks U1.](powerpad-full.png "compare|powerpad-half.png|988 mW|494 mW")

| Reading | 988 mW | 494 mW |
| --- | ---: | ---: |
| Prediction using 40.5 °C/W | 65.0 °C | 45.0 °C |
| FYTA junction | 63.5 °C | 44.6 °C |
| Rise above 25 °C | 38.5 °C | 19.6 °C |
| θJA from displayed readings | 39.0 °C/W | 39.7 °C/W |

> The **rise** roughly halves. The room stays at 25 °C. Natural convection and radiation both change as the board warms, so the calculated resistance changes slightly too.

Use θJA to check this test arrangement. For a board with a different stackup or airflow, [set up the actual layout](../../guide/set-up-a-board/) and work out the rise again.
