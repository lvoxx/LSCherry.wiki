# Smooth-Metal

Procedural smooth-metal pattern built from a Voronoi layer plus two noise layers — for polished stylised metal.

**Menu:** `Add Shader > LSCherry > Plugin > Plugin: Smooth Metal`

> [!NOTE]
> Connect the `Pattern` output into the `Pattern` socket of `Make Toon` / `Simple Make Toon`, or multiply it into your own base color. Inputs are grouped into collapsible N-panel sections: **Voronoi L1**, **Noise L2**, **Noise L3** — which is why `Scale`, `Detail`, `Roughness` and `Lacunarity` repeat (one set per layer).

<img src="assets\plugin\Smooth_Metal.png" style="width:100%; border-radius:8px;">

## Inputs

| Input                    | Type  | Default | Range        | Description                                                                  |
| ------------------------ | ----- | ------- | ------------ | --------------------------------------------------------------------------- |
| `Scale`                  | Float | 1       | 0 – ∞        | Scale of the pattern / texture — higher values tile it more densely.        |
| `Mix Various`            | Float | 0.1     | 0–1 (factor) | Scalar value.                                                              |
| `Strength`               | Float | 0.05    | 0–1 (factor) | Overall intensity of the effect.                                          |
| `Increase Pattern Value` | Float | 2       | 0 – 2        | Scalar value.                                                              |
| `Scale`                  | Float | 0.1     | -1000 – 1000 | Scale of the pattern / texture — higher values tile it more densely.        |
| `Detail`                 | Float | 10      | 0 – 15       | Procedural detail / number of noise octaves — higher adds finer structure.  |
| `Roughness`              | Float | 0.2     | 0–1 (factor) | Microsurface roughness — lower is sharper/glossier, higher is more diffuse. |
| `Lacunarity`             | Float | 2       | 0 – 1000     | Frequency gap between procedural noise octaves.                            |
| `Randomness`             | Float | 1       | 0–1 (factor) | Scalar value.                                                             |
| `W`                      | Float | 1       | -1000 – 1000 | Scalar value.                                                             |
| `Scale`                  | Float | 0.1     | -1000 – 1000 | Scale of the pattern / texture — higher values tile it more densely.        |
| `Detail`                 | Float | 10      | 0 – 15       | Procedural detail / number of noise octaves — higher adds finer structure.  |
| `Roughness`              | Float | 0.45    | 0–1 (factor) | Microsurface roughness — lower is sharper/glossier, higher is more diffuse. |
| `Lacunarity`             | Float | 2       | 0 – 1000     | Frequency gap between procedural noise octaves.                            |
| `Distortion`             | Float | 0       | -1000 – 1000 | Amount of procedural distortion / warping applied.                        |
| `W`                      | Float | 1       | -1000 – 1000 | Scalar value.                                                             |
| `Scale`                  | Float | 0.05    | -1000 – 1000 | Scale of the pattern / texture — higher values tile it more densely.        |
| `Detail`                 | Float | 10      | 0 – 15       | Procedural detail / number of noise octaves — higher adds finer structure.  |
| `Roughness`              | Float | 1       | 0–1 (factor) | Microsurface roughness — lower is sharper/glossier, higher is more diffuse. |
| `Lacunarity`             | Float | 2       | 0 – 1000     | Frequency gap between procedural noise octaves.                            |
| `Distortion`             | Float | 0       | -1000 – 1000 | Amount of procedural distortion / warping applied.                        |

## Outputs

| Output    | Type   | Description                                                                                 |
| --------- | ------ | ------------------------------------------------------------------------------------------- |
| `Pattern` | Float  | Pattern color/mask multiplied into the surface (connect a Plugin pattern node here).        |
| `Normal`  | Vector | Surface normal vector. Leave unconnected to use the geometry normal, or feed a normal map.  |

## Example

<img src="assets\plugin\Smooth_Metal_Example.png" style="width:100%; border-radius:8px;">
