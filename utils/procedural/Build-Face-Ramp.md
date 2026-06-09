# Build-Face-Ramp

Builds the face-shadow ramp from a face map. It reads the face value and face SDF map, then outputs a custom ramp color that overrides the built-in toon ramp for the face.

**Menu:** `Add Shader > LSCherry > Utils > Procedural > Build Face Ramp`

<img src="assets\utils\procedural\Build_Face_Ramp.png" style="width:100%; border-radius:8px;">

> [!TIP]
> **Face Ramp Builder** and **Build Face Ramp** are designed to be used together, following the flow: **Builder → SDF Texture → Build**.

> [!NOTE]
> **Face Ramp vs. Face Normal** — *Face Ramp* adjusts the ramp of the main shading (driven from the core or dot product) and does **not** affect lighting coming from the world (in *Light Sources* mode). *Face Normal* instead modifies the face normals, so it affects **both** light sources and world lighting.

## Inputs

| Input | Type | Default | Range | Description |
|---|---|---|---|---|
| `Face Value` | Float | 0.5 | -10000 – 10000 | Face-shadow ramp coordinate, typically driven by the light direction vs. the face. |
| `Face Map` | Float | 0.5 | -10000 – 10000 | Face SDF / ramp map used to drive soft anime face shadows. |

## Outputs

| Output | Type | Description |
|---|---|---|
| `Custom Ramp` | Color (RGBA) | User-supplied ramp color that overrides the built-in toon ramp. |

## Example

A direct comparison of the two mechanisms — **Face Ramp** (left) reshapes the main shading ramp, while **Face Normal** (right) rewrites the face normals:

<p align="center">
  <img src="assets\utils\procedural\Face_Ramp_Example.png" style="width:49%; border-radius:8px;">
  <img src="assets\utils\procedural\Face_Normal_Example.png" style="width:49%; border-radius:8px;">
</p>
