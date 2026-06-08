# Blend-It

Generic blend helper.

**Menu:** `Add Shader > LSCherry > Utils > BNodes > Blend It`

<img src="assets\utils\bnodes\Blend_It.png" style="width:100%; border-radius:8px;">

## Inputs

| Input     | Type         | Default      | Range        | Description                                               |
| --------- | ------------ | ------------ | ------------ | --------------------------------------------------------- |
| `Fac`     | Float        | 1            | 0–1 (factor) | Blend factor (0 = first/original input, 1 = full effect). |
| `Color A` | Color (RGBA) | (1, 1, 1, 1) | —            | Color value for this slot.                                |
| `Color B` | Color (RGBA) | (1, 1, 1, 1) | —            | Color value for this slot.                                |

## Outputs

| Output  | Type         | Description                            |
| ------- | ------------ | -------------------------------------- |
| `Color` | Color (RGBA) | Color input/output for this operation. |
