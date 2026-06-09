# Face-Ramp-Vector-Provider

Provides the vectors that drive the face-shadow ramp lookup. It exposes the forward/side axes (`Fx`, `Fy`) and the ±X reference directions used to orient the face ramp relative to the view and light.

**Menu:** `Add Shader > LSCherry > Utils > Procedural > Faceramp Vector Provider`

<img src="assets\utils\procedural\Face_Ramp_Vector_Provider.png" style="width:100%; border-radius:8px;">

## Inputs

_None._

## Outputs

| Output | Type | Description |
|---|---|---|
| `Fx` | Vector | Vector value. |
| `Fy` | Vector | Vector value. |
| `X(-1, 0, 0)` | Vector | Vector value. |
| `X(1, 0, 0)` | Vector | Vector value. |

## Example

<img src="assets\utils\procedural\Face_Ramp_Vector_Provider_Example.png" style="width:100%; border-radius:8px;">
