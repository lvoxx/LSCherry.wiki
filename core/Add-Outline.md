# Add-Outline

<div style="display: flex; gap: 20px; align-items: flex-start;">
  <div style="flex: 7;">
    <p>
      Adds a camera-space outline to the mesh using normal/depth edge detection.
    </p>
    <p>
    It is commonly used together with LS Outline, LS Outline And Rim, LS Outline And ShrinkWarp, and LS Outline By Distance geometry nodes.
    </p>
  </div>
  <div style="flex: 3;">
    <img src="assets\core\Add_Outline.png" style="width:100%; border-radius:8px;">
  </div>
</div>

> [!TIP]
> You can combine it with Set Color From Lightmap to generate different colors across multiple surfaces.

## Inputs:

### Outline Color

A standard color input or a texture.

### Alpha

Controls the transparency of the surface, where 1.0 is fully opaque.

## Output

### Shader

Standard shader output.

## Example

<div style="display:flex; gap:12px;">
  <div style="flex:1; text-align:center;">
    <p><b>Outline Off</b></p>
    <img src="assets\core\Add_Outline_Off.png" style="width:100%; border-radius:8px;">
  </div>
  <div style="flex:1; text-align:center;">
    <p><b>Outline On</b></p>
    <img src="assets\core\Add_Outline_On.png" style="width:100%; border-radius:8px;">
  </div>
</div>
