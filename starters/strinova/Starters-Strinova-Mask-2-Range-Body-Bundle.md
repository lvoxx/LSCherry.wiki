# Mask-2-Range-Body-Bundle

Bundles the Mask 2 ramp ranges for the body into one connection.

**Menu:** `Add Shader > LSCherry > Starters > Strinova > Strinova: Mask_2 Range Body Bundle`

> [!NOTE]
> Packs the four Mask 2 band edges into a single `Mask_2 Range Bundle` connection — plug it into the `Mask_2 Range Bundle` input of `Strinova: Body Starter` (or its resolver) to keep the graph tidy.

## Inputs

| Input     | Type  | Default | Range        | Description                                                            |
| --------- | ----- | ------- | ------------ | --------------------------------------------------------------------- |
| `Range 1` | Float | 0.1     | 0–1 (factor) | Ramp range stop — position of a band edge in the generated color ramp. |
| `Range 2` | Float | 0.4     | 0–1 (factor) | Ramp range stop — position of a band edge in the generated color ramp. |
| `Range 3` | Float | 0.7     | 0–1 (factor) | Ramp range stop — position of a band edge in the generated color ramp. |
| `Range 4` | Float | 1       | 0–1 (factor) | Ramp range stop — position of a band edge in the generated color ramp. |

## Outputs

| Output                | Type   | Description                                                            |
| --------------------- | ------ | --------------------------------------------------------------------- |
| `Mask_2 Range Bundle` | Bundle | Ramp range stop — position of a band edge in the generated color ramp. |
