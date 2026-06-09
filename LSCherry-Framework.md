# Table of contents

1. [Make Toon](./Make-Toon)
2. [Make Ray](./Make-Ray)
3. [Simple Toon](./Simple-Toon)
4. [Simple Make Toon](./Simple-Make-Toon)
5. [Stacked Toon](./Stacked-Toon)
6. [Global Configuration Loader](./Global-Configuration-Loader)
7. [Named Properties](./Named-Properties)

---

# Overview

LSCherry makes creating NPR products for individuals and teams easy. It provides everything you need to integrate with Blender or Goo-Engine in a professional environment while supporting synchronization of third-party NPR libraries, offering flexibility to create various types of cel shading and stylized shading based on product needs. Starting from LSCherry Framework version 1.0.2, LSCherry requires Blender 4.0 or later.

LSCherry supports a variety of shading scenarios. Within a team, there are demands for synchronization and long-term stability across various models and environments built from multiple resources (e.g., merging multiple Blender files into a single Blender file). It also supports projects with frequent Blender or Goo-Engine version upgrades (e.g., from Blender 4.0.x to Blender 4.4.x). Some projects may apply multiple shading styles within the same environment, such as Toon, Handpainting, or Semi-real. Others might involve custom shading projects combined with LSCherry or rebuilding LSCherry with a different shading approach.

LSCherry is **free** open source. It is a framework used in Lvoxx projects and consistently undergoes quality assurance over time.

## What We Mean by "Cherry"

The term "Cherry" has different meanings depending on the context. It can refer to the LSCherry Framework project, which is where it all began. Over time, other Cherry projects have been built on top of the LSCherry Framework. Most often, when people mention "Cherry," they are referring to the entire ecosystem of LSCherry projects. This reference documentation focuses on the foundation: the LSCherry Framework itself.

- > LSCherry
- > LSPotato
- > GI Starter, HI3 Starter, HSR Starter,...
- > And more,...

The LSCherry Framework is divided into multiple modules, and projects can select the modules that fit their needs. At the core of the framework are modules within the core container, including the configuration model and the SnapPuzzle mechanism. Additionally, the LSCherry Framework provides foundational support for various types of shading, including pattern, procedural material, composition, environment, and game built-in shading, as well as cel shading. It also includes LSCherry Core (Dot), a shading framework based on Phong (N dot L-vector), and, in parallel, LSCherry Game Built-In and Simple Procedural Material.

## History of LSCherry

