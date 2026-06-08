# Add-Fake-Shadow-Color

Injects an artificial tint into shadow areas for richer, art-directed shadows.

**Menu:** `Add Shader > LSCherry > Combiner > Add Fake Shadow Color`

> [!TIP]
> Drive `Shadow Mask` from a shadow/shading mask so the `Shadow Color` only lands in the shaded band, then dial it in with `Factor`.

<img src="assets\combiner\Add_Fake_Shadow_Color.png" style="width:100%; border-radius:8px;">

## Inputs

| Input            | Type         | Default      | Range        | Description                                                            |
| ---------------- | ------------ | ------------ | ------------ | --------------------------------------------------------------------- |
| `Original Color` | Color (RGBA) | (1, 1, 1, 1) | —            | The unmodified input color, passed through for reference or re-mixing. |
| `Factor`         | Float        | 0            | 0–1 (factor) | Blend factor (0 = first/original input, 1 = full effect).             |
| `Shadow Mask`    | Float        | 0            | 0–1 (factor) | Mask isolating the shaded region (1 in shadow, 0 in light).           |
| `Shadow Color`   | Color (RGBA) | (1, 1, 1, 1) | —            | Color used in the shadow / shaded band of the toon step.              |

## Outputs

| Output  | Type         | Description                            |
| ------- | ------------ | -------------------------------------- |
| `Color` | Color (RGBA) | Color input/output for this operation. |

## Example

<img src="assets\combiner\Add_Fake_Shadow_Color_Example.png" style="width:100%; border-radius:8px;">
