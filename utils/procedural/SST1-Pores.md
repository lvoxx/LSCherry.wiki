# SST1-Pores

Skin detail: procedural pores. Generates the pore pattern that **SST1: Pores Dirt** and **SST1: Skin Bump** consume downstream.

**Menu:** `Add Shader > LSCherry > Utils > Procedural > SST1: Pores`

<img src="assets\utils\procedural\SST1_Pores.png" style="width:100%; border-radius:8px;">

> [!NOTE]
> All `SST1:` nodes belong to the same skin-builder group and therefore share a single example. The intended flow is **SST1: Builder → detail nodes → SST1: Build**.

## Inputs

| Input | Type | Default | Range | Description |
|---|---|---|---|---|
| `Factor` | Float | 0 | 0–1 (factor) | Blend factor (0 = first/original input, 1 = full effect). |
| `Scale` | Float | 1.5 | 0 – 1000 | Scale of the pattern / texture — higher values tile it more densely. |
| `UV` | Vector | (0, 0, 0) | -∞ – ∞ | UV texture coordinates used to sample maps for this node. |

## Outputs

| Output | Type | Description |
|---|---|---|
| `Pores` | Color (RGBA) | Color value. |
| `UV` | Vector | UV texture coordinates used to sample maps for this node. |

## Example

<img src="assets\utils\procedural\SST1_Example.png" style="width:100%; border-radius:8px;">
