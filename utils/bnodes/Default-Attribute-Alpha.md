# Default-Attribute-Alpha

Reads a named alpha attribute (with a fallback default).

**Menu:** `Add Shader > LSCherry > Utils > BNodes > Default Attribute: Alpha`

<img src="assets\utils\bnodes\Default_Attribute_Alpha.png" style="width:100%; border-radius:8px;">

## Inputs

| Input     | Type  | Default | Range          | Description                                        |
| --------- | ----- | ------- | -------------- | -------------------------------------------------- |
| `Alpha`   | Float | 0       | -10000 – 10000 | Opacity (0 = fully transparent, 1 = fully opaque). |
| `Default` | Float | 0       | -10000 – 10000 | Scalar value.                                      |

## Outputs

| Output    | Type  | Description                    |
| --------- | ----- | ----------------------------- |
| `Result`  | Float | Computed result of this node. |
| `Compare` | Float | Scalar value.                 |
