# Reflective-Toon

Toon shading with environment reflection blended in — for eyes, gems, and shiny accents.

**Menu:** `Add Shader > LSCherry > Core > Reflective Toon`

<img src="assets\core\Reflective_Toon.png" style="width:100%; border-radius:8px;">

## Inputs

| Input               | Type         | Default            | Range        | Description                                                                                |
| ------------------- | ------------ | ------------------ | ------------ | ------------------------------------------------------------------------------------------ |
| `Color`             | Color (RGBA) | (0.8, 0.8, 0.8, 1) | —            | Color input/output for this operation.                                                     |
| `Roughness`         | Float        | 0                  | 0–1 (factor) | Microsurface roughness — lower is sharper/glossier, higher is more diffuse.                |
| `Emission Strength` | Float        | 1                  | 0 – 1000000  | Multiplier for the emission color's brightness.                                            |
| `Normal`            | Vector       | (0, 0, 0)          | -∞ – ∞       | Surface normal vector. Leave unconnected to use the geometry normal, or feed a normal map. |

## Outputs

| Output   | Type   | Description                                                                   |
| -------- | ------ | ----------------------------------------------------------------------------- |
| `Shader` | Shader | Shader stream — connect the surface being processed (in) or pass it on (out). |

## Example

<img src="assets\core\Reflective_Toon_Example.png" style="width:100%; border-radius:8px;">
