# Simple-Pantyhose-Type-2

Procedural pantyhose pattern, style 2. Adds an optional dot weave and a separate highlight color, and outputs a normal so the weave reads as relief.

**Menu:** `Add Shader > LSCherry > Utils > Procedural > Simple Pantyhose Type 2`

<img src="assets\utils\procedural\Simple_Pantyhose_Type_2.png" style="width:100%; border-radius:8px;">

> [!WARNING]
> The Simple Pantyhose nodes are **resource-intensive**. For production it is recommended to use a pre-made matcap pattern or an existing normal map instead.

## Inputs

| Input | Type | Default | Range | Description |
|---|---|---|---|---|
| `Enable Dot` | Boolean | Off | — | Toggle for this option. |
| `UV` | Vector | (0, 0, 0) | -∞ – ∞ | UV texture coordinates used to sample maps for this node. |
| `Color` | Color (RGBA) | (0.6858, 0.6858, 0.6858, 1) | — | Color input/output for this operation. |
| `Highlight Color` | Color (RGBA) | (1, 0.6242, 0.5514, 1) | — | Color value for this slot. |
| `Size` | Float | 8 | 1 – 100 | Size of the feature (dot, cell, highlight, …); larger values enlarge it. |
| `Roughness` | Float | 0.2 | 0–1 (factor) | Microsurface roughness — lower is sharper/glossier, higher is more diffuse. |

## Outputs

| Output | Type | Description |
|---|---|---|
| `Color` | Color (RGBA) | Color input/output for this operation. |
| `Pattern` | Float | Pattern color/mask multiplied into the surface (connect a Plugin pattern node here). |
| `Normal` | Vector | Surface normal vector. Leave unconnected to use the geometry normal, or feed a normal map. |

## Example

<img src="assets\utils\procedural\Simple_Pantyhose_Type_2_Example.png" style="width:100%; border-radius:8px;">
