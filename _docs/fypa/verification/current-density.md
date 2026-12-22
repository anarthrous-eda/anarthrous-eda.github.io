Current density has larger errors than voltage because each triangle of the mesh holds a single value. The error is greatest where density changes over a distance comparable with one triangle.

## Straight trace

A trace 1 mm wide in 35.56 µm copper carries 1 A. Its cross-section is 1 × 0.03556 = 0.03556 mm². So the density is `1 / 0.03556` = **28.12 A/mm²**. FYPA shows **28.12 A/mm²** in the middle of that strip on the Altium Sandbox.

## Beside a round hole

Potential flow round a cylinder gives the density at every point. At the edge of a small hole it is twice the density far away.

![FYPA's own triangles around a 2 mm hole, shaded by the density FYPA gave each one. Default mesh.](fig:hole-mesh)

![Density beside the hole, moving straight out from its edge. FYPA at the default mesh against the formula.](fig:hole-chart)

```case
title = "Highest density beside the hole"
kind = "Formula"
reference = "Potential flow round a cylinder, with the edges of the 20 mm pour included."
rows = [["Default mesh", "2.0166 times", "1.9934 times", "-1.15 %"], ["0.075 mm mesh", "2.0166 times", "2.0159 times", "-0.04 %"]]
plain = "Values are multiples of the density far away."
mesh = "Heatmap values, at two meshes."
source = "docs/validation.md#current-density"
```

## Curves and stacked layers

```case
title = "Curved trace"
figure = "arc"
alt = "Half of a ring of copper with a contact at each end."
kind = "Formula"
reference = "`J = I / (t × r × ln(ro / ri))`. The inside of the curve carries more current than the outside."
rows = [["Near the inside", "17.1423 A/mm²", "16.9066 A/mm²", "-1.38 %"], ["Mid-width", "14.0726 A/mm²", "13.8121 A/mm²", "-1.85 %"], ["Near the outside", "11.9507 A/mm²", "12.0886 A/mm²", "+1.15 %"]]
plain = "The density is highest on the inside of the curve. The mid-width value is the largest error found along a trace."
mesh = "Default mesh. At 0.075 mm all three are within 0.27 %."
source = "docs/validation.md#current-density"
```

```case
title = "Two layers sharing 1 A"
figure = "layers"
alt = "Side view of a thin and a thick copper layer joined at both ends."
kind = "Formula"
reference = "Copper twice as thick takes twice the current, at the same density."
rows = [["1 oz layer", "0.3333 A", "0.3333 A", "+0.00 %"], ["2 oz layer", "0.6667 A", "0.6667 A", "-0.00 %"]]
plain = "The current divides in proportion to copper thickness."
mesh = "Default mesh."
source = "docs/validation.md#current-density"
```

## Beside a small pad

```case
title = "Current leaving a 1 mm pad"
kind = "Formula"
reference = "`J = I / (2π × r × t)`, for a round pad in the middle of a disc."
rows = [["1 mm from the centre", "4.9319 A/mm²", "4.6815 A/mm²", "-5.08 %"], ["3 mm", "1.5378 A/mm²", "1.4822 A/mm²", "-3.61 %"], ["6 mm", "0.7594 A/mm²", "0.7430 A/mm²", "-2.16 %"]]
plain = "The density halves within one or two triangles, so one value per triangle resolves it poorly."
weak = "This is the largest density error away from sharp corners. With a 0.075 mm mesh these points are within 0.63 %."
mesh = "Default mesh."
source = "docs/validation.md#current-density"
```

## At a sharp inside corner

```case
title = "Inside corner of a 4 mm trace"
figure = "corner"
alt = "A bend with four test points along the diagonal from its inside corner."
kind = "Formula"
reference = "Conformal mapping gives the density along the diagonal. At the corner itself it has no limit."
rows = [["0.4 mm away, default", "12.3829 A/mm²", "9.9167 A/mm²", "-19.92 %"], ["0.4 mm away, 0.075 mm mesh", "11.1868 A/mm²", "10.9325 A/mm²", "-2.27 %"], ["4 mm away, default", "2.1622 A/mm²", "2.2245 A/mm²", "+2.88 %"]]
plain = "The value at a sharp corner depends on the mesh in any solver of this type. Do not compare a single value there with a design limit."
weak = "Density reads about 20 % low close to the corner at the default mesh. No pass mark is set there."
mesh = "Two meshes, as shown. Each reference is taken at the centre of the triangle that was read, so it moves with the mesh."
source = "docs/validation.md#current-density"
```

## Peak density in the design report

The report gives the **average over the hottest 0.05 mm²** of copper on a layer, about the area of a 0.25 mm drilled hole. This average converges as the mesh is refined. The value in the hottest triangle does not.

The average reads low at small hot spots:

| Hot spot | Report's peak against the true peak |
| --- | --- |
| Beside a 2 mm hole, default mesh | 4.2 % low |
| Beside a 0.5 mm hole | 18 % low |
| Inside corner of a 4 mm trace, default mesh | 18 % low, against the same average of the exact answer |

The report gives no warning of this effect. Allow a margin when comparing the result with a current density limit.
