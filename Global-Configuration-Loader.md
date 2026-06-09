# Global Configuration Loader

Loads shared global render / shading configuration into the material graph, so every material reads the same scene-wide settings instead of carrying its own copy. It has no inputs — it simply exposes the loaded values as outputs you wire into your shaders (e.g. into **[Make Toon](Make-Toon)**).

**Menu:** `Add Shader > LSCherry > Global Configuration Loader`

<img src="assets\lscherry\Global_Configuration_Loader.png" style="width:100%; border-radius:8px;">

> [!NOTE]
> This node reads its data from the **Core.LSCherryProvider** geometry node attached to the object (the same provider **Make Toon** uses). Because it only forwards that shared configuration, there is no standalone example render.

## Inputs

_None._

## Outputs

| Output | Type | Description |
|---|---|---|
| `Disable Enviroment` | Boolean | Toggle for this option. |
| `Value Enhance` | Float | Boosts the value/contrast of the result. |
| `World Color` | Color (RGBA) | Scene world/ambient color fed into the shading. |
