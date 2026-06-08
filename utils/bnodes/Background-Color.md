# Background-Color

Provides a background/clear color.

**Menu:** `Add Shader > LSCherry > Utils > BNodes > Background Color`

> [!NOTE]
> **World Color Provider** differs from **Background Color**: World Color Provider takes the **Diffuse** color as its base and only lets you retone it via **Hue / Saturation / Value**, whereas [Background Color](../utils/bnodes/Background-Color) uses the actual **Background (world) color** directly.

<img src="assets\utils\bnodes\Background_Color.png" style="width:100%; border-radius:8px;">

## Inputs

_None._

## Outputs

| Output     | Type         | Description  |
| ---------- | ------------ | ------------ |
| `Base`     | Color (RGBA) | Color value. |
| `Stylized` | Color (RGBA) | Color value. |

## Example

World Color Provider (Diffuse-based, HSV-tunable) vs. Background Color (actual world color):

<img src="assets\general\World_Color_Provider_Compare.png" style="width:100%; border-radius:8px;">
