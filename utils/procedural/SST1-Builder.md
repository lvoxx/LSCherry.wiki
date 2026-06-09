# SST1-Builder

Skin detail: the builder / entry point for the `SST1:` skin system. It opens the `Builder` bundle (and passes the `UV`) that the other `SST1:` detail nodes plug into, layer by layer, before **SST1: Build** resolves it.

**Menu:** `Add Shader > LSCherry > Utils > Procedural > SST1: Builder`

<img src="assets\utils\procedural\SST1_Builder.png" style="width:100%; border-radius:8px;">

> [!NOTE]
> All `SST1:` nodes belong to the same skin-builder group and therefore share a single example. The intended flow is **SST1: Builder → detail nodes → SST1: Build**.

## Inputs

| Input | Type | Default | Range | Description |
|---|---|---|---|---|
| `Skin Color` | Color (RGBA) | (1, 1, 1, 1) | — | Color value for this slot. |
| `UV` | Vector | (0, 0, 0) | -∞ – ∞ | UV texture coordinates used to sample maps for this node. |

## Outputs

| Output | Type | Description |
|---|---|---|
| `Builder` | Color (RGBA) | Aggregated build bundle passed between starter/builder nodes. |
| `UV` | Vector | UV texture coordinates used to sample maps for this node. |

## Example

<img src="assets\utils\procedural\SST1_Example.png" style="width:100%; border-radius:8px;">
