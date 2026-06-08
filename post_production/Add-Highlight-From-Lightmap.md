# Add-Highlight-From-Lightmap

Highlight whose placement/intensity is read from a lightmap channel.

**Menu:** `Add Shader > LSCherry > Post Production > Add HightLight From LightMap`

> [!TIP]
> Feed the appropriate channel of your packed lightmap into `LightMap` so the highlight follows the texture-authored hotspots rather than a procedural pattern.

<img src="assets\post_production\Add_Highlight_From_Lightmap.png" style="width:100%; border-radius:8px;">

## Inputs

| Input      | Type         | Default      | Range        | Description                                                                                     |
| ---------- | ------------ | ------------ | ------------ | ----------------------------------------------------------------------------------------------- |
| `Fac`      | Float        | 1            | 0–1 (factor) | Blend factor (0 = first/original input, 1 = full effect).                                       |
| `Combined` | Color (RGBA) | (0, 0, 0, 1) | —            | Flat combined color (all shading baked into RGB), ready for compositing or further color work.  |
| `Toon`     | Color (RGBA) | (0, 0, 0, 1) | —            | Color value.                                                                                    |
| `Color`    | Color (RGBA) | (1, 1, 1, 1) | —            | Color input/output for this operation.                                                          |
| `LightMap` | Float        | 1            | 0 – 1        | Packed lightmap texture whose channels encode shadow, specular, AO, etc.                        |
| `Pattern`  | Color (RGBA) | (1, 1, 1, 1) | —            | Pattern color/mask multiplied into the surface (connect a Plugin pattern node here).            |

## Outputs

| Output     | Type         | Description                                                                                     |
| ---------- | ------------ | ----------------------------------------------------------------------------------------------- |
| `Combined` | Color (RGBA) | Flat combined color (all shading baked into RGB), ready for compositing or further color work.  |
