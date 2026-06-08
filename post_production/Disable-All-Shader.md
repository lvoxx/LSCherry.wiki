# Disable-All-Shader

Debug switch that flattens the surface so geometry can be inspected.

**Menu:** `Add Shader > LSCherry > Post Production > Disable All Shader`

> [!NOTE]
> A look-dev/debugging toggle, not a production node. With `Fac` raised it flattens the surface so you can isolate and inspect the underlying geometry.

<img src="assets\post_production\Disable_All_Shader.png" style="width:100%; border-radius:8px;">

## Inputs

| Input    | Type   | Default | Range        | Description                                                                    |
| -------- | ------ | ------- | ------------ | ----------------------------------------------------------------------------- |
| `Fac`    | Float  | 0       | 0–1 (factor) | Blend factor (0 = first/original input, 1 = full effect).                     |
| `Shader` | Shader | —       | —            | Shader stream — connect the surface being processed (in) or pass it on (out). |

## Outputs

| Output   | Type   | Description                                                                    |
| -------- | ------ | ----------------------------------------------------------------------------- |
| `Shader` | Shader | Shader stream — connect the surface being processed (in) or pass it on (out). |
