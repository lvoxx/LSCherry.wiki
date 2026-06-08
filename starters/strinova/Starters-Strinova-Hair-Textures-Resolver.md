# Hair-Textures-Resolver

Wires the standard hair texture set into the hair shader.

**Menu:** `Add Shader > LSCherry > Starters > Strinova > Strinova: Hair Textures Resolver`

> [!NOTE]
> Plug this resolver's outputs into `Strinova: Hair Starter`. It unpacks the standard Strinova hair texture set, including the `Highlight Mask` used by the anime hair highlight.

> [!IMPORTANT]
> You need to enable Strinova starter pack in LSPotato addon preference to use this feature.

<img src="assets\starters\strinova\Hair-Textures-Resolver.png" style="width:100%; border-radius:8px;">

## Inputs

| Input                 | Type   | Default | Range | Description                                                             |
| --------------------- | ------ | ------- | ----- | ----------------------------------------------------------------------- |
| `Shadow Bundle`       | Bundle | —       | —     | Bundle socket grouping several related values passed as one connection. |
| `SSS Bundle`          | Bundle | —       | —     | Bundle socket grouping several related values passed as one connection. |
| `Mask_1 Range Bundle` | Bundle | —       | —     | Ramp range stop — position of a band edge in the generated color ramp.  |
| `Mask_2 Range Bundle` | Bundle | —       | —     | Ramp range stop — position of a band edge in the generated color ramp.  |

## Outputs

| Output               | Type         | Description                                                                                |
| -------------------- | ------------ | ------------------------------------------------------------------------------------------ |
| `Base Color`         | Color (RGBA) | The surface's lit (fully-illuminated) albedo color.                                        |
| `Shadow Color`       | Color (RGBA) | Color used in the shadow / shaded band of the toon step.                                   |
| `SSS Color`          | Color (RGBA) | Subsurface-scattering tint applied in the deepest shadow band.                             |
| `Normal`             | Vector       | Surface normal vector. Leave unconnected to use the geometry normal, or feed a normal map. |
| `Enable Custom Ramp` | Boolean      | When on, use the supplied Custom Ramp instead of the internal ramp.                        |
| `Custom Ramp`        | Color (RGBA) | User-supplied ramp color that overrides the built-in toon ramp.                            |
| `Highlight Mask`     | Float        | Mask isolating a region (0–1).                                                             |
