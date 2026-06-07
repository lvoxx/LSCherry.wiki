# Rim-Core

Computes a view-angle rim-light term along the silhouette.

**Menu:** `Add Shader > LSCherry > Core > Rim Core`

> [!NOTE]
> No need to use Core.LSCherryProvider geometry node.

<img src="assets\core\Rim_Core.png" style="width:100%; border-radius:8px;">

## Inputs

| Input | Type | Default | Range | Description |
|---|---|---|---|---|
| `Rim Strength` | Float | 0 | 0 – 10 | Brightness of the rim light. |
| `Roughness` | Float | 0 | 0 – 1 | Microsurface roughness — lower is sharper/glossier, higher is more diffuse. |
| `Normal` | Vector | (0, 0, 0) | -∞ – ∞ | Surface normal vector. Leave unconnected to use the geometry normal, or feed a normal map. |


## Outputs

| Output | Type | Description |
|---|---|---|
| `Rim` | Color (RGBA) | Color value. |

## Example

<img src="assets\core\Rim_Core_Example.png" style="width:100%; border-radius:8px;">