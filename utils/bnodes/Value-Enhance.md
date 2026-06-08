# Value-Enhance

Boosts value/contrast of an input.

**Menu:** `Add Shader > LSCherry > Utils > BNodes > Value Enhance`

<img src="assets\utils\bnodes\Value_Enhance.png" style="width:100%; border-radius:8px;">

## Inputs

| Input           | Type  | Default | Range          | Description                                       |
| --------------- | ----- | ------- | -------------- | ------------------------------------------------- |
| `Shading`       | Float | 1       | -10000 – 10000 | Incoming shading/lighting term used by this node. |
| `Value Enhance` | Float | 0.1     | 0–1 (factor)   | Boosts the value/contrast of the result.          |

## Outputs

| Output             | Type  | Description    |
| ------------------ | ----- | -------------- |
| `Enhanced Shading` | Float | Scalar value.  |
