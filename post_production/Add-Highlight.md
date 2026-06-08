# Add-Highlight

Generic highlight pass added on top of the surface.

**Menu:** `Add Shader > LSCherry > Post Production > Add Highlight`

> [!TIP]
> Connect a Plugin pattern node to `Pattern` to shape where the highlight appears across the surface.

<img src="assets\post_production\Add_Highlight.png" style="width:100%; border-radius:8px;">

## Inputs

| Input      | Type         | Default            | Range        | Description                                                                                     |
| ---------- | ------------ | ------------------ | ------------ | ----------------------------------------------------------------------------------------------- |
| `Fac`      | Float        | 1                  | 0–1 (factor) | Blend factor (0 = first/original input, 1 = full effect).                                       |
| `Combined` | Color (RGBA) | (0.5, 0.5, 0.5, 1) | —            | Flat combined color (all shading baked into RGB), ready for compositing or further color work.  |
| `Shading`  | Float        | 1                  | 0 – 1        | Incoming shading/lighting term used by this node.                                               |
| `Color`    | Color (RGBA) | (1, 1, 1, 1)       | —            | Color input/output for this operation.                                                          |
| `Pattern`  | Color (RGBA) | (1, 1, 1, 1)       | —            | Pattern color/mask multiplied into the surface (connect a Plugin pattern node here).            |

## Outputs

| Output     | Type         | Description                                                                                     |
| ---------- | ------------ | ----------------------------------------------------------------------------------------------- |
| `Combined` | Color (RGBA) | Flat combined color (all shading baked into RGB), ready for compositing or further color work.  |
