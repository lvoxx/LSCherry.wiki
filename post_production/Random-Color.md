# Random-Color

Generates a random flat color (per object/material) for blocking and previews.

**Menu:** `Add Shader > LSCherry > Post Production > Random Color`

> [!TIP]
> Handy for blocking out a scene or telling objects apart during look-dev. Change `Seed` to roll a new color.

<img src="assets\post_production\Random_Color.png" style="width:100%; border-radius:8px;">

## Inputs

| Input  | Type    | Default | Range        | Description                                                                    |
| ------ | ------- | ------- | ------------ | ----------------------------------------------------------------------------- |
| `Seed` | Integer | 0       | 0 – 10000000 | Random seed; change it to get a different variation of the procedural result. |

## Outputs

| Output  | Type         | Description                            |
| ------- | ------------ | -------------------------------------- |
| `Color` | Color (RGBA) | Color input/output for this operation. |
