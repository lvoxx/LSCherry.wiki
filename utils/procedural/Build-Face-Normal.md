# Build-Face-Normal

Generates the corrected face normal for soft anime face shading. It reads the face value and face SDF map and outputs a reshaped surface normal that the lighting then evaluates.

**Menu:** `Add Shader > LSCherry > Utils > Procedural > Build Face Normal`

<img src="assets\utils\procedural\Build_Face_Normal.png" style="width:100%; border-radius:8px;">

> [!TIP]
> **Face Normal Builder** and **Build Face Normal** are designed to be used together, following the flow: **Builder → SDF Texture → Build**.

> [!NOTE]
> **Face Ramp vs. Face Normal** — *Face Ramp* adjusts the ramp of the main shading (driven from the core or dot product) and does **not** affect lighting coming from the world (in *Light Sources* mode). *Face Normal* instead modifies the face normals, so it affects **both** light sources and world lighting.

## Inputs

| Input | Type | Default | Range | Description |
|---|---|---|---|---|
| `Face Value` | Float | 0.5 | -10000 – 10000 | Face-shadow ramp coordinate, typically driven by the light direction vs. the face. |
| `Face Map` | Float | 0.5 | -10000 – 10000 | Face SDF / ramp map used to drive soft anime face shadows. |
| `Face To X` | Boolean | Off | — | Toggle for this option. |
| `Face To Y` | Boolean | Off | — | Toggle for this option. |

## Outputs

| Output | Type | Description |
|---|---|---|
| `Normal` | Vector | Surface normal vector. Leave unconnected to use the geometry normal, or feed a normal map. |

## Example

A direct comparison of the two mechanisms — **Face Ramp** (left) reshapes the main shading ramp, while **Face Normal** (right) rewrites the face normals:

<p align="center">
  <img src="assets\utils\procedural\Face_Ramp_Example.png" style="width:49%; border-radius:8px;">
  <img src="assets\utils\procedural\Face_Normal_Example.png" style="width:49%; border-radius:8px;">
</p>
