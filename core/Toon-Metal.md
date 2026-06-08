# Toon-Metal

Metallic toon shading — environment reflection combined with a stepped diffuse.

**Menu:** `Add Shader > LSCherry > Core > Toon Metal`

> [!NOTE]
> Because it samples an environment reflection, this node is more GPU-costly than the flat toon primitives. Feed a `Tangent` to control the direction of the anisotropic metal streak.

<img src="assets\core\Toon_Metal.png" style="width:100%; border-radius:8px;">

## Inputs

| Input       | Type         | Default               | Range        | Description                                                                                |
| ----------- | ------------ | --------------------- | ------------ | ------------------------------------------------------------------------------------------ |
| `Color`     | Color (RGBA) | (1, 1, 1, 1)          | —            | Color input/output for this operation.                                                     |
| `Edge Tint` | Color (RGBA) | (0.77, 0.77, 0.77, 1) | —            | Color value.                                                                               |
| `Size`      | Float        | 0.9                   | 0–1 (factor) | Size of the feature (dot, cell, highlight, …); larger values enlarge it.                   |
| `Smooth`    | Float        | 0.1                   | 0–1 (factor) | Softness of the transition edge — 0 is a hard toon step, higher feathers it.               |
| `Roughness` | Float        | 0                     | 0–1 (factor) | Microsurface roughness — lower is sharper/glossier, higher is more diffuse.                |
| `Normal`    | Vector       | (0, 0, 0)             | -∞ – ∞       | Surface normal vector. Leave unconnected to use the geometry normal, or feed a normal map. |
| `Tangent`   | Vector       | (0, 0, 0)             | -∞ – ∞       | Vector value.                                                                              |

## Outputs

| Output   | Type   | Description                                                                   |
| -------- | ------ | ----------------------------------------------------------------------------- |
| `Shader` | Shader | Shader stream — connect the surface being processed (in) or pass it on (out). |

## Example

<img src="assets\core\Toon_Metal_Example.png" style="width:100%; border-radius:8px;">
