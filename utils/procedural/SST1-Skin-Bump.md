# SST1-Skin-Bump

Skin detail: procedural skin bump / normal detail. It turns the pore pattern (plus optional goose bumps and fine noise) into a surface normal for tactile skin relief.

**Menu:** `Add Shader > LSCherry > Utils > Procedural > SST1: Skin Bump`

<img src="assets\utils\procedural\SST1_Skin_Bump.png" style="width:100%; border-radius:8px;">

> [!NOTE]
> All `SST1:` nodes belong to the same skin-builder group and therefore share a single example. The intended flow is **SST1: Builder → detail nodes → SST1: Build**. Feed `Pores (require)` from an **SST1: Pores** node, and route the `Normal` output into the shader's normal input.

## Inputs

| Input | Type | Default | Range | Description |
|---|---|---|---|---|
| `Pores (require)` | Color (RGBA) | (0, 0, 0, 1) | — | Color value. |
| `Goose Bumps` | Float | 0 | 0–1 (factor) | Scalar value. |
| `Details` | Float | 0.3 | 0–1 (factor) | Scalar value. |
| `Skin Scale` | Float | 9 | 0 – 1000 | Scale of this feature. |
| `Noise Scale` | Float | 50 | 0 – 1000 | Scale of this feature. |
| `UV` | Vector | (0, 0, 0) | -∞ – ∞ | UV texture coordinates used to sample maps for this node. |

## Outputs

| Output | Type | Description |
|---|---|---|
| `Normal` | Vector | Surface normal vector. Leave unconnected to use the geometry normal, or feed a normal map. |

## Example

<img src="assets\utils\procedural\SST1_Example.png" style="width:100%; border-radius:8px;">
