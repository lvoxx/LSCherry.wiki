# Simple Toon

A minimal one-node toon shader and the fastest starting point. Simple Toon simply gives you quick access to the raw **Diffuse** and **Dot** shading terms **without applying any toon styling** of its own. It is meant to be paired with your own custom toon styling — e.g. a **Color Ramp** or **Map Range** node on its `Toon` output — so you can fully build your own look.

**Menu:** `Add Shader > LSCherry > Simple Toon`

<img src="assets\lscherry\Simple-Toon.png" style="width:100%; border-radius:8px;">

> [!TIP]
> The `Toon` output is unstyled shading on purpose. Feed it into a **Color Ramp** or **Map Range** to define your own toon bands. Toggle `Use Diffuse` **on** for Diffuse-based shading, or **off** to drive it from the **Dot** product instead.

## Inputs

| Input | Type | Default | Range | Description |
|---|---|---|---|---|
| `AO Fac` | Float | 1 | 0–1 (factor) | Ambient-occlusion contribution factor. |
| `Roughness` | Float | 0 | 0–1 (factor) | Microsurface roughness — lower is sharper/glossier, higher is more diffuse. |
| `Use Diffuse` | Boolean | On | — | On = use Diffuse shading; Off = use the Dot product. |
| `Normal` | Vector | (0, 0, 0) | -∞ – ∞ | Surface normal vector. Leave unconnected to use the geometry normal, or feed a normal map. |

## Outputs

| Output | Type | Description |
|---|---|---|
| `Toon` | Color (RGBA) | Raw, unstyled shading term — wire it into a custom Color Ramp / Map Range to build your own toon styling. |

## Example

The `Toon` output driven through a custom toon style (Diffuse mode):

<img src="assets\lscherry\Simple-Toon_Example.png" style="width:100%; border-radius:8px;">

Using the **Dot** product instead (`Use Diffuse` off) — the node setup (left) and its result (right):

<p align="center">
  <img src="assets\core\Simple_Toon_Dot.png" style="width:49%; border-radius:8px;">
  <img src="assets\core\Simple_Toon_Dot_Example.png" style="width:49%; border-radius:8px;">
</p>
