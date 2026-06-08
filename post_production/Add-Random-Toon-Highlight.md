# Add-Random-Toon-Highlight

Randomised toon highlight for break-up/variation across a surface.

**Menu:** `Add Shader > LSCherry > Post Production > Add Random Toon Highlight`

> [!TIP]
> Change `Seed` to roll a different random highlight layout — useful for breaking up repetition across many objects sharing the material.

<img src="assets\post_production\Add_Random_Toon_Highlight.png" style="width:100%; border-radius:8px;">

## Inputs

| Input      | Type         | Default      | Range        | Description                                                                                     |
| ---------- | ------------ | ------------ | ------------ | ----------------------------------------------------------------------------------------------- |
| `Fac`      | Float        | 1            | 0–1 (factor) | Blend factor (0 = first/original input, 1 = full effect).                                       |
| `Combined` | Color (RGBA) | (0, 0, 0, 1) | —            | Flat combined color (all shading baked into RGB), ready for compositing or further color work.  |
| `Shading`  | Float        | 1            | 0–1 (factor) | Incoming shading/lighting term used by this node.                                               |
| `Pattern`  | Color (RGBA) | (1, 1, 1, 1) | —            | Pattern color/mask multiplied into the surface (connect a Plugin pattern node here).            |
| `Size`     | Float        | 0.7          | 0 – 1        | Size of the feature (dot, cell, highlight, …); larger values enlarge it.                        |
| `Seed`     | Integer      | 0            | 0 – 100      | Random seed; change it to get a different variation of the procedural result.                   |
| `Normal`   | Vector       | (0, 0, 0)    | -∞ – ∞       | Surface normal vector. Leave unconnected to use the geometry normal, or feed a normal map.      |

## Outputs

| Output     | Type         | Description                                                                                     |
| ---------- | ------------ | ----------------------------------------------------------------------------------------------- |
| `Combined` | Color (RGBA) | Flat combined color (all shading baked into RGB), ready for compositing or further color work.  |
