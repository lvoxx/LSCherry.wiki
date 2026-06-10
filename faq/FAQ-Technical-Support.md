# FAQ — Technical Support

---

## Installation

### LSPotato installed but the LSCherry panel does not appear.

Make sure the add-on is enabled after installation (**Edit → Preferences → Add-ons**, search for LSPotato, tick the checkbox). If the panel still does not appear, check Blender's system console for error messages on startup.

### The **Get** button does nothing / LSCherry is not placed in the scene.

This applies to LSPotato 1.x.x (Blender 4). Confirm that:

- You have an active internet connection — LSPotato fetches the release from GitHub.
- Your Blender version is 4.0 or above. LSPotato 1.x.x does not support Blender 3.x.
- You are not on LSPotato 2.x.x with a Blender 4 file — 2.x.x targets Blender 5 only.

### How do I update LSCherry to a newer version?

With LSPotato: open the LSPotato panel, select the target version, and click **Get** again. A new Cherry object will be placed alongside the existing one. Keep the old collection until you have migrated your materials, then remove it.

Manually: download the new release, link it as an Asset Library, drag the Cherry object to a new collection, and follow the [Migrate Guide](../Migrate-Guide).

---

## Nodes & Shader Editor

### I get a "missing node group" error after opening a file.

The LSCherry node groups live inside the Cherry object. If that object (or its linked library) is missing from the file, all materials that reference LSCherry nodes will break. Re-link or append the correct Cherry version and the error will resolve.

### My material looks fine in the viewport but renders black / wrong.

1. Confirm the render engine matches the node you are using — **Make Toon** is EEVEE only; use **Make Ray** for Cycles.
2. Check that `Core.LSCherryProvider` is present as a Geometry Nodes modifier on the object.
3. Make sure a Sun lamp is assigned as the main light in the Provider settings.

### The toon shadow band is not visible.

- `Shadow Color` must not be **white** — white is the disabled state for that socket. Set it to a darker color.
- Also confirm the object has `Core.LSCherryProvider` attached and a main light assigned.

### Back Color / back-face shading has no effect.

`Back Color` requires `Core.LSCherryProvider` with the **Mix Core And Dot** parameter set to `1.0`.

### Roughness has no visible effect on Make Toon.

Roughness only controls the specular highlight, not the diffuse toon band. You must first set `Specular Tint` above `0` or change `Specular Color` away from black before Roughness has any effect.

### Connecting a node to a Ramp Style socket causes render errors.

The `Toon Style`, `SSS Style`, and `Back Style` sockets carry an internal map type that Blender cannot expose through a standard link. Type the value directly into the socket field instead of connecting a node wire.

### `Core.LSCherryProvider` is attached but dot-product nodes still show no effect.

- In the Provider modifier, check that a **Main Light** object (Sun lamp) is assigned.
- If you are using face-direction features, make sure the face-axis objects are also assigned.

---

## Versions & Compatibility

### Which Blender versions work with which LSCherry/LSPotato versions?

| LSPotato / LSCherry | Blender                          |
| ------------------- | -------------------------------- |
| 1.x.x / 1.x         | 4.0 and above (Blender 4 series) |
| 2.x.x / 2.x         | Blender 5 only                   |

### I upgraded Blender and some nodes are behaving differently.

Check the [Migrate Guide](../Migrate-Guide) for the version pair you upgraded across. Particularly relevant is the `World Color Enable` default change in v1.0.2 — see the guide for a script to restore the old behavior.

### I upgraded LSCherry and now I see duplicate/old nodes in my materials.

This is expected. Deprecated nodes are kept to prevent "missing resource" errors. You can continue using them or migrate to the replacement nodes at your own pace. Only major version jumps (e.g. 1.x → 2.x) remove deprecated nodes.

---

## Performance

### LSCherry makes my scene slow in the viewport.

Each LSCherry node group is a standard Blender shader node tree — there is no additional overhead beyond what the node complexity implies. If performance is a concern:

- Use **Simple Toon** or **Simple Make Toon** for background objects instead of the full **Make Toon**.
- Disable Post-Production nodes that are not needed for a given asset.

---

## Getting More Help

- For usage questions: [Blender StackExchange](https://blender.stackexchange.com/) with the **LSCherry** tag.
- For confirmed bugs or feature requests: [GitHub Issues](https://github.com/lvoxx/LSCherry/issues).
