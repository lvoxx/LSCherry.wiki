# Rim-Metal-Ramp

A Metal Ramp variant tuned for rim/edge response. It is essentially a [Metal Ramp](Metal-Ramp) with an added rim effect that helps separate the silhouette from the background.

**Menu:** `Add Shader > LSCherry > Utils > Procedural > Rim Metal Ramp`

<img src="assets\utils\procedural\Rim_Metal_Ramp.png" style="width:100%; border-radius:8px;">

> [!NOTE]
> Rarely needed in practice — **[Make Toon](Make-Toon)** already includes a Rim Light, so the rim contribution here is usually redundant.

Inputs are grouped into a collapsible **Metal** panel in the N-panel.

## Inputs

| Input | Type | Default | Range | Description |
|---|---|---|---|---|
| `Roughness` | Float | 0.1 | -100 – 100 | Microsurface roughness — lower is sharper/glossier, higher is more diffuse. |
| `Normal` | Vector | (0, 0, 0) | -∞ – ∞ | Surface normal vector. Leave unconnected to use the geometry normal, or feed a normal map. |
| `Mix 1` | Float | 0.7 | 0 – 1 | Scalar value. |
| `Mix 2` | Float | 0.85 | 0 – 1 | Scalar value. |
| `Mix 3` | Float | 0.95 | 0 – 1 | Scalar value. |
| `Lv 1` | Color (RGBA) | (0, 0, 0, 1) | — | Color value. |
| `Lv 2` | Color (RGBA) | (0.02479, 0.02479, 0.02479, 1) | — | Color value. |
| `Lv 3` | Color (RGBA) | (0.1235, 0.1235, 0.1235, 1) | — | Color value. |
| `Lv 4` | Color (RGBA) | (1, 1, 1, 1) | — | Color value. |

## Outputs

| Output | Type | Description |
|---|---|---|
| `Metal Ramp` | Color (RGBA) | Color value. |

## Example

<img src="assets\utils\procedural\Rim_Metal_Ramp_Example.png" style="width:100%; border-radius:8px;">
