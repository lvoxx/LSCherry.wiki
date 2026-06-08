# Add-Fake-Bright-Color

Injects an artificial bright tint into lit areas to fake bounce/rim warmth.

**Menu:** `Add Shader > LSCherry > Combiner > Add Fake Bright Color`

> [!TIP]
> Drive `Bright Mask` from a light-area mask (e.g. [Get Light Area](Get-Light-Area)) so the `Bright Color` only lands on the lit regions, then dial it in with `Factor`.

<img src="assets\combiner\Add_Fake_Bright_Color.png" style="width:100%; border-radius:8px;">

## Inputs

| Input            | Type         | Default      | Range        | Description                                                            |
| ---------------- | ------------ | ------------ | ------------ | --------------------------------------------------------------------- |
| `Original Color` | Color (RGBA) | (1, 1, 1, 1) | —            | The unmodified input color, passed through for reference or re-mixing. |
| `Factor`         | Float        | 0            | 0–1 (factor) | Blend factor (0 = first/original input, 1 = full effect).             |
| `Bright Mask`    | Float        | 0            | 0–1 (factor) | Mask isolating a region (0–1).                                        |
| `Bright Color`   | Color (RGBA) | (1, 1, 1, 1) | —            | Color injected into the brightest / lit area.                         |

## Outputs

| Output  | Type         | Description                            |
| ------- | ------------ | -------------------------------------- |
| `Color` | Color (RGBA) | Color input/output for this operation. |

## Example

<img src="assets\combiner\Add_Fake_Bright_Color_Example.png" style="width:100%; border-radius:8px;">
