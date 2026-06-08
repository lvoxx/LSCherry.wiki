# Toon-3S

Three-band toon (shallow / mid / deep shadow) with per-band color, scale and weight, plus a specular panel.

**Menu:** `Add Shader > LSCherry > Core > Toon3S`

> [!NOTE]
> Inputs are grouped into collapsible panels in the N-panel: **Shallow**, **Mid**, **Deep**, and **Spec**. Each shadow band has its own color, scale and weight so you can tune the three-step gradient independently.

> [!IMPORTANT]
> **Cycles only**, this is an expensive shader and can slow down render significantly.

<img src="assets\core\Toon_3S.png" style="width:100%; border-radius:8px;">

## Inputs

| Input            | Type         | Default            | Range        | Description                                                                                |
| ---------------- | ------------ | ------------------ | ------------ | ------------------------------------------------------------------------------------------ |
| `Base Color`     | Color (RGBA) | (0.8, 0.8, 0.8, 1) | —            | The surface's lit (fully-illuminated) albedo color.                                        |
| `Spec Color`     | Color (RGBA) | (0.8, 0.8, 0.8, 1) | —            | Color of the specular highlight.                                                           |
| `Normal`         | Vector       | (0, 0, 0)          | -∞ – ∞       | Surface normal vector. Leave unconnected to use the geometry normal, or feed a normal map. |
| `Shallow Color`  | Color (RGBA) | (0, 0, 0, 1)       | —            | Color value for this slot.                                                                 |
| `Shallow Scale`  | Float        | 0.05               | 0 – 1        | Scale of this feature.                                                                     |
| `Mid Color`      | Color (RGBA) | (0, 0, 0, 1)       | —            | Color value for this slot.                                                                 |
| `Mid Scale`      | Float        | 0.05               | 0 – 1        | Scale of this feature.                                                                     |
| `Mid Weight`     | Float        | 0.6                | 0–1 (factor) | Relative weight of this contribution.                                                      |
| `Deep Color`     | Color (RGBA) | (0, 0, 0, 1)       | —            | Color value for this slot.                                                                 |
| `Deep Scale`     | Float        | 0.05               | 0 – 1        | Scale of this feature.                                                                     |
| `Deep Weight`    | Float        | 0.4                | 0–1 (factor) | Relative weight of this contribution.                                                      |
| `Spec Tint`      | Float        | 0.1                | 0–1 (factor) | Scalar value.                                                                              |
| `Spec Roughness` | Float        | 0.5                | 0–1 (factor) | Surface roughness for this term.                                                           |
| `Oil Spec`       | Float        | 0.5                | 0–1 (factor) | Scalar value.                                                                              |
| `Oil Roughness`  | Float        | 0.5                | 0–1 (factor) | Surface roughness for this term.                                                           |

## Outputs

| Output   | Type   | Description                                                                   |
| -------- | ------ | ----------------------------------------------------------------------------- |
| `Shader` | Shader | Shader stream — connect the surface being processed (in) or pass it on (out). |

## Example

<img src="assets\core\Toon_3S_Example.png" style="width:100%; border-radius:8px;">
