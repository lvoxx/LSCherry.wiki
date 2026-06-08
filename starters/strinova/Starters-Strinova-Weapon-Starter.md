# Weapon-Starter

Complete starting shader for Strinova weapons.

**Menu:** `Add Shader > LSCherry > Starters > Strinova > Strinova: Weapon Starter`

> [!NOTE]
> Connect `Shader` straight to the Material Output. `Shadow Color` sets the shaded band tint for the weapon's hard-surface look.

## Inputs

| Input          | Type         | Default                     | Range | Description                                              |
| -------------- | ------------ | --------------------------- | ----- | ------------------------------------------------------- |
| `Shadow Color` | Color (RGBA) | (0.7874, 0.7874, 0.7874, 1) | —     | Color used in the shadow / shaded band of the toon step. |

## Outputs

| Output         | Type         | Description                                                                                     |
| -------------- | ------------ | ----------------------------------------------------------------------------------------------- |
| `Shader`       | Shader       | Shader stream — connect the surface being processed (in) or pass it on (out).                   |
| `To AgrX`      | Shader       | Secondary shader stream routed to an AgX / view-transform path.                                 |
| `Combined`     | Color (RGBA) | Flat combined color (all shading baked into RGB), ready for compositing or further color work.  |
| `Diffuse Mask` | Color (RGBA) | Mask of the diffuse-lit region.                                                                 |
