## Run is grey

FYTA keeps the last solution and disables **Run** while the inputs are unchanged. Look at the results caption. If the setup has changed, **out of date** means that the visible result still belongs to the previous run. Press **F5** to update it. To force a fresh calculation with unchanged inputs, hold **Ctrl** and click **Run**.

## Parts are missing or show no power

Clear the filters on **Parts**, including **Parts with power only** and **ICs only**. For a Gerber design, import the placement file using **File > Import > Pick-and-Place**. Check the units and the side of the board. A footprint gives a location but rarely tells you how much heat the part dissipates.

## The result looks too hot

1. Check the total watts on **Parts**. An entry of `500` means 500 watts. For half a watt type `500mW`.
2. Check that a regulator's output power hasn't been counted as a loss.
3. On **Conditions**, check the ambient temperature, orientation and air speed. Review any heatsink and contact assumptions.
4. Look at **Stackup**. Confirm the thicknesses and materials of the copper and insulating layers.

If the board seems plausible but one junction is unusually hot, check the part's package data, its exposed pad and the thermal resistance assigned to that pad.

For a part with a heatsink, [check how much heat goes into the heatsink](../../tutorials/heatsink-size/). If a whole row of parts looks wrong, [compare the air models on a populated board](../../tutorials/populated-board/).

## My results differ from a tutorial

Open a clean copy from the ZIP on the tutorial page. Check the FYTA version, air model, solver quality, mesh and board orientation. Make sure you're comparing the same quantity. A flame on a copper layer and a junction reading describe different temperatures.

## A calculation did not settle

Read the final entries in **Messages** and the run log. For solved air, check whether the grid captured the board, inspect **Smallest cell** and review any iteration-limit warning. Verify the run converges before comparing it with another design.
