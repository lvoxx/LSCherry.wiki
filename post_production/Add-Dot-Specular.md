# Add-Dot-Specular

Layers a halftone dot specular onto a finished shader.

**Menu:** `Add Shader > LSCherry > Post Production > Add Dot Specular`

> [!NOTE]
> Apply after the main shader. Feeds the flat `Combined` color through and adds a comic-style dotted highlight on top.

<img src="assets\post_production\Add_Dot_Specular.png" style="width:100%; border-radius:8px;">

## Inputs

| Input       | Type         | Default      | Range        | Description                                                                                     |
| ----------- | ------------ | ------------ | ------------ | ----------------------------------------------------------------------------------------------- |
| `Factor`    | Float        | 1            | 0–1 (factor) | Blend factor (0 = first/original input, 1 = full effect).                                       |
| `Combined`  | Color (RGBA) | (0, 0, 0, 1) | —            | Flat combined color (all shading baked into RGB), ready for compositing or further color work.  |
| `Color`     | Color (RGBA) | (1, 1, 1, 1) | —            | Color input/output for this operation.                                                          |
| `Roughness` | Float        | 0.1          | 0–1 (factor) | Microsurface roughness — lower is sharper/glossier, higher is more diffuse.                     |
| `Normal`    | Vector       | (0, 0, 0)    | -∞ – ∞       | Surface normal vector. Leave unconnected to use the geometry normal, or feed a normal map.      |

## Outputs

| Output     | Type         | Description                                                                                     |
| ---------- | ------------ | ----------------------------------------------------------------------------------------------- |
| `Combined` | Color (RGBA) | Flat combined color (all shading baked into RGB), ready for compositing or further color work.  |
