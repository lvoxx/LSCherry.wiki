# Specular-Dot

Specular rendered as a discrete halftone dot rather than a smooth highlight.

**Menu:** `Add Shader > LSCherry > Core > Specular Dot`

> [!IMPORTANT]  
> The object modifier must has Core.LSCherryProvider geometry node. Connect a Sun object to Main Light Dot socket in Core.LSCherryProvider, then feed Main Light Vector into the `Light Dir` socket.

<img src="assets\core\Specular_Dot.png" style="width:100%; border-radius:8px;">

## Inputs

| Input       | Type   | Default   | Range          | Description                                                                                |
| ----------- | ------ | --------- | -------------- | ------------------------------------------------------------------------------------------ |
| `Light Dir` | Vector | (0, 0, 0) | -10000 – 10000 | Vector value.                                                                              |
| `Normal`    | Vector | (0, 0, 0) | -∞ – ∞         | Surface normal vector. Leave unconnected to use the geometry normal, or feed a normal map. |

## Outputs

| Output     | Type  | Description   |
| ---------- | ----- | ------------- |
| `Specular` | Float | Scalar value. |

## Example

<img src="assets\core\Specular_Dot_Example.png" style="width:100%; border-radius:8px;">
