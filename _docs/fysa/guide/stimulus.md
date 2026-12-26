In **What-if mode**, the stimulus is the data that the drivers send. It applies to the whole link and is saved in the `.whatif` file. Board mode has [fewer pattern choices](../board-run/).

## Open the stimulus settings

Click the button to the left of **Sweeps…** in the toolbar. Its text shows the current stimulus, such as **PRBS7 800 Mb/s**. The settings are on the **Settings** tab under **Stimulus**.

![A PRBS uses the bit rate, order and number of bits. Fields that do not apply are grey.](stimulus-prbs.png "13.9 10.9 85.1 49.6")

## Choose a stimulus

| Stimulus | Sends | Use it to check |
| --- | --- | --- |
| **step** | One rise and one fall, with time to settle | Delay, reflections and overshoot |
| **prbs** | A repeatable pattern that looks random | Eye diagrams and margins |
| **clock** | Alternating ones and zeros at **Clock (MHz)** | A clock signal |
| **pattern** | The ones and zeros that you type | A known worst case or a protocol’s bits |

Start with **step** to understand the link, then use **prbs** to judge it.

## Set up a PRBS

1. Set **Bit rate (Mb/s)**. For a double data rate bus, use twice the clock frequency.
2. Choose **PRBS order**: 7, 9, 11, 15, 23 or 31. A PRBS of order N repeats after 2ᴺ − 1 bits and includes runs of up to N ones.
3. Set **Bits** to the number to simulate, from 8 to 4096.

Use **127** bits for PRBS7, **511** for PRBS9 and **2047** for PRBS11, so that the whole pattern runs once. Orders 15, 23 and 31 are longer than the limit of 4096 bits. FYSA runs the first part of them.

PRBS7 suits links coded to avoid long runs, such as 8b/10b. Choose a higher order for uncoded or scrambled data, because longer runs give the line more time to settle.

## Enter your own bits

Choose **pattern** and type ones and zeros in **Pattern**, for example `0000000100000001`. A single one after a long run of zeros is often the hardest bit to receive. **Live** repeats the pattern without a gap. **Accurate** runs it once.

## Set the step time

Leave **Step window** at **0**. FYSA chooses a window from the line delays and edge times. Enter a longer time if the ringing has not settled before the falling edge.

![Choose step to see a single edge and its reflections.](stimulus-step.png "13.9 10.9 85.1 13.7")
