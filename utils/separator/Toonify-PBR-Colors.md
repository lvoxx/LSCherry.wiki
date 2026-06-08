# Toonify-PBR-Colors

Converts PBR base colors into toon-friendly stepped colors.

**Menu:** `Add Shader > LSCherry > Utils > Toonify PBR Colors`

> [!TIP]
> Run a realistic PBR base color through this node to reshape it for toon shading — tweak `Saturation`, `Gamma`, `Bright`, and `Contrast` to taste before feeding it into the toon ramp.

<img src="assets\utils\separator\Toonify_PBR_Colors.png" style="width:100%; border-radius:8px;">

## Inputs

| Input        | Type         | Default            | Range        | Description                            |
| ------------ | ------------ | ------------------ | ------------ | -------------------------------------- |
| `Color`      | Color (RGBA) | (0.8, 0.8, 0.8, 1) | —            | Color input/output for this operation. |
| `Saturation` | Float        | 0.85               | 0 – 2        | Scalar value.                          |
| `Gamma`      | Float        | 0.75               | 0.001 – 10   | Scalar value.                          |
| `Bright`     | Float        | 0.1                | -100 – 100   | Scalar value.                          |
| `Contrast`   | Float        | 0.15               | -100 – 100   | Scalar value.                          |

## Outputs

| Output  | Type         | Description                            |
| ------- | ------------ | -------------------------------------- |
| `Color` | Color (RGBA) | Color input/output for this operation. |

## Example

<img src="assets\utils\separator\Toonify_PBR_Colors_Example.png" style="width:100%; border-radius:8px;">
