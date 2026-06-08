# Use-Override

Chooses between a value and an override when the override is enabled.

**Menu:** `Add Shader > LSCherry > Utils > BNodes > ? Use Override`

<img src="assets\utils\bnodes\Use_Override.png" style="width:100%; border-radius:8px;">

## Inputs

| Input            | Type         | Default            | Range | Description                            |
| ---------------- | ------------ | ------------------ | ----- | -------------------------------------- |
| `Condition`      | Float        | 0                  | 0 – 1 | Scalar value.                          |
| `Color`          | Color (RGBA) | (0.5, 0.5, 0.5, 1) | —     | Color input/output for this operation. |
| `Override Color` | Color (RGBA) | (0, 0, 0, 1)       | —     | Color value for this slot.             |

## Outputs

| Output  | Type         | Description                            |
| ------- | ------------ | -------------------------------------- |
| `Color` | Color (RGBA) | Color input/output for this operation. |
