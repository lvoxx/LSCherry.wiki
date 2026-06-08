# Toon-Glossy

Glossy toon reflection using a blurred environment sample plus a toon step.

**Menu:** `Add Shader > LSCherry > Core > Toon Glossy`

> [!NOTE]
> Because it samples a blurred environment reflection, this node is more GPU-costly than the flat toon primitives — use it sparingly on the surfaces that actually need a glossy look.

<img src="assets\core\Toon_Glossy.png" style="width:100%; border-radius:8px;">

## Inputs

| Input       | Type         | Default      | Range        | Description                                                                                |
| ----------- | ------------ | ------------ | ------------ | ------------------------------------------------------------------------------------------ |
| `Color`     | Color (RGBA) | (1, 1, 1, 1) | —            | Color input/output for this operation.                                                     |
| `Size`      | Float        | 0.9          | 0–1 (factor) | Size of the feature (dot, cell, highlight, …); larger values enlarge it.                   |
| `Smooth`    | Float        | 0.1          | 0–1 (factor) | Softness of the transition edge — 0 is a hard toon step, higher feathers it.               |
| `Roughness` | Float        | 0.5          | 0–1 (factor) | Microsurface roughness — lower is sharper/glossier, higher is more diffuse.                |
| `Normal`    | Vector       | (0, 0, 0)    | -∞ – ∞       | Surface normal vector. Leave unconnected to use the geometry normal, or feed a normal map. |

## Outputs

| Output   | Type   | Description                                                                   |
| -------- | ------ | ----------------------------------------------------------------------------- |
| `Shader` | Shader | Shader stream — connect the surface being processed (in) or pass it on (out). |

## Example

<img src="assets\core\Toon_Glossy_Example.png" style="width:100%; border-radius:8px;">
