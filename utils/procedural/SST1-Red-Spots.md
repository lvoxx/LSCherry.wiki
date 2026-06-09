# SST1-Red-Spots

Skin detail: procedural red spots / irritation. A layer node in the `SST1:` skin system — it adds reddened patches to the `Builder` bundle and passes it on.

**Menu:** `Add Shader > LSCherry > Utils > Procedural > SST1: Red Spots`

<img src="assets\utils\procedural\SST1_Red_Spots.png" style="width:100%; border-radius:8px;">

> [!NOTE]
> All `SST1:` nodes belong to the same skin-builder group and therefore share a single example. The intended flow is **SST1: Builder → detail nodes → SST1: Build**.

## Inputs

| Input | Type | Default | Range | Description |
|---|---|---|---|---|
| `Builder` | Color (RGBA) | (1, 1, 1, 1) | — | Aggregated build bundle passed between starter/builder nodes. |
| `Red Color` | Color (RGBA) | (0.8, 0.1712, 0.1206, 1) | — | Tint for the red lightmap/mask channel. |
| `Scale` | Float | 1 | 0 – 100 | Scale of the pattern / texture — higher values tile it more densely. |
| `Strength` | Float | 1 | 0 – 100 | Overall intensity of the effect. |
| `UV` | Vector | (0, 0, 0) | -∞ – ∞ | UV texture coordinates used to sample maps for this node. |

## Outputs

| Output | Type | Description |
|---|---|---|
| `Builder` | Color (RGBA) | Aggregated build bundle passed between starter/builder nodes. |
| `UV` | Vector | UV texture coordinates used to sample maps for this node. |

## Example

<img src="assets\utils\procedural\SST1_Example.png" style="width:100%; border-radius:8px;">
