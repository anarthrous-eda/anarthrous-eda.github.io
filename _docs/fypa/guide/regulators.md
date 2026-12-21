A regulator can both supply a load and draw current from a different rail. Include the input side when the question involves connector loss, regulator headroom or another load sharing the incoming supply.

## Choose the boundary

For a check confined to the 3.3 V copper downstream of a regulator, a **SOURCE** at the output pads can represent a regulated 3.3 V. For a check that starts at a 5 V connector, assign **SOURCE** to the connector and **REGULATOR** to the converter. Add the downstream **SINK** separately.

Select **Sources & Sinks > Sources & regulators**, or press **E** on **Board** and select the regulator footprint. Set its output voltage and type. Identify the input, output and return nets. Restrict the pin lists if the same package has several independent channels.

Use the KiCad example to measure a real **5 V** feed before working through the following calculation. U2 is a test load. The converter calculations below describe a proposed circuit beyond those pads. Leave the downloaded board unchanged.

## Check a linear regulator

Suppose a 3.3 V linear regulator must supply **1 A**. Ignoring quiescent current, it draws **1 A** at the input. The Sandbox run gives about **4.982 V** across U2. Use that local voltage when checking headroom.

![Select LDO for the linear model. The dropout and input voltage limits refer to the regulator input.](linear.png "28 41 70 16,28 58 70 40")

For an assumed **0.30 V** dropout at the operating current, the input must stay above **3.60 V**. The nominal headroom beyond dropout is about **1.38 V**. If the part also requires **4.50 V** minimum input, that tighter requirement leaves only **0.48 V**.

Enter the appropriate **Dropout**, **IN min** and **IN max** values for the actual part. Read the regulator input rows on **Nodes** after solving. A regulated output value alone does not establish that the part has sufficient input voltage.

## Estimate switcher current

For a converter delivering **3.3 V at 1 A** with **90%** efficiency, the output power is **3.3 W**. The initial input current at 5 V is **3.3 ÷ (5 × 0.90) ≈ 0.733 A**.

![Choose SMPS and enter efficiency as a percentage in the editor.](buck.png "39 47 59 37")

Use the efficiency at the relevant load. With the measured **17.74 mΩ** loop, 0.733 A suggests about **13.0 mV** of upstream loss. Try that current on U2 as a check of the feed alone.

For a real switcher, select **SMPS**. FYPA can derive the initial input-to-output current ratio from the nominal input, output and efficiency. **Adaptive SMPS gain** lets the solve account for a changing input voltage. Recheck the upstream rail after enabling it.

## Review both sides together

Trace the input source, any series link, the converter and each output load in **Topology**. Ensure the upstream supply is identifiable on the selected input net. Avoid entering the converter's calculated input draw as an extra sink when the regulator already draws it.

For a multi-output device, check each output and its corresponding loads separately. Verify the sum of input power against total delivered power plus expected conversion loss. If the result seems too efficient, check for a duplicate output source or a missing channel.
