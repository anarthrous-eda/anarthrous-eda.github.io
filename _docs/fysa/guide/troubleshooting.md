This page covers **What-if mode**. Open **Messages** first. It lists missing connections, model warnings and the notes from each run.

## The Eye tab is empty

Check the stimulus. A **step** has no eye. Choose **prbs**, **clock** or **pattern**. Check that a receiver is connected and selected in **Receiver**.

## The results did not change

With **Accurate**, press **F5** after each edit. With **Live**, check that **Live re-runs after each edit** is ticked on **Settings**. Read the status beside **Sweeps…** in the toolbar.

![The stimulus button and the run status are on either side of Sweeps.](lvds-window.png "38 4.6 25 2.8")

## The flight time is too short

**Flight** can be wrong for a data pattern when the line delay is longer than about one bit. An LVDS link of 300 mm at 1.6 Gb/s reads **735 ps** with a PRBS and **1976 ps** with a step. Use the **step** stimulus and confirm the reading with the **A/B** cursors.

## A clean step has almost no margin

This is expected. The **step** margin starts as the edge crosses the threshold, so it is close to zero for a signal without ringback. Choose **prbs** and read the margin again.

## The overshoot seems too large

An ideal receiver has no clamp diodes. A **Live** run with IBIS models does not limit the voltage at the clamps either, and **Messages** says when this matters. Use an IBIS receiver with the **Accurate** engine.

## The IBIS model is missing from the list

Clear the search box. For a driver, untick **Only models that can drive** to see input models. Check that the file has not moved from the folder saved in the link.

## The differential level is lower than expected

**Open-circuit swing** has no load. The termination and the driver’s resistance divide it. See [Describe a differential driver](../drivers/index.html#describe-a-differential-driver) to convert a data sheet value.

## The link fails with every setting

Check **Vinh** and **Vinl** on the receiver. The defaults of 2.0 V and 0.8 V do not suit a 1.8 V signal. Then check that only one driver on the net has **Driving** ticked.
