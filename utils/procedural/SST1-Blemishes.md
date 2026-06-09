# SST1-Blemishes

Skin detail: procedural blemishes. A layer node in the `SST1:` skin system — it adds blemishes to the `Builder` bundle and passes it on.

**Menu:** `Add Shader > LSCherry > Utils > Procedural > SST1: Blemishes`

<img src="assets\utils\procedural\SST1_Blemishes.png" style="width:100%; border-radius:8px;">

> [!NOTE]
> All `SST1:` nodes belong to the same skin-builder group and therefore share a single example. The intended flow is **SST1: Builder → detail nodes → SST1: Build**.

## Inputs

| Input | Type | Default | Range | Description |
|---|---|---|---|---|
| `Builder` | Color (RGBA) | (1, 1, 1, 1) | — | Aggregated build bundle passed between starter/builder nodes. |
| `Red Color` | Color (RGBA) | (0.9, 0.1926, 0.1357, 1) | — | Tint for the red lightmap/mask channel. |
| `Blue Color` | Color (RGBA) | (0.3673, 0.248, 0.9, 1) | — | Color value for this slot. |
| `Size` | Float | 1.1 | 0 – 100 | Size of the feature (dot, cell, highlight, …); larger values enlarge it. |
| `Strength` | Float | 1 | 0 – 100 | Overall intensity of the effect. |
| `UV` | Vector | (0, 0, 0) | -∞ – ∞ | UV texture coordinates used to sample maps for this node. |

## Outputs

| Output | Type | Description |
|---|---|---|
| `Builder` | Color (RGBA) | Aggregated build bundle passed between starter/builder nodes. |
| `UV` | Vector | UV texture coordinates used to sample maps for this node. |

## Example

<img src="assets\utils\procedural\SST1_Example.png" style="width:100%; border-radius:8px;">
