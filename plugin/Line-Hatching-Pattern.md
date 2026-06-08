# Line-Hatching-Pattern

Parallel line hatching pattern (with optional Voronoi break-up) for comic-book / manga shading.

**Menu:** `Add Shader > LSCherry > Plugin > Plugin: Line Hatching Pattern`

> [!NOTE]
> Connect the `Pattern` output into the `Pattern` socket of `Make Toon` / `Simple Make Toon`. Enable `Enable Light Blend` with a `Toon Style` to follow scene lighting. The **Voronoi** N-panel section adds organic variation to the line spacing.

<img src="assets\plugin\Line_Hatching_Pattern.png" style="width:100%; border-radius:8px;">

## Inputs

| Input                | Type    | Default   | Range         | Description                                                                  |
| -------------------- | ------- | --------- | ------------- | --------------------------------------------------------------------------- |
| `Size`               | Float   | 1         | 0 – 9.9       | Size of the feature (dot, cell, highlight, …); larger values enlarge it.    |
| `Location`           | Float   | 10        | -1000 – 10000 | Scalar value.                                                              |
| `Rotation`           | Float   | 0.4363    | -180 – 180    | Scalar value.                                                              |
| `Scale`              | Float   | 10        | 0 – 10000     | Scale of the pattern / texture — higher values tile it more densely.        |
| `Flip Side`          | Boolean | Off       | —             | Toggle for this option.                                                    |
| `Enable Light Blend` | Boolean | Off       | —             | When on, blends the effect with scene lighting.                            |
| `Toon Style`         | Vector  | (0, 0, 0) | -∞ – ∞        | Ramp-style vector selecting the toon band shaping (from a Ramp Style node).|
| `Voronoi Enable`     | Boolean | On        | —             | Toggle for this option.                                                    |
| `Voronoi Scale`      | Float   | 6.1       | -1000 – 1000  | Scale of this feature.                                                     |
| `Voronoi Detail`     | Float   | 0         | 0 – 15        | Scalar value.                                                             |
| `Voronoi Roughness`  | Float   | 0.5       | 0–1 (factor)  | Surface roughness for this term.                                           |

## Outputs

| Output    | Type  | Description                                                                          |
| --------- | ----- | ----------------------------------------------------------------------------------- |
| `Pattern` | Float | Pattern color/mask multiplied into the surface (connect a Plugin pattern node here).|

## Example

<img src="assets\plugin\Line_Hatching_Pattern_Example.png" style="width:100%; border-radius:8px;">
