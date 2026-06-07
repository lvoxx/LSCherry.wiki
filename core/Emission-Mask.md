# Emission-Mask

Turns a mask + color into an emission shader, for making specific areas glow (eyes, FX accents).

**Menu:** `Add Shader > LSCherry > Core > Emission Mask`

<img src="assets\core\Emission_Mask.png" style="width:100%; border-radius:8px;">

## Inputs

| Input   | Type         | Default      | Range        | Description                                                          |
| ------- | ------------ | ------------ | ------------ | -------------------------------------------------------------------- |
| `Mask`  | Float        | 0.5          | 0–1 (factor) | Mask isolating a region (0–1).                                       |
| `Color` | Color (RGBA) | (1, 1, 1, 1) | —            | Color input/output for this operation.                               |
| `Scale` | Float        | 1            | 1 – 1000     | Scale of the pattern / texture — higher values tile it more densely. |

## Outputs

| Output   | Type   | Description                                                                   |
| -------- | ------ | ----------------------------------------------------------------------------- |
| `Shader` | Shader | Shader stream — connect the surface being processed (in) or pass it on (out). |

## Example

<img src="assets\core\Emission_Mask_Example.png" style="width:100%; border-radius:8px;">
