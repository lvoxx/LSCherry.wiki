# Hair-Starter

Complete starting shader for Strinova hair.

**Menu:** `Add Shader > LSCherry > Starters > Strinova > Strinova: Hair Starter`

> [!NOTE]
> Connect `Shader` straight to the Material Output. Feed the hair textures through `Strinova: Hair Textures Resolver`, tune the look via the `Shadow`, `SSS` and `Mask Range` bundles, and set the anime highlight tint with `Highlight Color`.

> [!IMPORTANT]
> You need to enable Strinova starter pack in LSPotato addon preference to use this feature.

<img src="assets\starters\strinova\Hair-Starter.png" style="width:100%; border-radius:8px;">

## Inputs

| Input                 | Type         | Default      | Range | Description                                                             |
| --------------------- | ------------ | ------------ | ----- | ----------------------------------------------------------------------- |
| `Shadow Bundle`       | Bundle       | —            | —     | Bundle socket grouping several related values passed as one connection. |
| `SSS Bundle`          | Bundle       | —            | —     | Bundle socket grouping several related values passed as one connection. |
| `Mask_1 Range Bundle` | Bundle       | —            | —     | Ramp range stop — position of a band edge in the generated color ramp.  |
| `Mask_2 Range Bundle` | Bundle       | —            | —     | Ramp range stop — position of a band edge in the generated color ramp.  |
| `Highlight Color`     | Color (RGBA) | (1, 1, 1, 1) | —     | Color value for this slot.                                              |

## Outputs

| Output         | Type         | Description                                                                                    |
| -------------- | ------------ | ---------------------------------------------------------------------------------------------- |
| `Shader`       | Shader       | Shader stream — connect the surface being processed (in) or pass it on (out).                  |
| `To AgrX`      | Shader       | Secondary shader stream routed to an AgX / view-transform path.                                |
| `Combined`     | Color (RGBA) | Flat combined color (all shading baked into RGB), ready for compositing or further color work. |
| `Diffuse Mask` | Color (RGBA) | Mask of the diffuse-lit region.                                                                |

## Example

<img src="assets\starters\strinova\Hair-Starter-Example.png" style="width:100%; border-radius:8px;">
