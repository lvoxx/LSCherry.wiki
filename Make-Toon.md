# Make Toon

The all-in-one toon character shader and one of the key cores of LSCherry — the equivalent of Blender's Principled BSDF when starting a material. It bundles base / shadow / SSS / rim / back colors, specular, pattern, emission and custom-ramp control into a single node, organised into collapsible N-panel sections. Adjust its sockets to build your basic shading, then refine with the Ramp Style and Combiner nodes.

**Menu:** `Add Shader > LSCherry > Make Toon`

<img src="assets\lscherry\Make-Toon.png" style="width:100%; border-radius:8px;">

> [!IMPORTANT]
> Make Toon requires the **Core.LSCherryProvider** geometry node to be attached to the object as a modifier — it supplies the vectors (main light, back light, face axes, toon normal) the shader reads. You don't have to wire this up by hand: the **AutoSync Provider** feature in the **LSPotato** add-on can register the modifier automatically.
>
> <img src="assets\lscherry\Core.LSCherryProvider.png" style="width:100%; border-radius:8px;">

> [!NOTE]
> The Core path of Make Toon is for the **EEVEE** engine only. For Cycles, switch to **Dot** mode or use **[Make Ray](Make-Ray)**.

> [!TIP]
> **Roughness** here only affects the **specular** component — it does not change the diffuse toon ramp. To see it, raise `Specular Tint` / `Specular Color` first.

Inputs are grouped into collapsible panels in the N-panel: **Dot** (dot-product–only options), **Rim**, **Specular**, **General** (general-purpose options), **Stylized Ramp**, and **Ramp** (custom ramp section).

## Inputs

| Input                    | Type         | Default                 | Range         | Description                                                                                                                                                                                |
| ------------------------ | ------------ | ----------------------- | ------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `Base Color`             | Color (RGBA) | (1, 0, 0, 1)            | —             | The surface's lit (fully-illuminated) albedo color.                                                                                                                                        |
| `Shadow Color`           | Color (RGBA) | (0.1777, 0, 0, 1)       | —             | Color used in the shadow / shaded band of the toon step. Set to **white** to temporarily disable.                                                                                          |
| `SSS Color`              | Color (RGBA) | (0.7484, 0.1325, 0, 1)  | —             | Subsurface-scattering tint applied in the transition between the lit and shaded bands. Set to **black** to disable.                                                                        |
| `Rim Color`              | Color (RGBA) | (1, 1, 1, 1)            | —             | Color of the rim / fresnel light along the silhouette, separating the object from the environment. Set to **black** to disable.                                                            |
| `Alpha`                  | Float        | 1                       | 0–1 (factor)  | Opacity (0 = fully transparent, 1 = fully opaque).                                                                                                                                         |
| `Normal`                 | Vector       | (0, 0, 0)               | -∞ – ∞        | Surface normal vector. Leave unconnected to use the geometry normal, or feed a normal map.                                                                                                 |
| `Back Color`             | Color (RGBA) | (0, 0.04392, 0.4233, 1) | —             | Color applied to back-facing geometry (inner shadow / translucency look). Requires Core.LSCherryProvider with `Mix Core And Dot` = 1.0. Set to **black** to disable.                       |
| `Rim Strength`           | Float        | 0.5                     | 0–10 (factor) | Brightness of the rim light.                                                                                                                                                               |
| `Rim Size`               | Float        | 0.3                     | 0 – 1         | Width of the rim light band.                                                                                                                                                               |
| `Rim Smooth`             | Float        | 0.5                     | 0 – 1         | Softness of the rim light edge.                                                                                                                                                            |
| `Specular Color`         | Color (RGBA) | (1, 1, 1, 1)            | —             | Color of the specular highlight.                                                                                                                                                           |
| `Specular Tint`          | Float        | 0                       | 0–1 (factor)  | How much the specular highlight is tinted by the base color.                                                                                                                               |
| `Roughness`              | Float        | 0.1                     | 0–1 (factor)  | Microsurface roughness of the **specular** highlight — lower is sharper/glossier, higher is more diffuse.                                                                                  |
| `Pattern`                | Color (RGBA) | (1, 1, 1, 1)            | —             | Pattern color/mask multiplied into the diffuse (connect a Plugin pattern node here). The smaller the value, the stronger the effect — useful for hatching, stippling, cross-hatching, etc. |
| `Emission`               | Color (RGBA) | (0, 0, 0, 1)            | —             | Emission color added on top of the shading. Black disables emission.                                                                                                                       |
| `Emission Strength`      | Float        | 1                       | 0 – 1000      | Multiplier for the emission color's brightness.                                                                                                                                            |
| `Disable Toon Style`     | Boolean      | Off                     | —             | Bypass the toon ramp styling.                                                                                                                                                              |
| `Toon Style`             | Vector       | (0, 0, 0)               | -∞ – ∞        | Ramp-style vector selecting the toon band shaping (from a Ramp Style node).                                                                                                                |
| `Disable SSS Style`      | Boolean      | Off                     | —             | Bypass the SSS ramp styling.                                                                                                                                                               |
| `SSS Style`              | Vector       | (0, 0, 0)               | -∞ – ∞        | Ramp-style vector selecting the SSS band shaping (from a Ramp Style node).                                                                                                                 |
| `Disable Back Style`     | Boolean      | Off                     | —             | Bypass the back-face ramp styling.                                                                                                                                                         |
| `Back Style`             | Vector       | (0, 0, 0)               | -∞ – ∞        | Ramp-style vector selecting the back-face band shaping (from a Ramp Style node).                                                                                                           |
| `Enable Custom Ramp`     | Boolean      | Off                     | —             | When on, use the supplied Custom Ramp instead of the internal ramp.                                                                                                                        |
| `Custom Ramp`            | Color (RGBA) | (0, 0, 0, 1)            | —             | User-supplied ramp color that overrides the built-in toon ramp.                                                                                                                            |
| `Blend With Custom Ramp` | Float        | 1                       | 0–1 (factor)  | How much the custom ramp is mixed over the default shading.                                                                                                                                |

