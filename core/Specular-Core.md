# Specular-Core

Core specular highlight term, shaped for toon compositing.

**Menu:** `Add Shader > LSCherry > Core > Specular Core`

> [!NOTE]
> This node outputs a raw `Specular` factor rather than a shader stream — mix it into your own shader yourself. No Core.LSCherryProvider geometry node is required.

<img src="assets\core\Specular_Core.png" style="width:100%; border-radius:8px;">

## Inputs

| Input       | Type   | Default   | Range        | Description                                                                                |
| ----------- | ------ | --------- | ------------ | ------------------------------------------------------------------------------------------ |
| `Roughness` | Float  | 0         | 0–1 (factor) | Microsurface roughness — lower is sharper/glossier, higher is more diffuse.                |
| `Normal`    | Vector | (0, 0, 0) | -∞ – ∞       | Surface normal vector. Leave unconnected to use the geometry normal, or feed a normal map. |

## Outputs

| Output     | Type  | Description   |
| ---------- | ----- | ------------- |
| `Specular` | Float | Scalar value. |

## Example

<img src="assets\core\Specular_Core_Example.png" style="width:100%; border-radius:8px;">
