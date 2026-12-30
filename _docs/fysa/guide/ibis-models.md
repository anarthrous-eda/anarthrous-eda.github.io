In **SI Lab**, you can use an IBIS model for a driver, a receiver or both. In Board mode you [assign the file to a part](../board-signals/index.html#use-an-ibis-model) instead. An IBIS file is supplied by the manufacturer and describes how the pins behave without showing the circuit inside.

## Choose a model

1. Double-click the driver or receiver and set **Model** to **ibis**.
2. Click **…** beside **IBIS file** and browse to the file.
3. Type part of a model, pin or voltage in the search box. For a driver, keep **Only models that can drive** ticked.
4. Select a row, read the details and click **OK**.

![Search for a model on the left. Check its voltage, capacitance and switching data on the right.](ibis-picker.png "0.6 9.8 83.1 8.0,61.5 22.8 37.8 68.0")

Match the model to the voltage, drive strength and slew rate that your design uses. A programmable part can have many models for one pin.

## Use a differential pair

FYSA reads the pairs listed in the file. When you choose a model that belongs to a pair, it ticks **Differential** for you. If the file describes an on-die termination, **On-die termination** set to **auto** uses it.

![The details of this LVDS input list its pair of pins, threshold and on-die termination.](ibis-lvds.png "61.5 22.8 37.8 68.0")

## Include the package

Set **Package** to **ibis** to use the resistance, inductance and capacitance in the file. Choose **touchstone** if the manufacturer supplies an S-parameter file, or **none** to leave the package out. Enter a pin in **Package of pin** when the file gives values for each pin.

With an IBIS receiver, the **die** probe is on the chip and the **in** probe is at the pin. The pass or fail result uses the die.

## Choose corners

Set **Corner** in the toolbar to **Typical**, **Slow-weak**, **Fast-strong** or **All corners**. Use slow-weak to check timing and margin, and fast-strong to check overshoot. Ideal blocks do not change between corners.

## Check the messages

Open **Messages** after the first run. A clamp warning means that **Live** overstates the overshoot. Set **Engine** to **Accurate** and click **Run** (**F5**).

![Live reports how much current the clamps would carry and asks for an Accurate run.](ibis-messages.png "0.6 70 99 27")

## Include supply noise

Drivers that switch together pull current through the same supply and ground path. The voltage at the chip dips, and the edges slow down. A **Supply rail** block adds that path. It works with IBIS drivers and the **Accurate** engine.

1. Open **Blocks** and add a **Supply rail**. FYSA names it **VR1**. It needs no wires.
2. Enter the resistance and inductance of the power and ground paths, and any decoupling. To use a power distribution result from FYPA, choose its file in **PDN Touchstone**.
3. Double-click each driver on that supply and type `VR1` in **Supply rail**.
4. Set **Engine** to **Accurate** and click **Run**.

**Table** gains a row for the rail with its noise. By default, FYSA also runs the link with ideal rails and reports how much later the outputs switch. Enter a **Rail noise limit** to make the rail pass or fail.

FYSA uses the supply current tables in the file (**Composite Current** and **ISSO**) when they are present. Without them, it includes only the current through the output pins, so the noise is under-estimated. **Messages** says when this applies. **Live** always keeps ideal rails.

## Model a shared supply

Use **Multiport PDN** for several locations on one network. Load the Touchstone file, set the nominal voltage and select **Create supply rails**. Check each rail's **Shared PDN** and **PDN port** before assigning the drivers. Include only the local impedance and decoupling that the file leaves out.

Run **Accurate** and open **Results → PDN**. Each row of **Transfer matrix** selects the port where you observe voltage. Each column selects the current source. Use the packaged examples to [trace noise on a quiet rail](../../tutorials/quiet-victim/) and [compare simultaneous and staggered switching](../../tutorials/simultaneous-switching/).

## Run an IBIS-AMI model

Some fast serial parts add a program for their equaliser, called IBIS-AMI. FYSA runs the manufacturer’s library when **IBIS-AMI equaliser** is **auto**. The library runs inside FYSA with your permissions, so only use files from a manufacturer that you trust.

## Know what is left out

FYSA does not use these parts of an IBIS file:

- extra circuits added with Add Submodel, such as dynamic clamps and bus hold
- stepped or delayed output stages (Driver Schedule)
- circuits held in other files (External Model and External Circuit)

A file that relies on one of them can give a different result in another simulator. The manufacturer’s own notes usually say which features a model needs.
