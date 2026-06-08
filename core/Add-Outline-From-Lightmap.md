# Add-Outline-From-Lightmap

**Menu:** `Add Shader > LSCherry > Core > Add Outline From Lightmap`

Outline whose color is driven per-region by a lightmap + a 5-stop ramp, so different parts get different outline tints.

<img src="assets\core\Add_Outline_From_Lightmap.png" style="width:100%; border-radius:8px;">

> [!IMPORTANT]  
> The object modifier must has one of these LS Outline, LS Outline And Rim, LS Outline And ShrinkWarp, or LS Outline By Distance geometry node.

## Inputs

| Input           | Type         | Default            | Range        | Description                                                            |
| --------------- | ------------ | ------------------ | ------------ | ---------------------------------------------------------------------- |
| `Lighmap Alpha` | Float        | 0                  | 0 – 1        | Alpha channel of the lightmap, commonly used as a shadow/AO factor.    |
| `Alpha`         | Float        | 1                  | 0–1 (factor) | Opacity (0 = fully transparent, 1 = fully opaque).                     |
| `Map 1`         | Color (RGBA) | (0.5, 0.5, 0.5, 1) | —            | Ramp color stop — one color of the generated toon ramp.                |
| `Map 2`         | Color (RGBA) | (0.5, 0.5, 0.5, 1) | —            | Ramp color stop — one color of the generated toon ramp.                |
| `Map 3`         | Color (RGBA) | (0, 0, 0, 1)       | —            | Ramp color stop — one color of the generated toon ramp.                |
| `Map 4`         | Color (RGBA) | (0, 0, 0, 1)       | —            | Ramp color stop — one color of the generated toon ramp.                |
| `Map 5`         | Color (RGBA) | (0, 0, 0, 1)       | —            | Ramp color stop — one color of the generated toon ramp.                |
| `Range 1`       | Float        | 0.125              | 0–1 (factor) | Ramp range stop — position of a band edge in the generated color ramp. |
| `Range 2`       | Float        | 0.25               | 0–1 (factor) | Ramp range stop — position of a band edge in the generated color ramp. |
| `Range 3`       | Float        | 0.375              | 0–1 (factor) | Ramp range stop — position of a band edge in the generated color ramp. |
| `Range 4`       | Float        | 0.62               | 0–1 (factor) | Ramp range stop — position of a band edge in the generated color ramp. |

## Output

| Output    | Type   | Description    |
| --------- | ------ | -------------- |
| `Outline` | Shader | Shader stream. |

## Render Example

#### Outline Off

<img src="assets\core\Add_Outline_From_Lightmap_Off.png" style="width:100%; border-radius:8px;">

#### Outline On

<img src="assets\core\Add_Outline_From_Lightmap_On.png" style="width:100%; border-radius:8px;">

## Nodes Example

<img src="assets\core\Add_Outline_From_Lightmap_Setup.png" style="width:100%; border-radius:8px;">
