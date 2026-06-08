# Watercolor-Pattern-001

Procedural watercolor texture (variant 001) — a soft washed base color plus a shadow pattern mask.

**Menu:** `Add Shader > LSCherry > Plugin > Plugin: Watercolor 001 Pattern`

> [!NOTE]
> Outputs a watercolor `Base Color` and a `Pattern` mask. Feed `Base Color` into your surface color and `Pattern` into the `Pattern` socket of `Make Toon`. Change `Seed` for a different variation.

<img src="assets\plugin\Watercolor_Pattern_001.png" style="width:100%; border-radius:8px;">

## Inputs

| Input           | Type         | Default                    | Range          | Description                                                                    |
| --------------- | ------------ | -------------------------- | -------------- | ----------------------------------------------------------------------------- |
| `Base Color`    | Color (RGBA) | (1, 0.0007897, 0.02145, 1) | —              | The surface's lit (fully-illuminated) albedo color.                            |
| `Scale`         | Float        | 10                         | 0 – 10000      | Scale of the pattern / texture — higher values tile it more densely.           |
| `Seed`          | Integer      | 42                         | 0 – 2147483647 | Random seed; change it to get a different variation of the procedural result.  |
| `Deep Strength` | Float        | 1                          | 0–1 (factor)   | Intensity of the deepest (SSS / core) shadow band.                             |

## Outputs

| Output       | Type         | Description                                                                          |
| ------------ | ------------ | ----------------------------------------------------------------------------------- |
| `Base Color` | Color (RGBA) | The surface's lit (fully-illuminated) albedo color.                                 |
| `Pattern`    | Float        | Pattern color/mask multiplied into the surface (connect a Plugin pattern node here).|

## Example

<img src="assets\plugin\Watercolor_Pattern_001_Example.png" style="width:100%; border-radius:8px;">
