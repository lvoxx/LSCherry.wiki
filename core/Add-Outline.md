# Add-Outline

**Menu:** `Add Shader > LSCherry > Core > Add Outline`

Adds a flat colored outline shader you mix behind the surface (paired with inverted-hull or back-face geometry).

It is commonly used together with LS Outline, LS Outline And Rim, LS Outline And ShrinkWarp, and LS Outline By Distance geometry nodes.

<img src="assets\core\Add_Outline.png" style="width:100%; border-radius:8px;">

> [!TIP]
> You can combine it with Set Color From Lightmap to generate different colors across multiple surfaces.

## Inputs:

### Outline Color

A standard color input or a texture.

### Alpha

Opacity (0 = fully transparent, 1 = fully opaque).

## Output

### Shader

Standard shader output.

## Example

#### Outline Off

<img src="assets\core\Add_Outline_Off.png" style="width:100%; border-radius:8px;">

#### Outline On

<img src="assets\core\Add_Outline_On.png" style="width:100%; border-radius:8px;">
