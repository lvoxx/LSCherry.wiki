# Metal-Ramp

Procedural metal banding ramp. It blends four brightness levels (`Lv 1`–`Lv 4`) at the `Mix 1`–`Mix 3` thresholds to produce a stepped metallic ramp, evaluated against the surface normal.

**Menu:** `Add Shader > LSCherry > Utils > Procedural > Metal Ramp`

<img src="assets\utils\procedural\Metal_Ramp.png" style="width:100%; border-radius:8px;">

## Inputs

| Input | Type | Default | Range | Description |
|---|---|---|---|---|
| `Mix 1` | Float | 0.7 | 0 – 1 | Scalar value. |
| `Mix 2` | Float | 0.85 | 0 – 1 | Scalar value. |
| `Mix 3` | Float | 0.95 | 0 – 1 | Scalar value. |
| `Lv 1` | Color (RGBA) | (0, 0, 0, 1) | — | Color value. |
| `Lv 2` | Color (RGBA) | (0.02479, 0.02479, 0.02479, 1) | — | Color value. |
| `Lv 3` | Color (RGBA) | (0.1235, 0.1235, 0.1235, 1) | — | Color value. |
| `Lv 4` | Color (RGBA) | (1, 1, 1, 1) | — | Color value. |
| `Normal` | Vector | (0, 0, 0) | -∞ – ∞ | Surface normal vector. Leave unconnected to use the geometry normal, or feed a normal map. |

## Outputs

| Output | Type | Description |
|---|---|---|
| `Custom Ramp` | Color (RGBA) | User-supplied ramp color that overrides the built-in toon ramp. |

## Example

<img src="assets\utils\procedural\Metal_Ramp_Example.png" style="width:100%; border-radius:8px;">
