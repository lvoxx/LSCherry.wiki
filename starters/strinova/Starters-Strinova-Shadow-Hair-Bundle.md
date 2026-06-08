# Shadow-Hair-Bundle

Bundles the hair shadow settings into one connection.

**Menu:** `Add Shader > LSCherry > Starters > Strinova > Strinova: Shadow Hair Bundle`

> [!NOTE]
> Packs the three shadow ramp colors into a single `Shadow Bundle` connection — plug it into the `Shadow Bundle` input of `Strinova: Hair Starter` (or its resolver).

> [!IMPORTANT]
> You need to enable Strinova starter pack in LSPotato addon preference to use this feature.

<img src="assets\starters\strinova\Shadow-Hair-Bundle.png" style="width:100%; border-radius:8px;">

## Inputs

| Input   | Type         | Default      | Range | Description                                             |
| ------- | ------------ | ------------ | ----- | ------------------------------------------------------- |
| `Map 1` | Color (RGBA) | (0, 0, 0, 1) | —     | Ramp color stop — one color of the generated toon ramp. |
| `Map 2` | Color (RGBA) | (0, 0, 0, 1) | —     | Ramp color stop — one color of the generated toon ramp. |
| `Map 3` | Color (RGBA) | (0, 0, 0, 1) | —     | Ramp color stop — one color of the generated toon ramp. |

## Outputs

| Output          | Type   | Description                                                             |
| --------------- | ------ | ----------------------------------------------------------------------- |
| `Shadow Bundle` | Bundle | Bundle socket grouping several related values passed as one connection. |
