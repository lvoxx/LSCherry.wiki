# Face-Normal-Builder

Lower-level face-normal construction used by the face shaders. It turns UV coordinates and dot-product limits into the `Face Value` / `Face OS-Vector` data (plus the `Face To X` / `Face To Y` toggles) consumed by **Build Face Normal**.

**Menu:** `Add Shader > LSCherry > Utils > Procedural > Face Normal Builder`

<img src="assets\utils\procedural\Face_Normal_Builder.png" style="width:100%; border-radius:8px;">

> [!TIP]
> **Face Normal Builder** and **Build Face Normal** are designed to be used together, following the flow: **Builder → SDF Texture → Build**.

> [!NOTE]
> **Face Ramp vs. Face Normal** — *Face Ramp* adjusts the ramp of the main shading (driven from the core or dot product) and does **not** affect lighting coming from the world (in *Light Sources* mode). *Face Normal* instead modifies the face normals, so it affects **both** light sources and world lighting.

## Inputs

| Input | Type | Default | Range | Description |
|---|---|---|---|---|
| `UV` | Vector | (0, 0, 0) | -∞ – ∞ | UV texture coordinates used to sample maps for this node. |
| `Min Dot Value` | Float | -0.5 | -1 – 1 | Scalar value. |
| `Max  Dot Value` | Float | 0.5 | -1 – 1 | Scalar value. |
| `Default UV` | Float | -1 | -1 – 1 | UV coordinates. |
| `Flip UV` | Float | 1 | -1 – 1 | UV coordinates. |

## Outputs

| Output | Type | Description |
|---|---|---|
| `Face Value` | Float | Face-shadow ramp coordinate, typically driven by the light direction vs. the face. |
| `Face OS-Vector` | Vector | Vector value. |
| `Face To X` | Boolean | Toggle for this option. |
| `Face To Y` | Boolean | Toggle for this option. |

## Example

A direct comparison of the two mechanisms — **Face Ramp** (left) reshapes the main shading ramp, while **Face Normal** (right) rewrites the face normals:

<p align="center">
  <img src="assets\utils\procedural\Face_Ramp_Example.png" style="width:49%; border-radius:8px;">
  <img src="assets\utils\procedural\Face_Normal_Example.png" style="width:49%; border-radius:8px;">
</p>
