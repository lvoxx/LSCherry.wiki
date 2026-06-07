# Add-Outline

<div style="display: flex; gap: 20px; align-items: flex-start;">


  <div style="flex: 7;">
    <p>
      Node Add Outline is used to quickly create an outline material. It ignores surfaces facing the camera and renders only the backface culling.
    </p>
    <p>
    It is commonly used together with the geometry nodes LS Outline, LS Outline And Rim, LS Outline And ShrinkWarp, and LS Outline By Distance.
    </p>
  </div>

  <div style="flex: 3;">
    <img src="assets\Add_Outline.png" style="width:100%; border-radius:8px;">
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
    <img src="assets\Add_Outline_Off.png" style="width:100%; border-radius:8px;">
  </div>

  <div style="flex:1; text-align:center;">
    <p><b>Outline On</b></p>
    <img src="assets\Add_Outline_On.png" style="width:100%; border-radius:8px;">
  </div>
</div>