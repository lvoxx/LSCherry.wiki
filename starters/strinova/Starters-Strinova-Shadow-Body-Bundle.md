# Shadow-Body-Bundle

Bundles the body shadow settings into one connection.

**Menu:** `Add Shader > LSCherry > Starters > Strinova > Strinova: Shadow Body Bundle`

> [!NOTE]
> Packs the five shadow ramp colors into a single `Shadow Bundle` connection — plug it into the `Shadow Bundle` input of `Strinova: Body Starter` (or its resolver).

## Inputs

| Input   | Type         | Default      | Range | Description                                              |
| ------- | ------------ | ------------ | ----- | ------------------------------------------------------- |
| `Map 1` | Color (RGBA) | (0, 0, 0, 1) | —     | Ramp color stop — one color of the generated toon ramp. |
| `Map 2` | Color (RGBA) | (0, 0, 0, 1) | —     | Ramp color stop — one color of the generated toon ramp. |
| `Map 3` | Color (RGBA) | (0, 0, 0, 1) | —     | Ramp color stop — one color of the generated toon ramp. |
| `Map 4` | Color (RGBA) | (0, 0, 0, 1) | —     | Ramp color stop — one color of the generated toon ramp. |
| `Map 5` | Color (RGBA) | (0, 0, 0, 1) | —     | Ramp color stop — one color of the generated toon ramp. |

## Outputs

| Output          | Type   | Description                                                             |
| --------------- | ------ | --------------------------------------------------------------------- |
| `Shadow Bundle` | Bundle | Bundle socket grouping several related values passed as one connection. |
