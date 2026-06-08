# Toon-Spec

Toon-stylised specular: a hard step applied to the specular gradient.

**Menu:** `Add Shader > LSCherry > Core > Toon Spec`

> [!TIP]
> Lower `Smooth` toward 0 for a crisp, hard-edged anime highlight; raise it to feather the edge. Feed a `Tangent` to orient the highlight on stretched surfaces such as hair.

<img src="assets\core\Toon_Spec.png" style="width:100%; border-radius:8px;">

## Inputs

| Input       | Type         | Default      | Range        | Description                                                                                |
| ----------- | ------------ | ------------ | ------------ | ------------------------------------------------------------------------------------------ |
| `Color`     | Color (RGBA) | (1, 1, 1, 1) | —            | Color input/output for this operation.                                                     |
| `Size`      | Float        | 0.9          | 0–1 (factor) | Size of the feature (dot, cell, highlight, …); larger values enlarge it.                   |
| `Smooth`    | Float        | 0.1          | 0–1 (factor) | Softness of the transition edge — 0 is a hard toon step, higher feathers it.               |
| `Roughness` | Float        | 0            | 0–1 (factor) | Microsurface roughness — lower is sharper/glossier, higher is more diffuse.                |
| `Normal`    | Vector       | (0, 0, 0)    | -∞ – ∞       | Surface normal vector. Leave unconnected to use the geometry normal, or feed a normal map. |
| `Tangent`   | Vector       | (0, 0, 0)    | -∞ – ∞       | Vector value.                                                                              |

## Outputs

| Output   | Type   | Description                                                                   |
| -------- | ------ | ----------------------------------------------------------------------------- |
| `Shader` | Shader | Shader stream — connect the surface being processed (in) or pass it on (out). |

## Example

<img src="assets\core\Toon_Spec_Example.png" style="width:100%; border-radius:8px;">
