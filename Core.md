# LSCherry — Core

**Menu path:** `Add Shader > LSCherry > Core`

Core toon-shading primitives: the step/threshold calculation, halftone dot patterns, outlines, the specular family (core / dot / glossy / metal / reflective), rim light, and emission masking. These are the low-level building blocks that the higher-level builders (`Make Toon`, `LS Cherry Main Controller`) are assembled from. Most accept a shader stream and return a modified shader stream, so they can be chained.

## When to use it

- Hand-building a custom toon material instead of using the all-in-one `Make Toon`.
- Adding a single effect (outline, rim, a specific specular style) on top of an existing shader.
- Authoring stylised highlights — dot specular for a comic look, glossy/metal for shiny surfaces.

## How to use it

1. Drop the node into the Shader Editor from `Add Shader > LSCherry > Core`.
2. Feed the upstream surface into the `Shader` input where present; nodes without a shader input (e.g. `Toon Core`, `Specular Core`) produce a color/mask you mix in yourself.
3. Chain effects by routing each node's `Shader` output into the next node's `Shader` input.
4. Leave `Normal` unconnected to use the geometry normal, or connect a normal map.

## Table of Contents

- [Add Outline From Lightmap](./Add-Outline-From-Lightmap)
- [Add Outline](./Add-Outline)
- [Emission Mask](./Emission-Mask)
- [Inverted Toon Dot](./Inverted-Toon-Dot)
- [Reflective Toon](./Reflective-Toon)
- [Rim Core](./Rim-Core)
- [Simple Back Toon Dot](./Simple-Back-Toon-Dot)
- [Simple Toon Dot](./Simple-Toon-Dot)
- [Specular Core](./Specular-Core)
- [Specular Dot](./Specular-Dot)
- [Toon 3S](./Toon-3S)
- [Toon Core](./Toon-Core)
- [Toon Dot](./Toon-Dot)
- [Toon Glossy](./Toon-Glossy)
- [Toon Metal](./Toon-Metal)
- [Toon Ray](./Toon-Ray)
- [Toon Spec](./Toon-Spec)
