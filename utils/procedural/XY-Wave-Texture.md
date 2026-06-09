# XY-Wave-Texture

Procedural XY wave texture for ripples / stripes. It outputs separate `Factor X` and `Factor Y` waves so you can drive patterns along either screen axis.

**Menu:** `Add Shader > LSCherry > Utils > Procedural > XY Wave Texture`

<img src="assets\utils\procedural\XY_Wave_Texture.png" style="width:100%; border-radius:8px;">

## Inputs

| Input | Type | Default | Range | Description |
|---|---|---|---|---|
| `Scale` | Float | 25 | 0 – 1e30 | Scale of the pattern / texture — higher values tile it more densely. |
| `Distortion` | Float | 0 | -1000 – 1000 | Amount of procedural distortion / warping applied. |
| `Detail` | Float | 2 | 0 – 15 | Procedural detail / number of noise octaves — higher adds finer structure. |
| `Detail Scale` | Float | 1 | -1000 – 1000 | Scale of this feature. |
| `Detail Roughness` | Float | 0.5 | 0–1 (factor) | Surface roughness for this term. |
| `Phase Offset` | Float | 0 | -1000 – 1000 | Positional offset applied to this term. |

## Outputs

| Output | Type | Description |
|---|---|---|
| `Factor X` | Float | Blend factor (0–1). |
| `Factor Y` | Float | Blend factor (0–1). |

## Example

Two example types are provided — generating waves along the **X-axis** (left) or the **Y-axis** (right) relative to the view:

<p align="center">
  <img src="assets\utils\procedural\XY_Wave_Texture_X_Example.png" style="width:49%; border-radius:8px;">
  <img src="assets\utils\procedural\XY_Wave_Texture_Y_Example.png" style="width:49%; border-radius:8px;">
</p>
