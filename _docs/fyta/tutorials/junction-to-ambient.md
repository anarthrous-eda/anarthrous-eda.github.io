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

That is about **4% below** the data sheet figure for this HTSSOP-16. For the same device in a WQFN-16 package, FYTA predicts a rise **30.5% above** the data sheet figure on a four-via board. The [package comparison](../../verification/packages/) shows how the copper land and via pattern affect the result.

## Try half power

1. Keep **0.988 W** as the base design. In **Scenarios**, choose **New scenario…** and name it **Half power**.
2. Open **Parts**, check **Editing** shows **Half power**, type `494mW` in U1’s **Power** cell and press **Enter**. Confirm **0.494 W** and press **F5**.
3. In **Scenarios**, set **Compare part** to **U1**. Subtract **25 °C** from each **Tj** and divide each rise by its own power. What happens to θJA?

![The two junction readings give a drop of about 19 K. The change is calculated before rounding.](jedec-compare.png "68 37 14.5 39.5")

Select **Half power** and click **Compare on Board**. On **F.Cu**, drag the **Swipe** handle across the exposed pad. The shared scale shows how the warm area shrinks. Point at the pad and compare that reading with **Scenario Tj** below it. Only the junction reading belongs in the θJA calculation.

![The same pad at full power on the left and half power on the right. The Parts bar gives the two junction temperatures.](jedec-half-swipe.png)

| Reading | 988 mW | 494 mW |
| --- | ---: | ---: |
| Prediction using 40.5 °C/W | 65.0 °C | 45.0 °C |
| FYTA junction | 63.5 °C | 44.6 °C |
| Rise above 25 °C | 38.5 °C | 19.6 °C |
| θJA from displayed readings | 39.0 °C/W | 39.7 °C/W |

> The **rise** roughly halves. The room stays at 25 °C. Natural convection and radiation both change as the board warms, so the calculated resistance changes slightly too.

Use θJA to check this test arrangement. For a board with a different stackup or airflow, [set up the actual layout](../../guide/set-up-a-board/) and work out the rise again.
