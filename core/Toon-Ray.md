# Toon-Ray

Ray-based toon shading driven by `Make Ray` for more directional, physical-feeling steps.

**Menu:** `Add Shader > LSCherry > Core > Toon Ray`

> [!NOTE]
> Pair this node with the `Make Ray` node — it supplies the ray direction that drives the more directional, physically-grounded toon step.

> [!IMPORTANT]
> **Cycles Only**.

<img src="assets\core\Toon_Ray.png" style="width:100%; border-radius:8px;">

## Inputs

| Input       | Type         | Default      | Range        | Description                                                                                |
| ----------- | ------------ | ------------ | ------------ | ------------------------------------------------------------------------------------------ |
| `Color`     | Color (RGBA) | (1, 1, 1, 1) | —            | Color input/output for this operation.                                                     |
| `Size`      | Float        | 0.9          | 0–1 (factor) | Size of the feature (dot, cell, highlight, …); larger values enlarge it.                   |
| `Smooth`    | Float        | 0.1          | 0–1 (factor) | Softness of the transition edge — 0 is a hard toon step, higher feathers it.               |
| `Roughness` | Float        | 0            | 0–1 (factor) | Microsurface roughness — lower is sharper/glossier, higher is more diffuse.                |
| `Normal`    | Vector       | (0, 0, 0)    | -∞ – ∞       | Surface normal vector. Leave unconnected to use the geometry normal, or feed a normal map. |

## Outputs

| Output   | Type   | Description                                                                   |
| -------- | ------ | ----------------------------------------------------------------------------- |
| `Shader` | Shader | Shader stream — connect the surface being processed (in) or pass it on (out). |

## Example

<img src="assets\core\Toon_Ray_Example.png" style="width:100%; border-radius:8px;">
