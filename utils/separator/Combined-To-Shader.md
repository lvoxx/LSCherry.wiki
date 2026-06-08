# Combined-To-Shader

Converts a flat combined color back into a shader stream.

**Menu:** `Add Shader > LSCherry > Utils > Combined To Shader`

> [!NOTE]
> Takes a fully-baked combined color and re-emits it as a shader. The `To AgX` output is a parallel shader stream prepared for an AgX view transform.

<img src="assets\utils\separator\Combined_To_Shader.png" style="width:100%; border-radius:8px;">

## Inputs

| Input      | Type         | Default      | Range        | Description                                                                                     |
| ---------- | ------------ | ------------ | ------------ | ----------------------------------------------------------------------------------------------- |
| `Combined` | Color (RGBA) | (0, 0, 0, 1) | —            | Flat combined color (all shading baked into RGB), ready for compositing or further color work. |
| `Alpha`    | Float        | 1            | 0–1 (factor) | Opacity (0 = fully transparent, 1 = fully opaque).                                              |

## Outputs

| Output   | Type   | Description                                                                  |
| -------- | ------ | --------------------------------------------------------------------------- |
| `Shader` | Shader | Shader stream — connect the surface being processed (in) or pass it on (out). |
| `To AgX` | Shader | Shader stream.                                                              |

## Example

<img src="assets\utils\separator\Combined_To_Shader_Example.png" style="width:100%; border-radius:8px;">
