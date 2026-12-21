The solver divides the copper into triangles and calculates how current flows between the terminals. A useful mesh resolves the features that control the quantity you care about. A pad voltage can settle long before the highest current density at a sharp corner.

## Decide which loads belong together

Before running, check **Topology** for the supply, branch currents and return of each active rail. In **Settings > Solver**, **Choose which loads to solve when Run is pressed** lets you select a group for a run. Include every load that uses a shared path at the operating point you want to check.

![The solver defaults include load selection and the sensitivity calculation used by Fixes.](defaults.png "12 11 26 14,0 75 60 24")

For example, two 1 A loads on a shared 10 mΩ feed cause **20 mV** of common loss with both active. Solving either in isolation gives **10 mV** on the common section. Record any exclusions so that a faster test cannot be mistaken for the fully loaded case.

## Select a starting mesh

Use **Properties > Solve quality** for the current board. **Settings > Solver** controls defaults for new designs. Keep mesh changes separate from changes to the electrical model.

![The active design is using Standard quality. Check this selector when repeating a run.](quality.png "5 30 24 21")

| Quality | Usual maximum element size | Useful first question |
| --- | ---: | --- |
| Draft | 1.2 mm | Are the right rails and loads present? |
| Standard | 0.6 mm by default | How much voltage reaches each load? |
| Accurate | 0.3 mm | Does a finer mesh change the decision? |

Local refinement can make triangles much smaller than these values. **Standard** also uses the advanced mesh settings. Check them if two installations give different results. Press **Run** or **F5** and inspect **Design issues** at completion.

## Test a decision on two meshes

Open the Altium Sandbox and solve with all loads. On **Nodes**, choose `P1V_PLANE_TEST`. Record both J26 voltages. Change only the quality to **Accurate** and solve again. Keep the assembly, temperature and load selection fixed.

![Compare the triangular meshes near the L2 connection. Both images show the magnitude of drop from the same 1 V source.](mesh-normal.png "compare|mesh-fine.png|Standard|Accurate|43")

The J26-1 drop moves from about **22.644 to 22.653 mV**. The change is under **0.01 mV**. For a **20 mV** allowance, both runs lead to the same decision. If the margin were only a few microvolts, you would need a tighter check and a realistic tolerance study.

## Interpret difficult results

A bright spot at a pad corner may rise as the triangles get smaller. Compare voltage between fixed points, current through a complete connection and the extent of any high-density region. Record a local peak with the mesh that produced it.

For a missing rail, check the schematic and load selection before trying a finer mesh. If FYPA reports **Solve unreliable**, stop using that run for voltage checks. Inspect the reported connection or convergence problem and [correct it at the source](../troubleshooting/).
