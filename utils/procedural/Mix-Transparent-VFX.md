# Mix-Transparent-VFX

Mixes a transparent VFX layer into a surface to create a **transparent object effect** — intended for holographic visuals, such as a remotely projected human interaction over a communication device.

**Menu:** `Add Shader > LSCherry > Utils > Procedural > Mix Transparent VFX`

<img src="assets\utils\procedural\Mix_Transparent_VFX.png" style="width:100%; border-radius:8px;">

> [!IMPORTANT]
> This node makes the **object** look transparent (a hologram-style projection). It is **not** meant to make VFX themselves transparent.

## Inputs

| Input | Type | Default | Range | Description |
|---|---|---|---|---|
| `Fac` | Float | 2.98e-08 | 0–1 (factor) | Blend factor (0 = first/original input, 1 = full effect). |
| `Shader` | Shader | — | — | Shader stream — connect the surface being processed (in) or pass it on (out). |

## Outputs

| Output | Type | Description |
|---|---|---|
| `Mask` | Shader | Mask isolating a region (0–1). |

## Example

<img src="assets\utils\procedural\Mix_Transparent_VFX_Example.png" style="width:100%; border-radius:8px;">
