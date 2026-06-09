# SST1-Freckles

Skin detail: procedural freckles. A layer node in the `SST1:` skin system — it adds freckles to the `Builder` bundle and passes it on.

**Menu:** `Add Shader > LSCherry > Utils > Procedural > SST1: Freckles`

<img src="assets\utils\procedural\SST1_Freckles.png" style="width:100%; border-radius:8px;">

> [!NOTE]
> All `SST1:` nodes belong to the same skin-builder group and therefore share a single example. The intended flow is **SST1: Builder → detail nodes → SST1: Build**.

## Inputs

| Input | Type | Default | Range | Description |
|---|---|---|---|---|
| `Builder` | Color (RGBA) | (1, 1, 1, 1) | — | Aggregated build bundle passed between starter/builder nodes. |
| `Factor` | Float | 1 | 0–1 (factor) | Blend factor (0 = first/original input, 1 = full effect). |
| `Red Color` | Color (RGBA) | (0.8, 0.3501, 0.2015, 1) | — | Tint for the red lightmap/mask channel. |
| `Intensity` | Float | 0.5 | 0–1 (factor) | Scalar value. |
| `Scale` | Float | 1 | 0 – 1000 | Scale of the pattern / texture — higher values tile it more densely. |
| `Scale Small` | Float | 2000 | 0 – 1000 | Scale of this feature. |
| `Scale Big` | Float | 1100 | 0 – 1000 | Scale of this feature. |
| `UV` | Vector | (0, 0, 0) | -∞ – ∞ | UV texture coordinates used to sample maps for this node. |

## Outputs

| Output | Type | Description |
|---|---|---|
| `Builder` | Color (RGBA) | Aggregated build bundle passed between starter/builder nodes. |
| `UV` | Vector | UV texture coordinates used to sample maps for this node. |

## Example

<img src="assets\utils\procedural\SST1_Example.png" style="width:100%; border-radius:8px;">
