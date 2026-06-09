# Build-Nose-Ramp

Builds the nose-shadow ramp. It works just like **Build Face Ramp**, but is applied to the nose lighting based on the face SDF texture.

**Menu:** `Add Shader > LSCherry > Utils > Procedural > Build Nose Ramp`

<img src="assets\utils\procedural\Build_Nose_Ramp.png" style="width:100%; border-radius:8px;">

> [!NOTE]
> Nose Ramp works the same way as Face Ramp, only it shapes the **nose** lighting from the face SDF texture. No dedicated example is provided — see [Build Face Ramp](Build-Face-Ramp) for the equivalent mechanism.

## Inputs

| Input | Type | Default | Range | Description |
|---|---|---|---|---|
| `Face Ramp (Required)` | Color (RGBA) | (0, 0, 0, 1) | — | Color value. |
| `Face Value` | Float | 0.5 | -10000 – 10000 | Face-shadow ramp coordinate, typically driven by the light direction vs. the face. |
| `Face Map` | Float | 0.5 | -10000 – 10000 | Face SDF / ramp map used to drive soft anime face shadows. |

## Outputs

| Output | Type | Description |
|---|---|---|
| `Shading` | Float | Incoming shading/lighting term used by this node. |
