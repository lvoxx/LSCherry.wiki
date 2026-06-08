# Blueprint-Shader

Self-contained blueprint/schematic wireframe-reveal surface shader.

**Menu:** `Add Shader > LSCherry > VFX > Blueprint Shader`

> [!NOTE]
> A complete surface shader, not a modifier — connect its `Shader` output straight to the Material Output. Inputs are grouped into collapsible N-panel sections: **Outline**, **Grid**, **Triangular**. Animate the opacity/thickness factors for a reveal effect.

<img src="assets\vfx\Blueprint_Shader.png" style="width:100%; border-radius:8px;">

## Inputs

| Input                       | Type         | Default      | Range        | Description                                     |
| --------------------------- | ------------ | ------------ | ------------ | ----------------------------------------------- |
| `Outline/Grid`              | Boolean      | On           | —            | Toggle for this option.                         |
| `Outline Color`             | Color (RGBA) | (1, 1, 1, 1) | —            | Color value for this slot.                      |
| `Grid Line Color`           | Color (RGBA) | (1, 1, 1, 1) | —            | Color value for this slot.                      |
| `Triangular Detail Color`   | Color (RGBA) | (1, 1, 1, 1) | —            | Color value for this slot.                      |
| `Emission Strength`         | Float        | 5            | 0 – 1000     | Multiplier for the emission color's brightness. |
| `Outline Opacity`           | Float        | 0.5          | 0–1 (factor) | Scalar value.                                   |
| `Outline Thickness`         | Float        | 0.93         | 0.91 – 0.98  | Scalar value.                                   |
| `Grid Opacity`              | Float        | 0.5          | 0–1 (factor) | Scalar value.                                   |
| `Grid Density`              | Float        | 5            | 5 – 50       | Scalar value.                                   |
| `Grid Line Thickness`       | Float        | 0.005        | 0.005 – 0.15 | Scalar value.                                   |
| `Triangular Detail Opacity` | Float        | 1            | 0–1 (factor) | Scalar value.                                   |
| `Triangular Detail Scale`   | Float        | 0.3          | 0.01 – 1     | Scale of this feature.                          |

## Outputs

| Output   | Type   | Description                                                                   |
| -------- | ------ | ----------------------------------------------------------------------------- |
| `Shader` | Shader | Shader stream — connect the surface being processed (in) or pass it on (out). |

## Example

#### Outline

<img src="assets\vfx\Blueprint_Shader_Outline.png" style="width:100%; border-radius:8px;">

#### Grid

<img src="assets\vfx\Blueprint_Shader_Grid.png" style="width:100%; border-radius:8px;">
