# Back-Style

Outputs a style vector that reshapes the back-face ramp (plug into a `Back Style` input).

**Menu:** `Add Shader > LSCherry > Utils > Ramp Style > Back Style`

> [!NOTE]
> Plug the `Back Style` vector output into the matching `Back Style` input of `Make Toon` or any node that accepts a Ramp Style vector. Enable `Disable Back Style` to bypass the styling. `Fresnel (Required)` must be connected.

<img src="assets\utils\ramp-style\Back_Style.png" style="width:100%; border-radius:8px;">

## Inputs

| Input                | Type    | Default   | Range        | Description                                                                      |
| -------------------- | ------- | --------- | ------------ | ------------------------------------------------------------------------------- |
| `Disable Back Style` | Boolean | Off       | —            | Bypass the back-face ramp styling.                                              |
| `Shading`            | Float   | 1         | -1 – 1       | Incoming shading/lighting term used by this node.                               |
| `Fresnel (Required)` | Float   | 0         | -1 – 1       | Scalar value.                                                                  |
| `Back Style`         | Vector  | (0, 0, 0) | -∞ – ∞       | Ramp-style vector selecting the back-face band shaping (from a Ramp Style node).|
| `Size`               | Float   | 0.9       | 0–1 (factor) | Size of the feature (dot, cell, highlight, …); larger values enlarge it.        |
| `Smooth`             | Float   | 1         | 0–1 (factor) | Softness of the transition edge — 0 is a hard toon step, higher feathers it.    |
| `Soft Shading Fac`   | Float   | 0.75      | 0–1 (factor) | Scalar value.                                                                 |
| `Mix With Fresnel`   | Float   | 0.8       | 0–1 (factor) | Scalar value.                                                                 |

## Outputs

| Output       | Type   | Description                                                                      |
| ------------ | ------ | ------------------------------------------------------------------------------- |
| `Shading`    | Float  | Incoming shading/lighting term used by this node.                               |
| `Back Style` | Vector | Ramp-style vector selecting the back-face band shaping (from a Ramp Style node).|

## Example

#### Before

<img src="assets\utils\ramp-style\Back_Style_Before.png" style="width:100%; border-radius:8px;">

#### After

<img src="assets\utils\ramp-style\Back_Style_After.png" style="width:100%; border-radius:8px;">
