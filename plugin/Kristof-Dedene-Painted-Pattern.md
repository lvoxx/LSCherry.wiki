# Kristof-Dedene-Painted-Pattern

Layered painterly texture (small brushes, hard lines, wet edges) for a hand-painted look.

**Menu:** `Add Shader > LSCherry > Plugin > Plugin: Kristof Dedene Painted Pattern`

> [!NOTE]
> Outputs both a painted `Base Color` and a `Pattern` mask. Feed `Base Color` into your surface color and `Pattern` into `Make Toon`. Inputs are grouped into collapsible N-panel sections: **Small Brushes**, **Hard Lines**, **Edge**.

<img src="assets\plugin\Kristof_Dedene_Painted_Pattern.png" style="width:100%; border-radius:8px;">

## Inputs

| Input                   | Type         | Default                     | Range          | Description                                                                    |
| ----------------------- | ------------ | --------------------------- | -------------- | ----------------------------------------------------------------------------- |
| `Base Color`            | Color (RGBA) | (0.4452, 1, 0.4735, 1)      | —              | The surface's lit (fully-illuminated) albedo color.                            |
| `Details Color`         | Color (RGBA) | (0.3278, 0.5029, 0.6867, 1) | —              | Color value for this slot.                                                     |
| `Seed`                  | Integer      | 42                          | 0 – 2147483647 | Random seed; change it to get a different variation of the procedural result.  |
| `Scale`                 | Float        | 5                           | 0 – 1000       | Scale of the pattern / texture — higher values tile it more densely.           |
| `Details`               | Float        | 0.4                         | 0–1 (factor)   | Scalar value.                                                                  |
| `AO strength`           | Float        | 0.8                         | 0–1 (factor)   | Intensity of this contribution.                                                |
| `Layer 1`               | Float        | 1                           | 0–1 (factor)   | Scalar value.                                                                  |
| `Layer 1 Color`         | Color (RGBA) | (0.1145, 0.2533, 1, 1)      | —              | Color value for this slot.                                                     |
| `Layer 2`               | Float        | 1                           | 0–1 (factor)   | Scalar value.                                                                  |
| `Layer 2 Color`         | Color (RGBA) | (0.1145, 0.2533, 1, 1)      | —              | Color value for this slot.                                                     |
| `Hard Lines Strength`   | Float        | 0.6                         | 0–1 (factor)   | Intensity of this contribution.                                                |
| `Hard Lines Distortion` | Float        | 0.05                        | 0–1 (factor)   | Scalar value.                                                                  |
| `Hard Lines Scale`      | Float        | 30                          | 0 – 1000       | Scale of this feature.                                                         |
| `Edge Wet Paint`        | Float        | 100                         | 0 – 1000       | Scalar value.                                                                  |

## Outputs

| Output       | Type         | Description                                                                          |
| ------------ | ------------ | ----------------------------------------------------------------------------------- |
| `Base Color` | Color (RGBA) | The surface's lit (fully-illuminated) albedo color.                                 |
| `Pattern`    | Float        | Pattern color/mask multiplied into the surface (connect a Plugin pattern node here).|

## Example

<img src="assets\plugin\Kristof_Dedene_Painted_Pattern_Example.png" style="width:100%; border-radius:8px;">
