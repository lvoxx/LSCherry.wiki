# Hologram-Shader

Self-contained hologram surface shader (scan lines, transparency, glow).

**Menu:** `Add Shader > LSCherry > VFX > Hologram Shader`

> [!NOTE]
> A complete surface shader, not a modifier — connect its `Shader` output straight to the Material Output. Animate `Flick Offset` / `Flick Intensity` and `Wave Size` for a flickering, scrolling hologram. Good for holographic UI props, projections, and ghost/spirit characters.

<img src="assets\vfx\Hologram_Shader.png" style="width:100%; border-radius:8px;">

## Inputs

| Input                 | Type         | Default                 | Range        | Description                                             |
| --------------------- | ------------ | ----------------------- | ------------ | ------------------------------------------------------- |
| `Base Color`          | Color (RGBA) | (0.09306, 0.5333, 1, 1) | —            | The surface's lit (fully-illuminated) albedo color.     |
| `Dispersion Hue`      | Float        | 0.5                     | 0–1 (factor) | Scalar value.                                           |
| `Flick Offset`        | Float        | 0                       | 0 – ∞        | Positional offset applied to this term.                 |
| `Flick Intensity`     | Float        | 1                       | 0–1 (factor) | Scalar value.                                           |
| `Emission Strength`   | Float        | 12                      | 0 – 1000000  | Multiplier for the emission color's brightness.         |
| `Wireframe Sixe`      | Float        | 0.0007                  | 0 – 100      | Scalar value.                                           |
| `Wave Size`           | Float        | 2                       | 0.1 – 100    | Size of this feature.                                   |
| `Normal Map Strength` | Float        | 1                       | 0 – 10       | Ramp color stop — one color of the generated toon ramp. |
| `Normal Map`          | Vector       | (0, 0, 0)               | -∞ – ∞       | Normal vector for this term.                            |

## Outputs

| Output   | Type   | Description                                                                   |
| -------- | ------ | ----------------------------------------------------------------------------- |
| `Shader` | Shader | Shader stream — connect the surface being processed (in) or pass it on (out). |

## Example

<img src="assets\vfx\Hologram_Shader_Example.png" style="width:100%; border-radius:8px;">
