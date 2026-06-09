# Make Ray

A ray-based alternative to **[Make Toon](Make-Toon)** that does not rely on the **Dot** mechanism and instead reads the surrounding environment. It produces directional ray data consumed by **Toon Ray** for more physical-feeling toon steps. It resolves most of Make Toon's drawbacks at the cost of being harder to fine-tune.

**Menu:** `Add Shader > LSCherry > Make Ray`

<img src="assets\lscherry\Make-Ray.png" style="width:100%; border-radius:8px;">

> [!NOTE]
> Make Ray is for the **Cycles** render engine only. For EEVEE, use **[Make Toon](Make-Toon)**.

> [!IMPORTANT]
> The **Edge Tint** (edge color) socket only takes effect when **Metal** is greater than `0`. With `Metal = 0` the edge color is disabled.

> [!WARNING]
> This is a GPU-heavy, environment-driven workflow. On weaker hardware — e.g. an NVIDIA GeForce GTX 1050, AMD Radeon RX 560, or lower — consider using Make Toon instead.

Inputs are grouped into collapsible panels in the N-panel: **―【CORE】―** (colors) and **―【GENERAL】―** (shading, material and emission controls).

## Inputs

| Input               | Type         | Default                   | Range        | Description                                                                                                 |
| ------------------- | ------------ | ------------------------- | ------------ | ----------------------------------------------------------------------------------------------------------- |
| `―【CORE】―`        | Shader       | —                         | —            | Section separator.                                                                                          |
| `Base Color`        | Color (RGBA) | (1, 0, 0, 1)              | —            | The surface's lit (fully-illuminated) albedo color.                                                         |
| `Specular Color`    | Color (RGBA) | (1, 1, 1, 1)              | —            | Color of the specular highlight.                                                                            |
| `Edge Tint`         | Color (RGBA) | (1, 1, 1, 1)              | —            | Edge / rim color for the metallic look. **Only enabled when `Metal` > 0.**                                  |
| `―【GENERAL】―`     | Shader       | —                         | —            | Section separator.                                                                                          |
| `Size`              | Float        | 0.9                       | 0–1 (factor) | Size of the shaded band; larger values enlarge it.                                                          |
| `Smooth`            | Float        | 0.1                       | 0–1 (factor) | Softness of the transition edge — 0 is a hard toon step, higher feathers it.                                |
| `Roughness`         | Float        | 0                         | 0–1 (factor) | Microsurface roughness — lower is sharper/glossier, higher is more diffuse.                                 |
| `Metal`             | Float        | 0                         | 0–1 (factor) | Metalness factor — blends the surface toward a reflective metal look. Required (> 0) to enable `Edge Tint`. |
| `Alpha`             | Float        | 1                         | 0 – 1        | Opacity (0 = fully transparent, 1 = fully opaque).                                                          |
| `Emission Color`    | Color (RGBA) | (0.04971, 0.006049, 0, 1) | —            | Emission color added on top of the shading.                                                                 |
| `Emission Strength` | Float        | 0                         | 0 – 1000000  | Multiplier for the emission color's brightness.                                                             |
| `Normal`            | Vector       | (0, 0, 0)                 | -∞ – ∞       | Surface normal vector. Leave unconnected to use the geometry normal, or feed a normal map.                  |
| `Tangent`           | Vector       | (0, 0, 0)                 | -∞ – ∞       | Tangent vector, used to orient anisotropic / directional response.                                          |

## Outputs

| Output   | Type   | Description                                                                   |
| -------- | ------ | ----------------------------------------------------------------------------- |
| `Shader` | Shader | Shader stream — connect the surface being processed (in) or pass it on (out). |

## Example

The default Make Ray result:

<img src="assets\lscherry\Make-Ray_Example.png" style="width:100%; border-radius:8px;">

With **Metal** raised above `0`, the **Edge Tint** socket becomes active and tints the metallic edges:

<img src="assets\lscherry\Make-Ray-Metal_Example.png" style="width:100%; border-radius:8px;">
