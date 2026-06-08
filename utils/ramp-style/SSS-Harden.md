# SSS-Harden

Hardens (sharpens) the SSS band transition.

**Menu:** `Add Shader > LSCherry > Utils > Ramp Style > SSS Harden`

> [!NOTE]
> A helper that sharpens an incoming `Shading` term into a crisper subsurface band. Lower `Smooth` toward 0 for a harder edge.

<img src="assets\utils\ramp-style\SSS_Harden.png" style="width:100%; border-radius:8px;">

## Inputs

| Input     | Type  | Default | Range  | Description                                                                  |
| --------- | ----- | ------- | ------ | --------------------------------------------------------------------------- |
| `Shading` | Float | 0       | -∞ – ∞ | Incoming shading/lighting term used by this node.                           |
| `Size`    | Float | 0.9     | 0 – 1  | Size of the feature (dot, cell, highlight, …); larger values enlarge it.    |
| `Smooth`  | Float | 0.15    | 0 – 1  | Softness of the transition edge — 0 is a hard toon step, higher feathers it.|

## Outputs

| Output    | Type  | Description                                        |
| --------- | ----- | ------------------------------------------------- |
| `Shading` | Float | Incoming shading/lighting term used by this node. |
