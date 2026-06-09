# Simple-Skin-Type-1

Procedural skin base, style 1 — a quick, all-in-one way to generate skin shading (blemishes, red spots, veins, moles, freckles, pores and skin bump) and the foundation for the `SST1:` detail set. The shader stream separators (`-- Blemishes --`, `-- Red Spots --`, …) group the inputs for each detail layer.

**Menu:** `Add Shader > LSCherry > Utils > Procedural > Simple Skin Type 1`

<img src="assets\utils\procedural\Simple_Skin_Type_1.png" style="width:100%; border-radius:8px;">

> [!WARNING]
> This node is a fast way to get skin shading, but it consumes a **very high amount of resources** because of its heavy use of Noise and Voronoi textures. On GPU compilation it may raise a **"Too many instructions"** error, leaving the material **purple**. For production, baking the result to textures — or using dedicated 3D-painting software — is strongly recommended.

## Inputs

| Input | Type | Default | Range | Description |
|---|---|---|---|---|
| `Skin Color` | Color (RGBA) | (0.95, 0.6191, 0.5205, 1) | — | Color value for this slot. |
| `UV` | Vector | (0, 0, 0) | -∞ – ∞ | UV texture coordinates used to sample maps for this node. |
| `-- Blemishes --` | Shader | — | — | Shader stream. |
| `Red Color` | Color (RGBA) | (0.9, 0.1926, 0.1357, 1) | — | Tint for the red lightmap/mask channel. |
| `Blue Color` | Color (RGBA) | (0.3673, 0.248, 0.9, 1) | — | Color value for this slot. |
| `Size` | Float | 1.1 | 0 – 100 | Size of the feature (dot, cell, highlight, …); larger values enlarge it. |
| `Strength` | Float | 1 | 0 – 100 | Overall intensity of the effect. |
| `-- Red Spots --` | Shader | — | — | Shader stream. |
| `Red Spots Red Color` | Color (RGBA) | (0.8, 0.1712, 0.1206, 1) | — | Color value for this slot. |
| `Scale` | Float | 1 | 0 – 100 | Scale of the pattern / texture — higher values tile it more densely. |
| `Strength` | Float | 1 | 0 – 100 | Overall intensity of the effect. |
| `-- Veins --` | Shader | — | — | Shader stream. |
| `Blue Color` | Color (RGBA) | (0.3557, 0.08279, 0.8, 1) | — | Color value for this slot. |
| `Scale` | Float | 1 | 0 – 100 | Scale of the pattern / texture — higher values tile it more densely. |
| `Mask Scale` | Float | 7 | 0 – 100 | Scale of this feature. |
| `Strength` | Float | 1 | 0 – 100 | Overall intensity of the effect. |
| `-- Moles --` | Shader | — | — | Shader stream. |
| `Red Color` | Color (RGBA) | (0.8, 0.3501, 0.2015, 1) | — | Tint for the red lightmap/mask channel. |
| `Scale` | Float | 75 | 0 – 1000 | Scale of the pattern / texture — higher values tile it more densely. |
| `Threadhold` | Integer | 0 | 0 – 1000 | Integer count. |
| `-- Freckles --` | Shader | — | — | Shader stream. |
| `Factor` | Float | 0 | 0–1 (factor) | Blend factor (0 = first/original input, 1 = full effect). |
| `Red Color` | Color (RGBA) | (0.8, 0.3501, 0.2015, 1) | — | Tint for the red lightmap/mask channel. |
| `Intensity` | Float | 0.5 | 0–1 (factor) | Scalar value. |
| `Scale` | Float | 1 | 0 – 1000 | Scale of the pattern / texture — higher values tile it more densely. |
| `Scale Small` | Float | 2000 | 0 – 1000 | Scale of this feature. |
| `Scale Big` | Float | 1100 | 0 – 1000 | Scale of this feature. |
| `-- Pores --` | Shader | — | — | Shader stream. |
| `Factor` | Float | 0 | 0–1 (factor) | Blend factor (0 = first/original input, 1 = full effect). |
| `Scale` | Float | 1.5 | 0 – 1000 | Scale of the pattern / texture — higher values tile it more densely. |
| `Dirt Color` | Color (RGBA) | (0.05, 0.01832, 0.005012, 1) | — | Color value for this slot. |
| `Dirt Strength` | Float | 0.25 | 0 – 1 | Intensity of this contribution. |
| `-- Skin Bump --` | Shader | — | — | Shader stream. |
| `Goose Bumps` | Float | 0 | 0–1 (factor) | Scalar value. |
| `Details` | Float | 0.3 | 0–1 (factor) | Scalar value. |
| `Skin Scale` | Float | 9 | 0 – 1000 | Scale of this feature. |
| `Noise Scale` | Float | 50 | 0 – 1000 | Scale of this feature. |

## Outputs

| Output | Type | Description |
|---|---|---|
| `Color` | Color (RGBA) | Color input/output for this operation. |
| `Normal` | Vector | Surface normal vector. Leave unconnected to use the geometry normal, or feed a normal map. |

## Example

<img src="assets\utils\procedural\Simple_Skin_Type_1_Example.png" style="width:100%; border-radius:8px;">
