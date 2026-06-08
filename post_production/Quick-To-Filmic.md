# Quick-To-Filmic

Fast Standard→Filmic-style conversion of the result for final view.

**Menu:** `Add Shader > LSCherry > Post Production > Quick To Filmic`

> [!NOTE]
> A lighter-weight alternative to `Standard To Filmic` — apply at the very end of the chain to make a Standard-view result read correctly under a Filmic/AgX view transform.

<img src="assets\post_production\Quick_To_Filmic.png" style="width:100%; border-radius:8px;">

## Inputs

| Input      | Type         | Default      | Range | Description                                                                                     |
| ---------- | ------------ | ------------ | ----- | ----------------------------------------------------------------------------------------------- |
| `Combined` | Color (RGBA) | (1, 1, 1, 1) | —     | Flat combined color (all shading baked into RGB), ready for compositing or further color work.  |

## Outputs

| Output     | Type         | Description                                                                                     |
| ---------- | ------------ | ----------------------------------------------------------------------------------------------- |
| `Combined` | Color (RGBA) | Flat combined color (all shading baked into RGB), ready for compositing or further color work.  |
