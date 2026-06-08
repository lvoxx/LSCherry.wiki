# Anisotropic-Spherical

Procedural anisotropic metal pattern with a spherical/brushed flow — a stylised metal surface generator.

**Menu:** `Add Shader > LSCherry > Plugin > Plugin: Anisotropic Spherical`

> [!NOTE]
> Connect the `Pattern` output into the `Pattern` socket of `Make Toon` / `Simple Make Toon`, or multiply it into your own base color. Inputs are grouped into collapsible N-panel sections: **Transform**, **Noise**.

<img src="assets\plugin\Anisotropic_Spherical.png" style="width:100%; border-radius:8px;">

## Inputs

| Input              | Type   | Default   | Range        | Description                                                                                |
| ------------------ | ------ | --------- | ------------ | ------------------------------------------------------------------------------------------ |
| `Mix Various`      | Float  | 0.05      | 0–1 (factor) | Scalar value.                                                                              |
| `Up Pattern Value` | Float  | 1         | 0–1 (factor) | Scalar value.                                                                              |
| `Strength`         | Float  | 0.05      | 0–1 (factor) | Overall intensity of the effect.                                                          |
| `Location`         | Vector | (0, 0, 0) | -∞ – ∞       | Vector value.                                                                              |
| `Rotation`         | Vector | (0, 0, 0) | -∞ – ∞       | Vector value.                                                                              |
| `Scale`            | Vector | (1, 1, 1) | -∞ – ∞       | Scale of the pattern / texture — higher values tile it more densely.                       |
| `W`                | Float  | 1         | -1000 – 1000 | Scalar value.                                                                              |
| `Scale`            | Float  | 50        | -1000 – 1000 | Scale of the pattern / texture — higher values tile it more densely.                       |
| `Detail`           | Float  | 15        | 0 – 15       | Procedural detail / number of noise octaves — higher adds finer structure.                 |
| `Roughness`        | Float  | 0.2       | 0–1 (factor) | Microsurface roughness — lower is sharper/glossier, higher is more diffuse.                |
| `Lacunarity`       | Float  | 2         | 0 – 1000     | Frequency gap between procedural noise octaves.                                            |
| `Distortion`       | Float  | 0         | -1000 – 1000 | Amount of procedural distortion / warping applied.                                        |

## Outputs

| Output    | Type   | Description                                                                                 |
| --------- | ------ | ------------------------------------------------------------------------------------------- |
| `Pattern` | Float  | Pattern color/mask multiplied into the surface (connect a Plugin pattern node here).        |
| `Normal`  | Vector | Surface normal vector. Leave unconnected to use the geometry normal, or feed a normal map.  |

## Example

<img src="assets\plugin\Anisotropic_Spherical_Example.png" style="width:100%; border-radius:8px;">
