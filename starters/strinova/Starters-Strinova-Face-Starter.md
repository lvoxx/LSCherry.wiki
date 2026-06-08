# Face-Starter

Quick build Strinova face material.

**Menu:** `Add Shader > LSCherry > Starters > Strinova > Strinova: Face Starter`

> [!NOTE]
> Connect `Shader` straight to the Material Output. Drive the textures with `Strinova: Face Textures Resolver`; the `Shadow Color` / `SSS Color` inputs control the shaded and deepest-shadow tints.

> [!IMPORTANT]
> You need to enable Strinova starter pack in LSPotato addon preference to use this feature.

<img src="assets\starters\strinova\Face-Starter.png" style="width:100%; border-radius:8px;">

## Inputs

| Input          | Type         | Default                     | Range        | Description                                                                                |
| -------------- | ------------ | --------------------------- | ------------ | ------------------------------------------------------------------------------------------ |
| `Shadow Color` | Color (RGBA) | (0.8469, 0.6939, 0.6105, 1) | —            | Color used in the shadow / shaded band of the toon step.                                   |
| `SSS Color`    | Color (RGBA) | (0.4735, 0.0865, 0, 1)      | —            | Subsurface-scattering tint applied in the deepest shadow band.                             |
| `Alpha`        | Float        | 1                           | 0–1 (factor) | Opacity (0 = fully transparent, 1 = fully opaque).                                         |
| `Normal`       | Vector       | (0, 0, 0)                   | -∞ – ∞       | Surface normal vector. Leave unconnected to use the geometry normal, or feed a normal map. |

## Outputs

| Output         | Type         | Description                                                                                    |
| -------------- | ------------ | ---------------------------------------------------------------------------------------------- |
| `Shader`       | Shader       | Shader stream — connect the surface being processed (in) or pass it on (out).                  |
| `To AgrX`      | Shader       | Secondary shader stream routed to an AgX / view-transform path.                                |
| `Combined`     | Color (RGBA) | Flat combined color (all shading baked into RGB), ready for compositing or further color work. |
| `Diffuse Mask` | Color (RGBA) | Mask of the diffuse-lit region.                                                                |

## Example

<img src="assets\starters\strinova\Face-Starter-Example.png" style="width:100%; border-radius:8px;">
