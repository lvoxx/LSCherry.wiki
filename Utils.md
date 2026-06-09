# LSCherry — Utils

**Menu path:** `Add Shader > LSCherry > Utils (and the Procedural / Ramp Style / BNodes subgroups)`

> 63 node(s) in this category. Socket types, defaults and ranges below are extracted directly from the compiled node source — they are the ground truth.

The toolbox layer. Sub-groups: **BNodes** (boolean/logic + small math and attribute helpers), **Procedural** (face/nose ramps, skin detail `SST1:` set, pantyhose, fresnel, wave texture), **Ramp Style** (vectors that reshape toon/SSS/back ramps), **Separator** (lightmap channel splitting, number packing, PBR→toon conversion), and **Normal** helpers. These are wired _into_ the bigger shaders rather than used stand-alone.

> Note: the Separator group ships with the folder name `seperator` and the Ramp Style and Separator nodes appear directly under **LSCherry > Utils** in the menu (see each node's _Menu_ line for the exact path).

## When to use it

- Splitting a packed lightmap into its shadow / specular / AO channels.
- Driving anime face shadows from an SDF face map.
- Adding procedural skin detail (pores, freckles, moles, veins) via the `SST1:` nodes.
- Boolean/comparison logic to switch shader branches.

## How to use it

1. Pick the sub-group that matches your need (see each node's `Menu` line).
2. Most Separator nodes take a texture/color and emit several derived channels.
3. Ramp Style nodes output a style vector that plugs into the matching `* Style` input of `Make Toon` / `Toon3S`.

# Table of Contents

## BNodes

- [A >= B](./A-GT-B)
- [AND](./AND)
- [Background Color](./Background-Color)
- [Blend Dark](./Blend-Dark)
- [Blend It](./Blend-It)
- [Blend Light](./Blend-Light)
- [Default Attribute Alpha](./Default-Attribute-Alpha)
- [Default Attribute Color](./Default-Attribute-Color)
- [Default Attribute Fac](./Default-Attribute-Fac)
- [Default Attribute Vector](./Default-Attribute-Vector)
- [From A To B](./From-A-To-B)
- [Limit Color Value](./Limit-Color-Value)
- [NAND](./NAND)
- [NOR](./NOR)
- [NOT](./NOT)
- [OR](./OR)
- [Use Override](./Use-Override)
- [Value Enhance](./Value-Enhance)
- [World Color](./World-Color)
- [XNOR](./XNOR)
- [XOR](./XOR)

## Normal

- [Use Default Normal](./Use-Default-Normal)

## Procedural

- [Build Face Normal](./Build-Face-Normal)
- [Build Face Ramp](./Build-Face-Ramp)
- [Build Nose Ramp](./Build-Nose-Ramp)
- [Build Ramp From Map](./Build-Ramp-From-Map)
- [Face Normal Builder](./Face-Normal-Builder)
- [Face Ramp Builder](./Face-Ramp-Builder)
- [Face Ramp Vector Provider](./Face-Ramp-Vector-Provider)
- [Metal Ramp](./Metal-Ramp)
- [Mix Transparent VFX](./Mix-Transparent-VFX)
- [Nose Ramp Builder](./Nose-Ramp-Builder)
- [Rim Metal Ramp](./Rim-Metal-Ramp)
- [Simple Pantyhose Type 1](./Simple-Pantyhose-Type-1)
- [Simple Pantyhose Type 2](./Simple-Pantyhose-Type-2)
- [Simple Skin Type 1](./Simple-Skin-Type-1)
- [SST1_Blemishes](./SST1_Blemishes)
- [SST1_Build](./SST1_Build)
- [SST1_Builder](./SST1_Builder)
- [SST1_Freckles](./SST1_Freckles)
- [SST1_Moles](./SST1_Moles)
- [SST1_Pores_Dirt](./SST1_Pores_Dirt)
- [SST1_Pores](./SST1_Pores)
- [SST1_Red_Spots](./SST1_Red_Spots)
- [SST1_Skin_Bump](./SST1_Skin_Bump)
- [SST1_Veins](./SST1_Veins)
- [Stylized Fresnel](./Stylized-Fresnel)
- [XY Wave Texture](./XY-Wave-Texture)

## Ramp Style

- [Back Style](./Back-Style)
- [SSS Harden](./SSS-Harden)
- [SSS Style](./SSS-Style)
- [Toon Harden](./Toon-Harden)
- [Toon Style](./Toon-Style)

## Separator

- [Color Selector](./Color-Selector)
- [Combined To Shader](./Combined-To-Shader)
- [Convert 0–255 To 0–1](./Convert-0-255-To-0-1)
- [Number Compress](./Number-Compress)
- [Number Extract](./Number-Extract)
- [Number Sequence](./Number-Sequence)
- [Separate Lightmap](./Separate-Lightmap)
- [Set Color From Lightmap](./Set-Color-From-Lightmap)
- [To Oxy](./To-Oxy)
- [Toonify PBR Colors](./Toonify-PBR-Colors)
