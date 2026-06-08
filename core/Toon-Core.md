# Toon-Core

The fundamental toon step: takes diffuse lighting + AO and outputs a hard-edged toon color.

**Menu:** `Add Shader > LSCherry > Core > Toon Core`

> [!NOTE]
> This node outputs a `Toon` color rather than a shader stream — mix it into your own shader yourself. It is the low-level primitive the higher-level `Make Toon` builder is assembled from.

<img src="assets\core\Toon_Core.png" style="width:100%; border-radius:8px;">

## Inputs

| Input       | Type   | Default   | Range        | Description                                                                                |
| ----------- | ------ | --------- | ------------ | ------------------------------------------------------------------------------------------ |
| `AO Fac`    | Float  | 1         | 0–1 (factor) | Scalar value.                                                                              |
| `Roughness` | Float  | 0         | 0–1 (factor) | Microsurface roughness — lower is sharper/glossier, higher is more diffuse.                |
| `Normal`    | Vector | (0, 0, 0) | -∞ – ∞       | Surface normal vector. Leave unconnected to use the geometry normal, or feed a normal map. |

## Outputs

| Output | Type         | Description  |
| ------ | ------------ | ------------ |
| `Toon` | Color (RGBA) | Color value. |

## Example

<img src="assets\core\Toon_Core_Example.png" style="width:100%; border-radius:8px;">
