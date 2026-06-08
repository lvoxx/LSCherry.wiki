# Scratch-Pattern

Procedural scratch pattern for worn, scuffed surfaces.

**Menu:** `Add Shader > LSCherry > Plugin > Plugin: Scratch Pattern`

> [!NOTE]
> Connect the `Pattern` output into the `Pattern` socket of `Make Toon` / `Simple Make Toon`. Change `Seed` for a different scratch layout; enable `Enable Light Blend` with a `Toon Style` to follow scene lighting.

<img src="assets\plugin\Scratch_Pattern.png" style="width:100%; border-radius:8px;">

## Inputs

| Input                | Type    | Default   | Range          | Description                                                                  |
| -------------------- | ------- | --------- | -------------- | --------------------------------------------------------------------------- |
| `Scale`              | Float   | 1         | 0 – 10000      | Scale of the pattern / texture — higher values tile it more densely.        |
| `Seed`               | Integer | 42        | 0 – 2147483647 | Random seed; change it to get a different variation of the procedural result.|
| `Enable Light Blend` | Boolean | Off       | —              | When on, blends the effect with scene lighting.                            |
| `Toon Style`         | Vector  | (0, 0, 0) | -∞ – ∞         | Ramp-style vector selecting the toon band shaping (from a Ramp Style node).|

## Outputs

| Output    | Type  | Description                                                                          |
| --------- | ----- | ----------------------------------------------------------------------------------- |
| `Pattern` | Float | Pattern color/mask multiplied into the surface (connect a Plugin pattern node here).|

## Example

<img src="assets\plugin\Scratch_Pattern_Example.png" style="width:100%; border-radius:8px;">
