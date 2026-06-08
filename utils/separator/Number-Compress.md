# Number-Compress

Packs several numbers into one value.

**Menu:** `Add Shader > LSCherry > Utils > Number Compress`

> [!NOTE]
> Packs up to two sequences into a single float so multiple parameters can travel down one socket. Unpack it again with [Number Extract](Number-Extract).

<img src="assets\utils\separator\Number_Compress.png" style="width:100%; border-radius:8px;">

## Inputs

| Input             | Type   | Default | Range          | Description     |
| ----------------- | ------ | ------- | -------------- | --------------- |
| `MAX 2 SEQUENCES` | Shader | —       | —              | Shader stream.  |
| `Sequence 1`      | Float  | 0.5     | -10000 – 10000 | Scalar value.   |
| `Sequence 2`      | Float  | 1000    | -10000 – 10000 | Scalar value.   |

## Outputs

| Output       | Type  | Description    |
| ------------ | ----- | -------------- |
| `Compressed` | Float | Scalar value.  |

## Example

<img src="assets\utils\separator\Number_Compress_Example.png" style="width:100%; border-radius:8px;">
