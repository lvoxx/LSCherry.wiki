# Simple-Back-Toon-Dot

Dot toon effect applied to back-facing geometry only (inner shadow / translucency look).

**Menu:** `Add Shader > LSCherry > Core > Simple Back Toon Dot`

> [!IMPORTANT]  
> The object modifier must has Core.LSCherryProvider geometry node.

<img src="assets\core\Simple_Back_Toon_Dot.png" style="width:100%; border-radius:8px;">

## Inputs

| Input    | Type   | Default   | Range  | Description                                                                                |
| -------- | ------ | --------- | ------ | ------------------------------------------------------------------------------------------ |
| `Normal` | Vector | (0, 0, 0) | -∞ – ∞ | Surface normal vector. Leave unconnected to use the geometry normal, or feed a normal map. |

## Outputs

| Output  | Type  | Description   |
| ------- | ----- | ------------- |
| `NdotL` | Float | Scalar value. |

## Example

<img src="assets\core\Simple_Back_Toon_Dot_Example.png" style="width:100%; border-radius:8px;">
