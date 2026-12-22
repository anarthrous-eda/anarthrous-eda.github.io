A 3 W part in a 2 m/s breeze reached **58.8 °C** in a wind tunnel. FYTA predicted **60.4 °C** with correlations and **52.4 °C** with solved air. Which would you trust on a board with fifteen parts? The answer changes when one part warms the air reaching the next.

## Start with the reading you need

| Reading | Check | Result |
| --- | --- | --- |
| [Heat flow through copper and laminate](conduction/) | Fin equation and two plies in series | Fin heat within 0.002 % at 0.1 mm² |
| [Temperature under a small source](spreading/) | Exact disc solutions and a second solver | Thin plate mean 0.078 % low |
| [Heat carried by air](air/) | Channel benchmark and a heated cube | Laminar cube average 3 % low, top face 20 % high |
| [Junction-to-ambient resistance](packages/) | Vendor figures on a standard board | WQFN-16 reads 30.5 % high |
| [Copper inserts and heatsinks](cooling/) | Bonded coin with 10 W | 0.036 % low |
| [One junction in a wind tunnel](single-part/) | Test die at four air speeds | Solved air 3.9 to 6.5 K low |
| [Fifteen junctions in still air](populated/) | All parts powered | Mean absolute error 4.5 K on the fine grid |
| [Mean board rise in a stack](module/) | Nine sensors per board | From 4 % high to 17 % low |

## How to read the numbers

**Verification** asks whether the calculation gives the right answer for a specified model. **Validation** asks how well that model represents hardware. A vendor's thermal resistance is a useful comparison, though the vendor may also have calculated it.

The signed error is FYTA minus the reference. For temperature, divide by the measured **rise above ambient** to get the percentage. A difference of 1 K equals a difference of 1 °C. Small errors in a table may round to zero.

[Check the heat balance](self-check/), [repeat a check](check-it-yourself/) or [see where the evidence runs out](known-limits/). These figures use [FYTA source dated {{version.date}}](https://github.com/anarthrous-eda/FYTA/tree/{{version.commit}}).
