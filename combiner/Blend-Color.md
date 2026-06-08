# Blend-Color

General two-color blend with a factor — the workhorse mixer.

**Menu:** `Add Shader > LSCherry > Combiner > Blend Color`

> [!NOTE]
> Mixes `Base Color` toward `Outer Color` by `Mix`. The everyday color blender for layering tints onto a toon result.

<img src="assets\combiner\Blend_Color.png" style="width:100%; border-radius:8px;">

## Inputs

| Input         | Type         | Default      | Range        | Description                                         |
| ------------- | ------------ | ------------ | ------------ | --------------------------------------------------- |
| `Mix`         | Float        | 1            | 0–1 (factor) | Scalar value.                                       |
| `Base Color`  | Color (RGBA) | (1, 1, 1, 1) | —            | The surface's lit (fully-illuminated) albedo color. |
| `Outer Color` | Color (RGBA) | (1, 1, 1, 1) | —            | Color value for this slot.                          |

## Outputs

| Output        | Type         | Description                |
| ------------- | ------------ | -------------------------- |
| `Blend Color` | Color (RGBA) | Color value for this slot. |
