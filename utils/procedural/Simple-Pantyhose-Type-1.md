# Simple-Pantyhose-Type-1

Procedural pantyhose pattern, style 1. It overlays a tights/mesh pattern onto a combined color stream.

**Menu:** `Add Shader > LSCherry > Utils > Procedural > Simple Pantyhose Type 1`

<img src="assets\utils\procedural\Simple_Pantyhose_Type_1.png" style="width:100%; border-radius:8px;">

> [!WARNING]
> The Simple Pantyhose nodes are **resource-intensive**. For production it is recommended to use a pre-made matcap pattern or an existing normal map instead.

## Inputs

| Input | Type | Default | Range | Description |
|---|---|---|---|---|
| `UV` | Vector | (0, 0, 0) | -∞ – ∞ | UV texture coordinates used to sample maps for this node. |
| `Combined` | Color (RGBA) | (1, 1, 1, 1) | — | Flat combined color (all shading baked into RGB), ready for compositing or further color work. |
| `Color` | Color (RGBA) | (0.5, 0.5, 0.5, 1) | — | Color input/output for this operation. |
| `Factor` | Float | 1 | 0–1 (factor) | Blend factor (0 = first/original input, 1 = full effect). |
| `Scale` | Float | 50 | 0 – 1000 | Scale of the pattern / texture — higher values tile it more densely. |

## Outputs

| Output | Type | Description |
|---|---|---|
| `Combined` | Color (RGBA) | Flat combined color (all shading baked into RGB), ready for compositing or further color work. |
| `Pattern` | Float | Pattern color/mask multiplied into the surface (connect a Plugin pattern node here). |

## Example

<img src="assets\utils\procedural\Simple_Pantyhose_Type_1_Example.png" style="width:100%; border-radius:8px;">
