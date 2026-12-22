A power-integrity tool is only useful if its numbers are right. These pages compare FYPA with formulas, published values and other field solvers. They give the error each time, including where it is large.

> **No bench measurement of our own has been made yet.** Everything here shows how well FYPA solves the copper it is given. It does not show how closely your finished board will match the drawing.

## Where FYPA is close

These are FYPA's normal settings, the ones you get if you change nothing: the default mesh for DC and Balanced accuracy for AC.

| Result | Compared with | Worst error |
| --- | --- | --- |
| [Voltage drop](voltage-drop/) in traces, bends, planes and vias | Formulas | **0.49 %** |
| [Current density](current-density/) along a trace | Formulas | **1.85 %** |
| [Via current](via-current/) in four arrangements | Formulas | **0.14 %** |
| [Busiest via](vias-in-3d/) of an array, 1 oz copper | Elmer, full 3D | **0.39 % low** |
| [Copper outlines](geometry/), Top and Bottom | Altium's own Gerbers | **1.8 µm** at an edge |
| [Plane impedance](ac/), 1 MHz to 2 GHz | Formula | **3.5 %** |
| [Plane spreading inductance](ac/) | FastHenry | **3.8 % low** |

## Where to take care

| Result | Compared with | Worst error |
| --- | --- | --- |
| Voltage across a [neck or a thermal relief](voltage-drop/) | FEMM | **1.40 % low** |
| Voltage between [two pads 1 mm apart](voltage-drop/) | Formula | **2.30 % low** |
| Voltage beside [the edge of a contact](voltage-drop/) (the Motz test) | Published series | **4.01 % low** |
| [Current density](current-density/) beside a small pad or hole | Formulas | **5.08 % low** |
| [Current density](current-density/) at a sharp inside corner | No true value exists | Depends on the mesh |
| [Busiest via](vias-in-3d/) of an array, 2 oz copper | Elmer, full 3D | **1.2 to 3.5 % low** |
| [One via's resistance](vias-in-3d/), 2 to 4 oz or a microvia | FEMM, 3D | **1.9 to 7.2 % high** |
| [Plane crossed by current](vias-in-3d/) passing a field of vias | Elmer, full 3D | **6.16 % low** |
| [Copper inside a component pad](vias-in-3d/) | Elmer, full 3D | **Left out**: half to one square |
| [Capacitor mounting inductance](ac/) | FastHenry | **{{capacitor.worst_low}} low to {{capacitor.worst_high}} high**; {{capacitor.board_low}} low on a board |

A drop that reads low is the unsafe direction: the real board loses more voltage than FYPA shows. The [known limits](known-limits/) say which way each error goes.

## What each kind of evidence proves

| Evidence | What it shows | What it cannot show |
| --- | --- | --- |
| **Formula** | FYPA does the mathematics correctly | That the mathematics suits your board. Many of these formulas treat copper as a flat sheet, as FYPA does, so both could be wrong together |
| **Published value** | The same, against numbers other people worked out | The same limit |
| **Independent code** | Another program gets the same answer. In full 3D, that a flat sheet is a fair model of real copper | That the inputs, such as copper thickness, are right |
| **Measurement** | That the whole model matches real hardware | Nothing beyond the board that was measured |

FEMM, Elmer, FastHenry and scikit-rf are independent programs. FYPA was compared with them. Their authors have not reviewed or endorsed FYPA.

## How to read an error

An error of **-1 %** means FYPA reads 1 % below the reference. Two terms appear on every page:

- **Default mesh**: triangles up to 0.6 mm, smaller on narrow copper. This is Standard quality.
- **Pass mark**: the largest error a case may have. FYPA's test suite runs the cases again on every change, so one that breaks is noticed.

A **square** is a piece of copper as long as it is wide. Every square of one layer has the same resistance, whatever its size.

The small drawings show the shape of each case. Thin parts are drawn thicker so that you can see them.

## Which version this covers

> These figures belong to FYPA's source code of **{{version.date}}** (revision `{{version.commit}}`). The download, **{{version.release}}**, is older. It does not have the current via and capacitor models, the self-check or the `validate` command. The [known limits](known-limits/#what-changed-after-v2-8-0) list the errors that have been fixed since.
