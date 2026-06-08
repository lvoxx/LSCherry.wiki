# Add-Highlight-From-Spheremap

Highlight sampled from a sphere/matcap map (view-locked specular).

**Menu:** `Add Shader > LSCherry > Post Production > Add HightLight From SphereMap`

> [!NOTE]
> The highlight is view-locked — it follows the camera like a matcap. Use it for stable, art-directed glints that don't depend on scene lighting.

<img src="assets\post_production\Add_Highlight_From_Spheremap.png" style="width:100%; border-radius:8px;">

## Inputs

| Input       | Type         | Default            | Range        | Description                                                                                    |
| ----------- | ------------ | ------------------ | ------------ | ---------------------------------------------------------------------------------------------- |
| `Fac`       | Float        | 1                  | 0–1 (factor) | Blend factor (0 = first/original input, 1 = full effect).                                      |
| `Combined`  | Color (RGBA) | (0.5, 0.5, 0.5, 1) | —            | Flat combined color (all shading baked into RGB), ready for compositing or further color work. |
| `SphereMap` | Float        | 0                  | -∞ – ∞       | Scalar value.                                                                                  |
| `Color`     | Color (RGBA) | (1, 1, 1, 1)       | —            | Color input/output for this operation.                                                         |

## Outputs

| Output     | Type         | Description                                                                                    |
| ---------- | ------------ | ---------------------------------------------------------------------------------------------- |
| `Combined` | Color (RGBA) | Flat combined color (all shading baked into RGB), ready for compositing or further color work. |
| `Result`   | Color (RGBA) | Computed result of this node.                                                                  |
