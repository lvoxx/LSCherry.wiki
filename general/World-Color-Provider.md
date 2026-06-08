# World-Color-Provider

Exposes the scene world/ambient color as a shader input.

**Menu:** `Add Shader > LSCherry > General > WorldColor Provider`

> [!NOTE]
> **World Color Provider** differs from **Background Color**: World Color Provider takes the **Diffuse** color as its base and only lets you retone it via **Hue / Saturation / Value**, whereas [Background Color](../utils/bnodes/Background-Color) uses the actual **Background (world) color** directly.

<img src="assets\general\World_Color_Provider.png" style="width:100%; border-radius:8px;">

## Inputs

| Input        | Type  | Default | Range | Description    |
| ------------ | ----- | ------- | ----- | -------------- |
| `Saturation` | Float | 1.2     | 0 – 2 | Scalar value.  |
| `Value`      | Float | 1.5     | 0 – 2 | Scalar value.  |

## Outputs

| Output              | Type         | Description                |
| ------------------- | ------------ | -------------------------- |
| `Enable WorldColor` | Integer      | Color value for this slot. |
| `WorldColor`        | Color (RGBA) | Color value for this slot. |

## Example

World Color Provider (Diffuse-based, HSV-tunable) vs. Background Color (actual world color):

<img src="assets\general\World_Color_Provider_Compare.png" style="width:100%; border-radius:8px;">
