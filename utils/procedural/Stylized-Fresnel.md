# Stylized-Fresnel

A stylised fresnel / rim term for edge lighting.

**Menu:** `Add Shader > LSCherry > Utils > Procedural > Stylized Fresnel`

<img src="assets\utils\procedural\Stylized_Fresnel.png" style="width:100%; border-radius:8px;">

> [!NOTE]
> Unlike a standard Fresnel, Stylized Fresnel adds a **Roughness** option that lets you flatten the surface appearance of the rim falloff.

## Inputs

| Input | Type | Default | Range | Description |
|---|---|---|---|---|
| `Roughness` | Float | 0 | 0 – 1 | Microsurface roughness — lower is sharper/glossier, higher is more diffuse. |
| `Normal` | Vector | (0, 0, 0) | -∞ – ∞ | Surface normal vector. Leave unconnected to use the geometry normal, or feed a normal map. |

## Outputs

| Output | Type | Description |
|---|---|---|
| `Fresnel` | Float | Scalar value. |

## Example

<img src="assets\utils\procedural\Stylized_Fresnel_Example.png" style="width:100%; border-radius:8px;">
