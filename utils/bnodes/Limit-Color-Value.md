# Limit-Color-Value

Clamps a color's value/brightness within limits.

**Menu:** `Add Shader > LSCherry > Utils > BNodes > Limit Color Value`

<img src="assets\utils\bnodes\Limit_Color_Value.png" style="width:100%; border-radius:8px;">

## Inputs

| Input          | Type         | Default      | Range | Description                |
| -------------- | ------------ | ------------ | ----- | -------------------------- |
| `Target Color` | Color (RGBA) | (1, 1, 1, 1) | —     | Color value for this slot. |
| `Limit Color`  | Color (RGBA) | (0, 0, 0, 1) | —     | Color value for this slot. |
| `Limit Value`  | Float        | 0.89         | 0 – 1 | Scalar value.              |

## Outputs

| Output          | Type         | Description                |
| --------------- | ------------ | -------------------------- |
| `Limited Color` | Color (RGBA) | Color value for this slot. |
