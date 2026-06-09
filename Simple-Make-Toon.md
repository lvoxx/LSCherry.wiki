# Simple Make Toon

A streamlined version of **[Make Toon](Make-Toon)** that exposes only the most-used inputs for fast setups. It is a classic "vanilla" toon shading setup built on **Diffuse BSDF + Toon Style**, which makes it noticeably **lighter** than the full Make Toon.

**Menu:** `Add Shader > LSCherry > Simple Make Toon`

<img src="assets\lscherry\Simple-Make-Toon.png" style="width:100%; border-radius:8px;">

> [!NOTE]
> Simple Make Toon is for the **EEVEE** engine only. It takes a **Sun** light source as its main shading input and does **not** rely on dot calculations — so it does **not** require **Core.LSCherryProvider** unless you turn on the `Enable Dot` button.

> [!WARNING]
> This shader inherits several of Blender's well-known toon-shading issues, as discussed by _aVersionOfReality_ in [this video](https://youtu.be/iSzNZW0Q2HE). Prefer **[Make Toon](Make-Toon)** whenever possible.

Inputs are grouped into collapsible panels in the N-panel: **Rim** and **Configuration**.

## Inputs

| Input                | Type         | Default           | Range            | Description                                                                                       |
| -------------------- | ------------ | ----------------- | ---------------- | ------------------------------------------------------------------------------------------------- |
| `Base Color`         | Color (RGBA) | (1, 0, 0, 1)      | —                | The surface's lit (fully-illuminated) albedo color.                                               |
| `Shadow Color`       | Color (RGBA) | (0.1779, 0, 0, 1) | —                | Color used in the shadow / shaded band of the toon step.                                          |
| `Rim Color`          | Color (RGBA) | (1, 1, 1, 1)      | —                | Color of the rim / fresnel light along the silhouette.                                            |
| `Pattern`            | Color (RGBA) | (1, 1, 1, 1)      | —                | Pattern color/mask multiplied into the surface (connect a Plugin pattern node here).              |
| `Disable Toon Style` | Boolean      | Off               | —                | Bypass the toon ramp styling.                                                                     |
| `Toon Style`         | Vector       | (0, 0, 0)         | -∞ – ∞           | Ramp-style vector selecting the toon band shaping (from a Ramp Style node).                       |
| `Normal`             | Vector       | (0, 0, 0)         | -10000 – 10000   | Surface normal vector. Leave unconnected to use the geometry normal, or feed a normal map.        |
| `Alpha`              | Float        | 1                 | 0–1 (factor)     | Opacity (0 = fully transparent, 1 = fully opaque).                                                |
| `Rim Size`           | Float        | 0.3               | 0–10000 (factor) | Width of the rim light band.                                                                      |
| `Rim Strength`       | Float        | 0.1               | 0–10 (factor)    | Brightness of the rim light.                                                                      |
| `Enable Dot`         | Boolean      | Off               | —                | Switch from Sun-based shading to dot-product shading. **Requires Core.LSCherryProvider when on.** |
| `World Color`        | Color (RGBA) | (1, 1, 1, 1)      | —                | Scene world/ambient color fed into the shading.                                                   |

## Outputs

| Output           | Type         | Description                                                                                    |
| ---------------- | ------------ | ---------------------------------------------------------------------------------------------- |
| `Shader`         | Shader       | Shader stream — connect the surface being processed (in) or pass it on (out).                  |
| `To AgX`         | Shader       | Secondary shader stream routed to an AgX / view-transform path.                                |
| `Combined`       | Color (RGBA) | Flat combined color (all shading baked into RGB), ready for compositing or further color work. |
| `Alpha`          | Float        | Opacity (0 = fully transparent, 1 = fully opaque).                                             |
| `Toon Mask`      | Color (RGBA) | Mask isolating a region (0–1).                                                                 |
| `Post Toon Mask` | Color (RGBA) | Mask isolating a region (0–1).                                                                 |

## Example

<img src="assets\lscherry\Simple-Make-Toon_Example.png" style="width:100%; border-radius:8px;">
