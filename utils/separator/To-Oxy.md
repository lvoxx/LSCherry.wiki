# To-Oxy

Converts to the OXY channel layout used downstream.

**Menu:** `Add Shader > LSCherry > Utils > To Oxy`

> [!NOTE]
> Drops the `z` component of an incoming `Oxyz` vector, emitting the `Oxy` layout expected by downstream LSCherry nodes.

<img src="assets\utils\separator\To_Oxy.png" style="width:100%; border-radius:8px;">

## Inputs

| Input  | Type   | Default   | Range          | Description    |
| ------ | ------ | --------- | -------------- | -------------- |
| `Oxyz` | Vector | (0, 0, 0) | -10000 – 10000 | Vector value.  |

## Outputs

| Output | Type   | Description    |
| ------ | ------ | -------------- |
| `Oxy`  | Vector | Vector value.  |

## Example

<img src="assets\utils\separator\To_Oxy_Example.png" style="width:100%; border-radius:8px;">
