# SST1-Moles

Skin detail: procedural moles. A layer node in the `SST1:` skin system — it scatters moles into the `Builder` bundle and passes it on.

**Menu:** `Add Shader > LSCherry > Utils > Procedural > SST1: Moles`

<img src="assets\utils\procedural\SST1_Moles.png" style="width:100%; border-radius:8px;">

> [!NOTE]
> All `SST1:` nodes belong to the same skin-builder group and therefore share a single example. The intended flow is **SST1: Builder → detail nodes → SST1: Build**.

## Inputs

| Input | Type | Default | Range | Description |
|---|---|---|---|---|
| `Builder` | Color (RGBA) | (1, 1, 1, 1) | — | Aggregated build bundle passed between starter/builder nodes. |
| `Red Color` | Color (RGBA) | (0.8, 0.3501, 0.2015, 1) | — | Tint for the red lightmap/mask channel. |
| `Scale` | Float | 75 | 0 – 1000 | Scale of the pattern / texture — higher values tile it more densely. |
| `Threadhold` | Integer | 0 | 0 – 1000 | Integer count. |
| `UV` | Vector | (0, 0, 0) | -∞ – ∞ | UV texture coordinates used to sample maps for this node. |

## Outputs

| Output | Type | Description |
|---|---|---|
| `Builder` | Color (RGBA) | Aggregated build bundle passed between starter/builder nodes. |
| `UV` | Vector | UV texture coordinates used to sample maps for this node. |

## Example

<img src="assets\utils\procedural\SST1_Example.png" style="width:100%; border-radius:8px;">
