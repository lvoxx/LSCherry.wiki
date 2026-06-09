# Nose-Ramp-Builder

Lower-level nose-ramp construction. It turns UV coordinates and dot-product limits into the `Face Value` / `Face Vector` pair that feeds **Build Nose Ramp**.

**Menu:** `Add Shader > LSCherry > Utils > Procedural > Nose Ramp Builder`

<img src="assets\utils\procedural\Nose_Ramp_Builder.png" style="width:100%; border-radius:8px;">

> [!NOTE]
> Nose Ramp works the same way as Face Ramp, only it shapes the **nose** lighting from the face SDF texture. Pair it with **Build Nose Ramp** following the **Builder → SDF Texture → Build** flow. No dedicated example is provided — see [Face Ramp Builder](Face-Ramp-Builder) for the equivalent mechanism.

## Inputs

| Input | Type | Default | Range | Description |
|---|---|---|---|---|
| `UV` | Vector | (0, 0, 0) | -∞ – ∞ | UV texture coordinates used to sample maps for this node. |
| `Min Dot Value` | Float | 0 | -1 – 1 | Scalar value. |
| `Max  Dot Value` | Float | 1 | -1 – 1 | Scalar value. |
| `Default UV` | Float | -1 | -1 – 1 | UV coordinates. |
| `Flip UV` | Float | 1 | -1 – 1 | UV coordinates. |

## Outputs

| Output | Type | Description |
|---|---|---|
| `Face Value` | Float | Face-shadow ramp coordinate, typically driven by the light direction vs. the face. |
| `Face Vector` | Vector | Vector value. |
