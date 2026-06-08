# Add-Transparent

Mixes a transparent pass into the shader to fade or cut out regions.

**Menu:** `Add Shader > LSCherry > Combiner > Add Transparent`

> [!NOTE]
> Blends a transparent BSDF into the `Combined` color by `Fac`, emitting a shader you can wire toward the material output to fade or cut out regions.

<img src="assets\combiner\Add_Transparent.png" style="width:100%; border-radius:8px;">

## Inputs

| Input      | Type         | Default      | Range | Description                                                                                     |
| ---------- | ------------ | ------------ | ----- | ----------------------------------------------------------------------------------------------- |
| `Fac`      | Float        | 0.5          | 0 – 1 | Blend factor (0 = first/original input, 1 = full effect).                                       |
| `Combined` | Color (RGBA) | (0, 0, 0, 1) | —     | Flat combined color (all shading baked into RGB), ready for compositing or further color work. |

## Outputs

| Output   | Type   | Description                                                                  |
| -------- | ------ | --------------------------------------------------------------------------- |
| `Shader` | Shader | Shader stream — connect the surface being processed (in) or pass it on (out). |
