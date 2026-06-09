# Build-Ramp-From-Map

Generates a toon color ramp from a packed ramp/map texture. It converts a toon shading value and a ramp size into the UV coordinates used to sample the ramp map.

**Menu:** `Add Shader > LSCherry > Utils > Procedural > Build Ramp From Map`

<img src="assets\utils\procedural\Build_Ramp_From_Map.png" style="width:100%; border-radius:8px;">

## Inputs

| Input | Type | Default | Range | Description |
|---|---|---|---|---|
| `Toon` | Float | 0 | -∞ – ∞ | Scalar value. |
| `Ramp Size` | Float | 0.5 | -10000 – 10000 | Width of the ramp transition region. |

## Outputs

| Output | Type | Description |
|---|---|---|
| `UV` | Vector | UV texture coordinates used to sample maps for this node. |
