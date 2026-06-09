# Face-Textures-Resolver

Wires the standard face texture set into the face shader.

**Menu:** `Add Shader > LSCherry > Starters > Strinova > Strinova: Face Textures Resolver`

> [!NOTE]
> Plug this resolver's outputs into `Strinova: Face Starter`. It has no inputs — it loads the standard Strinova face texture set and exposes the base color and custom ramp.

> [!IMPORTANT]
> You need to enable Strinova starter pack in LSPotato addon preference to use this feature.

<img src="assets\starters\strinova\Face-Starter.png" style="width:100%; border-radius:8px;">

## Inputs

_None._

## Outputs

| Output        | Type         | Description                                                     |
| ------------- | ------------ | --------------------------------------------------------------- |
| `Base Color`  | Color (RGBA) | The surface's lit (fully-illuminated) albedo color.             |
| `Custom Ramp` | Color (RGBA) | User-supplied ramp color that overrides the built-in toon ramp. |
