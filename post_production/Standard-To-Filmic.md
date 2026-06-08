# Standard-To-Filmic

Converts a Standard-view color into a Filmic/AgX-friendly one.

**Menu:** `Add Shader > LSCherry > Post Production > Standard To Filmic`

> [!NOTE]
> Apply as the final tone-mapping pass so colors authored under the Standard view transform hold up once the render uses Filmic/AgX. See `Quick To Filmic` for a faster approximation.

<img src="assets\post_production\Standard_To_Filmic.png" style="width:100%; border-radius:8px;">

## Inputs

| Input      | Type         | Default      | Range | Description                                                                                     |
| ---------- | ------------ | ------------ | ----- | ----------------------------------------------------------------------------------------------- |
| `Combined` | Color (RGBA) | (1, 1, 1, 1) | —     | Flat combined color (all shading baked into RGB), ready for compositing or further color work.  |

## Outputs

| Output     | Type         | Description                                                                                     |
| ---------- | ------------ | ----------------------------------------------------------------------------------------------- |
| `Combined` | Color (RGBA) | Flat combined color (all shading baked into RGB), ready for compositing or further color work.  |
