# Mask-1-Range-Body-Bundle

Bundles the Mask 1 ramp ranges for the body into one connection.

**Menu:** `Add Shader > LSCherry > Starters > Strinova > Strinova: Mask_1 Range Body Bundle`

> [!NOTE]
> Packs the four Mask 1 band edges into a single `Mask_1 Range Bundle` connection — plug it into the `Mask_1 Range Bundle` input of `Strinova: Body Starter` (or its resolver) to keep the graph tidy.

> [!IMPORTANT]
> You need to enable Strinova starter pack in LSPotato addon preference to use this feature.

<img src="assets\starters\strinova\Mask-1-Range-Body-Bundle.png" style="width:100%; border-radius:8px;">

## Inputs

| Input     | Type  | Default | Range        | Description                                                            |
| --------- | ----- | ------- | ------------ | ---------------------------------------------------------------------- |
| `Range 1` | Float | 0.05    | 0–1 (factor) | Ramp range stop — position of a band edge in the generated color ramp. |
| `Range 2` | Float | 0.2     | 0–1 (factor) | Ramp range stop — position of a band edge in the generated color ramp. |
| `Range 3` | Float | 0.35    | 0–1 (factor) | Ramp range stop — position of a band edge in the generated color ramp. |
| `Range 4` | Float | 0.55    | 0–1 (factor) | Ramp range stop — position of a band edge in the generated color ramp. |

## Outputs

| Output                | Type   | Description                                                            |
| --------------------- | ------ | ---------------------------------------------------------------------- |
| `Mask_1 Range Bundle` | Bundle | Ramp range stop — position of a band edge in the generated color ramp. |
