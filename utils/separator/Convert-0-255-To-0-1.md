# Convert-0-255-To-0-1

Rescales 0–255 values into Blender's 0–1 range.

**Menu:** `Add Shader > LSCherry > Utils > Convert [0, 255] to [0,1]`

> [!TIP]
> Feed an 8-bit value (e.g. a color component or threshold authored in 0–255) and read it back in Blender's native 0–1 range.

<img src="assets\utils\separator\Convert_0_255_To_0_1.png" style="width:100%; border-radius:8px;">

## Inputs

| Input      | Type  | Default | Range          | Description    |
| ---------- | ----- | ------- | -------------- | -------------- |
| `[0, 255]` | Float | 0       | -10000 – 10000 | Scalar value.  |

## Outputs

| Output   | Type  | Description    |
| -------- | ----- | -------------- |
| `[0, 1]` | Float | Scalar value.  |
