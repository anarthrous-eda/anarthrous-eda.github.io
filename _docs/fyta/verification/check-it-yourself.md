## Check a result by hand

For the [two-ply stack](../conduction/), divide 2 W by 0.04 × 0.04 m². Multiply the resulting 1,250 W/m² by (0.0015 / 0.3 + 0.0002 / 0.8) m²·K/W. The top should be **6.5625 K** warmer than the bottom. Ambient cancels from this calculation.

## Repeat a measurement

1. Open the [vented module tutorial](../../tutorials/vented-module/) and download its example. Keep the air openings and 24 °C ambient unchanged.
2. Solve the base design. On **Temperatures**, read the F.Cu mean and subtract ambient. Expect about 55.5 K.
3. Select the 0.09 W scenario and repeat. Expect about 25.4 K. Compare with the [sensor averages](../module/) separately.

## Reproduce the tables from source

Use the [FYTA revision behind these results](https://github.com/anarthrous-eda/FYTA/tree/{{version.commit}}). From the FYTA checkout with its dependencies installed, run the following commands.

```text
uv run python tools/validation_numbers.py
uv run pytest tests/test_fem_closed_form.py tests/test_convection.py tests/test_jedec.py
```

The first command includes a comparison with FYPA. For the measurement studies, the [validation report](https://github.com/anarthrous-eda/FYTA/blob/{{version.commit}}/docs/validation-report.md) lists the references and assumptions. Run each study separately in a working copy. The scripts can update their results files.

```text
uv run python -m studies.meinders_cube.run
uv run python -m studies.eveloy_semi.run
uv run python -m studies.eveloy_populated.run
uv run python -m studies.vented_chassis.run
```
