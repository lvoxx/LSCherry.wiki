# Default-Attribute-Fac

Reads a named factor attribute (with a fallback default).

**Menu:** `Add Shader > LSCherry > Utils > BNodes > Default Attribute: Fac`

<img src="assets\utils\bnodes\Default_Attribute_Fac.png" style="width:100%; border-radius:8px;">

## Inputs

| Input     | Type  | Default | Range          | Description                                               |
| --------- | ----- | ------- | -------------- | --------------------------------------------------------- |
| `Fac`     | Float | 0       | -10000 – 10000 | Blend factor (0 = first/original input, 1 = full effect). |
| `Default` | Float | 0       | -10000 – 10000 | Scalar value.                                             |

## Outputs

| Output    | Type  | Description                    |
| --------- | ----- | ----------------------------- |
| `Result`  | Float | Computed result of this node. |
| `Compare` | Float | Scalar value.                 |
