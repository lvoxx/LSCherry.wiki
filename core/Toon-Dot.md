# Toon-Dot

Full halftone dot effect with size, density and threshold control.

**Menu:** `Add Shader > LSCherry > Core > Toon Dot`

> [!IMPORTANT]  
> The object modifier must has Core.LSCherryProvider geometry node. Connect a Sun object to Main Light Dot socket in Core.LSCherryProvider, then feed Main Light Vector into the `Light Dir` socket.

<img src="assets\core\Toon_Dot.png" style="width:100%; border-radius:8px;">

## Inputs

| Input                | Type    | Default   | Range        | Description                                                                                |
| -------------------- | ------- | --------- | ------------ | ------------------------------------------------------------------------------------------ |
| `Invert MLight`      | Boolean | Off       | —            | Toggle for this option.                                                                    |
| `Light Dir`          | Vector  | (0, 0, 0) | -∞ – ∞       | Vector value.                                                                              |
| `Mix Light and View` | Float   | 0         | 0–1 (factor) | Scalar value.                                                                              |
| `Normal`             | Vector  | (0, 0, 0) | -∞ – ∞       | Surface normal vector. Leave unconnected to use the geometry normal, or feed a normal map. |

## Outputs

| Output              | Type    | Description             |
| ------------------- | ------- | ----------------------- |
| `NdotV`             | Float   | Scalar value.           |
| `NdotL`             | Float   | Scalar value.           |
| `VcrsNcrsL`         | Float   | Scalar value.           |
| `Mix L and V`       | Float   | Scalar value.           |
| `Main Light Vector` | Vector  | Vector value.           |
| `Face To X`         | Boolean | Toggle for this option. |
| `Face To Y`         | Boolean | Toggle for this option. |

## Example

#### NdotV Output

Object Normal dot View

<img src="assets\core\Toon_Dot_NdotV.png" style="width:100%; border-radius:8px;">

#### NdotL Output

Object Normal dot Light

<img src="assets\core\Toon_Dot_NdotL.png" style="width:100%; border-radius:8px;">

#### VcrsNcrsL Output

View cross (Normal cross Light)

<img src="assets\core\Toon_Dot_VcrsNcrsL.png" style="width:100%; border-radius:8px;">

#### Mix L and V Output

Mix Light and View

<img src="assets\core\Toon_Dot_MixLandV.png" style="width:100%; border-radius:8px;">

#### Main Light Vector Output

Main light direction vector

<img src="assets\core\Toon_Dot_MainLightVector.png" style="width:100%; border-radius:8px;">

#### Face to global X axis Output

Light vector faces to X axis

<img src="assets\core\Toon_Dot_Face2X.png" style="width:100%; border-radius:8px;">

#### Face to global Y axis Output

Light vector faces to Y axis

<img src="assets\core\Toon_Dot_Face2Y.png" style="width:100%; border-radius:8px;">
