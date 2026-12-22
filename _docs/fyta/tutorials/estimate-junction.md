A thermocouple can reach the top of a package or a pad at its edge. The junction is hidden. In this exercise you’ll use FYTA’s own temperatures as stand-ins for measurements, then check whether two routes give the same junction estimate.

## Run the QFN in still air

1. If you kept the [first simulation](../first-simulation/), open it and choose **Base design** in the top menu bar. Otherwise choose **File > Open Example > QFN 10 W (KiCad)**. From the ZIP, open `KiCad_QFN_10W.kicad_pcb` in **ExampleDesigns > KiCad_QFN_10W**. Save a working copy with **Ctrl+Shift+S**.
2. Check that U1 dissipates **10 W**. Use the [first tutorial’s still-air setup](../first-simulation/) with **25 °C** ambient, components facing up, **Correlations (fast)**, radiation on and **Standard** mesh quality.
3. Press **F5** if needed and open **Temperatures**. Scroll across the U1 row to **ΨJT** and **ΨJB**. Hover over each value to see the temperatures FYTA used.

![The two Ψ columns describe this mounting and cooling arrangement. Hover over ΨJB to find its board reference temperature.](qfn-tab.png "70.5 67 19.8 29,41.2 67 9.8 29")

## Start at the case top

**ΨJT** tells you the difference between the junction and the top of the case per watt dissipated by the part. Use the part’s full power, even though some heat leaves through the board.

- Read **T case = 171.2 °C** and **ΨJT = 0.221 °C/W**.
- Multiply 0.221 by 10 W to get a rise of about **2.2 °C**.
- Add it to the case reading. The junction estimate is **173.4 °C**.

That agrees with the displayed Tj. This checks the calculation. A real case reading also depends on sensor placement and on how well the package model represents the case top.

## Find the board reference

Hover over **ΨJB**. For this square QFN, FYTA samples the lead pads nearest the middle of the four sides. The tooltip gives a board reference of **102.5 °C**. Use that with **ΨJB = 7.09 °C/W**.

**102.5 + 7.09 × 10 = 173.4 °C**.

Now try the **T board** column instead. Its **163.8 °C** is the temperature beneath the part. Using it with ΨJB gives **234.7 °C**, an error of **61.3 °C**. The heat map shows why the two board readings differ so much.

![The circles mark the four pad locations used for ΨJB. The bright centre is beneath the exposed pad.](psi-still.png)

## Repeat in moving air

1. In **Scenarios**, choose **Moving air** if you saved it earlier. Otherwise, choose **New scenario…** and name it **Moving air**. Follow the [convection settings](../first-simulation/index.html#create-a-moving-air-scenario). Keep U1 at **10 W** and use **2 m/s** on both faces.
2. Run the scenario if needed. Click **Compare on Board**, choose **F.Cu** and drag the **Swipe** handle across U1. Compare the copper at the centre and near the edge pads. The pointer samples one spot. FYTA uses several pads for ΨJB.
3. Open **Temperatures**. With **Moving air** still active, hover over **ΨJB** for the new board reference. Read **T case** and **ΨJT** too. Estimate the junction both ways, then check **Tj**. Use the top menu bar to switch back to **Base design** for the still-air values.

| U1 reading | Still air | 2 m/s |
| --- | ---: | ---: |
| Case top | 171.2 °C | 154.9 °C |
| ΨJT | 0.221 °C/W | 0.197 °C/W |
| Board reference in the tooltip | 102.5 °C | 85.9 °C |
| ΨJB | 7.09 °C/W | 7.10 °C/W |
| Junction | 173.4 °C | 156.8 °C |

The rounded inputs may put your answer a tenth of a degree away from Tj. Both estimates come from the same model. To check hardware, record the sensor position, power and cooling conditions alongside the reading. Recalculate the parameters when you change the mounting or airflow.
