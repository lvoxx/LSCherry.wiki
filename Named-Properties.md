# Named Properties

A central provider of shared, named light / scene vectors. Add it **once per material** to expose the common vectors (main light, back light, face axes, toon normal) without duplicating attribute nodes across the graph. It has no inputs — it only outputs the shared vectors for other nodes to read.

**Menu:** `Add Shader > LSCherry > Named Properties`

<img src="assets\lscherry\Named-Properties.png" style="width:100%; border-radius:8px;">

> [!NOTE]
> This node reads its data from the **Core.LSCherryProvider** geometry node attached to the object (the same provider **[Make Toon](Make-Toon)** uses). Because it only forwards those shared vectors, there is no standalone example render.

## Inputs

_None._

## Outputs

| Output | Type | Description |
|---|---|---|
| `Main Light Vector` | Vector | Direction vector of the main (key) light. |
| `Back Light Vector` | Vector | Direction vector of the back light. |
| `Fx` | Vector | Face X-axis vector used by the face-ramp lookup. |
| `Fy` | Vector | Face Y-axis vector used by the face-ramp lookup. |
| `Toon Normal` | Vector | Corrected toon normal vector for shading. |
