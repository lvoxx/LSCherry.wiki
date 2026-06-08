# Inverted-Toon-Dot

Halftone dot pattern placed in the lit areas instead of the shadows.

**Menu:** `Add Shader > LSCherry > Core > Inverted Toon Dot`

> [!IMPORTANT]  
> The object modifier must has Core.LSCherryProvider geometry node. Connect A Sun object to Back Light Dot socket in Core.LSCherryProvider.

<img src="assets\core\Inverted_Toon_Dot.png" style="width:100%; border-radius:8px;">

## Inputs

| Input                | Type   | Default   | Range        | Description                                                                                |
| -------------------- | ------ | --------- | ------------ | ------------------------------------------------------------------------------------------ |
| `Light Dir`          | Vector | (0, 0, 0) | -∞ – ∞       | Vector value.                                                                              |
| `Mix Light and View` | Float  | 0         | 0–1 (factor) | Scalar value.                                                                              |
| `Normal`             | Vector | (0, 0, 0) | -∞ – ∞       | Surface normal vector. Leave unconnected to use the geometry normal, or feed a normal map. |

## Outputs

| Output                  | Type   | Description   |
| ----------------------- | ------ | ------------- |
| `NdotV`                 | Float  | Scalar value. |
| `NdotInvL`              | Float  | Scalar value. |
| `Mix InvL and V`        | Float  | Scalar value. |
| `Main Inv Light Vector` | Vector | Vector value. |
| `Face To X`             | Float  | Scalar value. |
| `Face To Y`             | Float  | Scalar value. |

## Example

#### NdotV Output

Object Normal dot View

<img src="assets\core\Inverted_Toon_Dot_NdotV.png" style="width:100%; border-radius:8px;">

#### NdotInvL Output

Object Normal dot Invert Light

<img src="assets\core\Inverted_Toon_Dot_NdotInvL.png.png" style="width:100%; border-radius:8px;">

#### MixInvLandV Output

Mix Invert Light and View

<img src="assets\core\Inverted_Toon_Dot_MixInvLandV.png" style="width:100%; border-radius:8px;">

#### InvL Output

Invert Light (Sun vector always point to 0,0,-1)

<img src="assets\core\Inverted_Toon_InvL.png" style="width:100%; border-radius:8px;">

#### Face to global X axis Output

Vector (0,0,-1) faces to X axis

<img src="assets\core\Inverted_Toon_Dot_Face2X.png" style="width:100%; border-radius:8px;">

#### Face to global Y axis Output

Vector (0,0,-1) faces to Y axis

<img src="assets\core\Inverted_Toon_Dot_Face2Y.png" style="width:100%; border-radius:8px;">
