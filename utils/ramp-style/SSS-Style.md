# SSS-Style

Outputs a style vector that reshapes the SSS ramp.

**Menu:** `Add Shader > LSCherry > Utils > Ramp Style > SSS Style`

> [!NOTE]
> Plug the `SSS Style` vector output into the matching `SSS Style` input of `Make Toon` or any node that accepts a Ramp Style vector. Enable `Disable SSS Style` to bypass the styling. Feed the `Toon Style` input only if you are driving the SSS ramp from a Toon Style vector alone.

<img src="assets\utils\ramp-style\SSS_Style.png" style="width:100%; border-radius:8px;">

## Inputs

| Input                                   | Type    | Default   | Range         | Description                                                                  |
| --------------------------------------- | ------- | --------- | ------------- | --------------------------------------------------------------------------- |
| `Disable SSS Style`                     | Boolean | Off       | —             | Bypass the SSS ramp styling.                                               |
| `Shading`                               | Float   | 1         | -1 – 1        | Incoming shading/lighting term used by this node.                           |
| `Toon Style (If only using Toon Style)` | Vector  | (0, 0, 0) | -∞ – ∞        | Vector value.                                                             |
| `SSS Style`                             | Vector  | (0, 0, 0) | -∞ – ∞        | Ramp-style vector selecting the SSS band shaping (from a Ramp Style node). |
| `Smooth`                                | Float   | 0.15      | 0–1 (factor)  | Softness of the transition edge — 0 is a hard toon step, higher feathers it.|
| `SSS Intensity`                         | Float   | 5         | 0–15 (factor) | Scalar value.                                                            |

## Outputs

| Output      | Type   | Description                                                                 |
| ----------- | ------ | -------------------------------------------------------------------------- |
| `Shading`   | Float  | Incoming shading/lighting term used by this node.                          |
| `SSS Style` | Vector | Ramp-style vector selecting the SSS band shaping (from a Ramp Style node). |

## Example

#### Before

<img src="assets\utils\ramp-style\SSS_Style_Before.png" style="width:100%; border-radius:8px;">

#### After

<img src="assets\utils\ramp-style\SSS_Style_After.png" style="width:100%; border-radius:8px;">
