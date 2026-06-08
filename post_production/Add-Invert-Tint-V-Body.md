# Add-Invert-Tint-V-Body

Inverse vertical-gradient body tint (complements `Add Tint V-Body`).

**Menu:** `Add Shader > LSCherry > Post Production > Add Invert Tint V-Body`

> [!NOTE]
> This is the inverted counterpart of `Add Tint V-Body` — the Low/Mid/High colors run up the body in the opposite direction. Pair the two to balance a tint across a character.

<img src="assets\post_production\Add_Invert_Tint_V_Body.png" style="width:100%; border-radius:8px;">

## Inputs

| Input        | Type         | Default                    | Range        | Description                                                                                 |
| ------------ | ------------ | -------------------------- | ------------ | ------------------------------------------------------------------------------------------- |
| `Fac`        | Float        | 0                          | 0–1 (factor) | Blend factor (0 = first/original input, 1 = full effect).                                   |
| `Combine`    | Color (RGBA) | (0, 0, 0, 1)               | —            | Color value.                                                                               |
| `Shading`    | Float        | 1                          | 0 – 1        | Incoming shading/lighting term used by this node.                                           |
| `Pattern`    | Color (RGBA) | (1, 1, 1, 1)               | —            | Pattern color/mask multiplied into the surface (connect a Plugin pattern node here).        |
| `Low Color`  | Color (RGBA) | (1, 0.7686, 0.7463, 1)     | —            | Color value for this slot.                                                                  |
| `Mid Color`  | Color (RGBA) | (0.678, 0.2375, 0.1805, 1) | —            | Color value for this slot.                                                                  |
| `High Color` | Color (RGBA) | (0.734, 0.1929, 0.1444, 1) | —            | Color value for this slot.                                                                  |
| `Normal`     | Vector       | (0, 0, 0)                  | -∞ – ∞       | Surface normal vector. Leave unconnected to use the geometry normal, or feed a normal map.  |

## Outputs

| Output     | Type         | Description                                                                                     |
| ---------- | ------------ | ----------------------------------------------------------------------------------------------- |
| `Combined` | Color (RGBA) | Flat combined color (all shading baked into RGB), ready for compositing or further color work.  |
