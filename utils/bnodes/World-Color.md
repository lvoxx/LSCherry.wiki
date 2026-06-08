# World-Color

Exposes the world/ambient color.

**Menu:** `Add Shader > LSCherry > Utils > BNodes > World Color`

<img src="assets\utils\bnodes\World_Color.png" style="width:100%; border-radius:8px;">

## Inputs

| Input      | Type         | Default      | Range | Description                            |
| ---------- | ------------ | ------------ | ----- | -------------------------------------- |
| `Color`    | Color (RGBA) | (1, 1, 1, 1) | —     | Color input/output for this operation. |
| `Strength` | Float        | 0            | 0 – ∞ | Overall intensity of the effect.       |

## Outputs

| Output       | Type         | Description                |
| ------------ | ------------ | -------------------------- |
| `WorldColor` | Color (RGBA) | Color value for this slot. |
