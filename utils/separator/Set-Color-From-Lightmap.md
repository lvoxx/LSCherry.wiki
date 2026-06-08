# Set-Color-From-Lightmap

Assigns colors based on lightmap channel values.

**Menu:** `Add Shader > LSCherry > Utils > Set Color From LightMap`

> [!NOTE]
> Builds a banded color ramp from the lightmap: `Map 0`–`Map 5` are the color stops and `Range 1`–`Range 4` set the band edges. `Lighmap Alpha` (label spelled as shipped) drives the shadow/AO factor.

<img src="assets\utils\separator\Set_Color_From_Lightmap.png" style="width:100%; border-radius:8px;">

## Inputs

| Input           | Type         | Default            | Range        | Description                                                              |
| --------------- | ------------ | ------------------ | ------------ | ----------------------------------------------------------------------- |
| `Lighmap Alpha` | Float        | 0                  | 0 – 1        | Alpha channel of the lightmap, commonly used as a shadow/AO factor.     |
| `Map 0`         | Color (RGBA) | (0, 0, 0, 1)       | —            | Ramp color stop — one color of the generated toon ramp.                 |
| `Map 1`         | Color (RGBA) | (0.5, 0.5, 0.5, 1) | —            | Ramp color stop — one color of the generated toon ramp.                 |
| `Map 2`         | Color (RGBA) | (0.5, 0.5, 0.5, 1) | —            | Ramp color stop — one color of the generated toon ramp.                 |
| `Map 3`         | Color (RGBA) | (0, 0, 0, 1)       | —            | Ramp color stop — one color of the generated toon ramp.                 |
| `Map 4`         | Color (RGBA) | (0, 0, 0, 1)       | —            | Ramp color stop — one color of the generated toon ramp.                 |
| `Map 5`         | Color (RGBA) | (0, 0, 0, 1)       | —            | Ramp color stop — one color of the generated toon ramp.                 |
| `Range 1`       | Float        | 0.125              | 0–1 (factor) | Ramp range stop — position of a band edge in the generated color ramp.  |
| `Range 2`       | Float        | 0.25               | 0–1 (factor) | Ramp range stop — position of a band edge in the generated color ramp.  |
| `Range 3`       | Float        | 0.375              | 0–1 (factor) | Ramp range stop — position of a band edge in the generated color ramp.  |
| `Range 4`       | Float        | 0.62               | 0–1 (factor) | Ramp range stop — position of a band edge in the generated color ramp.  |

## Outputs

| Output      | Type         | Description                |
| ----------- | ------------ | -------------------------- |
| `Color Map` | Color (RGBA) | Color value for this slot. |

## Example

<img src="assets\utils\separator\Set_Color_From_Lightmap_Example.png" style="width:100%; border-radius:8px;">
