# Dot-Hatching-Pattern

Halftone dot hatching pattern for comic-book / manga shading.

**Menu:** `Add Shader > LSCherry > Plugin > Plugin: Dot Hatching Pattern`

> [!NOTE]
> Connect the `Pattern` output into the `Pattern` socket of `Make Toon` / `Simple Make Toon`. Enable `Enable Light Dot Blend` and feed a `Toon Style` (from a Ramp Style node) to make the dots follow scene lighting.

<img src="assets\plugin\Dot_Hatching_Pattern.png" style="width:100%; border-radius:8px;">

## Inputs

| Input                    | Type    | Default   | Range        | Description                                                                  |
| ------------------------ | ------- | --------- | ------------ | --------------------------------------------------------------------------- |
| `Scale`                  | Float   | 15        | -1000 – 1000 | Scale of the pattern / texture — higher values tile it more densely.        |
| `Dot Size`               | Float   | 0.4       | 0–1 (factor) | Size of this feature.                                                       |
| `Enable Light Dot Blend` | Boolean | Off       | —            | Toggle for this option.                                                    |
| `Toon Style`             | Vector  | (0, 0, 0) | -∞ – ∞       | Ramp-style vector selecting the toon band shaping (from a Ramp Style node).|

## Outputs

| Output    | Type  | Description                                                                          |
| --------- | ----- | ----------------------------------------------------------------------------------- |
| `Pattern` | Float | Pattern color/mask multiplied into the surface (connect a Plugin pattern node here).|

## Example

<img src="assets\plugin\Dot_Hatching_Pattern_Example.png" style="width:100%; border-radius:8px;">
