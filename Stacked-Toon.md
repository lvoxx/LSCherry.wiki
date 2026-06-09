# Stacked Toon

The **stacked toon** system builds a multi-layer toon result by chaining several toon layers on top of one another. It is made of three nodes that belong to the same builder group and are always used together:

1. **Stacked Toon Builder** — the entry point that opens the stack.
2. **Stack Next Toon** — adds one layer onto the chain; place as many as you need, left to right.
3. **Build Stacked Toon** — closes the chain and produces the final shader.

The flow is: **Stacked Toon Builder → Stack Next Toon (×N) → Build Stacked Toon**.

<img src="assets\lscherry\Stacked-Toon.png" style="width:100%; border-radius:8px;">

> [!IMPORTANT]
> **Stacking rules**
>
> - A **Stack Next Toon** placed later (further to the **right**) **overrides** the stack before it.
> - The `Size` of each later stack must be **smaller** than the one before it.
> - The chain only resolves once it is passed through **Build Stacked Toon** — you must _build_ it to get the final toon result.

---

## Stacked Toon Builder

Entry point for the stacked (multi-layer) toon system. Open the stack here, then feed its `Shading` output into the first **Stack Next Toon**.

**Menu:** `Add Shader > LSCherry > Stacked Toon Builder`

### Inputs

| Input        | Type         | Default      | Range          | Description                                                                                |
| ------------ | ------------ | ------------ | -------------- | ------------------------------------------------------------------------------------------ |
| `Pattern`    | Color (RGBA) | (1, 1, 1, 1) | —              | Pattern color/mask multiplied into the surface (connect a Plugin pattern node here).       |
| `Enable Dot` | Boolean      | Off          | —              | Toggle for this option.                                                                    |
| `Normal`     | Vector       | (0, 0, 0)    | -10000 – 10000 | Surface normal vector. Leave unconnected to use the geometry normal, or feed a normal map. |

### Outputs

| Output    | Type         | Description                                       |
| --------- | ------------ | ------------------------------------------------- |
| `Shading` | Color (RGBA) | Incoming shading/lighting term used by this node. |

---

## Stack Next Toon

Adds the next layer onto a stacked-toon chain. Chain several of these in sequence; each one further to the right overrides the previous, and its `Size` must be smaller than the one before.

**Menu:** `Add Shader > LSCherry > Stack Next Toon`

### Inputs

| Input     | Type         | Default             | Range          | Description                                                                    |
| --------- | ------------ | ------------------- | -------------- | ------------------------------------------------------------------------------ |
| `Shading` | Color (RGBA) | (0, 0, 0, 1)        | —              | Incoming shading/lighting term used by this node.                              |
| `Color`   | Color (RGBA) | (1, 0, 0.002265, 1) | —              | Color input/output for this operation.                                         |
| `Stack`   | Color (RGBA) | (0, 1, 0.01865, 1)  | —              | Color value.                                                                   |
| `Size`    | Float        | 1                   | 0.2–1 (factor) | Size of this layer's band; **must be smaller than the previous stack's size**. |
| `Smooth`  | Float        | 0.05                | 0–1 (factor)   | Softness of the transition edge — 0 is a hard toon step, higher feathers it.   |

### Outputs

| Output    | Type         | Description                                       |
| --------- | ------------ | ------------------------------------------------- |
| `Shading` | Color (RGBA) | Incoming shading/lighting term used by this node. |
| `Stack`   | Color (RGBA) | Color value.                                      |

---

## Build Stacked Toon

Assembles the stacked toon layers into the final shader. This is the **build** step that closes the chain.

**Menu:** `Add Shader > LSCherry > Build Stacked Toon`

### Inputs

| Input   | Type         | Default      | Range        | Description                                        |
| ------- | ------------ | ------------ | ------------ | -------------------------------------------------- |
| `Stack` | Color (RGBA) | (0, 0, 0, 1) | —            | Color value.                                       |
| `Alpha` | Float        | 1            | 0–1 (factor) | Opacity (0 = fully transparent, 1 = fully opaque). |

### Outputs

| Output   | Type   | Description                                                                   |
| -------- | ------ | ----------------------------------------------------------------------------- |
| `Shader` | Shader | Shader stream — connect the surface being processed (in) or pass it on (out). |
| `To AgX` | Shader | Secondary shader stream routed to an AgX / view-transform path.               |

## Example

<img src="assets\lscherry\Stacked-Toon_Example.png" style="width:100%; border-radius:8px;">
