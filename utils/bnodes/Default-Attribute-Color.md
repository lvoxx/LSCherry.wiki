# Default-Attribute-Color

Reads a named color attribute (with a fallback default).

**Menu:** `Add Shader > LSCherry > Utils > BNodes > Default Attribute: Color`

<img src="assets\utils\bnodes\Default_Attribute_Color.png" style="width:100%; border-radius:8px;">

## Inputs

| Input     | Type         | Default      | Range | Description                            |
| --------- | ------------ | ------------ | ----- | -------------------------------------- |
| `Color`   | Color (RGBA) | (0, 0, 0, 1) | —     | Color input/output for this operation. |
| `Default` | Color (RGBA) | (1, 1, 1, 1) | —     | Color value.                           |

## Outputs

| Output    | Type         | Description                   |
| --------- | ------------ | ----------------------------- |
| `Result`  | Color (RGBA) | Computed result of this node. |
| `Compare` | Float        | Scalar value.                 |
