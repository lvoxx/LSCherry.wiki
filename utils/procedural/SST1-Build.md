# SST1-Build

Skin detail: assembles the selected `SST1:` detail layers into the final skin color. It closes the chain opened by **SST1: Builder**.

**Menu:** `Add Shader > LSCherry > Utils > Procedural > SST1: Build`

<img src="assets\utils\procedural\SST1_Build.png" style="width:100%; border-radius:8px;">

> [!NOTE]
> All `SST1:` nodes belong to the same skin-builder group and therefore share a single example. The intended flow is **SST1: Builder → detail nodes → SST1: Build**.

## Inputs

| Input | Type | Default | Range | Description |
|---|---|---|---|---|
| `Color` | Color (RGBA) | (0.8, 0.8, 0.8, 1) | — | Color input/output for this operation. |

## Outputs

| Output | Type | Description |
|---|---|---|
| `Color` | Color (RGBA) | Color input/output for this operation. |

## Example

<img src="assets\utils\procedural\SST1_Example.png" style="width:100%; border-radius:8px;">
