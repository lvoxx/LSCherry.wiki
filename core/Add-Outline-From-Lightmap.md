# Add-Outline-From-Lightmap

<div style="display: flex; gap: 20px; align-items: flex-start;">
  <div style="flex: 7;">
    <p>
      Node Add Outline From Lightmap is used to quickly create an outline material similar to Add Outline, but it is designed to work in combination with Set Color From Lightmap for faster workflow and setup.
    </p>
  </div>
  <div style="flex: 3;">
    <img src="assets\core\Add_Outline_From_Lightmap.png" style="width:100%; border-radius:8px;">
  </div>

</div>

## Inputs:

### Outline Color

A standard color input or a texture.

### Alpha

Controls the transparency of the surface, where 1.0 is fully opaque.

### Map 1 – Map 5
Define up to five color slots (or textures) used for different lightmap intensity regions. Each map corresponds to a specific value range.

### Range 1 – Range 5
These values split the lightmap intensity into segments from 0.0 → Range 1 → Range 2 → Range 3 → Range 4 → Range 5 → 1.0. Each segment determines which corresponding Map is applied. Lower ranges affect darker areas, while higher ranges affect brighter areas.

## Output

### Shader
Standard shader output.

## Render Example

<div style="display:flex; gap:12px;">
  <div style="flex:1; text-align:center;">
    <p><b>Outline Off</b></p>
    <img src="assets\core\Add_Outline_From_Lightmap_Off.png" style="width:100%; border-radius:8px;">
  </div>
  <div style="flex:1; text-align:center;">
    <p><b>Outline On</b></p>
    <img src="assets\core\Add_Outline_From_Lightmap_On.png" style="width:100%; border-radius:8px;">
  </div>
</div>

## Nodes Example

<img src="assets\core\Add_Outline_From_Lightmap_Setup.png" style="width:100%; border-radius:8px;">