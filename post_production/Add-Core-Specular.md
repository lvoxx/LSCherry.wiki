# Add-Core-Specular

Layers a core-style specular highlight onto a finished shader.

**Menu:** `Add Shader > LSCherry > Post Production > Add Core Specular`

> [!NOTE]
> Post Production nodes work on the flat `Combined` color of an already-shaded surface. Apply them after the main shader (e.g. after `Make Toon`), with specular/core passes first.

<img src="assets\post_production\Add_Core_Specular.png" style="width:100%; border-radius:8px;">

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
