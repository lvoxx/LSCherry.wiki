# Get-Light-Area

Extracts a light/shadow mask from the shading, for driving other effects.

**Menu:** `Add Shader > LSCherry > Combiner > Get Light Area`

> [!TIP]
> Feed an incoming `Shading` term to derive a light/shadow mask, then route `Fixed Shading` into the `Fac`/mask input of another blend (e.g. the Fake Bright/Shadow Color nodes).

<img src="assets\combiner\Get_Light_Area.png" style="width:100%; border-radius:8px;">

## Inputs

| Input     | Type  | Default | Range        | Description                                       |
| --------- | ----- | ------- | ------------ | ------------------------------------------------- |
| `Mask`    | Float | 0.5     | 0–1 (factor) | Mask isolating a region (0–1).                    |
| `Shading` | Float | 0       | -∞ – ∞       | Incoming shading/lighting term used by this node. |

## Outputs

| Output          | Type  | Description    |
| --------------- | ----- | -------------- |
| `Fixed Shading` | Float | Scalar value.  |