The initial version of LSCherry was created around July 2023, based on the custom toon shading framework of [aVersionOfReality](https://www.youtube.com/@aVersionOfReality). It featured several custom ramp functions and basic toon shading capabilities aligned with the features available in Blender 3.0 and 3.1. During this period, LSCherry was able to fulfill the requirements for custom toon shading but still had several shortcomings in terms of user experience and functionality synchronization when combined with various types of toon shading. The final version supported during this phase was LSCherry 105.

By version LSCherry 1.0.0, all features were built with a focus on modular assembly and functional node distribution.

## Design Philosophy

When exploring a framework, it is essential not only to know what it does but also to understand the principles it adheres to. Below are the core principles of the LSCherry Framework:

- **Provide choices at every level.** LSCherry allows you to defer design decisions until they are truly necessary. For example, you can switch between core and dot functionality through Geometry nodes without altering shading logic.

- **Accommodate diverse perspectives.** LSCherry embraces flexibility and does not impose a rigid approach. It supports a wide range of shading requirements with different perspectives.

- **Maintain strong backward compatibility.** The development of LSCherry is carefully managed to minimize breaking changes between versions. LSCherry supports a carefully selected range of Blender versions and third-party libraries to help sustain applications and libraries dependent on it.

- **Focus on Shading Flow.** The LSCherry team dedicates significant time and effort to creating intuitive and robust nodes that remain reliable across multiple versions and years.

- **Set high standards for node quality.** The LSCherry Framework places a strong emphasis on providing meaningful, comprehensive, and accurate documentation. It is one of the few projects with a clean code structure, free from circular dependencies between packages.

## Feedback and Contributions

For usage guidance or troubleshooting and debugging questions, i recommend using [Blender StackExchange](https://blender.stackexchange.com/). Using LSCherry tag. If you are certain there is an issue in the LSCherry Framework or wish to propose a new feature, please use [Github Issues](https://github.com/lvoxx/LSCherry/issues).

If you already have a solution or a suggested fix, you can submit a pull request on GitHub. However, please note that for all but the simplest issues, i expect a ticket to be created in the issue tracker, where discussions can take place and leave a record for future reference.

---

# Getting Started

If you’re just getting started with LSCherry, prioritize using the pre-set default configurations to achieve the fastest results. The framework favors parameter configuration over setting everything up from scratch — unless that specific toon type hasn’t been standardized for LSCherry’s socket inputs.
If you’re aiming for the best and most stable results, visit [Advanced LSCherry](https://github.com/lvoxx/LSCherry/wiki/Advanced-LSCherry) for configuration guidance. I’ll reserve that page for industry-grade standards and in-depth knowledge.

## Installation

There're 2 types of installations and 2 differences main version.

1. Download from LSPotato repository [Download addon](https://github.com/lvoxx/LSPotato/releases). I consider you to download latest version to avoid unexpected issue or bugs.

<img width="307" height="144" alt="ảnh" src="https://github.com/user-attachments/assets/cc958dd8-3bf5-4b2a-8ac2-32fbe37ad569" />

2. Install LSPotato to your Blender, recommend to use Blender 4.0 or above.

<img width="485" height="167" alt="ảnh" src="https://github.com/user-attachments/assets/5125b854-bc3a-4e96-9533-0e15b6f009dd" />

### Using Addon main feature 2.x.x (Recommended)

> [!NOTE]
> Version **2.x.x** only for **Blender 5**.

3. It’s done. LSPotato 2.x.x uses automatic node generation and a geometry node hash check mechanism, so you don’t need to do anything extra.

> [!IMPORTANT]
> LSCherry and LSPotato on the 2.x branch share the same version, so you don’t need to choose a specific LSCherry version.

### Using Addon main feature 1.x.x

> [!NOTE]
> Version **1.x.x** only for **Blender 4**.

3. Choose LSCherry version you want, default is latest. And click on Get button, LSCherry is automatically put on Scene Collection.

<img width="603" height="386" alt="Screenshot 2025-08-15 093543" src="https://github.com/user-attachments/assets/606fb268-434e-4ae3-bddd-0245c68b6951" />

### Manually drag Cherry object (For developers)

1. Download a LSCherry release [Here](https://github.com/lvoxx/LSCherry/releases)

<img width="308" height="146" alt="ảnh" src="https://github.com/user-attachments/assets/67031e55-36e4-4880-b4a6-f1fa293eb6a5" />

2. Add LSCherry as a linked Asset Library to your Blender.

<img width="600" height="auto" alt="Screenshot 2025-08-15 095718" src="https://github.com/user-attachments/assets/fad5cba9-3bc3-4843-9950-1a7ef1b6d211" />

3. Drag Cherry object to any collection, recommend to put it in Red Collection under Scene Collection. And set the collection as Exclude From View Layer.
   **Best Practice**: Name the collection as LSCherry-(version). Ex: LSChery-1.0.0. Make everyone knows which LSCherry's version is.

<img width="1000" height="auto" alt="Screenshot 2025-08-15 100653" src="https://github.com/user-attachments/assets/efc58c03-5117-484d-a0c6-2171958ccc57" />

## Quick Start

You can find the Demo project at [Test](https://github.com/lvoxx/LSCherry/tree/main/test)

1. Select Object to setup LSCherry, navigate to Modifier Panel.
   - Make Sure to put **LSCherry Provider geometry node** for every **toon** objects.
   - Choose a main Sun to control the shading.

<img width="476" height="auto" alt="Screenshot 2025-08-15 112821" src="https://github.com/user-attachments/assets/12ba7eba-c3ea-4731-a8e4-b1726b9463f7" />

2. Navigate to Shader Editor, search Make Toon for EEVEE or Make Ray for Cycles, it works as Principle BSDF. Then connecting Make Toon/Make Ray to Output Material.

<img width="766" height="887" alt="ảnh" src="https://github.com/user-attachments/assets/47708214-bee2-4cd7-8be0-2f40aa4bfadc" />

3. Yes, Its done basic setup 🎉🎉🎉. For product-ready setup, check for [Advanced LSCherry](https://github.com/lvoxx/LSCherry/wiki/Advanced-LSCherry) or my project at [Smutbase](https://smutba.se/user/202346/) [Aplaybox](https://www.aplaybox.com/u/765904851)

---

# Core Structure

The core of LSCherry lies in Make Toon (Eevee) and Toon Ray (Cycles). All its main operations revolve around one of these nodes, except for nodes specifically designated for transparency, emission, or special cores. The main processing flow of LSCherry is single-threaded, accompanied by its associated configurations.

It starts with textures (either RGB or procedural). For special game shading, built-in packages will intervene, integrating with the Style Ramp and Global Config. Finally, it combines with post-production to create special effects without relying on core shading mechanics.

![image](https://github.com/user-attachments/assets/bf26e5f1-4eb9-43e4-b831-d1e0b9ab96a8)

In the future, there will be an addon to support global configuration, making it easier to synchronize shading.

## Node Conventions

1. The output name of the previous node will be carried over as the input of the next node.

2. The framework uses belows as the main central shading.
   - **Make Toon**
   - **Simple Toon**
   - **Simple Make Toon**
   - **Make Ray**
   - **Stacked Toon** (the stacked-toon chain: _Stacked Toon Builder → Stack Next Toon → ... → Build Stacked Toon_)

3. The flow chain of LSCherry is:

```
Textures / Plugins / Style Ramps / Texture Resolvers
                          ↓
                        Main
                          ↓
                 Post Production (optional)
                          ↓
               Combine to Shader (if post-processing is used)
```

4. For dot product nodes, **Core.LSCherryProvider** is required.
   It is created through the addon's **AutoSync Provider** mechanism.
