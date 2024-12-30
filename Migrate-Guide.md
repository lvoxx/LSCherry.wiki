# Overview
This page guides you on how to migrate older versions when upgrading to a new version, primarily focusing on renaming nodes and adjusting input/output sockets.  

- For major upgrades (e.g., v1.9.9 to v2.0.1), deprecated nodes will be removed, and operational structures may differ.  
- For regular upgrades, deprecated nodes will not be removed from the version. Instead, they will either be encapsulated within a new node or replaced by an entirely new node.  

Due to the stability requirements across Blender versions, we have decided not to arbitrarily delete nodes or rename them to avoid causing "Missing resources." In the future, BPotato will address this issue.

# Where should i go ?
1. Version 1.x.x
* [Migrate v1.0.0 -> v1.0.1](https://github.com/lvoxx/LSCherry/wiki/Migrate-Guide#V100---V101)
* [Migrate v1.0.1 -> v1.0.2](https://github.com/lvoxx/LSCherry/wiki/Migrate-Guide#V101---V102)
2. Version 2.x.x

# Migrate
## v1.0.0 -> v1.0.1
Changed names:
- Metal Ramp -> Metal Ramp Builder
- Init Face Ramp -> Faceramp Builder
- Init Nose Ramp -> Noseramp Builder
- Build Metalramp -> Metalramp
## v1.0.1 -> v1.0.2
Added Factor socket:
- Add HightLight From LightMap
- Add HightLight From SphereMap
- Add Toon Highlight
- Add Random Toon Highlight
- Add Highlight
- Add Tint V-Body
- Add Frequent Hair Highlight