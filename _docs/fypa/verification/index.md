**Verification** assesses how closely FYPA reproduces known solutions for stated geometry and boundary conditions. The references are formulas, published values and other field solvers. **Validation** against measurements on physical boards has not been carried out.

> The results show how accurately FYPA solves the copper it is given. They do not show how closely a finished board matches its drawing.

## Results within 5 %

Default settings: the default mesh for DC and Balanced accuracy for AC.

| Result | Compared with | Worst error |
| --- | --- | --- |
| [Voltage drop](voltage-drop/) in traces, bends, planes and vias | Formulas | **0.49 %** |
| [Current density](current-density/) along a trace | Formulas | **1.85 %** |
| [Via current](via-current/) in four arrangements | Formulas | **0.14 %** |
| [Busiest via](vias-in-3d/) of an array, 1 oz copper | Elmer, full 3D | **0.39 % low** |
| [Copper outlines](geometry/), Top and Bottom | Altium's own Gerbers | **1.8 µm** at an edge |
| [Plane impedance](ac/), 1 MHz to 2 GHz | Formula | **3.5 %** |
| [Plane spreading inductance](ac/) | FastHenry | **3.8 % low** |

## Results with larger or unconservative errors

| Result | Compared with | Worst error |
| --- | --- | --- |
| Voltage across a [neck or a thermal relief](voltage-drop/) | FEMM | **1.40 % low** |
| Voltage between [two pads 1 mm apart](voltage-drop/) | Formula | **2.30 % low** |
| Voltage beside [the edge of a contact](voltage-drop/) (the Motz test) | Published series | **4.01 % low** |
| [Current density](current-density/) beside a small pad or hole | Formulas | **5.08 % low** |
| [Current density](current-density/) at a sharp inside corner | No finite value exists | Depends on the mesh |
| [Busiest via](vias-in-3d/) of an array, 2 oz copper | Elmer, full 3D | **1.2 to 3.5 % low** |
| [One via's resistance](vias-in-3d/), 2 to 4 oz or a microvia | FEMM, 3D | **1.9 to 7.2 % high** |
| [Plane crossed by current](vias-in-3d/) passing a field of vias | Elmer, full 3D | **6.16 % low** |
| [Copper inside a component pad](vias-in-3d/) | Elmer, full 3D | **Left out**: half to one square |
| [Capacitor mounting inductance](ac/) | FastHenry | **{{capacitor.worst_low}} low to {{capacitor.worst_high}} high**; {{capacitor.board_low}} low on a board |

A voltage drop that reads low is unconservative: the board loses more voltage than FYPA predicts. The [known limits](known-limits/) state the direction of each error.

## Types of evidence

| Evidence | Establishes | Does not establish |
| --- | --- | --- |
| **Formula** | The equations are solved correctly | That the equations represent the board. Many of these formulas treat copper as a flat sheet, as FYPA does, so both can share an error |
| **Published value** | The same, against values derived by others | The same limitation |
| **Independent code** | Agreement with a separate program. In full 3D, that a flat sheet represents real copper adequately | That the inputs, such as copper thickness, are right |
| **Measurement** | Agreement of the whole model with hardware | Agreement for any other board |

FEMM, Elmer, FastHenry and scikit-rf are independent programs. FYPA was compared with them. Their authors have not reviewed or endorsed FYPA.

## Error definitions

Signed error is the FYPA result minus the reference value, as a percentage of the reference. An error of **-1 %** means FYPA reads 1 % below the reference.

- **Default mesh**: triangles up to 0.6 mm, smaller on narrow copper. This is **Standard** quality.
- **Pass mark**: the largest error permitted for a case. FYPA's test suite repeats the cases after every change.

- **Square**: a piece of copper as long as it is wide. Every square of one layer has the same resistance, whatever its size.

The drawings show the shape of each case. Thin parts are drawn thicker for clarity.

## Applicable version

> These figures apply to FYPA's source code of **{{version.date}}** (revision `{{version.commit}}`). The download, **{{version.release}}**, is older. It does not have the current via and capacitor models, the self-check or the `validate` command. The [known limits](known-limits/index.html#errors-corrected-after-v2-8-0) list the errors corrected since.
