# Mask-2-Range-Hair-Bundle

Bundles the Mask 2 ramp ranges for the hair into one connection.

**Menu:** `Add Shader > LSCherry > Starters > Strinova > Strinova: Mask_2 Range Hair Bundle`

> [!NOTE]
> Packs the Mask 2 band edges into a single `Mask_2 Range Bundle` connection — plug it into the `Mask_2 Range Bundle` input of `Strinova: Hair Starter` (or its resolver) to keep the graph tidy.

> [!IMPORTANT]
> You need to enable Strinova starter pack in LSPotato addon preference to use this feature.

<img src="assets\starters\strinova\Mask-2-Range-Hair-Bundle.png" style="width:100%; border-radius:8px;">

## Inputs

| Input     | Type  | Default | Range        | Description                                                            |
| --------- | ----- | ------- | ------------ | ---------------------------------------------------------------------- |
| `Range 1` | Float | 0.01    | 0–1 (factor) | Ramp range stop — position of a band edge in the generated color ramp. |
| `Range 2` | Float | 0.4     | 0–1 (factor) | Ramp range stop — position of a band edge in the generated color ramp. |
| `Range 3` | Float | 0.9     | 0–1 (factor) | Ramp range stop — position of a band edge in the generated color ramp. |
| `Range 4` | Float | 1       | 0–1 (factor) | Ramp range stop — position of a band edge in the generated color ramp. |

## Outputs

| Output                | Type   | Description                                                            |
| --------------------- | ------ | ---------------------------------------------------------------------- |
| `Mask_2 Range Bundle` | Bundle | Ramp range stop — position of a band edge in the generated color ramp. |
