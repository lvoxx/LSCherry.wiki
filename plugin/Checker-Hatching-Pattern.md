# Checker-Hatching-Pattern

Checkerboard hatching pattern for comic-book / manga shading.

**Menu:** `Add Shader > LSCherry > Plugin > Plugin: Checker Hatching Pattern`

> [!NOTE]
> Connect the `Pattern` output into the `Pattern` socket of `Make Toon` / `Simple Make Toon`. Enable `Enable Light Blend` and feed a `Toon Style` (from a Ramp Style node) to make the hatching follow scene lighting.

<img src="assets\plugin\Checker_Hatching_Pattern.png" style="width:100%; border-radius:8px;">

## Inputs

| Input                | Type    | Default   | Range                               | Description                                                                  |
| -------------------- | ------- | --------- | ----------------------------------- | --------------------------------------------------------------------------- |
| `Size`               | Float   | 0.15      | 0–1 (factor)                        | Size of the feature (dot, cell, highlight, …); larger values enlarge it.    |
| `Scale`              | Float   | 23.6      | 0 – 1000000015047466219876688855040 | Scale of the pattern / texture — higher values tile it more densely.        |
| `Distortion`         | Float   | 0         | -1000 – 1000                        | Amount of procedural distortion / warping applied.                          |
| `Detail`             | Float   | 2         | 0 – 15                              | Procedural detail / number of noise octaves — higher adds finer structure.  |
| `Detail Scale`       | Float   | 1         | -1000 – 1000                        | Scale of this feature.                                                      |
| `Detail Roughness`   | Float   | 0.5       | 0–1 (factor)                        | Surface roughness for this term.                                            |
| `Phase Offset`       | Float   | 0         | -1000 – 1000                        | Positional offset applied to this term.                                     |
| `Enable Light Blend` | Boolean | Off       | —                                   | When on, blends the effect with scene lighting.                            |
| `Toon Style`         | Vector  | (0, 0, 0) | -∞ – ∞                              | Ramp-style vector selecting the toon band shaping (from a Ramp Style node).|

## Outputs

| Output    | Type  | Description                                                                          |
| --------- | ----- | ----------------------------------------------------------------------------------- |
| `Pattern` | Float | Pattern color/mask multiplied into the surface (connect a Plugin pattern node here).|

## Example

<img src="assets\plugin\Checker_Hatching_Pattern_Example.png" style="width:100%; border-radius:8px;">
