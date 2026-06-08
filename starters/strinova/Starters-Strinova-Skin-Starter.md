# Skin-Starter

Complete starting shader for Strinova skin.

**Menu:** `Add Shader > LSCherry > Starters > Strinova > Strinova: Skin Starter`

> [!NOTE]
> Connect `Shader` straight to the Material Output. `Shadow Color` sets the shaded band tint and `SSS Color` the deepest subsurface band.

> [!IMPORTANT]
> You need to enable Strinova starter pack in LSPotato addon preference to use this feature.

<img src="assets\starters\strinova\Skin-Starter.png" style="width:100%; border-radius:8px;">

## Inputs

| Input          | Type         | Default                     | Range | Description                                                    |
| -------------- | ------------ | --------------------------- | ----- | -------------------------------------------------------------- |
| `Shadow Color` | Color (RGBA) | (0.8469, 0.6939, 0.6105, 1) | —     | Color used in the shadow / shaded band of the toon step.       |
| `SSS Color`    | Color (RGBA) | (0.4735, 0.0865, 0, 1)      | —     | Subsurface-scattering tint applied in the deepest shadow band. |

## Outputs

| Output         | Type         | Description                                                                                    |
| -------------- | ------------ | ---------------------------------------------------------------------------------------------- |
| `Shader`       | Shader       | Shader stream — connect the surface being processed (in) or pass it on (out).                  |
| `To AgrX`      | Shader       | Secondary shader stream routed to an AgX / view-transform path.                                |
| `Combined`     | Color (RGBA) | Flat combined color (all shading baked into RGB), ready for compositing or further color work. |
| `Diffuse Mask` | Color (RGBA) | Mask of the diffuse-lit region.                                                                |

## Example

<img src="assets\starters\strinova\Skin-Starter-Example.png" style="width:100%; border-radius:8px;">
