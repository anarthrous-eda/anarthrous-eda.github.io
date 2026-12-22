A completed solve answers the question you set up. Before relying on the answer, check the assumptions in the inputs, whether the calculation settled and how much a finer board mesh changes the quantity you care about.

## Review the Checklist

Open **QFN 10 W (KiCad)** in a fresh working copy. Select **Checklist**. Read **Affects** before deciding how to handle an item. An unknown package can prevent a junction check even when the copper temperature remains useful.

![The QFN uses assumed laminate and via plating. The Fix on buttons lead to Stackup and Conditions. Read the details for the selected item below the table.](checklist.png "1 29.4 57.6 18.1,78.3 29.4 11.6 18.1,1.2 72.1 97.4 25.3")

| Priority | How to proceed |
| --- | --- |
| High | Resolve missing inputs such as heat loads before interpreting the affected result. |
| Medium | Check the assumption against the assembly. For unknown laminate, try plausible alternatives and record the range. |
| Low | Check refinements, especially where they affect a dominant heat path. |

Use **Fix on** to go to the relevant controls, then **Check again**. **Dismiss** records that you accept an item. It leaves the underlying physical input unchanged. Use **Show dismissed** to review earlier decisions. For this example leave the supplied assumptions in place so you can reproduce the numbers below.

## Size the board mesh

On **Conditions > Mesh**, start at **Standard** with **Copper in the mesh** set to **Automatic**. A finite element mesh divides the board into small triangles. FYTA can follow copper boundaries directly or use the share of copper inside each triangle on dense layers.

![Quality controls the solid board. Leave Largest triangle at automatic and keep the copper simplification unchanged for this comparison.](page-mesh.png "42.4 19.9 55.6 11.9,42.4 33.1 55.6 22.1")

A smaller **Largest triangle** can resolve more detail. **Simplify copper by** controls how much detail the geometry retains before solving. A finer mesh cannot put back a small feature that is missing from the geometry. Inspect the relevant pad, gap and vias on [Board](../board-view/) first.

## Run and check convergence

Use **Correlations (fast)**, **10 W** at U1, **25 °C** still air, components facing up, radiation on. Press **Run** or **F5**. Follow the stages in the progress window. **Stop** takes effect after the current step.

On **Temperatures**, read **Model**. Check the mesh description, solver status and energy balance error. Review the listed assumptions and check **Messages** if an iteration limit was reached.

![The solver reports convergence and a small energy balance error. The final line of the bottom-face calculation also flags a correlation outside its range.](model-notes.png "2 21.6 92.5 11.8,2 33.4 92.5 17")

Here the numerical solution has settled, but the bottom-face correlation is outside its stated range. Treat that as uncertainty in the cooling prediction. Increasing the number of triangles will not extend the range of a convection formula.

## Test the mesh against the decision

1. Keep **Standard** as the base. In **Scenarios**, choose **New scenario…** and name it **Fine mesh**.
2. In **Conditions > Mesh**, set **Quality** to **Fine**. Check **Changes from base** shows just the board mesh quality. Leave the air model unchanged. Press **F5**.
3. In **Scenarios**, set **Compare part** to **U1**. Select **Fine mesh** and click **Compare on Board**. Use **Swipe** on **F.Cu** to inspect the pad edges. The two meshes have different triangles but cover the same layers.
4. If the colours look identical, point at a pad for the local difference or choose **Change from design**. Read the scale in kelvin. Even a small change can span the whole colour scale.

| Board mesh | F.Cu maximum | U1 junction |
| --- | ---: | ---: |
| Standard | 166.2 °C | 173.4 °C |
| Fine | 166.5 °C | 173.7 °C |

The unrounded junction change is about **0.35 K**. Both runs exceed the **125 °C** limit by more than 48 °C. Further mesh refinement is unlikely to reverse that decision. If your available margin were only 0.3 K, the same change would merit investigation.

Select **Base design** in the top menu bar for the original **Standard** result. For a solved air run, check the [air grid and solve quality](../air-models/) as a separate test.