> [!NOTE]
> The Ramp Style sockets (`Toon Style`, `SSS Style`, `Back Style`) look like normal vectors but actually carry a _map_-type value Blender cannot expose directly. It is recommended to **type the value into the socket manually** rather than dragging a connection into it, to avoid Blender render errors.

## Outputs

| Output               | Type         | Description                                                                                    |
| -------------------- | ------------ | ---------------------------------------------------------------------------------------------- |
| `Shader`             | Shader       | Shader stream — connect the surface being processed (in) or pass it on (out).                  |
| `To AgrX`            | Shader       | Secondary shader stream routed to an AgX / view-transform path.                                |
| `Combined`           | Color (RGBA) | Flat combined color (all shading baked into RGB), ready for compositing or further color work. |
| `Alpha`              | Float        | Opacity (0 = fully transparent, 1 = fully opaque).                                             |
| `Diffuse Mask`       | Color (RGBA) | Mask of the diffuse-lit region.                                                                |
| `Post Diffuse Mask`  | Color (RGBA) | Mask isolating a region (0–1).                                                                 |
| `SSS Mask`           | Color (RGBA) | Mask isolating a region (0–1).                                                                 |
| `Rim Mask`           | Color (RGBA) | Mask isolating a region (0–1).                                                                 |
| `Back Mask`          | Color (RGBA) | Mask isolating a region (0–1).                                                                 |
| `Light Sources Mask` | Color (RGBA) | Mask isolating a region (0–1).                                                                 |

## Example

The default Make Toon result, straight out of the box:

<img src="assets\lscherry\Make-Toon_Example.png" style="width:100%; border-radius:8px;">

<p align="center">

**Rim Strength** — varied from the default:

  <img src="assets\lscherry\Make-Toon_Rim_Strength_Example.png" style="width:32%; border-radius:8px;">

**Rim Size** — varied from the default:

  <img src="assets\lscherry\Make-Toon_Rim_Size_Example.png" style="width:32%; border-radius:8px;">

**Rim Smooth** — varied from the default:

  <img src="assets\lscherry\Make-Toon_Rim_Smooth_Example.png" style="width:32%; border-radius:8px;">
</p>

**Specular Tint** alone (left) versus **Specular Tint + Roughness** (right) — note that Roughness only softens the specular highlight:

<p align="center">
  <img src="assets\lscherry\Make-Toon_Specular_Tint_Example.png" style="width:49%; border-radius:8px;">
  <img src="assets\lscherry\Make-Toon_Specular_Tint+Roughness_Example.png" style="width:49%; border-radius:8px;">
</p>

**Pattern**, **Emission** and **Custom Ramp**:

<p align="center">
  <img src="assets\lscherry\Make-Toon_Pattern_Example.png" style="width:32%; border-radius:8px;">
  <img src="assets\lscherry\Make-Toon_Emission_Example.png" style="width:32%; border-radius:8px;">
  <img src="assets\lscherry\Make-Toon_Custom_Ramp_Example.png" style="width:32%; border-radius:8px;">
</p>

**Back Light (`+BLight`)** — Make Toon with Back Color driven by the back-light vector (left), alongside the Core.LSCherryProvider geometry node carrying the **BLight** object in its Back Light setup (right):

<p align="center">
  <img src="assets\lscherry\Make-Toon+Blight_Example.png" style="width:49%; border-radius:8px;">
  <img src="assets\lscherry\Core.LSCherryProvider+BLight.png" style="width:49%; border-radius:8px;">
</p>

## Notes

- **Disabling a color socket:** set the socket to **white** for `Shadow Color`, or to **black** for `SSS Color`, `Rim Color` and `Back Color`.
- **World Color:** when enabled, color sockets blend with the world/ambient color (default final color = the per-channel average of base and blend). Usually paired with the **[World Color Provider](World-Color-Provider)** node. With _World Color Enable_ = 0 the world color is applied as a plain multiply.
