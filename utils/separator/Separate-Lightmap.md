# Separate-Lightmap

Splits a packed lightmap into its individual channels (shadow / spec / AO / …).

**Menu:** `Add Shader > LSCherry > Utils > Seperate Lightmap`

> [!NOTE]
> Ships with the menu label spelled `Seperate Lightmap`. Feed a packed lightmap texture and read back the `Metal`, `Diffuse`, and `Highlight` factors encoded in its channels.

<img src="assets\utils\separator\Separate_Lightmap.png" style="width:100%; border-radius:8px;">

## Inputs

| Input      | Type         | Default      | Range | Description                                                               |
| ---------- | ------------ | ------------ | ----- | ------------------------------------------------------------------------- |
| `Lightmap` | Color (RGBA) | (1, 1, 1, 1) | —     | Packed lightmap texture whose channels encode shadow, specular, AO, etc. |

## Outputs

| Output      | Type  | Description                                                          |
| ----------- | ----- | ------------------------------------------------------------------- |
| `Metal`     | Float | Metalness factor — blends the surface toward a reflective metal look. |
| `Diffuse`   | Float | Scalar value.                                                       |
| `Highlight` | Float | Scalar value.                                                       |
