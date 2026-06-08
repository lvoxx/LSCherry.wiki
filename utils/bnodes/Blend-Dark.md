# Blend-Dark

Darken-style blend of two colors.

**Menu:** `Add Shader > LSCherry > Utils > BNodes > Blend Dark`

<img src="assets\utils\bnodes\Blend_Dark.png" style="width:100%; border-radius:8px;">

## Inputs

| Input                    | Type         | Default      | Range        | Description                                               |
| ------------------------ | ------------ | ------------ | ------------ | --------------------------------------------------------- |
| `Factor`                 | Float        | 1            | 0–1 (factor) | Blend factor (0 = first/original input, 1 = full effect). |
| `Mix Multiply And Blend` | Float        | 1            | 0–1 (factor) | Scalar value.                                             |
| `Base Color`             | Color (RGBA) | (1, 1, 1, 1) | —            | The surface's lit (fully-illuminated) albedo color.       |
| `Blend Color`            | Color (RGBA) | (0, 0, 0, 1) | —            | Color value for this slot.                                |

## Outputs

| Output          | Type         | Description                |
| --------------- | ------------ | -------------------------- |
| `Blended Color` | Color (RGBA) | Color value for this slot. |
