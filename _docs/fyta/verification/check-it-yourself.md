## Analytical reference for the two-ply laminate

For the [two-ply laminate](../conduction/), the applied heat flux is 2 W / (0.04 m × 0.04 m) = 1,250 W/m². The combined area-specific thermal resistance is (0.0015 / 0.3 + 0.0002 / 0.8) m²·K/W. Their product gives a through-thickness temperature difference of **6.5625 K**, independent of ambient temperature.

## Vented module simulation

1. Download the example from the [vented module tutorial](../../tutorials/vented-module/). Retain the specified vent openings and ambient temperature of 24 °C.
2. Solve the base design. On **Temperatures**, subtract ambient temperature from the F.Cu mean. The expected rise is approximately 55.5 K.
3. Select the 0.09 W scenario and repeat the calculation. The expected rise is approximately 25.4 K. The [sensor averages](../module/) use a different sampling method.

## Reference calculations and test commands

Run the following commands from a local checkout of the [reference FYTA revision](https://github.com/anarthrous-eda/FYTA/tree/{{version.commit}}) with the project dependencies installed.

```text
uv run python tools/validation_numbers.py
uv run pytest tests/test_fem_closed_form.py tests/test_convection.py tests/test_jedec.py
```

The first command includes the FYPA cross-check. The [validation report](https://github.com/anarthrous-eda/FYTA/blob/{{version.commit}}/docs/validation-report.md) documents the experimental references and modelling assumptions. Run each study separately in a working copy because the scripts can update the stored results.

```text
uv run python -m studies.meinders_cube.run
uv run python -m studies.eveloy_semi.run
uv run python -m studies.eveloy_populated.run
uv run python -m studies.vented_chassis.run
```
