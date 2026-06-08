# Add-Frequent-Hair-Highlight

Anime hair highlight with multiple repeating bands.

**Menu:** `Add Shader > LSCherry > Post Production > Add Frequent Hair Highlight`

> [!TIP]
> Use `Frequency` to control how many highlight bands repeat down the hair, and `Mix High And Low Frequent` to blend between a busy and a sparse band layout. `Planar UV` drives the placement — feed a planar UV projection of the hair.

<img src="assets\post_production\Add_Frequent_Hair_Highlight.png" style="width:100%; border-radius:8px;">

## Inputs

| Input                        | Type         | Default      | Range           | Description                                                                                     |
| ---------------------------- | ------------ | ------------ | --------------- | ----------------------------------------------------------------------------------------------- |
| `Fac`                        | Float        | 1            | 0–1 (factor)    | Blend factor (0 = first/original input, 1 = full effect).                                       |
| `Combined`                   | Color (RGBA) | (0, 0, 0, 1) | —               | Flat combined color (all shading baked into RGB), ready for compositing or further color work.  |
| `Toon`                       | Color (RGBA) | (0, 0, 0, 1) | —               | Color value.                                                                                    |
| `Color`                      | Color (RGBA) | (1, 1, 1, 1) | —               | Color input/output for this operation.                                                          |
| `Mix High And Low Frequent`  | Float        | 0.5          | -10–10 (factor) | Scalar value.                                                                                   |
| `Size`                       | Float        | 0            | -10–10 (factor) | Size of the feature (dot, cell, highlight, …); larger values enlarge it.                        |
| `Frequency`                  | Float        | 1            | -10 – 10        | Scalar value.                                                                                   |
| `Fill Gap`                   | Float        | 0            | -1–1 (factor)   | Scalar value.                                                                                   |
| `Offset-Z`                   | Float        | 0            | -10–10 (factor) | Positional offset applied to this term.                                                         |
| `Z-View Instensity`          | Float        | 0            | 0–1 (factor)    | Scalar value.                                                                                   |
| `Z-limit - top`              | Float        | 0.4          | 0–1 (factor)    | Scalar value.                                                                                   |
| `Z-limit- bot`               | Float        | 0.6          | 0–1 (factor)    | Scalar value.                                                                                   |
| `Planar UV`                  | Vector       | (0, 0, 0)    | -∞ – ∞          | UV coordinates.                                                                                 |

## Outputs

| Output     | Type         | Description                                                                                     |
| ---------- | ------------ | ----------------------------------------------------------------------------------------------- |
| `Combined` | Color (RGBA) | Flat combined color (all shading baked into RGB), ready for compositing or further color work.  |
