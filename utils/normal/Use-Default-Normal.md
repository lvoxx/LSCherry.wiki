# Use-Default-Normal

Falls back to the geometry normal when no normal map is supplied.

**Menu:** `Add Shader > LSCherry > Utils > Normal > Use Default Normal`

> [!TIP]
> Leave `Normal` unconnected to use the mesh's geometry normal, or feed a normal map to override it. Handy as a safe default at the start of a normal chain.

<img src="assets\utils\normal\Use_Default_Normal.png" style="width:100%; border-radius:8px;">

## Inputs

| Input    | Type   | Default   | Range          | Description                                                                                  |
| -------- | ------ | --------- | -------------- | ------------------------------------------------------------------------------------------- |
| `Normal` | Vector | (0, 0, 0) | -10000 – 10000 | Surface normal vector. Leave unconnected to use the geometry normal, or feed a normal map.  |

## Outputs

| Output   | Type   | Description                                                                                  |
| -------- | ------ | ------------------------------------------------------------------------------------------- |
| `Normal` | Vector | Surface normal vector. Leave unconnected to use the geometry normal, or feed a normal map.  |
